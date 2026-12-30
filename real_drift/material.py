"""
THE HISTORIES, their digests, the arrivals drawn from them, and what each list's year
left (`PLAN_REAL_DRIFT.md` §1 and §3).

**Nothing here plays an arm.** `counted` reads the starting list, untouched, against
the list in force at each arrival. That is all this plan may do with a held-out list
before its signature (§5, rule B), and it is what tells the moving lists from the
quiet ones.

What `counted` keeps of a list is numbers: counts, and which arrivals had one thing or
another. No path, no line and no owner leaves this module but to be played.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import random
import statistics
from bisect import bisect_left
from fractions import Fraction as F
from functools import cached_property
from pathlib import Path
from typing import Any, Iterable, NamedTuple, Sequence

from . import plan
from .lists import NOBODY, Deciding, Owners, read

MOVES, QUIET, NEVER_WRONG = "moving", "quiet", "never wrong"
BORN, SHORT, NO_CHANGE, NO_LIST = "born", "short", "no change", "no list"
GROUPS = (MOVES, QUIET, NEVER_WRONG, BORN, SHORT, NO_CHANGE, NO_LIST)


# ---------------------------------------------------------------------------
# The files
# ---------------------------------------------------------------------------

def histories(folders: Iterable[str]) -> list[Path]:
    return sorted(f for folder in folders for f in (plan.HISTORIES / folder).glob("*.json.gz"))


def held_out() -> list[Path]:
    return histories(plan.HELD)


def development() -> list[Path]:
    return histories(plan.DEVELOPMENT)


def load(path: Path) -> dict[str, Any]:
    with gzip.open(path, "rt", encoding="utf8", errors="surrogateescape") as f:
        return json.load(f)


def sha(x: Any) -> str:
    return hashlib.sha256(json.dumps(x, separators=(",", ":")).encode()).hexdigest()


def row(h: dict[str, Any]) -> list[Any]:
    """What fixes a history: its commits, how many changes, and four digests."""
    return [h["repo"], h["start"], h["end"], len(h["commits"]),
            sha([[commit, files] for commit, _, files in h["commits"]]),
            sha(h["versions"]), sha(h["first"]), sha(h["last"])]


# ---------------------------------------------------------------------------
# The arrivals
# ---------------------------------------------------------------------------

class Arrival(NamedTuple):
    change: int                    # which of the year's, from 1
    path: str
    owner: Owners                  # who the list in force just before it names
    version: int                   # that list, by its place among the year's
    line: int                      # the line of it that decides, or -1


class Year:
    """A history, and the arrivals drawn from it."""

    def __init__(self, h: dict[str, Any]):
        self.case: str = h["repo"]
        self.first: list[str] = h["first"]
        self.last: list[str] = h["last"]
        self.versions = [read(text) for _, text in h["versions"]]
        self.since = [k for k, _ in h["versions"]]
        self.changes = [(k, files) for k, (_, _, files) in enumerate(h["commits"], 1) if files]

    @cached_property
    def paths(self) -> list[str]:
        """Every one the year names, in order."""
        return sorted({*self.first, *self.last, *(f for _, some in self.changes for f in some)})

    def in_force(self, change: int) -> int:
        """The version of the list just before a change."""
        return bisect_left(self.since, change) - 1

    @cached_property
    def arrivals(self) -> list[Arrival]:
        rng = random.Random(plan.ARRIVALS_SEED.format(case=self.case))
        drawn = set(rng.sample([k for k, _ in self.changes],
                               min(plan.ARRIVALS, len(self.changes))))
        out, version, now = [], -1, Deciding(())
        for k, files in self.changes:
            if k not in drawn:
                continue
            path = rng.choice(sorted(files))
            if self.in_force(k) != version:
                version = self.in_force(k)
                now = Deciding(self.versions[version])
            out.append(Arrival(k, path, now.owner(path), version, now.line(path)))
        return out


def heard(case: str, draw: int, arrivals: int) -> list[bool]:
    """The channel: at which arrivals a wrong decision would be noticed."""
    rng = random.Random(plan.CHANNEL_SEED.format(case=case, draw=draw))
    return [rng.random() < plan.COVERAGE for _ in range(arrivals)]


# ---------------------------------------------------------------------------
# What the year left
# ---------------------------------------------------------------------------

def bits(some: Iterable[bool]) -> str:
    """Which arrivals, the first in front, as a number in base sixteen."""
    said = "".join("01"[bool(x)] for x in some)
    return format(int(said, 2), "x") if said else "0"


COLUMNS = ("case", "development", "changes", "arrivals", "rules_at_the_start",
           "rules_at_the_end", "list_changes", "files", "paths", "ever", "wrong", "nobody", "new", "gone")


def counted(year: Year, spent: bool) -> dict[str, Any]:
    """A list's year as numbers. `wrong` is which arrivals the untouched list decides
    otherwise than the list in force; `nobody`, those nobody owns; `new`, those whose
    owner is somebody and no rule of the starting list names; `gone`, those where the
    owner the untouched list gives is in no line of the list in force."""
    start, some = Deciding(year.versions[0]), year.arrivals
    named = {x.owners for x in year.versions[0]}
    owners = [{x.owners for x in v} for v in year.versions]
    told = [start.owner(a.path) for a in some]
    return {
        "case": year.case, "development": spent, "changes": len(year.changes),
        "arrivals": len(some), "rules_at_the_start": len(year.versions[0]),
        "rules_at_the_end": len(year.versions[-1]), "list_changes": len(year.versions) - 1,
        "files": len(year.last), "paths": len(year.paths), "ever": any(year.versions),
        "wrong": bits(a.owner != o for a, o in zip(some, told)),
        "nobody": bits(a.owner == NOBODY for a in some),
        "new": bits(a.owner != NOBODY and a.owner not in named for a in some),
        "gone": bits(o != NOBODY and o not in owners[a.version] for a, o in zip(some, told))}


def ones(x: str) -> int:
    return bin(int(x, 16)).count("1")


def group(c: dict[str, Any]) -> str:
    """§1's groups. The two floors were fixed before any held-out list was counted."""
    if not c["arrivals"]:
        return NO_CHANGE
    if c["arrivals"] < plan.LEAST_ARRIVALS:
        return SHORT
    if not c["rules_at_the_start"]:
        return BORN if c["ever"] else NO_LIST
    wrong = F(ones(c["wrong"]), c["arrivals"])
    return MOVES if wrong >= plan.MOVING else QUIET if wrong else NEVER_WRONG


