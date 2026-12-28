"""
The gate of `PLAN_MODEL_DRIFT.md` §10, and the constants its §0, §1, §3, §7 and
§8 fix, in one place.

THE GATE COUNTS SIGNATURES, as `reuse/plan.py` does, whose counting this module
reuses. Every line that starts `**Signed by Sergi:` must be filled in, and at
least `MIN_SIGNATURES` must exist. It reads `PLAN_MODEL_DRIFT.md` and no other
plan. No flag skips it.

What closed plans define is imported from them and pinned in
`tests/test_model_drift.py`: the family, the channel and the draws are
`PLAN_EDIT.md`'s; the change, the misreading, the window and what a notice weighs
`PLAN_DRIFT.md`'s; the model, its pin and its request `PLAN_MODEL_EDIT.md`'s. The
seeds, the texts and the limits are this plan's own.

What `DIGESTS` and `COUNTED` hold is what the plan prints of the material.
`MD-g1` draws the material again and holds it to both. Nothing here reads a
truth.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from drift import plan as DP
from model_edit import plan as MP
from reuse import plan as reuse_plan

PLAN = Path("PLAN_MODEL_DRIFT.md")
OUT = Path("results_model_drift")
SCORE_PATH = OUT / "score.json"
SMOKE_PATH = OUT / "smoke.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §3: the material, PLAN_DRIFT.md's drawing under seeds of its own ------------------
POLICIES = 20
KINDS = DP.KINDS                   # out, cut, wide, queue, moved: policy i's is KINDS[i % 5]
DAMAGES = DP.DAMAGES               # 6
CHANGE = DP.CHANGE                 # 1,000: the first arrival decided under the new policy
CHANGED, MISREAD = DP.CHANGED, DP.MISREAD      # the traffic each moves, both ends included
POLICY_SEED = "PLAN_MODEL_DRIFT/policy/{i}"
DAMAGE_SEED = "PLAN_MODEL_DRIFT/damage/{who}/{level}"
CHANGE_SEED = "PLAN_MODEL_DRIFT/change/{i}/{kind}"
MISREAD_SEED = "PLAN_MODEL_DRIFT/misread/{i}"

# --- §3: the channel, PLAN_CHANNEL.md's at coverage 1/2, as PLAN_EDIT.md reads it -----
DRAWS = DP.DRAWS                   # r1, r2, r3
COVERAGE = DP.COVERAGE             # 1/2
N = DP.N                           # 2,000 arrivals, counted from 0

# --- §0 and §3: the groups, the arms and the loop's limits ------------------------------
GROUPS = ("right", "misread", "damaged")       # §8's order of the sessions
ARMS = ("logged", "plain")
BOTH = ("checked_window", "checked")           # the free edits a run has to end above
FREE = (*BOTH, "told", "window", "table")      # PLAN_DRIFT.md's, played on the same lists
WINDOW = DP.WINDOW                 # 500 arrivals, for the notices and the silence alike
AT_DECIDED, AT_UNDECIDED = DP.AT_DECIDED, DP.AT_UNDECIDED      # 3 and 1
NOTICES = 120                      # a run's notices the model hears; after them, rows
SIZE = 10                          # the tickets an ask waits for
ASKS = MP.ASKS                     # 2: the most a group of tickets is asked

# --- §8: the smoke run and the sessions, in their order ---------------------------------
SMOKE_POLICY = "edit/0"            # PLAN_DRIFT.md's rehearsal's; its change takes a rule out
SMOKE_NOTICES = 30
SMOKE_MOST_ASKS = 18               # first asks: three at most in each of the six runs
SESSIONS = GROUPS

# --- §2.8: the model, its request, and how its runs go ----------------------------------
MODEL = MP.MODEL                   # deepseek/deepseek-v4-flash
PROVIDER = MP.PROVIDER             # DeepInfra's fp8 endpoint, no fallbacks
PROVIDER_NAME = MP.PROVIDER_NAME
MAX_TOKENS = MP.MAX_TOKENS         # 32,000
RATE_LIMITED = MP.RATE_LIMITED
AT_A_TIME = 4                      # runs side by side; each is strictly in order
STOP_AT = 8                        # dollars: no new run starts once they are spent
# Dollars a million tokens, read and written: above every bill of
# PLAN_MODEL_EDIT.md. The smoke run's bills say whether they hold here.
PRICE_READ, PRICE_WRITTEN = F(6, 100), F(22, 100)

# --- §0: the rows and their lines -----------------------------------------------------------
ABOVE_BOTH = 15                    # of 20 runs
LEFT_ALONE = 18                    # of 20 runs, where the policy of a right list changes
UNDER_A_MISREADING = 17            # of 20 runs
LOG_HELPS = 15                     # of 20 policies
ROWS = {"MD-a": ("logged", "right", "both"), "MD-b": ("logged", "damaged", "both"),
        "MD-c": ("logged", "misread", "both"), "MD-d": ("logged", "right", "untouched"),
        "MD-e": ("logged", "misread", "untouched"), "MD-f": ("plain", "damaged", "both"),
        "MD-g": ("logged", "all", "plain")}
LINES = {"MD-a": ABOVE_BOTH, "MD-b": ABOVE_BOTH, "MD-c": ABOVE_BOTH, "MD-d": LEFT_ALONE,
         "MD-e": UNDER_A_MISREADING, "MD-f": ABOVE_BOTH, "MD-g": LOG_HELPS}

# --- §7: the digests, each of JSON with no spaces, one entry a policy ----------------------
DIGESTS = {
    "policies": "4ec70995aba9b7109e009b01b917213d01f12570264a7cd6b95016cb078ed1b8",
    "bases": "04229978b1fb60c872cbe6f802d434fcfbdc190fe90a9de0943365cf88a4efee",
    "changes": "0334b8201e27fc477d80fcd6db2c5cd27450cd1fd63f8212428408921fb88fc9",
    "misreadings": "2961254fef74e7461caf10246763bca0cbc8707dadd16436fba3d12d71496a06",
}

# --- §1's counts, as the plan prints them: MD-g1 brings them back ----------------------------
# wrong by traffic, quartiles | least · most | wrong over the space, quartiles |
# wrong arrivals, median | tickets noticed, least · median · most
COUNTED = {
    "table": {
        "right": "0.0691 · 0.0896 · 0.1003 | 0.0500 · 0.1544 | 0.0173 · 0.0424 · 0.0776 | "
                 "86.5 | 21 · 42 · 92",
        "misread": "0.0586 · 0.1320 · 0.2257 | 0.0277 · 0.4294 | 0.0223 · 0.1538 · 0.2043 | "
                   "292.5 | 54 · 142 · 404",
        "damaged": "0.1367 · 0.2238 · 0.3026 | 0.0920 · 0.4862 | 0.0818 · 0.1956 · 0.2367 | "
                   "342.5 | 65 · 172 · 409"},
    "changes_move": "0.0500 · 0.1544 | 52 · 86.5 · 144",
    "misreadings_cover": "0.0100 · 0.0417 | 0.0159 · 0.0273 · 0.0375 | 17 · 58 · 86",
    "tenth_notice": "1104 · 1225 · 1472",
    "old_answers": [0] * 13 + [1, 1, 1, 1, 2, 4, 17],
    "past_the_limit": {"right": 0, "misread": 11, "damaged": 13},
    "ways": "1 · 41 | 21 · 59.5",
    # §0: where a list that decides all as the misreading reviewer says ends below
    # the untouched one, with what the rule covers and what the damages leave wrong
    "out_of_reach": {"12": "0.0300 · 0.0277"},
    "nearly_out": {"18": "0.0033"},
}


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the messages
    and the pin: `PLAN_MODEL_EDIT.md`'s."""
    return MP.settings()


def session_path(group: str) -> Path:
    if group not in SESSIONS:
        raise ValueError(f"no session {group!r}: {SESSIONS}")
    return OUT / f"{group}.json"


def partial_path(session: str, group: str, arm: str, who: int | str) -> Path:
    """A run's partial file: git-ignored, appended to as each answer arrives."""
    where = f"{session}.{group}" if session != group else session
    return OUT / f"{where}.{arm}.{MP.tag(who)}.partial.jsonl"


# --- the gate ---------------------------------------------------------------------------------

def gate_signature(path: Path = PLAN) -> dict:
    """Every signature line of this plan filled in, and at least one."""
    return reuse_plan.gate_signature(path, minimum=MIN_SIGNATURES)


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
