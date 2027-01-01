"""
The four blocking checks of `PLAN_REAL_ASKING.md` §7. All free, all run by `--dry-run`,
and any failure stops the plan before a figure exists.

  * **`AK-g1`**: the suite is green, the histories have §7's digests, and §1's counts come
    back.
  * **`AK-g2`**: the programs do what §3 says. `plain.py`, which shares no code with the
    first version, decides every arrival of draw 0 of the rehearsal's lists alike; all give
    the known answer on lists made up for the purpose; and a program whose notices and
    replies are written down beforehand decides the same with no other list in reach.
  * **`AK-g3`**: the rehearsal comes back: §0's two tables, what is said under the first, and
    the digest of its runs. With the closed plans' limit of notices put back, the closed
    records' figures do too.
  * **`AK-g4`**: the signature.

**NO PROGRAM RUNS PAST THE FIRST QUARTER OF A NEW LIST HERE** (§5, rule B): each is looked
at as `real_model/material.py` does, and nothing is printed of any but §1's sums. **Without
the histories none of this can run**, and the checks say so and fail (§9).
"""

from __future__ import annotations

import hashlib
import json
import multiprocessing
import os
import time
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace
from typing import Any, NamedTuple, Sequence

from grown.gates import run_suite
from real_capable import asking, message
from real_capable import plan as CM
from real_drift import material as RM
from real_drift.gates import decisions
from real_model import believe, loop
from real_model import material as OM
from real_model import plan as OM_plan

from . import material, plain, plan, play, rows
from .play import ASKS, CHECKS, FAILS, HEARS_ALL, KNOWS, LINE, NEVER, NOBODY, PAIR, WIDEST, Arm

WORKERS = min(8, os.cpu_count() or 1)


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    counts: dict
    looked: list                       # at each new history, `material.Looked`
    spent: list                        # of each list of the rehearsal, `Seen`

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]


class Seen(NamedTuple):
    """A list that was played."""
    row: list                          # what fixes its history
    counted: dict
    runs: list[dict]
    parts: list[str]                   # the programs that the second version decides otherwise
    problems: list[str]                # what its replies alone, or the closed records, say otherwise


# ---------------------------------------------------------------------------
# The two versions
# ---------------------------------------------------------------------------

RATES = {NOBODY: plain.NEVER_FAILS, KNOWS: plain.NEVER_FAILS, FAILS: plain.FAILS}


def apart(history: dict[str, Any], runs: Sequence[dict[str, Any]], n: int,
          again: Sequence[Arm] = play.TWICE) -> list[str]:
    """Of the runs of draw 0 and its first reviewer, those that `plain.py` decides otherwise,
    or that hear another number of complaints or replies."""
    year, out = plain.Year(history), []
    for r in runs:
        a = Arm(r["program"], r["reviewer"])
        if a in again and not r["draw"] and not r["copy"]:
            got = year.play(a.program, 0, RATES[a.reviewer], 0)
            if (got, year.complaints, year.replies) != (
                    decisions(r["right"], n), r["notices"], r["replies"]):
                out.append(rows.name_of(a))
    return out


# ---------------------------------------------------------------------------
# Nothing but a notice and a reply
# ---------------------------------------------------------------------------

class Script:
    """A channel, and somebody to ask, with everything they say written down beforehand."""

    def __init__(self, files: list[str], notices: list[Any], replies: list[Any]):
        self.files, self.notices, self.left = files, notices, iter(replies)

    def notice(self, j: int, gave: Any) -> Any:
        return self.notices[j]

    def of(self, n: loop.Notice) -> Any:
        return lambda k: next(self.left)


def by_its_replies_alone(history: dict[str, Any], opened: material.Opened, a: Arm) -> bool:
    """Whether a run comes out the same over a year that has no list but the first, from what
    was said in it and nothing else."""
    who = a.reviewer if a.reviewer != NOBODY else KNOWS
    person = play.Person(opened.knows, who, (opened.case, 0, 0))
    channel, notices, replies = play.channel_of(opened, a.program, 0, person), [], []
    notice, of = channel.notice, person.of

    def noted(into: list[Any], x: Any) -> Any:
        into.append(x)
        return x

    def replying(n: loop.Notice) -> Any:
        says = of(n)
        return lambda k: noted(replies, says(k))
    channel.notice = lambda j, gave: noted(notices, notice(j, gave))         # type: ignore
    person.of = replying                                                     # type: ignore
    first = loop.play(opened.field, channel, play.let_through(
        play.who_answers(opened, a.program, 0, person)), plan.NO_LIMIT)

    bare = OM.blind(history)
    script = Script(channel.files, notices, replies)
    shell = SimpleNamespace(case=opened.case, endings=message.Endings(bare), force=None)
    again = loop.play(bare, script, play.let_through(                        # type: ignore
        play.who_answers(shell, a.program, 0, script)), plan.NO_LIMIT)       # type: ignore
    return again.gave == first.gave


