"""
THE ARMS of `PLAN_NESTED.md` §3: the chosen arm and the drawn arms.

This module is handed a builder, a pool, a kind of question and a reviewer, and
nothing else. **A reviewer** is a function from a point to a queue. It names no
source of the answers, and `NE-g2` reads its names and its string literals.

**A question** at ticket `T` is of either kind:
- a label, answered with the reviewer's queue at `T`;
- a yes or no about `X`, the queue keep decides at `T`, answered *yes* when the
  reviewer's queue at `T` is `X`.

**The chosen arm**, at each step:
1. **It builds** the configuration from its answers so far, keeping each
   unit's reach.
2. **It takes a unit.** A cell is askable if it is not yet asked and has a
   ticket in the pool. Among the units whose reach holds an askable cell, it
   takes the one with the fewest answered cells in its reach. Ties go to the
   largest reach, then to the earliest in the units' order.
3. **It asks** at that unit's heaviest askable cell, ties to the
   lowest-numbered: in the arrivals' pool the cell's first arriving ticket, and
   in the space's pool its lowest point.
4. **It stops** when no unit's reach holds an askable cell, and is read where it
   stopped.

**A drawn arm** asks the pool's tickets in the order of one seeded shuffle, and
its configuration at budget `k` is the builder's on its first `k` answers. A
draw may ask a cell twice, and its weight is then shared.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Callable, Sequence

from harness.domain import ACTIONS

from . import plan
from .build import EMPTY, Builder, Built, tally
from .material import NONE, Pool

Reviewer = Callable[[int], str]


@dataclass(frozen=True)
class Asked:
    ticket: int                    # the point asked
    cell: int
    about: str | None              # a yes or no: the queue keep decides there
    answer: str                    # a queue, or "yes" or "no"


@dataclass
class Arm:
    pool: str
    kind: str
    asked: list[Asked]
    aside: dict[int, frozenset[int]]               # each budget's units set aside
    stopped: int | None = None                     # the answers when it stopped short
    picks: list[int] = field(default_factory=list)  # the unit each chosen question was for


# ---------------------------------------------------------------------------
# A question
# ---------------------------------------------------------------------------

def keep_queue(b: Builder, cell: int) -> str:
    x = b.decisions(EMPTY)[cell]
    if x == NONE:
        raise ValueError(f"keep decides nothing at cell {cell}")
    return ACTIONS[x]


def question(b: Builder, kind: str, ticket: int, reviewer: Reviewer) -> Asked:
    cell = b.m.cell_of[ticket]
    said = reviewer(ticket)
    if said not in ACTIONS:
        raise ValueError(f"a reviewer names one of the eight queues, not {said!r}")
    if kind == "label":
        return Asked(ticket=ticket, cell=cell, about=None, answer=said)
    if kind == "yes_no":
        x = keep_queue(b, cell)
        return Asked(ticket=ticket, cell=cell, about=x, answer="yes" if said == x else "no")
    raise ValueError(f"no such kind of question: {kind!r}")


# ---------------------------------------------------------------------------
# The chosen arm
# ---------------------------------------------------------------------------

def choose(b: Builder, built: Built, pool: Pool, asked_cells: set[int]
           ) -> tuple[int, int] | None:
    """The unit to ask about and the cell to ask at, or None to stop."""
    best = None
    for st in built.steps:
        if not st.reach:
            continue
        askable = [c for c in st.reach if c not in asked_cells and c in pool.ticket_of]
        if not askable:
            continue
        key = (len(asked_cells.intersection(st.reach)), -st.points, st.unit)
        if best is None or key < best[0]:
            best = (key, st.unit, askable)
    if best is None:
        return None
    _, unit, askable = best
    weight = b.weight
    return unit, min(askable, key=lambda c: (-weight[c], c))


def chosen(b: Builder, pool: Pool, kind: str, reviewer: Reviewer,
           budgets: Sequence[int] = plan.BUDGETS) -> Arm:
    top = max(budgets)
    asked: list[Asked] = []
    picks: list[int] = []
    cells: set[int] = set()
    aside: dict[int, frozenset[int]] = {}
    built = b.build(tally(asked))
    stopped = None
    while len(asked) < top:
        pick = choose(b, built, pool, cells)
        if pick is None:
            stopped = len(asked)
            break
        unit, cell = pick
        asked.append(question(b, kind, pool.ticket_of[cell], reviewer))
        picks.append(unit)
        cells.add(cell)
        built = b.build(tally(asked))
        if len(asked) in budgets:
            aside[len(asked)] = built.aside
    for k in budgets:
        aside.setdefault(k, built.aside)
    return Arm(pool=pool.name, kind=kind, asked=asked, aside=aside, stopped=stopped,
               picks=picks)


# ---------------------------------------------------------------------------
# The drawn arms
# ---------------------------------------------------------------------------

def sequence(pool: Pool, kind: str, d: int) -> list[int]:
    """Draw `d`'s order of the pool's tickets."""
    tickets = list(pool.tickets)
    random.Random(plan.DRAW_SEED + plan.DRAW_OFFSET[(pool.name, kind)] + d).shuffle(tickets)
    return tickets


def drawn(b: Builder, pool: Pool, kind: str, reviewer: Reviewer, d: int,
          budgets: Sequence[int] = plan.BUDGETS) -> Arm:
    seq = sequence(pool, kind, d)[:max(budgets)]
    asked = [question(b, kind, t, reviewer) for t in seq]
    aside = {k: b.build(tally(asked[:k])).aside for k in budgets}
    return Arm(pool=pool.name, kind=kind, asked=asked, aside=aside)


def random_units(n_units: int, k: int, d: int) -> frozenset[int]:
    """`NE-g`'s draw `d`: `k` units set aside at random, from every unit."""
    rng = random.Random(plan.DRAW_SEED + plan.RANDOM_UNITS_OFFSET + d)
    return frozenset(rng.sample(range(n_units), k))


# ---------------------------------------------------------------------------
# The replay of what was asked
# ---------------------------------------------------------------------------

def replay(b: Builder, pool: Pool, arm: Arm, is_chosen: bool) -> list[str]:
    """Every question askable when it was asked, each budget's configuration
    the builder's on its first answers, and a yes or no about keep's queue."""
    problems: list[str] = []
    in_pool = set(pool.tickets)
    cells: set[int] = set()
    for k, a in enumerate(arm.asked):
        if a.ticket not in in_pool:
            problems.append(f"question {k}: ticket {a.ticket} is not in the pool")
            continue
        if b.m.cell_of[a.ticket] != a.cell:
            problems.append(f"question {k}: cell {a.cell} is not its ticket's")
        if arm.kind == "yes_no" and a.about != keep_queue(b, a.cell):
            problems.append(f"question {k}: a yes or no not about keep's queue")
        if arm.kind == "label" and a.about is not None:
            problems.append(f"question {k}: a label asked about a queue")
        if is_chosen:
            pick = choose(b, b.build(tally(arm.asked[:k])), pool, cells)
            if pick is None or pick[1] != a.cell or pool.ticket_of[a.cell] != a.ticket:
                problems.append(f"question {k}: not the chosen arm's question")
            elif arm.picks and arm.picks[k] != pick[0]:
                problems.append(f"question {k}: asked for another unit")
            cells.add(a.cell)
    for k, s in arm.aside.items():
        if s != b.build(tally(arm.asked[:k])).aside:
            problems.append(f"budget {k}: not the builder's configuration on its answers")
    if is_chosen and arm.stopped is not None:
        if choose(b, b.build(tally(arm.asked)), pool, cells) is not None:
            problems.append("the arm stopped with a question left")
    return problems
