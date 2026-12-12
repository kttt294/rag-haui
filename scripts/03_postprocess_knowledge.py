"""Step 3: Merge OCR pages into clean hierarchical Markdown, chunk Parent/Child sections,
and optionally enrich offline with >7B LLM:
  1. Doc2Query (5-8 synthetic Vietnamese/English queries & aliases per chunk) -> 0B boost
  2. spec_tables.json (structured industrial bus/protocol specs) -> 0B lookup
  3. formula_bank.json (all textbook math formulas, constants, units, examples) -> 0B math boost
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OCR_DIR = ROOT / "data" / "ocr_raw"
OUT_DIR = ROOT / "data" / "processed"

PDF_PAGE_RE = re.compile(r"<!--\s*PDF_PAGE:\s*(\d+)\s*-->")
BOOK_PAGE_RE = re.compile(r"<!--\s*BOOK_PAGE:\s*([0-9ivxlcdmIVXLCDM]+)\s*(?:\|\s*HEADER:\s*([^>]+?))?\s*-->")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
CHAPTER_LINE_RE = re.compile(r"^(?:Chương\s+\d+\b.*)", re.IGNORECASE)
SECTION_NUM_RE = re.compile(r"^(\d+\.\d+(?:\.\d+)?)\s+(.+)$")


def normalize_heading_levels(md_text: str) -> str:
    """Ensure consistent Markdown heading hierarchy (# Chương, ## X.Y, ### X.Y.Z)."""
    out_lines: list[str] = []
    for line in md_text.splitlines():
        s = line.strip()
        m = HEADING_RE.match(s)
        if m:
            title = m.group(2).strip()
            if CHAPTER_LINE_RE.match(title):
                out_lines.append(f"# {title}")
                continue
            sm = SECTION_NUM_RE.match(title)
            if sm:
                dots = sm.group(1).count(".")
                level = "##" if dots == 1 else "###"
                out_lines.append(f"{level} {title}")
                continue
        out_lines.append(line)
    return "\n".join(out_lines)


def merge_ocr_pages(ocr_dir: Path) -> tuple[str, list[dict]]:
    md_files = sorted(ocr_dir.glob("page_*.md"))
    if not md_files:
        raise FileNotFoundError(f"No OCR markdown files found in {ocr_dir}. Run scripts/02_ocr_vlm.py first.")

    merged_parts: list[str] = []
    page_records: list[dict] = []

    for f in md_files:
        raw = f.read_text(encoding="utf-8").strip()
        pdf_m = PDF_PAGE_RE.search(raw)
        pdf_page = int(pdf_m.group(1)) if pdf_m else int(re.search(r"(\d+)", f.stem).group(1))
        book_m = BOOK_PAGE_RE.search(raw)
        book_page = int(book_m.group(1)) if (book_m and book_m.group(1).isdigit()) else None
        header_txt = book_m.group(2).strip() if (book_m and book_m.group(2)) else ""

        # Strip page comment tags from body text, re-emit one canonical page marker
        body = PDF_PAGE_RE.sub("", raw)
        body = BOOK_PAGE_RE.sub("", body).strip()
        body = normalize_heading_levels(body)

        marker = f"<!-- PAGE pdf={pdf_page} book={book_page or 'NA'} -->"
        merged_parts.append(f"{marker}\n{body}")
        page_records.append(
            {
                "pdf_page": pdf_page,
                "book_page": book_page,
                "header": header_txt,
                "chars": len(body),
            }
        )

    full_md = "\n\n".join(merged_parts) + "\n"
    return full_md, page_records


def build_hierarchical_chunks(
    full_md: str,
    child_target_chars: int = 1200,
    child_overlap_chars: int = 220,
) -> tuple[list[dict], list[dict]]:
    """Split merged textbook into Parent Sections (by heading) and Child Chunks (overlapping paragraphs)."""
    page_marker_re = re.compile(r"<!--\s*PAGE\s+pdf=(\d+)\s+book=(\S+)\s*-->")

    sections: list[dict] = []
    cur_chapter = "Mở đầu"
    cur_h2 = ""
    cur_h3 = ""
    cur_h4 = ""
    cur_lines: list[str] = []
    cur_pdf_pages: set[int] = set()
    cur_book_pages: set[int] = set()
    last_pdf = 1
    last_book: int | None = None

    def flush_section() -> None:
        text = "\n".join(cur_lines).strip()
        if len(text) < 40:
            return
        crumbs = [c for c in (cur_chapter, cur_h2, cur_h3, cur_h4) if c]
        breadcrumb = " > ".join(crumbs) if crumbs else "Giáo trình Mạng truyền thông công nghiệp"
        sec_id = f"sec_{len(sections)+1:04d}"
        sections.append(
            {
                "section_id": sec_id,
                "chapter": cur_chapter,
                "h2": cur_h2,
                "h3": cur_h3,
                "h4": cur_h4,
                "breadcrumb": breadcrumb,
                "pdf_pages": sorted(cur_pdf_pages) or [last_pdf],
                "book_pages": sorted(cur_book_pages),
                "text": text,
            }
        )

    for line in full_md.splitlines():
        pm = page_marker_re.match(line.strip())
        if pm:
            last_pdf = int(pm.group(1))
            cur_pdf_pages.add(last_pdf)
            if pm.group(2).isdigit():
                last_book = int(pm.group(2))
                cur_book_pages.add(last_book)
            continue

        hm = HEADING_RE.match(line.strip())
        if hm:
            level = len(hm.group(1))
            title = hm.group(2).strip()
            flush_section()
            cur_lines = [line]
            cur_pdf_pages = {last_pdf}
            cur_book_pages = {last_book} if last_book is not None else set()
            if level == 1:
                cur_chapter, cur_h2, cur_h3, cur_h4 = title, "", "", ""
            elif level == 2:
                cur_h2, cur_h3, cur_h4 = title, "", ""
            elif level == 3:
                cur_h3, cur_h4 = title, ""
            else:
                cur_h4 = title
        else:
            cur_lines.append(line)
            cur_pdf_pages.add(last_pdf)
            if last_book is not None:
                cur_book_pages.add(last_book)

    flush_section()

    # Build overlapping child chunks inside each parent section (never splitting tables/formulas mid-line)
    chunks: list[dict] = []
    for sec in sections:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", sec["text"]) if p.strip()]
        buf: list[str] = []
        buf_len = 0

        def emit_chunk(parts: list[str]) -> None:
            body = "\n\n".join(parts).strip()
            if len(body) < 30:
                return
            cid = f"chk_{len(chunks)+1:05d}"
            chunks.append(
                {
                    "chunk_id": cid,
                    "parent_id": sec["section_id"],
                    "chapter": sec["chapter"],
                    "breadcrumb": sec["breadcrumb"],
                    "pdf_pages": sec["pdf_pages"],
                    "book_pages": sec["book_pages"],
                    "text": body,
                    "doc2query": [],
                    "keywords": [],
                }
            )

        for p in paragraphs:
            if buf and (buf_len + len(p) > child_target_chars):
                emit_chunk(buf)
                # Keep trailing overlap paragraphs
                overlap: list[str] = []
                ov_len = 0
                for prev in reversed(buf):
                    if ov_len + len(prev) <= child_overlap_chars or not overlap:
                        overlap.insert(0, prev)
                        ov_len += len(prev)
                    else:
                        break
                buf = overlap
                buf_len = ov_len
            buf.append(p)
            buf_len += len(p)
        if buf:
            emit_chunk(buf)

    return sections, chunks


async def call_llm_json(backend: str, client, model: str, system_prompt: str, user_prompt: str) -> dict | list:
    if backend == "gemini":
        from google.genai import types

        def _call():
            resp = client.models.generate_content(
                model=model,
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0.1,
                    response_mime_type="application/json",
                ),
            )
            return resp.text or "{}"

        raw = await asyncio.to_thread(_call)
    else:
        resp = await client.chat.completions.create(
            model=model,
            temperature=0.1,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        raw = resp.choices[0].message.content or "{}"
    raw = raw.strip()
    m = re.match(r"^```(?:json)?\s*\n(.*)\n```$", raw, flags=re.DOTALL)
    if m:
        raw = m.group(1).strip()
    return json.loads(raw)


async def enrich_offline_artifacts(
    sections: list[dict],
    chunks: list[dict],
    out_dir: Path,
    backend: str,
    model: str,
    base_url: str | None,
    api_key: str | None,
    concurrency: int = 6,
) -> None:
    """Use >7B LLM offline to create Doc2Query, spec_tables.json, and formula_bank.json (0B at inference)."""
    if backend == "gemini":
        from google import genai

        key = api_key or os.getenv("GEMINI_API_KEY")
        if not key:
            raise ValueError("Missing GEMINI_API_KEY for --enrich")
        client = genai.Client(api_key=key)
    else:
        from openai import AsyncOpenAI

        client = AsyncOpenAI(
            base_url=base_url or os.getenv("OPENAI_BASE_URL") or "http://127.0.0.1:8000/v1",
            api_key=api_key or os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY") or "local-key",
            timeout=180.0,
        )

    sem = asyncio.Semaphore(concurrency)

    # 1. Doc2Query per chunk (resumable cache)
    d2q_cache_path = out_dir / "_doc2query_cache.json"
    d2q_cache: dict[str, dict] = (
        json.loads(d2q_cache_path.read_text(encoding="utf-8")) if d2q_cache_path.exists() else {}
    )

    d2q_sys = (
        "Bạn là chuyên gia kỹ thuật Mạng truyền thông công nghiệp. "
        "Từ đoạn giáo trình dưới đây, hãy sinh JSON có 2 trường:\n"
        '{"queries": [5 đến 7 câu hỏi trắc nghiệm ngắn hoặc câu hỏi tìm kiếm bằng tiếng Việt mà đoạn văn này trả lời trực tiếp], '
        '"keywords": [8 đến 15 thuật ngữ/mã chuẩn/từ đồng nghĩa Việt-Anh xuất hiện hoặc liên quan trực tiếp]}. '
        "Chỉ trả về JSON hợp lệ."
    )

    async def enrich_one_chunk(chk: dict) -> None:
        cid = chk["chunk_id"]
        if cid in d2q_cache:
            chk["doc2query"] = d2q_cache[cid].get("queries", [])
            chk["keywords"] = d2q_cache[cid].get("keywords", [])
            return
        async with sem:
            prompt = f"Mục: {chk['breadcrumb']}\nNội dung:\n{chk['text'][:3000]}"
            for _ in range(3):
                try:
                    data = await call_llm_json(backend, client, model, d2q_sys, prompt)
                    d2q_cache[cid] = {
                        "queries": data.get("queries", []) if isinstance(data, dict) else [],
                        "keywords": data.get("keywords", []) if isinstance(data, dict) else [],
                    }
                    chk["doc2query"] = d2q_cache[cid]["queries"]
                    chk["keywords"] = d2q_cache[cid]["keywords"]
                    return
                except Exception as exc:
                    await asyncio.sleep(2.0)
            print(f"[WARN] Doc2Query failed for {cid}")

    print(f"Running offline Doc2Query enrichment on {len(chunks)} chunks...")
    await asyncio.gather(*(enrich_one_chunk(c) for c in chunks))
    d2q_cache_path.write_text(json.dumps(d2q_cache, ensure_ascii=False, indent=2), encoding="utf-8")

    # 2. Extract formula_bank.json & spec_tables.json per chapter
    chapters: dict[str, list[str]] = {}
    for sec in sections:
        chapters.setdefault(sec["chapter"], []).append(
            f"### {sec['breadcrumb']} (trang sách {sec['book_pages']})\n{sec['text']}"
        )

    formula_sys = (
        "Trích xuất TẤT CẢ công thức toán học, hằng số vật lý/kỹ thuật (ví dụ ε, k=0.67, c=3e8, khoảng cách Hamming, "
        "thời gian bit TB, thời gian lan truyền TS, tốc độ truyền, chiều dài cáp tối đa, hiệu suất đường truyền, CRC...) "
        "từ nội dung chương sách dưới đây.\n"
        'Trả về JSON: {"formulas": [{"name": "...", "latex": "...", "python_expr": "...", '
        '"variables": {"var": "ý nghĩa & đơn vị"}, "constants": {"k": "giá trị"}, '
        '"conditions": "...", "example": "...", "book_pages": [..], "keywords": [...]}]}.'
    )
    spec_sys = (
        "Trích xuất TẤT CẢ bảng thông số kỹ thuật, chuẩn mạng, hệ thống bus (PROFIBUS-DP/PA/FMS, CAN, Modbus, AS-i, "
        "Foundation Fieldbus, INTERBUS, DeviceNet, ControlNet, WorldFIP, Ethernet/10BASE-T/2/5, RS-232/422/485, OSI, TCP/IP...) "
        "từ nội dung chương sách dưới đây.\n"
        'Trả về JSON: {"specs": [{"entity": "Tên chuẩn/bus", "aliases": [...], "category": "...", '
        '"osi_layers": "...", "physical_medium": "...", "topology": "...", "access_method": "...", '
        '"baud_rate": "...", "max_distance": "...", "max_nodes": "...", "key_facts": [...], "book_pages": [..]}]}.'
    )

    all_formulas: list[dict] = []
    all_specs: list[dict] = []

    for ch_name, sec_texts in chapters.items():
        ch_body = "\n\n".join(sec_texts)
        # Split very long chapters into ~28k-char windows
        step = 28000
        for start in range(0, len(ch_body), step):
            window = ch_body[start : start + step]
            try:
                f_res = await call_llm_json(
                    backend, client, model, formula_sys, f"Chương: {ch_name}\n\n{window}"
                )
                if isinstance(f_res, dict):
                    all_formulas.extend(f_res.get("formulas", []))
            except Exception as exc:
                print(f"[WARN] Formula extract failed ({ch_name}): {exc}")

            try:
                s_res = await call_llm_json(
                    backend, client, model, spec_sys, f"Chương: {ch_name}\n\n{window}"
                )
                if isinstance(s_res, dict):
                    all_specs.extend(s_res.get("specs", []))
            except Exception as exc:
                print(f"[WARN] Spec extract failed ({ch_name}): {exc}")

    (out_dir / "formula_bank.json").write_text(
        json.dumps(all_formulas, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out_dir / "spec_tables.json").write_text(
        json.dumps(all_specs, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Saved {len(all_formulas)} formulas and {len(all_specs)} structured specs.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Postprocess OCR Markdown and build offline knowledge artifacts.")
    parser.add_argument("--ocr-dir", type=Path, default=OCR_DIR)
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR)
    parser.add_argument("--enrich", action="store_true", help="Run >7B offline Doc2Query + Formula/Spec extraction")
    parser.add_argument("--backend", choices=["gemini", "openai_compat"], default="gemini")
    parser.add_argument("--model", type=str, default="gemini-2.5-pro")
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--api-key", type=str, default=None)
    parser.add_argument("--concurrency", type=int, default=6)
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    full_md, page_records = merge_ocr_pages(args.ocr_dir)
    (args.out_dir / "book_clean.md").write_text(full_md, encoding="utf-8")
    (args.out_dir / "pages_meta.json").write_text(
        json.dumps(page_records, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    sections, chunks = build_hierarchical_chunks(full_md)
    print(f"Built {len(sections)} parent sections and {len(chunks)} child chunks from {len(page_records)} pages.")

    if args.enrich:
        asyncio.run(
            enrich_offline_artifacts(
                sections=sections,
                chunks=chunks,
                out_dir=args.out_dir,
                backend=args.backend,
                model=args.model,
                base_url=args.base_url,
                api_key=args.api_key,
                concurrency=args.concurrency,
            )
        )

    with (args.out_dir / "sections.jsonl").open("w", encoding="utf-8") as f:
        for s in sections:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    with (args.out_dir / "chunks.jsonl").open("w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"Saved processed knowledge base to {args.out_dir}")


if __name__ == "__main__":
    main()
