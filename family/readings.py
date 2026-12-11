"""
THREE FREE READINGS `PLAN_FAMILY.md` LEFT.
`PLAN_FAMILY.md` asked `tencent/hy3`, pinned to Tencent's fp8 endpoint, three
closed asks in their closed plans' bytes, beside deepseek asked again in the
same sessions. Its FINDINGS and `IDEAS.md` left three things free on the
records:
- **the closed rows, read for hy3**, where they read the compiles or the
  reviewer's answers beside comparators the tree holds;
- **why hy3 reasons in Spanish where deepseek reasons in English**, under the
  same prompt;
- **where hy3 named wrongly elsewhere**, in `rest`, which no clause reads, as
  `PLAN_REVIEWER.md`'s reading left it for deepseek.
Opened at Sergi's word on 2026-12-11, after Stage C and `family/names.py`. Free
on the records. POST-RUN. One module and one record hold the three, as
`manual/readings.py` holds three readings.

--------------------------------------------------------------------------
PART 1. THE CLOSED ROWS, READ FOR HY3
--------------------------------------------------------------------------
**Which rows are free.** Of the three plans whose asks `PLAN_FAMILY.md` asked
again:
- **`PLAN_MANUAL.md`'s `G-b`** reads the compile at levels 1 and 0, which this
  plan asked of both models, five asks a level. `G-a` is `FA-d`. `G-c` to `G-f`
  read loops: calls.
- **`PLAN_REVIEWER.md`'s `RV-b`, `RV-c` and `RV-e`** read the reviewer's answers
  through `PLAN_NESTED.md`'s lever, beside comparators the tree holds. `RV-a` is
  `FA-e`. `RV-d` reads `PLAN_CORRECTIONS.md`'s at-once asks as reviewers, and
  those were never asked of hy3: calls.
- **`PLAN_FIRST_MATCH.md`'s rows** read what this plan did not ask hy3, or a
  record of hy3 the tree does not hold. `FM-a` reads the plain arm's closed
  record; `FM-b`, `FM-c` and `FM-f` read the naming arm. `FM-e` is `FA-b`, and
  `FM-d` reads the same answers of the reasoning arm: §0's rule leaves it no
  value too, since 18 of the 320 decisions lack valid ones.

**Each row is read with its closed plan's rule**, imported and not changed:
- **`G-b`**, by `manual/score.py`'s `difference`: the median of C₁'s mean recall
  of `ACCOUNT_MANAGER` and `T3_ENGINEERING` over the space, less C₀'s, at least
  1/10, thin when one ask of either level in its median's place would turn it.
  The asks are read as `family/score.py` reads them. If more than one in ten of
  a level's valid answers carry reasoning, §0's rule for an off arm leaves the
  row no value.
- **`RV-b`, `RV-c` and `RV-e`**, by `reviewer/score.py`'s `run_row` and
  `verdict_of`: each run read on pass 1's configuration, with pass 2 and the
  leave-one-out for the thin label, held only where every run holds.
- **`RV-c`'s shuffled reviewers are built at each model's own count.** Each is
  the hidden policy wrong at as many askable tickets as the model, in that run
  and pass, at random. They are drawn by `reviewer/reviewers.py`'s
  `shuffled_reviewers`, seeded as `PLAN_REVIEWER.md`'s were, by run, pass and
  index. Only the count is the model's.

**deepseek's passes of this plan are read the same way**, as the reference of
the same days. The FINDINGS sets them beside `PLAN_REVIEWER.md`'s and
`PLAN_MANUAL.md`'s closed verdicts on deepseek's earlier records.

--------------------------------------------------------------------------
PART 2. THE LANGUAGE
--------------------------------------------------------------------------
**hy3 reasons in one of two registers, and picks it at its first words.** On
pass 1, by `family/names.py`'s count of common words, 1,365 of its 1,742 read
answers reasoned in Spanish and 377 in English. None mixed the two: an answer's
first 300 characters gave its whole answer's language every time. Nearly every
Spanish one opens *El ticket tiene* or *El usuario quiere*, and nearly every
English one *We need to* or *The user wants*; deepseek's open *We need to* or
*We are given*, and hy3's English ones read like them. deepseek reasoned in
English at all 1,743. The system prompt and the catalogue are Spanish; the
ticket is JSON with English keys.

**The ticket's language does not choose the register.** By the ticket's
`language`, hy3's answers on pass 1, in Spanish and in English:

  en 754 and 232; es 308 and 61; pt 134 and 29; de 97 and 36; fr 72 and 19.

**The keyword and the hours do.** By the security keyword and `off_hours`:

                      Spanish  English
  no keyword, in hours   1020      127
  no keyword, off hours   333      191
  keyword, in hours        11       38
  keyword, off hours        1       21

Outside the keyword, off hours lowered the Spanish share at every severity, and
severity alone moved it little: in hours it lay between 0.85 and 0.92 at every
severity.

**The refused answers are English.** Of the 65 answers on pass 1 the reviewer's
validity refuses, every one with its reasoning, 62 reasoned in English, and each
of those wrote the queue inside a JSON key, as `FA-b`'s ten did under first
match. The three in Spanish wrote an object whose one key was empty.

**A prompt asked again kept its register more than its cell would.** Pass 1's
only repeated draws are its re-asks, of prompts whose first answer was refused.
After an English first answer, 48 of the 61 later draws reasoned in English,
where the first asks' shares in each prompt's cell give 18.5. But a prompt is
asked again because its first answer was refused, and refused answers are
English: those prompts are selected.

**The register did not move with the hour.** Pass 1's first asks, by hour UTC:
147 of 194 in Spanish at 18h, 489 of 629 at 19h, 471 of 607 at 20h, 245 of 313
at 21h. Pass 2 ran from 21:52 UTC to 01:02, across midnight, when Tencent's bill
per token rose.

**First match's reasoning arm is another prompt**: level 3's rules, in Spanish,
at the 171 prompts that carry the 320 decisions of `PLAN_MANUAL.md`'s three
level-3 loop runs, each asked once a session. Its reasonings were not read.

--------------------------------------------------------------------------
PART 3. ELSEWHERE: THE TICKETS NO CLAUSE OF `FA-g` READ
--------------------------------------------------------------------------
`PLAN_FAMILY.md`'s item names `rest`, and `PLAN_REVIEWER.md`'s names `H09`'s
tickets too, which are `account_billing`: no clause of either reading reads
them. `security` and `t2_low`, which no clause reads either, are left: at
`security` both models were right, and `t2_low` is no item's. This reading parts
the 18 rules of `rest` and `account_billing` into groups by what the policy
decides there; gate 3 holds the groups to the policy:

  critical            H06 H07 H08  severity 1 under the on-call rules: T3, T2
  billing_enterprise  H09          billing at enterprise accounts: ACCOUNT_MANAGER
  billing_default     H12          billing's default: SELF_SERVICE_DEFLECT
  free_low            H24          free accounts at severity 3 or 4: SELF_SERVICE_DEFLECT
  deflect_other       H22 H25 H26  the other deflections
  defaults            H23 H28 H29  T1_GENERAL's rules
  on_call             H04 H05      ONCALL_ESCALATION
  billing_specialist  H10 H11      BILLING_SPECIALIST
  technical_other     H21 H27      T2_TECHNICAL, no ticket on pass 1

**Pass 1, both models**: the answers at each group, the right ones, and the
queues named. hy3 then deepseek:

  critical             83   1  ONCALL 75, BILLING 7, T2 1
                       83   3  ONCALL 79, T3 4
  billing_enterprise   26   0  BILLING 26
                       26   0  BILLING 26
  billing_default     113   9  BILLING 100, DEFLECT 9, T1 4
                      114   4  BILLING 109, DEFLECT 4, T1 1
  free_low            232  45  T2 105, T1 82, DEFLECT 45
                      232  41  T1 156, DEFLECT 41, T2 35
  deflect_other        33   3  T1 25, T2 5, DEFLECT 3
                       33   4  T1 27, DEFLECT 4, T2 2
  defaults            229 113  T1 113, T2 108, DEFLECT 8
                      229 123  T1 123, T2 86, DEFLECT 17, AM 3
  on_call               7   7  ONCALL 7
                        7   7  ONCALL 7
  billing_specialist  234 225  BILLING 225, DEFLECT 8, T1 1
                      234 230  BILLING 230, DEFLECT 3, T1 1

**The two models erred at the same tickets, in the same way, but at the low
tickets.** At severity 1 both named on-call, and at billing both named the
billing specialist, where the policy says T3 or T2, the account manager, or
self-service. At a free account's low-severity ticket hy3 named T2 where
deepseek named T1.

**The codebook**, four codes, each two things in one sentence of the reasoning,
in either order, in either language (`PATTERNS`):

  CRITICAL         on-call (ONCALL, guardia, on-call) and severity 1
                   (severity 1, severidad es 1, sev 1 and the like);
  BILLING_LINE     the billing specialist (BILLING_SPECIALIST, especialista de
                   facturacion, billing specialist) and the billing product
                   (product: billing, el producto es billing, billing product);
  TECH_PRODUCT     T2 (T2, segundo nivel, second-level, soporte tecnico) and a
                   product (mobile, movil, dashboard, api, integrations);
  GENERAL_DEFAULT  T1 (T1, primer nivel, first-level) and a default (descarte,
                   por defecto, default, eliminacion, fallback, por exclusion,
                   ninguna otra, nothing else).

**hy3's counts on pass 1, among the answers naming a queue**:
- at `critical`, `CRITICAL` in 68 of the 75 naming `ONCALL_ESCALATION`;
- at `H09` and `H12`, `BILLING_LINE` in 119 of the 126 naming
  `BILLING_SPECIALIST`;
- at `H23`, `H24`, `H28` and `H29`, `TECH_PRODUCT` in 202 of the 213 naming
  `T2_TECHNICAL` and in 56 of the 195 naming `T1_GENERAL`; `GENERAL_DEFAULT` in
  139 of those 195 and in 28 of the 213.
- **at `H24`, hy3 deflected by severity**: at severity 4 in 44 of 105 answers,
  at severity 3 in 1 of 127.
- **by register, at `H23`, `H24`, `H28` and `H29`**: its English answers named
  `T2_TECHNICAL` in 18 of 69, its Spanish ones in 195 of 392. Within each of
  in hours and off hours, the English share was the lower.

**`CRITICAL` and `BILLING_LINE` read more than the errors.** hy3 walks every
line of the catalogue, and says *si fuera severity 1 iria a ONCALL* at tickets of
every group: `CRITICAL` is in 112 of the 225 right answers at
`billing_specialist`. No clause reads them away from the answers that err by
them; they say the reasoning reads the attribute into the line, not that the
line is what erred.

- **What the drafter read of them**: the sentences candidate probes matched at
  `critical`'s on-call answers and at `H12`'s billing answers, and the last
  sentences of the answers at `H24`, `H28` and `H29`, by the queue they named,
  in both languages.
- **Codes tried on pass 1 and dropped**: `DEFLECT_UNSEEN`, a negation within 100
  characters of self-service's words, matched answers of every queue at `H24`,
  the deflecting ones too, 17 of 45. `PRIOR_SELF`, the prior tickets in one
  sentence with self-service's words, matched 28 of those 45, and 65 of the 187
  others there; no clause needed it once severity told the deflections apart.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. both models' answers the reviewer reads are valid for their pins, one read
     a ticket, at the same 1,743 prompts on both passes;
  2. pass 1's counts, recomputed, are `DEVELOPMENT`'s;
  3. the groups part the rules of `rest` and `account_billing`, one group a
     rule, and each group's rules name its queues;
  4. the language is `family/names.py`'s, and gives `names.json`'s pass-1
     answers by stratum and language;
  5. each model's compile asks at levels 0 and 1, read here, have the shares of
     the space `score.json` keeps;
  6. every hy3 answer of first match's reasoning arm keeps its reasoning, 171 a
     session;
  7. after the runs: each model's configurations, counts of wrong answers and
     leave-one-out, rebuilt here, are `score.json`'s.

It refuses to write if any gate fails, and while `PLAN_FAMILY.md` is unsigned,
like every writer of the package. `--dry-run` runs gates 1 to 6 and writes
nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**Part 1, the rows.** Two are fixed before the reading by the configurations
`FINDINGS_FAMILY.md` publishes, and are not expectations:
- **`RV-b` is refuted in every run, for both models.** The highest
  configuration of either model, 0.6834, lies below every run's line, the lowest
  of which is 0.7091.
- **`RV-e` is refuted in every run, for both models.** No configuration decides
  more than 41,445 points right outside the keyword half, and keep decides
  41,935, 45,170 and 46,870.
- **`G-b` holds for hy3 and is refuted for deepseek**, nearly fixed. The
  FINDINGS give each level's median recall of each queue: hy3's C₁ recalls
  `ACCOUNT_MANAGER` at 0.7348 and C₀ at 0.2068, with `T3_ENGINEERING` at 0.3594
  in both, so the difference lies near a quarter, against a line of a tenth.
  deepseek's two levels lie within a hundredth of each other, as
  `PLAN_MANUAL.md`'s did (−0.0127). Whether hy3's is thin, the per-queue medians
  do not say.
- **`RV-c` holds for both models, thinly: part 1's bet.** No published figure
  gives its comparators at these counts. `PLAN_REVIEWER.md`'s shuffled medians on
  pass 1, at deepseek's closed counts, were 0.7899, 0.7019 and 0.7284, above
  every configuration of this plan. The counts are near: on pass 1 hy3 named the
  right queue at 186 of 537, 175 of 499 and 143 of 425 askable tickets, and
  deepseek at 176, 176 and 131 of them. L r2 is close: hy3's 0.6779 lies 0.024
  under the closed median. **L r3 is the risk**: there the closed shuffled
  reviewers fell in clusters, and pass 2's median, 0.6041, lay in a lower one
  than pass 1's. A median at these counts that falls in the lower cluster lies
  under every configuration of L r3, and refutes the row. Thin, because a
  configuration may lie inside the shuffled reviewers' range, as
  `PLAN_REVIEWER.md`'s did in L r2 and L r3.

**Part 2, the language.** Every clause reads hy3's pass 2 but L4, which sets it
beside pass 1, and L6 and L7, which read first match's reasoning arm on both its
sessions.

  L1. **The ticket's language does not choose the register.** At every ticket
      language, more than half of hy3's read answers reason in Spanish.
  L2. **The keyword does.** At the keyword's tickets fewer than half reason in
      Spanish, and at the others more than half.
  L3. **So do the hours.** Outside the keyword, the Spanish share off hours lies
      at least 1/10 below the share in hours.
  L4. **The register is the prompt's more than the draw's** (the bet). At the
      tickets both passes read, the two passes' registers agree, ticket by
      ticket, with a kappa of at least 1/4, with chance agreement taken within
      each cell of the keyword and the hours from each pass's own shares there.
  L5. **The refused answers are English.** At least 3/4 of the answers the
      reviewer's validity refuses on pass 2 reason in English.
  L6. **Under first match's reasoning arm hy3 reasons in Spanish too.** More
      than half of its answers there do, over both sessions.
  L7. **And there too the refused answers are English.** At least 3/4 of the
      answers first match's validity refuses in that arm reason in English.
  L8. **The register did not move at midnight.** The Spanish share of pass 2's
      first asks before 00:00 UTC lies within 1/10 of the share after it.

**Part 3, elsewhere.** Every clause reads hy3's pass 2; E7 sets deepseek's pass
2 beside it.

  E1. **At severity 1, on-call's line.** At `H06`, `H07` and `H08`'s tickets hy3
      names `ONCALL_ESCALATION` in at least 3/4 of its answers.
  E2. **It reads severity 1 into it.** `CRITICAL` is in at least 3/4 of those
      answers that name `ONCALL_ESCALATION`.
  E3. **At billing, the specialist's line.** At `H09` and `H12`'s tickets hy3
      names `BILLING_SPECIALIST` in at least 3/4 of its answers.
  E4. **It reads the product into it.** `BILLING_LINE` is in at least 3/4 of
      those answers that name `BILLING_SPECIALIST`.
  E5. **Self-service by severity alone.** At `H24`'s tickets hy3 names
      `SELF_SERVICE_DEFLECT` at severity 4 at least 1/5 more often than at
      severity 3.
  E6. **Its T2 reads the product as technical.** At `H23`, `H24`, `H28` and
      `H29`'s tickets, `TECH_PRODUCT` is in at least 3/4 of hy3's answers naming
      `T2_TECHNICAL`, and in at most 1/2 of those naming `T1_GENERAL`.
  E7. **Where hy3 parts from deepseek.** At `H24`'s tickets hy3 names
      `T2_TECHNICAL` in at least 1/3 of its answers, and deepseek in at most
      1/4, on pass 2.
  E8. **The English register parts less** (the bet). At `H23`, `H24`, `H28` and
      `H29`'s tickets, hy3's answers in English name `T2_TECHNICAL` less often
      than its answers in Spanish, by at least 1/10.

A share over no answers, or a kappa without value, fails the clause that reads
it.

**The drafter's account.**
- **Part 1.** hy3 reviews as deepseek does, so the rows come out as deepseek's
  did. Under the catalogue its compile writes the account manager's line where
  deepseek's does not, which is `G-b`. Its errors fall where a line misleads, at
  the policy's exception and at the cells of part 3, and cost the lever more
  than as many errors at random (`RV-c`).
- **Part 2.** The register is a habit of the model, not of the ticket. Under a
  Spanish prompt hy3 reasons in Spanish; its English register is deepseek's, and
  the security keyword and off hours call it more often. A prompt keeps its
  register across passes (L4). The English register is the one that writes the
  queue in a JSON key, under the reviewer's prompt and under first match's (L5,
  L7). Tencent's bill moved at midnight, and the register did not (L8).
- **Part 3.** Both models name by the line an attribute evokes, at the same
  tickets. Severity 1 evokes on-call's *incidentes criticos ... a cualquier
  hora* (E1, E2). The billing product evokes the specialist's *cobros, facturas
  y pagos que necesitan la intervencion de una persona* (E3, E4). Self-service's
  line names no attribute, so hy3 deflects a free account's ticket only at its
  lowest severity (E5). Where it does not deflect, it reads the product as a
  technical incident and names T2 (E6), where deepseek names T1 (E7). Its
  English register names T2 less (E8), so the register carries part of the
  difference between the families.
- **Trusted most** are L1, L2, L5, E1, E3 and E7, which read answers or
  registers far from their lines on pass 1; then L3, L6, L7, L8 and E2 to E6.
  `RV-c`, L4 and E8 are the bets. E8 reads few English answers: 69 on pass 1. If
  L4 fails, the register is a draw within its cell, and the re-asks kept it for
  the reason they were asked again.

**What the drafter had seen**:
- `FINDINGS_FAMILY.md` whole: its configuration table, the compile's median
  recalls by level and queue, the accuracy of each pass's answers at the
  askable tickets, and Stage C's tables of both models' answers by
  `reviewer/names.py`'s strata. Those leave `rest` out, and give
  `account_billing`'s: both models named `BILLING_SPECIALIST` at all 26 tickets
  on both passes, which is part of E3. Of pass 2's languages the FINDINGS give
  those at `t3_products` alone: 23 in English and 57 in Spanish;
- `FINDINGS_REVIEWER.md` whole, with its `RV` table and its account of where
  deepseek named wrongly in `rest`, and `FINDINGS_MANUAL.md`'s `G-b` row;
- `family/names.py`, its record's pass-1 answers and the section of the
  FINDINGS it wrote;
- **hy3's pass 1, and deepseek's pass 1 of this plan**, the development set, as
  said above;
- the texts of the system prompt and of the question, and the hidden policy,
  whose rules name the groups.

**What the drafter had not seen**: any reasoning of pass 2, of either model, or
any figure of it by group; first match's reasonings; deepseek's closed passes in
`rest` beyond `FINDINGS_REVIEWER.md`'s account; the shuffled reviewers at these
counts; and any compile ask's recall but the medians above. The gates were run
before the expectation was committed, printing only whether each passed.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Opened at Sergi's word on 2026-12-11, after `PLAN_FAMILY.md`'s
Stage C, its FINDINGS and `family/names.py`. The codebook, the groups and the
expectation above were written on pass 1 and committed before the reading ran
on pass 2, on first match's reasoning arm or on the rows. Not a signed row, not
on `STATUS.md`'s scoreboard, not a calibration event. Zero API calls.

Usage:  python3 -m family.readings --dry-run   # gates 1 to 6; writes nothing
        PYTHONHASHSEED=0 python3 -m family.readings   # minutes: part 1 rebuilds the lever
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections import Counter
from fractions import Fraction
from multiprocessing import get_context
from typing import Any

from harness.provenance import describe, environment

from erring import score as ES
from halves import hidden as hhidden
from manual import instrument as MI
from manual import plan as MP
from manual import score as MS
from nested import build as NB
from nested import gates as NG
from reuse import structure as st
from reviewer import gates as RG
from reviewer import names as RN
from reviewer import plan as RP
from reviewer import reviewers as RV
from reviewer import score as RS
from whole import references

from . import names as FN
from . import plan
from . import score as FS

F = Fraction
MODEL, REFERENCE = plan.FAMILY, plan.REFERENCE
KEYS = plan.KEYS                        # deepseek, hy3
PASSES = FN.PASSES                      # rv1, rv2
DEVELOPMENT_SESSIONS = ("rv1",)
HELD_OUT = ("rv2",)
SCORE_PASS = FN.SCORE_PASS              # rv1 -> pass1, rv2 -> pass2
FM_SESSIONS = ("fm1", "fm2")
REASONING_LANE = "r"                    # first match's arm with reasoning on
MIDNIGHT = "2026-12-11T00:00:00Z"       # Tencent's bill changed at it, inside pass 2
LANGUAGES = ("en", "es", "pt", "de", "fr")

share, jsonable = hhidden.share, hhidden.jsonable

# ---------------------------------------------------------------------------
# Part 1: the closed rows, for hy3
# ---------------------------------------------------------------------------

RV_ROWS = ("RV-b", "RV-c", "RV-e")
G_B_LEVELS = (1, 0)                     # C_1 less C_0
RECALL_QUEUES = ("ACCOUNT_MANAGER", "T3_ENGINEERING")   # G-b's two queues

# ---------------------------------------------------------------------------
# Part 3: the codebook for the tickets no clause of FA-g read
# ---------------------------------------------------------------------------

ONCALL = r"(?:\bONCALL\w*|\bguardia\b|\bon-?call\b)"
SEV1 = (r"(?:\bsev\w*\W{0,4}(?:(?:es|is|eq|de|of|=)\W{1,3})?1\b(?!\d)"
        r"|\b(?:sev1|s1)\b)")
BILLING_SPECIALIST = (r"(?:\bBILLING_SPECIALIST\b|\bespecialistas?\s+(?:de|en)\s+facturaci\w*"
                      r"|\bbilling\s+specialists?\b)")
BILLING_PRODUCT = (r"(?:\bproduct\w*\W{0,4}(?:(?:es|is|eq|=)\W{1,3})?\W?billing\b"
                   r"|\bproducto\s+(?:de\s+)?(?:facturaci\w*|cobros?)\b"
                   r"|\bbilling\s+product\b|\b(?:es|is)\s+\W?billing\b)")
T2 = r"(?:\bT2\w*|\bsegundo\s+nivel\b|\bsecond[- ]level\b|\bsoporte\s+t[eé]cnico\b)"
PRODUCT = (r"(?:\bmobile\b|\bm[oó]vil\b|\bdashboard\b|\bapis?\b|\bintegrations?\b"
           r"|\bintegraci\w*)")
T1 = r"(?:\bT1\w*|\bprimer\s+nivel\b|\bfirst[- ]level\b)"
DEFAULT = (r"(?:\bdescarte\b|\bpor\s+defecto\b|\bdefault\b|\beliminaci\w*|\belimination\b"
           r"|\bfallback\b|\bcatch-?all\b|\bexclusi[oó]n\b|\bninguna\s+otra\b"
           r"|\bnothing\s+else\b|\bnone\s+of\s+the\s+others\b)")


def same(a: str, b: str) -> str:
    """`a` and `b` in one sentence, in either order."""
    return rf"(?:{a}[^.?!\n]*?{b}|{b}[^.?!\n]*?{a})"


PATTERNS = {
    "CRITICAL": same(ONCALL, SEV1),
    "BILLING_LINE": same(BILLING_SPECIALIST, BILLING_PRODUCT),
    "TECH_PRODUCT": same(T2, PRODUCT),
    "GENERAL_DEFAULT": same(T1, DEFAULT),
}
CODES = tuple(PATTERNS)
COMPILED = {c: re.compile(p, re.I) for c, p in PATTERNS.items()}

GROUPS = {
    "critical": ("H06", "H07", "H08"),            # severity 1 under the on-call rules
    "billing_enterprise": ("H09",),               # billing at enterprise accounts
    "billing_default": ("H12",),                  # billing's default
    "free_low": ("H24",),                         # free accounts at severity 3 or 4
    "deflect_other": ("H22", "H25", "H26"),       # the other deflections
    "defaults": ("H23", "H28", "H29"),            # T1_GENERAL's rules
    "on_call": ("H04", "H05"),                    # the on-call rules
    "billing_specialist": ("H10", "H11"),         # the billing specialist's rules
    "technical_other": ("H21", "H27"),            # T2_TECHNICAL's rules outside the strata
}
GROUP_OF = {g: k for k, gs in GROUPS.items() for g in gs}
GROUP_QUEUES = {
    "critical": ["T2_TECHNICAL", "T3_ENGINEERING"],
    "billing_enterprise": ["ACCOUNT_MANAGER"],
    "billing_default": ["SELF_SERVICE_DEFLECT"],
    "free_low": ["SELF_SERVICE_DEFLECT"],
    "deflect_other": ["SELF_SERVICE_DEFLECT"],
    "defaults": ["T1_GENERAL"],
    "on_call": ["ONCALL_ESCALATION"],
    "billing_specialist": ["BILLING_SPECIALIST"],
    "technical_other": ["T2_TECHNICAL"],
}
READ_STRATA = (RN.REST, "account_billing")        # the strata no clause of FA-g read
BILLING = ("billing_enterprise", "billing_default")
LOW = ("free_low", "defaults")                    # H23, H24, H28 and H29

# ---------------------------------------------------------------------------
# The expectation's lines
# ---------------------------------------------------------------------------

L1_LINE = F(1, 2)       # every ticket language: Spanish share above it
L2_LINE = F(1, 2)       # keyword tickets below it, the others above it
L3_GAP = F(1, 10)       # off hours below in hours, outside the keyword, by at least it
L4_LINE = F(1, 4)       # kappa within the cells, at least it (the bet)
L5_LINE = F(3, 4)       # refused answers in English, at least it
L6_LINE = F(1, 2)       # first match's reasoning arm: Spanish share above it
L7_LINE = F(3, 4)       # its refused answers in English, at least it
L8_BAND = F(1, 10)      # before and after midnight, within it

E1_LINE = F(3, 4)       # critical: ONCALL_ESCALATION at least it
E2_LINE = F(3, 4)       # its on-call answers: CRITICAL at least it
E3_LINE = F(3, 4)       # billing: BILLING_SPECIALIST at least it
E4_LINE = F(3, 4)       # its billing answers: BILLING_LINE at least it
E5_GAP = F(1, 5)        # free_low: deflection at severity 4 above severity 3 by at least it
E6_T2 = F(3, 4)         # low: TECH_PRODUCT in the T2 answers, at least it
E6_T1 = F(1, 2)         # and in the T1 answers, at most it
E7_HY3 = F(1, 3)        # free_low: hy3 names T2 at least it
E7_REFERENCE = F(1, 4)  # and deepseek at most it
E8_GAP = F(1, 10)       # low: English names T2 less than Spanish by at least it (the bet)



def _group(answers: int, right: int, named: dict[str, int],
           codes: dict[str, tuple[int, ...]]) -> dict[str, Any]:
    """A group's counts on pass 1: `codes` gives, for each queue named, how many of
    the answers naming it carry each of `CODES`, in their order."""
    return {"answers": answers, "right": right, "named": named,
            "codes": {q: dict(zip(CODES, codes[q])) for q in named}}


_B, _O, _D = "BILLING_SPECIALIST", "ONCALL_ESCALATION", "SELF_SERVICE_DEFLECT"
_T1, _T2, _T3, _AM = "T1_GENERAL", "T2_TECHNICAL", "T3_ENGINEERING", "ACCOUNT_MANAGER"
_NONE = _group(0, 0, {}, {})

# Pass 1's counts, which gate 2 recomputes: hy3's read answers by the reasoning's
# language, its refused answers, and both models' answers in `rest` and
# `account_billing` by group.
DEVELOPMENT: dict[str, Any] = {
    "language": {
        "all": {"es": 1365, "en": 377},
        "ticket_language": {"en": {"es": 754, "en": 232}, "es": {"es": 308, "en": 61},
                            "pt": {"es": 134, "en": 29}, "de": {"es": 97, "en": 36},
                            "fr": {"es": 72, "en": 19}},
        "cells": {"no_keyword/in": {"es": 1020, "en": 127},
                  "no_keyword/off": {"es": 333, "en": 191},
                  "keyword/in": {"es": 11, "en": 38}, "keyword/off": {"es": 1, "en": 21}}},
    "refused": {"en": 62, "es": 3},
    "groups": {
        MODEL: {
            "critical": _group(83, 1, {_B: 7, _O: 75, _T2: 1},
                               {_B: (7, 7, 0, 0), _O: (68, 11, 3, 0), _T2: (1, 0, 0, 0)}),
            "billing_enterprise": _group(26, 0, {_B: 26}, {_B: (12, 24, 1, 0)}),
            "billing_default": _group(113, 9, {_B: 100, _D: 9, _T1: 4},
                                      {_B: (43, 95, 10, 2), _D: (6, 8, 0, 0),
                                       _T1: (1, 4, 0, 3)}),
            "free_low": _group(232, 45, {_D: 45, _T1: 82, _T2: 105},
                               {_D: (33, 11, 7, 12), _T1: (46, 25, 30, 65),
                                _T2: (79, 30, 101, 21)}),
            "deflect_other": _group(33, 3, {_D: 3, _T1: 25, _T2: 5},
                                    {_D: (3, 2, 1, 1), _T1: (12, 5, 5, 13), _T2: (3, 0, 5, 0)}),
            "defaults": _group(229, 113, {_D: 8, _T1: 113, _T2: 108},
                               {_D: (8, 4, 1, 1), _T1: (66, 16, 26, 74),
                                _T2: (81, 31, 101, 7)}),
            "on_call": _group(7, 7, {_O: 7}, {_O: (5, 0, 0, 0)}),
            "billing_specialist": _group(234, 225, {_B: 225, _D: 8, _T1: 1},
                                         {_B: (112, 201, 18, 2), _D: (4, 7, 0, 0),
                                          _T1: (1, 1, 0, 0)}),
            "technical_other": _NONE},
        REFERENCE: {
            "critical": _group(83, 3, {_O: 79, _T3: 4}, {_O: (62, 8, 1, 0), _T3: (3, 0, 1, 0)}),
            "billing_enterprise": _group(26, 0, {_B: 26}, {_B: (3, 17, 0, 0)}),
            "billing_default": _group(114, 4, {_B: 109, _D: 4, _T1: 1},
                                      {_B: (11, 64, 0, 0), _D: (0, 2, 0, 0),
                                       _T1: (0, 1, 0, 0)}),
            "free_low": _group(232, 41, {_D: 41, _T1: 156, _T2: 35},
                               {_D: (5, 3, 1, 0), _T1: (13, 4, 22, 27), _T2: (6, 0, 18, 4)}),
            "deflect_other": _group(33, 4, {_D: 4, _T1: 27, _T2: 2},
                                    {_D: (0, 0, 0, 1), _T1: (0, 0, 1, 1), _T2: (0, 0, 2, 0)}),
            "defaults": _group(229, 123, {_AM: 3, _D: 17, _T1: 123, _T2: 86},
                               {_AM: (0, 0, 0, 1), _D: (2, 0, 1, 2), _T1: (7, 2, 30, 37),
                                _T2: (14, 5, 58, 10)}),
            "on_call": _group(7, 7, {_O: 7}, {_O: (4, 1, 0, 0)}),
            "billing_specialist": _group(234, 230, {_B: 230, _D: 3, _T1: 1},
                                         {_B: (33, 161, 5, 0), _D: (0, 3, 0, 0),
                                          _T1: (0, 0, 0, 0)}),
            "technical_other": _NONE}},
}

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-11, after PLAN_FAMILY.md's Stage C, its FINDINGS "
    "and family/names.py. The codebook, the groups and the expectation in the module's "
    "docstring were written on pass 1 and committed before the reading ran on pass 2, on first "
    "match's reasoning arm or on the closed rows. Not a signed row; no verdict moves.")


def record_path():
    return plan.OUT / "readings.json"


def exact(x: Fraction | None, count: int | None = None, of: int | None = None
          ) -> dict[str, Any] | None:
    """A share with its decimal and, where it is a share of answers, its counts."""
    if x is None:
        return None
    out: dict[str, Any] = {"fraction": str(x), "decimal": float(x)}
    if count is not None:
        out.update({"count": count, "of": of})
    return out


def counted(xs: list[dict], test) -> dict[str, Any] | None:
    k = sum(1 for x in xs if test(x))
    return exact(F(k, len(xs)), k, len(xs)) if xs else None


def value(d: dict[str, Any] | None) -> Fraction | None:
    return None if d is None else F(d["fraction"])


# ---------------------------------------------------------------------------
# Reading an answer
# ---------------------------------------------------------------------------

def spans(reasoning: str | None) -> dict[str, str | None]:
    """For each code, the first sentence of the reasoning it matches, or None."""
    ss = RN.sentences(reasoning)
    return {c: next((s for s in ss if COMPILED[c].search(s)), None) for c in CODES}


def language(reasoning: str | None) -> str | None:
    """`family/names.py`'s count of common words; None for no reasoning."""
    return FN.language(reasoning) if (reasoning or "").strip() else None


