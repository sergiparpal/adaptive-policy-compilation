"""
WHICH OF THE REVIEWER'S TWO FAILURES COSTS THE PROGRAM ITS LEAD.
`AK-d` lost its bet by one list, and its reviewer fails in two ways at once: of the files they are
asked about they do not know one in four, and they get wrong one in ten of the rest. So: which of
the two costs the program its place above the free rules, and what would have to be asked of
whoever replies? Opened at Sergi's word on 2027-01-02. Free. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**The lists** are the 28 of the rows, over the same three draws of which errors are heard and the
same three reviewers a draw. Nothing here asks a model.

**The program** is `asks` as it was signed: three questions a complaint at most, and what a reply
contradicts weighs nine times less. Whose the file of the complaint is, is always told right.

**The reviewers fail at the same lots.** The plan draws one for each file asked about at an
arrival: in the first quarter of them the reviewer does not know, and in the 0.075 that follow they
are wrong. Each reviewer here changes what is said in one of those two places, and nothing else:
  * `does not know`: that in the first, and the truth in the second;
  * `is wrong`: the truth in the first, and the other thing in the second;
  * `admits it`: that they do not know, in both;
  * `guesses`: yes or no by lot in the first, and wrong in the second. `says no`: no in the first;
  * `is wrong, and only to a yes`, and `only to a no`: in the second, whatever is so;
  * `is wrong 1/10` and `1/5`, `does not know 1/2` and `3/4`: one failure alone, at more files.
Once two runs have written another line they meet other complaints and put other questions, so what
they share is the lot and not the questions.

**What counts** is the plan's: the arrivals decided right after the first quarter, a list's share
being over its draws and its reviewers. The nine free rules are in the stage's runs and are not
played again; the best of a list is chosen once its year is known, as in `AK-d`.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. with the reviewer who knows and with the one who fails, as signed, every run is the one the
     stage wrote: the same arrivals right, and as many complaints, questions and failed replies;
  2. each history is the one the record fixes.
It refuses to write if any gate fails, and while `PLAN_REAL_ASKING.md` is unsigned. `--dry-run`
runs them, prints only whether each passed, and writes nothing. **It needs the histories**, which
are not in the repository. The clauses come back from the two records alone.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**The development set** is the 69 lists of the plan's rehearsal. The reviewers and the clauses were
written on them, and the clauses read the 28.

  D1. **Not knowing does not take the lead away by itself.** With whoever does not know one file in
      four and is never wrong, the program ends above every free rule on half of the lists or more.
  D2. **Nor does being wrong.** With whoever always replies and is wrong at those same files, it
      does too.
  D3. **But it is being wrong that costs the lead**: on more lists than not knowing does (the bet).
  D4. **It costs more**, though there are fewer than a third as many such replies: the program ends
      lower than with whoever does not know on 3/5 of the lists or more.
  D5. **A wrong reply costs five times what no reply does**, or more, in arrivals, over all the
      lists together.
  D6. **Together they cost more than the two apart**, over all the lists.
  D7. **To say that one does not know gives the lead back.** If the wrong replies were that
      instead, the program would end above every free rule on half of the lists or more.
  D8. **To have to answer costs more than either.** With whoever guesses at the files they do not
      know, it ends half a point lower or more than with whoever says so, on the typical list.
  D9. **And it could not be left alone with them**: it ends below `climbs` on more than 1/10 of the
      lists.
  D10. **Half of the files may be unknown.** It still ends above every free rule on half of the
      lists.
  D11. **One in five may not be wrong**, by itself: it ends above on fewer than half.

**On the development set** all eleven hold, and none turns on a list. They are 32 lists of
`PLAN_REAL_MODEL.md` and 37 of `PLAN_REAL_DRIFT.md`, and each part alone gives the same but where
said:
- D1: above on 52 of 69, as many as with whoever knows;
- D2: on 46. With the two failures at once, as signed, on 38;
- D3: on 52 lists and on 46;
- D4: lower on 49, by 0.003 on the typical list;
- D5: 0.75 arrivals for each wrong reply and 0.07 for each question left unanswered, ten times
  less;
- D6: 1,015 arrivals a run, and 182 and 572 apart;
- D7: above on 48;
- D8: 0.0095 lower. On the first part alone 0.0037, where it would fail;
- D9: below on 16. With whoever says so, on 7;
- D10: above on 44;
- D11: on 19.

**The drafter's account.** A question left unanswered takes one of three and leaves the weights
where the free rules had put them, so nothing worse is written than what they would have. A wrong
reply moves them. What was right weighs nine times less, and unless another reply mends it a wrong
line is written over files nobody had complained of, and each of those has to come back as a
complaint (D4, D5). With both failures, the reply that would have mended it is the one that does
not come (D6). To say "I do not know" turns the dear failure into the cheap one (D7). To be made to
answer turns the cheap one into the dear one, at half of the files they do not know (D8, D9).
- **Trusted most**: D1, D6 and D11.
- **Trusted least**: D8, which a part of the development set does not give, and D10.
- **D3 is the bet**: it is the question as it was asked, in the unit `AK-d` counts.

**What it would not say, holding whole.** How often anybody is wrong or does not know: both rates
are made up. That people know when they do not know: `admits it` takes for granted that whoever
would be wrong can tell. Or anything of mistakes that go together, since each file's lot is its
own.

**What the drafter had seen.** The stage's whole record, and so, of the 28, what the program does
with whoever knows, above on 18, and with whoever fails, above on 13, and that it is above on 16
where one in twenty of the rest is wrong and on 7 where one in five is. All of those but the first
do not know one file in four. Nobody had seen either failure alone on them. Five lists part the 18
from the 13. Of the 14 that do so in the development set, not knowing alone leaves 13 above and
being wrong alone 7. And `real_capable/unsure.py` had read, on 22 other lists and with its own
draws, that not knowing costs little and that one wrong reply in five takes the lead: D1, D10 and
D11 say it again on these, and D4 something near.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN**: written after the verdicts, by someone who knew them. No signed row moves, and nothing
here is a calibration event.

Usage:  python3 -m real_asking.failures --dry-run           # the gates; writes nothing
        python3 -m real_asking.failures --development       # the clauses on the 69 lists
        PYTHONHASHSEED=0 python3 -m real_asking.failures    # some six minutes
"""

