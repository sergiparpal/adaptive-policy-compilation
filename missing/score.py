"""
Stage C of `PLAN_MISSING.md`: scoring, and the six adjudications (§10). **Free,
and gated**: it refuses while §0 is unsigned, because what the gate protects is
the order of events, not money (§11 of the plan).

THE ROWS ARE §0's, AND ALL OF THEIR TERMS ARE SETTLED THERE, NOT HERE.

  MS-a  `whole_X` over v1m's runs pooled, less `whole_X` over v1n's runs pooled;
        holds at or above 1/5. No value if either arm's runs hold fewer than
        `plan.MS_A_MIN` right-queue first-call drafts at the impasses of `D×`
        between them.
  MS-b  `whole_29`, the same at the catch-all's impasses; holds strictly below
        1/5. No value under `plan.MS_B_MIN`, the same way.
  MS-c  the median over v1m's runs of `space(B)`, less the median over v1n's;
        holds at or above 1/100.
  MS-d  the median over v1n's runs of `space(B)`, less the median over v1m's;
        holds at or below 1/40.
  MS-e  the median over v1m's runs of `impasses(r)`, over the median over v1n's;
        holds at or below 3/4. No value when v1n's median is 0, which §0 says
        cannot happen, since case 0 meets the empty base.
  MS-f  `born_D` over v1m's runs pooled; holds at or above 3/4. No value if v1m's
        runs hold fewer than `plan.MS_F_MIN` whole first-call drafts at the
        defaults' impasses between them.

Every statistic is a fraction of counts, compared with its line exactly. A row
that reads an arm with fewer than two runs has no value. A row with no value is
written `unadjudicable`, `reasoned_loop/score.py`'s word, which
`tests/test_prose_tables.py` reads.

THIN, as §0 sets it. A verdict on medians is thin when any one run of an arm the
row reads, put in place of its arm's median, puts the statistic on the other side
of its line. A verdict on a pooled share is thin when leaving out any one run of
an arm the row reads puts it on the other side. A run whose leaving out empties an
arm's denominator is passed over, as `PLAN_IMPASSE.md`'s `IM-b` was read, and a
row's minimum decides whether it has a value, not whether it is thin. Each row
records `thin_by`, the arms one of whose runs turns its verdict, so that a verdict
thin both ways shows.

A DRAFT THE DSL REFUSES is classed *no rule* (§6.21): every reading here reads a
record through `missing/references.py`'s `classable`, which leaves a record that
holds no such draft as it is. `space(B)`, the recall and `refused(r)` are
`placement/score.py`'s, called; `whole_X`, `whole_29`, `born_D`, `whole_I` and
`impasses` are `missing/references.py`'s.

`MS-g` is reported and adjudicates nothing.

    python3 -m missing.score --dry-run   # the checks; writes nothing
    PYTHONHASHSEED=0 python3 -m missing.score
"""

from __future__ import annotations

import argparse
import collections
import json
import sys
from fractions import Fraction
from typing import Any, Callable

from harness.provenance import describe, environment

from blind import rows as brows
from channel import score as ch_score
from impasse import lost as IL
from impasse import references as IR
from impasse import plan as im_plan
from impasse import score as im_score
from manual import instrument as MI
from placement import cost as PC
from placement import score as pl_score
from reasoned_loop import references as rl_refs
from reasoned_loop import score as rl_score
from whole import references as W
from whole import score as wh_score

from . import gates, plan, references as R

F = Fraction
HOLDS, REFUTED, NO_VALUE = rl_score.HOLDS, rl_score.REFUTED, rl_score.NO_VALUE
frac = rl_score.frac
median = rl_score.median
firsts_by_queue = im_score.firsts_by_queue


def holds(rid: str, x: Fraction) -> bool:
    """§0's side of the line, as `plan.SIDES` gives it."""
    line, side = plan.LINES[rid], plan.SIDES[rid]
    if side == ">=":
        return x >= line
    if side == "<=":
        return x <= line
    if side == "<":
        return x < line
    raise ValueError(f"no side {side!r} for {rid}")


# ---------------------------------------------------------------------------
# One run, read
# ---------------------------------------------------------------------------

