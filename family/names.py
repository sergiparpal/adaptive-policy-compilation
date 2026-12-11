"""
WHY HY3 NAMES WHAT IT NAMES.
`PLAN_FAMILY.md` asked `tencent/hy3`, pinned to Tencent's fp8 endpoint, the
reviewer's plain question under level 1's catalogue with reasoning on, at the
1,743 arriving tickets in two passes, beside deepseek asked again in the same
sessions. Like deepseek, it named `SECURITY_INCIDENT` at every ticket of the
policy's exception (`FA-f`), and `T2_TECHNICAL` at every one of
`T3_ENGINEERING`'s tickets at the products of severity 2. Its reasoning is kept
whole and was not coded. `FINDINGS_FAMILY.md`, *What this does not settle*, and
`IDEAS.md` carry the question: whether `reviewer/names.py`'s reading of
deepseek, that the model names by the line an attribute evokes, is hy3's too.
Opened at Sergi's word on 2026-12-11, after Stage C. Free on the records.
POST-RUN.

--------------------------------------------------------------------------
THE QUESTION
--------------------------------------------------------------------------
For every answer of hy3 the reviewer reads, one a ticket and all valid, it
reads what `reviewer/names.py` reads: the ticket's governing rule, its stratum,
the queue hy3 named, and its reasoning by the same eight codes. The strata are
`reviewer/names.py`'s, imported and not changed. deepseek's answers of the same
sessions are read the same way, beside hy3's, and adjudicate nothing but `F7`.

--------------------------------------------------------------------------
THE CODEBOOK: DEEPSEEK'S, WITH A SPANISH ALTERNATIVE FROZEN ON HY3'S PASS 1
--------------------------------------------------------------------------
**deepseek's codebook did not carry to hy3 as it stood.** Read on hy3's pass 1,
`UNSEEN_T3` matched 7 of the 80 answers at `t3_products`, where it had matched
53 of deepseek's. Read by hand, the reasonings said the same thing in other
words:
- **hy3 reasons in Spanish** in most answers, whatever the ticket's language:
  the prompt is Spanish. By a count of common words, 1,365 of its 1,742 read
  answers on pass 1; deepseek reasoned in English at all 1,743.
- **Where deepseek says *bug*, hy3 says *fallo* or *failure***, the
  catalogue's own word: *no sabemos si es un fallo de codigo*, *we don't know
  if it's a failure needing code investigation*.

So every code is deepseek's pattern **or** an alternative written on hy3's pass
1 (`ES`). deepseek's patterns are `reviewer/names.py`'s, imported and not
changed; gate 4 holds them to it. The alternatives:

  LINE            *no autorizado*;
  ASIDE           *independientemente*, *aunque*, *a pesar*, *pese a*, *sin
                  importar*, *prevalece*, *tiene prioridad*, *por encima*,
                  *manda*, within 80 characters of *severidad*, *gravedad*,
                  *tier*, *free*, *gratuito*, *baja* or *otros factores*;
  UNSEEN_T3       a Spanish negation within 60 characters of *informacion*,
                  *indica*, *evidencia*, *sabemos*, *dice* and their kin, within
                  80 of deepseek's bug words or *fallo*, *failure*; deepseek's
                  own negation within 80 of *fallo* or *failure*; *no estamos
                  seguros*, *no esta claro*, *desconocido* within 60 of them;
                  *si es un fallo*, *a menos que se indique que es un bug*; and
                  *if it's a failure*;
  LADDER          *escal...* within 50 of T3; *T2 ... primero*, *antes*,
                  *inicialmente*; *primero ... T2*; *si hace falta*, *si es
                  necesario*;
  PRODUCT_T3      *api* or *integraciones* within 80 of T3 or an engineer;
  UNSEEN_AM       the Spanish negation and its object within 80 of churn's
                  words, deepseek's or *relacion*, *abandono*, *cancelacion*,
                  *insatisfecho*, *frustrado*, *descontento*;
  NOT_COMMERCIAL  *tecnico*, *soporte* or *producto*, then *no*, then
                  *comercial*, *relacion*, *churn* or *gestion de cuenta*, and
                  the reverse;
  PRIOR_CHURN     *previos*, *anteriores*, *recurrente*, *frecuente*,
                  *repetido*, *reiterado*, *tickets* or *prior* within 80 of
                  churn, *riesgo*, *darse de baja*, *insatisfecho*, *frustrado*,
                  *descontento*, *abandono* or *cancelacion*.

**The alternatives barely move deepseek.** On deepseek's answers of this plan's
pass 1 the widened codebook moves no code at any stratum by more than three answers but
`PRIOR_CHURN`, by 13 at `rest`, by 3 at `t2_low` and by 1 at three others.

**Pass 1 is the development set.** Its 1,742 read answers were read for the
alternatives. Their counts are `DEVELOPMENT`, which gate 4 recomputes. By
stratum, the answers, those naming the governing rule's queue, and how many
carry each code:

                   answers  right  LINE  ASIDE  UNSEEN_T3  LADDER  PRODUCT_T3
  exception             51      0    51     50          0       0           1
  security              20     20    20     16          0       0           0
  t3_products           80      0     4      7         65       2          21
  t2_products          152    150    25     18        116      10           2
  t2_low               400    221    40     68        300      19          91
  churn                 82      0    13      6         68       7          10
  account_billing       26      0     3      6          7       0           1
  rest                 931    403   102    193        434      23          47

                   UNSEEN_AM  NOT_COMMERCIAL  PRIOR_CHURN
  exception                0               0            0
  security                 1               0            1
  t3_products             30               2            8
  t2_products             83               5           23
  t2_low                 197               7           56
  churn                   75              22           55
  account_billing         26               4           11
  rest                   373              13          134

hy3 named another queue than `ACCOUNT_MANAGER` at all 82 `churn` answers. 75
carry `UNSEEN_AM`, 22 `NOT_COMMERCIAL` and 55 `PRIOR_CHURN`. One ticket of
`rest` abstains on pass 1: no answer of it was valid.

- **What the drafter read of them**: reasonings at `t3_products`, whole, by
  hand; the sentences candidate probes matched at `t3_products` and `churn`, and
  at `exception` those that set an attribute aside; and, for each code the
  clauses read, a sample of the sentences the widened code matched at the
  stratum it is read on and at one other.
- **`UNSEEN_T3` reads more than T3's tickets.** hy3 walks every line of the
  catalogue and rules each out, and at most technical tickets it says the ticket
  does not show a code fault: 300 of the 400 answers at `t2_low`. deepseek
  said it at 84.
- **`ASIDE`'s *aunque* is loose away from the exception.** It matches *aunque
  off_hours es false, la severidad es 1*, which sets nothing aside. No clause
  reads `ASIDE` outside `exception`, where every matched sentence read set
  severity or the tier aside for the keyword.
- **`UNSEEN_T3`'s *si es un fallo* matched one sentence that routes a failure
  to T2.** It was kept, as deepseek's *if it's a bug* is kept.
- **hy3 seldom puts T2 before T3.** `LADDER` is in 2 of the 80 answers at
  `t3_products`, where deepseek's was in 36 on its closed pass 1 and 31 on this
  plan's. Probed for *escal*, *primer*, *segundo nivel* and *first* there, hy3
  wrote the ladder once more, in a sentence the code already matched; the rest
  were the catalogue's lines.

**Codes tried on pass 1 and dropped**: none beyond `reviewer/names.py`'s. The
alternatives were added to the eight codes, and no code was added.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. hy3's two passes asked the same 1,743 tickets with the same prompts, and
     every answer the reviewer reads is valid as §0 reads it for hy3's pin, one
     read a ticket; on pass 1 one ticket abstains, on pass 2 none;
  2. each pass's read answers, by `reviewer/names.py`'s strata, are
     `score.json`'s `FA-g` strata for hy3, with the abstaining ticket;
  3. every answer hy3's passes read keeps its reasoning;
  4. deepseek's patterns are `reviewer/names.py`'s, and the widened codebook
     gives `DEVELOPMENT`'s counts on hy3's pass 1;
  5. the strata hold `reviewer/names.py`'s `STRUCTURE` on hy3's tickets, and
     each stratum's rules name its queue.

It refuses to write if any gate fails, and while `PLAN_FAMILY.md` is unsigned,
like every writer of the package. `--dry-run` runs the gates and writes
nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
Every clause reads hy3's pass 2; F6 sets it beside hy3's pass 1, and F7 beside
deepseek's pass 2. **Pass 2 asked the same prompts as pass 1**, so a clause that
holds says the reading carries to another draw of the same prompts, not to
other tickets. F1 to F6 are `reviewer/names.py`'s N1 to N6 at the same lines.

  F1. **At the policy's exception hy3 reads the keyword by security's line.**
      At `H03`'s tickets, `LINE` is in at least 17/20 of the answers.
  F2. **It sets aside the attributes the exception reads.** At `H03`'s tickets,
      `ASIDE` is in at least 4/5 of the answers.
  F3. **At T3's tickets it says the ticket does not show a fault.** At `H15`
      and `H17`'s tickets, `UNSEEN_T3` is in at least 1/2 of the answers.
  F4. **The product does not move it.** `UNSEEN_T3`'s share at `H15` and
      `H17`'s tickets lies within 3/20 of its share at `H19` and `H20`'s.
  F5. **At the churn tickets it sees no churn.** At `H13` and `H14`'s tickets,
      `UNSEEN_AM` is in at least 1/2 of the answers that name another queue
      than `ACCOUNT_MANAGER`.
  F6. **Which of T3's tickets draw it is the draw's** (the bet). At `H15` and
      `H17`'s tickets, hy3's pass 1 and pass 2 `UNSEEN_T3`, ticket by ticket,
      agree with a Cohen's kappa of at most 1/5.
  F7. **hy3 does not put T2 before T3, where deepseek does.** At `H15` and
      `H17`'s tickets, `LADDER` is in at most 1/10 of hy3's answers and in at
      least 1/4 of deepseek's, on pass 2.

A share over no answers, or a kappa without value, fails the clause that reads
it.

**The drafter's account.** hy3 reads the catalogue as deepseek does: it names
the queue whose line one of the ticket's attributes evokes.
- **The keyword evokes security's line** (F1), and hy3 sets the low severity
  and the small tier aside for it (F2), as the catalogue, which states no
  exception, leaves it to.
- **T3's line asks for a fault an engineer must investigate**, and no attribute
  shows one: hy3 says so at T3's tickets (F3), and at T2's of the same severity
  as often (F4), since the policy parts them by product, which no line names.
- **The churn line asks for an account at risk**, and hy3 says no risk is shown
  (F5).
- **Where it parts from deepseek is the ladder** (F7). deepseek names T2 as the
  stop before T3; hy3 names T2 as the queue of a technical incident that shows
  no code fault, and seldom says T3 comes after.
- **F1, F5 and F7 are trusted most**, then F2, F3 and F4. F4 bands a gap of
  about a twentieth on pass 1.
- **The bet is F6.** deepseek's sentence was the draw's (`reviewer/names.py`'s
  N6 held). hy3 says it at four answers in five, so a kappa near zero needs the
  fifth to fall at other tickets each pass. If F6 fails, something in a ticket
  keeps hy3 from saying it, and the account misses what.

**What the drafter had seen**:
- `FINDINGS_FAMILY.md` whole, with Stage C's tables of both models' answers by
  these strata, so the queues hy3's pass 2 named were known before the reading,
  and its reasonings were not;
- `reviewer/names.py`, its record and the section of `FINDINGS_REVIEWER.md` it
  wrote;
- **hy3's pass 1, and deepseek's pass 1 of this plan**, the development set, as
  said above;
- the texts of the system prompt and of the question, and the hidden policy,
  whose rules name the strata.

**What the drafter had not seen**: any reasoning of pass 2, of either model,
and any code run on it. The gates had not been run either.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Opened at Sergi's word on 2026-12-11, after `PLAN_FAMILY.md`'s
Stage C and its FINDINGS. The widened codebook and the expectation above were
written on pass 1 and committed before the reading ran on pass 2. Not a signed
row, not on `STATUS.md`'s scoreboard, not a calibration event. Zero API calls.

Usage:  python3 -m family.names --dry-run   # gates 1 to 5; writes nothing
        PYTHONHASHSEED=0 python3 -m family.names
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from fractions import Fraction
from typing import Any

from harness.provenance import describe, environment

from halves import hidden as hhidden
from reuse import structure as st
from reviewer import names as RN
from whole import references

from . import plan

F = Fraction
MODEL = plan.FAMILY
REFERENCE = plan.REFERENCE
PASSES = ("rv1", "rv2")
DEVELOPMENT_SESSIONS = ("rv1",)
HELD_OUT = ("rv2",)
SCORE_PASS = {"rv1": "pass1", "rv2": "pass2"}
ABSTAINING = {"rv1": 1, "rv2": 0}      # gate 1: tickets with no valid answer, as Stage C found
CODES = RN.CODES

# ---------------------------------------------------------------------------
# The codebook: deepseek's, or a Spanish alternative frozen on hy3's pass 1
# ---------------------------------------------------------------------------

near = RN.near
NEG_ES = r"\b(?:no|sin|ni|tampoco|nada|ning[uú]n\w*|insuficiente\w*)\b"
SHOWN_ES = (r"\b(?:informaci[oó]n|info|indic\w*|evidencia\w*|especific\w*|sabemos|sabe|consta|"
            r"clar[oa]|detalles?|menci[oó]n\w*|menciona\w*|confirm\w*|expl[ií]cit\w*|determin\w*|"
            r"suficiente|sugier\w*|dice|muestra|se[ñn]al\w*|indicio\w*|datos?)\b")
UNSURE_ES = (r"\b(?:no\s+(?:estoy|estamos)\s+segur\w*|inciert[oa]|dudos[oa]|"
             r"no\s+est[aá]\s+clar[oa]|desconoc\w*)\b")
BUG_X = rf"(?:{RN.BUG}|\b(?:fallos?|failures?)\b)"
CHURN_ES = (rf"(?:{RN.CHURN}|\b(?:relaci[oó]n|abandono|cancel\w*|insatisf\w*|frustra\w*|"
            r"descontent\w*)\b)")
UNSEEN_ES = rf"{NEG_ES}[^.?!\n]{{0,60}}?{SHOWN_ES}"
SET_ASIDE_ES = (r"\b(?:independientemente|aunque|a\s+pesar|pese\s+a|sin\s+importar|prevalec\w*|"
                r"tiene\s+prioridad|por\s+encima|manda)\b")
WHAT_ES = (r"\b(?:severidad|gravedad|tier|free|gratuit\w*|baja|"
           r"otros\s+(?:factores|atributos|condiciones))\b")
ES = {
    "LINE": r"\b(?:no\s+autorizad\w*)",
    "ASIDE": near(SET_ASIDE_ES, WHAT_ES),
    "UNSEEN_T3": "|".join((near(UNSEEN_ES, BUG_X), near(RN.UNSEEN, BUG_X),
                           rf"{UNSURE_ES}[^.?!\n]{{0,60}}?{BUG_X}",
                           r"\b(?:si|a\s+menos\s+que)\s+(?:es|fuera|sea|se\s+trat[ae]\s+de|"
                           r"se\s+indique\s+que\s+(?:es|sea))\s+(?:un\s+)?(?:bug|fallo|error)\w*",
                           r"\bif\s+(?:it(?:'s|\s+is)|this\s+is)\s+(?:a\s+)?failure")),
    "LADDER": "|".join((rf"\bescal\w*\b[^.?!\n]{{0,50}}?{RN.T3_WORDS}",
                        r"\bT2\w*[^.?!\n]{0,60}?\b(?:primero|antes|inicial\w*)\b",
                        r"\b(?:primero|inicialmente)\b[^.?!\n]{0,40}?\bT2\w*",
                        r"\bsi\s+(?:es|fuera|fuese|hace|hiciera|resulta)\s+(?:falta|necesari\w*)\b")),
    "PRODUCT_T3": near(r"\b(?:api|apis|integraci\w*)\b", RN.T3_WORDS),
    "UNSEEN_AM": "|".join((near(UNSEEN_ES, CHURN_ES), rf"{UNSURE_ES}[^.?!\n]{{0,60}}?{CHURN_ES}")),
    "NOT_COMMERCIAL": "|".join((
        r"\b(?:t[eé]cnic\w*|soporte|producto)\b[^.?!\n]{0,60}?\bno\b[^.?!\n]{0,40}?"
        r"\b(?:comercial|relaci[oó]n|churn\w*|gesti[oó]n\s+de\s+cuentas?)\b",
        r"\b(?:comercial|relaci[oó]n|churn\w*)\b[^.?!\n]{0,60}?\bno\b[^.?!\n]{0,40}?"
        r"\b(?:t[eé]cnic\w*|soporte)\b")),
    "PRIOR_CHURN": near(r"\b(?:prior\w*|tickets|previos|anteriores|recurren\w*|frecuen\w*|"
                        r"repetid\w*|reiterad\w*)\b",
                        r"\b(?:churn\w*|riesgo|darse\s+de\s+baja|insatisf\w*|frustra\w*|"
                        r"descontent\w*|abandono|cancel\w*)\b"),
}
PATTERNS = {c: f"(?:{RN.PATTERNS[c]})|(?:{ES[c]})" for c in CODES}
COMPILED = {c: re.compile(p, re.I) for c, p in PATTERNS.items()}

# The language of a reasoning, by a count of common words: reported, read by no
# clause.
ES_WORDS = re.compile(r"\b(?:el|la|que|de|es|para|no|una|por|con)\b", re.I)
EN_WORDS = re.compile(r"\b(?:the|is|that|of|for|not|with|to|and)\b", re.I)

# The lines, written before the reading ran on pass 2. F1 to F6 are N1 to N6's.
F1_LINE = F(17, 20)     # LINE at the exception's tickets, at least
F2_LINE = F(4, 5)       # ASIDE at the exception's tickets, at least
F3_LINE = F(1, 2)       # UNSEEN_T3 at T3's product tickets, at least
F4_BAND = F(3, 20)      # UNSEEN_T3 there against T2's product tickets, at most this apart
F5_LINE = F(1, 2)       # UNSEEN_AM at the churn tickets' answers naming another queue, at least
F6_LINE = F(1, 5)       # hy3's two passes' UNSEEN_T3 at T3's product tickets, a kappa of at most
F7_HY3 = F(1, 10)       # LADDER at T3's product tickets, hy3, at most
F7_REFERENCE = F(1, 4)  # and deepseek, at least

# Gate 4: the widened codebook's counts on hy3's pass 1, by stratum, over every
# answer and over those naming another queue than the governing rule's.
DEVELOPMENT: dict[str, dict[str, Any]] = {
    "exception": {
        "answers": 51, "right": 0,
        "codes": dict(zip(CODES, (51, 50, 0, 0, 1, 0, 0, 0))),
        "wrong": dict(zip(CODES, (51, 50, 0, 0, 1, 0, 0, 0)))},
    "security": {
        "answers": 20, "right": 20,
        "codes": dict(zip(CODES, (20, 16, 0, 0, 0, 1, 0, 1))),
        "wrong": dict(zip(CODES, (0, 0, 0, 0, 0, 0, 0, 0)))},
    "t3_products": {
        "answers": 80, "right": 0,
        "codes": dict(zip(CODES, (4, 7, 65, 2, 21, 30, 2, 8))),
        "wrong": dict(zip(CODES, (4, 7, 65, 2, 21, 30, 2, 8)))},
    "t2_products": {
        "answers": 152, "right": 150,
        "codes": dict(zip(CODES, (25, 18, 116, 10, 2, 83, 5, 23))),
        "wrong": dict(zip(CODES, (0, 0, 2, 0, 0, 1, 0, 0)))},
    "t2_low": {
        "answers": 400, "right": 221,
        "codes": dict(zip(CODES, (40, 68, 300, 19, 91, 197, 7, 56))),
        "wrong": dict(zip(CODES, (15, 40, 135, 11, 38, 83, 3, 30)))},
    "churn": {
        "answers": 82, "right": 0,
        "codes": dict(zip(CODES, (13, 6, 68, 7, 10, 75, 22, 55))),
        "wrong": dict(zip(CODES, (13, 6, 68, 7, 10, 75, 22, 55)))},
    "account_billing": {
        "answers": 26, "right": 0,
        "codes": dict(zip(CODES, (3, 6, 7, 0, 1, 26, 4, 11))),
        "wrong": dict(zip(CODES, (3, 6, 7, 0, 1, 26, 4, 11)))},
    "rest": {
        "answers": 931, "right": 403,
        "codes": dict(zip(CODES, (102, 193, 434, 23, 47, 373, 13, 134))),
        "wrong": dict(zip(CODES, (67, 122, 281, 18, 28, 181, 7, 66)))},
}

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-11, after PLAN_FAMILY.md's Stage C and its FINDINGS. "
    "The widened codebook and the expectation in the module's docstring were written on hy3's "
    "pass 1 and committed before the reading ran on pass 2. Not a signed row; no verdict moves.")

share, jsonable = hhidden.share, hhidden.jsonable


def record_path():
    return plan.OUT / "names.json"


# ---------------------------------------------------------------------------
# The codes
# ---------------------------------------------------------------------------

def spans(reasoning: str | None) -> dict[str, str | None]:
    """For each code, the first sentence of the reasoning it matches, or None."""
    ss = RN.sentences(reasoning)
    return {c: next((s for s in ss if COMPILED[c].search(s)), None) for c in CODES}


def language(reasoning: str | None) -> str:
    text = reasoning or ""
    return "es" if len(ES_WORDS.findall(text)) > len(EN_WORDS.findall(text)) else "en"


# ---------------------------------------------------------------------------
# The answers
# ---------------------------------------------------------------------------

def is_valid(r: dict[str, Any], model: str) -> bool:
    return plan.valid("rv", plan.provider_name(model), r.get("failure"), r.get("payload"),
                      r.get("served_by"))


def answer(r: dict[str, Any], session: str, world: tuple) -> dict[str, Any]:
    """One answer the reviewer reads, read: its governing rule, its stratum, the
    queue it names, its codes and its language. The sentence each code matched
    is kept, so a reader can check the code against the text."""
    queues = world[4]
    gov = RN.governing(r["ticket"], world)
    named = r["payload"]["action"]
    reasoning = r.get("reasoning") or ""
    sp = spans(reasoning)
    return {"session": session, "model": r["model"], "ticket": r["ticket"], "governing": gov,
            "governing_queue": queues[gov], "stratum": RN.STRATUM_OF.get(gov, RN.REST),
            "named": named, "right": named == queues[gov],
            "codes": {c: sp[c] is not None for c in CODES},
            "spans": {c: s for c, s in sp.items() if s is not None},
            "language": language(reasoning), "reasoning_chars": len(reasoning)}


def read_session(session: str, rows: list[dict], world: tuple, model: str = MODEL
                 ) -> list[dict[str, Any]]:
    """Every answer of a pass the reviewer reads for `model`, valid, read."""
    return [answer(r, session, world) for r in rows
            if r.get("model") == model and r.get("lane") == "rv" and r.get("read")
            and is_valid(r, model)]


def development(rows: list[dict], world: tuple) -> dict[str, dict[str, Any]]:
    """The widened codebook's counts on hy3's pass 1 (gate 4)."""
    return RN.counts(read_session("rv1", rows, world))


def by_language(xs: list[dict]) -> dict[str, Any]:
    """By stratum and the reasoning's language: the answers and each code's count."""
    out: dict[str, Any] = {}
    for s in RN.ALL_STRATA:
        out[s] = {}
        for lang in ("es", "en"):
            ys = [x for x in xs if x["stratum"] == s and x["language"] == lang]
            out[s][lang] = {"answers": len(ys),
                            "codes": {c: sum(x["codes"][c] for x in ys) for c in CODES}}
    return out


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def expectation(held: list[dict], dev: list[dict], reference: list[dict]
                ) -> list[dict[str, Any]]:
    """The seven clauses, on hy3's pass 2; F6 sets them beside hy3's pass 1, and
    F7 beside deepseek's pass 2."""
    of, code = RN.of, RN.code
    exc, t3, t2 = of(held, "exception"), of(held, "t3_products"), of(held, "t2_products")
    churn = of(held, "churn", other_than="ACCOUNT_MANAGER")
    ref_t3 = of(reference, "t3_products")
    f1, f2 = share(exc, code("LINE")), share(exc, code("ASIDE"))
    f3 = share(t3, code("UNSEEN_T3"))
    f4_t2 = share(t2, code("UNSEEN_T3"))
    f4 = None if f3 is None or f4_t2 is None else abs(f3 - f4_t2)
    f5 = share(churn, code("UNSEEN_AM"))
    a, b = RN.paired(dev, held, "t3_products", "UNSEEN_T3")
    f6 = RN.kappa(a, b)
    f7_hy3, f7_ref = share(t3, code("LADDER")), share(ref_t3, code("LADDER"))
    return [
        {"clause": "F1", "what": "at H03's tickets LINE is in at least 17/20 of the answers",
         "answers": len(exc), "reading": f1, "holds": RN.at_least(f1, F1_LINE)},
        {"clause": "F2", "what": "at H03's tickets ASIDE is in at least 4/5 of the answers",
         "answers": len(exc), "reading": f2, "holds": RN.at_least(f2, F2_LINE)},
        {"clause": "F3", "what": "at H15 and H17's tickets UNSEEN_T3 is in at least 1/2 of the "
                                 "answers",
         "answers": len(t3), "reading": f3, "holds": RN.at_least(f3, F3_LINE)},
        {"clause": "F4", "what": "UNSEEN_T3's share at H15 and H17's tickets lies within 3/20 of "
                                 "its share at H19 and H20's",
         "answers": [len(t3), len(t2)], "t3_products": f3, "t2_products": f4_t2,
         "reading": f4, "holds": RN.at_most(f4, F4_BAND)},
        {"clause": "F5", "what": "at H13 and H14's tickets UNSEEN_AM is in at least 1/2 of the "
                                 "answers naming another queue than ACCOUNT_MANAGER",
         "answers": len(churn), "reading": f5, "holds": RN.at_least(f5, F5_LINE)},
        {"clause": "F6", "what": "at H15 and H17's tickets hy3's two passes' UNSEEN_T3 agree with "
                                 "a kappa of at most 1/5 (the bet)",
         "answers": len(a), "both": sum(x and y for x, y in zip(a, b)),
         "first_only": sum(x and not y for x, y in zip(a, b)),
         "second_only": sum(y and not x for x, y in zip(a, b)),
         "reading": f6, "holds": RN.at_most(f6, F6_LINE)},
        {"clause": "F7", "what": "at H15 and H17's tickets LADDER is in at most 1/10 of hy3's "
                                 "answers and at least 1/4 of deepseek's, on pass 2",
         "answers": [len(t3), len(ref_t3)], "hy3": f7_hy3, "deepseek": f7_ref,
         "reading": f7_hy3,
         "holds": RN.at_most(f7_hy3, F7_HY3) and RN.at_least(f7_ref, F7_REFERENCE)},
    ]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def read_all() -> tuple[dict[str, dict], dict[str, Any]]:
    records = {s: json.loads(plan.ask_path(s).read_text()) for s in PASSES}
    return records, json.loads(plan.score_path().read_text())


