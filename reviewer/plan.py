"""
The gate and the constants of `PLAN_REVIEWER.md`, in one place. **On the asker's
path**: no name or string here carries a label (`RV-g2`).

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_REVIEWER.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.
Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds, asks or writes anything, and `reviewer/ask.py`
before it builds a client. No flag skips it. The free stages get the gate too:
what it protects is the order of events, that §0 was signed before any figure
that could inform it existed.

§0'S VALIDITY IS HERE, ONCE. An answer is valid when the call came back, after
its retries, with an object whose `action` names one of the eight queues, from
the pinned provider. An empty object, a ninth queue, a failed call and another
provider's answer are not. The asker's flag and the scorer both call `valid`,
so they cannot part as `PLAN_HALVES.md`'s did.

THE REQUEST IS THE LOOP'S (§2.1, §2.8): `PLAN_CORRECTIONS.md`'s L runs', whose
bases are reviewed, imported from `corrections/plan.py` and never retyped. The
lever, its lines and its budgets are `PLAN_NESTED.md`'s, imported from
`nested/plan.py`. `tests/test_reviewer.py` pins that they are the same objects.
Every other constant is pinned by value, so that moving one after a figure
exists is visible in a diff. **The lines are fractions**, and every comparison
with them is exact.

THE SEEDS were fixed when the package was written, before any was drawn.
- **`ORDER_SEED = 167`**, the prime after `PLAN_MISSING.md`'s 163, becomes one
  stream per session, from a string seed: the smoke run's draw and each pass's
  order.
- **`SHUFFLE_SEED = 24000`**, above `PLAN_AGAIN.md`'s reviewers, becomes one
  stream per run, pass and shuffled reviewer, from a string seed.

CPython seeds a string through SHA-512, so no draw depends on `PYTHONHASHSEED`.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction as F
from pathlib import Path
from typing import Any

from harness.domain import ACTIONS

from corrections import plan as CP
from nested import plan as NP
from reuse import plan as reuse_plan

PLAN = Path("PLAN_REVIEWER.md")
OUT = Path("results_reviewer")
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §2.1, §2.8: the request, PLAN_CORRECTIONS.md's L runs', imported -----------------------
MODEL = CP.MODEL
TEMPERATURE = CP.TEMPERATURE
REASONING = CP.REASONING           # {"effort": "high"}, on every call
MAX_TOKENS = CP.MAX_TOKENS         # 16,000, the loop's
MAX_RETRIES = CP.MAX_RETRIES
CALL_RETRY_WAIT = CP.CALL_RETRY_WAIT
RATE_LIMITED = CP.RATE_LIMITED
RATE_LIMIT_WAIT = CP.RATE_LIMIT_WAIT
PROVIDER = CP.PROVIDER             # DeepInfra's fp8 endpoint, fallbacks off
PROVIDER_NAME = CP.PROVIDER_NAME
LEVEL = CP.LEVEL                   # 1: the catalogue
N = CP.N                           # 2,000
SEED = CP.SEED                     # 17

# --- §2.5, §8: the pool of asks, PLAN_CORRECTIONS.md's at-once asks' rule ------------------
WORKERS = CP.WORKERS               # 4, or 1 if the smoke run meets a refusal for the rate
MAX_REASKS = CP.MAX_REASKS         # 2: an invalid answer is asked again, at most twice
MAX_CONSECUTIVE_FAILURES = CP.MAX_CONSECUTIVE_FAILURES   # 5: an outage, not answers

# --- §2.2: the question, PLAN_QUEUE_ALONE.md's plain arm at level 1 -------------------------
ARM = "q"
SYSTEM_SHA16 = "ce1c518c9a34eb7a"  # queue_alone.prompts.system_prompt("q", 1), §0's figure 2
SYSTEM_CHARS = 2210

# --- §2.3, §2.4, §2.6: the tickets and the sessions -------------------------------------------
N_TICKETS = 1743                   # every distinct arrival, named by its first arrival
SESSIONS = ("smoke", "pass1", "pass2")
PASSES = ("pass1", "pass2")
ORDER_SEED = 167
SMOKE_TICKETS = 8
# The smoke run's eight tickets, as `order_rng("smoke")` drew them from the 291
# arrivals in no run's pool, sorted by name, in the order drawn. `RV-g3` draws
# them again from the pools.
SMOKE = (71, 1472, 759, 630, 1902, 554, 52, 1450)

# --- §0, §2.9: the lever, PLAN_NESTED.md's, imported ----------------------------------------
L_RUNS = NP.L_RUNS
N_SPACE = NP.N_SPACE
N_HALF = NP.N_HALF
BUDGETS = NP.BUDGETS
ROW_BUDGET = NP.ROW_BUDGET         # 50
DRAWS = NP.DRAWS                   # 25 drawn arms a pool and kind
DRAW_SEED = NP.DRAW_SEED
KINDS = ("label", "yes_no")
POOL = "arrivals"
ROW_KIND = "label"

# --- §0: the comparators read in Stage C ------------------------------------------------------
SHUFFLED = 25                      # shuffled reviewers a run and pass
SHUFFLE_SEED = 24000
COMPILED = 5                       # PLAN_CORRECTIONS.md's five at-once asks with no label
COMPILED_SESSION = "prior"         # their session in that plan

# --- §0: the lines ----------------------------------------------------------------------------
RV_A_LINE = NP.NE_A_LINE           # keep's in L r1 and L r2, the guard's in L r3
RV_B_LINE = NP.NE_D_LINE           # the best ranking's in L r1 and L r2, at once's in L r3
RV_E_LINE = NP.NE_E_LINE           # points keep decides right outside the keyword half
LINES = {"RV-a": RV_A_LINE, "RV-b": RV_B_LINE, "RV-e": RV_E_LINE}
ROWS = ("RV-a", "RV-b", "RV-c", "RV-d", "RV-e")
# Each row: its statistic, read off the model's configuration, and the side of
# its line on which a run holds. RV-c and RV-d read a median of comparators.
SIDES = {"RV-a": ">", "RV-b": ">", "RV-c": "<", "RV-d": ">", "RV-e": ">"}
MEDIANS = {"RV-c": "shuffled", "RV-d": "compiled"}   # the 13th of 25, the 3rd of 5
NO_VALUE_SHARE = F(1, 10)          # above it, a run's pool abstaining leaves the rows no value

# --- §0's figures 1, 2 and 4, counted before signature without the truth ---------------------
# `RV-g3` recomputes them, and Stage A records them.
FIGURES: dict[str, Any] = {
    "tickets": 1743,
    # each run's arrivals' pool: its tickets, its cells, the base's units
    "pools": {"l_r1": [1241, 537, 60], "l_r2": [1122, 499, 69], "l_r3": [1076, 425, 37]},
    # the pools' union, the tickets in all three, the arrivals in none
    "union": [1452, 800, 291],
    # the pool cells' first arrivals, which alone the chosen selector asks
    "askable": {"l_r1": 537, "l_r2": 499, "l_r3": 425, "union": 773},
    # PLAN_NESTED.md's chosen arms on the arrivals' pool, both kinds, three runs
    "oracle": {"at_fifty": 130, "to_the_stop": 391,
               "stopped": {"label": [222, 179, 123], "yes_no": [222, 180, 131]}},
    "question": {"system_chars": SYSTEM_CHARS, "system_sha16": SYSTEM_SHA16,
                 "user_chars": [193, 202, 213], "queue_alone_asks": 81},
    "compiled": {"answers": 5, "rules": [8, 8, 9, 10, 10], "rejected": 0,
                 "decide_every_ticket": True},
}


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the
    messages and the pin: the loop's one reasoning setting and one budget."""
    return CP.settings()


def valid(failure: str | None, payload: Any, served_by: str | None) -> bool:
    """§0's validity, the one both the asker's flag and the scorer read."""
    return (failure is None and isinstance(payload, dict)
            and payload.get("action") in ACTIONS and served_by == PROVIDER_NAME)


# --- §7 to §9: the records --------------------------------------------------------------------
# Functions, not constants, so that every path follows `OUT` wherever it points:
# the tests point it at a temporary directory and must never land in
# `results_reviewer/`.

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
    """The smoke run's draw, or a pass's order."""
    if session not in SESSIONS:
        raise ValueError(f"no session {session!r}: {SESSIONS}")
    return random.Random(f"PLAN_REVIEWER/order/{ORDER_SEED}/{session}")


def shuffle_rng(tag: str, session: str, s: int) -> random.Random:
    """Shuffled reviewer `s` of run `tag`, at the count of pass `session`."""
    if tag not in L_RUNS or session not in PASSES or not 0 <= s < SHUFFLED:
        raise ValueError(f"no shuffled reviewer {s} of {tag} at {session}")
    return random.Random(f"PLAN_REVIEWER/shuffled/{SHUFFLE_SEED}/{tag}/{session}/{s}")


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
