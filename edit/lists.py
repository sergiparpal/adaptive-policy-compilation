"""
A list of rules and what it decides, as `PLAN_EDIT.md` §3 reads one. No policy
and no edit is here, and nothing in this module knows which queue a ticket
should get.

**A rule is a box and a queue.** The box says, for each attribute in
`ATTRIBUTES`' order, which of its values the rule allows, as bits in the order
of the attribute's domain. An attribute with every bit set is not limited. A
ticket is a box with one value for each attribute. Containment and overlap are
read off two boxes, attribute by attribute.

**A list is decided as `manual/compile.py` installs a compile in rung 2's
engine**: of two rules that overlap and name different queues, the one strictly
inside the other wins, and otherwise the earlier one, unless that would close a
cycle, which the engine refuses. `decide` reads that by masks over the engine's
own 134,400 points (`rung2.engine2.Space`), because the edit has to decide
thousands of lists and installing each would take hours. `installed` puts the
same list in a fresh engine, and `ED-g2` and `ED-g3` hold the one to the other
at every point.

**Where no later rule lies inside an earlier one, the derivation is the first
match**, and is read as that. Every win then goes from an earlier rule to a
later one, so no cycle can close. And where several rules match, the first
beats every other that names another queue.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Any, Iterable, NamedTuple, Sequence

from harness.domain import ACTIONS, ATTRIBUTES, DOMAINS, NUMERIC_ATTRS, Case
from manual.compile import Installed, install
from rung2.engine2 import Space

Box = tuple[int, ...]

WHOLE: Box = tuple((1 << len(DOMAINS[a])) - 1 for a in ATTRIBUTES)
ORDERED = tuple(a in NUMERIC_ATTRS for a in ATTRIBUTES)
QUEUE = {q: i for i, q in enumerate(ACTIONS)}

APART, INSIDE, AROUND, CROSS = range(4)


class Rule(NamedTuple):
    box: Box
    queue: str


Rules = tuple[Rule, ...]


# ---------------------------------------------------------------------------
# Boxes
# ---------------------------------------------------------------------------

def box_of(conditions: Iterable[Any]) -> Box:
    """The values each attribute keeps under `conditions`, each read by the
    frozen DSL's own `Condition.holds`."""
    allowed = list(WHOLE)
    for c in conditions:
        i = ATTRIBUTES.index(c.attr)
        for n, v in enumerate(DOMAINS[c.attr]):
            if not c.holds(_One(c.attr, v)):
                allowed[i] &= ~(1 << n)
    return tuple(allowed)


class _One:
    """A case that has one attribute, which is all one condition reads."""
    def __init__(self, attr: str, value: Any) -> None:
        setattr(self, attr, value)


def ticket_of(case: Case) -> Box:
    return tuple(1 << DOMAINS[a].index(getattr(case, a)) for a in ATTRIBUTES)


def case_of(ticket: Box) -> Case:
    return Case(**{a: DOMAINS[a][t.bit_length() - 1] for a, t in zip(ATTRIBUTES, ticket)})


def values(box: Box) -> list[list[Any]]:
    """`[[attribute, [its values]], …]`, for the attributes the box limits: the
    form `ED-g1`'s digests are taken of."""
    return [[a, [v for n, v in enumerate(DOMAINS[a]) if b >> n & 1]]
            for a, b, whole in zip(ATTRIBUTES, box, WHOLE) if b != whole]


def holds(box: Box, ticket: Box) -> bool:
    return all(b & t for b, t in zip(box, ticket))


def widened(box: Box, ticket: Box) -> tuple[Box, int]:
    """The box just wide enough to hold the ticket, and how many attributes that
    took. An ordered attribute also gains the values between."""
    out, n = [], 0
    for b, t, ordered in zip(box, ticket, ORDERED):
        if not b & t:
            n += 1
            gained = t
            if ordered and b:
                low, high = b & -b, 1 << (b.bit_length() - 1)
                if t < low:
                    gained |= low - t          # from the ticket's value up to the lowest
                elif t > high:
                    gained |= t - high         # from the highest up to the ticket's value
            b |= gained
        out.append(b)
    return tuple(out), n


@lru_cache(maxsize=1 << 17)
def relation(a: Box, b: Box) -> int:
    """Whether `a` lies strictly inside `b` or around it, crosses it or is the
    same region, or never meets it."""
    inside = around = True
    for x, y in zip(a, b):
        both = x & y
        if not both:
            return APART
        inside &= both == x
        around &= both == y
    if inside == around:
        return CROSS
    return INSIDE if inside else AROUND


# ---------------------------------------------------------------------------
# What a list decides
# ---------------------------------------------------------------------------

class Decided(NamedTuple):
    """Where each queue is named, in `ACTIONS`' order; where several are left
    and where no rule matches; and, for each rule, where it is left unbeaten. In
    a list read by first match a rule is left unbeaten where it is the first."""
    by_queue: tuple[int, ...]
    conflict: int
    unmatched: int
    unbeaten: tuple[int, ...]


