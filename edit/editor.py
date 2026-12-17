"""
The edit, its arms and their runs, exactly as `PLAN_EDIT.md` §3 writes them.

**A run is handed what it hears and nothing else** (§5, rule G): the list it
starts from, the arrivals in order, what a reviewer says of each, and which
arrivals the channel would report. It never learns whether the reviewer is
right, and never reads how often a ticket comes. `ED-g3` reads this file and
refuses if it names either.

**At a notice** the ticket may be decided as one queue, the reviewer's, or, where
a notice names none, as any queue not yet discarded there. Every rule of such a
queue is widened just enough to hold the ticket. It is tried directly above the
rule that decided the ticket, and where it stands. A placement counts if the
ticket is then decided as that rule's queue, and if every ticket noticed before
that the list decides as it may still is (*remembering*). Of the placements that
count, those that widen the fewest attributes come first, and among them the one
that changes the fewest decisions over the space (*keeping*). If none counts and
the notice named a queue, the ticket's own combination goes on top.

**The arms take parts away**, and `PARTS` says which. `table` never edits a rule.
`undo` is a reference: it is handed the damages themselves and undoes them.
"""

from __future__ import annotations

from typing import Any, Iterator, NamedTuple, Sequence

from harness.domain import ACTIONS

from .lists import (INSIDE, QUEUE, Box, Decided, Points, Rule, Rules, holds, queue_at,
                    relation, widened)

ABOVE, PLACE = 0, 1                # in the order ties are broken
EVERY = frozenset(ACTIONS)


class Parts(NamedTuple):
    """The parts of the edit an arm keeps."""
    widens: bool = True            # a rule may be widened to hold the ticket
    keeps: bool = True             # the fewest decisions changed wins
    remembers: bool = True         # earlier notices hold an edit back
    named: bool = True             # a notice names a queue


PARTS = {"told": Parts(), "priorities": Parts(widens=False), "no_keep": Parts(keeps=False),
         "no_memory": Parts(remembers=False), "neither": Parts(keeps=False, remembers=False),
         "errs_100": Parts(), "errs_20": Parts(), "only_wrong": Parts(named=False)}


class Channel(NamedTuple):
    """What a run hears: the arrivals, the queue the reviewer holds at each, and
    whether a decision against it there is reported."""
    arrivals: Sequence[Box]
    says: Sequence[str]
    reports: Sequence[bool]

    def notice(self, j: int, decided: str | None) -> bool:
        """An arrival the list leaves undecided is always referred."""
        return decided is None or (decided != self.says[j] and self.reports[j])


class Step(NamedTuple):
    """A notice and what was done there."""
    arrival: int
    decided: str | None            # what the list had decided
    did: str                       # "edit", "row", "nothing" or "undone"
    widened: int = 0               # attributes the edit widened; for undo, damages undone
    tried: int = 0                 # lists built to choose it
    idle: int = 0                  # placements above a rule inside the widened one (§6.9)
    moved: bool = False            # keeping chose another placement than the tie order (§6.8)


class Run(NamedTuple):
    rules: Rules
    final: Decided
    served: list[str | None]       # what the list decided at each arrival, as it came
    steps: list[Step]


class Edit(NamedTuple):
    rules: Rules
    after: Decided
    widened: int
    moved: bool


# ---------------------------------------------------------------------------
# The edit
# ---------------------------------------------------------------------------

def placements(rules: Rules, i: int, new: Rule, owner: int | None) -> Iterator[tuple[int, Rules]]:
    """The list with rule `i` made `new`: directly above the rule that decided the
    ticket, and where it stands. A rule that needed no widening already stands
    there, and that list is the one that erred."""
    others = rules[:i] + rules[i + 1:]
    if owner is not None and owner != i:
        p = owner if owner < i else owner - 1
        yield ABOVE, others[:p] + (new,) + others[p:]
    if new != rules[i]:
        yield PLACE, others[:i] + (new,) + others[i:]


def settled(d: Decided, allowed: Sequence[int]) -> int:
    """The noticed tickets a list decides as they may be."""
    out = 0
    for m, a in zip(d.by_queue, allowed):
        out |= m & a
    return out


