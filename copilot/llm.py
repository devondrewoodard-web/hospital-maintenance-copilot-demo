"""Model clients.

`BedrockModel` calls Claude on Amazon Bedrock through the Anthropic SDK's
`AnthropicBedrock` client (the bedrock-runtime endpoint). It reaches the endpoint
and authenticates, but has NOT completed a call yet: the AWS account still refuses
Anthropic models (403). Nothing here is proven until `python -m copilot check` passes.

`ScriptedModel` plays back prepared replies. It costs nothing and lets the tool
loop, the guardrails and the spend cap be tested without any cloud account.
"""
from __future__ import annotations

import json
from types import SimpleNamespace

from . import config
from .budget import Budget


class ModelUnavailable(RuntimeError):
    """The model could not be called. The message is safe to show a user."""


def _prompt_chars(system: str, tools: list[dict], messages: list[dict]) -> int:
    return len(system) + len(json.dumps(tools)) + len(json.dumps(messages, default=str))


class BedrockModel:
    def __init__(self, model_key: str = config.DEFAULT_MODEL, budget: Budget | None = None,
                 region: str | None = None, effort: str | None = None):
        try:
            from anthropic import AnthropicBedrock
        except ImportError as e:  # pragma: no cover - needs the SDK installed
            raise ModelUnavailable("The Anthropic SDK is not installed. Run: pip install -r requirements.txt") from e
        self.model_key = model_key
        self.model_id = config.MODELS[model_key]["bedrock_id"]
        self.budget = budget or Budget()
        self.effort = effort
        self.use_cache = config.USE_PROMPT_CACHE
        self.served_model: str | None = None
        # A Bedrock API key in AWS_BEARER_TOKEN_BEDROCK is used if set; otherwise the
        # standard AWS chain (environment, profile or role).
        self.client = AnthropicBedrock(aws_region=region or config.AWS_REGION)

    def create(self, system: str, tools: list[dict], messages: list[dict], label: str = ""):
        # The cap is checked before the call, against this call's worst case.
        self.budget.check(self.model_key, _prompt_chars(system, tools, messages), config.MAX_OUTPUT_TOKENS)
        kwargs = dict(model=self.model_id, max_tokens=config.MAX_OUTPUT_TOKENS, system=system, tools=tools,
                      messages=messages)
        if self.effort:
            kwargs["output_config"] = {"effort": self.effort}
        response = self._send(kwargs)
        return self._account(response, label)

    def ping(self) -> dict:
        """One tiny call to prove credentials, region and model access. Costs a fraction of a cent."""
        self.budget.check(self.model_key, 200, 300)
        response = self._send(dict(model=self.model_id, max_tokens=300,
                                   messages=[{"role": "user", "content": "Reply with the single word: ready"}]),
                              cache=False)
        self._account(response, "ping")
        reply = " ".join(b.text for b in response.content if b.type == "text").strip()
        return {"reply": reply, "asked_for": self.model_id, "served_by": response.model,
                "input_tokens": response.billed_input_tokens, "output_tokens": response.usage.output_tokens,
                "cost_usd": response.cost_usd, "stop_reason": response.stop_reason}

    def _send(self, kwargs: dict, cache: bool = True):
        import anthropic

        try:
            if cache and self.use_cache:
                try:
                    return self.client.messages.create(**kwargs, cache_control={"type": "ephemeral"})
                except anthropic.BadRequestError as e:
                    if "cache_control" not in str(e):
                        raise
                    self.use_cache = False  # this endpoint does not take the top-level field; go on without it
            return self.client.messages.create(**kwargs)
        except anthropic.BadRequestError as e:
            raise ModelUnavailable(f"Bedrock rejected the request (400): {e}") from e
        except anthropic.AuthenticationError as e:
            raise ModelUnavailable(f"AWS credentials were rejected (401): {e}") from e
        except anthropic.PermissionDeniedError as e:
            raise ModelUnavailable("The AWS account refused this model (403). The key is fine; the account "
                                   f"does not have access to the model yet. AWS said: {e}") from e
        except anthropic.NotFoundError as e:
            raise ModelUnavailable(f"Model {self.model_id} was not found in this region (404): {e}") from e
        except anthropic.RateLimitError as e:
            raise ModelUnavailable("Rate limited by Bedrock after the SDK's retries (429).") from e
        except anthropic.APIStatusError as e:
            raise ModelUnavailable(f"Bedrock returned an error ({e.status_code}): {e}") from e
        except anthropic.APIConnectionError as e:
            raise ModelUnavailable(f"Could not reach Bedrock: {e}") from e
        except RuntimeError as e:  # the SDK raises this when it finds no AWS credentials at all
            raise ModelUnavailable("No AWS credentials found. Put a Bedrock API key in .env as "
                                   f"AWS_BEARER_TOKEN_BEDROCK (see .env.example). [{e}]") from e

    def _account(self, response, label: str):
        self.served_model = getattr(response, "model", None)
        u = response.usage
        input_tokens = (u.input_tokens + (getattr(u, "cache_read_input_tokens", 0) or 0)
                        + (getattr(u, "cache_creation_input_tokens", 0) or 0))
        response.cost_usd = self.budget.record(self.model_key, input_tokens, u.output_tokens, label)
        response.billed_input_tokens = input_tokens
        return response


# ---------------------------------------------------------------- offline
def text(s: str):
    return SimpleNamespace(type="text", text=s)


def tool_use(name: str, **args):
    return SimpleNamespace(type="tool_use", name=name, input=args, id="")


class ScriptedModel:
    """Returns prepared replies in order. Each reply is a list of text()/tool_use() blocks."""

    def __init__(self, replies: list[list], budget: Budget | None = None, model_key: str = "haiku",
                 input_tokens: int = 3000, output_tokens: int = 300):
        self.replies = list(replies)
        self.budget = budget
        self.model_key = model_key
        self.tokens = (input_tokens, output_tokens)
        self.calls: list[dict] = []
        self._n = 0

    def create(self, system: str, tools: list[dict], messages: list[dict], label: str = ""):
        if self.budget:
            self.budget.check(self.model_key, _prompt_chars(system, tools, messages), config.MAX_OUTPUT_TOKENS)
        if not self.replies:
            raise ModelUnavailable("ScriptedModel has no more replies.")
        blocks = self.replies.pop(0)
        for b in blocks:
            if b.type == "tool_use":
                self._n += 1
                b.id = f"toolu_scripted_{self._n}"
        self.calls.append({"system": system, "tools": [t["name"] for t in tools], "messages": list(messages)})
        stop = "tool_use" if any(b.type == "tool_use" for b in blocks) else "end_turn"
        cost = self.budget.record(self.model_key, *self.tokens, label) if self.budget else 0.0
        return SimpleNamespace(content=blocks, stop_reason=stop, cost_usd=cost,
                               billed_input_tokens=self.tokens[0],
                               usage=SimpleNamespace(input_tokens=self.tokens[0], output_tokens=self.tokens[1]))
