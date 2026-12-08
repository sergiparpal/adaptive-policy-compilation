"""
THE STAGE of `PLAN_AGAIN.md` §8: `PLAN_ERRING.md`'s lever on
`PLAN_CORRECTIONS.md`'s three L final bases, asked by three selectors of
reviewers who err at random, scored. Zero API calls.

It refuses while §0 is unsigned, before it builds or measures anything; no flag
skips that. `--dry-run` runs `AG-g1` to `AG-g3`, prints §1's counts and what the
stand-ins' arms took, and writes nothing. Then, for each run, in a process of
its own:

  1. the material, through `nested/`;
  2. the policy's queue at every point, from `nested/gates.py`'s `truth_of`;
  3. the three arms at rate 0, each kind, where every reviewer is
     `PLAN_NESTED.md`'s;
  4. this plan's 200 reviewers, at random at 1/4: each kind's three arms, each
     with its first fifty questions, and repeat's and spread's trigger answers;
  5. `PLAN_ERRING.md`'s 25 reviewers at random at its ten rates above 0, the
     three arms of each kind;
  6. the 25 reviewers by cell, the three arms of each kind;
  7. the readings of `AG-g`.

Every arm is replayed: plain by `nested.select.replay`, with each answer checked
against its reviewer's, and repeat and spread by `again/trigger.py`'s `replay`.
One that does not replay stops the stage. Every arm is read at 10, 50, 100 and
251 answers, the last where it stopped, and at matched new cells: once it has
asked as many distinct cells as plain under the same reviewer has after 50
answers.

Then `AG-a` to `AG-f`, each with §0's label.

**Every configuration the stage reads is installed into a fresh rung 2 engine
first**, through `nested/score.py`'s `Installed`, as `PLAN_ERRING.md`'s stage
installed its own. The stage stops before it writes if one is refused, or if the
engine decides a point otherwise than the builder: that is an instrument
failure, not a row.

**The record keeps every configuration once**, in a table per run: the units it
sets aside, by their place in the run's order, and the points it decides right
over the space, in each half, on the arrivals and by queue. Every arm is a row:
where it stopped, and at each point its configuration's place in that table,
the answers asked, the distinct cells asked, those wrong, those the
configuration decides against, and the trigger's answers. The 200 reviewers'
arms keep their first fifty questions, and repeat's and spread's every trigger
answer: where it fell, whether it erred, whether it turned its unit, and the
configurations before and after it where it moved one. Tables are written one
row a line.

Surfaces: the exhaustive space, 134,400 points, for every row; the corpus's
2,000 arrivals reported beside.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure here existed; the
gate is what says so.

    python3 -m again.score --dry-run           # AG-g1..AG-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m again.score    # AG-a to AG-f, and the readings of AG-g
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction as F
from multiprocessing import get_context
from typing import Any, Sequence

from erring import noise
from erring import score as ES
from harness.domain import ACTIONS
from harness.provenance import describe, environment
from nested import build as NB
from nested import gates as NG
from nested import plan as NP
from nested import select as NS

from . import gates, plan
from . import trigger as TG

frac = NG.frac
dumps = ES.dumps                   # JSON with every table one row a line, PLAN_ERRING.md's
ERRING = plan.RATES[1:]            # rate 0 is PLAN_NESTED.md's reviewer, read once an arm and kind
POINTS = tuple(str(k) for k in plan.BUDGETS) + ("matched",)
ROW_POINT = str(plan.ROW_BUDGET)
WHATS = ("configuration", "asked", "cells", "wrong", "against", "trigger")
COLUMNS = {
    "configurations": ["set_aside", "right", "keyword", "outside", "arrivals", "by_queue"],
    "arms": ["stopped"] + [f"{what}@{p}" for what in WHATS for p in POINTS],
    "questions": ["ticket", "cell", "unit", "trigger", "answer"],
    "events": ["answer", "unit", "cell", "wrong", "turned", "before", "after"],
}
PAIRS = (("repeat", "plain"), ("spread", "plain"), ("spread", "repeat"))
LINES = {"NE-a": plan.NE_A_LINE, "NE-d": plan.NE_D_LINE}


# ---------------------------------------------------------------------------
# An arm, asked, replayed and read
# ---------------------------------------------------------------------------

def asked_by(b: NB.Builder, pool: Any, kind: str, rv: NS.Reviewer, arm: str) -> NS.Arm:
    """One arm under one reviewer: plain is `nested.select.chosen`, repeat and
    spread `again/trigger.py`'s `walk`."""
    if arm == "plain":
        return NS.chosen(b, pool, kind, rv)
    return TG.walk(b, pool, kind, rv, arm)