class Points:
    """The 134,400 points as bits, with each box's mask kept while it is used."""

    KEPT = 4096                    # masks of boxes, some 18 kB each

    def __init__(self, space: Space | None = None) -> None:
        self.space = space or Space()
        self.all = self.space.full
        self.n = self.space.n
        self._single = [[self.space.mask[a][v] for v in DOMAINS[a]] for a in ATTRIBUTES]
        self._values: dict[tuple[int, int], int] = {}
        self._boxes: dict[Box, int] = {}

    def _allowed(self, i: int, bits: int) -> int:
        got = self._values.get((i, bits))
        if got is None:
            got = 0
            for n, m in enumerate(self._single[i]):
                if bits >> n & 1:
                    got |= m
            self._values[(i, bits)] = got
        return got

    def mask(self, box: Box) -> int:
        """The points a box holds; a ticket's is one bit."""
        got = self._boxes.get(box)
        if got is None:
            got = self.all
            for i, (b, whole) in enumerate(zip(box, WHOLE)):
                if b != whole:
                    got &= self._allowed(i, b)
            if len(self._boxes) >= self.KEPT:
                self._boxes.clear()
            self._boxes[box] = got
        return got

    def decide(self, rules: Sequence[Rule]) -> Decided:
        held = [self.mask(r.box) for r in rules]
        beaten = beaten_by(rules)
        named = [0] * len(ACTIONS)
        unbeaten = []
        if beaten is None:
            taken = 0
            for r, m in zip(rules, held):
                u = m & ~taken
                taken |= m
                unbeaten.append(u)
                named[QUEUE[r.queue]] |= u
            return Decided(tuple(named), 0, self.all ^ taken, tuple(unbeaten))
        outside = [self.all ^ m for m in held]
        matched = 0
        for r, m, winners in zip(rules, held, beaten):
            u = m
            for w in winners:
                u &= outside[w]
            matched |= m
            unbeaten.append(u)
            named[QUEUE[r.queue]] |= u
        once = twice = 0
        for m in named:
            twice |= once & m
            once |= m
        one = self.all ^ twice
        return Decided(tuple(m & one for m in named), twice, self.all ^ matched,
                       tuple(unbeaten))

    def otherwise(self, a: Decided, b: Decided) -> int:
        """How many points two lists decide otherwise. A point in conflict and
        one no rule matches are two ways of not deciding it."""
        alike = (a.conflict & b.conflict) | (a.unmatched & b.unmatched)
        for x, y in zip(a.by_queue, b.by_queue):
            alike |= x & y
        return self.n - alike.bit_count()


def queue_at(d: Decided, bit: int) -> str | None:
    """The queue a list names at a point, or none."""
    for q, m in zip(ACTIONS, d.by_queue):
        if m & bit:
            return q
    return None


def beaten_by(rules: Sequence[Rule]) -> list[list[int]] | None:
    """For each rule, those that beat it, as `manual.compile.derive_edges`
    leaves them: every containment first, then, pair by pair in the list's
    order, the earlier rule's win over a later one that it crosses and that
    names another queue, unless the later one already reaches it. None where no
    later rule lies inside an earlier one, and the list is its first match."""
    n = len(rules)
    boxes = [r.box for r in rules]
    crossing, winners, inverted = [], [[] for _ in rules], False
    reach = [0] * n                # the rules each one beats, through any chain
    for i in range(n):
        a = boxes[i]
        for j in range(i + 1, n):
            r = relation(a, boxes[j])
            if r == CROSS:
                if rules[i].queue != rules[j].queue:
                    crossing.append((i, j))
            elif r == INSIDE:
                winners[j].append(i)
                reach[i] |= 1 << j
            elif r == AROUND:
                winners[i].append(j)
                reach[j] |= 1 << i
                inverted = True
    if not inverted:
        return None
    for i, j in crossing:
        if reach[j] >> i & 1:
            continue               # the edge would close a cycle; the engine refuses it
        winners[j].append(i)
        if not reach[i] >> j & 1:
            gained = reach[j] | 1 << j
            for u in range(n):
                if u == i or reach[u] >> i & 1:
                    reach[u] |= gained
    return winners


# ---------------------------------------------------------------------------
# The same list in rung 2's engine
# ---------------------------------------------------------------------------

def as_answer(rules: Iterable[Rule]) -> list[dict[str, Any]]:
    """The list as the answer of a compile, which is what `install` takes. The
    DSL asks a rule for one condition at least, so a rule that limits nothing is
    written as the tree writes its catch-all."""
    return [{"conditions": [{"attr": a, "op": "in", "value": vs} for a, vs in values(r.box)]
             or [{"attr": "severity", "op": "gte", "value": 1}], "action": r.queue}
            for r in rules]


def installed(rules: Iterable[Rule], space: Space) -> Installed:
    return install(as_answer(rules), space)


def from_answer(raw_rules: list[Any], space: Space) -> tuple[Rules, Installed]:
    """A recorded compile, read as the list of rules the engine took."""
    got = install(raw_rules, space)
    return tuple(Rule(box_of(r.conditions), r.action) for r in got.rules), got
