"""Central configuration for DocSolver (Offline-first Multimodal Neuro-Symbolic RAG)."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass
class Settings:
    # Server
    app_host: str = field(default_factory=lambda: os.getenv("APP_HOST", "0.0.0.0"))
    app_port: int = field(default_factory=lambda: int(os.getenv("APP_PORT", "8000")))

    # Paths
    data_dir: Path = field(
        default_factory=lambda: Path(os.getenv("DATA_DIR", str(PROJECT_ROOT / "data")))
    )
    models_dir: Path = field(
        default_factory=lambda: Path(os.getenv("MODELS_DIR", str(PROJECT_ROOT / "models")))
    )
    domain_config_path: str = field(
        default_factory=lambda: os.getenv("DOCSOLVER_DOMAIN_CONFIG", "")
    )

    # Model IDs / local paths (Default compact <= 6B offline stack, all Apache 2.0)
    llm_model_id: str = field(
        default_factory=lambda: os.getenv("LLM_MODEL_ID", "Qwen/Qwen3.5-4B")
    )
    embedding_model_id: str = field(
        default_factory=lambda: os.getenv("EMBEDDING_MODEL_ID", "Qwen/Qwen3-Embedding-0.6B")
    )
    reranker_model_id: str = field(
        default_factory=lambda: os.getenv("RERANKER_MODEL_ID", "Qwen/Qwen3-Reranker-0.6B")
    )
    max_total_params: int = 7_000_000_000

    # OpenAI-compatible inference backend (works with vLLM, Ollama, LM Studio, or cloud OpenAI APIs)
    vllm_base_url: str = field(
        default_factory=lambda: os.getenv(
            "LLM_BASE_URL", os.getenv("VLLM_BASE_URL", "http://127.0.0.1:8001/v1")
        )
    )
    vllm_api_key: str = field(
        default_factory=lambda: os.getenv(
            "LLM_API_KEY", os.getenv("VLLM_API_KEY", "local-offline-key")
        )
    )

    # Retrieval hyperparameters (Pass 1 fast & sharp, Pass 2 wide escalation)
    bm25_top_k: int = field(default_factory=lambda: int(os.getenv("BM25_TOP_K", "20")))
    dense_top_k: int = field(default_factory=lambda: int(os.getenv("DENSE_TOP_K", "20")))
    rerank_top_k: int = field(default_factory=lambda: int(os.getenv("RERANK_TOP_K", "6")))
    escalated_rerank_top_k: int = field(
        default_factory=lambda: int(os.getenv("ESCALATED_RERANK_TOP_K", "16"))
    )
    max_context_chars: int = field(
        default_factory=lambda: int(os.getenv("MAX_CONTEXT_CHARS", "16000"))
    )
    use_dense_retrieval: bool = field(
        default_factory=lambda: os.getenv("USE_DENSE_RETRIEVAL", "true").lower() == "true"
    )
    use_reranker: bool = field(
        default_factory=lambda: os.getenv("USE_RERANKER", "true").lower() == "true"
    )

    # Test-Time Compute & Time Budget
    self_consistency_n: int = field(
        default_factory=lambda: int(os.getenv("SELF_CONSISTENCY_N", "3"))
    )
    enable_escalation: bool = field(
        default_factory=lambda: os.getenv("ENABLE_ESCALATION", "true").lower() == "true"
    )
    consensus_threshold: float = field(
        default_factory=lambda: float(os.getenv("CONSENSUS_THRESHOLD", "0.65"))
    )
    max_time_budget_sec: float = field(
        default_factory=lambda: float(os.getenv("MAX_TIME_BUDGET_SEC", "75.0"))
    )
    llm_temperature: float = field(
        default_factory=lambda: float(os.getenv("LLM_TEMPERATURE", "0.6"))
    )
    llm_top_p: float = field(default_factory=lambda: float(os.getenv("LLM_TOP_P", "0.95")))
    llm_max_tokens: int = field(
        default_factory=lambda: int(os.getenv("LLM_MAX_TOKENS", "3072"))
    )

    # Device for local embedding/reranker
    device: str = field(default_factory=lambda: os.getenv("EMBED_DEVICE", "auto"))

    def resolve_model_path(self, model_id: str) -> str:
        """Prefer local pre-downloaded model directory for offline execution."""
        safe_name = model_id.replace("/", "__")
        candidates = [
            Path(model_id),
            self.models_dir / safe_name,
            self.models_dir / model_id.split("/")[-1],
        ]
        for cand in candidates:
            if cand.exists() and cand.is_dir():
                return str(cand)
        return model_id

    @property
    def processed_dir(self) -> Path:
        return self.data_dir / "processed"

    @property
    def index_dir(self) -> Path:
        return self.data_dir / "index"


settings = Settings()
