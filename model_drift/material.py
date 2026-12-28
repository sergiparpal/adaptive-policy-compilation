"""
Where every run of `PLAN_MODEL_DRIFT.md` starts, what it hears and what it is
scored against. This module reads every policy's truth, and hands the loop none of
it: a run gets its list and `edit/editor.py`'s channel, the arrivals with the
queue the reviewer names at each and whether a wrong decision there is reported.

**A policy has a name.** An index, 0 to 19, is one of this plan's twenty new ones.
`edit/{i}` is one of `PLAN_DRIFT.md`'s rehearsal, already spent, which the checks
and the smoke run play on: its policy and its base are that plan's, called, and its
change and its misreading are drawn under that plan's seeds.

**The drawing is `drift/material.py`'s, with the seeds as an argument.** That
module draws only its own policies, by its own seeds, so `ways` here is a copy of
its `ways`, on the policy it is handed. `MD-g1` holds the copy to the original:
under `PLAN_DRIFT.md`'s seeds it gives back that plan's digests.

**A field is what a run is played on**: a policy in one of the three groups. Its
change is of `KINDS[i % 5]`, its misreading the first its stream draws, and its
draw the `i % 3 + 1`-th.

**No arm runs here.** What §1 counts is read of the untouched lists.
"""

from __future__ import annotations

import random
import statistics
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable, NamedTuple, Sequence

from drift import material as D
from drift import plan as DP
from drift.material import Truth, Way, Who, agreed, index, labels, truth_of
from edit import material as M
from edit import runs as ER
from edit.editor import Channel
from edit.lists import Rule, Rules, queue_at
from model_edit import material as MM
from model_edit.loop import list_sha

from . import plan


class Seeds(NamedTuple):
    policy: str
    damage: str
    change: str
    misread: str


MINE = Seeds(plan.POLICY_SEED, plan.DAMAGE_SEED, plan.CHANGE_SEED, plan.MISREAD_SEED)
DRIFTS = Seeds(DP.POLICY_SEED, DP.DAMAGE_SEED, DP.CHANGE_SEED, DP.MISREAD_SEED)


# ---------------------------------------------------------------------------
# The drawing
# ---------------------------------------------------------------------------

def ways(p: M.Policy, kind: str, bounds: tuple[F, F]) -> list[Way]:
    """`drift.material.ways`, on the policy it is handed: every change of a kind
    that leaves no point undecided and moves a share of the traffic inside the
    bounds, the last rule left alone."""
    pts, t = M.points(), M.traffic()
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


def change_of(p: M.Policy, i: int, kind: str, seeds: Seeds) -> tuple[Way, int]:
    """A policy's change of a kind, and how many it was drawn from."""
    some = ways(p, kind, plan.CHANGED)
    return random.Random(seeds.change.format(i=i, kind=kind)).choice(some), len(some)


def misreadings_of(p: M.Policy, i: int, n: int, seeds: Seeds) -> tuple[list[Way], int]:
    some = ways(p, "queue", plan.MISREAD)
    return random.Random(seeds.misread.format(i=i)).sample(some, n), len(some)


class Drawn(NamedTuple):
    policy: M.Policy
    base: M.Base                   # its list with six damages
    change: Way
    change_ways: int
    misreading: Way
    misread_ways: int


def kind_of(who: Who) -> str:
    return plan.KINDS[index(who) % len(plan.KINDS)]


def draw_of(who: Who) -> int:
    return index(who) % len(plan.DRAWS) + 1


def draw(who: Who) -> Drawn:
    i, kind = index(who), kind_of(who)
    if i not in range(plan.POLICIES):
        raise ValueError(f"no policy {who!r}: 0 to {plan.POLICIES - 1}")
    if isinstance(who, str):
        p, b, seeds, n = D.policy(who), D.base(who), DRIFTS, DP.READINGS
    else:
        p, seeds, n = MM.drawn(i, MINE.policy), MINE, 1
        b = MM.damaged(p, i, plan.DAMAGES, MINE.damage)
    way, many = change_of(p, i, kind, seeds)
    misread, small = misreadings_of(p, i, n, seeds)
    return Drawn(p, b, way, many, misread[0], small)


_DRAWN: dict[Who, Drawn] = {}


def drawn(who: Who) -> Drawn:
    if who not in _DRAWN:
        _DRAWN[who] = draw(who)
    return _DRAWN[who]


def named(who: Who) -> tuple[Who, Drawn]:
    return who, drawn(who)


def ready(whos: Iterable[Who]) -> None:
    """Draws the policies side by side, and builds what every worker reads, before
    the workers that play the runs are forked."""
    M.points(), M.traffic(), M.arrivals()
    todo = [w for w in dict.fromkeys(whos) if w not in _DRAWN]
    if len(todo) > 1:
        with ER.pool() as workers:
            _DRAWN.update(workers.map(named, todo, chunksize=1))
    _DRAWN.update(map(named, todo[:1]))        # already drawn, where there were several


