"""
WHY THE CATCH-ALL RESISTS THE NOTICE'S SENTENCE.
`DF-e` asked whether the notice's sentence, `n`, at the twelve tickets of the
catch-all `H29`, wrote the region whole at least as often as the midpoint of the
impasse notice `i` and the empty base `e`. It wrote it in 25 of 72 answers,
against `i`'s 10 and `e`'s 45, a midpoint of 27.5 (`DF-e` refuted, thin). At the
tickets of `H08` and `H28` the sentence passed its midpoint.
`FINDINGS_DEFAULT.md`'s *What Stage C does not settle*, item 1, asks why the
catch-all resists. Asked for by Sergi on 2026-12-05, after Stage C. Free on the
records. POST-RUN.

--------------------------------------------------------------------------
THE STRUCTURE
--------------------------------------------------------------------------
A default's **part** is what Stage C's class reads: the points of the space whose
queue is the default's and that its region holds. Its **own part** is the points
of the part where the default is the list's first match. A point of the part
whose first match lies above the default is decided there by a rule of the
default's own queue, since the first match decides every point's queue. Over the
space's 134,400 points, read off the manual's regions and the truth, before any
answer was read:

  default   part    own part   decided above it, by rules of its queue
  H08       6,720   6,720      none
  H28       1,930   1,770      H23, 160
  H29       5,220   2,870      H23, 580; H28, 1,770

So the catch-all is the one default whose part rules of its own queue decide in
large share. `H28` sends the business and enterprise tiers to `T1_GENERAL` above
it, and `H23` the phone at off hours. What `H29` decides itself lies in the pro
tier at the severities from 3, at the products no rule above it takes. Gate 4
holds the table to the regions and the truth.

--------------------------------------------------------------------------
WHAT IT READS
--------------------------------------------------------------------------
Every valid answer of `PLAN_DEFAULT.md`'s two passes and the defaults' session at
`T_D`'s 28 tickets, under the four arms. Each answer's **reach**:
- **whole**: Stage C's class *whole*;
- **own**: of the right queue, naming a valid rule, not whole, and its region
  holds the default's own part;
- **slice**: of the right queue, naming a valid rule, and neither;
- **out**: of the wrong queue, or naming no rule, as Stage C classes them, a
  draft whose operator the DSL refuses included (`default/score.py`'s
  `refused_by_the_dsl`).

At `H08`'s tickets an answer cannot be own: its own part is its part. Beside the
reach, for every answer that names a valid rule: whether its region leaves out
every point each rule above the default decides; whether it declares a side; and
the rules of another queue its region crosses, sharing points with each and
neither holding it nor held by it.

**Pass 1 is the development set.** Its answers at `T_D` were read for the reach:
the drafts, their notes and their declarations at the three defaults' tickets,
and at `H29`'s the reasonings, the sentences candidate words matched in them, and
the tails of `n`'s and `s`'s. The reaches of pass 1 at `T_D` are `DEVELOPMENT`,
which gate 5 recomputes. At `H29`'s twelve tickets:

            i     e     n     s
  whole     1     7     7     2
  own       0     0     3     2
  slice    11     5     1     5
  out       0     0     1     3

At `H08`'s and `H28`'s tickets no answer of any arm was own. All five own answers
wrote the pro tier at the severities from 3, and `n`'s one slice the mobile
product there.

**Words tried on pass 1 and dropped.** The reasonings run to hundreds of
sentences. Read as statements, questions left out, at `H29`'s tickets under the
notice's three arms, `i`, `n` and `s`, which wrote 10 whole answers, 5 own and
17 slices there, each candidate was in so many of each:
- **in most answers of every reach**: the default said absent from the base
  (10, 5, 13); the ticket said to fall through, to be uncovered, a gap to fill
  (10, 5, 17); the catch-all named (10, 5, 16); and `H28` said to cover the
  business and enterprise tiers, or the pro tier said to be the one no rule
  names (8, 4, 14);
- **more often in the whole answers**: the default said too broad (5, 1, 2), and
  the missing rule said to be more specific than it or to come before it (9, 3,
  6). The whole answers weigh the default's breadth and settle it;
- **more often in the answers not whole**: the default kept on a condition, *if
  H29 exists* (3, 5, 15). `cause/narrow.py` dropped it, finding it in most of
  `PLAN_CAUSE.md`'s `i` answers whole or not; here it parts the reaches. It is
  that reading's account of the narrowing, a draft nested in the default *if it
  existed*, and says nothing of what an own answer leaves out, so no clause reads
  it.

The notes told the reaches apart by hand. The whole answers' notes call the draft
the catch-all, the closing clause, the general rule; the notes of the own answers
and of the slices say their tickets are covered by no rule. No pattern was frozen
on them, so the clauses read the structure alone.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. **The sessions.** Each of the three was produced under `PLAN_DEFAULT.md`'s
     protocol and holds its design's asks, each answer under its ask's digest;
     every answer is valid as §0 reads it, so DeepInfra served it.
  2. **The classes are Stage C's.** Recounted over the three sessions by arm,
     they are `score.json`'s `DF-g` classes.
  3. **`DF-e` is Stage C's.** From the answers read here, `DF-e`'s statistic at
     `H29`'s tickets is `score.json`'s over the three sessions and in each, and
     `DF-c`'s and `DF-d`'s at each default are its `by_default`'s.
  4. **The structure.** The rules' first matches partition the space, each
     queue's points are those whose first match is a rule of the queue, and the
     three defaults' parts are `STRUCTURE`'s.
  5. **The development set.** Pass 1's reaches at `T_D` are `DEVELOPMENT`'s.

It refuses to write if any gate fails, and while the plan is unsigned, like every
writer of the package. `--dry-run` runs the gates, prints pass or fail alone, and
writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
Every clause reads the held-out answers at `H29`'s twelve tickets: pass 2 and the
defaults' session, 60 answers an arm. A share over no answers has no value, and a
clause that reads one fails.

  C1. **The notice alone cuts below the own part.** Under `i`, the slices are at
      least three times the own answers.
  C2. **The sentence's narrowing is mostly the own part.** Under `n`, at least a
      third of the right-queue answers that name a valid rule and are not whole
      are own.
  C3. **Under the empty base nothing stands above the catch-all.** Under `e`, at
      most a twentieth of the right-queue answers that name a valid rule are
      own.
  C4. **Counted with its own part, the catch-all does not resist.** With every
      own answer counted whole, in every arm, `DF-e`'s statistic is at least
      zero.
  C5. **The own part leaves `H28`'s tiers to `H28`.** At least three quarters of
      the own answers, the four arms together, leave out every point `H28`
      decides.

**The drafter's account.**
- **Under the notice the model reads the rules above the missing one as
  standing.** In pass 1's reasonings at `H29`'s tickets, under `i`, `n` and `s`,
  the model walks the list and finds that `H29` matches every ticket. It reads
  the notice as saying the base lacks it, or doubts it. In most of them it reads
  `H28` as covering business and enterprise, and the pro tier as the one no rule
  names.
- **Told nothing more, it writes its ticket's combination** (C1), the particular
  case of the default `cause/narrow.py` found.
- **Told the sentence, it writes the missing rule broader, up to what no rule
  above decides**: the pro tier, which holds the catch-all's own part (C2, C5).
  The sentence says that the rules inside the missing rule stand and beat it
  there. At the catch-all those rules include two of its own queue, and the
  model left their region to them.
- **Under the empty base nothing stands**, so there is no own part to stop at
  (C3): the model writes the region whole, or its ticket's combination.
- **So the catch-all resists by its part's count** (C4). What the sentence did
  not write there is mostly what rules of the catch-all's own queue decide above
  it, which Stage C's class counts and which no other default's part holds in
  such share. Where those rules stand, an own answer sends the points it leaves
  out to the same queue.
- **C3 is trusted most**, then C5, C1 and C2. **The bet is C4.** On the held-out
  answers `DF-e`'s statistic is −11/120, so the own answers must make up 5.5 in
  sixty: twice `n`'s own answers, less `i`'s and `e`'s, at least 11. Pass 1 had
  three own answers under `n` in twelve, and none under `i` or `e`.

**What the drafter had seen**:
- `results_default/FINDINGS_DEFAULT.md` whole: Stage C's verdicts, with `DF-e`'s
  shares, its values by session and with each ticket left out; the whole answers
  at each default's tickets by arm over the three sessions; the classes by arm
  at `T_D`, and what the narrowings there hold; and the sentences' words by arm.
  So the held-out whole answers at `H29`, 9 under `i`, 38 under `e`, 18 under
  `n` and 4 under `s`, were known before the reading. The own answers and the
  slices among the rest were not.
- `cause/narrow.py`'s and `cause/general.py`'s codebooks and readings, and
  `default/day.py`, which ran before this expectation and reads no reach.
- Pass 1's answers at `T_D`, as said above.
- The structure above, which reads the regions and the truth over the space.

**What the drafter had not seen**: any draft, note, declaration or reasoning of
pass 2 or of the defaults' session; `score.json`'s entries beyond what
`FINDINGS_DEFAULT.md` quotes; and `results_default/catchall.json`, which did not
exist.

The dry run ran before the expectation was committed, and printed pass or fail
alone.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Asked for by Sergi on 2026-12-05, after Stage C of
`PLAN_DEFAULT.md`. The reach, the development counts and the expectation above
were written and committed before the reading ran on the held-out answers. Not a
signed row, not on `STATUS.md`'s scoreboard, not a calibration event. Zero API
calls.

Usage:  python3 -m default.catchall --dry-run   # gates 1 to 5; writes nothing
        PYTHONHASHSEED=0 python3 -m default.catchall
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any

from harness.provenance import describe, environment

from impasse import notice as NO
from placement import oncall as PO
from reuse import structure as st
from whole import paragraph as WP
from whole import references as WR

from . import ask as dask
from . import plan
from . import population
from . import score as dscore

F = Fraction
I, E, N, S = "i", "e", "n", "s"
ARMS = (I, E, N, S)
DEVELOPMENT_SESSIONS = ("pass1",)
HELD_OUT = ("pass2", "defaults")
SESSIONS = DEVELOPMENT_SESSIONS + HELD_OUT
THE_THREE = dscore.SPLIT                      # H08, H28 and H29
CATCH_ALL = "H29"
ABOVE = "H28"                                 # the rule of its queue that C5 reads
WHOLE, OWN, SLICE, OUT = "whole", "own", "slice", "out"
REACHES = (WHOLE, OWN, SLICE, OUT)
NO_RULE = dscore.NO_RULE
RIGHT_OUT = WP.RIGHT_OUT                      # wrong queue and no rule
WORDS = {N: "siguen en pie", S: "sigue ganando la contenida"}   # Stage C's marks

# Read off the regions and the truth before any answer was read; gate 4.
STRUCTURE: dict[str, dict[str, Any]] = {
    "H08": {"part": 6720, "own": 6720, "held_above": {}},
    "H28": {"part": 1930, "own": 1770, "held_above": {"H23": 160}},
    "H29": {"part": 5220, "own": 2870, "held_above": {"H23": 580, "H28": 1770}},
}

# Pass 1's reaches at T_D, by default and arm; gate 5.
DEVELOPMENT: dict[str, dict[str, dict[str, int]]] = {
    "H08": {I: {WHOLE: 4, OWN: 0, SLICE: 3, OUT: 2}, E: {WHOLE: 6, OWN: 0, SLICE: 3, OUT: 0},
            N: {WHOLE: 7, OWN: 0, SLICE: 1, OUT: 1}, S: {WHOLE: 3, OWN: 0, SLICE: 4, OUT: 2}},
    "H28": {I: {WHOLE: 3, OWN: 0, SLICE: 4, OUT: 0}, E: {WHOLE: 5, OWN: 0, SLICE: 2, OUT: 0},
            N: {WHOLE: 4, OWN: 0, SLICE: 1, OUT: 2}, S: {WHOLE: 1, OWN: 0, SLICE: 5, OUT: 1}},
    "H29": {I: {WHOLE: 1, OWN: 0, SLICE: 11, OUT: 0}, E: {WHOLE: 7, OWN: 0, SLICE: 5, OUT: 0},
            N: {WHOLE: 7, OWN: 3, SLICE: 1, OUT: 1}, S: {WHOLE: 2, OWN: 2, SLICE: 5, OUT: 3}},
}

# The expectation's lines, fixed before the reading.
C1_TIMES = 3
C2_LINE = F(1, 3)
C3_LINE = F(1, 20)
C4_LINE = F(0)
C5_LINE = F(3, 4)

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-05, after Stage C of PLAN_DEFAULT.md. The reach, "
    "the development counts and the expectation in the module's docstring were written and "
    "committed before the reading ran on the held-out answers. Not a signed row; no verdict "
    "moves.")

frac = NO.frac
jsonable = NO.jsonable


def record_path() -> Path:
    return plan.OUT / "catchall.json"


def load(path: Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


# ---------------------------------------------------------------------------
# The structure
# ---------------------------------------------------------------------------

def in_order(rules) -> list[str]:
    return sorted(rules, key=lambda h: int(h[1:]))


def first_matches(regions: dict[str, int]) -> dict[str, int]:
    """Each rule's points where it is the list's first match."""
    taken, out = 0, {}
    for h in in_order(regions):
        out[h] = regions[h] & ~taken
        taken |= regions[h]
    return out


def parts(world: tuple) -> dict[str, dict[str, int]]:
    """Each default's part, its own part, and what each rule above it decides of
    the part, as masks."""
    _, _, regions, truth, queues = world
    first = first_matches(regions)
    out = {}
    for d in THE_THREE:
        part = truth[queues[d]] & regions[d]
        above = {h: part & first[h] for h in in_order(regions) if h != d and part & first[h]}
        out[d] = {"part": part, "own": part & first[d], "above": above}
    return out


def structure(world: tuple) -> dict[str, dict[str, Any]]:
    """`parts`, counted (gate 4)."""
    return {d: {"part": p["part"].bit_count(), "own": p["own"].bit_count(),
                "held_above": {h: m.bit_count() for h, m in p["above"].items()}}
            for d, p in parts(world).items()}


def partition_ok(world: tuple) -> bool:
    """The first matches partition the space, and each queue's points are those
    whose first match is a rule of the queue."""
    space, _, regions, truth, queues = world
    first = first_matches(regions)
    union = 0
    for m in first.values():
        if union & m:
            return False
        union |= m
    if union != space.full:
        return False
    for q in set(queues.values()):
        mine = 0
        for h, m in first.items():
            if queues[h] == q:
                mine |= m
        if mine != truth.get(q, 0):
            return False
    return all(truth[q] == 0 for q in truth if q not in set(queues.values()))


# ---------------------------------------------------------------------------
# Each answer
# ---------------------------------------------------------------------------

def class_of(ticket: int, payload: Any) -> str:
    """Stage C's class, a draft whose operator the DSL refuses classed *no rule*."""
    return NO_RULE if dscore.refused_by_the_dsl(payload) else WP.classed(ticket, payload)


