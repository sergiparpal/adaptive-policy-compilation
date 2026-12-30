"""
A REPOSITORY'S YEAR, taken from its history by commit (`PLAN_REAL_DRIFT.md` §3).
It reads no list and prints none: sizes and names of repositories, nothing else.

What comes back is a file under `plan.HISTORIES`, outside git: the changes to the
main branch with the files each touched, every version of the list, and the files
at both ends.

**A clone cut by date is cut short.** `git` follows the main branch from the end,
and `--shallow-since` stops it at the first merge that brings in a commit older than
the date, however recent the merge. So the clone asks for years more than the year,
and the year is cut out of it afterwards.

    python3 -m real_drift.fetch                  # the held-out lists that are missing
    python3 -m real_drift.fetch --development    # the drafter's, once population.json is there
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
from pathlib import Path
from typing import Any, NamedTuple

from . import plan

DEEP = "2020-01-01T00:00:00Z"
AT_A_TIME = 4
REAL_LISTS = Path("results_real_lists/population.json")


class Wanted(NamedTuple):
    case: str                      # the repository, and `@year` for an earlier one
    last: str                      # the commit it stops at
    first: str | None              # the one it starts from; else the first of the year
    to: Path


def file_of(case: str) -> str:
    return case.replace("/", "__") + ".json.gz"


class Clone:
    """A bare clone with the changes and their trees, and no file's text until asked."""

    def __init__(self, repository: str, at: str):
        self.at, self.env = at, dict(os.environ, GIT_TERMINAL_PROMPT="0")
        subprocess.run(["git", "clone", "-q", "--bare", "--single-branch", "--filter=blob:none",
                        f"--shallow-since={DEEP}", f"https://github.com/{repository}.git", at],
                       check=True, capture_output=True, env=self.env)

    def git(self, *said: str) -> str:
        got = subprocess.run(["git", "-C", self.at, "-c", "core.quotePath=false", *said],
                             check=True, capture_output=True, env=self.env)
        return got.stdout.decode("utf8", "surrogateescape")

    def changes(self, last: str) -> list[list[Any]]:
        """The main branch up to a commit, oldest first: commit, time, files."""
        said = self.git("log", "--first-parent", "-m", "--reverse", "--no-renames", "--name-only",
                        "-z", "--format=%x01%H %ct", last)
        out = []
        for one in said.split("\x01")[1:]:
            head, _, rest = one.partition("\0")
            commit, when = head.split()[:2]
            files = [f.lstrip("\n") for f in rest.lstrip("\n").split("\0") if f.strip("\n")]
            out.append([commit, int(when), files])
        return out

    def files(self, commit: str) -> list[str]:
        return [f for f in self.git("ls-tree", "-r", "--name-only", "-z", commit).split("\0") if f]

    def list_at(self, commit: str) -> str | None:
        for path in plan.WHERE:
            got = subprocess.run(["git", "-C", self.at, "cat-file", "blob", f"{commit}:{path}"],
                                 capture_output=True, env=self.env)
            if got.returncode == 0:
                return got.stdout.decode("utf8", "replace")
        return None

    def cut_at(self, commit: str) -> bool:
        """The clone, and not the repository, begins here."""
        shallow = Path(self.at) / "shallow"
        return shallow.exists() and commit in shallow.read_text().split()


def where_it_starts(changes: list[list[Any]], first: str | None) -> int:
    """The commit named, or the first dated in the year."""
    for k, (commit, when, _) in enumerate(changes):
        if commit == first if first else when >= plan.SINCE:
            return k
    raise ValueError("no commit to start from")


def year(clone: Clone, want: Wanted) -> dict[str, Any]:
    changes = clone.changes(want.last)
    k = where_it_starts(changes, want.first)
    if not k and want.first is None and clone.cut_at(changes[0][0]):
        raise ValueError("the clone does not reach the start of the year")
    changes = changes[k:]
    start = changes[0][0]
    versions = [[0, clone.list_at(start)]] + [
        [j, clone.list_at(commit)] for j, (commit, _, files) in enumerate(changes)
        if j and set(files) & set(plan.WHERE)]
    return {"repo": want.case, "start": start, "end": want.last, "commits": changes[1:],
            "first": clone.files(start), "last": clone.files(want.last), "versions": versions}


def fetch(want: Wanted) -> dict[str, Any]:
    at = tempfile.mkdtemp(prefix="real_drift_")
    try:
        got = year(Clone(want.case.partition("@")[0], at), want)
    except (subprocess.CalledProcessError, ValueError) as e:
        return {"case": want.case, "failed": type(e).__name__ if isinstance(
            e, subprocess.CalledProcessError) else str(e)}
    finally:
        shutil.rmtree(at, ignore_errors=True)
    want.to.parent.mkdir(parents=True, exist_ok=True)
    half = want.to.with_suffix(".half")
    with gzip.open(half, "wt", encoding="utf8", errors="surrogateescape") as f:
        json.dump(got, f)
    half.rename(want.to)
    return {"case": want.case, "changes": len(got["commits"]), "versions": len(got["versions"])}


def wanted(development: bool) -> list[Wanted]:
    """By the commits `population.json` holds, once the stage has written it; before,
    each held-out list up to the commit `PLAN_REAL_LISTS.md` fixed."""
    if plan.POPULATION_PATH.exists():
        rows = json.loads(plan.POPULATION_PATH.read_text())
        some = [(case, last, first) for case, first, last, *_ in
                rows["development" if development else "held_out"]]
    elif development:
        sys.exit(f"{plan.POPULATION_PATH} names the drafter's commits, and it is not here yet")
    else:
        some = [(r[0], r[1], None) for r in json.loads(REAL_LISTS.read_text())["ownership"]]
    out = []
    for case, last, first in some:
        folder = plan.HELD[0] if not development else plan.DEVELOPMENT["@" in case]
        out.append(Wanted(case, last, first, plan.HISTORIES / folder / file_of(case)))
    return [w for w in out if not w.to.exists()]


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    some = wanted("--development" in argv)
    print(f"{len(some)} histories to fetch, into {plan.HISTORIES}", flush=True)
    failed = 0
    with multiprocessing.get_context("spawn").Pool(AT_A_TIME) as pool:
        for got in pool.imap_unordered(fetch, some):
            failed += "failed" in got
            print(json.dumps(got), flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
