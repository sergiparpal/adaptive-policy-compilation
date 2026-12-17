"""
`ED-g1` to `ED-g4` of `PLAN_EDIT.md` §7: the blocking checks, all free. They run
before any record of the plan is written, and **any failure stops the plan
before a figure exists**. They were written and run before the signature, so
that a failure would become a fix to the draft rather than a signed amendment.

  ED-g1  The material is the one §1 counted. The suite is green; the policies,
         the bases and the draws give §7's digests; every policy is decided
         exactly by its own list in a fresh rung 2 engine, and its last rule is
         its only catch-all; every base loses a hundredth of the traffic or
         more; §1's counts come back as the plan prints them.
  ED-g2  The edit is the one the drafter ran. On the four recorded compiles,
         under the three draws and every arm but `undo`, the final lists' right
         points give §7's digest. On the hidden policy's first damaged copy at
         each level, under the first draw, every arm that edits chooses what
         `plain_run` chooses, which shares no code with `edit/editor.py` and
         installs every candidate in a fresh rung 2 engine: the same list after
         the first `PLAIN_NOTICES` notices, heard at the same arrivals.
  ED-g3  What must hold does, and the edit reads no truth. On the same copies,
         every arm whole: a fresh engine decides the final list as the stage
         read it; with the memory on and a queue named, every noticed ticket
         ends as its notice says; `table` breaks nothing; `undo` puts the ticket
         of every notice right, or raises. And `edit/editor.py` names no truth,
         in a name or in a string.
  ED-g4  The signature.

**No arm runs here on any of the twenty policies** (§5, rule H). `jobs` is the
whole list of what does run, and a test reads it.
"""

from __future__ import annotations

import json
import statistics
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable, Sequence

from channel import plan as CP
from escalations import gates as esc_gates
from harness.domain import ACTIONS, ATTRIBUTES, DOMAINS, NUMERIC_ATTRS, Case
from manual.compile import install, rules_of
from nested import gates as NG
from reuse.gates import run_suite

from . import editor, material, plan, runs
from .lists import WHOLE, Rules, case_of, from_answer, queue_at, values
from .material import Level

FIRST_COPY, FIRST_DRAW = "hidden/0", 1
PLAIN_NOTICES = 25                 # a plain run stops there: it installs every candidate
EDITS = tuple(editor.PARTS)        # the arms that edit a rule
# Beside `nested/gates.py`'s, the names by which this package knows the truth.
FORBIDDEN = NG.FORBIDDEN | {"policy", "policy_of", "hidden", "labels", "material", "traffic",
                            "weights", "agreed", "lost"}


@dataclass
class Checks:
    eg1: dict
    eg2: dict
    eg3: dict
    eg4: dict
    counts: dict

    @property
    def blocking_pass(self) -> bool:
        return self.eg1["passes"] and self.eg2["passes"] and self.eg3["passes"]


# ---------------------------------------------------------------------------
# ED-g1: §1's counts, as the plan prints them
# ---------------------------------------------------------------------------

def printed(xs: Iterable[Any], places: int) -> str:
    return " · ".join(f"{float(x):.{places}f}" for x in xs)


def parts(lost: Sequence[Sequence[F]], places: int) -> str:
    """Of what several lists lose, summed: no rule, the right queue absent, beaten."""
    sums = [sum(x[i] for x in lost) for i in range(3)]
    return printed((s / sum(sums) for s in sums), places)


def of_base(who: int | str, level: Level) -> dict[str, Any]:
    """What §1 counts of a base, without any arm."""
    s, pts, t = runs.start(who, level), material.points(), material.traffic()
    decided = [queue_at(s.decided, pts.mask(x)) for x in material.arrivals()]
    labels = material.labels(s.policy)
    undecided = [q is None for q in decided]
    wrong = [q is not None and q != b for q, b in zip(decided, labels)]
    heard = [sum(u or (w and r) for u, w, r in zip(undecided, wrong, material.reports(k)))
             for k in (1, 2, 3)]
    return {"gap": 1 - t.share(s.agreed), "space": 1 - F(s.agreed.bit_count(), pts.n),
            "lost": [t.share(m) for m in s.lost], "wrong": sum(wrong), "undecided": sum(undecided),
            "notices": heard}