def replayed(b: NB.Builder, pool: Any, kind: str, rv: NS.Reviewer, a: NS.Arm, arm: str,
             where: str) -> None:
    """Stops the stage if an arm does not replay, or if an answer is not its
    reviewer's."""
    if arm == "plain":
        bad = NS.replay(b, pool, a, True)
        bad += [f"question {k}: not the reviewer's answer"
                for k, x in enumerate(a.asked) if NS.question(b, kind, x.ticket, rv) != x]
    else:
        bad = TG.replay(b, pool, a, rv)
    if bad:
        raise RuntimeError(f"{where}: the arm does not replay: {bad[:3]}")


def config_at(b: NB.Builder, a: NS.Arm, k: int) -> frozenset[int]:
    """The arm's configuration after its first `k` answers, or where it stopped."""
    k = min(k, len(a.asked))
    after = getattr(a, "after", None)
    if after is not None and k:
        return after[k - 1]
    if k == len(a.asked):
        return a.aside[max(a.aside)]
    if k in a.aside:
        return a.aside[k]
    return b.build(NB.tally(a.asked[:k])).aside


def prefix(xs: Sequence[int]) -> list[int]:
    out = [0]
    for x in xs:
        out.append(out[-1] + x)
    return out


def arm_row(run: NG.Run, table: ES.Table, codes: bytes, a: NS.Arm, matched: int
            ) -> list[Any]:
    """An arm's row of the record, in `COLUMNS["arms"]`' order."""
    ks = [*plan.BUDGETS, matched]
    asked = [min(k, len(a.asked)) for k in ks]
    wrongs = prefix(ES.wrong(codes, a.asked))
    triggers = prefix([int(f) for f in getattr(a, "trigger", [False] * len(a.asked))])
    cells = [0] + TG.new_cells(a.asked)
    cfg = [table(config_at(run.b, a, k)) for k in asked]
    against = [NB.against(run.b, table.aside(i), a.asked[:k]) for i, k in zip(cfg, asked)]
    return ([a.stopped] + cfg + asked + [cells[k] for k in asked] + [wrongs[k] for k in asked]
            + against + [triggers[k] for k in asked])


def at(row: Sequence[Any], what: str, p: str) -> Any:
    return row[COLUMNS["arms"].index(f"{what}@{p}")]


def questions(run: NG.Run, a: NS.Arm) -> list[list[Any]]:
    """The arm's first fifty questions: the ticket, its cell, the unit it was
    for, whether the trigger asked it, and the answer."""
    flags = getattr(a, "trigger", [False] * len(a.asked))
    return [[x.ticket, x.cell, run.m.units[u].name, int(f), x.answer]
            for x, u, f in zip(a.asked[:plan.ROW_BUDGET], a.picks[:plan.ROW_BUDGET],
                               flags[:plan.ROW_BUDGET])]


def events(run: NG.Run, table: ES.Table, codes: bytes, a: TG.Walk) -> list[list[Any]]:
    """Every trigger answer of an arm: where it fell among the answers, the unit
    and cell, whether it erred, whether it turned its unit, and, where it moved
    the configuration, the configurations before and after it."""
    w = ES.wrong(codes, a.asked)
    out = []
    for k, (x, u, f) in enumerate(zip(a.asked, a.picks, a.trigger)):
        if not f:
            continue
        before = a.after[k - 1] if k else NB.EMPTY
        after = a.after[k]
        moved = before != after
        out.append([k, run.m.units[u].name, x.cell, w[k], int((u in before) != (u in after)),
                    table(before) if moved else None, table(after) if moved else None])
    return out


