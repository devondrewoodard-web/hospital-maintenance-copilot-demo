"""Hard spending cap.

Every model call is priced and written to a ledger file. Before each call the
worst case for that call is added to what has already been spent; if the total
would pass the cap, the call is refused. The ledger lives on disk, so the cap
holds across runs, not just inside one process.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from . import config


class BudgetExceeded(RuntimeError):
    """Raised instead of calling the model when the cap would be passed."""


def price(model_key: str, input_tokens: int, output_tokens: int) -> float:
    m = config.MODELS[model_key]
    return input_tokens / 1e6 * m["input_per_mtok"] + output_tokens / 1e6 * m["output_per_mtok"]


def estimate_chars_to_tokens(chars: int) -> int:
    """Deliberately high estimate (about 3 characters per token) for the pre-call check."""
    return chars // 3 + 1


class Budget:
    def __init__(self, cap_usd: float | None = None, ledger_path: Path | None = None):
        self.cap_usd = config.SPEND_CAP_USD if cap_usd is None else cap_usd
        self.ledger_path = ledger_path or config.SPEND_LEDGER_PATH

    def entries(self) -> list[dict]:
        if not self.ledger_path.exists():
            return []
        return [json.loads(line) for line in self.ledger_path.read_text().splitlines() if line.strip()]

    def spent(self) -> float:
        return sum(e["cost_usd"] for e in self.entries())

    def remaining(self) -> float:
        return self.cap_usd - self.spent()

    def check(self, model_key: str, prompt_chars: int, max_output_tokens: int) -> float:
        """Refuses the call if its worst case would pass the cap. Returns the worst case."""
        worst = price(model_key, estimate_chars_to_tokens(prompt_chars), max_output_tokens)
        spent = self.spent()
        if spent + worst > self.cap_usd:
            raise BudgetExceeded(
                f"Spend cap reached: ${spent:.4f} spent of ${self.cap_usd:.2f}, and this call could cost "
                f"up to ${worst:.4f}. No model call was made.")
        return worst

    def record(self, model_key: str, input_tokens: int, output_tokens: int, label: str = "",
               provider: str = "") -> float:
        """Writes one call to the ledger. Cached input tokens are passed in as input tokens
        and priced at the full input rate. That is well above the real price of reading from the cache and a
        little below the real price of writing to it (1.25 times), so a conversation of several calls is
        over-counted, not under-counted."""
        cost = price(model_key, input_tokens, output_tokens)
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.ledger_path, "a") as f:
            f.write(json.dumps({
                "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "model": model_key, "input_tokens": input_tokens, "output_tokens": output_tokens,
                "cost_usd": round(cost, 6), "label": label, "provider": provider,
            }) + "\n")
        return cost

    def summary(self) -> dict:
        by_model: dict[str, dict] = {}
        for e in self.entries():
            m = by_model.setdefault(e["model"], {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cost_usd": 0.0})
            m["calls"] += 1
            m["input_tokens"] += e["input_tokens"]
            m["output_tokens"] += e["output_tokens"]
            m["cost_usd"] = round(m["cost_usd"] + e["cost_usd"], 6)
        return {"cap_usd": self.cap_usd, "spent_usd": round(self.spent(), 6),
                "remaining_usd": round(self.remaining(), 6), "by_model": by_model}
