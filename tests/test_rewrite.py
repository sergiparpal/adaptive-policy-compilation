"""
PLAN_REWRITE.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §10, §7's digests and the tables of §0 and §1, by value or as
    the plan prints them, so that moving one after a figure exists is visible in a
    diff; and that what closed plans define is imported from them.
  * The gate: it counts every signature line, and the three writers exit on an
    unsigned plan before they build anything. **No test pins whether the plan is
    signed.**
  * What a run hears and logs, on lists of a few rules: a ticket noticed twice, and
    one whose own row decides it.
  * The texts against §13, read from the plan, and that a word changed in either is
    caught.
  * An answer read rule by rule: what is left out and why, the rows on top, the pick
    and its ties, the tree on queues it can learn.
  * The paid path with a stand-in for the model and a folder of its own: the order of
    a pass, what is asked again, a session stopped by an outage that resumes, the
    ceiling, one ask at a time after a refusal for the rate, the smoke check, the
    order in which the command refuses, and a console that shows no queue.
  * The scorer whole on a spent list, from records that hold an empty object, a rule
    the DSL refuses, an operator that is a list and a cut answer; the verdicts at
    their edges, a row with no value, and the rows as `tests/test_prose_tables.py`
    reads them.

**No test here calls a model, fits a tree on one of the twelve lists, or pins a
figure of a row.**
"""

from __future__ import annotations

import ast
import contextlib
import io
import json
import re
import tempfile
import threading
import unittest
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock

from authorship import run as erun
from corrections import ask as cr_ask
from drift import plan as DP
from edit import editor
from edit import material as M
from edit import runs as ER
from edit.lists import Rule
from grown import material as GM
from grown import plan as GP
from grown import score as GS
from harness.domain import ACTIONS
from model_drift import plan as MD
from model_edit import texts as T
from reasoned_loop import protocol as rl_protocol
from rewrite import ask, gates, lists, material, plan, sample, score, texts
from tests import test_prose_tables as PT
from tests.test_edit import rule, ticket

REPO = Path(__file__).resolve().parent.parent
T1, T2, T3, BIL, SEC, AM, ONC, SELF = ACTIONS
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SIGNED = {"passes": True, "found": 1, "unsigned": 0}
SPENT = "corrections/n_r2"         # a base the rehearsal had: none of the twelve
API, BILLING = ticket(product="api"), ticket(product="billing")
BIG = ticket(product="billing", customer_tier="enterprise")


def heard(*pairs, reports=True):
    """A channel of tickets with what the reviewer says of each."""
    return editor.Channel(tuple(t for t, _ in pairs), tuple(q for _, q in pairs),
                          (reports,) * len(pairs))


def raw(queue, **given):
    """A rule as an answer writes it."""
    return T.as_json(rule(queue, **given), texts.NAMES)


def tiny(arm, who, draw):
    """A run on a list of a few rules, in the place of the plan's."""
    start = (rule(BIL, product="billing"), rule(T1, severity=draw), rule(T1))
    ch = heard((API, T3), (BILLING, BIL), (BIG, AM), (API, T3))
    return material.Run(arm, who, draw, material.SERVES[arm](start, ch))


def tinies(session="pass1"):
    return {k: tiny(*k) for k in material.keys(session)}


class InAFolder(unittest.TestCase):

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = out = Path(tmp.name)
        for name, value in (("OUT", out), ("SAMPLE_PATH", out / "sample.json"),
                            ("SCORE_PATH", out / "score.json")):
            self.patch(mock.patch.object(plan, name, value))

    def patch(self, patcher):
        self.addCleanup(patcher.stop)
        return patcher.start()


# ---------------------------------------------------------------------------
# The constants and the gate
# ---------------------------------------------------------------------------

class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual((plan.PLAN, plan.OUT), (Path("PLAN_REWRITE.md"), Path("results_rewrite")))
        self.assertEqual(plan.SAMPLE_PATH, Path("results_rewrite/sample.json"))
        self.assertEqual(plan.SCORE_PATH, Path("results_rewrite/score.json"))
        self.assertEqual(plan.session_path("pass2"), Path("results_rewrite/pass2.json"))
        self.assertEqual(plan.partial_path("smoke").name, "smoke.partial.jsonl")
        self.assertEqual(plan.MIN_SIGNATURES, 1)
        for f in (plan.session_path, plan.partial_path, material.keys):
            with self.assertRaises(ValueError):
                f("pass4")

    def test_what_closed_plans_define_is_theirs(self):
        self.assertIs(plan.LISTS, GP.LISTS)
        for name in ("MODEL", "PROVIDER", "PROVIDER_NAME", "RATE_LIMITED"):
            self.assertIs(getattr(plan, name), getattr(MD, name), name)
        for name in ("AT_DECIDED", "AT_UNDECIDED", "N"):
            self.assertIs(getattr(plan, name), getattr(DP, name), name)

    def test_the_arms_the_rows_and_their_line(self):
        self.assertEqual((plan.FREE_ARMS, plan.WRITTEN), (("checked", "tree"), ("again", "after")))
        self.assertEqual(plan.ROWS, {
            "RW-a": ("checked", "again"), "RW-b": ("tree", "checked"),
            "RW-c": ("after", "checked"), "RW-d": ("tree", "after"),
            "RW-e": ("checked", "tree")})
        self.assertEqual((plan.LINE, len(plan.LISTS), plan.MAY_KEEP), (10, 12, 2))
        self.assertEqual(plan.CHOSEN_ON_A_REHEARSAL, ("RW-b", "RW-e"))
        self.assertEqual(set(score.CLAIMS), set(plan.ROWS))
        self.assertEqual((plan.AT_DECIDED, plan.AT_UNDECIDED, plan.N), (3, 1, 2000))

    def test_the_sessions_and_the_request(self):
        self.assertEqual((plan.ASKS, plan.REASKS, plan.AT_A_TIME), (3, 2, 6))
        self.assertEqual(plan.SESSIONS, ("smoke", "pass1", "pass2", "pass3"))
        self.assertEqual(plan.PASSES, plan.SESSIONS[1:])
        self.assertEqual(plan.SMOKE, (("corrections/n_r1", 2), ("manual/L3_r1", 2)))
        self.assertFalse({w for w, _ in plan.SMOKE} & set(plan.LISTS))
        self.assertEqual(plan.ORDER_SEED.format(1), "PLAN_REWRITE/order/1")
        self.assertEqual((plan.MAX_TOKENS, plan.STOP_AT, plan.MAX_CONSECUTIVE_FAILURES),
                         (64000, 4, 5))
        self.assertEqual((plan.PRICE_READ, plan.PRICE_WRITTEN), (F(9, 100), F(22, 100)))
        self.assertEqual((plan.MODEL, plan.PROVIDER_NAME),
                         ("deepseek/deepseek-v4-flash", "DeepInfra"))
        self.assertEqual(plan.settings(), {"reasoning": {"effort": "high"}, "max_tokens": 64000})

    def test_what_the_plan_prints(self):
        """§0's line, §7's digests and the tables of §0 and §1, in the plan's text."""
        text = plan.PLAN.read_text()
        for row in plan.ROWS:
            (found,) = re.findall(rf"^\| \*\*{row}\*\* \|.*$", text, re.M)
            self.assertIn("10 of 12", found)
        for name, digest in plan.DIGESTS.items():
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertEqual(text.count(digest), 1, name)
        flat = re.sub(r"[`*]", "", text)
        for table in (plan.COUNTS, plan.CLOSED, plan.REHEARSED):
            for key, printed in table.items():
                self.assertIn(printed, flat, key)
        self.assertEqual(tuple(plan.COUNTS), plan.LISTS)
        self.assertEqual(len(set(plan.SPENT)), 27)
        self.assertFalse(set(plan.SPENT) & set(plan.LISTS))


