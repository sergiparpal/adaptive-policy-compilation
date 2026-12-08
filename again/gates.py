"""
`AG-g1` to `AG-g4` of `PLAN_AGAIN.md` §7: the blocking checks, all free. They
run before any record of the plan is written, and **any failure stops the plan
before a figure exists**. They were written and run before the signature, so
that a failure would become a fix to the draft rather than a signed amendment.

  AG-g1  `PLAN_ERRING.md`'s lever and reviewer are the ones measured. The suite
         is green. `NE-g1` passes, called from `nested/gates.py`. At rate 0
         plain reproduces `results_nested/score.json` on the arrivals' pool: the
         same questions and answers, and the same units set aside at every
         budget, with the same shares. Under `PLAN_ERRING.md`'s reviewers at
         random, at every rate of its curve, plain reproduces
         `results_erring/score.json`: the same configuration at every budget and
         the same stop, and at 1/4 the same first fifty questions and answers.
         The lines are `nested/plan.py`'s. The pool holds each point once. §1's
         counts and carriers recompute.
  AG-g2  The reviewers and the trigger act as §3 says, and read no truth. Handed
         stand-in codes, a seeded string of queues that reads no truth:
         - this plan's 200 reviewers draw what `erring/noise.py`'s reviewers
           1000 to 1199 draw, each draw read exactly; each errs exactly where its
           coin falls below a quarter, never naming the code there, on a share of
           the space within 0.01 of a quarter; and the draws are equal drawn
           twice and under three `PYTHONHASHSEED` values;
         - along repeat's and spread's arms under reviewers 0 to 4, at every
           step: a unit with fewer than two answered cells never hangs; a unit
           hangs exactly where the builder, handed the tally with one answer
           changed, turns it; no unit draws more than two trigger answers;
           repeat's trigger asks only answered cells, at tickets not yet asked;
           spread asks only cells not yet asked; and where no unit hangs, the
           arm asks what `nested.select.choose` asks;
         - §2.7's identity under all 25 reviewers by cell, and its three
           premises apart;
         - `material.py`, `build.py`, `select.py`, `noise.py` and `trigger.py`
           name no truth, in a name or a string literal;
         - given the same reviewer, each arm asks the same questions twice,
           with a fresh builder each time, and replays.
  AG-g3  Every configuration installs, and the builder decides as the engine.
         Under two stand-in truths, keep's decisions and the guard's, this plan's
         reviewers 0 to 4 err at random at every rate of the curve above 0, in
         the three arms, both kinds. Every configuration their arms build, at
         every budget, at the stop and at matched new cells, installs into a
         fresh rung 2 engine with every edge accepted, and the engine decides
         every point as the builder does. Every reach the builder met lies
         inside its unit's extension.
  AG-g4  The signature (`again/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**What a dry run prints is pass or fail, figures already published, and the
counts of §1, which read no truth beyond the published answers**, with how long
the stand-ins' arms took. The truth enters only through `nested/gates.py`'s
`truth_of`, called by `check_run` and handed to `NE-g1` and to the two
reproductions, `reproduce_nested` and `reproduce_erring`. Both answer plain
alone. The first reads shares at rate 0, where the reviewer never errs, through
`erring/gates.py`'s `same_arm`; the second compares configurations, stops and
questions, and reads no share. No arm of repeat or spread is handed the truth
here (`PLAN_AGAIN.md` §5, rule G).
"""

from __future__ import annotations

import ast
import hashlib
import inspect
import json
import os
import random
import subprocess
import sys
import textwrap
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import floor
from multiprocessing import get_context
from pathlib import Path
from typing import Any, Iterator, Sequence

from erring import gates as EG
from erring import noise
from erring import plan as EP
from harness.domain import ACTIONS
from nested import build as NB
from nested import gates as NG
from nested import material as NM
from nested import plan as NP
from nested import select as NS
from reuse.gates import run_suite

from . import plan
from . import trigger as TG

RATE_ZERO = plan.RATES[0]
CHECKED = (NM, NB, NS, noise, TG)
HASH_SEEDS = ("0", "1", "2")
EXACT_POINTS = 2000                # AG-g2: each reviewer's first draws, recomputed exactly
CHOOSE_READS = {"b": {"weight"}, "built": {"steps"}, "pool": {"ticket_of"},
                "asked_cells": {"intersection"}}


