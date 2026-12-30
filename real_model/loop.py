"""
§3 of `PLAN_REAL_MODEL.md`: `climbs` for the first quarter, and then somebody else in
its place. Nothing here has seen the list in force. A right owner reaches the loop
through the channel's notices alone, and whoever answers is handed the arm as it
stands and that notice.

`Taken` is `real_drift/play.py`'s `climbs`, called and not changed, with three things
of this plan's.

**Whoever answers is a generator.** It gives a list of patterns, is told what the check
counted if they are refused, and gives another or ends. `Model` is the one that asks a
model; `the_line` hands over the line that had decided the file. `gates.py` has the
programs of the rehearsal.

**The check** (`weigh`). An answer is refused where it turns more than `plan.ALL`
silent decisions for each notice it puts right, or more than `plan.SINCE` of those that
came after the owner was first named there.

**What an answer cannot do is left to `climbs`**: its own move, on the list as it is.

**A run keeps no path and no owner but in memory.** `Run.as_dict` is numbers.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Callable, Iterator, NamedTuple

from real_drift.lists import Owners
from real_drift.play import Change, Field, Player, Rule, each

from . import plan, texts
from .material import Channel, in_the_quarter, patterns_at_the_start

EMPTY = "..."                          # stands for an answer with nothing in it, as in the loops
START, MOVED = -1, -2                  # who gave a file its owner: the list, or `climbs`' move
READ, UNREAD, FAILED = "read", "unread", "failed"      # what came of a call


class Notice(NamedTuple):
    """The reviewer says that file `k` is `owner`'s, and rule `at` had decided it."""
    j: int
    k: int
    owner: Owners
    at: int                            # as many as the list has, where none decides it
    above: int                         # all that the rules over that one hold


class Seen(NamedTuple):
    """What is remembered of a region, for one owner."""
    marks: list[str]                   # "ok", "named" or "other", the oldest first
    first: int | None                  # the arrival of the first notice for that owner
    named: int
    since: int                         # silent decisions after it, for anybody else


@dataclass
class Try:
    """An answer, and what the check made of it."""
    region: int
    righted: int
    turned: int
    since: int
    taken: bool


@dataclass
class Step:
    """A notice somebody was asked about."""
    n: Notice
    free: int                          # the known files an answer could give to the owner
    whole: int                         # of those, the ones that the deciding line holds
    tries: list[Try] = field(default_factory=list)
    calls: list[str] = field(default_factory=list)     # what came of each, for a model

    @property
    def taken(self) -> bool:
        return bool(self.tries) and self.tries[-1].taken

    def as_dict(self) -> dict[str, Any]:
        return {"arrival": self.n.j, "calls": self.calls, "taken": self.taken,
                "free": self.free.bit_count(),
                "tries": [{"files": (t.region & self.free).bit_count(), "righted": t.righted,
                           "turned": t.turned, "since": t.since, "taken": t.taken}
                          for t in self.tries]}


Answers = Iterator[list[str]]          # a generator: it is sent the `Try` that was refused
Who = Callable[["Taken", Step], Answers]


# ---------------------------------------------------------------------------
# The arm
# ---------------------------------------------------------------------------

