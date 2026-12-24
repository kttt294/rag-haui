"""Unit & integration tests verifying DocSolver parser, sandbox, BM25, ingestion, plugins, solver, and API."""

from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from docsolver.bm25 import TechnicalBM25, tokenize_technical
from docsolver.config import Settings
from docsolver.llm_client import LLMGeneration
from docsolver.parser import parse_question
from docsolver.retriever import HybridRetriever, RetrievedContext
from docsolver.sandbox import run_python_math
from docsolver.solver import AdaptiveRAGSolver


def test_parse_structured_question_types():
    # Single choice + calculation detection
    q_calc = parse_question(
        "Câu 4. (Chọn 1 đáp án) Một tuyến cáp có ε = 2,3, l = 600 m, tốc độ 500 kbit/s. Tính tỷ số TS/TB?\n"
        "A. 1,52\nB. 2,00\nC. 3,00\nD. 0,75"
    )
    assert q_calc.question_type == "single_choice"
    assert q_calc.question_type_explicit is True
    assert q_calc.needs_calculation is True
    assert set(q_calc.options.keys()) == {"A", "B", "C", "D"}

    # Structural count question ("bao nhiêu lớp") must NOT false-positive as calculation
    q_osi = parse_question(
        "Câu 5. (Chọn 1 đáp án) Mô hình OSI có bao nhiêu lớp?\nA. 5\nB. 7\nC. 4\nD. 6"
    )
    assert q_osi.needs_calculation is False

    # Same-line A. Đúng   B. Sai parsed cleanly
    q_tf = parse_question(
        "Câu 10. (Đúng/sai) RS-485 dùng truyền dẫn đối xứng?\nA. Đúng   B. Sai"
    )
    assert q_tf.question_type == "true_false"
    assert q_tf.options == {"A": "Đúng", "B": "Sai"}


def test_python_math_sandbox_question_4():
    code = """
import math
c = 3e8
eps = 2.3
l = 600.0
v = 500e3
v_s = c / math.sqrt(eps)
T_S = l / v_s
T_B = 1.0 / v
ratio = T_S / T_B
print(f"T_S={T_S*1e6:.2f} us, T_B={T_B*1e6:.2f} us, ratio={ratio:.2f}")
"""
    res = run_python_math(code)
    assert res.ok is True
    assert "T_B=2.00 us" in res.stdout
    assert 1.45 < float(res.variables["ratio"]) < 1.55


def test_python_math_sandbox_blocks_unsafe_code():
    res = run_python_math("import os\nprint(os.listdir('.'))")
    assert res.ok is False
    assert "Disallowed import" in (res.error or "")


def test_python_math_sandbox_bit_stuff_and_crc():
    res = run_python_math("s, c = bit_stuff('1111101111110', 5)\nr, d = crc_remainder('110101', '1011')\nprint(s, c, r, d)")
    assert res.ok is True
    assert res.stdout.strip() == "111110011111010 2 111 110101111"


def test_python_math_sandbox_kills_infinite_loop_fast():
    import time
    t0 = time.perf_counter()
    res = run_python_math("while True:\n    pass", timeout_sec=0.8)
    elapsed = time.perf_counter() - t0
    assert res.ok is False
    assert "Timeout" in (res.error or "")
    assert elapsed < 2.5, f"Infinite loop took {elapsed:.2f}s instead of hard-killing!"


def test_technical_bm25_preserves_codes():
    toks = tokenize_technical("Chuẩn PROFIBUS-DP dùng RS-485-IS và 10BASE-T theo IEC 61158-2")
    assert "profibus-dp" in toks
    assert "rs-485-is" in toks
    assert "10base-t" in toks
    assert "61158-2" in toks

    bm25 = TechnicalBM25().fit(
        [
            ("c1", "Chương 4 > AS-i", "tốc độ truyền AS-i", "Tốc độ truyền AS-i là 167 kbit/s, thời gian bit 6 us."),
            ("c2", "Chương 4 > Ethernet", "10BASE-T cấu trúc sao", "10BASE-T sử dụng cấu trúc hình sao và cáp xoắn cặp."),
        ]
    )
    hits = bm25.search("Chuẩn mạng 10BASE-T cấu trúc hình sao")
    assert hits[0][0] == "c2"


def test_parser_vietnamese_label_variants():
    cases = [
        ("Câu hỏi 2: (Chọn nhiều đáp án đúng) Giao thức nào thuộc lớp ứng dụng?\nA: FTP\nB: SMTP\nC: ARP\nD: DNS", "multi_choice"),
        ("Bài 3. (Chọn các đáp án đúng) Bus trường nào phổ biến?\nA. PROFIBUS\nB. CAN\nC. ATM", "multi_choice"),
        ("Câu 4. (Chọn 1 đáp án đúng) OSI có mấy lớp?\nA. 7\nB. 5", "single_choice"),
        ("Câu 5. (Câu hỏi Đúng/sai) RS-485 truyền tín hiệu chênh lệch điện áp.\nA. Đúng   B. Sai", "true_false"),
    ]
    for raw, expected in cases:
        pq = parse_question(raw_text=raw)
        assert pq.question_type == expected, f"Failed on {raw!r}: got {pq.question_type}"
        assert pq.question_type_explicit is True
        assert len(pq.options) >= 2


