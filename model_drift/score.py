"""
Stage C of `PLAN_MODEL_DRIFT.md` (§9): free, from the sessions' records. It writes
`results_model_drift/score.json`, which `FINDINGS_MODEL_DRIFT.md` then reads.

  1. **The gate**, then `MD-g1` to `MD-g3` with the suite. While a session has no
     record it refuses (rule C), unless Sergi closes them early: then
     `--closed-early`, and the rows of a missing session have no value.
  2. **Every run is played again from its recorded answers**, each message held to
     its recorded digest. The lists that come out must be the recorded ones, round
     by round, and a fresh rung 2 engine must decide each last list as the loop
     read it. Otherwise the stage stops, and no row is read.
  3. **The five free arms are played on the sixty fields**, over the whole stream,
     and each last list is installed in a fresh engine too.
  4. **`MD-a` to `MD-g` are adjudicated**, each with its label, and `MD-h`'s
     readings reported beside them.

What a list decides right is an integer weight of the traffic, over the record's
`total`, and every row compares those integers. A share kept beside them is a
decimal of the same.

    python3 -m model_drift.score --dry-run            # MD-g1..MD-g4; reads no record
    PYTHONHASHSEED=0 python3 -m model_drift.score
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Sequence

from drift import loop as drift_loop
from drift import runs as DR
from edit import material as M
from edit import runs as ER
from edit.lists import Decided, Rules, queue_at
from harness.provenance import describe, environment
from model_edit import material as MM
from model_edit.run import attempts_in

from . import gates, loop, material, plan, run, texts
from .material import Field, agreed

UNTOUCHED = "untouched"
AGAINST = ("both", UNTOUCHED, *plan.FREE)
AT = tuple(range(plan.CHANGE, plan.N, 100))      # when what is learnt is read, and at the end


class Mismatch(Exception):
    """A run played again does not give back its record."""


# ---------------------------------------------------------------------------
# What a list decides
# ---------------------------------------------------------------------------

def share(x: int) -> float:
    return x / M.traffic().total


def right(f: Field, d: Decided) -> int:
    return agreed(d.by_queue, f.truth)


def halves(flags: Iterable[bool]) -> list[int]:
    """How many of the arrivals, before the change and from it on."""
    out = [0, 0]
    for j, yes in enumerate(flags):
        out[j >= plan.CHANGE] += yes
    return out


def read_of(f: Field, rules: Rules, d: Decided, served: Sequence[str | None]) -> dict[str, Any]:
    """What any run came to: right by traffic and over the space, repaired and
    broken inside the region that changed or was misread and outside it, how much
    of that region goes as the reviewer says, and the arrivals routed right."""
    t, start = M.traffic(), M.points().decide(f.rules)
    had, end = right(f, start), right(f, d)
    gained, lost = end & ~had, had & ~end
    return {
        "traffic": t.of(end), "space": end.bit_count(), "right": share(t.of(end)),
        "repaired_there": t.of(gained & f.there), "repaired_elsewhere": t.of(gained & ~f.there),
        "broke_there": t.of(lost & f.there), "broke_elsewhere": t.of(lost & ~f.there),
        "right_there": t.of(end & f.there),
        "as_the_reviewer_there": t.of(agreed(d.by_queue, f.said) & f.there),
        "written": written(f, rules), "rules": len(rules),
        "routed": halves(x == y for x, y in zip(served, f.real))}


def written(f: Field, rules: Rules) -> bool:
    """Whether a list holds the changed rule, or in `misread` the misread one,
    exactly: gone where the policy dropped it, and where the policy moved it,
    between those of the policy's rules the list holds on either side of it."""
    if f.group == "misread":
        way, policy = material.drawn(f.who).misreading, material.drawn(f.who).policy
        return next(r for r in way.rules if r not in policy.rules) in rules
    was, now = material.the_change(f.who)
    if now is None:
        return was not in rules
    if now != was or now not in rules:
        return now in rules
    order = material.drawn(f.who).change.rules
    at, k = {r: i for i, r in enumerate(rules)}, order.index(now)
    above = [at[r] for r in order[:k] if r in at]
    below = [at[r] for r in order[k + 1:] if r in at]
    return max(above, default=-1) < at[now] < min(below, default=len(rules))


