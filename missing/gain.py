"""
WHETHER THE GAIN IN THE FUNCTION IS THE RULE OVER THE SPACE'S OR THE DRAWS'.
`MS-c` held, thinly. v1m's median base decides 0.0126 more of the space than
v1n's, and the runs of both arms straddle the line: v1m r2's 0.9679 in place of
v1m's median reads −0.0025, and v1n r1's 0.9847 in place of v1n's −0.0018. Pair
by pair v1m's base decided more under all three draws, by 900, 2,200 and 1,688
points. The gap rests on regions one arm lost and the other kept: v1n r2's 4,200
points of `ONCALL_ESCALATION` under `H04` and v1n r3's 3,200 of
`SECURITY_INCIDENT` under `H01`, against v1m's 1,100, 480 and 640 of
`T3_ENGINEERING` under `H06` (`FINDINGS_MISSING.md`, *What the verdicts say*).
That record's *What Stage C does not settle*, item 2, and `IDEAS.md`, *What
`PLAN_MISSING.md` opens*, ask whether that gain is the rule over the space's or
the draws'. Asked for by Sergi on 2026-12-06, after he was told what the project
leaves open. Free on the records. POST-RUN.

Run `k` of either arm reads `PLAN_CHANNEL.md`'s draws of c r`k`, so v1n r`k` and
v1m r`k` are a pair. They meet the same arrivals under the same draws, and their
first calls are sent the same messages everywhere but at an impasse: there v1n's
carried the impasse notice, `PLAN_CAUSE.md`'s arm `i`'s paragraph, and v1m's
that paragraph and the sentence, `PLAN_DEFAULT.md`'s arm `n`'s. Every run's first
two cases are impasses, so every pair is sent different messages at its first
call. v1m r1 and r2 wrote the catch-all's region over the whole space at case 1,
and v1m r3 at case 50; after that every ticket met v1m's base as a decision, and
a wrong one escalated only where the channel reported it, with v2b's paragraph.

--------------------------------------------------------------------------
THE GAP
--------------------------------------------------------------------------
**The material** is the six runs, `results_missing/loop_{v1m,v1n}_r{1,2,3}.json`,
and Stage C's `score.json`, which the gates hold the reading to. Every figure
reads the exhaustive space of 134,400 points but the tickets, which are the
corpus's.

- **A base decides a point right** where the rules of the point's true queue are
  the only ones undefeated on it (`manual/instrument.py`'s `right_mask`).
- **The gain** under run `k`'s draws is the points v1m r`k`'s final base decides
  right and v1n r`k`'s does not. **The loss** is the converse. The gain less the
  loss, over 134,400, is the pair's difference in `space(B)`, Stage C's.
- **Each point of the gain is read in v1n r`k` by the way it is lost there**, by
  `channel/lost.py`'s `ways` for its true queue: an impasse, a conflict,
  unwritten, or outranked, by an edge or by containment. The loss is read in
  v1m r`k` the same way.
- **A part** is the points a listed rule governs: its region less every earlier
  rule's (`placement/cost.py`'s `governed_masks`).

--------------------------------------------------------------------------
WHAT PARTED THE TWO RUNS
--------------------------------------------------------------------------
**A point's holders** are the rules of its true queue undefeated on it in the
run that decides it right. **Its takers** are the rules of other queues
undefeated on it in the run that does not.

**Which of them part the runs depends on how the losing run loses the point.**
- **At an impasse or unwritten**, no rule of the point's queue matches it in the
  losing run, and what parted the runs is what the winning run holds there: its
  holders alone. A taker there only fills the place.
- **In a conflict or outranked**, a rule of the point's queue matches it in the
  losing run and stands beside a rule of another queue, or below one: its
  holders and its takers.

`reported/gain.py` read the holders and the takers on every point. The record
reports that reading beside this one, for no clause.

**Each holder and each taker is classed by its birth, against the other run at
its ticket.** Every rule of a base was born of its escalation's first-call draft,
its queue and its region (gate 1).
- **one run alone**: the other run did not escalate the ticket;
- **drawn alike**: the other run escalated it, and its first call drew a draft of
  the same queue whose region holds every point the rule stands on here, whatever
  the two first calls were sent. The draft did not part the runs there;
- **drawn**: the two first calls were sent the same messages and drew otherwise;
- **the sentence**: both met an impasse, so v1m's first call carried the sentence
  and v1n's did not, and they drew otherwise;
- **another cause**: one met an impasse and the other did not, so the two first
  calls were sent different messages, and they drew otherwise.

--------------------------------------------------------------------------
THE ROOTS
--------------------------------------------------------------------------
**A parting birth has roots**: what, followed back through the two bases, first
made the runs differ where the birth stands. Each class leads:
- **to the rule over the space**, a rule whose region is the whole space, when
  the birth is one, or when the other run's draft at its ticket is one;
- **drawn**: to itself, *drawn*: the same prompt drew two drafts;
- **the sentence**: to itself, *the sentence*, but where the other run's draft is
  the rule over the space;
- **one run alone**: to what decided the ticket in the other run, every rule
  undefeated on its point when the case arrived, each classed against the first
  run on that point and followed back in turn;
- **another cause**: to what matched the ticket in the run that met no impasse
  there, every rule undefeated on its point when the case arrived, each classed
  against the run that met the impasse and followed back in turn;
- **drawn alike**: to what the other run did with its draft.
  - **If it was born**, the runs part after the first call, in sides, edges and
    the rules around it: *downstream*.
  - **If its round left it unplaced**, to the rules the round left without a
    side, each classed against the first run and followed back in turn.
  - **Any other verdict** is downstream.

A step that finds nothing to follow is *unresolved*. Where another cause or a
draw's draft is the rule over the space, the root is both.

**What decided or matched a case** is read off a replay of the run's births and
edges in the record's order, as `edges/rebuild.py` replays them, keeping every
rule undefeated on the case's point when it arrived. Gate 3 holds the replay to
every row of the record. Every step leads to rules born before the ticket it
leaves, so a chain ends.

**A point's roots** are the roots of its parting births.
- **A point is the rule over the space's** when that is its only root, and
  likewise for each root; **mixed** when it has more than one.
- **The rule over the space is among a point's roots** when one of them is, and
  likewise for each root.

**This reads causes by births alone.** A step reads what decided or matched one
ticket, not every way the two bases differ there, and a downstream root says
only that the runs drew the same draft and parted after it.

--------------------------------------------------------------------------
THE PROMPTS' DRAWS
--------------------------------------------------------------------------
**A prompt** is a first call's messages, byte for byte. **A draw** is one answer
to one prompt: an escalation's first call in a loop, or one ask. Every draw
pooled here was asked under `PLAN_MISSING.md`'s request: the model,
temperature 0, reasoning at high effort, 16,000 tokens, and DeepInfra's fp8
endpoint with no fallback. The records that hold draws of the three texts the six
runs sent at a first call:
- **`v`, v2b's paragraph at a ticket**: the first calls of `PLAN_PLACEMENT.md`'s
  smoke run, bridge (its DeepInfra half) and six runs; of `PLAN_WHOLE.md`'s smoke
  run and v1c runs; of `PLAN_IMPASSE.md`'s smoke run and six runs away from v1n's
  impasses; of `PLAN_REPORTED.md`'s smoke run and six runs away from v1r's
  reported errors; and of this plan's smoke run and six runs away from their
  impasses. And arm `v` of the sessions of `PLAN_HALVES.md`, `PLAN_CAUSE.md` and
  `PLAN_DECIDED.md`;
- **`i`, the impasse notice at a ticket**: arm `i` of `PLAN_CAUSE.md`'s and
  `PLAN_DEFAULT.md`'s sessions, and v1n's first calls at its impasses, in
  `PLAN_IMPASSE.md`'s smoke run and runs and in this plan's runs;
- **`n`, the notice and the sentence at a ticket**: arm `n` of
  `PLAN_DEFAULT.md`'s sessions, and v1m's first calls at its impasses, in this
  plan's smoke run and runs.

**Left out**, as `impasse/draws.py` leaves them: an answer that failed, that is
not an object, or that another provider served; and an answer kept after a retry
for a failed parse. v1d's first calls, v1r's at its reported errors and the
asks' other arms sent other texts.

**Two windows.** `default/day.py` found that the impasse notice drew otherwise in
December than in late November, by the day and not by the draw. Every pool is
counted whole and, beside it, over its December draws alone: those of
`PLAN_DEFAULT.md`'s sessions and of this plan's runs and smoke run.

**What is read of the draws:**
- **at the rule over the space's ticket**, in each pair, the draws of the v1m
  run's prompt there and of the v1n run's, if it escalated the ticket: how many,
  how many over the space, how many of the right queue, and how many whole;
- **at every parting birth drawn or of the sentence** that stands on at least a
  tenth of its pair's gain or loss, the draws of each run's prompt at its ticket:
  how many; how many of its queue holding every point it stands on; how many
  drew its draft, and how many the other run's.

A draw's class is Stage C's (`whole/paragraph.py`'s `classed`), a draft whose
operator the DSL refuses classed *no rule*, as `default/score.py` classes it.

--------------------------------------------------------------------------
THE PARTS' OWN TICKETS
--------------------------------------------------------------------------
For every pair and every part holding at least a tenth of the pair's gain or of
its loss, and for `H04` under run 2's draws, `H01` under run 3's and `H06` under
every pair's: every first call each run sent at a ticket the part's rule governs,
with its cause, its text, Stage C's class, its verdict, and its prompt's
**pool**, every draw of its bytes.

**A pool's share whole** is, of its right-queue draws, the share whole by Stage
C's class: the draft names the governing rule's queue and its region holds the
part. **A run's mean share whole at a part** is the mean over its first calls at
the part's tickets of their pools' shares, each first call weighed alike, a pool
with no right-queue draw left out.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. **The bases are the runs'.** Every run's final base, replayed, decides
     Stage C's `space(B)`. Every rule of it was born at an escalation of the run
     whose first call drafted its queue and its region.
  2. **The gap is Stage C's.** In every pair the gain less the loss is the pair's
     difference in `space(B)` times 134,400, and in every run the ways partition
     every queue's points.
  3. **The replay is the run.** At every case of every run, the replay's outcome
     is the row's, and on a decision its winner is the row's.
  4. **The messages.**
     - **Each run sent the notice where its record says.** Each run's
       `notice_at` is its impasse escalations, its texts and fingerprint are
       its protocol's, and at every impasse both runs of a pair met, their
       first calls differ by the sentence alone (`missing/protocol.py`'s
       `apart_by_the_sentence`).
     - **Each text's bytes are one wherever it was sent.** `v`'s are one under
       every builder that sent them, at every ticket pooled. `i`'s are one under
       `impasse/protocol.py` and this plan's. Every ask of `v`, `i` and `n` is
       its text's bytes.
     - **The asks and the bridge.** Every ask's digest is its builder's, and the
       bridge's digests are `v`'s.
  5. **The request and the provider.** Every record pooled kept
     `PLAN_MISSING.md`'s request, no answer pooled was served by another
     provider, and every first call of the six runs is its escalation's round 0,
     asked once.
  6. **The classes are the records'.** The six runs' first-call classes are
     Stage C's, case by case.
  7. **The rule over the space.** Each v1m run holds exactly one rule whose
     region is the whole space, born at an impasse whose first call carried the
     sentence, and no v1n run holds one.

It refuses to write if any gate fails, and while the plan is unsigned, like
every writer of the package. `--dry-run` runs the gates, prints pass or fail
alone, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
  P1. **`H04`'s gain is the rule over the space's.** Under run 2's draws, the
      rule over the space is among the roots on at least half of the gain's
      points in `H04`'s part.
  P2. **`H01`'s gain is the draws'.** Under run 3's draws, *drawn* is among the
      roots on at least half of the gain's points in `H01`'s part.
  P3. **`H06`'s loss is the draws'.** Summed over the three pairs, *drawn* is
      among the roots on at least half of the loss's points in `H06`'s part.
  P4. **The rule over the space carries more of the net than the draws.**
      Summed over the three pairs, the gain's points with the rule over the
      space among their roots, less the loss's, exceed the gain's points with
      *drawn* among their roots, less the loss's.
  P5. **At `H06`'s tickets `v` cuts.** Under each pair's draws, v1m's mean share
      whole at `H06`'s tickets is below 1/2.

A share or a mean over nothing has no value, and a clause that reads one fails.

**The drafter's account.**
- **P5, trusted most.** Every ticket of `H06` that escalated under v1m, 2, 4 and
  1 by run, was a reported error, so its first call carried v2b's paragraph, and
  every right-queue first call there cut the region (`FINDINGS_MISSING.md`).
  Those draws stand in the pools. `PLAN_HALVES.md` found that the first call told
  the base is hidden cuts (`HV-c` refuted, `HV-d` holds). The drafter expects the
  pools at those tickets to cut more often than not.
- **P1.** Under run 2's draws both runs met `H04`'s tickets 954 and 1951 as
  reported errors, and both sent v2b's paragraph. v1n r2 drew the region whole at
  both, and its round left both unplaced; v1m r2 drew a cut at 954 and the region
  whole at 1951, both born. So at both tickets v1n drew a draft holding every
  point v1m's holders stand on, and the reading follows the rule each round left
  without a side. A whole draft of `H04` crosses rules of other queues that meet
  severity 1 at the enterprise tier: billing, api, dashboard, integrations, the
  account managers. v1n r2 met twelve impasses, at cases 0 to 106; v1m r2 met
  two, cases 0 and 1, and every later ticket through its rule over the space. The
  drafter expects the rule left without a side to be one born at a later
  impasse of v1n's, which v1m met through its rule over the space. It may instead
  be the rule of case 0, whose ticket both runs met at an impasse.
- **P4** follows P1, which is 4,200 points of pair 2's gain. The drafter expects
  `H01`'s and `H06`'s draws to cancel in large part, 3,200 points against 2,220.
  And it expects `H08`'s, v1n r1's 840 and v1n r3's 768, to lead to the rule over
  the space: both v1n runs met `H08`'s case 658 at an impasse, which v1m met
  through it.
- **P2.** Under run 3's draws neither run met an impasse at `H01`'s first ticket,
  case 44, and the channel reports it. Both first calls there carried v2b's
  paragraph: v1m's wrote another part of the region, and v1n's cut it by two.
  Neither run drafted the region whole, v1m r3's base lost none of it, and v1n
  r3's 3,200 points. The drafter expects the two to part where the same prompts
  drew otherwise.
- **P3, the bet.** No impasse of either arm falls at a ticket of `H06`: its
  first, 513, comes after case 50, and FINDINGS lists none there. So every first
  call at `H06`'s tickets carried v2b's paragraph, in both arms, and v1n kept the
  region whole in every run. The drafter expects v1n's whole draft to have been
  drawn where v1m's first call, sent the same messages, cut. It fails if v1n drew
  it at a ticket v1m did not escalate, where the step leads to what decided the
  ticket in v1m. Three runs drawing the rarer draft is itself unlikely, which is
  why the drafter trusts this clause least.

**What the drafter had seen**:
- `FINDINGS_MISSING.md` whole, and the items `STATUS.md` and `IDEAS.md` carry
  on `PLAN_MISSING.md`, `PLAN_DEFAULT.md`, `PLAN_IMPASSE.md`, `PLAN_REPORTED.md`
  and `PLAN_CAUSE.md`; and `FINDINGS_REPORTED.md`'s section on `reported/gain.py`;
- the code of `reported/gain.py` whole, of `channel/lost.py`'s `ways` and
  `partitions`, of `edges/rebuild.py`'s replay, of `rung2/engine2.py`'s `decide`,
  of `placement/protocol.py`'s `propose_v1c` and of `missing/protocol.py`.
  Also `missing/references.py`'s pools and `classable`, `missing/plan.py`'s
  names, `missing/score.py`'s record of a run, `impasse/draws.py`'s loaders and
  `left_out`, `default/day.py`'s docstring, `placement/oncall.py`'s `draft_ext`,
  `manual/texts/rules.txt`, and the helpers this module calls;
- the field names of a loop record, read in this plan's `loop_smoke.json`, with
  its escalations' verdicts and its one unplaced round. Also the rows of a
  conflict, an error and an impasse in `PLAN_IMPASSE.md`'s v1c r1, and the keys
  of `score.json`'s run records;
- the corpus. Which tickets `H01`, `H03` to `H06`, `H08`, `H13`, `H14`, `H28` and
  `H29` govern, and the governing rule of the impasse tickets FINDINGS lists and
  of tickets 44, 58, 155, 181, 257, 513, 658, 710, 941 and 1432. And which
  tickets of `H01`, `H04`, `H06` and `H08` `PLAN_CHANNEL.md`'s draws report under
  each run's draws.

**What the drafter had not seen**: any rule, edge, escalation, row, decision or
call of the six runs beyond what `FINDINGS_MISSING.md` tables; any draw of any
record beyond what that record and the docstrings quote; `score.json`'s values
beyond what FINDINGS tables; and `results_missing/gain.json`, which did not
exist.

The dry run ran before the expectation was committed, and printed pass or fail
alone.

--------------------------------------------------------------------------
ADDED AFTER THE FIRST RUN: WHERE A ROUND PARTED THE RUNS
--------------------------------------------------------------------------
The first run found all five clauses holding. Under run 2's draws the rule over
the space was among the roots of every point of `H04`'s gain, and so were
*drawn* and *downstream*. Read after the run, both of v1n r2's first calls at
`H04`'s tickets, 954 and 1951, drew a draft holding every point v1m r2's births
there stand on, and its rounds left both unplaced. Those rounds had listed 19
and 21 rules, and their answers declared a side against 2 of them and 1. The
step to the rules a round left without a side gathered the roots of 17 rules and
20. v1m r2's rounds at the same tickets listed 18 rules and 19, and their
answers placed every one. So this part reads:
- **both rounds wherever a chain met a draft left unplaced**: at every ticket
  where a parting birth's chain meets a birth drawn alike whose other run's
  round left the draft unplaced, each run's escalation and round there. It reads
  the rules each round listed, those its answer placed, declaring the draft
  beats them or loses to them, and those it left without a side. It also reads
  which of the listed rules the ticket matches, and the parting births whose
  chains meet the ticket, with their points;
- **every pair's gain and loss recounted with the round downstream**: such a
  birth leads to *downstream*, as a birth drawn alike and born there does, and
  not to the rules the round left without a side. It reads each side's points
  by root, its parts by root, the births whose roots the recount changes, and
  the nets summed over the pairs.

It was written after the five clauses above had been read. It carries no
expectation and moves no clause.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Asked for by Sergi on 2026-12-06, after Stage C. The expectation
above was written and committed before the reading ran. Not a signed row, not on
`STATUS.md`'s scoreboard, not a calibration event. Zero API calls.

Usage:  python3 -m missing.gain --dry-run   # gates 1 to 7; writes nothing
        PYTHONHASHSEED=0 python3 -m missing.gain
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any

from harness.provenance import describe, environment
from rung2.engine2 import PriorityEngine

from blind import rows as brows
from channel import lost as L
from default import plan as default_plan
from default import prompts as DFP
from edges import rebuild as erb
from fidelity.replay import rule_from
from impasse import draws as ID
from impasse import notice as NO
from impasse import protocol as im_protocol
from manual import instrument as MI
from placement import cost as PC
from placement import oncall as PO
from placement import plan as pl_plan
from reasoned_loop import governed as gv
from reasoned_loop import protocol as LP
from reported import gain as RG
from reuse import structure as st
from whole import paragraph as WP

from . import plan, protocol
from . import references as R

F = Fraction
V, I, N = "v", "i", "n"        # v2b's paragraph; the impasse notice; the notice and the sentence
TEXTS = (V, I, N)
AT_AN_IMPASSE = (I, N)
LOOP, ASK, BRIDGE = RG.LOOP, RG.ASK, RG.BRIDGE
WHOLE = NO.WHOLE
NO_RULE = R.NO_RULE
TOTAL = 134_400
PAIRS = (1, 2, 3)
BORN, UNPLACED = L.BORN, "sin_situar"
ACTION, CONFLICT = "ACTION", "CONFLICT"

# The draws' two windows (`default/day.py`): December's records, and every earlier one.
EARLIER, DECEMBER = "before_december", "december"
DECEMBER_PLANS = ("default", "missing")

# A birth, against the other run of its pair, at its ticket.
ALONE, ALIKE, DRAWN, SENTENCE, CAUSE = (
    "one_run_alone", "drawn_alike", "drawn", "the_sentence", "another_cause")
BIRTH_CLASSES = (ALONE, ALIKE, DRAWN, SENTENCE, CAUSE)

# A root.
SPACE, R_DRAWN, R_SENTENCE, DOWNSTREAM, UNRESOLVED = (
    "the_rule_over_the_space", "drawn", "the_sentence", "downstream", "unresolved")
ROOTS = (SPACE, R_DRAWN, R_SENTENCE, DOWNSTREAM, UNRESOLVED)
MIXED = "mixed"

HOLDER, TAKER = RG.HOLDER, RG.TAKER
# How the losing run loses a point, and whose births are read there.
HOLDERS_ONLY = ("impasse", "unwritten")
HOLDERS_AND_TAKERS = ("conflict", "by_edge", "by_containment")
WAYS = HOLDERS_ONLY + HOLDERS_AND_TAKERS

# The expectation's lines, and the share a part or a birth needs to be read.
HALF = F(1, 2)
PART_SHARE = F(1, 10)
TRACE_SHARE = F(1, 10)
TRACE_DEPTH = 8
P1_RUN, P1_PART = 2, "H04"
P2_RUN, P2_PART = 3, "H01"
P3_PART = "H06"
P5_PART = "H06"
NAMED_PARTS = {1: (P3_PART,), 2: (P1_PART, P3_PART), 3: (P2_PART, P3_PART)}

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-06, after Stage C. The expectation in the "
    "module's docstring was written and committed before the reading ran. Not a signed row; "
    "no verdict moves.")
ADDED = (
    "Added after the first run, after its five clauses were read: both runs' rounds wherever a "
    "parting birth's chain met a draft left unplaced, and every pair's gain and loss recounted "
    "with such a round downstream. No expectation; no clause moves.")

jsonable = NO.jsonable
load = RG.load
ratio = RG.ratio
private = RG.private
by_part = RG.by_part
dumped = RG.dumped


def record_path() -> Path:
    return plan.OUT / "gain.json"


def world() -> tuple:
    return R._world()


def point_of(ticket: int) -> int:
    return gv.point_of(MI.corpus()[ticket], MI.space())


# ---------------------------------------------------------------------------
# The prompts
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def _messages(text: str, ticket: int) -> str:
    if text == V:
        return dumped(RG.v_messages(ticket))
    case = MI.corpus()[ticket]
    return dumped(protocol.messages_for(case, impasse=True, sentence=text == N))


def messages(text: str, ticket: int) -> list[dict[str, str]]:
    """A first call's messages: v1c's under `v`; under `i` v1n's at an impasse;
    under `n` v1m's at an impasse."""
    return json.loads(_messages(text, ticket))


