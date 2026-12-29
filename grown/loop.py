"""
§3's change, inside `model_drift/loop.py`'s loop. Nothing here reads a truth, or
which group a run is of: a queue reaches the loop through the channel's notices
alone, and the loop hands the model only what a notice says.

**The loop, its memory and its check are that module's for `logged`**, called: what
is forgotten, whom an ask waits for, what each message shows, what the check
refuses and in what order it tries its reasons. Two things are this plan's.

**A change may take the place of several rules**, or take several out: `tried`.
With one identifier or none it is the closed plan's change, and `GL-g3` plays that
plan's 120 recorded runs through this module to hold it to that.

**The list the rows read is the one the last arrival leaves**, before the ask that
the end of the arrivals makes. `Run.stands` is that list, `Run.rules` the last one.

`_Play.judged` and `play` are copies of the closed ones, which call their own
module's `tried` and keep no list but the last. They differ in that and in nothing
else, and the same check holds them to it.

**Who answers is an argument**, as there: `run.py` hands the model, through the
loops' resumable asker; `gates.py` stand-ins; `score.py` the recorded answers.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from edit.editor import Channel
from edit.lists import Box, Decided, Points, Rule, Rules, queue_at
from model_drift import loop as ML
from model_drift.loop import CHECK, Answer, Ask, Held, Refused
from model_drift.texts import SILENTLY, Heard, takes_out
from model_edit import texts as T
from model_edit.loop import list_sha, written
from selfcheck.check import pays

from . import plan, texts


# ---------------------------------------------------------------------------
# One change
# ---------------------------------------------------------------------------

def unknown(x: Any) -> Refused:
    return Refused("unknown", T.why("unknown", json.dumps(x, ensure_ascii=False)))


def tried(rules: Rules, shown: dict[str, int], raw: Any, names: dict[str, str],
          ) -> tuple[Rules, dict[str, int]]:
    """The list a change as the model wrote it would leave, and where each
    identifier shown would then point; or `Refused`.

    The new rule goes directly above the one `before` names; with none, in the
    place of the first in the list of those it replaces; with none of either, at
    the end. Then the rules it replaces leave the list. The identifier of the first
    of them names the new rule, and those of the others stop being valid."""
    c = raw if isinstance(raw, dict) else {}
    out, rule = takes_out(raw), None
    if not out:
        try:
            rule = T.read_rule(c.get("rule"), names)
        except T.Invalid as exc:
            raise Refused("invalid", T.why("invalid", exc)) from exc
    named = c.get("replaces")
    ids = [] if named is None else named if isinstance(named, list) else [named]
    for x in ids:
        if not (isinstance(x, str) and x in shown):
            raise unknown(x)
    gone = sorted({shown[x] for x in ids})
    if out and not gone:
        raise unknown(named)
    before = None if out else c.get("before")
    if before is not None and not (isinstance(before, str) and before in shown):
        raise unknown(before)
    at = shown[before] if before is not None else gone[0] if gone else len(rules)
    top = [i for i in range(at) if i not in gone]
    low = [i for i in range(at, len(rules)) if i not in gone]
    new = () if rule is None else (rule,)
    to = {i: n for n, i in enumerate(top)}
    to.update({i: len(top) + len(new) + n for n, i in enumerate(low)})
    if new and gone:
        to[gone[0]] = len(top)
    return (tuple(rules[i] for i in top) + new + tuple(rules[i] for i in low),
            {x: to[i] for x, i in shown.items() if i in to})


# ---------------------------------------------------------------------------
# The loop
# ---------------------------------------------------------------------------

@dataclass
class Run(ML.Run):
    stands: Rules                  # the list as the last arrival leaves it, which the rows read
    tail: bool                     # whether the end of the arrivals made an ask

    def as_dict(self) -> dict[str, Any]:
        return {**super().as_dict(), "tail": self.tail, "stands": written(self.stands),
                "stands_sha": list_sha(self.stands)}


class _Play(ML._Play):
    def __init__(self, points: Points, rules: Rules, answer: Answer, names: dict[str, str],
                 logged: bool, asks: int, system: str) -> None:
        super().__init__(points, rules, answer, names, logged, asks)
        self.system = system

    def judged(self, a: Ask, round_: int, n: int, raw: Any, shown: dict[str, int],
               every: list[tuple[Box, str]]) -> tuple[Rules, Decided, dict[str, int]]:
        """The list a change leaves, if §3 lets it be made; else `Refused`."""
        trial, moved = tried(self.rules, shown, raw, self.names)
        d, e = self.d, self.points.decide(trial)
        was = [self.fits(d, t, q) for t, q in every]
        now = [self.fits(e, t, q) for t, q in every]
        for (t, q), x, y in zip(every, was, now):
            if x and not y:
                raise Refused("breaks", T.why("breaks", T.ticket(t), self.names[q]))
        fixes = tuple(t for (t, _), x, y in zip(every, was, now) if y and not x)
        if not fixes:
            raise Refused("nothing", T.why("nothing"))
        if self.logged:
            before, after = self.reads(self.rules), self.reads(trial)
            if not pays(before, after, CHECK):
                self.held.append(Held(a.idx, round_, n, self.rules, trial, fixes))
                raise Refused("silent", SILENTLY.format(before.passes - after.passes,
                                                        len(fixes)))
        return trial, e, moved


def play(points: Points, rules: Rules, channel: Channel, answer: Answer,
         names: dict[str, str] = texts.NAMES, logged: bool = True, size: int = plan.SIZE,
         most: int = plan.NOTICES, window: int | None = plan.WINDOW, asks: int = plan.ASKS,
         system: str | None = None) -> Run:
    """One run. The defaults are this plan's; the checks hand it the closed plans'."""
    p = _Play(points, rules, answer, names, logged, asks, system or texts.system())
    notices: list[Heard] = []
    served: list[str | None] = []
    for j, t in enumerate(channel.arrivals):
        if window is not None:
            p.memory.forget(j - window)
        bit = points.mask(t)
        x, says = queue_at(p.d, bit), channel.says[j]
        served.append(x)
        if not channel.notice(j, x):
            if not any(r.box == t for r in p.rules):       # a row decides it whatever the rules do
                p.memory.passed(j, bit, x)
            continue
        if any(t == w[1] and says == w[2] for w in p.waiting):
            continue
        p.waiting = [w for w in p.waiting if w[1] != t]
        if len(notices) == most:
            p.memory.noticed(j, t, bit, says, x is not None)
            p.put((Rule(t, says),) + p.rules)
            p.rows.append((j, t, says, "cap"))
            p.lists.append((j, p.rules))
            continue
        notices.append((j, t, says))
        p.memory.drop(t)
        p.waiting.append((j, t, says, x is not None))
        if len(p.waiting) == size:
            p.ask(j)
    stands, tail = p.rules, bool(p.waiting)
    if tail:
        p.ask(len(channel.arrivals) - 1)
    return Run(p.rules, p.d, p.memory, p.asks, notices, p.rows, served, p.lists, p.held,
               stands, tail)
