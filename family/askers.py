"""
Each ask's asker, for each model (§2.5 to §2.7). **On the askers' path.**

THE REQUESTS ARE THE CLOSED PLANS', CALLED, WITH THE MODEL AND THE PIN REPLACED
(§0, *What it changes*). Each lane's request is built by the closed asker's own
`request`, handed a holder that carries this plan's model, and only its
`provider` is replaced by the model's pin, fallbacks off:
  - **first match's**, `q` and `r`: `first_match.ask.Asker.request`, the arm's
    settings, temperature 0, `response_format` on the first attempt;
  - **the compile's**: `manual.ask.Compiler.request`, its reasoning off, 16,000
    tokens, temperature 0, `response_format` on the first attempt. It pinned
    nothing; here it carries the pin;
  - **the reviewer's**: `placement.protocol.request_with`, which is
    `PLAN_REASONED_LOOP.md`'s request with the pin replaced, as
    `PLAN_REVIEWER.md` sent it.

THE RETRY IS BY CAUSE (§2.7), `PLAN_FIRST_MATCH.md`'s, and every asker runs it:
a failed call is retried with the same messages after a wait, and only a failed
parse with v1's retry message, which is rung 2's, `manual.prompts.RETRY_MSG`.
First match's asker and the reviewer's already do. **The compile's asker is
`manual.ask.Compiler` subclassed**: its request is the closed one, pin added,
and its loop is `first_match.ask.Asker.ask`, called in place of its own, which
retried any failure with the retry message. Its first attempt is unchanged.

EACH IS BEHIND `reasoned_loop.protocol.Live`, CALLED: one call in, one `Answer`
out, with what each attempt said about itself, and a call refused for the rate
on every attempt waited out through `PLAN_REASONED_LOOP.md`'s waits, then an
outage. `Live` hands an asker a request whose arm it does not read: each asker
here is bound to its lane when it is built.

EACH WORKER HOLDS ITS OWN (§2.5): an asker, a client and a recorder for each
model and lane a session asks, built by `worker`. No recorder is shared, so a
row's attempts are its own call's.

This module makes no call of its own: every request goes through a closed
asker's loop, whose client `harness.call_record` wraps.
"""

from __future__ import annotations

import json
import time
from typing import Any, Callable

from first_match import ask as fm_ask
from manual import ask as m_ask
from manual import plan as m_plan
from placement import protocol as pl_protocol
from reasoned_loop import plan as rl_plan
from reasoned_loop import protocol as rl_protocol

from . import plan

Sleep = Callable[[float], None]


def pinned(kwargs: dict[str, Any], pin: dict[str, Any]) -> dict[str, Any]:
    """A closed request with its provider replaced by `pin`, and nothing else."""
    out = dict(kwargs)
    out["extra_body"] = {**kwargs["extra_body"], "provider": json.loads(json.dumps(pin))}
    return out


def holder(model: str) -> Any:
    return type("Holder", (), {"model": model})()


# ---------------------------------------------------------------------------
# The requests, as module functions, so that `FA-g2` can read them without a
# client
# ---------------------------------------------------------------------------

def fm_request(key: str, lane: str, messages: list[dict], attempt: int) -> dict[str, Any]:
    """First match's request for `lane`, of model `key`, on its pin."""
    if lane not in plan.FM_ARMS:
        raise ValueError(f"no first-match arm {lane!r}: {plan.FM_ARMS}")
    kwargs = fm_ask.Asker.request(holder(plan.MODELS[key]), lane, messages, attempt)
    return pinned(kwargs, plan.PINS[key])


def compile_request(key: str, messages: list[dict], attempt: int) -> dict[str, Any]:
    """The compile's request, of model `key`, on its pin."""
    kwargs = m_ask.Compiler.request(holder(plan.MODELS[key]), messages, attempt)
    return pinned(kwargs, plan.PINS[key])


def rv_request(key: str, messages: list[dict], attempt: int) -> dict[str, Any]:
    """The reviewer's request, of model `key`, on its pin."""
    return pl_protocol.request_with(plan.PINS[key], plan.MODELS[key], rl_plan.PROTOCOL,
                                    messages, attempt)


