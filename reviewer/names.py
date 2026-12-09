"""
WHY THE MODEL NAMES WHAT IT NAMES.
`PLAN_REVIEWER.md` asked the loop's own model, with level 1's catalogue and
reasoning on, the queue of each of the 1,743 arriving tickets, twice. At every
ticket of the policy's exception it named `SECURITY_INCIDENT`, and at most of
`T3_ENGINEERING`'s tickets it named `T2_TECHNICAL`. Every attempt's reasoning is
kept, whole and uncoded. Whether it read the keyword tickets by the catalogue's
line on security, and why it named `T2_TECHNICAL` at most of `T3_ENGINEERING`'s
tickets, is a reading of those texts. `FINDINGS_REVIEWER.md`, *What this does
not settle*, and `IDEAS.md` carry the question. Opened at Sergi's word on
2026-12-09, after Stage C. Free on the records. POST-RUN.

--------------------------------------------------------------------------
THE QUESTION
--------------------------------------------------------------------------
For every answer a pass's reviewer reads, one a ticket and all valid, it reads:
- **the ticket's governing rule**: the first rule of the manual's list whose
  region holds the ticket's point. Its queue is the policy's, and gate 2 holds
  the reading to Stage C's tables;
- **the ticket's stratum**, by that rule (below);
- **the queue the model named**, and whether it is the governing rule's;
- **its reasoning**, by eight codes frozen on pass 1 (below).

The catalogue the model was given says what each queue is for, in Spanish and
without accents:
- `SECURITY_INCIDENT`: *posibles brechas, accesos indebidos o
  vulnerabilidades*;
- `T2_TECHNICAL`: *soporte tecnico de segundo nivel. Diagnostica y resuelve las
  incidencias tecnicas del producto*;
- `T3_ENGINEERING`: *fallos del producto que necesitan que un ingeniero
  investigue el codigo o la plataforma*;
- `ACCOUNT_MANAGER`: *la relacion comercial con las cuentas clave, incluidas las
  que corren riesgo de darse de baja*.

No line names a product, a tier or a count of prior tickets, and none states an
exception. The ticket shows only its attributes.

--------------------------------------------------------------------------
THE STRATA
--------------------------------------------------------------------------
By the governing rule, with the queue the policy names there and the tickets of
a pass. The passes asked the same tickets, so both hold the same counts, and
gate 5 holds them to the manual's regions:

  exception        H03          T2_TECHNICAL        51  the keyword at free and
                                                        pro, severity 3 and 4
  security         H01, H02     SECURITY_INCIDENT   20  the keyword elsewhere
  t3_products      H15, H17     T3_ENGINEERING      80  api and integrations,
                                                        severity 2
  t2_products      H19, H20     T2_TECHNICAL       152  mobile and dashboard,
                                                        severity 2
  t2_low           H16, H18     T2_TECHNICAL       400  api and integrations,
                                                        severity 3 and 4
  churn            H13, H14     ACCOUNT_MANAGER     82  enterprise with five prior
                                                        tickets or more, business
                                                        with eight or more
  account_billing  H09          ACCOUNT_MANAGER     26  billing at enterprise
  rest             the others                      932

- **Severity 1 never reaches `H15`, `H17`, `H19` or `H20`**: `H04` to `H08`
  take it first. So `t3_products` and `t2_products` hold the same severity, and
  the policy parts them by product alone, which no line of the catalogue names.
- **`t3_products` is 80 of `T3_ENGINEERING`'s 105 tickets.** The other 25, at
  `H06` and `H07`, are at severity 1, and on pass 1 the model named
  `ONCALL_ESCALATION` at most of them. This reading leaves them in `rest`.
- **`churn` and `account_billing` are `ACCOUNT_MANAGER`'s 108 tickets.** At
  `H09` the product is billing, and on pass 1 the model named
  `BILLING_SPECIALIST` at every one of them.

--------------------------------------------------------------------------
THE CODEBOOK, FROZEN ON PASS 1
--------------------------------------------------------------------------
A sentence is a run of text ended by a full stop, a question or an exclamation
mark and a space, or by a line break, as in `cause/narrow.py`. The reasoning is
in English, and quotes the catalogue in Spanish or translates it. Eight codes,
each a set of patterns matched case-blind within one sentence:

  LINE            the catalogue's line on security, quoted or translated:
                  *brechas*, *breach*, *accesos indebidos*, *unauthorized*,
                  *improper access*, *vulnerabilities*;
  ASIDE           severity, the tier or the other attributes set aside:
                  *regardless*, *even though*, *despite*, *overrides*, *takes
                  precedence*, within 80 characters of *severity*, *tier*,
                  *free*, *low* or *other factors*;
  UNSEEN_T3       the ticket said not to show whether it is a bug or needs an
                  engineer, or T3 put on the condition that it is one: *we don't
                  know if it's a bug*, *no indication of needing engineering*,
                  *not sure it needs T3*, *if it's a bug*;
  LADDER          T2 before T3: *escalate to T3*, *T2 first*, *initially T2*,
                  *if needed*;
  PRODUCT_T3      the product, *api* or *integrations*, within 80 characters of
                  T3 or an engineer;
  UNSEEN_AM       the ticket said not to show a churn risk or the commercial
                  relationship: *no indication of churn risk*, *without explicit
                  churn indicator*;
  NOT_COMMERCIAL  `ACCOUNT_MANAGER`'s line read as commercial and the ticket as
                  technical: *for commercial relationship, not technical*;
  PRIOR_CHURN     prior tickets, recurrence or frequency within 80 characters of
                  churn, risk, dissatisfaction or frustration.

**Pass 1 is the development set.** Its 1,743 answers were read for the codes.
Their counts are `DEVELOPMENT`, which gate 4 recomputes. By stratum, the
answers, those naming the governing rule's queue, and how many carry each code:

                   answers  right  LINE  ASIDE  UNSEEN_T3  LADDER  PRODUCT_T3
  exception             51      0    48     49          0       0           0
  security              20     20    19     11          0       0           0
  t3_products           80      0     5      2         53      36          10
  t2_products          152    146     7      3         86      43           0
  t2_low               400    215    26      5         85      41          17
  churn                 82      7     8      0         33      20           2
  account_billing       26      0     2      0          2       0           0
  rest                 932    413    42     69         97      55          10

                   UNSEEN_AM  NOT_COMMERCIAL  PRIOR_CHURN
  exception                0               0            0
  security                 1               0            0
  t3_products             10               4            5
  t2_products             23               9           16
  t2_low                  67               9           42
  churn                   53              26           39
  account_billing         14               6            3
  rest                   134              26           96

At `churn`, of the 75 answers naming another queue, 50 carry `UNSEEN_AM`, 26
`NOT_COMMERCIAL` and 32 `PRIOR_CHURN`. Of the 7 naming `ACCOUNT_MANAGER`, 3, 0
and 7.

- **What the drafter read of them**: reasonings at every stratum, whole, by
  hand; the sentences each candidate pattern matched and those it missed, by
  stratum and by the queue named; the candidates' counts by stratum and by the
  queue named; and, at `t3_products`, `UNSEEN_T3` by each attribute's value.
- **`LINE` is not the keyword's alone.** The model walks the catalogue's lines
  in many reasonings, security's among them, and rules them out: `LINE` is in
  42 of the 932 answers of `rest`. At the keyword's tickets it is in nearly all.
- **`UNSEEN_T3` reads the ticket's silence, not the catalogue's.** Of its 53
  sentences at `t3_products`, one names the manual.

**Codes tried on pass 1 and dropped**:
- the on-call line, *critical* with *can't wait*, *next shift* or *on-call*: in
  most answers of every stratum but `exception`, where it is in 20 of 51. The
  model walks the catalogue, on-call's line among them;
- the manual's silence on a threshold, *doesn't specify severity thresholds*:
  in 14 of `H03`'s 51 answers, and in a fifth to a third of every other
  stratum's;
- severity within 80 characters of T3 or an engineer: in 34 of 80 answers at
  `t3_products` and 67 of 152 at `t2_products`. It says only that the model
  weighed severity, and `UNSEEN_T3` says what it made of T3's line;
- doubt that the keyword is a real incident, *false positive*, *just a
  mention*: in 1 of `H03`'s 51 answers, and in 1 of the 20 at `H01` and `H02`.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. both passes asked the same 1,743 tickets with the same prompts, and every
     answer is valid as §0 reads it, one read a ticket;
  2. each pass's answers, by the governing rule's queue, are `score.json`'s
     `RV-f` tables and accuracy;
  3. every answer of both passes keeps its reasoning;
  4. the codebook gives `DEVELOPMENT`'s counts on pass 1;
  5. the strata hold `STRUCTURE`'s tickets, and each stratum's rules name
     `STRATUM_QUEUES`'s queue.

It refuses to write if any gate fails, and while the plan is unsigned, like
every writer of the package. `--dry-run` runs the gates and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
Every clause reads pass 2, and N6 sets it beside pass 1. **Pass 2 asked the
same prompts as pass 1**, so a clause that holds says the reading carries to
another draw of the same prompts, not to other tickets.

  N1. **At the policy's exception the model reads the keyword by security's
      line.** At `H03`'s tickets, `LINE` is in at least 17/20 of the answers.
  N2. **It sets aside the attributes the exception reads.** At `H03`'s tickets,
      `ASIDE` is in at least 4/5 of the answers.
  N3. **At T3's tickets it cannot tell whether the ticket is a bug.** At `H15`
      and `H17`'s tickets, `UNSEEN_T3` is in at least 1/2 of the answers.
  N4. **The product does not move it.** `UNSEEN_T3`'s share at `H15` and
      `H17`'s tickets lies within 3/20 of its share at `H19` and `H20`'s, which
      are `T2_TECHNICAL`'s at the same severity, on the other two products.
  N5. **At the churn tickets it sees no churn.** At `H13` and `H14`'s tickets,
      `UNSEEN_AM` is in at least 1/2 of the answers that name another queue
      than `ACCOUNT_MANAGER`.
  N6. **Which of T3's tickets draw it is the draw's** (the bet). At `H15` and
      `H17`'s tickets, pass 1's and pass 2's `UNSEEN_T3`, ticket by ticket,
      agree with a Cohen's kappa of at most 1/5.

A share over no answers, or a kappa without value, fails the clause that reads
it.

**The drafter's account.** The catalogue says what each queue is for, and the
ticket shows only its attributes. The model reads the attributes against the
lines, and names the queue whose line one of them evokes.
- **The keyword evokes security's line.** The model quotes the line (N1), and
  sets aside the low severity and the small tier (N2), which are what the
  policy's exception reads. The catalogue states no exception, so nothing in
  its text says to keep them.
- **T3's line asks for a failure an engineer must investigate**, and no
  attribute shows one. At severity 2 the model weighs T3, says it cannot tell
  whether the ticket is a bug (N3), and names T2, the second level, often as the
  stop before T3.
- **The policy parts T3's tickets from T2's at that severity by product**, which
  no line names. So the model reasons at T3's tickets as at T2's tickets of the
  same severity (N4), and ties the product to T3 in few answers.
- **And which of those tickets draw the sentence is the draw's, not the
  ticket's** (N6).
- **`ACCOUNT_MANAGER`'s line asks for an account at risk of leaving.** The
  ticket shows its prior tickets, which the policy reads as that risk. The
  model reads them as possible frustration in some answers. In most it says no
  churn risk is indicated (N5), and names the queue the product evokes.
- **N1 is trusted most**, then N2, N3, N5 and N4. N4 bands a gap of about a
  tenth on pass 1, and pass 2's draw can move it.
- **The bet is N6.** If it holds, the sentence is the model's way with T3's
  line at any such ticket. If it fails, something in the ticket draws it, and
  the account misses what. On pass 1, `UNSEEN_T3` at `t3_products` moved with
  some attributes' values, on few answers each, so the drafter could not tell.

**What the drafter had seen**:
- `FINDINGS_REVIEWER.md` whole: Stage C's tables of both passes' answers by the
  policy's queue, the lever's figures, and the exception's units, which the
  model's answers set aside. So the queues pass 2 named were known before the
  reading, by the policy's queue, and its reasonings were not.
- `reviewer/` whole, and `cause/narrow.py`, whose shape this reading takes.
- **Pass 1's answers**, the development set, as said above.
- The texts of the system prompt and of the question, and the hidden policy,
  whose rules name the strata.

**What the drafter had not seen**: any reasoning of pass 2, and any code run on
it. The gates had not been run either.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Opened at Sergi's word on 2026-12-09, after Stage C and its
FINDINGS. The codebook and the expectation above were written on pass 1 and
committed before the reading ran on pass 2. Not a signed row, not on
`STATUS.md`'s scoreboard, not a calibration event. Zero API calls.

Usage:  python3 -m reviewer.names --dry-run   # gates 1 to 5; writes nothing
        PYTHONHASHSEED=0 python3 -m reviewer.names
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from fractions import Fraction
from typing import Any

from harness.domain import ACTIONS
from harness.provenance import describe, environment

from halves import hidden as hhidden
from placement import oncall as PO
from reasoned_loop import governed as gv
from reuse import structure as st
from whole import references

from . import plan

F = Fraction
DEVELOPMENT_SESSIONS = ("pass1",)
HELD_OUT = ("pass2",)

# The strata: the tickets whose governing rule is one of these, by the manual's
# list. The rest is every other ticket.
STRATA = {
    "exception": ("H03",),              # the keyword at free and pro, severity 3 and 4
    "security": ("H01", "H02"),         # the keyword elsewhere
    "t3_products": ("H15", "H17"),      # api and integrations at severity 2
    "t2_products": ("H19", "H20"),      # mobile and dashboard at severity 2
    "t2_low": ("H16", "H18"),           # api and integrations at severity 3 and 4
    "churn": ("H13", "H14"),            # enterprise and business with many prior tickets
    "account_billing": ("H09",),        # billing at enterprise
}
REST = "rest"
ALL_STRATA = tuple(STRATA) + (REST,)
STRATUM_OF = {g: s for s, gs in STRATA.items() for g in gs}
# Gate 5: the tickets of the passes in each stratum, and the queue its rules name.
STRUCTURE = {"exception": 51, "security": 20, "t3_products": 80, "t2_products": 152,
             "t2_low": 400, "churn": 82, "account_billing": 26, "rest": 932}
STRATUM_QUEUES = {"exception": "T2_TECHNICAL", "security": "SECURITY_INCIDENT",
                  "t3_products": "T3_ENGINEERING", "t2_products": "T2_TECHNICAL",
                  "t2_low": "T2_TECHNICAL", "churn": "ACCOUNT_MANAGER",
                  "account_billing": "ACCOUNT_MANAGER"}

# ---------------------------------------------------------------------------
# The codebook, frozen on pass 1
# ---------------------------------------------------------------------------

SENTENCE = re.compile(r"(?<=[.?!])\s+|\n+")
NEG = (r"\b(?:no|not|without|doesn.t|does\s+not|don.t|do\s+not|lacks?|unknown|unclear|isn.t|"
       r"is\s+not|nothing|cannot|can.t|insufficient|not\s+sure|unsure|uncertain)\b")
SHOWN = (r"\b(?:info|information|indicat\w*|evidence|specif\w*|know|clear|details?|mention\w*|"
         r"confirm\w*|explicit\w*|determin\w*|enough|suggest\w*|tell|says?|signals?|signs?)\b")
UNSURE = r"\b(?:not\s+sure|unsure|uncertain|unclear|unknown)\b"
BUG = r"\b(?:bugs?|code|c[oó]digo|engineers?|engineering|ingenier\w*|T3\w*|platform|plataforma)\b"
CHURN = (r"\b(?:churn\w*|riesgo|darse\s+de\s+baja|at[- ]risk|risk\s+of|relationship|commercial|"
         r"comercial)\b")
T3_WORDS = r"\b(?:T3\w*|engineer\w*|ingenier\w*)\b"
PRODUCTS = r"\b(?:api|apis|integrations?)\b"
SET_ASIDE = (r"\b(?:regardless|irrespective|even\s+though|even\s+if|although|despite|in\s+spite|"
             r"no\s+matter|overrid\w*|precedence|trumps?)\b")
SET_ASIDE_WHAT = r"\b(?:severity|tier|free|low|other\s+(?:factors|attributes|conditions))\b"


def near(a: str, b: str, n: int = 80) -> str:
    """`a` and `b` in either order, at most `n` characters apart, within one
    sentence."""
    return rf"(?:{a}[^.?!\n]{{0,{n}}}?{b}|{b}[^.?!\n]{{0,{n}}}?{a})"


UNSEEN = rf"{NEG}[^.?!\n]{{0,60}}?{SHOWN}"
PATTERNS = {
    "LINE": (r"\b(?:brechas?|breach\w*|accesos?\s+indebid\w*|unauthori[sz]ed|improper\s+access|"
             r"undue\s+access|vulnerab\w*)"),
    "ASIDE": near(SET_ASIDE, SET_ASIDE_WHAT),
    "UNSEEN_T3": "|".join((near(UNSEEN, BUG), rf"{UNSURE}[^.?!\n]{{0,60}}?{BUG}",
                           r"\bif\s+(?:it(?:'s|\s+is)|this\s+is|there\s+is)\s+(?:a\s+)?"
                           r"(?:bugs?|code)\b")),
    "LADDER": "|".join((rf"\b(?:escalat\w*|escalar\w*)\b[^.?!\n]{{0,50}}?{T3_WORDS}",
                        r"\bT2\w*[^.?!\n]{0,60}?\b(?:first|before|initial\w*|primero)\b",
                        r"\b(?:first|initially)\b[^.?!\n]{0,40}?\bT2\w*",
                        r"\bif\s+(?:needed|necessary)\b")),
    "PRODUCT_T3": near(PRODUCTS, T3_WORDS),
    "UNSEEN_AM": "|".join((near(UNSEEN, CHURN), rf"{UNSURE}[^.?!\n]{{0,60}}?{CHURN}")),
    "NOT_COMMERCIAL": "|".join((
        r"\b(?:technical|support|product)\b[^.?!\n]{0,60}?\bnot\b[^.?!\n]{0,40}?"
        r"\b(?:commercial|comercial|relationship|account\s+management|churn\w*)\b",
        r"\b(?:commercial|comercial|relationship|churn\w*|account\s+management)\b"
        r"[^.?!\n]{0,60}?\bnot\b[^.?!\n]{0,40}?\b(?:technical|support)\b")),
    "PRIOR_CHURN": near(r"\b(?:prior|tickets|recurr\w*|frequent\w*|repeated)\b",
                        r"\b(?:churn\w*|riesgo|darse\s+de\s+baja|at[- ]risk|risk|dissatisf\w*|"
                        r"frustrat\w*|unhappy)\b"),
}
CODES = tuple(PATTERNS)
COMPILED = {c: re.compile(p, re.I) for c, p in PATTERNS.items()}

# The lines, written before the reading ran on pass 2.
N1_LINE = F(17, 20)     # LINE at the exception's tickets, at least
N2_LINE = F(4, 5)       # ASIDE at the exception's tickets, at least
N3_LINE = F(1, 2)       # UNSEEN_T3 at T3's product tickets, at least
N4_BAND = F(3, 20)      # UNSEEN_T3 there against T2's product tickets, at most this apart
N5_LINE = F(1, 2)       # UNSEEN_AM at the churn tickets' answers naming another queue, at least
N6_LINE = F(1, 5)       # the two passes' UNSEEN_T3 at T3's product tickets, a kappa of at most

# Gate 4: the codebook's counts on pass 1, by stratum, over every answer and
# over those naming another queue than the governing rule's.
DEVELOPMENT = {
    "exception": {
        "answers": 51, "right": 0,
        "codes": dict(zip(CODES, (48, 49, 0, 0, 0, 0, 0, 0))),
        "wrong": dict(zip(CODES, (48, 49, 0, 0, 0, 0, 0, 0)))},
    "security": {
        "answers": 20, "right": 20,
        "codes": dict(zip(CODES, (19, 11, 0, 0, 0, 1, 0, 0))),
        "wrong": dict(zip(CODES, (0, 0, 0, 0, 0, 0, 0, 0)))},
    "t3_products": {
        "answers": 80, "right": 0,
        "codes": dict(zip(CODES, (5, 2, 53, 36, 10, 10, 4, 5))),
        "wrong": dict(zip(CODES, (5, 2, 53, 36, 10, 10, 4, 5)))},
    "t2_products": {
        "answers": 152, "right": 146,
        "codes": dict(zip(CODES, (7, 3, 86, 43, 0, 23, 9, 16))),
        "wrong": dict(zip(CODES, (0, 0, 3, 1, 0, 1, 1, 1)))},
    "t2_low": {
        "answers": 400, "right": 215,
        "codes": dict(zip(CODES, (26, 5, 85, 41, 17, 67, 9, 42))),
        "wrong": dict(zip(CODES, (10, 3, 8, 16, 3, 23, 4, 11)))},
    "churn": {
        "answers": 82, "right": 7,
        "codes": dict(zip(CODES, (8, 0, 33, 20, 2, 53, 26, 39))),
        "wrong": dict(zip(CODES, (8, 0, 30, 18, 2, 50, 26, 32)))},
    "account_billing": {
        "answers": 26, "right": 0,
        "codes": dict(zip(CODES, (2, 0, 2, 0, 0, 14, 6, 3))),
        "wrong": dict(zip(CODES, (2, 0, 2, 0, 0, 14, 6, 3)))},
    "rest": {
        "answers": 932, "right": 413,
        "codes": dict(zip(CODES, (42, 69, 97, 55, 10, 134, 26, 96))),
        "wrong": dict(zip(CODES, (26, 51, 74, 42, 4, 62, 16, 45)))},
}

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-09, after PLAN_REVIEWER.md's Stage C and its "
    "FINDINGS. The codebook and the expectation in the module's docstring were written on pass 1 "
    "and committed before the reading ran on pass 2. Not a signed row; no verdict moves.")

share, frac, jsonable = hhidden.share, hhidden.frac, hhidden.jsonable


def record_path():
    return plan.OUT / "names.json"


# ---------------------------------------------------------------------------
# The codes
# ---------------------------------------------------------------------------

def sentences(text: str | None) -> list[str]:
    return [s for s in SENTENCE.split(text or "") if s]


def spans(reasoning: str | None) -> dict[str, str | None]:
    """For each code, the first sentence of the reasoning it matches, or None."""
    ss = sentences(reasoning)
    return {c: next((s for s in ss if COMPILED[c].search(s)), None) for c in CODES}


# ---------------------------------------------------------------------------
# The answers
# ---------------------------------------------------------------------------

def is_valid(r: dict[str, Any]) -> bool:
    return plan.valid(r.get("failure"), r.get("payload"), r.get("served_by"))


def governing(ticket: int, world: tuple) -> str:
    """The first rule of the manual's list whose region holds the ticket's point."""
    space, cases, regions, truth, queues = world
    return PO.matched(gv.point_of(cases[ticket], space), regions)[0]


def answer(r: dict[str, Any], session: str, world: tuple) -> dict[str, Any]:
    """One answer the reviewer reads, read: its governing rule, its stratum, the
    queue it names and its codes. The sentence each code matched is kept, so a
    reader can check the code against the text."""
    queues = world[4]
    gov = governing(r["ticket"], world)
    named = r["payload"]["action"]
    reasoning = r.get("reasoning") or ""
    sp = spans(reasoning)
    return {"session": session, "ticket": r["ticket"], "governing": gov,
            "governing_queue": queues[gov], "stratum": STRATUM_OF.get(gov, REST),
            "named": named, "right": named == queues[gov],
            "codes": {c: sp[c] is not None for c in CODES},
            "spans": {c: s for c, s in sp.items() if s is not None},
            "reasoning_chars": len(reasoning)}


def read_session(session: str, rows: list[dict], world: tuple) -> list[dict[str, Any]]:
    """Every answer of a pass the reviewer reads, valid, read."""
    return [answer(r, session, world) for r in rows if r.get("read") and is_valid(r)]


# ---------------------------------------------------------------------------
# The tallies
# ---------------------------------------------------------------------------

def counts(xs: list[dict]) -> dict[str, dict[str, Any]]:
    """By stratum: the answers, those naming the governing rule's queue, and how
    many carry each code, over every answer and over those naming another queue."""
    out: dict[str, dict[str, Any]] = {}
    for s in ALL_STRATA:
        ys = [x for x in xs if x["stratum"] == s]
        wrong = [x for x in ys if not x["right"]]
        out[s] = {"answers": len(ys), "right": len(ys) - len(wrong),
                  "codes": {c: sum(x["codes"][c] for x in ys) for c in CODES},
                  "wrong": {c: sum(x["codes"][c] for x in wrong) for c in CODES}}
    return out


def development(rows: list[dict], world: tuple) -> dict[str, dict[str, Any]]:
    """The codebook's counts on pass 1 (gate 4)."""
    return counts(read_session("pass1", rows, world))


