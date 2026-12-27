"""
`DR-g1` to `DR-g4` of `PLAN_DRIFT.md` §7: the blocking checks, all free. They run
before any record of the plan is written, and **any failure stops the plan before
a figure exists**. They were written and run before the signature, so that a
failure would become a fix to the draft rather than a signed amendment.

  DR-g1  The material is the one §1 counted. The suite is green; the policies,
         their bases, the changes, the misreadings and the scattered errors give
         §7's digests; no policy is one another plan spent; every policy is
         decided exactly by its own list in a fresh rung 2 engine, and every
         changed list decides every point; every base loses a hundredth of the
         traffic or more; §1's counts come back as the plan prints them.
  DR-g2  The arms are the ones the drafter ran. Where nothing changes and nothing
         is forgotten, `told`, `no_memory` and `table` are `edit/editor.py`'s and
         `checked` is `selfcheck/check.py`'s. The rehearsal's runs of draw r1
         give §7's digest. And what a run has heard is held to a plain list of
         it, after each hundredth arrival, in the arms that forget.
  DR-g3  What must hold does, and the edit reads no truth. Every run of `DR-g2`'s
         rehearsal, policy 0's among them: a fresh engine decides the final list
         as the stage read it, every ticket an arm still remembers ends as it was
         last told, and on a right base nothing is reported before the change and
         `forgets` ends as `told` does. And `loop.py` names no truth and no
         traffic, in a name or in a string.
  DR-g4  The signature.

**No arm runs here on any of the twenty new policies** (§5, rule H). `jobs` is
the whole list of what does run, and a test reads it.
"""

from __future__ import annotations

import json
import statistics
import time
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any, NamedTuple, Sequence

from edit import editor
from edit import gates as EG
from edit import material as M
from edit.lists import Decided, queue_at
from reuse.gates import run_suite
from selfcheck import check as SK
from selfcheck.check import Told

from . import loop, material, plan, runs
from .material import Cell, Run_of, Who

HELD = tuple((f"{material.OF_EDIT}{i}", 1 + i % 3) for i in range(5))      # each in one draw
FIRST = f"{material.OF_EDIT}0"
LISTENED = ((Cell("change", FIRST, "six", "queue"), 1, "checked_window"),
            (Cell("change", FIRST, "right", "queue"), 1, "checked_forgets"))
EVERY = 100                        # arrivals between two readings of what was heard


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    counts: dict
    rehearsed: runs.Done           # draw r1, which the stage does not play again

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]


# ---------------------------------------------------------------------------
# DR-g1: §1's counts, as the plan prints them
# ---------------------------------------------------------------------------

def of_change(who: Who, kind: str) -> dict[str, Any]:
    """What §1 counts of a change, without any arm."""
    d, t = material.drawn(who), M.traffic()
    then = material.labels(material.policy(who).truth)
    now = material.labels(material.changed(who, kind))
    had = material.start(who, "six").decided.by_queue
    old = material.old_answers(who, kind)
    return {"ways": d.many[kind], "moves": F(d.changes[kind].moves, t.total),
            "gap": 1 - t.share(material.agreed(had, material.changed(who, kind))),
            "arrivals": sum(a != b for a, b in zip(then[plan.CHANGE:], now[plan.CHANGE:])),
            "old": statistics.median(old), "old_most": max(old),
            "read": material.has_old(who, kind)}


def row_of(some: Sequence[dict[str, Any]]) -> str:
    """A row of §1's table."""
    def of(name: str) -> list[Any]:
        return [x[name] for x in some]

    def quartiles(name: str) -> str:
        return EG.printed(statistics.quantiles(of(name), n=4), 4)
    return " | ".join((
        f"{min(of('ways'))} · {statistics.median(of('ways')):g}", quartiles("moves"),
        quartiles("gap"), f"{min(of('arrivals'))} · {statistics.median(of('arrivals')):g} · "
        f"{max(of('arrivals'))}",
        f"{statistics.median(of('old')):g} · {max(of('old_most'))}", str(sum(of("read")))))


def three(xs: Sequence[Any], how: str) -> str:
    a, b, c = (format(float(x), how) for x in statistics.quantiles(xs, n=4))
    return f"{a}, {b} and {c}"


def ends(xs: Sequence[Any], how: str) -> str:
    return f"{format(float(min(xs)), how)} at least and {format(float(max(xs)), how)} at most"


def named_otherwise(who: Who, says: Sequence[str]) -> int:
    """The arrivals at which a reviewer names another queue than the policy."""
    return sum(a != b for a, b in zip(material.labels(material.policy(who).truth), says))


