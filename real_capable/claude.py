"""
`capable`'s client: §2.4's request to Anthropic's own API, on its SDK.

**The SDK is loaded only to spend**: nothing imports it until `Asker` is built, so the checks,
the scoring and the suite run without it.

WHAT A REQUEST IS. The closed session's two messages, with the system prompt in the field
Anthropic's API has for it; adaptive thinking at high effort, with its summary; and the
budget. No temperature, which that API refuses, no tool, no cache and no other model to
answer in its place. It is streamed, because an answer this long can outlast a plain request.

WHO ASKS AGAIN. The SDK's own retries are off, so that every attempt is kept. `Asker` resends
a failed call twice with the same messages, and `reasoned_loop/protocol.py`'s `Live`, which
stands in front of it as in the loops, waits out a refusal for the rate. **A request that
Anthropic will not take stops the session at once**, and nothing of it is kept: no credit, a
key it does not know, a malformed request. It is read off the status and the error's type, and
never off the message, whose words can change.

WHAT IS KEPT OF AN ATTEMPT is `harness/call_record.py`'s fields, filled from Anthropic's
answer, and the identifier of the request. `finish_reason` says it in OpenRouter's words and
`native_finish_reason` in Anthropic's.

**This module is on the way to the model, and names no truth.**
"""

from __future__ import annotations

import json
import os
import time
from typing import Any, Callable

from authorship import run as erun
from first_match import ask as fm_ask
from harness.call_record import FIELDS

from . import plan

ENDED = {"end_turn": "stop", "stop_sequence": "stop", "max_tokens": "length",
         "model_context_window_exceeded": "length", "refusal": "content_filter"}
# What the API says of a request that the same request again will not mend.
WILL_NOT_TAKE = {"invalid_request_error", "authentication_error", "billing_error",
                 "permission_error", "not_found_error", "request_too_large"}
MAY_PASS = {408, 409, 429}             # the statuses under 500 that another try can mend
LIMITED = "rate_limit_error"


def request(messages: list[dict[str, Any]]) -> dict[str, Any]:
    """§2.4's, whole: what the SDK is called with."""
    system, *turns = messages
    return json.loads(json.dumps({
        "model": plan.MODELS[plan.CAPABLE], "max_tokens": plan.MAX_TOKENS,
        "system": system["content"], "messages": turns,
        "thinking": plan.THINKING, "output_config": plan.EFFORT}))


class CutShort(RuntimeError):
    """A stream that closed before the message's end. The SDK gives what had come, and it is
    no answer."""


# ---------------------------------------------------------------------------
# What came back
# ---------------------------------------------------------------------------

def blocks_of(message: Any) -> list[dict[str, Any]]:
    """The model's own turn, as it goes back to it if it is asked again."""
    out = []
    for b in message.content:
        said = b.to_dict(mode="json")
        said.pop("parsed_output", None)        # the SDK's, and no part of the answer
        out.append(said)
    return out


def text_of(blocks: list[dict[str, Any]]) -> str:
    return "".join(b.get("text") or "" for b in blocks if b.get("type") == "text")


def summary_of(blocks: list[dict[str, Any]]) -> str:
    return "\n".join(b["thinking"] for b in blocks
                     if b.get("type") == "thinking" and b.get("thinking"))


def attempt(message: Any, request_id: str | None) -> dict[str, Any]:
    usage = message.usage
    return dict.fromkeys(FIELDS) | {
        "generation_id": message.id, "provider": plan.PLACES[plan.CAPABLE],
        "model": str(message.model), "finish_reason": ENDED.get(message.stop_reason),
        "native_finish_reason": message.stop_reason, "prompt_tokens": usage.input_tokens,
        "completion_tokens": usage.output_tokens,
        "reasoning_tokens": getattr(getattr(usage, "output_tokens_details", None),
                                    "thinking_tokens", None),
        "request_id": request_id}


