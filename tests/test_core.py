"""Unit & integration tests verifying parser, Python math sandbox, BM25, solver voting, and port-9011 API."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai4i_rag.bm25 import TechnicalBM25, tokenize_technical
from ai4i_rag.config import Settings
from ai4i_rag.llm_client import LLMGeneration
from ai4i_rag.parser import parse_question
from ai4i_rag.retriever import HybridRetriever, RetrievedContext
from ai4i_rag.sandbox import run_python_math
from ai4i_rag.solver import AdaptiveRAGSolver


def test_parse_all_10_official_samples():
    sample_path = ROOT / "data" / "benchmark" / "sample_10_official.json"
    items = json.loads(sample_path.read_text(encoding="utf-8"))
    assert len(items) == 10

    for item in items:
        pq = parse_question(raw_text=item["raw_text"])
        assert pq.question_type == item["question_type"], f"Mismatch on {item['id']}"
        assert pq.question_type_explicit is True
        assert set(pq.options.keys()) == set(item["options"].keys())

    # Verify Question 4 is detected as calculation
    q4 = parse_question(raw_text=items[3]["raw_text"])
    assert q4.needs_calculation is True

    # Verify Question 5 ("bao nhiêu lớp") is NOT false-positive calculation
    q5 = parse_question(raw_text=items[4]["raw_text"])
    assert q5.needs_calculation is False

    # Verify Question 9 & 10 same-line A. Đúng   B. Sai parsed properly
    q10 = parse_question(raw_text=items[9]["raw_text"])
    assert q10.question_type == "true_false"
    assert q10.options == {"A": "Đúng", "B": "Sai"}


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
        is_d = "D. ATM" in user_prompt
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
    sample_q2 = json.loads((ROOT / "data" / "benchmark" / "sample_10_official.json").read_text(encoding="utf-8"))[1]
    res = asyncio.run(solver.solve(raw_text=sample_q2["raw_text"]))
    assert res.answers == ["A", "B", "C"]
    assert res.question_type == "multi_choice"
    assert res.confidence == 1.0
    # Verify overview base_ctx (1 call, max_candidates=20) + 4 per-option calls (max_candidates=12)
    assert len(retrieve_calls) == 5
    assert retrieve_calls[0][1] == 20
    assert all(mc == 12 for _, mc in retrieve_calls[1:])


def test_truncated_votes_ignored_and_tf_verdict_consistency():
    from ai4i_rag.solver import _aggregate_votes, _parse_single_generation

    pq = parse_question("Câu 1. (Chọn 1 đáp án) Test?\nA. X\nB. Y\nC. Z\nD. W")
    # Two truncated runs (no JSON closing) + one valid run voting C -> MUST pick C, NOT fallback A!
    runs = [
        _parse_single_generation(LLMGeneration(content='```json\n{"explanation": "Truncated...', thinking="", raw_content=""), pq),
        _parse_single_generation(LLMGeneration(content='```json\n{"explanation": "Cut off...', thinking="", raw_content=""), pq),
        _parse_single_generation(LLMGeneration(content='```json\n{"explanation": "OK", "answers": ["C"]}\n```', thinking="", raw_content=""), pq),
    ]
    ans, conf, _, _, _ = _aggregate_votes(runs, pq)
    assert ans == ["C"]
    assert conf == 1.0

    # True/False verdict field enforces deterministic mapping (verdict="Đúng" -> ["A"])
    pq_tf = parse_question("Câu 2. (Đúng/sai) Test?\nA. Đúng   B. Sai")
    ans_tf, _, _, _ = _parse_single_generation(
        LLMGeneration(content='```json\n{"explanation":"Khớp sách","verdict":"Đúng","answers":["B"]}\n```', thinking="", raw_content=""),
        pq_tf,
    )
    assert ans_tf == ["A"]


def test_fastapi_server_routes(monkeypatch):
    monkeypatch.setenv("SKIP_NEURAL_LOAD", "true")
    from ai4i_rag import server

    with TestClient(server.app) as client:
        r_health = client.get("/health")
        assert r_health.status_code == 200
        assert r_health.json()["port"] == 9011

        r_samples = client.get("/api/samples")
        assert r_samples.status_code == 200
        assert len(r_samples.json()) == 10

        r_ui = client.get("/")
        assert r_ui.status_code == 200
        assert "Port 9011" in r_ui.text
        assert "Ctrl+V" in r_ui.text

        # Test /api/ocr endpoint with mocked native VLM OCR
        server.state.llm.ocr_question_image = AsyncMock(return_value=("Câu 3. (Chọn 1 đáp án) TB = 1 / v", 1.25))
        r_ocr = client.post("/api/ocr", json={"image_base64": "data:image/png;base64,iVBORw0KGgo=", "auto_solve": False})
        assert r_ocr.status_code == 200
        assert r_ocr.json()["raw_text"] == "Câu 3. (Chọn 1 đáp án) TB = 1 / v"
        assert r_ocr.json()["ocr_latency_sec"] == 1.25
