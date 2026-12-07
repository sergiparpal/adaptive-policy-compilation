"""
THE MATERIAL of `PLAN_NESTED.md` §3, read without the truth.

**A base** is a set of rules as `corrections/hierarchy.py` reads them: every
rule by birth, its queue, and containment as rung 2's engine computed it,
with each rule's extension over the space. `nested/gates.py` loads each L run's
final base from its record; this module is handed the rules and reads nothing.

**The candidates** are `corrections.guard.set_aside(rs, rs.ids, rank)`: every
rule strictly inside a rule of a queue the ranking puts above its own.

**The units** are the candidates grouped by extension and queue, since a copy
left behind decides what its twin did. A unit's rules are listed by birth and
the unit is named by its first. **The units' order** is the builder's: by points
matched, most first, ties to the unit whose earliest rule was born first.

**The cells.** A point's signature is the set of the base's rules that match
it, and a cell is the points that share one. Every configuration decides a
cell alike, since what decides a point is which kept rules match it and their
order. Cells are numbered by their lowest point. **The space's pool** is the
cells whose signature holds a candidate, which are the points some candidate
matches. **A cell's weight** is its count of points.

**The pools.**
- **The arrivals' pool** is the distinct tickets of the arrivals that some
  candidate matches, in order of first arrival. The chosen arm asks a cell at
  its first arriving ticket.
- **The space's pool** is every point some candidate matches, by number. The
  chosen arm asks a cell at its lowest point.

**A point's number** is its index in the space's enumeration: case `i` is bit
`n - 1 - i` of every mask (`rung2/pair_benchmark.py`'s convention).
"""

from __future__ import annotations

from array import array
from dataclasses import dataclass
from typing import Sequence

from corrections import guard as GD
from corrections import hierarchy as H
from harness.domain import ACTIONS
from questions.candidates import points_of

CODE = {q: i for i, q in enumerate(ACTIONS)}
NONE = 255                         # a cell no rule matches: no queue


@dataclass(frozen=True)
class Unit:
    name: str                      # its first rule
    rules: tuple[str, ...]         # by birth
    queue: str
    points: int                    # its extension's points


@dataclass
class Cell:
    signature: tuple[str, ...]     # the base's rules that match its points, by birth
    points: list[int]              # ascending
    pool: bool                     # whether some candidate matches it

    @property
    def weight(self) -> int:
        return len(self.points)


@dataclass
class Pool:
    name: str
    tickets: list[int]             # points, in the pool's order
    ticket_of: dict[int, int]      # each cell's ticket the chosen arm asks: its first in the pool


@dataclass
class Material:
    tag: str
    rules: H.Rules
    ext: dict[str, int]
    ranking: tuple[str, ...]
    rank: dict[str, int]
    n: int
    candidates: frozenset[str]
    units: list[Unit]              # in the builder's order
    unit_of: dict[str, int]        # each candidate's unit
    cells: list[Cell]
    cell_of: array                 # each point's cell
    rows: list[tuple[tuple[str, tuple[str, ...]], ...]]   # per cell: (rule, rules of the signature strictly inside it)
    unit_cells: list[frozenset[int]]                       # per unit: the cells of its extension
    pools: dict[str, Pool]

    @property
    def action(self) -> dict[str, str]:
        return self.rules.action

    def pool_cells(self) -> list[int]:
        return [c for c, cell in enumerate(self.cells) if cell.pool]


# ---------------------------------------------------------------------------
# The candidates and the units
# ---------------------------------------------------------------------------

def candidates_of(rs: H.Rules, rank: dict[str, int]) -> frozenset[str]:
    return frozenset(GD.set_aside(rs, rs.ids, rank))


def units_of(rs: H.Rules, ext: dict[str, int], cands: frozenset[str]) -> list[Unit]:
    """The candidates of one queue with one extension, in the builder's order."""
    groups: dict[tuple[int, str], list[str]] = {}
    for r in rs.ids:
        if r in cands:
            groups.setdefault((ext[r], rs.action[r]), []).append(r)
    units = [Unit(name=rules[0], rules=tuple(rules), queue=q, points=m.bit_count())
             for (m, q), rules in groups.items()]
    units.sort(key=lambda u: (-u.points, rs.born[u.name]))
    return units


