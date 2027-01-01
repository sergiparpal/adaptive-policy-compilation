"""
HOW FAR WHAT THEY TOOK REACHES.
Three readings have asked whoever named a file about a second file (`real_capable/asking.py`,
`unsure.py` and `wording.py`). Two or three such questions a notice beat the free rules, and one
does not. But whoever took a part of a repository could say up to which folder they took it, which
is one reply. So: how often is the right answer a folder, what is that reply worth over whole lists,
and what is left of it where they say it wrong? It decides what a plan would ask. Opened at Sergi's
word on 2027-01-01. Free. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**The lists and the notices** are those readings'. Nothing here asks a model. `raycast/extensions`
is left out for its size, as in the last two.

**The question** is how far up, from the file's own folder to the whole repository, what its owner
has now reaches. The reply is one of those folders, or the file alone. It is read off the list in
force, and it is the widest folder that meets a measure. What people would mean by "it is ours" is
not known, so there are five:
  * `wholly theirs`: every file of the folder is that owner's;
  * `nine in ten theirs`, `mostly theirs` (three in four) and `half theirs`: at least that part;
  * `by a measure of their own`: at each notice another, drawn from half to nearly all.

**The program** gives the owner the folder it is told, and nothing refuses it. It learns from no
list and needs no weights. Where it **looks**, it then asks about one of the files that only the
last step up takes from others, and about a second if the first is not theirs. If neither is, it
comes back a step. Where nobody knows how far, it answers as the free pair does.

**At the notices of the closed session** the folder named is exact if it gives what the line in
force gives that owner, among the files an answer could give. Otherwise it gives too little, too
much, or some of each.

**Over a whole list** the program takes over from the second quarter on and hears of half of the
errors. What counts is the arrivals decided right after the first quarter, over three draws. Beside
the five measures stand, for the one that is mostly theirs, reviewers whose reply is a step short, a
step too far or "I do not know", at one notice in ten and at one in five. There are five of each,
and at each notice they fail together whatever the arm. Those a step off at one in five are also
heard by the program that looks, and about a file they do not err.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. the notices are `asking.json`'s, and the free rule that answers with the widest folder of one
     owner is exact at the same ones;
  2. where nobody ever knows how far, the program decides as many right and hears as many notices as
     that record's free pair, on each list, in each draw the decisions;
  3. the lists and their arrivals are that record's.
It refuses to write if any gate fails, and while `PLAN_REAL_CAPABLE.md` is unsigned. `--dry-run`
runs them, prints only whether each passed, and writes nothing. **It needs the histories and the
answers**, which are not in the repository. The clauses come back from the records alone.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**The development set** is the last two readings' ten lists, with 446 notices. The question, the
program and the clauses were written on them, and the clauses read the other 22.

  At the notices:
  F1. **The right answer is mostly a folder**: some folder above the file, or the file alone, at 2/3
      of the notices or more.
  F2. **One reply finds it more often than three questions about a file do**, where they name the
      widest folder that is mostly theirs.
  F3. **The one that is wholly theirs finds it at 1/10 fewer of the notices**, or beyond.
  Over whole lists, where they name the one that is mostly theirs:
  F4. **It ends above every free rule** on half of the lists or more.
  F5. **It ends above one question about a file**, which costs as many replies, on 2/3 or more.
  F6. **It is less than 1/100 below three of those questions**, on the typical list.
  F7. **It ends level with them or above on half of the lists or more** (the bet).
  F8. **The one that is wholly theirs is worse than one question about a file**, on half of the
      lists or more.
  F9. **What they mean by mostly matters little.** Whoever draws the line anywhere from half to
      nearly all costs less than 1/100 on the typical list.
  F10. **Nor does stopping short now and then.** With one reply in five a step short it still ends
      above every free rule on half of the lists or more.
  F11. **Going too far does.** One in five a step too far costs 1/100 or more, on the typical list.
  F12. **And looking mends it**: the same replies cost less than 1/100 to the program that looks at
      what the last step takes.

**On the development set** all twelve hold:
- F1: 329 of 446. **It turns on one list**: without `root-project/root` it fails;
- F2: 0.628 for 0.545;
- F3: 0.466, and it turns on that same list;
- F4: above on 8 of 10, level on 1, by 0.032 on the typical one;
- F5: above on 8, level on 1, by 0.011;
- F6: 0.001 below;
- F7: above on 4, level on 1 and below on 5, so **exactly at its line**, and it turns on any of
  five;
- F8: below on 6, above on 4;
- F9: 0.002 below;
- F10: above on 8;
- F11: 0.018 below, and below on all ten;
- F12: level on the typical list, above on 4 and below on 3.

**The drafter's account.** People write their lists by folders: of the 427 notices whose file some
line holds, that line is a folder at 312, and the whole repository at 76. So to name the folder is
to say the line, near enough (F1, F2). But a folder seldom belongs to one owner whole. Lists carry
exceptions, and one file of somebody else's is enough to stop a strict reply a step or more short:
of 238 misses of the one that is wholly theirs, 225 give too little (F3, F8). Asked for what is
mostly theirs, they pass over the exceptions and take them from others. That costs little in a
folder, and it is where the line is the whole repository that it gives too much (61 of 118). A reply
a step short leaves files for a later notice, and a step too far hands over somebody else's folder,
which nobody complains of until those files are touched (F10, F11). Two files of the last step tell
the one from the other (F12).
- **Trusted most**: F11, F9 and F4.
- **Trusted least**: F7, then F1, whose line is near, and F5.
- **F7 is the bet**: it says whether a plan can ask once and not three times.

**What it would not say, holding whole.** That anybody would name that folder. The reply is read off
the list, which whoever answers may not have in mind, and how often they stop short, go too far or
do not know is made up. Nor what to ask in so many words, or what to do where nobody owns the file.

**What the drafter had seen.** The last three records whole, so how every free rule and one, two and
three questions come out on the 22 lists. That bears on four clauses:
- F1: at 319 of those 1,194 notices no single pattern says the right answer, and a folder is one. So
  it cannot pass 0.733, and on the development set nearly every answer that there is was a folder;
- F2: three questions are exact at 0.556 of them;
- F5 and F6: on the typical list three are 0.010 above one;
- F7: a program that never errs ends above three questions on 15 of the 22 and below on 5.
Of no held-out list had it seen what a folder named gives. On the development set it had tried other
measures, from two in three to nineteen in twenty, a folder two steps too far, the whole repository
now and then, the list as it stood when the year began, a check that refuses the folder, and one or
two questions about files anywhere after it. Three in four was kept as the plainest of those that
came out alike. Two in three came out a hair above it.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN**: written after the verdicts of both plans and the last readings', by someone who knew
them. No signed row moves, and nothing here is a calibration event.

Usage:  python3 -m real_capable.reach --dry-run          # the gates; writes nothing
        python3 -m real_capable.reach --development      # the clauses on the ten lists
        PYTHONHASHSEED=0 python3 -m real_capable.reach
"""

