"""
v1r — §5.2 of `PLAN_REPORTED.md`: `PLAN_PLACEMENT.md`'s v1c with one change, to
the first call's user message at an escalation whose cause is a reported ERROR.
**On the proposer's path**: nothing here reads a label, a draw or the policy, and
nothing imports the policy in code (rule B of the plan).

THE TEXT (§2.1, N1). v1c's first call carries v2b's `BLIND_BASE` where the base
would be. At a reported error, v1r carries `PLAN_DECIDED.md`'s arm `d`'s paragraph
in its place: `PLAN_CAUSE.md`'s arm `r`'s paragraph, which is `BLIND_BASE`, a
blank line and the review notice; then the queue line, filled with the queue the
engine sent the ticket to; then the rule lines, filled with the rule that decided
it. The three parts are `decided.prompts`' `REVIEW_PARAGRAPH`, `QUEUE_LINE` and
`RULE_LINES`, imported and not retyped. At an IMPASSE and at a CONFLICT, v1r's two
calls send v1c's messages, byte for byte.

THE DECISION, AND WHAT OF IT THE PROPOSER IS HANDED. `propose_v1r` is
`placement.protocol.propose_v1c`, called, with the proposer handed, before its
first call, the engine's decision at the case when the escalation's cause is an
ERROR, and nothing at an IMPASSE or a CONFLICT. The cause is the one
`channel.loop.escalates` returned; the decision is `PriorityEngine.decide`'s at
the case, read off the base as it stands before the draft exists, which is the
winner the loop has just recorded as `engine_action` and `engine_rule`. Its
queue, its identifier and its conditions are all the notice names. It is cleared
after the escalation, whatever happened in it.

That the decision was reported wrong is the cause, `ERROR`, which the trigger
made by reading the ticket's label: one bit of it, that the queue named is not the
ticket's (rule B). It is the only thing the trigger reads that reaches the
proposer, and `the_decision` takes the cause and the engine, and nothing else.

THE RULE IS WRITTEN AS THE LOOP WRITES A RULE, WITH NO SIDE. `Rule2.render` writes
a rule's declared sides, and the template shows none, so the rule is rendered from
a copy carrying its identifier, its queue and its conditions alone, as
`PLAN_DECIDED.md`'s `rule_of` built it.

THE MESSAGES. `messages_for` is `whole.protocol.messages_for`, called, with the
first user message rebuilt over the notice's paragraph at a reported error and
over v2b's everywhere else. That function checks that the message it replaces is
the one v1c sends, `rung2.proposers2.user_msg` over `BLIND_BASE`, or nothing is
sent; given `BLIND_BASE` it gives back v1c's messages exactly. The placement call
repeats the conversation, so at a reported error it carries the notice too.

THE PROPOSER is `placement/run.py`'s `Stamped`, the resumable proposer v1c's runs
were asked through, with its two calls building v1r's messages, and the cases at
which it sent the notice kept as `notice_at`, with the queue and the rule it named
at each. Everything else is that class's, called: the partial file, the check that
a stored answer was paid for under the same request, the hour each answer was
kept, the seconds a resumed call keeps, and the outage that stops a run
unrecorded. `notice = False` holds the class to v1c: `RP-g1` sets it so on the
closed runs' replays. `PROPOSERS` names each arm's class, and `ESCALATIONS` each
arm's escalation; v1c's are `placement`'s.

THE TEXTS' DIGESTS. v1c's are `reasoned_loop.protocol`'s, as the closed v1c runs'
records carry them. v1r's are the same four and the notice's three parts under
their own keys; `RP-g2` holds the four to v1c's. The fingerprint hashes the seven
in the order of their keys, so that it differs from v1c's by the notice alone.
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from typing import Any

from harness.domain import Case
from harness.dsl import Condition

from cause import prompts as cprompts
from decided import prompts as dprompts
from placement import loop as pl_loop
from placement import protocol as pl_protocol
from placement import run as pl_run
from reasoned_loop import protocol as p
from rung2.engine2 import PriorityEngine, Rule2
from whole import protocol as wprotocol

from . import plan

REVIEW_PARAGRAPH = dprompts.REVIEW_PARAGRAPH
QUEUE_LINE = dprompts.QUEUE_LINE
RULE_LINES = dprompts.RULE_LINES
TEMPLATE = REVIEW_PARAGRAPH + QUEUE_LINE + RULE_LINES
NOTICE_KEYS = {"review_paragraph": REVIEW_PARAGRAPH, "queue_line": QUEUE_LINE,
               "rule_lines": RULE_LINES}
names_nothing = wprotocol.names_nothing
NotV1c = wprotocol.NotV1c
ACTION = "ACTION"

if REVIEW_PARAGRAPH != cprompts.PARAGRAPHS[cprompts.REVIEW]:
    raise ImportError("PLAN_DECIDED.md's review paragraph is no longer PLAN_CAUSE.md's arm r")
if not REVIEW_PARAGRAPH.startswith(p.BLIND_BASE + cprompts.SEPARATOR):
    raise ImportError("PLAN_CAUSE.md's arm r no longer opens with v2b's paragraph")


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


# ---------------------------------------------------------------------------
# The decision
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Decision:
    """What the notice names: the queue the engine sent the ticket to, and the
    rule that decided it, by its identifier and its conditions."""
    queue: str
    rule_id: str
    conditions: tuple[tuple[str, str, Any], ...]

    def rule(self) -> Rule2:
        """The rule, with no declared side."""
        return Rule2(rule_id=self.rule_id, action=self.queue,
                     conditions=[Condition(a, o, v) for a, o, v in self.conditions])

    def rendered(self) -> str:
        return self.rule().render()

    def kept(self, idx: int) -> dict[str, Any]:
        """What `notice_at` keeps of it at a case."""
        return {"idx": idx, "queue": self.queue, "rule_id": self.rule_id,
                "rule": self.rendered()}


def decision_of(rule: Rule2) -> Decision:
    """A rule of the base, as the notice names it."""
    return Decision(queue=rule.action, rule_id=rule.rule_id,
                    conditions=tuple((c.attr, c.op, c.value) for c in rule.conditions))


def the_decision(engine: PriorityEngine, case: Case, cause: str) -> Decision | None:
    """At a reported error, the engine's decision at the case, read off the base
    as it stands; nothing at an IMPASSE or a CONFLICT (§5.2, rule B)."""
    if cause != plan.ERROR:
        return None
    outcome, winner, _ = engine.decide(case)
    if outcome != ACTION or winner is None:
        raise ValueError(f"a reported error the engine did not decide: {outcome}")
    return decision_of(winner)


# ---------------------------------------------------------------------------
# The messages
# ---------------------------------------------------------------------------

def paragraph(decision: Decision) -> str:
    """The notice's paragraph, filled with the decision (§5.2)."""
    return (REVIEW_PARAGRAPH + QUEUE_LINE.format(cola=decision.queue)
            + RULE_LINES.format(regla=decision.rendered()))


