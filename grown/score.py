"""
Stage C of `PLAN_GROWN.md` (§9): free, from the sessions' records. It writes
`results_grown/score.json`, which `FINDINGS_GROWN.md` then reads.

  1. **The gate**, then `GL-g1` to `GL-g3` with the suite. While a session has no
     record it refuses (rule C), unless Sergi closes them early: then
     `--closed-early`, and the rows of a missing session have no value.
  2. **Every run is played again from its recorded answers**, each message held to
     its recorded digest. The lists that come out must be the recorded ones, round
     by round, and a fresh rung 2 engine must decide the one the rows read and the
     last as the loop read them. Otherwise the stage stops, and no row is read.
  3. **The five free arms are played on the forty-eight runs**, over the whole
     stream, and each last list is installed in a fresh engine too.
  4. **`GL-a` to `GL-d` are adjudicated**, each with its label, and `GL-e`'s
     readings reported beside them.

**A run is read twice**: `stands`, the list as the last arrival leaves it, which the
rows read, and `last`, after the ask that the end of the arrivals makes. A free arm
has nothing waiting, and its list is one.

What a list decides right is an integer weight of the traffic, over the record's
`total`, and every row compares sums and products of those integers. A share kept
beside them is a decimal of the same.

    python3 -m grown.score --dry-run            # GL-g1..GL-g4; reads no record
    PYTHONHASHSEED=0 python3 -m grown.score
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
from typing import Any, Callable, Iterable, Sequence

from authorship.run import digest
from drift import loop as drift_loop
from drift import runs as DR
from drift.material import agreed
from edit import material as M
from edit import runs as ER
from edit.lists import QUEUE, WHOLE, Decided, Rule, Rules, queue_at
from harness.provenance import describe, environment
from model_drift.loop import Failed, State
from model_drift.score import Mismatch, bare, quartiles, share, tokens
from model_drift.texts import takes_out
from model_edit import texts as T
from model_edit.loop import list_sha
from model_edit.run import attempts_in

from . import gates, loop, material, plan, run, texts
from .material import KEYWORD, RAREST, Field

UNTOUCHED = "untouched"
STANDS, LAST = "stands", "last"
KINDS = ("new", "one", "several", "out", "row")       # what a change took the place of


# ---------------------------------------------------------------------------
# What a list decides
# ---------------------------------------------------------------------------

def is_patch(r: Rule) -> bool:
    """A ticket's own row, or a rule as narrow as one."""
    return all(x != w for x, w in zip(r.box, WHOLE))


def read_of(f: Field, rules: Rules, d: Decided) -> dict[str, Any]:
    """What a list decides right, by traffic, over the space and of the 2,000
    arrivals; what of the untouched list it repaired and broke; and the two rarest
    queues' share of it."""
    t, pts = M.traffic(), M.points()
    good = agreed(d.by_queue, f.truth)
    had = agreed(pts.decide(f.rules).by_queue, f.truth)
    return {
        "traffic": t.of(good), "right": share(t.of(good)), "space": good.bit_count(),
        "arrivals": sum(bool(good & pts.mask(x)) for x in f.channel.arrivals),
        "repaired": t.of(good & ~had), "broke": t.of(had & ~good),
        "recalled": {q: t.of(good & f.truth[QUEUE[q]]) for q in (RAREST, KEYWORD)},
        "rules": len(rules), "patches": sum(map(is_patch, rules)), "good": good}


def of_queues(tickets: Iterable[tuple[Any, str]]) -> dict[str, int]:
    """How many different tickets of the two rarest queues a run noticed."""
    seen = Counter(q for _, q in set(tickets))
    return {q: seen[q] for q in (RAREST, KEYWORD)}


def in_engine(name: str, rules: Rules, d: Decided) -> None:
    if ER.in_engine(rules) != (tuple(d.by_queue), d.conflict, d.unmatched):
        raise Mismatch(f"{name}: a fresh engine decides a list otherwise than it was read")


# ---------------------------------------------------------------------------
# A model's run, played again
# ---------------------------------------------------------------------------

