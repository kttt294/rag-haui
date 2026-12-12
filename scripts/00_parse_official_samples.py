"""Parse official 10 sample questions from Sample-AI4I-Hackathon.docx into JSON benchmark."""

from __future__ import annotations

import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCX_PATH = ROOT / "Sample-AI4I-Hackathon.docx"
OUT_PATH = ROOT / "data" / "benchmark" / "sample_10_official.json"

# Ground-truth answers verified against Hoang Minh Son's textbook
VERIFIED_ANSWERS = {
    1: ["A"],
    2: ["A", "B", "C"],
    3: ["A"],
    4: ["A"],
    5: ["A"],
    6: ["A", "B", "C"],
    7: ["A"],
    8: ["A"],
    9: ["A"],
    10: ["B"],
}


def extract_paragraphs(docx_path: Path) -> list[str]:
    with zipfile.ZipFile(docx_path) as z:
        xml_content = z.read("word/document.xml")
    root = ET.fromstring(xml_content)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    body = root.find("w:body", ns)
    lines: list[str] = []
    for child in body:
        if child.tag.endswith("}p"):
            parts = []
            for node in child.iter():
                tag = node.tag.split("}")[-1]
                if tag == "t" and node.text:
                    parts.append(node.text)
                elif tag == "tab":
                    parts.append("\t")
                elif tag == "br":
                    parts.append("\n")
            txt = "".join(parts).replace("\xa0", " ").strip()
            if txt:
                lines.append(txt)
    return lines


def parse_samples(lines: list[str]) -> list[dict]:
    items = []
    current = None
    q_pat = re.compile(r"^Câu\s+(\d+)\.\s*(?:\(([^)]+)\))?\s*(.+)$", re.IGNORECASE)
    opt_pat = re.compile(r"(?:^|\s{2,}|\t)([A-D])\.\s*(.+?)(?=(?:\s{2,}|\t)[A-D]\.|$)")

    for line in lines:
        m = q_pat.match(line)
        if m:
            if current:
                items.append(current)
            qid = int(m.group(1))
            qtype_raw = (m.group(2) or "").strip().lower()
            if "nhiều" in qtype_raw:
                qtype = "multi_choice"
            elif "đúng/sai" in qtype_raw or "đúng / sai" in qtype_raw:
                qtype = "true_false"
            else:
                qtype = "single_choice"
            current = {
                "id": f"official_{qid:02d}",
                "number": qid,
                "question_type": qtype,
                "question_type_raw": (m.group(2) or "").strip(),
                "question": m.group(3).strip(),
                "options": {},
                "raw_lines": [line],
                "gold_answers": VERIFIED_ANSWERS.get(qid, []),
            }
        elif current is not None:
            current["raw_lines"].append(line)
            matches = opt_pat.findall(line)
            if matches:
                for label, text in matches:
                    current["options"][label.upper()] = text.strip()
            else:
                # Continuation of question or last option
                if not current["options"]:
                    current["question"] += " " + line
                else:
                    last_k = list(current["options"].keys())[-1]
                    current["options"][last_k] += " " + line

    if current:
        items.append(current)

    for item in items:
        item["raw_text"] = "\n".join(item.pop("raw_lines"))
    return items


def main() -> None:
    lines = extract_paragraphs(DOCX_PATH)
    items = parse_samples(lines)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {len(items)} official sample questions to {OUT_PATH}")
    for it in items:
        print(
            f"  [{it['id']}] ({it['question_type']}) opts={list(it['options'].keys())} gold={it['gold_answers']}"
        )


if __name__ == "__main__":
    main()
