"""
THE STAGE of `PLAN_QUESTIONS.md` §8: questions chosen to pick a ranking of the
queues for `PLAN_CORRECTIONS.md`'s three L final bases, scored. Zero API calls.

It refuses while §0 is unsigned, before it builds or measures anything; no flag
skips that. `--dry-run` runs `QU-g1` to `QU-g3`, prints the selections' make-up
under the two stand-in reviewers, and writes nothing. Then, for each run, in a
process of its own:

  1. every ranking's share, and its decision at every cell, as `QU-g1` built
     them;
  2. the reviewer, from `manual.instrument.space_truth()`, handed to the
     selection module as a function from a point to a queue;
  3. for each pool and kind, the chosen arm and the 25 draws, each read at 10,
     50, 100 and 251;
  4. the readings of `QU-g`: every top set on the space and on the arrivals,
     with the asked tickets apart; the answers it contradicts; what it holds;
     the selections' make-up; the headroom; the run's labels weighted; one
     ranking out of each top set; `PLAN_RANKED.md`'s last ranking.

Then `QU-a` to `QU-f`, each with §0's label.

Surfaces: the exhaustive space, 134,400 points, for every row; the corpus's
2,000 arrivals reported beside, with the asked tickets apart.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure here existed; the
gate is what says so.

    python3 -m questions.score --dry-run           # QU-g1..QU-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m questions.score    # QU-a to QU-f, and the readings of QU-g
"""

from __future__ import annotations

import json
import statistics
import sys
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from multiprocessing import get_context
from typing import Any, Sequence

from corrections import hierarchy as H
from corrections import shape as S
from harness.domain import ACTIONS
from harness.provenance import describe, environment
from manual import instrument as MI

from . import candidates as C
from . import gates, plan, select

SECURITY = "SECURITY_INCIDENT"
share = H.frac
LINES = {"QU-a": plan.QU_A_LINE, "QU-b": plan.QU_B_LINE, "QU-d": plan.QU_D_LINE,
         "QU-e": plan.QU_E_LINE, "QU-f": plan.QU_F_LINE}


# ---------------------------------------------------------------------------
# What every order decides, read with the truth
# ---------------------------------------------------------------------------

@dataclass
class Context:
    fixed_queue: bytes             # each uncontested point's queue; 255 where no rule matches
    arrivals: Counter              # each point's count among the 2,000 arrivals
    space: list[int]               # every ranking's right points over the space
    space_kw: list[int]            # in the keyword half
    space_out: list[int]           # outside it
    arr: list[int]                 # every ranking's right arrivals
    arr_kw: list[int]
    arr_out: list[int]
    n_kw: int                      # the keyword half's points
    arr_n_kw: int                  # the arrivals in it
    cell_counts: list[dict[str, int]]  # each cell's points by their queue
    fixed_right: Counter           # the uncontested points decided right, by queue code
    total: Counter                 # every point, by its queue code
    pref: list[int]                # the declared votes each ranking orders as they go
    sec_first: int                 # the rankings that put SECURITY_INCIDENT first
    am_above_t3: int               # those that put ACCOUNT_MANAGER above T3_ENGINEERING
    recall_cache: dict[int, dict[str, Any]]


def fixed_queues(run: gates.Run) -> bytes:
    """Each uncontested point's one queue, which every order decides there."""
    b = run.base
    out = bytearray([255]) * b.n
    for r, m in S.undefeated(b.engine.ext, b.rules.inside).items():
        q = C.CODE[b.action[r]]
        for p in C.points_of(m, b.n):
            if b.cell_of[p] >= 0:
                continue
            if out[p] not in (255, q):
                raise ValueError(f"{run.tag}: point {p} is uncontested under two queues")
            out[p] = q
    return bytes(out)


