"""
THE CANDIDATES AND THE CELLS — `PLAN_QUESTIONS.md` §3.

**A base** is an L run's final base, the record `corrections.shape.inputs(tag)`
reads, rebuilt by `manual.instrument.final_engine`.

**Its cells are read without the truth.** `corrections.shape.instance` is
called with an empty truth, so it computes what the order depends on, the
undefeated rules at every contested point, and nothing the truth would add. A
contested point's signature is the set of rules undefeated there, and a cell is
the points of one signature. Cells are numbered by their lowest point.

**A point's number** is its index in the space's enumeration: case `i` is bit
`n - 1 - i` of every mask (`rung2/pair_benchmark.py`'s convention).

**A candidate** is a ranking of `corrections.hierarchy.rankings()`, numbered in
that order. Its order is `pulled(rules_of(engine), rank_of(ranking))`, and it
decides a cell with the queue of the first rule of its order in the signature.
That is the engine's decision at every point of the cell: an order that puts
every rule strictly inside another before it decides a point by its first
undefeated rule (`corrections/shape.py`'s `Instance`). `decisions` builds, for
every cell and every queue of it, the set of rankings that decide that queue
there, as a bitset over the rankings' numbers.

**The share** needs the truth, and nothing here reads it. The scorer hands
`decisions` the instance `corrections.shape.instance` builds with the truth,
and the share of a ranking is `instance.score(instance.searched(order))`, as
`corrections/hierarchy.py`'s `scores_of` computes it. `cell_rights` takes the
points' queues the scorer hands it, and `QU-g3` checks that the cells decide as
the orders do, ranking by ranking.
"""

from __future__ import annotations

from array import array
from dataclasses import dataclass
from typing import Any, Callable, Sequence

from corrections import hierarchy as H
from corrections import shape as S
from harness.domain import ACTIONS, ATTRIBUTES
from manual import instrument as MI
from rung2.engine2 import PriorityEngine, Space

CODE = {q: i for i, q in enumerate(ACTIONS)}


# ---------------------------------------------------------------------------
# Points
# ---------------------------------------------------------------------------

def points_of(mask: int, n: int) -> list[int]:
    """The numbers of the points a mask holds, ascending."""
    s = format(mask, f"0{n}b")
    out: list[int] = []
    j = s.find("1")
    while j != -1:
        out.append(j)
        j = s.find("1", j + 1)
    return out


def bit(p: int, n: int) -> int:
    """Point `p` as a mask."""
    return 1 << (n - 1 - p)


def point_of(case: Any, space: Space) -> int:
    """The number of the one point of the space a case is."""
    m = space.full
    for a in ATTRIBUTES:
        m &= space.mask[a][getattr(case, a)]
    if not m or m & (m - 1):
        raise ValueError(f"a case is not one point of the space: {case}")
    return space.n - m.bit_length()


# ---------------------------------------------------------------------------
# A base and its cells
# ---------------------------------------------------------------------------

@dataclass
class Cell:
    signature: tuple[str, ...]     # the rules undefeated at its points, by birth
    queues: tuple[str, ...]        # their queues, in ACTIONS' order
    points: list[int]              # its points' numbers, ascending

    @property
    def weight(self) -> int:
        return len(self.points)


@dataclass
class Base:
    tag: str
    engine: PriorityEngine
    rules: H.Rules
    n: int                         # the space's points
    contested: int                 # the contested points, as a mask
    searched: list[str]            # the rules undefeated at a contested point
    cells: list[Cell]
    cell_of: array                 # each point's cell, or -1 where it is not contested
    in_cells: dict[str, int]       # each searched rule's cells, as a bitset over the cells

    @property
    def action(self) -> dict[str, str]:
        return self.rules.action


def base_of(tag: str, engine: PriorityEngine, space: Space) -> Base:
    """A base's cells, read without the truth."""
    rs = H.rules_of(engine)
    blind = S.instance(engine.rules, engine.ext, rs.inside, rs.around, {}, space.n)
    birth = {r: k for k, r in enumerate(rs.ids)}
    searched = sorted(blind.ids, key=birth.__getitem__)
    sig: dict[int, list[str]] = {}
    for r in searched:
        for p in points_of(blind.M[r], space.n):
            sig.setdefault(p, []).append(r)
    groups: dict[tuple[str, ...], list[int]] = {}
    for p in sorted(sig):
        groups.setdefault(tuple(sig[p]), []).append(p)
    cells = []
    for signature, pts in groups.items():
        present = {rs.action[r] for r in signature}
        queues = tuple(q for q in ACTIONS if q in present)
        if len(queues) < 2:
            raise ValueError(f"{tag}: a cell of one queue is not contested")
        cells.append(Cell(signature, queues, pts))
    cell_of = array("i", [-1]) * space.n
    in_cells: dict[str, int] = {r: 0 for r in searched}
    for c, cell in enumerate(cells):
        for p in cell.points:
            cell_of[p] = c
        for r in cell.signature:
            in_cells[r] |= 1 << c
    return Base(tag=tag, engine=engine, rules=rs, n=space.n, contested=blind.full,
                searched=searched, cells=cells, cell_of=cell_of, in_cells=in_cells)


def base(tag: str) -> Base:
    """An L run's final base, as Stage C read it."""
    record, _session, _score = S.inputs(tag)
    return base_of(tag, MI.final_engine(record), MI.space())


# ---------------------------------------------------------------------------
# What a ranking decides at the cells
# ---------------------------------------------------------------------------

def order_of(b: Base, ranking: Sequence[str]) -> list[str]:
    """A ranking's pulled order of every rule."""
    return H.pulled(b.rules, H.rank_of(ranking))