@dataclass
class Checks:
    ag1: dict
    ag2: dict
    ag3: dict
    ag4: dict
    counts: dict

    @property
    def blocking_pass(self) -> bool:
        return self.ag1["passes"] and self.ag2["passes"] and self.ag3["passes"]


# ---------------------------------------------------------------------------
# The reviewers and the stand-ins, which read no truth
# ---------------------------------------------------------------------------

def row_draws(r: int) -> noise.Draws:
    """This plan's reviewer `r`'s coins: `erring/noise.py`'s reviewer 1000 + r."""
    return noise.draws(plan.REVIEWER_OFFSET + r)


def row_beliefs(d: noise.Draws, codes: bytes) -> bytes:
    """A reviewer of the rows, handed the codes it answers from: at random, at a
    quarter."""
    return noise.held(plan.SHAPE, plan.ROW_RATE, d, codes)


def stand_in_codes(n: int = plan.N_SPACE) -> bytes:
    """AG-g2's stand-in codes: a seeded string of queues, one a point."""
    return bytes(random.Random(plan.STAND_IN_SEED).choices(range(len(ACTIONS)), k=n))


def stand_in_truth(leans: dict[str, bytes], name: str) -> bytes:
    """AG-g3's stand-in truth: a lean's decision at every point where it decides
    a queue, and AG-g2's seeded stand-in codes where no rule of the base matches."""
    own = leans[name]
    return bytes(s if c == NM.NONE else c for c, s in zip(own, stand_in_codes(len(own))))


def all_row_draws() -> list[noise.Draws]:
    return [row_draws(r) for r in range(plan.ROW_REVIEWERS)]


def draws_digest(ds: Sequence[noise.Draws] | None = None) -> str:
    """The digest of this plan's reviewers' draws, drawn afresh unless handed."""
    h = hashlib.sha256()
    for d in ds if ds is not None else all_row_draws():
        h.update(d.twentieth)
        h.update(d.seventh)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# AG-g1: PLAN_NESTED.md's arm at rate 0, PLAN_ERRING.md's under its reviewers,
# and §1's counts
# ---------------------------------------------------------------------------

def erring_record() -> dict[str, Any]:
    return json.loads(EP.SCORE_PATH.read_text())


def reproduce_nested(run: NG.Run, tr: NG.Truth, rec: dict[str, Any]) -> dict[str, Any]:
    """Plain at rate 0 is `PLAN_NESTED.md`'s chosen arm on the arrivals' pool:
    the same questions and answers, the same units and shares at every budget."""
    problems: list[str] = []
    pool = run.m.pools[plan.POOL]
    rv = noise.reviewer(noise.held(plan.SHAPE, RATE_ZERO, row_draws(0), tr.codes))
    for kind in plan.KINDS:
        want = rec["arms"][f"{plan.POOL}|{kind}"]["chosen"]
        arm = NS.chosen(run.b, pool, kind, rv)
        problems += [f"{kind} at rate 0: {p}" for p in EG.same_arm(run, tr, arm, want, True)]
    return {"arms": len(plan.KINDS), "problems": problems}


def reproduce_erring(run: NG.Run, tr: NG.Truth, rec: dict[str, Any],
                     columns: Sequence[str]) -> dict[str, Any]:
    """Plain under `PLAN_ERRING.md`'s reviewers at random, at every rate of its
    curve, is that record's arm: the same configuration at every budget, the
    same stop, and at the row rate the same first fifty questions and answers.
    It compares units set aside, and reads no share."""
    problems: list[str] = []
    pool = run.m.pools[plan.POOL]
    table = rec["configurations"]
    ds = [noise.draws(r) for r in range(plan.REVIEWERS)]
    arms = 0
    for p in plan.RATES[1:]:
        rate = NG.frac(p)
        for d in ds:
            rv = noise.reviewer(noise.held(plan.SHAPE, p, d, tr.codes))
            for kind in plan.KINDS:
                arm = NS.chosen(run.b, pool, kind, rv)
                arms += 1
                row = rec["chosen"][plan.SHAPE][rate][kind][d.reviewer]
                where = f"reviewer {d.reviewer} at {rate}, {kind}"
                if arm.stopped != row[columns.index("stopped")]:
                    problems.append(f"{where}: it stopped elsewhere")
                for k in plan.BUDGETS:
                    held_there = table[row[columns.index(f"configuration@{k}")]][0]
                    if sorted(arm.aside[k]) != held_there:
                        problems.append(f"{where}: at {k} it sets aside other units")
                if p == plan.ROW_RATE:
                    got = [[a.ticket, a.cell, run.m.units[u].name, a.about, a.answer]
                           for a, u in zip(arm.asked[:plan.ROW_BUDGET],
                                           arm.picks[:plan.ROW_BUDGET])]
                    if got != rec["questions_at_the_row_rate"][plan.SHAPE][kind][d.reviewer]:
                        problems.append(f"{where}: its first questions or answers are not "
                                        "the record's")
    return {"arms": arms, "problems": problems}


