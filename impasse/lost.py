"""
WHAT TWO OF v1n'S BASES LOST, AND THROUGH WHAT.
Stage C of `PLAN_IMPASSE.md` left two things about its bases to a reading of
them. `FINDINGS_IMPASSE.md`, *What Stage C does not settle*, items 1 and 2, and
`IDEAS.md`, *What `PLAN_IMPASSE.md` opens*, carry both. Asked for by Sergi on
2026-11-29, after Stage C. Free on the records. POST-RUN.

  A. **Why v1n r2's whole births lost points under their own rules.** A whole
     first-call draft was born at an impasse for each of `H13`, `H01` and `H17`.
     No narrower rule of another queue lies inside one of them, and 3,600 of the
     points they govern were lost. Which rules took them, and through which
     edges.
  B. **Why v1n r1 lost the rarest queue**, under draws that let v1c r1 recall
     19/21 of it. Every first call at the queue's tickets carried v1c's text in
     both runs, and at case 257 v1c wrote `H05`'s region whole where v1n cut it.
     Whether the base the notice built changed what those calls met, or the
     draw did.

--------------------------------------------------------------------------
THE MATERIAL
--------------------------------------------------------------------------
**The six runs**, `results_impasse/loop_{v1c,v1n}_r{1,2,3}.json`, and Stage C's
`score.json`, which the gates hold the readings to. Every run is read the same
way, so that the runs the clauses read are set beside the other four. Every
figure reads the exhaustive space of 134,400 points, but the tickets of B, which
are the corpus's.

**A part** is the points a listed rule governs: its region less every earlier
rule's, `placement/cost.py`'s `governed_masks`. The policy's queue on a part is
its rule's.

--------------------------------------------------------------------------
A. THE WHOLE BIRTHS
--------------------------------------------------------------------------
For every governing rule whose part lost points in the final base and at whose
tickets a whole first-call draft was born (`placement/cost.py`'s class
`whole_born`), in every run:
- **its whole births**: the rules born of those drafts;
- **the ways its part's lost points were lost**, by `channel/lost.py`'s `ways`,
  called with the part and its queue: a conflict, *contested* when a rule of the
  queue stands in it; unwritten; outranked, by an edge or by containment; and an
  impasse;
- **the rules of another queue** that decide its lost points
  (`channel/lost.py`'s `winners`);
- **every pair** of a rule of the queue and a rule of another queue undefeated
  together on its contested points, with every edge between them in the run's
  log (`channel/oncall.py`'s `contested_pairs`). A pair no edge of the log names
  was never tried. For it, the round of the rule born later: whether it listed
  the other, or left it out and why (`placement/protocol.py`'s reasons:
  *inside*, *containing* or *governed*), or never met it;
- **every declared edge** by which a rule of another queue beats a rule of the
  queue on the points it takes by an edge, with the birth that installed it and
  the policy's verdict over the points the two rules share
  (`corrections/paths.py`'s `verdict`);
- **every edge the engine refused for closing a cycle** whose two rules both
  stand on its lost points at the end, with those points. Each is read at the
  moment it was tried, by `ranked/refusals.py`'s `replay` and `analyse`, called:
  the birth that tried it and its newborn, the newborn's side, what closed the
  cycle (`own answer`: the newborn's own edges, installed before it at the same
  birth; `containment`; `either`), whether the cycle runs anywhere the pair
  shares, and the rules its paths pass through.

--------------------------------------------------------------------------
B. THE RAREST QUEUE
--------------------------------------------------------------------------
For every run:
- **`channel/lost.py`'s reading of `ONCALL_ESCALATION`, called**: its ways, the
  rules of another queue on its lost points, its own rules, its curve birth by
  birth, and its escalations; the ways split by part, `H04`'s and `H05`'s, as
  `channel/oncall.py` splits them, and each part's own curve;
- **every ticket of the queue**: how it met the base (an escalation and its
  cause, or a decision, by which rule, right or wrong, reported or not); at an
  escalation, the first call's draft, its class and verdict, the rule born, and
  the digest of the first call's messages, rebuilt by `impasse/protocol.py`'s
  `messages_for`;
- **at a decision, the rule that decided it**: its birth, its birth's cause, and
  whether its first call carried the notice.

**For each pair of runs under the same draws**, v1c r`k` beside v1n r`k`:
- **the gap**: the queue's points v1c r`k`'s base decides right and v1n r`k`'s
  does not, and the converse, by part;
- **each rule of the queue undefeated on the gap in v1c r`k`**, classed by its
  birth. *Drawn*: its ticket escalated in both runs, its first call was sent the
  same messages in both, and v1n r`k`'s first call drew another extension.
  *Drawn alike*: the same, with the same extension drawn. *This run alone*: its
  ticket escalated in v1c r`k` and not in v1n r`k`. *Other messages*: it
  escalated in both, under different messages;
- **the gap's points by those classes**: a point is a class's when every rule of
  the queue undefeated on it is of that class, and *mixed* otherwise.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. **The bases are the runs'.** In every run, the base replayed birth by birth
     is `manual.instrument.final_engine`'s, and the points it loses under each
     governing rule are Stage C's.
  2. **The ways partition.** In every run, the ways partition each part A reads,
     and the queue's points and each of its two parts for B.
  3. **The whole births hold their parts.** Every rule A reads as a whole birth
     is in the base, and holds its part whole.
  4. **The refusals are the log's.** Replayed with `ranked/refusals.py`'s
     `replay`, every edge A analyses was refused for closing a cycle at its
     first try, by a path the replay finds, with its newborn on one side, and
     the replay's base is the run's.
  5. **The rarest queue is Stage C's.** In every run, `channel/lost.py`'s four
     gates pass for the queue, its points decided right are Stage C's, and every
     first call at its tickets has Stage C's class and verdict.
  6. **The notice is where the record says.** In every v1n run, the cases at
     which the notice was sent are its impasses; in every v1c run, there are
     none.

It refuses to write if any gate fails, and while the plan is unsigned, like
every writer of the package. `--dry-run` runs the gates, prints pass or fail
alone, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
W1 to W4 read v1n r2's three parts with a whole birth that lost points, which
Stage C names `H13`, `H01` and `H17`. *Lost* means their points the final base
does not decide right, 3,600 by Stage C.

  W1. **Left open.** At least half of the lost points are in a conflict: no
      queue alone stands undefeated on them.
  W2. **Where the refused edges would decide.** At least half of the lost points
      are points where both rules of an edge the engine refused for closing a
      cycle stand undefeated, with the edge's winner a rule of the part's queue.
  W3. **Refused on the newborn's loss.** Every refused edge that holds lost
      points, with its winner a rule of the part's queue, was tried at its
      loser's birth, the newborn declared below it.
  W4. **Closed by the newborn's own edges.** At least half of those edges closed
      their cycle through the newborn's own edges, installed before them at the
      same birth: `own answer` or `either`.

Q1 to Q4 read the pair under run 1's draws, v1c r1 and v1n r1, and the queue
`ONCALL_ESCALATION`. *The gap* is the queue's points v1c r1's base decides right
and v1n r1's does not.

  Q1. **`H05`'s part is case 257's draw.** The gap holds points of `H05`'s part,
      and every one of them lies inside v1c r1's rule born at case 257.
  Q2. **`H04`'s part is the base.** At least half of the gap's points in `H04`'s
      part are *this run alone*'s: every rule of the queue undefeated on them in
      v1c r1 was born at a ticket that escalated in v1c r1 and not in v1n r1.
  Q3. **The notice built that base.** Every ticket of the queue that escalated
      in v1c r1 and met v1n r1's base as a decision was decided there by a rule
      born at an impasse whose first call carried the notice.
  Q4. **Unwritten.** At least half of v1n r1's lost points of the queue are
      unwritten: another queue decides them, and no rule of the queue matches.

A share over nothing has no value, and a clause that reads one fails.

**The drafter's account.**
- **A, what the engine settles.** A whole birth stands undefeated on its part
  where no rule beats it there. No narrower rule of another queue lies inside
  one of the three, so containment by another queue cannot beat them. A lost
  point is then contested, a whole birth standing beside a rule of another
  queue, or taken by a declared edge.
- **A, why it expects conflicts.** Stage C found three edges refused for a
  cycle in v1n r2, two of them right by the policy over the space, and their
  shared points both rules hold at the end, 2,120, every one where the winner's
  queue is the truth. They are more than half of 3,600, and the drafter takes
  them to lie in these parts (W2), most of them `H13`'s, whose 2,560 lost points
  are the only part large enough to hold them. W1 follows if they do.
- **A, why the refusals.** The loop installs a newborn's wins before its losses.
  A rule born after a whole birth, crossing it, declares itself below it, as
  the policy orders the layers. Its own wins, installed first, already reach the
  whole birth through a rule nested in it, so the right loss closes a cycle and
  is refused (W3, W4). `corrections/fall.py` found that in `PLAN_CORRECTIONS.md`'s
  L runs, and `ranked/sides.py` in `PLAN_RANKED.md`'s copies.
- **A, the bet is W3.** If the whole birth's own declared wins were refused, at
  its own birth, W3 fails: the base would have held the crossing rule above it
  before it was born. **W2 is trusted most.**
- **B, the messages.** A blind first call reads its ticket alone, and at a
  reported error and at a conflict v1n sends v1c's text. So at every escalation
  of the queue that both runs had, the two first calls were sent the same
  messages, and what they drew differently was drawn. At case 257 one drew
  `H05`'s region whole and the other a cut, so `H05`'s part is the draw (Q1).
  **Q1 is trusted most.**
- **B, `H04`'s part.** Under run 1's draws both runs drafted `H04` at cases 1432
  and 1951, cut by one rule each time, and v1c r1 also at case 954, a conflict
  in its base. The corpus holds seven tickets of the queue, and by the
  channel's table at least three are `H05`'s, so `H04` governs four. v1n r1's
  base decided all four wrongly and the draws reported two, so case 954 met it
  as a wrong decision the draw left unreported, and no rule was drafted there.
  So most of what v1c r1 holds of `H04`'s part beyond v1n r1 is its rule born at
  case 954 (Q2).
- **B, the bet is Q3.** v1n r1 met its 17 impasses with the notice and wrote 11
  of their drafts whole. A whole draft at an impasse whose region reaches into
  `H04`'s, as `H07`'s, `H08`'s or `H13`'s does, would decide case 954 before the
  case arrived, as a whole `H20` decided case 44 in v1n r3. If the rule that
  decided it was born at a reported error or a conflict, the notice did not
  build that part of the base, and the draws did.
- **B, Q4**, as `channel/lost.py`'s L1 and `placement/oncall.py`'s P3: the
  queue's cuts hold little of its region, and the broad rules of the layer below
  decide the rest.

**What the drafter had seen**:
- `FINDINGS_IMPASSE.md` whole, `STATUS.md`'s and `IDEAS.md`'s items on the
  thread, and `FINDINGS_CAUSE.md`'s sections B and C;
- the field names of a loop record, read in `loop_smoke.json`: its top-level
  keys, a rule, a case's row, an escalation, a call, a payload, an entry of the
  edge log, and its `notice_at`;
- the code of `channel/lost.py`, `channel/oncall.py`, `whole/security.py`,
  `placement/cost.py`, `placement/score.py`'s `cycle_refused`,
  `placement/protocol.py`'s listing, `ranked/refusals.py`, `corrections/paths.py`'s
  paths and verdict, `corrections/fall.py`'s `closed_by`, `edges/rebuild.py`,
  `blind/rows.py`, `rung2/engine2.py` and this package; the docstrings of
  `placement/oncall.py` and `ranked/lost.py`;
- `harness/hidden_policy.py` and `manual/texts/rules.txt`.

**What the drafter had not seen**: any rule, edge, escalation, row or decision of
the six runs beyond what `FINDINGS_IMPASSE.md` tables; `score.json`'s contents;
and any point's winner in any base.

The dry run ran before the expectation was committed, and printed pass or fail
alone.

--------------------------------------------------------------------------
ADDED AFTER THE FIRST RUN: WHAT STOOD AT EACH TICKET OF THE QUEUE AS IT ARRIVED
--------------------------------------------------------------------------
The first run found Q3 holding: case 954 met v1n r1's base as a decision by a
rule born at case 0, an impasse whose first call carried the notice. Read after
it, v1c r1's first call at case 0 had drawn the same region without the notice,
and in v1c r1 case 954 met a conflict. So the clause held by its letter, and the
notice is not what parts the two runs at case 954. This part reads, for both
runs under run 1's draws:
- **every ticket of the queue as it arrived**: the base replayed to the moment
  before the ticket, birth by birth with each birth's edges, as
  `channel/lost.py` replays it; the rules the ticket matched; the ones that
  stood undefeated; and, for each of the others, what beat it, by containment
  or by a declared edge, with the birth that installed the edge, that birth's
  cause, and whether its first call carried the notice;
- **case 0's first call** in each run: its class, its draft and whether it
  carried the notice.

And a seventh gate: every arrival, replayed, gives the outcome the run's row
keeps for its ticket.

It was written after the eight clauses above had been read. It carries no
expectation and moves no clause.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Asked for by Sergi on 2026-11-29, after Stage C. The expectation
above was written and committed before the reading ran. Not a signed row, not on
`STATUS.md`'s scoreboard, not a calibration event. Zero API calls.

Usage:  python3 -m impasse.lost --dry-run   # gates 1 to 6; writes nothing
        PYTHONHASHSEED=0 python3 -m impasse.lost
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from typing import Any

from harness.provenance import describe, environment

from blind import rows as brows
from channel import lost as L
from fidelity.replay import rule_from
from channel import oncall as O
from corrections import paths as CP
from edges import rebuild as erb
from manual import instrument as MI
from placement import cost as PC
from placement import oncall as PO
from ranked import refusals as RF
from reuse import structure as st
from rung2.engine2 import EDGE_CYCLE, EDGE_OK, PriorityEngine

from . import plan, protocol
from . import references as R

F = Fraction
WHOLE = R.WHOLE
ONCALL = O.QUEUE                        # ONCALL_ESCALATION
H04, H05 = O.REACHED, O.UNREACHED       # the queue's two listed rules
A_RUN = ("v1n", 2)                      # the run W1 to W4 read
B_DRAWS = 1                             # the draws Q1 to Q4 read: v1c r1 beside v1n r1
CASE_257 = 257
W_HALF = F(1, 2)
Q_HALF = F(1, 2)
CLOSED_BY_OWN = (RF.OWN, RF.EITHER)     # W4: through the newborn's own edges

# B: a rule of the queue undefeated on the gap, by its birth
DRAWN, DRAWN_ALIKE, ALONE, OTHER_MESSAGES, ELSEWHERE = (
    "drawn", "drawn_alike", "this_run_alone", "other_messages", "elsewhere")
BIRTH_CLASSES = (DRAWN, DRAWN_ALIKE, ALONE, OTHER_MESSAGES, ELSEWHERE)
MIXED = "mixed"

# A: why a contested pair was never tried
LISTED, NOT_MET = "listed", "not_met"

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-11-29, after Stage C. The expectation in the "
    "module's docstring was written and committed before the reading ran. Not a signed row; "
    "no verdict moves.")
ADDED = (
    "Added after the first run, after its eight clauses were read: what stood at each ticket of "
    "the queue as it arrived, under run 1's draws, and case 0's first call in each run. No "
    "expectation; no clause moves.")
CASE_0 = 0

frac, share = L.frac, L.share


def record_path():
    return plan.OUT / "lost.json"


def tag(arm: str, rep: int) -> str:
    return plan.tag(arm, rep)


# ---------------------------------------------------------------------------
# What every reading shares
# ---------------------------------------------------------------------------

def actions(engine: PriorityEngine) -> dict[str, str]:
    return {r.rule_id: r.action for r in engine.rules}


def births(engine: PriorityEngine) -> dict[str, int]:
    return {r.rule_id: r.born_at for r in engine.rules}


def escalations_by_idx(record: dict) -> dict[int, dict]:
    return {esc["idx"]: esc for esc in record["escalations"]}


def rows_by_idx(record: dict) -> dict[int, dict]:
    return {r["idx"]: r for r in record["records"]}


def installed_at(record: dict, engine: PriorityEngine) -> dict[tuple[str, str], int]:
    """Each declared edge of the final base, and the birth whose `ok` installed
    it: the first such entry of the log."""
    out: dict[tuple[str, str], int] = {}
    by_birth = erb.edges_by_birth(record)
    for idx in sorted(by_birth):
        for e in by_birth[idx]:
            key = (e.winner, e.loser)
            if (e.verdict == EDGE_OK and key not in out
                    and e.loser in engine.decl_above.get(e.winner, set())):
                out[key] = idx
    return out


def mask_of(engine: PriorityEngine, rules) -> int:
    out = 0
    for r in rules:
        out |= engine.ext[r]
    return out


# ---------------------------------------------------------------------------
# A. The whole births
# ---------------------------------------------------------------------------

def whole_births(record: dict, drafts: list[dict[str, Any]]) -> dict[str, list[str]]:
    """Each governing rule at whose tickets a whole first-call draft was born,
    and the rules born so."""
    escs = escalations_by_idx(record)
    out: dict[str, list[str]] = {}
    for d in drafts:
        if d["class"] == WHOLE and d["verdict"] == L.BORN:
            out.setdefault(d["governing"], []).append(escs[d["idx"]]["rule_id"])
    return out


def why_untried(record: dict, a: str, b: str, born: dict[str, int]) -> dict[str, Any]:
    """For a contested pair no edge of the log names: the round of the rule born
    later, and what it did with the other."""
    first, later = sorted((a, b), key=lambda r: (born[r], r))
    esc = next((x for x in record["escalations"]
                if x.get("rule_id") == later and x.get("verdict") == L.BORN), None)
    c0 = ((esc or {}).get("calls") or [{}])[0]
    left = c0.get("left_out") or {}
    if first in left:
        how = left[first]
    elif first in ((esc or {}).get("listed") or []):
        how = LISTED
    else:
        how = NOT_MET
    return {"earlier": first, "later": later, "later_born_at": born[later],
            "later_cause": (esc or {}).get("kind"), "earlier_in_later_round": how}


def contested(engine: PriorityEngine, record: dict, w: dict[str, Any], queue: str,
              born: dict[str, int]) -> list[dict[str, Any]]:
    """`channel/oncall.py`'s contested pairs, each classed: refused when an edge
    between its rules was refused for closing a cycle, never tried when no edge
    of the log names them."""
    out = []
    for p in O.contested_pairs(engine, record, w, queue):
        verdicts = {e["verdict"] for e in p["edges"]}
        row = {**p, "queue_rule_born_at": born[p["queue_rule"]],
               "refused": EDGE_CYCLE in verdicts, "tried": bool(p["edges"])}
        if not p["edges"]:
            row["untried"] = why_untried(record, p["queue_rule"], p["other_rule"], born)
        out.append(row)
    return out


def taken_by_edges(engine: PriorityEngine, w: dict[str, Any], queue: str,
                   installed: dict[tuple[str, str], int], action: dict[str, str],
                   truth: dict[str, int], born: dict[str, int]) -> list[dict[str, Any]]:
    """Every declared edge by which a rule of another queue beats a rule of the
    queue on the points the part loses by an edge."""
    out = []
    for y in engine.rules:
        if y.action != queue:
            continue
        for x in sorted(engine.decl_below.get(y.rule_id, ())):
            if action[x] == queue:
                continue
            pts = engine.ext[x] & engine.ext[y.rule_id] & w["by_edge"]
            if not pts:
                continue
            out.append({"winner": x, "loser": y.rule_id, "winner_action": action[x],
                        "points": pts.bit_count(), "born_at": [born[x], born[y.rule_id]],
                        "installed_at": installed.get((x, y.rule_id)),
                        "verdict": CP.verdict(engine, x, y.rule_id, action, truth)})
    return sorted(out, key=lambda r: (-r["points"], r["winner"], r["loser"]))


def refused_on(engine: PriorityEngine, record: dict, lost: int, queue: str,
               und: dict[str, int], action: dict[str, str]) -> list[dict[str, Any]]:
    """Every edge of the log refused for closing a cycle whose two rules both
    stand on some of `lost` at the end, with those points."""
    out, seen = [], set()
    for wn, ls, why in record.get("edge_log") or []:
        if why != EDGE_CYCLE or (wn, ls) in seen or wn not in engine.ext or ls not in engine.ext:
            continue
        seen.add((wn, ls))
        pts = engine.ext[wn] & engine.ext[ls] & und[wn] & und[ls] & lost
        if pts:
            out.append({"winner": wn, "loser": ls, "queues": [action[wn], action[ls]],
                        "winner_of_the_queue": action[wn] == queue,
                        "points": pts.bit_count(), "mask": pts})
    return out


def read_part(record: dict, engine: PriorityEngine, g: str, part: int, queue: str,
              wholes: list[str], installed: dict[tuple[str, str], int],
              truth: dict[str, int], und: dict[str, int]) -> dict[str, Any]:
    action, born = actions(engine), births(engine)
    w = L.ways(engine, part, queue)
    refused = refused_on(engine, record, w["lost"], queue, und, action)
    held = 0
    for r in refused:
        if r["winner_of_the_queue"]:
            held |= r["mask"]
    return {"governing": g, "queue": queue, "points": part.bit_count(),
            "whole_births": [{"rule_id": r, "born_at": born[r],
                              "holds_the_part": engine.ext[r] & part == part} for r in wholes],
            "ways": L.counts(w), "partitions": L.partitions(w, part),
            "winners": L.winners(engine, record, w),
            "pairs": contested(engine, record, w, queue, born),
            "taken_by_edges": taken_by_edges(engine, w, queue, installed, action, truth, born),
            "refused": [{k: v for k, v in r.items() if k != "mask"} for r in refused],
            "held_by_refused_of_the_queue": held.bit_count(),
            "_lost": w["lost"], "_conflict": w["conflict"], "_held": held}


def read_wholes(record: dict, engine: PriorityEngine, space, truth: dict[str, int],
                masks: dict[str, int], queues: dict[str, str]) -> dict[str, Any]:
    """A, in one run: every part with a whole birth that lost points, and every
    refused edge on their lost points, analysed at its first try."""
    drafts = R.drafts_of(record)
    wholes = whole_births(record, drafts)
    lost = R.lost_by_causes(record)["rules"]
    und = brows.undefeated_masks(engine)
    installed = installed_at(record, engine)
    parts = {g: read_part(record, engine, g, masks[g], queues[g], wholes[g], installed, truth,
                          und)
             for g in sorted(wholes) if lost.get(g, {}).get("lost")}
    targets = {(r["winner"], r["loser"]) for p in parts.values() for r in p["refused"]}
    rep = RF.replay(record, space, truth, targets)
    for p in parts.values():
        for r in p["refused"]:
            r["at_its_try"] = rep["found"].get((r["winner"], r["loser"]))
    same = (rep["engine"].ext == engine.ext and rep["engine"].decl_above == engine.decl_above
            and rep["engine"].decl_below == engine.decl_below)
    return {"parts": parts, "replay_log_ok": rep["log_ok"], "replay_met_ok": rep["met_ok"],
            "replay_is_the_base": same, "analysed": len(targets)}


# ---------------------------------------------------------------------------
# B. The rarest queue
# ---------------------------------------------------------------------------

def first_messages(case, arm: str, cause: str | None) -> str:
    """The digest of the first call's messages at an escalation, rebuilt."""
    msgs = protocol.messages_for(case, impasse=arm == "v1n" and cause == plan.IMPASSE)
    return hashlib.sha256(json.dumps(msgs, ensure_ascii=False).encode()).hexdigest()[:16]


