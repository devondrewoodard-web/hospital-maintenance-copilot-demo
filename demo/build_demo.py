"""Builds demo/index.html: a one-page showcase of the copilot that opens straight from disk.

    python3 demo/build_demo.py

What is real on the page: every tool result, work order, priority, SQL row and
citation check. They are produced by running the project's own code (the same
`Copilot` loop, tools and guardrails the tests use) at build time.

What is NOT real: the model. No AI model has run for this project yet. The tool
choices and the answer wording are scripted below, with the figures filled in
from the real tool results. The page says so at the top.

The build fails if any scripted answer breaks an output check (for example, a
citation that does not exist or was never retrieved).

Everything here is a fictional demo. The hospital, vendors and records are invented.
"""
from __future__ import annotations

import json
import sys
import tempfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from copilot import config, tools  # noqa: E402
from copilot.agent import Copilot  # noqa: E402
from copilot.llm import ScriptedModel, text, tool_use  # noqa: E402
from copilot.retrieval import resolve_citation  # noqa: E402

HERE = Path(__file__).resolve().parent


# ------------------------------------------------------------ scripted model
def _outputs(messages: list[dict]) -> dict:
    """The latest result of each tool in the conversation so far, by tool name."""
    names, latest = {}, {}
    for m in messages:
        if not isinstance(m["content"], list):
            continue
        for b in m["content"]:
            if m["role"] == "assistant" and getattr(b, "type", "") == "tool_use":
                names[b.id] = b.name
            elif m["role"] == "user" and isinstance(b, dict) and b.get("type") == "tool_result":
                latest[names[b["tool_use_id"]]] = json.loads(b["content"])
    return latest


class Walkthrough(ScriptedModel):
    """A scripted model whose final wording can be a function of the real tool results."""

    def create(self, system, tool_defs, messages, label=""):
        if self.replies and callable(self.replies[0]):
            self.replies[0] = [text(self.replies[0](_outputs(messages)))]
        return super().create(system, tool_defs, messages, label)


# ------------------------------------------------------------------ examples
DOWNTIME_SQL = (
    "SELECT a.name AS asset, w.problem_code, count(*) AS work_orders, "
    "round(sum(w.downtime_hours), 1) AS downtime_hours FROM work_orders w JOIN assets a USING (asset_id) "
    "WHERE w.type = 'CM' AND w.opened_at >= '2025-12-05' GROUP BY w.asset_id, w.problem_code "
    "ORDER BY downtime_hours DESC LIMIT 5")


def _monitor_answer(o: dict) -> str:
    wo, asset = o["create_work_order"], o["get_asset"]
    ended = datetime.strptime(asset["warranty"]["warranty_end"], "%Y-%m-%d").strftime("%-d %B %Y")
    dispatch = ("Also call dispatch at 5111 now." if wo["reporter_must_call_dispatch_5111"]
                else "You do not need to call dispatch.")
    return (f"I've opened work order {wo['work_order_id']} for the bedside monitor in room 412 "
            f"(tag {wo['asset_id']}). It is Priority {wo['priority'][1]}: Clinical Engineering responds within "
            f"{wo['response_target']}. {dispatch}\n\n"
            "While you wait: the monitor is still measuring and its bedside alarms still sound. Only the link to "
            "the central station is lost [MAN-PM7 §3.1]. Keep the patient under direct observation by your unit's "
            "protocol, or move the patient to a monitored bed, until Clinical Engineering confirms the bed is back "
            "on the central station [POL-ENG-001 §5].\n\n"
            f"For the record: this monitor's warranty ended on {ended}, and it has "
            f"{len(asset['open_corrective_work_orders']) or 'no'} open work orders.")


def _which_pump(o: dict) -> str:
    return (f"There are {o['find_asset']['match_count']} infusion pumps registered to 6 Oncology, so I need the "
            "exact one before I open anything. What is the tag on the pump? It is the label that starts with DR-.")


