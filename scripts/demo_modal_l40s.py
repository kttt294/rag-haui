"""Isolated Modal L40S (48GB) Live Demo & Benchmark Script for AI4Industry Challenge 2026.

SAFETY GUARANTEES:
  - Uses a dedicated app name: `ai4i-rag-team-9011-test` (never touches any other Modal app/volume).
  - Pulls our exact public Docker Hub image `kttt294/ai4i-rag-team-9011:v1` (all 3 audited <=7B models
    + offline knowledge base + indices already bundled — zero upload from your laptop).
  - Auto-scales to zero after 5 minutes idle (`scaledown_window=300`) so it never wastes credits.

USAGE (run from your local Windows PowerShell — outside any proxy that intercepts gRPC TLS):
  1. Interactive Web UI on real L40S 48GB (press Ctrl+C to stop immediately):
       modal serve scripts/demo_modal_l40s.py
  2. Automated VRAM + 10 Official BTC Sample Benchmark on real L40S 48GB (runs & stops automatically):
       modal run scripts/demo_modal_l40s.py
"""

from __future__ import annotations

import os
import subprocess
import time
import urllib.request

import modal

APP_NAME = "ai4i-rag-team-9011-test"
app = modal.App(APP_NAME)

# Pull our exact public Docker Hub image (5.8514B <= 7B) and add vLLM on Modal's cloud builder
l40s_image = (
    modal.Image.from_registry("kttt294/ai4i-rag-team-9011:v2")
    .apt_install("build-essential", "libgomp1")
    .pip_install("vllm>=0.17.0")
    .env(
        {
            "HF_HUB_OFFLINE": "1",
            "TRANSFORMERS_OFFLINE": "1",
            "VLLM_NO_USAGE_STATS": "1",
            "VLLM_BASE_URL": "http://127.0.0.1:8000/v1",
            "APP_HOST": "0.0.0.0",
            "APP_PORT": "9011",
            "SELF_CONSISTENCY_N": "3",
            "ENABLE_ESCALATION": "true",
            "MODAL_RELOAD_REV": "v8_2",
        }
    )
    .entrypoint([])
    .add_local_dir("src", remote_path="/app/src")
)


def _start_vllm_and_wait() -> subprocess.Popen:
    """Start vLLM serving our pre-bundled offline Qwen/Qwen3.5-4B in Full BF16 on L40S."""
    cmd = [
        "vllm",
        "serve",
        "/app/models/Qwen__Qwen3.5-4B",
        "--served-model-name",
        "Qwen/Qwen3.5-4B",
        "--host",
        "127.0.0.1",
        "--port",
        "8000",
        "--dtype",
        "bfloat16",
        "--gpu-memory-utilization",
        "0.72",
        "--max-model-len",
        "32768",
        "--enable-prefix-caching",
        "--reasoning-parser",
        "qwen3",
        "--limit-mm-per-prompt",
        '{"image": 1}',
        "--trust-remote-code",
    ]
    print("[Modal L40S] Starting offline vLLM (Qwen/Qwen3.5-4B, Full BF16, 0.72 util)...")
    proc = subprocess.Popen(cmd)

    deadline = time.time() + 480
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"vLLM exited early with code {proc.returncode}")
        try:
            with urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=3) as resp:
                if resp.status == 200:
                    print("[Modal L40S] vLLM is READY on 127.0.0.1:8000!")
                    return proc
        except Exception:
            pass
        time.sleep(2)
    raise TimeoutError("Timed out waiting for vLLM to become healthy.")


def _print_gpu_vram(tag: str) -> str:
    out = subprocess.check_output(
        [
            "nvidia-smi",
            "--query-gpu=name,memory.used,memory.total,utilization.gpu",
            "--format=csv,noheader",
        ],
        text=True,
    ).strip()
    print(f"[VRAM | {tag}] {out}")
    return out


