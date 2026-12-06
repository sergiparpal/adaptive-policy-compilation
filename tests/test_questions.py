"""
PLAN_QUESTIONS.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, the lines of §0 and the material of §1, so that moving
    one after a figure exists is visible in a diff.
  * The gate: it reads every signature line, and the writer exits on an
    unsigned plan before it measures, builds or writes anything.
  * The scores' bit-sliced arithmetic, against a plain count.
  * The chosen arm by hand, on boards built here: its ties, its committee that
    widens, its stop, and the closure of a cell whose answers move no ranking
    against another.
  * The drawn arms by hand: seeded, nested, skipping a pair after a *yes*, and
    asking only about a queue some ranking decides.
  * That `select.py` names no truth, in a name or a string literal, and that
    the check catches a subscript.
  * That `questions/gates.py`, which the dry run runs, answers the arms only
    through the stand-in reviewers, and reads the truth only to check shares.
  * The stage's verdicts and labels at their edges, on results built by hand.

**No test here answers a question with the hidden policy.**
"""

from __future__ import annotations

import ast
import random
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from harness.domain import ACTIONS
from questions import candidates, gates, plan, score, select

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
A, B, C, D = "T1_GENERAL", "T2_TECHNICAL", "T3_ENGINEERING", "BILLING_SPECIALIST"


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_inputs_and_the_questions(self):
        self.assertEqual(plan.PLAN, Path("PLAN_QUESTIONS.md"))
        self.assertEqual(plan.L_RUNS, ("l_r1", "l_r2", "l_r3"))
        self.assertEqual((plan.N_SPACE, plan.N_RANKINGS, plan.CONSTRUCTION),
                         (134400, 40320, "pulled"))
        self.assertEqual(plan.POOLS, ("arrivals", "space"))
        self.assertEqual(plan.KINDS, ("yes_no", "label"))
        self.assertEqual(plan.BUDGETS, (10, 50, 100, 251))
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_draws(self):
        self.assertEqual((plan.DRAWS, plan.DRAW_SEED), (25, 20000))
        self.assertEqual(plan.DRAW_OFFSET, {("arrivals", "label"): 0, ("arrivals", "yes_no"): 100,
                                            ("space", "label"): 200, ("space", "yes_no"): 300})
        self.assertEqual(select.seed_of("space", "yes_no", 24), 20324)

    def test_the_rows_budgets_arms_and_runs(self):
        self.assertEqual(plan.ROWS, ("QU-a", "QU-b", "QU-c", "QU-d", "QU-e", "QU-f"))
        self.assertEqual(plan.ROW_BUDGET, {"QU-a": 50, "QU-b": 50, "QU-c": 50, "QU-d": 10,
                                           "QU-e": 251, "QU-f": 50})
        yes_no = ("arrivals", "yes_no")
        self.assertEqual(plan.ROW_ARM, {"QU-a": yes_no, "QU-b": yes_no, "QU-c": yes_no,
                                        "QU-d": yes_no, "QU-e": ("arrivals", "label"),
                                        "QU-f": ("space", "yes_no")})
        two = ("l_r1", "l_r2")
        self.assertEqual(plan.ROW_RUNS, {"QU-a": two, "QU-b": plan.L_RUNS, "QU-c": plan.L_RUNS,
                                         "QU-d": plan.L_RUNS, "QU-e": plan.L_RUNS, "QU-f": two})

    def test_the_lines_of_section_0(self):
        self.assertEqual(plan.QU_A_LINE, {"l_r1": F(10193, 13440), "l_r2": F(3361, 5376)})
        self.assertEqual(plan.QU_F_LINE, plan.QU_A_LINE)
        self.assertEqual(plan.QU_B_LINE, {"l_r1": F(20147, 26880), "l_r2": F(9221, 13440),
                                          "l_r3": F(8047, 13440)})
        self.assertEqual(plan.QU_D_LINE, {"l_r1": F(751, 1680), "l_r2": F(14207, 26880),
                                          "l_r3": F(4751, 8960)})
        self.assertEqual(plan.QU_E_TOLERANCE, F(1, 200))
        self.assertEqual(plan.QU_E_LINE, {"l_r1": F(5239, 6720) - F(1, 200),
                                          "l_r2": F(2723, 3840) - F(1, 200),
                                          "l_r3": F(8297, 13440) - F(1, 200)})

    def test_the_lines_print_as_section_0_does(self):
        printed = {"QU-a": ("0.7584", "0.6252"), "QU-b": ("0.7495", "0.6861", "0.5987"),
                   "QU-d": ("0.4470", "0.5285", "0.5302"),
                   "QU-e": ("0.7746", "0.7041", "0.6123")}
        lines = {"QU-a": plan.QU_A_LINE, "QU-b": plan.QU_B_LINE, "QU-d": plan.QU_D_LINE,
                 "QU-e": plan.QU_E_LINE}
        for row, want in printed.items():
            self.assertEqual(tuple(f"{float(v):.4f}" for v in lines[row].values()), want)

    def test_the_line_is_the_reference_it_names(self):
        for t in plan.L_RUNS:
            ref = plan.REFERENCE[t]
            self.assertEqual(plan.DECLARED[t], F(ref["declared"]))
            self.assertEqual(plan.BY_ITS_LABELS[t], F(ref["labels_median"]))
            self.assertEqual(plan.BEST[t], F(ref["best"]))
            self.assertEqual(plan.AT_ONCE[t], F(ref["at_once"]))

    def test_the_rankings_named(self):
        self.assertEqual(sorted(plan.BORDA), sorted(ACTIONS))
        self.assertEqual(sorted(plan.RANKED_LAST), sorted(ACTIONS))
        self.assertEqual(plan.BORDA[:3], ("SECURITY_INCIDENT", "ONCALL_ESCALATION",
                                          "T3_ENGINEERING"))
        self.assertEqual(plan.RANKED_LAST[3], "ACCOUNT_MANAGER")

    def test_the_material_is_section_1s(self):
        m = plan.MATERIAL
        self.assertEqual(set(m), set(plan.L_RUNS))
        bases = {t: tuple(m[t]["base"][k] for k in ("rules", "searched", "nested_pairs",
                                                    "covered", "contested",
                                                    "contested_keyword", "cells"))
                 for t in plan.L_RUNS}
        self.assertEqual(bases, {"l_r1": (282, 235, 2812, 134400, 114850, 60245, 1695),
                                 "l_r2": (274, 223, 2091, 134400, 118830, 60325, 1677),
                                 "l_r3": (273, 199, 2959, 134350, 107950, 54805, 1981)})
        pools = {t: (m[t]["pool"]["tickets"], m[t]["pool"]["keyword"], m[t]["pool"]["yes_no"],
                     m[t]["pool"]["cells"], m[t]["pool"]["weight"]) for t in plan.L_RUNS}
        self.assertEqual(pools, {"l_r1": (1190, 59, 2741, 549, 37475),
                                 "l_r2": (1351, 59, 3190, 584, 37360),
                                 "l_r3": (1235, 52, 2935, 506, 33999)})
        self.assertEqual([m[t]["pool"]["by_queue"]["SECURITY_INCIDENT"] for t in plan.L_RUNS],
                         [15, 15, 4])
        self.assertEqual([(m[t]["labels"]["labels"], m[t]["labels"]["tickets"],
                           m[t]["labels"]["contested"], m[t]["labels"]["keyword"])
                          for t in plan.L_RUNS],
                         [(216, 206, 167, 4), (209, 205, 194, 5), (235, 228, 190, 13)])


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
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-06)**\n")["passes"])

    def test_a_blank_line_beside_a_signed_one_does_not_pass(self):
        self.assertFalse(self.gate(
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-06)**\n"
            "**Signed by Sergi: ________________ (date: __________)**\n")["passes"])

    def test_refuse_unsigned_exits(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            p.write_text("**Signed by Sergi: ______ (date: ______)**\n")
            with self.assertRaises(SystemExit):
                plan.refuse_unsigned("a test", p)

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature()["found"], 1)