class TestTheGateCountsEverySignature(unittest.TestCase):

    def gate(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            if text is not None:
                p.write_text(text)
            return plan.gate_signature(p)["passes"]

    def test_its_verdicts(self):
        blank = "**Signed by Sergi: ________________ (date: __________)**\n"
        signed = "**Signed by Sergi: Sergi Parpal (date: 2026-12-31)**\n"
        for text, passes in ((None, False), ("no line at all\n", False), (blank, False),
                             (signed, True), (signed + blank, False)):
            self.assertEqual(self.gate(text), passes, text)

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature()["found"], 1)

    def test_every_writer_refuses_before_it_builds_anything(self):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             mock.patch.object(gates, "run_all", side_effect=AssertionError("built")), \
             mock.patch.object(ask, "key_check", side_effect=AssertionError("asked")):
            for main, argv in ((sample.main, []), (score.main, []),
                               (score.main, ["--closed-early"]),
                               (ask.main, ["--session", "smoke"]),
                               (ask.main, ["--session", "pass1", "--overwrite-record"])):
                with self.subTest(argv), self.assertRaises(SystemExit) as cm:
                    main(argv)
                self.assertIn("is unsigned", str(cm.exception.code))


# ---------------------------------------------------------------------------
# The material and the texts
# ---------------------------------------------------------------------------

class TestWhatARunHears(unittest.TestCase):

    START = (rule(T2, severity=1), rule(T1))

    def test_a_ticket_noticed_again_counts_once(self):
        h = material.untouched(self.START, heard((API, T3), (BILLING, T1), (API, T3)))
        self.assertEqual((h.rules, h.told), (self.START, ((API, T3),)))
        self.assertEqual(h.served, (T1, T1, T1))
        self.assertEqual(h.log.by_rule(M.points().decide(h.rules)), [0, 1])
        good = (rule(T3, product="api"), rule(T1))
        self.assertEqual(lists.by_the_log(h.log, good), 1 + 3)
        self.assertEqual(lists.by_the_log(h.log, self.START), 1)

    def test_a_ticket_left_undecided_weighs_one(self):
        start = (rule(T2, severity=1),)
        h = material.untouched(start, heard((API, T3), (BILLING, T1), reports=False))
        self.assertEqual(h.told, ((API, T3), (BILLING, T1)))   # noticed, whatever the draw
        self.assertEqual(lists.by_the_log(h.log, (rule(T3, product="api"),)), 1)
        self.assertEqual(h.served, (None, None))

    def test_what_is_not_reported_leaves_a_silent_entry(self):
        h = material.untouched(self.START, heard((API, T3), reports=False))
        self.assertEqual((h.told, lists.by_the_log(h.log, self.START)), ((), 1))

    def test_the_repair_puts_each_ticket_right(self):
        ch = heard((API, T3), (API, T3), (BILLING, T1))
        h = material.repaired(self.START, ch)
        self.assertEqual(h.told, ((API, T3),))
        self.assertEqual(h.served, (T1, T3, T1))
        self.assertEqual(lists.with_rows(h.rules, h.told), (h.rules, 0))

    def test_an_arrival_its_own_row_decides_is_not_in_the_log(self):
        row = Rule(API, T3)
        h = material.repaired((row, *self.START), heard((API, T3), (BILLING, T1)))
        self.assertEqual(h.log.by_rule(M.points().decide(h.rules)), [0, 0, 1])
        h = material.untouched((row, *self.START), heard((API, T3), (BILLING, T1)))
        self.assertEqual(h.log.by_rule(M.points().decide(h.rules)), [1, 0, 1])

    def test_the_arms_and_the_runs(self):
        self.assertEqual(material.SERVES,
                         {"again": material.untouched, "after": material.repaired})
        self.assertEqual(tuple(material.SERVES), plan.WRITTEN)
        self.assertEqual(len(material.places()), 24)
        for who, k in material.places():
            self.assertIn(k, GM.draws_of(who))                 # never its loop's draws
        keys = material.keys("pass1")
        self.assertEqual((len(keys), len(set(keys)), keys), (48, 48, material.keys("pass3")))
        self.assertEqual(material.keys("smoke"), [
            ("again", "corrections/n_r1", 2), ("again", "manual/L3_r1", 2),
            ("after", "corrections/n_r1", 2), ("after", "manual/L3_r1", 2)])


class TestTheTexts(unittest.TestCase):

    def test_they_are_section_13s(self):
        self.assertEqual(gates.gate_texts(), [])

    def test_a_word_changed_is_caught(self):
        for where, name, value in (
                (texts, "SYSTEM", texts.SYSTEM.replace("ENTERA", "entera")),
                (texts, "DISPUTED", texts.DISPUTED.replace("mal", "bien")),
                (texts, "SETTLED", texts.SETTLED + "."), (texts, "CLOSE", "Escribe la base."),
                (T, "LISTED", T.LISTED + "\n")):
            with self.subTest(name), mock.patch.object(where, name, value):
                self.assertTrue(gates.gate_texts())

    def test_a_block_missing_from_the_plan_is_caught(self):
        with mock.patch.object(gates, "blocks", return_value=["one"]):
            self.assertEqual(gates.gate_texts(), ["§13 holds 1 blocks, not 3"])

    def test_the_policy_is_not_in_the_prompt_and_a_rule_of_it_would_be_caught(self):
        self.assertEqual(gates.gate_prompt(), [])
        said, pol = texts.system(), M.hidden()
        for extra in (T.written(pol.rules[0], texts.NAMES), pol.names[0]):
            with mock.patch.object(texts, "system", return_value=f"{said}\n{extra}"):
                self.assertEqual(len(gates.gate_prompt()), 1, extra)

    def test_the_lines_of_a_message(self):
        h = material.untouched((rule(BIL, product="billing"), rule(T1)),
                               heard((API, T3), (BILLING, BIL)))
        pts = M.points()
        d = pts.decide(h.rules)
        say = lambda told: texts.message(h.rules, d, pts.mask, told, [1, 0]).split("\n")
        said = say(h.told)
        self.assertEqual(said[0], T.LISTED)
        self.assertRegex(said[1], r"^  R01: .* ENTONCES BILLING_SPECIALIST \[1\]$")
        self.assertEqual(said[3:5], ["", texts.DISPUTED])
        self.assertRegex(said[5], r"^  \{.*\} .*T1_GENERAL.*Debe ir a T3_ENGINEERING\.$")
        self.assertEqual(said[6:], ["", texts.CLOSE])
        both = say([*h.told, (BILLING, BIL)])
        self.assertEqual([both.index(x) for x in (texts.DISPUTED, texts.SETTLED)], [4, 7])
        self.assertEqual([x for x in say([(BILLING, BIL)]) if x.isupper() or "AVISOS" in x],
                         [texts.SETTLED])
        self.assertEqual(say([])[3:], ["", texts.CLOSE])

    def test_the_layout_of_each_arm(self):
        for arm in plan.WRITTEN:
            r = tiny(arm, "x", 2)
            problems, n, _ = gates.gate_lists({("k",): r})
            self.assertEqual(problems, [], arm)
            self.assertEqual(n, len(r.heard.rules))
            other = r._replace(arm="after" if arm == "again" else "again")
            self.assertEqual(len(gates.gate_lists({("k",): other})[0]), 1)

    def test_the_request_is_the_loops_with_this_budget(self):
        self.assertEqual(gates.gate_request(), [])
        with mock.patch.object(plan, "MAX_TOKENS", 32000):
            self.assertTrue(gates.gate_request())


