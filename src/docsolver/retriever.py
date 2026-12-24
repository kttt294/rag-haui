"""Option-Aware Multi-Path Hybrid Retriever (<= 1.2B total retrieval params: 0.6B embed + 0.6B rerank).

Combines:
  1. Field-Weighted Technical BM25 (0B params, Doc2Query-enriched)
  2. Dense Multilingual Embedding (Qwen3-Embedding-0.6B, 0.60B params, NumPy cosine search <1ms)
  3. Option-Aware Query Expansion (retrieves evidence for the question AND each option A/B/C/D!)
  4. Reciprocal Rank Fusion (RRF) -> Cross-Encoder Reranking (Qwen3-Reranker-0.6B, 0.60B params)
  5. Parent Section Expansion (never cuts formulas or tables mid-section)
  6. Structured Artifact Auto-Attachment (spec_tables.json + formula_bank.json, 0B params)
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .bm25 import TechnicalBM25, tokenize_technical
from .config import Settings
from .parser import ParsedQuestion

_MD_TABLE_SEP_RE = re.compile(r"^\|\s*[-:]+(?:\s*\|\s*[-:]+)+\s*\|?\s*$")


def _annotate_markdown_tables(text: str) -> str:
    """Bind column headers directly onto every cell of multi-column Markdown pipe tables (0B, <0.1ms).

    Prevents small 4B LLMs from column-shifting on dense tables like Bảng 4.8 (Modbus) or Bảng 5.1 (IEC 61131-5):
      '| 5 | Báo động | X | 0 | X |'
      -> '| STT=5 | Các dịch vụ giao tiếp cho PLC=Báo động | PLC yêu cầu=X | PLC đáp ứng=0 | Khối chức năng có sẵn=X |'
    """
    if "|" not in text:
        return text
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if (
            i + 1 < n
            and line.lstrip().startswith("|")
            and _MD_TABLE_SEP_RE.match(lines[i + 1].strip())
        ):
            headers = [c.strip() for c in line.strip().strip("|").split("|")]
            out.append(line)
            out.append(lines[i + 1])
            i += 2
            while i < n and lines[i].lstrip().startswith("|"):
                raw_row = lines[i]
                cells = [c.strip() for c in raw_row.strip().strip("|").split("|")]
                if len(headers) >= 3 and len(cells) == len(headers):
                    labeled = [
                        f"{headers[k]}={cells[k]}" if headers[k] else cells[k]
                        for k in range(len(headers))
                    ]
                    out.append("| " + " | ".join(labeled) + " |")
                else:
                    out.append(raw_row)
                i += 1
        else:
            out.append(line)
            i += 1
    return "\n".join(out)


@dataclass
class RetrievedContext:
    passages: list[dict] = field(default_factory=list)
    matched_specs: list[dict] = field(default_factory=list)
    matched_formulas: list[dict] = field(default_factory=list)
    formatted_context: str = ""


class LocalDenseEncoder:
    """Offline Qwen3-Embedding-0.6B (or BGE-M3) query encoder."""

    def __init__(self, model_path: str, device: str = "auto") -> None:
        import torch
        from transformers import AutoModel, AutoTokenizer

        self.model_path = model_path
        self.device = ("cuda" if torch.cuda.is_available() else "cpu") if device == "auto" else device
        if self.device == "cuda":
            major, _ = torch.cuda.get_device_capability()
            dtype = torch.bfloat16 if major >= 8 else torch.float16
        else:
            dtype = torch.float32
        self.tokenizer = AutoTokenizer.from_pretrained(model_path, padding_side="left")
        self.model = AutoModel.from_pretrained(model_path, torch_dtype=dtype).to(self.device)
        self.model.eval()
        self.is_qwen = "qwen" in model_path.lower()

    def encode_queries(self, queries: list[str]) -> np.ndarray:
        import torch

        if self.is_qwen:
            task = "Instruct: Given a Vietnamese industrial communication networking question, retrieve relevant textbook passages that answer or verify it.\nQuery: "
            inputs = [task + q for q in queries]
        else:
            inputs = queries

        with torch.no_grad():
            enc = self.tokenizer(
                inputs,
                padding=True,
                truncation=True,
                max_length=512,
                return_tensors="pt",
            ).to(self.device)
            out = self.model(**enc)
            if self.is_qwen:
                left_pad = enc["attention_mask"][:, -1].sum() == enc["attention_mask"].shape[0]
                if left_pad:
                    emb = out.last_hidden_state[:, -1]
                else:
                    seq_lens = enc["attention_mask"].sum(dim=1) - 1
                    idx = torch.arange(out.last_hidden_state.shape[0], device=self.device)
                    emb = out.last_hidden_state[idx, seq_lens]
            else:
                emb = out.last_hidden_state[:, 0]
            emb = torch.nn.functional.normalize(emb.float(), p=2, dim=-1)
            return emb.cpu().numpy().astype(np.float32)


class LocalReranker:
    """Offline Qwen3-Reranker-0.6B (or BGE-Reranker-v2-M3) cross-encoder."""

    def __init__(self, model_path: str, device: str = "auto") -> None:
        import torch
        from transformers import AutoModelForCausalLM, AutoModelForSequenceClassification, AutoTokenizer

        self.model_path = model_path
        self.device = ("cuda" if torch.cuda.is_available() else "cpu") if device == "auto" else device
        if self.device == "cuda":
            major, _ = torch.cuda.get_device_capability()
            dtype = torch.bfloat16 if major >= 8 else torch.float16
        else:
            dtype = torch.float32
        self.is_qwen_reranker = "qwen3-reranker" in model_path.lower()

        if self.is_qwen_reranker:
            self.tokenizer = AutoTokenizer.from_pretrained(model_path, padding_side="left")
            self.model = AutoModelForCausalLM.from_pretrained(model_path, torch_dtype=dtype).to(self.device)
            self.model.eval()
            self.token_false_id = self.tokenizer.convert_tokens_to_ids("no")
            self.token_true_id = self.tokenizer.convert_tokens_to_ids("yes")
            self.prefix = (
                "<|im_start|>system\nJudge whether the Document meets the requirements based on the Query and "
                'the Instruct provided. Note that the answer can only be "yes" or "no".<|im_end|>\n<|im_start|>user\n'
            )
            self.suffix = "<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
        else:
            self.tokenizer = AutoTokenizer.from_pretrained(model_path)
            self.model = AutoModelForSequenceClassification.from_pretrained(model_path, torch_dtype=dtype).to(self.device)
            self.model.eval()

    def score(self, query: str, docs: list[str], batch_size: int = 16) -> list[float]:
        import torch

        if not docs:
            return []
        scores: list[float] = []
        with torch.no_grad():
            if self.is_qwen_reranker:
                instr = "Given a Vietnamese industrial networking MCQ, determine if the textbook passage contains relevant facts, specifications, or formulas."
                for i in range(0, len(docs), batch_size):
                    batch_docs = docs[i : i + batch_size]
                    prompts = [
                        f"{self.prefix}<Instruct>: {instr}\n<Query>: {query}\n<Document>: {d[:1200]}{self.suffix}"
                        for d in batch_docs
                    ]
                    enc = self.tokenizer(
                        prompts,
                        padding=True,
                        truncation=True,
                        max_length=1024,
                        return_tensors="pt",
                    ).to(self.device)
                    # Compute lm_head ONLY on the last token -> saves >7GB VRAM vs full (B, L, V) logits!
                    hidden = self.model.model(**enc).last_hidden_state[:, -1, :]
                    logits = self.model.lm_head(hidden)
                    true_l = logits[:, self.token_true_id]
                    false_l = logits[:, self.token_false_id]
                    probs = torch.softmax(torch.stack([false_l, true_l], dim=1), dim=1)[:, 1]
                    scores.extend(probs.float().cpu().tolist())
            else:
                for i in range(0, len(docs), batch_size):
                    pairs = [(query, d[:1800]) for d in docs[i : i + batch_size]]
                    enc = self.tokenizer(
                        pairs,
                        padding=True,
                        truncation=True,
                        max_length=1024,
                        return_tensors="pt",
                    ).to(self.device)
                    logits = self.model(**enc).logits.squeeze(-1)
                    probs = torch.sigmoid(logits.float())
                    if probs.ndim == 0:
                        scores.append(float(probs.item()))
                    else:
                        scores.extend(probs.cpu().tolist())
        return scores


class HybridRetriever:
    """Option-Aware Hybrid Retriever combining BM25 + Dense + Reranker + Structured Artifacts."""

    def __init__(self, cfg: Settings) -> None:
        self.cfg = cfg
        self.sections: dict[str, dict] = {}
        self.section_order: list[str] = []
        self.chunks: dict[str, dict] = {}
        self.chunk_ids: list[str] = []
        self.bm25: TechnicalBM25 | None = None
        self.dense_matrix: np.ndarray | None = None
        self.encoder: LocalDenseEncoder | None = None
        self.reranker: LocalReranker | None = None
        self.spec_tables: list[dict] = []
        self.formula_bank: list[dict] = []
        self.loaded = False

    def load(self, load_neural: bool = True) -> None:
        pdir = self.cfg.processed_dir
        idir = self.cfg.index_dir

        sec_path = pdir / "sections.jsonl"
        chk_path = pdir / "chunks.jsonl"
        if sec_path.exists():
            with sec_path.open("r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        s = json.loads(line)
                        self.sections[s["section_id"]] = s
                        self.section_order.append(s["section_id"])
        if chk_path.exists():
            with chk_path.open("r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        c = json.loads(line)
                        self.chunks[c["chunk_id"]] = c

        bm25_path = idir / "bm25_index.pkl"
        if bm25_path.exists():
            try:
                self.bm25 = TechnicalBM25.load(bm25_path)
            except Exception:
                self.bm25 = None
        if self.bm25 is None and self.chunks:
            # Auto-build in memory if chunks exist without saved pickle
            docs = [
                (
                    cid,
                    c.get("breadcrumb", ""),
                    " ".join(c.get("doc2query", [])) + " " + " ".join(c.get("keywords", [])),
                    c.get("text", ""),
                )
                for cid, c in self.chunks.items()
            ]
            self.bm25 = TechnicalBM25().fit(docs)

        cids_path = idir / "chunk_ids.json"
        if cids_path.exists():
            self.chunk_ids = json.loads(cids_path.read_text(encoding="utf-8"))
        else:
            self.chunk_ids = list(self.chunks.keys())

        dense_path = idir / "dense_embeddings.npy"
        if load_neural and self.cfg.use_dense_retrieval and dense_path.exists():
            self.dense_matrix = np.load(dense_path)
            emb_path = self.cfg.resolve_model_path(self.cfg.embedding_model_id)
            self.encoder = LocalDenseEncoder(emb_path, device=self.cfg.device)

        if load_neural and self.cfg.use_reranker:
            rr_path = self.cfg.resolve_model_path(self.cfg.reranker_model_id)
            try:
                self.reranker = LocalReranker(rr_path, device=self.cfg.device)
            except Exception as exc:
                print(f"[WARN] Reranker unavailable ({exc}); proceeding with Hybrid RRF.")
                self.reranker = None

        spec_path = pdir / "spec_tables.json"
        if spec_path.exists():
            self.spec_tables = json.loads(spec_path.read_text(encoding="utf-8"))
        formula_path = pdir / "formula_bank.json"
        if formula_path.exists():
            self.formula_bank = json.loads(formula_path.read_text(encoding="utf-8"))

        self.loaded = True

        # Pre-warm CUDA kernels for Embedding + Reranker at startup so Question #1 has zero JIT latency!
        if load_neural:
            try:
                import torch

                if torch.cuda.is_available():
                    if self.encoder is not None:
                        self.encoder.encode_queries(["warmup"])
                    if self.reranker is not None:
                        self.reranker.score("warmup", ["warmup"])
                    print("[INFO] CUDA warmup complete for Embedding + Reranker.")
            except Exception as exc:
                print(f"[WARN] CUDA warmup skipped: {exc}")

    @staticmethod
    def _expand_unit_equivalents(text: str) -> str:
        """Append equivalent industrial network units (e.g. 1,5 Mbit/s <-> 1500 kbit/s) for table matching."""
        extras: list[str] = []
        low = text.lower()
        if re.search(r"\b1[.,]5\s*mbit/s", low):
            extras.append("1500 kbit/s")
        if re.search(r"\b1500\s*kbit/s", low):
            extras.append("1,5 Mbit/s")
        if re.search(r"\b12\s*mbit/s", low):
            extras.append("12000 kbit/s")
        if re.search(r"\b12000\s*kbit/s", low):
            extras.append("12 Mbit/s")
        if re.search(r"\b0[.,]5\s*mbit/s", low):
            extras.append("500 kbit/s")
        if re.search(r"\b1[.,]2\s*km\b", low):
            extras.append("1200 m")
        if re.search(r"\b1\s*km\b", low):
            extras.append("1000 m")
        return (text + " " + " ".join(extras)).strip() if extras else text

    def _find_explicit_id_chunks(self, text: str) -> list[str]:
        """Direct 0B lookup when question explicitly cites Bảng X.Y, Hình X.Y, or Mục X.Y(.Z)."""
        refs = re.findall(r"\b((?:Bảng|Hình|Mục)\s+\d+\.\d+(?:\.\d+)?)\b", text, flags=re.IGNORECASE)
        if not refs or not self.chunks:
            return []
        hits: list[str] = []
        seen: set[str] = set()
        for ref in refs[:4]:
            norm_ref = re.sub(r"\s+", " ", ref.strip()).lower()
            num_part = norm_ref.split(" ", 1)[1]
            is_sec = norm_ref.startswith("mục")
            for cid, chk in self.chunks.items():
                if cid in seen:
                    continue
                bc = str(chk.get("breadcrumb", "")).lower()
                txt = str(chk.get("text", "")).lower()
                matched = (num_part in bc) if is_sec else (norm_ref in txt or norm_ref in bc)
                if matched:
                    seen.add(cid)
                    hits.append(cid)
                    if len(hits) >= 6:
                        return hits
        return hits

    def _build_option_aware_queries(self, pq: ParsedQuestion) -> list[tuple[str, float]]:
        """Build weighted query list: full question + stem + each option (critical for multi-choice)."""
        q_exp = self._expand_unit_equivalents(pq.question)
        queries: list[tuple[str, float]] = [(q_exp, 1.5)]
        full_q = self._expand_unit_equivalents(pq.question + " " + " ".join(pq.options.values()))
        queries.append((full_q, 1.2))
        if pq.question_type != "true_false":
            for label, opt_txt in pq.options.items():
                if len(opt_txt) >= 3:
                    # Pair each option with the question stem so every option gets evidence
                    queries.append((self._expand_unit_equivalents(f"{pq.question} {opt_txt}"), 0.85))
                    # For multi-choice, also query each option standalone to catch protocol lists
                    if pq.question_type == "multi_choice":
                        queries.append((self._expand_unit_equivalents(opt_txt), 0.75))
        return queries

    def _match_structured_artifacts(self, pq: ParsedQuestion) -> tuple[list[dict], list[dict]]:
        """0B lexical + entity lookup against offline-extracted spec_tables and formula_bank."""
        q_tokens = set(tokenize_technical(pq.question + " " + " ".join(pq.options.values())))
        ent_low = {e.lower() for e in pq.entities}

        matched_specs: list[tuple[float, dict]] = []
        for sp in self.spec_tables:
            ent_name = str(sp.get("entity", "")).lower()
            aliases_low = [str(a).lower() for a in sp.get("aliases", [])]
            q_low = (pq.question + " " + " ".join(pq.options.values())).lower()
            direct_hit = 4.0 if (ent_name and ent_name in q_low) or any(a and len(a) >= 3 and a in q_low for a in aliases_low) else 0.0
            entity_hit = 3.0 if ent_name in ent_low else 0.0
            sp_tokens = set(tokenize_technical(ent_name + " " + " ".join(aliases_low)))
            overlap = len(q_tokens & sp_tokens)
            score = direct_hit + entity_hit + overlap * 0.5
            if score >= 3.0:
                matched_specs.append((score, sp))
        matched_specs.sort(key=lambda x: x[0], reverse=True)

        matched_formulas: list[tuple[float, dict]] = []
        if pq.needs_calculation or any(k in q_tokens for k in ("hamming", "crc", "tb", "ts", "mtbf", "nyquist", "shannon", "epsilon", "polyethylen")):
            min_ov = 1 if pq.needs_calculation else 2
            for fm in self.formula_bank:
                fm_text = " ".join(
                    [
                        str(fm.get("name", "")),
                        str(fm.get("latex", "")),
                        " ".join(fm.get("keywords", [])),
                        str(fm.get("conditions", "")),
                    ]
                )
                fm_tokens = set(tokenize_technical(fm_text))
                overlap = len(q_tokens & fm_tokens)
                if overlap >= min_ov:
                    matched_formulas.append((float(overlap), fm))
            matched_formulas.sort(key=lambda x: x[0], reverse=True)

        return [x[1] for x in matched_specs[:3]], [x[1] for x in matched_formulas[:3]]

    def retrieve(
        self,
        pq: ParsedQuestion,
        escalated: bool = False,
        max_candidates: int | None = None,
    ) -> RetrievedContext:
        if not self.loaded:
            self.load(load_neural=True)

        top_k = self.cfg.escalated_rerank_top_k if escalated else self.cfg.rerank_top_k
        bm25_k = self.cfg.bm25_top_k * (2 if escalated else 1)
        dense_k = self.cfg.dense_top_k * (2 if escalated else 1)
        cand_limit = max_candidates if max_candidates is not None else (36 if escalated else 20)

        queries = self._build_option_aware_queries(pq)
        rrf_scores: dict[str, float] = {}
        k_rrf = 60.0

        # 0. Explicit ID boost (0B, <0.5ms): ensure cited Bảng X.Y / Hình X.Y / Mục X.Y always enters top candidates!
        for rank, cid in enumerate(self._find_explicit_id_chunks(pq.question + " " + " ".join(pq.options.values())), 1):
            rrf_scores[cid] = rrf_scores.get(cid, 0.0) + 0.14 / (1.0 + 0.15 * rank)

        # 1. Multi-query BM25 (0B params)
        if self.bm25 is not None:
            for q_text, weight in queries:
                for rank, (cid, _score) in enumerate(self.bm25.search(q_text, top_k=bm25_k), 1):
                    rrf_scores[cid] = rrf_scores.get(cid, 0.0) + weight / (k_rrf + rank)

        # 2. Multi-query Dense Cosine Search (Qwen3-Embedding-0.6B)
        if self.encoder is not None and self.dense_matrix is not None and len(self.chunk_ids) == len(self.dense_matrix):
            q_vecs = self.encoder.encode_queries([q for q, _ in queries])
            sim_mat = q_vecs @ self.dense_matrix.T  # (Q, N) in <1ms!
            for qi, (_q_text, weight) in enumerate(queries):
                sims = sim_mat[qi]
                top_idx = np.argsort(sims)[::-1][:dense_k]
                for rank, idx in enumerate(top_idx, 1):
                    cid = self.chunk_ids[int(idx)]
                    rrf_scores[cid] = rrf_scores.get(cid, 0.0) + (weight * 1.15) / (k_rrf + rank)

        candidate_ids = [cid for cid, _ in sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:cand_limit]]

        # 3. Cross-Encoder Reranking (Qwen3-Reranker-0.6B)
        if self.reranker is not None and candidate_ids:
            rerank_query = pq.question + "\n" + "\n".join(f"{k}. {v}" for k, v in pq.options.items())
            valid_cids = [cid for cid in candidate_ids if cid in self.chunks]
            cand_texts = [
                f"[{self.chunks[cid].get('breadcrumb', '')}]\n{self.chunks[cid].get('text', '')}"
                for cid in valid_cids
            ]
            rr_scores = self.reranker.score(rerank_query, cand_texts)
            reranked = sorted(zip(valid_cids, rr_scores), key=lambda x: x[1], reverse=True)[:top_k]
        else:
            reranked = [(cid, rrf_scores[cid]) for cid in candidate_ids[:top_k] if cid in self.chunks]

        # 3b. Per-Option Guaranteed Coverage for multi_choice (prevents Option A from crowding out Option C/D!)
        if pq.question_type == "multi_choice" and self.bm25 is not None and pq.options:
            present_parents = {self.chunks[cid].get("parent_id", cid) for cid, _ in reranked if cid in self.chunks}
            guaranteed: list[tuple[str, float]] = []
            for _label, opt_txt in pq.options.items():
                if len(opt_txt) < 3:
                    continue
                opt_hits = self.bm25.search(f"{opt_txt} {pq.question}", top_k=4)
                for cid, sc in opt_hits:
                    if cid in self.chunks:
                        pid = self.chunks[cid].get("parent_id", cid)
                        if pid not in present_parents:
                            present_parents.add(pid)
                            guaranteed.append((cid, round(0.85 + min(0.1, sc * 0.01), 4)))
                            break
            if guaranteed:
                # Interleave guaranteed per-option passages into top slots so every option has direct evidence
                keep_main = max(2, top_k - len(guaranteed))
                reranked = reranked[:keep_main] + guaranteed

        # 4. Parent Section Expansion (deduplicate compact full parents; preserve sibling chunks for >4200-char sections)
        selected_passages: list[dict] = []
        seen_parents: set[str] = set()
        seen_chunks: set[str] = set()
        total_chars = 0
        max_chars = int(self.cfg.max_context_chars * (1.8 if escalated else 1.0))

        for cid, score in reranked:
            chk = self.chunks[cid]
            pid = chk.get("parent_id", cid)
            if pid in seen_parents or cid in seen_chunks:
                continue
            parent = self.sections.get(pid)
            # Use full parent section if compact enough; otherwise keep distinct child chunks without blocking siblings
            if parent and len(parent.get("text", "")) <= 4200:
                seen_parents.add(pid)
                is_full_parent = True
                body = parent["text"]
                pages = parent.get("book_pages") or parent.get("pdf_pages") or []
                breadcrumb = parent.get("breadcrumb", chk.get("breadcrumb", ""))
            else:
                seen_chunks.add(cid)
                is_full_parent = False
                body = chk["text"]
                pages = chk.get("book_pages") or chk.get("pdf_pages") or []
                breadcrumb = chk.get("breadcrumb", "")

            body = _annotate_markdown_tables(body)
            if total_chars + len(body) > max_chars and selected_passages:
                break
            total_chars += len(body)
            selected_passages.append(
                {
                    "chunk_id": cid,
                    "parent_id": pid,
                    "is_full_parent": is_full_parent,
                    "breadcrumb": breadcrumb,
                    "book_pages": pages,
                    "pdf_pages": chk.get("pdf_pages", []),
                    "score": round(float(score), 4),
                    "text": body,
                }
            )

        # 5. Structured Artifact Attachment (0B) — budgeted inside max_chars so prompt never bloats
        matched_specs, matched_formulas = self._match_structured_artifacts(pq)

        artifact_blocks: list[str] = []
        if matched_formulas:
            f_lines = ["=== CÔNG THỨC & HẰNG SỐ TRONG GIÁO TRÌNH ==="]
            for fm in matched_formulas:
                f_lines.append(
                    f"- {fm.get('name')}: {fm.get('latex')} | Python: `{fm.get('python_expr', '')}` "
                    f"| Hằng số: {fm.get('constants', {})} (Trang {fm.get('book_pages', [])})"
                )
            artifact_blocks.append("\n".join(f_lines))

        if matched_specs:
            s_lines = ["=== BẢNG THÔNG SỐ KỸ THUẬT TỔNG HỢP TỪ GIÁO TRÌNH ==="]
            for sp in matched_specs:
                facts = "; ".join(str(x) for x in sp.get("key_facts", [])[:3])
                s_lines.append(
                    f"- {sp.get('entity')}: Vật lý={sp.get('physical_medium', '')}; Topology={sp.get('topology', '')}; "
                    f"Truy nhập={sp.get('access_method', '')}; Tốc độ={sp.get('baud_rate', '')}; "
                    f"Khoảng cách={sp.get('max_distance', '')}; Số trạm={sp.get('max_nodes', '')}; "
                    f"OSI={sp.get('osi_layers', '')}. {facts}"
                )
            artifact_blocks.append("\n".join(s_lines))

        # Put top reranked verbatim textbook passages FIRST, then compact structured artifacts, respecting max_chars
        ctx_blocks: list[str] = []
        used_chars = 0
        artifact_budget = min(2200, int(max_chars * 0.30))
        passage_budget = max_chars - (artifact_budget if artifact_blocks else 0)

        for i, p in enumerate(selected_passages, 1):
            pg_str = f"Trang sách {p['book_pages']}" if p["book_pages"] else f"Trang PDF {p['pdf_pages']}"
            block = f"--- [Tài liệu {i} | {p['breadcrumb']} | {pg_str}] ---\n{p['text']}"
            if used_chars + len(block) > passage_budget and ctx_blocks:
                rem = passage_budget - used_chars
                if rem > 350:
                    ctx_blocks.append(block[:rem] + "...")
                    used_chars += rem
                break
            ctx_blocks.append(block)
            used_chars += len(block)

        if artifact_blocks:
            art_str = "\n\n".join(artifact_blocks)
            if len(art_str) > artifact_budget:
                art_str = art_str[:artifact_budget] + "..."
            ctx_blocks.append(art_str)

        return RetrievedContext(
            passages=selected_passages,
            matched_specs=matched_specs,
            matched_formulas=matched_formulas,
            formatted_context="\n\n".join(ctx_blocks),
        )
