"""
THE STAGE of `PLAN_ERRING.md` §8: `PLAN_NESTED.md`'s lever on
`PLAN_CORRECTIONS.md`'s three L final bases, its questions answered by reviewers
who err at fixed rates, scored. Zero API calls.

It refuses while §0 is unsigned, before it builds or measures anything; no flag
skips that. `--dry-run` runs `ER-g1` to `ER-g3`, prints §1's counts and what the
stand-ins' arms took, and writes nothing. Then, for each run, in a process of
its own:

  1. the material, through `nested/`;
  2. the policy's queue at every point, from `nested/gates.py`'s `truth_of`,
     the leans' decisions, and the coins of the 25 reviewers, drawn once;
  3. `PLAN_NESTED.md`'s chosen arm of each kind, the reviewer at rate 0, which
     `ER-g1` reproduced: every move is read from its configurations;
  4. for every shape and every rate above 0, each reviewer's beliefs, handed to
     `nested/select.py` as a function from a point to a queue; for each kind,
     the chosen arm, replayed, and read at 10, 50, 100 and 251;
  5. at 1/4 and 1/2, the 25 draws of each kind under every reviewer, read at the
     same budgets;
  6. the readings of `ER-g`.

Then `ER-a` to `ER-f`, each with §0's label.

**Every configuration the stage reads is installed into a fresh rung 2 engine
first**, through `nested/score.py`'s `Installed`, as `PLAN_NESTED.md`'s stage
installed its own. The stage stops before it writes if one is refused, or if the
engine decides a point otherwise than the builder: that is an instrument
failure, not a row.

**The record keeps every configuration once**, in a table per run: the units it
sets aside, by their place in the run's order, and the points it decides right
over the space, in each half, on the arrivals and by queue. Every arm is a row:
where it stopped, and at each budget its configuration's place in that table,
the answers asked, those wrong, and those the configuration decides against.
Tables are written one row a line.

Surfaces: the exhaustive space, 134,400 points, for every row; the corpus's
2,000 arrivals reported beside.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure here existed; the
gate is what says so.

    python3 -m erring.score --dry-run           # ER-g1..ER-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m erring.score    # ER-a to ER-f, and the readings of ER-g
"""

from __future__ import annotations

import json
import statistics
import sys
import time
from fractions import Fraction as F
from multiprocessing import get_context
from typing import Any, Sequence

from harness.domain import ACTIONS
from harness.provenance import describe, environment
from nested import build as NB
from nested import gates as NG
from nested import plan as NP
from nested import select as NS
from nested.score import Installed

from . import gates, noise, plan

frac = NG.frac
ERRING = plan.RATES[1:]            # rate 0 is PLAN_NESTED.md's reviewer, read once a kind
BUDGETS = plan.BUDGETS
COLUMNS = {
    "configurations": ["set_aside", "right", "keyword", "outside", "arrivals", "by_queue"],
    "arms": ["stopped"] + [f"{what}@{k}" for what in ("configuration", "asked", "wrong", "against")
                           for k in BUDGETS],
}


# ---------------------------------------------------------------------------
# Every configuration, installed, read and kept once
# ---------------------------------------------------------------------------

class Table:
    """The configurations a run's stage reads: each installed into a fresh rung
    2 engine, read, and kept once, by its place."""

    def __init__(self, run: NG.Run, tr: NG.Truth) -> None:
        self.run, self.tr = run, tr
        self.installed = Installed(run)
        self.ids: dict[frozenset[int], int] = {}
        self.rows: list[list[Any]] = []

    def __call__(self, S_: frozenset[int]) -> int:
        i = self.ids.get(S_)
        if i is None:
            self.installed(S_)
            c = NG.counts(self.run, self.tr, S_)
            i = self.ids[S_] = len(self.rows)
            self.rows.append([sorted(S_), c["space"], c["keyword"], c["outside"],
                              c["arrivals"], c["by_queue"]])
        return i

    def aside(self, i: int) -> frozenset[int]:
        return frozenset(self.rows[i][0])

    def right(self, i: int) -> int:
        return self.rows[i][1]

    def share(self, i: int) -> F:
        return F(self.rows[i][1], plan.N_SPACE)


# ---------------------------------------------------------------------------
# An arm, read
# ---------------------------------------------------------------------------

