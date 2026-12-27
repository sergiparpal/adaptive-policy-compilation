"""
THE STAGE of `PLAN_DRIFT.md` §8: at a reported error, an edit with no model, when
the policy changes and when the reviewer misreads a rule, on twenty policies no
arm has run on, scored. Zero API calls.

It refuses while §0 is unsigned, before it builds or measures anything; no flag
skips that. `--dry-run` runs `DR-g1` to `DR-g3`, prints §1's counts and writes
nothing. Then, each run in one process and the runs side by side:

  1. the checks, and with them the rehearsal's runs of draw r1;
  2. the rehearsal's other two draws. The digest of all of it must be §7's, or
     the stage stops before any arm runs on one of the twenty new policies;
  3. the stage: eight arms where the policy changes, from both starts, four under
     the two reviewers who err, and five under one who never does;
  4. `DR-a` to `DR-i`, each with §0's label, and the readings of `DR-j`.

**Every final list is installed in a fresh rung 2 engine**, and the stage stops
before it writes if one is decided otherwise than it was read, or if a run
breaks what `DR-g3` asks: that is an instrument failure, not a row.

**The record keeps every run as a row**, in `COLUMNS["runs"]`' order, and what
each is played on, in `COLUMNS["cells"]`'. What a row of §0 reads is kept as an
exact fraction, with its decimal beside it; `right` is the integer weight a final
list decides right, over `traffic_total`. Tables are written one row a line.

Surfaces: the traffic of `harness/domain.py`'s sampling distribution, for every
row; the exhaustive space, 134,400 points, beside it. Neither is the corpus. The
arrivals routed right on the way are counts of the 2,000 arrivals.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure of the twenty new
policies existed; the gate is what says so. `DR-i` was chosen with the
rehearsal's figures read, and §2.9 of the plan says it. The rehearsal's figures
are the drafter's of §0, measured again by this package.

    python3 -m drift.score --dry-run           # DR-g1..DR-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m drift.score    # DR-a to DR-i, and the readings of DR-j
"""

from __future__ import annotations

import statistics
import sys
import time
from fractions import Fraction as F
from functools import lru_cache
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from edit import material as M
from edit import score as ESC
from edit.lists import queue_at, values
from erring.score import dumps
from harness.provenance import describe, environment

from . import gates, material, plan, runs
from .material import Cell, Run_of, Who
from .runs import Done, Measured

exact, spread, over_draws = ESC.exact, ESC.spread, ESC.over_draws
SURFACES = ("traffic", "space")
HALVES = ("before", "after")
SPLIT = ("notices", "edits", "rows", "refused", "undecided", "served")
COLUMNS = {
    "runs": ["what", "who", "start", "x", "draw", "arm", "right", "traffic", "traffic_then",
             "repaired", "broke", "repaired_there", "broke_there", "points", "points_then",
             "points_repaired", "points_broke", "points_repaired_there", "points_broke_there",
             *(f"{x}_{h}" for x in SPLIT for h in HALVES), "rules", "seconds"],
    "cells": ["what", "who", "start", "x", "rule", "of_the_rule", "ways", "there",
              "there_points", "untouched_right", "untouched_traffic", "untouched_points",
              "untouched_right_there", "arrivals_there", "untouched_served_before",
              "untouched_served_after", "old_answers", "read_by_dr_c"],
}
# a row that reads one arm less another where the policy changes: start, arm, other
CONTRASTS = {"DR-b": ("six", "told", "no_memory"), "DR-c": ("six", "forgets", "told"),
             "DR-d": ("six", "window", "told"), "DR-h": ("right", "checked_forgets", "checked"),
             "DR-i": ("right", "checked_window", "checked")}
WITH_AN_OLD_ANSWER = ("DR-c", "DR-d")


# ---------------------------------------------------------------------------
# What a run is set against
# ---------------------------------------------------------------------------

class Untouched(NamedTuple):
    """The list a cell starts from, never edited, and where its change lies."""
    right: int                     # what it decides right, by traffic
    points: int                    # and over the space
    there: tuple[int, int]         # the change or the error, by traffic and in points
    right_there: int               # by traffic, what the list has right of that
    served: tuple[int, int]        # arrivals it would route right, before and after