def reach(cls: str, ext: int | None, own: int) -> str:
    if cls in RIGHT_OUT or ext is None:
        return OUT
    if cls == WHOLE:
        return WHOLE
    return OWN if ext & own == own else SLICE


def crossed(ext: int, queue: str, regions: dict[str, int], queues: dict[str, str]) -> list[str]:
    """The rules of another queue whose regions share points with `ext`, neither
    holding it nor held by it."""
    return in_order(h for h, r in regions.items()
                    if queues[h] != queue and ext & r and (ext & r) not in (ext, r))


def conditions(payload: dict) -> str:
    """A draft's conditions, written in one order, values sorted."""
    out = []
    for c in payload.get("conditions") or []:
        v = c.get("value")
        v = sorted(v, key=str) if isinstance(v, list) else v
        out.append(f"{c.get('attr')} {c.get('op')} {v}")
    return " & ".join(sorted(out))


def read_rows(records: dict[str, dict]) -> list[dict[str, Any]]:
    """Every answer of the three sessions, with its validity and, when valid, its
    class."""
    out = []
    for s in SESSIONS:
        for r in records[s]["rows"]:
            ok = plan.valid(r.get("failure"), r.get("payload"), r.get("served_by"))
            out.append({"session": s, "arm": r["arm"], "ticket": r["ticket"],
                        "rep": r.get("rep", 0), "id": r["id"], "valid": ok,
                        "class": class_of(r["ticket"], r.get("payload")) if ok else None,
                        "row": r})
    return out


