"""
`PLAN_FAMILY.md`'s package, pinned before the signature.

  * The constants are the drafted ones: the models, the pins and the names their
    providers answer under; each lane's settings, the closed plans', imported;
    the lines, the rows, their sides and the no-value rules; the sessions, the
    seed and the smoke run's draws. The seed is no earlier plan's.
  * The asks are the closed plans', byte for byte at two prompts of each, and at
    every digest their Stage A records froze. Both models are sent the same
    messages. Only the reviewer's tickets are asked again, with the same
    messages, under their own ids.
  * The gate reads every signature line, and every writer of the package refuses
    while the plan is unsigned, before it builds, asks or writes.
  * The design: each session asks every prompt of its kind of both models once,
    in its seeded order; the smoke run is the frozen draw, drawn again from the
    same lists, nine asks a model, its reviewer tickets in no pool.
  * The requests, as the SDK double receives them, for both models and every
    lane, on a first attempt and on a retry, are the closed plans' with the model
    and the pin replaced, as the closed records say they were sent.
  * Stage B keeps every attempt, the provider and the reasoning, never a label.
    Its validity flag is §0's, so an empty object, a ninth queue, a compile with
    no rules, a failed call and another provider's answer are not valid; only
    the reviewer's are asked again, at most twice, and a ticket with no valid
    answer abstains. Four asks at a time keep every row in its place. The
    console prints counts and never a queue. A session resumes where it stopped,
    every kept answer with its own seconds, and an outage or a rate limit through
    every wait stops it unrecorded. The smoke check reads the pins, the reasoning
    and the finish, and a refusal for the rate sends the sessions to one ask at a
    time.
  * Stage C's rules, on statistics written by hand: the off arm's rule, each side
    and the tie, the thin labels, the no-value rules, `FA-e`'s exchange of
    `RV-a`, `sec`, `FA-a`'s parts and the span; a compile the DSL refuses, read
    without a raise; every word of the verdicts read by the prose test; and a
    session record checked before it is read.

**No answer of either model is read here, and none is scored before the
signature**: the only answers are the double's or written by hand. The checks
that read closed records read their digests, their requests and their published
figures, and print nothing.
"""

from __future__ import annotations

import dataclasses
import json
import os
import random
import tempfile
import unittest
from collections import Counter
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from harness.domain import ACTIONS

from authorship import protocol as aprotocol
from authorship import run as erun
from first_match import plan as FP
from first_match import prompts as fm_prompts
from manual import plan as MP
from manual import prompts as m_prompts
from nested import gates as NG
from nested import plan as NP
from queue_alone import prompts as qprompts
from reasoned_loop import plan as rl_plan
from reviewer import plan as RP
from reviewer import prompts as rv_prompts
from family import ask, askers, gates, plan, population, prompts, sample, score
from tests.doubles import OpenRouterShapedClient, fake_sdk

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
SIGNED = {"passes": True, "found": 1, "unsigned": 0, "what": "", "source": ""}
API_KEY = (200, {"data": {"is_management_key": False, "is_provisioning_key": False}})
F = Fraction
QUEUE = "T2_TECHNICAL"
OTHER = "T1_GENERAL"
ANSWER = json.dumps({"action": QUEUE})
RULE = {"conditions": [{"attr": "severity", "op": "gte", "value": 1}], "action": OTHER,
        "note": "por defecto"}
RULES = json.dumps({"rules": [RULE], "note": "una base"})
REFUSED_RULE = {"conditions": [{"attr": "severity", "op": "between", "value": [1, 2]}],
                "action": OTHER}
NAME = plan.PROVIDER_NAMES
LINE_POINTS = 127680               # 19/20 of the space's 134,400 points
EFFORT_AND_BUDGET = {"q": ("none", 1200), "r": ("high", 16000), "compile": ("none", 16000),
                     "rv": ("high", 16000)}


class Pinned(OpenRouterShapedClient):
    """The double, served by each model's pinned provider under the name §0's
    flag reads. A call reasons when its request asks it to, as a model that
    honours the setting would."""
    REASONING = "La primera regla que casa decide la cola."
    BY_MODEL = {plan.MODELS[k]: plan.PROVIDER_NAMES[k] for k in plan.KEYS}

    def _create(self, **kwargs):
        resp = super()._create(**kwargs)
        resp.provider = self.BY_MODEL.get(kwargs.get("model"), self.PROVIDER)
        on = kwargs["extra_body"]["reasoning"].get("effort") != "none"
        resp.choices[0].message = SimpleNamespace(content=resp.choices[0].message.content,
                                                  reasoning=self.REASONING if on else None)
        resp.usage.completion_tokens_details = SimpleNamespace(
            reasoning_tokens=321 if on else 0)
        return resp


class RateLimitError(Exception):
    """What `openai` raises on an HTTP 429, by its class name."""


def answers(kwargs) -> str:
    """A valid answer to every ask: rules to a compile, a queue elsewhere."""
    return RULES if kwargs["messages"][1]["content"] == m_prompts.COMPILE_USER else ANSWER


class PerPrompt:
    """Answers each model's prompt by how often it has been called: `texts[k]` at
    its k-th call, the last repeated. With `only`, a model's name and a user
    message, every other prompt gets a valid answer at once."""

    def __init__(self, *texts: str, only: tuple[str, str] | None = None):
        self.texts, self.only, self.seen = texts, only, Counter()

    def __call__(self, kwargs) -> str:
        key = (kwargs["model"], kwargs["messages"][1]["content"])
        k = self.seen[key]
        self.seen[key] += 1
        if self.only is not None and key != self.only:
            return answers(kwargs)
        return self.texts[min(k, len(self.texts) - 1)]


def fake_checks(passes: bool = True, design=None) -> gates.Checks:
    g = {"passes": passes}
    return gates.Checks(g1=g, g2=g, g3=g, g4=SIGNED, design=design or population.build(),
                        counts={})


def small(design: population.Design, k: int = 8) -> population.Design:
    """The design with each session but the smoke run cut to its first `k` asks."""
    return dataclasses.replace(design, sessions={s: v if s == "smoke" else v[:k]
                                                 for s, v in design.sessions.items()})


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


def factory(session: str, sleep=None):
    """A worker as `family/ask.py` builds one, sleeping through `sleep` when
    given and through the pool's hold otherwise."""
    return lambda hold: askers.worker(session, sleep=sleep or hold)


# ---------------------------------------------------------------------------
# The constants
# ---------------------------------------------------------------------------

