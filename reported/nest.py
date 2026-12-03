"""
WHY THE LOOP'S FIRST CALL NESTS IN A CROSSING RULE.
`RP-a` was refuted, thinly. At the reported errors whose rule that decided crosses
the governing region, v1r's first calls wrote the region whole in 25 of 66,
pooled, and v1c's in 26 of 74 (`FINDINGS_REPORTED.md`, *The first-call drafts at
the reported errors*). Asked alone, at the 62 of `PLAN_DECIDED.md`'s tickets whose
frozen rule crosses the region, the same notice wrote it whole in 63 of 124
answers, and v2b's paragraph in 41 of 121 (`FINDINGS_DECIDED.md`, *The rule that
decided*). Told the rule, the first call nests its draft in it: 44 of v1r's 78
drafts at the reported errors lay inside the rule, and 132 of arm `d`'s 220
right-queue answers. Item 1 of that record's *What Stage C does not settle*, and
`IDEAS.md`, *What `PLAN_REPORTED.md` opens*, ask why the loop's first call nests
in a crossing rule, where asked alone it wrote the region whole more often. Asked
for by Sergi on 2026-12-03, after he was told what the project leaves open. Free
on the records. POST-RUN.

--------------------------------------------------------------------------
THE TWO POPULATIONS
--------------------------------------------------------------------------
- **A crossing first call** is the first call of an escalation at a reported
  error of one of the six runs, `results_reported/loop_{v1c,v1r}_r{1,2,3}.json`,
  whose rule that decided crosses the governing region as Stage C reads it
  (`reported/references.py`'s `rule_vs_region`), and whose draft names the right
  queue and a valid rule: `whole_X`'s denominator. v1r's runs hold 66 and v1c's
  74.
- **A crossing answer** is an answer of `PLAN_DECIDED.md`'s two passes, valid as
  its §0 reads it, at a ticket whose frozen rule crosses the governing region
  (its Stage A's `relation`), naming the right queue and a valid rule: `DE-f`'s
  row *crosses it*. Arm `d` holds 124 at 62 tickets, and arm `v` 121.
- **Both are the same text.** v1r's first call at a reported error is arm `d`'s
  prompt with the loop's decision in place of the frozen one, under the same
  model, request and provider (`reported/gain.py`'s gate 3). What can part them
  is the ticket, the rule the notice names, and the draw.

--------------------------------------------------------------------------
WHAT EACH IS READ BY
--------------------------------------------------------------------------
- **The part** of a governing rule is its region less every earlier listed
  rule's (`placement/cost.py`'s `governed_masks`). A draft is *whole* when it
  names the governing rule's queue and holds the part: Stage C's class.
- **The rule against the part.** A ticket lies in its governing rule's part, and
  the rule that decided matches it, so that rule meets the part. A rule that
  crosses the region either **holds the part**, every point of it, or **cuts
  the part**.
- **A nest** is a draft strictly inside the rule that decided (`draft_vs_rule`
  `inside`). A nest holds no point the rule lacks, so a nest is whole only where
  the rule holds the part.
- **The base held a right rule** at a reported error when a rule of the run born
  before the error, of the ticket's queue, matched the ticket:
  `PLAN_DECIDED.md`'s figure 5, `decided/sample.py`'s `held_a_right_rule`,
  called on the loop's records.
- **v2b's paragraph's pool at a ticket** is every draw of its bytes at that
  ticket, over every record that sent them under `PLAN_REPORTED.md`'s request,
  as `reported/gain.py` pools them. v2b's paragraph hides the base, so its bytes
  at a ticket are one under every base. **A pool's share whole** is its
  right-queue draws' share whole. **The mean pool share** of a set of first calls
  is the mean over those whose pool holds a right-queue draw, each weighed alike.

--------------------------------------------------------------------------
WHAT IS READ BESIDE, WITH NO EXPECTATION
--------------------------------------------------------------------------
- each population's crossing first calls or answers, v1r's, v1c's, arm `d`'s and
  arm `v`'s, by the rule against the part: how many, how many whole, how many
  nest, how many nests are whole, and how many are exactly the region cut by the
  rule;
- each population's whole share standardised: its shares within the two strata
  weighed by another population's mix;
- the same by the ticket's queue, and by whether the base held a right rule;
- each population's mean pool share, and its own share whole beside it;
- the tickets both v1r's runs and arm `d` read at a crossing rule: each one's
  rules against the part, and its whole counts;
- v1r's crossing first calls whose prompt is an ask's of arm `d`, byte for byte.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. **The first calls are Stage C's.** In each of the six runs, every first call
     at a reported error, rebuilt, has Stage C's class, governing rule, rule that
     decided, relations and cut, and each run's crossing counts are its
     `whole_X` counts.
  2. **The answers are `PLAN_DECIDED.md`'s.** Every ticket's frozen rule stands
     against its region as its Stage A's `relation` says; under arms `d` and
     `v`, the whole share at the crossing tickets is its Stage C's, and each
     arm's right-queue answers stand against the frozen rule as its Stage C
     counts them.
  3. **The texts.** The notice is where the records say, each naming the
     record's decision; arm `d` is the notice filled with its frozen error, byte
     for byte; v2b's paragraph's bytes are one under every builder; and the
     asks' digests are their builders' (`reported/gain.py`'s, called).
  4. **The request.** Every record pooled kept `PLAN_REPORTED.md`'s request, no
     answer pooled was served by another provider, and every first call of the
     six runs is its escalation's round 0, asked once (`reported/gain.py`'s,
     called).
  5. **The parts.** They partition the space; every ticket read lies in its
     governing rule's part; every rule that decided meets that part; and no
     whole draft lies inside a rule that cuts the part.

It refuses to write if any gate fails, and while the plan is unsigned, like
every writer of the package. `--dry-run` runs the gates, prints pass or fail
alone, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
  N1. **The loop nests as often as asked alone.** Of v1r's crossing first calls,
      its three runs pooled, the share that nests, less that share of arm `d`'s
      crossing answers, lies within 1/10 either way.
  N2. **The loop's crossing rules hold the part less often.** Of v1r's crossing
      first calls, pooled, the share whose rule holds the part, less that share
      of arm `d`'s crossing answers, is −1/10 or less.
  N3. **Where the rule cuts the part, the loop writes it whole as often as asked
      alone.** Of v1r's crossing first calls whose rule cuts the part, pooled,
      the share whole, less that share of arm `d`'s crossing answers whose rule
      cuts the part, lies within 1/10 either way.
  N4. **At the loop's own crossing tickets, the notice does not beat v2b's
      paragraph by a tenth.** Over v1r's crossing first calls, pooled, the share
      whole less the mean pool share is below 1/10.
  N5. **The two arms' crossing tickets are alike for v2b's paragraph.** v1r's
      crossing first calls' mean pool share, less v1c's, lies within 1/10 either
      way.

A share or a mean over nothing has no value, and a clause that reads one fails.

**The drafter's account.**
- **N5, trusted most.** The two arms' runs read the same draws, so their reported
  errors lie among the same arrivals, and a ticket's pool does not move with the
  base. Their bases differ, so their errors do not fall at the same tickets, and
  the drafter expects that to wash out over 66 and 74 first calls.
- **N1.** From the published tables, by an estimate. If every draft at a rule
  that holds the region lies inside it, and at most the two drafts at rules that
  lie inside the region nest, v1r's crossing first calls nest at 32 to 34 of 66.
  On the same assumption arm `d`'s 132 nests, less about 62 at rules that hold
  the region and at most 28 at rules that lie inside it, leave 42 to 70 of 124.
  The drafter expects both near a half, and the text and the model are the same.
- **N4.** Pooled, v1r's 25 of 66 stood against v1c's 26 of 74. If v1c's first
  calls stand for v2b's paragraph at its tickets, as N5 expects, the gap at
  v1r's own tickets should be about `RP-a`'s pooled one, 0.0274.
- **N3.** Where the rule cuts the part, a nest is never whole, and a whole draft
  is one that leaves the rule. Given a rule of that kind and a ticket, the loop's
  first call and the ask send one text to one model under one request, a day
  apart, and `DE-a` held across plans. The drafter expects the same share.
- **N2, the bet.** If N1 and N3 hold, and the loop still writes the region whole
  less often than the asks, the difference lies in the rules the notice names,
  and holding the part is what turns a nest whole. The drafter has no figure for
  it. It reasons that v1r's bases grow by the loop's own births, many of them
  nests and cuts, so that a later ticket decided wrongly is decided by a narrow
  rule more often than the errors `PLAN_DECIDED.md` drew, one a ticket, from
  thirty runs of five plans at every stage of a run.

**What the drafter had seen**:
- `FINDINGS_REPORTED.md` whole, `FINDINGS_DECIDED.md`'s Stage C, and the items
  `STATUS.md` and `IDEAS.md` carry on `PLAN_REPORTED.md` and `PLAN_DECIDED.md`;
- the code of `reported/gain.py`, `reported/references.py`'s `drafts_of` and
  `relation`, `decided/sample.py`'s `held_a_right_rule` and `relation`,
  `decided/score.py`'s `classed_rows` and `to_the_rule`, `placement/cost.py`'s
  `governed_masks` and `whole/references.py`'s `first_drafts`;
- the field names of a loop record, read in this plan's `loop_smoke.json`; the
  keys of `score.json`, of a run's first drafts and of `PLAN_DECIDED.md`'s
  `score.json` and of a ticket of its `sample.json`, with no value read.

**What the drafter had not seen**: any first call, rule, decision or answer of the
six runs or of `PLAN_DECIDED.md`'s sessions beyond what the two records table;
any pool beyond what `FINDINGS_REPORTED.md`'s *One thing Stage C left free*
quotes; and `results_reported/nest.json`, which did not exist.

The dry run ran before the expectation was committed, and printed pass or fail
alone.

--------------------------------------------------------------------------
ADDED AFTER THE FIRST RUN: THE SAME PROMPTS, THE NOTICE AT THE TICKET, AND THE COVER
--------------------------------------------------------------------------
The first run found that no rule that crosses the region holds the part, in any
of the four populations: N2's stratum was empty, N3 read every crossing first
call, and every nest in a crossing rule is a cut. It found the loop nesting
about as often as asked alone, and, at the loop's own tickets, the notice
writing the part whole more often than v2b's paragraph draws there, by more
than a tenth. What is left of the gap to the asks lies in the rules the notice
names, or in the draw. So this part reads:
- **the same prompts**: every v1r crossing first call whose bytes another draw
  in the records also sent, in another loop run, the smoke run or any session of
  `PLAN_DECIDED.md`, with that prompt's other draws: how many, of the right
  queue, whole, and nesting in the rule it names;
- **the notice at the ticket**: for every v1r crossing first call, every other
  draw of the notice at its ticket, whatever decision it named: its share whole,
  and the first calls' own share beside their mean, as N4 reads v2b's
  paragraph's pools;
- **how much of the part the rule covers**: each population's crossing rows by
  the share of the part's points the rule that decided holds, in four bands,
  with how many nest and how many are whole, and the mean share where the draft
  nests and where it does not.

It was written after the five clauses above had been read. It carries no
expectation and moves no clause.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Asked for by Sergi on 2026-12-03, after Stage C. The expectation
above was written and committed before the reading ran. Not a signed row, not on
`STATUS.md`'s scoreboard, not a calibration event. Zero API calls.

Usage:  python3 -m reported.nest --dry-run   # gates 1 to 5; writes nothing
        PYTHONHASHSEED=0 python3 -m reported.nest
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable

from harness.provenance import describe, environment

from decided import errors as d_errors
from decided import plan as decided_plan
from decided import sample as d_sample
from decided import score as d_score
from impasse import draws as ID
from impasse import notice as NO
from manual import instrument as MI
from placement import cost as PC
from placement import oncall as PO
from reasoned_loop import governed as gv
from reuse import structure as st

from . import gain as G
from . import plan
from . import references as R

F = Fraction
TENTH = F(1, 10)
V1R, V1C = "v1r", "v1c"
D, V = "d", "v"
LOOP_ARMS = (V1R, V1C)
ASK_ARMS = (D, V)
POPULATIONS = LOOP_ARMS + ASK_ARMS
WHOLE, INSIDE, CROSSING = R.WHOLE, R.INSIDE, R.CROSSING
LEFT_OUT = R.LEFT_OUT_OF_THE_SHARE                  # wrong_queue, no_rule

# A rule that decided, against the governing rule's part.
HOLDS_PART, CUTS_PART, MISSES_PART = "holds_the_part", "cuts_the_part", "misses_the_part"
PART_RELATIONS = (HOLDS_PART, CUTS_PART)

# PLAN_DECIDED.md names a relation as decided/sample.py does; this reading in
# reported/references.py's words.
TO_REPORTED = {d_sample.INSIDE: R.INSIDE, d_sample.CROSSES: R.CROSSING,
               d_sample.HOLDS: R.HOLDING, d_sample.EQUAL: R.EQUAL, d_sample.APART: R.APART}
TO_DECIDED = {v: k for k, v in TO_REPORTED.items()}

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-03, after Stage C. The expectation in the "
    "module's docstring was written and committed before the reading ran. Not a signed row; "
    "no verdict moves.")

jsonable = NO.jsonable


def record_path() -> Path:
    return plan.OUT / "nest.json"


def load(path: Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


def ratio(part: int, whole: int) -> Fraction | None:
    return F(part, whole) if whole else None


def less(a: Fraction | None, b: Fraction | None) -> Fraction | None:
    return None if a is None or b is None else a - b


@lru_cache(maxsize=None)
def parts() -> dict[str, int]:
    """Each listed rule's part: its region less every earlier rule's."""
    return PC.governed_masks(R._world()[2])


def against_the_part(rule_ext: int, part: int) -> str:
    """A rule's extension against a governing rule's part."""
    if not rule_ext & part:
        return MISSES_PART
    return HOLDS_PART if not part & ~rule_ext else CUTS_PART


def crossing(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The rows read: right queue and a valid rule, at a rule that crosses the
    governing region."""
    return [r for r in rows if r["right_queue"] and r["rule_vs_region"] == CROSSING]


