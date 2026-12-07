"""
PLAN_ERRING.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9 and the counts of §1, so that moving one after a figure
    exists is visible in a diff; and that `PLAN_NESTED.md`'s are imported, the
    same objects, never retyped.
  * The gate: it reads every signature line, and the writer exits on an
    unsigned plan before it measures, builds or writes anything.
  * The coins by hand: each draw read as its whole number of 2**-53, so a
    coin's twentieth is the exact floor of twenty times it.
  * The reviewers by hand: where each shape errs and what it names there, at
    rate 0, toward a lean that decides nothing, and that the rates nest.
  * `ER-g2`'s check of the reviewers passes on stand-in codes, and catches a
    reviewer who errs elsewhere.
  * A chosen arm on a base built here asks a reviewer who errs, and its answers
    are that reviewer's beliefs.
  * That `noise.py` names no truth, in a name or a string literal, and what it
    imports.
  * That `erring/gates.py`, which the dry run runs, hands the truth only to the
    reproduction at rate 0 and to `NE-g1`, and reads no configuration's share
    under a reviewer who errs (`PLAN_ERRING.md` §5, rule G).
  * The stage's pieces by hand: what an answer gets wrong, an arm's row, the
    record's layout, and the verdicts and labels at their edges.

**No test here answers a question with the hidden policy.**
"""

from __future__ import annotations

import ast
import json
import random
import tempfile
import unittest
from fractions import Fraction as F
from math import floor
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from corrections import hierarchy as H
from erring import gates, noise, plan, score
from harness.domain import ACTIONS
from nested import build as NB
from nested import material as NM
from nested import plan as NP
from nested import select as NS

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SEC, T2, T1 = "SECURITY_INCIDENT", "T2_TECHNICAL", "T1_GENERAL"
NONE = NM.NONE