def ask_all(run: NG.Run, table: ES.Table, codes: bytes, rv: NS.Reviewer, kind: str,
            where: str, keep: bool = False) -> tuple[dict[str, NS.Arm], dict[str, Any]]:
    """The three arms of one kind under one reviewer, replayed and read."""
    pool = run.m.pools[plan.POOL]
    arms = {}
    for arm in plan.ARMS:
        a = asked_by(run.b, pool, kind, rv, arm)
        replayed(run.b, pool, kind, rv, a, arm, f"{run.tag} {where} {kind} {arm}")
        arms[arm] = a
    n = min(plan.ROW_BUDGET, len(arms["plain"].asked))
    out: dict[str, Any] = {"rows": {arm: arm_row(run, table, codes, a, TG.at_new_cells(a.asked, n))
                                    for arm, a in arms.items()}}
    if keep:
        out["questions"] = {arm: questions(run, a) for arm, a in arms.items()}
        out["events"] = {arm: events(run, table, codes, arms[arm]) for arm in plan.TRIGGERED}
    return arms, out


# ---------------------------------------------------------------------------
# The readings of AG-g
# ---------------------------------------------------------------------------

def gain_summary(gains: Sequence[int]) -> dict[str, Any]:
    """Paired gains, in points of the space a reviewer: their mean as a share of
    the space, exact and as a decimal, and how they spread."""
    n, s = len(gains), sum(gains)
    mean = F(s, n * plan.N_SPACE) if n else F(0)
    return {"sum": s, "of": n, "mean": frac(mean), "mean_decimal": float(mean),
            "mean_points": s / n if n else 0.0, "spread": ES.spread(gains),
            "gain": sum(1 for g in gains if g > 0), "lose": sum(1 for g in gains if g < 0),
            "tie": sum(1 for g in gains if g == 0)}


def gains_of(table: ES.Table, xs: Sequence[Sequence[Any]], ys: Sequence[Sequence[Any]],
             p: str) -> list[int]:
    return [table.right(at(x, "configuration", p)) - table.right(at(y, "configuration", p))
            for x, y in zip(xs, ys)]


def pairs(table: ES.Table, rows: dict[str, list[list[Any]]]) -> dict[str, Any]:
    """Each pair of arms, at every point."""
    return {f"{x} over {y}": {p: gain_summary(gains_of(table, rows[x], rows[y], p))
                              for p in POINTS}
            for x, y in PAIRS}


def summary(run: NG.Run, table: ES.Table, rows: Sequence[Sequence[Any]], p: str
            ) -> dict[str, Any]:
    """One arm of one kind at one point, over its reviewers."""
    ids = [at(r, "configuration", p) for r in rows]
    shares = [table.share(i) for i in ids]
    total = table.tr.total
    return {
        "above": {line: sum(1 for s in shares if s > LINES[line][run.tag]) for line in LINES},
        "share": ES.shares_spread(shares),
        "keyword": ES.spread([table.rows[i][2] for i in ids]),
        "outside": ES.spread([table.rows[i][3] for i in ids]),
        "arrivals": ES.spread([table.rows[i][4] for i in ids]),
        "recall": {q: ES.shares_spread([F(table.rows[i][5][j], total[j]) for i in ids])
                   for j, q in enumerate(ACTIONS) if total[j]},
        "configurations": len(set(ids)),
        "asked": sum(at(r, "asked", p) for r in rows),
        "cells": ES.spread([at(r, "cells", p) for r in rows]),
        "wrong": sum(at(r, "wrong", p) for r in rows),
        "against": sum(at(r, "against", p) for r in rows),
        "trigger": sum(at(r, "trigger", p) for r in rows),
    }


def names_first(run: NG.Run, counts: dict[str, list[int]]) -> dict[str, list[int]]:
    """§1's units first, in §1's order, then the rest, most reviewers first."""
    first = [u for u in plan.CARRIERS[run.tag] if u in counts]
    rest = sorted((u for u in counts if u not in plan.CARRIERS[run.tag]),
                  key=lambda u: (-sum(counts[u]), u))
    return {u: counts[u] for u in first + rest}


