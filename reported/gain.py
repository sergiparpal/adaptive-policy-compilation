"""
WHETHER THE GAIN IN THE FUNCTION IS THE NOTICE'S OR THE DRAWS'.
`RP-c` held, thinly. v1r's median base decides 0.0574 more of the space than
v1c's, and v1c r1's 0.9786 in place of v1c's median would read 0.0012. So the
row rests on the regions two v1c runs lost: 8,400 points of `SECURITY_INCIDENT`
under `H01` in v1c r3, and 3,360 under `H04`, 1,680 under `H08`, 1,280 under
`H13` and 1,040 under `H14` in v1c r2 (`FINDINGS_REPORTED.md`, *What the verdicts
say*). That record's *What Stage C does not settle*, item 4, and `IDEAS.md`,
*What `PLAN_REPORTED.md` opens*, ask whether that gain is the notice's or the
draws': *"one ticket's draw can carry a pair, and so a median"*. Asked for by
Sergi on 2026-12-03, after he was told what the project leaves open. Free on the
records. POST-RUN.

Run `k` of either arm reads `PLAN_CHANNEL.md`'s draws of c r`k`, so v1c r`k` and
v1r r`k` are a pair. They meet the same arrivals under the same draws, and their
first calls are sent the same messages everywhere but at v1r's reported errors,
where v1r's carried the notice. They part where a first call's draft differs,
and from there a later ticket can meet another base.

--------------------------------------------------------------------------
THE GAP
--------------------------------------------------------------------------
**The material** is the six runs, `results_reported/loop_{v1c,v1r}_r{1,2,3}.json`,
and Stage C's `score.json`, which the gates hold the reading to. Every figure
reads the exhaustive space of 134,400 points but the tickets, which are the
corpus's.

- **A base decides a point right** where the rules of the point's true queue are
  the only ones undefeated on it (`manual/instrument.py`'s `right_mask`).
- **The gain** under run `k`'s draws is the points v1r r`k`'s final base decides
  right and v1c r`k`'s does not. **The loss** is the converse. The gain less the
  loss, over 134,400, is the pair's difference in `space(B)`, Stage C's.
- **Each point of the gain is read in v1c r`k` by the way it is lost there**, by
  `channel/lost.py`'s `ways` for its true queue: an impasse, a conflict,
  unwritten, or outranked, by an edge or by containment. The loss is read in
  v1r r`k` the same way.
- **A part** is the points a listed rule governs: its region less every earlier
  rule's (`placement/cost.py`'s `governed_masks`).

--------------------------------------------------------------------------
WHAT PARTED THE TWO RUNS
--------------------------------------------------------------------------
**A point's holders** are the rules of its true queue undefeated on it in the
run that decides it right. **Its takers** are the rules of other queues
undefeated on it in the run that does not. An impasse has no taker.

**Each holder and each taker is classed by its birth against the other run of
the pair.** Every rule of a base was born of its escalation's first-call draft,
its queue and its conditions (gate 1).
- **the notice**: its ticket escalated in both runs, and the two first calls
  were sent different messages. In this plan only the notice parts two first
  calls at one ticket: v1r's carried it, at a reported error;
- **drawn**: the two first calls were sent the same messages, and the other run
  drew a draft of another queue or another extension;
- **drawn alike**: the same messages, and the other run drew the same queue and
  extension;
- **one run alone**: its ticket escalated in its run and not in the other.

A birth drawn alike does not part the runs: the other run drew the same rule,
and what differs lies after the first call, in the round, the sides and the
base. **A point's parting births** are its holders and takers of the other three
classes.
- **A point is the notice's** when every one of its parting births is of the
  notice; **drawn**, likewise; **the path's** when every one is of one run alone;
  **downstream** when it has none; and **mixed** otherwise.
- **The notice is among a point's parting births** when one of them is of the
  notice, and likewise for the other two.

**The path, one step up.** For every parting birth of one run alone that stands
on at least a tenth of its pair's gain or loss, what met its ticket in the other
run: the row's outcome, the rule that decided it, that rule's birth, its class
against the first run, and whether its first call carried the notice.

--------------------------------------------------------------------------
THE PROMPTS' DRAWS
--------------------------------------------------------------------------
**A prompt** is a first call's messages, byte for byte. **A draw** is one answer
to one prompt: an escalation's first call in a loop, or one ask. Every draw
pooled here was asked under `PLAN_REPORTED.md`'s request: the model,
temperature 0, reasoning at high effort, 16,000 tokens, and DeepInfra's fp8
endpoint with no fallback. The records that hold draws of the two texts the six
runs sent at a first call:
- **v2b's paragraph at a ticket, `v`**: the first calls of `PLAN_PLACEMENT.md`'s
  smoke run, bridge (its DeepInfra half) and six runs, of `PLAN_WHOLE.md`'s smoke
  run and v1c runs, of `PLAN_IMPASSE.md`'s smoke run and six runs away from v1n's
  impasses, and of this plan's smoke run and six runs away from v1r's reported
  errors; and arm `v` of the sessions of `PLAN_HALVES.md`, `PLAN_CAUSE.md` and
  `PLAN_DECIDED.md`;
- **the notice at a ticket, filled with a decision, `n`**: v1r's first calls at
  its reported errors, in its runs and the smoke run, and arm `d` of
  `PLAN_DECIDED.md`'s sessions, at its frozen errors.

**Left out**, as `impasse/draws.py` leaves them: an answer that failed, that is
not an object, or that another provider served; and an answer kept after a retry
for a failed parse. v1d's first calls, v1n's at its impasses and the asks' other
arms sent other texts.

**For every parting birth drawn**, the draws of its prompt over every record:
how many; how many of its queue; how many of its queue whose extension holds
every point of the gain or loss it stands on; and how many drew its queue and
extension. And the other run's draft at the same prompt.

--------------------------------------------------------------------------
THE PARTS' OWN TICKETS
--------------------------------------------------------------------------
`IDEAS.md`'s measure: how often each arm's first call cuts where the losses lie.
For every pair and every part holding at least a tenth of the pair's gain, every
first call each run of the pair sent at a ticket the part's rule governs, with
its cause, Stage C's class and its prompt's **pool**:
- a first call with `v`'s bytes: every draw of those bytes;
- a first call that carried the notice: every draw of the notice at its ticket,
  whatever decision it named, v1r's and `PLAN_DECIDED.md`'s arm `d`'s. The
  draws of its own bytes are reported beside it.

**A pool's share whole** is, of its right-queue draws, the share whole by Stage
C's class: the draft names the governing rule's queue and its extension holds
the part. **A run's mean share whole at a part** is the mean over its first
calls at the part's tickets of their pools' shares, each first call weighed
alike, a pool with no right-queue draw left out.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. **The bases are the runs'.** Every run's final base, replayed, decides
     Stage C's `space(B)`, and every rule of it was born at an escalation of the
     run whose first call drafted its queue and conditions.
  2. **The gap is Stage C's.** In every pair the gain less the loss is the pair's
     difference in `space(B)` times 134,400, and in every run the ways partition
     every queue's points.
  3. **The messages.** v1c's first calls carried no notice. v1r's carried it at
     exactly its reported errors, each naming the record's decision at the case,
     the rule written as the record keeps it. `v`'s bytes are the same under
     every builder that sent them, at every ticket pooled; every ask's digest is
     its builder's; the bridge's digests are `v`'s; and `PLAN_DECIDED.md`'s arm
     `d` is the notice filled with its frozen error, byte for byte.
  4. **The request and the provider.** Every record pooled kept
     `PLAN_REPORTED.md`'s request, no answer pooled was served by another
     provider, and every first call of the six runs is its escalation's round 0,
     asked once.
  5. **The classes are the records'.** The six runs' first-call classes are
     Stage C's, case by case.

It refuses to write if any gate fails, and while the plan is unsigned, like
every writer of the package. `--dry-run` runs the gates, prints pass or fail
alone, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
  G1. **`H04`'s gain is the notice's.** Under run 2's draws, the notice is among
      the parting births on at least half of the gain's points in `H04`'s part.
  G2. **`H01`'s gain is not.** Under run 3's draws, the notice is among the
      parting births on less than half of the gain's points in `H01`'s part.
  G3. **The path runs through most of the gain.** Under each of run 2's and run
      3's draws, a birth of one run alone is among the parting births on at
      least half of the gain's points.
  G4. **At `H01`'s tickets the notice did not make the part whole more often.**
      Under run 3's draws, v1r r3's mean share whole at `H01`'s tickets less v1c
      r3's is below 1/10.
  G5. **At `H04`'s tickets it did.** Under run 2's draws, v1r r2's mean share
      whole at `H04`'s tickets less v1c r2's is at least 1/10.

A share or a mean over nothing has no value, and a clause that reads one fails.

**The drafter's account.**
- **G1, trusted most.** `FINDINGS_REPORTED.md` tables every escalation at the
  rarest queue's tickets. Under run 2's draws v1r r2 escalated at three of
  `H04`'s: at 954 and 1951 as reported errors, its first calls carrying the
  notice, and at 982 as a conflict. v1c r2 escalated at 954 and 1951, as
  reported errors, with v2b's paragraph. So v1r r2's births at 954 and 1951 are
  the notice's, its first call at 1951 wrote the region whole, and its base lost
  200 of the part's points. Where those births stand on the gain, the notice is
  among its parting births, whatever else is.
- **G2, the bet.** Both runs cut `H01`'s region at case 44, and v1c r3 wrote it
  whole at three later first calls, born, and still lost 8,400 of its points. A
  quarter of the part is the size of one tier's severities 3 and 4, which
  `PLAN_WHOLE.md`'s v1c bases lost to a rule of `T2_TECHNICAL` drafted at a
  ticket of `H03` that dropped the tier (`whole/security.py`). It is also the
  size of the part's severity 1, which the layer below's rules cross. Either
  way the drafter expects what takes those points in v1c r3 to be a rule of
  another queue born at a ticket of another part, which v1r r3 met as a
  decision, or drew otherwise from v2b's paragraph. The notice parts the runs
  there only if that ticket was a reported error in v1r r3, or if what holds the
  points in v1r r3 was born under the notice. A base that decides a ticket of
  `H03` as `SECURITY_INCIDENT` is reported at half the draws, so the bet can
  fail.
- **G3.** A pair's bases part at the first escalation whose draft differs, and a
  later ticket can meet another base. v1r r3 escalated 48 times and v1c r3 57;
  v1r r2 56 times and v1c r2 60. The drafter expects a birth whose ticket
  escalated in one run alone to stand on most of each pair's gain, as
  `impasse/lost.py`'s Q2 found such births on most of v1c r1's gap in `H04`'s
  part.
- **G4.** Where the rule that decided crosses the region, the notice was whole
  no more often in the loop: 25 of 66 under v1r, pooled, and 26 of 74 under v1c
  (`RP-a`). v1c r3's later first calls at `H01`'s tickets drew the region whole
  three times, and both runs cut it at case 44. The drafter expects v1r r3's
  first calls there to be no more often whole.
- **G5.** Asked alone at the rarest queue's seven tickets, the rule notice wrote
  the region whole in 33 of 42 answers and v2b's paragraph in 20 (`DE-g`). A
  notice's pool at those tickets holds those answers, and the drafter expects
  v1r r2's mean to clear v1c r2's by a tenth.

**What the drafter had seen**:
- `FINDINGS_REPORTED.md` whole, and the items `STATUS.md` and `IDEAS.md` carry
  on `PLAN_REPORTED.md`, `PLAN_DECIDED.md` and `PLAN_IMPASSE.md`, with the
  agent's own notes of the thread, which quote Stage C's table;
- the code of `impasse/draws.py` and `impasse/lost.py`, `channel/lost.py`'s
  `ways` and `winners`, `reported/protocol.py`, `reported/references.py`'s
  `drafts_of` and `lost_by_causes`, `reported/gates.py`'s `rendered`,
  `decided/prompts.py`, the helpers this module calls, and
  `manual/texts/rules.txt`;
- the field names of a loop record, read in this plan's `loop_smoke.json`, and
  that its 19 born rules are their first calls' drafts; the keys of
  `score.json`, and the form of a run's `space` and first drafts, with no value
  read; the keys of a row of `PLAN_DECIDED.md`'s, `PLAN_HALVES.md`'s and
  `PLAN_CAUSE.md`'s sessions.

**What the drafter had not seen**: any rule, edge, escalation, row or decision
of the six runs beyond what `FINDINGS_REPORTED.md` tables; any draw of any record
beyond what that record and `impasse/draws.py`'s docstring quote; `score.json`'s
values; and `results_reported/gain.json`, which did not exist.

The dry run ran before the expectation was committed, and printed pass or fail
alone.

--------------------------------------------------------------------------
ADDED AFTER THE FIRST RUN: WHERE THE NOTICE PARTED THE RUNS, AND THE TWO PROMPTS THERE
--------------------------------------------------------------------------
The first run found the notice among the parting births on nearly every point
of the gain under run 2's and run 3's draws, and no parting birth drawn. A birth
of the notice says that the two runs' first calls at its ticket were sent
different messages, not that the notice made them draw differently: one
prompt's draw is wide (`impasse/draws.py`). Read after the run, at case 19 both
runs of run 3's pair met a reported error. v1c's first call drew
`T2_TECHNICAL` for the keyword's free tier at severity 3 or more, and v1r's,
told the decision, drew it for the whole keyword. Case 394 then escalated in v1c
r3 alone, and its draft is the taker that stands on `H01`'s points. So this part
reads:
- **each birth of the notice, split**: whether the other run's first call at its
  ticket drew the same queue and extension, *the notice, drawn alike*, or not,
  *the notice, another draft*; and every pair's gain and loss recounted with a
  birth of the notice drawn alike parting nothing, as a birth drawn alike does;
- **the two prompts where the notice parted the runs**: at the ticket of every
  parting birth of the notice that stands on at least a tenth of its pair's gain
  or loss, and at every ticket one step up whose decider is a birth of the
  notice that decided its case right, each run's draft and two pools. One is every draw of `v`'s bytes at the
  ticket, which v1c sent; the other every draw of the notice at the ticket, which
  v1r sent, with the draws of v1r's own bytes beside. For each pool: its draws,
  those of the right queue and those whole; those that drew v1c's draft and those
  that drew v1r's; and, for each parting birth at the ticket, those of its queue
  holding every point it stands on, and for a ticket one step up, those of the
  stepped-up case's true queue holding that case's point;
- **the conflicts the gap's points stand in**: for every part holding at least a
  tenth of a pair's gain or loss, in the run that loses its points, every pair of
  a rule of the part's queue and a rule of another queue undefeated together on
  them, with every edge between them in the run's log and its verdict; for a pair
  no edge names, the later rule's round (`impasse/lost.py`'s `why_untried`).

It was written after the five clauses above had been read. It carries no
expectation and moves no clause.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Asked for by Sergi on 2026-12-03, after Stage C. The expectation
above was written and committed before the reading ran. Not a signed row, not on
`STATUS.md`'s scoreboard, not a calibration event. Zero API calls.

Usage:  python3 -m reported.gain --dry-run   # gates 1 to 5; writes nothing
        PYTHONHASHSEED=0 python3 -m reported.gain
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

from blind import rows as brows
from cause import prompts as CPR
from channel import lost as L
from decided import errors as d_errors
from decided import plan as decided_plan
from decided import prompts as DPR
from halves import prompts as HPR
from impasse import draws as ID
from impasse import lost as IL
from impasse import notice as NO
from impasse import protocol as im_protocol
from manual import instrument as MI
from placement import cost as PC
from placement import oncall as PO
from placement import plan as pl_plan
from reasoned_loop import governed as gv
from reasoned_loop import protocol as LP
from reuse import structure as st
from whole import paragraph as WP

from . import gates as RG
from . import plan, protocol
from . import references as R

F = Fraction
V, N = "v", "n"                          # v2b's paragraph; the notice, filled
LOOP, ASK, BRIDGE = "loop", "ask", "bridge"
WHOLE = NO.WHOLE
ERROR = plan.ERROR
TOTAL = 134_400

# A birth, against the other run of its pair.
NOTICE, DRAWN, ALIKE, ALONE = "the_notice", "drawn", "drawn_alike", "one_run_alone"
BIRTH_CLASSES = (NOTICE, DRAWN, ALIKE, ALONE)
PARTING = (NOTICE, DRAWN, ALONE)
# A point of the gain, by its parting births.
P_NOTICE, P_DRAWN, P_PATH, DOWNSTREAM, MIXED = (
    "the_notice", "drawn", "the_path", "downstream", "mixed")
POINT_CLASSES = (P_NOTICE, P_DRAWN, P_PATH, DOWNSTREAM, MIXED)
ONLY = {NOTICE: P_NOTICE, DRAWN: P_DRAWN, ALONE: P_PATH}

HOLDER, TAKER = "holder", "taker"
PAIRS = (1, 2, 3)

# The expectation's lines, and the share a part or a birth needs to be read.
HALF = F(1, 2)
TENTH = F(1, 10)
G1_RUN, G1_PART = 2, "H04"
G2_RUN, G2_PART = 3, "H01"
G3_RUNS = (2, 3)
PART_SHARE = F(1, 10)
STEP_UP_SHARE = F(1, 10)

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-03, after Stage C. The expectation in the "
    "module's docstring was written and committed before the reading ran. Not a signed row; "
    "no verdict moves.")
ADDED = (
    "Added after the first run, after its five clauses were read: each birth of the notice split "
    "by whether the other run drew the same draft, the gap recounted so, the two prompts' draws "
    "where the notice parted the runs, and the conflicts the gap's points stand in. No "
    "expectation; no clause moves.")

jsonable = NO.jsonable


def record_path() -> Path:
    return plan.OUT / "gain.json"


def load(path: Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


def ratio(part: int, whole: int) -> Fraction | None:
    return F(part, whole) if whole else None


def world() -> tuple:
    return R._world()


# ---------------------------------------------------------------------------
# The prompts
# ---------------------------------------------------------------------------

def decision_of(rec: dict, entry: dict) -> protocol.Decision:
    """The decision a `notice_at` entry names, its rule's conditions read off
    the run's rules."""
    rule = next(r for r in rec["rules"] if r["rule_id"] == entry["rule_id"])
    return protocol.Decision(entry["queue"], entry["rule_id"],
                             tuple((c["attr"], c["op"], c["value"])
                                   for c in rule["conditions"]))


