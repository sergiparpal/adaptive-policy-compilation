"""
Stage C of `PLAN_MODEL_EDIT.md` (§9): free, from the sessions' records. It writes
`results_model_edit/score.json`, which `FINDINGS_MODEL_EDIT.md` then reads.

  1. **The gate**, then `ME-g1` to `ME-g3` with the suite. While a session has no
     record it refuses (rule C), unless Sergi closes them early: then
     `--closed-early`, and the rows of a missing session have no value.
  2. **Every run is played again from its recorded answers**, each message held
     to its recorded digest. The lists that come out must be the recorded ones,
     round by round, and a fresh rung 2 engine must decide each last list as the
     loop read it. Otherwise the stage stops, and no row is read.
  3. **`told`, `table` and `undo` are played on the sixty bases**, over the whole
     stream and under the model's limit: the first forty notices, then rows.
  4. **`ME-a` to `ME-f` are adjudicated**, each with its label, and `ME-g`'s
     readings reported beside them.

Every figure is a share of the traffic kept as a ratio of integers: the record
keeps each numerator over `Traffic.total`, and a decimal beside each share a
row reads.

    PYTHONHASHSEED=0 python3 -m model_edit.score
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as F
from pathlib import Path
from typing import Any

from edit import editor
from edit import material as M
from edit import runs
from harness.provenance import describe, environment

from . import gates, loop, material, plan, texts

FREE_ARMS = plan.FREE


class Mismatch(Exception):
    """A run played again does not give back its record."""


# ---------------------------------------------------------------------------
# What a list decides
# ---------------------------------------------------------------------------

def measured(rules: Any, pol: M.Policy) -> dict[str, Any]:
    """What a list decides right, by traffic and over the space, as integers,
    with the mask."""
    pts = M.points()
    good = M.agreed(pts.decide(tuple(rules)), pol)
    return {"traffic": M.traffic().of(good), "space": good.bit_count(), "mask": good}


def arrived() -> int:
    out = 0
    for t in M.arrivals():
        out |= M.points().mask(t)
    return out


# ---------------------------------------------------------------------------
# A run, played again
# ---------------------------------------------------------------------------

def replay(job: material.Job, rec: dict[str, Any]) -> loop.Run:
    """The run as its recorded answers make it, held to its record."""
    rounds = {(a["idx"], rd["round"]): rd for a in rec["asks"] for rd in a["rounds"]}

    def answer(idx: int, round_: int, messages: list[dict[str, str]], state: Any) -> Any:
        rd = rounds.get((idx, round_))
        if rd is None:
            raise Mismatch(f"ask {idx}, round {round_} is not in the record")
        if rd["digest"] != loop.digest(messages):
            raise Mismatch(f"ask {idx}, round {round_}: another message than the record's")
        if rd["failed"]:
            raise loop.Failed("recorded as failed")
        return rd["answer"]["payload"]

    r = loop.play(M.points(), job.rules, job.channel, answer, job.size, job.most,
                  texts.NAMES[job.names])
    again = r.as_dict()
    for key in ("heard", "rows", "kept", "final", "final_sha"):
        if again[key] != rec[key]:
            raise Mismatch(f"{job.who}: its {key} is not the record's")
    strip = lambda asks: [{**a, "rounds": [{k: v for k, v in rd.items() if k != "answer"}
                                           for rd in a["rounds"]]} for a in asks]
    if strip(again["asks"]) != strip(rec["asks"]):
        raise Mismatch(f"{job.who}: its asks are not the record's")
    if runs.in_engine(r.rules) != (tuple(r.decided.by_queue), r.decided.conflict,
                                   r.decided.unmatched):
        raise Mismatch(f"{job.who}: a fresh engine decides its last list otherwise")
    return r


def written_back(b: M.Base, pol: M.Policy, rules: Any) -> list[bool]:
    """For each damage, whether the list holds the rule as the policy has it:
    the same rule, and for a move, between the policy's rules on either side of
    it that the list holds."""
    out = []
    for x in b.damages:
        r = x.before.rule
        if r not in rules:
            out.append(False)
            continue
        if x.kind != "moved":
            out.append(True)
            continue
        k = pol.rules.index(r)
        at = {q: i for i, q in enumerate(rules)}
        earlier = [at[q] for q in pol.rules[:k] if q in at]
        later = [at[q] for q in pol.rules[k + 1:] if q in at]
        out.append((not earlier or max(earlier) < at[r]) and (not later or at[r] < min(later)))
    return out


def readings_of_run(job: material.Job, rec: dict[str, Any], r: loop.Run,
                    pol: M.Policy, b: M.Base, here: int) -> dict[str, Any]:
    """What `ME-g` reads of one model run."""
    t, pts = M.traffic(), M.points()
    start = measured(job.rules, pol)
    end = measured(r.rules, pol)
    repaired, broken = end["mask"] & ~start["mask"], start["mask"] & ~end["mask"]
    d = pts.decide(job.rules)
    parts = M.lost(job.rules, d, pol)
    regions = []
    for x in b.damages:
        undone = M.agreed(pts.decide(M.Base.rules_of(M.Base.undone(b.placed, [x]))), pol)
        region = undone & ~start["mask"]
        regions.append({"kind": x.kind, "traffic": t.of(region),
                        "repaired": t.of(region & end["mask"])})
    back = written_back(b, pol, r.rules)
    at_ask = []
    for i, x in enumerate(b.damages):
        first = next((n for n, rules in enumerate(r.after)
                      if written_back(b, pol, rules)[i]), None)
        at_ask.append(first)
    changes = Counter()
    for a in rec["asks"]:
        for rd in a["rounds"]:
            changes["rounds"] += 1
            changes["failed"] += rd["failed"]
            for c in rd["changes"]:
                changes["made" if c["made"] else c["kind"]] += 1
    seconds = [rd["answer"]["seconds"] for a in rec["asks"] for rd in a["rounds"]
               if rd.get("answer")]
    saved = sum(a["rounds"][0]["left"] - a["rounds"][1]["left"]
                for a in rec["asks"] if len(a["rounds"]) == 2)
    says = job.channel.says
    return {
        "who": str(job.who), "level": job.level, "draw": job.draw,
        "traffic": end["traffic"], "space": end["space"],
        "base_traffic": start["traffic"], "base_space": start["space"],
        "repaired": t.of(repaired), "broken": t.of(broken),
        "broken_where_one_arrived": t.of(broken & here),
        "repaired_by_error": [t.of(repaired & m) for m in parts],
        "lost_by_error": [t.of(m) for m in parts],
        "damages": regions, "written_back": back, "written_back_at_ask": at_ask,
        "asks": len(rec["asks"]), "second_asks": sum(len(a["rounds"]) == 2 for a in rec["asks"]),
        "saved_by_second_asks": saved,
        "rows": dict(Counter(why for *_, why in rec["rows"])),
        "changes": dict(changes),
        "routed": sum(x == y for x, y in zip(r.served, says)),
        "attempts": len(run_attempts(rec)), "tokens": token_counts(run_attempts(rec)),
        "seconds": round(sum(s for s in seconds if s), 1),
    }


def run_attempts(rec: dict[str, Any]) -> list[dict[str, Any]]:
    return [a for x in rec["asks"] for rd in x["rounds"] if rd.get("answer")
            for a in rd["answer"].get("call_attempts") or []]


def token_counts(attempts: list[dict[str, Any]]) -> dict[str, int]:
    return {k: sum(a.get(k) or 0 for a in attempts)
            for k in ("prompt_tokens", "completion_tokens", "reasoning_tokens")}


# ---------------------------------------------------------------------------
# The free repairs, on one base
# ---------------------------------------------------------------------------

def free(group: str, i: int) -> dict[str, Any]:
    """`told`, `table` and `undo` on base `i` of a group: over the whole stream,
    and under the model's limit."""
    who, level, k = plan.bases(group)[i]
    pol, b = material.policy_of(who), material.base(who, level)
    ch, pts = material.channel(pol, k), M.points()
    repairs = {"told": lambda c: editor.run(pts, b.rules, c, editor.PARTS["told"]),
               "table": lambda c: editor.table(pts, b.rules, c),
               "undo": lambda c: editor.undo(pts, b, c)}
    out: dict[str, Any] = {"who": str(who), "level": level, "draw": k}
    for name, repair in repairs.items():
        whole = repair(ch)
        rules, heard = loop.limited(pts, repair, ch, plan.NOTICES, whole)
        a, c = measured(whole.rules, pol), measured(rules, pol)
        out[name] = {"traffic": a["traffic"], "space": a["space"],
                     "limited_traffic": c["traffic"], "limited_space": c["space"],
                     "notices": len(whole.steps), "limited_notices": heard,
                     "routed": sum(x == y for x, y in zip(whole.served, ch.says))}
    return out


