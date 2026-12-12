"""Step 5: Synthesize a Golden Benchmark (400 MCQs) or LoRA Train Set matching BTC's EXACT format.

Matches Sample-AI4I-Hackathon.docx strictly:
  - (Chọn 1 đáp án)
  - (Chọn nhiều đáp án)  [including 2/4 and 3/4 correct options]
  - (Đúng/sai)           [including textbook negation/scope traps]
  - Calculation questions with worked Python verification
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECTIONS_PATH = ROOT / "data" / "processed" / "sections.jsonl"
OUT_BENCH = ROOT / "data" / "benchmark" / "synthetic_golden_400.json"

GEN_SYS_PROMPT = """Bạn là giảng viên ra đề thi cuộc thi AI4Industry Challenge 2026 môn Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Từ đoạn giáo trình dưới đây, hãy tạo đúng 4 câu hỏi trắc nghiệm CHẤT LƯỢNG CAO, bám sát 100% nội dung đoạn sách:
- 1 câu dạng `(Chọn 1 đáp án)` (4 phương án A, B, C, D — ưu tiên câu tính toán nếu đoạn sách có số liệu/công thức, hoặc tra cứu thông số kỹ thuật khó).
- 1 câu dạng `(Chọn nhiều đáp án)` (4 phương án A, B, C, D trong đó có 2 hoặc 3 đáp án đúng).
- 1 câu dạng `(Đúng/sai)` có đáp án `A. Đúng` và `B. Sai` (tạo câu bẫy tinh tế nếu có thể, ví dụ đảo khái niệm hoặc phạm vi áp dụng).
- 1 câu dạng `(Chọn 1 đáp án)` mức độ khó/suy luận hoặc so sánh.

Trả về JSON đúng schema:
{
  "questions": [
    {
      "question_type": "single_choice" | "multi_choice" | "true_false",
      "question_type_raw": "Chọn 1 đáp án" | "Chọn nhiều đáp án" | "Đúng/sai",
      "needs_calculation": true | false,
      "question": "Nội dung câu hỏi (không kèm tiền tố Câu X.)",
      "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
      "gold_answers": ["A"] hoặc ["A", "B", "C"],
      "explanation": "Giải thích ngắn gọn + trích dẫn công thức/câu gốc trong đoạn sách"
    }
  ]
}
Lưu ý với `true_false`: options chỉ gồm {"A": "Đúng", "B": "Sai"}."""


async def generate_for_section(backend: str, client, model: str, sec: dict) -> list[dict]:
    user_prompt = f"Mục: {sec['breadcrumb']} (Trang sách: {sec['book_pages']})\n\n{sec['text'][:4000]}"
    if backend == "gemini":
        from google.genai import types

        def _call():
            resp = client.models.generate_content(
                model=model,
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=GEN_SYS_PROMPT,
                    temperature=0.4,
                    response_mime_type="application/json",
                ),
            )
            return resp.text or "{}"

        raw = await asyncio.to_thread(_call)
    else:
        resp = await client.chat.completions.create(
            model=model,
            temperature=0.4,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": GEN_SYS_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        )
        raw = resp.choices[0].message.content or "{}"

    raw = raw.strip()
    m = re.match(r"^```(?:json)?\s*\n(.*)\n```$", raw, flags=re.DOTALL)
    if m:
        raw = m.group(1).strip()
    data = json.loads(raw)
    qs = data.get("questions", []) if isinstance(data, dict) else []
    for q in qs:
        q["source_section_id"] = sec["section_id"]
        q["source_breadcrumb"] = sec["breadcrumb"]
        q["source_book_pages"] = sec["book_pages"]
    return qs


async def run_gen(args: argparse.Namespace) -> None:
    sections = []
    with args.sections.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                s = json.loads(line)
                if len(s.get("text", "")) >= 300:
                    sections.append(s)

    rng = random.Random(args.seed)
    rng.shuffle(sections)
    chosen = sections[: args.num_sections]

    if args.backend == "gemini":
        from google import genai

        client = genai.Client(api_key=args.api_key or os.getenv("GEMINI_API_KEY"))
    else:
        from openai import AsyncOpenAI

        client = AsyncOpenAI(
            base_url=args.base_url or os.getenv("OPENAI_BASE_URL") or "http://127.0.0.1:8000/v1",
            api_key=args.api_key or os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY") or "local-key",
            timeout=180.0,
        )

    sem = asyncio.Semaphore(args.concurrency)
    all_qs: list[dict] = []

    async def worker(sec: dict) -> None:
        async with sem:
            try:
                qs = await generate_for_section(args.backend, client, args.model, sec)
                all_qs.extend(qs)
            except Exception as exc:
                print(f"[WARN] Failed on {sec['section_id']}: {exc}")

    await asyncio.gather(*(worker(s) for s in chosen))

    # Assign canonical IDs and raw_text matching BTC format
    for i, q in enumerate(all_qs, 1):
        q["id"] = f"syn_{i:04d}"
        opts_lines = [f"{k}. {v}" for k, v in sorted(q.get("options", {}).items())]
        q["raw_text"] = f"Câu {i}. ({q.get('question_type_raw', 'Chọn 1 đáp án')}) {q['question']}\n" + "\n".join(opts_lines)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(all_qs, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated {len(all_qs)} benchmark questions -> {args.out}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate synthetic Golden Benchmark MCQs (>7B offline).")
    parser.add_argument("--sections", type=Path, default=SECTIONS_PATH)
    parser.add_argument("--out", type=Path, default=OUT_BENCH)
    parser.add_argument("--num-sections", type=int, default=100, help="4 questions/section => ~400 questions")
    parser.add_argument("--backend", choices=["gemini", "openai_compat"], default="gemini")
    parser.add_argument("--model", type=str, default="gemini-2.5-pro")
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--api-key", type=str, default=None)
    parser.add_argument("--concurrency", type=int, default=6)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    asyncio.run(run_gen(args))


if __name__ == "__main__":
    main()
