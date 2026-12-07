"""
The gate and the constants of `PLAN_ERRING.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_ERRING.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds or writes anything. No flag skips it. **Nothing here
spends, and the gate binds anyway**: what it protects is not money but the order
of events, that §0 was signed before any figure that could inform it existed.

THE CONSTANTS are §9's, fixed before any figure of the plan existed.
`PLAN_NESTED.md`'s are imported from `nested/plan.py`, never retyped, and
`tests/test_erring.py` pins that they are the same objects. Every other one is
pinned by value, so that moving one after a figure exists is visible in a diff.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from nested import plan as NP
from reuse import plan as reuse_plan

PLAN = Path("PLAN_ERRING.md")
OUT = Path("results_erring")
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
DRAWS = NP.DRAWS
DRAW_SEED = NP.DRAW_SEED
DRAW_OFFSET = NP.DRAW_OFFSET
NE_A_LINE = NP.NE_A_LINE
NE_D_LINE = NP.NE_D_LINE

# --- §9: the questions -------------------------------------------------------
POOL = "arrivals"
KINDS = ("label", "yes_no")

# --- §9: the reviewers -------------------------------------------------------
SHAPES = ("random", "guard", "keep")
RATES = (F(0), F(1, 20), F(1, 10), F(3, 20), F(1, 5), F(1, 4), F(3, 10), F(2, 5),
         F(1, 2), F(3, 5), F(3, 4))
ROW_RATE = F(1, 4)
DRAWN_RATES = (F(1, 4), F(1, 2))
REVIEWERS = 25
REVIEWER_SEED = 22000              # reviewer r draws from random.Random(REVIEWER_SEED + r)
TWENTIETHS = 20                    # every rate is a whole number of twentieths (§3)
TOLERANCE = F(1, 100)              # ER-g2: a reviewer's share of errors over the space

# --- §9: the rows --------------------------------------------------------------
ROW_COUNT = 20                     # of REVIEWERS, in every run
LINES = {"NE-a": NE_A_LINE, "NE-d": NE_D_LINE}
ROWS = {"ER-a": ("random", "label", "NE-a"),
        "ER-b": ("random", "yes_no", "NE-a"),
        "ER-c": ("random", "label", "NE-d"),
        "ER-d": ("random", "yes_no", "NE-d"),
        "ER-e": ("guard", "label", "NE-a"),
        "ER-f": ("keep", "yes_no", "NE-a")}
THIN_COUNTS = (ROW_COUNT - 1, ROW_COUNT)   # one reviewer across the line turns the run

# --- ER-g3: the stand-in truths and the reviewers asked under them -----------
STAND_INS = ("keep", "guard")
STAND_IN_REVIEWERS = 5             # reviewers 0 to 4, at every rate and in every shape

# --- §1: the units that carry each run, as the drafter read them off
# results_nested/score.json's chosen label arm on the arrivals' pool after 50
# answers. Each unit: PLAN_NESTED.md's decision, its answered cells' weights,
# heaviest first, and the queues answered there. ER-g1 reads them again. -----
UNITS_TABLE = {
    "l_r1": {"R0061": ("set aside", (150, 120), ("SECURITY_INCIDENT",) * 2),
             "R0085": ("kept", (840, 840), ("T2_TECHNICAL",) * 2)},
    "l_r2": {"R0265": ("set aside", (425, 150), ("T2_TECHNICAL",) * 2),
             "R0120": ("kept", (315, 315), ("T2_TECHNICAL",) * 2),
             "R0029": ("kept", (820, 640), ("T2_TECHNICAL",) * 2)},
    "l_r3": {"R0104": ("set aside", (315, 315, 220, 200), ("SECURITY_INCIDENT",) * 4),
             "R0016": ("set aside", (75, 25, 20), ("SECURITY_INCIDENT",) * 3),
             "R0210": ("kept", (1640, 840, 582), ("T2_TECHNICAL",) * 3)},
}

# --- §1: the units one answer decides, counted without the truth under keep's
# reaches on the arrivals' pool: [units, their reaches' points]; and the keyword
# units among the ones one cell decides, with their reaches. A unit counts when
# its heaviest askable cell outweighs the rest together: a tie keeps, so one
# answer does not decide it. The draft had counted the seven ties, and ER-g1's
# recount found it before signature. ---
ONE_CELL = {
    "l_r1": {"askable": [29, 35555], "one_cell": [9, 5625], "keyword": {}},
    "l_r2": {"askable": [31, 40360], "one_cell": [11, 14125],
             "keyword": {"R0265": 10080, "R0048": 2520}},
    "l_r3": {"askable": [17, 27215], "one_cell": [8, 1690], "keyword": {}},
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
