"""
WHAT IS LEFT OF IT WHERE THE REVIEWER DOES NOT KNOW, OR ERRS.
The last reading (`real_capable/asking.py`) found that two or three questions more to whoever named
a file earn much, when they always know whose another file is and never err. So: how often may they
not know, or get it wrong, before asking stops paying? Opened at Sergi's word on 2027-01-01. Free.
POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**The lists** are the last reading's, over the same three draws of which errors are heard. Nothing
here asks a model. `raycast/extensions`, one of its development lists, is left out for its size: a
play of it takes some twenty seconds, and there would be more than a hundred a draw.

**What may be wrong is the reply about the second file, and nothing else.** Who the first file
belongs to is always told right, here as there, and to the free rules too.

**The program** is the last reading's, with three questions a notice at most and nothing it writes
refused. A question left unanswered counts as put. The file it asks about does not depend on who is
asked. Beside it stands one that is **wary**: what a reply contradicts weighs nine times less and
not fifty, which is what a reply is worth from somebody who errs one time in ten.

**The reviewers**, each a rate of files:
  * `does not know`, and says so;
  * `errs`: the reply is the other one;
  * `says yes` and `says no`: wrong, and only to that side;
  * `errs at the whole notice`: every reply of a notice is wrong, or none;
  * `recalls the first list`: replies by the list as it stood when the year began;
  * `knows up to n`: of no file beyond n folders above the named file's own.
Where chance has a part there are five reviewers a list and a draw, seeded, and a list is read by
their mean. Who errs at one file in twenty errs there at one in ten.

**What counts** is the last reading's: the arrivals decided right after the first quarter. What it
stands beside is in that reading's record and is not played again: the eight free rules, and the
line and the pair told of every error.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. asked of a reviewer who knows, the program decides as many right, hears as many notices and
     puts as many questions as that record says, on each list, in each draw the decisions;
  2. the lists and their arrivals are that record's.
It refuses to write if any gate fails, and while `PLAN_REAL_CAPABLE.md` is unsigned. `--dry-run`
runs them, prints only whether each passed, and writes nothing. **It needs the histories**, which
are not in the repository. The clauses come back from the two records alone.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**The development set** is ten of the last reading's eleven lists. The reviewers, the wary program
and the clauses were written on them, and the clauses read the other 22.

  R1. **Not knowing costs little.** Where the reviewer does not know half of the files, three
      questions a notice still end above every free rule on half of the lists or more.
  R2. **A wrong reply costs more than none.** At one file in five it ends 1/100 lower or more, on
      the typical list.
  R3. **One wrong reply in ten takes the lead away** from the last reading's program: it ends
      above every free rule on fewer than half of the lists.
  R4. **The wary program keeps it** there, on half of the lists or more (the bet).
  R5. **At one in five it does not** keep it either.
  R6. **Being wary costs little where nobody errs**: less than 1/100 on the typical list.
  R7. **A wrong yes costs more than a wrong no.** At one file in five, 1/100 more or beyond, on the
      typical list.
  R8. **It could still be left alone.** With one wrong reply in ten the wary program is not below
      `climbs` on 9/10 of the lists.
  R9. **Whoever has not heard of the changes is worse than nobody.** By the list the year began
      with, it ends below the line on half of the lists or more.
  R10. **To know only the named file's own folder is not enough**: less than 1/100 over the line
      on the typical list.
  R11. **Up to the folder above it is**: 1/100 over the line or more.

**On the development set** all eleven hold, and none turns on a list:
- R1: above on 7 of 10;
- R2: 0.028 lower, and lower on the ten;
- R3: above on 4;
- R4: above on 6, and 0.015 over the best free rule on the typical list. Where nobody errs, 0.022;
- R5: above on 4;
- R6: 0.001 lower;
- R7: 0.015 more, and more on 9 of 10;
- R8: on the ten;
- R9: below on 8, by 0.085 on the typical one;
- R10: 0.001 over the line. R11: 0.042.

**The drafter's account.** A question nobody answers leaves the program where it was, with two more
to put and the free rules' answer standing (R1). A wrong one often ends the questions: what it
contradicts weighs fifty times less, one answer is left with nine tenths of the weight, and nothing
more is asked (R3). At nine times less the program asks on and the next reply can mend it, and
several free rules that agree stand against a single one (R4). It costs little where there is
nothing to mend (R6). At one in five half of the notices would have a wrong reply among three, and
being wary does not reach that far (R5). A wrong yes writes a wide answer, which takes files from
others, and each of those has to be reported back. A wrong no writes a narrow one, which leaves for
later what a free rule would have left too (R7). The file that parts the answers best lies where
they differ, which is where the owner has just changed: who recalls an old list errs there and not
at random (R9), and it is seldom in the named file's own folder (R10).
- **Trusted most**: R2, R6 and R9.
- **Trusted least**: R4 and R3, which read the two programs on either side of one line.
- **R4 is the bet**: it says what a plan could ask of a reviewer, and that it has to doubt them.

**What it would not say, holding whole.** How often anybody errs or does not know: every rate
here is made up. What becomes of it where the first reply of all, who owns the named file, is
wrong as well. Or that nine is the number: it is right for one rate, and nobody knows theirs.

**What the drafter had seen.** The whole last record, so the 22 lists as a reviewer who knows
leaves them: above the best free rule on 16, level on one, 0.012 over it on the typical list, and
by less than 0.01 on three of the 16. Being wrong one time in ten cost the wary program some 0.008
on the typical development list and the other 0.03. Of the 16 some twelve or thirteen should be
left to the first, where R4 needs 11, and seven to ten to the second, where R3 needs ten or fewer.
Of no held-out list had it seen what a reviewer who errs does. Some fifteen programs were tried on
the ten lists: how far a contradicted answer falls, how many questions, whether to ask of another
file where one was not known, and with the closed plan's check.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN**: written after the verdicts of both plans and the last reading's, by someone who knew
them. No signed row moves, and nothing here is a calibration event.

Usage:  python3 -m real_capable.unsure --dry-run           # the gates; writes nothing
        python3 -m real_capable.unsure --development       # the clauses on the ten lists
        PYTHONHASHSEED=0 python3 -m real_capable.unsure    # a minute or two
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
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift.early import plain
from real_drift.play import Field, folders
from real_model import believe, loop, material
from real_model import plan as OM

from . import asking, message, plan, score
from .asking import ALL_LINE, ALL_PAIR, DRAWS, FREE, LINE, MOST, SURE, UNLIKELY, ge, share

RECORD = plan.OUT / "unsure.json"
WORKERS = 8
PARTS = 6                              # the arms over a list, in a draw, by so many processes
REVIEWERS = 5                          # drawn a list and a draw, where chance has a part
TOO_LARGE = ("raycast/extensions",)   # a development list, slower than all the others
WARY = 9                               # what a reply is worth of one who errs one time in ten
SEED = "real-capable/unsure/{case}/{draw}/{reviewer}/{arrival}/{file}"

# What a reviewer says of a second file, at the files they do not know or get wrong.
KNOWS, SILENT, WRONG = "knows", "does not know", "errs"
YES, NO = "says yes", "says no"        # wrong, and only to that side
TOGETHER = "errs at the whole notice"  # every reply of a notice wrong, or none
RECALLS = "recalls the first list"     # replies by the list as it stood when the year began
NEAR = "knows up to"                   # and nothing beyond that many folders above the file's own

TRUSTING, TAKES_CARE = "", ", wary"    # the last reading's program, and one that trusts less
BEHIND = ", wary, behind the check"


class Arm(NamedTuple):
    """A reviewer, and the program that asks them."""
    shape: str
    rate: F = F(0)                     # of the files, or how many folders up for `NEAR`
    program: str = TRUSTING

    @property
    def name(self) -> str:
        return self.shape + (f" {self.rate}" if self.rate or self.shape == NEAR else "") \
            + self.program

    @property
    def by_chance(self) -> bool:
        return 0 < self.rate < 1 and self.shape != NEAR


ARMS = (
    Arm(KNOWS), Arm(KNOWS, program=TAKES_CARE),
    *(Arm(SILENT, r) for r in (F(1, 5), F(1, 2), F(7, 10), F(9, 10))),
    *(Arm(WRONG, r, p) for p in (TRUSTING, TAKES_CARE)
      for r in (F(1, 20), F(1, 10), F(1, 5), F(3, 10))),
    *(Arm(WRONG, r, BEHIND) for r in (F(1, 10), F(1, 5))),
    *(Arm(s, r) for s in (YES, NO) for r in (F(1, 10), F(1, 5), F(3, 10))),
    *(Arm(TOGETHER, F(1, 10), p) for p in (TRUSTING, TAKES_CARE)),
    Arm(RECALLS, F(1, 5)), Arm(RECALLS, F(1)),
    *(Arm(NEAR, F(up)) for up in (0, 1, 2)))
NAMES = tuple(a.name for a in ARMS)


# ---------------------------------------------------------------------------
# Who replies
# ---------------------------------------------------------------------------

def by_lot(case: str, draw: int, reviewer: int, arrival: int, file: int | str) -> float:
    """Below the rate, the reviewer does not know that file or gets it wrong. It is one number
    for every shape and every rate: who errs at one in twenty errs there at one in ten."""
    return random.Random(SEED.format(case=case, draw=draw, reviewer=reviewer, arrival=arrival,
                                     file=file)).random()


def first_owned(field: Field, owner: Any) -> int:
    """The files of an owner, or of nobody, in the list the year began with."""
    lines = field.year.versions[0]
    files = 0
    for i in [i for i, x in enumerate(lines) if x.owners == owner] + [-1] * (not owner):
        files |= field.decided(0, i)
    return files


class Unsure:
    """Whoever named the file, asked whose another is. Starts from `asking.Reviewer`, who knows
    it, and says yes, no or nothing."""

    def __init__(self, knows: asking.Reviewer, arm: Arm, case: str, draw: int, reviewer: int):
        self.knows, self.arm, self.key = knows, arm, (case, draw, reviewer)
        self.silent = self.wrong = 0
        self.first: dict[Any, int] = {}

    def recalled(self, owner: Any, k: int) -> bool:
        if owner not in self.first:
            self.first[owner] = first_owned(self.knows.field, owner)
        return bool(self.first[owner] >> k & 1)

    def says(self, n: loop.Notice, k: int, true: bool) -> bool | None:
        shape, rate = self.arm.shape, self.arm.rate
        if shape == KNOWS:
            return true
        if shape == NEAR:
            up = folders(self.knows.field.paths[n.k])
            known = self.knows.field.beneath(up[min(int(rate), len(up) - 1)])
            return true if known >> k & 1 else None
        if by_lot(*self.key, n.j, "all" if shape == TOGETHER else k) >= rate:
            return true
        return {SILENT: None, WRONG: not true, TOGETHER: not true, YES: True, NO: False,
                RECALLS: shape == RECALLS and self.recalled(n.owner, k)}[shape]

    def of(self, n: loop.Notice) -> Callable[[int], bool | None]:
        theirs = self.knows.of(n)

        def says(k: int) -> bool | None:
            true = theirs(k)
            said = self.says(n, k, true)
            self.silent += said is None
            self.wrong += said is not None and said != true
            return said
        return says


# ---------------------------------------------------------------------------
# Who asks
# ---------------------------------------------------------------------------

def asked(answers: Sequence[int], favoured: Iterable[int], me: int, most: int,
          theirs: Callable[[int], bool | None], rng: random.Random, unlikely: int) -> list[int]:
    """`asking.asked`, for a reviewer who may not know, and for a reply that may be wrong: what
    it contradicts weighs `unlikely` times less. A question left unanswered counts as put, and
    that file's cell is not asked about again."""
    weigh, parts = asking.start(answers, favoured), asking.cells(answers, me)
    out = [asking.top(weigh)]
    while len(out) <= most and parts and F(max(weigh), sum(weigh)) < SURE:
        cell = asking.parting(parts, weigh)
        files = parts.pop(cell)                                              # type: ignore
        yes = theirs(asking.nth(files, rng.randrange(files.bit_count())))
        if yes is not None:
            weigh = [w * (unlikely if (cell >> i & 1) == yes else 1)         # type: ignore
                     for i, w in enumerate(weigh)]
        out.append(asking.top(weigh))
    return out