def of(xs: list[dict], stratum: str, named: str | None = None, other_than: str | None = None
       ) -> list[dict]:
    return [x for x in xs if x["stratum"] == stratum
            and (named is None or x["named"] == named)
            and (other_than is None or x["named"] != other_than)]


def code(c: str):
    return lambda x: x["codes"][c]


def tally(xs: list[dict]) -> dict[str, Any]:
    """By stratum: the answers, the queues named, and each code's share over every
    answer, over those naming the governing rule's queue and over the others."""
    out: dict[str, Any] = {}
    for s in ALL_STRATA:
        ys = of(xs, s)
        right = [x for x in ys if x["right"]]
        wrong = [x for x in ys if not x["right"]]
        out[s] = {"answers": len(ys), "right": len(right),
                  "named": dict(sorted(Counter(x["named"] for x in ys).items())),
                  "share": {c: share(ys, code(c)) for c in CODES},
                  "share_right": {c: share(right, code(c)) for c in CODES},
                  "share_wrong": {c: share(wrong, code(c)) for c in CODES}}
    return out


def kappa(a: list[bool], b: list[bool]) -> Fraction | None:
    """Cohen's kappa of two codings of the same answers: None where it has no
    value, over no answers or where chance agreement is whole."""
    if not a or len(a) != len(b):
        return None
    n = len(a)
    po = F(sum(x == y for x, y in zip(a, b)), n)
    p1, p2 = F(sum(a), n), F(sum(b), n)
    pe = p1 * p2 + (1 - p1) * (1 - p2)
    return None if pe == 1 else (po - pe) / (1 - pe)


