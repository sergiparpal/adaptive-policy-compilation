"""
`PLAN_REPORTED.md`'s instrument, `reported/`. **No figure of the plan**: no test
runs the loop over the corpus, and every ticket, run and record below is built by
hand. The figures §0 declares are recomputed by `RP-g2`, `RP-g3` and Stage A,
never here; what is pinned here is that `DECLARED` is the plan's text.

What is pinned:

  1. §11's constants, the seed, `ONCALL_RULES` and §0's lines with their sides,
     `DECLARED` against §0's text, the schedule, and the gate, which counts every
     signature line, never whether the plan is signed.
  2. The notice's template: its parts' digests, that it is `PLAN_DECIDED.md`'s
     arm `d` filled at that plan's frozen errors, that it names no queue and no
     rule but its two slots, and that the plan quotes it byte for byte.
  3. The decision: read off the engine at a reported error and nowhere else, its
     rule written with no side.
  4. v1r's messages: v1c's with no decision, and v1c's with the one paragraph
     replaced at a reported error, on both calls; a first message that is not
     v1c's refused; the texts' digests and fingerprints of both arms.
  5. v1r's proposer and escalation: **the one bit's route**, the decision handed
     from the cause and the engine alone, nothing at an impasse or a conflict,
     and cleared after every escalation, even one that raised; each arm's class
     sending its own messages; a loop on a corpus built by hand giving the same
     record under both arms, with the notice sent at its reported errors and
     nowhere else, naming the engine's decision.
  6. The resume, `notice_at` rebuilt by it, and that a run cannot resume under
     the other arm or other draws.
  7. Nothing is built, asked or written while the plan is unsigned; the dry runs
     build no client; a run refuses before the key without what must come before
     it; the turn.
  8. The smoke check, with the notice at the reported errors alone.
  9. The request is `PLAN_PLACEMENT.md`'s for both arms, and the SDK double
     receives the notice and the pin.
 10. The statistics on drafts and births built by hand, and Stage C's terms:
     exact lines on every side, medians, `RP-e`'s pooled share and its thin,
     every reason a row has no value, and the word for a row of no value the
     prose test reads.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from harness.domain import Case
from harness.dsl import Condition

from authorship import protocol as e
from authorship import run as erun
from cause import prompts as cprompts
from decided import errors as d_errors
from decided import prompts as d_prompts
from manual import instrument as MI
from placement import loop as pl_loop
from placement import plan as pl_plan
from placement import protocol as pl_protocol
from placement import run as pl_run
from reasoned_loop import protocol as p
from rung2.engine2 import PriorityEngine, Rule2
from rung2.proposers2 import user_msg

from reported import gates, plan, protocol, references, run, sample, score

from tests import test_prose_tables as prose
from tests.doubles import FixedResponses, OpenRouterShapedClient, fake_sdk

REPO = Path(__file__).resolve().parent.parent
F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
SIGNED = {"passes": True, "found": 1, "unsigned": 0, "what": "", "source": ""}
T1, T2, T3 = "T1_GENERAL", "T2_TECHNICAL", "T3_ENGINEERING"
PLAN_TEXT = (REPO / "PLAN_REPORTED.md").read_text()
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
API_RULE = "R0001: SI product eq api ENTONCES T2_TECHNICAL"
DECISION = protocol.Decision(T2, "R0001", (("product", "eq", "api"),))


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

    def test_the_client_and_the_pin_are_plan_placements(self):
        for k in ("MODEL", "PROMPT", "TEMPERATURE", "REASONING", "MAX_TOKENS", "MAX_RETRIES",
                  "CALL_RETRY_WAIT", "RATE_LIMITED", "RATE_LIMIT_WAIT", "PROVIDER",
                  "PROVIDER_NAME", "LEVEL", "SYSTEM_PROMPT_SHA16", "COVERAGE", "N", "SEED",
                  "IMPASSE", "CONFLICT", "ERROR", "CAUSES"):
            with self.subTest(k):
                self.assertEqual(getattr(plan, k), getattr(pl_plan, k))
        self.assertEqual(plan.PROVIDER, {"order": ["deepinfra/fp8"], "allow_fallbacks": False})
        self.assertEqual(plan.PROVIDER_NAME, "DeepInfra")
        self.assertEqual(plan.settings(), pl_plan.settings())

    def test_the_arms_and_the_runs(self):
        self.assertEqual(plan.PROTOCOLS, ("v1c", "v1r"))
        self.assertEqual(plan.ARMS, ("v1c", "v1r"))
        self.assertEqual(plan.COVERAGE, F(1, 2))
        self.assertEqual((plan.REPS, plan.N, plan.SEED), (3, 2000, 17))
        self.assertEqual((plan.SMOKE_N, plan.SMOKE_ARM), (60, "v1r"))
        self.assertEqual((plan.MAX_ESCALATIONS, plan.MAX_CONSECUTIVE_FAILURES), (400, 5))
        self.assertEqual(plan.MIN_SIGNATURES, 1)
        self.assertEqual((plan.ONCALL, plan.ONCALL_RULES), ("ONCALL_ESCALATION", ("H04", "H05")))
        _, _, _, _, queues = references._world()
        self.assertEqual(tuple(g for g in sorted(queues, key=lambda g: int(g[1:]))
                               if queues[g] == plan.ONCALL), plan.ONCALL_RULES)

    def test_the_seed_is_the_next_prime_after_149_and_no_closed_threads(self):
        def prime(n):
            return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))
        self.assertEqual(plan.ORDER_SEED, next(n for n in range(150, 200) if prime(n)))
        taken = set()
        for path in REPO.glob("*/plan.py"):
            if path.parent.name == "reported":
                continue
            for node in ast.walk(ast.parse(path.read_text())):
                if (isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant)
                        and isinstance(node.value.value, int)
                        and any(isinstance(t, ast.Name) and t.id.endswith("SEED")
                                for t in node.targets)):
                    taken.add(node.value.value)
        self.assertNotIn(plan.ORDER_SEED, taken)
        self.assertIn(149, taken)
        # Below this plan's own seed: a later thread's may be larger, as
        # PLAN_DEFAULT.md's 157 is (2026-12-03). Read over every seed below 2000,
        # the line failed the day a later package was written.
        self.assertEqual(max(x for x in taken if x < plan.ORDER_SEED), 149)

    def test_the_lines_are_section_0s_as_fractions_on_their_sides(self):
        self.assertEqual(plan.LINES, {"RP-a": F(1, 10), "RP-b": F(1, 20), "RP-c": F(1, 100),
                                      "RP-d": F(1, 40), "RP-e": F(1, 2), "RP-f": F(1, 6)})
        self.assertEqual(plan.SIDES, {"RP-a": ">=", "RP-b": ">=", "RP-c": ">=",
                                      "RP-d": "<=", "RP-e": ">=", "RP-f": ">="})
        self.assertEqual(plan.RP_E_MIN, 4)
        for v in plan.LINES.values():
            self.assertIsInstance(v, Fraction)

    def test_the_plan_states_them(self):
        for text in ("`ORDER_SEED = 151`", "`RP_A_LINE = Fraction(1, 10)`",
                     "`RP_B_LINE = Fraction(1, 20)`", "`RP_C_LINE = Fraction(1, 100)`",
                     "`RP_D_LINE = Fraction(1, 40)`", "`RP_E_LINE = Fraction(1, 2)`",
                     "`RP_F_LINE = Fraction(1, 6)`", "`RP_E_MIN = 4`",
                     "`SMOKE_N = 60`", '`SMOKE_ARM = "v1r"`', "`MAX_ESCALATIONS = 400`",
                     "`MIN_SIGNATURES = 1`", '"deepinfra/fp8"',
                     '`ONCALL_RULES = ("H04", "H05")`',
                     f"`REVIEW_PARAGRAPH_SHA16 = \"{plan.REVIEW_PARAGRAPH_SHA16}\"`",
                     f"`QUEUE_LINE_SHA16 = \"{plan.QUEUE_LINE_SHA16}\"`",
                     f"`RULE_LINES_SHA16 = \"{plan.RULE_LINES_SHA16}\"`",
                     f"`BLIND_BASE_SHA16 = \"{plan.BLIND_BASE_SHA16}\"`"):
            with self.subTest(text):
                self.assertIn(text, PLAN_TEXT)

    def test_declared_transcribes_section_0(self):
        d = plan.DECLARED
        names = {"pl_v1c": "`PLAN_PLACEMENT.md`'s v1c", "wh_v1c": "`PLAN_WHOLE.md`'s v1c",
                 "wh_v1d": "`PLAN_WHOLE.md`'s v1d", "im_v1c": "`PLAN_IMPASSE.md`'s v1c",
                 "im_v1n": "`PLAN_IMPASSE.md`'s v1n"}

        def run_name(key):
            return f"{names[key[:6]]} r{key[-1]}"
        self.assertEqual(len(d["escalations"]), 15)
        for key, cells in d["escalations"].items():
            with self.subTest(figure=1, run=key):
                self.assertIn(f"| {run_name(key)} | " + " | ".join(map(str, cells)) + " |",
                              PLAN_TEXT)
        for key, cells in d["decided_rule"].items():
            with self.subTest(figure=2, run=key):
                self.assertIn(f"| {run_name(key)} | " + " | ".join(map(str, cells)) + " |",
                              PLAN_TEXT)
        for key, (rq, back, whole, right, wx, rx) in d["first_calls"].items():
            with self.subTest(figure=3, run=key):
                self.assertIn(f"| {run_name(key)} | {rq} of {back} | {whole} of {right} | "
                              f"{wx} of {rx} |", PLAN_TEXT)
        for key, cells in d["drafts_vs_rule"].items():
            with self.subTest(figure=4, run=key):
                self.assertIn(f"| {run_name(key)} | " + " | ".join(map(str, cells)) + " |",
                              PLAN_TEXT)
        b = d["births_by_relation"]
        self.assertEqual(b["v1c"], {"crossing": [119, 139], "equal": [7, 7],
                                    "holding": [0, 26], "inside": [119, 119],
                                    "left_out": [0, 7]})
        for rel, word in (("inside", "inside the rule that decided"), ("crossing", "crossing it"),
                          ("holding", "holding it"), ("equal", "equal to it")):
            a, n = b["v1c"][rel]
            self.assertIn(f"{word}: {a} of {n};", FLAT)
        for key, cells in d["births"].items():
            with self.subTest(figure=5, run=key):
                self.assertIn(f"| {run_name(key)} | " + " | ".join(map(str, cells)) + " |",
                              PLAN_TEXT)
        for key, cells in d["lost"].items():
            with self.subTest(figure=6, run=key):
                self.assertIn(f"| {run_name(key)} | " + " | ".join(f"{x:,}" for x in cells),
                              PLAN_TEXT)
        for key, o in d["oncall"].items():
            with self.subTest(figure=7, run=key):
                rows = [line for line in PLAN_TEXT.splitlines()
                        if line.strip().startswith(f"| {run_name(key)} | ")
                        and line.rstrip().endswith(f"| {float(F(o['space'])):.4f} |")]
                self.assertEqual(len(rows), 1)
                self.assertIn(f"| {o['recall']} |", rows[0])
                for idx, rule, cause, queue, _, _ in o["escalations"]:
                    if cause == plan.ERROR:
                        self.assertIn(f"{idx} `{rule}` `{queue}`", rows[0])
        order = ", ".join(f"{a} r{r}" for a, r in d["schedule"][:-1]) \
            + f" and {d['schedule'][-1][0]} r{d['schedule'][-1][1]}"
        self.assertIn(order, FLAT)

    def test_the_schedule_alternates_from_the_drawn_arm(self):
        order = plan.schedule()
        first = random.Random("PLAN_REPORTED/order/151").choice(plan.ARMS)
        self.assertEqual(order[0], (first, 1))
        self.assertEqual([list(x) for x in order], plan.DECLARED["schedule"])
        arms = [a for a, _ in order]
        self.assertTrue(all(a != b for a, b in zip(arms, arms[1:])))

    def test_the_schedule_is_the_same_under_any_hash_seed(self):
        code = "import json; from reported import plan; print(json.dumps(plan.schedule()))"
        outs = set()
        for seed in ("0", "1", "4242"):
            env = {**os.environ, "PYTHONHASHSEED": seed}
            outs.add(subprocess.run([sys.executable, "-c", code], cwd=REPO, env=env,
                                    capture_output=True, text=True, check=True).stdout)
        self.assertEqual(len(outs), 1)

    def test_the_records_land_in_their_directory(self):
        with TempOut() as d:
            for path in (plan.sample_path(), plan.score_path(), plan.smoke_path(),
                         plan.run_path("v1r", 1), plan.partial_path("v1c_r2")):
                self.assertEqual(path.parent, d)
        with self.assertRaises(ValueError):
            plan.run_path("v1n", 1)
        with self.assertRaises(ValueError):
            plan.run_path("v1r", 4)

    def test_both_arms_read_plan_placements_draws(self):
        for arm in plan.ARMS:
            for rep in (1, 2, 3):
                with self.subTest(arm=arm, rep=rep):
                    self.assertEqual(plan.channel_of(arm, rep), pl_plan.channel_of("v1c", rep))
                    self.assertEqual(plan.channel_of(arm, rep)["draws_seed"],
                                     f"PLAN_CHANNEL/channel/97/r{rep}")
            self.assertEqual(plan.channel_of(arm, None)["draws_seed"],
                             "PLAN_CHANNEL/channel/97/smoke")


class TestTheGateCountsEverySignature(unittest.TestCase):

    def test_every_line_is_counted_and_one_is_needed(self):
        signed = "**Signed by Sergi: Sergi Parpal (date: 2026-12-01)**\n"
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
        self.assertEqual(plan.gate_signature(REPO / "PLAN_REPORTED.md")["found"],
                         plan.MIN_SIGNATURES)

    def test_the_gate_reads_this_plan(self):
        self.assertEqual(plan.PLAN, Path("PLAN_REPORTED.md"))
        self.assertEqual(plan.gate_signature()["source"], "PLAN_REPORTED.md")


# ---------------------------------------------------------------------------
# 2. The notice's template
# ---------------------------------------------------------------------------

class TestTheNotice(unittest.TestCase):

    def test_its_parts_are_plan_decideds_by_digest(self):
        self.assertEqual(protocol.REVIEW_PARAGRAPH, cprompts.PARAGRAPHS["r"])
        self.assertEqual(protocol.REVIEW_PARAGRAPH, d_prompts.REVIEW_PARAGRAPH)
        self.assertEqual(protocol.QUEUE_LINE, "El motor lo envio a la cola {cola}.\n")
        self.assertEqual(protocol.RULE_LINES, "Lo decidio esta regla de la base:\n  {regla}\n")
        self.assertEqual(sha16(protocol.REVIEW_PARAGRAPH), plan.REVIEW_PARAGRAPH_SHA16)
        self.assertEqual(sha16(protocol.QUEUE_LINE), plan.QUEUE_LINE_SHA16)
        self.assertEqual(sha16(protocol.RULE_LINES), plan.RULE_LINES_SHA16)
        self.assertEqual(sha16(p.BLIND_BASE), plan.BLIND_BASE_SHA16)
        self.assertTrue(protocol.REVIEW_PARAGRAPH.startswith(p.BLIND_BASE + "\n"))
        self.assertTrue(protocol.TEMPLATE.isascii() and protocol.TEMPLATE.endswith("\n"))

    def test_filled_at_plan_decideds_errors_it_is_its_d_paragraph(self):
        for t in (2, 954, sorted(d_errors.ERRORS)[-1]):
            _, _, rid, queue, conditions = d_errors.ERRORS[t]
            with self.subTest(ticket=t):
                self.assertEqual(protocol.paragraph(protocol.Decision(queue, rid,
                                                                      tuple(conditions))),
                                 d_prompts.paragraph(d_prompts.DECIDED, t))

    def test_it_names_no_queue_and_no_rule_but_its_two_slots(self):
        for part in protocol.NOTICE_KEYS.values():
            self.assertTrue(protocol.names_nothing(part))
        self.assertEqual((protocol.TEMPLATE.count("{cola}"), protocol.TEMPLATE.count("{regla}"),
                          protocol.TEMPLATE.count("{")), (1, 1, 2))
        filled = protocol.paragraph(DECISION)
        self.assertFalse(protocol.names_nothing(filled))
        self.assertIn(f"la cola {T2}.\n", filled)
        self.assertIn(f"\n  {API_RULE}\n", filled)

    def test_the_plan_quotes_it_byte_for_byte(self):
        path = REPO / "PLAN_REPORTED.md"
        self.assertTrue(gates.quoted_in_the_plan(protocol.TEMPLATE, path))
        self.assertFalse(gates.quoted_in_the_plan(protocol.TEMPLATE.replace("{cola}", "x"),
                                                  path))
        self.assertFalse(gates.quoted_in_the_plan(protocol.TEMPLATE.rstrip("\n"), path))


# ---------------------------------------------------------------------------
# 3. The decision
# ---------------------------------------------------------------------------

class TestTheDecision(unittest.TestCase):

    def engine(self) -> PriorityEngine:
        eng = PriorityEngine(space=MI.space())
        eng.add(Rule2(rule_id="R0001", conditions=[Condition("product", "eq", "api")],
                      action=T2), born_at=0, keep_id=True)
        return eng

    def test_it_is_read_off_the_engine_at_a_reported_error(self):
        got = protocol.the_decision(self.engine(), case(product="api"), plan.ERROR)
        self.assertEqual(got, DECISION)
        self.assertEqual(got.rendered(), API_RULE)
        self.assertEqual(got.kept(5), {"idx": 5, "queue": T2, "rule_id": "R0001",
                                       "rule": API_RULE})

    def test_nothing_at_an_impasse_or_a_conflict_and_the_engine_is_not_asked(self):
        eng = SimpleNamespace(decide=mock.Mock(side_effect=AssertionError("asked")))
        for cause in (plan.IMPASSE, plan.CONFLICT):
            with self.subTest(cause):
                self.assertIsNone(protocol.the_decision(eng, case(), cause))
        eng.decide.assert_not_called()

    def test_a_reported_error_the_engine_did_not_decide_is_refused(self):
        with self.assertRaises(ValueError):
            protocol.the_decision(PriorityEngine(space=MI.space()), case(), plan.ERROR)

    def test_the_rule_is_written_with_no_side(self):
        rule = Rule2(rule_id="R0007", conditions=[Condition("severity", "lte", 2)],
                     action=T3, beats=["R0001"], loses_to=["R0003"])
        self.assertIn("[gana a R0001]", rule.render())
        got = protocol.decision_of(rule).rendered()
        self.assertEqual(got, "R0007: SI severity lte 2 ENTONCES T3_ENGINEERING")
        self.assertNotIn("[", got)


# ---------------------------------------------------------------------------
# 4. The messages
# ---------------------------------------------------------------------------

class TestTheMessages(unittest.TestCase):

    def setUp(self):
        self.case = case(product="api", severity=4)
        self.draft = answer(payload(*API_LOW))

    def test_no_decision_gives_v1cs_messages_back(self):
        self.assertEqual(protocol.messages_for(self.case), p.messages_for(self.case))
        self.assertEqual(protocol.messages_for(self.case, self.draft, "lista"),
                         p.messages_for(self.case, self.draft, "lista"))

    def test_a_reported_error_is_v1c_one_paragraph_apart_on_both_calls(self):
        for prev, msg in ((None, ""), (self.draft, "lista")):
            with self.subTest(placement=prev is not None):
                ours = protocol.messages_for(self.case, prev, msg, decision=DECISION)
                theirs = p.messages_for(self.case, prev, msg)
                self.assertTrue(protocol.apart_by_the_notice(theirs, ours, DECISION))
                self.assertEqual(ours[1], {"role": "user", "content": user_msg(
                    self.case, protocol.paragraph(DECISION))})
                self.assertEqual([m for k, m in enumerate(ours) if k != 1],
                                 [m for k, m in enumerate(theirs) if k != 1])

    def test_apart_by_the_notice_has_teeth(self):
        theirs = p.messages_for(self.case, self.draft, "lista")
        ours = protocol.messages_for(self.case, self.draft, "lista", decision=DECISION)
        self.assertTrue(protocol.apart_by_the_notice(theirs, ours, DECISION))
        other = protocol.Decision(T1, "R0002", (("severity", "gte", 1),))
        system = [dict(ours[0], content="otro"), *ours[1:]]
        elsewhere = protocol.messages_for(case(product="billing"), self.draft, "lista",
                                          decision=DECISION)
        same = protocol.messages_for(self.case, self.draft, "lista")
        for name, bad, d in (("system", system, DECISION), ("ticket", elsewhere, DECISION),
                             ("no notice", same, DECISION), ("short", ours[:3], DECISION),
                             ("another decision", ours, other)):
            with self.subTest(name):
                self.assertFalse(protocol.apart_by_the_notice(theirs, bad, d))

    def test_a_first_message_that_is_not_v1cs_is_refused(self):
        odd = [{"role": "system", "content": "s"}, {"role": "user", "content": "otra cosa"}]
        with mock.patch.object(p, "messages_for", return_value=odd):
            for decision in (None, DECISION):
                with self.subTest(told=decision is not None), \
                        self.assertRaises(protocol.NotV1c):
                    protocol.messages_for(self.case, decision=decision)

    def test_the_texts_digests_and_fingerprints(self):
        self.assertEqual(protocol.texts("v1c"), p.texts())
        self.assertEqual(protocol.digests("v1c"), p.digests())
        self.assertEqual(protocol.fingerprint("v1c"), p.fingerprint())
        c, r = protocol.digests("v1c"), protocol.digests("v1r")
        self.assertEqual(sorted(r), sorted([*c, "review_paragraph", "queue_line",
                                            "rule_lines"]))
        for k in c:
            self.assertEqual(r[k], c[k])
        self.assertEqual((r["review_paragraph"], r["queue_line"], r["rule_lines"]),
                         (plan.REVIEW_PARAGRAPH_SHA16, plan.QUEUE_LINE_SHA16,
                          plan.RULE_LINES_SHA16))
        self.assertNotEqual(protocol.fingerprint("v1r"), protocol.fingerprint("v1c"))
        with self.assertRaises(ValueError):
            protocol.texts("v1n")


# ---------------------------------------------------------------------------
# 5. The proposer, the escalation, and a loop on a corpus built by hand
# ---------------------------------------------------------------------------

def corpus() -> list[Case]:
    """Case 0 is an impasse on the empty base, which writes the API rule. Case 1
    is an api ticket the API rule decides wrongly, reported under its draw: a
    reported error, whose draft lies inside the API rule, so no round is sent.
    Case 2 is an impasse whose draft crosses the API rule, so v1c's list holds it
    and a placement round is sent."""
    return [case(product="api"), case(product="api", severity=4),
            case(product="dashboard", severity=1)]


LABELS = [(T2, "H16"), (T3, "H15"), (T3, "H06")]
DRAWS = [0.9, 0.1, 0.9]


def answers() -> list[p.Answer]:
    return [answer(payload(*API)), answer(payload(*API_LOW)), answer(payload(*SEVERE)),
            answer(payload(*SEVERE, beats=["R0001"]))]


def looped(arm: str, d: Path, notice: bool = True):
    """The loop under `arm`'s escalation with `arm`'s proposer class over a live
    double serving `answers()` in order."""
    live = LiveScript(*answers())
    path = d / f"{arm}_{notice}.partial.jsonl"
    rows, _ = erun.open_partial(path, {"plan": "test", "arm": arm})
    prop = protocol.PROPOSERS[arm](live, path, rows)
    if not notice:
        prop.notice = False
    eng = PriorityEngine(space=MI.space())
    res = pl_loop.run_loop(corpus(), LABELS, eng, prop, F(1, 2), DRAWS,
                           propose=protocol.ESCALATIONS[arm], clock=lambda: 0.0)
    prop.flush()
    return gates.as_json(pl_loop.record_of(res, eng)), live.sent, prop


class TestTheProposer(unittest.TestCase):

    def test_the_classes_and_the_escalations(self):
        self.assertIs(protocol.PROPOSERS["v1c"], pl_run.Stamped)
        self.assertTrue(issubclass(protocol.PROPOSERS["v1r"], pl_run.Stamped))
        self.assertIs(protocol.ESCALATIONS["v1c"], pl_loop.ESCALATIONS["v1c"])
        self.assertIs(protocol.ESCALATIONS["v1r"], protocol.propose_v1r)

    def test_the_decision_is_handed_from_the_cause_and_the_engine_and_cleared(self):
        """The one bit's route: the proposer is handed `the_decision`'s answer
        to the cause and the engine, and nothing else, and it is cleared after
        every escalation, even one that raised."""
        seen = []
        engine = object()

        def fake(engine_, case_, idx, cause, proposer, channels, clock=None):
            seen.append((cause, proposer.decision))
            if cause == "BOOM":
                raise RuntimeError("boom")
            return {}

        def decided(engine_, case_, cause):
            self.assertIs(engine_, engine)
            return DECISION if cause in (plan.ERROR, "BOOM") else None
        prop = SimpleNamespace(decision=None)
        with mock.patch.object(pl_protocol, "propose_v1c", side_effect=fake), \
             mock.patch.object(protocol, "the_decision", side_effect=decided) as the:
            for cause in (plan.IMPASSE, plan.CONFLICT, plan.ERROR):
                protocol.propose_v1r(engine, case(), 0, cause, prop, [])
                self.assertIsNone(prop.decision)
            with self.assertRaises(RuntimeError):
                protocol.propose_v1r(engine, case(), 0, "BOOM", prop, [])
            self.assertIsNone(prop.decision)
        self.assertEqual(seen, [(plan.IMPASSE, None), (plan.CONFLICT, None),
                                (plan.ERROR, DECISION), ("BOOM", DECISION)])
        self.assertEqual([c.args[2] for c in the.call_args_list],
                         [plan.IMPASSE, plan.CONFLICT, plan.ERROR, "BOOM"])

    def test_the_decisions_only_inputs_are_the_cause_and_the_engine(self):
        tree = ast.parse((REPO / "reported" / "protocol.py").read_text())
        fn = next(n for n in ast.walk(tree)
                  if isinstance(n, ast.FunctionDef) and n.name == "the_decision")
        self.assertEqual([a.arg for a in fn.args.args], ["engine", "case", "cause"])
        used = {n.id for n in ast.walk(fn) if isinstance(n, ast.Name)}
        self.assertFalse(used & {"labels", "truth", "draw", "draws", "record", "trule"})

    def test_each_arm_sends_its_own_messages(self):
        c, draft = case(product="api", severity=4), answer(payload(*API_LOW))
        with tempfile.TemporaryDirectory() as d:
            for arm, decision in (("v1c", DECISION), ("v1r", DECISION), ("v1r", None)):
                with self.subTest(arm=arm, told=decision is not None):
                    live = LiveScript(answer(payload(*API_LOW)), answer(payload(*API_LOW)))
                    path = Path(d) / f"{arm}_{decision is not None}.partial.jsonl"
                    rows, _ = erun.open_partial(path, {"plan": "test"})
                    prop = protocol.PROPOSERS[arm](live, path, rows)
                    prop.decision = decision
                    prop.first(c, 3)
                    prop.placement(c, draft, "lista", 3)
                    told = decision if arm == "v1r" else None
                    self.assertEqual(live.sent, [
                        protocol.messages_for(c, decision=told),
                        protocol.messages_for(c, draft, "lista", decision=told)])
                    if arm == "v1r":
                        self.assertEqual(prop.notice_at, [DECISION.kept(3)] if told else [])

    def test_a_loop_gives_the_same_record_with_the_notice_at_its_reported_errors_alone(self):
        with tempfile.TemporaryDirectory() as d:
            rec_c, sent_c, _ = looped("v1c", Path(d))
            rec_r, sent_r, prop_r = looped("v1r", Path(d))
            rec_0, sent_0, prop_0 = looped("v1r", Path(d), notice=False)
        self.assertEqual(rec_c, rec_r)
        self.assertEqual(rec_c, rec_0)
        self.assertEqual(sent_0, sent_c)
        self.assertEqual(prop_0.notice_at, [])
        self.assertEqual([x["kind"] for x in rec_c["escalations"]],
                         [plan.IMPASSE, plan.ERROR, plan.IMPASSE])
        self.assertEqual([len(m) for m in sent_c], [2, 2, 2, 4])   # a round at case 2 alone
        self.assertEqual(prop_r.notice_at, [DECISION.kept(1)])
        row = next(r for r in rec_c["records"] if r["idx"] == 1)
        self.assertEqual((row["engine_action"], row["engine_rule"]), (T2, "R0001"))
        told = [False, True, False, False]           # the calls of cases 0, 1, 2 and 2
        for theirs, ours, t in zip(sent_c, sent_r, told):
            if t:
                self.assertTrue(protocol.apart_by_the_notice(theirs, ours, DECISION))
            else:
                self.assertEqual(theirs, ours)
        self.assertEqual([r["action"] for r in rec_c["rules"]], [T2, T3, T3])
        rec = {**rec_r, "notice_at": prop_r.notice_at}
        self.assertEqual(run.notices_as_the_record_says(rec)[0], True)

    def test_the_proposers_path_names_no_policy(self):
        for rel in ("reported/protocol.py", "reported/run.py"):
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
        for rel in ("reported/run.py", "reported/protocol.py", "reported/plan.py"):
            tree = ast.parse((REPO / rel).read_text())
            for node in ast.walk(tree):
                if isinstance(node, ast.Compare) and any(
                        isinstance(n, ast.Name) and n.id in ("truth", "trule", "labels")
                        for x in (node.left, *node.comparators) for n in ast.walk(x)):
                    found.append((rel, ast.unparse(node)))
        self.assertEqual(found, [])
        self.assertTrue(gates.no_label_on_the_proposers_path()["passes"])


# ---------------------------------------------------------------------------
# 6. The resume
# ---------------------------------------------------------------------------

class TestTheResume(unittest.TestCase):

    def test_a_resumed_v1r_record_keeps_each_calls_own_seconds_and_its_notices(self):
        """Case 0 is an impasse that writes the API rule; case 1 is a reported
        error the API rule decided, whose first call carries the notice."""
        header = {"plan": "test"}
        corp = [case(product="api"), case(product="api", severity=4)]
        labels = [(T2, "H16"), (T3, "H15")]
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.partial.jsonl"
            rows, _ = erun.open_partial(path, header)
            live = protocol.Stamped(LiveScript(answer(payload(*API)),
                                               answer(payload(*API_LOW))),
                                    path, rows, clock=iter([0.0, 7.5, 10.0, 52.0]).__next__)
            asked = pl_loop.run_loop(corp, labels, PriorityEngine(space=MI.space()), live,
                                     F(1, 2), [0.9, 0.1], propose=protocol.propose_v1r,
                                     clock=itertools.count(0.0, 5.0).__next__)
            live.flush()
            kept = [json.loads(x) for x in path.read_text().splitlines()[1:]]
            self.assertTrue(all(r.get("kept_at") for r in kept))
            rows, resumed = erun.open_partial(path, header)
            self.assertTrue(resumed)
            again = protocol.Stamped(LiveScript(), path, rows)
            served = pl_loop.run_loop(corp, labels, PriorityEngine(space=MI.space()), again,
                                      F(1, 2), [0.9, 0.1], propose=protocol.propose_v1r,
                                      clock=itertools.count(0.0, 0.01).__next__)
        for res, seconds in ((asked, [5.0, 5.0]), (served, [7.5, 42.0])):
            with self.subTest(seconds=seconds):
                calls = [esc.calls[0] for esc in res.loop.escalations]
                self.assertEqual([c["seconds"] for c in calls], seconds)
        self.assertEqual(live.notice_at, again.notice_at)
        self.assertEqual(again.notice_at, [DECISION.kept(1)])

    def test_a_stored_answer_paid_for_under_the_other_arms_request_is_refused(self):
        """A partial file's rows carry their request's digest: v1r at a reported
        error cannot be served an answer v1c's request paid for."""
        c = case(product="api", severity=4)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.partial.jsonl"
            rows, _ = erun.open_partial(path, {"plan": "test"})
            pl_run.Stamped(LiveScript(answer(payload(*API_LOW))), path, rows).first(c, 0)
            rows, _ = erun.open_partial(path, {"plan": "test"})
            prop = protocol.Stamped(LiveScript(), path, rows)
            prop.decision = DECISION
            with self.assertRaises(erun.Desync):
                prop.first(c, 0)

    def test_a_partial_under_the_other_arm_or_other_draws_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.partial.jsonl"
            mine = run.protocol_header("v1r", plan.N, "v1r_r1", 1)
            erun.open_partial(path, mine)
            for other in (run.protocol_header("v1c", plan.N, "v1r_r1", 1),
                          run.protocol_header("v1r", plan.N, "v1r_r1", 2)):
                self.assertNotEqual(other, mine)
                with self.assertRaises(SystemExit):
                    erun.open_partial(path, other)

    def test_the_header_names_the_plan_the_pin_the_protocol_and_the_texts(self):
        h = run.protocol_header("v1r", plan.N, "v1r_r2", 2)
        self.assertEqual((h["plan"], h["protocol"], h["provider"]),
                         ("PLAN_REPORTED.md", "v1r", plan.PROVIDER))
        self.assertEqual(h["texts_sha16"], protocol.digests("v1r"))
        self.assertEqual(h["fingerprint"], protocol.fingerprint("v1r"))
        self.assertEqual(h["draws_seed"], "PLAN_CHANNEL/channel/97/r2")
        c = run.protocol_header("v1c", plan.N, "v1c_r2", 2)
        self.assertEqual((c["fingerprint"], c["texts_sha16"]), (p.fingerprint(), p.digests()))
        placement_header = pl_run.protocol_header("v1c", plan.N, "v1c_r2", 2)
        self.assertEqual({k: v for k, v in c.items() if k != "plan"},
                         {k: v for k, v in placement_header.items() if k != "plan"})
        self.assertEqual(run.notice_template("v1r"), protocol.TEMPLATE)
        self.assertIsNone(run.notice_template("v1c"))

    def test_the_loop_does_not_swallow_an_outage(self):
        class Refused:
            name = "refused"
            decision = None

            def first(self, case, idx):
                raise p.RateLimited("refused")

        with self.assertRaises(p.RateLimited):
            pl_loop.run_loop([case()], [(T1, "H29")], PriorityEngine(space=MI.space()),
                             Refused(), F(1, 2), [0.3], propose=protocol.propose_v1r)