def moved(run: NG.Run, table: ES.Table, xs: Sequence[Sequence[Any]],
          ys: Sequence[Sequence[Any]], p: str) -> dict[str, Any]:
    """The units an arm's configuration moves from plain's under the same
    reviewer: set aside where plain keeps them, and kept where plain sets them
    aside, with how many reviewers move each."""
    units: dict[str, list[int]] = {}
    moving = 0
    for x, y in zip(xs, ys):
        S_, N_ = table.aside(at(x, "configuration", p)), table.aside(at(y, "configuration", p))
        for u in sorted(S_ - N_):
            units.setdefault(run.m.units[u].name, [0, 0])[0] += 1
        for u in sorted(N_ - S_):
            units.setdefault(run.m.units[u].name, [0, 0])[1] += 1
        moving += S_ != N_
    return {"units": names_first(run, units), "reviewers_moving": moving}


def carriers(run: NG.Run, table: ES.Table, rows: dict[str, list[list[Any]]], p: str
             ) -> dict[str, dict[str, int]]:
    """For §1's units, how many reviewers' configurations set each aside, by arm."""
    names = {u.name: i for i, u in enumerate(run.m.units)}
    return {name: {arm: sum(1 for r in rs if names[name] in table.aside(at(r, "configuration", p)))
                   for arm, rs in rows.items()}
            for name in plan.CARRIERS[run.tag]}


def crossing(run: NG.Run, table: ES.Table, xs: Sequence[Sequence[Any]],
             ys: Sequence[Sequence[Any]], line: str, p: str) -> dict[str, Any]:
    """The reviewers an arm lifts above a line where plain lies at it or below,
    and those it drops, each with the units its configuration moves from
    plain's."""
    at_line = LINES[line][run.tag]
    out: dict[str, Any] = {"below_under_plain": [], "lifted": {}, "dropped": {}}
    for r, (x, y) in enumerate(zip(xs, ys)):
        i, j = at(x, "configuration", p), at(y, "configuration", p)
        above_x, above_y = table.share(i) > at_line, table.share(j) > at_line
        if not above_y:
            out["below_under_plain"].append(r)
        if above_x == above_y:
            continue
        S_, N_ = table.aside(i), table.aside(j)
        out["lifted" if above_x else "dropped"][str(r)] = {
            "set_aside": [run.m.units[u].name for u in sorted(S_ - N_)],
            "kept": [run.m.units[u].name for u in sorted(N_ - S_)],
            "points": table.right(i) - table.right(j)}
    return out


def trigger_stats(table: ES.Table, evs: Sequence[Sequence[Sequence[Any]]]) -> dict[str, Any]:
    """The trigger's answers over the reviewers, by fifty answers and in all:
    how many, at which units, how many erred, how many turned their unit, and
    whether the configuration they moved decides more of the space or less."""
    out = {}
    for scope, last in ((ROW_POINT, plan.ROW_BUDGET), ("all", None)):
        units: dict[str, int] = {}
        n = wrong = turned = moved_ = 0
        sides = {"turned": [0, 0, 0], "moved_only": [0, 0, 0]}
        net = 0
        for ev in evs:
            for k, unit, _cell, w, t, bi, ai in ev:
                if last is not None and k >= last:
                    continue
                n += 1
                wrong += w
                turned += t
                units[unit] = units.get(unit, 0) + 1
                if bi is None:
                    continue
                moved_ += 1
                d = table.right(ai) - table.right(bi)
                net += d
                side = sides["turned" if t else "moved_only"]
                side[0 if d > 0 else 1 if d < 0 else 2] += 1
        out[scope] = {"answers": n, "wrong": wrong, "turned": turned, "moved": moved_,
                      "gained_lost_even": sides, "net_points": net,
                      "units": dict(sorted(units.items(), key=lambda kv: (-kv[1], kv[0])))}
    return out


def second_tickets(run: NG.Run, codes: bytes, arms: dict[str, dict[str, NS.Arm]]
                   ) -> dict[str, Any]:
    """At rate 0: how often a later ticket of a cell carries another of the
    policy's queues than its first, over the pool, and at the tickets repeat
    asked again."""
    m, pool = run.m, run.m.pools[plan.POOL]
    first = pool.ticket_of
    later = differ = 0
    split: set[int] = set()
    for p in pool.tickets:
        c = m.cell_of[p]
        if first[c] != p:
            later += 1
            if codes[p] != codes[first[c]]:
                differ += 1
                split.add(c)
    out: dict[str, Any] = {"pool": {"later_tickets": later, "differ": differ,
                                    "cells_split": len(split),
                                    "their_weight": sum(run.b.weight[c] for c in split)}}
    for kind, by_arm in arms.items():
        a = by_arm["repeat"]
        seen: dict[int, str] = {}
        n = d = 0
        for x in a.asked:
            if x.cell in seen:
                n += 1
                d += x.answer != seen[x.cell]
            else:
                seen[x.cell] = x.answer
        out[kind] = {"asked_again": n, "answered_otherwise": d}
    return out


