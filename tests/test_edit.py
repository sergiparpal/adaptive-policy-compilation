"""
PLAN_EDIT.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, §1's counts and §7's and §8's digests, so that moving
    one after a figure exists is visible in a diff; and that the channel's and
    the generator's are imported.
  * The gate: it reads every signature line, and the stage exits on an unsigned
    plan before it measures, builds or writes anything.
  * Boxes: what a ticket widens, with the values between on an ordered
    attribute, and how two rules lie against each other.
  * What a list decides, held to a fresh rung 2 engine at every point: lists
    built by hand and seeded ones, refused cycles among them.
  * The edit on lists of three rules: widening, moving, keeping, remembering,
    the row on top, the queues discarded where no queue is named, the notice an
    undecided ticket always draws, `table`, and `undo` with its three steps.
  * The material: the traffic against the sampling distribution, the ways to
    damage a rule, a damage undone, the reviewers' beliefs, and §7's digests.
  * What is read of a run, and that each thing that must hold is caught when it
    does not.
  * The checks: that none of their runs starts from one of the twenty policies,
    the plain version of the edit on lists built by hand, and `edit/editor.py`
    naming no truth and importing nothing that knows it.
  * The verdicts at their edges, the thin label both ways, the record's rows as
    `tests/test_prose_tables.py` reads them, and the stage stopping before the
    twenty policies when the rehearsal gives another digest.

**No test here runs an arm on one of the twenty policies, and none pins a
figure of the plan.**
"""

from __future__ import annotations

import ast
import json
import random
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from channel import plan as CP
from edit import editor, gates, material, plan, runs, score
from edit.lists import (APART, AROUND, CROSS, INSIDE, WHOLE, Rule, beaten_by, box_of, case_of,
                        from_answer, as_answer, holds, queue_at, relation, ticket_of, values,
                        widened)
from erring import score as ES
from harness import domain
from harness.domain import ACTIONS, ATTRIBUTES, DOMAINS, Case, generate_corpus
from harness.dsl import Condition
from sensitivity import generator
from tests import test_prose_tables as PT

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
T1, T2, T3, BIL, SEC, AM, ONC, SELF = ACTIONS


def limits(**given):
    """The values each named attribute is allowed; the others are whole."""
    box = list(WHOLE)
    for a, vs in given.items():
        vs = vs if isinstance(vs, (tuple, list, range)) else (vs,)
        box[ATTRIBUTES.index(a)] = sum(1 << DOMAINS[a].index(v) for v in vs)
    return tuple(box)


def rule(queue, **given):
    return Rule(limits(**given), queue)


def ticket(**given):
    return limits(**{**dict(has_security_keyword=False, severity=4, customer_tier="free",
                            product="dashboard", channel="portal", prior_tickets_30d=0,
                            off_hours=False, language="en"), **given})


def channel(*heard, reports=True):
    """A channel of tickets with what the reviewer says of each."""
    return editor.Channel(tuple(t for t, _ in heard), tuple(q for _, q in heard),
                          (reports,) * len(heard))


def play(rules, ch, arm="told"):
    pts = material.points()
    return (editor.table(pts, rules, ch) if arm == "table"
            else editor.run(pts, rules, ch, editor.PARTS[arm]))


def random_rules(rng, n, least=0):
    """`n` rules that limit `least` to three attributes to random values."""
    out = []
    for _ in range(n):
        box = list(WHOLE)
        for i in rng.sample(range(8), rng.randint(least, 3)):
            size = len(DOMAINS[ATTRIBUTES[i]])
            box[i] = sum(1 << v for v in rng.sample(range(size), rng.randint(1, size - 1)))
        out.append(Rule(tuple(box), rng.choice(ACTIONS)))
    return tuple(out)


def named(rules, t):
    return queue_at(material.points().decide(rules), material.points().mask(t))