def pool_once(run: NG.Run) -> list[str]:
    tickets = run.m.pools[plan.POOL].tickets
    return [] if len(set(tickets)) == len(tickets) else ["the pool holds a point twice"]


def per_cell(run: NG.Run) -> Counter:
    """Each cell's count of the pool's tickets."""
    return Counter(run.m.cell_of[p] for p in run.m.pools[plan.POOL].tickets)


def cell_counts(run: NG.Run) -> dict[str, list[int]]:
    """§1's counts, read without the truth: the pool's tickets, cells, and cells
    with two tickets or more and with three or more; and, under keep's reaches,
    the units with an askable reach and the units one cell decides, each with
    their reaches' points, and those whose heaviest askable cell holds a second
    ticket, with theirs."""
    m = run.m
    pool = m.pools[plan.POOL]
    tickets = per_cell(run)
    one = EG.one_cell_units(run)
    askable = [0, 0, 0, 0]
    ones = [0, 0, 0, 0]
    for u in range(len(m.units)):
        reach, points = run.b.reach(NB.EMPTY, u)
        cells = [c for c in reach if c in pool.ticket_of]
        if not cells:
            continue
        heavy = min(cells, key=lambda c: (-m.cells[c].weight, c))
        second = tickets[heavy] >= 2
        for out, counts in ((askable, True), (ones, u in one)):
            if counts:
                out[0] += 1
                out[1] += points
                out[2] += second
                out[3] += points if second else 0
    return {"pool": [len(pool.tickets), len(tickets),
                     sum(1 for v in tickets.values() if v >= 2),
                     sum(1 for v in tickets.values() if v >= 3)],
            "askable": askable, "one_cell": ones}


def carriers(run: NG.Run, rec: dict[str, Any]) -> dict[str, Any]:
    """§1's carriers as `results_nested/score.json`'s chosen label arm holds them
    after 50 answers: the decision, and each answered cell's weight and arriving
    tickets, heaviest first, then most tickets."""
    units = rec["arms"][f"{plan.POOL}|label"]["chosen"]["budgets"][str(plan.ROW_BUDGET)]["units"]
    tickets = per_cell(run)
    out: dict[str, Any] = {}
    for name in plan.CARRIERS[run.tag]:
        row, decision = None, None
        for side, said in (("set_aside", "set aside"), ("kept_on_answers", "kept")):
            for x in units[side]:
                if x["unit"] == name:
                    row, decision = x, said
        if row is None:
            out[name] = None
            continue
        cells = {run.m.cell_of[t] for t, _, _ in row["answers"]}
        out[name] = (decision, tuple(sorted(((run.m.cells[c].weight, tickets[c]) for c in cells),
                                            key=lambda wt: (-wt[0], -wt[1]))))
    return out


def lines_are_nested() -> list[str]:
    problems = []
    if plan.NE_A_LINE is not NP.NE_A_LINE or plan.NE_D_LINE is not NP.NE_D_LINE:
        problems.append("§0's lines are not nested/plan.py's")
    for row, (arm, comparator, kind) in plan.ROWS.items():
        if arm not in plan.ARMS or comparator not in plan.ARMS or kind not in plan.KINDS:
            problems.append(f"{row} reads no arm or kind of the plan")
    return problems


# ---------------------------------------------------------------------------
# AG-g2: the reviewers, on stand-in codes
# ---------------------------------------------------------------------------