from __future__ import annotations

import argparse
import json
import multiprocessing
import sys
from collections import Counter
from fractions import Fraction as F
from statistics import median
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift import material as RM
from real_drift.early import plain
from real_drift.fetch import file_of
from real_model import loop

from . import gates, material, plan, play, rows, score
from .play import ASKS, CLIMBS, Arm

RECORD = plan.OUT / "failures.json"
PARTS = 3                              # the reviewers over a list, by so many processes

# What is said of a file, where the lot falls in one of the two failures.
TRUE, OTHER, NOTHING = "so", "not so", "nothing"
YES, NO, COIN = "yes", "no", "either"
GUESS_SEED = "{file}/guess"            # stands for the file in `play.lot`, for a guess


class Reviewer(NamedTuple):
    """`unknown` of the files are those the signed reviewer does not know, and the next
    `mistaken` those they get wrong: what this one says there."""
    there: str                         # at the files of the first failure
    then: str                          # and at those of the second
    unknown: F = plan.UNKNOWN
    mistaken: F = (1 - plan.UNKNOWN) * plan.MISTAKEN


KNOWS, FAILS = play.KNOWS, play.FAILS  # the two the plan signed
SILENT, WRONG = "does not know", "is wrong"
ADMITS, GUESSES, DENIES = "admits it", "guesses", "says no"
WRONG_YES, WRONG_NO = "is wrong, and only to a yes", "is wrong, and only to a no"
WRONG_10, WRONG_5 = "is wrong 1/10", "is wrong 1/5"
SILENT_2, SILENT_4 = "does not know 1/2", "does not know 3/4"
REVIEWERS = {
    KNOWS: Reviewer(TRUE, TRUE), FAILS: Reviewer(NOTHING, OTHER),
    SILENT: Reviewer(NOTHING, TRUE), WRONG: Reviewer(TRUE, OTHER),
    ADMITS: Reviewer(NOTHING, NOTHING), GUESSES: Reviewer(COIN, OTHER), DENIES: Reviewer(NO, OTHER),
    WRONG_YES: Reviewer(TRUE, YES), WRONG_NO: Reviewer(TRUE, NO),
    WRONG_10: Reviewer(TRUE, OTHER, mistaken=F(1, 10)),
    WRONG_5: Reviewer(TRUE, OTHER, mistaken=F(1, 5)),
    SILENT_2: Reviewer(NOTHING, TRUE, unknown=F(1, 2)),
    SILENT_4: Reviewer(NOTHING, TRUE, unknown=F(3, 4))}