def readings(run: NG.Run, table: ES.Table, data: dict[str, Any],
             arms0: dict[str, dict[str, NS.Arm]]) -> dict[str, Any]:
    tag = run.tag
    out: dict[str, Any] = {"pairs": {}, "arms": {}, "carriers": {}, "moved": {}, "trigger": {},
                           "errors_cost_plain": {}, "by_cell": {}, "erring": {},
                           "rate_0": {}, "toggles": {}}
    moved_units: dict[str, set[int]] = {}
    names = {u.name: i for i, u in enumerate(run.m.units)}
    for kind in plan.KINDS:
        rows = data["reviewers"][kind]
        out["pairs"][kind] = pairs(table, rows)
        out["arms"][kind] = {arm: {p: summary(run, table, rows[arm], p) for p in POINTS}
                             for arm in plan.ARMS}
        out["carriers"][kind] = {p: carriers(run, table, rows, p) for p in (ROW_POINT, "251")}
        out["moved"][kind] = {arm: {p: moved(run, table, rows[arm], rows["plain"], p)
                                    for p in (ROW_POINT, "matched", "251")}
                              for arm in plan.TRIGGERED}
        for arm in plan.TRIGGERED:
            moved_units.setdefault(kind, set()).update(
                names[u] for u in out["moved"][kind][arm][ROW_POINT]["units"])
        out["trigger"][kind] = {arm: trigger_stats(table, data["events"][kind][arm])
                                for arm in plan.TRIGGERED}
        row0 = data["rate_0"][kind]["plain"]
        out["errors_cost_plain"][kind] = {
            p: gain_summary([table.right(at(r, "configuration", p))
                             - table.right(at(row0, "configuration", p)) for r in rows["plain"]])
            for p in POINTS}
        bc = data["by_cell"][kind]
        out["by_cell"][kind] = {"pairs": pairs(table, bc),
                                "arms": {arm: summary(run, table, bc[arm], ROW_POINT)
                                         for arm in plan.ARMS}}
        out["rate_0"][kind] = {arm: {p: frac(table.share(at(r, "configuration", p)))
                                     for p in POINTS}
                               for arm, r in data["rate_0"][kind].items()}
        base = at(row0, "configuration", ROW_POINT)
        units = moved_units.get(kind, set()) | {names[u] for u in plan.CARRIERS[tag]}
        out["toggles"][kind] = ES.toggles(run, table, base, sorted(units))
    out["rate_0"]["second_tickets"] = second_tickets(run, table.tr.codes, arms0)
    for p_ in ERRING:
        rate = frac(p_)
        out["erring"][rate] = {}
        for kind in plan.KINDS:
            rows = data["erring"][rate][kind]
            out["erring"][rate][kind] = {
                "arms": {arm: summary(run, table, rows[arm], ROW_POINT) for arm in plan.ARMS},
                "pairs": pairs(table, rows),
                "lines": {line: {arm: crossing(run, table, rows[arm], rows["plain"], line,
                                               ROW_POINT)
                                 for arm in plan.TRIGGERED}
                          for line in LINES}}
    return out


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------

