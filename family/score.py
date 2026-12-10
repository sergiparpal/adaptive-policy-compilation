"""
Stage C of `PLAN_FAMILY.md` §9: scoring, and the six adjudications. **Free**,
and gated on the plan's signature: it refuses while §0 is unsigned, before it
builds or measures anything; no flag skips that. `--dry-run` runs `FA-g1` to
`FA-g3` and writes nothing. It reads no session and no Stage A record, since
before the signature neither exists.

It reads Stage A's record and the six sessions' records, each under this
protocol, holding its session's asks at the design's digests and written behind
Stage A's record as it stands. Then:

  1. **first match**, by `first_match/`'s and `apply/`'s functions: each model's
     answers at the 320 decisions in both passes, its `acc_q` and `acc_r` with
     their standard errors clustered by ticket and their runs, and the class of
     every answer by the rules its ticket matches in level 3's text;
  2. **the compile**, by `manual/`'s: each ask installed by `manual/compile.py`
     and read on the space under rung 2's engine, at every level, with its rules
     installed and rejected and its recall of the eight queues;
  3. **the reviewer**, in each L run, in a process of its own, by `reviewer/`'s,
     `nested/`'s and `erring/`'s: each model's two pass reviewers, the chosen
     and drawn arms on the arrivals' pool in both kinds at every budget, each
     replayed and checked to be the reviewer's, and each model's configuration:
     pass 1's chosen label arm after fifty answers, pass 2's beside it, and the
     first rebuilt fifty times, less one answer each time;
  4. **`sec`**, at the exception's 51 tickets, in both passes;

then `FA-a` to `FA-f`, each with §0's thin and no-value rules, and `FA-g`.

THE ROWS TAKE THE CLOSED ROWS' RULES, CALLED (§0, *A thin label*):
  - `FA-b`, `FA-c` and parts (i) and (ii) take `first_match.score.thin`. `FA-c`
    reads `FM-e`'s line the other way, so its verdict is that rule's, exchanged;
  - `FA-d` and part (iii) take `manual.score.single`, `G-a`'s;
  - `FA-e` and part (iv) take `reviewer.score.run_row` and `verdict_of` for
    `RV-a`, whose band `FA-e` exchanges;
  - `FA-f` and part (v) are new, and written here.
`FA-g2` holds the first three to the closed records: run on them, the functions
here give back `FM-e`, `FM-d`, `G-a` and `RV-a`'s configurations.

THE LABELS ENTER HERE AND NOWHERE ELSE. `y` is a loop record row's `truth`,
read by `apply.score.labels`; the policy's queue at every point of the space is
`nested/gates.py`'s `truth_of` and `manual/instrument.py`'s `over_space`. The
answers come from the sessions' rows, which carry none.

**Every configuration the stage reads is installed into a fresh rung 2 engine
first**, through `erring/score.py`'s `Table`. **Every adjudicated value is kept
as an exact fraction, its decimal and its counts**, and every comparison with a
line is exact.

Surfaces: the 320 decisions for first match; the exhaustive space, 134,400
points, for the compile and the reviewer, with its halves; the exception's 51
arriving tickets for `sec`.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure here existed; the
gate is what says so.

    python3 -m family.score --dry-run           # FA-g1..FA-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m family.score    # FA-a to FA-f, and FA-g
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
import time
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction as F
from multiprocessing import get_context
from typing import Any, Iterable, Sequence

from harness.domain import ACTIONS
from harness.provenance import describe, environment

from apply import score as AS
from erring import score as ES
from first_match import ask as fm_ask
from first_match import score as FS
from manual import compile as MC
from manual import instrument as MI
from manual import score as MS
from manual.sample import cells as m_cells
from nested import build as NB
from nested import gates as NG
from nested import score as NSC
from queue_alone import orders as qorders
from queue_alone import rules as qrules
from reviewer import names as RN
from reviewer import reviewers as RV
from reviewer import score as RS

from . import plan, population

hits, mean, clustered_se = AS.hits, AS.mean, AS.clustered_se
frac = NG.frac
dumps = ES.dumps                   # one table row a line, as `erring/score.py` writes
ONCALL = RS.ONCALL
PASSES = (1, 2)
PASS = {1: "pass1", 2: "pass2"}
FM_SESSIONS = {1: "fm1", 2: "fm2"}
RV_SESSIONS = {1: "rv1", 2: "rv2"}
EXCHANGE = {"holds": "refuted", "refuted": "holds"}
NO_VALUE = "unadjudicable"

# What every run of the stage reads, set by `main` before the runs fork.
HANDED: dict[str, Any] = {}


# ---------------------------------------------------------------------------
# Exact values
# ---------------------------------------------------------------------------

def line_of(x: F) -> dict[str, Any]:
    return {"fraction": frac(x), "decimal": float(x)}


def exact(x: F, of: int, unit: str = "count") -> dict[str, Any]:
    """An exact fraction, its decimal, and its count of `of`."""
    c = F(x) * of
    return {"fraction": frac(x), "decimal": float(x),
            unit: int(c) if c.denominator == 1 else frac(c), "of": of}


# ---------------------------------------------------------------------------
# §0's validity, read on a row
# ---------------------------------------------------------------------------

def lane_of(row: dict[str, Any]) -> str:
    """A row's lane: this plan's `lane`, or a closed first-match record's `arm`."""
    return row.get("lane") or row.get("arm")


def is_valid(row: dict[str, Any] | None, kind: str, provider: str | None) -> bool:
    return row is not None and plan.valid(kind, provider, row.get("failure"),
                                          row.get("payload"), row.get("served_by"))


