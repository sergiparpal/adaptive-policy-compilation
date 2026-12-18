"""
The bases of `PLAN_MODEL_EDIT.md` §3, and what §1 and §7 count of them. This
module reads every policy's truth, and hands the model none of it: the loop gets
the arrivals, the reviewer's queue at each and whether a wrong decision there is
reported, through `edit/editor.py`'s channel, and nothing else.

**The drawing is `edit/material.py`'s, with the seed as an argument.** That
module can draw only its own twenty policies, by its own seeds, so this one
draws with the same steps from this plan's. `ME-g1` holds the copy to the
original: under `PLAN_EDIT.md`'s seeds it gives back that plan's policies and
bases, digest for digest.

**What is not used from `edit/`**: `edit/material.py` keeps a policy's labels by
the policy's index, so its `labels` would read `PLAN_EDIT.md`'s policy `i` for
this plan's. This module keeps its own, and calls `edit/` only where a function
is handed what it reads.
"""

from __future__ import annotations

import random
import statistics
from fractions import Fraction as F
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Sequence

from edit import editor
from edit import material as M
from edit import plan as EP
from edit.editor import Channel
from edit.lists import ORDERED, WHOLE, Box, Decided, Rules, queue_at, values
from harness.domain import ACTIONS
from sensitivity import generator as G

from . import plan

Policy, Base = M.Policy, M.Base


# ---------------------------------------------------------------------------
# The policies and their bases
# ---------------------------------------------------------------------------

def drawn(i: int, seed: str = plan.POLICY_SEED) -> Policy:
    """The `i`-th policy of the family under `seed`: a draw from its own stream
    until one comes that is not a dead end, as `edit.material.policy` draws."""
    rng = random.Random(seed.format(i=i))
    while True:
        try:
            member, ext = G.draw(rng, EP.RHO, M.points().space)
        except G.DeadEnd:
            continue
        return M._policy(i, member, ext)


@lru_cache(maxsize=None)
def policy(i: int) -> Policy:
    if i not in range(plan.BASES):
        raise ValueError(f"no policy {i!r}: 0 to {plan.BASES - 1}")
    return drawn(i)


def policy_of(who: int | str) -> Policy:
    """`hidden/{j}` is a copy of the hidden policy; an index, one of the twenty."""
    return policy(who) if isinstance(who, int) else M.hidden()


def damaged(p: Policy, who: int | str, level: int | str,
            seed: str = plan.DAMAGE_SEED) -> Base:
    """`edit.material.base`, on the policy it is handed and under `seed`."""
    pts = M.points()
    rng = random.Random(seed.format(who=who, level=level))
    many = level if level in EP.MANY else 1
    whole = tuple(M.Placed(F(i), name, r) for i, (name, r) in enumerate(zip(p.names, p.rules)))
    intact = pts.decide(p.rules)
    redrawn = 0
    while True:
        placed, now, done = whole, intact, []
        while len(done) < many:
            names = {d.before.name for d in done}
            old = rng.choice([x for x in placed if x.name not in names])
            kind = rng.choice(EP.KINDS) if level in EP.MANY else level
            ways = M.options(kind, placed, old)
            rng.shuffle(ways)
            for new in ways:
                rest = [x for x in placed if x is not old]
                trial = M.in_order(rest if new is None else rest + [new])
                after = pts.decide(Base.rules_of(trial))
                if pts.otherwise(now, after):
                    placed, now = trial, after
                    done.append(M.Damage(kind, old, new))
                    break
        if 1 - M.traffic().share(M.agreed(now, p)) >= EP.LEAST_GAP:
            return Base(who, level, placed, tuple(done), redrawn)
        redrawn += 1


@lru_cache(maxsize=None)
def base(who: int | str, level: int | str) -> Base:
    """One of this plan's sixty. The smoke run's two are `PLAN_EDIT.md`'s, and
    `smoke_base` gives them: the same `who` and `level` name another base
    there."""
    if (who, level) not in {(w, l) for g in plan.GROUPS for w, l, _ in plan.bases(g)}:
        raise ValueError(f"no base {who!r} {level!r} in this plan")
    return damaged(policy_of(who), who, level)


def smoke_base(who: int | str, level: int | str) -> tuple[Policy, Base]:
    """One of the smoke run's bases, with its policy: `PLAN_EDIT.md`'s, called."""
    if (who, level) not in {(w, l) for w, l, _ in plan.SMOKE_BASES}:
        raise ValueError(f"no smoke base {who!r} {level!r}")
    return M.policy_of(who), M.base(who, level)


# ---------------------------------------------------------------------------
# What the reviewer says, and the channel
# ---------------------------------------------------------------------------

def labels(p: Policy) -> tuple[str, ...]:
    """The policy's queue at each arrival, kept by the policy's own truth."""
    return _labels(p.truth)


@lru_cache(maxsize=None)
def _labels(truth: tuple[int, ...]) -> tuple[str, ...]:
    out = []
    for t in M.arrivals():
        bit = M.points().mask(t)
        out.append(next(q for q, m in zip(ACTIONS, truth) if m & bit))
    return tuple(out)


def channel(p: Policy, k: int) -> editor.Channel:
    """What a run hears under draw `k`, 1 to 3: the arrivals, the policy's queue
    at each, and whether a wrong decision there is reported."""
    return editor.Channel(M.arrivals(), labels(p), M.reports(k))


# ---------------------------------------------------------------------------
# §1's counts, and whether a damage shows (§6)
# ---------------------------------------------------------------------------

