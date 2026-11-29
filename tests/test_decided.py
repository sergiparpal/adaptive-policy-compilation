"""
`PLAN_DECIDED.md`'s package, pinned before the signature.

  * The constants and the lines are the drafted ones, and the four texts are
    §2.1's, byte for byte at two tickets: `v` and `r` are `PLAN_CAUSE.md`'s, `q`
    is `r` and the queue line, and `d` is `q` and the rule lines.
  * The frozen errors: 110 of them, one a ticket, each naming a queue that is
    not its ticket's, pinned by a digest.
  * The gate reads every signature line, and every writer of the package
    refuses while the plan is unsigned, before it builds, asks or writes.
  * The design: 110 tickets, 440 prompts, the passes, the rarest queue's
    session and the smoke run, rebuilt from their seeds.
  * The request is the loop's first call's with DeepInfra's pin, as the SDK
    double receives it.
  * Stage B keeps every attempt, the provider and the reasoning, never a label;
    its validity flag is §0's, so an empty object is valid; it resumes where it
    stopped, every kept answer with its own seconds, and an outage or a rate
    limit through every wait stops it unrecorded.
  * Stage C's statistics, errors, *thin* and no-value rules, on rows built by
    hand, and its verdict for a row with no value in a word the prose test
    reads.

**No answer of the model is read here, and none is scored before the
signature**: the only answers are the double's or written by hand. The checks
that read `PLAN_CAUSE.md`'s records read their digests and verdicts and print
nothing.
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

from authorship import protocol as aprotocol
from authorship import run as erun
from decided import ask, errors, gates, plan, population, prompts, sample, score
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
R_TEXT = (V_TEXT + "\n"
          "AVISO DE REVISION: este ticket no es un impasse. El motor lo decidio, y un\n"
          "revisor ha marcado esa decision como erronea.\n")
Q_2 = R_TEXT + "El motor lo envio a la cola T1_GENERAL.\n"
D_2 = (Q_2 + "Lo decidio esta regla de la base:\n"
       "  R0002: SI severity gte 1 ENTONCES T1_GENERAL\n")
D_338 = (R_TEXT + "El motor lo envio a la cola T1_GENERAL.\n"
         "Lo decidio esta regla de la base:\n"
         "  R0036: SI customer_tier in ['business', 'enterprise'] ENTONCES T1_GENERAL\n")


class DeepInfraShaped(OpenRouterShapedClient):
    """The double, served by the pinned provider, reasoning on every call."""
    PROVIDER = plan.PROVIDER_NAME
    REASONING = "H04 casa el ticket y es la primera; su region entera."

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


# ---------------------------------------------------------------------------
# The constants, the frozen errors and the texts
# ---------------------------------------------------------------------------

class TestTheConstantsAreTheDraftedOnes(unittest.TestCase):

    def test_the_lines_and_their_sides(self):
        self.assertEqual(plan.LINES, {"DE-a": F(1, 10), "DE-b": F(1, 2), "DE-c": F(-1, 10),
                                      "DE-d": F(-1, 10), "DE-e": F(1, 5), "DE-f": F(1, 10),
                                      "DE-g": F(1, 5)})
        self.assertEqual(plan.SIDES, {"DE-a": "within", "DE-b": ">=", "DE-c": ">=",
                                      "DE-d": ">=", "DE-e": ">=", "DE-f": ">=", "DE-g": ">="})
        self.assertEqual(plan.ROWS, ("DE-a", "DE-b", "DE-c", "DE-d", "DE-e", "DE-f", "DE-g"))

    def test_the_limits(self):
        self.assertEqual(plan.MAX_INVALID_SHARE, F(1, 20))
        self.assertEqual(plan.DE_A_MIN_TICKETS, 50)
        self.assertEqual(plan.DE_EF_MIN_R, 50)
        self.assertEqual(plan.MAX_CONSECUTIVE_FAILURES, 5)
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_sessions_and_the_seeds(self):
        self.assertEqual(plan.SESSIONS, ("smoke", "pass1", "pass2", "oncall"))
        self.assertEqual(plan.PASSES, ("pass1", "pass2"))
        self.assertEqual((plan.SMOKE_PER_ARM, plan.ONCALL_REPEATS), (2, 4))
        self.assertEqual((plan.EVENT_SEED, plan.ORDER_SEED), (139, 149))
        self.assertEqual(plan.ARMS, prompts.ARMS)
        self.assertEqual(plan.ARMS, ("v", "r", "q", "d"))

    def test_the_tickets_are_the_frozen_errors(self):
        self.assertEqual(len(plan.TICKETS), plan.N_TICKETS)
        self.assertEqual(plan.N_TICKETS, 110)
        self.assertEqual(list(plan.TICKETS), sorted(set(plan.TICKETS)))
        self.assertEqual(hashlib.sha256(json.dumps(list(plan.TICKETS)).encode())
                         .hexdigest()[:16], "ae58550d1b1105d8")
        self.assertTrue(set(plan.TICKETS) <= set(plan.HALVES_TICKETS))
        self.assertEqual(plan.ONCALL, (257, 710, 954, 982, 1432, 1783, 1951))
        self.assertTrue(set(plan.ONCALL) <= set(plan.TICKETS))
        self.assertEqual(plan.LOOP_GROUPS, ("reasoned_loop", "channel", "placement",
                                            "whole_v1c", "whole_v1d", "impasse"))
        self.assertEqual(plan.N_RUNS, 30)

    def test_the_request_is_the_loops_with_deepinfras_pin(self):
        self.assertEqual(plan.PROVIDER, {"order": ["deepinfra/fp8"], "allow_fallbacks": False})
        self.assertEqual(plan.PROVIDER_NAME, "DeepInfra")
        self.assertEqual(plan.MODEL, "deepseek/deepseek-v4-flash")
        self.assertEqual(plan.TEMPERATURE, 0)
        self.assertEqual(plan.settings(), {"reasoning": {"effort": "high"}, "max_tokens": 16000})
        self.assertEqual((plan.N, plan.SEED, plan.LEVEL), (2000, 17, 3))

    def test_the_paths_follow_out(self):
        with TempOut() as d:
            self.assertEqual(plan.ask_path("oncall"), d / "ask_oncall.json")
            self.assertEqual(plan.partial_path("pass1"), d / "ask_pass1.partial.jsonl")
            self.assertEqual(plan.sample_path(), d / "sample.json")
            self.assertEqual(plan.score_path(), d / "score.json")
        with self.assertRaises(ValueError):
            plan.ask_path("pass3")

    def test_validity_is_section_zeros(self):
        self.assertTrue(plan.valid(None, {}, plan.PROVIDER_NAME))
        self.assertTrue(plan.valid(None, dict(RULE), plan.PROVIDER_NAME))
        self.assertFalse(plan.valid("RuntimeError: 429", None, plan.PROVIDER_NAME))
        self.assertFalse(plan.valid(None, "{}", plan.PROVIDER_NAME))
        self.assertFalse(plan.valid(None, dict(RULE), "Baidu"))
        self.assertFalse(plan.valid(None, dict(RULE), None))


class TestTheFrozenErrors(unittest.TestCase):

    def test_one_a_ticket_and_their_digest(self):
        self.assertEqual(len(errors.ERRORS), 110)
        self.assertEqual(errors.digest(), "b782437ab12eb819")
        for t, e in errors.ERRORS.items():
            with self.subTest(t):
                group, run, rule, queue, conditions = e
                self.assertIn(group, plan.LOOP_GROUPS)
                self.assertRegex(rule, r"^R\d{4}$")
                self.assertTrue(conditions)
                self.assertEqual(prompts.rule_of(t).action, queue)

    def test_no_entry_carries_a_label_field(self):
        """An entry is five values, the last the rule's conditions: no field names
        the ticket's queue."""
        self.assertTrue(all(len(e) == 5 for e in errors.ERRORS.values()))
        self.assertTrue(gates.no_label_on_the_asker_path()["passes"])

    def test_they_come_back_from_the_records_and_name_no_tickets_queue(self):
        """`DE-g3`'s check, run here: the draw rebuilt from the 30 records. It
        prints nothing and reads no answer."""
        got = gates.the_errors(gates.loop_records())
        self.assertTrue(got["passes"], got)
        self.assertTrue(gates.the_tickets(gates.loop_records())["passes"])


