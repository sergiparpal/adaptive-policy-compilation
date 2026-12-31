"""
The four blocking checks of `PLAN_REAL_BIRTHS.md` §7. All free, all run by `--dry-run`,
and any failure stops the plan before a figure exists.

  * **`BI-g1`**: the suite is green, the histories have §7's digests, and §1's counts
    come back.
  * **`BI-g2`**: the programs do what §3 says. `plain.py`, which shares no code with the
    first version, decides every arrival of draw 0 of the rehearsal's births alike;
    `real_drift/plain.py` does the same for that plan's seven, on the shorter ones; and
    all give the known answer on lists made up for the purpose.
  * **`BI-g3`**: the rehearsal comes back: §0's two tables, and the digest of its runs.
  * **`BI-g4`**: the signature.

**NO PROGRAM RUNS ON A HELD-OUT LIST HERE** (§5, rule B): each is counted, and nothing is
printed of any but §1's sums. **Without the histories none of this can run**, and the
checks say so and fail (§9).
"""

from __future__ import annotations

import hashlib
import json
import multiprocessing
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, NamedTuple, Sequence

from grown.gates import run_suite
from real_drift import plain as closed
from real_drift.gates import decisions
from real_drift.play import Field
from real_drift.play import play as closed_play
from real_model.material import Channel, blind

from . import material, plain, plan, play, rows

WORKERS = min(8, os.cpu_count() or 1)


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    counts: dict
    held: list                         # of each held-out history, its row and its counts
    spent: list                        # of each birth of the rehearsal, those and its runs

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]


# ---------------------------------------------------------------------------
# What runs, and where
# ---------------------------------------------------------------------------

HELD, SPENT, DEVELOPMENT = "held out", "rehearsed", "development"


class Seen(NamedTuple):
    row: list                          # what fixes the history
    counted: dict
    runs: list[dict]                   # none of a held-out one
    parts: list[str]                   # the programs that a second version decides otherwise
    twice: int                         # how many were played twice


def apart(h: dict[str, Any], runs: Sequence[dict[str, Any]], n: int, again: Sequence[str]
          ) -> list[str]:
    """Of the runs of draw 0, the programs that `plain.py` decides otherwise, or whose
    last list has another length."""
    year, out = plain.Year(h), []
    for r in runs:
        if r["draw"] == plan.PLAIN_DRAW and r["program"] in again:
            got = year.play(r["program"], r["draw"])
            if got != decisions(r["right"], n) or len(year.last_list) != r["rules"]:
                out.append(r["program"])
    return out


def closed_apart(h: dict[str, Any], runs: Sequence[dict[str, Any]], n: int) -> list[str]:
    """The same for the seven of `PLAN_REAL_DRIFT.md`, by that plan's second version."""
    year = closed.Year(h)
    return [r["program"] for r in runs if r["draw"] == plan.PLAIN_DRAW and r["program"] in
            plan.RD.ARMS and year.play(r["program"], r["draw"]) != decisions(r["right"], n)]


def do(job: tuple[str, Path]) -> Seen | None:
    """None where the file holds no list of this plan's: one that was there when the closed
    plan's year began, or a birth with too few arrivals or that a closed plan had played."""
    what, path = job
    h = material.load(path)
    if what == HELD:
        return None if material.played_before(h["repo"], h["born"]) else Seen(
            material.row(h), material.counted(h), [], [], 0)
    born = material.cut(h)
    if not born:
        return None
    c = material.counted(born, True, what == DEVELOPMENT)
    if not material.long_enough(c):
        return Seen(material.row(born), c, [], [], 0)
    runs, n = play.played(born), c["arrivals"]
    parts, twice = apart(born, runs, n, plan.TWICE), len(plan.TWICE)
    if c["changes"] < plan.PLAIN_BELOW:
        parts, twice = parts + closed_apart(born, runs, n), twice + len(plan.RD.ARMS)
    return Seen(material.row(born), c, runs, parts, twice)


# ---------------------------------------------------------------------------
# BI-g1: the material
# ---------------------------------------------------------------------------