def read_run(record: dict) -> dict[str, Any]:
    """`placement.score.read_run`, and this plan's statistics of the run, over
    the record as `classable` gives it."""
    rec = R.classable(record)
    got = pl_score.read_run(rec)
    drafts = R.drafts_of(rec)
    x, c29, bd = R.at_the_crossing(drafts), R.at_the_catch_all(drafts), \
        R.born_at_the_defaults(drafts)
    imp = R.counted(R.at(drafts, plan.IMPASSE))
    got.update({"drafts": drafts,
                "whole_X_counts": x, "whole_X": R.share(x),
                "whole_29_counts": c29, "whole_29": R.share(c29),
                "born_D_counts": bd, "born_D": R.share(bd),
                "whole_I_counts": imp, "whole_I": R.share(imp),
                "impasses": R.impasses(rec), "rep": record.get("rep"),
                "refused_by_the_dsl": R.refused_drafts(record)})
    return got


# ---------------------------------------------------------------------------
# The six rows
# ---------------------------------------------------------------------------

def verdict(rid: str, value: Fraction | None, thin_by: list[str], why: str | None,
            **parts) -> dict[str, Any]:
    line, at = plan.LINES[rid], plan.SIDES[rid]
    if value is None:
        return {"verdict": NO_VALUE, "why": why, "value": None, "line": frac(line),
                "holds_at": at, "thin": False, "thin_by": [], **parts}
    return {"verdict": HOLDS if holds(rid, value) else REFUTED, "value": frac(value),
            "line": frac(line), "holds_at": at, "thin": bool(thin_by), "thin_by": thin_by,
            "why": None, **parts}


def median_row(rid: str, values: dict[str, list[Fraction]],
               stat: Callable[[dict[str, Fraction]], Fraction | None]
               ) -> tuple[Fraction | None, list[str]]:
    """The statistic over the arms' medians, and the arms one of whose runs, put
    in place of its arm's median, puts it on the other side of the line."""
    meds = {a: median(xs) for a, xs in values.items()}
    v = stat(meds)
    if v is None:
        return None, []
    thin_by = []
    for a, xs in values.items():
        if any((w := stat({**meds, a: x})) is not None and holds(rid, w) != holds(rid, v)
               for x in xs):
            thin_by.append(a)
    return v, thin_by


def ratio(m: dict[str, Fraction]) -> Fraction | None:
    return m["v1m"] / m["v1n"] if m["v1n"] else None


ROWS: dict[str, tuple[tuple[str, ...], str, Callable]] = {
    "MS-c": (("v1n", "v1m"), "space", lambda m: m["v1m"] - m["v1n"]),
    "MS-d": (("v1n", "v1m"), "space", lambda m: m["v1n"] - m["v1m"]),
    "MS-e": (("v1n", "v1m"), "impasses", ratio),
}
POOLED: dict[str, tuple[tuple[str, ...], str, str]] = {
    "MS-a": (("v1n", "v1m"), "whole_X_counts",
             "right-queue first-call drafts at the impasses of D×"),
    "MS-b": (("v1n", "v1m"), "whole_29_counts",
             "right-queue first-call drafts at the catch-all's impasses"),
    "MS-f": (("v1m",), "born_D_counts", "whole first-call drafts at the defaults' impasses"),
}
ALL_ROWS = ("MS-a", "MS-b", "MS-c", "MS-d", "MS-e", "MS-f")


def pooled_value(counts: dict[str, list[list[int]]]) -> Fraction | None:
    """One arm's pooled share, or v1m's less v1n's; None when an arm's runs have
    no denominator."""
    shares = {}
    for a, cs in counts.items():
        of = sum(c[1] for c in cs)
        if not of:
            return None
        shares[a] = F(sum(c[0] for c in cs), of)
    return shares["v1m"] - shares["v1n"] if len(shares) == 2 else shares["v1m"]