def base(rules, n, arrivals=None):
    """A builder over a base built by hand, as `tests/test_nested.py` builds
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


def hand_draws(twentieth, seventh, r=0):
    return noise.Draws(reviewer=r, twentieth=bytes(twentieth), seventh=bytes(seventh),
                       whole=True)


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual(plan.PLAN, Path("PLAN_ERRING.md"))
        self.assertEqual(plan.OUT, Path("results_erring"))
        self.assertEqual(plan.SCORE_PATH, Path("results_erring/score.json"))
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_plan_nesteds_are_imported_not_retyped(self):
        for name in ("L_RUNS", "N_SPACE", "RANKING_INDEX", "UNIT_ORDER", "DEFAULT",
                     "SET_ASIDE_ABOVE", "BUDGETS", "ROW_BUDGET", "DRAWS", "DRAW_SEED",
                     "DRAW_OFFSET", "NE_A_LINE", "NE_D_LINE"):
            self.assertIs(getattr(plan, name), getattr(NP, name), name)
        self.assertEqual(plan.L_RUNS, ("l_r1", "l_r2", "l_r3"))
        self.assertEqual(plan.N_SPACE, 134400)
        self.assertEqual((plan.BUDGETS, plan.ROW_BUDGET), ((10, 50, 100, 251), 50))
        self.assertEqual((plan.DRAWS, plan.DRAW_SEED), (25, 21000))
        self.assertEqual((plan.DRAW_OFFSET[("arrivals", "label")],
                          plan.DRAW_OFFSET[("arrivals", "yes_no")]), (0, 100))

    def test_the_questions_and_the_reviewers(self):
        self.assertEqual((plan.POOL, plan.KINDS), ("arrivals", ("label", "yes_no")))
        self.assertEqual(plan.SHAPES, ("random", "guard", "keep"))
        self.assertEqual(plan.RATES, (F(0), F(1, 20), F(1, 10), F(3, 20), F(1, 5), F(1, 4),
                                      F(3, 10), F(2, 5), F(1, 2), F(3, 5), F(3, 4)))
        self.assertTrue(all(isinstance(p, F) for p in plan.RATES))
        self.assertEqual(plan.ROW_RATE, F(1, 4))
        self.assertEqual(plan.DRAWN_RATES, (F(1, 4), F(1, 2)))
        self.assertTrue(set(plan.DRAWN_RATES) <= set(plan.RATES))
        self.assertEqual((plan.REVIEWERS, plan.REVIEWER_SEED), (25, 22000))
        self.assertEqual((plan.TWENTIETHS, plan.TOLERANCE), (20, F(1, 100)))
        self.assertEqual([noise.twentieths(p) for p in plan.RATES],
                         [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15])

    def test_the_seed_is_no_earlier_plans(self):
        self.assertGreater(plan.REVIEWER_SEED, NP.DRAW_SEED + max(NP.DRAW_OFFSET.values())
                           + NP.RANDOM_UNITS_OFFSET + plan.DRAWS)
        self.assertEqual(gates.STAND_IN_SEED, plan.REVIEWER_SEED - 1)

    def test_the_rows(self):
        self.assertEqual(plan.ROW_COUNT, 20)
        self.assertEqual(plan.THIN_COUNTS, (19, 20))
        self.assertEqual(plan.ROWS, {"ER-a": ("random", "label", "NE-a"),
                                     "ER-b": ("random", "yes_no", "NE-a"),
                                     "ER-c": ("random", "label", "NE-d"),
                                     "ER-d": ("random", "yes_no", "NE-d"),
                                     "ER-e": ("guard", "label", "NE-a"),
                                     "ER-f": ("keep", "yes_no", "NE-a")})
        self.assertIs(plan.LINES["NE-a"], NP.NE_A_LINE)
        self.assertIs(plan.LINES["NE-d"], NP.NE_D_LINE)
        self.assertEqual(gates.lines_are_nested(), [])

    def test_the_lines_print_as_section_0_does(self):
        self.assertEqual([f"{float(plan.NE_A_LINE[t]):.4f}" for t in plan.L_RUNS],
                         ["0.7495", "0.6861", "0.6783"])
        self.assertEqual([f"{float(plan.NE_D_LINE[t]):.4f}" for t in plan.L_RUNS],
                         ["0.7796", "0.7091", "0.7725"])

    def test_the_stand_ins(self):
        self.assertEqual(plan.STAND_INS, ("keep", "guard"))
        self.assertEqual(plan.STAND_IN_REVIEWERS, 5)

    def test_section_1s_units_and_counts(self):
        sec4, t2 = ("SECURITY_INCIDENT",), ("T2_TECHNICAL",)
        self.assertEqual(plan.UNITS_TABLE, {
            "l_r1": {"R0061": ("set aside", (150, 120), sec4 * 2),
                     "R0085": ("kept", (840, 840), t2 * 2)},
            "l_r2": {"R0265": ("set aside", (425, 150), t2 * 2),
                     "R0120": ("kept", (315, 315), t2 * 2),
                     "R0029": ("kept", (820, 640), t2 * 2)},
            "l_r3": {"R0104": ("set aside", (315, 315, 220, 200), sec4 * 4),
                     "R0016": ("set aside", (75, 25, 20), sec4 * 3),
                     "R0210": ("kept", (1640, 840, 582), t2 * 3)}})
        self.assertEqual(plan.ONE_CELL, {
            "l_r1": {"askable": [29, 35555], "one_cell": [9, 5625], "keyword": {}},
            "l_r2": {"askable": [31, 40360], "one_cell": [11, 14125],
                     "keyword": {"R0265": 10080, "R0048": 2520}},
            "l_r3": {"askable": [17, 27215], "one_cell": [8, 1690], "keyword": {}}})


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


class TestTheCoinsByHand(unittest.TestCase):

    def test_each_draw_is_read_exactly(self):
        n = 2000
        d = noise.draws(3, n)
        self.assertTrue(d.whole)
        rng = random.Random(plan.REVIEWER_SEED + 3)
        for x in range(n):
            coin, pick = rng.random(), rng.random()
            self.assertEqual(d.twentieth[x], floor(F(coin) * 20))
            self.assertEqual(d.seventh[x], floor(F(pick) * 7))

    def test_the_draws_are_the_same_drawn_twice(self):
        self.assertEqual(noise.draws(7, 500), noise.draws(7, 500))
        self.assertNotEqual(noise.draws(7, 500).twentieth, noise.draws(8, 500).twentieth)

    def test_their_ranges(self):
        d = noise.draws(0, 5000)
        self.assertEqual((min(d.twentieth), max(d.twentieth)), (0, 19))
        self.assertEqual((min(d.seventh), max(d.seventh)), (0, 6))
        self.assertEqual(len(noise.draws(1).twentieth), plan.N_SPACE)

    def test_a_rate_is_a_whole_number_of_twentieths(self):
        self.assertEqual(noise.twentieths(F(1, 4)), 5)
        self.assertEqual(noise.twentieths(F(0)), 0)
        self.assertEqual(noise.twentieths(F(1)), 20)
        for bad in (F(1, 3), F(21, 20), F(-1, 20)):
            with self.assertRaises(ValueError):
                noise.twentieths(bad)


class TestTheReviewersByHand(unittest.TestCase):
    """Five points; the coins' twentieths 0, 4, 5, 19 and 10."""

    d = hand_draws([0, 4, 5, 19, 10], [0, 6, 3, 2, 1])
    codes = bytes([0, 1, 7, 3, 2])
    lean = bytes([0, 5, NONE, 3, 4])

    def test_rate_0_holds_the_codes(self):
        for shape in plan.SHAPES:
            self.assertEqual(noise.held(shape, F(0), self.d, self.codes, self.lean), self.codes)

    def test_at_random_below_the_rate_one_of_the_seven_others(self):
        # 1/4 is five twentieths: points 0 and 1. The seventh picks among the
        # seven queues other than the code, in ACTIONS' order.
        self.assertEqual(noise.held("random", F(1, 4), self.d, self.codes),
                         bytes([1, 7, 7, 3, 2]))
        every = noise.held("random", F(1), self.d, self.codes)
        self.assertTrue(all(a != c for a, c in zip(every, self.codes)))
        self.assertEqual(every, bytes([1, 7, 3, 2, 1]))

    def test_toward_a_lean_its_decision_where_it_is_another_queue(self):
        # Point 0: the lean is the code. Point 2: the lean decides nothing.
        self.assertEqual(noise.held("guard", F(1, 4), self.d, self.codes, self.lean),
                         bytes([0, 5, 7, 3, 2]))
        self.assertEqual(noise.held("keep", F(3, 4), self.d, self.codes, self.lean),
                         bytes([0, 5, 7, 3, 4]))
        self.assertEqual(noise.held("keep", F(1), self.d, self.codes, self.lean),
                         bytes([0, 5, 7, 3, 4]))

    def test_the_rates_nest(self):
        d = noise.draws(5, 3000)
        codes = bytes(random.Random(1).choices(range(len(ACTIONS)), k=3000))
        lean = bytes(random.Random(2).choices(list(range(len(ACTIONS))) + [NONE], k=3000))
        for shape in plan.SHAPES:
            before = None
            for p in plan.RATES:
                h = noise.held(shape, p, d, codes, lean)
                errs = {x for x in range(3000) if h[x] != codes[x]}
                if before is not None:
                    self.assertTrue(before[0] <= errs, (shape, p))
                    self.assertTrue(all(h[x] == before[1][x] for x in before[0]), (shape, p))
                before = (errs, h)

    def test_what_a_reviewer_refuses(self):
        with self.assertRaises(ValueError):
            noise.held("random", F(1, 4), self.d, self.codes[:4])
        with self.assertRaises(ValueError):
            noise.held("random", F(1, 4), self.d, bytes([0, 1, NONE, 3, 2]))
        with self.assertRaises(ValueError):
            noise.held("guard", F(1, 4), self.d, self.codes)
        with self.assertRaises(ValueError):
            noise.held("keep", F(1, 4), self.d, self.codes, self.lean[:3])
        with self.assertRaises(ValueError):
            noise.held("contrarian", F(1, 4), self.d, self.codes, self.lean)
        with self.assertRaises(ValueError):
            noise.held("random", F(1, 3), self.d, self.codes)

    def test_a_reviewer_reads_its_beliefs(self):
        rv = noise.reviewer(bytes([0, 5, 7]))
        self.assertEqual([rv(x) for x in range(3)], [ACTIONS[0], ACTIONS[5], ACTIONS[7]])


