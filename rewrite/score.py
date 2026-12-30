"""
Stage C of `PLAN_REWRITE.md` (§9): free, from the passes' records. It writes
`results_rewrite/score.json`, which `FINDINGS_REWRITE.md` then reads.

  1. **The gate**, then `RW-g1` to `RW-g3` with the suite. While a pass has no
     record it refuses (§5, rule B), unless Sergi closes them early: then
     `--closed-early`, and each run is read on the asks it has.
  2. **Every answer is read again from its record**, its messages held to the digest
     kept beside it and what the asker said of its use to what is said of it now. A
     fresh rung 2 engine must decide every list as it was read. Otherwise the stage
     stops, and no row is read.
  3. **`tree` is fitted on the twenty-four runs**, and the three free lists that no
     row names beside it. `checked` is the one `RW-g1` has just played.
  4. **`RW-a` to `RW-e` are adjudicated**, each with its label, and `RW-f`'s readings
     reported beside them.

What a list decides right is an integer weight of the traffic, over the record's
`total`, and every row compares sums of two such integers. A share kept beside them
is a decimal of the same.

    PYTHONHASHSEED=0 python3 -m rewrite.score
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence

from edit import material as M
from edit import runs as ER
from edit.lists import Rule, Rules, box_of
from grown import material as GM
from grown import plan as GP
from grown import score as GS
from grown.material import KEYWORD, RAREST, Field
from harness.dsl import Condition
from harness.provenance import describe, environment
from model_drift.score import Mismatch, quartiles, share, tokens
from model_edit.loop import list_sha
from model_edit.run import attempts_in

from . import ask, gates, lists, material, plan, sample

UNTOUCHED, WINDOWED, MODEL = "untouched", "checked_window", "model"
# §9's three free lists that no row names, by the list whose decisions each learns.
BESIDE = ("tree_over_untouched", "tree_over_checked_window", "tree_over_model")
RARE = "rare"
CLAIMS = {
    "RW-a": "repairing at each notice ends above writing the list again",
    "RW-b": "a program that writes the repaired list again ends above the repair",
    "RW-c": "a model that writes the repaired list again ends above the repair",
    "RW-d": "the program's list ends above the model's",
    "RW-e": "the program's list recalls less of the two rarest queues than the repair"}


# ---------------------------------------------------------------------------
# What a list decides
# ---------------------------------------------------------------------------

def read_of(f: Field, rules: Rules, name: str) -> dict[str, Any]:
    """`grown/score.py`'s reading, by traffic, over the space and of the arrivals, of
    a list that a fresh rung 2 engine decides alike."""
    d = M.points().decide(rules)
    GS.in_engine(name, rules, d)
    got = GS.read_of(f, rules, d)
    return {**got, RARE: sum(got["recalled"].values())}


@lru_cache(maxsize=1)
def arrived() -> int:
    """The points where some ticket arrived."""
    out = 0
    for t in M.arrivals():
        out |= M.points().mask(t)
    return out


def moved(before: dict[str, Any], after: dict[str, Any]) -> dict[str, int]:
    """What a rewriting put right and broke of the list it was written from, by
    traffic, where tickets arrived and where none did."""
    gained, lost = after["good"] & ~before["good"], before["good"] & ~after["good"]
    of, here = M.traffic().of, arrived()
    return {"repaired_at_arrivals": of(gained & here), "repaired_elsewhere": of(gained & ~here),
            "broke_at_arrivals": of(lost & here), "broke_elsewhere": of(lost & ~here)}


# ---------------------------------------------------------------------------
# The answers of a run
# ---------------------------------------------------------------------------

def an_answer(f: Field, r: material.Run, shown: dict[str, Any], payload: Any,
              ) -> dict[str, Any]:
    a, h = lists.read(payload), r.heard
    rules, rows = lists.with_rows(a.rules, h.told)
    GS.in_engine(f"{r.name}: an answer as written", a.rules, M.points().decide(a.rules))
    got = read_of(f, rules, f"{r.name}: an answer with its rows")
    return {**got, "log": lists.by_the_log(h.log, a.rules), "written": len(a.rules),
            "refused": len(a.refused), "rows_added": rows, **pedigree(a.rules, h.rules),
            "moved": moved(shown, got), "list_sha": list_sha(rules)}


def pedigree(rules: Rules, shown: Rules) -> dict[str, int]:
    """How many rules are the shown list's as they were, and how many the policy's."""
    return {"kept_as_they_were": len(set(rules) & set(shown)),
            "the_policys_own": len(set(rules) & set(M.hidden().rules))}


def middle(xs: Sequence[tuple[int, int]]) -> int:
    """The place of the median by traffic; of two in the middle, the lower."""
    return sorted(xs)[(len(xs) - 1) // 2][1]


def written(f: Field, r: material.Run, payloads: Sequence[Any]) -> dict[str, Any]:
    """An arm's run: its answers of use, the one its log picks, and the list it ends
    with. Where none is of use it keeps the list it was asked about (§0)."""
    shown = read_of(f, r.heard.rules, f"{r.name}: the list shown")
    answers = [None if p is None else an_answer(f, r, shown, p) for p in payloads]
    useful = [i for i, a in enumerate(answers) if a]
    out = {"who": r.who, "draw": r.draw, "answers": answers, "of_use": len(useful),
           "kept_its_list": not useful, "log_of_the_list": lists.by_the_log(
               r.heard.log, r.heard.rules)}
    if not useful:
        return {**out, "picked": None, "picked_is_the_best": None, "log_adopts": None,
                **{name: shown for name in ("last", "first", "median")}}
    pick = useful[lists.picked([answers[i]["log"] for i in useful])]
    mid = middle([(answers[i]["traffic"], i) for i in useful])
    return {**out, "picked": pick,
            "picked_is_the_best": answers[pick]["traffic"] == max(
                answers[i]["traffic"] for i in useful),
            "log_adopts": answers[pick]["log"] > out["log_of_the_list"],
            "last": answers[pick], "first": answers[useful[0]], "median": answers[mid]}


# ---------------------------------------------------------------------------
# A list under a draw, read whole
# ---------------------------------------------------------------------------

def as_rules(written_: Iterable[Any]) -> Rules:
    """A list as `PLAN_GROWN.md`'s record keeps it."""
    return tuple(Rule(box_of([Condition(a, "in", vs) for a, vs in box]), q)
                 for box, q in written_)