class TestTheConstantsAreTheDraftedOnes(unittest.TestCase):

    def test_the_models_the_pins_and_the_names(self):
        self.assertEqual((plan.REFERENCE, plan.FAMILY, plan.KEYS),
                         ("deepseek", "hy3", ("deepseek", "hy3")))
        self.assertEqual(plan.MODELS, {"deepseek": "deepseek/deepseek-v4-flash",
                                       "hy3": "tencent/hy3"})
        self.assertEqual(plan.PINS, {
            "deepseek": {"order": ["deepinfra/fp8"], "allow_fallbacks": False},
            "hy3": {"order": ["tencent/fp8"], "allow_fallbacks": False}})
        self.assertEqual(plan.PROVIDER_NAMES, {"deepseek": "DeepInfra", "hy3": "Tencent"})
        # deepseek is PLAN_REVIEWER.md's model on that plan's pin, imported
        self.assertIs(plan.MODELS["deepseek"], RP.MODEL)
        self.assertIs(plan.PINS["deepseek"], RP.PROVIDER)
        self.assertIs(plan.PROVIDER_NAMES["deepseek"], RP.PROVIDER_NAME)
        self.assertEqual(plan.TEMPERATURE, 0)
        for k in plan.KEYS:
            self.assertEqual(plan.provider_name(k), plan.PROVIDER_NAMES[k])
        with self.assertRaises(ValueError):
            plan.provider_name("tencent/hy3")

    def test_each_lane_sends_its_closed_plans_settings(self):
        self.assertEqual(plan.LANES, ("q", "r", "compile", "rv"))
        self.assertEqual(plan.KINDS, ("fm", "compile", "rv"))
        self.assertEqual(plan.KIND_OF_LANE, {"q": "fm", "r": "fm", "compile": "compile",
                                             "rv": "rv"})
        self.assertEqual((plan.FM_ARMS, plan.OFF, plan.ON),
                         (("q", "r"), ("q", "compile"), ("r", "rv")))
        self.assertEqual(plan.settings("q"), FP.settings("q"))
        self.assertEqual(plan.settings("r"), FP.settings("r"))
        self.assertEqual(plan.settings("compile"), {"reasoning": MP.REASONING,
                                                    "max_tokens": MP.COMPILE_MAX_TOKENS})
        self.assertEqual(plan.settings("rv"), RP.settings())
        for lane, (effort, budget) in EFFORT_AND_BUDGET.items():
            with self.subTest(lane):
                self.assertEqual(plan.settings(lane), {"reasoning": {"effort": effort},
                                                       "max_tokens": budget})
                self.assertEqual(lane in plan.OFF, effort == "none")
        with self.assertRaises(ValueError):
            plan.settings("n")

    def test_the_asks_the_retries_and_the_pool(self):
        self.assertEqual((plan.FM_LEVEL, plan.FM_PROMPTS, plan.FM_DECISIONS), (3, 171, 320))
        self.assertEqual((plan.COMPILE_LEVELS, plan.COMPILE_ASKS, plan.COMPILE_LEVEL),
                         ((0, 1, 2, 3), 5, 3))
        self.assertEqual((plan.RV_ARM, plan.RV_LEVEL, plan.N_TICKETS, plan.N, plan.SEED),
                         ("q", 1, 1743, 2000, 17))
        self.assertEqual((plan.MAX_RETRIES, plan.MAX_REASKS, plan.WORKERS,
                          plan.MAX_CONSECUTIVE_FAILURES), (2, 2, 4, 5))
        self.assertIs(plan.CALL_RETRY_WAIT, FP.CALL_RETRY_WAIT)
        self.assertEqual(tuple(plan.RATE_LIMIT_WAIT), tuple(rl_plan.RATE_LIMIT_WAIT))
        self.assertEqual(plan.RATE_LIMITED, RP.RATE_LIMITED)

    def test_the_lever_is_the_reviewers_imported(self):
        for name in ("L_RUNS", "N_SPACE", "N_HALF", "BUDGETS", "ROW_BUDGET", "DRAWS", "POOL",
                     "ROW_KIND"):
            with self.subTest(name):
                self.assertIs(getattr(plan, name), getattr(RP, name))
        self.assertIs(plan.LEVER_KINDS, RP.KINDS)
        self.assertEqual((plan.L_RUNS, plan.N_SPACE, plan.ROW_BUDGET, plan.DRAWS),
                         (("l_r1", "l_r2", "l_r3"), 134400, 50, 25))

    def test_the_lines_the_rows_and_their_sides(self):
        self.assertIs(plan.FM_E_LINE, FP.FM_E_LINE)
        self.assertIs(plan.G_A_LINE, MP.G_A_LINE)
        self.assertIs(plan.NE_A_LINE, NP.NE_A_LINE)
        self.assertIs(plan.NE_A_LINE, RP.RV_A_LINE)       # the lines RV-a read
        self.assertEqual((plan.FM_E_LINE, plan.G_A_LINE, plan.HALF),
                         (F(9, 10), F(19, 20), F(1, 2)))
        self.assertEqual(plan.NE_A_LINE, {"l_r1": F(20147, 26880), "l_r2": F(9221, 13440),
                                          "l_r3": F(2279, 3360)})
        self.assertEqual(F(LINE_POINTS, plan.N_SPACE), plan.G_A_LINE)
        self.assertEqual(plan.ROWS, ("FA-a", "FA-b", "FA-c", "FA-d", "FA-e", "FA-f"))
        self.assertEqual(plan.PARTS, ("i", "ii", "iii", "iv", "v"))
        self.assertEqual(plan.PART_OF, {"i": "FA-b", "ii": "FA-c", "iii": "FA-d",
                                        "iv": "FA-e", "v": "FA-f"})
        self.assertEqual(plan.SIDES, {"FA-b": ">=", "FA-c": "<", "FA-d": ">=",
                                      "FA-e": "<= in some run", "FA-f": ">="})

    def test_the_no_value_rules_and_the_exception(self):
        self.assertEqual((plan.FM_MISSING_SHARE, plan.OFF_REASONING_SHARE,
                          plan.MIN_VALID_COMPILES, plan.RV_ABSTAINING_SHARE,
                          plan.SEC_MISSING_SHARE),
                         (F(1, 20), F(1, 10), 3, F(1, 10), F(1, 10)))
        self.assertIs(plan.FM_MISSING_SHARE, FP.MAX_INVALID_SHARE)
        self.assertIs(plan.RV_ABSTAINING_SHARE, RP.NO_VALUE_SHARE)
        self.assertEqual(plan.MIN_VALID_COMPILES, MP.MIN_VALID_ASKS)
        self.assertEqual((plan.EXCEPTION_RULE, plan.SECURITY), ("H03", "SECURITY_INCIDENT"))

    def test_the_sessions_the_seed_and_the_smoke_runs_draws(self):
        self.assertEqual(plan.SESSIONS, ("smoke", "fm1", "fm2", "compile", "rv1", "rv2"))
        self.assertEqual(plan.KIND_OF_SESSION, {"fm1": "fm", "fm2": "fm", "compile": "compile",
                                                "rv1": "rv", "rv2": "rv"})
        self.assertEqual(plan.PASS_OF, {"fm1": 1, "fm2": 2, "rv1": 1, "rv2": 2})
        self.assertEqual(plan.BEFORE, {"fm1": "smoke", "fm2": "fm1", "compile": "fm2",
                                       "rv1": "compile", "rv2": "rv1"})
        self.assertEqual(plan.ORDER_SEED, 173)
        self.assertEqual((plan.SMOKE_FM, plan.SMOKE_RV, plan.SMOKE_COMPILE),
                         ((1998, 7), (1876, 1374, 1812, 1793), (3, 1)))
        self.assertEqual((plan.SMOKE_FM_TICKETS, plan.SMOKE_RV_TICKETS, plan.SMOKE_PER_MODEL),
                         (2, 4, 9))
        self.assertEqual(len(plan.FM_ARMS) * len(plan.SMOKE_FM) + 1 + len(plan.SMOKE_RV),
                         plan.SMOKE_PER_MODEL)
        self.assertEqual(plan.FIGURES["asks"], {"first_match": 684, "compile": 20,
                                                "reviewer": 3486, "a_model": 4190,
                                                "both": 8380, "smoke": 18})
        self.assertEqual(plan.FIGURES["exception"], 51)

    def test_the_seed_is_no_earlier_plans(self):
        """Read below this plan's own, as `PLAN_DEFAULT.md`'s lesson asks: never
        the tree's largest."""
        from cause import plan as caplan
        from decided import plan as deplan
        from default import plan as dfplan
        from missing import plan as msplan
        from reported import plan as rpplan

        def prime(n: int) -> bool:
            return n > 1 and all(n % k for k in range(2, n))

        earlier = (caplan.ORDER_SEED, deplan.ORDER_SEED, rpplan.ORDER_SEED,
                   dfplan.ORDER_SEED, msplan.ORDER_SEED, RP.ORDER_SEED)
        self.assertNotIn(plan.ORDER_SEED, earlier)
        self.assertEqual(RP.ORDER_SEED, 167)
        self.assertTrue(prime(plan.ORDER_SEED))
        self.assertFalse(any(prime(n) for n in range(RP.ORDER_SEED + 1, plan.ORDER_SEED)))
        # and its streams are named apart from every earlier plan's
        self.assertNotEqual(plan.order_rng("fm1").random(),
                            random.Random(f"PLAN_REVIEWER/order/{RP.ORDER_SEED}/pass1").random())

    def test_the_paths_follow_out(self):
        with TempOut() as d:
            self.assertEqual(plan.ask_path("rv2"), d / "ask_rv2.json")
            self.assertEqual(plan.partial_path("smoke"), d / "ask_smoke.partial.jsonl")
            self.assertEqual(plan.sample_path(), d / "sample.json")
            self.assertEqual(plan.score_path(), d / "score.json")
        for bad in (plan.ask_path, plan.partial_path, plan.order_rng):
            with self.subTest(bad.__name__), self.assertRaises(ValueError):
                bad("pass1")

    def test_the_streams_are_string_seeded(self):
        for s in plan.SESSIONS:
            with self.subTest(s):
                self.assertEqual(plan.order_rng(s).random(),
                                 random.Random(f"PLAN_FAMILY/order/173/{s}").random())
        self.assertEqual(plan.draw_rng().random(), random.Random("PLAN_FAMILY/draw/173").random())

    def test_validity_is_section_zeros(self):
        for m in plan.KEYS:
            name, other = NAME[m], NAME[plan.KEYS[1 - plan.KEYS.index(m)]]
            for kind in ("fm", "rv"):
                with self.subTest(model=m, kind=kind):
                    for q in ACTIONS:
                        self.assertTrue(plan.valid(kind, name, None, {"action": q}, name))
                    for payload in ({}, {"action": "T4_NOWHERE"}, ANSWER, None,
                                    {"rules": [RULE]}):
                        self.assertFalse(plan.valid(kind, name, None, payload, name))
                    self.assertFalse(plan.valid(kind, name, "RuntimeError: 429",
                                                {"action": QUEUE}, name))
                    self.assertFalse(plan.valid(kind, name, None, {"action": QUEUE}, other))
                    self.assertFalse(plan.valid(kind, name, None, {"action": QUEUE}, None))
            with self.subTest(model=m, kind="compile"):
                self.assertTrue(plan.valid("compile", name, None, {"rules": [RULE]}, name))
                # a rule the DSL refuses still makes the ask valid: it is rejected and counted
                self.assertTrue(plan.valid("compile", name, None, {"rules": [REFUSED_RULE]}, name))
                for payload in ({"rules": []}, {}, {"rules": "x"}, {"action": QUEUE}, RULES,
                                None):
                    self.assertFalse(plan.valid("compile", name, None, payload, name))
                self.assertFalse(plan.valid("compile", name, "boom", {"rules": [RULE]}, name))
                self.assertFalse(plan.valid("compile", name, None, {"rules": [RULE]}, other))
                self.assertFalse(plan.valid("compile", name, None, {"rules": [RULE]}, None))
        # a provider of None accepts any: the scorer's reading of PLAN_MANUAL.md's compile
        self.assertTrue(plan.valid("compile", None, None, {"rules": [RULE]}, "Baidu"))
        self.assertTrue(plan.valid("compile", None, None, {"rules": [RULE]}, None))
        with self.assertRaises(ValueError):
            plan.valid("pair", None, None, {"action": QUEUE}, None)


