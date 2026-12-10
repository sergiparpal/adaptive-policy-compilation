"""
The gate and the constants of `PLAN_FAMILY.md`, in one place. **On the askers'
path**: no name or string here carries a label (`FA-g2`).

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_FAMILY.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.
Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds, asks or writes anything, and `family/ask.py` before
it builds a client. No flag skips it. The free stages get the gate too: what it
protects is the order of events, that §0 was signed before any figure that could
inform it existed.

THE MODELS AND THE PINS (§2.1, §2.6). deepseek is `PLAN_REVIEWER.md`'s model on
that plan's pin, DeepInfra's fp8 endpoint, imported. hy3 is `tencent/hy3` on
its one endpoint, Tencent's fp8, with fallbacks off. **The provider's name is
the one OpenRouter's response gives**, `DeepInfra` for deepseek and the
listing's `Tencent` for hy3: OpenRouter does not document the field, so the
smoke check reads the record for it before the passes (§8).

THE REQUESTS ARE THE CLOSED PLANS' (§0, *What it changes*), with the model and the
pin replaced. Four lanes carry them:
  - **`q`** and **`r`**, first match's plain question at level 3 with reasoning
    off and on: `first_match.plan.settings`, imported;
  - **`compile`**, `PLAN_MANUAL.md`'s compile at once: its reasoning, off, and its
    budget, imported from `manual/plan.py`;
  - **`rv`**, the reviewer's plain question at level 1: `PLAN_REVIEWER.md`'s
    settings, which are `PLAN_CORRECTIONS.md`'s L runs', imported.
A lane is *off* when its request sends `{"effort": "none"}`, and *on* when it
sends `{"effort": "high"}`.

§0'S VALIDITY IS HERE, ONCE. `valid` reads an ask's kind, the provider name it
must come from, and what came back. The askers' flag and the scorer both call
it, so they cannot part as `PLAN_HALVES.md`'s did. A provider of `None` accepts
any, and only the scorer's reading of `PLAN_MANUAL.md`'s compile, which pinned
nothing, passes it.

THE LINES are §0's, each a closed plan's, imported as the same objects: `FM-e`'s
9/10 from `first_match/plan.py`, `G-a`'s 19/20 from `manual/plan.py` and
`NE-a`'s, which `RV-a` read, from `nested/plan.py`. **They are fractions**, and
every comparison with them is exact.

THE SEED was fixed when the package was written, before any was drawn.
**`ORDER_SEED = 173`**, the prime after `PLAN_REVIEWER.md`'s 167, becomes one
stream per session, and one for the smoke run's draws, from a string seed.
CPython seeds a string through SHA-512, so no draw depends on `PYTHONHASHSEED`.
"""

from __future__ import annotations

import json
import random
import sys
from fractions import Fraction as F
from pathlib import Path
from typing import Any

from harness.domain import ACTIONS

from first_match import plan as FP
from manual import compile as MC
from manual import plan as MP
from nested import plan as NP
from reuse import plan as reuse_plan
from reviewer import plan as RP

PLAN = Path("PLAN_FAMILY.md")
OUT = Path("results_family")
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §2.1, §2.6: the models, their pins and the names their provider answers under ----------
REFERENCE, FAMILY = "deepseek", "hy3"
KEYS = (REFERENCE, FAMILY)
MODELS = {REFERENCE: RP.MODEL, FAMILY: "tencent/hy3"}
PINS = {REFERENCE: RP.PROVIDER,
        FAMILY: {"order": ["tencent/fp8"], "allow_fallbacks": False}}
PROVIDER_NAMES = {REFERENCE: RP.PROVIDER_NAME, FAMILY: "Tencent"}
TEMPERATURE = 0

# --- §0, §2.2: the asks, their lanes and the closed settings each lane sends ----------------
KINDS = ("fm", "compile", "rv")
LANES = ("q", "r", "compile", "rv")
KIND_OF_LANE = {"q": "fm", "r": "fm", "compile": "compile", "rv": "rv"}
FM_ARMS = ("q", "r")
OFF = ("q", "compile")
ON = ("r", "rv")
FM_LEVEL = FP.LEVEL                # 3: the 29 rules
FM_PROMPTS = FP.TICKET_PROMPTS     # 171 an arm
FM_DECISIONS = FP.DECISIONS        # 320
COMPILE_LEVELS = tuple(MP.LEVELS)  # 0 to 3
COMPILE_ASKS = MP.ASKS             # five a level and model
COMPILE_LEVEL = 3                  # the level FA-d and part (iii) read
RV_ARM = RP.ARM                    # PLAN_QUEUE_ALONE.md's plain arm
RV_LEVEL = RP.LEVEL                # 1: the catalogue
N_TICKETS = RP.N_TICKETS           # 1,743
N = RP.N                           # 2,000
SEED = RP.SEED                     # 17