# ---------------------------------------------------------------------------
# The loop's first calls at the reported errors
# ---------------------------------------------------------------------------

def loop_rows(arm: str, rep: int, rec: dict[str, Any]) -> list[dict[str, Any]]:
    """Every first call at a reported error of one run: Stage C's draft, the rule
    that decided against the part, whether the base held a right rule, and the
    digest of the messages it sent."""
    world = R._world()
    space, queues = world[0], world[4]
    rules = {r["rule_id"]: r for r in rec["rules"]}
    escs = {e["idx"]: e for e in rec["escalations"]}
    out = []
    for d in R.drafts_of(rec):
        if d["cause"] != plan.ERROR:
            continue
        ext = R.extension(rules[d["decided_rule"]]["conditions"])
        queue = queues[d["governing"]]
        payload = ((escs[d["idx"]].get("calls") or [{}])[0].get("payload")) or {}
        draft = PO.draft_ext(payload, space) if payload.get("conditions") else None
        out.append({
            "arm": arm, "rep": rep, "ticket": d["idx"], "governing": d["governing"],
            "queue": queue, "rule": d["decided_rule"], "rule_queue": d["decided_queue"],
            "rule_vs_region": d["rule_vs_region"],
            "rule_vs_part": against_the_part(ext, parts()[d["governing"]]),
            "class": d["class"], "right_queue": d["class"] not in LEFT_OUT,
            "draft_vs_rule": d["draft_vs_rule"], "cut_by_the_rule": d["cut_by_the_rule"],
            "held": d_sample.held_a_right_rule(rec, d["idx"], queue, world),
            "in_the_part": bool(gv.point_of(MI.corpus()[d["idx"]], space)
                                & parts()[d["governing"]]),
            "whole_nest_where_cut": (d["class"] == WHOLE and draft is not None
                                     and R.relation(draft, ext) == INSIDE
                                     and against_the_part(ext, parts()[d["governing"]])
                                     != HOLDS_PART),
            "digest": G.first_digest(rec, escs[d["idx"]])})
    return out