def both_wrong(f: Field, a: Decided, b: Decided) -> int:
    """The traffic two lists both leave wrong."""
    pts = M.points()
    return M.traffic().of(pts.all & ~right(f, a) & ~right(f, b))


# ---------------------------------------------------------------------------
# A model's run, played again
# ---------------------------------------------------------------------------

def bare(asks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The asks without what was answered: the loop does not keep that."""
    return [{**a, "rounds": [{k: v for k, v in rd.items() if k != "answer"}
                             for rd in a["rounds"]]} for a in asks]


def replay(job: material.Job, rec: dict[str, Any]) -> loop.Run:
    """The run as its recorded answers make it, held to its record."""
    f, name = job.field, f"{job.group} {job.who} {job.arm}"
    if (rec["group"], rec["arm"], rec["who"], rec["draw"]) != (
            job.group, job.arm, str(job.who), f.draw):
        raise Mismatch(f"{name}: the record in its place is another run's")
    rounds = {(a["idx"], rd["round"]): rd for a in rec["asks"] for rd in a["rounds"]}

    def answer(idx: int, round_: int, messages: list[dict[str, str]], state: Any) -> Any:
        rd = rounds.get((idx, round_))
        if rd is None:
            raise Mismatch(f"{name}: ask {idx}, round {round_} is not in the record")
        if rd["digest"] != loop.digest(messages):
            raise Mismatch(f"{name}: ask {idx}, round {round_} is another message than the "
                           "record's")
        if rd["failed"]:
            raise loop.Failed("recorded as failed")
        return rd["answer"]["payload"]

    r = loop.play(M.points(), f.rules, f.channel, answer, texts.NAMES, job.arm == "logged",
                  most=job.most)
    again = r.as_dict()
    for key in ("heard", "rows", "lists", "final", "final_sha"):
        if again[key] != rec[key]:
            raise Mismatch(f"{name}: its {key} is not the record's")
    if bare(again["asks"]) != bare(rec["asks"]):
        raise Mismatch(f"{name}: its asks are not the record's")
    if ER.in_engine(r.rules) != (tuple(r.decided.by_queue), r.decided.conflict,
                                 r.decided.unmatched):
        raise Mismatch(f"{name}: a fresh engine decides its last list otherwise")
    return r


def learnt(f: Field, stood: Sequence[tuple[int, Decided]]) -> list[int]:
    """What of the region a list decides right as each arrival of `AT` comes, and at
    the end, by traffic. `stood` is each list with the arrival that left it."""
    out = []
    for j in (*AT, plan.N):
        d = [d for at, d in stood if at < j][-1]
        out.append(M.traffic().of(right(f, d) & f.there))
    return out


def held_back(f: Field, r: loop.Run) -> dict[str, Any]:
    """The changes the log refused, each with what it would have put right and
    wronged, by the policy the run is scored against and by the one in force at the
    ask; and of the new notices they answered, how many a later change put right."""
    pts, t = M.points(), M.traffic()
    before = material.drawn(f.who).policy.truth
    rows = {(j, x) for j, x, _, why in r.rows if why == "ask"}
    out, answered = [], set()
    for h in r.held:
        a, b = pts.decide(h.rules), pts.decide(h.trial)
        now = f.truth if f.group == "misread" or r.asks[h.ask].at >= plan.CHANGE else before
        way = {}
        for name, truth in (("scored", f.truth), ("in_force", now)):
            was, is_ = agreed(a.by_queue, truth), agreed(b.by_queue, truth)
            way[name] = [t.of(is_ & ~was), t.of(was & ~is_)]
        answered |= {(j, x) for j, x, _ in r.asks[h.ask].tickets if x in h.fixes}
        out.append({"ask": h.ask, "at": r.asks[h.ask].at, "round": h.round, "n": h.n, **way,
                    "notices": len(h.fixes)})
    return {"changes": out, "notices": len(answered), "left_to_rows": len(answered & rows)}


def changes_of(rec: dict[str, Any]) -> dict[str, Any]:
    """The changes of a run by what became of them, the rules taken out, the second
    asks with the notices they saved, and the rows."""
    n: Counter = Counter()
    second = saved = 0
    for a in rec["asks"]:
        left = [rd["left"] for rd in a["rounds"]]
        second += len(left) == 2
        saved += left[0] - left[-1]
        for rd in a["rounds"]:
            n["rounds"] += 1
            n["failed"] += rd["failed"]
            said = (rd["answer"] or {}).get("payload") if not rd["failed"] else None
            raw = said.get("changes") if isinstance(said, dict) else None
            for c in rd["changes"]:
                n["made" if c["made"] else c["kind"]] += 1
                n["taken_out"] += c["made"] and texts.takes_out(raw[c["n"] - 1])
    return {"asks": len(rec["asks"]), "second_asks": second, "saved_by_second_asks": saved,
            "changes": dict(sorted(n.items())), "rows": dict(Counter(x[3] for x in rec["rows"]))}


def modelled(args: tuple[material.Job, dict[str, Any]]) -> dict[str, Any]:
    """One of the model's runs, played again and read."""
    job, rec = args
    f, r, pts = job.field, replay(job, rec), M.points()
    stood = [(-1, pts.decide(f.rules)), *((at, pts.decide(rules)) for at, rules in r.lists)]
    attempts = attempts_in(rec)
    first = next((n for n, a in enumerate(r.asks) if a.at >= plan.CHANGE and written(
        f, dict(r.lists)[a.at])), None) if f.group != "misread" else None
    seconds = [rd["answer"]["seconds"] for a in rec["asks"] for rd in a["rounds"]
               if rd.get("answer")]
    return {
        "who": str(job.who), **read_of(f, r.rules, r.decided, r.served), "heard": rec["heard"],
        "learnt": learnt(f, stood),
        "after_each_ask": [[at, M.traffic().of(right(f, d) & f.there)] for at, d in stood[1:]],
        "written_at_ask": first, **changes_of(rec), "refused_by_the_log": held_back(f, r),
        "attempts": len(attempts), **tokens(attempts),
        "seconds": round(sum(s for s in seconds if s), 1), "decided": r.decided}


def tokens(attempts: list[dict[str, Any]]) -> dict[str, int]:
    return {k: sum(a.get(k) or 0 for a in attempts)
            for k in ("prompt_tokens", "completion_tokens", "reasoning_tokens")}


# ---------------------------------------------------------------------------
# The free arms and the lists nobody edits
# ---------------------------------------------------------------------------

def free(args: tuple[material.Who, str, str]) -> dict[str, Any]:
    who, group, arm = args
    f = material.field(who, group)
    r = drift_loop.run(M.points(), f.rules, f.channel, DR.HOW[arm], marks=AT)
    if ER.in_engine(r.rules) != (r.final.by_queue, r.final.conflict, r.final.unmatched):
        raise Mismatch(f"{group} {who} {arm}: a fresh engine decides its last list otherwise")
    learnt_at = [M.traffic().of(right(f, d) & f.there) for d in (*r.stood, r.final)]
    return {"who": str(who), **read_of(f, r.rules, r.final, r.served), "learnt": learnt_at,
            "notices": len(r.steps), "rows": sum(s.did == "row" for s in r.steps),
            "decided": r.final}


def beside(who: material.Who, group: str) -> dict[str, Any]:
    """The untouched list, and one that decides everything as the reviewer says at
    the end of the arrivals."""
    f, pts = material.field(who, group), M.points()
    d = pts.decide(f.rules)
    served = [queue_at(d, pts.mask(x)) for x in f.channel.arrivals]
    follows = agreed(f.said, f.truth)
    return {"who": str(who), "draw": f.draw, **read_of(f, f.rules, d, served),
            "kind": None if group == "misread" else material.kind_of(who),
            "there": M.traffic().of(f.there), "there_points": f.there.bit_count(),
            "follower": M.traffic().of(follows), "follower_space": follows.bit_count(),
            "arrivals": [plan.CHANGE, plan.N - plan.CHANGE]}


# ---------------------------------------------------------------------------
# The rows. All of them hold on their line
# ---------------------------------------------------------------------------

Runs = dict[str, dict[str, list[dict[str, Any]] | None]]      # by group and then by arm


def level(every: Runs, group: str, against: str, i: int, surface: str = "traffic") -> int:
    """What a run is set beside: an arm's last list, or the better of both."""
    if against == "both":
        return max(every[group][arm][i][surface] for arm in plan.BOTH)
    return every[group][against][i][surface]


def above(every: Runs, group: str, arm: str, against: str,
          surface: str = "traffic") -> list[bool] | None:
    """For each policy, whether the run ends strictly above."""
    mine = every[group][arm]
    if mine is None:
        return None
    return [m[surface] > level(every, group, against, i, surface) for i, m in enumerate(mine)]


def log_adds(every: Runs, surface: str = "traffic") -> list[int] | None:
    """`MD-g`: for each policy, `logged` less `plain`, summed over the three groups."""
    arms = [every[g][arm] for g in plan.GROUPS for arm in plan.ARMS]
    if any(x is None for x in arms):
        return None
    return [sum(every[g]["logged"][i][surface] - every[g]["plain"][i][surface]
                for g in plan.GROUPS) for i in range(len(arms[0]))]


def wins(every: Runs, row: str, surface: str = "traffic") -> list[bool] | None:
    arm, group, against = plan.ROWS[row]
    if group == "all":
        adds = log_adds(every, surface)
        return None if adds is None else [x > 0 for x in adds]
    return above(every, group, arm, against, surface)


def adjudicate(row: str, won: list[bool] | None) -> dict[str, Any]:
    arm, group, against = plan.ROWS[row]
    line = plan.LINES[row]
    out = {"row": row, "arm": arm, "group": group, "against": against, "line": line,
           "of": plan.POLICIES}
    if won is None or len(won) != plan.POLICIES:
        return {**out, "count": None, "verdict": "unadjudicable", "thin": None}
    n = sum(won)
    return {**out, "count": n, "share": n / plan.POLICIES,
            "verdict": "holds" if n >= line else "refuted", "thin": n in (line, line - 1),
            "won": won}


# ---------------------------------------------------------------------------
# MD-h's readings
# ---------------------------------------------------------------------------

def quartiles(xs: Sequence[float]) -> dict[str, float]:
    a, b, c = statistics.quantiles(xs, n=4) if len(xs) > 1 else (xs[0],) * 3
    return {"least": min(xs), "q1": a, "median": b, "q3": c, "most": max(xs)}


def some(xs: list[dict[str, Any]], which: Sequence[int]) -> list[dict[str, Any]]:
    return [xs[i] for i in which]


def an_arm(xs: list[dict[str, Any]], lists: list[dict[str, Any]]) -> dict[str, Any]:
    """An arm's runs over some fields: shares of the traffic as medians and
    quartiles, and the repair and the harm a run does in the mean."""
    n = len(xs)
    there = sum(b["there"] for b in lists)
    return {
        "runs": n, "right": quartiles([x["right"] for x in xs]),
        "space": quartiles([x["space"] / M.points().n for x in xs]),
        **{k: share(sum(x[k] for x in xs)) / n for k in (
            "repaired_there", "repaired_elsewhere", "broke_there", "broke_elsewhere")},
        "region_right": sum(x["right_there"] for x in xs) / there,
        "region_as_the_reviewer": sum(x["as_the_reviewer_there"] for x in xs) / there,
        "written": sum(x["written"] for x in xs),
        "routed": [sum(x["routed"][h] for x in xs) for h in (0, 1)],
        "arrivals": [sum(b["arrivals"][h] for b in lists) for h in (0, 1)]}


def left_wrong(f: Field, m: dict[str, Any], frees: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """What the better free edit leaves wrong, what the model does, and what both do."""
    better = max(plan.BOTH, key=lambda arm: frees[arm]["traffic"])
    whole = M.traffic().total
    return {"better": better, "it": whole - frees[better]["traffic"],
            "model": whole - m["traffic"],
            "both": both_wrong(f, m["decided"], frees[better]["decided"])}


def counts(every: Runs, surface: str = "traffic") -> dict[str, Any]:
    """In each group, how many of an arm's runs end above each list set beside it."""
    return {g: {arm: {against: sum(above(every, g, arm, against, surface))
                      for against in AGAINST if against != arm}
                for arm in (*plan.ARMS, *plan.FREE) if every[g][arm] is not None}
            for g in plan.GROUPS}


def left_out(every: Runs, whos: Sequence[material.Who]) -> dict[str, Any]:
    """The rows without the bases whose damage shows, and `MD-e` without the policies
    where the reviewer's own list ends no higher than the untouched one."""
    shows = {i for i, w in enumerate(whos) if MM.showing(material.drawn(w).base)}
    out_of_reach = {i for i, b in enumerate(every["misread"][UNTOUCHED])
                    if b["follower"] <= b["traffic"]}
    out = {}
    for row, (_, group, _) in plan.ROWS.items():
        won, skip = wins(every, row), set() if group == "right" else shows
        out[row] = {"policies": len(whos) - len(skip),
                    "count": None if won is None else sum(
                        x for i, x in enumerate(won) if i not in skip)}
    won = wins(every, "MD-e")
    return {"without_showing": out, "showing": sorted(shows),
            "MD-e_within_reach": {
                "policies": len(whos) - len(out_of_reach), "left_out": sorted(out_of_reach),
                "count": None if won is None else sum(
                    x for i, x in enumerate(won) if i not in out_of_reach)}}


def by_kind(every: Runs, whos: Sequence[material.Who]) -> dict[str, Any]:
    """Where the policy changes, by the kind of its change."""
    out: dict[str, Any] = {}
    for g in ("right", "damaged"):
        for kind in plan.KINDS:
            which = [i for i, w in enumerate(whos) if material.kind_of(w) == kind]
            if which:
                lists = some(every[g][UNTOUCHED], which)
                out.setdefault(g, {})[kind] = {
                    arm: an_arm(some(xs, which), lists) for arm, xs in every[g].items()
                    if xs is not None}
    return out


def summed(xs: list[dict[str, Any]]) -> dict[str, Any]:
    """What a group's runs of one arm asked, changed, were refused and spent."""
    changes, rows = Counter(), Counter()
    for x in xs:
        changes.update(x["changes"])
        rows.update(x["rows"])
    held = [h for x in xs for h in x["refused_by_the_log"]["changes"]]
    return {
        **{k: sum(x[k] for x in xs) for k in ("heard", "asks", "second_asks",
                                              "saved_by_second_asks")},
        "changes": dict(sorted(changes.items())), "rows": dict(sorted(rows.items())),
        "refused_by_the_log": {
            "changes": len(held),
            "would_repair_more_than_wrong": sum(h["scored"][0] > h["scored"][1] for h in held),
            "in_force_at_the_ask": sum(h["in_force"][0] > h["in_force"][1] for h in held),
            **{k: sum(x["refused_by_the_log"][k] for x in xs)
               for k in ("notices", "left_to_rows")}}}


def bill(rec: dict[str, Any] | None) -> dict[str, Any] | None:
    if rec is None:
        return None
    attempts = attempts_in(rec["runs"])
    price = run.priced(attempts)
    return {"attempts": len(attempts), **tokens(attempts),
            "dollars_at_section_2_8": float(price), "dollars_exact": str(price),
            "seconds": round(sum(x["seconds"] or 0 for r in rec["runs"] for a in r["asks"]
                                 for rd in a["rounds"] for x in [rd.get("answer") or {}]
                                 if "seconds" in x), 1)}


def readings(every: Runs, whos: Sequence[material.Who]) -> dict[str, Any]:
    groups = {g: {arm: an_arm(xs, every[g][UNTOUCHED]) for arm, xs in every[g].items()
                  if xs is not None} for g in plan.GROUPS}
    wrong = {g: {arm: [left_wrong(material.field(w, g), every[g][arm][i],
                                  {a: every[g][a][i] for a in plan.BOTH})
                       for i, w in enumerate(whos)]
                 for arm in plan.ARMS if every[g][arm] is not None} for g in plan.GROUPS}
    adds = log_adds(every)
    return {
        "groups": groups, "above": counts(every), "above_over_the_space": counts(every, "space"),
        "left_wrong": wrong, "by_kind": by_kind(every, whos), **left_out(every, whos),
        "learnt_at": [*AT, plan.N],
        "learnt": {g: {arm: [sum(x["learnt"][n] for x in xs)
                             / sum(b["there"] for b in every[g][UNTOUCHED])
                             for n in range(len(AT) + 1)]
                       for arm, xs in every[g].items() if xs is not None and arm != UNTOUCHED}
                   for g in plan.GROUPS},
        "log_adds": None if adds is None else {
            "by_policy": adds, "above": sum(x > 0 for x in adds),
            "level": sum(x == 0 for x in adds), "below": sum(x < 0 for x in adds),
            "right": quartiles([share(x) for x in adds])},
        "work": {g: {arm: summed(every[g][arm]) for arm in plan.ARMS
                     if every[g][arm] is not None} for g in plan.GROUPS}}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def played(records: dict[str, dict[str, Any] | None], jobs: dict[str, list[material.Job]],
           whos: Sequence[material.Who]) -> Runs:
    """Every run of every arm on these policies, read."""
    material.ready(whos)
    frees = [(w, g, arm) for g in plan.GROUPS for arm in plan.FREE for w in whos]
    todo = [(job, rec) for g in plan.GROUPS if records[g]
            for job, rec in zip(jobs[g], records[g]["runs"], strict=True)]
    with ER.pool() as workers:
        a = workers.map_async(free, frees, chunksize=1)
        b = workers.map_async(modelled, todo, chunksize=1)
        did, done = iter(a.get()), b.get()
    every: Runs = {g: {UNTOUCHED: [beside(w, g) for w in whos],
                       **{arm: None for arm in (*plan.ARMS, *plan.FREE)}} for g in plan.GROUPS}
    for g in plan.GROUPS:
        for arm in plan.FREE:
            every[g][arm] = [next(did) for _ in whos]
        if records[g]:
            for arm in plan.ARMS:
                every[g][arm] = [x for (job, _), x in zip(todo, done)
                                 if (job.group, job.arm) == (g, arm)]
    return every


def kept(every: Runs) -> dict[str, Any]:
    """The runs as the record holds them, without what each list decides."""
    return {g: {arm: None if xs is None else [
        {k: v for k, v in x.items() if k != "decided"} for x in xs]
        for arm, xs in arms.items()} for g, arms in every.items()}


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
    whos = material.new_policies()
    every = played(records, {s: material.jobs_of(s) for s in plan.SESSIONS}, whos)
    return {"_env": environment(), "plan": str(plan.PLAN), "stage": "C",
            "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "closed_early": closed_early, "missing": missing,
            "total": M.traffic().total, "points": M.points().n,
            "gates": checks.summary() if checks else None,
            "rows": {row: adjudicate(row, wins(every, row)) for row in plan.ROWS},
            "rows_over_the_space": {row: None if (won := wins(every, row, "space")) is None
                                    else sum(won) for row in plan.ROWS},
            "readings": {**readings(every, whos),
                         "bill": {s: bill(records[s]) for s in plan.SESSIONS}},
            "runs": kept(every), "seconds": round(time.time() - t0, 1)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage C of PLAN_MODEL_DRIFT.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run MD-g1 to MD-g4 and stop; reads no record, writes nothing")
    ap.add_argument("--closed-early", action="store_true",
                    help="score while a session has no record — only if Sergi closed them")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_all(suite=True)
        gates.report(checks)
        return 0 if checks.blocking_pass else 1
    plan.refuse_unsigned("model_drift/score.py reads the sessions")
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was read.\n")
    try:
        out = score(args.closed_early, checks)
    except Mismatch as exc:
        sys.exit(f"\nSTOPPED: {exc}. No row is read.\n")
    plan.OUT.mkdir(parents=True, exist_ok=True)
    plan.SCORE_PATH.write_text(json.dumps(out, indent=1, default=str))
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
