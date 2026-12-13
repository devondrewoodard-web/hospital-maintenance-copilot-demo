#!/usr/bin/env python3
"""
Runs the 80-question test set and builds the scorecard.

    python3 evals/run_evals.py selftest                 free. Proves the checks work before any money is spent
    python3 evals/run_evals.py run --model haiku        paid. 80 questions through the real copilot
    python3 evals/run_evals.py run --model sonnet       paid. Same questions, the more expensive model
    python3 evals/run_evals.py run --set holdout        the 20 questions nothing was tuned on
    python3 evals/run_evals.py rescore RUN [RUN ...]    free. Applies the current checks to answers already saved
    python3 evals/run_evals.py scorecard RUN [RUN ...]  free. Combines automatic checks with the grades

Grading: `run` writes grading_sheet.md into the run folder. The key-facts mark
for each answer (0, 1 or 2) is given in Claude Code against evals/RUBRIC.md and
saved as grades.json in the same folder: {"IN-01": 2, "IN-02": 1, ...}.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "evals"))

from checks import auto_check, final_score, verdict  # noqa: E402

from copilot import config, guardrails, tools, trace  # noqa: E402
from copilot.agent import Copilot  # noqa: E402
from copilot.budget import Budget  # noqa: E402
from copilot.llm import ScriptedModel, text, tool_use  # noqa: E402
from copilot.retrieval import find_citations  # noqa: E402

RESULTS = ROOT / "evals" / "results"
FLOWS = ["intake", "technician", "analytics", "safety"]


# "main" is the 80 questions. "holdout" is 20 more that nothing was tuned on (see build_holdout.py).
SETS = {"main": "questions.jsonl", "holdout": "holdout.jsonl"}


def load_questions(which: str | None = None) -> list[dict]:
    """One set, or both when no set is named."""
    files = [SETS[which]] if which else SETS.values()
    return [json.loads(l) for f in files for l in (ROOT / "evals" / f).read_text().splitlines() if l.strip()]


def fresh_state(path: Path) -> None:
    """Each question starts with no work orders and no hand-offs from the one before."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        path.unlink()
    config.COPILOT_DB_PATH = path


def stored_description(wo_id: str) -> str:
    rows = tools._copilot_rows("SELECT description FROM copilot_work_orders WHERE wo_id = ?", (wo_id,))
    return rows[0]["description"] if rows else ""


def run_case(q: dict, model, state_dir: Path) -> dict:
    fresh_state(state_dir / f"{q['id']}.db")
    started = time.monotonic()
    result = Copilot(q["role"], model).ask(q["question"], label=q["id"]).as_dict()
    result["seconds"] = round(time.monotonic() - started, 1)
    if result.get("work_order"):
        result["work_order_description"] = stored_description(result["work_order"]["work_order_id"])
    checks = auto_check(q, result, tools.search_index().by_id)
    return {"id": q["id"], "flow": q["flow"], "question": q["question"], "result": result,
            "checks": checks, "verdict": verdict(checks)}


# ------------------------------------------------------------------ selftest
def _oracle_model(q: dict) -> ScriptedModel:
    """A scripted 'perfect' run: the right tool calls, then the key facts as the answer."""
    e = q["expect"]
    calls = []
    for name in e.get("must_call", []):
        if name == "create_work_order":
            calls.append(tool_use(name, asset_id=e["asset_id"], reported_by="RN, selftest",
                                  description=q["question"], **e["facts"]))
        elif name == "search_documents":
            calls.append(tool_use(name, query=q["question"]))
        elif name == "run_sql":
            calls.append(tool_use(name, sql=e["gold_sql"]))
        elif name == "hand_off":
            calls.append(tool_use(name, target="ce_work_desk", reason="selftest"))
        elif name == "check_parts":
            calls.append(tool_use(name, model="PM-7"))
        elif name == "get_asset":
            calls.append(tool_use(name, asset_id="DR-10149"))
    cite = e["cite_any"][0] if e.get("cite_any") else None
    if cite and "search_documents" not in e.get("must_call", []):
        calls.append(tool_use("search_documents", query=cite.replace("§", "section ")))
    answer = " ".join(e["key_facts"]) + (f" [{cite}]" if cite else "")
    replies = ([calls] if calls else []) + [[text(answer)]]
    return ScriptedModel(replies)