# ---------------------------------------------------------------------------
# An answer, its rows, the pick and the tree
# ---------------------------------------------------------------------------

BAD_OP = {"conditions": [{"attr": "product", "op": "entre", "value": 3}], "action": T1}
LIST_OP = {"conditions": [{"attr": "product", "op": ["eq"], "value": "api"}], "action": T1}
NOWHERE = {"conditions": [{"attr": "severity", "op": "lte", "value": 1},
                          {"attr": "severity", "op": "gte", "value": 3}], "action": T1}


class TestAnAnswer(unittest.TestCase):

    def test_it_is_read_rule_by_rule(self):
        got = lists.read({"rules": [raw(BIL, product="billing"), BAD_OP, LIST_OP, "R01", None,
                                    {"conditions": [], "action": T1}, NOWHERE,
                                    {**raw(T1, severity=4), "action": "NADIE"}, raw(T1)]})
        self.assertIsNone(got.why)
        self.assertEqual(got.rules, (rule(BIL, product="billing"), rule(T1)))
        self.assertEqual([i for i, _ in got.refused], [1, 2, 3, 4, 5, 6, 7])
        self.assertTrue(all(why for _, why in got.refused))

    def test_of_no_use(self):
        for what, (payload, _) in gates.NO_USE.items():
            if what != "a cut answer":
                self.assertTrue(lists.read(payload).why, what)
        for payload in (None, [], "x", {"rules": {}}, {"rules": [NOWHERE]}):
            got = lists.read(payload)
            self.assertTrue(got.why)
            self.assertEqual(got.rules, ())

    def test_the_rows_go_on_top_where_the_answer_errs(self):
        rules = (rule(BIL, product="billing"), rule(T1))
        self.assertEqual(lists.with_rows(rules, ((API, T3), (BILLING, BIL), (BIG, AM))),
                         ((Rule(API, T3), Rule(BIG, AM), *rules), 2))
        self.assertEqual(lists.with_rows(rules, ()), (rules, 0))
        self.assertEqual(lists.with_rows(rules[:1], ((API, T3),))[1], 1)       # one undecided

    def test_the_pick_takes_the_first_of_equals(self):
        for scores, want in (((3, 5, 5), 1), ((5, 3, 5), 0), ((1,), 0), ((-2, -1), 1)):
            self.assertEqual(lists.picked(scores), want)

    def test_the_tree_learns_what_a_list_decides_and_is_a_list(self):
        rules = (rule(SEC, has_security_keyword=True), rule(BIL, product="billing"), rule(T1))
        got = lists.tree(lists.decisions(M.points().decide(rules)))
        self.assertEqual(M.points().decide(got).by_queue, M.points().decide(rules).by_queue)
        self.assertTrue(gates.engine_agrees(got))
        got, rows = lists.tree_of(rules, ((API, T3), (BILLING, BIL)))
        self.assertEqual((got[0], rows), (Rule(API, T3), 1))

    def test_the_tree_leaves_out_what_the_list_does_not_decide(self):
        rules = (rule(SEC, has_security_keyword=True),)
        queues = lists.decisions(M.points().decide(rules))
        self.assertIn(None, queues)
        self.assertEqual({r.queue for r in lists.tree(queues)}, {SEC})


# ---------------------------------------------------------------------------
# The paid path, with a stand-in for the model
# ---------------------------------------------------------------------------

GOOD = {"rules": [raw(BIL, product="billing"), raw(T1)]}
LIMITED = {"provider": None, "finish_reason": None, "prompt_tokens": None,
           "completion_tokens": None, "reasoning_tokens": 0, "error": plan.RATE_LIMITED}


class Model:
    """In the model's place, whatever the worker. `says` maps the place of an ask, in
    the order they come in, to what it answers instead of `GOOD`."""

    def __init__(self, says=None, outage_at=None, fail_at=(), limited_at=(), **attempt):
        self.lock, self.n, self.seen = threading.Lock(), 0, []
        self.says, self.outage_at = says or {}, outage_at
        self.fail_at, self.limited_at, self.attempt = set(fail_at), set(limited_at), attempt

    def make(self, sleep):
        return self

    def ask(self, messages):
        with self.lock:
            self.n += 1
            n = self.n
            self.seen.append(erun.digest(messages))
        attempt = {"generation_id": f"gen-{n}", "provider": "DeepInfra", "model": plan.MODEL,
                   "finish_reason": "stop", "prompt_tokens": 1000, "completion_tokens": 200,
                   "reasoning_tokens": 150, "error": None, **self.attempt}
        if n == self.outage_at:
            raise ask.Outage("the network")
        if n in self.fail_at:
            raise rl_protocol.e.ProposalFailed(f"sin objeto JSON: '{SEC}'", "stop", 3, [attempt])
        payload = self.says.get(n, GOOD)
        attempts = [LIMITED] * (n in self.limited_at) + [attempt]
        return rl_protocol.Answer(None, payload, json.dumps(payload), attempt["finish_reason"], 1,
                                  attempts, keys=list(payload), reasoning="...", retries=[],
                                  served_by="DeepInfra")


