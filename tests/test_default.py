"""
`PLAN_DEFAULT.md`'s package, pinned before the signature.

  * The constants and the lines are the drafted ones, `T_D` is frozen and the
    seed is the prime after `PLAN_REPORTED.md`'s 151; the four texts are §2.1's,
    byte for byte: `i` and `e` are `PLAN_CAUSE.md`'s, `n` is `i`'s paragraph and
    the notice's sentence, and `s` is `i`'s paragraph under the loop's system
    prompt with the system prompt's sentence once after its anchor.
  * The gate reads every signature line, and every writer of the package
    refuses while the plan is unsigned, before it builds, asks or writes.
  * The design: 136 tickets, 544 prompts, the passes, the defaults' session at
    `T_D` and the smoke run outside it, rebuilt from their seeds.
  * The request is the loop's first call's with DeepInfra's pin, as the SDK
    double receives it, `s`'s system prompt included.
  * Stage B keeps every attempt, the provider and the reasoning, never a label;
    its validity flag is §0's, so an empty object is valid; its console prints
    counts and never a queue; it resumes where it stopped, every kept answer with
    its own seconds, and an outage or a rate limit through every wait stops it
    unrecorded.
  * Stage C's `A` and `W`, the midpoint contrasts, `DF-f`'s minimum, errors,
    *thin* and no-value rules, on rows built by hand, and its word for no value
    read by the prose test.

**No answer of the model is read here, and none is scored before the
signature**: the only answers are the double's or written by hand. The checks
that read `PLAN_CAUSE.md`'s records read their digests and print nothing.
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
import math
import os
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from harness.domain import ACTIONS

from authorship import protocol as aprotocol
from authorship import run as erun
from default import ask, gates, plan, population, prompts, sample, score
from impasse import protocol as iprotocol
from reasoned_loop import protocol as p
from tests.doubles import OpenRouterShapedClient, fake_sdk

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
SIGNED = {"passes": True, "found": 1, "unsigned": 0, "what": "", "source": ""}
API_KEY = (200, {"data": {"is_management_key": False, "is_provisioning_key": False}})
F = Fraction
RULE = {"action": "T2_TECHNICAL", "conditions": [{"attr": "severity", "op": "eq", "value": 1}],
        "beats": [], "loses_to": [], "note": "una regla"}

V_TEXT = ("BASE DE REGLAS: no se te muestra en este paso. Escribe tu regla para este\n"
          "ticket; si se solapa con reglas existentes de OTRA cola, se te listaran despues.\n")
I_TEXT = (V_TEXT + "\n"
          "AVISO DEL MOTOR: ninguna regla de la base casa este ticket. Por eso no ha podido\n"
          "decidirlo.\n")
E_TEXT = "BASE DE REGLAS: vacia. Esta es la primera regla.\n"
N_SENTENCE = ("Si la regla que falta contiene otras reglas de la lista, escribela entera: las\n"
              "que caen dentro de ella siguen en pie y le ganan alli sin declarar nada.\n")
S_SENTENCE = ("Y si tu regla contiene a otras, tampoco: dentro de cada una de ellas sigue\n"
              "ganando la contenida, y la tuya decide solo el resto de su region.\n")
ANCHOR = "no declares nada: el nivel 1 ya lo resuelve.\n"

BY_DEFAULT = {"H08": (45, 388, 658, 725, 762, 855, 1160, 1318, 1807),
              "H28": (105, 106, 120, 294, 301, 339, 642),
              "H29": (1, 21, 50, 64, 86, 91, 102, 147, 162, 163, 467, 805)}


class DeepInfraShaped(OpenRouterShapedClient):
    """The double, served by the pinned provider, reasoning on every call."""
    PROVIDER = plan.PROVIDER_NAME
    REASONING = "H29 falta; las reglas de dentro siguen en pie."

    def _create(self, **kwargs):
        resp = super()._create(**kwargs)
        resp.choices[0].message = SimpleNamespace(content=resp.choices[0].message.content,
                                                  reasoning=self.REASONING)
        resp.usage.completion_tokens_details = SimpleNamespace(reasoning_tokens=321)
        return resp


class RateLimitError(Exception):
    """What `openai` raises on an HTTP 429, by its class name."""


def answers(kwargs) -> str:
    return json.dumps(RULE)


def fake_checks(passes: bool = True, design=None) -> gates.Checks:
    g = {"passes": passes}
    return gates.Checks(g1=g, g2=g, g3=g, g4=SIGNED, design=design or population.build())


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


def live(sleep=lambda s: None) -> p.Live:
    return ask.build_live(sleep=sleep)


def hand_tickets() -> dict[str, dict]:
    """Stage A's tickets as a record would carry them, written by hand: `T_D`'s
    by §0's split, and every other ticket a rule of none."""
    out = {str(t): {"governing": "H20", "queue": "T2_TECHNICAL", "group": "none"}
           for t in plan.TICKETS}
    for d, ts in BY_DEFAULT.items():
        for t in ts:
            out[str(t)] = {"governing": d, "queue": "T2_TECHNICAL" if d == "H08" else "T1_GENERAL",
                           "group": "many"}
    return out


# ---------------------------------------------------------------------------
# The constants and the texts
# ---------------------------------------------------------------------------

