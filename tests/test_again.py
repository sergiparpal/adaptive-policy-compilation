"""
PLAN_AGAIN.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9 and the counts and carriers of §1, so that moving one
    after a figure exists is visible in a diff; and that `PLAN_NESTED.md`'s and
    `PLAN_ERRING.md`'s are imported, the same objects, never retyped.
  * The gate: it reads every signature line, and the stage exits on an unsigned
    plan before it measures, builds or writes anything.
  * This plan's reviewers: `erring/noise.py`'s reviewers 1000 to 1199, each draw
    read exactly; `AG-g2`'s check of them passes on stand-in codes, and catches a
    reviewer who never errs and one drawn from another seed.
  * The trigger by hand, on two bases built here: the scores one changed answer
    could give, where a unit hangs and where it cannot, repeat asking a hanging
    cell again at a ticket not yet asked, spread asking another cell of the unit
    before plain would, the cap on trigger answers, and every arm stopping where
    nothing is left to ask.
  * `AG-g2`'s check of the trigger against the builder passes on those bases, and
    catches a trigger that never hangs, a spread that asks a cell again and a unit
    that draws too many; the replay catches an arm out of its rules.
  * §2.7's reviewer by cell, the identity on those bases, and its three premises,
    with the check that `nested.select.choose` reads only what it is handed.
  * That `trigger.py` names no truth and what it imports, and that
    `again/gates.py`, which the dry run runs, hands the truth only to `NE-g1` and
    to the two reproductions, both of plain, and to no arm of repeat or spread
    (`PLAN_AGAIN.md` §5, rule G).
  * The stage's pieces by hand: an arm's configuration at a point, its row, its
    questions and trigger answers, the paired gains and the readings' counts, and
    the verdicts and labels at their edges.

**No test here answers a question with the hidden policy.**
"""

from __future__ import annotations

import ast
import dataclasses
import random
import tempfile
import unittest
from collections import Counter
from fractions import Fraction as F
from math import floor
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from again import gates as G
from again import plan, score
from again import trigger as TG
from corrections import hierarchy as H
from erring import noise
from erring import plan as EP
from erring import score as ES
from harness.domain import ACTIONS
from nested import build as NB
from nested import gates as NG
from nested import material as NM
from nested import plan as NP
from nested import select as NS

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SEC, T2, T1, BIL = "SECURITY_INCIDENT", "T2_TECHNICAL", "T1_GENERAL", "BILLING_SPECIALIST"
CODE = {x: ACTIONS.index(x) for x in ACTIONS}
E = NB.EMPTY


def base(rules, n, arrivals=None):
    """A builder over a base built by hand, as `tests/test_erring.py` builds
    one: `rules` is `(id, queue, points)`, born in that order."""
    ext = {rid: sum(1 << (n - 1 - p) for p in pts) for rid, _, pts in rules}
    ids = [rid for rid, _, _ in rules]
    inside = {r: frozenset(x for x in ids if x != r and ext[x] & ext[r] == ext[x]
                           and ext[x] != ext[r]) for r in ids}
    around = {r: frozenset(x for x in ids if r in inside[x]) for r in ids}
    rs = H.Rules(ids=ids, action={rid: q for rid, q, _ in rules},
                 born={rid: (i, rid) for i, (rid, _, _) in enumerate(rules)},
                 inside=inside, around=around)
    if arrivals is None:
        arrivals = [(p, p) for p in range(n)]
    return NB.Builder(NM.material_of("hand", rs, ext, NP.DECLARED_RANKING["l_r1"], n,
                                     arrivals))


def beliefs(n, default, **by_queue):
    out = [CODE[default]] * n
    for q, points in by_queue.items():
        for p in points:
            out[p] = CODE[q]
    return bytes(out)


def two_units():
    """Ten points under a security rule; a T2 rule over 0-3 and 8-9 and a T1 rule
    over 2-5 nested in it, crossing each other. The units are R2, six points, and
    R3, four. Cell 0 is points 0, 1, 8, 9; cell 1 is 2-3; cell 2 is 4-5; cell 3 is
    6-7, which no candidate decides, so the pool never asks it."""
    return base([("R1", SEC, range(10)), ("R2", T2, (0, 1, 2, 3, 8, 9)),
                 ("R3", T1, (2, 3, 4, 5))], 10)


# A reviewer of two_units: cell 0's first ticket says T2 and its second says the
# security queue, so one changed answer there turns R2.
TWO = beliefs(10, SEC, T2_TECHNICAL=(0, 8, 9), T1_GENERAL=(2, 3, 4, 5))
TWO_BUDGETS = (1, 2, 4, 8)


def five_units():
    """Twenty points under a security rule: two_units' rules, a T1 rule nested in
    R2's lower edge, a billing rule over 14-17, and a T1 rule over 16-19 crossing
    it. The units are R2 (eight points), R3, R5, R6 and R7 (four each)."""
    return base([("R1", SEC, range(20)), ("R2", T2, (0, 1, 2, 3, 8, 9, 10, 11)),
                 ("R3", T1, (2, 3, 4, 5)), ("R5", T1, (10, 11, 12, 13)),
                 ("R6", BIL, (14, 15, 16, 17)), ("R7", T1, (16, 17, 18, 19))], 20)


FIVE = beliefs(20, SEC, T2_TECHNICAL=(0, 8, 9),
               T1_GENERAL=(2, 3, 4, 5, 10, 11, 12, 13, 16, 17, 18, 19),
               BILLING_SPECIALIST=(14, 15))
FIVE_BUDGETS = (1, 2, 4, 16)


def tickets(arm):
    return [a.ticket for a in arm.asked]


