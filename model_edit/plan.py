"""
The gate and the constants of `PLAN_MODEL_EDIT.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_MODEL_EDIT.md` that starts `**Signed by Sergi:` must be filled in, and
there must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.
Every module of this package that writes a record calls `refuse_unsigned` before
it builds a client, measures or writes anything. No flag skips it.

THE CONSTANTS are §10's, with §7's digests and §1's counts, fixed before any arm
had run on one of the sixty bases. `tests/test_model_edit.py` pins every one by
value, so that moving one after a figure exists is visible in a diff.

**What is imported, and not copied**: the family of policies, the kinds of
damage, the least gap and the channel are `PLAN_EDIT.md`'s; the model, its pin
and the loops' waits are `PLAN_PLACEMENT.md`'s; the budget of an answer is
`PLAN_CORRECTIONS.md`'s at-once asks'.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from corrections import plan as CRP
from edit import plan as EP
from placement import plan as PLP
from reuse import plan as reuse_plan

PLAN = Path("PLAN_MODEL_EDIT.md")
OUT = Path("results_model_edit")
SCORE_PATH = OUT / "score.json"
SMOKE_PATH = OUT / "smoke.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# --- §3: the material, with PLAN_EDIT.md's family and damages ------------------------
BASES = 20                         # in each group
KINDS = EP.KINDS                   # out, cut, wide, queue, moved
MANY = 6                           # the damages of an `unseen` or a `project` base
LEAST_GAP = EP.LEAST_GAP           # 1/100 of the traffic
POLICY_SEED = "PLAN_MODEL_EDIT/policy/{i}"
DAMAGE_SEED = "PLAN_MODEL_EDIT/damage/{who}/{level}"
GROUPS = ("unseen", "near", "project")
NAMES = {"unseen": "blank", "near": "blank", "project": "real"}   # the queue names shown

# --- §3: the channel, PLAN_CHANNEL.md's at coverage 1/2, as PLAN_EDIT.md reads it -----
DRAWS = EP.DRAWS                   # r1, r2, r3
COVERAGE = EP.COVERAGE             # 1/2
N = EP.N                           # 2,000 arrivals
SEED = EP.SEED                     # 17

# --- §0 and §3: the arms ---------------------------------------------------------------
ARMS = ("each", "tens")
SIZES = {"each": 1, "tens": 10}    # the tickets an ask waits for
NOTICES = 40                       # a run's notices the model hears; after them, rows
ASKS = 2                           # the most a group of tickets is asked: once, and again
FREE = ("told", "table", "undo")   # PLAN_EDIT.md's, played on the same bases (§9)

# --- §8: the smoke run and the sessions, in their order --------------------------------
SMOKE_BASES = ((0, 6, 1), ("hidden/0", 6, 1))      # PLAN_EDIT.md's bases, under r1
SMOKE_NOTICES = 10
SMOKE_FIRST_ASKS = 22              # ten at each base under `each`, one under `tens`
SESSIONS = tuple(f"{arm}_{group}" for arm in ("tens", "each") for group in GROUPS)

# --- §2.6: the model, its request, and how its runs go ---------------------------------
MODEL = PLP.MODEL                  # deepseek/deepseek-v4-flash
TEMPERATURE = PLP.TEMPERATURE      # 0
PROVIDER = PLP.PROVIDER            # DeepInfra's fp8 endpoint, no fallbacks
PROVIDER_NAME = PLP.PROVIDER_NAME
MAX_TOKENS = CRP.AT_ONCE_MAX_TOKENS        # 32,000, an at-once ask's
CALL_RETRY_WAIT = PLP.CALL_RETRY_WAIT
RATE_LIMIT_WAIT = PLP.RATE_LIMIT_WAIT
RATE_LIMITED = PLP.RATE_LIMITED
AT_A_TIME = 4                      # runs side by side; each is strictly in order
STOP_AT = 5                        # dollars: no new run starts once they are spent
# Dollars a million tokens, read and written: what PLAN_HANDED.md's bills came to
# on the same endpoint. The smoke run's bills say whether they still hold.
PRICE_READ, PRICE_WRITTEN = F(5, 100), F(18, 100)

# --- §0: the rows and their lines ---------------------------------------------------------
ABOVE_BOTH = 15                    # of 20: ME-a to ME-d hold at or above it
ABOVE_BASE = 18                    # of 20: ME-e and ME-f
ROWS = {"ME-a": ("each", "unseen", "both"), "ME-b": ("tens", "unseen", "both"),
        "ME-c": ("each", "project", "both"), "ME-d": ("tens", "project", "both"),
        "ME-e": ("each", "near", "base"), "ME-f": ("tens", "near", "base")}
LINES = {"both": ABOVE_BOTH, "base": ABOVE_BASE}

# --- §7: the digests, each of JSON with no spaces of `[[values, queue], …]` a list -------
POLICIES_SHA = "1bb543b07f1a4c7d0299f583f0964f49b7068760c838cca8bfae8b6dbf8c4b04"
BASES_SHA = {"unseen": "4ee695956a9880de6633b44b0184af98748bf96f7356224fe107bb333e1ed8c0",
             "near": "8c4e481f59ab26553a6391194d0e1336a0402244b98d0c09925946328e283e09",
             "project": "c1b5e90e408c79631b1ac9ccafce3f56a3bd404406a276ea0efe3a037188c995"}

# --- §1's counts, as the plan prints them: ME-g1 brings them back -------------------------
# gap by traffic, quartiles | least · most | gap over the space, quartiles |
# wrong arrivals, median | tickets noticed, least · median | no rule · absent · beaten
COUNTED = {
    "table": {
        "unseen": "0.0603 · 0.1351 · 0.1889 | 0.0236 · 0.5497 | 0.0934 · 0.1087 · 0.2125 | "
                  "273 | 18 · 130.5 | 0.00 · 0.34 · 0.66",
        "near": "0.0180 · 0.0299 · 0.0933 | 0.0101 · 0.1875 | 0.0067 · 0.0282 · 0.0483 | "
                "56 | 8 · 27.5 | 0.00 · 0.35 · 0.65",
        "project": "0.0730 · 0.1424 · 0.2200 | 0.0369 · 0.3747 | 0.0834 · 0.1103 · 0.1988 | "
                   "265 | 28 · 125.5 | 0.07 · 0.40 · 0.52"},
    "under_forty": {"unseen": 3, "near": 13, "project": 1},
    "capped_at_forty": 2110,
    "showing": {"unseen": 2, "near": 0, "project": 3},     # bases whose damage shows (§6)
}


def settings() -> dict:
    """What every request carries beyond the model, the temperature, the messages
    and the pin: the loops' reasoning, and an at-once ask's budget (§2.6)."""
    return CRP.at_once_settings()


def bases(group: str) -> list[tuple[int | str, int | str, int]]:
    """A group's twenty bases, in the order of `i`: who, level, and the draw."""
    if group == "unseen":
        return [(i, MANY, i % 3 + 1) for i in range(BASES)]
    if group == "near":
        return [(i, KINDS[i % len(KINDS)], i % 3 + 1) for i in range(BASES)]
    if group == "project":
        return [(f"hidden/{i}", MANY, i % 3 + 1) for i in range(BASES)]
    raise ValueError(f"no group {group!r}: {GROUPS}")


def session_of(name: str) -> tuple[str, str]:
    """`tens_unseen` -> (`tens`, `unseen`)."""
    arm, _, group = name.partition("_")
    if arm not in ARMS or group not in GROUPS:
        raise ValueError(f"no session {name!r}: {SESSIONS}")
    return arm, group


def session_path(name: str) -> Path:
    session_of(name)
    return OUT / f"{name}.json"


def tag(who: int | str) -> str:
    return str(who).replace("/", "-")


def partial_path(name: str, who: int | str, arm: str | None = None) -> Path:
    """A run's partial file: git-ignored, appended to as each answer arrives."""
    return OUT / (f"{name}.{arm}.{tag(who)}.partial.jsonl" if arm
                  else f"{name}.{tag(who)}.partial.jsonl")


# --- the gate -----------------------------------------------------------------------------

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
