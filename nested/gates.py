"""
`NE-g1` to `NE-g4` of `PLAN_NESTED.md` §7: the blocking checks, all free. They
run before any record of the plan is written, and **any failure stops the plan
before a figure exists**. They were written and run before the signature, so
that a failure would become a fix to the draft rather than a signed amendment.

  NE-g1  The bases, the material and the comparators are the records'. The
         suite is green. The bases are Stage C's (`corrections/shape.py`'s gate
         1). The ranking is `declared.json`'s, and `guard.json`'s last. The
         candidates are `guard.json`'s. Keep reproduces `declared.json`'s
         share, its right points in each half and its recall by queue; the
         guard reproduces `guard.json`'s share and the points it gained and
         lost by queue. The best ranking, nothing set aside, reproduces
         `hierarchy.json`'s share, its right points and its halves, and
         installs. §1's material recomputes. The records hold §4's figures.
  NE-g2  The selections read no truth. Given the same answers, the chosen arm
         asks the same questions twice and the builder builds the same
         configuration, each time with a fresh builder. Built twice, every draw
         is equal, and its budgets nest. Every question asked was askable when
         it was asked. The chosen arm's first question is the same under every
         reviewer. `material.py`, `build.py` and `select.py` name no truth, in a
         name or in a string literal.
  NE-g3  Every configuration installs, and the builder decides as the engine.
         Keep, the guard, and every configuration the chosen arms build at
         every budget under the two stand-in reviewers: each order installs into
         a fresh rung 2 engine with every edge accepted, and the engine decides
         every point as the builder does, so each decides every cell alike.
         Every reach the builder met lies inside its unit's extension. With
         every point answered by the stand-in that answers with keep's
         decision, the builder sets nothing aside.
  NE-g4  The signature (`nested/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**What a dry run prints is pass or fail, figures already published, and the
counts of §1, which read no truth**: the material, and the selections' make-up
under two stand-in reviewers, one answering with keep's decision and the other
with the guard's. No arm is answered by the hidden policy here, and no
configuration's share under the reviewer is read.
"""

from __future__ import annotations

import ast
import json
import statistics
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from multiprocessing import get_context
from pathlib import Path
from typing import Any, Sequence

from blind import rows as brows
from corrections import declared as CD
from corrections import guard as GD
from corrections import hierarchy as H
from corrections import plan as CP
from corrections import shape as S
from escalations import gates as esc_gates
from harness.domain import ACTIONS
from manual import instrument as MI
from questions import candidates as QC
from questions import plan as QP
from reuse.gates import run_suite
from rung2.engine2 import EDGE_OK, PriorityEngine, Space

from . import build as NB
from . import material as NM
from . import plan
from . import select as NS

SECURITY = "SECURITY_INCIDENT"
# The truth's names, and the record fields that carry it. The material, the
# builder and the selection module read none of them, in a name or in a string.
FORBIDDEN = esc_gates.TRUTH_NAMES | {
    "truth_rule", "correct", "proposal_action_correct", "predicted", "space_truth",
    "corpus_truth", "instrument", "labelled", "hidden_answer", "right"}
CHECKED = (NM, NB, NS)
STAND_INS = ("keep", "guard")


@dataclass
class Checks:
    ng1: dict
    ng2: dict
    ng3: dict
    ng4: dict
    make_up: dict

    @property
    def blocking_pass(self) -> bool:
        return self.ng1["passes"] and self.ng2["passes"] and self.ng3["passes"]


# ---------------------------------------------------------------------------
# One run, loaded
# ---------------------------------------------------------------------------

@dataclass
class Run:
    tag: str
    space: Space
    engine: PriorityEngine
    m: NM.Material
    b: NB.Builder


def load(tag: str, ranking: Sequence[str] | None = None) -> Run:
    """An L run's final base, as Stage C read it, under the declared ranking or
    the one given."""
    space = MI.space()
    record, _session, _score = S.inputs(tag)
    engine = MI.final_engine(record)
    rs = H.rules_of(engine)
    if ranking is None:
        ranking = H.rankings()[plan.RANKING_INDEX[tag]]
    m = NM.material_of(tag, rs, engine.ext, ranking, space.n, QC.arrivals(space))
    return Run(tag=tag, space=space, engine=engine, m=m, b=NB.Builder(m))


