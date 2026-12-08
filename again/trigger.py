"""
THE TRIGGER AND THE ARMS of `PLAN_AGAIN.md` §3: repeat and spread, beside plain.

This module is handed a builder, a pool, a kind of question and a reviewer, and
nothing else. **A reviewer** is a function from a point to a queue, as
`nested/select.py` takes one. The module names no source of the answers, and
`AG-g2` reads its names and its string literals.

**Plain** is `nested.select.chosen`, called, and never runs the trigger.

**The trigger**, after each answer of repeat or spread:
1. **It reads the configuration** the builder builds from the answers so far.
2. **It tries the units**, most points in their reach first, ties in the
   builder's order. It passes over a unit that has drawn `EXTRA` trigger
   answers, and one whose reach holds fewer than `MIN_ANSWERED` answered cells.
3. **A unit hangs on an answered cell** of its reach when some answer there,
   changed to another score it could take, would turn the unit's evidence
   across zero.
   - The two sides are the builder's own, read with the units set aside before
     the unit.
   - A change moves the evidence by the cell's weight times the change in score,
     over the cell's count of answers.
   - A label could take −1 where the kept side decides a queue, +1 where the
     set-aside side does, and 0. A yes or no could take the other word's score.
4. **It acts for the first unit that hangs and can be asked.**
   - **Repeat** asks the heaviest cell the unit hangs on, ties to the lowest,
     that still holds an arriving ticket not yet asked, at the first such ticket
     in the pool's order.
   - **Spread** asks the unit's heaviest askable cell, ties to the lowest, at its
     first arriving ticket.

   The unit draws a trigger answer. If the arm cannot ask for it, the next unit
   is tried.
5. **Where no unit acts**, the arm asks what `nested.select.choose` asks, and it
   stops when that asks nothing. A trigger answer counts toward the budget.

**A reviewer by cell** (§2.7) is handed the beliefs of the reviewer it is drawn
from. At every point of a cell that holds an arriving ticket it holds the belief
at the cell's first arriving ticket, so it answers a cell's tickets alike.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Sequence

from nested.build import EMPTY, Builder, Built, Tally, queue, tally
from nested.material import Material, Pool
from nested.select import Arm, Asked, Reviewer, choose, keep_queue, question

from . import plan


@dataclass
class Walk(Arm):
    """An arm of repeat or spread: `nested/select.py`'s arm, each answer marked
    where the trigger asked it, and the configuration after each answer."""
    arm: str = ""
    trigger: list[bool] = field(default_factory=list)
    after: list[frozenset[int]] = field(default_factory=list)


# ---------------------------------------------------------------------------
# The pool's tickets, cell by cell
# ---------------------------------------------------------------------------

def tickets_of(m: Material, pool: Pool) -> dict[int, list[int]]:
    """Each cell's tickets in the pool, in the pool's order."""
    out: dict[int, list[int]] = {}
    for p in pool.tickets:
        out.setdefault(m.cell_of[p], []).append(p)
    return out


def new_cells(asked: Sequence[Asked]) -> list[int]:
    """After each answer, how many distinct cells the answers so far have asked."""
    seen: set[int] = set()
    out = []
    for a in asked:
        seen.add(a.cell)
        out.append(len(seen))
    return out


def at_new_cells(asked: Sequence[Asked], n: int) -> int:
    """How many answers an arm had given once it had asked `n` distinct cells:
    through the answer that asked the `n`-th, or all of them if it never did."""
    seen: set[int] = set()
    for k, a in enumerate(asked):
        if a.cell not in seen:
            seen.add(a.cell)
            if len(seen) == n:
                return k + 1
    return len(asked)


# ---------------------------------------------------------------------------
# When a unit hangs
# ---------------------------------------------------------------------------

def befores(built: Built) -> list[frozenset[int]]:
    """For each unit, the units the builder set aside before it."""
    out: list[frozenset[int]] = []
    S = EMPTY
    for st in built.steps:
        out.append(S)
        if st.set_aside:
            S = S | {st.unit}
    return out


def answer_scores(kind: str, t: Tally, c: int, qa: str | None, qb: str | None
                  ) -> list[tuple[int, tuple[int, ...]]]:
    """Each answer held at cell `c`, once a distinct answer: its score, and the
    other scores one change of it could give. `qa` is the kept side's queue at
    the cell, `qb` the set-aside side's, as `nested/build.py` scores them."""
    out: list[tuple[int, tuple[int, ...]]] = []
    if kind == "label":
        could = {0}
        if qa is not None:
            could.add(-1)
        if qb is not None:
            could.add(1)
        for q in t.named.get(c) or ():
            s = int(q == qb) - int(q == qa)
            out.append((s, tuple(sorted(could - {s}))))
        return out
    if kind == "yes_no":
        for x in t.named.get(c) or ():          # a yes about x
            out.append((int(x == qb) - int(x == qa), (int(x == qa) - int(x == qb),)))
        for x in t.ruled_out.get(c) or ():      # a no about x
            out.append((int(x == qa) - int(x == qb), (int(x == qb) - int(x == qa),)))
        return out
    raise ValueError(f"no such kind of question: {kind!r}")


