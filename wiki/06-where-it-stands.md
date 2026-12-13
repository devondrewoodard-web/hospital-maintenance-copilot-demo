# 6. Where it stands

[Back to the index](README.md)

As of 12 December 2026.

## Finished and tested

| Part | Evidence |
|---|---|
| The synthetic hospital: 417 assets, 2,065 work orders | Rebuilds identically from a fixed seed |
| The document library: 10 manuals, 7 policies, 3 site documents, 184 sections | Every one bannered as fictional; a test checks it |
| Tools, priority rules, read-only SQL, search, screening, spending cap | 59 unit tests passing |
| Reranked document search | Right section first for 26 of 30 questions, up from 15; `evals/search_comparison.json` |
| Carrying on when a tool breaks, and a timed trace of every step | Unit-tested by breaking tools on purpose |
| MCP server | Unit-tested, and used once by Claude Code (Haiku 5.5) to answer a chiller question. Checked by hand, not scored |
| Conversations with follow-up questions | Unit-tested with a scripted model |
| The 80-question test set and its scoring | Self-test passing: 80 of 80, 0 of 80, 3 of 80 |
| The showcase page, `demo/index.html` | Built from real tool results; the build fails if an answer breaks a check |

## Not finished

| Part | State |
|---|---|
| The copilot's own loop with a real model | **Has not happened.** The code reaches Bedrock and the key is accepted, but the new AWS account's quota blocks every call |
| Vector search in Amazon S3 Vectors | Not built. Tested locally; it added nothing once reranking was in |
| The scorecard: Haiku 5.5 against Sonnet 5.5 | Needs the model runs |
| Follow-up conversations in the scored test set | Not added yet |
| A live screen where you type your own question | Not built. The showcase page plays prepared examples |

## The order from here

1. AWS raises the quota. Accept the agreements for Haiku 5.5 and Sonnet 5.5.
2. Confirm Bedrock's prices and correct `copilot/config.py`.
3. Run one question end to end and fix whatever the first real call turns up.
4. Run the 80 questions on Haiku, grade, fix, rerun.
5. Run once on Sonnet and publish the scorecard.
6. Rebuild the showcase page with the model's real answers.

## What can honestly be said about it today

**True:**

- The data, documents, tools, safety rules, test set and showcase page are built and tested.
- Priority, SQL safety, citation checking and the spending cap are enforced in code, with tests.
- Every figure, work order and citation on the showcase page was produced by the project's code.
- The Bedrock connection was debugged down to an account quota, and the diagnosis is written up.

**Not true yet, so not claimed:**

- Any score. One real answer came through MCP and was checked by hand; that is a check that it works, not a result.
- Any accuracy, quality or cost figure. The estimate of 5 to 7 dollars is an estimate.
- That it uses vector search. It was tested and left out.
- That it is connected to a real EAM system, or has been reviewed by any hospital.

This is a demo built to show an approach to an EAM use case. It is not client work.
