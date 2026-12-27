"""
The edit and the check, able to forget, exactly as `PLAN_DRIFT.md` §3 writes them.

**A run is handed what it hears and nothing else** (§5, rule G): the list it
starts from, the arrivals in order, what a reviewer says of each, which arrivals
the channel would report, and `How`, what the arm does. It never learns whether
the reviewer is right, how often a ticket comes, or that anything changed. An
arm that forgets at an arrival is told the arrival and no more. `DR-g3` reads
this file and refuses if it names any of the first two.

**The edit is `edit/editor.py`'s and the check `selfcheck/check.py`'s.** Neither
can hear a second notice at a ticket or forget a first, so the loop is written
anew over their pieces, and `DR-g2` holds it to theirs where neither happens.

**What an arm has heard is kept by arrival.** The memory is each noticed ticket
with the queue it was named; the log, the silent passes and the same notices. A
ticket's last notice stands for it in both, and its earlier one is dropped.

**Forgetting drops what was heard, and never what was done.** The rules already
edited and the rows already placed stay in the list.
"""

from __future__ import annotations

from collections import deque
from typing import Collection, NamedTuple, Sequence

from edit.editor import Channel, placements, settled
from edit.lists import QUEUE, Box, Decided, Points, Rule, Rules, queue_at, widened
from selfcheck.check import Price, Told, Whole, is_row, pays


class How(NamedTuple):
    """What an arm does."""
    edits: bool = True             # a rule may be edited; else every notice is a row
    remembers: bool = True         # earlier notices hold an edit back
    price: Price | None = None     # what a notice weighs, for an arm that checks its log
    empties_at: int | None = None  # it forgets everything when this arrival comes
    window: int | None = None      # it forgets what is this many arrivals old


# ---------------------------------------------------------------------------
# What a run has heard
# ---------------------------------------------------------------------------

class Heard:
    """The notices, one a ticket, and the silent passes, each with its arrival.
    The passes are counts, kept in binary as `selfcheck.check.Log` keeps them:
    plane `b` of a queue holds the tickets whose count has that bit."""

    def __init__(self) -> None:
        self.empty()

    def empty(self) -> None:
        self._notices: dict[Box, tuple[int, int, int, bool]] = {}
        self._silent: deque[tuple[int, int, int]] = deque()
        self._planes: list[list[int]] = [[] for _ in QUEUE]
        self._decided = [0] * len(QUEUE)       # the noticed tickets, by the queue named,
        self._undecided = [0] * len(QUEUE)     # and by whether the list had decided them

    def _count(self, bit: int, q: int, down: bool = False) -> None:
        """One more pass, or one fewer: a carry or a borrow through the planes."""
        planes, b = self._planes[q], 0
        while True:
            if b == len(planes):
                planes.append(0)
            planes[b] ^= bit
            if bool(planes[b] & bit) != down:
                return
            b += 1

    def _named(self, bit: int, q: int, was_decided: bool) -> None:
        kind = self._decided if was_decided else self._undecided
        kind[q] ^= bit

    def passed(self, j: int, bit: int, queue: str) -> None:
        """An arrival the list decided and nobody reported."""
        self._silent.append((j, bit, QUEUE[queue]))
        self._count(bit, QUEUE[queue])

    def noticed(self, j: int, ticket: Box, bit: int, says: str, was_decided: bool) -> None:
        self._drop(ticket)
        self._notices[ticket] = (j, bit, QUEUE[says], was_decided)
        self._named(bit, QUEUE[says], was_decided)

    def _drop(self, ticket: Box) -> None:
        had = self._notices.pop(ticket, None)
        if had is not None:
            self._named(*had[1:])

    def forget(self, last: int) -> None:
        """Whatever was heard at arrival `last` or before."""
        for ticket in [t for t, n in self._notices.items() if n[0] <= last]:
            self._drop(ticket)
        while self._silent and self._silent[0][0] <= last:
            _, bit, q = self._silent.popleft()
            self._count(bit, q, down=True)

    def allowed(self) -> list[int]:
        """The noticed tickets, by the queue each was named."""
        return [d | u for d, u in zip(self._decided, self._undecided)]

    def reads(self, d: Decided) -> Told:
        """The silent passes a list decides as they were served, and the notices
        of each kind it decides as they say."""
        passes = 0
        for m, planes in zip(d.by_queue, self._planes):
            for b, plane in enumerate(planes):
                passes += (m & plane).bit_count() << b
        return Told(passes, *(sum((m & n).bit_count() for m, n in zip(d.by_queue, kind))
                              for kind in (self._decided, self._undecided)))


# ---------------------------------------------------------------------------
# A list, with its rows and without them
# ---------------------------------------------------------------------------

