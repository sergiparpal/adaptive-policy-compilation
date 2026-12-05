"""
`PLAN_MISSING.md`'s instrument, `missing/`. **No figure of the plan**: no test runs
the loop over the corpus, and every ticket, run and record below is built by
hand. The figures §0 declares are recomputed by `MS-g2` and Stage A, never here;
what is pinned here is that `DECLARED` is the plan's text, figure by figure.

What is pinned:

  1. §11's constants, the client and the pin imported from `PLAN_IMPASSE.md`,
     the seed, `DEFAULTS`, `CROSSING` and `CATCH_ALL`, §0's lines with their
     sides and minima, `DECLARED` against §0's text, the schedule, the draws, and
     the gate, which counts every signature line, never whether the plan is
     signed.
  2. The sentence's paragraph: its digest, that it is `PLAN_DEFAULT.md`'s arm
     `n`'s, arm `i`'s paragraph and the sentence, that it names no queue and no
     rule, and that the plan quotes it byte for byte.
  3. v1m's messages: v1c's at no impasse, and v1n's with the one paragraph
     replaced at an impasse, on both calls; the sentence held off giving v1n's;
     a first message that is not v1c's refused; the texts' digests and
     fingerprints of both arms.
  4. v1m's proposer and escalation: v1n's flag, set from the cause alone and
     cleared after every escalation; each arm's class sending its own messages;
     a loop on a corpus built by hand giving the same record under both arms,
     and under v1m with the sentence held off and with the notice held off too,
     with the sentence sent at its impasses and nowhere else.
  5. The resume, and that a run cannot resume under the other arm or other draws,
     nor be served an answer v1n's request paid for.
  6. Nothing is built, asked or written while the plan is unsigned; the dry runs
     build no client; a run refuses before the key without what must come before
     it; the turn.
  7. The smoke check, with the sentence at the impasses alone.
  8. The request is `PLAN_PLACEMENT.md`'s for both arms, and the SDK double
     receives the sentence and the pin.
  9. The statistics on drafts built by hand, a draft the DSL refuses and an
     empty object classed *no rule*, and Stage C's terms: exact lines on every
     side, medians, pooled shares, thin and the arms that thin a row, every
     reason a row has no value, and the word for a row of no value the prose
     test reads.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
import os
import random
import statistics
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from harness.domain import Case

from authorship import protocol as e
from authorship import run as erun
from default import prompts as dprompts
from impasse import plan as im_plan
from impasse import protocol as iprotocol
from impasse import references as IR
from impasse import run as im_run
from manual import instrument as MI
from placement import loop as pl_loop
from placement import plan as pl_plan
from placement import protocol as pl_protocol
from reasoned_loop import protocol as p
from rung2.engine2 import PriorityEngine
from rung2.proposers2 import user_msg

from missing import gates, plan, protocol, references, run, sample, score

from tests import test_prose_tables as prose
from tests.doubles import FixedResponses, OpenRouterShapedClient, fake_sdk

REPO = Path(__file__).resolve().parent.parent
F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
SIGNED = {"passes": True, "found": 1, "unsigned": 0, "what": "", "source": ""}
T1, T2, T3 = "T1_GENERAL", "T2_TECHNICAL", "T3_ENGINEERING"
PLAN_TEXT = (REPO / "PLAN_MISSING.md").read_text()
FLAT = " ".join(PLAN_TEXT.split())


class TempOut:
    """Points `plan.OUT` at a temporary directory for the block."""

    def __enter__(self) -> Path:
        self._d = tempfile.TemporaryDirectory()
        self._p = mock.patch.object(plan, "OUT", Path(self._d.name))
        self._p.start()
        return Path(self._d.name)

    def __exit__(self, *exc) -> None:
        self._p.stop()
        self._d.cleanup()


def ticket(**kw) -> dict:
    base = {"has_security_keyword": False, "severity": 3, "customer_tier": "pro",
            "product": "dashboard", "channel": "email", "prior_tickets_30d": 1,
            "off_hours": False, "language": "en"}
    return {**base, **kw}


def case(**kw) -> Case:
    return Case(**ticket(**kw))


def payload(action: str, *conds, beats=(), loses_to=(), **extra) -> dict:
    return {"action": action,
            "conditions": [{"attr": a, "op": o, "value": v} for a, o, v in conds],
            "beats": list(beats), "loses_to": list(loses_to), "note": "una regla", **extra}


def answer(pl: dict) -> p.Answer:
    return p.Answer(pl.get("action"), pl, None, "stop", 1)


API = (T2, ("product", "eq", "api"))
API_LOW = (T3, ("product", "eq", "api"), ("severity", "gte", 3))
SEVERE = (T3, ("severity", "lte", 2))


class LiveScript:
    """A live model that answers or raises what it is handed, one per call, and
    keeps every message list it was sent."""

    def __init__(self, *items):
        self.items, self.extra, self.sent = list(items), {}, []

    def ask(self, messages):
        self.sent.append(messages)
        got = self.items.pop(0)
        if isinstance(got, Exception):
            raise got
        self.extra = got.extra()
        return got


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


# ---------------------------------------------------------------------------
# 1. The constants, the schedule and the gate
# ---------------------------------------------------------------------------

class TestTheConstantsAreTheDraftedOnes(unittest.TestCase):

    def test_the_client_and_the_pin_are_plan_impasses(self):
        for k in ("MODEL", "PROMPT", "TEMPERATURE", "REASONING", "MAX_TOKENS", "MAX_RETRIES",
                  "CALL_RETRY_WAIT", "RATE_LIMITED", "RATE_LIMIT_WAIT", "PROVIDER",
                  "PROVIDER_NAME", "LEVEL", "SYSTEM_PROMPT_SHA16", "NOTICE_BASE_SHA16",
                  "BLIND_BASE_SHA16", "COVERAGE", "N", "SEED", "IMPASSE", "CONFLICT", "ERROR",
                  "CAUSES", "STREAMS"):
            with self.subTest(k):
                self.assertEqual(getattr(plan, k), getattr(im_plan, k))
                if hasattr(pl_plan, k):
                    self.assertEqual(getattr(plan, k), getattr(pl_plan, k))
        self.assertEqual(plan.PROVIDER, {"order": ["deepinfra/fp8"], "allow_fallbacks": False})
        self.assertEqual(plan.PROVIDER_NAME, "DeepInfra")
        self.assertEqual(plan.settings(), im_plan.settings())
        self.assertEqual(plan.settings(), pl_plan.settings())
        self.assertEqual((plan.NOTICE_BASE_SHA16, plan.BLIND_BASE_SHA16),
                         ("24b1b5c42568dd32", "8de0ebf50ce9a54b"))
        self.assertEqual((plan.SENTENCE_BASE_SHA16, plan.SENTENCE_SHA16),
                         ("6348841de1884ded", "7b92056cb794bf51"))

    def test_the_arms_and_the_runs(self):
        self.assertEqual(plan.PROTOCOLS, ("v1n", "v1m"))
        self.assertEqual(plan.ARMS, ("v1n", "v1m"))
        self.assertEqual(plan.LEVEL, 3)
        self.assertEqual(plan.COVERAGE, F(1, 2))
        self.assertEqual((plan.REPS, plan.N, plan.SEED), (3, 2000, 17))
        self.assertEqual((plan.SMOKE_N, plan.SMOKE_ARM), (30, "v1m"))
        self.assertEqual((plan.MAX_ESCALATIONS, plan.MAX_CONSECUTIVE_FAILURES), (400, 5))
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_defaults_are_the_texts(self):
        self.assertEqual(plan.DEFAULTS, ("H08", "H27", "H28", "H29"))
        self.assertEqual(plan.DEFAULTS, im_plan.DEFAULTS)
        self.assertEqual(plan.CROSSING, ("H08", "H27", "H28"))
        self.assertEqual(plan.CATCH_ALL, "H29")
        self.assertEqual((*plan.CROSSING, plan.CATCH_ALL), plan.DEFAULTS)
        self.assertTrue(gates.the_groups()["passes"])

    def test_the_seed_is_the_next_prime_after_157_and_no_closed_threads(self):
        def prime(n):
            return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))
        self.assertEqual(plan.ORDER_SEED, next(n for n in range(158, 300) if prime(n)))
        taken = set()
        for path in REPO.glob("*/plan.py"):
            if path.parent.name == "missing":
                continue
            for node in ast.walk(ast.parse(path.read_text())):
                if (isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant)
                        and isinstance(node.value.value, int)
                        and any(isinstance(t, ast.Name) and t.id.endswith("SEED")
                                for t in node.targets)):
                    taken.add(node.value.value)
        self.assertNotIn(plan.ORDER_SEED, taken)
        self.assertIn(157, taken)
        # Below this plan's own seed, as tests/test_reported.py reads them: a later
        # thread's seed may be larger, and must not fail this line.
        self.assertEqual(max(x for x in taken if x < plan.ORDER_SEED), 157)

    def test_the_lines_are_section_0s_as_fractions_on_their_sides(self):
        self.assertEqual(plan.LINES, {"MS-a": F(1, 5), "MS-b": F(1, 5), "MS-c": F(1, 100),
                                      "MS-d": F(1, 40), "MS-e": F(3, 4), "MS-f": F(3, 4)})
        self.assertEqual(plan.SIDES, {"MS-a": ">=", "MS-b": "<", "MS-c": ">=",
                                      "MS-d": "<=", "MS-e": "<=", "MS-f": ">="})
        self.assertEqual(plan.MINIMA, {"MS-a": 3, "MS-b": 3, "MS-f": 3})
        for v in plan.LINES.values():
            self.assertIsInstance(v, Fraction)

    def test_the_plan_states_them(self):
        for text in ("`ORDER_SEED = 163`", "`MS_A_LINE = Fraction(1, 5)`",
                     "`MS_B_LINE = Fraction(1, 5)`", "`MS_C_LINE = Fraction(1, 100)`",
                     "`MS_D_LINE = Fraction(1, 40)`", "`MS_E_LINE = Fraction(3, 4)`",
                     "`MS_F_LINE = Fraction(3, 4)`", "`MS_A_MIN = MS_B_MIN = MS_F_MIN = 3`",
                     '`PROTOCOLS = ("v1n", "v1m")`', '`ARMS = ("v1n", "v1m")`',
                     "`REPS = 3`", "`N = 2000`", "`SEED = 17`", "`LEVEL = 3`",
                     "`SMOKE_N = 30`", '`SMOKE_ARM = "v1m"`', "`MAX_ESCALATIONS = 400`",
                     "`MAX_CONSECUTIVE_FAILURES = 5`", "`MIN_SIGNATURES = 1`",
                     '"deepinfra/fp8"', '`PROVIDER_NAME = "DeepInfra"`',
                     '`DEFAULTS = ("H08", "H27", "H28", "H29")`',
                     '`CROSSING = ("H08", "H27", "H28")`', '`CATCH_ALL = "H29"`',
                     f"`NOTICE_BASE_SHA16 = \"{plan.NOTICE_BASE_SHA16}\"`",
                     f"`BLIND_BASE_SHA16 = \"{plan.BLIND_BASE_SHA16}\"`",
                     f"`SENTENCE_BASE_SHA16 = \"{plan.SENTENCE_BASE_SHA16}\"`",
                     f"`SENTENCE_SHA16 = \"{plan.SENTENCE_SHA16}\"`"):
            with self.subTest(text):
                self.assertIn(text, FLAT)

    def test_the_schedule_alternates_from_the_drawn_arm(self):
        order = plan.schedule()
        first = random.Random("PLAN_MISSING/order/163").choice(plan.ARMS)
        self.assertEqual(order[0], (first, 1))
        self.assertEqual([list(x) for x in order], plan.DECLARED["schedule"])
        arms = [a for a, _ in order]
        self.assertTrue(all(a != b for a, b in zip(arms, arms[1:])))
        self.assertEqual(sorted(order), sorted((a, r) for a in plan.ARMS for r in (1, 2, 3)))

    def test_the_schedule_is_the_same_under_any_hash_seed(self):
        code = "import json; from missing import plan; print(json.dumps(plan.schedule()))"
        outs = set()
        for seed in ("0", "1", "4242"):
            env = {**os.environ, "PYTHONHASHSEED": seed}
            outs.add(subprocess.run([sys.executable, "-c", code], cwd=REPO, env=env,
                                    capture_output=True, text=True, check=True).stdout)
        self.assertEqual(len(outs), 1)

    def test_the_records_land_in_their_directory(self):
        with TempOut() as d:
            for path in (plan.sample_path(), plan.score_path(), plan.smoke_path(),
                         plan.run_path("v1m", 1), plan.partial_path("v1n_r2")):
                self.assertEqual(path.parent, d)
        self.assertEqual(plan.OUT, Path("results_missing"))
        self.assertEqual((plan.tag(None, None), plan.tag("v1m", 2)), ("smoke", "v1m_r2"))
        for bad in (("v1c", 1), ("v1m", 4), ("v1n", 0)):
            with self.subTest(bad), self.assertRaises(ValueError):
                plan.run_path(*bad)

    def test_both_arms_read_plan_channels_draws_as_plan_impasse_did(self):
        for arm in plan.ARMS:
            for rep in (1, 2, 3):
                with self.subTest(arm=arm, rep=rep):
                    got = plan.channel_of(arm, rep)
                    self.assertEqual(got, im_plan.channel_of("v1n", rep))
                    self.assertEqual(got, pl_plan.channel_of("v1c", rep))
                    self.assertEqual(got["draws_seed"], f"PLAN_CHANNEL/channel/97/r{rep}")
            self.assertEqual(plan.channel_of(arm, None)["draws_seed"],
                             "PLAN_CHANNEL/channel/97/smoke")
        with self.assertRaises(ValueError):
            plan.channel_of("v1c", 1)


PLANS = {"pl": "`PLAN_PLACEMENT.md`'s", "wh": "`PLAN_WHOLE.md`'s",
         "im": "`PLAN_IMPASSE.md`'s", "rp": "`PLAN_REPORTED.md`'s"}


def run_name(key: str) -> str:
    """`pl_v1b_r1` as §0 writes it: `PLAN_PLACEMENT.md`'s v1b r1."""
    which, arm, rep = key.split("_")
    return f"{PLANS[which]} {arm} {rep}"