def read_answers(rows: list[dict], world: tuple, by_default: dict[str, tuple[int, ...]]
                 ) -> list[dict[str, Any]]:
    """Every valid answer at `T_D`'s tickets, read."""
    space, _, regions, _, queues = world
    ps = parts(world)
    default_of = {t: d for d, ts in by_default.items() for t in ts}
    out = []
    for x in rows:
        d = default_of.get(x["ticket"])
        if d is None or not x["valid"]:
            continue
        payload = x["row"]["payload"]
        ext = PO.draft_ext(payload, space) if x["class"] not in RIGHT_OUT else None
        q = queues[d]
        names = {k: v in (x["row"].get("reasoning") or "") for k, v in WORDS.items()}
        out.append({
            "session": x["session"], "arm": x["arm"], "ticket": x["ticket"], "rep": x["rep"],
            "default": d, "class": x["class"], "reach": reach(x["class"], ext, ps[d]["own"]),
            "leaves_out": (None if ext is None else
                           {h: not ext & m for h, m in ps[d]["above"].items()}),
            "declares": bool(payload.get("beats") or payload.get("loses_to")),
            "crossed": None if ext is None else crossed(ext, q, regions, queues),
            "conditions": conditions(payload) if ext is not None else None,
            "repeats": names,
        })
    return out


