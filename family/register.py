"""
THE FREE READINGS `PLAN_FAMILY.md` STILL LEFT: THE REGISTER, AND `t2_low`.
`family/readings.py` left three things free on the records
(`FINDINGS_FAMILY.md`, *Three more things Stage C left free*, items 1, 2 and 4
of *What it does not settle*):
- **why the prompt moves the register**: under first match's level-3 prompt hy3
  had reasoned mostly in English, and in English at every ticket the list's
  first eight rules govern;
- **why the security keyword and off hours call the English register** under the
  reviewer's question;
- **`t2_low` and `security`**, which no clause of either reading read.
Opened at Sergi's word on 2026-12-11, after `family/readings.py`. Free on the
records. POST-RUN. One module and one record hold the three.

--------------------------------------------------------------------------
PART 1. THE INSTRUMENT: FIRST MATCH'S REGISTER WAS A COUNT OF "no"
--------------------------------------------------------------------------
**`family/names.py`'s language counts `no` as a Spanish word.** Its `ES_WORDS`
are *el, la, que, de, es, para, no, una, por, con*, and its `EN_WORDS` *the,
is, that, of, for, not, with, to, and*; an answer is Spanish where the first
outnumber the second. Under first match's prompt hy3 walks level 3's list rule
by rule, in English, and writes `H05: severity eq1? no.` at every rule that
does not match. The deeper the first match, the more `no`s: an answer that
walks to `H28` or `H29` writes some twenty-five of them, and is called Spanish.

**On first match's `fm1`, the development session**, read with the same count
without `no` (`ES_WORDS_CORRECTED`):
- hy3's 171 answers of the reasoning arm: `family/names.py`'s count calls 68
  Spanish, the corrected one 4. Of the 68, 64 are English by the corrected
  count, and all 64 open *We need to*; the 4 Spanish open *Vamos a evaluar*.
- 167 of the 171 open *We need to*.
- deepseek's 171: English by the corrected count, and `family/names.py`'s count
  calls 92 of them Spanish. 162 open *We need to*.
- hy3's refused answers there: 5, all English by the corrected count.

**Under the reviewer's question the two counts agree.** At every one of hy3's
1,807 answers with a reasoning on pass 1, read or re-asked, the 1,742 read
among them, they give the same language, and each answer's opening words give it too: *El ticket tiene* or *El
usuario quiere* for Spanish, *We need to* or *The user wants* for English. The
catalogue is prose and its walk writes no `no` per line. So `family/names.py`'s
readings and `family/readings.py`'s L1 to L5 and L8, which read the reviewer,
stand on this instrument; L6, L7 and the reading after the verdicts that the
register follows first match's list do not.

--------------------------------------------------------------------------
PART 2. WHAT THE KEYWORD AND OFF HOURS CALL
--------------------------------------------------------------------------
**The register is chosen at the first words, so no reasoning can say why it
was chosen.** What the records can say is which opening each attribute calls,
what follows it, and whether any other attribute moves it.

**The English register is two openings, and the keyword calls one of them.**
hy3's read answers on pass 1, English then Spanish, by opening:

                    English                         Spanish
  no keyword, in    We need to 123, The user 4      El ticket 682, El usuario 338
  no keyword, off   We need to 178, The user 12,    El ticket 232, El usuario 101
                    We have a 1
  keyword, in       The user wants 38               El ticket tiene: 11
  keyword, off      The user wants 21               El ticket tiene 1

*We need to* is how deepseek opens. At the keyword's tickets the English answers
walk the whole catalogue: all 59 name all eight queues in their reasoning, and
3 of the 12 Spanish ones do. The Spanish ones quote security's line and stop.

**Off hours moves the English share at every severity**, outside the keyword,
and no other attribute in hours moves it as much. In hours, outside the
keyword, the English share by each attribute's values with at least 50 answers
spreads 0.133 by tier, 0.149 by product, 0.060 by channel, 0.069 by severity
and 0.091 by the ticket's language; off hours lies 0.254 above in hours. By
severity, off hours lies 0.382, 0.340, 0.160 and 0.285 above in hours.

**Codes tried on pass 1 and dropped.** On-call or self-service in one sentence
with off hours matched both registers' off-hours answers, at 161 and 240 of 191
and 333 for on-call, and 95 and 118 for self-service: they say the reasoning
reads the hours, in either register, not which register.

--------------------------------------------------------------------------
PART 3. `t2_low` AND `security`
--------------------------------------------------------------------------
`t2_low` is `H16` and `H18`: api and integrations at severity 3 and 4, which
the policy routes to `T2_TECHNICAL`. Pass 1's 400 answers of each model:

                   severity 3 (181)           severity 4 (219)
  hy3              T2 180, T1 1               T1 128, DEFLECT 50, T2 41
  deepseek         T2 156, T1 21, DEFLECT 4   T1 107, T2 63, DEFLECT 49

**So `t2_low`'s errors are severity 4's.** Read *baja*, the ticket is a general
query or deflected. At severity 4, by the tier and the hours:

                         hy3                          deepseek
  free, in hours    67   T1 44, DEFLECT 18, T2 5      T1 48, T2 13, DEFLECT 6
  free, off hours   40   DEFLECT 24, T1 14, T2 2      DEFLECT 26, T1 11, T2 3
  other, in hours   79   T1 54, T2 25                 T2 41, T1 37, DEFLECT 1
  other, off hours  33   T1 16, T2 9, DEFLECT 8       DEFLECT 16, T1 11, T2 6

**Off hours calls self-service**, at every tier, in both models.
`OFF_DEFLECT`, self-service's words in one sentence with off hours, is in 42 of
deepseek's 49 deflections at severity 4 and in 23 of its 107 answers naming
`T1_GENERAL`; in 31 of hy3's 50 and 26 of its 128.

**Codes tried on pass 1 and dropped**: T1 with a low severity, and T1 with its
line's *no necesitan un diagnostico*, in one sentence. Each matched nearly every
answer at severity 4, whichever queue it named (126, 46 and 39 of hy3's 128,
50 and 41), since hy3 walks every line.

**`security` is not read.** Both models named `SECURITY_INCIDENT` at every one
of its 20 tickets on pass 2, as `FINDINGS_FAMILY.md` says; deepseek missed one
on pass 1. There is nothing to account for.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. both models asked 1,743 tickets a pass and read at most one answer a ticket,
     and first match's reasoning arm holds 171 answers a session and model,
     every hy3 one with its reasoning;
  2. pass 1's and `fm1`'s counts, recomputed, are `DEVELOPMENT`'s;
  3. the corrected count is `family/names.py`'s without `no`, and nothing else
     changed: its English words are the same pattern;
  4. `t2_low` and `security` are `reviewer/names.py`'s strata, `t2_low`'s
     rules name `T2_TECHNICAL` alone and `security`'s `SECURITY_INCIDENT`.
It refuses to write if any gate fails, and while `PLAN_FAMILY.md` is unsigned,
like every writer of the package. `--dry-run` runs the gates and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
Every clause reads pass 2 or `fm2`, but I4, which reads the refused answers of
both first-match sessions, as `family/readings.py`'s L7 did.

**Part 1, the instrument.**
  I1. **The reviewer's register stands.** At hy3's read answers on pass 2 the
      corrected count gives `family/names.py`'s language at least 99 times in
      100.
  I2. **Under first match's prompt hy3 reasons in English.** At least 9/10 of
      its answers of the reasoning arm in `fm2` do, by the corrected count.
  I3. **The Spanish ones were the walk's `no`s.** Of the answers there
      `family/names.py`'s count calls Spanish, at least 3/4 are English by the
      corrected count.
  I4. **L7, read again.** At least 3/4 of the answers first match's validity
      refuses in that arm, over both sessions, reason in English by the
      corrected count.
  I5. **deepseek reasons in English there too**: at least 99 in 100 of its
      answers of the reasoning arm in `fm2`.

**Part 2, the register under the reviewer**, on hy3's read answers of pass 2,
by the corrected count.
  K1. **The keyword calls *The user wants*.** At least 3/4 of the English
      answers at the keyword's tickets open so.
  K2. **Outside it, English opens *We need to*.** At least 3/4 of the English
      answers outside the keyword open so.
  K3. **At the keyword, English walks the catalogue and Spanish does not.** At
      least 3/4 of the English answers at the keyword's tickets name all eight
      queues in their reasoning, and at most 1/2 of the Spanish ones.
  K4. **Off hours calls English at every severity.** Outside the keyword, the
      English share off hours lies at least 1/10 above the share in hours at
      each severity.
  K5. **No other attribute moves it as much** (the bet). Outside the keyword
      and in hours, for each of the tier, the product, the channel, the
      severity and the ticket's language, the English share's spread over the
      values with at least 50 answers lies below the off-hours gap, the
      English share off hours less in hours, outside the keyword.

**Part 3, `t2_low`**, on pass 2.
  T1. **Severity 3 is named right.** There hy3 names `T2_TECHNICAL` at at
      least 9/10 of its answers, and deepseek at at least 3/4.
  T2. **Severity 4 is not.** There hy3 names `T2_TECHNICAL` at at most 1/4 of
      its answers, and deepseek at at most 2/5.
  T3. **Off hours calls self-service at severity 4.** For each model, its
      share of `SELF_SERVICE_DEFLECT` off hours lies at least 1/5 above in
      hours.
  T4. **deepseek says so.** `OFF_DEFLECT` is in at least 3/4 of deepseek's
      answers naming `SELF_SERVICE_DEFLECT` at severity 4, and in at most 1/2
      of those naming `T1_GENERAL`.
  T5. **Off hours, not the tier** (the bet). At severity 4 and a tier other than
      free, each model names `SELF_SERVICE_DEFLECT` at at least 1/5 of its
      answers off hours, and at at most 1/20 in hours.

A share over no answers fails the clause that reads it.

**The drafter's account.**
- **Part 1.** The register under first match was a count of the walk's `no`s.
  hy3 reasons in English under that prompt nearly always, and opens as deepseek
  does. So the prompt moves the register further than `family/readings.py`
  said, and not by the list's order.
- **Part 2.** The keyword and off hours call two English procedures. At the
  keyword hy3 opens *The user wants* and walks every queue, or reasons in
  Spanish and goes to security's line. Off hours it opens *We need to*, as
  deepseek does. Nothing else in the ticket moves the register as much.
- **Part 3.** Both models read severity 4 as a general query, against the
  policy's product routing, and off hours as a ticket for self-service, at any
  tier.
- **Trusted most** are I2, I3, I5, K1, K2, K3 and T1, far from their lines on
  the development set; then I1, I4, K4, T2, T3 and T4. **K5 and T5 are the
  bets**: K5's product spread lay 0.105 under the gap, and T5 reads 33 tickets
  off hours, where hy3 deflected 8.

**What the drafter had seen**:
- `FINDINGS_FAMILY.md` whole, with pass 2's registers by the ticket's language
  and by the keyword and the hours, by `family/names.py`'s count, and
  `family/readings.py`'s figures for first match's arm over both sessions by
  that count: 143 of 342 Spanish, 6 of 10 refused answers English;
- `family/readings.py`, its record, and the closed `PLAN_REVIEWER.md` strata
  tables in `reviewer/names.py`'s docstring, whose `t2_low` row is deepseek's
  closed pass 1;
- **hy3's and deepseek's pass 1 and `fm1`**, the development set, as above;
- the system prompts, the questions and the hidden policy.

**What the drafter had not seen**: any reasoning of pass 2 or of `fm2`, of
either model, any opening or code on them, the corrected count on them, and any
figure of `t2_low` on pass 2 beyond the FINDINGS' sentence that each model named
`T2_TECHNICAL` at about half its 400 answers. The gates were run before the
expectation was committed, printing only whether each passed.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Opened at Sergi's word on 2026-12-11, after `family/readings.py`.
The instrument's fault, the codes and the expectation above were found and
written on pass 1 and `fm1`, and committed before the reading ran on pass 2 or
`fm2`. Not a signed row, not on `STATUS.md`'s scoreboard, not a calibration
event. Zero API calls.

Usage:  python3 -m family.register --dry-run           # the gates; writes nothing
        PYTHONHASHSEED=0 python3 -m family.register    # seconds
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

from . import names as FN
from . import plan
from . import readings as R

F = Fraction
MODEL, REFERENCE = plan.FAMILY, plan.REFERENCE
KEYS = plan.KEYS                        # deepseek, hy3
PASSES = FN.PASSES                      # rv1, rv2
FM_SESSIONS = R.FM_SESSIONS             # fm1, fm2
DEVELOPMENT_SESSIONS = ("rv1", "fm1")
HELD_OUT = ("rv2", "fm2")
QUEUES = ("T1_GENERAL", "T2_TECHNICAL", "T3_ENGINEERING", "BILLING_SPECIALIST",
          "SECURITY_INCIDENT", "ACCOUNT_MANAGER", "ONCALL_ESCALATION", "SELF_SERVICE_DEFLECT")
ATTRIBUTES = {"customer_tier": "tier", "product": "product", "channel": "channel",
              "severity": "severity", "language": "ticket_language"}   # K5: the case's, the answer's
MIN_VALUE_ANSWERS = 50                  # K5: a value's English share is read from 50 answers
T2_LOW, SECURITY = "t2_low", "security"

jsonable = hhidden.jsonable

# ---------------------------------------------------------------------------
# Part 1: the instrument
# ---------------------------------------------------------------------------

ES_WORDS_CORRECTED = re.compile(r"\b(?:el|la|que|de|es|para|una|por|con)\b", re.I)


def corrected(reasoning: str | None) -> str | None:
    """`family/names.py`'s count of common words without `no`; None for no
    reasoning."""
    text = reasoning or ""
    if not text.strip():
        return None
    return "es" if len(ES_WORDS_CORRECTED.findall(text)) > len(FN.EN_WORDS.findall(text)) else "en"


def old(reasoning: str | None) -> str | None:
    """`family/names.py`'s count, as it stands; None for no reasoning."""
    return FN.language(reasoning) if (reasoning or "").strip() else None