class Taken(Player):
    """`climbs`, and from arrival `takes` on whoever `who` is."""

    def __init__(self, over: Field, takes: int, who: Who | None, most: int = plan.NOTICES):
        super().__init__(over, plan.CLIMBS)
        self.takes, self.who, self.most = takes, who, most
        self.text = patterns_at_the_start(over)        # of each rule, beside `rules`
        self.masks = texts.Masks()
        self.past: list[tuple[int, int, Owners, bool]] = []    # arrival, file, owner, noticed
        self.steps: list[Step] = []
        self.moved = 0                                 # notices that `climbs`' move settled
        self.by = [START] * len(over.paths)            # who gave each file its owner

    # --- what it remembers, as a message shows it --------------------------------

    def seen(self, region: int, owner: Owners, j: int) -> Seen:
        some = [x for x in self.past if x[0] > j - plan.WINDOW and region >> x[1] & 1]
        first = next((q for q, _, w, noticed in some if noticed and w == owner), None)
        return Seen(
            ["ok" if not noticed else "named" if w == owner else "other"
             for _, _, w, noticed in some], first,
            sum(noticed and w == owner for _, _, w, noticed in some),
            sum(not noticed and w != owner and first is not None and q > first
                for q, _, w, noticed in some))

    def split(self, region: int) -> dict[Owners, int]:
        """Whose the files of a region are now."""
        return {w: n for w, m in self.of.items() if (n := (region & m).bit_count())}

    def lately(self, region: int) -> dict[Owners, int]:
        """Of whom they were when somebody touched one and nobody complained."""
        return {w: n for w in list(self.log.silent) if (n := self.log.times(w, region)) > 0}

    def told(self, region: int) -> dict[Owners, int]:
        return {w: n for w, m in self.log.noticed.items() if (n := (region & m).bit_count())}

    def decides(self, known: int) -> list[int]:
        """Of each rule, the files it decides."""
        out, taken = [], 0
        for r in self.rules:
            out.append(r.holds & known & ~taken)
            taken |= r.holds
        return out

    # --- a notice ------------------------------------------------------------------

    def silence(self, j: int, k: int) -> None:
        self.past.append((j, k, self.owner[k], False))
        super().silence(j, k)

    def masked(self, n: Notice, patterns: list[str]) -> tuple[list[str], list[int]]:
        """What an answer writes: its patterns, and the file's own if none holds it."""
        masks = [self.field.holds(p) for p in patterns]
        if not any(m >> n.k & 1 for m in masks):
            return [*patterns, "/" + self.field.paths[n.k]], [*masks, 1 << n.k]
        return patterns, masks

    def weigh(self, n: Notice, masks: list[int]) -> Try:
        region = 0
        for m in masks:
            region |= m
        region &= ~n.above
        righted, turned = self.righted(region, n.owner), self.turned(region, n.owner)
        since = self.seen(region, n.owner, n.j).since
        return Try(region, righted, turned, since,
                   turned <= plan.ALL * righted and since <= plan.SINCE * righted)

    def write(self, n: Notice, patterns: list[str], masks: list[int], by: int) -> None:
        region = 0
        for m in masks:
            region |= m
        region &= ~n.above
        self.rules[n.at:n.at] = [Rule(m, n.owner, "") for m in masks]
        self.text[n.at:n.at] = patterns
        for who in list(self.of):
            self.of[who] &= ~region
        self.of[n.owner] |= region
        for k in each(region):
            self.owner[k], self.by[k] = n.owner, by

    def climb(self, n: Notice) -> None:
        c: Change = self.chosen(n.j, n.k, n.owner, n.above)
        said = "/" + c.folder if c.kind == "file" else f"/{c.folder}/" if c.folder else "*"
        self.moved += 1
        self.write(n, [said], [c.holds], MOVED)

    def asked(self, n: Notice) -> bool:
        """Whether whoever answers settled it."""
        known = self.field.known[n.j]
        free = known & ~n.above & ~self.of[n.owner]
        step = Step(n, free, self.rules[n.at].holds & free if n.at < len(self.rules) else 0)
        self.steps.append(step)
        who = self.who(self, step)
        patterns = next(who, None)
        while patterns is not None:
            said, masks = self.masked(n, patterns)
            got = self.weigh(n, masks)
            step.tries.append(got)
            if got.taken:
                who.close()
                self.write(n, said, masks, len(self.steps) - 1)
                return True
            try:
                patterns = who.send(got)
            except StopIteration:
                break
        return False

    def hear(self, j: int, k: int, owner: Owners) -> None:
        self.past.append((j, k, owner, True))
        self.log.notice(j, k, owner)
        at = above = 0
        for r in self.rules:
            if r.holds >> k & 1:
                break
            above |= r.holds
            at += 1
        n = Notice(j, k, owner, at, above)
        mine = self.who is not None and j >= self.takes and len(self.steps) < self.most
        if not (mine and self.asked(n)):
            self.climb(n)


# ---------------------------------------------------------------------------
# Who answers
# ---------------------------------------------------------------------------

def the_line(arm: Taken, step: Step) -> Answers:
    """`line`: all that the line which had decided the file matches."""
    if step.n.at < len(arm.rules):
        yield [arm.text[step.n.at]]


# A call: the arrival, how many came before it there, and the messages. The text that came
# back, or None where every attempt failed.
Call = Callable[[int, int, list[dict[str, str]]], "str | None"]


class Model:
    """`model`: a message, and what is asked again of an answer that is refused or that
    cannot be read. The second is asked once a notice, and is not the second try."""

    def __init__(self, call: Call):
        self.call = call

    def __call__(self, arm: Taken, step: Step) -> Answers:
        messages = [{"role": "system", "content": texts.SYSTEM},
                    {"role": "user", "content": texts.message(arm, step.n)}]
        tries, spare = 0, True
        while tries < plan.ASKS:
            text = self.call(step.n.j, len(step.calls), messages)
            patterns = texts.read(text)
            step.calls.append(FAILED if text is None else UNREAD if patterns is None else READ)
            if text is None:
                return
            if patterns is not None:
                tries += 1
                got: Try = yield patterns
                said = texts.refused(got.righted, got.turned, got.since)
            elif spare:
                spare, said = False, texts.UNREAD
            else:
                return
            messages = [*messages, {"role": "assistant", "content": text or EMPTY},
                        {"role": "user", "content": said}]


# ---------------------------------------------------------------------------
# A run
# ---------------------------------------------------------------------------

@dataclass
class Run:
    gave: list[Owners]                 # what the arm said at each arrival it reached
    by: list[int]                      # and who had given that file its owner: a step, or none
    steps: list[Step]
    moved: int
    rules: int
    masks: texts.Masks

    def as_dict(self) -> dict[str, Any]:
        return {"reached": len(self.gave), "rules": self.rules, "moved": self.moved,
                "steps": [s.as_dict() for s in self.steps],
                "ended": dict(Counter("taken" if s.taken else "moved" for s in self.steps))}


def play(over: Field, channel: Channel, who: Who | None, most: int = plan.NOTICES,
         stop: bool = False, takes: int | None = None) -> Run:
    """A year, one arrival at a time: decided, then noticed or not. `over` needs no list but
    the first (`material.blind`). With `stop` it ends at the last notice anybody is asked
    about, as the smoke run does. `who` takes over after the first quarter unless told
    otherwise."""
    arm = Taken(over, in_the_quarter(len(channel.files)) if takes is None else takes, who, most)
    gave: list[Owners] = []
    by: list[int] = []
    for j, path in enumerate(channel.files):
        if stop and len(arm.steps) == most:
            break
        arm.forget(j)
        k = over.bit[path]
        gave.append(arm.owner[k])
        by.append(arm.by[k])
        owner = channel.notice(j, arm.owner[k])
        if owner is None:
            arm.silence(j, k)
        else:
            arm.hear(j, k, owner)
    return Run(gave, by, arm.steps, arm.moved, len(arm.rules), arm.masks)
