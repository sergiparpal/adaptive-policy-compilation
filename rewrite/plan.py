"""
The gate of `PLAN_REWRITE.md` §10, and the constants its §0, §1, §2, §3, §7 and §8
fix, in one place.

THE GATE COUNTS SIGNATURES, as `reuse/plan.py` does, whose counting this module
reuses. Every line that starts `**Signed by Sergi:` must be filled in, and at
least `MIN_SIGNATURES` must exist. It reads `PLAN_REWRITE.md` and no other plan. No
flag skips it.

What closed plans define is imported from them and pinned in
`tests/test_rewrite.py`: the lists and their draws are `PLAN_GROWN.md`'s, the
channel and what a notice weighs `PLAN_DRIFT.md`'s, and the model and its pin the
loops'. The budget, the asks, the passes, the prices and the lines are this plan's
own.

`COUNTS`, `REHEARSED` and `CLOSED` are what the plan prints of the material and of
its rehearsals. `RW-g1` and `RW-g3` bring them back. Nothing here reads a truth.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from drift import plan as DP
from grown import plan as GP
from reuse import plan as reuse_plan

PLAN = Path("PLAN_REWRITE.md")
OUT = Path("results_rewrite")
SAMPLE_PATH = OUT / "sample.json"
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §2.1 and §1: the lists and their draws, PLAN_GROWN.md's; each list's two draws are
# --- `grown/material.py`'s `draws_of` ------------------------------------------------------
LISTS = GP.LISTS                   # 12
OF_LOOP = GP.OF_LOOP               # the three loops that grew them
RUNS = GP.RUNS
N = DP.N                           # 2,000 arrivals, counted from 0

# --- §0: the arms, the rows and their line --------------------------------------------------
FREE_ARMS = ("checked", "tree")
WRITTEN = ("again", "after")       # the two the model writes
ARMS = ("checked", "again", "after", "tree")
# A row holds where the first arm's figure is above the second's on LINE lists or more.
# RW-e reads the two rarest queues, and what `checked` recalls of them.
ROWS = {"RW-a": ("checked", "again"), "RW-b": ("tree", "checked"),
        "RW-c": ("after", "checked"), "RW-d": ("tree", "after"),
        "RW-e": ("checked", "tree")}
CHOSEN_ON_A_REHEARSAL = ("RW-b", "RW-e")
LINE = 10                          # of the twelve lists
MAY_KEEP = 2                       # runs of an arm that may keep the list they were asked about

# --- §3: the pick's weights, PLAN_SELFCHECK.md's as PLAN_DRIFT.md reads them -----------------
AT_DECIDED, AT_UNDECIDED = DP.AT_DECIDED, DP.AT_UNDECIDED      # 3 and 1

# --- §2.5, §2.8 and §8: the asks, the smoke run and the passes ---------------------------------
ASKS = 3                           # a run's, one a pass
REASKS = 2                         # times an ask of no use is asked again, at most
SMOKE = (("corrections/n_r1", 2), ("manual/L3_r1", 2))          # a base and its draw
PASSES = tuple(f"pass{n}" for n in range(1, ASKS + 1))
SESSIONS = ("smoke", *PASSES)
ORDER_SEED = "PLAN_REWRITE/order/{}"         # the number of the pass
AT_A_TIME = 6                      # asks in flight, through harness/ask_pool.py
MAX_CONSECUTIVE_FAILURES = 5       # an outage, not answers

MODEL = GP.MODEL                   # deepseek/deepseek-v4-flash
PROVIDER = GP.PROVIDER             # DeepInfra's fp8 endpoint, no fallbacks
PROVIDER_NAME = GP.PROVIDER_NAME
RATE_LIMITED = GP.RATE_LIMITED
MAX_TOKENS = 64_000                # an answer's, reasoning included; the loops' at-once 32,000
STOP_AT = 4                        # dollars: no new ask starts once they are spent
PRICE_READ, PRICE_WRITTEN = F(9, 100), F(22, 100)               # dollars a million tokens

# --- §7: the digests, PLAN_GROWN.md's of the records and of the lists ---------------------------
DIGESTS = {
    "records": "2323296d9dd74e5777c5ae3a924770ddf94b59e05c5a041c80549c023ed189f6",
    "grown": "f94fb80bd0c8d9c31795213c701981d5b86650dbc60050172bdb5d58c7b52f8d",
}

# --- §1's table: rules | draws | tickets noticed, untouched | checked: rules | tickets it
# --- heard of | characters of `again`'s message | of `after`'s ----------------------------------
COUNTS = {
    "corrections/l_r1": "106 | r2 · r3 | 172 · 201 | 114 · 114 | 56 · 71 "
        "| 53,565 · 60,453 | 26,316 · 29,353",
    "corrections/l_r2": "124 | r1 · r3 | 233 · 227 | 129 · 132 | 92 · 103 "
        "| 70,957 · 69,441 | 35,655 · 38,364",
    "corrections/l_r3": "102 | r1 · r2 | 210 · 205 | 110 · 112 | 104 · 94 "
        "| 62,963 · 61,737 | 35,802 · 34,279",
    "ranked/l_r1": "107 | r2 · r3 | 229 · 242 | 113 · 114 | 89 · 102 "
        "| 67,330 · 70,314 | 32,619 · 35,671",
    "ranked/l_r2": "119 | r1 · r3 | 203 · 208 | 124 · 128 | 83 · 108 "
        "| 62,542 · 63,780 | 32,358 · 38,499",
    "ranked/l_r3": "117 | r1 · r2 | 177 · 172 | 124 · 123 | 87 · 72 "
        "| 56,103 · 54,939 | 33,468 · 30,146",
    "ranked/k_r1": "91 | r2 · r3 | 134 · 130 | 95 · 97 | 53 · 68 "
        "| 43,279 · 42,281 | 22,896 · 26,396",
    "ranked/k_r2": "86 | r1 · r3 | 149 · 142 | 93 · 97 | 65 · 83 "
        "| 46,117 · 44,518 | 25,389 · 30,088",
    "ranked/k_r3": "89 | r1 · r2 | 147 · 154 | 97 · 93 | 59 · 62 "
        "| 45,904 · 47,626 | 24,791 · 24,305",
    "reasoned_loop/i_r1": "35 | r2 · r3 | 239 · 243 | 48 · 47 | 85 · 84 "
        "| 60,413 · 61,385 | 24,049 · 23,766",
    "reasoned_loop/i_r2": "25 | r1 · r3 | 272 · 284 | 43 · 46 | 115 · 115 "
        "| 66,879 · 69,714 | 30,126 · 30,847",
    "reasoned_loop/i_r3": "16 | r1 · r2 | 180 · 192 | 36 · 38 | 79 · 117 "
        "| 44,194 · 47,056 | 22,297 · 30,749",
}
# §8's: the smoke run's messages, in thousands of characters, `again` and `after`
SMOKE_COUNTS = {"corrections/n_r1": (125, 53), "manual/L3_r1": (93, 43)}

# --- §0: the bases of the rehearsal, none of them this plan's, and what `tree` left on them -----
SPENT = tuple(f"{arm}r{k}" for arm in (
    "authorship/", "blind/", "overlap/", "reuse/", "corrections/n_", "manual/L0_",
    "manual/L1_", "manual/L2_", "manual/L3_") for k in RUNS)
# right, by traffic | right, over the space | the two rarest queues | rules, median
REHEARSED = {
    ("grown", "checked"): "0.922 · 0.934 · 0.945 | 0.563 · 0.714 · 0.764 | "
                          "0.356 · 0.550 · 0.621 | 63",
    ("grown", "tree"): "0.945 · 0.954 · 0.963 | 0.621 · 0.668 · 0.704 | "
                       "0.282 · 0.452 · 0.529 | 91",
    ("copies", "checked"): "0.972 · 0.982 · 0.990 | 0.865 · 0.944 · 0.973 | "
                           "0.806 · 0.943 · 1 | 34.5",
    ("copies", "tree"): "0.971 · 0.978 · 0.981 | 0.738 · 0.763 · 0.769 | "
                        "0.558 · 0.592 · 0.602 | 74.5",
}
# `tree` beside `checked`: above it by traffic, above it over the space, and recalling
# less of the two rarest queues; of how many
REHEARSED_COUNTS = {"grown": (27, 9, 23, 27), "copies": (7, 2, 20, 20)}

# §0's closed at-once answers, right by traffic, in the order they were asked
CLOSED = {
    "corrections/l_r1": "0.8536 · 0.7952 · 0.9453",
    "corrections/l_r2": "0.7759 · 0.7866 · 0.9078",
    "corrections/l_r3": "0.8200 · 0.8808 · 0.7836",
    "ranked/l_r1": "0.7860 · 0.8307 · 0.8683",
    "ranked/l_r2": "0.8991 · 0.9458 · 0.9041",
    "ranked/l_r3": "0.9112 · 0.9148 · 0.8201",
    "ranked/k_r1": "0.9034 · 0.8555 · 0.7589",
    "ranked/k_r2": "0.8747 · 0.8247 · 0.9569",
    "ranked/k_r3": "0.9423 · 0.8420 · 0.8776",
}


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the messages
    and the pin: the closed plans', with this plan's budget."""
    return {**GP.settings(), "max_tokens": MAX_TOKENS}


def session_path(session: str) -> Path:
    if session not in SESSIONS:
        raise ValueError(f"no session {session!r}: {SESSIONS}")
    return OUT / f"{session}.json"


def partial_path(session: str) -> Path:
    """A session's partial file: git-ignored, appended to as each answer arrives."""
    return session_path(session).with_suffix(".partial.jsonl")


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
