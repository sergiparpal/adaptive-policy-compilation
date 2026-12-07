"""
`ER-g1` to `ER-g4` of `PLAN_ERRING.md` §7: the blocking checks, all free. They
run before any record of the plan is written, and **any failure stops the plan
before a figure exists**. They were written and run before the signature, so
that a failure would become a fix to the draft rather than a signed amendment.

  ER-g1  `PLAN_NESTED.md`'s lever is the one measured. The suite is green.
         `NE-g1` passes, called from `nested/gates.py`, and the records hold
         `PLAN_NESTED.md`'s §4. At rate 0, under every shape, the arms
         reproduce `results_nested/score.json` on the arrivals' pool: the
         chosen arm and the 25 draws of each kind set aside the same units at
         every budget, with the same shares, and the chosen arm asks the same
         questions and gets the same answers. The lines are `nested/plan.py`'s.
         The units of §1's table carry §1's decisions, weights and answers in
         that record, and §1's counts of the units one answer decides
         recompute.
  ER-g2  The reviewers err as §3 says, and the arms read no truth. Every draw
         is a whole number of 2**-53, and the draws are equal drawn twice and
         under three `PYTHONHASHSEED` values. Handed stand-in codes, a seeded
         string of queues that reads no truth, every reviewer at every rate and
         in every shape, under each run's leans:
         - holds the codes at rate 0;
         - errs exactly where its coin's twentieth is below the rate's, and,
           toward a lean, where the lean decides a queue other than the code;
         - names the lean's decision there, and at random never the code;
         - errs at random on a share of the space within 0.01 of its rate;
         - errs at a rate only where it errs at every higher rate, naming the
           same queue.
         `noise.py` names no truth, in a name or a string literal. Given the
         same reviewer, the chosen arm asks the same questions twice, each time
         with a fresh builder.
  ER-g3  Every configuration installs, and the builder decides as the engine.
         Under two stand-in truths, keep's decisions and the guard's, reviewers
         0 to 4 err at every rate and in every shape. Every configuration their
         chosen arms build, at every budget, installs into a fresh rung 2
         engine with every edge accepted, and the engine decides every point as
         the builder does. Every reach the builder met lies inside its unit's
         extension.
  ER-g4  The signature (`erring/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**What a dry run prints is pass or fail, figures already published, and the
counts of §1, which read no truth**, with how long the stand-ins' arms took. The
truth enters only through `nested/gates.py`'s `truth_of`, called by `check_run`
and handed to `NE-g1` and to `reproduce`, which answers the arms at rate 0. Both
reproduce published figures. No reviewer who errs is handed the truth here, and
no configuration's share under one is read.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from multiprocessing import get_context
from pathlib import Path
from typing import Any, Sequence

from harness.domain import ACTIONS
from nested import build as NB
from nested import gates as NG
from nested import material as NM
from nested import plan as NP
from nested import select as NS
from reuse.gates import run_suite

from . import noise, plan

RATE_ZERO = plan.RATES[0]
CHECKED = (noise,)
HASH_SEEDS = ("0", "1", "2")
STAND_IN_SEED = plan.REVIEWER_SEED - 1   # ER-g2's stand-in codes: a seeded string of queues


@dataclass
class Checks:
    eg1: dict
    eg2: dict
    eg3: dict
    eg4: dict
    counts: dict

    @property
    def blocking_pass(self) -> bool:
        return self.eg1["passes"] and self.eg2["passes"] and self.eg3["passes"]


# ---------------------------------------------------------------------------
# Masks over the space, one byte a point, read as integers
# ---------------------------------------------------------------------------

_ONE = bytes([0] + [1] * 255)
_DECIDED = bytes([1] * NM.NONE + [0] * (256 - NM.NONE))


def as_int(b: bytes) -> int:
    return int.from_bytes(b, "big")


def differ(a: bytes, b: bytes) -> int:
    """The points where two strings of codes differ: one byte 1 each."""
    if len(a) != len(b):
        raise ValueError("two strings of codes of different lengths")
    x = (as_int(a) ^ as_int(b)).to_bytes(len(a), "big")
    return as_int(x.translate(_ONE))


def below(twentieth: bytes, a: int) -> int:
    """The points whose coin's twentieth is below `a`."""
    return as_int(twentieth.translate(bytes(1 if v < a else 0 for v in range(256))))


