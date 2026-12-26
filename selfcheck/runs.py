"""
One run: a base under one of the three draws, heard by one arm, and what is read
of it (`PLAN_SELFCHECK.md` §3, §8). `gates.py` runs these on the rehearsal's
bases, and the stage on the new ones.

**A run is a function of its four names**: where it starts, at what level, under
which draw, and which arm. The two coins need to know how often `checked` acted
from the same start under the same draw, so a coin's run plays `checked` first.

**`told` is `edit/editor.py`'s, and is played twice.** Beside it runs this
package's loop with the check off, which has to end with the same run. That holds
the one to the other at every base, and says what `told` had broken by each
quarter of the arrivals, which `edit/` does not keep. `told_20`, the slowest arm
of all, is played once.

**What is read of a run is exact**, as in `edit/runs.py`: every weight of traffic
is an integer over `Traffic.total`, and every share of the space a count of its
points.
"""

from __future__ import annotations

import time
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from typing import Any, Iterable, NamedTuple

from edit import editor
from edit import material as M
from edit import runs as ER
from edit.lists import queue_at

from . import check, material, plan
from .check import Coin, Counts, Price
from .material import Base_of, Level, Who

MARKS = tuple(plan.QUARTER * n for n in (1, 2, 3, 4))
CHECK = Price(plan.AT_DECIDED, plan.AT_UNDECIDED)
PRICES = {arm: CHECK for arm in ("checked", "checked_100", "checked_20")} | {
    arm: Price(w, plan.AT_UNDECIDED) for arm, w in plan.OTHER_WEIGHTS.items()}
COINS = ("coin", "coin_each")
TWICE = ("told", "told_100")       # played by this loop too, with the check off

pool, WORKERS, in_engine = ER.pool, ER.WORKERS, ER.in_engine


# ---------------------------------------------------------------------------
# The arms
# ---------------------------------------------------------------------------

class Played(NamedTuple):
    run: editor.Run
    counts: Counts | None = None       # of an arm that has a check or a coin
    stood: tuple[Any, ...] = ()        # what the list decided at the end of each quarter
    p: F | None = None                 # the coin's
    twice: bool = True                 # `told` ended as this loop does with the check off


@lru_cache(maxsize=4)
def acted(who: Who, level: Level, k: int) -> tuple[F, F]:
    """How often `checked` did what each coin does there: the share of its notices
    at which it edited, and of its counted placements it refused."""
    got = play(who, level, k, "checked")
    edits, notices = sum(s.did == "edit" for s in got.run.steps), len(got.run.steps)
    c = got.counts
    return (F(edits, notices) if notices else F(0),
            F(c.refused, c.counted) if c.counted else F(0))


def play(who: Who, level: Level, k: int, arm: str) -> Played:
    rules = material.start(who, level).rules
    channel, pts = material.hears(who, level, k, plan.ERRS.get(arm)), M.points()
    if arm.startswith("table"):
        return Played(editor.table(pts, rules, channel))
    if arm.startswith("told"):
        got = editor.run(pts, rules, channel, editor.PARTS["told"])
        if arm not in TWICE:
            return Played(got)
        off = check.run(pts, rules, channel, marks=MARKS)
        return Played(got, None, off.stood, None, same(got, off.run))
    coin = p = None
    if arm in COINS:
        p = acted(who, level, k)[COINS.index(arm)]
        coin = Coin(material.coin_seed(who, level, k), p, arm == "coin_each")
    got = check.run(pts, rules, channel, PRICES.get(arm), coin, MARKS)
    return Played(got.run, got.counts, got.stood, p)


def same(a: editor.Run, b: editor.Run) -> bool:
    """The same list, rule by rule, after the same notices, and the same decision
    at every arrival and every point."""
    return a.rules == b.rules and a.served == b.served and a.steps == b.steps \
        and a.final[:3] == b.final[:3]


# ---------------------------------------------------------------------------
# What must hold of a run (SC-g3)
# ---------------------------------------------------------------------------