def answer(row: dict[str, Any] | None, kind: str, provider: str | None) -> str | None:
    """A row's queue if it is valid under §0 for `provider`; None otherwise, or
    with no row."""
    return row["payload"]["action"] if is_valid(row, kind, provider) else None


def carries_reasoning(row: dict[str, Any]) -> bool:
    """§0: an answer carries reasoning tokens when an attempt of it reports any."""
    return any(fm_ask.reasoned(a) for a in row.get("call_attempts") or [])


def off_rule(rows: Iterable[dict[str, Any]], kind: str, provider: str | None) -> dict[str, Any]:
    """§0's rule for an off arm: no value if more than one in ten of its valid
    answers carry reasoning tokens."""
    valid = [r for r in rows if is_valid(r, kind, provider)]
    k = sum(1 for r in valid if carries_reasoning(r))
    share = F(k, len(valid)) if valid else None
    return {"valid": len(valid), "reasoning": k,
            "share": None if share is None else exact(share, len(valid)),
            "no_value": share is not None and share > plan.OFF_REASONING_SHARE}


def no_value(out: dict[str, Any], reasons: list[str]) -> dict[str, Any]:
    out.update({"verdict": NO_VALUE, "unadjudicable": True, "holds": None, "thin": None,
                "why": reasons})
    return out


# ---------------------------------------------------------------------------
# First match: FA-b, FA-c, parts (i) and (ii)
# ---------------------------------------------------------------------------

def by_pass(records: dict[int, dict[str, Any]], model: str | None = None
            ) -> dict[int, dict[tuple[str, int], dict[str, Any]]]:
    """Each pass's rows by lane and ticket, of one model or of a closed record."""
    out = {}
    for k, rec in records.items():
        rows: dict[tuple[str, int], dict[str, Any]] = {}
        for r in sorted(rec["rows"], key=lambda r: (r.get("reask", 0), r["position"])):
            if model is None or r.get("model") == model:
                rows.setdefault((lane_of(r), r["ticket"]), r)
        out[k] = rows
    return out


@dataclass(frozen=True)
class Unit:
    """One decision, with its label, the rules its ticket matches, and a model's
    answers on its ticket in each pass, in arms `q` and `r`."""
    id: str
    run: int
    ticket: int
    y: str
    hit: tuple[str, ...]
    queues: tuple[str, ...]
    q: tuple[str | None, str | None]
    r: tuple[str | None, str | None]


def units(design: Any, bp: dict[int, dict], lab: dict[str, dict[str, Any]],
          provider: str | None) -> list[Unit]:
    rs = qrules.rules()
    out = []
    for i, e in sorted(design.decisions.items()):
        hit = qrules.matching(e.prompt.case.as_dict(), rs)

        def pair(lane: str) -> tuple[str | None, str | None]:
            return tuple(answer(bp[k].get((lane, e.ticket)), "fm", provider) for k in PASSES)
        out.append(Unit(id=i, run=e.run, ticket=e.ticket, y=lab[i]["y"],
                        hit=tuple(r.id for r in hit), queues=tuple(r.queue for r in hit),
                        q=pair("q"), r=pair("r")))
    return out


def h(u: Unit, lane: str) -> F:
    return hits(getattr(u, lane), u.y)


def acc(us: Sequence[Unit], lane: str) -> F | None:
    return mean([h(u, lane) for u in us])


def both(u: Unit, *lanes: str) -> bool:
    return all(a is not None for lane in lanes for a in getattr(u, lane))


def fm_row(us: Sequence[Unit], lane: str, side: str, off: dict[str, Any] | None = None
           ) -> dict[str, Any]:
    """`PLAN_FIRST_MATCH.md`'s rule on one arm: the statistic over the decisions
    with both passes' answers valid, its error clustered by ticket, its runs,
    and its thin label. `side` is where the row holds: `>=` for `FA-b` and part
    (i), `<` for `FA-c` and part (ii), whose verdict is that rule's exchanged."""
    kept = [u for u in us if both(u, lane)]
    missing = len(us) - len(kept)
    out: dict[str, Any] = {"lane": lane, "level": plan.FM_LEVEL, "side": side,
                           "line": line_of(plan.FM_E_LINE), "decisions": len(us),
                           "missing": missing, "read": len(kept)}
    reasons = []
    if not us or F(missing, len(us)) > plan.FM_MISSING_SHARE:
        reasons.append("more than one in twenty of its decisions lack both passes' valid answers")
    if off is not None:
        out["off_arm"] = off
        if off["no_value"]:
            reasons.append("more than one in ten of its off arm's valid answers reasoned")
    v = acc(kept, lane)
    if v is None:
        reasons.append("no decision to read")
    else:
        out["value"] = exact(v, 2 * len(kept), "right")
        out["se"] = clustered_se([(u.ticket, h(u, lane)) for u in kept])
        out["per_run"] = {f"L3r{run}": exact(acc([u for u in kept if u.run == run], lane),
                                             2 * sum(1 for u in kept if u.run == run), "right")
                          for run in FS.runs_of(kept)}
    if reasons:
        return no_value(out, reasons)
    rest = {run: acc([u for u in kept if u.run != run], lane) for run in FS.runs_of(kept)}
    t = FS.thin(v, plan.FM_E_LINE, "ge", out["se"], rest)
    verdict = t["verdict"] if side == ">=" else EXCHANGE[t["verdict"]]
    out.update({"verdict": verdict, "holds": verdict == "holds", "thin": t["thin"],
                "thin_because": t["thin_because"]})
    return out


