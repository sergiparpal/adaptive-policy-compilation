"""
The gate of `PLAN_GROWN.md` §10, and the constants its §0, §1, §2, §3, §7 and §8
fix, in one place.

THE GATE COUNTS SIGNATURES, as `reuse/plan.py` does, whose counting this module
reuses. Every line that starts `**Signed by Sergi:` must be filled in, and at
least `MIN_SIGNATURES` must exist. It reads `PLAN_GROWN.md` and no other plan. No
flag skips it.

What closed plans define is imported from them and pinned in
`tests/test_grown.py`: the arrivals, the channel, the window and what a notice
weighs are `PLAN_DRIFT.md`'s; the model, its pin, its request and its prices
`PLAN_MODEL_DRIFT.md`'s. The lists, the copies' seed, the texts and the limits are
this plan's own.

What `DIGESTS` and `COUNTED` hold is what the plan prints of the material.
`GL-g1` draws the material again and holds it to both. Nothing here reads a
truth.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from drift import plan as DP
from model_drift import plan as MD
from reuse import plan as reuse_plan

PLAN = Path("PLAN_GROWN.md")
OUT = Path("results_grown")
SCORE_PATH = OUT / "score.json"
SMOKE_PATH = OUT / "smoke.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §2.1: the loops whose last bases are lists here, and the ones they were taken from --
RUNS = (1, 2, 3)
# Each arm of a paid loop on rung 2's engine that saw the 2,000 arrivals, three runs
# of each: 87 bases. A loop recorded later is another plan's.
LOOPS = ("authorship/", "blind/", "overlap/", "reuse/", "channel/c_", "channel/e_",
         "corrections/l_", "corrections/n_", "handed/c_", "handed/d_", "handed/l_",
         "impasse/v1c_", "impasse/v1n_", "manual/L0_", "manual/L1_", "manual/L2_",
         "manual/L3_", "missing/v1m_", "missing/v1n_", "placement/v1b_", "placement/v1c_",
         "ranked/k_", "ranked/l_", "reasoned_loop/e_", "reasoned_loop/i_",
         "reported/v1c_", "reported/v1r_", "whole/v1c_", "whole/v1d_")
BETWEEN = (F(2, 3), F(9, 10))      # what a list decides right, by traffic, to be one of these
# The twelve, by the loop that grew them. L is one loop, run by two plans.
OF_LOOP = {"L": ("corrections/l_", "ranked/l_"), "K": ("ranked/k_",),
           "I": ("reasoned_loop/i_",)}
LISTS = tuple(f"{arm}r{k}" for arm in ("corrections/l_", "ranked/l_", "ranked/k_",
                                       "reasoned_loop/i_") for k in RUNS)

# --- §3: a copy, PLAN_MODEL_EDIT.md's drawing of the hidden policy under this plan's seed --
DAMAGES = DP.DAMAGES               # 6
DAMAGE_SEED = "PLAN_GROWN/damage/{who}/{level}"      # `who` is a list's name and the draw
WITHIN = F(1, 100)                 # of the traffic, between a copy and its list
COPY_DRAWS = dict(zip(LISTS, (5, 14, 5, 1, 13, 9, 9, 2, 3, 4, 45, 18)))

# --- §3: the channel, PLAN_CHANNEL.md's at coverage 1/2, as PLAN_EDIT.md reads it ------
DRAWS = DP.DRAWS                   # r1, r2, r3
COVERAGE = DP.COVERAGE             # 1/2
N = DP.N                           # 2,000 arrivals, counted from 0

# --- §0 and §3: the groups, the arms and the loop's limits --------------------------------
GROUPS = ("copies", "grown")       # §8's order of the sessions
MODEL_ARM = "model"
BOTH = MD.BOTH                     # checked_window and checked: the better of them
FREE = MD.FREE                     # those, and told, window and table beside them
WINDOW = DP.WINDOW                 # 500 arrivals, for the notices and the silence alike
AT_DECIDED, AT_UNDECIDED = DP.AT_DECIDED, DP.AT_UNDECIDED      # 3 and 1
NOTICES = 200                      # a run's notices the model hears; after them, rows
SIZE = 10                          # the tickets an ask waits for
ASKS = MD.ASKS                     # 2: the most a group of tickets is asked

# --- §8: the smoke run and the sessions, in their order ------------------------------------
SMOKE_LIST = ("corrections/n_r1", 2)           # the rehearsal's, and its draw
SMOKE_COPY = "hidden/0"                         # PLAN_MODEL_EDIT.md's first, under its own
SMOKE_NOTICES = 30
SMOKE_MOST_ASKS = 6                # first asks: three at most in each of the two runs
SESSIONS = GROUPS

# --- §2.11: the model, its request, and how its runs go -------------------------------------
MODEL = MD.MODEL                   # deepseek/deepseek-v4-flash
PROVIDER = MD.PROVIDER             # DeepInfra's fp8 endpoint, no fallbacks
PROVIDER_NAME = MD.PROVIDER_NAME
MAX_TOKENS = MD.MAX_TOKENS         # 32,000
RATE_LIMITED = MD.RATE_LIMITED
AT_A_TIME = 4                      # runs side by side; each is strictly in order
STOP_AT = 8                        # dollars: no new run starts once they are spent
PRICE_READ, PRICE_WRITTEN = MD.PRICE_READ, MD.PRICE_WRITTEN    # dollars a million tokens

# --- §0: the rows and their lines -------------------------------------------------------------
LINE = 10                          # of the twelve lists, or of the twelve pairs
NEARLY_RIGHT = F(19, 20)           # GL-d: a list's mean over its two runs
ROWS = {"GL-a": ("above both", "grown"), "GL-b": ("above both", "copies"),
        "GL-c": ("more left than on its copy", "grown and copies"),
        "GL-d": ("0.95 or more", "grown")}

# --- §7: the digests, each of JSON with no spaces, one entry a list --------------------------
DIGESTS = {
    "records": "2323296d9dd74e5777c5ae3a924770ddf94b59e05c5a041c80549c023ed189f6",
    "grown": "f94fb80bd0c8d9c31795213c701981d5b86650dbc60050172bdb5d58c7b52f8d",
    "copies": "9efc6f4cdd146550eaed4648beba2f40d541afa61dd2384fa828d26672b521e8",
}

# --- §1's counts, and §0's of the lists, as the plan prints them: GL-g1 brings them back ------
COUNTED: dict = {
    # loop's rules | right on rung 2 | in conflict | rules of the list | right | wrong
    # arrivals | tickets noticed | draws | copy: right | rules | tickets noticed
    "lists": {
        "corrections/l_r1": "282 | 0.7620 | 0.0722 | 106 | 0.7902 | 400 | 172 · 201 | r2 · r3 "
                            "| 0.7866 | 28 | 235 · 218",
        "corrections/l_r2": "274 | 0.7455 | 0.0805 | 124 | 0.7537 | 465 | 233 · 227 | r1 · r3 "
                            "| 0.7479 | 29 | 238 · 247",
        "corrections/l_r3": "273 | 0.7559 | 0.0431 | 102 | 0.7686 | 427 | 210 · 205 | r1 · r2 "
                            "| 0.7785 | 28 | 204 · 201",
        "ranked/l_r1": "326 | 0.7032 | 0.0977 | 107 | 0.7298 | 491 | 229 · 242 | r2 · r3 "
                       "| 0.7385 | 29 | 232 · 241",
        "ranked/l_r2": "291 | 0.7314 | 0.0772 | 119 | 0.7530 | 459 | 203 · 208 | r1 · r3 "
                       "| 0.7470 | 27 | 246 · 259",
        "ranked/l_r3": "329 | 0.7533 | 0.1055 | 117 | 0.7977 | 371 | 177 · 172 | r1 · r2 "
                       "| 0.7971 | 27 | 183 · 198",
        "ranked/k_r1": "196 | 0.8253 | 0.0615 | 91 | 0.8509 | 257 | 134 · 130 | r2 · r3 "
                       "| 0.8525 | 28 | 162 · 154",
        "ranked/k_r2": "212 | 0.8023 | 0.0368 | 86 | 0.8233 | 300 | 149 · 142 | r1 · r3 "
                       "| 0.8325 | 26 | 140 · 139",
        "ranked/k_r3": "165 | 0.7628 | 0.1356 | 89 | 0.8278 | 310 | 147 · 154 | r1 · r2 "
                       "| 0.8215 | 28 | 162 · 172",
        "reasoned_loop/i_r1": "37 | 0.7400 | 0 | 35 | 0.7400 | 487 | 239 · 243 | r2 · r3 "
                              "| 0.7420 | 27 | 373 · 375",
        "reasoned_loop/i_r2": "25 | 0.6957 | 0 | 25 | 0.6957 | 591 | 272 · 284 | r1 · r3 "
                              "| 0.6892 | 29 | 301 · 301",
        "reasoned_loop/i_r3": "16 | 0.8021 | 0 | 16 | 0.8021 | 378 | 180 · 192 | r1 · r2 "
                              "| 0.8085 | 27 | 172 · 184"},
    # least · median · most, of the grown lists | of the copies
    "beside": {
        "rules": "16 · 96.5 · 124 | 26 · 28 · 29",
        "decided right, by traffic": "0.6957 · 0.7794 · 0.8509 | 0.6892 · 0.7825 · 0.8525",
        "decided right, over the space": "0.3430 · 0.5788 · 0.7390 | 0.6691 · 0.8264 · 0.9005",
        "the policy's own rules, as they are, of 29": "1 · 4 · 10 | 23 · 24 · 26",
        "rules that err somewhere": "16 · 54.5 · 79 | 7 · 11 · 15",
        "rules of the policy wronged somewhere, of 29": "14 · 22 · 25 | 5 · 8.5 · 20",
        "rules that err behind one of those, weighed by traffic":
            "3.2 · 5.7 · 7.1 | 1.0 · 2.2 · 5.2",
        "share of the wrong that a rule holds by lying inside the policy's":
            "0 · 0.259 · 0.507 | 0.002 · 0.389 · 0.935",
        "`ONCALL_ESCALATION` recalled, by traffic": "0 · 0.329 · 0.726 | 0.109 · 0.939 · 1",
        "`SECURITY_INCIDENT` recalled, by traffic": "0 · 0.472 · 0.787 | 0.500 · 1 · 1"},
    # quartiles over the twenty-four runs of each group
    "first ten": {
        "rules of the policy behind them": "5 · 5 · 6 | 2 · 3 · 4",
        "rules of the list behind them": "6 · 7 · 8.75 | 2.25 · 3 · 4",
        "rules of the policy met by a single ticket": "2 · 3 · 4 | 0 · 1 · 1.75"},
    # what the text says beside the tables
    "said": {
        "the tenth ticket, arrivals": "46 · 135 | 47 · 174",
        "tickets noticed of the rarest queue, and of SECURITY_INCIDENT": "0 · 1 · 3 | 2 · 12",
        "runs that would notice more than 200": "13 | 14",
        "rules right more often than wrong, least and median": "0.642 · 0.768 | 0.815 · 0.889",
        "rules that err somewhere, of a grown list's, median": "0.63",
        "rules of a base left out of its list": "0 · 219",
        "between a copy's share right and its list's, at most": "0.0099",
        "what a grown list decides right of the arrivals, beyond the traffic": "0.009 · 0.027",
        "what K's engine decided right, and alike": "0.8736 · 0.8241 · 0.8922 | "
                                                    "0.967 · 0.972 · 0.933",
        "wrong in both of two lists, of one loop, of two, by chance": "0.271 · 0.226 · 0.122 | "
                                                                      "0.067 · 0.100",
        "the bases below, in and above, and the nearest outside": "27 · 12 · 48 | "
                                                                  "0.6591 · 0.9637",
        "the bases above on which no draw would show ten tickets": "32"},
}


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the messages
    and the pin: the closed plans'."""
    return MD.settings()


def session_path(group: str) -> Path:
    if group not in SESSIONS:
        raise ValueError(f"no session {group!r}: {SESSIONS}")
    return OUT / f"{group}.json"


def partial_path(session: str, group: str, who: str, draw: int) -> Path:
    """A run's partial file: git-ignored, appended to as each answer arrives."""
    where = f"{session}.{group}" if session != group else session
    return OUT / f"{where}.{who.replace('/', '-')}.d{draw}.partial.jsonl"


# --- the gate -----------------------------------------------------------------------------------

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