def choose(points: Points, rules: Rules, now: Decided, ticket: Box, may: frozenset[str],
           allowed: Sequence[int], parts: Parts) -> tuple[Edit | None, int, int]:
    """The edit a notice calls for, or none; with the lists it built and the
    placements containment undid."""
    bit = points.mask(ticket)
    owner = next((i for i, u in enumerate(now.unbeaten) if u & bit), None)
    held = settled(now, allowed) & ~bit if parts.remembers else 0
    by_width: dict[int, list[tuple[int, Rule]]] = {}
    for i, r in enumerate(rules):
        if r.queue in may:
            box, n = widened(r.box, ticket)
            by_width.setdefault(n, []).append((i, Rule(box, r.queue)))
    tried = idle = 0
    for n in sorted(by_width):
        if n and not parts.widens:
            break
        counted = []
        for i, new in by_width[n]:
            for where, trial in placements(rules, i, new, owner):
                tried += 1
                after = points.decide(trial)
                if not after.by_queue[QUEUE[new.queue]] & bit:
                    idle += where == ABOVE and relation(rules[owner].box, new.box) == INSIDE
                    continue
                if held & ~settled(after, allowed):
                    continue
                if not parts.keeps:            # they come in the tie order
                    return Edit(trial, after, n, False), tried, idle
                counted.append((points.otherwise(now, after), i, where, trial, after))
        if counted:
            best = min(counted, key=lambda c: c[:3])
            return Edit(best[3], best[4], n, best is not counted[0]), tried, idle
    return None, tried, idle


# ---------------------------------------------------------------------------
# The runs
# ---------------------------------------------------------------------------

def run(points: Points, rules: Rules, channel: Channel, parts: Parts) -> Run:
    """One list under one channel, arrival by arrival."""
    now = points.decide(rules)
    may_be: dict[Box, frozenset[str]] = {}     # what each noticed ticket may be decided as
    allowed = [0] * len(ACTIONS)               # the same, as points, by queue
    served: list[str | None] = []
    steps: list[Step] = []
    for j, ticket in enumerate(channel.arrivals):
        bit = points.mask(ticket)
        decided = queue_at(now, bit)
        served.append(decided)
        if not channel.notice(j, decided):
            continue
        if parts.named:
            may = frozenset((channel.says[j],))
        else:
            may = may_be.get(ticket, EVERY) - {decided}
        edit, tried, idle = choose(points, rules, now, ticket, may, allowed, parts)
        if edit is not None:
            rules, now = edit.rules, edit.after
            steps.append(Step(j, decided, "edit", edit.widened, tried, idle, edit.moved))
        elif parts.named:
            rules = (Rule(ticket, channel.says[j]),) + rules
            now = points.decide(rules)
            steps.append(Step(j, decided, "row", 0, tried, idle))
        else:
            steps.append(Step(j, decided, "nothing", 0, tried, idle))
        may_be[ticket] = may
        for q, i in QUEUE.items():
            allowed[i] = allowed[i] | bit if q in may else allowed[i] & ~bit
    return Run(rules, now, served, steps)


def table(points: Points, rules: Rules, channel: Channel) -> Run:
    """Step 5 alone: each notice puts its ticket's own row on top. A row holds one
    point, lies inside every rule that holds it, and changes nothing else."""
    base = points.decide(rules)
    rows: dict[Box, str] = {}
    served: list[str | None] = []
    steps: list[Step] = []
    for j, ticket in enumerate(channel.arrivals):
        decided = rows.get(ticket) or queue_at(base, points.mask(ticket))
        served.append(decided)
        if channel.notice(j, decided):
            rows[ticket] = channel.says[j]
            steps.append(Step(j, decided, "row"))
    final = tuple(Rule(t, q) for t, q in reversed(rows.items())) + rules
    return Run(final, points.decide(final), served, steps)


def undo(points: Points, base: Any, channel: Channel) -> Run:
    """The reference that knows the damages. At a notice it undoes the first, in
    the order they were done, that alone decides the ticket as the notice says;
    else every one whose rule holds the ticket, before it or after; and if that
    is not enough, all of them."""
    placed, left = base.placed, list(base.damages)
    now = points.decide(base.rules_of(placed))
    served: list[str | None] = []
    steps: list[Step] = []
    for j, ticket in enumerate(channel.arrivals):
        bit = points.mask(ticket)
        decided = queue_at(now, bit)
        served.append(decided)
        if not channel.notice(j, decided):
            continue
        tries = [[d] for d in left]
        tries.append([d for d in left if any(p is not None and holds(p.rule.box, ticket)
                                             for p in (d.before, d.after))])
        tries.append(left)
        for tried, some in enumerate(tries, 1):
            back = base.undone(placed, some)
            after = points.decide(base.rules_of(back))
            if queue_at(after, bit) == channel.says[j]:
                break
        else:
            raise RuntimeError(f"arrival {j}: with every damage undone the list still errs")
        placed, now = back, after
        left = [d for d in left if d not in some]
        steps.append(Step(j, decided, "undone", len(some), tried))
    return Run(base.rules_of(placed), now, served, steps)
