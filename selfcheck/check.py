"""
The log, the check and the coin, exactly as `PLAN_SELFCHECK.md` §3 writes them.

**A run is handed what it hears and nothing else** (§5, rule G): the list it
starts from, the arrivals in order, what a reviewer says of each, which arrivals
the channel would report, and what a notice weighs. It never learns whether the
reviewer is right, and never reads how often a ticket comes. `SC-g3` reads this
file and refuses if it names either.

**The edit is `edit/editor.py`'s.** At a notice every rule of the queue it names
is widened just enough to hold the ticket and tried in two places, the narrowest
widening first. A placement counts if the ticket is then decided as the notice
says and no earlier notice is undone. Of those that count, the one that changes
the fewest decisions wins. **What is new is one condition on a placement that
already counts.** The log holds the arrivals the list decided and nobody
reported, and the notices. The change is refused if it turns more of the first
than the second pay for.

**The log reads the rules alone**, without the rows of single tickets. A row
decides its own ticket whatever the rules do, so with the rows in, no change
would seem to turn a noticed ticket back.

**With the check off this is `told`, and with everything refused, `table`.**
`SC-g2` holds it to both.
"""

from __future__ import annotations

import random
from typing import Any, Collection, NamedTuple

from edit.editor import ABOVE, Channel, Run, Step, placements, settled
from edit.lists import (INSIDE, QUEUE, Box, Decided, Points, Rule, Rules, queue_at, relation,
                        widened)


class Price(NamedTuple):
    """How many silent passes a change may turn for each notice it puts right."""
    decided: Any                   # a notice at a ticket the list had decided
    undecided: Any                 # and at one it had left undecided


class Coin(NamedTuple):
    """A coin in the log's place, from a stream of its own."""
    seed: str
    p: Any                         # of an edit at a notice, or of refusing a placement
    each: bool = False             # thrown at each placement that counts


class Told(NamedTuple):
    """What the log reads of a list: the silent passes it decides as they were
    served, and the notices of each kind it decides as they say."""
    passes: int
    decided: int
    undecided: int


class Log:
    """What a run has seen. The silent passes are counts, kept in binary: plane
    `b` of a queue holds the tickets whose count has that bit. A ticket draws one
    notice at most, because every later list decides it as that notice says."""

    def __init__(self) -> None:
        self.passes = 0
        self._planes: list[list[int]] = [[] for _ in QUEUE]
        self._decided = [0] * len(QUEUE)
        self._undecided = [0] * len(QUEUE)

    def passed(self, bit: int, queue: str) -> None:
        """An arrival the list decided and nobody reported."""
        self.passes += 1
        planes = self._planes[QUEUE[queue]]
        b = 0
        while True:
            if b == len(planes):
                planes.append(0)
            planes[b] ^= bit
            if planes[b] & bit:
                return             # nothing to carry
            b += 1

    def noticed(self, bit: int, says: str, was_decided: bool) -> None:
        kind = self._decided if was_decided else self._undecided
        kind[QUEUE[says]] |= bit

    def reads(self, d: Decided) -> Told:
        passes = 0
        for m, planes in zip(d.by_queue, self._planes):
            for b, plane in enumerate(planes):
                passes += (m & plane).bit_count() << b
        return Told(passes, *(sum((m & n).bit_count() for m, n in zip(d.by_queue, kind))
                              for kind in (self._decided, self._undecided)))


def pays(before: Told, after: Told, price: Price) -> bool:
    """§3's condition: what a change turns, against what it puts right."""
    return (before.passes - after.passes
            <= price.decided * (after.decided - before.decided)
            + price.undecided * (after.undecided - before.undecided))


# ---------------------------------------------------------------------------
# A list, with its rows and without them
# ---------------------------------------------------------------------------

def is_row(rule: Rule) -> bool:
    """A rule that holds one ticket and no more."""
    return all(b & (b - 1) == 0 for b in rule.box)


class Whole(NamedTuple):
    """A list, and what it decides. A row lies inside every rule that holds its
    ticket, so it wins there wherever it stands and changes nothing else: the
    rules are decided alone, and the rows laid over them."""
    rules: Rules
    alone: Decided                 # its rules, without its tickets' rows
    places: tuple[int, ...]        # where each of those rules stands in the list
    rows: int                      # the tickets that have a row
    now: Decided                   # the whole list; its `unbeaten` is `alone`'s


def read(points: Points, rules: Rules) -> Whole:
    places = tuple(i for i, r in enumerate(rules) if not is_row(r))
    alone = points.decide([rules[i] for i in places])
    if len(places) == len(rules):
        return Whole(rules, alone, places, 0, alone)
    over, rows = [0] * len(QUEUE), 0
    for r in rules:
        if is_row(r):
            bit = points.mask(r.box)
            over[QUEUE[r.queue]] |= bit
            rows |= bit
    keep = points.all ^ rows
    return Whole(rules, alone, places, rows, Decided(
        tuple(m & keep | o for m, o in zip(alone.by_queue, over)), alone.conflict & keep,
        alone.unmatched & keep, alone.unbeaten))


