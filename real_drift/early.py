"""
WHETHER THE LISTS WITH ROOM CAN BE TOLD IN THEIR FIRST QUARTER.
`FINDINGS_REAL_DRIFT.md` (*What it says for a plan*) and `IDEAS.md` (*What
`PLAN_REAL_DRIFT.md` opens*) left one thing free that decides whether a paid plan on
ownership lists makes sense. On the typical moving list a proposer that never errs adds
little to `climbs`, and on a good part of the lists it adds more than five points. A plan
that pays a model should take those lists alone, and "moving" is itself read on the whole
year. So: does what a list's own reviewer has said by the end of the first quarter tell
which lists will have room in the rest? Opened at Sergi's word on 2026-12-30. Free on the
records. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**The lists** are every one a deployment could start from: a list at the start of the
year, and at least 200 changes in it. Those are §1's moving, quiet and never wrong lists,
and which of the three a list is, its first quarter does not know.

**The room** of a list is what `reference` decides right less what `climbs` does, over the
arrivals after the quarter, the median over the draws. A list **has room** where that is
at least `OW-g`'s line, 1/20. The quarter and what follows share no arrival.

**What is heard** is counted on `climbs`' own run, the arm a deployment would have in
place, and reads no truth but the notices:
  - its **notices** in the first quarter;
  - its **repeats**: the notices whose right owner an earlier notice of that run had
    already named. The second time an owner is named is what a proposer that had
    understood the first might have saved.
Either is a share of the arrivals so far, doubled, since the channel speaks for half of
the wrong ones. That estimates what `climbs` got wrong, or got wrong again, and the
median over the draws is taken.

**The two flags.** A proposer cannot save more than `climbs` gets wrong. So a list is
flagged **wide** where its notices put that at 1/20 or more, and **narrow** where its
repeats do. Every list flagged narrow is flagged wide. The line is the room's own, and
was not looked for.

**The order** a signal gives is read without any line: of the pairs of a list with room
and one without, the share where the one with room has the higher signal, a tie counted
for half. One half is chance.

**Added the same day, once the clauses had been read, and in none of them**: the room
over the best that costs nothing. Room over `climbs` can be `climbs`' own harm, where
the untouched list or another free arm does better. So each list also has what
`reference` decides right less what the best of the untouched list and the five free
arms does, over the same arrivals. The best is chosen after the fact, which no
deployment can do, so it leans against the model.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. every history is the one `population.json` fixes, and gives back the counts of
     `runs.json.gz`: the owners read here are those of the arrivals the runs decided;
  2. the channel and the runs' decisions give back each run's notices, over the whole
     year, for each of the three arms it is counted on;
  3. over the whole year the room is `OW-g`'s value in `score.json`, list by list;
  4. the lists are §1's, group by group.
It refuses to write if any gate fails, and while `PLAN_REAL_DRIFT.md` is unsigned.
`--dry-run` runs them, prints only whether each passed, and writes nothing. **It needs
the histories**, for the owners; the record keeps counts, and the clauses come back from
it alone.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**The development set** is the rehearsal: 34 lists of its 57 cases, from twelve
repositories picked by hand, up to four years of each. The clauses read the 92 held-out
lists, one a repository. A share over nothing fails the clause that reads it.

  E1. **What is heard orders the lists.** Climbs' notices put the list with room above
      the one without in at least 3/4 of the pairs.
  E2. **A list flagged wide is worth taking** (the bet). At least 1/2 of them have room.
  E3. **The wide flag finds most of them.** At least 1/2 of the lists with room are
      flagged.
  E4. **What it leaves can be left.** Of the lists not flagged wide, at most 1/5 have
      room.
  E5. **The narrow flag is seldom wrong.** At least 3/4 of the lists flagged narrow have
      room.
  E6. **It is not the channel that hides the rest.** The room of the first quarter itself,
      which takes the truth to know, orders the lists at most 1/10 better than the
      notices.
  E7. **Waiting pays.** At half the year the repeats order the lists by their room in the
      other half better than those of the first quarter do for the other three.
  E8. **The length of the list says nothing.** How many rules it had at the start puts
      the one with room above in between 1/3 and 2/3 of the pairs.
  E9. **The lists flagged wide hold most of what there is to gain.** At least 1/2 of the
      room of all the lists, arrival by arrival.

**On the development set**, all nine hold:
- E1: 0.8125, and between 0.784 and 0.880 leaving out any one repository;
- E2: 7 of 12, where 10 of the 34 have room. **It turns on one repository**: without
  the four years of `ray-project/ray` it is 4 of 9, which fails;
- E3: 7 of 10, between 0.625 and 0.778;
- E4: 3 of 22, between 0.095 and 0.158;
- E5: 4 of 4, which is four lists;
- E6: 0.869, so 0.056 more, between 0.018 less and 0.082 more;
- E7: 0.905 against 0.840, on 13 lists with room in the second half;
- E8: 0.490, between 0.431 and 0.588. Among the moving lists alone it is 0.25: there the
  shorter lists had the room;
- E9: 0.560 of the room, on 0.438 of the arrivals. Without `ray-project/ray` it is
  0.460, which fails.

**The drafter's account.** Lists differ in how they are kept more than a list differs
from itself between one quarter and the next, so a list whose owners moved early goes on
moving (E1). What the notices miss is mostly the future: a team is split or a
folder is moved in June, and nothing in March says so. That is why some lists with room
are not flagged (E3), and why knowing the first quarter's truth would add little (E6)
and waiting adds more (E7). The wide flag is wrong mostly where every folder has its
own owner, as in `home-assistant/core`: many notices, each of somebody new, and nothing
that one of them teaches about the next. There a folder learns all there is to learn. The
repeats leave those out (E5), at the price of missing the lists that are only starting to
move. A list's length says how much it names, not how often that changes (E8).
- **Trusted most**: E4 and E6.
- **Trusted least**: E5, which rests on four lists, then E9 and E2.
- **E2 is the bet**: it is the clause that says whether a plan may choose its lists by
  what their first quarter heard.

**What the drafter had seen.** `FINDINGS_REAL_DRIFT.md` whole, and more of the held-out
lists than it prints: each one's value on every row, over the whole year, `OW-g`'s among
them; that 23 of the 55 moving lists reach five points of room over the year, and 13
ten; the medians by quarter of each arm, in which the untouched list goes on falling to
the end; and the rows by length and by how much a list moved. Those lean toward E1, and
against E8 among the moving lists, where the shorter had a little more room. Of no
held-out list had it seen what was heard in a quarter, a decision by quarter, or the room
after one. The lines were set on the development set, but for the room's.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN**: written after the eight verdicts, by someone who knew them. No signed row
moves, and nothing here is a calibration event.

Usage:  python3 -m real_drift.early --dry-run           # the gates; writes nothing
        python3 -m real_drift.early --development       # the clauses on the rehearsal
        PYTHONHASHSEED=0 python3 -m real_drift.early    # under a minute
"""

