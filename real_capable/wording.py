"""
HOW THE QUESTION TO THE REVIEWER IS PUT.
The reading before last (`real_capable/asking.py`) asked whoever named a file whose another is. Where
three such questions missed an answer that was there, a reply had mostly been true for another reason.
So: would another way of asking not mislead so, how many questions would it take, and is it worth
more? It decides what a plan would ask. Opened at Sergi's word on 2027-01-01. Free. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**The lists, the notices and the program** are that reading's. The program weighs the answers there
are, asks about the file that parts them best, and learns from no list. Nothing here asks a model.
`raycast/extensions` is left out for its size, as in the last reading.

**Three ways of asking about a second file**, each a yes or a no:
  * `whose it is`: is it now of the same owner? It is that reading's. Its yes misleads where the
    file is that owner's by another line of the list;
  * `if it came with the first`: and has it been theirs since the same change of the list? What was
    theirs when the year began came together, and a file made later came with the line that holds it;
  * `if the same line gives it`: does the line that decides the first one decide it too? Where no line
    holds the first, a file that none holds is a yes. It needs somebody who knows the list, and not
    only the files.
The program, the file it asks about first and what a reply weighs are the same for the three.

**At the notices of the closed session** an answer is exact if it moves what the line in force gives
that owner, among the files it could give. A reply is **astray** if that line says otherwise. Where
no line holds the file that answer is the file alone, and the three are astray alike.

**Over a whole list** the program takes over from the second quarter on and hears of half of the
errors. What counts is the arrivals decided right after the first quarter, over three draws:
  * with one question a notice at most, two and three;
  * and with three, of a reviewer who does not know at one file in five, and of one who errs at one
    in ten, asked by the last reading's program that trusts a reply less. There are five of each, and
    they fail at the same files however they are asked.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. asked whose a file is, the program is exact where `asking.json` says, notice by notice and after
     each question;
  2. over the whole lists it decides as many right, hears as many notices and puts as many questions
     as that record says, with one question, two and three, on each list, in each draw the decisions;
  3. and as `unsure.json` says, of the reviewers who fail;
  4. the lists and their arrivals are those records'.
It refuses to write if any gate fails, and while `PLAN_REAL_CAPABLE.md` is unsigned. `--dry-run`
runs them, prints only whether each passed, and writes nothing. **It needs the histories and the
answers**, which are not in the repository. The clauses come back from the records alone.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**The development set** is the last reading's ten lists, with 446 notices. The two other ways of
asking and the clauses were written on them, and the clauses read the other 22.

  At the notices:
  W1. **Whether it came with the first misleads nearly as often.** Of the draws in which one of the
      first three replies is astray, 2/3 or more are left.
  W2. **So it finds the right answer hardly more often**: after three, at less than 1/20 more of the
      notices.
  W3. **Whether the same line gives it does find it more often**, at 1/20 more or beyond.
  W4. **And two of those are enough** to find it as often as three of the plain one.
  W5. **Being right about the line is not being right about the files.** Where the two leave
      different answers, the next arrivals side with the same line's at half of the draws or fewer.
  Over whole lists, with three a notice:
  W6. **Whether it came with the first is worth no more.** It is within 1/100 of the plain question
      on the typical list.
  W7. **Nor is whether the same line gives it**, by the same measure.
  W8. **It ends above the plain question on fewer than half of the lists** (the bet).
  W9. **One question is not enough however it is put.** By the same line, one a notice is 1/100 or
      more below three plain ones, on the typical list.
  W10. **Nor does it matter more with a reviewer who errs.** With one wrong reply in ten and the
      program that trusts less, the two are within 1/100, on the typical list.
  W11. **What is harder to know costs.** Who does not know at one file in five whether the same line
      gives it is worse than who always knows whose it is, on half of the lists or more.

**On the development set** all eleven hold:
- W1: 180 of 216 draws;
- W2: 0.573 for 0.545;
- W3: 0.638. **It turns on one list**: without `unitycatalog/unitycatalog` it fails;
- W4: 0.578;
- W5: better at 58 of 159, level at 34, worse at 67;
- W6: level on the typical list, above on 3 of 10 and below on none;
- W7 and W8: level on the typical list, above on 4 and below on 3;
- W9: 0.015 below;
- W10: level on the typical list, above on 4 and below on 2;
- W11: below on 7 of 10, by 0.002 on the typical one.

**The drafter's account.** `IDEAS.md` had it that asking whether the file changed hands with the first
would not mislead. On these lists it mostly does: an owner who takes one part of a repository takes
others in the same change, by other lines (W1, W2). Only who knows the line parts those (W3, W4). But
a yes that is true for another reason is still true of that file. The wide answer it leads to gives
the owner files that are mostly theirs, some seven in ten in the median case, and takes the rest from
others. The narrow one leaves files of theirs for later. The two come out about even (W5), on the few
notices where they differ, and three lists of ten have none (W6 to W8). So the plain question, which
anybody who owns the files can answer, loses little by being plain, and a harder one that is known
less often loses more than it earns (W11).
- **Trusted most**: W1, W6 and W7.
- **Trusted least**: W11, whose typical list hangs by two thousandths, then W3 and W8.
- **W8 is the bet**: it says whether a plan should ask the harder question of somebody who knows it.

**What it would not say, holding whole.** How often anybody knows either thing: that a reviewer knows
the line less often is supposed here, and the rate is made up. That no better question exists: one
that asks how far what they took reaches, and not about a file, is not read here. Or anything of a
program that weighs the three ways of asking differently: this one was written for the plain one.

**What the drafter had seen.** The last two records whole, so how the plain question comes out on the
22 lists. That bears on three clauses:
- W3: of the 632 draws that missed an answer that was there, 447 had a reply astray, and of 449 draws
  with one only 2 found it. Mended, they would take it well past its line, unless most are notices
  that no line holds;
- W7: a program that never errs ends only 0.002 above it on the typical list;
- W9: on the typical list one plain question ends 0.009 over the line, and three 0.026.
It had not counted on how many lists that program ends above it, which bears on W8. Of no held-out
list had it seen what either of the other two ways does. Where no line holds the first file, the
third was tried with a yes and with a no. With a no it lost nine points on one development list, and
the yes was kept.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN**: written after the verdicts of both plans and the last readings', by someone who knew
them. No signed row moves, and nothing here is a calibration event.

Usage:  python3 -m real_capable.wording --dry-run          # the gates; writes nothing
        python3 -m real_capable.wording --development      # the clauses on the ten lists
        PYTHONHASHSEED=0 python3 -m real_capable.wording
"""