def exact_draws(r: int, n: int = EXACT_POINTS) -> tuple[bytes, bytes]:
    """Reviewer `r`'s first `n` twentieths and sevenths, recomputed from
    `random.Random(23000 + r)` as exact floors."""
    rng = random.Random(plan.REVIEWER_SEED + plan.REVIEWER_OFFSET + r)
    tw, sv = bytearray(n), bytearray(n)
    for x in range(n):
        tw[x] = floor(F(rng.random()) * plan.TWENTIETHS)
        sv[x] = floor(F(rng.random()) * (len(ACTIONS) - 1))
    return bytes(tw), bytes(sv)


def check_row_reviewers(codes: bytes, ds: Sequence[noise.Draws]) -> list[str]:
    """§3's reviewers, each at the row rate on stand-in codes."""
    problems: list[str] = []
    a = noise.twentieths(plan.ROW_RATE)
    n = len(codes)
    for r, d in enumerate(ds):
        where = f"reviewer {r}"
        if d.reviewer != plan.REVIEWER_OFFSET + r:
            problems.append(f"{where}: not erring/noise.py's reviewer {plan.REVIEWER_OFFSET + r}")
        if not d.whole:
            problems.append(f"{where}: a draw is not a whole number of 2**-53")
        tw, sv = exact_draws(r)
        if d.twentieth[:len(tw)] != tw or d.seventh[:len(sv)] != sv:
            problems.append(f"{where}: its first draws are not random.Random"
                            f"({plan.REVIEWER_SEED + plan.REVIEWER_OFFSET + r})'s")
        h = row_beliefs(d, codes)
        err = EG.differ(h, codes)
        if err != EG.below(d.twentieth, a):
            problems.append(f"{where}: errs elsewhere than §3 says, or names the code")
        if abs(F(err.bit_count(), n) - plan.ROW_RATE) > plan.TOLERANCE:
            problems.append(f"{where}: errs on {err.bit_count()} of {n} points")
    return problems


