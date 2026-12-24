"""Neuro-Symbolic Adaptive RAG Solver for AI4Industry Challenge 2026.

Exploits BTC's explicit question-type labels and L40S 48GB VRAM:
  1. Single Choice    -> Grounded CoT + n=5 parallel Self-Consistency Voting (strictly 1 answer).
  2. Multi Choice     -> Option-by-Option Independent Verification + per-option majority vote (never under-selects).
  3. True / False     -> Claim-Falsification trap detector (strictly A or B).
  4. Calculation      -> Program-of-Thought + Safe Python Math Sandbox (<0.05s) + Numerical Verification.
  5. Confidence Gate  -> Auto-escalates retrieval window if consensus < threshold and time budget allows (<75s).
"""

from __future__ import annotations

import asyncio
import json
import math
import re
import threading
import time
from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Callable

from .config import Settings
from .llm_client import LLMGeneration, LocalVLLMClient, normalize_image_data_url
from .parser import ParsedQuestion, parse_question
from .plugins import run_symbolic_plugins
from .retriever import HybridRetriever, RetrievedContext
from .sandbox import SandboxResult, bit_stuff, crc_remainder, run_python_math

_SYS_OPEN_QA = (
    "You are DocSolver, a rigorous technical documentation assistant. "
    "Answer the user's question concisely and accurately using ONLY the retrieved context (and Python Sandbox results if provided). "
    "Respond in the same language as the user's question. Cite exact section titles, tables, or formulas when relevant. "
    "If the retrieved context does not contain enough evidence, state that clearly instead of guessing."
)

_JSON_BLOCK_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", flags=re.DOTALL | re.IGNORECASE)
_PYTHON_BLOCK_RE = re.compile(r"```python\s*(.*?)\s*```", flags=re.DOTALL | re.IGNORECASE)
# Strictly trigger Multimodal VLM-RAG ONLY when OCR actually emitted a non-empty embedded [HÌNH: ...] tag!
_VISUAL_CUE_RE = re.compile(r"\[hình\s*:\s*(?!không\s+có\b)[^\]]{8,}", flags=re.IGNORECASE)


@dataclass
class SolveResult:
    answers: list[str]
    answer_display: str
    question_type: str
    question_type_label: str
    needs_calculation: bool
    confidence: float
    consensus_detail: str
    explanation: str
    citations: list[dict] = field(default_factory=list)
    python_code: str | None = None
    python_output: str | None = None
    escalated: bool = False
    used_image: bool = False
    latency_sec: float = 0.0


# ---------------------------------------------------------------------------
# Specialized System Prompts exploiting explicit BTC question-type labels
# ---------------------------------------------------------------------------

_SYS_SINGLE = """Bạn là chuyên gia Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Nhiệm vụ: Chọn ĐÚNG 1 ĐÁP ÁN DUY NHẤT bám sát 100% tài liệu giáo trình được cung cấp.
QUY TẮC BẮT BUỘC:
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- Xuất NGAY 1 khối ```json ... ``` duy nhất, đặt `explanation` (ngắn gọn tối đa 2 câu, nêu rõ con số/trích dẫn) và `matched_option_text` (chép ngắn gọn chữ cái + nội dung phương án khớp nhất, ví dụ `"D. DD (Device Description)"`) TRƯỚC `answers` để không bao giờ khoanh nhầm chữ cái:
```json
{
  "explanation": "Ngắn gọn <= 40 từ kèm trích dẫn mục/trang sách",
  "matched_option_text": "A. <nội dung ngắn phương án A>",
  "answers": ["A"],
  "insufficient_context": false
}
```
Lưu ý: `answers` BẮT BUỘC chứa ĐÚNG 1 chữ cái hợp lệ khớp với `matched_option_text`."""

_SYS_MULTI = """Bạn là chuyên gia Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Nhiệm vụ: Trả lời câu hỏi CHỌN NHIỀU ĐÁP ÁN (có thể có 2, 3 hoặc 4 đáp án đúng!).
QUY TẮC BẮT BUỘC:
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- Đánh giá ĐỘC LẬP từng phương án A, B, C, D: viết `reason` (cực ngắn <= 15 từ, bám sát tài liệu) TRƯỚC `is_correct` để không tự mâu thuẫn! Nếu phương án liệt kê nhiều hệ thống, TẤT CẢ đều phải đúng thì mới `true`.
- Xuất NGAY 1 khối ```json ... ``` duy nhất:
```json
{
  "option_verdicts": {
    "A": {"reason": "Ngắn <= 15 từ theo sách", "is_correct": true},
    "B": {"reason": "Ngắn <= 15 từ theo sách", "is_correct": true},
    "C": {"reason": "Ngắn <= 15 từ theo sách", "is_correct": false},
    "D": {"reason": "Ngắn <= 15 từ theo sách", "is_correct": false}
  },
  "answers": ["A", "B"],
  "explanation": "Tóm tắt 1 câu",
  "insufficient_context": false
}
```"""

_SYS_TRUE_FALSE = """Bạn là chuyên gia Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Nhiệm vụ: Đánh giá khách quan xem phát biểu là ĐÚNG (`A`) hay SAI (`B`) so với tài liệu giáo trình.
QUY TẮC BẮT BUỘC:
- Đọc ĐẦY ĐỦ MỌI đoạn trích dẫn được cung cấp (chú ý cả các câu về yêu cầu riêng vs gửi đồng loạt broadcast/không đáp ứng) và so sánh từng vế phát biểu với nội dung kỹ thuật trong giáo trình:
  * Lưu ý thuật ngữ đồng nghĩa chuẩn giáo trình: `mức trội / bit trội (dominant)` = **lấn át** (khi xung đột CSMA/CA, trạm phát mức trội/lấn át tiếp tục phát bình thường); `mức lặn / bit lặn (recessive)` = **bị lấn át** (phát hiện xung đột và ngừng phát); `hai dây tín hiệu` = `hai dây dẫn mang tín hiệu`.
  * Nếu toàn bộ các ý kỹ thuật đều ĐÚNG bản chất theo giáo trình (kể cả khi diễn đạt lại bằng từ đồng nghĩa tiếng Việt, tóm gọn đúng bản chất lớp OSI, hoặc suy luận trực tiếp hiển nhiên từ cấu trúc mạng trong sách — ví dụ trong hình sao, chỉ sự cố trạm trung tâm mới làm tê liệt toàn mạng nên đứt 1 cáp trạm ngoại vi không làm gián đoạn các trạm còn lại) → `verdict: "Đúng"`, `answers: ["A"]`.
  * CHỈ đánh `verdict: "Sai"`, `answers: ["B"]` khi có sai lệch kỹ thuật thực sự (đảo ngược chiều bao hàm/cực tính, sai con số, sai tên giao thức/lớp OSI, sai cột bảng, hoặc mâu thuẫn trực tiếp với giáo trình).
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- Đặt `explanation` rồi `verdict` (`"Đúng"` hoặc `"Sai"`) TRƯỚC `answers` để `answers` khớp tuyệt đối 100% với kết luận vừa viết:
```json
{
  "explanation": "Đối chiếu ngắn gọn <= 35 từ với nội dung giáo trình",
  "verdict": "Đúng",
  "answers": ["A"],
  "insufficient_context": false
}
```"""

_SYS_MULTI_SINGLE_OPT = """Bạn là chuyên gia Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Nhiệm vụ: Kiểm tra ĐỘC LẬP **CHỈ 1 PHƯƠNG ÁN DUY NHẤT** bên dưới có phải là MỘT đáp án ĐÚNG của câu hỏi chọn nhiều đáp án hay không.
QUY TẮC BẮT BUỘC:
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- LƯU Ý 1 (Chia nhỏ danh sách): Câu hỏi chọn nhiều đáp án thường chia một danh sách lớn ra 4 phương án A, B, C, D. Do đó, phương án đang kiểm tra **CHỈ CẦN LÀ MỘT PHẦN ĐÚNG / THUỘC NHÓM ĐƯỢC HỎI** là `is_correct: true` — KHÔNG bác bỏ chỉ vì nó không liệt kê hết các mục nằm ở phương án khác.
- LƯU Ý 2 (Phương án ghép nhiều tên): Nếu bản thân phương án liệt kê nhiều tên (ví dụ "X và Y"), TẤT CẢ các tên trong phương án đó đều phải đúng theo tài liệu mới `true`; chỉ cần 1 tên sai → `false`.
- LƯU Ý 3 (Phân biệt đối tượng, cột bảng & phương án mâu thuẫn):
  * Kiểm tra chặt đúng ĐỐI TƯỢNG được hỏi (ví dụ: bus đường thẳng ≠ mạch vòng tích cực; PROFIBUS ≠ Modbus). Gán nhầm nhược điểm/thông số của hệ thống khác → `false`.
  * Nếu câu hỏi dựa vào Bảng (ví dụ Bảng 5.1), phải đọc rõ từng cặp `(Tên cột = X hay 0)` trong `reason` trước khi kết luận, tuyệt đối không nhìn nhầm cột!
  * Nếu một phương án khác trong câu hỏi phát biểu MÂU THUẪN TRỰC TIẾP với phương án này về cùng một con số (ví dụ cùng nói địa chỉ broadcast nhưng hai số khác nhau), đối chiếu thật kỹ con số gốc trong giáo trình — KHÔNG ĐƯỢC cùng đánh `true` cho hai phát biểu mâu thuẫn!
- Viết `reason` (ngắn <= 35 từ, trích dẫn chính xác sách) TRƯỚC `is_correct`, và đảm bảo `is_correct` KHỚP TUYỆT ĐỐI với kết luận trong `reason`:
```json
{
  "reason": "Trích dẫn ngắn gọn <= 35 từ từ tài liệu giáo trình",
  "is_correct": true,
  "insufficient_context": false
}
```"""

