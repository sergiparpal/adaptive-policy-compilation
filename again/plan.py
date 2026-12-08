"""
The gate and the constants of `PLAN_AGAIN.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_AGAIN.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds or writes anything. No flag skips it. **Nothing here
spends, and the gate binds anyway**: what it protects is not money but the order
of events, that §0 was signed before any figure that could inform it existed.

THE CONSTANTS are §9's, fixed before any figure of the plan existed.
`PLAN_NESTED.md`'s are imported from `nested/plan.py` and `PLAN_ERRING.md`'s
from `erring/plan.py`, never retyped, and `tests/test_again.py` pins that they
are the same objects. Every other one is pinned by value, so that moving one
after a figure exists is visible in a diff.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from erring import plan as EP
from nested import plan as NP
from reuse import plan as reuse_plan

PLAN = Path("PLAN_AGAIN.md")
OUT = Path("results_again")
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- PLAN_NESTED.md's, imported and pinned equal -----------------------------
L_RUNS = NP.L_RUNS
N_SPACE = NP.N_SPACE
RANKING_INDEX = NP.RANKING_INDEX
UNIT_ORDER = NP.UNIT_ORDER
DEFAULT = NP.DEFAULT
SET_ASIDE_ABOVE = NP.SET_ASIDE_ABOVE
BUDGETS = NP.BUDGETS
ROW_BUDGET = NP.ROW_BUDGET
NE_A_LINE = NP.NE_A_LINE
NE_D_LINE = NP.NE_D_LINE

# --- PLAN_ERRING.md's, imported and pinned equal -----------------------------
POOL = EP.POOL
KINDS = EP.KINDS
RATES = EP.RATES
TWENTIETHS = EP.TWENTIETHS
REVIEWERS = EP.REVIEWERS           # PLAN_ERRING.md's 25, read for the curve
REVIEWER_SEED = EP.REVIEWER_SEED   # erring/noise.py's reviewer r: random.Random(REVIEWER_SEED + r)

# --- §9: the arms and the reviewers -------------------------------------------
ARMS = ("plain", "repeat", "spread")
TRIGGERED = ("repeat", "spread")   # the arms whose trigger acts; plain is nested.select.chosen
SHAPE = "random"
ROW_RATE = F(1, 4)
ROW_REVIEWERS = 200
REVIEWER_OFFSET = 1000             # this plan's reviewer r is erring/noise.py's reviewer 1000 + r
BY_CELL_REVIEWERS = 25             # reviewer by cell r answers a cell as reviewer r its first ticket
TOLERANCE = F(1, 100)              # AG-g2: a reviewer's share of errors over the space, as ER-g2's

# --- §9: the trigger -----------------------------------------------------------
MIN_ANSWERED = 2                   # answered cells a unit's reach needs before it can hang
EXTRA = 2                          # trigger answers a unit may draw over an arm
TRY_ORDER = "most points in a unit's reach first, ties in the builder's order"

# --- §9: the rows --------------------------------------------------------------
# Each row: the arm, its comparator and the kind; the statistic is the mean,
# over the ROW_REVIEWERS, of the arm's right points after ROW_BUDGET answers
# minus the comparator's under the same reviewer, over N_SPACE.
ROWS = {"AG-a": ("repeat", "plain", "label"),
        "AG-b": ("repeat", "plain", "yes_no"),
        "AG-c": ("spread", "plain", "label"),
        "AG-d": ("spread", "plain", "yes_no"),
        "AG-e": ("spread", "repeat", "label"),
        "AG-f": ("spread", "repeat", "yes_no")}
LINE = 0                           # a run holds when its mean is above it; a tie refutes
THIN = "a run is thin when leaving out one reviewer turns it"

# --- AG-g2 and AG-g3: the stand-ins, which read no truth ---------------------
STAND_IN_SEED = 22999              # AG-g2's stand-in codes: random.Random(22999), below the reviewers'
STAND_INS = ("keep", "guard")
STAND_IN_REVIEWERS = 5             # this plan's reviewers 0 to 4, at every rate above 0

# --- §1's counts, read without the truth on the arrivals' pool, which AG-g1
# recomputes. "pool": its tickets, its cells, the cells with two tickets or
# more and with three or more. "askable": under keep's reaches, the units whose
# reach holds a cell of the pool and their reaches' points, and of them those
# whose heaviest askable cell, ties to the lowest, holds a second ticket, with
# their points. "one_cell": the same for the units one cell decides, whose
# heaviest askable cell outweighs the rest together (`erring/gates.py`). ---
CELL_COUNTS = {
    "l_r1": {"pool": [1241, 537, 267, 143], "askable": [29, 35555, 19, 19795],
             "one_cell": [9, 5625, 7, 4125]},
    "l_r2": {"pool": [1122, 499, 247, 130], "askable": [31, 40360, 24, 25625],
             "one_cell": [11, 14125, 10, 14075]},
    "l_r3": {"pool": [1076, 425, 202, 134], "askable": [17, 27215, 10, 6700],
             "one_cell": [8, 1690, 5, 1335]},
}

# --- §1's carriers: PLAN_ERRING.md §1's eight units, as results_nested/score.json's
# chosen label arm on the arrivals' pool holds them after 50 answers: its
# decision, and its answered cells' weights with their arriving tickets,
# heaviest first, then most tickets. AG-g1 reads them again. ---
CARRIERS = {
    "l_r1": {"R0061": ("set aside", ((150, 1), (120, 1))),
             "R0085": ("kept", ((840, 2), (840, 2)))},
    "l_r2": {"R0265": ("set aside", ((425, 2), (150, 2))),
             "R0120": ("kept", ((315, 1), (315, 1))),
             "R0029": ("kept", ((820, 15), (640, 6)))},
    "l_r3": {"R0104": ("set aside", ((315, 1), (315, 1), (220, 1), (200, 1))),
             "R0016": ("set aside", ((75, 1), (25, 1), (20, 1))),
             "R0210": ("kept", ((1640, 4), (840, 1), (582, 1)))},
}


# --- the gate ----------------------------------------------------------------

def gate_signature(path: Path = PLAN) -> dict:
    """Every signature line of this plan filled in, and at least one."""
    return reuse_plan.gate_signature(path, minimum=MIN_SIGNATURES)


def refuse_unsigned(what: str, path: Path = PLAN) -> dict:
    """Exit before anything is measured or written while §0 is unsigned."""
    gate = gate_signature(path)
    if not gate["passes"]:
        sys.exit(f"\nREFUSED: {what} while {path.name} is unsigned — "
                 f"{gate['found']} signature line(s), {gate['unsigned']} blank.\n"
                 "  A model may draft a band and may not sign one. Nothing was "
                 "measured and nothing was written.\n")
    return gate