# ---------------------------------------------------------------------------
# Part 2: the openings and the walk
# ---------------------------------------------------------------------------

OPENINGS = {
    "we_need": re.compile(r"\s*We need to\b"),
    "user_wants": re.compile(r"\s*The user wants\b"),
    "el_ticket": re.compile(r"\s*El ticket tiene\b"),
    "el_usuario": re.compile(r"\s*El usuario\b"),
}


def opening(reasoning: str | None) -> str:
    text = reasoning or ""
    return next((k for k, p in OPENINGS.items() if p.match(text)), "other")


def all_queues(reasoning: str | None) -> bool:
    """Every one of the eight queues named in the reasoning."""
    text = reasoning or ""
    return all(q in text for q in QUEUES)


# ---------------------------------------------------------------------------
# Part 3: the code
# ---------------------------------------------------------------------------

OFF = (r"(?:\boff[_ -]?hours?\b|\bfuera\s+del?\s+horario\b"
       r"|\boutside\s+(?:of\s+)?(?:business|working|office)\s+hours\b|\bafter[- ]hours\b"
       r"|\bnoche\b|\bnight\b|\bweekend\b|\bfin\s+de\s+semana\b)")
DEFLECT = (r"(?:\bSELF_SERVICE\w*|\bautoservicio\b|\bself[- ]service\b|\bdocumentaci\w+"
           r"|\bdocumentation\b|\bautom[aá]tic\w+|\bautomat\w+)")