def kind(exc: BaseException) -> str:
    """An error by its class, as the other paid records keep it. One that arrives in the
    middle of a stream has no class of its own."""
    return plan.RATE_LIMITED if getattr(exc, "type", None) == LIMITED else type(exc).__name__


def will_not_take(exc: BaseException) -> bool:
    status = getattr(exc, "status_code", None) or 0
    return getattr(exc, "type", None) in WILL_NOT_TAKE or (
        400 <= status < 500 and status not in MAY_PASS)


# ---------------------------------------------------------------------------
# The client
# ---------------------------------------------------------------------------

class Recorder:
    """Every attempt leaves its fields behind. `take` is what `Live` asks of it."""

    def __init__(self, client: Any):
        self.client, self.attempts = client, []

    def send(self, messages: list[dict[str, Any]]) -> Any:
        got = dict.fromkeys(FIELDS) | {"request_id": None}
        try:
            with self.client.messages.stream(**request(messages)) as stream:
                message = stream.get_final_message()
                got = attempt(message, stream.request_id)
            if message.stop_reason is None:
                raise CutShort("the stream closed before the message's end")
        except Exception as exc:  # noqa: BLE001 — recorded, then raised as it was
            self.attempts.append(got | {"error": kind(exc), "request_id": getattr(
                exc, "request_id", None) or got["request_id"]})
            raise
        self.attempts.append(got)
        return message

    def take(self) -> list[dict[str, Any]]:
        out, self.attempts = self.attempts, []
        return out


def sdk_version() -> str | None:
    from importlib.metadata import PackageNotFoundError, version
    try:
        return version("anthropic")
    except PackageNotFoundError:
        return None


def client() -> Any:
    """Anthropic's, at Anthropic's address, whatever the environment says of another."""
    import anthropic
    return anthropic.Anthropic(base_url=plan.ANTHROPIC, max_retries=0)


class Asker:
    """What `Live` needs of an asker: `calls`, `sleep` and `ask`."""

    def __init__(self, sleep: Callable[[float], None] = time.sleep, sdk: Any = None):
        self.sleep, self.calls = sleep, Recorder(sdk or client())

    def ask(self, a: Any) -> dict[str, Any]:
        causes: list[str] = []
        last: Exception | None = None
        for wait in (0, *plan.CALL_RETRY_WAIT):
            if wait:
                self.sleep(wait)
            try:
                blocks = blocks_of(self.calls.send(a.messages()))
            except Exception as exc:  # noqa: BLE001 — recorded, then retried
                if will_not_take(exc):
                    raise erun.Outage(
                        f"Anthropic does not take a request: HTTP {exc.status_code}, "  # type: ignore[attr-defined]
                        f"{getattr(exc, 'type', None)}") from exc
                last = exc
                causes.append(fm_ask.CALL)
                continue
            return {"action": None, "payload": {"said": text_of(blocks), "blocks": blocks},
                    "keys": [], "reasoning": summary_of(blocks) or None, "retries": causes}
        raise fm_ask.AskFailed(f"{kind(last)} on every attempt", causes)


# ---------------------------------------------------------------------------
# Before anything is spent
# ---------------------------------------------------------------------------

def key_check(make: Callable[[], Any] = client) -> tuple[bool, str]:
    """Asks for the model's page, which is free. It shows that the key is taken, and not that
    there is credit behind it. Nothing it says carries the key."""
    if os.environ.get("ANTHROPIC_CUSTOM_HEADERS"):
        return False, "ANTHROPIC_CUSTOM_HEADERS is set, and would change every request"
    try:
        found = make().models.retrieve(plan.MODELS[plan.CAPABLE])
    except ImportError:
        return False, "Anthropic's SDK is not installed: pip install -r requirements.txt"
    except Exception as exc:  # noqa: BLE001 — no credential, or the network
        return False, f"Anthropic's API does not give the model's page ({type(exc).__name__})"
    if found.id != plan.MODELS[plan.CAPABLE]:
        return False, f"Anthropic's API gives another model's page: {found.id}"
    return True, "a credential Anthropic's API takes, for the model this plan asks"
