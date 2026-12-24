"""Official Parameter Audit Script for AI4Industry Challenge 2026 (Strict <= 7.0B Total Inference Budget).

Counts EXACT tensor parameter totals directly from local safetensors headers (fast, zero GPU needed!)
or HuggingFace config/weights for EVERY model in the inference pipeline:
    Total = Params(LLM) + Params(Embedding) + Params(Reranker) <= 7,000,000,000
Outputs data/param_audit_report.json and a clean Markdown table for the Technical Report.
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from docsolver.config import settings


def count_safetensors_dir(model_dir: Path) -> int | None:
    """Read exact tensor shapes from *.safetensors headers without loading weights into RAM."""
    files = sorted(model_dir.glob("*.safetensors"))
    if not files:
        return None
    total = 0
    for sf in files:
        with sf.open("rb") as f:
            header_len = struct.unpack("<Q", f.read(8))[0]
            header = json.loads(f.read(header_len).decode("utf-8"))
        for k, meta in header.items():
            if k == "__metadata__":
                continue
            shape = meta.get("shape", [])
            if shape:
                total += math.prod(int(d) for d in shape)
    return total


def count_from_hf_hub_metadata(model_id: str) -> int | None:
    """Fallback when local weights are not downloaded yet: query HuggingFace safetensors metadata."""
    try:
        from huggingface_hub import HfApi

        info = HfApi().model_info(model_id)
        if info.safetensors and getattr(info.safetensors, "total", None):
            return int(info.safetensors.total)
    except Exception:
        pass
    return None


def audit_model(role: str, model_id: str) -> dict:
    resolved = Path(settings.resolve_model_path(model_id))
    method = "local_safetensors"
    count = count_safetensors_dir(resolved) if resolved.is_dir() else None
    if count is None:
        method = "huggingface_hub_metadata"
        count = count_from_hf_hub_metadata(model_id)
    return {
        "role": role,
        "model_id": model_id,
        "resolved_path": str(resolved),
        "exact_parameters": count,
        "parameters_billions": round(count / 1e9, 4) if count is not None else None,
        "method": method,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify total inference pipeline parameters <= 7.0B.")
    parser.add_argument("--llm", type=str, default=settings.llm_model_id)
    parser.add_argument("--embedding", type=str, default=settings.embedding_model_id)
    parser.add_argument("--reranker", type=str, default=settings.reranker_model_id)
    parser.add_argument("--out", type=Path, default=settings.data_dir / "param_audit_report.json")
    args = parser.parse_args()

    entries = [
        audit_model("LLM (Reasoning / Solver)", args.llm),
        audit_model("Embedding (Query Encoder)", args.embedding),
        audit_model("Reranker (Cross-Encoder)", args.reranker),
        {
            "role": "BM25 + Spec/Formula DB + Python Math Sandbox",
            "model_id": "non-neural / symbolic",
            "resolved_path": "built-in",
            "exact_parameters": 0,
            "parameters_billions": 0.0,
            "method": "symbolic",
        },
    ]

    unknown = [e["model_id"] for e in entries if e["exact_parameters"] is None]
    total_params = sum(e["exact_parameters"] or 0 for e in entries)
    compliant = (not unknown) and (total_params <= settings.max_total_params)

    report = {
        "max_allowed_parameters": settings.max_total_params,
        "total_inference_parameters": total_params,
        "total_inference_billions": round(total_params / 1e9, 4),
        "headroom_billions": round((settings.max_total_params - total_params) / 1e9, 4),
        "compliant_le_7B": compliant,
        "unknown_models": unknown,
        "components": entries,
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print("\n=== AI4INDUSTRY 2026 — INFERENCE PARAMETER AUDIT (<= 7.0B RULE) ===")
    print(f"{'Role':<42} | {'Model':<30} | {'Params (B)':>10} | {'Source'}")
    print("-" * 105)
    for e in entries:
        pb = f"{e['parameters_billions']:.4f}B" if e["parameters_billions"] is not None else "UNKNOWN"
        print(f"{e['role']:<42} | {e['model_id']:<30} | {pb:>10} | {e['method']}")
    print("-" * 105)
    print(
        f"TOTAL INFERENCE PARAMS: {total_params:,} ({report['total_inference_billions']:.4f}B) "
        f"| LIMIT: 7.0000B | COMPLIANT: {'PASS' if compliant else 'FAIL / INCOMPLETE'}"
    )
    print(f"Report saved to {args.out}\n")

    if not compliant:
        sys.exit(1)


if __name__ == "__main__":
    main()
