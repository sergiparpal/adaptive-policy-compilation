"""
`SC-g1` to `SC-g4` of `PLAN_SELFCHECK.md` §7: the blocking checks, all free. They
run before any record of the plan is written, and **any failure stops the plan
before a figure exists**. They were written and run before the signature, so
that a failure would become a fix to the draft rather than a signed amendment.

  SC-g1  The material is the one §1 counted. The suite is green; the policies and
         their bases give §7's digests; no policy is one another plan spent;
         every policy is decided exactly by its own list in a fresh rung 2
         engine; every base loses a hundredth of the traffic or more; §1's
         counts come back as the plan prints them.
  SC-g2  The check is the one the drafter ran. With the check off it is `told`,
         and with a coin that never falls it is `table`. On the rehearsal's 204
         starts, under the three draws, the seven new arms' final lists give §7's
         digest. And `plain_run`, which shares no code with `check.py`, keeps the
         log as a list and installs every candidate in a fresh rung 2 engine,
         ends with the same list after the first `PLAIN_NOTICES` notices.
  SC-g3  What must hold does, and the check reads no truth. On the hidden
         policy's first copy at each level, every arm whole: a fresh engine
         decides the final list as the stage read it, and every noticed ticket
         ends as its notice says. The rehearsal's own runs are held to the same.
         And `check.py` names no truth and no traffic, in a name or in a string.
  SC-g4  The signature.

**No arm runs here on any of the twenty new policies** (§5, rule H). `jobs` is
the whole list of what does run, and a test reads it.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Iterable, NamedTuple, Sequence

from edit import editor
from edit import gates as EG
from edit import material as M
from edit.editor import Channel
from edit.lists import Rules, case_of, queue_at, values
from harness.domain import ATTRIBUTES, Case
from reuse.gates import run_suite

from . import check, material, plan, runs
from .check import Coin, Price
from .material import Base_of, Level, Who

FIRST_COPY, FIRST_DRAW = "hidden/0", 1
TWO_COPIES = (("hidden/0", 1), ("hidden/1", 2))    # each under a draw of its own
PLAIN_NOTICES = 14                 # a plain run stops there: it installs every candidate


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    counts: dict
    rehearsed: dict[runs.Run_of, runs.Measured]    # the stage reads them for SC-h

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]


# ---------------------------------------------------------------------------
# SC-g1: §1's counts, as the plan prints them
# ---------------------------------------------------------------------------

def of_base(who: int, level: M.Level) -> dict[str, Any]:
    """What §1 counts of a base, without any arm."""
    s, pts, t = material.start(who, level), M.points(), M.traffic()
    says = material.labels(who, level)
    got = [queue_at(s.decided, pts.mask(x)) for x in M.arrivals()]
    wrong = [q is not None and q != b for q, b in zip(got, says)]
    heard = [sum(q is None or (w and r) for q, w, r in zip(got, wrong, M.reports(k)))
             for k in (1, 2, 3)]
    return {"gap": 1 - t.share(s.agreed), "space": 1 - F(s.agreed.bit_count(), pts.n),
            "lost": [t.share(m) for m in s.lost], "wrong": sum(q != b for q, b in zip(got, says)),
            "undecided": got.count(None), "notices": heard}


def counted() -> dict[str, Any]:
    """§1's counts, in `plan.COUNTED`'s form."""
    per = {b: of_base(*b) for b in material.stage_bases()}
    at = {level: [per[i, level] for i in range(plan.POLICIES)] for level in plan.LEVELS}
    one = [b for kind in plan.KINDS for b in at[kind]]
    return {
        "bases": {**{str(level): EG.row_of(at[level]) for level in plan.LEVELS},
                  "one damage": EG.row_of(one)},
        "least_notices": min(n for b in per.values() for n in b["notices"]),
        "with_an_undecided_arrival": sum(b["undecided"] > 0 for b in per.values()),
        "one_damage_under_a_tenth": sum(b["gap"] < F(1, 10) for b in one),
    }


EXPECTED = {"policies": plan.POLICIES_SHA, "bases": plan.BASES_SHA}


def gate_material(tests: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    got = material.digests()
    problems += [f"the {name} give {got[name]}, not §7's" for name in EXPECTED
                 if got[name] != EXPECTED[name]]
    spent = material.other_policies()
    for i in range(plan.POLICIES):
        p = material.policy(i)
        if runs.in_engine(p.rules) != (p.truth, 0, 0):
            problems.append(f"policy {i}: its own list does not decide it")
        problems += [f"policy {i} is one of {whose}'s" for whose, them in spent.items()
                     if p.rules in them]
    problems += [f"base {b}: it loses less than {plan.LEAST_GAP} of the traffic"
                 for b in material.stage_bases()
                 if 1 - M.traffic().share(material.start(*b).agreed) < plan.LEAST_GAP]
    counts = counted()
    problems += [f"§1's {name}: {counts[name]}, not {plan.COUNTED[name]}"
                 for name in plan.COUNTED if counts[name] != plan.COUNTED[name]]
    return {"what": "the material is the one §1 counted, and the suite is green",
            "digests": got, "suite": tests, "problems": problems, "passes": not problems}, counts


# ---------------------------------------------------------------------------
# SC-g2: the check off, everything refused, and the check the long way
# ---------------------------------------------------------------------------

def ends_faults(who: Who, level: Level, k: int, arm: str) -> tuple[int, list[str]]:
    """With the check off, `told`; with a coin that never falls, `table`."""
    pts, rules = M.points(), material.start(who, level).rules
    channel = material.hears(who, level, k, plan.ERRS.get(arm))
    out = []
    told = editor.run(pts, rules, channel, editor.PARTS["told"])
    if not runs.same(told, check.run(pts, rules, channel).run):
        out.append("with the check off it is not told")
    table = editor.table(pts, rules, channel)
    rows = check.run(pts, rules, channel, coin=Coin("a coin that never falls", 0)).run
    if (table.served, table.final[:3]) != (rows.served, rows.final[:3]):
        out.append("with every edit refused it is not table")
    return len(told.steps), [f"{who} {level} draw {k} {arm}: {p}" for p in out]


class Passed(NamedTuple):
    case: Case
    queue: str


class Noticed(NamedTuple):
    case: Case
    says: str
    was_decided: bool


def one_ticket(limits: EG.Limits) -> bool:
    return len(limits) == len(ATTRIBUTES) and all(len(v) == 1 for v in limits.values())


def tally(now: EG.Plain, passes: Sequence[Passed], notices: Sequence[Noticed]) -> list[int]:
    """The silent passes a list decides as they were served, and the notices of
    each kind it decides as they say: the list without its tickets' rows."""
    alone = EG.Plain([r for r in now.rules if not one_ticket(r[0])])
    at = {c: alone.at(c)[0] for c in {x.case for x in (*passes, *notices)}}
    return [sum(at[x.case] == x.queue for x in passes),
            *(sum(at[x.case] == x.says for x in notices if x.was_decided is kind)
              for kind in (True, False))]