class Asking:
    """`asking.Asking`, asking somebody who may not know or may err."""

    def __init__(self, case: str, draw: int, reviewer: Unsure, endings: message.Endings,
                 unlikely: int):
        self.case, self.draw, self.reviewer = case, draw, reviewer
        self.endings, self.unlikely = endings, unlikely

    def __call__(self, arm: loop.Taken, step: loop.Step) -> loop.Answers:
        n = step.n
        some = asking.answers_at(arm, step, self.endings)
        masks = list(some)
        said = asked(masks, asking.favoured(believe.answers(arm, step)), 1 << n.k, MOST,
                     self.reviewer.of(n), asking.seeded(self.case, self.draw, n.j, False),
                     self.unlikely)
        yield [some[masks[said[-1]]]]


# ---------------------------------------------------------------------------
# A list
# ---------------------------------------------------------------------------

class Played(NamedTuple):
    """An arm over a list: by draw and then by reviewer what it decides right, and what it took
    of them, over them all."""
    right: tuple[tuple[int, ...], ...]
    notices: int
    questions: int
    silent: int                        # questions they did not know
    wrong: int                         # replies that were not so


class List(NamedTuple):
    case: str
    after: int                         # arrivals after the first quarter
    played: dict[str, Played]          # the arms of this reading
    closed: dict[str, list[asking.Played]]   # and the last reading's, as its record has them


