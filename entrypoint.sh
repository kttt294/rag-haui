#!/usr/bin/env bash
set -euo pipefail

echo "=================================================================="
echo " DocSolver — Offline Multimodal Neuro-Symbolic RAG (Port ${APP_PORT:-8000})"
echo "=================================================================="

VLLM_PID=""
UVICORN_PID=""

cleanup() {
  echo "[Shutdown] Stopping DocSolver server and internal vLLM..."
  if [ -n "${UVICORN_PID}" ] && kill -0 "${UVICORN_PID}" 2>/dev/null; then
    kill -TERM "${UVICORN_PID}" 2>/dev/null || true
  fi
  if [ -n "${VLLM_PID}" ] && kill -0 "${VLLM_PID}" 2>/dev/null; then
    kill -TERM "${VLLM_PID}" 2>/dev/null || true
  fi
  wait 2>/dev/null || true
}
trap cleanup INT TERM EXIT

# Auto-ingest built-in sample corpus if no user corpus is present yet
if [ ! -f "${DATA_DIR:-/app/data}/processed/chunks.jsonl" ] && [ -d "/app/examples/sample_corpus" ]; then
  echo "[Init] No indexed corpus found — ingesting built-in sample_corpus..."
  python3 -m docsolver.cli ingest /app/examples/sample_corpus --data-dir "${DATA_DIR:-/app/data}"
fi

if [ "${SKIP_VLLM:-false}" != "true" ]; then
  LOCAL_MODEL_DIR="${MODELS_DIR:-/app/models}/$(echo "${LLM_MODEL_ID:-Qwen/Qwen3.5-4B}" | sed 's/\//__/g')"
  MODEL_TARGET="${LLM_MODEL_ID:-Qwen/Qwen3.5-4B}"
  if [ -d "${LOCAL_MODEL_DIR}" ]; then
    MODEL_TARGET="${LOCAL_MODEL_DIR}"
  fi

  echo "[1/2] Starting internal vLLM (${MODEL_TARGET} on 127.0.0.1:8001)..."
  vllm serve "${MODEL_TARGET}" \
    --served-model-name "${LLM_MODEL_ID:-Qwen/Qwen3.5-4B}" \
    --host 127.0.0.1 \
    --port 8001 \
    --dtype bfloat16 \
    --gpu-memory-utilization "${VLLM_GPU_MEM_UTIL:-0.72}" \
    --max-model-len "${VLLM_MAX_MODEL_LEN:-32768}" \
    --enable-prefix-caching \
    --reasoning-parser qwen3 \
    --limit-mm-per-prompt '{"image": 1}' \
    --mm-processor-cache-type shm \
    --trust-remote-code &
  VLLM_PID=$!

  echo "      Waiting for internal vLLM on 127.0.0.1:8001..."
  READY=0
  for i in $(seq 1 240); do
    if ! kill -0 "${VLLM_PID}" 2>/dev/null; then
      echo "[ERROR] Internal vLLM exited prematurely!" >&2
      exit 1
    fi
    if python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8001/health', timeout=2)" 2>/dev/null; then
      echo "      Internal vLLM is READY (${i}x2s)."
      READY=1
      break
    fi
    sleep 2
  done
  if [ "${READY}" -ne 1 ]; then
    echo "[ERROR] Timed out waiting for internal vLLM!" >&2
    exit 1
  fi
else
  echo "[1/2] SKIP_VLLM=true — connecting to external LLM endpoint (${LLM_BASE_URL:-http://127.0.0.1:8001/v1})."
fi

echo "[2/2] Starting DocSolver FastAPI + Web UI on 0.0.0.0:${APP_PORT:-8000}..."
uvicorn docsolver.server:app \
  --host "${APP_HOST:-0.0.0.0}" \
  --port "${APP_PORT:-8000}" \
  --log-level info &
UVICORN_PID=$!

if [ -n "${VLLM_PID}" ]; then
  wait -n "${VLLM_PID}" "${UVICORN_PID}"
else
  wait "${UVICORN_PID}"
fi