def test_multi_choice_per_option_voting():
    import asyncio

    cfg = Settings(self_consistency_n=3, enable_escalation=False)
    retriever = HybridRetriever(cfg)
    retriever.loaded = True
    retrieve_calls = []

    def _fake_retrieve(pq, escalated=False, **kwargs):
        retrieve_calls.append((pq.question, kwargs.get("max_candidates")))
        return RetrievedContext(
            passages=[{"breadcrumb": "Chương 1", "book_pages": [12], "pdf_pages": [27], "score": 0.99, "text": "Bus trường: PROFIBUS, INTERBUS, CAN, Foundation Fieldbus, DeviceNet, AS-i, Modbus, ControlNet, WorldFIP."}],
            formatted_context="Bus trường: PROFIBUS, INTERBUS, CAN, Foundation Fieldbus, DeviceNet, AS-i, Modbus, ControlNet, WorldFIP.",
        )

    retriever.retrieve = _fake_retrieve

    mock_llm = AsyncMock()
    # Decomposed multi_choice verifies A, B, C, D independently
    def _fake_batch(system_prompt, user_prompt, **kwargs):
        is_d = "=== PHƯƠNG ÁN DUY NHẤT CẦN KIỂM TRA ===\nD. ATM" in user_prompt
        verdict = "false" if is_d else "true"
        return [
            LLMGeneration(
                content=f'```json\n{{"reason":"Theo sach","is_correct":{verdict},"insufficient_context":false}}\n```',
                thinking="",
                raw_content="",
            )
            for _ in range(3)
        ]

    mock_llm.generate_batch.side_effect = _fake_batch

    solver = AdaptiveRAGSolver(cfg, retriever, mock_llm)
    raw_q2 = (
        "Câu 2. (Chọn nhiều đáp án) Những hệ thống nào sau đây thuộc nhóm bus trường?\n"
        "A. PROFIBUS, INTERBUS, CAN\n"
        "B. Foundation Fieldbus, DeviceNet, AS-i\n"
        "C. Modbus, ControlNet, WorldFIP\n"
        "D. ATM, FDDI, IPX/SPX"
    )
    res = asyncio.run(solver.solve(raw_text=raw_q2))
    assert res.answers == ["A", "B", "C"]
    assert res.question_type == "multi_choice"
    assert res.confidence == 1.0
    # Verify overview base_ctx (1 call, max_candidates=20) + 4 per-option calls (max_candidates=12)
    assert len(retrieve_calls) == 5
    assert retrieve_calls[0][1] == 20
    assert all(mc == 12 for _, mc in retrieve_calls[1:])


def test_truncated_votes_ignored_and_tf_verdict_consistency():
    from docsolver.solver import _aggregate_votes, _parse_single_generation

    pq = parse_question("Câu 1. (Chọn 1 đáp án) Test?\nA. X\nB. Y\nC. Z\nD. W")
    # Two truncated runs (no JSON closing) + one valid run voting C -> MUST pick C, NOT fallback A!
    runs = [
        _parse_single_generation(LLMGeneration(content='```json\n{"explanation": "Truncated...', thinking="", raw_content=""), pq),
        _parse_single_generation(LLMGeneration(content='```json\n{"explanation": "Cut off...', thinking="", raw_content=""), pq),
        _parse_single_generation(LLMGeneration(content='```json\n{"explanation": "OK", "answers": ["C"]}\n```', thinking="", raw_content=""), pq),
    ]
    ans, conf, _, _, _ = _aggregate_votes(runs, pq)
    assert ans == ["C"]
    # Honest Confidence Gate: 1 valid out of 3 requested runs = 0.333 (NEVER fake 1.00!)
    assert conf == round(1 / 3, 3)

    # True/False verdict field maps dynamically to actual option text (standard & swapped!)
    pq_tf = parse_question("Câu 2. (Đúng/sai) Test?\nA. Đúng   B. Sai")
    ans_tf, _, _, _ = _parse_single_generation(
        LLMGeneration(content='```json\n{"explanation":"Khớp sách","verdict":"Đúng","answers":["B"]}\n```', thinking="", raw_content=""),
        pq_tf,
    )
    assert ans_tf == ["A"]

    pq_tf_swap = parse_question("Câu 2b. (Đúng/sai) Test?\nA. Sai B. Đúng")
    assert pq_tf_swap.options == {"A": "Sai", "B": "Đúng"}
    ans_tf_swap, _, _, _ = _parse_single_generation(
        LLMGeneration(content='```json\n{"explanation":"Khớp sách","verdict":"Đúng","answers":["A"]}\n```', thinking="", raw_content=""),
        pq_tf_swap,
    )
    assert ans_tf_swap == ["B"]