def hangs(kind: str, b: Builder, built: Built, before: Sequence[frozenset[int]], u: int,
          t: Tally) -> list[int]:
    """The answered cells of unit `u`'s reach it hangs on, in the reach's order:
    none while fewer than `MIN_ANSWERED` of the reach's cells hold an answer."""
    st = built.steps[u]
    hits = [c for c in st.reach if t.answered.get(c)]
    if len(hits) < plan.MIN_ANSWERED:
        return []
    a, z = b.decisions(before[u]), b.with_unit(before[u], u)
    e = st.evidence
    side = e > plan.SET_ASIDE_ABOVE
    out = []
    for c in hits:
        w, n = b.weight[c], t.answered[c]
        if any((e + Fraction(w * (s2 - s), n) > plan.SET_ASIDE_ABOVE) != side
               for s, others in answer_scores(kind, t, c, queue(a[c]), queue(z[c]))
               for s2 in others):
            out.append(c)
    return out


def try_order(built: Built) -> list[int]:
    """The units as the trigger tries them: most points in the reach first, ties
    in the builder's order."""
    return sorted(range(len(built.steps)), key=lambda v: (-built.steps[v].points, v))


# ---------------------------------------------------------------------------
# The trigger
# ---------------------------------------------------------------------------

def act(arm: str, kind: str, b: Builder, pool: Pool, built: Built, t: Tally,
        cells: set[int], asked_tickets: set[int], drawn: Counter,
        tickets: dict[int, list[int]]) -> tuple[int, int] | None:
    """The unit the trigger acts for and the ticket it asks, or None."""
    if arm not in plan.TRIGGERED:
        raise ValueError(f"no trigger runs in arm {arm!r}")
    before = befores(built)
    for u in try_order(built):
        if drawn[u] >= plan.EXTRA:
            continue
        hung = hangs(kind, b, built, before, u, t)
        if not hung:
            continue
        if arm == "repeat":
            for c in sorted(hung, key=lambda x: (-b.weight[x], x)):
                left = [p for p in tickets.get(c, ()) if p not in asked_tickets]
                if left:
                    return u, left[0]
        else:
            askable = [c for c in built.steps[u].reach if c not in cells and c in pool.ticket_of]
            if askable:
                return u, pool.ticket_of[min(askable, key=lambda x: (-b.weight[x], x))]
    return None


# ---------------------------------------------------------------------------
# The arms repeat and spread
# ---------------------------------------------------------------------------

def walk(b: Builder, pool: Pool, kind: str, reviewer: Reviewer, arm: str,
         budgets: Sequence[int] = plan.BUDGETS) -> Walk:
    """Repeat or spread, asked of a reviewer to the largest budget or its stop."""
    if arm not in plan.TRIGGERED:
        raise ValueError(f"{arm!r} is no arm with a trigger; plain is nested.select.chosen")
    top = max(budgets)
    tickets = tickets_of(b.m, pool)
    asked: list[Asked] = []
    picks: list[int] = []
    flags: list[bool] = []
    after: list[frozenset[int]] = []
    asked_tickets: set[int] = set()
    cells: set[int] = set()
    drawn: Counter = Counter()
    aside: dict[int, frozenset[int]] = {}
    t = tally(asked)
    built = b.build(t)
    stopped = None
    while len(asked) < top:
        got = act(arm, kind, b, pool, built, t, cells, asked_tickets, drawn, tickets)
        if got is None:
            pick = choose(b, built, pool, cells)
            if pick is None:
                stopped = len(asked)
                break
            unit, cell = pick
            ticket, flag = pool.ticket_of[cell], False
        else:
            unit, ticket = got
            flag = True
            drawn[unit] += 1
        a = question(b, kind, ticket, reviewer)
        asked.append(a)
        picks.append(unit)
        flags.append(flag)
        asked_tickets.add(ticket)
        cells.add(a.cell)
        t = tally(asked)
        built = b.build(t)
        after.append(built.aside)
        if len(asked) in budgets:
            aside[len(asked)] = built.aside
    for k in budgets:
        aside.setdefault(k, built.aside)
    return Walk(pool=pool.name, kind=kind, asked=asked, aside=aside, stopped=stopped,
                picks=picks, arm=arm, trigger=flags, after=after)