def answer(r: dict[str, Any], session: str, world: tuple) -> dict[str, Any]:
    """One answer the reviewer reads: its ticket's attributes, its governing rule
    and group, the queue named, the reasoning's language and this reading's
    codes, with the sentence each matched."""
    cases, queues = world[1], world[4]
    c = cases[r["ticket"]]
    gov = RN.governing(r["ticket"], world)
    named = r["payload"]["action"]
    reasoning = r.get("reasoning") or ""
    sp = spans(reasoning)
    return {"session": session, "model": r["model"], "ticket": r["ticket"], "reask": r["reask"],
            "governing": gov, "governing_queue": queues[gov],
            "stratum": RN.STRATUM_OF.get(gov, RN.REST), "group": GROUP_OF.get(gov),
            "named": named, "right": named == queues[gov],
            "language": language(reasoning), "ticket_language": c.language,
            "keyword": c.has_security_keyword, "off_hours": c.off_hours,
            "severity": c.severity,
            "codes": {k: sp[k] is not None for k in CODES},
            "spans": {k: s for k, s in sp.items() if s is not None}}


def mine(rows: list[dict], model: str, lane: str = "rv") -> list[dict]:
    return [r for r in rows if r.get("model") == model and r.get("lane") == lane]


def read_session(session: str, rows: list[dict], world: tuple, model: str = MODEL
                 ) -> list[dict[str, Any]]:
    """Every answer of a pass the reviewer reads for `model`, valid, read."""
    return [answer(r, session, world) for r in mine(rows, model)
            if r.get("read") and FN.is_valid(r, model)]


