"""Step 6: Evaluate live offline RAG server (port 9011) on official or synthetic benchmark."""

from __future__ import annotations

import argparse
import asyncio
import json
import statistics
import time
from collections import defaultdict
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BENCH = ROOT / "data" / "benchmark" / "sample_10_official.json"


async def evaluate(bench_path: Path, url: str, limit: int | None = None, out_path: Path | None = None) -> None:
    items = json.loads(bench_path.read_text(encoding="utf-8"))
    if limit:
        items = items[:limit]

    results = []
    by_type = defaultdict(lambda: {"correct": 0, "total": 0})
    latencies: list[float] = []

    async with httpx.AsyncClient(timeout=100.0) as client:
        for idx, item in enumerate(items, 1):
            t0 = time.perf_counter()
            r = await client.post(url, json={"raw_text": item["raw_text"]})
            r.raise_for_status()
            pred = r.json()
            dt = time.perf_counter() - t0
            latencies.append(dt)

            gold = sorted(x.upper() for x in item.get("gold_answers", []))
            got = sorted(x.upper() for x in pred.get("answers", []))
            ok = (got == gold)
            qt = item.get("question_type", pred.get("question_type", "unknown"))
            by_type[qt]["total"] += 1
            by_type[qt]["correct"] += int(ok)

            status = "PASS" if ok else "FAIL"
            print(
                f"[{idx:03d}/{len(items):03d}] {status} | {item['id']} ({qt}) "
                f"| pred={got} gold={gold} | conf={pred.get('confidence')} | {dt:.2f}s"
            )
            results.append(
                {
                    "id": item["id"],
                    "question_type": qt,
                    "gold": gold,
                    "pred": got,
                    "correct": ok,
                    "latency_sec": round(dt, 2),
                    "confidence": pred.get("confidence"),
                    "escalated": pred.get("escalated"),
                    "python_output": pred.get("python_output"),
                    "explanation": pred.get("explanation"),
                }
            )

    total = len(results)
    correct = sum(1 for x in results if x["correct"])
    acc = (correct / total * 100.0) if total else 0.0
    print("\n================ EVALUATION SUMMARY ================")
    print(f"Overall Exact-Match Accuracy: {correct}/{total} ({acc:.2f}%)")
    for qt, st in sorted(by_type.items()):
        qacc = st["correct"] / st["total"] * 100.0 if st["total"] else 0.0
        print(f"  - {qt:<15}: {st['correct']}/{st['total']} ({qacc:.2f}%)")
    if latencies:
        print(
            f"Latency (rule <=90s): mean={statistics.mean(latencies):.2f}s, "
            f"median={statistics.median(latencies):.2f}s, max={max(latencies):.2f}s"
        )
    print("====================================================\n")

    if out_path:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(
                {"accuracy": round(acc, 2), "correct": correct, "total": total, "by_type": dict(by_type), "details": results},
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        print(f"Detailed report saved to {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark AI4Industry RAG Server on port 9011.")
    parser.add_argument("--bench", type=Path, default=DEFAULT_BENCH)
    parser.add_argument("--url", type=str, default="http://127.0.0.1:9011/api/ask")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--out", type=Path, default=ROOT / "data" / "benchmark" / "eval_report.json")
    args = parser.parse_args()
    asyncio.run(evaluate(args.bench, args.url, args.limit, args.out))


if __name__ == "__main__":
    main()
