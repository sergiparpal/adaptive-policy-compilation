"""
The gate, the constants, the draws and the declared figures of `PLAN_REPORTED.md`,
in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_REPORTED.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. An amendment carries its own
line and raises the minimum. The counting is `reuse/plan.py`'s, called with this
plan's path and minimum rather than copied (§11 of the plan).

Every module of this package that writes a record calls `refuse_unsigned` before
it measures, builds or writes anything, and `reported/run.py` calls it before it
constructs a client. No flag skips it. **The free stages get the gate too**: what
it protects is the order of events, not money. A record of this plan written
before the signature would be a figure that existed before its band (§11).

THE CLIENT IS `PLAN_PLACEMENT.md`'S, IMPORTED AND NOT RETYPED, PIN INCLUDED (§1,
§2.6, §2.7, rule A): the model, temperature 0, reasoning `{"effort": "high"}`,
16,000 tokens, the retries, the waits a call refused for the rate is waited out
through, and DeepInfra's fp8 endpoint with no fallback. `PROVIDER_NAME` is what
a response's `provider` field is expected to say, and the smoke run holds it to
what it says.

THE ARMS (§0, §5). Both run `PLAN_PLACEMENT.md`'s v1c: `PLAN_CHANNEL.md`'s channel
arm at coverage 1/2 with v1c's placement round. An arm is named by its protocol:
`v1c`, that plan's arm, called and not changed; and `v1r`, v1c with
`PLAN_DECIDED.md`'s arm `d`'s paragraph at the first call of an escalation whose
cause is a reported ERROR, filled with the engine's decision at the case
(`reported/protocol.py`).

THE DRAWS (§5.3) are `PLAN_CHANNEL.md`'s, called through `placement.plan` and so
through `channel.plan`: run `k` of both arms reads stream `r<k>`, and the smoke
run reads `smoke`. No new draw seed is drawn, so the pairing of §0 is that plan's
draws case for case, as `PLAN_PLACEMENT.md`'s, `PLAN_WHOLE.md`'s and
`PLAN_IMPASSE.md`'s were.

THE SEED (§11) was fixed by rule before any draw was computed: the next prime
after `PLAN_DECIDED.md`'s 149, the largest seed under 2,000 the tree assigns.
`ORDER_SEED` draws one thing, which arm runs first, from `ARMS`, so the order of
`ARMS` is pinned.

THE RAREST QUEUE'S RULES (§0) are the two listed rules of `ONCALL_ESCALATION`.
`ONCALL_RULES` transcribes them, and `RP-g2` holds the pair to the text's queues.

THE LABELS THE TRIGGER READS are `PLAN_REUSE.md`'s first Stage B record's, as
`PLAN_CHANNEL.md`'s, `PLAN_PLACEMENT.md`'s, `PLAN_WHOLE.md`'s and
`PLAN_IMPASSE.md`'s triggers read them (rule B): handed in, never the oracle's.

THE CONSTANTS are §11's and the lines are §0's, fixed before any figure of the
plan existed. `tests/test_reported.py` pins every one of them, so that moving one
after a figure exists is visible in a diff. **The lines are fractions**, and
every comparison with them is exact. Each row's side is in `SIDES`: `RP-a`,
`RP-b`, `RP-c`, `RP-e` and `RP-f` hold at or above their lines, and `RP-d` at or
below.

`DECLARED` holds the figures §0 lists as computed while drafting, numbered as §0
numbers them. `RP-g2` and `RP-g3` recompute them and refuse if one departs;
Stage A recomputes all eight and records whether each came back.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from pathlib import Path

from placement import plan as pl_plan
from reuse import plan as reuse_plan

PLAN = Path("PLAN_REPORTED.md")
OUT = Path("results_reported")
MIN_SIGNATURES = 1                 # §0's line

# --- §11: the client, PLAN_PLACEMENT.md's, pin included ----------------------------------
MODEL = pl_plan.MODEL
PROMPT = pl_plan.PROMPT            # v1, the system prompt's base
TEMPERATURE = pl_plan.TEMPERATURE
REASONING = pl_plan.REASONING      # {"effort": "high"}, on every call
MAX_TOKENS = pl_plan.MAX_TOKENS
MAX_RETRIES = pl_plan.MAX_RETRIES
CALL_RETRY_WAIT = pl_plan.CALL_RETRY_WAIT
RATE_LIMITED = pl_plan.RATE_LIMITED
RATE_LIMIT_WAIT = pl_plan.RATE_LIMIT_WAIT
PROVIDER = pl_plan.PROVIDER        # {"order": ["deepinfra/fp8"], "allow_fallbacks": False}
PROVIDER_NAME = pl_plan.PROVIDER_NAME

# --- §11: the protocol --------------------------------------------------------------------
PROTOCOLS = ("v1c", "v1r")
LEVEL = pl_plan.LEVEL              # 3
SYSTEM_PROMPT_SHA16 = pl_plan.SYSTEM_PROMPT_SHA16
REVIEW_PARAGRAPH_SHA16 = "58f4614d2a3d123e"   # PLAN_CAUSE.md's arm r's paragraph, §5.2
QUEUE_LINE_SHA16 = "57b2e67173e05d2c"         # PLAN_DECIDED.md's queue line's template
RULE_LINES_SHA16 = "4a804548dc1acac4"         # PLAN_DECIDED.md's rule lines' template
BLIND_BASE_SHA16 = "8de0ebf50ce9a54b"         # v2b's, which the review paragraph opens with

# --- §11: the arms and the causes (§5) ------------------------------------------------------
IMPASSE, CONFLICT, ERROR = pl_plan.IMPASSE, pl_plan.CONFLICT, pl_plan.ERROR
CAUSES = pl_plan.CAUSES
ARMS = PROTOCOLS                   # an arm is named by its protocol; ORDER_SEED picks from it
COVERAGE = pl_plan.COVERAGE        # 1/2, PLAN_CHANNEL.md's channel arm's

# --- §11: the runs ---------------------------------------------------------------------------
REPS = 3
N = pl_plan.N                      # 2,000
SEED = pl_plan.SEED                # 17
SMOKE_N = 60
SMOKE_ARM = "v1r"
MAX_ESCALATIONS = 400              # §1's cap
MAX_CONSECUTIVE_FAILURES = 5       # an outage, not answers (§5.4)

# --- §11: the seed -----------------------------------------------------------------------------
ORDER_SEED = 151

# --- §0: the rarest queue's two listed rules ----------------------------------------------------
ONCALL = "ONCALL_ESCALATION"
ONCALL_RULES = ("H04", "H05")

# --- §0: the lines ---------------------------------------------------------------------------
RP_A_LINE = Fraction(1, 10)        # holds at >= : median whole_X(r), v1r, less v1c's
RP_B_LINE = Fraction(1, 20)        # holds at >= : median win_E(r), v1r, less v1c's
RP_C_LINE = Fraction(1, 100)       # holds at >= : median space(B), v1r, less v1c's
RP_D_LINE = Fraction(1, 40)        # holds at <= : median space(B), v1c, less v1r's
RP_E_LINE = Fraction(1, 2)         # holds at >= : A_O over v1r's runs pooled
RP_F_LINE = Fraction(1, 6)         # holds at >= : median oncall(B), v1r, less v1c's
RP_E_MIN = 4                       # the first calls RP-e needs, pooled, to have a value

LINES = {"RP-a": RP_A_LINE, "RP-b": RP_B_LINE, "RP-c": RP_C_LINE, "RP-d": RP_D_LINE,
         "RP-e": RP_E_LINE, "RP-f": RP_F_LINE}
SIDES = {"RP-a": ">=", "RP-b": ">=", "RP-c": ">=", "RP-d": "<=", "RP-e": ">=", "RP-f": ">="}

# --- §0: what the drafter computed while drafting, numbered as §0 numbers it ------------------
# The runs are named by their plan and arm: `pl_v1c_r1` is PLAN_PLACEMENT.md's v1c r1,
# `wh_v1c_r1` and `wh_v1d_r1` PLAN_WHOLE.md's, `im_v1c_r1` and `im_v1n_r1` PLAN_IMPASSE.md's.
DECLARED = {
    # 1. The escalations by cause: [all, impasse, conflict, reported error].
    "escalations": {
        "pl_v1c_r1": [98, 37, 18, 43],
        "pl_v1c_r2": [68, 32, 3, 33],
        "pl_v1c_r3": [87, 28, 6, 53],
        "wh_v1c_r1": [88, 26, 4, 58],
        "wh_v1c_r2": [72, 35, 10, 27],
        "wh_v1c_r3": [84, 39, 4, 41],
        "im_v1c_r1": [51, 17, 2, 32],
        "im_v1c_r2": [59, 29, 3, 27],
        "im_v1c_r3": [73, 38, 4, 31],
        "im_v1n_r1": [53, 17, 2, 34],
        "im_v1n_r2": [44, 19, 0, 25],
        "im_v1n_r3": [45, 18, 2, 25],
        "wh_v1d_r1": [48, 17, 4, 27],
        "wh_v1d_r2": [58, 14, 7, 37],
        "wh_v1d_r3": [55, 17, 2, 36],
    },
    # 2. At the reported errors: [reported errors, the rule that decided holds the
    #    governing region, crosses it, lies inside it, stood alone among the undefeated].
    "decided_rule": {
        "pl_v1c_r1": [43, 6, 33, 4, 36],
        "pl_v1c_r2": [33, 4, 28, 1, 31],
        "pl_v1c_r3": [53, 9, 36, 8, 44],
        "wh_v1c_r1": [58, 14, 21, 23, 41],
        "wh_v1c_r2": [27, 1, 26, 0, 24],
        "wh_v1c_r3": [41, 2, 39, 0, 37],
        "im_v1c_r1": [32, 8, 22, 2, 29],
        "im_v1c_r2": [27, 1, 24, 2, 25],
        "im_v1c_r3": [31, 2, 28, 1, 29],
        "im_v1n_r1": [34, 6, 27, 1, 29],
        "im_v1n_r2": [25, 5, 20, 0, 23],
        "im_v1n_r3": [25, 9, 16, 0, 24],
        "wh_v1d_r1": [27, 5, 22, 0, 24],
        "wh_v1d_r2": [37, 13, 24, 0, 33],
        "wh_v1d_r3": [36, 14, 22, 0, 34],
    },
    # 3. The first calls at the reported errors: [right queue, came back with a
    #    payload, whole, right-queue drafts naming a valid rule, whole where the rule
    #    crosses the region, right-queue drafts there].
    "first_calls": {
        "pl_v1c_r1": [39, 43, 18, 39, 12, 30],
        "pl_v1c_r2": [31, 33, 9, 31, 8, 26],
        "pl_v1c_r3": [52, 53, 22, 52, 12, 35],
        "wh_v1c_r1": [57, 58, 35, 57, 4, 21],
        "wh_v1c_r2": [26, 27, 7, 26, 6, 25],
        "wh_v1c_r3": [40, 41, 23, 40, 21, 38],
        "im_v1c_r1": [31, 32, 14, 31, 10, 22],
        "im_v1c_r2": [26, 27, 7, 26, 6, 23],
        "im_v1c_r3": [30, 31, 5, 30, 4, 27],
        "im_v1n_r1": [32, 34, 11, 32, 6, 25],
        "im_v1n_r2": [25, 25, 9, 25, 7, 20],
        "im_v1n_r3": [25, 25, 9, 25, 4, 16],
        "wh_v1d_r1": [26, 27, 13, 26, 10, 21],
        "wh_v1d_r2": [35, 37, 20, 35, 11, 22],
        "wh_v1d_r3": [33, 36, 16, 33, 6, 19],
    },
    # 4. The right-queue drafts against the rule that decided: [drafts, inside it,
    #    crossing it, holding it, equal to it].
    "drafts_vs_rule": {
        "pl_v1c_r1": [39, 14, 22, 2, 1],
        "pl_v1c_r2": [31, 12, 18, 0, 1],
        "pl_v1c_r3": [52, 21, 24, 6, 1],
        "wh_v1c_r1": [57, 23, 13, 20, 1],
        "wh_v1c_r2": [26, 10, 16, 0, 0],
        "wh_v1c_r3": [40, 13, 27, 0, 0],
        "im_v1c_r1": [31, 16, 14, 0, 1],
        "im_v1c_r2": [26, 11, 13, 1, 1],
        "im_v1c_r3": [30, 12, 17, 0, 1],
        "im_v1n_r1": [32, 17, 14, 0, 1],
        "im_v1n_r2": [25, 15, 10, 0, 0],
        "im_v1n_r3": [25, 19, 6, 0, 0],
        "wh_v1d_r1": [26, 12, 14, 0, 0],
        "wh_v1d_r2": [35, 20, 15, 0, 0],
        "wh_v1d_r3": [33, 25, 8, 0, 0],
    },
    # 5. The births at the reported errors: [births, right just after birth, lost to
    #    a nested rule, of which the rule that decided, wrong queue, a conflict, an
    #    edge, reported points, kept at the end].
    "births": {
        "pl_v1c_r1": [35, 29, 3, 2, 0, 1, 2, 43, 42],
        "pl_v1c_r2": [27, 25, 1, 0, 1, 0, 0, 32, 29],
        "pl_v1c_r3": [44, 36, 6, 5, 0, 0, 2, 53, 50],
        "wh_v1c_r1": [52, 33, 18, 18, 1, 0, 0, 58, 37],
        "wh_v1c_r2": [24, 21, 0, 0, 1, 2, 0, 27, 25],
        "wh_v1c_r3": [32, 24, 6, 0, 1, 1, 0, 41, 28],
        "im_v1c_r1": [31, 30, 0, 0, 1, 0, 0, 32, 32],
        "im_v1c_r2": [26, 23, 2, 1, 1, 0, 0, 27, 25],
        "im_v1c_r3": [27, 24, 1, 0, 1, 1, 0, 31, 29],
        "im_v1n_r1": [32, 28, 1, 0, 2, 0, 1, 34, 31],
        "im_v1n_r2": [20, 20, 0, 0, 0, 0, 0, 25, 23],
        "im_v1n_r3": [22, 22, 0, 0, 0, 0, 0, 25, 25],
        "wh_v1d_r1": [22, 20, 0, 0, 0, 1, 1, 27, 25],
        "wh_v1d_r2": [28, 26, 0, 0, 0, 1, 1, 37, 37],
        "wh_v1d_r3": [25, 25, 0, 0, 0, 0, 0, 36, 33],
    },
    # 6. Where each final base lost its points: [lost, under rules whose tickets met
    #    a reported error, met other causes only, no ticket escalated].
    "lost": {
        "pl_v1c_r1": [4375, 4205, 170, 0],
        "pl_v1c_r2": [4260, 2140, 0, 2120],
        "pl_v1c_r3": [6580, 6560, 20, 0],
        "wh_v1c_r1": [10860, 10840, 0, 20],
        "wh_v1c_r2": [11288, 9168, 0, 2120],
        "wh_v1c_r3": [10450, 10345, 105, 0],
        "im_v1c_r1": [1930, 1910, 0, 20],
        "im_v1c_r2": [5645, 3360, 175, 2110],
        "im_v1c_r3": [24179, 24169, 0, 10],
        "im_v1n_r1": [8160, 7980, 160, 20],
        "im_v1n_r2": [7320, 1600, 3600, 2120],
        "im_v1n_r3": [5920, 5900, 0, 20],
        "wh_v1d_r1": [5720, 5700, 0, 20],
        "wh_v1d_r2": [2640, 520, 2100, 20],
        "wh_v1d_r3": [6960, 5680, 1260, 20],
    },
    #    Births right just after birth by the draft's relation to the rule that
    #    decided, pooled over v1c's nine runs and v1n's three: [right, births].
    "births_by_relation": {
        "v1c": {"crossing": [119, 139], "equal": [7, 7], "holding": [0, 26], "inside": [119, 119], "left_out": [0, 7]},
        "v1n": {"crossing": [23, 25], "equal": [1, 1], "inside": [46, 46], "left_out": [0, 2]},
    },
    # 7. The rarest queue: every escalation at its tickets, [case, governing rule,
    #    cause, queue decided, class, verdict]; oncall(B) and space(B).
    "oncall": {
        "pl_v1c_r1": {
            "escalations": [
                [257, "H05", "ERROR", "T2_TECHNICAL", "whole", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "nacida"],
            ],
            "recall": "8/15", "space": "743/768"},
        "pl_v1c_r2": {
            "escalations": [
                [954, "H04", "ERROR", "ACCOUNT_MANAGER", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "sin_situar"],
            ],
            "recall": "128/315", "space": "2169/2240"},
        "pl_v1c_r3": {
            "escalations": [
                [710, "H05", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "rechazada"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "other", "sin_situar"],
            ],
            "recall": "1/15", "space": "913/960"},
        "wh_v1c_r1": {
            "escalations": [
                [257, "H05", "ERROR", "T2_TECHNICAL", "cut_by_one", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "whole", "nacida"],
            ],
            "recall": "11/15", "space": "2059/2240"},
        "wh_v1c_r2": {
            "escalations": [
                [954, "H04", "ERROR", "ACCOUNT_MANAGER", "whole", "nacida"],
            ],
            "recall": "2/3", "space": "15389/16800"},
        "wh_v1c_r3": {
            "escalations": [
                [710, "H05", "ERROR", "T3_ENGINEERING", "whole", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "whole", "nacida"],
            ],
            "recall": "1", "space": "2479/2688"},
        "im_v1c_r1": {
            "escalations": [
                [257, "H05", "ERROR", "T2_TECHNICAL", "whole", "nacida"],
                [954, "H04", "CONFLICT", None, "cut_by_one", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "nacida"],
            ],
            "recall": "19/21", "space": "13247/13440"},
        "im_v1c_r2": {
            "escalations": [
                [954, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "sin_situar"],
            ],
            "recall": "32/63", "space": "25751/26880"},
        "im_v1c_r3": {
            "escalations": [
                [710, "H05", "ERROR", "T3_ENGINEERING", "other", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "other", "nacida"],
            ],
            "recall": "116/315", "space": "110221/134400"},
        "im_v1n_r1": {
            "escalations": [
                [257, "H05", "ERROR", "T2_TECHNICAL", "cut_by_one", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "nacida"],
            ],
            "recall": "1/3", "space": "263/280"},
        "im_v1n_r2": {
            "escalations": [
                [954, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "sin_situar"],
            ],
            "recall": "32/63", "space": "1059/1120"},
        "im_v1n_r3": {
            "escalations": [
                [710, "H05", "ERROR", "T3_ENGINEERING", "whole", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "whole", "sin_situar"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "other", "nacida"],
            ],
            "recall": "208/315", "space": "803/840"},
        "wh_v1d_r1": {
            "escalations": [
                [257, "H05", "ERROR", "T2_TECHNICAL", "whole", "sin_situar"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T2_TECHNICAL", "cut_by_one", "sin_situar"],
            ],
            "recall": "2/15", "space": "3217/3360"},
        "wh_v1d_r2": {
            "escalations": [
                [710, "H05", "CONFLICT", None, "cut_by_one", "sin_situar"],
                [954, "H04", "ERROR", "ACCOUNT_MANAGER", "whole", "nacida"],
            ],
            "recall": "2/3", "space": "549/560"},
        "wh_v1d_r3": {
            "escalations": [
                [710, "H05", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1432, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
                [1951, "H04", "ERROR", "T3_ENGINEERING", "cut_by_one", "nacida"],
            ],
            "recall": "1/3", "space": "531/560"},
    },
    # 8. The schedule.
    "schedule": [["v1r", 1], ["v1c", 1], ["v1r", 2], ["v1c", 2], ["v1r", 3], ["v1c", 3]],
}


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the
    messages and the pin: `PLAN_REASONED_LOOP.md`'s one reasoning setting and
    one budget, as `PLAN_PLACEMENT.md` sends them."""
    return pl_plan.settings()


