"""
THE STAGE of `PLAN_NESTED.md` §8: a reviewer's answers decide which of the
loop's nested rules each of `PLAN_CORRECTIONS.md`'s three L final bases keeps,
scored. Zero API calls.

It refuses while §0 is unsigned, before it builds or measures anything; no flag
skips that. `--dry-run` runs `NE-g1` to `NE-g3`, prints the material and the
selections' make-up under the two stand-in reviewers, and writes nothing. Then,
for each run, in a process of its own:

  1. the material: the candidates, the units, the cells and the pools;
  2. the reviewer, from `manual.instrument.space_truth()`, handed to the
     selection module as a function from a point to a queue;
  3. for each pool and kind, the chosen arm and the 25 draws, each read at 10,
     50, 100 and 251;
  4. the thin label's rebuilt configurations: each chosen arm on the arrivals'
     pool, from its fifty answers less one;
  5. the readings of `NE-g`: every arm at every budget on both surfaces and both
     halves, with each draw; the units each configuration sets aside and the
     answers behind them; the answers each configuration decides against; the
     selections' make-up; the headroom; the first lever beside it; as many
     units set aside at random; the bound on orders; the share without the asked
     tickets.

Then `NE-a` to `NE-f`, each with §0's label.

**Every configuration the stage reads is installed into a fresh rung 2 engine
first**, as `NE-g3` installs the stand-ins' (`gates.installs`). The stage stops
before it writes if one is refused, or if the engine decides a point otherwise
than the builder: that is an instrument failure, not a row. The chosen arms are
replayed as `NE-g2` replays the stand-ins'.

Surfaces: the exhaustive space, 134,400 points, for every row; the corpus's
2,000 arrivals reported beside, and the share without the asked tickets.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure here existed; the
gate is what says so.

    python3 -m nested.score --dry-run           # NE-g1..NE-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m nested.score    # NE-a to NE-f, and the readings of NE-g
"""

from __future__ import annotations

import json
import statistics
import sys
import time
from collections import Counter
from fractions import Fraction as F
from multiprocessing import get_context
from typing import Any, Sequence

from corrections import hierarchy as H
from harness.domain import ACTIONS
from harness.provenance import describe, environment

from . import build as NB
from . import gates, plan
from . import select as NS

frac = gates.frac
LINES = {"NE-a": plan.NE_A_LINE, "NE-b": plan.NE_B_LINE, "NE-d": plan.NE_D_LINE,
         "NE-e": plan.NE_E_LINE, "NE-f": plan.NE_F_LINE}


# ---------------------------------------------------------------------------
# Every configuration read is installed first
# ---------------------------------------------------------------------------

class Installed:
    """The configurations a run's stage reads, each installed into a fresh
    rung 2 engine once. One refused, or decided otherwise, stops the stage."""

    def __init__(self, run: gates.Run) -> None:
        self.run = run
        self.seen: set[frozenset[int]] = set()

    def __call__(self, S_: frozenset[int]) -> None:
        if S_ in self.seen:
            return
        problems = gates.installs(self.run, S_)
        if problems:
            raise RuntimeError(f"{self.run.tag}, {len(S_)} units set aside under "
                               f"{self.run.m.ranking[:2]}...: {problems}")
        self.seen.add(S_)


# ---------------------------------------------------------------------------
# One configuration, read
# ---------------------------------------------------------------------------

def without_asked(run: gates.Run, tr: gates.Truth, S_: frozenset[int],
                  asked: Sequence[NS.Asked], right: int) -> dict[str, Any]:
    """The share over the points no question asked, §6.7."""
    dec = run.b.decisions(S_)
    points = {a.ticket for a in asked}
    hit = sum(1 for p in points if dec[run.m.cell_of[p]] == tr.codes[p])
    return {"right": right - hit, "of": plan.N_SPACE - len(points),
            "share": frac(F(right - hit, plan.N_SPACE - len(points)))}