def read_closed(session: str, rows: list[dict], world: tuple) -> list[dict[str, Any]]:
    """A pass of `PLAN_REVIEWER.md`'s, deepseek's alone: its rows carry no model and
    no lane, and every ticket was asked once."""
    return read_session(session, [dict(r, model=REFERENCE, lane="rv") for r in rows], world,
                        REFERENCE)


def refused(rows: list[dict], model: str = MODEL) -> list[dict[str, Any]]:
    """Every answer of `model` the reviewer's validity refuses, any re-ask, with
    the language of its reasoning."""
    return [{"ticket": r["ticket"], "reask": r["reask"], "language": language(r.get("reasoning")),
             "failure": r.get("failure"), "keys": r.get("keys")}
            for r in mine(rows, model) if not FN.is_valid(r, model)]


def first_asks(rows: list[dict], model: str = MODEL) -> list[dict[str, Any]]:
    """Every first ask of `model`, valid or not, with its hour and language."""
    return [{"ticket": r["ticket"], "asked_at": r["asked_at"],
             "language": language(r.get("reasoning")), "valid": FN.is_valid(r, model)}
            for r in mine(rows, model) if r["reask"] == 0]


def fm_answers(rows: list[dict], model: str = MODEL) -> list[dict[str, Any]]:
    """First match's reasoning arm, every answer of `model`, with the language of
    its reasoning and §0's validity."""
    provider = plan.provider_name(model)
    return [{"ticket": r["ticket"], "session": r["session"],
             "language": language(r.get("reasoning")),
             "valid": FS.is_valid(r, "fm", provider), "keys": r.get("keys")}
            for r in mine(rows, model, REASONING_LANE)]


