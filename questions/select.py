"""
THE QUESTIONS AND THE ARMS — `PLAN_QUESTIONS.md` §2.3 to §2.7 and §3.

**What this module is handed, and nothing else:**
- **the board**: each cell's weight and, for each of its queues, the rankings
  that decide that queue there, as a bitset over the rankings' numbers
  (`candidates.Decisions.split`);
- **a pool**: its tickets' points, in the pool's order, and each one's cell.
  The arrivals' pool holds the corpus's distinct contested tickets in order of
  first arrival; the space's pool every contested point, by number;
- **a reviewer**: a function from a point's number to a queue, which the caller
  builds. The scorer builds it from the hidden policy, and the dry run from a
  stand-in ranking's decisions.

**No selection here reads anything but the answers.** `QU-g2` walks this
module's syntax tree to say that it names no source of the answers, in a name
or in a string literal.

THE SCORES. After each answer, every ranking that agrees gains the cell's
weight: a label agrees with the rankings that decide its queue at the cell, a
*yes* about `X` with those that decide `X`, and a *no* with the rest. The
scores are kept bit-sliced: plane `k` holds bit `k` of every ranking's score,
so an answer costs a few operations on bitsets and the top set is read off the
planes from the highest down.

THE CHOSEN ARM, at each step:
1. **the committee** is the top set; where no question it may ask splits it,
   the rankings of the next score down join it, and so on;
2. **a question's value** is its cell's weight times the committee members its
   least informative answer contradicts: for a yes or no about `X`, the fewer of
   the members that decide `X` and those that do not; for a label, the committee
   less the members that decide its most common queue;
3. **the most valuable is asked**, ties to the earliest ticket of the pool's
   order, then to `X` in `ACTIONS`' order;
4. **the arm stops** when no question it may ask has value above zero, even
   for the committee of every ranking.

**What it may ask**: a label at a ticket not yet asked; a yes or no at a ticket
with no *yes* yet, about a queue of its cell not yet asked there; and nothing
at a closed cell. **A cell closes** once one of its tickets has shown that its
queue is none the rankings decide there: a label naming a queue no ranking
decides at the cell, or a *no* at one ticket about every queue some ranking
decides there. Such answers agree with every ranking alike, or with none, so
they move no ranking against another; without the closure the arm would ask the
same cell again, ticket after ticket, since its value would not have moved
either.

THE DRAWN ARMS ask in the order of one seeded shuffle of the pool's tickets,
for labels, or of every pair of a ticket and a queue of its cell that some
ranking decides there, for yes or no, skipping a pair whose ticket already had
a *yes*. A pair about a queue no ranking decides would move no ranking against
another, whatever its answer, and the chosen arm never asks one either. A
draw's first `k` questions are the same at every larger budget.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Callable, Sequence

from harness.domain import ACTIONS

from . import plan

CODE = {q: i for i, q in enumerate(ACTIONS)}
Reviewer = Callable[[int], str]


# ---------------------------------------------------------------------------
# The scores, bit-sliced
# ---------------------------------------------------------------------------

class Scores:
    """Every ranking's score: plane `k` holds bit `k` of each."""

    def __init__(self, n: int) -> None:
        self.n = n
        self.everyone = (1 << n) - 1
        self.planes: list[int] = []

    def add(self, members: int, w: int) -> None:
        """`w` more for every ranking of `members`."""
        if w < 0:
            raise ValueError("a weight is never negative")
        k = 0
        while w:
            if w & 1:
                carry, j = members, k
                while carry:
                    while j >= len(self.planes):
                        self.planes.append(0)
                    p = self.planes[j]
                    self.planes[j] = p ^ carry
                    carry &= p
                    j += 1
            w >>= 1
            k += 1

    def top_of(self, among: int) -> int:
        """The rankings of `among` with its highest score."""
        cand = among
        for p in reversed(self.planes):
            hit = cand & p
            if hit:
                cand = hit
        return cand

    def top(self) -> int:
        return self.top_of(self.everyone)

    def score_of(self, i: int) -> int:
        return sum(((p >> i) & 1) << k for k, p in enumerate(self.planes))

    def values(self) -> list[int]:
        out = [0] * self.n
        for k, p in enumerate(self.planes):
            s = format(p, f"0{self.n}b")[::-1]
            j = s.find("1")
            while j != -1:
                out[j] += 1 << k
                j = s.find("1", j + 1)
        return out


def members(mask: int, n: int) -> list[int]:
    """The rankings' numbers a bitset holds, ascending."""
    s = format(mask, f"0{n}b")[::-1]
    out: list[int] = []
    j = s.find("1")
    while j != -1:
        out.append(j)
        j = s.find("1", j + 1)
    return out


# ---------------------------------------------------------------------------
# The board and the pools
# ---------------------------------------------------------------------------

@dataclass
class Board:
    n: int
    weight: list[int]
    split: list[tuple[tuple[str, int], ...]]

    @property
    def everyone(self) -> int:
        return (1 << self.n) - 1

    def queues(self, c: int) -> tuple[str, ...]:
        return tuple(q for q, _ in self.split[c])