def behind(run: gates.Run, built: NB.Built, asked: Sequence[NS.Asked],
           answers: bool) -> dict[str, list[dict[str, Any]]]:
    """The units a configuration sets aside, and those its answers reached and
    kept: each with its reach, its evidence and the answers in its reach, listed
    for a chosen arm and counted for a draw."""
    out: dict[str, list[dict[str, Any]]] = {"set_aside": [], "kept_on_answers": []}
    for st in built.steps:
        reach = set(st.reach)
        mine = [a for a in asked if a.cell in reach]
        if not st.set_aside and not mine:
            continue
        u = run.m.units[st.unit]
        row: dict[str, Any] = {"unit": u.name, "queue": u.queue, "reach": st.points,
                               "evidence": frac(st.evidence), "answers_in_reach": len(mine)}
        if answers:
            row["answers"] = [[a.ticket, a.about, a.answer] for a in mine]
        out["set_aside" if st.set_aside else "kept_on_answers"].append(row)
    return out


def read_configuration(run: gates.Run, tr: gates.Truth, S_: frozenset[int],
                       asked: Sequence[NS.Asked], installed: Installed,
                       built: NB.Built | None = None, answers: bool = False) -> dict[str, Any]:
    installed(S_)
    r = gates.reading(run, tr, S_)
    out = {"set_aside": len(S_), **r,
           "without_asked": without_asked(run, tr, S_, asked, r["right"]),
           "against": NB.against(run.b, S_, asked),
           "above_the_bound": F(r["right"], plan.N_SPACE) > F(plan.REFERENCE[run.tag]["bound"])}
    if built is not None:
        out["units"] = behind(run, built, asked, answers)
    return out


def make_up(run: gates.Run, asked: Sequence[NS.Asked], picks: Sequence[int],
            kw: Sequence[bool], bore: Sequence[bool]) -> dict[str, Any]:
    """§8's make-up of what an arm asked: a chosen arm's units are the ones it
    asked for; a draw has none."""
    w = [run.m.cells[a.cell].weight for a in asked]
    per_unit = Counter(run.m.units[u].name for u in picks)
    return {"asked": len(asked), "keyword": sum(1 for a in asked if kw[a.cell]),
            "cells": len({a.cell for a in asked}),
            "units_asked": len(per_unit) if picks else None,
            "per_unit": dict(sorted(per_unit.items(), key=lambda x: (-x[1], x[0])))
            if picks else None,
            "weight": [min(w), statistics.median_low(w), max(w), sum(w)] if w else None,
            "yes": sum(1 for a in asked if a.answer == "yes"),
            "bore_on_no_unit": sum(bore)}


def read_arm(run: gates.Run, tr: gates.Truth, arm: NS.Arm, kw: Sequence[bool],
             installed: Installed, is_chosen: bool) -> dict[str, Any]:
    out: dict[str, Any] = {"stopped": arm.stopped, "budgets": {}}
    if is_chosen:
        out["questions"] = [[a.ticket, a.cell, run.m.units[u].name, a.about, a.answer]
                            for a, u in zip(arm.asked, arm.picks)]
    bore = gates.bore_flags(run.b, arm.asked)
    for k in plan.BUDGETS:
        asked = arm.asked[:k]
        built = run.b.build(NB.tally(asked))
        if built.aside != arm.aside[k]:
            raise RuntimeError(f"{run.tag} {arm.pool}|{arm.kind} at {k}: a rebuild differs")
        got = read_configuration(run, tr, built.aside, asked, installed, built,
                                 answers=is_chosen)
        got["make_up"] = make_up(run, asked, arm.picks[:k], kw, bore[:k])
        out["budgets"][str(k)] = got
    return out


# ---------------------------------------------------------------------------
# The thin label, the headroom and the controls
# ---------------------------------------------------------------------------

def statistic(row: str, r: dict[str, Any]) -> F | int:
    """A row's statistic off a configuration's reading."""
    if row == "NE-e":
        return r["halves"]["outside"]
    if row == "NE-f":
        return F(r["recall"][plan.ONCALL])
    return F(r["share"])


