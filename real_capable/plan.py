"""
The gate of `PLAN_REAL_CAPABLE.md` §10, and the constants its §0, §1, §3, §7 and §8 fix,
in one place.

THE GATE COUNTS SIGNATURES. Every line of `PLAN_REAL_CAPABLE.md` that starts `**Signed by
Sergi:` must be filled in, with a name and a date, and at least one must exist. It reads
this plan and no other, and no flag skips it. The counting is `real_drift/plan.py`'s, called
with this plan's path.

What the closed session fixed is imported from `PLAN_REAL_MODEL.md`'s constants: its model,
its pin, its request and its waits. The sample, the second model and the lines are this
plan's own, and `tests/test_real_capable.py` pins every one by value.

`SAMPLE_SHA`, `COUNTS` and `ARITHMETIC` are what the plan prints of the material, and the
checks bring them back. Nothing here reads a list, an answer or a record.
"""

from __future__ import annotations

import json
import os
import sys
from fractions import Fraction as F
from pathlib import Path
from typing import Any

from real_drift import plan as RD
from real_model import plan as OM

PLAN = Path("PLAN_REAL_CAPABLE.md")
OUT = Path("results_real_capable")
SAMPLE_PATH = OUT / "sample.json"
SMOKE_PATH = OUT / "smoke.json"
SESSION_PATH = OUT / "session.json"
SESSIONS = {"smoke": SMOKE_PATH, "session": SESSION_PATH}
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1

# The answers quote other people's paths, so they stay outside git (§2.6).
KEPT = Path(os.environ.get("REAL_CAPABLE_KEPT", "scratch/capable-model-2027-01"))
ANSWERS = KEPT / "answers"

# --- §0 and §2.5: who answers, and where each is asked ------------------------------------------
CAPABLE, AGAIN, KEPT_ARM = "capable", "again", "kept"
ARMS = (CAPABLE, AGAIN)                        # the two that are asked; `kept` has answered
MODELS = {CAPABLE: "claude-sonnet-5-5", AGAIN: OM.MODEL}
PLACES = {CAPABLE: "Anthropic", AGAIN: OM.PROVIDER_NAME}       # as an attempt's `provider` says it
ANTHROPIC = "https://api.anthropic.com"        # said here, or the environment could move it
PROVIDER = OM.PROVIDER                         # `again`'s pin: DeepInfra's fp8, no fallbacks
MAX_TOKENS = OM.MAX_TOKENS                     # 32,000, reasoning included, for both
# What `capable`'s request carries beside the messages (§2.4).
THINKING = {"type": "adaptive", "display": "summarized"}
EFFORT = {"effort": "high"}
PRICES = {CAPABLE: (F(2), F(10)),              # dollars a million tokens, read and written
          AGAIN: (OM.PRICE_READ, OM.PRICE_WRITTEN)}

# --- §1 and §3: the sample ----------------------------------------------------------------------
AFTER = "2026-06-30"                           # the file changed hands after this day, in UTC
OUT_SINCE = "2026-09-28"                       # the day `capable` came out, for a reading
A_LIST = 10                                    # the most a list gives
DRAW_SEED = "draft/17/{}"                      # of a list's name
SAMPLE_SHA = "c7b73f84bf8ae836bb96caf7355062dfd41b3d907013c4023ae1c3519cb7c8b2"
SMOKE_LISTS = 12                               # a notice each, of those the sample leaves out
SMOKE_SEED = "smoke/17"
ORDER_SEED = "order/17/{}"                     # of a session's name: both arms shuffled together

# --- §3 and §8: the ask, and how a session goes -----------------------------------------------------
CALLS = 2                                      # an ask's: the question, and once what §3 sends after
AT_A_TIME = 8
MAX_CONSECUTIVE_FAILURES = 5                   # an outage, not answers
CALL_RETRY_WAIT = OM.CALL_RETRY_WAIT           # before a failed call's two retries
RATE_LIMITED = OM.RATE_LIMITED
CEILING = 40                                   # dollars: no new ask starts once they are spent
STOP_TO_ASK = 25                               # a session priced above this needs Sergi's word
SMOKE_READABLE = 10                            # of each arm's twelve
SMOKE_REASONED = 10                            # of `capable`'s, which decides when to reason

