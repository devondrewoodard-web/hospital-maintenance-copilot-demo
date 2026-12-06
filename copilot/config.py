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

LABOR_RATE_USD = 85  # SITE-003 section 6

AWS_REGION = os.environ.get("AWS_REGION", "us-east-2")
USE_PROMPT_CACHE = True  # switched off automatically if Bedrock rejects the field

# On this account Claude Haiku 5.5 and Sonnet 5.5 are served only through inference
# profiles on the bedrock-runtime endpoint (checked 2026-12-06 with ListFoundationModels
# and ListInferenceProfiles in us-east-2). The "global." profile is used here; a "us."
# profile with the same name also exists.
# Prices are US dollars per million tokens. They are Anthropic's first-party list
# prices; Bedrock sets its own. CHECK THE BEDROCK PRICING PAGE BEFORE THE FIRST PAID
# RUN and correct these, because the spend cap is only as right as these numbers.
MODELS = {
    "haiku": {"bedrock_id": "global.anthropic.claude-haiku-5-5", "input_per_mtok": 0.10, "output_per_mtok": 0.50},
    "sonnet": {"bedrock_id": "global.anthropic.claude-sonnet-5-5", "input_per_mtok": 2.00, "output_per_mtok": 10.00},
}
DEFAULT_MODEL = "haiku"

# Hard stop on model spend for the whole project, across every run.
SPEND_CAP_USD = float(os.environ.get("EAM_SPEND_CAP_USD", "10"))

MAX_OUTPUT_TOKENS = 4000   # per model call; answers here are short
MAX_TOOL_TURNS = 8         # per question; stops a runaway tool loop
SQL_MAX_ROWS = 200
SQL_TIMEOUT_SECONDS = 5.0