def cell(pair: list[int]) -> str:
    return "—" if pair[1] == 0 else f"{pair[0]} of {pair[1]}"


def four(x) -> str:
    return f"{float(F(x)):.4f}"


class TestDeclaredIsSection0(unittest.TestCase):
    """`DECLARED` transcribes §0's figures, and where two figures read the same
    count, they agree. Nothing here recomputes a figure from a record."""

    def setUp(self):
        self.d = plan.DECLARED

    def test_every_key_is_transcribed_below(self):
        self.assertEqual(set(self.d), {
            "impasses_im", "at_the_defaults_im", "by_text", "impasses_at_h27",
            "whole_defaults", "catch_alls_over_the_space", "space_medians",
            "asks_at_the_defaults", "gaps", "weighed", "case_0", "case_1", "ticket_1_asks",
            "catch_all_whole_asks", "tickets_50_64", "lost", "lost_totals", "the_eight",
            "the_eight_govern", "after_the_first", "after_the_first_totals", "oncall",
            "groups_of_rules", "held", "crosses", "governed", "held_listed_first",
            "tickets_by_group", "schedule"})

    def test_figure_1(self):
        d = self.d
        for key, (imp, at, right) in d["impasses_im"].items():
            by = d["at_the_defaults_im"][key]
            with self.subTest(run=key):
                self.assertEqual(right, at)
                self.assertEqual(at, sum(by[g][1] for g in ("H08", "H28", "H29")))
                self.assertIn(f"| {run_name(key)} | {imp} | {at} | {cell(by['H08'])} | "
                              f"{cell(by['H28'])} | {cell(by['H29'])} |", PLAN_TEXT)
        self.assertIn("Every first-call draft at those impasses named the right queue and a "
                      "valid rule.", FLAT)
        t = d["by_text"]
        v2b, v1d, v1n = t["v2b"], t["v1d"], t["v1n"]
        self.assertIn(f"Under v2b's paragraph, in the 18 runs of v1b, v1c and v1r, the first "
                      f"calls wrote {cell(v2b['H08'])} whole at `H08`'s tickets, "
                      f"{cell(v2b['H28'])} at `H28`'s and {cell(v2b['H29'])} at `H29`'s.", FLAT)
        self.assertEqual(v1d["H28"], [0, 0])
        self.assertIn(f"Under v1d's text, {cell(v1d['H08'])} and {cell(v1d['H29'])}, and no "
                      f"impasse at `H28`'s.", FLAT)
        self.assertIn(f"Under the notice, in v1n's three runs, {cell(v1n['H08'])}, "
                      f"{cell(v1n['H28'])} and {cell(v1n['H29'])}.", FLAT)
        for g in ("H08", "H28", "H29"):
            with self.subTest(pooled=g):
                self.assertEqual(v1n[g], [sum(d["at_the_defaults_im"][f"im_v1n_r{r}"][g][k]
                                              for r in (1, 2, 3)) for k in (0, 1)])
        self.assertEqual(d["impasses_at_h27"], 0)
        self.assertIn("No run met an impasse at `H27`'s tickets**", FLAT)

    def test_figure_2(self):
        d = self.d
        breadth = {"the_region": "the region", "within_or_across": "within or across"}
        verdict = {e.BORN: "born"}
        wd = d["whole_defaults"]
        for run_, idx, g, b, listed, v, after in wd:
            with self.subTest(run=run_, case=idx):
                self.assertIn(f"| {run_name(run_)} | {idx} | `{g}` | {breadth[b]} | {listed} | "
                              f"{verdict[v]} | {after} |", PLAN_TEXT)
        self.assertIn(f"**All {len(wd)} were born**", FLAT)
        catch = [w for w in wd if w[2] == plan.CATCH_ALL]
        self.assertEqual(len(catch), d["catch_alls_over_the_space"])
        self.assertTrue(all(w[3] == "the_region" and w[6] == 0 for w in catch))
        self.assertIn("**Each of the eight catch-alls is a rule over the space**", FLAT)
        sm = d["space_medians"]
        bore = {w[0] for w in catch}
        self.assertEqual((sm["with_a_catch_all"][0], sm["others"][0]), (len(bore), 24 - len(bore)))
        self.assertIn(f"Those eight runs' bases decided a median of "
                      f"{four(sm['with_a_catch_all'][1])} of the space, and the other sixteen "
                      f"runs' a median of {four(sm['others'][1])}.", FLAT)
        # The medians read figure 5's `space(B)` over the runs that bore a catch-all, and the rest.
        space = {k: F(r, r + lost) for k, (r, lost, _, _) in d["lost"].items()}
        self.assertEqual(statistics.median(space[k] for k in sorted(bore)),
                         F(sm["with_a_catch_all"][1]))
        self.assertEqual(statistics.median(space[k] for k in sorted(space) if k not in bore),
                         F(sm["others"][1]))

    def test_figure_3(self):
        d = self.d
        names = {"H08": "`H08`", "H28": "`H28`", "Dx": "`D×`, both", "H29": "`H29`"}
        asks = d["asks_at_the_defaults"]
        for k, row in asks.items():
            cells = " | ".join(cell(row[a]) for a in references.ASK_ARMS)
            with self.subTest(rule=k):
                self.assertIn(f"| {names[k]} | {row['tickets']} | {cells} |", PLAN_TEXT)
        for a in references.ASK_ARMS:
            self.assertEqual(asks["Dx"][a], [asks["H08"][a][j] + asks["H28"][a][j] for j in (0, 1)])
        self.assertEqual(asks["Dx"]["tickets"], asks["H08"]["tickets"] + asks["H28"]["tickets"])
        self.assertEqual(asks["Dx"]["tickets"] + asks["H29"]["tickets"], 28)
        for k in ("Dx", "H29"):
            self.assertEqual(F(*asks[k]["n"]) - F(*asks[k]["i"]), F(d["gaps"][k]))
        self.assertIn(f"is {d['gaps']['Dx']}, {four(d['gaps']['Dx'])}, at `D×`, and "
                      f"{d['gaps']['H29']}, {four(d['gaps']['H29'])}, at `H29`.", FLAT)
        w = d["weighed"]
        self.assertIn(f"v1n's three runs met the defaults' tickets {w['v1n']['met']} times, "
                      f"{w['v1n']['at_the_28']} of them at tickets of the 28. The 24 runs met "
                      f"them {w['all']['met']} times, {w['all']['at_the_28']} of them at tickets "
                      f"of the 28.", FLAT)
        labels = {"v1n": "v1n's three runs", "all": "all 24 runs"}
        for k, row in w.items():
            with self.subTest(weights=k):
                for g in ("Dx", "H29"):
                    self.assertEqual(F(row[g]["gap"]), F(row[g]["n"]) - F(row[g]["i"]))
                cells = " | ".join(four(row[g][x]) for g in ("Dx", "H29") for x in ("i", "n", "gap"))
                self.assertIn(f"| {labels[k]} | {cells} |", PLAN_TEXT)
        self.assertEqual(w["v1n"]["met"],
                         sum(d["impasses_im"][f"im_v1n_r{r}"][1] for r in (1, 2, 3)))

    def test_figure_4(self):
        d = self.d
        c0, c1 = d["case_0"], d["case_1"]
        self.assertIn(f"Case 0 met an impasse in all {c0['impasses']} runs**, at a ticket "
                      f"`{c0['governing'][0]}` governs, and its first call wrote the region whole "
                      f"in {c0['whole']}.", FLAT)
        self.assertEqual(c1["classes"], {"other": c1["impasses"]})
        self.assertEqual(sum(c1["verdicts"].values()), c1["impasses"])
        self.assertEqual(c1["verdicts"][e.UNPLACED], len(c1["unplaced_in"]))
        self.assertIn(f"Case 1 met an impasse in all {c1['impasses']} runs**, at a ticket "
                      f"`{c1['governing'][0]}` governs. Every first call there was classed "
                      f"*other*: born in {c1['verdicts'][e.BORN]}, and unplaced in "
                      f"{run_name(c1['unplaced_in'][0])}.", FLAT)
        t1 = d["ticket_1_asks"]
        self.assertIn("ticket 1 drew six answers an arm.", FLAT)
        for arm in ("i", "n", "e"):
            self.assertEqual(sum(t1[arm].values()), 6)
        n, i, e_ = t1["n"], t1["i"], t1["e"]
        self.assertIn(f"Under `n`: a rule over the space in {n['space']}, a whole draft narrower "
                      f"than the space, *severity 3 or more*, in {n['narrower']}, *other* in "
                      f"{n['other']} and another queue in {n['wrong_queue']}.", FLAT)
        self.assertIn(f"Under `i`: a rule over the space in {i['space']}, *other* in "
                      f"{i['other']} and another queue in {i['wrong_queue']}.", FLAT)
        self.assertIn(f"Under `e`, a rule over the space in {e_['space']}.", FLAT)
        ca, asks = d["catch_all_whole_asks"], d["asks_at_the_defaults"]
        self.assertIn(f"the whole answers were rules over the space in {ca['n'][0]} of "
                      f"{ca['n'][1]} under `n`, and {ca['i'][0]} of {ca['i'][1]} under `i`.", FLAT)
        self.assertEqual((ca["n"][1], ca["i"][1]), (asks["H29"]["n"][0], asks["H29"]["i"][0]))
        t = d["tickets_50_64"]

        def word(k):
            return "none" if k == 0 else str(k)
        self.assertIn(f"At tickets 50 and 64**, which {t['met']['50']} and {t['met']['64']} of the "
                      f"24 runs met at an impasse, `n` drew a rule over the space in "
                      f"{word(t['n']['50'])} and {word(t['n']['64'])} of 6 answers, and `i` in "
                      f"{word(t['i']['50'])} and {word(t['i']['64'])} of 6.", FLAT)

    def test_figure_5(self):
        d = self.d
        lost = d["lost"]
        self.assertEqual(len(lost), 24)
        self.assertEqual(len({r + l for r, l, _, _ in lost.values()}), 1)
        for key, (r, l, u, o) in lost.items():
            with self.subTest(run=key):
                self.assertIn(f"| {run_name(key)} | {four(F(r, r + l))} | {l:,} | {u:,} | "
                              f"{o:,} |", PLAN_TEXT)
        tot = d["lost_totals"]
        self.assertEqual(tot["lost"], sum(v[1] for v in lost.values()))
        self.assertEqual(tot["under_the_eight"], sum(v[2] for v in lost.values()))
        self.assertEqual(tot["defaults_own"], sum(v[3] for v in lost.values()))
        self.assertEqual(tot["runs_with_the_defaults_own"], sum(1 for v in lost.values() if v[3]))
        self.assertEqual(tot["runs_with_the_defaults_own"], 9)
        half = [k for k, v in lost.items() if 2 * v[2] > v[1]]
        self.assertEqual(len(half), tot["more_than_half"])
        self.assertEqual(sorted(set(lost) - set(half)), ["pl_v1b_r1", "wh_v1c_r1"])
        self.assertIn(f"In all, {tot['lost']:,} points lost, {tot['under_the_eight']:,} of them "
                      f"under the eight**, more than half in every run but `PLAN_PLACEMENT.md`'s "
                      f"v1b r1 and `PLAN_WHOLE.md`'s v1c r1. The defaults' own make "
                      f"{tot['defaults_own']:,}, in nine runs.", FLAT)
        self.assertEqual(tot["catch_alls_own"], 0)
        self.assertIn("**`H29`'s own points were decided right in every run.**", FLAT)
        held = d["held"]
        self.assertEqual(d["the_eight"], sorted(set(held["H08"]) | set(held["H28"]),
                                                key=lambda h: int(h[1:])))
        self.assertIn("**The eight** are `H01`, the security keyword at business and enterprise "
                      "accounts; `H04` and `H05`, the rarest queue's; `H06`, severity 1 at "
                      "business accounts; `H07`, severity 1 on the API; and `H09`, `H13` and "
                      "`H14`, the account managers'.", FLAT)
        self.assertIn(f"Together they govern {d['the_eight_govern']:,} points.", FLAT)

    def test_figure_6(self):
        d = self.d

        def at(first, after):
            return "—" if first is None else f"case {first}, {after}"
        aft = d["after_the_first"]
        for key, (imp, f08, a08, f28, a28, either, after1) in aft.items():
            with self.subTest(run=key):
                self.assertEqual(imp, d["impasses_im"][key][0])
                self.assertIn(f"| {run_name(key)} | {imp} | {at(f08, a08)} | {at(f28, a28)} | "
                              f"{either} | {after1} |", PLAN_TEXT)
        tot = d["after_the_first_totals"]
        v = tot["v1n"]
        self.assertEqual(v, [sum(aft[f"im_v1n_r{r}"][5] for r in (1, 2, 3)),
                             sum(aft[f"im_v1n_r{r}"][0] for r in (1, 2, 3))])
        self.assertIn(f"Over the 24 runs, {tot['either']} of {tot['impasses']} impasses**, at "
                      f"most {tot['most_in_a_run']} in a run; in v1n's three, {v[0]} of {v[1]}.",
                      FLAT)
        lo, hi = tot["after_case_1"]
        self.assertIn(f"**After case 1 the runs met {lo} to {hi} impasses.**", FLAT)

    def test_figures_7_8_and_9(self):
        d = self.d
        o = d["oncall"]
        self.assertEqual(o["IMPASSE"], 0)
        self.assertIn(f"In the 24 runs the {sum(o.values())} escalations at the tickets `H04` "
                      f"and `H05` govern were {o['ERROR']} reported errors and {o['CONFLICT']} "
                      f"conflicts, and no impasse.", FLAT)
        g, held = d["groups_of_rules"], d["held"]
        self.assertEqual(g["many"], list(plan.DEFAULTS))
        self.assertIn("**Few, one to three**: " + ", ".join(f"`{r}`" for r in g["few"][:-1])
                      + f" and `{g['few'][-1]}`.", FLAT)
        self.assertEqual(held["H08"], ["H04", "H05", "H06", "H07"])
        self.assertIn("`H08`, severity 1 to `T2_TECHNICAL`, holds `H04` to `H07`", FLAT)
        self.assertIn(f"`H27`, severity 2 or less to `T2_TECHNICAL`, holds {len(held['H27'])};",
                      FLAT)
        self.assertEqual(held["H28"], ["H01", "H04", "H05", "H06", "H09", "H13", "H14"])
        self.assertIn("`H28`, business and enterprise accounts to `T1_GENERAL`, holds `H01`, "
                      "`H04` to `H06`, `H09`, `H13` and `H14`", FLAT)
        self.assertIn(f"holds all {len(held['H29'])} rules of other queues.", FLAT)
        self.assertEqual(len(held["H29"]), 26)
        c, gov = d["crosses"], d["governed"]
        self.assertEqual((c["H29"], gov["H27"]), (0, 0))
        self.assertIn(f"`H08` {c['H08']}, `H27` {c['H27']}, `H28` {c['H28']} and `H29` none.",
                      FLAT)
        self.assertIn(f"`H08` {gov['H08']:,}, `H28` {gov['H28']:,} and `H29` {gov['H29']:,}. "
                      f"`H27` governs none.", FLAT)
        self.assertTrue(d["held_listed_first"])
        self.assertIn("**Every rule of another queue that a listed rule holds comes before it in "
                      "the list.**", FLAT)
        tg = d["tickets_by_group"]
        self.assertEqual(sum(tg.values()), 136)
        self.assertEqual(tg["many"], d["asks_at_the_defaults"]["Dx"]["tickets"]
                         + d["asks_at_the_defaults"]["H29"]["tickets"])
        self.assertIn(f"{tg['many']} governed by a rule of the many, {tg['few']} by one of the "
                      f"few, and {tg['none']} by one that holds none.", FLAT)
        sched = d["schedule"]
        order = ", ".join(f"{a} r{r}" for a, r in sched[:-1]) + f" and {sched[-1][0]} r{sched[-1][1]}"
        self.assertIn(f"`ORDER_SEED = 163` draws {sched[0][0]} first, so the order is {order}.",
                      FLAT)


