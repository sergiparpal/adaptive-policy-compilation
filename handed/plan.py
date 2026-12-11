"""
The gate, the constants, the seed, the draws and the declared figures of
`PLAN_HANDED.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_HANDED.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. An amendment carries its own
line and raises the minimum. The counting is `reuse/plan.py`'s, called with this
plan's path and minimum rather than copied (§11 of the plan).

Every module of this package that writes a record calls `refuse_unsigned` before
it measures, builds or writes anything, and `handed/run.py` and `handed/ask.py`
call it before they construct a client. No flag skips it. **The free stages get
the gate too**: what it protects is the order of events, not money (§11).

THE CLIENT IS `PLAN_PLACEMENT.md`'S, IMPORTED AND NOT RETYPED, PIN INCLUDED (§2.6,
§5.4): the model, temperature 0, reasoning `{"effort": "high"}`, 16,000 tokens,
the retries, the waits a call refused for the rate is waited out through, and
DeepInfra's fp8 endpoint with no fallback. The at-once asks send the same request
with one change, `PLAN_CORRECTIONS.md`'s at-once budget (§2.4, §5.5).

THE ARMS (§0, §5.2). All three run `PLAN_PLACEMENT.md`'s v1c under level 2's
system prompt, from the seed: `c` sends v2b's paragraph at every first call; `d`
sends `PLAN_REPORTED.md`'s v1r notice at a reported error; `l` sends
`PLAN_CORRECTIONS.md`'s report, with the ticket's true queue, at a reported
error. "Level 2" is the manual's level 2, the prose, and nothing else here.

THE SEED (§2.1, §5.1) is `PLAN_FAMILY.md`'s deepseek compile at level 2, `k = 1`,
read off that plan's record by its identifier and held to its payload's digest.
Its rules keep the identifiers the install gives them, and carry `SEED_BORN_AT`
where a birth carries its case, so that no reading counts them as births.

THE DRAWS (§0) are `PLAN_CHANNEL.md`'s, called through `placement.plan` and so
through `channel.plan`: run `k` of every arm reads stream `r<k>`, and the smoke
runs read `smoke`. No new draw seed is drawn.

THE ORDER (§2.3). `ORDER_SEED`, the next prime after `PLAN_FAMILY.md`'s 173,
shuffles `ARMS` once, so the order of `ARMS` is pinned. Repetition 1's three runs
go first in that order, then repetition 2's, then repetition 3's.

THE LABELS are `PLAN_REUSE.md`'s first Stage B record's, as `PLAN_CHANNEL.md`'s
trigger reads them: handed in, never the oracle's. The trigger reads them, and in
arm `l` a reported ticket's own label reaches its first call (§0).

THE CONSTANTS are §2's and §11's and the lines are §0's, fixed before any figure
of the plan existed. `tests/test_handed.py` pins every one of them. **The lines
are fractions**, and every comparison with them is exact. Each row's side is in
`SIDES`.

`DECLARED` holds the figures §0 lists as computed while drafting, numbered as §0
numbers them. `HD-g1` and `HD-g2` recompute them and refuse if one departs;
Stage A recomputes them all and records whether each came back.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from pathlib import Path

from channel import plan as ch_plan
from corrections import plan as c_plan
from placement import plan as pl_plan
from reported import plan as r_plan
from reuse import plan as reuse_plan

PLAN = Path("PLAN_HANDED.md")
OUT = Path("results_handed")
MIN_SIGNATURES = 1                 # §0's line

# --- §5.4: the client, PLAN_PLACEMENT.md's, pin included -----------------------------------
MODEL = pl_plan.MODEL
PROMPT = pl_plan.PROMPT            # v1, the system prompt's base
TEMPERATURE = pl_plan.TEMPERATURE
REASONING = pl_plan.REASONING      # {"effort": "high"}, on every call
MAX_TOKENS = pl_plan.MAX_TOKENS    # 16,000, the loop's
MAX_RETRIES = pl_plan.MAX_RETRIES
CALL_RETRY_WAIT = pl_plan.CALL_RETRY_WAIT
RATE_LIMITED = pl_plan.RATE_LIMITED
RATE_LIMIT_WAIT = pl_plan.RATE_LIMIT_WAIT
PROVIDER = pl_plan.PROVIDER        # {"order": ["deepinfra/fp8"], "allow_fallbacks": False}
PROVIDER_NAME = pl_plan.PROVIDER_NAME

# --- §5.2: the texts --------------------------------------------------------------------------
LEVEL = 2                          # the manual's level 2: the prose
SYSTEM_PROMPT_SHA16 = "76b6371c31309643"     # manual.prompts.loop_system_prompt(2)
COMPILE_PROMPT_SHA16 = "239493973ef5ae02"    # manual.prompts.compile_system_prompt(2)
COMPILE_USER_SHA16 = "4d6d61e0ddb7f96f"      # manual.prompts.COMPILE_USER
LEVEL3_SYSTEM_PROMPT_SHA16 = pl_plan.SYSTEM_PROMPT_SHA16   # v1c's and v1r's, which level 2's replaces
LEVEL1_SYSTEM_PROMPT_SHA16 = c_plan.SYSTEM_PROMPT_SHA16    # arm L's, which level 2's replaces
BLIND_BASE_SHA16 = r_plan.BLIND_BASE_SHA16                 # v2b's paragraph
REVIEW_PARAGRAPH_SHA16 = r_plan.REVIEW_PARAGRAPH_SHA16     # d's notice, its three parts
QUEUE_LINE_SHA16 = r_plan.QUEUE_LINE_SHA16
RULE_LINES_SHA16 = r_plan.RULE_LINES_SHA16
REPORT_SHA16 = c_plan.REPORT_SHA16                         # l's report
AT_ONCE_HEADER_SHA16 = c_plan.AT_ONCE_HEADER_SHA16         # A_l's header

# --- §0, §5: the arms and the causes ------------------------------------------------------------
IMPASSE, CONFLICT, ERROR = ch_plan.IMPASSE, ch_plan.CONFLICT, ch_plan.ERROR
CAUSES = pl_plan.CAUSES
ARMS = ("c", "d", "l")             # told nothing, the decision, the label; ORDER_SEED shuffles it
BLIND, DECIDED, LABELLED = ARMS
COVERAGE = pl_plan.COVERAGE        # 1/2, PLAN_CHANNEL.md's channel arm's

# --- §2.7, §1: the runs --------------------------------------------------------------------------
REPS = 3
N = pl_plan.N                      # 2,000
SEED = pl_plan.SEED                # 17
SMOKE_N = 33                       # §6: the smoke stream reports case 32, the gap's first arrival
MAX_ESCALATIONS = 400              # §1's cap
MAX_CONSECUTIVE_FAILURES = 5       # an outage, not answers

# --- §2.3: the order ------------------------------------------------------------------------------
ORDER_SEED = 179

# --- §2.1, §5.1: the seed ------------------------------------------------------------------------
SEED_SOURCE = Path("results_family/ask_compile.json")
SEED_ID = "deepseek/C2:1"          # PLAN_FAMILY.md's deepseek compile at level 2, k = 1
SEED_MODEL, SEED_LEVEL, SEED_K = "deepseek", 2, 1
SEED_SHA256 = "3a7d84e351c92739320ae0a978f983a2efb1608cb25e27cf7901189acb976a7f"
SEED_RULES = 26
SEED_EDGES = 151
SEED_BORN_AT = -1                  # where a birth carries its case; no case is negative

# --- §0: the gap ----------------------------------------------------------------------------------
SPACE_POINTS = 134_400
GAP_POINTS = 960
KEPT_POINTS = SPACE_POINTS - GAP_POINTS      # 133,440
GAP_RULE = "H14"
GAP_QUEUE = "ACCOUNT_MANAGER"

# --- §2.4, §5.5: the at-once asks ---------------------------------------------------------------
AT_ONCE_MAX_TOKENS = c_plan.AT_ONCE_MAX_TOKENS   # 32,000, PLAN_CORRECTIONS.md's
MAX_REASKS = c_plan.MAX_REASKS     # an ask with no valid base is asked again, at most twice
PRIOR_ASKS = 3                     # A_0(1) to A_0(3)
WORKERS = 1                        # harness/ask_pool.py, one ask at a time
SESSIONS = ("smoke", "at_once")    # the smoke run's A_0; the six after the ninth run

# --- §0: the lines --------------------------------------------------------------------------------
HD_A_LINE = Fraction(1, 2)         # holds at >= : median repair(B), l
HD_B_LINE = Fraction(1, 2)         # holds at >= : median repair(B), d
HD_C_LINE = Fraction(1, 2)         # holds at <  : median repair(B), c
HD_D_LINE = 5                      # holds at >= : runs, of the nine, whose harm(B) <= HD_D_HARM
HD_D_HARM = Fraction(SPACE_POINTS, 1000)     # a thousandth of the space, 134.4 points
HD_E_LINE = Fraction(0)            # holds at >= : median space(B), l, less median space(A_l)
HD_F_LINE = Fraction(1, 2)         # holds at <  : am_c

LINES = {"HD-a": HD_A_LINE, "HD-b": HD_B_LINE, "HD-c": HD_C_LINE, "HD-d": HD_D_LINE,
         "HD-e": HD_E_LINE, "HD-f": HD_F_LINE}
SIDES = {"HD-a": ">=", "HD-b": ">=", "HD-c": "<", "HD-d": ">=", "HD-e": ">=", "HD-f": "<"}

# --- §0: when a row has no value ------------------------------------------------------------------
MIN_RUNS = 2                       # an arm with fewer leaves the rows that read it without value
HD_D_MIN_RUNS = 7                  # complete runs HD-d needs
HD_E_MIN = 2                       # valid A_l answers HD-e needs
HD_F_MIN = 3                       # first-call drafts naming a queue at gap tickets HD-f needs

# --- §0: what the drafter computed while drafting, numbered as §0 numbers it ----------------------
# A compile is named by its record and its place there: PLAN_MANUAL.md's by its position,
# PLAN_FAMILY.md's by its model and k.
DECLARED = {
    # 1. Every valid compile at levels 2 and 3, by what it loses: [arrivals right, wrong,
    #    conflict, impasse]; reported under c r1, r2 and r3; and the points lost by region.
    "compiles": {
        "h14": {"level": 2, "space": 133440, "arrivals": [1984, 16, 0, 0], "reported": [5, 7, 10],
                "lost": {"H14": 960},
                "compiles": [["manual", "deepseek", 2], ["manual", "deepseek", 8],
                             ["manual", "deepseek", 18], ["family", "deepseek", 1],
                             ["family", "deepseek", 2], ["family", "deepseek", 4],
                             ["family", "hy3", 2], ["family", "hy3", 4]]},
        "h14_h23": {"level": 2, "space": 133420, "arrivals": [1983, 17, 0, 0],
                    "reported": [5, 8, 11], "lost": {"H14": 960, "H23": 20},
                    "compiles": [["manual", "deepseek", 15], ["family", "deepseek", 3]]},
        "h14_defaults": {"level": 2, "space": 128800, "arrivals": [1732, 10, 0, 258],
                         "reported": [3, 3, 7], "lost": {"H14": 960, "H28": 1770, "H29": 2870},
                         "compiles": [["manual", "deepseek", 5], ["family", "deepseek", 5],
                                      ["family", "hy3", 1], ["family", "hy3", 3],
                                      ["family", "hy3", 5]]},
        "none": {"level": 3, "space": 134400, "arrivals": [2000, 0, 0, 0], "reported": [0, 0, 0],
                 "lost": {},
                 "compiles": [["manual", "deepseek", 3], ["manual", "deepseek", 6],
                              ["manual", "deepseek", 9], ["manual", "deepseek", 12],
                              ["manual", "deepseek", 19]]
                             + [["family", m, k] for m in ("deepseek", "hy3") for k in range(1, 6)]},
    },
    #    The compiles the validator refused one rule of.
    "refused_one_rule": [["manual", "deepseek", 15], ["family", "deepseek", 3],
                         ["family", "hy3", 1], ["family", "hy3", 3], ["family", "hy3", 5]],
    #    Levels 0 and 1, read by the same script: level 1's valid compiles, [least, most]
    #    of the space decided right, of the arrivals wrong, and of those reported under
    #    any one of the three draws; and what no compile of either level leaves undecided.
    "level_1": {"compiles": 15, "space": [74580, 87760], "wrong": [790, 1359],
                "reported": [391, 694]},
    "levels_0_1_undecided_arrivals": 0,
    # 2. The seed.
    "seed": {
        "id": SEED_ID, "asked_at": "2026-12-10T18:31:35Z", "served_by": "DeepInfra",
        "reasoning_tokens": 0, "payload_sha256_16": SEED_SHA256[:16],
        "rules_in_answer": 26, "rules": 26, "edges": 151, "edges_ok": 151,
        "space": 133440, "gap": 960, "gap_in_H14": 960,
        "gap_by_prior": {"8": 480, "9": 480},
        "gap_by_product": {"api": 240, "integrations": 240, "mobile": 240, "dashboard": 240},
        "gap_keyword": 0,
        "account_manager_rules": [
            [["product", "eq", "billing"], ["customer_tier", "eq", "enterprise"]],
            [["customer_tier", "eq", "enterprise"], ["prior_tickets_30d", "gte", 5]],
            [["customer_tier", "eq", "business"], ["prior_tickets_30d", "gte", 10]]],
        "arrivals": [1984, 16, 0, 0],
        #  [case, prior tickets, product, severity, the rule that decided it]
        "wrong": [[32, 8, "mobile", 2, "R0017"], [96, 9, "api", 4, "R0016"],
                  [288, 9, "dashboard", 4, "R0024"], [290, 9, "api", 4, "R0016"],
                  [307, 9, "dashboard", 2, "R0017"], [487, 8, "api", 3, "R0016"],
                  [882, 9, "api", 3, "R0016"], [889, 8, "dashboard", 4, "R0024"],
                  [903, 9, "mobile", 3, "R0024"], [1220, 9, "dashboard", 4, "R0024"],
                  [1290, 9, "api", 4, "R0016"], [1710, 9, "integrations", 3, "R0016"],
                  [1798, 9, "mobile", 4, "R0024"], [1812, 9, "dashboard", 2, "R0017"],
                  [1827, 8, "integrations", 4, "R0016"], [1955, 8, "dashboard", 3, "R0024"]],
        "wrong_tier": "business", "wrong_truth": "ACCOUNT_MANAGER",
        "deciding_rules": {"R0016": [["product", "in", ["api", "integrations"]]],
                           "R0017": [["product", "in", ["mobile", "dashboard"]],
                                     ["severity", "lte", 2]],
                           "R0024": [["customer_tier", "eq", "business"]]},
        "reported": {"r1": [307, 487, 1220, 1812, 1955],
                     "r2": [288, 290, 307, 882, 889, 1798, 1955],
                     "r3": [32, 290, 307, 882, 903, 1220, 1290, 1710, 1827, 1955],
                     "smoke": [32, 288, 290, 307, 487, 889, 1290, 1710, 1812, 1955]},
        "first_reported": {"r1": 307, "r2": 288, "r3": 32},
        "smoke_reported_in_its_cases": [32],
        #  The transcriber from the seed: the arrivals it routes right as they come.
        "transcriber_online": {"r1": 1996, "r2": 1998, "r3": 2000},
    },
    # 3. PLAN_QUEUE_ALONE.md's answers at level 2 at H14's tickets: the answers naming
    #    ACCOUNT_MANAGER in pass 1 and pass 2, by arm, at 8 or 9 prior tickets and at
    #    ten or more; and the tickets of each.
    "queue_alone": {"tickets": {"8_9": 9, "10_up": 6},
                    "t": {"8_9": [3, 4], "10_up": [2, 2]},
                    "i": {"8_9": [0, 0], "10_up": [2, 2]},
                    "q": {"8_9": [3, 2], "10_up": [3, 3]}},
    # 4. What v1c's round lists against drafts of H14's region in the seed, and what a
    #    side costs, the sides installed in the list's order. Each flip: [refusals for a
    #    cycle, repair, harm], the repair in points of the gap and the harm in points of K.
    "lists": {
        "business_8": {
            "conditions": [["customer_tier", "eq", "business"], ["prior_tickets_30d", "gte", 8]],
            "points": 20800, "overlapped": 15, "listed": 13,
            "left_out": {"R0024": "containing", "R0026": "containing"},
            "below": ["R0001", "R0002", "R0005", "R0006", "R0007", "R0008", "R0010", "R0011",
                      "R0012"],
            "above": ["R0015", "R0016", "R0017", "R0019"],
            "policy_names_neither": ["R0008", "R0012"],
            "space": 134400, "repair": 960,
            "flips": {"R0001": [1, 960, 640], "R0002": [1, 960, 0], "R0005": [1, 960, 0],
                      "R0006": [1, 960, 0], "R0007": [1, 960, 0], "R0008": [1, 960, 0],
                      "R0010": [1, 960, 0], "R0011": [1, 960, 0], "R0012": [1, 960, 0],
                      "R0015": [0, 800, 0], "R0016": [1, 640, 0], "R0017": [0, 800, 0],
                      "R0019": [1, 920, 0]}},
        "business_9": {
            "conditions": [["customer_tier", "eq", "business"], ["prior_tickets_30d", "gte", 9]],
            "points": 19200, "overlapped": 15, "listed": 13,
            "left_out": {"R0024": "containing", "R0026": "containing"},
            "below": ["R0001", "R0002", "R0005", "R0006", "R0007", "R0008", "R0010", "R0011",
                      "R0012"],
            "above": ["R0015", "R0016", "R0017", "R0019"],
            "policy_names_neither": ["R0008", "R0012"],
            "space": 133920, "repair": 480,
            "flips": {"R0001": [1, 480, 320], "R0002": [1, 480, 0], "R0005": [1, 480, 0],
                      "R0006": [1, 480, 0], "R0007": [1, 480, 0], "R0008": [1, 480, 0],
                      "R0010": [1, 480, 0], "R0011": [1, 480, 0], "R0012": [1, 480, 0],
                      "R0015": [0, 400, 0], "R0016": [1, 320, 0], "R0017": [0, 400, 0],
                      "R0019": [1, 460, 0]}},
        "api_integrations_8": {
            "conditions": [["product", "in", ["api", "integrations"]],
                           ["customer_tier", "eq", "business"], ["prior_tickets_30d", "gte", 8]],
            "points": 8320, "overlapped": 11, "listed": 8,
            "left_out": {"R0016": "containing", "R0024": "containing", "R0026": "containing"},
            "below": ["R0001", "R0002", "R0005", "R0006", "R0007", "R0008"],
            "above": ["R0015", "R0019"],
            "policy_names_neither": ["R0008"],
            "space": 133920, "repair": 480,
            "flips": {"R0001": [4, 480, 3120], "R0002": [4, 480, 1040], "R0005": [2, 480, 520],
                      "R0006": [1, 480, 260], "R0007": [1, 480, 0], "R0008": [0, 480, 0],
                      "R0015": [0, 320, 0], "R0019": [1, 480, 0]}},
        "mobile_dashboard_severe_8": {
            "conditions": [["product", "in", ["mobile", "dashboard"]], ["severity", "lte", 2],
                           ["customer_tier", "eq", "business"], ["prior_tickets_30d", "gte", 8]],
            "points": 4160, "overlapped": 9, "listed": 6,
            "left_out": {"R0017": "containing", "R0024": "containing", "R0026": "containing"},
            "below": ["R0001", "R0002", "R0005", "R0006", "R0008"],
            "above": ["R0019"],
            "policy_names_neither": ["R0008"],
            "space": 133600, "repair": 160,
            "flips": {"R0001": [3, 160, 1040], "R0002": [3, 160, 1040], "R0005": [1, 160, 520],
                      "R0006": [1, 160, 520], "R0008": [0, 160, 0], "R0019": [1, 160, 0]}},
    },
    # 5. PLAN_PLACEMENT.md's three v1c runs: [escalations, calls]. Their costs and hours
    #    are FINDINGS_PLACEMENT.md's, quoted and not recomputed.
    "placement_v1c": {"r1": [98, 186], "r2": [68, 126], "r3": [87, 167]},
    # The schedule, §2.3.
    "schedule": [["d", 1], ["c", 1], ["l", 1], ["d", 2], ["c", 2], ["l", 2],
                 ["d", 3], ["c", 3], ["l", 3]],
}


def settings() -> dict:
    """What every loop request carries beyond the model, the temperature, the
    messages and the pin: `PLAN_PLACEMENT.md`'s one reasoning setting and one
    budget."""
    return pl_plan.settings()


def at_once_settings() -> dict:
    """The at-once asks' request: the loop's, with `PLAN_CORRECTIONS.md`'s
    at-once budget (§2.4)."""
    return {**settings(), "max_tokens": AT_ONCE_MAX_TOKENS}


def arm_order() -> list[str]:
    """§2.3: the three arms in the order `ORDER_SEED` shuffles them once."""
    order = list(ARMS)
    random.Random(f"PLAN_HANDED/order/{ORDER_SEED}").shuffle(order)
    return order


def schedule() -> list[tuple[str, int]]:
    """§2.3: the nine runs in order, repetition by repetition, each repetition's
    three runs in `arm_order()`."""
    order = arm_order()
    return [(arm, rep) for rep in range(1, REPS + 1) for arm in order]


SMOKE_ARMS = tuple(arm_order())    # §9: the three smoke runs, in the runs' order


# --- the draws: PLAN_CHANNEL.md's, called ----------------------------------------------------

STREAMS = pl_plan.STREAMS          # ("r1", "r2", "r3", "smoke")
draw_seed = pl_plan.draw_seed
draws = pl_plan.draws
draws_digest = pl_plan.draws_digest
reportable = pl_plan.reportable


def _arm(arm: str) -> None:
    if arm not in ARMS:
        raise ValueError(f"no arm {arm!r}: {ARMS}")


def stream(arm: str, rep: int | None) -> str:
    """The stream a run reads: `r<rep>` for run `rep` of every arm, the smoke
    runs' when `rep` is None."""
    _arm(arm)
    return "smoke" if rep is None else f"r{rep}"