def named_at(rec: dict) -> dict[int, dict]:
    """v1r's notice entries by case; v1n's `notice_at` holds cases alone, and
    names no decision."""
    return {x["idx"]: x for x in rec.get("notice_at") or [] if isinstance(x, dict)}


def dumped(messages: list[dict[str, str]]) -> str:
    return json.dumps(messages, ensure_ascii=False)


def digest(messages: list[dict[str, str]]) -> str:
    """A prompt's digest: its messages, in their order, as `impasse/lost.py`'s
    `first_messages` hashes them."""
    return hashlib.sha256(dumped(messages).encode()).hexdigest()[:16]


@lru_cache(maxsize=None)
def _v(ticket: int) -> str:
    return dumped(protocol.messages_for(MI.corpus()[ticket]))


def v_messages(ticket: int) -> list[dict[str, str]]:
    """v1c's first call at a ticket: v2b's paragraph, which no base moves."""
    return json.loads(_v(ticket))


@lru_cache(maxsize=None)
def v_digest(ticket: int) -> str:
    return hashlib.sha256(_v(ticket).encode()).hexdigest()[:16]


def n_messages(ticket: int, decision: protocol.Decision) -> list[dict[str, str]]:
    """v1r's first call at a reported error, the notice filled with `decision`."""
    return protocol.messages_for(MI.corpus()[ticket], decision=decision)