def fm_difference(us: Sequence[Unit]) -> dict[str, Any]:
    """`FM-d`'s difference, `acc_r − acc_q`, over the decisions with both arms'
    answers valid in both passes."""
    kept = [u for u in us if both(u, "q", "r")]
    d = mean([h(u, "r") - h(u, "q") for u in kept])
    return {"read": len(kept), "value": None if d is None else line_of(d),
            "acc_q": None if not kept else line_of(acc(kept, "q")),
            "acc_r": None if not kept else line_of(acc(kept, "r"))}


# ---------------------------------------------------------------------------
# The compile: FA-d, part (iii)
# ---------------------------------------------------------------------------

def compile_reading(payload: Any, halves: bool = True) -> dict[str, Any]:
    """An answer installed by `manual/compile.py`, and read on the space under
    rung 2's engine, as `manual/score.py`'s `score_ask` reads it. A CONFLICT or an
    IMPASSE is not right. `halves` reads the two halves and the corpus too, as
    `manual/sample.py`'s `cells` does."""
    raw, why = MC.rules_of(payload)
    if why:
        return {"why_invalid": why}
    inst = MC.install(raw, MI.space())
    c = m_cells(inst.engine) if halves else {"space": MI.over_space(inst.engine)}
    sp = c["space"]
    out = {"space": MI.exact(sp), "conflict": sp["conflict"], "impasse": sp["impasse"],
           "installed": inst.summary(), "rejected": inst.rejected,
           "recall": {q: {"right": sp["recall"][q]["right"], "of": sp["recall"][q]["of"]}
                      for q in ACTIONS},
           "macro_recall": MI.macro_recall(sp)}
    if halves:
        out.update({"outside": MI.exact(c["space_outside"]),
                    "keyword": MI.exact(c["space_keyword"]), "corpus": MI.exact(c["corpus"])})
    return out


def compile_asks(rows: Iterable[dict[str, Any]], provider: str | None,
                 model: str | None = None, halves: bool = True) -> list[dict[str, Any]]:
    """Every compile ask of one model, or of a closed record, read."""
    out = []
    for r in sorted(rows, key=lambda r: r["position"]):
        if model is not None and r.get("model") != model:
            continue
        ok = is_valid(r, "compile", provider)
        x = {"id": r.get("id"), "level": r["level"], "k": r.get("k"), "valid": ok,
             "served_by": r.get("served_by"), "failure": r.get("failure"),
             "reasoning": carries_reasoning(r)}
        if ok:
            x.update(compile_reading(r["payload"], halves))
        out.append(x)
    return out


def compile_row(asks: Sequence[dict[str, Any]], off: dict[str, Any] | None) -> dict[str, Any]:
    """`G-a`'s rule, `manual.score.single`: the median of the valid `C_3` asks'
    shares of the space, thin when one ask in its place would turn it."""
    values = [x["space"] for x in asks if x["valid"] and x["level"] == plan.COMPILE_LEVEL]
    out: dict[str, Any] = {"level": plan.COMPILE_LEVEL, "side": ">=",
                           "line": line_of(plan.G_A_LINE), "valid": len(values),
                           "values": [exact(v, plan.N_SPACE, "points") for v in values]}
    reasons = []
    s = MS.single(values, plan.G_A_LINE, plan.MIN_VALID_COMPILES)
    if s["verdict"] == NO_VALUE:
        reasons.append("fewer than three valid asks at level 3")
    if off is not None:
        out["off_arm"] = off
        if off["no_value"]:
            reasons.append("more than one in ten of its valid asks reasoned")
    if reasons:
        return no_value(out, reasons)
    out.update({"verdict": s["verdict"], "holds": s["verdict"] == "holds", "thin": s["thin"],
                "value": exact(s["statistic"], plan.N_SPACE, "points")})
    return out


# ---------------------------------------------------------------------------
# The reviewer: FA-e, part (iv)
# ---------------------------------------------------------------------------

def rv_answers(rows: Iterable[dict[str, Any]], provider: str | None,
               model: str | None = None) -> dict[int, str | None]:
    """At each ticket, the queue of the answer the reviewer reads: its first
    valid one in re-ask order, as `reviewer/reviewers.py` reads it, under
    `provider`; None where the ticket abstains."""
    out: dict[int, str | None] = {}
    for r in sorted(rows, key=lambda r: (r["reask"], r["position"])):
        if model is not None and r.get("model") != model:
            continue
        out.setdefault(r["ticket"], None)
        if out[r["ticket"]] is None:
            out[r["ticket"]] = answer(r, "rv", provider)
    return out


def configuration(run: NG.Run, table: ES.Table, pool: Any, point: dict[int, int],
                  answers: dict[int, str | None], where: str
                  ) -> tuple[Any, dict[str, Any], list[int]]:
    """A pass's chosen label arm on the arrivals' pool, replayed, and the
    configuration it builds after fifty answers, installed and read."""
    held, abstaining = RV.beliefs(run.b, pool, run.m.cell_of, answers, point)
    arm = RS.chosen(run, pool, plan.ROW_KIND, RV.reviewer(held), where)
    return arm, RS.reading_of(table, table(arm.aside[plan.ROW_BUDGET])), abstaining