def put_right(r: material.Run) -> list[str | None]:
    """What the untouched list sends each arrival to, or what the reviewer said of
    the ticket. Whatever it leaves undecided is noticed, so every arrival has a
    queue."""
    told = dict(r.heard.told)
    got = lists.decisions(M.points().decide(r.heard.rules))
    return [told.get(t, q) for t, q in zip(M.arrivals(), got, strict=True)]


def a_place(args: tuple[Any, ...]) -> dict[str, Any]:
    """Every arm on one list under one draw."""
    who, draw, runs, payloads, last_of_model = args
    f = GM.field(who, "grown", draw)
    again, after = (runs[arm] for arm in plan.WRITTEN)
    served = lambda r: sum(x == y for x, y in zip(r.heard.served, f.channel.says))
    base = {"who": who, "draw": draw}
    untouched = {**base, "last": read_of(f, f.rules, "the untouched list"),
                 "served": served(again), "noticed": GS.of_queues(again.heard.told)}
    checked = {**base, "last": read_of(f, after.heard.rules, "checked's list"),
               "served": served(after), "noticed": GS.of_queues(after.heard.told)}

    def treed(queues: Sequence[str | None], told: Any, shown: Rules, name: str) -> dict[str, Any]:
        bare = lists.tree(queues)
        rules, rows = lists.with_rows(bare, told)
        return {**base, "last": {**read_of(f, rules, name), "written": len(bare),
                                 "rows_added": rows, **pedigree(bare, shown)}}

    over = lambda rules: lists.decisions(M.points().decide(rules))
    tree = treed(over(after.heard.rules), after.heard.told, after.heard.rules, "tree")
    tree["last"]["moved"] = moved(checked["last"], tree["last"])
    window = material.repaired(f.rules, f.channel, WINDOWED)
    model_told = tuple(last_of_model["told"])
    return {
        UNTOUCHED: untouched, "checked": checked, "tree": tree,
        **{arm: written(f, runs[arm], payloads[arm]) for arm in plan.WRITTEN},
        "tree_over_untouched": treed(put_right(again), again.heard.told, f.rules, BESIDE[0]),
        "tree_over_checked_window": treed(over(window.rules), window.told, window.rules,
                                          BESIDE[1]),
        "tree_over_model": treed(over(last_of_model["rules"]), model_told,
                                 last_of_model["rules"], BESIDE[2])}


# ---------------------------------------------------------------------------
# The records
# ---------------------------------------------------------------------------

def read(path: Path) -> dict[str, Any] | None:
    return json.loads(path.read_text()) if path.exists() else None