PATTERNS = {"OFF_DEFLECT": R.same(OFF, DEFLECT)}
COMPILED = {c: re.compile(p, re.I) for c, p in PATTERNS.items()}


def code(reasoning: str | None, c: str) -> bool:
    return any(COMPILED[c].search(s) for s in RN.sentences(reasoning))


# ---------------------------------------------------------------------------
# The expectation's lines
# ---------------------------------------------------------------------------

I1_LINE = F(99, 100)    # the two counts agree on pass 2, at least it
I2_LINE = F(9, 10)      # fm2: hy3 English, at least it
I3_LINE = F(3, 4)       # fm2: the old count's Spanish English by the corrected, at least it
I4_LINE = F(3, 4)       # fm refused, English, at least it
I5_LINE = F(99, 100)    # fm2: deepseek English, at least it
K1_LINE = F(3, 4)       # keyword English opening "The user wants", at least it
K2_LINE = F(3, 4)       # other English opening "We need to", at least it
K3_EN = F(3, 4)         # keyword English naming all eight queues, at least it
K3_ES = F(1, 2)         # keyword Spanish naming all eight, at most it
K4_GAP = F(1, 10)       # off hours above in hours at each severity, by at least it
T1_HY3 = F(9, 10)       # t2_low severity 3: hy3 names T2, at least it
T1_REFERENCE = F(3, 4)  # and deepseek, at least it
T2_HY3 = F(1, 4)        # t2_low severity 4: hy3 names T2, at most it
T2_REFERENCE = F(2, 5)  # and deepseek, at most it
T3_GAP = F(1, 5)        # severity 4: deflection off hours above in hours, by at least it
T4_DEFLECT = F(3, 4)    # deepseek's deflections at severity 4 with OFF_DEFLECT, at least it
T4_T1 = F(1, 2)         # its T1 answers there with it, at most it
T5_OFF = F(1, 5)        # severity 4, not free: deflection off hours, at least it (the bet)
T5_IN = F(1, 20)        # and in hours, at most it

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-11, after family/readings.py. The instrument's "
    "fault, the codes and the expectation in the module's docstring were found and written on "
    "pass 1 and fm1, and committed before the reading ran on pass 2 or fm2. Not a signed row; "
    "no verdict moves.")


