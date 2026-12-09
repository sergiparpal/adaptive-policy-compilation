"""
`PLAN_REVIEWER.md`'s package, pinned before the signature.

  * The constants are the drafted ones. The request and the pool of asks are
    `PLAN_CORRECTIONS.md`'s, and the lever, its budgets and its lines are
    `PLAN_NESTED.md`'s, imported as the same objects. The seeds are no earlier
    plan's, and the smoke run's tickets are frozen.
  * The question is `PLAN_QUEUE_ALONE.md`'s plain arm at level 1, byte for
    byte, at the digests that plan froze. A re-ask sends its ticket's messages
    again, under its own id, at most twice.
  * The gate reads every signature line, and every writer of the package
    refuses while the plan is unsigned, before it builds, asks or writes.
  * The design: 1,743 tickets, each named by its first arrival; each pass asks
    every ticket once in its seeded order; the smoke run's eight tickets lie in
    no pool, and drawn again from the arrivals in none they come back.
  * The request is the loop's, with DeepInfra's pin, as the SDK double receives
    it and as `PLAN_CORRECTIONS.md`'s L runs say they sent it.
  * Stage B keeps every attempt, the provider and the reasoning, never a label.
    Its validity flag is §0's, so an empty object, a ninth queue, a failed call
    and another provider's answer are not valid, and each is asked again at most
    twice. A ticket with no valid answer abstains. Four asks at a time keep
    every row in its place. The console prints counts and never a queue. A
    session resumes where it stopped, every kept answer with its own seconds,
    and an outage or a rate limit through every wait stops it unrecorded. A
    refusal for the rate in the smoke run sends the passes to one ask at a time.
  * The reviewers. A pass's reads each ticket's first valid answer, and keep's
    queue where a pool ticket abstains. The shuffled are §0's, wrong at exactly
    the count they are handed and only at askable tickets. The compiled are
    `PLAN_CORRECTIONS.md`'s five, deciding the space as its record scored them.
    Built from an answer at every ticket, the hidden policy's reviewer asks what
    `PLAN_NESTED.md`'s oracle asked.
  * Stage C's rows, on statistics written by hand: each side, a tie, the
    medians, the thin rules, the no-value rule and the verdicts, every word of
    them read by the prose test; and a session record checked before it is
    read.

**No answer of the model is read here, and none is scored before the
signature**: the only answers are the double's or written by hand. The checks
that read closed records read their digests, their requests and their published
arms, and print nothing.
"""

from __future__ import annotations

import ast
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
from corrections import plan as CP
from nested import gates as NG
from nested import plan as NP
from queue_alone import prompts as qprompts
from reviewer import ask, gates, plan, population, prompts, reviewers, sample, score
from tests.doubles import OpenRouterShapedClient, fake_sdk

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
SIGNED = {"passes": True, "found": 1, "unsigned": 0, "what": "", "source": ""}
API_KEY = (200, {"data": {"is_management_key": False, "is_provisioning_key": False}})
F = Fraction
QUEUE = "T2_TECHNICAL"
ANSWER = json.dumps({"action": QUEUE})


class DeepInfraShaped(OpenRouterShapedClient):
    """The double, served by the pinned provider, reasoning on every call."""
    PROVIDER = plan.PROVIDER_NAME
    REASONING = "El ticket es tecnico; la cola es la suya."

    def _create(self, **kwargs):
        resp = super()._create(**kwargs)
        resp.choices[0].message = SimpleNamespace(content=resp.choices[0].message.content,
                                                  reasoning=self.REASONING)
        resp.usage.completion_tokens_details = SimpleNamespace(reasoning_tokens=321)
        return resp


class RateLimitError(Exception):
    """What `openai` raises on an HTTP 429, by its class name."""


def answers(kwargs) -> str:
    return ANSWER


class PerTicket:
    """Answers each ticket by how often it has been asked: `texts[k]` at its
    k-th ask, the last repeated. With `only`, every other ticket gets a valid
    answer at once."""

    def __init__(self, *texts: str, only: str | None = None):
        self.texts, self.only, self.seen = texts, only, Counter()

    def __call__(self, kwargs) -> str:
        user = kwargs["messages"][1]["content"]
        k = self.seen[user]
        self.seen[user] += 1
        if self.only is not None and user != self.only:
            return ANSWER
        return self.texts[min(k, len(self.texts) - 1)]


def fake_checks(passes: bool = True, design=None) -> gates.Checks:
    g = {"passes": passes}
    return gates.Checks(g1=g, g2=g, g3=g, g4=SIGNED, design=design or population.build(),
                        counts={})


def small(design: population.Design, k: int = 8) -> population.Design:
    """The design with each session cut to its first `k` asks."""
    return dataclasses.replace(design, sessions={s: v[:k] for s, v in design.sessions.items()})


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


def factory(sleep=None):
    """A worker as `reviewer/ask.py` builds one, sleeping through `sleep` when
    given and through the pool's hold otherwise."""
    return lambda hold: ask.build_live(sleep=sleep or hold)


# ---------------------------------------------------------------------------
# The constants
# ---------------------------------------------------------------------------

