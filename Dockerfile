# ==============================================================================
# AI4Industry Challenge 2026 — 100% Offline Docker Image (L40S 48GB, 5.8514B <= 7B)
# Exposes team service + Offline Arena Web UI (Ctrl+V VLM OCR) on port 9011
# ==============================================================================
FROM vllm/vllm-openai:latest

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1 \
    HF_DATASETS_OFFLINE=1 \
    TOKENIZERS_PARALLELISM=false \
    APP_HOST=0.0.0.0 \
    APP_PORT=9011 \
    MODELS_DIR=/app/models \
    DATA_DIR=/app/data \
    VLLM_BASE_URL=http://127.0.0.1:8000/v1 \
    LLM_MODEL_ID=Qwen/Qwen3.5-4B \
    EMBEDDING_MODEL_ID=Qwen/Qwen3-Embedding-0.6B \
    RERANKER_MODEL_ID=Qwen/Qwen3-Reranker-0.6B \
    PYTHONPATH=/app/src

WORKDIR /app

# Install lightweight FastAPI + RAG + Multimodal image dependencies on top of vLLM base image
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir \
    fastapi>=0.115.0 \
    "uvicorn[standard]>=0.32.0" \
    pydantic>=2.9.0 \
    httpx>=0.27.0 \
    "pillow>=10.4.0"

# Copy application source, pre-built offline knowledge base & vector/BM25 indices
COPY src/ /app/src/
COPY scripts/ /app/scripts/
COPY data/processed/ /app/data/processed/
COPY data/index/ /app/data/index/
COPY data/benchmark/sample_10_official.json /app/data/benchmark/sample_10_official.json

# Copy ONLY the exact 3 audited <=7B models (4.6599B + 0.5958B + 0.5958B = 5.8514B <= 7.0B)
COPY models/Qwen__Qwen3.5-4B/ /app/models/Qwen__Qwen3.5-4B/
COPY models/Qwen__Qwen3-Embedding-0.6B/ /app/models/Qwen__Qwen3-Embedding-0.6B/
COPY models/Qwen__Qwen3-Reranker-0.6B/ /app/models/Qwen__Qwen3-Reranker-0.6B/

COPY entrypoint.sh /app/entrypoint.sh

# Ensure Unix LF line endings (safe when built from Windows) + build-time <= 7.0B safetensors audit
RUN sed -i 's/\r$//' /app/entrypoint.sh && \
    chmod +x /app/entrypoint.sh && \
    python3 /app/scripts/audit_params.py \
      --llm "${LLM_MODEL_ID}" \
      --embedding "${EMBEDDING_MODEL_ID}" \
      --reranker "${RERANKER_MODEL_ID}"

EXPOSE 9011

HEALTHCHECK --interval=30s --timeout=10s --start-period=180s --retries=3 \
  CMD curl -sf http://127.0.0.1:9011/health || exit 1

ENTRYPOINT ["/app/entrypoint.sh"]
