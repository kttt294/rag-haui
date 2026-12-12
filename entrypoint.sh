#!/usr/bin/env bash
set -euo pipefail

echo "=================================================================="
echo " AI4Industry Challenge 2026 — Offline RAG Launcher (Port ${APP_PORT:-9011})"
echo "=================================================================="

# Resolve local pre-downloaded LLM path for 100% offline vLLM startup
SAFE_LLM_NAME="${LLM_MODEL_ID//\//__}"
if [ -d "${MODELS_DIR}/${SAFE_LLM_NAME}" ]; then
  LLM_PATH="${MODELS_DIR}/${SAFE_LLM_NAME}"
else
  LLM_PATH="${LLM_MODEL_ID}"
fi

echo "[1/3] Running mandatory <= 7.0B parameter audit..."
python3 /app/scripts/audit_params.py \
  --llm "${LLM_MODEL_ID}" \
  --embedding "${EMBEDDING_MODEL_ID}" \
  --reranker "${RERANKER_MODEL_ID}"

echo "[2/3] Starting offline vLLM BF16 server on internal port 8000 (${LLM_PATH})..."
# On L40S 48GB: reserve 72% VRAM for vLLM BF16 + huge KV cache + native VLM OCR, leaving ~13GB for Embedding+Reranker BF16
python3 -m vllm.entrypoints.openai.api_server \
  --model "${LLM_PATH}" \
  --served-model-name "${LLM_MODEL_ID}" \
  --host 127.0.0.1 \
  --port 8000 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.72 \
  --max-model-len 32768 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --limit-mm-per-prompt '{"image": 1}' \
  --mm-processor-cache-type shm \
  --trust-remote-code &

VLLM_PID=$!

# Wait for vLLM readiness (up to 180s)
echo "Waiting for internal vLLM server..."
for i in $(seq 1 90); do
  if curl -sf http://127.0.0.1:8000/v1/models >/dev/null 2>&1; then
    echo "vLLM is READY!"
    break
  fi
  if ! kill -0 "${VLLM_PID}" 2>/dev/null; then
    echo "ERROR: vLLM exited prematurely!"
    exit 1
  fi
  sleep 2
done

echo "[3/3] Starting FastAPI + Offline Arena UI on 0.0.0.0:${APP_PORT:-9011}..."
exec uvicorn ai4i_rag.server:app \
  --host "${APP_HOST:-0.0.0.0}" \
  --port "${APP_PORT:-9011}" \
  --log-level info