def schedule() -> list[tuple[str, int]]:
    """§2.3: the six runs in order. `ORDER_SEED` draws which arm runs first;
    then the arms alternate, one run of each in every repetition."""
    first = random.Random(f"PLAN_REPORTED/order/{ORDER_SEED}").choice(ARMS)
    second = ARMS[1 - ARMS.index(first)]
    return [(arm, rep) for rep in range(1, REPS + 1) for arm in (first, second)]


# --- the draws (§5.3): PLAN_CHANNEL.md's, called -----------------------------------------------

STREAMS = pl_plan.STREAMS          # ("r1", "r2", "r3", "smoke")
draw_seed = pl_plan.draw_seed
draws = pl_plan.draws
draws_digest = pl_plan.draws_digest
reportable = pl_plan.reportable


def _arm(arm: str) -> None:
    if arm not in ARMS:
        raise ValueError(f"no arm {arm!r}: {ARMS}")


def stream(arm: str, rep: int | None) -> str:
    """The stream a run reads: `r<rep>` for run `rep` of either arm, the smoke
    run's when `rep` is None."""
    _arm(arm)
    return "smoke" if rep is None else f"r{rep}"


def channel_of(arm: str, rep: int | None) -> dict:
    """What a record says of its channel (rule C): the coverage, and the draws'
    seed string and digest."""
    name = stream(arm, rep)
    return {"channel_coverage": str(COVERAGE), "draws_seed": draw_seed(name),
            "draws_sha16": draws_digest(name), "draws_n": N}