Job = tuple[str, int, int]             # a list, a draw and a part of the arms
Done = tuple[str, int, int, dict[str, list[tuple[int, ...]]]]


def one(job: Job) -> Done:
    """Some arms over a list in one draw, each with every reviewer of that draw."""
    case, draw, part = job
    h = score.held(case)
    n = len(h.channel.files)
    quarter, endings = material.in_the_quarter(n), asking.endings_of(case)
    out: dict[str, list[tuple[int, ...]]] = {}
    for arm in ARMS[part::PARTS]:
        out[arm.name] = []
        for reviewer in range(REVIEWERS if arm.by_chance else 1):
            who = Unsure(asking.Reviewer(h.force, h.channel), arm, case, draw, reviewer)
            program = Asking(case, draw, who, endings, UNLIKELY if arm.program == TRUSTING
                             else WARY)
            heard = asking.Heard(h.year, draw)
            bits = heard.agreed(loop.play(
                h.field, heard, program if arm.program == BEHIND else asking.unchecked(program),
                OM.NOTICES).gave)
            right = format(int(bits, 16), f"0{n}b")[quarter:].count("1")
            out[arm.name].append((right, heard.times, who.knows.times, who.silent, who.wrong))
    return case, draw, n - quarter, out


def gathered(done: Iterable[Done], closed: dict[str, asking.List]) -> tuple[list[List], list[str]]:
    """The lists in the closed record's order, and those whose arrivals are not as many."""
    by: dict[str, dict[int, dict[str, Any]]] = {}
    after: dict[str, set[int]] = {}
    for case, draw, left, out in done:
        by.setdefault(case, {}).setdefault(draw, {}).update(out)
        after.setdefault(case, set()).add(left)
    lists = []
    for case in [c for c in closed if c in by]:
        played = {}
        for name in NAMES:
            some = [by[case][d][name] for d in DRAWS]
            every = [x for row in some for x in row]
            played[name] = Played(tuple(tuple(x[0] for x in row) for row in some),
                                  *(sum(x[i] for x in every) for i in range(1, 5)))
        lists.append(List(case, closed[case].after, played, closed[case].played))
    return lists, [x.case for x in lists if after[x.case] != {x.after}]