def new_policies() -> list[Who]:
    return list(range(plan.POLICIES))


# ---------------------------------------------------------------------------
# What a run is played on
# ---------------------------------------------------------------------------

class Field(NamedTuple):
    who: Who
    group: str
    draw: int
    rules: Rules                   # the untouched list
    channel: Channel               # what the run hears
    real: tuple[str, ...]          # the right queue at each arrival, as it comes
    truth: Truth                   # the policy every list is scored against
    said: Truth                    # and the one the reviewer speaks for at the end
    there: int                     # the points the change moves, or the misread rule covers


@lru_cache(maxsize=None)
def field(who: Who, group: str) -> Field:
    if group not in plan.GROUPS:
        raise ValueError(f"no group {group!r}: {plan.GROUPS}")
    d, k = drawn(who), draw_of(who)
    then = labels(d.policy.truth)
    rules = d.policy.rules if group == "right" else d.base.rules
    if group == "misread":
        said = truth_of(d.misreading.rules)
        real, says, truth = then, labels(said), d.policy.truth
    else:
        said = truth = truth_of(d.change.rules)
        real = says = then[:plan.CHANGE] + labels(truth)[plan.CHANGE:]
    return Field(who, group, k, rules, M.channel(says, k), real, truth, said,
                 M.points().all ^ agreed(d.policy.truth, said))


def the_change(who: Who) -> tuple[Rule, Rule | None]:
    """The rule a policy's change touches, as it was and as it is; none if it was
    left out."""
    d = drawn(who)
    was = d.policy.rules[d.policy.names.index(d.change.rule)]
    if kind_of(who) == "moved":
        return was, was
    now = [r for r in d.change.rules if r not in d.policy.rules]
    return was, now[0] if now else None


# ---------------------------------------------------------------------------
# §1's counts, of the untouched lists
# ---------------------------------------------------------------------------

def noticed(f: Field, since: int = 0) -> tuple[int, list[int]]:
    """The arrivals the untouched list decides otherwise than the reviewer, and
    the arrival at which each ticket would first draw a notice."""
    d, wrong, first = M.points().decide(f.rules), 0, {}
    for j in range(since, plan.N):
        t, x = f.channel.arrivals[j], None
        x = queue_at(d, M.points().mask(t))
        wrong += x != f.channel.says[j]
        if f.channel.notice(j, x):
            first.setdefault(t, j)
    return wrong, sorted(first.values())


def old_answers(who: Who) -> int:
    """The tickets of the first 1,000 arrivals that would draw a notice on the
    untouched damaged list and whose queue the change moves."""
    f, d = field(who, "damaged"), M.points().decide(field(who, "damaged").rules)
    now = labels(f.truth)
    return len({t for j, t in enumerate(f.channel.arrivals[:plan.CHANGE])
                if now[j] != f.real[j] and f.channel.notice(j, queue_at(d, M.points().mask(t)))})


def printed(xs: Sequence[Any], how: str = ".4f") -> str:
    return " · ".join(format(float(x), how) for x in xs)


def quartiles(xs: Sequence[Any]) -> str:
    return printed(statistics.quantiles(xs, n=4))


def three(xs: Sequence[Any], how: str = "g") -> str:
    return printed((min(xs), statistics.median(xs), max(xs)), how)


def untouched(f: Field) -> tuple[int, int]:
    """What the list a run starts from decides right: by traffic, and in points."""
    good = agreed(M.points().decide(f.rules).by_queue, f.truth)
    return M.traffic().of(good), good.bit_count()


def reach(who: Who) -> tuple[int, int]:
    """What the misread rule covers and what the damages leave wrong, by traffic.
    A list that decided all as the reviewer says would end above the untouched one
    where the first is the smaller."""
    f = field(who, "misread")
    return M.traffic().of(f.there), M.traffic().total - untouched(f)[0]


