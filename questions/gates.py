"""
`QU-g1` to `QU-g4` of `PLAN_QUESTIONS.md` §7: the blocking checks, all free.
They run before any record of the plan is written, and **any failure stops the
plan before a figure exists**. They were written and run before the signature,
so that a failure would become a fix to the draft rather than a signed
amendment.

  QU-g1  The bases, the material and the comparators are the records'. The
         suite is green. The bases are Stage C's (`corrections/shape.py`'s gate
         1). §1's material recomputes. The rankings' shares reproduce
         `hierarchy.json`'s: each run's best ranking with its share and ties,
         the blind rankings' least, median and most, the median of those that
         put `SECURITY_INCIDENT` first, the rankings the run's labels choose
         with their count, shares and labels right, and the stated, Borda,
         revealed and Stage C rankings. The declared ranking's share
         reproduces `declared.json`'s. The records hold §4's figures.
  QU-g2  The selections read no truth. Given the same answers, the chosen arm
         asks the same questions twice; every draw is the same built twice;
         every question asked was askable when it was asked; every top set is
         the scores' after its budget's answers, so the budgets nest; the
         chosen arm's first question is the same under two reviewers; and
         `select.py` names no truth, in a name or in a string literal.
  QU-g3  Every order installs. Every pulled order of every ranking puts every
         rule strictly inside another before it; the cells decide as the orders
         do, every ranking's right points read off its cells equal to the
         instance's; and each run's best ranking's order, installed into a
         fresh rung 2 engine, gives the share the instance reads.
  QU-g4  The signature (`questions/plan.py`). It does not block a dry run,
         which writes nothing; it blocks every write.

**What a dry run prints is pass or fail, figures already published, and the
selections' make-up under two stand-in reviewers that read no truth**: the
declared ranking's order and the stated rankings' Borda order, each answering
with the queue its order decides at the ticket's cell. §1 says why those are
counted before signature. No arm is answered by the hidden policy here.
"""

from __future__ import annotations

import ast
import json
import statistics
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from multiprocessing import get_context
from pathlib import Path
from typing import Any, Sequence

from corrections import ask as CA
from corrections import declared as CD
from corrections import plan as CP
from corrections import hierarchy as H
from corrections import shape as S
from escalations import gates as esc_gates
from harness.domain import ACTIONS
from manual import instrument as MI
from reuse.gates import run_suite

from . import candidates as C
from . import plan, select

SECURITY = "SECURITY_INCIDENT"
# The truth's names, and the record fields that carry it. The selection module
# reads none of them, in a name or in a string.
FORBIDDEN = esc_gates.TRUTH_NAMES | {
    "truth_rule", "correct", "proposal_action_correct", "predicted", "space_truth",
    "corpus_truth", "instrument", "labelled", "hidden_answer", "right"}
STAND_INS = ("declared", "borda")


@dataclass
class Checks:
    qg1: dict
    qg2: dict
    qg3: dict
    qg4: dict
    make_up: dict

    @property
    def blocking_pass(self) -> bool:
        return self.qg1["passes"] and self.qg2["passes"] and self.qg3["passes"]


# ---------------------------------------------------------------------------
# One run, prepared
# ---------------------------------------------------------------------------

@dataclass
class Run:
    tag: str
    space: Any
    record: dict
    base: C.Base
    inst: Any                      # the instance with the truth, for the shares
    perms: list
    dec: C.Decisions
    pools: dict
    board: select.Board
    codes: bytes                   # each point's true queue's code
    labels: list                   # the run's labels, (case, queue)


def prepare(tag: str) -> Run:
    space, masks = MI.space(), MI.space_truth()
    record, _session, _score = S.inputs(tag)
    b = C.base_of(tag, MI.final_engine(record), space)
    inst = S.instance(b.engine.rules, b.engine.ext, b.rules.inside, b.rules.around,
                      masks, space.n)
    perms = H.rankings()
    dec = C.decisions(b, perms, inst=inst, linear=True)
    return Run(tag=tag, space=space, record=record, base=b, inst=inst, perms=perms, dec=dec,
               pools=C.pools(b, space), board=C.board_of(b, dec),
               codes=C.queues_of_points(masks, space.n), labels=CA.labelled(record))