@lru_cache(maxsize=None)
def untouched(c: Cell) -> Untouched:
    pts, t, there = M.points(), M.traffic(), material.touched(c)
    d = material.start(c.who, c.start).decided
    had = material.agreed(d.by_queue, material.scored(c))
    served = runs.halves((j, queue_at(d, pts.mask(x)) == q)
                         for j, (x, q) in enumerate(zip(M.arrivals(), material.real(c))))
    return Untouched(t.of(had), had.bit_count(), (t.of(there), there.bit_count()),
                     t.of(had & there), served)


class Read:
    """The runs over a set of policies, each set against its untouched base."""

    def __init__(self, done: Done, whos: Sequence[Who]) -> None:
        self.done, self.whos = done, list(whos)
        self.whole = {"traffic": M.traffic().total, "space": M.points().n}

    def of(self, c: Cell, k: int, arm: str) -> Measured:
        return self.done[c, k, arm]

    def cells(self, what: str, start: str | None = None) -> list[Cell]:
        return [c for c in material.cells(self.whos, what) if start in (None, c.start)]

    def with_old(self, cells: Iterable[Cell], old: bool = True) -> list[Cell]:
        return [c for c in cells if material.has_old(c.who, c.x) is old]

    def end(self, c: Cell, k: int, arm: str, surface: str = "traffic") -> int:
        return getattr(self.of(c, k, arm), surface).end

    def base(self, c: Cell, surface: str = "traffic") -> int:
        return untouched(c).right if surface == "traffic" else untouched(c).points

    def against(self, c: Cell, k: int, other: str, surface: str = "traffic") -> int:
        """What the list a run is set beside decides right: the untouched base, or
        `frozen`, `told`'s when arrival 1,000 came."""
        return (self.base(c, surface) if other == "untouched"
                else getattr(self.of(c, k, "told"), surface).then)

    def side(self, c: Cell, k: int, arm: str, other: str, surface: str = "traffic") -> int:
        """1 where the run ends above that list, 0 level, -1 below."""
        d = self.end(c, k, arm, surface) - self.against(c, k, other, surface)
        return (d > 0) - (d < 0)

    def more(self, c: Cell, k: int, arm: str, other: str, surface: str = "traffic") -> F:
        """What one arm's final list decides right beyond another's."""
        return F(self.end(c, k, arm, surface) - self.end(c, k, other, surface),
                 self.whole[surface])

    def beside(self, c: Cell, other: Cell, k: int, arm: str, surface: str = "traffic") -> F:
        """And beyond the same arm's, from the same base, under another reviewer."""
        return F(self.end(c, k, arm, surface) - self.end(other, k, arm, surface),
                 self.whole[surface])


Difference = Callable[[Cell, int], F]


def by_policy(cells: Sequence[Cell], f: Difference, pooled: bool = False) -> dict[Who, F]:
    """§3's value of a policy: the mean over its cells of the median over the
    draws. `pooled` is the other statistic §0 names, the median over all its
    runs. A policy with no cell has no value."""
    each: dict[Who, list[Cell]] = {}
    for c in cells:
        each.setdefault(c.who, []).append(c)
    if pooled:
        return {w: statistics.median(f(c, k) for c in cs for k in (1, 2, 3))
                for w, cs in each.items()}
    return {w: sum(over_draws(lambda k: f(c, k)) for c in cs) / F(len(cs))
            for w, cs in each.items()}


def above(r: Read, cells: Sequence[Cell], arm: str, other: str,
          surface: str = "traffic") -> dict[Who, tuple[int, int]]:
    """For each policy, the runs that end above the list beside them, and all."""
    out: dict[Who, tuple[int, int]] = {}
    for c in cells:
        n, of = out.get(c.who, (0, 0))
        out[c.who] = (n + sum(r.side(c, k, arm, other, surface) == 1 for k in (1, 2, 3)), of + 3)
    return out


# ---------------------------------------------------------------------------
# The rows. All of them hold on their line
# ---------------------------------------------------------------------------

def median_row(name: str, value: dict[Who, F]) -> dict[str, Any]:
    """A row read on the median of the policies' values."""
    return _row(name, value, lambda v: statistics.median(v.values()), policies=len(value),
                per_policy={str(w): exact(v) for w, v in value.items()})


def count_row(name: str, counts: dict[Who, tuple[int, int]]) -> dict[str, Any]:
    """A row read on a share of runs."""
    return _row(name, counts, lambda c: F(sum(n for n, _ in c.values()),
                                          sum(of for _, of in c.values())),
                runs=sum(n for n, _ in counts.values()), of=sum(of for _, of in counts.values()),
                per_policy={str(w): list(c) for w, c in counts.items()})


