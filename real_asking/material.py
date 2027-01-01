"""
THE LISTS OF `PLAN_REAL_ASKING.md` §1 and those of its rehearsal, and the two channels
that closed plans did not have (§3).

**This module and `play.py`'s `Person` are the doors by which the list in force gets
out.** A channel names the owner of a file whose decision was wrong, and a person says yes
or no of another file. Programs are played over `Opened.field`, whose year has its first
list and no other.

**Of a new list nothing here reads a list that came after its first quarter**: `looked`,
which is `real_model/material.py`'s, plays `climbs` up to there and stops (§5, rule B).
`Opened` reads them all, and the stage alone opens a new one.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, NamedTuple, Sequence

from real_capable import asking, message, unsure
from real_drift import material as RM
from real_drift.fetch import file_of
from real_drift.lists import Owners
from real_drift.play import Field
from real_model import material as OM
from real_model import plan as OM_plan
from real_model.material import Looked, by_name, flagged, in_the_quarter, looked   # noqa: F401

from . import plan

NEW, OF_A_MODEL, OF_A_YEAR = "new", "PLAN_REAL_MODEL", "PLAN_REAL_DRIFT"
SPENT = (OF_A_MODEL, OF_A_YEAR)        # the two parts of the rehearsal


class Case(NamedTuple):
    group: str
    case: str                          # the repository, and `@year` for an earlier one
    path: Path


# ---------------------------------------------------------------------------
# Which lists
# ---------------------------------------------------------------------------

def histories() -> list[Path]:
    """The new ones, the largest first."""
    return sorted(plan.HISTORIES.glob("*.json.gz"), key=lambda p: (-p.stat().st_size, p.name))


def new(some: Iterable[Looked]) -> list[Case]:
    """Of them, those the flag takes: what the rows read."""
    return [Case(NEW, x.case, plan.HISTORIES / file_of(x.case)) for x in flagged(some)]


def spent() -> list[Case]:
    """The rehearsal's, from the closed plans' own records: the flagged lists of each, but
    for the one that is slower to play than any other."""
    record = json.loads(OM_plan.POPULATION_PATH.read_text())["lists"]
    some = [Case(OF_A_MODEL, x["case"], OM_plan.KEPT / x["folder"] / file_of(x["case"]))
            for x in record if x["flagged"][OM_plan.DRAW] and x["case"] not in unsure.TOO_LARGE]
    return sorted([*some, *(Case(OF_A_YEAR, x.case, x.path) for x in OM.spent())],
                  key=lambda x: x.case)


def digests(some: Sequence[Looked]) -> dict[str, list[Any]]:
    return OM.digests(some)


def counts(some: Sequence[Looked]) -> dict[str, Any]:
    """§1's, from the histories on."""
    got = OM.counts(some)
    if not got:
        return {}
    taken = flagged(some)
    return {"lists": {k: got["lists"][k] for k in ("histories", "startable", "flagged")},
            "flagged": got["flagged"], "first quarter": got["first quarter"],
            "said": {"arrivals after it": got["said"]["arrivals after it"],
                     "in every draw": got["said"]["in every draw"],
                     "short": sum(x.arrivals < plan.SHORT for x in taken)}}


# ---------------------------------------------------------------------------
# A list, opened to be played
# ---------------------------------------------------------------------------

class Opened:
    """`field` is what a program stands on, and `force` what the channel and whoever
    replies know."""

    def __init__(self, history: dict[str, Any]):
        self.year = RM.Year(history)
        self.case = self.year.case
        self.arrivals = len(self.year.arrivals)
        self.quarter = in_the_quarter(self.arrivals)
        self.field = OM.blind(history)
        self.force = OM.Force(self.year, Field(self.year))
        self.endings = message.Endings(self.field)
        self.knows = asking.Reviewer(self.force, OM.Channel(self.year))
        self.bits = [self.field.bit[a.path] for a in self.year.arrivals]
        if self.force.field.paths != self.field.paths:
            raise ValueError("the two readings of a year name its files otherwise")

    def nobody(self) -> str:
        return self.force.nobody()


COLUMNS = ("case", "group", "arrivals", "lines", "files", "notices", "nobody")


def counted(opened: Opened, group: str, notices: Sequence[int]) -> dict[str, Any]:
    """A list as numbers. `notices` are `climbs`' in the first quarter of each draw, and
    `nobody` which arrivals nobody owns."""
    return {"case": opened.case, "group": group, "arrivals": opened.arrivals,
            "lines": len(opened.year.versions[0]), "files": len(opened.year.first),
            "notices": list(notices), "nobody": opened.nobody()}


# ---------------------------------------------------------------------------
# The channels
# ---------------------------------------------------------------------------

class Heard(asking.Heard):
    """Half of the errors, or with `all_of_them` every one after the first quarter."""

    def __init__(self, year: RM.Year, draw: int, all_of_them: bool = False):
        super().__init__(year, draw, all_of_them)
        self.hears_all = all_of_them

    def hear(self, speaks: Sequence[bool]) -> None:
        """Just those arrivals, and no draw's."""
        self.speaks = [x or self.hears_all and j >= self.after for j, x in enumerate(speaks)]


class Checked(Heard):
    """`checks`' channel: each complaint buys so many checks, and one is spent at each of
    the next arrivals that bring none. `fate` says what becomes of a reply (`play.Person`)."""

    def __init__(self, year: RM.Year, draw: int, fate: Any, buys: int = plan.CHECKS):
        super().__init__(year, draw)
        self.fate, self.buys, self.left = fate, buys, 0
        self.between: tuple[Owners, Owners] = ((), ())    # whose the last complaint's file was, and is
        self.checked: list[int] = []                      # the arrivals

    def notice(self, j: int, gave: Owners) -> Owners | None:
        said = super().notice(j, gave)
        if j < self.after:
            return said
        if said is not None:
            self.left += self.buys
            self.between = (gave, said)
            return said
        if not self.left:
            return None
        self.left -= 1
        self.checked.append(j)
        right = self.in_force[j].owner
        knows, errs = self.fate(j, plan.AT_A_CHECK)
        if not knows:
            return None
        if not errs:
            return right if gave != right else None
        if gave != right:                                 # a wrong decision passes for right
            return None
        was, now = self.between                           # and a right one is given away
        return now if now != gave else was