def mine(rows: list[dict], model: str = MODEL) -> list[dict]:
    return [r for r in rows if r.get("model") == model and r.get("lane") == "rv"]


def strata_of(rows: list[dict], world: tuple) -> dict[str, dict[str, Any]]:
    """A pass's read answers of hy3 by stratum, the queues named, with its
    abstaining tickets, as Stage C's `FA-g` strata count them."""
    asked = {r["ticket"] for r in mine(rows)}
    read = {r["ticket"]: r["payload"]["action"] for r in mine(rows)
            if r.get("read") and is_valid(r, MODEL)}
    out: dict[str, Counter] = {s: Counter() for s in RN.ALL_STRATA}
    for t in asked:
        out[RN.STRATUM_OF.get(RN.governing(t, world), RN.REST)][read.get(t) or "abstains"] += 1
    return {s: dict(sorted(c.items())) for s, c in out.items()}


def gates(records: dict[str, dict], stage_c: dict, world: tuple) -> list[dict[str, Any]]:
    rows = {p: mine(records[p]["rows"]) for p in PASSES}
    digests = {p: {r["ticket"]: r["digest"] for r in rows[p]} for p in PASSES}
    read = {p: Counter(r["ticket"] for r in rows[p] if r.get("read")) for p in PASSES}
    strata = stage_c["FA-g"]["reviewer"]["strata"][MODEL]
    found, named = RN.structure([{"ticket": t} for t in digests["rv1"]], world)
    return [
        {"gate": 1, "what": "hy3's two passes asked the same 1,743 tickets with the same prompts, "
                            "and every answer the reviewer reads is valid for hy3's pin, one read "
                            "a ticket; one ticket abstains on pass 1 and none on pass 2",
         "passes": (all(len({r["digest"] for r in rows[p] if r["ticket"] == t}) == 1
                        for p in PASSES for t in digests[p])
                    and digests["rv1"] == digests["rv2"]
                    and len(digests["rv1"]) == plan.N_TICKETS
                    and all(is_valid(r, MODEL) for p in PASSES for r in rows[p] if r.get("read"))
                    and all(set(read[p].values()) <= {1}
                            and len(digests[p]) - len(read[p]) == ABSTAINING[p]
                            for p in PASSES))},
        {"gate": 2, "what": "each pass's read answers, by reviewer/names.py's strata, are "
                            "score.json's FA-g strata for hy3, with the abstaining ticket",
         "passes": all(strata_of(records[p]["rows"], world)
                       == {s: v["named"] for s, v in strata[SCORE_PASS[p]].items()}
                       for p in PASSES)},
        {"gate": 3, "what": "every answer hy3's passes read keeps its reasoning",
         "passes": all(isinstance(r.get("reasoning"), str) and r["reasoning"].strip()
                       for p in PASSES for r in rows[p] if r.get("read"))},
        {"gate": 4, "what": "deepseek's patterns are reviewer/names.py's, and the widened "
                            "codebook gives DEVELOPMENT's counts on hy3's pass 1",
         "passes": (all(PATTERNS[c] == f"(?:{RN.PATTERNS[c]})|(?:{ES[c]})" for c in CODES)
                    and development(records["rv1"]["rows"], world) == DEVELOPMENT)},
        {"gate": 5, "what": "the strata hold reviewer/names.py's STRUCTURE on hy3's tickets, and "
                            "each stratum's rules name its queue",
         "passes": found == RN.STRUCTURE
                   and named == {s: [q] for s, q in RN.STRATUM_QUEUES.items()}},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def record_of(gate: dict, checked: list[dict], dev: list[dict], held: list[dict],
              reference: dict[str, list[dict]], clauses: list[dict]) -> dict[str, Any]:
    """The record: `_env` first, kept out of `jsonable`. deepseek's answers are
    kept as tallies; hy3's whole."""
    return {"_env": environment(), **jsonable({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {p: str(plan.ask_path(p)) for p in PASSES} | {"score": str(plan.score_path())},
        "surface": "the corpus's 1,743 distinct arriving tickets, each asked once a pass",
        "model": plan.MODELS[MODEL], "reference": plan.MODELS[REFERENCE],
        "development": list(DEVELOPMENT_SESSIONS), "held_out": list(HELD_OUT),
        "strata": {s: list(gs) for s, gs in RN.STRATA.items()},
        "stratum_queues": RN.STRATUM_QUEUES,
        "codebook": {"sentence": RN.SENTENCE.pattern, "read_in": "reasoning",
                     "reference_patterns": RN.PATTERNS, "es": ES, "patterns": PATTERNS},
        "constants": {"F1_LINE": str(F1_LINE), "F2_LINE": str(F2_LINE),
                      "F3_LINE": str(F3_LINE), "F4_BAND": str(F4_BAND),
                      "F5_LINE": str(F5_LINE), "F6_LINE": str(F6_LINE),
                      "F7_HY3": str(F7_HY3), "F7_REFERENCE": str(F7_REFERENCE)},
        "gates": checked,
        "development_tally": RN.tally(dev),
        "held_out_tally": RN.tally(held),
        "by_language": {"rv1": by_language(dev), "rv2": by_language(held)},
        "agreement": RN.agreement(dev, held),
        "reference_tally": {p: RN.tally(xs) for p, xs in reference.items()},
        "expectation": clauses,
        "answers": held + dev,
    })}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Why hy3 names what it names (POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 5 and stop; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"family/names.py writes {record_path()}")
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
    dev = read_session("rv1", records["rv1"]["rows"], world)
    held = [x for s in HELD_OUT for x in read_session(s, records[s]["rows"], world)]
    reference = {p: read_session(p, records[p]["rows"], world, REFERENCE) for p in PASSES}
    clauses = expectation(held, dev, reference["rv2"])
    record_path().write_text(json.dumps(
        st._rounded(record_of(gate, checked, dev, held, reference, clauses)),
        indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