def counted() -> dict[str, Any]:
    """§1's counts, and §0's of what is out of reach, in `plan.COUNTED`'s form."""
    whos, total, n = new_policies(), M.traffic().total, M.points().n
    table, past = {}, {}
    for g in plan.GROUPS:
        fields = [field(w, g) for w in whos]
        had = [untouched(f) for f in fields]
        gaps = [F(total - a, total) for a, _ in had]
        heard = [noticed(f) for f in fields]
        tickets = [len(first) for _, first in heard]
        table[g] = " | ".join((
            quartiles(gaps), printed((min(gaps), max(gaps))),
            quartiles([F(n - b, n) for _, b in had]),
            format(statistics.median(wrong for wrong, _ in heard), "g"), three(tickets)))
        past[g] = sum(x > plan.NOTICES for x in tickets)
    some = [drawn(w) for w in whos]
    moved = [sum(a != b for a, b in zip(labels(d.policy.truth)[plan.CHANGE:],
                                        labels(truth_of(d.change.rules))[plan.CHANGE:]))
             for d in some]
    misread = [sum(a != b for a, b in zip(labels(d.policy.truth),
                                          labels(truth_of(d.misreading.rules)))) for d in some]
    changes = [F(d.change.moves, total) for d in some]
    small = [F(d.misreading.moves, total) for d in some]
    tenth = [noticed(field(w, "right"), plan.CHANGE)[1][plan.SIZE - 1] for w in whos]
    margin = {w: wrong - covers for w in whos for covers, wrong in (reach(w),)}
    nearest = min((w for w in whos if margin[w] > 0), key=margin.get)
    return {
        "table": table,
        "changes_move": f"{printed((min(changes), max(changes)))} | {three(moved)}",
        "misreadings_cover": f"{printed((min(small), max(small)))} | {quartiles(small)} | "
                             f"{three(misread)}",
        "tenth_notice": three(tenth),
        "old_answers": sorted(old_answers(w) for w in whos),
        "past_the_limit": past,
        "ways": " | ".join(printed((min(xs), statistics.median(xs)), "g") for xs in (
            [d.change_ways for d in some], [d.misread_ways for d in some])),
        "out_of_reach": {str(w): printed([F(x, total) for x in reach(w)])
                         for w in whos if margin[w] <= 0},
        "nearly_out": {str(nearest): printed([F(margin[nearest], total)])},
    }


# ---------------------------------------------------------------------------
# §7's digests, and the policies earlier plans spent
# ---------------------------------------------------------------------------

def digests() -> dict[str, str]:
    some = [(w, drawn(w)) for w in new_policies()]
    return {
        "policies": M.sha([M.written(d.policy.rules) for _, d in some]),
        "bases": M.sha([M.written(d.base.rules) for _, d in some]),
        "changes": M.sha([[i, kind_of(i), d.change.rule, M.written(d.change.rules)]
                          for i, d in some]),
        "misreadings": M.sha([[i, d.misreading.rule, M.written(d.misreading.rules)]
                              for i, d in some])}


def as_drift_drew(i: int) -> dict[str, list[Any]]:
    """What this module's drawing gives for `PLAN_DRIFT.md`'s policy `i`, under that
    plan's seeds, in the form its digests are taken of."""
    p = MM.drawn(i, DRIFTS.policy)
    changes = [(kind, change_of(p, i, kind, DRIFTS)[0]) for kind in plan.KINDS]
    misread = misreadings_of(p, i, DP.READINGS, DRIFTS)[0]
    return {
        "policies": [M.written(p.rules)],
        "bases": [M.written(MM.damaged(p, i, plan.DAMAGES, DRIFTS.damage).rules)],
        "changes": [[i, kind, way.rule, M.written(way.rules)] for kind, way in changes],
        "misreadings": [[i, n, way.rule, M.written(way.rules)] for n, way in enumerate(misread)]}


def drifts_digests(parts: Sequence[dict[str, list[Any]]]) -> dict[str, str]:
    return {name: M.sha([x for part in parts for x in part[name]]) for name in plan.DIGESTS}


def other_policies() -> dict[str, list[Rules]]:
    """The policies none of the twenty may be, by the plan that spent them."""
    return {**D.other_policies(),
            "PLAN_DRIFT.md": [D.policy(i).rules for i in range(DP.POLICIES)]}


# ---------------------------------------------------------------------------
# The runs of the smoke run and of each session
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Job:
    """One run: a policy in a group, under an arm."""
    session: str
    group: str
    arm: str
    who: Who
    most: int                      # the notices the model hears

    @property
    def field(self) -> Field:
        return field(self.who, self.group)

    def header(self) -> dict[str, Any]:
        """What a partial file must hold to be resumed by this run."""
        return {"plan": str(plan.PLAN), "session": self.session, "group": self.group,
                "arm": self.arm, "who": str(self.who), "draw": self.field.draw,
                "size": plan.SIZE, "most": self.most, "asks": plan.ASKS,
                "window": plan.WINDOW, "model": plan.MODEL, "provider": plan.PROVIDER,
                "settings": plan.settings(), "list_sha": list_sha(self.field.rules),
                "says_sha": M.sha(list(self.field.channel.says))}

    def partial(self) -> Path:
        return plan.partial_path(self.session, self.group, self.arm, self.who)


def jobs_of(session: str) -> list[Job]:
    """The runs of the smoke run or of a session: policy by policy, with `logged`
    and then `plain`."""
    if session == "smoke":
        return [Job(session, g, arm, plan.SMOKE_POLICY, plan.SMOKE_NOTICES)
                for g in plan.GROUPS for arm in plan.ARMS]
    plan.session_path(session)
    return [Job(session, session, arm, w, plan.NOTICES)
            for w in new_policies() for arm in plan.ARMS]
