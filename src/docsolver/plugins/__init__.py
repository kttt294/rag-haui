"""Extensible Symbolic Solver Plugin Registry (0-parameter deterministic verifiers).

Users can register custom deterministic domain calculators using
`@register_symbolic_plugin("my_plugin")` so DocSolver verifies domain-specific
equations at 0B parameter cost before (or alongside) LLM Python Sandbox codegen.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from ..parser import ParsedQuestion


@dataclass
class SymbolicPluginOutput:
    report: str
    code_preview: str | None = None
    stdout_preview: str | None = None
    skip_codegen: bool = False


SymbolicPluginFn = Callable[[ParsedQuestion], SymbolicPluginOutput | None]

_REGISTRY: dict[str, SymbolicPluginFn] = {}


def register_symbolic_plugin(name: str) -> Callable[[SymbolicPluginFn], SymbolicPluginFn]:
    """Decorator to register a deterministic symbolic verifier plugin."""
    def _decorator(fn: SymbolicPluginFn) -> SymbolicPluginFn:
        _REGISTRY[name] = fn
        return fn

    return _decorator


def list_symbolic_plugins() -> list[str]:
    return sorted(_REGISTRY.keys())


def run_symbolic_plugins(pq: ParsedQuestion) -> tuple[list[str], str | None, str | None, bool]:
    """Run all registered symbolic plugins and aggregate their verified reports."""
    reports: list[str] = []
    code_prev: str | None = None
    out_prev: str | None = None
    skip_codegen = False

    for fn in _REGISTRY.values():
        try:
            res = fn(pq)
        except Exception:
            continue
        if res and res.report:
            reports.append(res.report)
            if code_prev is None and res.code_preview:
                code_prev = res.code_preview
                out_prev = res.stdout_preview
            if res.skip_codegen:
                skip_codegen = True

    return reports, code_prev, out_prev, skip_codegen