class TestTheGateCountsEverySignature(unittest.TestCase):

    def test_every_line_is_counted_and_one_is_needed(self):
        signed = "**Signed by Sergi: Sergi Parpal (date: 2026-12-05)**\n"
        blank = "**Signed by Sergi: ________ (date: ________)**\n"
        cases = ((blank, False), (signed, True), (signed + blank, False),
                 (signed * 2, True), (blank + signed, False),
                 ("no signature line at all\n", False))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "PLAN.md"
            for text, ok in cases:
                path.write_text(text)
                with self.subTest(text=text):
                    self.assertEqual(plan.gate_signature(path)["passes"], ok)
            self.assertFalse(plan.gate_signature(Path(d) / "absent.md")["passes"])

    def test_the_plan_carries_its_one_signature_line(self):
        """§0's, and no other. Whether it is filled in is not pinned: a test
        that pinned a draft's blank line would fail at the signature."""
        self.assertEqual(plan.gate_signature(REPO / "PLAN_MISSING.md")["found"],
                         plan.MIN_SIGNATURES)

    def test_the_gate_reads_this_plan(self):
        self.assertEqual(plan.PLAN, Path("PLAN_MISSING.md"))
        self.assertEqual(plan.gate_signature()["source"], "PLAN_MISSING.md")