class TestTheFourTexts(unittest.TestCase):

    def test_byte_for_byte_at_two_tickets(self):
        self.assertEqual([prompts.paragraph(a, 2) for a in prompts.ARMS],
                         [V_TEXT, R_TEXT, Q_2, D_2])
        self.assertEqual(prompts.paragraph("d", 338), D_338)
        self.assertEqual(prompts.QUEUE_LINE, "El motor lo envio a la cola {cola}.\n")
        self.assertEqual(prompts.RULE_LINES, "Lo decidio esta regla de la base:\n  {regla}\n")

    def test_v_and_r_are_causes(self):
        from cause import prompts as cprompts
        self.assertEqual(prompts.paragraph("v", 2), cprompts.PARAGRAPHS["v"])
        self.assertEqual(prompts.paragraph("r", 2), cprompts.PARAGRAPHS["r"])
        self.assertEqual(prompts.SYSTEM_PROMPT, cprompts.SYSTEM_PROMPT)

    def test_the_lines_check(self):
        self.assertTrue(gates.the_lines()["passes"])

    def test_every_arm_sends_the_loops_system_prompt_and_its_paragraph(self):
        case = population.build().asks["v:710"].case
        for arm in prompts.ARMS:
            with self.subTest(arm):
                self.assertEqual(prompts.system_prompt(arm), p.SYSTEM_PROMPT)
                self.assertTrue(prompts.user_message(arm, 710, case)
                                .startswith(prompts.paragraph(arm, 710) + "\nTICKET EN IMPASSE:\n"))
        self.assertEqual(prompts.ask("v", 710, case).messages(), p.messages_for(case))

    def test_a_repetition_asks_its_prompt(self):
        a = prompts.ask("d", 710, population.build().asks["d:710"].case, 3)
        self.assertEqual((a.id, a.prompt), ("d:710#3", "d:710"))
        with self.assertRaises(ValueError):
            prompts.ask_id("e", 1)
        with self.assertRaises(ValueError):
            prompts.paragraph("q", 5)            # no frozen error there