def decided(codes: bytes) -> int:
    """The points where a configuration decides a queue."""
    return as_int(codes.translate(_DECIDED))


# ---------------------------------------------------------------------------
# The leans and the stand-ins, which read no truth
# ---------------------------------------------------------------------------

def lean_codes(run: NG.Run) -> dict[str, bytes]:
    """Each lean's decision at every point: the guard's, every unit set aside,
    and keep's, none."""
    return {"guard": NG.point_codes(run, run.b.decisions(NG.every_unit(run))),
            "keep": NG.point_codes(run, run.b.decisions(NB.EMPTY))}


def stand_in_codes(n: int = plan.N_SPACE) -> bytes:
    """ER-g2's stand-in codes: a seeded string of queues, one a point."""
    import random
    return bytes(random.Random(STAND_IN_SEED).choices(range(len(ACTIONS)), k=n))


def stand_in_truth(leans: dict[str, bytes], name: str) -> bytes:
    """ER-g3's stand-in truth: a lean's decision at every point where it decides
    a queue, and ER-g2's seeded stand-in codes where no rule of the base matches."""
    own = leans[name]
    return bytes(s if c == NM.NONE else c for c, s in zip(own, stand_in_codes(len(own))))


def all_draws() -> list[noise.Draws]:
    return [noise.draws(r) for r in range(plan.REVIEWERS)]


def draws_digest(ds: Sequence[noise.Draws] | None = None) -> str:
    h = hashlib.sha256()
    for d in ds if ds is not None else all_draws():
        h.update(d.twentieth)
        h.update(d.seventh)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# ER-g1: PLAN_NESTED.md's lever, at rate 0, and §1's material
# ---------------------------------------------------------------------------

def nested_record() -> dict[str, Any]:
    return json.loads(NP.SCORE_PATH.read_text())


def same_arm(run: NG.Run, tr: NG.Truth, arm: NS.Arm, want: dict[str, Any],
             is_chosen: bool) -> list[str]:
    """An arm against `results_nested/score.json`'s: the same questions and
    answers for a chosen arm, the same units set aside and the same share at
    every budget."""
    problems = []
    if is_chosen:
        got = [[a.ticket, a.cell, run.m.units[u].name, a.about, a.answer]
               for a, u in zip(arm.asked, arm.picks)]
        if got != want["questions"]:
            problems.append("its questions or answers are not the record's")
        if arm.stopped != want["stopped"]:
            problems.append(f"it stopped at {arm.stopped}, not {want['stopped']}")
    for k in plan.BUDGETS:
        w = want["budgets"][str(k)]
        names = sorted(run.m.units[u].name for u in arm.aside[k])
        if names != sorted(x["unit"] for x in w["units"]["set_aside"]):
            problems.append(f"at {k} it sets aside other units")
        if NG.reading(run, tr, arm.aside[k])["share"] != w["share"]:
            problems.append(f"at {k} it decides another share")
    return problems


def reproduce(run: NG.Run, tr: NG.Truth, rec: dict[str, Any], d0: noise.Draws,
              leans: dict[str, bytes]) -> dict[str, Any]:
    """Every shape's reviewer at rate 0 is PLAN_NESTED.md's: its chosen arms
    and its draws on the arrivals' pool reproduce the published record."""
    problems: list[str] = []
    pool = run.m.pools[plan.POOL]
    arms = 0
    for kind in plan.KINDS:
        key = f"{plan.POOL}|{kind}"
        want = rec["arms"][key]
        for shape in plan.SHAPES:
            rv = noise.reviewer(noise.held(shape, RATE_ZERO, d0, tr.codes, leans.get(shape)))
            arm = NS.chosen(run.b, pool, kind, rv)
            arms += 1
            problems += [f"{key} under {shape}: {p}"
                         for p in same_arm(run, tr, arm, want["chosen"], True)]
        rv = noise.reviewer(noise.held("random", RATE_ZERO, d0, tr.codes))
        for d in range(plan.DRAWS):
            arm = NS.drawn(run.b, pool, kind, rv, d)
            arms += 1
            problems += [f"{key} draw {d}: {p}"
                         for p in same_arm(run, tr, arm, want["drawn"][d], False)]
    return {"arms": arms, "problems": problems}