from __future__ import annotations

import argparse
import json
import multiprocessing
import random
import sys
from collections import Counter
from fractions import Fraction as F
from statistics import median
from typing import Any, Iterable, Iterator, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift.early import plain
from real_drift.play import Field, each, folders
from real_model import believe, loop, material, run
from real_model import gates as om_gates
from real_model import plan as OM

from . import asking, plan, questions, score, unsure
from .asking import ASKS, DRAWS, LINE, MOST, PAIR, ge, share
from .unsure import Played
from .wording import Owned

RECORD = plan.OUT / "reach.json"
WORKERS = 8
SEED = "real-capable/reach/{case}/{draw}/{reviewer}/{arrival}/{what}"

# How much of a folder has to be theirs for them to name it.
WHOLLY, NINE, MOSTLY, HALF = F(1), F(9, 10), F(3, 4), F(1, 2)
MEASURES = {WHOLLY: "wholly theirs", NINE: "nine in ten theirs", MOSTLY: "mostly theirs",
            HALF: "half theirs", None: "by a measure of their own"}
FIXED = tuple(m for m in MEASURES if m is not None)

# What goes wrong with the reply.
RIGHT, SHORT, FAR, SILENT = "", "a step short", "a step too far", "does not know"


class Arm(NamedTuple):
    """What a folder has to be to be named, how the reply fails and how often, and whether the
    program then asks about the files that the last step takes."""
    measure: F | None = MOSTLY
    fails: str = RIGHT
    rate: F = F(0)
    looks: bool = False

    @property
    def name(self) -> str:
        return ", ".join([MEASURES[self.measure]]
                         + [f"{self.fails} at {self.rate}"] * bool(self.fails)
                         + ["and it looks"] * self.looks)

    @property
    def by_chance(self) -> bool:
        return self.measure is None or 0 < self.rate < 1


