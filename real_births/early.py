"""
WHETHER THE LISTS WITH ROOM CAN BE TOLD EARLY, WHEN EVERYTHING STARTS FROM NOTHING.
`FINDINGS_REAL_BIRTHS.md` (*What this does not settle*, item 2) and `IDEAS.md` (*What
`PLAN_REAL_BIRTHS.md` opens*) put this before any plan that pays a model on young lists.
On 70 of the 164 a proposer that never errs is five points or more above every free
program, and which 70 is read on the whole year. `real_drift/early.py` told about half of
such lists from their first quarter, where a list was already there. Here everything starts
from nothing, and at first a program is wrong everywhere because it is still learning. So:
do the first notices say which lists will have room in the rest? Opened at Sergi's word on
2027-01-01. Free on the records. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**The lists** are the 164 the rows read. They have four owners or more among their
arrivals, which is known at the end of the year: a deployment would not know it. One
table lets the twelve smaller ones in.

**The room** of a list is `BI-h`'s, over the arrivals after a moment: what `reference`
decides right less what each of the seven free programs does, the least of the seven. A
list **has room** where that is five points or more, the bar a paid plan would set.

**What is heard** is counted on `line`'s own run, the program a deployment would have in
place, and reads no truth but the notices. A **repeat** is a notice whose right owner an
earlier notice of that run had already named, nobody being an owner like another. It is
counted as a share of the arrivals so far, doubled, since the channel speaks for half of
the wrong ones, and the median over the draws is taken.

**The flag.** A list is flagged where its repeats put what `line` gets wrong at 1/10 or
more, by the end of the first quarter.
  - The line was looked for, on the development third, among 1/20, 1/10, 3/20 and 1/5.
  - It is about what the year says too: of what `line` gets wrong, `reference` saves a
    little over half, so five points of room ask for nearly nine of errors.
  - The closed reading's flag, every notice and 1/20, is read beside it.

**The order** a signal gives is read without any line: of the pairs of a list with room
and one without, the share where the one with room has the higher signal, a tie counted
for half. One half is chance.

**The moments** are an eighth, a quarter and a half of a list's arrivals. A reading takes
100, 200 and 400 arrivals instead, where a list has twice as many.

--------------------------------------------------------------------------
WHERE THE CLAUSES WERE WRITTEN
--------------------------------------------------------------------------
**On a third of the 164, drawn by name**: 54 lists, by `SEED`. They read the other 110.
The plan's own rehearsal missed seven of the eight rows by its narrowest range and had
less room than the lists, and `PLAN_REAL_LISTS.md` had left the lesson: draw the
development set as the held-out one is drawn. The 29 rehearsed births are a second look,
and no clause was written on them.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. every history is the one `population.json` fixes, and gives back the counts of
     `runs.json.gz`: the owners read here are those of the arrivals the runs decided;
  2. the channel and the runs' decisions give back every run's notices, over the whole
     year, for the seven free programs and the reference;
  3. over the whole year the room is `BI-h`'s value in `score.json`, list by list, and
     over `line` alone `BI-g`'s;
  4. the draw gives the same 54 names.
It refuses to write if any gate fails, and while `PLAN_REAL_BIRTHS.md` is unsigned.
`--dry-run` runs them, prints only whether each passed, and writes nothing. **It needs
the histories**, for the owners; the record keeps counts, and the clauses come back from
it alone.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
A share over nothing fails the clause that reads it. All are at the quarter but for
`Q6` and `Q7`.

  Q1. **What is heard twice orders the lists.** The repeats put the list with room above
      the one without in at least 2/3 of the pairs.
  Q2. **The closed flag says nothing here.** It takes at least 3/4 of the lists: at first
      almost every one looks as if it had room.
  Q3. **What the flag leaves can be left.** Of the lists not flagged, at most 1/5 have
      room.
  Q4. **It finds most of them.** At least 3/4 of the lists with room are flagged.
  Q5. **The lists it takes are worth taking** (the bet). At least 1/2 of them have room.
      It is the same as asking that the median one leave five points over every free
      program.
  Q6. **Waiting does not pay.** At half the year the repeats order the lists by their
      room in the other half at most 1/20 better than at the quarter.
  Q7. **An eighth is enough to leave a list.** Of those the flag leaves by then, at most
      1/5 have room.
  Q8. **It is not the channel that hides the rest.** The room of the first quarter
      itself, which takes the truth to know, orders the lists at most 1/10 better.
  Q9. **What people wrote the first day says nothing.** How many rules it had puts the
      list with room above in between 1/3 and 2/3 of the pairs.
  Q10. **It tells where `line` leaves room better than where all seven do.** The repeats
      order the lists by the room over `line` alone better than by the room over each.

**Where they were written, and on the second look**:

| | the 54 | the 29 births |
|---|---|---|
| Q1 | 0.739 | 0.703 |
| Q2 | 46 of 54 | 24 of 29 |
| Q3 | 2 of 23 | 1 of 14 |
| Q4 | 14 of 16 | 5 of 6 |
| Q5 | 14 of 31, fails | 5 of 15, fails |
| Q6 | 0.004 less | 0.108 less |
| Q7 | 1 of 22 | 4 of 14, fails |
| Q8 | 0.065 more | 0.014 less |
| Q9 | 0.487 | 0.453 |
| Q10 | 0.801 for 0.739 | 0.784 for 0.703 |

**The bet fails on both, and the drafter expects it to hold.** The record publishes that
70 of the 164 have room over the year, and 18 of the 54 do. So 52 of the 110 do, by
subtraction: 0.47, for 0.33. A flag that finds as many and takes as many of the others
by mistake is then right more often. The 83 spent lists, and the 54 alone, were drawn
again twice over, 110 at a time, 2,000 times, by a script that is not committed:
  - with no heed to that count, `Q5` holds in 0.18 of the times from the 83, and in 0.35
    from the 54;
  - with 52 of the 110 having room over the year, in 0.71 and in 0.78;
  - and then, in the same order, `Q7` holds in 0.38 and in 0.92, `Q1` in 0.75 and 0.77,
    `Q8` in 0.85 and 0.75, `Q3` in 0.83 and 0.82, and the other five in 0.85 or more.

**The drafter's account.** At first `line` is wrong everywhere, so how much it errs says
little by itself (Q2). What tells is being told the same thing twice: an owner already
named comes up again where the rule that named it did not reach. Where the repeats are
few, a rule reaches as far as its owner does, and there is nothing to add (Q3). Where
there are many, either the owners hold regions that no folder says, and a proposer that
read them would save those notices (Q4), or some other free program has them already
(Q10), or the repeats were the learning itself and stop (Q5). A young list is set by what
its first owners hold, so the first weeks say it, and half a year adds little (Q6, Q7).
  - **Trusted most**: Q2, Q4, Q10.
  - **Trusted least**: Q7, where the two sets disagree, then Q5 and Q1.

**What the drafter had seen.** `FINDINGS_REAL_BIRTHS.md` whole, which the drafter wrote,
and the values of `score.json` list by list, over the whole year. Of what bears on this:
  - the 70 lists have 15.7 points of room over `line` in the first quarter on the median,
    and the other 94 have 3.5. That leans toward `Q8`, and toward an order;
  - the room over the year is greater where somebody owns most of the files, where the
    list changes often and where there are many owners;
  - the values of five lists where `line` does harm.
All of those pool the 54 with the 110. Of no held-out list had the drafter seen what was
heard by any moment, or the room after one.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN**: written after the eight verdicts, by someone who knew them. No signed row
moves, and nothing here is a calibration event.

Usage:  python3 -m real_births.early --dry-run           # the gates; writes nothing
        python3 -m real_births.early --development       # the clauses where they were written
        PYTHONHASHSEED=0 python3 -m real_births.early    # seconds
"""