def pooled_row(rid: str, runs: dict[str, list[dict]]) -> dict[str, Any]:
    """`MS-a`, `MS-b` and `MS-f`: the share pooled over each arm's runs, thin
    when leaving any one run of an arm out puts it on the other side of the
    line."""
    arms, key, what = POOLED[rid]
    counts = {a: [list(r[key]) for r in runs[a]] for a in arms}
    per_run = {a: [[r["rep"], c] for r, c in zip(runs[a], counts[a])] for a in arms}
    pooled = {a: [sum(c[0] for c in counts[a]), sum(c[1] for c in counts[a])] for a in arms}
    short = [a for a in arms if len(counts[a]) < 2]
    if short:
        return verdict(rid, None, [], f"arm(s) {short} with fewer than two runs",
                       per_run=per_run, pooled=pooled)
    few = [a for a in arms if pooled[a][1] < plan.MINIMA[rid]]
    if few:
        return verdict(rid, None, [], f"arm(s) {few} with fewer than {plan.MINIMA[rid]} "
                                      f"{what}", per_run=per_run, pooled=pooled)
    v = pooled_value(counts)
    thin_by = []
    for a in arms:
        for k in range(len(counts[a])):
            w = pooled_value({**counts, a: counts[a][:k] + counts[a][k + 1:]})
            if w is not None and holds(rid, w) != holds(rid, v):
                thin_by.append(a)
                break
    return verdict(rid, v, thin_by, None, per_run=per_run, pooled=pooled)


def row(rid: str, runs: dict[str, list[dict]]) -> dict[str, Any]:
    if rid in POOLED:
        return pooled_row(rid, runs)
    arms, key, stat = ROWS[rid]
    vals = {a: [F(r[key]) for r in runs[a] if r[key] is not None] for a in arms}
    per_run = {a: [None if r[key] is None else str(F(r[key])) for r in runs[a]] for a in arms}
    short = [a for a in arms if len(vals[a]) < 2]
    if short:
        return verdict(rid, None, [], f"arm(s) {short} with fewer than two runs with a "
                                      f"value of {key}", per_run=per_run)
    v, thin_by = median_row(rid, vals, stat)
    if v is None:
        return verdict(rid, None, [], "v1n's median impasses(r) is 0", per_run=per_run)
    return verdict(rid, v, thin_by, None, per_run=per_run)


# ---------------------------------------------------------------------------
# MS-g, reported
# ---------------------------------------------------------------------------

def paired(runs: dict[str, list[dict]], key: str, op: Callable) -> list[list[Any]]:
    """Run `k` of v1m against run `k` of v1n, under the draws both read."""
    by = {a: {r["rep"]: r for r in runs[a]} for a in plan.ARMS}
    out = []
    for k in sorted(set(by["v1n"]) & set(by["v1m"])):
        a, b = by["v1m"][k][key], by["v1n"][k][key]
        got = None if a is None or b is None else op(F(a), F(b))
        out.append([k, None if got is None else str(got)])
    return out


def rare_by_cause(record: dict, drafts: list[dict]) -> dict[str, Any]:
    """The rare queues' escalated tickets by cause, by draft class and by
    verdict."""
    truth = {r["idx"]: r["truth"] for r in record["records"]}
    out = {}
    for q in rl_refs.RARE:
        mine = [d for d in drafts if truth.get(d["idx"]) == q]
        out[q] = {k: dict(sorted(collections.Counter(str(d[k]) for d in mine).items()))
                  for k in ("cause", "class", "verdict")}
    return out


def summary_of(got: dict[str, Any], rec: dict[str, Any]) -> dict[str, Any]:
    """What a run beside another is read for: the rows' statistics and inputs."""
    return {"space": frac(got["space"]), "oncall": frac(got["oncall"]),
            "refused": frac(got["refused"]), "impasses": got["impasses"],
            "whole_X_counts": got["whole_X_counts"], "whole_29_counts": got["whole_29_counts"],
            "born_D_counts": got["born_D_counts"], "whole_I": frac(got["whole_I"]),
            "calls": got["calls"], "first_kept": rec.get("first_kept")}


def beside_earlier(rep: int) -> dict[str, Any]:
    """`PLAN_IMPASSE.md`'s v1c and v1n runs of the same draws, read as this
    plan's runs are read (§6.23)."""
    out = {}
    for arm in im_plan.ARMS:
        rec = json.loads(im_plan.run_path(arm, rep).read_text())
        out[f"impasse_{arm}_r{rep}"] = summary_of(read_run(rec), rec)
    return out


