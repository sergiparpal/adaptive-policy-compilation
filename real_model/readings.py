"""
THE READINGS OF `OM-g` (`PLAN_REAL_MODEL.md` §9), from the record of the runs and the
session's alone. **It reads no history, and adjudicates nothing.**
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from statistics import median
from typing import Any, Callable, Iterable, Sequence

from model_drift.run import priced
from model_edit.run import attempts_in

from . import plan, rows
from .plan import CLIMBS, FREE, LINE, MODEL_ARM, REFERENCE, UNTOUCHED
from .rows import said

# What a right answer was, by the first of these that it is.
KINDS = ("the file alone", "its own folder", "the line that had decided it",
         "another folder above it", "none of them")
# Two programs that no row reads, in the model's place.
OWN, NEVER_ERRS = "own folder", "never errs"
# By whose doing the model's later arrivals go wrong.
WIDE, NARROW = "an answer that was too wide", "an answer that was too narrow"
REFUSED, MOVE = "a notice whose answers were refused or unreadable", "climbs' move, elsewhere"
UNSAID = "a change that nobody had named"
DOING = (WIDE, NARROW, REFUSED, MOVE, UNSAID)

Lists = Sequence[dict[str, Any]]


def mid(xs: Iterable[Any]) -> float | None:
    xs = [x for x in xs if x is not None]
    return said(F(median(xs))) if xs else None


def part(a: int, b: int) -> float | None:
    return said(F(a, b)) if b else None


def by_list(lists: Lists) -> dict[str, Any]:
    """What each flagged list brings to the rows."""
    arms = [UNTOUCHED, *FREE, MODEL_ARM, REFERENCE, OWN, NEVER_ERRS]
    out = []
    for x in lists:
        if "right" in x:
            s = rows.standing(x)
            out.append([x["case"], x["arrivals"], s.of, x["notices"][plan.DRAW], len(x["asked"]),
                        *(s.right[a] for a in arms), said(s.exact)])
    return {"columns": ["case", "arrivals", "after the first quarter", "notices in it", "asked",
                        *arms, "OM-e"], "lists": out}


def quarters(x: dict[str, Any]) -> list[int]:
    n = x["arrivals"]
    ends = [n * k // plan.QUARTER for k in range(plan.QUARTER + 1)]
    return [((1 << b - a) - 1) << n - b for a, b in zip(ends, ends[1:])]


def arms(some: Lists) -> dict[str, Any]:
    """Every arm: what it decides right after the first quarter, by quarter and over the year."""
    out = {}
    for arm in (UNTOUCHED, *FREE, MODEL_ARM, REFERENCE, OWN, NEVER_ERRS):
        def of(among: Callable[[dict[str, Any]], int]) -> float | None:
            return mid(F((int(x["right"][arm], 16) & among(x)).bit_count(), among(x).bit_count())
                       for x in some)
        out[arm] = {"decided_right": of(rows.later),
                    "by_quarter": [of(lambda x: quarters(x)[q]) for q in range(plan.QUARTER)],
                    "the_year": of(lambda x: (1 << x["arrivals"]) - 1)}
    return out


def against(some: Sequence[rows.Standing]) -> dict[str, Any]:
    """The model beside each arm alone, and how often each was the best of the free ones."""
    out: dict[str, Any] = {}
    for arm in (UNTOUCHED, *FREE, REFERENCE, OWN, NEVER_ERRS):
        gain = [s.less(MODEL_ARM, arm) for s in some]
        out[arm] = {"above": sum(x > 0 for x in gain), "level": sum(x == 0 for x in gain),
                    "below": sum(x < 0 for x in gain), "median": mid(gain),
                    "least": said(min(gain)), "most": said(max(gain))}
    # after the fact, the plainest first among those level
    best = Counter(max((UNTOUCHED, *FREE), key=lambda a: s.right[a]) for s in some)
    less = [s.less(MODEL_ARM, max((UNTOUCHED, *FREE), key=lambda a: s.right[a])) for s in some]
    return {"each": out, "the_best_free_arm": dict(best.most_common()),
            "less_the_best_free_arm": mid(less)}


def answers(some: Lists) -> dict[str, Any]:
    """What a right answer was, and how often each named it; how the model errs."""
    all_ = [a for x in some for a in x["asked"]]
    kinds = {}
    for kind in KINDS:
        these = [a for a in all_ if a["right_was"] == kind]
        kinds[kind] = {"notices": len(these), "of_all": part(len(these), len(all_))} | {
            who: part(sum(a[key] for a in these), len(these)) for who, key in (
                (MODEL_ARM, "exact"), (LINE, "line_exact"), (OWN, "folder_exact"),
                ("climbs' move", "move_exact"))}
    bad = [a for a in all_ if a["tries"] and not a["exact"]]
    how = Counter("both" if a["too_many"] and a["too_few"] else "too wide" if a["too_many"]
                  else "too narrow" if a["too_few"] else "not the first" for a in bad)
    cost: Counter[str] = Counter()
    for x in some:
        cost.update(x["costs"])
    return {"notices": len(all_), "nobody_owns_the_file": sum(a["nobody"] for a in all_),
            "exact": {who: part(sum(a[key] for a in all_), len(all_)) for who, key in (
                (MODEL_ARM, "exact"), (LINE, "line_exact"), (OWN, "folder_exact"),
                ("climbs' move", "move_exact"))},
            "what_was_right": kinds, "no_answer_to_weigh": sum(not a["tries"] for a in all_),
            "wrong_answers": dict(how),
            "files_too_many": mid(a["too_many"] for a in bad if a["too_many"]),
            "files_too_few": mid(a["too_few"] for a in bad if a["too_few"]),
            "later_arrivals_wrong_by": {k: cost[k] for k in DOING}}


def check(some: Lists) -> dict[str, Any]:
    all_ = [a for x in some for a in x["asked"]]
    first = [a for a in all_ if a["refused_for"]]
    second = [a for a in first if a["tries"] > 1]
    return {"first_answers": sum(a["tries"] > 0 for a in all_), "refused": len(first),
            "refused_by": dict(Counter(a["refused_for"] for a in first)),
            "refused_and_exact": sum(a["exact"] for a in first),
            "second_answers": len(second), "of_them_taken": sum(a["taken"] == 2 for a in second),
            "of_them_exact": sum(a["second_exact"] for a in second),
            "taken_and_exact": sum((a["taken"] == 1 and a["exact"]) or
                                   (a["taken"] == 2 and a["second_exact"]) for a in all_),
            "taken": sum(a["taken"] > 0 for a in all_),
            "climbs_move_after_an_ask": sum(not a["taken"] for a in all_),
            "climbs_move_past_the_last_ask": sum(
                x["moved"] for x in some if len(x["asked"]) == plan.NOTICES)
            - sum(not a["taken"] for x in some if len(x["asked"]) == plan.NOTICES
                  for a in x["asked"]),
            "runs_that_reached_the_last_ask": sum(len(x["asked"]) == plan.NOTICES for x in some)}


def in_its_place(some: Sequence[rows.Standing]) -> dict[str, Any]:
    """The rows with a program where the model stands."""
    names = {"OM-a": rows.om_a, "OM-b": rows.om_b, "OM-c": rows.om_c, "OM-d": rows.om_d}
    return {who: {name: rows.exactly(of(some, who)) for name, of in names.items()}
            for who in (LINE, OWN, NEVER_ERRS)}


def flag(lists: Lists) -> dict[str, Any]:
    """The room of the lists it takes beside the rest's, in each draw."""
    out = {}
    for d in plan.DRAWS:
        def room(x: dict[str, Any]) -> F:
            among = rows.later(x)
            a, b = ((int(x["draws"][arm][d], 16) & among).bit_count()
                    for arm in (REFERENCE, CLIMBS))
            return F(a - b, among.bit_count())
        both = {"flagged": [room(x) for x in lists if x["flagged"][d]],
                "not flagged": [room(x) for x in lists if not x["flagged"][d]]}
        out[f"draw {d}"] = {name: {"lists": len(xs), "with_room": sum(x >= plan.ROOM for x in xs),
                                   "median": mid(xs)} for name, xs in both.items()}
    return out