def shows(box: Box) -> bool:
    """An ordered attribute whose allowed values have a hole: severities 2 and 4
    and not 3. No rule of the family has one."""
    for b, whole, ordered in zip(box, WHOLE, ORDERED):
        if ordered and b != whole and b:
            low, high = b & -b, 1 << (b.bit_length() - 1)
            if b != high * 2 - low:
                return True
    return False


def showing(b: Base) -> bool:
    return any(shows(r.box) for r in b.rules)


def of_base(who: int | str, level: int | str, k: int) -> dict[str, Any]:
    """One base, untouched: its gap by traffic and over the space, the arrivals
    it decides wrongly, the distinct tickets a notice would name if nothing were
    changed, and the traffic it loses by why."""
    p, b, pts, t = policy_of(who), base(who, level), M.points(), M.traffic()
    d = pts.decide(b.rules)
    good = M.agreed(d, p)
    says, reports = labels(p), M.reports(k)
    wrong, seen = 0, set()
    for j, ticket in enumerate(M.arrivals()):
        x = queue_at(d, pts.mask(ticket))
        if x != says[j]:
            wrong += 1
            if x is None or reports[j]:
                seen.add(ticket)
    return {"gap": 1 - t.share(good), "space": 1 - F(good.bit_count(), pts.n),
            "wrong": wrong, "tickets": len(seen),
            "parts": [t.share(m) for m in M.lost(b.rules, d, p)], "showing": showing(b)}


def printed(xs: Sequence[Any], places: int) -> str:
    return " · ".join(f"{float(x):.{places}f}" for x in xs)


def median(xs: Sequence[int]) -> str:
    m = statistics.median(xs)
    return str(int(m)) if m == int(m) else f"{m:.1f}"


def counted() -> dict[str, Any]:
    """§1's table, its notes and §6's count of bases whose damage shows, as the
    plan prints them."""
    table, under, capped, show = {}, {}, 0, {}
    for g in plan.GROUPS:
        rows = [of_base(w, l, k) for w, l, k in plan.bases(g)]
        gaps = [r["gap"] for r in rows]
        lost = [sum(r["parts"][i] for r in rows) for i in range(3)]
        table[g] = " | ".join((
            printed(statistics.quantiles(gaps, n=4), 4),
            printed((min(gaps), max(gaps)), 4),
            printed(statistics.quantiles([r["space"] for r in rows], n=4), 4),
            median([r["wrong"] for r in rows]),
            f"{min(r['tickets'] for r in rows)} · {median([r['tickets'] for r in rows])}",
            printed([x / sum(lost) for x in lost], 2)))
        under[g] = sum(r["tickets"] < plan.NOTICES for r in rows)
        capped += sum(min(plan.NOTICES, r["tickets"]) for r in rows)
        show[g] = sum(r["showing"] for r in rows)
    return {"table": table, "under_forty": under, "capped_at_forty": capped,
            "showing": show}


# ---------------------------------------------------------------------------
# §7's digests
# ---------------------------------------------------------------------------

def written(rules: Rules) -> list[Any]:
    return M.written(rules)


def digests(policy_seed: str = plan.POLICY_SEED, damage_seed: str = plan.DAMAGE_SEED,
            ) -> dict[str, str]:
    """The twenty policies' and each group's bases', drawn under the seeds given."""
    ps = [drawn(i, policy_seed) for i in range(plan.BASES)]
    out = {"policies": M.sha([written(p.rules) for p in ps])}
    for g in plan.GROUPS:
        out[g] = M.sha([written(damaged(ps[w] if isinstance(w, int) else M.hidden(),
                                        w, l, damage_seed).rules)
                        for w, l, _ in plan.bases(g)])
    return out


def decided(rules: Rules) -> Decided:
    return M.points().decide(rules)


# ---------------------------------------------------------------------------
# The runs of the smoke run and of each session
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Job:
    """One run: a base under an arm, with what the loop is handed."""
    session: str
    arm: str
    who: int | str
    level: int | str
    draw: int
    names: str                     # "blank" or "real"
    most: int                      # notices the model hears
    rules: Rules
    channel: Channel

    @property
    def size(self) -> int:
        return plan.SIZES[self.arm]

    def header(self) -> dict[str, Any]:
        """What a partial file must hold to be resumed by this run."""
        return {"plan": str(plan.PLAN), "session": self.session, "arm": self.arm,
                "who": str(self.who), "level": str(self.level), "draw": self.draw,
                "names": self.names, "size": self.size, "most": self.most,
                "asks": plan.ASKS, "model": plan.MODEL, "provider": plan.PROVIDER,
                "settings": plan.settings(), "base_sha": M.sha(written(self.rules))}

    def partial(self) -> Path:
        return plan.partial_path(self.session, self.who,
                                 self.arm if self.session == "smoke" else None)


def jobs_of(session: str) -> list[Job]:
    """The runs of the smoke run or of a session, in the order of `i`."""
    if session == "smoke":
        out = []
        for who, level, k in plan.SMOKE_BASES:
            pol, b = smoke_base(who, level)
            for arm in plan.ARMS:
                out.append(Job(session, arm, who, level, k,
                               "real" if isinstance(who, str) else "blank",
                               plan.SMOKE_NOTICES, b.rules, channel(pol, k)))
        return out
    arm, group = plan.session_of(session)
    return [Job(session, arm, who, level, k, plan.NAMES[group], plan.NOTICES,
                base(who, level).rules, channel(policy_of(who), k))
            for who, level, k in plan.bases(group)]