def _row(name: str, by: dict[Who, Any], statistic: Any, **more: Any) -> dict[str, Any]:
    """Thin where leaving out one policy, whichever, would turn the verdict."""
    line, value = plan.LINES[name], statistic(by)
    holds = value >= line
    turn = [w for w in by
            if (statistic({v: x for v, x in by.items() if v != w}) >= line) != holds]
    return {"verdict": "holds" if holds else "refuted", "holds": holds, "thin": bool(turn),
            "value": exact(value), "line": exact(line), "holds_at": ">=",
            "turned_without": [str(w) for w in turn], **more}


def row_cells(r: Read, name: str) -> list[Cell]:
    """The changes a contrast row reads."""
    cells = r.cells("change", CONTRASTS[name][0])
    return r.with_old(cells) if name in WITH_AN_OLD_ANSWER else cells


def of_arms(r: Read, arm: str, other: str, surface: str = "traffic") -> Difference:
    return lambda c, k: r.more(c, k, arm, other, surface)


def of_errors(r: Read, arm: str, surface: str = "traffic") -> Difference:
    """`DR-f`: a misreading, less the errors scattered over as many arrivals."""
    return lambda c, k: r.beside(c, c._replace(what="scatter"), k, arm, surface)


def verdicts(r: Read) -> dict[str, Any]:
    """`DR-a` to `DR-i` over a set of policies, by §0's statistics."""
    out = {name: median_row(name, by_policy(row_cells(r, name), of_arms(r, arm, other)))
           for name, (_, arm, other) in CONTRASTS.items()}
    out |= {
        "DR-a": count_row("DR-a", above(r, r.cells("change", "six"), "told", "frozen")),
        "DR-e": count_row("DR-e", above(r, r.cells("change", "right"), "told", "untouched")),
        "DR-f": median_row("DR-f", by_policy(r.cells("misread"), of_errors(r, "told"))),
        "DR-g": count_row("DR-g", above(r, r.cells("misread"), "told", "untouched")),
    }
    return {name: out[name] for name in plan.LINES}


def as_the_rows_read(r: Read) -> dict[str, Any]:
    """§0's statistics over policies no row reads: no verdict and no label."""
    return {name: {k: row[k] for k in ("value", "runs", "of", "policies", "per_policy")
                   if k in row} | {"would_hold": row["holds"]}
            for name, row in verdicts(r).items()}


# ---------------------------------------------------------------------------
# The readings of DR-j
# ---------------------------------------------------------------------------

def sides(xs: Sequence[int]) -> dict[str, int]:
    return {"above": xs.count(1), "level": xs.count(0), "below": xs.count(-1)}


def an_arm(r: Read, cells: Sequence[Cell], arm: str) -> dict[str, Any]:
    """One arm over some cells: what its lists decide right, on which side of the
    untouched base and of `frozen` they end, where the repair and the harm lie,
    and what it hears and does before arrival 1,000 and from it on."""
    each = [(c, k, r.of(c, k, arm)) for c in cells for k in (1, 2, 3)]
    out: dict[str, Any] = {"runs": len(each)}
    for s in SURFACES:
        out[s] = {"right": spread([F(getattr(m, s).end, r.whole[s]) for _, _, m in each]),
                  **{other: sides([r.side(c, k, arm, other, s) for c, k, _ in each])
                     for other in ("untouched", "frozen")}}
    fell = [F(r.base(c) - m.traffic.end, r.whole["traffic"]) for c, _, m in each
            if m.traffic.end < r.base(c)]
    n, whole = len(each), r.whole["traffic"]
    there = sum(untouched(c).there[0] for c, _, _ in each)
    right_there = sum(untouched(c).right_there + m.traffic.repaired_there - m.traffic.broke_there
                      for c, _, m in each)
    by = {what: [sum(getattr(m.traffic, f"{what}_there") for _, _, m in each),
                 sum(getattr(m.traffic, what) - getattr(m.traffic, f"{what}_there")
                     for _, _, m in each)] for what in ("repaired", "broke")}
    return out | {
        "a_run_below_lost": spread(fell) if fell else None,
        # a run's mean, by traffic: where the change or the error lies, and elsewhere
        **{f"{what}_{where}": x / (n * whole) for what, xs in by.items()
           for where, x in zip(("there", "elsewhere"), xs)},
        "right_there": right_there / there if there else None,
        "served_after": spread([m.served[1] for _, _, m in each]),
        "served_after_beyond_untouched": spread([m.served[1] - untouched(c).served[1]
                                                 for c, _, m in each]),
        "did": {what: {h: sum(getattr(m, what)[i] for _, _, m in each)
                       for i, h in enumerate(HALVES)}
                for what in ("notices", "edits", "rows", "refused", "undecided")},
        "notices": spread([sum(m.notices) for _, _, m in each]),
        "seconds": {"all": round(sum(m.seconds for _, _, m in each), 1),
                    "most": max(m.seconds for _, _, m in each)},
    }