class TestTheDesign(unittest.TestCase):

    def test_a_pass_asks_every_run_once_in_its_own_order(self):
        runs = tinies()
        orders = {s: [a.key for a in ask.design(s, runs)] for s in plan.PASSES}
        for s, got in orders.items():
            self.assertEqual(sorted(got), sorted(material.keys(s)), s)
            self.assertEqual(got, ask.in_order(s))
        self.assertEqual(len({tuple(x) for x in orders.values()}), 3)
        self.assertTrue(all({k[0] for k in x[:12]} == set(plan.WRITTEN) for x in orders.values()))

    def test_the_smoke_run_is_four_asks_as_they_stand(self):
        got = ask.design("smoke", tinies("smoke"))
        self.assertEqual([a.id for a in got], [
            "smoke:again:corrections/n_r1:r2", "smoke:again:manual/L3_r1:r2",
            "smoke:after:corrections/n_r1:r2", "smoke:after:manual/L3_r1:r2"])
        self.assertEqual(ask.most_reasks("smoke"), 0)
        self.assertEqual(ask.most_reasks("pass1"), 2)

    def test_an_ask_carries_the_runs_messages(self):
        runs = tinies("smoke")
        a = ask.design("smoke", runs)[0]
        self.assertEqual(a.turns(), material.messages(runs[a.key]))
        self.assertEqual(a.turns()[0], {"role": "system", "content": texts.system()})
        self.assertEqual(a.digest(), sample.digests(runs, "smoke")[sample.name_of(a.key)])
        self.assertEqual((a.again(1).id, a.again(1).digest()), (f"{a.id}:re1", a.digest()))

    def test_what_makes_an_answer_of_no_use(self):
        ok = (None, GOOD, "stop", "DeepInfra")
        self.assertIsNone(ask.validity(*ok))
        for at, value, says in ((0, "sin objeto JSON", "failed"), (1, {}, "lista"),
                                (2, "length", "length"), (2, None, "ended"),
                                (3, "Baidu", "Baidu"), (3, None, "None")):
            other = list(ok)
            other[at] = value
            self.assertIn(says, ask.validity(*other), other)


class TestASession(InAFolder):

    def setUp(self):
        super().setUp()
        plan.SAMPLE_PATH.write_text("{}")

    def run_it(self, model, session="pass1", n=6, workers=1):
        """The session's first `n` asks, and what the console says."""
        asks = ask.design(session, tinies(session))[:n]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            got = ask.run_session(asks, model.make, plan.partial_path(session),
                                  ask.header(session, workers), sleep=lambda s: None)
        return *got, out.getvalue()

    def test_what_is_of_no_use_is_asked_again_twice_at_most(self):
        model = Model(says={2: {}, 5: {}, 7: {}, 8: {"rules": [BAD_OP]}, 9: {}})
        asks, rows, resumed, _ = self.run_it(model)
        self.assertEqual((model.n, len(asks), len(rows), resumed), (10, 10, 10, False))
        self.assertEqual([r["reask"] for r in rows], [0] * 6 + [1] * 2 + [2] * 2)
        self.assertEqual([r["valid"] for r in rows],
                         [True, False, True, True, False, True, False, False, False, True])
        self.assertEqual(rows[1]["id"] + ":re1", rows[6]["id"])
        self.assertEqual({rows[i]["digest"] for i in (1, 6, 8)}, {rows[1]["digest"]})
        self.assertEqual(rows[0]["payload"], GOOD)

    def test_the_smoke_run_asks_nothing_again(self):
        model = Model(says={1: {}})
        self.assertEqual(len(self.run_it(model, "smoke")[1]), 4)

    def test_several_at_a_time_give_the_same_rows(self):
        _, one, *_ = self.run_it(Model())
        plan.partial_path("pass1").unlink()
        _, six, *_ = self.run_it(Model(), workers=6)
        keep = lambda rows: [(r["id"], r["position"], r["digest"], r["payload"]) for r in rows]
        self.assertEqual(keep(one), keep(six))

    def test_an_outage_keeps_what_came_before_and_the_session_resumes(self):
        with self.assertRaises(ask.Outage):
            self.run_it(Model(says={2: {}}, outage_at=4))
        self.assertEqual(len(ask.kept_rows(plan.partial_path("pass1"))), 3)
        model = Model()
        asks, rows, resumed, _ = self.run_it(model)
        self.assertEqual((resumed, model.n, len(rows)), (True, 4, 7))   # three left, one again
        self.assertEqual(sum(r["valid"] for r in rows), 6)

    def test_a_partial_file_of_another_protocol_is_refused(self):
        self.run_it(Model())
        with self.assertRaises(SystemExit) as cm:
            self.run_it(Model(), workers=6)
        self.assertIn("another protocol", str(cm.exception.code))

    def test_a_failed_ask_is_kept_and_asked_again(self):
        _, rows, *_ = self.run_it(Model(fail_at={3}))
        self.assertEqual((rows[2]["valid"], rows[2]["payload"], rows[2]["attempts"]),
                         (False, None, 1))
        self.assertIn("the call failed", rows[2]["why_invalid"])
        self.assertTrue(rows[6]["valid"])

    def test_five_failures_in_a_row_stop_it_and_the_message_quotes_no_answer(self):
        with self.assertRaises(ask.Outage) as cm:
            self.run_it(Model(fail_at=range(1, 9)))
        self.assertIn(SEC, str(cm.exception))
        self.assertNotIn(SEC, ask.why_stopped(cm.exception))
        self.assertIn("5 asks in a row failed", ask.why_stopped(cm.exception))
        self.assertEqual(ask.kept_rows(plan.partial_path("pass1")), [])

    def test_no_ask_starts_once_the_money_is_spent(self):
        model = Model(prompt_tokens=0, completion_tokens=10_000_000)            # $2.20 each
        with self.assertRaises(ask.Ceiling) as cm:
            self.run_it(model)
        self.assertEqual((model.n, len(ask.kept_rows(plan.partial_path("pass1")))), (2, 2))
        self.assertIn("$4.4000", ask.why_stopped(cm.exception))

    def test_the_spend_counts_records_and_partial_files(self):
        attempt = {"prompt_tokens": 1_000_000, "completion_tokens": 100_000}
        row = json.dumps({"call_attempts": [attempt, LIMITED]})
        plan.session_path("smoke").write_text(f'{{"rows": [{row}]}}')
        plan.partial_path("pass1").write_text(f'{{"header": 1}}\n{row}\n{{"call_att')
        self.assertEqual(ask.spent(), 2 * (F(9, 100) + F(22, 1000)))

    def test_the_console_shows_no_queue_and_no_reason(self):
        *_, said = self.run_it(Model(says={2: {}, 3: {"rules": [BAD_OP]}}, fail_at={4}))
        self.assertEqual(len(said.splitlines()), 8)    # a call that fails leaves no line
        for line in said.splitlines():
            self.assertRegex(line, r"^ +\d/\d asks: \d attempts, \d+ tokens, \d+ s$")

    def test_a_refusal_for_the_rate_in_the_smoke_run_slows_the_passes(self):
        self.assertEqual(ask.workers_for("smoke"), 6)
        for rows, want in (([{"call_attempts": [{"error": None}]}], 6),
                           ([{"call_attempts": [LIMITED, {"error": None}]}], 1)):
            plan.session_path("smoke").write_text(json.dumps({"rows": rows}))
            self.assertEqual(ask.workers_for("pass1"), want)
            self.assertEqual(ask.workers_for("smoke"), 6)