def stage_run(tag: str) -> dict[str, Any]:
    t0 = time.time()
    run = NG.load(tag)
    tr = NG.truth_of(run)
    codes = tr.codes
    table = ES.Table(run, tr)
    pool = run.m.pools[plan.POOL]
    table(NB.EMPTY)
    table(NG.every_unit(run))

    data: dict[str, Any] = {"rate_0": {}, "reviewers": {}, "questions": {}, "events": {},
                            "erring": {}, "by_cell": {}}
    arms0: dict[str, dict[str, NS.Arm]] = {}
    rv0 = noise.reviewer(codes)
    for kind in plan.KINDS:
        arms0[kind], got = ask_all(run, table, codes, rv0, kind, "rate 0")
        data["rate_0"][kind] = got["rows"]

    for kind in plan.KINDS:
        data["reviewers"][kind] = {arm: [] for arm in plan.ARMS}
        data["questions"][kind] = {arm: [] for arm in plan.ARMS}
        data["events"][kind] = {arm: [] for arm in plan.TRIGGERED}
        data["by_cell"][kind] = {arm: [] for arm in plan.ARMS}
    for r in range(plan.ROW_REVIEWERS):
        beliefs = gates.row_beliefs(gates.row_draws(r), codes)
        rv = noise.reviewer(beliefs)
        bc = noise.reviewer(TG.by_cell(beliefs, run.m, pool)) if r < plan.BY_CELL_REVIEWERS else None
        for kind in plan.KINDS:
            _, got = ask_all(run, table, codes, rv, kind, f"reviewer {r}", keep=True)
            for arm in plan.ARMS:
                data["reviewers"][kind][arm].append(got["rows"][arm])
                data["questions"][kind][arm].append(got["questions"][arm])
            for arm in plan.TRIGGERED:
                data["events"][kind][arm].append(got["events"][arm])
            if bc is not None:
                _, got = ask_all(run, table, codes, bc, kind, f"reviewer by cell {r}")
                for arm in plan.ARMS:
                    data["by_cell"][kind][arm].append(got["rows"][arm])

    ds = [noise.draws(r) for r in range(plan.REVIEWERS)]
    for p_ in ERRING:
        rate = frac(p_)
        data["erring"][rate] = {kind: {arm: [] for arm in plan.ARMS} for kind in plan.KINDS}
        for d in ds:
            rv = noise.reviewer(noise.held(plan.SHAPE, p_, d, codes))
            for kind in plan.KINDS:
                _, got = ask_all(run, table, codes, rv, kind,
                                 f"PLAN_ERRING.md's reviewer {d.reviewer} at {rate}")
                for arm in plan.ARMS:
                    data["erring"][rate][kind][arm].append(got["rows"][arm])

    read = readings(run, table, data, arms0)
    return {
        "tag": tag,
        "material": {"units": [[u.name, u.queue, u.points] for u in run.m.units],
                     "cells": len(run.m.cells), "pool_tickets": len(pool.tickets),
                     "points_by_queue": dict(zip(ACTIONS, tr.total)),
                     "arrivals": tr.n_arrivals},
        "keep": NG.reading(run, tr, NB.EMPTY),
        "guard": NG.reading(run, tr, NG.every_unit(run)),
        **data,
        "readings": read,
        "configurations": table.rows,
        "installed": len(table.installed.seen),
        "seconds": round(time.time() - t0, 1),
    }


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def run_gain(xs: Sequence[Sequence[Any]], ys: Sequence[Sequence[Any]],
             configurations: Sequence[Sequence[Any]]) -> dict[str, Any]:
    """One run of a row: each reviewer's paired gain after 50 answers, in points
    of the space, and their mean over the space, above §0's line or not, with
    §0's thin label."""
    gains = [configurations[at(x, "configuration", ROW_POINT)][1]
             - configurations[at(y, "configuration", ROW_POINT)][1] for x, y in zip(xs, ys)]
    s = sum(gains)
    mean = F(s, len(gains) * plan.N_SPACE)
    holds = mean > plan.LINE
    thin = any(g >= s for g in gains) if holds else any(g < s for g in gains)
    return {"sum": s, "of": len(gains), "mean": frac(mean), "mean_decimal": float(mean),
            "mean_points": s / len(gains), "holds": holds, "thin": thin,
            "gain": sum(1 for g in gains if g > 0), "lose": sum(1 for g in gains if g < 0),
            "tie": sum(1 for g in gains if g == 0), "least": min(gains), "most": max(gains),
            "per_reviewer": gains}