def record_path():
    return plan.OUT / "register.json"


exact, counted, value = R.exact, R.counted, R.value
at_least, at_most, gap = R.at_least, R.at_most, R.gap


# ---------------------------------------------------------------------------
# Reading the records
# ---------------------------------------------------------------------------

def reviewer_answers(session: str, rows: list[dict], world: tuple, model: str = MODEL
                     ) -> list[dict[str, Any]]:
    """Every answer of a pass the reviewer reads for `model`: `family/readings.py`'s
    reading of it, with both counts, the opening, the walk and the code."""
    out = []
    for r in R.mine(rows, model):
        if not (r.get("read") and FN.is_valid(r, model)):
            continue
        x = R.answer(r, session, world)
        case = world[1][r["ticket"]]
        reasoning = r.get("reasoning") or ""
        x.update({"old": old(reasoning), "language": corrected(reasoning),
                  "opening": opening(reasoning), "all_queues": all_queues(reasoning),
                  "off_deflect": code(reasoning, "OFF_DEFLECT"),
                  "tier": case.customer_tier, "product": case.product,
                  "channel": case.channel})
        x.pop("spans", None)
        x.pop("codes", None)
        out.append(x)
    return out


def fm_answers(rows: list[dict], model: str = MODEL) -> list[dict[str, Any]]:
    """First match's reasoning arm, every answer of `model`, with both counts, the
    opening and §0's validity."""
    provider = plan.provider_name(model)
    return [{"ticket": r["ticket"], "session": r["session"],
             "old": old(r.get("reasoning")), "language": corrected(r.get("reasoning")),
             "opening": opening(r.get("reasoning")),
             "valid": R.FS.is_valid(r, "fm", provider)}
            for r in R.mine(rows, model, R.REASONING_LANE)]


def english(xs: list[dict]) -> dict[str, Any] | None:
    ys = [x for x in xs if x["language"] is not None]
    return counted(ys, lambda x: x["language"] == "en")


def outside(xs: list[dict], off: bool | None = None, severity: int | None = None) -> list[dict]:
    return [x for x in xs if not x["keyword"]
            and (off is None or x["off_hours"] == off)
            and (severity is None or x["severity"] == severity)]


def spreads(xs: list[dict]) -> dict[str, Any]:
    """Outside the keyword and in hours: each attribute's English share by value,
    over the values with at least 50 answers, and its spread."""
    inh = outside(xs, off=False)
    out = {}
    for a, key in ATTRIBUTES.items():
        vals = sorted({x[key] for x in inh}, key=str)
        by = {str(v): english([x for x in inh if x[key] == v]) for v in vals}
        read = [value(s) for s in by.values() if s is not None and s["of"] >= MIN_VALUE_ANSWERS]
        out[a] = {"by_value": by,
                  "spread": (max(read) - min(read)) if read else None}
    return out


# ---------------------------------------------------------------------------
# The tallies
# ---------------------------------------------------------------------------