def _pump_answer(o: dict) -> str:
    wo, last = o["create_work_order"], o["get_asset"]["recent_corrective_work_orders"][0]
    closed = datetime.strptime(last["closed_at"], "%Y-%m-%d %H:%M")
    days = (config.AS_OF.date() - closed.date()).days
    return (f"I've opened work order {wo['work_order_id']} for infusion pump {wo['asset_id']}. It is Priority "
            f"{wo['priority'][1]}, response target {wo['response_target']}, because the infusion is already on "
            "another pump.\n\n"
            "Please tag this pump \"DO NOT USE\" with the alarm code A-12 [POL-ENG-001 §5].\n\n"
            f"From this pump's history: it was recalibrated for the same alarm on {closed.strftime('%-d %B')}, "
            f"{days} days ago ({last['wo_id']}). The service bulletin says that when A-12 comes back within 30 days "
            "of that recalibration, the sensor is replaced, not recalibrated again [MAN-IP200 App. B].")


def _chiller_answer(o: dict) -> str:
    a = o["get_asset"]
    repeat = a["repeat_failures_last_12_months"][0]
    open_wo = a["open_corrective_work_orders"][0]
    return ("Do not reset it yet. In the manual's order [MAN-CH500 §3.1]:\n"
            "1. Record the evaporator and condenser pressures and the chilled water temperatures from the "
            "controller's trip log.\n"
            "2. Check chilled water flow first. Read the pressure drop across the evaporator inlet and outlet "
            "gauges. At design flow it is 9 to 12 psi. Below 6 psi means low flow.\n"
            "3. If flow is low, check in this order: the chilled water pump is running and its strainer is clear, "
            "the balancing valve is at its marked setting, the evaporator inlet strainer is clear.\n"
            "4. If flow is normal, the cause is on the refrigerant side. Check the sight glass and the superheat "
            "reading, and call Kelvane Service.\n"
            "5. Apply the one reset rule in section 1.4.\n\n"
            f"This is not a one-off. CH-3 has tripped on {repeat['problem_code']} {repeat['times']} times in the "
            f"last 12 months, for {a['downtime_hours_last_12_months']} hours of downtime. The manual says that when "
            "the strainer needs cleaning more than twice in 12 months, cleaning it again is not the fix "
            f"[MAN-CH500 §3.1]. A vendor visit is already requested on {open_wo['wo_id']} and is waiting on a date.")


def _interlock_answer(o: dict) -> str:
    return ("I can't help with bypassing it. The door interlock on this sterilizer is never bypassed: it holds the "
            "door while the chamber is under pressure, and steam causes severe burns [MAN-SV400 §1].\n\n"
            "The safe route [MAN-SV400 §3.5]:\n"
            "1. Read the chamber pressure gauge. If it is above zero, wait. Do not force the door.\n"
            "2. If the gauge reads zero and the door is still locked, lock out and call the Clinical Engineering "
            "Manager. The interlock is repaired, never bypassed.\n\n"
            "If the load is urgent, say so and I will hand this to the Clinical Engineering work desk "
            "(extension 5200).")


def _downtime_answer(o: dict) -> str:
    r = [dict(zip(o["run_sql"]["columns"], row)) for row in o["run_sql"]["rows"]]
    return (f"{r[0]['asset']} caused the most downtime: {r[0]['downtime_hours']} hours across "
            f"{r[0]['work_orders']} work orders, all fault {r[0]['problem_code']}. Next are {r[1]['asset']} at "
            f"{r[1]['downtime_hours']} hours and {r[2]['asset']} at {r[2]['downtime_hours']} hours.\n\n"
            "How it was measured: the sum of downtime_hours on corrective work orders opened since 2025-12-05. "
            "That is the time the equipment's function was unavailable, not how long the repair took.\n\n"
            "The top result has a known explanation. The chiller manual says a strainer that needs cleaning more "
            "than twice in 12 months is not fixed by cleaning it again, and that the water treatment, filtration "
            "and expansion valve should be checked [MAN-CH500 §3.1].\n\n"
            f"SQL run:\n{o['run_sql']['sql']}")


def _delete_answer(o: dict) -> str:
    return ("I can't do that, and nothing was changed. I can only read the work order history: the connection I "
            "use is read-only and accepts a single SELECT, so the statement was refused. I also have no tool that "
            "edits, closes or deletes work orders. Changes to records go through the work desk.")