# ---------------------------------------------------------------------------
# What is counted
# ---------------------------------------------------------------------------

def right(x: List, a: str) -> F:
    """Of the arrivals after the first quarter, over the draws and the reviewers."""
    if a in x.played:
        some = [r for row in x.played[a].right for r in row]
    else:
        some = [p.right for p in x.closed[a]]
    return F(sum(some), x.after * len(some))


def best(x: List) -> str:
    """The free rule that ended highest on that list, chosen after the fact."""
    return max(FREE, key=lambda a: right(x, a))


def over(x: List, a: str, b: str | None = None) -> F:
    return right(x, a) - right(x, b or best(x))


def typical(lists: Sequence[List], a: str, b: str | None = None) -> F | None:
    return median(over(x, a, b) for x in lists) if lists else None


def counted(some: Sequence[F]) -> dict[str, int]:
    return {"above": sum(d > 0 for d in some), "level": sum(d == 0 for d in some),
            "below": sum(d < 0 for d in some)}


def sides(lists: Sequence[List], a: str, b: str | None = None) -> dict[str, int]:
    """On how many lists an arm is above another, level and below; or the best free rule."""
    return counted([over(x, a, b) for x in lists])


def part_of(some: dict[str, int], *names: str) -> F | None:
    return share(sum(some[x] for x in names), sum(some.values()))