def flags(arm):
    return [int(f) for f in arm.trigger]


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual(plan.PLAN, Path("PLAN_AGAIN.md"))
        self.assertEqual(plan.OUT, Path("results_again"))
        self.assertEqual(plan.SCORE_PATH, Path("results_again/score.json"))
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_plan_nesteds_and_plan_errings_are_imported_not_retyped(self):
        for name in ("L_RUNS", "N_SPACE", "RANKING_INDEX", "UNIT_ORDER", "DEFAULT",
                     "SET_ASIDE_ABOVE", "BUDGETS", "ROW_BUDGET", "NE_A_LINE", "NE_D_LINE"):
            self.assertIs(getattr(plan, name), getattr(NP, name), name)
        for name in ("POOL", "KINDS", "RATES", "TWENTIETHS", "REVIEWERS", "REVIEWER_SEED"):
            self.assertIs(getattr(plan, name), getattr(EP, name), name)
        self.assertEqual(plan.L_RUNS, ("l_r1", "l_r2", "l_r3"))
        self.assertEqual(plan.N_SPACE, 134400)
        self.assertEqual((plan.BUDGETS, plan.ROW_BUDGET), ((10, 50, 100, 251), 50))
        self.assertEqual((plan.POOL, plan.KINDS), ("arrivals", ("label", "yes_no")))
        self.assertEqual((plan.REVIEWERS, plan.REVIEWER_SEED, plan.TWENTIETHS), (25, 22000, 20))

    def test_the_arms_and_the_reviewers(self):
        self.assertEqual(plan.ARMS, ("plain", "repeat", "spread"))
        self.assertEqual(plan.TRIGGERED, ("repeat", "spread"))
        self.assertEqual(plan.SHAPE, "random")
        self.assertEqual(plan.ROW_RATE, F(1, 4))
        self.assertEqual(plan.ROW_RATE, EP.ROW_RATE)
        self.assertIn(plan.ROW_RATE, plan.RATES)
        self.assertEqual((plan.ROW_REVIEWERS, plan.REVIEWER_OFFSET, plan.BY_CELL_REVIEWERS),
                         (200, 1000, 25))
        self.assertEqual(plan.TOLERANCE, F(1, 100))

    def test_the_trigger(self):
        self.assertEqual((plan.MIN_ANSWERED, plan.EXTRA), (2, 2))
        self.assertEqual(plan.TRY_ORDER,
                         "most points in a unit's reach first, ties in the builder's order")

    def test_the_seeds_are_no_earlier_plans(self):
        ours = {plan.STAND_IN_SEED} | {plan.REVIEWER_SEED + plan.REVIEWER_OFFSET + r
                                       for r in range(plan.ROW_REVIEWERS)}
        self.assertEqual((min(ours), max(ours)), (22999, 23199))
        self.assertEqual(plan.STAND_IN_SEED, plan.REVIEWER_SEED + plan.REVIEWER_OFFSET - 1)
        erring = {G.EG.STAND_IN_SEED} | {EP.REVIEWER_SEED + r for r in range(EP.REVIEWERS)}
        self.assertEqual((min(erring), max(erring)), (21999, 22024))
        nested = {NP.DRAW_SEED + o + d for o in NP.DRAW_OFFSET.values() for d in range(NP.DRAWS)}
        nested |= {NP.DRAW_SEED + NP.RANDOM_UNITS_OFFSET + d for d in range(NP.DRAWS)}
        self.assertGreater(min(ours), max(erring | nested))

    def test_the_rows(self):
        self.assertEqual(plan.ROWS, {"AG-a": ("repeat", "plain", "label"),
                                     "AG-b": ("repeat", "plain", "yes_no"),
                                     "AG-c": ("spread", "plain", "label"),
                                     "AG-d": ("spread", "plain", "yes_no"),
                                     "AG-e": ("spread", "repeat", "label"),
                                     "AG-f": ("spread", "repeat", "yes_no")})
        self.assertEqual(plan.LINE, 0)
        self.assertEqual(G.lines_are_nested(), [])

    def test_the_lines_print_as_section_0_does(self):
        self.assertEqual([f"{float(plan.NE_A_LINE[t]):.4f}" for t in plan.L_RUNS],
                         ["0.7495", "0.6861", "0.6783"])
        self.assertEqual([f"{float(plan.NE_D_LINE[t]):.4f}" for t in plan.L_RUNS],
                         ["0.7796", "0.7091", "0.7725"])

    def test_the_stand_ins(self):
        self.assertEqual(plan.STAND_INS, ("keep", "guard"))
        self.assertEqual(plan.STAND_IN_REVIEWERS, 5)

    def test_section_1s_counts(self):
        self.assertEqual(plan.CELL_COUNTS, {
            "l_r1": {"pool": [1241, 537, 267, 143], "askable": [29, 35555, 19, 19795],
                     "one_cell": [9, 5625, 7, 4125]},
            "l_r2": {"pool": [1122, 499, 247, 130], "askable": [31, 40360, 24, 25625],
                     "one_cell": [11, 14125, 10, 14075]},
            "l_r3": {"pool": [1076, 425, 202, 134], "askable": [17, 27215, 10, 6700],
                     "one_cell": [8, 1690, 5, 1335]}})

    def test_section_1s_carriers(self):
        self.assertEqual(plan.CARRIERS, {
            "l_r1": {"R0061": ("set aside", ((150, 1), (120, 1))),
                     "R0085": ("kept", ((840, 2), (840, 2)))},
            "l_r2": {"R0265": ("set aside", ((425, 2), (150, 2))),
                     "R0120": ("kept", ((315, 1), (315, 1))),
                     "R0029": ("kept", ((820, 15), (640, 6)))},
            "l_r3": {"R0104": ("set aside", ((315, 1), (315, 1), (220, 1), (200, 1))),
                     "R0016": ("set aside", ((75, 1), (25, 1), (20, 1))),
                     "R0210": ("kept", ((1640, 4), (840, 1), (582, 1)))}})
        # PLAN_ERRING.md's eight units, by the same names and weights.
        for t, units in plan.CARRIERS.items():
            for u, (decision, cells) in units.items():
                want = EP.UNITS_TABLE[t][u]
                self.assertEqual((decision, tuple(w for w, _ in cells)), want[:2], (t, u))

    def test_the_checks_and_the_stage(self):
        self.assertEqual(G.RATE_ZERO, 0)
        self.assertEqual(G.CHECKED, (NM, NB, NS, noise, TG))
        self.assertEqual((G.HASH_SEEDS, G.EXACT_POINTS), (("0", "1", "2"), 2000))
        self.assertEqual(G.CHOOSE_READS, {"b": {"weight"}, "built": {"steps"},
                                          "pool": {"ticket_of"},
                                          "asked_cells": {"intersection"}})
        self.assertIs(score.dumps, ES.dumps)
        self.assertIs(score.frac, NG.frac)
        self.assertEqual(score.ERRING, plan.RATES[1:])
        self.assertEqual(score.POINTS, ("10", "50", "100", "251", "matched"))
        self.assertEqual(score.ROW_POINT, "50")
        self.assertEqual(score.PAIRS, (("repeat", "plain"), ("spread", "plain"),
                                       ("spread", "repeat")))
        self.assertEqual(score.LINES, {"NE-a": plan.NE_A_LINE, "NE-d": plan.NE_D_LINE})
        self.assertEqual(len(score.COLUMNS["arms"]), 1 + 6 * 5)
        self.assertEqual(score.COLUMNS["questions"], ["ticket", "cell", "unit", "trigger",
                                                      "answer"])
        self.assertEqual(score.COLUMNS["events"], ["answer", "unit", "cell", "wrong",
                                                   "turned", "before", "after"])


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
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-08)**\n")["passes"])

    def test_a_blank_line_beside_a_signed_one_does_not_pass(self):
        self.assertFalse(self.gate(
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-08)**\n"
            "**Signed by Sergi: ________________ (date: __________)**\n")["passes"])

    def test_refuse_unsigned_exits(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            p.write_text("**Signed by Sergi: ______ (date: ______)**\n")
            with self.assertRaises(SystemExit):
                plan.refuse_unsigned("a test", p)

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature()["found"], 1)