_SYS_CALC_CODE = """Bạn là kỹ sư tính toán Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Nhiệm vụ: Viết 1 đoạn code Python ngắn, chính xác tuyệt đối để tính mọi đại lượng của bài toán dựa trên công thức trong giáo trình.
QUY TẮC BẮT BUỘC:
- KHÔNG viết bất kỳ văn bản giải thích nào bên ngoài khối code. Xuất NGAY ```python ... ```!
- ĐÃ CÓ SẴN các hàm chuẩn trong môi trường: `math`, `sqrt`, `log2`, `bit_stuff(bits, n=5)` (trả về `(chuỗi_sau_nhồi, số_bit_0_đã_nhồi)`), và `crc_remainder(data_bits, gen_bits)` (trả về `(phần_dư_R, chuỗi_gửi_D)`).
- **QUY TẮC CRC & NHỒI BIT:** Với MỌI bài CRC hoặc nhồi bit, **BẮT BUỘC GỌI TRỰC TIẾP `crc_remainder(I, G)` hoặc `bit_stuff(bits, n)`** — TUYỆT ĐỐI KHÔNG tự viết vòng lặp XOR/chia tay (dễ sai bit)!
- **QUY TẮC MÔ HÌNH TƯỜNG MINH:** Nếu đề bài ĐÃ cho tường minh mô hình xác suất hoặc biểu thức ở một lượt thử cụ thể (ví dụ 2 trạm chọn ngẫu nhiên đồng đều trong `K = 2^k` khe thời gian → xác suất chọn trùng ở lượt đó là `1/K`), BẮT BUỘC tính trực tiếp theo giả thiết tường minh của đề bài — KHÔNG chép nhầm giá trị `p(i)` của lượt khác trong ví dụ giáo trình!
- **KIỂM TRA ĐỦ MỌI THÀNH PHẦN PHỤ TRONG ĐỀ & GIÁO TRÌNH:** Đọc kỹ từng cụm từ điều kiện trong đề trước khi lập công thức: ví dụ "bao gồm cả 3 bit lặng / Interframe Space" (còn nếu ghi "KHÔNG tính 3 bit lặng" thì tuyệt đối KHÔNG cộng 3), "có 1 bit parity và 1 bit stop", khung Modbus ASCII gồm đầy đủ `:` (1) + địa chỉ (2) + mã hàm (2) + dữ liệu (2*byte) + LRC (2) + CR/LF (2) ký tự (mỗi ký tự 10 bit nếu có parity), đơn vị (`kbit/s = 1e3`, `Mbit/s = 1e6`, `μs = 1e-6 s`, `c = 3e8 m/s`). Nếu đề bài ĐÃ ghi rõ biểu thức trong ngoặc (ví dụ `RTU: 11 bit/ký tự cho 4+d byte` thì `4+d` ĐÃ gồm địa chỉ + mã hàm + 2 byte CRC — KHÔNG tự cộng thêm 2 byte CRC lần nữa; `':' + 2 + 2 + 2d + 2 + 2` thì `':'` là 1 ký tự), PHẢI dùng chính xác biểu thức đó!
- CHỈ `print(...)` tên đại lượng và giá trị số/chuỗi tính được. TUYỆT ĐỐI KHÔNG in chữ "Đáp án đúng: A/B/C/D" trong code Python!"""

_SYS_CALC_FINAL = """Bạn là chuyên gia Mạng truyền thông công nghiệp.
Dựa vào tài liệu giáo trình VÀ các kết quả từ Python Sandbox bên dưới, đối chiếu cẩn thận với từng phương án A, B, C, D để chọn ĐÚNG 1 đáp án.
QUY TẮC BẮT BUỘC:
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- Nếu có nhiều lần chạy Python cho kết quả khác nhau, tự đối chiếu với công thức giáo trình và đầy đủ điều kiện đề bài (ví dụ có cộng bit lặng, đủ ký tự khung `:`, `CR+LF`, bit kiểm tra góc `(r+1)*(c+1)` cho parity 2 chiều, bit parity…) để chọn kết quả Python ĐÚNG nhất.
- **CÂU HỎI NGƯỠNG / BẤT ĐẲNG THỨC:** Khi đề hỏi *"phải nhỏ hơn bao nhiêu / ngưỡng nào"* (`l < 512 m`) HOẶC *"phải lớn hơn bao nhiêu / lớn hơn ngưỡng nào"* (`n > 250 bit`), thì đáp án ĐÚNG chính là **GIÁ TRỊ NGƯỠNG** (`512 m` hoặc `250 bit`) — TUYỆT ĐỐI KHÔNG tự chọn một số nhỏ hơn hay lớn hơn tùy ý khác (như `256 m` hay `500 bit`)!
- **ĐỐI CHIẾU ĐÚNG CHỮ CÁI & THỨ TỰ:** Kiểm tra đúng THỨ TỰ các đại lượng *"lần lượt"* (số thứ nhất khớp vế 1, số thứ hai khớp vế 2 — không nhầm với phương án đảo ngược thứ tự!). Trước khi ghi `answers`, BẮT BUỘC chép lại nguyên văn phương án khớp nhất vào `matched_option_text` (bắt đầu bằng chữ cái `A.` / `B.` / `C.` / `D.`) để đảm bảo kiểm tra đủ TẤT CẢ các vế (ví dụ cả số chính lẫn `P = 1` vs `P = 0`, cả số bit phát hiện lẫn số bit sửa) và KHÔNG bao giờ khoanh nhầm chữ cái!
```json
{
  "explanation": "Công thức + giá trị Python tính được (<= 45 từ)",
  "matched_option_text": "C. <chép nguyên văn nội dung phương án C khớp hoàn toàn>",
  "answers": ["C"],
  "insufficient_context": false
}
```"""


def _extract_json_obj(text: str) -> dict | None:
    m = _JSON_BLOCK_RE.search(text)
    cand = m.group(1) if m else None
    if cand is None:
        # Fallback: find last balanced-looking {...} block
        start = text.rfind("{")
        end = text.rfind("}")
        if start != -1 and end > start:
            cand = text[start : end + 1]
    if not cand:
        return None
    try:
        return json.loads(cand)
    except Exception:
        # Mild cleanup for trailing commas
        cleaned = re.sub(r",\s*([}\]])", r"\1", cand)
        try:
            return json.loads(cleaned)
        except Exception:
            return None


def _normalize_answers(raw_ans, valid_keys: list[str], qtype: str, allow_empty: bool = False) -> list[str]:
    if isinstance(raw_ans, str):
        letters = re.findall(r"\b([A-E])\b", raw_ans.upper())
    elif isinstance(raw_ans, list):
        letters = []
        for item in raw_ans:
            letters.extend(re.findall(r"\b([A-E])\b", str(item).upper()))
    else:
        letters = []

    valid_set = set(valid_keys)
    dedup = sorted({ch for ch in letters if ch in valid_set})

    if qtype in ("single_choice", "true_false"):
        if dedup:
            return [dedup[0]]
        if allow_empty:
            return []
        return [valid_keys[0]] if valid_keys else ["A"]
    if dedup or allow_empty:
        return dedup
    return [valid_keys[0]] if valid_keys else ["A"]


def _parse_single_generation(gen: LLMGeneration, pq: ParsedQuestion) -> tuple[list[str], dict[str, bool], str, bool]:
    valid_keys = list(pq.options.keys()) or ["A", "B", "C", "D"]
    obj = _extract_json_obj(gen.content) or _extract_json_obj(gen.raw_content)
    option_verdicts: dict[str, bool] = {}

    if isinstance(obj, dict):
        insuff = bool(obj.get("insufficient_context", False))
        expl = str(obj.get("explanation", "")).strip()
        if isinstance(obj.get("option_verdicts"), dict):
            for k, v in obj["option_verdicts"].items():
                ku = k.strip().upper()
                if ku in valid_keys:
                    if isinstance(v, dict):
                        option_verdicts[ku] = bool(v.get("is_correct", False))
                    else:
                        option_verdicts[ku] = bool(v)
        ans = _normalize_answers(obj.get("answers"), valid_keys, pq.question_type, allow_empty=True)
        # For single_choice with matched_option_text, verify BODY text against pq.options first
        # (catches rare letter-slip like "B. 128 bit = 512 us" when 128 bit is actually Option A!)
        if pq.question_type == "single_choice" and isinstance(obj.get("matched_option_text"), str):
            raw_mot = obj["matched_option_text"].strip()
            body_mot = re.sub(r"^\s*[A-E]\s*[\.\):]\s*", "", raw_mot, flags=re.IGNORECASE).strip()
            body_norm = re.sub(r"\s+", " ", body_mot).lower()
            matched_keys: list[str] = []
            if len(body_norm) >= 6:
                for k in valid_keys:
                    opt_norm = re.sub(r"\s+", " ", pq.options.get(k, "")).strip().lower()
                    if opt_norm and (body_norm == opt_norm or body_norm in opt_norm or opt_norm in body_norm):
                        matched_keys.append(k)
            if len(matched_keys) == 1:
                ans = [matched_keys[0]]
            else:
                m_opt = re.match(r"^\s*([A-E])\s*[\.\):]", raw_mot, re.IGNORECASE)
                if m_opt and m_opt.group(1).upper() in valid_keys:
                    ans = [m_opt.group(1).upper()]
        # For true_false, map explicit "verdict" dynamically using actual option text (handles swapped "A. Sai / B. Đúng")!
        if pq.question_type == "true_false" and isinstance(obj.get("verdict"), str):
            v_low = obj["verdict"].strip().lower()
            true_key = next(
                (k for k, v in pq.options.items() if v.strip().lower().startswith(("đúng", "true"))),
                "A" if "A" in valid_keys else valid_keys[0],
            )
            false_key = next(
                (k for k, v in pq.options.items() if v.strip().lower().startswith(("sai", "false"))),
                "B" if "B" in valid_keys else valid_keys[-1],
            )
            if "đúng" in v_low or v_low == "true":
                ans = [true_key]
            elif "sai" in v_low or v_low == "false":
                ans = [false_key]
        # For multi_choice, trust explicit option_verdicts if populated and consistent
        if pq.question_type == "multi_choice" and option_verdicts:
            derived = sorted([k for k, ok in option_verdicts.items() if ok])
            if derived:
                ans = derived
        return ans, option_verdicts, expl, insuff

    # Regex fallback if model forgot JSON fences — return [] when truncated/unparseable so fake "A" votes NEVER override real votes!
    fallback = re.findall(r'(?:"answers"\s*:\s*\[\s*"|đáp\s+án|chọn|answer)\s*[: là]*\s*([A-D](?:\s*,\s*[A-D])*)', gen.content, re.IGNORECASE)
    if fallback:
        ans = _normalize_answers(fallback[-1], valid_keys, pq.question_type, allow_empty=True)
    else:
        ans = []
    return ans, option_verdicts, gen.content.strip()[:500], False