def beside_them(r: Read, cells: Sequence[Cell]) -> dict[str, Any]:
    """The two lists no arm edits: the untouched base, and `frozen`."""
    each, out = [(c, k) for c in cells for k in (1, 2, 3)], {}
    for s in SURFACES:
        had = [r.base(c, s) for c, _ in each]
        then = [r.against(c, k, "frozen", s) for c, k in each]
        out[s] = {"untouched": spread([F(x, r.whole[s]) for x in had]),
                  "frozen": spread([F(x, r.whole[s]) for x in then]),
                  "frozen_against_untouched": sides([(a > b) - (a < b)
                                                     for a, b in zip(then, had)])}
    return out


def by_size(cells: Sequence[Cell]) -> dict[str, list[Cell]]:
    """The changes in two halves, by the traffic they move."""
    middle = statistics.median(untouched(c).there[0] for c in cells)
    return {"smaller": [c for c in cells if untouched(c).there[0] <= middle],
            "larger": [c for c in cells if untouched(c).there[0] > middle]}


def readings(r: Read) -> dict[str, Any]:
    out: dict[str, Any] = {"change": {}, "reviewers": {}}
    for start in plan.STARTS:
        cells = r.cells("change", start)
        sets = {"all": cells, **{kind: [c for c in cells if c.x == kind] for kind in plan.KINDS},
                **by_size(cells)}
        if start == "six":          # a right base has heard nothing when the change comes
            sets |= {"with_an_old_answer": r.with_old(cells), "with_none": r.with_old(cells, False)}
        out["change"][start] = {name: {"beside": beside_them(r, some), "cells": len(some),
                                       **{arm: an_arm(r, some, arm) for arm in plan.ARMS}}
                                for name, some in sets.items() if some}
    for what in ("misread", "scatter", "steady"):
        cells = r.cells(what)
        out["reviewers"][what] = {"beside": beside_them(r, cells), "cells": len(cells),
                                  **{arm: an_arm(r, cells, arm) for arm in plan.PLAYED[what]}}
    return out


def steady(c: Cell) -> Cell:
    """The same base under a reviewer who never errs and a policy that stays."""
    return c._replace(what="steady", x=None)


def contrasts(r: Read) -> dict[str, Any]:
    """Every difference `DR-j` reports, over both surfaces and by both
    statistics, the rows' own among them."""
    six, right = r.cells("change", "six"), r.cells("change", "right")
    pairs: dict[str, tuple[Sequence[Cell], Callable[[str], Difference]]] = {
        name: (row_cells(r, name), lambda s, a=arm, b=other: of_arms(r, a, b, s))
        for name, (_, arm, other) in CONTRASTS.items()}
    pairs["DR-f"] = (r.cells("misread"), lambda s: of_errors(r, "told", s))
    arms = {
        "DR-b on right": (right, "told", "no_memory"),
        "DR-c over all": (six, "forgets", "told"),
        "DR-c where none is old": (r.with_old(six, False), "forgets", "told"),
        "DR-d over all": (six, "window", "told"),
        "DR-d where none is old": (r.with_old(six, False), "window", "told"),
        "DR-d on right": (right, "window", "told"),
        "DR-h on six": (six, "checked_forgets", "checked"),
        "DR-i on six": (six, "checked_window", "checked"),
        "checked less told, on six": (six, "checked", "told"),
        "checked less told, on right": (right, "checked", "told"),
        "checked_window less told, on six": (six, "checked_window", "told"),
        "checked_window less told, on right": (right, "checked_window", "told"),
        "checked less told, misread": (r.cells("misread"), "checked", "told"),
        "checked less told, scattered": (r.cells("scatter"), "checked", "told"),
        "window less told, nothing changes": (r.cells("steady"), "window", "told"),
        "checked_window less checked, nothing changes": (r.cells("steady"), "checked_window",
                                                         "checked"),
    }
    pairs |= {name: (cells, lambda s, a=a, b=b: of_arms(r, a, b, s))
              for name, (cells, a, b) in arms.items()}
    pairs["DR-f of checked"] = (r.cells("misread"), lambda s: of_errors(r, "checked", s))
    for what in ("misread", "scatter"):
        for arm in ("told", "checked"):
            pairs[f"{arm}, {what} less never errs"] = (
                r.cells(what), lambda s, a=arm: lambda c, k: r.beside(c, steady(c), k, a, s))
    return {name: {"policies": len({c.who for c in cells}), "cells": len(cells),
                   **{s: spread(by_policy(cells, f(s)).values()) for s in SURFACES},
                   "traffic_by_all_runs": spread(by_policy(cells, f("traffic"),
                                                           pooled=True).values())}
            for name, (cells, f) in pairs.items()}