class TestTheConstantsAreTheDraftedOnes(unittest.TestCase):

    def test_the_lines_and_their_sides(self):
        self.assertEqual(plan.LINES, {"DF-a": F(1, 10), "DF-b": F(1, 5), "DF-c": F(0),
                                      "DF-d": F(0), "DF-e": F(0), "DF-f": F(-1, 10)})
        self.assertEqual(plan.SIDES, {"DF-a": "within", "DF-b": ">=", "DF-c": ">=",
                                      "DF-d": ">=", "DF-e": ">=", "DF-f": ">="})

    def test_the_limits(self):
        self.assertEqual(plan.MAX_INVALID_SHARE, F(1, 20))
        self.assertEqual(plan.DF_A_MIN_TICKETS, 50)
        self.assertEqual(plan.DF_MIN_GAP, F(1, 10))
        self.assertEqual(plan.MAX_CONSECUTIVE_FAILURES, 5)
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_sessions_and_the_seed(self):
        self.assertEqual(plan.SESSIONS, ("smoke", "pass1", "pass2", "defaults"))
        self.assertEqual(plan.PASSES, ("pass1", "pass2"))
        self.assertEqual((plan.SMOKE_PER_ARM, plan.DEFAULTS_REPEATS, plan.ORDER_SEED), (2, 4, 157))
        self.assertEqual(plan.ARMS, prompts.ARMS)
        self.assertEqual(plan.ARMS, ("i", "e", "n", "s"))

    def test_the_seed_is_no_closed_threads(self):
        from cause import plan as cplan
        from decided import plan as dplan
        from reported import plan as rpplan
        self.assertNotIn(plan.ORDER_SEED, (cplan.ORDER_SEED, dplan.ORDER_SEED,
                                           rpplan.ORDER_SEED))
        self.assertTrue(all(plan.ORDER_SEED % k for k in range(2, plan.ORDER_SEED)))
        self.assertFalse(any(all(n % k for k in range(2, n))
                             for n in range(rpplan.ORDER_SEED + 1, plan.ORDER_SEED)))

    def test_the_tickets_are_halves_and_t_d_is_frozen(self):
        self.assertEqual(len(plan.TICKETS), plan.N_TICKETS)
        self.assertEqual(plan.N_TICKETS, 136)
        self.assertEqual(hashlib.sha256(json.dumps(list(plan.TICKETS)).encode())
                         .hexdigest()[:16], "0fe4b09ac90e3ec2")
        self.assertEqual(plan.DEFAULTS, tuple(sorted(t for ts in BY_DEFAULT.values()
                                                     for t in ts)))
        self.assertEqual(len(plan.DEFAULTS), plan.N_DEFAULTS)
        self.assertEqual(plan.N_DEFAULTS, 28)
        self.assertTrue(set(plan.DEFAULTS) <= set(plan.TICKETS))
        self.assertFalse(set(plan.ONCALL) & set(plan.DEFAULTS))

    def test_the_request_is_the_loops_with_deepinfras_pin(self):
        self.assertEqual(plan.PROVIDER, {"order": ["deepinfra/fp8"], "allow_fallbacks": False})
        self.assertEqual(plan.PROVIDER_NAME, "DeepInfra")
        self.assertEqual(plan.MODEL, "deepseek/deepseek-v4-flash")
        self.assertEqual(plan.TEMPERATURE, 0)
        self.assertEqual(plan.settings(), {"reasoning": {"effort": "high"}, "max_tokens": 16000})
        self.assertEqual((plan.N, plan.SEED, plan.LEVEL), (2000, 17, 3))

    def test_the_paths_follow_out(self):
        with TempOut() as d:
            self.assertEqual(plan.ask_path("defaults"), d / "ask_defaults.json")
            self.assertEqual(plan.partial_path("pass1"), d / "ask_pass1.partial.jsonl")
            self.assertEqual(plan.sample_path(), d / "sample.json")
            self.assertEqual(plan.score_path(), d / "score.json")
        with self.assertRaises(ValueError):
            plan.ask_path("oncall")

    def test_validity_is_section_zeros(self):
        self.assertTrue(plan.valid(None, {}, plan.PROVIDER_NAME))
        self.assertTrue(plan.valid(None, dict(RULE), plan.PROVIDER_NAME))
        self.assertFalse(plan.valid("RuntimeError: 429", None, plan.PROVIDER_NAME))
        self.assertFalse(plan.valid(None, "{}", plan.PROVIDER_NAME))
        self.assertFalse(plan.valid(None, dict(RULE), "Baidu"))
        self.assertFalse(plan.valid(None, dict(RULE), None))


