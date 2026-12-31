"""
THE ELEVEN PROGRAMS over a first year (`PLAN_REAL_BIRTHS.md` §3), and the one that asks.

Seven are `real_drift/play.py`'s, started from the empty list. `line` is
`real_model/loop.py`'s, `climbs` with the line that had just failed handed over whole
where its check lets it: here from the first arrival on, and with no limit of notices.
`shortest` is this plan's. `born` is the first list people wrote, left alone, and `given`
is `line` started from it.

`asks` is `line` told of every wrong decision where none of its rules holds the file, and
not of half of them, as if it asked there. It serves a reading of `BI-i`'s and no row.

**No program is handed anything but the notice**, `reference` apart, which is told the line
of the list in force. `line`, `given` and `asks` run over a year without its later lists.
"""

from __future__ import annotations

from collections import Counter, deque
from typing import Any, NamedTuple, Sequence

from real_drift import play as RD
from real_drift.lists import Deciding, Owners
from real_drift.material import Year, bits, heard
from real_model.loop import Taken, the_line
from real_model.material import Channel, blind

from . import plan, shortest
from .material import from_the_birth

NO_LIMIT = 10 ** 9                     # of the notices `line` may settle
RUN = ("case", "draw", "program", "right", "notices", "rules", "last_right", "did")


class Run(NamedTuple):
    right: list[bool]                  # of each arrival, before its own notice is heard
    rules: int
    last: list[Owners]                 # whose each file is at the end
    did: dict[str, int]                # its notices by what came of them; what it asked


# ---------------------------------------------------------------------------
# This plan's three
# ---------------------------------------------------------------------------

def line(over: RD.Field, channel: Channel, files: Sequence[str], asks: bool = False) -> Run:
    """`over` has the list it starts from, and no other."""
    arm, right = Taken(over, 0, the_line, NO_LIMIT), []
    did: Counter[str] = Counter()
    for j, a in enumerate(channel.in_force):
        arm.forget(j)
        k = over.bit[a.path]
        gave = arm.owner[k]
        right.append(gave == a.owner)
        open_to_all = asks and not any(r.holds >> k & 1 for r in arm.rules)
        did["asked"] += open_to_all
        if right[-1] or not (channel.speaks[j] or open_to_all):
            arm.silence(j, k)
        else:
            arm.hear(j, k, a.owner)
            did["line" if arm.steps[-1].taken else "climbs"] += 1
    return Run(right, len(arm.rules), [arm.owner[over.bit[p]] for p in files],
               {what: n for what, n in did.items() if n})


class Entry(NamedTuple):
    j: int
    path: str
    owner: Owners
    weight: int


def rewriting(year: Year, speaks: Sequence[bool]) -> Run:
    """`shortest`: a silent decision is an entry, a notice another that takes the place of
    all there are for its file, and at each notice the list is written again."""
    tree, rules, right = shortest.Tree(), {}, []
    entries: deque[Entry] = deque()
    heard_of = 0
    for j, (a, said) in enumerate(zip(year.arrivals, speaks)):
        while entries and entries[0].j <= j - plan.WINDOW:
            old = entries.popleft()
            tree.add(old.path, old.owner, -old.weight)
        gave = shortest.owner(rules, a.path)
        right.append(gave == a.owner)
        notice = said and not right[-1]
        if notice:
            for old in [e for e in entries if e.path == a.path]:
                tree.add(old.path, old.owner, -old.weight)
                entries.remove(old)
        now = Entry(j, a.path, a.owner, shortest.NOTICE) if notice else Entry(
            j, a.path, gave, shortest.SILENCE)
        entries.append(now)
        tree.add(now.path, now.owner, now.weight)
        if notice:
            rules = tree.write()
            heard_of += 1
    return Run(right, len(rules), [shortest.owner(rules, p) for p in year.last],
               {"written": heard_of} if heard_of else {})


# ---------------------------------------------------------------------------
# A year under every program and every draw
# ---------------------------------------------------------------------------

def played(h: dict[str, Any], draws: Sequence[int] = plan.DRAWS) -> list[dict[str, Any]]:
    """As the record keeps a run."""
    year = Year(h)
    field, end, out = RD.Field(year), Deciding(year.versions[-1]), []
    at_the_end = [end.owner(p) for p in year.last]
    nothing, given = blind(h), blind(from_the_birth(h))
    first = Deciding(year.versions[1])
    left_alone = Run([first.owner(a.path) == a.owner for a in year.arrivals],
                     len(year.versions[1]), [first.owner(p) for p in year.last], {})

    def keep(draw: int, program: str, right: list[bool], rules: int, last_right: int,
             did: dict[str, int]) -> None:
        out.append({"case": year.case, "draw": draw, "program": program, "right": bits(right),
                    "notices": sum(n for what, n in did.items() if what != "asked"),
                    "rules": rules, "last_right": last_right, "did": did})

    for draw in draws:
        speaks, channel = heard(year.case, draw, len(year.arrivals)), Channel(year, draw)
        some: dict[str, Any] = {arm: RD.play(field, arm, speaks) for arm in plan.RD.ARMS}
        some |= {plan.LINE: line(nothing, channel, year.last),
                 plan.SHORTEST: rewriting(year, speaks), plan.BORN: left_alone,
                 plan.GIVEN: line(given, channel, year.last),
                 plan.ASKS: line(nothing, channel, year.last, asks=True)}
        for program in plan.PLAYED:
            r = some[program]
            last = r.last_right if isinstance(r, RD.Run) else sum(
                a == b for a, b in zip(r.last, at_the_end))
            keep(draw, program, r.right, r.rules, last, r.did)
    return out