class TestTheConstantsAreTheDraftedOnes(unittest.TestCase):

    def test_the_request_is_the_l_runs_imported(self):
        for name in ("MODEL", "TEMPERATURE", "REASONING", "MAX_TOKENS", "MAX_RETRIES",
                     "CALL_RETRY_WAIT", "RATE_LIMITED", "RATE_LIMIT_WAIT", "PROVIDER",
                     "PROVIDER_NAME", "LEVEL", "N", "SEED", "WORKERS", "MAX_REASKS",
                     "MAX_CONSECUTIVE_FAILURES"):
            with self.subTest(name):
                self.assertIs(getattr(plan, name), getattr(CP, name))
        self.assertEqual(plan.PROVIDER, {"order": ["deepinfra/fp8"], "allow_fallbacks": False})
        self.assertEqual(plan.PROVIDER_NAME, "DeepInfra")
        self.assertEqual(plan.MODEL, "deepseek/deepseek-v4-flash")
        self.assertEqual(plan.TEMPERATURE, 0)
        self.assertEqual(plan.settings(), {"reasoning": {"effort": "high"}, "max_tokens": 16000})
        self.assertEqual((plan.N, plan.SEED, plan.LEVEL), (2000, 17, 1))
        self.assertEqual((plan.WORKERS, plan.MAX_REASKS, plan.MAX_CONSECUTIVE_FAILURES),
                         (4, 2, 5))

    def test_the_lever_is_nesteds_imported(self):
        for name in ("L_RUNS", "N_SPACE", "N_HALF", "BUDGETS", "ROW_BUDGET", "DRAWS",
                     "DRAW_SEED"):
            with self.subTest(name):
                self.assertIs(getattr(plan, name), getattr(NP, name))
        self.assertIs(plan.RV_A_LINE, NP.NE_A_LINE)
        self.assertIs(plan.RV_B_LINE, NP.NE_D_LINE)
        self.assertIs(plan.RV_E_LINE, NP.NE_E_LINE)
        self.assertEqual(plan.L_RUNS, ("l_r1", "l_r2", "l_r3"))
        self.assertEqual((plan.N_SPACE, plan.N_HALF), (134400, 67200))
        self.assertEqual((plan.BUDGETS, plan.ROW_BUDGET, plan.DRAWS), ((10, 50, 100, 251), 50, 25))
        self.assertEqual((plan.KINDS, plan.POOL, plan.ROW_KIND),
                         (("label", "yes_no"), "arrivals", "label"))

    def test_the_lines_and_their_sides(self):
        self.assertEqual(plan.LINES, {
            "RV-a": {"l_r1": F(20147, 26880), "l_r2": F(9221, 13440), "l_r3": F(2279, 3360)},
            "RV-b": {"l_r1": F(5239, 6720), "l_r2": F(2723, 3840), "l_r3": F(5191, 6720)},
            "RV-e": {"l_r1": 41935, "l_r2": 45170, "l_r3": 46870}})
        self.assertEqual(plan.ROWS, ("RV-a", "RV-b", "RV-c", "RV-d", "RV-e"))
        self.assertEqual(plan.SIDES, {"RV-a": ">", "RV-b": ">", "RV-c": "<", "RV-d": ">",
                                      "RV-e": ">"})
        self.assertEqual(plan.MEDIANS, {"RV-c": "shuffled", "RV-d": "compiled"})
        self.assertEqual(plan.NO_VALUE_SHARE, F(1, 10))
        self.assertEqual((plan.SHUFFLED, plan.COMPILED, plan.COMPILED_SESSION), (25, 5, "prior"))

    def test_the_question_the_tickets_and_the_sessions(self):
        self.assertEqual((plan.ARM, plan.SYSTEM_SHA16, plan.SYSTEM_CHARS, plan.N_TICKETS),
                         ("q", "ce1c518c9a34eb7a", 2210, 1743))
        self.assertEqual(plan.SESSIONS, ("smoke", "pass1", "pass2"))
        self.assertEqual(plan.PASSES, ("pass1", "pass2"))
        self.assertEqual(plan.SMOKE, (71, 1472, 759, 630, 1902, 554, 52, 1450))
        self.assertEqual(len(set(plan.SMOKE)), plan.SMOKE_TICKETS)
        self.assertEqual((plan.ORDER_SEED, plan.SHUFFLE_SEED), (167, 24000))

    def test_the_seeds_are_no_earlier_plans(self):
        """Read below this plan's own, as `PLAN_DEFAULT.md`'s lesson asks: never
        the tree's largest."""
        from again import plan as agplan
        from cause import plan as caplan
        from decided import plan as deplan
        from default import plan as dfplan
        from erring import plan as erplan
        from missing import plan as msplan
        from reported import plan as rpplan

        def prime(n: int) -> bool:
            return n > 1 and all(n % k for k in range(2, n))

        earlier = (caplan.ORDER_SEED, deplan.ORDER_SEED, rpplan.ORDER_SEED,
                   dfplan.ORDER_SEED, msplan.ORDER_SEED)
        self.assertNotIn(plan.ORDER_SEED, earlier)
        self.assertEqual(msplan.ORDER_SEED, 163)
        self.assertTrue(prime(plan.ORDER_SEED))
        self.assertFalse(any(prime(n) for n in range(msplan.ORDER_SEED + 1, plan.ORDER_SEED)))
        self.assertGreater(plan.SHUFFLE_SEED,
                           max(NP.DRAW_SEED, erplan.REVIEWER_SEED, agplan.STAND_IN_SEED,
                               agplan.REVIEWER_SEED + agplan.REVIEWER_OFFSET
                               + agplan.ROW_REVIEWERS))

    def test_the_paths_follow_out(self):
        with TempOut() as d:
            self.assertEqual(plan.ask_path("pass2"), d / "ask_pass2.json")
            self.assertEqual(plan.partial_path("smoke"), d / "ask_smoke.partial.jsonl")
            self.assertEqual(plan.sample_path(), d / "sample.json")
            self.assertEqual(plan.score_path(), d / "score.json")
        for bad in (plan.ask_path, plan.partial_path, plan.order_rng):
            with self.subTest(bad.__name__), self.assertRaises(ValueError):
                bad("defaults")

    def test_the_streams_are_string_seeded_and_refuse_what_is_not_theirs(self):
        self.assertEqual(plan.order_rng("pass1").random(),
                         random.Random("PLAN_REVIEWER/order/167/pass1").random())
        self.assertEqual(plan.shuffle_rng("l_r2", "pass2", 24).random(),
                         random.Random("PLAN_REVIEWER/shuffled/24000/l_r2/pass2/24").random())
        for args in (("l_r4", "pass1", 0), ("l_r1", "smoke", 0), ("l_r1", "pass1", 25),
                     ("l_r1", "pass1", -1)):
            with self.subTest(args), self.assertRaises(ValueError):
                plan.shuffle_rng(*args)

    def test_validity_is_section_zeros(self):
        for q in ACTIONS:
            self.assertTrue(plan.valid(None, {"action": q}, plan.PROVIDER_NAME))
        self.assertFalse(plan.valid(None, {}, plan.PROVIDER_NAME))
        self.assertFalse(plan.valid(None, {"action": "T4_NOWHERE"}, plan.PROVIDER_NAME))
        self.assertFalse(plan.valid("RuntimeError: 429", None, plan.PROVIDER_NAME))
        self.assertFalse(plan.valid(None, ANSWER, plan.PROVIDER_NAME))
        self.assertFalse(plan.valid(None, {"action": QUEUE}, "Baidu"))
        self.assertFalse(plan.valid(None, {"action": QUEUE}, None))


# ---------------------------------------------------------------------------
# The question
# ---------------------------------------------------------------------------

