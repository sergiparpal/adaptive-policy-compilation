"""
STAGE C of `PLAN_REAL_CAPABLE.md` (§9): the rows and the readings. Zero API calls.

It refuses while §0 is unsigned, before it reads or writes anything, and stops while the
session has no record. Then:

  1. the checks;
  2. the kept answers, each held to the digest the record has of it, and each question to
     Stage A's;
  3. the closed session's run of each list again, and at the sample's notices what each
     answer would have moved: whether it is exact, what the check says of it and what it is
     worth over the next 500 arrivals. No answer changes a list;
  4. all of it written down as numbers, a notice at a time, and `CM-a` to `CM-e` and the
     readings of `CM-f` taken from those alone: whoever has the record can count them again;
  5. what is exact worked out again by `plain.py`, and what parts named.

What is exact is `PLAN_REAL_MODEL.md` §3's, and the free rules are `real_model/believe.py`'s:
both are called and not rewritten.

**The records name repositories, and nothing in them** (§5, rule F).

PROVENANCE: PRE-REGISTERED. §0 was signed before either model had been sent a question of the
sample by this plan; the gate is what says so.

    PYTHONHASHSEED=0 python3 -m real_capable.score
"""

from __future__ import annotations

import hashlib
import json
import multiprocessing
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from typing import Any, Callable, Iterable, Iterator, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift import material as RM
from real_drift.play import Field
from real_model import believe, loop, material, run, texts
from real_model import score as om_score
from real_model.believe import Year

from . import plain, plan, questions, sample
from .plan import AGAIN, CAPABLE, KEPT_ARM
from .questions import Key

Patterns = "list[str] | None"          # an answer, or None where nobody could read one
FREE = believe.FREE                    # line, widest, own folder, move, file
PAIR, FORCE = "pair", "the line in force"
Row = dict[str, Any]                   # a notice of the sample, as numbers


# ---------------------------------------------------------------------------
# A list, held once for all that is read of it
# ---------------------------------------------------------------------------

class Held(NamedTuple):
    history: dict[str, Any]
    year: Year
    field: Field
    channel: material.Channel
    force: material.Force


@cache
def held(case: str) -> Held:
    history = RM.load(material.path_of(case))
    year = Year(history)
    field = Field(year)
    _ = field.known                    # worked out once, before anybody forks
    return Held(history, year, field, material.Channel(year), material.Force(year, field))


# ---------------------------------------------------------------------------
# A notice of the sample
# ---------------------------------------------------------------------------

def read_of(region: int, want: int, coming: Counter[int]) -> Row:
    return {"files": region.bit_count(), "exact": region == want,
            "many": (region & ~want).bit_count(), "few": (want & ~region).bit_count(),
            "worth": sum(v for k, v in coming.items() if region >> k & 1)}


def at_a_notice(h: Held, arm: loop.Taken, step: loop.Step, coming: Counter[int],
                answers: dict[str, Any]) -> Row:
    """What each answer and each free rule come to there. The list in force is read here, and
    nothing of it goes back to anybody."""
    n = step.n
    want = (h.force.region(n.j) | 1 << n.k) & step.free
    free, (beyond, got) = believe.answers(arm, step), believe.says(arm, step)
    pattern = h.force.pattern(n.j)
    row: Row = {"arrival": n.j, "nobody": not n.owner, "files": want.bit_count(),
                "can": bool(beyond and got and got.taken), "answers": {}, "free": {}}

    def regions(patterns: Any) -> tuple[int, loop.Try]:
        tried = arm.weigh(n, arm.masked(n, patterns)[1])
        return tried.region & step.free, tried
    for name, patterns in answers.items():
        if patterns is None:
            row["answers"][name] = read_of(0, want, coming) | {"read": False, "passes": None,
                                                               "moves": None}
            continue
        region, tried = regions(patterns)
        row["answers"][name] = read_of(region, want, coming) | {
            "read": True, "passes": tried.taken, "moves": region}
    for name, region in free.items():
        row["free"][name] = read_of(region, want, coming) | {"exact": bool(region)
                                                             and region == want}
    row["free"][PAIR] = row["free"][believe.LINE if row["can"] else believe.WIDEST]
    row["speaks"] = row["can"] or row["free"][believe.WIDEST]["files"] > 1
    row[FORCE] = regions([pattern] if pattern else [])[0] == want
    # Which answers move the same files: said here, because the files are not written down.
    moves = {name: a.pop("moves") for name, a in row["answers"].items()}
    row["same"] = [[a, b] for a in moves for b in moves
                   if a < b and moves[a] is not None and moves[a] == moves[b]]
    return row


