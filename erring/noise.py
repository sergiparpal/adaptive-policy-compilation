"""
THE REVIEWERS of `PLAN_ERRING.md` §3: one coin per point, and three shapes of
error.

**The draws.** Reviewer `r` draws from `random.Random(REVIEWER_SEED + r)`, at
every point of the space in order: first its coin, then its pick. Every run,
shape and rate reads the same draws, so a reviewer's errors at a rate lie among
its errors at every higher rate, and two shapes err together where both can.

**Read exactly.** `random.random()` draws a whole number of 2**-53, and each
draw is read as that whole number:
- **the coin's twentieth** is `floor(20 * coin)`. Every rate of the plan is a
  whole number `a` of twentieths, so `coin < rate` exactly when the twentieth is
  below `a`;
- **the pick's seventh** is `floor(7 * pick)`.

`ER-g2` checks that every draw is a whole number of 2**-53.

**A reviewer** `(shape, rate, r)` holds a queue at every point. It is handed the
queue codes it answers from, one per point, and holds that code wherever its
coin's twentieth is at or above the rate's. Below it:
- **at random** it holds the queue the seventh names among the seven others,
  counted in `ACTIONS`' order;
- **toward a lean** it holds the lean's decision there, where that decision is a
  queue other than the code it was handed; elsewhere it holds the code.

At rate 0 every shape holds the codes it was handed.

This module is handed the codes and the lean's decisions, point by point. It
names no source of them, and `ER-g2` reads its names and its string literals.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from fractions import Fraction
from typing import Callable

from harness.domain import ACTIONS
from nested.material import NONE

from . import plan

SHIFT = 53
SCALE = 1 << SHIFT                 # random.random() draws a whole number of 2**-SHIFT
OTHERS = len(ACTIONS) - 1          # the queues an error at random can name


@dataclass(frozen=True)
class Draws:
    """One reviewer's draws at every point of the space."""
    reviewer: int
    twentieth: bytes               # floor(20 * coin), 0 to 19
    seventh: bytes                 # floor(7 * pick), 0 to 6
    whole: bool                    # every draw a whole number of 2**-53


def draws(r: int, n: int = plan.N_SPACE) -> Draws:
    """Reviewer `r`'s coin and pick at every point, in point order."""
    rng = random.Random(plan.REVIEWER_SEED + r)
    tw = bytearray(n)
    sv = bytearray(n)
    whole = True
    for x in range(n):
        coin = rng.random() * SCALE
        pick = rng.random() * SCALE
        a, b = int(coin), int(pick)
        if a != coin or b != pick:
            whole = False
        tw[x] = (plan.TWENTIETHS * a) >> SHIFT
        sv[x] = (OTHERS * b) >> SHIFT
    return Draws(reviewer=r, twentieth=bytes(tw), seventh=bytes(sv), whole=whole)


def twentieths(rate: Fraction) -> int:
    """A rate of the plan as its whole number of twentieths."""
    a = Fraction(rate) * plan.TWENTIETHS
    if a.denominator != 1 or not 0 <= a <= plan.TWENTIETHS:
        raise ValueError(f"a rate of the plan is a whole number of twentieths, not {rate}")
    return int(a)


def held(shape: str, rate: Fraction, d: Draws, codes: bytes,
         lean: bytes | None = None) -> bytes:
    """The queue code reviewer `(shape, rate, d.reviewer)` holds at every point,
    handed the codes it answers from and, toward a lean, the lean's decisions."""
    a = twentieths(rate)
    if len(codes) != len(d.twentieth):
        raise ValueError("a reviewer is handed one code per point")
    if codes and max(codes) >= len(ACTIONS):
        raise ValueError("a reviewer is handed a queue at every point")
    if shape == "random":
        if not a:
            return bytes(codes)
        return bytes((k if k < c else k + 1) if w < a else c
                     for c, w, k in zip(codes, d.twentieth, d.seventh))
    if shape in ("guard", "keep"):
        if lean is None or len(lean) != len(codes):
            raise ValueError("a reviewer who leans is handed the lean's decision at every point")
        if not a:
            return bytes(codes)
        return bytes(l if w < a and l != c and l != NONE else c
                     for c, w, l in zip(codes, d.twentieth, lean))
    raise ValueError(f"no such shape: {shape!r}")


def reviewer(beliefs: bytes) -> Callable[[int], str]:
    """A function from a point to the queue held there, as `nested/select.py`
    takes a reviewer."""
    return lambda x: ACTIONS[beliefs[x]]