# ---------------------------------------------------------------------------
# The closed records
# ---------------------------------------------------------------------------

def closed_figures() -> dict[str, dict[str, Any]]:
    """What the closed plans' records keep of the rehearsal's lists: of each, for a program and
    a draw, how many arrivals it decided right after the first quarter, and with how many
    complaints and questions where they say it."""
    record = json.loads((CM.OUT / "asking.json").read_text())
    out = {x["case"]: {name: [list(map(int, d[:3])) for d in draws]
                       for name, draws in x["played"].items()}
           for x in (*record["lists"], *record["development"]["lists"])}
    return out | {x.case: {arm: [[n, None, None]] for arm, n in x.right.items()
                           if arm in play.CLOSED_FREE} for x in OM.spent()}


def with_the_limit(opened: material.Opened, name: str, draw: int) -> list[int] | None:
    """A program of the closed reading with its limit of notices, and its own weight."""
    person = play.Person(opened.knows, KNOWS, (opened.case, draw, 0))
    channel = material.Heard(opened.year, draw, name == asking.ALL_PAIR)
    who: Any = {asking.LINE: LINE, asking.WIDEST: WIDEST, asking.PAIR: PAIR,
                asking.ALL_PAIR: HEARS_ALL, asking.NEVER_FREE: NEVER}.get(name)
    if who:
        who = play.who_answers(opened, who, draw, person)
    elif name in asking.ASKS:
        who = play.Asks(opened, draw, person, asking.ASKS.index(name) + 1, plan.CLOSED_WEIGHS)
    else:
        return None
    got = channel.agreed(loop.play(
        opened.field, channel, play.let_through(who),
        plan.NO_LIMIT if name == asking.ALL_PAIR else OM_plan.NOTICES).gave)
    later = (1 << (opened.arrivals - opened.quarter)) - 1
    return [(int(got, 16) & later).bit_count(), channel.times, len(person.about)]


def unlike_the_closed(opened: material.Opened, runs: Sequence[dict[str, Any]],
                      want: dict[str, Any]) -> list[str]:
    """The programs whose figures are not the closed record's, in some draw."""
    later, out = (1 << (opened.arrivals - opened.quarter)) - 1, []
    mine = {(r["program"], r["draw"]): [(int(r["right"], 16) & later).bit_count(), None, None]
            for r in runs if r["program"] in play.CLOSED_FREE}
    for name, draws in want.items():
        got = [mine[name, d] if name in play.CLOSED_FREE else with_the_limit(opened, name, d)
               for d in range(len(draws))]
        if name in play.CLOSED_FREE:
            draws = [[d[0], None, None] for d in draws]
        if got[0] is not None and got != draws:
            out.append(f"{name} is not the closed record's")
    return out


# ---------------------------------------------------------------------------
# What runs, and where
# ---------------------------------------------------------------------------

def look(path: Path) -> material.Looked:
    return material.looked(path)


def see(job: tuple[material.Case, dict[str, Any]]) -> Seen:
    """A list of the rehearsal: every program, and the checks that stand on it."""
    case, want = job
    history, notices = RM.load(case.path), OM.looked(case.path).notices
    opened = material.Opened(history)
    runs = play.played(opened)
    problems = [f"{rows.name_of(a)} reads something besides what it is told" for a in
                (Arm(ASKS, FAILS), Arm(CHECKS, FAILS)) if not by_its_replies_alone(history, opened, a)]
    return Seen(RM.row(history), material.counted(opened, case.group, notices), runs,
                apart(history, runs, opened.arrivals),
                problems + unlike_the_closed(opened, runs, want))


# ---------------------------------------------------------------------------
# AK-g1: the material
# ---------------------------------------------------------------------------