def hash_seed_digests() -> dict[str, str]:
    """The reviewers' draws' digest under each of three PYTHONHASHSEED values,
    the three drawn side by side."""
    procs = {}
    for seed in HASH_SEEDS:
        env = dict(os.environ, PYTHONHASHSEED=seed)
        procs[seed] = subprocess.Popen(
            [sys.executable, "-c", "from again import gates; print(gates.draws_digest())"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env)
    out = {}
    for seed, p in procs.items():
        stdout, stderr = p.communicate()
        out[seed] = stdout.strip() if p.returncode == 0 else f"failed: {stderr[-200:]}"
    return out


# ---------------------------------------------------------------------------
# AG-g2: the trigger, step by step, against the builder
# ---------------------------------------------------------------------------

def changes(kind: str, t: NB.Tally, c: int, qa: str | None, qb: str | None
            ) -> Iterator[NB.Tally]:
    """Every tally that one changed answer at cell `c` gives: a label renamed to
    the kept side's queue, to the set-aside side's or to a queue neither gives;
    a yes turned no, or a no turned yes."""
    if kind == "label":
        other = next(q for q in ACTIONS if q not in (qa, qb))
        for q in list(t.named.get(c, ())):
            for q2 in (qa, qb, other):
                if q2 is None or q2 == q:
                    continue
                named = Counter(t.named[c])
                named[q] -= 1
                named[q2] += 1
                yield NB.Tally(answered=t.answered, named={**t.named, c: +named},
                               ruled_out=t.ruled_out)
        return
    for x in list(t.named.get(c, ())):
        named, out = Counter(t.named[c]), Counter(t.ruled_out.get(c, ()))
        named[x] -= 1
        out[x] += 1
        yield NB.Tally(answered=t.answered, named={**t.named, c: +named},
                       ruled_out={**t.ruled_out, c: +out})
    for x in list(t.ruled_out.get(c, ())):
        named, out = Counter(t.named.get(c, ())), Counter(t.ruled_out[c])
        out[x] -= 1
        named[x] += 1
        yield NB.Tally(answered=t.answered, named={**t.named, c: +named},
                       ruled_out={**t.ruled_out, c: +out})


def hangs_by_builder(kind: str, b: NB.Builder, built: NB.Built,
                     before: Sequence[frozenset[int]], u: int, t: NB.Tally) -> list[int]:
    """§3's test read again through the builder: each answer at an answered
    cell of the unit's reach changed, and the unit's evidence computed by
    `nested/build.py` on the changed tally."""
    st = built.steps[u]
    hits = [c for c in st.reach if t.answered.get(c)]
    if len(hits) < plan.MIN_ANSWERED:
        return []
    a, z = b.decisions(before[u]), b.with_unit(before[u], u)
    side = st.set_aside
    out = []
    for c in hits:
        for t2 in changes(kind, t, c, NB.queue(a[c]), NB.queue(z[c])):
            if (b.evidence(t2, before[u], u, st.reach) > plan.SET_ASIDE_ABOVE) != side:
                out.append(c)
                break
    return out


def check_walk(b: NB.Builder, pool: NM.Pool, w: TG.Walk) -> list[str]:
    """One arm of repeat or spread, step by step."""
    problems: list[str] = []
    cells: set[int] = set()
    asked_tickets: set[int] = set()
    for k, a in enumerate(w.asked):
        t = NB.tally(w.asked[:k])
        built = b.build(t)
        before = TG.befores(built)
        hung = False
        for u in range(len(built.steps)):
            mine = TG.hangs(w.kind, b, built, before, u, t)
            hits = sum(1 for c in built.steps[u].reach if t.answered.get(c))
            if hits < plan.MIN_ANSWERED and mine:
                problems.append(f"question {k}: unit {u} hangs with {hits} answered cell(s)")
            if mine != hangs_by_builder(w.kind, b, built, before, u, t):
                problems.append(f"question {k}: unit {u} hangs otherwise than the builder turns it")
            hung = hung or bool(mine)
        if not hung:
            pick = NS.choose(b, built, pool, cells)
            if w.trigger[k] or pick is None or pool.ticket_of[pick[1]] != a.ticket:
                problems.append(f"question {k}: no unit hangs, and it is not choose's question")
        if w.trigger[k] and w.arm == "repeat" and (a.cell not in cells or a.ticket in asked_tickets):
            problems.append(f"question {k}: repeat's trigger asked a new cell or a ticket again")
        if w.arm == "spread" and a.cell in cells:
            problems.append(f"question {k}: spread asked a cell again")
        cells.add(a.cell)
        asked_tickets.add(a.ticket)
    drawn = Counter(u for u, f in zip(w.picks, w.trigger) if f)
    if drawn and max(drawn.values()) > plan.EXTRA:
        problems.append(f"a unit drew {max(drawn.values())} trigger answers")
    return problems


def check_trigger(run: NG.Run, codes: bytes, ds: Sequence[noise.Draws]) -> dict[str, Any]:
    """Repeat and spread under this plan's reviewers 0 to 4 on stand-in codes,
    every step checked, and every arm replayed."""
    problems: list[str] = []
    pool = run.m.pools[plan.POOL]
    steps = triggers = 0
    for d in ds[:plan.STAND_IN_REVIEWERS]:
        rv = noise.reviewer(row_beliefs(d, codes))
        for kind in plan.KINDS:
            for arm in plan.TRIGGERED:
                w = TG.walk(run.b, pool, kind, rv, arm)
                steps += len(w.asked)
                triggers += sum(w.trigger)
                where = f"reviewer {d.reviewer - plan.REVIEWER_OFFSET}, {kind}, {arm}"
                problems += [f"{where}: {p}" for p in check_walk(run.b, pool, w)]
                problems += [f"{where}: {p}" for p in TG.replay(run.b, pool, w, rv)]
    return {"steps": steps, "trigger_answers": triggers, "problems": problems}


# ---------------------------------------------------------------------------
# AG-g2: §2.7's identity, and its three premises
# ---------------------------------------------------------------------------

def same_walk(a: NS.Arm, b: NS.Arm) -> bool:
    return (a.asked, a.aside, a.stopped, a.picks, getattr(a, "trigger", None)) == \
        (b.asked, b.aside, b.stopped, b.picks, getattr(b, "trigger", None))


def tickets_alike(run: NG.Run, source: bytes, bc: bytes) -> bool:
    """Premise 1: the reviewer by cell holds every ticket of a cell as the
    source holds the cell's first."""
    m, pool = run.m, run.m.pools[plan.POOL]
    first = pool.ticket_of
    return all(bc[p] == source[first[m.cell_of[p]]] for p in pool.tickets)


def mean_of_answers(b: NB.Builder, asked: Sequence[NS.Asked]) -> bool:
    """Premise 2: asking each cell's answers again, alike, leaves every unit's
    evidence and the configuration where they were."""
    once = b.build(NB.tally(asked))
    again = [a for a in asked for _ in range(1 + a.cell % 3)]
    return b.build(NB.tally(again)).steps == once.steps


def choose_reads() -> list[str]:
    """Premise 3: `nested.select.choose` takes the builder, the configuration,
    the pool and the cells asked, and reads off them only the cells' weights,
    the configuration's steps, the pool's first tickets and the cells asked."""
    problems = []
    tree = ast.parse(textwrap.dedent(inspect.getsource(NS.choose)))
    f = tree.body[0]
    params = [a.arg for a in f.args.args]
    if params != list(CHOOSE_READS):
        problems.append(f"choose takes {params}")
    body = [n for stmt in f.body for n in ast.walk(stmt)]      # the annotations are not read
    read: dict[str, set[str]] = {}
    for n in body:
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) \
                and n.value.id in CHOOSE_READS:
            read.setdefault(n.value.id, set()).add(n.attr)
    for name, attrs in read.items():
        if not attrs <= CHOOSE_READS[name]:
            problems.append(f"choose reads {sorted(attrs - CHOOSE_READS[name])} off {name}")
    stored = {n.id for n in body if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
    stored |= {n.arg for n in body if isinstance(n, ast.arg)}
    loaded = {n.id for n in body if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    free = loaded - stored - set(params) - {"len", "min", "None"}
    if free:
        problems.append(f"choose reads {sorted(free)} besides what it is handed")
    return problems


def identity(run: NG.Run, codes: bytes, ds: Sequence[noise.Draws]) -> dict[str, Any]:
    """§2.7 under every reviewer by cell, drawn from this plan's reviewers on
    stand-in codes: repeat's configuration after its j-th new cell is plain's
    after j answers, at every j to the stop, and its j-th new cell is plain's
    j-th; plain and spread are the arms of the reviewer it is drawn from."""
    problems: list[str] = []
    m, b, pool = run.m, run.b, run.m.pools[plan.POOL]
    checked = 0
    for d in ds[:plan.BY_CELL_REVIEWERS]:
        r = d.reviewer - plan.REVIEWER_OFFSET
        source = row_beliefs(d, codes)
        bc = TG.by_cell(source, m, pool)
        if not tickets_alike(run, source, bc):
            problems.append(f"reviewer by cell {r}: a cell's tickets answered otherwise")
        rs, rc = noise.reviewer(source), noise.reviewer(bc)
        for kind in plan.KINDS:
            where = f"reviewer by cell {r}, {kind}"
            plain = NS.chosen(b, pool, kind, rc)
            if not same_walk(plain, NS.chosen(b, pool, kind, rs)):
                problems.append(f"{where}: plain is not its source's")
            if not same_walk(TG.walk(b, pool, kind, rc, "spread"),
                             TG.walk(b, pool, kind, rs, "spread")):
                problems.append(f"{where}: spread is not its source's")
            if not mean_of_answers(b, plain.asked):
                problems.append(f"{where}: asking a cell again moved its score")
            repeat = TG.walk(b, pool, kind, rc, "repeat")
            j = 0
            seen: set[int] = set()
            for k, a in enumerate(repeat.asked):
                if a.cell in seen:
                    continue
                seen.add(a.cell)
                j += 1
                checked += 1
                if j > len(plain.asked) or plain.asked[j - 1].cell != a.cell:
                    problems.append(f"{where}: repeat's new cell {j} is not plain's")
                    break
                if repeat.after[k] != b.build(NB.tally(plain.asked[:j])).aside:
                    problems.append(f"{where}: after its new cell {j} repeat is not plain")
                    break
    problems += choose_reads()
    return {"new_cells_checked": checked, "problems": problems}


# ---------------------------------------------------------------------------
# AG-g2: determinism
# ---------------------------------------------------------------------------

def twice(run: NG.Run, codes: bytes, d: noise.Draws) -> list[str]:
    """Given the same reviewer, each arm asks the same questions twice, each time
    with a fresh builder, and replays."""
    problems = []
    pool = run.m.pools[plan.POOL]
    rv = noise.reviewer(row_beliefs(d, codes))
    for kind in plan.KINDS:
        one = NS.chosen(NB.Builder(run.m), pool, kind, rv)
        if not same_walk(one, NS.chosen(NB.Builder(run.m), pool, kind, rv)):
            problems.append(f"{kind}: plain asked or built otherwise the second time")
        problems += [f"{kind}, plain: {p}" for p in NS.replay(run.b, pool, one, True)]
        for arm in plan.TRIGGERED:
            one = TG.walk(NB.Builder(run.m), pool, kind, rv, arm)
            two = TG.walk(NB.Builder(run.m), pool, kind, rv, arm)
            if not same_walk(one, two) or one.after != two.after:
                problems.append(f"{kind}: {arm} asked or built otherwise the second time")
            problems += [f"{kind}, {arm}: {p}" for p in TG.replay(run.b, pool, one, rv)]
    return problems


# ---------------------------------------------------------------------------
# AG-g3: every configuration installs, under the stand-in truths
# ---------------------------------------------------------------------------

def gate_ag3_run(run: NG.Run, leans: dict[str, bytes], ds: Sequence[noise.Draws]
                 ) -> dict[str, Any]:
    problems: list[str] = []
    pool = run.m.pools[plan.POOL]
    configs = {NB.EMPTY, NG.every_unit(run)}
    arms = 0
    stopped: Counter = Counter()
    triggers: Counter = Counter()
    t0 = time.time()
    for name in plan.STAND_INS:
        codes = stand_in_truth(leans, name)
        for p in plan.RATES[1:]:
            for d in ds[:plan.STAND_IN_REVIEWERS]:
                rv = noise.reviewer(noise.held(plan.SHAPE, p, d, codes))
                for kind in plan.KINDS:
                    plain = NS.chosen(run.b, pool, kind, rv)
                    n = min(plan.ROW_BUDGET, len(plain.asked))
                    got = {"plain": plain}
                    got.update({a: TG.walk(run.b, pool, kind, rv, a) for a in plan.TRIGGERED})
                    for arm_name, arm in got.items():
                        arms += 1
                        stopped[arm.stopped is not None] += 1
                        triggers[arm_name] += sum(getattr(arm, "trigger", ()))
                        for k in (*plan.BUDGETS, TG.at_new_cells(arm.asked, n)):
                            built = run.b.build(NB.tally(arm.asked[:k]))
                            configs.add(built.aside)
                            problems += NG.reaches_inside(run, built)
    arm_seconds = time.time() - t0
    t1 = time.time()
    for S_ in sorted(configs, key=lambda s: (len(s), sorted(s))):
        for p in NG.installs(run, S_):
            problems.append(f"{len(S_)} units set aside: {p}")
    return {"arms": arms, "stopped_short": stopped[True], "configurations": len(configs),
            "trigger_answers": dict(triggers),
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
    nested = EG.nested_record()["runs"][tag]
    erring = erring_record()
    rep0 = reproduce_nested(run, tr, nested)
    repe = reproduce_erring(run, tr, erring["runs"][tag], erring["columns"]["arms"])
    counted = cell_counts(run)
    held = carriers(run, nested)
    p1 = [f"NE-g1: {p}" for p in ng1["problems"]]
    p1 += [f"rate 0: {p}" for p in rep0["problems"]]
    p1 += [f"PLAN_ERRING.md's reviewers: {p}" for p in repe["problems"]]
    p1 += pool_once(run)
    if counted != plan.CELL_COUNTS[tag]:
        p1.append(f"§1's counts: {counted}, not {plan.CELL_COUNTS[tag]}")
    want = plan.CARRIERS[tag]
    p1 += [f"§1's {u}: the record holds {held[u]}, not {want[u]}"
           for u in want if held[u] != want[u]]
    codes = stand_in_codes()
    ds = [row_draws(r) for r in range(max(plan.BY_CELL_REVIEWERS, plan.STAND_IN_REVIEWERS))]
    trig = check_trigger(run, codes, ds)
    ident = identity(run, codes, ds)
    p2 = trig["problems"] + ident["problems"] + twice(run, codes, ds[0])
    g3 = gate_ag3_run(run, EG.lean_codes(run), ds)
    return {"tag": tag,
            "AG-g1": {"NE-g1": {"passes": ng1["passes"], "problems": ng1["problems"]},
                      "rate_0": rep0, "erring": {"arms": repe["arms"],
                                                 "problems": repe["problems"]},
                      "cell_counts": counted,
                      "carriers": {u: [v[0], [list(x) for x in v[1]]] if v else v
                                   for u, v in held.items()},
                      "problems": p1},
            "AG-g2": {"trigger": {k: trig[k] for k in ("steps", "trigger_answers")},
                      "identity": {"new_cells_checked": ident["new_cells_checked"]},
                      "problems": p2},
            "AG-g3": g3,
            "seconds": round(time.time() - t0, 1)}


def the_reviewers() -> tuple[list[noise.Draws], str, str, dict[str, str], list[str]]:
    """The 200 reviewers drawn, their digest, the digest drawn again and under
    three hash seeds, and each reviewer checked on the stand-in codes."""
    ds = all_row_draws()
    here = draws_digest(ds)
    again = draws_digest()
    digests = hash_seed_digests()
    return ds, here, again, digests, check_row_reviewers(stand_in_codes(), ds)


def run_all(suite: bool = True, processes: int = len(plan.L_RUNS)) -> Checks:
    t0 = time.time()
    if processes > 1:
        with get_context("fork").Pool(min(processes, len(plan.L_RUNS))) as pool:
            pending = pool.map_async(check_run, plan.L_RUNS)
            tests = run_suite() if suite else {"ran": False, "passes": None}
            ds, here, again, digests, reviewers = the_reviewers()
            per_run = pending.get()
    else:
        tests = run_suite() if suite else {"ran": False, "passes": None}
        ds, here, again, digests, reviewers = the_reviewers()
        per_run = [check_run(t) for t in plan.L_RUNS]
    recs = NG.gate_records(NG.records())
    p1 = [f"{r['tag']}: {p}" for r in per_run for p in r["AG-g1"]["problems"]]
    p1 += [f"NESTED's §4: {p}" for p in recs["problems"]]
    p1 += lines_are_nested()
    if tests["passes"] is False:
        p1.append("the suite is not green")
    p2 = [f"{r['tag']}: {p}" for r in per_run for p in r["AG-g2"]["problems"]]
    p2 += reviewers
    if again != here:
        p2.append("the draws differ drawn twice")
    p2 += [f"PYTHONHASHSEED={s}: the draws differ" for s, d in digests.items() if d != here]
    leaked = {Path(mod.__file__).name: NG.names_leaked(Path(mod.__file__)) for mod in CHECKED}
    leaked = {k: v for k, v in leaked.items() if v}
    if leaked:
        p2.append(f"a module that reads no truth names it: {leaked}")
    p3 = [f"{r['tag']}: {p}" for r in per_run for p in r["AG-g3"]["problems"]]
    g1 = {"what": "PLAN_ERRING.md's lever and reviewer are the ones measured; the suite green",
          "runs": {r["tag"]: r["AG-g1"] for r in per_run}, "suite": tests,
          "problems": p1, "passes": not p1}
    g2 = {"what": "the reviewers and the trigger act as §3 says, and read no truth",
          "digest": here, "hash_seeds": digests, "forbidden_names": leaked,
          "reviewers": len(ds), "runs": {r["tag"]: r["AG-g2"] for r in per_run},
          "problems": p2, "passes": not p2}
    g3 = {"what": "every configuration installs, and the builder decides as the engine",
          "runs": {r["tag"]: r["AG-g3"] for r in per_run}, "problems": p3, "passes": not p3}
    counts = {r["tag"]: {"cell_counts": r["AG-g1"]["cell_counts"],
                         "carriers": r["AG-g1"]["carriers"],
                         "trigger": r["AG-g2"]["trigger"],
                         "identity": r["AG-g2"]["identity"],
                         "stand_ins": {k: r["AG-g3"][k] for k in
                                       ("arms", "stopped_short", "configurations",
                                        "trigger_answers", "seconds")},
                         "seconds": r["seconds"]}
              for r in per_run}
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(g1, g2, g3, plan.gate_signature(), counts)


def report(c: Checks) -> None:
    for name, g in (("AG-g1", c.ag1), ("AG-g2", c.ag2), ("AG-g3", c.ag3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g.get("problems", [])[:12]:
            print(f"        - {p}")
    s = c.ag1.get("suite", {})
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    g4 = c.ag4
    print(f"  AG-g4: {'PASS' if g4['passes'] else 'UNSIGNED'}  {g4['found']} "
          f"signature line(s), {g4['unsigned']} blank")
