"""Step 4: Build offline BM25 + Dense Vector Index (Qwen3-Embedding-0.6B) for fast (<10ms) retrieval.

Uses a pure NumPy float32 L2-normalized embedding matrix (zero FAISS/Chroma Docker headaches;
matrix multiply for ~1,000 textbook chunks takes <1 millisecond!).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from docsolver.bm25 import TechnicalBM25
from docsolver.config import settings


def load_jsonl(path: Path) -> list[dict]:
    items = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                items.append(json.loads(line))
    return items


def build_chunk_index_text(chk: dict) -> str:
    """Compose rich passage text for embedding (breadcrumb + body + Doc2Query)."""
    parts = [f"[{chk.get('breadcrumb', '')}]", chk.get("text", "")]
    if chk.get("doc2query"):
        parts.append("Câu hỏi liên quan: " + " | ".join(chk["doc2query"]))
    if chk.get("keywords"):
        parts.append("Từ khóa: " + ", ".join(chk["keywords"]))
    return "\n".join(parts)


def encode_dense(texts: list[str], model_path: str, batch_size: int = 16, device: str = "auto") -> np.ndarray:
    import torch
    from transformers import AutoModel, AutoTokenizer

    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cuda":
        major, _ = torch.cuda.get_device_capability()
        dtype = torch.bfloat16 if major >= 8 else torch.float16
    else:
        dtype = torch.float32

    print(f"Loading embedding model {model_path} on {device} ({dtype})...")
    tokenizer = AutoTokenizer.from_pretrained(model_path, padding_side="left")
    model = AutoModel.from_pretrained(model_path, torch_dtype=dtype).to(device)
    model.eval()

    def last_token_pool(last_hidden_states: torch.Tensor, attention_mask: torch.Tensor) -> torch.Tensor:
        left_padding = attention_mask[:, -1].sum() == attention_mask.shape[0]
        if left_padding:
            return last_hidden_states[:, -1]
        seq_lens = attention_mask.sum(dim=1) - 1
        batch_idx = torch.arange(last_hidden_states.shape[0], device=last_hidden_states.device)
        return last_hidden_states[batch_idx, seq_lens]

    all_vecs: list[np.ndarray] = []
    with torch.no_grad():
        for i in range(0, len(texts), batch_size):
            batch = texts[i : i + batch_size]
            enc = tokenizer(
                batch,
                padding=True,
                truncation=True,
                max_length=1024,
                return_tensors="pt",
            ).to(device)
            out = model(**enc)
            if "qwen" in model_path.lower():
                emb = last_token_pool(out.last_hidden_state, enc["attention_mask"])
            else:
                # CLS / mean pooling for BGE-M3 or E5
                emb = out.last_hidden_state[:, 0]
            emb = torch.nn.functional.normalize(emb.float(), p=2, dim=-1)
            all_vecs.append(emb.cpu().numpy().astype(np.float32))
            if (i + batch_size) % 160 == 0 or (i + batch_size) >= len(texts):
                print(f"  Embedded {min(i + batch_size, len(texts))}/{len(texts)} chunks")

    return np.vstack(all_vecs)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build offline BM25 + Dense Vector index.")
    parser.add_argument("--processed-dir", type=Path, default=settings.processed_dir)
    parser.add_argument("--index-dir", type=Path, default=settings.index_dir)
    parser.add_argument("--embedding-model", type=str, default=settings.resolve_model_path(settings.embedding_model_id))
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--device", type=str, default="auto")
    parser.add_argument("--bm25-only", action="store_true", help="Skip dense embeddings (CPU quick test)")
    args = parser.parse_args()

    chunks_path = args.processed_dir / "chunks.jsonl"
    if not chunks_path.exists():
        raise FileNotFoundError(f"Missing {chunks_path}. Run scripts/03_postprocess_knowledge.py first.")

    chunks = load_jsonl(chunks_path)
    args.index_dir.mkdir(parents=True, exist_ok=True)

    # 1. Build Technical Field-Weighted BM25 (0B params)
    bm25_docs = []
    for c in chunks:
        d2q_str = " ".join(c.get("doc2query", [])) + " " + " ".join(c.get("keywords", []))
        bm25_docs.append((c["chunk_id"], c.get("breadcrumb", ""), d2q_str, c.get("text", "")))
    bm25 = TechnicalBM25().fit(bm25_docs)
    bm25.save(args.index_dir / "bm25_index.pkl")
    print(f"Saved BM25 index ({len(chunks)} chunks) -> {args.index_dir / 'bm25_index.pkl'}")

    # Save ordered chunk IDs
    (args.index_dir / "chunk_ids.json").write_text(
        json.dumps([c["chunk_id"] for c in chunks], ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # 2. Build Dense Embeddings (Qwen3-Embedding-0.6B)
    if not args.bm25_only:
        passages = [build_chunk_index_text(c) for c in chunks]
        vecs = encode_dense(passages, args.embedding_model, batch_size=args.batch_size, device=args.device)
        np.save(args.index_dir / "dense_embeddings.npy", vecs)
        meta = {
            "embedding_model": args.embedding_model,
            "num_chunks": int(vecs.shape[0]),
            "dim": int(vecs.shape[1]),
        }
        (args.index_dir / "dense_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        print(f"Saved dense embeddings shape={vecs.shape} -> {args.index_dir / 'dense_embeddings.npy'}")


if __name__ == "__main__":
    main()
