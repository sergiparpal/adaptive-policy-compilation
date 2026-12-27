"""
Where every run of `PLAN_DRIFT.md` starts, what it hears and what it is scored
against. This module reads every policy's truth, and hands the edit none of it.

**A policy has a name.** An index, 0 to 19, is one of this plan's twenty new
ones, drawn as `PLAN_EDIT.md`'s were by `model_edit/material.py`'s two functions,
which take the seed as an argument. `edit/{i}` is one of `PLAN_EDIT.md`'s twenty,
the rehearsal's: its policy and its base come from `edit/`, and keep that plan's
seeds. The changes, the misreadings and the scattered errors are this plan's for
both, by the policy's index alone, as the drafter drew them.

**A cell is what a run is played on**: what happens there, the policy, the list
it starts from, and which change or reviewer. Six kinds of thing are read of it:
the list before any notice, what the reviewer says at each arrival, the truth
the list is scored against, the truth at each arrival, where the change or the
error lies, and, for a change, the old answers.

**`ways` tries every change of a rule there is**, some hundreds of lists a
policy. `known` lets the checks draw them side by side and hand them over before
the runs are forked.
"""

from __future__ import annotations

import random
import statistics
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from typing import Any, Iterable, NamedTuple, Sequence

from edit import material as M
from edit.editor import Channel
from edit.lists import Decided, Rules, queue_at
from harness.domain import ACTIONS
from model_edit import material as MM
from selfcheck import material as SM
from selfcheck import plan as SP

from . import plan

Who = int | str
OF_EDIT = "edit/"
Truth = tuple[int, ...]            # the points of each queue, in ACTIONS' order


class Cell(NamedTuple):
    what: str                      # "change", "misread", "scatter" or "steady"
    who: Who
    start: str                     # "six", the damaged base, or "right", the policy's list
    x: str | int | None            # the change's kind, or the misreading's number


# ---------------------------------------------------------------------------
# The policies and the lists a run starts from
# ---------------------------------------------------------------------------

def index(who: Who) -> int:
    return int(who.removeprefix(OF_EDIT)) if isinstance(who, str) else who


@lru_cache(maxsize=None)
def policy(who: Who) -> M.Policy:
    if index(who) not in range(plan.POLICIES):
        raise ValueError(f"no policy {who!r}: 0 to {plan.POLICIES - 1}")
    return M.policy(index(who)) if isinstance(who, str) else MM.drawn(who, plan.POLICY_SEED)


@lru_cache(maxsize=None)
def base(who: Who) -> M.Base:
    """The policy's list with six damages."""
    if isinstance(who, str):
        return M.base(index(who), plan.DAMAGES)
    return MM.damaged(policy(who), who, plan.DAMAGES, plan.DAMAGE_SEED)


class Start(NamedTuple):
    rules: Rules
    decided: Decided


@lru_cache(maxsize=None)
def start(who: Who, name: str) -> Start:
    """A list before any notice."""
    if name not in plan.STARTS:
        raise ValueError(f"no start {name!r}: {plan.STARTS}")
    rules = base(who).rules if name == "six" else policy(who).rules
    return Start(rules, M.points().decide(rules))


def agreed(a: Sequence[int], b: Sequence[int]) -> int:
    """The points two readings name the same queue at."""
    out = 0
    for x, y in zip(a, b):
        out |= x & y
    return out


@lru_cache(maxsize=None)
def labels(truth: Truth) -> tuple[str, ...]:
    """The queue a truth names at each arrival."""
    named = {t: next(q for q, m in zip(ACTIONS, truth) if m & M.points().mask(t))
             for t in set(M.arrivals())}
    return tuple(named[t] for t in M.arrivals())


# ---------------------------------------------------------------------------
# One rule changed: the policy's changes, and what a reviewer may misread
# ---------------------------------------------------------------------------

class Way(NamedTuple):
    """The policy's list with one rule changed."""
    rule: str                      # the rule's name in the policy
    rules: Rules
    moves: int                     # the traffic it decides otherwise, over Traffic.total


