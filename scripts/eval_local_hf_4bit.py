"""Run safe 4-bit evaluation on a shared dev GPU (uses <= 4GB VRAM) using exact AdaptiveRAGSolver + Python Sandbox.

Note: On BTC's dedicated L40S 48GB GPU, production runs Full BF16 via vLLM (entrypoint.sh).
This script is strictly for rapid accuracy benchmarking on shared dev GPUs with ~9GB free VRAM.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import statistics
import sys
import time
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai4i_rag.config import Settings
from ai4i_rag.llm_client import LLMGeneration, split_thinking
from ai4i_rag.retriever import HybridRetriever
from ai4i_rag.solver import AdaptiveRAGSolver


class LocalHF4BitClient:
    """Drop-in replacement for LocalVLLMClient using 4-bit NF4 (~3.3GB VRAM) on shared dev GPUs."""

    def __init__(self, model_path: str, max_vram_gb: float = 5.5) -> None:
        if torch.cuda.is_available():
            free_b, total_b = torch.cuda.mem_get_info()
            free_gb = free_b / (1024**3)
            print(f"[SAFE-GPU] Free VRAM before load: {free_gb:.2f} GB / {total_b/(1024**3):.1f} GB", flush=True)
            if free_gb < 4.5:
                raise RuntimeError(f"Aborting to protect shared GPU: only {free_gb:.2f} GB free (< 4.5 GB).")
        bnb = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_use_double_quant=True,
        )
        print(f"Loading 4-bit dev model from {model_path}...", flush=True)
        self.is_qwen35 = "3.5" in str(model_path)
        if self.is_qwen35:
            from transformers import Qwen3_5ForConditionalGeneration

            self.tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
            self.model = Qwen3_5ForConditionalGeneration.from_pretrained(
                model_path,
                quantization_config=bnb,
                device_map={"": 0},
                local_files_only=True,
            )
        else:
            self.tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
            self.model = AutoModelForCausalLM.from_pretrained(
                model_path,
                quantization_config=bnb,
                device_map={"": 0},
                local_files_only=True,
            )
        self.model.eval()
        alloc_gb = torch.cuda.memory_allocated() / (1024**3)
        print(f"[SAFE-GPU] Model loaded. Allocated VRAM: {alloc_gb:.2f} GB", flush=True)

    async def generate_batch(
        self,
        system_prompt: str,
        user_prompt: str,
        n: int = 1,
        temperature: float | None = None,
        max_tokens: int | None = None,
        timeout_sec: float = 60.0,
    ) -> list[LLMGeneration]:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
        try:
            prompt = self.tokenizer.apply_chat_template(
                messages, tokenize=False, add_generation_prompt=True, enable_thinking=False
            )
        except TypeError:
            prompt = self.tokenizer.apply_chat_template(
                messages, tokenize=False, add_generation_prompt=True
            )
        # Never truncate the question at the tail of user_prompt!
        enc = self.tokenizer(prompt, return_tensors="pt", truncation=False).to("cuda")
        if enc["input_ids"].shape[1] > 3600:
            # Keep first 2400 tokens (system + top passages) + last 1200 tokens (question + options + sandbox output)
            ids = torch.cat([enc["input_ids"][:, :2400], enc["input_ids"][:, -1200:]], dim=1)
            mask = torch.ones_like(ids)
            enc = {"input_ids": ids, "attention_mask": mask}
        input_len = enc["input_ids"].shape[1]
        temp = 0.2 if temperature is None else temperature
        do_sample = temp > 0.05 and n > 1
        out_list: list[LLMGeneration] = []
        with torch.no_grad():
            for _ in range(max(1, n)):
                gen_ids = self.model.generate(
                    **enc,
                    max_new_tokens=min(max_tokens or 900, 900),
                    do_sample=do_sample,
                    temperature=temp if do_sample else None,
                    top_p=0.95 if do_sample else None,
                    pad_token_id=self.tokenizer.eos_token_id,
                )
                new_toks = gen_ids[0][input_len:].detach().cpu()
                del gen_ids
                text = self.tokenizer.decode(new_toks, skip_special_tokens=True)
                out_list.append(split_thinking(text))
                torch.cuda.empty_cache()
        del enc
        torch.cuda.empty_cache()
        return out_list


async def main_async(args: argparse.Namespace) -> None:
    cfg = Settings(
        self_consistency_n=args.n,
        enable_escalation=args.escalate,
        use_dense_retrieval=args.neural_retrieval,
        use_reranker=args.neural_retrieval,
        rerank_top_k=5,
        max_context_chars=6500,
    )
    ret = HybridRetriever(cfg)
    ret.load(load_neural=args.neural_retrieval)
    llm = LocalHF4BitClient(args.model_path)
    solver = AdaptiveRAGSolver(cfg, ret, llm)

    items = json.loads(args.bench.read_text(encoding="utf-8"))
    if args.limit:
        items = items[: args.limit]

    correct = 0
    latencies: list[float] = []
    details = []
    for idx, item in enumerate(items, 1):
        t0 = time.perf_counter()
        res = await solver.solve(raw_text=item["raw_text"])
        dt = time.perf_counter() - t0
        latencies.append(dt)
        gold = sorted(x.upper() for x in item.get("gold_answers", []))
        pred = sorted(x.upper() for x in res.answers)
        ok = pred == gold
        correct += int(ok)
        print(
            f"[{idx:02d}/{len(items):02d}] {'PASS' if ok else 'FAIL'} | {item['id']} ({res.question_type}, calc={res.needs_calculation}) "
            f"| pred={pred} gold={gold} | conf={res.confidence} | {dt:.1f}s",
            flush=True,
        )
        if res.python_output:
            print(f"    Python Sandbox -> {res.python_output}", flush=True)
        if not ok:
            print(f"    Expl: {res.explanation[:220]}", flush=True)
        details.append(
            {
                "id": item["id"],
                "ok": ok,
                "pred": pred,
                "gold": gold,
                "confidence": res.confidence,
                "latency_sec": round(dt, 2),
                "python_output": res.python_output,
                "explanation": res.explanation,
            }
        )

    acc = correct / len(items) * 100.0 if items else 0.0
    print(f"\n=== RESULT: {correct}/{len(items)} ({acc:.1f}%) | mean={statistics.mean(latencies):.1f}s ===", flush=True)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({"accuracy": acc, "correct": correct, "total": len(items), "details": details}, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model-path", type=str, required=True)
    p.add_argument("--bench", type=Path, default=ROOT / "data" / "benchmark" / "sample_10_official.json")
    p.add_argument("--n", type=int, default=3, help="Self-consistency passes")
    p.add_argument("--escalate", action="store_true")
    p.add_argument("--neural-retrieval", action="store_true")
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--out", type=Path, default=ROOT / "data" / "benchmark" / "eval_dev_10.json")
    args = p.parse_args()
    asyncio.run(main_async(args))


if __name__ == "__main__":
    main()