from __future__ import annotations

import argparse
import json
import multiprocessing
import sys
from fractions import Fraction as F
from pathlib import Path
from statistics import median
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment

from . import gates, material, plan, rows, score
from .rows import CLIMBS, FOLDER, REFERENCE, UNTOUCHED, Read, said

RECORD = plan.OUT / "early.json"
GROUPS = (material.MOVES, material.QUIET, material.NEVER_WRONG)
QUARTERS = (1, 2)                      # how many have gone by: the first, and half the year
ARMS = (CLIMBS, FOLDER, UNTOUCHED)     # whose notices are counted
ROOM = plan.LINES["OW-g"]              # five points, for the room and for what is heard


# ---------------------------------------------------------------------------
# A list, as this reads it
# ---------------------------------------------------------------------------

class List(NamedTuple):
    case: str
    group: str
    arrivals: int
    rules: int                         # at the start
    year: F                            # `OW-g`'s value: the room over all the year
    room: dict[int, F]                 # after so many quarters
    so_far: dict[int, F]               # and before: it takes the truth to know
    erred: dict[int, F]                # what `climbs` got wrong so far: so does this
    heard: dict[int, dict[str, list[int]]]          # each arm's notices so far, by draw
    repeats: dict[int, list[int]]                   # and of climbs' own, the repeats
    beyond: dict[int, F]               # after so many quarters, the room over the best free
    gain: dict[int, F]                 # and what `climbs` is worth over the untouched list