def verdicts(runs: dict[str, Any]) -> dict[str, Any]:
    """`AG-a` to `AG-f`: a row holds when its mean paired gain is above 0 in
    every run. A hold is thin when any run is; a refutation when every run that
    refutes it is."""
    rows = {}
    for row, (arm, comparator, kind) in plan.ROWS.items():
        per = {t: run_gain(runs[t]["reviewers"][kind][arm], runs[t]["reviewers"][kind][comparator],
                           runs[t]["configurations"])
               for t in plan.L_RUNS}
        holds = all(p["holds"] for p in per.values())
        if holds:
            thin = any(p["thin"] for p in per.values())
        else:
            thin = all(p["thin"] for p in per.values() if not p["holds"])
        rows[row] = {"verdict": "holds" if holds else "refuted", "holds": holds, "thin": thin,
                     "arm": arm, "comparator": comparator, "kind": kind,
                     "shape": plan.SHAPE, "rate": frac(plan.ROW_RATE),
                     "reviewers": plan.ROW_REVIEWERS, "pool": plan.POOL,
                     "budget": plan.ROW_BUDGET, "line": plan.LINE, "holds_at": ">",
                     "per_run": per}
    return rows


# ---------------------------------------------------------------------------
# The dry run's print of §1's counts and the stand-ins' cost, which read no truth
# ---------------------------------------------------------------------------

def print_counts(checks: gates.Checks) -> None:
    print("\n  §1's counts and units, recomputed from the material and the published answers:")
    for tag in plan.L_RUNS:
        c = checks.counts[tag]
        cc = c["cell_counts"]
        print(f"    {tag}: the pool {cc['pool']}; askable {cc['askable']}; "
              f"one cell {cc['one_cell']}")
        for unit, row in c["carriers"].items():
            print(f"      {unit}: {row}")
    print("\n  The trigger, checked step by step on stand-in codes (AG-g2):")
    for tag in plan.L_RUNS:
        c = checks.counts[tag]
        print(f"    {tag}: {c['trigger']['steps']} steps, {c['trigger']['trigger_answers']} "
              f"trigger answers; {c['identity']['new_cells_checked']} new cells under the "
              f"reviewers by cell")
    print("\n  The stand-ins' arms, which read no truth (AG-g3):")
    for tag in plan.L_RUNS:
        c = checks.counts[tag]
        s = c["stand_ins"]
        print(f"    {tag}: {s['arms']} arms, {s['stopped_short']} stopped before 251, "
              f"{s['trigger_answers']} trigger answers, {s['configurations']} configurations; "
              f"{s['seconds']} s; the run's checks {c['seconds']} s")


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("again/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_AGAIN.md — THE NESTED RULES' LEVER, ASKED AGAIN WHERE ONE ANSWER DECIDES A UNIT")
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
              + "  ".join(f"{t} {p['mean_points']:+.1f}" for t, p in r["per_run"].items()))
    plan.OUT.mkdir(exist_ok=True)
    plan.SCORE_PATH.write_text(dumps({
        "_env": environment(reviewers=plan.ROW_REVIEWERS, reviewer_offset=plan.REVIEWER_OFFSET,
                            reviewer_seed=plan.REVIEWER_SEED, shape=plan.SHAPE,
                            rate=frac(plan.ROW_RATE), erring_reviewers=plan.REVIEWERS,
                            rates=[frac(p) for p in plan.RATES],
                            by_cell_reviewers=plan.BY_CELL_REVIEWERS,
                            min_answered=plan.MIN_ANSWERED, extra=plan.EXTRA,
                            budgets=list(plan.BUDGETS), construction=NP.CONSTRUCTION),
        "what": "PLAN_ERRING.md's lever on PLAN_CORRECTIONS.md's three L final bases, asked by "
                "three selectors, plain, repeat and spread, of reviewers who err at random",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any figure here existed",
        "surface": "the exhaustive space, 134,400 points, for every row; the corpus's 2,000 "
                   "arrivals beside",
        "columns": COLUMNS,
        "gates": {"AG-g1": checks.ag1, "AG-g2": checks.ag2, "AG-g3": checks.ag3,
                  "AG-g4": checks.ag4},
        "dry_run_counts": checks.counts,
        "rows": rows,
        "lines": {line: {t: frac(v) for t, v in LINES[line].items()} for line in LINES},
        "runs": runs,
        "seconds": round(time.time() - t0, 1),
    }) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