def tally(run: gates.Run, fixed_queue: bytes, mult: dict[int, int]) -> list[int]:
    """Every ranking's right count over a multiset of points: the points every
    order decides alike, and at each cell those whose queue it decides."""
    b, codes = run.base, run.codes
    fixed = 0
    per_cell: dict[int, Counter] = {}
    for p, k in mult.items():
        c = b.cell_of[p]
        if c < 0:
            if fixed_queue[p] == codes[p]:
                fixed += k
        else:
            per_cell.setdefault(c, Counter())[codes[p]] += k
    scores = select.Scores(run.dec.n)
    if fixed:
        scores.add(scores.everyone, fixed)
    for c in sorted(per_cell):
        parts = dict(run.dec.split[c])
        for code, k in sorted(per_cell[c].items()):
            m = parts.get(ACTIONS[code], 0)
            if m:
                scores.add(m, k)
    return scores.values()


def preferences(tag: str, perms: Sequence[tuple[str, ...]]) -> list[int]:
    """The votes of `declared.json`'s `votes.all` each ranking orders as they go."""
    votes = gates.declared_votes(tag, "all")
    out = []
    for perm in perms:
        pos = {q: k for k, q in enumerate(perm)}
        out.append(sum(v for (a, b), v in votes.items() if pos[a] < pos[b]))
    return out


def context(run: gates.Run) -> Context:
    b, n = run.base, run.base.n
    fq = fixed_queues(run)
    outside = MI.outside()
    keyword = [p for p in range(n) if gates.in_keyword(p, n, outside)]
    space = tally(run, fq, {p: 1 for p in range(n)})
    if space != run.dec.right:
        raise ValueError(f"{run.tag}: the cells and the fixed points do not add up to the shares")
    fixed_right = Counter(run.codes[p] for p in range(n)
                          if b.cell_of[p] < 0 and fq[p] == run.codes[p])
    if sum(fixed_right.values()) != run.inst.fixed:
        raise ValueError(f"{run.tag}: the fixed points are not the instance's")
    arrivals = Counter(C.point_of(case, run.space) for case in MI.corpus())
    arr_kw = {p: k for p, k in arrivals.items() if gates.in_keyword(p, n, outside)}
    space_kw = tally(run, fq, {p: 1 for p in keyword})
    arr, arr_kw_right = tally(run, fq, dict(arrivals)), tally(run, fq, arr_kw)
    sec = am = 0
    for i, perm in enumerate(run.perms):
        if perm[0] == SECURITY:
            sec |= 1 << i
        if perm.index("ACCOUNT_MANAGER") < perm.index("T3_ENGINEERING"):
            am |= 1 << i
    return Context(
        fixed_queue=fq, arrivals=arrivals, space=space, space_kw=space_kw,
        space_out=[s - k for s, k in zip(space, space_kw)],
        arr=arr, arr_kw=arr_kw_right, arr_out=[a - k for a, k in zip(arr, arr_kw_right)],
        n_kw=len(keyword), arr_n_kw=sum(arr_kw.values()),
        cell_counts=C.cell_rights(b, gates.queue_at(run)),
        fixed_right=fixed_right, total=Counter(run.codes),
        pref=preferences(run.tag, run.perms), sec_first=sec, am_above_t3=am,
        recall_cache={})


# ---------------------------------------------------------------------------
# One top set, read
# ---------------------------------------------------------------------------

