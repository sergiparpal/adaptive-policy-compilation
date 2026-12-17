"""
The stage's material, as `PLAN_EDIT.md` §3 builds it: the twenty policies, the
damaged bases, the traffic, the reviewers and the recorded compiles. This module
reads every policy's truth, and hands the edit none of it.

**The policies** are drawn by `sensitivity/generator.py`, and a policy's list is
its truth: the first rule that matches a ticket names its queue. The hidden
policy comes through the same module's `hidden_member()`, so nothing here
imports the oracle.

**A base** is a policy's list after one, three or six damages. Every rule keeps
the place it had in the policy's order, so that undoing a damage puts the rule
back where it was.

**The traffic** weighs each of the 134,400 combinations by the product of its
attributes' weights in `harness/domain.py`. Seven are written there as
hundredths, and the eighth, 0.85 to the power `k`, is taken as `17**k *
20**(20 - k)`, so a share is a ratio of integers. It is summed by bit planes:
the points whose weight has a given bit are one mask, and a mask's weight is as
many counts of bits as the heaviest weight has. No float is added.
"""

from __future__ import annotations

import hashlib
import json
import random
from fractions import Fraction as F
from functools import lru_cache
from math import prod
from typing import Any, Iterable, NamedTuple, Sequence

from channel import plan as CP
from harness import domain
from harness.ceiling_check import all_cases
from harness.domain import ACTIONS, ATTRIBUTES, DOMAINS, generate_corpus
from harness.dsl import Condition
from manual.compile import rules_of
from sensitivity import generator as G

from . import plan
from .editor import Channel
from .lists import (ORDERED, QUEUE, WHOLE, Box, Decided, Points, Rule, Rules, box_of,
                    from_answer, holds, ticket_of, values)

Level = str | int


@lru_cache(maxsize=1)
def points() -> Points:
    """One space for the whole process: `sensitivity/generator.py` keeps what it
    knows of a space by its identity."""
    return Points()


# ---------------------------------------------------------------------------
# The traffic
# ---------------------------------------------------------------------------

def hundredths(attr: str) -> list[int]:
    out = [round(100 * w) for w in domain._WEIGHTS[attr]]
    if sum(out) != 100 or any(abs(n / 100 - w) > 1e-12
                              for n, w in zip(out, domain._WEIGHTS[attr])):
        raise RuntimeError(f"{attr}: its weights are not hundredths")
    return out


def weights(attr: str) -> list[int]:
    """An attribute's weights as integers, in its domain's order."""
    if attr != "prior_tickets_30d":
        return hundredths(attr)
    last = len(DOMAINS[attr]) - 1
    out = [17 ** k * 20 ** (last - k) for k in DOMAINS[attr]]
    if any(abs(n / out[0] - w) > 1e-12 for n, w in zip(out, domain._PRIOR_WEIGHTS)):
        raise RuntimeError(f"{attr}: its weights are not 0.85 to the k")
    return out


class Traffic:
    """What a set of points weighs, exactly."""

    def __init__(self) -> None:
        by_attr = [(a, dict(zip(DOMAINS[a], weights(a)))) for a in ATTRIBUTES]
        # in the order the space numbers its points, which is this generator's
        each = [prod(w[getattr(c, a)] for a, w in by_attr) for c in all_cases()]
        self.total = sum(each)
        n = max(each).bit_length()
        text = "".join(format(w, f"0{n}b") for w in each)
        self._planes = [(n - 1 - b, int(text[b::n], 2)) for b in range(n)]

    def of(self, mask: int) -> int:
        return sum((mask & plane).bit_count() << shift for shift, plane in self._planes)

    def share(self, mask: int) -> F:
        return F(self.of(mask), self.total)


@lru_cache(maxsize=1)
def traffic() -> Traffic:
    return Traffic()


# ---------------------------------------------------------------------------
# The policies
# ---------------------------------------------------------------------------