def units_table(run: NG.Run, rec: dict[str, Any]) -> dict[str, Any]:
    """§1's units as `results_nested/score.json`'s chosen label arm holds them
    after 50 answers: its decision, its answered cells' weights and the queues
    answered."""
    units = rec["arms"][f"{plan.POOL}|label"]["chosen"]["budgets"][str(plan.ROW_BUDGET)]["units"]
    out = {}
    for name in plan.UNITS_TABLE[run.tag]:
        row, decision = None, None
        for side, said in (("set_aside", "set aside"), ("kept_on_answers", "kept")):
            for x in units[side]:
                if x["unit"] == name:
                    row, decision = x, said
        if row is None:
            out[name] = None
            continue
        weights = sorted((run.m.cells[run.m.cell_of[t]].weight for t, _, _ in row["answers"]),
                         reverse=True)
        out[name] = (decision, tuple(weights), tuple(sorted(a for _, _, a in row["answers"])))
    return out


def askable_weights(run: NG.Run, u: int) -> tuple[tuple[int, ...], int, list[int]]:
    """A unit's reach under keep, its points, and the weights of the reach's
    cells that hold a ticket of the arrivals' pool, heaviest first."""
    reach, points = run.b.reach(NB.EMPTY, u)
    pool = run.m.pools[plan.POOL]
    w = sorted((run.m.cells[c].weight for c in reach if c in pool.ticket_of), reverse=True)
    return reach, points, w


def one_cell_units(run: NG.Run) -> frozenset[int]:
    """The units one answer decides: the heaviest askable cell of the reach
    outweighs the rest of them together."""
    out = set()
    for u in range(len(run.m.units)):
        _, _, w = askable_weights(run, u)
        if w and w[0] > sum(w[1:]):
            out.add(u)
    return frozenset(out)


def one_cell(run: NG.Run) -> dict[str, Any]:
    """The units whose reach under keep holds a cell of the arrivals' pool, and
    those whose heaviest such cell outweighs the rest: read without the truth."""
    kw = NG.cell_keyword(run)
    one = one_cell_units(run)
    askable = [0, 0]
    counted = [0, 0]
    keyword: dict[str, int] = {}
    for u in range(len(run.m.units)):
        reach, points, w = askable_weights(run, u)
        if not w:
            continue
        askable[0] += 1
        askable[1] += points
        if u in one:
            counted[0] += 1
            counted[1] += points
            if any(kw[c] for c in reach):
                keyword[run.m.units[u].name] = points
    return {"askable": askable, "one_cell": counted, "keyword": keyword}


def lines_are_nested() -> list[str]:
    problems = []
    if plan.LINES["NE-a"] is not NP.NE_A_LINE or plan.LINES["NE-d"] is not NP.NE_D_LINE:
        problems.append("§0's lines are not nested/plan.py's")
    for row, (shape, kind, line) in plan.ROWS.items():
        if shape not in plan.SHAPES or kind not in plan.KINDS or line not in plan.LINES:
            problems.append(f"{row} reads no shape, kind or line of the plan")
    return problems


# ---------------------------------------------------------------------------
# ER-g2: the reviewers, handed stand-in codes
# ---------------------------------------------------------------------------

def check_reviewers(codes: bytes, leans: dict[str, bytes],
                    ds: Sequence[noise.Draws]) -> list[str]:
    """§3's reviewers, every one at every rate and in every shape."""
    problems: list[str] = []
    n = len(codes)
    lean_off = {s: differ(lean, codes) & decided(lean) for s, lean in leans.items()}
    for d in ds:
        r = d.reviewer
        if not d.whole:
            problems.append(f"reviewer {r}: a draw is not a whole number of 2**-53")
        for shape in plan.SHAPES:
            lean = leans.get(shape)
            last_err, last_held = None, None
            for p in plan.RATES:
                h = noise.held(shape, p, d, codes, lean)
                err = differ(h, codes)
                coin = below(d.twentieth, noise.twentieths(p))
                want = coin if shape == "random" else coin & lean_off[shape]
                where = f"reviewer {r}, {shape} at {p}"
                if not p and h != codes:
                    problems.append(f"{where}: does not hold the codes")
                if err != want:
                    problems.append(f"{where}: errs elsewhere than §3 says")
                if shape != "random" and differ(h, lean) & err:
                    problems.append(f"{where}: names other than the lean's decision")
                if shape == "random" and abs(F(err.bit_count(), n) - p) > plan.TOLERANCE:
                    problems.append(f"{where}: errs on {err.bit_count()} of {n} points")
                if last_err is not None:
                    if last_err & ~err:
                        problems.append(f"{where}: a lower rate's error is not among its errors")
                    if differ(h, last_held) & last_err:
                        problems.append(f"{where}: names another queue than at a lower rate")
                last_err, last_held = err, h
    return problems


