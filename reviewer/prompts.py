"""
The question of `PLAN_REVIEWER.md` §2.2: `PLAN_QUEUE_ALONE.md`'s plain arm at level
1, called and not rebuilt. **On the asker's path.**

THE TEXTS ARE THAT PLAN'S, BYTE FOR BYTE. `queue_alone.prompts.system_prompt("q",
1)` is the system prompt: the routing component's task, v1's attributes and
actions, level 1's catalogue under the manual's header, and the answer,
`{"action": ...}`. `queue_alone.prompts.user_message("q", case)` is the user
message: `TICKET:` and the ticket's eight attributes, as v1 renders a ticket. No
text is new, so hard rule 5 allows it, and `RV-g1` holds every digest to the
one `PLAN_QUEUE_ALONE.md`'s Stage A record froze at the tickets it asked.

AN ASK IS A TICKET, AND A RE-ASK ITS SAME MESSAGES. A ticket is named by its
first arrival, as `PLAN_APPLY.md` named them, so the first ask at ticket `t` is
`q:L1:<t>`, `PLAN_QUEUE_ALONE.md`'s own id for the same prompt. A re-ask is
`q:L1:<t>:r<k>`, and carries the same prompt and digest.

NOTHING HERE TAKES A LABEL (§0, *Which side had the labels*). A builder
receives a ticket's name, its case and a re-ask's number, never a record's row.
The catalogue reaches a prompt only as `manual/levels.py`'s frozen text, through
`queue_alone/prompts.py`: this module imports neither the oracle nor any name
that carries the policy in code (`tests/test_oracle_separation.py`).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass

from harness.domain import Case

from queue_alone import prompts as qprompts

from . import plan

ARM = plan.ARM
LEVEL = plan.LEVEL
HEADER = qprompts.PLAIN_HEADER     # "TICKET:\n"
SYSTEM_PROMPT = qprompts.system_prompt(ARM, LEVEL)


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def system_prompt() -> str:
    """`PLAN_QUEUE_ALONE.md`'s plain system prompt at level 1."""
    return qprompts.system_prompt(ARM, LEVEL)


def user_message(case: Case) -> str:
    """`TICKET:` and the ticket's eight attributes."""
    return qprompts.user_message(ARM, case)


def digest(system: str, user: str) -> str:
    """`PLAN_QUEUE_ALONE.md`'s formula, so that a prompt carries the digest that
    plan froze for it."""
    return qprompts.digest(system, user)


def prompt_id(ticket: int) -> str:
    """`q:L1:<ticket>`: `PLAN_QUEUE_ALONE.md`'s id for the same prompt."""
    return qprompts.ask_id(ARM, LEVEL, ticket)


def ask_id(ticket: int, reask: int = 0) -> str:
    """The first ask at a ticket, or its re-ask `reask`."""
    if reask < 0 or reask > plan.MAX_REASKS:
        raise ValueError(f"no re-ask {reask}: at most {plan.MAX_REASKS}")
    return prompt_id(ticket) if reask == 0 else f"{prompt_id(ticket)}:r{reask}"


@dataclass(frozen=True)
class Ask:
    """One ask of one ticket, frozen: its first, or a re-ask of it."""
    id: str
    ticket: int
    case: Case
    reask: int = 0

    @property
    def prompt(self) -> str:
        return prompt_id(self.ticket)

    @property
    def system(self) -> str:
        return system_prompt()

    @property
    def user(self) -> str:
        return user_message(self.case)

    @property
    def digest(self) -> str:
        return digest(self.system, self.user)

    def messages(self) -> list[dict[str, str]]:
        return [{"role": "system", "content": self.system},
                {"role": "user", "content": self.user}]


def ask(ticket: int, case: Case, reask: int = 0) -> Ask:
    return Ask(id=ask_id(ticket, reask), ticket=ticket, case=case, reask=reask)


def again(a: Ask, reask: int) -> Ask:
    """Ask `a`'s ticket again, with the same messages."""
    return ask(a.ticket, a.case, reask)


# ---------------------------------------------------------------------------
# What a record says of the texts
# ---------------------------------------------------------------------------

def texts() -> dict[str, str]:
    return {"system_prompt": SYSTEM_PROMPT, "header": HEADER}


def digests() -> dict[str, str]:
    return {k: sha16(v) for k, v in texts().items()}


def fingerprint() -> str:
    body = json.dumps([texts()[k] for k in sorted(texts())], ensure_ascii=False)
    return hashlib.sha256(body.encode()).hexdigest()[:16]
