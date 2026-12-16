"""FastAPI Server + 100% Offline Arena Web UI on BTC-assigned port 9011."""

from __future__ import annotations

import asyncio
import json
import os
from contextlib import asynccontextmanager
from dataclasses import asdict
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, Field

from .config import settings
from .llm_client import LocalVLLMClient
from .retriever import HybridRetriever
from .solver import AdaptiveRAGSolver

STATIC_DIR = Path(__file__).resolve().parent / "static"


class AskRequest(BaseModel):
    raw_text: str | None = Field(
        default=None,
        description="Full raw question text (e.g. 'Câu 1. (Chọn 1 đáp án) ...\\nA. ...\\nB. ...')",
    )
    question: str | None = Field(default=None, description="Structured question stem")
    options: dict[str, str] | None = Field(default=None, description="Structured options map {'A': '...', 'B': '...'}")
    question_type: str | None = Field(
        default=None,
        description="Optional override: single_choice | multi_choice | true_false",
    )
    image_base64: str | None = Field(
        default=None,
        description="Optional original question image for true Multimodal Visual-RAG when diagram/chart is present",
    )
    mime_type: str = Field(default="image/png")
    request_id: str | None = Field(default=None, description="Optional client request ID for live progress polling")


class OCRRequest(BaseModel):
    image_base64: str = Field(description="Base64 image or data:image/... URL from clipboard/camera")
    mime_type: str = Field(default="image/png")
    auto_solve: bool = Field(default=False, description="If true, immediately solve after OCR")


class AppState:
    retriever: HybridRetriever | None = None
    llm: LocalVLLMClient | None = None
    solver: AdaptiveRAGSolver | None = None
    progress: dict[str, dict[str, Any]] = {}
    active_tasks: dict[str, asyncio.Task[Any]] = {}


state = AppState()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    load_neural = os.getenv("SKIP_NEURAL_LOAD", "false").lower() != "true"
    state.retriever = HybridRetriever(settings)
    state.retriever.load(load_neural=load_neural)
    state.llm = LocalVLLMClient(settings)
    state.solver = AdaptiveRAGSolver(settings, state.retriever, state.llm)
    yield
    if state.llm:
        await state.llm.close()


