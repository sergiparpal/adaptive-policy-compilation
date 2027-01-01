"""
§3 of `PLAN_REAL_CAPABLE.md`: the closed session's questions, rebuilt from the answers it
kept, with no client and nothing asked.

Each run is played again as `real_model/run.py` played it, and the messages of each notice's
first call are taken as they are built. `authorship/run.py`'s reader refuses a kept answer
whose messages do not have its digest. What comes back is held here to the committed record
of the session too: the run, and the digest of each question.

It only reads the closed plan's file of answers. `run.played`, the closed way in, writes that
file again as it opens it, and nobody can pay for those answers twice. And it reads the
versions of a list as `real_model/believe.py` does, each distinct line once: the digests say
that nothing changes by it.

**This module is on the way to the model, and names no truth.** What the list in force says
reaches a question through the channel's notices alone, as it did in the session.
"""

from __future__ import annotations

import json
from collections import defaultdict
from functools import cache
from typing import Any, Collection, Iterable, NamedTuple

from authorship import run as erun
from real_drift import material as RM
from real_model import loop, material, run
from real_model import plan as OM
from real_model.believe import Year

Messages = list[dict[str, str]]
Key = tuple[str, int]                  # a list, and the arrival of one of its notices


class Rebuilt(NamedTuple):
    case: str
    firsts: dict[int, Messages]        # of the notices asked for, by arrival
    notices: int                       # of the run, all held to the record
    problems: list[str]


@cache
def session() -> dict[str, dict[str, Any]]:
    """The closed session's runs, from its committed record."""
    return {r["case"]: r for r in json.loads(OM.SESSION_PATH.read_text())["runs"]}


def notices() -> list[Key]:
    """Every notice it asked its model about, list by list and in order."""
    return [(case, s["arrival"]) for case, r in sorted(session().items()) for s in r["steps"]]


def digests() -> dict[Key, str]:
    """Of each notice's first question, as the record has it."""
    return {(case, c["arrival"]): c["asked"] for case, r in session().items()
            for c in r["calls"] if c["call"] == 0}


def job_of(case: str) -> run.Job:
    return run.Job("session", case, material.path_of(case), OM.NOTICES)


def rebuilt(case: str, chosen: Collection[int]) -> Rebuilt:
    """A run again, and the questions of some of its notices."""
    job, record = job_of(case), session()[case]
    history, problems = RM.load(job.path), []
    with job.answers.open() as f:
        if json.loads(f.readline()) != job.header(history):
            problems.append(f"{case}: its answers were kept under another request")
    kept = run.Kept(run.Nobody(), job.answers, run.kept_rows(job.answers))
    channel, call = material.Channel(Year(history)), run.calls_of(kept)
    firsts: dict[int, Messages] = {}

    def noted(j: int, which: int, messages: Messages) -> str | None:
        if which == 0:
            firsts[j] = messages
        return call(j, which, messages)
    got = loop.play(material.blind(history), channel, loop.Model(noted), job.most, job.stop)
    again = json.loads(json.dumps(run.said(job, got, channel)))
    problems += [f"{case}: the replay is not the record at {k}" for k, v in again.items()
                 if record.get(k) != v]
    asked = {c["arrival"]: c["asked"] for c in record["calls"] if c["call"] == 0}
    if {j: erun.digest(m) for j, m in firsts.items()} != asked:
        problems.append(f"{case}: its questions are not the record's")
    return Rebuilt(case, {j: firsts[j] for j in sorted(chosen) if j in firsts}, len(firsts),
                   problems)


def by_case(some: Iterable[Key]) -> dict[str, list[int]]:
    out: dict[str, list[int]] = defaultdict(list)
    for case, j in some:
        out[case].append(j)
    return dict(out)