def test_retriever_preserves_multiple_chunks_for_long_parent_section():
    cfg = Settings(rerank_top_k=6, max_context_chars=16000)
    retriever = HybridRetriever(cfg)
    retriever.loaded = True
    retriever.reranker = None
    retriever.embedder = None
    retriever.spec_tables = []
    retriever.formula_bank = []

    short_parent_text = "Mục 4.1.2 ngắn gọn về PROFIBUS-PA dùng truyền tải MBP-IS tốc độ 31,25 kbit/s."
    long_parent_text = "Mục 4.3.5 DeviceNet rất dài. " + ("Nội dung mở rộng DeviceNet CAN. " * 200)
    assert len(short_parent_text) <= 4200
    assert len(long_parent_text) > 4200

    retriever.sections = {
        "sec_short": {"section_id": "sec_short", "breadcrumb": "4.1.2 PROFIBUS-PA", "book_pages": [120], "text": short_parent_text},
        "sec_long": {"section_id": "sec_long", "breadcrumb": "4.3.5 DeviceNet", "book_pages": [180, 181], "text": long_parent_text},
    }
    retriever.chunks = {
        "c_short_1": {"chunk_id": "c_short_1", "parent_id": "sec_short", "breadcrumb": "4.1.2 PROFIBUS-PA", "book_pages": [120], "pdf_pages": [135], "text": "PROFIBUS-PA tốc độ 31,25 kbit/s theo chuẩn MBP-IS."},
        "c_short_2": {"chunk_id": "c_short_2", "parent_id": "sec_short", "breadcrumb": "4.1.2 PROFIBUS-PA", "book_pages": [120], "pdf_pages": [135], "text": "PROFIBUS-PA cấp nguồn trực tiếp qua dây bus MBP-IS."},
        "c_long_1": {"chunk_id": "c_long_1", "parent_id": "sec_long", "breadcrumb": "4.3.5 DeviceNet", "book_pages": [180], "pdf_pages": [195], "text": "DeviceNet dùng giao thức CAN với tốc độ 125, 250, 500 kbit/s."},
        "c_long_2": {"chunk_id": "c_long_2", "parent_id": "sec_long", "breadcrumb": "4.3.5 DeviceNet", "book_pages": [181], "pdf_pages": [196], "text": "DeviceNet hỗ trợ tối đa 64 nút mạng và chiều dài 500m ở 125 kbit/s."},
    }
    retriever.bm25 = TechnicalBM25().fit(
        [
            (cid, chk["breadcrumb"], "", chk["text"])
            for cid, chk in retriever.chunks.items()
        ]
    )

    # 1. Compact section (<= 4200 chars): 2 matching child chunks deduplicate to 1 full parent passage
    pq_short = parse_question("Câu 1. (Chọn 1 đáp án) PROFIBUS-PA MBP-IS có tốc độ bao nhiêu?\nA. 31,25 kbit/s\nB. 12 Mbit/s")
    ctx_short = retriever.retrieve(pq_short)
    short_passages = [p for p in ctx_short.passages if p["parent_id"] == "sec_short"]
    assert len(short_passages) == 1
    assert short_passages[0]["is_full_parent"] is True
    assert short_passages[0]["text"] == short_parent_text

    # 2. Long section (> 4200 chars): BOTH matching sibling child chunks MUST be retained!
    pq_long = parse_question("Câu 2. (Chọn 1 đáp án) DeviceNet có tốc độ và số nút tối đa bao nhiêu?\nA. 64 nút, 125/250/500 kbit/s\nB. 127 nút")
    ctx_long = retriever.retrieve(pq_long)
    long_passages = [p for p in ctx_long.passages if p["parent_id"] == "sec_long"]
    assert len(long_passages) == 2
    assert {p["chunk_id"] for p in long_passages} == {"c_long_1", "c_long_2"}
    assert all(p["is_full_parent"] is False for p in long_passages)


def test_markdown_table_annotator_and_extended_calc_detection():
    from docsolver.retriever import _annotate_markdown_tables

    tbl = (
        "| STT | Dịch vụ | PLC yêu cầu | PLC đáp ứng | Khối chức năng |\n"
        "|---|---|---|---|---|\n"
        "| 5 | Báo động | X | 0 | X |\n"
    )
    ann = _annotate_markdown_tables(tbl)
    assert "PLC yêu cầu=X" in ann
    assert "PLC đáp ứng=0" in ann
    assert "Khối chức năng=X" in ann

    # Subscripted vars (n1 = 1,5), octal {253}, 2D parity (4 hàng × 8 cột), and OCR typo (tài đơn vị)
    for q in [
        "Đa thức phát G dạng bát phân là {253}. Dạng nhị phân là gì?",
        "Kiểm lỗi bit chẵn lẻ 2 chiều cho ma trận 4 hàng × 8 cột bit có bao nhiêu bit?",
        "RS-485 hỗ trợ 32 tài đơn vị, mỗi thiết bị 1/8 UL thì được bao nhiêu trạm?",
        "Sợi cáp quang có chiết suất n1 = 1,5 và n2 = 1,48. Tính sin(φ) = √(n1² - n2²)?",
    ]:
        pq = parse_question(question=q, options={"A": "1", "B": "2"})
        assert pq.needs_calculation is True, f"Missed calc detection on: {q}"


