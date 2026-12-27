"""
One run: a cell under one of the three draws, heard by one arm, and what is read
of it (`PLAN_DRIFT.md` §3, §8). `gates.py` runs these on the rehearsal's
policies, and the stage on the new ones.

**A run is a function of its three names.** Its list is read twice, when arrival
1,000 comes and at the end, and both times against the truth it is scored by:
the changed policy where the policy changes. `frozen` is `told`'s first reading.

**What is read of a run is exact**, as in `edit/runs.py`: every weight of traffic
is an integer over `Traffic.total`, and every share of the space a count of its
points.
"""

from __future__ import annotations

import time
from typing import Any, Iterable, NamedTuple, Sequence

from edit import material as M
from edit import runs as ER
from edit.lists import queue_at
from selfcheck.check import Price

from . import loop, material, plan
from .loop import How
from .material import Cell, Run_of

CHECK = Price(plan.AT_DECIDED, plan.AT_UNDECIDED)
HOW = {"told": How(),
       "no_memory": How(remembers=False),
       "forgets": How(empties_at=plan.CHANGE),
       "window": How(window=plan.WINDOW),
       "checked": How(price=CHECK),
       "checked_forgets": How(price=CHECK, empties_at=plan.CHANGE),
       "checked_window": How(price=CHECK, window=plan.WINDOW),
       "table": How(edits=False)}

pool, WORKERS, in_engine = ER.pool, ER.WORKERS, ER.in_engine


def play(c: Cell, k: int, arm: str) -> loop.Run:
    return loop.run(M.points(), material.start(c.who, c.start).rules, material.hears(c, k),
                    HOW[arm], marks=(plan.CHANGE,))


# ---------------------------------------------------------------------------
# What must hold of a run (DR-g3)
# ---------------------------------------------------------------------------

def kept_since(how: How) -> int | None:
    """The first arrival whose notice an arm still remembers at the end; every
    ticket noticed from there on ends decided as it was last told. An arm with no
    memory keeps nothing, and a row keeps everything."""
    if not how.edits:
        return 0
    if not how.remembers:
        return None
    if how.window is not None:
        return plan.N - how.window
    return how.empties_at or 0


def faults(c: Cell, k: int, arm: str, got: loop.Run) -> list[str]:
    """What this run breaks of what must hold, if anything."""
    pts, f, channel, out = M.points(), got.final, material.hears(c, k), []
    if in_engine(got.rules) != (f.by_queue, f.conflict, f.unmatched):
        out.append("a fresh engine decides its final list otherwise")
    since = kept_since(HOW[arm])
    if since is not None:
        wrong = sum(queue_at(f, pts.mask(t)) != q
                    for t, q in loop.last_notices(channel, got.steps, since).items())
        if wrong:
            out.append(f"{wrong} noticed tickets end decided otherwise than they were last told")
    if c.start == "right" and any(s.arrival < plan.CHANGE for s in got.steps):
        out.append("a right base was reported before the policy changed")
    if c.what == "steady" and arm == "table" and _right(c) & ~material.agreed(
            f.by_queue, material.scored(c)):
        out.append("table broke something")
    return [f"{c.what} {c.who} {c.start} {c.x} draw {k} {arm}: {p}" for p in out]


def _right(c: Cell) -> int:
    """The points the untouched base decides as the run is scored."""
    return material.agreed(material.start(c.who, c.start).decided.by_queue, material.scored(c))


# ---------------------------------------------------------------------------
# What is read of a run
# ---------------------------------------------------------------------------

class Side(NamedTuple):
    """What a run came to on one surface: weights of traffic, or points."""
    end: int                       # decided right at the end
    then: int                      # and by the list it had when arrival 1,000 came
    repaired: int                  # wrong on the untouched base and right at the end
    broke: int                     # right on the untouched base and wrong at the end
    repaired_there: int            # the part of `repaired` where the change or the error lies
    broke_there: int               # and of `broke`


class Measured(NamedTuple):
    cell: Cell
    k: int
    arm: str
    traffic: Side
    space: Side
    notices: tuple[int, int]       # before arrival 1,000, and from it on
    edits: tuple[int, int]
    refused: tuple[int, int]       # placements the check refused
    undecided: tuple[int, int]     # notices at tickets the list left undecided
    served: tuple[int, int]        # arrivals routed right, as they came
    rules: int
    list_sha: str                  # of the final list, to set one run beside another
    seconds: float

    @property
    def rows(self) -> tuple[int, int]:
        return tuple(n - e for n, e in zip(self.notices, self.edits))


def halves(at: Iterable[tuple[int, int]]) -> tuple[int, int]:
    """Counts at arrivals, summed before the change and from it on."""
    out = [0, 0]
    for j, n in at:
        out[j >= plan.CHANGE] += n
    return out[0], out[1]


def measured(c: Cell, k: int, arm: str, got: loop.Run, seconds: float = 0.0) -> Measured:
    truth, had, there = material.scored(c), _right(c), material.touched(c)
    end = material.agreed(got.final.by_queue, truth)
    then = material.agreed(got.stood[0].by_queue, truth)
    masks = (end, then, end & ~had, had & ~end, end & ~had & there, had & ~end & there)
    real = material.real(c)
    return Measured(
        c, k, arm, Side(*map(M.traffic().of, masks)), Side(*(m.bit_count() for m in masks)),
        halves((s.arrival, 1) for s in got.steps),
        halves((s.arrival, s.did == "edit") for s in got.steps),
        halves((s.arrival, s.refused) for s in got.steps),
        halves((s.arrival, s.decided is None) for s in got.steps),
        halves((j, a == b) for j, (a, b) in enumerate(zip(got.served, real))),
        len(got.rules), M.sha(M.written(got.rules)), round(seconds, 3))


# ---------------------------------------------------------------------------
# Many runs, side by side (§5, rule 3)
# ---------------------------------------------------------------------------

Done = dict[Run_of, Measured]


def one(job: Run_of) -> tuple[Measured, list[str]]:
    """A run, what is read of it, and what it breaks."""
    t0 = time.process_time()
    got = play(*job)
    seconds = time.process_time() - t0
    return measured(*job, got, seconds), faults(*job, got)


def pair_faults(done: Done) -> list[str]:
    """On a right base nothing is heard before the change, so `forgets` has
    nothing to forget and ends with `told`'s list."""
    return [f"{c.what} {c.who} {c.start} {c.x} draw {k}: forgets ends otherwise than told"
            for (c, k, arm), m in done.items() if arm == "forgets" and c.start == "right"
            and (c, k, "told") in done and m.list_sha != done[c, k, "told"].list_sha]


def drawn_of(who: material.Who) -> tuple[material.Who, material.Drawn]:
    return who, material.drawn(who)


def ready(whos: Sequence[material.Who]) -> None:
    """Draws the policies' changes side by side, and builds what every worker
    reads, before the workers that play the runs are forked."""
    M.points(), M.traffic(), M.arrivals()
    todo = [w for w in whos if w not in material._DRAWN]
    if todo:
        with pool() as workers:
            material.known(workers.map(drawn_of, todo, chunksize=1))
    for w in whos:
        material.base(w)


def weight(job: Run_of) -> int:
    """The longest first, so that no worker ends alone with one of them."""
    c, _, arm = job
    return 2 * (arm in ("table", "no_memory")) + (c.start == "right")