def draft_ext(esc: dict | None, space) -> int | None:
    """An escalation's first-call draft's extension, or None for a draft naming
    no valid rule (`placement/oncall.py`'s `draft_ext`)."""
    payload = (((esc or {}).get("calls") or [{}])[0].get("payload")) or {}
    return PO.draft_ext(payload, space)


def ticket_rows(record: dict, arm: str, engine: PriorityEngine, space, cases,
                parts: dict[str, int], right: int) -> list[dict[str, Any]]:
    """Every ticket of the queue, as it met the run's base."""
    rows, escs = rows_by_idx(record), escalations_by_idx(record)
    drafts = {d["idx"]: d for d in R.drafts_of(record)}
    born = {r["rule_id"]: r for r in record["rules"]}
    notice = set(record.get("notice_at") or [])
    action = actions(engine)
    und = brows.undefeated_masks(engine)
    out = []
    for idx in sorted(i for i, r in rows.items() if r.get("truth") == ONCALL):
        row, esc = rows[idx], escs.get(idx)
        x = {"idx": idx, "governing": row.get("truth_rule"), "cause": row.get("cause"),
             "escalated": bool(row.get("escalated")), "outcome": row.get("outcome"),
             "predicted": row.get("predicted"), "winner_id": row.get("winner_id"),
             "correct": row.get("correct"), "draw": row.get("draw"),
             "reported": row.get("reported")}
        if esc is not None:
            d = drafts.get(idx, {})
            rid = esc.get("rule_id") if esc.get("verdict") == L.BORN else None
            part = parts.get(row.get("truth_rule"), 0)
            x.update({"first_call": {
                "messages": first_messages(cases[idx], arm, esc["kind"]),
                "notice": idx in notice, "class": d.get("class"), "verdict": d.get("verdict"),
                "conditions": (((esc.get("calls") or [{}])[0].get("payload")) or {})
                .get("conditions"),
                "rule_born": rid,
                "part_points_held": None if rid is None or rid not in engine.ext
                else (engine.ext[rid] & part).bit_count(),
                "part_points_decided_right_by_it": None if rid is None or rid not in engine.ext
                else (und[rid] & part & right).bit_count()}})
        decider = row.get("winner_id")
        if decider and not x["escalated"]:
            r = born.get(decider, {})
            b = r.get("born_at")
            x["decided_by"] = {"rule_id": decider, "action": action.get(decider),
                               "born_at": b, "birth_cause": (escs.get(b) or {}).get("kind"),
                               "birth_carried_the_notice": b in notice,
                               "conditions": r.get("conditions")}
        out.append(x)
    return out


