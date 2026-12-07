"""
THE CONFIGURATIONS AND THE BUILDER of `PLAN_NESTED.md` §3, without the truth.

**A configuration** is a set `S` of units set aside. Its decisions:
- the kept rules are the base's, less `S`'s;
- `corrections.online.prefix_rules` restricts containment to them;
- the order is `corrections.hierarchy.pulled` of that, under the ranking.

Each rule of the order, in turn, decides the points it matches that no kept
rule strictly inside it matches and no earlier rule decided, as
`corrections/guard.py`'s `right_mask` reads them. Here that is read at the
cells: a cell goes to the first rule of the order, among the kept rules of its
signature, that no kept rule of its signature lies strictly inside. `NE-g3`
checks that a fresh rung 2 engine decides every point so.

**Where the order of the other rules does not move**, setting a unit aside
changes only the cells its rules match, and only those are decided again.
Whether it moved is read off the two orders, never assumed.

**The builder**, given answers:

    S = {}
    for u in the units' order:
        A = decisions(S)              # every unit after u is kept
        B = decisions(S | {u})
        reach(u) = the cells where A and B differ
        e(u) = sum, over the answered tickets T in reach(u), of w(T) * s(T, A(T), B(T))
        if e(u) > 0: S = S | {u}

`w(T)` is the weight of `T`'s cell over the number of answered tickets in it,
so asking a cell again adds no weight. `s` is §0's score:
- **a label** scores +1 if it names the queue `B` decides there, −1 if it names
  the queue `A` decides, and 0 otherwise;
- **a *yes*** about `X` scores as a label naming `X`;
- **a *no*** about `X` scores +1 if `X` is the queue `A` decides, −1 if it is
  the queue `B` decides, and 0 otherwise.

The evidence is an exact fraction. Zero keeps.

This module is handed the material and the answers, cell by cell. It names no
source of the answers.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import compress
from operator import ne
from typing import Any, Iterable

from corrections import hierarchy as H
from corrections import online as ON
from harness.domain import ACTIONS

from . import plan
from .material import CODE, NONE, Material

FAR = 1 << 30
EMPTY: frozenset[int] = frozenset()


# ---------------------------------------------------------------------------
# The answers, cell by cell
# ---------------------------------------------------------------------------

@dataclass
class Tally:
    """How many answers each cell holds, the queues its labels and its *yes*
    name, and the queues its *no* rule out."""
    answered: Counter
    named: dict[int, Counter]
    ruled_out: dict[int, Counter]


def tally(answers: Iterable[Any]) -> Tally:
    """Each answer carries `cell`, `about` (None for a label, else the queue a
    yes or no asks about) and `answer` (a queue, or "yes" or "no")."""
    answered: Counter = Counter()
    named: dict[int, Counter] = {}
    ruled_out: dict[int, Counter] = {}
    for a in answers:
        answered[a.cell] += 1
        if a.about is None:
            named.setdefault(a.cell, Counter())[a.answer] += 1
        elif a.answer == "yes":
            named.setdefault(a.cell, Counter())[a.about] += 1
        elif a.answer == "no":
            ruled_out.setdefault(a.cell, Counter())[a.about] += 1
        else:
            raise ValueError(f"an answer to a yes or no is yes or no: {a.answer!r}")
    return Tally(answered=answered, named=named, ruled_out=ruled_out)


def queue(code: int) -> str | None:
    return None if code == NONE else ACTIONS[code]


def score_at(t: Tally, c: int, a: int, b: int) -> int:
    """The answers at cell `c`, scored for setting the unit aside: `a` is the
    queue kept, `b` the queue set aside."""
    qa, qb = queue(a), queue(b)
    s = 0
    named = t.named.get(c)
    if named:
        s += named.get(qb, 0) - named.get(qa, 0)
    out = t.ruled_out.get(c)
    if out:
        s += out.get(qa, 0) - out.get(qb, 0)
    return s


# ---------------------------------------------------------------------------
# What a configuration decides
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Step:
    unit: int
    reach: tuple[int, ...]         # the cells where keeping and setting it aside differ
    points: int                    # the reach's points
    evidence: Fraction
    set_aside: bool


@dataclass
class Built:
    aside: frozenset[int]          # the units set aside
    steps: list[Step]              # one a unit, in the units' order


class Builder:
    """A base's configurations, decided at its cells and remembered."""

    def __init__(self, m: Material, cache: int = 40000) -> None:
        self.m = m
        self.code = {r: CODE[m.action[r]] for r in m.rules.ids}
        self.weight = [cell.weight for cell in m.cells]
        self.cap = cache
        self._order: dict[frozenset[int], tuple[str, ...]] = {}
        self._dec: dict[frozenset[int], bytes] = {}
        self._reach: dict[tuple[frozenset[int], int], tuple[tuple[int, ...], int]] = {}

    def _keep(self, cache: dict, key: Any, value: Any) -> None:
        if len(cache) >= self.cap:
            cache.clear()
        cache[key] = value

    def aside_rules(self, S: frozenset[int]) -> frozenset[str]:
        return frozenset(r for u in S for r in self.m.units[u].rules)

    def order(self, S: frozenset[int]) -> tuple[str, ...]:
        """The pulled order of the rules a configuration keeps."""
        got = self._order.get(S)
        if got is None:
            aside = self.aside_rules(S)
            kept = ON.prefix_rules(self.m.rules, [r for r in self.m.rules.ids if r not in aside])
            got = tuple(H.pulled(kept, self.m.rank))
            self._keep(self._order, S, got)
        return got

    def _decide(self, cells: Iterable[int], aside: frozenset[str], pos: dict[str, int],
                out: bytearray) -> None:
        rows, code = self.m.rows, self.code
        for c in cells:
            best, at = NONE, FAR
            for r, ins in rows[c]:
                if r in aside:
                    continue
                for b in ins:
                    if b not in aside:
                        break
                else:
                    p = pos[r]
                    if p < at:
                        at, best = p, code[r]
            out[c] = best

    def decisions(self, S: frozenset[int] = EMPTY) -> bytes:
        """Each cell's queue code under a configuration, or NONE."""
        got = self._dec.get(S)
        if got is None:
            order = self.order(S)
            out = bytearray(len(self.m.cells))
            self._decide(range(len(self.m.cells)), self.aside_rules(S),
                         {r: i for i, r in enumerate(order)}, out)
            got = bytes(out)
            self._keep(self._dec, S, got)
        return got

    def with_unit(self, S: frozenset[int], u: int) -> bytes:
        """`decisions(S | {u})`, decided again only at the unit's cells where the
        order of the other rules does not move."""
        T = S | {u}
        got = self._dec.get(T)
        if got is not None:
            return got
        gone = set(self.m.units[u].rules)
        before, after = self.order(S), self.order(T)
        if after != tuple(r for r in before if r not in gone):
            return self.decisions(T)
        out = bytearray(self.decisions(S))
        self._decide(sorted(self.m.unit_cells[u]), self.aside_rules(T),
                     {r: i for i, r in enumerate(after)}, out)
        got = bytes(out)
        self._keep(self._dec, T, got)
        return got

    def reach(self, S: frozenset[int], u: int) -> tuple[tuple[int, ...], int]:
        """The cells where setting `u` aside, beside `S`, changes the decision,
        and their points."""
        key = (S, u)
        got = self._reach.get(key)
        if got is None:
            a, b = self.decisions(S), self.with_unit(S, u)
            cells = tuple(compress(range(len(a)), map(ne, a, b)))
            got = (cells, sum(self.weight[c] for c in cells))
            self._keep(self._reach, key, got)
        return got

    def evidence(self, t: Tally, S: frozenset[int], u: int, reach: tuple[int, ...]) -> Fraction:
        hits = sorted(set(t.answered).intersection(reach)) if t.answered else ()
        e = Fraction(0)
        if hits:
            a, b = self.decisions(S), self.with_unit(S, u)
            for c in hits:
                s = score_at(t, c, a[c], b[c])
                if s:
                    e += Fraction(self.weight[c] * s, t.answered[c])
        return e

    def build(self, t: Tally) -> Built:
        """The units in order, each set aside on evidence above zero."""
        S: frozenset[int] = EMPTY
        steps = []
        for u in range(len(self.m.units)):
            reach, points = self.reach(S, u)
            e = self.evidence(t, S, u, reach)
            aside = e > plan.SET_ASIDE_ABOVE
            steps.append(Step(unit=u, reach=reach, points=points, evidence=e, set_aside=aside))
            if aside:
                S = S | {u}
        return Built(aside=S, steps=steps)


# ---------------------------------------------------------------------------
# What a configuration says of the answers
# ---------------------------------------------------------------------------

def against(b: Builder, S: frozenset[int], answers: Iterable[Any]) -> int:
    """The answers a configuration decides against: a label it does not send
    there, a *yes* about a queue it does not send there, a *no* about the queue
    it sends there."""
    dec = b.decisions(S)
    n = 0
    for a in answers:
        got = queue(dec[a.cell])
        if a.about is None:
            n += got != a.answer
        elif a.answer == "yes":
            n += got != a.about
        else:
            n += got == a.about
    return n
