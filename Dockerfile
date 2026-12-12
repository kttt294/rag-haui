# ==============================================================================
# AI4Industry Challenge 2026 — Ultra-Light Offline RAG Image (5.8514B <= 7B)
# Base: python:3.11-slim (~150 MB) — pairs with official vllm/vllm-openai:latest
# in docker-compose.yml so BTC runs 100% offline with 1 command on port 9011.
# ==============================================================================
FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1 \
    HF_DATASETS_OFFLINE=1 \
    TOKENIZERS_PARALLELISM=false \
    APP_HOST=0.0.0.0 \
    APP_PORT=9011 \
    MODELS_DIR=/app/models \
    DATA_DIR=/app/data \
    VLLM_BASE_URL=http://vllm:8000/v1 \
    LLM_MODEL_ID=Qwen/Qwen3.5-4B \
    EMBEDDING_MODEL_ID=Qwen/Qwen3-Embedding-0.6B \
    RERANKER_MODEL_ID=Qwen/Qwen3-Reranker-0.6B \
    PYTHONPATH=/app/src

WORKDIR /app

# Install PyTorch CUDA 12.4 (for BF16 Embedding + Reranker on L40S) + FastAPI RAG stack
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cu124 torch && \
    pip install --no-cache-dir \
      "fastapi>=0.115.0" \
      "uvicorn[standard]>=0.32.0" \
      "pydantic>=2.9.0" \
      "httpx>=0.27.0" \
      "numpy>=1.26.0" \
      "pillow>=10.4.0" \
      "transformers>=4.51.0" \
      "accelerate>=1.0.0" \
      "safetensors>=0.4.5" \
      "sentencepiece>=0.2.0" \
      "huggingface-hub>=0.27.0"

# Copy ONLY the exact 3 audited <=7B models FIRST so code edits reuse the 12GB model layer cache!
COPY models/Qwen__Qwen3.5-4B/ /app/models/Qwen__Qwen3.5-4B/
COPY models/Qwen__Qwen3-Embedding-0.6B/ /app/models/Qwen__Qwen3-Embedding-0.6B/
COPY models/Qwen__Qwen3-Reranker-0.6B/ /app/models/Qwen__Qwen3-Reranker-0.6B/

# Copy pre-built offline knowledge base & vector/BM25 indices
COPY data/processed/ /app/data/processed/
COPY data/index/ /app/data/index/
COPY data/benchmark/sample_10_official.json /app/data/benchmark/sample_10_official.json

# Copy application source & scripts LAST for instant code-only rebuilds
COPY src/ /app/src/
COPY scripts/ /app/scripts/

COPY entrypoint.sh /app/entrypoint.sh

# Enforce Unix LF endings + verify imports + build-time <= 7.0B safetensors audit
RUN sed -i 's/\r$//' /app/entrypoint.sh && \
    chmod +x /app/entrypoint.sh && \
    python3 -c "import torch, transformers, fastapi, PIL, ai4i_rag.server; print('BUILD CHECK OK | torch:', torch.__version__, '| TF:', transformers.__version__)" && \
    python3 /app/scripts/audit_params.py \
      --llm "${LLM_MODEL_ID}" \
      --embedding "${EMBEDDING_MODEL_ID}" \
      --reranker "${RERANKER_MODEL_ID}"

EXPOSE 9011

HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:9011/health', timeout=5)" || exit 1

ENTRYPOINT ["/app/entrypoint.sh"]
