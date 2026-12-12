"""Two-phase shared-GPU-safe full-system benchmark (keeps peak VRAM <= 4.0GB at all times).

Phase 1: Full Neural Hybrid Retriever (BM25 + Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B
         + formula_bank + spec_tables) -> pre-retrieves contexts -> frees GPU VRAM completely.
Phase 2: 4-bit LLM + exact AdaptiveRAGSolver + Python Math Sandbox on the retrieved contexts.
"""

from __future__ import annotations

import argparse
import asyncio
import gc
import json
import statistics
import sys
import time
from collections import defaultdict
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai4i_rag.config import Settings
from ai4i_rag.parser import parse_question
from ai4i_rag.retriever import HybridRetriever, RetrievedContext
from ai4i_rag.solver import AdaptiveRAGSolver

sys.path.insert(0, str(ROOT / "scripts"))
from eval_local_hf_4bit import LocalHF4BitClient


def select_stratified(items: list[dict], per_bucket: int = 5) -> list[dict]:
    buckets = {
        "single_theory": [],
        "single_calc": [],
        "multi_choice": [],
        "true_false": [],
    }
    for it in items:
        qt = it.get("question_type")
        if qt == "multi_choice":
            buckets["multi_choice"].append(it)
        elif qt == "true_false":
            buckets["true_false"].append(it)
        elif it.get("needs_calculation"):
            buckets["single_calc"].append(it)
        else:
            buckets["single_theory"].append(it)

    chosen = []
    for key, arr in buckets.items():
        # Spread evenly across Chapters 1-5
        if len(arr) <= per_bucket:
            chosen.extend(arr)
        else:
            step = max(1, len(arr) // per_bucket)
            chosen.extend(arr[::step][:per_bucket])
    return chosen


class CachedRetriever:
    def __init__(self, cache: dict[str, RetrievedContext]) -> None:
        self.cache = cache
        self.loaded = True

    def retrieve(self, pq, escalated: bool = False) -> RetrievedContext:
        return self.cache[pq.raw_text]


async def run_eval(args: argparse.Namespace) -> None:
    all_items = json.loads(args.bench.read_text(encoding="utf-8"))
    items = select_stratified(all_items, per_bucket=args.per_bucket) if args.stratified else all_items[: args.limit]
    print(f"Selected {len(items)} benchmark questions (stratified={args.stratified}).", flush=True)

    # PHASE 1: Full Neural Hybrid + Reranker Retrieval (~2.5 GB peak VRAM)
    cfg = Settings(
        self_consistency_n=args.n,
        enable_escalation=False,
        use_dense_retrieval=True,
        use_reranker=True,
        rerank_top_k=5,
        max_context_chars=6500,
    )
    print("=== PHASE 1: Full Neural Hybrid (BM25 + Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B) ===", flush=True)
    ret = HybridRetriever(cfg)
    ret.load(load_neural=True)
    ctx_cache: dict[str, RetrievedContext] = {}
    t_r0 = time.perf_counter()
    for idx, it in enumerate(items, 1):
        pq = parse_question(raw_text=it["raw_text"])
        ctx_cache[pq.raw_text] = ret.retrieve(pq, escalated=False)
        if idx % 5 == 0 or idx == len(items):
            print(f"  Retrieved {idx}/{len(items)} ({time.perf_counter() - t_r0:.1f}s)", flush=True)

    # Release Embedding + Reranker VRAM cleanly before loading LLM
    del ret
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    # PHASE 2: Neuro-Symbolic Solver + Python Sandbox (~3.5 GB peak VRAM)
    print("=== PHASE 2: Neuro-Symbolic Solver + Python Sandbox ===", flush=True)
    llm = LocalHF4BitClient(args.model_path)
    solver = AdaptiveRAGSolver(cfg, CachedRetriever(ctx_cache), llm)

    by_bucket = defaultdict(lambda: {"correct": 0, "total": 0})
    latencies: list[float] = []
    details = []
    for idx, it in enumerate(items, 1):
        t0 = time.perf_counter()
        res = await solver.solve(raw_text=it["raw_text"])
        dt = time.perf_counter() - t0
        latencies.append(dt)

        gold = sorted(x.upper() for x in it["gold_answers"])
        pred = sorted(x.upper() for x in res.answers)
        ok = pred == gold
        bkey = (
            "single_calc"
            if (it["question_type"] == "single_choice" and it.get("needs_calculation"))
            else it["question_type"]
        )
        by_bucket[bkey]["total"] += 1
        by_bucket[bkey]["correct"] += int(ok)

        print(
            f"[{idx:02d}/{len(items):02d}] {'PASS' if ok else 'FAIL'} | {it['id']} ({bkey}, py={bool(res.python_output)}) "
            f"| pred={pred} gold={gold} | {dt:.1f}s",
            flush=True,
        )
        if not ok:
            print(f"    Q: {it['question'][:110]}", flush=True)
            print(f"    Model Expl: {res.explanation[:220]}", flush=True)
            print(f"    Gold  Expl: {it.get('explanation', '')[:220]}", flush=True)
        details.append(
            {
                "id": it["id"],
                "bucket": bkey,
                "ok": ok,
                "pred": pred,
                "gold": gold,
                "used_python": bool(res.python_output),
                "python_output": res.python_output,
                "latency_sec": round(dt, 2),
                "model_expl": res.explanation,
                "gold_expl": it.get("explanation", ""),
            }
        )

    tot_ok = sum(v["correct"] for v in by_bucket.values())
    acc = tot_ok / len(items) * 100.0 if items else 0.0
    print(f"\n================ HARD BENCHMARK SUMMARY ({tot_ok}/{len(items)} = {acc:.1f}%) ================", flush=True)
    for bk, st in sorted(by_bucket.items()):
        print(f"  - {bk:<15}: {st['correct']}/{st['total']} ({st['correct']/st['total']*100:.1f}%)", flush=True)
    print(f"Mean latency (dev 4-bit HF): {statistics.mean(latencies):.1f}s", flush=True)
    print("=========================================================================", flush=True)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        json.dumps({"accuracy": round(acc, 2), "correct": tot_ok, "total": len(items), "by_bucket": dict(by_bucket), "details": details}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model-path", type=str, required=True)
    p.add_argument("--bench", type=Path, default=ROOT / "data" / "benchmark" / "synthetic_golden_200.json")
    p.add_argument("--stratified", action="store_true", default=True)
    p.add_argument("--per-bucket", type=int, default=5)
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--n", type=int, default=1)
    p.add_argument("--out", type=Path, default=ROOT / "data" / "benchmark" / "eval_hard_20.json")
    args = p.parse_args()
    asyncio.run(run_eval(args))


if __name__ == "__main__":
    main()
