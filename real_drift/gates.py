"""
The four blocking checks of `PLAN_REAL_DRIFT.md` §7. All free, all run by `--dry-run`,
and any failure stops the plan before a figure exists.

  * **`OW-g1`**: the suite is green, the histories have §7's digests, and §1's counts
    come back.
  * **`OW-g2`**: the arms do what §3 says. `plain.py`, which shares no code with the
    first version, decides every arrival alike on the short development cases, and both
    give the known answer on lists made up for the purpose.
  * **`OW-g3`**: the rehearsal comes back: §0's two tables, and the digest of its runs.
  * **`OW-g4`**: the signature.

**NO ARM RUNS ON A HELD-OUT LIST HERE** (§5, rule B): each is counted, untouched, and
nothing is printed of any but §1's sums. **Without the histories none of this can run**,
and the checks say so and fail (§9).
"""

from __future__ import annotations

import hashlib
import multiprocessing
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, NamedTuple, Sequence

from grown.gates import run_suite

from . import material, plain, plan, play, rows
from .material import Year

WORKERS = min(8, os.cpu_count() or 1)


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    counts: dict
    held: list                     # of each held-out history, its row and its counts
    spent: list                    # of each development case, those and its runs

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]


# ---------------------------------------------------------------------------
# What runs, and where
# ---------------------------------------------------------------------------

class Seen(NamedTuple):
    row: list                      # what fixes the history
    counted: dict
    runs: list[dict]               # none of a held-out one
    parts: list[str] | None        # where the plain version decides otherwise


def decisions(right: str, n: int) -> str:
    """The arrivals of a run, a character each."""
    return format(int(right, 16), f"0{n}b") if n else ""


def apart(history: dict[str, Any], runs: Iterable[dict[str, Any]], n: int,
          first: int = plan.ARRIVALS) -> list[str]:
    """The runs whose first arrivals the plain version decides otherwise."""
    year = plain.Year(history)
    return [f"{r['arm']}, draw {r['draw']}" for r in runs
            if year.play(r["arm"], r["draw"], first) != decisions(r["right"], n)[:first]]


def do(job: tuple[str, Path]) -> Seen:
    what, path = job
    history = material.load(path)
    year = Year(history)
    counted = material.counted(year, what == "spent")
    if what == "held":
        return Seen(material.row(history), counted, [], None)
    runs = play.played(year)
    short = len(history["commits"]) < plan.PLAIN_BELOW
    return Seen(material.row(history), counted, runs,
                apart(history, runs, counted["arrivals"]) if short else None)


# ---------------------------------------------------------------------------
# OW-g1: the material
# ---------------------------------------------------------------------------

def gate_material(tests: dict[str, Any], held: Sequence[Seen], spent: Sequence[Seen]
                  ) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    if not held or not spent:
        problems.append(f"the histories are not in {plan.HISTORIES}")
        return {"what": "the material is the one §1 counted, and the suite is green",
                "suite": tests, "problems": problems, "passes": False}, {}
    got = {"held_out": [len(held), material.sha(sorted(s.row for s in held))],
           "development": [len(spent), material.sha(sorted(s.row for s in spent))]}
    problems += [f"the {k} histories: {got[k]}, not §7's" for k, want in plan.DIGESTS.items()
                 if got[k] != want]
    counts = material.counts([s.counted for s in held], plan.POPULATION)
    problems += [f"§1, {part}, {name}: {counts[part][name]}, not {want}"
                 for part, wants in plan.COUNTS.items() for name, want in wants.items()
                 if counts[part][name] != want]
    if counts["longest_start"] != plan.LONGEST_START:
        problems.append(f"§1, the longest start: {counts['longest_start']}")
    return {"what": "the material is the one §1 counted, and the suite is green",
            "digests": got, "suite": tests, "problems": problems, "passes": not problems}, counts


# ---------------------------------------------------------------------------
# OW-g2: the arms
# ---------------------------------------------------------------------------

class MadeUp(NamedTuple):
    what: str
    lists: tuple[str, str]         # before and after the first change that touches the list
    files: str                     # of each change; `CODEOWNERS` is where the list moves
    right: dict[str, str]          # what each arm decides right when every error is noticed


MADE_UP = (
    MadeUp("a folder given to another, and a folder grown",
           ("* @r\n/a/ @a\n/b/c/ @b", "* @r\n/a/ @n\n/b/ @b"),
           "CODEOWNERS a/x/1 a/x/2 a/y/1 b/d b/e/f a/x/1",
           {"untouched": "1000000", "table": "1000001", "folder": "1010011", "told": "1000011",
            "checked": "1000011", "climbs": "1011011", "reference": "1011011"}),
    MadeUp("a kind of file taken from everywhere",
           ("* @r", "* @r\n*.md @d"),
           "s/1 s/2 s/3 s/4 CODEOWNERS p/x.md q/y.md s/z.md s/1",
           {"untouched": "111110001", "table": "111110001", "folder": "111110000",
            "told": "111110010", "checked": "111110001", "climbs": "111110000",
            "reference": "111110111"}),
    MadeUp("an exception withdrawn, and a folder left to nobody",
           ("* @r\n/a/ @a\n/a/x/ @b", "* @r\n/a/ @a\n/a/y/"),
           "CODEOWNERS a/x/1 a/x/2 a/y/1 a/y/2 a/y/3",
           {"untouched": "100000", "table": "100000", "folder": "101011", "told": "101001",
            "checked": "101001", "climbs": "101011", "reference": "101011"}))