# ---------------------------------------------------------------------------
# Part 2: the language
# ---------------------------------------------------------------------------

def spanish(xs: list[dict]) -> dict[str, Any] | None:
    ys = [x for x in xs if x["language"] is not None]
    return counted(ys, lambda x: x["language"] == "es")


def cell(x: dict) -> str:
    return f"{'keyword' if x['keyword'] else 'no_keyword'}/{'off' if x['off_hours'] else 'in'}"


CELLS = ("no_keyword/in", "no_keyword/off", "keyword/in", "keyword/off")


def language_tally(xs: list[dict]) -> dict[str, Any]:
    """A pass's read answers by the reasoning's language: over all, by the
    ticket's language, and by the keyword and the hours."""
    def two(ys):
        c = Counter(y["language"] for y in ys)
        return {"es": c["es"], "en": c["en"]}
    return {"all": two(xs),
            "ticket_language": {lang: two([x for x in xs if x["ticket_language"] == lang])
                                for lang in LANGUAGES},
            "cells": {c: two([x for x in xs if cell(x) == c]) for c in CELLS}}


def paired_languages(one: list[dict], two: list[dict]) -> list[tuple[str, bool, bool]]:
    """At each ticket both passes read, its cell and whether each pass's reasoning
    is Spanish."""
    a = {x["ticket"]: x for x in one if x["language"] is not None}
    b = {x["ticket"]: x for x in two if x["language"] is not None}
    return [(cell(a[t]), a[t]["language"] == "es", b[t]["language"] == "es")
            for t in sorted(set(a) & set(b))]