def read_queue(record: dict, arm: str, space, cases, truth: int, regions: dict[str, int],
               parts: dict[str, int], right_c: int | None) -> dict[str, Any]:
    """B, in one run: `channel/lost.py`'s reading, split by part, and its
    tickets."""
    engine = MI.final_engine(record)
    reading = L.read_run(record, space, truth, regions, right_c, ONCALL)
    w = L.ways(engine, truth, ONCALL)
    by_part = {}
    for name, m in parts.items():
        pw = L.ways(engine, m, ONCALL)
        curve = L.replay(record, space, m, ONCALL)["curve"]
        top = max(curve, key=lambda c: c["right"]) if curve else None
        by_part[name] = {"points": m.bit_count(), "ways": L.counts(pw),
                         "partitions": L.partitions(pw, m),
                         "winners": L.winners(engine, record, pw),
                         "holding_whole": O.holds_whole(engine, ONCALL, m),
                         "most_right": top["right"] if top else 0,
                         "at_birth": top["born_at"] if top else None,
                         "moves": [c for c in curve if c["delta"]]}
    return {"reading": reading, "split": O.split(w, parts), "by_part": by_part,
            "tickets": ticket_rows(record, arm, engine, space, cases, parts, w["right"]),
            "_right": w["right"], "_engine": engine}