@lru_cache(maxsize=None)
def text_digest(text: str, ticket: int) -> str:
    return hashlib.sha256(_messages(text, ticket).encode()).hexdigest()[:16]


def sent_at(rec: dict) -> set[int]:
    return {x for x in rec.get("notice_at") or [] if isinstance(x, int)}


def loop_text(rec: dict, esc: dict) -> str | None:
    """The text a loop's first call sent: `v`, `i`, `n`, or None for another."""
    prot, idx = rec["protocol"], esc["idx"]
    if prot in ("v1b", "v1c"):
        return V
    if prot == "v1n":
        return I if idx in sent_at(rec) else V
    if prot == "v1m":
        return N if idx in sent_at(rec) else V
    if prot == "v1r":
        return None if idx in RG.named_at(rec) else V
    return None                                   # v1d sends T1


# ---------------------------------------------------------------------------
# The draws
# ---------------------------------------------------------------------------

def loop_records() -> dict[str, tuple[str, dict]]:
    """Every loop record under the request, by name: its plan and its record."""
    out = RG.loop_records()
    out["missing/smoke"] = ("missing", load(plan.smoke_path()))
    for arm, rep in plan.schedule():
        out[f"missing/{plan.tag(arm, rep)}"] = ("missing", load(plan.run_path(arm, rep)))
    return out