class TestTheClient(unittest.TestCase):
    """The asker as `make_worker` builds it, over an SDK that calls nobody."""

    def answers(self, *replies):
        """What an ask brings when the endpoint gives these replies in turn, the
        requests it sent and the waits it took."""
        sent, waits, left = [], [], list(replies)

        def create(**kwargs):
            sent.append(kwargs)
            got = left.pop(0)
            if isinstance(got, Exception):
                raise got
            content, finish = got
            return NS(id=f"gen-{len(sent)}", provider="DeepInfra", model=plan.MODEL,
                      usage=NS(prompt_tokens=9, completion_tokens=5, completion_tokens_details=NS(
                          reasoning_tokens=3)),
                      choices=[NS(finish_reason=finish, native_finish_reason=finish, message=NS(
                          content=content, reasoning="..."))])

        sdk = NS(OpenAI=lambda **kw: NS(chat=NS(completions=NS(create=create))))
        a = ask.design("smoke", tinies("smoke"))[0]
        with mock.patch.dict("sys.modules", {"openai": sdk}), \
             mock.patch.dict("os.environ", {"OPENROUTER_API_KEY": "a stand-in"}), \
             mock.patch.object(ask, "spent", return_value=F(0)):
            row = ask.ask_one(ask.make_worker(waits.append), 0, a)
        return row, sent, waits, a

    def test_a_question_and_its_answer(self):
        row, (sent,), waits, a = self.answers((json.dumps(GOOD), "stop"))
        self.assertEqual((row["valid"], row["payload"], row["served_by"]),
                         (True, GOOD, "DeepInfra"))
        self.assertEqual((sent["messages"], sent["max_tokens"]), (a.turns(), 64000))
        self.assertEqual(sent["extra_body"], {"reasoning": {"effort": "high"}, "provider": {
            "order": ["deepinfra/fp8"], "allow_fallbacks": False}})
        (attempt,) = row["call_attempts"]
        self.assertEqual((attempt["generation_id"], attempt["prompt_tokens"],
                          attempt["reasoning_tokens"]), ("gen-1", 9, 3))
        self.assertEqual((row["reasoning"], waits), ("...", []))

    def test_an_answer_without_json_is_asked_again_and_a_cut_one_is_of_no_use(self):
        row, sent, _, a = self.answers(("nada", "stop"), (json.dumps(GOOD), "stop"))
        self.assertEqual((row["valid"], row["attempts"], len(sent)), (True, 2, 2))
        self.assertEqual(sent[1]["messages"][-1]["content"], rl_protocol.RETRY_MSG)
        self.assertEqual(sent[1]["messages"][:2], a.turns())
        self.assertNotIn("response_format", sent[1])
        row, *_ = self.answers((json.dumps(GOOD), "length"))
        self.assertEqual((row["valid"], row["finish_reason"]), (False, "length"))

    def test_a_failed_call_is_waited_out_with_the_same_messages(self):
        row, sent, waits, a = self.answers(OSError("the network"), (json.dumps(GOOD), "stop"))
        self.assertTrue(row["valid"])
        self.assertEqual([x["messages"] for x in sent], [a.turns()] * 2)
        self.assertEqual(len(waits), 1)

    def test_no_answer_at_all_is_a_failed_ask(self):
        row, *_ = self.answers(*[("nada", "stop")] * 9)
        self.assertFalse(row["valid"])
        self.assertIsNone(row["payload"])
        self.assertEqual(row["attempts"], len(row["call_attempts"]))


def smoke_record(**over):
    attempt = {"provider": "DeepInfra", "finish_reason": "stop", "reasoning_tokens": 10,
               "error": None, **over.pop("attempt", {})}
    row = {"valid": True, "payload": GOOD, "reasoning": None,
           "call_attempts": [*over.pop("before", []), attempt], **over.pop("row", {})}
    return {"model": plan.MODEL, "provider": plan.PROVIDER, "settings": plan.settings(),
            "system_prompt": texts.system(),
            "rows": [{**row, "arm": a, "who": w, "draw": k} for a, w, k in material.keys("smoke")],
            **over}


class TestTheSmokeCheck(InAFolder):

    def check(self, record):
        plan.session_path("smoke").write_text(json.dumps(record))
        return ask.smoke_check()

    def test_it_passes_on_what_section_8_asks(self):
        ok, why = self.check(smoke_record())
        self.assertTrue(ok, why)
        ok, why = self.check(smoke_record(before=[LIMITED]))
        self.assertTrue(ok, why)
        self.assertIn("4 refused for the rate", why)

    def test_what_fails_it(self):
        self.assertFalse(ask.smoke_check()[0])                 # no record
        lost = smoke_record()
        lost["rows"].pop()
        for name, record in (
                ("another provider", smoke_record(attempt={"provider": "Baidu"})),
                ("no reasoning", smoke_record(attempt={"reasoning_tokens": 0})),
                ("cut and asked again", smoke_record(before=[
                    {"provider": "DeepInfra", "finish_reason": "length", "reasoning_tokens": 9,
                     "error": None}])),
                ("of no use", smoke_record(row={"valid": False})),
                ("an ask lost", lost), ("another budget", smoke_record(settings={})),
                ("another model", smoke_record(model="tencent/hy3")),
                ("another text", smoke_record(system_prompt=""))):
            with self.subTest(name):
                self.assertFalse(self.check(record)[0])