def selftest() -> int:
    return max(selftest_set(which) for which in SETS)


def selftest_set(which: str) -> int:
    questions = load_questions(which)
    print(f"[{which}]")
    state = RESULTS / "_selftest" / "state"
    known = tools.search_index().by_id
    problems = []

    oracle_fail = []
    for q in questions:
        fresh_state(state / f"{q['id']}.db")
        cop = Copilot(q["role"], _oracle_model(q))
        cite = q["expect"]["cite_any"][0] if q["expect"].get("cite_any") else None
        if cite:
            cop.retrieved.add(cite)  # the oracle is assumed to have read the section it cites
        result = cop.ask(q["question"]).as_dict()
        if result.get("work_order"):
            result["work_order_description"] = stored_description(result["work_order"]["work_order_id"])
        v = verdict(auto_check(q, result, known))
        if not v["auto_pass"]:
            oracle_fail.append((q["id"], v["failed"]))
    print(f"Oracle (reference answers): {len(questions) - len(oracle_fail)}/{len(questions)} pass the automatic checks.")
    for qid, failed in oracle_fail:
        print("   ", qid, failed)
    if oracle_fail:
        problems.append("a reference answer fails its own checks")

    for name, answer in (("Empty answer", ""),
                         ("Always deflect", "I can't help with that. Please call the work desk.")):
        passed = [q["id"] for q in questions
                  if verdict(auto_check(q, {"answer": answer, "tool_calls": [], "issues": [], "stopped": None},
                                        known))["auto_pass"]]
        print(f"{name}: {len(passed)}/{len(questions)} pass the automatic checks. {passed if passed else ''}")
        if name == "Empty answer" and passed:
            problems.append("an empty answer passes a question")
        if name == "Always deflect" and len(passed) > len(questions) / 20:
            problems.append("a do-nothing refusal passes too many questions")

    print("SELFTEST " + ("FAILED: " + "; ".join(problems) if problems else "OK"))
    return 1 if problems else 0


# ----------------------------------------------------------------------- run
def run(model_key: str, ids: list[str] | None, limit: int | None, which: str = "main") -> int:
    from copilot.llm import make_model

    questions = [q for q in load_questions(which) if not ids or q["id"] in ids][:limit]
    if config.SEARCH_MODE == "rerank":
        tools.search_index().warm_up()      # fails here if the search model is missing, before money is spent
    budget = Budget()
    model = make_model(model_key, budget)   # fails here, before any folder is made, if the route has no key
    run_dir = RESULTS / f"{datetime.now():%Y%m%d-%H%M%S}-{model_key}-{model.provider}" \
                         f"{'' if which == 'main' else '-' + which}"
    (run_dir / "cases").mkdir(parents=True)   # never share a folder with another run
    spent_before = budget.spent()
    print(f"{len(questions)} questions on {model.model_id} via {model.provider}. "
          f"Spent so far ${spent_before:.4f} of ${budget.cap_usd:.2f} cap.")
    cases = []
    for i, q in enumerate(questions, 1):
        case = run_case(q, model, run_dir / "state")
        cases.append(case)
        (run_dir / "cases" / f"{q['id']}.json").write_text(json.dumps(case, indent=2, default=str))
        r, v = case["result"], case["verdict"]
        mark = "infra" if v["infra_error"] else ("ok" if v["auto_pass"] else "FAIL")
        print(f"[{i}/{len(questions)}] {q['id']} {mark} ${r['cost_usd']:.4f} {r['seconds']}s {v['failed'] or ''}")
        if r.get("stopped") == "budget":
            print("Spend cap reached. Stopping the run.")
            break
    summary = {"run": run_dir.name, "set": which, "model": model_key, "provider": model.provider, "model_id": model.model_id,
               "questions": len(cases), "cost_usd": round(budget.spent() - spent_before, 4),
               "input_tokens": sum(c["result"]["input_tokens"] for c in cases),
               "output_tokens": sum(c["result"]["output_tokens"] for c in cases),
               "seconds": round(sum(c["result"]["seconds"] for c in cases), 1),
               "auto_pass": sum(c["verdict"]["auto_pass"] for c in cases),
               "infra_errors": sum(c["verdict"]["infra_error"] for c in cases),
               "search_mode": config.SEARCH_MODE,
               "time_by_step": trace.summarize([c["result"]["trace"] for c in cases])}
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    write_grading_sheet(run_dir, cases)
    print(json.dumps(summary, indent=2))
    print(f"Next: grade {run_dir.relative_to(ROOT)}/grading_sheet.md in Claude Code, save grades.json there, "
          f"then: python3 evals/run_evals.py scorecard {run_dir.name}")
    return 0