def ways(who: Who, kind: str, bounds: tuple[F, F]) -> list[Way]:
    """Every change of a kind that leaves no point undecided and moves a share of
    the traffic inside the bounds, by rule and then in `PLAN_EDIT.md`'s order of
    the options. The last rule, the family's catch-all, is left alone."""
    p, pts, t = policy(who), M.points(), M.traffic()
    placed = tuple(M.Placed(F(n), name, r) for n, (name, r) in enumerate(zip(p.names, p.rules)))
    out = []
    for old in placed[:-1]:
        rest = [x for x in placed if x is not old]
        for new in M.options(kind, placed, old):
            rules = M.Base.rules_of(M.in_order(rest if new is None else rest + [new]))
            d = pts.decide(rules)
            if d.conflict or d.unmatched:
                continue
            moves = t.total - t.of(agreed(d.by_queue, p.truth))
            if bounds[0] <= F(moves, t.total) <= bounds[1]:
                out.append(Way(old.name, rules, moves))
    return out


class Drawn(NamedTuple):
    """What a policy's own streams draw of its ways."""
    changes: dict[str, Way]        # by kind
    many: dict[str, int]           # the ways each kind had
    misreadings: tuple[Way, ...]


def draw(who: Who) -> Drawn:
    i, changes, many = index(who), {}, {}
    for kind in plan.KINDS:
        some = ways(who, kind, plan.CHANGED)
        many[kind] = len(some)
        changes[kind] = random.Random(plan.CHANGE_SEED.format(i=i, kind=kind)).choice(some)
    small = ways(who, "queue", plan.MISREAD)
    return Drawn(changes, many, tuple(
        random.Random(plan.MISREAD_SEED.format(i=i)).sample(small, plan.READINGS)))


_DRAWN: dict[Who, Drawn] = {}


def drawn(who: Who) -> Drawn:
    if who not in _DRAWN:
        _DRAWN[who] = draw(who)
    return _DRAWN[who]


def known(some: Iterable[tuple[Who, Drawn]]) -> None:
    """Takes what other processes drew."""
    _DRAWN.update(some)


@lru_cache(maxsize=None)
def truth_of(rules: Rules) -> Truth:
    """What a list that decides every point names."""
    d = M.points().decide(rules)
    if d.conflict or d.unmatched:
        raise ValueError("this list leaves a point undecided")
    return d.by_queue


def changed(who: Who, kind: str) -> Truth:
    return truth_of(drawn(who).changes[kind].rules)


def misread(who: Who, n: int) -> Truth:
    return truth_of(drawn(who).misreadings[n].rules)


# ---------------------------------------------------------------------------
# What a reviewer says
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def scattered(who: Who, n: int) -> tuple[str, ...]:
    """The queue held at each arrival by the reviewer who errs at as many as the
    `n`-th misreading, on tickets drawn at random."""
    right = labels(policy(who).truth)
    want = sum(a != b for a, b in zip(right, labels(misread(who, n))))
    rng = random.Random(plan.SCATTER_SEED.format(i=index(who), n=n))
    came, says = Counter(M.arrivals()), dict(zip(M.arrivals(), right))
    tickets, held, got = list(dict.fromkeys(M.arrivals())), {}, 0
    rng.shuffle(tickets)
    for t in tickets:
        if got >= want:
            break
        if got + came[t] > want:
            continue
        held[t] = rng.choice([q for q in ACTIONS if q != says[t]])
        got += came[t]
    return tuple(held.get(t, q) for t, q in zip(M.arrivals(), right))


def real(c: Cell) -> tuple[str, ...]:
    """The right queue at each arrival, as it comes."""
    then = labels(policy(c.who).truth)
    if c.what != "change":
        return then
    return then[:plan.CHANGE] + labels(changed(c.who, c.x))[plan.CHANGE:]


def says(c: Cell) -> tuple[str, ...]:
    """The queue the reviewer holds at each arrival."""
    if c.what == "misread":
        return labels(misread(c.who, c.x))
    return scattered(c.who, c.x) if c.what == "scatter" else real(c)