class TestTheFourTexts(unittest.TestCase):

    def test_byte_for_byte(self):
        self.assertEqual(prompts.PARAGRAPHS, {"i": I_TEXT, "e": E_TEXT, "n": I_TEXT + N_SENTENCE,
                                              "s": I_TEXT})
        self.assertEqual((prompts.NOTICE_SENTENCE, prompts.SYSTEM_SENTENCE, prompts.ANCHOR),
                         (N_SENTENCE, S_SENTENCE, ANCHOR))

    def test_the_digests_the_plan_quotes(self):
        self.assertEqual(prompts.digests(), {"system_prompt": "7b883f03a863d647",
                                             "system_prompt_s": "0df653ed744db1e8",
                                             "paragraph_i": "24b1b5c42568dd32",
                                             "paragraph_e": "2a559349c3792280",
                                             "paragraph_n": "6348841de1884ded",
                                             "paragraph_s": "24b1b5c42568dd32"})
        self.assertEqual(prompts.sha16(N_SENTENCE), "7b92056cb794bf51")
        self.assertEqual(prompts.sha16(S_SENTENCE), "2d7c177e846c345b")

    def test_i_and_e_are_causes_and_i_is_v1ns(self):
        from cause import prompts as cprompts
        self.assertEqual(prompts.PARAGRAPHS["i"], cprompts.PARAGRAPHS["i"])
        self.assertEqual(prompts.PARAGRAPHS["e"], cprompts.PARAGRAPHS["e"])
        self.assertEqual(prompts.PARAGRAPHS["i"], iprotocol.NOTICE_BASE)
        self.assertEqual(prompts.SYSTEM_PROMPT, cprompts.SYSTEM_PROMPT)
        case = population.build().asks["i:105"].case
        self.assertEqual(prompts.ask("i", 105, case).messages(),
                         iprotocol.messages_for(case, impasse=True))

    def test_the_system_prompts_sentence_is_inserted_once_after_its_anchor(self):
        loop = p.SYSTEM_PROMPT
        with_s = prompts.SYSTEM_PROMPT_S
        self.assertEqual(loop.count(ANCHOR), 1)
        self.assertEqual(with_s.count(S_SENTENCE), 1)
        self.assertIn(ANCHOR + S_SENTENCE, with_s)
        self.assertEqual(with_s.replace(S_SENTENCE, "", 1), loop)
        self.assertLess(with_s.index(S_SENTENCE), with_s.index("ATRIBUTOS DISPONIBLES"))

    def test_only_s_and_only_n_carry_their_sentences(self):
        for arm in prompts.ARMS:
            with self.subTest(arm):
                self.assertEqual(prompts.system_prompt(arm) == prompts.SYSTEM_PROMPT_S,
                                 arm == "s")
                self.assertEqual(N_SENTENCE in prompts.PARAGRAPHS[arm], arm == "n")
                self.assertNotIn(N_SENTENCE, prompts.system_prompt(arm))
                self.assertNotIn(S_SENTENCE, prompts.PARAGRAPHS[arm])

    def test_they_name_no_queue_and_no_rule(self):
        self.assertTrue(gates.the_sentences()["passes"])

    def test_every_arm_sends_its_system_prompt_and_its_paragraph(self):
        case = population.build().asks["i:105"].case
        for arm in prompts.ARMS:
            with self.subTest(arm):
                self.assertTrue(prompts.user_message(arm, case)
                                .startswith(prompts.PARAGRAPHS[arm] + "\nTICKET EN IMPASSE:\n"))
                self.assertEqual(prompts.ask(arm, 105, case).messages()[0]["content"],
                                 prompts.SYSTEMS[arm])

    def test_a_repetition_asks_its_prompt(self):
        a = prompts.ask("n", 105, population.build().asks["n:105"].case, 3)
        self.assertEqual((a.id, a.prompt), ("n:105#3", "n:105"))
        with self.assertRaises(ValueError):
            prompts.ask_id("v", 1)


# ---------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------