def thin_label(run: gates.Run, tr: gates.Truth, arm: NS.Arm,
               installed: Installed) -> list[dict[str, Any]]:
    """The arm's configuration rebuilt from its answers at ROW_BUDGET, less one."""
    asked = arm.asked[:plan.ROW_BUDGET]
    out = []
    for i in range(len(asked)):
        rest = asked[:i] + asked[i + 1:]
        S_ = run.b.build(NB.tally(rest)).aside
        installed(S_)
        r = gates.reading(run, tr, S_)
        out.append({"left_out": i, "set_aside": len(S_), "share": r["share"],
                    "halves": r["halves"], "recall": r["recall"]})
    return out


def every_point(run: gates.Run, tr: gates.Truth) -> NB.Tally:
    """A label at every point of the space's pool, each weighing one."""
    t = NB.Tally(answered=Counter(), named={}, ruled_out={})
    for c in run.m.pool_cells():
        t.answered[c] = run.m.cells[c].weight
        t.named[c] = Counter({ACTIONS[i]: tr.kw[c][i] + tr.out[c][i]
                              for i in range(len(ACTIONS)) if tr.kw[c][i] + tr.out[c][i]})
    return t


def best_ranking(tag: str) -> tuple[tuple[str, ...], dict[str, Any]]:
    """The run's best ranking as `hierarchy.json` names it: the earliest of
    those that tie at the most right points. `NE-g1` checks it reproduces."""
    ranking, best = gates.best_ranking(gates.records(), tag)
    if H.rankings()[best["index"]] != ranking:
        raise RuntimeError(f"{tag}: hierarchy.json's best ranking is not its index's")
    return ranking, best


def headroom(run: gates.Run, tr: gates.Truth, reviewer: NS.Reviewer,
             installed: Installed) -> dict[str, Any]:
    """§3's headroom: every point answered, every ticket of the arrivals' pool
    answered, and the two levers together."""
    out: dict[str, Any] = {}
    built = run.b.build(every_point(run, tr))
    out["every_point"] = read_configuration(run, tr, built.aside, [], installed, built)
    pool = run.m.pools["arrivals"]
    asked = [NS.question(run.b, "label", p, reviewer) for p in pool.tickets]
    built = run.b.build(NB.tally(asked))
    out["every_arriving_ticket"] = read_configuration(run, tr, built.aside, asked, installed,
                                                      built)
    ranking, record = best_ranking(run.tag)
    best = gates.load(run.tag, ranking=ranking)
    btr = gates.truth_of(best)
    binst = Installed(best)
    nothing = read_configuration(best, btr, NB.EMPTY, [], binst)
    if nothing["share"] != record["share"]["fraction"]:
        raise RuntimeError(f"{run.tag}: the best ranking decides {nothing['share']}, "
                           f"not hierarchy.json's {record['share']['fraction']}")
    built = best.b.build(every_point(best, btr))
    out["both_levers"] = {
        "ranking": list(ranking), "index": record["index"],
        "rankings_tied_at_it": record["rankings_at_it"],
        "candidates": len(best.m.candidates), "units": len(best.m.units),
        "nothing_aside": nothing,
        "every_unit_aside": read_configuration(best, btr, gates.every_unit(best), [], binst),
        "every_point": read_configuration(best, btr, built.aside, [], binst, built),
        "installed": len(binst.seen)}
    return out


def random_units(run: gates.Run, tr: gates.Truth, k: int,
                 installed: Installed) -> dict[str, Any]:
    """§6.11: `k` units set aside at random, from every unit, in 25 draws."""
    shares, outside = [], []
    for d in range(plan.DRAWS):
        S_ = NS.random_units(len(run.m.units), k, d)
        installed(S_)
        r = gates.reading(run, tr, S_)
        shares.append(F(r["share"]))
        outside.append(r["halves"]["outside"])
    return {"units": k, "shares": [frac(s) for s in shares], "outside": outside,
            "least": frac(min(shares)), "median": frac(statistics.median(shares)),
            "most": frac(max(shares))}