# ---------------------------------------------------------------------------
# 2. The sentence's paragraph
# ---------------------------------------------------------------------------

class TestTheSentence(unittest.TestCase):

    def test_it_is_plan_defaults_arm_n_byte_for_byte(self):
        self.assertEqual(protocol.SENTENCE_BASE, dprompts.PARAGRAPHS["n"])
        self.assertEqual(protocol.NOTICE_BASE, iprotocol.NOTICE_BASE)
        self.assertEqual(protocol.SENTENCE_BASE, protocol.NOTICE_BASE + protocol.SENTENCE)
        self.assertEqual(protocol.SENTENCE,
                         "Si la regla que falta contiene otras reglas de la lista, escribela "
                         "entera: las\nque caen dentro de ella siguen en pie y le ganan alli sin "
                         "declarar nada.\n")
        self.assertEqual(sha16(protocol.SENTENCE_BASE), plan.SENTENCE_BASE_SHA16)
        self.assertEqual(sha16(protocol.SENTENCE), plan.SENTENCE_SHA16)
        self.assertEqual(sha16(protocol.NOTICE_BASE), plan.NOTICE_BASE_SHA16)
        self.assertEqual(protocol.SENTENCE_BASE.count(protocol.NOTICE_BASE), 1)
        self.assertTrue(protocol.SENTENCE_BASE.isascii()
                        and protocol.SENTENCE_BASE.endswith("\n"))

    def test_it_names_no_queue_and_no_rule(self):
        self.assertTrue(protocol.names_nothing(protocol.SENTENCE_BASE))
        for bad in ("gana a H04", "manda a ONCALL_ESCALATION", "cita R0001"):
            with self.subTest(bad):
                self.assertFalse(protocol.names_nothing(protocol.SENTENCE_BASE + bad))

    def test_the_plan_quotes_it_byte_for_byte(self):
        path = REPO / "PLAN_MISSING.md"
        self.assertTrue(gates.quoted_in_the_plan(protocol.SENTENCE_BASE, path))
        self.assertFalse(gates.quoted_in_the_plan(
            protocol.SENTENCE_BASE.replace("entera", "entero"), path))
        self.assertFalse(gates.quoted_in_the_plan(protocol.SENTENCE_BASE.rstrip("\n"), path))


# ---------------------------------------------------------------------------
# 3. The messages
# ---------------------------------------------------------------------------

class TestTheMessages(unittest.TestCase):

    def setUp(self):
        self.case = case(product="api")
        self.draft = answer(payload(*API))

    def test_no_impasse_gives_v1cs_messages_back(self):
        for sentence in (True, False):
            with self.subTest(sentence=sentence):
                self.assertEqual(protocol.messages_for(self.case, sentence=sentence),
                                 p.messages_for(self.case))
                self.assertEqual(protocol.messages_for(self.case, self.draft, "lista",
                                                       sentence=sentence),
                                 p.messages_for(self.case, self.draft, "lista"))

    def test_an_impasse_is_v1n_one_paragraph_apart_on_both_calls(self):
        for prev, msg in ((None, ""), (self.draft, "lista")):
            with self.subTest(placement=prev is not None):
                ours = protocol.messages_for(self.case, prev, msg, impasse=True)
                theirs = iprotocol.messages_for(self.case, prev, msg, impasse=True)
                self.assertTrue(protocol.apart_by_the_sentence(theirs, ours))
                self.assertEqual(ours[1], {"role": "user",
                                           "content": user_msg(self.case, protocol.SENTENCE_BASE)})
                self.assertEqual([m for k, m in enumerate(ours) if k != 1],
                                 [m for k, m in enumerate(theirs) if k != 1])

    def test_the_sentence_held_off_is_v1n(self):
        for prev, msg in ((None, ""), (self.draft, "lista")):
            with self.subTest(placement=prev is not None):
                self.assertEqual(protocol.messages_for(self.case, prev, msg, impasse=True,
                                                       sentence=False),
                                 iprotocol.messages_for(self.case, prev, msg, impasse=True))
        self.assertEqual(protocol.base_for(True), protocol.SENTENCE_BASE)
        self.assertEqual(protocol.base_for(True, sentence=False), protocol.NOTICE_BASE)
        for sentence in (True, False):
            self.assertEqual(protocol.base_for(False, sentence=sentence), p.BLIND_BASE)

    def test_apart_by_the_sentence_has_teeth(self):
        theirs = iprotocol.messages_for(self.case, self.draft, "lista", impasse=True)
        ours = protocol.messages_for(self.case, self.draft, "lista", impasse=True)
        self.assertTrue(protocol.apart_by_the_sentence(theirs, ours))
        first = ours[1]["content"]
        system = [dict(ours[0], content="otro"), *ours[1:]]
        other = protocol.messages_for(case(product="billing"), self.draft, "lista", impasse=True)
        twice = [ours[0], dict(ours[1], content=first.replace(
            protocol.SENTENCE_BASE, protocol.SENTENCE_BASE + protocol.SENTENCE, 1)), *ours[2:]]
        at_the_end = [ours[0], dict(ours[1], content=theirs[1]["content"] + protocol.SENTENCE),
                      *ours[2:]]
        v1c = p.messages_for(self.case, self.draft, "lista")
        for name, bad in (("system", system), ("ticket", other), ("no sentence", theirs),
                          ("v1c's", v1c), ("short", ours[:3]), ("twice", twice),
                          ("at the end", at_the_end)):
            with self.subTest(name):
                self.assertFalse(protocol.apart_by_the_sentence(theirs, bad))
        self.assertFalse(protocol.apart_by_the_sentence(ours, theirs))

    def test_a_first_message_that_is_not_v1cs_is_refused(self):
        odd = [{"role": "system", "content": "s"}, {"role": "user", "content": "otra cosa"}]
        with mock.patch.object(p, "messages_for", return_value=odd):
            for impasse in (False, True):
                for sentence in (True, False):
                    with self.subTest(impasse=impasse, sentence=sentence), \
                            self.assertRaises(protocol.NotV1c):
                        protocol.messages_for(self.case, impasse=impasse, sentence=sentence)

    def test_the_texts_digests_and_fingerprints(self):
        self.assertEqual(protocol.texts("v1n"), iprotocol.texts("v1n"))
        self.assertEqual(protocol.digests("v1n"), iprotocol.digests("v1n"))
        self.assertEqual(protocol.fingerprint("v1n"), iprotocol.fingerprint("v1n"))
        n, m, c = protocol.digests("v1n"), protocol.digests("v1m"), p.digests()
        self.assertEqual(sorted(m), sorted(n))
        self.assertEqual(sorted(m), sorted([*c, protocol.NOTICE_KEY]))
        for k in c:
            self.assertEqual(m[k], c[k])
        self.assertEqual(m[protocol.NOTICE_KEY], plan.SENTENCE_BASE_SHA16)
        self.assertEqual(n[protocol.NOTICE_KEY], plan.NOTICE_BASE_SHA16)
        t = protocol.texts("v1m")
        body = json.dumps([t[k] for k in sorted(t)], ensure_ascii=False)
        self.assertEqual(protocol.fingerprint("v1m"),
                         hashlib.sha256(body.encode()).hexdigest()[:16])
        self.assertEqual(len({protocol.fingerprint("v1m"), protocol.fingerprint("v1n"),
                              p.fingerprint()}), 3)
        for bad in ("v1c", "v1d"):
            with self.subTest(bad), self.assertRaises(ValueError):
                protocol.texts(bad)


# ---------------------------------------------------------------------------
# 4. The proposer, the escalation, and a loop on a corpus built by hand
# ---------------------------------------------------------------------------

def corpus() -> list[Case]:
    """Case 0 is an impasse on the empty base, which writes the API rule. Case 1
    is an api ticket the API rule decides wrongly, reported under its draw: an
    error escalation, whose draft lies inside the API rule, so no round is sent.
    Case 2 is an impasse whose draft crosses the API rule, so v1c's list holds it
    and a placement round is sent."""
    return [case(product="api"), case(product="api", severity=4),
            case(product="dashboard", severity=1)]


LABELS = [(T2, "H16"), (T3, "H15"), (T3, "H06")]
DRAWS = [0.9, 0.1, 0.9]


def answers() -> list[p.Answer]:
    return [answer(payload(*API)), answer(payload(*API_LOW)), answer(payload(*SEVERE)),
            answer(payload(*SEVERE, beats=["R0001"]))]