from __future__ import annotations

import argparse
import json
import multiprocessing
import sys
from collections import Counter
from fractions import Fraction as F
from statistics import median
from typing import Any, Callable, Iterable, Iterator, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift.early import plain
from real_drift.play import Field
from real_model import believe, loop, material, run
from real_model import plan as OM

from . import asking, plan, questions, score, unsure
from .asking import DRAWS, FAR, LINE, MOST, SURE, UNLIKELY, ge, share
from .unsure import KNOWS, SILENT, TAKES_CARE, TRUSTING, WARY, WRONG, Played

RECORD = plan.OUT / "wording.json"
WORKERS = 8

WHOSE = "whose it is"                  # is it now of the same owner?
WITH = "if it came with the first"     # and since the same change of the list?
BY = "if the same line gives it"       # does what decides the first one decide it too?
FORMS = (WHOSE, WITH, BY)
OTHERS = (WITH, BY)


class Arm(NamedTuple):
    """How the question is put, how many a notice at most, to whom and by which program."""
    form: str
    most: int = MOST
    shape: str = KNOWS
    rate: F = F(0)
    program: str = TRUSTING

    @property
    def name(self) -> str:
        return f"{self.form}, {self.most}" + (
            "" if (self.shape, self.program) == (KNOWS, TRUSTING)
            else ", " + self.reviewer.name)

    @property
    def reviewer(self) -> unsure.Arm:
        return unsure.Arm(self.shape, self.rate, self.program)