def shown(x: Any, places: int) -> str:
    """As the plan prints a share: rounded from its exact value, a half away from zero."""
    x = F(x)
    whole = int(abs(x) * 10 ** places + F(1, 2))
    return ("-" if x < 0 and whole else "") + (
        f"{whole // 10 ** places}.{whole % 10 ** places:0{places}d}")


def quartiles(xs: Iterable[Any]) -> list[float]:
    return [float(shown(x, 3)) for x in statistics.quantiles(xs, n=4, method="inclusive")]


def counts(lists: Sequence[dict[str, Any]], population: int) -> dict[str, Any]:
    """§1's two tables and its sums. The lists of the population that left no history
    had no change either."""
    of = {g: [c for c in lists if group(c) == g] for g in GROUPS}
    out: dict[str, Any] = {"lists": {g: len(some) for g, some in of.items()}}
    out["lists"][NO_CHANGE] += population - len(lists)
    for name, some in ((MOVES, of[MOVES]), ("all quiet", of[QUIET] + of[NEVER_WRONG]),
                       (BORN, of[BORN])):
        said = {
            "wrong": quartiles(F(ones(c["wrong"]), c["arrivals"]) for c in some),
            "rules_at_the_end": quartiles(c["rules_at_the_end"] for c in some),
            "list_changes": quartiles(c["list_changes"] for c in some),
            "nobody": quartiles(F(ones(c["nobody"]), c["arrivals"]) for c in some)}
        if name != BORN:
            said["rules_at_the_start"] = quartiles(c["rules_at_the_start"] for c in some)
        out[name] = said | {
            "arrivals": sum(c["arrivals"] for c in some),
            "full": sum(c["arrivals"] == plan.ARRIVALS for c in some),
            "wrong_in_all": sum(ones(c["wrong"]) for c in some)}
    out["longest_start"] = max(c["rules_at_the_start"] for c in lists)
    return out
