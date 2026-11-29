"""
The four arms of `PLAN_DECIDED.md`: the loop's first call at a reported error,
with what stands where the base would be changed. **On the proposer's path.**

THE TEXTS (§2.1 of the plan). Two are recorded texts, imported and not retyped;
two add one line each, and the lines are new:

  v  v2b's paragraph, `PLAN_CAUSE.md`'s arm `v`, `cause.prompts.PARAGRAPHS["v"]`,
     the first call every v1b, v1c and v1n loop sends at a reported error;
  r  v2b's paragraph and the review notice, `PLAN_CAUSE.md`'s arm `r`,
     `cause.prompts.PARAGRAPHS["r"]`;
  q  `r` and `QUEUE_LINE`, which names the queue the base sent the ticket to;
  d  `q` and `RULE_LINES`, which shows the rule of the base that decided it,
     written by `rung2.engine2.Rule2.render` with no declared side, indented as
     v1c's round lists a rule.

`q`'s and `d`'s paragraphs differ by ticket: each names the error
`decided/errors.py` froze at its ticket. `v`'s and `r`'s are the same at every
ticket, as in `PLAN_CAUSE.md`.

Every arm's system prompt is `PLAN_CAUSE.md`'s, which is the loop's,
`reasoned_loop.protocol.SYSTEM_PROMPT`, which is
`manual.prompts.loop_system_prompt(3)`. Every user message is
`rung2.proposers2.user_msg` over the arm's paragraph, as the loop's first call
builds it over v2b's. `DE-g1` holds every claim here to `PLAN_CAUSE.md`'s
records, and `tests/test_decided.py` pins the texts byte for byte.

NOTHING HERE TAKES A LABEL (rule B). A builder receives an arm, a ticket's name,
its case and a repetition, never a record's row. The queue a notice names is the
base's decision, which the reviewer marked wrong, and the rule it shows is the
base's rule: neither is the ticket's queue. The policy reaches a prompt only as
`manual/levels.py`'s frozen text, through `reasoned_loop.protocol`: this module
imports neither the oracle nor any name that carries the policy in code
(`tests/test_oracle_separation.py`).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass

from harness.domain import Case
from harness.dsl import Condition

from cause import prompts as cprompts
from rung2.engine2 import Rule2
from rung2.proposers2 import user_msg

from . import errors

V2B, REVIEW, QUEUE, DECIDED = "v", "r", "q", "d"
ARMS = (V2B, REVIEW, QUEUE, DECIDED)

SYSTEM_PROMPT = cprompts.SYSTEM_PROMPT
BLIND_BASE = cprompts.BLIND_BASE
REVIEW_PARAGRAPH = cprompts.PARAGRAPHS[cprompts.REVIEW]

# --- §2.1: the two new lines -------------------------------------------------------------
QUEUE_LINE = "El motor lo envio a la cola {cola}.\n"
RULE_LINES = "Lo decidio esta regla de la base:\n  {regla}\n"


def error_of(ticket: int) -> tuple:
    if ticket not in errors.ERRORS:
        raise ValueError(f"no frozen error at ticket {ticket}")
    return errors.ERRORS[ticket]


def rule_of(ticket: int) -> Rule2:
    """The rule that decided the ticket's frozen error, with no declared side."""
    _, _, rid, queue, conditions = error_of(ticket)
    return Rule2(rule_id=rid, action=queue,
                 conditions=[Condition(attr, op, value) for attr, op, value in conditions])


def queue_of(ticket: int) -> str:
    """The queue the base sent the ticket to, at its frozen error."""
    return error_of(ticket)[3]


def paragraph(arm: str, ticket: int) -> str:
    if arm == V2B:
        return BLIND_BASE
    if arm == REVIEW:
        return REVIEW_PARAGRAPH
    if arm == QUEUE:
        return REVIEW_PARAGRAPH + QUEUE_LINE.format(cola=queue_of(ticket))
    if arm == DECIDED:
        return (REVIEW_PARAGRAPH + QUEUE_LINE.format(cola=queue_of(ticket))
                + RULE_LINES.format(regla=rule_of(ticket).render()))
    raise ValueError(f"no arm {arm!r}: {ARMS}")


def system_prompt(arm: str) -> str:
    """Every arm's system prompt is the loop's."""
    if arm not in ARMS:
        raise ValueError(f"no arm {arm!r}: {ARMS}")
    return SYSTEM_PROMPT


def user_message(arm: str, ticket: int, case: Case) -> str:
    """The loop's first user message, over the arm's paragraph at the ticket."""
    return user_msg(case, paragraph(arm, ticket))


def digest(system: str, user: str) -> str:
    """`PLAN_QUEUE_ALONE.md`'s formula, through `cause.prompts`, so that every
    prompt of `v` and `r` carries the digest `PLAN_CAUSE.md` recorded for it."""
    return cprompts.digest(system, user)


def ask_id(arm: str, ticket: int, rep: int = 0) -> str:
    """`q:710` in the smoke run and the passes; `q:710#3` in the rarest queue's
    session, its third repetition. `PLAN_CAUSE.md`'s form, so that its `v` and
    `r` asks carry the same names."""
    if arm not in ARMS:
        raise ValueError(f"no arm {arm!r}: {ARMS}")
    return f"{arm}:{ticket}" + (f"#{rep}" if rep else "")


@dataclass(frozen=True)
class Ask:
    """One ask of one arm at one ticket, frozen."""
    id: str
    arm: str
    ticket: int
    case: Case
    rep: int = 0

    @property
    def system(self) -> str:
        return system_prompt(self.arm)

    @property
    def user(self) -> str:
        return user_message(self.arm, self.ticket, self.case)

    @property
    def digest(self) -> str:
        return digest(self.system, self.user)

    @property
    def prompt(self) -> str:
        """The prompt it asks: the same for every repetition."""
        return ask_id(self.arm, self.ticket)

    def messages(self) -> list[dict[str, str]]:
        return [{"role": "system", "content": self.system},
                {"role": "user", "content": self.user}]


def ask(arm: str, ticket: int, case: Case, rep: int = 0) -> Ask:
    return Ask(id=ask_id(arm, ticket, rep), arm=arm, ticket=ticket, case=case, rep=rep)


# --- what a record keeps of the texts -----------------------------------------------------

def texts() -> dict[str, str]:
    """The system prompt, the two recorded paragraphs and the two new lines'
    templates. `q`'s and `d`'s paragraphs are these lines filled from
    `decided/errors.py`, whose digest the record keeps beside them."""
    return {"system_prompt": SYSTEM_PROMPT, "paragraph_v": BLIND_BASE,
            "paragraph_r": REVIEW_PARAGRAPH, "queue_line": QUEUE_LINE,
            "rule_lines": RULE_LINES}


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def digests() -> dict[str, str]:
    return {**{k: sha16(v) for k, v in texts().items()}, "errors": errors.digest()}


def fingerprint() -> str:
    body = json.dumps([texts()[k] for k in sorted(texts())] + [errors.digest()],
                      ensure_ascii=False)
    return hashlib.sha256(body.encode()).hexdigest()[:16]