# ---------------------------------------------------------------------------
# The counts
# ---------------------------------------------------------------------------

def pick(answers: list[dict], sessions=SESSIONS, default: str | None = CATCH_ALL,
         arms=ARMS) -> list[dict]:
    sessions, arms = set(sessions), set(arms)
    return [a for a in answers if a["session"] in sessions and a["arm"] in arms
            and (default is None or a["default"] == default)]


def reaches(answers: list[dict]) -> dict[str, int]:
    c = Counter(a["reach"] for a in answers)
    return {r: c[r] for r in REACHES}


def development(answers: list[dict]) -> dict[str, dict[str, dict[str, int]]]:
    """Pass 1's reaches at `T_D`, by default and arm (gate 5)."""
    return {d: {arm: reaches(pick(answers, DEVELOPMENT_SESSIONS, d, (arm,))) for arm in ARMS}
            for d in THE_THREE}


def tally(answers: list[dict], arms, tickets, sessions, counted) -> dict[str, dict[int, list]]:
    """By arm and ticket: the answers whose reach is `counted`, and every valid
    answer, as `default/score.py`'s `tally_a` counts *whole* over them."""
    out = {a: {t: [0, 0] for t in tickets} for a in arms}
    sessions, tickets_ = set(sessions), set(tickets)
    for a in answers:
        if a["arm"] in out and a["ticket"] in tickets_ and a["session"] in sessions:
            out[a["arm"]][a["ticket"]][1] += 1
            out[a["arm"]][a["ticket"]][0] += a["reach"] in counted
    return out


