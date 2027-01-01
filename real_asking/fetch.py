"""
THE HISTORIES AGAIN, by the commits that fix them (`PLAN_REAL_ASKING.md` §2.8). It prints
sizes and names of repositories, nothing else.

`population.json` holds what fixes each of the 136: the commits it runs between, and the
digests of what lies between them. `real_drift/fetch.py` takes it, as it is, and what comes
back has to give those digests again, or it is not kept.

**How the 136 were found is not here**: GitHub's search and the drafter's own script, both
of 2027-01-01, which no code can ask again (§1).

    python3 -m real_asking.fetch     # those that are missing, once there is a record

The rehearsal's are `real_model/sample.py --fetch`'s and `real_drift/fetch.py`'s.
"""

from __future__ import annotations

import json
import multiprocessing
import sys
from pathlib import Path
from typing import Any, NamedTuple

from real_drift import fetch as RD
from real_drift import material as RM

from . import plan


class Wanted(NamedTuple):
    row: list[Any]                     # as `population.json` keeps it
    to: Path


def wanted() -> list[Wanted]:
    if not plan.POPULATION_PATH.exists():
        sys.exit(f"{plan.POPULATION_PATH} names the commits, and it is not here yet")
    rows = json.loads(plan.POPULATION_PATH.read_text())["new"]
    some = [Wanted(r, plan.HISTORIES / RD.file_of(r[0])) for r in rows]
    return [w for w in some if not w.to.exists()]


def fetch(want: Wanted) -> dict[str, Any]:
    case, first, last, *_ = want.row
    got = RD.fetch(RD.Wanted(case, last, first, want.to))
    if "failed" not in got and RM.row(RM.load(want.to)) != want.row:
        want.to.unlink()
        return {"case": case, "failed": "it is not the history the record fixes"}
    return got


def main() -> int:
    some, failed = wanted(), 0
    print(f"{len(some)} histories to fetch, into {plan.HISTORIES}", flush=True)
    with multiprocessing.get_context("spawn").Pool(RD.AT_A_TIME) as pool:
        for got in pool.imap_unordered(fetch, some):
            failed += "failed" in got
            print(json.dumps(got), flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
