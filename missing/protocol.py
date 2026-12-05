"""
v1m — §5.2 of `PLAN_MISSING.md`: `PLAN_IMPASSE.md`'s v1n with one change, to the
first call's user message at an escalation whose cause is an IMPASSE. **On the
proposer's path**: nothing here reads a label, a draw or the policy, and nothing
imports the policy in code (rule B of the plan). Neither the notice nor the
sentence names a queue, a rule or a ticket.

THE TEXT (§2.1). At an impasse v1n's first call carries `PLAN_CAUSE.md`'s arm
`i`'s paragraph where the base would be: v2b's `BLIND_BASE`, a blank line and the
impasse notice. v1m carries `PLAN_DEFAULT.md`'s arm `n`'s paragraph in its place,
`default.prompts.PARAGRAPHS["n"]`, imported and not retyped: arm `i`'s paragraph
and, on two lines of its own, the sentence,

    Si la regla que falta contiene otras reglas de la lista, escribela entera: las
    que caen dentro de ella siguen en pie y le ganan alli sin declarar nada.

At a CONFLICT and at a reported ERROR, v1m's two calls send v1c's messages, byte
for byte, as v1n's do.

THE CAUSE, AND WHAT OF IT THE PROPOSER IS TOLD. v1m's escalation is
`impasse.protocol.propose_v1n`, called: `placement.protocol.propose_v1c` with the
proposer told before its first call whether the escalation's cause is an IMPASSE,
and told nothing else. The flag is read off the cause `channel.loop.escalates`
returned, false at a CONFLICT and at an ERROR alike, and cleared after the
escalation, whatever happened in it.

THE MESSAGES. `messages_for` is `whole.protocol.messages_for`, called, with the
first user message rebuilt over the sentence's paragraph at an impasse and over
v2b's everywhere else. That function checks that the message it replaces is the
one v1c sends, or nothing is sent. The placement call repeats the conversation, so
at an impasse it carries the notice and the sentence too.

THE PROPOSER is `impasse/protocol.py`'s `Stamped`, the resumable proposer of
`placement/run.py` with v1n's flag, with its two calls building v1m's messages,
and the cases at which it sent the paragraph kept as `notice_at`. Everything else
is that class's, called: the partial file, the check that a stored answer was paid
for under the same request, the hour each answer was kept, the seconds a resumed
call keeps, and the outage that stops a run unrecorded. `sentence = False` holds
the class to v1n, and `notice = False` with it to v1c: `MS-g1` sets them so on the
closed runs' replays. `PROPOSERS` names each arm's class, and `ESCALATIONS` each
arm's escalation, both `propose_v1n`.

THE TEXTS' DIGESTS. v1n's are `impasse.protocol`'s: v1c's four and arm `i`'s
paragraph under `notice_base`. v1m's are the same four and arm `n`'s paragraph
under the same key, so that `PLAN_IMPASSE.md`'s readers read both arms' records
and the two headers differ in the paragraph alone. The fingerprint hashes the five
in the order of their keys.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any

from harness.domain import Case

from default import prompts as dprompts
from impasse import protocol as iprotocol
from reasoned_loop import protocol as p
from whole import protocol as wprotocol

from . import plan

SENTENCE = dprompts.NOTICE_SENTENCE
SENTENCE_BASE = dprompts.PARAGRAPHS[dprompts.NOTICE]
NOTICE_BASE = iprotocol.NOTICE_BASE
NOTICE_KEY = iprotocol.NOTICE_KEY
names_nothing = iprotocol.names_nothing
NotV1c = iprotocol.NotV1c
propose_v1n = iprotocol.propose_v1n

if SENTENCE_BASE != NOTICE_BASE + SENTENCE:
    raise ImportError("PLAN_DEFAULT.md's arm n is no longer arm i's paragraph and the sentence")


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


# ---------------------------------------------------------------------------
# The messages
# ---------------------------------------------------------------------------

def base_for(impasse: bool, sentence: bool = True) -> str:
    """The paragraph a call carries where the base would be (§5.2): v2b's but at
    an impasse, where it is the sentence's, or the notice's with the sentence
    held off."""
    if not impasse:
        return p.BLIND_BASE
    return SENTENCE_BASE if sentence else NOTICE_BASE


def messages_for(case: Case, previous: Any = None, message: str = "",
                 impasse: bool = False, sentence: bool = True) -> list[dict[str, str]]:
    """v1c's messages for the call, with the first user message rebuilt over the
    sentence's paragraph at an impasse (§5.2)."""
    return wprotocol.messages_for(case, previous, message, base=base_for(impasse, sentence))


def apart_by_the_sentence(v1n: list[dict[str, str]], v1m: list[dict[str, str]]) -> bool:
    """Whether two calls' messages are the same but for the first user message,
    where the notice's paragraph stands in one and the sentence's in the other,
    once and at the start (`MS-g1`)."""
    if len(v1n) != len(v1m) or len(v1n) < 2:
        return False
    if any(a != b for k, (a, b) in enumerate(zip(v1n, v1m)) if k != 1):
        return False
    a, b = v1n[1]["content"], v1m[1]["content"]
    return (v1n[1]["role"] == v1m[1]["role"] == "user"
            and a.startswith(NOTICE_BASE) and b.startswith(SENTENCE_BASE)
            and a[len(NOTICE_BASE):] == b[len(SENTENCE_BASE):])


# ---------------------------------------------------------------------------
# The texts
# ---------------------------------------------------------------------------

def texts(arm: str) -> dict[str, str]:
    """The texts an arm sends: v1n's are `impasse.protocol`'s; v1m's are the same
    four of v1c's and the sentence's paragraph, under the same key."""
    plan.stream(arm, None)                     # refuses an arm the plan does not have
    if arm == "v1n":
        return iprotocol.texts("v1n")
    return {**p.texts(), NOTICE_KEY: SENTENCE_BASE}


def digests(arm: str) -> dict[str, str]:
    return {k: sha256(v)[:16] for k, v in texts(arm).items()}


def fingerprint(arm: str) -> str:
    """`impasse.protocol.fingerprint`'s hash over the arm's texts, in the order
    of their keys. v1n's is that function's own."""
    if arm == "v1n":
        return iprotocol.fingerprint("v1n")
    t = texts(arm)
    body = json.dumps([t[k] for k in sorted(t)], ensure_ascii=False)
    return hashlib.sha256(body.encode()).hexdigest()[:16]


# ---------------------------------------------------------------------------
# The proposer
# ---------------------------------------------------------------------------

class Stamped(iprotocol.Stamped):
    """`impasse/protocol.py`'s resumable proposer, whose two calls send v1m's
    messages: at an impasse, over the sentence's paragraph. `impasse` is set by
    `propose_v1n` for one escalation; `sentence = False` holds the class to v1n,
    and `notice = False` with it to v1c."""

    name = f"openrouter-v1m({plan.MODEL})"
    sentence = True

    def first(self, case: Case, idx: int) -> p.Answer:
        told = self.sends_the_notice()
        if told:
            self.notice_at.append(idx)
        return self.answer(idx, 0, messages_for(case, impasse=told, sentence=self.sentence))

    def placement(self, case: Case, draft: Any, message: str, idx: int,
                  listed: list[str] | None = None) -> p.Answer:
        return self.answer(idx, 1, messages_for(case, draft, message,
                                                impasse=self.sends_the_notice(),
                                                sentence=self.sentence))


PROPOSERS = {"v1n": iprotocol.Stamped, "v1m": Stamped}
ESCALATIONS = {"v1n": propose_v1n, "v1m": propose_v1n}