TENTH, FIFTH, POINT = F(1, 10), F(1, 5), F(1, 100)
ARMS = (*(Arm(f, q) for f in FORMS for q in range(1, MOST + 1)),
        *(Arm(f, MOST, SILENT, FIFTH) for f in FORMS),
        *(Arm(f, MOST, KNOWS, F(0), TAKES_CARE) for f in FORMS),
        *(Arm(f, MOST, WRONG, TENTH, TAKES_CARE) for f in FORMS))
NAMES = tuple(a.name for a in ARMS)


# ---------------------------------------------------------------------------
# What is asked of whoever named the file
# ---------------------------------------------------------------------------

class Owned:
    """Whose the files are, version by version of the list. A list of many versions is long to go
    back over, so whoever is asked of it shares one."""

    def __init__(self, field: Field):
        self.field, self.lines = field, field.year.versions
        self.files: dict[tuple[int, Any], int] = {}
        self.touched: dict[int, int] = {}

    def whole(self, version: int, owner: Any) -> int:
        """The files of an owner, or of nobody, in one version."""
        files = above = 0
        for x in reversed(self.lines[version]):
            holds = self.field.holds(x.pattern)
            if x.owners == owner:
                files |= holds & ~above
            above |= holds
        return files if owner else files | self.field.all & ~above

    def between(self, version: int) -> int:
        """All that the lines changed from that version to the next hold, in the one or the other:
        what they share before and after those lines is set aside."""
        if version not in self.touched:
            a, b = self.lines[version], self.lines[version + 1]
            low = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            high = next((i for i, (x, y) in enumerate(zip(a[low:][::-1], b[low:][::-1])) if x != y),
                        min(len(a), len(b)) - low)
            files = 0
            for x in (*a[low:len(a) - high], *b[low:len(b) - high]):
                files |= self.field.holds(x.pattern)
            self.touched[version] = files
        return self.touched[version]

    def held(self, version: int, owner: Any) -> int:
        if (version, owner) not in self.files:
            after = self.files.get((version + 1, owner))
            if owner and after is not None:
                theirs = after
                for x in self.lines[version]:
                    if x.owners == owner:
                        theirs |= self.field.holds(x.pattern)
                if theirs & self.between(version):
                    after = None               # the change may have touched them
            self.files[version, owner] = self.whole(version, owner) \
                if not owner or after is None else after
        return self.files[version, owner]

    def since(self, version: int, owner: Any, k: int) -> int:
        """Of an owner's files, those that came to be theirs in the same change of the list as
        file `k` and have been since. What was theirs when the year began came together."""
        files = self.held(version, owner)
        while version and self.held(version - 1, owner) >> k & 1:
            version -= 1
            files &= self.held(version, owner)
        return files & ~self.held(version - 1, owner) if version else files


class Reviewer(asking.Reviewer):
    """Whoever named the file, asked in one of the three ways. What leaves is a yes or a no."""

    def __init__(self, force: material.Force, channel: material.Channel, form: str,
                 lists: Owned | None = None):
        super().__init__(force, channel)
        self.form, self.lists = form, lists or Owned(force.field)

    def yes(self, n: loop.Notice) -> int:
        """The files of which the reply is yes."""
        a = self.in_force[n.j]
        if self.form == WHOSE:
            return self.lists.held(a.version, n.owner)
        if self.form == WITH:
            return self.lists.since(a.version, n.owner, n.k)
        return self.field.decided(a.version, a.line)

    def of(self, n: loop.Notice) -> Callable[[int], bool]:
        files: list[int] = []

        def theirs(k: int) -> bool:
            self.times += 1
            if not files:
                files.append(self.yes(n))
            return bool(files[0] >> k & 1)
        return theirs


# ---------------------------------------------------------------------------
# A notice of the closed session
# ---------------------------------------------------------------------------

class Told(NamedTuple):
    """One way of asking at a notice, over the three draws."""
    exact: tuple[int, ...]             # after none, one, and so on up to `FAR` questions
    put: int                           # of `MOST` at most
    astray: int                        # of those, the replies that the right answer contradicts
    draws: int                         # and the draws with one
    better: int                        # draws in which its answer after `MOST` is another than
    level: int                         # `WHOSE`'s, by what the next arrivals make of the two
    worse: int