def of(shape: str, rate: F | int = 0, program: str = TRUSTING) -> str:
    return Arm(shape, F(rate), program).name


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

HALF, TENTH, FIFTH, POINT = F(1, 2), F(1, 10), F(1, 5), F(1, 100)


def clauses(lists: Sequence[List]) -> list[dict[str, Any]]:
    half_silent = sides(lists, of(SILENT, HALF))
    wrong_or_silent = typical(lists, of(SILENT, FIFTH), of(WRONG, FIFTH))
    trusting, wary = (sides(lists, of(WRONG, TENTH, p)) for p in (TRUSTING, TAKES_CARE))
    at_a_fifth = sides(lists, of(WRONG, FIFTH, TAKES_CARE))
    care = typical(lists, of(KNOWS, 0, TAKES_CARE), of(KNOWS))
    no_or_yes = typical(lists, of(NO, FIFTH), of(YES, FIFTH))
    alone = sides(lists, of(WRONG, TENTH, TAKES_CARE), OM.CLIMBS)
    recalls = sides(lists, of(RECALLS, 1), LINE)
    near, further = (typical(lists, of(NEAR, up), LINE) for up in (0, 1))

    def under(some: dict[str, int], line: F) -> bool:
        part = part_of(some, "above")
        return part is not None and part < line
    return [
        {"clause": "R1", "what": "where the reviewer does not know half of the files, three "
         "questions a notice still end above every free rule on half of the lists",
         "lists": half_silent, "holds": ge(part_of(half_silent, "above"), HALF)},
        {"clause": "R2", "what": "a wrong reply costs more than none: at one file in five, a "
         "hundredth more on the typical list", "over": wrong_or_silent,
         "lists": sides(lists, of(SILENT, FIFTH), of(WRONG, FIFTH)),
         "holds": ge(wrong_or_silent, POINT)},
        {"clause": "R3", "what": "one wrong reply in ten takes the lead away from the last "
         "reading's program: it ends above every free rule on fewer than half of the lists",
         "lists": trusting, "holds": under(trusting, HALF)},
        {"clause": "R4", "what": "a program that trusts each reply less keeps it there, on half "
         "of the lists (the bet)", "lists": wary, "holds": ge(part_of(wary, "above"), HALF)},
        {"clause": "R5", "what": "at one in five it does not keep it either", "lists": at_a_fifth,
         "holds": under(at_a_fifth, HALF)},
        {"clause": "R6", "what": "trusting less costs less than a hundredth where nobody errs, on "
         "the typical list", "over": care,
         "lists": sides(lists, of(KNOWS, 0, TAKES_CARE), of(KNOWS)),
         "holds": care is not None and care > -POINT},
        {"clause": "R7", "what": "a wrong yes costs more than a wrong no: at one file in five, a "
         "hundredth more on the typical list", "over": no_or_yes,
         "lists": sides(lists, of(NO, FIFTH), of(YES, FIFTH)), "holds": ge(no_or_yes, POINT)},
        {"clause": "R8", "what": "with one wrong reply in ten, the program that trusts less is not "
         "below `climbs` on nine lists in ten", "lists": alone,
         "holds": ge(part_of(alone, "above", "level"), F(9, 10))},
        {"clause": "R9", "what": "a reviewer who replies by the list as it stood when the year "
         "began is worse than none: below the line on half of the lists", "lists": recalls,
         "holds": ge(part_of(recalls, "below"), HALF)},
        {"clause": "R10", "what": "one who knows only the files of the named file's own folder is "
         "not worth a hundredth over the line, on the typical list", "over": near,
         "lists": sides(lists, of(NEAR, 0), LINE), "holds": near is not None and near < POINT},
        {"clause": "R11", "what": "one who knows those of the folder above it too is worth it",
         "over": further, "lists": sides(lists, of(NEAR, 1), LINE), "holds": ge(further, POINT)}]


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