def test_symbolic_precheck_and_matched_option_body_guard():
    import re
    from docsolver.solver import _auto_symbolic_precheck, _parse_single_generation

    # 1. CRC deterministic precheck (binary & polynomial)
    pq_crc = parse_question(
        "Câu 1. (Chọn 1 đáp án) Tính mã kiểm lỗi CRC với dãy bit nguồn I = 100101 và đa thức phát G = x^3 + x + 1 (nhị phân 1011). Phần dư R và D là gì?\n"
        "A. R = 010 và D = 100101010\nB. R = 111 và D = 100101111\nC. R = 110 và D = 100101110\nD. R = 011 và D = 100101011"
    )
    reps, _, _, skip = _auto_symbolic_precheck(pq_crc)
    assert skip is True
    assert any("R = 110" in r and "100101110" in r for r in reps)

    # 2. Bit-stuffing mathematical invariant recovers valid option even with 1-bit OCR typo in input!
    pq_bs = parse_question(
        "Câu 2. (Chọn 1 đáp án) Thực hiện nhồi bit (Bit Stuffing, cứ sau đúng 5 bit '1' liên tiếp thì chèn 1 bit '0') cho chuỗi gốc '10111101011111'.\n"
        "A. Nhồi 3 bit '0', chuỗi sau nhồi là 1011111001111100\n"
        "B. Nhồi 2 bit '0', chuỗi sau nhồi là 101111100111110\n"
        "C. Nhồi 1 bit '0', chuỗi sau nhồi là 1011111011111\n"
        "D. Nhồi 2 bit '1', chuỗi sau nhồi là 101111110111110"
    )
    reps_bs, _, _, skip_bs = _auto_symbolic_precheck(pq_bs)
    assert skip_bs is True
    assert reps_bs and "DUY NHẤT Phương án B" in reps_bs[0]

    # 3. UART parity precheck + deterministic OCR diacritic sanitizer ("1 parity là P" -> "1 parity lẻ P")
    pq_uart = parse_question(
        "Câu 3. (Chọn 1 đáp án) Giao diện UART truyền khung 11 bit (1 Start, 8 dữ liệu, 1 parity là P, 1 Stop). "
        "Giá trị bit parity là P cho byte dữ liệu 11001010 là gì?\n"
        "A. 91,67 ms và P = 1\nB. 91,67 ms và P = 0"
    )
    assert "1 parity lẻ P" in pq_uart.question
    assert "bit parity lẻ P cho byte" in pq_uart.question
    # Ensure valid Vietnamese grammar is NEVER altered!
    pq_grammar = parse_question("Câu 3b. (Chọn 1 đáp án) Giá trị bit parity là gì khi có 1 bit parity là 0?\nA. 0\nB. 1")
    assert "bit parity là gì" in pq_grammar.question and "parity là 0" in pq_grammar.question
    reps_u, _, _, _ = _auto_symbolic_precheck(pq_uart)
    assert reps_u and "Parity LẺ (Odd): P = 1" in reps_u[0]

    # 3b. Deterministic Octal -> Binary & Polynomial conversion (0B)
    pq_oct = parse_question(
        "Câu 3c. (Chọn 1 đáp án) Đa thức phát G dạng bát phân (octal) là {253}. Dạng nhị phân và đa thức là gì?\n"
        "A. {10101101}\nC. {10101011} tương ứng x^7 + x^5 + x^3 + x + 1"
    )
    reps_oct, _, _, skip_oct = _auto_symbolic_precheck(pq_oct)
    assert skip_oct is True
    assert reps_oct and "{10101011}" in reps_oct[0] and "x^7 + x^5 + x^3 + x + 1" in reps_oct[0]

    # 4. Narrowed has_long_bits regex skips normal 8-bit UART byte, catches dense bit-stuffing runs
    pat = re.compile(r"\b[01]*(?:1{4,}|0{4,})[01]*\b")
    assert pat.search("byte 10101010 và 11001010") is None
    assert pat.search("chuỗi gốc 1011111011111") is not None

    # 5. matched_option_text body text overrides accidental letter slip ("B. 128 bit..." -> ["A"])
    pq_can = parse_question(
        "Câu 4. (Chọn 1 đáp án) CAN 2.0B d = 8 byte?\n"
        "A. 128 bit và thời gian truyền = 512 μs\n"
        "B. 131 bit và thời gian truyền = 524 μs\n"
        "C. 144 bit và thời gian truyền = 576 μs\n"
        "D. 120 bit và thời gian truyền = 480 μs"
    )
    ans_fix, _, _, _ = _parse_single_generation(
        LLMGeneration(
            content='```json\n{"explanation":"128 bit, 512 μs","matched_option_text":"B. 128 bit và thời gian truyền = 512 μs","answers":["B"]}\n```',
            thinking="",
            raw_content="",
        ),
        pq_can,
    )
    assert ans_fix == ["A"]