def row_of(bases: Sequence[dict[str, Any]]) -> str:
    """A row of §1's table."""
    gaps, notices = [b["gap"] for b in bases], [n for b in bases for n in b["notices"]]
    return " | ".join((
        printed(statistics.quantiles(gaps, n=4), 4), f"{float(max(gaps)):.4f}",
        printed(statistics.quantiles([b["space"] for b in bases], n=4), 4),
        f"{statistics.median(b['wrong'] for b in bases):g}",
        f"{min(notices)} · {statistics.median(notices):g}", parts([b["lost"] for b in bases], 2)))


def carry(who: int | str, level: Level) -> int:
    """How many of a base's damages, each undone alone, give back a tenth of its
    gap or more."""
    s, pts, t = runs.start(who, level), material.points(), material.traffic()
    had = t.share(s.agreed)
    return sum(1 for d in s.base.damages
               if t.share(material.agreed(pts.decide(s.base.rules_of(
                   s.base.undone(s.base.placed, [d]))), s.policy)) - had >= (1 - had) / 10)


def compiled() -> dict[int, list[list[F]]]:
    """The traffic every valid recorded compile loses, in its three parts, by the
    level of what it was compiled from. `PLAN_HANDED.md`'s own were all compiled
    from the prose, and those that carried labels are left out."""
    out: dict[int, list[list[F]]] = {}
    pts, t, p = material.points(), material.traffic(), material.hidden()
    for path in plan.COMPILE_RECORDS:
        for r in json.loads(path.read_text())["rows"]:
            level = r.get("level", 2)
            labelled = "level" not in r and "A_0" not in r["id"]
            if labelled or not r["valid"] or r["payload"] is None:
                continue
            rules = from_answer(rules_of(r["payload"])[0], pts.space)[0]
            out.setdefault(level, []).append(
                [t.share(m) for m in material.lost(rules, pts.decide(rules), p)])
    return dict(sorted(out.items()))


def counted() -> dict[str, Any]:
    """§1's counts and §0's share of the arriving tickets, in `plan.COUNTED`'s form."""
    pts, t = material.points(), material.traffic()
    per = {b: of_base(*b) for b in material.stage_bases()}
    at = {level: [per[i, level] for i in range(plan.POLICIES)] for level in plan.LEVELS}
    heard = [0, 0, 0, 0]
    for j, ticket in enumerate(material.arrivals()):
        bit = pts.mask(ticket)
        heard[0] |= bit
        for k in (1, 2, 3):
            if material.reports(k)[j]:
                heard[k] |= bit
    answers = {}
    for level, lost in compiled().items():
        gap = statistics.median(sum(x) for x in lost)
        answers[str(level)] = f"{len(lost)} | 0" if not any(map(any, lost)) else (
            f"{len(lost)} | {float(gap):.4f} | {parts(lost, 3)}")
    return {
        "bases": {**{str(level): row_of(at[level]) for level in plan.LEVELS},
                  "one damage": row_of([b for kind in plan.KINDS for b in at[kind]])},
        "least_notices": min(n for b in per.values() for n in b["notices"]),
        "with_an_undecided_arrival": sum(b["undecided"] > 0 for b in per.values()),
        "carry_a_tenth": {str(m): {str(n): c for n, c in sorted(Counter(
            carry(i, m) for i in range(plan.POLICIES)).items())} for m in plan.MANY},
        "rehearsal_six": parts([of_base(f"hidden/{j}", plan.ROW_MANY)["lost"]
                                for j in range(plan.REHEARSED[plan.ROW_MANY])], 2),
        "tickets": len(set(material.arrivals())),
        "tickets_traffic": printed([t.share(heard[0])], 4),
        "halves_traffic": printed(map(t.share, heard[1:]), 4),
        "compiled": answers,
    }


