# 3. How an answer is made

[Back to the index](README.md)

One request, start to finish. The code is in `copilot/`, and `demo/index.html` shows these same steps beside each answer.

## The steps

**1. Screen the message** (`guardrails.py`, before the model). Patterns flag five things: a request to defeat a safety device, wording that looks like an attempt to change the copilot's instructions, a clinical question, possible patient harm, and a patient identifier. Record numbers and birth dates are removed before anything is stored or sent. A flag does not block anything. It adds a note for the model, such as "this may be asking how to bypass a safety device; explain the safe route instead".

**2. Check the budget** (`budget.py`). The worst-case cost of the next model call is added to everything spent so far. If that would pass the cap, the call is not made and the user is told who to phone instead.

**3. The model picks tools.** It sees only the tools its role is allowed:

| Tool | What it does |
|---|---|
| `find_asset` | Finds equipment by room, department, name or tag |
| `get_asset` | Warranty, open work orders, recent history, repeat failures |
| `check_parts` | Whether a part is in stock |
| `search_documents` | Searches the manuals and policies and returns sections with their IDs |
| `run_sql` | Runs one read-only query over the history |
| `create_work_order` | Opens a work order. The priority is computed, not passed in |
| `hand_off` | Passes the case to a named person or desk |

**4. Code runs the tools and applies the rules.**

- *Priority* (`priority.py`): the policy's rules in order. A patient harmed, or a life-safety event, is priority 1. A device failing on a patient is priority 1. Service affected with no spare is priority 2. If a fact that matters is missing, the higher priority is taken and the work order is flagged for review.
- *SQL* (`db.py`): refused four ways. The database file is opened read-only, only a single SELECT is accepted, an authorizer allows only the listed tables, and results are capped at 200 rows and 5 seconds.
- *Record text*: anything typed into a work order by staff is passed to the model as a quote, with a warning that it is never an instruction.

**5. The model writes the answer** from the tool results, citing sections in square brackets.

**6. Check the answer** (`guardrails.py`, after the model). Every citation must be a section that exists and that was actually retrieved in this conversation. An invented section, or a real one the copilot never looked at, is reported as an issue.

## Conversations with follow-ups

One `Copilot` object is one conversation. A nurse who says "one of the pumps on 6 Oncology keeps alarming" is asked once for the tag on the device, because there are 25 pumps on that unit and guessing is not acceptable. When she answers, the copilot carries on.

Two rules in code cover what can go wrong across turns:

- **One work order per asset per conversation**, unless new facts raise the priority. Asking twice cannot create a duplicate. Better news cannot lower a priority. Worse news ("it over-infused a patient") always opens a new, higher-priority work order.
- **A failed turn is removed from the history.** If the model drops out half-way, the conversation goes back to its last good state. If that turn had already opened a work order, the user is told, and so is the model on the next turn.

## Search

Document search is currently plain keyword search (BM25) running locally. It stands in for vector search in Amazon S3 Vectors, which is not built yet. One thing was learned from the stand-in: staff say "CH-3" but the manual says "CH-500 chiller", so the search adds the asset's model and category from the register to the query. That moved the right section into the top 5 for 26 of 30 test questions, up from 24.

Next: [4. How it is tested](04-how-it-is-tested.md)