def model(args: tuple[str, int, dict[str, Any]]) -> dict[str, Any]:
    session, i, rec = args
    job = material.jobs_of(session)[i]
    pol, b = material.policy_of(job.who), material.base(job.who, job.level)
    r = replay(job, rec)
    return readings_of_run(job, rec, r, pol, b, arrived())


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def above(model_runs: list[dict] | None, free_runs: list[dict], against: str,
          skip: set[int] = frozenset()) -> list[bool] | None:
    """For each base, whether the model's run ends strictly above `against`:
    both free repairs over the whole stream, or the untouched base."""
    if model_runs is None:
        return None
    out = []
    for i, (m, f) in enumerate(zip(model_runs, free_runs)):
        if i in skip:
            continue
        if against == "both":
            out.append(m["traffic"] > f["told"]["traffic"] and m["traffic"] > f["table"]["traffic"])
        else:
            out.append(m["traffic"] > m["base_traffic"])
    return out


def adjudicate(row: str, wins: list[bool] | None) -> dict[str, Any]:
    arm, group, against = plan.ROWS[row]
    line = plan.LINES[against]
    if wins is None or len(wins) != plan.BASES:
        return {"row": row, "arm": arm, "group": group, "against": against, "line": line,
                "count": None, "of": plan.BASES, "verdict": "unadjudicable", "thin": None}
    n = sum(wins)
    return {"row": row, "arm": arm, "group": group, "against": against, "line": line,
            "count": n, "of": plan.BASES, "share": n / plan.BASES,
            "verdict": "holds" if n >= line else "refuted", "thin": n in (line, line - 1),
            "bases": wins}