class TestTheQuestion(unittest.TestCase):

    def test_byte_for_byte_queue_alones_plain_arm_at_level_1(self):
        self.assertEqual(prompts.SYSTEM_PROMPT, qprompts.system_prompt("q", 1))
        self.assertEqual(prompts.system_prompt(), prompts.SYSTEM_PROMPT)
        self.assertEqual(prompts.sha16(prompts.SYSTEM_PROMPT), plan.SYSTEM_SHA16)
        self.assertEqual(len(prompts.SYSTEM_PROMPT), plan.SYSTEM_CHARS)
        cases = population.corpus()
        for t in (71, 1450):
            with self.subTest(t):
                a = population.build().asks[prompts.ask_id(t)]
                self.assertEqual(a.user, "TICKET:\n" + json.dumps(cases[t].as_dict(), indent=2,
                                                                  default=str))
                self.assertEqual(a.user, qprompts.user_message("q", cases[t]))
                self.assertEqual(a.messages(), [{"role": "system", "content": prompts.SYSTEM_PROMPT},
                                                {"role": "user", "content": a.user}])
                self.assertEqual(a.digest, qprompts.digest(a.system, a.user))
                for q in ACTIONS:
                    self.assertNotIn(q, a.user)

    def test_at_the_digests_queue_alone_froze_and_asked(self):
        qa, sessions = gates.queue_alone_records()
        self.assertTrue(gates.the_question(population.build(), qa, sessions)["passes"])

    def test_the_ids_and_a_reask(self):
        self.assertEqual(prompts.ask_id(71), "q:L1:71")
        self.assertEqual(prompts.prompt_id(71), qprompts.ask_id("q", 1, 71))
        self.assertEqual(prompts.ask_id(71, 2), "q:L1:71:r2")
        for k in (-1, plan.MAX_REASKS + 1):
            with self.subTest(k), self.assertRaises(ValueError):
                prompts.ask_id(71, k)
        a = population.build().asks["q:L1:71"]
        b = prompts.again(a, 1)
        self.assertEqual((b.id, b.ticket, b.reask, b.prompt), ("q:L1:71:r1", 71, 1, "q:L1:71"))
        self.assertEqual(b.messages(), a.messages())
        self.assertEqual(b.digest, a.digest)

    def test_no_builder_takes_a_row_and_the_digests_have_teeth(self):
        design = population.build()
        self.assertTrue(gates.builders()["passes"])
        self.assertTrue(gates.the_ticket_alone(design)["passes"])
        self.assertTrue(gates.digests(design)["passes"])


# ---------------------------------------------------------------------------
# The gate, and the order of events
# ---------------------------------------------------------------------------

