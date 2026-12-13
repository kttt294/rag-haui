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
_VISUAL_CUE_RE = re.compile(
    r"\[hình|hình\s+dưới|hình\s+bên|sơ\s+đồ|đồ\s+thị|biểu\s+đồ|giản\s+đồ|quan\s+sát",
    flags=re.IGNORECASE,
)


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
Nhiệm vụ: Đánh giá câu ĐÚNG/SAI (`A. Đúng`, `B. Sai`) bám sát 100% tài liệu giáo trình.
QUY TẮC DÒ BẪY & ĐỊNH DẠNG:
- Kiểm tra kỹ mọi từ khóa phạm vi/phủ định/đối tượng ("chỉ", "cả hai", "chủ yếu", "duy nhất", "không", "điểm-điểm / nhiều điểm", "NRZ / Manchester", "nối tiếp / song song"). Chỉ cần 1 chi tiết sai so với giáo trình → chọn `["B"]` (Sai).
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- Xuất NGAY 1 khối ```json ... ``` duy nhất, đặt `explanation` TRƯỚC `answers`:
```json
{
  "explanation": "Đối chiếu ngắn gọn <= 35 từ với câu gốc giáo trình (chỉ rõ điểm đúng hoặc bẫy sai)",
  "answers": ["B"],
  "insufficient_context": false
}
```
Lưu ý: `answers` BẮT BUỘC là `["A"]` (Đúng) hoặc `["B"]` (Sai)."""

_SYS_MULTI_SINGLE_OPT = """Bạn là chuyên gia Mạng truyền thông công nghiệp (giáo trình Hoàng Minh Sơn).
Nhiệm vụ: Kiểm tra ĐỘC LẬP **CHỈ 1 PHƯƠNG ÁN DUY NHẤT** bên dưới có ĐÚNG với câu hỏi và tài liệu giáo trình hay không.
QUY TẮC BẮT BUỘC:
- KHÔNG viết lại đề bài. KHÔNG viết chữ bên ngoài khối JSON.
- Nếu phương án liệt kê nhiều hệ thống/giao thức (ví dụ "A và B" hoặc "X, Y, Z"), kiểm tra từng cái trong tài liệu: TẤT CẢ đều thỏa mãn điều kiện câu hỏi thì `is_correct: true`; chỉ cần 1 cái sai hoặc không thỏa mãn thì `is_correct: false`.
- Viết `reason` (ngắn <= 25 từ, trích dẫn chính xác sách) TRƯỚC `is_correct` để tránh tự mâu thuẫn:
```json
{
  "reason": "Trích dẫn ngắn gọn <= 25 từ từ tài liệu giáo trình",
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


def _normalize_answers(raw_ans, valid_keys: list[str], qtype: str) -> list[str]:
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
        return [valid_keys[0]] if valid_keys else ["A"]
    return dedup or ([valid_keys[0]] if valid_keys else ["A"])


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
        ans = _normalize_answers(obj.get("answers"), valid_keys, pq.question_type)
        # For multi_choice, trust explicit option_verdicts if populated and consistent
        if pq.question_type == "multi_choice" and option_verdicts:
            derived = sorted([k for k, ok in option_verdicts.items() if ok])
            if derived:
                ans = derived
        return ans, option_verdicts, expl, insuff

    # Regex fallback if model forgot JSON fences
    fallback = re.findall(r"(?:đáp\s+án|chọn|answer)\s*[: là]*\s*([A-D](?:\s*,\s*[A-D])*)", gen.content, re.IGNORECASE)
    if fallback:
        ans = _normalize_answers(fallback[-1], valid_keys, pq.question_type)
    else:
        ans = _normalize_answers(gen.content[-40:], valid_keys, pq.question_type)
    return ans, option_verdicts, gen.content.strip()[:500], False


def _aggregate_votes(
    parsed_runs: list[tuple[list[str], dict[str, bool], str, bool]],
    pq: ParsedQuestion,
) -> tuple[list[str], float, str, str, bool]:
    """Aggregate n parallel Self-Consistency generations using type-aware voting."""
    if not parsed_runs:
        return ["A"], 0.0, "0/0", "", True

    n = len(parsed_runs)
    insuff_ratio = sum(1 for _, _, _, ins in parsed_runs if ins) / n
    valid_keys = list(pq.options.keys()) or ["A", "B", "C", "D"]

    if pq.question_type == "multi_choice":
        # Per-option independent majority vote -> prevents under-selection & stabilizes multi-select!
        opt_yes_counts: dict[str, int] = {k: 0 for k in valid_keys}
        for ans, verdicts, _, _ in parsed_runs:
            for k in valid_keys:
                is_yes = verdicts[k] if k in verdicts else (k in ans)
                if is_yes:
                    opt_yes_counts[k] += 1

        final_ans = [k for k in valid_keys if opt_yes_counts[k] > (n / 2.0)]
        if not final_ans:
            # Pick highest-voted option if none crossed 50%
            best_k = max(valid_keys, key=lambda k: opt_yes_counts[k])
            final_ans = [best_k]

        # Confidence = average agreement strength across all options
        agreements = [max(c, n - c) / n for c in opt_yes_counts.values()]
        conf = sum(agreements) / len(agreements)
        detail = " | ".join(f"{k}:{opt_yes_counts[k]}/{n}" for k in valid_keys)
        # Pick explanation from a run matching final_ans (or first non-empty)
        best_expl = next((e for a, _, e, _ in parsed_runs if a == final_ans and e), "") or next(
            (e for _, _, e, _ in parsed_runs if e), ""
        )
        return sorted(final_ans), round(conf, 3), detail, best_expl, insuff_ratio >= 0.5

    # Single choice or True/False -> exact tuple majority vote
    counts = Counter(tuple(a) for a, _, _, _ in parsed_runs)
    winner_tuple, win_votes = counts.most_common(1)[0]
    conf = win_votes / n
    detail = ", ".join(f"{'+'.join(k)}:{v}/{n}" for k, v in counts.most_common())
    best_expl = next((e for a, _, e, _ in parsed_runs if tuple(a) == winner_tuple and e), "") or next(
        (e for _, _, e, _ in parsed_runs if e), ""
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
                max_tokens=1536 if enable_thinking else 256,
                timeout_sec=min(40.0, max(15.0, remaining_sec * 0.55)),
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
            max_tokens=1536 if enable_thinking else 384,
            timeout_sec=min(40.0, max(15.0, remaining_sec * 0.55)),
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

        Each option A/B/C/D receives its OWN dedicated retrieval focused on that option's entities/text,
        eliminating context crowding (e.g. Option A crowding out Option C) and under-selection bias!
        """
        per_opt_n = min(3, max(1, n_runs))
        valid_keys = list(pq.options.keys())

        async def verify_one_option(opt_key: str) -> tuple[str, bool, int, int, str, bool, list[dict]]:
            opt_txt = pq.options[opt_key]
            # Dedicated single-option sub-query retrieval (lead with opt_txt so this option's chunks/specs rank #1!)
            sub_pq = parse_question(
                question=f"{opt_txt} — {pq.question}",
                options={"A": "Đúng", "B": "Sai"},
                question_type="true_false",
            )
            try:
                opt_ctx = self.retriever.retrieve(
                    sub_pq, escalated=escalated, max_candidates=24 if escalated else 10
                )
                if not opt_ctx.formatted_context:
                    opt_ctx = base_ctx
            except Exception:
                opt_ctx = base_ctx

            user_p = (
                f"=== TÀI LIỆU GIÁO TRÌNH TRUY XUẤT CHO PHƯƠNG ÁN {opt_key} ===\n{opt_ctx.formatted_context}\n\n"
                f"=== CÂU HỎI CHỌN NHIỀU ĐÁP ÁN ===\n{pq.question}\n\n"
                f"=== PHƯƠNG ÁN DUY NHẤT CẦN KIỂM TRA ===\n{opt_key}. {opt_txt}"
            )
            gens = await self.llm.generate_batch(
                system_prompt=_SYS_MULTI_SINGLE_OPT,
                user_prompt=user_p,
                n=per_opt_n,
                temperature=0.3 if per_opt_n > 1 else 0.1,
                max_tokens=1536 if enable_thinking else 256,
                timeout_sec=min(45.0, max(15.0, remaining_sec)),
                enable_thinking=enable_thinking,
                image_url=image_url,
            )
            yes_votes = 0
            insuff_votes = 0
            best_reason = ""
            for g in gens:
                obj = _extract_json_obj(g.content) or _extract_json_obj(g.raw_content)
                if isinstance(obj, dict):
                    if obj.get("is_correct") is True:
                        yes_votes += 1
                    elif "answers" in obj and opt_key in _normalize_answers(obj.get("answers"), valid_keys, "multi_choice"):
                        yes_votes += 1
                    if obj.get("insufficient_context"):
                        insuff_votes += 1
                    if not best_reason and obj.get("reason"):
                        best_reason = str(obj["reason"]).strip()
                else:
                    if re.search(r'"is_correct"\s*:\s*true|\bđúng\b', g.content, re.IGNORECASE) and not re.search(
                        r'"is_correct"\s*:\s*false|\bsai\b', g.content, re.IGNORECASE
                    ):
                        yes_votes += 1
                    if not best_reason:
                        best_reason = g.content.strip()[:160]
            is_yes = yes_votes > (len(gens) / 2.0)
            return opt_key, is_yes, yes_votes, len(gens), best_reason, (insuff_votes >= len(gens) / 2.0), opt_ctx.passages[:2]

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

        conf = round(sum(agreements) / max(1, len(agreements)), 3)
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
        # ONLY when the question actually references a diagram, chart, figure, or timing graph!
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

        # Pass 1: Precision Option-Aware Hybrid Retrieval
        # Skip redundant initial retrieve for decomposed multi_choice (saves 20 GPU reranker calls!)
        is_decomposed_multi = (not run_calc) and pq.question_type == "multi_choice" and len(pq.options) >= 2
        ctx = RetrievedContext() if is_decomposed_multi else self.retriever.retrieve(pq, escalated=False)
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
            # Decomposed parallel per-option True/False verification (eliminates crowding & under-selection!)
            answers, conf, consensus_str, expl, insuff, ctx = await self._solve_multi_choice_decomposed(
                pq,
                ctx,
                n_runs=n_runs,
                remaining_sec=rem,
                escalated=False,
                enable_thinking=use_visual,
                image_url=image_url,
            )
        else:
            sys_prompt = _SYS_TRUE_FALSE if pq.question_type == "true_false" else _SYS_SINGLE
            pass1_n = min(3, n_runs) if use_visual else n_runs
            gens = await self.llm.generate_batch(
                system_prompt=sys_prompt,
                user_prompt=self._format_user_prompt(pq, ctx, has_image=use_visual),
                n=pass1_n,
                temperature=(0.3 if use_visual else self.cfg.llm_temperature) if pass1_n > 1 else 0.1,
                max_tokens=1536 if use_visual else 320,
                timeout_sec=min(50.0 if use_visual else 35.0, rem),
                enable_thinking=use_visual,
                image_url=image_url,
            )
            runs = [_parse_single_generation(g, pq) for g in gens]
            answers, conf, consensus_str, expl, insuff = _aggregate_votes(runs, pq)

        # Pass 2: Adaptive Escalation (expanded Top-18 context + Deep Thinking Mode) ONLY when Pass 1 disagrees
        elapsed = time.perf_counter() - t0
        rem2 = self.cfg.max_time_budget_sec - elapsed
        if self.cfg.enable_escalation and (conf < self.cfg.consensus_threshold or insuff) and rem2 >= 18.0:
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
                elif pq.question_type == "multi_choice" and len(pq.options) >= 2:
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
                        temperature=0.4,
                        max_tokens=1536,
                        timeout_sec=min(45.0, rem2 - 2.0),
                        enable_thinking=True,
                        image_url=image_url,
                    )
                    runs2 = [_parse_single_generation(g, pq) for g in gens2]
                    ans2, conf2, cons2, expl2, _ = _aggregate_votes(runs2, pq)
                # Adopt escalated result if it achieved higher confidence or pass 1 lacked context
                if conf2 >= conf or insuff:
                    answers, conf, consensus_str, expl = ans2, conf2, f"Escalated({cons2})", expl2
                    ctx = ctx_wide
            except Exception:
                # Never fail with HTTP 500 when Pass 1 already produced a valid answer!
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