def bill(session: dict[str, Any]) -> dict[str, Any]:
    calls = [c for r in session["runs"] for c in r["calls"]]
    tried = attempts_in(calls)
    seconds = [c["seconds"] for c in calls]
    hours = sorted(c["kept_at"] for c in calls)
    return {"calls": len(calls), "attempts": len(tried),
            "refused_for_the_rate": sum(a.get("error") == plan.RATE_LIMITED for a in tried),
            "failed_calls": sum(c["failed"] for c in calls),
            "not_ended_stop": sum(a.get("finish_reason") not in ("stop", None) for a in tried),
            "came_of_them": dict(Counter(c for r in session["runs"] for s in r["steps"]
                                         for c in s["calls"])),
            "tokens_read": sum(a.get("prompt_tokens") or 0 for a in tried),
            "tokens_written": sum(a.get("completion_tokens") or 0 for a in tried),
            "written_a_call": mid(a.get("completion_tokens") for a in tried),
            "dollars_by_the_plans_rates": round(float(priced(tried)), 4),
            "seconds_a_call": mid(map(F, seconds)), "seconds_in_all": round(sum(seconds)),
            "first_and_last_answer": [hours[0], hours[-1]] if hours else None}


def readings(lists: Lists, session: dict[str, Any]) -> dict[str, Any]:
    some = [x for x in lists if "right" in x]
    stand = [rows.standing(x) for x in some]
    long = [s for s, x in zip(stand, some) if x["arrivals"] >= plan.SHORT]
    room = [s for s in stand if s.less(REFERENCE, CLIMBS) >= plan.ROOM]
    return {"arms": arms(some), "the_model_beside_each": against(stand),
            "rows_without_the_arrivals_nobody_owns": rows.tallies(
                [rows.standing(x, owned=True) for x in some]),
            "rows_without_the_short_lists": rows.tallies(long),
            "rows_where_the_reference_has_room": rows.tallies(room),
            "answers": answers(some), "the_check": check(some),
            "programs_in_its_place": in_its_place(stand), "the_flag": flag(lists),
            "bill": bill(session)}