TENTH, FIFTH, POINT = F(1, 10), F(1, 5), F(1, 100)
NEVER_KNOWS = Arm(MOSTLY, SILENT, F(1))                # it then answers as the free pair does
ARMS = (*(Arm(m) for m in MEASURES),
        *(Arm(MOSTLY, how, rate) for how in (SHORT, FAR, SILENT) for rate in (TENTH, FIFTH)),
        Arm(looks=True), *(Arm(MOSTLY, how, FIFTH, True) for how in (SHORT, FAR)), NEVER_KNOWS)
NAMES = tuple(a.name for a in ARMS)


# ---------------------------------------------------------------------------
# What is asked of whoever named the file
# ---------------------------------------------------------------------------

def steps(path: str) -> list[str | None]:
    """What can be named of a file, from the file alone up to the whole repository."""
    return [None, *folders(path)]


def holds(field: Field, k: int, step: str | None) -> int:
    return 1 << k if step is None else field.beneath(step)


class Reviewer:
    """Whoever named the file. The list in force is read here, and what leaves is how many steps
    up the folder is that they name, or that they do not know; and of a file, a yes or a no."""

    def __init__(self, field: Field, channel: material.Channel, lists: Owned, arm: Arm = Arm(),
                 case: str = "", draw: int = 0, reviewer: int = 0):
        self.field, self.in_force, self.lists, self.arm = field, channel.in_force, lists, arm
        self.seed = {"case": case, "draw": draw, "reviewer": reviewer}
        self.times = self.silent = self.wrong = 0

    def drawn(self, j: int, what: str) -> random.Random:
        """The same at a notice whatever the arm, so that two of them fail together."""
        return random.Random(SEED.format(arrival=j, what=what, **self.seed))

    def theirs(self, n: loop.Notice) -> int:
        return self.lists.held(self.in_force[n.j].version, n.owner)

    def widest(self, n: loop.Notice, measure: F) -> int:
        """Up to the widest folder of whose files at least that part is theirs."""
        theirs, known, got = self.theirs(n), self.field.known[n.j], 0
        for i, step in enumerate(steps(self.field.paths[n.k])[1:], 1):
            some = self.field.beneath(step) & known
            if (some & theirs).bit_count() >= measure * some.bit_count():
                got = i
        return got

    def how_far(self, n: loop.Notice) -> int | None:
        self.times += 1
        arm = self.arm
        measure = arm.measure if arm.measure is not None \
            else HALF + F(self.drawn(n.j, "measure").randrange(50), 100)
        fails = self.drawn(n.j, "fails").random() < arm.rate
        if fails and arm.fails == SILENT:
            self.silent += 1
            return None
        true = self.widest(n, measure)
        said = true + {SHORT: -1, FAR: 1}.get(arm.fails, 0) * fails
        said = min(max(said, 0), len(steps(self.field.paths[n.k])) - 1)
        self.wrong += said != true
        return said

    def is_theirs(self, n: loop.Notice, k: int) -> bool:
        self.times += 1
        return bool(self.theirs(n) >> k & 1)


class Named:
    """The program: it gives the owner the folder that it was told. If it looks, it first asks
    about a file or two that only the last step takes from others, and comes back a step where
    each is a no. If nobody knows, it answers as the free pair does."""

    def __init__(self, reviewer: Reviewer, looks: bool):
        self.reviewer, self.looks = reviewer, looks
        self.write = asking.unchecked(self.answer)
        self.said = 0

    def answer(self, arm: loop.Taken, step: loop.Step) -> loop.Answers:
        field, n = arm.field, step.n
        some = steps(field.paths[n.k])
        if self.looks and self.said:
            last = holds(field, n.k, some[self.said]) & ~holds(field, n.k, some[self.said - 1])
            files = list(each(last & step.free))
            files = self.reviewer.drawn(n.j, "looks").sample(files, min(2, len(files)))
            if files and not any(self.reviewer.is_theirs(n, k) for k in files):
                self.said -= 1
        folder = some[self.said]
        yield ["/" + field.paths[n.k] if folder is None else om_gates.written(folder)]

    def __call__(self, arm: loop.Taken, step: loop.Step) -> loop.Answers:
        said = self.reviewer.how_far(step.n)
        if said is None:
            vars(arm).pop("weigh", None)                 # the pair has the check it always had
            return believe.PAIRS[believe.PAIR](arm, step)
        self.said = said
        return self.write(arm, step)


