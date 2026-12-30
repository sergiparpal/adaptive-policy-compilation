"""
The gate and the constants of `PLAN_REAL_DRIFT.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_REAL_DRIFT.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned` before it
reads or writes anything. No flag skips it. **Nothing here spends, and the gate binds
anyway**: what it protects is not money but the order of events, that §0 was signed
before any arm had run on a held-out list.

THE CONSTANTS are §9's, with §7's digests, §1's counts and §0's two tables, fixed
before any figure of a row existed. `tests/test_real_drift.py` pins every one by
value, so that moving one after a figure exists is visible in a diff.
"""

from __future__ import annotations

import os
import re
import sys
from fractions import Fraction as F
from pathlib import Path

from reuse import plan as reuse_plan

PLAN = Path("PLAN_REAL_DRIFT.md")
OUT = Path("results_real_drift")
POPULATION_PATH = OUT / "population.json"
RUNS_PATH = OUT / "runs.json.gz"
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# The histories hold other people's lists, paths and names, and stay outside git (§2.7).
HISTORIES = Path(os.environ.get("REAL_DRIFT_HISTORIES", "scratch/real-edits-2026-12"))
HELD = ("held",)
DEVELOPMENT = ("dev", "devyears")

# --- §3: a year of a repository -----------------------------------------------
SINCE = 1767052800                 # 2025-12-30 00:00 UTC
WHERE = (".github/CODEOWNERS", "CODEOWNERS", "docs/CODEOWNERS")

# --- §9: the lines of the rows; every one holds at its line or above ----------
OW_A = OW_B = OW_D = OW_E = F(9, 10)
OW_C = OW_F = F(1, 100)
OW_G = F(1, 20)
OW_H = F(1, 2)
LINES = {"OW-a": OW_A, "OW-b": OW_B, "OW-c": OW_C, "OW-d": OW_D, "OW-e": OW_E,
         "OW-f": OW_F, "OW-g": OW_G, "OW-h": OW_H}

# --- §9: the floors, the stream, the price and the window ---------------------
LEAST_ARRIVALS = 200
MOVING = F(1, 20)
ARRIVALS = 2000
COVERAGE = 0.5
DRAWS = (0, 1, 2)
ARRIVALS_SEED = "PLAN_REAL_DRIFT/arrivals/{case}"
CHANNEL_SEED = "PLAN_REAL_DRIFT/channel/{case}/{draw}"
PRICE = 3
WINDOW = 500

ARMS = ("untouched", "table", "folder", "told", "checked", "climbs", "reference")
FREE = ARMS[1:6]

# --- §0's arithmetic, over the rehearsal --------------------------------------
ARITHMETIC_SEED = "PLAN_REAL_DRIFT/arithmetic/{row}"
TIMES = 2000
CLOSEST = 5

# --- §7: the material and the checks ------------------------------------------
POPULATION = 149                   # lists; one has no commit in the year, and so no history
DIGESTS = {
    "held_out": [148, "f525e35f20abbe4e52402e07ca348dfc5995f01cab46e1472c2dbc9538451330"],
    "development": [57, "3ece1102a38e0aef3477b4655d0108255e64a6e740b501630822b08cf00458e1"]}
PLAIN_BELOW = 1000                 # changes: the shorter development cases are played twice
PLAIN_CASES = 25
PLAIN_WITHIN = 25_000_000          # the stage plays a held-out list twice up to this many paths
PLAIN_DRAW = 0                     # times rules at the start, and in this draw
RUNS = 1197
RUNS_SHA = "2ba91e7e4a6234f1b244420c95bb2a3df43462f687d241679661449e1f759e7c"