def payloads_of(records: list[dict[str, Any]], runs: dict[material.Key, material.Run],
                ) -> dict[material.Key, list[Any]]:
    """By run, the answer of use that each pass brought, or None; every ask held to
    the messages it should have sent and to what it was said to be worth."""
    want = sample.digests(runs, plan.PASSES[0])
    out: dict[material.Key, list[Any]] = {k: [] for k in material.keys(plan.PASSES[0])}
    for rec in records:
        got: dict[material.Key, Any] = {}
        for r in rec["rows"]:
            key = (r["arm"], r["who"], r["draw"])
            if key not in out or r["digest"] != want[sample.name_of(key)]:
                raise Mismatch(f"{r['id']}: it was sent other messages than the run's")
            why = ask.validity(r["failure"], r["payload"], r["finish_reason"], r["served_by"])
            if why != r["why_invalid"]:
                raise Mismatch(f"{r['id']}: its use is not what its record says")
            if why is None and got.get(key) is not None:
                raise Mismatch(f"{r['id']}: asked again after an answer of use")
            got[key] = r["payload"] if why is None else got.get(key)
        if set(got) != set(out):
            raise Mismatch(f"{rec['session']}: it does not ask every run")
        for key, payload in got.items():
            out[key].append(payload)
    return out


def from_grown() -> dict[str, Any]:
    """What `PLAN_GROWN.md`'s records keep of the twenty-four runs: the figures of its
    `model` and of `checked_window`, and the model's last list with what it heard."""
    figures = json.loads(GP.SCORE_PATH.read_text())["runs"]["grown"]
    runs = json.loads(GP.session_path("grown").read_text())["runs"]
    cut = lambda x: {**{k: x["stands"][k] for k in (
        "traffic", "right", "space", "arrivals", "recalled", "rules")},
        RARE: sum(x["stands"]["recalled"].values())}
    out = {arm: {(x["who"], x["draw"]): {
        "who": x["who"], "draw": x["draw"], "last": cut(x), "served": x["served"],
        "noticed": x["noticed"]} for x in figures[arm]} for arm in (WINDOWED, MODEL)}
    last = {}
    for r in runs:
        told: dict[Any, str] = {}
        for a in r["asks"]:
            for _, box, q in a["tickets"]:
                told[as_rules([[box, q]])[0].box] = q
        for _, box, q, _ in r["rows"]:
            told[as_rules([[box, q]])[0].box] = q
        last[r["who"], r["draw"]] = {"rules": as_rules(r["stands"]), "told": told.items()}
    return {**out, "last_lists": {k: {"rules": v["rules"], "told": tuple(v["told"])}
                                  for k, v in last.items()}}


# ---------------------------------------------------------------------------
# The rows. All of them hold on their line
# ---------------------------------------------------------------------------

# By arm: two runs a list, in the order of the lists.
Runs = dict[str, list[dict[str, Any]]]


def sums(every: Runs, arm: str, what: str = "traffic", which: str = "last") -> list[int]:
    """A list's figure under an arm: the sum of its two runs. `which` is the answer a
    written arm is read on."""
    xs = [x[which if arm in plan.WRITTEN else "last"][what] for x in every[arm]]
    return [a + b for a, b in zip(xs[::2], xs[1::2], strict=True)]


def kept_lists(every: Runs, arm: str) -> int:
    """The runs of an arm that ended with the list they were asked about."""
    return sum(x.get("kept_its_list", False) for x in every[arm])


def won(every: Runs, row: str, what: str = "traffic", which: str = "last") -> list[bool]:
    upper, lower = plan.ROWS[row]
    what = RARE if row == "RW-e" else what
    return [a > b for a, b in zip(sums(every, upper, what, which),
                                  sums(every, lower, what, which), strict=True)]


def adjudicate(every: Runs, row: str) -> dict[str, Any]:
    arms = plan.ROWS[row]
    out = {"row": row, "claim": CLAIMS[row], "above": arms[0], "below": arms[1],
           "read_on": "the two rarest queues' traffic" if row == "RW-e" else "the traffic",
           "line": plan.LINE, "of": len(plan.LISTS),
           "chosen_on_a_rehearsal": row in plan.CHOSEN_ON_A_REHEARSAL}
    kept = {arm: kept_lists(every, arm) for arm in arms if arm in plan.WRITTEN}
    if any(n > plan.MAY_KEEP for n in kept.values()):
        return {**out, "kept_their_list": kept, "count": None, "verdict": "unadjudicable",
                "thin": None}
    got = won(every, row)
    n = sum(got)
    return {**out, "kept_their_list": kept, "count": n,
            "verdict": "holds" if n >= plan.LINE else "refuted",
            "thin": n in (plan.LINE, plan.LINE - 1), "won": dict(zip(plan.LISTS, got))}


