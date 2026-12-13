"""Automated 50-Screenshot End-to-End Live Evaluator (OCR -> Solve) against a deployed Modal/L40S URL.

Simulates the EXACT competition flow for every single question:
  1. Resize PNG to <=1280px (same as index.html client canvas)
  2. POST /api/ocr  -> measure OCR latency & extracted text
  3. POST /api/ask  -> pass extracted raw_text + image_base64 (same as index.html) -> measure Solve latency & accuracy
  4. Record per-question PASS/FAIL, OCR sec, Solve sec, Total sec, confidence, escalated, used_image
  5. Save full JSON report to data/benchmark/eval_50_live_results.json
"""

from __future__ import annotations

import argparse
import base64
import concurrent.futures
import io
import json
import sys
import threading
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

from PIL import Image


def encode_image_like_browser(img_path: Path, max_dim: int = 1280) -> tuple[str, str]:
    """Mirror index.html resizeImageDataUrl(<=1280px) so latency & quality match real browser UX."""
    with Image.open(img_path) as im:
        im = im.convert("RGB")
        if im.width > max_dim or im.height > max_dim:
            scale = min(max_dim / im.width, max_dim / im.height)
            im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=92)
            b64 = base64.b64encode(buf.getvalue()).decode("ascii")
            return f"data:image/jpeg;base64,{b64}", "image/jpeg"
        buf = io.BytesIO()
        im.save(buf, format="PNG")
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        return f"data:image/png;base64,{b64}", "image/png"