def counted() -> dict[str, Any]:
    """§1's counts, in `plan.COUNTED`'s form."""
    whos, t = material.new_policies(), M.traffic()
    per = {(w, kind): of_change(w, kind) for w in whos for kind in plan.KINDS}
    gaps = {w: 1 - t.share(material.agreed(material.start(w, "six").decided.by_queue,
                                           material.policy(w).truth)) for w in whos}
    small = [way for w in whos for way in material.drawn(w).misreadings]
    errs = [named_otherwise(w, material.labels(material.misread(w, n)))
            for w in whos for n in range(plan.READINGS)]
    read = [x["old"] for x in per.values() if x["read"]]
    return {
        "changes": {**{kind: row_of([per[w, kind] for w in whos]) for kind in plan.KINDS},
                    "all": row_of(list(per.values()))},
        "bases": three(list(gaps.values()), ".4f"),
        "bases_ends": ends(list(gaps.values()), ".4f"),
        "changes_that_close_the_gap": sum(x["gap"] < gaps[w] for (w, _), x in per.items()),
        "changes_with_no_old_answer": len(per) - len(read),
        "old_answers_where_read": f"{statistics.median(read):g} in the median",
        "policies_with_none": [w for w in whos if not any(per[w, k]["read"] for k in plan.KINDS)],
        "misreadings": three([F(x.moves, t.total) for x in small], ".4f"),
        "misread_arrivals": three(errs, "g"),
        "misread_arrivals_ends": ends(errs, "g"),
    }


