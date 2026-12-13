"""Model clients.

Claude can be reached two ways, picked by LLM_PROVIDER in .env (`make_model` reads it):

- "bedrock" (the default): Amazon Bedrock, through the Anthropic SDK's `AnthropicBedrock`
  client and a Bedrock API key in AWS_BEARER_TOKEN_BEDROCK. It reaches AWS and the key is
  accepted, but the new account refuses Anthropic models (403, quotas at 0), so no Bedrock
  call has completed yet.
- "anthropic": the Claude API directly, through the SDK's `Anthropic` client and
  ANTHROPIC_API_KEY. Same models, same request shape, same spend cap.

Both expose the same `create()` and `ping()`, so the rest of the app never knows which one
it has. Nothing here is proven until `python -m copilot check` passes on that route.

`ScriptedModel` plays back prepared replies. It costs nothing and lets the tool
loop, the guardrails and the spend cap be tested without any cloud account.
"""
from __future__ import annotations

import json
import os
from types import SimpleNamespace

from . import config
from .budget import Budget


class ModelUnavailable(RuntimeError):
    """The model could not be called. The message is safe to show a user."""


def _prompt_chars(system: str, tools: list[dict], messages: list[dict]) -> int:
    return len(system) + len(json.dumps(tools)) + len(json.dumps(messages, default=str))


def make_model(model_key: str | None = None, budget: Budget | None = None, provider: str | None = None,
               effort: str | None = None):
    """The one place the app gets a model. Provider: the argument, else LLM_PROVIDER, else bedrock."""
    provider = (provider or config.LLM_PROVIDER).strip().lower()
    model_key = model_key or config.DEFAULT_MODEL
    if model_key not in config.MODELS:
        raise ModelUnavailable(f"Unknown model '{model_key}'. Use one of: {', '.join(config.MODELS)}.")
    if provider == "bedrock":
        return BedrockModel(model_key, budget, effort=effort)
    if provider == "anthropic":
        return AnthropicModel(model_key, budget, effort=effort)
    raise ModelUnavailable(f"LLM_PROVIDER is '{provider}'. Use one of: {', '.join(config.PROVIDERS)}.")


class _ClaudeModel:
    """What both routes share: the request, prompt caching, the spend cap and the ledger."""

    provider = ""          # "bedrock" | "anthropic"
    service = ""           # how errors name the service
    id_field = ""          # which model ID in config.MODELS this route uses

    def __init__(self, model_key: str, budget: Budget | None, effort: str | None):
        self.model_key = model_key
        self.model_id = config.MODELS[model_key][self.id_field]
        self.budget = budget or Budget()
        self.effort = effort
        self.use_cache = config.USE_PROMPT_CACHE
        self.served_model: str | None = None
        self.client = self._client()

    def _client(self):  # pragma: no cover - each route builds its own
        raise NotImplementedError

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
        """One tiny call to prove credentials and model access. Costs a fraction of a cent."""
        self.budget.check(self.model_key, 200, 300)
        response = self._send(dict(model=self.model_id, max_tokens=300,
                                   messages=[{"role": "user", "content": "Reply with the single word: ready"}]),
                              cache=False)
        self._account(response, "ping")
        reply = " ".join(b.text for b in response.content if b.type == "text").strip()
        return {"provider": self.provider, "reply": reply, "asked_for": self.model_id, "served_by": response.model,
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
            raise ModelUnavailable(f"{self.service} rejected the request (400): {e}") from e
        except anthropic.AuthenticationError as e:
            raise ModelUnavailable(f"{self.service} rejected the credentials (401). {self.key_hint} [{e}]") from e
        except anthropic.PermissionDeniedError as e:
            raise ModelUnavailable(f"{self.service} refused this model (403). {self.refused_hint} Said: {e}") from e
        except anthropic.NotFoundError as e:
            raise ModelUnavailable(f"{self.service} has no model {self.model_id} here (404): {e}") from e
        except anthropic.RateLimitError as e:
            raise ModelUnavailable(f"Rate limited by {self.service} after the SDK's retries (429): {e}") from e
        except anthropic.APIStatusError as e:
            raise ModelUnavailable(f"{self.service} returned an error ({e.status_code}): {e}") from e
        except anthropic.APIConnectionError as e:
            raise ModelUnavailable(f"Could not reach {self.service}: {e}") from e
        except RuntimeError as e:  # AnthropicBedrock raises this when it finds no AWS credentials at all
            raise ModelUnavailable(f"No credentials found for {self.service}. {self.key_hint} [{e}]") from e

    def _account(self, response, label: str):
        self.served_model = getattr(response, "model", None)
        u = response.usage
        input_tokens = (u.input_tokens + (getattr(u, "cache_read_input_tokens", 0) or 0)
                        + (getattr(u, "cache_creation_input_tokens", 0) or 0))
        response.cost_usd = self.budget.record(self.model_key, input_tokens, u.output_tokens, label,
                                               provider=self.provider)
        response.billed_input_tokens = input_tokens
        return response


class BedrockModel(_ClaudeModel):
    provider = "bedrock"
    service = "Amazon Bedrock"
    id_field = "bedrock_id"
    key_hint = "Put a Bedrock API key in .env as AWS_BEARER_TOKEN_BEDROCK (see .env.example)."
    refused_hint = "The key is fine; the AWS account does not have access to the model yet."

    def __init__(self, model_key: str = config.DEFAULT_MODEL, budget: Budget | None = None,
                 region: str | None = None, effort: str | None = None):
        self.region = region or config.AWS_REGION
        super().__init__(model_key, budget, effort)

    def _client(self):
        try:
            from anthropic import AnthropicBedrock
        except ImportError as e:  # pragma: no cover - needs the SDK installed
            raise ModelUnavailable("The Anthropic SDK is not installed. Run: pip install -r requirements.txt") from e
        # A Bedrock API key in AWS_BEARER_TOKEN_BEDROCK is used if set; otherwise the
        # standard AWS chain (environment, profile or role).
        return AnthropicBedrock(aws_region=self.region)


class AnthropicModel(_ClaudeModel):
    provider = "anthropic"
    service = "the Claude API"
    id_field = "anthropic_id"
    key_hint = "Put an API key from platform.claude.com in .env as ANTHROPIC_API_KEY (see .env.example)."
    refused_hint = "Check that the API key's organization can use this model."

    def __init__(self, model_key: str = config.DEFAULT_MODEL, budget: Budget | None = None,
                 effort: str | None = None):
        super().__init__(model_key, budget, effort)

    def _client(self):
        try:
            from anthropic import Anthropic
        except ImportError as e:  # pragma: no cover - needs the SDK installed
            raise ModelUnavailable("The Anthropic SDK is not installed. Run: pip install -r requirements.txt") from e
        if not os.environ.get("ANTHROPIC_API_KEY", "").strip():
            raise ModelUnavailable(f"No Anthropic API key found. {self.key_hint}")
        return Anthropic()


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
