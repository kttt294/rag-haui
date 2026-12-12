# ==============================================================================
# AI4Industry Challenge 2026 — 100% Offline Docker Image (L40S 48GB, <= 7B)
# Exposes team service + Arena Web UI on BTC-assigned port 9011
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

# Copy application source, pre-built offline index/artifacts, and pre-downloaded <=7B models
COPY src/ /app/src/
COPY scripts/ /app/scripts/
COPY data/processed/ /app/data/processed/
COPY data/index/ /app/data/index/
COPY data/benchmark/sample_10_official.json /app/data/benchmark/sample_10_official.json
COPY models/ /app/models/
COPY entrypoint.sh /app/entrypoint.sh

RUN chmod +x /app/entrypoint.sh

EXPOSE 9011

ENTRYPOINT ["/app/entrypoint.sh"]