def as_text(h: Held, arm: loop.Taken, n: loop.Notice) -> plain.Notice:
    """The same notice as `plain.py` is handed it."""
    known = h.field.known[n.j]
    return plain.Notice(
        h.field.paths[n.k], n.owner, h.year.arrivals[n.j].change,
        [p for k, p in enumerate(h.field.paths) if known >> k & 1],
        [(text, rule.owner) for text, rule in zip(arm.text, arm.rules, strict=True)],
        h.history["versions"])


def parted(row: Row, second: plain.Read, answers: dict[str, Any]) -> list[str]:
    """Who is exact for one of the two readings and not for the other."""
    got = {name: a["exact"] for name, a in row["answers"].items()} | {
        name: row["free"][name]["exact"] for name in FREE} | {FORCE: row[FORCE]}
    again = second.all() | {name: patterns is not None and second.exact(patterns)
                            for name, patterns in answers.items()}
    return [name for name, x in again.items() if got[name] != x]


class Done(NamedTuple):
    rows: list[Row]
    problems: list[str]
    parted: list[str]


def of_a_list(job: tuple[str, dict[int, dict[str, Any]], bool]) -> Done:
    """The closed run of a list again, and at some of its notices what each answer comes to.
    With `twice`, both readings of what is exact."""
    case, answers, twice = job
    h, kept = held(case), run.kept_rows(questions.job_of(case).answers)
    watcher = believe.Watched(h.force, h.channel, believe.given(kept))
    rows, parts = [], []

    def who(arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
        n = step.n
        if n.j in answers:
            row = at_a_notice(h, arm, step, watcher.coming(arm, n), answers[n.j])
            rows.append({"case": case, **row})
            if twice:
                parts.extend(f"{case}, {n.j}: {name}" for name in parted(
                    row, plain.Read(as_text(h, arm, n)), answers[n.j]))
        return watcher.who(arm, step)
    got = loop.play(h.field, h.channel, who)
    again = json.loads(json.dumps({"right": h.channel.agreed(got.gave), **got.as_dict()}))
    record = questions.session()[case]
    problems = [f"{case}: the replay is not the record at {k}" for k, v in again.items()
                if record.get(k) != v]
    if [r["arrival"] for r in rows] != sorted(answers):
        problems.append(f"{case}: a notice of the sample is not in its run")
    return Done(rows, problems, parts)


def closed_answers(some: Iterable[Key]) -> dict[Key, Any]:
    """The closed session's first answers, as patterns."""
    out = {}
    for case, arrivals in questions.by_case(some).items():
        first = {r["idx"]: r for r in run.kept_rows(questions.job_of(case).answers)
                 if r["round"] == 0}
        for j in arrivals:
            out[case, j] = texts.read((first[j]["payload"] or {}).get("said"))
    return out


def jobs_for(answers: dict[Key, dict[str, Any]], twice: bool = True) -> list[Any]:
    """A job a list, the slowest to play first."""
    some: dict[str, dict[int, Any]] = defaultdict(dict)
    for (case, j), a in answers.items():
        some[case][j] = a
    return [(case, a, twice) for case, a in sorted(
        some.items(), key=lambda x: -material.path_of(x[0]).stat().st_size)]


def completed(rows: Iterable[Row], days: dict[Key, Any]) -> list[Row]:
    """With what the closed record says of each notice, and the day its file changed hands."""
    closed = {(x["case"], a["arrival"]): a for x in om_score.committed() if "asked" in x
              for a in x["asked"]}
    return sorted(({**r, "right_was": closed[k]["right_was"], "handed": days[k]} for r in rows
                   for k in [(r["case"], r["arrival"])]),
                  key=lambda r: (r["case"], r["arrival"]))


# ---------------------------------------------------------------------------
# What is counted: whole numbers, from the rows alone
# ---------------------------------------------------------------------------

Some = Sequence[Row]


def exact(r: Row, who: str) -> bool:
    return r[FORCE] if who == FORCE else (
        r["answers"][who] if who in r["answers"] else r["free"][who])["exact"]


def count(some: Some, who: str) -> int:
    return sum(exact(r, who) for r in some)


def unsaid(some: Some) -> list[Row]:
    """The notices where no free rule is exact."""
    return [r for r in some if not any(exact(r, who) for who in FREE)]


def share(a: int, b: int) -> F | None:
    return F(a, b) if b else None


def cm_a(some: Some) -> F | None:
    return share(count(some, CAPABLE), len(some))


def cm_b(some: Some) -> F | None:
    return share(count(some, CAPABLE) - count(some, AGAIN), len(some))


def cm_c(some: Some) -> F | None:
    return share(count(some, CAPABLE) - count(some, PAIR), len(some))


def cm_d(some: Some) -> F | None:
    return cm_a(unsaid(some))


def cm_e(some: Some) -> F | None:
    return share(abs(count(some, AGAIN) - count(some, KEPT_ARM)), len(some))


ROWS: dict[str, tuple[Callable[[Some], "F | None"], str, str]] = {
    "CM-a": (cm_a, ">=", "of the sample's notices, the share where capable is exact"),
    "CM-b": (cm_b, ">=", "the same share, less again's"),
    "CM-c": (cm_c, ">=", "the same share, less the free pair's"),
    "CM-d": (cm_d, ">=", "of the notices where no free rule is exact, the share where capable is"),
    "CM-e": (cm_e, "<=", "again's share less kept's, without its sign")}


def holds(name: str, x: F) -> bool:
    return x >= plan.LINES[name] if ROWS[name][1] == ">=" else x <= plan.LINES[name]


def exactly(x: F | None) -> dict[str, Any]:
    return {"exact": None if x is None else str(x),
            "decimal": None if x is None else round(float(x), 6)}


def read_on(name: str, some: Some) -> int:
    return len(unsaid(some) if name == "CM-d" else some)


def adjudicated(name: str, some: Some) -> dict[str, Any]:
    """A row's value and its label: thin when leaving out one list turns it."""
    of, side, statistic = ROWS[name]
    x = of(some)
    out = {"statistic": statistic, "value": exactly(x) | {"of": read_on(name, some)},
           "holds_at": side, "line": exactly(plan.LINES[name])}
    if x is None:
        return out | {"verdict": "unadjudicable", "unadjudicable": True,
                      "why": "nothing to read it on"}
    without = [of([r for r in some if r["case"] != case]) for case in {r["case"] for r in some}]
    return out | {"holds": holds(name, x),
                  "thin": any(w is not None and holds(name, w) != holds(name, x)
                              for w in without)}


def verdicts(some: Some) -> dict[str, Any]:
    return {name: adjudicated(name, some) for name in ROWS}


def tallies(some: Some) -> dict[str, Any]:
    """The rows' statistics where no verdict is read."""
    return {name: exactly(of(some)) | {"of": read_on(name, some)}
            for name, (of, _, _) in ROWS.items()}


# ---------------------------------------------------------------------------
# The readings of CM-f
# ---------------------------------------------------------------------------

def part(a: int, b: int) -> dict[str, Any]:
    return {"n": a, "of": b, "share": None if not b else round(a / b, 4)}


def everybody(some: Some) -> tuple[str, ...]:
    return (*(a for a in (CAPABLE, AGAIN, KEPT_ARM) if some and a in some[0]["answers"]),
            PAIR, *FREE, FORCE)


def standing(some: Some) -> dict[str, Any]:
    return {who: part(count(some, who), len(some)) for who in everybody(some)} | {
        "some free rule": part(len(some) - len(unsaid(some)), len(some))}


def errs(some: Some, arm: str) -> dict[str, int]:
    """How an arm that is not exact misses. An answer nobody could read moves nothing."""
    bad = [r["answers"][arm] for r in some if not r["answers"][arm]["exact"]]
    read = [a for a in bad if a["read"]]
    return {"not exact": len(bad), "few": sum(bool(a["few"]) and not a["many"] for a in read),
            "many": sum(bool(a["many"]) and not a["few"] for a in read),
            "both": sum(bool(a["few"]) and bool(a["many"]) for a in read),
            "unread": len(bad) - len(read)}


def beside(some: Some, a: str, b: str) -> dict[str, Any]:
    """Two arms, notice by notice."""
    same = [r for r in some if sorted([a, b]) in r["same"]]
    both = Counter((exact(r, a), exact(r, b)) for r in some)
    return {"both exact": both[True, True], f"only {a}": both[True, False],
            f"only {b}": both[False, True], "neither": both[False, False],
            "move the same files": part(len(same), len(some)),
            "and are exact there": part(count(same, a), len(same))}


def worth(r: Row, who: str) -> int:
    return (r["answers"][who] if who in r["answers"] else r["free"][who])["worth"]


def worth_beside(some: Some, a: str, b: str) -> dict[str, int]:
    less = [worth(r, a) - worth(r, b) for r in some]
    return {"more": sum(d > 0 for d in less), "level": sum(d == 0 for d in less),
            "less": sum(d < 0 for d in less), "arrivals": sum(less)}


def one_weight_a_list(some: Some) -> dict[str, Any]:
    """Each row's statistic as the mean of the lists', `CM-e`'s signs read after the mean."""
    by = [[r for r in some if r["case"] == case] for case in sorted({r["case"] for r in some})]

    def mean(of: Callable[[Some], "F | None"]) -> dict[str, Any]:
        xs = [x for x in map(of, by) if x is not None]
        return exactly(sum(xs, F(0)) / len(xs) if xs else None) | {"lists": len(xs)}
    signed = mean(lambda x: share(count(x, AGAIN) - count(x, KEPT_ARM), len(x)))
    return {name: mean(of) for name, (of, _, _) in ROWS.items() if name != "CM-e"} | {
        "CM-e": signed | {"decimal": signed["decimal"] and abs(signed["decimal"]),
                          "exact": signed["exact"] and signed["exact"].lstrip("-")}}


def chooser(some: Some) -> dict[str, Any]:
    """The free pair, and `capable` only where no free rule has more to say than the file."""
    quiet = [r for r in some if not r["speaks"]]
    return {"notices where none speaks": len(quiet),
            "exact": part(count([r for r in some if r["speaks"]], PAIR) + count(quiet, CAPABLE),
                          len(some)),
            "there, the pair": count(quiet, PAIR), "there, capable": count(quiet, CAPABLE)}


def checked(some: Some, arm: str) -> dict[str, int]:
    """What the closed plan's check would have made of an arm's answers."""
    no = [r["answers"][arm] for r in some if r["answers"][arm]["passes"] is False]
    return {"refused": len(no), "of those, exact": sum(a["exact"] for a in no)}


def calls_of(session: dict[str, Any]) -> dict[str, Any]:
    """The calls, the tokens, the bill at §1's rates and the seconds, by arm and by hour; and
    the closed session's first questions at these bills."""
    out: dict[str, Any] = {}
    for arm in plan.ARMS:
        asks = [a for a in session["asks"] if a["arm"] == arm]
        calls = [c for a in asks for c in a["calls"]]
        tries = [x for c in calls for x in c["call_attempts"]]
        read, written = plan.PRICES[arm]

        def bill(some: Iterable[dict[str, Any]]) -> float:
            return round(float(sum(((x["prompt_tokens"] or 0) * read
                                    + (x["completion_tokens"] or 0) * written for x in some),
                                   F(0)) / 1_000_000), 4)
        hours: dict[str, list[Any]] = defaultdict(list)
        for c in calls:
            hours[c["kept_at"][:13]] += c["call_attempts"]
        seconds = sorted(c["seconds"] for c in calls)
        out[arm] = {
            "asks": len(asks), "asked again": sum(len(a["calls"]) > 1 for a in asks),
            "never read": sum(not a["calls"][-1]["read"] for a in asks),
            "calls": len(calls), "attempts": len(tries),
            "ended": dict(Counter(x["native_finish_reason"] or x["error"] for x in tries)),
            "models": dict(Counter(str(x["model"]) for x in tries if not x["error"])),
            "places": dict(Counter(str(x["provider"]) for x in tries if not x["error"])),
            **{k: sum(x[k] or 0 for x in tries)
               for k in ("prompt_tokens", "completion_tokens", "reasoning_tokens")},
            "dollars": bill(tries), "by hour": {h: bill(x) for h, x in sorted(hours.items())},
            "seconds": {"median": seconds[len(seconds) // 2], "most": seconds[-1]},
            "1,790 first questions at this bill": round(
                bill(tries) / len(asks) * plan.COUNTS["asked"][0], 2)}
    return out


def readings(some: Some, session: dict[str, Any]) -> dict[str, Any]:
    late = [r for r in some if r["handed"] > plan.OUT_SINCE]
    return {
        "exact": standing(some),
        "after the model came out": {"rows": tallies(late), "exact": standing(late)},
        "before it did": (lambda x: {"rows": tallies(x), "exact": standing(x)})(
            [r for r in some if r not in late]),
        "by what was right": {kind: standing([r for r in some if r["right_was"] == kind])
                              for kind in plan.COUNTS["by what was right"]},
        "how each errs": {arm: errs(some, arm) for arm in (CAPABLE, AGAIN, KEPT_ARM)},
        "the two models": beside(some, CAPABLE, AGAIN),
        "the first model twice": beside(some, AGAIN, KEPT_ARM),
        "a chooser": chooser(some),
        "the check": {arm: checked(some, arm) for arm in (CAPABLE, AGAIN, KEPT_ARM)},
        "worth over the next 500 arrivals": {
            f"capable beside {who}": worth_beside(some, CAPABLE, who)
            for who in (AGAIN, KEPT_ARM, PAIR, believe.LINE, believe.WIDEST)},
        "one weight a list": one_weight_a_list(some),
        "without the files nobody owns": tallies([r for r in some if not r["nobody"]]),
        "calls": calls_of(session)}


def by_list(some: Some) -> list[dict[str, Any]]:
    return [{"case": case, "notices": len(x), **{who: count(x, who) for who in everybody(x)}}
            for case in sorted({r["case"] for r in some})
            for x in [[r for r in some if r["case"] == case]]]


# ---------------------------------------------------------------------------
# The answers, held to the record
# ---------------------------------------------------------------------------

def paid_answers(session: dict[str, Any], kept: Iterable[dict[str, Any]]
                 ) -> tuple[dict[Key, dict[str, Any]], list[str]]:
    """Each arm's answer at each notice, as patterns, and what does not match the record."""
    rows = {(r["id"], r["call"]): r for r in kept}
    asked, out, problems = sample.committed("sample"), defaultdict(dict), []
    for a in session["asks"]:
        key, last = (a["case"], a["arrival"]), None
        for c in a["calls"]:
            last = rows.get((f"{a['case']}:{a['arrival']}:{a['arm']}", c["call"]))
            if last is None or last["digest"] != c["asked"] or hashlib.sha256(
                    last["said"].encode()).hexdigest() != c["said"]:
                problems.append(f"{key}, {a['arm']}: a kept answer is not the record's")
                last = None
                break
        if key not in asked or a["calls"][0]["asked"] != asked[key]["question"]:
            problems.append(f"{key}, {a['arm']}: its question is not Stage A's")
        out[key][a["arm"]] = last and texts.read(last["said"])
    if {k for k, v in out.items() if set(v) == set(plan.ARMS)} != set(asked):
        problems.append("the session does not have both arms at every notice of the sample")
    return dict(out), problems


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def print_rows(got: dict[str, Any]) -> None:
    for name, r in got.items():
        v = r["value"]["decimal"]
        said = ("NOT ADJUDICATED" if r.get("unadjudicable") else
                ("holds" if r["holds"] else "REFUTED") + (", thin" if r["thin"] else ""))
        print(f"  {name}: {said}  {'—' if v is None else format(v, '.4f')} over "
              f"{r['value']['of']} notices, against {r['holds_at']} {r['line']['decimal']:g}")


def main(argv: list[str] | None = None) -> int:
    from . import ask, gates           # they call this module

    gate = plan.refuse_unsigned("real_capable/score.py writes nothing")
    for path, what in ((plan.SAMPLE_PATH, "Stage A"), (plan.SESSION_PATH, "the session")):
        if not path.exists():
            sys.exit(f"\nREFUSED: {what} has no record at {path}.\n")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_REAL_CAPABLE.md — THE SAME NOTICES, ASKED OF A MORE CAPABLE MODEL")
    print("=" * 78, flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")

    t1, session = time.time(), json.loads(plan.SESSION_PATH.read_text())
    answers, problems = paid_answers(session, run.kept_rows(ask.answers_path("session")))
    if problems:
        sys.exit("\nSTOPPED: " + "\n  ".join(problems[:12]) + "\n  No row was read.\n")
    for key, patterns in closed_answers(answers).items():
        answers[key][KEPT_ARM] = patterns
    jobs = jobs_for(answers)
    for case, _, _ in jobs:
        held(case)
    with multiprocessing.get_context("fork").Pool(gates.WORKERS) as pool:
        done = pool.map(of_a_list, jobs, chunksize=1)
    if problems := [p for d in done for p in d.problems]:
        sys.exit("\nSTOPPED: " + "\n  ".join(problems) + "\n  No row was read.\n")
    days = {k: x["handed"] for k, x in sample.committed("sample").items()}
    # From here on the numbers alone, as the record will hold them.
    some = json.loads(json.dumps(completed((r for d in done for r in d.rows), days)))
    got, parts = verdicts(some), [p for d in done for p in d.parted]
    print()
    print_rows(got)
    print(f"  what is exact, worked out twice at {len(some)} notices: {len(parts)} part")
    plan.SCORE_PATH.write_text(dumps({
        "_env": environment(window=believe.plan.WINDOW), "plan": str(plan.PLAN), "gate": gate,
        "what": "the questions of a closed session, sent again to a more capable model and to the "
                "first: how often each answer moves exactly the files the list in force gives",
        "provenance": "PRE-REGISTERED: §0 signed before either model was sent a question of the "
                      "sample by this plan",
        "surface": "237 notices of 29 ownership lists, each on the list as the closed session's run "
                   "had it; no list is played",
        "gates": checks.summary(), "arithmetic": checks.g3["arithmetic"],
        "sample_sha256": plan.SAMPLE_SHA,
        "session_sha256": hashlib.sha256(plan.SESSION_PATH.read_bytes()).hexdigest(),
        "rows": got | {"CM-f": {"adjudicates": False, "what": "the readings below"}},
        "readings": readings(some, session), "by_list": by_list(some), "notices": some,
        "worked_out_twice": {"notices": len(some), "part": parts},
        "seconds": {"checks": round(t1 - t0, 1), "all": round(time.time() - t0, 1),
                    "workers": gates.WORKERS}}) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