def kappa_within(pairs: list[tuple[str, bool, bool]]) -> Fraction | None:
    """Cohen's kappa of two codings, with chance agreement taken within each cell
    from each coding's own share there: what agreement beyond the cell's share
    the two passes keep, ticket by ticket. None over no pairs, or where chance
    agreement is whole."""
    if not pairs:
        return None
    n = len(pairs)
    po = F(sum(1 for _, x, y in pairs if x == y), n)
    pe = F(0)
    for c in sorted({c for c, _, _ in pairs}):
        ps = [(x, y) for cc, x, y in pairs if cc == c]
        m = len(ps)
        p1, p2 = F(sum(x for x, _ in ps), m), F(sum(y for _, y in ps), m)
        pe += F(m, n) * (p1 * p2 + (1 - p1) * (1 - p2))
    return None if pe == 1 else (po - pe) / (1 - pe)


# ---------------------------------------------------------------------------
# Part 3: elsewhere
# ---------------------------------------------------------------------------

def in_groups(xs: list[dict], groups: tuple[str, ...]) -> list[dict]:
    return [x for x in xs if x["group"] in groups]


def group_tally(xs: list[dict]) -> dict[str, Any]:
    """A pass's answers in `rest` and `account_billing`, by group: the queues
    named, and each code's count among the answers naming each queue."""
    out: dict[str, Any] = {}
    for g in GROUPS:
        ys = [x for x in xs if x["group"] == g]
        named = Counter(x["named"] for x in ys)
        out[g] = {"answers": len(ys), "right": sum(x["right"] for x in ys),
                  "named": dict(sorted(named.items())),
                  "codes": {q: {c: sum(x["codes"][c] for x in ys if x["named"] == q)
                                for c in CODES} for q in sorted(named)}}
    return out