def base_for(decision: Decision | None) -> str:
    """The paragraph a call carries where the base would be."""
    return p.BLIND_BASE if decision is None else paragraph(decision)


def messages_for(case: Case, previous: Any = None, message: str = "",
                 decision: Decision | None = None) -> list[dict[str, str]]:
    """v1c's messages for the call, with the first user message rebuilt over
    the notice's paragraph at a reported error (§5.2)."""
    return wprotocol.messages_for(case, previous, message, base=base_for(decision))


def apart_by_the_notice(v1c: list[dict[str, str]], v1r: list[dict[str, str]],
                        decision: Decision) -> bool:
    """Whether two calls' messages are the same but for the first user message,
    where v2b's paragraph stands in one and the notice's, filled with
    `decision`, in the other, once and at the start (`RP-g1`)."""
    return wprotocol.one_paragraph_apart(v1c, v1r, base=paragraph(decision))


# ---------------------------------------------------------------------------
# The texts
# ---------------------------------------------------------------------------

def texts(arm: str) -> dict[str, str]:
    """The texts an arm sends: v1c's four are `reasoned_loop.protocol`'s; v1r's
    are those four and the notice's three parts."""
    if arm == "v1c":
        return p.texts()
    plan.stream(arm, None)                     # refuses an arm the plan does not have
    return {**p.texts(), **NOTICE_KEYS}


def digests(arm: str) -> dict[str, str]:
    return {k: sha256(v)[:16] for k, v in texts(arm).items()}


def fingerprint(arm: str) -> str:
    """`reasoned_loop.protocol.fingerprint`'s hash over the arm's texts, in the
    order of their keys. v1c's is that function's own."""
    if arm == "v1c":
        return p.fingerprint()
    t = texts(arm)
    body = json.dumps([t[k] for k in sorted(t)], ensure_ascii=False)
    return hashlib.sha256(body.encode()).hexdigest()[:16]


# ---------------------------------------------------------------------------
# The proposer, and the escalation
# ---------------------------------------------------------------------------

class Stamped(pl_run.Stamped):
    """`placement/run.py`'s resumable proposer, whose two calls send v1r's
    messages: at a reported error, over the notice's paragraph. `decision` is
    set by `propose_v1r` for one escalation; `notice = False` holds the class to
    v1c."""

    name = f"openrouter-v1r({plan.MODEL})"
    notice = True

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.decision: Decision | None = None
        self.notice_at: list[dict[str, Any]] = []

    def told(self) -> Decision | None:
        return self.decision if self.notice else None

    def first(self, case: Case, idx: int) -> p.Answer:
        told = self.told()
        if told is not None:
            self.notice_at.append(told.kept(idx))
        return self.answer(idx, 0, messages_for(case, decision=told))

    def placement(self, case: Case, draft: Any, message: str, idx: int,
                  listed: list[str] | None = None) -> p.Answer:
        return self.answer(idx, 1, messages_for(case, draft, message, decision=self.told()))


def propose_v1r(engine, case: Case, idx: int, cause: str, proposer, channels: list[str],
                clock=time.monotonic) -> dict[str, Any]:
    """One escalation under v1r (§5.2): v1c's, with the proposer handed the
    engine's decision at a reported error and nothing else, and cleared after
    it."""
    proposer.decision = the_decision(engine, case, cause)
    try:
        return pl_protocol.propose_v1c(engine, case, idx, cause, proposer, channels,
                                       clock=clock)
    finally:
        proposer.decision = None


PROPOSERS = {"v1c": pl_run.Stamped, "v1r": Stamped}
ESCALATIONS = {"v1c": pl_loop.ESCALATIONS["v1c"], "v1r": propose_v1r}