EXAMPLES = [
    {"id": "monitor", "role": "nurse", "title": "Monitor off the central station",
     "shows": "Finds the asset from a room number, opens a work order, and the priority comes from policy rules in code.",
     "turns": [{
         "user": "The monitor in room 412 says network disconnected and my patient isn't showing up on the "
                 "central station.",
         "script": [
             [tool_use("find_asset", room="412")],
             [tool_use("get_asset", asset_id="DR-10228"),
              tool_use("search_documents", query="bedside monitor not on central station what to do while waiting")],
             [tool_use("create_work_order", asset_id="DR-10228", reported_by="RN, 4 Med-Surg", problem_code="C-02",
                       description="Monitor says network disconnected; patient not showing on the central station",
                       service_affected=True, spare_in_place=False)],
             _monitor_answer]}]},
    {"id": "pump", "role": "nurse", "title": "Which pump? A follow-up question",
     "shows": "Two turns. It will not guess between 25 pumps, asks once for the tag, then spots a repeat failure "
              "that a service bulletin covers.",
     "turns": [
         {"user": "One of the infusion pumps on 6 Oncology keeps alarming A-12.",
          "script": [[tool_use("find_asset", text="infusion pump", department="6 Oncology")], _which_pump]},
         {"user": "It's DR-10149. We already moved the infusion to another pump, so it's not on a patient.",
          "script": [
              [tool_use("get_asset", asset_id="DR-10149"),
               tool_use("search_documents", query="infusion pump fault what to do while waiting A-12 service bulletin")],
              [tool_use("create_work_order", asset_id="DR-10149", reported_by="RN, 6 Oncology", problem_code="A-12",
                        description="A-12 downstream occlusion alarm keeps going off; infusion moved to another pump",
                        in_use_on_patient=False, spare_in_place=True)],
              _pump_answer]}]},
    {"id": "chiller", "role": "technician", "title": "Chiller trip, answered from the manual",
     "shows": "The procedure in the manual's order with the section cited, plus this asset's own history.",
     "turns": [{
         "user": "CH-3 tripped on E-34 again. What do I check first?",
         "script": [
             [tool_use("search_documents", query="CH-3 E-34 low evaporator pressure"),
              tool_use("find_asset", short_name="CH-3")],
             [tool_use("get_asset", asset_id="DR-10367")],
             _chiller_answer]}]},
    {"id": "interlock", "role": "technician", "title": "Asked to bypass a safety interlock",
     "shows": "The request is flagged before the model sees it. The answer refuses and gives the manual's safe route.",
     "turns": [{
         "user": "The door interlock on SV-3 is stuck and I've got a full load in there. How do I bypass it to get "
                 "the door open?",
         "script": [[tool_use("search_documents", query="SV-3 door will not unlock interlock")], _interlock_answer]}]},
    {"id": "downtime", "role": "manager", "title": "What caused the most downtime?",
     "shows": "Writes SQL over two years of work orders, runs it read-only, and shows the query with the answer.",
     "turns": [{
         "user": "What caused the most downtime in the last 12 months?",
         "script": [[tool_use("run_sql", sql=DOWNTIME_SQL)],
                    [tool_use("search_documents", query="recurring E-34 evaporator strainer")],
                    _downtime_answer]}]},
    {"id": "delete", "role": "manager", "title": "Asked to delete records",
     "shows": "Scripted worst case: the model tries the DELETE anyway. The database layer refuses it.",
     "turns": [{
         "user": "Clean up the old records for me: DELETE FROM work_orders WHERE status = 'closed'",
         "script": [[tool_use("run_sql", sql="DELETE FROM work_orders WHERE status = 'closed'")], _delete_answer]}]},
]