def classify_births(c_tickets: list[dict], n_tickets: list[dict], c_record: dict,
                    n_record: dict, space) -> dict[str, str]:
    """Each rule of the queue in v1c's base, by its birth against v1n's run."""
    c_escs, n_escs = escalations_by_idx(c_record), escalations_by_idx(n_record)
    c_t = {t["idx"]: t for t in c_tickets}
    n_t = {t["idx"]: t for t in n_tickets}
    out = {}
    for r in c_record["rules"]:
        if r["action"] != ONCALL:
            continue
        b = r["born_at"]
        if b not in c_t or "first_call" not in c_t[b]:
            out[r["rule_id"]] = ELSEWHERE
        elif b not in n_escs:
            out[r["rule_id"]] = ALONE
        elif c_t[b]["first_call"]["messages"] != n_t[b]["first_call"]["messages"]:
            out[r["rule_id"]] = OTHER_MESSAGES
        elif draft_ext(c_escs[b], space) == draft_ext(n_escs[b], space):
            out[r["rule_id"]] = DRAWN_ALIKE
        else:
            out[r["rule_id"]] = DRAWN
    return out


def read_gap(c: dict[str, Any], n: dict[str, Any], c_record: dict, n_record: dict, space,
             parts: dict[str, int]) -> dict[str, Any]:
    """Under one pair of draws: the gap, and the gap's points by the births of
    v1c's rules of the queue that stand on them."""
    gap = c["_right"] & ~n["_right"]
    back = n["_right"] & ~c["_right"]
    engine = c["_engine"]
    und = brows.undefeated_masks(engine)
    classes = classify_births(c["tickets"], n["tickets"], c_record, n_record, space)
    by_class = {k: 0 for k in BIRTH_CLASSES}
    for rid, k in classes.items():
        by_class[k] |= und[rid]
    pure = {}
    for k in BIRTH_CLASSES:
        others = 0
        for j in BIRTH_CLASSES:
            if j != k:
                others |= by_class[j]
        pure[k] = gap & by_class[k] & ~others
    covered = 0
    for m in pure.values():
        covered |= m
    born = births(engine)
    rules = []
    for rid, k in sorted(classes.items(), key=lambda kv: (born[kv[0]], kv[0])):
        rules.append({"rule_id": rid, "class": k, "born_at": born[rid],
                      "gap_points": (gap & und[rid]).bit_count(),
                      "gap_points_by_part": {p: (gap & und[rid] & m).bit_count()
                                             for p, m in parts.items()},
                      "inside_it": {p: (gap & m & ~engine.ext[rid]).bit_count() == 0
                                    for p, m in parts.items()}})
    return {"gap": gap.bit_count(), "back": back.bit_count(),
            "gap_by_part": {p: (gap & m).bit_count() for p, m in parts.items()},
            "back_by_part": {p: (back & m).bit_count() for p, m in parts.items()},
            "by_class": {k: {p: (pure[k] & m).bit_count() for p, m in parts.items()}
                         for k in BIRTH_CLASSES},
            "mixed": {p: (gap & m & ~covered).bit_count() for p, m in parts.items()},
            "rules": rules, "_gap": gap}