def loop_runs() -> dict[str, dict[str, Any]]:
    return {plan.tag(arm, rep): load(plan.run_path(arm, rep)) for arm, rep in plan.schedule()}


def every_loop_row(runs: dict[str, dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    out = {}
    for arm, rep in plan.schedule():
        t = plan.tag(arm, rep)
        out[t] = loop_rows(arm, rep, runs[t])
    return out


# ---------------------------------------------------------------------------
# PLAN_DECIDED.md's answers
# ---------------------------------------------------------------------------

def decided_records() -> dict[str, dict[str, Any]]:
    return {s: load(decided_plan.ask_path(s)) for s in decided_plan.PASSES}


def ask_rows(records: dict[str, dict[str, Any]], sample: dict[str, Any]
             ) -> list[dict[str, Any]]:
    """Every answer of arms `d` and `v` over the two passes, classed as
    `PLAN_DECIDED.md`'s Stage C classes it, with its ticket's frozen rule
    against the region and the part."""
    world = R._world()
    space, regions = world[0], world[2]
    tickets = sample["tickets"]
    out = []
    for r in d_score.classed_rows(records, tickets):
        if r["arm"] not in ASK_ARMS:
            continue
        t = r["ticket"]
        tk = tickets[str(t)]
        _, _, rid, rqueue, conditions = d_errors.ERRORS[t]
        ext = d_sample.extension(conditions, space)
        right = bool(r["valid"]) and r["class"] not in LEFT_OUT
        draft = PO.draft_ext(r["payload"], space) if right else None
        out.append({
            "arm": r["arm"], "session": r["session"], "ticket": t, "rep": r.get("rep", 0),
            "governing": tk["governing"], "queue": tk["queue"], "rule": rid,
            "rule_queue": rqueue, "rule_vs_region": TO_REPORTED[tk["relation"]],
            "rule_vs_part": against_the_part(ext, parts()[tk["governing"]]),
            "valid": bool(r["valid"]), "class": r["class"], "right_queue": right,
            "draft_vs_rule": TO_REPORTED.get(r["to_the_rule"]) if right else None,
            "cut_by_the_rule": (draft == regions[tk["governing"]] & ext) if right else None,
            "held": bool(tk["held_a_right_rule"]),
            "in_the_part": bool(gv.point_of(MI.corpus()[t], space) & parts()[tk["governing"]]),
            "whole_nest_where_cut": (right and r["class"] == WHOLE
                                     and R.relation(draft, ext) == INSIDE
                                     and against_the_part(ext, parts()[tk["governing"]])
                                     != HOLDS_PART),
            "digest": G.ask_digest("decided", r["arm"], t, r.get("rep", 0))})
    return out


# ---------------------------------------------------------------------------
# The tallies
# ---------------------------------------------------------------------------

def tally(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Over rows already read: how many, whole, nesting, whole nests and exactly
    cut by the rule; the share whose rule holds the part; and each of the two
    strata the same way."""
    def counts(xs: list[dict[str, Any]]) -> dict[str, Any]:
        n = len(xs)
        whole = sum(1 for r in xs if r["class"] == WHOLE)
        nests = sum(1 for r in xs if r["draft_vs_rule"] == INSIDE)
        return {"n": n, "whole": whole, "nests": nests,
                "whole_nests": sum(1 for r in xs
                                   if r["class"] == WHOLE and r["draft_vs_rule"] == INSIDE),
                "exactly_cut": sum(1 for r in xs if r["cut_by_the_rule"]),
                "share_whole": ratio(whole, n), "share_nests": ratio(nests, n),
                "by_draft_vs_rule": dict(sorted(Counter(str(r["draft_vs_rule"])
                                                        for r in xs).items()))}
    out = counts(rows)
    holds = sum(1 for r in rows if r["rule_vs_part"] == HOLDS_PART)
    out.update(holds_the_part=holds, share_holds=ratio(holds, len(rows)),
               by_part={rel: counts([r for r in rows if r["rule_vs_part"] == rel])
                        for rel in PART_RELATIONS})
    return out


def standardised(within: dict[str, Any], mix: dict[str, Any]) -> Fraction | None:
    """One population's whole shares within the two strata, weighed by
    another's share whose rule holds the part."""
    s = mix["share_holds"]
    w_h = within["by_part"][HOLDS_PART]["share_whole"]
    w_c = within["by_part"][CUTS_PART]["share_whole"]
    if s is None or w_c is None or (w_h is None and s):
        return None
    return s * (w_h or 0) + (1 - s) * w_c


def grouped(rows: list[dict[str, Any]], key: Callable[[dict], Any]) -> dict[str, Any]:
    groups: dict[str, list[dict[str, Any]]] = {}
    for r in rows:
        groups.setdefault(str(key(r)), []).append(r)
    return {k: tally(v) for k, v in sorted(groups.items())}


def populations(loop: dict[str, list[dict]], asks: list[dict]) -> dict[str, list[dict]]:
    """Each population's crossing rows: the loop's arms pooled over their runs,
    and the asks' arms over both passes."""
    out = {arm: crossing([r for t, rows in loop.items() for r in rows if r["arm"] == arm])
           for arm in LOOP_ARMS}
    out.update({arm: crossing([r for r in asks if r["arm"] == arm]) for arm in ASK_ARMS})
    return out


# ---------------------------------------------------------------------------
# v2b's paragraph's pools
# ---------------------------------------------------------------------------

def pool_share(pools: dict[str, list[dict]], ticket: int) -> dict[str, Any]:
    return G.whole_share(pools.get(G.v_digest(ticket), []))


def at_the_pools(rows: list[dict[str, Any]], pools: dict[str, list[dict]]
                 ) -> dict[str, Any]:
    """A set of rows' own share whole beside their mean pool share, over the rows
    whose pool holds a right-queue draw, each weighed alike."""
    kept, without = [], 0
    for r in rows:
        s = pool_share(pools, r["ticket"])["share"]
        if s is None:
            without += 1
            continue
        kept.append((r, s))
    own = ratio(sum(1 for r, _ in kept if r["class"] == WHOLE), len(kept))
    mean = sum((s for _, s in kept), F(0)) / len(kept) if kept else None
    return {"rows": len(rows), "with_a_pool": len(kept), "without_a_pool": without,
            "own_share_whole": own, "mean_pool_share": mean,
            "own_less_pool": less(own, mean)}


# ---------------------------------------------------------------------------
# Where the loop and the asks meet
# ---------------------------------------------------------------------------

def shared_tickets(pop: dict[str, list[dict]]) -> list[dict[str, Any]]:
    """The tickets v1r's runs and arm `d` both read at a crossing rule."""
    out = []
    by_ticket = {arm: {} for arm in (V1R, D)}
    for arm in (V1R, D):
        for r in pop[arm]:
            by_ticket[arm].setdefault(r["ticket"], []).append(r)
    for t in sorted(set(by_ticket[V1R]) & set(by_ticket[D])):
        side = {}
        for arm in (V1R, D):
            xs = by_ticket[arm][t]
            side[arm] = {"rules": sorted({(r["rule"], r["rule_queue"], r["rule_vs_part"])
                                          for r in xs}),
                         "n": len(xs), "whole": sum(1 for r in xs if r["class"] == WHOLE),
                         "nests": sum(1 for r in xs if r["draft_vs_rule"] == INSIDE)}
        out.append({"ticket": t, "governing": by_ticket[D][t][0]["governing"],
                    "queue": by_ticket[D][t][0]["queue"], **side})
    return out


def same_bytes(pop: dict[str, list[dict]], asks: list[dict]) -> dict[str, Any]:
    """v1r's crossing first calls whose prompt is an ask's of arm `d`."""
    d_digests = {r["digest"] for r in asks if r["arm"] == D}
    hits = [r for r in pop[V1R] if r["digest"] in d_digests]
    return {"first_calls": len(hits),
            "tickets": sorted({r["ticket"] for r in hits}),
            "whole": sum(1 for r in hits if r["class"] == WHOLE)}


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def expectation(tallies: dict[str, dict[str, Any]], at_pools: dict[str, dict[str, Any]]
                ) -> list[dict[str, Any]]:
    r, d = tallies[V1R], tallies[D]
    n1 = less(r["share_nests"], d["share_nests"])
    n2 = less(r["share_holds"], d["share_holds"])
    n3 = less(r["by_part"][CUTS_PART]["share_whole"], d["by_part"][CUTS_PART]["share_whole"])
    n4 = at_pools[V1R]["own_less_pool"]
    n5 = less(at_pools[V1R]["mean_pool_share"], at_pools[V1C]["mean_pool_share"])

    def within(x: Fraction | None) -> bool:
        return x is not None and -TENTH <= x <= TENTH

    return [
        {"clause": "N1", "what": "of v1r's crossing first calls, pooled, the share that nests, "
                                 "less that share of arm d's crossing answers, lies within "
                                 "1/10 either way",
         "reading": {V1R: [r["nests"], r["n"]], D: [d["nests"], d["n"]], "difference": n1},
         "holds": within(n1)},
        {"clause": "N2", "what": "of v1r's crossing first calls, pooled, the share whose rule "
                                 "holds the part, less that share of arm d's crossing answers, "
                                 "is -1/10 or less",
         "reading": {V1R: [r["holds_the_part"], r["n"]], D: [d["holds_the_part"], d["n"]],
                     "difference": n2},
         "holds": n2 is not None and n2 <= -TENTH},
        {"clause": "N3", "what": "where the rule cuts the part, v1r's crossing first calls' share "
                                 "whole, less arm d's crossing answers', lies within 1/10 "
                                 "either way",
         "reading": {V1R: [r["by_part"][CUTS_PART]["whole"], r["by_part"][CUTS_PART]["n"]],
                     D: [d["by_part"][CUTS_PART]["whole"], d["by_part"][CUTS_PART]["n"]],
                     "difference": n3},
         "holds": within(n3)},
        {"clause": "N4", "what": "over v1r's crossing first calls, pooled, the share whole less "
                                 "the mean pool share is below 1/10",
         "reading": at_pools[V1R], "holds": n4 is not None and n4 < TENTH},
        {"clause": "N5", "what": "v1r's crossing first calls' mean pool share, less v1c's, lies "
                                 "within 1/10 either way",
         "reading": {V1R: at_pools[V1R]["mean_pool_share"],
                     V1C: at_pools[V1C]["mean_pool_share"], "difference": n5},
         "holds": within(n5)},
    ]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

FIRSTS = (("class", "class"), ("governing", "governing"), ("rule", "decided_rule"),
          ("rule_vs_region", "rule_vs_region"), ("draft_vs_rule", "draft_vs_rule"),
          ("cut_by_the_rule", "cut_by_the_rule"))


def firsts_ok(loop: dict[str, list[dict]], stage_c: dict[str, Any]) -> bool:
    if not loop or set(loop) != set(stage_c):
        return False
    for t, rows in loop.items():
        stored = {d["idx"]: d for d in stage_c[t]["first_drafts"] if d["cause"] == plan.ERROR}
        mine = {r["ticket"]: r for r in rows}
        if not mine or sorted(mine) != sorted(stored):
            return False
        for idx, s in stored.items():
            if any(mine[idx][a] != s[b] for a, b in FIRSTS):
                return False
        cross = crossing(rows)
        if [sum(1 for r in cross if r["class"] == WHOLE), len(cross)] != list(
                stage_c[t]["whole_X_counts"]):
            return False
    return True


def answers_ok(asks: list[dict], sample: dict[str, Any], decided_c: dict[str, Any]) -> bool:
    space, _, regions, _, _ = R._world()
    tickets = sample.get("tickets") or {}
    if not asks or not tickets:
        return False
    for t, tk in tickets.items():
        ext = d_sample.extension(d_errors.ERRORS[int(t)][4], space)
        if d_sample.relation(ext, regions[tk["governing"]]) != tk["relation"]:
            return False
    h = decided_c["DE-h"]
    for arm in ASK_ARMS:
        rows = [r for r in asks if r["arm"] == arm]
        cross = crossing(rows)
        if not cross:
            return False
        got = F(sum(1 for r in cross if r["class"] == WHOLE), len(cross))
        if str(got) != h["by_the_rules_relation"][d_sample.CROSSES][arm]["W"]["fraction"]:
            return False
        by = Counter(TO_DECIDED[r["draft_vs_rule"]] for r in rows if r["right_queue"])
        if dict(by) != h["to_the_rule"][arm]["by_relation"]:
            return False
    return True


def light_runs(runs: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """What `reported/gain.py`'s checks on the notice and the rounds read of a run."""
    return {t: {"record": rec, "escalations": {e["idx"]: e for e in rec["escalations"]},
                "notice": G.named_at(rec), "rows": {r["idx"]: r for r in rec["records"]}}
            for t, rec in runs.items()}


def parts_ok(loop: dict[str, list[dict]], asks: list[dict]) -> bool:
    rows = [r for xs in loop.values() for r in xs] + list(asks)
    if not rows or not PC.partitions(parts(), MI.space().full):
        return False
    return all(r["in_the_part"] and r["rule_vs_part"] != MISSES_PART
               and not r["whole_nest_where_cut"] for r in rows)


def facts_of(runs, loop, asks, sample, decided_c, stage_c, loops, ask_recs, bridge,
             draws) -> dict[str, bool]:
    light = light_runs(runs)
    return {
        "firsts": firsts_ok(loop, stage_c),
        "answers": answers_ok(asks, sample, decided_c),
        "notices": G.notices_ok(light),
        "decided_d": G.decided_d_ok(),
        "v_bytes": G.v_bytes_ok(draws),
        "ask_digests": G.ask_digests_ok(ask_recs),
        "request": G.request_ok(loops, ask_recs, bridge),
        "served": G.served_ok(loops, ask_recs, bridge),
        "once": G.once_ok(light),
        "parts": parts_ok(loop, asks),
    }


def gates(facts: dict[str, bool]) -> list[dict[str, Any]]:
    return [
        {"gate": 1, "what": "every first call at a reported error of the six runs is Stage "
                            "C's, and each run's crossing counts are its whole_X counts",
         "passes": facts["firsts"]},
        {"gate": 2, "what": "every frozen rule stands against its region as PLAN_DECIDED.md's "
                            "Stage A says, and arms d and v at the crossing tickets and "
                            "against the rule are its Stage C's",
         "passes": facts["answers"]},
        {"gate": 3, "what": "the notice where the records say, arm d the notice filled with "
                            "its frozen error, v's bytes one under every builder, and the "
                            "asks' digests their builders'",
         "passes": (facts["notices"] and facts["decided_d"] and facts["v_bytes"]
                    and facts["ask_digests"])},
        {"gate": 4, "what": "PLAN_REPORTED.md's request, no other provider, every first call "
                            "round 0 and asked once",
         "passes": facts["request"] and facts["served"] and facts["once"]},
        {"gate": 5, "what": "the parts partition the space, every ticket read lies in its "
                            "part, every rule that decided meets it, and no whole draft lies "
                            "inside a rule that cuts it",
         "passes": facts["parts"]},
    ]


# ---------------------------------------------------------------------------
# The reading
# ---------------------------------------------------------------------------

def read_everything(loop: dict[str, list[dict]], asks: list[dict],
                    pools: dict[str, list[dict]]) -> dict[str, Any]:
    pop = populations(loop, asks)
    tallies = {arm: tally(pop[arm]) for arm in POPULATIONS}
    by_run = {t: tally(crossing(rows)) for t, rows in loop.items()}
    at_pools = {arm: at_the_pools(pop[arm], pools) for arm in POPULATIONS}
    std = {f"{a}_weighed_as_{b}": standardised(tallies[a], tallies[b])
           for a in POPULATIONS for b in POPULATIONS if a != b}
    return {
        "populations": pop, "tallies": tallies, "by_run": by_run, "at_pools": at_pools,
        "standardised": std,
        "by_queue": {arm: grouped(pop[arm], lambda r: r["queue"]) for arm in POPULATIONS},
        "by_held": {arm: grouped(pop[arm], lambda r: "held" if r["held"] else "none")
                    for arm in POPULATIONS},
        "by_rule_queue": {arm: grouped(pop[arm], lambda r: r["rule_queue"])
                          for arm in POPULATIONS},
        "shared_tickets": shared_tickets(pop),
        "same_bytes": same_bytes(pop, asks),
    }


# ---------------------------------------------------------------------------
# ADDED AFTER THE FIRST RUN: the same prompts, the notice at the ticket, the cover
# ---------------------------------------------------------------------------

BANDS = (("below 1/4", F(0), F(1, 4)), ("1/4 to 1/2", F(1, 4), F(1, 2)),
         ("1/2 to 3/4", F(1, 2), F(3, 4)), ("3/4 or more", F(3, 4), F(1)))
ADDED = (
    "Added after the first run, after its five clauses were read: the same prompts' other "
    "draws, the notice's other draws at each ticket, and how much of the part each rule "
    "covers. No expectation; no clause moves.")


def rules_of(runs: dict[str, dict[str, Any]]) -> dict[str, dict[str, int]]:
    """Each run's rules, by identifier, as extensions."""
    return {t: {r["rule_id"]: R.extension(r["conditions"]) for r in rec["rules"]}
            for t, rec in runs.items()}


def rule_ext_of(row: dict[str, Any], rules: dict[str, dict[str, int]]) -> int:
    """The extension of the rule a row's notice named: the run's, or the frozen
    error's."""
    if row["arm"] in LOOP_ARMS:
        return rules[plan.tag(row["arm"], row["rep"])][row["rule"]]
    return d_sample.extension(d_errors.ERRORS[row["ticket"]][4], MI.space())


def own_draw(row: dict[str, Any]) -> tuple[str, int]:
    """The record and ticket under which a loop's first call is pooled."""
    return f"reported/{plan.tag(row['arm'], row['rep'])}", row["ticket"]


def others_than(pool: list[dict], row: dict[str, Any]) -> list[dict]:
    me = own_draw(row)
    return [x for x in pool if (x["record"], x["ticket"]) != me]


def same_prompts(pop: dict[str, list[dict]], pools: dict[str, list[dict]],
                 rules: dict[str, dict[str, int]]) -> dict[str, Any]:
    """Every v1r crossing first call whose bytes another draw in the records also
    sent, with those other draws: how many, of the right queue, whole, and
    nesting in the rule the prompt names."""
    rows = []
    for r in pop[V1R]:
        pool = others_than(pools.get(r["digest"], []), r)
        if not pool:
            continue
        ext = rule_ext_of(r, rules)
        shapes = [G.shape(x) for x in pool]
        right = [s for s in shapes if s["kind"] is not None]
        rows.append({
            "ticket": r["ticket"], "run": plan.tag(r["arm"], r["rep"]), "rule": r["rule"],
            "governing": r["governing"], "class": r["class"],
            "nests": r["draft_vs_rule"] == INSIDE,
            "others": len(pool), "others_right_queue": len(right),
            "others_whole": sum(1 for s in right if s["kind"] == WHOLE),
            "others_nest": sum(1 for s in right
                               if s["ext"] is not None and R.relation(s["ext"], ext) == INSIDE),
            "by_record": dict(sorted(Counter(x["record"] for x in pool).items()))})
    n = len(rows)
    return {"first_calls": n,
            "whole": sum(1 for x in rows if x["class"] == WHOLE),
            "nests": sum(1 for x in rows if x["nests"]),
            "others": sum(x["others"] for x in rows),
            "others_right_queue": sum(x["others_right_queue"] for x in rows),
            "others_whole": sum(x["others_whole"] for x in rows),
            "others_nest": sum(x["others_nest"] for x in rows),
            "rows": rows}


def notice_at_the_ticket(pop: dict[str, list[dict]], draws: list[dict]) -> dict[str, Any]:
    """For every v1r crossing first call, every other draw of the notice at its
    ticket, whatever decision it named: its share whole, and the first calls'
    own share beside their mean, as N4 reads v2b's paragraph's pools."""
    at = G.notice_at_ticket(draws)
    rows = []
    for r in pop[V1R]:
        s = G.whole_share(others_than(at.get(r["ticket"], []), r))
        rows.append({"ticket": r["ticket"], "run": plan.tag(r["arm"], r["rep"]),
                     "class": r["class"], **s})
    kept = [x for x in rows if x["share"] is not None]
    own = ratio(sum(1 for x in kept if x["class"] == WHOLE), len(kept))
    mean = sum((x["share"] for x in kept), F(0)) / len(kept) if kept else None
    return {"first_calls": len(rows), "with_other_draws": len(kept),
            "own_share_whole": own, "mean_share": mean, "own_less_mean": less(own, mean),
            "rows": rows}


def cover_of(row: dict[str, Any], rules: dict[str, dict[str, int]]) -> Fraction:
    """The share of the governing rule's part the named rule covers."""
    part = parts()[row["governing"]]
    return F((rule_ext_of(row, rules) & part).bit_count(), part.bit_count())


def band_of(c: Fraction) -> str:
    for name, lo, hi in BANDS:
        if lo <= c < hi:
            return name
    return BANDS[-1][0]


def covers(pop: dict[str, list[dict]], rules: dict[str, dict[str, int]]) -> dict[str, Any]:
    """Each population's crossing rows by how much of the part the rule covers."""
    out = {}
    for arm in POPULATIONS:
        cs = [(r, cover_of(r, rules)) for r in pop[arm]]
        nests = [c for r, c in cs if r["draft_vs_rule"] == INSIDE]
        rest = [c for r, c in cs if r["draft_vs_rule"] != INSIDE]
        out[arm] = {
            "mean_cover": sum((c for _, c in cs), F(0)) / len(cs) if cs else None,
            "mean_cover_where_it_nests": sum(nests, F(0)) / len(nests) if nests else None,
            "mean_cover_where_it_does_not": sum(rest, F(0)) / len(rest) if rest else None,
            "by_band": {name: tally([r for r, c in cs if band_of(c) == name])
                        for name, _, _ in BANDS}}
    return out


def added(pop: dict[str, list[dict]], pools: dict[str, list[dict]], draws: list[dict],
          runs: dict[str, dict[str, Any]]) -> dict[str, Any]:
    rules = rules_of(runs)
    return {"note": ADDED,
            "same_prompts": same_prompts(pop, pools, rules),
            "notice_at_the_ticket": notice_at_the_ticket(pop, draws),
            "covers": covers(pop, rules)}


def row_out(r: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in r.items() if not k.startswith("_")}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Why the loop's first call nests in a crossing "
                                             "rule (POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 5, print pass or fail alone, and write nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"reported/nest.py writes {record_path()}")
    stage_c = load(plan.score_path())["RP-g"]["runs"]
    runs = loop_runs()
    loop = every_loop_row(runs)
    sample = load(decided_plan.sample_path())
    decided_c = load(decided_plan.score_path())
    asks = ask_rows(decided_records(), sample)
    loops, ask_recs, bridge = G.loop_records(), G.ask_records(), ID.bridge_record()
    draws, dropped = G.every_draw(loops, ask_recs, bridge)
    pools = G.by_digest(draws)
    got = read_everything(loop, asks, pools)
    checked = gates(facts_of(runs, loop, asks, sample, decided_c, stage_c, loops, ask_recs,
                             bridge, draws))
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    clauses = expectation(got["tallies"], got["at_pools"])
    record_path().write_text(json.dumps(st._rounded({"_env": environment(), **jsonable({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {"runs": {plan.tag(arm, rep): str(plan.run_path(arm, rep))
                            for arm, rep in plan.schedule()},
                   "stage_c": str(plan.score_path()),
                   "decided": {"sample": str(decided_plan.sample_path()),
                               "score": str(decided_plan.score_path()),
                               "sessions": {s: str(decided_plan.ask_path(s))
                                            for s in decided_plan.PASSES}},
                   "draws": {"loops": {n: k for n, (k, _) in loops.items()},
                             "asks": {n: k for n, (k, _) in ask_recs.items()}}},
        "surface": "the corpus's tickets for the first calls and the answers; the exhaustive "
                   "space of 134,400 points for the regions, the parts and the rules",
        "constants": {"TENTH": str(TENTH)},
        "gates": checked,
        "left_out_of_the_pools": dropped,
        "expectation": clauses,
        "tallies": got["tallies"],
        "by_run": got["by_run"],
        "at_the_pools": got["at_pools"],
        "standardised": got["standardised"],
        "by_queue": got["by_queue"],
        "by_held": got["by_held"],
        "by_rule_queue": got["by_rule_queue"],
        "shared_tickets": got["shared_tickets"],
        "same_bytes": got["same_bytes"],
        "rows": {arm: [row_out(r) for r in got["populations"][arm]] for arm in POPULATIONS},
        "added_after_the_first_run": added(got["populations"], pools, draws, runs),
    })}), indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