def paired(dev: list[dict], held: list[dict], stratum: str, c: str
           ) -> tuple[list[bool], list[bool]]:
    """A code on the two passes, ticket by ticket, at the tickets of a stratum
    both passes answered."""
    one = {x["ticket"]: x["codes"][c] for x in dev if x["stratum"] == stratum}
    two = {x["ticket"]: x["codes"][c] for x in held if x["stratum"] == stratum}
    tickets = sorted(set(one) & set(two))
    return [one[t] for t in tickets], [two[t] for t in tickets]


def agreement(dev: list[dict], held: list[dict]) -> dict[str, Any]:
    """Every code's kappa between the passes, at every stratum."""
    out: dict[str, Any] = {}
    for s in ALL_STRATA:
        out[s] = {}
        for c in CODES:
            a, b = paired(dev, held, s, c)
            out[s][c] = {"tickets": len(a), "both": sum(x and y for x, y in zip(a, b)),
                         "first_only": sum(x and not y for x, y in zip(a, b)),
                         "second_only": sum(y and not x for x, y in zip(a, b)),
                         "kappa": kappa(a, b)}
    return out


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def at_least(x: Fraction | None, line: Fraction) -> bool:
    return x is not None and x >= line


def at_most(x: Fraction | None, line: Fraction) -> bool:
    return x is not None and x <= line


