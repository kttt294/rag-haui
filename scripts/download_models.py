"""Download all <=7B offline inference models locally before Docker packaging."""

from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

# Avoid flaky HuggingFace Xet middleware errors on some networks
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from docsolver.config import settings


def download_with_retry(repo_id: str, local_dir: Path, retries: int = 5) -> None:
    from huggingface_hub import snapshot_download

    for attempt in range(1, retries + 1):
        try:
            snapshot_download(
                repo_id=repo_id,
                local_dir=str(local_dir),
                max_workers=2,
                ignore_patterns=["*.gguf", "*.msgpack", "*.h5", "*.ot"],
            )
            return
        except Exception as exc:
            if attempt == retries:
                raise
            wait_s = min(30, 4 * attempt)
            print(f"[WARN] {repo_id} attempt {attempt}/{retries} failed ({exc}); retrying in {wait_s}s...", flush=True)
            time.sleep(wait_s)


def main() -> None:
    parser = argparse.ArgumentParser(description="Pre-download <=7B HuggingFace models for offline Docker.")
    parser.add_argument("--models-dir", type=Path, default=settings.models_dir)
    parser.add_argument("--llm", type=str, default=settings.llm_model_id)
    parser.add_argument("--embedding", type=str, default=settings.embedding_model_id)
    parser.add_argument("--reranker", type=str, default=settings.reranker_model_id)
    parser.add_argument("--skip-llm", action="store_true", help="Download only embedding + reranker first")
    args = parser.parse_args()

    args.models_dir.mkdir(parents=True, exist_ok=True)
    targets = [
        ("Embedding", args.embedding),
        ("Reranker", args.reranker),
    ]
    if not args.skip_llm:
        targets.append(("LLM", args.llm))

    for role, model_id in targets:
        local_dir = args.models_dir / model_id.replace("/", "__")
        print(f"Downloading {role}: {model_id} -> {local_dir}", flush=True)
        download_with_retry(model_id, local_dir)
        print(f"  [OK] {role} downloaded.", flush=True)

    print("All requested offline models downloaded successfully! Run scripts/audit_params.py to verify <= 7.0B.", flush=True)


if __name__ == "__main__":
    main()