SIGNED = (KNOWS, FAILS)


# ---------------------------------------------------------------------------
# Who replies
# ---------------------------------------------------------------------------

class Person(play.Person):
    """The plan's own, with the same lot for a file at an arrival, and another thing said
    where it falls in a failure."""

    def __init__(self, knows: Any, name: str, key: tuple[str, int, int]):
        super().__init__(knows, KNOWS, key)
        self.is_ = REVIEWERS[name]
        self.yes = 0                                       # wrong replies that were a yes

    def reply(self, j: int, k: int, true: bool) -> bool | None:
        u = play.lot(*self.key, j, k)
        how = (self.is_.there if u < self.is_.unknown else
               self.is_.then if u < self.is_.unknown + self.is_.mistaken else TRUE)
        if how == COIN:
            return play.lot(*self.key, j, GUESS_SEED.format(file=k)) < .5
        return {TRUE: true, OTHER: not true, NOTHING: None, YES: True, NO: False}[how]

    def of(self, n: loop.Notice) -> Callable[[int], bool | None]:
        owned = self.knows.owned(n.j, n.owner)

        def says(k: int) -> bool | None:
            self.about.append((n.j, k))
            true = bool(owned >> k & 1)
            said = self.reply(n.j, k, true)
            self.silent += said is None
            self.wrong += said is not None and said != true
            self.yes += said is True and not true
            return said
        return says


# ---------------------------------------------------------------------------
# A list
# ---------------------------------------------------------------------------

COUNTS = ("notices", "questions", "silent", "wrong", "wrong_yes", "mended", "misled")


class Played(NamedTuple):
    """`asks` with one reviewer over a list: by draw and then by copy of the reviewer what it
    decides right after the first quarter, and over them all what it took. `mended` are the
    notices where the questions put the answer right, and `misled` those where they took it
    away."""
    right: tuple[tuple[int, ...], ...]
    notices: int
    questions: int
    silent: int
    wrong: int
    wrong_yes: int
    mended: int
    misled: int


class List(NamedTuple):
    case: str
    after: int                         # arrivals after the first quarter
    played: dict[str, Played]
    best: F                            # what the best free rule decides right, chosen afterwards
    climbs: F                          # and the rule `asks` takes over from


Job = tuple[material.Case, int]        # a list and a part of the reviewers
Run = tuple[int, int, str, tuple[int, ...]]    # the draw, the copy, which arrivals, and `COUNTS`
Done = tuple[str, list[Any], dict[str, list[Run]]]


def copies(name: str) -> int:
    return 1 if name == KNOWS else plan.REVIEWERS


def run(opened: material.Opened, name: str, draw: int, copy: int) -> Run:
    person = Person(opened.knows, name, (opened.case, draw, copy))
    channel, asks = material.Heard(opened.year, draw), play.Asks(opened, draw, person)
    right = channel.agreed(loop.play(opened.field, channel, play.let_through(asks),
                                     plan.NO_LIMIT).gave)
    was: Counter[str] = Counter()
    for key, times in play.came_to(opened, asks.log).items():
        was[key.rpartition("|")[2]] += times
    return draw, copy, right, (channel.times, len(person.about), person.silent, person.wrong,
                               person.yes, was["01"], was["10"])


def one(job: Job) -> Done:
    """Some reviewers over a list, in every draw. The second thing said is what fixes its
    history."""
    case, part = job
    history = RM.load(case.path)
    opened = material.Opened(history)
    return case.case, RM.row(history), {
        name: [run(opened, name, d, c) for d in plan.DRAWS for c in range(copies(name))]
        for name in list(REVIEWERS)[part::PARTS]}


