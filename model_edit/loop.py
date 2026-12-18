"""
§3's loop and its check. One run is one base under one arm, arrival by arrival,
in the frozen corpus's order. Nothing here reads a truth: the queue a reviewer
names reaches the loop through the channel's notices, as it reaches
`edit/editor.py`, and the loop hands the model only what a notice says.

    for each arrival, at ticket T:
        no notice, or T waits already:     go on
        `most` notices heard:              T's own row on top, and T is kept
        else T waits; at `size` waiting:   ask
    at the end of the arrivals, if any ticket waits:   ask

    ask: up to twice, while any ticket waits, the model is shown the list, the
    tickets kept and those waiting. Each change of its answer, in its order, is
    made or refused; each waiting ticket the list now decides as its notice said
    is kept. A ticket still waiting gets its own row on top, and is kept.

**The check** reads only the notices. A change is made when some kept or
waiting ticket the list decided against its notice is decided as it said, and
none that was decided as it said no longer is. Otherwise it is refused, as it is
when its rule is not valid or it names an identifier the model was not shown.

**Who answers is an argument.** `run.py` hands the model, through the loops'
resumable asker; `gates.py` hands stand-ins that read the state instead of the
messages; `score.py` hands the recorded answers. An answer is the parsed JSON
object, or `Failed` when the ask brought none: then the ask ends, and its
tickets get their rows.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Callable, Sequence

from authorship.run import digest
from edit import editor
from edit.editor import Channel
from edit.lists import Box, Decided, Points, Rule, Rules, queue_at, values

from . import plan, texts


class Failed(Exception):
    """An ask that brought no answer: no JSON after every try, or calls that
    failed. Its tickets get their rows."""


@dataclass
class State:
    """What a stand-in may read in the model's place. The model reads the
    messages."""
    rules: Rules
    decided: Decided
    kept: dict[Box, str]
    waiting: list[tuple[Box, str]]


# answer(ask, round, messages, state) -> the answer's JSON object, or raises Failed
Answer = Callable[[int, int, list[dict[str, str]], State], Any]


@dataclass
class Change:
    n: int                         # its place in the answer, from 1
    made: bool
    kind: str | None = None        # why it was refused: nothing, breaks, unknown, invalid
    text: str | None = None        # the reason, as the second message gives it

    def as_dict(self) -> dict[str, Any]:
        return {"n": self.n, "made": self.made, "kind": self.kind, "text": self.text}


@dataclass
class Round:
    round: int
    digest: str                    # of the messages sent
    failed: bool
    changes: list[Change]
    list_sha: str                  # of the list after the round
    left: int                      # tickets still waiting after it

    def as_dict(self) -> dict[str, Any]:
        return {"round": self.round, "digest": self.digest, "failed": self.failed,
                "changes": [c.as_dict() for c in self.changes], "list_sha": self.list_sha,
                "left": self.left}


@dataclass
class Ask:
    idx: int
    tickets: list[tuple[int, Box, str]]        # the arrival, the ticket, the notice's queue
    rounds: list[Round] = field(default_factory=list)
    rows: int = 0                               # tickets left to their own rows

    def as_dict(self) -> dict[str, Any]:
        return {"idx": self.idx,
                "tickets": [[j, values(t), q] for j, t, q in self.tickets],
                "rounds": [r.as_dict() for r in self.rounds], "rows": self.rows}


@dataclass
class Run:
    rules: Rules                   # the last list
    decided: Decided
    kept: dict[Box, str]
    asks: list[Ask]
    rows: list[tuple[int, Box, str, str]]      # arrival, ticket, queue, and why: `cap` or `ask`
    heard: int                     # notices the model heard
    served: list[str | None] = field(default_factory=list)    # what each arrival met
    after: list[Rules] = field(default_factory=list)          # the list after each ask

    def as_dict(self) -> dict[str, Any]:
        return {"heard": self.heard, "asks": [a.as_dict() for a in self.asks],
                "rows": [[j, values(t), q, why] for j, t, q, why in self.rows],
                "kept": len(self.kept), "final": written(self.rules),
                "final_sha": list_sha(self.rules)}


def written(rules: Rules) -> list[Any]:
    """`edit/material.py`'s form of a list, which §7's digests read."""
    return [[values(r.box), r.queue] for r in rules]


def list_sha(rules: Rules) -> str:
    return hashlib.sha256(json.dumps(written(rules), separators=(",", ":")).encode()).hexdigest()


# ---------------------------------------------------------------------------
# One change
# ---------------------------------------------------------------------------

def placed(rules: Rules, shown: dict[str, int], rule: Rule, replaces: str | None,
           before: str | None) -> tuple[Rules, dict[str, int]]:
    """The list with `rule` placed, and where each identifier shown now points.
    With no `before` it stands where the rule it replaces stood, or at the end.
    A rule placed before itself stays where it was."""
    out = list(rules)
    at = len(out)
    if replaces is not None:
        at = shown[replaces]
        out.pop(at)
    if before is not None and before != replaces:
        b = shown[before]
        at = b - (replaces is not None and shown[replaces] < b)
    out.insert(at, rule)
    now: dict[str, int] = {}
    for i, x in shown.items():
        if i == replaces:
            now[i] = at
            continue
        y = x - (replaces is not None and x > shown[replaces])
        now[i] = y + (y >= at)
    return tuple(out), now


def read_change(raw: Any, shown: dict[str, int], names: dict[str, str],
                ) -> tuple[Rule, str | None, str | None]:
    """A change as the model wrote it, or `Refused`."""
    c = raw if isinstance(raw, dict) else {}
    try:
        rule = texts.read_rule(c.get("rule"), names)
    except texts.Invalid as exc:
        raise Refused("invalid", texts.why("invalid", exc)) from exc
    out = []
    for key in ("replaces", "before"):
        x = c.get(key)
        if x is not None and not (isinstance(x, str) and x in shown):
            raise Refused("unknown", texts.why("unknown", json.dumps(x, ensure_ascii=False)))
        out.append(x)
    return rule, out[0], out[1]


class Refused(Exception):
    def __init__(self, kind: str, text: str):
        super().__init__(text)
        self.kind, self.text = kind, text


# ---------------------------------------------------------------------------
# The loop
# ---------------------------------------------------------------------------

def play(points: Points, rules: Rules, channel: Channel, answer: Answer, size: int,
         most: int, names: dict[str, str]) -> Run:
    """One run: `size` tickets an ask, `most` notices heard, `names` the queue
    names the model reads."""
    rules = tuple(rules)
    d = points.decide(rules)
    kept: dict[Box, str] = {}
    waiting: list[tuple[int, Box, str]] = []
    asks: list[Ask] = []
    rows: list[tuple[int, Box, str, str]] = []
    served: list[str | None] = []
    after: list[Rules] = []
    heard = 0
    system_text = texts.system(names)

    def fits(dd: Decided, t: Box, q: str) -> bool:
        return queue_at(dd, points.mask(t)) == q

    def row(j: int, t: Box, q: str, why: str) -> None:
        nonlocal rules, d
        rules = (Rule(t, q),) + rules
        d = points.decide(rules)
        kept[t] = q
        rows.append((j, t, q, why))

    def ask() -> None:
        nonlocal rules, d, waiting
        a = Ask(len(asks), list(waiting))
        asks.append(a)
        msgs: list[dict[str, str]] = []
        for round_ in range(plan.ASKS):
            new = [(t, q) for _, t, q in waiting]
            if round_ == 0:
                msgs = texts.messages(system_text, texts.first(
                    rules, d, points.mask, kept.items(), new, names))
            else:
                msgs = msgs + [{"role": "assistant", "content": texts.turn(payload)},
                               {"role": "user", "content": texts.again(
                                   rules, d, points.mask, applied, refused, new, names)}]
            try:
                payload = answer(a.idx, round_, msgs,
                                 State(rules, d, dict(kept), list(new)))
            except Failed:
                a.rounds.append(Round(round_, digest(msgs), True, [], list_sha(rules),
                                      len(waiting)))
                break
            applied, refused, changes = [], [], []
            raw = payload.get("changes") if isinstance(payload, dict) else None
            shown = {texts.identifier(i): i for i in range(len(rules))}
            every = list(kept.items()) + new
            for n, c in enumerate(raw if isinstance(raw, list) else [], 1):
                try:
                    rule, replaces, before = read_change(c, shown, names)
                    trial, moved = placed(rules, shown, rule, replaces, before)
                    e = points.decide(trial)
                    broken = [(t, q) for t, q in every if fits(d, t, q) and not fits(e, t, q)]
                    if broken:
                        t, q = broken[0]
                        raise Refused("breaks", texts.why("breaks", texts.ticket(t), names[q]))
                    if not any(fits(e, t, q) and not fits(d, t, q) for t, q in every):
                        raise Refused("nothing", texts.why("nothing"))
                except Refused as r:
                    refused.append((n, r.text))
                    changes.append(Change(n, False, r.kind, r.text))
                    continue
                rules, d, shown = trial, e, moved
                applied.append(n)
                changes.append(Change(n, True))
            for j, t, q in waiting:
                if fits(d, t, q):
                    kept[t] = q
            waiting = [(j, t, q) for j, t, q in waiting if t not in kept]
            a.rounds.append(Round(round_, digest(msgs), False, changes, list_sha(rules),
                                  len(waiting)))
            if not waiting:
                break
        for j, t, q in waiting:
            row(j, t, q, "ask")
            a.rows += 1
        waiting = []
        after.append(rules)

    for j, t in enumerate(channel.arrivals):
        served.append(queue_at(d, points.mask(t)))
        if not channel.notice(j, served[-1]):
            continue
        if any(t == w for _, w, _ in waiting):
            continue
        if heard == most:
            row(j, t, channel.says[j], "cap")
            continue
        heard += 1
        waiting.append((j, t, channel.says[j]))
        if len(waiting) == size:
            ask()
    if waiting:
        ask()
    return Run(rules, d, kept, asks, rows, heard, served, after)


# ---------------------------------------------------------------------------
# The free repairs, under the model's limit (§9)
# ---------------------------------------------------------------------------

def limited(points: Points, repair: Callable[[Channel], editor.Run], channel: Channel,
            most: int, whole: editor.Run | None = None) -> tuple[Rules, int]:
    """A free repair of `edit/editor.py` under the model's limit: it hears the
    first `most` notices as it always does, and each later notice puts its
    ticket's own row on top, as in the model's runs. `repair(channel)` is
    `editor.run`, `editor.table` or `editor.undo` with the rest bound. Returns
    the last list and how many notices the repair itself heard.

    The repair is deterministic arrival by arrival, so the run over the
    arrivals up to its `most`-th notice is the whole run as it stood then; the
    rows after it are `editor.table` over the rest of the arrivals. `whole`, if
    given, is the repair's run over every arrival."""
    whole = whole or repair(channel)
    if len(whole.steps) <= most:
        return whole.rules, len(whole.steps)
    j = whole.steps[most - 1].arrival + 1
    head = Channel(channel.arrivals[:j], channel.says[:j], channel.reports[:j])
    tail = Channel(channel.arrivals[j:], channel.says[j:], channel.reports[j:])
    return editor.table(points, repair(head).rules, tail).rules, most