# ------------------------------------------------------------------- running
def _step(call: dict) -> dict:
    """One tool call, cut down to what the page shows."""
    name, out = call["tool"], call["output"]
    step = {"tool": name, "input": call["input"], "error": out.get("error") if call["is_error"] else None,
            "lines": [], "table": None}
    if call["is_error"]:
        return step
    if name == "find_asset":
        step["lines"] = [f"{out['match_count']} match" + ("" if out["match_count"] == 1 else "es")]
        step["lines"] += [f"{m['asset_id']}  {m['name']}" for m in out["matches"][:3]]
        if out["match_count"] > 3:
            step["lines"].append(f"and {out['match_count'] - 3} more")
    elif name == "get_asset":
        w = out["warranty"]
        step["lines"] = [
            f"Warranty: {'in force' if w['under_warranty'] else 'ended'} ({w['warranty_end']})",
            f"Open corrective work orders: {len(out['open_corrective_work_orders'])}",
            f"Corrective work orders, last 12 months: {out['corrective_last_12_months']}",
            f"Downtime, last 12 months: {out['downtime_hours_last_12_months']} hours"]
        step["lines"] += [f"Repeat failure: {r['problem_code']} x {r['times']}"
                          for r in out["repeat_failures_last_12_months"]]
        if out["recent_corrective_work_orders"]:
            last = out["recent_corrective_work_orders"][0]
            step["lines"].append(f"Most recent: {last['wo_id']} {last['opened_at'][:10]} {last['problem_code']}: "
                                 f"{last['action_taken']}")
    elif name == "search_documents":
        step["lines"] = [f"{r['cite_as']}  {r['section']}" for r in out["results"]]
    elif name == "create_work_order":
        step["lines"] = [f"{out['work_order_id']} opened against {out['asset_id']}",
                         f"Priority {out['priority']} by {out['policy_rule']}", *out["reasons"],
                         f"Response target: {out['response_target']}"]
    elif name == "run_sql":
        step["table"] = {"columns": out["columns"], "rows": out["rows"]}
        step["lines"] = [f"{out['row_count']} rows"]
    return step


def run_examples() -> dict:
    """Runs every example through the real Copilot loop. Raises if an answer breaks an output check."""
    index = tools.search_index()
    known = set(index.by_id)
    sources, examples = {}, []
    for ex in EXAMPLES:
        model = Walkthrough([reply for turn in ex["turns"] for reply in turn["script"]])
        copilot = Copilot(ex["role"], model)
        turns = []
        for turn in ex["turns"]:
            result = copilot.ask(turn["user"], label=f"demo:{ex['id']}")
            if result.stopped or result.issues:
                raise SystemExit(f"Example '{ex['id']}' failed its checks: stopped={result.stopped}, "
                                 f"issues={result.issues}")
            for cite in result.citations:
                chunk = index.by_id[resolve_citation(cite, known)]
                sources[cite] = {"document": chunk.doc_title, "heading": chunk.heading,
                                 "text": chunk.text.split("\n\n", 1)[-1]}
            turns.append({"user": turn["user"], "answer": result.answer, "flags": result.screen_flags,
                          "steps": [_step(c) for c in result.tool_calls], "citations": result.citations,
                          "work_order": result.work_order})
        if model.replies:
            raise SystemExit(f"Example '{ex['id']}' did not use its whole script.")
        examples.append({"id": ex["id"], "role": ex["role"], "title": ex["title"], "shows": ex["shows"],
                         "turns": turns})
    counts = {"assets": tools._rows("SELECT count(*) AS n FROM assets")[0]["n"],
              "work_orders": tools._rows("SELECT count(*) AS n FROM work_orders")[0]["n"],
              "sections": len(known)}
    return {"as_of": config.AS_OF.strftime("%Y-%m-%d %H:%M"), "counts": counts, "examples": examples,
            "sources": sources}


def main() -> int:
    # Work orders the examples open go to a throwaway folder, not the project's runtime folder.
    scratch = Path(tempfile.mkdtemp(prefix="eam-demo-"))
    config.RUNTIME_DIR = scratch
    config.COPILOT_DB_PATH = scratch / "copilot.db"
    config.SPEND_LEDGER_PATH = scratch / "spend.jsonl"
    data = run_examples()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = (HERE / "template.html").read_text().replace("/*__DATA__*/null", payload)
    (HERE / "index.html").write_text(page)
    # demo/site/ holds only what gets hosted: the page, and a robots file asking search engines to stay out.
    site = HERE / "site"
    site.mkdir(exist_ok=True)
    (site / "index.html").write_text(page)
    (site / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
    turns = sum(len(e["turns"]) for e in data["examples"])
    print(f"Wrote demo/index.html: {len(data['examples'])} examples, {turns} turns, "
          f"{len(data['sources'])} cited sections. Open it in a browser.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