def every_unit(run: Run) -> frozenset[int]:
    return frozenset(range(len(run.m.units)))


# ---------------------------------------------------------------------------
# What a configuration decides right, read with the truth
# ---------------------------------------------------------------------------

@dataclass
class Truth:
    """Each cell's points by their queue, in the keyword half and outside it;
    each cell's arrivals by theirs; every queue's points; each point's queue."""
    kw: list[list[int]]
    out: list[list[int]]
    arrivals: list[list[int]]
    total: list[int]
    codes: bytes
    n_arrivals: int


def keyword_of(n: int) -> bytes:
    """`b"1"` at every point of the keyword half, `b"0"` outside it."""
    return format(MI.outside(), f"0{n}b").encode().translate(bytes.maketrans(b"01", b"10"))


def truth_of(run: Run) -> Truth:
    n, m = run.m.n, run.m
    codes = QC.queues_of_points(MI.space_truth(), n)
    kwb = keyword_of(n)
    k = len(ACTIONS)
    kw = [[0] * k for _ in m.cells]
    out = [[0] * k for _ in m.cells]
    for p in range(n):
        (kw if kwb[p] == 49 else out)[m.cell_of[p]][codes[p]] += 1
    arrivals = [[0] * k for _ in m.cells]
    corpus = MI.corpus()
    for case in corpus:
        p = QC.point_of(case, run.space)
        arrivals[m.cell_of[p]][codes[p]] += 1
    total = [0] * k
    for p in range(n):
        total[codes[p]] += 1
    return Truth(kw=kw, out=out, arrivals=arrivals, total=total, codes=codes,
                 n_arrivals=len(corpus))


def frac(x: F) -> str:
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)


def counts(run: Run, tr: Truth, S_: frozenset[int]) -> dict[str, Any]:
    """A configuration's right points: in each half, on the arrivals, and by
    queue."""
    dec = run.b.decisions(S_)
    kw = out = arr = 0
    by = [0] * len(ACTIONS)
    for c, q in enumerate(dec):
        if q == NM.NONE:
            continue
        a, b = tr.kw[c][q], tr.out[c][q]
        kw += a
        out += b
        by[q] += a + b
        arr += tr.arrivals[c][q]
    return {"keyword": kw, "outside": out, "space": kw + out, "arrivals": arr, "by_queue": by}


def reading(run: Run, tr: Truth, S_: frozenset[int]) -> dict[str, Any]:
    c = counts(run, tr, S_)
    return {"share": frac(F(c["space"], plan.N_SPACE)), "right": c["space"],
            "halves": {"keyword": c["keyword"], "outside": c["outside"]},
            "arrivals": {"right": c["arrivals"], "of": tr.n_arrivals,
                         "share": frac(F(c["arrivals"], tr.n_arrivals))},
            "recall": {q: frac(F(c["by_queue"][i], tr.total[i])) for i, q in enumerate(ACTIONS)
                       if tr.total[i]}}


def moved(run: Run, tr: Truth, S_: frozenset[int], T_: frozenset[int]) -> dict[str, Any]:
    """The points `T_` decides right and `S_` does not, and the other way, by
    their queue."""
    a, b = run.b.decisions(S_), run.b.decisions(T_)
    gained, lost = Counter(), Counter()
    for c in range(len(a)):
        if a[c] == b[c]:
            continue
        if b[c] != NM.NONE:
            got = tr.kw[c][b[c]] + tr.out[c][b[c]]
            if got:
                gained[ACTIONS[b[c]]] += got
        if a[c] != NM.NONE:
            had = tr.kw[c][a[c]] + tr.out[c][a[c]]
            if had:
                lost[ACTIONS[a[c]]] += had
    return {"gained": {"points": sum(gained.values()), "by_queue": dict(gained)},
            "lost": {"points": sum(lost.values()), "by_queue": dict(lost)}}


# ---------------------------------------------------------------------------
# §1's material, without the truth
# ---------------------------------------------------------------------------