class TestTheGateCountsEverySignature(unittest.TestCase):

    def test_blank_signed_and_a_blank_second_line(self):
        cases = (("**Signed by Sergi: ____ (date: ____)**\n", False),
                 ("**Signed by Sergi: Sergi Parpal (date: 2026-12-04)**\n", True),
                 ("**Signed by Sergi: Sergi Parpal (date: 2026-12-04)**\n"
                  "**Signed by Sergi: ____ (date: ____)**\n", False),
                 ("no signature line at all\n", False))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "PLAN.md"
            for text, ok in cases:
                path.write_text(text)
                with self.subTest(text=text):
                    self.assertEqual(plan.gate_signature(path)["passes"], ok)

    def test_the_plan_carries_one_signature_line(self):
        """§0's, and no other. Whether it is filled in is not pinned here: a
        test that pinned the draft's blank line would fail at the signature,
        as two of `PLAN_APPLY.md`'s did on 2026-10-23."""
        self.assertEqual(plan.gate_signature(REPO / "PLAN_DEFAULT.md")["found"],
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
        with mock.patch.dict(os.environ), \
             mock.patch.object(gates, "run_checks", return_value=fake_checks()), \
             mock.patch.object(gates, "report"), \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(ask, "build_live",
                               side_effect=AssertionError("asker built")) as built, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             mock.patch("builtins.print"):
            os.environ.pop("OPENROUTER_API_KEY", None)
            for main in (ask.main, sample.main, score.main):
                with self.subTest(main.__module__):
                    self.assertEqual(main(["--dry-run"]), 0)
        for m in (fetch, built, write):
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
            for s in ("pass1", "pass2", "defaults"):
                with self.subTest(s), self.assertRaises(SystemExit):
                    ask.main(["--session", s])
        fetch.assert_not_called()
        checks.assert_not_called()


# ---------------------------------------------------------------------------
# The design
# ---------------------------------------------------------------------------

class TestTheDesign(unittest.TestCase):

    def setUp(self):
        self.design = population.build()

    def test_the_counts(self):
        base = [a for a in self.design.asks.values() if a.rep == 0]
        reps = [a for a in self.design.asks.values() if a.rep]
        self.assertEqual(len(base), 544)
        self.assertEqual(len(reps), 448)
        for arm in prompts.ARMS:
            with self.subTest(arm):
                self.assertEqual(len(self.design.prompts_of(arm)), 136)
        self.assertEqual({s: len(v) for s, v in self.design.sessions.items()},
                         {"smoke": 8, "pass1": 544, "pass2": 544, "defaults": 448})

    def test_the_sessions(self):
        self.assertTrue(gates.asks_and_sessions(self.design)["passes"])

    def test_the_orders_come_back_from_the_seed(self):
        self.assertEqual(population.sessions_for(plan.TICKETS), self.design.sessions)

    def test_the_texts_check(self):
        self.assertTrue(gates.one_text_apart(self.design)["passes"])
        self.assertTrue(gates.i_is_v1ns(self.design)["passes"])
        self.assertTrue(gates.builders()["passes"])
        self.assertTrue(gates.digests(self.design)["passes"])

    def test_i_and_e_carry_causes_digests(self):
        """Read off `PLAN_CAUSE.md`'s records: digests only, nothing printed."""
        sample_rec, sessions = gates.cause_records()
        self.assertTrue(gates.i_and_e_are_the_causes(self.design, sample_rec, sessions)["passes"])

    def test_t_d_is_the_defaults_tickets_by_level_3s_list(self):
        sample_rec, _ = gates.cause_records()
        self.assertTrue(gates.the_tickets(sample_rec)["passes"])
        from halves import sample as hsample
        gov = hsample.governing()
        self.assertEqual({d: tuple(t for t in plan.DEFAULTS if gov[t][0] == d)
                          for d in BY_DEFAULT}, BY_DEFAULT)

    def test_the_asker_path_names_no_label(self):
        self.assertTrue(gates.no_label_on_the_asker_path()["passes"])

    def test_the_guard(self):
        self.assertTrue(gates.the_guard()["passes"])

    def test_the_askers_flag_is_section_zeros(self):
        self.assertTrue(gates.the_askers_flag(self.design)["passes"])


# ---------------------------------------------------------------------------
# The request, and Stage B
# ---------------------------------------------------------------------------

class TestTheRequest(unittest.TestCase):

    def test_what_the_sdk_receives(self):
        for aid in ("n:105", "s:105"):
            with self.subTest(aid):
                a = population.build().asks[aid]
                client = DeepInfraShaped(answers)
                with fake_sdk(openai=client):
                    got = live().ask(a.messages())
                self.assertEqual(got.payload, RULE)
                sent = client.peticiones[0]
                self.assertEqual(sent["model"], plan.MODEL)
                self.assertEqual(sent["messages"], a.messages())
                self.assertEqual(sent["messages"][0]["content"], prompts.SYSTEMS[a.arm])
                self.assertEqual(sent["temperature"], plan.TEMPERATURE)
                self.assertEqual(sent["max_tokens"], plan.MAX_TOKENS)
                self.assertEqual(sent["extra_body"], {"reasoning": plan.REASONING,
                                                      "provider": plan.PROVIDER})
                self.assertEqual(sent["response_format"], {"type": "json_object"})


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

    def run_session(self, out: Path, session: str, asker, clock=None) -> tuple[list, list]:
        header = {"protocol": json.loads(json.dumps(ask.protocol())), "session": session,
                  "sample_sha256": "x"}
        kwargs = {"clock": clock} if clock else {}
        return ask.ask(session, self.design, asker, out / f"{session}.jsonl", header, **kwargs)

    def test_a_pass_keeps_the_attempts_the_provider_the_reasoning_and_no_label(self):
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=DeepInfraShaped(answers)), \
             mock.patch("builtins.print"):
            rows, resumed = self.run_session(Path(d), "pass1", live())
        self.assertEqual([r["id"] for r in rows], self.design.sessions["pass1"])
        self.assertEqual(resumed, [])
        for r in rows:
            with self.subTest(r["id"]):
                self.assertTrue(r["valid"])
                self.assertTrue(r["names_a_queue"])
                self.assertEqual(r["served_by"], plan.PROVIDER_NAME)
                self.assertEqual(r["digest"], self.design.asks[r["id"]].digest)
                self.assertEqual(r["payload"], RULE)
                self.assertEqual(r["reasoning"], DeepInfraShaped.REASONING)
                self.assertEqual(r["call_attempts"][-1]["reasoning_tokens"], 321)
                self.assertFalse({"truth", "truth_rule", "correct", "class"} & set(r))

    def test_the_console_prints_counts_and_never_a_queue(self):
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=DeepInfraShaped(answers)), \
             mock.patch("builtins.print") as printed:
            rows, _ = self.run_session(Path(d), "pass1", live())
        out = " ".join(str(x) for c in printed.call_args_list for x in c.args)
        self.assertTrue(rows)
        self.assertIn(f"{len(rows)}/{len(rows)}", out)
        for q in ACTIONS:
            with self.subTest(q):
                self.assertNotIn(q, out)

    def test_an_empty_object_is_valid_as_section_zero_says(self):
        with tempfile.TemporaryDirectory() as d, \
             fake_sdk(openai=DeepInfraShaped(lambda kwargs: "{}")), \
             mock.patch("builtins.print"):
            rows, _ = self.run_session(Path(d), "pass1", live())
        self.assertTrue(rows)
        for r in rows:
            with self.subTest(r["id"]):
                self.assertTrue(r["valid"])
                self.assertFalse(r["names_a_queue"])
                self.assertEqual(r["payload"], {})

    def test_an_answer_from_another_provider_is_invalid(self):
        with tempfile.TemporaryDirectory() as d, \
             fake_sdk(openai=OpenRouterShapedClient(answers)), mock.patch("builtins.print"):
            rows, _ = self.run_session(Path(d), "pass1", live())
        self.assertTrue(rows)
        self.assertFalse(any(r["valid"] for r in rows))

    def test_an_interrupted_session_resumes_where_it_stopped_keeping_its_seconds(self):
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=DeepInfraShaped(answers)), \
             mock.patch("builtins.print"):
            with self.assertRaises(KeyboardInterrupt):
                self.run_session(Path(d), "pass1", Interrupting(live(), 4), clock=Ticking(7.0))
            first = [json.loads(x) for x in (Path(d) / "pass1.jsonl").read_text().splitlines()[1:]]
            rows, resumed = self.run_session(Path(d), "pass1", live(), clock=Ticking(2.0))
        self.assertEqual([r["id"] for r in rows], self.design.sessions["pass1"])
        self.assertEqual(len(resumed), 1)
        self.assertEqual(len(first), 3)
        kept = {r["id"]: r["seconds"] for r in first}
        for r in rows:
            with self.subTest(r["id"]):
                self.assertEqual(r["seconds"], kept.get(r["id"], 2.0))

    def test_an_outage_stops_the_session_without_recording_it(self):
        with tempfile.TemporaryDirectory() as d, mock.patch("builtins.print"):
            with self.assertRaises(ask.Outage):
                self.run_session(Path(d), "pass1", Failing())
            lines = (Path(d) / "pass1.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 1)          # the header, and no failure

    def test_a_rate_limit_through_every_wait_stops_it_unrecorded(self):
        def refused(kwargs):
            raise RateLimitError("Error code: 429")

        waits = []
        with tempfile.TemporaryDirectory() as d, fake_sdk(openai=DeepInfraShaped(refused)), \
             mock.patch("builtins.print"):
            with self.assertRaises(erun.Outage):
                self.run_session(Path(d), "pass1", live(sleep=waits.append))
            lines = (Path(d) / "pass1.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 1)
        for w in plan.RATE_LIMIT_WAIT:
            self.assertIn(w, waits)

    def test_the_smoke_run_end_to_end_and_the_turns(self):
        with TempOut(), fake_sdk(openai=DeepInfraShaped(answers)), \
             mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch("reuse.run.fetch_key_info", return_value=API_KEY), \
             mock.patch.object(gates, "run_checks",
                               return_value=fake_checks(design=self.design)), \
             mock.patch.object(gates, "report"), \
             mock.patch.object(ask, "sample_matches", return_value=(True, "the design")), \
             mock.patch.object(ask, "sample_sha256", return_value="x"), \
             mock.patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-double"}), \
             mock.patch("builtins.print"):
            self.assertEqual(ask.main(["--session", "smoke"]), 0)
            ok, why = ask.smoke_check()
            self.assertTrue(ok, why)
            self.assertTrue(ask.turn_check("pass1")[0])
            self.assertFalse(ask.turn_check("pass2")[0])
            self.assertFalse(ask.turn_check("defaults")[0])
            rec = json.loads(plan.ask_path("smoke").read_text())
            self.assertEqual(rec["paragraphs"], prompts.PARAGRAPHS)
            self.assertEqual(rec["system_prompts"], prompts.SYSTEMS)
            self.assertEqual(rec["provider"], plan.PROVIDER)
            self.assertFalse(plan.partial_path("smoke").exists())
            with self.assertRaises(SystemExit):     # never over a paid record
                ask.main(["--session", "smoke"])


class TestTheSmokeCheck(unittest.TestCase):

    def record(self, **row) -> dict:
        base = {"arm": "i", "valid": True,
                "call_attempts": [{"provider": plan.PROVIDER_NAME, "finish_reason": "stop",
                                   "reasoning_tokens": 9, "error": None}]}
        rows = [{**base, "arm": a} for a in prompts.ARMS]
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
        attempt = {"provider": plan.PROVIDER_NAME, "finish_reason": "stop", "error": None}
        self.assertFalse(self.check(self.record(call_attempts=[{**attempt, "reasoning_tokens": 0}])))
        self.assertFalse(self.check(self.record(call_attempts=[
            {**attempt, "reasoning_tokens": 9, "finish_reason": "length"}])))
        self.assertFalse(self.check(self.record(call_attempts=[
            {**attempt, "reasoning_tokens": 9, "provider": "Baidu"}])))
        # an attempt refused for the rate never reached the model, and is not read
        self.assertTrue(self.check(self.record(call_attempts=[
            {"provider": None, "error": plan.RATE_LIMITED},
            {**attempt, "reasoning_tokens": 9}])))
        rec = self.record()
        rec["provider"] = {"order": ["baidu"], "allow_fallbacks": False}
        self.assertFalse(self.check(rec))


# ---------------------------------------------------------------------------
# Stage C, on rows built by hand
# ---------------------------------------------------------------------------

def row(arm: str, ticket: int, cls: str | None, session: str = "pass1", valid: bool = True,
        rep: int = 0) -> dict:
    ok = valid and cls is not None
    return {"arm": arm, "ticket": ticket, "session": session, "valid": ok,
            "class": cls if valid else None, "prompt": f"{arm}:{ticket}", "rep": rep,
            "payload": dict(RULE), "codes": None, "names_a_queue": True,
            "right_queue": ok and cls != "wrong_queue", "reasoning": ""}


def rows_for(classes: dict[str, list[str]], tickets, sessions=("pass1", "pass2")) -> list[dict]:
    """Each arm's class at every ticket, in every session."""
    return [row(a, t, c, s) for a, cs in classes.items() for t, c in zip(tickets, cs)
            for s in sessions]


WITH_DEFAULTS = ("pass1", "pass2", "defaults")


class TestStageC(unittest.TestCase):

    def setUp(self):
        self.T = list(plan.TICKETS)
        self.D = list(plan.DEFAULTS)
        self.O = [t for t in self.T if t not in set(self.D)]
        self.tickets = hand_tickets()

    def classes(self, whole: int, n: int = 28, wrong: int = 0) -> list[str]:
        return (["whole"] * whole + ["wrong_queue"] * wrong
                + ["other"] * (n - whole - wrong))

    def at_d(self, **arms) -> list[dict]:
        return rows_for({a: self.classes(k) for a, k in arms.items()}, self.D, WITH_DEFAULTS)

    def test_holds_reads_each_side(self):
        self.assertTrue(score.holds("DF-b", F(1, 5)))
        self.assertFalse(score.holds("DF-b", F(1, 5) - F(1, 1000)))
        self.assertTrue(score.holds("DF-c", F(0)))              # at least half: a tie holds
        self.assertFalse(score.holds("DF-c", F(-1, 1000)))
        self.assertTrue(score.holds("DF-a", F(1, 10)) and score.holds("DF-a", F(-1, 10)))
        self.assertFalse(score.holds("DF-a", F(11, 100)))
        self.assertTrue(score.holds("DF-f", F(-1, 10)))
        self.assertFalse(score.holds("DF-f", F(-1, 10) - F(1, 1000)))

    def test_a_reads_every_valid_answer_and_w_the_right_queues(self):
        rows = [row("e", 1, "whole"), row("e", 2, "wrong_queue"), row("e", 3, "no_rule"),
                row("e", 4, "other")]
        self.assertEqual(score.share(score.tally_a(rows, ("e",), [1, 2, 3, 4], ("pass1",))["e"]),
                         F(1, 4))
        self.assertEqual(score.share(score.tally(rows, ("e",), [1, 2, 3, 4], ("pass1",))["e"]),
                         F(1, 2))

    def test_a_contrast_is_exact_and_its_error_is_the_clustered_one(self):
        rows = self.at_d(e=20, i=6)
        tal = score.tally_a(rows, ("e", "i"), self.D, WITH_DEFAULTS)
        value, se = score.contrast(score.COEFFS["DF-b"], tal)
        self.assertEqual(value, F(20, 28) - F(6, 28))
        we, wi, d = F(20, 28), F(6, 28), 84
        u = [(3 * (k < 20) - float(we) * 3) / d - (3 * (k < 6) - float(wi) * 3) / d
             for k in range(28)]
        self.assertAlmostEqual(se, math.sqrt(28 / 27 * sum(x * x for x in u)), places=12)

    def test_df_b_holds_and_is_not_thin_far_from_its_line(self):
        # e's whole answers spread over the three defaults, so no default left out turns it
        classes_e = ["whole" if k % 4 else "other" for k in range(28)]
        rows = (rows_for({"e": classes_e}, self.D, WITH_DEFAULTS)
                + rows_for({"i": self.classes(0)}, self.D, WITH_DEFAULTS))
        v = score.contrast_row("DF-b", rows, self.tickets)
        self.assertEqual(v["verdict"], score.HOLDS)
        self.assertFalse(v["thin"])
        self.assertEqual(set(v["by_session"]), set(WITH_DEFAULTS))
        self.assertEqual(set(v["leaving_one_default_out"]), {"H08", "H28", "H29"})

    def test_a_session_alone_on_the_other_side_makes_it_thin(self):
        rows = (rows_for({"e": self.classes(28), "i": self.classes(0)}, self.D, ("pass1", "pass2"))
                + rows_for({"e": self.classes(0), "i": self.classes(0)}, self.D, ("defaults",)))
        v = score.contrast_row("DF-b", rows, self.tickets)
        self.assertEqual(v["verdict"], score.HOLDS)     # 2/3 pooled, over a fifth
        self.assertTrue(v["thin"])
        self.assertEqual(v["by_session"]["defaults"]["fraction"], "0")

    def test_one_default_left_out_on_the_other_side_makes_it_thin(self):
        """e writes whole only at `H29`'s twelve tickets: leaving them out turns it."""
        cls_e = ["whole" if t in BY_DEFAULT["H29"] else "other" for t in self.D]
        rows = (rows_for({"e": cls_e}, self.D, WITH_DEFAULTS)
                + rows_for({"i": self.classes(0)}, self.D, WITH_DEFAULTS))
        v = score.contrast_row("DF-b", rows, self.tickets)
        self.assertEqual(v["verdict"], score.HOLDS)     # 12/28
        self.assertEqual(v["leaving_one_default_out"]["H29"]["fraction"], "0")
        self.assertTrue(v["thin"])

    def test_too_many_invalid_answers_leave_no_value(self):
        rows = self.at_d(e=20, i=6)
        for r in rows[:9]:                               # 9 of 168, over a twentieth
            r["valid"], r["class"] = False, None
        self.assertEqual(score.contrast_row("DF-b", rows, self.tickets)["verdict"],
                         score.NO_VALUE)
        for r in rows[:1]:
            r["valid"], r["class"] = True, "whole"
        self.assertNotEqual(score.contrast_row("DF-b", rows, self.tickets)["verdict"],
                            score.NO_VALUE)

    def test_df_c_and_df_d_need_a_gap_and_hold_at_half(self):
        small_gap = self.at_d(e=10, i=8, n=9, s=9)
        for rid in ("DF-c", "DF-d"):
            with self.subTest(rid):
                self.assertEqual(score.contrast_row(rid, small_gap, self.tickets)["verdict"],
                                 score.NO_VALUE)
        at_half = self.at_d(e=20, i=6, n=13, s=12)
        c = score.contrast_row("DF-c", at_half, self.tickets)
        self.assertEqual((c["verdict"], c["value"]["fraction"]), (score.HOLDS, "0"))
        d = score.contrast_row("DF-d", at_half, self.tickets)
        self.assertEqual(d["verdict"], score.REFUTED)
        self.assertEqual(d["value"]["fraction"], str(F(-1, 28)))

    def test_df_e_reads_h29s_tickets_and_leaves_one_out(self):
        h29 = list(BY_DEFAULT["H29"])
        rows = rows_for({"e": ["whole"] * 12, "i": ["other"] * 12,
                         "n": ["whole"] * 7 + ["other"] * 5}, h29, WITH_DEFAULTS)
        v = score.contrast_row("DF-e", rows, self.tickets)
        self.assertEqual(v["tickets"], 12)
        self.assertEqual(v["verdict"], score.HOLDS)
        self.assertEqual(v["value"]["fraction"], str(F(7, 12) - F(1, 2)))
        self.assertEqual(set(v["leaving_one_ticket_out"]), {str(t) for t in h29})
        none = rows_for({"e": ["whole"] + ["other"] * 11, "i": ["other"] * 12,
                         "n": ["whole"] * 12}, h29, WITH_DEFAULTS)
        self.assertEqual(score.contrast_row("DF-e", none, self.tickets)["verdict"],
                         score.NO_VALUE)

    def test_df_f_reads_the_minimum_and_names_its_arm(self):
        n = len(self.O)
        whole = lambda k: ["whole"] * k + ["other"] * (n - k)   # noqa: E731
        rows = rows_for({"i": whole(90), "n": whole(85), "s": whole(80)}, self.O)
        v = score.df_f(rows)
        self.assertEqual(v["attained_by"], "s")
        self.assertEqual(v["value"]["fraction"], str(F(80 - 90, n)))
        self.assertEqual(v["verdict"], score.HOLDS)
        worse = rows_for({"i": whole(90), "n": whole(85), "s": whole(70)}, self.O)
        self.assertEqual(score.df_f(worse)["verdict"], score.REFUTED)

    def test_df_a_reads_ticket_by_ticket_and_needs_fifty(self):
        comparator = {str(t): {"answers": 2, "right_queue": 2, "whole": 1} for t in self.T[:60]}
        rows = rows_for({"i": ["whole"] * 136}, self.T)
        v = score.df_a(rows, comparator)
        self.assertEqual(v["verdict"], score.REFUTED)    # 1 − 1/2 at every ticket
        self.assertEqual(v["value"]["fraction"], "1/2")
        self.assertEqual(v["tickets"], 60)
        few = {k: comparator[k] for k in list(comparator)[:49]}
        self.assertEqual(score.df_a(rows, few)["verdict"], score.NO_VALUE)
        level = rows_for({"i": ["whole", "other"] * 68}, self.T)
        half = {str(t): {"answers": 2, "right_queue": 2, "whole": 2 if k % 2 == 0 else 0}
                for k, t in enumerate(self.T[:60])}
        self.assertEqual(score.df_a(level, half)["verdict"], score.HOLDS)

    def test_a_row_with_no_value_reads_as_none_in_the_prose_test(self):
        """`PLAN_CAUSE.md`'s lesson: the scorer's word for no value is one
        `tests/test_prose_tables.py` reads."""
        from tests import test_prose_tables as prose
        got = score.contrast_row("DF-c", self.at_d(e=10, i=8, n=9), self.tickets)
        self.assertEqual(got["verdict"], "unadjudicable")
        self.assertEqual(prose.verdict(got), prose.NONE)
        held = score.contrast_row("DF-b", self.at_d(e=20, i=6), self.tickets)
        self.assertEqual(prose.verdict(held), prose.HOLDS)

    def test_the_scorer_end_to_end_on_a_hand_written_rule(self):
        """Every session's every ask answered with one rule written by hand, and
        a Stage A record whose references are invented: the scorer runs through,
        and every row and the reported block come out with a verdict or a
        reason."""
        design = population.build()
        records = {}
        for s in score.WITH_DEFAULTS:
            rows = []
            for k, aid in enumerate(design.sessions[s]):
                a = design.asks[aid]
                rows.append({"session": s, "position": k, "id": aid, "prompt": a.prompt,
                             "arm": a.arm, "ticket": a.ticket, "rep": a.rep,
                             "valid": True, "names_a_queue": True, "payload": dict(RULE),
                             "served_by": plan.PROVIDER_NAME,
                             "reasoning": "H08 falta; las de dentro siguen en pie",
                             "call_attempts": [{"provider": plan.PROVIDER_NAME,
                                                "finish_reason": "stop", "error": None,
                                                "prompt_tokens": 1800, "completion_tokens": 5000,
                                                "reasoning_tokens": 4800}],
                             "retries": [], "seconds": 60.0, "failure": None})
            records[s] = {"rows": rows}
        comparator = {str(t): {"answers": 2, "right_queue": 2, "whole": 1} for t in plan.TICKETS}
        one = [{"session": "pass1", "valid": True, "class": "whole"}]
        refs = {"cause": {a: {str(t): one for t in plan.TICKETS} for a in ("i", "e")},
                "df_a_comparator": comparator,
                "halves_e_at_T_D": {str(t): one for t in plan.DEFAULTS},
                "causes": {str(t): {"impasse": {"IMPASSE": 1}} for t in plan.DEFAULTS[:19]}}
        got = score.score(records, {"tickets": self.tickets, "references": refs})
        self.assertEqual(set(got["verdicts"]), set(plan.ROWS))
        for rid, v in got["verdicts"].items():
            with self.subTest(rid):
                self.assertIn(v["verdict"], (score.HOLDS, score.REFUTED, score.NO_VALUE))
        self.assertEqual(set(got["DF-g"]["calls"]), set(score.WITH_DEFAULTS))
        self.assertEqual(got["DF-g"]["where_the_loops_met_an_impasse"]["a_deepinfra_loop"]
                         ["tickets"], 19)
        json.dumps(got, default=str)

    def test_an_operator_the_dsl_refuses_is_no_rule_and_stays_valid(self):
        """`draft_ext` declares None for a condition the DSL refuses, which
        `draft_class` classes *no rule*; an operator outside `harness.dsl.OPS`
        raised before that `except`, and Stage C's first launch stopped on one
        (2026-12-04). The guard keeps the declared contract."""
        t = plan.DEFAULTS[0]
        base = {"ticket": t, "arm": "n", "prompt": f"n:{t}", "rep": 0,
                "served_by": plan.PROVIDER_NAME, "failure": None, "valid": True}
        gt = {**RULE, "conditions": [{"attr": "severity", "op": "gt", "value": 1}]}
        mixed = {**RULE, "conditions": [{"attr": "severity", "op": "eq", "value": 1},
                                        {"attr": "prior_tickets_30d", "op": "lt", "value": 3}]}
        rows = [{**base, "id": "gt", "payload": gt, "action": gt["action"]},
                {**base, "id": "mixed", "payload": mixed, "action": mixed["action"]},
                {**base, "id": "rule", "payload": dict(RULE), "action": RULE["action"]}]
        got = {r["id"]: r for r in score.classed_rows({"pass1": {"rows": rows}}, self.tickets)}
        for rid in ("gt", "mixed"):
            with self.subTest(rid):
                self.assertTrue(got[rid]["valid"])
                self.assertEqual(got[rid]["class"], "no_rule")
                self.assertIsNone(got[rid]["codes"])
                self.assertTrue(score.refused_by_the_dsl(got[rid]["payload"]))
        self.assertNotEqual(got["rule"]["class"], "no_rule")
        self.assertFalse(score.refused_by_the_dsl(RULE))
        self.assertFalse(score.refused_by_the_dsl({}))
        self.assertFalse(score.refused_by_the_dsl(None))

    def test_validity_is_section_zeros_and_the_flag_agrees(self):
        """An empty object from the pinned provider is valid, and its class is no
        rule; a failed call and another provider's answer are not valid. The
        asker's flag is §0's, so it agrees."""
        t = plan.DEFAULTS[0]
        base = {"ticket": t, "arm": "i", "prompt": f"i:{t}", "rep": 0,
                "served_by": plan.PROVIDER_NAME, "failure": None}
        rows = [{**base, "id": "empty", "payload": {}, "action": None, "valid": True},
                {**base, "id": "rule", "payload": dict(RULE), "action": RULE["action"],
                 "valid": True},
                {**base, "id": "failed", "payload": None, "action": None, "valid": False,
                 "failure": "RuntimeError: 429"},
                {**base, "id": "elsewhere", "payload": dict(RULE), "action": RULE["action"],
                 "valid": False, "served_by": "Baidu"}]
        got = {r["id"]: r for r in score.classed_rows({"pass1": {"rows": rows}}, self.tickets)}
        self.assertTrue(got["empty"]["valid"])
        self.assertEqual(got["empty"]["class"], "no_rule")
        self.assertIsNone(got["empty"]["codes"])
        self.assertTrue(got["rule"]["valid"])
        self.assertIsNotNone(got["rule"]["class"])
        for rid in ("failed", "elsewhere"):
            with self.subTest(rid):
                self.assertFalse(got[rid]["valid"])
                self.assertIsNone(got[rid]["class"])
        for r in got.values():
            with self.subTest(r["id"]):
                self.assertEqual(r["valid"], r["valid_as_recorded"])
        self.assertEqual(score.invalid_share(list(got.values()), ("i",), [t], ("pass1",)),
                         F(2, 4))


if __name__ == "__main__":
    unittest.main()
