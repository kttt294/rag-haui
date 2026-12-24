# DocSolver

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Single_Container-2496ED.svg)](Dockerfile)

**DocSolver** is an **offline-first, multimodal Neuro-Symbolic RAG engine** designed for technical documentation, engineering textbooks, equations, diagrams, and high-stakes QA / exam solving.

Instead of relying solely on a monolithic LLM's parametric memory, DocSolver combines a **compact <= 6B neural stack** (`Qwen3.5-4B` VLM + `Qwen3-Embedding-0.6B` + `Qwen3-Reranker-0.6B`) with **zero-parameter symbolic tools** (technical-code-aware BM25, AST-isolated Python Math Sandbox, and pluggable deterministic verifiers) — achieving **low-latency (~1.4s–2.7s)**, citation-grounded, and mathematically verified answers.

---

## Key Features

- **5-Stage Hybrid Retrieval (`retriever.py`, `bm25.py`):**
  - Explicit figure/table/section ID boosting (`Table X.Y`, `Figure X.Y`), option-aware query expansion, zero-dependency technical BM25 (preserving tokens like `RS-485`, `10BASE-T`, `CSMA/CD`), dense vector search + Reciprocal Rank Fusion (RRF), cross-encoder reranking, and adaptive Parent–Child section expansion with Markdown table column annotation.
- **Neuro-Symbolic Verification & Isolated Python Sandbox (`sandbox.py`, `plugins/`):**
  - Routes numerical/formula questions through a **Program-of-Thought** pipeline that executes parallel LLM-generated Python scripts inside an **AST-validated, subprocess-isolated sandbox** with hard OS-level `SIGKILL` timeouts (blocking `os`, `sys`, `open`, `socket`, etc.).
  - Supports custom 0-parameter deterministic domain verifiers via `@register_symbolic_plugin(...)`.
- **Multimodal Visual-RAG & Native VLM OCR (`llm_client.py`):**
  - Client-side `1280px` JPEG optimization + native VLM OCR + direct original-image attachment to the solver whenever diagrams, charts, or timing waveforms are present.
- **Multi-Mode Adaptive Solver (`solver.py`):**
  - Supports **Open QA** (free-form grounded answers with citations), **Single Choice**, **Multiple Choice** (decomposed per-option verification + parallel holistic cross-check + targeted Deep Thinking arbitration), and **True / False** (claim-falsification prompt + automatic fallback).
  - **Self-Consistency Voting + Adaptive Escalation:** Fast batched Pass 1 via `vLLM` Prefix Caching (`75%+` KV cache hit rate); escalates to expanded context + Deep Thinking Pass 2 only when Pass 1 votes disagree.
- **Flexible Deployment:**
  - Runs 100% offline in a **single Docker container** (internal `vLLM` + FastAPI + Web UI), or connects to any OpenAI-compatible backend (**Ollama**, **LM Studio**, **vLLM**, or **OpenAI API**) on a CPU laptop.

---

## System Architecture

```mermaid
flowchart TD
    A["User Input (Text or Diagram Screenshot)"] --> B{"Image or Text?"}
    B -- "Image" --> C["Client Resize 1280px JPEG & VLM OCR"]
    C --> D["Question Parser & Intent Analyzer (parser.py)"]
    B -- "Text" --> D

    D --> E["5-Stage Hybrid Retriever (retriever.py) - Technical BM25 + Dense + RRF + Reranker + Parent Expansion"]
    E --> F["Adaptive Neuro-Symbolic Solver (solver.py)"]

    F --> G1["Open QA: Grounded synthesis + Citations"]
    F --> G2["MCQ & True/False: Parallel Self-Consistency Voting"]
    F --> G3["Multi-Choice: Per-Option Verification + Holistic Cross-Check"]
    F --> G4["Calculation: Symbolic Plugins + AST Python Sandbox (SIGKILL)"]

    G2 --> H{"Pass 1 Consensus >= Threshold?"}
    G3 --> H
    G4 --> H

    H -- "Yes" --> I["Verified Answer + Reasoning + Sandbox Output + Citations"]
    H -- "No (Disagreement)" --> J["Pass 2 Escalation: Wide Context + Deep Thinking"]
    J --> I
```

---

## Quick Start

### Option 1: Local Laptop (CPU / Ollama / OpenAI-Compatible API)

```bash
# 1. Clone and install
git clone https://github.com/kttt294/rag-haui.git docsolver
cd docsolver
pip install -e ".[dev]"

# 2. Ingest the included open-source sample corpus (or your own .md/.txt/.pdf folder)
docsolver ingest examples/sample_corpus

# 3. Point to your LLM backend (e.g. Ollama, LM Studio, vLLM, or OpenAI)
export SKIP_NEURAL_LOAD=true
export LLM_BASE_URL=http://127.0.0.1:11434/v1
export LLM_MODEL_ID=qwen2.5:7b

# 4. Launch FastAPI + Web UI on http://localhost:8000
docsolver serve
```

### Option 2: Single-Container Offline GPU Stack (`vLLM` + FastAPI)

```bash
cp .env.example .env
# Place local model weights in ./models (optional for 100% offline mode)
docker compose up --build -d
```

Open **http://localhost:8000** for the Web UI, or **http://localhost:8000/docs** for interactive OpenAPI documentation.

---

## Extending with Custom Symbolic Plugins

Register zero-parameter deterministic calculators for your own domain (physics, finance, electronics, networking) without modifying core solver logic:

```python
from docsolver.parser import ParsedQuestion
from docsolver.plugins import SymbolicPluginOutput, register_symbolic_plugin

@register_symbolic_plugin("ohms_law")
def verify_ohms_law(pq: ParsedQuestion) -> SymbolicPluginOutput | None:
    if "ohm" not in pq.question.lower():
        return None
    return SymbolicPluginOutput(
        report="[Symbolic Check] Verified using V = I * R",
        code_preview="V = I * R",
        stdout_preview="V=12.0V",
        skip_codegen=False,
    )
```

---

## API Overview

| Endpoint | Method | Description |
|---|---|---|
| `/` | `GET` | Interactive Web UI (Open QA, MCQ, Diagram OCR, Sandbox Viewer, Citations) |
| `/health` | `GET` | Backend status, loaded models, indexed chunks/sections |
| `/api/ask` | `POST` | Run full Hybrid Retrieval + Neuro-Symbolic Solver (returns answer, explanation, citations, sandbox code/output) |
| `/api/ocr` | `POST` | Run VLM OCR on a Base64 image |
| `/api/progress/{request_id}` | `GET` | Poll live stage progress for an active request |
| `/api/cancel/{request_id}` | `POST` | Cancel an in-flight solver task and free GPU resources immediately |

---

## Testing

```bash
pytest -v
```

---

## Project Origin

Originally engineered as a compact **<= 7B** 100% offline multimodal RAG system (`5.85B` total inference parameters, `1.4s–2.7s` median latency on NVIDIA L40S) for the **AI4Industry Challenge 2026**, then generalized and refactored into **DocSolver** as a modular, domain-agnostic open-source engine.

## License

Licensed under the [Apache License 2.0](LICENSE).
