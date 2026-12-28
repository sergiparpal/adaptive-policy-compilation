"""
PLAN_MODEL_DRIFT.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §10, §7's digests and §1's counts, by value and as the plan
    prints them, so that moving one after a figure exists is visible in a diff; and
    that what closed plans define is imported from them.
  * The gate: it counts every signature line, and the paid command exits on an
    unsigned plan before it builds anything. **No test pins whether the plan is
    signed.**
  * The material, on policies `PLAN_DRIFT.md` spent: what each group starts from,
    hears and is scored against, the rule a change touches, and whether a list
    holds it.
  * The texts against §13, read from the plan, and that a word changed in either is
    caught.
  * The loop on lists of a few rules: a rule taken out, a ticket told twice while it
    waits, what is forgotten and what stays, the log's count and its refusal, and
    **what an ask's first round put right defended in its second**, which the
    prototype did not do.
  * The paid path with a stand-in for the model and a folder of its own: the record
    it writes is the one the scorer plays again, a run stopped by an outage resumes
    into the same record, the smoke check reads what §8 asks, and the command
    refuses in its order before it asks for a key.
  * The scorer whole, on a record of a spent policy that holds an empty object and
    a rule the DSL refuses; the verdicts at their edges, a row with no value, and
    the rows as `tests/test_prose_tables.py` reads them.

**No test here calls a model, runs an arm on one of the twenty new policies, or
pins a figure of the plan.**
"""

from __future__ import annotations

import ast
import contextlib
import io
import json
import re
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from authorship import run as erun
from drift import material as D
from drift import plan as DP
from edit import editor
from edit import material as M
from edit import runs as ER
from edit.lists import Rule, queue_at
from harness.domain import ACTIONS
from model_drift import gates, loop, material, plan, run, score, texts
from model_edit import plan as MP
from model_edit import texts as T
from reasoned_loop import protocol as rl_protocol
from tests import test_prose_tables as PT
from tests.test_edit import rule, ticket

REPO = Path(__file__).resolve().parent.parent
T1, T2, T3, BIL, SEC, AM, ONC, SELF = ACTIONS
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SIGNED = {"passes": True, "found": 1, "unsigned": 0}
NAME = texts.NAMES
SPENT = "edit/0"                   # the smoke run's: its change takes a rule out
API, BILLING = ticket(product="api"), ticket(product="billing")
BIG = ticket(product="billing", customer_tier="enterprise")


def heard(*pairs, reports=True):
    """A channel of tickets with what the reviewer says of each."""
    return editor.Channel(tuple(t for t, _ in pairs), tuple(q for _, q in pairs),
                          (reports,) * len(pairs))


def play(rules, ch, answer, logged=False, **how):
    return loop.play(M.points(), tuple(rules), ch, answer, NAME, logged,
                     **{"size": 1, "most": 99, **how})


def changes(*cs):
    """An answer that writes these changes at every ask."""
    return lambda idx, round_, messages, state: {"changes": list(cs)}


def change(r, replaces=None, before=None):
    return {"rule": None if r is None else T.as_json(r, NAME), "replaces": replaces,
            "before": before}