def plain_edit(now: EG.Plain, case: Case, says: str, before: Sequence[Noticed],
               passes: Sequence[Passed], notices: Sequence[Noticed], price: Price
               ) -> tuple[EG.Plain | None, int]:
    """§3's edit and its check, line by line; and how many placements it refused."""
    owner, was, refused = now.at(case)[1], tally(now, passes, notices), 0
    needs = [(i, *EG.plainly_widened(limits, case)) for i, (limits, queue) in enumerate(now.rules)
             if queue == says]
    for k in range(len(ATTRIBUTES) + 1):
        left = []
        for i, wide, n in needs:
            if n != k:
                continue
            rest = now.rules[:i] + now.rules[i + 1:]
            above = None if owner is None or owner == i else owner - (owner > i)
            for where, j in enumerate((above, i)):
                if j is None:
                    continue
                trial = EG.Plain(rest[:j] + [(wide, says)] + rest[j:])
                if trial.at(case)[0] != says or any(trial.at(x.case)[0] != x.says
                                                    for x in before):
                    continue
                then = tally(trial, passes, notices)
                turned, right, unasked = (was[0] - then[0], then[1] - was[1], then[2] - was[2])
                if turned > price.decided * right + price.undecided * unasked:
                    refused += 1
                else:
                    left.append((now.otherwise(trial), i, where, trial))
        if left:
            return min(left, key=lambda c: c[:3])[3], refused
    return None, refused


def plain_run(rules: Rules, channel: Channel, price: Price, most: int
              ) -> tuple[EG.Plain, list[int], int]:
    """The list after the first `most` notices, the arrivals that drew them, and
    the placements refused."""
    now = EG.Plain([({a: frozenset(vs) for a, vs in values(r.box)}, r.queue) for r in rules])
    passes: list[Passed] = []
    notices: list[Noticed] = []
    heard, refused = [], 0
    for j, ticket in enumerate(channel.arrivals):
        case, says = case_of(ticket), channel.says[j]
        x = now.at(case)[0]
        if x is not None and (x == says or not channel.reports[j]):
            by_its_row = any(one_ticket(limits) and all(getattr(case, a) in v
                                                        for a, v in limits.items())
                             for limits, _ in now.rules)
            if not by_its_row:
                passes.append(Passed(case, x))
            continue
        before = [n for n in notices if now.at(n.case)[0] == n.says]
        notices.append(Noticed(case, says, x is not None))
        got, no = plain_edit(now, case, says, before, passes, notices, price)
        refused += no
        now = got or EG.Plain([({a: frozenset([getattr(case, a)]) for a in ATTRIBUTES}, says)]
                              + now.rules)
        heard.append(j)
        if len(heard) == most:
            break
    return now, heard, refused