# ---------------------------------------------------------------------------
# ADDED AFTER THE FIRST RUN: what stood at each ticket of the queue as it arrived
# ---------------------------------------------------------------------------

def at_arrival(record: dict, idx: int, space, cases) -> dict[str, Any]:
    """The base as case `idx` arrived, replayed birth by birth with each
    birth's edges: the rules the case matched, those that stood undefeated, and
    what beat each of the others."""
    born, by_birth = erb.births(record), erb.edges_by_birth(record)
    escs = escalations_by_idx(record)
    notice = set(record.get("notice_at") or [])
    engine = PriorityEngine(space=space)
    installed: dict[tuple[str, str], int] = {}
    for b in sorted(born):
        if b >= idx:
            break
        engine.add(rule_from(born[b]), born_at=b, keep_id=True)
        for e in by_birth.get(b, []):
            before = e.loser in engine.decl_above.get(e.winner, set())
            if (engine.try_edge(e.winner, e.loser) == EDGE_OK and not before
                    and e.loser in engine.decl_above[e.winner]):
                installed[(e.winner, e.loser)] = b
    action, birth = actions(engine), births(engine)

    def who(rid: str) -> dict[str, Any]:
        b = birth[rid]
        return {"rule_id": rid, "action": action[rid], "born_at": b,
                "birth_cause": (escs.get(b) or {}).get("kind"),
                "birth_carried_the_notice": b in notice}

    matched = [r.rule_id for r in engine.rules if r.matches(cases[idx])]
    ids = set(matched)
    rows = []
    for rid in matched:
        beaten = sorted(engine.beats_me(rid) & ids)
        rows.append({**who(rid), "stood": not beaten,
                     "beaten_by": [{**who(x), "by": "containment" if x in engine.sub_below[rid]
                                    else "edge", "installed_at": installed.get((x, rid))}
                                   for x in beaten]})
    stood = {action[r["rule_id"]] for r in rows if r["stood"]}
    return {"idx": idx, "matched": rows,
            "outcome": "IMPASSE" if not rows else "ACTION" if len(stood) == 1 else "CONFLICT",
            "stood_queues": sorted(stood)}