# --- §2.7, §2.5: the retries, the waits and the pool --------------------------------------------
MAX_RETRIES = FP.MAX_RETRIES       # 2, within an ask: first match's retry by cause
CALL_RETRY_WAIT = FP.CALL_RETRY_WAIT
RATE_LIMITED = RP.RATE_LIMITED
RATE_LIMIT_WAIT = RP.RATE_LIMIT_WAIT
MAX_REASKS = RP.MAX_REASKS         # 2: a reviewer ticket's invalid answer, asked again
WORKERS = RP.WORKERS               # 4, or 1 if the smoke run meets a refusal for the rate
MAX_CONSECUTIVE_FAILURES = RP.MAX_CONSECUTIVE_FAILURES   # 5: an outage, not answers

# --- §1, §2.4, §2.8: the sessions --------------------------------------------------------------
SESSIONS = ("smoke", "fm1", "fm2", "compile", "rv1", "rv2")
KIND_OF_SESSION = {"fm1": "fm", "fm2": "fm", "compile": "compile", "rv1": "rv", "rv2": "rv"}
PASS_OF = {"fm1": 1, "fm2": 2, "rv1": 1, "rv2": 2}
BEFORE = {"fm1": "smoke", "fm2": "fm1", "compile": "fm2", "rv1": "compile", "rv2": "rv1"}
ORDER_SEED = 173
SMOKE_PER_MODEL = 9
SMOKE_FM_TICKETS = 2
SMOKE_RV_TICKETS = 4
# The smoke run's draws, as `draw_rng()` drew them when the package was written,
# each kept in the order drawn: two of first match's 171 tickets, drawn from
# their sorted list, then four of the 291 arrivals in no run's pool, drawn from
# theirs. `FA-g3` draws them again from the same lists.
SMOKE_FM = (1998, 7)
SMOKE_RV = (1876, 1374, 1812, 1793)
SMOKE_COMPILE = (COMPILE_LEVEL, 1)  # C3, its first ask

# --- §0, §2.9: the lever, PLAN_REVIEWER.md's, which is PLAN_NESTED.md's, imported --------------
L_RUNS = RP.L_RUNS
N_SPACE = RP.N_SPACE
N_HALF = RP.N_HALF
BUDGETS = RP.BUDGETS
ROW_BUDGET = RP.ROW_BUDGET         # 50
DRAWS = RP.DRAWS                   # 25 drawn arms a pool and kind
LEVER_KINDS = RP.KINDS             # label and yes or no
POOL = RP.POOL                     # the arrivals
ROW_KIND = RP.ROW_KIND             # label

# --- §0: the lines, each a closed plan's, and the rows -----------------------------------------
FM_E_LINE = FP.FM_E_LINE           # 9/10: FA-b, FA-c, parts (i) and (ii)
G_A_LINE = MP.G_A_LINE             # 19/20: FA-d and part (iii)
NE_A_LINE = NP.NE_A_LINE           # by run: FA-e and part (iv), as RV-a read them
HALF = F(1, 2)                     # FA-f and part (v)
ROWS = ("FA-a", "FA-b", "FA-c", "FA-d", "FA-e", "FA-f")
PARTS = ("i", "ii", "iii", "iv", "v")
# Each part of FA-a is a family row's statistic, read on deepseek's answers.
PART_OF = {"i": "FA-b", "ii": "FA-c", "iii": "FA-d", "iv": "FA-e", "v": "FA-f"}
# Where each row holds: at or above its line, below it, or at or below it in some run.
SIDES = {"FA-b": ">=", "FA-c": "<", "FA-d": ">=", "FA-e": "<= in some run", "FA-f": ">="}

# --- §0: the no-value rules ---------------------------------------------------------------------
FM_MISSING_SHARE = FP.MAX_INVALID_SHARE   # 1/20 of the decisions lacking their answers
OFF_REASONING_SHARE = F(1, 10)     # an off lane's valid answers carrying reasoning tokens
MIN_VALID_COMPILES = MP.MIN_VALID_ASKS    # 3
RV_ABSTAINING_SHARE = RP.NO_VALUE_SHARE   # 1/10 of a run's pool abstaining in pass 1
SEC_MISSING_SHARE = F(1, 10)       # 1/10 of the exception's tickets lacking a pass-1 answer