def request(key: str, lane: str, messages: list[dict], attempt: int) -> dict[str, Any]:
    if lane in plan.FM_ARMS:
        return fm_request(key, lane, messages, attempt)
    if lane == "compile":
        return compile_request(key, messages, attempt)
    if lane == "rv":
        return rv_request(key, messages, attempt)
    raise ValueError(f"no lane {lane!r}: {plan.LANES}")


# ---------------------------------------------------------------------------
# The askers
# ---------------------------------------------------------------------------

class FirstMatch(fm_ask.Asker):
    """`PLAN_FIRST_MATCH.md`'s asker, bound to one arm, with the model and the
    pin replaced."""

    def __init__(self, key: str, lane: str, sleep: Sleep = time.sleep):
        if lane not in plan.FM_ARMS:
            raise ValueError(f"no first-match arm {lane!r}: {plan.FM_ARMS}")
        super().__init__(model=plan.MODELS[key], max_retries=plan.MAX_RETRIES, sleep=sleep)
        self.key, self.lane = key, lane
        self.name = f"openrouter-family-{lane}({self.model},{plan.PINS[key]['order'][0]})"

    def request(self, arm: str, messages: list[dict], attempt: int) -> dict[str, Any]:
        return fm_request(self.key, self.lane, messages, attempt)


class Compiler(m_ask.Compiler):
    """`PLAN_MANUAL.md`'s compiler, subclassed (§2.7): its request with the pin,
    and `PLAN_FIRST_MATCH.md`'s retry by cause in place of its own loop."""

    ask = fm_ask.Asker.ask         # the retry by cause, called and not copied

    def __init__(self, key: str, sleep: Sleep = time.sleep):
        super().__init__(model=plan.MODELS[key], max_retries=m_plan.COMPILE_MAX_RETRIES)
        self.key, self.lane, self.sleep = key, "compile", sleep
        self.name = f"openrouter-family-compile({self.model},{plan.PINS[key]['order'][0]})"

    def request(self, arm: str, messages: list[dict], attempt: int) -> dict[str, Any]:
        return compile_request(self.key, messages, attempt)


class Reviewer(pl_protocol.Asker):
    """`PLAN_REVIEWER.md`'s asker, `placement.protocol.Asker`, with the model and
    the pin replaced."""

    def __init__(self, key: str, sleep: Sleep = time.sleep):
        super().__init__(pin=plan.PINS[key], model=plan.MODELS[key],
                         max_retries=plan.MAX_RETRIES, sleep=sleep)
        self.key, self.lane = key, "rv"
        self.name = f"openrouter-family-rv({self.model},{self.pin['order'][0]})"


def asker(key: str, lane: str, sleep: Sleep = time.sleep) -> Any:
    """The asker of one model and lane. Built only after the gate, the key check
    and the blocking checks have spoken (`family/ask.py`)."""
    if key not in plan.KEYS:
        raise ValueError(f"no model {key!r}: {plan.KEYS}")
    if lane in plan.FM_ARMS:
        return FirstMatch(key, lane, sleep=sleep)
    if lane == "compile":
        return Compiler(key, sleep=sleep)
    if lane == "rv":
        return Reviewer(key, sleep=sleep)
    raise ValueError(f"no lane {lane!r}: {plan.LANES}")


def live(key: str, lane: str, sleep: Sleep = time.sleep) -> rl_protocol.Live:
    return rl_protocol.Live(asker(key, lane, sleep=sleep))


def lanes_of(session: str) -> tuple[str, ...]:
    """The lanes a session asks."""
    if session == "smoke":
        return plan.LANES
    kind = plan.KIND_OF_SESSION[session]
    return tuple(lane for lane in plan.LANES if plan.KIND_OF_LANE[lane] == kind)


def worker(session: str, sleep: Sleep = time.sleep) -> dict[tuple[str, str], rl_protocol.Live]:
    """One worker's askers: one for each model and lane the session asks."""
    return {(key, lane): live(key, lane, sleep=sleep)
            for key in plan.KEYS for lane in lanes_of(session)}