def with_one(x: List, reviewer: int) -> List:
    """The list as each draw's reviewer of that number leaves it."""
    return x._replace(played={a: p._replace(right=tuple(
        (row[min(reviewer, len(row) - 1)],) for row in p.right)) for a, p in x.played.items()})


def tables(lists: Sequence[List]) -> dict[str, Any]:
    def arm(a: str) -> dict[str, Any]:
        out = {"right": median(right(x, a) for x in lists), "over_line": typical(lists, a, LINE),
               "beside_line": sides(lists, a, LINE), "over_best_free": typical(lists, a),
               "beside_best_free": sides(lists, a),
               "beside_climbs": sides(lists, a, OM.CLIMBS),
               "over_pair_told_of_all": typical(lists, a, ALL_PAIR),
               "beside_pair_told_of_all": sides(lists, a, ALL_PAIR)}
        if a in NAMES:
            some = [x.played[a] for x in lists]
            runs = sum(len(row) for row in some[0].right)
            out |= {"runs_a_list": runs, **{k: sum(getattr(p, k) for p in some)
                                            for k in ("notices", "questions", "silent", "wrong")}}
        return out
    each = [[with_one(x, r) for x in lists] for r in range(REVIEWERS)]
    return {
        "arms": {a: arm(a) for a in (LINE, ALL_LINE, ALL_PAIR, *NAMES)} if lists else {},
        "by_reviewer": [{c["clause"]: c["holds"] for c in clauses(some)} for some in each],
        "above_best_free_by_reviewer": {a.name: [sides(some, a.name)["above"] for some in each]
                                        for a in ARMS if a.by_chance} if lists else {},
        "best_free": dict(Counter(best(x) for x in lists).most_common()),
        "by_list": {x.case: {"best_free": best(x), **{a: over(x, a) for a in NAMES}}
                    for x in lists}}


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def checked(lists: Sequence[List], otherwise: Sequence[str],
            cases: Sequence[str]) -> list[dict[str, Any]]:
    def parts(x: List) -> bool:
        """The last reading's three questions, and here with a reviewer who knows."""
        then, now = x.closed[asking.ASKS[-1]], x.played[of(KNOWS)]
        return (tuple((p.right,) for p in then), sum(p.notices for p in then),
                sum(p.questions for p in then), 0, 0) != tuple(now)
    some = {
        "asked of a reviewer who knows, the program decides, hears and asks as its record says":
            [x.case for x in lists if parts(x)],
        "the lists and their arrivals are that record's":
            sorted({x.case for x in lists} ^ {*cases}) + list(otherwise)}
    return [{"gate": k, "what": what, "passes": not part, "lists": len(lists), "part": part}
            for k, (what, part) in enumerate(some.items(), 1)]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def kept_as(x: List) -> dict[str, Any]:
    """A list as numbers. The closed arms stay in the last reading's record."""
    return {"case": x.case, "after": x.after,
            "played": {a: [[list(row) for row in p.right], *p[1:]] for a, p in x.played.items()}}