from __future__ import annotations

import argparse
import json
import multiprocessing
import random
import sys
from fractions import Fraction as F
from pathlib import Path
from statistics import median
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift.early import ge, le, plain, repeated, share
from real_drift.material import heard as speaking
from real_drift.rows import said

from . import gates, material, plan, rows, score
from .plan import FOLDER, FREE, LINE, REFERENCE, SHORTEST
from .rows import Read

RECORD = plan.OUT / "early.json"
SEED = "real_births/early/development"  # which third of the lists the clauses are written on
SPLIT = {"lists": 164, "development": 54, "held out": 110,
         "sha256 of the development's names":
             "0cdf6cfc27223a50bef63aedd6b936d0a8d0136e4e9d1d86229e057131fa7205"}

EIGHTH, QUARTER, HALF = "1/8", "1/4", "1/2"
MOMENTS: dict[str, Callable[[int], int]] = {       # how many arrivals have come by then
    EIGHTH: lambda n: n // 8, QUARTER: lambda n: n // 4, HALF: lambda n: n // 2,
    "100 arrivals": lambda n: 100, "200 arrivals": lambda n: 200, "400 arrivals": lambda n: 400}
COUNTED = (LINE, SHORTEST, FOLDER)     # whose notices are counted
ROOM = plan.BI_H_ROOM                  # five points, over each of the seven
CLOSED = F(1, 20)                      # the flag of `real_drift/early.py`
ENOUGH = F(1, 10)                      # this reading's


