"""
THE STAGE of `PLAN_REAL_DRIFT.md` §8: the seven arms on the year of every held-out
list, three draws each. Zero API calls.

It refuses while §0 is unsigned, before it reads or writes anything; no flag skips
that. `--dry-run` runs `OW-g1` to `OW-g3`, prints §1's counts and writes nothing. Then:

  1. the checks, which stop the stage before any arm runs on a held-out list;
  2. the seven arms on each held-out list with a change, a process for each list;
  3. the runs written down, and every figure taken from what is written: `OW-a` to
     `OW-h` with §0's label, and the readings of `OW-i`;
  4. the same lists played again by `plain.py`, one draw, and what parts named.

**Only this module plays a held-out list** (§5, rule B), and only past the gate.

**The record names repositories, and nothing in them.** A run is which arrivals it
decided right, how many notices it heard and what it did with them.

**Where the two versions part, the rows read the first** (§5, rule C), and the record
says which list, which arm and which way.

PROVENANCE: PRE-REGISTERED. §0 was signed before any arm had run on a held-out list; the
gate is what says so. The development cases are the drafter's, and no row reads them.

    python3 -m real_drift.score --dry-run           # OW-g1..OW-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m real_drift.score    # OW-a to OW-h, and the readings of OW-i
"""

from __future__ import annotations

import gzip
import hashlib
import json
import multiprocessing
import sys
import time
from pathlib import Path
from typing import Any, Iterable, Sequence

from erring.score import dumps
from harness.provenance import describe, environment

from . import gates, material, plan, play, rows
from .material import COLUMNS

POPULATION_COLUMNS = ["repository", "first commit", "last commit", "changes",
                      "sha256 of the changes and their files", "of the lists",
                      "of the first files", "of the last files"]


# ---------------------------------------------------------------------------
# The record of the runs
# ---------------------------------------------------------------------------

def packed(lists: Sequence[dict[str, Any]], runs: Iterable[dict[str, Any]], **more: Any) -> bytes:
    said = {**more, "lists_columns": list(COLUMNS), "runs_columns": list(rows.RUN),
            "lists": [[c[k] for k in COLUMNS] for c in lists],
            "runs": [[r[k] for k in rows.RUN] for r in runs]}
    return gzip.compress(json.dumps(said, separators=(",", ":")).encode(), 9, mtime=0)


def unpacked(raw: bytes) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    said = json.loads(gzip.decompress(raw))
    return ([dict(zip(said["lists_columns"], c)) for c in said["lists"]],
            [dict(zip(said["runs_columns"], r)) for r in said["runs"]])


def committed(path: Path | None = None) -> tuple[list[rows.Read], list[rows.Read]]:
    """The held-out lists and the rehearsal's, from the record alone."""
    lists, runs = unpacked((path or plan.RUNS_PATH).read_bytes())
    read = rows.reads(lists, runs)
    return ([r for r in read if not r.of["development"]],
            [r for r in read if r.of["development"]])


# ---------------------------------------------------------------------------
# What runs on a held-out list
# ---------------------------------------------------------------------------

def held_out_runs(path: Path) -> list[dict[str, Any]]:
    year = material.Year(material.load(path))
    return play.played(year) if year.changes else []


def again(job: tuple[Path, list[dict[str, Any]], int]) -> list[str]:
    """Where `plain.py` decides a held-out list's year otherwise."""
    path, runs, n = job
    return gates.apart(material.load(path), runs, n)


def twice(jobs: Sequence[tuple[Path, dict[str, Any], list[dict[str, Any]]]]) -> dict[str, Any]:
    """The second reading, of every list the plain version can take."""
    size = lambda c: c["paths"] * max(1, c["rules_at_the_start"])        # noqa: E731
    able = sorted((j for j in jobs if size(j[1]) <= plan.PLAIN_WITHIN), key=lambda j: -size(j[1]))
    todo = [(path, [r for r in runs if r["draw"] == plan.PLAIN_DRAW], c["arrivals"])
            for path, c, runs in able]
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        got = pool.map(again, todo, chunksize=1)
    names = [c["case"] for _, c, _ in able]
    return {"draw": plan.PLAIN_DRAW, "lists": len(able), "runs": sum(len(t[1]) for t in todo),
            "agree": sum(not x for x in got),
            "left_out_for_their_size": sorted(c["case"] for _, c, _ in jobs
                                              if size(c) > plan.PLAIN_WITHIN),
            "part": {name: x for name, x in zip(names, got) if x}}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def print_rows(got: dict[str, Any]) -> None:
    for name, r in got.items():
        v = r["value"]
        said = ("NOT ADJUDICATED" if r.get("unadjudicable") else
                ("holds" if r["holds"] else "REFUTED") + (", thin" if r["thin"] else ""))
        of = f"{v['lists']} of {v['of']}" if "lists" in v else f"median of {v['of']}"
        print(f"  {name}: {said}  {of}, {'—' if v['decimal'] is None else format(v['decimal'], '.4f')}"
              f" against >= {r['line']['decimal']:g}")