def replay(job: material.Job, rec: dict[str, Any]) -> tuple[loop.Run, dict[Any, Rules]]:
    """The run as its recorded answers make it, held to its record; and the list
    each round was shown."""
    f = job.field
    if (rec["group"], rec["who"], rec["draw"]) != (f.group, f.who, f.draw):
        raise Mismatch(f"{job.name}: the record in its place is another run's")
    rounds = {(a["idx"], rd["round"]): rd for a in rec["asks"] for rd in a["rounds"]}
    shown: dict[tuple[int, int], Rules] = {}

    def answer(idx: int, round_: int, messages: list[dict[str, str]], state: State) -> Any:
        rd = rounds.get((idx, round_))
        if rd is None:
            raise Mismatch(f"{job.name}: ask {idx}, round {round_} is not in the record")
        if rd["digest"] != digest(messages):
            raise Mismatch(f"{job.name}: ask {idx}, round {round_} is another message than "
                           "the record's")
        shown[idx, round_] = state.rules
        if rd["failed"]:
            raise Failed("recorded as failed")
        return rd["answer"]["payload"]

    r = loop.play(M.points(), f.rules, f.channel, answer, most=job.most)
    again = r.as_dict()
    for key in again:
        if key != "asks" and again[key] != rec[key]:
            raise Mismatch(f"{job.name}: its {key} is not the record's")
    if bare(again["asks"]) != bare(rec["asks"]):
        raise Mismatch(f"{job.name}: its asks are not the record's")
    in_engine(job.name, r.rules, r.decided)
    in_engine(job.name, r.stands, M.points().decide(r.stands))
    return r, shown


def kind_of(raw: dict[str, Any]) -> str:
    x = raw.get("replaces")
    places = len(set(x)) if isinstance(x, list) else int(x is not None)
    return "out" if takes_out(raw) else ("new", "one", "several")[min(places, 2)]


def steps(f: Field, r: loop.Run, rec: dict[str, Any], shown: dict[Any, Rules],
          ) -> list[dict[str, Any]]:
    """Each ask: how many of the policy's rules lie behind its tickets, and what
    each change it made, and each row it left, put right and broke, by traffic."""
    pts, t = M.points(), M.traffic()
    behind = pts.decide(M.hidden().rules)
    good = lambda rules: agreed(pts.decide(rules).by_queue, f.truth)
    out, after_ask = [], dict(r.lists)
    for a, said in zip(r.asks, rec["asks"], strict=True):
        made: list[dict[str, Any]] = []

        def took(kind: str, before: Rules, after: Rules) -> None:
            x, y = good(before), good(after)
            made.append({"kind": kind, "repaired": t.of(y & ~x), "broke": t.of(x & ~y)})

        rules: Rules = ()
        for rd, answered in zip(a.rounds, said["rounds"], strict=True):
            rules = shown[a.idx, rd.round]
            names = {T.identifier(i): i for i in range(len(rules))}
            for c in rd.changes:
                if c.made:
                    raw = answered["answer"]["payload"]["changes"][c.n - 1]
                    after, names = loop.tried(rules, names, raw, texts.NAMES)
                    took(kind_of(raw), rules, after)
                    rules = after
            if list_sha(rules) != rd.list_sha:
                raise Mismatch(f"{f.group} {f.who}: ask {a.idx}'s changes, tried one by one, "
                               "do not give its list")
        for j, x, q, why in r.rows:
            if why == "ask" and j in {k for k, y, _ in a.tickets if y == x}:
                after = (Rule(x, q),) + rules
                took("row", rules, after)
                rules = after
        if rules != after_ask[a.at]:
            raise Mismatch(f"{f.group} {f.who}: ask {a.idx}'s rows do not give its list")
        out.append({"ask": a.idx, "at": a.at, "tickets": len(a.tickets), "policy_rules": len({
            material.first_at(behind, pts.mask(x)) for _, x, _ in a.tickets}), "changes": made})
    return out


def changes_of(rec: dict[str, Any]) -> dict[str, Any]:
    """The changes of a run by what became of them, the second asks with the
    notices they saved, and the rows."""
    n: Counter = Counter()
    second = saved = 0
    for a in rec["asks"]:
        left = [rd["left"] for rd in a["rounds"]]
        second += len(left) == 2
        saved += left[0] - left[-1]
        for rd in a["rounds"]:
            n["rounds"] += 1
            n["failed"] += rd["failed"]
            n.update("made" if c["made"] else c["kind"] for c in rd["changes"])
    return {"asks": len(rec["asks"]), "second_asks": second, "saved_by_second_asks": saved,
            "changes": dict(sorted(n.items())), "rows": dict(Counter(x[3] for x in rec["rows"]))}