# --- the labels the trigger reads (rule B) ----------------------------------------------------

def labels_path() -> Path:
    return pl_plan.labels_path()


def labels() -> list[tuple[str, str]]:
    """`(truth, truth_rule)` for every corpus case, off `PLAN_REUSE.md`'s first
    Stage B record, as `PLAN_CHANNEL.md`'s trigger reads them."""
    return pl_plan.labels()


# --- §8 to §10: the records ----------------------------------------------------------------------
# Functions, not constants, so that every path follows `OUT` wherever it points:
# the tests point it at a temporary directory and must never land in
# `results_reported/`.

def _check(arm: str, rep: int) -> None:
    _arm(arm)
    if rep not in range(1, REPS + 1):
        raise ValueError(f"no run {rep!r}: 1 to {REPS}")


def sample_path() -> Path:
    return OUT / "sample.json"


def score_path() -> Path:
    return OUT / "score.json"


def smoke_path() -> Path:
    return OUT / "loop_smoke.json"


def run_path(arm: str, rep: int) -> Path:
    _check(arm, rep)
    return OUT / f"loop_{arm}_r{rep}.json"


def tag(arm: str | None, rep: int | None) -> str:
    """A run's name: `smoke`, or the arm and the repetition."""
    if arm is None:
        return "smoke"
    _check(arm, rep)
    return f"{arm}_r{rep}"


def partial_path(name: str) -> Path:
    """Where a run appends its answers as they arrive (§5.4). Ignored by git,
    and gone once its record is written."""
    return OUT / f"loop_{name}.partial.jsonl"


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