def digests() -> dict[str, Any]:
    """§7's table."""
    return {"policies": material.sha([material.written(material.policy(i).rules)
                                      for i in range(plan.POLICIES)]),
            "bases": material.sha([material.written(material.base(*b).rules)
                                   for b in material.stage_bases()]),
            "rehearsal": material.sha([material.written(material.base(*b).rules)
                                       for b in material.rehearsal_bases()]),
            "draws": [CP.draws_digest(r) for r in plan.DRAWS]}


EXPECTED = {"policies": plan.POLICIES_SHA, "bases": plan.BASES_SHA,
            "rehearsal": plan.REHEARSED_SHA, "draws": list(plan.DRAWS_SHA16)}


def gate_material(tests: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    got = digests()
    problems += [f"the {name} give {got[name]}, not §7's" for name in EXPECTED
                 if got[name] != EXPECTED[name]]
    for i in range(plan.POLICIES):
        p = material.policy(i)
        if runs.in_engine(p.rules) != (p.truth, 0, 0):
            problems.append(f"policy {i}: its own list does not decide it")
        if [r.box == WHOLE for r in p.rules] != [False] * (len(p.rules) - 1) + [True]:
            problems.append(f"policy {i}: its last rule is not its only catch-all")
    problems += [f"base {b}: it loses less than {plan.LEAST_GAP} of the traffic"
                 for b in material.stage_bases()
                 if 1 - material.traffic().share(runs.start(*b).agreed) < plan.LEAST_GAP]
    counts = counted()
    problems += [f"§1's {name}: {counts[name]}, not {plan.COUNTED[name]}"
                 for name in plan.COUNTED if counts[name] != plan.COUNTED[name]]
    return {"what": "the material is the one §1 counted, and the suite is green",
            "digests": got, "suite": tests, "problems": problems, "passes": not problems}, counts


# ---------------------------------------------------------------------------
# ED-g2: the same edit written the long way, every candidate in a fresh engine
# ---------------------------------------------------------------------------

Limits = dict[str, frozenset]      # the values a rule allows each attribute it limits


class Plain:
    """A list as §3 writes one, installed."""

    def __init__(self, rules: list[tuple[Limits, str]]) -> None:
        self.rules = rules
        got = install([{"conditions": [{"attr": a, "op": "in",
                                        "value": [v for v in DOMAINS[a] if v in allowed]}
                                       for a, allowed in limits.items()]
                        or [{"attr": "severity", "op": "gte", "value": 1}], "action": queue}
                       for limits, queue in rules], material.points().space)
        if got.rejected:
            raise RuntimeError(f"the engine rejected {got.rejected[:2]}")
        self.engine = got.engine
        self.place = {r.rule_id: i for i, r in enumerate(got.rules)}

    def at(self, case: Case) -> tuple[str | None, int | None]:
        """The queue named at a ticket, and the first rule left unbeaten there."""
        outcome, winner, left = self.engine.decide(case)
        if outcome == "ACTION":
            return winner.action, self.place[winner.rule_id]
        return None, self.place[left[0].rule_id] if left else None

    def otherwise(self, other: Plain) -> int:
        """How many points the two decide otherwise."""
        (a, *rest_a), (b, *rest_b) = (runs.read_engine(x.engine) for x in (self, other))
        return material.points().n - sum((x & y).bit_count()
                                         for x, y in zip((*a, *rest_a), (*b, *rest_b)))


def plainly_widened(limits: Limits, case: Case) -> tuple[Limits, int]:
    out, n = {}, 0
    for a, allowed in limits.items():
        v = getattr(case, a)
        if v not in allowed:
            n += 1
            low, high = min(allowed), max(allowed)
            between = {x for x in DOMAINS[a] if v < x < low or high < x < v}
            allowed = allowed | {v} | (between if a in NUMERIC_ATTRS else set())
        if len(allowed) < len(DOMAINS[a]):
            out[a] = allowed
    return out, n


def plain_edit(now: Plain, case: Case, may: frozenset[str],
               others: list[tuple[Case, frozenset[str]]], p: editor.Parts) -> Plain | None:
    """§3's block, line by line."""
    owner = now.at(case)[1]
    settled = [(c, m) for c, m in others if now.at(c)[0] in m] if p.remembers else []
    needs = [(i, *plainly_widened(limits, case), queue)
             for i, (limits, queue) in enumerate(now.rules) if queue in may]
    for k in range(len(ATTRIBUTES) + 1 if p.widens else 1):
        count = []
        for i, wide, n, queue in needs:
            if n != k:
                continue
            rest = now.rules[:i] + now.rules[i + 1:]
            above = None if owner is None or owner == i else owner - (owner > i)
            for where, j in enumerate((above, i)):
                if j is None:
                    continue
                trial = Plain(rest[:j] + [(wide, queue)] + rest[j:])
                if trial.at(case)[0] == queue and all(trial.at(c)[0] in m for c, m in settled):
                    count.append((now.otherwise(trial) if p.keeps else 0, i, where, trial))
        if count:
            return min(count, key=lambda c: c[:3])[3]
    return None


def plain_run(rules: Rules, channel: editor.Channel, p: editor.Parts, most: int
              ) -> tuple[Plain, list[int]]:
    """The list after the first `most` notices, and the arrivals that drew them."""
    now = Plain([({a: frozenset(vs) for a, vs in values(r.box)}, r.queue) for r in rules])
    may_be: dict[Case, frozenset[str]] = {}
    heard: list[int] = []
    for j, ticket in enumerate(channel.arrivals):
        case = case_of(ticket)
        x = now.at(case)[0]
        if x is not None and (x == channel.says[j] or not channel.reports[j]):
            continue
        may = (frozenset([channel.says[j]]) if p.named
               else may_be.get(case, frozenset(ACTIONS)) - {x})
        got = plain_edit(now, case, may, [(c, m) for c, m in may_be.items() if c != case], p)
        if got is None and p.named:
            row = {a: frozenset([getattr(case, a)]) for a in ATTRIBUTES}
            got = Plain([(row, channel.says[j])] + now.rules)
        now = got or now
        may_be[case] = may
        heard.append(j)
        if len(heard) == most:
            break
    return now, heard


def plain_faults(who: str, level: Level, k: int, arm: str) -> tuple[int, list[str]]:
    """Where the stage's edit parts from the plain one, over the first notices."""
    start, channel = runs.start(who, level), runs.hears(who, level, k, arm)
    plain, heard = plain_run(start.rules, channel, editor.PARTS[arm], PLAIN_NOTICES)
    last = heard[-1] + 1 if len(heard) == PLAIN_NOTICES else len(channel.arrivals)
    got = editor.run(material.points(), start.rules,
                     editor.Channel(*(x[:last] for x in channel)), editor.PARTS[arm])
    out = []
    if [x.arrival for x in got.steps] != heard:
        out.append("it hears other notices than the plain version")
    if ([({a: frozenset(vs) for a, vs in values(r.box)}, r.queue) for r in got.rules]
            != plain.rules):
        out.append("it ends with another list than the plain version")
    return len(heard), [f"{who} {level} draw {k} {arm}: {p}" for p in out]


# ---------------------------------------------------------------------------
# What runs, and where
# ---------------------------------------------------------------------------

Job = tuple[str, tuple[int | str, Level | None, int, str]]


def jobs() -> list[Job]:
    """Every run of the checks. None starts from one of the twenty policies."""
    out: list[Job] = [("compile", (name, None, k, arm)) for name in sorted(plan.COMPILES)
                      for k in (1, 2, 3) for arm in plan.ARMS if arm != "undo"]
    for level in plan.LEVELS:
        here = (FIRST_COPY, level, FIRST_DRAW)
        out += [("plain", (*here, arm)) for arm in EDITS]
        out += [("whole", (*here, arm)) for arm in plan.ARMS]
    return out


def do(job: Job) -> tuple[Job, Any, list[str]]:
    what, run = job
    if what == "plain":
        n, bad = plain_faults(*run)
        return job, n, bad
    m, bad = runs.one(run)
    return job, m, bad


def outcomes(done: dict[tuple, runs.Measured], bases: Iterable[tuple[int | str, Level | None]],
             arms: Sequence[str]) -> list[Any]:
    """`[…, k, [untouched, then each arm]]`, the right points over the space: what
    §7's and §8's outcome digests are taken of."""
    return [[who, *([] if level is None else [level]), k,
             [runs.start(who, level).agreed.bit_count()]
             + [done[who, level, k, arm].points for arm in arms]]
            for who, level in bases for k in (1, 2, 3)]


def gate_edit(done: dict[Job, tuple[Any, list[str]]]) -> dict[str, Any]:
    ran = {run: m for (what, run), (m, _) in done.items() if what == "compile"}
    rows = outcomes(ran, [(name, None) for name in sorted(plan.COMPILES)],
                    [a for a in plan.ARMS if a != "undo"])
    got = material.sha(rows)
    problems = [p for (what, _), (_, bad) in done.items() if what != "whole" for p in bad]
    if got != plan.COMPILES_OUTCOMES_SHA:
        problems.append(f"the recorded compiles give {got}, not §7's digest")
    for name, want in plan.COMPILES_TOLD.items():
        told = tuple(ran[name, None, k, "told"].points for k in (1, 2, 3))
        if told != want:
            problems.append(f"{name}: told ends at {told}, not {want}")
    plain = [n for (what, _), (n, _) in done.items() if what == "plain"]
    return {"what": "the edit is the one the drafter ran, and a plain version chooses the same",
            "digest": got, "runs_on_compiles": len(ran), "plain_runs": len(plain),
            "plain_notices": sum(plain), "problems": problems, "passes": not problems}


def names_leaked(path: Path) -> list[str]:
    """The names of a truth a module uses, in its code or whole in a string."""
    return sorted((esc_gates.names_in(path) | NG.literals_in(path)) & FORBIDDEN)


def gate_holds(done: dict[Job, tuple[Any, list[str]]]) -> dict[str, Any]:
    whole = {run: (m, bad) for (what, run), (m, bad) in done.items() if what == "whole"}
    problems = [p for _, bad in whole.values() for p in bad]
    leaked = names_leaked(Path(editor.__file__))
    if leaked:
        problems.append(f"edit/editor.py names the truth: {leaked}")
    return {"what": "what must hold does, and the edit names no truth", "runs": len(whole),
            "notices": sum(m.notices for m, _ in whole.values()), "forbidden_names": leaked,
            "problems": problems, "passes": not problems}


def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    runs.warm([FIRST_COPY])
    todo = sorted(jobs(), key=lambda j: runs.weight(j[1]))
    with runs.pool() as workers:
        pending = workers.map_async(do, todo, chunksize=1)
        tests = run_suite() if suite else {"ran": False, "passes": None}
        eg1, counts = gate_material(tests)
        done = {job: (m, bad) for job, m, bad in pending.get()}
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(eg1, gate_edit(done), gate_holds(done), plan.gate_signature(), counts)


def report(c: Checks) -> None:
    for name, g in (("ED-g1", c.eg1), ("ED-g2", c.eg2), ("ED-g3", c.eg3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
    s = c.eg1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        ED-g2: {c.eg2['runs_on_compiles']} runs on the recorded compiles, and "
          f"{c.eg2['plain_runs']} of the plain version, at {c.eg2['plain_notices']} notices")
    print(f"        ED-g3: {c.eg3['runs']} whole runs, at {c.eg3['notices']} notices")
    g4 = c.eg4
    print(f"  ED-g4: {'PASS' if g4['passes'] else 'UNSIGNED'}  {g4['found']} "
          f"signature line(s), {g4['unsigned']} blank")