def modelled(args: tuple[material.Job, dict[str, Any]]) -> dict[str, Any]:
    """One of the model's runs, played again and read."""
    job, rec = args
    f, (r, shown) = job.field, replay(job, rec)
    attempts = attempts_in(rec)
    return {
        "who": f.who, "draw": f.draw, STANDS: read_of(f, r.stands, M.points().decide(r.stands)),
        LAST: read_of(f, r.rules, r.decided), "tail": r.tail, "heard": rec["heard"],
        "served": sum(x == y for x, y in zip(r.served, f.channel.says)),
        "noticed": of_queues((x, q) for _, x, q in r.notices),
        "steps": steps(f, r, rec, shown), **changes_of(rec), "attempts": len(attempts),
        **tokens(attempts), "seconds": round(sum(
            rd["answer"]["seconds"] or 0 for a in rec["asks"] for rd in a["rounds"]
            if rd.get("answer")), 1)}


# ---------------------------------------------------------------------------
# The free arms and the lists nobody edits
# ---------------------------------------------------------------------------

def free(args: tuple[Field, str]) -> dict[str, Any]:
    f, arm = args
    r = drift_loop.run(M.points(), f.rules, f.channel, DR.HOW[arm], marks=())
    in_engine(f"{f.group} {f.who} {arm}", r.rules, r.final)
    read = read_of(f, r.rules, r.final)
    return {"who": f.who, "draw": f.draw, STANDS: read, LAST: read, "heard": len(r.steps),
            "served": sum(x == y for x, y in zip(r.served, f.channel.says)),
            "noticed": of_queues((f.channel.arrivals[s.arrival], f.channel.says[s.arrival])
                                 for s in r.steps),
            "rows": sum(s.did == "row" for s in r.steps)}


def beside(f: Field) -> dict[str, Any]:
    """The untouched list; and for a grown one, the base it came from as rung 2's
    engine decides it, and for arm K as that arm's own engine did."""
    pts, t = M.points(), M.traffic()
    d = pts.decide(f.rules)
    read = read_of(f, f.rules, d)
    out = {"who": f.who, "draw": f.draw, STANDS: read, LAST: read,
           "served": sum(queue_at(d, pts.mask(x)) == y
                         for x, y in zip(f.channel.arrivals, f.channel.says))}
    if f.group == "grown":
        e = material.engine_of(f.who)
        for name, by_queue in (("rung2", e.by_queue), ("own_engine", e.own)):
            if by_queue is not None:
                good = agreed(by_queue, f.truth)
                out[name] = {"traffic": t.of(good), "right": share(t.of(good)),
                             "space": good.bit_count(),
                             "arrivals": sum(bool(good & pts.mask(x))
                                             for x in f.channel.arrivals)}
    return out


# ---------------------------------------------------------------------------
# The rows. All of them hold on their line
# ---------------------------------------------------------------------------

# By group and then by arm: two runs a list, in the order of the lists. None where a
# session has no record.
Runs = dict[str, dict[str, list[dict[str, Any]] | None]]


def sums(every: Runs, group: str, arm: str, when: str, surface: str = "traffic",
         ) -> list[int] | None:
    """A list's figure under an arm: the sum of its two runs."""
    xs = every[group][arm]
    if xs is None:
        return None
    got = [x[when][surface] for x in xs]
    return [a + b for a, b in zip(got[::2], got[1::2], strict=True)]


def bar(every: Runs, group: str, when: str, surface: str = "traffic") -> list[int]:
    """The better of the two free edits, list by list."""
    return list(map(max, *(sums(every, group, arm, when, surface) for arm in plan.BOTH)))


def above(every: Runs, group: str, when: str, surface: str = "traffic",
          against: str = "both", arm: str = plan.MODEL_ARM) -> list[bool] | None:
    mine = sums(every, group, arm, when, surface)
    if mine is None:
        return None
    them = (bar(every, group, when, surface) if against == "both"
            else sums(every, group, against, when, surface))
    return [x > y for x, y in zip(mine, them, strict=True)]


def left(every: Runs, group: str, when: str, surface: str = "traffic",
         arm: str = plan.MODEL_ARM) -> list[tuple[int, int]] | None:
    """What an arm leaves wrong of each list, and what the list had wrong untouched,
    both summed over the two runs."""
    mine = sums(every, group, arm, when, surface)
    if mine is None:
        return None
    whole = 2 * whole_of(surface)
    return [(whole - x, whole - y)
            for x, y in zip(mine, sums(every, group, UNTOUCHED, when, surface), strict=True)]


