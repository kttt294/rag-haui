# Contributing to DocSolver

Thank you for your interest in contributing to **DocSolver**!

## Development Setup

```bash
pip install -e ".[dev,pdf]"
pytest -v
ruff check src tests
```

## Ways to Contribute

1. **Symbolic Verifier Plugins:** Add zero-parameter deterministic calculators under `src/docsolver/plugins/` using `@register_symbolic_plugin`.
2. **Document Loaders:** Extend `src/docsolver/ingest.py` to support additional formats (DOCX, HTML, LaTeX, CSV tables).
3. **Evaluation & Benchmarks:** Add domain-agnostic retrieval and sandbox unit tests in `tests/`.
4. **UI Improvements:** Enhance citation highlighting, markdown/LaTeX rendering, or corpus upload flows in `src/docsolver/static/index.html`.

## Pull Request Checklist

- Ensure `pytest -v` passes with 100% green tests.
- Run `ruff check src tests` with zero errors.
- Do not commit copyrighted PDFs, private `.env` files, or large binary model weights.
