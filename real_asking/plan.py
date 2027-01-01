"""
The gate and the constants of `PLAN_REAL_ASKING.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_REAL_ASKING.md` that starts `**Signed by Sergi:` must be filled in, and there must
be at least `MIN_SIGNATURES`: one today, §0's. The counting is `real_drift/plan.py`'s
over `reuse/plan.py`'s, called with this plan's path: a line with no name or no date is
a blank one.

Every module of this package that writes a record calls `refuse_unsigned` before it
reads or writes anything. No flag skips it. **Nothing here spends, and the gate binds
anyway**: what it protects is not money but the order of events, that §0 was signed
before any program had run past the first quarter of a new list.

THE CONSTANTS are §9's, with §7's digests, §1's counts and §0's two tables, fixed before
any figure of a row existed. What a closed plan defines is imported from it, as the same
object. `tests/test_real_asking.py` pins the rest by value.
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from pathlib import Path

from real_capable import asking, unsure
from real_drift import plan as RD
from real_model import plan as OM

PLAN = Path("PLAN_REAL_ASKING.md")
OUT = Path("results_real_asking")
POPULATION_PATH = OUT / "population.json"
RUNS_PATH = OUT / "runs.json.gz"
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# The histories hold other people's lists, paths and names, and stay outside git (§2.8).
HISTORIES = Path(os.environ.get("REAL_ASKING_HISTORIES", "scratch/real-asking-2027-01/held"))

# --- §0 and §9: the lines of the rows, which all hold at their line or above ----------------------
AK_A = AK_D = F(1, 2)
AK_B = AK_E = F(1, 100)
AK_C = F(0)
AK_F = F(9, 10)
LINES = {"AK-a": AK_A, "AK-b": AK_B, "AK-c": AK_C, "AK-d": AK_D, "AK-e": AK_E, "AK-f": AK_F}

# --- §9: the lists and the stream, closed plans' with their seeds ---------------------------------
LEAST_ARRIVALS = RD.LEAST_ARRIVALS # 200
QUARTER, FLAG, FLAG_DRAW = OM.QUARTER, OM.FLAG, OM.DRAW        # 4, 1/20, and the first draw
SHORT = OM.SHORT                   # 400 arrivals: `AK-g` gives the rows without shorter lists
ARRIVALS, COVERAGE, DRAWS = RD.ARRIVALS, RD.COVERAGE, RD.DRAWS # 2,000 at most, 0.5, (0, 1, 2)
WINDOW, PRICE = RD.WINDOW, RD.PRICE                            # 500 arrivals, 3
ALL, SINCE = OM.ALL, OM.SINCE      # the check behind the others: 60 and 2
NO_LIMIT = asking.NO_END           # of the notices a program may settle

# --- §3: `asks` and `checks` ----------------------------------------------------------------------
QUESTIONS = asking.MOST            # 3 at a notice
WEIGHS = unsure.WARY               # 9: how many times less what a reply contradicts
ENOUGH = asking.SURE               # 9/10 of the weight on one answer: nothing more is asked
CLOSED_WEIGHS = asking.UNLIKELY    # 50: the closed readings' first program, read by `AK-g`
CHECKS = 2                         # that a notice buys

# --- §3: who replies ------------------------------------------------------------------------------
UNKNOWN = F(1, 4)                  # of the files they are asked about, those they do not know
MISTAKEN = F(1, 10)                # and of the rest, those they get wrong
LESS_MISTAKEN, MORE_MISTAKEN = F(1, 20), F(1, 5)               # `AK-g`'s two others
REVIEWERS = 3                      # drawn for each draw, where they fail
FAILS_SEED = "PLAN_REAL_ASKING/rehearsal/{case}/{draw}/{reviewer}/{arrival}/{file}"
AT_A_CHECK = "check"               # stands for the file there

# --- §0's arithmetic, over the rehearsal ----------------------------------------------------------
ARITHMETIC_SEED = "PLAN_REAL_ASKING/arithmetic/{row}"
TIMES = 2000

# --- §1: how the new lists were found, and what they are ------------------------------------------
# Repositories: those GitHub's search gave; with a list that day; of 1,000 bytes or more; of an
# organisation none of whose lists a plan here had read; with 200 commits or more and a list at the
# start; and the most starred of each organisation. No code can ask it again.
FRAME = (106187, 4897, 514, 369, 149, 136)
COUNTS = {
    "lists": {"histories": 136, "startable": 123, "flagged": 28},
    "flagged": {"arrivals": [537.75, 1436.5, 2000.0], "lines": [8.0, 23.0, 64.0],
                "files": [1182.0, 2662.5, 3965.25], "full": 12},
    "first quarter": {"notices": [9.0, 18.5, 29.0], "said wrong": [0.081, 0.119, 0.221]},
    "said": {"arrivals after it": 28156, "in every draw": 23, "short": 3},
}

# --- §7's digests: how many histories, and the sha256 of their rows, by repository ----------------
DIGESTS = {
    "histories": [136, "046650051ebe6051f768e10858ce00e8e259b6fa3bf43d76f2ebf1c151fa06ed"],
    "flagged": [28, "8a4be7d0b743e8abdf8621bd1ef226c8f9d337ef5358373ff90ca450e4e94b8f"],
    "rehearsed": [69, "46f27463a86c31041a42b1b4f7bcfff7a3c31f7f44c950c05d3f30e0dfe1ff7f"],
}

# --- §0's two tables, as the plan prints them: over the 69 lists rehearsed ------------------------
# Decided right, the median; less the best free rule, the median; the lists above it, level and below;
# those below `climbs`; and the complaints and the questions or checks after the first quarter.
REHEARSAL = {
    "lists": {"PLAN_REAL_MODEL": 32, "PLAN_REAL_DRIFT": 37},
    "repositories": 62,
    "table": {
        "folder": ("0.8447", "-0.0544", "0, 7, 62", 42, "7,640", "0"),
        "climbs": ("0.8640", "-0.0328", "0, 6, 63", 0, "6,587", "0"),
        "line": ("0.8949", "-0.0073", "0, 19, 50", 15, "4,966", "0"),
        "widest": ("0.8931", "-0.0180", "0, 19, 50", 20, "6,162", "0"),
        "pair": ("0.8973", "-0.0049", "0, 22, 47", 19, "5,001", "0"),
        "asks, the reviewer knows": ("0.9376", "+0.0133", "52, 3, 14", 3, "3,466", "9,065"),
        "checks, the reviewer knows": ("0.9027", "+0.0004", "37, 4, 28", 14, "4,489", "8,956"),
        "hears all": ("0.9237", "+0.0124", "49, 1, 19", 6, "7,443", "0"),
        "never errs": ("0.9524", "+0.0153", "53, 4, 12", 1, "3,178", "0"),
        "asks, the reviewer fails": ("0.9284", "+0.0010", "38, 1, 30", 7, "3,963", "11,093"),
        "checks, the reviewer fails": ("0.8920", "-0.0096", "6, 1, 62", 23, "5,000", "9,977"),
    },
    "above_every_free_rule": {
        "asks, fifty a reply, the reviewer knows": 53,
        "asks, fifty a reply, the reviewer fails": 23,
        "asks 1, the reviewer knows": 44,
        "asks, the reviewer fails 1/20": 43,
        "asks, the reviewer fails 1/5": 19,
    },
    "replies": {
        "asks, the reviewer knows": "12,531",
        "checks, the reviewer knows": "13,446",
        "asks, the reviewer fails": "15,056",
        "checks, the reviewer fails": "14,977",
    },
    "checks_had_as_many": {"knows": 39, "fails": 31},
}
# In the rehearsal; how often the row holds as drawn, and with the rehearsal drawn again; the middle nine
# tenths of the second; and each part of the rehearsal alone.
ARITHMETIC = {
    "AK-a": ("52 of 69", "1.00", "0.99", "+0.607 to +0.893", "24 of 32", "28 of 37"),
    "AK-b": ("+0.0147", "0.93", "0.90", "+0.007 to +0.034", "+0.0132", "+0.0176"),
    "AK-c": ("-0.0002", "0.47", "0.47", "-0.006 to +0.013", "-0.0007", "+0.0004"),
    "AK-d": ("38 of 69", "0.77", "0.73", "+0.357 to +0.714", "20 of 32", "18 of 37"),
    "AK-e": ("+0.0153", "0.90", "0.87", "+0.006 to +0.029", "+0.0151", "+0.0167"),
    "AK-f": ("62 of 69", "0.45", "0.49", "+0.786 to +1.000", "30 of 32", "32 of 37"),
}

# --- §7: the rehearsal's runs, and the digest of what they decided --------------------------------
RUNS = 9108
RUNS_SHA = "80bc5ec0bb1fbc68f5437f37bc584a9f54ebf1f5dda06582aed936209c397da4"

# --- the gate -------------------------------------------------------------------------------------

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