def _aggregate_votes(
    parsed_runs: list[tuple[list[str], dict[str, bool], str, bool]],
    pq: ParsedQuestion,
) -> tuple[list[str], float, str, str, bool]:
    """Aggregate n parallel Self-Consistency generations using type-aware voting (ignoring unparseable/truncated runs)."""
    if not parsed_runs:
        return ["A"], 0.0, "0/0", "", True

    valid_keys = list(pq.options.keys()) or ["A", "B", "C", "D"]
    # Filter out truncated/unparseable runs (ans == []) so fallback defaults NEVER outvote real answers!
    valid_runs = [r for r in parsed_runs if r[0]]
    if not valid_runs:
        return [valid_keys[0]], 0.0, f"0/{len(parsed_runs)} (truncated)", parsed_runs[0][2], True

    total_n = len(parsed_runs)
    n = len(valid_runs)
    insuff_ratio = sum(1 for _, _, _, ins in valid_runs if ins) / n

    if pq.question_type == "multi_choice":
        opt_yes_counts: dict[str, int] = {k: 0 for k in valid_keys}
        for ans, verdicts, _, _ in valid_runs:
            for k in valid_keys:
                is_yes = verdicts[k] if k in verdicts else (k in ans)
                if is_yes:
                    opt_yes_counts[k] += 1

        final_ans = [k for k in valid_keys if opt_yes_counts[k] > (n / 2.0)]
        used_fallback = False
        if not final_ans:
            best_k = max(valid_keys, key=lambda k: opt_yes_counts[k])
            final_ans = [best_k]
            used_fallback = True

        # Divide by total_n (all requested runs) so truncated runs NEVER inflate confidence to 1.00!
        agreements = [max(c, n - c) / total_n for c in opt_yes_counts.values()]
        conf = min(agreements) if agreements else 0.0
        if used_fallback:
            conf = min(conf, 0.35)
        detail = " | ".join(f"{k}:{opt_yes_counts[k]}/{total_n}" for k in valid_keys)
        best_expl = next((e for a, _, e, _ in valid_runs if a == final_ans and e), "") or next(
            (e for _, _, e, _ in valid_runs if e), ""
        )
        return sorted(final_ans), round(conf, 3), detail, best_expl, insuff_ratio >= 0.5

    # Single choice or True/False -> exact tuple majority vote, confidence scaled by total_n (honest gate!)
    counts = Counter(tuple(a) for a, _, _, _ in valid_runs)
    winner_tuple, win_votes = counts.most_common(1)[0]
    conf = win_votes / total_n
    detail = ", ".join(f"{'+'.join(k)}:{v}/{total_n}" for k, v in counts.most_common())
    best_expl = next((e for a, _, e, _ in valid_runs if tuple(a) == winner_tuple and e), "") or next(
        (e for _, _, e, _ in valid_runs if e), ""
    )
    return list(winner_tuple), round(conf, 3), detail, best_expl, insuff_ratio >= 0.5


def _levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            curr.append(min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + (0 if ca == cb else 1)))
        prev = curr
    return prev[-1]


def _poly_to_bits(expr: str) -> str | None:
    """Convert binary polynomial like 'x^4 + x + 1' or 'x³ + x² + 1' to bit string '10011'/'1101'."""
    sup_map = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
    s = expr.translate(sup_map).lower().replace(" ", "")
    terms = [t for t in s.split("+") if t]
    if not terms:
        return None
    exps: set[int] = set()
    for t in terms:
        if t == "1":
            exps.add(0)
        elif t == "x":
            exps.add(1)
        else:
            m = re.fullmatch(r"x\^?(\d+)", t)
            if not m:
                return None
            exps.add(int(m.group(1)))
    deg = max(exps)
    if deg < 2 or deg > 16:
        return None
    return "".join("1" if p in exps else "0" for p in range(deg, -1, -1))


def _unstuff_audit(cand_bits: str, n: int = 5) -> tuple[bool, str, int, str]:
    """Verify whether cand_bits obeys bit-stuffing invariant (every n consecutive '1's followed by stuffed '0')."""
    orig: list[str] = []
    ones = 0
    inserted = 0
    i = 0
    L = len(cand_bits)
    while i < L:
        ch = cand_bits[i]
        if ch not in ("0", "1"):
            i += 1
            continue
        orig.append(ch)
        if ch == "1":
            ones += 1
            if ones == n:
                if i + 1 >= L:
                    return False, "", 0, f"kết thúc bằng {n} bit '1' liên tiếp mà không có bit '0' nhồi theo sau"
                if cand_bits[i + 1] != "0":
                    return False, "", 0, f"tồn tại > {n} bit '1' liên tiếp (vi phạm quy tắc nhồi bit)"
                inserted += 1
                ones = 0
                i += 2
                continue
        else:
            ones = 0
        i += 1
    return True, "".join(orig), inserted, "hợp lệ"