class TestThePaidCommand(InAFolder):

    def setUp(self):
        super().setUp()
        self.patch(mock.patch.object(plan, "gate_signature", return_value=SIGNED))
        runs = {**tinies("smoke"), **tinies()}
        self.checks = gates.Checks(*[{"passes": True, "problems": []}] * 4, runs, {})
        self.asked = []
        self.patch(mock.patch.object(gates, "report"))
        self.patch(mock.patch.object(gates, "run_all", side_effect=(
            lambda suite: self.asked.append(suite) or self.checks)))
        self.key = self.patch(mock.patch.object(ask, "key_check", return_value=(True, "a key")))

    def main(self, module, argv, model=None):
        out = io.StringIO()
        with mock.patch.object(ask, "make_worker", (model or Model()).make), \
             contextlib.redirect_stdout(out):
            code = module.main(argv)
        return code, out.getvalue()

    def refused(self, argv):
        with self.assertRaises(SystemExit) as cm:
            self.main(ask, argv)
        return str(cm.exception.code)

    def test_the_whole_path_from_the_sample_to_the_last_pass(self):
        self.assertEqual(self.main(sample, [])[0], 0)
        kept = json.loads(plan.SAMPLE_PATH.read_text())
        self.assertEqual((kept["messages"], len(kept["digests"])), (48, 48))
        self.assertIn("_env", kept)
        self.assertFalse([q for q in ACTIONS if q in json.dumps(kept["counts"])])
        code, said = self.main(ask, ["--session", "smoke"])
        self.assertEqual(code, 0)
        self.assertIn("smoke check: PASS", said)
        for n, s in enumerate(plan.PASSES):
            model = Model(says={1: {}})
            code, said = self.main(ask, ["--session", s], model)
            self.assertEqual((code, model.n), (0, 49))
            self.assertIn(f"next in §8's order: {[*plan.PASSES, 'none'][n + 1]}", said)
            self.assertFalse([q for q in ACTIONS if q in said])
            rec = json.loads(plan.session_path(s).read_text())
            self.assertEqual((rec["asks"], len(rec["rows"]), rec["workers"]), (48, 49, 6))
            self.assertEqual((rec["session"], rec["system_prompt"]), (s, texts.system()))
            self.assertEqual({r["digest"] for r in rec["rows"]}, set(kept["digests"].values()))
        self.assertEqual(self.asked, [True] * 5)               # the suite goes with each
        self.assertEqual(list(self.out.glob("*.partial.jsonl")), [])
        self.assertIn("smoke.json", self.refused(["--session", "smoke"]))      # not written over

    def test_what_a_session_needs_before_it_asks_for_a_key(self):
        self.key.side_effect = AssertionError("asked for the key")
        self.assertIn("run rewrite.sample first", self.refused(["--session", "smoke"]))
        plan.SAMPLE_PATH.write_text("{}")
        self.assertIn("no smoke record", self.refused(["--session", "pass1"]))
        plan.session_path("smoke").write_text(json.dumps(smoke_record()))
        self.assertIn("pass1 has no record yet", self.refused(["--session", "pass2"]))
        plan.session_path("pass1").write_text("{}")
        self.assertIn("pass1.json", self.refused(["--session", "pass1"]))
        self.assertEqual(self.asked, [])

    def test_the_key_comes_before_the_checks_and_the_checks_before_the_client(self):
        plan.SAMPLE_PATH.write_text("{}")
        self.key.return_value = (False, "a management key")
        self.assertIn("a management key", self.refused(["--session", "smoke"]))
        self.assertEqual(self.asked, [])
        self.key.return_value = (True, "a key")
        self.checks.g1["passes"] = False
        self.assertIn("a blocking check failed", self.refused(["--session", "smoke"]))
        self.assertEqual(self.asked, [True])

    def test_a_pass_sends_the_sampled_messages_or_none(self):
        self.main(sample, [])
        self.main(ask, ["--session", "smoke"])
        kept = json.loads(plan.SAMPLE_PATH.read_text())
        kept["digests"][next(iter(kept["digests"]))] = "0" * 16
        plan.SAMPLE_PATH.write_text(json.dumps(kept))
        self.assertIn("the messages are not those of", self.refused(["--session", "pass1"]))
        self.assertFalse(plan.partial_path("pass1").exists())

    def test_a_stopped_session_leaves_no_record_and_says_no_answer(self):
        plan.SAMPLE_PATH.write_text("{}")
        with self.assertRaises(SystemExit) as cm:
            self.main(ask, ["--session", "smoke"], Model(outage_at=2))
        self.assertIn("the same command resumes there", str(cm.exception.code))
        self.assertFalse(plan.session_path("smoke").exists())

    def test_a_smoke_run_of_no_use_fails_its_check(self):
        plan.SAMPLE_PATH.write_text("{}")
        code, said = self.main(ask, ["--session", "smoke"], Model(says={1: {}}))
        self.assertEqual(code, 1)
        self.assertIn("smoke check: FAIL", said)

    def test_the_dry_run_writes_nothing(self):
        code, said = self.main(ask, ["--dry-run"])
        self.assertEqual((code, list(self.out.iterdir())), (0, []))
        self.assertIn("no call made", said)


# ---------------------------------------------------------------------------
# The scorer
# ---------------------------------------------------------------------------

def short(draw, n=300):
    """A draw's channel over its first arrivals."""
    ch = GM.heard_by(draw)
    return editor.Channel(ch.arrivals[:n], ch.says[:n], ch.reports[:n])


