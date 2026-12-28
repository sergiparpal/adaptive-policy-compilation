"""
§3's loop, its memory and its check. One run is one list under one arm, arrival by
arrival, in the frozen corpus's order. Nothing here reads a truth, or whether the
reviewer is right, or that anything changed: a queue reaches the loop through the
channel's notices alone, and the loop hands the model only what a notice says.

    for each arrival j, at ticket T:
        what came at arrival j - `window` or before is forgotten
        no notice:                  the decision joins the log, unless T has a row;  go on
        T waits already, with the same queue:                                        go on
        T waits already, with another:      it stops waiting
        `most` notices heard:               T's own row goes on top;                 go on
        else T waits; at `size` waiting:    ask
    at the end of the arrivals, if any ticket waits:   ask

    ask: up to twice, while any ticket waits, the model is shown the list, the
    tickets remembered and those waiting. Each change of its answer, in its order,
    is made or refused; each waiting ticket the list now decides as its notice said
    is remembered. A ticket still waiting gets its own row on top, and is too.

**What is heard is `drift/loop.py`'s `Heard`**, the notices, one a ticket, and the
silent decisions, each with its arrival. **What is done stays**: forgetting never
touches the list.

**The check** is `model_edit/loop.py`'s, over the notices remembered and those
waiting, and in `logged` one condition more, `PLAN_SELFCHECK.md`'s: a change is
refused if it turns more silent decisions than the notices it puts right pay for.
Its reasons are tried in §3's order: invalid or unknown, breaks, nothing, silent.

**A change may take a rule out** (`"rule": null`). The identifier is not valid
after it.

**Who answers is an argument.** `run.py` hands the model, through the loops'
resumable asker; `gates.py` hands stand-ins that read the state instead of the
messages; `score.py` hands the recorded answers. An answer is the parsed JSON
object, or `Failed` when the ask brought none: then the ask ends, and its tickets
get their rows.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, NamedTuple

from authorship.run import digest
from drift import loop as drift_loop
from edit.editor import Channel
from edit.lists import QUEUE, Box, Decided, Points, Rule, Rules, queue_at, values
from model_edit import texts as T
from model_edit.loop import (Change, Failed, Refused, Round, list_sha, placed, read_change,
                             written)
from selfcheck.check import Price, pays

from . import plan, texts
from .texts import Heard

CHECK = Price(plan.AT_DECIDED, plan.AT_UNDECIDED)
NAMED = tuple(QUEUE)               # the queues, in the order `drift/loop.py` numbers them


class Memory(drift_loop.Heard):
    """`drift/loop.py`'s, read the two ways its own loop never needs."""

    def notices(self) -> list[Heard]:
        """The notices remembered, by the arrival each came at."""
        return sorted((j, t, NAMED[q]) for t, (j, _, q, _) in self._notices.items())

    def drop(self, ticket: Box) -> None:
        self._drop(ticket)

    def by_rule(self, d: Decided) -> list[int]:
        """How many silent decisions each rule of a list still decides as they were
        served. Where several that name one queue are left unbeaten, the first of
        them counts it."""
        out, seen = [], 0
        for u in d.unbeaten:
            mine, n = u & ~seen, 0
            seen |= u
            for m, planes in zip(d.by_queue, self._planes):
                for b, plane in enumerate(planes):
                    n += (mine & m & plane).bit_count() << b
            out.append(n)
        return out


class State(NamedTuple):
    """What a stand-in may read in the model's place. The model reads the
    messages."""
    rules: Rules
    decided: Decided
    old: list[Heard]               # the notices remembered that the ask does not ask about
    waiting: list[Heard]
    now: int                       # the arrival it is asked at


# answer(ask, round, messages, state) -> the answer's JSON object, or raises Failed
Answer = Callable[[int, int, list[dict[str, str]], State], Any]


@dataclass
class Ask:
    idx: int
    at: int                                     # the arrival it was asked at
    tickets: list[Heard]
    rounds: list[Round] = field(default_factory=list)
    rows: int = 0                               # tickets left to their own rows

    def as_dict(self) -> dict[str, Any]:
        return {"idx": self.idx, "at": self.at,
                "tickets": [[j, values(t), q] for j, t, q in self.tickets],
                "rounds": [r.as_dict() for r in self.rounds], "rows": self.rows}


class Held(NamedTuple):
    """A change the log refused, for `MD-h`: the list it was tried on, the one it
    would have left, and the tickets it would have put right."""
    ask: int
    round: int
    n: int
    rules: Rules
    trial: Rules
    fixes: tuple[Box, ...]


@dataclass
class Run:
    rules: Rules                                # the last list
    decided: Decided
    memory: Memory                              # what is still remembered at the end
    asks: list[Ask]
    notices: list[Heard]                        # those the model heard, a ticket's each time
    rows: list[tuple[int, Box, str, str]]       # arrival, ticket, queue, and why: `cap` or `ask`
    served: list[str | None]                    # what each arrival met
    lists: list[tuple[int, Rules]]              # the list each ask and each later row left
    held: list[Held]

    def as_dict(self) -> dict[str, Any]:
        return {"heard": len(self.notices), "asks": [a.as_dict() for a in self.asks],
                "rows": [[j, values(t), q, why] for j, t, q, why in self.rows],
                "lists": [[at, list_sha(rules)] for at, rules in self.lists],
                "final": written(self.rules), "final_sha": list_sha(self.rules)}