def looped(cls, propose, d: Path, name: str, **attrs):
    """The loop under `propose` with a proposer of class `cls`, its attributes
    set from `attrs`, over a live double serving `answers()` in order."""
    live = LiveScript(*answers())
    path = d / f"{name}.partial.jsonl"
    rows, _ = erun.open_partial(path, {"plan": "test", "arm": name})
    prop = cls(live, path, rows)
    for k, v in attrs.items():
        setattr(prop, k, v)
    eng = PriorityEngine(space=MI.space())
    res = pl_loop.run_loop(corpus(), LABELS, eng, prop, F(1, 2), DRAWS, propose=propose,
                           clock=lambda: 0.0)
    prop.flush()
    return gates.as_json(pl_loop.record_of(res, eng)), live.sent, prop


class TestTheProposer(unittest.TestCase):

    def test_the_classes_and_the_escalations(self):
        self.assertEqual(set(protocol.PROPOSERS), set(plan.ARMS))
        self.assertIs(protocol.PROPOSERS["v1n"], iprotocol.Stamped)
        self.assertIs(protocol.PROPOSERS["v1m"], protocol.Stamped)
        self.assertTrue(issubclass(protocol.Stamped, iprotocol.Stamped))
        self.assertTrue(protocol.Stamped.sentence and protocol.Stamped.notice)
        for arm in plan.ARMS:
            self.assertIs(protocol.ESCALATIONS[arm], iprotocol.propose_v1n)
        self.assertIs(protocol.propose_v1n, iprotocol.propose_v1n)

    def test_the_flag_reads_the_cause_alone_and_is_cleared(self):
        seen = []

        def fake(engine, case_, idx, cause, proposer, channels, clock=None):
            seen.append((cause, proposer.impasse))
            if cause == "BOOM":
                raise RuntimeError("boom")
            return {}
        prop = SimpleNamespace(impasse=False)
        escalate = protocol.ESCALATIONS["v1m"]
        with mock.patch.object(pl_protocol, "propose_v1c", side_effect=fake):
            for cause in (plan.IMPASSE, plan.CONFLICT, plan.ERROR):
                escalate(None, case(), 0, cause, prop, [])
                self.assertFalse(prop.impasse)
            with self.assertRaises(RuntimeError):
                escalate(None, case(), 0, "BOOM", prop, [])
            self.assertFalse(prop.impasse)
        self.assertEqual(seen, [(plan.IMPASSE, True), (plan.CONFLICT, False),
                                (plan.ERROR, False), ("BOOM", False)])

    def test_each_arm_sends_its_own_messages(self):
        c, draft = case(product="api"), answer(payload(*API))
        with tempfile.TemporaryDirectory() as d:
            for arm, impasse, attrs in (("v1n", True, {}), ("v1m", True, {}), ("v1m", False, {}),
                                        ("v1m", True, {"sentence": False}),
                                        ("v1m", True, {"sentence": False, "notice": False})):
                with self.subTest(arm=arm, impasse=impasse, **attrs):
                    live = LiveScript(answer(payload(*API)), answer(payload(*API)))
                    path = Path(d) / f"{arm}_{impasse}_{len(attrs)}.partial.jsonl"
                    rows, _ = erun.open_partial(path, {"plan": "test"})
                    prop = protocol.PROPOSERS[arm](live, path, rows)
                    for k, v in attrs.items():
                        setattr(prop, k, v)
                    prop.impasse = impasse
                    prop.first(c, 0)
                    prop.placement(c, draft, "lista", 0)
                    told = impasse and attrs.get("notice", True)
                    build = (iprotocol.messages_for if arm == "v1n" or "sentence" in attrs
                             else protocol.messages_for)
                    self.assertEqual(live.sent, [build(c, impasse=told),
                                                 build(c, draft, "lista", impasse=told)])
                    self.assertEqual(prop.notice_at, [0] if told else [])

    def test_a_loop_gives_the_same_record_with_the_sentence_at_its_impasses_alone(self):
        v1m, escalate = protocol.PROPOSERS["v1m"], protocol.ESCALATIONS["v1m"]
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            rec_c, sent_c, _ = looped(iprotocol.PROPOSERS["v1c"], iprotocol.ESCALATIONS["v1c"],
                                      d, "v1c")
            rec_n, sent_n, prop_n = looped(protocol.PROPOSERS["v1n"], protocol.ESCALATIONS["v1n"],
                                           d, "v1n")
            rec_m, sent_m, prop_m = looped(v1m, escalate, d, "v1m")
            rec_0, sent_0, prop_0 = looped(v1m, escalate, d, "m0", sentence=False)
            rec_00, sent_00, prop_00 = looped(v1m, escalate, d, "m00", sentence=False,
                                              notice=False)
        for name, rec in (("v1c", rec_c), ("v1n", rec_n), ("no sentence", rec_0),
                          ("no notice", rec_00)):
            with self.subTest(name):
                self.assertEqual(rec_m, rec)
        self.assertEqual(sent_0, sent_n)
        self.assertEqual(sent_00, sent_c)
        self.assertEqual([x["kind"] for x in rec_m["escalations"]],
                         [plan.IMPASSE, plan.ERROR, plan.IMPASSE])
        self.assertEqual([len(m) for m in sent_m], [2, 2, 2, 4])   # a round at case 2 alone
        self.assertEqual((prop_m.notice_at, prop_n.notice_at, prop_0.notice_at,
                          prop_00.notice_at), ([0, 2], [0, 2], [0, 2], []))
        told = [True, False, True, True]             # the calls of cases 0, 1, 2 and 2
        for theirs, ours, plain, t in zip(sent_n, sent_m, sent_c, told):
            if t:
                self.assertTrue(protocol.apart_by_the_sentence(theirs, ours))
            else:
                self.assertEqual(ours, theirs)
                self.assertEqual(ours, plain)
        self.assertEqual([r["action"] for r in rec_m["rules"]], [T2, T3, T3])
        self.assertEqual(rec_m["escalations"][2]["listed"], ["R0001"])

    def test_the_proposers_path_names_no_policy(self):
        for rel in ("missing/protocol.py", "missing/run.py", "missing/plan.py"):
            tree = ast.parse((REPO / rel).read_text())
            names = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    names |= {a.name for a in node.names}
                elif isinstance(node, ast.ImportFrom):
                    names |= {node.module or ""} | {a.name for a in node.names}
            with self.subTest(rel):
                self.assertFalse({n for n in names for bad in (
                    "hidden_policy", "HIDDEN_DSL", "ceiling_check", "hidden_priority",
                    "rung4") if bad in n})

    def test_no_comparison_with_the_label_on_the_proposers_path(self):
        found = []
        for rel in ("missing/run.py", "missing/protocol.py", "missing/plan.py"):
            tree = ast.parse((REPO / rel).read_text())
            for node in ast.walk(tree):
                if isinstance(node, ast.Compare) and any(
                        isinstance(n, ast.Name) and n.id in ("truth", "trule", "labels")
                        for x in (node.left, *node.comparators) for n in ast.walk(x)):
                    found.append((rel, ast.unparse(node)))
        self.assertEqual(found, [])
        self.assertTrue(gates.no_label_on_the_proposers_path()["passes"])


# ---------------------------------------------------------------------------
# 5. The resume
# ---------------------------------------------------------------------------

class TestTheResume(unittest.TestCase):

    def test_a_resumed_v1m_record_keeps_each_calls_own_seconds_and_hour(self):
        header = {"plan": "test"}
        corp, labels = [case(product="api"), case()], [(T2, "H16"), (T1, "H29")]
        catch_all = payload(T1, ("severity", "gte", 1))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.partial.jsonl"
            rows, _ = erun.open_partial(path, header)
            live = protocol.Stamped(LiveScript(e.ProposalFailed("no parse", "stop", 3, []),
                                               answer(catch_all)),
                                    path, rows, clock=iter([0.0, 7.5, 10.0, 52.0]).__next__)
            asked = pl_loop.run_loop(corp, labels, PriorityEngine(space=MI.space()), live,
                                     F(1, 2), [0.1, 0.9], propose=protocol.propose_v1n,
                                     clock=itertools.count(0.0, 5.0).__next__)
            live.flush()
            kept = [json.loads(x) for x in path.read_text().splitlines()[1:]]
            self.assertTrue(all(r.get("kept_at") for r in kept))
            rows, resumed = erun.open_partial(path, header)
            self.assertTrue(resumed)
            again = protocol.Stamped(LiveScript(), path, rows)
            served = pl_loop.run_loop(corp, labels, PriorityEngine(space=MI.space()), again,
                                      F(1, 2), [0.1, 0.9], propose=protocol.propose_v1n,
                                      clock=itertools.count(0.0, 0.01).__next__)
        for res, seconds in ((asked, [5.0, 5.0]), (served, [7.5, 42.0])):
            with self.subTest(seconds=seconds):
                calls = [esc.calls[0] for esc in res.loop.escalations]
                self.assertEqual([c["seconds"] for c in calls], seconds)
        self.assertEqual(live.notice_at, again.notice_at)
        self.assertEqual(again.notice_at, [0, 1])

    def test_a_stored_answer_is_served_only_under_the_request_it_was_paid_for(self):
        """A partial file's rows carry their request's digest: v1m at an impasse
        cannot be served an answer v1n's request paid for, and is served its own."""
        c = case(product="api")
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.partial.jsonl"
            rows, _ = erun.open_partial(path, {"plan": "test"})
            paid = iprotocol.Stamped(LiveScript(answer(payload(*API))), path, rows)
            paid.impasse = True
            paid.first(c, 0)
            rows, _ = erun.open_partial(path, {"plan": "test"})
            prop = protocol.Stamped(LiveScript(), path, rows)
            prop.impasse = True
            with self.assertRaises(erun.Desync):
                prop.first(c, 0)
            path = Path(d) / "y.partial.jsonl"
            rows, _ = erun.open_partial(path, {"plan": "test"})
            paid = protocol.Stamped(LiveScript(answer(payload(*API))), path, rows)
            paid.impasse = True
            got = paid.first(c, 0)
            rows, _ = erun.open_partial(path, {"plan": "test"})
            again = protocol.Stamped(LiveScript(), path, rows)   # asked, it would raise
            again.impasse = True
            self.assertEqual(again.first(c, 0).payload, got.payload)
            self.assertEqual(again.notice_at, [0])

    def test_a_partial_under_the_other_arm_or_other_draws_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.partial.jsonl"
            mine = run.protocol_header("v1m", plan.N, "v1m_r1", 1)
            erun.open_partial(path, mine)
            for other in (run.protocol_header("v1n", plan.N, "v1m_r1", 1),
                          run.protocol_header("v1m", plan.N, "v1m_r1", 2)):
                self.assertNotEqual(other, mine)
                with self.assertRaises(SystemExit):
                    erun.open_partial(path, other)

    def test_the_header_names_the_plan_the_pin_the_protocol_and_the_texts(self):
        h = run.protocol_header("v1m", plan.N, "v1m_r2", 2)
        self.assertEqual((h["plan"], h["protocol"], h["arm"], h["provider"]),
                         ("PLAN_MISSING.md", "v1m", "v1m", plan.PROVIDER))
        self.assertEqual(h["texts_sha16"], protocol.digests("v1m"))
        self.assertEqual(h["fingerprint"], protocol.fingerprint("v1m"))
        self.assertEqual(h["draws_seed"], "PLAN_CHANNEL/channel/97/r2")
        n = run.protocol_header("v1n", plan.N, "v1n_r2", 2)
        theirs = im_run.protocol_header("v1n", plan.N, "v1n_r2", 2)
        self.assertEqual(theirs["plan"], "PLAN_IMPASSE.md")
        self.assertEqual({k: v for k, v in n.items() if k != "plan"},
                         {k: v for k, v in theirs.items() if k != "plan"})
        self.assertEqual({k for k in h if h[k] != n[k]},
                         {"protocol", "arm", "run", "fingerprint", "texts_sha16"})
        self.assertEqual(run.notice_text("v1m"), protocol.SENTENCE_BASE)
        self.assertEqual(run.notice_text("v1n"), protocol.NOTICE_BASE)
        with self.assertRaises(ValueError):
            run.notice_text("v1c")

    def test_the_loop_does_not_swallow_an_outage(self):
        class Refused:
            name = "refused"
            impasse = False

            def first(self, case, idx):
                raise p.RateLimited("refused")

        with self.assertRaises(p.RateLimited):
            pl_loop.run_loop([case()], [(T1, "H29")], PriorityEngine(space=MI.space()),
                             Refused(), F(1, 2), [0.3], propose=protocol.propose_v1n)