def spread(values: Sequence[int], ms: Sequence[int], denom: int) -> dict[str, Any] | None:
    if not ms or not denom:
        return None
    xs = sorted(values[i] for i in ms)
    m = len(xs)
    return {"least": share(F(xs[0], denom)),
            "median": share(F(xs[(m - 1) // 2] + xs[m // 2], 2 * denom)),
            "most": share(F(xs[-1], denom))}


def recall(run: gates.Run, ctx: Context, i: int) -> dict[str, Any]:
    """Every queue's recall over the space under ranking `i`'s order."""
    if i not in ctx.recall_cache:
        right = Counter(ctx.fixed_right)
        for c in range(len(run.base.cells)):
            q = C.decision_of(run.dec, c, i)
            right[C.CODE[q]] += ctx.cell_counts[c][q]
        ctx.recall_cache[i] = {q: share(F(right[C.CODE[q]], ctx.total[C.CODE[q]]))
                               for q in ACTIONS if ctx.total[C.CODE[q]]}
    return ctx.recall_cache[i]


def one_ranking(run: gates.Run, ctx: Context, i: int) -> dict[str, Any]:
    n_out = plan.N_SPACE - ctx.n_kw
    arr_n = sum(ctx.arrivals.values())
    return {"index": i, "ranking": list(run.perms[i]),
            "space": share(F(ctx.space[i], plan.N_SPACE)),
            "keyword": share(F(ctx.space_kw[i], ctx.n_kw)),
            "outside": share(F(ctx.space[i] - ctx.space_kw[i], n_out)),
            "arrivals": share(F(ctx.arr[i], arr_n))}


def reading(run: gates.Run, ctx: Context, top: int, answers: Sequence[select.Asked] | None,
            keep: bool = False, full: bool = True) -> dict[str, Any]:
    """A top set, read whole on both surfaces, and the answers it contradicts.
    A draw's is read without the rankings' names, the recall and the arrivals
    split by the keyword, which the chosen arms' readings carry."""
    n = run.dec.n
    ms = select.members(top, n)
    n_out = plan.N_SPACE - ctx.n_kw
    arr_n = sum(ctx.arrivals.values())
    med = sorted(ms, key=lambda i: (ctx.space[i], i))[(len(ms) - 1) // 2]
    pick = max(ms, key=lambda i: (ctx.pref[i], -i))
    out: dict[str, Any] = {
        "size": len(ms),
        "space": spread(ctx.space, ms, plan.N_SPACE),
        "keyword": spread(ctx.space_kw, ms, ctx.n_kw),
        "outside": spread(ctx.space_out, ms, n_out),
        "arrivals": spread(ctx.arr, ms, arr_n),
        "holds": {"security_first": (top & ctx.sec_first).bit_count(),
                  "account_manager_above_t3": (top & ctx.am_above_t3).bit_count()},
    }
    if full:
        out.update({
            "arrivals_keyword": spread(ctx.arr_kw, ms, ctx.arr_n_kw),
            "arrivals_outside": spread(ctx.arr_out, ms, arr_n - ctx.arr_n_kw),
            "median_ranking": {**one_ranking(run, ctx, med), "recall": recall(run, ctx, med)},
            "declared_pick": {**one_ranking(run, ctx, pick), "votes": ctx.pref[pick]}})
    else:
        out.update({
            "median_ranking": {"index": med, "space": share(F(ctx.space[med], plan.N_SPACE))},
            "declared_pick": {"index": pick, "space": share(F(ctx.space[pick], plan.N_SPACE)),
                              "votes": ctx.pref[pick]}})
    if answers is not None:
        board = run.board
        weight = sum(board.weight[a.cell] for a in answers)
        agreed = select.scored(board, answers)
        if answers and agreed.top() != top:
            raise ValueError(f"{run.tag}: a top set is not its answers'")
        against = select.Scores(n)
        for a in answers:
            against.add(board.everyone & ~select.agreeing(board, a), 1)
        vals = against.values()
        counts = sorted(vals[i] for i in ms) if answers else [0]
        asked = {a.point: ctx.arrivals[a.point] for a in answers if a.point in ctx.arrivals}
        apart = tally(run, ctx.fixed_queue, asked) if asked else [0] * n
        left = arr_n - sum(asked.values())
        out["contradicted"] = {
            "weight": weight - (agreed.score_of(ms[0]) if answers else 0),
            "of_weight": weight,
            "answers": {"least": counts[0], "median": statistics.median(counts),
                        "most": counts[-1]},
            "of": len(answers)}
        out["arrivals_apart"] = {
            "asked_tickets": len(asked), "asked_arrivals": sum(asked.values()),
            "shares": spread([a - b for a, b in zip(ctx.arr, apart)], ms, left)}
    if keep and len(ms) <= 100:
        out["members"] = ms
    return out


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------

def asked_rows(asked: Sequence[select.Asked]) -> list[list[Any]]:
    return [[a.ticket, a.point, a.cell, a.about, a.answer] for a in asked]


def read_arm(run: gates.Run, ctx: Context, pool: select.Pool, arm: select.Arm,
             chosen: bool) -> dict[str, Any]:
    return {"budgets": {str(k): reading(run, ctx, arm.tops[k], arm.asked[:k],
                                        keep=chosen, full=chosen)
                        for k in plan.BUDGETS},
            "make_up": gates.make_up(run, pool, arm.asked)}


def stage_run(tag: str) -> dict[str, Any]:
    t0 = time.time()
    run = gates.prepare(tag)
    ctx = context(run)
    codes = run.codes

    def reviewer(p: int) -> str:
        return ACTIONS[codes[p]]

    arms: dict[str, Any] = {}
    for pool_name in plan.POOLS:
        pool = run.pools[pool_name]
        for kind in plan.KINDS:
            arm = select.chosen(run.board, pool, kind, reviewer)
            chosen = read_arm(run, ctx, pool, arm, chosen=True)
            chosen.update({"stopped": arm.stopped, "asked": asked_rows(arm.asked)})
            drawn = [read_arm(run, ctx, pool, select.drawn(run.board, pool, kind, reviewer, d),
                              chosen=False)
                     for d in range(plan.DRAWS)]
            arms[f"{pool_name}|{kind}"] = {"chosen": chosen, "drawn": drawn}

    pool = run.pools["arrivals"]
    whole = [select.asked_of(pool, t, "label", None, reviewer) for t in range(len(pool.points))]
    best = H.best_index(run.dec.right)
    ceiling = run.board.everyone
    for c in sorted(pool.by_cell):
        ceiling &= dict(run.dec.split[c])[C.decision_of(run.dec, c, best)]
    labels = select.Scores(run.dec.n)
    corpus = MI.corpus()
    contested = 0
    for idx, q in run.labels:
        c = run.base.cell_of[C.point_of(corpus[idx], run.space)]
        if c >= 0:
            contested += 1
            labels.add(dict(run.dec.split[c]).get(q, 0), run.base.cells[c].weight)
    return {
        "tag": tag,
        "arms": arms,
        "headroom": {
            "whole_pool_labelled": reading(run, ctx, select.scored(run.board, whole).top(), whole),
            "pool_ceiling": reading(run, ctx, ceiling, None),
            "best": one_ranking(run, ctx, best)},
        "labels_weighted": {"labels": len(run.labels), "contested": contested,
                            "note": "a label at an uncontested ticket moves no ranking against another",
                            "top_set": reading(run, ctx, labels.top(), None)},
        "ranked_last": {**one_ranking(run, ctx, gates.index_of(run.perms, plan.RANKED_LAST)),
                        "recall": recall(run, ctx, gates.index_of(run.perms, plan.RANKED_LAST))},
        "unanimous": {name: gates.unanimous(run, p) for name, p in run.pools.items()},
        "seconds": round(time.time() - t0, 1),
    }


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def value_of(top: dict[str, Any], key: str) -> F:
    return F(top["space"][key]["fraction"])


def verdicts(runs: dict[str, Any]) -> dict[str, Any]:
    rows = {}
    for row in plan.ROWS:
        pool, kind = plan.ROW_ARM[row]
        k = str(plan.ROW_BUDGET[row])
        per: dict[str, Any] = {}
        for t in plan.ROW_RUNS[row]:
            arm = runs[t]["arms"][f"{pool}|{kind}"]
            top = arm["chosen"]["budgets"][k]
            value = value_of(top, "median")
            if row == "QU-c":
                draws = [value_of(d["budgets"][k], "median") for d in arm["drawn"]]
                line = statistics.median(draws)
                thin = min(draws) <= value <= max(draws)
                per[t] = {"value": share(value), "line": share(line),
                          "draws": {"least": share(min(draws)), "most": share(max(draws))},
                          "holds": value > line, "thin": thin}
            else:
                line = LINES[row][t]
                thin = value_of(top, "least") <= line <= value_of(top, "most")
                per[t] = {"value": share(value), "line": share(line),
                          "top_set": {"size": top["size"], "least": top["space"]["least"],
                                      "most": top["space"]["most"]},
                          "holds": value > line, "thin": thin}
        holds = all(p["holds"] for p in per.values())
        if holds:
            thin = any(p["thin"] for p in per.values())
        else:
            thin = all(p["thin"] for p in per.values() if not p["holds"])
        rows[row] = {"verdict": "holds" if holds else "refuted", "holds": holds, "thin": thin,
                     "pool": pool, "kind": kind, "budget": int(k),
                     "holds_at": ">", "per_run": per}
    return rows


# ---------------------------------------------------------------------------
# The dry run's print of what the arms ask under the stand-ins
# ---------------------------------------------------------------------------

def print_make_up(checks: gates.Checks) -> None:
    print("\n  The selections' make-up under the stand-in reviewers, which read no truth:")
    for tag, make in checks.make_up.items():
        print(f"\n  {tag}  stand-ins {make['stand_ins']}  "
              f"tickets every ranking decides alike: {make['unanimous']}")
        for key, first in make["first"].items():
            print(f"    {key:<16} first question: {first}")
        for key, arms in make["chosen"].items():
            for who, arm in arms.items():
                for k, m in arm["make_up"].items():
                    w = m["weight"]
                    print(f"    {key:<16} {who:<8} {k:>3}: asked {m['asked']:>3}  "
                          f"keyword {m['keyword']:>3}  cells {m['cells']:>3}  "
                          f"security {m['security']:>3}  weight {w}  yes {m['yes']:>3}  "
                          f"stopped {arm['stopped']}")
        for pool_name, draws in make["drawn_labels"].items():
            for k in map(str, plan.BUDGETS):
                kw = [d[k]["keyword"] for d in draws]
                se = [d[k]["security"] for d in draws]
                ws = [d[k]["weight"][3] for d in draws]
                print(f"    drawn labels {pool_name:<8} {k:>3}: keyword {min(kw)}-{max(kw)} "
                      f"(median {statistics.median(kw)})  security {min(se)}-{max(se)} "
                      f"(median {statistics.median(se)})  weight {min(ws)}-{max(ws)} "
                      f"(median {statistics.median(ws)})")


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("questions/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_QUESTIONS.md — QUESTIONS CHOSEN TO PICK A RANKING OF THE QUEUES")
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
              + "  ".join(f"{t} {p['value']['value']} vs {p['line']['value']}"
                          for t, p in r["per_run"].items()))
    plan.OUT.mkdir(exist_ok=True)
    plan.SCORE_PATH.write_text(json.dumps({
        "_env": environment(draws=plan.DRAWS, draw_seed=plan.DRAW_SEED,
                            budgets=list(plan.BUDGETS), construction=plan.CONSTRUCTION),
        "what": "questions chosen to pick a ranking of the queues for PLAN_CORRECTIONS.md's "
                "three L final bases, answered by the hidden policy, beside drawn questions",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any figure here existed",
        "surface": "the exhaustive space, 134,400 points, for every row; the corpus's 2,000 "
                   "arrivals beside, with the asked tickets apart",
        "gates": {"QU-g1": checks.qg1, "QU-g2": checks.qg2, "QU-g3": checks.qg3,
                  "QU-g4": checks.qg4},
        "stand_in_make_up": checks.make_up,
        "rows": rows,
        "comparators": checks.qg1["records"]["held"],
        "runs": runs,
        "seconds": round(time.time() - t0, 1),
    }, indent=1) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