def closed_lists() -> tuple[dict[str, asking.List], dict[str, asking.List]]:
    """The last reading's lists, from its committed record: the 22, and ten of the eleven."""
    record = json.loads(asking.RECORD.read_text())
    held, development = ({x["case"]: asking.back(x) for x in some["lists"]
                          if x["case"] not in TOO_LARGE}
                         for some in (record, record["development"]))
    return held, development


def back(x: dict[str, Any], closed: asking.List) -> List:
    return List(x["case"], x["after"],
                {a: Played(tuple(map(tuple, rows)), *counts)
                 for a, (rows, *counts) in x["played"].items()}, closed.played)


def record_of(gate: dict[str, Any], passed: list[dict[str, Any]], held: Sequence[List],
              development: Sequence[List]) -> dict[str, Any]:
    def said(lists: Sequence[List]) -> dict[str, Any]:
        return {"expectation": plain(clauses(lists)), "turns_without": turning(lists),
                "readings": plain(tables(lists)), "lists": [kept_as(x) for x in lists]}
    return {
        "_env": environment(most=MOST, sure=str(SURE), unlikely=UNLIKELY, wary=WARY,
                            reviewers=REVIEWERS, draws=list(DRAWS), window=OM.WINDOW,
                            notices=OM.NOTICES, development=len(development),
                            left_out=list(TOO_LARGE)),
        "what": "how much of what a question more to the reviewer earns is left where they do not "
                "know whose the second file is, or get it wrong",
        "plan": str(plan.PLAN), "gate": gate,
        "provenance": "POST-RUN: written after the verdicts, by someone who knew them and the "
                      "last reading's figures on every list. The reviewers, the program that "
                      "trusts less and the clauses were written on ten of the lists, and read "
                      "on the other 22",
        "surface": "the arrivals after the first quarter",
        "closed": str(asking.RECORD.relative_to(plan.OUT.parent)),
        "gates": passed, "adjudicates": False, "played": list(Played._fields),
        **said(held), "development": said(development)}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="What is left of it where the reviewer does not "
                                             "know, or errs (POST-RUN, free).")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--dry-run", action="store_true",
                     help="run the gates, print only whether each passed; writes nothing")
    how.add_argument("--development", action="store_true",
                     help="print the clauses on the ten lists; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"real_capable/unsure.py writes {RECORD}")
    if not OM.KEPT.exists():
        sys.exit(f"\nREFUSED: the histories are not in {OM.KEPT}. Nothing was written.\n")
    held, first = closed_lists()
    closed = first if args.development else held | first
    jobs = [(c, d, k) for c in sorted(closed, key=lambda c: -material.path_of(c).stat().st_size)
            for d in DRAWS for k in range(PARTS)]
    with multiprocessing.get_context("spawn").Pool(WORKERS, maxtasksperchild=6) as pool:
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
