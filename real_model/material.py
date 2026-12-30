"""
THE LISTS OF `PLAN_REAL_MODEL.md` §1, what their first quarter says, the lists of the
rehearsal, and the channel (§3).

**This is the one module on a run's path that reads the list in force**, and it lets it
out by one door: `Channel.notice` names the owner of a file whose decision was wrong, if
that arrival's draw is below one half. A run is played over `blind`, whose year has its
first list and no other. `Force` is what the checks and the scoring know, and `OM-g2`
holds `texts.py`, `loop.py` and `run.py` to naming none of it.

**`looked` plays `climbs` up to the first quarter and reads no list that came after it**
(§5, rule B). It is all this plan may do with one of its lists before the signature.
"""

from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from statistics import median, quantiles
from typing import Any, Iterable, NamedTuple, Sequence

from real_drift import early, score
from real_drift import material as RM
from real_drift import plan as RD
from real_drift.fetch import file_of
from real_drift.lists import Owners
from real_drift.play import Field, Player

from . import plan


# ---------------------------------------------------------------------------
# The channel
# ---------------------------------------------------------------------------

class Channel:
    """A year's arrivals as whoever repairs its list hears of them."""

    def __init__(self, year: RM.Year, draw: int = plan.DRAW):
        self.case, self.draw, self.in_force = year.case, draw, year.arrivals
        self.files = [a.path for a in year.arrivals]
        self.speaks = RM.heard(year.case, draw, len(year.arrivals))

    def notice(self, j: int, gave: Owners) -> Owners | None:
        """The right owner, `()` for nobody, where a wrong decision is caught."""
        a = self.in_force[j]
        return a.owner if gave != a.owner and self.speaks[j] else None

    def agreed(self, gave: Sequence[Owners]) -> str:
        """Which decisions were right, as the records keep it: a bit an arrival."""
        return RM.bits(a.owner == x for a, x in zip(self.in_force, gave))


def blind(history: dict[str, Any]) -> Field:
    """The files of a year and the list it starts from. Which files there are, and which of
    them arrive, hangs on no list: the lists that came later are left out."""
    return Field(RM.Year(history | {"versions": history["versions"][:1]}))


def patterns_at_the_start(field: Field) -> list[str]:
    """The lines a year starts from, the one that decides first in front."""
    return [x.pattern for x in reversed(field.year.versions[0])]


class Force:
    """What the list in force says at an arrival. For the checks and the scoring alone."""

    def __init__(self, year: RM.Year, field: Field):
        self.year, self.field = year, Field(year) if field.year is not year else field

    def pattern(self, j: int) -> str | None:
        """Of the line that decides that arrival's file, or None where none does."""
        a = self.year.arrivals[j]
        return self.year.versions[a.version][a.line].pattern if a.line >= 0 else None

    def region(self, j: int) -> int:
        """All that line decides."""
        a = self.year.arrivals[j]
        return self.field.decided(a.version, a.line) if a.line >= 0 else 0

    def nobody(self) -> str:
        return RM.bits(not a.owner for a in self.year.arrivals)


# ---------------------------------------------------------------------------
# This plan's lists
# ---------------------------------------------------------------------------

def histories() -> list[Path]:
    """The 145, the largest first."""
    return sorted((f for folder in plan.HISTORIES for f in (plan.KEPT / folder).glob("*.json.gz")),
                  key=lambda p: (-p.stat().st_size, p.name))


def by_name(case: str) -> str:
    return case.lower()


def in_the_quarter(arrivals: int) -> int:
    return arrivals // plan.QUARTER


class Looked(NamedTuple):
    """A list as numbers, with nothing read after its first quarter but how many
    arrivals there are."""
    row: list[Any]                 # what fixes its history
    changes: int
    arrivals: int
    lines: int                     # at the start
    files: int                     # at the start
    notices: tuple[int, ...]       # of `climbs`, in the first quarter of each draw

    @property
    def case(self) -> str:
        return self.row[0]

    @property
    def startable(self) -> bool:
        return self.arrivals >= plan.LEAST_ARRIVALS and self.lines > 0

    def wrong(self, draw: int = plan.DRAW) -> F:
        """What that many notices say `climbs` got wrong."""
        return F(self.notices[draw]) / (F(plan.COVERAGE) * in_the_quarter(self.arrivals))

    def flagged(self, draw: int = plan.DRAW) -> bool:
        return self.startable and self.wrong(draw) >= plan.FLAG


def first_quarter(field: Field, channel: Channel) -> int:
    """How many notices `climbs` hears in it."""
    player, heard = Player(field, plan.CLIMBS), 0
    for j in range(in_the_quarter(len(channel.files))):
        player.forget(j)
        k = field.bit[channel.files[j]]
        owner = channel.notice(j, player.owner[k])
        if owner is None:
            player.silence(j, k)
        else:
            a = channel.in_force[j]
            player.notice(j, k, owner, a.version, a.line)
            heard += 1
    return heard