def gate_material(tests: dict[str, Any], looked: Sequence[material.Looked], spent: Sequence[Seen]
                  ) -> tuple[dict[str, Any], dict[str, Any]]:
    what = "the material is the one §1 counted, and the suite is green"
    problems = ["the suite is not green"] if tests["passes"] is False else []
    if not looked or not spent:
        problems.append(f"the histories are not in {plan.HISTORIES}, or the closed plans' are gone")
        return {"what": what, "suite": tests, "problems": problems, "passes": False}, {}
    got = material.digests(looked) | {
        "rehearsed": [len(spent), RM.sha(sorted(s.row for s in spent))]}
    problems += [f"the {k} histories: {got[k]}, not §7's" for k, want in plan.DIGESTS.items()
                 if got[k] != want]
    counts = material.counts(looked)
    problems += [f"§1, {part}, {name}: {counts.get(part, {}).get(name)}, not {want}"
                 for part, wants in plan.COUNTS.items() for name, want in wants.items()
                 if counts.get(part, {}).get(name) != want]
    return {"what": what, "digests": got, "suite": tests, "problems": problems,
            "passes": not problems}, counts


# ---------------------------------------------------------------------------
# AK-g2: the programs
# ---------------------------------------------------------------------------

class MadeUp(NamedTuple):
    what: str
    lists: tuple[str, ...]             # when the year begins, and after each `CODEOWNERS`
    tree: str                          # when the year begins
    files: str                         # of each change
    heard: str                         # at which an error is complained of
    right: dict[str, str]              # what each program decides right


MADE_UP = (
    MadeUp("a line changes hands whole",
           ("/a/ @a\n/b/ @b", "/a/ @c\n/b/ @b"), "CODEOWNERS a/x/1 a/x/2 a/y/3 b/1 b/2",
           "b/1 CODEOWNERS a/x/1 a/x/2 a/y/3 b/1 a/x/1 b/2", "11111111",
           {"untouched": "11000101", "table": "11000111", "folder": "11010111",
            "told": "11000111", "checked": "11000111", "climbs": "11011111", "line": "11011111",
            "widest": "11011111", "pair": "11011111", "asks": "11011111", "checks": "11011111",
            "hears all": "11011111", "never errs": "11011111"}),
    MadeUp("a folder is taken out of the line that held everything",
           ("* @r", "* @r\n/a/x/ @c"), "CODEOWNERS a/x/1.md a/x/2.md a/y/3.md b/1.md",
           "b/1.md CODEOWNERS a/x/1.md a/y/3.md a/x/2.md b/1.md CODEOWNERS a/y/3.md", "11111111",
           {"untouched": "11010111", "table": "11010111", "folder": "11011111",
            "told": "11010111", "checked": "11010111", "climbs": "11001111", "line": "11000011",
            "widest": "11000110", "pair": "11000011", "asks": "11011111", "checks": "11000011",
            "hears all": "11000011", "never errs": "11011111"}),
    MadeUp("two lines change hands, and somebody complains of one",
           ("/a/ @a\n/b/ @b", "/a/ @c\n/b/ @d"), "CODEOWNERS a/1 a/2 b/1 b/2 q",
           "q CODEOWNERS a/1 b/1 b/2 a/2 b/1 b/2", "00100000",
           {"untouched": "11000000", "table": "11000000", "folder": "11000100",
            "told": "11000000", "checked": "11000000", "climbs": "11000100", "line": "11000100",
            "widest": "11000100", "pair": "11000100", "asks": "11000100", "checks": "11001111",
            "hears all": "11001111", "never errs": "11000100"}))


def history_of(m: MadeUp) -> dict[str, Any]:
    files = m.files.split()
    moved = [[files.index("CODEOWNERS") + 1, text] for text in m.lists[1:]]
    return {"repo": "made/up", "start": "", "end": "", "first": sorted(m.tree.split()),
            "last": sorted({*m.tree.split(), *files}),
            "commits": [[str(k), 0, [f]] for k, f in enumerate(files)],
            "versions": [[0, m.lists[0]], *moved]}


def worked() -> list[str]:
    """Where either version gives another answer than the known one."""
    out = []
    for m in MADE_UP:
        history, n = history_of(m), len(m.files.split())
        opened, long, heard = material.Opened(history), plain.Year(history), [
            x == "1" for x in m.heard]
        for name, want in m.right.items():
            arm = Arm(name, KNOWS if name in (ASKS, CHECKS) else NOBODY)
            first = decisions(play.run_of(opened, arm, 0, speaks=heard)["right"], n)
            for who, x in (("", first), ("the plain ", long.play(name, heard=heard))):
                if x != want:
                    out.append(f"{m.what}: {who}{name} decides {x}, not {want}")
    return out


