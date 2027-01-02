"""
WHETHER THE COMPLAINTS OF THE FIRST QUARTER SAY WHERE ASKING PAYS.
`FINDINGS_REAL_ASKING.md` cut its 28 lists in halves once the rows were known: asked of somebody who
fails, the program led on 9 of the 14 that had brought most complaints, and on 4 of the others. A cut
looked for afterwards may be luck. The 69 lists of the rehearsal had been played with the same
programs and nobody had cut them. So: was it there too, and would it tell a plan where to ask? Opened
at Sergi's word on 2027-01-02. Free. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**No run is played.** Everything comes from `runs.json.gz`, and no history is needed.

**The signal** is the share of a list's first quarter that went to the wrong owner, as a deployment
would put it: the complaints that `climbs` heard there, doubled, since the channel speaks for half of the
wrong ones, over the arrivals of that quarter. It is the median over the three draws. `asks` takes over
from `climbs` at that point and not before, so nothing of what it does is in the signal.

**The line** is 1/10. A list at it or above is **marked**. It is the line `real_births/early.py` had used
on other lists, and it was kept here because it parts the 28 well: see below.

**Where asking pays** is `AK-d`'s unit: with the reviewer who fails, `asks` decides more right after the
first quarter than each of the nine free rules. A list's **lead** is how much more than the best of them.
`AK-a`'s is the same with whoever always knows.

**What it costs** is the questions. `pair` is the free rule that a deployment would have chosen
beforehand, and what asking earns over it is counted in arrivals, over all the lists of a side together.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. the complaints of each first quarter, rebuilt from what `climbs` decided there and from the
     channel's seed, are the ones the record keeps, in the three draws;
  2. `AK-a` and `AK-d` come back on the 28 as `score.json` has them, list by list, and on the 69 as it
     counts them.
It refuses to write if any gate fails, and while `PLAN_REAL_ASKING.md` is unsigned. `--dry-run` runs
them, prints only whether each passed, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**The development set** is the 28 lists of the rows, and the clauses read the 69 of the rehearsal. It is
the other way round from every reading before this one, because the cut was seen on the 28. A share over
nothing fails the clause that reads it.

  P1. **The share puts the lists in order.** Of the pairs of a list where asking pays and one where it
      does not, it is higher on the first in 3/5 or more, a tie counting for half.
  P2. **Asking pays more often on the marked lists** (the bet): the share of them where it does is 1/5
      or more above the share of the others.
  P3. **The typical marked list has a lead**, of 1/200 or more.
  P4. **The typical list of the others has none.**
  P5. **A question is worth twice as much there**, or more, in arrivals over `pair`. Where it loses on
      the others, it is enough that it earns something on these.
  P6. **To ask on the marked lists alone keeps what asking earns**: 9/10 or more of the arrivals it gains
      over `pair` on all of them, for 3/4 of the questions or fewer.
  P7. **It says so too where the reviewer always knows**: the gap of P2 is 1/10 or more.
  P8. **It is the complaints and not the size.** How many arrivals a list has, how many files and how
      many lines at the start each put the lists in order worse than the share does.
  P9. **One draw is enough.** Marked by the complaints of any one of the three draws alone, as a
      deployment would hear them, the gap of P2 is 1/10 or more.

**On the development set** all nine hold, and only P6 turns on a list. 18 of the 28 are marked:
- P1: 0.718 of the pairs;
- P2: 11 of 18, and 2 of 10;
- P3: 0.0111, and P4: 0.0078 below;
- P5: 0.25 arrivals a question, and on the others it loses 0.04;
- P6: 1.08 of what it gains, for 0.69 of the questions;
- P7: 13 of 18, and 5 of 10;
- P8: 0.60, 0.49 and 0.44;
- P9: gaps of 0.32, 0.47 and 0.38.

**They say little by themselves**, since all of this was chosen with the 28 in view. The record's cut was
one of five that were tried. The line was tried at 3/40, 1/10 and 3/20, and the signal as a count of
complaints and as a share.

**The drafter's account.** A list that gets one file in ten wrong is in the middle of a change, and each
complaint stands for other files that went with it. There is something to find out, so a question is
worth putting. On a quieter list a complaint is mostly about one file. The free rules see to that
already, and a wrong reply spoils as much as it does anywhere.
- **Trusted most**: P5 and P1.
- **Trusted least**: P6 and P4. Marked lists ask more, and they may ask more than three quarters.
- **P2 is the bet**: it is the cut the record gives as a lead, in the unit it was read in.
- **It should shrink.** What was chosen on 28 lists gives less on others, and on the 69 asking pays more
  often to begin with.

**What the drafter had seen of the 69.** That asking somebody who fails pays on 38, and somebody who
knows on 52: with 38, P2 asks for 22 of the marked ones at least. On 37 of them, by name, some figure of
what asking was worth, read while the plan was closed and for `failures.py`. And from a count that reads
no result, made before these clauses were fixed, that 33 are marked and 36 are not. Nobody had set the
share beside the lead on any of them. **The 69 had set the program**: its numbers were chosen on 32 of them, and the
other 37 are read apart.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN**: written after the verdicts, by someone who knew them. No signed row moves, and nothing
here is a calibration event.

Usage:  python3 -m real_asking.early --dry-run           # the gates; writes nothing
        python3 -m real_asking.early --development       # the clauses on the 28 lists
        PYTHONHASHSEED=0 python3 -m real_asking.early    # seconds
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from statistics import median
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift import material as RM
from real_drift.early import plain

from . import plan, rows, score
from .play import ASKS, CHECKS, CLIMBS, FAILS, HEARS_ALL, KNOWS, PAIR, Arm

RECORD = plan.OUT / "early.json"
LINE = F(1, 10)                        # of the first quarter, decided wrong
OTHER_LINES = (F(3, 40), F(3, 20), F(1, 5))
SIZES = ("arrivals", "files", "lines")
OVER = (PAIR, CLIMBS, CHECKS, HEARS_ALL)


class List(NamedTuple):
    case: str
    group: str
    arrivals: int
    files: int
    lines: int
    heard: tuple[int, ...]             # complaints of the first quarter, by draw
    lead: dict[str, F]                 # of `asks` over the best free rule, by reviewer
    over: dict[str, F]                 # with the one who fails, over some rule, a run's arrivals
    questions: F                       # and what it asks, a run

    def wrong(self, draw: int | None = None) -> F:
        """The share of the first quarter that went wrong, as the complaints put it."""
        some = median(self.heard) if draw is None else self.heard[draw]
        return F(some) / (F(plan.COVERAGE) * (self.arrivals // plan.QUARTER))


def a_list(r: rows.Read) -> List:
    asks = Arm(ASKS, FAILS)
    after = r.later.bit_count()
    return List(r.case, r.group, r.n, r.of["files"], r.of["lines"], tuple(r.of["notices"]),
                {who: r.over(Arm(ASKS, who), None) for who in (KNOWS, FAILS)},
                {b.program: r.over(asks, b) * after
                 for b in (Arm(PAIR), Arm(CLIMBS), Arm(CHECKS, FAILS), Arm(HEARS_ALL))},
                r.each(asks, "replies"))


# ---------------------------------------------------------------------------
# What is read of them
# ---------------------------------------------------------------------------

Signal = Callable[[List], "F | int"]


def share(x: List) -> F:
    return x.wrong()


def marked(lists: Iterable[List], line: F = LINE, draw: int | None = None) -> list[List]:
    return [x for x in lists if x.wrong(draw) >= line]


def others(lists: Iterable[List], line: F = LINE, draw: int | None = None) -> list[List]:
    return [x for x in lists if x.wrong(draw) < line]


def pays(x: List, who: str = FAILS) -> bool:
    return x.lead[who] > 0


def how_often(lists: Sequence[List], who: str = FAILS) -> F | None:
    return F(sum(pays(x, who) for x in lists), len(lists)) if lists else None


def typical(some: Iterable[F]) -> F | None:
    some = list(some)
    return F(median(some)) if some else None


def order(lists: Iterable[List], signal: Signal, who: str = FAILS) -> F | None:
    """Of the pairs of a list where asking pays and one where it does not, those where the signal is
    higher on the first. One half is chance."""
    some = list(lists)
    yes, no = ([signal(x) for x in some if pays(x, who) is side] for side in (True, False))
    won = sum(2 * (a > b) + (a == b) for a in yes for b in no)
    return F(won, 2 * len(yes) * len(no)) if yes and no else None


def gap(lists: Sequence[List], who: str = FAILS, line: F = LINE, draw: int | None = None) -> F | None:
    """How much more often asking pays on the marked lists."""
    a, b = (how_often(side(lists, line, draw), who) for side in (marked, others))
    return None if a is None or b is None else a - b


def earned(lists: Iterable[List], rule: str = PAIR) -> F:
    """Arrivals decided right over a rule, a run of each list, all together."""
    return sum((x.over[rule] for x in lists), F(0))


def asked(lists: Iterable[List]) -> F:
    return sum((x.questions for x in lists), F(0))


def a_question(lists: Sequence[List], rule: str = PAIR) -> F | None:
    """What one is worth, in arrivals over a rule."""
    return earned(lists, rule) / asked(lists) if asked(lists) else None


# ---------------------------------------------------------------------------
# What was expected
# ---------------------------------------------------------------------------

def clauses(lists: Sequence[List]) -> list[dict[str, Any]]:
    there, rest = marked(lists), others(lists)
    sizes = {k: order(lists, lambda x, k=k: getattr(x, k)) for k in SIZES}
    by_share, draws = order(lists, share), [gap(lists, draw=d) for d in plan.DRAWS]
    a, b = a_question(there), a_question(rest)
    gains, questions = earned(lists), asked(lists)
    kept = earned(there) / gains if gains > 0 else None
    spent = asked(there) / questions if questions else None
    ge = lambda x, line: x is not None and x >= line                        # noqa: E731
    return [
        {"clause": "P1", "what": "the share puts the lists in order", "pairs": by_share,
         "line": F(3, 5), "holds": ge(by_share, F(3, 5))},
        {"clause": "P2", "what": "asking pays more often on the marked lists", "bet": True,
         "marked": how_often(there), "others": how_often(rest), "gap": gap(lists), "line": F(1, 5),
         "holds": ge(gap(lists), F(1, 5))},
        {"clause": "P3", "what": "the typical marked list has a lead",
         "median": (m := typical(x.lead[FAILS] for x in there)), "line": F(1, 200),
         "holds": ge(m, F(1, 200))},
        {"clause": "P4", "what": "the typical list of the others has none",
         "median": (n := typical(x.lead[FAILS] for x in rest)), "line": F(0),
         "holds": n is not None and n <= 0},
        {"clause": "P5", "what": "a question is worth twice as much on the marked lists",
         "marked": a, "others": b, "holds": None not in (a, b) and a > 0 and a >= 2 * b},
        {"clause": "P6", "what": "asking there alone keeps what asking earns, for fewer questions",
         "earned": kept, "questions": spent, "lines": [F(9, 10), F(3, 4)],
         "holds": ge(kept, F(9, 10)) and spent is not None and spent <= F(3, 4)},
        {"clause": "P7", "what": "it says so too where the reviewer always knows",
         "marked": how_often(there, KNOWS), "others": how_often(rest, KNOWS),
         "gap": gap(lists, KNOWS), "line": F(1, 10), "holds": ge(gap(lists, KNOWS), F(1, 10))},
        {"clause": "P8", "what": "no size puts the lists in order as well", "share": by_share,
         "sizes": sizes, "holds": by_share is not None
            and all(v is not None and v < by_share for v in sizes.values())},
        {"clause": "P9", "what": "one draw is enough", "gaps": draws, "line": F(1, 10),
         "holds": all(ge(x, F(1, 10)) for x in draws)}]


def turning(lists: Sequence[List]) -> dict[str, list[str]]:
    """The lists without which a clause would have come out otherwise."""
    said = {c["clause"]: c["holds"] for c in clauses(lists)}
    out: dict[str, list[str]] = {k: [] for k in said}
    for k, x in enumerate(lists):
        for c in clauses([*lists[:k], *lists[k + 1:]]):
            if c["holds"] != said[c["clause"]]:
                out[c["clause"]].append(x.case)
    return out


# ---------------------------------------------------------------------------
# What no clause reads
# ---------------------------------------------------------------------------

def one_side(lists: Sequence[List]) -> dict[str, Any]:
    return {"lists": len(lists),
            "ahead": {who: sum(pays(x, who) for x in lists) for who in (KNOWS, FAILS)},
            "lead": {who: typical(x.lead[who] for x in lists) for who in (KNOWS, FAILS)},
            "ahead_of": {b: sum(x.over[b] > 0 for x in lists) for b in OVER},
            "earned_over": {b: earned(lists, b) for b in OVER}, "questions": asked(lists),
            "a_question": {b: a_question(lists, b) for b in (PAIR, CLIMBS)}}


def parted(lists: Sequence[List], line: F = LINE, draw: int | None = None) -> dict[str, Any]:
    return {"marked": one_side(marked(lists, line, draw)), "others": one_side(others(lists, line, draw)),
            "gap": {who: gap(lists, who, line, draw) for who in (KNOWS, FAILS)}}


def by_count(lists: Sequence[List]) -> dict[str, Any]:
    """The cut the record gave: in halves, by how many complaints the first draw brought."""
    middle = F(median(x.heard[0] for x in lists)) if lists else F(0)
    return {"middle": middle,
            "fewer": one_side([x for x in lists if x.heard[0] < middle]),
            "as_many_or_more": one_side([x for x in lists if x.heard[0] >= middle])}


def in_thirds(lists: Sequence[List]) -> list[dict[str, Any]]:
    """Of the lists in the order of their share, the lowest third first."""
    some = sorted(lists, key=lambda x: (share(x), x.case))
    cut = [len(some) * k // 3 for k in range(4)]
    return [{"from": share(part[0]), "to": share(part[-1]), **one_side(part)}
            for a, b in zip(cut, cut[1:]) if (part := some[a:b])]


def tables(lists: Sequence[List]) -> dict[str, Any]:
    groups = defaultdict(list)
    for x in lists:
        groups[x.group].append(x)
    signals: dict[str, Signal] = {"share": share, "complaints": lambda x: F(median(x.heard)),
                                  **{k: lambda x, k=k: getattr(x, k) for k in SIZES}}
    return {"at_the_line": parted(lists),
            "at_other_lines": {str(line): parted(lists, line) for line in OTHER_LINES},
            "in_halves_by_complaints": by_count(lists), "in_thirds": in_thirds(lists),
            "order": {who: {k: order(lists, f, who) for k, f in signals.items()}
                      for who in (KNOWS, FAILS)},
            "by_draw": [parted(lists, draw=d) for d in plan.DRAWS],
            "by_group": {k: {"clauses": clauses(v), **parted(v)} for k, v in sorted(groups.items())}
            if len(groups) > 1 else {}}


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def heard_again(r: rows.Read) -> list[int]:
    """The complaints of the first quarter, by draw: what `climbs` got wrong there, where the
    channel spoke."""
    quarter, out = r.n // plan.QUARTER, []
    for d, (row,) in enumerate(r.bits[Arm(CLIMBS), "right"]):
        speaks = RM.heard(r.case, plan.DRAWS[d], r.n)
        out.append(sum(speaks[j] and not row >> (r.n - 1 - j) & 1 for j in range(quarter)))
    return out


def as_scored(now: Sequence[rows.Read], then: Sequence[rows.Read], closed: dict[str, Any]
              ) -> list[str]:
    """Where `AK-a` or `AK-d` does not come back: list by list on the 28, in all on the 69."""
    columns = closed["by_list"]["columns"]
    want = {x[0]: dict(zip(columns, x)) for x in closed["by_list"]["lists"]}
    rows_ = {"AK-a": KNOWS, "AK-d": FAILS}
    out = [r.case for r in now if r.case not in want or any(
        rows.said(a_list(r).lead[who]) != want[r.case][k] for k, who in rows_.items())]
    whole = closed["readings"]["the_rehearsal"]["rows"]
    return out + [k for k, who in rows_.items()
                  if whole[k]["lists"] != sum(pays(a_list(r), who) for r in then)]


def checked(now: Sequence[rows.Read], then: Sequence[rows.Read], closed: dict[str, Any]
            ) -> list[dict[str, Any]]:
    every = [*now, *then]
    some = {"the complaints of each first quarter are the ones the record keeps":
                [r.case for r in every if heard_again(r) != list(r.of["notices"])],
            "AK-a and AK-d come back as the stage scored them": as_scored(now, then, closed)}
    return [{"gate": k, "what": what, "passes": bool(now) and bool(then) and not part,
             "lists": len(every), "part": part} for k, (what, part) in enumerate(some.items(), 1)]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def kept(x: List) -> dict[str, Any]:
    return x._asdict() | {"wrong": x.wrong()}


def record_of(gate: dict[str, Any], passed: list[dict[str, Any]], held: Sequence[List],
              development: Sequence[List]) -> dict[str, Any]:
    def said(lists: Sequence[List]) -> dict[str, Any]:
        return {"expectation": plain(clauses(lists)), "turns_without": turning(lists),
                "readings": plain(tables(lists)), "lists": plain([kept(x) for x in lists])}
    return {
        "_env": environment(line=str(LINE), draws=list(plan.DRAWS), copies=plan.REVIEWERS,
                            development=len(development)),
        "what": "whether the complaints of a list's first quarter say where it pays to ask whoever "
                "complains",
        "plan": str(plan.PLAN), "gate": gate,
        "provenance": "POST-RUN: written after the verdicts, by someone who knew them. The clauses "
                      "were written on the 28 lists of the rows, where the cut had been seen, and "
                      "read on the 69 of the rehearsal",
        "surface": "the arrivals after the first quarter; the signal reads that quarter alone",
        "closed": str(plan.RUNS_PATH.relative_to(plan.OUT.parent)),
        "gates": passed, "adjudicates": False, **said(held), "development": said(development)}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Whether the complaints of the first quarter say where "
                                             "asking pays (POST-RUN, free).")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--dry-run", action="store_true",
                     help="run the gates, print only whether each passed; writes nothing")
    how.add_argument("--development", action="store_true",
                     help="print the clauses on the 28 lists of the rows; writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"real_asking/early.py writes {RECORD}")
    now, then = score.committed()
    development = [a_list(r) for r in now]
    if args.development:
        turns = turning(development)
        for c in clauses(development):
            print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}  "
                  f"{json.dumps(plain({k: v for k, v in c.items() if k != 'what'}))}"
                  f"  otherwise without: {turns[c['clause']]}")
        return 0
    passed = checked(now, then, json.loads((plan.OUT / "score.json").read_text()))
    for g in passed:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in passed):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    out = record_of(gate, passed, [a_list(r) for r in then], development)
    RECORD.write_text(dumps(out) + "\n")
    for c in out["expectation"]:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {RECORD}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