def loop_text(rec: dict, esc: dict) -> str | None:
    """The text a loop's first call sent: `v`, `n`, or None for another text."""
    prot, idx = rec["protocol"], esc["idx"]
    if prot in ("v1b", "v1c"):
        return V
    if prot == "v1n":
        return None if idx in set(x for x in rec.get("notice_at") or []
                                   if isinstance(x, int)) else V
    if prot == "v1r":
        return N if idx in named_at(rec) else V
    return None                                   # v1d sends T1


def first_digest(rec: dict, esc: dict) -> str | None:
    """The digest of a loop's first call's messages, rebuilt, for `v` and `n`."""
    text = loop_text(rec, esc)
    if text == V:
        return v_digest(esc["idx"])
    if text == N:
        return digest(n_messages(esc["idx"], decision_of(rec, named_at(rec)[esc["idx"]])))
    return None


# ---------------------------------------------------------------------------
# The draws
# ---------------------------------------------------------------------------

def loop_records() -> dict[str, tuple[str, dict]]:
    """Every loop record under the request, by name: its plan and its record."""
    out = ID.loop_records()
    out["reported/smoke"] = ("reported", load(plan.smoke_path()))
    for arm, rep in plan.schedule():
        out[f"reported/{plan.tag(arm, rep)}"] = ("reported", load(plan.run_path(arm, rep)))
    return out