class Policy(NamedTuple):
    who: int | str
    names: tuple[str, ...]
    rules: Rules
    truth: tuple[int, ...]         # the points of each queue, in ACTIONS' order


def _policy(who: int | str, member: G.Policy, ext: Sequence[int]) -> Policy:
    by_queue = G.truth_masks(member, list(ext), points().all)
    return Policy(who, tuple(r.rule_id for r in member.rules),
                  tuple(Rule(box_of(r.conditions), r.action) for r in member.rules),
                  tuple(by_queue.get(q, 0) for q in ACTIONS))


@lru_cache(maxsize=None)
def policy(i: int) -> Policy:
    """The `i`-th of the twenty: a draw of the family, from its own stream until
    one comes that is not a dead end."""
    if i not in range(plan.POLICIES):
        raise ValueError(f"no policy {i!r}: 0 to {plan.POLICIES - 1}")
    rng = random.Random(plan.POLICY_SEED.format(i=i))
    while True:
        try:
            member, ext = G.draw(rng, plan.RHO, points().space)
        except G.DeadEnd:
            continue
        return _policy(i, member, ext)


@lru_cache(maxsize=1)
def hidden() -> Policy:
    """The policy the tree has always read, in the family's own shape."""
    member = G.hidden_member()
    return _policy("hidden", member, G.extensions(points().space, member))


def policy_of(who: int | str) -> Policy:
    """A policy's index; `hidden/{j}` and the recorded compiles' ids are all the
    hidden policy's."""
    return policy(who) if isinstance(who, int) else hidden()


def agreed(d: Decided, p: Policy) -> int:
    """The points a list decides as the policy does."""
    out = 0
    for m, t in zip(d.by_queue, p.truth):
        out |= m & t
    return out


def lost(rules: Rules, d: Decided, p: Policy) -> tuple[int, int, int]:
    """The points a list decides wrongly, by why: no rule matches; no rule of the
    right queue holds the ticket; or one does, and loses (§1)."""
    held = [0] * len(ACTIONS)
    for r in rules:
        held[QUEUE[r.queue]] |= points().mask(r.box)
    end = agreed(d, p)
    absent = beaten = 0
    for t, h in zip(p.truth, held):
        wrong = t & ~end & ~d.unmatched
        absent |= wrong & ~h
        beaten |= wrong & h
    return d.unmatched, absent, beaten


# ---------------------------------------------------------------------------
# The damages
# ---------------------------------------------------------------------------

class Placed(NamedTuple):
    key: F                         # its place in the order
    name: str                      # the policy's rule it is, or was
    rule: Rule


def in_order(placed: Iterable[Placed]) -> tuple[Placed, ...]:
    return tuple(sorted(placed, key=lambda p: p.key))


class Damage(NamedTuple):
    kind: str
    before: Placed
    after: Placed | None           # None when the rule was left out


class Base(NamedTuple):
    who: int | str
    level: Level
    placed: tuple[Placed, ...]     # in the list's order
    damages: tuple[Damage, ...]    # in the order they were done
    redrawn: int                   # bases drawn and dropped for losing too little

    @property
    def rules(self) -> Rules:
        return self.rules_of(self.placed)

    @staticmethod
    def rules_of(placed: Iterable[Placed]) -> Rules:
        return tuple(p.rule for p in placed)

    @staticmethod
    def undone(placed: Iterable[Placed], damages: Iterable[Damage]) -> tuple[Placed, ...]:
        """The list with each of these rules put back as the policy has it. Where
        another rule was moved to the very place one had, it stays above."""
        damages = list(damages)
        names = {d.before.name for d in damages}
        return in_order([p for p in placed if p.name not in names]
                        + [d.before for d in damages])


def bits(n: int) -> list[int]:
    """The values of an attribute a box allows, lowest first, as single bits."""
    return [1 << i for i in range(n.bit_length()) if n >> i & 1]