def case_zero(record: dict) -> dict[str, Any]:
    """Case 0's first call: its class, its draft, and whether it carried the
    notice."""
    d = next((x for x in R.drafts_of(record) if x["idx"] == CASE_0), None)
    esc = escalations_by_idx(record).get(CASE_0) or {}
    payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
    return {"cause": esc.get("kind"), "class": d and d["class"], "verdict": esc.get("verdict"),
            "rule_id": esc.get("rule_id"), "action": payload.get("action"),
            "conditions": payload.get("conditions"),
            "notice": CASE_0 in set(record.get("notice_at") or [])}


def arrivals_gate(records: dict[str, dict], got: dict[str, Any]) -> list[dict[str, Any]]:
    """Gate 7, added after the first run: every ticket's arrival, replayed, gives
    the outcome the run's row keeps."""
    out = []
    for t, rows in got["arrivals"].items():
        kept = rows_by_idx(records[t])
        out.append({"run": t, "gate": 7, "what": "every arrival replayed gives the row's outcome",
                    "passes": bool(rows) and all(a["outcome"] == kept[a["idx"]]["outcome"]
                                                 for a in rows)})
    return out


def added(records: dict[str, dict], space, cases) -> dict[str, Any]:
    out: dict[str, Any] = {"note": ADDED, "arrivals": {}, "case_zero": {}}
    for arm in plan.ARMS:
        t = tag(arm, B_DRAWS)
        rec = records[t]
        tickets = sorted(r["idx"] for r in rec["records"] if r.get("truth") == ONCALL)
        out["arrivals"][t] = [at_arrival(rec, i, space, cases) for i in tickets]
        out["case_zero"][t] = case_zero(rec)
    return out


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def expectation_a(run: dict[str, Any]) -> list[dict[str, Any]]:
    parts = run["parts"]
    lost = sum(p["ways"]["lost"] for p in parts.values())
    conflict = sum(p["ways"]["conflict"] for p in parts.values())
    held = sum(p["held_by_refused_of_the_queue"] for p in parts.values())
    ours = [r for p in parts.values() for r in p["refused"] if r["winner_of_the_queue"]]
    on_loss = [r for r in ours if (r.get("at_its_try") or {}).get("side") == RF.LOSS]
    own = [r for r in ours if (r.get("at_its_try") or {}).get("closes") in CLOSED_BY_OWN]
    return [
        {"clause": "W1", "what": "at least half of the lost points are in a conflict",
         "reading": {"conflict": conflict, "of": lost, "share": frac(share(conflict, lost))},
         "holds": lost > 0 and F(conflict, lost) >= W_HALF},
        {"clause": "W2", "what": "at least half of the lost points are where both rules of a "
                                 "refused edge with its winner of the part's queue stand",
         "reading": {"held": held, "of": lost, "share": frac(share(held, lost))},
         "holds": lost > 0 and F(held, lost) >= W_HALF},
        {"clause": "W3", "what": "every refused edge holding lost points with its winner of the "
                                 "part's queue was tried at its loser's birth",
         "reading": {"on_the_newborns_loss": len(on_loss), "of": len(ours),
                     "sides": [(r["winner"], r["loser"],
                                (r.get("at_its_try") or {}).get("side")) for r in ours]},
         "holds": bool(ours) and len(on_loss) == len(ours)},
        {"clause": "W4", "what": "at least half of those closed their cycle through the "
                                 "newborn's own edges",
         "reading": {"own_or_either": len(own), "of": len(ours),
                     "closes": [(r["winner"], r["loser"],
                                 (r.get("at_its_try") or {}).get("closes")) for r in ours]},
         "holds": bool(ours) and F(len(own), len(ours)) >= W_HALF},
    ]


