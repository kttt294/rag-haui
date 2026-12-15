#!/usr/bin/env bash
set -euo pipefail

echo "=================================================================="
echo " AI4Industry Challenge 2026 — Unified Offline RAG (Port ${APP_PORT:-9011})"
echo " Single-Service Container: vLLM (127.0.0.1:8000) + RAG UI (:${APP_PORT:-9011})"
echo "=================================================================="

echo "[1/3] Running mandatory <= 7.0B local safetensors parameter audit..."
python3 /app/scripts/audit_params.py \
  --llm "${LLM_MODEL_ID}" \
  --embedding "${EMBEDDING_MODEL_ID}" \
  --reranker "${RERANKER_MODEL_ID}"

VLLM_PID=""
UVICORN_PID=""

cleanup() {
  echo "[Shutdown] Stopping RAG server and internal vLLM..."
  if [ -n "${UVICORN_PID}" ] && kill -0 "${UVICORN_PID}" 2>/dev/null; then
    kill -TERM "${UVICORN_PID}" 2>/dev/null || true
  fi
  if [ -n "${VLLM_PID}" ] && kill -0 "${VLLM_PID}" 2>/dev/null; then
    kill -TERM "${VLLM_PID}" 2>/dev/null || true
  fi
  wait 2>/dev/null || true
}
trap cleanup INT TERM EXIT

if [ "${SKIP_VLLM:-false}" != "true" ]; then
  echo "[2/3] Starting internal offline vLLM (Qwen/Qwen3.5-4B BF16, loopback 127.0.0.1:8000)..."
  vllm serve /app/models/Qwen__Qwen3.5-4B \
    --served-model-name "${LLM_MODEL_ID:-Qwen/Qwen3.5-4B}" \
    --host 127.0.0.1 \
    --port 8000 \
    --dtype bfloat16 \
    --gpu-memory-utilization "${VLLM_GPU_MEM_UTIL:-0.72}" \
    --max-model-len 32768 \
    --enable-prefix-caching \
    --reasoning-parser qwen3 \
    --limit-mm-per-prompt '{"image": 1}' \
    --mm-processor-cache-type shm \
    --trust-remote-code &
  VLLM_PID=$!

  echo "      Waiting for internal vLLM to become ready on 127.0.0.1:8000..."
  READY=0
  for i in $(seq 1 240); do
    if ! kill -0 "${VLLM_PID}" 2>/dev/null; then
      echo "[ERROR] Internal vLLM exited prematurely!" >&2
      exit 1
    fi
    if python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)" 2>/dev/null; then
      echo "      Internal vLLM is READY (${i}x2s)."
      READY=1
      break
    fi
    sleep 2
  done
  if [ "${READY}" -ne 1 ]; then
    echo "[ERROR] Timed out waiting for internal vLLM on 127.0.0.1:8000!" >&2
    exit 1
  fi
else
  echo "[2/3] SKIP_VLLM=true — skipping internal vLLM startup."
fi

echo "[3/3] Starting FastAPI + Offline Arena UI on 0.0.0.0:${APP_PORT:-9011}..."
uvicorn ai4i_rag.server:app \
  --host "${APP_HOST:-0.0.0.0}" \
  --port "${APP_PORT:-9011}" \
  --log-level info &
UVICORN_PID=$!

if [ -n "${VLLM_PID}" ]; then
  wait -n "${VLLM_PID}" "${UVICORN_PID}"
else
  wait "${UVICORN_PID}"
fi