# ---------------------------------------------------------------------------
# RW-f's readings
# ---------------------------------------------------------------------------

def the_rows(every: Runs, places: Sequence[int] | None = None, what: str = "traffic",
             which: str = "last") -> dict[str, int]:
    """How many lists each row wins, over all twelve or some of them."""
    places = range(len(plan.LISTS)) if places is None else places
    return {row: sum(won(every, row, what, which)[i] for i in places) for row in plan.ROWS}


def of_runs(every: Runs, arm: str, places: Sequence[int]) -> list[dict[str, Any]]:
    return [x for i in places for x in every[arm][2 * i:2 * i + 2]]


def an_arm(every: Runs, arm: str, places: Sequence[int] | None = None) -> dict[str, Any]:
    """An arm's runs in quartiles, as shares."""
    xs = [x["last"] for x in of_runs(every, arm, range(len(plan.LISTS)) if places is None
                                     else places)]
    whole = {"traffic": M.traffic().total, "space": M.points().n, "arrivals": plan.N}
    return {"runs": len(xs), **{k: quartiles([x[k] / n for x in xs]) for k, n in whole.items()},
            "rules": quartiles([x["rules"] for x in xs])}


def sizes(every: Runs, places: Sequence[int] | None = None) -> dict[str, Any]:
    """How much the first arm of each row ends above the second, list by list: the
    mean of its two runs, as a share."""
    places = range(len(plan.LISTS)) if places is None else places
    whole = {"traffic": M.traffic().total, RARE: M.traffic().of(gates.rare_points())}
    out = {}
    for row, (upper, lower) in plan.ROWS.items():
        what = RARE if row == "RW-e" else "traffic"
        gaps = [(a - b) / (2 * whole[what])
                for a, b in zip(sums(every, upper, what), sums(every, lower, what))]
        out[row] = {"by_list": {plan.LISTS[i]: gaps[i] for i in places},
                    **quartiles([gaps[i] for i in places])}
    return out


def by_loop(every: Runs) -> dict[str, Any]:
    """Each of the three loops alone, and the rows without it."""
    out = {}
    for name, places in GS.loops_of(plan.LISTS).items():
        rest = [i for i in range(len(plan.LISTS)) if i not in places]
        out[name] = {"lists": len(places), "alone": the_rows(every, places),
                     "without_it": the_rows(every, rest), "sizes": sizes(every, places),
                     "arms": {arm: an_arm(every, arm, places) for arm in every}}
    return out


def rarest(every: Runs) -> dict[str, Any]:
    """Each rare queue: its traffic decided right, and its tickets noticed, run by
    run. The tickets behind `again` are the untouched list's; behind the rest,
    `checked`'s."""
    out = {}
    for q in (RAREST, KEYWORD):
        whole = M.traffic().of(M.hidden().truth[GS.QUEUE[q]])
        out[q] = {
            "recalled": {arm: quartiles([x["last"]["recalled"][q] / whole for x in xs])
                         for arm, xs in every.items()},
            "noticed": {arm: [x["noticed"][q] for x in every[arm]]
                        for arm in (UNTOUCHED, "checked", WINDOWED, MODEL)}}
    return out


