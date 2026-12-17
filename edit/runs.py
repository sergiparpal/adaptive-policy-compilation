"""
One run: a base under one of the three draws, heard by one arm, and what is read
of it (`PLAN_EDIT.md` §3, §8). `edit/gates.py` runs these on the hidden policy's
copies, and the stage on every base.

**Where a run starts** is a policy's base, `(who, level)`, or a recorded compile,
`(its id, None)`. What an arm hears is built here from the policy's labels and
handed to `edit/editor.py`, which sees nothing else of the truth.

**What is read of a run** is exact: every weight of traffic is an integer over
`Traffic.total`, and every share over the space a count of its points.
"""

from __future__ import annotations

import os
import time
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from multiprocessing import get_context
from typing import Any, Iterable, NamedTuple

from harness.domain import ACTIONS
from rung2.engine2 import PriorityEngine
from students.rules import regions

from . import editor, material, plan
from .editor import PARTS, Run
from .lists import Decided, Rules, installed
from .material import Base, Level, Policy

# The stage reads `table` under the reviewers who err too (§8). Neither is an arm
# of §0, and neither enters a digest.
TABLE_ERRS = {"table_" + name: err for name, err in plan.ERRS.items()}
EVERY_ARM = (*plan.ARMS, *TABLE_ERRS)
EDITS_LISTED = 8                   # an edit widens eight attributes at most

# The arms whose noticed tickets must all end decided as their notices say: a
# queue is named, and either the edit remembers it or a row holds it.
SETTLES = ("told", "priorities", "no_keep", "errs_100", "errs_20", "table", *TABLE_ERRS)


# ---------------------------------------------------------------------------
# Where a run starts
# ---------------------------------------------------------------------------

class Start(NamedTuple):
    """A list before any notice, and what it has wrong."""
    rules: Rules
    policy: Policy
    base: Base | None              # None for a recorded compile
    decided: Decided
    agreed: int                    # the points it decides as the policy does
    lost: tuple[int, int, int]     # the others: no rule, the right queue absent, or beaten


@lru_cache(maxsize=32)
def start(who: int | str, level: Level | None) -> Start:
    p = material.policy_of(who)
    b = None if level is None else material.base(who, level)
    rules = material.compile_rules(who) if b is None else b.rules
    d = material.points().decide(rules)
    return Start(rules, p, b, d, material.agreed(d, p), material.lost(rules, d, p))


def hears(who: int | str, level: Level | None, k: int, arm: str) -> editor.Channel:
    """The arm's channel: the policy's queue at every arrival, or what a reviewer
    who errs holds there."""
    says = material.labels(material.policy_of(who))
    err = plan.ERRS.get(arm) or TABLE_ERRS.get(arm)
    if err:
        says = material.beliefs(says, material.reviewer_seed(who, level, k, err), err)
    return material.channel(says, k)


def play(who: int | str, level: Level | None, k: int, arm: str) -> Run:
    s, channel, pts = start(who, level), hears(who, level, k, arm), material.points()
    if arm == "undo":
        return editor.undo(pts, s.base, channel)
    if arm == "table" or arm in TABLE_ERRS:
        return editor.table(pts, s.rules, channel)
    return editor.run(pts, s.rules, channel, PARTS[arm])


# ---------------------------------------------------------------------------
# What must hold of a run (ED-g3)
# ---------------------------------------------------------------------------

def read_engine(engine: PriorityEngine) -> tuple[tuple[int, ...], int, int]:
    """What an engine decides at every point: where each queue is named, where
    several are left, and where no rule matches."""
    named = regions(engine)
    matched = decided = 0
    for m in engine.ext.values():
        matched |= m
    for m in named.values():
        decided |= m
    return (tuple(named.get(q, 0) for q in ACTIONS), matched & ~decided,
            engine.space.full & ~matched)


def in_engine(rules: Rules) -> tuple[tuple[int, ...], int, int]:
    """The same of a list, installed in a fresh rung 2 engine."""
    got = installed(rules, material.points().space)
    if got.rejected:
        raise RuntimeError(f"the engine rejected {len(got.rejected)} rules: {got.rejected[:2]}")
    return read_engine(got.engine)