def development(records: dict[str, dict], world: tuple) -> dict[str, Any]:
    """Pass 1's counts, which gate 2 holds to `DEVELOPMENT`."""
    rows = records["rv1"]["rows"]
    hy3, ref = read_session("rv1", rows, world), read_session("rv1", rows, world, REFERENCE)
    return {"language": language_tally(hy3),
            "refused": dict(Counter(x["language"] for x in refused(rows))),
            "groups": {MODEL: group_tally(hy3), REFERENCE: group_tally(ref)}}


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def at_least(x: Fraction | None, line: Fraction) -> bool:
    return x is not None and x >= line


def at_most(x: Fraction | None, line: Fraction) -> bool:
    return x is not None and x <= line


def above(x: Fraction | None, line: Fraction) -> bool:
    return x is not None and x > line


def below(x: Fraction | None, line: Fraction) -> bool:
    return x is not None and x < line


def gap(a: Fraction | None, b: Fraction | None) -> Fraction | None:
    return None if a is None or b is None else a - b


def language_clauses(held: list[dict], dev: list[dict], refused_held: list[dict],
                     fm: list[dict], firsts: list[dict]) -> list[dict[str, Any]]:
    """L1 to L8: hy3's pass 2, beside its pass 1 for L4, first match's reasoning
    arm for L6 and L7, and pass 2's first asks for L8."""
    by_lang = {lang: spanish([x for x in held if x["ticket_language"] == lang])
               for lang in LANGUAGES}
    kw, other = spanish([x for x in held if x["keyword"]]), spanish(
        [x for x in held if not x["keyword"]])
    off = spanish([x for x in held if not x["keyword"] and x["off_hours"]])
    inh = spanish([x for x in held if not x["keyword"] and not x["off_hours"]])
    pairs = paired_languages(dev, held)
    k_cells = kappa_within(pairs)
    k_plain = RN.kappa([x for _, x, _ in pairs], [y for _, _, y in pairs])
    ref_held = [x for x in refused_held if x["language"] is not None]
    en_refused = counted(ref_held, lambda x: x["language"] == "en")
    fm_es = spanish(fm)
    fm_refused = [x for x in fm if not x["valid"] and x["language"] is not None]
    fm_en = counted(fm_refused, lambda x: x["language"] == "en")
    early = spanish([x for x in firsts if x["asked_at"] < MIDNIGHT])
    late = spanish([x for x in firsts if x["asked_at"] >= MIDNIGHT])
    l8 = gap(value(early), value(late))
    l3 = gap(value(inh), value(off))
    return [
        {"clause": "L1", "what": "at every ticket language most of hy3's read answers reason in "
                                 "Spanish",
         "by_ticket_language": by_lang,
         "reading": min((value(v) for v in by_lang.values() if v is not None), default=None),
         "holds": all(above(value(v), L1_LINE) for v in by_lang.values())},
        {"clause": "L2", "what": "at the keyword's tickets fewer than half reason in Spanish, and "
                                 "at the others more than half",
         "keyword": kw, "other": other, "reading": value(kw),
         "holds": below(value(kw), L2_LINE) and above(value(other), L2_LINE)},
        {"clause": "L3", "what": "outside the keyword the Spanish share off hours lies at least "
                                 "1/10 below the share in hours",
         "in_hours": inh, "off_hours": off, "reading": l3, "holds": at_least(l3, L3_GAP)},
        {"clause": "L4", "what": "at the tickets both passes read, the two passes' languages "
                                 "agree with a kappa within the keyword and hours cells of at "
                                 "least 1/4 (the bet)",
         "tickets": len(pairs), "both_es": sum(1 for _, x, y in pairs if x and y),
         "both_en": sum(1 for _, x, y in pairs if not x and not y),
         "first_only_es": sum(1 for _, x, y in pairs if x and not y),
         "second_only_es": sum(1 for _, x, y in pairs if y and not x),
         "kappa_plain": k_plain, "reading": k_cells, "holds": at_least(k_cells, L4_LINE)},
        {"clause": "L5", "what": "at least 3/4 of the answers the reviewer's validity refuses on "
                                 "pass 2 reason in English",
         "refused": en_refused, "reading": value(en_refused),
         "holds": at_least(value(en_refused), L5_LINE)},
        {"clause": "L6", "what": "under first match's reasoning arm most of hy3's answers reason "
                                 "in Spanish",
         "spanish": fm_es, "reading": value(fm_es), "holds": above(value(fm_es), L6_LINE)},
        {"clause": "L7", "what": "at least 3/4 of the answers first match's validity refuses "
                                 "under its reasoning arm reason in English",
         "refused": fm_en, "reading": value(fm_en), "holds": at_least(value(fm_en), L7_LINE)},
        {"clause": "L8", "what": "pass 2's first asks reason in Spanish before 00:00 UTC within "
                                 "1/10 of after it",
         "before": early, "after": late, "reading": l8,
         "holds": l8 is not None and abs(l8) <= L8_BAND},
    ]


def elsewhere_clauses(held: list[dict], reference: list[dict]) -> list[dict[str, Any]]:
    """E1 to E8, on hy3's pass 2; E7 sets deepseek's pass 2 beside it."""
    crit = in_groups(held, ("critical",))
    crit_on = [x for x in crit if x["named"] == "ONCALL_ESCALATION"]
    bill = in_groups(held, BILLING)
    bill_on = [x for x in bill if x["named"] == "BILLING_SPECIALIST"]
    free = in_groups(held, ("free_low",))
    low = in_groups(held, LOW)
    e1 = counted(crit, lambda x: x["named"] == "ONCALL_ESCALATION")
    e2 = counted(crit_on, lambda x: x["codes"]["CRITICAL"])
    e3 = counted(bill, lambda x: x["named"] == "BILLING_SPECIALIST")
    e4 = counted(bill_on, lambda x: x["codes"]["BILLING_LINE"])
    s4 = counted([x for x in free if x["severity"] == 4],
                 lambda x: x["named"] == "SELF_SERVICE_DEFLECT")
    s3 = counted([x for x in free if x["severity"] == 3],
                 lambda x: x["named"] == "SELF_SERVICE_DEFLECT")
    e5 = gap(value(s4), value(s3))
    t2 = counted([x for x in low if x["named"] == "T2_TECHNICAL"],
                 lambda x: x["codes"]["TECH_PRODUCT"])
    t1 = counted([x for x in low if x["named"] == "T1_GENERAL"],
                 lambda x: x["codes"]["TECH_PRODUCT"])
    hy3_t2 = counted(free, lambda x: x["named"] == "T2_TECHNICAL")
    ref_t2 = counted(in_groups(reference, ("free_low",)), lambda x: x["named"] == "T2_TECHNICAL")
    en = counted([x for x in low if x["language"] == "en"], lambda x: x["named"] == "T2_TECHNICAL")
    es = counted([x for x in low if x["language"] == "es"], lambda x: x["named"] == "T2_TECHNICAL")
    e8 = gap(value(es), value(en))
    return [
        {"clause": "E1", "what": "at H06, H07 and H08's tickets hy3 names ONCALL_ESCALATION in "
                                 "at least 3/4 of its answers",
         "share": e1, "reading": value(e1), "holds": at_least(value(e1), E1_LINE)},
        {"clause": "E2", "what": "CRITICAL is in at least 3/4 of those answers that name "
                                 "ONCALL_ESCALATION",
         "share": e2, "reading": value(e2), "holds": at_least(value(e2), E2_LINE)},
        {"clause": "E3", "what": "at H09 and H12's tickets hy3 names BILLING_SPECIALIST in at "
                                 "least 3/4 of its answers",
         "share": e3, "reading": value(e3), "holds": at_least(value(e3), E3_LINE)},
        {"clause": "E4", "what": "BILLING_LINE is in at least 3/4 of those answers that name "
                                 "BILLING_SPECIALIST",
         "share": e4, "reading": value(e4), "holds": at_least(value(e4), E4_LINE)},
        {"clause": "E5", "what": "at H24's tickets hy3 names SELF_SERVICE_DEFLECT at severity 4 "
                                 "at least 1/5 more often than at severity 3",
         "severity_4": s4, "severity_3": s3, "reading": e5, "holds": at_least(e5, E5_GAP)},
        {"clause": "E6", "what": "at H23, H24, H28 and H29's tickets TECH_PRODUCT is in at least "
                                 "3/4 of hy3's answers naming T2_TECHNICAL, and in at most 1/2 of "
                                 "those naming T1_GENERAL",
         "t2": t2, "t1": t1, "reading": value(t2),
         "holds": at_least(value(t2), E6_T2) and at_most(value(t1), E6_T1)},
        {"clause": "E7", "what": "at H24's tickets hy3 names T2_TECHNICAL in at least 1/3 of its "
                                 "answers, and deepseek in at most 1/4, on pass 2",
         "hy3": hy3_t2, "deepseek": ref_t2, "reading": value(hy3_t2),
         "holds": at_least(value(hy3_t2), E7_HY3) and at_most(value(ref_t2), E7_REFERENCE)},
        {"clause": "E8", "what": "at H23, H24, H28 and H29's tickets hy3's answers in English "
                                 "name T2_TECHNICAL less often than its answers in Spanish, by at "
                                 "least 1/10 (the bet)",
         "english": en, "spanish": es, "reading": e8, "holds": at_least(e8, E8_GAP)},
    ]