def test_two_column_parser_ber_ocr_dict_and_honest_confidence_gate():
    import asyncio
    from unittest.mock import MagicMock
    from docsolver.retriever import RetrievedContext

    # 1. Exact BTC rule-slide 2-column a) b) layout + 1-space A. Đúng B. Sai
    pq_2col = parse_question("Chuẩn mạng nào dùng hình sao?\na) 10BASE-T b) 10BASE2\nc) 10BASE5 d) Token Ring")
    assert pq_2col.options == {"A": "10BASE-T", "B": "10BASE2", "C": "10BASE5", "D": "Token Ring"}

    pq_1sp = parse_question("Câu 9. (Đúng/sai) RS-485 dùng vi sai?\nA. Đúng B. Sai")
    assert pq_1sp.options == {"A": "Đúng", "B": "Sai"}
    assert pq_1sp.question_type == "true_false"

    # 2. BER calculation detection + OCR typo dictionary
    pq_ber = parse_question(
        "Câu 1. (Chọn 1 đáp án) Tỷ lệ lỗi bit BER trên cấp quang miền nhiễm nhiều điện tử của trạm tổ dùng cáp dệt khi truyền 10^6 bit có 5 bit lỗi?\n"
        "A. 5e-6\nB. 5e-5"
    )
    assert pq_ber.needs_calculation is True
    assert "cáp quang" in pq_ber.question and "trạm tớ" in pq_ber.question and "cáp dẹt" in pq_ber.question
    assert "miễn nhiễm" in pq_ber.question and "nhiễu điện từ" in pq_ber.question

    # 3. Unit equivalence + Explicit ID lookup (Bảng 5.1)
    r = HybridRetriever(Settings())
    r.chunks = {
        "c1": {"chunk_id": "c1", "parent_id": "p1", "breadcrumb": "5.2 Dịch vụ", "text": "Bảng 5.1: STT 5 Báo động X 0 X"},
        "c2": {"chunk_id": "c2", "parent_id": "p2", "breadcrumb": "4.1 PROFIBUS", "text": "1500 kbit/s dài 200m"},
    }
    assert "1500 kbit/s" in r._expand_unit_equivalents("PROFIBUS tốc độ 1,5 Mbit/s")
    assert "c1" in r._find_explicit_id_chunks("Theo Bảng 5.1, dịch vụ Báo động có tính chất gì?")

    # 4. Honest Confidence Gate on multi_choice: all rejected / unparseable / split tie-break / single-pick NEVER report 1.00!
    pq_mc = parse_question(
        "Câu 2. (Chọn nhiều đáp án) Chọn các ý đúng?\nA. Ý 1\nB. Ý 2\nC. Ý 3\nD. Ý 4"
    )
    fake_ctx = RetrievedContext(passages=[], matched_specs=[], matched_formulas=[], formatted_context="ctx")
    fake_ret = MagicMock()
    fake_ret.retrieve.return_value = fake_ctx
    fake_ret.bm25 = None

    # 4a. All 4 rejected -> fallback must have conf <= 0.35 (NEVER 1.0!)
    fake_llm_all_no = MagicMock()
    fake_llm_all_no.generate_batch = AsyncMock(
        return_value=[LLMGeneration(content='```json\n{"reason":"Sai","is_correct":false}\n```', thinking="", raw_content="")] * 3
    )
    solver_no = AdaptiveRAGSolver(Settings(self_consistency_n=3, enable_escalation=False), fake_ret, fake_llm_all_no)
    res_no = asyncio.run(solver_no.solve(question=pq_mc.question, options=pq_mc.options, question_type="multi_choice"))
    assert res_no.confidence <= 0.35

    # 4b. Unparseable JSON for all runs -> conf == 0.0 (NEVER 1.0!)
    fake_llm_bad = MagicMock()
    fake_llm_bad.generate_batch = AsyncMock(
        return_value=[LLMGeneration(content="truncated garbage...", thinking="", raw_content="")] * 3
    )
    solver_bad = AdaptiveRAGSolver(Settings(self_consistency_n=3, enable_escalation=False), fake_ret, fake_llm_bad)
    res_bad = asyncio.run(solver_bad.solve(question=pq_mc.question, options=pq_mc.options, question_type="multi_choice"))
    assert res_bad.confidence == 0.0

    # 4c. Split 1/3 resolved by 1 deep-thinking tie-breaker -> conf <= 0.75 (NEVER fake 1.00!)
    async def mock_split_batch(system_prompt, user_prompt, n=1, enable_thinking=False, **kwargs):
        if enable_thinking:
            return [LLMGeneration(content='```json\n{"reason":"Đúng","is_correct":true}\n```', thinking="", raw_content="")]
        return [
            LLMGeneration(content='```json\n{"reason":"Đúng","is_correct":true}\n```', thinking="", raw_content=""),
            LLMGeneration(content='```json\n{"reason":"Sai","is_correct":false}\n```', thinking="", raw_content=""),
            LLMGeneration(content='```json\n{"reason":"Sai","is_correct":false}\n```', thinking="", raw_content=""),
        ]

    fake_llm_split = MagicMock()
    fake_llm_split.generate_batch = AsyncMock(side_effect=mock_split_batch)
    solver_split = AdaptiveRAGSolver(Settings(self_consistency_n=3, enable_escalation=True), fake_ret, fake_llm_split)
    _, conf_sp, _, _, _, _ = asyncio.run(
        solver_split._solve_multi_choice_decomposed(pq_mc, fake_ctx, n_runs=3, remaining_sec=40.0)
    )
    assert conf_sp <= 0.75


def test_fastapi_server_routes(monkeypatch):
    monkeypatch.setenv("SKIP_NEURAL_LOAD", "true")
    from docsolver import server

    with TestClient(server.app) as client:
        r_health = client.get("/health")
        assert r_health.status_code == 200
        assert r_health.json()["port"] == 8000
        assert "system_ready" in r_health.json()

        r_ui = client.get("/")
        assert r_ui.status_code == 200
        assert "DocSolver" in r_ui.text
        assert "Ctrl+V" in r_ui.text
        assert "AbortController" in r_ui.text
        assert "Python Math Sandbox" in r_ui.text

        # Test /api/ocr endpoint with mocked native VLM OCR
        server.state.llm.ocr_question_image = AsyncMock(return_value=("Câu 3. (Chọn 1 đáp án) TB = 1 / v", 1.25))
        r_ocr = client.post("/api/ocr", json={"image_base64": "data:image/png;base64,iVBORw0KGgo=", "auto_solve": False})
        assert r_ocr.status_code == 200
        assert r_ocr.json()["raw_text"] == "Câu 3. (Chọn 1 đáp án) TB = 1 / v"
        assert r_ocr.json()["ocr_latency_sec"] == 1.25


