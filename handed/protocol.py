"""
The three arms of `PLAN_HANDED.md`, at level 2 (§5.2, §5.3): their texts, their
proposers and their escalations. Everything here is a closed plan's, called,
with one change: level 2's system prompt, the prose, where the closed proposers
send level 3's rules or level 1's catalogue.

THE TEXTS ARE THE CLOSED PLANS', BYTE FOR BYTE, AND ONLY THEIR COMBINATION IS
NEW (§0, hard rule 5).

  * **The system prompt** is `manual.prompts.loop_system_prompt(2)`, the one
    `PLAN_MANUAL.md`'s loops at level 2 sent.
  * **`c`** sends v2b's paragraph, `reasoned_loop.protocol.BLIND_BASE`, at every
    first call: `PLAN_PLACEMENT.md`'s v1c.
  * **`d`** sends, at the first call of an escalation whose cause is a reported
    ERROR, `PLAN_REPORTED.md`'s v1r notice in place of v2b's paragraph: the review
    paragraph, the queue the engine sent the ticket to, and the rule that decided
    it, filled by `reported.protocol` from the engine's decision.
  * **`l`** sends, at the first call of an escalation whose cause is a reported
    ERROR, v2b's paragraph and after it `PLAN_CORRECTIONS.md`'s report, which
    names the ticket's true queue.
  * **The placement call** repeats the conversation, so it carries the arm's
    paragraph too, then v1c's placement message. The retry message is v1's.

THE PROPOSERS.

  * **`c` and `l`** are `corrections.protocol.Reporting`, the proposer of that
    plan's arms `N` and `L`, with its `system` set to level 2's. Without a report
    it sends v1c's messages under its `system`; at a case its `reports` names, the
    report after v2b's paragraph. Only `l`'s escalation writes `reports`.
  * **`d`** is `reported.protocol.Stamped`, v1r's proposer, whose messages are
    built by `reported.protocol.messages_for` and then given level 2's system
    prompt by `at`. `at` refuses messages whose system prompt is not level 3's,
    so nothing else of reported's messages can change unseen.
  * **`system` is a class attribute**, as `corrections/protocol.py` made it, so
    that `HD-g2` can set it back to a closed plan's and replay that plan's runs
    through the class.

THE ESCALATIONS. `c`'s is `placement.protocol.propose_v1c`. `d`'s is
`reported.protocol.propose_v1r`, which hands the proposer the engine's decision
at a reported error and clears it after. `l`'s is
`corrections.loop.propose_for` for that plan's arm `L`, which writes the reported
case's corpus label into `reports` at a reported error: `PLAN_CORRECTIONS.md`'s
one route, and the only one by which a label reaches a prompt here.

WHAT NONE OF THEM READS. The policy, in code or by name. The labels reach arm
`l`'s prompt by the route above, handed in by the loop, and arm `d`'s notice is
read off the engine.
"""

from __future__ import annotations

import hashlib
import json
import time
from typing import Any, Callable, Sequence

from harness.domain import Case

from corrections import loop as c_loop
from corrections import plan as c_plan
from corrections import protocol as cprotocol
from manual import prompts as mprompts
from placement import loop as pl_loop
from placement import protocol as pl_protocol
from reasoned_loop import protocol as p
from reported import protocol as rprotocol

from . import plan

SYSTEM_PROMPT = mprompts.loop_system_prompt(plan.LEVEL)
LEVEL3_SYSTEM_PROMPT = p.SYSTEM_PROMPT        # v1c's and v1r's, which level 2's replaces
LEVEL1_SYSTEM_PROMPT = cprotocol.SYSTEM_PROMPT   # arm L's, which level 2's replaces
BLIND_BASE = p.BLIND_BASE
PLACEMENT_TEMPLATE = p.PLACEMENT_TEMPLATE
RETRY_MSG = p.RETRY_MSG
REPORT = cprotocol.REPORT
NOTICE_TEMPLATE = rprotocol.TEMPLATE
NOTICE_KEYS = rprotocol.NOTICE_KEYS


class NotTheSystemPrompt(ValueError):
    """Messages whose system prompt is not the one level 2's replaces. Nothing
    is sent."""


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def at(system: str, messages: list[dict[str, str]]) -> list[dict[str, str]]:
    """`messages` with their system prompt replaced by `system`. The first
    message must be level 3's system prompt, as `reported.protocol` builds
    every call's."""
    if not messages or messages[0] != {"role": "system", "content": LEVEL3_SYSTEM_PROMPT}:
        raise NotTheSystemPrompt("the first message is not level 3's system prompt")
    return [{"role": "system", "content": system}] + [dict(m) for m in messages[1:]]


