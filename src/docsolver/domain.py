"""Optional domain configuration loader for DocSolver.

Allows users to plug in custom technical aliases, entity regex patterns, and
symbolic solver toggles via a JSON file (`DOCSOLVER_DOMAIN_CONFIG`) without
modifying core engine code.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class DomainConfig:
    domain_name: str = "General Technical Corpus"
    canonical_aliases: dict[str, list[str]] = field(default_factory=dict)
    entity_patterns: list[tuple[str, re.Pattern[str]]] = field(default_factory=list)
    enable_builtin_symbolic_plugins: bool = True


def load_domain_config(path: str | Path | None = None) -> DomainConfig:
    """Load optional JSON domain pack; falls back cleanly to general defaults."""
    if not path:
        return DomainConfig()
    p = Path(path)
    if not p.exists():
        return DomainConfig()
    data = json.loads(p.read_text(encoding="utf-8"))
    aliases = {
        str(k).lower(): [str(v).lower() for v in vals]
        for k, vals in (data.get("canonical_aliases") or {}).items()
    }
    patterns: list[tuple[str, re.Pattern[str]]] = []
    for name, pat_str in (data.get("entity_patterns") or {}).items():
        patterns.append((str(name), re.compile(str(pat_str), re.IGNORECASE)))
    return DomainConfig(
        domain_name=str(data.get("domain_name") or p.stem),
        canonical_aliases=aliases,
        entity_patterns=patterns,
        enable_builtin_symbolic_plugins=bool(data.get("enable_builtin_symbolic_plugins", True)),
    )
