"""
Stage C of `PLAN_REVIEWER.md` §9: the model's answers read as `PLAN_NESTED.md`'s
reviewer, scored. **Free**, and gated on the plan's signature: it refuses while
§0 is unsigned, before it builds or measures anything; no flag skips that.
`--dry-run` runs `RV-g1` to `RV-g3` and writes nothing. It reads no session and
no Stage A record, since before the signature neither exists.

It reads the sessions' records, each under this protocol and holding its
session's asks, and Stage A's record, whose design they must hold. Then, for
each run, in a process of its own:

  1. the material, through `nested/`, and the policy's queue at every point,
     from `nested/gates.py`'s `truth_of`;
  2. **each pass's reviewer**: at every ticket the queue of the answer it reads,
     its first valid one in re-ask order, and at a ticket of the pool with none,
     keep's queue there: an abstention (`reviewer/reviewers.py`);
  3. under each pass's reviewer, `nested/select.py`'s chosen arm and its 25
     draws on the arrivals' pool, in both kinds, each replayed, every answer
     checked to be the reviewer's, and read at 10, 50, 100 and 251;
  4. **the model's configuration**: pass 1's chosen label arm after fifty
     answers, and pass 2's beside it; the first rebuilt fifty times, less one
     answer each time (§0's thin label);
  5. **the shuffled reviewers**: at each pass, 25, each the policy's queue but at
     as many askable tickets as that pass's reviewer names another queue at;
     **the compiled reviewers**: the five, from `reviewer/reviewers.py`; under
     each, the chosen label arm;
  6. under each pass's reviewer, `PLAN_AGAIN.md`'s repeat and spread, and, for
     `RV-f`, `PLAN_NESTED.md`'s oracle's chosen arms beside.

Then `RV-a` to `RV-e`, each with §0's thin and no-value rules, and `RV-f`.

**Every configuration the stage reads is installed into a fresh rung 2 engine
first**, through `erring/score.py`'s `Table`, which calls `nested/score.py`'s
`Installed`: the stage stops before it writes if one is refused, or if the engine
decides a point otherwise than the builder.

**Every adjudicated value is kept as an exact fraction, its decimal and its
points**, and every comparison with a line is exact.

Surfaces: the exhaustive space, 134,400 points, for every row; its 67,200 points
outside the keyword half for `RV-e`; the corpus's distinct arrivals beside.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure here existed; the
gate is what says so.

    python3 -m reviewer.score --dry-run           # RV-g1..RV-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m reviewer.score    # RV-a to RV-e, and RV-f
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from collections import Counter
from fractions import Fraction as F
from multiprocessing import get_context
from typing import Any, Sequence

from harness.domain import ACTIONS
from harness.provenance import describe, environment

from again import trigger as TG
from corrections import plan as CP
from erring import score as ES
from manual import instrument as MI
from nested import build as NB
from nested import gates as NG
from nested import score as NSC
from nested import select as NS
from questions import candidates as QC

from . import ask as asker
from . import gates, plan, population, reviewers

frac = NG.frac
dumps = ES.dumps                   # one table row a line, as `erring/score.py` writes
COLUMNS = ES.COLUMNS
ONCALL = "ONCALL_ESCALATION"
TRIGGERED = ("repeat", "spread")
ABSTAIN = "abstains"

# What every run of the stage reads, set by `main` before the runs fork.
HANDED: dict[str, Any] = {}


# ---------------------------------------------------------------------------
# The sessions, read and checked
# ---------------------------------------------------------------------------

def read_sessions(design: population.Design) -> dict[str, dict[str, Any]]:
    """Each pass's record, under this protocol, holding its session's asks at
    the design's digests, written behind Stage A's record as it stands."""
    sha = asker.sample_sha256()
    out = {}
    for s in plan.PASSES:
        path = plan.ask_path(s)
        if not path.exists():
            sys.exit(f"\nREFUSED: no record of {s} at {path}.\n")
        rec = json.loads(path.read_text())
        problems = session_problems(rec, s, design, sha)
        if problems:
            sys.exit(f"\nREFUSED: {path} — {problems[:3]}. Nothing was written.\n")
        out[s] = rec
    return out


def session_problems(rec: dict[str, Any], session: str, design: population.Design,
                     sha: str) -> list[str]:
    problems = []
    wrong = asker.under_protocol(rec)
    if wrong:
        problems.append(f"not under this protocol: {sorted(wrong)}")
    if rec.get("session") != session:
        problems.append(f"the record of {rec.get('session')}, not {session}")
    if rec.get("sample_sha256") != sha:
        problems.append("written behind another Stage A record")
    rows = rec.get("rows", [])
    firsts = [r["id"] for r in rows if r["reask"] == 0]
    if sorted(firsts) != sorted(design.sessions[session]):
        problems.append("its first asks are not the session's")
    for r in rows:
        a = design.asks.get(r.get("prompt"))
        if a is None or r.get("ticket") != a.ticket or r.get("digest") != a.digest:
            problems.append(f"{r.get('id')}: not the design's ask")
            break
        if not 0 <= r["reask"] <= plan.MAX_REASKS:
            problems.append(f"{r['id']}: re-ask {r['reask']}")
            break
        if r.get("valid") != plan.valid(r.get("failure"), r.get("payload"), r.get("served_by")):
            problems.append(f"{r['id']}: its flag is not §0's validity")
            break
    read = {r["ticket"]: r["payload"]["action"] for r in rows if r.get("read")}
    if read != {t: q for t, q in reviewers.answers_of(rows).items() if q is not None}:
        problems.append("the answers it marks read are not the ones the reviewer reads")
    return problems


# ---------------------------------------------------------------------------
# An arm, asked, replayed and read
# ---------------------------------------------------------------------------

def chosen(run: NG.Run, pool: Any, kind: str, rv: reviewers.Reviewer, where: str) -> NS.Arm:
    arm = NS.chosen(run.b, pool, kind, rv)
    bad = NS.replay(run.b, pool, arm, True)
    bad += [f"question {k}: not the reviewer's answer"
            for k, x in enumerate(arm.asked) if NS.question(run.b, kind, x.ticket, rv) != x]
    if bad:
        raise RuntimeError(f"{run.tag} {where}: the chosen arm does not replay: {bad[:3]}")
    return arm


def drawn(run: NG.Run, pool: Any, kind: str, rv: reviewers.Reviewer, d: int, where: str
          ) -> NS.Arm:
    arm = NS.drawn(run.b, pool, kind, rv, d)
    bad = NS.replay(run.b, pool, arm, False)
    bad += [f"question {k}: not the reviewer's answer"
            for k, x in enumerate(arm.asked) if NS.question(run.b, kind, x.ticket, rv) != x]
    if bad:
        raise RuntimeError(f"{run.tag} {where} draw {d}: the arm does not replay: {bad[:3]}")
    return arm


def walked(run: NG.Run, pool: Any, kind: str, rv: reviewers.Reviewer, arm: str, where: str
           ) -> TG.Walk:
    w = TG.walk(run.b, pool, kind, rv, arm)
    bad = TG.replay(run.b, pool, w, rv)
    if bad:
        raise RuntimeError(f"{run.tag} {where} {arm}: the arm does not replay: {bad[:3]}")
    return w


def questions(run: NG.Run, arm: NS.Arm, codes: bytes, k: int = plan.ROW_BUDGET
              ) -> list[list[Any]]:
    """An arm's first `k` questions: the ticket, its cell, the unit it was for,
    what it asked about, the answer, and the policy's queue there."""
    return [[x.ticket, x.cell, run.m.units[u].name, x.about, x.answer, ACTIONS[codes[x.ticket]]]
            for x, u in zip(arm.asked[:k], arm.picks[:k])]