def ends(r: Read) -> dict[str, Any]:
    """The counts of runs beside the three rows that count them: every arm, on
    both surfaces."""
    def of(cells: Sequence[Cell], arms: Iterable[str], other: str) -> dict[str, Any]:
        out = {}
        for arm in arms:
            out[arm] = {}
            for s in SURFACES:
                each = above(r, cells, arm, other, s).values()
                n, total = sum(x for x, _ in each), sum(x for _, x in each)
                out[arm][s] = {"above": n, "of": total, "at_nine_tenths": F(n, total) >= plan.DR_A}
        return out
    return {"DR-a": of(r.cells("change", "six"), plan.ARMS, "frozen"),
            "DR-e": of(r.cells("change", "right"), plan.ARMS, "untouched"),
            "DR-g": of(r.cells("misread"), plan.PLAYED["misread"], "untouched"),
            "DR-g, scattered": of(r.cells("scatter"), plan.PLAYED["scatter"], "untouched"),
            "DR-g, never errs": of(r.cells("steady"), plan.PLAYED["steady"], "untouched")}


def everything(r: Read) -> dict[str, Any]:
    return {"arms": readings(r), "contrasts": contrasts(r), "ends": ends(r)}


# ---------------------------------------------------------------------------
# The record's tables
# ---------------------------------------------------------------------------

def run_row(r: Read, m: Measured) -> list[Any]:
    c, t, n = m.cell, r.whole["traffic"], r.whole["space"]
    return [c.what, c.who, c.start, c.x, m.k, m.arm, m.traffic.end, *(x / t for x in m.traffic),
            *(x / n for x in m.space), *(x for name in SPLIT for x in getattr(m, name)),
            m.rules, m.seconds]


def run_table(r: Read) -> list[list[Any]]:
    return [run_row(r, r.done[run]) for run in material.run_list(r.whos)]


def cell_row(r: Read, c: Cell) -> list[Any]:
    u, t, n = untouched(c), r.whole["traffic"], r.whole["space"]
    d, way, many, old = material.drawn(c.who), None, None, None
    if c.what == "change":
        way, many = d.changes[c.x], d.many[c.x]
        old = list(material.old_answers(c.who, c.x)) if c.start == "six" else None
    elif c.what in ("misread", "scatter"):
        way = d.misreadings[c.x]
    rule = None
    if way is not None:
        p = material.policy(c.who)
        had = p.rules[p.names.index(way.rule)]
        rule = [values(had.box), had.queue]
    says, then = material.says(c), material.labels(material.policy(c.who).truth)
    return [*c, way and way.rule, rule, many, u.there[0] / t, u.there[1] / n, u.right,
            u.right / t, u.points / n, u.right_there / t,
            sum(a != b for a, b in zip(says, then)), *u.served, old,
            old and material.has_old(c.who, c.x)]


def tables(r: Read) -> dict[str, Any]:
    return {"cells": [cell_row(r, c) for c in material.cells(r.whos)], "runs": run_table(r)}


# ---------------------------------------------------------------------------
# The runs
# ---------------------------------------------------------------------------

class Broken(SystemExit):
    """An instrument failure: the stage stops, and nothing is written."""


def run_all(todo: Sequence[Run_of]) -> Done:
    """Every run asked for, side by side, each held to what `DR-g3` asks."""
    with runs.pool() as workers:
        got = workers.map(runs.one, sorted(todo, key=runs.weight), chunksize=1)
    done = {(m.cell, m.k, m.arm): m for m, _ in got}
    bad = [p for _, faults in got for p in faults] + runs.pair_faults(done)
    if bad:
        raise Broken(f"\nREFUSED: {len(bad)} times a run broke what must hold, and nothing was "
                     f"written: {bad[:3]}\n")
    return done