def engine_decides(rules):
    d = material.points().decide(rules)
    return runs.in_engine(rules) == (d.by_queue, d.conflict, d.unmatched)


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual((plan.PLAN, plan.OUT, plan.SCORE_PATH, plan.MIN_SIGNATURES),
                         (Path("PLAN_EDIT.md"), Path("results_edit"),
                          Path("results_edit/score.json"), 1))

    def test_the_material(self):
        self.assertEqual(plan.POLICIES, 20)
        self.assertIs(plan.RHO, generator.RHO_HIDDEN)
        self.assertEqual(plan.KINDS, ("out", "cut", "wide", "queue", "moved"))
        self.assertEqual(plan.LEVELS, ("out", "cut", "wide", "queue", "moved", 3, 6))
        self.assertEqual((plan.MANY, plan.STEPS, plan.LEAST_GAP), ((3, 6), (1, 2, 3), F(1, 100)))
        self.assertEqual(plan.REHEARSED, {"out": 4, "cut": 4, "wide": 4, "queue": 4, "moved": 4,
                                          3: 20, 6: 20})
        self.assertEqual(len(material.stage_bases()), 140)
        self.assertEqual(len(material.rehearsal_bases()), 60)

    def test_the_seeds(self):
        self.assertEqual(plan.POLICY_SEED.format(i=7), "PLAN_EDIT/policy/7")
        self.assertEqual(plan.DAMAGE_SEED.format(who="hidden/0", level="out"),
                         "PLAN_EDIT/damage/hidden/0/out")
        self.assertEqual(material.reviewer_seed(3, 6, 1, F(1, 100)),
                         "PLAN_EDIT/reviewer/3/6/1/1/100")
        self.assertEqual(material.reviewer_seed("deepseek/C2:1", None, 2, F(1, 20)),
                         "PLAN_EDIT/reviewer/deepseek/C2:1/2/1/20")

    def test_the_channel_is_plan_channels(self):
        self.assertEqual(plan.DRAWS, ("r1", "r2", "r3"))
        self.assertIs(plan.COVERAGE, CP.COVERAGE["c"])
        self.assertEqual((plan.COVERAGE, plan.N, plan.SEED), (F(1, 2), 2000, 17))
        self.assertEqual(tuple(CP.draws_digest(r) for r in plan.DRAWS), plan.DRAWS_SHA16)

    def test_the_arms(self):
        self.assertEqual(plan.ARMS, ("told", "priorities", "no_keep", "no_memory", "neither",
                                     "errs_100", "errs_20", "only_wrong", "table", "undo"))
        self.assertEqual(plan.RATES, (F(1, 100), F(1, 20)))
        self.assertEqual(plan.ERRS, {"errs_100": F(1, 100), "errs_20": F(1, 20)})
        self.assertEqual(tuple(editor.PARTS), plan.ARMS[:-2])
        whole = editor.Parts()
        self.assertEqual(whole, (True, True, True, True))
        self.assertEqual({a: {f for f in whole._fields if not getattr(p, f)}
                          for a, p in editor.PARTS.items()},
                         {"told": set(), "priorities": {"widens"}, "no_keep": {"keeps"},
                          "no_memory": {"remembers"}, "neither": {"keeps", "remembers"},
                          "errs_100": set(), "errs_20": set(), "only_wrong": {"named"}})
        self.assertEqual(runs.EVERY_ARM, (*plan.ARMS, "table_errs_100", "table_errs_20"))

    def test_the_lines(self):
        self.assertEqual(plan.LINES, {"ED-a": F(4, 5), "ED-b": F(9, 10), "ED-c": F(1, 2),
                                      "ED-d": F(1, 100), "ED-e": F(1, 100), "ED-f": F(9, 10),
                                      "ED-g": F(1, 100)})
        self.assertEqual((plan.EASY_GAP, plan.ROW_MANY), (F(1, 2), 6))

    def test_the_digests(self):
        self.assertEqual(
            (plan.POLICIES_SHA, plan.BASES_SHA, plan.REHEARSED_SHA,
             plan.COMPILES_OUTCOMES_SHA, plan.REHEARSAL_OUTCOMES_SHA),
            ("b30de136429161efb52926a7fcb8f7fda9eac3cee4527516403d0f7c1ef92c8c",
             "2fd67220513902c1330d7e108950166f5eadd6ae0ef1c0261da4c96d867eb16b",
             "26954326ee516ba5069d1e1376cb0de412b7535c41d7baba3d24ff58d640989f",
             "5f2711aede1f6f2a3533c0a9084aba193210a8a565098172c20bc883545cdbbe",
             "2e69684a7d0c9877061c9db8abda24e86f37371d3ec23c4195b141620de07f93"))
        self.assertEqual(plan.DRAWS_SHA16,
                         ("1347b9525a1e06a3", "e81548d721b99577", "1f60e3d5e68553d4"))

    def test_section_1s_counts(self):
        self.assertEqual(material.sha(plan.COUNTED),
                         "6c4ccd147e9eaae577902bf4e5d47f2bdb75282f724b5e084f26a92e45f402cd")
        self.assertEqual(set(plan.COUNTED["bases"]), {*map(str, plan.LEVELS), "one damage"})

    def test_the_recorded_compiles(self):
        self.assertEqual(list(plan.COMPILES),
                         ["deepseek/C2:1", "deepseek/C2:5", "at_once:A_0:2", "at_once:A_0:3"])
        self.assertEqual(set(plan.COMPILES), set(plan.COMPILES_TOLD))
        for path in {*plan.COMPILES.values(), *plan.COMPILE_RECORDS}:
            self.assertTrue((REPO / path).is_file(), path)