def channel_of(arm: str, rep: int | None) -> dict:
    """What a record says of its channel: the coverage, and the draws' seed
    string and digest."""
    name = stream(arm, rep)
    return {"channel_coverage": str(COVERAGE), "draws_seed": draw_seed(name),
            "draws_sha16": draws_digest(name), "draws_n": N}


# --- the labels the trigger reads ----------------------------------------------------------

def labels_path() -> Path:
    return pl_plan.labels_path()


def labels() -> list[tuple[str, str]]:
    """`(truth, truth_rule)` for every corpus case, off `PLAN_REUSE.md`'s first
    Stage B record, as `PLAN_CHANNEL.md`'s trigger reads them."""
    return pl_plan.labels()


# --- §8 to §10: the records ------------------------------------------------------------------
# Functions, not constants, so that every path follows `OUT` wherever it points:
# the tests point it at a temporary directory and must never land in
# `results_handed/`.

def _check(arm: str, rep: int) -> None:
    _arm(arm)
    if rep not in range(1, REPS + 1):
        raise ValueError(f"no run {rep!r}: 1 to {REPS}")


def sample_path() -> Path:
    return OUT / "sample.json"


def score_path() -> Path:
    return OUT / "score.json"


def smoke_path(arm: str) -> Path:
    _arm(arm)
    return OUT / f"loop_smoke_{arm}.json"


def run_path(arm: str, rep: int) -> Path:
    _check(arm, rep)
    return OUT / f"loop_{arm}_r{rep}.json"


def tag(arm: str, rep: int | None) -> str:
    """A run's name: `smoke_<arm>`, or the arm and the repetition."""
    if rep is None:
        _arm(arm)
        return f"smoke_{arm}"
    _check(arm, rep)
    return f"{arm}_r{rep}"


def partial_path(name: str) -> Path:
    """Where a run appends its answers as they arrive (§5.4). Ignored by git,
    and gone once its record is written."""
    return OUT / f"loop_{name}.partial.jsonl"


def _session(session: str) -> None:
    if session not in SESSIONS:
        raise ValueError(f"no session {session!r}: {SESSIONS}")


def ask_path(session: str) -> Path:
    _session(session)
    return OUT / f"ask_{session}.json"


def ask_partial_path(session: str) -> Path:
    _session(session)
    return OUT / f"ask_{session}.partial.jsonl"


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