def whole_of(surface: str) -> int:
    return {"traffic": M.traffic().total, "space": M.points().n, "arrivals": plan.N}[surface]


def more_left(every: Runs, when: str, surface: str = "traffic") -> list[bool] | None:
    """`GL-c`: `w/s` on the grown list and on its copy, by cross products."""
    grown, copies = (left(every, g, when, surface) for g in ("grown", "copies"))
    if grown is None or copies is None:
        return None
    return [w * t > v * s for (w, s), (v, t) in zip(grown, copies, strict=True)]


def nearly_right(every: Runs, when: str, surface: str = "traffic") -> list[bool] | None:
    """`GL-d`: the mean of the two runs, held to 19/20."""
    mine, line = sums(every, "grown", plan.MODEL_ARM, when, surface), plan.NEARLY_RIGHT
    if mine is None:
        return None
    return [x * line.denominator >= line.numerator * 2 * whole_of(surface) for x in mine]


READ: dict[str, Callable[..., list[bool] | None]] = {
    "GL-a": lambda every, *how: above(every, "grown", *how),
    "GL-b": lambda every, *how: above(every, "copies", *how),
    "GL-c": more_left, "GL-d": nearly_right}


def adjudicate(row: str, won: list[bool] | None) -> dict[str, Any]:
    claim, group = plan.ROWS[row]
    out = {"row": row, "claim": claim, "group": group, "line": plan.LINE,
           "of": len(plan.LISTS)}
    if won is None or len(won) != len(plan.LISTS):
        return {**out, "count": None, "verdict": "unadjudicable", "thin": None}
    n = sum(won)
    return {**out, "count": n, "verdict": "holds" if n >= plan.LINE else "refuted",
            "thin": n in (plan.LINE, plan.LINE - 1),
            "won": {w: x for w, x in zip(plan.LISTS, won)}}


# ---------------------------------------------------------------------------
# GL-e's readings
# ---------------------------------------------------------------------------

def counted(won: list[bool] | None, which: Sequence[int] | None = None) -> int | None:
    if won is None:
        return None
    return sum(won if which is None else (won[i] for i in which))


def the_rows(every: Runs, when: str, surface: str = "traffic",
             which: Sequence[int] | None = None) -> dict[str, int | None]:
    return {row: counted(READ[row](every, when, surface), which) for row in plan.ROWS}


def an_arm(every: Runs, group: str, arm: str, when: str,
           which: Sequence[int] | None = None) -> dict[str, Any] | None:
    """An arm's lists, each with its two runs' mean: shares as quartiles, what is
    left of what was wrong, and the repair and the harm a run does in the mean."""
    if every[group][arm] is None:
        return None
    lists = len(every[group][arm]) // 2
    which = range(lists) if which is None else which
    xs = [x[when] for i in which for x in every[group][arm][2 * i:2 * i + 2]]
    mean = lambda surface: [sums(every, group, arm, when, surface)[i] / (2 * whole_of(surface))
                            for i in which]
    out = {"lists": len(which), "right": quartiles(mean("traffic")),
           "space": quartiles(mean("space")), "arrivals": quartiles(mean("arrivals")),
           "rules": quartiles([x["rules"] for x in xs]),
           "patches": quartiles([x["patches"] for x in xs])}
    if arm != UNTOUCHED:
        gone = left(every, group, when, arm=arm)
        out |= {"left_of_the_wrong": quartiles([gone[i][0] / gone[i][1] for i in which]),
                **{k: share(sum(x[k] for x in xs)) / len(xs) for k in ("repaired", "broke")}}
    return out


def loops_of(whos: Sequence[str]) -> dict[str, list[int]]:
    """The lists of each of the three loops, by their places."""
    out = {name: [i for i, w in enumerate(whos) if w.startswith(arms)]
           for name, arms in plan.OF_LOOP.items()}
    return {name: which for name, which in out.items() if which}


def by_loop(every: Runs, whos: Sequence[str]) -> dict[str, Any]:
    """Each loop alone, and the rows without it."""
    arms = (plan.MODEL_ARM, *plan.BOTH, UNTOUCHED)
    out = {}
    for name, which in loops_of(whos).items():
        rest = [i for i in range(len(whos)) if i not in which]
        out[name] = {
            "lists": len(which),
            "alone": {when: the_rows(every, when, which=which) for when in (STANDS, LAST)},
            "without_it": {when: the_rows(every, when, which=rest) for when in (STANDS, LAST)},
            "arms": {g: {arm: an_arm(every, g, arm, STANDS, which) for arm in arms}
                     for g in plan.GROUPS}}
    return out


