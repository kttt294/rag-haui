"""Step 2: High-precision VLM OCR (>7B allowed in Preprocess!) for all 271 scanned pages.

Supports multiple backends seamlessly:
  - gemini        : Google Gemini API (e.g. gemini-2.5-pro / gemini-2.5-flash)
  - openai_compat : OpenAI, OpenRouter, or local/L40S vLLM serving Qwen2.5-VL-72B / Qwen3-VL-32B

Features:
  - Resumable per-page checkpoints in data/ocr_raw/page_XXX.md
  - Async concurrency with exponential backoff retry
  - Engineering textbook prompt preserving headings, LaTeX formulas, Markdown tables, and figure descriptions
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import json
import os
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PAGES_DIR = ROOT / "data" / "pages"
DEFAULT_OCR_DIR = ROOT / "data" / "ocr_raw"

OCR_SYSTEM_PROMPT = """Bạn là chuyên gia OCR và biên tập giáo trình kỹ thuật tiếng Việt (chuyên ngành Mạng truyền thông công nghiệp & Tự động hóa).
Hãy chuyển trang sách scan thành Markdown sạch, chính xác 100%, tuân thủ nghiêm ngặt các quy tắc sau:

1. CHÍNH XÁC TUYỆT ĐỐI:
   - Giữ nguyên toàn bộ dấu tiếng Việt, thuật ngữ tiếng Anh chuyên ngành và mã chuẩn kỹ thuật (ví dụ: PROFIBUS-DP, PROFIBUS-PA, PROFIBUS-FMS, RS-485, RS-485-IS, RS-232, IEC 61158, 10BASE-T, 10BASE2, 10BASE5, CSMA/CD, CSMA/CA, AS-i, CAN, Modbus, Foundation Fieldbus, INTERBUS, DeviceNet, ControlNet, WorldFIP, MBP, FDL, LLI, CRC, Hamming, NRZ, Manchester, S7-300, CP 342-2...).
   - Giữ nguyên mọi con số, đơn vị đo (kbit/s, Mbit/s, μs, ms, m, km, Ω, V, mA, Hz...), dấu phủ định/so sánh ("không", "chủ yếu", "tối đa", "tối thiểu", "nhỏ hơn", "lớn hơn").

2. PHÂN CẤP TIÊU ĐỀ & SỐ TRANG:
   - Nếu đầu trang có dòng tiêu đề lặp lại kèm số trang sách (ví dụ: "66   Chương 2: Cơ sở kỹ thuật"), hãy ghi ở dòng đầu tiên đúng dạng:
     `<!-- BOOK_PAGE: 66 | HEADER: Chương 2: Cơ sở kỹ thuật -->`
     và KHÔNG chèn dòng header đó vào giữa đoạn văn.
   - Dùng Markdown headings chuẩn cho mục lục/tiêu đề chính trong nội dung:
     - `# Chương X: ...`
     - `## X.Y ...`
     - `### X.Y.Z ...`
     - `#### Tiểu mục in đậm`

3. CÔNG THỨC TOÁN HỌC:
   - Chuyển toàn bộ công thức sang LaTeX chuẩn (`$...$` cho inline, `$$...$$` cho công thức đứng riêng dòng).
   - Giữ nguyên ký hiệu chỉ số dưới/trên như $T_B$, $T_S$, $v_s$, $\\varepsilon$, $\\mu s$, $k = 0,67$.

4. BẢNG BIỂU:
   - Chuyển thành Markdown Table nguyên vẹn, không gộp/rớt cột, giữ nguyên tiêu đề cột và giá trị từng ô.

5. HÌNH VẼ & SƠ ĐỒ:
   - Với mỗi hình vẽ (ví dụ `Hình 4.28: Ví dụ cấu hình mạng AS-i`), hãy tạo block mô tả chi tiết như sau:
     ```
     > **[HÌNH VẼ - Hình X.Y: <tên hình>]**
     > - Các khối/thành phần và nhãn chữ trong hình: ...
     > - Kết nối / luồng dữ liệu / cấu trúc / thông số thể hiện trong hình: ...
     ```