class TestTheScoresAddUp(unittest.TestCase):

    def test_against_a_plain_count(self):
        rng = random.Random(5)
        n = 37
        scores = select.Scores(n)
        plain = [0] * n
        for _ in range(200):
            members = rng.getrandbits(n)
            w = rng.choice([0, 1, 2, 4, 6, 50, 935, rng.randrange(1, 5000)])
            scores.add(members, w)
            for i in range(n):
                if (members >> i) & 1:
                    plain[i] += w
        self.assertEqual(scores.values(), plain)
        self.assertEqual([scores.score_of(i) for i in range(n)], plain)
        top = max(plain)
        self.assertEqual(select.members(scores.top(), n),
                         [i for i in range(n) if plain[i] == top])

    def test_a_first_weight_with_low_zero_bits(self):
        scores = select.Scores(3)
        scores.add(0b101, 8)
        self.assertEqual(scores.values(), [8, 0, 8])

    def test_the_top_of_a_part(self):
        scores = select.Scores(4)
        scores.add(0b0011, 5)
        scores.add(0b0100, 3)
        self.assertEqual(scores.top_of(0b1100), 0b0100)
        self.assertEqual(scores.top(), 0b0011)

    def test_a_negative_weight_is_refused(self):
        with self.assertRaises(ValueError):
            select.Scores(2).add(1, -1)


