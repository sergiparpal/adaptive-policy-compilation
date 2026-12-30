"""
EVERY FIGURE OF `PLAN_REAL_DRIFT.md`, from the lists as numbers and the runs alone:
`OW-a` to `OW-h` with §0's label, the readings of `OW-i`, the rehearsal's table and
its arithmetic. **It reads no history**, so a clone that holds `runs.json.gz` and not
the histories adjudicates the rows again.

A share is a whole count over a list's arrivals, and stays exact until it is written
down. A list's value, for an arm less another, is the median over the three draws.
"""

from __future__ import annotations

import random
from collections import Counter, defaultdict
from fractions import Fraction as F
from statistics import median
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from . import plan
from .material import BORN, GROUPS, MOVES, NEVER_WRONG, QUIET, group, ones, shown

UNTOUCHED, TABLE, FOLDER, TOLD, CHECKED, CLIMBS, REFERENCE = plan.ARMS
RUN = ("case", "draw", "arm", "right", "notices", "rules", "last_right", "did")


class Read:
    """A list and its runs. An arrival's bit is the higher the earlier it came."""

    def __init__(self, counted: dict[str, Any], runs: Iterable[dict[str, Any]]):
        self.of, self.case, self.n = counted, counted["case"], counted["arrivals"]
        self.group = group(counted)
        self.all = (1 << self.n) - 1
        self.runs = {(r["arm"], r["draw"]): r for r in runs}
        self.right = {key: int(r["right"], 16) for key, r in self.runs.items()}
        self.wrong, self.nobody, self.new, self.gone = (
            int(counted[k], 16) for k in ("wrong", "nobody", "new", "gone"))

    def over(self, say: Callable[[int], Any]) -> Any:
        """The median over the draws."""
        return median(say(d) for d in plan.DRAWS)

    def share(self, arm: str, draw: int, among: int) -> F:
        return F((self.right[arm, draw] & among).bit_count(), among.bit_count())

    def decided(self, arm: str, among: int | None = None) -> F | None:
        some = self.all if among is None else among
        return self.over(lambda d: self.share(arm, d, some)) if some else None

    def value(self, a: str, b: str, among: int | None = None) -> F | None:
        """One arm less another."""
        some = self.all if among is None else among
        return self.over(lambda d: self.share(a, d, some) - self.share(b, d, some)) \
            if some else None

    def last(self, arm: str) -> F:
        """Over the files at the end, by the last list in force."""
        return F(self.over(lambda d: self.runs[arm, d]["last_right"]), self.of["files"])

    def last_less_untouched(self, arm: str) -> int:
        return self.over(lambda d: self.runs[arm, d]["last_right"]
                         - self.runs[UNTOUCHED, d]["last_right"])

    def quarter(self, q: int) -> int:
        """The arrivals of one quarter of the year, by count."""
        a, b = (self.n * k // 4 for k in (q, q + 1))
        return ((1 << (b - a)) - 1) << (self.n - b)

    def best_free(self) -> str:
        """After the fact: the free arm that decided most right, the plainest first."""
        return max(plan.FREE, key=lambda a: self.decided(a) or 0)


def reads(lists: Sequence[dict[str, Any]], runs: Iterable[dict[str, Any]]) -> list[Read]:
    of = defaultdict(list)
    for r in runs:
        of[r["case"]].append(r)
    return [Read(c, of[c["case"]]) for c in sorted(lists, key=lambda c: c["case"])
            if c["arrivals"]]


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

Each = Callable[[Read], "F | None"]


class Row(NamedTuple):
    group: str
    each: Each                                         # a list's value
    passes: Callable[[F], bool] | None                 # counted in lists; else the median
    statistic: str


def less(a: str, b: str, among: Callable[[Read], int] | None = None) -> Each:
    return lambda r: r.value(a, b, among(r) if among else None)


def new_owners(r: Read) -> F | None:
    bad = r.wrong.bit_count()
    return F((r.wrong & r.new).bit_count(), bad) if bad else None


def above(x: F) -> bool:
    return x > 0


def not_below(x: F) -> bool:
    return x >= 0


def the_rows(among: Callable[[Read], int] | None = None) -> dict[str, Row]:
    """§0's rows, over all the arrivals or over some of each list's."""
    of = "over the arrivals: "
    return {
        "OW-a": Row(MOVES, less(CHECKED, UNTOUCHED, among), above,
                    of + "of the moving lists, those where checked less untouched is above zero"),
        "OW-b": Row(QUIET, less(CHECKED, UNTOUCHED, among), not_below,
                    of + "of the quiet lists, those where checked less untouched is not below zero"),
        "OW-c": Row(MOVES, less(CHECKED, FOLDER, among), None,
                    of + "the median over the moving lists of checked less folder"),
        "OW-d": Row(MOVES, less(CLIMBS, UNTOUCHED, among), above,
                    of + "of the moving lists, those where climbs less untouched is above zero"),
        "OW-e": Row(QUIET, less(CLIMBS, UNTOUCHED, among), not_below,
                    of + "of the quiet lists, those where climbs less untouched is not below zero"),
        "OW-f": Row(MOVES, less(CLIMBS, FOLDER, among), None,
                    of + "the median over the moving lists of climbs less folder"),
        "OW-g": Row(MOVES, less(REFERENCE, CLIMBS, among), None,
                    of + "the median over the moving lists of reference less climbs"),
        "OW-h": Row(MOVES, new_owners, None,
                    "the arrivals the untouched list gets wrong: the median over the moving lists "
                    "of the share whose right owner is somebody no rule of the old list names")}


ROWS = the_rows()


def values(some: Iterable[Read], row: Row) -> list[F]:
    return [v for r in some if r.group == row.group and (v := row.each(r)) is not None]


def statistic(vs: Sequence[F], row: Row) -> F:
    return F(sum(map(row.passes, vs)), len(vs)) if row.passes else median(vs)


def said(x: F | int | None) -> Any:
    return None if x is None else round(float(x), 6)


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
    out = {"statistic": row.statistic, "value": tally(some, row), "holds_at": ">=",
           "line": {"exact": str(line), "decimal": float(line)}}
    if not vs:
        return out | {"verdict": "unadjudicable", "unadjudicable": True, "why": "no list"}
    holds = statistic(vs, row) >= line
    without = [vs[:k] + vs[k + 1:] for k in range(len(vs))]
    return out | {"holds": holds,
                  "thin": any((statistic(w, row) >= line) != holds for w in without if w)}


def verdicts(some: Sequence[Read]) -> dict[str, Any]:
    return {name: adjudicated(name, some) for name in ROWS}


def tallies(some: Sequence[Read], rows: dict[str, Row] | None = None) -> dict[str, Any]:
    """The rows' statistics where no verdict is read."""
    return {name: tally(some, row) for name, row in (rows or ROWS).items()}


def by_list(some: Iterable[Read]) -> dict[str, Any]:
    """What each list brings to each row."""
    return {"columns": ["case", "group", "arrivals", *ROWS],
            "lists": [[r.case, r.group, r.n, *(said(row.each(r)) if row.group == r.group else None
                                               for row in ROWS.values())] for r in some]}


# ---------------------------------------------------------------------------
# The readings of OW-i
# ---------------------------------------------------------------------------

def mid(xs: Iterable[Any]) -> float | None:
    xs = [x for x in xs if x is not None]
    return said(median(xs)) if xs else None


def of_group(some: Iterable[Read], name: str) -> list[Read]:
    return [r for r in some if r.group == name]


def arms(some: Sequence[Read]) -> dict[str, Any]:
    """Every arm on every group."""
    out: dict[str, Any] = {}
    for g in GROUPS:
        if not (these := of_group(some, g)):
            continue
        out[g] = {"lists": len(these)}
        for arm in plan.ARMS:
            gain = [r.value(arm, UNTOUCHED) for r in these]
            out[g][arm] = {"decided_right": mid(r.decided(arm) for r in these),
                           "less_untouched": mid(gain), "above": sum(x > 0 for x in gain),
                           "level": sum(x == 0 for x in gain), "below": sum(x < 0 for x in gain)}
    return out


def other_arms(some: Sequence[Read]) -> dict[str, Any]:
    """The rows for the other free arms, and against the best of each list."""
    def say(row: str, each: Each) -> dict[str, Any]:
        return tally(some, ROWS[row]._replace(each=each))
    return {
        "OW-a": {a: say("OW-a", less(a, UNTOUCHED)) for a in (TABLE, FOLDER, TOLD)},
        "OW-b": {a: say("OW-b", less(a, UNTOUCHED)) for a in (TABLE, FOLDER, TOLD)},
        "OW-c": {a: say("OW-c", less(CHECKED, a)) for a in plan.FREE if a != CHECKED},
        "OW-g": {a: say("OW-g", less(REFERENCE, a)) for a in plan.FREE}
        | {"the best free arm of each list, after the fact":
           say("OW-g", lambda r: r.value(REFERENCE, r.best_free()))},
        "the best free arm": dict(Counter(r.best_free() for r in of_group(some, MOVES))),
        "groups": [MOVES, QUIET]}


def harm(some: Sequence[Read]) -> dict[str, Any]:
    """Where an arm ends below the untouched list: by how much, and at which arrivals,
    those it gets wrong and the untouched list right, over the three draws."""
    out: dict[str, Any] = {}
    for g in (MOVES, QUIET, NEVER_WRONG):
        for arm in plan.ARMS[1:]:
            these = [r for r in of_group(some, g) if r.value(arm, UNTOUCHED) < 0]
            lost = [(r, r.right[UNTOUCHED, d] & ~r.right[arm, d], r.wrong & r.right[arm, d])
                    for r in these for d in plan.DRAWS]
            out.setdefault(g, {})[arm] = {
                "lists_below": len(these),
                "by": mid(r.value(arm, UNTOUCHED) for r in these),
                "by_at_most": said(min((r.value(arm, UNTOUCHED) for r in these), default=None)),
                "arrivals_turned_wrong": sum(x.bit_count() for _, x, _ in lost),
                "arrivals_put_right": sum(x.bit_count() for _, _, x in lost),
                "turned_wrong_by_quarter": [sum((x & r.quarter(q)).bit_count() for r, x, _ in lost)
                                            for q in range(4)],
                "turned_wrong_that_nobody_owns": sum((x & r.nobody).bit_count()
                                                     for r, x, _ in lost)}
    return out


def by_quarter(some: Sequence[Read]) -> dict[str, Any]:
    return {g: {arm: [mid(r.decided(arm, r.quarter(q)) for r in of_group(some, g))
                      for q in range(4)] for arm in plan.ARMS}
            for g in (MOVES, QUIET, BORN) if of_group(some, g)}


def last_list(some: Sequence[Read]) -> dict[str, Any]:
    """Each arm's last list against the last in force, over the files at the end."""
    out: dict[str, Any] = {}
    for g in GROUPS:
        if not (these := of_group(some, g)):
            continue
        for arm in plan.ARMS:
            gain = [r.last_less_untouched(arm) for r in these]
            out.setdefault(g, {})[arm] = {
                "decided_right": mid(r.last(arm) for r in these),
                "above": sum(x > 0 for x in gain), "level": sum(x == 0 for x in gain),
                "below": sum(x < 0 for x in gain),
                "rules": mid(r.over(lambda d: r.runs[arm, d]["rules"]) for r in these)}
    return out


def halves(some: Sequence[Read], key: Callable[[Read], Any], name: str) -> dict[str, Any]:
    """The rows on the moving lists below the median of something, and on the rest."""
    these = of_group(some, MOVES)
    if not these:
        return {}
    middle = median(key(r) for r in these)
    rows = {n: row for n, row in ROWS.items() if row.group == MOVES}
    return {f"{name} under {said(middle):g}": tallies([r for r in these if key(r) < middle], rows),
            f"{name} of {said(middle):g} or more": tallies([r for r in these if key(r) >= middle],
                                                           rows)}


def whose(some: Sequence[Read]) -> dict[str, Any]:
    """`OW-h` beside its other parts: who the wrong arrivals should have gone to."""
    out = {}
    for g in (MOVES, QUIET, BORN):
        these = [r for r in of_group(some, g) if r.wrong]
        parts = {"somebody the old list never named": lambda r: r.wrong & r.new,
                 "nobody": lambda r: r.wrong & r.nobody,
                 "somebody it named": lambda r: r.wrong & ~r.new & ~r.nobody,
                 "whose old owner has left the list": lambda r: r.wrong & r.gone}
        out[g] = {"wrong_arrivals": sum(r.wrong.bit_count() for r in these)} | {
            name: {"median": mid(F(say(r).bit_count(), r.wrong.bit_count()) for r in these),
                   "in_all": sum(say(r).bit_count() for r in these)}
            for name, say in parts.items()}
    return out


def notices(some: Sequence[Read]) -> dict[str, Any]:
    """How many each arm hears, and what it does with them, over the three draws."""
    out: dict[str, Any] = {}
    for g in (MOVES, QUIET, BORN):
        these = of_group(some, g)
        for arm in plan.ARMS[1:] if these else ():
            did: Counter[str] = Counter()
            for r in these:
                for d in plan.DRAWS:
                    did.update(r.runs[arm, d]["did"])
            out.setdefault(g, {})[arm] = {
                "a_list": mid(r.over(lambda d: r.runs[arm, d]["notices"]) for r in these),
                "of_its_arrivals": mid(F(r.over(lambda d: r.runs[arm, d]["notices"]), r.n)
                                       for r in these),
                "in_all": sum(did.values()), "did": dict(did.most_common())}
    return out


def readings(held: Sequence[Read], rehearsal: Sequence[Read]) -> dict[str, Any]:
    owned = the_rows(lambda r: r.all & ~r.nobody)
    stayed = the_rows(lambda r: r.all & ~(r.wrong & r.gone))
    some = [n for n in ROWS if n != "OW-h"]
    return {
        "arms": arms(held),
        "other_arms": other_arms(held),
        "harm": harm(held),
        "by_quarter": by_quarter(held),
        "last_list": last_list(held),
        "without_the_arrivals_nobody_owns": tallies(held, {n: owned[n] for n in some}),
        "without_the_wrong_arrivals_whose_old_owner_left":
            tallies(held, {n: stayed[n] for n in some}),
        "by_length": halves(held, lambda r: r.of["rules_at_the_start"], "rules at the start"),
        "by_movement": halves(held, lambda r: F(r.wrong.bit_count(), r.n), "share wrong untouched"),
        "whose": whose(held),
        "notices": notices(held),
        "the_rehearsal": {"rows": tallies(rehearsal), "arms": arms(rehearsal),
                          "last_list": last_list(rehearsal), "whose": whose(rehearsal),
                          "other_arms": other_arms(rehearsal), "by_list": by_list(rehearsal)}}


# ---------------------------------------------------------------------------
# §0's two tables: the rehearsal, and what it says of the rows
# ---------------------------------------------------------------------------

def rehearsed(some: Sequence[Read]) -> dict[str, Any]:
    """§0's table and the bullets under it, as the plan prints them."""
    moving, quiet = of_group(some, MOVES), of_group(some, QUIET)
    table = {}
    for arm in plan.ARMS:
        gain = [r.value(arm, UNTOUCHED) for r in moving]
        table[arm] = (shown(median(r.decided(arm) for r in moving), 4),
                      sum(x > 0 for x in gain), shown(median(gain), 4),
                      shown(median(r.decided(arm) for r in quiet), 4),
                      sum(r.value(arm, UNTOUCHED) < 0 for r in quiet))
    return {"cases": len(some), "moving": len(moving), "quiet": len(quiet),
            "born_and_wrong": sum(bool(r.wrong) for r in of_group(some, BORN)),
            "repositories": [len({r.case.partition("@")[0] for r in g}) for g in (
                moving, quiet, [r for r in of_group(some, BORN) if r.wrong])],
            "table": table,
            "best_free": dict(Counter(r.best_free() for r in moving)),
            "last_list_below": {a: sum(r.last_less_untouched(a) < 0 for r in moving)
                                for a in plan.ARMS[1:]}}


def often(drawn: Callable[[], Sequence[Any]], line: F, counts: bool) -> tuple[str, list[float]]:
    """How often a statistic of what is drawn holds, and its values."""
    got = []
    for _ in range(plan.TIMES):
        xs = drawn()
        got.append(sum(xs) / len(xs) if counts else median(xs))
    return f"{sum(x >= float(line) for x in got) / plan.TIMES:.2f}", sorted(got)


def arithmetic(some: Sequence[Read], held: Sequence[dict[str, Any]]) -> dict[str, tuple]:
    """§0's second table. The rehearsal's cases drawn again in three ways: by
    repository, one of its years at random; by case, as many as there are held-out
    lists; and each held-out list by one of the five cases closest in how often the
    untouched list fails. Of the held-out lists it reads that share, and nothing else."""
    out = {}
    for name, row in ROWS.items():
        rng = random.Random(plan.ARITHMETIC_SEED.format(row=name))
        cases = of_group(some, row.group)
        worth = {r.case: (int(row.passes(row.each(r))) if row.passes else float(row.each(r)))
                 for r in cases}
        years = defaultdict(list)
        for r in cases:
            years[r.case.partition("@")[0]].append(worth[r.case])
        shares = [F(ones(c["wrong"]), c["arrivals"]) for c in held if group(c) == row.group]
        near = [[worth[r.case] for r in sorted(cases, key=lambda r: abs(
            F(r.wrong.bit_count(), r.n) - x))[:plan.CLOSEST]] for x in shares]
        line, share = plan.LINES[name], row.passes is not None
        by_repository, _ = often(lambda: [rng.choice(v) for v in rng.choices(
            list(years.values()), k=len(years))], line, share)
        by_case, _ = often(lambda: rng.choices(list(worth.values()), k=len(near)), line, share)
        matched, all_ = often(lambda: [rng.choice(v) for v in rng.choices(near, k=len(near))],
                              line, share)
        x, tail = statistic(values(cases, row), row), plan.TIMES // 20
        out[name] = (f"{sum(worth.values())} of {len(worth)}" if share else shown(x, 4),
                     by_repository, by_case, matched, f"{all_[tail]:.3f}", f"{all_[-tail]:.3f}")
    return out