def print_counts(counts: dict[str, Any]) -> None:
    for name in ("lists", material.MOVES, "all quiet", material.BORN):
        if name in counts:
            print(f"        {name}: " + ", ".join(f"{k.replace('_', ' ')} {v}"
                                                  for k, v in counts[name].items()))
    print(f"        the checks took {counts['seconds']} s")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("real_drift/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_REAL_DRIFT.md — OWNERSHIP LISTS WHOSE POLICY MOVED, FOLLOWED AT NO COST")
    print("=" * 78, flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    print_counts(checks.counts)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if dry:
        print(f"\n  --dry-run: the checks ran and nothing was written ({time.time() - t0:.0f} s).")
        return 0

    t1, paths = time.time(), material.held_out()
    counted = {s.counted["case"]: s.counted for s in checks.held}
    order = sorted(paths, key=lambda p: -p.stat().st_size)
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        played = [(p, r) for p, r in zip(order, pool.map(held_out_runs, order, chunksize=1)) if r]
    t2 = time.time()
    env = environment(arrivals=plan.ARRIVALS, coverage=plan.COVERAGE, draws=list(plan.DRAWS),
                      price=plan.PRICE, window=plan.WINDOW)
    spent = sorted(checks.spent, key=lambda s: s.counted["case"])
    held = sorted(checks.held, key=lambda s: s.counted["case"])
    plan.OUT.mkdir(exist_ok=True)
    plan.POPULATION_PATH.write_text(dumps({
        "_env": env, "plan": str(plan.PLAN),
        "what": "what fixes each history: real_drift/fetch.py takes it again by these commits. "
                "The lists, the paths and the owners are other people's and are not kept here",
        "columns": POPULATION_COLUMNS,
        "held_out": [s.row for s in held], "development": [s.row for s in spent]}) + "\n")
    plan.RUNS_PATH.write_bytes(packed(
        [s.counted for s in (*held, *spent)],
        [*sorted((r for _, some in played for r in some),
                 key=lambda r: (r["case"], r["draw"], plan.ARMS.index(r["arm"]))),
         *(r for s in spent for r in s.runs)],
        _env=env, plan=str(plan.PLAN),
        what="each list's year as numbers, and which of its arrivals each run decided right: in "
             "base sixteen, a bit an arrival, the first arrival the highest of as many bits as "
             "the list has arrivals"))
    now, rehearsal = committed()                       # the rows read what is written
    if len(now) != len(played):
        sys.exit(f"\nREFUSED: {len(now)} lists read back of {len(played)} played; no score was "
                 "written.\n")
    got = rows.verdicts(now)
    print_rows(got)
    print("  playing them again, the long way", flush=True)
    second = twice([(p, counted[some[0]["case"]], some) for p, some in played])
    print(f"  {second['agree']} of {second['lists']} lists alike in the two versions")
    plan.SCORE_PATH.write_text(dumps({
        "_env": env,
        "what": "ownership lists a year old, played against the changes people made to them: "
                "whether an edit that costs nothing can follow them, and what is left above it",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any arm had run on a held-out list",
        "surface": "the arrivals: up to 2,000 changes of a list's year, one file each, decided as "
                   "they come; last_list alone reads the files at the end",
        "gates": {"OW-g1": checks.g1, "OW-g2": checks.g2, "OW-g3": checks.g3, "OW-g4": checks.g4},
        "dry_run_counts": checks.counts,
        "runs_sha256": hashlib.sha256(plan.RUNS_PATH.read_bytes()).hexdigest(),
        "rows": got | {"OW-i": {"adjudicates": False, "what": "the readings below"}},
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