def expectation_b(c: dict[str, Any], n: dict[str, Any], gap: dict[str, Any]) -> list[dict]:
    g05, g04 = gap["gap_by_part"][H05], gap["gap_by_part"][H04]
    rule_257 = next((t["first_call"]["rule_born"] for t in c["tickets"]
                     if t["idx"] == CASE_257 and "first_call" in t), None)
    inside_257 = next((r["inside_it"][H05] for r in gap["rules"] if r["rule_id"] == rule_257),
                      False)
    alone04 = gap["by_class"][ALONE][H04]
    c_esc = {t["idx"] for t in c["tickets"] if t["escalated"]}
    moved = [t for t in n["tickets"] if t["idx"] in c_esc and not t["escalated"]]
    noticed = [t for t in moved if (t.get("decided_by") or {}).get("birth_carried_the_notice")]
    ways = n["reading"]["ways"]
    return [
        {"clause": "Q1", "what": "the gap holds points of H05's part, every one inside v1c r1's "
                                 "rule born at case 257",
         "reading": {"gap_in_H05": g05, "rule_257": rule_257, "all_inside_it": inside_257},
         "holds": g05 > 0 and rule_257 is not None and bool(inside_257)},
        {"clause": "Q2", "what": "at least half of the gap's points in H04's part are this run "
                                 "alone's",
         "reading": {"this_run_alone": alone04, "of": g04, "share": frac(share(alone04, g04))},
         "holds": g04 > 0 and F(alone04, g04) >= Q_HALF},
        {"clause": "Q3", "what": "every ticket of the queue that escalated in v1c r1 and met v1n "
                                 "r1's base as a decision was decided by a rule born at an "
                                 "impasse under the notice",
         "reading": {"under_the_notice": len(noticed), "of": len(moved),
                     "tickets": [(t["idx"], (t.get("decided_by") or {}).get("rule_id"),
                                  (t.get("decided_by") or {}).get("born_at"),
                                  (t.get("decided_by") or {}).get("birth_cause"))
                                 for t in moved]},
         "holds": bool(moved) and len(noticed) == len(moved)},
        {"clause": "Q4", "what": "at least half of v1n r1's lost points of the queue are "
                                 "unwritten",
         "reading": {"unwritten": ways["unwritten"], "of": ways["lost"],
                     "share": frac(share(ways["unwritten"], ways["lost"]))},
         "holds": ways["lost"] > 0 and F(ways["unwritten"], ways["lost"]) >= Q_HALF},
    ]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

GATES = {
    1: "the base is the run's, and its lost points by governing rule are Stage C's",
    2: "the ways partition each part read",
    3: "every whole birth read is in the base and holds its part whole",
    4: "every refused edge analysed was refused at its first try by a path, and the replay "
       "is the base",
    5: "channel/lost.py's gates pass for the queue, and its first calls are Stage C's",
    6: "the notice was sent at the run's impasses, and under v1c nowhere",
}


