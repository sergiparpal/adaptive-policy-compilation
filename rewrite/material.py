"""
What a run of `PLAN_REWRITE.md` is asked about (§3): the list shown, the tickets
the reviewer complained about, and the log of the run's 2,000 arrivals.

**Two things serve the arrivals.** In `again` the grown list does, untouched. In
`after` `PLAN_DRIFT.md`'s `checked` does, repairing it at each notice, and the list
shown is its last. Both hear the same reviewer under the same draw.

**The log is `drift/loop.py`'s**, read through `model_drift/loop.py`'s `Memory`, and
it is not quite one entry an arrival, in two ways that §3 states:
- a ticket noticed more than once counts once, by its last notice. That happens in
  `again` alone, where nothing puts a ticket right;
- in `after`, an arrival whose ticket already has its own row leaves no silent
  entry, because the row decides it whatever the rules do.

This module is on the model's path. It is handed the queue the reviewer names, by
the channel and by no other route, and scores nothing (§5, rule D).
"""

from __future__ import annotations

from typing import Any, NamedTuple

from drift import loop as drift_loop
from drift import runs as DR
from edit import material as M
from edit.editor import Channel
from edit.lists import Box, Rules, queue_at
from grown import material as GM
from model_drift.loop import Memory

from . import plan, texts

Told = tuple[tuple[Box, str], ...]


class Heard(NamedTuple):
    """What serving the arrivals left."""
    rules: Rules                   # the list as the last arrival leaves it
    told: Told                     # each noticed ticket once, by its first notice
    log: Memory
    served: tuple[str | None, ...]         # what each arrival met


def untouched(rules: Rules, channel: Channel) -> Heard:
    """The list serves every arrival as it is."""
    pts, d = M.points(), M.points().decide(rules)
    log, told, served = Memory(), {}, []
    for j, t in enumerate(channel.arrivals):
        bit = pts.mask(t)
        x = queue_at(d, bit)
        served.append(x)
        if channel.notice(j, x):
            told.setdefault(t, channel.says[j])
            log.noticed(j, t, bit, channel.says[j], x is not None)
        else:
            log.passed(j, bit, x)
    return Heard(rules, tuple(told.items()), log, tuple(served))


def repaired(rules: Rules, channel: Channel, arm: str = "checked") -> Heard:
    """One of `PLAN_DRIFT.md`'s arms serves them, `checked` unless another is
    named."""
    play = drift_loop.Play(M.points(), rules, DR.HOW[arm])
    play.heard = Memory()
    for j in range(len(channel.arrivals)):
        play.arrival(j, channel)
    told = drift_loop.last_notices(channel, play.steps, 0)
    return Heard(play.here.rules, tuple(told.items()), play.heard, tuple(play.served))


SERVES = {"again": untouched, "after": repaired}


class Run(NamedTuple):
    """One of the arm's runs, as its asks find it."""
    arm: str
    who: str
    draw: int
    heard: Heard

    @property
    def name(self) -> str:
        return f"{self.arm} {self.who} r{self.draw}"


Key = tuple[str, str, int]         # the arm, the list and the draw


def run(arm: str, who: str, draw: int) -> Run:
    return Run(arm, who, draw, SERVES[arm](GM.grown(who), GM.heard_by(draw)))


def places() -> list[tuple[str, int]]:
    """The plan's lists, each with its two draws: list by list and draw by draw."""
    return [(w, k) for w in plan.LISTS for k in GM.draws_of(w)]


def keys(session: str) -> list[Key]:
    """The runs a session asks about, each once, before any order."""
    plan.session_path(session)
    return [(arm, w, k) for arm in plan.WRITTEN
            for w, k in (plan.SMOKE if session == "smoke" else places())]


def silent(r: Run) -> list[int]:
    """The brackets of §13: for each rule of the list shown, the silent entries
    whose ticket it decides and sends where the entry says."""
    return r.heard.log.by_rule(M.points().decide(r.heard.rules))


def message(r: Run) -> str:
    pts, h = M.points(), r.heard
    return texts.message(h.rules, pts.decide(h.rules), pts.mask, h.told, silent(r))


def messages(r: Run) -> list[dict[str, str]]:
    return texts.messages(message(r))


def counted(r: Run) -> dict[str, Any]:
    """§1's counts of a run: they score nothing."""
    pts, h = M.points(), r.heard
    d = pts.decide(h.rules)
    return {"rules": len(h.rules), "tickets": len(h.told),
            "still_disputed": sum(queue_at(d, pts.mask(t)) != q for t, q in h.told),
            "characters": len(message(r))}