def gate_material(tests: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    whos = material.new_policies()
    got = material.digests(whos)
    problems += [f"the {name} give {got[name]}, not §7's" for name in plan.DIGESTS
                 if got[name] != plan.DIGESTS[name]]
    spent = material.other_policies()
    for w in whos:
        p = material.policy(w)
        if runs.in_engine(p.rules) != (p.truth, 0, 0):
            problems.append(f"policy {w}: its own list does not decide it")
        problems += [f"policy {w} is one of {whose}'s" for whose, them in spent.items()
                     if p.rules in them]
        had = material.agreed(material.start(w, "six").decided.by_queue, p.truth)
        if 1 - M.traffic().share(had) < plan.LEAST_GAP:
            problems.append(f"policy {w}: its base loses less than {plan.LEAST_GAP}")
        for kind in plan.KINDS:
            way = material.drawn(w).changes[kind]
            if runs.in_engine(way.rules) != (material.changed(w, kind), 0, 0):
                problems.append(f"policy {w}, {kind}: the changed list leaves a point undecided")
        problems += [f"policy {w}: scattered errors {n} fall at other than as many arrivals"
                     for n in range(plan.READINGS)
                     if named_otherwise(w, material.scattered(w, n))
                     != named_otherwise(w, material.labels(material.misread(w, n)))]
    counts = counted()
    problems += [f"§1's {name}: {counts[name]}, not {plan.COUNTED[name]}"
                 for name in plan.COUNTED if counts[name] != plan.COUNTED[name]]
    return {"what": "the material is the one §1 counted, and the suite is green",
            "digests": got, "suite": tests, "problems": problems, "passes": not problems}, counts


# ---------------------------------------------------------------------------
# DR-g2: the closed packages, the drafter's runs, and the log a plain way
# ---------------------------------------------------------------------------

def held_faults(who: Who, k: int) -> tuple[int, list[str]]:
    """Where the loop parts from the closed ones, with the policy as it was and a
    reviewer who never errs."""
    c, out = Cell("steady", who, "six", None), []
    rules, channel, pts = material.start(who, "six").rules, material.hears(c, k), M.points()
    ours = {arm: runs.play(c, k, arm) for arm in ("told", "no_memory", "checked", "table")}
    for arm in ("told", "no_memory"):
        a, b = editor.run(pts, rules, channel, editor.PARTS[arm]), ours[arm]
        if (a.rules, a.served) != (b.rules, b.served):
            out.append(f"{arm} is not edit/editor.py's")
    rows = editor.table(pts, rules, channel)
    if (rows.served, rows.final[:3]) != (ours["table"].served, ours["table"].final[:3]):
        out.append("table is not edit/editor.py's")
    a, b = SK.run(pts, rules, channel, runs.CHECK), ours["checked"]
    if ((a.run.rules, a.run.served, a.counts.refused)
            != (b.rules, b.served, sum(s.refused for s in b.steps))):
        out.append("checked is not selfcheck/check.py's")
    return (sum(len(x.steps) for x in ours.values()), [f"{who} draw {k}: {p}" for p in out])


class Event(NamedTuple):
    arrival: int
    ticket: Any
    bit: int
    queue: str
    was_decided: bool | None       # None for a silent pass


class Listening(loop.Heard):
    """What a run has heard, with a plain list of all of it kept beside, from
    which nothing is ever dropped."""

    def __init__(self) -> None:
        super().__init__()
        self.all: list[Event] = []

    def passed(self, j: int, bit: int, queue: str) -> None:
        super().passed(j, bit, queue)
        self.all.append(Event(j, None, bit, queue, None))

    def noticed(self, j: int, ticket: Any, bit: int, says: str, was_decided: bool) -> None:
        super().noticed(j, ticket, bit, says, was_decided)
        self.all.append(Event(j, ticket, bit, says, was_decided))


def plainly(heard: Sequence[Event], since: int, d: Decided) -> Told:
    """What the log should read of a list: the passes and each ticket's last
    notice, of what was heard at arrival `since` or later."""
    now = [e for e in heard if e.arrival >= since]
    last = {e.ticket: e for e in now if e.was_decided is not None}
    return Told(sum(queue_at(d, e.bit) == e.queue for e in now if e.was_decided is None),
                *(sum(queue_at(d, e.bit) == e.queue for e in last.values()
                      if e.was_decided is kind) for kind in (True, False)))


def listened_faults(c: Cell, k: int, arm: str) -> tuple[int, list[str]]:
    """Where what a run remembers parts from the plain list, read on the list the
    run has and on the one it started from."""
    how, channel, pts = runs.HOW[arm], material.hears(c, k), M.points()
    first = material.start(c.who, c.start)
    play = loop.Play(pts, first.rules, how)
    play.heard, readings, out = Listening(), 0, []
    for j in range(len(channel.arrivals)):
        play.arrival(j, channel)
        if (j + 1) % EVERY:
            continue
        since = max(0, j + 1 - how.window if how.window else 0,
                    how.empties_at if how.empties_at and j >= how.empties_at else 0)
        for d in (play.here.alone, first.decided):
            readings += 1
            if play.heard.reads(d) != plainly(play.heard.all, since, d):
                out.append(f"{c.who} {c.start} {c.x} draw {k} {arm}: after arrival {j} the log "
                           "counts otherwise than a plain list")
    return readings, out


# ---------------------------------------------------------------------------
# What runs, and where
# ---------------------------------------------------------------------------

Job = tuple[str, tuple[Any, ...]]


def jobs() -> list[Job]:
    """Every run of the checks. None is on one of the twenty new policies."""
    return [*(("listened", x) for x in LISTENED), *(("held", x) for x in HELD),
            *(("rehearsal", x) for x in sorted(material.run_list(material.spent_policies(), (1,)),
                                               key=runs.weight))]


def do(job: Job) -> tuple[Job, Any, list[str]]:
    what, args = job
    if what == "rehearsal":
        return (job, *runs.one(args))
    return (job, *(held_faults if what == "held" else listened_faults)(*args))


def outcomes(done: runs.Done) -> list[Any]:
    """The rows §7's digests are taken of, sorted by each one's JSON."""
    total = M.traffic().total
    return sorted(([c.what, material.index(c.who), c.start, c.x, k, arm,
                    f"{float(F(m.traffic.end, total)):.12f}", sum(m.notices)]
                   for (c, k, arm), m in done.items()),
                  key=lambda x: json.dumps(x, separators=(",", ":")))


Got = dict[Job, tuple[Any, list[str]]]


def gate_arms(done: Got) -> dict[str, Any]:
    held = [x for (what, _), x in done.items() if what == "held"]
    listened = [x for (what, _), x in done.items() if what == "listened"]
    problems = [p for _, bad in (*held, *listened) for p in bad]
    ran = {run: m for (what, run), (m, _) in done.items() if what == "rehearsal"}
    digest = M.sha(outcomes(ran))
    if digest != plan.REHEARSED_R1_SHA:
        problems.append(f"the rehearsal's draw r1 gives {digest}, not §7's digest")
    return {"what": "the arms are the ones the drafter ran, and the closed packages' where "
                    "nothing changes", "digest": digest, "rehearsal_runs": len(ran),
            "held_runs": 4 * len(held), "held_notices": sum(n for n, _ in held),
            "readings_of_the_log": sum(n for n, _ in listened),
            "problems": problems, "passes": not problems}


def gate_holds(done: Got) -> dict[str, Any]:
    whole = {run: x for (what, run), x in done.items() if what == "rehearsal"}
    ran = {run: m for run, (m, _) in whole.items()}
    problems = [p for _, bad in whole.values() for p in bad] + runs.pair_faults(ran)
    leaked = EG.names_leaked(Path(loop.__file__))
    if leaked:
        problems.append(f"drift/loop.py names the truth: {leaked}")
    return {"what": "what must hold does, and the loop names no truth", "runs": len(ran),
            "notices": sum(sum(m.notices) for m in ran.values()), "forbidden_names": leaked,
            "problems": problems, "passes": not problems}


def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    runs.ready([*material.spent_policies(), *material.new_policies()])
    todo = jobs()
    with runs.pool() as workers:
        pending = workers.map_async(do, todo, chunksize=1)
        tests = run_suite() if suite else {"ran": False, "passes": None}
        g1, counts = gate_material(tests)
        done = {job: (got, bad) for job, got, bad in pending.get()}
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(g1, gate_arms(done), gate_holds(done), plan.gate_signature(), counts,
                  {run: m for (what, run), (m, _) in done.items() if what == "rehearsal"})


def report(c: Checks) -> None:
    for name, g in (("DR-g1", c.g1), ("DR-g2", c.g2), ("DR-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        DR-g2: {c.g2['rehearsal_runs']} runs on the rehearsal's policies, "
          f"{c.g2['held_runs']} beside the closed packages', at {c.g2['held_notices']} notices, "
          f"and {c.g2['readings_of_the_log']} readings of the log")
    print(f"        DR-g3: {c.g3['runs']} whole runs, at {c.g3['notices']} notices")
    print(f"  DR-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