def queue_at(run: Run):
    codes = run.codes
    return lambda p: ACTIONS[codes[p]]


# ---------------------------------------------------------------------------
# §1's material, without the truth
# ---------------------------------------------------------------------------

def at(xs: Sequence[int], f: float) -> int:
    """The drafter's quantile: the sorted value at `int(f * len)`."""
    s = sorted(xs)
    return s[min(len(s) - 1, int(f * len(s)))]


def in_keyword(p: int, n: int, outside: int) -> bool:
    return not (outside >> (n - 1 - p)) & 1


def material(b: C.Base, pool: select.Pool, label_points: Sequence[int],
             outside: int, n: int) -> dict[str, Any]:
    covered = 0
    for m in b.engine.ext.values():
        covered |= m
    full = (1 << n) - 1
    kw = [in_keyword(p, n, outside) for p in pool.points]
    queues = [b.cells[c].queues for c in pool.cell]
    weights = [b.cells[c].weight for c in pool.cell]
    pool_cells = sorted(pool.by_cell)
    kw_cells = sorted({c for c, k in zip(pool.cell, kw) if k})
    pairs = []
    for x, y in combinations(ACTIONS, 2):
        both = [c for c, cell in enumerate(b.cells) if x in cell.queues and y in cell.queues]
        w = sum(b.cells[c].weight for c in both)
        if not w:
            continue
        held = set(both)
        wp = sum(b.cells[c].weight for c in pool_cells if c in held)
        tk = sum(1 for c in pool.cell if c in held)
        pairs.append((w, wp, tk, x, y))
    heaviest = max(pairs)
    distinct = sorted(set(label_points))
    return {
        "base": {"rules": len(b.engine.rules), "searched": len(b.searched),
                 "nested_pairs": sum(len(v) for v in b.rules.inside.values()),
                 "covered": (covered & full).bit_count(),
                 "contested": b.contested.bit_count(),
                 "contested_keyword": (b.contested & ~outside & full).bit_count(),
                 "cells": len(b.cells)},
        "pool": {"tickets": len(pool.points), "keyword": sum(kw),
                 "yes_no": sum(len(q) for q in queues),
                 "cells": len(pool_cells),
                 "weight": sum(b.cells[c].weight for c in pool_cells),
                 "keyword_cells": len(kw_cells),
                 "keyword_weight": sum(b.cells[c].weight for c in kw_cells),
                 "ticket_weight": [at(weights, .25), at(weights, .5), at(weights, .75),
                                   max(weights)],
                 "queues_contesting": dict(sorted(Counter(len(q) for q in queues).items())),
                 "by_queue": {q: sum(1 for qs in queues if q in qs) for q in ACTIONS}},
        "pairs": {
            "heaviest": [heaviest[3], heaviest[4], heaviest[0], heaviest[1], heaviest[2]],
            "unseen": [[x, y, w] for w, wp, _tk, x, y in sorted(pairs, reverse=True) if not wp],
            "security": {(y if x == SECURITY else x): [w, wp, tk]
                         for w, wp, tk, x, y in sorted(pairs, reverse=True)
                         if SECURITY in (x, y)}},
        "labels": {"labels": len(label_points), "tickets": len(distinct),
                   "contested": sum(1 for p in distinct if b.cell_of[p] >= 0),
                   "keyword": sum(1 for p in distinct if in_keyword(p, n, outside))},
    }


def label_points(run: Run) -> list[int]:
    corpus = MI.corpus()
    return [C.point_of(corpus[idx], run.space) for idx, _q in run.labels]


# ---------------------------------------------------------------------------
# The stand-in reviewers and the make-up of what the arms ask
# ---------------------------------------------------------------------------

def index_of(perms: Sequence[tuple[str, ...]], ranking: Sequence[str]) -> int:
    return perms.index(tuple(ranking))


def stand_in(run: Run, i: int):
    """A reviewer that answers with ranking `i`'s queue at the ticket's cell."""
    at_cell = [C.decision_of(run.dec, c, i) for c in range(len(run.base.cells))]
    cell_of = run.base.cell_of
    return lambda p: at_cell[cell_of[p]]


