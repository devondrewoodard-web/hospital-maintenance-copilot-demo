# 6. Where it stands

[Back to the index](README.md)

As of 12 December 2026.

## Finished and tested

| Part | Evidence |
|---|---|
| The synthetic hospital: 417 assets, 2,065 work orders | Rebuilds identically from a fixed seed |
| The document library: 10 manuals, 7 policies, 3 site documents, 184 sections | Every one bannered as fictional; a test checks it |
| Tools, priority rules, read-only SQL, search, screening, spending cap | 73 unit tests passing |
| Reranked document search | Right section first for 26 of 30 questions, up from 15; `evals/search_comparison.json` |
| The copilot with a real model, Claude Haiku 5.5 | 100 questions scored: 32 of 40 on the fresh 20, 139 of 160 on the main 80; `evals/published/` |
| Carrying on when a tool breaks, and a timed trace of every step | Unit-tested by breaking tools on purpose |
| MCP server | Unit-tested, and used once by Claude Code (Haiku 5.5) to answer a chiller question. Checked, not scored |
| Conversations with follow-up questions | Unit-tested, and one recorded with a real model |
| The showcase page, `demo/index.html` | Six recorded conversations with their marks; the build fails if a citation is not real |

## Not finished

| Part | State |
|---|---|
| The same runs through Amazon Bedrock | **Has not happened.** The code reaches Bedrock and the key is accepted, but AWS blocks every model call on the new account. The scored runs used the Claude API directly |
| Haiku 5.5 against Sonnet 5.5 | Not run |
| Vector search in Amazon S3 Vectors | Not built. Tested locally; it added nothing once reranking was in |
| Follow-up conversations in the scored set | Not added yet |
| A live screen where you type your own question | Not built. The showcase page plays recordings |

## What can honestly be said about it today

**True:**

- It answers with a real model, and the scores, the misses and every answer are published.
- On questions nothing was tuned on, it went from 58% to 80% after the fixes. That is 20 questions, one run per version.
- Priority, SQL safety, citation checking and the spending cap are enforced in code, with tests.
- All of the model runs together cost $0.79.

**Not true, so not claimed:**

- That it runs on Amazon Bedrock today.
- That 80% or 87% predicts how it would do in a real hospital. I wrote the questions, the manuals and the records for this demo, working with Claude.
- That it is safe to use. One of the 100 answers gave a seriously wrong safety instruction about a generator, and another gave the wrong number to call if someone is trapped in an elevator.
- That it uses vector search. It was tested and left out.
- That it is connected to a real EAM system, or has been reviewed by any hospital.

This is a demo built to show an approach to an EAM use case. It is not client work.
