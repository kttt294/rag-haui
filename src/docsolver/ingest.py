"""General-purpose document ingestion & index builder for DocSolver.

Turns any directory or file (.md, .txt, or optional .pdf via PyMuPDF) into:
  - data/processed/sections.jsonl   (Parent sections by heading hierarchy)
  - data/processed/chunks.jsonl     (Overlapping child chunks with breadcrumbs)
  - data/index/bm25.pkl             (Zero-dependency technical BM25 index)
  - data/index/chunk_ids.json       (Canonical chunk ordering)
  - data/index/dense_embeddings.npy (Optional dense embeddings when --dense is enabled)
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from .bm25 import TechnicalBM25
from .config import Settings

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def _read_source_file(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in (".md", ".txt", ".rst"):
        return path.read_text(encoding="utf-8", errors="replace")
    if ext == ".pdf":
        try:
            import fitz  # PyMuPDF
        except ImportError as exc:
            raise RuntimeError(
                "PDF ingestion requires PyMuPDF. Install with: pip install 'docsolver[pdf]'"
            ) from exc
        doc = fitz.open(str(path))
        pages = [f"## Page {i + 1}\n\n{page.get_text('text').strip()}" for i, page in enumerate(doc)]
        doc.close()
        return "\n\n".join(pages)
    return ""


def _split_markdown_sections(text: str, doc_title: str) -> list[dict[str, Any]]:
    """Split Markdown/plain text into hierarchical parent sections."""
    lines = text.splitlines()
    stack: list[tuple[int, str]] = [(0, doc_title)]
    sections: list[dict[str, Any]] = []
    cur_lines: list[str] = []
    cur_breadcrumb = doc_title

    def _flush() -> None:
        body = "\n".join(cur_lines).strip()
        if body:
            sec_id = f"{re.sub(r'[^a-zA-Z0-9]+', '_', doc_title.lower()).strip('_')}_sec_{len(sections) + 1:04d}"
            sections.append(
                {
                    "section_id": sec_id,
                    "breadcrumb": cur_breadcrumb,
                    "book_pages": [],
                    "pdf_pages": [],
                    "text": body,
                }
            )

    for ln in lines:
        m = _HEADING_RE.match(ln)
        if m:
            _flush()
            cur_lines = []
            lvl = len(m.group(1))
            title = m.group(2).strip()
            while stack and stack[-1][0] >= lvl:
                stack.pop()
            stack.append((lvl, title))
            cur_breadcrumb = " > ".join(t for _, t in stack)
        else:
            cur_lines.append(ln)
    _flush()
    return sections


def _chunk_section(section: dict[str, Any], max_chars: int = 1200, overlap: int = 180) -> list[dict[str, Any]]:
    """Split a parent section into overlapping child chunks while preserving paragraphs."""
    text = section["text"]
    if len(text) <= max_chars:
        return [
            {
                "chunk_id": f"{section['section_id']}_c01",
                "parent_id": section["section_id"],
                "breadcrumb": section["breadcrumb"],
                "book_pages": section.get("book_pages", []),
                "pdf_pages": section.get("pdf_pages", []),
                "text": text,
                "doc2query": [],
                "keywords": [],
            }
        ]

    paras = [p.strip() for p in re.split(r"\n{2,}", text) if p.strip()]
    chunks: list[dict[str, Any]] = []
    buf = ""

    def _emit(chunk_text: str) -> None:
        chunks.append(
            {
                "chunk_id": f"{section['section_id']}_c{len(chunks) + 1:02d}",
                "parent_id": section["section_id"],
                "breadcrumb": section["breadcrumb"],
                "book_pages": section.get("book_pages", []),
                "pdf_pages": section.get("pdf_pages", []),
                "text": chunk_text.strip(),
                "doc2query": [],
                "keywords": [],
            }
        )

    for p in paras:
        if len(buf) + len(p) + 2 <= max_chars:
            buf = (buf + "\n\n" + p).strip()
        else:
            if buf:
                _emit(buf)
                tail = buf[-overlap:] if overlap > 0 and len(buf) > overlap else ""
                buf = (tail + "\n\n" + p).strip()
            else:
                # Single very long paragraph: hard slice with overlap
                start = 0
                while start < len(p):
                    _emit(p[start : start + max_chars])
                    start += max(1, max_chars - overlap)
                buf = ""
    if buf:
        _emit(buf)
    return chunks


def ingest_documents(
    input_path: str | Path,
    cfg: Settings | None = None,
    chunk_size: int = 1200,
    chunk_overlap: int = 180,
    build_dense: bool = False,
) -> dict[str, int]:
    """Ingest a file or directory of .md/.txt/.pdf documents and build DocSolver indices."""
    cfg = cfg or Settings()
    src = Path(input_path)
    if not src.exists():
        raise FileNotFoundError(f"Input path not found: {src}")

    files = [src] if src.is_file() else sorted(
        p for p in src.rglob("*") if p.is_file() and p.suffix.lower() in (".md", ".txt", ".rst", ".pdf")
    )
    if not files:
        raise ValueError(f"No supported documents (.md, .txt, .pdf) found in {src}")

    all_sections: list[dict[str, Any]] = []
    all_chunks: list[dict[str, Any]] = []

    for f in files:
        raw = _read_source_file(f)
        if not raw.strip():
            continue
        secs = _split_markdown_sections(raw, doc_title=f.stem)
        all_sections.extend(secs)
        for s in secs:
            all_chunks.extend(_chunk_section(s, max_chars=chunk_size, overlap=chunk_overlap))

    cfg.processed_dir.mkdir(parents=True, exist_ok=True)
    cfg.index_dir.mkdir(parents=True, exist_ok=True)

    (cfg.processed_dir / "sections.jsonl").write_text(
        "\n".join(json.dumps(s, ensure_ascii=False) for s in all_sections) + "\n",
        encoding="utf-8",
    )
    (cfg.processed_dir / "chunks.jsonl").write_text(
        "\n".join(json.dumps(c, ensure_ascii=False) for c in all_chunks) + "\n",
        encoding="utf-8",
    )

    docs = [
        (c["chunk_id"], c.get("breadcrumb", ""), "", c.get("text", ""))
        for c in all_chunks
    ]
    bm25 = TechnicalBM25().fit(docs)
    bm25.save(cfg.index_dir / "bm25_index.pkl")
    (cfg.index_dir / "chunk_ids.json").write_text(
        json.dumps([c["chunk_id"] for c in all_chunks], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    dense_built = 0
    if build_dense and all_chunks:
        import numpy as np
        from .retriever import LocalDenseEncoder

        emb_path = cfg.resolve_model_path(cfg.embedding_model_id)
        encoder = LocalDenseEncoder(emb_path, device=cfg.device)
        texts = [f"[{c['breadcrumb']}]\n{c['text']}" for c in all_chunks]
        vecs = encoder.encode_passages(texts)
        np.save(cfg.index_dir / "dense_embeddings.npy", vecs)
        dense_built = len(vecs)

    return {
        "files": len(files),
        "sections": len(all_sections),
        "chunks": len(all_chunks),
        "dense_vectors": dense_built,
    }
