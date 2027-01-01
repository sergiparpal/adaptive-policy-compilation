"""
THE PROGRAMS, AND WHOEVER REPLIES (`PLAN_REAL_ASKING.md` §3).

Six of the free rules are `real_drift/play.py`'s. Every other program is `climbs` over the
first quarter, and then somebody else in its place: `real_model/loop.py` plays it, called
and not changed. `line`, `widest` and `pair` are `real_model/`'s, and `hears all` is `pair`
over a channel that hears every error. This plan's two are `asks` and `checks`, which is
`pair` over `material.Checked`.

**`asks` is `real_capable/asking.py`'s program with one thing mended.** Several patterns may
give the same files among those known that day, and one of them is written. The closed
program took the one that held fewest files **of the whole year, those to come included**,
which nobody could have counted. Here the files known that day are counted, and then the
order of §3. On the rehearsal's lists no run has another count for it, and `AK-g3` finds the closed
readings' figures with this one.

**Nothing but a notice and a reply brings a program the truth.** `Person` holds the list in
force and gives out a yes, a no or nothing. What is right at a notice is worked out after a
run has ended.
"""

from __future__ import annotations

import random
from collections import Counter
from fractions import Fraction as F
from typing import Any, Callable, Iterator, NamedTuple, Sequence

from real_capable import asking, message, unsure
from real_drift import play as RD
from real_drift.material import bits, heard
from real_model import believe, loop
from real_model import gates as OM_gates

from . import material, plan

# --- who replies ------------------------------------------------------------------------------
NOBODY, KNOWS, FAILS = "nobody", "knows", "fails"
LESS, MORE = "fails 1/20", "fails 1/5"
RATES = {KNOWS: (F(0), F(0)), FAILS: (plan.UNKNOWN, plan.MISTAKEN),
         LESS: (plan.UNKNOWN, plan.LESS_MISTAKEN), MORE: (plan.UNKNOWN, plan.MORE_MISTAKEN)}

# --- the programs -------------------------------------------------------------------------------
CLOSED_FREE = plan.RD.ARMS[:6]         # untouched, table, folder, told, checked and climbs
UNTOUCHED, FOLDER, CLIMBS = CLOSED_FREE[0], CLOSED_FREE[2], CLOSED_FREE[5]
LINE, WIDEST, PAIR = "line", "widest", "pair"
FREE = (*CLOSED_FREE, LINE, WIDEST, PAIR)
ASKS, CHECKS, HEARS_ALL, NEVER = "asks", "checks", "hears all", "never errs"
ONE, TWO, FIFTY = "asks 1", "asks 2", "asks, fifty a reply"
ASKS_HEARS_ALL = "asks, hears all"


class Arm(NamedTuple):
    program: str
    reviewer: str = NOBODY

    @property
    def copies(self) -> int:
        return plan.REVIEWERS if self.reviewer not in (NOBODY, KNOWS) else 1


ROWS = (Arm(ASKS, KNOWS), Arm(CHECKS, KNOWS), Arm(HEARS_ALL), Arm(NEVER),
        Arm(ASKS, FAILS), Arm(CHECKS, FAILS))              # §0's, beside the free rules
READ = (Arm(ONE, KNOWS), Arm(ONE, FAILS), Arm(TWO, KNOWS), Arm(TWO, FAILS),
        Arm(FIFTY, KNOWS), Arm(FIFTY, FAILS), Arm(ASKS_HEARS_ALL, KNOWS),
        *(Arm(a, who) for who in (LESS, MORE) for a in (ASKS, CHECKS)))    # and `AK-g`'s
ARMS = (*map(Arm, FREE), *ROWS, *READ)
TWICE = tuple(Arm(a, who) for a in (ASKS, CHECKS) for who in (KNOWS, FAILS))


# ---------------------------------------------------------------------------
# Who replies
# ---------------------------------------------------------------------------

def lot(case: str, draw: int, copy: int, arrival: int, file: int | str) -> float:
    return random.Random(plan.FAILS_SEED.format(case=case, draw=draw, reviewer=copy,
                                                arrival=arrival, file=file)).random()