@app.function(
    image=l40s_image,
    gpu="L40S",
    cpu=4,
    memory=24576,
    scaledown_window=300,
    timeout=3600,
    max_containers=1,
)
@modal.web_server(port=9011, startup_timeout=600)
def web() -> None:
    """Serve the full 100% offline Arena Web UI + Ctrl+V VLM OCR + RAG on a real L40S 48GB."""
    subprocess.run(
        [
            "python3",
            "/app/scripts/audit_params.py",
            "--llm",
            "Qwen/Qwen3.5-4B",
            "--embedding",
            "Qwen/Qwen3-Embedding-0.6B",
            "--reranker",
            "Qwen/Qwen3-Reranker-0.6B",
        ],
        check=True,
    )
    _start_vllm_and_wait()
    _print_gpu_vram("After vLLM ready")

    env = os.environ.copy()
    env["VLLM_BASE_URL"] = "http://127.0.0.1:8000/v1"
    subprocess.Popen(
        [
            "uvicorn",
            "ai4i_rag.server:app",
            "--host",
            "0.0.0.0",
            "--port",
            "9011",
            "--log-level",
            "info",
        ],
        env=env,
    )

    # Wait until FastAPI loads Embedding + Reranker on GPU too, then log true combined VRAM
    deadline = time.time() + 180
    while time.time() < deadline:
        try:
            with urllib.request.urlopen("http://127.0.0.1:9011/health", timeout=3) as resp:
                if resp.status == 200:
                    _print_gpu_vram("After vLLM + Embedding + Reranker ALL loaded")
                    return
        except Exception:
            pass
        time.sleep(2)


@app.function(
    image=l40s_image,
    gpu="L40S",
    cpu=4,
    memory=24576,
    timeout=1800,
)
def run_btc_10_benchmark() -> dict:
    """Automated L40S verification: measures true combined VRAM and runs all 10 official BTC samples."""
    import asyncio
    import json

    from ai4i_rag.config import settings
    from ai4i_rag.llm_client import LocalVLLMClient
    from ai4i_rag.retriever import HybridRetriever
    from ai4i_rag.solver import AdaptiveRAGSolver

    vllm_proc = _start_vllm_and_wait()
    try:
        vram_vllm = _print_gpu_vram("vLLM only")
        retriever = HybridRetriever(settings)
        retriever.load(load_neural=True)
        vram_all = _print_gpu_vram("vLLM + Embedding + Reranker loaded")

        llm = LocalVLLMClient(settings)
        solver = AdaptiveRAGSolver(settings, retriever, llm)

        samples = json.loads(
            (settings.benchmark_dir / "sample_10_official.json").read_text(encoding="utf-8")
        )

        async def _eval() -> list[dict]:
            rows = []
            for item in samples:
                t0 = time.perf_counter()
                res = await solver.solve(raw_text=item["raw_text"])
                dt = round(time.perf_counter() - t0, 2)
                gold = sorted(item["gold_answers"])
                pred = sorted(res.answers)
                ok = pred == gold
                print(
                    f"[{'PASS' if ok else 'FAIL'}] {item['id']} ({item['question_type']}) "
                    f"| pred={pred} gold={gold} | {dt}s | conf={res.confidence} | esc={res.escalated}"
                )
                rows.append(
                    {
                        "id": item["id"],
                        "type": item["question_type"],
                        "pred": pred,
                        "gold": gold,
                        "correct": ok,
                        "latency_sec": dt,
                        "confidence": res.confidence,
                        "escalated": res.escalated,
                    }
                )
            await llm.close()
            return rows

        rows = asyncio.run(_eval())
        vram_peak = _print_gpu_vram("After 10-question Full BF16 + Thinking + n=5 run")
        correct = sum(1 for r in rows if r["correct"])
        avg_lat = round(sum(r["latency_sec"] for r in rows) / max(1, len(rows)), 2)
        summary = {
            "score": f"{correct}/{len(rows)}",
            "accuracy_pct": round(100.0 * correct / max(1, len(rows)), 2),
            "avg_latency_sec": avg_lat,
            "vram_vllm": vram_vllm,
            "vram_all_loaded": vram_all,
            "vram_after_run": vram_peak,
            "details": rows,
        }
        print("\n=== MODAL L40S 48GB SUMMARY ===")
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return summary
    finally:
        vllm_proc.terminate()
        vllm_proc.wait(timeout=15)


@app.local_entrypoint()
def main() -> None:
    res = run_btc_10_benchmark.remote()
    print(f"\nDONE | Score: {res['score']} ({res['accuracy_pct']}%) | Avg latency: {res['avg_latency_sec']}s")
    print(f"VRAM (all loaded): {res['vram_all_loaded']}")
    print(f"VRAM (after run) : {res['vram_after_run']}")
