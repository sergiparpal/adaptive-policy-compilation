"""
The gate and the constants of `PLAN_REAL_LISTS.md`, in one place.

THE GATE READS THIS PLAN AND NO OTHER, AND IT COUNTS SIGNATURES. Every line of
`PLAN_REAL_LISTS.md` that starts `**Signed by Sergi:` must be filled in, and
there must be at least `MIN_SIGNATURES`: one today, §0's. The counting is
`reuse/plan.py`'s, called with this plan's path and minimum rather than copied.

Every module of this package that writes a record calls `refuse_unsigned` before
it reads or writes anything. No flag skips it. **Nothing here spends, and the
gate binds anyway**: what it protects is not money but the order of events, that
§0 was signed before any figure that could inform it existed.

THE CONSTANTS are §9's, with §7's digests, §1's sizes and §0's development table,
fixed before any statistic of a row had been read on a held-out list.
`tests/test_real_lists.py` pins every one by value, so that moving one after a
figure exists is visible in a diff.
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from pathlib import Path

from reuse import plan as reuse_plan

PLAN = Path("PLAN_REAL_LISTS.md")
OUT = Path("results_real_lists")
POPULATION_PATH = OUT / "population.json"
LISTS_PATH = OUT / "lists.json.gz"
SCORE_PATH = OUT / "score.json"
MIN_SIGNATURES = 1                 # §0's line; an amendment would add one

# The lists' texts are other people's and stay outside git (§2.6).
TEXTS = Path(os.environ.get("REAL_LISTS_TEXTS", "scratch/second-domain-2026-12"))

# --- §9: the lines of the rows, and which way each holds ----------------------
RE_A = F(1, 10)
RE_B = F(1, 4)
RE_C = RE_D = F(3, 5)
RE_E = RE_F = RE_G = RE_H = F(3, 4)
LINES = {"RE-a": RE_A, "RE-b": RE_B, "RE-c": RE_C, "RE-d": RE_D, "RE-e": RE_E,
         "RE-f": RE_F, "RE-g": RE_G, "RE-h": RE_H}
HOLDS_AT = {**{name: ">=" for name in LINES}, "RE-a": "<="}

# --- §9: what the rows compare a list with, and the floors --------------------
HIDDEN_SHARE = F(199, 253)         # the hidden policy's crossing pairs over its pairs
FILES_RIGHT = F(19, 20)
LEAST_FILES = 20                   # contested files, for a list to enter RE-e
LEAST_CROSSINGS = 4                # crossing pairs, for one to enter RE-f or RE-g
LEAST_LISTS = 10                   # lists, for a row to be adjudicated

# --- §9: the coin beside RE-f and RE-g ----------------------------------------
COIN_SEED = "17/{name}"
COIN_TOSSES = 1000
COIN_NEVER = -30                   # a chance under two to this is written as none

# --- §7: the checks -----------------------------------------------------------
PACKETS = 400                      # simulated a chain
PLAIN_BELOW = 200                  # rules: the stage reads the shorter held-out lists twice
OWNERSHIP_SHA = "d711f3536080f3018bfac044f2318445dc8ebb4e239b503ea81ab66e9198a4ed"
FIREWALLS_SHA = "d285adca67d0a7a06bdf67856d5aa06c61646932afa20a002c9cafb30539d14f"
# the one case of hmarr/codeowners' where the reader differs: no file's path ends in a slash
FIXTURE = {"cases": 153, "read": 145, "but": [["foo/**/", "foo/bar/"]]}

# --- §1's sizes: least, the three quartiles, most -----------------------------
SIZES = {
    "ownership": {"lists": 149, "rules": [1, 20, 33, 70, 6706], "owner_sets": [1, 3, 7, 17, 3786],
                  "files": [223, 4061, 9353, 16788, 64693], "one_owner_set": 23, "truncated": 6,
                  "refused_lines": 0},
    "firewalls": {"sources": 46, "unreadable": 5, "lists": 35, "chains": 68,
                  "rules": [2, 5, 10, 19, 306], "with_a_chain_left_out": 9},
}

# --- the lists spent on drafting: no row reads them ---------------------------
DEVELOPMENT_WALLS = ("config_home_router", "config_internal_office_fw", "configs_corny_docker",
                     "examples_ferm", "found_online/pastebin.com_2hux32dS", "found_online/tptp.cc")
# opened, and its rules counted; not read further
COUNTED_ONLY = "elastic/kibana"

# §6.3: the directories the collection's README gives under its authors' own licence
LABORATORY = (
    "blog_a-unikernel-firewall-for-qubesos", "config_eduroam_laptop", "config_home_user",
    "config_kornwall", "config_memphis_testbed", "config_random_srv", "config_veroneau.net",
    "config_vsrv", "configs_chair_for_Network_Architectures_and_Services", "configs_ipv6_server",
    "configs_medium-sized-company", "configs_psa", "configs_sqrl_shorewall", "configs_srvs_ufw",
    "configs_ugent")

# --- §0's development table ---------------------------------------------------
# rules, live, overruled, nested, crossing, violated, one order settles, contested
# files, right by the counts, right by containment
TABLE_COLUMNS = ("rules", "live", "overruled", "nested", "crossing", "violated", "one_order",
                 "contested", "right_by_counts", "right_by_containment")
DEVELOPMENT = {
    "backstage/backstage": (91, 90, 1, 132, 88, 93, True, 12752, "0.984", "0.999"),
    "discordjs/discord.js": (30, 30, 0, 29, 46, 0, True, 1688, "1.000", "0.985"),
    "espressif/arduino-esp32": (52, 49, 1, 53, 43, 45, False, 2618, "0.848", "0.849"),
    "flipperdevices/flipperzero-firmware": (52, 51, 0, 42, 0, 0, None, 1756, "1.000", "1.000"),
    "forem/forem": (19, 19, 0, 18, 0, 0, None, 2264, "1.000", "1.000"),
    "GoogleCloudPlatform/generative-ai": (64, 64, 0, 104, 0, 0, None, 1440, "1.000", "1.000"),
    "grafana/grafana": (1356, 1352, 4, 299, 8821, 5288, False, 5965, "0.999", "0.995"),
    "harvard-edge/cs249r_book": (29, 29, 0, 0, 0, 0, None, 0, None, None),
    "home-assistant/core": (2373, 2373, 0, 2, 28862, 1317, False, 2, "1.000", "1.000"),
    "horizon-rust/horizon": (18, 18, 0, 1, 0, 0, None, 1545, "1.000", "1.000"),
    "kortix-ai/CompanyOS": (7, 7, 0, 4, 0, 0, None, 68, "1.000", "1.000"),
    "langfuse/langfuse": (65, 65, 0, 2, 58, 2, False, 31, "1.000", "1.000"),
    "microsoft/vscode": (14, 14, 0, 0, 25, 25, True, 0, None, None),
    "prestodb/presto": (120, 118, 2, 41, 234, 219, True, 5030, "0.932", "0.932"),
    "ray-project/ray": (86, 86, 0, 70, 1, 1, True, 5884, "1.000", "1.000"),
    "TryGhost/Ghost": (18, 18, 0, 0, 17, 4, True, 0, None, None),
    "wazuh/wazuh": (8, 8, 0, 0, 0, 0, None, 0, None, None),
    "config_home_router": (10, 9, 0, 6, 8, 8, True, None, None, None),
    "config_internal_office_fw": (41, 41, 0, 20, 70, 61, False, None, None, None),
    "configs_corny_docker": (28, 28, 0, 26, 6, 0, True, None, None, None),
    "examples_ferm": (7, 7, 0, 5, 4, 4, True, None, None, None),
    "found_online/pastebin.com_2hux32dS": (18, 18, 0, 8, 4, 4, True, None, None, None),
    "found_online/tptp.cc": (17, 17, 0, 14, 8, 0, True, None, None, None),
}
HIDDEN = {"nested": 54, "crossing": 199, "violated": 149, "one_order": False,
          "action_pairs": 28, "both_ways": 10,
          "space": ["0.3195", "0.2314"], "arrivals": ["0.6426", "0.5779"]}


# --- the gate -----------------------------------------------------------------

def gate_signature(path: Path = PLAN) -> dict:
    """Every signature line of this plan filled in, and at least one."""
    return reuse_plan.gate_signature(path, minimum=MIN_SIGNATURES)


def refuse_unsigned(what: str, path: Path = PLAN) -> dict:
    """Exit before anything is read or written while §0 is unsigned."""
    gate = gate_signature(path)
    if not gate["passes"]:
        sys.exit(f"\nREFUSED: {what} while {path.name} is unsigned — "
                 f"{gate['found']} signature line(s), {gate['unsigned']} blank.\n"
                 "  A model may draft a band and may not sign one. Nothing was "
                 "read and nothing was written.\n")
    return gate