class TestThisPlansReviewers(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.codes = G.stand_in_codes()
        cls.ds = [G.row_draws(r) for r in range(2)]

    def test_reviewer_r_is_errings_reviewer_1000_plus_r(self):
        self.assertEqual([d.reviewer for d in self.ds], [1000, 1001])
        self.assertEqual(self.ds[1].twentieth[:500], noise.draws(1001, 500).twentieth)
        self.assertEqual(self.ds[1].seventh[:500], noise.draws(1001, 500).seventh)
        with mock.patch.object(plan, "ROW_REVIEWERS", 3):
            self.assertEqual([d.reviewer for d in G.all_row_draws()], [1000, 1001, 1002])

    def test_each_draw_is_read_exactly(self):
        tw, sv = G.exact_draws(2, 300)
        rng = random.Random(23002)
        for x in range(300):
            self.assertEqual(tw[x], floor(F(rng.random()) * 20))
            self.assertEqual(sv[x], floor(F(rng.random()) * 7))
        d = noise.draws(1002, 300)
        self.assertEqual((tw, sv), (d.twentieth, d.seventh))

    def test_a_reviewer_errs_at_random_at_a_quarter(self):
        d = self.ds[0]
        self.assertEqual(G.row_beliefs(d, self.codes),
                         noise.held("random", F(1, 4), d, self.codes))

    def test_the_stand_in_codes_are_queues(self):
        self.assertEqual(len(self.codes), plan.N_SPACE)
        self.assertLess(max(self.codes), len(ACTIONS))
        self.assertEqual(G.stand_in_codes(), self.codes)
        self.assertEqual(G.stand_in_codes(50),
                         bytes(random.Random(22999).choices(range(len(ACTIONS)), k=50)))

    def test_the_stand_in_truth_fills_what_no_rule_decides(self):
        leans = {"keep": bytes([1, NM.NONE, 3]), "guard": bytes([NM.NONE, 2, 3])}
        with mock.patch.object(G, "stand_in_codes", return_value=bytes([6, 6, 6])):
            self.assertEqual(G.stand_in_truth(leans, "keep"), bytes([1, 6, 3]))
            self.assertEqual(G.stand_in_truth(leans, "guard"), bytes([6, 2, 3]))

    def test_the_check_passes_on_section_3s_reviewers(self):
        self.assertEqual(G.check_row_reviewers(self.codes, self.ds), [])

    def test_it_catches_a_reviewer_who_never_errs(self):
        def lazy(shape, p, d, codes, lean=None):
            return bytes(codes)
        with mock.patch.object(noise, "held", lazy):
            got = G.check_row_reviewers(self.codes, self.ds[:1])
        self.assertTrue(any("errs elsewhere" in p for p in got))
        self.assertTrue(any("errs on 0 of" in p for p in got))

    def test_it_catches_a_reviewer_from_another_seed(self):
        got = G.check_row_reviewers(self.codes, [noise.draws(0)])
        self.assertTrue(any("not erring/noise.py's reviewer 1000" in p for p in got))
        self.assertTrue(any("random.Random(23000)" in p for p in got))

    def test_the_digest(self):
        one = [noise.draws(1000, 50), noise.draws(1001, 50)]
        self.assertEqual(G.draws_digest(one), G.draws_digest([noise.draws(1000, 50),
                                                              noise.draws(1001, 50)]))
        self.assertNotEqual(G.draws_digest(one), G.draws_digest(one[::-1]))


class TestWhenAUnitHangs(unittest.TestCase):

    def test_what_one_changed_label_could_score(self):
        t = NB.Tally(answered=Counter({0: 2}), named={0: Counter({T2: 1, SEC: 1})},
                     ruled_out={})
        self.assertEqual(TG.answer_scores("label", t, 0, T2, SEC), [(-1, (0, 1)), (1, (-1, 0))])
        # Where setting the unit aside leaves no rule, no label scores +1.
        self.assertEqual(TG.answer_scores("label", t, 0, T2, None), [(-1, (0,)), (0, (-1,))])

    def test_what_one_changed_yes_or_no_could_score(self):
        t = NB.Tally(answered=Counter({0: 3}), named={0: Counter({T2: 1, T1: 1})},
                     ruled_out={0: Counter({T2: 1})})
        # A yes about T2, a yes about a queue neither side gives, a no about T2.
        self.assertEqual(TG.answer_scores("yes_no", t, 0, T2, SEC),
                         [(-1, (1,)), (0, (0,)), (1, (-1,))])
        with self.assertRaises(ValueError):
            TG.answer_scores("free text", t, 0, T2, SEC)

    def test_one_answered_cell_never_hangs(self):
        b = two_units()
        asked = NS.chosen(b, b.m.pools["arrivals"], "label", noise.reviewer(TWO),
                          TWO_BUDGETS).asked
        t = NB.tally(asked[:1])
        built = b.build(t)
        before = TG.befores(built)
        self.assertEqual(TG.hangs("label", b, built, before, 0, t), [])
        with mock.patch.object(plan, "MIN_ANSWERED", 1):
            self.assertEqual(TG.hangs("label", b, built, before, 0, t), [0])

    def test_after_three_answers_r2_hangs_on_cell_0_alone(self):
        b = two_units()
        asked = NS.chosen(b, b.m.pools["arrivals"], "label", noise.reviewer(TWO),
                          TWO_BUDGETS).asked
        self.assertEqual([(a.ticket, a.answer) for a in asked], [(0, T2), (4, T1), (2, T1)])
        t = NB.tally(asked)
        built = b.build(t)
        self.assertEqual(built.steps, [NB.Step(0, (0, 1), 6, F(-2), False),
                                       NB.Step(1, (2,), 2, F(-2), False)])
        before = TG.befores(built)
        # T2 at cell 0, weight 4, made the security queue: -2 + 4 * 2 = 6.
        self.assertEqual(TG.hangs("label", b, built, before, 0, t), [0])
        self.assertEqual(TG.hangs("label", b, built, before, 1, t), [])
        for u in (0, 1):
            self.assertEqual(G.hangs_by_builder("label", b, built, before, u, t),
                             TG.hangs("label", b, built, before, u, t))

    def test_befores_and_the_order_tried(self):
        built = NB.Built(aside=frozenset({0, 2}), steps=[
            NB.Step(0, (0,), 4, F(1), True), NB.Step(1, (1,), 8, F(0), False),
            NB.Step(2, (2,), 4, F(3), True), NB.Step(3, (3,), 2, F(-1), False)])
        self.assertEqual(TG.befores(built), [E, {0}, {0}, {0, 2}])
        self.assertEqual(TG.try_order(built), [1, 0, 2, 3])

    def test_the_pools_tickets_and_the_new_cells(self):
        b = two_units()
        pool = b.m.pools["arrivals"]
        self.assertEqual(TG.tickets_of(b.m, pool), {0: [0, 1, 8, 9], 1: [2, 3], 2: [4, 5]})
        w = TG.walk(b, pool, "label", noise.reviewer(TWO), "repeat", TWO_BUDGETS)
        self.assertEqual([a.cell for a in w.asked], [0, 2, 1, 0, 0])
        self.assertEqual(TG.new_cells(w.asked), [1, 2, 3, 3, 3])
        self.assertEqual([TG.at_new_cells(w.asked, n) for n in (1, 2, 3, 4)], [1, 2, 3, 5])

    def test_the_changes_the_builder_is_handed(self):
        t = NB.Tally(answered=Counter({0: 1}), named={0: Counter({T2: 1})}, ruled_out={})
        self.assertEqual([x.named[0] for x in G.changes("label", t, 0, T2, SEC)],
                         [Counter({SEC: 1}), Counter({T1: 1})])
        self.assertEqual([x.named[0] for x in G.changes("label", t, 0, T2, None)],
                         [Counter({T1: 1})])
        t = NB.Tally(answered=Counter({0: 2}), named={0: Counter({T2: 1})},
                     ruled_out={0: Counter({T1: 1})})
        got = [(x.named[0], x.ruled_out[0]) for x in G.changes("yes_no", t, 0, T2, SEC)]
        self.assertEqual(got, [(Counter(), Counter({T1: 1, T2: 1})),
                               (Counter({T2: 1, T1: 1}), Counter())])


class TestRepeatAndSpreadByHand(unittest.TestCase):

    def setUp(self):
        self.b = two_units()
        self.pool = self.b.m.pools["arrivals"]
        self.rv = noise.reviewer(TWO)

    def walk(self, kind, arm, b=None, rv=None, budgets=TWO_BUDGETS):
        b = b or self.b
        return TG.walk(b, b.m.pools["arrivals"], kind, rv or self.rv, arm, budgets)

    def test_plain_asks_three_cells_and_stops(self):
        for kind in plan.KINDS:
            p = NS.chosen(self.b, self.pool, kind, self.rv, TWO_BUDGETS)
            self.assertEqual((tickets(p), p.picks, p.stopped), ([0, 4, 2], [0, 1, 0], 3))
            self.assertEqual(set(p.aside.values()), {E})

    def test_repeat_asks_the_hanging_cell_again_at_its_next_ticket(self):
        w = self.walk("label", "repeat")
        self.assertEqual(tickets(w), [0, 4, 2, 1, 8])
        self.assertEqual([a.answer for a in w.asked], [T2, T1, T1, SEC, T2])
        self.assertEqual(flags(w), [0, 0, 0, 1, 1])
        self.assertEqual((w.picks, w.stopped), ([0, 1, 0, 0, 0], 5))
        self.assertEqual(w.after, [E, E, E, {0}, {0}])
        self.assertEqual(w.aside, {1: E, 2: E, 4: {0}, 8: {0}})
        self.assertEqual((w.arm, w.kind, w.pool), ("repeat", "label", "arrivals"))

    def test_a_no_that_scores_nothing_lets_a_yes_or_no_hang_where_a_label_does_not(self):
        # With R2 set aside, R3's reach is cells 1 and 2. The no about T2 at
        # cell 1 scores nothing for R3, either word, and the yes about T1 at
        # cell 2 turned no would carry R3 across zero.
        w = self.walk("yes_no", "repeat")
        self.assertEqual(tickets(w), [0, 4, 2, 1, 8, 5])
        self.assertEqual([(a.about, a.answer) for a in w.asked],
                         [(T2, "yes"), (T1, "yes"), (T2, "no"), (T2, "no"), (T2, "yes"),
                          (T1, "yes")])
        self.assertEqual(flags(w), [0, 0, 0, 1, 1, 1])
        self.assertEqual((w.picks, w.stopped), ([0, 1, 0, 0, 0, 1], 6))
        self.assertEqual(w.after, [E, E, E, {0}, {0}, {0}])

    def test_a_unit_draws_at_most_extra_trigger_answers(self):
        with mock.patch.object(plan, "EXTRA", 3):
            w = self.walk("label", "repeat")
        self.assertEqual((tickets(w), flags(w)), ([0, 4, 2, 1, 8, 9], [0, 0, 0, 1, 1, 1]))
        with mock.patch.object(plan, "EXTRA", 0):
            w = self.walk("label", "repeat")
        self.assertEqual((tickets(w), flags(w), w.stopped), ([0, 4, 2], [0, 0, 0], 3))

    def test_spread_has_no_other_cell_to_ask_here(self):
        for kind in plan.KINDS:
            w = self.walk(kind, "spread")
            self.assertEqual((tickets(w), flags(w), w.stopped), ([0, 4, 2], [0, 0, 0], 3))

    def test_spread_asks_the_hanging_units_cell_before_plain_would(self):
        b = five_units()
        rv = noise.reviewer(FIVE)
        pool = b.m.pools["arrivals"]
        p = NS.chosen(b, pool, "label", rv, FIVE_BUDGETS)
        self.assertEqual((tickets(p), p.picks, p.stopped),
                         ([0, 14, 4, 12, 18, 2, 16, 10], [0, 3, 1, 2, 4, 0, 3, 0], 8))
        # After plain's first six answers R2 hangs on cell 0, and nothing else
        # hangs; choose would ask R6's cell 7 next.
        t = NB.tally(p.asked[:6])
        built = b.build(t)
        before = TG.befores(built)
        self.assertEqual([TG.hangs("label", b, built, before, u, t) for u in range(5)],
                         [[0], [], [], [], []])
        self.assertEqual(NS.choose(b, built, pool, {a.cell for a in p.asked[:6]}), (3, 7))
        self.assertEqual(TG.try_order(built), [0, 3, 1, 2, 4])
        s = self.walk("label", "spread", b, rv, FIVE_BUDGETS)
        self.assertEqual((tickets(s), flags(s), s.picks, s.stopped),
                         ([0, 14, 4, 12, 18, 2, 10, 16], [0, 0, 0, 0, 0, 0, 1, 0],
                          [0, 3, 1, 2, 4, 0, 0, 3], 8))
        r = self.walk("label", "repeat", b, rv, FIVE_BUDGETS)
        self.assertEqual((tickets(r), flags(r), r.picks, r.stopped),
                         ([0, 14, 4, 12, 18, 2, 1, 8, 10, 16, 15],
                          [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1],
                          [0, 3, 1, 2, 4, 0, 0, 0, 2, 3, 3], 11))
        self.assertEqual(r.after, [E] * 6 + [frozenset({0})] * 5)

    def test_plain_runs_no_trigger(self):
        with self.assertRaises(ValueError):
            self.walk("label", "plain")
        with self.assertRaises(ValueError):
            TG.act("plain", "label", self.b, self.pool, self.b.build(NB.tally([])),
                   NB.tally([]), set(), set(), Counter(), {})


class TestTheTriggerIsTheBuilders(unittest.TestCase):
    """`AG-g2`'s check of every step, on the two bases built here."""

    def walks(self):
        for b, bel, budgets in ((two_units(), TWO, TWO_BUDGETS), (five_units(), FIVE,
                                                                  FIVE_BUDGETS)):
            pool = b.m.pools["arrivals"]
            rv = noise.reviewer(bel)
            for kind in plan.KINDS:
                for arm in plan.TRIGGERED:
                    yield b, pool, rv, TG.walk(b, pool, kind, rv, arm, budgets)

    def test_every_step_passes(self):
        n = 0
        for b, pool, rv, w in self.walks():
            self.assertEqual(G.check_walk(b, pool, w), [], (w.kind, w.arm))
            self.assertEqual(TG.replay(b, pool, w, rv), [], (w.kind, w.arm))
            n += sum(w.trigger)
        self.assertEqual(n, 2 + 0 + 3 + 0 + 3 + 1 + 5 + 1)

    def test_it_catches_a_trigger_that_never_hangs(self):
        b = two_units()
        pool = b.m.pools["arrivals"]
        w = TG.walk(b, pool, "label", noise.reviewer(TWO), "repeat", TWO_BUDGETS)
        with mock.patch.object(TG, "hangs", lambda *a: []):
            got = G.check_walk(b, pool, w)
        self.assertTrue(any("otherwise than the builder" in p for p in got))
        self.assertTrue(any("not choose's question" in p for p in got))

    def test_it_catches_a_spread_that_asks_a_cell_again(self):
        b = two_units()
        pool = b.m.pools["arrivals"]
        w = TG.walk(b, pool, "label", noise.reviewer(TWO), "repeat", TWO_BUDGETS)
        got = G.check_walk(b, pool, dataclasses.replace(w, arm="spread"))
        self.assertTrue(any("spread asked a cell again" in p for p in got))

    def test_it_catches_a_unit_that_draws_too_many(self):
        b = two_units()
        pool = b.m.pools["arrivals"]
        with mock.patch.object(plan, "EXTRA", 3):
            w = TG.walk(b, pool, "label", noise.reviewer(TWO), "repeat", TWO_BUDGETS)
        self.assertIn("a unit drew 3 trigger answers", G.check_walk(b, pool, w))

    def test_it_catches_a_trigger_that_asks_a_new_cell_for_repeat(self):
        b = five_units()
        pool = b.m.pools["arrivals"]
        w = TG.walk(b, pool, "label", noise.reviewer(FIVE), "spread", FIVE_BUDGETS)
        got = G.check_walk(b, pool, dataclasses.replace(w, arm="repeat"))
        self.assertTrue(any("repeat's trigger asked a new cell" in p for p in got))


class TestTheReplay(unittest.TestCase):

    def setUp(self):
        self.b = two_units()
        self.pool = self.b.m.pools["arrivals"]
        self.rv = noise.reviewer(TWO)
        self.w = TG.walk(self.b, self.pool, "label", self.rv, "repeat", TWO_BUDGETS)

    def replay(self, w, rv=None):
        return TG.replay(self.b, self.pool, w, rv)

    def test_it_passes_the_arm(self):
        self.assertEqual(self.replay(self.w, self.rv), [])

    def test_a_flipped_mark(self):
        w = dataclasses.replace(self.w, trigger=[False, False, False, False, True])
        self.assertIn("question 3: not the arm's question", self.replay(w))

    def test_an_answer_not_the_reviewers(self):
        asked = list(self.w.asked)
        asked[4] = dataclasses.replace(asked[4], answer=SEC)
        got = self.replay(dataclasses.replace(self.w, asked=asked), self.rv)
        self.assertIn("question 4: not the reviewer's answer", got)

    def test_marks_not_one_an_answer(self):
        w = dataclasses.replace(self.w, after=self.w.after[:4])
        self.assertEqual(self.replay(w), ["its marks are not one an answer"])

    def test_an_early_stop(self):
        w = dataclasses.replace(self.w, asked=self.w.asked[:4], picks=self.w.picks[:4],
                                trigger=self.w.trigger[:4], after=self.w.after[:4], stopped=4)
        self.assertIn("the arm stopped with a question left", self.replay(w))

    def test_an_arm_cut_short_without_a_stop(self):
        w = dataclasses.replace(self.w, asked=self.w.asked[:4], picks=self.w.picks[:4],
                                trigger=self.w.trigger[:4], after=self.w.after[:4],
                                stopped=None)
        self.assertIn("the arm neither stopped nor reached its largest budget", self.replay(w))

    def test_a_plain_arm_has_no_trigger_to_replay(self):
        p = NS.chosen(self.b, self.pool, "label", self.rv, TWO_BUDGETS)
        self.assertEqual(TG.replay(self.b, self.pool, TG.Walk(**{
            f.name: getattr(p, f.name) for f in dataclasses.fields(p)}, arm="plain")),
            ["'plain' is no arm with a trigger"])

    def test_the_stage_stops_on_an_arm_that_does_not_replay(self):
        score.replayed(self.b, self.pool, "label", self.rv, self.w, "repeat", "here")
        p = NS.chosen(self.b, self.pool, "label", self.rv)
        score.replayed(self.b, self.pool, "label", self.rv, p, "plain", "here")
        bad = dataclasses.replace(self.w, trigger=[False] * 5)
        with self.assertRaises(RuntimeError):
            score.replayed(self.b, self.pool, "label", self.rv, bad, "repeat", "here")
        other = noise.reviewer(bytes([CODE[SEC]] * 10))
        with self.assertRaises(RuntimeError):
            score.replayed(self.b, self.pool, "label", other, p, "plain", "here")


class TestTheReviewerByCellAndTheIdentity(unittest.TestCase):

    def test_a_reviewer_by_cell_holds_each_cells_first_ticket(self):
        b = two_units()
        got = TG.by_cell(TWO, b.m, b.m.pools["arrivals"])
        # Point 1 takes point 0's T2; cell 3, which the pool never asks, keeps its own.
        self.assertEqual(got, beliefs(10, SEC, T2_TECHNICAL=(0, 1, 8, 9),
                                      T1_GENERAL=(2, 3, 4, 5)))
        run = SimpleNamespace(m=b.m)
        self.assertTrue(G.tickets_alike(run, TWO, got))
        self.assertFalse(G.tickets_alike(run, TWO, TWO))

    def test_under_it_repeat_asks_again_and_builds_what_plain_builds(self):
        b = two_units()
        pool = b.m.pools["arrivals"]
        rc = noise.reviewer(TG.by_cell(TWO, b.m, pool))
        w = TG.walk(b, pool, "label", rc, "repeat", TWO_BUDGETS)
        p = NS.chosen(b, pool, "label", rc, TWO_BUDGETS)
        self.assertEqual((tickets(w), flags(w), w.stopped), ([0, 4, 2, 1, 8], [0, 0, 0, 1, 1], 5))
        self.assertEqual(w.after, [E] * 5)
        self.assertEqual((tickets(p), p.stopped, set(p.aside.values())), ([0, 4, 2], 3, {E}))

    def test_the_identity_holds_on_both_bases(self):
        for b, bel in ((two_units(), TWO), (five_units(), FIVE)):
            n = len(bel)
            ds = [noise.draws(plan.REVIEWER_OFFSET + r, n) for r in range(4)]
            got = G.identity(SimpleNamespace(m=b.m, b=b), bel, ds)
            self.assertEqual(got["problems"], [])
            self.assertGreater(got["new_cells_checked"], 0)

    def test_asking_a_cell_again_alike_moves_no_score(self):
        b = two_units()
        asked = NS.chosen(b, b.m.pools["arrivals"], "label", noise.reviewer(TWO)).asked
        self.assertTrue(G.mean_of_answers(b, asked))

        class Summing(NB.Builder):
            """A builder that adds the answers at a cell instead of averaging them."""

            def evidence(self, t, S, u, reach):
                a, z = self.decisions(S), self.with_unit(S, u)
                return sum((F(self.weight[c] * NB.score_at(t, c, a[c], z[c]))
                            for c in reach if t.answered.get(c)), F(0))
        self.assertFalse(G.mean_of_answers(Summing(b.m), asked))

    def test_choose_reads_only_what_it_is_handed(self):
        self.assertEqual(G.choose_reads(), [])

        def reads_more(b, built, pool, asked_cells):
            return min(b.m.units, key=len) if built.steps else None

        def reads_a_global(b, built, pool, asked_cells):
            return plan.EXTRA if built.steps else None
        with mock.patch.object(NS, "choose", reads_more):
            self.assertEqual(G.choose_reads(), ["choose reads ['m'] off b"])
        with mock.patch.object(NS, "choose", reads_a_global):
            self.assertEqual(G.choose_reads(), ["choose reads ['plan'] besides what it is handed"])

    def test_same_walk(self):
        b = two_units()
        pool = b.m.pools["arrivals"]
        rv = noise.reviewer(TWO)
        w = TG.walk(b, pool, "label", rv, "repeat", TWO_BUDGETS)
        self.assertTrue(G.same_walk(w, TG.walk(two_units(), pool, "label", rv, "repeat",
                                               TWO_BUDGETS)))
        self.assertFalse(G.same_walk(w, dataclasses.replace(w, trigger=[True] * 5)))


class TestTheChecksOnBasesBuiltHere(unittest.TestCase):
    """`AG-g2`'s trigger check and its determinism check, run whole on the two
    bases, each reviewer at random at a quarter on the hand beliefs."""

    def test_they_pass(self):
        for b, bel in ((two_units(), TWO), (five_units(), FIVE)):
            run = SimpleNamespace(m=b.m, b=b)
            ds = [noise.draws(plan.REVIEWER_OFFSET + r, len(bel)) for r in range(5)]
            got = G.check_trigger(run, bel, ds)
            self.assertEqual(got["problems"], [])
            self.assertGreater(got["steps"], 0)
            self.assertEqual(G.twice(run, bel, ds[0]), [])


class TestTriggerNeverNamesTheTruth(unittest.TestCase):

    def test_no_module_the_arms_run_names_it(self):
        for mod in G.CHECKED:
            self.assertEqual(NG.names_leaked(Path(mod.__file__)), [], mod.__name__)

    def test_what_it_imports(self):
        tree = ast.parse((REPO / "again" / "trigger.py").read_text())
        out = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                out |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                out.add((n.module or "") + ":" + ",".join(a.name for a in n.names))
        self.assertEqual(out, {"__future__:annotations", "collections:Counter",
                               "dataclasses:dataclass,field", "fractions:Fraction",
                               "typing:Sequence",
                               "nested.build:EMPTY,Builder,Built,Tally,queue,tally",
                               "nested.material:Material,Pool",
                               "nested.select:Arm,Asked,Reviewer,choose,keep_queue,question",
                               ":plan"})


class TestTheDryRunHandsTheTruthToNoArmOfRepeatOrSpread(unittest.TestCase):
    """The truth enters `again/gates.py` only through `truth_of`, called by
    `check_run` and handed to `gate_ng1_run` and to the two reproductions, both
    of plain. `reproduce_nested` holds its reviewer at rate 0 and reads shares
    through `same_arm`; `reproduce_erring` compares units set aside and reads no
    share. Every arm of repeat and spread is answered from stand-in codes
    (`PLAN_AGAIN.md` §5, rule G)."""

    def setUp(self):
        self.tree = ast.parse((REPO / "again/gates.py").read_text())
        self.funcs = {f.name: f for f in ast.walk(self.tree) if isinstance(f, ast.FunctionDef)}

    def callers(self, name):
        out = set()
        for f in self.funcs.values():
            for c in ast.walk(f):
                if isinstance(c, ast.Call) and (
                        (isinstance(c.func, ast.Name) and c.func.id == name)
                        or (isinstance(c.func, ast.Attribute) and c.func.attr == name)):
                    out.add(f.name)
        return out

    def test_the_truth_is_read_only_to_reproduce_published_figures(self):
        for name in ("space_truth", "reading", "counts", "share", "right", "moved"):
            self.assertEqual(self.callers(name), set(), name)
        self.assertEqual(self.callers("truth_of"), {"check_run"})
        self.assertEqual(self.callers("same_arm"), {"reproduce_nested"})
        self.assertEqual(self.callers("reproduce_nested"), {"check_run"})
        self.assertEqual(self.callers("reproduce_erring"), {"check_run"})
        check_run = self.funcs["check_run"]
        truths = {t.id for n in ast.walk(check_run) if isinstance(n, ast.Assign)
                  and isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute)
                  and n.value.func.attr == "truth_of" for t in n.targets}
        self.assertEqual(truths, {"tr", "btr"})
        users = {c.func.attr if isinstance(c.func, ast.Attribute) else c.func.id
                 for c in ast.walk(check_run) if isinstance(c, ast.Call)
                 and any(isinstance(a, ast.Name) and a.id in truths for a in c.args)}
        self.assertEqual(users, {"gate_ng1_run", "reproduce_nested", "reproduce_erring"})

    def test_the_policys_codes_are_read_in_the_reproductions_alone(self):
        where = {f.name for f in self.funcs.values() for n in ast.walk(f)
                 if isinstance(n, ast.Attribute) and n.attr == "codes"
                 and isinstance(n.value, ast.Name) and n.value.id == "tr"}
        self.assertEqual(where, {"reproduce_nested", "reproduce_erring"})
        named = {f.name for f in self.funcs.values() for n in ast.walk(f)
                 if isinstance(n, (ast.Name, ast.arg))
                 and (n.id if isinstance(n, ast.Name) else n.arg) in ("tr", "btr")}
        self.assertEqual(named, {"check_run", "reproduce_nested", "reproduce_erring"})

    def test_reproduce_nested_holds_its_reviewer_at_rate_0(self):
        held = [c for c in ast.walk(self.funcs["reproduce_nested"]) if isinstance(c, ast.Call)
                and isinstance(c.func, ast.Attribute) and c.func.attr == "held"]
        self.assertEqual(len(held), 1)
        self.assertIsInstance(held[0].args[1], ast.Name)
        self.assertEqual(held[0].args[1].id, "RATE_ZERO")

    def test_reproduce_erring_answers_plain_alone(self):
        f = self.funcs["reproduce_erring"]
        called = {c.func.attr if isinstance(c.func, ast.Attribute) else c.func.id
                  for c in ast.walk(f) if isinstance(c, ast.Call)}
        self.assertIn("chosen", called)
        self.assertNotIn("walk", called)

    def test_every_arm_of_repeat_or_spread_is_answered_from_stand_ins(self):
        walkers = {f.name for f in self.funcs.values() for c in ast.walk(f)
                   if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)
                   and c.func.attr == "walk" and isinstance(c.func.value, ast.Name)
                   and c.func.value.id == "TG"}
        self.assertEqual(walkers, {"check_trigger", "identity", "twice", "gate_ag3_run"})
        for name in walkers:
            args = {a.arg for a in self.funcs[name].args.args}
            self.assertFalse(args & {"tr", "btr"}, name)
        self.assertEqual(self.callers("stand_in_truth"), {"gate_ag3_run"})
        self.assertEqual(self.callers("check_row_reviewers"), {"the_reviewers"})