class TestTheMasks(unittest.TestCase):

    def test_differ_below_decided(self):
        self.assertEqual(gates.differ(bytes([0, 1, 2]), bytes([0, 2, 2])).to_bytes(3, "big"),
                         bytes([0, 1, 0]))
        self.assertEqual(gates.below(bytes([0, 4, 5, 19]), 5).to_bytes(4, "big"),
                         bytes([1, 1, 0, 0]))
        self.assertEqual(gates.decided(bytes([0, NONE, 7])).to_bytes(3, "big"),
                         bytes([1, 0, 1]))
        with self.assertRaises(ValueError):
            gates.differ(bytes([0]), bytes([0, 1]))


class TestTheCheckOfTheReviewers(unittest.TestCase):
    """`ER-g2`'s check, on the stand-in codes and two seeded leans, over the
    whole space, for two reviewers."""

    @classmethod
    def setUpClass(cls):
        cls.codes = gates.stand_in_codes()
        rng = random.Random(5)
        cls.leans = {"guard": bytes(rng.choices(list(range(len(ACTIONS))) + [NONE],
                                                k=plan.N_SPACE)),
                     "keep": bytes(rng.choices(range(len(ACTIONS)), k=plan.N_SPACE))}
        cls.ds = [noise.draws(r) for r in range(2)]

    def test_the_stand_in_codes_are_queues(self):
        self.assertEqual(len(self.codes), plan.N_SPACE)
        self.assertLess(max(self.codes), len(ACTIONS))
        self.assertEqual(gates.stand_in_codes(), self.codes)

    def test_it_passes_on_the_reviewers_of_section_3(self):
        self.assertEqual(gates.check_reviewers(self.codes, self.leans, self.ds), [])

    def test_it_catches_a_reviewer_who_never_errs(self):
        def lazy(shape, p, d, codes, lean=None):
            return bytes(codes)
        with mock.patch.object(noise, "held", lazy):
            got = gates.check_reviewers(self.codes, self.leans, self.ds[:1])
        self.assertTrue(any("errs elsewhere" in p for p in got))

    def test_it_catches_an_error_that_names_the_code(self):
        real = noise.held

        def back(shape, p, d, codes, lean=None):
            h = bytearray(real(shape, p, d, codes, lean))
            if shape == "random" and p == F(1, 2):
                x = next(i for i in range(len(h)) if h[i] != codes[i])
                h[x] = codes[x]
            return bytes(h)
        with mock.patch.object(noise, "held", back):
            got = gates.check_reviewers(self.codes, self.leans, self.ds[:1])
        self.assertTrue(got)

    def test_the_stand_in_truth_fills_what_no_rule_decides(self):
        leans = {"keep": bytes([1, NONE, 3]), "guard": bytes([NONE, 2, 3])}
        with mock.patch.object(gates, "stand_in_codes", return_value=bytes([6, 6, 6])):
            self.assertEqual(gates.stand_in_truth(leans, "keep"), bytes([1, 6, 3]))
            self.assertEqual(gates.stand_in_truth(leans, "guard"), bytes([6, 2, 3]))