def _auto_symbolic_precheck(pq: ParsedQuestion) -> tuple[list[str], str | None, str | None, bool]:
    """Deterministic 0B symbolic verification for CRC, Bit-Stuffing, and UART Parity (<0.001s).

    Returns (reports, code_preview, stdout_preview, skip_llm_codegen).
    """
    q = pq.question or ""
    q_low = q.lower()
    reports, code_prev, out_prev, skip_codegen = run_symbolic_plugins(pq)

    # 1. Deterministic CRC verification (0B)
    if "crc" in q_low:
        m_i = re.search(
            r"(?:nguồn|dữ\s*liệu|thông\s*tin|chuỗi(?:\s+bit)?|\bI)\s*[=:]?\s*['\"]?([01]{5,})['\"]?",
            q,
            re.IGNORECASE,
        )
        data_i = m_i.group(1) if m_i else None
        gen_g: str | None = None
        m_g_bin = re.search(
            r"(?:nhị\s*phân|G(?:\(x\))?|đa\s*thức\s*(?:phát|sinh)|chuỗi\s*sinh)[^01]{0,28}?\b(1[01]{2,16})\b",
            q,
            re.IGNORECASE,
        )
        if m_g_bin and m_g_bin.group(1) != data_i:
            gen_g = m_g_bin.group(1)
        if not gen_g:
            m_poly = re.search(
                r"G(?:\(x\))?\s*=\s*([xX0-9\^\+\s⁰¹²³⁴⁵⁶⁷⁸⁹]+)",
                q,
            )
            if m_poly:
                gen_g = _poly_to_bits(m_poly.group(1))
        if data_i and gen_g and len(gen_g) >= 3:
            rem, frame = crc_remainder(data_i, gen_g)
            out_txt = f"I={data_i}, G={gen_g}, R={rem}, D={frame}"
            reports.append(
                f"[Kiểm chứng CRC chuẩn xác (0B Python Sandbox)]\n"
                f"Dãy bit nguồn I = {data_i} ({len(data_i)} bit)\n"
                f"Đa thức phát G = {gen_g} (bậc n = {len(gen_g) - 1})\n"
                f"Phần dư R = {rem} ({len(rem)} bit)\n"
                f"Dãy bit gửi đi D = P + R = {frame}"
            )
            code_prev = f"rem, frame = crc_remainder('{data_i}', '{gen_g}')\nprint(rem, frame)"
            out_prev = out_txt
            if not re.search(r"thời\s*gian|tốc\s*độ|hiệu\s*suất|baud|kbit|mbit|\bms\b|μs|\bus\b", q_low):
                skip_codegen = True

    # 2. Deterministic Bit-Stuffing + Option Mathematical Invariant Audit (0B)
    if ("nhồi bit" in q_low or "bit stuff" in q_low) and re.search(r"\b[01]{6,}\b", q):
        m_n = re.search(r"sau(?:\s+đúng)?\s*(\d+)\s*bit\s*['\"]?1", q_low)
        n_ones = int(m_n.group(1)) if m_n else 5
        m_s = re.search(r"\b([01]{6,})\b", q)
        if m_s and 2 <= n_ones <= 8:
            src_bits = m_s.group(1)
            stuffed, cnt = bit_stuff(src_bits, n_ones)
            lines = [
                f"[Kiểm chứng Nhồi bit & Bất biến toán học từng phương án (0B Python Sandbox)]",
                f"- Chuỗi OCR đọc được: '{src_bits}' -> bit_stuff(n={n_ones}) = '{stuffed}' (nhồi {cnt} bit '0').",
            ]
            exact_match_key: str | None = None
            valid_opt_summary: list[tuple[int, str]] = []
            for k, v in pq.options.items():
                m_cand = re.search(r"\b([01]{6,})\b", v)
                if not m_cand:
                    continue
                cand = m_cand.group(1)
                if re.search(r"nhồi\s+\d+\s+bit\s*['\"]?1", v, re.IGNORECASE):
                    lines.append(f"  * Phương án {k}: SAI QUY TẮC (nhồi bit sau {n_ones} bit '1' phải chèn bit '0', không chèn bit '1').")
                    continue
                ok, orig_t, ins_t, msg = _unstuff_audit(cand, n_ones)
                if not ok:
                    lines.append(f"  * Phương án {k} ('{cand}'): SAI BẤT BIẾN — {msg}.")
                    continue
                m_cnt = re.search(r"(\d+)\s*bit\s*['\"]?0", v, re.IGNORECASE)
                stated_cnt = int(m_cnt.group(1)) if m_cnt else None
                if stated_cnt is not None and stated_cnt != ins_t:
                    lines.append(
                        f"  * Phương án {k} ('{cand}'): MÂU THUẪN SỐ BIT NHỒI — ghi nhồi {stated_cnt} bit '0' "
                        f"nhưng giải nhồi thực tế chỉ có {ins_t} bit '0' được chèn!"
                    )
                    continue
                dist = _levenshtein(orig_t, src_bits)
                if cand == stuffed and (stated_cnt is None or stated_cnt == cnt):
                    exact_match_key = k
                valid_opt_summary.append((dist, k))
                lines.append(
                    f"  * Phương án {k} ('{cand}'): HỢP LỆ (nhồi {ins_t} bit '0', chuỗi gốc giải ngược='{orig_t}', "
                    f"sai khác so với chuỗi OCR = {dist} bit)."
                )
            if exact_match_key:
                lines.append(
                    f"=> KẾT LUẬN CHÍNH XÁC TUYỆT ĐỐI (0B): Khớp 100% với chuỗi gốc -> BẮT BUỘC CHỌN Phương án {exact_match_key}."
                )
                skip_codegen = True
            elif len(valid_opt_summary) == 1:
                lines.append(
                    f"=> KẾT LUẬN CHÍNH XÁC TUYỆT ĐỐI (0B): Chuỗi OCR lệch {valid_opt_summary[0][0]} bit do mật độ bit dày; "
                    f"DUY NHẤT Phương án {valid_opt_summary[0][1]} thỏa mãn toàn bộ bất biến toán học nhồi bit -> BẮT BUỘC CHỌN Phương án {valid_opt_summary[0][1]}!"
                )
                skip_codegen = True
            reports.append("\n".join(lines))
            if code_prev is None:
                code_prev = f"stuffed, cnt = bit_stuff('{src_bits}', {n_ones})\nprint(stuffed, cnt)"
                out_prev = f"stuffed={stuffed}, cnt={cnt}"

    # 3. Deterministic UART Parity + Transmission Time Fast Path (0B)
    if "parity" in q_low or "uart" in q_low:
        uart_lines: list[str] = []
        uart_complete = False
        m_byte = re.search(r"\b([01]{7,8})\b", q)
        if m_byte:
            bstr = m_byte.group(1)
            ones = bstr.count("1")
            even_p = ones % 2
            odd_p = 1 - even_p
            uart_lines.append(
                f"Byte dữ liệu = {bstr} có đúng {ones} bit '1': "
                f"Parity CHẴN (Even): P = {even_p}; Parity LẺ (Odd): P = {odd_p}."
            )
            if "parity lẻ" in q_low:
                uart_lines.append(f"=> Đề yêu cầu Parity LẺ: BẮT BUỘC P = {odd_p}.")
            elif "parity chẵn" in q_low:
                uart_lines.append(f"=> Đề yêu cầu Parity CHẴN: BẮT BUỘC P = {even_p}.")
        # Optional exact UART transmission time when N chars, frame bits, and bitrate are explicit
        m_chars = re.search(r"(\d+)\s*ký\s*tự", q_low)
        m_fbits = re.search(r"khung\s*(\d+)\s*bit", q_low)
        m_bps = re.search(r"(\d+(?:[.,]\d+)?)\s*(kbit/s|mbit/s|bit/s|bps|kbps|mbps)", q_low)
        if "uart" in q_low and m_chars and m_fbits and m_bps:
            n_ch = int(m_chars.group(1))
            f_bits = int(m_fbits.group(1))
            v_val = float(m_bps.group(1).replace(",", "."))
            unit = m_bps.group(2)
            v_bps = v_val * (1e6 if "m" in unit else (1e3 if "k" in unit else 1.0))
            if v_bps > 0 and 7 <= f_bits <= 13:
                t_sec = (n_ch * f_bits) / v_bps
                t_ms = t_sec * 1e3
                t_us = t_sec * 1e6
                uart_lines.append(
                    f"Thời gian truyền UART: {n_ch} ký tự × {f_bits} bit / {v_bps:g} bit/s = {t_sec:.6f} s = {t_ms:.2f} ms ({t_us:.2f} μs)."
                )
                if m_byte and ("parity lẻ" in q_low or "parity chẵn" in q_low):
                    uart_complete = True
                    if code_prev is None:
                        code_prev = f"t_ms = ({n_ch} * {f_bits}) / {v_bps:g} * 1e3\nprint(round(t_ms, 2))"
                        out_prev = f"t_ms={t_ms:.2f} ms, byte={m_byte.group(1)}"
        if uart_lines:
            reports.append("[Kiểm chứng UART chuẩn xác (0B Python Sandbox)]\n" + "\n".join(uart_lines))
            if uart_complete:
                skip_codegen = True

    # 4. Deterministic Octal -> Binary & Polynomial Conversion (0B, e.g. CRC generator G = {253})
    if "bát phân" in q_low or "octal" in q_low:
        m_oct = re.search(r"\{\s*([0-7]{2,6})\s*\}", q)
        if m_oct:
            oct_str = m_oct.group(1)
            val = int(oct_str, 8)
            bin_str = bin(val)[2:]
            deg = len(bin_str) - 1
            terms: list[str] = []
            for idx, bit in enumerate(bin_str):
                if bit == "1":
                    p = deg - idx
                    if p == 0:
                        terms.append("1")
                    elif p == 1:
                        terms.append("x")
                    else:
                        terms.append(f"x^{p}")
            poly_str = " + ".join(terms)
            reports.append(
                f"[Kiểm chứng chuyển đổi Bát phân -> Nhị phân & Đa thức (0B Python Sandbox)]\n"
                f"- Số bát phân (octal): {{{oct_str}}} (mỗi chữ số octal = 3 bit nhị phân)\n"
                f"- Giá trị thập phân: {val}\n"
                f"- Dạng nhị phân chuẩn: {{{bin_str}}} ({len(bin_str)} bit)\n"
                f"- Dạng đa thức chuẩn: {poly_str}"
            )
            if code_prev is None:
                code_prev = f"b = bin(int('{oct_str}', 8))[2:]\nprint(b)"
                out_prev = f"oct={oct_str}, bin={bin_str}, poly={poly_str}"
            skip_codegen = True

    # 5. Deterministic Cable Propagation Delay TS, Bit Period TB, Ratio TS/TB (0B, e.g. BTC Sample Q4)
    if re.search(r"lan\s*truyền|t_s|t_b|\bts\b|\btb\b|polyethylen|ε\s*=|epsilon", q_low):
        m_len = re.search(r"(?:chiều\s*dài(?:\s*l)?|(?:\bl)\s*=)\s*=?\s*(\d+(?:[.,]\d+)?)\s*(km|m)\b", q_low)
        m_v = re.search(r"(?:tốc\s*độ(?:\s*truyền)?(?:\s*bit)?(?:\s*v)?|(?:\bv)\s*=)\s*=?\s*(\d+(?:[.,]\d+)?)\s*(gbit/s|mbit/s|kbit/s|bit/s|bps|kbps|mbps)", q_low)
        m_eps = re.search(r"(?:ε|epsilon)\s*=\s*(\d+(?:[.,]\d+)?)", q_low)
        m_k = re.search(r"\bk\s*=\s*(0[.,]\d+)", q_low)
        m_bpsym = re.search(r"mỗi\s*nhịp\s*truyền\s*(\d+)\s*bit", q_low)
        bits_per_sym = int(m_bpsym.group(1)) if m_bpsym else 1
        if m_len and m_v and (m_eps or m_k or "polyethylen" in q_low) and bits_per_sym == 1:
            l_val = float(m_len.group(1).replace(",", "."))
            l_m = l_val * 1000.0 if m_len.group(2) == "km" else l_val
            v_val = float(m_v.group(1).replace(",", "."))
            v_unit = m_v.group(2)
            v_bps = v_val * (1e9 if "g" in v_unit else (1e6 if "m" in v_unit else (1e3 if "k" in v_unit else 1.0)))
            if m_k:
                k_fac = float(m_k.group(1).replace(",", "."))
                eps_note = f"k = {k_fac}"
            else:
                eps_val = float(m_eps.group(1).replace(",", ".")) if m_eps else 2.3
                k_fac = 1.0 / math.sqrt(eps_val)
                eps_note = f"ε = {eps_val} -> k = 1/√ε = {k_fac:.4f}"
            if l_m > 0 and v_bps > 0 and k_fac > 0:
                vs = k_fac * 3e8
                ts_us = (l_m / vs) * 1e6
                tb_us = (1.0 / v_bps) * 1e6
                ratio = ts_us / tb_us
                reports.append(
                    f"[Kiểm chứng Lan truyền Cáp chuẩn xác (0B Python Sandbox)]\n"
                    f"- l = {l_m:g} m, v = {v_bps:g} bit/s, {eps_note}, v_s = k·c = {vs:.3e} m/s\n"
                    f"- Thời gian lan truyền TS = l / (k·c) = {ts_us:.3f} μs (≈ {ts_us:.2f} μs)\n"
                    f"- Chu kỳ 1 bit TB = 1 / v = {tb_us:.3f} μs\n"
                    f"- Tỷ số TS / TB = {ratio:.3f} (≈ {ratio:.2f})"
                )
                if code_prev is None:
                    code_prev = f"TS_us = {l_m:g} / ({k_fac:.6f} * 3e8) * 1e6; TB_us = 1e6 / {v_bps:g}; print(TS_us, TB_us, TS_us/TB_us)"
                    out_prev = f"TS={ts_us:.3f} us, TB={tb_us:.3f} us, TS/TB={ratio:.3f}"
                # Only skip LLM codegen when question doesn't ask extra reverse/threshold math
                if not re.search(r"nhỏ\s*hơn|lớn\s*hơn|tối\s*đa|ngưỡng|không\s*quá", q_low):
                    skip_codegen = True

    # 6. Deterministic CAN 2.0A / 2.0B Frame Length & Bus Occupancy Time (0B)
    if "can" in q_low and re.search(r"2\.0[ab]|44\s*\+\s*8d|64\s*\+\s*8d", q_low) and not re.search(r"nhồi\s*bit|stuffing|xấu\s*nhất|tối\s*đa", q_low):
        is_2b = bool(re.search(r"2\.0b|64\s*\+\s*8d|mở\s*rộng", q_low))
        is_2a = bool(re.search(r"2\.0a|44\s*\+\s*8d|chuẩn", q_low)) and not is_2b
        m_d = re.search(r"(?:d\s*=\s*|mang\s+(?:d\s*=\s*)?)(\d+)\s*byte", q_low)
        m_v = re.search(r"(\d+(?:[.,]\d+)?)\s*(mbit/s|kbit/s|bit/s)", q_low)
        no_ifs = bool(re.search(r"không\s*tính\s*3\s*bit|chưa\s*tính\s*3\s*bit", q_low))
        with_ifs = bool(re.search(r"bao\s*gồm\s*(?:cả\s*)?3\s*bit|kể\s*cả\s*3\s*bit|cộng\s*(?:thêm\s*)?3\s*bit", q_low))
        if (is_2a or is_2b) and m_d and m_v and (no_ifs ^ with_ifs):
            d_bytes = int(m_d.group(1))
            base_bits = 64 if is_2b else 44
            ifs_bits = 3 if with_ifs else 0
            n_bits = base_bits + 8 * d_bytes + ifs_bits
            v_val = float(m_v.group(1).replace(",", "."))
            v_bps = v_val * (1e6 if "m" in m_v.group(2) else (1e3 if "k" in m_v.group(2) else 1.0))
            if 0 <= d_bytes <= 8 and v_bps > 0:
                t_us = (n_bits / v_bps) * 1e6
                t_ms = t_us / 1000.0
                ver_lbl = "CAN 2.0B (64 + 8d)" if is_2b else "CAN 2.0A (44 + 8d)"
                reports.append(
                    f"[Kiểm chứng Khung {ver_lbl} chuẩn xác (0B Python Sandbox)]\n"
                    f"- d = {d_bytes} byte, Interframe Space = {ifs_bits} bit -> Tổng số bit N = {base_bits} + 8×{d_bytes} + {ifs_bits} = {n_bits} bit\n"
                    f"- Thời gian truyền T = {n_bits} / {v_bps:g} = {t_us:.2f} μs ({t_ms:.4f} ms)"
                )
                if code_prev is None:
                    code_prev = f"N = {base_bits} + 8*{d_bytes} + {ifs_bits}; T_us = N / {v_bps:g} * 1e6; print(N, T_us)"
                    out_prev = f"N={n_bits} bit, T={t_us:.2f} us"
                skip_codegen = True

    # 7. Deterministic Modbus RTU vs Modbus ASCII Bit Comparison (0B)
    if "modbus" in q_low and "rtu" in q_low and "ascii" in q_low:
        m_d = re.search(r"(?:dữ\s*liệu(?:\s*dài)?\s*(?:d\s*=\s*)?|\bd\s*=\s*)(\d+)\s*byte|(\d+)\s*byte\s*dữ\s*liệu", q_low)
        has_std_11_10 = ("11 bit" in q_low and "10 bit" in q_low) or ("1 bit parity" in q_low and "1 bit stop" in q_low)
        if m_d and has_std_11_10:
            d_b = int(m_d.group(1) or m_d.group(2))
            rtu_bits = 11 * (4 + d_b)
            ascii_chars = 1 + 2 + 2 + 2 * d_b + 2 + 2
            ascii_bits = 10 * ascii_chars
            diff_bits = ascii_bits - rtu_bits
            reports.append(
                f"[Kiểm chứng Modbus RTU vs ASCII chuẩn xác (0B Python Sandbox)]\n"
                f"- Dữ liệu d = {d_b} byte (1 bit parity, 1 bit stop):\n"
                f"- Modbus RTU: 11 bit/ký tự × (4 + {d_b}) byte = {rtu_bits} bit\n"
                f"- Modbus ASCII: 10 bit/ký tự × (1':' + 2 địa chỉ + 2 mã hàm + {2 * d_b} dữ liệu + 2 LRC + 2 CR/LF = {ascii_chars} ký tự) = {ascii_bits} bit\n"
                f"- Chênh lệch: ASCII nhiều hơn RTU đúng {diff_bits} bit"
            )
            if code_prev is None:
                code_prev = f"rtu = 11*(4+{d_b}); asc = 10*(9+2*{d_b}); print(rtu, asc, asc-rtu)"
                out_prev = f"RTU={rtu_bits} bit, ASCII={ascii_bits} bit, diff={diff_bits} bit"
            if not re.search(r"bit/s|bps|thời\s*gian", q_low):
                skip_codegen = True

    # 8. Deterministic BER (Bit Error Rate) Precheck (0B)
    if re.search(r"\bber\b|t[ỷỉ]\s*lệ\s*(?:lỗi\s*)?bit|bit\s+error\s+rate", q_low):
        sup_map = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
        q_norm_pow = q_low.translate(sup_map)
        m_tot_pow = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:[×x\*]\s*)?10\^?(\d+)\s*bit", q_norm_pow)
        m_tot_10 = re.search(r"\b10\^?(\d+)\s*bit", q_norm_pow)
        m_tot_sci = re.search(r"(\d+(?:[.,]\d+)?)\s*e\s*\+?(\d+)\s*bit", q_norm_pow)
        m_err = re.search(r"(\d+)\s*bit\s*(?:bị\s*)?(?:lỗi|sai)", q_norm_pow)
        n_total: float | None = None
        if m_tot_pow:
            n_total = float(m_tot_pow.group(1).replace(",", ".")) * (10.0 ** int(m_tot_pow.group(2)))
        elif m_tot_10:
            n_total = 10.0 ** int(m_tot_10.group(1))
        elif m_tot_sci:
            n_total = float(m_tot_sci.group(1).replace(",", ".")) * (10.0 ** int(m_tot_sci.group(2)))
        if n_total and m_err and n_total > 0:
            n_err = int(m_err.group(1))
            ber = n_err / n_total
            reports.append(
                f"[Kiểm chứng Tỷ lệ lỗi bit BER (0B Python Sandbox)]\n"
                f"- Số bit lỗi = {n_err}, Tổng số bit truyền = {n_total:.3e}\n"
                f"- BER = {n_err} / {n_total:.3e} = {ber:.3e} ({ber:.10g})"
            )

    return reports, code_prev, out_prev, skip_codegen