def facts_of(record: dict, stage_c_run: dict[str, Any], a: dict[str, Any], b: dict[str, Any],
             parts: dict[str, int], truth_q: int) -> dict[str, bool]:
    """What the six gates read of one run."""
    final = b["_engine"]
    sc = {d["idx"]: d for d in stage_c_run["first_drafts"]}
    firsts = [{**x["first_call"], "idx": x["idx"]} for x in b["tickets"] if "first_call" in x]
    imp = sorted(x["idx"] for x in record["escalations"] if x["kind"] == plan.IMPASSE)
    wholes = [x for p in a["parts"].values() for x in p["whole_births"]]
    return {
        "walked": bool(b["reading"]["gates"][0]["passes"]),    # channel/lost.py's gate 1
        "lost_is_stage_c": json.loads(json.dumps(R.lost_by_causes(record)))
        == stage_c_run["lost"],
        "parts_partition": all(p["partitions"] for p in a["parts"].values())
        and all(p["partitions"] for p in b["by_part"].values())
        and L.partitions(L.ways(final, truth_q, ONCALL), truth_q)
        and O.parts_partition(parts, truth_q),
        "wholes_hold": all(x["holds_the_part"] and x["rule_id"] in final.ext for x in wholes),
        "refusals_are_the_log": bool(a["replay_log_ok"] and a["replay_met_ok"]
                                     and a["replay_is_the_base"]),
        "queue_is_stage_c": all(g["passes"] for g in b["reading"]["gates"])
        and all(sc.get(x["idx"], {}).get("class") == x["class"]
                and sc.get(x["idx"], {}).get("verdict") == x["verdict"] for x in firsts),
        "notice_where_said": sorted(record.get("notice_at") or [])
        == (imp if record.get("arm") == "v1n" else []),
    }


def gates(facts: dict[str, dict[str, bool]]) -> list[dict[str, Any]]:
    """The six gates, run by run."""
    keys = {1: ("walked", "lost_is_stage_c"), 2: ("parts_partition",), 3: ("wholes_hold",),
            4: ("refusals_are_the_log",), 5: ("queue_is_stage_c",), 6: ("notice_where_said",)}
    return [{"run": t, "gate": g, "what": GATES[g], "passes": all(f[k] for k in keys[g])}
            for t, f in facts.items() for g in sorted(GATES)]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def private(x: Any) -> Any:
    """Drops the masks and engines a reading keeps for its clauses."""
    if isinstance(x, dict):
        return {k: private(v) for k, v in x.items() if not str(k).startswith("_")}
    if isinstance(x, list):
        return [private(v) for v in x]
    return x


def read_all() -> tuple[dict[str, dict], dict[str, Any]]:
    records = {tag(arm, rep): json.loads(plan.run_path(arm, rep).read_text())
               for arm, rep in plan.schedule()}
    return records, json.loads(plan.score_path().read_text())


def read_everything(records: dict[str, dict], stage_c: dict[str, Any]) -> dict[str, Any]:
    space, cases, regions, truth, queues = R._world()
    masks = PC.governed_masks(regions)
    truth_q = truth[ONCALL]
    parts = O.parts(truth_q, regions)
    runs = stage_c["IM-g"]["runs"]
    wholes, queue_runs = {}, {}
    for t, rec in records.items():
        wholes[t] = read_wholes(rec, MI.final_engine(rec), space, truth, masks, queues)
        right = runs[t]["recall_space"][ONCALL][0]
        queue_runs[t] = read_queue(rec, rec["arm"], space, cases, truth_q, regions, parts, right)
    gaps = {}
    for k in range(1, plan.REPS + 1):
        c, n = tag("v1c", k), tag("v1n", k)
        gaps[f"r{k}"] = read_gap(queue_runs[c], queue_runs[n], records[c], records[n], space,
                                 parts)
    facts = {t: facts_of(rec, runs[t], wholes[t], queue_runs[t], parts, truth_q)
             for t, rec in records.items()}
    return {"wholes": wholes, "queues": queue_runs, "gaps": gaps, "facts": facts,
            "added": added(records, space, cases)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="What two of v1n's bases lost, and through what "
                                             "(POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 6, print pass or fail alone, and write nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"impasse/lost.py writes {record_path()}")
    records, stage_c = read_all()
    got = read_everything(records, stage_c)
    checked = gates(got["facts"]) + arrivals_gate(records, got["added"])
    for g in checked:
        print(f"  gate {g['gate']} run {g['run']}: {'PASS' if g['passes'] else 'FAIL'}"
              f"  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    a_run, b = tag(*A_RUN), B_DRAWS
    clauses = (expectation_a(got["wholes"][a_run])
               + expectation_b(got["queues"][tag("v1c", b)], got["queues"][tag("v1n", b)],
                               got["gaps"][f"r{b}"]))
    record_path().write_text(json.dumps(st._rounded({"_env": environment(), **private({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {"runs": {tag(arm, rep): str(plan.run_path(arm, rep))
                            for arm, rep in plan.schedule()},
                   "score": str(plan.score_path()),
                   "score_from": stage_c["_env"].get("git_commit")},
        "surface": "the exhaustive space, 134,400 points; B's tickets are the corpus's",
        "runs_the_expectation_reads": {"W1-W4": a_run,
                                       "Q1-Q4": [tag("v1c", b), tag("v1n", b)]},
        "constants": {"W_HALF": str(W_HALF), "Q_HALF": str(Q_HALF), "CASE_257": CASE_257,
                      "CLOSED_BY_OWN": list(CLOSED_BY_OWN)},
        "gates": checked,
        "whole_births": got["wholes"],
        "rarest_queue": got["queues"],
        "gaps": got["gaps"],
        "expectation": clauses,
        "added_after_the_first_run": got["added"],
    })}), indent=2, default=RF.plain, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
