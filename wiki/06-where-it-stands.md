# 6. Where it stands

[Back to the index](README.md)

As of 6 December 2026.

## Finished and tested

| Part | Evidence |
|---|---|
| The synthetic hospital: 417 assets, 2,065 work orders | Rebuilds identically from a fixed seed |
| The document library: 10 manuals, 7 policies, 3 site documents, 184 sections | Every one bannered as fictional; a test checks it |
| Tools, priority rules, read-only SQL, search, screening, spending cap | 39 unit tests passing |
| Conversations with follow-up questions | Unit-tested with a scripted model |
| The 80-question test set and its scoring | Self-test passing: 80 of 80, 0 of 80, 3 of 80 |
| The showcase page, `demo/index.html` | Built from real tool results; the build fails if an answer breaks a check |

## Not finished

| Part | State |
|---|---|
| A real model answering | **Has not happened.** The code reaches Bedrock and the key is accepted, but the new AWS account's quota blocks every call |
| Vector search in Amazon S3 Vectors | Not built. Keyword search stands in for it |
| The scorecard: Haiku 5.5 against Sonnet 5.5 | Needs the model runs |
| Follow-up conversations in the scored test set | Not added yet |
| A live screen where you type your own question | Not built. The showcase page plays prepared examples |

## The order from here

1. AWS raises the quota. Accept the agreements for Haiku 5.5 and Sonnet 5.5.
2. Confirm Bedrock's prices and correct `copilot/config.py`.
3. Run one question end to end and fix whatever the first real call turns up.
4. Embed the 184 sections into S3 Vectors. Keep keyword search as the baseline to compare against.
5. Run the 80 questions on Haiku, grade, fix, rerun.
6. Run once on Sonnet and publish the scorecard.
7. Rebuild the showcase page with the model's real answers.

## What can honestly be said about it today

**True:**

- The data, documents, tools, safety rules, test set and showcase page are built and tested.
- Priority, SQL safety, citation checking and the spending cap are enforced in code, with tests.
- Every figure, work order and citation on the showcase page was produced by the project's code.
- The Bedrock connection was debugged down to an account quota, and the diagnosis is written up.

**Not true yet, so not claimed:**

- That a model has answered any question.
- Any accuracy, quality or cost figure. The estimate of 5 to 7 dollars is an estimate.
- That it works with vector search.
- That it is connected to a real EAM system, or has been reviewed by any hospital.

This is a demo built to show an approach to an EAM use case. It is not client work.
