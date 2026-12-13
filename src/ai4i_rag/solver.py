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
import re
import time
from collections import Counter
from dataclasses import dataclass, field

from .config import Settings
from .llm_client import LLMGeneration, LocalVLLMClient, normalize_image_data_url
from .parser import ParsedQuestion, parse_question
from .retriever import HybridRetriever, RetrievedContext
from .sandbox import SandboxResult, run_python_math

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
- Xuất NGAY 1 khối ```json ... ``` duy nhất, đặt `explanation` (ngắn gọn tối đa 2 câu, nêu rõ con số/trích dẫn) TRƯỚC `answers`:
```json
{
  "explanation": "Ngắn gọn <= 40 từ kèm trích dẫn mục/trang sách",
  "answers": ["A"],
  "insufficient_context": false
}
```
Lưu ý: `answers` BẮT BUỘC chứa ĐÚNG 1 chữ cái hợp lệ trong các phương án đã cho."""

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
- So sánh từng vế của phát biểu với đúng câu chữ trong tài liệu giáo trình:
  * Nếu toàn bộ các vế đều khớp nghĩa với giáo trình → `verdict: "Đúng"`, `answers: ["A"]`.
  * Nếu có bất kỳ chi tiết nào đảo ngược chiều bao hàm, sai đối tượng, sai phạm vi hoặc mâu thuẫn giáo trình → `verdict: "Sai"`, `answers: ["B"]`.
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- Đặt `explanation` rồi `verdict` (`"Đúng"` hoặc `"Sai"`) TRƯỚC `answers` để `answers` khớp tuyệt đối 100% với kết luận vừa viết:
```json
{
  "explanation": "Đối chiếu ngắn gọn <= 35 từ với câu gốc giáo trình",
  "verdict": "Đúng",
  "answers": ["A"],
  "insufficient_context": false
}
```"""

_SYS_MULTI_SINGLE_OPT = """Bạn là chuyên gia Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Nhiệm vụ: Kiểm tra ĐỘC LẬP **CHỈ 1 PHƯƠNG ÁN DUY NHẤT** bên dưới có phải là MỘT đáp án ĐÚNG của câu hỏi chọn nhiều đáp án hay không.
QUY TẮC BẮT BUỘC:
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- LƯU Ý CỰC QUAN TRỌNG: Câu hỏi chọn nhiều đáp án thường chia một danh sách lớn (ví dụ 4 tiêu chí, 8 hệ thống bus, 3 dịch vụ) ra thành 4 phương án A, B, C, D khác nhau. Do đó, phương án đang kiểm tra **CHỈ CẦN LÀ MỘT PHẦN ĐÚNG / THUỘC NHÓM ĐƯỢC HỎI** là `is_correct: true` — TUYỆT ĐỐI KHÔNG bác bỏ chỉ vì phương án đơn lẻ này không liệt kê hết các mục nằm ở phương án khác!
- Nếu bản thân phương án liệt kê nhiều tên (ví dụ "X, Y và Z"), kiểm tra từng tên trong phương án: TẤT CẢ các tên trong phương án đó đều thuộc nhóm câu hỏi yêu cầu → `is_correct: true`; chỉ đánh `false` khi có ít nhất 1 tên trong phương án SAI hoặc KHÔNG thuộc nhóm câu hỏi yêu cầu.
- Viết `reason` (ngắn <= 30 từ, trích dẫn chính xác sách) TRƯỚC `is_correct`, và đảm bảo `is_correct` KHỚP TUYỆT ĐỐI với kết luận trong `reason` (không tự mâu thuẫn!):
```json
{
  "reason": "Trích dẫn ngắn gọn <= 30 từ từ tài liệu giáo trình",
  "is_correct": true,
  "insufficient_context": false
}
```"""

_SYS_CALC_CODE = """Bạn là kỹ sư tính toán Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Nhiệm vụ: Viết 1 đoạn code Python ngắn, chính xác tuyệt đối để tính mọi đại lượng của bài toán dựa trên công thức trong giáo trình.
QUY TẮC BẮT BUỘC:
- KHÔNG viết bất kỳ văn bản giải thích nào bên ngoài khối code. Xuất NGAY ```python ... ```!
- Có sẵn `math`, `sqrt`, `log2`, `bit_stuff(bits, n=5)` (trả về `(chuỗi_sau_nhồi, số_bit_0_đã_nhồi)`), và `crc_remainder(data_bits, gen_bits)` (trả về `(phần_dư_R, chuỗi_gửi_D)`). Với bài nhồi bit hoặc CRC, HÃY GỌI TRỰC TIẾP `bit_stuff(...)` / `crc_remainder(...)`!
- Chú ý đơn vị (kbit/s = 1e3, Mbit/s = 1e6, 1 kbit trong bản tin nêu rõ nếu 1024 bit, μs = 1e-6 s, c = 3e8 m/s).
- CHỈ `print(...)` tên đại lượng và giá trị số/chuỗi tính được. TUYỆT ĐỐI KHÔNG in chữ "Đáp án đúng: A/B/C/D" trong code Python!"""