def what_took_the_defaults_points(rec: dict, eng) -> dict[str, Any]:
    """`impasse/lost.py`'s reading of every part with a whole birth that lost
    points, kept for the defaults' parts, masks dropped."""
    space, _, regions, truth, queues = R._world()
    got = IL.read_wholes(rec, eng, space, truth, PC.governed_masks(regions), queues)
    return IL.private({**got, "parts": {g: p for g, p in got["parts"].items()
                                        if g in plan.DEFAULTS}})


def a_run_reported(r: dict, rec: dict, refs: dict[str, Any]) -> dict[str, Any]:
    """Everything `MS-g` reads of one run (§0's table)."""
    inside = MI.space().full & ~MI.outside()
    eng, rep, ds = r["engine"], rec["rep"], r["drafts"]
    co = MI.over_corpus(eng)
    tx = refs["transcriber"].get(f"v1c_r{rep}") or {}
    lost = R.lost_by_causes(rec)
    eight = R.the_eight()
    return {
        "space": frac(r["space"]),
        "space_without_the_keyword": ch_score.exact(MI.over_space(eng, MI.outside())),
        "space_with_the_keyword": ch_score.exact(MI.over_space(eng, inside)),
        "recall_space": {q: [v["right"], v["of"]]
                         for q, v in r["space_scored"]["recall"].items()},
        "corpus": [co["correct"], co["n"]],
        "recall_corpus": {q: [v["right"], v["of"]] for q, v in co["recall"].items()},
        "k_a": str(MI.k_a_exact(rec["rules"])), "cover": r["cover"],
        "rebuilt_is_the_run": r["rebuilt"],
        "online": {k: rec["metrics"].get(k) for k in ch_score.ONLINE},
        "refused": frac(r["refused"]),
        "impasses": r["impasses"],
        "escalations_by_cause": {c: sum(1 for x in rec["escalations"] if x["kind"] == c)
                                 for c in plan.CAUSES},
        "whole_X_counts": r["whole_X_counts"], "whole_X": frac(r["whole_X"]),
        "whole_29_counts": r["whole_29_counts"], "whole_29": frac(r["whole_29"]),
        "whole_by_default": R.at_the_defaults_by_rule(ds),
        "whole_I_counts": r["whole_I_counts"], "whole_I": frac(r["whole_I"]),
        "whole_I_by_rule": R.whole_i_by_rule(ds),
        "whole_by_cause": R.by_cause(ds), "whole_by_group": R.by_group(ds),
        "born_D_counts": r["born_D_counts"], "born_D": frac(r["born_D"]),
        "catch_all_beside_its_own": R.beside_its_own(rec, ds),
        "case_1": R.case_1(rec, ds),
        "whole_defaults_born": R.whole_defaults_born(rec, ds),
        "whole_defaults_not_born": R.whole_defaults_not_born(rec, ds),
        "what_took_the_defaults_points": what_took_the_defaults_points(rec, eng),
        "first_drafts": [{k: d[k] for k in ("idx", "governing", "group", "cause", "action",
                                            "class", "breadth", "verdict", "born")}
                         for d in ds],
        "beside_the_pool": R.beside_the_pool(ds, rec.get("arm") or rec.get("protocol"),
                                             refs["pools"]),
        "sentence_at": list(rec.get("notice_at") or []),
        "firsts_by_queue": firsts_by_queue(ds),
        "h01_case_44": (IR.h01_case_44(rec, ds)
                        if any(x["idx"] == 44 for x in rec["records"]) else None),
        "births": W.births_of(rec),
        "inside_whole_births": W.inside_whole_births(rec),
        "lost": lost,
        "lost_under_the_eight": sum(lost["rules"].get(h, {}).get("lost", 0) for h in eight),
        "calls": pl_score.calls_of(rec), "calls_as_recorded": r["calls_as_recorded"],
        "empty_objects": R.empty_objects(rec),
        "refused_by_the_dsl": r["refused_by_the_dsl"],
        "rounds": pl_score.rounds_reported({**rec, "protocol": "v1c"}),
        "list_sizes": wh_score.list_sizes(rec),
        "births_left_out": pl_score.births_left_out(rec),
        "edges": pl_score.edges_of(rec), "cycle_refused": pl_score.cycle_refused(rec, eng),
        "reports": ch_score.reports_of(rec),
        "transcriber": {k: tx.get(k) for k in ("escalations", "impasses", "conflicts", "errors",
                                               "calls", "space_right", "space_points",
                                               "corpus_right", "recall_oncall")},
        "verdicts": ch_score.verdicts_with_finish(rec),
        "placements": rl_score.placements_of(rec),
        "births_against_the_list": rl_score.births_against_the_list(rec),
        "rare": rl_score.rare_of(rec, eng),
        "rare_by_cause": rare_by_cause(rec, ds),
        "dates": [rec.get("first_kept"), rec.get("started_at"),
                  rec.get("_env", {}).get("recorded_at")]}