def ask_records() -> dict[str, tuple[str, dict]]:
    out = ID.ask_records()
    for s in decided_plan.SESSIONS:
        out[f"decided/{s}"] = ("decided", load(decided_plan.ask_path(s)))
    return out


ASK_ARMS = {"halves": {V: V}, "cause": {V: V}, "decided": {V: V, "d": N}}
BUILDERS = {"halves": HPR, "cause": CPR, "decided": DPR}


@lru_cache(maxsize=None)
def _ask(key: str, arm: str, ticket: int, rep: int) -> str:
    return dumped(BUILDERS[key].ask(arm, ticket, MI.corpus()[ticket], rep).messages())


def ask_messages(key: str, arm: str, ticket: int, rep: int = 0) -> list[dict[str, str]]:
    return json.loads(_ask(key, arm, ticket, rep))


def ask_digest(key: str, arm: str, ticket: int, rep: int = 0) -> str:
    return hashlib.sha256(_ask(key, arm, ticket, rep).encode()).hexdigest()[:16]


def a_draw(source: str, plan_key: str, name: str, text: str, ticket: int, dig: str,
           payload: dict, **where) -> dict[str, Any]:
    return {"source": source, "plan": plan_key, "record": name, "text": text,
            "ticket": ticket, "digest": dig, "payload": payload, **where}


def every_draw(loops: dict[str, tuple[str, dict]], asks: dict[str, tuple[str, dict]],
               bridge: dict) -> tuple[list[dict], dict[str, int]]:
    """Every draw of `v` or `n`, keyed by its prompt's digest; and what was left
    out, by reason."""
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
            out.append(a_draw(LOOP, key, name, text, esc["idx"], first_digest(rec, esc),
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
                          v_digest(a["idx"]), a["payload"]))
    return out, dropped


@lru_cache(maxsize=None)
def _shape(ticket: int, payload_json: str) -> tuple:
    payload = json.loads(payload_json)
    space = MI.space()
    cls = WP.classed(ticket, payload)
    return payload.get("action"), PO.draft_ext(payload, space), cls, NO.kind(cls)


def shape(x: dict) -> dict[str, Any]:
    """A draw's queue, extension, class and kind."""
    action, ext, cls, k = _shape(x["ticket"], json.dumps(x["payload"], sort_keys=True))
    return {"action": action, "ext": ext, "class": cls, "kind": k}