def board(*cells, n=4):
    """Cells as `(weight, {queue: rankings})`, the rankings as bitsets."""
    return select.Board(n=n, weight=[w for w, _ in cells],
                        split=[tuple(parts.items()) for _, parts in cells])


def pool(cells, name="arrivals"):
    return select.Pool(name, points=list(range(100, 100 + len(cells))), cell=list(cells))


def answering(by_point):
    return lambda p: by_point[p]


class TestTheChosenArmByHand(unittest.TestCase):

    def test_ties_go_to_the_earliest_ticket_then_to_actions_order(self):
        b = board((10, {A: 0b0011, B: 0b1100}), (10, {A: 0b0101, D: 0b1010}))
        p = pool([1, 0, 0])                       # ticket 0 is at cell 1
        arm = select.chosen(b, p, "yes_no", answering({100: A, 101: A, 102: A}), budgets=(1,))
        self.assertEqual((arm.asked[0].ticket, arm.asked[0].about), (0, A))
        p = pool([0, 1])
        arm = select.chosen(b, p, "yes_no", answering({100: B, 101: A}), budgets=(1,))
        self.assertEqual((arm.asked[0].ticket, arm.asked[0].about), (0, A))

    def test_the_heavier_cell_is_asked_first(self):
        b = board((5, {A: 0b0011, B: 0b1100}), (6, {A: 0b0101, D: 0b1010}))
        arm = select.chosen(b, pool([0, 1]), "label", answering({100: A, 101: A}), budgets=(1,))
        self.assertEqual(arm.asked[0].cell, 1)

    def test_a_label_and_a_yes_or_no_value_a_cell_apart(self):
        # Cell 0 splits the four rankings four ways: a label there is worth
        # 10 x (4 - 1) = 30, a yes or no 10 x min(1, 3) = 10. Cell 1 splits
        # them two and two: 12 x 2 = 24 for either kind.
        b = board((10, {A: 0b0001, B: 0b0010, C: 0b0100, D: 0b1000}),
                  (12, {A: 0b0011, B: 0b1100}))
        truth = answering({100: A, 101: A})
        self.assertEqual(select.chosen(b, pool([0, 1]), "label", truth, budgets=(1,))
                         .asked[0].cell, 0)
        self.assertEqual(select.chosen(b, pool([0, 1]), "yes_no", truth, budgets=(1,))
                         .asked[0].cell, 1)

    def test_the_committee_widens_when_the_top_set_agrees(self):
        b = board((10, {A: 0b0011, B: 0b1100}), (5, {A: 0b0111, D: 0b1000}))
        p = pool([0, 1])
        arm = select.chosen(b, p, "yes_no", answering({100: A, 101: D}))
        first, second = arm.asked[0], arm.asked[1]
        self.assertEqual((first.cell, first.about, first.answer), (0, A, "yes"))
        # Rankings 0 and 1 lead and agree at cell 1; rankings 2 and 3 split
        # there, so the committee takes in the next score down.
        self.assertEqual((second.cell, second.about), (1, A))

    def test_it_stops_when_nothing_splits_any_ranking(self):
        b = board((10, {A: 0b1111, B: 0}), (5, {D: 0b1111, A: 0}))
        arm = select.chosen(b, pool([0, 1]), "yes_no", answering({100: A, 101: A}))
        self.assertEqual((arm.asked, arm.stopped), ([], 0))
        self.assertEqual(arm.tops, {k: 0b1111 for k in plan.BUDGETS})

    def test_a_label_no_ranking_decides_closes_its_cell(self):
        b = board((10, {A: 0b0011, B: 0b1100, C: 0}))
        p = pool([0, 0, 0])
        arm = select.chosen(b, p, "label", answering({100: C, 101: C, 102: C}))
        self.assertEqual(len(arm.asked), 1)
        self.assertEqual(arm.stopped, 1)
        self.assertEqual(arm.asked[0].answer, C)
        self.assertEqual(select.askable_throughout(b, p, "label", arm.asked, True), [])

    def test_a_label_outside_the_cell_closes_it_too(self):
        b = board((10, {A: 0b0011, B: 0b1100}))
        arm = select.chosen(b, pool([0, 0]), "label", answering({100: D, 101: D}))
        self.assertEqual(len(arm.asked), 1)

    def test_a_no_about_every_decided_queue_closes_its_cell(self):
        b = board((10, {A: 0b0011, B: 0b1100, C: 0}))
        p = pool([0, 0, 0])
        arm = select.chosen(b, p, "yes_no", answering({100: C, 101: C, 102: C}))
        self.assertEqual([(a.ticket, a.about, a.answer) for a in arm.asked],
                         [(0, A, "no"), (0, B, "no")])
        self.assertEqual(arm.stopped, 2)
        self.assertEqual(select.askable_throughout(b, p, "yes_no", arm.asked, True), [])

    def test_a_label_some_ranking_decides_does_not_close(self):
        b = board((10, {A: 0b0001, B: 0b1110}), n=4)
        p = pool([0, 0, 0])
        arm = select.chosen(b, p, "label", answering({100: A, 101: A, 102: A}))
        self.assertEqual(arm.asked[0].answer, A)
        self.assertEqual(arm.tops[10], 0b0001)

    def test_the_same_answers_ask_the_same_questions(self):
        rng = random.Random(3)
        cells = [(rng.randrange(1, 40), {A: m, B: 0b1111 & ~m})
                 for m in (rng.randrange(1, 15) for _ in range(12))]
        b = board(*cells)
        p = pool([rng.randrange(12) for _ in range(30)])
        truth = {pt: rng.choice([A, B, C]) for pt in p.points}
        for kind in plan.KINDS:
            one = select.chosen(b, p, kind, answering(truth))
            two = select.chosen(b, p, kind, answering(truth))
            self.assertEqual(one.asked, two.asked)
            self.assertEqual(select.askable_throughout(b, p, kind, one.asked, True), [])
            for k, top in one.tops.items():
                self.assertEqual(select.scored(b, one.asked[:k]).top(), top)