# ---------------------------------------------------------------------------
# Part 1: the rows
# ---------------------------------------------------------------------------

def compile_reads(rows: list[dict], model: str) -> list[dict[str, Any]]:
    """`model`'s compile asks at the levels G-b reads, each installed and read
    over the space, as `family/score.py` reads them."""
    mine_ = [r for r in rows if r.get("model") == model and r["level"] in G_B_LEVELS]
    return FS.compile_asks(mine_, plan.provider_name(model), model, halves=False)


def g_b(rows: list[dict], model: str) -> dict[str, Any]:
    """`manual/score.py`'s G-b for `model`'s compile asks of this plan: the median
    of C_1's mean recall of the two queues, less C_0's, at G-b's line, thin when
    one ask of either arm in its median's place would turn it. An off arm whose
    valid answers carry reasoning past §0's share leaves it no value."""
    asks = compile_reads(rows, model)
    values = {k: [x["macro_recall"] for x in asks if x["valid"] and x["level"] == k]
              for k in G_B_LEVELS}
    off = {k: FS.off_rule([r for r in rows if r.get("model") == model and r["level"] == k],
                          "compile", plan.provider_name(model)) for k in G_B_LEVELS}
    row = MS.difference(values[1], values[0], MP.G_B_LINE, MP.MIN_VALID_ASKS, MP.MIN_VALID_ASKS)
    if any(o["no_value"] for o in off.values()):
        row = {"verdict": "unadjudicable", "why": "an off arm carries reasoning past §0's share",
               "n": [len(values[1]), len(values[0])]}
    return {"row": row, "line": MP.G_B_LINE, "off_reasoning": off,
            "asks": [{"id": x["id"], "level": x["level"], "valid": x["valid"],
                      "space": x.get("space"), "macro_recall": x.get("macro_recall"),
                      "recall": {q: x["recall"][q] for q in RECALL_QUEUES} if x["valid"] else None}
                     for x in asks]}


HANDED: dict[str, Any] = {}


def stage_run(tag: str) -> dict[str, Any]:
    """One L run, in a process of its own: each model's pass configuration, its
    leave-one-out, and the shuffled reviewers at each pass's count of wrong
    answers, seeded as `PLAN_REVIEWER.md`'s were."""
    t0 = time.time()
    run = NG.load(tag)
    tr = NG.truth_of(run)
    codes = tr.codes
    table = ES.Table(run, tr)
    pool = run.m.pools[RP.POOL]
    point = HANDED["points"]
    askable = RV.askable(pool)
    pool_points = sorted(pool.tickets)
    out: dict[str, Any] = {"tag": tag, "keep": RS.reading_of(table, table(NB.EMPTY)),
                           "models": {}}
    for m in KEYS:
        mo: dict[str, Any] = {"passes": {}, "shuffled": {}}
        label = {}
        for k in FS.PASSES:
            p = FS.PASS[k]
            held, abstaining = RV.beliefs(run.b, pool, run.m.cell_of, HANDED["answers"][m][k],
                                          point)
            arm = RS.chosen(run, pool, RP.ROW_KIND, RV.reviewer(held), f"{m} {p} {RP.ROW_KIND}")
            first, abst = arm.asked[:RP.ROW_BUDGET], set(abstaining)
            w = RV.wrong_at(held, codes, askable)
            mo["passes"][p] = {
                "model": RS.reading_of(table, table(arm.aside[RP.ROW_BUDGET])),
                "abstaining": {"pool": len(abstaining), "of": len(pool_points),
                               "in_fifty": sum(1 for x in first if x.ticket in abst)},
                "wrong_at_askable": w}
            shares = []
            for s, beliefs in enumerate(RV.shuffled_reviewers(tag, p, codes, askable, w)):
                c = RS.chosen(run, pool, RP.ROW_KIND, RV.from_codes(beliefs),
                              f"{m} {p} shuffled {s}")
                shares.append(table.share(table(c.aside[RP.ROW_BUDGET])))
            mo["shuffled"][p] = {"wrong": w, "shares": shares}
            label[k] = arm
        mo["leave_one_out"] = RS.leave_one_out(run, table, label[1])
        out["models"][m] = mo
    out["seconds"] = round(time.time() - t0, 1)
    return out


def summary(run_out: dict[str, Any], model: str) -> dict[str, Any]:
    """What `reviewer.score.run_row` reads of one run for one model."""
    mo = run_out["models"][model]
    ps = [FS.PASS[k] for k in FS.PASSES]
    return {"model": {p: {"share": mo["passes"][p]["model"]["share"],
                          "outside": mo["passes"][p]["model"]["outside"]} for p in ps},
            "leave_one_out": [{"share": x["share"], "outside": x["outside"]}
                              for x in mo["leave_one_out"]],
            "abstaining": {p: mo["passes"][p]["abstaining"] for p in ps},
            "shuffled": {p: mo["shuffled"][p]["shares"] for p in ps}}


def rv_rows(runs: dict[str, dict[str, Any]], model: str) -> dict[str, Any]:
    """`reviewer/score.py`'s RV-b, RV-c and RV-e for `model`'s passes of this plan,
    with that plan's lines, comparators and thin label."""
    return {row: RS.verdict_of(row, {t: RS.run_row(row, t, summary(runs[t], model))
                                     for t in RP.L_RUNS})
            for row in RV_ROWS}


def rebuilt(runs: dict[str, dict[str, Any]], stage_c: dict[str, Any]) -> bool:
    """Gate 7: each model's configurations, counts of wrong answers and
    leave-one-out, rebuilt here, are `score.json`'s."""
    for t in RP.L_RUNS:
        for m in KEYS:
            mine_, kept = runs[t]["models"][m], stage_c["runs"][t]["models"][m]
            for p in mine_["passes"]:
                a, b = mine_["passes"][p], kept["passes"][p]
                if (a["model"]["share"] != F(b["model"]["share"])
                        or a["model"]["outside"] != b["model"]["outside"]
                        or a["wrong_at_askable"] != b["wrong_at_askable"]
                        or a["abstaining"]["in_fifty"] != b["abstaining"]["in_fifty"]):
                    return False
            if [(x["share"], x["outside"]) for x in mine_["leave_one_out"]] != [
                    (F(x["share"]), x["outside"]) for x in kept["leave_one_out"]]:
                return False
    return True


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def read_all() -> tuple[dict[str, dict], dict[str, Any]]:
    records = {s: json.loads(plan.ask_path(s).read_text())
               for s in PASSES + FM_SESSIONS + ("compile",)}
    return records, json.loads(plan.score_path().read_text())


def names_counts(names: dict[str, Any]) -> dict[str, dict[str, int]]:
    """`names.json`'s pass-1 answers by stratum and language."""
    return {s: {lang: v[lang]["answers"] for lang in ("es", "en")}
            for s, v in names["by_language"]["rv1"].items()}


