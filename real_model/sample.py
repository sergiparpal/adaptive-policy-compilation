"""
STAGE A of `PLAN_REAL_MODEL.md` (§9): which lists, and what fixes them. Free, and written
before any call.

It refuses while §0 is unsigned. The record holds, of each of the 145 histories, the
commits it runs between and its digests, what its first quarter said in three draws, and
which the flag takes. The lists, the paths and the owners are other people's, and are not
in it: `--fetch` takes the histories again by those commits, with `real_drift/fetch.py`,
into `plan.KEPT`.

    PYTHONHASHSEED=0 python3 -m real_model.sample
    python3 -m real_model.sample --fetch         # the histories that are not there
"""

from __future__ import annotations

import json
import multiprocessing
import sys
import time
from typing import Any, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift import fetch
from real_drift.score import POPULATION_COLUMNS

from . import gates, material, plan


def population(some: Sequence[material.Looked]) -> dict[str, Any]:
    return {
        "columns_of_history": POPULATION_COLUMNS,
        "lists": [{"case": x.case, "folder": material.path_of(x.case).parent.name,
                   "history": x.row, "arrivals": x.arrivals, "lines": x.lines, "files": x.files,
                   "notices": list(x.notices),
                   "flagged": [x.flagged(d) for d in plan.DRAWS] if x.startable else
                   [False] * len(plan.DRAWS)}
                  for x in sorted(some, key=lambda x: material.by_name(x.case))]}


def wanted(record: dict[str, Any]) -> list[fetch.Wanted]:
    out = []
    for x in record["lists"]:
        case, first, last, *_ = x["history"]
        to = plan.KEPT / x["folder"] / fetch.file_of(case)
        if not to.exists():
            to.parent.mkdir(parents=True, exist_ok=True)
            out.append(fetch.Wanted(case, last, first, to))
    return out


def take_again() -> int:
    """The histories that are not here, by the commits of the record. The console says how
    many came, and names those that did not."""
    if not plan.POPULATION_PATH.exists():
        sys.exit(f"{plan.POPULATION_PATH} names the commits, and it is not here yet")
    some, failed = wanted(json.loads(plan.POPULATION_PATH.read_text())), 0
    print(f"{len(some)} histories to fetch, into {plan.KEPT}", flush=True)
    with multiprocessing.get_context("spawn").Pool(fetch.AT_A_TIME) as pool:
        for got in pool.imap_unordered(fetch.fetch, some):
            if "failed" in got:
                failed += 1
                print(f"  {got['case']}: failed", flush=True)
    print(f"{len(some) - failed} came")
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--fetch" in argv:
        return take_again()
    gate = plan.refuse_unsigned("real_model/sample.py writes nothing")
    t0 = time.time()
    paths = material.histories()
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        some = pool.map(material.looked, paths, chunksize=1)
    checked = gates.gate_material({"ran": False, "passes": None}, some)
    if not checked["passes"]:
        sys.exit("\nREFUSED: " + "\n  ".join(checked["problems"]) + "\n  Nothing was written.\n")
    plan.OUT.mkdir(exist_ok=True)
    plan.POPULATION_PATH.write_text(dumps({
        "_env": environment(draw=plan.DRAW), "plan": str(plan.PLAN), "stage": "A", "gate": gate,
        "what": "the lists of the plan and what fixes each: python3 -m real_model.sample --fetch "
                "takes a history again by its commits. The lists, the paths and the owners are "
                "other people's and are not kept here",
        "digests": checked["digests"], "counts": material.counts(some),
        **population(some)}) + "\n")
    print(f"{len(some)} lists, {len(material.flagged(some))} flagged ({time.time() - t0:.0f} s)")
    print(f"-> {plan.POPULATION_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
