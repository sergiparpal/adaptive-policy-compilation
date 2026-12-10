"""
Every ask of `PLAN_FAMILY.md`, through the closed builders. **On the askers'
path.**

THE TEXTS ARE THE CLOSED PLANS', BYTE FOR BYTE (§0, *What it changes*). No text
is new, so hard rule 5 allows it, and `FA-g1` holds every digest to the Stage A
record that froze it:
  - **first match's**: `first_match.prompts.ask(arm, ticket, case)` at level 3,
    arm `q` or `r`. The two arms send the same messages, `PLAN_QUEUE_ALONE.md`'s
    plain prompt, and differ in the request alone;
  - **the compile's**: `manual.prompts.compile_messages(level)`, the system
    prompt of its level and the one user message;
  - **the reviewer's**: `reviewer.prompts.ask(ticket, case, reask)`,
    `PLAN_QUEUE_ALONE.md`'s plain prompt at level 1, a re-ask with the same
    messages.

AN ASK IS ONE PROMPT OF ONE MODEL. Its id is the model's key, a slash, and the
closed plan's own id for the same prompt:
  - `hy3/q:L3:17` and `deepseek/r:L3:17`, `first_match.prompts.ask_id`'s;
  - `hy3/C3:2`, the compile at level 3, its second ask of five;
  - `deepseek/q:L1:17`, `reviewer.prompts.ask_id`'s, and its re-ask
    `deepseek/q:L1:17:r1`.
**Its digest is `PLAN_QUEUE_ALONE.md`'s formula** over its system prompt and
its user message, the one first match's and the reviewer's Stage A records
froze. A compile's is the same formula over its two messages; `PLAN_MANUAL.md`
froze its system prompts' SHA-256 and its user message, and `FA-g1` holds each
to them.

NOTHING HERE TAKES A LABEL (§0, *Which side had the labels*). A builder receives
a model's key, a lane, a ticket's name and its case, a level, an ask's number or
a re-ask's, never a record's row. The policy reaches a prompt only as
`manual/levels.py`'s frozen text, through `queue_alone/prompts.py` and
`manual/prompts.py`: this module imports neither the oracle nor any name that
carries the policy in code (`tests/test_oracle_separation.py`).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass

from harness.domain import Case

from first_match import prompts as fm_prompts
from manual import prompts as m_prompts
from queue_alone import prompts as qprompts
from reviewer import prompts as rv_prompts

from . import plan

SEP = "/"


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def digest(system: str, user: str) -> str:
    """`PLAN_QUEUE_ALONE.md`'s formula, called."""
    return qprompts.digest(system, user)


# ---------------------------------------------------------------------------
# The ids
# ---------------------------------------------------------------------------

def compile_prompt(level: int, k: int) -> str:
    """`C3:2`: the compile at level 3, its second ask of five."""
    if level not in plan.COMPILE_LEVELS:
        raise ValueError(f"no compile level {level}: {plan.COMPILE_LEVELS}")
    if not 1 <= k <= plan.COMPILE_ASKS:
        raise ValueError(f"no compile ask {k}: 1 to {plan.COMPILE_ASKS}")
    return f"C{level}:{k}"


def prompt_id(lane: str, *, ticket: int | None = None, level: int | None = None,
              k: int | None = None) -> str:
    """The closed plan's id for a lane's prompt."""
    if lane in plan.FM_ARMS:
        return fm_prompts.ask_id(lane, ticket)
    if lane == "compile":
        return compile_prompt(level, k)
    if lane == "rv":
        return rv_prompts.prompt_id(ticket)
    raise ValueError(f"no lane {lane!r}: {plan.LANES}")


def ask_id(model: str, prompt: str, reask: int = 0) -> str:
    """A model's ask of a prompt, or its re-ask `reask`."""
    if model not in plan.KEYS:
        raise ValueError(f"no model {model!r}: {plan.KEYS}")
    if reask < 0 or reask > plan.MAX_REASKS:
        raise ValueError(f"no re-ask {reask}: at most {plan.MAX_REASKS}")
    return f"{model}{SEP}{prompt}" + (f":r{reask}" if reask else "")


# ---------------------------------------------------------------------------
# An ask
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Ask:
    """One ask of one model, frozen: its first, or a reviewer's re-ask."""
    id: str
    model: str
    lane: str
    prompt: str                    # the closed plan's id for the same prompt
    level: int
    ticket: int | None = None      # None for a compile
    case: Case | None = None
    k: int = 0                     # a compile's ask, 1 to 5; 0 elsewhere
    reask: int = 0

    @property
    def kind(self) -> str:
        return plan.KIND_OF_LANE[self.lane]

    def messages(self) -> list[dict[str, str]]:
        """The closed builder's messages."""
        if self.lane in plan.FM_ARMS:
            return fm_prompts.ask(self.lane, self.ticket, self.case).messages()
        if self.lane == "rv":
            return rv_prompts.ask(self.ticket, self.case, self.reask).messages()
        return [dict(m) for m in m_prompts.compile_messages(self.level)]

    @property
    def system(self) -> str:
        return self.messages()[0]["content"]

    @property
    def user(self) -> str:
        return self.messages()[1]["content"]

    @property
    def digest(self) -> str:
        m = self.messages()
        return digest(m[0]["content"], m[1]["content"])


def fm_ask(model: str, lane: str, ticket: int, case: Case) -> Ask:
    if lane not in plan.FM_ARMS:
        raise ValueError(f"no first-match arm {lane!r}: {plan.FM_ARMS}")
    p = prompt_id(lane, ticket=ticket)
    return Ask(id=ask_id(model, p), model=model, lane=lane, prompt=p, level=plan.FM_LEVEL,
               ticket=ticket, case=case)


def compile_ask(model: str, level: int, k: int) -> Ask:
    p = compile_prompt(level, k)
    return Ask(id=ask_id(model, p), model=model, lane="compile", prompt=p, level=level, k=k)


def rv_ask(model: str, ticket: int, case: Case, reask: int = 0) -> Ask:
    p = prompt_id("rv", ticket=ticket)
    return Ask(id=ask_id(model, p, reask), model=model, lane="rv", prompt=p,
               level=plan.RV_LEVEL, ticket=ticket, case=case, reask=reask)


def again(a: Ask, reask: int) -> Ask:
    """Ask a reviewer's ticket again, with the same messages. First match and the
    compile keep their retries within an ask, and no re-ask (§1)."""
    if a.lane != "rv":
        raise ValueError(f"{a.id}: only the reviewer's tickets are asked again")
    return rv_ask(a.model, a.ticket, a.case, reask)


# ---------------------------------------------------------------------------
# What a record says of the texts
# ---------------------------------------------------------------------------

def texts() -> dict[str, str]:
    """Every system prompt the plan sends, and the compile's user message."""
    out = {"first_match": fm_prompts.system_prompt(fm_prompts.PLAIN),
           "reviewer": rv_prompts.system_prompt(),
           "compile_user": m_prompts.COMPILE_USER}
    for lv in plan.COMPILE_LEVELS:
        out[f"compile_{lv}"] = m_prompts.compile_system_prompt(lv)
    return out


def digests() -> dict[str, str]:
    return {k: sha16(v) for k, v in texts().items()}


def fingerprint() -> str:
    t = texts()
    body = json.dumps([t[k] for k in sorted(t)], ensure_ascii=False)
    return hashlib.sha256(body.encode()).hexdigest()[:16]
