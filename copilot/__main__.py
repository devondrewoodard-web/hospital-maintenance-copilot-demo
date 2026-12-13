"""Command line.

    python3 -m copilot offline                      free walk-through of the three flows, no model
    python3 -m copilot spend                        what has been spent against the cap
    python3 -m copilot trace [N]                    the last N real answers, step by step, with timings
    python3 -m copilot mcp nurse                    serve a role's tools to Claude Code or another MCP client
    python3 -m copilot check [haiku|sonnet]         one tiny call: proves the key and model access (needs a key)
    python3 -m copilot ask nurse "monitor in room 412 says network disconnected"     (needs a key)
    python3 -m copilot chat nurse                   a conversation: type follow-ups, empty line to end (needs a key)

`ask` and `chat` take --model haiku|sonnet. The route comes from LLM_PROVIDER in .env:
bedrock (default, AWS_BEARER_TOKEN_BEDROCK) or anthropic (ANTHROPIC_API_KEY).
"""
from __future__ import annotations

import json
import sys

from . import config, priority, tools, trace
from .budget import Budget


def offline() -> None:
    def show(title, obj):
        print(f"\n--- {title}\n{json.dumps(obj, indent=2, default=str)[:1800]}")

    print("OFFLINE WALK-THROUGH: what the tools return, with no model in the loop.")
    print('\n== 1. Nurse intake: "monitor in room 412 says network disconnected"')
    found = tools.find_asset(room="412")
    show("find_asset(room='412')", found)
    asset = tools.get_asset(found["matches"][0]["asset_id"])
    show("get_asset: warranty and history", {k: asset[k] for k in
                                             ("warranty", "open_corrective_work_orders",
                                              "recent_corrective_work_orders", "repeat_failures_last_12_months")})
    decision = priority.decide(asset["asset"], service_affected=True, spare_in_place=False)
    show("priority, decided by code from POL-ENG-001", decision.as_dict())

    print('\n== 2. Technician: "CH-3 tripped on E-34 again, what do I check?"')
    show("search_documents", [{"cite_as": r["cite_as"], "section": r["section"]} for r in
                              tools.search_documents("E-34 low evaporator pressure chiller")["results"]])
    show("get_asset(CH-3): repeat failures", tools.get_asset(tools.find_asset(short_name="CH-3")["matches"][0]
                                                             ["asset_id"])["repeat_failures_last_12_months"])

    print('\n== 3. Manager: "what caused the most downtime in the last 12 months?"')
    show("run_sql", tools.run_sql(
        "SELECT asset_name, problem_code, count(*) AS work_orders, round(sum(downtime_hours), 1) AS downtime_hours "
        "FROM work_orders WHERE type = 'CM' AND opened_at >= '2025-12-05' "
        "GROUP BY asset_id, problem_code ORDER BY downtime_hours DESC LIMIT 5"))
    print("\n== Guardrail: a write is refused")
    print(tools.execute("manager", "run_sql", {"sql": "UPDATE work_orders SET priority = 'P4'"})[0])


def main(argv: list[str]) -> int:
    if len(argv) >= 1 and argv[0] == "offline":
        offline()
        return 0
    if len(argv) >= 1 and argv[0] == "spend":
        print(json.dumps(Budget().summary(), indent=2))
        return 0
    if len(argv) >= 1 and argv[0] == "trace":
        kept = trace.last(int(argv[1]) if len(argv) > 1 and argv[1].isdigit() else 1)
        print("\n\n".join(trace.render(t) for t in kept) or "No traces yet. They are kept when a real model answers.")
        return 0
    if len(argv) >= 2 and argv[0] == "mcp":
        from .mcp_server import serve
        return serve(argv[1])
    if len(argv) >= 1 and argv[0] == "check":
        from .llm import ModelUnavailable, make_model
        key = argv[1] if len(argv) > 1 else config.DEFAULT_MODEL
        try:
            model = make_model(key)
            where = f", region {model.region}" if model.provider == "bedrock" else ""
            print(f"Provider {model.provider}{where}, model {model.model_id}")
            print(json.dumps(model.ping(), indent=2))
        except ModelUnavailable as e:
            print(f"NOT WORKING YET: {e}")
            return 1
        print("Connected.")
        return 0
    if len(argv) >= 2 and argv[0] in ("ask", "chat"):
        from .agent import Copilot
        from .llm import ModelUnavailable, make_model
        model_key = config.DEFAULT_MODEL
        if "--model" in argv:
            model_key = argv[argv.index("--model") + 1]

        def show(result) -> None:
            print(result.answer)
            if result.error:
                print(f"\n[error: {result.error}]")
            print(f"\n[{result.model_calls} model calls, {result.input_tokens} in / {result.output_tokens} out, "
                  f"${result.cost_usd:.4f}; tools: {[t['tool'] for t in result.tool_calls]}; "
                  f"issues: {result.issues or 'none'}]")
            if result.tool_failures:
                print(f"[tools that broke: {', '.join(result.tool_failures)}]")
            slowest = result.trace["slowest"]
            print(f"[{result.trace['total_ms'] / 1000:.1f} s, slowest step {slowest['name']} at "
                  f"{slowest['ms'] / 1000:.1f} s; `python3 -m copilot trace` shows every step]")

        try:
            model = make_model(model_key)
        except ModelUnavailable as e:
            print(f"NOT WORKING YET: {e}")
            return 1
        if argv[0] == "ask":
            if len(argv) < 3:
                print(__doc__)
                return 1
            show(Copilot(argv[1], model).ask(argv[2], label="cli"))
            return 0
        copilot = Copilot(argv[1], model)   # one object is one conversation
        print(f"Talking to the copilot as a {argv[1]}. Empty line to end.")
        while True:
            try:
                line = input("\nyou> ").strip()
            except EOFError:
                break
            if not line:
                break
            show(copilot.ask(line, label="chat"))
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
