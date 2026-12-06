# 1. The idea

[Back to the index](README.md)

## What it is

A copilot for the maintenance teams of a made-up 300-bed hospital, "Demo Regional Medical Center". It is a demo of how a generative AI assistant can sit on top of an enterprise asset management (EAM) system: the system that tracks a hospital's equipment, its work orders and its maintenance history.

## Three people, three jobs

| Who | What they ask | What they get back |
|---|---|---|
| A nurse | "The monitor in room 412 says network disconnected." | A work order against the right asset, its priority and response time, and what to do while waiting |
| A technician | "CH-3 tripped on E-34 again. What do I check first?" | The manual's procedure in order, with the section cited, plus that machine's own history |
| A manager | "What caused the most downtime in the last 12 months?" | Figures from two years of work orders, how they were measured, and the SQL that produced them |

Each role only gets the tools it needs. A nurse cannot run SQL. A manager cannot open work orders. Nobody, including the copilot, can edit or close an existing work order, because there is no tool for it.

## The one rule

**The model chooses and writes. Code decides.**

A language model is good at reading a messy request and working out what is being asked. It is not reliable enough to be the last word on patient safety. So the model picks which tools to call and writes the answer, and everything that must be right every time is done by plain code:

| Decision | Made by |
|---|---|
| Which tools a role can use | Code |
| The priority of a work order | Code, from the hospital's written policy |
| What SQL may run | Code: read-only, one SELECT, an allow-list of tables |
| Whether a citation is real | Code: it must exist and must have been retrieved in that conversation |
| Whether a call may be made at all | Code: a hard spending cap, checked before every call |

The clearest example is priority. The tool that opens a work order has no priority field. The model passes facts ("it is on a patient", "a spare is in place") and the policy rules in `copilot/priority.py` turn those facts into a priority. Nobody can talk the copilot into a different one, because the copilot never chose it.

## Why these choices

- **Amazon Bedrock**, because the role this demo was built for names it.
- **Claude Haiku 5.5 for building and testing, Claude Sonnet 5.5 once for comparison**, to produce a cost-against-quality scorecard and keep the whole project to a few dollars.
- **Synthetic data only.** No real hospital, vendor, brand or patient appears anywhere.
- **A hard spending cap in the application**, so a bug or a loop cannot run up a bill.

Next: [2. The made-up hospital](02-the-made-up-hospital.md)