def hash_seed_digests() -> dict[str, str]:
    """The draws' digest under each of three PYTHONHASHSEED values."""
    out = {}
    for seed in HASH_SEEDS:
        env = dict(os.environ, PYTHONHASHSEED=seed)
        p = subprocess.run([sys.executable, "-c",
                            "from erring import gates; print(gates.draws_digest())"],
                           capture_output=True, text=True, env=env)
        out[seed] = p.stdout.strip() if p.returncode == 0 else f"failed: {p.stderr[-200:]}"
    return out


def twice(run: NG.Run, codes: bytes, d: noise.Draws) -> list[str]:
    """Given the same reviewer, the chosen arm asks the same questions twice,
    each time with a fresh builder."""
    problems = []
    pool = run.m.pools[plan.POOL]
    rv = noise.reviewer(noise.held("random", plan.ROW_RATE, d, codes))
    for kind in plan.KINDS:
        a = NS.chosen(NB.Builder(run.m), pool, kind, rv)
        b = NS.chosen(NB.Builder(run.m), pool, kind, rv)
        if a.asked != b.asked or a.aside != b.aside:
            problems.append(f"{kind}: the chosen arm asked or built otherwise the second time")
        bad = NS.replay(run.b, pool, a, True)
        if bad:
            problems.append(f"{kind}: {bad[:3]}")
    return problems


# ---------------------------------------------------------------------------
# ER-g3: every configuration installs, under the stand-in truths
# ---------------------------------------------------------------------------

def gate_eg3_run(run: NG.Run, leans: dict[str, bytes], ds: Sequence[noise.Draws]
                 ) -> dict[str, Any]:
    problems: list[str] = []
    pool = run.m.pools[plan.POOL]
    configs = {NB.EMPTY, NG.every_unit(run)}
    arms = 0
    stopped = Counter()
    t0 = time.time()
    for name in plan.STAND_INS:
        codes = stand_in_truth(leans, name)
        for shape in plan.SHAPES:
            for p in plan.RATES[1:]:
                for r in range(plan.STAND_IN_REVIEWERS):
                    rv = noise.reviewer(noise.held(shape, p, ds[r], codes, leans.get(shape)))
                    for kind in plan.KINDS:
                        arm = NS.chosen(run.b, pool, kind, rv)
                        arms += 1
                        stopped[arm.stopped is not None] += 1
                        for k in plan.BUDGETS:
                            configs.add(arm.aside[k])
                            problems += NG.reaches_inside(run, run.b.build(NB.tally(arm.asked[:k])))
    arm_seconds = time.time() - t0
    t1 = time.time()
    for S_ in sorted(configs, key=lambda s: (len(s), sorted(s))):
        for p in NG.installs(run, S_):
            problems.append(f"{len(S_)} units set aside: {p}")
    return {"arms": arms, "stopped_short": stopped[True], "configurations": len(configs),
            "seconds": {"arms": round(arm_seconds, 1), "installs": round(time.time() - t1, 1)},
            "problems": sorted(set(problems)), "passes": not problems}


# ---------------------------------------------------------------------------
# Every run, and the report
# ---------------------------------------------------------------------------