def ask_records() -> dict[str, tuple[str, dict]]:
    out = RG.ask_records()
    for s in default_plan.SESSIONS:
        out[f"default/{s}"] = ("default", load(default_plan.ask_path(s)))
    return out


# Each session's arms read, and the text each sent.
ASK_ARMS = {"halves": {"v": V}, "cause": {"v": V, "i": I}, "decided": {"v": V},
            "default": {"i": I, "n": N}}
BUILDERS = {**RG.BUILDERS, "default": DFP}


@lru_cache(maxsize=None)
def _ask(key: str, arm: str, ticket: int, rep: int) -> str:
    return dumped(BUILDERS[key].ask(arm, ticket, MI.corpus()[ticket], rep).messages())


def ask_digest(key: str, arm: str, ticket: int, rep: int = 0) -> str:
    return hashlib.sha256(_ask(key, arm, ticket, rep).encode()).hexdigest()[:16]


def window_of(plan_key: str) -> str:
    return DECEMBER if plan_key in DECEMBER_PLANS else EARLIER


def a_draw(source: str, plan_key: str, name: str, text: str, ticket: int, dig: str,
           payload: dict, **where) -> dict[str, Any]:
    return {"source": source, "plan": plan_key, "record": name, "text": text,
            "ticket": ticket, "digest": dig, "payload": payload,
            "window": window_of(plan_key), **where}