def showing(group: str) -> set[int]:
    return {i for i, (w, l, _) in enumerate(plan.bases(group))
            if material.showing(material.base(w, l))}


def read(path: Path) -> dict[str, Any] | None:
    return json.loads(path.read_text()) if path.exists() else None


def score(closed_early: bool = False, checks: gates.Checks | None = None) -> dict[str, Any]:
    t0 = time.time()
    records = {s: read(plan.session_path(s)) for s in plan.SESSIONS}
    missing = [s for s, r in records.items() if r is None]
    if missing and not closed_early:
        sys.exit(f"\nREFUSED: {missing[0]} has no record, and no row is read before the "
                 "last session is (rule C). If Sergi closes the sessions early, "
                 "--closed-early reads the rest.\n")
    runs.warm()
    for g in plan.GROUPS:
        for who, _, _ in plan.bases(g):
            material.labels(material.policy_of(who))
    arrived()
    todo = [(s, i, rec["runs"][i]) for s, rec in records.items() if rec
            for i in range(len(rec["runs"]))]
    with runs.pool() as workers:
        frees = workers.starmap(free, [(g, i) for g in plan.GROUPS for i in range(plan.BASES)])
        done = workers.map(model, todo, chunksize=1)
    free_by = {g: frees[n * plan.BASES:(n + 1) * plan.BASES] for n, g in enumerate(plan.GROUPS)}
    model_by: dict[str, list[dict] | None] = {s: None for s in plan.SESSIONS}
    for (s, i, _), m in zip(todo, done):
        model_by[s] = model_by[s] or [None] * len(records[s]["runs"])
        model_by[s][i] = m
    rows = {}
    for row, (arm, group, against) in plan.ROWS.items():
        rows[row] = adjudicate(row, above(model_by[f"{arm}_{group}"], free_by[group], against))
    without = {}
    for row, (arm, group, against) in plan.ROWS.items():
        skip = showing(group)
        wins = above(model_by[f"{arm}_{group}"], free_by[group], against, skip)
        without[row] = {"bases": plan.BASES - len(skip),
                        "count": None if wins is None else sum(wins)}
    readings = {
        "free": free_by, "model": model_by,
        "without_showing": without,
        "each_beside_tens": {g: side_by_side(model_by[f"each_{g}"], model_by[f"tens_{g}"])
                             for g in plan.GROUPS},
        "beside_limited": {s: beside_limited(model_by[s], free_by[plan.session_of(s)[1]])
                           for s in plan.SESSIONS},
        "near_against_both": {arm: count(above(model_by[f"{arm}_near"], free_by["near"], "both"))
                              for arm in plan.ARMS},
        "bill": {s: bill(records[s]) for s in plan.SESSIONS},
    }
    return {"_env": environment(), "plan": str(plan.PLAN), "stage": "C",
            "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "closed_early": closed_early, "missing": missing,
            "total": M.traffic().total, "points": M.points().n,
            "gates": checks.summary() if checks else None,
            "rows": rows, "readings": readings, "seconds": round(time.time() - t0, 1)}


