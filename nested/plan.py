"""
The gate and the constants of `PLAN_NESTED.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_NESTED.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds or writes anything. No flag skips it. **Nothing here
spends, and the gate binds anyway**: what it protects is not money but the order
of events, that §0 was signed before any figure that could inform it existed.

THE CONSTANTS are §9's, fixed before any figure of the plan existed, and the
lines are §0's, as exact fractions of the space's 134,400 points or as counts of
the 67,200 outside the keyword half. `tests/test_nested.py` pins every one of
them, so that moving one after a figure exists is visible in a diff.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from reuse import plan as reuse_plan

PLAN = Path("PLAN_NESTED.md")
OUT = Path("results_nested")
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §9: the inputs ----------------------------------------------------------
L_RUNS = ("l_r1", "l_r2", "l_r3")
N_SPACE = 134400
N_HALF = 67200
CONSTRUCTION = "pulled"
RANKING_INDEX = {"l_r1": 24083, "l_r2": 24087, "l_r3": 24083}

# --- §9: the builder ---------------------------------------------------------
UNIT_ORDER = "most points first, ties to the earliest birth"
DEFAULT = "keep"
SET_ASIDE_ABOVE = 0                # a unit is set aside when its evidence is above this

# --- §9: the questions -------------------------------------------------------
POOLS = ("arrivals", "space")
KINDS = ("yes_no", "label")
BUDGETS = (10, 50, 100, 251)
ROW_BUDGET = 50

# --- §9: the draws -----------------------------------------------------------
DRAWS = 25
DRAW_SEED = 21000                  # draw d of a pool and kind: Random(DRAW_SEED + offset + d)
DRAW_OFFSET = {("arrivals", "label"): 0, ("arrivals", "yes_no"): 100,
               ("space", "label"): 200, ("space", "yes_no"): 300}
RANDOM_UNITS_OFFSET = 400          # NE-g's units set aside at random: Random(DRAW_SEED + 400 + d)

# --- §0's lines --------------------------------------------------------------
NE_A_LINE = {"l_r1": F(20147, 26880), "l_r2": F(9221, 13440), "l_r3": F(2279, 3360)}
NE_B_LINE = dict(NE_A_LINE)
NE_D_LINE = {"l_r1": F(5239, 6720), "l_r2": F(2723, 3840), "l_r3": F(5191, 6720)}
NE_E_LINE = {"l_r1": 41935, "l_r2": 45170, "l_r3": 46870}        # points of N_HALF
NE_F_LINE = {"l_r1": F(7, 15), "l_r2": F(13, 15), "l_r3": F(47, 60)}
ROWS = ("NE-a", "NE-b", "NE-c", "NE-d", "NE-e", "NE-f")
ONCALL = "ONCALL_ESCALATION"

# Each row's arm: the arrivals' pool, at ROW_BUDGET answers. NE-b reads the yes
# or no arm; the others read the label arm's configuration.
ROW_KIND = {"NE-a": "label", "NE-b": "yes_no", "NE-c": "label", "NE-d": "label",
            "NE-e": "label", "NE-f": "label"}

# --- §4: the reference figures, as their records hold them -------------------
# Each record's exact fraction. NE-g1 reads them back off the records, and keep
# and the guard reproduce theirs.
REFERENCE = {
    "l_r1": {
        "keep": "20147/26880", "keep_index": 24083,
        "keep_halves": {"keyword": 58800, "outside": 41935},
        "keep_recall": {"T1_GENERAL": "299/522", "T2_TECHNICAL": "3193/3672",
                        "T3_ENGINEERING": "184/409", "BILLING_SPECIALIST": "409/1368",
                        "SECURITY_INCIDENT": "5/6", "ACCOUNT_MANAGER": "99/137",
                        "ONCALL_ESCALATION": "7/15", "SELF_SERVICE_DEFLECT": "327/430"},
        "guard": "419/640", "guard_set_aside": 65,
        "gained": {"points": 14885, "by_queue": {
            "T2_TECHNICAL": 410, "T3_ENGINEERING": 1560, "SECURITY_INCIDENT": 8400,
            "ACCOUNT_MANAGER": 1080, "ONCALL_ESCALATION": 3360, "SELF_SERVICE_DEFLECT": 75}},
        "lost": {"points": 27630, "by_queue": {
            "T1_GENERAL": 1890, "T2_TECHNICAL": 21940, "T3_ENGINEERING": 840,
            "BILLING_SPECIALIST": 405, "SELF_SERVICE_DEFLECT": 2555}},
        "first_lever_label": "10151/13440", "first_lever_yes_no": "10151/13440",
        "at_once": "10193/13440", "best": "5239/6720", "best_index": 22887, "ties": 2,
        "bound": "6019/6720", "loop": "253/448"},
    "l_r2": {
        "keep": "9221/13440", "keep_index": 24087,
        "keep_halves": {"keyword": 47040, "outside": 45170},
        "keep_recall": {"T1_GENERAL": "251/522", "T2_TECHNICAL": "149/216",
                        "T3_ENGINEERING": "317/409", "BILLING_SPECIALIST": "2/3",
                        "SECURITY_INCIDENT": "2/3", "ACCOUNT_MANAGER": "104/137",
                        "ONCALL_ESCALATION": "13/15", "SELF_SERVICE_DEFLECT": "193/430"},
        "guard": "18227/26880", "guard_set_aside": 77,
        "gained": {"points": 20935, "by_queue": {
            "T2_TECHNICAL": 2190, "T3_ENGINEERING": 160, "BILLING_SPECIALIST": 360,
            "SECURITY_INCIDENT": 16800, "ACCOUNT_MANAGER": 480, "ONCALL_ESCALATION": 840,
            "SELF_SERVICE_DEFLECT": 105}},
        "lost": {"points": 22010, "by_queue": {
            "T1_GENERAL": 1935, "T2_TECHNICAL": 16800, "T3_ENGINEERING": 2100,
            "SELF_SERVICE_DEFLECT": 1175}},
        "first_lever_label": "19037/26880", "first_lever_yes_no": "18257/26880",
        "at_once": "3361/5376", "best": "2723/3840", "best_index": 24305, "ties": 3,
        "bound": "11453/13440", "loop": "2269/5376"},
    "l_r3": {
        "keep": "8047/13440", "keep_index": 24083,
        "keep_halves": {"keyword": 33600, "outside": 46870},
        "keep_recall": {"T1_GENERAL": "641/1044", "T2_TECHNICAL": "249/272",
                        "T3_ENGINEERING": "304/409", "BILLING_SPECIALIST": "47/342",
                        "SECURITY_INCIDENT": "1/3", "ACCOUNT_MANAGER": "107/137",
                        "ONCALL_ESCALATION": "47/60", "SELF_SERVICE_DEFLECT": "411/860"},
        "guard": "2279/3360", "guard_set_aside": 39,
        "gained": {"points": 36395, "by_queue": {
            "T2_TECHNICAL": 210, "T3_ENGINEERING": 420, "SECURITY_INCIDENT": 33600,
            "ACCOUNT_MANAGER": 800, "ONCALL_ESCALATION": 1365}},
        "lost": {"points": 25705, "by_queue": {
            "T1_GENERAL": 1460, "T2_TECHNICAL": 22145, "T3_ENGINEERING": 2100}},
        "first_lever_label": "8297/13440", "first_lever_yes_no": "8297/13440",
        "at_once": "5191/6720", "best": "8297/13440", "best_index": 24303, "ties": 2,
        "bound": "96661/134400", "loop": "10787/19200"},
}
DECLARED_RANKING = {
    "l_r1": ("SECURITY_INCIDENT", "ONCALL_ESCALATION", "T3_ENGINEERING", "ACCOUNT_MANAGER",
             "T2_TECHNICAL", "SELF_SERVICE_DEFLECT", "BILLING_SPECIALIST", "T1_GENERAL"),
    "l_r2": ("SECURITY_INCIDENT", "ONCALL_ESCALATION", "T3_ENGINEERING", "ACCOUNT_MANAGER",
             "BILLING_SPECIALIST", "T2_TECHNICAL", "SELF_SERVICE_DEFLECT", "T1_GENERAL"),
    "l_r3": ("SECURITY_INCIDENT", "ONCALL_ESCALATION", "T3_ENGINEERING", "ACCOUNT_MANAGER",
             "T2_TECHNICAL", "SELF_SERVICE_DEFLECT", "BILLING_SPECIALIST", "T1_GENERAL"),
}

# --- §1: the material, as the drafter counted it; NE-g1 recomputes it -------
# Read without the truth. A unit row is [its rules, its queue, its points, its
# reach under keep, the arrivals there, its reach once every broader unit is
# set aside, the arrivals there]; "outside" lists the five largest of the last
# reach among the units whose reach never meets the keyword half.
DISTINCT_ARRIVALS = 1743
MATERIAL = {
    "l_r1": {
        "rules": 282, "nested_in_another_queue": 122, "candidates": 65, "units": 60,
        "copies": {"units": 5, "rules": 10},
        "by_queue": {"T1_GENERAL": 27, "T2_TECHNICAL": 19, "SELF_SERVICE_DEFLECT": 6,
                     "BILLING_SPECIALIST": 8, "T3_ENGINEERING": 5},
        "reaches": {"under_keep": {"units": 30, "points": 35580},
                    "broader_aside": {"units": 34, "points": 47070, "keyword": 25200,
                                      "with_an_arrival": 34},
                    "the_guard_moves": {"points": 46320, "keyword": 25200},
                    "move_nothing": 26},
        "keyword_units": [
            [["R0061"], "T2_TECHNICAL", 16800, 8400, 3, 8400, 3],
            [["R0085"], "T2_TECHNICAL", 16800, 8400, 22, 16800, 51]],
        "outside": [
            [["R0161"], "T3_ENGINEERING", 3360, 2520, 9],
            [["R0097"], "T2_TECHNICAL", 6720, 2100, 43],
            [["R0128"], "T2_TECHNICAL", 2100, 1680, 15],
            [["R0266"], "T3_ENGINEERING", 1680, 1680, 5],
            [["R0130"], "SELF_SERVICE_DEFLECT", 1680, 1575, 76]],
        "space_pool": {"points": 87720, "keyword": 41800, "cells": 1465,
                       "keyword_cells": 503, "weight": [15, 30, 75, 840]},
        "arrivals_pool": {"tickets": 1241, "keyword": 59, "cells": 537, "keyword_cells": 45,
                          "cells_weight": 34345, "weight": [10, 30, 75, 840]},
    },
    "l_r2": {
        "rules": 274, "nested_in_another_queue": 117, "candidates": 77, "units": 69,
        "copies": {"units": 6, "rules": 14},
        "by_queue": {"T1_GENERAL": 37, "T2_TECHNICAL": 15, "SELF_SERVICE_DEFLECT": 19,
                     "T3_ENGINEERING": 6},
        "reaches": {"under_keep": {"units": 32, "points": 40385},
                    "broader_aside": {"units": 45, "points": 49870, "keyword": 33600,
                                      "with_an_arrival": 43},
                    "the_guard_moves": {"points": 48935, "keyword": 33600},
                    "move_nothing": 24},
        "keyword_units": [
            [["R0120"], "T2_TECHNICAL", 33600, 12600, 11, 12600, 11],
            [["R0265"], "T1_GENERAL", 16800, 10080, 7, 10080, 7],
            [["R0016"], "T2_TECHNICAL", 8400, 3360, 16, 7560, 29],
            [["R0048"], "T2_TECHNICAL", 3360, 2520, 4, 3360, 9]],
        "outside": [
            [["R0029"], "T2_TECHNICAL", 5040, 3360, 28],
            [["R0222"], "T3_ENGINEERING", 3360, 1680, 14],
            [["R0240"], "T3_ENGINEERING", 3360, 1680, 14],
            [["R0260"], "SELF_SERVICE_DEFLECT", 960, 660, 102],
            [["R0038"], "T1_GENERAL", 16800, 630, 11]],
        "space_pool": {"points": 91620, "keyword": 47820, "cells": 1429,
                       "keyword_cells": 522, "weight": [15, 40, 100, 820]},
        "arrivals_pool": {"tickets": 1122, "keyword": 63, "cells": 499, "keyword_cells": 46,
                          "cells_weight": 30220, "weight": [10, 30, 90, 820]},
    },
    "l_r3": {
        "rules": 273, "nested_in_another_queue": 87, "candidates": 39, "units": 37,
        "copies": {"units": 1, "rules": 3},
        "by_queue": {"T1_GENERAL": 17, "T2_TECHNICAL": 16, "SELF_SERVICE_DEFLECT": 1,
                     "BILLING_SPECIALIST": 3, "T3_ENGINEERING": 2},
        "reaches": {"under_keep": {"units": 17, "points": 27215},
                    "broader_aside": {"units": 21, "points": 63125, "keyword": 50400,
                                      "with_an_arrival": 21},
                    "the_guard_moves": {"points": 62705, "keyword": 50400},
                    "move_nothing": 16},
        "keyword_units": [
            [["R0104"], "T2_TECHNICAL", 50400, 16800, 10, 16800, 10],
            [["R0016"], "T2_TECHNICAL", 33600, 0, 0, 16800, 5],
            [["R0210"], "T2_TECHNICAL", 16800, 0, 0, 16800, 51]],
        "outside": [
            [["R0202"], "T3_ENGINEERING", 3360, 3360, 20],
            [["R0078"], "T2_TECHNICAL", 4200, 2520, 16],
            [["R0178"], "T2_TECHNICAL", 1680, 1155, 17],
            [["R0267"], "T1_GENERAL", 1680, 840, 37],
            [["R0140"], "T2_TECHNICAL", 840, 840, 5]],
        "space_pool": {"points": 93240, "keyword": 58800, "cells": 1687,
                       "keyword_cells": 873, "weight": [5, 25, 75, 1640]},
        "arrivals_pool": {"tickets": 1076, "keyword": 70, "cells": 425, "keyword_cells": 55,
                          "cells_weight": 30928, "weight": [10, 30, 87, 1640]},
    },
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