# ---------------------------------------------------------------------------
# 7. Nothing unsigned, and the order of events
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
        with TempOut() as d, \
             mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(gates, "run_checks",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch("builtins.print"):
            for argv in (["--smoke"], ["--arm", "v1c", "--rep", "1"]):
                with self.subTest(argv), self.assertRaises(SystemExit):
                    run.main(argv)           # no Stage A record
            stage_a(d)
            self.assertTrue(run.sample_check()[0])
            with self.assertRaises(SystemExit):
                run.main(["--arm", "v1c", "--rep", "1"])      # no smoke record
        fetch.assert_not_called()
        checks.assert_not_called()

    def test_a_stage_a_record_under_another_schedule_draws_or_texts_is_refused(self):
        with TempOut() as d:
            for over in ({"schedule": [["v1c", 1]]},
                         {"streams": {"r1": {"seed": "x", "sha16": "y"}}},
                         {"fingerprints": {"v1c": p.fingerprint(), "v1r": "0" * 16}}):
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


# ---------------------------------------------------------------------------
# 8. The smoke check
# ---------------------------------------------------------------------------

REFUSED = {"provider": None, "reasoning_tokens": None, "finish_reason": None,
           "error": plan.RATE_LIMITED}
SMOKE_DRAWS = plan.draws("smoke")[:plan.SMOKE_N]
TOLD = next(i for i in range(1, plan.SMOKE_N) if SMOKE_DRAWS[i] < 0.5)
CATCH_ALL = {"rule_id": "R0001", "action": T1, "born_at": 0, "beats": [], "loses_to": [],
             "conditions": [{"attr": "severity", "op": "gte", "value": 1}]}
CATCH_ALL_RULE = "R0001: SI severity gte 1 ENTONCES T1_GENERAL"


def smoke_rows() -> list[dict]:
    rows = [{"idx": i, "outcome": "ACTION", "cause": None, "reported": None,
             "draw": SMOKE_DRAWS[i], "predicted": T1, "truth": T1, "engine_action": None,
             "engine_rule": None} for i in range(plan.SMOKE_N)]
    rows[0].update(outcome="IMPASSE", cause="IMPASSE")
    quiet = next(i for i in range(1, plan.SMOKE_N) if SMOKE_DRAWS[i] >= 0.5)
    rows[TOLD].update(cause="ERROR", reported=True, engine_action=T1, engine_rule="R0001",
                      predicted=T2, truth=T2)
    rows[quiet].update(reported=False, truth=T2)
    return rows


def smoke_record(**over) -> dict:
    attempt = {"provider": plan.PROVIDER_NAME, "reasoning_tokens": 300, "finish_reason": "stop"}
    calls = [{"round": 0, "failure": None, "call_attempts": [dict(attempt)]},
             {"round": 1, "failure": None, "call_attempts": [dict(attempt)]}]
    rec = {**run.protocol_header(plan.SMOKE_ARM, plan.SMOKE_N, "smoke", None),
           "base_text": p.BLIND_BASE, "notice_template": protocol.TEMPLATE,
           "notice_at": [{"idx": TOLD, "queue": T1, "rule_id": "R0001",
                          "rule": CATCH_ALL_RULE}],
           "metrics": {"n_rules": 1}, "rules": [dict(CATCH_ALL)],
           "escalations": [{"idx": 0, "kind": "IMPASSE", "calls": calls},
                           {"idx": TOLD, "kind": "ERROR",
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
        self.assertIn("the notice sent at the 1 reported errors alone", why)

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
        other = smoke_record(protocol="v1c")
        no_template = smoke_record(notice_template=None)
        wrong_base = smoke_record(base_text=protocol.TEMPLATE)
        everywhere = smoke_record(notice_at=[
            {"idx": 0, "queue": T1, "rule_id": "R0001", "rule": CATCH_ALL_RULE},
            {"idx": TOLD, "queue": T1, "rule_id": "R0001", "rule": CATCH_ALL_RULE}])
        nowhere = smoke_record(notice_at=[])
        misnamed = smoke_record(notice_at=[{"idx": TOLD, "queue": T2, "rule_id": "R0001",
                                            "rule": CATCH_ALL_RULE}])
        misshown = smoke_record(notice_at=[{"idx": TOLD, "queue": T1, "rule_id": "R0001",
                                            "rule": "R0001: SI otra cosa ENTONCES T1_GENERAL"}])
        no_error = smoke_record(notice_at=[])
        no_error["escalations"] = no_error["escalations"][:1]
        unborn = smoke_record(metrics={"n_rules": 0})
        for name, rec in (("elsewhere", bad), ("did not reason", quiet), ("cut", cut),
                          ("no placement", unplaced), ("rows", lost), ("protocol", other),
                          ("no template", no_template), ("base text", wrong_base),
                          ("notice at an impasse", everywhere), ("notice missing", nowhere),
                          ("another queue named", misnamed), ("another rule shown", misshown),
                          ("no reported error", no_error), ("no rule", unborn)):
            with self.subTest(name):
                self.assertFalse(self.check(rec)[0])


# ---------------------------------------------------------------------------
# 9. The request
# ---------------------------------------------------------------------------

class DeepInfraReasons(OpenRouterShapedClient):
    PROVIDER = "DeepInfra"


class TestTheRequest(unittest.TestCase):

    def test_both_arms_send_plan_placements_request(self):
        msgs = protocol.messages_for(case(), decision=DECISION)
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

    def test_the_asker_sends_the_notice_and_the_pin_through_the_sdk(self):
        client = DeepInfraReasons(FixedResponses(json.dumps(payload(*API_LOW))))
        with fake_sdk(openai=client):
            live = p.Live(pl_protocol.Asker(sleep=lambda s: None))
            live.ask(protocol.messages_for(case(product="api", severity=4), decision=DECISION))
        (req,) = client.peticiones
        self.assertEqual(req["extra_body"]["provider"], plan.PROVIDER)
        self.assertEqual(req["extra_body"]["reasoning"], {"effort": "high"})
        self.assertEqual((req["temperature"], req["max_tokens"]), (0, 16000))
        self.assertEqual(req["response_format"], {"type": "json_object"})
        self.assertTrue(req["messages"][1]["content"].startswith(protocol.paragraph(DECISION)))


# ---------------------------------------------------------------------------
# 10. The statistics, and Stage C's terms
# ---------------------------------------------------------------------------

I, C, E = plan.IMPASSE, plan.CONFLICT, plan.ERROR


def drafts(*rows) -> list[dict]:
    """Drafts built by hand: (cause, governing, class, rule_vs_region,
    draft_vs_rule, came_back, action)."""
    out = []
    for i, (c, g, k, rr, dr, back, action) in enumerate(rows):
        d = {"idx": i, "cause": c, "governing": g, "class": k, "verdict": e.BORN,
             "came_back": back, "action": action, "queue": "Q"}
        if c == E:
            d.update(rule_vs_region=rr, draft_vs_rule=dr, decided_rule="R0001",
                     decided_queue=T1)
        out.append(d)
    return out


class TestTheStatistics(unittest.TestCase):

    def setUp(self):
        self.ds = drafts((E, "H16", "whole", "crossing", "inside", True, "Q"),
                         (E, "H16", "other", "crossing", "crossing", True, "Q"),
                         (E, "H16", "wrong_queue", "crossing", None, True, T1),
                         (E, "H01", "whole", "holding", "inside", True, "Q"),
                         (E, "H01", "cut_by_one", "inside", "equal", True, "Q"),
                         (E, "H04", "whole", "crossing", "crossing", True, "Q"),
                         (E, "H05", "no_rule", "crossing", None, True, None),
                         (E, "H04", "cut_by_one", "crossing", "inside", False, "Q"),
                         (I, "H04", "whole", None, None, True, "Q"),
                         (C, "H16", "whole", None, None, True, "Q"))

    def test_whole_x_reads_the_crossing_rules_alone_and_leaves_the_others_out(self):
        self.assertEqual(references.whole_x_counts(self.ds), [2, 4])
        self.assertEqual(references.whole_x(self.ds), F(1, 2))
        self.assertIsNone(references.whole_x(drafts((E, "H16", "whole", "holding", "inside",
                                                     True, "Q"))))

    def test_by_relation_drafts_vs_rule_and_the_right_queue(self):
        self.assertEqual(references.by_relation(self.ds),
                         {"holding": [1, 1], "crossing": [2, 4], "inside": [0, 1],
                          "all": [3, 6]})
        self.assertEqual(references.drafts_vs_rule(self.ds),
                         {"inside": 3, "crossing": 2, "holding": 0, "equal": 1, "apart": 0})
        self.assertEqual(references.right_queue(self.ds), [5, 7])

    def test_a_o_reads_the_rarest_queues_reported_errors_that_came_back(self):
        self.assertEqual(references.a_o_counts(self.ds), [1, 2])
        self.assertEqual([d["idx"] for d in references.at_the_rarest_queue(self.ds, None)],
                         [5, 6, 7, 8])

    def test_win_e_and_why_not_on_births_built_by_hand(self):
        read = {"births": [{"report": 0, "right": True, "why": None},
                           {"report": 1, "right": False, "why": "nested",
                            "erred_is_nested": True},
                           {"report": 3, "right": False, "why": "nested",
                            "erred_is_nested": False},
                           {"report": 4, "right": False, "why": "edge"},
                           {"report": 5, "right": True, "why": None}],
                "points": 5, "classes": {}}
        self.assertEqual(references.win_e_counts(read), [2, 5])
        self.assertEqual(references.win_e(read), F(2, 5))
        self.assertIsNone(references.win_e({"births": []}))
        why = references.why_not(read)
        self.assertEqual((why["nested"], why["edge"], why["the_rule_that_decided_nested"]),
                         (2, 1, 1))
        self.assertEqual(references.right_by_draft_vs_rule(self.ds, read),
                         {"crossing": [1, 2], "equal": [0, 1], "inside": [1, 2]})

    def test_the_relations(self):
        a, b = 0b0110, 0b1110
        self.assertEqual(references.relation(a, b), "inside")
        self.assertEqual(references.relation(b, a), "holding")
        self.assertEqual(references.relation(a, a), "equal")
        self.assertEqual(references.relation(0b0011, 0b0110), "crossing")
        self.assertEqual(references.relation(0b0001, 0b0110), "apart")


def runs_of(**arms) -> dict[str, list[dict]]:
    """Runs built by hand: (space, whole_X, win_E, oncall, a_o counts)."""
    out = {a: [] for a in plan.ARMS}
    for a, rows in arms.items():
        out[a] = [{"space": s, "whole_X": w, "win_E": b, "oncall": o, "a_o_counts": ac,
                   "rep": k}
                  for k, (s, w, b, o, ac) in enumerate(rows, start=1)]
    return out


class TestStageC(unittest.TestCase):

    def test_the_lines_are_exact_on_every_side(self):
        tiny = F(1, 10 ** 9)
        for rid in ("RP-a", "RP-b", "RP-c", "RP-e", "RP-f"):
            with self.subTest(rid):
                self.assertTrue(score.holds(rid, plan.LINES[rid]))
                self.assertFalse(score.holds(rid, plan.LINES[rid] - tiny))
        self.assertTrue(score.holds("RP-d", F(1, 40)))
        self.assertFalse(score.holds("RP-d", F(1, 40) + tiny))

    def test_medians_and_thin(self):
        runs = runs_of(v1c=[("9/10", "1/4", "8/9", "1/2", [1, 3]),
                            ("19/20", "3/10", "9/10", "2/3", [0, 2]),
                            ("23/25", "1/5", "7/8", "1/3", [0, 3])],
                       v1r=[("47/50", "1/2", "1", "1", [2, 3]),
                            ("93/100", "2/5", "9/10", "2/3", [2, 2]),
                            ("24/25", "3/10", "1", "5/6", [1, 3])])
        a = score.row("RP-a", runs)            # 2/5 - 1/4
        self.assertEqual((a["verdict"], F(a["value"]["fraction"])),
                         (score.HOLDS, F(2, 5) - F(1, 4)))
        self.assertTrue(a["thin"])             # v1r's 3/10 in its median's place reads 1/20
        b = score.row("RP-b", runs)            # 1 - 8/9
        self.assertEqual((b["verdict"], F(b["value"]["fraction"])),
                         (score.HOLDS, F(1) - F(8, 9)))
        self.assertTrue(b["thin"])             # v1r's 9/10 in its median's place reads 1/90
        c = score.row("RP-c", runs)            # 47/50 - 23/25
        self.assertEqual(F(c["value"]["fraction"]), F(47, 50) - F(23, 25))
        self.assertEqual(c["verdict"], score.HOLDS)
        d = score.row("RP-d", runs)
        self.assertEqual((d["verdict"], F(d["value"]["fraction"])),
                         (score.HOLDS, F(23, 25) - F(47, 50)))
        f = score.row("RP-f", runs)            # 5/6 - 1/2
        self.assertEqual((f["verdict"], F(f["value"]["fraction"])),
                         (score.HOLDS, F(1, 3)))
        e_ = score.row("RP-e", runs)           # 5 of 8
        self.assertEqual(e_["pooled"], [5, 8])
        self.assertEqual((e_["verdict"], F(e_["value"]["fraction"])), (score.HOLDS, F(5, 8)))
        self.assertFalse(e_["thin"])           # without any one run: 3/5, 1/2 or 4/5, all hold
        no_thin = runs_of(v1r=[("1", None, None, "1", [3, 3]), ("1", None, None, "1", [3, 3]),
                               ("1", None, None, "1", [3, 3])])
        self.assertFalse(score.row("RP-e", no_thin)["thin"])

    def test_rp_e_is_thin_only_where_leaving_a_run_out_crosses_the_line(self):
        runs = runs_of(v1r=[("1", None, None, "1", [1, 4]), ("1", None, None, "1", [3, 3]),
                            ("1", None, None, "1", [1, 1])])
        got = score.row("RP-e", runs)          # 5 of 8 holds; without run 2, 2 of 5 is refuted
        self.assertEqual((got["verdict"], got["thin"]), (score.HOLDS, True))

    def test_every_reason_a_row_has_no_value(self):
        one = runs_of(v1c=[("1", "1/3", "1", "1", [0, 9])],
                      v1r=[("1", "1/2", "1", "1", [0, 9])] * 2)
        for rid in ("RP-a", "RP-b", "RP-c", "RP-d", "RP-f"):
            with self.subTest(rid):
                self.assertEqual(score.row(rid, one)["verdict"], score.NO_VALUE)
        none = runs_of(v1c=[("1", "1/3", "1", "1", [0, 9])] * 3,
                       v1r=[("1", None, None, "1", [0, 1]), ("1", None, None, "1", [0, 1]),
                            ("1", "1/2", "1", "1", [1, 1])])
        for rid in ("RP-a", "RP-b"):
            with self.subTest(rid):
                self.assertEqual(score.row(rid, none)["verdict"], score.NO_VALUE)
        e_ = score.row("RP-e", none)           # 3 first calls, fewer than 4
        self.assertEqual((e_["verdict"], e_["pooled"]), (score.NO_VALUE, [1, 3]))
        lone = runs_of(v1r=[("1", None, None, "1", [4, 4])])
        self.assertEqual(score.row("RP-e", lone)["verdict"], score.NO_VALUE)
        two = runs_of(v1c=[("1", "1/3", "1", "1", [0, 9])] * 2,
                      v1r=[("1", None, None, "1", [0, 9]), ("1", "1/2", "1", "1", [0, 9]),
                           ("1", "1/2", "1", "1", [0, 9])])
        got = score.row("RP-a", two)           # the two runs with a value, their mean
        self.assertEqual((got["verdict"], F(got["value"]["fraction"])),
                         (score.HOLDS, F(1, 2) - F(1, 3)))

    def test_the_rows_read_the_arms_section_0_says(self):
        self.assertEqual({rid: (arms, key) for rid, (arms, key, _) in score.ROWS.items()},
                         {"RP-a": (("v1c", "v1r"), "whole_X"),
                          "RP-b": (("v1c", "v1r"), "win_E"),
                          "RP-c": (("v1c", "v1r"), "space"),
                          "RP-d": (("v1c", "v1r"), "space"),
                          "RP-f": (("v1c", "v1r"), "oncall")})
        self.assertEqual(score.POOLED, {"RP-e": ("v1r", "a_o_counts")})
        self.assertEqual(score.ALL_ROWS, ("RP-a", "RP-b", "RP-c", "RP-d", "RP-e", "RP-f"))
        self.assertEqual(set(score.ALL_ROWS), set(plan.LINES))

    def test_a_row_of_no_value_reads_as_none_in_the_prose_test(self):
        """`PLAN_CAUSE.md`'s lesson: a scorer's word for no value must be one the
        prose test reads. A record built by hand with a row of no value."""
        rec = {"verdicts": {"RP-e": score.verdict("RP-e", None, False, "too few")}}
        self.assertEqual(rec["verdicts"]["RP-e"]["verdict"], "unadjudicable")
        self.assertEqual(prose.verdict(rec["verdicts"]["RP-e"]), prose.NONE)
        self.assertEqual(prose.verdict(score.verdict("RP-a", F(1, 2), False, None)),
                         prose.HOLDS)
        self.assertEqual(prose.verdict(score.verdict("RP-a", F(0), False, None)),
                         prose.REFUTED)


if __name__ == "__main__":
    unittest.main()