def nested_in_another_queue(rs: H.Rules) -> list[str]:
    """Every rule strictly inside a rule of another queue, whatever the ranking."""
    return [r for r in rs.ids if any(rs.action[x] != rs.action[r] for x in rs.around[r])]


# ---------------------------------------------------------------------------
# The cells and the pools
# ---------------------------------------------------------------------------

def cells_of(rs: H.Rules, ext: dict[str, int], n: int, cands: frozenset[str]
             ) -> tuple[list[Cell], array]:
    """Every point's signature, grouped; cells numbered by their lowest point."""
    sig: list[list[str]] = [[] for _ in range(n)]
    for r in rs.ids:
        for p in points_of(ext[r], n):
            sig[p].append(r)
    index: dict[tuple[str, ...], int] = {}
    cells: list[Cell] = []
    cell_of = array("i", [0]) * n
    for p in range(n):
        s = tuple(sig[p])
        c = index.get(s)
        if c is None:
            c = index[s] = len(cells)
            cells.append(Cell(signature=s, points=[], pool=any(r in cands for r in s)))
        cells[c].points.append(p)
        cell_of[p] = c
    return cells, cell_of


def rows_of(rs: H.Rules, cells: Sequence[Cell]) -> list[tuple[tuple[str, tuple[str, ...]], ...]]:
    """For each cell, each rule of its signature with the rules of the signature
    strictly inside it: what decides whether the rule is undefeated there."""
    out = []
    for cell in cells:
        s = frozenset(cell.signature)
        out.append(tuple((r, tuple(b for b in cell.signature if b in rs.inside[r] and b in s))
                         for r in cell.signature))
    return out


def pools_of(cells: Sequence[Cell], cell_of: array, n: int,
             arrivals: Sequence[tuple[int, int]]) -> dict[str, Pool]:
    """The arrivals' pool, in order of first arrival, and the space's, by number."""
    arr = [p for p, _ in sorted(arrivals, key=lambda pi: pi[1]) if cells[cell_of[p]].pool]
    every = [p for p in range(n) if cells[cell_of[p]].pool]
    out = {}
    for name, tickets in (("arrivals", arr), ("space", every)):
        first: dict[int, int] = {}
        for p in tickets:
            first.setdefault(cell_of[p], p)
        out[name] = Pool(name=name, tickets=tickets, ticket_of=first)
    return out


# ---------------------------------------------------------------------------
# A base's material
# ---------------------------------------------------------------------------

def material_of(tag: str, rs: H.Rules, ext: dict[str, int], ranking: Sequence[str], n: int,
                arrivals: Sequence[tuple[int, int]]) -> Material:
    """The candidates, the units, the cells and the pools of a base under a
    ranking. `arrivals` is `(point, first arrival)` for every distinct ticket."""
    ranking = tuple(ranking)
    rank = H.rank_of(ranking)
    cands = candidates_of(rs, rank)
    units = units_of(rs, ext, cands)
    unit_of = {r: i for i, u in enumerate(units) for r in u.rules}
    cells, cell_of = cells_of(rs, ext, n, cands)
    by_rule: dict[str, set[int]] = {}
    for c, cell in enumerate(cells):
        for r in cell.signature:
            by_rule.setdefault(r, set()).add(c)
    unit_cells = [frozenset(by_rule.get(u.name, ())) for u in units]
    return Material(tag=tag, rules=rs, ext=ext, ranking=ranking, rank=rank, n=n,
                    candidates=cands, units=units, unit_of=unit_of, cells=cells,
                    cell_of=cell_of, rows=rows_of(rs, cells), unit_cells=unit_cells,
                    pools=pools_of(cells, cell_of, n, arrivals))