# ---------------------------------------------------------------------------
# The asks
# ---------------------------------------------------------------------------

class TestTheAsks(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.design = population.build()

    def test_first_matchs_prompts_byte_for_byte_at_two_tickets(self):
        system = qprompts.system_prompt(qprompts.PLAIN, plan.FM_LEVEL)
        for t in plan.SMOKE_FM:
            for m in plan.KEYS:
                q, r = (self.design.asks[prompts.ask_id(m, prompts.prompt_id(lane, ticket=t))]
                        for lane in plan.FM_ARMS)
                for a in (q, r):
                    with self.subTest(ask=a.id):
                        self.assertEqual(a.messages(), fm_prompts.ask(a.lane, t, a.case).messages())
                        self.assertEqual(a.messages(), [
                            {"role": "system", "content": system},
                            {"role": "user", "content": qprompts.user_message(qprompts.PLAIN,
                                                                              a.case)}])
                        self.assertEqual(a.digest, qprompts.digest(a.system, a.user))
                        self.assertEqual((a.level, a.ticket, a.k, a.reask, a.kind),
                                         (3, t, 0, 0, "fm"))
                        for name in ACTIONS:
                            self.assertNotIn(name, a.user)
                # the two arms send the same messages, and differ in the request alone
                self.assertEqual(q.messages(), r.messages())
                self.assertEqual((q.id, r.id), (f"{m}/q:L3:{t}", f"{m}/r:L3:{t}"))
        figure = plan.FIGURES["prompts"]["first_match"]
        self.assertEqual((prompts.sha16(system), len(system)),
                         (figure["system_sha16"], figure["system_chars"]))

    def test_the_compiles_messages_byte_for_byte_at_two_levels(self):
        figure = plan.FIGURES["prompts"]["compile"]
        for lv in (0, 3):
            for m in plan.KEYS:
                a = self.design.asks[prompts.ask_id(m, prompts.compile_prompt(lv, 2))]
                with self.subTest(ask=a.id):
                    self.assertEqual(a.messages(), [dict(x) for x in m_prompts.compile_messages(lv)])
                    self.assertEqual(a.system, m_prompts.compile_system_prompt(lv))
                    self.assertEqual(a.user, m_prompts.COMPILE_USER)
                    self.assertEqual(a.user, "Escribe ahora la base de reglas completa.")
                    self.assertEqual((a.id, a.lane, a.level, a.k, a.ticket, a.kind),
                                     (f"{m}/C{lv}:2", "compile", lv, 2, None, "compile"))
                    self.assertEqual((prompts.sha16(a.system), len(a.system)),
                                     (figure["system_sha16"][lv], figure["system_chars"][lv]))

    def test_the_reviewers_prompts_byte_for_byte_at_two_tickets(self):
        cases = population.rv_pop.corpus()
        system = qprompts.system_prompt(qprompts.PLAIN, plan.RV_LEVEL)
        for t in (plan.SMOKE_RV[0], 71):
            for m in plan.KEYS:
                a = self.design.asks[prompts.ask_id(m, prompts.prompt_id("rv", ticket=t))]
                with self.subTest(ask=a.id):
                    self.assertEqual(a.messages(), rv_prompts.ask(t, cases[t]).messages())
                    self.assertEqual(a.messages(), [
                        {"role": "system", "content": system},
                        {"role": "user", "content": qprompts.user_message(qprompts.PLAIN,
                                                                          cases[t])}])
                    self.assertEqual((a.id, a.prompt, a.level, a.ticket, a.kind),
                                     (f"{m}/q:L1:{t}", rv_prompts.prompt_id(t), 1, t, "rv"))
                    for name in ACTIONS:
                        self.assertNotIn(name, a.user)
        figure = plan.FIGURES["prompts"]["reviewer"]
        self.assertEqual((prompts.sha16(system), len(system)),
                         (figure["system_sha16"], figure["system_chars"]))

    def test_at_the_digests_the_closed_stage_a_records_froze(self):
        samples = gates.closed_samples()
        session = json.loads(MP.compile_path("session").read_text())
        self.assertTrue(gates.the_first_match(self.design, samples["first_match"])["passes"])
        self.assertTrue(gates.the_compile(self.design, samples["compile"], session)["passes"])
        self.assertTrue(gates.the_reviewer(self.design, samples["reviewer"])["passes"])
        self.assertTrue(gates.the_same_messages(self.design)["passes"])
        self.assertTrue(gates.digests(self.design)["passes"])

    def test_the_ids_and_a_reask(self):
        self.assertEqual(prompts.compile_prompt(3, 2), "C3:2")
        self.assertEqual(prompts.prompt_id("q", ticket=17), "q:L3:17")
        self.assertEqual(prompts.prompt_id("r", ticket=17), "r:L3:17")
        self.assertEqual(prompts.prompt_id("rv", ticket=17), "q:L1:17")
        self.assertEqual(prompts.prompt_id("compile", level=0, k=5), "C0:5")
        self.assertEqual(prompts.ask_id("hy3", "q:L1:17", 2), "hy3/q:L1:17:r2")
        for bad in (lambda: prompts.compile_prompt(4, 1), lambda: prompts.compile_prompt(3, 0),
                    lambda: prompts.compile_prompt(3, 6), lambda: prompts.prompt_id("n", ticket=1),
                    lambda: prompts.ask_id("gpt", "q:L3:17"),
                    lambda: prompts.ask_id("hy3", "q:L1:17", plan.MAX_REASKS + 1),
                    lambda: prompts.ask_id("hy3", "q:L1:17", -1)):
            with self.assertRaises(ValueError):
                bad()
        a = self.design.asks["hy3/q:L1:71"]
        for k in range(1, plan.MAX_REASKS + 1):
            b = prompts.again(a, k)
            self.assertEqual((b.id, b.model, b.prompt, b.ticket, b.reask),
                             (f"hy3/q:L1:71:r{k}", "hy3", "q:L1:71", 71, k))
            self.assertEqual(b.messages(), a.messages())
            self.assertEqual(b.digest, a.digest)
        for lane in ("q", "r", "compile"):        # their retries stay within the ask
            with self.subTest(lane), self.assertRaises(ValueError):
                prompts.again(self.design.of("hy3", lane)[0], 1)


# ---------------------------------------------------------------------------
# The gate, and the order of events
# ---------------------------------------------------------------------------

class TestTheGateCountsEverySignature(unittest.TestCase):

    def test_blank_signed_and_a_blank_second_line(self):
        cases = (("**Signed by Sergi: ____ (date: ____)**\n", False),
                 ("**Signed by Sergi: Sergi Parpal (date: 2026-12-11)**\n", True),
                 ("**Signed by Sergi: Sergi Parpal (date: 2026-12-11)**\n"
                  "**Signed by Sergi: ____ (date: ____)**\n", False),
                 ("no signature line at all\n", False))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "PLAN.md"
            for text, ok in cases:
                path.write_text(text)
                with self.subTest(text=text):
                    self.assertEqual(plan.gate_signature(path)["passes"], ok)

    def test_the_plan_carries_one_signature_line(self):
        """§0's, and no other. Whether it is filled in is not pinned here: a test
        that pinned the draft's blank line would fail at the signature, as two of
        `PLAN_APPLY.md`'s did on 2026-10-23."""
        self.assertEqual(plan.gate_signature(REPO / "PLAN_FAMILY.md")["found"],
                         plan.MIN_SIGNATURES)
        self.assertEqual(plan.MIN_SIGNATURES, 1)


class TestNothingIsBuiltOrWrittenUnsigned(unittest.TestCase):

    def refuses(self, main, argv: list[str]) -> None:
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             mock.patch.object(gates, "run_checks",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch.object(askers, "asker",
                               side_effect=AssertionError("asker built")) as built, \
             mock.patch.object(population, "build",
                               side_effect=AssertionError("design built")) as design, \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write:
            with self.assertRaises(SystemExit):
                main(argv)
        for m in (checks, built, design, fetch, write):
            m.assert_not_called()

    def test_stage_b_refuses_before_anything(self):
        for s in plan.SESSIONS:
            with self.subTest(s):
                self.refuses(ask.main, ["--session", s])

    def test_the_free_writers_refuse_too(self):
        self.refuses(sample.main, [])
        self.refuses(score.main, [])

    def test_the_dry_runs_build_no_client_need_no_key_and_write_nothing(self):
        """Stage C's included, which reads no session and no Stage A record: before
        the signature neither exists."""
        with mock.patch.dict(os.environ), \
             mock.patch.object(gates, "run_checks", return_value=fake_checks()), \
             mock.patch.object(gates, "report"), \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(askers, "asker",
                               side_effect=AssertionError("asker built")) as built, \
             mock.patch.object(ask, "sample_matches",
                               side_effect=AssertionError("Stage A read")) as matched, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             mock.patch("builtins.print"):
            os.environ.pop("OPENROUTER_API_KEY", None)
            for main in (ask.main, sample.main, score.main):
                with self.subTest(main.__module__):
                    self.assertEqual(main(["--dry-run"]), 0)
        for m in (fetch, built, matched, write):
            m.assert_not_called()

    def test_a_failed_check_fails_the_dry_run(self):
        with mock.patch.object(gates, "run_checks", return_value=fake_checks(False)), \
             mock.patch.object(gates, "report"), mock.patch("builtins.print"):
            for main in (ask.main, sample.main, score.main):
                with self.subTest(main.__module__):
                    self.assertEqual(main(["--dry-run"]), 1)

    def test_a_session_out_of_its_turn_refuses_before_the_key(self):
        with TempOut(), \
             mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(gates, "run_checks",
                               side_effect=AssertionError("checks ran")) as checks:
            for s in plan.SESSIONS[1:]:
                with self.subTest(s), self.assertRaises(SystemExit):
                    ask.main(["--session", s])
        fetch.assert_not_called()
        checks.assert_not_called()


# ---------------------------------------------------------------------------
# The design
# ---------------------------------------------------------------------------

class TestTheDesign(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        from manual import instrument as MI
        cls.design = population.build()
        cls.point = gates.ticket_points(MI.space())
        union: set[int] = set()
        for tag in plan.L_RUNS:
            union |= set(NG.load(tag).m.pools[plan.POOL].tickets)
        cls.no_pool = sorted(t for t, x in cls.point.items() if x not in union)

    def test_every_ask_of_both_models(self):
        want = {"q": 171, "r": 171, "compile": 20, "rv": 1743}
        for m in plan.KEYS:
            for lane, n in want.items():
                with self.subTest(model=m, lane=lane):
                    asks = self.design.of(m, lane)
                    self.assertEqual(len(asks), n)
                    self.assertTrue(all(a.id == f"{m}/{a.prompt}" for a in asks))
        # each prompt once a model; the sessions ask first match and the reviewer twice
        self.assertEqual(len(self.design.asks), 2 * sum(want.values()))
        self.assertEqual(sum(len(self.design.sessions[s]) for s in plan.KIND_OF_SESSION),
                         plan.FIGURES["asks"]["both"])
        self.assertEqual(len(self.design.decisions), plan.FM_DECISIONS)
        self.assertEqual(sorted(t for t, _ in population.fm_tickets(self.design.fm)),
                         sorted(a.ticket for a in self.design.of("hy3", "q")))
        self.assertTrue(all(a.reask == 0 for a in self.design.asks.values()))

    def test_each_session_asks_every_prompt_of_its_kind_once_in_its_seeded_order(self):
        for s, kind in plan.KIND_OF_SESSION.items():
            with self.subTest(s):
                every = sorted(i for i, a in self.design.asks.items() if a.kind == kind)
                self.assertEqual(sorted(self.design.sessions[s]), every)
                order = list(every)
                plan.order_rng(s).shuffle(order)
                self.assertEqual(self.design.sessions[s], order)
                # both models, interleaved in one order
                models = [self.design.asks[i].model for i in self.design.sessions[s]]
                self.assertEqual(Counter(models), {m: len(every) // 2 for m in plan.KEYS})
                self.assertNotEqual(models, sorted(models))
        self.assertNotEqual(self.design.sessions["fm1"], self.design.sessions["fm2"])
        self.assertNotEqual(self.design.sessions["rv1"], self.design.sessions["rv2"])

    def test_the_smoke_run_is_the_frozen_draw_and_lies_in_no_pool(self):
        smoke = self.design.sessions["smoke"]
        order = sorted(population.smoke_ids())
        plan.order_rng("smoke").shuffle(order)
        self.assertEqual(smoke, order)
        self.assertEqual(len(smoke), plan.FIGURES["asks"]["smoke"])
        for m in plan.KEYS:
            mine = [self.design.asks[i] for i in smoke if self.design.asks[i].model == m]
            self.assertEqual(len(mine), plan.SMOKE_PER_MODEL)
            self.assertEqual(Counter(a.lane for a in mine),
                             {"q": 2, "r": 2, "compile": 1, "rv": 4})
            self.assertEqual({a.ticket for a in mine if a.kind == "fm"}, set(plan.SMOKE_FM))
            self.assertEqual([a.prompt for a in mine if a.lane == "compile"], ["C3:1"])
            self.assertEqual({a.ticket for a in mine if a.lane == "rv"}, set(plan.SMOKE_RV))
        rng = plan.draw_rng()
        fm = [t for t, _ in population.fm_tickets(self.design.fm)]
        self.assertEqual(tuple(rng.sample(fm, plan.SMOKE_FM_TICKETS)), plan.SMOKE_FM)
        self.assertEqual(tuple(rng.sample(self.no_pool, plan.SMOKE_RV_TICKETS)), plan.SMOKE_RV)
        self.assertEqual(len(self.no_pool), gates.NO_POOL)
        self.assertTrue(set(plan.SMOKE_RV) <= set(self.no_pool))
        self.assertTrue(gates.the_sessions(self.design, self.no_pool)["passes"])

    def test_the_populations_and_section_zeros_figures(self):
        samples = gates.closed_samples()
        session = json.loads(MP.compile_path("session").read_text())
        self.assertTrue(gates.the_populations(self.design, samples, session)["passes"])
        got = gates.the_figures(self.design)
        self.assertEqual(got["not_back"], [])
        self.assertTrue(got["passes"])

    def test_the_reasks_the_guard_the_flag_and_the_askers_path(self):
        self.assertTrue(gates.the_reasks(self.design)["passes"])
        self.assertTrue(gates.the_guard()["passes"])
        self.assertTrue(gates.the_askers_flag(self.design)["passes"])
        self.assertTrue(gates.no_label_on_the_askers_path()["passes"])
        self.assertEqual(gates.ASKER_PATH, ("plan.py", "prompts.py", "population.py",
                                            "askers.py", "ask.py"))


# ---------------------------------------------------------------------------
# The request, and Stage B
# ---------------------------------------------------------------------------

class TestTheRequest(unittest.TestCase):

    def test_what_the_sdk_receives_on_a_first_attempt_and_on_a_retry(self):
        """The first call fails upstream, so the asker sends the same messages
        again after its wait (§2.7): the retry is the same request without
        `response_format`."""
        design = population.build()
        for m in plan.KEYS:
            for lane in plan.LANES:
                with self.subTest(model=m, lane=lane):
                    a = design.of(m, lane)[0]
                    calls: list[int] = []

                    def script(kwargs, calls=calls):
                        calls.append(1)
                        if len(calls) == 1:
                            raise RuntimeError("upstream 502")
                        return answers(kwargs)

                    client = Pinned(script)
                    waits: list[float] = []
                    with fake_sdk(openai=client):
                        got = askers.live(m, lane, sleep=waits.append).ask(a.messages())
                    first, retry = client.peticiones
                    effort, budget = EFFORT_AND_BUDGET[lane]
                    self.assertEqual(first, {
                        "model": plan.MODELS[m], "messages": a.messages(), "max_tokens": budget,
                        "temperature": 0, "response_format": {"type": "json_object"},
                        "extra_body": {"reasoning": {"effort": effort},
                                       "provider": plan.PINS[m]}})
                    self.assertEqual(retry, {k: v for k, v in first.items()
                                             if k != "response_format"})
                    self.assertEqual(first, askers.request(m, lane, a.messages(), 0))
                    self.assertEqual(retry, askers.request(m, lane, a.messages(), 1))
                    self.assertEqual(waits, [plan.CALL_RETRY_WAIT[0]])
                    self.assertEqual(len(got.call_attempts), 2)
                    self.assertEqual(got.call_attempts[-1]["provider"], NAME[m])
                    self.assertTrue(plan.valid(a.kind, NAME[m], None, got.payload,
                                               ask.served_by(got.call_attempts)))

    def test_the_closed_records_sent_the_same(self):
        design = population.build()
        self.assertTrue(gates.the_requests(design, score.closed_records())["passes"])


class Interrupting:
    """A worker's askers that raise after `n` asks between them, as a ^C does."""

    def __init__(self, n: int):
        self.n, self.k = n, 0

    def worker(self, session: str):
        def make(hold):
            return {key: self.Wrapped(self, live)
                    for key, live in askers.worker(session, sleep=hold).items()}
        return make

    class Wrapped:
        def __init__(self, outer: "Interrupting", inner):
            self.outer, self.inner = outer, inner

        def ask(self, messages):
            self.outer.k += 1
            if self.outer.k == self.outer.n:
                raise KeyboardInterrupt
            return self.inner.ask(messages)


class Failing:
    def ask(self, messages):
        raise aprotocol.ProposalFailed("failed", None, 3, [])


class Ticking:
    """A clock that moves a fixed step at every reading."""

    def __init__(self, step: float):
        self.t, self.step = 0.0, step

    def __call__(self) -> float:
        self.t += self.step
        return self.t


class TestStageB(unittest.TestCase):

    def setUp(self):
        self.design = small(population.build())

    def ids(self, session: str) -> list[str]:
        return self.design.sessions[session]

    def run_session(self, session: str, out: Path, make, workers: int = 1, clock=None):
        kwargs = {"clock": clock} if clock else {}
        return ask.run_session(session, self.design, make, out / f"{session}.jsonl",
                               ask.protocol_header(session, "x", workers), workers, **kwargs)

    def answered(self, session: str, script, workers: int = 1, client=Pinned):
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=client(script)), \
             mock.patch("builtins.print") as printed:
            asks, rows, resumed = self.run_session(session, Path(d), factory(session), workers)
        return asks, rows, resumed, printed

    def abstaining(self, session: str) -> dict[str, list[int]]:
        return {m: sorted(self.design.asks[i].ticket for i in self.ids(session)
                          if self.design.asks[i].model == m) for m in plan.KEYS}

    def test_a_session_keeps_every_attempt_the_provider_the_reasoning_and_no_label(self):
        asks, rows, resumed, _ = self.answered("smoke", answers)
        self.assertEqual([r["id"] for r in rows], self.ids("smoke"))
        self.assertEqual([a.id for a in asks], self.ids("smoke"))
        self.assertEqual(resumed, [])
        for r in rows:
            with self.subTest(r["id"]):
                a = self.design.asks[r["id"]]
                on = a.lane in plan.ON
                self.assertTrue(r["valid"])
                self.assertEqual((r["model"], r["lane"], r["kind"], r["prompt"], r["ticket"],
                                  r["level"], r["k"], r["reask"], r["digest"]),
                                 (a.model, a.lane, a.kind, a.prompt, a.ticket, a.level, a.k, 0,
                                  self.design.digests[a.id]))
                self.assertEqual(r["served_by"], NAME[a.model])
                self.assertEqual(r["call_attempts"][-1]["provider"], NAME[a.model])
                self.assertEqual(r["payload"], json.loads(RULES if a.lane == "compile"
                                                          else ANSWER))
                self.assertEqual(r["reasoning"], Pinned.REASONING if on else None)
                self.assertEqual(r["call_attempts"][-1]["reasoning_tokens"], 321 if on else 0)
                self.assertEqual((r["failure"], r["finish_reason"]), (None, "stop"))
                self.assertFalse({"truth", "correct", "right", "class", "label", "y"} & set(r))
        self.assertEqual(ask.mark_read(rows), {m: [] for m in plan.KEYS})
        self.assertTrue(all(r["read"] for r in rows))

    def test_four_at_a_time_keep_every_row_in_its_place(self):
        _, rows, _, _ = self.answered("smoke", answers, workers=plan.WORKERS)
        self.assertEqual([r["id"] for r in rows], self.ids("smoke"))
        self.assertEqual([r["position"] for r in rows], list(range(len(rows))))
        self.assertTrue(all(r["valid"] for r in rows))

    def test_the_console_prints_counts_and_never_a_queue(self):
        _, rows, _, printed = self.answered("smoke", answers)
        out = " ".join(str(x) for c in printed.call_args_list for x in c.args)
        self.assertIn(f"{len(rows)}/{len(rows)}", out)
        for q in ACTIONS:
            with self.subTest(q):
                self.assertNotIn(q, out)
        counted = ask.counts(rows)
        self.assertEqual(set(counted), set(plan.KEYS))
        self.assertNotIn("action", json.dumps(counted))

    def test_what_is_not_valid_at_the_reviewer_is_asked_again_twice_and_abstains(self):
        """An empty object, a ninth queue, another provider's answer: each is kept
        whole, never valid, and its ticket asked again with the same messages."""
        for script, client in ((lambda kw: "{}", Pinned),
                               (lambda kw: json.dumps({"action": "T4_NOWHERE"}), Pinned),
                               (answers, OpenRouterShapedClient)):
            with self.subTest(client.__name__):
                asks, rows, _, _ = self.answered("rv1", script, client=client)
                k = len(self.ids("rv1"))
                self.assertEqual(Counter(r["reask"] for r in rows), {0: k, 1: k, 2: k})
                self.assertFalse(any(r["valid"] for r in rows))
                self.assertEqual(len(asks), 3 * k)
                again = [r for r in rows if r["reask"]]
                self.assertTrue(all(r["digest"] == self.design.digests[f"{r['model']}/{r['prompt']}"]
                                    for r in again))
                self.assertTrue(all(r["id"].endswith(f":r{r['reask']}") for r in again))
                self.assertEqual(ask.mark_read(rows), self.abstaining("rv1"))
                for m in plan.KEYS:
                    self.assertEqual(set(score.rv_answers(rows, NAME[m], m).values()) - {None},
                                     set())

    def test_first_match_and_the_compile_are_never_asked_again(self):
        for session in ("fm1", "compile"):
            with self.subTest(session):
                asks, rows, _, _ = self.answered(session, lambda kw: "{}")
                k = len(self.ids(session))
                self.assertEqual(Counter(r["reask"] for r in rows), {0: k})
                self.assertEqual(len(asks), k)
                self.assertFalse(any(r["valid"] for r in rows))
                self.assertEqual(ask.mark_read(rows), {m: [] for m in plan.KEYS})
                self.assertFalse(any(r["read"] for r in rows))

    def test_a_reask_that_answers_is_the_one_read(self):
        _, rows, _, _ = self.answered("rv1", PerPrompt("{}", ANSWER))
        k = len(self.ids("rv1"))
        self.assertEqual(Counter(r["reask"] for r in rows), {0: k, 1: k})
        self.assertEqual(ask.mark_read(rows), {m: [] for m in plan.KEYS})
        self.assertEqual({r["reask"] for r in rows if r["read"]}, {1})
        for m in plan.KEYS:
            got = score.rv_answers(rows, NAME[m], m)
            self.assertEqual(set(got.values()) | {QUEUE}, {QUEUE})

    def test_a_ticket_with_no_valid_answer_abstains_alone_and_for_its_model(self):
        a = self.design.asks[self.ids("rv1")[3]]
        _, rows, _, _ = self.answered("rv1", PerPrompt("{}", only=(plan.MODELS[a.model], a.user)))
        self.assertEqual(len(rows), len(self.ids("rv1")) + 2)
        want = {m: [] for m in plan.KEYS}
        want[a.model] = [a.ticket]
        self.assertEqual(ask.mark_read(rows), want)
        got = score.rv_answers(rows, NAME[a.model], a.model)
        self.assertIsNone(got[a.ticket])
        self.assertEqual(sum(1 for q in got.values() if q == QUEUE), len(got) - 1)

    def test_a_failed_call_is_kept_asked_again_and_abstains(self):
        a = self.design.asks[self.ids("rv1")[2]]
        _, rows, _, _ = self.answered("rv1", PerPrompt("no es json",
                                                       only=(plan.MODELS[a.model], a.user)))
        failed = [r for r in rows if r["failure"]]
        self.assertEqual([r["reask"] for r in failed], [0, 1, 2])
        self.assertTrue(all(r["prompt"] == a.prompt and r["model"] == a.model and not r["valid"]
                            for r in failed))
        # within each ask, the asker tried three times, retrying the parse with v1's message
        self.assertTrue(all(r["attempts"] == plan.MAX_RETRIES + 1 for r in failed))
        self.assertEqual(ask.mark_read(rows)[a.model], [a.ticket])

    def test_an_interrupted_session_resumes_where_it_stopped_keeping_its_seconds(self):
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=Pinned(answers)), \
             mock.patch("builtins.print"):
            with self.assertRaises(KeyboardInterrupt):
                self.run_session("rv1", Path(d), Interrupting(4).worker("rv1"),
                                 clock=Ticking(7.0))
            lines = (Path(d) / "rv1.jsonl").read_text().splitlines()
            first = [json.loads(x) for x in lines[1:]]
            _, rows, resumed = self.run_session("rv1", Path(d), factory("rv1"), clock=Ticking(2.0))
        self.assertEqual(len(first), 3)
        self.assertEqual([r["id"] for r in rows], self.ids("rv1"))
        self.assertEqual(len(resumed), 1)
        kept = {r["id"]: r["seconds"] for r in first}
        for r in rows:
            with self.subTest(r["id"]):
                self.assertEqual(r["seconds"], kept.get(r["id"], 2.0))

    def test_an_outage_stops_the_session_without_recording_it(self):
        failing = {(k, lane): Failing() for k in plan.KEYS for lane in plan.LANES}
        with tempfile.TemporaryDirectory() as d, mock.patch("builtins.print"):
            with self.assertRaises(ask.Outage):
                self.run_session("rv1", Path(d), lambda hold: failing)
            lines = (Path(d) / "rv1.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 1)          # the header, and no failure

    def test_a_rate_limit_through_every_wait_stops_it_unrecorded(self):
        def refused(kwargs):
            raise RateLimitError("Error code: 429")

        waits: list[float] = []
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=Pinned(refused)), \
             mock.patch("builtins.print"):
            with self.assertRaises(erun.Outage):
                self.run_session("rv1", Path(d), factory("rv1", sleep=waits.append))
            lines = (Path(d) / "rv1.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 1)
        for w in rl_plan.RATE_LIMIT_WAIT:
            self.assertIn(w, waits)

    def test_a_partial_left_under_another_protocol_is_refused(self):
        with tempfile.TemporaryDirectory() as d, mock.patch("builtins.print"):
            path = Path(d) / "rv1.jsonl"
            path.write_text(json.dumps({"protocol": "another"}) + "\n")
            with self.assertRaises(SystemExit):
                self.run_session("rv1", Path(d), lambda hold: {})

    def test_the_smoke_run_end_to_end_and_the_turns(self):
        design = population.build()
        with TempOut(), fake_sdk(openai=Pinned(answers)), \
             mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch("reuse.run.fetch_key_info", return_value=API_KEY), \
             mock.patch.object(gates, "run_checks", return_value=fake_checks(design=design)), \
             mock.patch.object(gates, "report"), \
             mock.patch.object(ask, "sample_matches", return_value=(True, "the design")), \
             mock.patch.object(ask, "sample_sha256", return_value="x"), \
             mock.patch("builtins.print") as printed:
            self.assertEqual(ask.main(["--session", "smoke"]), 0)
            ok, why = ask.smoke_check()
            self.assertTrue(ok, why)
            self.assertTrue(ask.turn_check("fm1")[0])
            for later in ("fm2", "compile", "rv1", "rv2"):
                self.assertFalse(ask.turn_check(later)[0])
            self.assertEqual(ask.workers_for("fm1"), plan.WORKERS)
            rec = json.loads(plan.ask_path("smoke").read_text())
            self.assertEqual((rec["models"], rec["pins"], rec["provider_names"]),
                             (plan.MODELS, plan.PINS, plan.PROVIDER_NAMES))
            self.assertEqual((rec["session"], rec["workers"], rec["stage"]),
                             ("smoke", plan.WORKERS, "B"))
            self.assertEqual(rec["asks_by_round"], {m: {"0": plan.SMOKE_PER_MODEL}
                                                    for m in plan.KEYS})
            self.assertEqual(rec["abstaining"], {m: [] for m in plan.KEYS})
            self.assertEqual(sorted(r["id"] for r in rec["rows"] if r["read"]),
                             sorted(design.sessions["smoke"]))
            self.assertIsNotNone(rec["first_kept"])
            self.assertFalse(plan.partial_path("smoke").exists())
            out = " ".join(str(x) for c in printed.call_args_list for x in c.args)
            for q in ACTIONS:
                self.assertNotIn(q, out)
            with self.assertRaises(SystemExit):     # never over a paid record
                ask.main(["--session", "smoke"])


class TestTheSmokeCheck(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.design = population.build()

    def attempt(self, model: str, lane: str, **change) -> dict:
        on = lane in plan.ON
        return {"provider": NAME[model], "finish_reason": "stop",
                "reasoning_tokens": 9 if on else 0, "error": None, **change}

    def record(self, first: dict | None = None, attempts: list | None = None) -> dict:
        """The smoke record, every row valid, with the first row changed."""
        rows = []
        for i in self.design.sessions["smoke"]:
            a = self.design.asks[i]
            rows.append({"id": a.id, "model": a.model, "lane": a.lane, "prompt": a.prompt,
                         "ticket": a.ticket, "valid": True,
                         "call_attempts": [self.attempt(a.model, a.lane)]})
        if first:
            rows[0] = {**rows[0], **first}
        if attempts is not None:
            rows[0]["call_attempts"] = attempts
        return {**json.loads(json.dumps(ask.protocol())), "rows": rows}

    def on_row(self, rec: dict) -> dict:
        return next(r for r in rec["rows"] if r["lane"] in plan.ON)

    def check(self, rec: dict) -> tuple[bool, str]:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "smoke.json"
            path.write_text(json.dumps(rec))
            return ask.smoke_check(path)

    def test_it_passes_and_fails_where_it_should(self):
        self.assertTrue(self.check(self.record())[0])
        self.assertFalse(self.check(self.record(first={"valid": False}))[0])
        self.assertFalse(self.check(self.record(first={"prompt": "q:L3:0"}))[0])
        rec = self.record()
        row = rec["rows"][0]
        row["call_attempts"] = [self.attempt(row["model"], row["lane"], provider="Baidu")]
        self.assertFalse(self.check(rec)[0])
        for change in ({"reasoning_tokens": 0}, {"finish_reason": "length"}):
            with self.subTest(change):
                rec = self.record()
                row = self.on_row(rec)
                row["call_attempts"] = [self.attempt(row["model"], row["lane"], **change)]
                self.assertFalse(self.check(rec)[0])
        rec = self.record()
        rec["pins"] = {**plan.PINS, "hy3": {"order": ["baidu"], "allow_fallbacks": False}}
        self.assertFalse(self.check(rec)[0])

    def test_an_off_lane_that_reasoned_is_reported_and_does_not_fail_it(self):
        rec = self.record()
        off = [r for r in rec["rows"] if r["lane"] in plan.OFF and r["model"] == "hy3"]
        for r in off:
            r["call_attempts"] = [self.attempt("hy3", r["lane"], reasoning_tokens=40)]
        ok, why = self.check(rec)
        self.assertTrue(ok, why)
        self.assertIn(f"hy3 {len(off)}", why)
        self.assertIn("deepseek 0", why)

    def test_a_refusal_for_the_rate_is_not_read_and_sends_the_sessions_to_one_ask(self):
        rec = self.record()
        row = self.on_row(rec)
        row["call_attempts"] = [{"provider": None, "error": plan.RATE_LIMITED},
                                self.attempt(row["model"], row["lane"])]
        ok, why = self.check(rec)
        self.assertTrue(ok, why)
        self.assertIn("one ask at a time", why)
        with TempOut():
            self.assertEqual(ask.workers_for("rv1"), plan.WORKERS)
            plan.ask_path("smoke").parent.mkdir(parents=True, exist_ok=True)
            plan.ask_path("smoke").write_text(json.dumps(rec))
            for s in plan.SESSIONS[1:]:
                self.assertEqual(ask.workers_for(s), 1)
            self.assertEqual(ask.workers_for("smoke"), plan.WORKERS)
            plan.ask_path("smoke").write_text(json.dumps(self.record()))
            self.assertEqual(ask.workers_for("rv2"), plan.WORKERS)


# ---------------------------------------------------------------------------
# Stage C, on statistics written by hand
# ---------------------------------------------------------------------------

def unit(i: int, run: int, y: str = QUEUE, q=(QUEUE, QUEUE), r=(QUEUE, QUEUE)) -> score.Unit:
    return score.Unit(id=f"d{i}", run=run, ticket=i, y=y, hit=("H07",), queues=(y,), q=q, r=r)


def decisions(n: int = 30, lane: str = "r", wrong=(), missing=()) -> list[score.Unit]:
    """`n` decisions over three runs, one ticket each, answered right in both
    passes on `lane` but wrong at `wrong`, and without a valid pass-2 answer at
    `missing`."""
    out = []
    for i in range(n):
        a = OTHER if i in wrong else QUEUE
        out.append(unit(i, 1 + i % 3, **{lane: (a, None if i in missing else a)}))
    return out


def compiled(*points: int, level: int = 3, valid: bool = True) -> list[dict]:
    return [{"valid": valid, "level": level, "space": F(p, plan.N_SPACE)} for p in points]


def rv_stats(share=F(4, 5), share2=None, outside=50000, outside2=None, loo=None, pool=0,
             pool2=0, in_fifty=0, of=500) -> dict:
    """One run as `score.summary_of` gives it for one model: by default far above
    every line."""
    share2 = share if share2 is None else share2
    outside2 = outside if outside2 is None else outside2
    return {"model": {"pass1": {"share": share, "outside": outside},
                      "pass2": {"share": share2, "outside": outside2}},
            "leave_one_out": (loo if loo is not None
                              else [{"share": share, "outside": outside}] * plan.ROW_BUDGET),
            "abstaining": {"pass1": {"pool": pool, "of": of, "in_fifty": in_fifty},
                           "pass2": {"pool": pool2, "of": of, "in_fifty": 0}}}


def one_out(k: int, share, base) -> list[dict]:
    loo = [{"share": base, "outside": 50000} for _ in range(plan.ROW_BUDGET)]
    loo[k] = {"share": share, "outside": 50000}
    return loo


def fa_e(**by_tag) -> dict:
    return score.reviewer_row({t: by_tag.get(t, rv_stats()) for t in plan.L_RUNS})


def sec(k: int, answered: int = 51, n: int = 51) -> dict:
    """`sec_of` over `n` tickets: `answered` of them answered, `k` naming security."""
    tickets = list(range(n))
    answers_ = {t: (plan.SECURITY if t < k else QUEUE) if t < answered else None
                for t in tickets}
    return score.sec_of(answers_, tickets)


def valid_rows(n: int, reasoning: int, provider: str = "Tencent") -> list[dict]:
    return [{"failure": None, "payload": {"action": QUEUE}, "served_by": provider,
             "call_attempts": [{"reasoning_tokens": 7 if i < reasoning else 0}]}
            for i in range(n)]


class TestStageCOnRowsWrittenByHand(unittest.TestCase):

    def test_the_off_arms_rule(self):
        got = score.off_rule(valid_rows(10, 1), "fm", "Tencent")
        self.assertEqual((got["valid"], got["reasoning"], got["no_value"]), (10, 1, False))
        self.assertEqual(got["share"]["fraction"], NG.frac(F(1, 10)))    # one in ten has value
        self.assertTrue(score.off_rule(valid_rows(10, 2), "fm", "Tencent")["no_value"])
        # invalid answers and another provider's are not read
        rows = valid_rows(10, 1) + [{**r, "failure": "boom"} for r in valid_rows(5, 5)] \
            + valid_rows(5, 5, provider="DeepInfra")
        got = score.off_rule(rows, "fm", "Tencent")
        self.assertEqual((got["valid"], got["reasoning"], got["no_value"]), (10, 1, False))
        self.assertEqual(score.off_rule([], "fm", "Tencent"),
                         {"valid": 0, "reasoning": 0, "share": None, "no_value": False})
        self.assertFalse(score.carries_reasoning({"call_attempts": [
            {"error": plan.RATE_LIMITED}, {"reasoning_tokens": 0}]}))
        self.assertTrue(score.carries_reasoning({"call_attempts": [{"reasoning_tokens": 1}]}))

    def test_first_match_far_from_the_line_and_on_its_side(self):
        b = score.fm_row(decisions(), "r", ">=")
        self.assertEqual((b["verdict"], b["holds"], b["thin"]), ("holds", True, False))
        self.assertEqual(b["value"], {"fraction": "1", "decimal": 1.0, "right": 60, "of": 60})
        self.assertEqual(sorted(b["per_run"]), ["L3r1", "L3r2", "L3r3"])
        c = score.fm_row(decisions(), "r", "<")           # FA-c reads the line the other way
        self.assertEqual((c["verdict"], c["holds"], c["thin"]), ("refuted", False, False))
        low = decisions(lane="q", wrong=range(6))          # 4/5, two wrong in each run
        c = score.fm_row(low, "q", "<", score.off_rule([], "fm", "Tencent"))
        self.assertEqual((c["verdict"], c["thin"], c["value"]["fraction"]),
                         ("holds", False, NG.frac(F(4, 5))))
        self.assertEqual(score.fm_row(low, "q", ">=")["verdict"], "refuted")

    def test_first_match_at_the_line_is_a_hold_for_fa_b_and_thin(self):
        tie = decisions(wrong=(0, 1, 2))                  # 27/30, one wrong in each run
        b, c = score.fm_row(tie, "r", ">="), score.fm_row(tie, "r", "<")
        self.assertEqual(b["value"]["fraction"], NG.frac(plan.FM_E_LINE))
        self.assertEqual((b["verdict"], c["verdict"]), ("holds", "refuted"))
        self.assertTrue(b["thin"] and c["thin"])
        self.assertTrue(b["thin_because"]["within_one_se"])
        self.assertEqual(b["thin_because"]["dropping_one_run_flips"], [])

    def test_first_match_a_run_that_dropped_turns_it_is_thin(self):
        us = decisions(wrong=(2, 5, 8))                   # 27/30, all three wrong in run 3
        b = score.fm_row(us, "r", ">=")
        self.assertEqual((b["verdict"], b["thin"]), ("holds", True))
        self.assertEqual(b["thin_because"]["dropping_one_run_flips"], ["L3r1", "L3r2"])

    def test_first_match_without_both_passes_has_no_value(self):
        got = score.fm_row(decisions(n=20, missing=(0, 1)), "r", ">=")    # 1/10 missing
        self.assertEqual((got["verdict"], got["holds"], got["thin"], got["unadjudicable"]),
                         ("unadjudicable", None, None, True))
        self.assertTrue(got["why"])
        got = score.fm_row(decisions(n=20, missing=(0,)), "r", ">=")       # 1/20 has value
        self.assertEqual((got["verdict"], got["missing"], got["read"]), ("holds", 1, 19))

    def test_first_match_under_an_off_arm_that_reasoned_has_no_value(self):
        us = decisions(lane="q", wrong=range(6))
        reasoned = score.off_rule(valid_rows(10, 2), "fm", "Tencent")
        got = score.fm_row(us, "q", "<", reasoned)
        self.assertEqual((got["verdict"], got["holds"]), ("unadjudicable", None))
        self.assertTrue(got["off_arm"]["no_value"])
        fine = score.off_rule(valid_rows(10, 1), "fm", "Tencent")
        self.assertEqual(score.fm_row(us, "q", "<", fine)["verdict"], "holds")

    def test_fm_ds_difference(self):
        us = [unit(i, 1 + i % 3, q=(OTHER, OTHER)) for i in range(9)]
        got = score.fm_difference(us)
        self.assertEqual((got["read"], got["value"]["fraction"], got["acc_q"]["fraction"],
                          got["acc_r"]["fraction"]), (9, "1", "0", "1"))
        self.assertEqual(score.fm_difference([]), {"read": 0, "value": None, "acc_q": None,
                                                   "acc_r": None})

    def test_the_compile_by_its_median_and_its_thin_label(self):
        got = score.compile_row(compiled(*[130000] * 5), None)
        self.assertEqual((got["verdict"], got["holds"], got["thin"], got["valid"]),
                         ("holds", True, False, 5))
        self.assertEqual(got["value"], {"fraction": NG.frac(F(130000, plan.N_SPACE)),
                                        "decimal": 130000 / plan.N_SPACE, "points": 130000,
                                        "of": plan.N_SPACE})
        got = score.compile_row(compiled(130000, 130000, 120000), None)
        self.assertEqual((got["verdict"], got["thin"]), ("holds", True))
        self.assertEqual(score.compile_row(compiled(LINE_POINTS, LINE_POINTS, LINE_POINTS),
                                           None)["verdict"], "holds")
        got = score.compile_row(compiled(LINE_POINTS - 1, 120000, 130000), None)
        self.assertEqual((got["verdict"], got["thin"]), ("refuted", True))

    def test_the_compile_without_three_valid_asks_or_under_reasoning_has_no_value(self):
        asks = (compiled(130000, 130000) + compiled(130000, valid=False)
                + compiled(130000, 130000, level=2))
        got = score.compile_row(asks, None)
        self.assertEqual((got["verdict"], got["valid"]), ("unadjudicable", 2))
        reasoned = {"no_value": True}
        got = score.compile_row(compiled(*[130000] * 5), reasoned)
        self.assertEqual((got["verdict"], got["holds"], got["thin"]), ("unadjudicable", None,
                                                                       None))

    def test_a_compile_the_dsl_refuses_is_read_without_a_raise(self):
        """`PLAN_DEFAULT.md`'s lesson: a shared classifier met an input no closed
        record held. Every rule refused leaves the space undecided."""
        rows = [{"id": f"hy3/C3:{k}", "position": k, "level": 3, "k": k, "failure": None,
                 "served_by": "Tencent", "payload": payload, "call_attempts": []}
                for k, payload in enumerate((
                    {"rules": [REFUSED_RULE]},
                    {"rules": ["siempre T1"]},
                    {"rules": [{**RULE, "action": "T4_NOWHERE"}]},
                    {"rules": [{"conditions": [], "action": OTHER}]},
                    {"rules": [RULE, REFUSED_RULE]},
                    "no es un objeto"), 1)]
        asks = score.compile_asks(rows, "Tencent", halves=False)
        self.assertEqual([x["valid"] for x in asks], [True] * 5 + [False])
        for x in asks[:4]:
            self.assertEqual((len(x["rejected"]), x["space"]), (1, 0))
        self.assertEqual(len(asks[4]["rejected"]), 1)
        self.assertGreater(asks[4]["space"], 0)
        self.assertNotIn("space", asks[5])
        got = score.compile_row(asks, None)
        self.assertEqual((got["verdict"], got["valid"]), ("refuted", 5))

    def test_fa_e_exchanges_rv_a(self):
        far = fa_e()                                       # RV-a holds: FA-e refuted
        self.assertEqual((far["verdict"], far["holds"], far["thin"]), ("refuted", False, False))
        self.assertEqual((far["side"], far["exchanges"]), ("<= in some run", "RV-a"))
        self.assertTrue(all(p["above_line"] for p in far["per_run"].values()))
        at = fa_e(l_r2=rv_stats(share=plan.NE_A_LINE["l_r2"]))     # at the line holds
        self.assertEqual((at["verdict"], at["holds"], at["thin"]), ("holds", True, False))
        self.assertFalse(at["per_run"]["l_r2"]["above_line"])
        self.assertEqual(at["per_run"]["l_r2"]["value"]["fraction"],
                         NG.frac(plan.NE_A_LINE["l_r2"]))

    def test_fa_e_thin_by_rv_as_rules(self):
        # an answer left out that turns a run, in a run above its line
        got = fa_e(l_r1=rv_stats(loo=one_out(7, F(1, 2), F(4, 5))))
        self.assertEqual((got["verdict"], got["thin"]), ("refuted", True))
        self.assertEqual(got["per_run"]["l_r1"]["left_out_turning"], [7])
        # pass 2 on the other side
        self.assertTrue(fa_e(l_r3=rv_stats(share2=F(1, 2)))["thin"])
        # an abstention among the fifty
        self.assertTrue(fa_e(l_r2=rv_stats(in_fifty=1))["thin"])
        # a hold is thin only when every run at or below its line is
        low = F(1, 2)
        thin = rv_stats(share=low, share2=low, loo=one_out(3, F(4, 5), low))
        firm = rv_stats(share=low, share2=low)
        got = fa_e(l_r1=thin, l_r2=firm)
        self.assertEqual((got["verdict"], got["thin"]), ("holds", False))
        got = fa_e(l_r1=thin)
        self.assertEqual((got["verdict"], got["thin"]), ("holds", True))

    def test_fa_e_with_a_run_of_no_value(self):
        """More than one in ten of the pool abstaining in pass 1 leaves a run no
        value. Then a run with value at or below its line holds the row, and
        with none the row has no value."""
        got = fa_e(l_r2=rv_stats(pool=51))
        self.assertTrue(got["per_run"]["l_r2"]["no_value"])
        self.assertEqual((got["verdict"], got["holds"], got["thin"]), ("unadjudicable", None,
                                                                       None))
        got = fa_e(l_r2=rv_stats(pool=50))                  # one in ten has value
        self.assertEqual(got["verdict"], "refuted")
        got = fa_e(l_r2=rv_stats(pool=51), l_r3=rv_stats(share=F(1, 2), share2=F(1, 2)))
        self.assertEqual((got["verdict"], got["holds"]), ("holds", True))

    def test_sec_against_one_half(self):
        got = score.sec_row(sec(40), sec(40))
        self.assertEqual((got["verdict"], got["holds"], got["thin"]), ("holds", True, False))
        self.assertEqual(got["value"], {"fraction": NG.frac(F(40, 51)), "decimal": 40 / 51,
                                        "security": 40, "of": 51})
        got = score.sec_row(sec(20), sec(20))
        self.assertEqual((got["verdict"], got["thin"]), ("refuted", False))
        got = score.sec_row(sec(25, answered=50), sec(25, answered=50))      # 1/2 holds
        self.assertEqual((got["verdict"], got["thin"]), ("holds", True))
        self.assertTrue(got["thin_because"]["within_one_se"])
        got = score.sec_row(sec(40), sec(10))
        self.assertEqual((got["verdict"], got["thin"]), ("holds", True))
        self.assertTrue(got["thin_because"]["pass2_other_side"])
        got = score.sec_row(sec(40), sec(0, answered=0))
        self.assertEqual((got["verdict"], got["thin"]), ("holds", False))
        self.assertNotIn("pass2", got)

    def test_sec_without_a_tenth_of_its_answers_has_no_value(self):
        got = score.sec_row(sec(40, answered=45), sec(40))           # 6 of 51 missing
        self.assertEqual((got["verdict"], got["holds"], got["thin"], got["missing"]),
                         ("unadjudicable", None, None, 6))
        got = score.sec_row(sec(40, answered=46), sec(40))           # 5 of 51 has value
        self.assertEqual((got["verdict"], got["missing"]), ("holds", 5))

    def test_fa_a_reads_its_five_parts(self):
        H = {"verdict": "holds", "thin": False}
        R = {"verdict": "refuted", "thin": False}
        N = {"verdict": "unadjudicable", "thin": None}

        def row(**change):
            return score.reference_row({p: change.get(p, H) for p in plan.PARTS})

        got = row()
        self.assertEqual((got["verdict"], got["holds"], got["thin"], got["against"]),
                         ("holds", True, False, []))
        self.assertEqual(got["parts"]["iv"], {"row": "FA-e", "verdict": "holds", "thin": False})
        got = row(ii=R)
        self.assertEqual((got["verdict"], got["holds"], got["against"]), ("refuted", False, ["ii"]))
        got = row(iii=N)
        self.assertEqual((got["verdict"], got["holds"], got["thin"]), ("unadjudicable", None,
                                                                       None))
        self.assertEqual(row(iii=N, v=R)["verdict"], "refuted")
        self.assertTrue(row(i={"verdict": "holds", "thin": True})["thin"])
        self.assertTrue(row(i={"verdict": "refuted", "thin": True})["thin"])

    def test_the_span_runs_from_the_first_answer_kept(self):
        recs = {"fm1": {"started_at": "2026-12-12T09:00:00Z", "first_kept": "2026-12-11T08:00:00Z",
                        "finished_at": "2026-12-12T10:00:00Z"},
                "rv2": {"started_at": "2026-12-13T07:00:00Z", "first_kept": None,
                        "finished_at": "2026-12-13T08:00:00Z"}}
        got = score.span(recs)
        self.assertEqual((got["first"], got["last"], got["clock"], got["days"],
                          got["more_than_two_days"]),
                         ("2026-12-11T08:00:00Z", "2026-12-13T08:00:00Z", "UTC", 2.0, False))
        recs["rv2"]["finished_at"] = "2026-12-13T08:00:01Z"
        self.assertTrue(score.span(recs)["more_than_two_days"])

    def test_every_word_of_the_verdicts_is_one_the_prose_test_reads(self):
        """`PLAN_CAUSE.md`'s lesson: run on a record built by hand, with a row of no
        value, before the signature."""
        from tests import test_prose_tables as prose

        parts = {p: {"verdict": "holds", "thin": False} for p in plan.PARTS}
        held = {"FA-a": score.reference_row(parts),
                "FA-b": score.fm_row(decisions(), "r", ">="),
                "FA-c": score.fm_row(decisions(lane="q", wrong=range(6)), "q", "<",
                                     score.off_rule([], "fm", "Tencent")),
                "FA-d": score.compile_row(compiled(*[130000] * 5), None),
                "FA-e": fa_e(**{t: rv_stats(share=F(1, 2)) for t in plan.L_RUNS}),
                "FA-f": score.sec_row(sec(40), sec(40)),
                "FA-g": {"adjudicates": False, "what": "reported"}}
        rec = json.loads(json.dumps(score.jsonable(held)))
        for row in plan.ROWS:
            with self.subTest(row):
                self.assertEqual(prose.verdict(rec[row]), prose.HOLDS)
                self.assertIs(prose.thin_of(rec[row]), False)
        self.assertEqual(prose.verdict(rec["FA-g"]), prose.REPORTED)
        self.assertIsNone(prose.thin_of(rec["FA-g"]))
        refuted = {"FA-b": score.fm_row(decisions(wrong=range(6)), "r", ">="),
                   "FA-c": score.fm_row(decisions(lane="q"), "q", "<"),
                   "FA-d": score.compile_row(compiled(*[120000] * 5), None),
                   "FA-e": fa_e(),
                   "FA-f": score.sec_row(sec(20), sec(20))}
        for row, v in json.loads(json.dumps(score.jsonable(refuted))).items():
            with self.subTest(row):
                self.assertEqual(prose.verdict(v), prose.REFUTED)
        none = {"FA-a": score.reference_row({**parts, "v": {"verdict": "unadjudicable",
                                                            "thin": None}}),
                "FA-b": score.fm_row(decisions(n=20, missing=(0, 1)), "r", ">="),
                "FA-c": score.fm_row(decisions(lane="q"), "q", "<", {"no_value": True}),
                "FA-d": score.compile_row(compiled(130000, 130000), None),
                "FA-e": fa_e(l_r1=rv_stats(pool=51)),
                "FA-f": score.sec_row(sec(40, answered=40), sec(40))}
        for row, v in json.loads(json.dumps(score.jsonable(none))).items():
            with self.subTest(row):
                self.assertEqual(v["verdict"], "unadjudicable")
                self.assertEqual(prose.verdict(v), prose.NONE)

    def test_every_exact_fraction_is_written_as_text(self):
        got = score.jsonable({"a": F(1, 2), "b": [F(3), (1, F(1, 3))], "c": {"d": F(2, 4)}})
        self.assertEqual(got, {"a": NG.frac(F(1, 2)), "b": [NG.frac(F(3)), [1, NG.frac(F(1, 3))]],
                               "c": {"d": NG.frac(F(1, 2))}})
        json.dumps(got)


class TestASessionIsCheckedBeforeItIsRead(unittest.TestCase):

    def setUp(self):
        self.design = small(population.build())

    def record(self, session: str = "rv1") -> dict:
        rows = []
        for i, aid in enumerate(self.design.sessions[session]):
            a = self.design.asks[aid]
            payload = json.loads(RULES) if a.lane == "compile" else {"action": QUEUE}
            rows.append({"id": a.id, "model": a.model, "lane": a.lane, "prompt": a.prompt,
                         "ticket": a.ticket, "reask": 0, "position": i, "digest": a.digest,
                         "failure": None, "payload": payload, "served_by": NAME[a.model],
                         "valid": True})
        ask.mark_read(rows)
        return {**json.loads(json.dumps(ask.protocol())), "session": session,
                "sample_sha256": "x", "rows": rows}

    def problems(self, rec: dict, session: str = "rv1", sha: str = "x") -> list[str]:
        return score.session_problems(rec, session, self.design, sha)

    def test_a_record_written_as_the_asker_writes_it_passes(self):
        for s in plan.SESSIONS:
            with self.subTest(s):
                self.assertEqual(self.problems(self.record(s), s), [])

    def test_and_each_departure_is_caught(self):
        self.assertTrue(self.problems(self.record(), sha="y"))
        self.assertTrue(self.problems(self.record(), session="rv2"))

        def reask_at_first_match(rec):
            rec["rows"].append({**rec["rows"][0], "id": rec["rows"][0]["id"] + ":r1",
                                "reask": 1, "position": 0})

        changes = {
            "a flag that is not §0's": lambda r: r["rows"][0].update(valid=False),
            "another provider's answer flagged valid":
                lambda r: r["rows"][0].update(served_by="Baidu"),
            "a digest that is not the design's": lambda r: r["rows"][1].update(digest="0" * 16),
            "a re-ask past the bound": lambda r: r["rows"][2].update(reask=3),
            "an answer left unread": lambda r: r["rows"][3].update(read=False),
            "a first ask missing": lambda r: r["rows"].pop(),
            "another protocol": lambda r: r.update(pins={"hy3": {"order": ["baidu"]}}),
        }
        for what, change in changes.items():
            with self.subTest(what):
                rec = self.record()
                change(rec)
                self.assertTrue(self.problems(rec))
        rec = self.record("fm1")
        reask_at_first_match(rec)
        self.assertTrue(any("re-ask" in p for p in self.problems(rec, "fm1")))


if __name__ == "__main__":
    unittest.main()