def gathered(name: str, runs: Sequence[Run], later: int) -> Played:
    by = {(d, c): (int(right, 16) & later).bit_count() for d, c, right, _ in runs}
    return Played(tuple(tuple(by[d, c] for c in range(copies(name))) for d in plan.DRAWS),
                  *(sum(x) for x in zip(*(r[3] for r in runs))))


def a_list(read: rows.Read, runs: dict[str, list[Run]]) -> List:
    return List(read.case, read.later.bit_count(),
                {name: gathered(name, runs[name], read.later) for name in REVIEWERS},
                *beside(read))


def beside(read: rows.Read) -> tuple[F, F]:
    """What the committed runs say of the free rules. No free rule is played here."""
    return read.right(read.best()) or F(0), read.right(Arm(CLIMBS)) or F(0)


# ---------------------------------------------------------------------------
# What is counted
# ---------------------------------------------------------------------------

def right(x: List, name: str) -> F:
    some = [r for row in x.played[name].right for r in row]
    return F(sum(some), x.after * len(some))


def lead(x: List, name: str) -> F:
    return right(x, name) - x.best


def costs(x: List, name: str, than: str = KNOWS) -> F:
    """What `asks` loses on a list where this reviewer replies and not that one."""
    return right(x, than) - right(x, name)


def typical(some: Iterable[F]) -> F | None:
    got = list(some)
    return median(got) if got else None


def leads(lists: Sequence[List], name: str) -> dict[str, int]:
    return rows.signs(lead(x, name) for x in lists)


def a_run(lists: Sequence[List], name: str, what: str) -> F:
    """One of `COUNTS`, a run of every list."""
    return F(sum(getattr(x.played[name], what) for x in lists),
             len(plan.DRAWS) * copies(name))


def arrivals_lost(lists: Sequence[List], name: str) -> F:
    """What a reviewer costs over all the lists together, in arrivals a run."""
    return sum((costs(x, name) * x.after for x in lists), F(0))


def each_failure(lists: Sequence[List], name: str) -> F | None:
    """The same, for each question that came to nothing or to a wrong reply."""
    failed = a_run(lists, name, "silent") + a_run(lists, name, "wrong")
    return arrivals_lost(lists, name) / failed if failed else None


def ge(x: F | None, line: F | int) -> bool:
    return x is not None and x >= line


def part(some: dict[str, int], *names: str) -> F | None:
    of = sum(some.values())
    return F(sum(some[n] for n in names), of) if of else None


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

HALF, THREE_FIFTHS, TENTH, HALF_A_POINT, TIMES = F(1, 2), F(3, 5), F(1, 10), F(1, 200), 5