def test_v10_holistic_multichoice_arbitration_and_extended_fast_paths():
    import asyncio
    from unittest.mock import MagicMock
    from docsolver.retriever import RetrievedContext
    from docsolver.solver import _auto_symbolic_precheck

    # 1. Hybrid Independent + Holistic Cross-Verification (v10):
    # Independent rejects D (under-selection), Holistic picks ["B", "C", "D"] ->
    # Arbitration MUST trigger Deep Thinking ONLY on option D, flip D to True, and cap conf <= 0.80!
    pq_mc = parse_question(
        "Câu 8. (Chọn nhiều đáp án) Các lớp có trong kiến trúc rút gọn EPA?\n"
        "A. Network\nB. Physical\nC. Data Link\nD. Application"
    )
    fake_ctx = RetrievedContext(passages=[], matched_specs=[], matched_formulas=[], formatted_context="EPA gồm 1, 2, 7.")
    fake_ret = MagicMock()
    fake_ret.retrieve.return_value = fake_ctx
    fake_ret.bm25 = None

    arbitrated_prompts: list[str] = []

    async def mock_v10_hybrid(system_prompt, user_prompt, n=1, enable_thinking=False, **kwargs):
        # Holistic call uses _SYS_MULTI (has "option_verdicts" / "answers")
        if "=== CÂU HỎI CẦN GIẢI ===" in user_prompt:
            return [
                LLMGeneration(
                    content='```json\n{"answers":["B","C","D"],"explanation":"Lớp 1, 2, 7"}\n```',
                    thinking="",
                    raw_content="",
                )
            ]
        # Arbitration Deep Thinking call
        if enable_thinking:
            arbitrated_prompts.append(user_prompt)
            assert "=== LƯU Ý KIỂM TRA CHÉO" in user_prompt
            assert "D. Application" in user_prompt
            return [
                LLMGeneration(
                    content='```json\n{"reason":"Lớp 7 là Application","is_correct":true}\n```',
                    thinking="check D",
                    raw_content="",
                )
            ]
        # Independent calls: B & C True, A & D False (simulating under-selection on D)
        if "B. Physical" in user_prompt or "C. Data Link" in user_prompt:
            return [LLMGeneration(content='```json\n{"reason":"Đúng","is_correct":true}\n```', thinking="", raw_content="")] * n
        return [LLMGeneration(content='```json\n{"reason":"Sai","is_correct":false}\n```', thinking="", raw_content="")] * n

    fake_llm = MagicMock()
    fake_llm.generate_batch = AsyncMock(side_effect=mock_v10_hybrid)
    solver = AdaptiveRAGSolver(Settings(self_consistency_n=3, enable_escalation=True), fake_ret, fake_llm)
    ans, conf, vote_lbl, _, _, _ = asyncio.run(
        solver._solve_multi_choice_decomposed(pq_mc, fake_ctx, n_runs=3, remaining_sec=45.0)
    )
    assert ans == ["B", "C", "D"]
    assert len(arbitrated_prompts) == 1  # ONLY option D disagreed -> ONLY 1 arbitration call!
    assert conf <= 0.80
    assert "H:Đ->T:Đ" in vote_lbl

    # 2. All 5 new/extended 0B Deterministic Fast Paths in _auto_symbolic_precheck
    # 2a. Cable TS/TB (BTC Sample Q4 family)
    pq_cable = parse_question(
        "Câu 4. (Chọn 1 đáp án) Cáp Polyethylen (ε = 2,3) chiều dài l = 600 m, tốc độ truyền bit v = 500 kbit/s (mỗi nhịp truyền 1 bit). Tính TS/TB?\n"
        "A. 1,52\nB. 0,66"
    )
    reps, _, _, skip = _auto_symbolic_precheck(pq_cable)
    assert skip is True and reps and "3.033 μs" in reps[0] and "2.000 μs" in reps[0] and "1.517" in reps[0]

    # 2b. UART transmission time + parity (skip_codegen=True)
    pq_uart = parse_question(
        "Câu 5. (Chọn 1 đáp án) Truyền 160 ký tự qua UART khung 11 bit, parity lẻ, tốc độ 38400 bit/s. Tính thời gian truyền và bit parity cho byte 00110110?\n"
        "A. 45,83 ms và P = 1\nB. 45,83 ms và P = 0"
    )
    reps_u, _, _, skip_u = _auto_symbolic_precheck(pq_uart)
    assert skip_u is True and reps_u and "45.83 ms" in reps_u[0] and "BẮT BUỘC P = 1" in reps_u[0]

    # 2c. CAN 2.0B frame length + transmission time (no IFS)
    pq_can = parse_question(
        "Câu 6. (Chọn 1 đáp án) Khung CAN 2.0B (64 + 8d) mang d = 8 byte dữ liệu, tốc độ 250 kbit/s, KHÔNG tính 3 bit lặng. Tổng số bit và thời gian truyền?\n"
        "A. 128 bit, 512 μs\nB. 131 bit, 524 μs"
    )
    reps_c, _, _, skip_c = _auto_symbolic_precheck(pq_can)
    assert skip_c is True and reps_c and "128 bit" in reps_c[0] and "512.00 μs" in reps_c[0]

    # 2d. Modbus RTU vs ASCII bit comparison
    pq_mb = parse_question(
        "Câu 7. (Chọn 1 đáp án) So sánh Modbus RTU (11 bit) và Modbus ASCII (10 bit) cho khung dữ liệu dài 10 byte?\n"
        "A. RTU 154 bit, ASCII 290 bit, chênh 136 bit\nB. RTU 110 bit, ASCII 210 bit"
    )
    reps_m, _, _, skip_m = _auto_symbolic_precheck(pq_mb)
    assert skip_m is True and reps_m and "154 bit" in reps_m[0] and "290 bit" in reps_m[0] and "136 bit" in reps_m[0]

    # 2e. BER calculation (10^6 and 1e6)
    pq_ber = parse_question(
        "Câu 8. (Chọn 1 đáp án) Truyền 10^6 bit phát hiện 5 bit lỗi. Tính BER?\nA. 5e-6\nB. 5e-5"
    )
    reps_b, _, _, _ = _auto_symbolic_precheck(pq_ber)
    assert reps_b and "5.000e-06" in reps_b[0]