def plain_faults(who: Who, level: Level, k: int, arm: str) -> tuple[int, list[str]]:
    """Where the stage's check parts from the plain one, over the first notices."""
    rules = material.start(who, level).rules
    channel = material.hears(who, level, k, plan.ERRS.get(arm))
    plain, heard, refused = plain_run(rules, channel, runs.PRICES[arm], PLAIN_NOTICES)
    last = heard[-1] + 1 if len(heard) == PLAIN_NOTICES else len(channel.arrivals)
    got = check.run(M.points(), rules, Channel(*(x[:last] for x in channel)), runs.PRICES[arm])
    out = []
    if [x.arrival for x in got.run.steps] != heard:
        out.append("it hears other notices than the plain version")
    if ([({a: frozenset(vs) for a, vs in values(r.box)}, r.queue) for r in got.run.rules]
            != plain.rules):
        out.append("it ends with another list than the plain version")
    if got.counts.refused != refused:
        out.append("it refuses more or fewer placements than the plain version")
    return len(heard), [f"{who} {level} draw {k} {arm}: {p}" for p in out]


# ---------------------------------------------------------------------------
# What runs, and where
# ---------------------------------------------------------------------------

Job = tuple[str, runs.Run_of]
FAULTS = {"ends": ends_faults, "plain": plain_faults}


def jobs() -> list[Job]:
    """Every run of the checks. None starts from one of the twenty new policies."""
    out: list[Job] = [("rehearsal", (*b, k, arm)) for b in material.rehearsal()
                      for k in (1, 2, 3) for arm in plan.ARMS]
    for level in plan.LEVELS:
        out += [("ends", (who, level, k, arm)) for who, k in TWO_COPIES
                for arm in ("told", "told_100")]
        out += [("plain", (FIRST_COPY, level, FIRST_DRAW, arm))
                for arm in ("checked", "checked_100")]
        out += [("whole", (FIRST_COPY, level, FIRST_DRAW, arm)) for arm in plan.BESIDE]
    return out


def do(job: Job) -> tuple[Job, Any, list[str]]:
    what, run = job
    return (job, *(FAULTS[what](*run) if what in FAULTS else runs.one(run)))


def outcomes(done: dict[runs.Run_of, runs.Measured], bases: Iterable[Base_of]) -> list[Any]:
    """`[who, level, k, [the right points over the space, arm by arm]]`: what
    §7's digest is taken of. `who` is written as `edit/` writes it."""
    return [[material.in_edit(who) if isinstance(who, str) else who, level, k,
             [done[who, level, k, arm].points for arm in plan.ARMS]]
            for who, level in bases for k in (1, 2, 3)]


Done = dict[Job, tuple[Any, list[str]]]


def of(done: Done, *kinds: str) -> dict[runs.Run_of, tuple[Any, list[str]]]:
    return {run: got for (what, run), got in done.items() if what in kinds}


def gate_check(done: Done) -> dict[str, Any]:
    ran = {run: m for run, (m, _) in of(done, "rehearsal").items()}
    ends, plain = of(done, "ends"), of(done, "plain")
    problems = [p for some in (ends, plain) for _, bad in some.values() for p in bad]
    digest = M.sha(outcomes(ran, material.rehearsal()))
    if digest != plan.REHEARSAL_SHA:
        problems.append(f"the rehearsal gives {digest}, not §7's digest")
    return {"what": "the check is the one the drafter ran, and a plain version chooses the same",
            "digest": digest, "rehearsal_runs": len(ran), "check_off_runs": len(ends),
            "plain_runs": len(plain), "plain_notices": sum(n for n, _ in plain.values()),
            "problems": problems, "passes": not problems}


def gate_holds(done: Done) -> dict[str, Any]:
    whole = of(done, "rehearsal", "whole")
    problems = [p for _, bad in whole.values() for p in bad]
    leaked = EG.names_leaked(Path(check.__file__))
    if leaked:
        problems.append(f"selfcheck/check.py names the truth: {leaked}")
    return {"what": "what must hold does, and the check names no truth", "runs": len(whole),
            "notices": sum(m.notices for m, _ in whole.values()), "forbidden_names": leaked,
            "problems": problems, "passes": not problems}


def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    runs.warm(material.rehearsal())
    todo = sorted(jobs(), key=lambda j: runs.weight(j[1]))
    with runs.pool() as workers:
        pending = workers.map_async(do, todo, chunksize=1)
        tests = run_suite() if suite else {"ran": False, "passes": None}
        g1, counts = gate_material(tests)
        done = {job: (got, bad) for job, got, bad in pending.get()}
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(g1, gate_check(done), gate_holds(done), plan.gate_signature(), counts,
                  {run: m for run, (m, _) in of(done, "rehearsal").items()})


def report(c: Checks) -> None:
    for name, g in (("SC-g1", c.g1), ("SC-g2", c.g2), ("SC-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        SC-g2: {c.g2['rehearsal_runs']} runs on the rehearsal's starts, "
          f"{c.g2['check_off_runs']} with the check off, and {c.g2['plain_runs']} of the plain "
          f"version, at {c.g2['plain_notices']} notices")
    print(f"        SC-g3: {c.g3['runs']} whole runs, at {c.g3['notices']} notices")
    print(f"  SC-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