def replay(b: Builder, pool: Pool, arm: Walk, reviewer: Reviewer | None = None) -> list[str]:
    """Every question the arm's own at its step, the trigger's where it acts and
    `nested.select.choose`'s where it does not; each answer the reviewer's, when
    one is handed; the configuration after each answer and at each budget the
    builder's; and a stop only where nothing is left to ask."""
    if arm.arm not in plan.TRIGGERED:
        return [f"{arm.arm!r} is no arm with a trigger"]
    n = len(arm.asked)
    if not len(arm.picks) == len(arm.trigger) == len(arm.after) == n:
        return ["its marks are not one an answer"]
    problems: list[str] = []
    m = b.m
    in_pool = set(pool.tickets)
    tickets = tickets_of(m, pool)
    cells: set[int] = set()
    asked_tickets: set[int] = set()
    drawn: Counter = Counter()
    t = tally([])
    built = b.build(t)
    for k, a in enumerate(arm.asked):
        if a.ticket not in in_pool:
            problems.append(f"question {k}: ticket {a.ticket} is not in the pool")
            break
        if m.cell_of[a.ticket] != a.cell:
            problems.append(f"question {k}: cell {a.cell} is not its ticket's")
        if arm.kind == "yes_no" and a.about != keep_queue(b, a.cell):
            problems.append(f"question {k}: a yes or no not about keep's queue")
        if arm.kind == "label" and a.about is not None:
            problems.append(f"question {k}: a label asked about a queue")
        got = act(arm.arm, arm.kind, b, pool, built, t, cells, asked_tickets, drawn, tickets)
        if got is None:
            pick = choose(b, built, pool, cells)
            want = None if pick is None else (pick[0], pool.ticket_of[pick[1]], False)
        else:
            want = (got[0], got[1], True)
        if want != (arm.picks[k], a.ticket, arm.trigger[k]):
            problems.append(f"question {k}: not the arm's question")
        if reviewer is not None and question(b, arm.kind, a.ticket, reviewer) != a:
            problems.append(f"question {k}: not the reviewer's answer")
        if arm.trigger[k]:
            drawn[arm.picks[k]] += 1
        cells.add(a.cell)
        asked_tickets.add(a.ticket)
        t = tally(arm.asked[:k + 1])
        built = b.build(t)
        if arm.after[k] != built.aside:
            problems.append(f"question {k}: not the builder's configuration after it")
    for k, s in arm.aside.items():
        if s != b.build(tally(arm.asked[:k])).aside:
            problems.append(f"budget {k}: not the builder's configuration on its answers")
    if arm.stopped is not None:
        if arm.stopped != n or act(arm.arm, arm.kind, b, pool, built, t, cells, asked_tickets,
                                   drawn, tickets) is not None \
                or choose(b, built, pool, cells) is not None:
            problems.append("the arm stopped with a question left")
    elif arm.aside and n < max(arm.aside):
        problems.append("the arm neither stopped nor reached its largest budget")
    return problems


# ---------------------------------------------------------------------------
# A reviewer by cell
# ---------------------------------------------------------------------------

def by_cell(beliefs: bytes, m: Material, pool: Pool) -> bytes:
    """§2.7's reviewer by cell, handed the beliefs of the reviewer it is drawn
    from: at every point of a cell that holds an arriving ticket, the belief at
    the cell's first; elsewhere the point's own, which no arm asks."""
    first = pool.ticket_of
    return bytes(beliefs[first[c]] if c in first else beliefs[x]
                 for x, c in enumerate(m.cell_of))