def stub_run(b, tag="l_r1"):
    return SimpleNamespace(b=b, m=b.m, tag=tag)


class Stub:
    """A table of configurations built by hand: each its units and the points it
    decides right."""

    def __init__(self, rows=None):
        self.rows = rows or []
        self.ids = {frozenset(r[0]): i for i, r in enumerate(self.rows)}

    def __call__(self, S_):
        S_ = frozenset(S_)
        if S_ not in self.ids:
            self.ids[S_] = len(self.rows)
            self.rows.append([sorted(S_), 0])
        return self.ids[S_]

    def aside(self, i):
        return frozenset(self.rows[i][0])

    def right(self, i):
        return self.rows[i][1]

    def share(self, i):
        return F(self.rows[i][1], plan.N_SPACE)


class TestTheStageByHand(unittest.TestCase):

    def setUp(self):
        self.b = two_units()
        self.pool = self.b.m.pools["arrivals"]
        self.w = TG.walk(self.b, self.pool, "label", noise.reviewer(TWO), "repeat", TWO_BUDGETS)
        self.wrong_at_1 = bytes(CODE[T2] if p == 1 else x for p, x in enumerate(TWO))

    def test_an_arms_configuration_at_a_point(self):
        self.assertEqual([score.config_at(self.b, self.w, k) for k in (0, 3, 4, 251)],
                         [E, E, {0}, {0}])
        p = NS.chosen(self.b, self.pool, "label", noise.reviewer(bytes([CODE[SEC]] * 10)),
                      TWO_BUDGETS)
        self.assertEqual(p.aside, {1: {0}, 2: {0, 1}, 4: {0, 1}, 8: {0, 1}})
        self.assertEqual([score.config_at(self.b, p, k) for k in (0, 1, 2, 3, 251)],
                         [E, {0}, {0, 1}, {0, 1}, {0, 1}])

    def test_an_arms_row(self):
        # Every budget of the plan lies past repeat's stop at 5; matched new
        # cells are plain's three, which repeat had asked after 3 answers.
        p = NS.chosen(self.b, self.pool, "label", noise.reviewer(TWO))
        matched = TG.at_new_cells(self.w.asked, min(plan.ROW_BUDGET, len(p.asked)))
        self.assertEqual(matched, 3)
        row = score.arm_row(stub_run(self.b), Stub(), TWO, self.w, matched)
        self.assertEqual(len(row), len(score.COLUMNS["arms"]))
        self.assertEqual(row, [5, 0, 0, 0, 0, 1, 5, 5, 5, 5, 3, 3, 3, 3, 3, 3,
                               0, 0, 0, 0, 0, 2, 2, 2, 2, 1, 2, 2, 2, 2, 0])
        self.assertEqual(score.at(row, "against", "matched"), 1)
        row = score.arm_row(stub_run(self.b), Stub(), self.wrong_at_1, self.w, matched)
        self.assertEqual([score.at(row, "wrong", x) for x in score.POINTS], [1, 1, 1, 1, 0])

    def test_an_arms_questions(self):
        self.assertEqual(score.questions(stub_run(self.b), self.w),
                         [[0, 0, "R2", 0, T2], [4, 2, "R3", 0, T1], [2, 1, "R2", 0, T1],
                          [1, 0, "R2", 1, SEC], [8, 0, "R2", 1, T2]])

    def test_its_trigger_answers(self):
        self.assertEqual(score.events(stub_run(self.b), Stub(), TWO, self.w),
                         [[3, "R2", 0, 0, 1, 0, 1], [4, "R2", 0, 0, 0, None, None]])
        self.assertEqual(score.events(stub_run(self.b), Stub(), self.wrong_at_1, self.w)[0],
                         [3, "R2", 0, 1, 1, 0, 1])
        y = TG.walk(self.b, self.pool, "yes_no", noise.reviewer(TWO), "repeat", TWO_BUDGETS)
        self.assertEqual(score.events(stub_run(self.b), Stub(), TWO, y)[2],
                         [5, "R3", 2, 0, 0, None, None])

    def test_the_trigger_stats(self):
        table = Stub([[[], 100], [[0], 130]])
        evs = [[[3, "R2", 0, 0, 1, 0, 1], [4, "R2", 0, 0, 0, None, None]],
               [[60, "R3", 2, 1, 1, 1, 0]]]
        got = score.trigger_stats(table, evs)
        self.assertEqual(got["50"], {"answers": 2, "wrong": 0, "turned": 1, "moved": 1,
                                     "gained_lost_even": {"turned": [1, 0, 0],
                                                          "moved_only": [0, 0, 0]},
                                     "net_points": 30, "units": {"R2": 2}})
        self.assertEqual((got["all"]["answers"], got["all"]["net_points"],
                          got["all"]["gained_lost_even"]["turned"], got["all"]["units"]),
                         (3, 0, [1, 1, 0], {"R2": 2, "R3": 1}))

    def test_the_second_tickets(self):
        y = TG.walk(self.b, self.pool, "yes_no", noise.reviewer(TWO), "repeat", TWO_BUDGETS)
        got = score.second_tickets(stub_run(self.b), TWO,
                                   {"label": {"repeat": self.w}, "yes_no": {"repeat": y}})
        self.assertEqual(got, {"pool": {"later_tickets": 5, "differ": 1, "cells_split": 1,
                                        "their_weight": 4},
                               "label": {"asked_again": 2, "answered_otherwise": 1},
                               "yes_no": {"asked_again": 3, "answered_otherwise": 1}})

    def test_the_paired_gains(self):
        got = score.gain_summary([3, -1, 0])
        self.assertEqual((got["sum"], got["of"], got["mean"]), (2, 3, "1/201600"))
        self.assertEqual((got["gain"], got["lose"], got["tie"]), (1, 1, 1))
        self.assertEqual(got["spread"], ES.spread([3, -1, 0]))

    def test_the_units_an_arm_moves_and_the_reviewers_it_carries_across_a_line(self):
        below = floor(F(7, 10) * plan.N_SPACE)
        above = floor(F(8, 10) * plan.N_SPACE)
        table = Stub([[[], below], [[0], above]])
        row = lambda i: [i if c.startswith("configuration@") else 0
                         for c in score.COLUMNS["arms"]]
        xs, ys = [row(1), row(0), row(1)], [row(0), row(1), row(1)]
        run = stub_run(self.b)
        got = score.moved(run, table, xs, ys, "50")
        self.assertEqual(got, {"units": {"R2": [1, 1]}, "reviewers_moving": 2})
        got = score.crossing(run, table, xs, ys, "NE-a", "50")
        self.assertEqual(got["below_under_plain"], [0])
        self.assertEqual(got["lifted"], {"0": {"set_aside": ["R2"], "kept": [],
                                               "points": above - below}})
        self.assertEqual(got["dropped"], {"1": {"set_aside": [], "kept": ["R2"],
                                                "points": below - above}})


