"""Command-line interface for DocSolver (`docsolver ingest`, `docsolver serve`, `docsolver info`)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .config import Settings
from .ingest import ingest_documents


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="docsolver",
        description="DocSolver — Offline-first Multimodal Neuro-Symbolic RAG Engine",
    )
    parser.add_argument("--version", action="version", version=f"docsolver {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_ing = sub.add_parser("ingest", help="Ingest .md/.txt/.pdf documents and build search indices")
    p_ing.add_argument("input", help="File or directory of documents to ingest")
    p_ing.add_argument("--data-dir", default=None, help="Output data directory (default: ./data)")
    p_ing.add_argument("--chunk-size", type=int, default=1200, help="Max characters per child chunk")
    p_ing.add_argument("--chunk-overlap", type=int, default=180, help="Overlap characters between chunks")
    p_ing.add_argument("--dense", action="store_true", help="Also compute dense embeddings (requires torch)")

    p_srv = sub.add_parser("serve", help="Start the FastAPI server and Web UI")
    p_srv.add_argument("--host", default=None, help="Bind host (default: 0.0.0.0)")
    p_srv.add_argument("--port", type=int, default=None, help="Bind port (default: 8000)")
    p_srv.add_argument("--reload", action="store_true", help="Enable auto-reload for development")

    sub.add_parser("info", help="Show active DocSolver configuration and index stats")

    args = parser.parse_args(argv)
    cfg = Settings()

    if args.command == "ingest":
        if args.data_dir:
            cfg.data_dir = Path(args.data_dir)
        stats = ingest_documents(
            args.input,
            cfg=cfg,
            chunk_size=args.chunk_size,
            chunk_overlap=args.chunk_overlap,
            build_dense=args.dense,
        )
        print(json.dumps({"status": "ok", "data_dir": str(cfg.data_dir), **stats}, indent=2))
        return 0

    if args.command == "serve":
        import uvicorn

        uvicorn.run(
            "docsolver.server:app",
            host=args.host or cfg.app_host,
            port=args.port or cfg.app_port,
            reload=args.reload,
        )
        return 0

    if args.command == "info":
        sec_f = cfg.processed_dir / "sections.jsonl"
        chk_f = cfg.processed_dir / "chunks.jsonl"
        print(
            json.dumps(
                {
                    "version": __version__,
                    "data_dir": str(cfg.data_dir),
                    "llm_base_url": cfg.vllm_base_url,
                    "llm_model_id": cfg.llm_model_id,
                    "sections_ready": sec_f.exists(),
                    "chunks_ready": chk_f.exists(),
                    "bm25_ready": (cfg.index_dir / "bm25_index.pkl").exists(),
                    "dense_ready": (cfg.index_dir / "dense_embeddings.npy").exists(),
                },
                indent=2,
            )
        )
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