class Person:
    """Whoever complained, asked about one more file. They go by the list in force, and may
    not know, or be wrong."""

    def __init__(self, knows: asking.Reviewer, reviewer: str, key: tuple[str, int, int]):
        self.knows, self.key = knows, key
        self.unknown, self.mistaken = RATES[reviewer]
        self.silent = self.wrong = 0
        self.about: list[tuple[int, int]] = []             # the arrival, and the file asked about

    def fate(self, j: int, file: int | str) -> tuple[bool, bool]:
        """Whether they know, and whether they get it wrong."""
        if not self.unknown and not self.mistaken:
            return True, False
        u = lot(*self.key, j, file)
        knows = u >= self.unknown
        errs = knows and u < self.unknown + (1 - self.unknown) * self.mistaken
        self.silent += not knows
        self.wrong += errs
        return knows, errs

    def of(self, n: loop.Notice) -> Callable[[int], bool | None]:
        owned = self.knows.owned(n.j, n.owner)

        def says(k: int) -> bool | None:
            self.about.append((n.j, k))
            knows, errs = self.fate(n.j, k)
            return (bool(owned >> k & 1) != errs) if knows else None
        return says


# ---------------------------------------------------------------------------
# `asks`
# ---------------------------------------------------------------------------

def written(arm: loop.Taken, n: loop.Notice, endings: message.Endings) -> Iterator[tuple[int, str]]:
    """The patterns there are, with what each holds, in §3's order: the file; from its own
    folder up, its ending directly in it, its ending anywhere under it, and the folder; and the
    lines of the list, from the one that decides first. Some do not hold the file."""
    field, path = arm.field, arm.field.paths[n.k]
    ending = message.ending_of(path)
    yield 1 << n.k, "/" + path
    for x in RD.folders(path):
        at = f"/{x}/" if x else "/"
        if ending is not None:
            yield endings.directly(x, ending), f"{at}*{ending}"
            yield endings.under(x, ending), f"{at}**/*{ending}" if x else f"*{ending}"
        yield field.beneath(x), OM_gates.written(x)
    for r, said in zip(arm.rules, arm.text):
        yield r.holds, said


def answers_at(arm: loop.Taken, step: loop.Step, endings: message.Endings) -> dict[int, str]:
    """Each answer there is, the files it would move, with the pattern that says it: of those
    that do, the one that holds fewest of the files known that day, and then the first of
    `written`'s. The narrowest answer comes first."""
    n, me, out = step.n, 1 << step.n.k, {}
    there = arm.field.known[n.j] & ~n.above
    some = [x for x in written(arm, n, endings) if x[0] & me]
    for holds, said in sorted(some, key=lambda x: (x[0] & there).bit_count()):
        out.setdefault(holds & step.free | me, said)
    return dict(sorted(out.items(), key=lambda x: (x[0].bit_count(), x[0])))


class Asked(NamedTuple):
    """What a notice came to, in memory alone."""
    step: loop.Step
    before: int                        # the files of the answer that stood before any question
    after: int                         # and of the one written
    kind: str


KINDS = ("the file alone", "the line that failed", "the widest folder", "its own folder",
         "another")


class Asks:
    """Up to `most` questions at a notice, and the answer that weighs most after them."""

    def __init__(self, opened: material.Opened, draw: int, person: Person,
                 most: int = plan.QUESTIONS, weighs: int = plan.WEIGHS):
        self.opened, self.draw, self.person = opened, draw, person
        self.most, self.weighs = most, weighs
        self.log: list[Asked] = []

    def __call__(self, arm: loop.Taken, step: loop.Step) -> loop.Answers:
        n, me = step.n, 1 << step.n.k
        some, free = answers_at(arm, step, self.opened.endings), believe.answers(arm, step)
        masks = list(some)
        said = unsure.asked(masks, asking.favoured(free), me, self.most, self.person.of(n),
                            asking.seeded(self.opened.case, self.draw, n.j, False), self.weighs)
        mask = masks[said[-1]]
        kind = next((name for name, x in zip(KINDS, (me, free[believe.LINE], free[believe.WIDEST],
                                                     free[believe.OWN])) if x == mask), KINDS[-1])
        self.log.append(Asked(step, masks[said[0]], mask, kind))
        yield [some[mask]]


# ---------------------------------------------------------------------------
# A run
# ---------------------------------------------------------------------------