def is_threshold(i: int, allowed: int) -> bool:
    """A limit on a numeric attribute, of several values, that reaches an end of
    its domain: what `lte` and `gte` write."""
    top = WHOLE[i] + 1 >> 1
    return ORDERED[i] and len(bits(allowed)) > 1 and bool(allowed & 1 or allowed & top)


def replaced(box: Box, i: int, allowed: int) -> Box:
    return box[:i] + (allowed,) + box[i + 1:]


@lru_cache(maxsize=1)
def vocabulary() -> tuple[tuple[int, int], ...]:
    """The family's conditions, the hidden policy's own, each as the attribute it
    limits and the values it leaves."""
    out = []
    for triple in G.VOCABULARY:
        box = box_of([Condition(*triple)])
        i = ATTRIBUTES.index(triple[0])
        out.append((i, box[i]))
    return tuple(out)


def cuts(box: Box) -> list[Box]:
    """The ways to narrow a rule, one attribute at a time."""
    out = []
    for i, (allowed, whole) in enumerate(zip(box, WHOLE)):
        if allowed == whole:
            out += [replaced(box, i, v) for at, v in vocabulary() if at == i]
            continue
        vs = bits(allowed)
        if len(vs) < 2:
            continue
        if is_threshold(i, allowed):
            for n in plan.STEPS:
                left = vs[:-n] if allowed & 1 else vs[n:]
                if left:
                    out.append(replaced(box, i, sum(left)))
        else:
            out += [replaced(box, i, allowed ^ v) for v in vs]
    return out


def wides(box: Box) -> list[Box]:
    """The ways to widen a rule, one limited attribute at a time."""
    out: list[Box] = []
    limited = [i for i, (b, whole) in enumerate(zip(box, WHOLE)) if b != whole]
    for i in limited:
        allowed, whole = box[i], WHOLE[i]
        missing = bits(whole ^ allowed)
        if len(limited) > 1:
            out.append(replaced(box, i, whole))
        if is_threshold(i, allowed):
            gains = missing if allowed & 1 else missing[::-1]
            out += [replaced(box, i, allowed | sum(gains[:n]))
                    for n in plan.STEPS if n < len(gains)]
        elif len(missing) > 1:
            out += [replaced(box, i, allowed | v) for v in missing]
    return list(dict.fromkeys(out))


def options(kind: str, placed: tuple[Placed, ...], p: Placed) -> list[Placed | None]:
    """What a damage of this kind may make of one rule, in §3's order."""
    if kind == "out":
        return [None]
    if kind in ("cut", "wide"):
        boxes = cuts(p.rule.box) if kind == "cut" else wides(p.rule.box)
        return [p._replace(rule=Rule(b, p.rule.queue)) for b in boxes]
    if kind == "queue":
        return [p._replace(rule=Rule(p.rule.box, q)) for q in ACTIONS if q != p.rule.queue]
    if kind != "moved":
        raise ValueError(f"no kind of damage {kind!r}: {plan.KINDS}")
    here = placed.index(p)
    keys = [x.key for x in placed if x is not p]
    out = []
    for j in range(len(placed)):
        if j != here:
            low = keys[j - 1] if j else keys[0] - 1
            high = keys[j] if j < len(keys) else keys[-1] + 1
            out.append(p._replace(key=(low + high) / 2))
    return out