def clauses(lists: Sequence[List]) -> list[dict[str, Any]]:
    silent, wrong, admits, half, fifth = (
        leads(lists, name) for name in (SILENT, WRONG, ADMITS, SILENT_2, WRONG_5))
    lower = rows.signs(costs(x, WRONG, SILENT) for x in lists)
    a_silence, a_mistake = each_failure(lists, SILENT), each_failure(lists, WRONG)
    together = arrivals_lost(lists, FAILS)
    apart = arrivals_lost(lists, SILENT) + arrivals_lost(lists, WRONG)
    has_to = typical(costs(x, GUESSES, FAILS) for x in lists)
    alone = rows.signs(right(x, GUESSES) - x.climbs for x in lists)

    def keeps(some: dict[str, int]) -> bool:
        return ge(part(some, "above"), HALF)
    return [
        {"clause": "D1", "what": "not knowing one file in four does not take the lead away by "
         "itself: the program ends above every free rule on half of the lists", "lists": silent,
         "holds": keeps(silent)},
        {"clause": "D2", "what": "nor does being wrong at the files where the signed reviewer is",
         "lists": wrong, "holds": keeps(wrong)},
        {"clause": "D3", "what": "but being wrong leaves the program above every free rule on fewer "
         "lists than not knowing does (the bet)", "not_knowing": silent["above"],
         "being_wrong": wrong["above"], "holds": silent["above"] > wrong["above"]},
        {"clause": "D4", "what": "being wrong costs more: the program ends lower than with whoever "
         "does not know on three lists in five", "lists": lower,
         "over": typical(costs(x, WRONG, SILENT) for x in lists),
         "holds": ge(part(lower, "above"), THREE_FIFTHS)},
        {"clause": "D5", "what": "a wrong reply costs five times what no reply does, in arrivals "
         "and over all the lists together", "no_reply": a_silence, "a_wrong_reply": a_mistake,
         "holds": bool(a_silence is not None and a_mistake and a_mistake > 0
                       and a_mistake >= TIMES * a_silence)},
        {"clause": "D6", "what": "together they cost more than the two apart, over all the lists",
         "together": together, "apart": apart, "holds": together > apart},
        {"clause": "D7", "what": "to say that one does not know where one would have been wrong "
         "gives the lead back: above every free rule on half of the lists", "lists": admits,
         "holds": keeps(admits)},
        {"clause": "D8", "what": "to have to answer costs more than either: with whoever guesses "
         "at what they do not know the program ends half a point lower than with whoever says so, "
         "on the typical list", "over": has_to, "holds": ge(has_to, HALF_A_POINT)},
        {"clause": "D9", "what": "and it could not be left alone with them: below `climbs` on more "
         "than a tenth of the lists", "lists": alone,
         "holds": (part(alone, "below") or F(0)) > TENTH},
        {"clause": "D10", "what": "not knowing half of the files does not take the lead away either",
         "lists": half, "holds": keeps(half)},
        {"clause": "D11", "what": "being wrong at one in five does, by itself: above every free "
         "rule on fewer than half of the lists", "lists": fifth,
         "holds": bool(lists) and not keeps(fifth)}]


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

def with_one(x: List, copy: int) -> List:
    """The list as each draw's copy of that number leaves it."""
    return x._replace(played={a: p._replace(right=tuple((row[min(copy, len(row) - 1)],)
                                                        for row in p.right))
                              for a, p in x.played.items()})


def tables(lists: Sequence[List]) -> dict[str, Any]:
    def reviewer(name: str) -> dict[str, Any]:
        return {"right": typical(right(x, name) for x in lists), "leads": leads(lists, name),
                "lead": typical(lead(x, name) for x in lists),
                "beside_climbs": rows.signs(right(x, name) - x.climbs for x in lists),
                "costs": typical(costs(x, name) for x in lists),
                "costs_on": rows.signs(costs(x, name) for x in lists),
                "arrivals_lost": arrivals_lost(lists, name),
                "each_failure": each_failure(lists, name),
                **{what: a_run(lists, name, what) for what in COUNTS}}
    if not lists:
        return {}
    one_by_one = [[with_one(x, c) for x in lists] for c in range(plan.REVIEWERS)]
    return {"reviewers": {name: reviewer(name) for name in REVIEWERS},
            "above_by_copy": {name: [leads(some, name)["above"] for some in one_by_one]
                              for name in REVIEWERS},
            "clauses_by_copy": [{c["clause"]: c["holds"] for c in clauses(some)}
                                for some in one_by_one],
            "lead_by_list": {x.case: {name: lead(x, name) for name in REVIEWERS} for x in lists}}


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def as_committed(read: rows.Read, runs: dict[str, list[Run]]) -> bool:
    """Whether the two reviewers the plan signed leave the very runs the stage wrote."""
    for name in SIGNED:
        then = {(r["draw"], r["copy"]): (r["right"], r["notices"], r["replies"], r["silent"],
                                         r["wrong"])
                for row in read.runs[Arm(ASKS, name)] for r in row}
        if then != {(d, c): (right_, *some[:4]) for d, c, right_, some in runs[name]}:
            return False
    return True


def checked(reads: Sequence[rows.Read], runs: dict[str, dict[str, list[Run]]],
            fixed: dict[str, list[list[Any]]], want: dict[str, list[Any]]) -> list[dict[str, Any]]:
    some = {
        "with the reviewer who knows and the one who fails, every run is the one the stage wrote":
            [r.case for r in reads if r.case not in runs or not as_committed(r, runs[r.case])],
        "each history is the one the record fixes":
            [r.case for r in reads if any(x != want[r.case] for x in fixed.get(r.case, [None]))]}
    return [{"gate": k, "what": what, "passes": bool(reads) and not part_, "lists": len(reads),
             "part": part_} for k, (what, part_) in enumerate(some.items(), 1)]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def kept_as(x: List) -> dict[str, Any]:
    """A list as numbers. What the free rules did there stays in the stage's runs."""
    return {"case": x.case, "after": x.after,
            "played": {a: [[list(row) for row in p.right], *p[1:]] for a, p in x.played.items()}}


