"""
The gate and the constants of `PLAN_QUESTIONS.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_QUESTIONS.md` that starts `**Signed by Sergi:` must be filled in, and
there must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds or writes anything. No flag skips it. **Nothing here
spends, and the gate binds anyway**: what it protects is not money but the order
of events, that §0 was signed before any figure that could inform it existed.

THE CONSTANTS are §9's, fixed before any figure of the plan existed, and the
lines are §0's, as exact fractions of the space's 134,400 points.
`tests/test_questions.py` pins every one of them, so that moving one after a
figure exists is visible in a diff.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from reuse import plan as reuse_plan

PLAN = Path("PLAN_QUESTIONS.md")
OUT = Path("results_questions")
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §9: the inputs ----------------------------------------------------------
L_RUNS = ("l_r1", "l_r2", "l_r3")
N_SPACE = 134400
N_RANKINGS = 40320                 # 8!
CONSTRUCTION = "pulled"

# --- §9: the questions -------------------------------------------------------
POOLS = ("arrivals", "space")
KINDS = ("yes_no", "label")
BUDGETS = (10, 50, 100, 251)

# --- §9: the draws -----------------------------------------------------------
DRAWS = 25
DRAW_SEED = 20000                  # draw d of a pool and kind: Random(DRAW_SEED + offset + d)
DRAW_OFFSET = {("arrivals", "label"): 0, ("arrivals", "yes_no"): 100,
               ("space", "label"): 200, ("space", "yes_no"): 300}

# --- §9: the rows' budgets and §0's lines ------------------------------------
ROW_BUDGET = {"QU-a": 50, "QU-b": 50, "QU-c": 50, "QU-d": 10, "QU-e": 251, "QU-f": 50}
ROW_ARM = {"QU-a": ("arrivals", "yes_no"), "QU-b": ("arrivals", "yes_no"),
           "QU-c": ("arrivals", "yes_no"), "QU-d": ("arrivals", "yes_no"),
           "QU-e": ("arrivals", "label"), "QU-f": ("space", "yes_no")}
ROW_RUNS = {"QU-a": ("l_r1", "l_r2"), "QU-b": L_RUNS, "QU-c": L_RUNS,
            "QU-d": L_RUNS, "QU-e": L_RUNS, "QU-f": ("l_r1", "l_r2")}

AT_ONCE = {"l_r1": F(10193, 13440), "l_r2": F(3361, 5376), "l_r3": F(5191, 6720)}
DECLARED = {"l_r1": F(20147, 26880), "l_r2": F(9221, 13440), "l_r3": F(8047, 13440)}
BY_ITS_LABELS = {"l_r1": F(751, 1680), "l_r2": F(14207, 26880), "l_r3": F(4751, 8960)}
BEST = {"l_r1": F(5239, 6720), "l_r2": F(2723, 3840), "l_r3": F(8297, 13440)}
QU_E_TOLERANCE = F(1, 200)

QU_A_LINE = {t: AT_ONCE[t] for t in ROW_RUNS["QU-a"]}
QU_B_LINE = dict(DECLARED)
QU_D_LINE = dict(BY_ITS_LABELS)
QU_E_LINE = {t: BEST[t] - QU_E_TOLERANCE for t in L_RUNS}
QU_F_LINE = {t: AT_ONCE[t] for t in ROW_RUNS["QU-f"]}
ROWS = ("QU-a", "QU-b", "QU-c", "QU-d", "QU-e", "QU-f")

# --- §4: the reference figures, as their records hold them -------------------
# Each record's exact fraction; QU-g1 reads them back and the rankings' shares
# reproduce the hierarchy's and the declared ranking's.
REFERENCE = {
    "l_r1": {
        "at_once": "10193/13440", "best": "5239/6720", "best_index": 22887, "ties": 2,
        "blind_least": "5591/26880", "blind_median": "10501/26880", "blind_most": "5239/6720",
        "security_first_median": "429/640",
        "labels_count": 128, "labels_median": "751/1680", "labels_least": "1433/3360",
        "labels_most": "163/210", "labels_right": [120, 216],
        "declared": "20147/26880", "declared_index": 24083, "declared_installed": "20147/26880",
        "stated_median": "3659/5376", "borda": "3659/5376", "revealed": "7921/13440",
        "stage_c": "697/896", "bound": "6019/6720", "waiting_best": "3529/5376",
        "completed": "16081/26880", "with_the_truth": "23143/26880",
        "loop": "253/448", "best_learner": "2335/5376"},
    "l_r2": {
        "at_once": "3361/5376", "best": "2723/3840", "best_index": 24305, "ties": 3,
        "blind_least": "1797/8960", "blind_median": "9221/26880", "blind_most": "2723/3840",
        "security_first_median": "1263/2240",
        "labels_count": 4, "labels_median": "14207/26880", "labels_least": "4229/8960",
        "labels_most": "6053/8960", "labels_right": [138, 209],
        "declared": "9221/13440", "declared_index": 24087, "declared_installed": "5751/8960",
        "stated_median": "5191/8960", "borda": "5191/8960", "revealed": "15013/26880",
        "stage_c": "9511/13440", "bound": "11453/13440", "waiting_best": "103/210",
        "completed": "779/1680", "with_the_truth": "3511/4480",
        "loop": "2269/5376", "best_learner": "5441/11200"},
    "l_r3": {
        "at_once": "5191/6720", "best": "8297/13440", "best_index": 24303, "ties": 2,
        "blind_least": "2879/13440", "blind_median": "1403/3840", "blind_most": "8297/13440",
        "security_first_median": "65783/134400",
        "labels_count": 60, "labels_median": "4751/8960", "labels_least": "883/1920",
        "labels_most": "1949/3360", "labels_right": [119, 235],
        "declared": "8047/13440", "declared_index": 24083, "declared_installed": "14327/26880",
        "stated_median": "397/768", "borda": "397/768", "revealed": "8557/16800",
        "stage_c": "8297/13440", "bound": "96661/134400", "waiting_best": "16139/26880",
        "completed": "6497/11200", "with_the_truth": "13253/19200",
        "loop": "10787/19200", "best_learner": "29/48"},
}
CATALOGUE = "289/448"              # the catalogue at once, CR-g's prior
POLICY_BEST = "1639/1680"          # the policy's own rules under their best ranking
BORDA = ("SECURITY_INCIDENT", "ONCALL_ESCALATION", "T3_ENGINEERING", "T2_TECHNICAL",
         "T1_GENERAL", "BILLING_SPECIALIST", "ACCOUNT_MANAGER", "SELF_SERVICE_DEFLECT")
RANKED_LAST = ("SECURITY_INCIDENT", "ONCALL_ESCALATION", "T3_ENGINEERING",
               "ACCOUNT_MANAGER", "T2_TECHNICAL", "BILLING_SPECIALIST",
               "SELF_SERVICE_DEFLECT", "T1_GENERAL")

# --- §1: the material, as the drafter counted it; QU-g1 recomputes it -------
# The bases', the arrivals' pool's, the pairs' of queues and the run's labelled
# tickets' counts, read without the truth. "heaviest" is the pair of queues
# whose cells weigh most: its weight, the part of it the pool's cells hold, and
# the pool's tickets there. "unseen" are the pairs the pool's cells never hold.
# "security" gives the same three for each pair with SECURITY_INCIDENT.
MATERIAL = {
    "l_r1": {
        "base": {
            "rules": 282,
            "searched": 235,
            "nested_pairs": 2812,
            "covered": 134400,
            "contested": 114850,
            "contested_keyword": 60245,
            "cells": 1695,
        },
        "pool": {
            "tickets": 1190,
            "keyword": 59,
            "yes_no": 2741,
            "cells": 549,
            "weight": 37475,
            "keyword_cells": 48,
            "keyword_weight": 7965,
            "ticket_weight": [15, 50, 150, 935],
            "queues_contesting": {2: 860, 3: 299, 4: 31},
            "by_queue": {
                "T1_GENERAL": 662,
                "T2_TECHNICAL": 706,
                "T3_ENGINEERING": 91,
                "BILLING_SPECIALIST": 286,
                "SECURITY_INCIDENT": 15,
                "ACCOUNT_MANAGER": 171,
                "ONCALL_ESCALATION": 45,
                "SELF_SERVICE_DEFLECT": 765,
            },
        },
        "pairs": {
            "heaviest": ["T2_TECHNICAL", "ACCOUNT_MANAGER", 34330, 4960, 78],
            "unseen": [["BILLING_SPECIALIST", "ONCALL_ESCALATION", 3360]],
            "security": {
                "T2_TECHNICAL": [25440, 2135, 8],
                "ACCOUNT_MANAGER": [19280, 700, 2],
                "T3_ENGINEERING": [15580, 820, 1],
                "ONCALL_ESCALATION": [8400, 935, 1],
                "BILLING_SPECIALIST": [8285, 980, 5],
                "SELF_SERVICE_DEFLECT": [1200, 105, 1],
                "T1_GENERAL": [840, 400, 1],
            },
        },
        "labels": {"labels": 216, "tickets": 206, "contested": 167, "keyword": 4},
    },
    "l_r2": {
        "base": {
            "rules": 274,
            "searched": 223,
            "nested_pairs": 2091,
            "covered": 134400,
            "contested": 118830,
            "contested_keyword": 60325,
            "cells": 1677,
        },
        "pool": {
            "tickets": 1351,
            "keyword": 59,
            "yes_no": 3190,
            "cells": 584,
            "weight": 37360,
            "keyword_cells": 43,
            "keyword_weight": 6150,
            "ticket_weight": [25, 55, 100, 940],
            "queues_contesting": {2: 882, 3: 451, 4: 17, 5: 1},
            "by_queue": {
                "T1_GENERAL": 893,
                "T2_TECHNICAL": 822,
                "T3_ENGINEERING": 194,
                "BILLING_SPECIALIST": 273,
                "SECURITY_INCIDENT": 15,
                "ACCOUNT_MANAGER": 190,
                "ONCALL_ESCALATION": 22,
                "SELF_SERVICE_DEFLECT": 781,
            },
        },
        "pairs": {
            "heaviest": ["T2_TECHNICAL", "ACCOUNT_MANAGER", 39780, 6190, 116],
            "unseen": [["BILLING_SPECIALIST", "ONCALL_ESCALATION", 2160]],
            "security": {
                "T2_TECHNICAL": [24080, 1330, 9],
                "T3_ENGINEERING": [21580, 740, 4],
                "ONCALL_ESCALATION": [12600, 1140, 2],
                "ACCOUNT_MANAGER": [11360, 100, 1],
                "BILLING_SPECIALIST": [5520, 800, 4],
                "SELF_SERVICE_DEFLECT": [840, 400, 2],
            },
        },
        "labels": {"labels": 209, "tickets": 205, "contested": 194, "keyword": 5},
    },
    "l_r3": {
        "base": {
            "rules": 273,
            "searched": 199,
            "nested_pairs": 2959,
            "covered": 134350,
            "contested": 107950,
            "contested_keyword": 54805,
            "cells": 1981,
        },
        "pool": {
            "tickets": 1235,
            "keyword": 52,
            "yes_no": 2935,
            "cells": 506,
            "weight": 33999,
            "keyword_cells": 40,
            "keyword_weight": 4746,
            "ticket_weight": [20, 60, 100, 640],
            "queues_contesting": {2: 791, 3: 424, 4: 19, 5: 1},
            "by_queue": {
                "T1_GENERAL": 784,
                "T2_TECHNICAL": 762,
                "T3_ENGINEERING": 105,
                "BILLING_SPECIALIST": 252,
                "SECURITY_INCIDENT": 4,
                "ACCOUNT_MANAGER": 203,
                "ONCALL_ESCALATION": 23,
                "SELF_SERVICE_DEFLECT": 802,
            },
        },
        "pairs": {
            "heaviest": ["T2_TECHNICAL", "ACCOUNT_MANAGER", 41825, 6820, 136],
            "unseen": [
                ["T3_ENGINEERING", "SECURITY_INCIDENT", 7440],
                ["SECURITY_INCIDENT", "ACCOUNT_MANAGER", 6100],
            ],
            "security": {
                "T2_TECHNICAL": [11175, 770, 4],
                "ONCALL_ESCALATION": [8400, 350, 3],
                "T3_ENGINEERING": [7440, 0, 0],
                "ACCOUNT_MANAGER": [6100, 0, 0],
                "BILLING_SPECIALIST": [2730, 150, 1],
                "SELF_SERVICE_DEFLECT": [950, 150, 1],
            },
        },
        "labels": {"labels": 235, "tickets": 228, "contested": 190, "keyword": 13},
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