class TestTheDrawsByHand(unittest.TestCase):

    def setUp(self):
        self.b = board((10, {A: 0b0011, B: 0b1100}), (5, {A: 0b0101, D: 0b1010}),
                       (3, {B: 0b0110, D: 0b1001}))
        self.p = pool([0, 1, 2, 0, 1, 2, 0])

    def test_a_draw_is_seeded(self):
        for kind in plan.KINDS:
            self.assertEqual(select.sequence(self.b, self.p, kind, 4),
                             select.sequence(self.b, self.p, kind, 4))
        seq = [(t, None) for t in range(7)]
        random.Random(plan.DRAW_SEED + 0 + 4).shuffle(seq)
        self.assertEqual(select.sequence(self.b, self.p, "label", 4), seq)

    def test_the_yes_or_no_pairs_are_the_queues_some_ranking_decides(self):
        seq = select.sequence(self.b, self.p, "yes_no", 0)
        self.assertEqual(sorted(seq), sorted((t, q) for t, c in enumerate(self.p.cell)
                                             for q, _ in self.b.split[c]))
        # C is a queue of cell 0 that no ranking decides: no draw asks about it.
        b = board((10, {A: 0b0011, B: 0b1100, C: 0}), (5, {A: 0b0101, D: 0b1010}))
        p = pool([0, 1, 0])
        for d in range(plan.DRAWS):
            self.assertEqual(sorted(select.sequence(b, p, "yes_no", d)),
                             sorted([(0, A), (0, B), (1, A), (1, D), (2, A), (2, B)]))
        arm = select.drawn(b, p, "yes_no", answering({100: C, 101: A, 102: C}), 0, budgets=(30,))
        self.assertNotIn(C, {a.about for a in arm.asked})
        self.assertEqual(select.askable_throughout(b, p, "yes_no", arm.asked, False), [])

    def test_the_budgets_nest(self):
        truth = {pt: A for pt in self.p.points}
        arm = select.drawn(self.b, self.p, "yes_no", answering(truth), 2, budgets=(2, 4, 6))
        for k, top in arm.tops.items():
            self.assertEqual(select.scored(self.b, arm.asked[:k]).top(), top)

    def test_a_pair_after_a_yes_is_skipped(self):
        truth = {pt: A for pt in self.p.points}
        arm = select.drawn(self.b, self.p, "yes_no", answering(truth), 1, budgets=(30,))
        yes = set()
        for a in arm.asked:
            self.assertNotIn(a.ticket, yes)
            if a.answer == "yes":
                yes.add(a.ticket)
        self.assertEqual(select.askable_throughout(self.b, self.p, "yes_no", arm.asked, False), [])