def stand_in_indices(run: Run) -> dict[str, int]:
    return {"declared": plan.REFERENCE[run.tag]["declared_index"],
            "borda": index_of(run.perms, plan.BORDA)}


def make_up(run: Run, pool: select.Pool, asked: Sequence[select.Asked]) -> dict[str, Any]:
    """What the first questions of an arm asked, at every budget, without the
    answers' source: tickets in the keyword half, distinct cells, questions at
    a cell `SECURITY_INCIDENT` contests, their cells' weights, the queues
    contesting them, and the *yes* among the yes or no."""
    n, outside, cells = run.base.n, MI.outside(), run.base.cells
    out = {}
    for k in plan.BUDGETS:
        first = asked[:k]
        w = [cells[a.cell].weight for a in first]
        out[str(k)] = {
            "asked": len(first),
            "keyword": sum(1 for a in first if in_keyword(a.point, n, outside)),
            "cells": len({a.cell for a in first}),
            "security": sum(1 for a in first if SECURITY in cells[a.cell].queues),
            "weight": [min(w), statistics.median_low(w), max(w), sum(w)] if w else None,
            "by_queue": {q: sum(1 for a in first if q in cells[a.cell].queues) for q in ACTIONS},
            "yes": sum(1 for a in first if a.answer == "yes")}
    return out


def unanimous(run: Run, pool: select.Pool) -> int:
    """The pool's tickets at which every ranking decides alike."""
    every = run.board.everyone
    alike = {c for c, parts in enumerate(run.board.split) if any(m == every for _, m in parts)}
    return sum(1 for c in pool.cell if c in alike)


def first_question(arm: select.Arm, run: Run) -> dict[str, Any] | None:
    if not arm.asked:
        return None
    a = arm.asked[0]
    cell = run.base.cells[a.cell]
    return {"ticket": a.ticket, "point": a.point, "cell": a.cell, "weight": cell.weight,
            "queues": list(cell.queues), "about": a.about}


# ---------------------------------------------------------------------------
# QU-g1, for one run
# ---------------------------------------------------------------------------

def frac(x: F) -> str:
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)


def share(right: int, n: int = plan.N_SPACE) -> str:
    return frac(F(right, n))


def uncontested_queue(run: Run, p: int, und: dict[str, int]) -> str | None:
    """The one queue every order decides at an uncontested point, or None where
    no rule matches."""
    b = run.base
    bit = C.bit(p, b.n)
    got = {b.action[r] for r, m in und.items() if m & bit}
    if len(got) > 1:
        raise ValueError(f"point {p} is contested")
    return next(iter(got)) if got else None


def by_its_labels(run: Run) -> dict[str, Any]:
    """The rankings the run's labels choose, read off the cells: a label agrees
    with the rankings that decide its queue at its point. Counted one a label,
    as `corrections/hierarchy.py` counts them."""
    corpus = MI.corpus()
    und = S.undefeated(run.base.engine.ext, run.base.rules.inside)
    scores = select.Scores(run.dec.n)
    for idx, q in run.labels:
        p = C.point_of(corpus[idx], run.space)
        c = run.base.cell_of[p]
        if c >= 0:
            agree = dict(run.dec.split[c]).get(q, 0)
        else:
            agree = scores.everyone if uncontested_queue(run, p, und) == q else 0
        scores.add(agree, 1)
    top = scores.top()
    ks = select.members(top, run.dec.n)
    return {"chosen": ks, "right": scores.score_of(ks[0]), "of": len(run.labels)}


def declared_votes(tag: str, which: str) -> Counter:
    rec = json.loads(CD.record_path().read_text())
    v: Counter = Counter()
    for row in rec["runs"][tag]["votes"][which]:
        a, b = row["pair"]
        if row["for_first"]:
            v[(a, b)] = row["for_first"]
        if row["for_second"]:
            v[(b, a)] = row["for_second"]
    return v


