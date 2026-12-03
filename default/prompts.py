"""
The four arms of `PLAN_DEFAULT.md`: the loop's first call at an impasse, with
one text changed. **On the proposer's path.**

THE TEXTS (§2.1 of the plan). Two are recorded texts, imported and not retyped;
two sentences are new:

  i  v2b's paragraph and the impasse notice, `PLAN_CAUSE.md`'s arm `i`,
     `cause.prompts.PARAGRAPHS["i"]`: the first call every v1n loop sends at an
     impasse;
  e  the empty base, `PLAN_CAUSE.md`'s and `PLAN_HALVES.md`'s arm `e`,
     `cause.prompts.PARAGRAPHS["e"]`;
  n  `i`'s paragraph, byte for byte, and the notice's sentence, `NOTICE_SENTENCE`,
     on two lines of its own after it: the sentence `PLAN_IMPASSE.md` §2.1
     drafted as N2, never asked;
  s  `i`'s paragraph, under level 3's loop system prompt with the system prompt's
     sentence, `SYSTEM_SENTENCE`, inserted once after `ANCHOR`, the line that
     ends *"el nivel 1 ya lo resuelve."*.

Every other arm's system prompt is `PLAN_CAUSE.md`'s, which is the loop's,
`reasoned_loop.protocol.SYSTEM_PROMPT`, which is
`manual.prompts.loop_system_prompt(3)`. Every user message is
`rung2.proposers2.user_msg` over the arm's paragraph, as the loop's first call
builds it. `DF-g1` holds every claim here to `PLAN_CAUSE.md`'s records and to
`impasse/protocol.py`, and `tests/test_default.py` pins the texts byte for byte.

NOTHING HERE TAKES A LABEL (rule B). A builder receives an arm, a ticket's name,
its case and a repetition, never a record's row. Neither sentence names a queue,
a rule or a ticket. The policy reaches a prompt only as `manual/levels.py`'s
frozen text, through `reasoned_loop.protocol`: this module imports neither the
oracle nor any name that carries the policy in code
(`tests/test_oracle_separation.py`).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass

from harness.domain import Case

from cause import prompts as cprompts
from rung2.proposers2 import user_msg

IMPASSE, EMPTY, NOTICE, SYSTEM = "i", "e", "n", "s"
ARMS = (IMPASSE, EMPTY, NOTICE, SYSTEM)

SYSTEM_PROMPT = cprompts.SYSTEM_PROMPT
IMPASSE_PARAGRAPH = cprompts.PARAGRAPHS[cprompts.IMPASSE]
EMPTY_BASE = cprompts.PARAGRAPHS[cprompts.EMPTY]

# --- §2.1: the two sentences --------------------------------------------------------------
NOTICE_SENTENCE = ("Si la regla que falta contiene otras reglas de la lista, escribela entera: las\n"
                   "que caen dentro de ella siguen en pie y le ganan alli sin declarar nada.\n")
ANCHOR = "no declares nada: el nivel 1 ya lo resuelve.\n"
SYSTEM_SENTENCE = ("Y si tu regla contiene a otras, tampoco: dentro de cada una de ellas sigue\n"
                   "ganando la contenida, y la tuya decide solo el resto de su region.\n")
assert SYSTEM_PROMPT.count(ANCHOR) == 1, "the system prompt no longer has one anchor"
SYSTEM_PROMPT_S = SYSTEM_PROMPT.replace(ANCHOR, ANCHOR + SYSTEM_SENTENCE)

PARAGRAPHS = {IMPASSE: IMPASSE_PARAGRAPH, EMPTY: EMPTY_BASE,
              NOTICE: IMPASSE_PARAGRAPH + NOTICE_SENTENCE, SYSTEM: IMPASSE_PARAGRAPH}
SYSTEMS = {IMPASSE: SYSTEM_PROMPT, EMPTY: SYSTEM_PROMPT, NOTICE: SYSTEM_PROMPT,
           SYSTEM: SYSTEM_PROMPT_S}
SENTENCES = {NOTICE: NOTICE_SENTENCE, SYSTEM: SYSTEM_SENTENCE}


def paragraph(arm: str) -> str:
    if arm not in PARAGRAPHS:
        raise ValueError(f"no arm {arm!r}: {ARMS}")
    return PARAGRAPHS[arm]


def system_prompt(arm: str) -> str:
    """Every arm's system prompt is the loop's, but `s`'s, which carries one
    sentence more."""
    paragraph(arm)
    return SYSTEMS[arm]


def user_message(arm: str, case: Case) -> str:
    """The loop's first user message, over the arm's paragraph."""
    return user_msg(case, paragraph(arm))


def digest(system: str, user: str) -> str:
    """`PLAN_QUEUE_ALONE.md`'s formula, through `cause.prompts`, so that every
    prompt of `i` and `e` carries the digest `PLAN_CAUSE.md` recorded for it."""
    return cprompts.digest(system, user)


def ask_id(arm: str, ticket: int, rep: int = 0) -> str:
    """`n:105` in the smoke run and the passes; `n:105#3` in the defaults'
    session, its third repetition. `PLAN_CAUSE.md`'s form, so that its `i` and
    `e` asks carry the same names."""
    paragraph(arm)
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
        return user_message(self.arm, self.case)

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
    return {"system_prompt": SYSTEM_PROMPT, "system_prompt_s": SYSTEM_PROMPT_S,
            **{f"paragraph_{arm}": PARAGRAPHS[arm] for arm in ARMS}}


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def digests() -> dict[str, str]:
    return {k: sha16(v) for k, v in texts().items()}


def fingerprint() -> str:
    body = json.dumps([texts()[k] for k in sorted(texts())], ensure_ascii=False)
    return hashlib.sha256(body.encode()).hexdigest()[:16]