def of_the_lists(xs: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """The rules a rewriting wrote, kept and had to be given."""
    names = ("rules", "written", "refused", "rows_added", "kept_as_they_were",
             "the_policys_own")
    return {k: quartiles([x[k] for x in xs]) for k in names if all(k in x for x in xs)}


def what_moved(xs: Sequence[dict[str, Any]]) -> dict[str, float]:
    """In the mean run, by traffic."""
    return {k: share(sum(x["moved"][k] for x in xs)) / len(xs) for k in xs[0]["moved"]}


def the_asks(every: Runs, arm: str) -> dict[str, Any]:
    """What the pick did with an arm's answers."""
    xs = [x for x in every[arm] if not x["kept_its_list"]]
    if not xs:
        return {"runs_with_an_answer": 0}
    spread = [max(ts) - min(ts) for x in xs
              if len(ts := [a["traffic"] for a in x["answers"] if a]) > 1]
    ends = [x["last"] for x in xs]
    return {"runs_with_an_answer": len(xs), "answers_of_use": sum(x["of_use"] for x in xs),
            "picked_is_the_best": sum(x["picked_is_the_best"] for x in xs),
            "log_adopts": sum(x["log_adopts"] for x in xs),
            "between_the_best_and_the_worst": quartiles([share(s) for s in spread])
            if spread else None,
            "lists": of_the_lists(ends), "moved_in_the_mean_run": what_moved(ends)}


def readings(every: Runs) -> dict[str, Any]:
    checked = sums(every, "checked")
    return {
        "arms": {arm: an_arm(every, arm) for arm in every},
        "rows_over": {what: {k: v for k, v in the_rows(every, what=what).items() if k != "RW-e"}
                      for what in ("space", "arrivals")},
        "rows_with": {which: the_rows(every, which=which) for which in ("first", "median")},
        "sizes": sizes(every), "by_loop": by_loop(every), "rarest": rarest(every),
        "asks": {arm: the_asks(every, arm) for arm in plan.WRITTEN},
        "tree": {"lists": of_the_lists([x["last"] for x in every["tree"]]),
                 "moved_in_the_mean_run": what_moved([x["last"] for x in every["tree"]])},
        "arrivals_served_right": {arm: quartiles([x["served"] for x in every[arm]])
                                  for arm in (UNTOUCHED, "checked", WINDOWED, MODEL)},
        "above_checked": {arm: sum(a > b for a, b in zip(sums(every, arm), checked))
                          for arm in every if arm != "checked"}}


def bill(records: list[dict[str, Any]]) -> dict[str, Any]:
    """The calls, the tokens, the price at §2.8's rates and the seconds, by arm."""
    out = {}
    for name, arms in (*((arm, (arm,)) for arm in plan.WRITTEN), ("both", plan.WRITTEN)):
        rows = [r for rec in records for r in rec["rows"] if r["arm"] in arms]
        attempts = attempts_in(rows)
        price = ask.priced(attempts)
        out[name] = {"asks": len(rows), "asked_again": sum(r["reask"] > 0 for r in rows),
                     "of_no_use": sum(not r["valid"] for r in rows), "attempts": len(attempts),
                     "cut": sum(a.get("finish_reason") == "length" for a in attempts),
                     **tokens(attempts), "dollars_at_section_2_8": float(price),
                     "seconds": quartiles([r["seconds"] for r in rows])}
    return out


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def every_run(payloads: dict[material.Key, list[Any]], runs: dict[material.Key, material.Run],
              each: Callable[..., Iterable[Any]] | None = None) -> Runs:
    """Every arm on every list and draw, in the plan's order."""
    closed = from_grown()
    todo = [(w, k, {arm: runs[arm, w, k] for arm in plan.WRITTEN},
             {arm: payloads[arm, w, k] for arm in plan.WRITTEN}, closed["last_lists"][w, k])
            for w, k in material.places()]
    if each is None:
        M.points(), M.traffic(), M.arrivals(), M.hidden(), lists.cases()
        with ER.pool() as workers:
            got = workers.map(a_place, todo, chunksize=1)
    else:
        got = list(each(a_place, todo))
    return {**{arm: [x[arm] for x in got] for arm in (UNTOUCHED, *plan.ARMS, *BESIDE)},
            **{arm: [closed[arm][p] for p in material.places()] for arm in (WINDOWED, MODEL)}}


def score(closed_early: bool, checks: gates.Checks,
          each: Callable[..., Iterable[Any]] | None = None) -> dict[str, Any]:
    t0 = time.time()
    records = {s: read(plan.session_path(s)) for s in plan.PASSES}
    missing = [s for s, r in records.items() if r is None]
    if missing and not closed_early:
        sys.exit(f"\nREFUSED: {missing[0]} has no record, and no answer is scored before the "
                 "third pass is (rule B). If Sergi closes the passes early, --closed-early "
                 "reads each run on the asks it has.\n")
    have = [r for r in records.values() if r is not None]
    if not have:
        sys.exit("\nREFUSED: no pass has a record.\n")
    every = every_run(payloads_of(have, checks.runs), checks.runs, each)
    return {"_env": environment(), "plan": str(plan.PLAN), "stage": "C",
            "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "closed_early": closed_early, "missing": missing, "total": M.traffic().total,
            "points": M.points().n, "lists": list(plan.LISTS), "gates": checks.summary(),
            "rows": {row: adjudicate(every, row) for row in plan.ROWS},
            "readings": {**readings(every), "bill": bill(have)},
            "runs": GS.kept(every), "seconds": round(time.time() - t0, 1)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage C of PLAN_REWRITE.md (free).")
    ap.add_argument("--closed-early", action="store_true",
                    help="score while a pass has no record — only if Sergi closed them")
    args = ap.parse_args(argv)
    plan.refuse_unsigned("rewrite/score.py reads the passes")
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
