# ==============================================================================
# AI4Industry Challenge 2026 — Unified Single-Service Offline Image (5.8514B <= 7B)
# Base: python:3.11-slim + vllm==0.35.0 (exact runtime stack verified over 1,000
# live screenshots on NVIDIA L40S 48GB — compact, zero duplicate PyTorch/CUDA).
# Bundles internal vLLM (127.0.0.1:8000) + FastAPI RAG + Arena UI + 3 audited
# <=7B models + offline indices into 1 single image & 1 single Compose service
# exposing ONLY port 9011.
# ==============================================================================
FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1 \
    HF_DATASETS_OFFLINE=1 \
    VLLM_NO_USAGE_STATS=1 \
    TOKENIZERS_PARALLELISM=false \
    APP_HOST=0.0.0.0 \
    APP_PORT=9011 \
    MODELS_DIR=/app/models \
    DATA_DIR=/app/data \
    VLLM_BASE_URL=http://127.0.0.1:8000/v1 \
    LLM_MODEL_ID=Qwen/Qwen3.5-4B \
    EMBEDDING_MODEL_ID=Qwen/Qwen3-Embedding-0.6B \
    RERANKER_MODEL_ID=Qwen/Qwen3-Reranker-0.6B \
    SELF_CONSISTENCY_N=3 \
    ENABLE_ESCALATION=true \
    PYTHONPATH=/app/src

WORKDIR /app

# Minimal runtime/compiler deps required by vLLM on L40S (same as verified L40S run)
RUN apt-get update && \
    apt-get install -y --no-install-recommends build-essential libgomp1 && \
    rm -rf /var/lib/apt/lists/*

# Install unified vLLM 0.35.0 via uv (fast parallel downloads, single clean PyTorch/CUDA)
# vllm==0.35.0 bundles matching torch==2.14.0, transformers, fastapi, pillow, numpy, safetensors, sentencepiece
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --default-timeout=120 --retries=10 uv && \
    UV_HTTP_TIMEOUT=300 uv pip install --system --no-cache \
      "vllm==0.35.0" \
      "uvicorn[standard]>=0.32.0" \
      "httpx>=0.27.0"

# Copy ONLY the exact 3 audited <=7B models FIRST so code edits reuse the model layer cache!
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

# Enforce Unix LF endings + compile bytecode + verify vllm CLI & imports + build-time <= 7.0B audit
RUN sed -i 's/\r$//' /app/entrypoint.sh && \
    chmod +x /app/entrypoint.sh && \
    bash -n /app/entrypoint.sh && \
    which vllm && \
    python3 -m compileall -q /app/src/ai4i_rag && \
    SKIP_NEURAL_LOAD=true python3 -c "import torch, transformers, vllm, fastapi, uvicorn, httpx, PIL, numpy, safetensors, ai4i_rag.server; print('BUILD CHECK OK | vllm:', vllm.__version__, '| torch:', torch.__version__, '| TF:', transformers.__version__)" && \
    python3 /app/scripts/audit_params.py \
      --llm "${LLM_MODEL_ID}" \
      --embedding "${EMBEDDING_MODEL_ID}" \
      --reranker "${RERANKER_MODEL_ID}"

EXPOSE 9011

HEALTHCHECK --interval=30s --timeout=10s --start-period=240s --retries=3 \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:9011/health', timeout=5)" || exit 1

ENTRYPOINT ["/app/entrypoint.sh"]
