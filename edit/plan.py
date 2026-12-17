"""
The gate and the constants of `PLAN_EDIT.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_EDIT.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds or writes anything. No flag skips it. **Nothing here
spends, and the gate binds anyway**: what it protects is not money but the order
of events, that §0 was signed before any figure that could inform it existed.

THE CONSTANTS are §9's, with §7's and §8's digests and §1's counts, fixed before
any arm had run on one of the twenty policies. `tests/test_edit.py` pins every
one by value, so that moving one after a figure exists is visible in a diff. ρ,
the channel's coverage and its draws are their own plans', imported.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from channel import plan as CP
from reuse import plan as reuse_plan
from sensitivity import generator

PLAN = Path("PLAN_EDIT.md")
OUT = Path("results_edit")
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §9: the material ------------------------------------------------------------
POLICIES = 20
RHO = generator.RHO_HIDDEN         # the hidden policy's own
KINDS = ("out", "cut", "wide", "queue", "moved")
MANY = (3, 6)                      # damages of a base that has several, their kinds drawn
LEVELS = (*KINDS, *MANY)           # a policy's seven bases
STEPS = (1, 2, 3)                  # values a threshold gives up, or gains
LEAST_GAP = F(1, 100)              # of the traffic; a base that loses less is drawn again

# --- §3: the seeds, every one a string of its own ----------------------------------
POLICY_SEED = "PLAN_EDIT/policy/{i}"
DAMAGE_SEED = "PLAN_EDIT/damage/{who}/{level}"
REVIEWER_SEED = "PLAN_EDIT/reviewer/{who}/{level}/{k}/{err}"
COMPILE_REVIEWER_SEED = "PLAN_EDIT/reviewer/{who}/{k}/{err}"      # a compile has no level

# --- §9: the channel, PLAN_CHANNEL.md's ----------------------------------------------
DRAWS = ("r1", "r2", "r3")         # PLAN_HANDED.md's runs' draws, 1 to 3
COVERAGE = CP.COVERAGE["c"]        # 1/2
N = CP.N                           # 2,000 arrivals
SEED = CP.SEED                     # 17

# --- §9: the arms, in this order ---------------------------------------------------------
ARMS = ("told", "priorities", "no_keep", "no_memory", "neither", "errs_100", "errs_20",
        "only_wrong", "table", "undo")
RATES = (F(1, 100), F(1, 20))      # errs_100's and errs_20's, at each distinct ticket
ERRS = dict(zip(("errs_100", "errs_20"), RATES))

# --- §9: the lines of the rows --------------------------------------------------------------
ED_A = F(4, 5)                     # holds at >= : the median gap `told` closes, six damages
ED_B = F(9, 10)                    # holds at >= : runs `told` ends above its base, one damage
ED_C = F(1, 2)                     # holds above : runs `only_wrong` ends below, six damages
ED_D = ED_E = ED_G = F(1, 100)     # holds at >= : what a part is worth, six damages
ED_F = F(9, 10)                    # holds at >= : runs `errs_100` ends above, six damages
EASY_GAP = F(1, 2)                 # ED-a's failure line: below it PLAN_HANDED.md's gap was easy
LINES = {"ED-a": ED_A, "ED-b": ED_B, "ED-c": ED_C, "ED-d": ED_D, "ED-e": ED_E,
         "ED-f": ED_F, "ED-g": ED_G}
ROW_MANY = 6                       # the level every row but ED-b reads

# --- §7 and §8: the rehearsal's bases, the hidden policy's copies -----------------------
REHEARSED = {**{kind: 4 for kind in KINDS}, 3: 20, 6: 20}      # copies at each level

# --- the recorded compiles of §0's table, in its order, each with the record that owns it ---
COMPILES = {"deepseek/C2:1": Path("results_family/ask_compile.json"),
            "deepseek/C2:5": Path("results_family/ask_compile.json"),
            "at_once:A_0:2": Path("results_handed/ask_at_once.json"),
            "at_once:A_0:3": Path("results_handed/ask_at_once.json")}

# --- §1's counts, as the plan prints them: ED-g1 brings them back ----------------------------
# gap by traffic, quartiles | most | gap over the space, quartiles | wrong arrivals, median |
# notices, least · median | no rule · absent · beaten
COUNTED = {
    "bases": {
        "out": "0.0169 · 0.0329 · 0.0900 | 0.2000 | 0.0038 · 0.0126 · 0.0754 | 62 | 7 · 36 | "
               "0.05 · 0.68 · 0.27",
        "cut": "0.0138 · 0.0260 · 0.0483 | 0.2644 | 0.0017 · 0.0108 · 0.0309 | 53.5 | 9 · 25.5 | "
               "0.01 · 0.81 · 0.18",
        "wide": "0.0190 · 0.0251 · 0.1048 | 0.1883 | 0.0043 · 0.0170 · 0.0261 | 45.5 | 12 · 24.5 | "
                "0.00 · 0.00 · 1.00",
        "queue": "0.0210 · 0.0386 · 0.0794 | 0.5364 | 0.0037 · 0.0131 · 0.0585 | 70 | 5 · 37 | "
                 "0.00 · 0.81 · 0.19",
        "moved": "0.0132 · 0.0438 · 0.0830 | 0.2383 | 0.0136 · 0.0394 · 0.0783 | 76.5 | 7 · 37 | "
                 "0.00 · 0.00 · 1.00",
        "3": "0.0282 · 0.0584 · 0.1882 | 0.5340 | 0.0257 · 0.0984 · 0.1817 | 123 | 11 · 60 | "
             "0.00 · 0.33 · 0.66",
        "6": "0.0874 · 0.1375 · 0.2901 | 0.6019 | 0.0632 · 0.1521 · 0.2017 | 269.5 | 16 · 138.5 | "
             "0.00 · 0.35 · 0.65",
        "one damage": "0.0173 · 0.0320 · 0.0812 | 0.5364 | 0.0047 · 0.0185 · 0.0468 | 61.5 | "
                      "5 · 32 | 0.01 · 0.48 · 0.51"},
    "least_notices": 5,
    "with_an_undecided_arrival": 18,
    "carry_a_tenth": {"3": {"1": 6, "2": 11, "3": 3}, "6": {"1": 1, "2": 9, "3": 7, "4": 3}},
    "rehearsal_six": "0.06 · 0.49 · 0.45",
    "tickets": 1743,
    "tickets_traffic": "0.2295",                          # of §0, with the halves
    "halves_traffic": "0.1365 · 0.1387 · 0.1339",
    # what it was compiled from, 0 to 3: answers | median gap | no rule · absent · beaten
    "compiled": {"0": "16 | 0.5510 | 0.000 · 0.475 · 0.525",
                 "1": "16 | 0.5490 | 0.000 · 0.506 · 0.494",
                 "2": "20 | 0.0121 | 0.514 · 0.464 · 0.022", "3": "16 | 0"},
}
COMPILE_RECORDS = tuple(map(Path, (
    "results_manual/compile_session.json", "results_manual/compile_smoke.json",
    "results_family/ask_compile.json", "results_handed/ask_at_once.json",
    "results_handed/ask_smoke.json")))

# --- §7 and §8: the digests -------------------------------------------------------------------
POLICIES_SHA = "b30de136429161efb52926a7fcb8f7fda9eac3cee4527516403d0f7c1ef92c8c"
BASES_SHA = "2fd67220513902c1330d7e108950166f5eadd6ae0ef1c0261da4c96d867eb16b"
REHEARSED_SHA = "26954326ee516ba5069d1e1376cb0de412b7535c41d7baba3d24ff58d640989f"
DRAWS_SHA16 = ("1347b9525a1e06a3", "e81548d721b99577", "1f60e3d5e68553d4")
COMPILES_OUTCOMES_SHA = "5f2711aede1f6f2a3533c0a9084aba193210a8a565098172c20bc883545cdbbe"
REHEARSAL_OUTCOMES_SHA = "2e69684a7d0c9877061c9db8abda24e86f37371d3ec23c4195b141620de07f93"
COMPILES_TOLD = {"deepseek/C2:1": (134400, 134400, 134400),       # told's, over the space
                 "deepseek/C2:5": (134380, 134380, 134380),
                 "at_once:A_0:2": (124916, 126088, 126776),
                 "at_once:A_0:3": (128526, 130119, 132063)}


# --- the gate -----------------------------------------------------------------------------------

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
