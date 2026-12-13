# How the Hospital Maintenance Copilot was built

Six short pages on what was built, in what order, and why. Read them in order, or jump to the one you need.

Everything in this project is a fictional demo. The hospital, vendors, manuals and records are invented, and nothing here is for use on real equipment.

| Page | What it covers |
|---|---|
| [1. The idea](01-the-idea.md) | What the copilot does, who it is for, and the one rule the design follows |
| [2. The made-up hospital](02-the-made-up-hospital.md) | The data generator, the patterns planted in it, and the manuals and policies |
| [3. How an answer is made](03-how-an-answer-is-made.md) | One request from start to finish: screening, tools, rules in code, checks |
| [4. How it is tested](04-how-it-is-tested.md) | The 100 test questions, the scoring, the results, and what testing has caught |
| [5. Connecting to Amazon Bedrock](05-connecting-to-bedrock.md) | What went wrong on a new AWS account and how each problem was diagnosed |
| [6. Where it stands](06-where-it-stands.md) | What is finished, what is not, and what can honestly be said about it |

## The short version

A nurse, a technician and a maintenance manager each ask the copilot something different. The nurse reports a broken device and gets a work order. The technician asks how to fix something and gets the manual's steps with the section cited. The manager asks about two years of history and gets figures with the SQL that produced them.

A language model reads the request, picks which tools to use and writes the answer. It does not get to decide anything that has to be right every time. Work order priority, what SQL may run, whether a citation is real and whether money may be spent are all decided by ordinary code that can be read and tested.

On 12 December 2026, Claude Haiku 5.5 answered 100 test questions. On the 20 it had never been tuned on, the finished version scored 32 of 40, up from 23 for the first version. Those runs used the Claude API directly; Amazon Bedrock is built in but AWS has not opened the new account to model calls yet. [Page 4](04-how-it-is-tested.md) has the results and [page 6](06-where-it-stands.md) has the exact state.

To see it, open the [live showcase page](https://devondrewoodard-web.github.io/hospital-maintenance-copilot-demo/), or `demo/index.html` in a browser.