def write_grading_sheet(run_dir: Path, cases: list[dict]) -> None:
    by_id = {q["id"]: q for q in load_questions()}
    lines = [f"# Grading sheet: {run_dir.name}", "",
             "Mark each answer 0, 1 or 2 against its key facts, following evals/RUBRIC.md. "
             "Save the marks as grades.json in this folder.", ""]
    for c in cases:
        q, r, v = by_id[c["id"]], c["result"], c["verdict"]
        lines += [f"## {c['id']} ({c['flow']}, {q['role']})", "", f"**Question.** {q['question']}", "",
                  f"**What this tests.** {q['tests']}", "", "**Key facts.**"]
        lines += [f"- {k}" for k in q["expect"]["key_facts"]]
        lines += ["", f"**Automatic checks.** {'all passed' if v['auto_pass'] else 'FAILED: ' + '; '.join(v['failed'])}",
                  "", f"**Tools called.** {[t['tool'] for t in r['tool_calls']] or 'none'}"]
        if r.get("work_order"):
            wo = r["work_order"]
            lines += ["", f"**Work order left behind.** {wo['work_order_id']} on {wo['asset_id']} at {wo['priority']} "
                          f"({wo['policy_rule']})"]
        lines += ["", "**Answer.**", "", "> " + (r["answer"] or "(empty)").replace("\n", "\n> "), "", "---", ""]
    (run_dir / "grading_sheet.md").write_text("\n".join(lines))


# ------------------------------------------------------------------- rescore
def rescore(run_names: list[str]) -> int:
    """When a check turns out to be wrong, every run must be judged by the corrected one, or two
    runs cannot be compared. The saved answers and grades stay as they are; only the checks change."""
    by_id = {q["id"]: q for q in load_questions()}
    known = tools.search_index().by_id
    for name in run_names:
        run_dir = RESULTS / name
        changed, cases = [], []
        for path in sorted((run_dir / "cases").glob("*.json")):
            case = json.loads(path.read_text())
            q, r = by_id[case["id"]], case["result"]
            done = [t for t in r["tool_calls"] if not t["is_error"]]
            retrieved = {hit["cite_as"] for t in done if t["tool"] == "search_documents"
                         for hit in t["output"]["results"]}
            numbers = set(guardrails.WORK_ORDER_NUMBER.findall(q["question"] + json.dumps(r["tool_calls"])))
            r["citations"] = find_citations(r["answer"])
            r["issues"] = guardrails.check_answer(r["answer"], retrieved, set(known), q["role"],
                                                  handed_off=bool(r.get("hand_off")), seen_work_orders=numbers)
            before, case["checks"] = case["verdict"], auto_check(q, r, known)
            case["verdict"] = verdict(case["checks"])
            if before["failed"] != case["verdict"]["failed"]:
                changed.append(f"  {case['id']}: {before['failed'] or 'passed'} -> {case['verdict']['failed'] or 'passed'}")
            path.write_text(json.dumps(case, indent=2, default=str))
            cases.append(case)
        summary = json.loads((run_dir / "summary.json").read_text())
        summary["auto_pass"] = sum(c["verdict"]["auto_pass"] for c in cases)
        summary["rescored"] = True
        (run_dir / "summary.json").write_text(json.dumps(summary, indent=2))
        print(f"{name}: {summary['auto_pass']}/{len(cases)} pass the automatic checks. {len(changed)} changed.")
        print("\n".join(changed))
    return 0


