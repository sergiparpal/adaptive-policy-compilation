"""
EVERY FIGURE OF `PLAN_REAL_ASKING.md`, from the lists as numbers and the runs alone:
`AK-a` to `AK-f` with §0's label, the readings of `AK-g`, the rehearsal's table and its
arithmetic. **It reads no history**, so a clone that holds `runs.json.gz` and not the
histories adjudicates the rows again.

A program's share on a list is what it decided right over its draws, and over its
reviewers where they fail, divided by as many arrivals after the first quarter. It stays
a fraction until it is written down.
"""

from __future__ import annotations

import random
from collections import Counter, defaultdict
from fractions import Fraction as F
from statistics import median
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from real_drift.material import shown
from real_drift.rows import mid, said

from . import material, plan, play
from .play import (ARMS, ASKS, ASKS_HEARS_ALL, CHECKS, CLIMBS, FAILS, FIFTY, FREE, HEARS_ALL, KINDS,
                   KNOWS, LESS, LINE, MORE, NEVER, NOBODY, ONE, PAIR, TWO, Arm)

QUARTERS = (1, 2, 3)                   # of the year, after the first
Keep = Callable[[int, int], int]       # a draw and a reviewer, and the arrivals that are read
Run = dict[str, Any]


class Read:
    """A list and its runs. An arrival's bit is the higher the earlier it came."""

    def __init__(self, counted: dict[str, Any], runs: Iterable[Run]):
        self.of, self.case, self.group = counted, counted["case"], counted["group"]
        self.n = counted["arrivals"]
        self.later = (1 << (self.n - self.n // plan.QUARTER)) - 1
        self.nobody = int(counted["nobody"], 16) & self.later
        self.somebody = self.later & ~self.nobody
        some: dict[Arm, dict[int, dict[int, Run]]] = defaultdict(lambda: defaultdict(dict))
        for r in runs:
            some[Arm(r["program"], r["reviewer"])][r["draw"]][r["copy"]] = r
        self.runs = {a: [[by[d][c] for c in sorted(by[d])] for d in sorted(by)]
                     for a, by in some.items()}
        self.bits = {(a, key): [[int(r[key], 16) for r in row] for row in rows]
                     for a, rows in self.runs.items() for key in ("right", "met")}

    def quarter(self, q: int) -> int:
        """The arrivals of one quarter of the year, by count."""
        a, b = (self.n * k // plan.QUARTER for k in (q, q + 1))
        return ((1 << (b - a)) - 1) << (self.n - b)

    def copies(self, *arms: Arm) -> int:
        return max(len(row) for a in arms for row in self.runs[a])

    def right(self, a: Arm, among: int | None = None, keep: Keep | None = None, copies: int = 1
              ) -> F | None:
        """Decided right, of the arrivals that are read."""
        some = self.later if among is None else among
        got = of = 0
        for d, row in enumerate(self.bits[a, "right"]):
            for c in range(max(copies, len(row))):
                read = some & keep(d, c) if keep else some
                got += (row[c % len(row)] & read).bit_count()
                of += read.bit_count()
        return F(got, of) if of else None

    def best(self, among: int | None = None, keep: Keep | None = None, copies: int = 1) -> Arm:
        """The free rule that decided most right, chosen after the fact; the plainest first."""
        return max(map(Arm, FREE), key=lambda a: self.right(a, among, keep, copies) or 0)

    def over(self, a: Arm, b: Arm | None, among: int | None = None, keep: Keep | None = None
             ) -> F | None:
        """A program less another, or less the best of the free rules."""
        copies = self.copies(a, b) if b else self.copies(a)
        x = self.right(a, among, keep, copies)
        y = self.right(b or self.best(among, keep, copies), among, keep, copies)
        return None if x is None or y is None else x - y

    def unmet(self, a: Arm, b: Arm | None) -> Keep:
        """Without the arrivals at files that either had asked somebody about before."""
        def keep(d: int, c: int) -> int:
            out = self.later
            for x in (a, b) if b else (a,):
                row = self.bits[x, "met"][d]
                out &= ~row[c % len(row)]
            return out
        return keep

    def each(self, a: Arm, key: str) -> F:
        """Of a count, the mean over the runs."""
        some = [r[key] for row in self.runs[a] for r in row]
        return F(sum(some), len(some))

    def replies(self, a: Arm) -> F:
        """All that a reviewer says: complaints, and questions or checks."""
        return self.each(a, "notices") + self.each(a, "replies")


def reads(lists: Sequence[dict[str, Any]], runs: Iterable[Run]) -> list[Read]:
    of = defaultdict(list)
    for r in runs:
        of[r["case"]].append(r)
    return [Read(c, of[c["case"]]) for c in sorted(lists, key=lambda c: c["case"])]


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

class Row(NamedTuple):
    a: Arm
    b: Arm | None                                      # None is the best of the free rules
    passes: Callable[[F], bool] | None                 # counted in lists; else the median
    statistic: str


def above(x: F) -> bool:
    return x > 0


def no_less(x: F) -> bool:
    return x >= 0


OF, MEDIAN = "of the lists, those where ", "the median over the lists of "
WHO = {KNOWS: "the reviewer knows: ", FAILS: "the reviewer fails: "}
ROWS = {
    "AK-a": Row(Arm(ASKS, KNOWS), None, above,
                WHO[KNOWS] + OF + "asks decides more right than each of the nine free rules"),
    "AK-b": Row(Arm(ASKS, KNOWS), Arm(CHECKS, KNOWS), None, WHO[KNOWS] + MEDIAN + "asks less checks"),
    "AK-c": Row(Arm(ASKS, KNOWS), Arm(HEARS_ALL), None, WHO[KNOWS] + MEDIAN + "asks less hears all"),
    "AK-d": Row(Arm(ASKS, FAILS), None, above,
                WHO[FAILS] + OF + "asks decides more right than each of the nine free rules"),
    "AK-e": Row(Arm(ASKS, FAILS), Arm(CHECKS, FAILS), None, WHO[FAILS] + MEDIAN + "asks less checks"),
    "AK-f": Row(Arm(ASKS, FAILS), Arm(CLIMBS), no_less,
                WHO[FAILS] + OF + "asks decides no less right than climbs"),
}
Each = Callable[[Read, Row], "F | None"]


def each(r: Read, row: Row) -> F | None:
    return r.over(row.a, row.b)


def values(some: Iterable[Read], row: Row, say: Each = each) -> list[F]:
    return [v for r in some if (v := say(r, row)) is not None]


def statistic(vs: Sequence[F], row: Row) -> F:
    return F(sum(map(row.passes, vs)), len(vs)) if row.passes else median(vs)


def holds(name: str, x: F) -> bool:
    return x >= plan.LINES[name]


def tally(some: Iterable[Read], row: Row, say: Each = each) -> dict[str, Any]:
    vs = values(some, row, say)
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
           "line": {"exact": str(line), "decimal": said(line)}}
    if not vs:
        return out | {"verdict": "unadjudicable", "unadjudicable": True, "why": "no list"}
    held = holds(name, statistic(vs, row))
    without = [vs[:k] + vs[k + 1:] for k in range(len(vs))]
    return out | {"holds": held,
                  "thin": any(holds(name, statistic(w, row)) != held for w in without if w)}


def verdicts(some: Sequence[Read]) -> dict[str, Any]:
    return {name: adjudicated(name, some) for name in ROWS}


def tallies(some: Iterable[Read], say: Each = each, **instead: Arm) -> dict[str, Any]:
    """The rows' statistics where no verdict is read, with other programs in some places:
    `asks`, or `checks`, by either name of its reviewer."""
    some, out = list(some), {}
    for name, row in ROWS.items():
        a = instead.get(f"asks_{row.a.reviewer}", row.a)
        b = row.b and instead.get(f"{row.b.program}_{row.b.reviewer}", row.b)
        out[name] = tally(some, row._replace(a=a, b=b), say)
    return out


def by_list(some: Iterable[Read]) -> dict[str, Any]:
    """What each list brings to each row."""
    return {"columns": ["case", "arrivals after the first quarter", *ROWS],
            "lists": [[r.case, r.later.bit_count(), *(said(each(r, row)) for row in ROWS.values())]
                      for r in some]}


# ---------------------------------------------------------------------------
# The readings of AK-g
# ---------------------------------------------------------------------------

def name_of(a: Arm) -> str:
    return a.program if a.reviewer == NOBODY else f"{a.program}, the reviewer {a.reviewer}"


def signs(gain: Iterable[F]) -> dict[str, int]:
    some = list(gain)
    return {"above": sum(x > 0 for x in some), "level": sum(x == 0 for x in some),
            "below": sum(x < 0 for x in some)}


def beside(some: Sequence[Read], a: Arm, b: Arm | None) -> dict[str, Any]:
    gain = [r.over(a, b) for r in some]
    return {"median": mid(gain), **signs(gain)}


def programs(some: Sequence[Read]) -> dict[str, Any]:
    """Every one, whether a row reads it or not."""
    out: dict[str, Any] = {"lists": len(some)}
    for a in ARMS:
        out[name_of(a)] = {
            "decided_right": mid(r.right(a) for r in some),
            "by_quarter": [mid(r.right(a, r.quarter(q)) for r in some) for q in QUARTERS],
            "where_somebody_owns": mid(r.right(a, r.somebody) for r in some),
            "where_nobody_owns": mid(x for r in some if (x := r.right(a, r.nobody)) is not None),
            "less_the_best_free_rule": beside(some, a, None),
            "less_climbs": beside(some, a, Arm(CLIMBS)),
            **{key: said(sum(r.each(a, key) for r in some))
               for key in ("notices", "replies", "silent", "wrong")}}
    return out


def against_each(some: Sequence[Read]) -> dict[str, Any]:
    """`asks` beside each free rule alone: a question whoever runs a list could ask."""
    return {who: {b: beside(some, Arm(ASKS, who), Arm(b)) for b in FREE} for who in (KNOWS, FAILS)}


def the_best(some: Sequence[Read]) -> dict[str, int]:
    return dict(Counter(r.best().program for r in some).most_common())


def replies(some: Sequence[Read]) -> dict[str, Any]:
    """What either way of asking took of the reviewer, and the rows on the lists where
    `checks` had as many replies as `asks` or more."""
    out: dict[str, Any] = {}
    for name, who in (("AK-b", KNOWS), ("AK-e", FAILS)):
        a, b = Arm(ASKS, who), Arm(CHECKS, who)
        as_many = [r for r in some if r.replies(b) >= r.replies(a)]
        out[who] = {
            "in_all": {x.program: said(sum(r.replies(x) for r in some)) for x in (a, b)},
            "checks_had_as_many": len(as_many), name: tally(as_many, ROWS[name]),
            "by_list": [[r.case, said(r.replies(a)), said(r.replies(b))] for r in some]}
    return out


def other_askers(some: Sequence[Read]) -> dict[str, Any]:
    """The rows with another program in the place of `asks`, or another reviewer."""
    out = {name: tallies(some, asks_knows=Arm(a, KNOWS), asks_fails=Arm(a, FAILS))
           for name, a in (("one question", ONE), ("two questions", TWO),
                           ("a reply weighs fifty", FIFTY))}
    for name, who in (("wrong one time in twenty", LESS), ("wrong one time in five", MORE)):
        got = tallies(some, asks_fails=Arm(ASKS, who), checks_fails=Arm(CHECKS, who))
        out[name] = {k: got[k] for k in ("AK-d", "AK-e", "AK-f")}
    both = Arm(ASKS_HEARS_ALL, KNOWS)
    out["asks, told of every error"] = {
        "less hears all": beside(some, both, Arm(HEARS_ALL)),
        "less asks": beside(some, both, Arm(ASKS, KNOWS)),
        "less never errs": beside(some, both, Arm(NEVER))}
    return out


def unmet(r: Read, row: Row) -> F | None:
    """Without the arrivals at files somebody had been asked about by then."""
    return r.over(row.a, row.b, keep=r.unmet(row.a, row.b))


def answers(some: Iterable[Read], a: Arm) -> Counter[tuple[str, str, str]]:
    """Over its runs, the notices by who owns the file, what the answer was, and whether it
    was the line in force's before any question and after them."""
    out: Counter[tuple[str, str, str]] = Counter()
    for r in some:
        for row in r.runs[a]:
            for run in row:
                for key, n in run["did"].items():
                    whose, kind, was = key.split("|")
                    out[whose, kind, was] += n
    return out


def what_was_answered(some: Sequence[Read]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for who in (KNOWS, FAILS):
        got, part = answers(some, Arm(ASKS, who)), {}
        for whose in ("somebody", "nobody"):
            mine = Counter({k[1:]: n for k, n in got.items() if k[0] == whose})
            part[f"{whose} owns the file"] = {
                "notices": sum(mine.values()),
                "exact_before_any_question": sum(n for (_, was), n in mine.items() if was[0] == "1"),
                "exact_after_them": sum(n for (_, was), n in mine.items() if was[1] == "1"),
                "put_right": sum(n for (_, was), n in mine.items() if was == "01"),
                "misled": sum(n for (_, was), n in mine.items() if was == "10")}
        part["by_what_it_was"] = {
            kind: {"notices": sum(n for k, n in got.items() if k[1] == kind),
                   "exact": sum(n for k, n in got.items() if k[1] == kind and k[2][1] == "1")}
            for kind in KINDS}
        out[who] = part
    return out


def harm(some: Sequence[Read]) -> dict[str, Any]:
    """Where `asks` ends below `climbs`: by how much, and the arrivals it turned, summed over
    its runs."""
    out: dict[str, Any] = {}
    for who in (KNOWS, FAILS):
        a, b = Arm(ASKS, who), Arm(CLIMBS)
        these = [r for r in some if r.over(a, b) < 0]
        wrong, righted = [0] * len(QUARTERS), [0] * len(QUARTERS)
        nobody = 0
        for r in these:
            for mine, (his,) in zip(r.bits[a, "right"], r.bits[b, "right"]):
                for x in mine:
                    nobody += (his & ~x & r.nobody).bit_count()
                    for i, q in enumerate(QUARTERS):
                        wrong[i] += (his & ~x & r.quarter(q)).bit_count()
                        righted[i] += (x & ~his & r.quarter(q)).bit_count()
        out[who] = {"lists": [[r.case, said(r.over(a, b))] for r in these],
                    "turned_wrong_by_quarter": wrong, "put_right_by_quarter": righted,
                    "turned_wrong_where_nobody_owns": nobody}
    return out


def in_every_draw(r: Read) -> bool:
    """The flag's, in the three draws of the first quarter."""
    return all(F(x) / (F(plan.COVERAGE) * (r.n // plan.QUARTER)) >= plan.FLAG
               for x in r.of["notices"])


def other_lists(some: Sequence[Read]) -> dict[str, Any]:
    long, steady = [r for r in some if r.n >= plan.SHORT], [r for r in some if in_every_draw(r)]
    return {"without_those_of_fewer_than_400_arrivals": tallies(long),
            "flagged_in_every_draw": tallies(steady)}


def readings_of(some: Sequence[Read]) -> dict[str, Any]:
    return {"programs": programs(some), "asks_beside_each_free_rule": against_each(some),
            "the_best_free_rule": the_best(some), "replies": replies(some),
            "other_askers_and_reviewers": other_askers(some),
            "without_the_files_asked_about": tallies(some, unmet),
            "what_was_answered": what_was_answered(some), "harm": harm(some),
            "other_lists": other_lists(some)}


def readings(new: Sequence[Read], rehearsal: Sequence[Read]) -> dict[str, Any]:
    return readings_of(new) | {"the_rehearsal": {
        "rows": tallies(rehearsal),
        **{f"rows, {part}": tallies(r for r in rehearsal if r.group == part)
           for part in material.SPENT},
        "by_list": by_list(rehearsal), **readings_of(rehearsal)}}


# ---------------------------------------------------------------------------
# §0's two tables: the rehearsal, and what it says of the rows
# ---------------------------------------------------------------------------

PRINTED = (Arm(play.FOLDER), Arm(CLIMBS), Arm(LINE), Arm(play.WIDEST), Arm(PAIR), *play.ROWS)


def signed(x: F, places: int) -> str:
    return ("" if x < 0 else "+") + shown(x, places)


def whole(x: F) -> str:
    return f"{int(x + F(1, 2)):,}"


def rehearsed(some: Sequence[Read]) -> dict[str, Any]:
    """§0's table and what is said under it, as the plan prints them."""
    table = {}
    for a in PRINTED:
        gain = signs(r.over(a, None) for r in some)
        table[a] = (shown(median(r.right(a) for r in some), 4),
                    signed(median(r.over(a, None) for r in some), 4),
                    f"{gain['above']}, {gain['level']}, {gain['below']}",
                    signs(r.over(a, Arm(CLIMBS)) for r in some)["below"],
                    whole(sum(r.each(a, "notices") for r in some)),
                    whole(sum(r.each(a, "replies") for r in some)))
    ends_above = lambda a: signs(r.over(a, None) for r in some)["above"]      # noqa: E731
    return {
        "lists": {part: sum(r.group == part for r in some) for part in material.SPENT},
        "repositories": len({r.case.partition("@")[0] for r in some}),
        "table": table,
        "above_every_free_rule": {name_of(a): ends_above(a) for a in (
            Arm(FIFTY, KNOWS), Arm(FIFTY, FAILS), Arm(ONE, KNOWS), Arm(ASKS, LESS), Arm(ASKS, MORE))},
        "replies": {name_of(a): whole(sum(r.replies(a) for r in some))
                    for a in (*play.ROWS[:2], *play.ROWS[4:])},
        "checks_had_as_many": {who: sum(r.replies(Arm(CHECKS, who)) >= r.replies(Arm(ASKS, who))
                                        for r in some) for who in (KNOWS, FAILS)}}


def arithmetic(some: Sequence[Read], lists: int) -> dict[str, tuple[str, ...]]:
    """§0's second table: the rehearsal drawn again, `lists` at a time, as it is and from a
    rehearsal that is itself drawn again; and each part of it alone."""
    by = {r.case: r for r in some}
    cases, out = sorted(by), {}
    for name, row in ROWS.items():
        each_ = {c: each(by[c], row) for c in cases}
        rng = random.Random(plan.ARITHMETIC_SEED.format(row=name[-1]))
        got: list[list[F]] = [[], []]
        for _ in range(plan.TIMES):
            got[0].append(statistic([each_[c] for c in rng.choices(cases, k=lists)], row))
        for _ in range(plan.TIMES):
            pool = rng.choices(cases, k=len(cases))
            got[1].append(statistic([each_[c] for c in rng.choices(pool, k=lists)], row))
        often = [f"{sum(holds(name, x) for x in xs) / plan.TIMES:.2f}" for xs in got]
        spread = sorted(got[1])
        ends = [spread[int(q * (plan.TIMES - 1))] for q in (.05, .95)]

        def value(vs: Sequence[F]) -> str:
            return (f"{sum(map(row.passes, vs))} of {len(vs)}" if row.passes
                    else signed(median(vs), 4))
        out[name] = (value(list(each_.values())), *often,
                     " to ".join(f"{float(x):+.3f}" for x in ends),
                     *(value([each_[c] for c in cases if by[c].group == part])
                       for part in material.SPENT))
    return out
