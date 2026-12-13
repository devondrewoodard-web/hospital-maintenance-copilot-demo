"""Settings for the copilot. Everything here is for a fictional demo hospital."""
from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_env_file(path: Path) -> None:
    """Reads KEY=value lines from .env into the environment. Real environment variables win."""
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env_file(ROOT / ".env")
DATA_DIR = ROOT / "data"
DOCS_DIR = ROOT / "docs"
RUNTIME_DIR = ROOT / "runtime"  # gitignored: spend ledger, work orders the copilot opens, logs

DB_PATH = DATA_DIR / "eam.db"
COPILOT_DB_PATH = RUNTIME_DIR / "copilot.db"
SPEND_LEDGER_PATH = RUNTIME_DIR / "spend.jsonl"

# "Now" for the demo. The data is generated as of this moment, so warranty and
# "last 12 months" answers stay the same on any day the demo is shown.
AS_OF = datetime(2026, 12, 5, 9, 0)
CE_DESK_OPEN = AS_OF.weekday() < 5 and 7 <= AS_OF.hour < 17  # SITE-002 section 1

LABOR_RATE_USD = 85  # SITE-003 section 6

# Which service the copilot reaches Claude through. "bedrock" (Amazon Bedrock) is the
# default; "anthropic" calls the Claude API directly with ANTHROPIC_API_KEY. Same models,
# same prompts, same spend cap. `copilot.llm.make_model` is the only place that reads it.
PROVIDERS = ("bedrock", "anthropic")
LLM_PROVIDER = os.environ.get("LLM_PROVIDER", "bedrock").strip().lower() or "bedrock"

# How documents are searched. "keyword" needs nothing installed. "rerank" takes the keyword
# search's best 20 sections and re-sorts them with a small model that runs on this machine
# (pip install -r requirements-search.txt). It is free to run and nothing leaves the laptop.
# evals/compare_search.py measures both.
SEARCH_MODES = ("keyword", "rerank")
SEARCH_MODE = os.environ.get("SEARCH_MODE", "keyword").strip().lower() or "keyword"
if SEARCH_MODE not in SEARCH_MODES:
    raise ValueError(f"SEARCH_MODE is '{SEARCH_MODE}'. Use one of: {', '.join(SEARCH_MODES)}.")
RERANK_MODEL = "Xenova/ms-marco-MiniLM-L-6-v2"   # about 80 MB, Apache 2.0
RERANK_CANDIDATES = 20
SEARCH_MODEL_DIR = ROOT / "runtime" / "search-models"

AWS_REGION = os.environ.get("AWS_REGION", "us-east-2")
USE_PROMPT_CACHE = True  # switched off automatically if an endpoint rejects the field

# On this account Claude Haiku 5.5 and Sonnet 5.5 are served only through inference
# profiles on the bedrock-runtime endpoint (checked 2026-12-06 with ListFoundationModels
# and ListInferenceProfiles in us-east-2). The "global." profile is used here; a "us."
# profile with the same name also exists.
# On the Claude API the same models use the bare IDs.
# Prices are US dollars per million tokens: the Claude API list prices (Haiku 5.5 is
# $0.10 / $0.50 for prompts up to 100K tokens; these prompts are far smaller). Bedrock
# sets its own: CHECK THE BEDROCK PRICING PAGE BEFORE THE FIRST PAID BEDROCK RUN, because
# the spend cap is only as right as these numbers.
MODELS = {
    "haiku": {"bedrock_id": "global.anthropic.claude-haiku-5-5", "anthropic_id": "claude-haiku-5-5",
              "input_per_mtok": 0.10, "output_per_mtok": 0.50},
    "sonnet": {"bedrock_id": "global.anthropic.claude-sonnet-5-5", "anthropic_id": "claude-sonnet-5-5",
               "input_per_mtok": 2.00, "output_per_mtok": 10.00},
}
DEFAULT_MODEL = "haiku"

# Hard stop on model spend for the whole project, across every run.
SPEND_CAP_USD = float(os.environ.get("EAM_SPEND_CAP_USD", "10"))

MAX_OUTPUT_TOKENS = 4000   # per model call; answers here are short
MAX_TOOL_TURNS = 8         # per question; stops a runaway tool loop
SQL_MAX_ROWS = 200
SQL_TIMEOUT_SECONDS = 5.0