class TestAChosenArmAsksAReviewerWhoErrs(unittest.TestCase):

    def test_its_answers_are_the_reviewers_beliefs(self):
        b = base([("R1", SEC, range(8)), ("R2", T2, range(4)), ("R3", T1, (4, 5))], 8)
        pool = b.m.pools["space"]
        codes = bytes([ACTIONS.index(SEC)] * 8)
        d = noise.draws(0, 8)
        for p in (F(0), F(1, 2), F(3, 4)):
            beliefs = noise.held("random", p, d, codes)
            for kind in plan.KINDS:
                arm = NS.chosen(b, pool, kind, noise.reviewer(beliefs), (1, 2, 4))
                self.assertEqual(NS.replay(b, pool, arm, True), [])
                for a in arm.asked:
                    said = ACTIONS[beliefs[a.ticket]]
                    want = said if kind == "label" else ("yes" if said == a.about else "no")
                    self.assertEqual(a.answer, want)


class TestNoiseNeverNamesTheTruth(unittest.TestCase):

    def test_it_names_none(self):
        self.assertEqual(gates.CHECKED, (noise,))
        self.assertEqual(gates.NG.names_leaked(Path(noise.__file__)), [])

    def test_what_it_imports(self):
        tree = ast.parse((REPO / "erring" / "noise.py").read_text())
        out = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                out |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                out.add((n.module or "") + ":" + ",".join(a.name for a in n.names))
        self.assertEqual(out, {"__future__:annotations", "random", "dataclasses:dataclass",
                               "fractions:Fraction", "typing:Callable",
                               "harness.domain:ACTIONS", "nested.material:NONE", ":plan"})


