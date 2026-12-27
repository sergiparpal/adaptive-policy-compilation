"""
The gate and the constants of `PLAN_DRIFT.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_DRIFT.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds or writes anything. No flag skips it. **Nothing here
spends, and the gate binds anyway**: what it protects is not money but the order
of events, that §0 was signed before any figure that could inform it existed.

THE CONSTANTS are §9's, with §7's digests and §1's counts, fixed before any arm
had run on one of the twenty policies. `tests/test_drift.py` pins every one by
value, so that moving one after a figure exists is visible in a diff. The family,
the damages and the channel are `PLAN_EDIT.md`'s, and what a notice weighs is
`PLAN_SELFCHECK.md`'s, imported.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from edit import plan as EP
from reuse import plan as reuse_plan
from selfcheck import plan as SP

PLAN = Path("PLAN_DRIFT.md")
OUT = Path("results_drift")
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §9: the material, PLAN_EDIT.md's family under seeds of its own -----------
POLICIES = 20
KINDS, RHO, STEPS, LEAST_GAP = EP.KINDS, EP.RHO, EP.STEPS, EP.LEAST_GAP
DAMAGES = 6                        # the damaged base's
READINGS = 3                       # misreadings a policy has, and scattered reviewers
POLICY_SEED = "PLAN_DRIFT/policy/{i}"
DAMAGE_SEED = "PLAN_DRIFT/damage/{who}/{level}"
CHANGE_SEED = "PLAN_DRIFT/change/{i}/{kind}"
MISREAD_SEED = "PLAN_DRIFT/misread/{i}"
SCATTER_SEED = "PLAN_DRIFT/scatter/{i}/{n}"

# --- §9: the channel ----------------------------------------------------------
DRAWS = EP.DRAWS
COVERAGE = EP.COVERAGE             # 1/2
N = EP.N                           # 2,000 arrivals

# --- §9: the change, the misreading and the forgetting ------------------------
CHANGE = 1000                      # the first arrival decided under the new policy
CHANGED = (F(1, 20), F(1, 4))      # the traffic a change moves, both ends included
MISREAD = (F(1, 100), F(1, 20))    # and a misreading
WINDOW = 500

# --- §9: the check, PLAN_SELFCHECK.md's ---------------------------------------
AT_DECIDED, AT_UNDECIDED = SP.AT_DECIDED, SP.AT_UNDECIDED      # 3 and 1

# --- §9: the arms, in this order, and where each one runs ---------------------
ARMS = ("told", "no_memory", "forgets", "window", "checked", "checked_forgets",
        "checked_window", "table")
STARTS = ("six", "right")
PLAYED = {"change": ARMS,
          "misread": ("told", "no_memory", "checked", "table"),
          "scatter": ("told", "no_memory", "checked", "table"),
          "steady": ("told", "window", "checked", "checked_window", "table")}

# --- §9: the lines of the rows ------------------------------------------------
DR_A = DR_E = DR_G = F(9, 10)      # a share of runs
DR_B = DR_C = DR_D = DR_F = DR_H = DR_I = F(1, 100)      # of the traffic
LINES = {"DR-a": DR_A, "DR-b": DR_B, "DR-c": DR_C, "DR-d": DR_D, "DR-e": DR_E,
         "DR-f": DR_F, "DR-g": DR_G, "DR-h": DR_H, "DR-i": DR_I}     # every row holds at >=

# --- §1's counts, as the plan prints them: DR-g1 brings them back -------------
# ways, least · median | traffic moved, quartiles | the base's gap after it, quartiles |
# arrivals whose queue it moves, least · median · most | old answers, median · most | read
COUNTED = {
    "changes": {
        "out": "2 · 5 | 0.0712 · 0.0917 · 0.1180 | 0.1588 · 0.2159 · 0.2719 | "
               "46 · 98 · 156 | 1 · 83 | 11",
        "cut": "38 · 69 | 0.0620 · 0.0835 · 0.1259 | 0.1338 · 0.1658 · 0.2368 | "
               "53 · 87.5 · 188 | 0 · 59 | 9",
        "wide": "7 · 22 | 0.0699 · 0.0841 · 0.1140 | 0.1567 · 0.1908 · 0.2876 | "
                "48 · 93 · 202 | 3 · 79 | 12",
        "queue": "7 · 35 | 0.0814 · 0.1179 · 0.1543 | 0.1654 · 0.2382 · 0.3587 | "
                 "52 · 118 · 262 | 0 · 93 | 6",
        "moved": "45 · 116.5 | 0.0614 · 0.1033 · 0.1525 | 0.1802 · 0.2286 · 0.3077 | "
                 "42 · 97.5 · 234 | 0.5 · 46 | 10",
        "all": "2 · 35 | 0.0696 · 0.0975 · 0.1298 | 0.1596 · 0.2070 · 0.3000 | "
               "42 · 97.5 · 262 | 0 · 93 | 48"},
    "bases": "0.0643, 0.1176 and 0.2101",
    "bases_ends": "0.0270 at least and 0.5242 at most",
    "changes_that_close_the_gap": 8,
    "changes_with_no_old_answer": 52,
    "old_answers_where_read": "15 in the median",
    "policies_with_none": [4, 6],
    "misreadings": "0.0141, 0.0252 and 0.0353",
    "misread_arrivals": "30, 47 and 66.75",
    "misread_arrivals_ends": "13 at least and 107 at most",
}

# --- §7: the digests ----------------------------------------------------------
DIGESTS = {
    "policies": "646238721fc66fcd94a5ebbde4a413d65b9d98761b7a133f38840594eebb2d88",
    "bases": "9bcb7689f37b6e16093240862719c1e926e0192dc6f6814816e81c851acacbc4",
    "changes": "e37950622d5e6ad5d9cc532910cd2bf78a75cf628f2b32f5795c13b8fcee1df3",
    "misreadings": "cbfdf6a591909762564f8710063157f7ea449029fc47a7e0042ab20a265a52f1",
    "scattered": "a1bd000315eb30aa2716aed457189fc64eb000320d6cad42c210e40535a8e0ab",
}
REHEARSED_R1_SHA = "b9fdf3f487848e13af03a511bddc8310d8de7b6ad5da1ff8d4fc5784034b8869"
REHEARSED_SHA = "27a8a378492f4c3616ddb7dd86512517456ba7f364d6b93f00bae08ce3f2154a"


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
