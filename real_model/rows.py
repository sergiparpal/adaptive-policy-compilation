"""
`OM-a` TO `OM-f` OF `PLAN_REAL_MODEL.md` §0, and its arithmetic, from numbers alone:
each list's later arrivals, how many of them each arm decided right, and how much more
often the model's first answer was exact than the line that had decided.

Everything is whole counts and fractions until it is written down, so 3.10 and 3.12 read
the rows alike.
"""

from __future__ import annotations

import random
from fractions import Fraction as F
from statistics import median
from typing import Any, Callable, NamedTuple, Sequence

from . import plan
from .plan import CLIMBS, FREE, LINE, MODEL_ARM, REFERENCE, UNTOUCHED


class Standing(NamedTuple):
    """Where a list stands: its arrivals after the first quarter, those each arm decided
    right, and `OM-e`'s difference, None under five notices."""
    case: str
    of: int
    right: dict[str, int]
    exact: F | None = None

    def less(self, a: str, b: str) -> F:
        return F(self.right[a] - self.right[b], self.of)


Some = Sequence[Standing]


def share(some: Some, passes: Callable[[Standing], bool]) -> F | None:
    return F(sum(map(passes, some)), len(some)) if some else None


def middle(xs: Sequence[F]) -> F | None:
    return F(median(xs)) if xs else None


def above_all(s: Standing, arm: str = MODEL_ARM) -> bool:
    return all(s.right[arm] > s.right[a] for a in (UNTOUCHED, *FREE) if a != arm)


def om_a(some: Some, arm: str = MODEL_ARM) -> F | None:
    return share(some, lambda s: above_all(s, arm))


def om_b(some: Some, arm: str = MODEL_ARM) -> F | None:
    return middle([s.less(arm, LINE) for s in some])


def om_c(some: Some, arm: str = MODEL_ARM) -> F | None:
    left = sum(s.right[REFERENCE] - s.right[CLIMBS] for s in some)
    return F(sum(s.right[arm] - s.right[CLIMBS] for s in some), left) if left > 0 else None


def om_d(some: Some, arm: str = MODEL_ARM) -> F | None:
    return share(some, lambda s: s.right[arm] >= s.right[CLIMBS])


def om_e(some: Some) -> F | None:
    return middle([s.exact for s in some if s.exact is not None])


def om_f(some: Some) -> F | None:
    return share(some, lambda s: s.less(REFERENCE, CLIMBS) >= plan.ROOM)


ROWS: dict[str, tuple[Callable[[Some], "F | None"], str]] = {
    "OM-a": (om_a, "of the flagged lists, those where model is above untouched and above every "
                   "free arm"),
    "OM-b": (om_b, "the median over the flagged lists of model less line"),
    "OM-c": (om_c, "arrivals decided right, summed over the flagged lists: model less climbs, "
                   "over reference less climbs"),
    "OM-d": (om_d, "of the flagged lists, those where model is not below climbs"),
    "OM-e": (om_e, "the share of notices whose first answer is exact, less the same share for the "
                   "line that had decided: the median over the flagged lists with five notices or "
                   "more"),
    "OM-f": (om_f, "of the flagged lists, those where reference less climbs is 1/20 or more")}


def said(x: F | None) -> float | None:
    return None if x is None else round(float(x), 6)


def exactly(x: F | None) -> dict[str, Any]:
    return {"exact": None if x is None else str(x), "decimal": said(x)}


def adjudicated(name: str, some: Some) -> dict[str, Any]:
    """A row's value and its label: thin when leaving out one list turns it."""
    of, statistic = ROWS[name]
    line, x = plan.LINES[name], of(some)
    out = {"statistic": statistic, "value": exactly(x) | {"of": counted(name, some)},
           "holds_at": ">=", "line": exactly(line)}
    if x is None:
        return out | {"verdict": "unadjudicable", "unadjudicable": True,
                      "why": "nothing to read it on"}
    holds = x >= line
    without = [of([s for s in some if s is not one]) for one in some]
    return out | {"holds": holds,
                  "thin": any(w is not None and (w >= line) != holds for w in without)}


def counted(name: str, some: Some) -> int:
    return sum(s.exact is not None for s in some) if name == "OM-e" else len(some)


def verdicts(some: Some) -> dict[str, Any]:
    return {name: adjudicated(name, some) for name in ROWS}


def tallies(some: Some) -> dict[str, Any]:
    """The rows' statistics where no verdict is read."""
    return {name: exactly(of(some)) | {"of": counted(name, some)} for name, (of, _) in
            ROWS.items()}


# ---------------------------------------------------------------------------
# From the record of the runs
# ---------------------------------------------------------------------------

def later(x: dict[str, Any]) -> int:
    """The arrivals after the first quarter. An arrival's bit is the higher the earlier."""
    return (1 << x["arrivals"] - x["arrivals"] // plan.QUARTER) - 1


def right_of(x: dict[str, Any], among: int) -> dict[str, int]:
    return {arm: (int(bits, 16) & among).bit_count() for arm, bits in x["right"].items()}


def standing(x: dict[str, Any], owned: bool = False) -> Standing:
    """A list of the record; with `owned`, without the arrivals that nobody owns."""
    among = later(x) & ~(int(x["nobody"], 16) if owned else 0)
    some = [a for a in x["asked"] if not (owned and a["nobody"])]
    more = F(sum(a["exact"] - a["line_exact"] for a in some), len(some)) \
        if len(some) >= plan.FIVE else None
    return Standing(x["case"], among.bit_count(), right_of(x, among), more)


# ---------------------------------------------------------------------------
# §0's arithmetic
# ---------------------------------------------------------------------------

def often(name: str, some: Sequence[Sequence[Standing]],
          rows: Sequence[Callable[[Some], "F | None"]], lines: Sequence[F]) -> list[str]:
    """How often each row would hold on as many lists as the flag takes, drawn from some
    with replacement, one of the times each was played at random."""
    rng, held = random.Random(name), [0] * len(rows)
    for _ in range(plan.TIMES):
        drawn = [rng.choice(rng.choice(some)) for _ in range(plan.COUNTS["lists"]["flagged"])]
        for i, (row, line) in enumerate(zip(rows, lines)):
            x = row(drawn)
            held[i] += x is not None and x >= line
    return [f"{x / plan.TIMES:.2f}" for x in held]