def reported(runs: dict[str, list[dict]], records: dict[str, list[dict]],
             sample: dict[str, Any]) -> dict[str, Any]:
    refs = sample["references"]
    out: dict[str, Any] = {"runs": {}}
    for a in plan.ARMS:
        for r, rec in zip(runs[a], records[a]):
            out["runs"][f"{a}_r{rec['rep']}"] = a_run_reported(r, R.classable(rec), refs)
    out["cycle_refused"] = {}
    for a in plan.ARMS:
        edges = [x for k, run in out["runs"].items() if k.startswith(f"{a}_")
                 for x in run["cycle_refused"]["edges"]]
        out["cycle_refused"][a] = {"refused": len(edges), **pl_score.cycle_summary(edges)}
    out["direction"] = {}
    for a in plan.ARMS:
        rows_by_run = [r["edges"] for r in runs[a]]
        got = {"declared": rl_score.direction(rows_by_run),
               "ranking": rl_score.direction(rows_by_run, predict=brows.stage_c_names)}
        for d in got.values():
            d["reading"] = frac(d["reading"]) if d["reading"] is not None else None
        out["direction"][a] = got
    diff = lambda x, y: x - y  # noqa: E731
    out["paired"] = {"whole_X": paired(runs, "whole_X", diff),
                     "whole_29": paired(runs, "whole_29", diff),
                     "space": paired(runs, "space", diff),
                     "impasses": paired(runs, "impasses", lambda x, y: x / y if y else None),
                     "born_D": paired(runs, "born_D", diff),
                     "whole_I": paired(runs, "whole_I", diff)}
    out["beside_earlier"] = {}
    for rep in range(1, plan.REPS + 1):
        if im_plan.run_path("v1n", rep).exists():
            out["beside_earlier"][f"r{rep}"] = beside_earlier(rep)
    return out


def score(records: dict[str, list[dict]], sample: dict[str, Any]) -> dict[str, Any]:
    runs = {a: [read_run(rec) for rec in records[a]] for a in plan.ARMS}
    verdicts = {rid: row(rid, runs) for rid in ALL_ROWS}
    got = reported(runs, records, sample)
    got["thin_both_ways"] = sorted(rid for rid, v in verdicts.items()
                                   if len(v.get("thin_by") or []) == 2)
    return {"verdicts": verdicts, "MS-g": got,
            "rebuilt_is_the_run": all(r["rebuilt"] for a in plan.ARMS for r in runs[a]),
            "calls_as_recorded": all(r["calls_as_recorded"] for a in plan.ARMS
                                     for r in runs[a])}


def read_records() -> tuple[dict[str, list[dict]], list[str]]:
    out: dict[str, list[dict]] = {a: [] for a in plan.ARMS}
    missing = []
    for a, rep in plan.schedule():
        path = plan.run_path(a, rep)
        if path.exists():
            out[a].append(json.loads(path.read_text()))
        else:
            missing.append(f"{a} r{rep}")
    return out, missing


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage C of PLAN_MISSING.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run MS-g1 to MS-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("missing/score.py writes Stage C")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if not plan.sample_path().exists():
        sys.exit("\nREFUSED: no Stage A record; nothing was written.\n")
    sample = json.loads(plan.sample_path().read_text())
    records, missing = read_records()
    scored = score(records, sample)
    record = {"_env": environment(), "plan": str(plan.PLAN), "stage": "C",
              "signature": gate, "gates": checks.summary(), "missing_runs": missing,
              **scored}
    plan.score_path().parent.mkdir(parents=True, exist_ok=True)
    plan.score_path().write_text(json.dumps(record, indent=2, default=str))
    for rid, v in scored["verdicts"].items():
        print(f"  {rid}  {v['verdict']}{', thin' if v.get('thin') else ''}")
    print(f"\n-> {plan.score_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
