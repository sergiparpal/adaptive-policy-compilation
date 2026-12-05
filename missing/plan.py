"""
The gate, the constants, the draws and the declared figures of `PLAN_MISSING.md`,
in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_MISSING.md` that starts `**Signed by Sergi:` must be filled in, and there
must be at least `MIN_SIGNATURES`: one today, §0's. An amendment carries its own
line and raises the minimum. The counting is `reuse/plan.py`'s, called with this
plan's path and minimum rather than copied (§11 of the plan).

Every module of this package that writes a record calls `refuse_unsigned` before
it measures, builds or writes anything, and `missing/run.py` calls it before it
constructs a client. No flag skips it. **The free stages get the gate too**: what
it protects is the order of events, not money. A record of this plan written
before the signature would be a figure that existed before its band (§11).

THE CLIENT IS `PLAN_IMPASSE.md`'S, AND SO `PLAN_PLACEMENT.md`'S, IMPORTED AND NOT
RETYPED, PIN INCLUDED (§2.6, §2.7, §11): the model, temperature 0, reasoning
`{"effort": "high"}`, 16,000 tokens, the retries, the waits a call refused for the
rate is waited out through, and DeepInfra's fp8 endpoint with no fallback.
`PROVIDER_NAME` is what a response's `provider` field is expected to say, and the
smoke run holds it to what it says.

THE ARMS (§0, §5). Both run `PLAN_PLACEMENT.md`'s v1c under `PLAN_CHANNEL.md`'s
channel arm at coverage 1/2. An arm is named by its protocol: `v1n`,
`PLAN_IMPASSE.md`'s arm, v1c with `PLAN_CAUSE.md`'s arm `i`'s paragraph at the
first call of an escalation whose cause is an IMPASSE, called and not changed; and
`v1m`, v1n with `PLAN_DEFAULT.md`'s arm `n`'s paragraph in place of arm `i`'s
there (`missing/protocol.py`).

THE DRAWS (§5.3) are `PLAN_CHANNEL.md`'s, called through `impasse.plan` and so
through `placement.plan` and `channel.plan`: run `k` of both arms reads stream
`r<k>`, and the smoke run reads `smoke`. No new draw seed is drawn, so run `k` of
either arm is set beside `PLAN_IMPASSE.md`'s runs `k` under the same draws, case
for case.

THE SEED (§11) was fixed by rule before any draw was computed: the next prime
after `PLAN_DEFAULT.md`'s 157, the largest seed under 2,000 the tree assigns.
`ORDER_SEED` draws one thing, which arm runs first, from `ARMS`, so the order of
`ARMS` is pinned.

THE DEFAULTS (§0) are the four listed rules whose regions hold four or more rules
of another queue: `cause/narrow.py`'s group *many*, over all 29 rules.
`DEFAULTS` transcribes them; `CROSSING` the three whose regions cross a rule of
another queue, `D×`; and `CATCH_ALL` the one that crosses none. `MS-g2` holds the
three to that module's `held` and `group` and to the text's regions.

THE LABELS THE TRIGGER READS are `PLAN_REUSE.md`'s first Stage B record's, as
every channel loop's trigger reads them (rule B): handed in, never the oracle's.

THE CONSTANTS are §11's and the lines are §0's, fixed before any figure of the
plan existed. `tests/test_missing.py` pins every one of them, so that moving one
after a figure exists is visible in a diff. **The lines are fractions**, and
every comparison with them is exact. Each row's side is in `SIDES`: `MS-a`,
`MS-c` and `MS-f` hold at or above their lines, `MS-d` and `MS-e` at or below,
and `MS-b` strictly below.

`DECLARED` holds the figures §0 lists as computed while drafting, numbered as §0
numbers them. Where §0 gives a share to four places, `DECLARED` holds the exact
fraction it rounds from. `MS-g2` and `MS-g3` recompute them and refuse if one
departs; Stage A recomputes all nine and records whether each came back.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from pathlib import Path

from impasse import plan as im_plan
from reuse import plan as reuse_plan

PLAN = Path("PLAN_MISSING.md")
OUT = Path("results_missing")
MIN_SIGNATURES = 1                 # §0's line

# --- §11: the client, PLAN_IMPASSE.md's and so PLAN_PLACEMENT.md's, pin included --------
MODEL = im_plan.MODEL
PROMPT = im_plan.PROMPT            # v1, the system prompt's base
TEMPERATURE = im_plan.TEMPERATURE
REASONING = im_plan.REASONING      # {"effort": "high"}, on every call
MAX_TOKENS = im_plan.MAX_TOKENS
MAX_RETRIES = im_plan.MAX_RETRIES
CALL_RETRY_WAIT = im_plan.CALL_RETRY_WAIT
RATE_LIMITED = im_plan.RATE_LIMITED
RATE_LIMIT_WAIT = im_plan.RATE_LIMIT_WAIT
PROVIDER = im_plan.PROVIDER        # {"order": ["deepinfra/fp8"], "allow_fallbacks": False}
PROVIDER_NAME = im_plan.PROVIDER_NAME

# --- §11: the protocol --------------------------------------------------------------------
PROTOCOLS = ("v1n", "v1m")
LEVEL = im_plan.LEVEL              # 3
SYSTEM_PROMPT_SHA16 = im_plan.SYSTEM_PROMPT_SHA16
NOTICE_BASE_SHA16 = im_plan.NOTICE_BASE_SHA16      # PLAN_CAUSE.md's arm i's paragraph
BLIND_BASE_SHA16 = im_plan.BLIND_BASE_SHA16        # v2b's, which both paragraphs open with
SENTENCE_BASE_SHA16 = "6348841de1884ded"           # PLAN_DEFAULT.md's arm n's paragraph, §5.2
SENTENCE_SHA16 = "7b92056cb794bf51"                # the sentence after the notice

# --- §11: the arms and the causes (§5) ------------------------------------------------------
IMPASSE, CONFLICT, ERROR = im_plan.IMPASSE, im_plan.CONFLICT, im_plan.ERROR
CAUSES = im_plan.CAUSES
ARMS = PROTOCOLS                   # an arm is named by its protocol; ORDER_SEED picks from it
COVERAGE = im_plan.COVERAGE        # 1/2, PLAN_CHANNEL.md's channel arm's

# --- §11: the runs ---------------------------------------------------------------------------
REPS = 3
N = im_plan.N                      # 2,000
SEED = im_plan.SEED                # 17
SMOKE_N = 30
SMOKE_ARM = "v1m"
MAX_ESCALATIONS = 400              # §1's cap
MAX_CONSECUTIVE_FAILURES = 5       # an outage, not answers (§5.4)

# --- §11: the seed -----------------------------------------------------------------------------
ORDER_SEED = 163

# --- §0: the defaults, cause/narrow.py's group "many" over the 29 rules -----------------------
DEFAULTS = ("H08", "H27", "H28", "H29")
CROSSING = ("H08", "H27", "H28")   # D×: the defaults whose regions cross a rule of another queue
CATCH_ALL = "H29"                  # the default that holds every rule of another queue

# --- §0: the lines ---------------------------------------------------------------------------
MS_A_LINE = Fraction(1, 5)         # holds at >= : whole_X, v1m pooled, less v1n's
MS_B_LINE = Fraction(1, 5)         # holds at <  : whole_29, v1m pooled, less v1n's
MS_C_LINE = Fraction(1, 100)       # holds at >= : median space(B), v1m, less v1n's
MS_D_LINE = Fraction(1, 40)        # holds at <= : median space(B), v1n, less v1m's
MS_E_LINE = Fraction(3, 4)         # holds at <= : median impasses(r), v1m, over v1n's
MS_F_LINE = Fraction(3, 4)         # holds at >= : born_D, v1m pooled
MS_A_MIN = 3                       # right-queue drafts at D×'s impasses each arm needs, pooled
MS_B_MIN = 3                       # right-queue drafts at the catch-all's impasses, the same
MS_F_MIN = 3                       # whole drafts at the defaults' impasses v1m needs, pooled

LINES = {"MS-a": MS_A_LINE, "MS-b": MS_B_LINE, "MS-c": MS_C_LINE, "MS-d": MS_D_LINE,
         "MS-e": MS_E_LINE, "MS-f": MS_F_LINE}
SIDES = {"MS-a": ">=", "MS-b": "<", "MS-c": ">=", "MS-d": "<=", "MS-e": "<=", "MS-f": ">="}
MINIMA = {"MS-a": MS_A_MIN, "MS-b": MS_B_MIN, "MS-f": MS_F_MIN}

# --- §0: what the drafter computed while drafting, numbered as §0 numbers it ------------------
# The runs are named by their plan and arm: `pl_` PLAN_PLACEMENT.md's, `wh_` PLAN_WHOLE.md's,
# `im_` PLAN_IMPASSE.md's and `rp_` PLAN_REPORTED.md's. Counts are integers; a share is
# `[held, of]`; a fraction §0 gives to four places is held exactly, as a string.
DECLARED = {
    # 1. PLAN_IMPASSE.md's six runs: [impasses, first-call drafts at the defaults' impasses,
    #    those naming the right queue and a valid rule], and by the default that governs the
    #    ticket, [whole, right-queue drafts naming a valid rule].
    "impasses_im": {
        "im_v1c_r1": [17, 3, 3], "im_v1c_r2": [29, 13, 13], "im_v1c_r3": [38, 13, 13],
        "im_v1n_r1": [17, 6, 6], "im_v1n_r2": [19, 6, 6], "im_v1n_r3": [18, 6, 6],
    },
    "at_the_defaults_im": {
        "im_v1c_r1": {"H08": [0, 0], "H28": [0, 0], "H29": [1, 3]},
        "im_v1c_r2": {"H08": [0, 4], "H28": [0, 4], "H29": [0, 5]},
        "im_v1c_r3": {"H08": [0, 2], "H28": [1, 5], "H29": [0, 6]},
        "im_v1n_r1": {"H08": [1, 1], "H28": [0, 1], "H29": [0, 4]},
        "im_v1n_r2": {"H08": [1, 2], "H28": [1, 1], "H29": [0, 3]},
        "im_v1n_r3": {"H08": [0, 1], "H28": [1, 4], "H29": [0, 1]},
    },
    #    Pooled over the 24 runs by the text the first call carried at the impasse: v2b's
    #    paragraph in v1b's, v1c's and v1r's 18 runs, v1d's text and the notice in v1n's.
    "by_text": {
        "v2b": {"H08": [1, 22], "H28": [2, 37], "H29": [5, 67]},
        "v1d": {"H08": [0, 1], "H28": [0, 0], "H29": [3, 7]},
        "v1n": {"H08": [2, 4], "H28": [2, 6], "H29": [0, 8]},
    },
    "impasses_at_h27": 0,
    # 2. Every whole default drafted at an impasse in the 24 runs: [run, case, default,
    #    breadth, rules its round listed, verdict, impasses after it].
    "whole_defaults": [
        ["pl_v1b_r1", 50, "H29", "the_region", 20, "nacida", 0],
        ["pl_v1c_r1", 74, "H08", "within_or_across", 5, "nacida", 11],
        ["pl_v1c_r3", 116, "H29", "the_region", 0, "nacida", 0],
        ["wh_v1c_r1", 64, "H29", "the_region", 0, "nacida", 0],
        ["wh_v1d_r1", 64, "H29", "the_region", 0, "nacida", 0],
        ["wh_v1d_r2", 50, "H29", "the_region", 0, "nacida", 0],
        ["wh_v1d_r3", 50, "H29", "the_region", 0, "nacida", 0],
        ["im_v1c_r1", 64, "H29", "the_region", 0, "nacida", 0],
        ["im_v1c_r3", 339, "H28", "the_region", 14, "nacida", 2],
        ["im_v1n_r1", 658, "H08", "the_region", 8, "nacida", 0],
        ["im_v1n_r2", 105, "H28", "the_region", 7, "nacida", 4],
        ["im_v1n_r2", 658, "H08", "the_region", 8, "nacida", 0],
        ["im_v1n_r3", 178, "H28", "the_region", 9, "nacida", 3],
        ["rp_v1c_r2", 105, "H28", "within_or_across", 2, "nacida", 8],
        ["rp_v1c_r3", 162, "H29", "the_region", 0, "nacida", 0],
    ],
    #    The catch-alls among them that are rules over the space, and the median space(B) of
    #    the runs that bore one and of the other sixteen (computed after the lines).
    "catch_alls_over_the_space": 8,
    "space_medians": {"with_a_catch_all": [8, "12763/13440"], "others": [16, "4287/4480"]},
    # 3. PLAN_DEFAULT.md's asks at the defaults' 28 tickets, by the default that governs the
    #    ticket and arm: [whole, right-queue answers naming a valid rule].
    "asks_at_the_defaults": {
        "H08": {"tickets": 9, "i": [17, 43], "n": [32, 45], "e": [35, 52], "s": [19, 44]},
        "H28": {"tickets": 7, "i": [10, 40], "n": [24, 40], "e": [29, 42], "s": [3, 37]},
        "Dx": {"tickets": 16, "i": [27, 83], "n": [56, 85], "e": [64, 94], "s": [22, 81]},
        "H29": {"tickets": 12, "i": [10, 60], "n": [25, 62], "e": [45, 69], "s": [6, 53]},
    },
    "gaps": {"Dx": "2353/7055", "H29": "22/93"},
    #    Weighed as the loops met the tickets at an impasse: the impasses at the defaults'
    #    tickets, those at tickets of the 28, and each share and gap.
    "weighed": {
        "v1n": {"met": 18, "at_the_28": 16,
                "Dx": {"i": "9/80", "n": "167/240", "gap": "7/12"},
                "H29": {"i": "11/48", "n": "89/240", "gap": "17/120"}},
        "all": {"met": 154, "at_the_28": 127,
                "Dx": {"i": "59/405", "n": "1133/1620", "gap": "299/540"},
                "H29": {"i": "457/2190", "n": "1879/4380", "gap": "193/876"}},
    },
    # 4. The first two arrivals in the 24 runs, and PLAN_DEFAULT.md's asks at ticket 1 and at
    #    the catch-all's tickets.
    "case_0": {"impasses": 24, "governing": ["H13"], "whole": 23},
    "case_1": {"impasses": 24, "governing": ["H29"], "classes": {"other": 24},
               "verdicts": {"nacida": 23, "sin_situar": 1}, "unplaced_in": ["rp_v1r_r1"]},
    "ticket_1_asks": {"i": {"space": 2, "other": 2, "wrong_queue": 2},
                      "n": {"space": 2, "narrower": 1, "other": 2, "wrong_queue": 1},
                      "e": {"space": 5, "other": 1}},
    "catch_all_whole_asks": {"i": [10, 10], "n": [22, 25]},
    "tickets_50_64": {"met": {"50": 17, "64": 19}, "i": {"50": 1, "64": 0},
                      "n": {"50": 2, "64": 2}},
    # 5. Where the 24 bases lose: [points decided right, points lost, under the eight rules
    #    H08 and H28 hold, under the defaults' own rules].
    "lost": {
        "pl_v1b_r1": [117975, 16425, 4130, 0],
        "pl_v1b_r2": [129040, 5360, 3420, 160],
        "pl_v1b_r3": [120535, 13865, 12125, 315],
        "pl_v1c_r1": [130025, 4375, 4080, 160],
        "pl_v1c_r2": [130140, 4260, 4160, 0],
        "pl_v1c_r3": [127820, 6580, 6500, 0],
        "wh_v1c_r1": [123540, 10860, 1780, 0],
        "wh_v1c_r2": [123112, 11288, 10980, 168],
        "wh_v1c_r3": [123950, 10450, 9145, 0],
        "wh_v1d_r1": [128680, 5720, 5500, 0],
        "wh_v1d_r2": [131760, 2640, 2620, 0],
        "wh_v1d_r3": [127440, 6960, 5940, 840],
        "im_v1c_r1": [132470, 1930, 1700, 210],
        "im_v1c_r2": [128755, 5645, 5380, 160],
        "im_v1c_r3": [110221, 24179, 23840, 0],
        "im_v1n_r1": [126240, 8160, 6660, 160],
        "im_v1n_r2": [127080, 7320, 6980, 0],
        "im_v1n_r3": [128480, 5920, 5900, 0],
        "rp_v1c_r1": [131520, 2880, 2780, 0],
        "rp_v1c_r2": [123960, 10440, 8260, 1680],
        "rp_v1c_r3": [123630, 10770, 10720, 0],
        "rp_v1r_r1": [131680, 2720, 2660, 0],
        "rp_v1r_r2": [128740, 5660, 5440, 0],
        "rp_v1r_r3": [132630, 1770, 1750, 0],
    },
    "lost_totals": {"lost": 186177, "under_the_eight": 152450, "more_than_half": 22,
                    "defaults_own": 3853, "runs_with_the_defaults_own": 9,
                    "catch_alls_own": 0},
    "the_eight": ["H01", "H04", "H05", "H06", "H07", "H09", "H13", "H14"],
    "the_eight_govern": 60120,
    # 6. PLAN_IMPASSE.md's six runs: [impasses, H08's first impasse, the impasses after it in
    #    H08's region, H28's first, those after it in H28's region, either, after case 1].
    "after_the_first": {
        "im_v1c_r1": [17, None, 0, None, 0, 0, 15],
        "im_v1c_r2": [29, 45, 4, 105, 4, 8, 27],
        "im_v1c_r3": [38, 74, 2, 105, 6, 8, 36],
        "im_v1n_r1": [17, 658, 0, 105, 1, 1, 15],
        "im_v1n_r2": [19, 85, 2, 105, 0, 2, 17],
        "im_v1n_r3": [18, 658, 0, 105, 3, 3, 16],
    },
    "after_the_first_totals": {"either": 68, "impasses": 612, "most_in_a_run": 8,
                               "v1n": [6, 54], "after_case_1": [12, 37]},
    # 7. The rarest queue's escalations in the 24 runs, by cause.
    "oncall": {"IMPASSE": 0, "CONFLICT": 3, "ERROR": 59},
    # 8. The groups off the text's 29 regions.
    "groups_of_rules": {"many": ["H08", "H27", "H28", "H29"],
                        "few": ["H03", "H06", "H12", "H16", "H18"]},
    "held": {"H08": ["H04", "H05", "H06", "H07"],
             "H27": ["H02", "H04", "H05", "H06", "H07", "H10", "H15", "H17"],
             "H28": ["H01", "H04", "H05", "H06", "H09", "H13", "H14"],
             "H29": ["H01", "H02", "H03", "H04", "H05", "H06", "H07", "H08", "H09", "H10",
                     "H11", "H12", "H13", "H14", "H15", "H16", "H17", "H18", "H19", "H20",
                     "H21", "H22", "H24", "H25", "H26", "H27"]},
    "crosses": {"H08": 14, "H27": 10, "H28": 16, "H29": 0},
    "governed": {"H08": 6720, "H27": 0, "H28": 1770, "H29": 2870},
    "held_listed_first": True,
    "tickets_by_group": {"many": 28, "few": 39, "none": 69},
    # 9. The schedule.
    "schedule": [["v1m", 1], ["v1n", 1], ["v1m", 2], ["v1n", 2], ["v1m", 3], ["v1n", 3]],
}


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the
    messages and the pin: `PLAN_REASONED_LOOP.md`'s one reasoning setting and
    one budget, as `PLAN_PLACEMENT.md` and `PLAN_IMPASSE.md` send them."""
    return im_plan.settings()


def schedule() -> list[tuple[str, int]]:
    """§2.3: the six runs in order. `ORDER_SEED` draws which arm runs first;
    then the arms alternate, one run of each in every repetition."""
    first = random.Random(f"PLAN_MISSING/order/{ORDER_SEED}").choice(ARMS)
    second = ARMS[1 - ARMS.index(first)]
    return [(arm, rep) for rep in range(1, REPS + 1) for arm in (first, second)]


# --- the draws (§5.3): PLAN_CHANNEL.md's, called -----------------------------------------------

STREAMS = im_plan.STREAMS          # ("r1", "r2", "r3", "smoke")
draw_seed = im_plan.draw_seed
draws = im_plan.draws
draws_digest = im_plan.draws_digest
reportable = im_plan.reportable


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
    return im_plan.labels_path()


def labels() -> list[tuple[str, str]]:
    """`(truth, truth_rule)` for every corpus case, off `PLAN_REUSE.md`'s first
    Stage B record, as `PLAN_CHANNEL.md`'s trigger reads them."""
    return im_plan.labels()


# --- §8 to §10: the records ----------------------------------------------------------------------
# Functions, not constants, so that every path follows `OUT` wherever it points:
# the tests point it at a temporary directory and must never land in
# `results_missing/`.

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
