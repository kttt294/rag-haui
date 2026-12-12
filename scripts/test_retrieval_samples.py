"""Quick diagnostic: check retrieved passages for all 10 official BTC sample questions."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai4i_rag.config import settings
from ai4i_rag.parser import parse_question
from ai4i_rag.retriever import HybridRetriever


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--neural", action="store_true", help="Load Dense + Reranker models")
    args = parser.parse_args()

    ret = HybridRetriever(settings)
    ret.load(load_neural=args.neural)
    samples = json.loads((ROOT / "data" / "benchmark" / "sample_10_official.json").read_text(encoding="utf-8"))

    for s in samples:
        pq = parse_question(raw_text=s["raw_text"])
        ctx = ret.retrieve(pq)
        print(f"\n[{s['id']}] ({pq.question_type} | calc={pq.needs_calculation} | entities={pq.entities})")
        print(f"  Q: {pq.question[:110]}")
        print(f"  Specs matched: {[x.get('entity') for x in ctx.matched_specs]} | Formulas matched: {[x.get('name') for x in ctx.matched_formulas]}")
        for rank, p in enumerate(ctx.passages[:3], 1):
            print(f"    #{rank} [{p['breadcrumb']}] pages={p['book_pages'][:4]} score={p['score']}")


if __name__ == "__main__":
    main()