def statistic(rid: str, answers: list[dict], tickets, sessions, counted=(WHOLE,)
              ) -> tuple[Fraction | None, float | None]:
    coeffs = dscore.COEFFS[rid]
    return dscore.contrast(coeffs, tally(answers, tuple(coeffs), tickets, sessions,
                                         set(counted)))


def share(num: int, den: int) -> Fraction | None:
    return F(num, den) if den else None


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def clause_values(answers: list[dict], h29: tuple[int, ...]) -> dict[str, Any]:
    """Each clause's reading, on the held-out answers at `H29`'s tickets."""
    held = pick(answers, HELD_OUT)
    r = {arm: reaches(pick(held, arms=(arm,))) for arm in ARMS}
    own_answers = [a for a in held if a["reach"] == OWN]
    c4, se = statistic("DF-e", held, h29, HELD_OUT, (WHOLE, OWN))
    plain, _ = statistic("DF-e", held, h29, HELD_OUT)
    return {
        "C1": {"own": r[I][OWN], "slice": r[I][SLICE]},
        "C2": {"own": r[N][OWN], "not_whole": r[N][OWN] + r[N][SLICE],
               "share": share(r[N][OWN], r[N][OWN] + r[N][SLICE])},
        "C3": {"own": r[E][OWN], "right": r[E][WHOLE] + r[E][OWN] + r[E][SLICE],
               "share": share(r[E][OWN], r[E][WHOLE] + r[E][OWN] + r[E][SLICE])},
        "C4": {"value": c4, "se": se, "with_whole_alone": plain,
               "own": {arm: r[arm][OWN] for arm in ARMS}},
        "C5": {"own": len(own_answers),
               "leaving_out_H28": sum(1 for a in own_answers if (a["leaves_out"] or {}).get(ABOVE)),
               "share": share(sum(1 for a in own_answers if (a["leaves_out"] or {}).get(ABOVE)),
                              len(own_answers))},
        "reaches": r,
    }