class Row(NamedTuple):
    arrival: int
    named: bool                        # the right answer is among those there are
    lineless: bool                     # no line of the list in force holds the file
    told: dict[str, Told]


def worth(mask: int, coming: Counter[int]) -> int:
    """What giving those files to the owner gains over the next arrivals, as the list stands."""
    return sum(gain for k, gain in coming.items() if mask >> k & 1)


def at_the_notices(case: str) -> list[Row]:
    """The closed session's run again, and what each way of asking would have left there."""
    h = score.held(case)
    lists = Owned(h.force.field)
    who_replies = {f: Reviewer(h.force, h.channel, f, lists) for f in FORMS}
    watched = believe.Watched(h.force, h.channel, believe.given(
        run.kept_rows(questions.job_of(case).answers)))
    endings, out = asking.endings_of(case), []

    def row(arm: loop.Taken, step: loop.Step) -> Row:
        n, me = step.n, 1 << step.n.k
        want, *_, coming = watched.before[-1]
        masks = list(asking.answers_at(arm, step, endings))
        liked, told, ends = asking.favoured(believe.answers(arm, step)), {}, {}
        for form, reviewer in who_replies.items():
            theirs, heard = reviewer.of(n), []

            def hears(k: int) -> bool:
                yes = theirs(k)                                              # noqa: B023
                heard.append(yes != bool(want >> k & 1))                     # noqa: B023
                return yes
            exact, put, astray, draws, beside = [0] * (FAR + 1), 0, 0, 0, Counter()
            for draw in DRAWS:
                heard.clear()
                said = asking.asked(masks, liked, me, FAR, hears,
                                    asking.seeded(case, draw, n.j, False))
                some = [masks[said[min(q, len(said) - 1)]] for q in range(FAR + 1)]
                for q, mask in enumerate(some):
                    exact[q] += mask == want
                put += len(heard[:MOST])
                astray += sum(heard[:MOST])
                draws += any(heard[:MOST])
                ends[form, draw] = some[MOST]
                if some[MOST] != (other := ends[WHOSE, draw]):
                    gain = worth(some[MOST], coming) - worth(other, coming)
                    beside[(gain > 0) - (gain < 0)] += 1
            told[form] = Told(tuple(exact), put, astray, draws, beside[1], beside[0], beside[-1])
        return Row(n.j, want in masks, h.channel.in_force[n.j].line < 0, told)

    def who(arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
        said = watched(arm, step)
        out.append(row(arm, step))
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


Job = tuple[str, int | None]           # a list, and a draw or None for its notices
Done = tuple[str, int | None, int, Any]


def one(job: Job) -> Done:
    """A list's notices, or every arm over it in one draw."""
    case, draw = job
    h = score.held(case)
    n = len(h.channel.files)
    quarter, endings = material.in_the_quarter(n), asking.endings_of(case)
    if draw is None:
        return case, None, n - quarter, at_the_notices(case)
    out: dict[str, list[tuple[int, ...]]] = {}
    lists = Owned(h.force.field)
    for arm in ARMS:
        out[arm.name] = []
        for reviewer in range(unsure.REVIEWERS if arm.reviewer.by_chance else 1):
            who = unsure.Unsure(Reviewer(h.force, h.channel, arm.form, lists), arm.reviewer, case,
                                draw, reviewer)
            program = Asking(case, draw, who, endings, arm)
            heard = asking.Heard(h.year, draw)
            bits = heard.agreed(loop.play(h.field, heard, asking.unchecked(program),
                                          OM.NOTICES).gave)
            right = format(int(bits, 16), f"0{n}b")[quarter:].count("1")
            out[arm.name].append((right, heard.times, who.knows.times, who.silent, who.wrong))
    return case, draw, n - quarter, out


class Asking(unsure.Asking):
    """The last reading's program, with as many questions a notice as the arm has."""

    def __init__(self, case: str, draw: int, reviewer: unsure.Unsure, endings: Any, arm: Arm):
        super().__init__(case, draw, reviewer, endings,
                         UNLIKELY if arm.program == TRUSTING else WARY)
        self.most = arm.most

    def __call__(self, arm: loop.Taken, step: loop.Step) -> loop.Answers:
        n = step.n
        some = asking.answers_at(arm, step, self.endings)
        masks = list(some)
        said = unsure.asked(masks, asking.favoured(believe.answers(arm, step)), 1 << n.k,
                            self.most, self.reviewer.of(n),
                            asking.seeded(self.case, self.draw, n.j, False), self.unlikely)
        yield [some[masks[said[-1]]]]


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
            every = [x for row in some for x in row]
            played[name] = Played(tuple(tuple(x[0] for x in row) for row in some),
                                  *(sum(x[i] for x in every) for i in range(1, 5)))
        lists.append(List(case, closed[case].after, played, closed[case].played, by[case][None]))
    return lists, [x.case for x in lists if after[x.case] != {x.after}]


# ---------------------------------------------------------------------------
# What is counted
# ---------------------------------------------------------------------------

over, sides, typical = unsure.over, unsure.sides, unsure.typical


def every(lists: Sequence[List]) -> list[Row]:
    return [r for x in lists for r in x.rows]


def total(rows: Sequence[Row], form: str, what: str) -> int:
    return sum(getattr(r.told[form], what) for r in rows)


def exact(rows: Sequence[Row], form: str, q: int = MOST) -> F | None:
    """The share of the notices at which the answer is exact after `q` questions."""
    return share(sum(r.told[form].exact[q] for r in rows), len(DRAWS) * len(rows))


def of(form: str, most: int = MOST, shape: str = KNOWS, rate: F = F(0),
       program: str = TRUSTING) -> str:
    return Arm(form, most, shape, rate, program).name


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

TWENTIETH, TWO_THIRDS, HALF = F(1, 20), F(2, 3), F(1, 2)


def more(a: F | None, b: F | None) -> F | None:
    return None if a is None or b is None else a - b


def within(x: F | None, line: F) -> bool:
    return x is not None and abs(x) < line


def clauses(lists: Sequence[List]) -> list[dict[str, Any]]:
    rows = every(lists)
    three = {f: exact(rows, f) for f in FORMS}
    with_it, by_it = (more(three[f], three[WHOSE]) for f in OTHERS)
    two = exact(rows, BY, 2)
    astray = {f: total(rows, f, "draws") for f in (WHOSE, WITH)}
    beside = {k: total(rows, BY, k) for k in ("better", "level", "worse")}
    whole = {f: {"over": typical(lists, of(f), of(WHOSE)), "lists": sides(lists, of(f), of(WHOSE))}
             for f in OTHERS}
    single = typical(lists, of(BY, 1), of(WHOSE))
    wary = [of(f, MOST, WRONG, TENTH, TAKES_CARE) for f in (BY, WHOSE)]
    less_known = sides(lists, of(BY, MOST, SILENT, FIFTH), of(WHOSE))
    better, above = share(beside["better"], sum(beside.values())), \
        unsure.part_of(whole[BY]["lists"], "above")
    return [
        {"clause": "W1", "what": "asked whether it came with the first, the reviewer misleads "
         "nearly as often: two in three of the draws with such a reply are left, or more",
         "draws": len(DRAWS) * len(rows), "astray": astray,
         "holds": ge(share(astray[WITH], astray[WHOSE]), TWO_THIRDS)},
        {"clause": "W2", "what": "so after three questions it is exact at less than a twentieth "
         "more of the notices", "notices": len(rows), "after three": three, "more": with_it,
         "holds": with_it is not None and with_it < TWENTIETH},
        {"clause": "W3", "what": "asked whether the same line gives it, at a twentieth more",
         "notices": len(rows), "more": by_it, "holds": ge(by_it, TWENTIETH)},
        {"clause": "W4", "what": "and two of those find it as often as three of the plain one",
         "notices": len(rows), "after two": two, "after three": three[WHOSE],
         "holds": ge(more(two, three[WHOSE]), 0)},
        {"clause": "W5", "what": "where those two leave different answers, the next arrivals side "
         "with the same line's at half of the draws or fewer", "draws": beside,
         "holds": better is not None and better <= HALF},
        {"clause": "W6", "what": "over whole lists, whether it came with the first is worth "
         "within a hundredth of the plain question, on the typical list", **whole[WITH],
         "holds": within(whole[WITH]["over"], POINT)},
        {"clause": "W7", "what": "and so is whether the same line gives it", **whole[BY],
         "holds": within(whole[BY]["over"], POINT)},
        {"clause": "W8", "what": "which ends above the plain question on fewer than half of the "
         "lists (the bet)", "lists": whole[BY]["lists"],
         "holds": above is not None and above < HALF},
        {"clause": "W9", "what": "one question is not enough however it is put: by the same line, "
         "one a notice is a hundredth or more below three plain ones, on the typical list",
         "over": single, "lists": sides(lists, of(BY, 1), of(WHOSE)),
         "holds": single is not None and single <= -POINT},
        {"clause": "W10", "what": "nor does it matter more with one wrong reply in ten and a "
         "program that trusts less: within a hundredth, on the typical list",
         "over": typical(lists, *wary), "lists": sides(lists, *wary),
         "holds": within(typical(lists, *wary), POINT)},
        {"clause": "W11", "what": "who does not know at one file in five whether the same line "
         "gives it is worse than who always knows whose it is, on half of the lists",
         "lists": less_known, "holds": ge(unsure.part_of(less_known, "below"), HALF)}]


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

def group(rows: Sequence[Row]) -> dict[str, Any]:
    return {"notices": len(rows), "draws": len(DRAWS), "forms": {f: {
        "exact": [sum(r.told[f].exact[q] for r in rows) for q in range(FAR + 1)],
        **{k: total(rows, f, k) for k in Told._fields[1:]}} for f in FORMS}}


def tables(lists: Sequence[List]) -> dict[str, Any]:
    def arm(a: Arm) -> dict[str, Any]:
        name, same = a.name, a._replace(form=WHOSE).name
        some = [x.played[name] for x in lists]
        return {"right": median(unsure.right(x, name) for x in lists),
                "over_line": typical(lists, name, LINE), "over_best_free": typical(lists, name),
                "beside_best_free": sides(lists, name),
                "over_whose": typical(lists, name, same), "beside_whose": sides(lists, name, same),
                "over_whose_known": typical(lists, name, of(WHOSE)),
                "beside_whose_known": sides(lists, name, of(WHOSE)),
                "runs_a_list": sum(len(row) for row in some[0].right),
                **{k: sum(getattr(p, k) for p in some)
                   for k in ("notices", "questions", "silent", "wrong")}}
    rows = every(lists)
    return {
        "all": group(rows), "named": group([r for r in rows if r.named]),
        "lineless": group([r for r in rows if r.lineless]),
        "arms": {a.name: arm(a) for a in ARMS} if lists else {},
        "by_list": {x.case: {
            "notices": len(x.rows), "draws_astray": {f: total(x.rows, f, "draws") for f in FORMS},
            **{f"{f}, {q}": over(x, of(f, q), of(WHOSE, q)) for f in OTHERS
               for q in range(1, MOST + 1)}} for x in lists}}


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

AGAIN = {of(WHOSE, MOST, SILENT, FIFTH): unsure.of(SILENT, FIFTH),
         of(WHOSE, MOST, KNOWS, F(0), TAKES_CARE): unsure.of(KNOWS, 0, TAKES_CARE),
         of(WHOSE, MOST, WRONG, TENTH, TAKES_CARE): unsure.of(WRONG, TENTH, TAKES_CARE)}


def checked(lists: Sequence[List], otherwise: Sequence[str], closed: dict[str, asking.List],
            failing: dict[str, dict[str, Played]], cases: Sequence[str]) -> list[dict[str, Any]]:
    def notices(x: List) -> bool:
        return [(r.arrival, r.named, r.told[WHOSE].exact) for r in x.rows] \
            != [(r.arrival, r.named, r.chosen) for r in closed[x.case].rows]

    def knowing(x: List) -> bool:
        return any((tuple((p.right,) for p in then), sum(p.notices for p in then),
                    sum(p.questions for p in then), 0, 0) != tuple(x.played[of(WHOSE, q)])
                   for q, a in enumerate(asking.ASKS, 1) for then in [x.closed[a]])

    def not_knowing(x: List) -> bool:
        return any(x.played[a] != failing[x.case][b] for a, b in AGAIN.items())
    some = {
        "asked whose a file is, the program is exact where the first record says, notice by "
        "notice": [x.case for x in lists if notices(x)],
        "over the whole lists it decides, hears and asks as that record says, with one question, "
        "two and three": [x.case for x in lists if knowing(x)],
        "and as the second one says, of a reviewer who does not know or errs":
            [x.case for x in lists if not_knowing(x)],
        "the lists and their arrivals are those records'":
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
            "notices": [[r.arrival, int(r.named), int(r.lineless),
                         [[list(t.exact), *t[1:]] for t in r.told.values()]] for r in x.rows]}


def back(x: dict[str, Any], closed: asking.List) -> List:
    return List(x["case"], x["after"],
                {a: Played(tuple(map(tuple, rows)), *counts)
                 for a, (rows, *counts) in x["played"].items()}, closed.played,
                [Row(j, bool(named), bool(lineless), {
                    f: Told(tuple(ex), *rest) for f, (ex, *rest) in zip(FORMS, told, strict=True)})
                 for j, named, lineless, told in x["notices"]])


def failing_lists() -> dict[str, dict[str, Played]]:
    """What the second record says of each list's arms."""
    record = json.loads(unsure.RECORD.read_text())
    return {x["case"]: {a: Played(tuple(map(tuple, rows)), *counts)
                        for a, (rows, *counts) in x["played"].items()}
            for part in (record, record["development"]) for x in part["lists"]}


def record_of(gate: dict[str, Any], passed: list[dict[str, Any]], held: Sequence[List],
              development: Sequence[List]) -> dict[str, Any]:
    def said(lists: Sequence[List]) -> dict[str, Any]:
        return {"expectation": plain(clauses(lists)), "turns_without": turning(lists),
                "readings": plain(tables(lists)), "lists": [kept_as(x) for x in lists]}
    return {
        "_env": environment(most=MOST, far=FAR, sure=str(SURE), unlikely=UNLIKELY, wary=WARY,
                            reviewers=unsure.REVIEWERS, draws=list(DRAWS), window=OM.WINDOW,
                            notices=OM.NOTICES, development=len(development),
                            left_out=list(unsure.TOO_LARGE)),
        "what": "whether another way of asking about a second file is misled less, and whether "
                "it is worth more over whole lists",
        "plan": str(plan.PLAN), "gate": gate,
        "provenance": "POST-RUN: written after the verdicts, by someone who knew them and the "
                      "last two readings' figures on every list. The two other ways of asking and "
                      "the clauses were written on ten of the lists, and read on the other 22",
        "surface": "the arrivals after the first quarter, and the notices of the closed "
                   "session's own runs",
        "closed": [str(r.relative_to(plan.OUT.parent)) for r in (asking.RECORD, unsure.RECORD)],
        "gates": passed, "adjudicates": False, "forms": list(FORMS),
        "told": list(Told._fields), "played": list(Played._fields),
        **said(held), "development": said(development)}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="How the question to the reviewer is put "
                                             "(POST-RUN, free).")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--dry-run", action="store_true",
                     help="run the gates, print only whether each passed; writes nothing")
    how.add_argument("--development", action="store_true",
                     help="print the clauses on the ten lists; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"real_capable/wording.py writes {RECORD}")
    if not OM.ANSWERS.exists():
        sys.exit(f"\nREFUSED: the kept answers are not in {OM.ANSWERS}. Nothing was written.\n")
    held, first = unsure.closed_lists()
    closed = first if args.development else held | first
    jobs = [(c, d) for c in sorted(closed, key=lambda c: -material.path_of(c).stat().st_size)
            for d in (None, *DRAWS)]
    with multiprocessing.get_context("spawn").Pool(WORKERS, maxtasksperchild=4) as pool:
        lists, otherwise = gathered(pool.imap_unordered(one, jobs, chunksize=1), closed)
    passed = checked(lists, otherwise, closed, failing_lists(), list(closed))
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