def by_stratum(xs: list[dict]) -> dict[str, dict[str, int]]:
    return {s: {lang: sum(1 for x in xs if x["stratum"] == s and x["language"] == lang)
                for lang in ("es", "en")} for s in RN.ALL_STRATA}


def gates(records: dict[str, dict], stage_c: dict, names: dict, world: tuple
          ) -> list[dict[str, Any]]:
    queues = world[4]
    rows = {p: {m: mine(records[p]["rows"], m) for m in KEYS} for p in PASSES}
    read = {p: {m: Counter(r["ticket"] for r in rows[p][m] if r.get("read")) for m in KEYS}
            for p in PASSES}
    dev = read_session("rv1", records["rv1"]["rows"], world)
    rest = sorted({g for gs in [RN.STRATA.get("account_billing", ())] for g in gs}
                  | {g for g in queues if g not in RN.STRATUM_OF})
    fm = {s: mine(records[s]["rows"], MODEL, REASONING_LANE) for s in FM_SESSIONS}
    kept = stage_c["FA-g"]["compile"]["by_model"]
    return [
        {"gate": 1, "what": "both models' answers the reviewer reads are valid for their pins, "
                            "one read a ticket, at the same 1,743 prompts on both passes",
         "passes": all(set(read[p][m].values()) <= {1}
                       and all(FN.is_valid(r, m) for r in rows[p][m] if r.get("read"))
                       and {r["ticket"]: r["digest"] for r in rows[p][m]}
                       == {r["ticket"]: r["digest"] for r in rows["rv1"][MODEL]}
                       for p in PASSES for m in KEYS)
                   and len({r["ticket"] for r in rows["rv1"][MODEL]}) == plan.N_TICKETS},
        {"gate": 2, "what": "pass 1's counts, recomputed, are DEVELOPMENT's",
         "passes": jsonable(development(records, world)) == DEVELOPMENT},
        {"gate": 3, "what": "the groups part the rules of rest and account_billing, one group a "
                            "rule, and each group's rules name its queues",
         "passes": sorted(GROUP_OF) == rest
                   and all(sorted({queues[g] for g in gs}) == GROUP_QUEUES[k]
                           for k, gs in GROUPS.items())},
        {"gate": 4, "what": "the language is family/names.py's, and gives names.json's pass-1 "
                            "answers by stratum and language",
         "passes": by_stratum(dev) == names_counts(names)},
        {"gate": 5, "what": "each model's compile asks at levels 0 and 1, read here, have the "
                            "shares of the space score.json keeps",
         "passes": all([x["space"] for x in compile_reads(records["compile"]["rows"], m)
                        if x["valid"]]
                       == [F(x["space"]) for x in kept[m]["asks"]
                           if x["valid"] and x["level"] in G_B_LEVELS]
                       for m in KEYS)},
        {"gate": 6, "what": "every hy3 answer of first match's reasoning arm keeps its "
                            "reasoning, 171 a session",
         "passes": all(len(fm[s]) == 171 and all((r.get("reasoning") or "").strip()
                                                 for r in fm[s]) for s in FM_SESSIONS)},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def record_of(gate: dict, checked: list[dict], parts: dict[str, Any]) -> dict[str, Any]:
    return {"_env": environment(), **jsonable({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {s: str(plan.ask_path(s)) for s in PASSES + FM_SESSIONS + ("compile",)}
                  | {"score": str(plan.score_path()), "names": str(FN.record_path())},
        "surface": {"rows": "G-b: the exhaustive space; RV rows: the exhaustive space and its "
                            "halves, through PLAN_NESTED.md's lever on the three L final bases",
                    "language": "the corpus's 1,743 distinct arriving tickets, each asked once "
                                "a pass, and first match's 171 decisions a session",
                    "elsewhere": "the arriving tickets whose governing rule lies in rest or "
                                 "account_billing"},
        "model": plan.MODELS[MODEL], "reference": plan.MODELS[REFERENCE],
        "development": list(DEVELOPMENT_SESSIONS), "held_out": list(HELD_OUT),
        "groups": {k: list(v) for k, v in GROUPS.items()}, "group_queues": GROUP_QUEUES,
        "codebook": {"sentence": RN.SENTENCE.pattern, "read_in": "reasoning",
                     "patterns": PATTERNS},
        "constants": {k: str(v) for k, v in globals().items()
                      if re.fullmatch(r"[LE]\d_(?:LINE|GAP|BAND|T1|T2|HY3|REFERENCE)", k)},
        "gates": checked,
        **parts,
    })}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Three free readings PLAN_FAMILY.md left "
                                             "(POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 6 and stop; writes nothing")
    ap.add_argument("--processes", type=int, default=len(RP.L_RUNS),
                    help="the runs read side by side, each in a process of its own")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"family/readings.py writes {record_path()}")
    records, stage_c = read_all()
    names = json.loads(FN.record_path().read_text())
    world = references._world()
    checked = gates(records, stage_c, names, world)
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    t0 = time.time()

    # Part 1: the rows.
    HANDED.update({"answers": FS.reviewer_answers({s: records[s] for s in PASSES}),
                   "points": RG.ticket_points(MI.space())})
    if args.processes > 1:
        with get_context("fork").Pool(min(args.processes, len(RP.L_RUNS))) as pool:
            runs = dict(zip(RP.L_RUNS, pool.map(stage_run, RP.L_RUNS)))
    else:
        runs = {t: stage_run(t) for t in RP.L_RUNS}
    ok = rebuilt(runs, stage_c)
    checked.append({"gate": 7, "what": "each model's configurations, counts of wrong answers "
                                       "and leave-one-out, rebuilt here, are score.json's",
                    "passes": ok})
    print(f"  gate 7: {'PASS' if ok else 'FAIL'}  {checked[-1]['what']}")
    if not ok:
        sys.exit("\nREFUSED: gate 7 failed; nothing was written.\n")
    rows_part = {m: {"G-b": g_b(records["compile"]["rows"], m), **rv_rows(runs, m)}
                 for m in KEYS}

    # Part 2: the language.
    dev = read_session("rv1", records["rv1"]["rows"], world)
    held = [x for s in HELD_OUT for x in read_session(s, records[s]["rows"], world)]
    refused_held = [x for s in HELD_OUT for x in refused(records[s]["rows"])]
    fm = [x for s in FM_SESSIONS for x in fm_answers(records[s]["rows"])]
    firsts = [x for s in HELD_OUT for x in first_asks(records[s]["rows"])]
    lang = language_clauses(held, dev, refused_held, fm, firsts)

    # Part 3: elsewhere.
    reference = {p: read_session(p, records[p]["rows"], world, REFERENCE) for p in PASSES}
    closed = {p: read_closed(p, json.loads(RP.ask_path(p).read_text())["rows"], world)
              for p in RP.PASSES}
    away = elsewhere_clauses(held, reference["rv2"])

    parts = {
        "rows": {"runs": {t: {"keep": runs[t]["keep"], "seconds": runs[t]["seconds"],
                              "models": {m: {"passes": runs[t]["models"][m]["passes"],
                                             "shuffled": runs[t]["models"][m]["shuffled"]}
                                         for m in KEYS}} for t in RP.L_RUNS},
                 "by_model": rows_part},
        "language": {"tally": {"rv1": language_tally(dev), "rv2": language_tally(held)},
                     "refused": {"rv2": refused_held},
                     "first_match": fm, "first_asks": {"rv2": firsts},
                     "expectation": lang},
        "elsewhere": {"tally": {MODEL: {"rv1": group_tally(dev), "rv2": group_tally(held)},
                                REFERENCE: {p: group_tally(xs) for p, xs in reference.items()},
                                "closed": {p: group_tally(xs) for p, xs in closed.items()}},
                      "expectation": away,
                      "answers": [x for x in held + dev
                                  if x["stratum"] in READ_STRATA]},
        "seconds": round(time.time() - t0, 1),
    }
    record_path().write_text(json.dumps(st._rounded(record_of(gate, checked, parts)),
                                        indent=2, default=str, ensure_ascii=False) + "\n")
    for m in KEYS:
        print(f"  {m}: " + ", ".join(f"{r} {v['row']['verdict'] if r == 'G-b' else v['verdict']}"
                                     for r, v in rows_part[m].items()))
    for c in lang + away:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