def rehearse(r1: Done) -> tuple[Done, str]:
    """The rehearsal whole: draw r1 from the checks, and the other two."""
    done = {**r1, **run_all(material.run_list(material.spent_policies(), (2, 3)))}
    digest = M.sha(gates.outcomes(done))
    if digest != plan.REHEARSED_SHA:
        raise Broken(f"\nREFUSED: the rehearsal gives {digest}, not §7's digest. No arm ran on "
                     "a new policy and nothing was written.\n")
    return done, digest


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def print_counts(counts: dict[str, Any]) -> None:
    print("\n  §1's counts, from the material alone (no arm has run on the twenty policies):")
    for name, x in counts.items():
        if isinstance(x, dict):
            print(f"    {name}:")
            for k, v in x.items():
                print(f"      {k}: {v}")
        else:
            print(f"    {name}: {x}")


def print_rows(rows: dict[str, Any]) -> None:
    for name, r in rows.items():
        n = f"  ({r['runs']} of {r['of']})" if "of" in r else f"  ({r['policies']} policies)"
        print(f"  {name}: {'holds' if r['holds'] else 'REFUTED'}{', thin' if r['thin'] else ''}  "
              f"{r['value']['decimal']:+.4f} against {r['holds_at']} {r['line']['decimal']:g}{n}")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("drift/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_DRIFT.md — AN EDIT WITH NO MODEL, WHEN THE POLICY CHANGES")
    print("=" * 78, flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    print_counts(checks.counts)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if dry:
        print(f"\n  --dry-run: the checks ran and nothing was written "
              f"({time.time() - t0:.0f} s).")
        return 0

    t1 = time.time()
    spent, digest = rehearse(checks.rehearsed)
    t2 = time.time()
    print(f"\n  the rehearsal: {len(spent)} runs, and §7's digest ({t2 - t1:.0f} s)", flush=True)
    whos = material.new_policies()
    done = run_all(material.run_list(whos))
    t3 = time.time()
    print(f"  the twenty policies: {len(done)} runs ({t3 - t2:.0f} s)\n", flush=True)
    stage, old = Read(done, whos), Read(spent, material.spent_policies())
    rows = verdicts(stage)
    print_rows(rows)
    plan.OUT.mkdir(exist_ok=True)
    plan.SCORE_PATH.write_text(dumps({
        "_env": environment(policies=plan.POLICIES, rho=plan.RHO, kinds=list(plan.KINDS),
                            damages=plan.DAMAGES, misreadings=plan.READINGS,
                            draws=list(plan.DRAWS), coverage=str(plan.COVERAGE),
                            change=plan.CHANGE, changed=[str(x) for x in plan.CHANGED],
                            misread=[str(x) for x in plan.MISREAD], window=plan.WINDOW,
                            at_decided=str(plan.AT_DECIDED), at_undecided=plan.AT_UNDECIDED,
                            arms=list(plan.ARMS)),
        "what": "at a reported error, an edit with no model, when one rule of the policy changes "
                "at arrival 1,000 and when the reviewer misreads one: twenty new policies of "
                "PLAN_SENSITIVITY.md's family, eight arms under three draws of the channel",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any figure of the twenty new policies "
                      "existed. DR-i was added after the rehearsal had been read (§2.9)",
        "surface": "the traffic of harness/domain.py's sampling distribution, for every row; the "
                   "exhaustive space, 134,400 points, beside it; served, a count of arrivals",
        "columns": COLUMNS,
        "gates": {"DR-g1": checks.g1, "DR-g2": checks.g2, "DR-g3": checks.g3, "DR-g4": checks.g4},
        "dry_run_counts": checks.counts,
        "traffic_total": stage.whole["traffic"],
        "rows": rows,
        "readings": everything(stage),
        "rehearsal": {
            "what": "PLAN_EDIT.md's twenty policies, already spent, which no row reads",
            "digest": digest, "as_the_rows_read_them": as_the_rows_read(old),
            "readings": everything(old), **tables(old)},
        "stage": tables(stage),
        "installed_again": len(spent) + len(done),
        "seconds": {"checks": round(t1 - t0, 1), "rehearsal": round(t2 - t1, 1),
                    "stage": round(t3 - t2, 1), "all": round(time.time() - t0, 1),
                    "workers": runs.WORKERS},
    }) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