# ---------------------------------------------------------------------------
# The run
# ---------------------------------------------------------------------------

class Counts(NamedTuple):
    """What the check did over a run."""
    passes: int                    # silent passes logged
    counted: int                   # placements that counted before the check
    refused: int                   # of them, those it refused
    only_row: int                  # notices at which it left the ticket's row alone
    turned: int                    # silent passes the accepted edits turned, less those won back


class Checked(NamedTuple):
    run: Run
    counts: Counts
    stood: tuple[Decided, ...]     # what the list decided at each mark


def run(points: Points, rules: Rules, channel: Channel, price: Price | None = None,
        coin: Coin | None = None, marks: Collection[int] = ()) -> Checked:
    """One list under one channel, arrival by arrival. A `price` is the check; a
    `coin` stands in the log's place; with neither, the check is off."""
    toss = random.Random(coin.seed) if coin else None
    once = coin is not None and not coin.each
    here, log = read(points, rules), Log()
    allowed = [0] * len(QUEUE)                 # the noticed tickets, by the queue each was named
    served: list[str | None] = []
    steps: list[Step] = []
    stood: list[Decided] = []
    counted_all = refused_all = only_row = turned = 0
    for j, ticket in enumerate(channel.arrivals):
        bit = points.mask(ticket)
        decided = queue_at(here.now, bit)
        served.append(decided)
        if not channel.notice(j, decided):
            if not here.rows & bit:
                log.passed(bit, decided)
        else:
            says = channel.says[j]
            log.noticed(bit, says, decided is not None)
            if once and toss.random() >= coin.p:
                best, tried, idle, counted, refused = None, 0, 0, 0, 1
            else:
                best, tried, idle, counted, refused = choose(
                    points, here, ticket, bit, says, allowed, log, price,
                    toss if coin and coin.each else None, coin)
                counted_all += counted
                refused_all += refused
            if best is not None:
                before = log.reads(here.alone).passes
                here = best.whole
                turned += before - log.reads(here.alone).passes
                steps.append(Step(j, decided, "edit", best.widened, tried, idle, best.moved))
            else:
                only_row += refused > 0
                here = read(points, (Rule(ticket, says),) + here.rules)
                steps.append(Step(j, decided, "row", 0, tried, idle))
            for q, i in QUEUE.items():
                allowed[i] = allowed[i] | bit if q == says else allowed[i] & ~bit
        if j + 1 in marks:
            stood.append(here.now)
    return Checked(Run(here.rules, here.now, served, steps),
                   Counts(log.passes, counted_all, refused_all, only_row, turned), tuple(stood))


class Best(NamedTuple):
    whole: Whole
    widened: int
    moved: bool                    # the fewest decisions chose another than the tie order


def choose(points: Points, here: Whole, ticket: Box, bit: int, says: str,
           allowed: list[int], log: Log, price: Price | None, toss: random.Random | None,
           coin: Coin | None) -> tuple[Best | None, int, int, int, int]:
    """The edit a notice calls for, or none; with the lists built, the placements
    containment undid, those that counted and those refused."""
    first = next((n for n, u in enumerate(here.alone.unbeaten) if u & bit), None)
    owner = None if first is None else here.places[first]
    held = settled(here.now, allowed) & ~bit
    before = log.reads(here.alone) if price else None
    by_width: dict[int, list[tuple[int, Rule]]] = {}
    for i, r in enumerate(here.rules):
        if r.queue == says:
            box, n = widened(r.box, ticket)
            by_width.setdefault(n, []).append((i, Rule(box, r.queue)))
    tried = idle = counted = refused = 0
    for n in sorted(by_width):
        left = []
        for i, new in by_width[n]:
            for where, rules in placements(here.rules, i, new, owner):
                tried += 1
                trial = read(points, rules)
                if not trial.now.by_queue[QUEUE[says]] & bit:
                    idle += (where == ABOVE
                             and relation(here.rules[owner].box, new.box) == INSIDE)
                    continue
                if held & ~settled(trial.now, allowed):
                    continue
                counted += 1
                if (toss is not None and toss.random() < coin.p
                        or price and not pays(before, log.reads(trial.alone), price)):
                    refused += 1
                    continue
                left.append((points.otherwise(here.now, trial.now), i, where, trial))
        if left:
            best = min(left, key=lambda c: c[:3])
            return Best(best[3], n, best is not left[0]), tried, idle, counted, refused
    return None, tried, idle, counted, refused