# ---------------------------------------------------------------------------
# A notice of the closed session
# ---------------------------------------------------------------------------

EXACT, LESS, MORE, ACROSS = "exact", "too little", "too much", "across"
MISSES = (EXACT, LESS, MORE, ACROSS)
NONE, FILE, FOLDER, ALL, OTHER = "none", "the file", "a folder", "everything", "other"


class Row(NamedTuple):
    arrival: int
    line: str                          # what the line that decides the file holds
    there: bool                        # some folder above it, or the file, is the right answer
    widest: bool                       # the free rule is exact
    told: tuple[str, ...]              # of each fixed measure, what the folder named gives


def missed(mask: int, want: int) -> str:
    return EXACT if mask == want else LESS if not mask & ~want else MORE if not want & ~mask \
        else ACROSS


def line_of(h: Any, n: loop.Notice) -> str:
    a = h.channel.in_force[n.j]
    if a.line < 0:
        return NONE
    field = h.force.field
    some = field.holds(h.year.versions[a.version][a.line].pattern)
    by = {holds(field, n.k, x): ALL if x == "" else FILE if x is None else FOLDER
          for x in steps(field.paths[n.k])}
    return ALL if some == field.all else by.get(some, OTHER)


def at_the_notices(case: str) -> list[Row]:
    """The closed session's run again, and what each measure would have named there."""
    h = score.held(case)
    reviewer = Reviewer(h.field, h.channel, Owned(h.force.field))
    watched = believe.Watched(h.force, h.channel, believe.given(
        run.kept_rows(questions.job_of(case).answers)))
    out: list[Row] = []

    def who(arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
        said, n = watched(arm, step), step.n
        want, me = watched.before[-1][0], 1 << n.k
        gives = [holds(arm.field, n.k, x) & step.free | me for x in steps(arm.field.paths[n.k])]
        out.append(Row(n.j, line_of(h, n), want in gives,
                       believe.answers(arm, step)[believe.WIDEST] == want,
                       tuple(missed(gives[reviewer.widest(n, m)], want) for m in FIXED)))
        return said
    loop.play(h.field, h.channel, who)
    return out


# ---------------------------------------------------------------------------
# A list
# ---------------------------------------------------------------------------

class List(NamedTuple):
    """The first four are `unsure.List`'s, and its counts read them."""
    case: str
    after: int                         # arrivals after the first quarter
    played: dict[str, Played]
    closed: dict[str, list[asking.Played]]
    rows: list[Row]
    asked: list[asking.Row]            # the same notices, in the first record


Job = tuple[str, int | None]           # a list, and a draw or None for its notices
Done = tuple[str, int | None, int, Any]


def one(job: Job) -> Done:
    """A list's notices, or every arm over it in one draw."""
    case, draw = job
    h = score.held(case)
    n = len(h.channel.files)
    quarter = material.in_the_quarter(n)
    if draw is None:
        return case, None, n - quarter, at_the_notices(case)
    out: dict[str, list[tuple[int, ...]]] = {}
    lists = Owned(h.force.field)
    for arm in ARMS:
        out[arm.name] = []
        for reviewer in range(unsure.REVIEWERS if arm.by_chance else 1):
            who = Reviewer(h.field, h.channel, lists, arm, case, draw, reviewer)
            heard = asking.Heard(h.year, draw)
            bits = heard.agreed(loop.play(h.field, heard, Named(who, arm.looks),
                                          OM.NOTICES).gave)
            right = format(int(bits, 16), f"0{n}b")[quarter:].count("1")
            out[arm.name].append((right, heard.times, who.times, who.silent, who.wrong))
    return case, draw, n - quarter, out


def gathered(done: Iterable[Done], closed: dict[str, asking.List]) -> tuple[list[List], list[str]]:
    """The lists in the closed record's order, and those whose arrivals are not as many."""
    by: dict[str, dict[int | None, Any]] = {}
    after: dict[str, set[int]] = {}
    for case, draw, left, out in done:
        by.setdefault(case, {})[draw] = out
        after.setdefault(case, set()).add(left)
    lists = []
    for case in [c for c in closed if c in by]:
        played = {}
        for name in NAMES:
            some = [by[case][d][name] for d in DRAWS]
            every_ = [x for row in some for x in row]
            played[name] = Played(tuple(tuple(x[0] for x in row) for row in some),
                                  *(sum(x[i] for x in every_) for i in range(1, 5)))
        x = closed[case]
        lists.append(List(case, x.after, played, x.played, by[case][None], x.rows))
    return lists, [x.case for x in lists if after[x.case] != {x.after}]


# ---------------------------------------------------------------------------
# What is counted
# ---------------------------------------------------------------------------

over, sides, typical = unsure.over, unsure.sides, unsure.typical


def every(lists: Sequence[List]) -> list[Row]:
    return [r for x in lists for r in x.rows]


def named(rows: Sequence[Row], measure: F) -> Counter[str]:
    """What the folder named by a measure gives, at some notices."""
    return Counter(r.told[FIXED.index(measure)] for r in rows)


def exact(rows: Sequence[Row], measure: F) -> F | None:
    return share(named(rows, measure)[EXACT], len(rows))


def of(measure: F | None = MOSTLY, fails: str = RIGHT, rate: F = F(0), looks: bool = False) -> str:
    return Arm(measure, fails, rate, looks).name


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

TWO_THIRDS = F(2, 3)


def more(a: F | None, b: F | None) -> F | None:
    return None if a is None or b is None else a - b


def clauses(lists: Sequence[List]) -> list[dict[str, Any]]:
    rows = every(lists)
    there = share(sum(r.there for r in rows), len(rows))
    three = share(sum(r.chosen[MOST] for x in lists for r in x.asked), len(DRAWS) * len(rows))
    most, whole = exact(rows, MOSTLY), exact(rows, WHOLLY)
    beside = {k: {"over": typical(lists, a, b), "lists": sides(lists, a, b)} for k, a, b in (
        ("free", of(), None), ("one", of(), ASKS[0]), ("three", of(), ASKS[-1]),
        ("whole", of(WHOLLY), ASKS[0]), ("own", of(None), of()),
        ("short", of(MOSTLY, SHORT, FIFTH), None), ("far", of(MOSTLY, FAR, FIFTH), of()),
        ("looks", of(MOSTLY, FAR, FIFTH, True), of()))}
    part = lambda k, *names: unsure.part_of(beside[k]["lists"], *names)      # noqa: E731
    return [
        {"clause": "F1", "what": "the right answer is a folder above the file, or the file, at "
         "two notices in three", "notices": len(rows), "there": there,
         "holds": ge(there, TWO_THIRDS)},
        {"clause": "F2", "what": "the widest folder that is mostly theirs is exactly right at "
         "more notices than three questions about a file leave so", "notices": len(rows),
         "mostly": most, "after three": three, "holds": bool(rows) and most > three},
        {"clause": "F3", "what": "the widest that is wholly theirs, at a tenth fewer",
         "notices": len(rows), "wholly": whole, "holds": ge(more(most, whole), TENTH)},
        {"clause": "F4", "what": "over whole lists, the one that is mostly theirs ends above "
         "every free rule on half of them", **beside["free"],
         "holds": ge(part("free", "above"), HALF)},
        {"clause": "F5", "what": "and above a question about a file, for as many replies, on two "
         "in three", **beside["one"], "holds": ge(part("one", "above"), TWO_THIRDS)},
        {"clause": "F6", "what": "it is not a hundredth below three questions about a file, on "
         "the typical list", **beside["three"],
         "holds": beside["three"]["over"] is not None and beside["three"]["over"] > -POINT},
        {"clause": "F7", "what": "and it ends level with them or above on half of the lists (the "
         "bet)", "lists": beside["three"]["lists"],
         "holds": ge(part("three", "above", "level"), HALF)},
        {"clause": "F8", "what": "the one that is wholly theirs ends below a question about a "
         "file on half of the lists", **beside["whole"],
         "holds": ge(part("whole", "below"), HALF)},
        {"clause": "F9", "what": "whoever means by mostly anything from half to all costs less "
         "than a hundredth, on the typical list", **beside["own"],
         "holds": beside["own"]["over"] is not None and beside["own"]["over"] > -POINT},
        {"clause": "F10", "what": "with one reply in five a step short, it still ends above every "
         "free rule on half of the lists", **beside["short"],
         "holds": ge(part("short", "above"), HALF)},
        {"clause": "F11", "what": "one in five a step too far costs a hundredth or more, on the "
         "typical list", **beside["far"],
         "holds": beside["far"]["over"] is not None and beside["far"]["over"] <= -POINT},
        {"clause": "F12", "what": "and less than a hundredth where the program looks at what the "
         "last step takes", **beside["looks"],
         "holds": beside["looks"]["over"] is not None and beside["looks"]["over"] > -POINT}]


def turning(lists: Sequence[List]) -> dict[str, list[str]]:
    """Of each clause, the lists without any one of which it would come out otherwise."""
    held = {c["clause"]: c["holds"] for c in clauses(lists)}
    out: dict[str, list[str]] = {name: [] for name in held}
    for x in lists:
        for c in clauses([y for y in lists if y is not x]):
            if c["holds"] != held[c["clause"]]:
                out[c["clause"]].append(x.case)
    return out


# ---------------------------------------------------------------------------
# The readings that no clause reads
# ---------------------------------------------------------------------------

def group(rows: Sequence[Row], asked: Sequence[asking.Row]) -> dict[str, Any]:
    return {"notices": len(rows), "there": sum(r.there for r in rows),
            "widest": sum(r.widest for r in rows),
            "asked": [sum(a.chosen[q] for a in asked) for q in range(MOST + 1)],
            **{MEASURES[m]: {k: named(rows, m)[k] for k in MISSES} for m in FIXED}}


def tables(lists: Sequence[List]) -> dict[str, Any]:
    both = [(r, a) for x in lists for r, a in zip(x.rows, x.asked, strict=True)]

    def arm(name: str) -> dict[str, Any]:
        some = [x.played[name] for x in lists]
        return {"right": median(unsure.right(x, name) for x in lists),
                "over_line": typical(lists, name, LINE), "over_best_free": typical(lists, name),
                "beside_best_free": sides(lists, name),
                **{f"{k}_{key}": f(lists, name, b) for key, b in (
                    ("one", ASKS[0]), ("three", ASKS[-1]), ("told_all", asking.ALL_PAIR),
                    ("never_errs", asking.NEVER_FREE), ("mostly", of()))
                   for k, f in (("over", typical), ("beside", sides))},
                "runs_a_list": sum(len(row) for row in some[0].right),
                **{k: sum(getattr(p, k) for p in some)
                   for k in ("notices", "questions", "silent", "wrong")}}
    return {
        "all": group(every(lists), [a for _, a in both]),
        "by_line": {k: group(*zip(*part)) for k in (NONE, FILE, FOLDER, ALL, OTHER)
                    if (part := [(r, a) for r, a in both if r.line == k])},
        "arms": {name: arm(name) for name in NAMES} if lists else {},
        "by_list": {x.case: {"notices": len(x.rows), "mostly": dict(named(x.rows, MOSTLY)),
                             "over_best_free": over(x, of()), "over_one": over(x, of(), ASKS[0]),
                             "over_three": over(x, of(), ASKS[-1])} for x in lists}}


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def checked(lists: Sequence[List], otherwise: Sequence[str], cases: Sequence[str]
            ) -> list[dict[str, Any]]:
    def never(x: List) -> bool:
        pair = x.closed[PAIR]
        return (tuple((p.right,) for p in pair), sum(p.notices for p in pair)) \
            != x.played[NEVER_KNOWS.name][:2]
    some = {
        "the notices are the first record's, and a free rule is exact where it says":
            [x.case for x in lists if [(r.arrival, r.widest) for r in x.rows]
             != [(a.arrival, a.widest) for a in x.asked]],
        "where nobody ever knows how far, it decides and hears as that record's free pair":
            [x.case for x in lists if never(x)],
        "the lists and their arrivals are that record's":
            sorted({x.case for x in lists} ^ {*cases}) + list(otherwise)}
    return [{"gate": k, "what": what, "passes": not part, "lists": len(lists), "part": part}
            for k, (what, part) in enumerate(some.items(), 1)]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def kept_as(x: List) -> dict[str, Any]:
    """A list as numbers: no path, no owner and no pattern."""
    return {"case": x.case, "after": x.after,
            "played": {a: [[list(row) for row in p.right], *p[1:]] for a, p in x.played.items()},
            "notices": [[r.arrival, r.line, int(r.there), int(r.widest), list(r.told)]
                        for r in x.rows]}


def back(x: dict[str, Any], closed: asking.List) -> List:
    return List(x["case"], x["after"],
                {a: Played(tuple(map(tuple, rows)), *counts)
                 for a, (rows, *counts) in x["played"].items()}, closed.played,
                [Row(j, line, bool(there), bool(widest), tuple(told))
                 for j, line, there, widest, told in x["notices"]], closed.rows)


def record_of(gate: dict[str, Any], passed: list[dict[str, Any]], held: Sequence[List],
              development: Sequence[List]) -> dict[str, Any]:
    def said(lists: Sequence[List]) -> dict[str, Any]:
        return {"expectation": plain(clauses(lists)), "turns_without": turning(lists),
                "readings": plain(tables(lists)), "lists": [kept_as(x) for x in lists]}
    return {
        "_env": environment(reviewers=unsure.REVIEWERS, draws=list(DRAWS), window=OM.WINDOW,
                            notices=OM.NOTICES, development=len(development),
                            left_out=list(unsure.TOO_LARGE)),
        "what": "how often a folder is the right answer to a notice, and what it is worth over "
                "whole lists to ask whoever named the file how far up what they took reaches",
        "plan": str(plan.PLAN), "gate": gate,
        "provenance": "POST-RUN: written after the verdicts, by someone who knew them and the "
                      "last three readings' figures on every list. The question, the programs "
                      "and the clauses were written on ten of the lists, and read on the other 22",
        "surface": "the arrivals after the first quarter, and the notices of the closed "
                   "session's own runs",
        "closed": [str(asking.RECORD.relative_to(plan.OUT.parent))],
        "gates": passed, "adjudicates": False, "measures": [MEASURES[m] for m in FIXED],
        "notice": list(Row._fields), "played": list(Played._fields),
        **said(held), "development": said(development)}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="What it is worth to ask how far it reaches "
                                             "(POST-RUN, free).")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--dry-run", action="store_true",
                     help="run the gates, print only whether each passed; writes nothing")
    how.add_argument("--development", action="store_true",
                     help="print the clauses on the ten lists; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"real_capable/reach.py writes {RECORD}")
    if not OM.ANSWERS.exists():
        sys.exit(f"\nREFUSED: the kept answers are not in {OM.ANSWERS}. Nothing was written.\n")
    held, first = unsure.closed_lists()
    closed = first if args.development else held | first
    jobs = [(c, d) for c in sorted(closed, key=lambda c: -material.path_of(c).stat().st_size)
            for d in (None, *DRAWS)]
    with multiprocessing.get_context("spawn").Pool(WORKERS, maxtasksperchild=4) as pool:
        lists, otherwise = gathered(pool.imap_unordered(one, jobs, chunksize=1), closed)
    passed = checked(lists, otherwise, list(closed))
    for g in passed:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in passed):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    development = [x for x in lists if x.case in first]
    if args.development:
        turns = turning(development)
        for c in clauses(development):
            print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}  "
                  f"{json.dumps(plain({k: v for k, v in c.items() if k != 'what'}))}"
                  f"  otherwise without: {turns[c['clause']]}")
        print(json.dumps(plain(tables(development)), indent=1))
        return 0
    out = record_of(gate, passed, [x for x in lists if x.case not in first], development)
    RECORD.write_text(dumps(out) + "\n")
    for c in out["expectation"]:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {RECORD}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