def wrong(codes: bytes, asked: Sequence[NS.Asked]) -> list[int]:
    """For each answer, 1 where it is not the one the policy's queue gives: for
    a label another queue, for a yes or no the other word."""
    out = []
    for a in asked:
        t = ACTIONS[codes[a.ticket]]
        if a.about is None:
            out.append(int(a.answer != t))
        else:
            out.append(int(a.answer != ("yes" if t == a.about else "no")))
    return out


def arm_row(run: NG.Run, table: Table, codes: bytes, arm: NS.Arm) -> list[Any]:
    """An arm's row of the record, in `COLUMNS["arms"]`' order."""
    w = wrong(codes, arm.asked)
    cum = [0]
    for x in w:
        cum.append(cum[-1] + x)
    cfg, asked, wrongs, against = [], [], [], []
    for k in BUDGETS:
        S_ = arm.aside[k]
        first = arm.asked[:k]
        cfg.append(table(S_))
        asked.append(len(first))
        wrongs.append(cum[len(first)])
        against.append(NB.against(run.b, S_, first))
    return [arm.stopped] + cfg + asked + wrongs + against


def at(row: Sequence[Any], what: str, k: int) -> Any:
    return row[COLUMNS["arms"].index(f"{what}@{k}")]


def errs_over_space(beliefs: bytes, codes: bytes) -> int:
    """The points of the space where a reviewer's belief is not the policy's."""
    return gates.differ(beliefs, codes).bit_count()


# ---------------------------------------------------------------------------
# The readings of ER-g
# ---------------------------------------------------------------------------