# --- §0, the vocabulary: the exception's tickets ------------------------------------------------
EXCEPTION_RULE = "H03"             # level 3's identifier of the policy's exception
SECURITY = "SECURITY_INCIDENT"

# --- §0's figures 1 to 3, counted before signature. `FA-g3` recomputes them, and Stage A
# records them.
FIGURES: dict[str, Any] = {
    "prompts": {
        "first_match": {"system_chars": 3476, "system_sha16": "32747d4fe8b3c429",
                        "prompts_an_arm": 171, "serving_none": [0]},
        "compile": {"system_chars": [2152, 3193, 4901, 4459], "user_chars": 41,
                    "system_sha16": ["6b7281eb11c229c1", "fb6af1748467d1eb",
                                     "239493973ef5ae02", "cfa58d8e03a028e2"]},
        "reviewer": {"system_chars": 2210, "system_sha16": "ce1c518c9a34eb7a",
                     "tickets": 1743},
    },
    "exception": 51,
    "asks": {"first_match": 684, "compile": 20, "reviewer": 3486, "a_model": 4190,
             "both": 8380, "smoke": 18},
}


def settings(lane: str) -> dict[str, Any]:
    """What a lane's request carries beyond the model, the temperature, the
    messages and the pin: its reasoning setting and its budget, the closed
    plan's."""
    if lane in FM_ARMS:
        return FP.settings(lane)
    if lane == "compile":
        return {"reasoning": json.loads(json.dumps(MP.REASONING)),
                "max_tokens": MP.COMPILE_MAX_TOKENS}
    if lane == "rv":
        return RP.settings()
    raise ValueError(f"no lane {lane!r}: {LANES}")


def provider_name(model: str) -> str:
    if model not in KEYS:
        raise ValueError(f"no model {model!r}: {KEYS}")
    return PROVIDER_NAMES[model]


def valid(kind: str, provider: str | None, failure: str | None, payload: Any,
          served_by: str | None) -> bool:
    """§0's validity, the one both the askers' flag and the scorer read. An
    answer to first match or the reviewer names one of the eight queues; a
    compile parses into an object with a non-empty list `rules`, as
    `manual.compile.rules_of` reads it; and either came back, after its retries,
    from `provider`. A provider of `None` accepts any."""
    if kind not in KINDS:
        raise ValueError(f"no kind {kind!r}: {KINDS}")
    if failure is not None or (provider is not None and served_by != provider):
        return False
    if kind == "compile":
        return MC.rules_of(payload)[1] is None
    return isinstance(payload, dict) and payload.get("action") in ACTIONS


# --- §7 to §9: the records ------------------------------------------------------------------
# Functions, not constants, so that every path follows `OUT` wherever it points:
# the tests point it at a temporary directory and must never land in
# `results_family/`.

def sample_path() -> Path:
    return OUT / "sample.json"


def score_path() -> Path:
    return OUT / "score.json"


def ask_path(session: str) -> Path:
    if session not in SESSIONS:
        raise ValueError(f"no session {session!r}: {SESSIONS}")
    return OUT / f"ask_{session}.json"


def partial_path(session: str) -> Path:
    """Where a session appends its answers as they arrive. Ignored by git, and
    gone once the session's record is written."""
    if session not in SESSIONS:
        raise ValueError(f"no session {session!r}: {SESSIONS}")
    return OUT / f"ask_{session}.partial.jsonl"


def order_rng(session: str) -> random.Random:
    """A session's order: both models' asks, interleaved."""
    if session not in SESSIONS:
        raise ValueError(f"no session {session!r}: {SESSIONS}")
    return random.Random(f"PLAN_FAMILY/order/{ORDER_SEED}/{session}")


def draw_rng() -> random.Random:
    """The smoke run's draws: first match's two tickets, then the reviewer's
    four."""
    return random.Random(f"PLAN_FAMILY/draw/{ORDER_SEED}")


# ---------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------

def gate_signature(path: Path = PLAN) -> dict:
    """Every signature line of this plan filled in, and at least one."""
    return reuse_plan.gate_signature(path, minimum=MIN_SIGNATURES)


def refuse_unsigned(what: str, path: Path = PLAN) -> dict:
    """Exit before anything is measured, written or spent while §0 is unsigned."""
    gate = gate_signature(path)
    if not gate["passes"]:
        sys.exit(f"\nREFUSED: {what} while {path.name} is unsigned — "
                 f"{gate['found']} signature line(s), {gate['unsigned']} blank.\n"
                 "  A model may draft a band and may not sign one. Nothing was "
                 "written and nothing was spent.\n")
    return gate