def hears(c: Cell, k: int) -> Channel:
    return M.channel(says(c), k)


def scored(c: Cell) -> Truth:
    """The policy every list is read against: the changed one, where it changes."""
    return changed(c.who, c.x) if c.what == "change" else policy(c.who).truth


def touched(c: Cell) -> int:
    """The points where the change or the reviewer's error lies. Scattered errors
    lie on tickets, and a reviewer who never errs leaves none."""
    truth, pts = policy(c.who).truth, M.points()
    if c.what in ("change", "misread"):
        other = changed(c.who, c.x) if c.what == "change" else misread(c.who, c.x)
        return pts.all ^ agreed(truth, other)
    out = 0
    for t in {t for t, a, b in zip(M.arrivals(), labels(truth), says(c)) if a != b}:
        out |= pts.mask(t)
    return out


# ---------------------------------------------------------------------------
# The old answers, counted without any arm
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def old_answers(who: Who, kind: str) -> tuple[int, int, int]:
    """Under each draw, the tickets of the first 1,000 arrivals that the
    untouched base decides otherwise than the policy, that would be reported, and
    whose queue the change moves."""
    pts, d = M.points(), start(who, "six").decided
    then, now = labels(policy(who).truth), labels(changed(who, kind))
    wrong = [(j, t) for j, t in enumerate(M.arrivals()[:plan.CHANGE])
             if now[j] != then[j] and queue_at(d, pts.mask(t)) != then[j]]
    return tuple(len({t for j, t in wrong if M.reports(k)[j]}) for k in (1, 2, 3))


def has_old(who: Who, kind: str) -> bool:
    """Whether `DR-c` and `DR-d` read this change: its median draw leaves one."""
    return statistics.median(old_answers(who, kind)) >= 1


# ---------------------------------------------------------------------------
# The cells and the runs, in one order
# ---------------------------------------------------------------------------

Run_of = tuple[Cell, int, str]     # what it is played on, its draw and its arm


def new_policies() -> list[Who]:
    return list(range(plan.POLICIES))


def spent_policies() -> list[Who]:
    """The rehearsal's: `PLAN_EDIT.md`'s twenty."""
    return [f"{OF_EDIT}{i}" for i in range(plan.POLICIES)]


def cells(whos: Iterable[Who], what: str | None = None) -> list[Cell]:
    out = []
    for w in whos:
        out += [Cell("change", w, s, kind) for kind in plan.KINDS for s in plan.STARTS]
        out += [Cell(x, w, "six", n) for x in ("misread", "scatter")
                for n in range(plan.READINGS)]
        out.append(Cell("steady", w, "six", None))
    return [c for c in out if what in (None, c.what)]


def run_list(whos: Iterable[Who], draws: Iterable[int] = (1, 2, 3)) -> list[Run_of]:
    draws = tuple(draws)
    return [(c, k, arm) for c in cells(whos) for k in draws for arm in plan.PLAYED[c.what]]


# ---------------------------------------------------------------------------
# §7's digests
# ---------------------------------------------------------------------------

def digests(whos: Sequence[Who]) -> dict[str, str]:
    one = [(index(w), w, drawn(w)) for w in whos]
    return {
        "policies": M.sha([M.written(policy(w).rules) for w in whos]),
        "bases": M.sha([M.written(base(w).rules) for w in whos]),
        "changes": M.sha([[i, kind, d.changes[kind].rule, M.written(d.changes[kind].rules)]
                          for i, _, d in one for kind in plan.KINDS]),
        "misreadings": M.sha([[i, n, way.rule, M.written(way.rules)]
                              for i, _, d in one for n, way in enumerate(d.misreadings)]),
        "scattered": M.sha([[i, n, list(scattered(w, n))]
                            for i, w, _ in one for n in range(plan.READINGS)])}


def other_policies() -> dict[str, Any]:
    """The policies none of the twenty may be, by the plan that spent them."""
    return {**SM.other_policies(),
            "PLAN_SELFCHECK.md": [SM.policy(i).rules for i in range(SP.POLICIES)]}
