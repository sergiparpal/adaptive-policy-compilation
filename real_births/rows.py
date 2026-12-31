"""
EVERY FIGURE OF `PLAN_REAL_BIRTHS.md`, from the lists as numbers and the runs alone:
`BI-a` to `BI-h` with §0's label, the readings of `BI-i`, the rehearsal's table and its
arithmetic. **It reads no history**, so a clone that holds `runs.json.gz` and not the
histories adjudicates the rows again.

A share is a whole count over a list's arrivals, and stays exact until it is written
down. A list's value, for a program less another, is the median over the three draws.
"""

from __future__ import annotations

import math
import random
import time
from collections import Counter, defaultdict
from fractions import Fraction as F
from statistics import median
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from real_drift.material import shown
from real_drift.rows import mid, said

from . import plan
from .material import by_name, in_no_mans, is_read, long_enough
from .plan import (ASKS, BORN, FOLDER, FREE, GIVEN, LINE, PLAYED, REFERENCE, SHORTEST,
                   UNTOUCHED)

QUARTERS = range(4)


class Read:
    """A list and its runs. An arrival's bit is the higher the earlier it came."""

    def __init__(self, counted: dict[str, Any], runs: Iterable[dict[str, Any]]):
        self.of, self.case, self.n = counted, counted["case"], counted["arrivals"]
        self.all = (1 << self.n) - 1
        self.nobody = int(counted["nobody"], 16)
        self.somebody = self.all & ~self.nobody
        self.runs = {(r["program"], r["draw"]): r for r in runs}
        self.right = {key: int(r["right"], 16) for key, r in self.runs.items()}

    def over(self, say: Callable[[int], Any]) -> Any:
        """The median over the draws."""
        return median(say(d) for d in plan.DRAWS)

    def share(self, program: str, draw: int, among: int) -> F:
        return F((self.right[program, draw] & among).bit_count(), among.bit_count())

    def decided(self, program: str, among: int | None = None) -> F | None:
        some = self.all if among is None else among
        return self.over(lambda d: self.share(program, d, some)) if some else None

    def value(self, a: str, b: str, among: int | None = None) -> F | None:
        """One program less another."""
        some = self.all if among is None else among
        return self.over(lambda d: self.share(a, d, some) - self.share(b, d, some)) \
            if some else None

    def quarter(self, q: int) -> int:
        """The arrivals of one quarter of the year, by count."""
        a, b = (self.n * k // 4 for k in (q, q + 1))
        return ((1 << (b - a)) - 1) << (self.n - b)

    def room(self) -> F:
        """What the reference has over the free program it is least above."""
        return min(self.value(REFERENCE, a) for a in FREE)

    def best_free(self) -> str:
        """After the fact: the free program that decided most right, the plainest first."""
        return max(FREE, key=lambda a: self.decided(a))

    def kept(self, program: str, key: str) -> Any:
        return self.over(lambda d: self.runs[program, d][key])

    def asked(self, draw: int) -> int:
        return self.runs[ASKS, draw]["did"].get("asked", 0)


def reads(lists: Sequence[dict[str, Any]], runs: Iterable[dict[str, Any]]) -> list[Read]:
    """The lists that are played, by name."""
    of = defaultdict(list)
    for r in runs:
        of[r["case"]].append(r)
    return [Read(c, of[c["case"]]) for c in by_name(lists) if long_enough(c)]


def of_the_rows(some: Iterable[Read]) -> list[Read]:
    return [r for r in some if is_read(r.of)]


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

Each = Callable[[Read], "F | None"]


class Row(NamedTuple):
    each: Each                                         # a list's value
    passes: Callable[[F], bool] | None                 # counted in lists; else the median
    statistic: str


def less(a: str, b: str, among: Callable[[Read], int] | None = None) -> Each:
    return lambda r: r.value(a, b, among(r) if among else None)


def above(x: F) -> bool:
    return x > 0


OVER = "over the arrivals: "
MEDIAN = OVER + "the median over the lists of "
ROWS = {
    "BI-a": Row(less(LINE, UNTOUCHED), above,
                OVER + "of the lists, those where line less untouched is above zero"),
    "BI-b": Row(less(LINE, FOLDER), None, MEDIAN + "line less folder"),
    "BI-c": Row(less(LINE, FOLDER, lambda r: r.somebody), None,
                "over the arrivals whose right owner is somebody: the median over the lists of "
                "line less folder"),
    "BI-d": Row(less(SHORTEST, LINE), None, MEDIAN + "shortest less line"),
    "BI-e": Row(less(GIVEN, LINE, lambda r: r.quarter(0)), None,
                "over the first quarter of the arrivals: the median over the lists of given "
                "less line"),
    "BI-f": Row(less(GIVEN, LINE, lambda r: r.quarter(3)), None,
                "over the last quarter of the arrivals: the median over the lists of given "
                "less line"),
    "BI-g": Row(less(REFERENCE, LINE), None, MEDIAN + "reference less line"),
    "BI-h": Row(Read.room, lambda x: x >= plan.BI_H_ROOM,
                OVER + "of the lists, those where reference less each of the seven free "
                "programs is 0.05 or more"),
}


def values(some: Iterable[Read], row: Row) -> list[F]:
    return [v for r in some if (v := row.each(r)) is not None]


def statistic(vs: Sequence[F], row: Row) -> F:
    return F(sum(map(row.passes, vs)), len(vs)) if row.passes else median(vs)


def holds(name: str, x: F) -> bool:
    return x <= plan.LINES[name] if name in plan.AT_MOST else x >= plan.LINES[name]


def tally(some: Iterable[Read], row: Row) -> dict[str, Any]:
    vs = values(some, row)
    if not vs:
        return {"of": 0, "decimal": None}
    x = statistic(vs, row)
    out = {"lists": sum(map(row.passes, vs))} if row.passes else {}
    return out | {"of": len(vs), "exact": str(x), "decimal": said(x)}


def adjudicated(name: str, some: Iterable[Read]) -> dict[str, Any]:
    """A row's value and its label: thin when leaving out one list turns it."""
    some, row, line = list(some), ROWS[name], plan.LINES[name]
    vs = values(some, row)
    out = {"statistic": row.statistic, "value": tally(some, row),
           "holds_at": "<=" if name in plan.AT_MOST else ">=",
           "line": {"exact": str(line), "decimal": said(line)}}
    if not vs:
        return out | {"verdict": "unadjudicable", "unadjudicable": True, "why": "no list"}
    held = holds(name, statistic(vs, row))
    without = [vs[:k] + vs[k + 1:] for k in range(len(vs))]
    return out | {"holds": held,
                  "thin": any(holds(name, statistic(w, row)) != held for w in without if w)}


def verdicts(some: Iterable[Read]) -> dict[str, Any]:
    """On the lists the rows read, and no other."""
    read = of_the_rows(some)
    return {name: adjudicated(name, read) for name in ROWS}


def tallies(some: Iterable[Read]) -> dict[str, Any]:
    """The rows' statistics where no verdict is read."""
    some = list(some)
    return {name: tally(some, row) for name, row in ROWS.items()}


def by_list(some: Iterable[Read]) -> dict[str, Any]:
    """What each list brings to each row."""
    return {"columns": ["case", "arrivals", "read by the rows", *ROWS],
            "lists": [[r.case, r.n, is_read(r.of), *(said(row.each(r)) for row in ROWS.values())]
                      for r in some]}


# ---------------------------------------------------------------------------
# The readings of BI-i
# ---------------------------------------------------------------------------

def signs(gain: Sequence[F]) -> dict[str, int]:
    return {"above": sum(x > 0 for x in gain), "level": sum(x == 0 for x in gain),
            "below": sum(x < 0 for x in gain)}


def programs(some: Sequence[Read]) -> dict[str, Any]:
    out: dict[str, Any] = {"lists": len(some)}
    for a in PLAYED:
        out[a] = {
            "decided_right": mid(r.decided(a) for r in some),
            "where_somebody_owns": mid(r.decided(a, r.somebody) for r in some),
            "by_quarter": [mid(r.decided(a, r.quarter(q)) for r in some) for q in QUARTERS],
            "less_untouched": mid(r.value(a, UNTOUCHED) for r in some),
            **signs([r.value(a, UNTOUCHED) for r in some]),
            "notices": mid(r.kept(a, "notices") for r in some)}
    return out


def born_in(r: Read) -> int:
    return time.gmtime(r.of["born"]).tm_year


def other_lists(read: Sequence[Read], every: Sequence[Read]) -> dict[str, Any]:
    """The rows on more lists, and on fewer."""
    return {
        "with_the_small_lists": tallies(every),
        "read_by_no_closed_plan": tallies(r for r in read if not r.of["met"]),
        "of_an_organisation_no_plan_had_met":
            tallies(r for r in read if not r.of["organisation_met"]),
        "by_the_year_of_the_birth": {str(y): tallies(r for r in read if born_in(r) == y)
                                     for y in sorted(set(map(born_in, read)))}}


def other_programs(read: Sequence[Read]) -> dict[str, Any]:
    """Three rows for each free program, and against the best of each list."""
    def say(row: str, each: Each) -> dict[str, Any]:
        return tally(read, ROWS[row]._replace(each=each))
    return {
        "BI-a": {a: say("BI-a", less(a, UNTOUCHED)) for a in FREE},
        "BI-b": {a: say("BI-b", less(a, FOLDER)) for a in FREE if a != FOLDER},
        "BI-g": {a: say("BI-g", less(REFERENCE, a)) for a in FREE}
        | {"the best free program of each list, after the fact":
           say("BI-g", lambda r: r.value(REFERENCE, r.best_free()))},
        "the best free program": dict(Counter(r.best_free() for r in read))}


def beside(read: Sequence[Read], a: str, b: str) -> dict[str, Any]:
    gain = [r.value(a, b) for r in read]
    return {"median": mid(gain), **signs(gain),
            "where_somebody_owns": mid(r.value(a, b, r.somebody) for r in read),
            "by_quarter": [mid(r.value(a, b, r.quarter(q)) for r in read) for q in QUARTERS]}


def harm(read: Sequence[Read]) -> dict[str, Any]:
    """Where a program ends below the empty list: by how much, and at which arrivals,
    those it gives to somebody and nobody owns, over the three draws."""
    out: dict[str, Any] = {}
    for a in PLAYED[1:]:
        these = [r for r in read if r.value(a, UNTOUCHED) < 0]
        lost = [(r, r.nobody & ~r.right[a, d], r.somebody & r.right[a, d])
                for r in these for d in plan.DRAWS]
        out[a] = {
            "lists_below": len(these), "by": mid(r.value(a, UNTOUCHED) for r in these),
            "by_at_most": said(min((r.value(a, UNTOUCHED) for r in these), default=None)),
            "arrivals_turned_wrong": sum(x.bit_count() for _, x, _ in lost),
            "arrivals_put_right": sum(x.bit_count() for _, _, x in lost),
            "turned_wrong_by_quarter": [sum((x & r.quarter(q)).bit_count() for r, x, _ in lost)
                                        for q in QUARTERS],
            "share_nobody_owns": mid(in_no_mans(r.of) for r in these)}
    return out


def when(read: Sequence[Read]) -> dict[str, Any]:
    """`reference` less `line` by quarter, for the lists `BI-h` counts and the rest."""
    of = {"with_room": [r for r in read if ROWS["BI-h"].passes(r.room())]}
    of["without"] = [r for r in read if r not in of["with_room"]]
    return {name: {"lists": len(some), **beside(some, REFERENCE, LINE)}
            for name, some in of.items()}


def asking(read: Sequence[Read]) -> dict[str, Any]:
    return beside(read, ASKS, LINE) | {
        "asked": mid(r.over(r.asked) for r in read),
        "asked_of_its_arrivals": mid(F(r.over(r.asked), r.n) for r in read),
        "asked_in_all_over_the_draws": sum(r.asked(d) for r in read for d in plan.DRAWS),
        "notices": {a: mid(r.kept(a, "notices") for r in read) for a in (ASKS, LINE)}}


def at_the_end(read: Sequence[Read]) -> dict[str, Any]:
    """How long each list is, beside the one people had by then, and of how many of the
    repository's files the two say the same."""
    return {"people": {"rules": mid(r.of["rules_at_the_end"] for r in read)}} | {
        a: {"rules": mid(r.kept(a, "rules") for r in read),
            "files_alike": mid(F(r.kept(a, "last_right"), r.of["files"]) for r in read)}
        for a in PLAYED}


def notices(read: Sequence[Read]) -> dict[str, Any]:
    """What came of them, over the three draws."""
    out = {}
    for a in PLAYED:
        did: Counter[str] = Counter()
        for r in read:
            for d in plan.DRAWS:
                did.update(r.runs[a, d]["did"])
        out[a] = dict(did.most_common())
    return out


def readings(held: Sequence[Read], rehearsal: Sequence[Read]) -> dict[str, Any]:
    read, then = of_the_rows(held), of_the_rows(rehearsal)
    return {
        "programs": programs(read),
        "other_lists": other_lists(read, held),
        "other_programs": other_programs(read),
        "line_beside_born": beside(read, LINE, BORN),
        "harm": harm(read),
        "when_the_room_is_there": when(read),
        "asking_at_an_impasse": asking(read),
        "at_the_end": at_the_end(read),
        "notices": notices(read),
        "the_rehearsal": {
            "rows": tallies(then), "with_the_small_lists": tallies(rehearsal),
            "programs": programs(then), "other_programs": other_programs(then),
            "line_beside_born": beside(then, LINE, BORN), "harm": harm(then),
            "when_the_room_is_there": when(then), "asking_at_an_impasse": asking(then),
            "at_the_end": at_the_end(then), "by_list": by_list(rehearsal)}}


# ---------------------------------------------------------------------------
# §0's two tables: the rehearsal, and what it says of the rows
# ---------------------------------------------------------------------------

def rehearsed(some: Sequence[Read]) -> dict[str, Any]:
    """§0's table and the bullets under it, as the plan prints them."""
    read, four = of_the_rows(some), lambda xs: shown(median(xs), 4)      # noqa: E731
    table = {}
    for a in PLAYED:
        gain = signs([r.value(a, UNTOUCHED) for r in read])
        table[a] = (four(r.decided(a) for r in read), four(r.decided(a, r.somebody) for r in read),
                    *(four(r.decided(a, r.quarter(q)) for r in read) for q in (0, 3)),
                    gain["above"], gain["below"], *(median(r.kept(a, key) for r in read)
                                                    for key in ("notices", "rules")))
    small = {name: tally(some, ROWS[name]) for name in ROWS}
    return {
        "with_200_arrivals": len(some), "read": len(read),
        "development": sum(r.of["development"] for r in read),
        "rules_at_the_birth": median(r.of["rules_at_the_birth"] for r in read),
        "rules_at_the_end": median(r.of["rules_at_the_end"] for r in read),
        "table": table,
        "asked": median(r.over(r.asked) for r in read),
        "asks_less_line": four(r.value(ASKS, LINE) for r in read),
        "with_the_small_ones": {name: t["lists"] if "lists" in t else shown(F(t["exact"]), 4)
                                for name, t in small.items()}}


def drawn(way: str, cases: Sequence[str], near: Sequence[Sequence[str]], rng: random.Random
          ) -> list[str]:
    """As many of the rehearsal's births as lists the rows read."""
    if way == "matched":
        return [rng.choice(some) for some in near]
    pool = [rng.choice(cases) for _ in cases] if way == "twice" else cases
    return [rng.choice(pool) for _ in near]


def arithmetic(some: Sequence[Read], held: Sequence[dict[str, Any]]) -> dict[str, tuple]:
    """§0's second table. The rehearsal's births are drawn again in three ways: as they
    are; from a rehearsal itself drawn again; and each held-out list by one of the five
    births closest in how many arrivals nobody owns. Of the held-out lists it reads that
    share, and nothing else."""
    births = {r.case: r for r in of_the_rows(some)}
    cases, shares = sorted(births), [in_no_mans(c) for c in by_name(held) if is_read(c)]
    unowned = {c: in_no_mans(r.of) for c, r in births.items()}
    near = [sorted(cases, key=lambda c: (abs(unowned[c] - x), c))[:plan.CLOSEST] for x in shares]
    n, out = len(near), {}
    for name, row in ROWS.items():
        each = {c: row.each(births[c]) for c in cases}
        if row.passes:
            whole, over = {c: int(row.passes(x)) for c, x in each.items()}, n
            worth = lambda xs: sum(xs)                                   # noqa: E731
        else:                          # twice the median, over a denominator they share
            scale = math.lcm(*(x.denominator for x in each.values()))
            whole, over = {c: int(x * scale) for c, x in each.items()}, 2 * scale
            worth = lambda xs: (s := sorted(xs))[(n - 1) // 2] + s[n // 2]      # noqa: E731
        line, often = plan.LINES[name] * over, []
        for way in plan.WAYS:
            rng = random.Random(plan.ARITHMETIC_SEED.format(row=name, way=way))
            got = sorted(worth([whole[c] for c in drawn(way, cases, near, rng)])
                         for _ in range(plan.TIMES))
            ok = sum(x <= line if name in plan.AT_MOST else x >= line for x in got)
            often.append((f"{ok / plan.TIMES:.2f}", got))
        tail, middle = plan.TIMES // 20, often[1][1]
        x = statistic(list(each.values()), row)
        out[name] = (f"{sum(whole.values())} of {len(cases)}" if row.passes else signed(x, 4),
                     *(said_ for said_, _ in often),
                     *(f"{float(F(middle[k], over)):+.3f}" for k in (tail, -tail - 1)))
    return out


def signed(x: F, places: int) -> str:
    return ("" if x < 0 else "+") + shown(x, places)