# --- §1's counts: the lists, and of three groups the quartiles and the sums ---
COUNTS = {
    "lists": {"moving": 55, "quiet": 26, "never wrong": 11, "born": 49, "short": 6,
              "no change": 2, "no list": 0},
    "moving": {"wrong": [0.114, 0.228, 0.519], "rules_at_the_start": [16.5, 39, 90],
               "rules_at_the_end": [30, 57, 173], "list_changes": [4.5, 12, 32],
               "nobody": [0.007, 0.171, 0.404], "arrivals": 99290, "full": 40,
               "wrong_in_all": 32180},
    "all quiet": {"wrong": [0, 0.012, 0.03], "rules_at_the_start": [11, 25, 44],
                  "rules_at_the_end": [18, 30, 51], "list_changes": [1, 3, 5],
                  "nobody": [0, 0.597, 0.929], "arrivals": 61211, "wrong_in_all": 1120},
    "born": {"wrong": [0.036, 0.18, 0.685], "rules_at_the_end": [16, 25, 40],
             "list_changes": [3, 4, 11], "nobody": [0.316, 0.821, 0.964], "arrivals": 79979},
}
LONGEST_START = 8641

# --- §0's rehearsal: moving lists: decided right, how many above `untouched`, less it;
# quiet lists: decided right, how many below ------------------------------------
REHEARSAL = {
    "cases": 57, "moving": 22, "quiet": 8, "born_and_wrong": 9, "repositories": [8, 6, 8],
    "table": {
        "untouched": ("0.7918", 0, "0.0000", "0.9885", 0),
        "table": ("0.8180", 22, "0.0426", "0.9894", 0),
        "folder": ("0.8805", 20, "0.0878", "0.9906", 1),
        "told": ("0.8343", 20, "0.0990", "0.9663", 6),
        "checked": ("0.8473", 22, "0.0892", "0.9917", 1),
        "climbs": ("0.8945", 22, "0.1290", "0.9906", 2),
        "reference": ("0.9585", 22, "0.1724", "0.9960", 1)},
    "best_free": {"climbs": 12, "folder": 5, "told": 3, "checked": 2},
    "last_list_below": {"table": 0, "folder": 4, "told": 5, "checked": 0, "climbs": 2,
                        "reference": 0},
}
# in the rehearsal; how often it holds, by repository, by case and matched; and the middle
# nine tenths of the last
ARITHMETIC = {
    "OW-a": ("22 of 22", "1.00", "1.00", "1.00", "1.000", "1.000"),
    "OW-b": ("7 of 8", "0.60", "0.36", "0.61", "0.808", "1.000"),
    "OW-c": ("-0.0283", "0.23", "0.00", "0.03", "-0.052", "-0.026"),
    "OW-d": ("22 of 22", "1.00", "1.00", "1.00", "1.000", "1.000"),
    "OW-e": ("6 of 8", "0.34", "0.04", "0.14", "0.692", "0.923"),
    "OW-f": ("0.0073", "0.52", "0.24", "0.09", "0.004", "0.021"),
    "OW-g": ("0.0355", "0.16", "0.08", "0.51", "0.025", "0.060"),
    "OW-h": ("0.6480", "0.89", "1.00", "1.00", "0.585", "0.686"),
}


# --- the gate -----------------------------------------------------------------

# a name, and a date with a digit in it
FILLED = re.compile(re.escape(reuse_plan.SIGNATURE) + r"\s*[^\s_(].*\(date:[^)_]*\d[^)_]*\)")

def gate_signature(path: Path = PLAN) -> dict:
    """Every signature line of this plan filled in, and at least one. The shared count
    knows a blank by its underscores; here a line with no name or no date is one too."""
    gate = reuse_plan.gate_signature(path, minimum=MIN_SIGNATURES)
    empty = [x for x in (path.read_text().splitlines() if path.exists() else ())
             if x.startswith(reuse_plan.SIGNATURE) and not FILLED.match(x.strip())]
    unsigned = max(gate["unsigned"], len(empty))
    return gate | {"unsigned": unsigned, "passes": gate["passes"] and not unsigned}


def refuse_unsigned(what: str, path: Path = PLAN) -> dict:
    """Exit before anything is read or written while §0 is unsigned."""
    gate = gate_signature(path)
    if not gate["passes"]:
        sys.exit(f"\nREFUSED: {what} while {path.name} is unsigned — "
                 f"{gate['found']} signature line(s), {gate['unsigned']} blank.\n"
                 "  A model may draft a band and may not sign one. Nothing was "
                 "read and nothing was written.\n")
    return gate