app = FastAPI(
    title="AI4Industry Challenge 2026 — Offline RAG System (<= 7B)",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", response_class=HTMLResponse)
async def index_page() -> HTMLResponse:
    html_file = STATIC_DIR / "index.html"
    if not html_file.exists():
        return HTMLResponse("<h1>AI4Industry RAG Server (Port 9011)</h1>")
    return HTMLResponse(html_file.read_text(encoding="utf-8"))


@app.get("/health")
async def health() -> dict[str, Any]:
    vllm_ok, vllm_msg = (False, "uninitialized")
    if state.llm:
        vllm_ok, vllm_msg = await state.llm.health_check()

    audit_path = settings.data_dir / "param_audit_report.json"
    param_audit = json.loads(audit_path.read_text(encoding="utf-8")) if audit_path.exists() else None

    kb_chunks = len(state.retriever.chunks) if state.retriever else 0
    kb_dense = bool(state.retriever and state.retriever.dense_matrix is not None)
    kb_reranker = bool(state.retriever and state.retriever.reranker is not None)
    kb_specs = len(state.retriever.spec_tables) if state.retriever else 0
    kb_formulas = len(state.retriever.formula_bank) if state.retriever else 0
    param_ok = bool(param_audit.get("compliant", True)) if isinstance(param_audit, dict) else True
    system_ready = bool(
        vllm_ok and kb_dense and kb_reranker and kb_chunks >= 800 and kb_specs >= 30 and kb_formulas >= 30 and param_ok
    )

    return {
        "status": "ok" if (state.retriever and state.retriever.loaded) else "starting",
        "code_version": "v11.1",
        "port": settings.app_port,
        "vllm_ready": vllm_ok,
        "system_ready": system_ready,
        "vllm_detail": vllm_msg,
        "models": {
            "llm": settings.llm_model_id,
            "embedding": settings.embedding_model_id,
            "reranker": settings.reranker_model_id,
        },
        "knowledge_base": {
            "sections": len(state.retriever.sections) if state.retriever else 0,
            "chunks": kb_chunks,
            "dense_ready": kb_dense,
            "reranker_ready": kb_reranker,
            "spec_tables": kb_specs,
            "formula_bank": kb_formulas,
        },
        "param_audit": param_audit,
    }


@app.get("/api/samples")
async def get_samples() -> JSONResponse:
    sample_path = settings.benchmark_dir / "sample_10_official.json"
    if not sample_path.exists():
        return JSONResponse([])
    return JSONResponse(json.loads(sample_path.read_text(encoding="utf-8")))


@app.get("/api/progress/{request_id}")
async def get_progress(request_id: str) -> dict[str, Any]:
    return state.progress.get(
        request_id,
        {"stage": "queued", "pct": 10, "fast_track": False, "bell_ready": False, "label": "Đang khởi tạo..."},
    )


@app.post("/api/cancel/{request_id}")
async def cancel_request(request_id: str) -> dict[str, Any]:
    task = state.active_tasks.pop(request_id, None)
    cancelled = False
    if task and not task.done():
        task.cancel()
        cancelled = True
    state.progress[request_id] = {
        "stage": "cancelled",
        "pct": 0,
        "fast_track": False,
        "bell_ready": False,
        "label": "Đã hủy.",
    }
    return {"request_id": request_id, "cancelled": cancelled}


async def _handle_ask(req: AskRequest) -> dict[str, Any]:
    if not (req.raw_text or req.question):
        raise HTTPException(status_code=422, detail="Provide either 'raw_text' or 'question'.")
    if not state.solver:
        raise HTTPException(status_code=503, detail="Solver not initialized yet.")

    rid = (req.request_id or "").strip()[:64] or None
    if rid:
        if len(state.progress) >= 64:
            for old_k in list(state.progress.keys())[:32]:
                state.progress.pop(old_k, None)
        state.progress[rid] = {
            "stage": "start",
            "pct": 10,
            "fast_track": False,
            "bell_ready": False,
            "label": "Đang tiếp nhận câu hỏi...",
        }

    def _on_progress(ev: dict[str, Any]) -> None:
        if rid:
            state.progress[rid] = dict(ev)

    task = asyncio.create_task(
        state.solver.solve(
            raw_text=req.raw_text,
            question=req.question,
            options=req.options,
            question_type=req.question_type,
            image_base64=req.image_base64,
            mime_type=req.mime_type,
            progress_cb=_on_progress if rid else None,
        )
    )
    if rid:
        state.active_tasks[rid] = task

    try:
        res = await task
        return asdict(res)
    except asyncio.CancelledError as exc:
        raise HTTPException(status_code=499, detail="Request cancelled by client.") from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Inference error ({type(exc).__name__}): {exc}") from exc
    finally:
        if rid and state.active_tasks.get(rid) is task:
            state.active_tasks.pop(rid, None)


@app.post("/api/ask")
async def api_ask(req: AskRequest) -> dict[str, Any]:
    return await _handle_ask(req)


@app.post("/predict")
async def api_predict(req: AskRequest) -> dict[str, Any]:
    return await _handle_ask(req)


@app.post("/answer")
async def api_answer(req: AskRequest) -> dict[str, Any]:
    return await _handle_ask(req)


@app.post("/api/ocr")
async def api_ocr(req: OCRRequest) -> dict[str, Any]:
    if not state.llm:
        raise HTTPException(status_code=503, detail="VLM client not initialized yet.")
    try:
        raw_text, ocr_sec = await state.llm.ocr_question_image(
            image_base64=req.image_base64,
            mime_type=req.mime_type,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"VLM OCR error: {exc}") from exc

    resp: dict[str, Any] = {"raw_text": raw_text, "ocr_latency_sec": ocr_sec}
    if req.auto_solve and raw_text and state.solver:
        res = await state.solver.solve(
            raw_text=raw_text,
            image_base64=req.image_base64,
            mime_type=req.mime_type,
        )
        resp["solve_result"] = asdict(res)
    return resp


def main() -> None:
    import uvicorn

    uvicorn.run(
        "ai4i_rag.server:app",
        host=settings.app_host,
        port=settings.app_port,
        log_level="info",
    )


if __name__ == "__main__":
    main()