@lru_cache(maxsize=None)
def base(who: int | str, level: Level) -> Base:
    """A policy's list, damaged. `who` is a policy's index or `hidden/{j}`, and
    `level` a kind's name, or how many damages of drawn kinds."""
    p, pts = policy_of(who), points()
    rng = random.Random(plan.DAMAGE_SEED.format(who=who, level=level))
    many = level if level in plan.MANY else 1
    if level not in plan.LEVELS:
        raise ValueError(f"no level {level!r}: {plan.LEVELS}")
    whole = tuple(Placed(F(i), name, r) for i, (name, r) in enumerate(zip(p.names, p.rules)))
    intact = pts.decide(p.rules)
    redrawn = 0
    while True:
        placed, now, done = whole, intact, []
        while len(done) < many:
            names = {d.before.name for d in done}
            old = rng.choice([x for x in placed if x.name not in names])
            kind = rng.choice(plan.KINDS) if level in plan.MANY else level
            ways = options(kind, placed, old)
            rng.shuffle(ways)
            for new in ways:
                rest = [x for x in placed if x is not old]
                trial = in_order(rest if new is None else rest + [new])
                after = pts.decide(Base.rules_of(trial))
                if pts.otherwise(now, after):
                    placed, now = trial, after
                    done.append(Damage(kind, old, new))
                    break
        if 1 - traffic().share(agreed(now, p)) >= plan.LEAST_GAP:
            return Base(who, level, placed, tuple(done), redrawn)
        redrawn += 1


def stage_bases() -> list[tuple[int, Level]]:
    """The 140, by policy and then by level."""
    return [(i, level) for i in range(plan.POLICIES) for level in plan.LEVELS]


def rehearsal_bases() -> list[tuple[str, Level]]:
    """The hidden policy's 60 damaged copies, by level and then by number."""
    return [(f"hidden/{j}", level) for level in plan.LEVELS
            for j in range(plan.REHEARSED[level])]


# ---------------------------------------------------------------------------
# The arrivals, the channel and the reviewers
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def arrivals() -> tuple[Box, ...]:
    return tuple(ticket_of(c) for c in generate_corpus(plan.N, seed=plan.SEED))


def labels(p: Policy) -> tuple[str, ...]:
    """The policy's queue at each arrival."""
    return _labels(p.who)


@lru_cache(maxsize=None)
def _labels(who: int | str) -> tuple[str, ...]:
    truth, out = policy_of(who).truth, []
    for t in arrivals():
        bit = points().mask(t)
        out.append(next(q for q, m in zip(ACTIONS, truth) if m & bit))
    return tuple(out)


def reports(k: int) -> tuple[bool, ...]:
    """Whether a wrong decision at each arrival is reported under draw `k`, 1 to 3."""
    return tuple(CP.reportable(plan.COVERAGE, d) for d in CP.draws(plan.DRAWS[k - 1]))


def beliefs(says: Sequence[str], seed: str, err: F) -> tuple[str, ...]:
    """What a reviewer who errs holds at each arrival: one belief for each
    distinct ticket, drawn at its first arrival."""
    rng = random.Random(seed)
    held: dict[Box, str] = {}
    for t, q in zip(arrivals(), says):
        if t not in held:
            c, p = rng.random(), rng.random()
            others = [x for x in ACTIONS if x != q]
            held[t] = q if c >= err else others[int(len(others) * p)]
    return tuple(held[t] for t in arrivals())


def reviewer_seed(who: int | str, level: Level | None, k: int, err: F) -> str:
    """`err` is written as the fraction it is; a recorded compile has no level."""
    if level is None:
        return plan.COMPILE_REVIEWER_SEED.format(who=who, k=k, err=err)
    return plan.REVIEWER_SEED.format(who=who, level=level, k=k, err=err)


def channel(says: Sequence[str], k: int) -> Channel:
    return Channel(arrivals(), says, reports(k))


# ---------------------------------------------------------------------------
# The recorded compiles
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def compile_rules(name: str) -> Rules:
    """One of §0's four recorded compiles, as the list rung 2's engine took."""
    rows = json.loads(plan.COMPILES[name].read_text())["rows"]
    payload, = (r["payload"] for r in rows if r["id"] == name)
    return from_answer(rules_of(payload)[0], points().space)[0]


# ---------------------------------------------------------------------------
# The digests of §7
# ---------------------------------------------------------------------------

def sha(x: Any) -> str:
    return hashlib.sha256(json.dumps(x, separators=(",", ":")).encode()).hexdigest()


def written(rules: Iterable[Rule]) -> list[Any]:
    return [[values(r.box), r.queue] for r in rules]