# ---------------------------------------------------------------------------
# A list, as this reads it
# ---------------------------------------------------------------------------

class Then(NamedTuple):
    """A list at one moment: what had been heard, by draw, and what came after."""
    came: int                          # the arrivals so far
    room: F                            # after it, over each of the seven
    over_line: F                       # and over `line` alone
    beside: str                        # the free program the reference was least above
    so_far: F                          # the room before it: it takes the truth to know
    erred: F                           # and so does what `line` got wrong
    heard: dict[str, list[int]]        # each program's notices
    late: list[int]                    # of `line`'s, those of the second half of that time
    repeats: list[int]                 # of `line`'s, those that name an owner already named
    owners: list[int]                  # how many owners they name


class List(NamedTuple):
    case: str
    arrivals: int
    rules: int                         # of the list people wrote the first day
    year: F                            # `BI-h`'s value
    year_over_line: F                  # `BI-g`'s
    at: dict[str, Then]                # no moment that leaves less than it took


def noticed(r: Read, program: str, draw: int) -> list[int]:
    """The arrivals at which a run was told, in order."""
    speaks, right = speaking(r.case, draw, r.n), r.right[program, draw]
    return [j for j in range(r.n) if speaks[j] and not right >> (r.n - 1 - j) & 1]


def least_above(r: Read, among: int) -> tuple[F, str]:
    """`BI-h`'s value over some arrivals, and the program it is against, the plainest first."""
    return min(((r.value(REFERENCE, a, among), a) for a in FREE), key=lambda x: x[0])