def gate_material(tests: dict[str, Any], held: Sequence[Seen], spent: Sequence[Seen]
                  ) -> tuple[dict[str, Any], dict[str, Any]]:
    what = "the material is the one §1 counted, and the suite is green"
    problems = ["the suite is not green"] if tests["passes"] is False else []
    if not held or not spent:
        problems.append(f"the histories are not in {plan.HISTORIES} and {plan.RD.HISTORIES}")
        return {"what": what, "suite": tests, "problems": problems, "passes": False}, {}
    got = {name: [len(some), material.sha(sorted(s.row for s in some))]
           for name, some in (("held_out", held), ("rehearsed", [s for s in spent if s.runs]))}
    problems += [f"the {k} histories: {got[k]}, not §7's" for k, want in plan.DIGESTS.items()
                 if got[k] != want]
    counts = material.counts([s.counted for s in held])
    problems += [f"§1, {part}, {name}: {counts.get(part, {}).get(name)}, not {want}"
                 for part, wants in plan.COUNTS.items() for name, want in wants.items()
                 if counts.get(part, {}).get(name) != want]
    return {"what": what, "digests": got, "suite": tests, "problems": problems,
            "passes": not problems}, counts


# ---------------------------------------------------------------------------
# BI-g2: the programs
# ---------------------------------------------------------------------------

class MadeUp(NamedTuple):
    what: str
    lists: tuple[str, ...]             # the one that is born, and the one after `CODEOWNERS`
    files: str                         # of each change
    right: dict[str, str]              # what each program decides right, every error noticed


MADE_UP = (
    MadeUp("a folder and the rest, on a list that never moves",
           ("* @r\n/a/ @a",), "a/x/1 a/x/2 a/y/1 q/1 a/x/1",
           {"untouched": "00000", "table": "00001", "folder": "01001", "told": "00001",
            "checked": "00001", "climbs": "01101", "line": "01100", "shortest": "01101",
            "reference": "01101", "born": "11111", "given": "11111", "asks": "01100"}),
    MadeUp("one folder with an owner, and it changes hands",
           ("/d/ @d", "/d/ @e"), "q/1 d/1 q/1 q/2 CODEOWNERS d/1 d/2 q/1",
           {"untouched": "10111001", "table": "10111001", "folder": "10111011",
            "told": "10111001", "checked": "10111001", "climbs": "10111011",
            "line": "10111011", "shortest": "10111011", "reference": "10111011",
            "born": "11111001", "given": "11111011", "asks": "10111011"}))


def history_of(m: MadeUp) -> dict[str, Any]:
    files = m.files.split()
    moved = [[files.index("CODEOWNERS") + 1, text] for text in m.lists[1:]]
    return {"repo": "made/up", "start": "", "end": "", "born": 0, "first": ["CODEOWNERS"],
            "last": sorted({"CODEOWNERS", *files}),
            "commits": [[str(k), 0, [f]] for k, f in enumerate(files)],
            "versions": [[0, None], [0, m.lists[0]], *moved]}


def every_answer(h: dict[str, Any], speaks: list[bool]) -> dict[str, tuple[str, str]]:
    """What each program decides right by each version, when just those errors are noticed."""
    year = material.Year(h)
    field, channel, out = Field(year), Channel(year), {}
    channel.speaks = speaks
    long, longer = plain.Year(h), closed.Year(h)
    birth = blind(material.from_the_birth(h))
    run = {plan.LINE: lambda: play.line(blind(h), channel, year.last),
           plan.GIVEN: lambda: play.line(birth, channel, year.last),
           plan.ASKS: lambda: play.line(blind(h), channel, year.last, asks=True),
           plan.SHORTEST: lambda: play.rewriting(year, speaks),
           plan.BORN: lambda: closed_play(Field(material.Year(material.from_the_birth(h))),
                                          plan.UNTOUCHED, speaks)}
    for name in plan.PLAYED:
        first = run[name]() if name in run else closed_play(field, name, speaks)
        again = long if name in run else longer
        out[name] = ("".join("01"[x] for x in first.right), again.play(name, heard=speaks))
    return out


def worked() -> list[str]:
    """Where either version gives another answer than the known one."""
    out = []
    for m in MADE_UP:
        got = every_answer(history_of(m), [True] * len(m.files.split()))
        out += [f"{m.what}: {who} {name} decides {x}, not {want}" for name, want in m.right.items()
                for who, x in zip(("", "the plain"), got[name]) if x != want]
    return out