def read(points: Points, rules: Rules) -> Whole:
    """`selfcheck.check.read`, where a ticket may have two rows. The upper one
    wins: they hold the same point, and the earlier of two that cross does."""
    places = tuple(i for i, r in enumerate(rules) if not is_row(r))
    alone = points.decide([rules[i] for i in places])
    if len(places) == len(rules):
        return Whole(rules, alone, places, 0, alone)
    over, rows = [0] * len(QUEUE), 0
    for r in rules:
        if is_row(r):
            bit = points.mask(r.box)
            if not rows & bit:
                over[QUEUE[r.queue]] |= bit
                rows |= bit
    keep = points.all ^ rows
    return Whole(rules, alone, places, rows, Decided(
        tuple(m & keep | o for m, o in zip(alone.by_queue, over)), alone.conflict & keep,
        alone.unmatched & keep, alone.unbeaten))


# ---------------------------------------------------------------------------
# The run
# ---------------------------------------------------------------------------

class Step(NamedTuple):
    """A notice and what was done there."""
    arrival: int
    decided: str | None            # what the list had decided
    did: str                       # "edit", or "row"
    refused: int                   # the placements that counted and the check refused


class Run(NamedTuple):
    rules: Rules
    final: Decided
    served: list[str | None]       # what the list decided at each arrival, as it came
    steps: list[Step]
    stood: tuple[Decided, ...]     # what it decided as each marked arrival came


class Play:
    """One list under one channel. `run` plays it whole; `DR-g2` drives it an
    arrival at a time and reads what it has heard."""

    def __init__(self, points: Points, rules: Rules, how: How) -> None:
        self.points, self.how = points, how
        self.here, self.heard = read(points, rules), Heard()
        self.served: list[str | None] = []
        self.steps: list[Step] = []

    def comes(self, j: int) -> None:
        """What an arm forgets as an arrival comes, before it is decided."""
        if j == self.how.empties_at:
            self.heard.empty()
        if self.how.window is not None:
            self.heard.forget(j - self.how.window)

    def arrival(self, j: int, channel: Channel) -> None:
        self.comes(j)
        ticket, says = channel.arrivals[j], channel.says[j]
        bit = self.points.mask(ticket)
        decided = queue_at(self.here.now, bit)
        self.served.append(decided)
        if not channel.notice(j, decided):
            if not self.here.rows & bit:       # a row decides it whatever the rules do
                self.heard.passed(j, bit, decided)
            return
        self.heard.noticed(j, ticket, bit, says, decided is not None)
        best, refused = None, 0
        # no edit can win at a ticket that has a row: it lies inside every rule that holds it
        if self.how.edits and not self.here.rows & bit:
            best, refused = self.choose(ticket, bit, says)
        self.here = best or read(self.points, (Rule(ticket, says),) + self.here.rules)
        self.steps.append(Step(j, decided, "edit" if best else "row", refused))

    def choose(self, ticket: Box, bit: int, says: str) -> tuple[Whole | None, int]:
        """The edit a notice calls for, or none; and the placements refused."""
        points, here, price = self.points, self.here, self.how.price
        first = next((n for n, u in enumerate(here.alone.unbeaten) if u & bit), None)
        owner = None if first is None else here.places[first]
        allowed = self.heard.allowed()
        held = settled(here.now, allowed) & ~bit if self.how.remembers else 0
        before = self.heard.reads(here.alone) if price else None
        by_width: dict[int, list[tuple[int, Rule]]] = {}
        for i, r in enumerate(here.rules):
            if r.queue == says:
                box, n = widened(r.box, ticket)
                by_width.setdefault(n, []).append((i, Rule(box, r.queue)))
        refused = 0
        for n in sorted(by_width):
            left = []
            for i, new in by_width[n]:
                for where, rules in placements(here.rules, i, new, owner):
                    trial = read(points, rules)
                    if not trial.now.by_queue[QUEUE[says]] & bit:
                        continue
                    if held & ~settled(trial.now, allowed):
                        continue
                    if price and not pays(before, self.heard.reads(trial.alone), price):
                        refused += 1
                        continue
                    left.append((points.otherwise(here.now, trial.now), i, where, trial))
            if left:
                return min(left, key=lambda c: c[:3])[3], refused
        return None, refused


def run(points: Points, rules: Rules, channel: Channel, how: How = How(),
        marks: Collection[int] = ()) -> Run:
    """One list under one channel, arrival by arrival. `marks` are arrivals at
    which what the list decides is kept, as each comes."""
    play, stood = Play(points, rules, how), []
    for j in range(len(channel.arrivals)):
        if j in marks:
            stood.append(play.here.now)
        play.arrival(j, channel)
    return Run(play.here.rules, play.here.now, play.served, play.steps, tuple(stood))


def last_notices(channel: Channel, steps: Sequence[Step], since: int) -> dict[Box, str]:
    """What each ticket noticed at arrival `since` or later was last named."""
    return {channel.arrivals[s.arrival]: channel.says[s.arrival]
            for s in steps if s.arrival >= since}