class TestWhatMayBeAsked(unittest.TestCase):

    def test_the_replay_catches_each_rule(self):
        b = board((10, {A: 0b0011, B: 0b1100}))
        p = pool([0, 0])
        lab = select.Asked(ticket=0, point=100, cell=0, kind="label", about=None, answer=D)
        twice = [lab, lab]
        self.assertTrue(any("twice" in x for x in select.askable_throughout(b, p, "label", twice, False)))
        other = select.Asked(ticket=1, point=101, cell=0, kind="label", about=None, answer=A)
        self.assertTrue(any("closed" in x for x in
                            select.askable_throughout(b, p, "label", [lab, other], True)))
        self.assertEqual(select.askable_throughout(b, p, "label", [lab, other], False), [])
        yes = select.Asked(ticket=0, point=100, cell=0, kind="yes_no", about=A, answer="yes")
        after = select.Asked(ticket=0, point=100, cell=0, kind="yes_no", about=B, answer="no")
        self.assertTrue(any("after a yes" in x for x in
                            select.askable_throughout(b, p, "yes_no", [yes, after], False)))
        stray = select.Asked(ticket=0, point=100, cell=0, kind="yes_no", about=D, answer="no")
        self.assertTrue(any("not of its cell" in x for x in
                            select.askable_throughout(b, p, "yes_no", [stray], False)))
        undecided = board((10, {A: 0b0011, B: 0b1100, C: 0}))
        idle = select.Asked(ticket=0, point=100, cell=0, kind="yes_no", about=C, answer="no")
        for chosen_arm in (True, False):
            self.assertTrue(any("no ranking decides" in x for x in
                                select.askable_throughout(undecided, p, "yes_no", [idle],
                                                          chosen_arm)))

    def test_a_reviewer_must_name_a_queue(self):
        with self.assertRaises(ValueError):
            select.asked_of(pool([0]), 0, "label", None, lambda p: "NOBODY")