def gate_programs(spent: Sequence[Seen], known: Sequence[str]) -> dict[str, Any]:
    births = [s for s in spent if s.runs]
    problems = list(known) + [f"{s.counted['case']}: the two versions part at {', '.join(s.parts)}"
                              for s in births if s.parts]
    if len(births) != plan.DIGESTS["rehearsed"][0]:
        problems.append(f"{len(births)} births played twice, not {plan.DIGESTS['rehearsed'][0]}")
    return {"what": "the programs do what §3 says", "births_played_twice": len(births),
            "runs_played_twice": sum(s.twice for s in births), "made_up_lists": len(MADE_UP),
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# BI-g3: the rehearsal
# ---------------------------------------------------------------------------

def runs_digest(spent: Sequence[Seen]) -> str:
    """Of the sorted rows `[case, draw, program, arrivals, the first twelve digits of the
    digest of the decisions]`."""
    out = []
    for s in spent:
        n = s.counted["arrivals"]
        out += [[r["case"], r["draw"], r["program"], n, hashlib.sha256(
            decisions(r["right"], n).encode()).hexdigest()[:12]] for r in s.runs]
    return material.sha(sorted(out))


def gate_rehearsal(spent: Sequence[Seen], held: Sequence[Seen]) -> dict[str, Any]:
    what = "the rehearsal comes back: §0's two tables, and the digest of its runs"
    if not any(s.runs for s in spent) or not held:
        return {"what": what, "problems": ["there are no histories"], "passes": False}
    reads = rows.reads([s.counted for s in spent], [r for s in spent for r in s.runs])
    got = {"births": len(spent)} | rows.rehearsed(reads)
    sums = rows.arithmetic(reads, [s.counted for s in held])
    problems = [f"§0's rehearsal, {k}: {got[k]}, not {want}"
                for k, want in plan.REHEARSAL.items() if k != "table" and got[k] != want]
    problems += [f"§0's rehearsal, {name}: {got['table'][name]}, not {want}"
                 for name, want in plan.REHEARSAL["table"].items() if got["table"][name] != want]
    problems += [f"§0's arithmetic, {row}: {sums[row]}, not {want}"
                 for row, want in plan.ARITHMETIC.items() if sums[row] != want]
    runs, digest = sum(len(s.runs) for s in spent), runs_digest(spent)
    if (runs, digest) != (plan.RUNS, plan.RUNS_SHA):
        problems.append(f"{runs} runs with the digest {digest}, not §7's")
    return {"what": what, "runs": runs, "digest": digest, "rehearsal": got, "arithmetic": sums,
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# All of them
# ---------------------------------------------------------------------------

def jobs() -> list[tuple[str, Path]]:
    """The largest first, so that no long one is left for the end."""
    of = [(HELD, material.held_out()), (SPENT, material.RD.held_out()),
          (DEVELOPMENT, material.RD.development())]
    return sorted(((what, p) for what, some in of for p in some),
                  key=lambda job: (job[0] == HELD, -job[1].stat().st_size))


def run_all(suite: bool = True) -> Checks:
    t0, todo = time.time(), jobs()
    with multiprocessing.get_context("spawn").Pool(WORKERS) as pool:
        pending = pool.map_async(do, todo, chunksize=1)
        tests = run_suite() if suite else {"ran": False, "passes": None}
        done = [(what, s) for (what, _), s in zip(todo, pending.get()) if s]
    held = [s for what, s in done if what == HELD]
    spent = [s for what, s in done if what != HELD]
    g1, counts = gate_material(tests, held, spent)
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(g1, gate_programs(spent, worked()), gate_rehearsal(spent, held),
                  plan.gate_signature(), counts, held, spent)


def report(c: Checks) -> None:
    for name, g in (("BI-g1", c.g1), ("BI-g2", c.g2), ("BI-g3", c.g3)):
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
    print(f"        BI-g2: {c.g2['runs_played_twice']} runs of {c.g2['births_played_twice']} "
          f"rehearsed births played twice, and {c.g2['made_up_lists']} made-up lists")
    print(f"        BI-g3: {c.g3.get('runs')} runs of the rehearsal")
    print(f"        §1: {json.dumps(c.counts.get('lists', {}))}")
    print(f"        the checks took {c.counts['seconds']} s")
    print(f"  BI-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