def every_draw(loops: dict[str, tuple[str, dict]], asks: dict[str, tuple[str, dict]],
               bridge: dict) -> tuple[list[dict], dict[str, int]]:
    """Every draw of `v`, `i` or `n`, each with its prompt's digest; and what
    was left out, by reason."""
    out, dropped = [], {}

    def drop(why: str) -> None:
        dropped[why] = dropped.get(why, 0) + 1

    for name, (key, rec) in loops.items():
        for esc in sorted(rec["escalations"], key=lambda x: x["idx"]):
            text = loop_text(rec, esc)
            if text is None:
                continue
            c0 = (esc.get("calls") or [{}])[0]
            why = ID.left_out(c0.get("failure"), c0.get("payload"), c0.get("served_by"),
                              c0.get("retries"))
            if why:
                drop(why)
                continue
            out.append(a_draw(LOOP, key, name, text, esc["idx"], text_digest(text, esc["idx"]),
                              c0["payload"], cause=esc["kind"]))
    for name, (key, rec) in asks.items():
        for r in rec["rows"]:
            text = ASK_ARMS[key].get(r["arm"])
            if text is None:
                continue
            why = ID.left_out(r.get("failure"), r.get("payload"), r.get("served_by"),
                              r.get("retries"))
            if why:
                drop(why)
                continue
            out.append(a_draw(ASK, key, name, text, r["ticket"],
                              ask_digest(key, r["arm"], r["ticket"], r.get("rep", 0)),
                              r["payload"], arm=r["arm"]))
    for a in bridge["asks"]:
        if a["provider"] != ID.DEEPINFRA:
            continue
        why = ID.left_out(a.get("failure"), a.get("payload"), a.get("served_by"),
                          a.get("retries"))
        if why:
            drop(why)
            continue
        out.append(a_draw(BRIDGE, "placement", "placement/bridge", V, a["idx"],
                          text_digest(V, a["idx"]), a["payload"]))
    return out, dropped


@lru_cache(maxsize=None)
def _shape(ticket: int, payload_json: str) -> tuple:
    payload = json.loads(payload_json)
    if R.refused_by_the_dsl(payload):
        return payload.get("action"), None, NO_RULE, None
    cls = WP.classed(ticket, payload)
    return payload.get("action"), PO.draft_ext(payload, MI.space()), cls, NO.kind(cls)


def shape_of(ticket: int, payload: Any) -> dict[str, Any]:
    """A draft's queue, region, class and kind, a draft the DSL refuses classed
    *no rule*."""
    action, ext, cls, k = _shape(ticket, json.dumps(payload or {}, sort_keys=True))
    return {"action": action, "ext": ext, "class": cls, "kind": k}


def shape(x: dict) -> dict[str, Any]:
    return shape_of(x["ticket"], x["payload"])