def by(r: Read, quarters: int) -> int:
    """How many arrivals have come."""
    return r.n * quarters // 4


def noticed(r: Read, arm: str, draw: int) -> list[int]:
    """The arrivals at which a run was told, in order."""
    speaks = material.heard(r.case, draw, r.n)
    right = r.right[arm, draw]
    return [j for j in range(r.n) if speaks[j] and not right >> (r.n - 1 - j) & 1]


def repeated(told: Iterable[int], owners: Sequence[Any]) -> int:
    """The notices that name an owner an earlier one named."""
    seen, again = set(), 0
    for j in told:
        again += owners[j] in seen
        seen.add(owners[j])
    return again


def listed(r: Read, owners: Sequence[Any]) -> List:
    told = {(arm, d): noticed(r, arm, d) for arm in ARMS for d in plan.DRAWS}
    first = {q: sum(r.quarter(k) for k in range(q)) for q in QUARTERS}
    room = lambda among: r.value(REFERENCE, CLIMBS, among)                 # noqa: E731
    return List(
        r.case, r.group, r.n, r.of["rules_at_the_start"], room(r.all),
        {q: room(r.all & ~first[q]) for q in QUARTERS},
        {q: room(first[q]) for q in QUARTERS},
        {q: 1 - r.decided(CLIMBS, first[q]) for q in QUARTERS},
        {q: {arm: [sum(j < by(r, q) for j in told[arm, d]) for d in plan.DRAWS]
             for arm in ARMS} for q in QUARTERS},
        {q: [repeated((j for j in told[CLIMBS, d] if j < by(r, q)), owners)
             for d in plan.DRAWS] for q in QUARTERS},
        {q: min(r.value(REFERENCE, arm, r.all & ~first[q]) for arm in (UNTOUCHED, *plan.FREE))
         for q in QUARTERS},
        {q: r.value(CLIMBS, UNTOUCHED, r.all & ~first[q]) for q in QUARTERS})


# ---------------------------------------------------------------------------
# What is heard, and the flags
# ---------------------------------------------------------------------------