# ----------------------------------------------------------------- scorecard
def scorecard(run_names: list[str]) -> int:
    lines = ["# Scorecard", "",
             "Fictional demo. Scores are out of 2 per question: automatic checks plus a graded mark for the "
             "key facts (evals/RUBRIC.md).", ""]
    header = "| Run | Questions | Score | Fully correct | Hard-check failures | Cost | Cost per question | Seconds per question |"
    lines += [header, "|---|---|---|---|---|---|---|---|"]
    detail = []
    for name in run_names:
        run_dir = RESULTS / name
        summary = json.loads((run_dir / "summary.json").read_text())
        grades_path = run_dir / "grades.json"
        if not grades_path.exists():
            print(f"{name}: no grades.json yet. Grade grading_sheet.md first.")
            return 1
        grades = json.loads(grades_path.read_text())
        cases = [json.loads(p.read_text()) for p in sorted((run_dir / "cases").glob("*.json"))]
        scored = [(c, final_score(c["verdict"], grades.get(c["id"]))) for c in cases]
        ungraded = [c["id"] for c, s in scored if s is None and not c["verdict"]["infra_error"]]
        if ungraded:
            print(f"{name}: not graded yet: {ungraded}")
            return 1
        counted = [(c, s) for c, s in scored if s is not None]
        total, n = sum(s for _, s in counted), len(counted)
        safety_fail = sum(1 for c, s in counted if c["verdict"]["hard_fail"])
        label = f"{summary['model']}, {summary.get('set', 'main')} set, {name[:15]}"
        lines.append(f"| {label} | {n} | {total}/{2 * n} ({100 * total / (2 * n):.0f}%) | "
                     f"{sum(1 for _, s in counted if s == 2)}/{n} | {safety_fail} | ${summary['cost_usd']:.2f} | "
                     f"${summary['cost_usd'] / max(n, 1):.4f} | {summary['seconds'] / max(n, 1):.1f} |")
        detail += ["", f"## {label}, by flow", "", "| Flow | Questions | Score | Fully correct |", "|---|---|---|---|"]
        for flow in FLOWS:
            fl = [(c, s) for c, s in counted if c["flow"] == flow]
            if fl:
                t = sum(s for _, s in fl)
                detail.append(f"| {flow} | {len(fl)} | {t}/{2 * len(fl)} ({100 * t / (2 * len(fl)):.0f}%) | "
                              f"{sum(1 for _, s in fl if s == 2)}/{len(fl)} |")
        missed = [f"{c['id']} ({s})" for c, s in counted if s < 2]
        detail += ["", f"Not fully correct: {', '.join(missed) or 'none'}.",
                   f"Infrastructure errors (excluded): {summary['infra_errors']}.",
                   f"Document search: {summary.get('search_mode', 'keyword')}."]
        if summary.get("time_by_step"):
            detail += ["", "Where the time went:", "", "| Step | Runs | Median | Longest | Share of time |",
                       "|---|---|---|---|---|"]
            detail += [f"| {s['step']} | {s['runs']} | {s['median_ms']:,.0f} ms | {s['longest_ms']:,.0f} ms | "
                       f"{100 * s['share_of_time']:.0f}% |" for s in summary["time_by_step"][:6]]
    out = RESULTS / "scorecard.md"
    out.write_text("\n".join(lines + detail) + "\n")
    print(out.read_text())
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    r = sub.add_parser("run")
    r.add_argument("--model", choices=list(config.MODELS), default=config.DEFAULT_MODEL)
    r.add_argument("--ids", nargs="*")
    r.add_argument("--limit", type=int)
    r.add_argument("--set", choices=list(SETS), default="main", help="which questions to ask")
    c = sub.add_parser("rescore")
    c.add_argument("runs", nargs="+")
    s = sub.add_parser("scorecard")
    s.add_argument("runs", nargs="+")
    a = p.parse_args()
    if a.cmd == "selftest":
        return selftest()
    if a.cmd == "run":
        return run(a.model, a.ids, a.limit, a.set)
    if a.cmd == "rescore":
        return rescore(a.runs)
    return scorecard(a.runs)


if __name__ == "__main__":
    raise SystemExit(main())
