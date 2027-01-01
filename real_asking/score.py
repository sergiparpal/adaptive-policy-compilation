"""
THE STAGE of `PLAN_REAL_ASKING.md` §8: every program on the lists that the flag takes, three
draws each, and three reviewers where they fail. Zero API calls.

It refuses while §0 is unsigned, before it reads or writes anything; no flag skips that.
`--dry-run` runs `AK-g1` to `AK-g3` and writes nothing. Then:

  1. the checks, which stop the stage before any program runs past the first quarter of a
     new list;
  2. the programs on each of those lists, a process for each list;
  3. the runs written down, and every figure taken from what is written: `AK-a` to `AK-f`
     with §0's label, and the readings of `AK-g`;
  4. `asks` and `checks` played again by `plain.py`, one draw, and what parts named.

**Only this module plays a new list** (§5, rule B), and only past the gate.

**The record names repositories, and nothing in them.** A run is which arrivals it decided
right, which of them brought a file somebody had been asked about, and how many complaints,
replies and failed replies it had.

**Where the two versions part, the rows read the first** (§5, rule C), and the record says
which list and which program.

PROVENANCE: PRE-REGISTERED. §0 was signed before any program had run past the first quarter
of a new list; the gate is what says so. The rehearsal's lists are spent, and no row reads
them.

    python3 -m real_asking.score --dry-run           # AK-g1..AK-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m real_asking.score    # AK-a to AK-f, and the readings of AK-g
"""

from __future__ import annotations

import gzip
import hashlib
import json
import sys
import time
from pathlib import Path
from typing import Any, Iterable, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift import material as RM
from real_drift.score import POPULATION_COLUMNS

from . import gates, material, plan, play, rows


# ---------------------------------------------------------------------------
# The record of the runs
# ---------------------------------------------------------------------------

def packed(lists: Sequence[dict[str, Any]], runs: Iterable[dict[str, Any]], **more: Any) -> bytes:
    said = {**more, "lists_columns": list(material.COLUMNS), "runs_columns": list(play.RUN),
            "lists": [[c[k] for k in material.COLUMNS] for c in lists],
            "runs": [[r[k] for k in play.RUN] for r in runs]}
    return gzip.compress(json.dumps(said, separators=(",", ":")).encode(), 9, mtime=0)


def unpacked(raw: bytes) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    said = json.loads(gzip.decompress(raw))
    return ([dict(zip(said["lists_columns"], c)) for c in said["lists"]],
            [dict(zip(said["runs_columns"], r)) for r in said["runs"]])


def committed(path: Path | None = None) -> tuple[list[rows.Read], list[rows.Read]]:
    """The new lists and the rehearsal's, from the record alone."""
    lists, runs = unpacked((path or plan.RUNS_PATH).read_bytes())
    now = [c for c in lists if c["group"] == material.NEW]
    then = [c for c in lists if c["group"] in material.SPENT]
    if len(now) + len(then) != len({c["case"] for c in lists}):
        raise ValueError("a list is new and rehearsed, or of no group")
    return rows.reads(now, runs), rows.reads(then, runs)


# ---------------------------------------------------------------------------
# What runs on a new list
# ---------------------------------------------------------------------------

def new_runs(job: tuple[material.Case, tuple[int, ...]]
             ) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    case, notices = job
    opened = material.Opened(RM.load(case.path))
    return material.counted(opened, case.group, notices), play.played(opened)


def again(job: tuple[Path, list[dict[str, Any]], int]) -> list[str]:
    """The programs that `plain.py` decides otherwise on a new list."""
    path, runs, n = job
    return gates.apart(RM.load(path), runs, n)


