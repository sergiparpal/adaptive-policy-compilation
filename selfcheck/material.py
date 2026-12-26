"""
Where every run of `PLAN_SELFCHECK.md` starts, and what it hears. This module
reads every policy's truth, and hands the edit none of it.

**A start has a name.**
- An index, 0 to 19, is one of this plan's twenty new policies. They are drawn as
  `PLAN_EDIT.md`'s were, by `model_edit/material.py`'s two functions, which take
  the seed as an argument.
- `edit/{i}` is one of `PLAN_EDIT.md`'s twenty, `hidden/{j}` a damaged copy of the
  hidden policy, and any other name one of the four recorded compiles. All of
  them are the rehearsal's, come from `edit/`, and keep that plan's seeds.

**The coin's seed is this plan's everywhere.** It names `PLAN_EDIT.md`'s policies
by their index alone, as the drafter's rehearsal did.
"""

from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache
from typing import Any

from edit import material as M
from edit import plan as EP
from edit import runs as ER
from edit.editor import Channel
from model_edit import material as MM
from model_edit import plan as MP

from . import plan

Who, Level = int | str, M.Level | None
Base_of = tuple[Who, Level]
OF_EDIT = "edit/"


# ---------------------------------------------------------------------------
# The starts
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def policy(i: int) -> M.Policy:
    """The `i`-th of this plan's twenty."""
    if i not in range(plan.POLICIES):
        raise ValueError(f"no policy {i!r}: 0 to {plan.POLICIES - 1}")
    return MM.drawn(i, plan.POLICY_SEED)


@lru_cache(maxsize=None)
def base(i: int, level: M.Level) -> M.Base:
    if level not in plan.LEVELS:
        raise ValueError(f"no level {level!r}: {plan.LEVELS}")
    return MM.damaged(policy(i), i, level, plan.DAMAGE_SEED)


def in_edit(who: str) -> Who:
    """What `edit/` calls a start of the rehearsal."""
    return int(who.removeprefix(OF_EDIT)) if who.startswith(OF_EDIT) else who


@lru_cache(maxsize=64)
def start(who: Who, level: Level) -> ER.Start:
    """A list before any notice, and what it has wrong."""
    if isinstance(who, str):
        return ER.start(in_edit(who), level)
    p, b = policy(who), base(who, level)
    d = M.points().decide(b.rules)
    return ER.Start(b.rules, p, b, d, M.agreed(d, p), M.lost(b.rules, d, p))


def labels(who: Who, level: Level) -> tuple[str, ...]:
    """The policy's queue at each arrival. `edit/material.py` keeps its own by the
    policy's index, which would name another policy here."""
    return MM.labels(start(who, level).policy)


def hears(who: Who, level: Level, k: int, err: F | None) -> Channel:
    """The policy's queue at every arrival, or what a reviewer who errs holds
    there, with the arrivals draw `k` reports."""
    says = labels(who, level)
    if err is not None:
        seed = (M.reviewer_seed(in_edit(who), level, k, err) if isinstance(who, str)
                else plan.REVIEWER_SEED.format(who=who, level=level, k=k, err=err))
        says = M.beliefs(says, seed, err)
    return M.channel(says, k)


def coin_seed(who: Who, level: Level, k: int) -> str:
    return plan.COIN_SEED.format(who=in_edit(who) if isinstance(who, str) else who,
                                 level=level, k=k)


# ---------------------------------------------------------------------------
# The sets of starts, each in the order its digest reads
# ---------------------------------------------------------------------------

def stage_bases() -> list[Base_of]:
    """The 140 new bases, by policy and then by level."""
    return [(i, level) for i in range(plan.POLICIES) for level in plan.LEVELS]


def edit_bases() -> list[Base_of]:
    """`PLAN_EDIT.md`'s 140, in its order."""
    return [(f"{OF_EDIT}{i}", level) for i, level in M.stage_bases()]


def copies() -> list[Base_of]:
    """The hidden policy's 60 damaged copies, in `PLAN_EDIT.md`'s order."""
    return list(M.rehearsal_bases())


def compiles() -> list[Base_of]:
    return [(name, None) for name in EP.COMPILES]


def rehearsal() -> list[Base_of]:
    return [*edit_bases(), *copies(), *compiles()]


# ---------------------------------------------------------------------------
# §7's digests
# ---------------------------------------------------------------------------

def digests() -> dict[str, str]:
    return {"policies": M.sha([M.written(policy(i).rules) for i in range(plan.POLICIES)]),
            "bases": M.sha([M.written(base(*b).rules) for b in stage_bases()])}


def other_policies() -> dict[str, Any]:
    """The policies none of the twenty may be, by the plan that spent them."""
    return {"PLAN_EDIT.md": [M.policy(i).rules for i in range(EP.POLICIES)],
            "PLAN_MODEL_EDIT.md": [MM.drawn(i, MP.POLICY_SEED).rules for i in range(MP.BASES)],
            "the hidden policy": [M.hidden().rules]}