def history_of(m: MadeUp) -> dict[str, Any]:
    files = m.files.split()
    moves = files.index("CODEOWNERS") + 1
    return {"repo": "made/up", "start": "", "end": "", "first": ["CODEOWNERS"],
            "last": sorted(set(files)), "commits": [[str(k), 0, [f]] for k, f in enumerate(files)],
            "versions": [[0, m.lists[0]], [moves, m.lists[1]]]}


def worked() -> list[str]:
    """Where either version gives another answer than the known one."""
    out = []
    for m in MADE_UP:
        history, every = history_of(m), [True] * len(m.files.split())
        field, long = play.Field(Year(history)), plain.Year(history)
        for arm, want in m.right.items():
            got = "".join("01"[x] for x in play.play(field, arm, every).right)
            again = long.play(arm, heard=every)
            out += [f"{m.what}: {who} {arm} decides {x}, not {want}"
                    for who, x in (("", got), ("the plain", again)) if x != want]
    return out


def gate_arms(spent: Sequence[Seen], known: Sequence[str]) -> dict[str, Any]:
    twice = [s for s in spent if s.parts is not None]
    problems = list(known) + [f"{s.counted['case']}: the two versions part at {p}"
                              for s in twice for p in s.parts or ()]
    if len(twice) != plan.PLAIN_CASES:
        problems.append(f"{len(twice)} cases played twice, not {plan.PLAIN_CASES}")
    return {"what": "the arms do what §3 says", "cases_played_twice": len(twice),
            "runs_played_twice": sum(len(s.runs) for s in twice),
            "made_up_lists": len(MADE_UP), "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# OW-g3: the rehearsal
# ---------------------------------------------------------------------------

def runs_digest(spent: Sequence[Seen]) -> str:
    """Of the sorted rows `[case, draw, arm, arrivals, the first twelve digits of the
    digest of the decisions]`."""
    out = []
    for s in spent:
        n = s.counted["arrivals"]
        out += [[r["case"], r["draw"], r["arm"], n, hashlib.sha256(
            decisions(r["right"], n).encode()).hexdigest()[:12]] for r in s.runs]
    return material.sha(sorted(out))


def gate_rehearsal(spent: Sequence[Seen], held: Sequence[Seen]) -> dict[str, Any]:
    what = "the rehearsal comes back: §0's two tables, and the digest of its runs"
    if not spent or not held:
        return {"what": what, "problems": ["there are no histories"], "passes": False}
    reads = rows.reads([s.counted for s in spent], [r for s in spent for r in s.runs])
    got, sums = rows.rehearsed(reads), rows.arithmetic(reads, [s.counted for s in held])
    problems = [f"§0's rehearsal, {k}: {got[k]}, not {want}"
                for k, want in plan.REHEARSAL.items() if k != "table" and got[k] != want]
    problems += [f"§0's rehearsal, {arm}: {got['table'][arm]}, not {want}"
                 for arm, want in plan.REHEARSAL["table"].items() if got["table"][arm] != want]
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

def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    todo = [("held", p) for p in material.held_out()] + [
        ("spent", p) for p in material.development()]
    todo.sort(key=lambda job: -job[1].stat().st_size)
    with multiprocessing.get_context("spawn").Pool(WORKERS) as pool:
        pending = pool.map_async(do, todo, chunksize=1)
        tests = run_suite() if suite else {"ran": False, "passes": None}
        done = list(zip(todo, pending.get()))
    held, spent = ([s for (what, _), s in done if what == w] for w in ("held", "spent"))
    g1, counts = gate_material(tests, held, spent)
    checks = Checks(g1, gate_arms(spent, worked()), gate_rehearsal(spent, held),
                    plan.gate_signature(), counts, held, spent)
    counts["seconds"] = round(time.time() - t0, 1)
    return checks


def report(c: Checks) -> None:
    for name, g in (("OW-g1", c.g1), ("OW-g2", c.g2), ("OW-g3", c.g3)):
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
    print(f"        OW-g2: {c.g2['runs_played_twice']} runs of {c.g2['cases_played_twice']} "
          f"development cases played twice, and {c.g2['made_up_lists']} made-up lists")
    print(f"        OW-g3: {c.g3.get('runs')} runs of the rehearsal")
    print(f"  OW-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
