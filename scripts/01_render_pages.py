"""Step 1: Render Data-AI4I-Hackathon.pdf pages to high-DPI PNGs with adaptive contrast enhancement.

Automatically detects faded/low-contrast scanned pages (e.g., page 221) and applies
CLAHE + mild unsharp masking so Vietnamese diacritics, subscripts, and math formulas
are crystal clear for VLM OCR.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import fitz
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF = ROOT / "Data-AI4I-Hackathon.pdf"
DEFAULT_OUT = ROOT / "data" / "pages"


def enhance_if_faded(bgr: np.ndarray) -> tuple[np.ndarray, bool, dict]:
    """Check page contrast/ink darkness and enhance faded scans gently."""
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    p1 = float(np.percentile(gray, 1))
    p5 = float(np.percentile(gray, 5))
    p95 = float(np.percentile(gray, 95))
    contrast = p95 - p1

    # Faded pages have light ink (high p1/p5) or compressed dynamic range
    is_faded = (p1 > 55.0) or (p5 > 110.0) or (contrast < 160.0)
    stats = {"p1": round(p1, 1), "p5": round(p5, 1), "p95": round(p95, 1), "enhanced": is_faded}

    if not is_faded:
        return bgr, False, stats

    # Normalize background to white and darken ink via percentile stretch + CLAHE
    lo = max(0.0, p1 - 5.0)
    hi = min(255.0, max(p95, lo + 30.0))
    stretched = np.clip((gray.astype(np.float32) - lo) * (255.0 / (hi - lo)), 0, 255).astype(np.uint8)

    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    cl = clahe.apply(stretched)

    # Mild unsharp mask to crisp Vietnamese diacritics without adding heavy noise
    blur = cv2.GaussianBlur(cl, (0, 0), sigmaX=1.0)
    sharp = cv2.addWeighted(cl, 1.35, blur, -0.35, 0)
    out = cv2.cvtColor(sharp, cv2.COLOR_GRAY2BGR)
    return out, True, stats


def render_pdf(pdf_path: Path, out_dir: Path, dpi: int = 220, start_page: int = 1, end_page: int | None = None) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf_path)
    total = len(doc)
    end = min(end_page or total, total)
    manifest = []
    enhanced_count = 0

    for page_num in range(start_page, end + 1):
        page = doc[page_num - 1]
        pix = page.get_pixmap(dpi=dpi, colorspace=fitz.csRGB)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
        bgr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)

        processed, was_enhanced, stats = enhance_if_faded(bgr)
        if was_enhanced:
            enhanced_count += 1

        out_file = out_dir / f"page_{page_num:03d}.png"
        # PNG compression=3 is fast and lossless
        cv2.imwrite(str(out_file), processed, [cv2.IMWRITE_PNG_COMPRESSION, 3])
        manifest.append(
            {
                "pdf_page": page_num,
                "image_path": str(out_file.relative_to(ROOT)).replace("\\", "/"),
                "width": int(processed.shape[1]),
                "height": int(processed.shape[0]),
                **stats,
            }
        )
        if page_num % 50 == 0 or page_num == end:
            print(f"Rendered {page_num}/{end} pages (enhanced faded: {enhanced_count})")

    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Done! {len(manifest)} pages saved to {out_dir} (enhanced={enhanced_count}).")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render scanned PDF pages for VLM OCR.")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--dpi", type=int, default=220, help="Render DPI (200-300 recommended)")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=None)
    args = parser.parse_args()
    render_pdf(args.pdf, args.out, dpi=args.dpi, start_page=args.start, end_page=args.end)


if __name__ == "__main__":
    main()
