"""Search over the manuals, policies and site documents.

Each document is cut at its numbered headings, so every chunk has an address a
person can open and check, for example "MAN-CH500 §3.1" or "MAN-IP200 App. B".

`LocalSearch` is a plain keyword ranker (BM25) that runs on a laptop with no
cloud account. It is the free stand-in used to build and test everything else.
The plan for the AWS phase is to keep this file's `search()` contract and swap
the ranking for embeddings stored in S3 Vectors.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from . import config

_HEADING = re.compile(r"^(#{1,3})\s+(.*)$")
_SECTION_NUM = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+(.*)$")
_APPENDIX = re.compile(r"^Appendix\s+([A-Z])\.?\s*(.*)$")
_TOKEN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
_STOP = set("a an and are as at be by for from has have if in is it its of on or that the this to was "
            "what when where which who why how with do does i my we you your can should".split())


@dataclass
class Chunk:
    chunk_id: str      # "MAN-CH500 §3.1"
    doc_id: str        # "MAN-CH500"
    doc_title: str
    heading: str
    text: str
    path: str

    def as_dict(self, score: float | None = None) -> dict:
        d = {"cite_as": self.chunk_id, "document": self.doc_title, "section": self.heading, "text": self.text}
        if score is not None:
            d["score"] = round(score, 2)
        return d


def _doc_id(first_heading: str, path: Path) -> str:
    m = re.match(r"^([A-Z]+(?:-[A-Z0-9]+)+)\s*:", first_heading)
    if m:
        return m.group(1)
    for line in path.read_text().splitlines()[:6]:
        m = re.search(r"Document ID:\s*([A-Z]+(?:-[A-Z0-9]+)+)", line)
        if m:
            return m.group(1)
    return path.stem.upper()


def chunk_document(path: Path) -> list[Chunk]:
    lines = path.read_text().splitlines()
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), path.stem)
    doc_id = _doc_id(title, path)
    chunks: list[Chunk] = []
    parent = ""
    current: dict | None = None

    def close():
        nonlocal current
        if current and any(l.strip() for l in current["body"]):
            body = "\n".join(current["body"]).strip()
            chunks.append(Chunk(current["id"], doc_id, title, current["heading"],
                                f"{title}\n{current['heading']}\n\n{body}", str(path.relative_to(config.ROOT))))
        current = None

    for line in lines:
        m = _HEADING.match(line)
        if not m or len(m.group(1)) == 1:
            if current:
                current["body"].append(line)
            continue
        close()
        level, text = len(m.group(1)), m.group(2).strip()
        num, app = _SECTION_NUM.match(text), _APPENDIX.match(text)
        if app:
            cid, heading = f"{doc_id} App. {app.group(1)}", text
        elif num:
            cid, heading = f"{doc_id} §{num.group(1)}", text
        else:
            cid, heading = f"{doc_id} ({text})", text
        if level == 2:
            parent = heading
        else:
            heading = f"{parent} > {heading}"
        current = {"id": cid, "heading": heading, "body": []}
    close()
    return chunks


def load_chunks(docs_dir: Path | None = None) -> list[Chunk]:
    docs_dir = docs_dir or config.DOCS_DIR
    out: list[Chunk] = []
    for path in sorted(docs_dir.rglob("*.md")):
        out.extend(chunk_document(path))
    return out


def tokenize(text: str) -> list[str]:
    tokens = []
    for t in _TOKEN.findall(text.lower()):
        if t in _STOP:
            continue
        tokens.append(t)
        if "-" in t:  # "e-34" also matches "e34" and its parts, "kv-5030" matches "5030"
            tokens.append(t.replace("-", ""))
            tokens.extend(p for p in t.split("-") if len(p) > 1 and p not in _STOP)
    return tokens


class LocalSearch:
    """BM25 keyword ranking over the chunks."""

    def __init__(self, chunks: list[Chunk] | None = None, k1: float = 1.4, b: float = 0.7):
        self.chunks = chunks if chunks is not None else load_chunks()
        self.by_id = {c.chunk_id: c for c in self.chunks}
        self.k1, self.b = k1, b
        self.tf = [Counter(tokenize(c.text)) for c in self.chunks]
        self.len = [sum(tf.values()) for tf in self.tf]
        self.avg_len = sum(self.len) / max(len(self.len), 1)
        df = Counter(t for tf in self.tf for t in tf)
        n = len(self.chunks)
        self.idf = {t: math.log(1 + (n - d + 0.5) / (d + 0.5)) for t, d in df.items()}

    def search(self, query: str, k: int = 5, doc_id: str | None = None) -> list[tuple[Chunk, float]]:
        q = tokenize(query)
        scored = []
        for i, chunk in enumerate(self.chunks):
            if doc_id and chunk.doc_id != doc_id:
                continue
            tf, score = self.tf[i], 0.0
            for t in q:
                f = tf.get(t)
                if f:
                    score += self.idf[t] * f * (self.k1 + 1) / (
                        f + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg_len))
            if score > 0:
                scored.append((chunk, score))
        scored.sort(key=lambda x: -x[1])
        return scored[:k]


_BRACKET = re.compile(r"\[([^\[\]]*\b(?:MAN|POL|SITE)-[A-Z0-9][^\[\]]*)\]")
_CITED = re.compile(r"\b((?:MAN|POL|SITE)-[A-Z0-9]+(?:-[A-Z0-9]+)*)|(§\s?\d+(?:\.\d+)*|App(?:\.|endix)\s?[A-Z]\b)")


def find_citations(answer: str) -> list[str]:
    """Every section cited in square brackets. One bracket can hold several, as in
    "[MAN-CH500 §4.1, §7]", or say more than the section, as in "[MAN-PM7 §3.1, step 7]".
    Each section is returned on its own, so none of them skips the check that it is real."""
    found = []
    for inside in _BRACKET.findall(answer):
        doc = None
        for name, section in _CITED.findall(inside):
            if name:
                doc = name
            elif doc:
                section = re.sub(r"^App(?:\.|endix)\s?", "App. ", section).replace("§ ", "§")
                found.append(f"{doc} {section}")
    return found


def resolve_citation(cite: str, known_ids) -> str | None:
    """Maps a citation to a real section. A numbered paragraph inside a section, such as
    "MAN-IP200 §6.3", resolves to the section that contains it, "MAN-IP200 §6"."""
    cite = cite.rstrip(".")
    while True:
        if cite in known_ids:
            return cite
        if "§" not in cite or "." not in cite.split("§", 1)[1]:
            return None
        cite = cite.rsplit(".", 1)[0]