def back(x: dict[str, Any], read: rows.Read) -> List:
    return List(x["case"], x["after"], {
        a: Played(tuple(map(tuple, rows_)), *counts) for a, (rows_, *counts) in x["played"].items()},
        *beside(read))


def record_of(gate: dict[str, Any], passed: list[dict[str, Any]], held: Sequence[List],
              development: Sequence[List]) -> dict[str, Any]:
    def said(lists: Sequence[List]) -> dict[str, Any]:
        return {"expectation": plain(clauses(lists)), "turns_without": turning(lists),
                "readings": plain(tables(lists)), "lists": [kept_as(x) for x in lists]}
    return {
        "_env": environment(questions=plan.QUESTIONS, weighs=plan.WEIGHS, draws=list(plan.DRAWS),
                            copies=plan.REVIEWERS, development=len(development)),
        "what": "what each of the reviewer's two failures, not knowing and being wrong, costs the "
                "program that asks, apart and together",
        "plan": str(plan.PLAN), "gate": gate,
        "provenance": "POST-RUN: written after the verdicts, by someone who knew them. The "
                      "reviewers and the clauses were written on the 69 lists of the rehearsal, "
                      "and read on the 28 of the rows",
        "surface": "the arrivals after the first quarter",
        "closed": str(plan.RUNS_PATH.relative_to(plan.OUT.parent)),
        "gates": passed, "adjudicates": False, "played": list(Played._fields),
        **said(held), "development": said(development)}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def the_28(now: Sequence[rows.Read]) -> list[material.Case]:
    """The lists of the rows. The stage has played them, and nothing of them is unseen but what
    these reviewers do."""
    return [material.Case(material.NEW, r.case, plan.HISTORIES / file_of(r.case)) for r in now]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Which of the reviewer's two failures costs the "
                                             "program its lead (POST-RUN, free).")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--dry-run", action="store_true",
                     help="run the gates, print only whether each passed; writes nothing")
    how.add_argument("--development", action="store_true",
                     help="print the clauses on the 69 lists of the rehearsal; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"real_asking/failures.py writes {RECORD}")
    now, then = score.committed()
    cases = material.spent() + ([] if args.development else the_28(now))
    if missing := [c.case for c in cases if not c.path.exists()]:
        sys.exit(f"\nREFUSED: {len(missing)} of {len(cases)} histories are not here. Nothing was "
                 "written.\n")
    reads = {r.case: r for r in (then if args.development else [*then, *now])}
    runs: dict[str, dict[str, list[Run]]] = {}
    fixed: dict[str, list[list[Any]]] = {}
    jobs = [(c, k) for c in sorted(cases, key=lambda c: -c.path.stat().st_size)
            for k in range(PARTS)]
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS, maxtasksperchild=6) as pool:
        for case, row, got in pool.imap_unordered(one, jobs, chunksize=1):
            runs.setdefault(case, {}).update(got)
            fixed.setdefault(case, []).append(row)
    population = json.loads(plan.POPULATION_PATH.read_text())
    passed = checked(list(reads.values()), runs, fixed, {
        r[0]: r for r in (*population["new"], *population["rehearsed"])})
    for g in passed:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in passed):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    development = [a_list(r, runs[r.case]) for r in then]
    if args.development:
        turns = turning(development)
        for c in clauses(development):
            print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}  "
                  f"{json.dumps(plain({k: v for k, v in c.items() if k != 'what'}))}"
                  f"  otherwise without: {turns[c['clause']]}")
        print(json.dumps(plain(tables(development)), indent=1))
        return 0
    out = record_of(gate, passed, [a_list(r, runs[r.case]) for r in now], development)
    RECORD.write_text(dumps(out) + "\n")
    for c in out["expectation"]:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {RECORD}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
