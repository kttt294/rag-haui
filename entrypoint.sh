#!/usr/bin/env bash
set -euo pipefail

echo "=================================================================="
echo " AI4Industry Challenge 2026 — Offline RAG Server (Port ${APP_PORT:-9011})"
echo "=================================================================="

echo "[1/2] Running mandatory <= 7.0B local safetensors parameter audit..."
python3 /app/scripts/audit_params.py \
  --llm "${LLM_MODEL_ID}" \
  --embedding "${EMBEDDING_MODEL_ID}" \
  --reranker "${RERANKER_MODEL_ID}"

echo "[2/2] Starting FastAPI + Offline Arena UI (Ctrl+V VLM OCR) on 0.0.0.0:${APP_PORT:-9011}..."
exec uvicorn ai4i_rag.server:app \
  --host "${APP_HOST:-0.0.0.0}" \
  --port "${APP_PORT:-9011}" \
  --log-level info