RUN = ("case", "draw", "program", "reviewer", "copy", "right", "notices", "replies", "silent",
       "wrong", "met", "did")


def met(opened: material.Opened, about: Sequence[tuple[int, int]]) -> str:
    """Which arrivals bring a file that somebody had been asked about before."""
    first: dict[int, int] = {}
    for j, k in about:
        first.setdefault(k, j)
    return bits(first.get(k, j) < j for j, k in enumerate(opened.bits))


def came_to(opened: material.Opened, log: Sequence[Asked]) -> dict[str, int]:
    """The notices by who owns the file, what the answer was, and whether it was the line in
    force's: before any question, and as it was written."""
    did: Counter[str] = Counter()
    for x in log:
        n = x.step.n
        want = (opened.force.region(n.j) | 1 << n.k) & x.step.free
        did["|".join(("somebody" if n.owner else "nobody", x.kind,
                      "01"[x.before == want] + "01"[x.after == want]))] += 1
    return dict(sorted(did.items()))


def channel_of(opened: material.Opened, program: str, draw: int, person: Person) -> material.Heard:
    if program == CHECKS:
        return material.Checked(opened.year, draw, person.fate)
    return material.Heard(opened.year, draw, program in (HEARS_ALL, ASKS_HEARS_ALL))


def who_answers(opened: material.Opened, program: str, draw: int, person: Person
                ) -> Asks | loop.Who:
    """Who stands in `climbs`' place."""
    if program == NEVER:
        return asking.unchecked(OM_gates.program(opened.force, 1, "", random.Random(0)))
    if program in (LINE, WIDEST):
        return loop.the_line if program == LINE else believe.everywhere
    if program in (PAIR, CHECKS, HEARS_ALL):
        return believe.PAIRS[believe.PAIR]
    return Asks(opened, draw, person, {ONE: 1, TWO: 2}.get(program, plan.QUESTIONS),
                plan.CLOSED_WEIGHS if program == FIFTY else plan.WEIGHS)


def let_through(who: Asks | loop.Who) -> loop.Who:
    """Nothing that `asks` writes is refused."""
    return asking.unchecked(who) if isinstance(who, Asks) else who


def closed_rule(opened: material.Opened, arm: str, speaks: Sequence[bool]) -> dict[str, Any]:
    right = RD.play(opened.force.field, arm, speaks).right
    return {"right": bits(right), "replies": 0, "silent": 0, "wrong": 0, "met": "0", "did": {},
            "notices": sum(said and not ok for said, ok in
                           list(zip(speaks, right))[opened.quarter:])}


def run_of(opened: material.Opened, arm: Arm, draw: int, copy: int = 0,
           speaks: Sequence[bool] | None = None) -> dict[str, Any]:
    """One run as the record keeps it. `notices` are the complaints after the first quarter.
    `speaks` takes the place of the channel's draw, on a list made up."""
    said = {"case": opened.case, "draw": draw, "program": arm.program, "reviewer": arm.reviewer,
            "copy": copy}
    if arm.program in CLOSED_FREE:
        got = closed_rule(opened, arm.program,
                          speaks or heard(opened.case, draw, opened.arrivals))
    else:
        person = Person(opened.knows, arm.reviewer if arm.reviewer != NOBODY else KNOWS,
                        (opened.case, draw, copy))
        channel = channel_of(opened, arm.program, draw, person)
        if speaks:
            channel.hear(speaks)
        who = who_answers(opened, arm.program, draw, person)
        right = channel.agreed(loop.play(opened.field, channel, let_through(who),
                                         plan.NO_LIMIT).gave)
        about = person.about
        if isinstance(channel, material.Checked):
            about = [(j, opened.bits[j]) for j in channel.checked]
        got = {"right": right, "notices": channel.times, "replies": len(about),
               "silent": person.silent, "wrong": person.wrong, "met": met(opened, about),
               "did": came_to(opened, who.log) if isinstance(who, Asks) else {}}
    return {k: (said | got)[k] for k in RUN}


def played(opened: material.Opened, arms: Sequence[Arm] = ARMS,
           draws: Sequence[int] = plan.DRAWS) -> list[dict[str, Any]]:
    return [run_of(opened, arm, d, c) for d in draws for arm in arms for c in range(arm.copies)]
