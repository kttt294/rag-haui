"""Pre-Submission Integrity & Compliance Checker for AI4Industry Challenge 2026 (Giai doan 2 - 16/12).

Verifies:
  1. All 7 unit & API tests pass (pytest)
  2. Exact local safetensors parameter audit <= 7.0B (Qwen3.5-4B + Embedding 0.6B + Reranker 0.6B = 5.8514B)
  3. All required offline knowledge artifacts, vector/BM25 indices, and local model directories exist & are non-empty
  4. Renders a clean print-ready HTML version of docs/TECHNICAL_REPORT_AI4I_2026.md for 1-click PDF export
"""

from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "Dockerfile",
    "docker-compose.yml",
    "entrypoint.sh",
    "requirements.txt",
    "README.md",
    "docs/TECHNICAL_REPORT_AI4I_2026.md",
    "data/processed/book_clean.md",
    "data/processed/sections.jsonl",
    "data/processed/chunks.jsonl",
    "data/processed/formula_bank.json",
    "data/processed/spec_tables.json",
    "data/index/bm25_index.pkl",
    "data/index/chunk_ids.json",
    "data/index/dense_embeddings.npy",
    "data/index/dense_meta.json",
    "data/benchmark/sample_10_official.json",
    "data/benchmark/synthetic_golden_200.json",
    "data/param_audit_report.json",
]

REQUIRED_MODEL_DIRS = [
    "models/Qwen__Qwen3.5-4B",
    "models/Qwen__Qwen3-Embedding-0.6B",
    "models/Qwen__Qwen3-Reranker-0.6B",
]


def md_to_clean_html(md_text: str) -> str:
    """Lightweight standalone Markdown-to-HTML converter for crisp offline PDF printing."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    code_buf: list[str] = []
    in_table = False
    in_ul = False

    def close_ul() -> None:
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    def close_table() -> None:
        nonlocal in_table
        if in_table:
            out.append("</tbody></table>")
            in_table = False

    def inline_fmt(s: str) -> str:
        s = html.escape(s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
        return s

    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            close_ul()
            close_table()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                in_code = False
                out.append(f"<pre><code>{html.escape(chr(10).join(code_buf))}</code></pre>")
            i += 1
            continue
        if in_code:
            code_buf.append(ln)
            i += 1
            continue

        s = ln.strip()
        if not s:
            close_ul()
            close_table()
            i += 1
            continue
        if s == "---":
            close_ul()
            close_table()
            out.append("<hr>")
            i += 1
            continue

        # Table detection
        if s.startswith("|") and s.endswith("|"):
            close_ul()
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not in_table:
                # Look ahead for separator line
                if i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
                    in_table = True
                    th = "".join(f"<th>{inline_fmt(c)}</th>" for c in cells)
                    out.append(f"<table><thead><tr>{th}</tr></thead><tbody>")
                    i += 2
                    continue
            else:
                td = "".join(f"<td>{inline_fmt(c)}</td>" for c in cells)
                out.append(f"<tr>{td}</tr>")
                i += 1
                continue

        close_table()
        hm = re.match(r"^(#{1,4})\s+(.+)$", s)
        if hm:
            close_ul()
            lvl = len(hm.group(1))
            out.append(f"<h{lvl}>{inline_fmt(hm.group(2))}</h{lvl}>")
        elif s.startswith("* ") or s.startswith("- "):
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{inline_fmt(s[2:])}</li>")
        elif re.match(r"^\d+\.\s+", s):
            close_ul()
            out.append(f"<p>{inline_fmt(s)}</p>")
        else:
            close_ul()
            out.append(f"<p>{inline_fmt(s)}</p>")
        i += 1

    close_ul()
    close_table()
    body = "\n".join(out)
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>Báo cáo kỹ thuật — AI4Industry Challenge 2026 (Port 9011)</title>
<style>
  body {{ font-family: "Segoe UI", Arial, sans-serif; max-width: 920px; margin: 30px auto; padding: 0 24px; color: #1e293b; line-height: 1.6; }}
  h1 {{ color: #0f172a; border-bottom: 3px solid #1d4ed8; padding-bottom: 8px; font-size: 24px; }}
  h2 {{ color: #1e3a8a; margin-top: 26px; border-bottom: 1px solid #cbd5e1; padding-bottom: 4px; font-size: 18px; }}
  h3 {{ color: #1e40af; margin-top: 18px; font-size: 15px; }}
  table {{ width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 13.5px; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 8px 10px; text-align: left; }}
  th {{ background: #eff6ff; color: #1e3a8a; }}
  code {{ background: #f1f5f9; padding: 1px 5px; border-radius: 4px; font-family: Consolas, monospace; font-size: 12.5px; }}
  pre {{ background: #0f172a; color: #e2e8f0; padding: 12px 14px; border-radius: 8px; overflow-x: auto; font-size: 12px; }}
  pre code {{ background: transparent; color: inherit; padding: 0; }}
  hr {{ border: none; border-top: 1px solid #cbd5e1; margin: 20px 0; }}
  @media print {{ body {{ margin: 10mm; max-width: none; }} pre {{ white-space: pre-wrap; }} }}
</style>
</head>
<body>
{body}
</body>
</html>"""


def main() -> None:
    print("=== [1/4] Checking all required offline files & pre-downloaded <=7B models ===")
    missing = []
    for rel in REQUIRED_FILES:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            missing.append(rel)
    for rel in REQUIRED_MODEL_DIRS:
        p = ROOT / rel
        if not p.is_dir() or not list(p.glob("*.safetensors")):
            missing.append(rel + " (*.safetensors)")

    if missing:
        print("MISSING ITEMS:", missing)
        sys.exit(1)
    print(f"  [OK] All {len(REQUIRED_FILES)} files and {len(REQUIRED_MODEL_DIRS)} local model directories verified!")

    print("\n=== [2/4] Running pytest verification suite ===")
    subprocess.run([sys.executable, "-m", "pytest", "-v"], cwd=ROOT, check=True)

    print("\n=== [3/4] Running exact local safetensors <= 7.0B parameter audit ===")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "audit_params.py")], cwd=ROOT, check=True)
    audit = json.loads((ROOT / "data" / "param_audit_report.json").read_text(encoding="utf-8"))
    assert audit["compliant_le_7B"] is True

    print("\n=== [4/4] Exporting print-ready Technical Report HTML (Ctrl+P -> Save as PDF) ===")
    md_path = ROOT / "docs" / "TECHNICAL_REPORT_AI4I_2026.md"
    html_path = ROOT / "docs" / "TECHNICAL_REPORT_AI4I_2026.html"
    html_path.write_text(md_to_clean_html(md_path.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"  [OK] Exported {html_path}")

    print("\n======================================================================")
    print(f" SUBMISSION READY! Total Inference Params: {audit['total_inference_billions']}B <= 7.0000B (PASS)")
    print(" Next on BTC L40S: docker compose build && docker compose up -d")
    print("======================================================================")


if __name__ == "__main__":
    main()
