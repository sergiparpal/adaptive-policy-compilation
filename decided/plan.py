"""
The gate and the constants of `PLAN_DECIDED.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_DECIDED.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied
(§10 of the plan). If a blocking check ever forces an amendment after the
signature, the amendment carries its own line and `MIN_SIGNATURES` rises with
it.

Every module of this package that writes a record calls `refuse_unsigned`
before it measures, builds or writes anything, and `decided/ask.py` calls it
before it constructs a client. No flag skips it. **The free stages get the gate
too**: what it protects is the order of events, not money. A record of this plan
written before the signature would be a figure that existed before its band.

THE REQUEST IS `PLAN_CAUSE.md`'S, IMPORTED AND NOT RETYPED (§2.7), which is
`PLAN_HALVES.md`'s, which is the loop's first call's. `cause.plan` takes the
model, the temperature, the reasoning setting, the budget, the retries, the
waits and the pin from `halves.plan`. The pin is DeepInfra's fp8 endpoint
(§2.6).

THE TICKETS ARE THE FROZEN ERRORS' (§0, §2.2): the 110 of `PLAN_HALVES.md`'s 136
at which a reasoning loop at level 3 met a reported error, one error each, in
`decided/errors.py`. `DE-g3` holds them to the 30 records. Nothing on the
asker's path opens a record.

§0'S VALIDITY IS HERE, ONCE. An answer is valid when the call came back, after
its retries, with a payload that parses, from the pinned provider. An empty
object parses: it is valid, and Stage C classes it *no rule*. The asker's flag
and the scorer both call `valid`, so they cannot part as `PLAN_HALVES.md`'s did.

THE CONSTANTS are §2's and the lines are §0's, fixed before any figure of the
plan existed. `tests/test_decided.py` pins every one of them, so that moving one
after a figure exists is visible in a diff. **The lines are fractions**, and
every comparison with them is exact.

THE SEEDS. `EVENT_SEED = 139` drew the error at each ticket, and `ORDER_SEED =
149` becomes one stream per session, each from a string seed. CPython seeds a
string through SHA-512, so neither depends on `PYTHONHASHSEED`.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from cause import plan as cplan
from halves import plan as hplan
from reuse import plan as reuse_plan

from . import errors

PLAN = Path("PLAN_DECIDED.md")
OUT = Path("results_decided")
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §2.7: the request, PLAN_CAUSE.md's, which is the loop's first call's -----------------
MODEL = cplan.MODEL
PROMPT = cplan.PROMPT              # v1, the system prompt's base
TEMPERATURE = cplan.TEMPERATURE
REASONING = cplan.REASONING        # {"effort": "high"}, on every call
MAX_TOKENS = cplan.MAX_TOKENS
MAX_RETRIES = cplan.MAX_RETRIES
CALL_RETRY_WAIT = cplan.CALL_RETRY_WAIT
RATE_LIMITED = cplan.RATE_LIMITED
RATE_LIMIT_WAIT = cplan.RATE_LIMIT_WAIT

# --- §2.6: the pin --------------------------------------------------------------------------
PROVIDER = cplan.PROVIDER          # DeepInfra's fp8 endpoint, fallbacks off
PROVIDER_NAME = cplan.PROVIDER_NAME

# --- the inputs, every one of them read-only ------------------------------------------------
LEVEL = cplan.LEVEL                # 3
N = cplan.N                        # 2,000
SEED = cplan.SEED                  # 17

# --- §0: the arms ---------------------------------------------------------------------------
ARMS = ("v", "r", "q", "d")        # v2b's paragraph, the review notice, the queue, the rule

# --- §0, §2.2: the tickets and their errors --------------------------------------------------
HALVES_TICKETS = hplan.TICKETS     # PLAN_HALVES.md's 136
TICKETS = tuple(sorted(errors.ERRORS))
N_TICKETS = 110
ONCALL = hplan.ONCALL              # T₇, the rarest queue's seven
EVENT_SEED = 139
# The 30 runs' loop groups, in figure 2's order, which is the draw's order.
LOOP_GROUPS = ("reasoned_loop", "channel", "placement", "whole_v1c", "whole_v1d", "impasse")
DEEPINFRA_GROUPS = ("placement", "whole_v1c", "whole_v1d", "impasse")
N_RUNS = 30

# --- §2.3: the sessions ---------------------------------------------------------------------
SESSIONS = ("smoke", "pass1", "pass2", "oncall")
PASSES = ("pass1", "pass2")
SMOKE_PER_ARM = 2
ONCALL_REPEATS = 4
ORDER_SEED = 149

# --- §0: the limits -------------------------------------------------------------------------
MAX_CONSECUTIVE_FAILURES = 5       # an outage, not answers
MAX_INVALID_SHARE = Fraction(1, 20)  # above it, a row has no value
DE_A_MIN_TICKETS = 50
DE_EF_MIN_R = 50                   # right-queue answers an arm needs for DE-e and DE-f

# --- §0: the lines --------------------------------------------------------------------------
LINES = {
    "DE-a": Fraction(1, 10),       # holds WITHIN ±: the mean by ticket of today's v less PLAN_CAUSE.md's
    "DE-b": Fraction(1, 2),        # holds at >= : Q_v − Q_r
    "DE-c": Fraction(-1, 10),      # holds at >= : Q_q − Q_v
    "DE-d": Fraction(-1, 10),      # holds at >= : Q_d − Q_v
    "DE-e": Fraction(1, 5),        # holds at >= : W_q − W_v
    "DE-f": Fraction(1, 10),       # holds at >= : W_q − W_d
    "DE-g": Fraction(1, 5),        # holds at >= : A_d⁷ − A_v⁷
}
SIDES = {"DE-a": "within", "DE-b": ">=", "DE-c": ">=", "DE-d": ">=", "DE-e": ">=",
         "DE-f": ">=", "DE-g": ">="}
ROWS = tuple(LINES)


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the
    messages and the pin: the loop's one reasoning setting and one budget."""
    return cplan.settings()


def valid(failure: str | None, payload: Any, served_by: str | None) -> bool:
    """§0's validity, the one both the asker's flag and the scorer read."""
    return failure is None and isinstance(payload, dict) and served_by == PROVIDER_NAME


# --- the closed records, read where their own plan puts them --------------------------------

def cause_sample() -> Path:
    """`PLAN_CAUSE.md`'s Stage A record: the design whose `v` and `r` prompts are
    this plan's."""
    return cplan.sample_path()


def cause_ask(session: str) -> Path:
    """`PLAN_CAUSE.md`'s session records, whose arms `v` and `r` are this plan's."""
    return cplan.ask_path(session)


def cause_score() -> Path:
    """`PLAN_CAUSE.md`'s Stage C record, which `DE-g2` holds the instrument to."""
    return cplan.score_path()


def halves_ask(session: str) -> Path:
    """`PLAN_HALVES.md`'s session records, whose arm `v` is this plan's too."""
    return hplan.ask_path(session)


# --- §7 to §9: the records --------------------------------------------------------------------
# Functions, not constants, so that every path follows `OUT` wherever it points:
# the tests point it at a temporary directory and must never land in
# `results_decided/`.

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
    """The order of one session, or the smoke run's draw."""
    if session not in SESSIONS:
        raise ValueError(f"no session {session!r}: {SESSIONS}")
    return random.Random(f"PLAN_DECIDED/order/{ORDER_SEED}/{session}")


def event_rng(ticket: int) -> random.Random:
    """The draw of one ticket's error among its reported errors (§0's figure 4)."""
    return random.Random(f"PLAN_DECIDED/event/{EVENT_SEED}/{ticket}")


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