def stage_run(tag: str) -> dict[str, Any]:
    """One L run, in a process of its own: both models' pass reviewers, every
    arm, each model's configuration and its leave-one-out."""
    t0 = time.time()
    run = NG.load(tag)
    tr = NG.truth_of(run)
    codes = tr.codes
    table = ES.Table(run, tr)
    pool = run.m.pools[plan.POOL]
    point = HANDED["points"]
    askable = RV.askable(pool)
    pool_points = sorted(pool.tickets)
    keep_i, guard_i = table(NB.EMPTY), table(NG.every_unit(run))
    out: dict[str, Any] = {
        "tag": tag,
        "material": {"units": [[u.name, u.queue, u.points] for u in run.m.units],
                     "cells": len(run.m.cells), "pool_tickets": len(pool_points),
                     "askable": len(askable), "points_by_queue": dict(zip(ACTIONS, tr.total))},
        "keep": RS.reading_of(table, keep_i), "guard": RS.reading_of(table, guard_i),
        "models": {},
    }
    for m in plan.KEYS:
        mo: dict[str, Any] = {"passes": {}}
        label: dict[int, Any] = {}
        for k in PASSES:
            p = PASS[k]
            held, abstaining = RV.beliefs(run.b, pool, run.m.cell_of, HANDED["answers"][m][k],
                                          point)
            rv, abst = RV.reviewer(held), set(abstaining)
            arms: dict[str, Any] = {}
            for kind in plan.LEVER_KINDS:
                where = f"{m} {p} {kind}"
                c = RS.chosen(run, pool, kind, rv, where)
                arms[kind] = {"chosen": ES.arm_row(run, table, codes, c),
                              "questions": RS.questions(run, c, codes, max(plan.BUDGETS)),
                              "drawn": [ES.arm_row(run, table, codes,
                                                   RS.drawn(run, pool, kind, rv, d, where))
                                        for d in range(plan.DRAWS)]}
                if kind == plan.ROW_KIND:
                    label[k] = c
            c = label[k]
            first = c.asked[:plan.ROW_BUDGET]
            i = RS.at(arms[plan.ROW_KIND]["chosen"], "configuration")
            built = run.b.build(NB.tally(first))
            if built.aside != c.aside[plan.ROW_BUDGET]:
                raise RuntimeError(f"{tag} {m} {p}: the configuration rebuilt at fifty differs")
            mo["passes"][p] = {
                "arms": arms,
                "model": RS.reading_of(table, i),
                "abstaining": {"pool": len(abstaining), "of": len(pool_points),
                               "in_fifty": sum(1 for x in first if x.ticket in abst),
                               "tickets": abstaining},
                "wrong_at_askable": RV.wrong_at(held, codes, askable),
                "accuracy": {"pool": RS.accuracy(held, codes, pool_points),
                             "askable": RS.accuracy(held, codes, askable),
                             "asked": RS.accuracy(held, codes, [x.ticket for x in first])},
                "against_keep": RS.against_keep(run, held, abst, codes, pool_points),
                "units": NSC.behind(run, built, first, True),
                "without_asked": NSC.without_asked(run, tr, built.aside, first, table.rows[i][1]),
                "oncall_recall": RS.recall(table, i, ONCALL),
            }
        mo["leave_one_out"] = RS.leave_one_out(run, table, label[1])
        out["models"][m] = mo
    out["configurations"] = table.rows
    out["installed"] = len(table.installed.seen)
    out["seconds"] = round(time.time() - t0, 1)
    return out


def summary_of(run_out: dict[str, Any], model: str) -> dict[str, Any]:
    """What `reviewer.score.run_row` reads of one run, for one model, as exact
    numbers."""
    mo = run_out["models"][model]
    return {"model": {PASS[k]: {"share": mo["passes"][PASS[k]]["model"]["share"],
                                "outside": mo["passes"][PASS[k]]["model"]["outside"]}
                      for k in PASSES},
            "leave_one_out": [{"share": x["share"], "outside": x["outside"]}
                              for x in mo["leave_one_out"]],
            "abstaining": {PASS[k]: {key: mo["passes"][PASS[k]]["abstaining"][key]
                                     for key in ("pool", "of", "in_fifty")} for k in PASSES}}


