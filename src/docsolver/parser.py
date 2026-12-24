"""Question parser & analyzer for DocSolver.

Supports both Open-ended Technical QA (`open_qa`) and structured exam formats:
  - single_choice  (e.g. "(Chọn 1 đáp án)" / standard A-D MCQ)
  - multi_choice   (e.g. "(Chọn nhiều đáp án)" / select-all-that-apply)
  - true_false     (e.g. "(Đúng/sai)" / "(True/False)" or bare statement in exam mode)
  - open_qa        (free-form technical questions with grounded citations)
Also detects calculation requirements and extracts technical entities.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Literal

QuestionType = Literal["single_choice", "multi_choice", "true_false", "open_qa"]


@dataclass
class ParsedQuestion:
    raw_text: str
    question: str
    options: dict[str, str]
    question_type: QuestionType
    question_type_explicit: bool
    question_type_label: str
    needs_calculation: bool
    entities: list[str] = field(default_factory=list)


_Q_PREFIX_RE = re.compile(r"^\s*(?:Câu(?:\s+hỏi)?|Bài)\s*\d*\s*[.:)\-]\s*", re.IGNORECASE)
_LEADING_TF_PREFIX_RE = re.compile(
    r"^\s*(?:Đúng\s*(?:[/\-]|hay|hoặc)\s*sai\??|True\s*(?:[/\-]|or)\s*False\??)\s*[:.\-]\s*",
    re.IGNORECASE,
)
_OPT_HEADER_LINE_RE = re.compile(r"^\s*(?:đáp\s*án|các\s*(?:đáp\s*án|phương\s*án))\s*:?\s*$", re.IGNORECASE)
_UI_TIMER_LINE_RE = re.compile(
    r"^\s*(?:(?:thời\s*gian(?:\s*còn\s*lại)?|còn\s*lại|time)\s*[:\-]?\s*)?"
    r"(?:\d{1,2}\s*:\s*\d{2}|\d{1,3}\s*(?:s|giây)?)\s*$",
    re.IGNORECASE,
)
_STANDALONE_TYPE_LINE_RE = re.compile(
    r"^\s*[\(\[]?\s*("
    r"(?:Chọn|Có)\s+(?:nhiều|các|tất\s+cả(?:\s+các)?)\s+(?:đáp\s+án|phương\s+án)(?:\s+đúng)?|"
    r"Nhiều\s+(?:đáp\s+án|phương\s+án)(?:\s+đúng)?|"
    r"(?:Trắc\s+nghiệm\s+)?(?:Chọn|Có)\s+(?:1|một)\s+(?:đáp\s+án|phương\s+án)(?:\s+đúng)?|"
    r"(?:1|Một)\s+(?:đáp\s+án|phương\s+án)(?:\s+đúng)?|"
    r"(?:Câu\s+hỏi\s+)?Đúng\s*(?:[/\-]|hay|hoặc)\s*sai\??|"
    r"True\s*(?:[/\-]|or)\s*False\??"
    r")\s*[\)\]]?\s*[:.\-]?\s*$",
    re.IGNORECASE,
)
_TYPE_TAG_RE = re.compile(
    r"[\(\[]\s*("
    r"(?:Chọn|Có)\s+(?:nhiều|các|tất\s+cả(?:\s+các)?)\s+(?:đáp\s+án|phương\s+án)(?:\s+đúng)?|"
    r"Nhiều\s+(?:đáp\s+án|phương\s+án)(?:\s+đúng)?|"
    r"(?:Trắc\s+nghiệm\s+)?(?:Chọn|Có)\s+(?:1|một)\s+(?:đáp\s+án|phương\s+án)(?:\s+đúng)?|"
    r"(?:1|Một)\s+(?:đáp\s+án|phương\s+án)(?:\s+đúng)?|"
    r"(?:Câu\s+hỏi\s+)?Đúng\s*(?:[/\-]|hay|hoặc)\s*sai\??|"
    r"True\s*(?:[/\-]|or)\s*False\??"
    r")\s*[\)\]]",
    re.IGNORECASE,
)

# Matches options on separate lines OR same line (including 2-column "a) 10BASE-T b) 10BASE2" and "A. Đúng B. Sai")
_INLINE_OPT_RE = re.compile(
    r"(?:^|\s{2,}|\t)([A-Ea-e])[\.\):]\s*(.+?)(?=(?:\s{2,}|\t)[A-Ea-e][\.\):]|$)"
)
_LINE_OPT_RE = re.compile(r"^\s*([A-Ea-e])([\.\):])\s+(.+?)\s*$")
_NON_OPT_PREV_WORDS = frozenset(
    {"trạm", "lớp", "mục", "bảng", "hình", "cổng", "kênh", "phần", "loại", "nhóm", "điểm", "nút", "bus", "dây", "cáp", "tín", "hiệu"}
)


def _extract_line_options(ln: str) -> list[tuple[str, str]]:
    """Extract 1 or more options from a line, supporting 1-col, 2-col ('a) X b) Y'), and 1-space ('A. Đúng B. Sai')."""
    m0 = _LINE_OPT_RE.match(ln)
    if not m0:
        # Still allow 2+ space separated inline options if line has >=2 explicit markers
        found = _INLINE_OPT_RE.findall(ln)
        return [(lbl.upper(), txt.strip()) for lbl, txt in found] if len(found) >= 2 else []

    first_lbl, delim = m0.group(1), m0.group(2)
    is_lower = first_lbl.islower()
    esc_delim = re.escape(delim)

    # Candidate markers matching the exact same case & delimiter style on this line
    lbl_cls = r"[a-e]" if is_lower else r"[A-E]"
    # Require start-of-line OR whitespace before subsequent markers, and whitespace after delimiter
    pat = re.compile(rf"(?:^|\s+)({lbl_cls}){esc_delim}\s+")
    matches = list(pat.finditer(ln))
    if len(matches) <= 1:
        return [(first_lbl.upper(), m0.group(3).strip())]

    accepted: list[re.Match[str]] = [matches[0]]
    prev_ord = ord(first_lbl.upper())
    for m in matches[1:]:
        cur_ord = ord(m.group(1).upper())
        if cur_ord <= prev_ord:
            continue
        # For "." or ":" separated by only 1 space, guard against prose like "trạm B. Sau đó..."
        gap = ln[m.start() : m.start(1)]
        if delim != ")" and len(gap) < 2 and "\t" not in gap:
            before = ln[: m.start()].rstrip().split()
            prev_word = before[-1].lower().strip(".,;:()[]") if before else ""
            if prev_word in _NON_OPT_PREV_WORDS:
                continue
        accepted.append(m)
        prev_ord = cur_ord

    out: list[tuple[str, str]] = []
    for idx, m in enumerate(accepted):
        start = m.end()
        end = accepted[idx + 1].start() if idx + 1 < len(accepted) else len(ln)
        txt = ln[start:end].strip()
        if txt:
            out.append((m.group(1).upper(), txt))
    return out


# Calculation indicators (formulas, physics/network quantities, units, numerical asks)
_CALC_KEYWORDS_RE = re.compile(
    r"(?:tính\b|bằng\s+bao\s+nhiêu|tỷ\s+số|tỉ\s+số|chu\s+kỳ|thời\s+gian\s+(?:bit|lan\s+truyền|truyền|quét)|"
    r"tốc\s+độ\s+(?:bit|truyền|baud)|chiều\s+dài\s+(?:tối\s+đa|cáp|dây|bức\s+điện|khung)|hiệu\s+suất|"
    r"khoảng\s+cách\s+hamming|băng\s+thông|tần\s+số|số\s+bit|số\s+byte|số\s+trạm\s+tối\s+đa|"
    r"lượng\s+thông\s+tin|nhồi\s+bit|bit\s+stuffing|đa\s+thức|tổng\s+chiều\s+dài|xác\s+suất|góc\s+(?:lệch|nhận)|"
    r"khẩu\s+độ\s+số|chiết\s+suất|sin\(|log2|t[ảà]i\s+đơn\s+vị|unit\s+load|\bul\b|"
    r"\bber\b|t[ỷỉ]\s*lệ\s*(?:lỗi\s*)?bit|bit\s+error\s+rate|"
    r"bát\s+phân|octal|thập\s+lục\s+phân|nhị\s+phân|chẵn\s+lẻ\s+2\s+chiều|bảo\s+toàn\s+khối|ma\s+trận|"
    r"kbit/s|mbit/s|gbit/s|bit/s|bps|kbps|mbps|μs|µs|us\b|ms\b|khz|mhz|ghz|"
    r"ε\s*=|epsilon|k\s*=\s*0[.,]6|\bl\s*=\s*\d|\bv\s*=\s*\d|t_s|t_b|\bts\b|\btb\b|crc|lrc|mtbf)",
    re.IGNORECASE,
)
_HAS_NUMBER_RE = re.compile(r"\b\d+(?:[.,]\d+)?\s*(?:m|km|s|ms|μs|µs|bit|byte|kbit|mbit|hz|khz|mhz|v|ma|ω|ohm|%|db)?\b", re.IGNORECASE)

# Key industrial communication protocols & technical entities in Hoang Minh Son's textbook
_ENTITY_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("PROFIBUS", re.compile(r"\bprofibus(?:-(?:dp|pa|fms))?\b", re.IGNORECASE)),
    ("CAN", re.compile(r"\b(?:canopen|devicenet|can\b)", re.IGNORECASE)),
    ("Modbus", re.compile(r"\bmodbus(?:-(?:rtu|ascii|tcp))?\b", re.IGNORECASE)),
    ("AS-i", re.compile(r"\b(?:as-i|as-interface|asi\b)", re.IGNORECASE)),
    ("Foundation Fieldbus", re.compile(r"\bfoundation\s+fieldbus\b|\bff\s+h1\b|\bhse\b", re.IGNORECASE)),
    ("INTERBUS", re.compile(r"\binterbus(?:-s)?\b", re.IGNORECASE)),
    ("DeviceNet", re.compile(r"\bdevicenet\b", re.IGNORECASE)),
    ("ControlNet", re.compile(r"\bcontrolnet\b", re.IGNORECASE)),
    ("WorldFIP", re.compile(r"\bworldfip\b|\bfip\b", re.IGNORECASE)),
    ("Ethernet", re.compile(r"\b(?:ethernet|10base-?t|10base2|10base5|100base-?tx|ieee\s*802\.3)\b", re.IGNORECASE)),
    ("Token Ring", re.compile(r"\btoken\s+(?:ring|bus|passing)\b", re.IGNORECASE)),
    ("RS-485", re.compile(r"\brs-?485(?:-is)?\b|\beia-?485\b", re.IGNORECASE)),
    ("RS-422", re.compile(r"\brs-?422\b", re.IGNORECASE)),
    ("RS-232", re.compile(r"\brs-?232(?:c)?\b", re.IGNORECASE)),
    ("IEC 61158", re.compile(r"\biec\s*61158(?:-2)?\b|\bmbp\b", re.IGNORECASE)),
    ("OSI", re.compile(r"\bosi\b|mô\s+hình\s+tham\s+chiếu", re.IGNORECASE)),
    ("TCP/IP", re.compile(r"\btcp/ip\b|\budp\b|\bhttp\b|\bftp\b|\bsmtp\b|\bsnmp\b|\bdns\b|\barp\b|\bicmp\b", re.IGNORECASE)),
    ("CSMA/CD", re.compile(r"\bcsma/cd\b", re.IGNORECASE)),
    ("CSMA/CA", re.compile(r"\bcsma/ca\b", re.IGNORECASE)),
    ("Master/Slave", re.compile(r"\bmaster\s*/\s*slave\b|trạm\s+chủ|trạm\s+tớ|chủ\s*/\s*tớ", re.IGNORECASE)),
    ("Hamming", re.compile(r"\bhamming\b|chẵn\s+lẻ|parity|crc\b", re.IGNORECASE)),
    ("NRZ/Manchester", re.compile(r"\bnrz\b|\bmanchester\b|\bfsk\b|\bask\b|\bpsk\b", re.IGNORECASE)),
    ("Cáp truyền", re.compile(r"polyethylen|đôi\s+dây\s+xoắn|twisted\s+pair|cáp\s+đồng\s+trục|cáp\s+quang", re.IGNORECASE)),
]


def _classify_type_tag(tag_text: str) -> QuestionType:
    low = tag_text.lower()
    if any(tok in low for tok in ("nhiều", "các", "tất cả", "multiple")):
        return "multi_choice"
    if "sai" in low or "true" in low or "false" in low:
        return "true_false"
    return "single_choice"


def extract_entities(text: str) -> list[str]:
    found: list[str] = []
    for name, pat in _ENTITY_PATTERNS:
        if pat.search(text):
            found.append(name)
    return found


def detect_needs_calculation(question: str, options: dict[str, str]) -> bool:
    """Trigger Python Math Sandbox only when concrete numerical calculation is required."""
    # Exclude pure structural count / definition lookups
    if re.search(r"bao\s+nhiêu\s+lớp|mấy\s+lớp|được\s+xác\s+định\s+như\s+thế\s+nào", question, re.IGNORECASE):
        return False
    has_kw = bool(_CALC_KEYWORDS_RE.search(question))
    # Look for concrete numerical quantities with units or assignments (e.g. "l = 600 m", "500 kbit/s", "ε = 2,3")
    concrete_vals = re.findall(
        r"(?:\b\d+(?:[.,]\d+)?\s*(?:m\b|km\b|s\b|ms\b|μs|µs|us\b|bit|byte|kbit|mbit|gbit|bps|kbps|mbps|hz|khz|mhz|v\b|ma\b|ω|ohm|%|db|khung|gói|trạm|nhịp|thiết\s+bị|ký\s+tự|mức|bản\s+tin|hàng|cột|khe|lần|đoạn|t[ảà]i|ul\b|unit\s+load|usd))|"
        r"(?:[a-zε][a-z0-9_]{0,4}\s*=\s*\d+(?:[.,]\d+)?)|"
        r"(?:\b0x[0-9a-f]+\b)|"
        r"(?:\{\s*\d{2,}\s*\})|"
        r"(?:\b[01]{6,}\b)",
        question,
        re.IGNORECASE,
    )
    if has_kw and len(concrete_vals) >= 1:
        return True
    if len(concrete_vals) >= 2 and re.search(r"(?:tính|tỷ\s+số|tỉ\s+số|bằng\s+bao\s+nhiêu|tối\s+đa|tối\s+thiểu|bằng)", question, re.IGNORECASE):
        return True
    return False


def _sanitize_ocr_vietnamese(text: str) -> str:
    """Fix deterministic VLM OCR small-font Vietnamese diacritic slips on technical terms.

    Carefully avoids modifying valid Vietnamese grammar like 'bit parity là gì' or 'bit parity là 0'.
    """
    text = re.sub(
        r"\b(parity)\s+là(?=\s+(?:P\b|cho\b|với\b)|\s*[,)])",
        r"\1 lẻ",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        r"\b(1\s+parity)\s+là(?!\s*(?:gì\b|bao\b|chẵn\b|lẻ\b|[01]\b))",
        r"\1 lẻ",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(r"\btài\s+đơn\s+vị\b", "tải đơn vị", text, flags=re.IGNORECASE)
    text = re.sub(r"\bbit\s+lảnh\b", "bit lặng", text, flags=re.IGNORECASE)
    text = re.sub(r"\bcấp\s+quang\b", "cáp quang", text, flags=re.IGNORECASE)
    text = re.sub(r"\btrạm\s+tổ\b", "trạm tớ", text, flags=re.IGNORECASE)
    text = re.sub(r"\bcáp\s+dệt\b", "cáp dẹt", text, flags=re.IGNORECASE)
    text = re.sub(r"\bmiền\s+nhiễm\b", "miễn nhiễm", text, flags=re.IGNORECASE)
    text = re.sub(r"\b(?:nhiều\s+điện\s+t[ửừ]|nhiễu\s+điện\s+tử)\b", "nhiễu điện từ", text, flags=re.IGNORECASE)
    return text


def parse_question(
    raw_text: str | None = None,
    question: str | None = None,
    options: dict[str, str] | None = None,
    question_type: str | None = None,
) -> ParsedQuestion:
    """Parse either a raw BTC question block or structured fields into a canonical ParsedQuestion."""
    header_type_tag = ""
    if raw_text and not (question and options):
        cleaned_raw = raw_text.replace("\xa0", " ").strip()
        lines = [ln.rstrip() for ln in cleaned_raw.splitlines() if ln.strip()]
        q_lines: list[str] = []
        parsed_opts: dict[str, str] = {}

        for ln in lines:
            extracted = _extract_line_options(ln)
            if extracted:
                for label, txt in extracted:
                    parsed_opts[label] = _sanitize_ocr_vietnamese(txt)
                continue
            if not parsed_opts:
                if _OPT_HEADER_LINE_RE.match(ln):
                    continue
                if _UI_TIMER_LINE_RE.match(ln):
                    continue
                m_type_ln = _STANDALONE_TYPE_LINE_RE.match(ln)
                if m_type_ln and not q_lines:
                    header_type_tag = m_type_ln.group(1).strip()
                    continue
                q_lines.append(ln.strip())
            else:
                last_k = list(parsed_opts.keys())[-1]
                parsed_opts[last_k] = _sanitize_ocr_vietnamese((parsed_opts[last_k] + " " + ln.strip()).strip())

        q_str = " ".join(q_lines).strip()
        opts = parsed_opts
    else:
        q_str = (question or "").replace("\xa0", " ").strip()
        opts = {k.strip().upper(): _sanitize_ocr_vietnamese(v.strip()) for k, v in (options or {}).items()}
        cleaned_raw = raw_text or (q_str + "\n" + "\n".join(f"{k}. {v}" for k, v in sorted(opts.items())))

    # Strip leading "Câu X." prefix & sanitize deterministic small-font Vietnamese OCR slips
    q_str = _sanitize_ocr_vietnamese(_Q_PREFIX_RE.sub("", q_str).strip())

    # Detect explicit BTC question-type label inside the question
    explicit = False
    label = ""
    detected_type: QuestionType = "single_choice"

    if header_type_tag:
        explicit = True
        label = header_type_tag
        detected_type = _classify_type_tag(header_type_tag)

    tag_m = _TYPE_TAG_RE.search(q_str)
    if tag_m:
        explicit = True
        label = tag_m.group(1).strip()
        detected_type = _classify_type_tag(label)
        # Keep question text clean while preserving semantic clarity
        q_str = (q_str[: tag_m.start()] + " " + q_str[tag_m.end() :]).strip()
        q_str = _Q_PREFIX_RE.sub("", q_str).strip()
        q_str = re.sub(r"^\s*[:.\-]+\s*", "", q_str).strip()
        q_str = re.sub(r"\s{2,}", " ", q_str)
    else:
        lead_tf = _LEADING_TF_PREFIX_RE.match(q_str)
        if lead_tf:
            explicit = True
            label = "Đúng/sai"
            detected_type = "true_false"
            q_str = q_str[lead_tf.end() :].strip()

    # Allow explicit override via API field
    if question_type:
        qt_low = question_type.strip().lower()
        if qt_low in ("open_qa", "open", "qa", "freeform"):
            detected_type = "open_qa"
            explicit = True
            label = "Open QA"
        elif qt_low in ("multi_choice", "multiple", "multi") or "nhiều" in qt_low:
            detected_type = "multi_choice"
            explicit = True
            label = label or "Chọn nhiều đáp án"
        elif qt_low in ("true_false", "tf", "boolean") or "đúng" in qt_low:
            detected_type = "true_false"
            explicit = True
            label = label or "Đúng/sai"
        elif qt_low in ("single_choice", "single") or "1" in qt_low:
            detected_type = "single_choice"
            explicit = True
            label = label or "Chọn 1 đáp án"

    # Guaranteed True/False fallback for exam modes:
    # 1) If NO options A/B/C/D were provided (and mode is not open_qa) -> True/False with default A. Đúng / B. Sai
    # 2) If options are strictly {Đúng, Sai} or {True, False} -> ALWAYS True/False regardless of dropdown!
    if detected_type != "open_qa":
        if not opts:
            detected_type = "true_false"
            label = "Đúng/sai"
            opts = {"A": "Đúng", "B": "Sai"}
        elif len(opts) == 2:
            vals = {v.lower().strip(" .") for v in opts.values()}
            if vals == {"đúng", "sai"} or vals == {"true", "false"}:
                detected_type = "true_false"
                label = "Đúng/sai"

    entities = extract_entities(q_str + " " + " ".join(opts.values()))
    needs_calc = detect_needs_calculation(q_str, opts)

    return ParsedQuestion(
        raw_text=cleaned_raw,
        question=q_str,
        options=dict(sorted(opts.items())),
        question_type=detected_type,
        question_type_explicit=explicit,
        question_type_label=label or (
            "Open QA"
            if detected_type == "open_qa"
            else (
                "Chọn nhiều đáp án"
                if detected_type == "multi_choice"
                else ("Đúng/sai" if detected_type == "true_false" else "Chọn 1 đáp án")
            )
        ),
        needs_calculation=needs_calc,
        entities=entities,
    )