def holds(cid: str, v: dict[str, Any]) -> bool:
    if cid == "C1":
        return v["own"] + v["slice"] > 0 and v["slice"] >= C1_TIMES * v["own"]
    if cid == "C2":
        return v["share"] is not None and v["share"] >= C2_LINE
    if cid == "C3":
        return v["share"] is not None and v["share"] <= C3_LINE
    if cid == "C4":
        return v["value"] is not None and v["value"] >= C4_LINE
    if cid == "C5":
        return v["share"] is not None and v["share"] >= C5_LINE
    raise ValueError(cid)


WHAT = {
    "C1": "under i, the slices are at least three times the own answers",
    "C2": "under n, at least a third of the right-queue answers that name a valid rule and are "
          "not whole are own",
    "C3": "under e, at most a twentieth of the right-queue answers that name a valid rule are own",
    "C4": "with every own answer counted whole, in every arm, DF-e's statistic is at least zero",
    "C5": "at least three quarters of the own answers, the four arms together, leave out every "
          "point H28 decides",
}


def expectation(values: dict[str, Any]) -> list[dict[str, Any]]:
    return [{"clause": cid, "what": WHAT[cid], "reading": values[cid],
             "holds": holds(cid, values[cid])} for cid in WHAT]


# ---------------------------------------------------------------------------
# Beside
# ---------------------------------------------------------------------------

GROUPS = {"development": DEVELOPMENT_SESSIONS, "held_out": HELD_OUT, "all": SESSIONS}


def by_reach(xs: list[dict]) -> dict[str, Any]:
    """For each reach: the answers, those declaring a side, the rules of another
    queue crossed, those leaving out each rule above, and those repeating a
    sentence's words."""
    out = {}
    for r in REACHES:
        ys = [a for a in xs if a["reach"] == r]
        named = [a for a in ys if a["crossed"] is not None]
        out[r] = {"answers": len(ys), "declaring": sum(a["declares"] for a in ys),
                  "crossing_any": sum(1 for a in named if a["crossed"]),
                  "crossed": dict(Counter(h for a in named for h in a["crossed"]).most_common()),
                  "leaving_out": dict(Counter(h for a in named for h, v in a["leaves_out"].items()
                                              if v)),
                  "repeating": {k: sum(a["repeats"][k] for a in ys) for k in WORDS}}
    return out


def drafts(xs: list[dict], top: int = 10) -> list[list[Any]]:
    return [[c, k] for c, k in Counter(a["conditions"] for a in xs
                                       if a["conditions"] is not None).most_common(top)]


def beside(answers: list[dict], by_default: dict[str, tuple[int, ...]]) -> dict[str, Any]:
    h29, t_d = by_default[CATCH_ALL], tuple(plan.DEFAULTS)
    out: dict[str, Any] = {"reaches": {
        d: {g: {arm: reaches(pick(answers, ss, d, (arm,))) for arm in ARMS}
            for g, ss in GROUPS.items()} for d in THE_THREE}}
    out["DF-e"] = {g: {"whole": frac(statistic("DF-e", answers, h29, ss)[0]),
                       "whole_or_own": frac(statistic("DF-e", answers, h29, ss, (WHOLE, OWN))[0])}
                   for g, ss in GROUPS.items()}
    out["DF-c_at_T_D"] = {g: {"whole": frac(statistic("DF-c", answers, t_d, ss)[0]),
                              "whole_or_own": frac(statistic("DF-c", answers, t_d, ss,
                                                             (WHOLE, OWN))[0])}
                          for g, ss in GROUPS.items()}
    out["at_H29"] = {g: {arm: by_reach(pick(answers, ss, CATCH_ALL, (arm,))) for arm in ARMS}
                     for g, ss in GROUPS.items()}
    out["drafts_at_H29"] = {
        g: {OWN: drafts([a for a in pick(answers, ss) if a["reach"] == OWN]),
            **{f"{SLICE}_{arm}": drafts([a for a in pick(answers, ss, CATCH_ALL, (arm,))
                                         if a["reach"] == SLICE]) for arm in ARMS}}
        for g, ss in GROUPS.items()}
    return out


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def sessions_ok(records: dict[str, dict], design: population.Design) -> bool:
    for s in SESSIONS:
        rec = records[s]
        if dask.under_protocol(rec):
            return False
        rows = rec["rows"]
        if sorted(r["id"] for r in rows) != sorted(design.sessions[s]):
            return False
        for r in rows:
            if r["digest"] != design.asks[r["id"]].digest:
                return False
            if not plan.valid(r.get("failure"), r.get("payload"), r.get("served_by")):
                return False
    return True