# ---------------------------------------------------------------------------
# The texts
# ---------------------------------------------------------------------------

def texts(arm: str) -> dict[str, str]:
    """The texts an arm sends: level 2's system prompt and v1c's other three; in
    `d` the notice's three parts, and in `l` the report's template."""
    plan.stream(arm, None)                     # refuses an arm the plan does not have
    out = {"system_prompt": SYSTEM_PROMPT, "blind_base": BLIND_BASE,
           "placement_template": PLACEMENT_TEMPLATE, "retry_message": RETRY_MSG}
    if arm == plan.DECIDED:
        out.update(NOTICE_KEYS)
    if arm == plan.LABELLED:
        out["report"] = REPORT
    return out


def digests(arm: str) -> dict[str, str]:
    return {k: sha256(v)[:16] for k, v in texts(arm).items()}


def fingerprint(arm: str) -> str:
    """`reasoned_loop.protocol.fingerprint`'s hash over the arm's texts, in the
    order of their keys."""
    t = texts(arm)
    body = json.dumps([t[k] for k in sorted(t)], ensure_ascii=False)
    return hashlib.sha256(body.encode()).hexdigest()[:16]


def notice_template(arm: str) -> str | None:
    """The template of the paragraph `d`'s first call carries at a reported
    error; None for the other arms."""
    plan.stream(arm, None)
    return NOTICE_TEMPLATE if arm == plan.DECIDED else None


def report_template(arm: str) -> str | None:
    """The template of the report `l`'s first call carries at a reported error;
    None for the other arms."""
    plan.stream(arm, None)
    return REPORT if arm == plan.LABELLED else None


# ---------------------------------------------------------------------------
# The proposers
# ---------------------------------------------------------------------------

class Reporting(cprotocol.Reporting):
    """Arms `c` and `l`: `PLAN_CORRECTIONS.md`'s proposer under level 2's
    system prompt. `reports` is written by `l`'s escalation alone."""

    name = f"openrouter-handed({plan.MODEL})"
    system = SYSTEM_PROMPT


class Decided(rprotocol.Stamped):
    """Arm `d`: `PLAN_REPORTED.md`'s v1r proposer, its messages given level 2's
    system prompt. `system = LEVEL3_SYSTEM_PROMPT` holds it to v1r's."""

    name = f"openrouter-handed-d({plan.MODEL})"
    system = SYSTEM_PROMPT

    def first(self, case: Case, idx: int) -> p.Answer:
        told = self.told()
        if told is not None:
            self.notice_at.append(told.kept(idx))
        return self.answer(idx, 0, at(self.system, rprotocol.messages_for(case, decision=told)))

    def placement(self, case: Case, draft: Any, message: str, idx: int,
                  listed: list[str] | None = None) -> p.Answer:
        return self.answer(idx, 1, at(self.system, rprotocol.messages_for(
            case, draft, message, decision=self.told())))


PROPOSERS = {plan.BLIND: Reporting, plan.DECIDED: Decided, plan.LABELLED: Reporting}


def escalation(arm: str, labels: Sequence[tuple[str, str]]) -> Callable[..., dict[str, Any]]:
    """The arm's escalation, for `placement.loop.run_loop`'s `propose`. Only
    `l`'s reads `labels`, and only at a reported error."""
    plan.stream(arm, None)
    if arm == plan.BLIND:
        return pl_protocol.propose_v1c
    if arm == plan.DECIDED:
        return rprotocol.propose_v1r
    return c_loop.propose_for(c_plan.LABELLED, labels)


def reports_handed(proposer) -> dict[str, str]:
    """What `l`'s proposer was handed, case by case; nothing in the other arms."""
    return c_loop.reports_handed(proposer)


def notice_at(proposer) -> list[dict[str, Any]]:
    """Where `d`'s proposer sent the notice, with the queue and the rule it
    named; nothing in the other arms."""
    return list(getattr(proposer, "notice_at", []))


def run_loop(arm: str, corpus: Sequence[Case], labels: Sequence[tuple[str, str]], engine,
             proposer, draws: Sequence[float], *, cap: int = plan.MAX_ESCALATIONS,
             on_progress=None, clock=time.monotonic) -> pl_loop.Result:
    """`placement.loop.run_loop` under the channel at coverage 1/2, with the
    arm's escalation: case by case and in order, hard rule 3. A run hands it the
    seed's engine; `HD-g3` hands it an empty one, and a closed run's answers."""
    return pl_loop.run_loop(corpus, labels, engine, proposer, plan.COVERAGE, draws,
                            propose=escalation(arm, labels), cap=cap,
                            on_progress=on_progress, clock=clock)