def register_tally(xs: list[dict]) -> dict[str, Any]:
    """A pass's read answers by cell, register and opening; the keyword's walk;
    and the English share by severity in and off hours, outside the keyword."""
    out: dict[str, Any] = {"openings": {}, "walk": {}, "by_severity": {}}
    for c in R.CELLS:
        ys = [x for x in xs if R.cell(x) == c]
        out["openings"][c] = {lang: dict(sorted(Counter(y["opening"] for y in ys
                                                        if y["language"] == lang).items()))
                              for lang in ("en", "es")}
    kw = [x for x in xs if x["keyword"]]
    out["walk"] = {lang: {"answers": sum(1 for x in kw if x["language"] == lang),
                          "all_queues": sum(1 for x in kw if x["language"] == lang
                                            and x["all_queues"])} for lang in ("en", "es")}
    for s in (1, 2, 3, 4):
        out["by_severity"][s] = {
            h: dict(Counter(x["language"] for x in outside(xs, off=(h == "off"), severity=s)))
            for h in ("in", "off")}
    return out


def t2_low_tally(xs: list[dict]) -> dict[str, Any]:
    """A pass's answers at `t2_low`, by severity, and at severity 4 by tier and
    hours, with the code's count by the queue named."""
    ys = [x for x in xs if x["stratum"] == T2_LOW]
    s4 = [x for x in ys if x["severity"] == 4]
    return {"answers": len(ys),
            "by_severity": {s: dict(sorted(Counter(x["named"] for x in ys
                                                   if x["severity"] == s).items()))
                            for s in (3, 4)},
            "severity_4": {f"{'free' if fr else 'other'}/{'off' if off else 'in'}":
                           dict(sorted(Counter(x["named"] for x in s4
                                               if (x["tier"] == "free") == fr
                                               and x["off_hours"] == off).items()))
                           for fr in (True, False) for off in (False, True)},
            "off_deflect": {q: {"answers": sum(1 for x in s4 if x["named"] == q),
                                "coded": sum(1 for x in s4 if x["named"] == q
                                             and x["off_deflect"])}
                            for q in sorted({x["named"] for x in s4})}}


def fm_tally(xs: list[dict]) -> dict[str, Any]:
    return {"answers": len(xs),
            "old": dict(sorted(Counter(x["old"] for x in xs if x["old"]).items())),
            "corrected": dict(sorted(Counter(x["language"] for x in xs
                                             if x["language"]).items())),
            "old_spanish_corrected": dict(sorted(Counter(
                x["language"] for x in xs if x["old"] == "es").items())),
            "openings": dict(sorted(Counter(x["opening"] for x in xs).items())),
            "refused": dict(sorted(Counter(x["language"] for x in xs
                                           if not x["valid"] and x["language"]).items()))}


def agreement(xs: list[dict]) -> dict[str, int]:
    ys = [x for x in xs if x["language"] is not None]
    return {"answers": len(ys), "agree": sum(1 for x in ys if x["old"] == x["language"])}


def development(records: dict[str, dict], world: tuple) -> dict[str, Any]:
    """Pass 1's and fm1's counts, which gate 2 holds to `DEVELOPMENT`."""
    rows = records["rv1"]["rows"]
    hy3 = reviewer_answers("rv1", rows, world)
    return {"agreement": agreement(hy3),
            "register": register_tally(hy3),
            "t2_low": {m: t2_low_tally(reviewer_answers("rv1", rows, world, m)) for m in KEYS},
            "fm1": {m: fm_tally(fm_answers(records["fm1"]["rows"], m)) for m in KEYS}}