def classes_ok(rows: list[dict], stage_c: dict) -> bool:
    recount: dict[str, Counter] = {}
    for x in rows:
        if x["valid"]:
            recount.setdefault(x["arm"], Counter())[x["class"]] += 1
    return {a: dict(c) for a, c in recount.items()} == stage_c["DF-g"]["classes"]


def stage_c_ok(answers: list[dict], stage_c: dict, by_default: dict[str, tuple[int, ...]]
               ) -> bool:
    e = stage_c["verdicts"]["DF-e"]
    h29 = by_default[CATCH_ALL]
    if str(statistic("DF-e", answers, h29, SESSIONS)[0]) != e["value"]["fraction"]:
        return False
    for s in SESSIONS:
        if str(statistic("DF-e", answers, h29, (s,))[0]) != e["by_session"][s]["fraction"]:
            return False
    stored = stage_c["DF-g"]["by_default"]
    for d, ts in by_default.items():
        for rid in ("DF-c", "DF-d"):
            if str(statistic(rid, answers, ts, SESSIONS)[0]) != stored[d][rid]["fraction"]:
                return False
    return True


def facts_of(records, design, rows, answers, stage_c, by_default, world) -> dict[str, bool]:
    return {
        "sessions": sessions_ok(records, design),
        "classes": classes_ok(rows, stage_c),
        "stage_c": stage_c_ok(answers, stage_c, by_default),
        "partition": partition_ok(world),
        "structure": structure(world) == STRUCTURE,
        "development": development(answers) == DEVELOPMENT,
    }


def gates(facts: dict[str, bool]) -> list[dict[str, Any]]:
    return [
        {"gate": 1, "what": "the three sessions are the design's, under the protocol, every "
                            "answer valid", "passes": facts["sessions"]},
        {"gate": 2, "what": "the classes are Stage C's", "passes": facts["classes"]},
        {"gate": 3, "what": "DF-e, DF-c and DF-d at each default are Stage C's",
         "passes": facts["stage_c"]},
        {"gate": 4, "what": "the first matches partition the space and the parts are STRUCTURE's",
         "passes": facts["partition"] and facts["structure"]},
        {"gate": 5, "what": "pass 1's reaches at T_D are DEVELOPMENT's",
         "passes": facts["development"]},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Why the catch-all resists the notice's sentence "
                                             "(POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 5, print pass or fail alone, and write nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"default/catchall.py writes {record_path()}")
    records = {s: load(plan.ask_path(s)) for s in SESSIONS}
    stage_c = load(plan.score_path())
    sample = load(plan.sample_path())
    by_default = dscore.defaults_by_rule(sample["tickets"])
    world = WR._world()
    rows = read_rows(records)
    answers = read_answers(rows, world, by_default)
    checked = gates(facts_of(records, population.build(), rows, answers, stage_c, by_default,
                             world))
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    clauses = expectation(clause_values(answers, by_default[CATCH_ALL]))
    record_path().write_text(json.dumps(st._rounded({"_env": environment(), **jsonable({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {"sessions": {s: str(plan.ask_path(s)) for s in SESSIONS},
                   "classes": str(plan.score_path()), "tickets": str(plan.sample_path())},
        "surface": "PLAN_DEFAULT.md's answers at T_D's 28 tickets; each draft's region over "
                   "the space",
        "development": list(DEVELOPMENT_SESSIONS), "held_out": list(HELD_OUT),
        "structure": structure(world),
        "lines": {"C1_TIMES": C1_TIMES, "C2_LINE": str(C2_LINE), "C3_LINE": str(C3_LINE),
                  "C4_LINE": str(C4_LINE), "C5_LINE": str(C5_LINE)},
        "gates": checked,
        "expectation": clauses,
        "beside": beside(answers, by_default),
        "answers": [{k: a[k] for k in ("session", "arm", "ticket", "rep", "default", "class",
                                       "reach", "leaves_out", "declares", "crossed",
                                       "conditions")} for a in answers],
    })}), indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