# --- §0: the rows -------------------------------------------------------------------------------------
LINES = {"CM-a": F(29, 50), "CM-b": F(1, 10), "CM-c": F(1, 10), "CM-d": F(1, 5), "CM-e": F(1, 10)}

# --- §1's counts, and what §0 says was already known at the sample ---------------------------------------
COUNTS: dict[str, Any] = {
    "asked": [1790, 33], "after": [1009, 29], "sample": [237, 29], "left out": [781, 31],
    "from the start": 111, "three lists": 316,
    "sizes": [*[10] * 21, 8, 7, 4, 3, 2, 1, 1, 1],
    "exact": {"kept": 80, "line": 85, "widest": 104, "own folder": 43, "move": 61, "file": 24,
              "pair": 105, "some free rule": 144, "the line in force": 183},
    "no free rule": {"notices": 93, "kept": 7, "the line in force": 39},
    "kept errs": {"few": 129, "many": 19, "both": 9},
    "nobody's": 11, "after it came out": 110,
    "tokens": [1101140, 1420624],
    "by what was right": {
        "none of them": [71, 5, 0, 0, 18],
        "the line that had decided it": [59, 21, 59, 34, 59],
        "another folder above it": [42, 8, 0, 19, 41],
        "its own folder": [41, 34, 20, 31, 41],
        "the file alone": [24, 12, 6, 20, 24]},
}

# --- §0's arithmetic ------------------------------------------------------------------------------------
TIMES = 4000                                   # draws of the sample's lists behind a probability
PLAYINGS = (0, 1, 2, 3, 4)                     # seeds: each program is played five times, whole
# who answers: how often right, and otherwise what. Exact on the sample, how many of the five
# playings cleared `OM-b`'s line, and how often CM-a to CM-d would hold.
ARITHMETIC = {
    (.8, "widest"): ("0.705", 5, "0.98", "1.00", "1.00", "0.97"),
    (.7, "widest"): ("0.672", 5, "0.94", "1.00", "1.00", "0.93"),
    (.8, "own"): ("0.654", 5, "0.92", "1.00", "0.99", "0.97"),
    (.6, "widest"): ("0.639", 4, "0.83", "1.00", "0.98", "0.82"),
    (.8, "file"): ("0.638", 5, "0.86", "1.00", "0.97", "0.97"),
    (.5, "widest"): ("0.605", 4, "0.66", "1.00", "0.90", "0.57"),
    (.7, "own"): ("0.595", 4, "0.62", "1.00", "0.87", "0.93"),
    (.7, "file"): ("0.571", 2, "0.44", "1.00", "0.69", "0.93"),
    (.6, "own"): ("0.536", 1, "0.17", "0.99", "0.43", "0.81"),
    (.6, "file"): ("0.504", 0, "0.05", "0.91", "0.24", "0.81"),
    (.5, "own"): ("0.477", 2, "0.01", "0.83", "0.09", "0.58"),
    (.5, "file"): ("0.437", 0, "0.00", "0.50", "0.03", "0.58"),
    (0., "kept"): ("0.338", None, "0.00", "0.00", "0.00", "0.00"),
}


def requests() -> dict[str, Any]:
    """What each arm is asked under, beside the messages: for the records, and for the file
    of answers, which is not taken up under another."""
    return json.loads(json.dumps({
        CAPABLE: {"model": MODELS[CAPABLE], "at": ANTHROPIC, "max_tokens": MAX_TOKENS,
                  "thinking": THINKING, "output_config": EFFORT},
        AGAIN: {"model": MODELS[AGAIN], "provider": PROVIDER, "settings": OM.settings()}}))


# --- the gate ---------------------------------------------------------------------------------------------

def gate_signature(path: Path = PLAN) -> dict:
    """Every signature line of this plan filled in, and at least one. A line with no name or
    no date is a blank one."""
    gate = RD.gate_signature(path)
    return gate | {"passes": gate["passes"] and gate["found"] >= MIN_SIGNATURES}


def refuse_unsigned(what: str, path: Path = PLAN) -> dict:
    """Exit before anything is built, spent, measured or written while §0 is unsigned."""
    gate = gate_signature(path)
    if not gate["passes"]:
        sys.exit(f"\nREFUSED: {what} while {path.name} is unsigned — "
                 f"{gate['found']} signature line(s), {gate['unsigned']} blank.\n"
                 "  A model may draft a band and may not sign one. Nothing was "
                 "built, spent or written.\n")
    return gate