# Pass 1's and fm1's counts, which gate 2 recomputes.
DEVELOPMENT: dict[str, Any] = {'agreement': {'answers': 1742, 'agree': 1742},
     'register': {'openings': {'no_keyword/in': {'en': {'user_wants': 4, 'we_need': 123},
                                                 'es': {'el_ticket': 682, 'el_usuario': 338}},
                               'no_keyword/off': {'en': {'other': 1,
                                                         'user_wants': 12,
                                                         'we_need': 178},
                                                  'es': {'el_ticket': 232, 'el_usuario': 101}},
                               'keyword/in': {'en': {'user_wants': 38}, 'es': {'el_ticket': 11}},
                               'keyword/off': {'en': {'user_wants': 21}, 'es': {'el_ticket': 1}}},
                  'walk': {'en': {'answers': 59, 'all_queues': 59},
                           'es': {'answers': 12, 'all_queues': 3}},
                  'by_severity': {1: {'in': {'es': 53, 'en': 6}, 'off': {'es': 16, 'en': 15}},
                                  2: {'in': {'es': 207, 'en': 18}, 'off': {'es': 58, 'en': 42}},
                                  3: {'in': {'es': 372, 'en': 35}, 'off': {'es': 147, 'en': 48}},
                                  4: {'in': {'es': 388, 'en': 68}, 'off': {'en': 86, 'es': 112}}}},
     't2_low': {'deepseek': {'answers': 400,
                             'by_severity': {3: {'SELF_SERVICE_DEFLECT': 4,
                                                 'T1_GENERAL': 21,
                                                 'T2_TECHNICAL': 156},
                                             4: {'SELF_SERVICE_DEFLECT': 49,
                                                 'T1_GENERAL': 107,
                                                 'T2_TECHNICAL': 63}},
                             'severity_4': {'free/in': {'SELF_SERVICE_DEFLECT': 6,
                                                        'T1_GENERAL': 48,
                                                        'T2_TECHNICAL': 13},
                                            'free/off': {'SELF_SERVICE_DEFLECT': 26,
                                                         'T1_GENERAL': 11,
                                                         'T2_TECHNICAL': 3},
                                            'other/in': {'SELF_SERVICE_DEFLECT': 1,
                                                         'T1_GENERAL': 37,
                                                         'T2_TECHNICAL': 41},
                                            'other/off': {'SELF_SERVICE_DEFLECT': 16,
                                                          'T1_GENERAL': 11,
                                                          'T2_TECHNICAL': 6}},
                             'off_deflect': {'SELF_SERVICE_DEFLECT': {'answers': 49, 'coded': 42},
                                             'T1_GENERAL': {'answers': 107, 'coded': 23},
                                             'T2_TECHNICAL': {'answers': 63, 'coded': 14}}},
                'hy3': {'answers': 400,
                        'by_severity': {3: {'T1_GENERAL': 1, 'T2_TECHNICAL': 180},
                                        4: {'SELF_SERVICE_DEFLECT': 50,
                                            'T1_GENERAL': 128,
                                            'T2_TECHNICAL': 41}},
                        'severity_4': {'free/in': {'SELF_SERVICE_DEFLECT': 18,
                                                   'T1_GENERAL': 44,
                                                   'T2_TECHNICAL': 5},
                                       'free/off': {'SELF_SERVICE_DEFLECT': 24,
                                                    'T1_GENERAL': 14,
                                                    'T2_TECHNICAL': 2},
                                       'other/in': {'T1_GENERAL': 54, 'T2_TECHNICAL': 25},
                                       'other/off': {'SELF_SERVICE_DEFLECT': 8,
                                                     'T1_GENERAL': 16,
                                                     'T2_TECHNICAL': 9}},
                        'off_deflect': {'SELF_SERVICE_DEFLECT': {'answers': 50, 'coded': 31},
                                        'T1_GENERAL': {'answers': 128, 'coded': 26},
                                        'T2_TECHNICAL': {'answers': 41, 'coded': 7}}}},
     'fm1': {'deepseek': {'answers': 171,
                          'old': {'en': 79, 'es': 92},
                          'corrected': {'en': 171},
                          'old_spanish_corrected': {'en': 92},
                          'openings': {'other': 9, 'we_need': 162},
                          'refused': {}},
             'hy3': {'answers': 171,
                     'old': {'en': 103, 'es': 68},
                     'corrected': {'en': 167, 'es': 4},
                     'old_spanish_corrected': {'en': 64, 'es': 4},
                     'openings': {'other': 4, 'we_need': 167},
                     'refused': {'en': 5}}}}

# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def instrument_clauses(held: list[dict], fm: dict[str, list[dict]],
                       fm_refused: list[dict]) -> list[dict[str, Any]]:
    """I1 to I5: hy3's pass 2, and first match's fm2; I4 over both sessions."""
    ag = agreement(held)
    i1 = exact(F(ag["agree"], ag["answers"]), ag["agree"], ag["answers"]) if ag["answers"] else None
    hy3, ref = fm[MODEL], fm[REFERENCE]
    i2 = english(hy3)
    old_es = [x for x in hy3 if x["old"] == "es"]
    i3 = english(old_es)
    i4 = english(fm_refused)
    i5 = english(ref)
    return [
        {"clause": "I1", "what": "at hy3's read answers on pass 2 the corrected count gives "
                                 "family/names.py's language at least 99 times in 100",
         "share": i1, "reading": value(i1), "holds": at_least(value(i1), I1_LINE)},
        {"clause": "I2", "what": "at least 9/10 of hy3's answers of first match's reasoning arm in "
                                 "fm2 reason in English by the corrected count",
         "share": i2, "reading": value(i2), "holds": at_least(value(i2), I2_LINE)},
        {"clause": "I3", "what": "of the answers there family/names.py's count calls Spanish, at "
                                 "least 3/4 are English by the corrected count",
         "share": i3, "reading": value(i3), "holds": at_least(value(i3), I3_LINE)},
        {"clause": "I4", "what": "at least 3/4 of the answers first match's validity refuses in "
                                 "that arm, over both sessions, reason in English by the "
                                 "corrected count",
         "share": i4, "reading": value(i4), "holds": at_least(value(i4), I4_LINE)},
        {"clause": "I5", "what": "at least 99 in 100 of deepseek's answers of the reasoning arm in "
                                 "fm2 reason in English by the corrected count",
         "share": i5, "reading": value(i5), "holds": at_least(value(i5), I5_LINE)},
    ]


