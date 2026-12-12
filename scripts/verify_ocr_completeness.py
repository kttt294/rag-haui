"""Verify completeness and structural quality of all 271 OCR'd pages in data/ocr_raw/."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OCR_DIR = ROOT / "data" / "ocr_raw"
TOTAL_PAGES = 271


def main() -> None:
    missing: list[int] = []
    too_short: list[tuple[int, int]] = []
    missing_tag: list[int] = []
    figure_count = 0
    table_pages = 0
    formula_pages = 0
    total_chars = 0

    for p in range(1, TOTAL_PAGES + 1):
        f = OCR_DIR / f"page_{p:03d}.md"
        if not f.exists():
            missing.append(p)
            continue
        txt = f.read_text(encoding="utf-8").strip()
        total_chars += len(txt)
        if f"PDF_PAGE: {p}" not in txt:
            missing_tag.append(p)
        if len(txt) < 100 and "EMPTY_PAGE" not in txt and p > 5:
            too_short.append((p, len(txt)))
        figure_count += len(re.findall(r"\[HÌNH VẼ", txt, re.IGNORECASE))
        if re.search(r"^\s*\|.+\|\s*$", txt, re.MULTILINE):
            table_pages += 1
        if "$" in txt:
            formula_pages += 1

    done = TOTAL_PAGES - len(missing)
    print(f"=== OCR COMPLETENESS CHECK ({done}/{TOTAL_PAGES} pages) ===")
    print(f"Total characters   : {total_chars:,}")
    print(f"Figure descriptions: {figure_count}")
    print(f"Pages with tables  : {table_pages}")
    print(f"Pages with LaTeX   : {formula_pages}")
    if missing:
        print(f"MISSING ({len(missing)}): {missing[:30]}{' ...' if len(missing) > 30 else ''}")
    if too_short:
        print(f"SUSPICIOUSLY SHORT ({len(too_short)}): {too_short[:20]}")
    if missing_tag:
        print(f"MISSING PDF_PAGE TAG ({len(missing_tag)}): {missing_tag[:20]}")

    if not missing and not too_short:
        print("STATUS: ALL 271 PAGES COMPLETE & READY FOR STEP 3 (03_postprocess_knowledge.py)!")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