# ---------------------------------------------------------------------------
# 6. Nothing unsigned, and the order of events
# ---------------------------------------------------------------------------

def fake_checks(passes: bool = True) -> gates.Checks:
    g = {"passes": passes}
    return gates.Checks(g1=g, g2=g, g3=g, g4=SIGNED)


def stage_a(d: Path, **over) -> None:
    refs = {"fingerprints": {a: protocol.fingerprint(a) for a in plan.ARMS},
            "schedule": [list(x) for x in plan.schedule()],
            "streams": {n: {"seed": plan.draw_seed(n), "sha16": plan.draws_digest(n)}
                        for n in plan.STREAMS}}
    refs.update(over)
    (d / "sample.json").write_text(json.dumps({"references": refs}))


class TestNothingIsBuiltOrWrittenUnsigned(unittest.TestCase):

    def refuses(self, main, argv):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             mock.patch.object(gates, "run_checks",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch.object(pl_protocol, "Asker",
                               side_effect=AssertionError("asker built")) as asker, \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write:
            with self.assertRaises(SystemExit):
                main(argv)
        for m in (checks, asker, fetch, write):
            m.assert_not_called()

    def test_stage_b_refuses_before_anything(self):
        self.refuses(run.main, ["--smoke"])
        for arm, rep in plan.schedule():
            with self.subTest(arm=arm, rep=rep):
                self.refuses(run.main, ["--arm", arm, "--rep", str(rep)])

    def test_the_free_writers_refuse_too(self):
        self.refuses(sample.main, [])
        self.refuses(score.main, [])

    def test_the_dry_runs_build_no_client_need_no_key_and_write_nothing(self):
        with mock.patch.dict(os.environ), TempOut(), \
             mock.patch.object(gates, "run_checks", return_value=fake_checks()), \
             mock.patch.object(gates, "report"), \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(pl_protocol, "Asker",
                               side_effect=AssertionError("asker built")) as asker, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             mock.patch("builtins.print"):
            os.environ.pop("OPENROUTER_API_KEY", None)
            for main in (run.main, sample.main, score.main):
                with self.subTest(main.__module__):
                    self.assertEqual(main(["--dry-run"]), 0)
        for m in (fetch, asker, write):
            m.assert_not_called()

    def test_a_failed_check_fails_the_dry_run(self):
        with TempOut(), mock.patch.object(gates, "run_checks", return_value=fake_checks(False)), \
             mock.patch.object(gates, "report"), mock.patch("builtins.print"):
            for main in (run.main, sample.main, score.main):
                with self.subTest(main.__module__):
                    self.assertEqual(main(["--dry-run"]), 1)

    def test_a_run_refuses_before_the_key_without_what_comes_before_it(self):
        first_arm, first_rep = plan.schedule()[0]
        with TempOut() as d, \
             mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(gates, "run_checks",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch("builtins.print"):
            for argv in (["--smoke"], ["--arm", first_arm, "--rep", str(first_rep)]):
                with self.subTest(argv), self.assertRaises(SystemExit):
                    run.main(argv)           # no Stage A record
            stage_a(d)
            self.assertTrue(run.sample_check()[0])
            with self.assertRaises(SystemExit):
                run.main(["--arm", first_arm, "--rep", str(first_rep)])   # no smoke record
        fetch.assert_not_called()
        checks.assert_not_called()

    def test_a_stage_a_record_under_another_schedule_draws_or_texts_is_refused(self):
        with TempOut() as d:
            for over in ({"schedule": [["v1n", 1]]},
                         {"streams": {"r1": {"seed": "x", "sha16": "y"}}},
                         {"fingerprints": {"v1n": protocol.fingerprint("v1n"), "v1m": "0" * 16}}):
                stage_a(d, **over)
                with self.subTest(over=list(over)):
                    self.assertFalse(run.sample_check()[0])

    def test_the_turn(self):
        with TempOut():
            (first_arm, _), (second_arm, _) = plan.schedule()[:2]
            self.assertTrue(run.turn_check(first_arm, 1)[0])
            self.assertFalse(run.turn_check(second_arm, 1)[0])
            plan.run_path(first_arm, 1).write_text("{}")
            self.assertTrue(run.turn_check(second_arm, 1)[0])
            self.assertEqual(run.next_run(), (second_arm, 1))

    def test_what_stage_a_did_not_get_back_is_named(self):
        refs = {"drafting": {"as_declared": {"case_0": True, "lost": False}},
                "schedule_as_declared": False}
        self.assertEqual(sample.not_back(refs), ["drafting lost", "schedule"])
        refs = {"drafting": {"as_declared": {"case_0": True}}, "schedule_as_declared": True}
        self.assertEqual(sample.not_back(refs), [])


# ---------------------------------------------------------------------------
# 7. The smoke check
# ---------------------------------------------------------------------------

REFUSED = {"provider": None, "reasoning_tokens": None, "finish_reason": None,
           "error": plan.RATE_LIMITED}
SMOKE_DRAWS = plan.draws("smoke")[:plan.SMOKE_N]


def smoke_rows() -> list[dict]:
    rows = [{"idx": i, "outcome": "ACTION", "cause": None, "reported": None,
             "draw": SMOKE_DRAWS[i], "predicted": T1, "truth": T1, "engine_action": None}
            for i in range(plan.SMOKE_N)]
    rows[0].update(outcome="IMPASSE", cause="IMPASSE")
    told = next(i for i in range(1, plan.SMOKE_N) if SMOKE_DRAWS[i] < 0.5)
    quiet = next(i for i in range(1, plan.SMOKE_N) if SMOKE_DRAWS[i] >= 0.5)
    rows[told].update(cause="ERROR", reported=True, engine_action=T1, predicted=T2, truth=T2)
    rows[quiet].update(reported=False, truth=T2)
    return rows


def smoke_record(**over) -> dict:
    attempt = {"provider": plan.PROVIDER_NAME, "reasoning_tokens": 300, "finish_reason": "stop"}
    calls = [{"round": 0, "failure": None, "call_attempts": [dict(attempt)]},
             {"round": 1, "failure": None, "call_attempts": [dict(attempt)]}]
    rec = {**run.protocol_header(plan.SMOKE_ARM, plan.SMOKE_N, "smoke", None),
           "base_text": p.BLIND_BASE, "notice_text": protocol.SENTENCE_BASE, "notice_at": [0],
           "metrics": {"n_rules": 1},
           "escalations": [{"idx": 0, "kind": "IMPASSE", "calls": calls},
                           {"idx": 5, "kind": "ERROR",
                            "calls": [{"round": 0, "failure": None,
                                       "call_attempts": [dict(attempt)]}]}],
           "records": smoke_rows()}
    rec.update(over)
    return rec


class TestTheSmokeCheck(unittest.TestCase):

    def check(self, rec) -> tuple[bool, str]:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "smoke.json"
            path.write_text(json.dumps(rec))
            return run.smoke_check(path)

    def test_a_clean_smoke_run_passes(self):
        ok, why = self.check(smoke_record())
        self.assertTrue(ok, why)
        self.assertIn("1 placements answered", why)
        self.assertIn("the sentence sent at the impasses alone", why)

    def test_attempts_refused_for_the_rate_are_counted_and_not_read(self):
        rec = smoke_record()
        rec["escalations"][0]["calls"][0]["call_attempts"][:0] = [REFUSED, REFUSED]
        ok, why = self.check(rec)
        self.assertTrue(ok)
        self.assertIn("2 refused for the rate", why)

    def test_each_failure(self):
        bad = smoke_record()
        bad["escalations"][0]["calls"][0]["call_attempts"][0]["provider"] = "Baidu"
        quiet = smoke_record()
        quiet["escalations"][0]["calls"][1]["call_attempts"][0]["reasoning_tokens"] = 0
        cut = smoke_record()
        cut["escalations"][0]["calls"][0]["call_attempts"][0]["finish_reason"] = "length"
        unplaced = smoke_record()
        unplaced["escalations"][0]["calls"] = unplaced["escalations"][0]["calls"][:1]
        lost = smoke_record(records=smoke_rows()[:-1])
        other = smoke_record(protocol="v1n")
        texts = smoke_record(texts_sha16=protocol.digests("v1n"))
        no_text = smoke_record(notice_text=None)
        no_sentence = smoke_record(notice_text=protocol.NOTICE_BASE)
        wrong_base = smoke_record(base_text=protocol.SENTENCE_BASE)
        everywhere = smoke_record(notice_at=[0, 5])
        nowhere = smoke_record(notice_at=[])
        no_impasse = smoke_record(notice_at=[])
        no_impasse["escalations"][0]["kind"] = "CONFLICT"
        unborn = smoke_record(metrics={"n_rules": 0})
        for name, rec in (("elsewhere", bad), ("did not reason", quiet), ("cut", cut),
                          ("no placement", unplaced), ("rows", lost), ("protocol", other),
                          ("v1n's texts", texts), ("no notice text", no_text),
                          ("the notice without the sentence", no_sentence),
                          ("base text", wrong_base), ("sentence at an error", everywhere),
                          ("sentence missing", nowhere), ("no impasse", no_impasse),
                          ("no rule", unborn)):
            with self.subTest(name):
                self.assertFalse(self.check(rec)[0])


# ---------------------------------------------------------------------------
# 8. The request
# ---------------------------------------------------------------------------

class DeepInfraReasons(OpenRouterShapedClient):
    PROVIDER = "DeepInfra"


class TestTheRequest(unittest.TestCase):

    def test_both_arms_send_plan_placements_request(self):
        msgs = protocol.messages_for(case(), impasse=True)
        holder = SimpleNamespace(model=plan.MODEL)
        for attempt in (0, 1):
            got = [pl_protocol.request_with(plan.PROVIDER, plan.MODEL, arm, msgs, attempt)
                   for arm in plan.ARMS]
            self.assertEqual(got[0], got[1])
            theirs = p.Asker.request(holder, "v1b", msgs, attempt)
            self.assertEqual(got[0]["extra_body"]["provider"], plan.PROVIDER)
            got[0]["extra_body"]["provider"] = theirs["extra_body"]["provider"]
            self.assertEqual(got[0], theirs)
        self.assertTrue(gates.requests()["passes"])

    def test_the_asker_sends_the_sentence_and_the_pin_through_the_sdk(self):
        client = DeepInfraReasons(FixedResponses(json.dumps(payload(*API))))
        with fake_sdk(openai=client):
            live = p.Live(pl_protocol.Asker(sleep=lambda s: None))
            live.ask(protocol.messages_for(case(), impasse=True))
        (req,) = client.peticiones
        self.assertEqual(req["extra_body"]["provider"], plan.PROVIDER)
        self.assertEqual(req["extra_body"]["reasoning"], {"effort": "high"})
        self.assertEqual((req["temperature"], req["max_tokens"]), (0, 16000))
        self.assertEqual(req["response_format"], {"type": "json_object"})
        self.assertTrue(req["messages"][1]["content"].startswith(protocol.SENTENCE_BASE))


# ---------------------------------------------------------------------------
# 9. The statistics, and Stage C's terms
# ---------------------------------------------------------------------------

def drafts(*rows) -> list[dict]:
    """Drafts built by hand: (cause, governing, class, verdict)."""
    return [{"idx": i, "cause": c, "governing": g, "group": references.group_of(g),
             "class": k, "verdict": v} for i, (c, g, k, v) in enumerate(rows)]


I, C, E = plan.IMPASSE, plan.CONFLICT, plan.ERROR
REFUSED_DRAFT = {"action": T1, "conditions": [{"attr": "severity", "op": "gt", "value": 1}]}


class TestTheStatistics(unittest.TestCase):

    def setUp(self):
        self.ds = drafts((I, "H08", "whole", e.BORN), (I, "H28", "cut_by_one", e.BORN),
                         (I, "H27", "wrong_queue", e.BORN), (I, "H29", "whole", e.UNPLACED),
                         (I, "H29", "other", e.BORN), (I, "H29", "no_rule", e.REJECTED),
                         (I, "H16", "whole", e.BORN), (C, "H08", "whole", e.BORN),
                         (E, "H28", "whole", e.BORN), (I, "H28", "whole", e.REJECTED))

    def test_whole_x_reads_the_crossing_defaults_impasses_alone(self):
        self.assertEqual(references.at_the_crossing(self.ds), [2, 3])
        self.assertEqual(references.share(references.at_the_crossing(self.ds)), F(2, 3))

    def test_whole_29_reads_the_catch_alls_impasses_alone(self):
        self.assertEqual(references.at_the_catch_all(self.ds), [1, 2])
        self.assertIsNone(references.share(references.at_the_catch_all(
            drafts((I, "H29", "no_rule", e.REJECTED), (C, "H29", "whole", e.BORN)))))

    def test_born_d_reads_the_whole_drafts_at_the_defaults_impasses(self):
        self.assertEqual([d["idx"] for d in references.whole_defaults(self.ds)], [0, 3, 9])
        self.assertEqual(references.born_at_the_defaults(self.ds), [1, 3])
        self.assertEqual(references.born_at_the_defaults(drafts((I, "H16", "whole", e.BORN))),
                         [0, 0])

    def test_whole_i_and_its_readings_by_rule_and_cause(self):
        self.assertEqual(references.whole_i(self.ds), F(4, 6))
        self.assertIsNone(references.whole_i(drafts((I, "H16", "wrong_queue", e.BORN))))
        self.assertEqual(references.at_the_defaults_by_rule(self.ds),
                         {"H08": [1, 1], "H28": [1, 2], "H29": [1, 2]})
        self.assertEqual(references.whole_i_by_rule(self.ds),
                         {"H08": [1, 1], "H16": [1, 1], "H27": [0, 0], "H28": [1, 2],
                          "H29": [1, 2]})
        self.assertEqual(references.by_cause(self.ds), {I: [4, 6], C: [1, 1], E: [1, 1]})

    def test_impasses_count_the_records_causes(self):
        rec = {"escalations": [{"kind": I}, {"kind": E}, {"kind": I}, {"kind": C}]}
        self.assertEqual(references.impasses(rec), 2)

    def test_classable_strips_the_refused_conditions_and_nothing_else(self):
        ok = {"round": 0, "failure": None, "payload": payload(*API)}
        bad = {"round": 0, "failure": None, "payload": dict(REFUSED_DRAFT)}
        placed = {"round": 1, "failure": None, "payload": dict(REFUSED_DRAFT)}
        rec = {"escalations": [{"idx": 0, "kind": I, "calls": [ok]},
                               {"idx": 2, "kind": I, "calls": [bad, placed]},
                               {"idx": 3, "kind": E, "calls": []}]}
        before = json.dumps(rec, sort_keys=True)
        got = references.classable(rec)
        self.assertEqual(json.dumps(rec, sort_keys=True), before)
        self.assertIs(got["escalations"][0], rec["escalations"][0])
        self.assertIs(got["escalations"][2], rec["escalations"][2])
        self.assertEqual(got["escalations"][1]["calls"][0]["payload"],
                         {**REFUSED_DRAFT, "conditions": []})
        self.assertEqual(got["escalations"][1]["calls"][1]["payload"]["conditions"], [])
        self.assertEqual(references.refused_drafts(rec), [[2, 0], [2, 1]])
        clean = {"escalations": [{"idx": 0, "kind": I, "calls": [ok]}]}
        self.assertIs(references.classable(clean), clean)
        self.assertEqual(references.refused_drafts(clean), [])

    def test_a_refused_draft_and_an_empty_object_are_classed_no_rule(self):
        """§6.21: read without `classable`, the classifier raises on an operator
        the DSL refuses, before the `except` that would class it."""
        rec = {"escalations": [
            {"idx": 0, "kind": I, "verdict": e.REJECTED,
             "calls": [{"round": 0, "failure": None, "payload": dict(REFUSED_DRAFT)}]},
            {"idx": 1, "kind": I, "verdict": e.UNPLACED,
             "calls": [{"round": 0, "failure": None, "payload": {}}]}]}
        got = references.drafts_of(rec)
        self.assertEqual([(d["idx"], d["class"], d["cause"]) for d in got],
                         [(0, "no_rule", I), (1, "no_rule", I)])
        self.assertEqual(references.counted(got), [0, 0])
        with self.assertRaises(AssertionError):
            IR.drafts_of(rec)

    def test_empty_objects_by_cause_and_round(self):
        rec = {"escalations": [
            {"idx": 0, "kind": I, "calls": [{"round": 0, "failure": None, "payload": {}},
                                            {"round": 1, "failure": None, "payload": {}}]},
            {"idx": 3, "kind": E, "calls": [{"round": 0, "failure": None, "payload": {}}]},
            {"idx": 4, "kind": I, "calls": [{"round": 0, "failure": "RuntimeError",
                                             "payload": None}]},
            {"idx": 5, "kind": C, "calls": [{"round": 0, "failure": None,
                                             "payload": payload(*API)}]}]}
        self.assertEqual(references.empty_objects(rec), {E: {"0": 1}, I: {"0": 1, "1": 1}})


def runs_of(**arms) -> dict[str, list[dict]]:
    """Runs built by hand: (space, impasses, whole_X counts, whole_29 counts,
    born_D counts)."""
    out = {a: [] for a in plan.ARMS}
    for a, rows in arms.items():
        out[a] = [{"space": s, "impasses": n, "whole_X_counts": x, "whole_29_counts": c29,
                   "born_D_counts": b, "rep": k, "rebuilt": True, "calls_as_recorded": True}
                  for k, (s, n, x, c29, b) in enumerate(rows, start=1)]
    return out


RUNS = dict(v1n=[("47/50", 17, [1, 4], [0, 2], [1, 1]),
                 ("93/100", 19, [0, 3], [0, 1], [1, 1]),
                 ("49/50", 18, [1, 5], [0, 1], [1, 1])],
            v1m=[("24/25", 12, [1, 4], [1, 2], [2, 2]),
                 ("19/20", 14, [1, 3], [0, 1], [1, 2]),
                 ("99/100", 10, [3, 5], [0, 1], [3, 3])])


class TestStageC(unittest.TestCase):

    def test_the_lines_are_exact_on_every_side(self):
        tiny = F(1, 10 ** 9)
        self.assertTrue(score.holds("MS-a", F(1, 5)))
        self.assertFalse(score.holds("MS-a", F(1, 5) - tiny))
        self.assertFalse(score.holds("MS-b", F(1, 5)))       # strictly below
        self.assertTrue(score.holds("MS-b", F(1, 5) - tiny))
        self.assertTrue(score.holds("MS-c", F(1, 100)))
        self.assertFalse(score.holds("MS-c", F(1, 100) - tiny))
        self.assertTrue(score.holds("MS-d", F(1, 40)))
        self.assertFalse(score.holds("MS-d", F(1, 40) + tiny))
        self.assertTrue(score.holds("MS-e", F(3, 4)))
        self.assertFalse(score.holds("MS-e", F(3, 4) + tiny))
        self.assertTrue(score.holds("MS-f", F(3, 4)))
        self.assertFalse(score.holds("MS-f", F(3, 4) - tiny))

    def test_medians_ratios_and_the_arms_that_thin_them(self):
        runs = runs_of(**RUNS)
        c = score.row("MS-c", runs)                       # 24/25 - 47/50
        self.assertEqual((c["verdict"], F(c["value"]["fraction"])), (score.HOLDS, F(1, 50)))
        # v1n's 49/50 in its median's place reads -1/50; v1m's 19/20 reads 1/100 exactly,
        # which holds.
        self.assertEqual((c["thin"], c["thin_by"]), (True, ["v1n"]))
        d = score.row("MS-d", runs)                       # 47/50 - 24/25
        self.assertEqual((d["verdict"], F(d["value"]["fraction"])), (score.HOLDS, -F(1, 50)))
        self.assertEqual((d["thin"], d["thin_by"]), (False, []))   # 49/50 - 24/25 is 1/50
        e_ = score.row("MS-e", runs)                      # 12/18
        self.assertEqual((e_["verdict"], F(e_["value"]["fraction"])), (score.HOLDS, F(2, 3)))
        self.assertEqual(e_["thin_by"], ["v1m"])          # v1m's 14 reads 7/9
        self.assertEqual(e_["per_run"], {"v1n": ["17", "19", "18"], "v1m": ["12", "14", "10"]})

    def test_pooled_shares_and_the_arms_that_thin_them(self):
        runs = runs_of(**RUNS)
        a = score.row("MS-a", runs)                       # 5/12 - 2/12
        self.assertEqual((a["verdict"], F(a["value"]["fraction"])), (score.HOLDS, F(1, 4)))
        self.assertEqual(a["pooled"], {"v1n": [2, 12], "v1m": [5, 12]})
        self.assertEqual(a["thin_by"], ["v1n", "v1m"])    # without v1n r2, 7/36; v1m r3, 5/42
        self.assertEqual(a["per_run"]["v1m"], [[1, [1, 4]], [2, [1, 3]], [3, [3, 5]]])
        b = score.row("MS-b", runs)                       # 1/4 - 0, not below 1/5
        self.assertEqual((b["verdict"], F(b["value"]["fraction"])), (score.REFUTED, F(1, 4)))
        self.assertEqual(b["thin_by"], ["v1m"])           # without v1m r1, 0
        f = score.row("MS-f", runs)                       # 6/7
        self.assertEqual((f["verdict"], F(f["value"]["fraction"])), (score.HOLDS, F(6, 7)))
        self.assertEqual(f["pooled"], {"v1m": [6, 7]})
        self.assertEqual((f["thin"], f["thin_by"]), (False, []))   # without r3, 3/4 holds

    def test_a_run_that_empties_a_denominator_is_passed_over(self):
        runs = runs_of(v1m=[("1", 10, [0, 0], [0, 0], [0, 0]), ("1", 10, [0, 0], [0, 0], [0, 0]),
                            ("1", 10, [3, 4], [0, 0], [3, 4])])
        f = score.row("MS-f", runs)
        self.assertEqual((f["verdict"], F(f["value"]["fraction"]), f["thin"]),
                         (score.HOLDS, F(3, 4), False))

    def test_thin_both_ways_names_the_rows_two_arms_can_turn(self):
        with mock.patch.object(score, "read_run", side_effect=lambda rec: rec), \
             mock.patch.object(score, "reported", return_value={}):
            got = score.score(runs_of(**RUNS), {"references": {}})
        self.assertEqual(got["MS-g"]["thin_both_ways"], ["MS-a"])
        self.assertEqual(set(got["verdicts"]), set(score.ALL_ROWS))
        self.assertTrue(got["rebuilt_is_the_run"] and got["calls_as_recorded"])

    def test_pairs_read_run_k_of_v1m_against_run_k_of_v1n(self):
        runs = runs_of(**RUNS)
        self.assertEqual(score.paired(runs, "space", lambda x, y: x - y),
                         [[1, str(F(24, 25) - F(47, 50))], [2, str(F(19, 20) - F(93, 100))],
                          [3, str(F(99, 100) - F(49, 50))]])
        self.assertEqual(score.paired(runs, "impasses", lambda x, y: x / y if y else None)[0],
                         [1, str(F(12, 17))])

    def test_every_reason_a_row_has_no_value(self):
        one = runs_of(v1n=[("1", 10, [1, 3], [1, 3], [1, 3])],
                      v1m=[("1", 10, [1, 3], [1, 3], [1, 3])] * 3)
        for rid in ("MS-a", "MS-b", "MS-c", "MS-d", "MS-e"):
            with self.subTest(rid):
                got = score.row(rid, one)
                self.assertEqual(got["verdict"], score.NO_VALUE)
                self.assertIn("fewer than two runs", got["why"])
                self.assertEqual((got["value"], got["thin"], got["thin_by"]), (None, False, []))
        self.assertNotEqual(score.row("MS-f", one)["verdict"], score.NO_VALUE)   # v1m's alone
        zero = runs_of(v1n=[("1", 0, [1, 3], [1, 3], [1, 3])] * 3,
                       v1m=[("1", 10, [1, 3], [1, 3], [1, 3])] * 3)
        got = score.row("MS-e", zero)
        self.assertEqual((got["verdict"], got["why"]),
                         (score.NO_VALUE, "v1n's median impasses(r) is 0"))
        few = runs_of(v1n=[("1", 10, [0, 1], [0, 1], [0, 0])] * 2,
                      v1m=[("1", 10, [1, 1], [0, 1], [1, 1]), ("1", 10, [1, 2], [0, 1], [0, 1])])
        a = score.row("MS-a", few)
        self.assertEqual((a["verdict"], a["pooled"]), (score.NO_VALUE, {"v1n": [0, 2],
                                                                        "v1m": [2, 3]}))
        self.assertIn("['v1n'] with fewer than 3", a["why"])
        self.assertIn("['v1n', 'v1m'] with fewer than 3", score.row("MS-b", few)["why"])
        f = score.row("MS-f", few)
        self.assertEqual((f["verdict"], f["pooled"]), (score.NO_VALUE, {"v1m": [1, 2]}))
        enough = runs_of(v1n=[("1", 10, [0, 1], [0, 1], [0, 0]), ("1", 10, [0, 2], [0, 1], [0, 0])],
                         v1m=[("1", 10, [1, 1], [0, 1], [1, 1]), ("1", 10, [1, 2], [0, 1], [0, 1])])
        self.assertNotEqual(score.row("MS-a", enough)["verdict"], score.NO_VALUE)  # 3 each

    def test_the_rows_read_the_arms_section_0_says(self):
        self.assertEqual({rid: (arms, key) for rid, (arms, key, _) in score.ROWS.items()},
                         {"MS-c": (("v1n", "v1m"), "space"),
                          "MS-d": (("v1n", "v1m"), "space"),
                          "MS-e": (("v1n", "v1m"), "impasses")})
        self.assertEqual({rid: (arms, key) for rid, (arms, key, _) in score.POOLED.items()},
                         {"MS-a": (("v1n", "v1m"), "whole_X_counts"),
                          "MS-b": (("v1n", "v1m"), "whole_29_counts"),
                          "MS-f": (("v1m",), "born_D_counts")})
        self.assertEqual(score.ALL_ROWS, ("MS-a", "MS-b", "MS-c", "MS-d", "MS-e", "MS-f"))
        self.assertEqual(set(score.ALL_ROWS), set(plan.LINES))
        self.assertEqual(set(score.POOLED), set(plan.MINIMA))

    def test_a_row_of_no_value_reads_as_none_in_the_prose_test(self):
        """`PLAN_CAUSE.md`'s lesson: a scorer's word for no value must be one the
        prose test reads. A record built by hand with a row of no value."""
        rec = {"verdicts": {"MS-b": score.verdict("MS-b", None, [], "too few")}}
        self.assertEqual(rec["verdicts"]["MS-b"]["verdict"], "unadjudicable")
        self.assertEqual(prose.verdict(rec["verdicts"]["MS-b"]), prose.NONE)
        self.assertEqual(prose.verdict(score.verdict("MS-a", F(1, 2), [], None)), prose.HOLDS)
        self.assertEqual(prose.verdict(score.verdict("MS-a", F(0), [], None)), prose.REFUTED)


if __name__ == "__main__":
    unittest.main()