def spread(xs: Sequence[Any]) -> list[Any]:
    """The least, the quartiles and the most."""
    s = sorted(xs)
    m = len(s)
    return [s[0], s[m // 4], s[m // 2], s[(3 * m) // 4], s[-1]] if s else []


def shares_spread(xs: Sequence[F]) -> list[str]:
    return [frac(x) for x in spread(xs)]


def one_cell_units(run: NG.Run) -> frozenset[int]:
    """§1's units one answer decides: under keep's reaches, the heaviest of the
    arrivals' pool's cells in its reach outweighs the rest together."""
    return gates.one_cell_units(run)


def by_cell(run: NG.Run, table: Table, rows: Sequence[Sequence[Any]], k: int) -> dict[str, Any]:
    """One shape, rate and kind at one budget, over the reviewers."""
    ids = [at(r, "configuration", k) for r in rows]
    shares = [table.share(i) for i in ids]
    total = table.tr.total
    t = run.tag
    return {
        "above": {line: sum(1 for s in shares if s > plan.LINES[line][t]) for line in plan.LINES},
        "share": shares_spread(shares),
        "keyword": spread([table.rows[i][2] for i in ids]),
        "outside": spread([table.rows[i][3] for i in ids]),
        "arrivals": spread([table.rows[i][4] for i in ids]),
        "recall": {q: shares_spread([F(table.rows[i][5][j], total[j]) for i in ids])
                   for j, q in enumerate(ACTIONS) if total[j]},
        "configurations": len(set(ids)),
        "wrong": [sum(at(r, "wrong", k) for r in rows), sum(at(r, "asked", k) for r in rows)],
        "against": sum(at(r, "against", k) for r in rows),
    }


def moved(run: NG.Run, table: Table, rows: Sequence[Sequence[Any]], k: int, base: int,
          one: frozenset[int]) -> dict[str, Any]:
    """What each reviewer's configuration moves from `PLAN_NESTED.md`'s at the
    same budget: the units, with how many reviewers move each, and the points
    each configuration gains or loses against it."""
    N_ = table.aside(base)
    units: dict[str, list[int]] = {}
    net = []
    n_one = n_all = 0
    for r in rows:
        i = at(r, "configuration", k)
        S_ = table.aside(i)
        for u in sorted(S_ - N_):
            units.setdefault(run.m.units[u].name, [0, 0])[0] += 1
        for u in sorted(N_ - S_):
            units.setdefault(run.m.units[u].name, [0, 0])[1] += 1
        moves = S_ ^ N_
        n_all += len(moves)
        n_one += len(moves & one)
        net.append(table.right(i) - table.right(base))
    return {"units": units, "net": spread(net), "one_cell": [n_one, n_all],
            "reviewers_moving": sum(1 for r in rows
                                    if table.aside(at(r, "configuration", k)) != N_)}


def toggles(run: NG.Run, table: Table, base: int, units: Sequence[int]) -> dict[str, Any]:
    """Each unit moved alone from `PLAN_NESTED.md`'s configuration: the points it
    gains or loses over the space, in each half and on the arrivals."""
    N_ = table.aside(base)
    out = {}
    for u in sorted(units):
        i = table(N_ ^ {u})
        out[run.m.units[u].name] = [table.rows[i][c] - table.rows[base][c] for c in (1, 2, 3, 4)]
    return out


def against_drawing(table: Table, chosen_rows: Sequence[Sequence[Any]],
                    drawn_rows: Sequence[Sequence[Sequence[Any]]], k: int) -> dict[str, Any]:
    """For each reviewer, its chosen arm against the median of the 25 draws it
    answered, as `NE-c` read them."""
    above = 0
    medians = []
    for c, ds in zip(chosen_rows, drawn_rows):
        med = statistics.median(table.share(at(d, "configuration", k)) for d in ds)
        medians.append(med)
        above += table.share(at(c, "configuration", k)) > med
    return {"above": above, "of": len(chosen_rows), "medians": shares_spread(medians),
            "wrong": [sum(at(d, "wrong", k) for ds in drawn_rows for d in ds),
                      sum(at(d, "asked", k) for ds in drawn_rows for d in ds)],
            "against": sum(at(d, "against", k) for ds in drawn_rows for d in ds)}


def readings(run: NG.Run, table: Table, nested: dict[str, list[Any]],
             chosen: dict[str, Any], drawn: dict[str, Any], over_space: dict[str, Any]
             ) -> dict[str, Any]:
    one = one_cell_units(run)
    out: dict[str, Any] = {"one_cell_units": sorted(run.m.units[u].name for u in one),
                           "rate_0": {}, "chosen": {}, "against_drawing": {}, "moved": {},
                           "toggles": {}, "over_space": {}}
    for kind in plan.KINDS:
        out["rate_0"][kind] = {str(k): by_cell(run, table, [nested[kind]], k) for k in BUDGETS}
    moved_units: dict[tuple[str, int], set[int]] = {}
    names = {u.name: i for i, u in enumerate(run.m.units)}
    for shape in plan.SHAPES:
        out["over_space"][shape] = {}
        for p in ERRING:
            rate = frac(p)
            errs = over_space[shape][rate]
            out["over_space"][shape][rate] = {"points": spread(errs),
                                              "share": frac(F(sum(errs), len(errs) * plan.N_SPACE))}
            for kind in plan.KINDS:
                rows = chosen[shape][rate][kind]
                key = f"{shape}|{rate}|{kind}"
                out["chosen"][key] = {}
                out["moved"][key] = {}
                for k in BUDGETS:
                    base = at(nested[kind], "configuration", k)
                    out["chosen"][key][str(k)] = by_cell(run, table, rows, k)
                    mv = moved(run, table, rows, k, base, one)
                    out["moved"][key][str(k)] = mv
                    moved_units.setdefault((kind, k), set()).update(names[n] for n in mv["units"])
                if p in plan.DRAWN_RATES:
                    out["against_drawing"][key] = {
                        str(k): against_drawing(table, rows, drawn[shape][rate][kind], k)
                        for k in BUDGETS}
    for (kind, k), units in sorted(moved_units.items()):
        base = at(nested[kind], "configuration", k)
        out["toggles"].setdefault(kind, {})[str(k)] = toggles(run, table, base, sorted(units))
    return out


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------

def stage_run(tag: str) -> dict[str, Any]:
    t0 = time.time()
    run = NG.load(tag)
    tr = NG.truth_of(run)
    codes = tr.codes
    leans = gates.lean_codes(run)
    ds = gates.all_draws()
    table = Table(run, tr)
    pool = run.m.pools[plan.POOL]
    table(NB.EMPTY)
    table(NG.every_unit(run))

    nested = {}
    for kind in plan.KINDS:
        arm = NS.chosen(run.b, pool, kind, noise.reviewer(codes))
        bad = NS.replay(run.b, pool, arm, True)
        if bad:
            raise RuntimeError(f"{tag} rate 0 {kind}: the chosen arm does not replay: {bad[:3]}")
        nested[kind] = arm_row(run, table, codes, arm)

    chosen: dict[str, Any] = {}
    drawn: dict[str, Any] = {}
    over_space: dict[str, Any] = {}
    at_the_row_rate: dict[str, Any] = {}
    questions: dict[str, Any] = {}
    for shape in plan.SHAPES:
        chosen[shape], drawn[shape], over_space[shape] = {}, {}, {}
        for p in ERRING:
            rate = frac(p)
            chosen[shape][rate] = {kind: [] for kind in plan.KINDS}
            over_space[shape][rate] = []
            if p in plan.DRAWN_RATES:
                drawn[shape][rate] = {kind: [] for kind in plan.KINDS}
            for d in ds:
                beliefs = noise.held(shape, p, d, codes, leans.get(shape))
                over_space[shape][rate].append(errs_over_space(beliefs, codes))
                rv = noise.reviewer(beliefs)
                for kind in plan.KINDS:
                    arm = NS.chosen(run.b, pool, kind, rv)
                    bad = NS.replay(run.b, pool, arm, True)
                    if bad:
                        raise RuntimeError(f"{tag} {shape} {rate} {kind} reviewer {d.reviewer}: "
                                           f"the chosen arm does not replay: {bad[:3]}")
                    chosen[shape][rate][kind].append(arm_row(run, table, codes, arm))
                    if p == plan.ROW_RATE:
                        questions.setdefault(shape, {}).setdefault(kind, []).append(
                            [[a.ticket, a.cell, run.m.units[u].name, a.about, a.answer]
                             for a, u in zip(arm.asked[:plan.ROW_BUDGET],
                                             arm.picks[:plan.ROW_BUDGET])])
                    if p in plan.DRAWN_RATES:
                        drawn[shape][rate][kind].append(
                            [arm_row(run, table, codes, NS.drawn(run.b, pool, kind, rv, x))
                             for x in range(plan.DRAWS)])
        rate = frac(plan.ROW_RATE)
        at_the_row_rate[shape] = {
            kind: [frac(table.share(at(r, "configuration", plan.ROW_BUDGET)))
                   for r in chosen[shape][rate][kind]]
            for kind in plan.KINDS}

    read = readings(run, table, nested, chosen, drawn, over_space)
    return {
        "tag": tag,
        "material": {"units": [[u.name, u.queue, u.points] for u in run.m.units],
                     "cells": len(run.m.cells), "pool_tickets": len(pool.tickets),
                     "points_by_queue": dict(zip(ACTIONS, tr.total)),
                     "arrivals": tr.n_arrivals},
        "keep": NG.reading(run, tr, NB.EMPTY),
        "guard": NG.reading(run, tr, NG.every_unit(run)),
        "at_the_row_rate": at_the_row_rate,
        "nested": nested,
        "chosen": chosen,
        "drawn": drawn,
        "questions_at_the_row_rate": questions,
        "over_space": over_space,
        "readings": read,
        "configurations": table.rows,
        "installed": len(table.installed.seen),
        "seconds": round(time.time() - t0, 1),
    }


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def run_count(shares: Sequence[F], line: F) -> dict[str, Any]:
    """One run of a row: the reviewers above the line, ties against the claim,
    with §0's thin label."""
    n = sum(1 for s in shares if s > line)
    return {"count": n, "of": len(shares), "line": frac(line),
            "least": frac(min(shares)), "median": frac(statistics.median(shares)),
            "most": frac(max(shares)), "holds": n >= plan.ROW_COUNT,
            "thin": n in plan.THIN_COUNTS}


def verdicts(runs: dict[str, Any]) -> dict[str, Any]:
    """`ER-a` to `ER-f`: a row holds when every run counts `ROW_COUNT` reviewers
    or more above its line. A hold is thin when any run is; a refutation when
    every run that refutes it is."""
    rows = {}
    for row, (shape, kind, line) in plan.ROWS.items():
        per = {t: run_count([F(s) for s in runs[t]["at_the_row_rate"][shape][kind]],
                            plan.LINES[line][t])
               for t in plan.L_RUNS}
        holds = all(p["holds"] for p in per.values())
        if holds:
            thin = any(p["thin"] for p in per.values())
        else:
            thin = all(p["thin"] for p in per.values() if not p["holds"])
        rows[row] = {"verdict": "holds" if holds else "refuted", "holds": holds, "thin": thin,
                     "shape": shape, "kind": kind, "line": line, "rate": frac(plan.ROW_RATE),
                     "pool": plan.POOL, "budget": plan.ROW_BUDGET, "holds_at": ">",
                     "count_at_least": plan.ROW_COUNT, "per_run": per}
    return rows


# ---------------------------------------------------------------------------
# The record, one table row a line
# ---------------------------------------------------------------------------

def opened(x: Any) -> bool:
    """A list opened one item a line: a table, whose items are all rows, or a
    list holding an object."""
    return isinstance(x, (list, tuple)) and bool(x) and (
        all(isinstance(v, (list, tuple, dict)) for v in x)
        or any(isinstance(v, dict) for v in x))


def dumps(x: Any, level: int = 0) -> str:
    """JSON in which every object, and every table, is opened one item a line,
    and every other list, a table's row among them, stays on its line."""
    pad = " " * (level + 1)
    if isinstance(x, dict) and x:
        return ("{\n" + ",\n".join(f"{pad}{json.dumps(str(k))}: {dumps(v, level + 1)}"
                                   for k, v in x.items()) + "\n" + " " * level + "}")
    if opened(x):
        return "[\n" + ",\n".join(pad + dumps(v, level + 1) for v in x) + "\n" + " " * level + "]"
    return json.dumps(x, separators=(",", ":"))


# ---------------------------------------------------------------------------
# The dry run's print of §1's counts and the stand-ins' cost, which read no truth
# ---------------------------------------------------------------------------

def print_counts(checks: gates.Checks) -> None:
    print("\n  §1's units, from results_nested/score.json, and its counts, without the truth:")
    for tag, c in checks.counts.items():
        print(f"    {tag}: one answer decides {c['one_cell']}")
        for unit, row in c["units_table"].items():
            print(f"      {unit}: {row}")
    print("\n  The stand-ins' chosen arms, which read no truth (ER-g3):")
    for tag, c in checks.counts.items():
        s = c["stand_ins"]
        print(f"    {tag}: {s['arms']} arms, {s['stopped_short']} stopped before 251, "
              f"{s['configurations']} configurations; {s['seconds']} s; the run's checks "
              f"{c['seconds']} s")


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("erring/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_ERRING.md — THE NESTED RULES' LEVER, ANSWERED BY A REVIEWER WHO ERRS")
    print("=" * 78)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    print_counts(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if dry:
        print(f"\n  --dry-run: the checks ran and nothing was written "
              f"({time.time() - t0:.0f} s).")
        return 0

    with get_context("fork").Pool(len(plan.L_RUNS)) as pool:
        per_run = pool.map(stage_run, plan.L_RUNS)
    runs = {r["tag"]: r for r in per_run}
    rows = verdicts(runs)
    for name, r in rows.items():
        print(f"  {name}: {'holds' if r['holds'] else 'REFUTED'}"
              f"{', thin' if r['thin'] else ''}  "
              + "  ".join(f"{t} {p['count']}/{p['of']}" for t, p in r["per_run"].items()))
    plan.OUT.mkdir(exist_ok=True)
    plan.SCORE_PATH.write_text(dumps({
        "_env": environment(reviewers=plan.REVIEWERS, reviewer_seed=plan.REVIEWER_SEED,
                            rates=[frac(p) for p in plan.RATES], draws=plan.DRAWS,
                            draw_seed=plan.DRAW_SEED, budgets=list(BUDGETS),
                            construction=NP.CONSTRUCTION),
        "what": "PLAN_NESTED.md's lever on PLAN_CORRECTIONS.md's three L final bases, its "
                "questions answered by reviewers who err at fixed rates, at random, toward "
                "the guard and toward keep, beside drawn answers",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any figure here existed",
        "surface": "the exhaustive space, 134,400 points, for every row; the corpus's 2,000 "
                   "arrivals beside",
        "columns": COLUMNS,
        "gates": {"ER-g1": checks.eg1, "ER-g2": checks.eg2, "ER-g3": checks.eg3,
                  "ER-g4": checks.eg4},
        "dry_run_counts": checks.counts,
        "rows": rows,
        "lines": {line: {t: frac(v) for t, v in plan.LINES[line].items()} for line in plan.LINES},
        "runs": runs,
        "seconds": round(time.time() - t0, 1),
    }) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