def estimate(x: List, count: int, quarters: int) -> F:
    """What that many notices say was wrong, of the arrivals so far."""
    return F(count) / (F(plan.COVERAGE) * (x.arrivals * quarters // 4))


Signal = Callable[[List, int], F]


def heard(arm: str) -> Signal:
    return lambda x, q: median(estimate(x, n, q) for n in x.heard[q][arm])


def again(x: List, q: int) -> F:
    return median(estimate(x, n, q) for n in x.repeats[q])


WIDE, NARROW = "wide", "narrow"
FLAGS: dict[str, Signal] = {WIDE: heard(CLIMBS), NARROW: again}
SIGNALS: dict[str, Signal] = {
    "climbs' notices": heard(CLIMBS),
    "climbs' repeats": again,
    "the folder's notices": heard(FOLDER),
    "the untouched list's notices": heard(UNTOUCHED),
    "with the truth, what climbs got wrong": lambda x, q: x.erred[q],
    "with the truth, the room so far": lambda x, q: x.so_far[q],
    "how many rules at the start": lambda x, q: F(x.rules)}


def roomy(x: List, q: int = 1) -> bool:
    return x.room[q] >= ROOM


def order(some: Sequence[List], signal: Signal, q: int = 1) -> F | None:
    """How often the list with room has the higher signal, a tie counted for half."""
    have = [signal(x, q) for x in some if roomy(x, q)]
    lack = [signal(x, q) for x in some if not roomy(x, q)]
    pairs = len(have) * len(lack)
    return sum((F((a > b) * 2 + (a == b), 2) for a in have for b in lack), F(0)) / pairs \
        if pairs else None


def share(a: int, b: int) -> F | None:
    return F(a, b) if b else None


def flagged(some: Sequence[List], flag: str, q: int = 1) -> dict[str, Any]:
    """What a flag takes, what it leaves, and how much of the room each holds."""
    taken = [x for x in some if FLAGS[flag](x, q) >= ROOM]
    left = [x for x in some if FLAGS[flag](x, q) < ROOM]
    after = lambda x: x.arrivals - x.arrivals * q // 4                      # noqa: E731
    held = lambda these: sum(x.room[q] * after(x) for x in these)           # noqa: E731
    hit, missed = sum(roomy(x, q) for x in taken), sum(roomy(x, q) for x in left)
    return {"lists": len(some), "with_room": hit + missed,
            "flagged": len(taken), "flagged_with_room": hit, "left_with_room": missed,
            "right": share(hit, len(taken)), "found": share(hit, hit + missed),
            "wrongly_left": share(missed, len(left)),
            "room_flagged": median(x.room[q] for x in taken) if taken else None,
            "room_left": median(x.room[q] for x in left) if left else None,
            "of_the_room": held(taken) / held(some) if held(some) else None,
            "of_the_arrivals": share(sum(map(after, taken)), sum(map(after, some)))}


def one_draw(some: Sequence[List], flag: str, q: int = 1) -> list[dict[str, Any]]:
    """The same flag as a deployment would raise it, on what one draw heard."""
    out = []
    for d in plan.DRAWS:
        count = (lambda x: x.heard[q][CLIMBS][d]) if flag == WIDE else (lambda x: x.repeats[q][d])
        taken = [x for x in some if estimate(x, count(x), q) >= ROOM]
        hit = sum(roomy(x, q) for x in taken)
        out.append({"flagged": len(taken), "flagged_with_room": hit,
                    "right": share(hit, len(taken)),
                    "found": share(hit, sum(roomy(x, q) for x in some))})
    return out


def against_the_best(some: Sequence[List], q: int = 1) -> dict[str, Any]:
    """The room over the best free arm of each list, among those a flag takes and the
    rest; and where the room is there because `climbs` does harm."""
    enough = lambda these: sum(x.beyond[q] >= ROOM for x in these)          # noqa: E731
    have, lack = ([x for x in some if (x.beyond[q] >= ROOM) == is_so] for is_so in (True, False))
    out: dict[str, Any] = {
        "lists_with_it": len(have),
        "of_those_with_room_over_climbs": sum(roomy(x, q) for x in have),
        "with_room_and_climbs_below_the_untouched": sum(roomy(x, q) and x.gain[q] < 0
                                                        for x in some),
        "order_of_climbs_notices": share(
            sum((a > b) * 2 + (a == b) for a in (heard(CLIMBS)(x, q) for x in have)
                for b in (heard(CLIMBS)(x, q) for x in lack)), 2 * len(have) * len(lack))}
    for flag, signal in FLAGS.items():
        taken, left = ([x for x in some if (signal(x, q) >= ROOM) == is_so]
                       for is_so in (True, False))
        out[flag] = {"flagged": len(taken), "flagged_with_it": enough(taken),
                     "left_with_it": enough(left),
                     "flagged_median": median(x.beyond[q] for x in taken) if taken else None,
                     "left_median": median(x.beyond[q] for x in left) if left else None}
    return out


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

def ge(x: F | None, line: F) -> bool:
    return x is not None and x >= line


def le(x: F | None, line: F) -> bool:
    return x is not None and x <= line


def clauses(some: Sequence[List]) -> list[dict[str, Any]]:
    wide, narrow = flagged(some, WIDE), flagged(some, NARROW)
    says = {name: order(some, s) for name, s in SIGNALS.items()}
    later = order(some, again, 2)
    truth, notices = says["with the truth, the room so far"], says["climbs' notices"]
    gap = None if truth is None else truth - notices
    repeats, length = says["climbs' repeats"], says["how many rules at the start"]
    wait = None if later is None or repeats is None else later - repeats
    has = share(wide["with_room"], wide["lists"])
    return [
        {"clause": "E1", "what": "what is heard orders the lists",
         "order": notices, "holds": ge(notices, F(3, 4))},
        {"clause": "E2", "what": "at least half of the lists flagged wide have room (the bet)",
         "flagged": wide["flagged"], "with_room": wide["flagged_with_room"],
         "right": wide["right"], "without_a_flag": has, "holds": ge(wide["right"], F(1, 2))},
        {"clause": "E3", "what": "the wide flag finds at least half of the lists with room",
         "with_room": wide["with_room"], "found": wide["found"],
         "holds": ge(wide["found"], F(1, 2))},
        {"clause": "E4", "what": "of the lists it leaves, at most a fifth have room",
         "left": wide["lists"] - wide["flagged"], "with_room": wide["left_with_room"],
         "share": wide["wrongly_left"], "holds": le(wide["wrongly_left"], F(1, 5))},
        {"clause": "E5", "what": "the narrow flag is right three times in four",
         "flagged": narrow["flagged"], "with_room": narrow["flagged_with_room"],
         "right": narrow["right"], "found": narrow["found"], "holds": ge(narrow["right"], F(3, 4))},
        {"clause": "E6", "what": "the truth of that quarter orders them little better",
         "order": truth, "more_than_notices": gap, "holds": le(gap, F(1, 10))},
        {"clause": "E7", "what": "by half the year the repeats order them better",
         "first_quarter": repeats, "half": later, "holds": wait is not None and wait > 0},
        {"clause": "E8", "what": "how long the list was at the start does not order them",
         "order": length, "holds": ge(length, F(1, 3)) and le(length, F(2, 3))},
        {"clause": "E9", "what": "the lists flagged wide hold at least half of all the room",
         "of_the_room": wide["of_the_room"], "of_the_arrivals": wide["of_the_arrivals"],
         "holds": ge(wide["of_the_room"], F(1, 2))}]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

class Owned(NamedTuple):
    """What a history says again of itself, and who owned each arrival."""
    row: list[Any]
    counted: dict[str, Any]
    owners: list[Any]


def owned(job: tuple[Path, bool]) -> Owned:
    path, spent = job
    h = material.load(path)
    year = material.Year(h)
    return Owned(material.row(h), material.counted(year, spent),
                 [a.owner for a in year.arrivals])


def histories(spent: bool) -> dict[str, Owned]:
    paths = material.development() if spent else material.held_out()
    jobs = [(p, spent) for p in sorted(paths, key=lambda p: -p.stat().st_size)]
    if not jobs:
        return {}
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        return {o.counted["case"]: o for o in pool.map(owned, jobs, chunksize=1)}


def worth_of(stage: dict[str, Any]) -> dict[str, Any]:
    """`OW-g`'s value of each list the stage read it on."""
    at = stage["by_list"]["columns"].index("OW-g")
    return {x[0]: x[at] for x in stage["by_list"]["lists"] if x[at] is not None}


def startable(some: Iterable[Read]) -> list[Read]:
    return [r for r in some if r.group in GROUPS]


def checked(some: Sequence[Read], of: dict[str, Owned], fixed: dict[str, list[Any]],
            worth: dict[str, Any]) -> list[dict[str, Any]]:
    got = {r.case: listed(r, of[r.case].owners) for r in some if r.case in of}
    parts = {
        "the histories are those of population.json, and give back the counts of the runs":
            [r.case for r in some if r.case not in of or of[r.case].row != fixed.get(r.case)
             or of[r.case].counted != r.of],
        "the channel and the decisions give back every run's notices":
            [r.case for r in some for arm in ARMS for d in plan.DRAWS
             if arm != UNTOUCHED and len(noticed(r, arm, d)) != r.runs[arm, d]["notices"]],
        "over the whole year the room is OW-g's value, list by list":
            [case for case, x in worth.items() if case not in got or said(got[case].year) != x],
        "the lists are section 1's, group by group":
            [g for g in GROUPS
             if sum(r.group == g for r in some) != plan.COUNTS["lists"][g]]}
    return [{"gate": k, "what": what, "passes": not bad, "lists": len(some), "part": bad}
            for k, (what, bad) in enumerate(parts.items(), 1)]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def plain(x: Any) -> Any:
    """Fractions beside their decimals, as the stage writes them."""
    if isinstance(x, F):
        return {"exact": str(x), "decimal": said(x)}
    if isinstance(x, dict):
        return {str(k): plain(v) for k, v in x.items()}
    return [plain(v) for v in x] if isinstance(x, (list, tuple)) else x


def kept(x: List) -> dict[str, Any]:
    return x._asdict()


def back(x: dict[str, Any]) -> List:
    """A list, out of the record."""
    f = lambda v: F(v["exact"])                                            # noqa: E731
    q = lambda v: {int(k): f(a) for k, a in v.items()}                     # noqa: E731
    return List(x["case"], x["group"], x["arrivals"], x["rules"], f(x["year"]), q(x["room"]),
                q(x["so_far"]), q(x["erred"]), {int(k): v for k, v in x["heard"].items()},
                {int(k): v for k, v in x["repeats"].items()}, q(x["beyond"]), q(x["gain"]))


def tables(some: Sequence[List]) -> dict[str, Any]:
    moving = [x for x in some if x.group == material.MOVES]
    return {
        "order": {f"after {q} of 4": {n: order(some, s, q) for n, s in SIGNALS.items()}
                  for q in QUARTERS},
        "order_among_the_moving": {f"after {q} of 4": {n: order(moving, s, q)
                                                       for n, s in SIGNALS.items()}
                                   for q in QUARTERS},
        "flags": {f"after {q} of 4": {f: flagged(some, f, q) for f in FLAGS} for q in QUARTERS},
        "flags_among_the_moving": {f"after {q} of 4": {f: flagged(moving, f, q) for f in FLAGS}
                                   for q in QUARTERS},
        "by_draw": {f: one_draw(some, f) for f in FLAGS},
        "against_the_best_free_arm": {f"after {q} of 4": against_the_best(some, q)
                                      for q in QUARTERS},
        "groups_flagged": {f: {g: sum(x.group == g and FLAGS[f](x, 1) >= ROOM for x in some)
                               for g in GROUPS} for f in FLAGS}}


def record_of(gate: dict[str, Any], passed: list[dict[str, Any]], held: Sequence[List],
              rehearsal: Sequence[List]) -> dict[str, Any]:
    return {
        "_env": environment(coverage=plan.COVERAGE, draws=list(plan.DRAWS), room=str(ROOM)),
        "what": "whether the ownership lists where a proposer that never errs would add five "
                "points to climbs can be told from the notices of their first quarter",
        "plan": str(plan.PLAN), "gate": gate,
        "provenance": "POST-RUN: written after the eight verdicts, by someone who knew them. The "
                      "clauses were written on the rehearsal and read on the held-out lists",
        "surface": "over the arrivals: what is heard, on the first quarter of a list's; the room, "
                   "on the rest",
        "gates": passed, "adjudicates": False,
        "expectation": plain(clauses(held)), "readings": plain(tables(held)),
        "by_list": [plain(kept(x)) for x in held],
        "development": {"expectation": plain(clauses(rehearsal)),
                        "readings": plain(tables(rehearsal)),
                        "by_list": [plain(kept(x)) for x in rehearsal]}}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Whether the lists with room can be told in their "
                                             "first quarter (POST-RUN, free).")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--dry-run", action="store_true",
                     help="run the gates, print only whether each passed; writes nothing")
    how.add_argument("--development", action="store_true",
                     help="print the clauses on the rehearsal; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"real_drift/early.py writes {RECORD}")
    held, spent = map(startable, score.committed())
    then = histories(True)
    if not then:
        sys.exit(f"\nREFUSED: the histories are not in {plan.HISTORIES}; real_drift/fetch.py "
                 "takes them again. Nothing was written.\n")
    rehearsal = [listed(r, then[r.case].owners) for r in spent]
    if args.development:
        for c in clauses(rehearsal):
            print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}  "
                  f"{json.dumps(plain({k: v for k, v in c.items() if k != 'what'}))}")
        return 0
    now = histories(False)
    fixed = {x[0]: x for x in json.loads(plan.POPULATION_PATH.read_text())["held_out"]}
    passed = checked(held, now, fixed, worth_of(json.loads(plan.SCORE_PATH.read_text())))
    for g in passed:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in passed):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    out = record_of(gate, passed, [listed(r, now[r.case].owners) for r in held], rehearsal)
    RECORD.write_text(dumps(out) + "\n")
    for c in out["expectation"]:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {RECORD}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