def twice(some: Sequence[tuple[Path, dict[str, Any], list[dict[str, Any]]]]) -> dict[str, Any]:
    got = list(gates.spread(again, [(path, [r for r in runs if not r["draw"]], c["arrivals"])
                                    for path, c, runs in some]))
    return {"draw": 0, "programs": [rows.name_of(a) for a in play.TWICE], "lists": len(got),
            "agree": sum(not x for x in got),
            "part": {c["case"]: x for (_, c, _), x in zip(some, got) if x}}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def print_rows(got: dict[str, Any]) -> None:
    for name, r in got.items():
        v = r["value"]
        verdict = ("NOT ADJUDICATED" if r.get("unadjudicable") else
                   ("holds" if r["holds"] else "REFUTED") + (", thin" if r["thin"] else ""))
        of = f"{v['lists']} of {v['of']}" if "lists" in v else f"median of {v['of']}"
        print(f"  {name}: {verdict}  {of}, "
              f"{'—' if v['decimal'] is None else format(v['decimal'], '+.4f')} against "
              f"{r['holds_at']} {r['line']['decimal']:g}")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("real_asking/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_REAL_ASKING.md — A PROGRAM THAT ASKS WHOEVER COMPLAINS")
    print("=" * 78, flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if dry:
        print(f"\n  --dry-run: the checks ran and nothing was written ({time.time() - t0:.0f} s).")
        return 0

    t1 = time.time()
    notices = {x.case: x.notices for x in checks.looked}
    todo = sorted(material.new(checks.looked), key=lambda c: -c.path.stat().st_size)
    played = [(c.path, *got) for c, got in zip(
        todo, gates.spread(new_runs, [(c, notices[c.case]) for c in todo]))]
    t2 = time.time()
    env = environment(arrivals=plan.ARRIVALS, coverage=plan.COVERAGE, draws=list(plan.DRAWS),
                      questions=plan.QUESTIONS, weighs=plan.WEIGHS, checks=plan.CHECKS,
                      unknown=str(plan.UNKNOWN), mistaken=str(plan.MISTAKEN),
                      reviewers=plan.REVIEWERS)
    plan.OUT.mkdir(exist_ok=True)
    plan.POPULATION_PATH.write_text(dumps({
        "_env": env, "plan": str(plan.PLAN),
        "what": "what fixes each history: real_asking/fetch.py takes the new ones again by these "
                "commits, and the closed plans' fetchers those rehearsed. The lists, the paths and "
                "the owners are other people's and are not kept here",
        "columns": POPULATION_COLUMNS, "frame": list(plan.FRAME),
        "digests": material.digests(checks.looked),
        "new": [x.row for x in checks.looked],
        "flagged": [x.case for x in material.flagged(checks.looked)],
        "notices_in_the_first_quarter": {x.case: list(x.notices) for x in checks.looked},
        "rehearsed": [s.row for s in checks.spent]}) + "\n")
    plan.RUNS_PATH.write_bytes(packed(
        [*(c for _, c, _ in sorted(played, key=lambda x: x[1]["case"])),
         *(s.counted for s in checks.spent)],
        [*(r for _, _, runs in sorted(played, key=lambda x: x[1]["case"]) for r in runs),
         *(r for s in checks.spent for r in s.runs)],
        _env=env, plan=str(plan.PLAN),
        what="each list as numbers, and which of its arrivals each run decided right: in base "
             "sixteen, a bit an arrival, the first arrival the highest of as many bits as the list "
             "has arrivals. `met` is which brought a file somebody had been asked about; `did`, the "
             "notices by who owns the file, what was answered, and whether that was the line in "
             "force's before any question and after them"))
    now, rehearsal = committed()                       # the rows read what is written
    if len(now) != len(played):
        sys.exit(f"\nREFUSED: {len(now)} lists read back of {len(played)} played; no score was "
                 "written.\n")
    got = rows.verdicts(now)
    print_rows(got)
    print("  playing them again, the long way", flush=True)
    second = twice(played)
    print(f"  {second['agree']} of {second['lists']} lists alike in the two versions")
    plan.SCORE_PATH.write_text(dumps({
        "_env": env,
        "what": "a year of ownership lists that were moving, played by a program that asks whoever "
                "complains about up to three files more, beside rules that ask nothing and "
                "programs that hear of more errors",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any program had run past the first quarter "
                      "of a new list",
        "surface": "the arrivals after the first quarter of each list's year: up to 2,000 changes a "
                   "year, one file each, decided as they come",
        "gates": {"AK-g1": checks.g1, "AK-g2": checks.g2, "AK-g3": checks.g3, "AK-g4": checks.g4},
        "dry_run_counts": checks.counts,
        "runs_sha256": hashlib.sha256(plan.RUNS_PATH.read_bytes()).hexdigest(),
        "rows": got | {"AK-g": {"adjudicates": False, "what": "the readings below"}},
        "by_list": rows.by_list(now),
        "readings": rows.readings(now, rehearsal),
        "played_twice": second,
        "seconds": {"checks": round(t1 - t0, 1), "runs": round(t2 - t1, 1),
                    "all": round(time.time() - t0, 1), "workers": gates.WORKERS},
    }) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
