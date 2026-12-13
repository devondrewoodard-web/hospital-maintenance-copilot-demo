"""A step-by-step record of one answer: what ran, in what order, and how long each step took.

A trace holds names, timings, token counts, costs and error types. It never holds the
question, the answer or what was passed to a tool, so it can be kept and shared.

    python3 -m copilot trace        show the last real answer, step by step

Any code can add a step with `span(...)`. Outside a traced answer that does nothing.
"""
from __future__ import annotations

import json
import time
from collections import defaultdict
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
from statistics import median

from . import config

_active: ContextVar["Trace | None"] = ContextVar("copilot_trace", default=None)


class Trace:
    def __init__(self, label: str = "", role: str = "", model: str = ""):
        self.meta = {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                     "label": label, "role": role, "model": model}
        self.spans: list[dict] = []
        self._open: list[int] = []
        self._started = time.perf_counter()

    def _now_ms(self) -> float:
        return (time.perf_counter() - self._started) * 1000

    @contextmanager
    def active(self):
        token = _active.set(self)
        try:
            yield self
        finally:
            _active.reset(token)

    @contextmanager
    def span(self, name: str, kind: str = "step", **info):
        s = {"name": name, "kind": kind, "parent": self._open[-1] if self._open else None,
             "depth": len(self._open), "start_ms": round(self._now_ms(), 1), "ms": 0.0, "ok": True, **info}
        self.spans.append(s)
        self._open.append(len(self.spans) - 1)
        started = time.perf_counter()
        try:
            yield s
        except Exception as e:
            s.update(ok=False, error=type(e).__name__)
            raise
        finally:
            s["ms"] = round((time.perf_counter() - started) * 1000, 1)
            self._open.pop()

    def finish(self) -> dict:
        """Closes the trace. `self_ms` is a step's own time, without the steps inside it, so the
        slowest step is the one to fix and not just the one that contains it."""
        inside: dict[int, float] = defaultdict(float)
        for s in self.spans:
            if s["parent"] is not None:
                inside[s["parent"]] += s["ms"]
        for i, s in enumerate(self.spans):
            s["self_ms"] = round(max(s["ms"] - inside[i], 0.0), 1)
        slowest = max(self.spans, key=lambda s: s["self_ms"], default=None)
        return {**self.meta, "total_ms": round(self._now_ms(), 1),
                "slowest": {"name": slowest["name"], "ms": slowest["self_ms"]} if slowest else None,
                "failed": [s["name"] for s in self.spans if not s["ok"]], "spans": self.spans}


@contextmanager
def span(name: str, kind: str = "step", **info):
    """A step inside whatever answer is being traced now. Yields a dict to add details to."""
    trace = _active.get()
    if trace is None:
        yield {}
        return
    with trace.span(name, kind, **info) as s:
        yield s


def annotate(**info) -> None:
    """Adds details to the step that is running now."""
    trace = _active.get()
    if trace is not None and trace._open:
        trace.spans[trace._open[-1]].update(info)


# ------------------------------------------------------------ keep and read
def _path():
    return config.RUNTIME_DIR / "traces.jsonl"


def save(trace: dict) -> None:
    try:
        _path().parent.mkdir(parents=True, exist_ok=True)
        with open(_path(), "a") as f:
            f.write(json.dumps(trace) + "\n")
    except OSError:
        pass   # a full disk must not cost the user their answer


def last(n: int = 1) -> list[dict]:
    if not _path().exists():
        return []
    return [json.loads(line) for line in _path().read_text().splitlines()[-n:] if line.strip()]


def render(trace: dict, width: int = 32) -> str:
    """The trace as text, with a bar showing when each step ran."""
    total = max(trace["total_ms"], 0.1)
    lines = [f"{trace['label'] or 'answer'}  role={trace['role']}  model={trace['model']}  {total:,.0f} ms in total"]
    for s in trace["spans"]:
        start = min(int(s["start_ms"] / total * width), width - 1)
        size = max(1, min(round(s["ms"] / total * width), width - start))
        extra = [f"{k}={s[k]}" for k in ("input_tokens", "output_tokens", "cost_usd", "candidates", "fallback",
                                         "error") if s.get(k) not in (None, "", False)]
        lines.append(f"  {' ' * start}{'#' * size}{' ' * (width - start - size)} {s['ms']:>8,.0f} ms  "
                     f"{'  ' * s['depth']}{s['name']}{'' if s['ok'] else '  FAILED'}  {' '.join(extra)}".rstrip())
    if trace["slowest"]:
        lines.append(f"Slowest step: {trace['slowest']['name']} ({trace['slowest']['ms']:,.0f} ms, "
                     f"{100 * trace['slowest']['ms'] / total:.0f}% of the answer)")
    return "\n".join(lines)


def summarize(traces: list[dict]) -> list[dict]:
    """Where the time went across many answers, slowest step first."""
    times: dict[str, list[float]] = defaultdict(list)
    failed: dict[str, int] = defaultdict(int)
    for t in traces:
        for s in t["spans"]:
            times[s["name"]].append(s["self_ms"])
            failed[s["name"]] += not s["ok"]
    total = sum(sum(v) for v in times.values()) or 1.0
    rows = [{"step": name, "runs": len(v), "median_ms": round(median(v), 1), "longest_ms": round(max(v), 1),
             "share_of_time": round(sum(v) / total, 3), "failed": failed[name]} for name, v in times.items()]
    return sorted(rows, key=lambda r: -r["share_of_time"])