def walk(b: Base, order: Sequence[str]) -> list[int]:
    """For each queue, the cells an order decides with it, as bitsets: each
    cell goes to the first rule of the order in its signature."""
    remaining = (1 << len(b.cells)) - 1
    by = [0] * len(ACTIONS)
    for r in order:
        m = b.in_cells.get(r)
        if m is None:
            continue
        t = m & remaining
        if t:
            by[CODE[b.action[r]]] |= t
            remaining ^= t
            if not remaining:
                break
    if remaining:
        raise ValueError(f"{b.tag}: an order leaves a cell undecided")
    return by


_SPREAD = {q: bytes.maketrans(b"01", bytes([0, q + 1])) for q in range(len(ACTIONS))}


def row_of(by: Sequence[int], ncells: int) -> bytes:
    """One ranking's decisions, a byte a cell: its queue's code plus one."""
    total = 0
    for q, m in enumerate(by):
        if m:
            s = format(m, f"0{ncells}b")[::-1].encode()
            total += int.from_bytes(s.translate(_SPREAD[q]), "little")
    return total.to_bytes(ncells, "little")


def decided_at(b: Base, ranking: Sequence[str]) -> list[str]:
    """One ranking's queue at every cell."""
    row = row_of(walk(b, order_of(b, ranking)), len(b.cells))
    return [ACTIONS[x - 1] for x in row]


_PICK = {q: bytes.maketrans(bytes(range(256)),
                            bytes(ord("1") if x == q + 1 else ord("0") for x in range(256)))
         for q in range(len(ACTIONS))}


@dataclass
class Decisions:
    """For every cell, the rankings that decide each of its queues there, as
    bitsets over the rankings' numbers; and, where the scorer handed an
    instance, each ranking's right points as that instance scores its order,
    and whether every order put every rule strictly inside another before it."""
    n: int
    split: list[tuple[tuple[str, int], ...]]
    right: list[int] | None
    linear: bool | None


def decisions(b: Base, perms: Sequence[tuple[str, ...]], inst: Any = None,
              linear: bool = False,
              progress: Callable[[int], None] | None = None) -> Decisions:
    ncells = len(b.cells)
    n = len(perms)
    mat = bytearray(n * ncells)
    right: list[int] | None = [] if inst is not None else None
    is_linear = True if linear else None
    for i, perm in enumerate(perms):
        o = order_of(b, perm)
        if linear:
            is_linear = is_linear and S.is_linear_extension(o, b.rules.inside)
        if right is not None:
            right.append(inst.score(inst.searched(o)))
        mat[i * ncells:(i + 1) * ncells] = row_of(walk(b, o), ncells)
        if progress is not None and (i + 1) % 5040 == 0:
            progress(i + 1)
    split = []
    everyone = (1 << n) - 1
    for c, cell in enumerate(b.cells):
        col = mat[c::ncells]
        parts = []
        seen = 0
        for q in cell.queues:
            m = int(col.translate(_PICK[CODE[q]])[::-1], 2)
            parts.append((q, m))
            seen |= m
        if seen != everyone:
            raise ValueError(f"{b.tag}: some ranking decides cell {c} with a queue not its own")
        split.append(tuple(parts))
    return Decisions(n=n, split=split, right=right, linear=is_linear)


def decision_of(d: Decisions, c: int, i: int) -> str:
    """Ranking `i`'s queue at cell `c`."""
    for q, m in d.split[c]:
        if (m >> i) & 1:
            return q
    raise ValueError(f"ranking {i} decides nothing at cell {c}")


# ---------------------------------------------------------------------------
# The pools and the board, which is all the selection module is handed
# ---------------------------------------------------------------------------

def arrivals(space: Space) -> list[tuple[int, int]]:
    """`(point, first arrival)` for every distinct ticket of the corpus's
    arrivals, in order of first arrival."""
    first: dict[int, int] = {}
    for idx, case in enumerate(MI.corpus()):
        first.setdefault(point_of(case, space), idx)
    return sorted(first.items(), key=lambda pi: pi[1])


def pools(b: Base, space: Space) -> dict[str, Any]:
    """The arrivals' contested tickets in order of first arrival, and every
    contested point by number."""
    from .select import Pool
    arr = [p for p, _ in arrivals(space) if b.cell_of[p] >= 0]
    every = [p for p in range(b.n) if b.cell_of[p] >= 0]
    return {"arrivals": Pool("arrivals", arr, [b.cell_of[p] for p in arr]),
            "space": Pool("space", every, [b.cell_of[p] for p in every])}


def board_of(b: Base, d: Decisions) -> Any:
    from .select import Board
    return Board(n=d.n, weight=[cell.weight for cell in b.cells], split=d.split)


def queues_of_points(masks: dict[str, int], n: int) -> bytes:
    """Each point's queue code, from one mask a queue that partition the
    space."""
    out = bytearray([255]) * n
    for q, m in masks.items():
        for p in points_of(m, n):
            if out[p] != 255:
                raise ValueError(f"point {p} under two queues")
            out[p] = CODE[q]
    if 255 in out:
        raise ValueError("the masks leave a point without a queue")
    return bytes(out)


# ---------------------------------------------------------------------------
# The cells' right points, from the points' queues the scorer hands
# ---------------------------------------------------------------------------

def cell_rights(b: Base, queue_at: Callable[[int], str], points: int | None = None
                ) -> list[dict[str, int]]:
    """For every cell, how many of its points (of `points`, every point by
    default) have each of its queues as their queue."""
    out = []
    for cell in b.cells:
        got = {q: 0 for q in cell.queues}
        for p in cell.points:
            if points is not None and not (points >> (b.n - 1 - p)) & 1:
                continue
            q = queue_at(p)
            if q in got:
                got[q] += 1
        out.append(got)
    return out