class AdaptiveRAGSolver:
    def __init__(self, cfg: Settings, retriever: HybridRetriever, llm: LocalVLLMClient) -> None:
        self.cfg = cfg
        self.retriever = retriever
        self.llm = llm
        self._retrieve_lock = threading.Lock()

    async def _retrieve_async(
        self,
        pq: ParsedQuestion,
        escalated: bool = False,
        max_candidates: int | None = None,
    ) -> RetrievedContext:
        def _run() -> RetrievedContext:
            with self._retrieve_lock:
                return self.retriever.retrieve(pq, escalated=escalated, max_candidates=max_candidates)

        return await asyncio.to_thread(_run)

    def _format_user_prompt(self, pq: ParsedQuestion, ctx: RetrievedContext, has_image: bool = False) -> str:
        opts_text = "\n".join(f"{k}. {v}" for k, v in pq.options.items())
        visual_note = (
            "\n\n=== LƯU Ý QUAN TRỌNG VỀ ẢNH ĐÍNH KÈM ===\n"
            "Ảnh gốc của câu hỏi (kèm sơ đồ/đồ thị/giản đồ) được đính kèm trực tiếp ở đầu tin nhắn này. "
            "Hãy QUAN SÁT TRỰC TIẾP trên ảnh gốc (đọc chính xác tọa độ từng đường cong trên đồ thị, "
            "đọc chính xác từng mũi tên/thông số trên sơ đồ, quan sát kỹ CẢ hai nửa trái và phải của giản đồ sóng; "
            "nếu câu hỏi có chuỗi bit nhị phân dài cho nhồi bit/CRC, hãy tự đếm lại từng cụm bit '1' liên tiếp trực tiếp trên ảnh gốc thay vì tin mù chuỗi OCR) "
            "kết hợp đối chiếu chặt với tên Hình và nội dung giáo trình truy xuất ở trên để đảm bảo MỌI vế của phương án chọn đều khớp hoàn toàn với ảnh gốc lẫn giáo trình — "
            "TUYỆT ĐỐI KHÔNG chọn phương án có vế mâu thuẫn với những gì chính bạn vừa nhận diện!"
            if has_image
            else ""
        )
        return (
            f"=== TÀI LIỆU GIÁO TRÌNH TRUY XUẤT ===\n{ctx.formatted_context}\n\n"
            f"=== CÂU HỎI CẦN GIẢI ===\n"
            f"Loại câu hỏi: ({pq.question_type_label})\n"
            f"Câu hỏi: {pq.question}\n"
            f"Các phương án:\n{opts_text}{visual_note}"
        )

    async def _run_calculation_branch(
        self,
        pq: ParsedQuestion,
        ctx: RetrievedContext,
        n_runs: int,
        remaining_sec: float,
        enable_thinking: bool = False,
        image_url: str | None = None,
        progress_cb: Callable[[dict[str, Any]], None] | None = None,
    ) -> tuple[list[tuple[list[str], dict[str, bool], str, bool]], str | None, str | None]:
        """Two-step Program-of-Thought: (1) generate & run Python sandbox, (2) grounded final selection."""
        base_prompt = self._format_user_prompt(pq, ctx, has_image=bool(image_url))

        async def _exec_code_gens(gens_list: list[LLMGeneration]) -> tuple[list[str], str | None, str | None]:
            extracted: list[tuple[int, str]] = []
            for idx, g in enumerate(gens_list, 1):
                m = _PYTHON_BLOCK_RE.search(g.content) or _PYTHON_BLOCK_RE.search(g.raw_content)
                if m:
                    extracted.append((idx, m.group(1).strip()))
            if not extracted:
                return [], None, None
            # Run all n=3 isolated subprocesses concurrently (worst-case 3s instead of 9s!)
            results_list: list[SandboxResult] = await asyncio.gather(
                *(asyncio.to_thread(run_python_math, code, 3.0) for _, code in extracted)
            )
            reports: list[str] = []
            b_code: str | None = None
            b_out: str | None = None
            for (idx, code), res in zip(extracted, results_list):
                if res.ok and (res.stdout or res.variables):
                    if b_code is None:
                        b_code = code
                        b_out = res.stdout or json.dumps(res.variables, ensure_ascii=False)
                    reports.append(
                        f"[Lần tính Python #{idx}]\nCode:\n```python\n{code}\n```\n"
                        f"Output: {res.stdout}\nBiến số: {res.variables}"
                    )
            return reports, b_code, b_out

        # Deterministic 0B symbolic pre-check (CRC / Bit-Stuffing invariant / UART Parity, <0.001s)
        pre_reports, pre_code, pre_out, skip_codegen = _auto_symbolic_precheck(pq)

        # Parallel Multi-Script Python Self-Consistency: generate n=3 independent scripts in 1 GPU batch (~1.5s)
        # so a single careless counting/CRC bug cannot cause unanimous false consensus!
        exec_reports: list[str] = []
        best_code: str | None = None
        best_stdout: str | None = None
        if not skip_codegen:
            code_n = min(3, max(1, n_runs))
            if not enable_thinking:
                fast_gens = await self.llm.generate_batch(
                    system_prompt=_SYS_CALC_CODE,
                    user_prompt=base_prompt,
                    n=code_n,
                    temperature=0.22 if code_n > 1 else 0.0,
                    max_tokens=480,
                    timeout_sec=min(28.0, max(10.0, remaining_sec * 0.38)),
                    enable_thinking=False,
                    image_url=image_url,
                )
                exec_reports, best_code, best_stdout = await _exec_code_gens(fast_gens)
                if not exec_reports and not pre_reports:
                    retry_gens = await self.llm.generate_batch(
                        system_prompt=_SYS_CALC_CODE,
                        user_prompt=base_prompt,
                        n=code_n,
                        temperature=0.35,
                        max_tokens=512,
                        timeout_sec=min(30.0, max(10.0, remaining_sec * 0.4)),
                        enable_thinking=False,
                        image_url=image_url,
                    )
                    exec_reports, best_code, best_stdout = await _exec_code_gens(retry_gens)
            else:
                code_gens = await self.llm.generate_batch(
                    system_prompt=_SYS_CALC_CODE,
                    user_prompt=base_prompt,
                    n=code_n,
                    temperature=0.3 if code_n > 1 else 0.1,
                    max_tokens=1536,
                    timeout_sec=min(45.0, max(15.0, remaining_sec * 0.45)),
                    enable_thinking=True,
                    image_url=image_url,
                )
                exec_reports, best_code, best_stdout = await _exec_code_gens(code_gens)

        if pre_reports:
            exec_reports = pre_reports + exec_reports
            if best_code is None:
                best_code, best_stdout = pre_code, pre_out

        if exec_reports:
            if progress_cb and (not enable_thinking) and (not skip_codegen) and pq.question_type != "multi_choice":
                progress_cb(
                    {
                        "stage": "calc_final",
                        "pct": 75,
                        "fast_track": True,
                        "bell_ready": True,
                        "eta_sec": 2.8,
                        "label": "Python đã tính xong — đang chốt đáp án (~2.5–3s)",
                    }
                )
            sys_prompt = _SYS_CALC_FINAL
            if pq.question_type == "multi_choice":
                sys_prompt = _SYS_MULTI
            elif pq.question_type == "true_false":
                sys_prompt = _SYS_TRUE_FALSE
            final_prompt = (
                base_prompt
                + "\n\n=== KẾT QUẢ TÍNH TOÁN TỪ PYTHON SANDBOX (N=3 LẦN CHẠY ĐỘC LẬP) ===\n"
                + "\n\n".join(exec_reports)
            )
            final_gens = await self.llm.generate_batch(
                system_prompt=sys_prompt,
                user_prompt=final_prompt,
                n=n_runs,
                temperature=self.cfg.llm_temperature if n_runs > 1 else 0.1,
                max_tokens=2048 if enable_thinking else 768,
                timeout_sec=min(45.0, max(15.0, remaining_sec * 0.55)),
                enable_thinking=enable_thinking,
            )
            return [_parse_single_generation(g, pq) for g in final_gens], best_code, best_stdout

        # Fallback to direct thinking if no Python block produced valid output
        sys_prompt = (
            _SYS_MULTI
            if pq.question_type == "multi_choice"
            else (_SYS_TRUE_FALSE if pq.question_type == "true_false" else _SYS_SINGLE)
        )
        gens = await self.llm.generate_batch(
            system_prompt=sys_prompt,
            user_prompt=base_prompt,
            n=n_runs,
            max_tokens=2048 if enable_thinking else 512,
            timeout_sec=min(45.0, max(15.0, remaining_sec * 0.55)),
            enable_thinking=enable_thinking,
        )
        return [_parse_single_generation(g, pq) for g in gens], None, None

    async def _solve_multi_choice_decomposed(
        self,
        pq: ParsedQuestion,
        base_ctx: RetrievedContext,
        n_runs: int,
        remaining_sec: float,
        escalated: bool = False,
        enable_thinking: bool = False,
        image_url: str | None = None,
    ) -> tuple[list[str], float, str, str, bool, RetrievedContext]:
        """Decompose (Chọn nhiều đáp án) into 4 parallel independent True/False option verifications.

        Merges shared overview passages from `base_ctx` (Top-3) with dedicated per-option passages (Top-2)
        so each option sees BOTH the question-wide overview list (e.g. Ch1 fieldbus list / Sec 5.2 criteria)
        AND its own specific protocol details. Any split option (e.g. 1/3 or 2/3) receives targeted Deep Thinking!
        """
        per_opt_n = min(3, max(1, n_runs))
        valid_keys = list(pq.options.keys())
        deadline = time.perf_counter() + max(10.0, remaining_sec)

        def _merge_option_context(opt_ctx: RetrievedContext) -> str:
            parts: list[str] = []
            seen: set[str] = set()
            total = 0
            limit = 16000 if not escalated else 26000
            # Interleave: Top-3 option-specific passages (including sub-clauses) first, then Top-3 shared overview passages!
            ordered = list(opt_ctx.passages[:3]) + list(base_ctx.passages[:3]) + list(opt_ctx.passages[3:5])
            for p in ordered:
                if p.get("is_full_parent", True) and p.get("parent_id"):
                    dedup_key = f"parent:{p['parent_id']}"
                elif p.get("chunk_id"):
                    dedup_key = f"chunk:{p['chunk_id']}"
                elif p.get("parent_id"):
                    dedup_key = f"parent:{p['parent_id']}"
                else:
                    dedup_key = ""
                if dedup_key and dedup_key in seen:
                    continue
                if dedup_key:
                    seen.add(dedup_key)
                txt = p.get("text", "")
                if not txt:
                    continue
                pages = p.get("book_pages") or p.get("pdf_pages") or []
                blk = f"[Mục: {p.get('breadcrumb', '')} | Trang: {pages}]\n{txt}"
                if total + len(blk) > limit and parts:
                    break
                parts.append(blk)
                total += len(blk)
            if not parts:
                base_str = opt_ctx.formatted_context or base_ctx.formatted_context
            else:
                base_str = "\n\n---\n\n".join(parts)

            # Also inject deduplicated structured spec_tables & formula_bank so multi-choice never misses table specs!
            extra_blocks: list[str] = []
            seen_sp: set[str] = set()
            for sp in list(opt_ctx.matched_specs or []) + list(base_ctx.matched_specs or []):
                ent = str(sp.get("entity", ""))
                if ent and ent not in seen_sp and len(seen_sp) < 2:
                    seen_sp.add(ent)
                    sp_lines = [f"[Bảng thông số chuẩn: {ent}]"]
                    for k_sp, v_sp in (sp.get("specs") or {}).items():
                        sp_lines.append(f"- {k_sp}: {v_sp}")
                    extra_blocks.append("\n".join(sp_lines))
            seen_fm: set[str] = set()
            for fm in list(opt_ctx.matched_formulas or []) + list(base_ctx.matched_formulas or []):
                fn = str(fm.get("name", ""))
                if fn and fn not in seen_fm and len(seen_fm) < 2:
                    seen_fm.add(fn)
                    extra_blocks.append(f"[Công thức: {fn}] {fm.get('latex', '')} ({fm.get('conditions', '')})")
            if extra_blocks:
                return "\n\n".join(extra_blocks) + "\n\n---\n\n" + base_str
            return base_str

        def _tally_opt_gens(gens: list[LLMGeneration], opt_key: str) -> tuple[int, int, int, str]:
            yes_v = 0
            valid_v = 0
            insuff_v = 0
            reason = ""
            for g in gens:
                obj = _extract_json_obj(g.content) or _extract_json_obj(g.raw_content)
                if isinstance(obj, dict):
                    parsed_flag: bool | None = None
                    if isinstance(obj.get("is_correct"), bool):
                        parsed_flag = obj["is_correct"]
                    elif "answers" in obj:
                        parsed_flag = opt_key in _normalize_answers(
                            obj.get("answers"), valid_keys, "multi_choice", allow_empty=True
                        )
                    if parsed_flag is not None:
                        valid_v += 1
                        if parsed_flag:
                            yes_v += 1
                    if obj.get("insufficient_context"):
                        insuff_v += 1
                    if not reason and obj.get("reason"):
                        reason = str(obj["reason"]).strip()
                else:
                    m_t = re.search(r'"is_correct"\s*:\s*true', g.content, re.IGNORECASE)
                    m_f = re.search(r'"is_correct"\s*:\s*false', g.content, re.IGNORECASE)
                    if m_t and not m_f:
                        valid_v += 1
                        yes_v += 1
                    elif m_f and not m_t:
                        valid_v += 1
                    if not reason:
                        reason = g.content.strip()[:160]
            return yes_v, valid_v, insuff_v, reason

        all_opts_ref = "\n".join(f"  {k}. {pq.options[k]}" for k in valid_keys)
        avg_opt_len = sum(len(pq.options[k]) for k in valid_keys) / max(1, len(valid_keys))
        show_contrast_ref = avg_opt_len >= 55.0

        async def verify_one_option(opt_key: str) -> tuple[str, bool, int, int, float, str, str, bool, list[dict], str]:
            opt_txt = pq.options[opt_key]
            sub_pq = parse_question(
                question=f"{opt_txt} — {pq.question}",
                options={"A": "Đúng", "B": "Sai"},
                question_type="true_false",
            )
            try:
                opt_ctx = await self._retrieve_async(
                    sub_pq, escalated=escalated, max_candidates=24 if escalated else 12
                )
            except Exception:
                opt_ctx = base_ctx

            # Compound-option sub-clause BM25 augmentation (<1ms CPU): if an option pairs multiple systems
            # (e.g. "PROFIBUS-PA (kỹ thuật MBP) và INTERBUS-Loop"), ensure EACH clause has direct textbook evidence!
            sub_clauses = [
                c.strip()
                for c in re.split(r"\s+và\s+|[,;/]+", opt_txt)
                if len(c.strip()) >= 4
            ]
            if len(sub_clauses) >= 2 and getattr(self.retriever, "bm25", None) is not None and getattr(self.retriever, "chunks", None):
                extra_passages: list[dict] = []
                existing_cids = {p.get("chunk_id") for p in opt_ctx.passages}
                existing_pids = {p.get("parent_id") for p in opt_ctx.passages if p.get("is_full_parent", True)}
                for clause in sub_clauses[:4]:
                    hits = self.retriever.bm25.search(f"{clause} {pq.question}", top_k=2)
                    for cid, sc in hits:
                        chk = self.retriever.chunks.get(cid)
                        if not chk:
                            continue
                        pid = chk.get("parent_id", cid)
                        if cid in existing_cids or pid in existing_pids:
                            break
                        parent = self.retriever.sections.get(pid) if getattr(self.retriever, "sections", None) else None
                        if parent and len(parent.get("text", "")) <= 4200:
                            existing_pids.add(pid)
                            extra_passages.append(
                                {
                                    "chunk_id": cid,
                                    "parent_id": pid,
                                    "is_full_parent": True,
                                    "breadcrumb": parent.get("breadcrumb", chk.get("breadcrumb", "")),
                                    "book_pages": parent.get("book_pages") or parent.get("pdf_pages") or [],
                                    "pdf_pages": chk.get("pdf_pages", []),
                                    "score": round(float(sc), 4),
                                    "text": parent["text"],
                                }
                            )
                        else:
                            existing_cids.add(cid)
                            extra_passages.append(
                                {
                                    "chunk_id": cid,
                                    "parent_id": pid,
                                    "is_full_parent": False,
                                    "breadcrumb": chk.get("breadcrumb", ""),
                                    "book_pages": chk.get("book_pages") or chk.get("pdf_pages") or [],
                                    "pdf_pages": chk.get("pdf_pages", []),
                                    "score": round(float(sc), 4),
                                    "text": chk["text"],
                                }
                            )
                        break
                if extra_passages:
                    opt_ctx = RetrievedContext(
                        passages=list(opt_ctx.passages[:2]) + extra_passages + list(opt_ctx.passages[2:]),
                        matched_specs=opt_ctx.matched_specs,
                        matched_formulas=opt_ctx.matched_formulas,
                        formatted_context=opt_ctx.formatted_context,
                    )

            merged_ctx_str = _merge_option_context(opt_ctx)
            contrast_block = (
                f"\n(Danh sách các phương án khác chỉ để nhận diện bẫy mâu thuẫn trực tiếp — bạn CHỈ chấm Đúng/Sai cho riêng phương án {opt_key}):\n{all_opts_ref}"
                if show_contrast_ref
                else ""
            )
            user_p = (
                f"=== TÀI LIỆU GIÁO TRÌNH TRUY XUẤT (TỔNG QUAN + CHI TIẾT PHƯƠNG ÁN {opt_key}) ===\n{merged_ctx_str}\n\n"
                f"=== CÂU HỎI CHỌN NHIỀU ĐÁP ÁN ===\n{pq.question}{contrast_block}\n\n"
                f"=== PHƯƠNG ÁN DUY NHẤT CẦN KIỂM TRA ===\n{opt_key}. {opt_txt}"
            )
            gens = await self.llm.generate_batch(
                system_prompt=_SYS_MULTI_SINGLE_OPT,
                user_prompt=user_p,
                n=per_opt_n,
                temperature=0.2 if per_opt_n > 1 else 0.1,
                max_tokens=2048 if enable_thinking else 512,
                timeout_sec=min(45.0, max(15.0, remaining_sec)),
                enable_thinking=enable_thinking,
                image_url=image_url,
            )
            yes_votes, valid_votes, insuff_votes, best_reason = _tally_opt_gens(gens, opt_key)
            req_n = max(1, len(gens))
            no_votes = max(0, valid_votes - yes_votes)

            # Targeted Deep Thinking tie-breaker ONLY for split/uncertain options (e.g. 1/3, 2/3, or 0 valid) — bounded by live deadline!
            is_split = (valid_votes == 0) or (valid_votes < req_n) or (0 < yes_votes < valid_votes) or (insuff_votes > req_n / 2.0)
            live_rem_tb = deadline - time.perf_counter()
            if is_split and (not enable_thinking) and self.cfg.enable_escalation and live_rem_tb >= 16.0:
                try:
                    think_gens = await self.llm.generate_batch(
                        system_prompt=_SYS_MULTI_SINGLE_OPT,
                        user_prompt=user_p,
                        n=1,
                        temperature=0.1,
                        max_tokens=1280,
                        timeout_sec=min(18.0, max(8.0, live_rem_tb * 0.40)),
                        enable_thinking=True,
                        image_url=image_url,
                    )
                    ty, tv, ti, tr = _tally_opt_gens(think_gens, opt_key)
                    if tv > 0:
                        # Preserve honest initial split history and cap tie-broken confidence at 0.75 (never fake 100% CHỐT!)
                        is_yes = ty > 0
                        vote_lbl = f"{opt_key}:{yes_votes}/{req_n}->T:{'Đ' if is_yes else 'S'}"
                        opt_conf = 0.75 if valid_votes > 0 else 0.55
                        return (
                            opt_key,
                            is_yes,
                            yes_votes,
                            req_n,
                            opt_conf,
                            vote_lbl,
                            tr or best_reason,
                            ti > 0,
                            opt_ctx.passages[:2],
                            user_p,
                        )
                except Exception:
                    pass

            if valid_votes == 0:
                return opt_key, False, 0, req_n, 0.0, f"{opt_key}:0/{req_n}(err)", best_reason, True, opt_ctx.passages[:2], user_p

            is_yes = yes_votes > (valid_votes / 2.0)
            # Honest confidence: winning votes divided by total requested runs (so 1 valid out of 3 = 0.333, never 1.0!)
            opt_conf = max(yes_votes, no_votes) / req_n
            vote_lbl = f"{opt_key}:{yes_votes}/{req_n}" if valid_votes == req_n else f"{opt_key}:{yes_votes}/{valid_votes}of{req_n}"
            return opt_key, is_yes, yes_votes, req_n, opt_conf, vote_lbl, best_reason, (insuff_votes >= req_n / 2.0), opt_ctx.passages[:2], user_p

        async def verify_holistic() -> set[str] | None:
            """Parallel Holistic cross-check over all options at once (zero extra wall-clock via vLLM batching!)."""
            try:
                hol_prompt = self._format_user_prompt(pq, base_ctx, has_image=bool(image_url))
                h_gens = await self.llm.generate_batch(
                    system_prompt=_SYS_MULTI,
                    user_prompt=hol_prompt,
                    n=1,
                    temperature=0.1,
                    max_tokens=1536 if enable_thinking else 640,
                    timeout_sec=min(35.0, max(12.0, remaining_sec * 0.6)),
                    enable_thinking=enable_thinking,
                    image_url=image_url,
                )
                if not h_gens:
                    return None
                obj = _extract_json_obj(h_gens[0].content) or _extract_json_obj(h_gens[0].raw_content)
                if not isinstance(obj, dict) or ("answers" not in obj and "option_verdicts" not in obj):
                    return None
                h_ans, _, _, _ = _parse_single_generation(h_gens[0], pq)
                return set(h_ans) if h_ans else None
            except Exception:
                return None

        # Run all 4 independent per-option verifiers + 1 holistic verifier CONCURRENTLY in 1 vLLM batch!
        gathered = await asyncio.gather(
            *(verify_one_option(k) for k in valid_keys),
            verify_holistic(),
        )
        raw_results = list(gathered[:-1])
        hol_set: set[str] | None = gathered[-1]

        # Cross-verification arbitration: ONLY arbitrate options where Independent and Holistic DISAGREE!
        async def arbitrate_disagreement(
            item: tuple[str, bool, int, int, float, str, str, bool, list[dict], str],
        ) -> tuple[str, bool, int, int, float, str, str, bool, list[dict]]:
            k, is_yes, yv, tot, opt_conf, vote_lbl, reason, ins, opt_passages, user_p = item
            if hol_set is None:
                return k, is_yes, yv, tot, opt_conf, vote_lbl, reason, ins, opt_passages
            hol_yes = k in hol_set
            if hol_yes == is_yes:
                # Both independent and holistic AGREE!
                return k, is_yes, yv, tot, opt_conf, vote_lbl, reason, ins, opt_passages

            # Disagreement detected between Independent and Holistic -> targeted 1-shot Deep Thinking check!
            # Guard: track live deadline and avoid back-to-back Deep Thinking if option already ran tie-break!
            live_rem_arb = deadline - time.perf_counter()
            already_deep = "->T:" in vote_lbl
            if (not enable_thinking) and (not already_deep) and self.cfg.enable_escalation and live_rem_arb >= 12.0:
                try:
                    arb_prompt = (
                        user_p
                        + f"\n\n=== LƯU Ý KIỂM TRA CHÉO (BẤT ĐỒNG GIỮA 2 LUỒNG) ===\n"
                        f"Hai luồng đánh giá đang trái chiều về phương án {k} "
                        f"(Đánh giá độc lập: {'Đúng' if is_yes else 'Sai'}, Đánh giá tổng thể cả câu: {'Đúng' if hol_yes else 'Sai'}). "
                        f"Hãy đối chiếu kỹ TẤT CẢ các ý của phương án {k} với trích dẫn giáo trình ở trên "
                        f"(phân biệt rõ từ đồng nghĩa tiếng Việt với sai lệch kỹ thuật thực sự) để chốt chính xác Đúng hay Sai!"
                    )
                    arb_gens = await self.llm.generate_batch(
                        system_prompt=_SYS_MULTI_SINGLE_OPT,
                        user_prompt=arb_prompt,
                        n=1,
                        temperature=0.1,
                        max_tokens=1024,
                        timeout_sec=min(16.0, max(8.0, live_rem_arb * 0.45)),
                        enable_thinking=True,
                        image_url=image_url,
                    )
                    ay, av, ai, ar = _tally_opt_gens(arb_gens, k)
                    if av > 0:
                        new_yes = ay > 0
                        new_lbl = f"{vote_lbl}|H:{'Đ' if hol_yes else 'S'}->T:{'Đ' if new_yes else 'S'}"
                        return k, new_yes, yv, tot, min(opt_conf, 0.80), new_lbl, (ar or reason), (ai > 0), opt_passages
                except Exception:
                    pass

            # Disagreement without arbitration (e.g., already in Pass 2 or low time): reflect honest uncertainty
            return k, is_yes, yv, tot, min(opt_conf, 0.70), f"{vote_lbl}|H:{'Đ' if hol_yes else 'S'}", reason, ins, opt_passages

        results = await asyncio.gather(*(arbitrate_disagreement(it) for it in raw_results))

        chosen: list[str] = []
        agreements: list[float] = []
        vote_parts: list[str] = []
        expl_parts: list[str] = []
        any_insuff = False
        merged_passages: list[dict] = list(base_ctx.passages)
        seen_ids = {p.get("parent_id", p.get("chunk_id")) for p in merged_passages}

        for k, is_yes, yv, tot, opt_conf, vote_lbl, reason, ins, opt_passages in results:
            if is_yes:
                chosen.append(k)
            agreements.append(opt_conf)
            vote_parts.append(vote_lbl)
            tag = "Đúng" if is_yes else "Sai"
            expl_parts.append(f"{k} ({tag}): {reason}")
            if ins:
                any_insuff = True
            for p in opt_passages:
                pid = p.get("parent_id", p.get("chunk_id"))
                if pid not in seen_ids:
                    seen_ids.add(pid)
                    merged_passages.append(p)

        used_fallback = False
        if not chosen and results:
            best_opt = max(results, key=lambda r: (r[2], r[4]))
            chosen = [best_opt[0]]
            used_fallback = True

        conf = min(agreements) if agreements else 0.0
        # Honest Confidence Gate caps:
        # - All options rejected (fallback): never report high confidence (<= 0.35)!
        # - Multi-choice returning only 1 option on Pass 1: cap at 0.55 to trigger Pass 2 double-check!
        if used_fallback:
            conf = min(conf, 0.35)
        elif len(chosen) == 1 and len(valid_keys) >= 3:
            conf = min(conf, 0.55)
        conf = round(conf, 3)
        out_ctx = RetrievedContext(
            passages=merged_passages,
            matched_specs=base_ctx.matched_specs,
            matched_formulas=base_ctx.matched_formulas,
            formatted_context=base_ctx.formatted_context,
        )
        return sorted(chosen), conf, " | ".join(vote_parts), " | ".join(expl_parts), any_insuff, out_ctx

    async def solve(
        self,
        raw_text: str | None = None,
        question: str | None = None,
        options: dict[str, str] | None = None,
        question_type: str | None = None,
        image_base64: str | None = None,
        mime_type: str = "image/png",
        progress_cb: Callable[[dict[str, Any]], None] | None = None,
    ) -> SolveResult:
        def _emit(ev: dict[str, Any]) -> None:
            if progress_cb:
                try:
                    progress_cb(ev)
                except Exception:
                    pass

        t0 = time.perf_counter()
        _emit({"stage": "retrieve", "pct": 15, "fast_track": False, "bell_ready": False, "label": "Đang truy xuất giáo trình..."})
        pq = parse_question(raw_text=raw_text, question=question, options=options, question_type=question_type)

        # True Multimodal Visual-RAG: attach the original screenshot directly to Qwen3.5-4B solver
        # when OCR emitted an embedded [HÌNH...] tag OR when a calculation contains a long binary bit string
        # (so VLM double-checks consecutive '11111' bits directly on the screenshot for Bit-Stuffing/CRC!).
        probe_text = f"{raw_text or ''} {question or ''}"
        has_diagram = bool(image_base64 and _VISUAL_CUE_RE.search(probe_text))
        has_long_bits = bool(
            image_base64 and pq.needs_calculation and re.search(r"\b[01]*(?:1{4,}|0{4,})[01]*\b", pq.question)
        )
        # If deterministic 0B symbolic precheck already uniquely verified bit-stuffing/CRC/octal without a diagram,
        # skip redundant 70s VLM image attachment on codegen!
        if has_long_bits and not has_diagram:
            _, _, _, pre_skip = _auto_symbolic_precheck(pq)
            if pre_skip:
                has_long_bits = False
        use_visual = has_diagram or has_long_bits
        image_url = normalize_image_data_url(image_base64, mime_type) if use_visual and image_base64 else None

        # Never hijack multi_choice away from decomposed per-option verification!
        # For true_false, only invoke Python Math Sandbox on explicit calculation formulas (not static spec numbers).
        run_calc = pq.needs_calculation and (pq.question_type != "multi_choice")
        if run_calc and pq.question_type == "true_false":
            explicit_tf_math = bool(
                re.search(r"tính\b|bằng\s+bao|tỷ\s*số|tỉ\s*số|nhồi\s*bit|bit\s*stuff|crc|lrc|nyquist|shannon|hamming|l\s*[·*]\s*v|t_s|t_b", pq.question, re.IGNORECASE)
            )
            if not explicit_tf_math:
                run_calc = False
        if has_diagram and run_calc:
            explicit_compute = bool(
                re.search(r"tỷ\s*số|nhồi\s*bit|bit\s*stuff|crc|tính\s+|công\s*thức|chu\s*kỳ\s*bit", pq.question, re.IGNORECASE)
            )
            if not explicit_compute:
                run_calc = False

        # Pass 1: Precision Option-Aware Hybrid Retrieval (always retrieve shared overview base_ctx!)
        is_decomposed_multi = (not run_calc) and pq.question_type == "multi_choice" and len(pq.options) >= 2
        ctx = await self._retrieve_async(pq, escalated=False, max_candidates=20)
        n_runs = self.cfg.self_consistency_n
        rem = max(10.0, self.cfg.max_time_budget_sec - (time.perf_counter() - t0))

        # Fast-Lock Gateway: ONLY signal early-bell (~3s) on high-confidence single-pass questions
        # (pure theory / true-false / deterministic 0B fast-path calc, no visual diagram, top-1 reranker >= 0.90)
        top1_score = float(ctx.passages[0].get("score", 0.0)) if ctx.passages else 0.0
        pre_skip_fast = False
        if run_calc:
            _, _, _, pre_skip_fast = _auto_symbolic_precheck(pq)
        is_fast_track = bool(
            (pq.question_type in ("single_choice", "true_false"))
            and (not use_visual)
            and ((not run_calc) or pre_skip_fast)
            and (top1_score >= 0.90)
        )
        if is_fast_track:
            _emit(
                {
                    "stage": "fast_solve",
                    "pct": 45,
                    "fast_track": True,
                    "bell_ready": True,
                    "eta_sec": 3.0,
                    "label": "Câu nhanh (độ khớp cao) — có thể bấm chuông trước (~3s)",
                }
            )
        elif run_calc:
            _emit(
                {
                    "stage": "calc_code",
                    "pct": 35,
                    "fast_track": False,
                    "bell_ready": False,
                    "label": "Đang tính toán bằng Python Sandbox...",
                }
            )
        elif is_decomposed_multi:
            _emit(
                {
                    "stage": "multi_verify",
                    "pct": 35,
                    "fast_track": False,
                    "bell_ready": False,
                    "label": "Câu nhiều đáp án — chờ hiện kết quả mới bấm",
                }
            )
        else:
            _emit(
                {
                    "stage": "solve",
                    "pct": 35,
                    "fast_track": False,
                    "bell_ready": False,
                    "label": "Câu phức tạp — chờ hiện kết quả mới bấm",
                }
            )

        py_code: str | None = None
        py_out: str | None = None
        escalated = False

        if pq.question_type == "open_qa":
            _emit(
                {
                    "stage": "solve",
                    "pct": 55,
                    "fast_track": False,
                    "bell_ready": False,
                    "label": "Synthesizing grounded answer...",
                }
            )
            prompt_text = self._format_user_prompt(pq, ctx, has_image=use_visual)
            if run_calc:
                pre_reports, py_code, py_out, _ = _auto_symbolic_precheck(pq)
                if pre_reports:
                    prompt_text += "\n\n=== SYMBOLIC VERIFICATION ===\n" + "\n\n".join(pre_reports)
            gens = await self.llm.generate_batch(
                system_prompt=_SYS_OPEN_QA,
                user_prompt=prompt_text,
                n=1,
                temperature=0.2,
                max_tokens=1024,
                timeout_sec=min(40.0, rem),
                enable_thinking=False,
                image_url=image_url,
            )
            ans_text = (gens[0].content or "").strip() if gens else "No answer generated."
            _emit({"stage": "done", "pct": 100, "fast_track": False, "bell_ready": False, "label": "Done"})
            citations = [
                {
                    "breadcrumb": p["breadcrumb"],
                    "book_pages": p["book_pages"],
                    "pdf_pages": p["pdf_pages"],
                    "score": p["score"],
                    "excerpt": p["text"][:260].replace("\n", " "),
                }
                for p in ctx.passages[:5]
            ]
            return SolveResult(
                answers=[],
                answer_display=ans_text,
                question_type="open_qa",
                question_type_label="Open QA",
                needs_calculation=run_calc,
                confidence=round(min(1.0, max(0.0, top1_score)), 3) if ctx.passages else 0.0,
                consensus_detail="open_qa",
                explanation=ans_text,
                citations=citations,
                python_code=py_code,
                python_output=py_out,
                escalated=False,
                used_image=use_visual,
                latency_sec=round(time.perf_counter() - t0, 2),
            )

        if run_calc:
            runs, py_code, py_out = await self._run_calculation_branch(
                pq,
                ctx,
                n_runs=n_runs,
                remaining_sec=rem,
                enable_thinking=False,
                image_url=image_url,
                progress_cb=_emit,
            )
            answers, conf, consensus_str, expl, insuff = _aggregate_votes(runs, pq)
        elif is_decomposed_multi:
            # Decomposed parallel per-option True/False verification (merged overview + option retrieval!)
            answers, conf, consensus_str, expl, insuff, ctx = await self._solve_multi_choice_decomposed(
                pq,
                ctx,
                n_runs=n_runs,
                remaining_sec=rem,
                escalated=False,
                enable_thinking=False,
                image_url=image_url,
            )
        else:
            sys_prompt = _SYS_TRUE_FALSE if pq.question_type == "true_false" else _SYS_SINGLE
            pass1_n = min(3, n_runs) if use_visual else n_runs
            gens = await self.llm.generate_batch(
                system_prompt=sys_prompt,
                user_prompt=self._format_user_prompt(pq, ctx, has_image=use_visual),
                n=pass1_n,
                temperature=(0.2 if use_visual else self.cfg.llm_temperature) if pass1_n > 1 else 0.1,
                max_tokens=512,
                timeout_sec=min(35.0, rem),
                enable_thinking=False,
                image_url=image_url,
            )
            runs = [_parse_single_generation(g, pq) for g in gens]
            answers, conf, consensus_str, expl, insuff = _aggregate_votes(runs, pq)

        # Pass 2: Adaptive Escalation (expanded context + Deep Thinking) ONLY when Pass 1 disagrees
        # (Also trigger on 2/3 split for true_false/calc where 1 flip costs the whole point!)
        esc_thresh = 0.99 if (pq.question_type == "true_false" or run_calc) else self.cfg.consensus_threshold
        elapsed = time.perf_counter() - t0
        rem2 = self.cfg.max_time_budget_sec - elapsed
        if self.cfg.enable_escalation and (conf < esc_thresh or insuff) and rem2 >= 18.0:
            prov_disp = ", ".join(
                f"{a}. {pq.options.get(a, '')}".strip(" .") if pq.options.get(a) else a for a in answers
            )
            _emit(
                {
                    "stage": "escalated",
                    "pct": 70,
                    "fast_track": False,
                    "bell_ready": False,
                    "provisional": prov_disp,
                    "label": "Đang kiểm chứng sâu Vòng 2 — không bấm sớm!",
                }
            )
            try:
                escalated = True
                ctx_wide = await self._retrieve_async(pq, escalated=True)
                if run_calc:
                    runs2, py_code2, py_out2 = await self._run_calculation_branch(
                        pq, ctx_wide, n_runs=min(3, n_runs), remaining_sec=rem2, enable_thinking=True, image_url=image_url
                    )
                    if py_code2:
                        py_code, py_out = py_code2, py_out2
                    ans2, conf2, cons2, expl2, _ = _aggregate_votes(runs2, pq)
                elif is_decomposed_multi:
                    ans2, conf2, cons2, expl2, _, ctx_wide = await self._solve_multi_choice_decomposed(
                        pq,
                        ctx_wide,
                        n_runs=1,
                        remaining_sec=rem2,
                        escalated=True,
                        enable_thinking=True,
                        image_url=image_url,
                    )
                else:
                    sys_prompt = _SYS_TRUE_FALSE if pq.question_type == "true_false" else _SYS_SINGLE
                    gens2 = await self.llm.generate_batch(
                        system_prompt=sys_prompt,
                        user_prompt=self._format_user_prompt(pq, ctx_wide, has_image=use_visual),
                        n=min(3, n_runs),
                        temperature=0.25,
                        max_tokens=2048,
                        timeout_sec=min(45.0, rem2 - 2.0),
                        enable_thinking=True,
                        image_url=image_url,
                    )
                    runs2 = [_parse_single_generation(g, pq) for g in gens2]
                    ans2, conf2, cons2, expl2, _ = _aggregate_votes(runs2, pq)
                if conf2 >= conf or insuff:
                    answers, conf, consensus_str, expl = ans2, conf2, f"Escalated({cons2})", expl2
                    ctx = ctx_wide
            except Exception:
                escalated = False

        ans_display = ", ".join(
            f"{a}. {pq.options.get(a, '')}".strip(" .") if pq.options.get(a) else a for a in answers
        )
        _emit({"stage": "done", "pct": 100, "fast_track": is_fast_track, "bell_ready": False, "label": "Hoàn tất"})
        citations = [
            {
                "breadcrumb": p["breadcrumb"],
                "book_pages": p["book_pages"],
                "pdf_pages": p["pdf_pages"],
                "score": p["score"],
                "excerpt": p["text"][:260].replace("\n", " "),
            }
            for p in ctx.passages[:5]
        ]

        return SolveResult(
            answers=answers,
            answer_display=ans_display,
            question_type=pq.question_type,
            question_type_label=pq.question_type_label,
            needs_calculation=run_calc,
            confidence=conf,
            consensus_detail=consensus_str,
            explanation=expl,
            citations=citations,
            python_code=py_code,
            python_output=py_out,
            escalated=escalated,
            used_image=use_visual,
            latency_sec=round(time.perf_counter() - t0, 2),
        )