class TestTheGateCountsEverySignature(unittest.TestCase):

    def gate(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            if text is not None:
                p.write_text(text)
            return plan.gate_signature(p)

    def test_no_plan_no_pass(self):
        self.assertFalse(self.gate(None)["passes"])

    def test_the_drafted_line_does_not_pass(self):
        self.assertFalse(self.gate(
            "**Signed by Sergi: ________________ (date: __________)**\n")["passes"])

    def test_one_signed_line_passes(self):
        self.assertTrue(self.gate(
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-17)**\n")["passes"])

    def test_a_blank_line_beside_a_signed_one_does_not_pass(self):
        self.assertFalse(self.gate(
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-17)**\n"
            "**Signed by Sergi: ________________ (date: __________)**\n")["passes"])

    def test_refuse_unsigned_exits(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            p.write_text("**Signed by Sergi: ______ (date: ______)**\n")
            with self.assertRaises(SystemExit):
                plan.refuse_unsigned("a test", p)

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature()["found"], 1)


class TestBoxes(unittest.TestCase):

    def test_conditions_become_the_values_they_leave(self):
        box = box_of([Condition("severity", "lte", 2), Condition("prior_tickets_30d", "gte", 5),
                      Condition("product", "neq", "api")])
        self.assertEqual(values(box), [
            ["severity", [1, 2]], ["product", ["dashboard", "billing", "mobile", "integrations"]],
            ["prior_tickets_30d", list(range(5, 21))]])
        self.assertEqual(box_of([Condition("severity", "gte", 1)]), WHOLE)

    def test_a_ticket_is_a_box_of_one_value_each(self):
        case = Case(True, 3, "pro", "api", "chat", 20, True, "pt")
        t = ticket_of(case)
        self.assertEqual([len(vs) for _, vs in values(t)], [1] * 8)
        self.assertEqual(case_of(t), case)
        self.assertTrue(holds(limits(severity=(2, 3)), t))
        self.assertFalse(holds(limits(severity=(1, 2)), t))

    def test_widening_gains_the_value_and_on_an_ordered_attribute_those_between(self):
        for had, gains, got in (((1,), 3, (1, 2, 3)), ((3, 4), 1, WHOLE[1]),
                                ((1, 2), 2, (1, 2)), ((1, 4), 2, (1, 2, 4))):
            with self.subTest(had=had, gains=gains):
                box, n = widened(limits(severity=had), ticket(severity=gains))
                self.assertEqual(box, limits(severity=got) if isinstance(got, tuple) else WHOLE)
                self.assertEqual(n, int(gains not in had))
        box, n = widened(limits(prior_tickets_30d=range(8, 21), product="api", off_hours=True),
                         ticket(prior_tickets_30d=5, product="mobile"))
        self.assertEqual((values(box), n), ([["product", ["api", "mobile"]],
                                             ["prior_tickets_30d", list(range(5, 21))]], 3))

    def test_how_two_rules_lie(self):
        a, b = limits(severity=(1, 2)), limits(severity=(1, 2), product="api")
        self.assertEqual((relation(b, a), relation(a, b)), (INSIDE, AROUND))
        self.assertEqual(relation(a, limits(product="api")), CROSS)
        self.assertEqual(relation(a, a), CROSS)          # the same region: neither is inside
        self.assertEqual(relation(a, limits(severity=3)), APART)


class TestWhatAListDecides(unittest.TestCase):

    def test_the_first_match_where_nothing_later_is_inside(self):
        rules = (rule(BIL, product="billing"), rule(AM, customer_tier="enterprise"), rule(T1))
        self.assertIsNone(beaten_by(rules))
        self.assertEqual([named(rules, ticket(product="billing", customer_tier="enterprise")),
                          named(rules, ticket(customer_tier="enterprise")), named(rules, ticket())],
                         [BIL, AM, T1])
        self.assertTrue(engine_decides(rules))

    def test_a_rule_inside_another_wins_wherever_it_stands(self):
        rules = (rule(T1), rule(BIL, product="billing"))
        self.assertEqual(beaten_by(rules), [[1], []])
        self.assertEqual(named(rules, ticket(product="billing")), BIL)
        self.assertTrue(engine_decides(rules))

    def test_a_refused_cycle_leaves_a_conflict(self):
        """The last rule lies inside the first, which beats the second, which
        beats the third. The third's win over the last would close a cycle, so
        nothing orders the two where the second does not match."""
        rules = (rule(T2, severity=(1, 2)), rule(BIL, product="billing"),
                 rule(T2, customer_tier="enterprise"), rule(SEC, severity=(1, 2), product="api"))
        self.assertEqual(beaten_by(rules), [[3], [0], [1], []])
        pts = material.points()
        d, t = pts.decide(rules), ticket(severity=1, customer_tier="enterprise", product="api")
        self.assertTrue(d.conflict & pts.mask(t))
        self.assertIsNone(queue_at(d, pts.mask(t)))
        self.assertEqual(d.conflict, pts.mask(limits(severity=(1, 2), product="api",
                                                     customer_tier="enterprise")))
        self.assertTrue(engine_decides(rules))

    def test_seeded_lists_are_decided_as_the_engine_decides_them(self):
        rng = random.Random("tests/test_edit/lists")
        cycles = 0
        for _ in range(8):
            rules = random_rules(rng, rng.randint(6, 14))
            got = beaten_by(rules)
            crossing = sum(relation(a.box, b.box) == CROSS and a.queue != b.queue
                           for i, a in enumerate(rules) for b in rules[i + 1:])
            inside = sum(relation(a.box, b.box) in (INSIDE, AROUND)
                         for i, a in enumerate(rules) for b in rules[i + 1:])
            cycles += got is not None and sum(map(len, got)) < crossing + inside
            self.assertTrue(engine_decides(rules))
        self.assertGreater(cycles, 0)                    # some of them had a cycle to refuse

    def test_a_conflict_and_no_rule_are_decided_otherwise_than_each_other(self):
        pts = material.points()
        none = pts.decide(())
        self.assertEqual((none.unmatched, pts.otherwise(none, none)), (pts.all, 0))
        clash = none._replace(conflict=pts.all, unmatched=0)
        self.assertEqual(pts.otherwise(none, clash), pts.n)
        half = pts.decide((rule(SEC, has_security_keyword=True),))
        self.assertEqual(pts.otherwise(none, half), pts.n // 2)

    def test_a_list_written_as_an_answer_comes_back(self):
        rules = (rule(BIL, product=("billing", "api"), severity=2), rule(T1))
        self.assertEqual(from_answer(as_answer(rules), material.points().space)[0], rules)


class TestTheEdit(unittest.TestCase):
    """Every list here is three or four rules, over the tree's own attributes."""

    def test_a_rule_too_narrow_is_widened_and_priorities_adds_a_row(self):
        rules = (rule(T3, product="api"), rule(T1))
        t = ticket(product="mobile")
        got = play(rules, channel((t, T3)))
        self.assertEqual(got.rules, (rule(T3, product=("api", "mobile")), rule(T1)))
        self.assertEqual([(s.arrival, s.decided, s.did, s.widened, s.tried) for s in got.steps],
                         [(0, T1, "edit", 1, 2)])
        self.assertEqual(got.served, [T1])
        self.assertTrue(engine_decides(got.rules))
        got = play(rules, channel((t, T3)), "priorities")
        self.assertEqual(got.rules, (Rule(t, T3), *rules))
        self.assertEqual([(s.did, s.tried) for s in got.steps], [("row", 0)])

    def test_a_rule_out_of_place_goes_directly_above_the_one_that_decided(self):
        a, b = rule(BIL, product="billing"), rule(AM, customer_tier="enterprise")
        top, last = rule(SEC, has_security_keyword=True), rule(T1)
        t = ticket(product="billing", customer_tier="enterprise")
        for arm in ("told", "priorities"):
            got = play((top, a, b, last), channel((t, AM)), arm)
            self.assertEqual(got.rules, (top, b, a, last))
            self.assertEqual([(s.did, s.widened, s.tried) for s in got.steps], [("edit", 0, 1)])

    def test_keeping_takes_the_edit_that_changes_fewest_decisions(self):
        broad = rule(T3, severity=(1, 2))
        narrow = rule(T3, severity=(1, 2), product="api", channel="phone")
        rules = (broad, narrow, rule(T1))
        t = ticket(severity=3, product="api", channel="phone")
        told = play(rules, channel((t, T3)))
        self.assertEqual(told.rules[0], broad)
        self.assertEqual(told.rules[1],
                         rule(T3, severity=(1, 2, 3), product="api", channel="phone"))
        self.assertEqual([(s.widened, s.tried, s.moved) for s in told.steps], [(1, 4, True)])
        first = play(rules, channel((t, T3)), "no_keep")     # the earliest rule, above the owner
        self.assertEqual(first.rules, (narrow, rule(T3, severity=(1, 2, 3)), rule(T1)))
        self.assertEqual([(s.widened, s.tried, s.moved) for s in first.steps], [(1, 1, False)])

    def test_remembering_holds_back_an_edit_that_breaks_an_earlier_ticket(self):
        a, b = rule(BIL, product="billing"), rule(AM, customer_tier="enterprise")
        both = dict(product="billing", customer_tier="enterprise")
        first, second = ticket(**both), ticket(**both, off_hours=True)
        heard = channel((first, BIL), (second, AM))
        told = play((b, a, rule(T1)), heard)
        self.assertEqual(told.rules, (Rule(second, AM), a, b, rule(T1)))
        self.assertEqual([s.did for s in told.steps], ["edit", "row"])
        self.assertEqual((named(told.rules, first), named(told.rules, second)), (BIL, AM))
        forgets = play((b, a, rule(T1)), heard, "no_memory")
        self.assertEqual(forgets.rules, (b, a, rule(T1)))
        self.assertEqual(named(forgets.rules, first), AM)

    def test_above_does_nothing_where_the_rule_that_decided_lies_inside(self):
        inner = rule(SEC, has_security_keyword=True, severity=1)
        rules = (inner, rule(T2, severity=2), rule(T1))
        t = ticket(has_security_keyword=True, severity=1)
        got = play(rules, channel((t, T2)))
        self.assertEqual([(s.did, s.tried, s.idle) for s in got.steps], [("row", 2, 1)])
        self.assertEqual(named(got.rules, t), T2)

    def test_told_only_wrong_it_discards_what_was_decided_and_adds_no_row(self):
        rules = (rule(BIL, product="billing"), rule(T3, product="api"), rule(T1))
        t = ticket(product="mobile")                     # its queue is none of the list's
        got = play(rules, channel(*[(t, SELF)] * 4), "only_wrong")
        self.assertEqual([s.did for s in got.steps], ["edit", "edit", "nothing", "nothing"])
        self.assertEqual([s.decided for s in got.steps], [T1, BIL, T3, T3])
        self.assertEqual(got.served, [T1, BIL, T3, T3])
        self.assertEqual(len(got.rules), 3)

    def test_an_undecided_ticket_is_always_referred_and_a_wrong_one_only_if_reported(self):
        rules = (rule(BIL, product="billing"),)
        unmatched, wrong = ticket(product="api"), ticket(product="billing")
        got = play(rules, channel((wrong, T3), (unmatched, T3), reports=False))
        self.assertEqual([(s.arrival, s.decided, s.did) for s in got.steps], [(1, None, "row")])
        got = play(rules, channel((wrong, BIL)))
        self.assertEqual((got.steps, got.rules), ([], rules))

    def test_where_the_list_decided_nothing_only_wrong_discards_nothing(self):
        t = ticket(product="api")
        got = play((rule(BIL, product="billing"),), channel((t, T3), (t, T3)), "only_wrong")
        self.assertEqual([(s.decided, s.did) for s in got.steps],
                         [(None, "edit"), (BIL, "nothing")])
        self.assertEqual(got.rules, (rule(BIL, product=("billing", "api")),))

    def test_table_puts_rows_on_top_and_changes_nothing_else(self):
        rules = (rule(BIL, product="billing"), rule(T1))
        one, two = ticket(product="api"), ticket(product="billing", severity=1)
        got = play(rules, channel((one, T3), (two, ONC), (one, T3), (two, ONC)), "table")
        self.assertEqual(got.rules, (Rule(two, ONC), Rule(one, T3), *rules))
        self.assertEqual(got.served, [T1, BIL, T3, ONC])
        self.assertEqual([(s.arrival, s.did) for s in got.steps], [(0, "row"), (1, "row")])
        pts = material.points()
        self.assertEqual(pts.otherwise(pts.decide(rules), got.final), 2)
        self.assertTrue(engine_decides(got.rules))

    def test_undo_undoes_the_damage_that_alone_puts_the_ticket_right(self):
        base, whole = hand_base()
        t = ticket(product="billing", customer_tier="pro")
        got = editor.undo(material.points(), base, channel((t, BIL)))
        self.assertEqual([(s.did, s.widened, s.tried) for s in got.steps], [("undone", 1, 3)])
        self.assertEqual(got.rules, (base.rules[0], base.rules[1], whole[0], whole[3]))

    def test_undo_undoes_every_damage_that_holds_the_ticket_where_none_is_enough(self):
        base, whole = hand_base()
        t = ticket(product="billing", severity=1, channel="phone")
        got = editor.undo(material.points(), base, channel((t, BIL)))
        self.assertEqual([(s.widened, s.tried) for s in got.steps], [(3, 4)])
        self.assertEqual(got.rules, whole)

    def test_undo_raises_where_the_policy_itself_is_not_what_the_notice_says(self):
        base, _ = hand_base()
        with self.assertRaises(RuntimeError):
            editor.undo(material.points(), base, channel((ticket(), SELF)))


def hand_base():
    """A policy of four rules, damaged three times: the second and the third go
    above the first, and the first is left out. With its damages undone it is the
    policy again."""
    whole = (rule(BIL, product="billing"), rule(T3, severity=1), rule(T2, channel="phone"),
             rule(T1))
    placed = [material.Placed(F(i), f"H{i}", r) for i, r in enumerate(whole)]
    up = placed[1]._replace(key=F(-1)), placed[2]._replace(key=F(-2))
    damages = (material.Damage("moved", placed[1], up[0]),
               material.Damage("moved", placed[2], up[1]),
               material.Damage("out", placed[0], None))
    return material.Base("hand", 3, (up[1], up[0], placed[3]), damages, 0), whole


class TestTheMaterial(unittest.TestCase):

    def test_the_traffic_is_the_sampling_distribution(self):
        t, pts = material.traffic(), material.points()
        self.assertEqual(t.share(pts.all), 1)
        for a in ATTRIBUTES:
            weights = domain._PRIOR_WEIGHTS if a == "prior_tickets_30d" else domain._WEIGHTS[a]
            for v, w in zip(DOMAINS[a], weights):
                self.assertAlmostEqual(float(t.share(pts.mask(limits(**{a: v})))),
                                       w / sum(weights), places=12)
        self.assertEqual(t.share(pts.mask(limits(has_security_keyword=True))), F(3, 100))
        self.assertEqual(t.share(pts.mask(limits(severity=(1, 2), customer_tier="enterprise"))),
                         F(1, 4) * F(1, 20))
        one = ticket(prior_tickets_30d=20)
        self.assertEqual(t.share(pts.mask(one)) * 20 ** 20,
                         t.share(pts.mask(ticket())) * 17 ** 20)

    def test_the_arrivals_are_the_frozen_corpus(self):
        self.assertEqual([case_of(t) for t in material.arrivals()],
                         generate_corpus(2000, seed=17))

    def test_the_ways_to_narrow(self):
        box = limits(prior_tickets_30d=range(5, 21))
        self.assertEqual([b for b in material.cuts(box) if b[5] != box[5]],
                         [limits(prior_tickets_30d=range(5 + n, 21)) for n in (1, 2, 3)])
        self.assertEqual([values(b)[0] for b in material.cuts(limits(product=("api", "mobile")))
                          if values(b)[0][0] == "product" and len(values(b)) == 1],
                         [["product", ["mobile"]], ["product", ["api"]]])
        one = material.cuts(limits(severity=2))
        self.assertTrue(all(b[1] == limits(severity=2)[1] for b in one))      # it gives none up
        self.assertEqual(len(one), sum(i != 1 for i, _ in material.vocabulary()))

    def test_the_ways_to_widen(self):
        got = material.wides(limits(severity=(1, 2), product="api"))
        self.assertEqual(got, [
            limits(product="api"), limits(severity=(1, 2, 3), product="api"),
            limits(severity=(1, 2)),
            *[limits(severity=(1, 2), product=("api", p))
              for p in ("dashboard", "billing", "mobile", "integrations")]])
        self.assertEqual(material.wides(limits(severity=(2, 3, 4))), [])      # its only limit
        self.assertEqual(material.wides(WHOLE), [])

    def test_the_other_queues_and_the_other_places(self):
        placed = tuple(material.Placed(F(i), f"H{i}", r) for i, r in enumerate(
            (rule(BIL, product="billing"), rule(T3, severity=1), rule(T1))))
        self.assertEqual(material.options("out", placed, placed[1]), [None])
        self.assertEqual([o.rule.queue for o in material.options("queue", placed, placed[1])],
                         [q for q in ACTIONS if q != T3])
        self.assertEqual([[o.key for o in material.options("moved", placed, p)] for p in placed],
                         [[F(3, 2), F(5, 2)], [F(-1, 2), F(5, 2)], [F(-1, 2), F(1, 2)]])
        with self.assertRaises(ValueError):
            material.options("lost", placed, placed[1])

    def test_a_damage_undone_goes_back_to_its_place(self):
        base, whole = hand_base()
        self.assertEqual(base.rules_of(base.undone(base.placed, base.damages)), whole)
        self.assertEqual([p.key for p in base.undone(base.placed, base.damages[2:])],
                         [F(-2), F(-1), F(0), F(3)])
        # A rule moved to the very place another had stays above it.
        a, b, c = (material.Placed(F(i), f"H{i}", rule(q)) for i, q in enumerate((BIL, T3, T1)))
        moved = a._replace(key=F(1))
        got = material.Base.undone((moved, c), [material.Damage("out", b, None)])
        self.assertEqual([p.name for p in got], ["H0", "H1", "H2"])

    def test_section_7s_digests(self):
        self.assertEqual(gates.digests(), gates.EXPECTED)

    def test_the_hidden_policy_comes_through_the_family(self):
        p = material.hidden()
        self.assertIs(material.policy_of("hidden/3"), p)
        self.assertIs(material.policy_of("deepseek/C2:1"), p)
        self.assertEqual(material.points().decide(p.rules).by_queue, p.truth)
        self.assertEqual(len(p.rules), 29)
        for i in (-1, 20):
            with self.assertRaises(ValueError):
                material.policy(i)

    def test_what_a_list_has_wrong(self):
        pts = material.points()
        policy = material.Policy("hand", ("A", "B", "C"), (), pts.decide(
            (rule(SEC, has_security_keyword=True), rule(BIL, product="billing"),
             rule(T1, off_hours=True), rule(T2))).by_queue)
        rules = (rule(BIL, product="billing"), rule(SEC, has_security_keyword=True),
                 rule(T2, off_hours=False))
        d = pts.decide(rules)
        none, absent, beaten = material.lost(rules, d, policy)
        self.assertEqual(none, pts.mask(limits(has_security_keyword=False, off_hours=True))
                         & ~pts.mask(limits(product="billing")))
        self.assertEqual(absent, 0)
        self.assertEqual(beaten, pts.mask(limits(has_security_keyword=True, product="billing")))
        agreed = material.agreed(d, policy)
        self.assertEqual(agreed | none | absent | beaten, pts.all)
        self.assertEqual(agreed & (none | absent | beaten), 0)

    def test_a_reviewer_holds_one_belief_a_ticket(self):
        says = (T1,) * plan.N
        held = material.beliefs(says, "a test", F(1, 20))
        by_ticket = {}
        for t, q in zip(material.arrivals(), held):
            self.assertEqual(by_ticket.setdefault(t, q), q)
        wrong = [q for q in by_ticket.values() if q != T1]
        self.assertTrue(0.03 < len(wrong) / len(by_ticket) < 0.07, len(wrong))
        self.assertEqual(len(set(wrong)), 7)
        self.assertEqual(material.beliefs(says, "a test", F(0)), says)
        rng = random.Random("a test")
        c, p = rng.random(), rng.random()
        self.assertEqual(material.beliefs(says, "a test", F(1))[0], ACTIONS[1 + int(7 * p)])


class TestWhatIsReadOfARun(unittest.TestCase):
    """On one damaged copy of the hidden policy, and never on a generated one."""

    WHERE = ("hidden/0", "cut", 1)

    def setUp(self):
        self.start = runs.start(*self.WHERE[:2])

    def test_what_is_repaired_and_broken_adds_up(self):
        for arm in ("told", "errs_100", "table", "undo"):
            with self.subTest(arm):
                run = runs.play(*self.WHERE, arm)
                m = runs.measured(*self.WHERE, arm, run)
                had = material.traffic().of(self.start.agreed)
                self.assertEqual(m.traffic, had + m.repaired - m.broke)
                self.assertEqual(sum(m.by_error), m.repaired)
                self.assertLessEqual(m.unnoticed, m.broke)
                self.assertEqual(m.notices, len(run.steps))
                self.assertEqual(m.notices, sum(m.edits) + m.rows + m.nothing
                                 + sum(s.did == "undone" for s in run.steps))
                self.assertEqual(m.false > 0, arm == "errs_100")
                self.assertEqual(runs.faults(*self.WHERE, arm, run), [])

    def test_what_must_hold_is_caught_when_it_does_not(self):
        run = runs.play(*self.WHERE, "told")
        other = run._replace(rules=run.rules[:-1])
        self.assertIn("a fresh engine decides its final list otherwise",
                      runs.faults(*self.WHERE, "told", other)[0])
        untouched = run._replace(rules=self.start.rules, final=self.start.decided)
        self.assertIn("noticed tickets end decided otherwise",
                      runs.faults(*self.WHERE, "told", untouched)[0])
        self.assertEqual(runs.faults(*self.WHERE, "no_memory", untouched), [])
        rows = runs.play(*self.WHERE, "table")
        worse = self.start.policy.rules[1:]
        self.assertIn("table broke something", runs.faults(*self.WHERE, "table", rows._replace(
            rules=worse, final=material.points().decide(worse)))[-1])

    def test_the_stages_jobs(self):
        job = (*self.WHERE, "told")
        m, bad = runs.one(job)
        self.assertEqual((m.who, m.level, m.k, m.arm, bad), (*job, []))
        self.assertEqual(m.base, self.WHERE[:2])
        self.assertLess(runs.weight((1, 6, 1, "only_wrong")), runs.weight((1, 6, 1, "told")))


class TestTheChecks(unittest.TestCase):

    def test_no_run_of_theirs_starts_from_one_of_the_twenty(self):
        jobs = gates.jobs()
        self.assertEqual({what for what, _ in jobs}, {"compile", "plain", "whole"})
        self.assertEqual({type(run[0]) for _, run in jobs}, {str})
        self.assertEqual({run[0] for _, run in jobs}, {"hidden/0", *plan.COMPILES})
        self.assertEqual(len(jobs), 4 * 3 * 9 + 7 * (8 + 10))
        self.assertEqual(len(set(jobs)), len(jobs))

    def test_the_counts_are_made_without_any_arm(self):
        """`gate_material` and what it calls name neither the edit nor a run."""
        tree = ast.parse((REPO / "edit/gates.py").read_text())
        funcs = {f.name: f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef)}
        for name in ("of_base", "row_of", "carry", "compiled", "counted", "digests",
                     "gate_material"):
            used = {ast.unparse(n) for n in ast.walk(funcs[name]) if isinstance(n, ast.Attribute)}
            self.assertFalse({x for x in used if x.startswith("editor.")}, name)
            self.assertFalse(used & {"runs.play", "runs.one", "runs.hears"}, name)

    def test_the_plain_version_agrees_on_lists_built_by_hand(self):
        a, b = rule(BIL, product="billing"), rule(AM, customer_tier="enterprise")
        both = dict(product="billing", customer_tier="enterprise")
        lists = (((b, a, rule(T1)), channel((ticket(**both), BIL),
                                            (ticket(**both, off_hours=True), AM))),
                 ((rule(T3, severity=(1, 2)), rule(T3, severity=(1, 2), product="api"), rule(T1)),
                  channel((ticket(severity=4, product="api"), T3), (ticket(severity=3), T3),
                          (ticket(severity=3, channel="chat"), T1))),
                 ((a, b), channel((ticket(), SELF), (ticket(customer_tier="enterprise"), T2))))
        for n, (rules, ch) in enumerate(lists):
            for arm in gates.EDITS:
                with self.subTest(n, arm=arm):
                    plain, heard = gates.plain_run(rules, ch, editor.PARTS[arm], 99)
                    got = play(rules, ch, arm)
                    self.assertEqual(heard, [s.arrival for s in got.steps])
                    self.assertEqual(plain.rules, [({x: frozenset(vs) for x, vs in values(r.box)},
                                                    r.queue) for r in got.rules])

    def test_the_plain_version_agrees_on_random_lists(self):
        """Lists of no policy, heard at random: some leave tickets undecided,
        refuse a cycle or end in conflict, which the copies seldom do."""
        undecided = conflicts = inverted = 0
        for n in range(12):
            rng = random.Random(f"tests/test_edit/plain/{n}")
            rules = random_rules(rng, rng.randint(5, 9), least=1)
            tickets = [tuple(1 << rng.randrange(len(DOMAINS[a])) for a in ATTRIBUTES)
                       for _ in range(6)]
            says = {t: rng.choice(ACTIONS) for t in tickets}
            heard = [rng.choice(tickets) for _ in range(9)]
            ch = editor.Channel(tuple(heard), tuple(says[t] for t in heard),
                                tuple(rng.random() < 0.8 for _ in heard))
            inverted += beaten_by(rules) is not None
            for arm in gates.EDITS:
                with self.subTest(n, arm=arm):
                    plain, at = gates.plain_run(rules, ch, editor.PARTS[arm], 99)
                    got = play(rules, ch, arm)
                    self.assertEqual(at, [s.arrival for s in got.steps])
                    self.assertEqual(plain.rules, [({x: frozenset(vs) for x, vs in values(r.box)},
                                                    r.queue) for r in got.rules])
                    self.assertTrue(engine_decides(got.rules))
                    undecided += sum(s.decided is None for s in got.steps)
                    conflicts += bool(got.final.conflict)
        self.assertTrue(undecided and conflicts and inverted, (undecided, conflicts, inverted))

    def test_the_plain_version_is_told_apart(self):
        with mock.patch.object(gates, "plain_run", return_value=(gates.Plain([({}, T1)]), [0])):
            n, bad = gates.plain_faults("hidden/0", "cut", 1, "told")
        self.assertEqual(n, 1)
        self.assertEqual(len(bad), 2)

    def test_editor_names_no_truth(self):
        self.assertEqual(gates.names_leaked(REPO / "edit/editor.py"), [])
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "leaks.py"
            p.write_text("def f(row, m):\n    return row['truth'], m.labels, m.traffic\n")
            self.assertEqual(gates.names_leaked(p), ["labels", "traffic", "truth"])

    def test_what_editor_and_lists_import(self):
        def imported(name):
            out = set()
            for n in ast.walk(ast.parse((REPO / "edit" / name).read_text())):
                if isinstance(n, ast.Import):
                    out |= {a.name for a in n.names}
                elif isinstance(n, ast.ImportFrom):
                    out.add("." * n.level + (n.module or ""))
            return out - {"__future__", "typing", "functools"}
        self.assertEqual(imported("editor.py"), {"harness.domain", ".lists"})
        self.assertEqual(imported("lists.py"), {"harness.domain", "manual.compile",
                                                "rung2.engine2"})

    def test_a_count_that_does_not_come_back_is_a_problem(self):
        with mock.patch.object(gates, "counted", return_value={**plan.COUNTED, "tickets": 1}), \
             mock.patch.object(gates, "digests", return_value={**gates.EXPECTED, "bases": "x"}), \
             mock.patch.object(runs, "in_engine",
                               side_effect=lambda rules: (material.points().decide(rules).by_queue,
                                                          0, 0)):
            got, _ = gates.gate_material({"ran": False, "passes": None})
            self.assertEqual([p.split(" give ")[0].split(":")[0] for p in got["problems"]],
                             ["the bases", "§1's tickets"])
            red, _ = gates.gate_material({"ran": True, "passes": False})
        self.assertFalse(got["passes"])
        self.assertIn("the suite is not green", red["problems"])

    def test_a_row_of_section_1s_table(self):
        bases = [{"gap": F(g, 100), "space": F(g, 200), "lost": [F(0), F(g, 300), F(2 * g, 300)],
                  "wrong": g, "notices": [g, g + 1, g + 2]} for g in (1, 2, 3, 4)]
        self.assertEqual(gates.row_of(bases),
                         "0.0125 · 0.0250 · 0.0375 | 0.0400 | 0.0063 · 0.0125 · 0.0187 | 2.5 | "
                         "1 · 3.5 | 0.00 · 0.33 · 0.67")


def a_run(who, level, k, arm, traffic, points=50, **more):
    given = dict(who=who, level=level, k=k, arm=arm, traffic=traffic, points=points, repaired=0,
                 broke=0, unnoticed=0, by_error=(0, 0, 0), notices=2, false=0, undecided=0,
                 edits=(0, 2) + (0,) * 7, rows=0, nothing=0, tried=4, idle=0, moved=0, served=9,
                 rules=29, seconds=0.5)
    return runs.Measured(**{**given, **more})


def read_of(ends, levels=(6,), had=500, others=None):
    """A `Read` built by hand: traffic over 1,000, points over 100, every base at
    `had`, and `ends(policy, level, draw, arm)` what each run's list decides."""
    r = score.Read.__new__(score.Read)
    r.total, r.n = 1000, 100
    r.bases = [(p, level) for p in range(20) for level in levels]
    r.had = {b: (had, 50) for b in r.bases}
    r.lost = {b: (0, (1000 - had) // 2, 1000 - had - (1000 - had) // 2) for b in r.bases}
    r.done = {(p, level, k, arm): a_run(p, level, k, arm, ends(p, level, k, arm))
              for p, level in r.bases for k in (1, 2, 3) for arm in runs.EVERY_ARM}
    return r


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    LEVELS = (*plan.KINDS, 6)

    def rows(self, ends):
        return score.verdicts(read_of(ends, self.LEVELS))

    def by_arm(self, default=500, **arms):
        """`arms` gives an arm's end for each policy, as a function or a number."""
        def ends(p, level, k, arm):
            x = arms.get(arm, default)
            return x(p, level, k) if callable(x) else x
        return ends

    def test_ed_a_holds_on_its_line_and_is_thin_there(self):
        r = self.rows(self.by_arm(told=900))["ED-a"]
        self.assertEqual((r["verdict"], r["thin"], r["value"]),
                         ("holds", False, {"fraction": "4/5", "decimal": 0.8}))
        r = self.rows(self.by_arm(told=lambda p, *_: 1000 if p < 10 else 800))["ED-a"]
        self.assertEqual((r["verdict"], r["thin"], r["value"]["fraction"]), ("holds", True, "4/5"))
        self.assertEqual(r["turned_without"], [str(p) for p in range(10)])
        r = self.rows(self.by_arm(told=lambda p, *_: 900 if p < 10 else 898))["ED-a"]
        self.assertEqual((r["verdict"], r["thin"], r["value"]["fraction"]),
                         ("refuted", True, "399/500"))
        self.assertFalse(r["gap_was_easy"])
        self.assertTrue(self.rows(self.by_arm(told=700))["ED-a"]["gap_was_easy"])

    def test_a_policys_value_is_the_median_of_its_three_draws(self):
        r = self.rows(self.by_arm(told=lambda p, level, k: {1: 0, 2: 900, 3: 1000}[k]))["ED-a"]
        self.assertEqual(r["per_policy"]["0"], {"fraction": "4/5", "decimal": 0.8})

    def test_ed_b_counts_runs_above_and_a_tie_against(self):
        def told(below):
            return self.by_arm(told=lambda p, level, k: 500 if (p, k) in below and level == "out"
                               else 501)
        r = self.rows(told({(p, k) for p in range(10) for k in (1, 2, 3)}))["ED-b"]
        self.assertEqual((r["verdict"], r["runs"], r["of"], r["thin"]), ("holds", 270, 300, True))
        self.assertEqual(r["per_policy"]["0"], [12, 15])
        r = self.rows(told({(p, k) for p in range(11) for k in (1, 2, 3)}))["ED-b"]
        self.assertEqual((r["verdict"], r["runs"]), ("refuted", 267))
        self.assertTrue(self.rows(self.by_arm(told=501))["ED-b"]["holds"])
        self.assertFalse(self.rows(self.by_arm(told=500))["ED-b"]["holds"])

    def test_ed_c_needs_more_than_half_below(self):
        r = self.rows(self.by_arm(only_wrong=lambda p, *_: 499 if p < 10 else 500))["ED-c"]
        self.assertEqual((r["verdict"], r["thin"], r["runs"], r["of"], r["holds_at"]),
                         ("refuted", True, 30, 60, ">"))
        r = self.rows(self.by_arm(only_wrong=lambda p, *_: 499 if p < 12 else 501))["ED-c"]
        self.assertEqual((r["verdict"], r["thin"]), ("holds", False))

    def test_ed_d_e_and_g_read_what_told_adds(self):
        for row, other in (("ED-d", "no_keep"), ("ED-e", "no_memory"), ("ED-g", "priorities")):
            with self.subTest(row):
                r = self.rows(self.by_arm(told=900, **{other: 890}))[row]
                self.assertEqual((r["verdict"], r["value"]["fraction"]), ("holds", "1/100"))
                r = self.rows(self.by_arm(told=900, **{other: 891}))[row]
                self.assertEqual((r["verdict"], r["thin"]), ("refuted", False))

    def test_ed_f_reads_the_reviewer_who_errs_at_six(self):
        r = self.rows(self.by_arm(errs_100=lambda p, level, k: 501 if p < 18 else 500))["ED-f"]
        self.assertEqual((r["verdict"], r["runs"], r["of"], r["thin"]), ("holds", 54, 60, True))
        r = self.rows(self.by_arm(errs_100=lambda p, level, k: 501 if p < 17 else 499))["ED-f"]
        self.assertEqual((r["verdict"], r["runs"], r["thin"]), ("refuted", 51, False))

    def test_the_prose_test_reads_the_rows(self):
        rows = self.rows(self.by_arm(told=900, only_wrong=499))
        self.assertEqual(set(rows), set(plan.LINES))
        for name, r in json.loads(score.dumps(rows)).items():
            self.assertEqual(PT.verdict(r), PT.HOLDS if r["holds"] else PT.REFUTED, name)
            self.assertIs(PT.thin_of(r), r["thin"])
        self.assertTrue(PT.printed("0.80", rows["ED-a"]))
        self.assertTrue(PT.printed("300", rows["ED-b"]))
        self.assertFalse(PT.printed("0.81", rows["ED-a"]))

    def test_the_copies_are_read_without_a_verdict(self):
        got = score.as_the_rows_read(read_of(self.by_arm(told=900), self.LEVELS))
        self.assertEqual(set(got), set(plan.LINES))
        self.assertTrue(got["ED-a"]["would_hold"])
        self.assertFalse({"verdict", "thin", "holds"} & set(got["ED-a"]))


class TestTheReadings(unittest.TestCase):

    def setUp(self):
        served = mock.patch.object(score, "served", return_value=7)
        served.start()
        self.addCleanup(served.stop)
        ends = {"told": 900, "no_keep": 880, "no_memory": 700, "neither": 650, "priorities": 600,
                "only_wrong": 400}
        self.r = read_of(lambda p, level, k, arm: ends.get(arm, 500), plan.LEVELS)

    def test_an_arm(self):
        got = score.an_arm(self.r, self.r.at((6,)), "told")
        self.assertEqual(got["runs"], 60)
        self.assertEqual(got["traffic"]["closed"]["median"], 0.8)
        self.assertEqual([got["traffic"][x] for x in ("above", "level", "below")], [60, 0, 0])
        self.assertEqual([got["space"][x] for x in ("above", "level", "below")], [0, 60, 0])
        self.assertEqual(len(got["space"]["closed_by_base"]), 20)
        self.assertEqual(got["notices"]["all"], 120)
        self.assertEqual(got["did"]["edits_by_widened"], [0, 120, 0, 0, 0, 0, 0, 0, 0])
        self.assertEqual(got["lists_tried"], {"all": 240, "a_notice": 2.0})
        self.assertEqual(got["served_more"]["median"], 2.0)
        self.assertIsNone(got["repaired_by_error"]["no_rule"])
        self.assertIsNone(got["broke_unnoticed"])

    def test_every_reading_is_there(self):
        got = score.readings(self.r)
        self.assertEqual(set(got), {"arms", "by_kind", "parts", "gap_by_size",
                                    "harm_lines_by_level"})
        self.assertEqual(set(got["arms"]), {"one", "three", "six"})
        self.assertEqual(set(got["by_kind"]), set(plan.KINDS))
        for arms in (*got["arms"].values(), *got["by_kind"].values()):
            self.assertEqual(tuple(arms), runs.EVERY_ARM)
        self.assertAlmostEqual(got["parts"]["one"]["keeping"]["traffic"]["median"], 0.02)
        self.assertAlmostEqual(got["parts"]["three"]["keeping_without_memory"]["traffic"]["median"],
                               0.05)
        self.assertEqual(got["harm_lines_by_level"]["one"]["ED-b"],
                         {"above": 300, "of": 300, "would_hold": True})
        self.assertFalse(got["harm_lines_by_level"]["six"]["ED-f"]["would_hold"])
        self.assertEqual(len(got["gap_by_size"]["one"]["gap_and_closed"]), 100)

    def test_a_runs_row_has_its_columns(self):
        row = score.run_row(self.r, self.r.of((3, 6), 2, "told"))
        self.assertEqual(len(row), len(score.COLUMNS["runs"]))
        got = dict(zip(score.COLUMNS["runs"], row))
        self.assertEqual((got["who"], got["level"], got["draw"], got["arm"]), (3, 6, 2, "told"))
        self.assertEqual((got["right"], got["traffic"], got["closed"]), (900, 0.9, 0.8))

    def test_a_bases_row_has_its_columns(self):
        b = ("hidden/0", 3)
        r = score.Read({}, [b])
        row = score.base_row(r, b)
        self.assertEqual(len(row), len(score.COLUMNS["bases"]))
        got = dict(zip(score.COLUMNS["bases"], row))
        self.assertAlmostEqual(got["gap"], sum(got[f"lost_{x}"] for x in score.LOST_AS))
        self.assertEqual(len(got["damages"]), 3)
        self.assertTrue(all(len(d) == 6 and d[0] in plan.KINDS for d in got["damages"]))
        text = score.dumps({"bases": [row, row]})
        self.assertEqual(json.loads(text)["bases"][0], json.loads(json.dumps(row)))
        self.assertEqual(len(text.splitlines()), 6)      # a base a line

    def test_the_same_dumps_as_plan_errings(self):
        self.assertIs(score.dumps, ES.dumps)


class TestNothingIsMeasuredOrWrittenUnsigned(unittest.TestCase):

    def test_the_stage_refuses_before_anything(self):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             mock.patch.object(gates, "run_all",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write:
            with self.assertRaises(SystemExit):
                score.main([])
        checks.assert_not_called()
        write.assert_not_called()

    def test_the_dry_run_runs_no_arm_on_a_policy_and_writes_nothing(self):
        with mock.patch.object(gates, "run_all", return_value=SimpleNamespace(
                blocking_pass=True, counts={"seconds": 1})), \
             mock.patch.object(gates, "report"), \
             mock.patch.object(score, "run_all", side_effect=AssertionError("ran")) as ran, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             mock.patch("builtins.print"):
            self.assertEqual(score.main(["--dry-run"]), 0)
        write.assert_not_called()
        ran.assert_not_called()

    def test_a_failed_check_stops_the_stage_and_the_dry_run(self):
        for argv in (["--dry-run"], []):
            with mock.patch.object(gates, "run_all", return_value=SimpleNamespace(
                    blocking_pass=False, counts={"seconds": 1})), \
                 mock.patch.object(gates, "report"), \
                 mock.patch.object(plan, "refuse_unsigned", return_value={"passes": True}), \
                 mock.patch.object(score, "run_all", side_effect=AssertionError("ran")), \
                 mock.patch.object(Path, "write_text", side_effect=AssertionError("wrote")), \
                 mock.patch("builtins.print"):
                with self.assertRaises(SystemExit):
                    score.main(argv)

    def test_another_digest_stops_it_before_the_twenty_policies(self):
        asked = []
        with mock.patch.object(gates, "run_all", return_value=SimpleNamespace(
                blocking_pass=True, counts={"seconds": 1})), \
             mock.patch.object(gates, "report"), \
             mock.patch.object(plan, "refuse_unsigned", return_value={"passes": True}), \
             mock.patch.object(score, "run_all",
                               side_effect=lambda bases, arms: asked.append(bases)), \
             mock.patch.object(score, "rehearsal_digest", return_value="another"), \
             mock.patch.object(Path, "write_text", side_effect=AssertionError("wrote")), \
             mock.patch("builtins.print"):
            with self.assertRaises(score.Broken):
                score.main([])
        self.assertEqual(asked, [material.rehearsal_bases()])

    def test_a_run_that_breaks_what_must_hold_stops_it(self):
        broken = (a_run("hidden/0", "cut", 1, "told", 1), ["a fault"])
        pool = mock.MagicMock()
        pool.return_value.__enter__.return_value.map.return_value = [broken]
        with mock.patch.object(runs, "pool", pool), mock.patch.object(runs, "warm"):
            with self.assertRaises(score.Broken):
                score.run_all([("hidden/0", "cut")], ["told"])


if __name__ == "__main__":
    unittest.main()