def size_of_a_win(every: Runs, group: str, whos: Sequence[str]) -> list[dict[str, Any]] | None:
    """List by list: what the better free edit leaves wrong, what the model does,
    and what of the first the model also leaves."""
    if every[group][plan.MODEL_ARM] is None:
        return None
    t, pts, out = M.traffic(), M.points(), []
    for i, who in enumerate(whos):
        better = max(plan.BOTH, key=lambda arm: sums(every, group, arm, STANDS)[i])
        two = lambda arm: [pts.all & ~x[STANDS]["good"]
                           for x in every[group][arm][2 * i:2 * i + 2]]
        mine, its = two(plan.MODEL_ARM), two(better)
        out.append({"who": who, "better": better, "it": sum(map(t.of, its)),
                    "model": sum(map(t.of, mine)),
                    "both": sum(t.of(a & b) for a, b in zip(mine, its))})
    return out


def rarest(every: Runs, group: str) -> dict[str, Any]:
    """The two rarest queues: their traffic recalled, and their tickets noticed."""
    whole = {q: M.traffic().of(M.hidden().truth[QUEUE[q]]) for q in (RAREST, KEYWORD)}
    return {q: {arm: {
        "recalled": quartiles([x[STANDS]["recalled"][q] / whole[q] for x in xs]),
        **({"noticed": sum(x["noticed"][q] for x in xs)} if arm != UNTOUCHED else {})}
        for arm, xs in every[group].items() if xs is not None} for q in whole}


def how_it_repairs(xs: list[dict[str, Any]]) -> dict[str, Any]:
    """By what a change took the place of: how many, what they put right and what
    they broke, one at a time, summed over the runs."""
    out = {k: {"changes": 0, "repaired": 0, "broke": 0} for k in KINDS}
    for x in xs:
        for a in x["steps"]:
            for c in a["changes"]:
                k = out[c["kind"]]
                k["changes"] += 1
                k["repaired"] += c["repaired"]
                k["broke"] += c["broke"]
    return {k: {**v, "repaired_share": share(v["repaired"]), "broke_share": share(v["broke"])}
            for k, v in out.items()}


def by_what_it_shows(xs: list[dict[str, Any]]) -> dict[str, Any]:
    """The full asks, by how many of the policy's rules lie behind their tickets."""
    out: dict[int, Counter] = {}
    for x in xs:
        for a in x["steps"]:
            if a["tickets"] == plan.SIZE:
                n = out.setdefault(a["policy_rules"], Counter())
                n["asks"] += 1
                for c in a["changes"]:
                    n["rows" if c["kind"] == "row" else "changes"] += 1
                    if c["kind"] != "row":
                        n["repaired"] += c["repaired"]
                        n["broke"] += c["broke"]
    return {str(k): {"asks": n["asks"], "changes": n["changes"], "rows": n["rows"],
                     "repaired_an_ask": share(n["repaired"]) / n["asks"],
                     "broke_an_ask": share(n["broke"]) / n["asks"]}
            for k, n in sorted(out.items())}


def work(xs: list[dict[str, Any]], most: int = plan.NOTICES) -> dict[str, Any]:
    """What a group's runs asked, changed and were refused."""
    changes, rows = Counter(), Counter()
    for x in xs:
        changes.update(x["changes"])
        rows.update(x["rows"])
    return {**{k: sum(x[k] for x in xs) for k in ("asks", "second_asks", "saved_by_second_asks")},
            "heard": quartiles([x["heard"] for x in xs]), "changes": dict(sorted(changes.items())),
            "rows": dict(sorted(rows.items())), "runs_at_the_limit": sum(
                x["heard"] == most for x in xs), "asks_at_the_end": sum(x["tail"] for x in xs)}


def bill(rec: dict[str, Any] | None) -> dict[str, Any] | None:
    if rec is None:
        return None
    attempts = attempts_in(rec["runs"])
    price = run.priced(attempts)
    return {"attempts": len(attempts), **tokens(attempts),
            "dollars_at_section_2_11": float(price), "dollars_exact": str(price),
            "seconds": round(sum(x["seconds"] or 0 for r in rec["runs"] for a in r["asks"]
                                 for rd in a["rounds"] for x in [rd.get("answer") or {}]
                                 if "seconds" in x), 1)}


