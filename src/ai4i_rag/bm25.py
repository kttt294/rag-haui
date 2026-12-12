"""Zero-dependency, technical-code-aware Field-Weighted BM25Okapi for Vietnamese industrial textbooks.

Key design choices for AI4Industry Challenge (0B parameters at inference):
  1. Preserves industrial technical tokens intact: 10BASE-T, RS-485-IS, CSMA/CA, IEC 61158-2, AS-i, CP 342-2, TCP/IP.
  2. Emits both exact Vietnamese tokens and accent-folded tokens (with lower weight) to survive minor OCR/query typos.
  3. Supports field weighting (breadcrumb/title + doc2query + body) so exact section/protocol matches rank at the top.
"""

from __future__ import annotations

import math
import pickle
import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Iterable


# Match technical identifiers (e.g., 10BASE-T, RS-485-IS, CSMA/CA, AS-i, TCP/IP, 802.3) or words/numbers
_TECH_TOKEN_RE = re.compile(
    r"[A-Za-z0-9]+(?:[-/.][A-Za-z0-9]+)+|[A-Za-zÀ-ỹ0-9_]+",
    flags=re.UNICODE,
)

_VI_STOPWORDS = frozenset(
    {
        "là", "của", "và", "các", "có", "trong", "được", "cho", "với", "một",
        "những", "này", "đó", "từ", "đến", "về", "theo", "như", "khi", "thì",
        "tại", "bởi", "do", "vì", "để", "hay", "hoặc", "nào", "sau", "đây",
        "gì", "bao", "nhiêu", "câu", "đáp", "án", "chọn", "a", "b", "c", "d",
    }
)


def strip_accents(text: str) -> str:
    text = text.replace("đ", "d").replace("Đ", "D")
    nfd = unicodedata.normalize("NFD", text)
    return "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")


# Canonical alias map so printed textbook typos (e.g., PRFIBUS, Mobus, IEC 1158-2) still match standard queries
_CANONICAL_ALIASES: dict[str, list[str]] = {
    "prfibus": ["profibus"],
    "prfibus-pa": ["profibus-pa", "profibus"],
    "mobus": ["modbus"],
    "ethemet": ["ethernet"],
    "1158-2": ["61158-2", "61158"],
    "61158-2": ["1158-2", "1158"],
    "asi": ["as-i", "as-interface"],
    "as-i": ["asi", "as-interface"],
    "rs485": ["rs-485"],
    "rs-485": ["rs485"],
    "rs232": ["rs-232"],
    "rs-232": ["rs232"],
    "rs422": ["rs-422"],
    "rs-422": ["rs422"],
    "10baset": ["10base-t"],
    "10base-t": ["10baset"],
}


def tokenize_technical(text: str, include_folded: bool = True) -> list[str]:
    """Tokenize Vietnamese + industrial networking codes accurately."""
    if not text:
        return []
    tokens: list[str] = []
    for m in _TECH_TOKEN_RE.finditer(text.lower()):
        tok = m.group(0)
        if tok in _VI_STOPWORDS:
            continue
        tokens.append(tok)
        if tok in _CANONICAL_ALIASES:
            tokens.extend(_CANONICAL_ALIASES[tok])
        # If it is a compound technical token (e.g. rs-485-is, csma/ca), also emit sub-parts
        if any(sep in tok for sep in ("-", "/", ".")):
            compact = re.sub(r"[-/.]", "", tok)
            if compact and compact != tok:
                tokens.append(compact)
                if compact in _CANONICAL_ALIASES:
                    tokens.extend(_CANONICAL_ALIASES[compact])
            for part in re.split(r"[-/.]+", tok):
                if len(part) >= 2 and part not in _VI_STOPWORDS:
                    tokens.append(part)
                    if part in _CANONICAL_ALIASES:
                        tokens.extend(_CANONICAL_ALIASES[part])
        elif include_folded:
            folded = strip_accents(tok)
            if folded != tok and len(folded) >= 2:
                tokens.append(f"~{folded}")
    return tokens


class TechnicalBM25:
    """Fast, pure-Python BM25Okapi index with field boosting."""

    def __init__(self, k1: float = 1.5, b: float = 0.75) -> None:
        self.k1 = k1
        self.b = b
        self.doc_ids: list[str] = []
        self.doc_freqs: list[Counter[str]] = []
        self.doc_lens: list[int] = []
        self.avgdl: float = 0.0
        self.idf: dict[str, float] = {}
        self.inverted: dict[str, list[tuple[int, int]]] = {}

    def fit(self, docs: Iterable[tuple[str, str, str, str]]) -> "TechnicalBM25":
        """Fit on iterable of (doc_id, breadcrumb_title, doc2query_text, body_text)."""
        self.doc_ids = []
        self.doc_freqs = []
        self.doc_lens = []
        df: Counter[str] = Counter()
        self.inverted = {}

        for idx, (doc_id, title, queries, body) in enumerate(docs):
            # Field boosting: title x3, doc2query x2, body x1
            toks = (
                tokenize_technical(title) * 3
                + tokenize_technical(queries) * 2
                + tokenize_technical(body)
            )
            tf = Counter(toks)
            self.doc_ids.append(doc_id)
            self.doc_freqs.append(tf)
            self.doc_lens.append(len(toks))
            for term, freq in tf.items():
                df[term] += 1
                self.inverted.setdefault(term, []).append((idx, freq))

        n_docs = len(self.doc_ids)
        self.avgdl = (sum(self.doc_lens) / n_docs) if n_docs else 1.0
        self.idf = {
            term: math.log(1.0 + (n_docs - freq + 0.5) / (freq + 0.5))
            for term, freq in df.items()
        }
        return self

    def search(self, query: str, top_k: int = 20) -> list[tuple[str, float]]:
        if not self.doc_ids:
            return []
        q_tokens = tokenize_technical(query)
        if not q_tokens:
            return []

        scores: dict[int, float] = {}
        k1 = self.k1
        b = self.b
        avgdl = self.avgdl

        for term in q_tokens:
            idf = self.idf.get(term)
            if idf is None:
                continue
            # Slight down-weight for accent-folded fallback tokens
            w = 0.45 if term.startswith("~") else 1.0
            for doc_idx, tf in self.inverted.get(term, ()):
                dl = self.doc_lens[doc_idx]
                denom = tf + k1 * (1.0 - b + b * dl / avgdl)
                scores[doc_idx] = scores.get(doc_idx, 0.0) + w * idf * (tf * (k1 + 1.0) / denom)

        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
        return [(self.doc_ids[i], float(s)) for i, s in ranked]

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("wb") as f:
            pickle.dump(self, f, protocol=pickle.HIGHEST_PROTOCOL)

    @classmethod
    def load(cls, path: Path) -> "TechnicalBM25":
        with path.open("rb") as f:
            obj = pickle.load(f)
        if not isinstance(obj, cls):
            raise TypeError(f"Expected TechnicalBM25 in {path}, got {type(obj)}")
        return obj