def by_digest(draws: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for x in draws:
        out.setdefault(x["digest"], []).append(x)
    return out


def notice_at_ticket(draws: list[dict]) -> dict[int, list[dict]]:
    out: dict[int, list[dict]] = {}
    for x in draws:
        if x["text"] == N:
            out.setdefault(x["ticket"], []).append(x)
    return out


def whole_share(pool: list[dict]) -> dict[str, Any]:
    kinds = [shape(x)["kind"] for x in pool]
    right = [k for k in kinds if k is not None]
    held = sum(1 for k in right if k == WHOLE)
    return {"draws": len(pool), "right_queue": len(right), "whole": held,
            "share": ratio(held, len(right))}


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------

def read_run(rec: dict) -> dict[str, Any]:
    """A run's final base and what every reading of it shares."""
    engine = MI.final_engine(rec)
    escs = {e["idx"]: e for e in rec["escalations"]}
    drafts = {}
    for idx, esc in escs.items():
        payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
        drafts[idx] = (payload.get("action"), PO.draft_ext(payload, MI.space()))
    return {"record": rec, "engine": engine, "und": brows.undefeated_masks(engine),
            "action": {r.rule_id: r.action for r in engine.rules},
            "born": {r.rule_id: r.born_at for r in engine.rules},
            "escalations": escs, "drafts": drafts,
            "digests": {idx: first_digest(rec, esc) for idx, esc in escs.items()},
            "notice": named_at(rec),
            "rows": {r["idx"]: r for r in rec["records"]},
            "right": MI.right_mask(engine)}


def birth_class(idx: int, mine: dict[str, Any], other: dict[str, Any]) -> str:
    """A birth at case `idx` of one run, against the other run of its pair."""
    if idx not in other["escalations"]:
        return ALONE
    if mine["digests"][idx] != other["digests"][idx]:
        return NOTICE
    if mine["drafts"][idx] == other["drafts"][idx]:
        return ALIKE
    return DRAWN


def classes_of(mine: dict[str, Any], other: dict[str, Any]) -> dict[str, str]:
    return {rid: birth_class(b, mine, other) for rid, b in mine["born"].items()}


# ---------------------------------------------------------------------------
# The gap
# ---------------------------------------------------------------------------

def the_ways(run: dict[str, Any], points: int) -> dict[str, int]:
    """How a run loses the given points, by `channel/lost.py`'s ways for each
    point's true queue."""
    out = {"impasse": 0, "conflict": 0, "unwritten": 0, "by_edge": 0, "by_containment": 0,
           "right": 0}
    for q, t in MI.space_truth().items():
        m = t & points
        if not m:
            continue
        w = L.ways(run["engine"], t, q)
        for k in out:
            out[k] += (w[k] & m).bit_count()
    return out


def parting(win: dict[str, Any], lose: dict[str, Any], gap: int,
            win_classes: dict[str, str], lose_classes: dict[str, str]) -> dict[str, Any]:
    """The gap's points by their parting births: the winning run's holders and
    the losing run's takers, each classed against the other run."""
    truth = MI.space_truth()
    by_class = {c: 0 for c in BIRTH_CLASSES}
    rules = []
    for rid, m in win["und"].items():
        pts = m & truth.get(win["action"][rid], 0) & gap
        if pts:
            by_class[win_classes[rid]] |= pts
            rules.append({"side": HOLDER, "rule_id": rid, "action": win["action"][rid],
                          "born_at": win["born"][rid], "class": win_classes[rid], "_m": pts})
    for rid, m in lose["und"].items():
        pts = m & gap & ~truth.get(lose["action"][rid], 0)
        if pts:
            by_class[lose_classes[rid]] |= pts
            rules.append({"side": TAKER, "rule_id": rid, "action": lose["action"][rid],
                          "born_at": lose["born"][rid], "class": lose_classes[rid],
                          "_m": pts})
    return {"by_class": by_class, "points": point_classes(gap, by_class), "rules": rules}


def point_classes(gap: int, by_class: dict[str, int]) -> dict[str, int]:
    """The gap's points as masks: each class's alone, downstream, mixed, and each
    parting class among."""
    n, d, p = by_class[NOTICE] & gap, by_class[DRAWN] & gap, by_class[ALONE] & gap
    out = {P_NOTICE: n & ~d & ~p, P_DRAWN: d & ~n & ~p, P_PATH: p & ~n & ~d,
           DOWNSTREAM: gap & ~(n | d | p)}
    covered = 0
    for m in out.values():
        covered |= m
    out[MIXED] = gap & ~covered
    out.update({"notice_among": n, "drawn_among": d, "alone_among": p})
    return out


def counted(masks: dict[str, int], within: int | None = None) -> dict[str, int]:
    return {k: (m if within is None else m & within).bit_count() for k, m in masks.items()}


def mixes(gap: int, by_class: dict[str, int]) -> dict[str, int]:
    """The mixed points by the parting classes among them."""
    out: dict[str, int] = {}
    n, d, p = by_class[NOTICE], by_class[DRAWN], by_class[ALONE]
    for name, keep in (("notice+drawn", n & d & ~p), ("notice+alone", n & p & ~d),
                       ("drawn+alone", d & p & ~n), ("all three", n & d & p)):
        out[name] = (gap & keep).bit_count()
    return out


def by_part(gap: int, masks: dict[str, int]) -> dict[str, int]:
    return {g: (gap & m).bit_count() for g, m in masks.items() if gap & m}


def step_up(rule: dict[str, Any], mine: dict[str, Any], other: dict[str, Any],
            other_classes: dict[str, str]) -> dict[str, Any]:
    """What met a birth's ticket in the other run, which never escalated it."""
    idx = rule["born_at"]
    row = other["rows"].get(idx, {})
    decider = row.get("winner_id")
    b = other["born"].get(decider) if decider else None
    return {"rule_id": rule["rule_id"], "side": rule["side"], "born_at": idx,
            "cause_here": mine["escalations"][idx]["kind"],
            "other_outcome": row.get("outcome"), "other_predicted": row.get("predicted"),
            "other_correct": row.get("correct"), "other_decided_by": decider,
            "decider_born_at": b,
            "decider_class": other_classes.get(decider) if decider else None,
            "decider_birth_cause": (other["escalations"].get(b) or {}).get("kind")
            if b is not None else None,
            "decider_birth_carried_the_notice": b in other["notice"] if b is not None else None}


def read_side(win: dict[str, Any], lose: dict[str, Any], gap: int, masks: dict[str, int],
              win_classes: dict[str, str], lose_classes: dict[str, str]) -> dict[str, Any]:
    """One side of a pair's gap: its parts, its ways in the losing run, its
    points by class, and its parting births."""
    part = parting(win, lose, gap, win_classes, lose_classes)
    total = gap.bit_count()
    rules = []
    for r in sorted(part["rules"], key=lambda r: (-r["_m"].bit_count(), r["born_at"])):
        row = {k: v for k, v in r.items() if k != "_m"}
        row["points"] = r["_m"].bit_count()
        row["points_by_part"] = by_part(r["_m"], masks)
        if r["class"] == ALONE and total and F(row["points"], total) >= STEP_UP_SHARE:
            mine, other = (win, lose) if r["side"] == HOLDER else (lose, win)
            oc = lose_classes if r["side"] == HOLDER else win_classes
            row["step_up"] = step_up(r, mine, other, oc)
        rules.append(row)
    return {"points": total, "by_part": by_part(gap, masks),
            "ways_in_the_losing_run": the_ways(lose, gap),
            "by_class": counted(part["points"]), "mixes": mixes(gap, part["by_class"]),
            "by_class_by_part": {g: counted(part["points"], m)
                                 for g, m in masks.items() if gap & m},
            "rules": rules, "_points": part["points"], "_rules": part["rules"]}


def read_pair(k: int, c: dict[str, Any], r: dict[str, Any],
              masks: dict[str, int]) -> dict[str, Any]:
    """Under run k's draws: the gain (v1r right, v1c not) and the loss."""
    cc, rc = classes_of(c, r), classes_of(r, c)
    gain, loss = r["right"] & ~c["right"], c["right"] & ~r["right"]
    return {"pair": k, "gain": read_side(r, c, gain, masks, rc, cc),
            "loss": read_side(c, r, loss, masks, cc, rc),
            "net": gain.bit_count() - loss.bit_count(),
            "classes": {"v1c": dict(sorted(_count(cc).items())),
                        "v1r": dict(sorted(_count(rc).items()))},
            "_classes": {"v1c": cc, "v1r": rc}, "_gain": gain, "_loss": loss}


def _count(classes: dict[str, str]) -> dict[str, int]:
    out = {c: 0 for c in BIRTH_CLASSES}
    for v in classes.values():
        out[v] += 1
    return out


# ---------------------------------------------------------------------------
# The prompts' draws, at the parting births drawn
# ---------------------------------------------------------------------------

def at_the_prompt(rule: dict[str, Any], mine: dict[str, Any], other: dict[str, Any],
                  pools: dict[str, list[dict]]) -> dict[str, Any]:
    """A drawn parting birth's prompt: its draws over every record."""
    idx = rule["born_at"]
    pool = pools.get(mine["digests"][idx], [])
    pts = rule["_m"]
    shapes = [shape(x) for x in pool]
    action, ext = mine["drafts"][idx]
    o_action, o_ext = other["drafts"][idx]
    return {"rule_id": rule["rule_id"], "side": rule["side"], "born_at": idx,
            "action": action, "points": pts.bit_count(),
            "draws": len(pool), "of_its_queue": sum(1 for s in shapes if s["action"] == action),
            "of_its_queue_holding_its_points": sum(
                1 for s in shapes if s["action"] == action and s["ext"] is not None
                and pts & s["ext"] == pts),
            "its_draft_again": sum(1 for s in shapes if (s["action"], s["ext"]) == (action, ext)),
            "the_other_runs_draft": {"action": o_action,
                                     "holds_the_points": o_ext is not None and o_action == action
                                     and pts & o_ext == pts,
                                     "drawn_again": sum(1 for s in shapes
                                                        if (s["action"], s["ext"])
                                                        == (o_action, o_ext))},
            "records": sorted({x["record"] for x in pool})}


def drawn_prompts(pair: dict[str, Any], c: dict[str, Any], r: dict[str, Any],
                  pools: dict[str, list[dict]]) -> dict[str, list[dict]]:
    out = {}
    for side, (win, lose) in (("gain", (r, c)), ("loss", (c, r))):
        rows = []
        for rule in pair[side]["_rules"]:
            if rule["class"] != DRAWN:
                continue
            mine, other = (win, lose) if rule["side"] == HOLDER else (lose, win)
            rows.append(at_the_prompt(rule, mine, other, pools))
        out[side] = sorted(rows, key=lambda x: (-x["points"], x["born_at"]))
    return out


# ---------------------------------------------------------------------------
# The parts' own tickets
# ---------------------------------------------------------------------------

def first_calls_at(run: dict[str, Any], part: str, pools: dict[str, list[dict]],
                   notices: dict[int, list[dict]]) -> list[dict[str, Any]]:
    """A run's first calls at the tickets a part's rule governs, each with its
    pool's share whole."""
    out = []
    for idx in sorted(run["escalations"]):
        if run["rows"][idx].get("truth_rule") != part:
            continue
        esc = run["escalations"][idx]
        text = loop_text(run["record"], esc)
        own = whole_share(pools.get(run["digests"][idx], []))
        pool = own if text == V else whole_share(notices.get(idx, []))
        payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
        out.append({"idx": idx, "cause": esc["kind"], "text": text,
                    "class": WP.classed(idx, payload), "verdict": esc.get("verdict"),
                    "pool": pool, "own_bytes": own})
    return out


def mean_share(calls: list[dict[str, Any]]) -> Fraction | None:
    xs = [c["pool"]["share"] for c in calls if c["pool"]["share"] is not None]
    return sum(xs, F(0)) / len(xs) if xs else None


def parts_read(pair: dict[str, Any], c: dict[str, Any], r: dict[str, Any],
               masks: dict[str, int], pools, notices) -> dict[str, Any]:
    """Every part holding at least a tenth of the pair's gain."""
    gain = pair["_gain"]
    total = gain.bit_count()
    out = {}
    for g, m in masks.items():
        pts = (gain & m).bit_count()
        if not total or F(pts, total) < PART_SHARE:
            continue
        out[g] = {**part_row(g, pts, c, r, pools, notices), "a_tenth_of_the_gain": True}
    return out


def part_row(g: str, pts: int, c, r, pools, notices) -> dict[str, Any]:
    fc, fr = first_calls_at(c, g, pools, notices), first_calls_at(r, g, pools, notices)
    mc, mr = mean_share(fc), mean_share(fr)
    return {"gain_points": pts, "v1c": {"first_calls": fc, "mean_share_whole": mc},
            "v1r": {"first_calls": fr, "mean_share_whole": mr},
            "v1r_less_v1c": None if None in (mc, mr) else mr - mc}


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def among_in_part(pair: dict[str, Any], masks: dict[str, int], part: str,
                  key: str) -> dict[str, Any]:
    m = pair["_gain"] & masks[part]
    among = pair["gain"]["_points"][key] & m
    return {"points": m.bit_count(), "among": among.bit_count(),
            "share": ratio(among.bit_count(), m.bit_count())}


def expectation(pairs: dict[int, dict[str, Any]], masks: dict[str, int],
                parts: dict[int, dict[str, Any]]) -> list[dict[str, Any]]:
    g1 = among_in_part(pairs[G1_RUN], masks, G1_PART, "notice_among")
    g2 = among_in_part(pairs[G2_RUN], masks, G2_PART, "notice_among")
    g3 = {k: {"points": pairs[k]["gain"]["points"],
              "among": pairs[k]["gain"]["by_class"]["alone_among"],
              "share": ratio(pairs[k]["gain"]["by_class"]["alone_among"],
                             pairs[k]["gain"]["points"])} for k in G3_RUNS}
    g4 = part_gap(parts, G2_RUN, G2_PART)
    g5 = part_gap(parts, G1_RUN, G1_PART)
    return [
        {"clause": "G1", "what": "under run 2's draws, the notice is among the parting births "
                                 "on at least half of the gain's points in H04's part",
         "reading": g1, "holds": g1["share"] is not None and g1["share"] >= HALF},
        {"clause": "G2", "what": "under run 3's draws, the notice is among the parting births "
                                 "on less than half of the gain's points in H01's part",
         "reading": g2, "holds": g2["share"] is not None and g2["share"] < HALF},
        {"clause": "G3", "what": "under each of run 2's and run 3's draws, a birth of one run "
                                 "alone is among the parting births on at least half of the "
                                 "gain's points",
         "reading": g3, "holds": all(x["share"] is not None and x["share"] >= HALF
                                     for x in g3.values())},
        {"clause": "G4", "what": "under run 3's draws, v1r r3's mean share whole at H01's "
                                 "tickets less v1c r3's is below 1/10",
         "reading": g4, "holds": g4["difference"] is not None and g4["difference"] < TENTH},
        {"clause": "G5", "what": "under run 2's draws, v1r r2's mean share whole at H04's "
                                 "tickets less v1c r2's is at least 1/10",
         "reading": g5, "holds": g5["difference"] is not None and g5["difference"] >= TENTH},
    ]


def part_gap(parts: dict[int, dict[str, Any]], k: int, part: str) -> dict[str, Any]:
    """A part's mean shares whole, read whether or not it holds a tenth of the
    pair's gain."""
    row = parts[k]["by_name"].get(part)
    if row is None:
        return {"v1c": None, "v1r": None, "difference": None}
    return {"v1c": row["v1c"]["mean_share_whole"], "v1r": row["v1r"]["mean_share_whole"],
            "difference": row["v1r_less_v1c"]}


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def bases_ok(runs: dict[str, dict[str, Any]], stage_c: dict[str, Any]) -> bool:
    if not runs:
        return False
    for t, run in runs.items():
        space = F(stage_c[t]["space"]["fraction"])
        if F(run["right"].bit_count(), TOTAL) != space:
            return False
        rules = {x["rule_id"]: x for x in run["record"]["rules"]}
        for rid, b in run["born"].items():
            esc = run["escalations"].get(b)
            if esc is None or esc.get("rule_id") != rid or esc.get("verdict") != L.BORN:
                return False
            payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
            if (payload.get("action"), payload.get("conditions")) != (
                    rules[rid]["action"], rules[rid]["conditions"]):
                return False
    return True


def gap_ok(pairs: dict[int, dict[str, Any]], runs: dict[str, dict[str, Any]],
           stage_c: dict[str, Any]) -> bool:
    if not pairs:
        return False
    for k, p in pairs.items():
        diff = (F(stage_c[plan.tag("v1r", k)]["space"]["fraction"])
                - F(stage_c[plan.tag("v1c", k)]["space"]["fraction"]))
        if F(p["net"], TOTAL) != diff:
            return False
    for run in runs.values():
        for q, t in MI.space_truth().items():
            if not L.partitions(L.ways(run["engine"], t, q), t):
                return False
    return True


def notices_ok(runs: dict[str, dict[str, Any]]) -> bool:
    if not any(run["notice"] for run in runs.values()):
        return False
    for t, run in runs.items():
        rec = run["record"]
        errors = sorted(i for i, e in run["escalations"].items() if e["kind"] == ERROR)
        if rec["protocol"] == "v1c":
            if rec.get("notice_at"):
                return False
            continue
        if sorted(run["notice"]) != errors:
            return False
        rules = {x["rule_id"]: x for x in rec["rules"]}
        for idx, x in run["notice"].items():
            row = run["rows"][idx]
            if (x["queue"], x["rule_id"]) != (row["engine_action"], row["engine_rule"]):
                return False
            if x["rule"] != RG.rendered(rules[x["rule_id"]]):
                return False
    return True


def tickets_pooled(draws: list[dict]) -> list[int]:
    return sorted({x["ticket"] for x in draws if x["text"] == V})


def v_bytes_ok(draws: list[dict]) -> bool:
    """`v`'s bytes are the same under every builder that sent them."""
    asked = {(x["plan"], x["ticket"]) for x in draws if x["source"] == ASK and x["text"] == V}
    cases = MI.corpus()
    if not asked or not tickets_pooled(draws):
        return False
    for t in tickets_pooled(draws):
        mine = v_messages(t)
        if mine != LP.messages_for(cases[t]) or mine != im_protocol.messages_for(
                cases[t], impasse=False):
            return False
    for key, t in asked:
        if ask_digest(key, V, t) != v_digest(t):
            return False
    return True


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


def decided_d_ok() -> bool:
    """`PLAN_DECIDED.md`'s arm `d` is the notice filled with its frozen error."""
    for ticket, (_, _, rid, queue, conditions) in sorted(d_errors.ERRORS.items()):
        d = protocol.Decision(queue, rid, tuple(tuple(c) for c in conditions))
        if digest(n_messages(ticket, d)) != ask_digest("decided", "d", ticket):
            return False
    return bool(d_errors.ERRORS)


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
    for run in runs.values():
        for esc in run["escalations"].values():
            c0 = (esc.get("calls") or [{}])[0]
            if c0.get("round") != 0 or c0.get("retries"):
                return False
    return True


def classes_ok(runs: dict[str, dict[str, Any]], stage_c: dict[str, Any]) -> bool:
    for t, run in runs.items():
        stored = {d["idx"]: d["class"] for d in stage_c[t]["first_drafts"]}
        mine = {}
        for idx, esc in run["escalations"].items():
            payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
            mine[idx] = WP.classed(idx, payload)
        if mine != stored:
            return False
    return True


def facts_of(runs, pairs, stage_c, loops, asks, bridge, draws) -> dict[str, bool]:
    return {
        "bases": bases_ok(runs, stage_c),
        "gap": gap_ok(pairs, runs, stage_c),
        "notices": notices_ok(runs),
        "v_bytes": v_bytes_ok(draws),
        "ask_digests": ask_digests_ok(asks),
        "bridge_bytes": ID.bytes_of_the_bridge(bridge, MI.corpus()),
        "decided_d": decided_d_ok(),
        "request": request_ok(loops, asks, bridge),
        "served": served_ok(loops, asks, bridge),
        "once": once_ok(runs),
        "classes": classes_ok(runs, stage_c),
    }


def gates(facts: dict[str, bool]) -> list[dict[str, Any]]:
    return [
        {"gate": 1, "what": "every run's base decides Stage C's space(B), every rule born of "
                            "its escalation's first-call draft", "passes": facts["bases"]},
        {"gate": 2, "what": "every pair's gain less its loss is Stage C's difference, and the "
                            "ways partition every queue's points", "passes": facts["gap"]},
        {"gate": 3, "what": "the notice where the records say, v's bytes one under every "
                            "builder, the asks' and the bridge's digests, and PLAN_DECIDED.md's "
                            "arm d the notice filled",
         "passes": (facts["notices"] and facts["v_bytes"] and facts["ask_digests"]
                    and facts["bridge_bytes"] and facts["decided_d"])},
        {"gate": 4, "what": "PLAN_REPORTED.md's request, no other provider, every first call "
                            "round 0 and asked once",
         "passes": facts["request"] and facts["served"] and facts["once"]},
        {"gate": 5, "what": "the six runs' first-call classes are Stage C's",
         "passes": facts["classes"]},
    ]


# ---------------------------------------------------------------------------
# ADDED AFTER THE FIRST RUN: where the notice parted the runs, and the two prompts there
# ---------------------------------------------------------------------------

NOTICE_ALIKE, NOTICE_OTHER = "the_notice_drawn_alike", "the_notice_another_draft"
SPLIT_CLASSES = (NOTICE_OTHER, NOTICE_ALIKE, DRAWN, ALIKE, ALONE)


def split_of(rid: str, cls: str, mine: dict[str, Any], other: dict[str, Any]) -> str:
    """A birth's class with the notice split by whether the other run's first
    call at its ticket drew the same queue and extension."""
    if cls != NOTICE:
        return cls
    b = mine["born"][rid]
    return NOTICE_ALIKE if mine["drafts"][b] == other["drafts"][b] else NOTICE_OTHER


def sides_of(c: dict[str, Any], r: dict[str, Any]) -> tuple:
    """Each side of a pair's gap, with its winning and its losing run."""
    return (("gain", r, c), ("loss", c, r))


def owner(rule: dict[str, Any], win: dict[str, Any], lose: dict[str, Any]) -> tuple:
    """A parting birth's run, and the other run of its pair."""
    return (win, lose) if rule["side"] == HOLDER else (lose, win)


def resplit(side: dict[str, Any], gap: int, win: dict[str, Any], lose: dict[str, Any],
            masks: dict[str, int]) -> dict[str, Any]:
    """A side's points by their parting births, recounted with a birth of the
    notice whose other run drew the same draft parting nothing."""
    by = {c: 0 for c in SPLIT_CLASSES}
    births = {c: 0 for c in SPLIT_CLASSES}
    for rule in side["_rules"]:
        mine, other = owner(rule, win, lose)
        k = split_of(rule["rule_id"], rule["class"], mine, other)
        by[k] |= rule["_m"]
        births[k] += 1
    pts = point_classes(gap, {NOTICE: by[NOTICE_OTHER], DRAWN: by[DRAWN], ALONE: by[ALONE],
                              ALIKE: by[ALIKE] | by[NOTICE_ALIKE]})
    return {"parting_births": births, "by_class": counted(pts),
            "mixes": mixes(gap, {NOTICE: by[NOTICE_OTHER], DRAWN: by[DRAWN],
                                 ALONE: by[ALONE]}),
            "by_class_by_part": {g: counted(pts, m) for g, m in masks.items() if gap & m}}


def draft_row(run: dict[str, Any], t: int) -> dict[str, Any]:
    esc = run["escalations"][t]
    payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
    return {"cause": esc["kind"], "action": payload.get("action"),
            "conditions": payload.get("conditions"), "class": WP.classed(t, payload),
            "verdict": esc.get("verdict"), "rule_id": esc.get("rule_id"),
            "notice": t in run["notice"]}


def pool_counts(pool: list[dict], d_c: tuple, d_r: tuple,
                wants: dict[str, tuple[str, int]]) -> dict[str, Any]:
    """A pool's draws: of the right queue and whole; those that drew each run's
    draft; and, for each thing wanted, those of its queue holding its points."""
    shapes = [shape(x) for x in pool]
    right = [s for s in shapes if s["kind"] is not None]
    return {"draws": len(pool), "right_queue": len(right),
            "whole": sum(1 for s in right if s["kind"] == WHOLE),
            "drew_v1c_s_draft": sum(1 for s in shapes if (s["action"], s["ext"]) == d_c),
            "drew_v1r_s_draft": sum(1 for s in shapes if (s["action"], s["ext"]) == d_r),
            "holding": {name: sum(1 for s in shapes if s["action"] == q and s["ext"] is not None
                                  and m & s["ext"] == m)
                        for name, (q, m) in wants.items()}}


def two_prompts(t: int, c: dict[str, Any], r: dict[str, Any], pools: dict[str, list[dict]],
                notices: dict[int, list[dict]],
                wants: dict[str, tuple[str, int]]) -> dict[str, Any]:
    """At a ticket where the runs' first calls were sent different messages:
    each run's draft, and the draws of `v`'s bytes and of the notice there."""
    d_c, d_r = c["drafts"][t], r["drafts"][t]
    return {"ticket": t, "drafts": {"v1c": draft_row(c, t), "v1r": draft_row(r, t)},
            "same_draft": d_c == d_r,
            "wants": {name: {"queue": q, "points": m.bit_count()}
                      for name, (q, m) in wants.items()},
            "v": pool_counts(pools.get(c["digests"][t], []), d_c, d_r, wants),
            "n": pool_counts(notices.get(t, []), d_c, d_r, wants),
            "n_own_bytes": pool_counts(pools.get(r["digests"][t], []), d_c, d_r, wants)}


def wanted_at(pair: dict[str, Any], c: dict[str, Any],
              r: dict[str, Any]) -> dict[int, dict[str, tuple[str, int]]]:
    """The tickets to read: every parting birth of the notice on a tenth of its
    side, and every ticket one step up whose decider is a birth of the notice
    that decided its case right."""
    space, cases = MI.space(), MI.corpus()
    out: dict[int, dict[str, tuple[str, int]]] = {}
    for name, win, lose in sides_of(c, r):
        side = pair[name]
        total = side["points"]
        for rule in side["_rules"]:
            if (rule["class"] != NOTICE or not total
                    or F(rule["_m"].bit_count(), total) < STEP_UP_SHARE):
                continue
            mine, _ = owner(rule, win, lose)
            run = "v1r" if mine is r else "v1c"
            out.setdefault(rule["born_at"], {})[
                f"{name}: {rule['side']} {rule['rule_id']} of {run}"] = (rule["action"],
                                                                        rule["_m"])
        for row in side["rules"]:
            up = row.get("step_up")
            if not up or up["decider_class"] != NOTICE or not up["other_correct"]:
                continue
            s = up["born_at"]
            mine, _ = owner(row, win, lose)
            truth = mine["rows"][s]["truth"]
            out.setdefault(up["decider_born_at"], {})[
                f"{name}: case {s}, its true queue, which {up['other_decided_by']} decided "
                f"right"] = (truth, gv.point_of(cases[s], space))
    return out


def conflicts_on(run: dict[str, Any], gap: int, part: int, queue: str) -> list[dict[str, Any]]:
    """Every pair of a rule of the part's queue and a rule of another queue
    undefeated together on the gap's points the run leaves in a conflict, with
    every edge between them in the run's log; for a pair no edge names, the
    later rule's round."""
    w = L.ways(run["engine"], part, queue)
    conf = w["conflict"] & gap
    if not conf:
        return []
    und, action, born = run["und"], run["action"], run["born"]
    log = [tuple(e) for e in run["record"].get("edge_log") or []]
    out = []
    for q, mq in und.items():
        if action[q] != queue or not mq & conf:
            continue
        for x, mx in und.items():
            if action[x] == queue:
                continue
            pts = conf & mq & mx
            if not pts:
                continue
            edges = [{"winner": a, "loser": b, "verdict": v} for a, b, v in log
                     if {a, b} == {q, x}]
            row = {"queue_rule": q, "queue_rule_born_at": born[q], "other_rule": x,
                   "other_action": action[x], "other_born_at": born[x],
                   "points": pts.bit_count(), "edges": edges}
            if not edges:
                row["untried"] = IL.why_untried(run["record"], q, x, born)
            out.append(row)
    return sorted(out, key=lambda p: (-p["points"], p["other_born_at"], p["queue_rule_born_at"]))


def added(pairs: dict[int, dict[str, Any]], runs: dict[str, dict[str, Any]],
          masks: dict[str, int], pools, notices) -> dict[str, Any]:
    queues = world()[4]
    out: dict[str, Any] = {"note": ADDED, "resplit": {}, "two_prompts": {}, "conflicts": {}}
    for k, pair in pairs.items():
        c, r = runs[plan.tag("v1c", k)], runs[plan.tag("v1r", k)]
        out["resplit"][str(k)] = {name: resplit(pair[name], pair[f"_{name}"], win, lose, masks)
                                  for name, win, lose in sides_of(c, r)}
        out["two_prompts"][str(k)] = [two_prompts(t, c, r, pools, notices, wants)
                                      for t, wants in sorted(wanted_at(pair, c, r).items())]
        conflicts = {}
        for name, win, lose in sides_of(c, r):
            gap, total = pair[f"_{name}"], pair[name]["points"]
            for g, m in masks.items():
                pts = (gap & m).bit_count()
                if not total or F(pts, total) < PART_SHARE:
                    continue
                rows = conflicts_on(lose, gap, m, queues[g])
                if rows:
                    conflicts[f"{name}: {g}"] = rows
        out["conflicts"][str(k)] = conflicts
    return out


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def private(x: Any) -> Any:
    """The record without the masks: every key that starts with `_` dropped."""
    if isinstance(x, dict):
        return {k: private(v) for k, v in x.items() if not str(k).startswith("_")}
    if isinstance(x, list):
        return [private(v) for v in x]
    return x


def read_runs() -> dict[str, dict[str, Any]]:
    return {plan.tag(arm, rep): read_run(load(plan.run_path(arm, rep)))
            for arm, rep in plan.schedule()}


def read_everything(runs: dict[str, dict[str, Any]], draws: list[dict]) -> dict[str, Any]:
    masks = PC.governed_masks(world()[2])
    pools, notices = by_digest(draws), notice_at_ticket(draws)
    pairs = {k: read_pair(k, runs[plan.tag("v1c", k)], runs[plan.tag("v1r", k)], masks)
             for k in PAIRS}
    drawn, parts = {}, {}
    for k, p in pairs.items():
        c, r = runs[plan.tag("v1c", k)], runs[plan.tag("v1r", k)]
        drawn[k] = drawn_prompts(p, c, r, pools)
        read = parts_read(p, c, r, masks, pools, notices)
        named = dict(read)
        for k2, g in ((G1_RUN, G1_PART), (G2_RUN, G2_PART)):
            if k2 == k and g not in named:
                named[g] = {**part_row(g, (p["_gain"] & masks[g]).bit_count(), c, r, pools,
                                       notices), "a_tenth_of_the_gain": False}
        parts[k] = {"read": read, "by_name": named}
    return {"masks": masks, "pairs": pairs, "drawn": drawn, "parts": parts,
            "added": added(pairs, runs, masks, pools, notices)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Whether the gain in the function is the "
                                             "notice's or the draws' (POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 5, print pass or fail alone, and write nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"reported/gain.py writes {record_path()}")
    stage_c = load(plan.score_path())["RP-g"]["runs"]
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
        "constants": {"HALF": str(HALF), "TENTH": str(TENTH), "PART_SHARE": str(PART_SHARE),
                      "STEP_UP_SHARE": str(STEP_UP_SHARE)},
        "gates": checked,
        "left_out": dropped,
        "draws_by_text": {t: sum(1 for x in draws if x["text"] == t) for t in (V, N)},
        "expectation": clauses,
        "pairs": {str(k): p for k, p in got["pairs"].items()},
        "drawn": {str(k): v for k, v in got["drawn"].items()},
        "parts": {str(k): v["by_name"] for k, v in got["parts"].items()},
        "added_after_the_first_run": got["added"],
    }))}), indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
