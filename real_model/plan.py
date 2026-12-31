"""
The gate of `PLAN_REAL_MODEL.md` §10, and the constants its §0, §1, §3, §7 and §8 fix,
in one place.

THE GATE COUNTS SIGNATURES. Every line of `PLAN_REAL_MODEL.md` that starts `**Signed by
Sergi:` must be filled in, with a name and a date, and at least `MIN_SIGNATURES` must
exist. It reads this plan and no other, and no flag skips it. The counting is
`real_drift/plan.py`'s, called with this plan's path.

What closed plans define is imported from them: the stream, the channel, the window and
the free arms are `PLAN_REAL_DRIFT.md`'s; the model, its pin, its budget and its prices
`PLAN_MODEL_DRIFT.md`'s. The lists, the check, the texts and the limits are this plan's
own, and `tests/test_real_model.py` pins every one by value.

`DIGESTS`, `COUNTS` and `ARITHMETIC` are what the plan prints of the material, and the
checks bring them back. Nothing here reads a list.
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from pathlib import Path

from model_drift import plan as MD
from placement import plan as PL
from real_drift import plan as RD

PLAN = Path("PLAN_REAL_MODEL.md")
OUT = Path("results_real_model")
POPULATION_PATH = OUT / "population.json"
SMOKE_PATH = OUT / "smoke.json"
SESSION_PATH = OUT / "session.json"
SESSIONS = {"smoke": SMOKE_PATH, "session": SESSION_PATH}
RUNS_PATH = OUT / "runs.json.gz"
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 2                 # §0's line, and that of §8's amendment of 2026-12-31

# Other people's lists, paths and names, and the answers that quote them: outside git (§2.7).
KEPT = Path(os.environ.get("REAL_MODEL_KEPT", "scratch/real-model-2026-12"))
HISTORIES = ("held", "held3")
ANSWERS = KEPT / "answers"

# --- §0 and §3: the stream, the channel and the free arms, PLAN_REAL_DRIFT.md's -----------
DRAWS = RD.DRAWS                   # 0, 1, 2
DRAW = 0                           # the one this plan's runs hear
COVERAGE = RD.COVERAGE             # 0.5
WINDOW = RD.WINDOW                 # 500 arrivals
UNTOUCHED, CLIMBS, REFERENCE = RD.ARMS[0], RD.ARMS[5], RD.ARMS[6]
MODEL_ARM, LINE = "model", "line"
FREE = (*RD.FREE, LINE)            # table, folder, told, checked, climbs and line
LEAST_ARRIVALS = RD.LEAST_ARRIVALS # 200

# --- §0: the flag ---------------------------------------------------------------------------
QUARTER = 4                        # the first quarter: n // 4 of a list's n arrivals
FLAG = F(1, 20)                    # of them wrong, by what `climbs` heard

# --- §3: whoever takes over from `climbs` ------------------------------------------------------
ALL = 60                           # silent decisions it may turn for each notice put right
SINCE = 2                          # and of those after the owner was first named there
NOTICES = 150                      # a run's notices it is asked about; after them, `climbs`' move
ASKS = 2                           # the most readable answers a notice gets
PATTERNS = 50                      # the most an answer may hold
SHOWN_OWNERS, SHOWN_NAMES, SHOWN_LINES, SHOWN_NOTICES = 5, 40, 30, 40       # a message's limits
SHOWN_CHANGES = 10

# --- §0: the rows and their lines; every one holds at its line or above --------------------------
LINES = {"OM-a": F(1, 2), "OM-b": F(1, 100), "OM-c": F(1, 2), "OM-d": F(9, 10),
         "OM-e": F(1, 10), "OM-f": F(1, 2)}
ROOM = F(1, 20)                    # OM-f: `reference` less `climbs`
FIVE = 5                           # OM-e: the notices a list needs to be read

# --- §2.8 and §8: the model, its request, and how its runs go -------------------------------------
MODEL = MD.MODEL                   # deepseek/deepseek-v4-flash
PROVIDER = MD.PROVIDER             # DeepInfra's fp8 endpoint, no fallbacks
PROVIDER_NAME = MD.PROVIDER_NAME
MAX_TOKENS = MD.MAX_TOKENS         # 32,000
RATE_LIMITED = MD.RATE_LIMITED
NO_CREDIT = "Error code: 402"     # what a call refused for lack of credit says (§8's amendment)
CALL_RETRY_WAIT = PL.CALL_RETRY_WAIT   # seconds before a failed call's two retries
PRICE_READ, PRICE_WRITTEN = MD.PRICE_READ, MD.PRICE_WRITTEN    # dollars a million tokens
AT_A_TIME = 8                      # runs side by side; each is strictly in order
STOP_AT = 10                       # dollars: no new run starts once they are spent
SMOKE_CASES = ("airbytehq/airbyte", "apache/airflow")
SMOKE_NOTICES = 12                 # of each, from the second quarter
SMOKE_READABLE = 20                # of the twenty-four

# --- §7: the digests, of the sorted rows of `real_drift.material.row` ---------------------------------
DIGESTS = {
    "histories": [145, "1a7bab21465bdc41040245e0724b4287660f3dc302ce5bc4b2e259c3fe725815"],
    "flagged": [33, "3c200d5d51c2e30defc8029688bb4f44327f0ab7ded7d8bc6cfcd6079cbc141d"]}

# --- §1's counts of the lists, but for the stars and the search, which no history holds ----------------
COUNTS = {
    "lists": {"histories": 145, "short": 8, "no line at the start": 1, "startable": 136,
              "flagged": 33},
    "flagged": {"arrivals": [725, 2000, 2000], "lines": [15, 42, 84],
                "files": [1351, 3087, 13496], "full": 19},
    "startable": {"arrivals": [730.25, 1580, 2000], "lines": [13, 30, 65.25],
                  "files": [1914, 4430.5, 12896.75]},
    "first quarter": {"notices": [8, 19, 32], "said wrong": [0.068, 0.108, 0.217]},
    "said": {"arrivals after it": 35744, "by draw": [33, 31, 31], "in every draw": 27,
             "longest": [2495, 731], "of the short": [220, 392], "their quarter": [55, 98]},
}
SHORT = 400                        # §6.5: six flagged lists have fewer arrivals

# --- §0's rehearsal, on PLAN_REAL_DRIFT.md's lists -----------------------------------------------------
SPENT, HELD_OUT = 37, 25           # the lists it stands on, and those of them held out there
SEEDS = (0, 1, 2)                  # each program is played three times
TIMES = 1500                       # draws of 33 lists behind §0's probabilities
# who answers: how often right, and otherwise what; the four rows, and how often each would hold
ARITHMETIC = {
    (1, ""): ("0.64 (0.94)", "+0.018 (0.95)", "0.64 (0.89)", "1.00 (1.00)"),
    (.75, "own"): ("0.57 (0.80)", "+0.011 (0.70)", "0.56 (0.73)", "1.00 (1.00)"),
    (.75, "near"): ("0.43 (0.20)", "+0.005 (0.26)", "0.43 (0.26)", "0.87 (0.35)"),
    (.5, "own"): ("0.45 (0.29)", "+0.008 (0.35)", "0.50 (0.52)", "0.99 (1.00)"),
    (.5, "near"): ("0.33 (0.02)", "+0.004 (0.02)", "0.33 (0.02)", "0.83 (0.15)"),
    (.25, "own"): ("0.31 (0.01)", "+0.003 (0.02)", "0.39 (0.10)", "0.92 (0.72)"),
    (0, "near"): ("0.03 (0.00)", "-0.025 (0.00)", "-0.05 (0.00)", "0.47 (0.00)"),
}
ARITHMETIC_LINE = ("0.40", "0.31", "0.80")             # `line` itself: OM-a, OM-c and OM-d
ARITHMETIC_ROOM = ("15 of 25", "0.88")                 # OM-f
PLAIN_WITHIN = 50_000_000                              # files times lines, for a second reading
TWICE = ((1, ""), (.5, "own"), (.5, "near"))           # played by the second version too


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the messages
    and the pin: the closed plans'."""
    return MD.settings()


# --- the gate -------------------------------------------------------------------------------------------

def gate_signature(path: Path = PLAN) -> dict:
    """Every signature line of this plan filled in, and at least `MIN_SIGNATURES`. A line
    with no name or no date is a blank one."""
    gate = RD.gate_signature(path)
    return gate | {"passes": gate["passes"] and gate["found"] >= MIN_SIGNATURES}


def refuse_unsigned(what: str, path: Path = PLAN) -> dict:
    """Exit before anything is built, spent, measured or written while §0 is
    unsigned."""
    gate = gate_signature(path)
    if not gate["passes"]:
        sys.exit(f"\nREFUSED: {what} while {path.name} is unsigned — "
                 f"{gate['found']} signature line(s), {gate['unsigned']} blank.\n"
                 "  A model may draft a band and may not sign one. Nothing was "
                 "built, spent or written.\n")
    return gate