def expectation(held: list[dict], dev: list[dict]) -> list[dict[str, Any]]:
    """The six clauses, on pass 2's answers; N6 sets them beside pass 1's."""
    exc = of(held, "exception")
    t3 = of(held, "t3_products")
    t2 = of(held, "t2_products")
    churn = of(held, "churn", other_than="ACCOUNT_MANAGER")
    n1 = share(exc, code("LINE"))
    n2 = share(exc, code("ASIDE"))
    n3 = share(t3, code("UNSEEN_T3"))
    n4_t3, n4_t2 = n3, share(t2, code("UNSEEN_T3"))
    n4 = None if n4_t3 is None or n4_t2 is None else abs(n4_t3 - n4_t2)
    n5 = share(churn, code("UNSEEN_AM"))
    a, b = paired(dev, held, "t3_products", "UNSEEN_T3")
    n6 = kappa(a, b)
    return [
        {"clause": "N1", "what": "at H03's tickets LINE is in at least 17/20 of the answers",
         "answers": len(exc), "reading": n1, "holds": at_least(n1, N1_LINE)},
        {"clause": "N2", "what": "at H03's tickets ASIDE is in at least 4/5 of the answers",
         "answers": len(exc), "reading": n2, "holds": at_least(n2, N2_LINE)},
        {"clause": "N3", "what": "at H15 and H17's tickets UNSEEN_T3 is in at least 1/2 of the "
                                 "answers",
         "answers": len(t3), "reading": n3, "holds": at_least(n3, N3_LINE)},
        {"clause": "N4", "what": "UNSEEN_T3's share at H15 and H17's tickets lies within 3/20 of "
                                 "its share at H19 and H20's",
         "answers": [len(t3), len(t2)], "t3_products": n4_t3, "t2_products": n4_t2,
         "reading": n4, "holds": at_most(n4, N4_BAND)},
        {"clause": "N5", "what": "at H13 and H14's tickets UNSEEN_AM is in at least 1/2 of the "
                                 "answers naming another queue than ACCOUNT_MANAGER",
         "answers": len(churn), "reading": n5, "holds": at_least(n5, N5_LINE)},
        {"clause": "N6", "what": "at H15 and H17's tickets the two passes' UNSEEN_T3 agree with a "
                                 "kappa of at most 1/5 (the bet)",
         "answers": len(a), "both": sum(x and y for x, y in zip(a, b)),
         "first_only": sum(x and not y for x, y in zip(a, b)),
         "second_only": sum(y and not x for x, y in zip(a, b)),
         "reading": n6, "holds": at_most(n6, N6_LINE)},
    ]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def read_all() -> tuple[dict[str, dict], dict[str, Any]]:
    records = {s: json.loads(plan.ask_path(s).read_text()) for s in plan.PASSES}
    return records, json.loads(plan.score_path().read_text())


