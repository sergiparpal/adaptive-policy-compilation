"""
THE STAGE of `PLAN_REAL_BIRTHS.md` §8: the eleven programs on the first year of every
held-out list with 200 arrivals and 1,000 bytes, three draws each, and the one that
asks. Zero API calls.

It refuses while §0 is unsigned, before it reads or writes anything; no flag skips
that. `--dry-run` runs `BI-g1` to `BI-g3` and writes nothing. Then:

  1. the checks, which stop the stage before any program runs on a held-out list;
  2. the programs on each held-out list, a process for each list;
  3. the runs written down, and every figure taken from what is written: `BI-a` to
     `BI-h` with §0's label, and the readings of `BI-i`;
  4. `line`, `given`, `shortest` and `asks` played again by `plain.py`, one draw, and
     what parts named.

**Only this module plays a held-out list** (§5, rule B), and only past the gate.

**The record names repositories, and nothing in them.** A run is which arrivals it
decided right, how many notices it heard and how long its list ended.

**Where the two versions part, the rows read the first** (§5, rule C), and the record
says which list and which program.

PROVENANCE: PRE-REGISTERED. §0 was signed before any program had run on a held-out list;
the gate is what says so. The rehearsal's births are spent, and no row reads them.

    python3 -m real_births.score --dry-run           # BI-g1..BI-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m real_births.score    # BI-a to BI-h, and the readings of BI-i
"""

from __future__ import annotations

import gzip
import hashlib
import json
import multiprocessing
import sys
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift.fetch import file_of
from real_drift.score import POPULATION_COLUMNS

from . import gates, material, plan, play, rows
from .material import COLUMNS


# ---------------------------------------------------------------------------
# The record of the runs
# ---------------------------------------------------------------------------

def packed(lists: Sequence[dict[str, Any]], runs: Iterable[dict[str, Any]], **more: Any) -> bytes:
    said = {**more, "lists_columns": list(COLUMNS), "runs_columns": list(play.RUN),
            "lists": [[c[k] for k in COLUMNS] for c in lists],
            "runs": [[r[k] for k in play.RUN] for r in runs]}
    return gzip.compress(json.dumps(said, separators=(",", ":")).encode(), 9, mtime=0)


def unpacked(raw: bytes) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    said = json.loads(gzip.decompress(raw))
    return ([dict(zip(said["lists_columns"], c)) for c in said["lists"]],
            [dict(zip(said["runs_columns"], r)) for r in said["runs"]])


def committed(path: Path | None = None) -> tuple[list[rows.Read], list[rows.Read]]:
    """The held-out lists and the rehearsal's, from the record alone."""
    lists, runs = unpacked((path or plan.RUNS_PATH).read_bytes())
    now, then = ([c for c in lists if c["rehearsal"] is x] for x in (False, True))
    if {c["case"] for c in now} & {c["case"] for c in then}:
        raise ValueError("a repository is held out and rehearsed")
    return rows.reads(now, runs), rows.reads(then, runs)


# ---------------------------------------------------------------------------
# What runs on a held-out list
# ---------------------------------------------------------------------------

def held_out_runs(path: Path) -> list[dict[str, Any]]:
    return play.played(material.load(path))


def again(job: tuple[Path, list[dict[str, Any]], int]) -> list[str]:
    """The programs that `plain.py` decides otherwise on a held-out list."""
    path, runs, n = job
    return gates.apart(material.load(path), runs, n, plan.TWICE)


def spread(work: Callable[[Any], Any], some: Sequence[Any]) -> list[Any]:
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        return pool.map(work, some, chunksize=1)


def twice(lists: Sequence[tuple[Path, dict[str, Any], list[dict[str, Any]]]]) -> dict[str, Any]:
    got = spread(again, [(path, [r for r in runs if r["draw"] == plan.PLAIN_DRAW], c["arrivals"])
                         for path, c, runs in lists])
    return {"draw": plan.PLAIN_DRAW, "programs": list(plan.TWICE), "lists": len(got),
            "agree": sum(not x for x in got),
            "part": {c["case"]: x for (_, c, _), x in zip(lists, got) if x}}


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
              f"{'—' if v['decimal'] is None else format(v['decimal'], '.4f')} against "
              f"{r['holds_at']} {r['line']['decimal']:g}")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("real_births/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_REAL_BIRTHS.md — OWNERSHIP LISTS THAT START FROM NOTHING")
    print("=" * 78, flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if dry:
        print(f"\n  --dry-run: the checks ran and nothing was written ({time.time() - t0:.0f} s).")
        return 0

    t1 = time.time()
    held = material.by_name(checks.held, lambda s: s.counted["case"])
    spent = material.by_name(checks.spent, lambda s: s.counted["case"])
    todo = sorted(((plan.HISTORIES / file_of(s.counted["case"]), s.counted) for s in held
                   if material.long_enough(s.counted)), key=lambda x: -x[0].stat().st_size)
    played = [(p, c, runs) for (p, c), runs in zip(todo, spread(held_out_runs,
                                                                [p for p, _ in todo]))]
    t2 = time.time()
    env = environment(arrivals=plan.ARRIVALS, coverage=plan.COVERAGE, draws=list(plan.DRAWS),
                      price=plan.PRICE, window=plan.WINDOW)
    plan.OUT.mkdir(exist_ok=True)
    plan.POPULATION_PATH.write_text(dumps({
        "_env": env, "plan": str(plan.PLAN),
        "what": "what fixes each history: real_births/fetch.py takes the held-out ones again by "
                "these commits, and real_drift/fetch.py those the rehearsed ones are cut from. The "
                "lists, the paths and the owners are other people's and are not kept here",
        "columns": POPULATION_COLUMNS, "frame": list(plan.FRAME), "reserve": plan.RESERVE,
        "held_out": [s.row for s in held], "rehearsed": [s.row for s in spent]}) + "\n")
    plan.RUNS_PATH.write_bytes(packed(
        [s.counted for s in (*held, *spent)],
        [*(r for _, _, runs in sorted(played, key=lambda x: x[1]["case"]) for r in runs),
         *(r for s in spent for r in s.runs)],
        _env=env, plan=str(plan.PLAN),
        what="each list's first year as numbers, and which of its arrivals each run decided right: "
             "in base sixteen, a bit an arrival, the first arrival the highest of as many bits as "
             "the list has arrivals"))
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
        "what": "the first year of ownership lists, played by programs that start with no list and "
                "hear of half of their wrong decisions: how far one that costs nothing gets, and "
                "what is left above it",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any program had run on a held-out list",
        "surface": "the arrivals: up to 2,000 changes of a list's first year, one file each, "
                   "decided as they come; at_the_end alone reads the files at the end",
        "gates": {"BI-g1": checks.g1, "BI-g2": checks.g2, "BI-g3": checks.g3, "BI-g4": checks.g4},
        "dry_run_counts": checks.counts,
        "runs_sha256": hashlib.sha256(plan.RUNS_PATH.read_bytes()).hexdigest(),
        "rows": got | {"BI-i": {"adjudicates": False, "what": "the readings below"}},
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
