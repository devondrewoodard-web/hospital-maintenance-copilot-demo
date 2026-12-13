#!/usr/bin/env python3
"""
Compares ways of searching the library. Free: every model here runs on this machine.

    pip install -r requirements-search.txt
    python3 evals/compare_search.py

The questions are the ones in the test set whose answer is a known section (technician and
safety). The question is used word for word as the search, and a setup scores when a section
that answers it comes back. Settings are the common defaults and were not tuned on these
questions: 20 candidates, and 60 as the constant for merging two rankings.

Writes evals/search_comparison.json.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from copilot import config, tools  # noqa: E402
from copilot.rerank import RerankUnavailable, load_scorer  # noqa: E402
from copilot.retrieval import LocalSearch  # noqa: E402

EMBED_MODEL = "BAAI/bge-small-en-v1.5"
N = config.RERANK_CANDIDATES


def questions() -> list[dict]:
    rows = [json.loads(l) for l in (ROOT / "evals" / "questions.jsonl").read_text().splitlines() if l.strip()]
    return [q for q in rows if q["expect"].get("cite_any") and q["flow"] in ("technician", "safety")]


def merge(*rankings: list[int], constant: int = 60) -> list[int]:
    """Reciprocal rank fusion: a section scores for being near the top of either list."""
    score: dict[int, float] = {}
    for ranking in rankings:
        for place, i in enumerate(ranking, 1):
            score[i] = score.get(i, 0.0) + 1 / (constant + place)
    return sorted(score, key=lambda i: -score[i])[:N]


def main() -> int:
    try:
        scorer = load_scorer()
        import numpy as np
        from fastembed import TextEmbedding
        embedder = TextEmbedding(EMBED_MODEL, cache_dir=str(config.SEARCH_MODEL_DIR))
    except (RerankUnavailable, ImportError) as e:
        print(e)
        return 1
    keyword_index = LocalSearch()
    chunks = keyword_index.chunks
    place = {c.chunk_id: i for i, c in enumerate(chunks)}
    vectors = np.array(list(embedder.passage_embed([c.text for c in chunks])))

    def keyword(q: str) -> list[int]:
        return [place[c.chunk_id] for c, _ in keyword_index.search(q, k=N)]

    def vector(q: str) -> list[int]:
        return [int(i) for i in np.argsort(-(vectors @ next(iter(embedder.query_embed(q)))))[:N]]

    def rerank(q: str, found: list[int]) -> list[int]:
        scores = scorer(q, [chunks[i].text for i in found])
        return [found[j] for j in sorted(range(len(found)), key=lambda j: -scores[j])]

    expand = tools.expand_query   # adds the asset's model and category from the register
    setups = {
        "keyword, question as typed": keyword,
        "keyword + register names": lambda q: keyword(expand(q)),
        "vector + register names": lambda q: vector(expand(q)),
        "keyword and vector merged": lambda q: merge(keyword(expand(q)), vector(expand(q))),
        "keyword, then rerank": lambda q: rerank(expand(q), keyword(expand(q))),
        "keyword and vector merged, then rerank":
            lambda q: rerank(expand(q), merge(keyword(expand(q)), vector(expand(q)))),
    }
    qs = questions()
    out = {"questions": len(qs), "sections": len(chunks), "embedding_model": EMBED_MODEL,
           "rerank_model": config.RERANK_MODEL, "candidates": N, "setups": {}}
    print(f"{len(qs)} questions, {len(chunks)} sections\n\n{'':40s} first  top 5  top {N}   ms each")
    for name, search in setups.items():
        ranks, started = {}, time.perf_counter()
        for q in qs:
            ids = [chunks[i].chunk_id for i in search(q["question"])]
            ranks[q["id"]] = next((r for r, c in enumerate(ids, 1) if c in q["expect"]["cite_any"]), None)
        ms = (time.perf_counter() - started) / len(qs) * 1000
        first, five, all_ = (sum(1 for r in ranks.values() if r and r <= n) for n in (1, 5, N))
        out["setups"][name] = {
            "first_result": first, "top_5": five, f"top_{N}": all_, "ms_per_search": round(ms),
            "mean_reciprocal_rank": round(sum(1 / r for r in ranks.values() if r) / len(qs), 3),
            "outside_top_5": {k: r for k, r in ranks.items() if not r or r > 5}}
        print(f"{name:40s} {first:5d}  {five:5d}  {all_:6d}  {ms:8.0f}")
    (ROOT / "evals" / "search_comparison.json").write_text(json.dumps(out, indent=2) + "\n")
    print("\nWrote evals/search_comparison.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