def faults(who: int | str, level: Level | None, k: int, arm: str, run: Run) -> list[str]:
    """What this run breaks of what must hold, if anything."""
    s, pts, f = start(who, level), material.points(), run.final
    out = []
    if in_engine(run.rules) != (f.by_queue, f.conflict, f.unmatched):
        out.append("a fresh engine decides its final list otherwise")
    if arm in SETTLES:
        says = hears(who, level, k, arm).says
        wrong = sum(1 for x in run.steps
                    if editor.queue_at(f, pts.mask(material.arrivals()[x.arrival]))
                    != says[x.arrival])
        if wrong:
            out.append(f"{wrong} noticed tickets end decided otherwise than their notice says")
    if arm == "table" and s.agreed & ~material.agreed(f, s.policy):
        out.append("table broke something")
    return [f"{who} {level} draw {k} {arm}: {p}" for p in out]


# ---------------------------------------------------------------------------
# What is read of a run
# ---------------------------------------------------------------------------

class Measured(NamedTuple):
    who: int | str
    level: Level | None
    k: int
    arm: str
    traffic: int                   # decided right at the end, over Traffic.total
    points: int                    # the same, over the space
    repaired: int                  # wrong at first and right at the end, by traffic
    broke: int                     # right at first and wrong at the end
    unnoticed: int                 # the part of `broke` at tickets no notice ever touched
    by_error: tuple[int, int, int]     # `repaired`, by what had been wrong
    notices: int
    false: int                     # of them, at tickets decided right
    undecided: int                 # of them, at tickets the list left undecided
    edits: tuple[int, ...]         # by how many attributes they widened, 0 to 8
    rows: int
    nothing: int
    tried: int
    idle: int
    moved: int
    served: int                    # arrivals routed right, as they came
    rules: int
    seconds: float

    @property
    def base(self) -> tuple[int | str, Level | None]:
        return self.who, self.level


def measured(who: int | str, level: Level | None, k: int, arm: str, run: Run,
             seconds: float = 0.0) -> Measured:
    s, pts, t = start(who, level), material.points(), material.traffic()
    labels, arrivals = material.labels(s.policy), material.arrivals()
    end = material.agreed(run.final, s.policy)
    broke = s.agreed & ~end
    noticed = 0
    for x in run.steps:
        noticed |= pts.mask(arrivals[x.arrival])
    widened = Counter(x.widened for x in run.steps if x.did == "edit")
    did = Counter(x.did for x in run.steps)
    return Measured(
        who, level, k, arm, t.of(end), end.bit_count(), t.of(end & ~s.agreed), t.of(broke),
        t.of(broke & ~noticed), tuple(t.of(end & m) for m in s.lost), len(run.steps),
        sum(1 for x in run.steps if x.decided == labels[x.arrival]),
        sum(1 for x in run.steps if x.decided is None),
        tuple(widened[n] for n in range(EDITS_LISTED + 1)), did["row"], did["nothing"],
        sum(x.tried for x in run.steps), sum(x.idle for x in run.steps),
        sum(x.moved for x in run.steps),
        sum(1 for got, q in zip(run.served, labels) if got == q), len(run.rules),
        round(seconds, 3))


# ---------------------------------------------------------------------------
# Many runs, side by side (§5, rule 3)
# ---------------------------------------------------------------------------

WORKERS = max(1, (os.cpu_count() or 1) - 3)
Run_of = tuple[int | str, Level | None, int, str]      # where it starts, its draw and its arm


def one(job: Run_of) -> tuple[Measured, list[str]]:
    """A run, what is read of it, and what it breaks."""
    t0 = time.process_time()
    run = play(*job)
    seconds = time.process_time() - t0
    return measured(*job, run, seconds), faults(*job, run)


def warm(who: Iterable[int | str] = ()) -> None:
    """Builds, before the workers are forked, what they all read."""
    material.points(), material.traffic(), material.arrivals()
    for w in who:
        material.labels(material.policy_of(w))


def pool() -> Any:
    return get_context("fork").Pool(WORKERS)


def weight(job: Run_of) -> int:
    """The longest first, so that no worker ends alone with one of them."""
    slow = {"only_wrong": 0, "errs_20": 1, "errs_100": 2}
    return 4 * slow.get(job[3], 3) + (0 if job[1] in (None, *plan.MANY) else 1)


def share(x: int) -> F:
    return F(x, material.traffic().total)
