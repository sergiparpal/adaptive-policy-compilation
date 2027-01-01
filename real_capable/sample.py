"""
STAGE A of `PLAN_REAL_CAPABLE.md` (§3): the day each notice's file changed hands, and the
draw. Free, and it asks nobody anything.

**When a file changed hands** is the day, in UTC, of the version of the list that first gave
it to the owner it has at the notice, with no other owner since. Where the year's first list
already did, nobody can say, and the notice is left out. A notice stays if that day is after
`plan.AFTER`, the last of the month in which the maker of the more capable model says that
its training data end. Ten a list are then drawn.

**The smoke run's twelve** come from those left out: a notice of each of twelve lists.

The record names repositories, arrivals and days, and the digest of each question. It holds
no path, owner or word of a list. It reads the histories, which are not in the repository,
and the list in force: the sample was chosen with it in hand (§0).

    python3 -m real_capable.sample
"""

from __future__ import annotations

import hashlib
import json
import multiprocessing
import os
import random
import sys
from collections import Counter
from datetime import datetime, timezone
from typing import Any, Iterable, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift import material as RM
from real_drift.lists import Deciding
from real_model import material
from real_model.believe import Year

from . import plan, questions
from .questions import Key

WORKERS = min(8, os.cpu_count() or 1)
Days = dict[Key, "str | None"]         # None where the year's first list already gave it


# ---------------------------------------------------------------------------
# The day a file changed hands
# ---------------------------------------------------------------------------

def day(seconds: int) -> str:
    return datetime.fromtimestamp(seconds, timezone.utc).date().isoformat()


def handed(history: dict[str, Any], arrivals: Iterable[int], year: Year | None = None,
           ) -> dict[int, str | None]:
    """Of each arrival's file, the day its right owner was first given it."""
    year, read = year or Year(history), {}

    def owner(version: int, path: str) -> Any:
        if version not in read:
            read[version] = Deciding(year.versions[version])
        return read[version].owner(path)
    out = {}
    for j in arrivals:
        a = year.arrivals[j]
        v = a.version
        while v > 0 and owner(v - 1, a.path) == a.owner:
            v -= 1
        change = year.since[v]         # the commit that wrote that version; 0 for the first
        out[j] = day(history["commits"][change - 1][1]) if change > 0 else None
    return out


def of_a_list(job: tuple[str, list[int]]) -> Days:
    case, arrivals = job
    return {(case, j): d for j, d in
            handed(RM.load(material.path_of(case)), arrivals).items()}


def days(workers: int = WORKERS) -> Days:
    """Of the closed session's 1,790 notices."""
    jobs = list(questions.by_case(questions.notices()).items())
    with multiprocessing.get_context("fork").Pool(workers) as pool:
        return {k: d for some in pool.imap_unordered(of_a_list, jobs) for k, d in some.items()}


# ---------------------------------------------------------------------------
# The draw
# ---------------------------------------------------------------------------

def after(some: Days, since: str = plan.AFTER) -> list[Key]:
    return sorted(k for k, d in some.items() if d is not None and d > since)


def drawn(some: Sequence[Key]) -> list[Key]:
    """At most ten a list, by the list's own seed over its notices in order."""
    return sorted((case, j) for case, arrivals in sorted(questions.by_case(some).items())
                  for j in random.Random(plan.DRAW_SEED.format(case)).sample(
                      sorted(arrivals), min(plan.A_LIST, len(arrivals))))


def smoke(some: Days) -> list[Key]:
    """A notice of each of twelve lists, among those the day leaves out."""
    out = questions.by_case(sorted(some.keys() - set(after(some))))
    rng = random.Random(plan.SMOKE_SEED)
    return sorted((case, rng.choice(out[case]))
                  for case in rng.sample(sorted(out), plan.SMOKE_LISTS))


def sha(some: Sequence[Key]) -> str:
    return hashlib.sha256(json.dumps([list(k) for k in some],
                                     separators=(",", ":")).encode()).hexdigest()


def counts(some: Days) -> dict[str, Any]:
    """§1's counts of the notices, but for who was exact at them."""
    left, sample = after(some), drawn(after(some))
    lists = lambda ks: [len(ks), len({case for case, _ in ks})]              # noqa: E731
    return {"asked": lists(some.keys()), "after": lists(left), "sample": lists(sample),
            "left out": lists(some.keys() - set(left)),
            "from the start": sum(d is None for d in some.values()),
            "three lists": sum(n for _, n in Counter(c for c, _ in left).most_common(3)),
            "sizes": sorted(Counter(c for c, _ in sample).values(), reverse=True),
            "after it came out": sum((some[k] or "") > plan.OUT_SINCE for k in sample)}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def record(some: Days) -> dict[str, Any]:
    asked, sample = questions.digests(), drawn(after(some))
    row = lambda k: {"case": k[0], "arrival": k[1], "handed": some[k],       # noqa: E731
                     "question": asked[k]}
    return {"_env": environment(), "plan": str(plan.PLAN), "stage": "A",
            "what": "the notices of PLAN_REAL_MODEL.md's session whose file changed hands after "
                    "the more capable model's training data end, at most ten a list, drawn",
            "after": plan.AFTER, "a_list": plan.A_LIST, "draw_seed": plan.DRAW_SEED,
            "smoke_seed": plan.SMOKE_SEED, "sha256": sha(sample), "counts": counts(some),
            "sample": [row(k) for k in sample], "smoke": [row(k) for k in smoke(some)]}


def committed(part: str) -> dict[Key, dict[str, Any]]:
    """The `sample` or the `smoke` notices, from the record alone."""
    return {(x["case"], x["arrival"]): x
            for x in json.loads(plan.SAMPLE_PATH.read_text())[part]}


def main(argv: list[str] | None = None) -> int:
    plan.refuse_unsigned("real_capable/sample.py writes nothing")
    got = record(days())
    if got["sha256"] != plan.SAMPLE_SHA:
        sys.exit("\nSTOPPED: the sample is not §7's. Nothing was written.\n")
    plan.OUT.mkdir(parents=True, exist_ok=True)
    plan.SAMPLE_PATH.write_text(dumps(got) + "\n")
    print(f"{len(got['sample'])} notices on {got['counts']['sample'][1]} lists, of "
          f"{got['counts']['asked'][0]}; {len(got['smoke'])} for the smoke run")
    print(f"-> {plan.SAMPLE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