def at(row: Sequence[Any], what: str, k: int = plan.ROW_BUDGET) -> Any:
    return ES.at(row, what, k)


# ---------------------------------------------------------------------------
# The model's configuration, and the readings a row needs
# ---------------------------------------------------------------------------

def reading_of(table: ES.Table, i: int) -> dict[str, Any]:
    """A configuration's statistics: its share of the space and its right points
    outside the keyword half, each exact."""
    r = table.rows[i]
    return {"configuration": i, "share": table.share(i), "right": r[1], "outside": r[3]}


def leave_one_out(run: NG.Run, table: ES.Table, arm: NS.Arm) -> list[dict[str, Any]]:
    """§0's thin label: the configuration rebuilt from the arm's first fifty
    answers, less one each time, as `PLAN_NESTED.md` read it."""
    asked = arm.asked[:plan.ROW_BUDGET]
    out = []
    for i in range(len(asked)):
        S_ = run.b.build(NB.tally(asked[:i] + asked[i + 1:])).aside
        out.append({"left_out": i, **reading_of(table, table(S_))})
    return out


def accuracy(held: dict[int, str], codes: bytes, points: Sequence[int]) -> dict[str, Any]:
    right = sum(1 for x in points if held.get(x) == ACTIONS[codes[x]])
    return {"right": right, "of": len(points)}


