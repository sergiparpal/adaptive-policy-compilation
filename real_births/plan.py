"""
The gate and the constants of `PLAN_REAL_BIRTHS.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_REAL_BIRTHS.md` that starts `**Signed by Sergi:` must be filled in, and there must
be at least `MIN_SIGNATURES`: one today, §0's. The counting is `real_drift/plan.py`'s
over `reuse/plan.py`'s, called with this plan's path: a line with no name or no date is
a blank one.

Every module of this package that writes a record calls `refuse_unsigned` before it
reads or writes anything. No flag skips it. **Nothing here spends, and the gate binds
anyway**: what it protects is not money but the order of events, that §0 was signed
before any program had run on a held-out list.

THE CONSTANTS are §9's, with §7's digests, §1's counts and §0's two tables, fixed before
any figure of a row existed. What a closed plan defines is imported from it, as the same
object. `tests/test_real_births.py` pins the rest by value.
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from pathlib import Path

from real_drift import plan as RD
from real_model import plan as RM

PLAN = Path("PLAN_REAL_BIRTHS.md")
OUT = Path("results_real_births")
POPULATION_PATH = OUT / "population.json"
RUNS_PATH = OUT / "runs.json.gz"
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# The histories hold other people's lists, paths and names, and stay outside git (§2.9).
HISTORIES = Path(os.environ.get("REAL_BIRTHS_HISTORIES", "scratch/real-births-2026-12/held"))

# --- §3: the first year ---------------------------------------------------------
WHERE = RD.WHERE                   # the three places a list may be in
BEFORE = RD.SINCE                  # 2025-12-30 00:00 UTC: later births are the reserve
YEAR = 365 * 86400

# --- §0 and §9: the lines of the rows ---------------------------------------------
BI_A = F(9, 10)
BI_B = BI_C = BI_D = BI_F = F(1, 100)
BI_E = BI_G = BI_H_ROOM = F(1, 20)
BI_H = F(1, 3)
LINES = {"BI-a": BI_A, "BI-b": BI_B, "BI-c": BI_C, "BI-d": BI_D, "BI-e": BI_E,
         "BI-f": BI_F, "BI-g": BI_G, "BI-h": BI_H}
AT_MOST = ("BI-f",)                # every other row holds at its line or above

# --- §9: the floors -----------------------------------------------------------------
LEAST_ARRIVALS = RD.LEAST_ARRIVALS # 200
LEAST_BYTES = 1000
LEAST_OWNERS = 4

# --- §9: the stream, `real_drift/plan.py`'s with its seeds ----------------------------
ARRIVALS = RD.ARRIVALS             # 2,000 at most
COVERAGE = RD.COVERAGE             # 0.5
DRAWS = RD.DRAWS                   # 0, 1, 2
WINDOW = RD.WINDOW                 # 500 arrivals
PRICE = RD.PRICE                   # 3 silent decisions for a notice

# --- §3: the programs -------------------------------------------------------------------
UNTOUCHED, TABLE, FOLDER, TOLD, CHECKED, CLIMBS, REFERENCE = RD.ARMS
LINE, SHORTEST, BORN, GIVEN, ASKS = "line", "shortest", "born", "given", "asks"
FREE = (*RD.FREE, LINE, SHORTEST)
PROGRAMS = (UNTOUCHED, *FREE, REFERENCE, BORN, GIVEN)
PLAYED = (*PROGRAMS, ASKS)         # `asks` is a reading of BI-i's, and no row's
TWICE = (LINE, SHORTEST, GIVEN, ASKS)      # what `plain.py` plays again
ALL, SINCE = RM.ALL, RM.SINCE      # `line`'s 60 and 2
FOR_A_FOLDER, FOR_A_FILE, FOR_A_SILENCE, FOR_A_NOTICE = F(2), F(5, 2), F(1), F(PRICE)

# --- §0's arithmetic, over the rehearsal ---------------------------------------------------
ARITHMETIC_SEED = "PLAN_REAL_BIRTHS/arithmetic/{row}/{way}"
WAYS = ("drawn", "twice", "matched")
TIMES = 2000
CLOSEST = 5

# --- §7: the material and the checks ---------------------------------------------------------
DIGESTS = {
    "held_out": [190, "81d3e3d28c6a4b75d8117728c9b451db9c9dea990dc32b827f5e3aee5b4462aa"],
    "rehearsed": [54, "f492d5bb1c4071e312817f1c923f2aada5d0ca75c469edec55bd98e5688093fb"]}
PLAIN_BELOW = RD.PLAIN_BELOW       # changes: `real_drift/plain.py` plays the shorter births again
PLAIN_DRAW = 0
RUNS = 1944
RUNS_SHA = "85c85d4b048a193abb943778f13fa00dbc5fca6eb9f66825f0627071f7cbd0e3"

# --- §1 -------------------------------------------------------------------------------------------
# The steps before the histories are GitHub's answers of 2026-12-31, and no code here can
# give them again.
FRAME = (2342, 1694, 271, 263, 255, 221, 220)
RESERVE = 83
COUNTS = {
    "lists": {"histories": 190, "200 arrivals": 178, "1,000 bytes": 176, "read": 164},
    "read": {"nobody": [0.002, 0.456, 0.7], "arrivals": [756, 1640.5, 2000],
             "rules_at_the_birth": [5, 13, 27], "rules_at_the_end": [23, 33.5, 52],
             "list_changes": [4, 10, 19], "owners": [9, 15, 22], "files": [1752, 3305, 9058.5],
             "arrivals_in_all": 228941, "full": 75, "nobody_in_all": 98156,
             "met": 103, "of_an_organisation_not_met": 48,
             "born": {"2017": 25, "2018": 16, "2019": 23, "2020": 23, "2021": 21, "2022": 19,
                      "2023": 24, "2024": 10, "2025": 3}},
}

# --- §0's rehearsal: the 29 births with four owners or more. Decided right, over all the arrivals,
# where somebody owns the file, and in the first and the last quarter; how many lists it ends above
# `untouched`, and how many below; its notices, and its rules at the end --------------------------------
REHEARSAL = {
    "births": 60, "with_200_arrivals": 54, "read": 29, "development": 4,
    "rules_at_the_birth": 8, "rules_at_the_end": 31,
    "table": {
        "untouched": ("0.1255", "0.0000", "0.1080", "0.0060", 0, 0, 0, 0),
        "table": ("0.4571", "0.2114", "0.3440", "0.5706", 28, 1, 159, 159),
        "folder": ("0.8859", "0.7545", "0.7580", "0.9098", 25, 4, 76, 76),
        "told": ("0.8189", "0.7823", "0.7108", "0.8808", 23, 6, 73, 73),
        "checked": ("0.8320", "0.6766", "0.7636", "0.9120", 26, 2, 60, 60),
        "climbs": ("0.8565", "0.7856", "0.7980", "0.9401", 26, 2, 60, 60),
        "line": ("0.9035", "0.7892", "0.8840", "0.9403", 28, 1, 46, 46),
        "shortest": ("0.8845", "0.7756", "0.8571", "0.9581", 29, 0, 39, 13),
        "reference": ("0.9668", "0.8958", "0.9398", "0.9829", 29, 0, 16, 16),
        "born": ("0.9025", "0.6159", "0.9680", "0.9080", 20, 6, 0, 8),
        "given": ("0.9630", "0.9431", "0.9680", "0.9720", 28, 1, 24, 41),
        "asks": ("0.9220", "0.8040", "0.8678", "0.9464", 28, 1, 45, 45),
    },
    "asked": 1, "asks_less_line": "0.0000",
    "with_the_small_ones": {
        "BI-a": 50, "BI-b": "0.0165", "BI-c": "0.0181", "BI-d": "0.0008",
        "BI-e": "0.0306", "BI-f": "0.0010", "BI-g": "0.0200", "BI-h": 9},
}
# in the rehearsal; how often it holds, in the three ways; and the middle nine tenths of the second
ARITHMETIC = {
    "BI-a": ("28 of 29", "1.00", "0.94", "1.00", "+0.896", "+1.000"),
    "BI-b": ("+0.0309", "1.00", "0.99", "1.00", "+0.015", "+0.052"),
    "BI-c": ("+0.0270", "1.00", "0.98", "1.00", "+0.013", "+0.069"),
    "BI-d": ("+0.0015", "0.00", "0.03", "0.00", "-0.006", "+0.008"),
    "BI-e": ("+0.0640", "0.99", "0.81", "1.00", "+0.018", "+0.116"),
    "BI-f": ("+0.0040", "0.90", "0.71", "0.99", "+0.000", "+0.026"),
    "BI-g": ("+0.0491", "0.33", "0.44", "0.01", "+0.021", "+0.090"),
    "BI-h": ("8 of 29", "0.05", "0.26", "0.05", "+0.128", "+0.433"),
}


# --- the gate -----------------------------------------------------------------------------------------------

def gate_signature(path: Path = PLAN) -> dict:
    """Every signature line of this plan filled in, and at least `MIN_SIGNATURES`."""
    gate = RD.gate_signature(path)
    return gate | {"passes": gate["passes"] and gate["found"] >= MIN_SIGNATURES}


def refuse_unsigned(what: str, path: Path = PLAN) -> dict:
    """Exit before anything is read or written while §0 is unsigned."""
    gate = gate_signature(path)
    if not gate["passes"]:
        sys.exit(f"\nREFUSED: {what} while {path.name} is unsigned — "
                 f"{gate['found']} signature line(s), {gate['unsigned']} blank.\n"
                 "  A model may draft a band and may not sign one. Nothing was "
                 "read and nothing was written.\n")
    return gate