class TestTheGateCountsEverySignature(unittest.TestCase):

    def test_blank_signed_and_a_blank_second_line(self):
        cases = (("**Signed by Sergi: ____ (date: ____)**\n", False),
                 ("**Signed by Sergi: Sergi Parpal (date: 2026-12-10)**\n", True),
                 ("**Signed by Sergi: Sergi Parpal (date: 2026-12-10)**\n"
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
        self.assertEqual(plan.gate_signature(REPO / "PLAN_REVIEWER.md")["found"],
                         plan.MIN_SIGNATURES)


class TestNothingIsBuiltOrWrittenUnsigned(unittest.TestCase):

    def refuses(self, main, argv: list[str]) -> None:
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             mock.patch.object(gates, "run_checks",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch.object(ask, "build_live",
                               side_effect=AssertionError("asker built")) as built, \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write:
            with self.assertRaises(SystemExit):
                main(argv)
        for m in (checks, built, fetch, write):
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
             mock.patch.object(ask, "build_live",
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
            for s in plan.PASSES:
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

    def test_the_tickets_are_the_distinct_arrivals_by_first_arrival(self):
        cases = population.corpus()
        first: dict = {}
        for i, c in enumerate(cases):
            first.setdefault(c.key(), i)
        self.assertEqual(self.design.tickets, tuple(sorted(first.values())))
        self.assertEqual(len(self.design.tickets), plan.N_TICKETS)
        self.assertEqual(sorted(self.design.asks), sorted(population.first_ids(self.design.tickets)))
        self.assertTrue(gates.the_tickets(self.design, self.point)["passes"])

    def test_each_pass_asks_every_ticket_once_in_its_seeded_order(self):
        every = sorted(population.first_ids(self.design.tickets))
        for s in plan.PASSES:
            with self.subTest(s):
                self.assertEqual(sorted(self.design.sessions[s]), every)
                order = list(every)
                plan.order_rng(s).shuffle(order)
                self.assertEqual(self.design.sessions[s], order)
        self.assertNotEqual(self.design.sessions["pass1"], self.design.sessions["pass2"])

    def test_the_smoke_run_lies_in_no_pool_and_comes_back_drawn_again(self):
        self.assertEqual(self.design.sessions["smoke"], [prompts.ask_id(t) for t in plan.SMOKE])
        self.assertEqual(len(self.no_pool), plan.FIGURES["union"][2])
        self.assertTrue(set(plan.SMOKE) <= set(self.no_pool))
        self.assertEqual(tuple(plan.order_rng("smoke").sample(self.no_pool, plan.SMOKE_TICKETS)),
                         plan.SMOKE)
        self.assertTrue(gates.the_sessions(self.design, self.no_pool)["passes"])

    def test_the_reasks_the_guard_the_flag_and_the_askers_path(self):
        self.assertTrue(gates.the_reasks(self.design)["passes"])
        self.assertTrue(gates.the_guard()["passes"])
        self.assertTrue(gates.the_askers_flag(self.design)["passes"])
        self.assertTrue(gates.no_label_on_the_asker_path()["passes"])


# ---------------------------------------------------------------------------
# The request, and Stage B
# ---------------------------------------------------------------------------

class TestTheRequest(unittest.TestCase):

    def test_what_the_sdk_receives(self):
        a = population.build().asks[prompts.ask_id(71)]
        client = DeepInfraShaped(answers)
        with fake_sdk(openai=client):
            got = ask.build_live(sleep=lambda s: None).ask(a.messages())
        self.assertEqual(got.payload, {"action": QUEUE})
        sent = client.peticiones[0]
        self.assertEqual(sent["model"], plan.MODEL)
        self.assertEqual(sent["messages"], a.messages())
        self.assertEqual(sent["temperature"], plan.TEMPERATURE)
        self.assertEqual(sent["max_tokens"], plan.MAX_TOKENS)
        self.assertEqual(sent["extra_body"], {"reasoning": plan.REASONING,
                                              "provider": plan.PROVIDER})
        self.assertEqual(sent["response_format"], {"type": "json_object"})

    def test_the_l_runs_sent_the_same(self):
        _, _, runs = gates.corrections_records()
        self.assertTrue(gates.the_request(population.build(), runs)["passes"])


class Interrupting:
    """A `Live` that raises after `n` asks, as a ^C does."""

    def __init__(self, inner, n: int):
        self.inner, self.n, self.k = inner, n, 0

    def ask(self, messages):
        self.k += 1
        if self.k == self.n:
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
        self.ids = self.design.sessions["pass1"]

    def run_session(self, out: Path, make, workers: int = 1, clock=None):
        kwargs = {"clock": clock} if clock else {}
        return ask.run_session("pass1", self.design, make, out / "pass1.jsonl",
                               ask.protocol_header("pass1", "x", workers), workers, **kwargs)

    def answered(self, script, workers: int = 1, client=DeepInfraShaped):
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=client(script)), \
             mock.patch("builtins.print") as printed:
            asks, rows, resumed = self.run_session(Path(d), factory(), workers)
        return asks, rows, resumed, printed

    def test_a_pass_keeps_the_attempts_the_provider_the_reasoning_and_no_label(self):
        asks, rows, resumed, _ = self.answered(answers)
        self.assertEqual([r["id"] for r in rows], self.ids)
        self.assertEqual([a.id for a in asks], self.ids)
        self.assertEqual(resumed, [])
        for r in rows:
            with self.subTest(r["id"]):
                a = self.design.asks[r["id"]]
                self.assertTrue(r["valid"])
                self.assertEqual((r["ticket"], r["prompt"], r["reask"]), (a.ticket, a.prompt, 0))
                self.assertEqual(r["served_by"], plan.PROVIDER_NAME)
                self.assertEqual(r["digest"], a.digest)
                self.assertEqual(r["payload"], {"action": QUEUE})
                self.assertEqual(r["action"], QUEUE)
                self.assertEqual(r["reasoning"], DeepInfraShaped.REASONING)
                self.assertEqual(r["call_attempts"][-1]["reasoning_tokens"], 321)
                self.assertEqual(r["call_attempts"][-1]["provider"], plan.PROVIDER_NAME)
                self.assertFalse({"truth", "correct", "right", "class", "label"} & set(r))
        self.assertEqual(ask.mark_read(rows), [])
        self.assertTrue(all(r["read"] for r in rows))

    def test_four_at_a_time_keep_every_row_in_its_place(self):
        _, rows, _, _ = self.answered(answers, workers=plan.WORKERS)
        self.assertEqual([r["id"] for r in rows], self.ids)
        self.assertEqual([r["position"] for r in rows], list(range(len(self.ids))))
        self.assertTrue(all(r["valid"] for r in rows))

    def test_the_console_prints_counts_and_never_a_queue(self):
        _, rows, _, printed = self.answered(answers)
        out = " ".join(str(x) for c in printed.call_args_list for x in c.args)
        self.assertIn(f"{len(rows)}/{len(rows)}", out)
        for q in ACTIONS:
            with self.subTest(q):
                self.assertNotIn(q, out)

    def test_what_is_not_valid_is_asked_again_twice_and_abstains(self):
        """An empty object, a ninth queue, another provider's answer: each is kept
        whole, never valid, and its ticket asked again with the same messages."""
        for script, client in ((lambda kw: "{}", DeepInfraShaped),
                               (lambda kw: json.dumps({"action": "T4_NOWHERE"}), DeepInfraShaped),
                               (answers, OpenRouterShapedClient)):
            with self.subTest(client.__name__):
                asks, rows, _, _ = self.answered(script, client=client)
                k = len(self.ids)
                self.assertEqual(Counter(r["reask"] for r in rows), {0: k, 1: k, 2: k})
                self.assertFalse(any(r["valid"] for r in rows))
                self.assertEqual(len(asks), 3 * k)
                again = [r for r in rows if r["reask"]]
                self.assertTrue(all(r["digest"] == self.design.asks[r["prompt"]].digest
                                    for r in again))
                self.assertEqual(ask.mark_read(rows),
                                 sorted(self.design.asks[i].ticket for i in self.ids))
                self.assertEqual(set(reviewers.answers_of(rows).values()), {None})

    def test_a_reask_that_answers_is_the_one_read(self):
        _, rows, _, _ = self.answered(PerTicket("{}", ANSWER))
        k = len(self.ids)
        self.assertEqual(Counter(r["reask"] for r in rows), {0: k, 1: k})
        self.assertEqual(ask.mark_read(rows), [])
        self.assertEqual({r["reask"] for r in rows if r["read"]}, {1})
        self.assertEqual(set(reviewers.answers_of(rows).values()), {QUEUE})

    def test_a_ticket_with_no_valid_answer_abstains_alone(self):
        a = self.design.asks[self.ids[3]]
        _, rows, _, _ = self.answered(PerTicket("{}", only=a.user))
        self.assertEqual(len(rows), len(self.ids) + 2)
        self.assertEqual(ask.mark_read(rows), [a.ticket])
        got = reviewers.answers_of(rows)
        self.assertIsNone(got[a.ticket])
        self.assertEqual(sum(1 for q in got.values() if q == QUEUE), len(self.ids) - 1)

    def test_a_failed_call_is_kept_asked_again_and_abstains(self):
        a = self.design.asks[self.ids[2]]
        _, rows, _, _ = self.answered(PerTicket("no es json", only=a.user))
        failed = [r for r in rows if r["failure"]]
        self.assertEqual([r["reask"] for r in failed], [0, 1, 2])
        self.assertTrue(all(r["ticket"] == a.ticket and not r["valid"] for r in failed))
        self.assertEqual(ask.mark_read(rows), [a.ticket])

    def test_an_interrupted_session_resumes_where_it_stopped_keeping_its_seconds(self):
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=DeepInfraShaped(answers)), \
             mock.patch("builtins.print"):
            with self.assertRaises(KeyboardInterrupt):
                self.run_session(Path(d), lambda hold: Interrupting(ask.build_live(sleep=hold), 4),
                                 clock=Ticking(7.0))
            first = [json.loads(x) for x in (Path(d) / "pass1.jsonl").read_text().splitlines()[1:]]
            _, rows, resumed = self.run_session(Path(d), factory(), clock=Ticking(2.0))
        self.assertEqual(len(first), 3)
        self.assertEqual([r["id"] for r in rows], self.ids)
        self.assertEqual(len(resumed), 1)
        kept = {r["id"]: r["seconds"] for r in first}
        for r in rows:
            with self.subTest(r["id"]):
                self.assertEqual(r["seconds"], kept.get(r["id"], 2.0))

    def test_an_outage_stops_the_session_without_recording_it(self):
        with tempfile.TemporaryDirectory() as d, mock.patch("builtins.print"):
            with self.assertRaises(ask.Outage):
                self.run_session(Path(d), lambda hold: Failing())
            lines = (Path(d) / "pass1.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 1)          # the header, and no failure

    def test_a_rate_limit_through_every_wait_stops_it_unrecorded(self):
        def refused(kwargs):
            raise RateLimitError("Error code: 429")

        waits: list[float] = []
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=DeepInfraShaped(refused)), \
             mock.patch("builtins.print"):
            with self.assertRaises(erun.Outage):
                self.run_session(Path(d), factory(sleep=waits.append))
            lines = (Path(d) / "pass1.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 1)
        for w in plan.RATE_LIMIT_WAIT:
            self.assertIn(w, waits)

    def test_a_partial_left_under_another_protocol_is_refused(self):
        with tempfile.TemporaryDirectory() as d, mock.patch("builtins.print"):
            path = Path(d) / "pass1.jsonl"
            path.write_text(json.dumps({"protocol": "another"}) + "\n")
            with self.assertRaises(SystemExit):
                self.run_session(Path(d), lambda hold: Failing())

    def test_the_smoke_run_end_to_end_and_the_turns(self):
        with TempOut(), fake_sdk(openai=DeepInfraShaped(answers)), \
             mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch("reuse.run.fetch_key_info", return_value=API_KEY), \
             mock.patch.object(gates, "run_checks",
                               return_value=fake_checks(design=self.design)), \
             mock.patch.object(gates, "report"), \
             mock.patch.object(ask, "sample_matches", return_value=(True, "the design")), \
             mock.patch.object(ask, "sample_sha256", return_value="x"), \
             mock.patch("builtins.print"):
            self.assertEqual(ask.main(["--session", "smoke"]), 0)
            ok, why = ask.smoke_check()
            self.assertTrue(ok, why)
            self.assertTrue(ask.turn_check("pass1")[0])
            self.assertFalse(ask.turn_check("pass2")[0])
            self.assertEqual(ask.workers_for("pass1"), plan.WORKERS)
            rec = json.loads(plan.ask_path("smoke").read_text())
            self.assertEqual(rec["system_prompt"], prompts.SYSTEM_PROMPT)
            self.assertEqual(rec["provider"], plan.PROVIDER)
            self.assertEqual((rec["session"], rec["workers"], rec["stage"]),
                             ("smoke", plan.WORKERS, "B"))
            self.assertEqual(rec["asks_by_round"], {"0": plan.SMOKE_TICKETS})
            self.assertEqual(rec["abstaining"], [])
            self.assertEqual(sorted(r["ticket"] for r in rec["rows"] if r["read"]),
                             sorted(plan.SMOKE))
            self.assertFalse(plan.partial_path("smoke").exists())
            with self.assertRaises(SystemExit):     # never over a paid record
                ask.main(["--session", "smoke"])


class TestTheSmokeCheck(unittest.TestCase):

    GOOD = {"provider": plan.PROVIDER_NAME, "finish_reason": "stop", "reasoning_tokens": 9,
            "error": None}

    def record(self, **row) -> dict:
        rows = [{"ticket": t, "valid": True, "call_attempts": [dict(self.GOOD)]}
                for t in plan.SMOKE]
        rows[0] = {**rows[0], **row}
        return {**json.loads(json.dumps(ask.protocol())), "rows": rows}

    def check(self, rec: dict) -> bool:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "smoke.json"
            path.write_text(json.dumps(rec))
            return ask.smoke_check(path)[0]

    def test_it_passes_and_fails_where_it_should(self):
        self.assertTrue(self.check(self.record()))
        self.assertFalse(self.check(self.record(valid=False)))
        self.assertFalse(self.check(self.record(ticket=0)))
        for change in ({"reasoning_tokens": 0}, {"finish_reason": "length"},
                       {"provider": "Baidu"}):
            with self.subTest(change):
                self.assertFalse(self.check(self.record(call_attempts=[{**self.GOOD, **change}])))
        # an attempt refused for the rate never reached the model, and is not read
        self.assertTrue(self.check(self.record(call_attempts=[
            {"provider": None, "error": plan.RATE_LIMITED}, dict(self.GOOD)])))
        rec = self.record()
        rec["provider"] = {"order": ["baidu"], "allow_fallbacks": False}
        self.assertFalse(self.check(rec))

    def test_a_refusal_for_the_rate_sends_the_passes_to_one_ask_at_a_time(self):
        with TempOut():
            self.assertEqual(ask.workers_for("pass1"), plan.WORKERS)
            plan.ask_path("smoke").parent.mkdir(parents=True, exist_ok=True)
            plan.ask_path("smoke").write_text(json.dumps(self.record(call_attempts=[
                {"provider": None, "error": plan.RATE_LIMITED}, dict(self.GOOD)])))
            self.assertEqual(ask.workers_for("pass1"), 1)
            self.assertEqual(ask.workers_for("pass2"), 1)
            self.assertEqual(ask.workers_for("smoke"), plan.WORKERS)
            plan.ask_path("smoke").write_text(json.dumps(self.record()))
            self.assertEqual(ask.workers_for("pass2"), plan.WORKERS)


# ---------------------------------------------------------------------------
# The reviewers
# ---------------------------------------------------------------------------

class TestTheReviewers(unittest.TestCase):

    def test_a_pass_reads_each_tickets_first_valid_answer_by_section_zero(self):
        rows = [
            {"ticket": 5, "reask": 1, "position": 0, "failure": None,
             "payload": {"action": "T1_GENERAL"}, "served_by": plan.PROVIDER_NAME},
            {"ticket": 5, "reask": 0, "position": 3, "failure": None, "payload": {},
             "served_by": plan.PROVIDER_NAME},
            {"ticket": 5, "reask": 2, "position": 0, "failure": None,
             "payload": {"action": QUEUE}, "served_by": plan.PROVIDER_NAME},
            {"ticket": 6, "reask": 0, "position": 1, "failure": "boom", "payload": None,
             "served_by": None},
            # a flag the record got wrong is not trusted: validity is recomputed
            {"ticket": 7, "reask": 0, "position": 2, "failure": None, "valid": True,
             "payload": {"action": QUEUE}, "served_by": "Baidu"},
            {"ticket": 8, "reask": 0, "position": 4, "failure": None,
             "payload": {"action": QUEUE}, "served_by": plan.PROVIDER_NAME},
        ]
        self.assertEqual(reviewers.answers_of(rows),
                         {5: "T1_GENERAL", 6: None, 7: None, 8: QUEUE})

    def test_an_abstaining_pool_ticket_votes_for_keep_and_no_other_point_is_held(self):
        pool = SimpleNamespace(tickets={10, 11})
        cell_of = {10: 0, 11: 1, 12: 2}
        answers_ = {1: "T1_GENERAL", 2: None, 3: None}
        point = {1: 10, 2: 11, 3: 12}
        with mock.patch.object(reviewers.NS, "keep_queue",
                               side_effect=lambda b, c: ACTIONS[c + 3]) as keep:
            held, abstaining = reviewers.beliefs("base", pool, cell_of, answers_, point)
            with self.assertRaises(ValueError):
                reviewers.beliefs("base", pool, cell_of, {1: "T4_NOWHERE"}, point)
        self.assertEqual(held, {10: "T1_GENERAL", 11: ACTIONS[4]})
        self.assertEqual(abstaining, [11])
        keep.assert_called_once_with("base", 1)
        rv = reviewers.reviewer(held)
        self.assertEqual(rv(10), "T1_GENERAL")
        with self.assertRaises(KeyError):
            rv(12)

    def test_a_shuffled_reviewer_errs_at_exactly_its_count_and_only_where_asked(self):
        codes = bytes(random.Random("codes").choices(range(len(ACTIONS)), k=400))
        askable = sorted(random.Random("askable").sample(range(400), 40))
        for w in (0, 1, 17, 40):
            with self.subTest(w):
                held = reviewers.shuffled(codes, askable, w, random.Random(f"s{w}"))
                differ = [x for x in range(400) if held[x] != codes[x]]
                self.assertEqual(len(differ), w)
                self.assertTrue(set(differ) <= set(askable))
                self.assertTrue(all(held[x] < len(ACTIONS) for x in differ))
                self.assertEqual(held, reviewers.shuffled(codes, askable, w,
                                                          random.Random(f"s{w}")))
        self.assertEqual(reviewers.shuffled(codes, [], 0, random.Random(0)), codes)
        with self.assertRaises(ValueError):
            reviewers.shuffled(codes, askable, len(askable) + 1, random.Random(0))
        bad = bytearray(codes)
        bad[askable[0]] = len(ACTIONS)
        with self.assertRaises(ValueError):
            reviewers.shuffled(bytes(bad), askable, 1, random.Random(0))

    def test_a_wrong_queue_is_any_of_the_seven_others_and_never_its_own(self):
        codes = bytes([3]) * 400
        askable = list(range(0, 400, 10))
        seen: set[int] = set()
        for s in range(30):
            held = reviewers.shuffled(codes, askable, len(askable), random.Random(s))
            seen |= {held[x] for x in askable}
        self.assertEqual(seen, set(range(len(ACTIONS))) - {3})

    def test_a_runs_twenty_five_come_from_their_own_streams(self):
        codes = bytes(random.Random("codes").choices(range(len(ACTIONS)), k=400))
        askable = sorted(random.Random("askable").sample(range(400), 40))
        got = reviewers.shuffled_reviewers("l_r1", "pass2", codes, askable, 9)
        self.assertEqual(len(got), plan.SHUFFLED)
        self.assertEqual(len(set(got)), plan.SHUFFLED)
        for s in (0, plan.SHUFFLED - 1):
            self.assertEqual(got[s], reviewers.shuffled(codes, askable, 9,
                                                        plan.shuffle_rng("l_r1", "pass2", s)))

    def test_the_shuffled_reviewer_is_section_zeros_on_stand_ins(self):
        """`RV-g2`'s check, three `PYTHONHASHSEED` values included."""
        self.assertTrue(gates.the_shuffled()["passes"])

    def test_a_compile_is_read_at_each_asks_first_valid_answer(self):
        rec = {"rows": [
            {"checkpoint": 0, "k": 1, "reask": 0, "position": 1, "valid": True, "payload": "b"},
            {"checkpoint": 0, "k": 0, "reask": 1, "position": 0, "valid": True, "payload": "a1"},
            {"checkpoint": 0, "k": 0, "reask": 0, "position": 0, "valid": False, "payload": "a0"},
            {"checkpoint": 0, "k": 0, "reask": 2, "position": 0, "valid": True, "payload": "a2"},
        ]}
        self.assertEqual([r["payload"] for r in reviewers.compiled_answers(rec)], ["a1", "b"])

    def test_the_compiled_bases_decide_the_space_as_corrections_scored_them(self):
        prior, scored, _ = gates.corrections_records()
        self.assertTrue(gates.the_compiled(prior, scored, population.build())["passes"])

    def test_the_policy_as_a_reviewer_asks_what_nesteds_oracle_asked(self):
        """Built as the model's reviewer is, from an answer at every ticket, it
        holds the policy's queue at every arrival, abstains nowhere, and its
        chosen label arm in L r3 is `PLAN_NESTED.md`'s, question for question."""
        from erring import gates as EG
        from manual import instrument as MI
        from nested import select as NS
        run = NG.load("l_r3")
        tr = NG.truth_of(run)
        pool = run.m.pools[plan.POOL]
        point = gates.ticket_points(MI.space())
        answers_ = {t: ACTIONS[tr.codes[x]] for t, x in point.items()}
        held, abstaining = reviewers.beliefs(run.b, pool, run.m.cell_of, answers_, point)
        self.assertEqual(abstaining, [])
        self.assertTrue(all(held[x] == ACTIONS[tr.codes[x]] for x in point.values()))
        arm = NS.chosen(run.b, pool, "label", reviewers.reviewer(held))
        want = EG.nested_record()["runs"]["l_r3"]["arms"][f"{plan.POOL}|label"]["chosen"]
        self.assertEqual(EG.same_arm(run, tr, arm, want, True), [])

    def test_the_reviewers_module_names_no_truth_and_opens_no_record(self):
        tree = ast.parse((REPO / "reviewer" / "reviewers.py").read_text())
        names = ({n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
                 | {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
                 | {a.name for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))
                    for a in n.names}
                 | {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module})
        for bad in ("space_truth", "truth_of", "hidden_policy", "queues_of_points", "oracle",
                    "read_text", "open", "loads", "json"):
            with self.subTest(bad):
                self.assertNotIn(bad, names)


# ---------------------------------------------------------------------------
# Stage C, on statistics written by hand
# ---------------------------------------------------------------------------

def stats(share=F(4, 5), share2=None, outside=50000, outside2=None, loo=None, shuffled=None,
          shuffled2=None, compiled=None, pool=0, pool2=0, in_fifty=0, of=500) -> dict:
    """One run as `score.summaries` gives it: by default far above every line and
    far from every comparator."""
    share2 = share if share2 is None else share2
    outside2 = outside if outside2 is None else outside2
    shuffled = shuffled or [F(9, 10)] * plan.SHUFFLED
    return {"model": {"pass1": {"share": share, "outside": outside},
                      "pass2": {"share": share2, "outside": outside2}},
            "leave_one_out": (loo if loo is not None
                              else [{"share": share, "outside": outside}] * plan.ROW_BUDGET),
            "shuffled": {"pass1": shuffled, "pass2": shuffled2 or shuffled},
            "compiled": compiled or [F(1, 2)] * plan.COMPILED,
            "abstaining": {"pass1": {"pool": pool, "of": of, "in_fifty": in_fifty},
                           "pass2": {"pool": pool2, "of": of, "in_fifty": 0}}}


def per_run(row: str, **by_tag) -> dict:
    return {t: score.run_row(row, t, by_tag.get(t, stats())) for t in plan.L_RUNS}


def verdict(row: str, **by_tag) -> dict:
    return score.verdict_of(row, per_run(row, **by_tag))


def one_out(k: int, share=F(1, 2), outside=40000, base=None) -> list[dict]:
    loo = [dict(base or {"share": F(4, 5), "outside": 50000}) for _ in range(plan.ROW_BUDGET)]
    loo[k] = {"share": share, "outside": outside}
    return loo


def a_run(share=F(4, 5), outside=50000, pool=0) -> dict:
    """A run as `score.stage_run` returns it, cut to what the rows read."""
    model = {"configuration": 0, "share": share, "outside": outside, "right": 0}
    return {"passes": {p: {"model": dict(model),
                           "abstaining": {"pool": pool, "of": 500, "in_fifty": 0, "tickets": []}}
                       for p in plan.PASSES},
            "leave_one_out": [dict(model, left_out=k) for k in range(plan.ROW_BUDGET)],
            "shuffled": {p: {"wrong": 3, "arms": [], "shares": [NG.frac(F(9, 10))] * plan.SHUFFLED}
                         for p in plan.PASSES},
            "compiled": [{"share": NG.frac(F(1, 2))} for _ in range(plan.COMPILED)]}


class TestStageC(unittest.TestCase):

    def test_each_side_and_a_tie_refutes(self):
        self.assertTrue(score.holds_at("RV-a", F(2), F(1)))
        self.assertFalse(score.holds_at("RV-a", F(1), F(1)))
        self.assertTrue(score.holds_at("RV-c", F(1), F(2)))
        self.assertFalse(score.holds_at("RV-c", F(2), F(2)))
        line = plan.LINES["RV-a"]["l_r1"]
        self.assertEqual(verdict("RV-a", l_r1=stats(share=line))["verdict"], "refuted")
        self.assertEqual(verdict("RV-c", l_r1=stats(share=F(9, 10)))["verdict"], "refuted")

    def test_the_median_is_the_middle_of_an_odd_count(self):
        self.assertEqual(score.median_of([F(k) for k in range(25)][::-1]), F(12))
        self.assertEqual(score.median_of([F(5), F(1), F(3), F(2), F(4)]), F(3))
        with self.assertRaises(ValueError):
            score.median_of([F(1)] * 4)

    def test_far_from_every_line_every_row_holds_firm(self):
        for row in plan.ROWS:
            with self.subTest(row):
                v = verdict(row)
                self.assertEqual((v["verdict"], v["holds"], v["thin"]), ("holds", True, False))
                self.assertEqual((v["side"], v["pool"], v["kind"], v["budget"]),
                                 (plan.SIDES[row], "arrivals", "label", 50))

    def test_one_answer_left_out_that_turns_it_makes_it_thin(self):
        for row in ("RV-a", "RV-b", "RV-e"):
            with self.subTest(row):
                got = per_run(row, l_r2=stats(loo=one_out(7)))
                self.assertEqual(got["l_r2"]["left_out_turning"], [7])
                self.assertTrue(got["l_r2"]["thin"])
                self.assertFalse(got["l_r1"]["thin"])
                v = score.verdict_of(row, got)
                self.assertEqual((v["verdict"], v["thin"]), ("holds", True))
        for row in ("RV-c", "RV-d"):      # read no leave-one-out
            with self.subTest(row):
                self.assertFalse(verdict(row, l_r2=stats(loo=one_out(7)))["thin"])

    def test_pass_two_on_the_other_side_makes_it_thin(self):
        for row in ("RV-a", "RV-b"):
            with self.subTest(row):
                self.assertTrue(verdict(row, l_r3=stats(share2=F(1, 2)))["thin"])
        self.assertTrue(verdict("RV-e", l_r3=stats(outside2=40000))["thin"])
        self.assertTrue(verdict("RV-c", l_r3=stats(share2=F(19, 20)))["thin"])
        self.assertFalse(verdict("RV-c", l_r3=stats(share2=F(1, 2)))["thin"])
        # pass 2 is read against its own comparators' median
        self.assertTrue(verdict("RV-c", l_r3=stats(shuffled2=[F(1, 2)] * plan.SHUFFLED))["thin"])
        self.assertTrue(verdict("RV-d", l_r3=stats(share2=F(2, 5)))["thin"])

    def test_an_abstention_among_the_fifty_makes_every_row_thin(self):
        for row in plan.ROWS:
            with self.subTest(row):
                v = verdict(row, l_r1=stats(in_fifty=1))
                self.assertEqual((v["verdict"], v["thin"]), ("holds", True))

    def test_inside_the_comparators_range_is_thin(self):
        spread = [F(k, 100) for k in range(70, 95)]           # median 82/100
        got = per_run("RV-c", l_r1=stats(shuffled=spread))
        self.assertTrue(got["l_r1"]["inside"] and got["l_r1"]["holds"] and got["l_r1"]["thin"])
        self.assertEqual(got["l_r1"]["comparators"]["median"]["fraction"], NG.frac(F(82, 100)))
        compiled = [F(1, 2), F(3, 5), F(7, 10), F(17, 20), F(9, 10)]   # median 7/10
        got = per_run("RV-d", l_r2=stats(compiled=compiled))
        self.assertTrue(got["l_r2"]["inside"] and got["l_r2"]["holds"] and got["l_r2"]["thin"])
        self.assertFalse(per_run("RV-d")["l_r2"]["inside"])

    def test_more_than_one_in_ten_abstaining_leaves_no_value(self):
        self.assertFalse(score.no_value({"pool": 50, "of": 500}))    # one in ten has value
        self.assertTrue(score.no_value({"pool": 51, "of": 500}))
        low = stats(share=F(1, 10), share2=F(1, 10), outside=1, outside2=1,
                    loo=[{"share": F(1, 10), "outside": 1}] * plan.ROW_BUDGET)
        refuting = {"RV-c": stats(share=F(19, 20), share2=F(19, 20))}   # RV-c holds below
        for row in plan.ROWS:
            with self.subTest(row):
                got = per_run(row, l_r2=stats(pool=51))
                self.assertTrue(got["l_r2"]["no_value"])
                self.assertIsNone(got["l_r2"]["holds"])
                v = score.verdict_of(row, got)
                self.assertEqual((v["verdict"], v["holds"], v["thin"], v.get("unadjudicable")),
                                 ("unadjudicable", None, None, True))
                # another run that refutes refutes the row
                v = verdict(row, l_r2=stats(pool=51), l_r3=refuting.get(row, low))
                self.assertEqual((v["verdict"], v["holds"]), ("refuted", False))

    def test_pass_two_without_value_is_not_read(self):
        got = per_run("RV-a", l_r1=stats(pool2=51, share2=F(1, 2)))["l_r1"]
        self.assertIn("pass2_not_read", got)
        self.assertEqual((got["holds"], got["thin"]), (True, False))

    def test_a_refutation_is_thin_only_when_every_refuting_run_is(self):
        thin = stats(share=F(7, 10), share2=F(7, 10),
                     loo=one_out(3, share=F(4, 5), base={"share": F(7, 10), "outside": 50000}))
        firm = stats(share=F(3, 5), share2=F(3, 5))
        got = per_run("RV-a", l_r1=thin, l_r2=firm)
        self.assertEqual((got["l_r1"]["holds"], got["l_r1"]["thin"]), (False, True))
        self.assertEqual((got["l_r2"]["holds"], got["l_r2"]["thin"]), (False, False))
        v = score.verdict_of("RV-a", got)
        self.assertEqual((v["verdict"], v["thin"]), ("refuted", False))
        v = verdict("RV-a", l_r1=thin)
        self.assertEqual((v["verdict"], v["thin"]), ("refuted", True))

    def test_the_values_are_exact(self):
        got = per_run("RV-a")["l_r1"]
        self.assertEqual(got["value"], {"fraction": NG.frac(F(4, 5)), "decimal": 0.8,
                                        "points": 107520})
        self.assertEqual(got["line"]["fraction"], NG.frac(F(20147, 26880)))
        got = per_run("RV-e")["l_r3"]
        self.assertEqual(got["value"]["points"], 50000)
        self.assertEqual(got["line"]["points"], 46870)
        self.assertEqual(got["value"]["decimal"], 50000 / 67200)

    def test_every_word_of_the_verdicts_is_one_the_prose_test_reads(self):
        """`PLAN_CAUSE.md`'s lesson: run on a record built by hand, with a row of no
        value, before the signature."""
        from tests import test_prose_tables as prose
        held = score.verdicts(score.summaries({t: a_run() for t in plan.L_RUNS}))
        self.assertEqual(sorted(held), sorted((*plan.ROWS, "RV-f")))
        for row in plan.ROWS:
            with self.subTest(row):
                self.assertEqual(prose.verdict(held[row]), prose.HOLDS)
                self.assertIs(prose.thin_of(held[row]), False)
        self.assertEqual(prose.verdict(held["RV-f"]), prose.REPORTED)
        self.assertIsNone(prose.thin_of(held["RV-f"]))
        low = score.verdicts(score.summaries({**{t: a_run() for t in plan.L_RUNS},
                                              "l_r2": a_run(share=F(1, 10), outside=1)}))
        self.assertEqual(prose.verdict(low["RV-a"]), prose.REFUTED)
        none = score.verdicts(score.summaries({**{t: a_run() for t in plan.L_RUNS},
                                               "l_r3": a_run(pool=51)}))
        for row in plan.ROWS:
            with self.subTest(row):
                self.assertEqual(none[row]["verdict"], "unadjudicable")
                self.assertEqual(prose.verdict(none[row]), prose.NONE)
        self.assertEqual(json.loads(json.dumps(score.jsonable(none)))["RV-a"]["verdict"],
                         "unadjudicable")

    def test_every_exact_fraction_is_written_as_text(self):
        got = score.jsonable({"a": F(1, 2), "b": [F(3), (1, F(1, 3))], "c": {"d": F(2, 4)}})
        self.assertEqual(got, {"a": NG.frac(F(1, 2)), "b": [NG.frac(F(3)), [1, NG.frac(F(1, 3))]],
                               "c": {"d": NG.frac(F(1, 2))}})
        json.dumps(got)


class TestASessionIsCheckedBeforeItIsRead(unittest.TestCase):

    def setUp(self):
        self.design = small(population.build())

    def record(self) -> dict:
        rows = []
        for i, aid in enumerate(self.design.sessions["pass1"]):
            a = self.design.asks[aid]
            rows.append({"id": a.id, "prompt": a.prompt, "ticket": a.ticket, "reask": 0,
                         "position": i, "digest": a.digest, "failure": None,
                         "payload": {"action": QUEUE}, "served_by": plan.PROVIDER_NAME,
                         "valid": True})
        ask.mark_read(rows)
        return {**json.loads(json.dumps(ask.protocol())), "session": "pass1",
                "sample_sha256": "x", "rows": rows}

    def problems(self, rec: dict, session: str = "pass1", sha: str = "x") -> list[str]:
        return score.session_problems(rec, session, self.design, sha)

    def test_a_record_written_as_the_asker_writes_it_passes(self):
        self.assertEqual(self.problems(self.record()), [])

    def test_and_each_departure_is_caught(self):
        self.assertTrue(self.problems(self.record(), sha="y"))
        self.assertTrue(self.problems(self.record(), session="pass2"))
        changes = {
            "a flag that is not §0's": lambda r: r["rows"][0].update(valid=False),
            "a digest that is not the design's": lambda r: r["rows"][1].update(digest="0" * 16),
            "a re-ask past the bound": lambda r: r["rows"][2].update(reask=3),
            "an answer left unread": lambda r: r["rows"][3].update(read=False),
            "a first ask missing": lambda r: r["rows"].pop(),
            "another protocol": lambda r: r.update(provider={"order": ["baidu"]}),
        }
        for what, change in changes.items():
            with self.subTest(what):
                rec = self.record()
                change(rec)
                self.assertTrue(self.problems(rec))


if __name__ == "__main__":
    unittest.main()
