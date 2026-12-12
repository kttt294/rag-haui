#!/usr/bin/env bash
# ==============================================================================
# One-command Open-Source VLM OCR (>7B allowed in Preprocess!) on L40S 48GB GPU
# Zero API cost, zero copyright/recitation blocks, ~5-8 minutes for all 271 pages.
# ==============================================================================
set -euo pipefail

# Recommended on L40S 48GB:
#   - Qwen/Qwen2.5-VL-72B-Instruct-AWQ  (best quality, fits 48GB in AWQ 4-bit)
#   - Qwen/Qwen2.5-VL-32B-Instruct-AWQ  (very fast + high accuracy)
#   - Qwen/Qwen2.5-VL-7B-Instruct       (ultra fast BF16, ~3 minutes for 271 pages)
OCR_VLM="${OCR_VLM:-Qwen/Qwen2.5-VL-32B-Instruct-AWQ}"

echo "[1/3] Ensuring all 271 PDF pages are rendered & contrast-enhanced..."
if [ ! -f data/pages/page_271.png ]; then
  python3 scripts/01_render_pages.py --dpi 220
fi

echo "[2/3] Starting temporary vLLM VLM server (${OCR_VLM}) on localhost:8001..."
python3 -m vllm.entrypoints.openai.api_server \
  --model "${OCR_VLM}" \
  --host 127.0.0.1 \
  --port 8001 \
  --max-model-len 8192 \
  --limit-mm-per-prompt '{"image": 1}' \
  --trust-remote-code &

VLLM_PID=$!
trap 'kill ${VLLM_PID} 2>/dev/null || true' EXIT

for i in $(seq 1 120); do
  if curl -sf http://127.0.0.1:8001/v1/models >/dev/null 2>&1; then
    echo "VLM OCR server READY!"
    break
  fi
  sleep 2
done

echo "[3/3] Running async OCR over all 271 pages -> data/ocr_raw/..."
python3 scripts/02_ocr_vlm.py \
  --backend openai_compat \
  --base-url http://127.0.0.1:8001/v1 \
  --model "${OCR_VLM}" \
  --concurrency 8

echo "OCR COMPLETE! Next step: python3 scripts/03_postprocess_knowledge.py --enrich ..."