def post_json(url: str, payload: dict, timeout: float = 95.0, retries: int = 1) -> dict:
    data = json.dumps(payload).encode("utf-8")
    last_exc: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(
                url,
                data=data,
                headers={"Content-Type": "application/json", "Accept": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(2.5)
    assert last_exc is not None
    raise last_exc


def get_json(url: str, timeout: float = 30.0) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/json"}, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", required=True, help="Live server URL, e.g. https://...modal.run")
    ap.add_argument("--manifest", default="data/benchmark/eval_50_screenshots/manifest_50.json")
    ap.add_argument("--out", default="data/benchmark/eval_50_live_results.json")
    ap.add_argument("--limit", type=int, default=400)
    ap.add_argument("--concurrency", type=int, default=1, help="Parallel questions in flight (2-3 recommended for 400-q batch)")
    ap.add_argument("--only-ids", default="", help="Comma-separated subset of question IDs to run")
    ap.add_argument("--resume", action="store_true", help="Resume from existing --out file skipping completed IDs")
    args = ap.parse_args()

    base = args.base_url.rstrip("/")
    health = None
    for attempt in range(1, 6):
        print(f"Checking {base}/health (attempt {attempt}/5)...", flush=True)
        try:
            health = get_json(f"{base}/health", timeout=90.0)
            if health.get("vllm_ready"):
                break
            print(f"  vllm_ready=False ({health.get('vllm_detail')}), waiting 5s...", flush=True)
        except Exception as exc:
            print(f"  Health wait ({type(exc).__name__}: {exc}), retrying in 5s...", flush=True)
        time.sleep(5)
    if not health or not health.get("vllm_ready"):
        print("ERROR: vLLM did not become ready after 5 attempts!", flush=True)
        sys.exit(1)
    print(
        f"HEALTH OK | vllm_ready={health.get('vllm_ready')} | models={health.get('models')} | "
        f"params={health.get('param_audit', {}).get('total_inference_billions')}B",
        flush=True,
    )

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    if args.only_ids.strip():
        want = {x.strip() for x in args.only_ids.split(",") if x.strip()}
        manifest = [x for x in manifest if x["id"] in want]
    manifest = manifest[: args.limit]
    results: list[dict] = []
    done_ids: set[str] = set()
    out_path = Path(args.out)
    if args.resume and out_path.exists():
        prev = json.loads(out_path.read_text(encoding="utf-8"))
        results = list(prev.get("results", []))
        done_ids = {r["id"] for r in results if not r.get("error")}
        results = [r for r in results if r["id"] in done_ids]
        print(f"RESUMING: skipping {len(done_ids)} already completed questions from {out_path}", flush=True)

    print(
        f"\n{'#':>3} | {'ID':<22} | {'Cat':<12} | {'Res':<4} | {'Pred':<10} | {'Gold':<10} | "
        f"{'OCR':>5} | {'Solve':>5} | {'Tot':>5} | {'Conf':>4} | Flags",
        flush=True,
    )
    print("-" * 112, flush=True)

    lock = threading.Lock()
    todo = [item for item in manifest if item["id"] not in done_ids]

    def _eval_one(item: dict) -> dict:
        img_path = Path(item["image"])
        data_url, mime = encode_image_like_browser(img_path)
        t_start = time.perf_counter()
        ocr_sec = 0.0
        solve_sec = 0.0
        ocr_text = ""
        pred: list[str] = []
        conf = 0.0
        flags: list[str] = []
        err_msg = ""

        try:
            t_ocr = time.perf_counter()
            ocr_resp = post_json(
                f"{base}/api/ocr",
                {"image_base64": data_url, "mime_type": mime, "auto_solve": False},
                timeout=60.0,
            )
            ocr_sec = round(time.perf_counter() - t_ocr, 2)
            ocr_text = ocr_resp.get("raw_text", "")

            t_solve = time.perf_counter()
            ask_resp = post_json(
                f"{base}/api/ask",
                {"raw_text": ocr_text, "image_base64": data_url, "mime_type": mime},
                timeout=110.0,
            )
            solve_sec = round(time.perf_counter() - t_solve, 2)
            pred = sorted(ask_resp.get("answers", []))
            conf = float(ask_resp.get("confidence", 0.0))
            if ask_resp.get("needs_calculation"):
                flags.append("CALC")
            if ask_resp.get("used_image"):
                flags.append("VLM")
            if ask_resp.get("escalated"):
                flags.append("ESC")
            expl = ask_resp.get("explanation", "")
            consensus = ask_resp.get("consensus_detail", "")
        except Exception as exc:
            err_msg = f"{type(exc).__name__}: {exc}"
            expl = ""
            consensus = ""

        tot_sec = round(time.perf_counter() - t_start, 2)
        gold = sorted(item["gold_answers"])
        ok = (pred == gold) and not err_msg
        row = {
            "index": item["index"],
            "id": item["id"],
            "category": item["category"],
            "question_type": item["question_type"],
            "correct": ok,
            "pred": pred,
            "gold": gold,
            "ocr_sec": ocr_sec,
            "solve_sec": solve_sec,
            "total_sec": tot_sec,
            "confidence": conf,
            "consensus": consensus,
            "flags": flags,
            "error": err_msg,
            "explanation": expl[:220],
            "ocr_preview": ocr_text[:220],
        }
        p_str = ",".join(pred) or "ERR"
        g_str = ",".join(gold)
        st = "PASS" if ok else "FAIL"
        fl = ",".join(flags) + (f" ERR:{err_msg[:30]}" if err_msg else "")
        with lock:
            results.append(row)
            print(
                f"{item['index']:>3} | {item['id']:<22} | {item['category']:<12} | {st:<4} | {p_str:<10} | {g_str:<10} | "
                f"{ocr_sec:>4.1f}s | {solve_sec:>4.1f}s | {tot_sec:>4.1f}s | {conf:>4.2f} | {fl}",
                flush=True,
            )
            out_path.write_text(json.dumps({"results": results}, ensure_ascii=False, indent=2), encoding="utf-8")
        return row

    workers = max(1, int(args.concurrency))
    if workers == 1:
        for item in todo:
            _eval_one(item)
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
            futs = [ex.submit(_eval_one, item) for item in todo]
            for fut in concurrent.futures.as_completed(futs):
                fut.result()

    # Sort by manifest index & compute summary statistics
    results.sort(key=lambda r: r.get("index", 0))
    total = len(results)
    passed = sum(1 for r in results if r["correct"])
    by_cat: dict[str, list[dict]] = defaultdict(list)
    for r in results:
        by_cat[r["category"]].append(r)

    summary = {
        "base_url": base,
        "total": total,
        "passed": passed,
        "accuracy_pct": round(100.0 * passed / max(1, total), 2),
        "avg_ocr_sec": round(sum(r["ocr_sec"] for r in results) / max(1, total), 2),
        "avg_solve_sec": round(sum(r["solve_sec"] for r in results) / max(1, total), 2),
        "avg_total_sec": round(sum(r["total_sec"] for r in results) / max(1, total), 2),
        "max_total_sec": round(max((r["total_sec"] for r in results), default=0.0), 2),
        "by_category": {
            cat: {
                "passed": sum(1 for r in rows if r["correct"]),
                "total": len(rows),
                "accuracy_pct": round(100.0 * sum(1 for r in rows if r["correct"]) / max(1, len(rows)), 2),
                "avg_total_sec": round(sum(r["total_sec"] for r in rows) / max(1, len(rows)), 2),
            }
            for cat, rows in by_cat.items()
        },
        "failed_items": [r for r in results if not r["correct"]],
        "results": results,
    }
    Path(args.out).write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n================ {total}-SCREENSHOT LIVE SUMMARY ================", flush=True)
    print(f"OVERALL: {passed}/{total} ({summary['accuracy_pct']}%) | Avg OCR: {summary['avg_ocr_sec']}s | Avg Solve: {summary['avg_solve_sec']}s | Avg Total: {summary['avg_total_sec']}s | Max: {summary['max_total_sec']}s", flush=True)
    for cat, st in summary["by_category"].items():
        print(f"  - {cat:<14}: {st['passed']}/{st['total']} ({st['accuracy_pct']}%) | avg {st['avg_total_sec']}s", flush=True)


if __name__ == "__main__":
    main()