class TestTheDryRunReadsNoShareUnderAReviewerWhoErrs(unittest.TestCase):
    """The truth enters `erring/gates.py` only through `truth_of`, called by
    `check_run` and handed to `gate_ng1_run` and `reproduce`. `reproduce` holds
    every reviewer at rate 0, and only `same_arm`, which it calls, reads a share.
    Every other arm is answered from stand-in codes (`PLAN_ERRING.md` §5, rule
    G)."""

    def setUp(self):
        self.tree = ast.parse((REPO / "erring/gates.py").read_text())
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
        self.assertEqual(self.callers("space_truth"), set())
        self.assertEqual(self.callers("truth_of"), {"check_run"})
        self.assertEqual(self.callers("reading"), {"same_arm"})
        self.assertEqual(self.callers("counts"), set())
        self.assertEqual(self.callers("moved"), set())
        self.assertEqual(self.callers("same_arm"), {"reproduce"})
        self.assertEqual(self.callers("reproduce"), {"check_run"})
        check_run = self.funcs["check_run"]
        truths = {t.id for n in ast.walk(check_run) if isinstance(n, ast.Assign)
                  and isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute)
                  and n.value.func.attr == "truth_of" for t in n.targets}
        self.assertEqual(truths, {"tr", "btr"})
        users = {c.func.attr if isinstance(c.func, ast.Attribute) else c.func.id
                 for c in ast.walk(check_run) if isinstance(c, ast.Call)
                 and any(isinstance(a, ast.Name) and a.id in truths for a in c.args)}
        self.assertEqual(users, {"gate_ng1_run", "reproduce"})

    def test_reproduce_holds_every_reviewer_at_rate_0(self):
        held = [c for c in ast.walk(self.funcs["reproduce"]) if isinstance(c, ast.Call)
                and isinstance(c.func, ast.Attribute) and c.func.attr == "held"]
        self.assertEqual(len(held), 2)
        for c in held:
            self.assertIsInstance(c.args[1], ast.Name)
            self.assertEqual(c.args[1].id, "RATE_ZERO")
        self.assertEqual(gates.RATE_ZERO, 0)

    def test_the_policys_codes_are_read_in_reproduce_alone(self):
        where = {f.name for f in self.funcs.values() for n in ast.walk(f)
                 if isinstance(n, ast.Attribute) and n.attr == "codes"
                 and isinstance(n.value, ast.Name) and n.value.id == "tr"}
        self.assertEqual(where, {"reproduce"})

    def test_every_other_reviewer_is_handed_stand_in_codes(self):
        for name in ("check_reviewers", "twice", "gate_eg3_run"):
            args = {a.arg for a in self.funcs[name].args.args}
            self.assertNotIn("tr", args, name)
        self.assertEqual(self.callers("stand_in_truth"), {"check_run", "gate_eg3_run"})
        self.assertEqual(self.callers("check_reviewers"), {"check_run"})


class TestTheStageByHand(unittest.TestCase):

    def test_what_an_answer_gets_wrong(self):
        codes = bytes([ACTIONS.index(SEC), ACTIONS.index(T2)])
        asked = [NS.Asked(0, 0, None, SEC), NS.Asked(1, 1, None, SEC),
                 NS.Asked(0, 0, T2, "no"), NS.Asked(0, 0, SEC, "no"),
                 NS.Asked(1, 1, T2, "yes"), NS.Asked(1, 1, SEC, "yes")]
        self.assertEqual(score.wrong(codes, asked), [0, 1, 0, 1, 0, 1])

    def test_an_arms_row(self):
        b = base([("R1", SEC, range(8)), ("R2", T2, range(4)), ("R3", T1, (4, 5))], 8)
        pool = b.m.pools["space"]
        codes = bytes([ACTIONS.index(SEC)] * 8)
        arm = NS.chosen(b, pool, "label", noise.reviewer(codes), score.BUDGETS)

        class Ids:
            def __init__(self):
                self.ids = {}

            def __call__(self, S_):
                return self.ids.setdefault(S_, len(self.ids))
        row = score.arm_row(SimpleNamespace(b=b), Ids(), codes, arm)
        self.assertEqual(len(row), len(score.COLUMNS["arms"]))
        self.assertEqual(row[0], 2)                               # it stopped after two
        self.assertEqual([score.at(row, "asked", k) for k in score.BUDGETS], [2, 2, 2, 2])
        self.assertEqual([score.at(row, "wrong", k) for k in score.BUDGETS], [0, 0, 0, 0])
        self.assertEqual([score.at(row, "against", k) for k in score.BUDGETS], [0, 0, 0, 0])
        wrongly = bytes([ACTIONS.index(T2)] * 8)
        row = score.arm_row(SimpleNamespace(b=b), Ids(), wrongly, arm)
        self.assertEqual([score.at(row, "wrong", k) for k in score.BUDGETS], [2, 2, 2, 2])

    def test_spread(self):
        self.assertEqual(score.spread(list(range(25))), [0, 6, 12, 18, 24])
        self.assertEqual(score.spread([]), [])

    def test_the_record_reads_back_and_keeps_a_row_a_line(self):
        x = {"a": [[1, 2, [3, 4]], [5, 6, []]], "b": {"c": [1, 2], "d": "x"}, "e": [],
             "f": [{"g": 1}], "h": [[[1, 2]], [[3]]], "t": [[1, 2], [3, 4]],
             "m": [1, {"n": 2}]}
        text = score.dumps(x)
        self.assertEqual(json.loads(text), x)
        self.assertIn("\n  [1,2,[3,4]],\n", text)        # a row holding a list stays whole
        self.assertIn("\n  [1,2],\n  [3,4]\n", text)     # a table, one row a line
        self.assertIn("\n   [1,2]\n", text)               # a table of tables, likewise
        self.assertIn('"c": [1,2]', text)
        self.assertIn('"e": []', text)