6. CHỈ TRẢ VỀ NỘI DUNG MARKDOWN CỦA TRANG SÁCH, KHÔNG giải thích thêm, KHÔNG bọc toàn bộ câu trả lời trong thẻ ```markdown."""


def parse_page_range(spec: str | None, total_files: int) -> list[int]:
    if not spec:
        return list(range(1, total_files + 1))
    pages: set[int] = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            pages.update(range(int(a), int(b) + 1))
        else:
            pages.add(int(part))
    return sorted(p for p in pages if 1 <= p <= total_files)


def clean_markdown_fences(text: str) -> str:
    text = text.strip()
    m = re.match(r"^```(?:markdown|md)?\s*\n(.*)\n```$", text, flags=re.DOTALL)
    if m:
        return m.group(1).strip()
    return text


async def ocr_page_gemini(client, model: str, image_path: Path) -> str:
    from google.genai import types

    img_bytes = image_path.read_bytes()

    def _call():
        resp = client.models.generate_content(
            model=model,
            contents=[
                types.Part.from_bytes(data=img_bytes, mime_type="image/png"),
                "Hãy OCR trang sách này thành Markdown sạch theo đúng quy tắc hệ thống.",
            ],
            config=types.GenerateContentConfig(
                system_instruction=OCR_SYSTEM_PROMPT,
                temperature=0.0,
                max_output_tokens=8192,
            ),
        )
        return resp.text or ""

    return await asyncio.to_thread(_call)


async def ocr_page_openai_compat(client, model: str, image_path: Path) -> str:
    b64 = base64.b64encode(image_path.read_bytes()).decode("ascii")
    resp = await client.chat.completions.create(
        model=model,
        temperature=0.0,
        max_tokens=8192,
        messages=[
            {"role": "system", "content": OCR_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Hãy OCR trang sách này thành Markdown sạch theo đúng quy tắc hệ thống.",
                    },
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/png;base64,{b64}", "detail": "high"},
                    },
                ],
            },
        ],
    )
    return resp.choices[0].message.content or ""


async def run_ocr(args: argparse.Namespace) -> None:
    pages_dir: Path = args.pages_dir
    out_dir: Path = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    all_pngs = sorted(pages_dir.glob("page_*.png"))
    if not all_pngs:
        raise FileNotFoundError(f"No rendered pages found in {pages_dir}. Run scripts/01_render_pages.py first.")

    target_pages = parse_page_range(args.pages, len(all_pngs))

    if args.backend == "gemini":
        from google import genai

        api_key = args.api_key or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("Missing GEMINI_API_KEY (pass --api-key or set GEMINI_API_KEY env var).")
        client = genai.Client(api_key=api_key)
        model = args.model or os.getenv("OCR_MODEL", "gemini-2.5-pro")
    else:
        from openai import AsyncOpenAI

        base_url = args.base_url or os.getenv("OPENAI_BASE_URL") or "http://127.0.0.1:8000/v1"
        api_key = args.api_key or os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY") or "local-key"
        client = AsyncOpenAI(base_url=base_url, api_key=api_key, timeout=180.0)
        model = args.model or os.getenv("OCR_MODEL", "Qwen/Qwen2.5-VL-72B-Instruct-AWQ")

    print(f"OCR backend={args.backend} | model={model} | pages={len(target_pages)} | concurrency={args.concurrency}")

    sem = asyncio.Semaphore(args.concurrency)
    stats = {"done": 0, "skipped": 0, "failed": 0}
    t0 = time.time()

    async def process_one(page_num: int) -> None:
        img_path = pages_dir / f"page_{page_num:03d}.png"
        out_path = out_dir / f"page_{page_num:03d}.md"
        if out_path.exists() and not args.overwrite and out_path.stat().st_size > 20:
            stats["skipped"] += 1
            return

        async with sem:
            last_err = None
            for attempt in range(1, args.retries + 1):
                try:
                    if args.backend == "gemini":
                        raw = await ocr_page_gemini(client, model, img_path)
                    else:
                        raw = await ocr_page_openai_compat(client, model, img_path)
                    cleaned = clean_markdown_fences(raw)
                    header = f"<!-- PDF_PAGE: {page_num} -->\n"
                    out_path.write_text(header + cleaned + "\n", encoding="utf-8")
                    stats["done"] += 1
                    total_done = stats["done"] + stats["skipped"]
                    if total_done % 10 == 0 or total_done == len(target_pages):
                        elapsed = time.time() - t0
                        print(
                            f"[{total_done}/{len(target_pages)}] page_{page_num:03d}.md OK "
                            f"(done={stats['done']}, skip={stats['skipped']}, fail={stats['failed']}, {elapsed:.1f}s)"
                        )
                    return
                except Exception as exc:
                    last_err = exc
                    wait_s = min(30.0, 2.0 ** attempt)
                    print(f"[WARN] page_{page_num:03d} attempt {attempt}/{args.retries} failed: {exc}. Retrying in {wait_s:.0f}s...")
                    await asyncio.sleep(wait_s)
            stats["failed"] += 1
            print(f"[ERROR] page_{page_num:03d} permanently failed: {last_err}")

    await asyncio.gather(*(process_one(p) for p in target_pages))

    summary_path = out_dir / "_ocr_summary.json"
    summary_path.write_text(
        json.dumps({"backend": args.backend, "model": model, **stats, "elapsed_sec": round(time.time() - t0, 1)}, indent=2),
        encoding="utf-8",
    )
    print(f"OCR complete: {stats} in {time.time() - t0:.1f}s")


def main() -> None:
    parser = argparse.ArgumentParser(description="High-precision VLM OCR (>7B allowed in Preprocess).")
    parser.add_argument("--backend", choices=["gemini", "openai_compat"], default="gemini")
    parser.add_argument("--model", type=str, default=None)
    parser.add_argument("--base-url", type=str, default=None, help="For OpenAI/OpenRouter/local vLLM VLM")
    parser.add_argument("--api-key", type=str, default=None)
    parser.add_argument("--pages-dir", type=Path, default=DEFAULT_PAGES_DIR)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OCR_DIR)
    parser.add_argument("--pages", type=str, default=None, help="e.g. '1-10,81,221' (default: all)")
    parser.add_argument("--concurrency", type=int, default=6)
    parser.add_argument("--retries", type=int, default=4)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    asyncio.run(run_ocr(args))


if __name__ == "__main__":
    main()