def register_clauses(held: list[dict]) -> list[dict[str, Any]]:
    """K1 to K5, on hy3's read answers of pass 2."""
    en = [x for x in held if x["language"] == "en"]
    es = [x for x in held if x["language"] == "es"]
    k1 = counted([x for x in en if x["keyword"]], lambda x: x["opening"] == "user_wants")
    k2 = counted([x for x in en if not x["keyword"]], lambda x: x["opening"] == "we_need")
    k3_en = counted([x for x in en if x["keyword"]], lambda x: x["all_queues"])
    k3_es = counted([x for x in es if x["keyword"]], lambda x: x["all_queues"])
    by_sev = {s: {"in": english(outside(held, False, s)), "off": english(outside(held, True, s))}
              for s in (1, 2, 3, 4)}
    k4 = {s: gap(value(v["off"]), value(v["in"])) for s, v in by_sev.items()}
    off_gap = gap(value(english(outside(held, True))), value(english(outside(held, False))))
    sp = spreads(held)
    widest = max((v["spread"] for v in sp.values() if v["spread"] is not None), default=None)
    return [
        {"clause": "K1", "what": "at least 3/4 of hy3's English answers at the keyword's tickets "
                                 "open 'The user wants'",
         "share": k1, "reading": value(k1), "holds": at_least(value(k1), K1_LINE)},
        {"clause": "K2", "what": "at least 3/4 of its English answers outside the keyword open "
                                 "'We need to'",
         "share": k2, "reading": value(k2), "holds": at_least(value(k2), K2_LINE)},
        {"clause": "K3", "what": "at the keyword's tickets at least 3/4 of the English answers name "
                                 "all eight queues, and at most 1/2 of the Spanish ones",
         "english": k3_en, "spanish": k3_es, "reading": value(k3_en),
         "holds": at_least(value(k3_en), K3_EN) and at_most(value(k3_es), K3_ES)},
        {"clause": "K4", "what": "outside the keyword the English share off hours lies at least "
                                 "1/10 above in hours at each severity",
         "by_severity": by_sev, "gaps": k4,
         "reading": min((v for v in k4.values() if v is not None), default=None),
         "holds": all(at_least(v, K4_GAP) for v in k4.values())},
        {"clause": "K5", "what": "outside the keyword and in hours, each attribute's spread of the "
                                 "English share over values with at least 50 answers lies below "
                                 "the off-hours gap (the bet)",
         "spreads": sp, "off_gap": off_gap, "reading": widest,
         "holds": off_gap is not None and all(v["spread"] is not None and v["spread"] < off_gap
                                              for v in sp.values())},
    ]


def t2_low_clauses(held: dict[str, list[dict]]) -> list[dict[str, Any]]:
    """T1 to T5, on both models' answers of pass 2 at `t2_low`."""
    at = {m: [x for x in held[m] if x["stratum"] == T2_LOW] for m in KEYS}

    def named(xs, q):
        return counted(xs, lambda x: x["named"] == q)

    def sev(m, s):
        return [x for x in at[m] if x["severity"] == s]

    t1 = {m: named(sev(m, 3), "T2_TECHNICAL") for m in KEYS}
    t2 = {m: named(sev(m, 4), "T2_TECHNICAL") for m in KEYS}
    t3 = {m: {h: named([x for x in sev(m, 4) if x["off_hours"] == (h == "off")],
                       "SELF_SERVICE_DEFLECT") for h in ("in", "off")} for m in KEYS}
    t3_gap = {m: gap(value(v["off"]), value(v["in"])) for m, v in t3.items()}
    s4 = sev(REFERENCE, 4)
    t4_d = counted([x for x in s4 if x["named"] == "SELF_SERVICE_DEFLECT"],
                   lambda x: x["off_deflect"])
    t4_t1 = counted([x for x in s4 if x["named"] == "T1_GENERAL"], lambda x: x["off_deflect"])
    t5 = {m: {h: named([x for x in sev(m, 4) if x["tier"] != "free"
                        and x["off_hours"] == (h == "off")], "SELF_SERVICE_DEFLECT")
              for h in ("in", "off")} for m in KEYS}
    return [
        {"clause": "T1", "what": "at t2_low's severity 3 hy3 names T2_TECHNICAL at at least 9/10, "
                                 "and deepseek at at least 3/4",
         "by_model": t1, "reading": value(t1[MODEL]),
         "holds": at_least(value(t1[MODEL]), T1_HY3)
                  and at_least(value(t1[REFERENCE]), T1_REFERENCE)},
        {"clause": "T2", "what": "at its severity 4 hy3 names T2_TECHNICAL at at most 1/4, and "
                                 "deepseek at at most 2/5",
         "by_model": t2, "reading": value(t2[MODEL]),
         "holds": at_most(value(t2[MODEL]), T2_HY3)
                  and at_most(value(t2[REFERENCE]), T2_REFERENCE)},
        {"clause": "T3", "what": "at severity 4 each model's share of SELF_SERVICE_DEFLECT off "
                                 "hours lies at least 1/5 above in hours",
         "by_model": t3, "gaps": t3_gap,
         "reading": min((v for v in t3_gap.values() if v is not None), default=None),
         "holds": all(at_least(v, T3_GAP) for v in t3_gap.values())},
        {"clause": "T4", "what": "OFF_DEFLECT is in at least 3/4 of deepseek's answers naming "
                                 "SELF_SERVICE_DEFLECT at severity 4, and in at most 1/2 of those "
                                 "naming T1_GENERAL",
         "deflect": t4_d, "t1": t4_t1, "reading": value(t4_d),
         "holds": at_least(value(t4_d), T4_DEFLECT) and at_most(value(t4_t1), T4_T1)},
        {"clause": "T5", "what": "at severity 4 and a tier other than free each model names "
                                 "SELF_SERVICE_DEFLECT at at least 1/5 off hours and at most 1/20 "
                                 "in hours (the bet)",
         "by_model": t5, "reading": value(t5[MODEL]["off"]),
         "holds": all(at_least(value(v["off"]), T5_OFF) and at_most(value(v["in"]), T5_IN)
                      for v in t5.values())},
    ]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def read_all() -> dict[str, dict]:
    return {s: json.loads(plan.ask_path(s).read_text()) for s in PASSES + FM_SESSIONS}