def readings(every: Runs, whos: Sequence[str]) -> dict[str, Any]:
    arms = (plan.MODEL_ARM, *plan.FREE)
    each = lambda what: {g: what(g) for g in plan.GROUPS}
    model = lambda how: each(lambda g: None if every[g][plan.MODEL_ARM] is None
                             else how(every[g][plan.MODEL_ARM]))
    return {
        "arms": {when: each(lambda g: {arm: an_arm(every, g, arm, when)
                                       for arm in (*arms, UNTOUCHED)}) for when in (STANDS, LAST)},
        "rows_after_the_last_ask": {row: adjudicate(row, READ[row](every, LAST))
                                    for row in plan.ROWS},
        "rows_over": {surface: {when: the_rows(every, when, surface) for when in (STANDS, LAST)}
                      for surface in ("space", "arrivals")},
        "by_loop": by_loop(every, whos),
        "above": {when: each(lambda g: {against: counted(above(every, g, when, against=against))
                                        for against in ("both", *plan.FREE, UNTOUCHED)})
                  for when in (STANDS, LAST)},
        "free_above_untouched": each(lambda g: {
            arm: counted(above(every, g, STANDS, against=UNTOUCHED, arm=arm))
            for arm in plan.FREE}),
        "left": {arm: {g: left(every, g, STANDS, arm=arm) for g in plan.GROUPS}
                 for arm in (plan.MODEL_ARM, *plan.BOTH)},
        "size_of_a_win": each(lambda g: size_of_a_win(every, g, whos)),
        "rarest": each(lambda g: rarest(every, g)),
        "how_it_repairs": model(how_it_repairs), "by_what_an_ask_shows": model(by_what_it_shows),
        "work": model(work)}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def played(records: dict[str, dict[str, Any] | None],
           jobs: dict[str, list[material.Job]]) -> Runs:
    """Every run of every arm on these jobs' lists, read."""
    M.points(), M.traffic(), M.arrivals(), M.hidden()
    frees = [(job.field, arm) for g in plan.GROUPS for arm in plan.FREE for job in jobs[g]]
    todo = [(job, rec) for g in plan.GROUPS if records[g]
            for job, rec in zip(jobs[g], records[g]["runs"], strict=True)]
    fields = [job.field for g in plan.GROUPS for job in jobs[g]]
    with ER.pool() as workers:
        a = workers.map_async(free, frees, chunksize=1)
        b = workers.map_async(modelled, todo, chunksize=1)
        c = workers.map_async(beside, fields, chunksize=1)
        frees_, done, untouched = iter(a.get()), iter(b.get()), iter(c.get())
    every: Runs = {}
    for g in plan.GROUPS:
        every[g] = {UNTOUCHED: [next(untouched) for _ in jobs[g]],
                    **{arm: [next(frees_) for _ in jobs[g]] for arm in plan.FREE},
                    plan.MODEL_ARM: [next(done) for _ in jobs[g]] if records[g] else None}
    return every


def kept(x: Any) -> Any:
    """The runs as the record holds them, without the points each list decides."""
    if isinstance(x, dict):
        return {k: kept(v) for k, v in x.items() if k != "good"}
    return [kept(v) for v in x] if isinstance(x, list) else x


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
    every = played(records, {s: material.jobs_of(s) for s in plan.SESSIONS})
    return {"_env": environment(), "plan": str(plan.PLAN), "stage": "C",
            "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "closed_early": closed_early, "missing": missing,
            "total": M.traffic().total, "points": M.points().n, "lists": list(plan.LISTS),
            "gates": checks.summary() if checks else None,
            "rows": {row: adjudicate(row, READ[row](every, STANDS)) for row in plan.ROWS},
            "readings": {**readings(every, plan.LISTS),
                         "bill": {s: bill(records[s]) for s in plan.SESSIONS}},
            "runs": kept(every), "seconds": round(time.time() - t0, 1)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage C of PLAN_GROWN.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run GL-g1 to GL-g4 and stop; reads no record, writes nothing")
    ap.add_argument("--closed-early", action="store_true",
                    help="score while a session has no record — only if Sergi closed them")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_all(suite=True)
        gates.report(checks)
        return 0 if checks.blocking_pass else 1
    plan.refuse_unsigned("grown/score.py reads the sessions")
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