def runs(counts):
    """Every run's reviewers at the row rate: `counts[t]` above every line, the
    rest at a share below every line."""
    out = {}
    for t in plan.L_RUNS:
        hi, lo = F(99, 100), F(1, 100)
        shares = [hi] * counts[t] + [lo] * (plan.REVIEWERS - counts[t])
        out[t] = {"at_the_row_rate": {s: {k: [as_text(x) for x in shares] for k in plan.KINDS}
                                      for s in plan.SHAPES}}
    return out


def as_text(x):
    return f"{x.numerator}/{x.denominator}"


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def test_twenty_one_in_every_run_holds_firmly(self):
        v = score.verdicts(runs({t: 21 for t in plan.L_RUNS}))
        self.assertTrue(all(v[r]["holds"] and not v[r]["thin"] for r in plan.ROWS))
        self.assertTrue(all(v[r]["verdict"] == "holds" for r in plan.ROWS))
        self.assertEqual(v["ER-f"]["shape"], "keep")
        self.assertEqual(v["ER-f"]["kind"], "yes_no")
        self.assertEqual(v["ER-c"]["line"], "NE-d")
        self.assertEqual(v["ER-a"]["per_run"]["l_r1"]["line"], "20147/26880")

    def test_twenty_holds_thin(self):
        v = score.verdicts(runs({"l_r1": 25, "l_r2": 20, "l_r3": 25}))
        self.assertTrue(v["ER-a"]["holds"])
        self.assertTrue(v["ER-a"]["thin"])
        self.assertEqual(v["ER-a"]["per_run"]["l_r2"]["count"], 20)

    def test_nineteen_refutes_thin(self):
        v = score.verdicts(runs({"l_r1": 25, "l_r2": 19, "l_r3": 25}))
        self.assertFalse(v["ER-a"]["holds"])
        self.assertEqual(v["ER-a"]["verdict"], "refuted")
        self.assertTrue(v["ER-a"]["thin"])

    def test_a_refutation_with_one_firm_run_is_not_thin(self):
        v = score.verdicts(runs({"l_r1": 18, "l_r2": 19, "l_r3": 25}))
        self.assertFalse(v["ER-a"]["holds"])
        self.assertFalse(v["ER-a"]["thin"])

    def test_at_a_line_the_claim_loses(self):
        line = plan.NE_A_LINE["l_r1"]
        r = runs({t: 25 for t in plan.L_RUNS})
        r["l_r1"]["at_the_row_rate"]["random"]["label"] = [as_text(line)] * plan.REVIEWERS
        v = score.verdicts(r)
        self.assertEqual(v["ER-a"]["per_run"]["l_r1"]["count"], 0)
        self.assertFalse(v["ER-a"]["holds"])
        self.assertTrue(v["ER-b"]["holds"])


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

    def test_the_dry_run_writes_nothing_and_answers_nothing(self):
        with mock.patch.object(gates, "run_all",
                               return_value=SimpleNamespace(blocking_pass=True)), \
             mock.patch.object(gates, "report"), \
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
        with mock.patch.object(gates, "run_all",
                               return_value=SimpleNamespace(blocking_pass=False)), \
             mock.patch.object(gates, "report"), \
             mock.patch.object(score, "print_counts"), \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")), \
             mock.patch("builtins.print"):
            with self.assertRaises(SystemExit):
                score.main(["--dry-run"])


if __name__ == "__main__":
    unittest.main()