def arm_row_at(cfg):
    r = [0] * len(score.COLUMNS["arms"])
    r[score.COLUMNS["arms"].index("configuration@50")] = cfg
    return r


def staged(repeat, spread):
    """Every run's 200 reviewers: plain's configuration decides no point right,
    and repeat's and spread's decide `repeat[t][r]` and `spread[t][r]` points."""
    out = {}
    for t in plan.L_RUNS:
        configurations = [[[], 0]]
        rows = {kind: {arm: [] for arm in plan.ARMS} for kind in plan.KINDS}
        for kind in plan.KINDS:
            for r in range(plan.ROW_REVIEWERS):
                rows[kind]["plain"].append(arm_row_at(0))
                for arm, gains in (("repeat", repeat[t]), ("spread", spread[t])):
                    configurations.append([[], gains[r]])
                    rows[kind][arm].append(arm_row_at(len(configurations) - 1))
        out[t] = {"reviewers": rows, "configurations": configurations}
    return out


def each(g, **runs):
    """Every reviewer of every run gains `g`, but where a run is handed its own."""
    return {t: runs.get(t, [g] * plan.ROW_REVIEWERS) for t in plan.L_RUNS}


def one_of(first, rest=0):
    return [first] + [rest] * (plan.ROW_REVIEWERS - 1)