# ---------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------

class TestTheGateCountsEverySignature(unittest.TestCase):

    def test_blank_signed_and_a_blank_second_line(self):
        cases = (("**Signed by Sergi: ____ (date: ____)**\n", False),
                 ("**Signed by Sergi: Sergi Parpal (date: 2026-11-30)**\n", True),
                 ("**Signed by Sergi: Sergi Parpal (date: 2026-11-30)**\n"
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
        self.assertEqual(plan.gate_signature(REPO / "PLAN_DECIDED.md")["found"],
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
            for s in ("pass1", "pass2", "oncall"):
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
        self.assertEqual(len(base), 440)
        self.assertEqual(len(reps), 112)
        for arm in prompts.ARMS:
            with self.subTest(arm):
                self.assertEqual(len(self.design.prompts_of(arm)), 110)
        self.assertEqual({s: len(v) for s, v in self.design.sessions.items()},
                         {"smoke": 8, "pass1": 440, "pass2": 440, "oncall": 112})

    def test_the_sessions(self):
        self.assertTrue(gates.asks_and_sessions(self.design)["passes"])

    def test_the_orders_come_back_from_the_seed(self):
        self.assertEqual(population.sessions_for(plan.TICKETS), self.design.sessions)

    def test_the_texts_check(self):
        self.assertTrue(gates.one_paragraph_apart(self.design)["passes"])
        self.assertTrue(gates.builders()["passes"])
        self.assertTrue(gates.digests(self.design)["passes"])
        self.assertTrue(gates.v_is_the_loops(self.design)["passes"])

    def test_v_and_r_carry_causes_digests(self):
        """Read off `PLAN_CAUSE.md`'s records: digests only, nothing printed."""
        sample_rec, sessions = gates.cause_records()
        self.assertTrue(gates.v_and_r_are_causes(self.design, sample_rec, sessions)["passes"])

    def test_the_guard(self):
        self.assertTrue(gates.the_guard()["passes"])

    def test_the_askers_flag_is_section_zeros(self):
        self.assertTrue(gates.the_askers_flag(self.design)["passes"])


# ---------------------------------------------------------------------------
# The request, and Stage B
# ---------------------------------------------------------------------------

class TestTheRequest(unittest.TestCase):

    def test_what_the_sdk_receives(self):
        a = population.build().asks["d:710"]
        client = DeepInfraShaped(answers)
        with fake_sdk(openai=client):
            got = live().ask(a.messages())
        self.assertEqual(got.payload, RULE)
        sent = client.peticiones[0]
        self.assertEqual(sent["model"], plan.MODEL)
        self.assertEqual(sent["messages"], a.messages())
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
                self.assertFalse({"truth", "truth_rule", "correct", "class",
                                  "right_queue"} & set(r))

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
            self.assertFalse(ask.turn_check("oncall")[0])
            rec = json.loads(plan.ask_path("smoke").read_text())
            self.assertEqual(rec["texts"], prompts.texts())
            self.assertEqual(len(rec["errors"]), 110)
            self.assertEqual(rec["provider"], plan.PROVIDER)
            self.assertEqual(rec["texts_sha16"]["errors"], errors.digest())
            self.assertFalse(plan.partial_path("smoke").exists())
            with self.assertRaises(SystemExit):     # never over a paid record
                ask.main(["--session", "smoke"])


class TestTheSmokeCheck(unittest.TestCase):

    def record(self, **row) -> dict:
        base = {"arm": "v", "valid": True,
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
        right_queue: bool | None = None) -> dict:
    """An answer built by hand. Its class is given; it names the right queue
    unless its class is `wrong_queue`, or `right_queue` says otherwise."""
    ok = valid and cls is not None
    rq = (cls != "wrong_queue") if right_queue is None else right_queue
    return {"arm": arm, "ticket": ticket, "session": session, "valid": ok,
            "class": cls if ok else None, "prompt": f"{arm}:{ticket}", "rep": 0,
            "payload": dict(RULE) if ok else None, "codes": None, "names_a_queue": True,
            "right_queue": ok and rq, "to_the_rule": None}


def rows_for(shares: dict[str, list[str]], tickets, sessions=("pass1", "pass2")) -> list[dict]:
    """Each arm's classes at every ticket, in every session."""
    return [row(a, t, c, s) for a, cs in shares.items() for t, c in zip(tickets, cs)
            for s in sessions]


class TestStageC(unittest.TestCase):

    def setUp(self):
        self.T = list(plan.TICKETS)

    def classes(self, whole: int, wrong: int = 0, n: int = 110) -> list[str]:
        return (["whole"] * whole + ["wrong_queue"] * wrong
                + ["cut_by_one"] * (n - whole - wrong))

    def test_holds_reads_each_side(self):
        self.assertTrue(score.holds("DE-b", F(1, 2)))
        self.assertFalse(score.holds("DE-b", F(1, 2) - F(1, 1000)))
        self.assertTrue(score.holds("DE-c", F(-1, 10)))          # within a tenth: a tie holds
        self.assertFalse(score.holds("DE-c", F(-101, 1000)))
        self.assertTrue(score.holds("DE-a", F(1, 10)) and score.holds("DE-a", F(-1, 10)))
        self.assertFalse(score.holds("DE-a", F(11, 100)))

    def test_q_reads_the_queue_over_every_valid_answer(self):
        rows = rows_for({"v": self.classes(30, wrong=5), "r": self.classes(2, wrong=100)},
                        self.T)
        v = score.contrast_row("DE-b", rows)
        self.assertEqual(v["ratio"], "Q")
        self.assertEqual(v["value"]["fraction"], str(F(105, 110) - F(10, 110)))
        self.assertEqual(v["verdict"], score.HOLDS)
        self.assertEqual(v["denominators"], {"v": 220, "r": 220})

    def test_the_clustered_error_of_q(self):
        rows = rows_for({"q": self.classes(30, wrong=20), "v": self.classes(30, wrong=5)},
                        self.T)
        tal = score.tally_q(rows, ("q", "v"), self.T, plan.PASSES)
        value, se = score.contrast(score.COEFFS["DE-c"], tal)
        self.assertEqual(value, F(90, 110) - F(105, 110))
        qq, qv = F(90, 110), F(105, 110)
        right_q = [i >= 30 + 20 or i < 30 for i in range(110)]
        right_v = [i >= 30 + 5 or i < 30 for i in range(110)]
        u = [(2 * right_q[i] - float(qq) * 2) / 220 - (2 * right_v[i] - float(qv) * 2) / 220
             for i in range(110)]
        self.assertAlmostEqual(se, math.sqrt(110 / 109 * sum(x * x for x in u)), places=12)
        self.assertEqual(score.contrast_row("DE-c", rows)["verdict"], score.REFUTED)

    def test_de_c_holds_at_a_tenth_below(self):
        rows = rows_for({"q": self.classes(30, wrong=11), "v": self.classes(30, wrong=0)},
                        self.T)
        v = score.contrast_row("DE-c", rows)
        self.assertEqual(v["value"]["fraction"], str(F(-1, 10)))
        self.assertEqual(v["verdict"], score.HOLDS)

    def test_w_reads_the_region_among_right_queue_answers(self):
        rows = rows_for({"q": self.classes(80, wrong=10), "v": self.classes(30)}, self.T)
        v = score.contrast_row("DE-e", rows)
        self.assertEqual(v["ratio"], "W")
        self.assertEqual(v["value"]["fraction"], str(F(80, 100) - F(30, 110)))
        self.assertEqual(v["verdict"], score.HOLDS)

    def test_de_e_and_de_f_need_fifty_right_queue_answers(self):
        few = rows_for({"q": self.classes(10, wrong=86), "v": self.classes(30)}, self.T)
        self.assertEqual(score.contrast_row("DE-e", few)["verdict"], score.NO_VALUE)
        self.assertEqual(score.contrast_row("DE-e", few)["right_queue_answers"]["q"], 48)
        enough = rows_for({"q": self.classes(10, wrong=85), "v": self.classes(30)}, self.T)
        self.assertNotEqual(score.contrast_row("DE-e", enough)["verdict"], score.NO_VALUE)
        f_few = rows_for({"q": self.classes(60), "d": self.classes(10, wrong=86)}, self.T)
        self.assertEqual(score.contrast_row("DE-f", f_few)["verdict"], score.NO_VALUE)

    def test_de_f_reads_the_queue_notice_against_the_rule_notice(self):
        rows = rows_for({"q": self.classes(60), "d": self.classes(49)}, self.T)
        v = score.contrast_row("DE-f", rows)
        self.assertEqual(v["value"]["fraction"], str(F(11, 110)))
        self.assertEqual(v["verdict"], score.HOLDS)

    def test_a_pass_alone_on_the_other_side_makes_it_thin(self):
        rows = (rows_for({"q": self.classes(80), "v": self.classes(30)}, self.T, ("pass1",))
                + rows_for({"q": self.classes(40), "v": self.classes(30)}, self.T, ("pass2",)))
        v = score.contrast_row("DE-e", rows)
        self.assertEqual(v["verdict"], score.HOLDS)     # 60/220 pooled, over a fifth
        self.assertTrue(v["thin"])

    def test_too_many_invalid_answers_leave_no_value(self):
        rows = rows_for({"v": self.classes(30), "r": self.classes(2, wrong=100)}, self.T)
        for r in rows[:23]:                              # 23 of 440, over a twentieth
            r["valid"], r["class"], r["right_queue"] = False, None, False
        self.assertEqual(score.contrast_row("DE-b", rows)["verdict"], score.NO_VALUE)
        for r in rows[:22]:
            r["valid"], r["class"], r["right_queue"] = True, "whole", True
        self.assertNotEqual(score.contrast_row("DE-b", rows)["verdict"], score.NO_VALUE)

    def test_de_g_reads_a_over_every_answer_at_the_seven_and_leaves_one_out(self):
        seven = list(plan.ONCALL)
        sessions = ("pass1", "pass2", "oncall")
        rows = rows_for({"d": ["whole"] * 5 + ["wrong_queue"] * 2,
                         "v": ["whole"] + ["cut_by_one"] * 6}, seven, sessions)
        v = score.contrast_row("DE-g", rows)
        self.assertEqual(v["ratio"], "A")
        self.assertEqual(v["value"]["fraction"], str(F(5, 7) - F(1, 7)))
        self.assertEqual(v["verdict"], score.HOLDS)
        self.assertEqual(set(v["leaving_one_ticket_out"]), {str(t) for t in seven})
        wrong = rows_for({"d": ["wrong_queue"] * 7, "v": ["cut_by_one"] * 7}, seven, sessions)
        self.assertEqual(score.contrast_row("DE-g", wrong)["verdict"], score.REFUTED)

    def test_de_a_reads_ticket_by_ticket_and_needs_fifty(self):
        comparator = {str(t): {"answers": 2, "right_queue": 2, "whole": 1} for t in self.T[:60]}
        rows = rows_for({"v": ["whole"] * 110}, self.T)
        v = score.de_a(rows, comparator)
        self.assertEqual(v["verdict"], score.REFUTED)    # 1 − 1/2 at every ticket
        self.assertEqual(v["value"]["fraction"], "1/2")
        self.assertEqual(v["tickets"], 60)
        few = {k: comparator[k] for k in list(comparator)[:49]}
        self.assertEqual(score.de_a(rows, few)["verdict"], score.NO_VALUE)
        level = rows_for({"v": ["whole", "cut_by_one"] * 55}, self.T)
        half = {str(t): {"answers": 2, "right_queue": 2, "whole": 2 if i % 2 == 0 else 0}
                for i, t in enumerate(self.T[:60])}
        self.assertEqual(score.de_a(level, half)["verdict"], score.HOLDS)

    def test_a_row_with_no_value_reads_as_none_in_the_prose_test(self):
        """`PLAN_CAUSE.md`'s lesson: the scorer's word for no value is one
        `tests/test_prose_tables.py` reads."""
        from tests import test_prose_tables as prose
        few = rows_for({"q": self.classes(10, wrong=86), "v": self.classes(30)}, self.T)
        got = score.contrast_row("DE-e", few)
        self.assertEqual(got["verdict"], "unadjudicable")
        self.assertEqual(prose.verdict(got), prose.NONE)
        held = score.contrast_row("DE-b", rows_for({"v": self.classes(30),
                                                    "r": self.classes(2, wrong=100)}, self.T))
        self.assertEqual(prose.verdict(held), prose.HOLDS)

    def test_the_scorer_end_to_end_on_a_hand_written_rule(self):
        """Every session's every ask answered with one rule written by hand, and
        a Stage A record whose references are invented: the scorer runs through,
        and every row and the reported block come out with a verdict or a
        reason."""
        design = population.build()
        records = {}
        for s in score.WITH_ONCALL:
            rows = []
            for k, aid in enumerate(design.sessions[s]):
                a = design.asks[aid]
                rows.append({"session": s, "position": k, "id": aid, "prompt": a.prompt,
                             "arm": a.arm, "ticket": a.ticket, "rep": a.rep,
                             "valid": True, "names_a_queue": True, "payload": dict(RULE),
                             "served_by": plan.PROVIDER_NAME,
                             "reasoning": "entre H04 y H07, la primera",
                             "call_attempts": [{"provider": plan.PROVIDER_NAME,
                                                "finish_reason": "stop", "error": None,
                                                "prompt_tokens": 1800, "completion_tokens": 5000,
                                                "reasoning_tokens": 4800}],
                             "retries": [], "seconds": 90.0, "failure": None})
            records[s] = {"rows": rows}
        invented = {str(t): [{"session": "pass1", "valid": True, "class": "whole",
                              "right_queue": True}] for t in plan.TICKETS}
        sample_rec = {
            "references": {"de_a_comparator": {str(t): {"answers": 2, "right_queue": 2,
                                                        "whole": 1} for t in plan.TICKETS},
                           "cause": {"v": invented, "r": invented}, "halves_v": invented},
            "tickets": {str(t): {"governing": "H00", "queue": "T2_TECHNICAL",
                                 "error": {"queue": prompts.queue_of(t)},
                                 "provider": "DeepInfra", "relation": "crosses",
                                 "held_a_right_rule": bool(i % 2)}
                        for i, t in enumerate(plan.TICKETS)}}
        got = score.score(records, sample_rec)
        self.assertEqual(set(got["verdicts"]), set(plan.ROWS))
        for rid, v in got["verdicts"].items():
            with self.subTest(rid):
                self.assertIn(v["verdict"], (score.HOLDS, score.REFUTED, score.NO_VALUE))
        self.assertEqual(set(got["DE-h"]["calls"]), set(score.WITH_ONCALL))
        self.assertEqual(set(got["DE-h"]["ratios"]), set(prompts.ARMS))
        json.dumps(got, default=str)

    def test_validity_is_section_zeros_and_the_flag_agrees(self):
        """An empty object from the pinned provider is valid, and its class is no
        rule; a failed call and another provider's answer are not valid. The
        asker's flag is §0's, so it agrees."""
        t = plan.TICKETS[0]
        base = {"ticket": t, "arm": "v", "prompt": f"v:{t}", "rep": 0,
                "served_by": plan.PROVIDER_NAME, "failure": None}
        rows = [{**base, "id": "empty", "payload": {}, "action": None, "valid": True},
                {**base, "id": "rule", "payload": dict(RULE), "action": RULE["action"],
                 "valid": True},
                {**base, "id": "failed", "payload": None, "action": None, "valid": False,
                 "failure": "RuntimeError: 429"},
                {**base, "id": "elsewhere", "payload": dict(RULE), "action": RULE["action"],
                 "valid": False, "served_by": "Baidu"}]
        tickets = {str(t): {"queue": "T2_TECHNICAL"}}
        got = {r["id"]: r for r in score.classed_rows({"pass1": {"rows": rows}}, tickets)}
        self.assertTrue(got["empty"]["valid"])
        self.assertEqual(got["empty"]["class"], "no_rule")
        self.assertFalse(got["empty"]["right_queue"])
        self.assertIsNone(got["empty"]["codes"])
        self.assertTrue(got["rule"]["valid"])
        self.assertTrue(got["rule"]["right_queue"])
        self.assertIsNotNone(got["rule"]["to_the_rule"])
        for rid in ("failed", "elsewhere"):
            with self.subTest(rid):
                self.assertFalse(got[rid]["valid"])
                self.assertIsNone(got[rid]["class"])
                self.assertFalse(got[rid]["right_queue"])
        for r in got.values():
            with self.subTest(r["id"]):
                self.assertEqual(r["valid"], r["valid_as_recorded"])
        self.assertEqual(score.invalid_share(list(got.values()), ("v",), [t], ("pass1",)),
                         F(2, 4))

    def test_wrong_queue_and_no_rule_leave_w_and_count_against_a(self):
        rows = [row("v", 1, "whole"), row("v", 2, "wrong_queue"), row("v", 3, "no_rule"),
                row("v", 4, "other")]
        tal = score.tally(rows, ("v",), [1, 2, 3, 4], ("pass1",))
        self.assertEqual(score.share(tal["v"]), F(1, 2))
        a = score.tally_a(rows, ("v",), [1, 2, 3, 4], ("pass1",))
        self.assertEqual(score.share(a["v"]), F(1, 4))


if __name__ == "__main__":
    unittest.main()
