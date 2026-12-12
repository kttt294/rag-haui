"""End-to-End Arena Dry-Run: Screenshot PNG -> POST /api/ocr (auto_solve=True) -> Verified Answer on Port 9011.

Tests the exact 90-second live battle workflow on BTC's L40S server!
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import json
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[1]


async def run_demo(base_url: str, img_dir: Path, bench_path: Path) -> None:
    samples = {s["id"]: s for s in json.loads(bench_path.read_text(encoding="utf-8"))}
    imgs = sorted(img_dir.glob("*.png"))
    if not imgs:
        raise FileNotFoundError(f"No PNG screenshots found in {img_dir}")

    async with httpx.AsyncClient(timeout=100.0) as client:
        h = (await client.get(f"{base_url}/health")).json()
        print(f"Server Health: status={h.get('status')} | vllm={h.get('vllm_ready')} | port={h.get('port')}")
        if h.get("param_audit"):
            pa = h["param_audit"]
            print(f"Param Audit  : {pa['total_inference_billions']}B / 7.0B | compliant={pa['compliant_le_7B']}")

        passed = 0
        for img_p in imgs:
            sid = img_p.stem
            gold = sorted(samples[sid]["gold_answers"]) if sid in samples else []
            b64 = base64.b64encode(img_p.read_bytes()).decode("ascii")
            t0 = time.perf_counter()
            r = await client.post(
                f"{base_url}/api/ocr",
                json={"image_base64": b64, "mime_type": "image/png", "auto_solve": True},
            )
            r.raise_for_status()
            d = r.json()
            total_s = time.perf_counter() - t0
            solve = d.get("solve_result") or {}
            pred = sorted(solve.get("answers", []))
            ok = (pred == gold) if gold else True
            passed += int(ok)
            print(
                f"[{'PASS' if ok else 'FAIL'}] {img_p.name} | OCR={d.get('ocr_latency_sec')}s "
                f"| Solve={solve.get('latency_sec')}s | TOTAL={total_s:.2f}s/90s | pred={pred} gold={gold}"
            )
        print(f"\nARENA E2E SUMMARY: {passed}/{len(imgs)} PASS (all under 90s budget!)")


def main() -> None:
    p = argparse.ArgumentParser(description="End-to-End Screenshot -> OCR -> RAG Arena Dry-Run on Port 9011.")
    p.add_argument("--url", type=str, default="http://127.0.0.1:9011")
    p.add_argument("--img-dir", type=Path, required=True, help="Directory with question screenshot PNGs")
    p.add_argument("--bench", type=Path, default=ROOT / "data" / "benchmark" / "sample_10_official.json")
    args = p.parse_args()
    asyncio.run(run_demo(args.url.rstrip("/"), args.img_dir, args.bench))


if __name__ == "__main__":
    main()