def two_of(first, second, rest=0):
    return [first, second] + [rest] * (plan.ROW_REVIEWERS - 2)


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def test_a_gain_from_every_reviewer_holds_firmly(self):
        v = score.verdicts(staged(each(1), each(2)))
        for row in plan.ROWS:
            self.assertTrue(v[row]["holds"] and not v[row]["thin"], row)
            self.assertEqual(v[row]["verdict"], "holds")
        r = v["AG-a"]
        self.assertEqual((r["arm"], r["comparator"], r["kind"], r["shape"], r["rate"]),
                         ("repeat", "plain", "label", "random", "1/4"))
        self.assertEqual((r["reviewers"], r["pool"], r["budget"], r["line"], r["holds_at"]),
                         (200, "arrivals", 50, 0, ">"))
        p = r["per_run"]["l_r1"]
        self.assertEqual((p["sum"], p["of"], p["mean"], p["mean_points"]),
                         (200, 200, "1/134400", 1.0))
        self.assertEqual((p["gain"], p["lose"], p["tie"], p["least"], p["most"]),
                         (200, 0, 0, 1, 1))
        self.assertEqual(len(p["per_reviewer"]), 200)

    def test_one_reviewer_carrying_a_run_holds_thin(self):
        v = score.verdicts(staged(each(1, l_r2=one_of(200)), each(2)))
        self.assertTrue(v["AG-a"]["holds"])
        self.assertTrue(v["AG-a"]["thin"])
        self.assertTrue(v["AG-a"]["per_run"]["l_r2"]["thin"])
        self.assertFalse(v["AG-a"]["per_run"]["l_r1"]["thin"])
        # The same reviewer is no longer thin once the others gain too.
        v = score.verdicts(staged(each(1, l_r2=one_of(200, 1)), each(2)))
        self.assertFalse(v["AG-a"]["thin"])

    def test_a_tie_refutes(self):
        v = score.verdicts(staged(each(1, l_r1=each(0)["l_r1"]), each(2)))
        self.assertFalse(v["AG-a"]["holds"])
        self.assertEqual(v["AG-a"]["verdict"], "refuted")
        self.assertFalse(v["AG-a"]["thin"])
        self.assertTrue(v["AG-c"]["holds"])

    def test_a_refutation_one_reviewer_would_turn_is_thin(self):
        v = score.verdicts(staged(each(1, l_r1=two_of(-2, 1)), each(2)))
        self.assertFalse(v["AG-a"]["holds"])
        self.assertTrue(v["AG-a"]["thin"])

    def test_a_refutation_with_one_firm_run_is_not_thin(self):
        v = score.verdicts(staged(each(1, l_r1=two_of(-2, 1), l_r2=each(0)["l_r2"]), each(2)))
        self.assertFalse(v["AG-a"]["holds"])
        self.assertFalse(v["AG-a"]["thin"])
        v = score.verdicts(staged(each(1, l_r1=two_of(-2, 1), l_r2=two_of(-3, 1)), each(2)))
        self.assertTrue(v["AG-a"]["thin"])

    def test_spread_over_repeat_is_their_difference_run_by_run(self):
        v = score.verdicts(staged(each(1), each(3)))
        for t in plan.L_RUNS:
            self.assertEqual(v["AG-e"]["per_run"][t]["sum"],
                             v["AG-c"]["per_run"][t]["sum"] - v["AG-a"]["per_run"][t]["sum"])
        v = score.verdicts(staged(each(3), each(1)))
        self.assertTrue(v["AG-a"]["holds"] and v["AG-c"]["holds"])
        self.assertFalse(v["AG-e"]["holds"] or v["AG-f"]["holds"])