def then(r: Read, came: int, told: dict[tuple[str, int], list[int]], owners: Sequence[Any]
         ) -> Then:
    before = ((1 << came) - 1) << (r.n - came)
    after = r.all & ~before
    so_far = {k: [j for j in js if j < came] for k, js in told.items()}
    own = [so_far[LINE, d] for d in plan.DRAWS]
    room, beside = least_above(r, after)
    return Then(came, room, r.value(REFERENCE, LINE, after), beside,
                least_above(r, before)[0], 1 - r.decided(LINE, before),
                {a: [len(so_far[a, d]) for d in plan.DRAWS] for a in COUNTED},
                [sum(j >= came // 2 for j in js) for js in own],
                [repeated(js, owners) for js in own],
                [len({owners[j] for j in js}) for js in own])


def listed(r: Read, owners: Sequence[Any]) -> List:
    told = {(a, d): noticed(r, a, d) for a in COUNTED for d in plan.DRAWS}
    return List(r.case, r.n, r.of["rules_at_the_birth"], r.room(), r.value(REFERENCE, LINE),
                {name: then(r, by(r.n), told, owners) for name, by in MOMENTS.items()
                 if 2 * by(r.n) <= r.n})


# ---------------------------------------------------------------------------
# What is heard, the flag and the order
# ---------------------------------------------------------------------------

def estimate(count: int, arrivals: int) -> F:
    """What that many notices say was wrong, of so many arrivals."""
    return F(count) / (F(plan.COVERAGE) * arrivals)


Signal = Callable[[List, str], F]


def heard(program: str) -> Signal:
    return lambda x, m: median(estimate(k, x.at[m].came) for k in x.at[m].heard[program])


def late(x: List, m: str) -> F:
    came = x.at[m].came
    return median(estimate(k, came - came // 2) for k in x.at[m].late)


def again(x: List, m: str) -> F:
    return median(estimate(k, x.at[m].came) for k in x.at[m].repeats)


SIGNALS: dict[str, Signal] = {
    "line's notices": heard(LINE),
    "line's repeats": again,
    "line's notices in the second half of that time": late,
    "how many owners they name": lambda x, m: F(median(x.at[m].owners)),
    "shortest's notices": heard(SHORTEST),
    "the folder's notices": heard(FOLDER),
    "with the truth, what line got wrong": lambda x, m: x.at[m].erred,
    "with the truth, the room so far": lambda x, m: x.at[m].so_far,
    "how many rules people wrote the first day": lambda x, m: F(x.rules),
    "how many arrivals the year has": lambda x, m: F(x.arrivals)}


def roomy(x: List, m: str) -> bool:
    return x.at[m].room >= ROOM


def roomy_over_line(x: List, m: str) -> bool:
    return x.at[m].over_line >= ROOM


def at(some: Iterable[List], m: str) -> list[List]:
    return [x for x in some if m in x.at]


def order(some: Iterable[List], signal: Signal, m: str = QUARTER,
          has: Callable[[List, str], bool] = roomy) -> F | None:
    """Of the pairs of a list with room and one without, how often the first has the higher
    signal, a tie counted for half."""
    there = at(some, m)
    have = [signal(x, m) for x in there if has(x, m)]
    lack = [signal(x, m) for x in there if not has(x, m)]
    return share(sum((a > b) * 2 + (a == b) for a in have for b in lack),
                 2 * len(have) * len(lack))


def flagged(some: Iterable[List], signal: Signal = again, line: F = ENOUGH, m: str = QUARTER
            ) -> dict[str, Any]:
    """What a flag takes, what it leaves, and how much of the room each holds."""
    there = at(some, m)
    taken = [x for x in there if signal(x, m) >= line]
    left = [x for x in there if signal(x, m) < line]
    after = lambda x: x.arrivals - x.at[m].came                            # noqa: E731
    held = lambda these: sum((x.at[m].room * after(x) for x in these), F(0))  # noqa: E731
    hit, missed = sum(roomy(x, m) for x in taken), sum(roomy(x, m) for x in left)
    mid = lambda these, of: median(of(x) for x in these) if these else None   # noqa: E731
    return {"lists": len(there), "with_room": hit + missed,
            "flagged": len(taken), "flagged_with_room": hit,
            "left": len(left), "left_with_room": missed,
            "right": share(hit, len(taken)), "found": share(hit, hit + missed),
            "wrongly_left": share(missed, len(left)),
            "room_flagged": mid(taken, lambda x: x.at[m].room),
            "room_left": mid(left, lambda x: x.at[m].room),
            "over_line_flagged": mid(taken, lambda x: x.at[m].over_line),
            "over_line_left": mid(left, lambda x: x.at[m].over_line),
            "without_room_but_over_line": sum(not roomy(x, m) and roomy_over_line(x, m)
                                              for x in taken),
            "of_the_room": held(taken) / held(there) if held(there) else None,
            "of_the_arrivals": share(sum(map(after, taken)), sum(map(after, there)))}


def one_draw(some: Iterable[List], m: str = QUARTER) -> list[dict[str, Any]]:
    """The flag as a deployment would raise it, on what one draw heard."""
    there = at(some, m)
    return [{k: v for k, v in flagged(there, lambda x, m: estimate(x.at[m].repeats[d],
                                                                   x.at[m].came), m=m).items()
             if k in ("flagged", "flagged_with_room", "left_with_room", "right", "found")}
            for d in plan.DRAWS]


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

def clauses(some: Sequence[List]) -> list[dict[str, Any]]:
    flag, closed = flagged(some), flagged(some, heard(LINE), CLOSED)
    soon = flagged(some, m=EIGHTH)
    repeats, truth = order(some, again), order(some, SIGNALS["with the truth, the room so far"])
    half, over_line = order(some, again, HALF), order(some, again, has=roomy_over_line)
    birth = order(some, SIGNALS["how many rules people wrote the first day"])
    less = lambda a, b: None if a is None or b is None else a - b          # noqa: E731
    return [
        {"clause": "Q1", "what": "what line hears twice orders the lists",
         "order": repeats, "holds": ge(repeats, F(2, 3))},
        {"clause": "Q2", "what": "the closed flag, at five points, takes nearly every list",
         "flagged": closed["flagged"], "lists": closed["lists"],
         "share": share(closed["flagged"], closed["lists"]),
         "holds": ge(share(closed["flagged"], closed["lists"]), F(3, 4))},
        {"clause": "Q3", "what": "of the lists the flag leaves, at most a fifth have room",
         "left": flag["left"], "with_room": flag["left_with_room"],
         "share": flag["wrongly_left"], "holds": le(flag["wrongly_left"], F(1, 5))},
        {"clause": "Q4", "what": "the flag finds three in four of the lists with room",
         "with_room": flag["with_room"], "flagged": flag["flagged_with_room"],
         "share": flag["found"], "holds": ge(flag["found"], F(3, 4))},
        {"clause": "Q5", "what": "at least half of the lists it takes have room (the bet)",
         "flagged": flag["flagged"], "with_room": flag["flagged_with_room"],
         "share": flag["right"], "without_a_flag": share(flag["with_room"], flag["lists"]),
         "holds": ge(flag["right"], F(1, 2))},
        {"clause": "Q6", "what": "waiting for half the year orders them little better",
         "quarter": repeats, "half": half,
         "holds": le(less(half, repeats), F(1, 20))},
        {"clause": "Q7", "what": "by the first eighth, of the lists it leaves at most a fifth "
                                 "have room",
         "left": soon["left"], "with_room": soon["left_with_room"],
         "share": soon["wrongly_left"], "holds": le(soon["wrongly_left"], F(1, 5))},
        {"clause": "Q8", "what": "the truth of that quarter orders them little better",
         "order": truth, "more": less(truth, repeats),
         "holds": le(less(truth, repeats), F(1, 10))},
        {"clause": "Q9", "what": "how long the first list people wrote was does not order them",
         "order": birth, "holds": ge(birth, F(1, 3)) and le(birth, F(2, 3))},
        {"clause": "Q10", "what": "it tells the room over line alone better than over all seven",
         "over_line": over_line, "over_all_seven": repeats,
         "holds": over_line is not None and repeats is not None and over_line > repeats}]


# ---------------------------------------------------------------------------
# The material
# ---------------------------------------------------------------------------

class Owned(NamedTuple):
    """What a history says again of itself, and who owned each arrival."""
    row: list[Any]
    counted: dict[str, Any]
    owners: list[Any]


def owned(job: tuple[str, Path]) -> Owned | None:
    """None where the file holds no list this plan played."""
    what, path = job
    h = material.load(path)
    if what == gates.HELD:
        if material.played_before(h["repo"], h["born"]):
            return None
        c = material.counted(h)
    else:
        h = material.cut(h)
        if not h:
            return None
        c = material.counted(h, True, what == gates.DEVELOPMENT)
    return Owned(material.row(h), c, [a.owner for a in material.Year(h).arrivals])


def histories() -> tuple[dict[str, Owned], dict[str, Owned]]:
    """The held-out ones and the rehearsed births, by name."""
    todo = gates.jobs()
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        got = pool.map(owned, todo, chunksize=1)
    now, before = {}, {}
    for (what, _), o in zip(todo, got):
        if o and material.long_enough(o.counted):
            (now if what == gates.HELD else before)[o.counted["case"]] = o
    return now, before


def parted(read: Sequence[Read]) -> tuple[list[Read], list[Read]]:
    """A third of the lists the rows read, drawn by name for the clauses to be written on,
    and the rest."""
    names = sorted(r.case for r in read)
    drawn = set(random.Random(SEED).sample(names, len(names) // 3))
    return [r for r in read if r.case in drawn], [r for r in read if r.case not in drawn]


def split_of(development: Sequence[Read], held: Sequence[Read]) -> dict[str, Any]:
    return {"lists": len(development) + len(held), "development": len(development),
            "held out": len(held),
            "sha256 of the development's names": material.sha(sorted(r.case
                                                                     for r in development))}


def checked(every: Sequence[Read], of: dict[str, Owned], fixed: dict[str, list[Any]],
            values: dict[str, tuple[Any, Any]], split: dict[str, Any]) -> list[dict[str, Any]]:
    parts = {
        "the histories are those of population.json, and give back the counts of the runs":
            [r.case for r in every if r.case not in of or of[r.case].row != fixed.get(r.case)
             or of[r.case].counted != r.of],
        "the channel and the decisions give back every run's notices":
            sorted({r.case for r in every for a in (*FREE, REFERENCE) for d in plan.DRAWS
                    if len(noticed(r, a, d)) != r.runs[a, d]["notices"]}),
        "over the whole year the room is BI-h's value and BI-g's, list by list":
            [r.case for r in every if r.case in values
             and (said(r.room()), said(r.value(REFERENCE, LINE))) != values[r.case]]
            + sorted(set(values) - {r.case for r in every}),
        "a third of the lists the rows read was drawn for development, and it is the same third":
            [k for k, v in SPLIT.items() if split[k] != v]}
    return [{"gate": k, "what": what, "passes": not bad, "part": bad}
            for k, (what, bad) in enumerate(parts.items(), 1)]


def sections() -> tuple[dict[str, list[Any]], dict[str, tuple[Any, Any]]]:
    """What fixes each history, and what the stage said of the two rows on room."""
    said_so = json.loads(plan.POPULATION_PATH.read_text())
    stage = json.loads(plan.SCORE_PATH.read_text())
    values = {}
    for table in (stage["by_list"], stage["readings"]["the_rehearsal"]["by_list"]):
        h, g = (table["columns"].index(name) for name in ("BI-h", "BI-g"))
        values |= {x[0]: (x[h], x[g]) for x in table["lists"]}
    return {x[0]: x for part in ("held_out", "rehearsed") for x in said_so[part]}, values


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def kept(x: List) -> dict[str, Any]:
    return x._asdict() | {"at": {m: t._asdict() for m, t in x.at.items()}}


def back(x: dict[str, Any]) -> List:
    """A list, out of the record."""
    f = lambda v: F(v["exact"]) if isinstance(v, dict) and "exact" in v else v   # noqa: E731
    return List(**{k: f(v) for k, v in x.items() if k != "at"},
                at={m: Then(**{k: f(v) for k, v in t.items()}) for m, t in x["at"].items()})


def tables(some: Sequence[List]) -> dict[str, Any]:
    return {
        "order": {m: {"lists": len(at(some, m)), "with_room": sum(roomy(x, m) for x in at(some, m)),
                      **{name: order(some, s, m) for name, s in SIGNALS.items()}} for m in MOMENTS},
        "order_over_line_alone": {m: {name: order(some, s, m, roomy_over_line)
                                      for name, s in SIGNALS.items()} for m in MOMENTS},
        "the_flag": {m: flagged(some, m=m) for m in MOMENTS},
        "the_flag_on_all_the_notices": {m: flagged(some, heard(LINE), m=m) for m in MOMENTS},
        "the_closed_flags": {"wide": {m: flagged(some, heard(LINE), CLOSED, m) for m in MOMENTS},
                             "narrow": {m: flagged(some, again, CLOSED, m) for m in MOMENTS}},
        "the_flag_by_draw": {m: one_draw(some, m) for m in MOMENTS}}


def record_of(gate: dict[str, Any], passed: list[dict[str, Any]], held: Sequence[List],
              development: Sequence[List], rehearsed: Sequence[List], small: Sequence[List]
              ) -> dict[str, Any]:
    part = lambda some: {"expectation": plain(clauses(some)),              # noqa: E731
                         "readings": plain(tables(some))}
    return {
        "_env": environment(coverage=plan.COVERAGE, draws=list(plan.DRAWS), room=str(ROOM),
                            flag=str(ENOUGH), seed=SEED),
        "what": "whether the ownership lists where a proposer that never errs would add five "
                "points to every free program, all starting from nothing, can be told from the "
                "first notices",
        "plan": str(plan.PLAN), "gate": gate,
        "provenance": "POST-RUN: written after the eight verdicts, by someone who knew them. The "
                      "clauses were written on a third of the lists, drawn by name, and read on "
                      "the others",
        "surface": "over the arrivals: what is heard, on a list's first ones; the room, on the "
                   "rest",
        "gates": passed, "adjudicates": False, **part(held),
        "with_the_small_lists": plain(tables([*held, *small])["the_flag"]),
        "by_list": [plain(kept(x)) for x in held],
        "development": part(development) | {"by_list": [plain(kept(x)) for x in development]},
        "the_rehearsed_births": part(rehearsed) | {"by_list": [plain(kept(x))
                                                               for x in rehearsed]}}


def show(name: str, some: Sequence[List]) -> None:
    print(f"{name}: {len(some)} lists")
    for c in clauses(some):
        what = {k: said(v) if isinstance(v, F) else v for k, v in c.items()
                if k not in ("clause", "what", "holds")}
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}  {json.dumps(what)}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Whether the lists with room can be told early, from "
                                             "nothing (POST-RUN, free).")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--dry-run", action="store_true",
                     help="run the gates, print only whether each passed; writes nothing")
    how.add_argument("--development", action="store_true",
                     help="print the clauses where they were written; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"real_births/early.py writes {RECORD}")
    now, before = histories()
    if not now or not before:
        sys.exit(f"\nREFUSED: the histories are not in {plan.HISTORIES} and "
                 f"{plan.RD.HISTORIES}; the packages' fetch.py take them again. Nothing was "
                 "written.\n")
    played, spent = score.committed()
    read, births = rows.of_the_rows(played), rows.of_the_rows(spent)
    development, held = parted(read)
    of = now | before
    take = lambda some: [listed(r, of[r.case].owners) for r in some]       # noqa: E731
    if args.development:
        show("a third of the lists", take(development))
        show("the rehearsed births", take(births))
        return 0
    fixed, values = sections()
    passed = checked([*played, *spent], of, fixed, values, split_of(development, held))
    for g in passed:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in passed):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    small = [r for r in played if not material.is_read(r.of)]
    out = record_of(gate, passed, take(held), take(development), take(births), take(small))
    RECORD.write_text(dumps(out) + "\n")
    for c in out["expectation"]:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {RECORD}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