# ---------------------------------------------------------------------------
# One change
# ---------------------------------------------------------------------------

def tried(rules: Rules, shown: dict[str, int], raw: Any, names: dict[str, str],
          ) -> tuple[Rules, dict[str, int]]:
    """The list a change as the model wrote it would leave, and where each
    identifier shown would then point; or `Refused`."""
    if not texts.takes_out(raw):
        rule, replaces, before = read_change(raw, shown, names)
        return placed(rules, shown, rule, replaces, before)
    x = raw.get("replaces")
    if not (isinstance(x, str) and x in shown):
        raise Refused("unknown", T.why("unknown", json.dumps(x, ensure_ascii=False)))
    at = shown[x]
    return rules[:at] + rules[at + 1:], {i: y - (y > at) for i, y in shown.items() if i != x}


# ---------------------------------------------------------------------------
# The loop
# ---------------------------------------------------------------------------

class _Play:
    def __init__(self, points: Points, rules: Rules, answer: Answer, names: dict[str, str],
                 logged: bool, asks: int) -> None:
        self.points, self.answer, self.names = points, answer, names
        self.logged, self.most_rounds = logged, asks
        self.system = texts.system(names, logged)
        self.rules = tuple(rules)
        self.d = points.decide(self.rules)
        self.memory = Memory()
        self.waiting: list[tuple[int, Box, str, bool]] = []    # and whether it was decided
        self.asks: list[Ask] = []
        self.rows: list[tuple[int, Box, str, str]] = []
        self.lists: list[tuple[int, Rules]] = []
        self.held: list[Held] = []

    def fits(self, d: Decided, t: Box, q: str) -> bool:
        return queue_at(d, self.points.mask(t)) == q

    def put(self, rules: Rules) -> None:
        self.rules, self.d = rules, self.points.decide(rules)

    def reads(self, rules: Rules):
        """What the log reads of a list: its rules, without the tickets' own rows."""
        return self.memory.reads(drift_loop.read(self.points, rules).alone)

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
                raise Refused("silent", texts.SILENTLY.format(before.passes - after.passes,
                                                              len(fixes)))
        return trial, e, moved

    def ask(self, now: int) -> None:
        a = Ask(len(self.asks), now, [w[:3] for w in self.waiting])
        self.asks.append(a)
        for j, t, q, decided in self.waiting:
            self.memory.noticed(j, t, self.points.mask(t), q, decided)
        asked = {t for _, t, _, _ in self.waiting}
        old = [x for x in self.memory.notices() if x[1] not in asked]
        messages: list[dict[str, str]] = []
        payload, applied, refused = None, [], []
        for round_ in range(self.most_rounds):
            new = [w[:3] for w in self.waiting]
            silent = self.memory.by_rule(self.d) if self.logged else None
            shape = (self.rules, self.d, self.points.mask)
            if round_ == 0:
                messages = T.messages(self.system, texts.first(
                    *shape, old, new, self.names, now, silent))
            else:
                messages = messages + [
                    {"role": "assistant", "content": T.turn(payload)},
                    {"role": "user", "content": texts.again(
                        *shape, applied, refused, new, self.names, now, silent)}]
            try:
                payload = self.answer(a.idx, round_, messages,
                                      State(self.rules, self.d, list(old), new, now))
            except Failed:
                a.rounds.append(Round(round_, digest(messages), True, [], list_sha(self.rules),
                                      len(self.waiting)))
                break
            applied, refused, changes = [], [], []
            raw = payload.get("changes") if isinstance(payload, dict) else None
            shown = {T.identifier(i): i for i in range(len(self.rules))}
            every = [(t, q) for _, t, q in old + new]
            for n, c in enumerate(raw if isinstance(raw, list) else [], 1):
                try:
                    self.rules, self.d, shown = self.judged(a, round_, n, c, shown, every)
                except Refused as r:
                    refused.append((n, r.text))
                    changes.append(Change(n, False, r.kind, r.text))
                    continue
                applied.append(n)
                changes.append(Change(n, True))
            # what is now right is defended in the second round as an earlier notice is
            old = sorted(old + [w[:3] for w in self.waiting if self.fits(self.d, w[1], w[2])])
            self.waiting = [w for w in self.waiting if not self.fits(self.d, w[1], w[2])]
            a.rounds.append(Round(round_, digest(messages), False, changes,
                                  list_sha(self.rules), len(self.waiting)))
            if not self.waiting:
                break
        for j, t, q, _ in self.waiting:
            self.put((Rule(t, q),) + self.rules)
            self.rows.append((j, t, q, "ask"))
            a.rows += 1
        self.waiting = []
        self.lists.append((now, self.rules))


def play(points: Points, rules: Rules, channel: Channel, answer: Answer, names: dict[str, str],
         logged: bool, size: int = plan.SIZE, most: int = plan.NOTICES,
         window: int | None = plan.WINDOW, asks: int = plan.ASKS) -> Run:
    """One run. `size` tickets an ask, `most` notices heard, `window` arrivals
    remembered, or all of them."""
    p = _Play(points, rules, answer, names, logged, asks)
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
    if p.waiting:
        p.ask(len(channel.arrivals) - 1)
    return Run(p.rules, p.d, p.memory, p.asks, notices, p.rows, served, p.lists, p.held)