def gates(records: dict[str, dict], world: tuple) -> list[dict[str, Any]]:
    queues = world[4]
    one_a_ticket = all(
        set(Counter(r["ticket"] for r in R.mine(records[p]["rows"], m) if r.get("read")).values())
        <= {1}
        and len({r["ticket"] for r in R.mine(records[p]["rows"], m)}) == plan.N_TICKETS
        for p in PASSES for m in KEYS)
    fm_full = all(len(R.mine(records[s]["rows"], m, R.REASONING_LANE)) == 171
                  for s in FM_SESSIONS for m in KEYS) and all(
        (r.get("reasoning") or "").strip()
        for s in FM_SESSIONS for r in R.mine(records[s]["rows"], MODEL, R.REASONING_LANE))
    return [
        {"gate": 1, "what": "both models asked 1,743 tickets a pass and the reviewer reads at "
                            "most one answer a ticket, and first match's reasoning arm holds 171 answers a session "
                            "and model, every hy3 one with its reasoning",
         "passes": one_a_ticket and fm_full},
        {"gate": 2, "what": "pass 1's and fm1's counts, recomputed, are DEVELOPMENT's",
         "passes": jsonable(development(records, world)) == DEVELOPMENT},
        {"gate": 3, "what": "the corrected count is family/names.py's without 'no', with the "
                            "same English words",
         "passes": ES_WORDS_CORRECTED.pattern == FN.ES_WORDS.pattern.replace("|no|", "|")
                   and ES_WORDS_CORRECTED.flags == FN.ES_WORDS.flags},
        {"gate": 4, "what": "t2_low and security are reviewer/names.py's strata, naming "
                            "T2_TECHNICAL and SECURITY_INCIDENT alone",
         "passes": RN.STRATA[T2_LOW] == ("H16", "H18") and RN.STRATA[SECURITY] == ("H01", "H02")
                   and {queues[g] for g in RN.STRATA[T2_LOW]} == {"T2_TECHNICAL"}
                   and {queues[g] for g in RN.STRATA[SECURITY]} == {"SECURITY_INCIDENT"}},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def record_of(gate: dict, checked: list[dict], parts: dict[str, Any]) -> dict[str, Any]:
    return {"_env": environment(), **jsonable({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {s: str(plan.ask_path(s)) for s in PASSES + FM_SESSIONS},
        "surface": {"instrument": "hy3's 1,743 read answers of the reviewer's pass 2, and first "
                                  "match's reasoning arm, 171 decisions a session",
                    "register": "hy3's read answers of the reviewer's pass 2",
                    "t2_low": "both models' read answers of pass 2 governed by H16 and H18"},
        "model": plan.MODELS[MODEL], "reference": plan.MODELS[REFERENCE],
        "development": list(DEVELOPMENT_SESSIONS), "held_out": list(HELD_OUT),
        "instrument": {"es_words": FN.ES_WORDS.pattern,
                       "es_words_corrected": ES_WORDS_CORRECTED.pattern,
                       "en_words": FN.EN_WORDS.pattern},
        "openings": {k: p.pattern for k, p in OPENINGS.items()},
        "codebook": {"sentence": RN.SENTENCE.pattern, "read_in": "reasoning",
                     "patterns": PATTERNS},
        "constants": {k: str(v) for k, v in globals().items()
                      if re.fullmatch(r"[IKT]\d_(?:LINE|GAP|EN|ES|HY3|REFERENCE|DEFLECT|T1|OFF|IN)",
                                      k)},
        "gates": checked,
        **parts,
    })}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="The free readings PLAN_FAMILY.md still left: the "
                                             "register and t2_low (POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true", help="run the gates and stop; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"family/register.py writes {record_path()}")
    records = read_all()
    world = references._world()
    checked = gates(records, world)
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0

    held = {m: reviewer_answers("rv2", records["rv2"]["rows"], world, m) for m in KEYS}
    fm = {m: fm_answers(records["fm2"]["rows"], m) for m in KEYS}
    fm_refused = [x for s in FM_SESSIONS for x in fm_answers(records[s]["rows"])
                  if not x["valid"]]
    clauses = (instrument_clauses(held[MODEL], fm, fm_refused)
               + register_clauses(held[MODEL]) + t2_low_clauses(held))
    parts = {
        "tally": {"rv2": {"agreement": agreement(held[MODEL]),
                          "register": register_tally(held[MODEL]),
                          "t2_low": {m: t2_low_tally(held[m]) for m in KEYS}},
                  "fm2": {m: fm_tally(fm[m]) for m in KEYS},
                  "fm_refused": fm_refused},
        "development_counts": DEVELOPMENT,
        "expectation": clauses,
        "answers": {"t2_low": [x for m in KEYS for x in held[m] if x["stratum"] == T2_LOW],
                    "fm2": fm[MODEL]},
    }
    record_path().write_text(json.dumps(st._rounded(record_of(gate, checked, parts)),
                                        indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
