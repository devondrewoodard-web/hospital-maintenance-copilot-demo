# 5. Connecting to Amazon Bedrock

[Back to the index](README.md)

This page is a log of what happened when the project was first pointed at a brand-new AWS account, on 6 December 2026. Three different errors turned up, each with a different cause. It is written down because the diagnosis is reusable.

## The setup

- A new AWS account in us-east-2 (Ohio), with new-account credits
- A Bedrock API key stored in a local `.env` file that is never committed
- The Anthropic Python SDK's Bedrock client
- `python3 -m copilot check`, which makes one tiny call to prove the key, the region and model access

## Error 1: 404, "the model does not exist"

**Cause: the wrong endpoint.** The code was first written against a newer Bedrock endpoint. On this account, Claude Haiku 5.5 and Sonnet 5.5 are not served there in us-east-2 or us-east-1.

**How it was found.** Instead of guessing at model names, the account was asked what it could see. The same API key works for read-only listing calls:

| Call | What it showed |
|---|---|
| List models on the newer endpoint | Only one Claude model in us-east-2, and no 5.5 models in either region |
| `ListFoundationModels` on the standard endpoint | Haiku 5.5 and Sonnet 5.5 present, available through inference profiles only |
| `ListInferenceProfiles` | `global.anthropic.claude-haiku-5-5` and `us.anthropic.claude-haiku-5-5`, and the same for Sonnet |

**Fix.** The client in `copilot/llm.py` was switched to the standard `bedrock-runtime` endpoint, and `copilot/config.py` now uses the `global.` profile IDs.

## Error 2: 403, "not available for this account"

**Cause: the model's agreement had not been accepted.** The message suggests contacting AWS Sales, which is misleading. Asking the account about one model gave a precise answer:

| Field from `GetFoundationModelAvailability` | Value |
|---|---|
| Authorization | Authorized |
| Entitlement | Available |
| Region | Available |
| Agreement | **Not available** |

Sending one message to a model in the console playground accepts its agreement. After that was done for Claude Haiku 4.5, its agreement showed as available and the 403 for that model went away. Each model needs this once.

## Error 3: 429, "too many tokens per day"

**Cause: the new account's daily quota.** With the agreement accepted, the very first request to Claude Haiku 4.5 was refused as over the daily token limit, both in the console playground and by API. An Amazon model that needs no agreement gave the same error. A first request cannot be over a real limit, so the limit on this new account is at or near zero.

**Fix.** Only AWS can raise it, through a support case or a quota increase request. This is where the project is waiting.

## What to take from it

1. **Ask the account before guessing.** Listing models, profiles and availability is free and turned three vague errors into three specific causes.
2. **The three status codes meant three different things**: 404 was the endpoint, 403 was the agreement, 429 was the quota.
3. **None of the failed calls cost anything.** Nothing had been spent when this page was written. The scored runs came later and went through Anthropic's own API, not Bedrock; [page 6](06-where-it-stands.md) has their cost.
4. **Still to confirm before the first paid run on Bedrock**: Bedrock's own prices. The spending cap currently uses Anthropic's list prices, and it is only as accurate as those numbers.

Next: [6. Where it stands](06-where-it-stands.md)