def first_lever(tag: str) -> dict[str, Any]:
    """`PLAN_QUESTIONS.md`'s chosen arms at every budget, kind and pool: the
    median of each top set over the space, from its record."""
    arms = gates.records()["questions"]["runs"][tag]["arms"]
    return {key: {k: v["space"]["median"]["fraction"]
                  for k, v in arm["chosen"]["budgets"].items()}
            for key, arm in arms.items()}


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------

def stage_run(tag: str) -> dict[str, Any]:
    t0 = time.time()
    run = gates.load(tag)
    tr = gates.truth_of(run)
    codes = tr.codes

    def reviewer(p: int) -> str:
        return ACTIONS[codes[p]]

    kw = gates.cell_keyword(run)
    installed = Installed(run)
    arms: dict[str, Any] = {}
    chosen: dict[str, NS.Arm] = {}
    for pool_name in plan.POOLS:
        pool = run.m.pools[pool_name]
        for kind in plan.KINDS:
            key = f"{pool_name}|{kind}"
            ch = NS.chosen(run.b, pool, kind, reviewer)
            bad = NS.replay(run.b, pool, ch, True)
            if bad:
                raise RuntimeError(f"{tag} {key}: the chosen arm does not replay: {bad[:3]}")
            chosen[key] = ch
            draws = [NS.drawn(run.b, pool, kind, reviewer, d) for d in range(plan.DRAWS)]
            arms[key] = {"chosen": read_arm(run, tr, ch, kw, installed, True),
                         "drawn": [read_arm(run, tr, a, kw, installed, False) for a in draws]}
    thin = {kind: thin_label(run, tr, chosen[f"arrivals|{kind}"], installed)
            for kind in plan.KINDS}
    k = len(chosen["arrivals|label"].aside[plan.ROW_BUDGET])
    return {
        "tag": tag,
        "material": {"candidates": len(run.m.candidates), "units": len(run.m.units),
                     "cells": len(run.m.cells), "pool_cells": len(run.m.pool_cells()),
                     "units_in_order": [[u.name, list(u.rules), u.queue, u.points]
                                        for u in run.m.units]},
        "keep": gates.reading(run, tr, NB.EMPTY),
        "guard": gates.reading(run, tr, gates.every_unit(run)),
        "arms": arms,
        "thin": thin,
        "headroom": headroom(run, tr, reviewer, installed),
        "random_units": random_units(run, tr, k, installed),
        "first_lever": first_lever(tag),
        "bound": plan.REFERENCE[tag]["bound"],
        "installed": len(installed.seen),
        "seconds": round(time.time() - t0, 1),
    }


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def shown(x: F | int) -> str:
    return frac(x) if isinstance(x, F) else str(x)


def verdicts(runs: dict[str, Any]) -> dict[str, Any]:
    """`NE-a` to `NE-f`, each run against its line, ties against the claim, with
    §0's thin label."""
    rows = {}
    k = str(plan.ROW_BUDGET)
    for row in plan.ROWS:
        kind = plan.ROW_KIND[row]
        per: dict[str, Any] = {}
        for t in plan.L_RUNS:
            arm = runs[t]["arms"][f"arrivals|{kind}"]
            value = statistic(row, arm["chosen"]["budgets"][k])
            if row == "NE-c":
                draws = [statistic(row, d["budgets"][k]) for d in arm["drawn"]]
                line = statistics.median(draws)
                per[t] = {"value": shown(value), "line": shown(line),
                          "draws": {"least": shown(min(draws)), "most": shown(max(draws))},
                          "holds": value > line, "thin": min(draws) <= value <= max(draws)}
            else:
                line = LINES[row][t]
                holds = value > line
                rebuilt = [statistic(row, x) for x in runs[t]["thin"][kind]]
                per[t] = {"value": shown(value), "line": shown(line),
                          "rebuilt": {"least": shown(min(rebuilt)) if rebuilt else None,
                                      "most": shown(max(rebuilt)) if rebuilt else None},
                          "holds": holds, "thin": any((v > line) != holds for v in rebuilt)}
        holds = all(p["holds"] for p in per.values())
        if holds:
            thin = any(p["thin"] for p in per.values())
        else:
            thin = all(p["thin"] for p in per.values() if not p["holds"])
        rows[row] = {"verdict": "holds" if holds else "refuted", "holds": holds, "thin": thin,
                     "pool": "arrivals", "kind": kind, "budget": plan.ROW_BUDGET,
                     "holds_at": ">", "per_run": per}
    return rows