def count(wins: list[bool] | None) -> int | None:
    return None if wins is None else sum(wins)


def side_by_side(a: list[dict] | None, b: list[dict] | None) -> dict[str, int] | None:
    if a is None or b is None:
        return None
    return {"each_above": sum(x["traffic"] > y["traffic"] for x, y in zip(a, b)),
            "tied": sum(x["traffic"] == y["traffic"] for x, y in zip(a, b)),
            "tens_above": sum(x["traffic"] < y["traffic"] for x, y in zip(a, b))}


def beside_limited(m: list[dict] | None, f: list[dict]) -> dict[str, int] | None:
    if m is None:
        return None
    return {"above_both": sum(x["traffic"] > y["told"]["limited_traffic"]
                              and x["traffic"] > y["table"]["limited_traffic"]
                              for x, y in zip(m, f)),
            "above_told": sum(x["traffic"] > y["told"]["limited_traffic"] for x, y in zip(m, f)),
            "above_undo": sum(x["traffic"] > y["undo"]["limited_traffic"] for x, y in zip(m, f))}


def bill(rec: dict[str, Any] | None) -> dict[str, Any] | None:
    if rec is None:
        return None
    attempts = [a for run in rec["runs"] for a in run_attempts(run)]
    read_, written_ = (sum(a.get(k) or 0 for a in attempts)
                       for k in ("prompt_tokens", "completion_tokens"))
    price = (read_ * plan.PRICE_READ + written_ * plan.PRICE_WRITTEN) / 1_000_000
    return {"attempts": len(attempts), **token_counts(attempts),
            "dollars_at_section_2_6": float(price), "dollars_exact": str(price)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage C of PLAN_MODEL_EDIT.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run ME-g1 to ME-g3 and stop; reads no record, writes nothing")
    ap.add_argument("--closed-early", action="store_true",
                    help="score while a session has no record — only if Sergi closed them")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_all(suite=True)
        gates.report(checks)
        return 0 if checks.blocking_pass else 1
    plan.refuse_unsigned("model_edit/score.py reads the sessions")
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was read.\n")
    try:
        out = score(args.closed_early, checks)
    except Mismatch as exc:
        sys.exit(f"\nSTOPPED: {exc}. No row is read.\n")
    plan.OUT.mkdir(parents=True, exist_ok=True)
    plan.SCORE_PATH.write_text(json.dumps(out, indent=2, default=str))
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