class TestTheSelectionsNeverNameTheTruth(unittest.TestCase):

    def test_select_names_none(self):
        self.assertEqual(gates.names_leaked(), [])

    def test_the_literal_check_catches_a_subscript(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m.py"
            p.write_text("def f(r):\n    return r['truth']\n")
            self.assertEqual(gates.names_leaked(p), ["truth"])

    def test_select_imports_only_what_it_is_handed(self):
        tree = ast.parse((REPO / "questions/select.py").read_text())
        imported = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                imported |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                imported.add((n.module or "") + ":" + ",".join(a.name for a in n.names))
        self.assertEqual(imported, {"__future__:annotations", "random",
                                    "dataclasses:dataclass,field", "typing:Callable,Sequence",
                                    "harness.domain:ACTIONS", ":plan"})


class TestTheDryRunAnswersOnlyThroughTheStandIns(unittest.TestCase):
    """`QU-g2` runs the arms under reviewers built by `stand_in`, which reads a
    ranking's decisions; the truth enters `gates.py` only in `cell_right`, to
    check the shares (`PLAN_QUESTIONS.md` §5, rule G)."""

    def setUp(self):
        self.tree = ast.parse((REPO / "questions/gates.py").read_text())

    def calls(self, attr):
        return [c for c in ast.walk(self.tree) if isinstance(c, ast.Call)
                and isinstance(c.func, ast.Attribute) and c.func.attr == attr
                and isinstance(c.func.value, ast.Name) and c.func.value.id == "select"]

    def test_every_arm_is_answered_by_a_stand_in(self):
        arms = self.calls("chosen") + self.calls("drawn")
        self.assertEqual(len(arms), 3)
        for c in arms:
            who = c.args[3]
            self.assertTrue(
                (isinstance(who, ast.Name) and who.id == "rv")
                or (isinstance(who, ast.Subscript) and isinstance(who.value, ast.Name)
                    and who.value.id == "reviewers"), ast.dump(who))
        built = [n for n in ast.walk(self.tree) if isinstance(n, ast.Assign)
                 and any(isinstance(t, ast.Name) and t.id == "reviewers" for t in n.targets)]
        self.assertEqual(len(built), 1)
        inner = [c.func.id for c in ast.walk(built[0].value)
                 if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)]
        self.assertEqual(inner, ["stand_in"])

    def test_the_truth_is_read_only_to_check_shares(self):
        users = set()
        for f in ast.walk(self.tree):
            if isinstance(f, ast.FunctionDef):
                for c in ast.walk(f):
                    if isinstance(c, ast.Call) and isinstance(c.func, ast.Name) \
                            and c.func.id == "queue_at":
                        users.add(f.name)
        self.assertEqual(users, {"cell_right"})
        readers = {f.name for f in ast.walk(self.tree) if isinstance(f, ast.FunctionDef)
                   for a in ast.walk(f) if isinstance(a, ast.Attribute) and a.attr == "codes"}
        self.assertEqual(readers, {"queue_at"})

    def test_no_answer_is_built_from_the_truth(self):
        self.assertEqual(self.calls("asked_of"), [])


def top(least, median, most, size=3):
    return {"size": size, "space": {k: {"fraction": str(v), "value": float(v)}
                                    for k, v in (("least", least), ("median", median),
                                                 ("most", most))}}


