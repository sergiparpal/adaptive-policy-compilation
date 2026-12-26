"""
The gate and the constants of `PLAN_SELFCHECK.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_SELFCHECK.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds or writes anything. No flag skips it. **Nothing here
spends, and the gate binds anyway**: what it protects is not money but the order
of events, that §0 was signed before any figure that could inform it existed.

THE CONSTANTS are §9's, with §7's digests and §1's counts, fixed before any arm
had run on one of the twenty policies. `tests/test_selfcheck.py` pins every one
by value, so that moving one after a figure exists is visible in a diff. The
family, the damages, the channel and the reviewers' rates are `PLAN_EDIT.md`'s,
imported.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from edit import plan as EP
from reuse import plan as reuse_plan

PLAN = Path("PLAN_SELFCHECK.md")
OUT = Path("results_selfcheck")
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §9: the material, PLAN_EDIT.md's family under seeds of its own -----------
POLICIES = 20
KINDS, MANY, LEVELS = EP.KINDS, EP.MANY, EP.LEVELS
RHO, STEPS, LEAST_GAP = EP.RHO, EP.STEPS, EP.LEAST_GAP
POLICY_SEED = "PLAN_SELFCHECK/policy/{i}"
DAMAGE_SEED = "PLAN_SELFCHECK/damage/{who}/{level}"
REVIEWER_SEED = "PLAN_SELFCHECK/reviewer/{who}/{level}/{k}/{err}"
COIN_SEED = "PLAN_SELFCHECK/coin/{who}/{level}/{k}"

# --- §9: the channel ----------------------------------------------------------
DRAWS = EP.DRAWS
COVERAGE = EP.COVERAGE             # 1/2
N = EP.N                           # 2,000 arrivals
QUARTER = N // 4                   # SC-h reads what stands broken at the end of each

# --- §9: the check, in silent passes for each notice a change puts right ------
AT_DECIDED = 2 / COVERAGE - 1      # 3
AT_UNDECIDED = 1
OTHER_WEIGHTS = {"weighs_1": 1, "weighs_7": 7}      # at a decided ticket

# --- §9: the arms, in this order ----------------------------------------------
ARMS = ("checked", "checked_100", "checked_20", "weighs_1", "weighs_7", "coin", "coin_each")
# PLAN_EDIT.md's two, under each of the three reviewers
BESIDE = ("told", "table", "told_100", "table_100", "told_20", "table_20")
EVERY_ARM = (*BESIDE, *ARMS)
ERRS = {a: err for a in EVERY_ARM for end, err in zip(("_100", "_20"), EP.RATES)
        if a.endswith(end)}
# what `results_edit/score.json` calls the six
IN_EDIT = dict(zip(BESIDE, ("told", "table", "errs_100", "table_errs_100", "errs_20",
                            "table_errs_20")))

# --- §9: the lines of the rows ------------------------------------------------
SC_A = SC_C = F(9, 10)             # a share of runs above the untouched base
SC_B = F(4, 5)                     # the median gap closed, six damages
SC_D = SC_E = SC_F = SC_G = F(1, 100)      # of the traffic, one damage
LINES = {"SC-a": SC_A, "SC-b": SC_B, "SC-c": SC_C, "SC-d": SC_D, "SC-e": SC_E,
         "SC-f": SC_F, "SC-g": SC_G}                 # every row holds at >=
ROW_MANY = 6                       # the level SC-b and SC-c read; the others read one damage

# --- §1's counts, as the plan prints them: SC-g1 brings them back -------------
# gap by traffic, quartiles | most | gap over the space, quartiles | wrong arrivals, median |
# notices, least · median | no rule · absent · beaten
COUNTED = {
    "bases": {
        "out": "0.0153 · 0.0219 · 0.0782 | 0.2178 | 0.0060 · 0.0196 · 0.1045 | 43.5 | 8 · 27 | "
               "0.01 · 0.83 · 0.16",
        "cut": "0.0174 · 0.0378 · 0.0971 | 0.3334 | 0.0051 · 0.0116 · 0.0727 | 71.5 | 7 · 38 | "
               "0.00 · 0.80 · 0.20",
        "wide": "0.0152 · 0.0639 · 0.1214 | 0.2945 | 0.0061 · 0.0315 · 0.1175 | 121 | 9 · 63 | "
                "0.00 · 0.00 · 1.00",
        "queue": "0.0149 · 0.0250 · 0.0475 | 0.0794 | 0.0029 · 0.0138 · 0.0294 | 52 | 5 · 26.5 | "
                 "0.00 · 0.55 · 0.45",
        "moved": "0.0166 · 0.0327 · 0.0557 | 0.2267 | 0.0126 · 0.0305 · 0.0881 | 54.5 | 6 · 28 | "
                 "0.00 · 0.00 · 1.00",
        "3": "0.0293 · 0.0564 · 0.1730 | 0.4338 | 0.0252 · 0.0476 · 0.1550 | 116.5 | 13 · 60 | "
             "0.00 · 0.58 · 0.42",
        "6": "0.0801 · 0.1052 · 0.1586 | 0.4590 | 0.0429 · 0.1109 · 0.1777 | 210.5 | 41 · 112 | "
             "0.09 · 0.45 · 0.46",
        "one damage": "0.0159 · 0.0308 · 0.0719 | 0.3334 | 0.0058 · 0.0196 · 0.0886 | 56 | "
                      "5 · 30 | 0.00 · 0.41 · 0.59"},
    "least_notices": 5,
    "with_an_undecided_arrival": 17,
    "one_damage_under_a_tenth": 81,
}

# --- §7: the digests ----------------------------------------------------------
POLICIES_SHA = "a817fde467bb5aaa6801f87489f8506c889a6561749b56bd8529a4fbd608981f"
BASES_SHA = "604fd56da23b98ab78e4f100fee4da5afe0530ffa6eaa97e4d577b316dd67515"
REHEARSAL_SHA = "82993eb92c723a92d9b5406ea4e60fb4aeefced90f6867da85a5571adba41be5"


# --- the gate -----------------------------------------------------------------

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