def check_run(tag: str) -> dict[str, Any]:
    t0 = time.time()
    run = NG.load(tag)
    tr = NG.truth_of(run)
    recs = NG.records()
    best = NG.load(tag, ranking=NG.best_ranking(recs, tag)[0])
    btr = NG.truth_of(best)
    ng1 = NG.gate_ng1_run(run, tr, recs, best, btr)
    rec = nested_record()["runs"][tag]
    ds = all_draws()
    leans = lean_codes(run)
    rep = reproduce(run, tr, rec, ds[0], leans)
    table = units_table(run, rec)
    counted = one_cell(run)
    p1 = [f"NE-g1: {p}" for p in ng1["problems"]]
    p1 += [f"rate 0: {p}" for p in rep["problems"]]
    want = plan.UNITS_TABLE[tag]
    p1 += [f"§1's {u}: the record holds {table[u]}, not {want[u]}"
           for u in want if table[u] != want[u]]
    if counted != plan.ONE_CELL[tag]:
        p1.append(f"§1's units one answer decides: {counted}, not {plan.ONE_CELL[tag]}")
    p2 = check_reviewers(stand_in_codes(), leans, ds)
    p2 += twice(run, stand_in_truth(leans, "keep"), ds[0])
    g3 = gate_eg3_run(run, leans, ds)
    return {"tag": tag,
            "ER-g1": {"NE-g1": {"passes": ng1["passes"], "problems": ng1["problems"]},
                      "rate_0": {"arms": rep["arms"], "problems": rep["problems"]},
                      "units_table": {u: list(v) if v else v for u, v in table.items()},
                      "one_cell": counted, "problems": p1},
            "ER-g2": {"problems": p2},
            "ER-g3": g3,
            "seconds": round(time.time() - t0, 1)}


def run_all(suite: bool = True, processes: int = len(plan.L_RUNS)) -> Checks:
    if processes > 1:
        with get_context("fork").Pool(min(processes, len(plan.L_RUNS))) as pool:
            pending = pool.map_async(check_run, plan.L_RUNS)
            tests = run_suite() if suite else {"ran": False, "passes": None}
            per_run = pending.get()
    else:
        tests = run_suite() if suite else {"ran": False, "passes": None}
        per_run = [check_run(t) for t in plan.L_RUNS]
    recs = NG.gate_records(NG.records())
    p1 = [f"{r['tag']}: {p}" for r in per_run for p in r["ER-g1"]["problems"]]
    p1 += [f"NESTED's §4: {p}" for p in recs["problems"]]
    p1 += lines_are_nested()
    if tests["passes"] is False:
        p1.append("the suite is not green")
    digests = hash_seed_digests()
    here = draws_digest()
    p2 = [f"{r['tag']}: {p}" for r in per_run for p in r["ER-g2"]["problems"]]
    p2 += [f"PYTHONHASHSEED={s}: the draws differ" for s, d in digests.items() if d != here]
    leaked = {Path(mod.__file__).name: NG.names_leaked(Path(mod.__file__)) for mod in CHECKED}
    leaked = {k: v for k, v in leaked.items() if v}
    if leaked:
        p2.append(f"a module that reads no truth names it: {leaked}")
    p3 = [f"{r['tag']}: {p}" for r in per_run for p in r["ER-g3"]["problems"]]
    g1 = {"what": "PLAN_NESTED.md's lever is the one measured; the suite green",
          "runs": {r["tag"]: r["ER-g1"] for r in per_run}, "suite": tests,
          "problems": p1, "passes": not p1}
    g2 = {"what": "the reviewers err as §3 says, and the arms read no truth",
          "digest": here, "hash_seeds": digests, "forbidden_names": leaked,
          "runs": {r["tag"]: r["ER-g2"] for r in per_run}, "problems": p2, "passes": not p2}
    g3 = {"what": "every configuration installs, and the builder decides as the engine",
          "runs": {r["tag"]: r["ER-g3"] for r in per_run}, "problems": p3, "passes": not p3}
    counts = {r["tag"]: {"units_table": r["ER-g1"]["units_table"],
                         "one_cell": r["ER-g1"]["one_cell"],
                         "stand_ins": {k: r["ER-g3"][k] for k in
                                       ("arms", "stopped_short", "configurations", "seconds")},
                         "seconds": r["seconds"]}
              for r in per_run}
    return Checks(g1, g2, g3, plan.gate_signature(), counts)


def report(c: Checks) -> None:
    for name, g in (("ER-g1", c.eg1), ("ER-g2", c.eg2), ("ER-g3", c.eg3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g.get("problems", [])[:12]:
            print(f"        - {p}")
    s = c.eg1.get("suite", {})
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    g4 = c.eg4
    print(f"  ER-g4: {'PASS' if g4['passes'] else 'UNSIGNED'}  {g4['found']} "
          f"signature line(s), {g4['unsigned']} blank")