class TestNothingIsMeasuredOrWrittenUnsigned(unittest.TestCase):

    def test_the_stage_refuses_before_anything(self):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             mock.patch.object(G, "run_all",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write:
            with self.assertRaises(SystemExit):
                score.main([])
        checks.assert_not_called()
        write.assert_not_called()

    def test_the_dry_run_writes_nothing_and_answers_nothing(self):
        with mock.patch.object(G, "run_all",
                               return_value=SimpleNamespace(blocking_pass=True)), \
             mock.patch.object(G, "report"), \
             mock.patch.object(score, "print_counts"), \
             mock.patch.object(score, "stage_run",
                               side_effect=AssertionError("answered")) as stage, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             mock.patch("builtins.print"):
            self.assertEqual(score.main(["--dry-run"]), 0)
        write.assert_not_called()
        stage.assert_not_called()

    def test_a_failed_check_stops_the_dry_run(self):
        with mock.patch.object(G, "run_all",
                               return_value=SimpleNamespace(blocking_pass=False)), \
             mock.patch.object(G, "report"), \
             mock.patch.object(score, "print_counts"), \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")), \
             mock.patch("builtins.print"):
            with self.assertRaises(SystemExit):
                score.main(["--dry-run"])


if __name__ == "__main__":
    unittest.main()
