"""Keyword search, then a second look.

Keyword search is fast and good at finding the right section somewhere in its best 20. It is
poor at putting it first, because it counts shared words: "keeps eating door gaskets" shares
few with the manual's heading. A cross-encoder reads the question and a section together and
scores how well one answers the other. That is too slow for every section, so it only sees
the 20 the keyword search picked.

The model runs on this machine. If it is missing or breaks, search falls back to the keyword
order and the trace says so: a worse order is better than no manual.
"""
from __future__ import annotations

import logging
from typing import Callable

from . import config
from .retrieval import Chunk, LocalSearch
from .trace import annotate, span

log = logging.getLogger("copilot.search")


class RerankUnavailable(RuntimeError):
    """The reranking model could not be loaded."""


def load_scorer() -> Callable[[str, list[str]], list[float]]:
    try:
        from fastembed.rerank.cross_encoder import TextCrossEncoder
    except ImportError as e:
        raise RerankUnavailable("SEARCH_MODE is rerank, but the search model is not installed. "
                                "Run: pip install -r requirements-search.txt") from e
    try:
        encoder = TextCrossEncoder(config.RERANK_MODEL, cache_dir=str(config.SEARCH_MODEL_DIR))
    except Exception as e:  # noqa: BLE001 - no network, no disk, a bad download
        raise RerankUnavailable(f"Could not load {config.RERANK_MODEL}: {e}") from e
    return lambda query, texts: [float(s) for s in encoder.rerank(query, texts)]


class RerankedSearch(LocalSearch):
    """Same `search()` contract as LocalSearch, in a better order."""

    def __init__(self, chunks: list[Chunk] | None = None, scorer: Callable | None = None):
        super().__init__(chunks)
        self._scorer = scorer
        self._broken = False

    def warm_up(self) -> None:
        """Loads the model now. Raises RerankUnavailable, so a paid run can refuse to start without it."""
        if self._scorer is None:
            self._scorer = load_scorer()

    def search(self, query: str, k: int = 5, doc_id: str | None = None) -> list[tuple[Chunk, float]]:
        with span("search.keyword"):
            found = super().search(query, k=max(config.RERANK_CANDIDATES, k), doc_id=doc_id)
        if len(found) < 2 or self._broken:
            return found[:k]
        try:
            if self._scorer is None:
                with span("search.load_model"):
                    self.warm_up()
            with span("search.rerank", candidates=len(found)):
                scores = self._scorer(query, [chunk.text for chunk, _ in found])
        except Exception as e:  # noqa: BLE001
            self._broken = isinstance(e, RerankUnavailable)   # do not try to load it again on every search
            log.warning("Reranking is off, using the keyword order: %s", e)
            annotate(fallback="keyword order")
            return found[:k]
        order = sorted(range(len(found)), key=lambda i: -scores[i])
        return [(found[i][0], scores[i]) for i in order[:k]]