def faults(who: Who, level: Level, k: int, arm: str, got: Played) -> list[str]:
    """What this run breaks of what must hold, if anything."""
    s, pts, f = material.start(who, level), M.points(), got.run.final
    out = []
    if in_engine(got.run.rules) != (f.by_queue, f.conflict, f.unmatched):
        out.append("a fresh engine decides its final list otherwise")
    says = material.hears(who, level, k, plan.ERRS.get(arm)).says
    wrong = sum(queue_at(f, pts.mask(M.arrivals()[x.arrival])) != says[x.arrival]
                for x in got.run.steps)
    if wrong:
        out.append(f"{wrong} noticed tickets end decided otherwise than their notice says")
    if arm == "table" and s.agreed & ~M.agreed(f, s.policy):
        out.append("table broke something")
    if not got.twice:
        out.append("with the check off this loop ends otherwise than edit/editor.py")
    return [f"{who} {level} draw {k} {arm}: {p}" for p in out]


# ---------------------------------------------------------------------------
# What is read of a run
# ---------------------------------------------------------------------------

class Measured(NamedTuple):
    who: Who
    level: Level
    k: int
    arm: str
    traffic: int                   # decided right at the end, over Traffic.total
    points: int                    # the same, over the space
    repaired: int                  # wrong at first and right at the end, by traffic
    broke: int                     # right at first and wrong at the end
    unnoticed: int                 # the part of `broke` at tickets no notice ever touched
    unseen: int                    # and at tickets that never arrive, which no log holds
    by_error: tuple[int, int, int]     # `repaired`, by what had been wrong
    notices: int
    false: int                     # of them, at tickets decided right
    undecided: int                 # of them, at tickets the list left undecided
    edits: tuple[int, ...]         # by how many attributes they widened, 0 to 8
    rows: int
    tried: int
    idle: int
    moved: int
    served: int                    # arrivals routed right, as they came
    rules: int
    counts: Counts | None          # what the check, or the coin, did
    p: F | None                    # the coin's
    standing: tuple[int, ...]      # what stood broken at the end of each quarter
    seconds: float                 # a coin's hold its `checked` too, and `told`'s its second play

    @property
    def base(self) -> Base_of:
        return self.who, self.level


@lru_cache(maxsize=1)
def arrived() -> int:
    """The points some arrival brings."""
    out = 0
    for t in set(M.arrivals()):
        out |= M.points().mask(t)
    return out


def measured(who: Who, level: Level, k: int, arm: str, got: Played,
             seconds: float = 0.0) -> Measured:
    s, pts, t, run = material.start(who, level), M.points(), M.traffic(), got.run
    says = material.labels(who, level)
    end = M.agreed(run.final, s.policy)
    broke = s.agreed & ~end
    noticed = 0
    for x in run.steps:
        noticed |= pts.mask(M.arrivals()[x.arrival])
    widened = Counter(x.widened for x in run.steps if x.did == "edit")
    return Measured(
        who, level, k, arm, t.of(end), end.bit_count(), t.of(end & ~s.agreed), t.of(broke),
        t.of(broke & ~noticed), t.of(broke & ~arrived()), tuple(t.of(end & m) for m in s.lost),
        len(run.steps), sum(x.decided == says[x.arrival] for x in run.steps),
        sum(x.decided is None for x in run.steps),
        tuple(widened[n] for n in range(ER.EDITS_LISTED + 1)),
        sum(x.did == "row" for x in run.steps), sum(x.tried for x in run.steps),
        sum(x.idle for x in run.steps), sum(x.moved for x in run.steps),
        sum(a == b for a, b in zip(run.served, says)), len(run.rules), got.counts, got.p,
        tuple(t.of(s.agreed & ~M.agreed(d, s.policy)) for d in got.stood), round(seconds, 3))


# ---------------------------------------------------------------------------
# Many runs, side by side (§5, rule 3)
# ---------------------------------------------------------------------------

Run_of = tuple[Who, Level, int, str]   # where it starts, its draw and its arm


def one(job: Run_of) -> tuple[Measured, list[str]]:
    """A run, what is read of it, and what it breaks."""
    t0 = time.process_time()
    got = play(*job)
    seconds = time.process_time() - t0
    return measured(*job, got, seconds), faults(*job, got)


def warm(bases: Iterable[Base_of] = ()) -> None:
    """Builds, before the workers are forked, what they all read."""
    M.points(), M.traffic(), M.arrivals(), arrived()
    for b in bases:
        material.labels(*b)


def weight(job: Run_of) -> int:
    """The longest first, so that no worker ends alone with one of them."""
    slow = {"told_20": 0, "checked_20": 1, "told_100": 2, "coin_each": 3, "told": 4}
    return 2 * slow.get(job[3], 5) + (job[1] not in (None, *plan.MANY))