def runs(value, draws=None, least=None, most=None):
    """Every run's arms with the same top set at every budget."""
    t = top(least if least is not None else value, value, most if most is not None else value)
    drawn = [{"budgets": {str(k): top(d, d, d) for k in plan.BUDGETS}}
             for d in (draws if draws is not None else [F(1, 2)] * plan.DRAWS)]
    arm = {"chosen": {"budgets": {str(k): t for k in plan.BUDGETS}}, "drawn": drawn}
    return {r: {"arms": {f"{p}|{k}": arm for p in plan.POOLS for k in plan.KINDS}}
            for r in plan.L_RUNS}


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def test_above_every_line(self):
        v = score.verdicts(runs(F(9, 10)))
        self.assertTrue(all(v[r]["holds"] for r in plan.ROWS))
        self.assertTrue(all(v[r]["verdict"] == "holds" for r in plan.ROWS))
        self.assertFalse(any(v[r]["thin"] for r in plan.ROWS))

    def test_at_a_line_the_claim_loses(self):
        at = F(10193, 13440)                          # QU-a's line in L r1
        v = score.verdicts(runs(at))
        self.assertFalse(v["QU-a"]["holds"])
        self.assertFalse(v["QU-a"]["per_run"]["l_r1"]["holds"])
        self.assertTrue(v["QU-a"]["per_run"]["l_r2"]["holds"])

    def test_qu_c_reads_the_draws_median(self):
        draws = [F(k, 100) for k in range(40, 65)]    # median 52/100
        v = score.verdicts(runs(F(53, 100), draws=draws))
        self.assertTrue(v["QU-c"]["holds"])
        self.assertTrue(v["QU-c"]["thin"])            # 0.53 inside 0.40..0.64
        self.assertEqual(v["QU-c"]["per_run"]["l_r1"]["line"]["fraction"], "13/25")
        v = score.verdicts(runs(F(52, 100), draws=draws))
        self.assertFalse(v["QU-c"]["holds"])          # at the median, the claim loses
        v = score.verdicts(runs(F(65, 100), draws=draws))
        self.assertFalse(v["QU-c"]["thin"])

    def test_the_thin_label(self):
        line = F(10193, 13440)
        v = score.verdicts(runs(F(9, 10), least=line, most=F(95, 100)))
        self.assertTrue(v["QU-a"]["holds"])
        self.assertTrue(v["QU-a"]["thin"])            # a hold is thin if any run is
        v = score.verdicts(runs(F(1, 10), least=F(1, 20), most=F(2, 10)))
        self.assertFalse(v["QU-a"]["holds"])
        self.assertFalse(v["QU-a"]["thin"])           # no refuting run is thin
        v = score.verdicts(runs(F(1, 10), least=F(1, 20), most=F(99, 100)))
        self.assertTrue(v["QU-a"]["thin"])            # every refuting run is thin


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
             mock.patch.object(score, "print_make_up"), \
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
             mock.patch.object(score, "print_make_up"), \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")), \
             mock.patch("builtins.print"):
            with self.assertRaises(SystemExit):
                score.main(["--dry-run"])


class TestTheCellsHelpers(unittest.TestCase):

    def test_points_and_bits(self):
        n = 10
        mask = candidates.bit(0, n) | candidates.bit(3, n) | candidates.bit(9, n)
        self.assertEqual(candidates.points_of(mask, n), [0, 3, 9])

    def test_a_row_is_a_byte_a_cell(self):
        by = [0b101, 0b010] + [0] * (len(ACTIONS) - 2)
        self.assertEqual(candidates.row_of(by, 3), bytes([1, 2, 1]))

    def test_the_queues_of_points_partition_the_space(self):
        n = 4
        masks = {A: candidates.bit(0, n) | candidates.bit(2, n),
                 B: candidates.bit(1, n) | candidates.bit(3, n)}
        self.assertEqual(candidates.queues_of_points(masks, n), bytes([0, 1, 0, 1]))
        with self.assertRaises(ValueError):
            candidates.queues_of_points({A: candidates.bit(0, n)}, n)


if __name__ == "__main__":
    unittest.main()