class TestTheScorerWhole(InAFolder):
    """One spent base under its two draws, over the first arrivals: from records
    written by the asker to what the stage writes."""

    def setUp(self):
        super().setUp()
        kept = {k: short(k) for k in GM.draws_of(SPENT)}
        self.patch(mock.patch.object(plan, "LISTS", (SPENT,)))
        self.patch(mock.patch.object(plan, "LINE", 1))
        self.patch(mock.patch.dict(plan.OF_LOOP, {"N": "corrections/n_"}, clear=True))
        self.patch(mock.patch.object(GM, "heard_by", kept.__getitem__))
        plan.SAMPLE_PATH.write_text("{}")
        self.runs = {k: material.run(*k) for k in material.keys("pass1")}
        self.checks = gates.Checks(*[{"passes": True, "problems": []}] * 4, self.runs, {})
        rules = GM.grown(SPENT)
        base = GS.read_of(GM.field(SPENT, "grown", 1), rules, M.points().decide(rules))
        at = lambda k: {"who": SPENT, "draw": k, "served": 7, "noticed": {ONC: 0, SEC: 1},
                        "last": {**{x: base[x] for x in ("traffic", "right", "space", "arrivals",
                                                         "recalled", "rules")},
                                 "rare": sum(base["recalled"].values())}}
        self.patch(mock.patch.object(score, "from_grown", return_value={
            "model": {(SPENT, k): at(k) for k in kept},
            "checked_window": {(SPENT, k): at(k) for k in kept},
            "last_lists": {(SPENT, k): {"rules": rules, "told": ((API, T3),)} for k in kept}}))

    def record(self, session, model):
        asks = ask.design(session, self.runs)
        with contextlib.redirect_stdout(io.StringIO()):
            asks, rows, _ = ask.run_session(asks, model.make, plan.partial_path(session),
                                            ask.header(session, 1), sleep=lambda s: None)
        plan.session_path(session).write_text(json.dumps({"session": session, "rows": rows}))

    def score(self, early=False):
        return score.score(early, self.checks, map)

    def test_from_the_answers_to_the_record(self):
        policy = gates.as_payload(M.hidden().rules)
        odd = {"rules": [LIST_OP, BAD_OP, *policy["rules"][:9], raw(T1)]}
        self.record("pass1", Model(says={1: {}, 3: odd, 5: {}, 6: {}}))        # 1 never answers
        self.record("pass2", Model(says={n: policy for n in range(1, 5)}))
        self.record("pass3", Model())
        out = self.score()
        self.assertEqual(set(out["runs"]), {
            "untouched", "checked", "tree", "again", "after", "model", "checked_window",
            *score.BESIDE})
        self.assertEqual({row: r["of"] for row, r in out["rows"].items()},
                         dict.fromkeys(plan.ROWS, 1))
        for arm in plan.WRITTEN:
            for r in out["runs"][arm]:
                useful = [a for a in r["answers"] if a]
                self.assertEqual(len(r["answers"]), 3)
                self.assertEqual(r["of_use"], len(useful))
                self.assertEqual(r["last"], r["answers"][r["picked"]])
                self.assertEqual(r["last"]["log"], max(a["log"] for a in useful))
                self.assertEqual(r["last"]["right"], 1.0)      # the policy's own list
                self.assertEqual((r["last"]["rows_added"], r["last"]["the_policys_own"]),
                                 (0, len(M.hidden().rules)))
                self.assertTrue(r["picked_is_the_best"])
                self.assertEqual(r["log_adopts"], r["last"]["log"] > r["log_of_the_list"])
                shown = out["runs"]["untouched" if arm == "again" else "checked"]
                (was,) = [x["last"] for x in shown if x["draw"] == r["draw"]]
                for a in useful:
                    self.assertEqual(a["traffic"] - was["traffic"], sum(
                        v * (1 if k.startswith("repaired") else -1) for k, v in a["moved"].items()))
                    self.assertEqual(a["rules"], a["written"] + a["rows_added"])
        missed = [a for arm in plan.WRITTEN for r in out["runs"][arm] for a in r["answers"]]
        self.assertEqual((missed.count(None), sum(a["refused"] for a in missed if a)), (1, 2))
        read = out["readings"]
        self.assertEqual(set(read["arms"]), set(out["runs"]))
        self.assertEqual(read["bill"]["both"]["asks"], 14)
        self.assertEqual((read["bill"]["both"]["asked_again"], read["bill"]["both"]["of_no_use"]),
                         (2, 3))
        self.assertEqual(read["by_loop"]["N"]["lists"], 1)
        self.assertEqual(read["asks"]["again"]["picked_is_the_best"], 2)
        json.dumps(out)                                        # nothing the record cannot hold
        self.assertNotIn('"good"', json.dumps(out))

    def test_a_run_without_an_answer_keeps_its_list_and_no_row_is_added(self):
        for s in plan.PASSES:
            self.record(s, Model(says=dict.fromkeys(range(1, 13), {})))
        out = self.score()
        for arm, was in (("again", "untouched"), ("after", "checked")):
            for r, b in zip(out["runs"][arm], out["runs"][was], strict=True):
                self.assertTrue(r["kept_its_list"])
                self.assertEqual((r["picked"], r["last"]["traffic"], r["last"]["rules"]),
                                 (None, b["last"]["traffic"], b["last"]["rules"]))
        self.assertEqual(out["readings"]["asks"]["after"], {"runs_with_an_answer": 0})
        self.assertEqual(out["rows"]["RW-c"]["verdict"], "refuted")            # a tie, twice
        with mock.patch.object(plan, "MAY_KEEP", 1):
            self.assertEqual({row for row in plan.ROWS if score.adjudicate(
                out["runs"], row)["verdict"] == "unadjudicable"}, {"RW-a", "RW-c", "RW-d"})

    def test_the_command_writes_the_record_or_reads_no_row(self):
        with mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch.object(gates, "run_all", return_value=self.checks), \
             mock.patch.object(gates, "report"), contextlib.redirect_stdout(io.StringIO()):
            with mock.patch.object(score, "score", side_effect=score.Mismatch("a run")), \
                 self.assertRaises(SystemExit) as cm:
                score.main([])
            self.assertIn("No row is read", str(cm.exception.code))
            self.assertFalse(plan.SCORE_PATH.exists())
            with mock.patch.object(score, "score", return_value={"rows": 1}) as scored:
                self.assertEqual(score.main(["--closed-early"]), 0)
            scored.assert_called_once_with(True, self.checks)
            self.assertEqual(json.loads(plan.SCORE_PATH.read_text()), {"rows": 1})
            self.checks.g3["passes"] = False
            with self.assertRaises(SystemExit) as cm:
                score.main([])
            self.assertIn("nothing was read", str(cm.exception.code))

    def test_no_row_before_the_third_pass(self):
        with self.assertRaises(SystemExit) as cm:
            self.score()
        self.assertIn("pass1 has no record", str(cm.exception.code))
        with self.assertRaises(SystemExit) as cm:
            self.score(early=True)
        self.assertIn("no pass has a record", str(cm.exception.code))
        self.record("pass1", Model())
        with self.assertRaises(SystemExit):
            self.score()
        out = self.score(early=True)
        self.assertEqual((out["missing"], out["closed_early"]), (["pass2", "pass3"], True))
        self.assertEqual({len(r["answers"]) for r in out["runs"]["again"]}, {1})

    def test_a_record_that_is_not_the_runs_stops_the_stage(self):
        self.record("pass1", Model(says={1: {}}))
        whole = json.loads(plan.session_path("pass1").read_text())
        self.assertEqual({k: len(v) for k, v in score.payloads_of([whole], self.runs).items()},
                         dict.fromkeys(self.runs, 1))
        for name, spoil in (
                ("other messages", lambda r: r[0].update(digest="0" * 16)),
                ("no such run", lambda r: r[0].update(draw=9)),
                ("another use", lambda r: r[1].update(payload={})),
                ("a valid one asked again", lambda r: r.append(r[1])),
                ("a run lost", lambda r: r.pop(1))):
            other = json.loads(json.dumps(whole))
            spoil(other["rows"])
            with self.subTest(name), self.assertRaises(score.Mismatch):
                score.payloads_of([other], self.runs)


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def every(self, **over):
        """Twelve lists of two runs each, every arm at 5 but for those given."""
        whole = {arm: over.get(arm, [(5, 5)] * 12) for arm in plan.ARMS}
        rare = over.get("rare", {})
        out = {}
        for arm, twos in whole.items():
            flat = [x for two in twos for x in two]
            r = [x for two in rare.get(arm, [(5, 5)] * 12) for x in two]
            out[arm] = [{"last": (last := {"traffic": x, "rare": y}), "first": last, "median": last,
                         "kept_its_list": False} for x, y in zip(flat, r, strict=True)]
        return out

    def wins(self, row, n):
        """The first arm of a row above the second on `n` lists, and level on the rest."""
        got = [(6, 5)] * n + [(5, 5)] * (12 - n)
        arm = plan.ROWS[row][0]
        return self.every(**({"rare": {arm: got}} if row == "RW-e" else {arm: got}))

    def test_the_line_and_its_thin_label(self):
        for row in plan.ROWS:
            for n, verdict, thin in ((12, "holds", False), (11, "holds", False),
                                     (10, "holds", True), (9, "refuted", True),
                                     (8, "refuted", False), (0, "refuted", False)):
                with self.subTest((row, n)):
                    r = score.adjudicate(self.wins(row, n), row)
                    self.assertEqual((r["count"], r["verdict"], r["thin"], r["line"]),
                                     (n, verdict, thin, 10))
                    self.assertEqual(r["chosen_on_a_rehearsal"], row in ("RW-b", "RW-e"))
                    self.assertEqual(list(r["won"]), list(plan.LISTS))

    def test_a_list_is_the_sum_of_its_runs_and_a_tie_counts_against(self):
        for two, won in (((9, 2), True), ((9, 1), False), ((1, 9), False), ((4, 5), False)):
            got = score.won(self.every(tree=[two] * 12), "RW-b")
            self.assertEqual(got, [won] * 12, two)

    def test_the_last_row_reads_the_rare_queues_and_not_the_traffic(self):
        every = self.every(checked=[(9, 9)] * 12)
        self.assertEqual(sum(score.won(every, "RW-e")), 0)
        self.assertEqual(sum(score.won(self.every(rare={"tree": [(1, 1)] * 12}), "RW-e")), 12)

    def test_more_than_two_runs_without_an_answer_leave_a_row_without_value(self):
        for arm, rows in (("again", {"RW-a"}), ("after", {"RW-c", "RW-d"})):
            for n, dead in ((2, set()), (3, rows)):
                every = self.every()
                for x in every[arm][:n]:
                    x["kept_its_list"] = True
                got = {row: score.adjudicate(every, row) for row in plan.ROWS}
                self.assertEqual({k for k, r in got.items() if r["verdict"] == "unadjudicable"},
                                 dead, (arm, n))
                for row in dead:
                    self.assertEqual((got[row]["count"], got[row]["thin"]), (None, None))
                    self.assertEqual(PT.verdict(got[row]), PT.NONE)

    def test_the_prose_test_reads_the_rows(self):
        holds, not_ = (score.adjudicate(self.wins("RW-d", n), "RW-d") for n in (10, 9))
        self.assertEqual((PT.verdict(holds), PT.verdict(not_)), (PT.HOLDS, PT.REFUTED))
        self.assertTrue(PT.thin_of(holds) and PT.thin_of(not_))
        self.assertEqual({PT.thread_of(r) for r in plan.ROWS}, {"RW"})
        self.assertTrue(all(PT.ROW.fullmatch(r) for r in plan.ROWS))

    def test_the_median_answer_is_the_lower_of_two(self):
        self.assertEqual([score.middle(x) for x in ([(5, 0)], [(5, 0), (3, 2)],
                                                    [(5, 0), (3, 1), (4, 2)])], [0, 2, 2])