@dataclass
class Pool:
    name: str
    points: list[int]              # each ticket's point, in the pool's order
    cell: list[int]                # each ticket's cell
    by_cell: dict[int, list[int]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if len(self.points) != len(self.cell):
            raise ValueError("every ticket needs its cell")
        by: dict[int, list[int]] = {}
        for t, c in enumerate(self.cell):
            by.setdefault(c, []).append(t)
        self.by_cell = by


@dataclass(frozen=True)
class Asked:
    ticket: int                    # its place in the pool's order
    point: int
    cell: int
    kind: str                      # "label" or "yes_no"
    about: str | None              # X, for a yes or no
    answer: str                    # the queue named, or "yes" or "no"


@dataclass
class Arm:
    asked: list[Asked]
    tops: dict[int, int]           # budget -> the top set after that many answers
    stopped: int | None            # the step at which a chosen arm found nothing to ask


def agreeing(board: Board, a: Asked) -> int:
    """The rankings an answer agrees with."""
    parts = dict(board.split[a.cell])
    if a.kind == "label":
        return parts.get(a.answer, 0)
    m = parts[a.about]
    return m if a.answer == "yes" else board.everyone & ~m


def decided_by_some(board: Board, c: int) -> set[str]:
    """The queues of a cell that some ranking decides there."""
    return {q for q, m in board.split[c] if m}


def closes(board: Board, a: Asked, about_at_ticket: set[str]) -> bool:
    """Whether an answer closes its cell to the chosen arm: a label naming a
    queue no ranking decides there, or a *no* that completes a *no* at its
    ticket about every queue some ranking decides there. Either way the
    ticket's answers agree with every ranking alike, or with none."""
    if a.kind == "label":
        return a.answer not in decided_by_some(board, a.cell)
    return a.answer == "no" and decided_by_some(board, a.cell) <= about_at_ticket


def asked_of(pool: Pool, t: int, kind: str, about: str | None, reviewer: Reviewer) -> Asked:
    p = pool.points[t]
    named = reviewer(p)
    if named not in CODE:
        raise ValueError(f"the reviewer named no queue at point {p}: {named!r}")
    answer = named if kind == "label" else ("yes" if named == about else "no")
    return Asked(ticket=t, point=p, cell=pool.cell[t], kind=kind, about=about, answer=answer)


def _snapshot(tops: dict[int, int], budgets: Sequence[int], k: int, scores: Scores) -> None:
    if k in budgets:
        tops[k] = scores.top()


def _finish(tops: dict[int, int], budgets: Sequence[int], scores: Scores) -> None:
    for k in budgets:
        tops.setdefault(k, scores.top())


# ---------------------------------------------------------------------------
# The chosen arm
# ---------------------------------------------------------------------------

class Open:
    """What the chosen arm may still ask, cell by cell."""

    def __init__(self, board: Board, pool: Pool, kind: str) -> None:
        if kind not in plan.KINDS:
            raise ValueError(f"no kind {kind!r}")
        self.board, self.pool, self.kind = board, pool, kind
        self.cells = sorted(pool.by_cell)
        self.closed: set[int] = set()
        self.next_label = {c: 0 for c in self.cells}
        self.next_yes_no: dict[tuple[int, str], int] = {}
        self.yes: set[int] = set()
        self.asked_at: dict[int, set[str]] = {}

    def label_ticket(self, c: int) -> int | None:
        ts = self.pool.by_cell[c]
        k = self.next_label[c]
        return ts[k] if k < len(ts) else None

    def yes_no_ticket(self, c: int, q: str) -> int | None:
        ts = self.pool.by_cell[c]
        k = self.next_yes_no.get((c, q), 0)
        while k < len(ts) and (ts[k] in self.yes or q in self.asked_at.get(ts[k], ())):
            k += 1
        self.next_yes_no[(c, q)] = k
        return ts[k] if k < len(ts) else None

    def best(self, committee: int) -> tuple[int, int, int, str | None] | None:
        """The most valuable question for this committee, with value above
        zero: `(value, ticket, cell, about)`."""
        n = committee.bit_count()
        best = None
        best_key = None
        for c in self.cells:
            if c in self.closed:
                continue
            w = self.board.weight[c]
            parts = self.board.split[c]
            if self.kind == "label":
                most = max((committee & m).bit_count() for _, m in parts)
                v = w * (n - most)
                if v <= 0:
                    continue
                t = self.label_ticket(c)
                if t is None:
                    continue
                key = (-v, t, -1)
                if best_key is None or key < best_key:
                    best_key, best = key, (v, t, c, None)
            else:
                for q, m in parts:
                    k = (committee & m).bit_count()
                    v = w * min(k, n - k)
                    if v <= 0:
                        continue
                    t = self.yes_no_ticket(c, q)
                    if t is None:
                        continue
                    key = (-v, t, CODE[q])
                    if best_key is None or key < best_key:
                        best_key, best = key, (v, t, c, q)
        return best

    def pick(self, scores: Scores) -> tuple[int, int, int, str | None] | None:
        committee = scores.top()
        while True:
            got = self.best(committee)
            if got is not None:
                return got
            if committee == scores.everyone:
                return None
            committee |= scores.top_of(scores.everyone & ~committee)

    def record(self, a: Asked) -> None:
        if a.kind == "label":
            self.next_label[a.cell] += 1
        else:
            self.asked_at.setdefault(a.ticket, set()).add(a.about)
            if a.answer == "yes":
                self.yes.add(a.ticket)
        if closes(self.board, a, self.asked_at.get(a.ticket, set())):
            self.closed.add(a.cell)


def chosen(board: Board, pool: Pool, kind: str, reviewer: Reviewer,
           budgets: Sequence[int] = plan.BUDGETS) -> Arm:
    scores = Scores(board.n)
    state = Open(board, pool, kind)
    asked: list[Asked] = []
    tops: dict[int, int] = {}
    stopped = None
    for step in range(max(budgets)):
        got = state.pick(scores)
        if got is None:
            stopped = step
            break
        _v, t, _c, about = got
        a = asked_of(pool, t, kind, about, reviewer)
        scores.add(agreeing(board, a), board.weight[a.cell])
        state.record(a)
        asked.append(a)
        _snapshot(tops, budgets, step + 1, scores)
    _finish(tops, budgets, scores)
    return Arm(asked=asked, tops=tops, stopped=stopped)


# ---------------------------------------------------------------------------
# The drawn arms
# ---------------------------------------------------------------------------

def seed_of(pool: str, kind: str, d: int) -> int:
    return plan.DRAW_SEED + plan.DRAW_OFFSET[(pool, kind)] + d


def sequence(board: Board, pool: Pool, kind: str, d: int) -> list[tuple[int, str | None]]:
    """Draw `d`'s one shuffle: of the tickets, or of every pair of a ticket and
    a queue of its cell that some ranking decides there, by the pool's order
    and then `ACTIONS`' order."""
    if kind == "label":
        seq: list[tuple[int, str | None]] = [(t, None) for t in range(len(pool.points))]
    else:
        seq = [(t, q) for t in range(len(pool.points))
               for q, m in board.split[pool.cell[t]] if m]
    random.Random(seed_of(pool.name, kind, d)).shuffle(seq)
    return seq


def drawn(board: Board, pool: Pool, kind: str, reviewer: Reviewer, d: int,
          budgets: Sequence[int] = plan.BUDGETS) -> Arm:
    scores = Scores(board.n)
    asked: list[Asked] = []
    tops: dict[int, int] = {}
    yes: set[int] = set()
    budget = max(budgets)
    for t, about in sequence(board, pool, kind, d):
        if len(asked) == budget:
            break
        if about is not None and t in yes:
            continue
        a = asked_of(pool, t, kind, about, reviewer)
        scores.add(agreeing(board, a), board.weight[a.cell])
        if a.answer == "yes":
            yes.add(t)
        asked.append(a)
        _snapshot(tops, budgets, len(asked), scores)
    _finish(tops, budgets, scores)
    return Arm(asked=asked, tops=tops, stopped=None)


def scored(board: Board, answers: Sequence[Asked]) -> Scores:
    """The scores after a list of answers, as the arms keep them."""
    scores = Scores(board.n)
    for a in answers:
        scores.add(agreeing(board, a), board.weight[a.cell])
    return scores


# ---------------------------------------------------------------------------
# What a list of questions was allowed to ask
# ---------------------------------------------------------------------------

def askable_throughout(board: Board, pool: Pool, kind: str, asked: Sequence[Asked],
                       chosen_arm: bool) -> list[str]:
    """Every rule of what may be asked, replayed: the problems found."""
    problems: list[str] = []
    labels: set[int] = set()
    yes: set[int] = set()
    at: dict[int, set[str]] = {}
    closed: set[int] = set()
    for k, a in enumerate(asked):
        queues = board.queues(a.cell)
        if a.kind != kind or pool.points[a.ticket] != a.point or pool.cell[a.ticket] != a.cell:
            problems.append(f"question {k} is not one of the pool's {kind} questions")
        if chosen_arm and a.cell in closed:
            problems.append(f"question {k} asks at a closed cell")
        if kind == "label":
            if a.ticket in labels:
                problems.append(f"question {k} asks a ticket twice")
            labels.add(a.ticket)
        else:
            if a.about not in queues:
                problems.append(f"question {k} asks about a queue not of its cell")
            elif a.about not in decided_by_some(board, a.cell):
                problems.append(f"question {k} asks about a queue no ranking decides there")
            if a.ticket in yes:
                problems.append(f"question {k} asks after a yes")
            if a.about in at.get(a.ticket, ()):
                problems.append(f"question {k} asks the same pair twice")
            at.setdefault(a.ticket, set()).add(a.about)
            if a.answer == "yes":
                yes.add(a.ticket)
        if closes(board, a, at.get(a.ticket, set())):
            closed.add(a.cell)
    return problems
