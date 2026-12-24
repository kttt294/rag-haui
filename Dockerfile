# ==============================================================================
# DocSolver — Unified Offline-First Multimodal Neuro-Symbolic RAG Image
# Runs internal vLLM (127.0.0.1:8001) + FastAPI/Web UI (:8000) in one container,
# or connects to any external OpenAI-compatible API (Ollama/LM Studio/OpenAI)
# when SKIP_VLLM=true.
# ==============================================================================
FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    VLLM_NO_USAGE_STATS=1 \
    TOKENIZERS_PARALLELISM=false \
    APP_HOST=0.0.0.0 \
    APP_PORT=8000 \
    MODELS_DIR=/app/models \
    DATA_DIR=/app/data \
    LLM_BASE_URL=http://127.0.0.1:8001/v1 \
    LLM_MODEL_ID=Qwen/Qwen3.5-4B \
    EMBEDDING_MODEL_ID=Qwen/Qwen3-Embedding-0.6B \
    RERANKER_MODEL_ID=Qwen/Qwen3-Reranker-0.6B \
    SELF_CONSISTENCY_N=3 \
    ENABLE_ESCALATION=true \
    PYTHONPATH=/app/src

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends build-essential libgomp1 && \
    rm -rf /var/lib/apt/lists/*

COPY pyproject.toml requirements.txt /app/
RUN pip install --no-cache-dir --default-timeout=120 --retries=10 uv && \
    UV_HTTP_TIMEOUT=300 uv pip install --system --no-cache \
      "vllm>=0.8.5" \
      "uvicorn[standard]>=0.32.0" \
      "httpx>=0.27.0"

COPY src/ /app/src/
COPY examples/ /app/examples/
COPY scripts/ /app/scripts/
COPY entrypoint.sh /app/entrypoint.sh

RUN sed -i 's/\r$//' /app/entrypoint.sh && \
    chmod +x /app/entrypoint.sh && \
    bash -n /app/entrypoint.sh && \
    pip install --no-deps --no-build-isolation -e /app && \
    python3 -m compileall -q /app/src/docsolver

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=240s --retries=3 \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=5)" || exit 1

ENTRYPOINT ["/app/entrypoint.sh"]