def gate_programs(spent: Sequence[Seen], known: Sequence[str]) -> dict[str, Any]:
    problems = [*known,
                *(f"{s.counted['case']}: the two versions part at {', '.join(s.parts)}"
                  for s in spent if s.parts),
                *(f"{s.counted['case']}: {x}" for s in spent for x in s.problems if "besides" in x)]
    if len(spent) != plan.DIGESTS["rehearsed"][0]:
        problems.append(f"{len(spent)} lists played twice, not {plan.DIGESTS['rehearsed'][0]}")
    return {"what": "the programs do what §3 says", "lists_played_twice": len(spent),
            "programs_played_twice": [rows.name_of(a) for a in play.TWICE],
            "made_up_lists": len(MADE_UP), "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# AK-g3: the rehearsal
# ---------------------------------------------------------------------------

def runs_digest(spent: Sequence[Seen]) -> str:
    """Of the sorted rows `[case, draw, program, reviewer, copy, complaints, replies, the first
    twelve digits of the digest of the decisions]`."""
    return RM.sha(sorted(
        [r["case"], r["draw"], r["program"], r["reviewer"], r["copy"], r["notices"], r["replies"],
         hashlib.sha256(decisions(r["right"], s.counted["arrivals"]).encode()).hexdigest()[:12]]
        for s in spent for r in s.runs))


def read(spent: Sequence[Seen]) -> list[rows.Read]:
    return rows.reads([s.counted for s in spent], [r for s in spent for r in s.runs])


def gate_rehearsal(spent: Sequence[Seen]) -> dict[str, Any]:
    what = "the rehearsal comes back: §0's two tables, the digest of its runs, and the closed records"
    if not spent:
        return {"what": what, "problems": ["there are no histories"], "passes": False}
    some = read(spent)
    got, sums = rows.rehearsed(some), rows.arithmetic(some, plan.COUNTS["lists"]["flagged"])
    problems = [f"§0's rehearsal, {k}: {got[k]}, not {want}"
                for k, want in plan.REHEARSAL.items() if k != "table" and got[k] != want]
    table = {rows.name_of(a): row for a, row in got["table"].items()}
    problems += [f"§0's rehearsal, {name}: {table.get(name)}, not {want}"
                 for name, want in plan.REHEARSAL["table"].items() if table.get(name) != want]
    problems += [f"§0's arithmetic, {row}: {sums[row]}, not {want}"
                 for row, want in plan.ARITHMETIC.items() if sums[row] != want]
    problems += [f"{s.counted['case']}: {x}" for s in spent for x in s.problems if "closed" in x]
    runs, digest = sum(len(s.runs) for s in spent), runs_digest(spent)
    if (runs, digest) != (plan.RUNS, plan.RUNS_SHA):
        problems.append(f"{runs} runs with the digest {digest}, not §7's")
    return {"what": what, "runs": runs, "digest": digest, "rehearsal": got | {"table": table},
            "arithmetic": sums, "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# All of them
# ---------------------------------------------------------------------------

def spread(work: Any, some: Sequence[Any], workers: int = WORKERS) -> Any:
    """A process for each list, which goes when it is done with: they are large."""
    with multiprocessing.get_context("spawn").Pool(workers, maxtasksperchild=1) as pool:
        yield from pool.imap(work, some, chunksize=1)


def see_all() -> list[Seen]:
    want = closed_figures()
    jobs = sorted(((c, want.get(c.case, {})) for c in material.spent() if c.path.exists()),
                  key=lambda job: -job[0].path.stat().st_size)
    return sorted(spread(see, jobs), key=lambda s: s.counted["case"])


def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    tests = run_suite() if suite else {"ran": False, "passes": None}
    looked = sorted(spread(look, material.histories()), key=lambda x: x.case)
    spent = see_all()
    g1, counts = gate_material(tests, looked, spent)
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(g1, gate_programs(spent, worked()), gate_rehearsal(spent),
                  plan.gate_signature(), counts, looked, spent)


def report(c: Checks) -> None:
    for name, g in (("AK-g1", c.g1), ("AK-g2", c.g2), ("AK-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
        if len(g["problems"]) > 12:
            print(f"        - and {len(g['problems']) - 12} more")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        AK-g2: {c.g2['lists_played_twice']} lists of the rehearsal played twice, and "
          f"{c.g2['made_up_lists']} made-up lists")
    print(f"        AK-g3: {c.g3.get('runs')} runs of the rehearsal")
    print(f"        §1: {json.dumps(c.counts.get('lists', {}))}")
    print(f"        the checks took {c.counts['seconds']} s")
    print(f"  AK-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
