"""
THE FIRST YEARS, their digests, and what each left (`PLAN_REAL_BIRTHS.md` §1 and §3).

A history is `real_drift/`'s, with two lists at its start: none, and then the one that
was born. So at the first arrival the list in force is the first people wrote, and a
program that starts from version 0 starts from nothing.

**Nothing here plays a program.** `counted` reads the list in force at each arrival, which
is all this plan may do with a held-out list before its signature (§5, rule B). What it
keeps is numbers: no path, no line and no owner leaves this module but to be played.

The rehearsal's births are `PLAN_REAL_DRIFT.md`'s, held out and development, cut at the
birth of their list.
"""

from __future__ import annotations

import json
import time
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable, Sequence

from real_drift import material as RD
from real_drift.lists import NOBODY
from real_drift.material import Year, bits, load, ones, quartiles, row, sha  # noqa: F401

from . import plan

MET = {"results_real_lists/population.json": ("ownership", lambda r: r[0]),
       "results_real_drift/population.json": ("development", lambda r: r[0].partition("@")[0]),
       "results_real_model/population.json": ("lists", lambda r: r["case"])}


# ---------------------------------------------------------------------------
# What the closed plans had met
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def met() -> dict[str, frozenset[str]]:
    """The repositories whose list a closed plan read, by the record that says so."""
    return {file: frozenset(name(r) for r in json.loads(Path(file).read_text())[part])
            for file, (part, name) in MET.items()}


def organisation(case: str) -> str:
    return case.partition("/")[0].lower()


@lru_cache(maxsize=1)
def organisations_met() -> frozenset[str]:
    return frozenset(organisation(case) for some in met().values() for case in some)


def read_before(case: str) -> bool:
    """Its last version, or its last year."""
    return any(case in some for some in met().values())


def played_before(case: str, born: int) -> bool:
    """A closed plan has played a part of this year: it read the list, and the year the
    closed plans played, the one that starts at `plan.BEFORE` less a year or later, begins
    before this one ends."""
    return read_before(case) and born + plan.YEAR > plan.BEFORE


# ---------------------------------------------------------------------------
# The histories
# ---------------------------------------------------------------------------

def held_out() -> list[Path]:
    return sorted(plan.HISTORIES.glob("*.json.gz"))


def rehearsed() -> list[Path]:
    return [*RD.held_out(), *RD.development()]


def cut(h: dict[str, Any]) -> dict[str, Any] | None:
    """A year of `real_drift/`'s from the birth of its list on, or None where the list was
    there already, or never was."""
    lists = Year(h).versions
    first = next((i for i, v in enumerate(lists) if v), None)
    if not first:
        return None
    k = h["versions"][first][0]
    before = [f for _, _, files in h["commits"][:k] for f in files]
    return h | {"born": h["commits"][k - 1][1], "first": sorted({*h["first"], *before}),
                "commits": h["commits"][k:],
                "versions": [[0, None], [0, h["versions"][first][1]],
                             *([j - k, text] for j, text in h["versions"][first + 1:])]}


def from_the_birth(h: dict[str, Any]) -> dict[str, Any]:
    """The same year for a program that starts from the first list people wrote."""
    return h | {"versions": h["versions"][1:]}


# ---------------------------------------------------------------------------
# What the year left
# ---------------------------------------------------------------------------

COLUMNS = ("case", "rehearsal", "development", "born", "changes", "arrivals", "bytes", "owners",
           "nobody", "rules_at_the_birth", "rules_at_the_end", "list_changes", "files", "met",
           "organisation_met")


def counted(h: dict[str, Any], rehearsal: bool = False, development: bool = False
            ) -> dict[str, Any]:
    """A first year as numbers. `nobody` is which arrivals nobody owns, those the empty
    list decides right; `owners`, how many there are among the right ones, nobody included."""
    year = Year(h)
    some = year.arrivals
    return {
        "case": year.case, "rehearsal": rehearsal, "development": development, "born": h["born"],
        "changes": len(h["commits"]), "arrivals": len(some),
        "bytes": len((h["versions"][-1][1] or "").encode()),
        "owners": len({a.owner for a in some}), "nobody": bits(a.owner == NOBODY for a in some),
        "rules_at_the_birth": len(year.versions[1]), "rules_at_the_end": len(year.versions[-1]),
        "list_changes": len(year.versions) - 2, "files": len(year.last),
        "met": read_before(year.case),
        "organisation_met": organisation(year.case) in organisations_met()}


def long_enough(c: dict[str, Any]) -> bool:
    """It is played: 200 arrivals, and a list that reached 1,000 bytes. The rehearsal's
    lists all passed a floor like it where they were taken from."""
    return c["arrivals"] >= plan.LEAST_ARRIVALS and (
        c["rehearsal"] or c["bytes"] >= plan.LEAST_BYTES)


def is_read(c: dict[str, Any]) -> bool:
    """The rows read it."""
    return long_enough(c) and c["owners"] >= plan.LEAST_OWNERS


def in_no_mans(c: dict[str, Any]) -> F:
    """The share of its arrivals that nobody owns."""
    return F(ones(c["nobody"]), c["arrivals"])


def counts(lists: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """§1's last steps and its table."""
    some = [c for c in lists if c["arrivals"] >= plan.LEAST_ARRIVALS]
    read = [c for c in lists if is_read(c)]
    out: dict[str, Any] = {"lists": {
        "histories": len(lists), "200 arrivals": len(some),
        "1,000 bytes": sum(map(long_enough, lists)), "read": len(read)}}
    if len(read) < 2:
        return out
    of = lambda key: quartiles(c[key] for c in read)                    # noqa: E731
    years = Counter(str(time.gmtime(c["born"]).tm_year) for c in read)
    out["read"] = {
        "nobody": quartiles(map(in_no_mans, read)),
        **{key: of(key) for key in ("arrivals", "rules_at_the_birth", "rules_at_the_end",
                                    "list_changes", "owners", "files")},
        "arrivals_in_all": sum(c["arrivals"] for c in read),
        "full": sum(c["arrivals"] == plan.ARRIVALS for c in read),
        "nobody_in_all": sum(ones(c["nobody"]) for c in read),
        "met": sum(c["met"] for c in read),
        "of_an_organisation_not_met": sum(not c["organisation_met"] for c in read),
        "born": dict(sorted(years.items()))}
    return out


def by_name(some: Iterable[Any], case: Any = lambda c: c["case"]) -> list[Any]:
    return sorted(some, key=case)