def test_btc_live_copy_button_formats():
    # 1. Single choice BTC copy format ("Câu hỏi: ... \nĐáp án:\nA...")
    pq_sc = parse_question(
        "Câu hỏi: Trong mô hình phân cấp chức năng, thứ tự các cấp mạng đi từ dưới lên trên là gì?\n"
        "Đáp án:\n"
        "A. Bus trường → Bus hệ thống\n"
        "B. Mạng công ty → Bus trường"
    )
    assert pq_sc.question_type == "single_choice"
    assert pq_sc.question == "Trong mô hình phân cấp chức năng, thứ tự các cấp mạng đi từ dưới lên trên là gì?"
    assert pq_sc.options == {"A": "Bus trường → Bus hệ thống", "B": "Mạng công ty → Bus trường"}

    # 2. Multi choice BTC copy format ("Câu hỏi (có nhiều đáp án đúng): ... \nĐáp án:\nA...")
    pq_mc = parse_question(
        "Câu hỏi (có nhiều đáp án đúng): Những hệ thống nào sau đây thuộc nhóm bus trường?\n"
        "Đáp án:\n"
        "A. PROFIBUS, INTERBUS, CAN\n"
        "B. Foundation Fieldbus, DeviceNet, AS-i\n"
        "C. Modbus, ControlNet, WorldFIP\n"
        "D. ATM, FDDI, IPX/SPX"
    )
    assert pq_mc.question_type == "multi_choice"
    assert pq_mc.question_type_explicit is True
    assert pq_mc.question == "Những hệ thống nào sau đây thuộc nhóm bus trường?"
    assert len(pq_mc.options) == 4

    # 3. True/False BTC copy format ("Câu hỏi (đúng hay sai?): ..." with NO A/B lines)
    pq_tf = parse_question(
        "Câu hỏi (đúng hay sai?): Mạng truyền thông công nghiệp sử dụng kỹ thuật truyền thông số và truyền bit nối tiếp."
    )
    assert pq_tf.question_type == "true_false"
    assert pq_tf.question_type_explicit is True
    assert pq_tf.question == "Mạng truyền thông công nghiệp sử dụng kỹ thuật truyền thông số và truyền bit nối tiếp."
    assert pq_tf.options == {"A": "Đúng", "B": "Sai"}

    # 4. Optionless statement (NO tag, NO A/B/C/D) -> MUST auto-fallback to true_false + {A: Đúng, B: Sai}
    #    even when dropdown override is left on single_choice or multi_choice!
    for override in (None, "single_choice", "multi_choice"):
        pq_bare = parse_question(
            "Mạng truyền thông công nghiệp sử dụng kỹ thuật truyền thông số và truyền bit nối tiếp.",
            question_type=override,
        )
        assert pq_bare.question_type == "true_false", f"Failed fallback for override={override}"
        assert pq_bare.options == {"A": "Đúng", "B": "Sai"}
        assert pq_bare.question == "Mạng truyền thông công nghiệp sử dụng kỹ thuật truyền thông số và truyền bit nối tiếp."

    # 5. "(Đúng/Sai)" or unparenthesized "Đúng/Sai:" without A/B/C/D even under single/multi override
    pq_tag_ov = parse_question("(Đúng/Sai) PROFIBUS-PA dùng mã Manchester.", question_type="multi_choice")
    assert pq_tag_ov.question_type == "true_false"
    assert pq_tag_ov.question == "PROFIBUS-PA dùng mã Manchester."
    assert pq_tag_ov.options == {"A": "Đúng", "B": "Sai"}

    pq_plain_prefix = parse_question("Đúng/Sai: Modbus broadcast không cần đáp ứng.", question_type="single_choice")
    assert pq_plain_prefix.question_type == "true_false"
    assert pq_plain_prefix.question == "Modbus broadcast không cần đáp ứng."
    assert pq_plain_prefix.options == {"A": "Đúng", "B": "Sai"}

    # 6. Explicit A. Đúng / B. Sai options also override mistaken multi_choice/single_choice dropdown
    pq_ab_ov = parse_question("RS-485 truyền đối xứng.\nA. Đúng\nB. Sai", question_type="multi_choice")
    assert pq_ab_ov.question_type == "true_false"
    assert pq_ab_ov.options == {"A": "Đúng", "B": "Sai"}

    # 7. Normal MCQ with A/B/C/D still respects dropdown overrides!
    pq_norm = parse_question("Bus nào sau đây?\nA. PROFIBUS\nB. CAN\nC. ATM", question_type="multi_choice")
    assert pq_norm.question_type == "multi_choice"
    assert len(pq_norm.options) == 3

    # 8. BTC live screenshot OCR with standalone top-left type badge + top-right circular timer noise ("85", "85s", "01:25")
    pq_scr = parse_question(
        "CHỌN NHIỀU ĐÁP ÁN\n"
        "85s\n"
        "Những hệ thống nào thuộc nhóm bus trường?\n"
        "A. PROFIBUS\n"
        "B. CAN\n"
        "C. Modbus\n"
        "D. ATM"
    )
    assert pq_scr.question_type == "multi_choice"
    assert pq_scr.question_type_explicit is True
    assert pq_scr.question == "Những hệ thống nào thuộc nhóm bus trường?"
    assert pq_scr.needs_calculation is False
    assert len(pq_scr.options) == 4

    pq_scr_tf = parse_question(
        "ĐÚNG / SAI\n"
        "01:25\n"
        "RS-485 dùng truyền dẫn chênh lệch đối xứng."
    )
    assert pq_scr_tf.question_type == "true_false"
    assert pq_scr_tf.question == "RS-485 dùng truyền dẫn chênh lệch đối xứng."
    assert pq_scr_tf.options == {"A": "Đúng", "B": "Sai"}
    assert pq_scr_tf.needs_calculation is False