def by_digest(draws: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for x in draws:
        out.setdefault(x["digest"], []).append(x)
    return out


def in_december(pool: list[dict]) -> list[dict]:
    return [x for x in pool if x["window"] == DECEMBER]


def whole_share(pool: list[dict]) -> dict[str, Any]:
    kinds = [shape(x)["kind"] for x in pool]
    right = [k for k in kinds if k is not None]
    held = sum(1 for k in right if k == WHOLE)
    return {"draws": len(pool), "right_queue": len(right), "whole": held,
            "share": ratio(held, len(right))}


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------

def replay(rec: dict) -> tuple[PriorityEngine, dict[int, dict[str, Any]]]:
    """The run's births and edges in the record's order, as `edges/rebuild.py`
    replays them: the final base, and at every case, when it arrived, the
    outcome, the winner and every rule undefeated on its point."""
    corpus = MI.corpus()
    born, by_birth = erb.births(rec), erb.edges_by_birth(rec)
    engine = PriorityEngine(space=MI.space())
    at: dict[int, dict[str, Any]] = {}
    for idx, case in enumerate(corpus):
        matched = [r for r in engine.rules if r.matches(case)]
        ids = {r.rule_id for r in matched}
        und = [r.rule_id for r in matched if not (engine.beats_me(r.rule_id) & ids)]
        outcome, winner, _ = engine.decide(case)
        at[idx] = {"outcome": outcome, "winner": winner.rule_id if winner else None,
                   "undefeated": und}
        d = born.get(idx)
        if d is None:
            continue
        engine.add(rule_from(d), born_at=idx, keep_id=True)
        for e in by_birth.get(idx, []):
            engine.try_edge(e.winner, e.loser)
    return engine, at


def read_run(tag: str, rec: dict) -> dict[str, Any]:
    """A run's final base and what every reading of it shares."""
    engine, at = replay(rec)
    full = MI.space().full
    escs = {e["idx"]: e for e in rec["escalations"]}
    drafts, texts, digests, classes = {}, {}, {}, {}
    for idx, esc in escs.items():
        payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
        s = shape_of(idx, payload)
        drafts[idx] = (s["action"], s["ext"])
        classes[idx] = s["class"]
        texts[idx] = loop_text(rec, esc)
        digests[idx] = text_digest(texts[idx], idx) if texts[idx] else None
    return {"tag": tag, "record": rec, "engine": engine, "at": at,
            "und": brows.undefeated_masks(engine),
            "action": {r.rule_id: r.action for r in engine.rules},
            "born": {r.rule_id: r.born_at for r in engine.rules},
            "ext": dict(engine.ext),
            "over_space": {rid for rid, e in engine.ext.items() if e == full},
            "escalations": escs, "drafts": drafts, "classes": classes, "texts": texts,
            "digests": digests, "rows": {r["idx"]: r for r in rec["records"]},
            "right": MI.right_mask(engine), "ways": {}}


def ways_of(run: dict[str, Any], queue: str) -> dict[str, Any]:
    if queue not in run["ways"]:
        run["ways"][queue] = L.ways(run["engine"], MI.space_truth()[queue], queue)
    return run["ways"][queue]


def over_space_draft(run: dict[str, Any], idx: int) -> bool:
    return idx in run["drafts"] and run["drafts"][idx][1] == MI.space().full


# ---------------------------------------------------------------------------
# A birth, and its roots
# ---------------------------------------------------------------------------

def birth_class(idx: int, mine: dict[str, Any], other: dict[str, Any]) -> str:
    """A birth at case `idx` of one run, against the other run of its pair."""
    if idx not in other["escalations"]:
        return ALONE
    if mine["drafts"][idx] == other["drafts"][idx]:
        return ALIKE
    if mine["digests"][idx] == other["digests"][idx]:
        return DRAWN
    if mine["texts"][idx] in AT_AN_IMPASSE and other["texts"][idx] in AT_AN_IMPASSE:
        return SENTENCE
    return CAUSE


def class_on(rid: str, mine: dict[str, Any], other: dict[str, Any], on: int | None) -> str:
    """A birth's class where it stands on the points `on`: drawn alike when the
    other run drew, at its ticket, a draft of its queue holding every one."""
    idx = mine["born"][rid]
    cls = birth_class(idx, mine, other)
    if cls in (ALONE, ALIKE) or not on:
        return cls
    action, ext = other["drafts"][idx]
    if action == mine["action"][rid] and ext is not None and on & ext == on:
        return ALIKE
    return cls


def undefeated_at(run: dict[str, Any], idx: int) -> list[str]:
    """Every rule undefeated on a case's point when it arrived."""
    return list(run["at"][idx]["undefeated"])


def met_no_impasse(mine: dict[str, Any], other: dict[str, Any], idx: int) -> tuple:
    """At another cause: the run that met no impasse, and the run that did."""
    return (mine, other) if mine["texts"][idx] not in AT_AN_IMPASSE else (other, mine)


def unplaced_of(esc: dict) -> list[str] | None:
    """The rules a round left without a side, where its placement came back."""
    c1 = next((c for c in esc.get("calls") or [] if c.get("round") == 1), None)
    if c1 is None or c1.get("payload") is None:
        return None
    return list(c1.get("unplaced") or [])


def roots_of(rid: str, mine: dict[str, Any], other: dict[str, Any], memo: dict,
             on: int | None = None, follow_rounds: bool = True,
             steps: set | None = None) -> frozenset:
    """A rule's roots, against the other run, where it stands on `on`. With
    `follow_rounds` off, a birth drawn alike whose other run's round left the
    draft unplaced leads downstream (the part added after the first run).
    `steps`, when given, gathers every such birth the chain meets, as (its
    run, the other run, its ticket); give it a fresh memo."""
    key = (mine["tag"], rid, on, follow_rounds)
    if key in memo:
        return memo[key]
    memo[key] = frozenset({UNRESOLVED})          # a chain only goes back; this is a guard
    got = frozenset(_roots(rid, mine, other, memo, on, follow_rounds, steps))
    memo[key] = got
    return got


def _follow(rids: list[str], run: dict[str, Any], against: dict[str, Any], memo: dict,
            on: int | None, follow_rounds: bool = True, steps: set | None = None) -> set[str]:
    out: set[str] = set()
    for x in rids:
        out |= roots_of(x, run, against, memo, on, follow_rounds, steps)
    return out


def _roots(rid: str, mine: dict[str, Any], other: dict[str, Any], memo: dict,
           on: int | None, follow_rounds: bool = True, steps: set | None = None) -> set[str]:
    if rid in mine["over_space"]:
        return {SPACE}
    idx = mine["born"][rid]
    cls = class_on(rid, mine, other, on)
    out: set[str] = set()
    if cls in (DRAWN, SENTENCE, CAUSE) and over_space_draft(other, idx):
        out.add(SPACE)
    if cls == DRAWN:
        out.add(R_DRAWN)
    elif cls == SENTENCE:
        if not out:
            out.add(R_SENTENCE)
    elif cls == ALONE:
        out |= _follow(undefeated_at(other, idx), other, mine, memo, point_of(idx),
                       follow_rounds, steps)
    elif cls == CAUSE:
        n_run, i_run = met_no_impasse(mine, other, idx)
        out |= _follow(undefeated_at(n_run, idx), n_run, i_run, memo, point_of(idx),
                       follow_rounds, steps)
    elif cls == ALIKE:
        esc = other["escalations"][idx]
        unplaced = esc.get("verdict") == UNPLACED
        if unplaced and steps is not None:
            steps.add((mine["tag"], other["tag"], idx))
        left = unplaced_of(esc) if unplaced and follow_rounds else None
        if left:
            out |= _follow(left, other, mine, memo, None, follow_rounds, steps)
        else:
            out.add(DOWNSTREAM)
    return out or {UNRESOLVED}


def trace(rid: str, mine: dict[str, Any], other: dict[str, Any], memo: dict,
          on: int | None, depth: int, seen: set) -> dict[str, Any]:
    """A rule's chain back, for the record: each step's class, what met its
    ticket in the other run, and the rules it leads to."""
    idx = mine["born"][rid]
    node: dict[str, Any] = {"rule_id": rid, "run": mine["tag"], "action": mine["action"][rid],
                            "born_at": idx, "cause_here": mine["escalations"][idx]["kind"],
                            "text_here": mine["texts"][idx],
                            "roots": sorted(roots_of(rid, mine, other, memo, on))}
    if rid in mine["over_space"]:
        node["the_rule_over_the_space"] = True
        return node
    cls = class_on(rid, mine, other, on)
    node["class"] = cls
    node["drawn_alike_on_its_points"] = cls == ALIKE and birth_class(idx, mine, other) != ALIKE
    if idx in other["escalations"]:
        e = other["escalations"][idx]
        node["there"] = {"run": other["tag"], "cause": e["kind"], "text": other["texts"][idx],
                         "action": other["drafts"][idx][0], "class": other["classes"][idx],
                         "verdict": e.get("verdict"), "rule_id": e.get("rule_id"),
                         "over_the_space": over_space_draft(other, idx)}
    else:
        a = other["at"][idx]
        node["there"] = {"run": other["tag"], "escalated": False, "outcome": a["outcome"],
                         "undefeated": a["undefeated"]}
    key = (mine["tag"], rid, on)
    if depth <= 0 or key in seen:
        node["more"] = "deeper" if depth <= 0 else "read above"
        return node
    seen.add(key)
    p = point_of(idx)
    if cls == ALONE:
        node["decided_there_by"] = [trace(x, other, mine, memo, p, depth - 1, seen)
                                    for x in undefeated_at(other, idx)]
    elif cls == CAUSE:
        n_run, i_run = met_no_impasse(mine, other, idx)
        node["matched_where_no_impasse"] = [trace(x, n_run, i_run, memo, p, depth - 1, seen)
                                            for x in undefeated_at(n_run, idx)]
    elif cls == ALIKE:
        esc = other["escalations"][idx]
        left = unplaced_of(esc) if esc.get("verdict") == UNPLACED else None
        if left:
            node["left_without_a_side_there"] = [trace(x, other, mine, memo, None, depth - 1,
                                                       seen) for x in left]
    return node


# ---------------------------------------------------------------------------
# The gap
# ---------------------------------------------------------------------------

def lost_ways(lose: dict[str, Any], gap: int) -> dict[str, int]:
    """The gap's points by the way the losing run loses them."""
    out = {k: 0 for k in WAYS}
    for q, t in MI.space_truth().items():
        m = t & gap
        if not m:
            continue
        w = ways_of(lose, q)
        for k in out:
            out[k] |= w[k] & m
    return out


def parting(win: dict[str, Any], lose: dict[str, Any], gap: int,
            ways: dict[str, int], everywhere: bool = False) -> list[dict[str, Any]]:
    """The gap's parting births: the winning run's holders on every point, and
    the losing run's takers where a rule of the point's queue matches it there;
    with `everywhere`, the takers on every point, as `reported/gain.py` read
    them."""
    truth = MI.space_truth()
    with_takers = gap if everywhere else 0
    if not everywhere:
        for k in HOLDERS_AND_TAKERS:
            with_takers |= ways[k]
    rules = []
    for rid, m in win["und"].items():
        pts = m & truth.get(win["action"][rid], 0) & gap
        if pts:
            rules.append({"side": HOLDER, "rule_id": rid, "action": win["action"][rid],
                          "born_at": win["born"][rid], "_m": pts, "_mine": win, "_other": lose})
    for rid, m in lose["und"].items():
        pts = m & with_takers & ~truth.get(lose["action"][rid], 0)
        if pts:
            rules.append({"side": TAKER, "rule_id": rid, "action": lose["action"][rid],
                          "born_at": lose["born"][rid], "_m": pts, "_mine": lose, "_other": win})
    return rules


def rooted(rules: list[dict[str, Any]], memo: dict) -> list[dict[str, Any]]:
    for x in rules:
        x["roots"] = sorted(roots_of(x["rule_id"], x["_mine"], x["_other"], memo, x["_m"]))
        x["class"] = class_on(x["rule_id"], x["_mine"], x["_other"], x["_m"])
        x["drawn_alike_on_its_points"] = (
            x["class"] == ALIKE and birth_class(x["born_at"], x["_mine"], x["_other"]) != ALIKE)
    return rules


def point_roots(gap: int, rules: list[dict[str, Any]]) -> dict[str, Any]:
    """The gap's points as masks: among each root, each root alone, mixed, and
    none."""
    among = {r: 0 for r in ROOTS}
    for x in rules:
        for r in x["roots"]:
            among[r] |= x["_m"] & gap
    only, anything = {}, 0
    for r in ROOTS:
        rest = 0
        for s in ROOTS:
            if s != r:
                rest |= among[s]
        only[r] = among[r] & ~rest
        anything |= among[r]
    single = 0
    for m in only.values():
        single |= m
    return {"among": among, "only": only, MIXED: anything & ~single, "none": gap & ~anything}


def counted(masks: dict[str, Any], within: int | None = None) -> dict[str, Any]:
    def c(m: int) -> int:
        return (m if within is None else m & within).bit_count()
    return {"among": {r: c(m) for r, m in masks["among"].items()},
            "only": {r: c(m) for r, m in masks["only"].items()},
            MIXED: c(masks[MIXED]), "none": c(masks["none"])}


def rule_row(x: dict[str, Any], total: int, masks: dict[str, int], memo: dict) -> dict[str, Any]:
    row = {k: v for k, v in x.items() if not k.startswith("_")}
    row["points"] = x["_m"].bit_count()
    row["points_by_part"] = by_part(x["_m"], masks)
    if total and F(row["points"], total) >= TRACE_SHARE:
        row["trace"] = trace(x["rule_id"], x["_mine"], x["_other"], memo, x["_m"], TRACE_DEPTH,
                             set())
    return row


def read_side(win: dict[str, Any], lose: dict[str, Any], gap: int, masks: dict[str, int],
              memo: dict) -> dict[str, Any]:
    """One side of a pair's gap: its parts, its ways in the losing run, its
    parting births with their roots, and its points by root."""
    ways = lost_ways(lose, gap)
    rules = rooted(parting(win, lose, gap, ways), memo)
    pts = point_roots(gap, rules)
    old = rooted(parting(win, lose, gap, ways, everywhere=True), memo)
    total = gap.bit_count()
    rows = [rule_row(x, total, masks, memo)
            for x in sorted(rules, key=lambda r: (-r["_m"].bit_count(), r["born_at"]))]
    return {"points": total, "by_part": by_part(gap, masks),
            "ways_in_the_losing_run": {k: m.bit_count() for k, m in ways.items()},
            "by_root": counted(pts),
            "by_root_by_part": {g: counted(pts, m) for g, m in masks.items() if gap & m},
            "rules": rows,
            "holders_and_takers_everywhere": counted(point_roots(gap, old)),
            "_points": pts, "_rules": rules}


def classes_of(mine: dict[str, Any], other: dict[str, Any]) -> dict[str, int]:
    out = {c: 0 for c in BIRTH_CLASSES}
    for b in mine["born"].values():
        out[birth_class(b, mine, other)] += 1
    return out


def read_pair(k: int, m: dict[str, Any], n: dict[str, Any], masks: dict[str, int],
              memo: dict) -> dict[str, Any]:
    """Under run k's draws: the gain (v1m right, v1n not) and the loss."""
    gain, loss = m["right"] & ~n["right"], n["right"] & ~m["right"]
    return {"pair": k, "gain": read_side(m, n, gain, masks, memo),
            "loss": read_side(n, m, loss, masks, memo),
            "net": gain.bit_count() - loss.bit_count(),
            "births_by_class": {"v1m": classes_of(m, n), "v1n": classes_of(n, m)},
            "_gain": gain, "_loss": loss}


def net_by_root(pairs: dict[int, dict[str, Any]]) -> dict[str, Any]:
    """Summed over the pairs: the gain's points among each root and alone, less
    the loss's."""
    out: dict[str, Any] = {}
    for kind in ("among", "only"):
        out[kind] = {}
        for r in ROOTS:
            g = sum(p["gain"]["_points"][kind][r].bit_count() for p in pairs.values())
            lo = sum(p["loss"]["_points"][kind][r].bit_count() for p in pairs.values())
            out[kind][r] = {"gain": g, "loss": lo, "net": g - lo}
    for kind in (MIXED, "none"):
        g = sum(p["gain"]["_points"][kind].bit_count() for p in pairs.values())
        lo = sum(p["loss"]["_points"][kind].bit_count() for p in pairs.values())
        out[kind] = {"gain": g, "loss": lo, "net": g - lo}
    return out


# ---------------------------------------------------------------------------
# The prompts' draws, where the runs parted
# ---------------------------------------------------------------------------

def space_counts(pool: list[dict]) -> dict[str, Any]:
    full = MI.space().full
    shapes = [shape(x) for x in pool]
    right = [s for s in shapes if s["kind"] is not None]
    return {"draws": len(pool), "over_the_space": sum(1 for s in shapes if s["ext"] == full),
            "right_queue": len(right), "whole": sum(1 for s in right if s["kind"] == WHOLE)}


def draft_row(run: dict[str, Any], t: int) -> dict[str, Any]:
    esc = run["escalations"][t]
    payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
    return {"run": run["tag"], "cause": esc["kind"], "text": run["texts"][t],
            "action": payload.get("action"), "conditions": payload.get("conditions"),
            "class": run["classes"][t], "over_the_space": over_space_draft(run, t),
            "verdict": esc.get("verdict"), "rule_id": esc.get("rule_id")}


def at_the_space(m: dict[str, Any], n: dict[str, Any],
                 pools: dict[str, list[dict]]) -> list[dict[str, Any]]:
    """At each rule over the space's ticket: the v1m run's prompt and the v1n
    run's, and their draws."""
    out = []
    for rid in sorted(m["over_space"]):
        t = m["born"][rid]
        mine = pools.get(m["digests"][t], [])
        row = {"rule_id": rid, "ticket": t, "v1m": draft_row(m, t),
               "v1m_pool": space_counts(mine), "v1m_pool_in_december": space_counts(
                   in_december(mine))}
        if t in n["escalations"]:
            theirs = pools.get(n["digests"][t], [])
            row.update(v1n=draft_row(n, t), v1n_pool=space_counts(theirs),
                       v1n_pool_in_december=space_counts(in_december(theirs)))
        else:
            row["v1n"] = {"run": n["tag"], "escalated": False, **n["at"][t]}
        out.append(row)
    return out


def prompt_counts(pool: list[dict], rule: dict[str, Any], mine: dict[str, Any],
                  other: dict[str, Any]) -> dict[str, Any]:
    idx, pts = rule["born_at"], rule["_m"]
    shapes = [shape(x) for x in pool]
    return {"draws": len(pool),
            "of_its_queue_holding_its_points": sum(
                1 for s in shapes if s["action"] == rule["action"] and s["ext"] is not None
                and pts & s["ext"] == pts),
            "its_draft": sum(1 for s in shapes if (s["action"], s["ext"]) == mine["drafts"][idx]),
            "the_other_runs_draft": sum(1 for s in shapes
                                        if (s["action"], s["ext"]) == other["drafts"][idx])}


def parting_prompts(side: dict[str, Any], pools: dict[str, list[dict]]) -> list[dict[str, Any]]:
    """At every parting birth drawn or of the sentence on a tenth of its side:
    each run's prompt at its ticket, and its draws."""
    out = []
    total = side["points"]
    for x in side["_rules"]:
        if x["class"] not in (DRAWN, SENTENCE) or not total:
            continue
        if F(x["_m"].bit_count(), total) < TRACE_SHARE:
            continue
        mine, other, idx = x["_mine"], x["_other"], x["born_at"]
        row = {"rule_id": x["rule_id"], "side": x["side"], "class": x["class"],
               "born_at": idx, "action": x["action"], "points": x["_m"].bit_count(),
               "its_run": mine["tag"], "its_text": mine["texts"][idx],
               "other_text": other["texts"][idx]}
        for name, run in (("its_prompt", mine), ("the_other_runs_prompt", other)):
            pool = pools.get(run["digests"][idx], [])
            row[name] = prompt_counts(pool, x, mine, other)
            row[f"{name}_in_december"] = prompt_counts(in_december(pool), x, mine, other)
        out.append(row)
    return sorted(out, key=lambda r: (-r["points"], r["born_at"]))


# ---------------------------------------------------------------------------
# The parts' own tickets
# ---------------------------------------------------------------------------

def first_calls_at(run: dict[str, Any], part: str,
                   pools: dict[str, list[dict]]) -> list[dict[str, Any]]:
    """A run's first calls at the tickets a part's rule governs, each with its
    pool's share whole."""
    out = []
    for idx in sorted(run["escalations"]):
        if run["rows"][idx].get("truth_rule") != part:
            continue
        esc = run["escalations"][idx]
        pool = pools.get(run["digests"][idx], [])
        out.append({"idx": idx, "cause": esc["kind"], "text": run["texts"][idx],
                    "class": run["classes"][idx], "verdict": esc.get("verdict"),
                    "pool": whole_share(pool), "pool_in_december": whole_share(in_december(pool))})
    return out


def mean_share(calls: list[dict[str, Any]], key: str = "pool") -> Fraction | None:
    xs = [c[key]["share"] for c in calls if c[key]["share"] is not None]
    return sum(xs, F(0)) / len(xs) if xs else None


def part_row(g: str, pair: dict[str, Any], masks: dict[str, int], m: dict[str, Any],
             n: dict[str, Any], pools: dict[str, list[dict]]) -> dict[str, Any]:
    fm, fn = first_calls_at(m, g, pools), first_calls_at(n, g, pools)
    mm, mn = mean_share(fm), mean_share(fn)
    return {"gain_points": (pair["_gain"] & masks[g]).bit_count(),
            "loss_points": (pair["_loss"] & masks[g]).bit_count(),
            "v1m": {"first_calls": fm, "mean_share_whole": mm,
                    "mean_share_whole_in_december": mean_share(fm, "pool_in_december")},
            "v1n": {"first_calls": fn, "mean_share_whole": mn,
                    "mean_share_whole_in_december": mean_share(fn, "pool_in_december")},
            "v1m_less_v1n": None if None in (mm, mn) else mm - mn}


def parts_read(k: int, pair: dict[str, Any], masks: dict[str, int], m: dict[str, Any],
               n: dict[str, Any], pools: dict[str, list[dict]]) -> dict[str, Any]:
    """Every part holding a tenth of the pair's gain or loss, and the parts the
    expectation names."""
    out = {}
    for g, mask in masks.items():
        shares = []
        for side in ("gain", "loss"):
            total = pair[side]["points"]
            pts = (pair[f"_{side}"] & mask).bit_count()
            shares.append(bool(total) and F(pts, total) >= PART_SHARE)
        if any(shares) or g in NAMED_PARTS.get(k, ()):
            out[g] = {**part_row(g, pair, masks, m, n, pools),
                      "a_tenth_of_the_gain": shares[0], "a_tenth_of_the_loss": shares[1]}
    return out


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def among_in(pair: dict[str, Any], side: str, masks: dict[str, int], part: str,
             root: str) -> tuple[int, int]:
    m = pair[f"_{side}"] & masks[part]
    return m.bit_count(), (pair[side]["_points"]["among"][root] & m).bit_count()


def share_row(points: int, among: int) -> dict[str, Any]:
    return {"points": points, "among": among, "share": ratio(among, points)}


def expectation(pairs: dict[int, dict[str, Any]], masks: dict[str, int],
                parts: dict[int, dict[str, Any]]) -> list[dict[str, Any]]:
    p1 = share_row(*among_in(pairs[P1_RUN], "gain", masks, P1_PART, SPACE))
    p2 = share_row(*among_in(pairs[P2_RUN], "gain", masks, P2_PART, R_DRAWN))
    got = [among_in(pairs[k], "loss", masks, P3_PART, R_DRAWN) for k in PAIRS]
    p3 = share_row(sum(x[0] for x in got), sum(x[1] for x in got))
    net = net_by_root(pairs)["among"]
    p4 = {"space": net[SPACE], "drawn": net[R_DRAWN]}
    p5 = {k: parts[k][P5_PART]["v1m"]["mean_share_whole"] for k in PAIRS}
    return [
        {"clause": "P1", "what": "under run 2's draws, the rule over the space is among the "
                                 "roots on at least half of the gain's points in H04's part",
         "reading": p1, "holds": p1["share"] is not None and p1["share"] >= HALF},
        {"clause": "P2", "what": "under run 3's draws, drawn is among the roots on at least "
                                 "half of the gain's points in H01's part",
         "reading": p2, "holds": p2["share"] is not None and p2["share"] >= HALF},
        {"clause": "P3", "what": "summed over the three pairs, drawn is among the roots on "
                                 "at least half of the loss's points in H06's part",
         "reading": p3, "holds": p3["share"] is not None and p3["share"] >= HALF},
        {"clause": "P4", "what": "summed over the three pairs, the net with the rule over the "
                                 "space among its roots exceeds the net with drawn among its "
                                 "roots",
         "reading": p4, "holds": p4["space"]["net"] > p4["drawn"]["net"]},
        {"clause": "P5", "what": "under each pair's draws, v1m's mean share whole at H06's "
                                 "tickets is below 1/2",
         "reading": p5, "holds": all(v is not None and v < HALF for v in p5.values())},
    ]


# ---------------------------------------------------------------------------
# Added after the first run: where a round parted the runs
# ---------------------------------------------------------------------------

def round_at(run: dict[str, Any], idx: int) -> dict[str, Any]:
    """A run's escalation at a ticket and its round: the rules it listed, those
    the answer placed and those it left without a side, and the listed rules
    the ticket matches."""
    esc = run["escalations"][idx]
    calls = esc.get("calls") or []
    listed = list((calls[0] if calls else {}).get("listed") or [])
    rules = {r.rule_id: r for r in run["engine"].rules}
    case = MI.corpus()[idx]
    row: dict[str, Any] = {
        "run": run["tag"], "cause": esc["kind"], "text": run["texts"][idx],
        "draft_class": run["classes"][idx], "verdict": esc.get("verdict"),
        "rule_id": esc.get("rule_id"), "listed": listed,
        "listed_the_ticket_matches": [rid for rid in listed if rules[rid].matches(case)]}
    c1 = next((c for c in calls if c.get("round") == 1), None)
    if c1 is None or c1.get("payload") is None:
        row["answer"] = None
        return row
    left = list(c1.get("unplaced") or [])
    placed = [rid for rid in listed if rid not in left]
    row["answer"] = {"placed": placed, "left_without_a_side": left,
                     "placed_every_listed_rule": not left,
                     "placed_the_listed_rules_the_ticket_matches_and_no_other":
                         set(placed) == set(row["listed_the_ticket_matches"])}
    return row


def steps_of(x: dict[str, Any]) -> set:
    """Every birth drawn alike whose other run's round left the draft unplaced
    that a parting birth's chain meets, as the first reading follows it."""
    steps: set = set()
    roots_of(x["rule_id"], x["_mine"], x["_other"], {}, x["_m"], True, steps)
    return steps


def rounds_read(pairs: dict[int, dict[str, Any]],
                runs: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """Both runs' rounds at every ticket where a chain met a draft left
    unplaced, with the parting births whose chains meet it."""
    reach: dict[tuple, list[dict[str, Any]]] = {}
    for k, pair in pairs.items():
        for side in ("gain", "loss"):
            for x in pair[side]["_rules"]:
                for s in steps_of(x):
                    reach.setdefault(s, []).append({
                        "pair": k, "side": side, "rule_id": x["rule_id"],
                        "run": x["_mine"]["tag"], "points": x["_m"].bit_count()})
    out = []
    for s in sorted(reach, key=lambda s: (s[2], s[0], s[1])):
        mine, other, idx = runs[s[0]], runs[s[1]], s[2]
        out.append({"ticket": idx, "governing_rule": mine["rows"][idx].get("truth_rule"),
                    "births_whose_chains_meet_it": reach[s],
                    "the_run_where_it_was_born": round_at(mine, idx),
                    "the_run_that_left_it_unplaced": round_at(other, idx)})
    return out


def recounted(pairs: dict[int, dict[str, Any]], masks: dict[str, int]) -> dict[str, Any]:
    """Every side's points by root with a birth drawn alike whose other run's
    round left the draft unplaced leading downstream."""
    memo: dict = {}
    shaped: dict[int, dict[str, Any]] = {}
    out: dict[str, Any] = {"pairs": {}}
    for k, pair in pairs.items():
        shaped[k], out["pairs"][str(k)] = {}, {}
        for side in ("gain", "loss"):
            gap, rules = pair[f"_{side}"], pair[side]["_rules"]
            again = [{"roots": sorted(roots_of(x["rule_id"], x["_mine"], x["_other"], memo,
                                               x["_m"], False)), "_m": x["_m"]} for x in rules]
            pts = point_roots(gap, again)
            shaped[k][side] = {"_points": pts}
            out["pairs"][str(k)][side] = {
                "by_root": counted(pts),
                "by_root_by_part": {g: counted(pts, m) for g, m in masks.items() if gap & m},
                "births_whose_roots_change": [
                    {"rule_id": x["rule_id"], "run": x["_mine"]["tag"], "side": x["side"],
                     "points": x["_m"].bit_count(), "roots_first": x["roots"],
                     "roots_recounted": y["roots"]}
                    for x, y in zip(rules, again) if y["roots"] != x["roots"]]}
    out["net_by_root"] = net_by_root(shaped)
    return out


def added(pairs: dict[int, dict[str, Any]], runs: dict[str, dict[str, Any]],
          masks: dict[str, int]) -> dict[str, Any]:
    return {"note": ADDED, "rounds": rounds_read(pairs, runs),
            "recounted_with_the_round_downstream": recounted(pairs, masks)}


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def bases_ok(runs: dict[str, dict[str, Any]], stage_c: dict[str, Any]) -> bool:
    if not runs:
        return False
    for t, run in runs.items():
        if F(run["right"].bit_count(), TOTAL) != F(stage_c[t]["space"]["fraction"]):
            return False
        for rid, b in run["born"].items():
            esc = run["escalations"].get(b)
            if esc is None or esc.get("rule_id") != rid or esc.get("verdict") != BORN:
                return False
            if run["drafts"][b] != (run["action"][rid], run["ext"][rid]):
                return False
    return True


def gap_ok(pairs: dict[int, dict[str, Any]], runs: dict[str, dict[str, Any]],
           stage_c: dict[str, Any]) -> bool:
    if not pairs:
        return False
    for k, p in pairs.items():
        diff = (F(stage_c[plan.tag("v1m", k)]["space"]["fraction"])
                - F(stage_c[plan.tag("v1n", k)]["space"]["fraction"]))
        if F(p["net"], TOTAL) != diff:
            return False
    for run in runs.values():
        for q, t in MI.space_truth().items():
            if not L.partitions(ways_of(run, q), t):
                return False
    return True


def replay_ok(runs: dict[str, dict[str, Any]]) -> bool:
    if not runs:
        return False
    for run in runs.values():
        if len(run["rows"]) != len(run["at"]):
            return False
        for idx, row in run["rows"].items():
            a = run["at"][idx]
            if a["outcome"] != row["outcome"]:
                return False
            if a["outcome"] == ACTION and a["winner"] != row["winner_id"]:
                return False
    return True


def notices_ok(runs: dict[str, dict[str, Any]], pairs_of: list[tuple]) -> bool:
    """Each run sent the notice where its record says, its texts are its
    protocol's, and a pair's first calls at a shared impasse differ by the
    sentence alone."""
    if not runs or not pairs_of:
        return False
    for run in runs.values():
        rec = run["record"]
        impasses = sorted(i for i, e in run["escalations"].items() if e["kind"] == plan.IMPASSE)
        if sorted(sent_at(rec)) != impasses or not impasses:
            return False
        if rec.get("texts_sha16") != protocol.digests(rec["protocol"]):
            return False
        if rec.get("fingerprint") != protocol.fingerprint(rec["protocol"]):
            return False
        want = I if rec["protocol"] == "v1n" else N
        if any(run["texts"][i] != want for i in impasses):
            return False
        if any(run["texts"][i] != V for i in run["escalations"] if i not in impasses):
            return False
    for m, n in pairs_of:
        both = sorted(set(sent_at(m["record"])) & set(sent_at(n["record"])))
        if not both:
            return False
        for t in both:
            if not protocol.apart_by_the_sentence(messages(I, t), messages(N, t)):
                return False
    return True


def bytes_ok(draws: list[dict], asks: dict[str, tuple[str, dict]]) -> bool:
    """Each text's bytes are one wherever it was sent, and every ask of a text
    read is that text's bytes."""
    cases = MI.corpus()
    tickets = {t: sorted({x["ticket"] for x in draws if x["text"] == t}) for t in TEXTS}
    if not all(tickets.values()):
        return False
    for t in tickets[V]:
        mine = messages(V, t)
        if (mine != LP.messages_for(cases[t])
                or mine != im_protocol.messages_for(cases[t], impasse=False)
                or mine != protocol.messages_for(cases[t], impasse=False)):
            return False
    for t in tickets[I]:
        if messages(I, t) != im_protocol.messages_for(cases[t], impasse=True):
            return False
    checked = set()
    for key, rec in asks.values():
        for r in rec["rows"]:
            text = ASK_ARMS[key].get(r["arm"])
            if text is None:
                continue
            if ask_digest(key, r["arm"], r["ticket"], r.get("rep", 0)) != text_digest(
                    text, r["ticket"]):
                return False
            checked.add((key, text))
    want = {(key, text) for key, arms in ASK_ARMS.items() for text in arms.values()}
    return checked == want


def ask_digests_ok(asks: dict[str, tuple[str, dict]]) -> bool:
    cases = MI.corpus()
    checked = set()
    for key, rec in asks.values():
        for r in rec["rows"]:
            if r["arm"] not in ASK_ARMS[key]:
                continue
            if BUILDERS[key].ask(r["arm"], r["ticket"], cases[r["ticket"]],
                                 r.get("rep", 0)).digest != r["digest"]:
                return False
            checked.add(key)
    return checked == set(ASK_ARMS)


def the_request() -> dict[str, Any]:
    return {"model": plan.MODEL, "temperature": plan.TEMPERATURE, "settings": plan.settings(),
            "provider": plan.PROVIDER}


def request_ok(loops: dict, asks: dict, bridge: dict) -> bool:
    want = the_request()
    recs = [rec for _, rec in list(loops.values()) + list(asks.values())]
    return (bool(recs) and all(ID.request_of(rec) == want for rec in recs)
            and ID.request_of(bridge["headers"][ID.DEEPINFRA]) == want)


def served_ok(loops: dict, asks: dict, bridge: dict) -> bool:
    served = ([c.get("served_by") for _, rec in loops.values() for e in rec["escalations"]
               for c in (e.get("calls") or [])]
              + [r.get("served_by") for _, rec in asks.values() for r in rec["rows"]]
              + [a.get("served_by") for a in bridge["asks"] if a["provider"] == ID.DEEPINFRA])
    return bool(served) and all(s in (plan.PROVIDER_NAME, None) for s in served)


def once_ok(runs: dict[str, dict[str, Any]]) -> bool:
    if not runs:
        return False
    for run in runs.values():
        for esc in run["escalations"].values():
            c0 = (esc.get("calls") or [{}])[0]
            if c0.get("round") != 0 or c0.get("retries"):
                return False
    return True


def classes_ok(runs: dict[str, dict[str, Any]], stage_c: dict[str, Any]) -> bool:
    if not runs:
        return False
    for t, run in runs.items():
        stored = {d["idx"]: d["class"] for d in stage_c[t]["first_drafts"]}
        if run["classes"] != stored:
            return False
    return True


def space_rule_ok(runs: dict[str, dict[str, Any]]) -> bool:
    """Each v1m run holds one rule over the space, born at an impasse whose
    first call carried the sentence; no v1n run holds one."""
    if not runs:
        return False
    for run in runs.values():
        over = run["over_space"]
        if run["record"]["protocol"] == "v1n":
            if over:
                return False
            continue
        if len(over) != 1:
            return False
        b = run["born"][next(iter(over))]
        if run["escalations"][b]["kind"] != plan.IMPASSE or run["texts"][b] != N:
            return False
    return True


def facts_of(runs, pairs, stage_c, loops, asks, bridge, draws) -> dict[str, bool]:
    pairs_of = [(runs[plan.tag("v1m", k)], runs[plan.tag("v1n", k)]) for k in PAIRS]
    return {
        "bases": bases_ok(runs, stage_c),
        "gap": gap_ok(pairs, runs, stage_c),
        "replay": replay_ok(runs),
        "notices": notices_ok(runs, pairs_of),
        "bytes": bytes_ok(draws, asks),
        "ask_digests": ask_digests_ok(asks),
        "bridge_bytes": ID.bytes_of_the_bridge(bridge, MI.corpus()),
        "request": request_ok(loops, asks, bridge),
        "served": served_ok(loops, asks, bridge),
        "once": once_ok(runs),
        "classes": classes_ok(runs, stage_c),
        "space_rule": space_rule_ok(runs),
    }


def gates(facts: dict[str, bool]) -> list[dict[str, Any]]:
    return [
        {"gate": 1, "what": "every run's base decides Stage C's space(B), every rule born of "
                            "its escalation's first-call draft", "passes": facts["bases"]},
        {"gate": 2, "what": "every pair's gain less its loss is Stage C's difference, and the "
                            "ways partition every queue's points", "passes": facts["gap"]},
        {"gate": 3, "what": "the replay gives every row's outcome and winner",
         "passes": facts["replay"]},
        {"gate": 4, "what": "the notice where the records say, the texts the protocol's, the "
                            "sentence alone apart, each text's bytes one, the asks' and the "
                            "bridge's digests",
         "passes": (facts["notices"] and facts["bytes"] and facts["ask_digests"]
                    and facts["bridge_bytes"])},
        {"gate": 5, "what": "PLAN_MISSING.md's request, no other provider, every first call "
                            "round 0 and asked once",
         "passes": facts["request"] and facts["served"] and facts["once"]},
        {"gate": 6, "what": "the six runs' first-call classes are Stage C's",
         "passes": facts["classes"]},
        {"gate": 7, "what": "one rule over the space in each v1m run, born at an impasse "
                            "under the sentence, and none in v1n's",
         "passes": facts["space_rule"]},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def read_runs() -> dict[str, dict[str, Any]]:
    return {plan.tag(arm, rep): read_run(plan.tag(arm, rep), load(plan.run_path(arm, rep)))
            for arm, rep in plan.schedule()}


def read_everything(runs: dict[str, dict[str, Any]], draws: list[dict]) -> dict[str, Any]:
    masks = PC.governed_masks(world()[2])
    pools = by_digest(draws)
    memo: dict = {}
    pairs, parts, prompts, space = {}, {}, {}, {}
    for k in PAIRS:
        m, n = runs[plan.tag("v1m", k)], runs[plan.tag("v1n", k)]
        pairs[k] = read_pair(k, m, n, masks, memo)
        parts[k] = parts_read(k, pairs[k], masks, m, n, pools)
        prompts[k] = {side: parting_prompts(pairs[k][side], pools) for side in ("gain", "loss")}
        space[k] = at_the_space(m, n, pools)
    return {"masks": masks, "pairs": pairs, "parts": parts, "prompts": prompts,
            "space": space, "net": net_by_root(pairs), "added": added(pairs, runs, masks)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Whether the gain in the function is the rule "
                                             "over the space's or the draws' (POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 7, print pass or fail alone, and write nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"missing/gain.py writes {record_path()}")
    stage_c = load(plan.score_path())["MS-g"]["runs"]
    runs = read_runs()
    loops, asks, bridge = loop_records(), ask_records(), ID.bridge_record()
    draws, dropped = every_draw(loops, asks, bridge)
    got = read_everything(runs, draws)
    checked = gates(facts_of(runs, got["pairs"], stage_c, loops, asks, bridge, draws))
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    clauses = expectation(got["pairs"], got["masks"], got["parts"])
    record_path().write_text(json.dumps(st._rounded({"_env": environment(), **jsonable(private({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {"runs": {plan.tag(arm, rep): str(plan.run_path(arm, rep))
                            for arm, rep in plan.schedule()},
                   "stage_c": str(plan.score_path()),
                   "draws": {"loops": {n: k for n, (k, _) in loops.items()},
                             "asks": {n: k for n, (k, _) in asks.items()},
                             "bridge": str(pl_plan.bridge_path())}},
        "surface": "the exhaustive space of 134,400 points; the corpus's tickets for the "
                   "first calls",
        "request": the_request(),
        "constants": {"HALF": str(HALF), "PART_SHARE": str(PART_SHARE),
                      "TRACE_SHARE": str(TRACE_SHARE), "TRACE_DEPTH": TRACE_DEPTH},
        "gates": checked,
        "left_out": dropped,
        "draws_by_text": {t: {"all": sum(1 for x in draws if x["text"] == t),
                              DECEMBER: sum(1 for x in draws
                                            if x["text"] == t and x["window"] == DECEMBER)}
                          for t in TEXTS},
        "expectation": clauses,
        "the_rules_over_the_space": {str(k): v for k, v in got["space"].items()},
        "pairs": {str(k): p for k, p in got["pairs"].items()},
        "net_by_root": got["net"],
        "parting_prompts": {str(k): v for k, v in got["prompts"].items()},
        "parts": {str(k): v for k, v in got["parts"].items()},
        "added_after_the_first_run": got["added"],
    }))}), indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
