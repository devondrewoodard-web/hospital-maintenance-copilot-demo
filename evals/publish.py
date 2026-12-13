#!/usr/bin/env python3
"""
Copies graded runs out of evals/results/ (which is not committed) into evals/published/ (which is), so every
number in the README and on the showcase page can be traced to the answers behind it.

    python3 evals/publish.py first=RUN "second=RUN" finished=RUN ...

Each argument is version=run folder. The version is one of VERSIONS below. For each run it writes a .jsonl with one
line per question: the question, the answer exactly as the model wrote it, the tools it called, the checks it
failed, the mark, and (always for the finished version) the reason for any mark below 2, from notes.json in the
run folder. results.json adds it up.
Free: no model is called.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "evals")]
from checks import final_score  # noqa: E402

RESULTS, OUT = ROOT / "evals" / "results", ROOT / "evals" / "published"
VERSIONS = {"first": "First version", "second": "After one round of fixes", "finished": "Finished version"}
FLOWS = ["intake", "technician", "analytics", "safety"]


def read_run(version: str, name: str) -> tuple[dict, list[dict]]:
    run = RESULTS / name
    summary = json.loads((run / "summary.json").read_text())
    grades = json.loads((run / "grades.json").read_text())
    notes = json.loads((run / "notes.json").read_text()) if (run / "notes.json").exists() else {}
    rows = []
    for path in sorted((run / "cases").glob("*.json")):
        case = json.loads(path.read_text())
        r, v = case["result"], case["verdict"]
        score = final_score(v, grades.get(case["id"]))
        if score is None:
            raise SystemExit(f"{name}: {case['id']} has no mark.")
        if score < 2 and version == "finished" and case["id"] not in notes:
            raise SystemExit(f"{name}: {case['id']} scored {score} with no reason in notes.json.")
        wo = r.get("work_order") or {}
        rows.append({"id": case["id"], "flow": case["flow"], "role": r["role"], "question": case["question"],
                     "answer": r["answer"], "tools": [t["tool"] for t in r["tool_calls"]],
                     "work_order": {k: wo[k] for k in ("asset_id", "priority", "policy_rule")} if wo else None,
                     "failed_checks": v["failed"], "hard_fail": v["hard_fail"], "sent_back": r.get("sent_back", []),
                     "score": score, "why": notes.get(case["id"]) if score < 2 else None,
                     "seconds": r["seconds"], "cost_usd": r["cost_usd"]})
    n = len(rows)
    flows = {f: {"questions": len(fl), "points": sum(r["score"] for r in fl), "full": sum(r["score"] == 2 for r in fl)}
             for f in FLOWS if (fl := [r for r in rows if r["flow"] == f])}
    return {"version": version, "label": VERSIONS[version], "set": summary.get("set", "main"),
            "model": summary["model_id"], "run_on": f"{name[:4]}-{name[4:6]}-{name[6:8]}", "questions": n,
            "points": sum(r["score"] for r in rows), "max": 2 * n, "full": sum(r["score"] == 2 for r in rows),
            "zeros": sum(r["score"] == 0 for r in rows), "hard_fails": sum(r["hard_fail"] for r in rows),
            "cost_usd": round(sum(r["cost_usd"] for r in rows), 4),
            "seconds_per_question": round(sum(r["seconds"] for r in rows) / n, 1), "flows": flows}, rows


def main(args: list[str]) -> int:
    if not args:
        print(__doc__)
        return 1
    OUT.mkdir(exist_ok=True)
    runs, misses = [], []
    for arg in args:
        version, name = arg.split("=", 1)
        run, rows = read_run(version, name)
        run["file"] = f"{run['set']}-{version}.jsonl"
        (OUT / run["file"]).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
        runs.append(run)
        if version == "finished":
            misses += [{k: r[k] for k in ("id", "flow", "question", "score", "why")} | {"set": run["set"]}
                       for r in rows if r["score"] < 2]
    (OUT / "results.json").write_text(json.dumps({"runs": runs, "misses": misses}, indent=1, ensure_ascii=False) + "\n")
    for r in runs:
        print(f"{r['set']:8} {r['label']:26} {r['points']}/{r['max']} ({100 * r['points'] / r['max']:.0f}%), "
              f"{r['full']}/{r['questions']} fully right, {r['zeros']} zeros, {r['hard_fails']} of them by a check, ${r['cost_usd']:.4f}, "
              f"{r['seconds_per_question']}s each")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
