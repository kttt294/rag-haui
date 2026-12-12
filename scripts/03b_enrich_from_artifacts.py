"""Cross-link formula_bank.json & spec_tables.json into chunks.jsonl keywords (0B offline enrichment)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai4i_rag.config import settings


def main() -> None:
    pdir = settings.processed_dir
    chunks_path = pdir / "chunks.jsonl"
    chunks = [json.loads(l) for l in chunks_path.open(encoding="utf-8") if l.strip()]

    formulas = json.loads((pdir / "formula_bank.json").read_text(encoding="utf-8")) if (pdir / "formula_bank.json").exists() else []
    specs = json.loads((pdir / "spec_tables.json").read_text(encoding="utf-8")) if (pdir / "spec_tables.json").exists() else []

    # Map book_page -> rich keywords/aliases/formula names
    page_boost: dict[int, set[str]] = {}
    for fm in formulas:
        kws = set(fm.get("keywords", [])) | {fm.get("name", "")}
        for pg in fm.get("book_pages", []):
            if isinstance(pg, int):
                page_boost.setdefault(pg, set()).update(k for k in kws if k)
    for sp in specs:
        kws = set(sp.get("aliases", [])) | {sp.get("entity", ""), sp.get("category", "")}
        for pg in sp.get("book_pages", []):
            if isinstance(pg, int):
                page_boost.setdefault(pg, set()).update(k for k in kws if k)

    enriched_count = 0
    for chk in chunks:
        existing = set(chk.get("keywords", []))
        added: set[str] = set()
        for pg in chk.get("book_pages", []):
            added.update(page_boost.get(pg, ()))
        if added:
            chk["keywords"] = sorted(existing | added)
            enriched_count += 1

    with chunks_path.open("w", encoding="utf-8") as f:
        for chk in chunks:
            f.write(json.dumps(chk, ensure_ascii=False) + "\n")

    print(f"Cross-linked {len(formulas)} formulas + {len(specs)} specs -> enriched {enriched_count}/{len(chunks)} chunks.")


if __name__ == "__main__":
    main()