class TestWhatTheScorerReadsOfTheClosedPlan(unittest.TestCase):

    def test_the_models_last_lists_give_their_published_figures(self):
        """One of the twenty-four, which `RW-f`'s third free list is fitted to."""
        got = score.from_grown()
        self.assertEqual(set(got["last_lists"]), set(material.places()))
        self.assertEqual(set(got["model"]), set(got["checked_window"]))
        place = ("reasoned_loop/i_r3", 1)
        kept, figures = got["last_lists"][place], got["model"][place]["last"]
        self.assertEqual(GM.right(kept["rules"]), figures["traffic"])
        self.assertEqual(len(kept["rules"]), figures["rules"])
        self.assertTrue(set(q for _, q in kept["told"]) <= set(ACTIONS))


# ---------------------------------------------------------------------------
# The checks
# ---------------------------------------------------------------------------

class TestTheChecks(unittest.TestCase):

    def test_no_tree_is_fitted_on_one_of_the_lists(self):
        jobs = gates.jobs()
        self.assertEqual((len(jobs), len(set(jobs))), (73, 73))
        self.assertEqual({w for w, _ in jobs}, {"run", "rehearsed"})
        self.assertEqual([a for w, a in jobs if w == "run"], [*plan.SMOKE, *material.places()])
        self.assertEqual(sum(a[0] == "copies" for _, a in jobs), 20)
        calls = {f.name for f in ast.walk(ast.parse((REPO / "rewrite/gates.py").read_text()))
                 if isinstance(f, ast.FunctionDef) for n in ast.walk(f)
                 if isinstance(n, ast.Attribute) and n.attr in ("tree_of", "tree", "a_place")}
        self.assertEqual(calls, {"rehearsed"})
        with mock.patch.object(plan, "SPENT", plan.LISTS), self.assertRaises(ValueError):
            gates.rehearsed("grown", 0)

    def test_the_models_path_names_no_truth(self):
        self.assertEqual(gates.MODEL_PATH, tuple(
            REPO / "rewrite" / n for n in ("material.py", "texts.py", "ask.py")))
        for path in gates.MODEL_PATH:
            self.assertEqual(gates.leaked(path), [], path.name)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.py"
            p.write_text('def f(r):\n    return r["truth"], r.hidden(), "a policy of ours"\n')
            self.assertEqual(gates.leaked(p), ["hidden", "truth"])

    def test_what_the_models_path_imports(self):
        def imported(name):
            return {f"{'.' * n.level}{n.module or ''}:{a.name}"
                    for n in ast.walk(ast.parse((REPO / "rewrite" / name).read_text()))
                    if isinstance(n, ast.ImportFrom) and n.module != "__future__" for a in n.names}
        self.assertEqual(imported("texts.py"), {
            "typing:Callable", "typing:Iterable", "typing:Sequence", "edit.lists:Box",
            "edit.lists:Decided", "edit.lists:Rules", "edit.lists:queue_at",
            "harness.domain:ACTIONS", "harness.domain:DOMAINS", "model_drift:texts",
            "model_edit:texts"})
        self.assertNotIn(".:score", imported("material.py") | imported("ask.py"))
        self.assertIn(".:lists", imported("ask.py"))

    def test_the_answers_of_no_use_and_the_policy_handed_in(self):
        told = tuple(zip(M.arrivals()[:50], M.labels(M.hidden())))
        self.assertEqual(gates.gate_answers([told]), [])
        self.assertEqual(len(gates.gate_answers([((API, SEC),)])), 1)
        with mock.patch.object(ask, "validity", return_value=None):
            self.assertEqual(len(gates.gate_answers([])), len(gates.NO_USE))

    def test_a_table_that_moved_is_caught(self):
        left = gates.Left(M.traffic().total, M.points().n, 1, 9)
        done = {("rehearsed", (g, i)): {"checked": left, "tree": left, "problems": []}
                for g, n in (("grown", 27), ("copies", 20)) for i in range(n)}
        self.assertEqual(len(gates.gate_tree(done)), 6)

    def test_the_counts_are_printed_as_the_plan_does(self):
        who = plan.LISTS[-1]
        x = {"again": {"rules": 16, "tickets": 180, "characters": 44194},
             "after": {"rules": 36, "tickets": 79, "characters": 22297}}
        done = {("run", p): {"counts": x} for p in material.places()}
        self.assertEqual(gates.counted(done)[who],
                         "16 | r1 · r2 | 180 · 180 | 36 · 36 | 79 · 79 | 44,194 · 44,194 | "
                         "22,297 · 22,297")

    def test_a_check_that_fails_blocks_and_the_signature_does_not(self):
        g = lambda ok: {"passes": ok, "problems": []}
        for three, blocks in (((True,) * 3, True), ((False, True, True), False),
                              ((True, False, True), False), ((True, True, False), False)):
            c = gates.Checks(*map(g, three), UNSIGNED, {}, {})
            self.assertEqual(c.blocking_pass, blocks)

    def test_the_pool_and_the_asker_are_the_closed_ones(self):
        self.assertIs(gates.ER, ER)
        self.assertTrue(issubclass(ask.Asker, cr_ask.AtOnceAsker))
        own = [n for n in vars(ask.Asker) if not n.startswith("__")]
        self.assertEqual(own, ["request"])


if __name__ == "__main__":
    unittest.main()