def quartiles(xs: Sequence[int]) -> list[int]:
    s = sorted(xs)
    m = len(s)
    return [s[m // 4], s[m // 2], s[(3 * m) // 4], s[-1]] if s else []


def cell_keyword(run: Run) -> list[bool]:
    """Whether each cell lies in the keyword half; a cell never straddles it."""
    kwb = keyword_of(run.m.n)
    out = []
    for c, cell in enumerate(run.m.cells):
        sides = {kwb[p] for p in cell.points}
        if len(sides) != 1:
            raise ValueError(f"{run.tag}: cell {c} straddles the keyword half")
        out.append(49 in sides)
    return out


def material(run: Run) -> dict[str, Any]:
    m, b = run.m, run.b
    kw = cell_keyword(run)
    first = {p for p, _ in QC.arrivals(run.space)}
    arr_cell = Counter(m.cell_of[p] for p in first)
    units = range(len(m.units))
    under_keep = [b.reach(NB.EMPTY, u) for u in units]
    broader = [b.reach(frozenset(range(u)), u) for u in units]

    def kw_points(cells: Sequence[int]) -> int:
        return sum(m.cells[c].weight for c in cells if kw[c])

    def arrivals_in(cells: Sequence[int]) -> int:
        return sum(arr_cell.get(c, 0) for c in cells)

    a, g = b.decisions(NB.EMPTY), b.decisions(every_unit(run))
    moves = [c for c in range(len(a)) if a[c] != g[c]]
    rows = [[list(m.units[u].rules), m.units[u].queue, m.units[u].points,
             under_keep[u][1], arrivals_in(under_keep[u][0]),
             broader[u][1], arrivals_in(broader[u][0])] for u in units]
    keyword_units = [rows[u] for u in units if kw_points(broader[u][0])]
    outside = sorted((u for u in units if not kw_points(broader[u][0])),
                     key=lambda u: -broader[u][1])
    space_pool = m.pools["space"]
    arr_pool = m.pools["arrivals"]
    pool_cells = m.pool_cells()
    arr_cells = sorted({m.cell_of[p] for p in arr_pool.tickets})
    copies = [u for u in m.units if len(u.rules) > 1]
    return {
        "rules": len(m.rules.ids),
        "nested_in_another_queue": len(NM.nested_in_another_queue(m.rules)),
        "candidates": len(m.candidates), "units": len(m.units),
        "copies": {"units": len(copies), "rules": sum(len(u.rules) for u in copies)},
        "by_queue": dict(Counter(m.action[r] for r in m.candidates)),
        "reaches": {
            "under_keep": {"units": sum(1 for x in under_keep if x[0]),
                           "points": sum(x[1] for x in under_keep)},
            "broader_aside": {"units": sum(1 for x in broader if x[0]),
                              "points": sum(x[1] for x in broader),
                              "keyword": sum(kw_points(x[0]) for x in broader),
                              "with_an_arrival": sum(1 for x in broader if arrivals_in(x[0]))},
            "the_guard_moves": {"points": sum(m.cells[c].weight for c in moves),
                                "keyword": kw_points(moves)},
            "move_nothing": sum(1 for u in units if not under_keep[u][0] and not broader[u][0])},
        "keyword_units": keyword_units,
        "outside": [[rows[u][0], rows[u][1], rows[u][2], rows[u][5], rows[u][6]]
                    for u in outside[:5]],
        "space_pool": {"points": len(space_pool.tickets),
                       "keyword": sum(m.cells[c].weight for c in pool_cells if kw[c]),
                       "cells": len(pool_cells),
                       "keyword_cells": sum(1 for c in pool_cells if kw[c]),
                       "weight": quartiles([m.cells[c].weight for c in pool_cells])},
        "arrivals_pool": {"tickets": len(arr_pool.tickets),
                          "keyword": sum(1 for p in arr_pool.tickets if kw[m.cell_of[p]]),
                          "cells": len(arr_cells),
                          "keyword_cells": sum(1 for c in arr_cells if kw[c]),
                          "cells_weight": sum(m.cells[c].weight for c in arr_cells),
                          "weight": quartiles([m.cells[c].weight for c in arr_cells])},
    }


# ---------------------------------------------------------------------------
# NE-g1, for one run
# ---------------------------------------------------------------------------

def records() -> dict[str, Any]:
    return {"declared": json.loads(CD.record_path().read_text()),
            "guard": json.loads(GD.record_path().read_text()),
            "hierarchy": json.loads(H.record_path().read_text()),
            "shape": json.loads(S.record_path().read_text()),
            "score": json.loads(CP.score_path().read_text()),
            "questions": json.loads(QP.SCORE_PATH.read_text())}


def best_ranking(recs: dict[str, Any], tag: str) -> tuple[tuple[str, ...], dict[str, Any]]:
    """The run's best ranking as `hierarchy.json` names it, the earliest of
    those that tie at the most right points, with the record's entry for it."""
    best = recs["hierarchy"]["runs"][tag]["loop"]["pulled"]["best"]
    return tuple(best["ranking"]), best


def held_by_records(recs: dict[str, Any]) -> dict[str, Any]:
    """§4's figures, read off the records that own them."""
    out: dict[str, Any] = {}
    for t in plan.L_RUNS:
        o = recs["declared"]["runs"][t]["every_declaration"]["orders"]["median"]
        g = recs["guard"]["runs"][t]
        end = g["the_guard_at_the_end"]
        pb = recs["hierarchy"]["runs"][t]["loop"]["pulled"]
        arms = recs["questions"]["runs"][t]["arms"]
        out[t] = {
            "keep": o["share"]["fraction"], "keep_index": o["index"],
            "keep_halves": o["halves"],
            "keep_recall": {q: v["fraction"] for q, v in o["recall"].items()},
            "guard": g["both"]["final"]["fraction"], "guard_set_aside": end["set_aside"],
            "gained": end["gained"], "lost": end["lost"],
            "first_lever_label":
                arms["arrivals|label"]["chosen"]["budgets"]["50"]["space"]["median"]["fraction"],
            "first_lever_yes_no":
                arms["arrivals|yes_no"]["chosen"]["budgets"]["50"]["space"]["median"]["fraction"],
            "at_once": recs["shape"]["runs"][t]["at_once_median"]["record"]["fraction"],
            "best": pb["best"]["share"]["fraction"], "best_index": pb["best"]["index"],
            "ties": pb["best"]["rankings_at_it"],
            "bound": recs["hierarchy"]["runs"][t]["loop"]["bound"]["share"]["fraction"],
            "loop": recs["score"]["CR-g"]["curves"][t][-1]["loop"]["fraction"]}
    return out


def gate_records(recs: dict[str, Any]) -> dict[str, Any]:
    held = held_by_records(recs)
    problems = [f"{t}.{k}: the records hold {held[t][k]}, not {v}"
                for t in plan.L_RUNS for k, v in plan.REFERENCE[t].items() if held[t][k] != v]
    problems += lines_are_their_references()
    return {"held": held, "problems": problems, "passes": not problems}


def lines_are_their_references() -> list[str]:
    """§0's lines are the references §0 names: NE-a's and NE-b's the higher of
    keep and the guard, NE-d's the higher of the best ranking and at once,
    NE-e's keep outside the keyword half, NE-f's keep's recall of the rarest
    queue."""
    problems = []
    for t in plan.L_RUNS:
        ref = plan.REFERENCE[t]
        if plan.NE_A_LINE[t] != max(F(ref["keep"]), F(ref["guard"])) or \
                plan.NE_B_LINE[t] != plan.NE_A_LINE[t]:
            problems.append(f"{t}: NE-a's line is not the higher of keep and the guard")
        if plan.NE_D_LINE[t] != max(F(ref["best"]), F(ref["at_once"])):
            problems.append(f"{t}: NE-d's line is not the higher of the best ranking and at once")
        if plan.NE_E_LINE[t] != ref["keep_halves"]["outside"]:
            problems.append(f"{t}: NE-e's line is not keep outside the keyword half")
        if plan.NE_F_LINE[t] != F(ref["keep_recall"][plan.ONCALL]):
            problems.append(f"{t}: NE-f's line is not keep's recall of {plan.ONCALL}")
    return problems


def gate_ng1_run(run: Run, tr: Truth, recs: dict[str, Any], best: Run,
                 btr: Truth) -> dict[str, Any]:
    problems: list[str] = []
    t = run.tag
    if not S.stage_c(t)["passes"]:
        problems.append("the bases are not Stage C's")
    perms = H.rankings()
    ranking, pb = best_ranking(recs, t)
    if perms[pb["index"]] != ranking or best.m.ranking != ranking:
        problems.append("the best ranking is not hierarchy.json's")
    under_best = reading(best, btr, NB.EMPTY)
    if (under_best["share"], under_best["right"], under_best["halves"]) != \
            (pb["share"]["fraction"], pb["right"], pb["halves"]):
        problems.append(f"the best ranking decides {under_best['share']}, "
                        f"not hierarchy.json's {pb['share']['fraction']}")
    problems += [f"the best ranking's order: {p}" for p in installs(best, NB.EMPTY)]
    o = recs["declared"]["runs"][t]["every_declaration"]["orders"]["median"]
    g = recs["guard"]["runs"][t]
    if tuple(o["ranking"]) != run.m.ranking or o["index"] != plan.RANKING_INDEX[t]:
        problems.append("the ranking is not declared.json's")
    if perms[g["curve"][-1]["ranking"]] != run.m.ranking:
        problems.append("the ranking is not guard.json's last")
    if run.m.ranking != plan.DECLARED_RANKING[t]:
        problems.append("the ranking is not §1's")
    if sorted(run.m.candidates) != sorted(g["the_guard_at_the_end"]["rules"]):
        problems.append("the candidates are not guard.json's")
    keep = reading(run, tr, NB.EMPTY)
    if keep["share"] != o["share"]["fraction"]:
        problems.append(f"keep decides {keep['share']}, not {o['share']['fraction']}")
    if keep["halves"] != o["halves"]:
        problems.append(f"keep's halves are {keep['halves']}, not {o['halves']}")
    want = {q: v["fraction"] for q, v in o["recall"].items()}
    if keep["recall"] != want:
        problems.append(f"keep's recall is {keep['recall']}, not {want}")
    guard = reading(run, tr, every_unit(run))
    if guard["share"] != g["both"]["final"]["fraction"]:
        problems.append(f"the guard decides {guard['share']}, not {g['both']['final']['fraction']}")
    mv = moved(run, tr, NB.EMPTY, every_unit(run))
    end = g["the_guard_at_the_end"]
    for side in ("gained", "lost"):
        if mv[side] != end[side]:
            problems.append(f"the guard {side} {mv[side]}, not {end[side]}")
    mat = material(run)
    if mat != plan.MATERIAL[t]:
        diff = {k: mat[k] for k in mat if mat[k] != plan.MATERIAL[t].get(k)}
        problems.append(f"the material is not §1's: {diff}")
    return {"material": mat, "keep": keep, "guard": guard, "guard_moved": mv,
            "best": under_best, "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# The stand-in reviewers and the make-up of what the arms ask
# ---------------------------------------------------------------------------

def stand_in(run: Run, name: str) -> NS.Reviewer:
    """A reviewer that answers with keep's decision, or the guard's, at the
    ticket's cell: neither reads the truth."""
    S_ = NB.EMPTY if name == "keep" else every_unit(run)
    dec = run.b.decisions(S_)
    cell_of = run.m.cell_of
    return lambda p: ACTIONS[dec[cell_of[p]]]


def in_some_reach(built: NB.Built) -> set[int]:
    return set().union(*(st.reach for st in built.steps))


def bore_flags(b: NB.Builder, asked: Sequence[NS.Asked]) -> list[bool]:
    """For each answer, whether its ticket lay in no unit's reach when it was
    asked: in the configuration built from the answers before it."""
    return [a.cell not in in_some_reach(b.build(NB.tally(asked[:k])))
            for k, a in enumerate(asked)]


def bore_on_no_unit(b: NB.Builder, asked: Sequence[NS.Asked]) -> int:
    """The answers whose ticket lay in no unit's reach when they were asked."""
    return sum(bore_flags(b, asked))


def make_up(run: Run, arm: NS.Arm, kw: Sequence[bool]) -> dict[str, Any]:
    """What a chosen arm asked under a stand-in, at every budget."""
    m = run.m
    out: dict[str, Any] = {"stopped": arm.stopped}
    for k in plan.BUDGETS:
        first = arm.asked[:k]
        w = [m.cells[a.cell].weight for a in first]
        per_unit = Counter(m.units[u].name for u in arm.picks[:k])
        out[str(k)] = {
            "asked": len(first),
            "keyword": sum(1 for a in first if kw[a.cell]),
            "units_asked": len(per_unit),
            "per_unit": dict(sorted(per_unit.items(), key=lambda x: (-x[1], x[0]))),
            "weight": [min(w), statistics.median_low(w), max(w), sum(w)] if w else None,
            "yes": sum(1 for a in first if a.answer == "yes"),
            "set_aside": [m.units[u].name for u in sorted(arm.aside[k])]}
    out["bore_on_no_unit"] = bore_on_no_unit(run.b, arm.asked)
    return out


def first_question(run: Run, arm: NS.Arm, kw: Sequence[bool]) -> dict[str, Any] | None:
    if not arm.asked:
        return None
    a = arm.asked[0]
    return {"ticket": a.ticket, "cell": a.cell, "weight": run.m.cells[a.cell].weight,
            "keyword": kw[a.cell], "unit": run.m.units[arm.picks[0]].name,
            "about": a.about}


def drawn_make_up(run: Run, pool: NM.Pool, kind: str, kw: Sequence[bool]) -> dict[str, Any]:
    """Each draw's tickets in the keyword half, and in some unit's reach under
    keep, at every budget: neither reads an answer."""
    in_reach = in_some_reach(run.b.build(NB.tally([])))
    top = max(plan.BUDGETS)
    seqs = [[run.m.cell_of[p] for p in NS.sequence(pool, kind, d)[:top]]
            for d in range(plan.DRAWS)]
    out: dict[str, Any] = {}
    for k in plan.BUDGETS:
        kws = [sum(1 for c in cells[:k] if kw[c]) for cells in seqs]
        reach = [sum(1 for c in cells[:k] if c in in_reach) for cells in seqs]
        out[str(k)] = {"keyword": [min(kws), statistics.median(kws), max(kws)],
                       "in_a_reach_under_keep": [min(reach), statistics.median(reach), max(reach)]}
    return out


# ---------------------------------------------------------------------------
# NE-g2, for one run
# ---------------------------------------------------------------------------

def literals_in(path: Path) -> set[str]:
    """Every string literal in a module, docstrings included."""
    tree = ast.parse(path.read_text(), filename=str(path))
    return {n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str)}


def names_leaked(path: Path) -> list[str]:
    return sorted((esc_gates.names_in(path) | literals_in(path)) & FORBIDDEN)


def gate_ng2_run(run: Run) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    """The checks, the make-up, and the chosen arms under each stand-in."""
    problems: list[str] = []
    kw = cell_keyword(run)
    reviewers = {name: stand_in(run, name) for name in STAND_INS}
    arms: dict[str, dict[str, NS.Arm]] = {}
    make: dict[str, Any] = {"first": {}, "chosen": {}, "drawn": {}}
    for pool_name in plan.POOLS:
        pool = run.m.pools[pool_name]
        for kind in plan.KINDS:
            key = f"{pool_name}|{kind}"
            got = {name: NS.chosen(run.b, pool, kind, rv) for name, rv in reviewers.items()}
            arms[key] = got
            fresh = NB.Builder(run.m)
            again = NS.chosen(fresh, pool, kind, reviewers["guard"])
            if again.asked != got["guard"].asked or again.aside != got["guard"].aside:
                problems.append(f"{key}: the chosen arm asked or built otherwise the second time")
            t = NB.tally(got["guard"].asked[:plan.ROW_BUDGET])
            if NB.Builder(run.m).build(t).aside != run.b.build(t).aside:
                problems.append(f"{key}: the builder built otherwise the second time")
            for name, arm in got.items():
                bad = NS.replay(run.b, pool, arm, True)
                if bad:
                    problems.append(f"{key} under {name}: {bad[:3]}")
            firsts = {name: (a.asked[0].ticket, a.asked[0].about) if a.asked else None
                      for name, a in got.items()}
            if len(set(firsts.values())) != 1:
                problems.append(f"{key}: the first question depends on the reviewer")
            make["first"][key] = first_question(run, got["keep"], kw)
            make["chosen"][key] = {name: make_up(run, a, kw) for name, a in got.items()}
            make["drawn"][key] = drawn_make_up(run, pool, kind, kw)
            for d in range(plan.DRAWS):
                arm = NS.drawn(run.b, pool, kind, reviewers["guard"], d)
                bad = NS.replay(run.b, pool, arm, False)
                if bad:
                    problems.append(f"{key} draw {d}: {bad[:3]}")
                again = NS.drawn(NB.Builder(run.m), pool, kind, reviewers["guard"], d)
                if again.asked != arm.asked or again.aside != arm.aside:
                    problems.append(f"{key} draw {d}: two builds differ")
                seq = NS.sequence(pool, kind, d)
                if [a.ticket for a in arm.asked] != seq[:len(arm.asked)]:
                    problems.append(f"{key} draw {d}: its questions are not its sequence's")
    return {"problems": problems, "passes": not problems}, make, arms


# ---------------------------------------------------------------------------
# NE-g3, for one run
# ---------------------------------------------------------------------------

_PICK = {q: bytes.maketrans(bytes(range(256)),
                            bytes(ord("1") if x == q else ord("0") for x in range(256)))
         for q in list(range(len(ACTIONS))) + [NM.NONE]}


def point_codes(run: Run, dec: bytes) -> bytes:
    """Each point's queue code under a configuration's cell decisions."""
    return bytes(dec[c] for c in run.m.cell_of)


def mask_of(codes: bytes, q: int) -> int:
    return int(codes.translate(_PICK[q]), 2)


def engine_decides(engine: PriorityEngine) -> tuple[dict[str, int], int, int]:
    """What an engine decides at every point: each queue's points, its
    conflicts and the points it decides at all."""
    und = brows.undefeated_masks(engine)
    action = {r.rule_id: r.action for r in engine.rules}
    by: dict[str, int] = {}
    for rid, m in und.items():
        by[action[rid]] = by.get(action[rid], 0) | m
    one = two = 0
    for m in by.values():
        two |= one & m
        one |= m
    only = one & ~two
    return {q: m & only for q, m in by.items()}, two, one


def installs(run: Run, S_: frozenset[int]) -> list[str]:
    """A configuration's order, installed into a fresh rung 2 engine, accepts
    every edge, and the engine decides every point as the builder does."""
    order = run.b.order(S_)
    rules = {r.rule_id: r for r in run.engine.rules}
    eng = S.installed_in(order, {r: rules[r] for r in order}, run.space)
    problems = []
    if any(why != EDGE_OK for _, _, why in eng.edge_log):
        problems.append("an edge was refused")
    by, conflict, decided = engine_decides(eng)
    if conflict:
        problems.append(f"the engine leaves {conflict.bit_count()} points in conflict")
    codes = point_codes(run, run.b.decisions(S_))
    for i, q in enumerate(ACTIONS):
        if mask_of(codes, i) != by.get(q, 0):
            problems.append(f"the engine decides {q} elsewhere")
    if mask_of(codes, NM.NONE) != ((1 << run.m.n) - 1) & ~decided:
        problems.append("the engine decides points the builder leaves undecided")
    return problems


def reaches_inside(run: Run, built: NB.Built) -> list[str]:
    return [f"unit {run.m.units[st.unit].name}'s reach leaves its extension"
            for st in built.steps if not set(st.reach) <= run.m.unit_cells[st.unit]]


def gate_ng3_run(run: Run, arms: dict[str, dict[str, NS.Arm]]) -> dict[str, Any]:
    problems: list[str] = []
    configs = {NB.EMPTY, every_unit(run)}
    builds = [run.b.build(NB.tally([]))]
    for key, got in arms.items():
        for name, arm in got.items():
            for k in plan.BUDGETS:
                configs.add(arm.aside[k])
                builds.append(run.b.build(NB.tally(arm.asked[:k])))
    for u in range(len(run.m.units)):
        before = frozenset(range(u))
        if not set(run.b.reach(before, u)[0]) <= run.m.unit_cells[u]:
            problems.append(f"unit {run.m.units[u].name}'s reach leaves its extension")
    for built in builds:
        problems += reaches_inside(run, built)
    for S_ in sorted(configs, key=lambda s: (len(s), sorted(s))):
        for p in installs(run, S_):
            problems.append(f"{len(S_)} units set aside: {p}")
    every = NB.Tally(answered=Counter(), named={}, ruled_out={})
    keep = run.b.decisions(NB.EMPTY)
    for c in run.m.pool_cells():
        w = run.m.cells[c].weight
        every.answered[c] = w
        every.named[c] = Counter({ACTIONS[keep[c]]: w})
    if run.b.build(every).aside:
        problems.append("every point answered with keep's decision sets a unit aside")
    return {"configurations": len(configs), "problems": sorted(set(problems)),
            "passes": not problems}


# ---------------------------------------------------------------------------
# Every run, and the report
# ---------------------------------------------------------------------------

def check_run(tag: str) -> dict[str, Any]:
    run = load(tag)
    tr = truth_of(run)
    recs = records()
    best = load(tag, ranking=best_ranking(recs, tag)[0])
    btr = truth_of(best)
    g1 = gate_ng1_run(run, tr, recs, best, btr)
    g2, make, arms = gate_ng2_run(run)
    g3 = gate_ng3_run(run, arms)
    return {"tag": tag, "NE-g1": g1, "NE-g2": g2, "NE-g3": g3, "make_up": make}


def run_all(suite: bool = True, processes: int = len(plan.L_RUNS)) -> Checks:
    if processes > 1:
        with get_context("fork").Pool(min(processes, len(plan.L_RUNS))) as pool:
            pending = pool.map_async(check_run, plan.L_RUNS)
            tests = run_suite() if suite else {"ran": False, "passes": None}
            per_run = pending.get()
    else:
        tests = run_suite() if suite else {"ran": False, "passes": None}
        per_run = [check_run(t) for t in plan.L_RUNS]
    recs = gate_records(records())
    leaked = {Path(mod.__file__).name: names_leaked(Path(mod.__file__)) for mod in CHECKED}
    leaked = {k: v for k, v in leaked.items() if v}
    p1 = [f"{r['tag']}: {p}" for r in per_run for p in r["NE-g1"]["problems"]]
    p1 += recs["problems"]
    if tests["passes"] is False:
        p1.append("the suite is not green")
    p2 = [f"{r['tag']}: {p}" for r in per_run for p in r["NE-g2"]["problems"]]
    if leaked:
        p2.append(f"a module that reads no truth names it: {leaked}")
    p3 = [f"{r['tag']}: {p}" for r in per_run for p in r["NE-g3"]["problems"]]
    g1 = {"what": "the bases, the material and the comparators are the records'; the suite green",
          "runs": {r["tag"]: {k: v for k, v in r["NE-g1"].items()} for r in per_run},
          "records": recs, "suite": tests, "problems": p1, "passes": not p1}
    g2 = {"what": "the selections read no truth", "forbidden_names": leaked,
          "runs": {r["tag"]: r["NE-g2"] for r in per_run}, "problems": p2, "passes": not p2}
    g3 = {"what": "every configuration installs, and the builder decides as the engine",
          "runs": {r["tag"]: r["NE-g3"] for r in per_run}, "problems": p3, "passes": not p3}
    return Checks(g1, g2, g3, plan.gate_signature(), {r["tag"]: r["make_up"] for r in per_run})


def report(c: Checks) -> None:
    for name, g in (("NE-g1", c.ng1), ("NE-g2", c.ng2), ("NE-g3", c.ng3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g.get("problems", [])[:12]:
            print(f"        - {p}")
    s = c.ng1.get("suite", {})
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    g4 = c.ng4
    print(f"  NE-g4: {'PASS' if g4['passes'] else 'UNSIGNED'}  {g4['found']} "
          f"signature line(s), {g4['unsigned']} blank")