def up_to_the_quarter(history: dict[str, Any]) -> tuple[RM.Year, int]:
    """A year without the lists that came after its first quarter, and how many arrivals
    it has. Which files arrive hangs on none of its lists."""
    drawn = RM.Year(history | {"versions": history["versions"][:1]}).arrivals
    quarter = in_the_quarter(len(drawn))
    last = drawn[quarter - 1].change if quarter else 0
    return RM.Year(history | {"versions": [v for v in history["versions"] if v[0] <= last]}
                   ), len(drawn)


def looked(path: Path) -> Looked:
    history = RM.load(path)
    year, n = up_to_the_quarter(history)
    lines = len(year.versions[0])
    some: tuple[int, ...] = ()
    if n >= plan.LEAST_ARRIVALS and lines:
        field = Field(year)
        some = tuple(first_quarter(field, Channel(year, d)) for d in plan.DRAWS)
    return Looked(RM.row(history), len(year.changes), n, lines, len(year.first), some)


def flagged(some: Iterable[Looked], draw: int = plan.DRAW) -> list[Looked]:
    return sorted((x for x in some if x.flagged(draw)), key=lambda x: by_name(x.case))


def path_of(case: str) -> Path:
    return next(p for folder in plan.HISTORIES
                if (p := plan.KEPT / folder / file_of(case)).exists())


def digests(some: Sequence[Looked]) -> dict[str, list[Any]]:
    of = {"histories": list(some), "flagged": flagged(some)}
    return {name: [len(xs), RM.sha(sorted(x.row for x in xs))] for name, xs in of.items()}


def quartiles(xs: Iterable[Any]) -> list[float]:
    return [round(float(x), 3) for x in quantiles(xs, n=4, method="inclusive")]


def counts(some: Sequence[Looked]) -> dict[str, Any]:
    """§1's tables and the sums it says beside them."""
    able, taken = [x for x in some if x.startable], flagged(some)
    if len(taken) < 2:
        return {}
    sizes = {name: {"arrivals": quartiles(x.arrivals for x in xs),
                    "lines": quartiles(x.lines for x in xs),
                    "files": quartiles(x.files for x in xs)}
             for name, xs in (("flagged", taken), ("startable", able))}
    sizes["flagged"]["full"] = sum(x.arrivals == RD.ARRIVALS for x in taken)
    short = [x.arrivals for x in taken if x.arrivals < plan.SHORT]
    in_draw = [{x.case for x in flagged(some, d)} for d in plan.DRAWS]
    least = [x for x in some if x.arrivals < plan.LEAST_ARRIVALS]
    return {
        "lists": {"histories": len(some), "short": len(least),
                  "no line at the start": len(some) - len(least) - len(able),
                  "startable": len(able), "flagged": len(taken)},
        **sizes,
        "first quarter": {"notices": quartiles(x.notices[plan.DRAW] for x in taken),
                          "said wrong": quartiles(x.wrong() for x in taken)},
        "said": {"arrivals after it": sum(x.arrivals - in_the_quarter(x.arrivals) for x in taken),
                 "by draw": [len(x) for x in in_draw],
                 "in every draw": len(set.intersection(*in_draw)),
                 "longest": sorted((x.lines for x in taken), reverse=True)[:2],
                 "of the short": [min(short, default=0), max(short, default=0)],
                 "their quarter": [in_the_quarter(x) for x in
                                   (min(short, default=0), max(short, default=0))]}}


# ---------------------------------------------------------------------------
# The rehearsal's lists
# ---------------------------------------------------------------------------

class Spent(NamedTuple):
    """One of `PLAN_REAL_DRIFT.md`'s lists that the flag takes, over its three draws."""
    case: str
    path: Path
    held: bool                     # held out there, and not a development case
    right: dict[str, int]          # of the later arrivals, in draw 0, under each arm there
    after: int                     # how many those are
    bits: dict[str, str]           # and the whole year of `climbs`, as its record keeps it


@lru_cache(maxsize=1)
def spent() -> tuple[Spent, ...]:
    """The 37, from the closed plan's own record, by name."""
    out = []
    for held, part in zip((True, False), score.committed()):
        for r in early.startable(part):
            quarter = in_the_quarter(r.n)
            heard = median(sum(j < quarter for j in early.noticed(r, plan.CLIMBS, d))
                           for d in plan.DRAWS)
            if F(heard) / (F(plan.COVERAGE) * quarter) < plan.FLAG:
                continue
            later = r.all & ~r.quarter(0)
            folders = RD.HELD if held else (RD.DEVELOPMENT["@" in r.case],)
            out.append(Spent(
                r.case, RD.HISTORIES / folders[0] / file_of(r.case), held,
                {arm: (r.right[arm, plan.DRAW] & later).bit_count() for arm in RD.ARMS},
                r.n - quarter, {plan.CLIMBS: r.runs[plan.CLIMBS, plan.DRAW]["right"]}))
    return tuple(sorted(out, key=lambda x: by_name(x.case)))