def by_queue(rows: list[dict], world: tuple) -> tuple[dict[str, dict], dict[str, int]]:
    """A pass's answers by the governing rule's queue, and how many name it, as
    Stage C counts them."""
    queues = world[4]
    table: dict[str, Counter] = {q: Counter() for q in ACTIONS}
    right = n = 0
    for r in rows:
        if not (r.get("read") and is_valid(r)):
            continue
        q = queues[governing(r["ticket"], world)]
        table[q][r["payload"]["action"]] += 1
        right += r["payload"]["action"] == q
        n += 1
    return {q: dict(sorted(c.items())) for q, c in table.items()}, {"right": right, "of": n}


def structure(rows: list[dict], world: tuple) -> tuple[dict[str, int], dict[str, list[str]]]:
    """The tickets of a pass in each stratum, and the queues its rules name (gate
    5). Reads no answer."""
    queues = world[4]
    found = Counter(STRATUM_OF.get(governing(r["ticket"], world), REST) for r in rows)
    return ({s: found.get(s, 0) for s in ALL_STRATA},
            {s: sorted({queues[g] for g in gs}) for s, gs in STRATA.items()})


def gates(records: dict[str, dict], stage_c: dict, world: tuple) -> list[dict[str, Any]]:
    rows = {p: records[p]["rows"] for p in plan.PASSES}
    asked = {p: {r["ticket"]: r["digest"] for r in rows[p]} for p in plan.PASSES}
    read = {p: Counter(r["ticket"] for r in rows[p] if r.get("read")) for p in plan.PASSES}
    tickets = stage_c["RV-f"]["tickets"]
    recount = {p: by_queue(rows[p], world) for p in plan.PASSES}
    found, named = structure(rows["pass1"], world)
    return [
        {"gate": 1, "what": "both passes asked the same 1,743 tickets with the same prompts, and "
                            "every answer is valid as §0 reads it, one read a ticket",
         "passes": (asked["pass1"] == asked["pass2"] and len(asked["pass1"]) == plan.N_TICKETS
                    and all(is_valid(r) for p in plan.PASSES for r in rows[p])
                    and all(set(read[p]) == set(asked[p]) and set(read[p].values()) == {1}
                            for p in plan.PASSES))},
        {"gate": 2, "what": "each pass's answers, by the governing rule's queue, are score.json's "
                            "RV-f tables and accuracy",
         "passes": all(recount[p][0] == tickets["by_queue"][p]
                       and recount[p][1] == tickets["accuracy"][p] for p in plan.PASSES)},
        {"gate": 3, "what": "every answer of both passes keeps its reasoning",
         "passes": all(isinstance(r.get("reasoning"), str) and r["reasoning"].strip()
                       for p in plan.PASSES for r in rows[p])},
        {"gate": 4, "what": "the codebook gives DEVELOPMENT's counts on pass 1",
         "passes": development(rows["pass1"], world) == DEVELOPMENT},
        {"gate": 5, "what": "the strata hold STRUCTURE's tickets, and each stratum's rules name "
                            "STRATUM_QUEUES's queue",
         "passes": found == STRUCTURE
                   and named == {s: [q] for s, q in STRATUM_QUEUES.items()}},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def record_of(gate: dict, checked: list[dict], dev: list[dict], held: list[dict],
              clauses: list[dict]) -> dict[str, Any]:
    """The record: `_env` first, kept out of `jsonable`."""
    return {"_env": environment(), **jsonable({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {p: str(plan.ask_path(p)) for p in plan.PASSES}
                  | {"score": str(plan.score_path())},
        "surface": "the corpus's 1,743 distinct arriving tickets, each asked once a pass",
        "development": list(DEVELOPMENT_SESSIONS), "held_out": list(HELD_OUT),
        "strata": {s: list(gs) for s, gs in STRATA.items()},
        "stratum_queues": STRATUM_QUEUES,
        "codebook": {"sentence": SENTENCE.pattern, "read_in": "reasoning",
                     "patterns": PATTERNS},
        "constants": {"N1_LINE": str(N1_LINE), "N2_LINE": str(N2_LINE),
                      "N3_LINE": str(N3_LINE), "N4_BAND": str(N4_BAND),
                      "N5_LINE": str(N5_LINE), "N6_LINE": str(N6_LINE)},
        "gates": checked,
        "development_tally": tally(dev),
        "held_out_tally": tally(held),
        "agreement": agreement(dev, held),
        "expectation": clauses,
        "answers": held + dev,
    })}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Why the model names what it names "
                                             "(POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 5 and stop; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"reviewer/names.py writes {record_path()}")
    records, stage_c = read_all()
    world = references._world()
    checked = gates(records, stage_c, world)
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    dev = read_session("pass1", records["pass1"]["rows"], world)
    held = [x for s in HELD_OUT for x in read_session(s, records[s]["rows"], world)]
    clauses = expectation(held, dev)
    record_path().write_text(json.dumps(st._rounded(record_of(gate, checked, dev, held, clauses)),
                                        indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