# ---------------------------------------------------------------------------
# The dry run's print of the material and of what the arms ask under the
# stand-ins, which read no truth
# ---------------------------------------------------------------------------

def print_make_up(checks: gates.Checks) -> None:
    print("\n  §1's material, recomputed without the truth:")
    for tag, r in checks.ng1["runs"].items():
        mat = r.get("material", {})
        short = {k: v for k, v in mat.items() if k not in ("keyword_units", "outside")}
        print(f"    {tag}: {json.dumps(short)}")
    print("\n  The selections' make-up under the stand-in reviewers, which read no truth:")
    for tag, make in checks.make_up.items():
        print(f"\n  {tag}")
        for key, first in make["first"].items():
            print(f"    {key:<16} first question: {first}")
        for key, arms in make["chosen"].items():
            for who, arm in arms.items():
                for k in map(str, plan.BUDGETS):
                    m = arm[k]
                    print(f"    {key:<16} {who:<6} {k:>3}: asked {m['asked']:>3}  "
                          f"keyword {m['keyword']:>3}  units {m['units_asked']:>3}  "
                          f"weight {m['weight']}  yes {m['yes']:>3}  "
                          f"set aside {len(m['set_aside'])}")
                print(f"    {key:<16} {who:<6} stopped {arm['stopped']}  "
                      f"bore on no unit {arm['bore_on_no_unit']}")
                print(f"    {key:<16} {who:<6} questions a unit at 251: "
                      f"{sorted(Counter(arm['251']['per_unit'].values()).items())}")
                print(f"    {key:<16} {who:<6} set aside at 50: {arm['50']['set_aside']}")
        for key, d in make["drawn"].items():
            for k in map(str, plan.BUDGETS):
                print(f"    drawn {key:<16} {k:>3}: keyword {d[k]['keyword']}  "
                      f"in a reach under keep {d[k]['in_a_reach_under_keep']}")


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("nested/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_NESTED.md — A REVIEWER'S ANSWERS DECIDE WHICH NESTED RULES THE LOOP KEEPS")
    print("=" * 78)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    print_make_up(checks)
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
              + "  ".join(f"{t} {p['value']} vs {p['line']}" for t, p in r["per_run"].items()))
    plan.OUT.mkdir(exist_ok=True)
    plan.SCORE_PATH.write_text(json.dumps({
        "_env": environment(draws=plan.DRAWS, draw_seed=plan.DRAW_SEED,
                            budgets=list(plan.BUDGETS), construction=plan.CONSTRUCTION),
        "what": "a reviewer's answers decide which of the loop's nested rules each of "
                "PLAN_CORRECTIONS.md's three L final bases keeps, under the ranking its "
                "declarations chose, beside drawn answers",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any figure here existed",
        "surface": "the exhaustive space, 134,400 points, for every row; the corpus's 2,000 "
                   "arrivals beside, and the share without the asked tickets",
        "gates": {"NE-g1": checks.ng1, "NE-g2": checks.ng2, "NE-g3": checks.ng3,
                  "NE-g4": checks.ng4},
        "stand_in_make_up": checks.make_up,
        "rows": rows,
        "comparators": checks.ng1["records"]["held"],
        "runs": runs,
        "seconds": round(time.time() - t0, 1),
    }, indent=1) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