def test_fast_lock_gateway_bell_signal_and_progress_endpoint(monkeypatch):
    import asyncio
    from unittest.mock import MagicMock
    from docsolver.retriever import RetrievedContext

    fake_ret = MagicMock()
    fake_llm = MagicMock()
    fake_llm.generate_batch = AsyncMock(
        return_value=[LLMGeneration(content='```json\n{"explanation":"OK","matched_option_text":"A. 7 lớp","answers":["A"]}\n```', thinking="", raw_content="")] * 3
    )
    solver = AdaptiveRAGSolver(Settings(self_consistency_n=3, enable_escalation=False), fake_ret, fake_llm)

    # 1. High-score single_choice (score=0.98) -> bell_ready MUST be True!
    fake_ret.retrieve.return_value = RetrievedContext(
        passages=[{"chunk_id": "c1", "parent_id": "p1", "breadcrumb": "2.4", "book_pages": [41], "pdf_pages": [56], "score": 0.98, "text": "7 lớp"}],
        matched_specs=[],
        matched_formulas=[],
        formatted_context="7 lớp",
    )
    evs_fast: list[dict] = []
    asyncio.run(solver.solve(raw_text="Câu hỏi: OSI có mấy lớp?\nĐáp án:\nA. 7 lớp\nB. 5 lớp", progress_cb=evs_fast.append))
    assert any(e.get("bell_ready") is True and e.get("stage") == "fast_solve" for e in evs_fast)

    # 2. Low-score single_choice (score=0.40) -> bell_ready MUST stay False!
    fake_ret.retrieve.return_value = RetrievedContext(
        passages=[{"chunk_id": "c1", "parent_id": "p1", "breadcrumb": "2.4", "book_pages": [41], "pdf_pages": [56], "score": 0.40, "text": "7 lớp"}],
        matched_specs=[],
        matched_formulas=[],
        formatted_context="7 lớp",
    )
    evs_low: list[dict] = []
    asyncio.run(solver.solve(raw_text="Câu hỏi: OSI có mấy lớp?\nĐáp án:\nA. 7 lớp\nB. 5 lớp", progress_cb=evs_low.append))
    assert not any(e.get("bell_ready") is True for e in evs_low)

    # 3. Multi-choice even with score=0.99 -> bell_ready MUST stay False!
    fake_ret.retrieve.return_value = RetrievedContext(
        passages=[{"chunk_id": "c1", "parent_id": "p1", "breadcrumb": "1.2", "book_pages": [8], "pdf_pages": [23], "score": 0.99, "text": "bus"}],
        matched_specs=[],
        matched_formulas=[],
        formatted_context="bus",
    )
    fake_ret.bm25 = None
    evs_mc: list[dict] = []
    asyncio.run(
        solver.solve(
            raw_text="Câu hỏi (có nhiều đáp án đúng): Bus trường?\nĐáp án:\nA. PROFIBUS\nB. CAN\nC. ATM",
            progress_cb=evs_mc.append,
        )
    )
    assert not any(e.get("bell_ready") is True for e in evs_mc)

    # 4. /api/progress/{request_id} and /api/cancel/{request_id} endpoints work cleanly
    monkeypatch.setenv("SKIP_NEURAL_LOAD", "true")
    from docsolver import server
    with TestClient(server.app) as client:
        r = client.get("/api/progress/test_req_123")
        assert r.status_code == 200
        assert "bell_ready" in r.json() and "stage" in r.json()
        rc = client.post("/api/cancel/test_req_123")
        assert rc.status_code == 200
        assert rc.json()["request_id"] == "test_req_123"
        assert client.get("/api/progress/test_req_123").json()["stage"] == "cancelled"


def test_ingest_sample_corpus_open_qa_and_symbolic_plugin(tmp_path):
    import asyncio
    from unittest.mock import MagicMock

    from docsolver.ingest import ingest_documents
    from docsolver.plugins import SymbolicPluginOutput, list_symbolic_plugins, register_symbolic_plugin
    from docsolver.solver import _auto_symbolic_precheck

    # 1. Ingest the included open-source sample corpus into an isolated tmp_path
    cfg = Settings(data_dir=tmp_path, use_dense_retrieval=False, use_reranker=False)
    stats = ingest_documents(ROOT / "examples" / "sample_corpus", cfg=cfg, build_dense=False)
    assert stats["files"] >= 1
    assert stats["sections"] >= 4
    assert stats["chunks"] >= 4

    # 2. Retrieve from ingested corpus via BM25 + Parent Expansion
    ret = HybridRetriever(cfg)
    ret.load(load_neural=False)
    pq_open = parse_question(
        "How many layers does the OSI reference model have and what does RS-485 use?",
        question_type="open_qa",
    )
    assert pq_open.question_type == "open_qa"
    assert pq_open.options == {}
    ctx = ret.retrieve(pq_open)
    assert len(ctx.passages) >= 1
    assert any("OSI" in p["text"] or "RS-485" in p["text"] for p in ctx.passages)

    # 3. Open QA end-to-end solver branch
    fake_llm = MagicMock()
    fake_llm.generate_batch = AsyncMock(
        return_value=[LLMGeneration(content="The OSI model has 7 layers and RS-485 uses differential signaling.", thinking="", raw_content="")]
    )
    solver = AdaptiveRAGSolver(cfg, ret, fake_llm)
    res = asyncio.run(solver.solve(raw_text=pq_open.question, question_type="open_qa"))
    assert res.question_type == "open_qa"
    assert "7 layers" in res.answer_display
    assert len(res.citations) >= 1

    # 4. Custom Symbolic Plugin registration hook
    @register_symbolic_plugin("test_ohms_law_demo")
    def _verify_ohm(pq):
        if "ohms_demo_token" in pq.question.lower():
            return SymbolicPluginOutput(
                report="[Plugin] V = 12V",
                code_preview="V = 2 * 6",
                stdout_preview="12",
                skip_codegen=True,
            )
        return None

    assert "test_ohms_law_demo" in list_symbolic_plugins()
    reps, code_p, out_p, skip = _auto_symbolic_precheck(
        parse_question("Calculate ohms_demo_token voltage", question_type="open_qa")
    )
    assert any("V = 12V" in r for r in reps) and code_p == "V = 2 * 6" and out_p == "12" and skip is True