def median_share(rights: Sequence[int], n: int = plan.N_SPACE) -> F:
    s = sorted(rights)
    m = len(s)
    return F(s[(m - 1) // 2] + s[m // 2], 2 * n)


def gate_qg1_run(run: Run) -> dict[str, Any]:
    problems: list[str] = []
    ref = plan.REFERENCE[run.tag]
    right, n, perms = run.dec.right, plan.N_SPACE, run.perms
    if not S.stage_c(run.tag)["passes"]:
        problems.append("the bases are not Stage C's")
    mat = material(run.base, run.pools["arrivals"], label_points(run), MI.outside(), n)
    if plan.MATERIAL is None or mat != plan.MATERIAL[run.tag]:
        problems.append(f"the material is not §1's: {mat}")
    k = H.best_index(right)
    got = {"best": share(right[k]), "best_index": k,
           "ties": sum(1 for v in right if v == right[k])}
    blind = H.spread(right, n)
    got.update({"blind_least": blind["least"]["fraction"],
                "blind_median": blind["median"]["fraction"],
                "blind_most": blind["most"]["fraction"],
                "security_first_median": H.by_place(right, perms, n)["1"]["median"]["fraction"]})
    lab = by_its_labels(run)
    lr = [right[i] for i in lab["chosen"]]
    got.update({"labels_count": len(lab["chosen"]), "labels_median": frac(median_share(lr)),
                "labels_least": share(min(lr)), "labels_most": share(max(lr)),
                "labels_right": [lab["right"], lab["of"]]})
    kept = H.on_record()
    stated = [right[index_of(perms, x["ranking"])] for x in kept["stated"]]
    got.update({"stated_median": frac(median_share(stated)),
                "borda": share(right[index_of(perms, kept["borda"])]),
                "revealed": share(right[index_of(perms, kept["revealed"])]),
                "stage_c": share(right[index_of(perms, kept["stage_c"])])})
    for name, which in (("declared", "all"), ("declared_installed", CD.INSTALLED)):
        _top, ks = CD.chosen(declared_votes(run.tag, which), perms)
        got[name] = frac(median_share([right[i] for i in ks]))
        if name == "declared":
            got["declared_index"] = sorted(ks, key=lambda i: (right[i], i))[(len(ks) - 1) // 2]
    if tuple(kept["borda"]) != plan.BORDA:
        problems.append("the Borda ranking on record is not §1's")
    for key, v in got.items():
        if v != ref[key]:
            problems.append(f"{key}: {v}, not {ref[key]}")
    return {"material": mat, "reproduced": got, "problems": problems, "passes": not problems}


def held_by_records() -> dict[str, Any]:
    """§4's figures, read off the records that own them."""
    sh = json.loads(S.record_path().read_text())
    hi = json.loads(H.record_path().read_text())
    de = json.loads(CD.record_path().read_text())
    sc = json.loads(CP.score_path().read_text())
    out: dict[str, Any] = {}
    for t in plan.L_RUNS:
        lp, pb = hi["runs"][t]["loop"], hi["runs"][t]["loop"]["pulled"]
        bl = lp["by_its_labels"]
        last = sc["CR-g"]["curves"][t][-1]
        out[t] = {
            "at_once": sh["runs"][t]["at_once_median"]["record"]["fraction"],
            "best": pb["best"]["share"]["fraction"], "best_index": pb["best"]["index"],
            "ties": pb["best"]["rankings_at_it"],
            "blind_least": pb["blind"]["least"]["fraction"],
            "blind_median": pb["blind"]["median"]["fraction"],
            "blind_most": pb["blind"]["most"]["fraction"],
            "security_first_median": pb["by_place_of_security"]["1"]["median"]["fraction"],
            "labels_count": bl["rankings"], "labels_median": bl["shares"]["median"]["fraction"],
            "labels_least": bl["shares"]["least"]["fraction"],
            "labels_most": bl["shares"]["most"]["fraction"],
            "labels_right": [bl["labels"]["right"], bl["labels"]["of"]],
            "declared": de["runs"][t]["every_declaration"]["shares"]["median"]["fraction"],
            "declared_index": de["runs"][t]["every_declaration"]["orders"]["median"]["index"],
            "declared_installed": de["runs"][t]["installed_alone"]["shares"]["median"]["fraction"],
            "stated_median": lp["on_record"]["stated"]["pulled"]["median"]["fraction"],
            "borda": lp["on_record"]["rankings"]["borda"]["share"]["fraction"],
            "revealed": lp["on_record"]["rankings"]["revealed"]["share"]["fraction"],
            "stage_c": lp["on_record"]["rankings"]["stage_c"]["share"]["fraction"],
            "bound": lp["bound"]["share"]["fraction"],
            "waiting_best": lp["waiting"]["best"]["share"]["fraction"],
            "completed": sh["runs"][t]["loop"]["completed"]["share"]["fraction"],
            "with_the_truth": sh["runs"][t]["loop"]["with_the_truth"]["share"]["fraction"],
            "loop": last["loop"]["fraction"], "best_learner": last["best"]["fraction"]}
    out["catalogue"] = sc["CR-g"]["prior"]["0"]["space"]["fraction"]
    out["policy_best"] = hi["policy"]["pulled"]["best"]["share"]["fraction"]
    return out


def gate_records() -> dict[str, Any]:
    held = held_by_records()
    want = {**plan.REFERENCE, "catalogue": plan.CATALOGUE, "policy_best": plan.POLICY_BEST}
    problems = [f"{k}: the records hold {held[k]}, not {want[k]}"
                for k in want if held.get(k) != want[k]]
    return {"held": held, "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# QU-g2, for one run
# ---------------------------------------------------------------------------

def literals_in(path: Path) -> set[str]:
    """Every string literal in a module, docstrings included."""
    tree = ast.parse(path.read_text(), filename=str(path))
    return {n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str)}


def names_leaked(path: Path | None = None) -> list[str]:
    path = Path(select.__file__) if path is None else path
    return sorted((esc_gates.names_in(path) | literals_in(path)) & FORBIDDEN)


def nests(board: select.Board, arm: select.Arm) -> bool:
    """Every top set is the scores' after its budget's answers."""
    for k, top in arm.tops.items():
        if select.scored(board, arm.asked[:k]).top() != top:
            return False
    return True


def gate_qg2_run(run: Run) -> tuple[dict[str, Any], dict[str, Any]]:
    problems: list[str] = []
    who = stand_in_indices(run)
    reviewers = {name: stand_in(run, i) for name, i in who.items()}
    make: dict[str, Any] = {"stand_ins": who, "chosen": {}, "first": {}, "drawn_labels": {},
                            "unanimous": {}}
    for pool_name in plan.POOLS:
        pool = run.pools[pool_name]
        make["unanimous"][pool_name] = unanimous(run, pool)
        for kind in plan.KINDS:
            key = f"{pool_name}|{kind}"
            arms = {name: select.chosen(run.board, pool, kind, rv)
                    for name, rv in reviewers.items()}
            again = select.chosen(run.board, pool, kind, reviewers["declared"])
            if again.asked != arms["declared"].asked:
                problems.append(f"{key}: the chosen arm asked otherwise the second time")
            for name, arm in arms.items():
                bad = select.askable_throughout(run.board, pool, kind, arm.asked, True)
                if bad:
                    problems.append(f"{key} under {name}: {bad[:3]}")
                if not nests(run.board, arm):
                    problems.append(f"{key} under {name}: a top set is not its budget's")
            firsts = {name: (a.asked[0].ticket, a.asked[0].about) if a.asked else None
                      for name, a in arms.items()}
            if len(set(firsts.values())) != 1:
                problems.append(f"{key}: the first question depends on the reviewer")
            make["first"][key] = first_question(arms["declared"], run)
            make["chosen"][key] = {name: {"stopped": a.stopped,
                                          "make_up": make_up(run, pool, a.asked)}
                                   for name, a in arms.items()}
            for d in range(plan.DRAWS):
                arm = select.drawn(run.board, pool, kind, reviewers["declared"], d)
                bad = select.askable_throughout(run.board, pool, kind, arm.asked, False)
                if bad:
                    problems.append(f"{key} draw {d}: {bad[:3]}")
                if not nests(run.board, arm):
                    problems.append(f"{key} draw {d}: a top set is not its budget's")
                if kind == "label":
                    make["drawn_labels"].setdefault(pool_name, []).append(
                        make_up(run, pool, arm.asked))
            for d in (0, plan.DRAWS - 1):
                if select.sequence(run.board, pool, kind, d) != select.sequence(run.board, pool, kind, d):
                    problems.append(f"{key} draw {d}: two builds differ")
    return ({"stand_ins": who, "problems": problems, "passes": not problems}, make)


# ---------------------------------------------------------------------------
# QU-g3, for one run
# ---------------------------------------------------------------------------

def cell_right(run: Run) -> list[int]:
    """Every ranking's right points read off its cells: the instance's fixed
    points, and at each cell the points whose queue it decides."""
    rights = C.cell_rights(run.base, queue_at(run))
    scores = select.Scores(run.dec.n)
    scores.add(scores.everyone, run.inst.fixed)
    for c, parts in enumerate(run.dec.split):
        for q, m in parts:
            if rights[c][q]:
                scores.add(m, rights[c][q])
    return scores.values()


def gate_qg3_run(run: Run) -> dict[str, Any]:
    problems: list[str] = []
    if not run.dec.linear:
        problems.append("a pulled order puts a rule before one strictly inside it")
    if cell_right(run) != run.dec.right:
        problems.append("the cells do not decide as the orders do")
    k = H.best_index(run.dec.right)
    rules = {r.rule_id: r for r in run.base.engine.rules}
    if not S.installs(C.order_of(run.base, run.perms[k]), rules, run.inst, run.space):
        problems.append("the best ranking's order does not install")
    return {"problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# Every run, and the report
# ---------------------------------------------------------------------------

def check_run(tag: str) -> dict[str, Any]:
    run = prepare(tag)
    g1 = gate_qg1_run(run)
    g2, make = gate_qg2_run(run)
    g3 = gate_qg3_run(run)
    return {"tag": tag, "QU-g1": g1, "QU-g2": g2, "QU-g3": g3, "make_up": make}


def run_all(suite: bool = True, processes: int = len(plan.L_RUNS)) -> Checks:
    if processes > 1:
        with get_context("fork").Pool(min(processes, len(plan.L_RUNS))) as pool:
            pending = pool.map_async(check_run, plan.L_RUNS)
            tests = run_suite() if suite else {"ran": False, "passes": None}
            per_run = pending.get()
    else:
        tests = run_suite() if suite else {"ran": False, "passes": None}
        per_run = [check_run(t) for t in plan.L_RUNS]
    records = gate_records()
    leaked = names_leaked()
    p1 = [f"{r['tag']}: {p}" for r in per_run for p in r["QU-g1"]["problems"]]
    p1 += records["problems"]
    if tests["passes"] is False:
        p1.append("the suite is not green")
    p2 = [f"{r['tag']}: {p}" for r in per_run for p in r["QU-g2"]["problems"]]
    if leaked:
        p2.append(f"select.py names the truth: {leaked}")
    p3 = [f"{r['tag']}: {p}" for r in per_run for p in r["QU-g3"]["problems"]]
    g1 = {"what": "the bases, the material and the comparators are the records'; the suite green",
          "runs": {r["tag"]: r["QU-g1"] for r in per_run}, "records": records,
          "suite": tests, "problems": p1, "passes": not p1}
    g2 = {"what": "the selections read no truth", "forbidden_names": leaked,
          "runs": {r["tag"]: r["QU-g2"] for r in per_run}, "problems": p2, "passes": not p2}
    g3 = {"what": "every order installs, and the cells decide as the orders do",
          "runs": {r["tag"]: r["QU-g3"] for r in per_run}, "problems": p3, "passes": not p3}
    return Checks(g1, g2, g3, plan.gate_signature(), {r["tag"]: r["make_up"] for r in per_run})


def report(c: Checks) -> None:
    for name, g in (("QU-g1", c.qg1), ("QU-g2", c.qg2), ("QU-g3", c.qg3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g.get("problems", [])[:12]:
            print(f"        - {p}")
    s = c.qg1.get("suite", {})
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    g4 = c.qg4
    print(f"  QU-g4: {'PASS' if g4['passes'] else 'UNSIGNED'}  {g4['found']} "
          f"signature line(s), {g4['unsigned']} blank")