def reviewer_row(stats: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """`FA-e`'s rule for one model: `RV-a`'s statistic, lines and runs, through
    `reviewer.score`, with its band and refutation exchanged. A run with value
    lies at or below its line where `RV-a` would call it refuting."""
    per = {t: RS.run_row("RV-a", t, stats[t]) for t in plan.L_RUNS}
    v = RS.verdict_of("RV-a", per)
    out = dict(v)
    out["verdict"] = EXCHANGE.get(v["verdict"], v["verdict"])
    out["holds"] = None if v["holds"] is None else not v["holds"]
    out["side"] = plan.SIDES["FA-e"]
    out["exchanges"] = "RV-a"
    for p in out["per_run"].values():
        if not p["no_value"]:
            p["above_line"] = p.pop("holds")
    return out


# ---------------------------------------------------------------------------
# FA-f, part (v): sec
# ---------------------------------------------------------------------------

def exception_tickets(tickets: Sequence[int], cases: Sequence[Any]) -> list[int]:
    """The arriving tickets whose governing rule, by level 3's text, is `H03`:
    `reviewer/names.py`'s stratum `exception`."""
    rs = qrules.rules()
    return [t for t in tickets if qrules.matching(cases[t].as_dict(), rs)[0].id
            == plan.EXCEPTION_RULE]


def sec_of(answers: dict[int, str | None], tickets: Sequence[int]) -> dict[str, Any]:
    held = [t for t in tickets if answers.get(t) is not None]
    k = sum(1 for t in held if answers[t] == plan.SECURITY)
    return {"tickets": len(tickets), "answered": len(held), "security": k,
            "share": F(k, len(held)) if held else None}


def sec_row(p1: dict[str, Any], p2: dict[str, Any]) -> dict[str, Any]:
    """`FA-f`'s rule: `sec` against 1/2, thin within one standard error of it,
    `√(sec(1−sec)/n)`, or when pass 2's share lies on the other side; no value
    when more than one in ten of the tickets lack a valid pass-1 answer."""
    out: dict[str, Any] = {"side": ">=", "line": line_of(plan.HALF), "tickets": p1["tickets"],
                           "answered": p1["answered"],
                           "missing": p1["tickets"] - p1["answered"]}
    if p2["share"] is not None:
        out["pass2"] = exact(p2["share"], p2["answered"], "security")
    if not p1["tickets"] or F(out["missing"], p1["tickets"]) > plan.SEC_MISSING_SHARE:
        return no_value(out, ["more than one in ten of the exception's tickets lack a valid "
                              "pass-1 answer"])
    s = p1["share"]
    holds = s >= plan.HALF
    se = math.sqrt(float(s * (1 - s)) / p1["answered"])
    within = abs(float(s - plan.HALF)) <= se
    other = p2["share"] is not None and (p2["share"] >= plan.HALF) != holds
    out.update({"value": exact(s, p1["answered"], "security"), "se": se,
                "verdict": "holds" if holds else "refuted", "holds": holds,
                "thin": within or other,
                "thin_because": {"within_one_se": within, "pass2_other_side": other}})
    return out


# ---------------------------------------------------------------------------
# FA-a
# ---------------------------------------------------------------------------

def reference_row(parts: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """`FA-a`: refuted if a part with value lands on the other side;
    `unadjudicable` if a part has no value and none is on the other side; else
    holds. Thin when any part is thin by its own row's rule."""
    valued = {k: p for k, p in parts.items() if p["verdict"] != NO_VALUE}
    against = sorted(k for k, p in valued.items() if p["verdict"] == "refuted")
    out: dict[str, Any] = {"parts": {k: {"row": plan.PART_OF[k], "verdict": p["verdict"],
                                         "thin": p.get("thin")} for k, p in parts.items()},
                           "against": against}
    if against:
        out.update({"verdict": "refuted", "holds": False})
    elif len(valued) < len(parts):
        return no_value(out, [f"part ({k}) has no value" for k in parts if k not in valued])
    else:
        out.update({"verdict": "holds", "holds": True})
    out["thin"] = any(bool(p.get("thin")) for p in valued.values())
    return out


# ---------------------------------------------------------------------------
# FA-g: what reading the rows needs
# ---------------------------------------------------------------------------

def classes(us: Sequence[Unit], lane: str) -> dict[str, int]:
    """Every valid answer at the decisions, both passes, by `PLAN_QUEUE_ALONE.md`
    §5.6's class of its queue and whether it is right."""
    out: Counter = Counter()
    for u in us:
        for a in getattr(u, lane):
            if a is not None:
                out[f"{FS.klass(a, u)}|{'right' if a == u.y else 'wrong'}"] += 1
    return dict(sorted(out.items()))


def where_errors_go(design: Any, us: Sequence[Unit], lane: str) -> dict[str, Any]:
    """`first_match.score.where_errors_go` for one lane: the arm's order errors
    by where they go, with `PLAN_QUEUE_ALONE.md`'s reading called
    (`queue_alone/orders.py`)."""
    rs = qrules.rules()
    triples = [(a, design.decisions[u.id].prompt.case.as_dict(), u.y)
               for u in us for a in getattr(u, lane) if a is not None]
    return {**qorders.arm_reading(triples, rs),
            "second_matching_rule": sum(
                1 for u in us for a in getattr(u, lane)
                if a is not None and FS.klass(a, u) == "order" and len(u.queues) > 1
                and a == u.queues[1]),
            "specificity": qorders.specificity(triples, rs)}


def by_governing(us: Sequence[Unit], lane: str) -> dict[str, dict[str, int]]:
    """`first_match.score.by_governing` for one lane: the answers and the right
    ones by the rule that governs the ticket."""
    out: dict[str, Counter] = {}
    for u in us:
        c = out.setdefault(str(u.hit[0] if u.hit else None), Counter())
        c["decisions"] += 1
        c["answers"] += sum(1 for a in getattr(u, lane) if a is not None)
        c["right"] += sum(1 for a in getattr(u, lane) if a is not None and a == u.y)
    return {g: dict(c) for g, c in sorted(out.items())}


def by_ticket(us: Sequence[Unit], lane: str) -> dict[str, list[int]]:
    """At each ticket, the right answers of both passes over its decisions."""
    out: dict[int, list[int]] = {}
    for u in us:
        x = out.setdefault(u.ticket, [0, 0])
        x[0] += sum(1 for a in getattr(u, lane) if a is not None and a == u.y)
        x[1] += 2
    return {str(t): v for t, v in sorted(out.items())}


def agree(a: dict[Any, str | None], b: dict[Any, str | None]) -> dict[str, int]:
    """Over the keys both hold a valid answer at, how many answers agree."""
    common = [k for k in a if a[k] is not None and b.get(k) is not None]
    return {"both": len(common), "agree": sum(1 for k in common if a[k] == b[k])}


def fm_answers(bp: dict[int, dict], lane: str, pass_: int, provider: str | None
               ) -> dict[int, str | None]:
    return {t: answer(r, "fm", provider) for (ln, t), r in bp[pass_].items() if ln == lane}


def strata(answers: dict[int, str | None], cases: Sequence[Any]) -> dict[str, Any]:
    """A pass's read answers by `reviewer/names.py`'s strata: the queues named in
    each, and how many name the stratum's queue by the policy's rules."""
    rs = qrules.rules()
    out: dict[str, Counter] = {s: Counter() for s in RN.ALL_STRATA}
    for t, q in answers.items():
        gov = qrules.matching(cases[t].as_dict(), rs)[0].id
        out[RN.STRATUM_OF.get(gov, RN.REST)][q or "abstains"] += 1
    return {s: {"named": dict(sorted(c.items())), "tickets": sum(c.values()),
                "its_queue": RN.STRATUM_QUEUES.get(s),
                "naming_its_queue": c.get(RN.STRATUM_QUEUES.get(s), 0)
                if s in RN.STRATUM_QUEUES else None}
            for s, c in out.items()}


def calls(rec: dict[str, Any]) -> dict[str, Any]:
    """One session's asks, by model: validity, failures, re-asks, the provider
    that served each answer, the finish reasons, the tokens and the pace. The
    bill is read by generation id, outside the record."""
    out = {}
    for m in plan.KEYS:
        rows = [r for r in rec["rows"] if r["model"] == m]
        attempts = [a for r in rows for a in r.get("call_attempts") or []]
        reached = [a for a in attempts if a.get("error") != plan.RATE_LIMITED]
        by_lane = {}
        for lane in sorted({r["lane"] for r in rows}):
            mine = [a for r in rows if r["lane"] == lane for a in r.get("call_attempts") or []
                    if a.get("error") != plan.RATE_LIMITED]
            rt = [a.get("reasoning_tokens") or 0 for a in mine]
            by_lane[lane] = {"attempts": len(mine),
                             "reasoned": sum(1 for x in rt if x > 0),
                             "reasoning_tokens": sum(rt),
                             "median_reasoning_tokens": statistics.median(rt) if rt else None,
                             "finish": dict(Counter(str(a.get("finish_reason")) for a in mine))}
        secs = [r["seconds"] for r in rows]
        out[m] = {"asks": len(rows), "valid": sum(1 for r in rows if r.get("valid")),
                  "failed": sum(1 for r in rows if r.get("failure")),
                  "reasked": sum(1 for r in rows if r.get("reask")),
                  "abstaining": len(rec.get("abstaining", {}).get(m, [])),
                  "served_by": dict(Counter(str(r.get("served_by")) for r in rows)),
                  "attempts": len(attempts),
                  "refused_for_the_rate": len(attempts) - len(reached),
                  "providers": dict(Counter(str(a.get("provider")) for a in reached)),
                  "prompt_tokens": sum(a.get("prompt_tokens") or 0 for a in reached),
                  "completion_tokens": sum(a.get("completion_tokens") or 0 for a in reached),
                  "by_lane": by_lane,
                  "seconds": {"sum": round(sum(secs), 1),
                              "median": statistics.median(secs) if secs else None}}
    return {"workers": rec.get("workers"), "started_at": rec.get("started_at"),
            "first_kept": rec.get("first_kept"), "resumed_at": rec.get("resumed_at"),
            "finished_at": rec.get("finished_at"), "by_model": out}


def hour(stamp: str) -> datetime:
    return datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def span(recs: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """§5: the sessions' span, from the first answer any of them kept to the
    last's end, in UTC, and whether it runs past two days."""
    first = min((r.get("first_kept") or r["started_at"] for r in recs.values()), key=hour)
    last = max((r["finished_at"] for r in recs.values()), key=hour)
    days = (hour(last) - hour(first)).total_seconds() / 86400
    return {"first": first, "last": last, "clock": "UTC", "days": round(days, 3),
            "more_than_two_days": days > 2}


# ---------------------------------------------------------------------------
# The sessions, read and checked
# ---------------------------------------------------------------------------

def session_problems(rec: dict[str, Any], session: str, design: population.Design,
                     sha: str) -> list[str]:
    from . import ask as asker       # imported here: the asker imports the gates

    problems = []
    wrong = asker.under_protocol(rec)
    if wrong:
        problems.append(f"not under this protocol: {sorted(wrong)}")
    if rec.get("session") != session:
        problems.append(f"the record of {rec.get('session')}, not {session}")
    if rec.get("sample_sha256") != sha:
        problems.append("written behind another Stage A record")
    rows = rec.get("rows", [])
    if sorted(r["id"] for r in rows if r["reask"] == 0) != sorted(design.sessions[session]):
        problems.append("its first asks are not the session's")
    for r in rows:
        a = design.asks.get(f"{r.get('model')}/{r.get('prompt')}")
        if (a is None or r.get("ticket") != a.ticket or r.get("lane") != a.lane
                or r.get("digest") != design.digests[a.id]):
            problems.append(f"{r.get('id')}: not the design's ask")
            break
        if not 0 <= r["reask"] <= plan.MAX_REASKS or (r["reask"] and r["lane"] != "rv"):
            problems.append(f"{r['id']}: re-ask {r['reask']}")
            break
        if r.get("valid") != plan.valid(a.kind, plan.provider_name(a.model), r.get("failure"),
                                        r.get("payload"), r.get("served_by")):
            problems.append(f"{r['id']}: its flag is not §0's validity")
            break
    for m in plan.KEYS:
        mine = [r for r in rows if r.get("model") == m and r.get("lane") == "rv"]
        read = {r["ticket"]: r["payload"]["action"] for r in mine if r.get("read")}
        want = {t: q for t, q in rv_answers(mine, plan.provider_name(m)).items() if q is not None}
        if read != want:
            problems.append(f"{m}: the answers it marks read are not the ones the reviewer reads")
    return problems


def read_sessions(design: population.Design) -> dict[str, dict[str, Any]]:
    """Each session's record, under this protocol, holding its session's asks at
    the design's digests, written behind Stage A's record as it stands."""
    from . import ask as asker

    sha = asker.sample_sha256()
    out = {}
    for s in plan.SESSIONS:
        path = plan.ask_path(s)
        if not path.exists():
            sys.exit(f"\nREFUSED: no record of {s} at {path}.\n")
        rec = json.loads(path.read_text())
        problems = session_problems(rec, s, design, sha)
        if problems:
            sys.exit(f"\nREFUSED: {path} — {problems[:3]}. Nothing was written.\n")
        out[s] = rec
    return out


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def closed_records() -> dict[str, Any]:
    """The three asks' closed records, which `FA-g` reads beside the sessions."""
    from first_match import plan as FP
    from manual import plan as MP
    from reviewer import plan as RP

    return {"first_match": {k: json.loads(FP.ask_path(f"pass{k}").read_text()) for k in PASSES},
            "compile": json.loads(MP.compile_path("session").read_text()),
            "reviewer": {k: json.loads(RP.ask_path(f"pass{k}").read_text()) for k in PASSES}}


def first_match_part(design: population.Design, recs: dict[str, dict], closed: dict[str, Any]
                     ) -> tuple[dict[str, Any], dict[str, Any]]:
    """Each model's first-match rows and readings."""
    lab = AS.labels()
    sessions = {k: recs[FM_SESSIONS[k]] for k in PASSES}
    from first_match import plan as FP
    closed_bp = by_pass(closed["first_match"])
    rows, readings = {}, {}
    for m in plan.KEYS:
        provider = plan.provider_name(m)
        bp = by_pass(sessions, m)
        us = units(design, bp, lab, provider)
        mine = [r for k in PASSES for r in sessions[k]["rows"] if r["model"] == m]
        off_q = off_rule([r for r in mine if r["lane"] == "q"], "fm", provider)
        rows[m] = {"r": fm_row(us, "r", ">="), "q": fm_row(us, "q", "<", off_q)}
        readings[m] = {
            "acc": {lane: rows[m][lane] for lane in plan.FM_ARMS},
            "fm_d": fm_difference(us),
            "classes": {lane: classes(us, lane) for lane in plan.FM_ARMS},
            "where_errors_go": {lane: where_errors_go(design, us, lane) for lane in plan.FM_ARMS},
            "by_governing": {lane: by_governing(us, lane) for lane in plan.FM_ARMS},
            "by_ticket": {lane: by_ticket(us, lane) for lane in plan.FM_ARMS},
            "off_reasoning": {lane: off_rule([r for r in mine if r["lane"] == lane], "fm",
                                             provider) for lane in plan.FM_ARMS},
            "between_passes": {lane: agree(fm_answers(bp, lane, 1, provider),
                                           fm_answers(bp, lane, 2, provider))
                               for lane in plan.FM_ARMS},
            "with_the_records": {lane: {PASS[k]: agree(fm_answers(bp, lane, k, provider),
                                                       fm_answers(closed_bp, lane, k,
                                                                  FP.PROVIDER_NAME))
                                        for k in PASSES} for lane in plan.FM_ARMS},
        }
    bps = {m: by_pass(sessions, m) for m in plan.KEYS}
    between = {lane: {PASS[k]: agree(*(fm_answers(bps[m], lane, k, plan.provider_name(m))
                                       for m in plan.KEYS)) for k in PASSES}
               for lane in plan.FM_ARMS}
    return rows, {"by_model": readings, "between_models": between}


def compile_part(recs: dict[str, dict], closed: dict[str, Any]
                 ) -> tuple[dict[str, Any], dict[str, Any]]:
    rows, readings = {}, {}
    for m in plan.KEYS:
        provider = plan.provider_name(m)
        mine = [r for r in recs["compile"]["rows"] if r["model"] == m]
        asks = compile_asks(mine, provider)
        off = off_rule([r for r in mine if r["level"] == plan.COMPILE_LEVEL], "compile", provider)
        rows[m] = compile_row(asks, off)
        readings[m] = {"asks": asks,
                       "off_reasoning": {lv: off_rule([r for r in mine if r["level"] == lv],
                                                      "compile", provider)
                                         for lv in plan.COMPILE_LEVELS}}
    record = compile_asks(closed["compile"]["rows"], None)
    return rows, {"by_model": readings, "the_record": record}


def reviewer_answers(recs: dict[str, dict]) -> dict[str, dict[int, dict[int, str | None]]]:
    return {m: {k: rv_answers(recs[RV_SESSIONS[k]]["rows"], plan.provider_name(m), m)
                for k in PASSES} for m in plan.KEYS}


def reviewer_readings(answers: dict[str, dict[int, dict]], closed: dict[str, Any],
                      cases: Sequence[Any]) -> dict[str, Any]:
    from reviewer import plan as RP

    record = {k: rv_answers(closed["reviewer"][k]["rows"], RP.PROVIDER_NAME) for k in PASSES}
    return {
        "between_passes": {m: agree(answers[m][1], answers[m][2]) for m in plan.KEYS},
        "between_models": {PASS[k]: agree(*(answers[m][k] for m in plan.KEYS)) for k in PASSES},
        "with_the_records": {m: {PASS[k]: agree(answers[m][k], record[k]) for k in PASSES}
                             for m in plan.KEYS},
        "strata": {m: {PASS[k]: strata(answers[m][k], cases) for k in PASSES}
                   for m in plan.KEYS},
    }


def score(design: population.Design, recs: dict[str, dict], runs: dict[str, dict],
          answers: dict[str, dict], closed: dict[str, Any]) -> dict[str, Any]:
    """The six rows and `FA-g`, from what the sessions and the runs gave."""
    cases = population.rv_pop.corpus()
    fm_rows, fm_read = first_match_part(design, recs, closed)
    c_rows, c_read = compile_part(recs, closed)
    stats = {m: {t: summary_of(runs[t], m) for t in plan.L_RUNS} for m in plan.KEYS}
    rv_rows = {m: reviewer_row(stats[m]) for m in plan.KEYS}
    exc = exception_tickets(design.rv.tickets, cases)
    sec = {m: {k: sec_of(answers[m][k], exc) for k in PASSES} for m in plan.KEYS}
    sec_rows = {m: sec_row(sec[m][1], sec[m][2]) for m in plan.KEYS}

    ref = plan.REFERENCE
    parts = {"i": fm_rows[ref]["r"], "ii": fm_rows[ref]["q"], "iii": c_rows[ref],
             "iv": rv_rows[ref], "v": sec_rows[ref]}
    fam = plan.FAMILY
    rows = {"FA-a": reference_row(parts), "FA-b": fm_rows[fam]["r"], "FA-c": fm_rows[fam]["q"],
            "FA-d": c_rows[fam], "FA-e": rv_rows[fam], "FA-f": sec_rows[fam],
            "FA-g": {"adjudicates": False,
                     "what": "reported: every arm of every ask, both models and passes, in "
                             "`FA-g` and `runs`"}}
    for row, r in rows.items():
        if row in plan.SIDES:
            r["model"] = fam
    rows["FA-a"]["model"] = ref
    rows["FA-a"]["values"] = parts
    return {"rows": rows,
            "FA-g": {"first_match": fm_read, "compile": c_read,
                     "reviewer": {"rows_for_the_reference": rv_rows[ref],
                                  "sec": sec, "exception_tickets": exc,
                                  **reviewer_readings(answers, closed, cases)},
                     "calls": {s: calls(recs[s]) for s in plan.SESSIONS},
                     "span": span({s: recs[s] for s in plan.SESSIONS if s != "smoke"})}}


def jsonable(x: Any) -> Any:
    return RS.jsonable(x)


def main(argv: list[str] | None = None) -> int:
    from . import ask as asker
    from . import gates

    ap = argparse.ArgumentParser(description="Stage C of PLAN_FAMILY.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run FA-g1 to FA-g3 and stop; writes nothing")
    ap.add_argument("--processes", type=int, default=len(plan.L_RUNS),
                    help="the runs scored side by side, each in a process of its own")
    args = ap.parse_args(argv)

    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("family/score.py writes Stage C")
    t0 = time.time()
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    design = checks.design
    ok, why = asker.sample_matches(design)
    if not ok:
        sys.exit(f"\nREFUSED: {why}. Nothing was written.\n")
    recs = read_sessions(design)
    closed = closed_records()
    answers = reviewer_answers(recs)
    HANDED.update({"answers": answers, "points": gates.ticket_points(MI.space())})
    if args.processes > 1:
        with get_context("fork").Pool(min(args.processes, len(plan.L_RUNS))) as pool:
            runs = dict(zip(plan.L_RUNS, pool.map(stage_run, plan.L_RUNS)))
    else:
        runs = {t: stage_run(t) for t in plan.L_RUNS}
    out = score(design, recs, runs, answers, closed)
    record = {
        "_env": environment(order_seed=plan.ORDER_SEED),
        "what": "PLAN_FAMILY.md, Stage C: FA-a to FA-f adjudicated, FA-g reported",
        "plan": str(plan.PLAN), "stage": "C", "gate": gate,
        "provenance": "PRE-REGISTERED: §0 was signed before any figure here existed",
        "surface": {"first_match": "the 320 decisions at level 3",
                    "compile": f"the exhaustive space, {plan.N_SPACE} points",
                    "reviewer": f"the exhaustive space, {plan.N_SPACE} points, and its halves",
                    "sec": "the exception's arriving tickets"},
        "models": dict(plan.MODELS), "pins": plan.PINS,
        "lines": {"FA-b": line_of(plan.FM_E_LINE), "FA-c": line_of(plan.FM_E_LINE),
                  "FA-d": line_of(plan.G_A_LINE),
                  "FA-e": {t: line_of(v) for t, v in plan.NE_A_LINE.items()},
                  "FA-f": line_of(plan.HALF)},
        "columns": ES.COLUMNS,
        "gates": checks.summary(),
        **out,
        "runs": runs,
        "seconds": round(time.time() - t0, 1),
    }
    plan.score_path().parent.mkdir(parents=True, exist_ok=True)
    plan.score_path().write_text(dumps(jsonable(record)) + "\n")
    for row, v in out["rows"].items():
        if row != "FA-g":
            print(f"  {row}: {v['verdict']}" + (", thin" if v.get("thin") else ""))
    print(f"\n-> {plan.score_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