def nothing(idx, round_, messages, state):
    return {"changes": []}


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual(plan.PLAN, Path("PLAN_MODEL_DRIFT.md"))
        self.assertEqual(plan.OUT, Path("results_model_drift"))
        self.assertEqual(plan.SCORE_PATH, Path("results_model_drift/score.json"))
        self.assertEqual(plan.SMOKE_PATH, Path("results_model_drift/smoke.json"))
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_material(self):
        self.assertEqual((plan.POLICIES, plan.DAMAGES, plan.CHANGE, plan.N), (20, 6, 1000, 2000))
        self.assertEqual(plan.KINDS, ("out", "cut", "wide", "queue", "moved"))
        self.assertEqual(plan.CHANGED, (F(1, 20), F(1, 4)))
        self.assertEqual(plan.MISREAD, (F(1, 100), F(1, 20)))
        for name in ("KINDS", "DAMAGES", "CHANGE", "CHANGED", "MISREAD", "WINDOW", "DRAWS", "N",
                     "COVERAGE", "AT_DECIDED", "AT_UNDECIDED"):
            self.assertIs(getattr(plan, name), getattr(DP, name), name)
        self.assertEqual((plan.COVERAGE, plan.DRAWS), (F(1, 2), DP.DRAWS))

    def test_the_seeds(self):
        self.assertEqual(plan.POLICY_SEED.format(i=3), "PLAN_MODEL_DRIFT/policy/3")
        self.assertEqual(plan.DAMAGE_SEED.format(who=3, level=6), "PLAN_MODEL_DRIFT/damage/3/6")
        self.assertEqual(plan.CHANGE_SEED.format(i=3, kind="queue"),
                         "PLAN_MODEL_DRIFT/change/3/queue")
        self.assertEqual(plan.MISREAD_SEED.format(i=3), "PLAN_MODEL_DRIFT/misread/3")
        self.assertEqual(material.DRIFTS, (DP.POLICY_SEED, DP.DAMAGE_SEED, DP.CHANGE_SEED,
                                           DP.MISREAD_SEED))

    def test_the_groups_the_arms_and_the_limits(self):
        self.assertEqual(plan.GROUPS, ("right", "misread", "damaged"))
        self.assertEqual(plan.SESSIONS, plan.GROUPS)
        self.assertEqual(plan.ARMS, ("logged", "plain"))
        self.assertEqual(plan.BOTH, ("checked_window", "checked"))
        self.assertEqual(plan.FREE, ("checked_window", "checked", "told", "window", "table"))
        self.assertEqual((plan.WINDOW, plan.NOTICES, plan.SIZE, plan.ASKS), (500, 120, 10, 2))
        self.assertEqual(loop.CHECK, (3, 1))

    def test_the_smoke_run_and_the_sessions(self):
        self.assertEqual((plan.SMOKE_POLICY, plan.SMOKE_NOTICES, plan.SMOKE_MOST_ASKS),
                         ("edit/0", 30, 18))
        self.assertEqual(plan.SMOKE_MOST_ASKS, 6 * plan.SMOKE_NOTICES // plan.SIZE)
        self.assertEqual((plan.AT_A_TIME, plan.STOP_AT), (4, 8))
        self.assertEqual((plan.PRICE_READ, plan.PRICE_WRITTEN), (F(6, 100), F(22, 100)))
        self.assertEqual(plan.session_path("misread"), Path("results_model_drift/misread.json"))
        with self.assertRaises(ValueError):
            plan.session_path("smoke")
        self.assertEqual(plan.partial_path("right", "right", "plain", 7).name,
                         "right.plain.7.partial.jsonl")
        self.assertEqual(plan.partial_path("smoke", "right", "plain", SPENT).name,
                         "smoke.right.plain.edit-0.partial.jsonl")

    def test_the_model_and_its_request(self):
        for name in ("MODEL", "PROVIDER", "PROVIDER_NAME", "MAX_TOKENS", "RATE_LIMITED", "ASKS"):
            self.assertIs(getattr(plan, name), getattr(MP, name), name)
        self.assertEqual((plan.MODEL, plan.PROVIDER_NAME, plan.MAX_TOKENS),
                         ("deepseek/deepseek-v4-flash", "DeepInfra", 32000))
        self.assertEqual(plan.settings(), MP.settings())

    def test_the_rows_and_their_lines(self):
        self.assertEqual(plan.LINES, {"MD-a": 15, "MD-b": 15, "MD-c": 15, "MD-d": 18,
                                      "MD-e": 17, "MD-f": 15, "MD-g": 15})
        self.assertEqual(plan.ROWS, {
            "MD-a": ("logged", "right", "both"), "MD-b": ("logged", "damaged", "both"),
            "MD-c": ("logged", "misread", "both"), "MD-d": ("logged", "right", "untouched"),
            "MD-e": ("logged", "misread", "untouched"), "MD-f": ("plain", "damaged", "both"),
            "MD-g": ("logged", "all", "plain")})

    def test_what_the_plan_prints(self):
        """§0's lines, §7's digests and §1's counts, in the plan's own text."""
        text = plan.PLAN.read_text()
        for row, line in plan.LINES.items():
            (found,) = re.findall(rf"^\| \*\*{row}\*\* \|.*$", text, re.M)
            self.assertIn(f"**≥ {line} of 20**", found)
            self.assertIn(f"**≤ {line - 1}**", found)
        for name, digest in plan.DIGESTS.items():
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertEqual(text.count(digest), 1, name)
        for group, counted in plan.COUNTED["table"].items():
            self.assertIn(counted.split(" | ")[0], text, group)
        self.assertEqual(plan.COUNTED["old_answers"], sorted(plan.COUNTED["old_answers"]))
        self.assertEqual(len(plan.COUNTED["old_answers"]), plan.POLICIES)


class TestTheGateCountsEverySignature(unittest.TestCase):

    def gate(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            if text is not None:
                p.write_text(text)
            return plan.gate_signature(p)["passes"]

    def test_its_verdicts(self):
        blank = "**Signed by Sergi: ________________ (date: __________)**\n"
        signed = "**Signed by Sergi: Sergi Parpal (date: 2026-12-28)**\n"
        self.assertFalse(self.gate(None))
        self.assertFalse(self.gate("no line at all\n"))
        self.assertFalse(self.gate(blank))
        self.assertTrue(self.gate(signed))
        self.assertFalse(self.gate(signed + blank))

    def test_refuse_unsigned_exits(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            p.write_text("**Signed by Sergi: ______ (date: ______)**\n")
            with self.assertRaises(SystemExit):
                plan.refuse_unsigned("a test", p)

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature()["found"], 1)


class TestTheMaterial(unittest.TestCase):
    """On `edit/0`, whose change takes a rule out, and `edit/4`, whose moves one."""

    def test_a_spent_policy_is_plan_drifts(self):
        d = material.drawn(SPENT)
        self.assertIs(d.policy, D.policy(SPENT))
        self.assertIs(d.base, D.base(SPENT))
        self.assertEqual((material.kind_of(SPENT), material.kind_of("edit/4"), material.kind_of(7)),
                         ("out", "moved", "wide"))
        self.assertEqual([material.draw_of(i) for i in (0, 1, 2, 3)], [1, 2, 3, 1])
        with self.assertRaises(ValueError):
            material.draw(20)

    def test_what_each_group_starts_from_and_hears(self):
        d, then = material.drawn(SPENT), M.labels(material.drawn(SPENT).policy)
        right, misread, damaged = (material.field(SPENT, g) for g in plan.GROUPS)
        self.assertEqual(right.rules, d.policy.rules)
        self.assertEqual((misread.rules, damaged.rules), (d.base.rules,) * 2)
        for f in (right, damaged):
            self.assertEqual(f.truth, material.truth_of(d.change.rules))
            self.assertIs(f.said, f.truth)
            self.assertEqual(f.channel.says, f.real)
            self.assertEqual(f.real[:plan.CHANGE], tuple(then[:plan.CHANGE]))
            self.assertEqual(f.real[plan.CHANGE:], material.labels(f.truth)[plan.CHANGE:])
            self.assertEqual(M.traffic().of(f.there), d.change.moves)
        self.assertEqual((misread.real, misread.truth), (tuple(then), d.policy.truth))
        self.assertEqual(misread.channel.says, material.labels(misread.said))
        self.assertEqual(M.traffic().of(misread.there), d.misreading.moves)
        self.assertEqual({f.channel.arrivals for f in (right, misread, damaged)}, {M.arrivals()})
        with self.assertRaises(ValueError):
            material.field(SPENT, "scatter")

    def test_the_rule_a_change_touches_and_whether_a_list_holds_it(self):
        for who in (SPENT, "edit/4"):
            f = material.field(who, "right")
            was, now = material.the_change(who)
            self.assertIn(was, f.rules)
            self.assertEqual(now, None if who == SPENT else was)
            self.assertFalse(score.written(f, f.rules), who)
            self.assertTrue(score.written(f, material.drawn(who).change.rules), who)
        misread = material.field(SPENT, "misread")
        self.assertFalse(score.written(misread, misread.rules))
        self.assertTrue(score.written(misread, material.drawn(SPENT).misreading.rules))

    def test_a_right_list_is_never_told_before_its_policy_changes(self):
        f = material.field(SPENT, "right")
        self.assertGreaterEqual(min(material.noticed(f)[1]), plan.CHANGE)

    def test_the_runs_of_the_smoke_run_and_of_a_session(self):
        smoke = material.jobs_of("smoke")
        self.assertEqual([(j.group, j.arm, j.who, j.most) for j in smoke],
                         [(g, a, SPENT, 30) for g in plan.GROUPS for a in plan.ARMS])
        jobs = material.jobs_of("damaged")
        self.assertEqual([(j.group, j.arm, j.who, j.most) for j in jobs[:3]],
                         [("damaged", "logged", 0, 120), ("damaged", "plain", 0, 120),
                          ("damaged", "logged", 1, 120)])
        self.assertEqual(len(jobs), 40)
        self.assertEqual(len({j.partial() for s in ("smoke", *plan.SESSIONS)
                              for j in material.jobs_of(s)}), 126)
        with self.assertRaises(ValueError):
            material.jobs_of("scatter")
        self.assertEqual(smoke[0].header()["window"], 500)


class TestTheTexts(unittest.TestCase):

    def test_they_are_section_13s(self):
        self.assertEqual(gates.gate_texts(), [])

    def test_a_word_changed_is_caught(self):
        for name, value in (("OPENING", texts.OPENING.replace("vigente", "actual")),
                            ("SILENCE_SHOWN", texts.SILENCE_SHOWN.replace("500", "600")),
                            ("SILENTLY", "cambia {} decisiones, y arregla {}")):
            with self.subTest(name), mock.patch.object(texts, name, value):
                self.assertTrue(gates.gate_texts())

    def test_the_arms_differ_in_the_marked_paragraphs(self):
        logged, plain = texts.system(NAME, True), texts.system(NAME, False)
        rest = logged
        for part in (texts.SILENCE_SHOWN, texts.SILENCE_CHECKED):
            self.assertEqual(rest.count(part), 1)
            rest = rest.replace(part, "")
        self.assertEqual(rest, plain)

    def test_the_request_is_the_loops(self):
        self.assertEqual(gates.gate_request(), [])

    def test_a_list_with_its_counts_and_the_ages(self):
        rules = (rule(BIL, product="billing"), rule(T1))
        d = M.points().decide(rules)
        plain = texts.first(rules, d, M.points().mask, [], [(3, API, T3)], NAME, 10, None)
        logged = texts.first(rules, d, M.points().mask, [(1, BILLING, BIL)], [(3, API, T3)],
                             NAME, 10, [4, 0])
        self.assertRegex(logged, r"(?m)^  R01: .* ENTONCES COLA_4 \[4\]$")
        self.assertRegex(logged, r"(?m)^  R02: .* ENTONCES COLA_1 \[0\]$")
        self.assertNotRegex(plain, r"\[\d+\]")
        self.assertIn(f"  (hace 9) {T.ticket(BILLING)} -> COLA_4", logged)
        self.assertIn(f"  (hace 7) {T.ticket(API)} va a COLA_1, por R02. Debe ir a COLA_3.", plain)
        self.assertNotIn(T.EARLIER, plain)
        self.assertIn(T.EARLIER, logged)

    def test_what_asks_for_a_rule_to_go(self):
        self.assertTrue(texts.takes_out({"rule": None, "replaces": "R01"}))
        for raw in ({"replaces": "R01"}, {"rule": {}}, None, "x", []):
            self.assertFalse(texts.takes_out(raw))


class TestTheLoop(unittest.TestCase):
    """Every list here is one to three rules, over the tree's own attributes."""

    def kinds(self, r, ask=0, round_=0):
        return [(c.made, c.kind) for c in r.asks[ask].rounds[round_].changes]

    def test_a_change_made_is_remembered(self):
        r = play((rule(T1),), heard((BILLING, BIL), (BILLING, BIL)),
                 changes(change(rule(BIL, product="billing"), before="R01")))
        self.assertEqual(r.rules, (rule(BIL, product="billing"), rule(T1)))
        self.assertEqual((r.notices, r.rows, r.served), ([(0, BILLING, BIL)], [], [T1, BIL]))
        self.assertEqual(r.memory.notices(), [(0, BILLING, BIL)])
        self.assertEqual(r.lists, [(0, r.rules)])
        self.assertEqual(set(r.as_dict()), {"heard", "asks", "rows", "lists", "final", "final_sha"})
        self.assertEqual(r.as_dict()["asks"][0]["at"], 0)

    def test_a_rule_taken_out(self):
        start = (rule(AM, customer_tier="free"), rule(BIL, product="billing"), rule(T1))
        r = play(start, heard((BILLING, BIL)), changes(
            {"rule": None, "replaces": "R01", "before": "no se lee"},
            change(rule(SELF), replaces="R01"),                # its identifier is no longer valid
            {"rule": None, "replaces": "R09"}, {"rule": None}))
        self.assertEqual(r.rules, start[1:])
        self.assertEqual(self.kinds(r), [(True, None)] + [(False, "unknown")] * 3)
        self.assertEqual([c.text for c in r.asks[0].rounds[0].changes[2:]],
                         ['la base no tiene ninguna regla "R09"',
                          "la base no tiene ninguna regla null"])

    def test_after_a_rule_goes_the_others_keep_their_identifiers(self):
        start = (rule(AM, product="billing"), rule(T2, severity=1), rule(T1))
        r = play(start, heard((BILLING, BIL), (API, T3)), changes(
            {"rule": None, "replaces": "R01"},                  # nothing: T1 decides it then
            change(rule(BIL, product="billing"), replaces="R01"),
            change(rule(T3, product="api"), before="R03")), size=2)
        self.assertEqual(self.kinds(r), [(False, "nothing"), (True, None), (True, None)])
        self.assertEqual(r.rules, (rule(BIL, product="billing"), rule(T2, severity=1),
                                   rule(T3, product="api"), rule(T1)))

    def test_what_the_first_round_put_right_is_defended_in_the_second(self):
        def answer(idx, round_, messages, state):
            if round_ == 0:
                return {"changes": [change(rule(BIL, product="billing"), before="R01")]}
            self.assertEqual([t for _, t, _ in state.waiting], [API])
            return {"changes": [change(rule(T3, customer_tier="free"), before="R01"),
                                change(rule(T3, product="api"), before="R01")]}
        r = play((rule(T1),), heard((BILLING, BIL), (API, T3)), answer, size=2)
        self.assertEqual(self.kinds(r, 0, 1), [(False, "breaks"), (True, None)])
        self.assertEqual((r.rows, len(r.memory.notices())), ([], 2))

    def test_a_ticket_told_twice_while_it_waits(self):
        r = play((rule(T1),), heard((API, T3), (API, T3), (BILLING, BIL)), nothing, size=2)
        self.assertEqual(r.notices, [(0, API, T3), (2, BILLING, BIL)])
        r = play((rule(T1),), heard((API, T3), (API, T2), (BILLING, BIL)), nothing, size=2)
        self.assertEqual(r.notices, [(0, API, T3), (1, API, T2), (2, BILLING, BIL)])
        self.assertEqual([t for _, t, _ in r.asks[0].tickets], [API, BILLING])
        self.assertEqual(queue_at(r.decided, M.points().mask(API)), T2)

    def test_past_the_limit_a_row_and_no_ask(self):
        r = play((rule(T1),), heard((BILLING, BIL), (API, T3)), nothing, most=1)
        self.assertEqual((len(r.notices), len(r.asks), len(r.asks[0].rounds)), (1, 1, 2))
        self.assertEqual(r.rows, [(0, BILLING, BIL, "ask"), (1, API, T3, "cap")])
        self.assertEqual(r.rules, (Rule(API, T3), Rule(BILLING, BIL), rule(T1)))
        self.assertEqual(r.memory.notices(), [(0, BILLING, BIL), (1, API, T3)])
        self.assertEqual([at for at, _ in r.lists], [0, 1])

    def test_what_waits_at_the_end_is_asked_about_then(self):
        r = play((rule(T1),), heard((BILLING, BIL), (API, T1)), nothing, size=10)
        self.assertEqual([(a.at, [j for j, *_ in a.tickets]) for a in r.asks], [(1, [0])])

    def test_what_is_forgotten_and_what_stays(self):
        """The window's first arrival is gone as the one a window later comes."""
        ch = heard((BILLING, BIL), *[(API, T1)] * 3, (BIG, AM))
        put_right = change(rule(BIL, product="billing"), before="R01")
        over_it = change(rule(AM, product="billing"), before="R01")
        for window, kinds in ((5, [(False, "breaks")]), (4, [(True, None)]),
                              (None, [(False, "breaks")])):
            r = play((rule(T1),), ch, lambda idx, *_: {
                "changes": [over_it if idx else put_right]}, window=window)
            self.assertEqual(self.kinds(r, 1), kinds, window)
        self.assertIn(rule(BIL, product="billing"), r.rules)

    def test_the_log_refuses_what_too_many_silent_decisions_speak_against(self):
        """`PLAN_SELFCHECK.md`'s three for a notice whose ticket was decided."""
        wide, narrow = rule(AM), rule(AM, customer_tier="enterprise")
        for silent, kind in ((3, (True, None)), (4, (False, "silent"))):
            ch = heard(*[(API, T1)] * silent, (BIG, AM))
            r = play((rule(T1),), ch, changes(change(wide, replaces="R01")), logged=True)
            self.assertEqual(self.kinds(r)[0], kind, silent)
            self.assertEqual(self.kinds(play((rule(T1),), ch, changes(
                change(wide, replaces="R01"))))[0], (True, None))
        self.assertEqual(r.asks[0].rounds[0].changes[0].text,
                         "cambia 4 decisiones de las que nadie aviso, y arregla 1")
        self.assertEqual([(h.ask, h.round, h.n, h.fixes) for h in r.held],
                         [(0, 0, 1, (BIG,)), (0, 1, 1, (BIG,))])
        r = play((rule(T1),), ch, changes(change(narrow, before="R01")), logged=True)
        self.assertEqual(self.kinds(r)[0], (True, None))

    def test_a_notice_at_an_undecided_ticket_pays_for_one(self):
        start = (rule(T1, product="api"),)
        for silent, made in ((1, True), (2, False)):
            r = play(start, heard(*[(API, T1)] * silent, (BILLING, BIL)),
                     changes(change(rule(BIL), replaces="R01")), logged=True)
            self.assertEqual(self.kinds(r)[0][0], made, silent)

    def test_a_ticket_with_a_row_leaves_the_log_alone(self):
        shown = []

        def answer(idx, round_, messages, state):
            shown.append(messages[-1]["content"])
            return {"changes": []}
        play((rule(T1),), heard((BILLING, BIL), (BILLING, BIL), (API, T1), (BIG, AM)), answer,
             logged=True)
        self.assertRegex(shown[-1], r"(?m)^  R02: .* \[1\]$")     # the API arrival alone
        self.assertRegex(shown[-1], r"(?m)^  R01: .* \[0\]$")

    def test_the_count_beside_each_rule_is_a_plain_one(self):
        """Two rules of one queue left unbeaten: the first counts what both decide."""
        rules = (rule(BIL, product="billing"), rule(BIL, severity=4), rule(T1))
        pts, memory = M.points(), loop.Memory()
        passed = [BILLING, BILLING, BIG, API, ticket(product="api", severity=2)]
        d = pts.decide(rules)
        for j, t in enumerate(passed):
            memory.passed(j, pts.mask(t), queue_at(d, pts.mask(t)))
        self.assertEqual(memory.by_rule(d), [3, 1, 1])
        memory.forget(0)
        self.assertEqual(memory.by_rule(d), [2, 1, 1])
        self.assertEqual(memory.by_rule(pts.decide((rule(T1),))), [1])

    def test_an_ask_that_failed_or_held_no_list(self):
        def failing(idx, round_, messages, state):
            raise loop.Failed("no answer")
        r = play((rule(T1),), heard((BILLING, BIL)), failing)
        self.assertEqual([(rd.failed, rd.changes, rd.left) for rd in r.asks[0].rounds],
                         [(True, [], 1)])
        self.assertEqual(r.rows, [(0, BILLING, BIL, "ask")])
        for payload in ({}, {"changes": "x"}, [], None):
            with self.subTest(payload):
                r = play((rule(T1),), heard((BILLING, BIL)), lambda *a: payload)
                self.assertEqual([len(rd.changes) for rd in r.asks[0].rounds], [0, 0])
                self.assertEqual(r.rows, [(0, BILLING, BIL, "ask")])

    def test_what_must_hold_is_caught_when_it_does_not(self):
        r = play((rule(T1),), heard((BILLING, BIL)),
                 changes(change(rule(BIL, product="billing"), before="R01")))
        self.assertEqual(gates.holds(r, None), [])
        r.rules = (rule(T1),)
        self.assertEqual(gates.holds(r, None),
                         ["a fresh engine decides the last list otherwise",
                          "the last list is not decided as the loop read it"])
        r.decided = M.points().decide(r.rules)
        self.assertEqual(gates.holds(r, None),
                         ["a notice still remembered ends decided otherwise than it says"])
        self.assertEqual(gates.holds(r), [])                  # by then it had been forgotten


# ---------------------------------------------------------------------------
# The paid path, with a stand-in for the model
# ---------------------------------------------------------------------------

NOTICE = re.compile(r"^  \(hace \d+\) (\{.*\}) .*Debe ir a (\S+)\.$")


class Live:
    """In the model's place: at every ask, a row for each ticket the message says is
    decided wrongly, on top. Its answer depends on the messages alone, so a resumed
    run is asked what the whole run was. `odd` makes its first answer an empty
    object, and puts before every other a rule the DSL refuses."""

    def __init__(self, outage_at=None, fail_at=(), odd=False):
        self.n, self.extra = 0, {}
        self.outage_at, self.fail_at, self.odd = outage_at, set(fail_at), odd

    def ask(self, messages):
        self.n += 1
        attempt = {"generation_id": f"gen-{loop.digest(messages)[:12]}", "provider": "DeepInfra",
                   "model": plan.MODEL, "finish_reason": "stop", "prompt_tokens": 1000,
                   "completion_tokens": 200, "reasoning_tokens": 150, "error": None}
        if self.n == self.outage_at:
            raise erun.Outage("the network")
        if self.n in self.fail_at:
            raise rl_protocol.e.ProposalFailed("sin objeto JSON", "stop", 3, [attempt])
        out = []
        if self.odd:
            out.append({"rule": {"conditions": [{"attr": "product", "op": "entre", "value": 3}],
                                 "action": "COLA_1"}, "replaces": "R01", "before": None})
        for line in messages[-1]["content"].splitlines():
            m = NOTICE.match(line)
            if m:
                out.append({"rule": {"conditions": [
                    {"attr": a, "op": "eq", "value": v} for a, v in json.loads(m.group(1)).items()],
                    "action": m.group(2)}, "replaces": None, "before": "R01"})
        payload = {} if self.odd and self.n == 1 else {"changes": out}
        self.extra = {"keys": list(payload), "reasoning": "...", "retries": [],
                      "served_by": "DeepInfra"}
        return rl_protocol.Answer(None, payload, json.dumps(payload), "stop", 1, [attempt],
                                  **self.extra)


class InAFolder(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out = out = Path(self.tmp.name)
        for name, value in (("OUT", out), ("SMOKE_PATH", out / "smoke.json"),
                            ("SCORE_PATH", out / "score.json")):
            patcher = mock.patch.object(plan, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)


def bare(record):
    """A run's record without what a resume or the clock changes."""
    out = {k: v for k, v in record.items() if k not in ("served", "asked", "resumed", "seconds")}
    for a in out["asks"]:
        for rd in a["rounds"]:
            if rd.get("answer"):
                rd["answer"] = {k: v for k, v in rd["answer"].items() if k != "seconds"}
    return out


def smoke_job(group, arm):
    return next(j for j in material.jobs_of("smoke") if (j.group, j.arm) == (group, arm))


class TestTheRun(InAFolder):

    def test_the_record_is_the_one_the_scorer_plays_again(self):
        for arm in plan.ARMS:
            job = smoke_job("damaged", arm)
            rec = run.one_run(job, live=Live())
            self.assertEqual((rec["heard"], len(rec["asks"]), rec["served"], rec["asked"]),
                             (30, 3, 0, 3))
            self.assertEqual((rec["who"], rec["group"], rec["arm"], rec["draw"], rec["kind"]),
                             (SPENT, "damaged", arm, 1, "out"))
            rd = rec["asks"][0]["rounds"][0]
            self.assertEqual(sum(c["made"] for c in rd["changes"]), 10)
            self.assertEqual(rd["answer"]["call_attempts"][0]["generation_id"],
                             f"gen-{rd['digest'][:12]}")
            self.assertEqual(rd["answer"]["reasoning"], "...")
            self.assertEqual(loop.list_sha(score.replay(job, rec).rules), rec["final_sha"])
        for spoil in (lambda r: r["asks"][0]["rounds"][0]["answer"]["payload"]["changes"].pop(),
                      lambda r: r["asks"][0]["rounds"][0].update(digest="0" * 64),
                      lambda r: r["asks"][1].update(at=0), lambda r: r.update(arm="logged"),
                      lambda r: r["asks"].pop(), lambda r: r["lists"][-1].append("")):
            other = json.loads(json.dumps(rec))
            spoil(other)
            with self.assertRaises(score.Mismatch):
                score.replay(job, other)

    def test_an_outage_keeps_nothing_and_the_run_resumes_into_the_same_record(self):
        job = smoke_job("damaged", "logged")
        with self.assertRaises(erun.Outage):
            run.one_run(job, live=Live(outage_at=3))
        self.assertEqual(len(run.kept_rows(job.partial())), 2)
        rec = run.one_run(job, live=Live())
        self.assertEqual((rec["resumed"], rec["served"], rec["asked"]), (True, 2, 1))
        job.partial().unlink()
        self.assertEqual(bare(rec), bare(run.one_run(job, live=Live())))

    def test_an_isolated_failure_is_kept_and_played_again(self):
        job = smoke_job("misread", "plain")
        rec = run.one_run(job, live=Live(fail_at={2}))
        failed = [rd for a in rec["asks"] for rd in a["rounds"] if rd["failed"]]
        self.assertEqual(len(failed), 1)
        self.assertIsNone(rec["kind"])
        self.assertIn("sin objeto JSON", failed[0]["answer"]["failure"])
        self.assertEqual(sum(why == "ask" for *_, why in rec["rows"]), 10)
        score.replay(job, rec)

    def test_the_spend_is_priced_from_records_and_partial_files(self):
        attempt = {"prompt_tokens": 1_000_000, "completion_tokens": 100_000}
        (self.out / "smoke.json").write_text(json.dumps(
            {"runs": [{"asks": [{"rounds": [{"answer": {"call_attempts": [attempt]}}]}]}]}))
        (self.out / "right.plain.3.partial.jsonl").write_text(
            json.dumps({"header": 1}) + "\n" + json.dumps({"call_attempts": [attempt]}) + "\n"
            + '{"call_attempts": [{"prompt_tok')
        self.assertEqual(run.spent(), 2 * (F(6, 100) + F(22, 1000)))


class TestTheSmokeCommand(InAFolder):
    """`a_command` from the jobs to the record, with the stand-in for the model."""

    def a_command(self, session="smoke"):
        real = run.one_run
        checks = mock.Mock()
        checks.summary.return_value = {"passes": True}
        out = io.StringIO()
        with mock.patch.object(run, "one_run", lambda job: real(job, live=Live())), \
             contextlib.redirect_stdout(out):
            code = run.a_command(session, False, checks)
        return code, out.getvalue()

    def test_the_smoke_run_writes_its_record_and_passes_its_check(self):
        code, said = self.a_command()
        self.assertEqual(code, 0)
        rec = json.loads(plan.SMOKE_PATH.read_text())
        self.assertIn("_env", rec)
        self.assertEqual([(r["group"], r["arm"], r["who"]) for r in rec["runs"]],
                         [(g, arm, SPENT) for g in plan.GROUPS for arm in plan.ARMS])
        self.assertLessEqual(sum(len(r["asks"]) for r in rec["runs"]), plan.SMOKE_MOST_ASKS)
        self.assertEqual(rec["system_prompts"], {"logged": texts.system(NAME, True),
                                                 "plain": texts.system(NAME, False)})
        self.assertEqual(list(self.out.glob("*.partial.jsonl")), [])
        self.assertIn("smoke check: PASS", said)
        self.assertFalse([q for q in ACTIONS if q in said])
        self.assertNotIn("COLA_", said)
        self.assertNotIn("notice", said)
        with self.assertRaises(SystemExit):                    # and it is not written over
            self.a_command()

    def test_the_whole_path_of_a_paid_command(self):
        """From the argument to the record, past every refusal: the smoke run, then a
        session of two runs, and the order of the ones after it."""
        real, asked = run.one_run, []
        checks = mock.Mock(blocking_pass=True)
        checks.summary.return_value = {}
        two = [material.Job("right", "right", arm, SPENT, 30) for arm in plan.ARMS]
        jobs = material.jobs_of
        out = io.StringIO()
        with mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch.object(run, "key_check", return_value=(True, "a stand-in")), \
             mock.patch.object(run.gates, "run_all",
                               side_effect=lambda suite: asked.append(suite) or checks), \
             mock.patch.object(run.gates, "report"), \
             mock.patch.object(run, "one_run", lambda job: real(job, live=Live())), \
             mock.patch.object(material, "jobs_of",
                               lambda s: jobs(s) if s == "smoke" else two), \
             contextlib.redirect_stdout(out):
            self.assertEqual(run.main(["--smoke"]), 0)
            self.assertEqual(run.main(["--session", "right"]), 0)
            with self.assertRaises(SystemExit) as cm:
                run.main(["--session", "damaged"])
        self.assertEqual(asked, [True, True])                  # the suite goes with each
        self.assertIn("misread has no record yet", str(cm.exception.code))
        rec = json.loads(plan.session_path("right").read_text())
        self.assertEqual([(r["group"], r["arm"]) for r in rec["runs"]],
                         [("right", "logged"), ("right", "plain")])
        self.assertEqual((rec["window"], rec["size"], rec["asks"]), (500, 10, 2))
        self.assertIn("next session in §8's order: misread", out.getvalue())

    def test_no_run_starts_once_the_money_is_spent(self):
        with mock.patch.object(run, "spent", return_value=F(8)), \
             self.assertRaises(SystemExit) as cm:
            self.a_command()
        self.assertIn("$8 spent", str(cm.exception.code))
        self.assertFalse(plan.SMOKE_PATH.exists())


def smoke_record(**over):
    attempt = {"provider": "DeepInfra", "finish_reason": "stop", "reasoning_tokens": 10,
               "error": None, **over.pop("attempt", {})}
    made = over.pop("made", True)
    rd = {"round": 0, "failed": False,
          "changes": [{"n": 1, "made": made, "kind": None if made else "nothing", "text": None}],
          "answer": {"payload": over.pop("payload", {"changes": [{}]}),
                     "call_attempts": [attempt] + over.pop("more", []), "reasoning": None}}
    asks = over.pop("asks", 3)
    return {"model": plan.MODEL, "provider": plan.PROVIDER, "settings": plan.settings(),
            "system_prompts": run.prompts(),
            "runs": [{"group": g, "arm": arm, "asks": [{"idx": i, "rounds": [rd]}
                                                       for i in range(asks)]}
                     for g in plan.GROUPS for arm in plan.ARMS], **over}


class TestTheSmokeCheck(InAFolder):

    def check(self, record):
        plan.SMOKE_PATH.write_text(json.dumps(record))
        return run.smoke_check()

    def test_it_passes_on_what_section_8_asks(self):
        for asks in (1, 3):                       # 18 first asks at most, and no exact count
            ok, why = self.check(smoke_record(asks=asks))
            self.assertTrue(ok, why)
            self.assertIn("0 refused for the rate", why)
        limited = {"provider": None, "finish_reason": None, "reasoning_tokens": 0,
                   "error": plan.RATE_LIMITED}
        ok, why = self.check(smoke_record(more=[limited]))
        self.assertTrue(ok, why)
        self.assertIn("18 refused for the rate", why)

    def test_what_fails_it(self):
        self.assertFalse(run.smoke_check()[0])                 # no record
        lost, failed = smoke_record(), smoke_record()
        lost["runs"].pop()
        failed["runs"][0]["asks"][0]["rounds"] = [{"round": 0, "failed": True, "changes": [],
                                                   "answer": {"payload": None,
                                                              "call_attempts": []}}]
        for name, record in (
                ("another provider", smoke_record(attempt={"provider": "Baidu"})),
                ("no reasoning", smoke_record(attempt={"reasoning_tokens": 0})),
                ("cut off", smoke_record(attempt={"finish_reason": "length"})),
                ("no list", smoke_record(payload={"cambios": []})),
                ("an empty object", smoke_record(payload={})),
                ("nothing made", smoke_record(made=False)),
                ("too many asks", smoke_record(asks=4)), ("a run asked nothing",
                                                          smoke_record(asks=0)),
                ("another request", smoke_record(settings={"max_tokens": 16000})),
                ("another model", smoke_record(model="tencent/hy3")),
                ("other texts", smoke_record(system_prompts={})),
                ("a run lost", lost), ("an ask failed", failed)):
            with self.subTest(name):
                self.assertFalse(self.check(record)[0])


class TestTheCommandRefusesInItsOrder(InAFolder):
    """Nothing here builds a client: every refusal comes before the key."""

    def setUp(self):
        super().setUp()
        for where, name in ((run, "key_check"), (run.gates, "run_all")):
            patcher = mock.patch.object(where, name, side_effect=AssertionError(name))
            patcher.start()
            self.addCleanup(patcher.stop)

    def refused(self, argv, gate=SIGNED):
        with mock.patch.object(plan, "gate_signature", return_value=gate), \
             contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as cm:
            run.main(argv)
        return str(cm.exception.code)

    def test_unsigned_it_refuses_first(self):
        self.assertIn("is unsigned", self.refused(["--smoke"], UNSIGNED))
        self.assertIn("is unsigned", self.refused(["--session", "right"], UNSIGNED))

    def test_what_a_session_needs(self):
        self.assertIn("no smoke record", self.refused(["--session", "right"]))
        with mock.patch.object(run, "smoke_check", return_value=(True, "ok")):
            self.assertIn("right has no record yet", self.refused(["--session", "misread"]))

    def test_a_record_already_there_stops_it_before_the_checks(self):
        plan.SMOKE_PATH.write_text("{}")
        self.assertIn("smoke.json", self.refused(["--smoke"]))

    def test_the_scorer_refuses_too(self):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             self.assertRaises(SystemExit) as cm:
            score.main([])
        self.assertIn("is unsigned", str(cm.exception.code))
        with self.assertRaises(SystemExit) as cm:              # rule C
            score.score()
        self.assertIn("right has no record", str(cm.exception.code))


# ---------------------------------------------------------------------------
# The scorer
# ---------------------------------------------------------------------------

class TestTheScorerWhole(InAFolder):
    """Three groups of one spent policy, from the stand-in's answers to the record,
    with an empty object and a rule the DSL refuses among them."""

    def test_from_the_answers_to_the_readings(self):
        whos = [SPENT]
        jobs = {g: [material.Job(g, g, arm, SPENT, 30) for arm in plan.ARMS] for g in plan.GROUPS}
        records = {g: {"runs": [run.one_run(j, live=Live(odd=True)) for j in jobs[g]]}
                   for g in plan.GROUPS}
        every = score.played(records, jobs, whos)
        whole = M.traffic().total
        for g in plan.GROUPS:
            (b,) = every[g][score.UNTOUCHED]
            for arm in (*plan.ARMS, *plan.FREE):
                (x,) = every[g][arm]
                with self.subTest((g, arm)):
                    self.assertEqual(
                        x["traffic"] - b["traffic"], x["repaired_there"] + x["repaired_elsewhere"]
                        - x["broke_there"] - x["broke_elsewhere"])
                    self.assertEqual(len(x["learnt"]), 11)
                    self.assertEqual(x["learnt"][-1], x["right_there"])
                    self.assertLessEqual(x["right_there"], b["there"])
            self.assertEqual(b["follower"] + (b["there"] if g == "misread" else 0), whole)
            (m,) = every[g]["plain"]
            self.assertEqual(m["changes"]["invalid"], m["changes"]["rounds"] - 1)
            self.assertEqual(m["changes"]["failed"], 0)
            self.assertEqual(m["second_asks"], 1)              # after the empty object
        readings = score.readings(every, whos)
        self.assertEqual(set(readings["groups"]["right"]),
                         {score.UNTOUCHED, *plan.ARMS, *plan.FREE})
        for g in plan.GROUPS:
            (w,) = readings["left_wrong"][g]["logged"]
            self.assertIn(w["better"], plan.BOTH)
            self.assertLessEqual(w["both"], min(w["it"], w["model"]))
        self.assertEqual(list(readings["by_kind"]["right"]), ["out"])
        json.dumps({"runs": score.kept(every), "readings": readings,
                    "bill": score.bill(records["right"])})
        early = score.played({**records, "misread": None}, jobs, whos)
        self.assertIsNone(early["misread"]["logged"])
        self.assertIsNone(score.wins(early, "MD-c"))
        self.assertIsNone(score.wins(early, "MD-g"))
        self.assertIsNotNone(score.wins(early, "MD-a"))
        score.readings(early, whos)


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def row(self, name, n):
        return score.adjudicate(name, [True] * n + [False] * (20 - n))

    def test_each_line_and_its_thin_label(self):
        for name, line in plan.LINES.items():
            for n, verdict, thin in ((line + 1, "holds", False), (line, "holds", True),
                                     (line - 1, "refuted", True), (line - 2, "refuted", False)):
                with self.subTest((name, n)):
                    r = self.row(name, n)
                    self.assertEqual((r["count"], r["verdict"], r["thin"], r["line"], r["share"]),
                                     (n, verdict, thin, line, n / 20))

    def test_a_row_with_no_value(self):
        for won in (None, [True] * 19):
            r = score.adjudicate("MD-c", won)
            self.assertEqual((r["verdict"], r["count"], r["thin"]), ("unadjudicable", None, None))
            self.assertEqual(PT.verdict(r), PT.NONE)

    def test_the_prose_test_reads_the_rows(self):
        self.assertEqual(PT.verdict(self.row("MD-b", 15)), PT.HOLDS)
        self.assertEqual(PT.verdict(self.row("MD-e", 16)), PT.REFUTED)
        self.assertTrue(PT.thin_of(self.row("MD-e", 16)))
        self.assertEqual({PT.thread_of(r) for r in plan.ROWS}, {"MD"})
        self.assertTrue(all(PT.ROW.fullmatch(r) for r in plan.ROWS))

    def runs(self, **traffic):
        """Three groups of one policy in which every arm ends at the traffic given."""
        at = {"untouched": 5, "checked": 7, "checked_window": 8, "told": 1, "window": 1,
              "table": 1, "logged": 9, "plain": 9, **traffic}
        return {g: {arm: [{"traffic": x}] for arm, x in at.items()} for g in plan.GROUPS}

    def test_above_the_better_of_both_and_a_tie_counts_against(self):
        for logged, both, alone in ((9, True, True), (8, False, True), (7, False, True),
                                    (5, False, False)):
            every = self.runs(logged=logged)
            self.assertEqual(score.wins(every, "MD-a"), [both], logged)
            self.assertEqual(score.wins(every, "MD-d"), [alone], logged)
        self.assertEqual(score.wins(self.runs(logged=8, checked_window=2), "MD-b"), [True])
        self.assertEqual(score.wins(self.runs(plain=8), "MD-f"), [False])

    def test_what_the_log_adds_is_summed_over_the_groups(self):
        every = self.runs()
        self.assertEqual((score.log_adds(every), score.wins(every, "MD-g")), ([0], [False]))
        every["right"]["logged"] = [{"traffic": 12}]
        every["misread"]["logged"] = [{"traffic": 7}]
        self.assertEqual((score.log_adds(every), score.wins(every, "MD-g")), ([1], [True]))
        every["damaged"]["plain"] = None
        self.assertIsNone(score.wins(every, "MD-g"))


class TestTheChecks(unittest.TestCase):

    def test_no_check_plays_an_arm_on_a_new_policy(self):
        jobs = gates.jobs()
        self.assertEqual(len(set(jobs)), len(jobs))
        for what, args in jobs:
            if what == "recorded":
                self.assertIn(args[0], MP.SESSIONS)
            else:
                self.assertRegex(args[0], r"^edit/\d+$")
        kinds = [material.kind_of(w) for w in gates.ONE_A_KIND]
        self.assertEqual(tuple(kinds), plan.KINDS)
        self.assertEqual(sum(w == "recorded" for w, _ in jobs), 120)
        self.assertEqual(sum(w == "served" for w, _ in jobs), 60)

    def test_the_models_path_names_no_truth(self):
        self.assertEqual(gates.MODEL_PATH, (REPO / "model_drift/texts.py",
                                            REPO / "model_drift/loop.py"))
        for path in gates.MODEL_PATH:
            self.assertEqual(gates.leaked(path), [], path.name)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.py"
            p.write_text('def f(r, group):\n    return r["truth"], r["misread"]\n')
            self.assertEqual(gates.leaked(p), ["group", "misread", "truth"])

    def test_what_the_models_path_imports(self):
        def imported(name):
            out = set()
            for n in ast.walk(ast.parse((REPO / "model_drift" / name).read_text())):
                if isinstance(n, ast.Import):
                    out |= {a.name for a in n.names}
                elif isinstance(n, ast.ImportFrom):
                    out.add("." * n.level + (n.module or ""))
            return out - {"__future__", "typing", "json", "dataclasses"}
        self.assertEqual(imported("texts.py"),
                         {"edit.lists", "harness.domain", "model_edit", "model_edit.texts"})
        self.assertEqual(imported("loop.py"), {
            "authorship.run", "drift", "edit.editor", "edit.lists", "model_edit",
            "model_edit.loop", "selfcheck.check", ".", ".texts"})

    def test_a_message_that_says_more_is_caught(self):
        real = gates.a_message
        with mock.patch.object(material, "new_policies", list):
            self.assertEqual(gates.gate_lists()[0], [])
            for extra in (T1, "la politica de damaged", "otra linea"):
                with self.subTest(extra), mock.patch.object(
                        gates, "a_message", lambda f, logged: {
                            k: v + "\n" + extra for k, v in real(f, logged).items()}):
                    self.assertTrue(gates.gate_lists()[0])

    def test_the_loop_check_asks_for_every_path(self):
        out = {"problems": [], "runs": 1, "notices": 1, "refused": gates.Counter(), "made": 0,
               "failed": 0, "again": 0, "rows": 0, "taken_out": 0, "capped": 0}
        self.assertEqual(len(gates.gate_loop({("random", ("edit/1",)): out})["problems"]), 9)
        full = {**out, "refused": gates.Counter(gates.KINDS_REFUSED), "taken_out": 1, "again": 1,
                "failed": 1, "capped": 1}
        self.assertTrue(gates.gate_loop({("random", ("edit/1",)): full})["passes"])
        self.assertFalse(gates.gate_loop({("random", ("edit/1",)): {
            **full, "problems": ["x"]}})["passes"])

    def test_the_one_change_that_undoes_the_policys(self):
        """`MD-g3`'s, where a rule was left out."""
        for arm in plan.ARMS:
            self.assertEqual(gates.undone(SPENT, arm)["problems"], [])

    def test_an_edit_written_as_a_change(self):
        """`MD-g3`'s serving of `checked_window`, on one of its thirty lists."""
        self.assertEqual(gates.served(SPENT, "right", "logged")["problems"], [])

    def test_the_pool_is_edits(self):
        self.assertIs(gates.ER, ER)


if __name__ == "__main__":
    unittest.main()