def against_keep(run: NG.Run, held: dict[int, str], abstaining: set[int], codes: bytes,
                 points: Sequence[int]) -> dict[str, int]:
    """At each pool ticket, keep's queue and the reviewer's, each right or not."""
    out: Counter = Counter()
    for x in points:
        keep = NS.keep_queue(run.b, run.m.cell_of[x])
        t = ACTIONS[codes[x]]
        said = ABSTAIN if x in abstaining else ("right" if held[x] == t else "wrong")
        out[f"keep_{'right' if keep == t else 'wrong'}|{said}"] += 1
        if x not in abstaining and held[x] == keep:
            out["names_keeps_queue"] += 1
    return dict(sorted(out.items()))


def spread(xs: Sequence[F]) -> list[str]:
    s = sorted(xs)
    m = len(s)
    return [frac(v) for v in (s[0], s[m // 4], s[m // 2], s[(3 * m) // 4], s[-1])] if s else []


def recall(table: ES.Table, i: int, q: str) -> str:
    j = ACTIONS.index(q)
    return frac(F(table.rows[i][5][j], table.tr.total[j]))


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
    point = HANDED["points"]
    askable = reviewers.askable(pool)
    keep_i, guard_i = table(NB.EMPTY), table(NG.every_unit(run))
    pool_points = sorted(pool.tickets)

    oracle_rv = reviewers.from_codes(codes)
    oracle = {kind: chosen(run, pool, kind, oracle_rv, f"the oracle {kind}") for kind in plan.KINDS}
    out: dict[str, Any] = {
        "tag": tag,
        "material": {"units": [[u.name, u.queue, u.points] for u in run.m.units],
                     "cells": len(run.m.cells), "pool_tickets": len(pool_points),
                     "askable": len(askable), "points_by_queue": dict(zip(ACTIONS, tr.total))},
        "keep": reading_of(table, keep_i), "guard": reading_of(table, guard_i),
        "oracle": {kind: ES.arm_row(run, table, codes, a) for kind, a in oracle.items()},
        "passes": {}, "shuffled": {}, "compiled": [],
    }

    model: dict[str, Any] = {}
    for p in plan.PASSES:
        held, abstaining = reviewers.beliefs(run.b, pool, run.m.cell_of, HANDED["answers"][p],
                                             point)
        rv = reviewers.reviewer(held)
        abst = set(abstaining)
        arms: dict[str, Any] = {}
        for kind in plan.KINDS:
            c = chosen(run, pool, kind, rv, f"{p} {kind}")
            arms[kind] = {"chosen": ES.arm_row(run, table, codes, c),
                          "questions": questions(run, c, codes, max(plan.BUDGETS)),
                          "drawn": [ES.arm_row(run, table, codes,
                                               drawn(run, pool, kind, rv, d, f"{p} {kind}"))
                                    for d in range(plan.DRAWS)],
                          "again": {a: ES.arm_row(run, table, codes,
                                                  walked(run, pool, kind, rv, a, f"{p} {kind}"))
                                    for a in TRIGGERED}}
            if kind == plan.ROW_KIND:
                model[p] = c
        m = model[p]
        first = m.asked[:plan.ROW_BUDGET]
        i = at(arms[plan.ROW_KIND]["chosen"], "configuration")
        built = run.b.build(NB.tally(first))
        if built.aside != m.aside[plan.ROW_BUDGET]:
            raise RuntimeError(f"{tag} {p}: the configuration rebuilt at fifty differs")
        out["passes"][p] = {
            "arms": arms,
            "model": reading_of(table, i),
            "abstaining": {"pool": len(abstaining), "of": len(pool_points),
                           "in_fifty": sum(1 for x in first if x.ticket in abst),
                           "tickets": abstaining},
            "wrong_at_askable": reviewers.wrong_at(held, codes, askable),
            "accuracy": {"pool": accuracy(held, codes, pool_points),
                         "askable": accuracy(held, codes, askable),
                         "asked": accuracy(held, codes, [x.ticket for x in first])},
            "against_keep": against_keep(run, held, abst, codes, pool_points),
            "units": NSC.behind(run, built, first, True),
            "without_asked": NSC.without_asked(run, tr, built.aside, first, table.rows[i][1]),
            "oncall_recall": recall(table, i, ONCALL),
        }

    out["leave_one_out"] = leave_one_out(run, table, model["pass1"])

    for p in plan.PASSES:
        w = out["passes"][p]["wrong_at_askable"]
        rows = []
        for s, beliefs in enumerate(reviewers.shuffled_reviewers(tag, p, codes, askable, w)):
            c = chosen(run, pool, plan.ROW_KIND, reviewers.from_codes(beliefs),
                       f"{p} shuffled {s}")
            rows.append(ES.arm_row(run, table, codes, c))
        out["shuffled"][p] = {"wrong": w, "arms": rows,
                              "shares": [frac(table.share(at(r, "configuration"))) for r in rows]}

    for k, answers in enumerate(HANDED["compiled"]):
        held, abstaining = reviewers.beliefs(run.b, pool, run.m.cell_of, answers, point)
        c = chosen(run, pool, plan.ROW_KIND, reviewers.reviewer(held), f"compiled {k}")
        row = ES.arm_row(run, table, codes, c)
        out["compiled"].append({"abstaining": len(abstaining), "arm": row,
                                "wrong_at_askable": reviewers.wrong_at(held, codes, askable),
                                "share": frac(table.share(at(row, "configuration")))})

    out["configurations"] = table.rows
    out["installed"] = len(table.installed.seen)
    out["seconds"] = round(time.time() - t0, 1)
    return out


# ---------------------------------------------------------------------------
# The rows: pure functions of what each run gave, so a test can hand them rows
# ---------------------------------------------------------------------------

def value(x: F | int, denominator: int) -> dict[str, Any]:
    """An exact fraction, its decimal and its points."""
    f = F(x) if isinstance(x, F) else F(x, denominator)
    return {"fraction": frac(f), "decimal": float(f), "points": f * denominator}


def points_of(v: dict[str, Any]) -> dict[str, Any]:
    p = v["points"]
    return {**v, "points": int(p) if p.denominator == 1 else frac(p)}


def holds_at(row: str, x: F | int, line: F | int) -> bool:
    """Whether a value lies on the side of its line where the row holds."""
    return x < line if plan.SIDES[row] == "<" else x > line


def median_of(xs: Sequence[F]) -> F:
    """The middle of an odd count: the 13th of 25, the 3rd of five."""
    if len(xs) % 2 != 1:
        raise ValueError(f"a median of {len(xs)} comparators")
    return sorted(xs)[len(xs) // 2]


def no_value(ab: dict[str, Any]) -> bool:
    """§0: more than one in ten of a run's pool abstaining."""
    return F(ab["pool"], ab["of"]) > plan.NO_VALUE_SHARE


def run_row(row: str, tag: str, s: dict[str, Any]) -> dict[str, Any]:
    """One run of one row, from what the run gave: the model's statistics in each
    pass, the leave-one-out, the comparators' shares, and the abstentions."""
    stat = "outside" if row == "RV-e" else "share"
    denominator = plan.N_HALF if row == "RV-e" else plan.N_SPACE
    p1, p2 = s["abstaining"]["pass1"], s["abstaining"]["pass2"]
    if no_value(p1):
        return {"no_value": True, "holds": None, "thin": None,
                "abstaining": {"pool": p1["pool"], "of": p1["of"]},
                "why": "pass 1 leaves more than one in ten of the pool abstaining"}
    x1 = s["model"]["pass1"][stat]
    x2 = s["model"]["pass2"][stat]
    read_p2 = not no_value(p2)
    why = []
    out: dict[str, Any] = {"no_value": False}
    if row in plan.LINES:
        line = plan.LINES[row][tag]
        holds = holds_at(row, x1, line)
        loo = [x[stat] for x in s["leave_one_out"]]
        turning = [k for k, x in enumerate(loo) if holds_at(row, x, line) != holds]
        if turning:
            why.append(f"one answer decides it: leaving out answer {turning[0]} turns it")
        out["left_out_turning"] = turning
        line2 = line
    else:
        comp1 = s["shuffled"]["pass1"] if row == "RV-c" else s["compiled"]
        comp2 = s["shuffled"]["pass2"] if row == "RV-c" else s["compiled"]
        line, line2 = median_of(comp1), median_of(comp2)
        holds = holds_at(row, x1, line)
        inside = min(comp1) <= x1 <= max(comp1)
        if inside:
            why.append("the model's share lies inside the comparators' range")
        out["comparators"] = {"least": points_of(value(min(comp1), denominator)),
                              "median": points_of(value(line, denominator)),
                              "most": points_of(value(max(comp1), denominator))}
        out["inside"] = inside
        out["pass2_median"] = points_of(value(line2, denominator))
    if read_p2 and holds_at(row, x2, line2) != holds:
        why.append("pass 2 falls on the other side")
    if not read_p2:
        out["pass2_not_read"] = "pass 2 leaves more than one in ten of the pool abstaining"
    if s["abstaining"]["pass1"]["in_fifty"]:
        why.append("the fifty answers hold an abstention")
    out.update({"holds": holds, "thin": bool(why), "why": why,
                "value": points_of(value(x1, denominator)),
                "line": points_of(value(line, denominator)),
                "pass2": points_of(value(x2, denominator))})
    return out


def verdict_of(row: str, per: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """A row holds when every run holds; it is refuted when a run with value
    refutes it; with neither, a run with no value leaves it `unadjudicable`. A
    hold is thin when any run is; a refutation when every run that refutes it
    is."""
    valued = {t: p for t, p in per.items() if not p["no_value"]}
    refuting = [t for t, p in valued.items() if not p["holds"]]
    if refuting:
        verdict, holds, thin = "refuted", False, all(per[t]["thin"] for t in refuting)
    elif len(valued) == len(per):
        verdict, holds, thin = "holds", True, any(p["thin"] for p in per.values())
    else:
        verdict, holds, thin = "unadjudicable", None, None
    out = {"verdict": verdict, "holds": holds, "thin": thin, "side": plan.SIDES[row],
           "pool": plan.POOL, "kind": plan.ROW_KIND, "budget": plan.ROW_BUDGET,
           "per_run": per}
    if verdict == "unadjudicable":
        out["unadjudicable"] = True
    return out


def summaries(runs: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """What the rows read of each run, as exact numbers."""
    out = {}
    for tag, r in runs.items():
        out[tag] = {
            "model": {p: {"share": r["passes"][p]["model"]["share"],
                          "outside": r["passes"][p]["model"]["outside"]} for p in plan.PASSES},
            "leave_one_out": [{"share": x["share"], "outside": x["outside"]}
                              for x in r["leave_one_out"]],
            "shuffled": {p: [F(x) for x in r["shuffled"][p]["shares"]] for p in plan.PASSES},
            "compiled": [F(x["share"]) for x in r["compiled"]],
            "abstaining": {p: {k: r["passes"][p]["abstaining"][k]
                               for k in ("pool", "of", "in_fifty")} for p in plan.PASSES},
        }
    return out


def verdicts(stats: dict[str, dict[str, Any]]) -> dict[str, Any]:
    rows = {row: verdict_of(row, {t: run_row(row, t, stats[t]) for t in plan.L_RUNS})
            for row in plan.ROWS}
    rows["RV-f"] = {"adjudicates": False,
                    "what": "reported: every arm at every budget, both kinds and passes, in "
                            "`runs`; the readings in `RV-f`"}
    return rows


# ---------------------------------------------------------------------------
# RV-f: what reading the rows needs, read across runs
# ---------------------------------------------------------------------------

def session_reading(rec: dict[str, Any]) -> dict[str, Any]:
    """Abstentions, the pin, the tokens and the pace of one session. The bill is
    read by generation id, outside the record."""
    rows = rec["rows"]
    attempts = [a for r in rows for a in r.get("call_attempts") or []]
    reached = [a for a in attempts if asker.reached_the_model(a)]
    seconds = [r["seconds"] for r in rows if r.get("seconds") is not None]
    tokens = {k: sum(a.get(k) or 0 for a in reached)
              for k in ("prompt_tokens", "completion_tokens", "reasoning_tokens")}
    return {"asks": len(rows), "valid": sum(1 for r in rows if r.get("valid")),
            "reasked": sum(1 for r in rows if r["reask"]),
            "abstaining": len(rec.get("abstaining", [])),
            "failed": sum(1 for r in rows if r.get("failure")),
            "attempts": len(attempts), "refused_for_the_rate": len(attempts) - len(reached),
            "served_by": dict(Counter(str(a.get("provider")) for a in reached)),
            "finish_reasons": dict(Counter(str(a.get("finish_reason")) for a in reached)),
            "tokens": tokens,
            "reasoning_tokens_median": statistics.median(
                [a.get("reasoning_tokens") or 0 for a in reached]) if reached else None,
            "seconds": {"sum": round(sum(seconds), 1),
                        "median": statistics.median(seconds) if seconds else None},
            "workers": rec.get("workers"), "started_at": rec.get("started_at"),
            "first_kept": rec.get("first_kept"), "finished_at": rec.get("finished_at"),
            "resumed_at": rec.get("resumed_at")}


def global_reading(answers: dict[str, dict[int, str | None]], points: dict[int, int],
                   codes: bytes, qa: dict[str, Any]) -> dict[str, Any]:
    """Over the 1,743 tickets: each pass's accuracy by the policy's queue, the
    two passes against each other, and `PLAN_QUEUE_ALONE.md`'s answers beside."""
    out: dict[str, Any] = {"by_queue": {}, "accuracy": {}}
    for p, ans in answers.items():
        table: dict[str, Counter] = {q: Counter() for q in ACTIONS}
        for t, q in ans.items():
            table[ACTIONS[codes[points[t]]]][q or ABSTAIN] += 1
        out["by_queue"][p] = {q: dict(sorted(c.items())) for q, c in table.items()}
        right = sum(1 for t, q in ans.items() if q == ACTIONS[codes[points[t]]])
        out["accuracy"][p] = {"right": right, "of": len(ans)}
    a1, a2 = answers["pass1"], answers["pass2"]
    both: Counter = Counter()
    for t in a1:
        truth = ACTIONS[codes[points[t]]]
        if a1[t] is None or a2[t] is None:
            both["an_abstention"] += 1
            continue
        both["same" if a1[t] == a2[t] else "differ"] += 1
        both[f"{'right' if a1[t] == truth else 'wrong'}|{'right' if a2[t] == truth else 'wrong'}"] += 1
    out["across_passes"] = dict(sorted(both.items()))
    beside: Counter = Counter()
    for k, v in qa["asks"].items():
        t = v["ticket"]
        truth = ACTIONS[codes[points[t]]]
        for s in ("pass1", "pass2"):
            theirs = v[s]["action"] if v[s]["valid"] else None
            beside[f"queue_alone_{s}|{'right' if theirs == truth else 'not'}"] += 1
            for p in plan.PASSES:
                beside[f"queue_alone_{s}_vs_{p}|{'same' if theirs == answers[p][t] else 'differ'}"] += 1
        for p in plan.PASSES:
            beside[f"{p}|{'right' if answers[p][t] == truth else 'not'}"] += 1
    out["queue_alone_beside"] = dict(sorted(beside.items()))
    return out


def rv_f(runs: dict[str, dict[str, Any]], stats: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Per run: the spreads, the rarest queue, the alarm, the shares without the
    asked tickets, the moves against the oracle's configuration, and
    `PLAN_AGAIN.md`'s selectors at fifty."""
    out = {}
    for tag, r in runs.items():
        oracle_i = at(r["oracle"][plan.ROW_KIND], "configuration")
        names = [u[0] for u in r["material"]["units"]]
        per = {"shuffled_spread": {p: spread(stats[tag]["shuffled"][p]) for p in plan.PASSES},
               "shuffled_wrong": {p: r["shuffled"][p]["wrong"] for p in plan.PASSES},
               "compiled_shares": [x["share"] for x in r["compiled"]],
               "compiled_wrong": [x["wrong_at_askable"] for x in r["compiled"]],
               "compiled_abstaining": [x["abstaining"] for x in r["compiled"]],
               "oracle_configuration": oracle_i, "passes": {}}
        for p in plan.PASSES:
            q = r["passes"][p]
            ch = q["arms"][plan.ROW_KIND]["chosen"]
            i = at(ch, "configuration")
            per["passes"][p] = {
                "share": frac(q["model"]["share"]), "oncall_recall": q["oncall_recall"],
                "against": at(ch, "against"), "wrong": at(ch, "wrong"),
                "without_asked": q["without_asked"],
                "moved_from_the_oracle": {
                    "set_aside_too": [names[u] for u in sorted(
                        set(r["configurations"][i][0]) - set(r["configurations"][oracle_i][0]))],
                    "kept_too": [names[u] for u in sorted(
                        set(r["configurations"][oracle_i][0]) - set(r["configurations"][i][0]))]},
                "again": {a: frac(F(r["configurations"][at(q["arms"][plan.ROW_KIND]["again"][a],
                                                          "configuration")][1], plan.N_SPACE))
                          for a in TRIGGERED},
                "yes_no": frac(F(r["configurations"][at(q["arms"]["yes_no"]["chosen"],
                                                        "configuration")][1], plan.N_SPACE))}
        out[tag] = per
    return out


def jsonable(x: Any) -> Any:
    """The record as JSON holds it: every exact fraction written as text."""
    if isinstance(x, F):
        return frac(x)
    if isinstance(x, dict):
        return {k: jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    return x


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage C of PLAN_REVIEWER.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run RV-g1 to RV-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("reviewer/score.py writes Stage C")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_REVIEWER.md — THE MODEL AS ITS OWN REVIEWER, ON THE NESTED RULES' LEVER")
    print("=" * 78)
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    ok, why = asker.sample_matches(checks.design)
    if not ok:
        sys.exit(f"\nREFUSED: {why}. Nothing was written.\n")

    design = checks.design
    sessions = read_sessions(design)
    answers = {p: reviewers.answers_of(sessions[p]["rows"]) for p in plan.PASSES}
    space, cases = MI.space(), population.corpus()
    points = gates.ticket_points(space)
    prior = json.loads(CP.ask_path(plan.COMPILED_SESSION).read_text())
    compiled = [reviewers.compiled_queues(reviewers.compiled_base(row["payload"], space),
                                          design.tickets, cases)
                for row in reviewers.compiled_answers(prior)]
    HANDED.update({"answers": answers, "points": points, "compiled": compiled})

    with get_context("fork").Pool(len(plan.L_RUNS)) as pool:
        per_run = pool.map(stage_run, plan.L_RUNS)
    runs = {r["tag"]: r for r in per_run}
    stats = summaries(runs)
    rows = verdicts(stats)
    codes = QC.queues_of_points(MI.space_truth(), plan.N_SPACE)
    qa = json.loads(plan.sample_path().read_text())["references"]
    readings = {"runs": rv_f(runs, stats), "tickets": global_reading(answers, points, codes, qa),
                "sessions": {p: session_reading(sessions[p]) for p in plan.PASSES}}
    for name, r in rows.items():
        if r.get("adjudicates") is False:
            continue
        print(f"  {name}: {r['verdict'].upper() if r['verdict'] != 'holds' else 'holds'}"
              f"{', thin' if r['thin'] else ''}")
    plan.OUT.mkdir(exist_ok=True)
    plan.score_path().write_text(dumps(jsonable({
        "_env": environment(order_seed=plan.ORDER_SEED, shuffle_seed=plan.SHUFFLE_SEED,
                            shuffled=plan.SHUFFLED, draws=plan.DRAWS, draw_seed=plan.DRAW_SEED,
                            budgets=list(plan.BUDGETS)),
        "what": "PLAN_NESTED.md's lever on PLAN_CORRECTIONS.md's three L final bases, its "
                "questions answered by the loop's own model under the catalogue, beside "
                "shuffled and compiled reviewers",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any figure here existed",
        "surface": "the exhaustive space, 134,400 points, for every row; its 67,200 points "
                   "outside the keyword half for RV-e; the corpus's distinct arrivals beside",
        "columns": COLUMNS,
        "gates": checks.summary(),
        "rows": rows,
        "RV-f": readings,
        "lines": {row: {t: frac(v) for t, v in line.items()} for row, line in plan.LINES.items()},
        "runs": runs,
        "seconds": round(time.time() - t0, 1),
    })) + "\n")
    print(f"\n-> {plan.score_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