_SYS_CALC_FINAL = """Bạn là chuyên gia Mạng truyền thông công nghiệp.
Dựa vào tài liệu giáo trình VÀ kết quả số chính xác từ Python Sandbox bên dưới, đối chiếu giá trị số tính được với các phương án A, B, C, D để chọn đáp án khớp nhất.
QUY TẮC BẮT BUỘC:
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- Đặt `explanation` TRƯỚC `answers` để đảm bảo `answers` khớp 100% với con số vừa đối chiếu:
```json
{
  "explanation": "Công thức + giá trị Python tính được + khớp phương án nào (<= 40 từ)",
  "answers": ["D"],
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
        # For true_false, enforce strict consistency with explicit "verdict" ("Đúng" -> A, "Sai" -> B)!
        if pq.question_type == "true_false" and isinstance(obj.get("verdict"), str):
            v_low = obj["verdict"].strip().lower()
            if "đúng" in v_low or v_low == "true":
                ans = ["A"]
            elif "sai" in v_low or v_low == "false":
                ans = ["B"]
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
        if not final_ans:
            best_k = max(valid_keys, key=lambda k: opt_yes_counts[k])
            final_ans = [best_k]

        agreements = [max(c, n - c) / n for c in opt_yes_counts.values()]
        conf = min(agreements) if agreements else 0.0
        detail = " | ".join(f"{k}:{opt_yes_counts[k]}/{n}" for k in valid_keys)
        best_expl = next((e for a, _, e, _ in valid_runs if a == final_ans and e), "") or next(
            (e for _, _, e, _ in valid_runs if e), ""
        )
        return sorted(final_ans), round(conf, 3), detail, best_expl, insuff_ratio >= 0.5

    # Single choice or True/False -> exact tuple majority vote over valid parsed runs
    counts = Counter(tuple(a) for a, _, _, _ in valid_runs)
    winner_tuple, win_votes = counts.most_common(1)[0]
    conf = win_votes / n
    detail = ", ".join(f"{'+'.join(k)}:{v}/{n}" for k, v in counts.most_common())
    best_expl = next((e for a, _, e, _ in valid_runs if tuple(a) == winner_tuple and e), "") or next(
        (e for _, _, e, _ in valid_runs if e), ""
    )
    return list(winner_tuple), round(conf, 3), detail, best_expl, insuff_ratio >= 0.5


class AdaptiveRAGSolver:
    def __init__(self, cfg: Settings, retriever: HybridRetriever, llm: LocalVLLMClient) -> None:
        self.cfg = cfg
        self.retriever = retriever
        self.llm = llm

    def _format_user_prompt(self, pq: ParsedQuestion, ctx: RetrievedContext, has_image: bool = False) -> str:
        opts_text = "\n".join(f"{k}. {v}" for k, v in pq.options.items())
        visual_note = (
            "\n\n=== LƯU Ý QUAN TRỌNG VỀ ẢNH ĐÍNH KÈM ===\n"
            "Ảnh gốc của câu hỏi (kèm sơ đồ/đồ thị/giản đồ) được đính kèm trực tiếp ở đầu tin nhắn này. "
            "Hãy QUAN SÁT TRỰC TIẾP trên ảnh gốc (đọc chính xác tọa độ từng đường cong trên đồ thị, "
            "đọc chính xác từng mũi tên và thông số gắn với đúng nhánh/đoạn trên sơ đồ) kết hợp đối chiếu "
            "với tài liệu giáo trình truy xuất ở trên để chọn đáp án chính xác tuyệt đối — KHÔNG tin mù quáng mô tả tóm tắt nếu khác ảnh gốc!"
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
    ) -> tuple[list[tuple[list[str], dict[str, bool], str, bool]], str | None, str | None]:
        """Two-step Program-of-Thought: (1) generate & run Python sandbox, (2) grounded final selection."""
        base_prompt = self._format_user_prompt(pq, ctx, has_image=bool(image_url))

        def _exec_code_gens(gens_list: list[LLMGeneration]) -> tuple[list[str], str | None, str | None]:
            reports: list[str] = []
            b_code: str | None = None
            b_out: str | None = None
            for idx, g in enumerate(gens_list, 1):
                m = _PYTHON_BLOCK_RE.search(g.content) or _PYTHON_BLOCK_RE.search(g.raw_content)
                if not m:
                    continue
                code = m.group(1).strip()
                res: SandboxResult = run_python_math(code, timeout_sec=3.0)
                if res.ok and (res.stdout or res.variables):
                    if b_code is None:
                        b_code = code
                        b_out = res.stdout or json.dumps(res.variables, ensure_ascii=False)
                    reports.append(
                        f"[Lần tính Python #{idx}]\nCode:\n```python\n{code}\n```\n"
                        f"Output: {res.stdout}\nBiến số: {res.variables}"
                    )
            return reports, b_code, b_out

        # Arena Turbo fast path: 1 deterministic Python script (~1s); fallback to n=3 only if it fails!
        if not enable_thinking:
            fast_gens = await self.llm.generate_batch(
                system_prompt=_SYS_CALC_CODE,
                user_prompt=base_prompt,
                n=1,
                temperature=0.0,
                max_tokens=384,
                timeout_sec=min(25.0, max(10.0, remaining_sec * 0.35)),
                enable_thinking=False,
                image_url=image_url,
            )
            exec_reports, best_code, best_stdout = _exec_code_gens(fast_gens)
            if not exec_reports:
                retry_gens = await self.llm.generate_batch(
                    system_prompt=_SYS_CALC_CODE,
                    user_prompt=base_prompt,
                    n=min(3, max(1, n_runs)),
                    temperature=0.35,
                    max_tokens=512,
                    timeout_sec=min(30.0, max(10.0, remaining_sec * 0.4)),
                    enable_thinking=False,
                    image_url=image_url,
                )
                exec_reports, best_code, best_stdout = _exec_code_gens(retry_gens)
        else:
            code_n = min(3, max(1, n_runs))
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
            exec_reports, best_code, best_stdout = _exec_code_gens(code_gens)

        if exec_reports:
            sys_prompt = _SYS_CALC_FINAL
            if pq.question_type == "multi_choice":
                sys_prompt = _SYS_MULTI
            elif pq.question_type == "true_false":
                sys_prompt = _SYS_TRUE_FALSE
            final_prompt = (
                base_prompt
                + "\n\n=== KẾT QUẢ TÍNH TOÁN CHÍNH XÁC TỪ PYTHON SANDBOX ===\n"
                + "\n\n".join(exec_reports)
            )
            final_gens = await self.llm.generate_batch(
                system_prompt=sys_prompt,
                user_prompt=final_prompt,
                n=n_runs,
                temperature=self.cfg.llm_temperature if n_runs > 1 else 0.1,
                max_tokens=2048 if enable_thinking else 512,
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

        def _merge_option_context(opt_ctx: RetrievedContext) -> str:
            parts: list[str] = []
            seen: set[str] = set()
            total = 0
            limit = 16000 if not escalated else 26000
            # Interleave: Top-2 option-specific passages first, then Top-3 shared question-overview passages!
            ordered = list(opt_ctx.passages[:2]) + list(base_ctx.passages[:3]) + list(opt_ctx.passages[2:4])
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
                return opt_ctx.formatted_context or base_ctx.formatted_context
            return "\n\n---\n\n".join(parts)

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

        async def verify_one_option(opt_key: str) -> tuple[str, bool, int, int, str, bool, list[dict]]:
            opt_txt = pq.options[opt_key]
            sub_pq = parse_question(
                question=f"{opt_txt} — {pq.question}",
                options={"A": "Đúng", "B": "Sai"},
                question_type="true_false",
            )
            try:
                opt_ctx = self.retriever.retrieve(
                    sub_pq, escalated=escalated, max_candidates=24 if escalated else 12
                )
            except Exception:
                opt_ctx = base_ctx

            merged_ctx_str = _merge_option_context(opt_ctx)
            user_p = (
                f"=== TÀI LIỆU GIÁO TRÌNH TRUY XUẤT (TỔNG QUAN + CHI TIẾT PHƯƠNG ÁN {opt_key}) ===\n{merged_ctx_str}\n\n"
                f"=== CÂU HỎI CHỌN NHIỀU ĐÁP ÁN ===\n{pq.question}\n\n"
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
            tot_v = valid_votes if valid_votes > 0 else len(gens)

            # Targeted Deep Thinking tie-breaker ONLY for split/uncertain options (e.g. 1/3 or 2/3) — ~3-4s!
            is_split = (valid_votes == 0) or (0 < yes_votes < tot_v) or (insuff_votes > tot_v / 2.0)
            if is_split and (not enable_thinking) and self.cfg.enable_escalation and remaining_sec >= 18.0:
                try:
                    think_gens = await self.llm.generate_batch(
                        system_prompt=_SYS_MULTI_SINGLE_OPT,
                        user_prompt=user_p,
                        n=1,
                        temperature=0.1,
                        max_tokens=2048,
                        timeout_sec=min(25.0, remaining_sec * 0.45),
                        enable_thinking=True,
                        image_url=image_url,
                    )
                    ty, tv, ti, tr = _tally_opt_gens(think_gens, opt_key)
                    if tv > 0:
                        # Deep thinking verdict carries strong tie-breaking authority on split options
                        is_yes = ty > 0
                        return (
                            opt_key,
                            is_yes,
                            tot_v if is_yes else 0,
                            tot_v,
                            tr or best_reason,
                            ti > 0,
                            opt_ctx.passages[:2],
                        )
                except Exception:
                    pass

            is_yes = yes_votes > (tot_v / 2.0)
            return opt_key, is_yes, yes_votes, tot_v, best_reason, (insuff_votes >= tot_v / 2.0), opt_ctx.passages[:2]

        # Run all options concurrently (vLLM batches them in parallel on L40S in ~1 pass time!)
        results = await asyncio.gather(*(verify_one_option(k) for k in valid_keys))

        chosen: list[str] = []
        agreements: list[float] = []
        vote_parts: list[str] = []
        expl_parts: list[str] = []
        any_insuff = False
        merged_passages: list[dict] = list(base_ctx.passages)
        seen_ids = {p.get("parent_id", p.get("chunk_id")) for p in merged_passages}

        for k, is_yes, yv, tot, reason, ins, opt_passages in results:
            if is_yes:
                chosen.append(k)
            agreements.append(max(yv, tot - yv) / max(1, tot))
            vote_parts.append(f"{k}:{yv}/{tot}")
            tag = "Đúng" if is_yes else "Sai"
            expl_parts.append(f"{k} ({tag}): {reason}")
            if ins:
                any_insuff = True
            for p in opt_passages:
                pid = p.get("parent_id", p.get("chunk_id"))
                if pid not in seen_ids:
                    seen_ids.add(pid)
                    merged_passages.append(p)

        if not chosen and results:
            best_opt = max(results, key=lambda r: r[2])
            chosen = [best_opt[0]]

        conf = round(min(agreements) if agreements else 0.0, 3)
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
    ) -> SolveResult:
        t0 = time.perf_counter()
        pq = parse_question(raw_text=raw_text, question=question, options=options, question_type=question_type)

        # True Multimodal Visual-RAG: attach the original screenshot directly to Qwen3.5-4B solver
        # STRICTLY when OCR emitted an embedded [HÌNH...] tag (never false-trigger on pure-text questions!)
        probe_text = f"{raw_text or ''} {question or ''}"
        use_visual = bool(image_base64 and _VISUAL_CUE_RE.search(probe_text))
        image_url = normalize_image_data_url(image_base64, mime_type) if use_visual and image_base64 else None

        # For visual diagram/chart questions, don't force Python math unless explicit compute cues appear
        run_calc = pq.needs_calculation
        if use_visual and run_calc:
            explicit_compute = bool(
                re.search(r"tỷ\s*số|nhồi\s*bit|bit\s*stuff|crc|tính\s+|công\s*thức|chu\s*kỳ\s*bit", pq.question, re.IGNORECASE)
            )
            if not explicit_compute:
                run_calc = False

        # Pass 1: Precision Option-Aware Hybrid Retrieval (always retrieve shared overview base_ctx!)
        is_decomposed_multi = (not run_calc) and pq.question_type == "multi_choice" and len(pq.options) >= 2
        ctx = self.retriever.retrieve(pq, escalated=False, max_candidates=20)
        n_runs = self.cfg.self_consistency_n
        rem = max(10.0, self.cfg.max_time_budget_sec - (time.perf_counter() - t0))

        py_code: str | None = None
        py_out: str | None = None
        escalated = False

        if run_calc:
            runs, py_code, py_out = await self._run_calculation_branch(
                pq, ctx, n_runs=n_runs, remaining_sec=rem, enable_thinking=False, image_url=image_url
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
            try:
                escalated = True
                ctx_wide = self.retriever.retrieve(pq, escalated=True)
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
                        n_runs=min(3, n_runs),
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
