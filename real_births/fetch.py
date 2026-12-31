"""
A LIST'S FIRST YEAR, taken again from its repository by commit (`PLAN_REAL_BIRTHS.md`
§3). It prints sizes and names of repositories, nothing else.

`population.json` holds what fixes each history: the commit where its list was born, the
last of the year, and the digests of what lies between. What comes back has to give them
again, or it is not kept.

**A clone cut by date is cut short**, at the first merge that brings in an older commit. So
the main branch is followed first whole, without its files, and the clone with files is
held to it commit by commit. One that does not reach the commit before the birth is asked
for again, whole.

**The births were found by the drafter's own script** over GitHub's answers, before this
package existed. Here the commit before each is read again: it has no list with a rule.

    python3 -m real_births.fetch     # the held-out lists that are missing, once there is a record

The rehearsal's births are `real_drift/fetch.py`'s.
"""

from __future__ import annotations

import gzip
import json
import multiprocessing
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, NamedTuple

from real_drift import fetch as RD
from real_drift.lists import read

from . import material, plan

AT_A_TIME = 4
EARLIER = 60 * 86400                   # how long before the birth the first clone reaches


class Wanted(NamedTuple):
    row: list[Any]                     # as `population.json` keeps it
    to: Path

    @property
    def case(self) -> str:
        return self.row[0]


class Clone(RD.Clone):
    """A bare repository with one commit and what leads to it."""

    def __init__(self, url: str, at: str, commit: str, *how: str):
        self.at, self.env = at, dict(os.environ, GIT_TERMINAL_PROMPT="0")
        subprocess.run(["git", "init", "-q", "--bare", at], check=True, capture_output=True,
                       env=self.env)
        self.git("remote", "add", "origin", url)
        self.git("config", "remote.origin.promisor", "true")
        self.git("fetch", "-q", *how, "origin", commit)

    def branch(self, last: str) -> list[tuple[str, int]]:
        """The main branch up to a commit, oldest first."""
        said = self.git("log", "--first-parent", "--reverse", "--format=%H %ct", last)
        return [(c, int(when)) for c, when in map(str.split, said.splitlines())]


def year(clone: RD.Clone, case: str, first: str, last: str, branch: list[str]
         ) -> dict[str, Any]:
    """From the birth on: no list, the one that was born, and those after it."""
    changes = clone.changes(last)
    said = [commit for commit, _, _ in changes]
    if said != branch[-len(said):] or first not in said:
        raise ValueError("the clone is not the main branch")
    k = said.index(first)
    if not k and first != branch[0]:
        raise ValueError("the clone does not reach the commit before the birth")
    born = clone.list_at(first)
    if not read(born) or k and read(clone.list_at(said[k - 1])):
        raise ValueError("no list was born there")
    after = changes[k + 1:]
    return {"repo": case, "start": first, "end": last, "born": changes[k][1], "commits": after,
            "first": clone.files(first), "last": clone.files(last),
            "versions": [[0, None], [0, born], *(
                [j, clone.list_at(commit)] for j, (commit, _, files) in enumerate(after, 1)
                if set(files) & set(plan.WHERE))]}


def fetch(want: Wanted) -> dict[str, Any]:
    case, first, last = want.row[:3]
    url, wrong = f"https://github.com/{case}.git", "nothing came"
    at = tempfile.mkdtemp(prefix="real_births_")
    try:
        branch = Clone(url, f"{at}/branch", last, "--filter=tree:0").branch(last)
        commits = [commit for commit, _ in branch]
        k = commits.index(first)
        since = datetime.fromtimestamp(min(when for _, when in branch[max(0, k - 1):k + 1])
                                       - EARLIER, timezone.utc)
        for n, how in enumerate(([f"--shallow-since={since:%Y-%m-%dT%H:%M:%SZ}"], [])):
            try:
                got = year(Clone(url, f"{at}/{n}", last, "--filter=blob:none", *how), case, first,
                           last, commits)
            except (subprocess.CalledProcessError, ValueError) as e:
                wrong = type(e).__name__ if isinstance(e, subprocess.CalledProcessError) else str(e)
                continue
            if material.row(got) != want.row:
                return {"case": case, "failed": "it is not the history the record fixes"}
            want.to.parent.mkdir(parents=True, exist_ok=True)
            half = want.to.with_suffix(".half")
            with gzip.open(half, "wt", encoding="utf8", errors="surrogateescape") as f:
                json.dump(got, f)
            half.rename(want.to)
            return {"case": case, "changes": len(got["commits"]), "versions": len(got["versions"])}
        return {"case": case, "failed": wrong}
    except (subprocess.CalledProcessError, ValueError) as e:
        return {"case": case, "failed": type(e).__name__}
    finally:
        shutil.rmtree(at, ignore_errors=True)


def wanted() -> list[Wanted]:
    if not plan.POPULATION_PATH.exists():
        sys.exit(f"{plan.POPULATION_PATH} names the commits, and the stage has not written it yet")
    rows = json.loads(plan.POPULATION_PATH.read_text())["held_out"]
    some = [Wanted(row, plan.HISTORIES / RD.file_of(row[0])) for row in rows]
    return [w for w in some if not w.to.exists()]


def main() -> int:
    some, failed = wanted(), 0
    print(f"{len(some)} histories to fetch, into {plan.HISTORIES}", flush=True)
    with multiprocessing.get_context("spawn").Pool(AT_A_TIME) as pool:
        for got in pool.imap_unordered(fetch, some):
            failed += "failed" in got
            print(json.dumps(got), flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
