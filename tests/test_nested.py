"""
PLAN_NESTED.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, the lines of §0 and the material of §1, so that moving
    one after a figure exists is visible in a diff.
  * The gate: it reads every signature line, and the writer exits on an
    unsigned plan before it measures, builds or writes anything.
  * The material by hand: the candidates, the units in the builder's order, the
    cells and the pools, on bases built here.
  * The builder by hand: §0's score for a label, a *yes* and a *no*; a cell's
    weight shared among its answers; zero keeps; broadest first, so that a
    narrower unit's reach appears only once a broader one is set aside.
  * The chosen arm by hand: its ties, its spread over the units, its stop, and a
    first question that reads no answer.
  * The drawn arms and the units at random: seeded, and nested.
  * That `material.py`, `build.py` and `select.py` name no truth, in a name or a
    string literal, that the check catches a subscript, and what they import.
  * That `nested/gates.py`, which the dry run runs, answers the arms only
    through the stand-in reviewers, and reads the truth only to check figures
    already published.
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

from corrections import hierarchy as H
from harness.domain import ACTIONS
from nested import build as NB
from nested import gates, plan, score
from nested import material as NM
from nested import select as NS

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SEC, T2, T1 = "SECURITY_INCIDENT", "T2_TECHNICAL", "T1_GENERAL"
RANKING = plan.DECLARED_RANKING["l_r1"]
BUDGETS = (1, 2, 4)


def base(rules, n, arrivals=None):
    """A builder over a base built by hand: `rules` is `(id, queue, points)`,
    born in that order; containment is strict inclusion, as the engine's."""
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
    return NB.Builder(NM.material_of("hand", rs, ext, RANKING, n, arrivals))


def two():
    """`R2` and `R3` inside the security rule `R1`: two units, three cells."""
    return base([("R1", SEC, range(8)), ("R2", T2, range(4)), ("R3", T1, (4, 5))], 8)


def tower():
    """`R4` inside `R2` inside `R1`, the two inner ones of one queue: `R4`
    moves nothing until `R2` is set aside, as L r3's tower."""
    return base([("R1", SEC, range(8)), ("R2", T2, range(4)), ("R4", T2, (0, 1))], 8)


def label(b, ticket, queue):
    return NS.Asked(ticket=ticket, cell=b.m.cell_of[ticket], about=None, answer=queue)


def yes_no(b, ticket, about, answer):
    return NS.Asked(ticket=ticket, cell=b.m.cell_of[ticket], about=about, answer=answer)


def queues(b, S):
    return [None if x == NM.NONE else ACTIONS[x] for x in b.decisions(S)]


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_inputs_and_the_builder(self):
        self.assertEqual(plan.PLAN, Path("PLAN_NESTED.md"))
        self.assertEqual(plan.OUT, Path("results_nested"))
        self.assertEqual(plan.L_RUNS, ("l_r1", "l_r2", "l_r3"))
        self.assertEqual((plan.N_SPACE, plan.N_HALF, plan.CONSTRUCTION),
                         (134400, 67200, "pulled"))
        self.assertEqual(plan.RANKING_INDEX, {"l_r1": 24083, "l_r2": 24087, "l_r3": 24083})
        self.assertEqual(plan.UNIT_ORDER, "most points first, ties to the earliest birth")
        self.assertEqual((plan.DEFAULT, plan.SET_ASIDE_ABOVE), ("keep", 0))
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_questions_and_the_draws(self):
        self.assertEqual(plan.POOLS, ("arrivals", "space"))
        self.assertEqual(plan.KINDS, ("yes_no", "label"))
        self.assertEqual((plan.BUDGETS, plan.ROW_BUDGET), ((10, 50, 100, 251), 50))
        self.assertEqual((plan.DRAWS, plan.DRAW_SEED, plan.RANDOM_UNITS_OFFSET),
                         (25, 21000, 400))
        self.assertEqual(plan.DRAW_OFFSET, {("arrivals", "label"): 0, ("arrivals", "yes_no"): 100,
                                            ("space", "label"): 200, ("space", "yes_no"): 300})

    def test_the_lines_of_section_0(self):
        self.assertEqual(plan.NE_A_LINE, {"l_r1": F(20147, 26880), "l_r2": F(9221, 13440),
                                          "l_r3": F(2279, 3360)})
        self.assertEqual(plan.NE_B_LINE, plan.NE_A_LINE)
        self.assertEqual(plan.NE_D_LINE, {"l_r1": F(5239, 6720), "l_r2": F(2723, 3840),
                                          "l_r3": F(5191, 6720)})
        self.assertEqual(plan.NE_E_LINE, {"l_r1": 41935, "l_r2": 45170, "l_r3": 46870})
        self.assertEqual(plan.NE_F_LINE, {"l_r1": F(7, 15), "l_r2": F(13, 15),
                                          "l_r3": F(47, 60)})

    def test_the_lines_print_as_section_0_does(self):
        shown = [[f"{float(plan.NE_A_LINE[t]):.4f}" for t in plan.L_RUNS],
                 [f"{float(plan.NE_D_LINE[t]):.4f}" for t in plan.L_RUNS]]
        self.assertEqual(shown, [["0.7495", "0.6861", "0.6783"],
                                 ["0.7796", "0.7091", "0.7725"]])

    def test_each_line_is_the_reference_it_names(self):
        self.assertEqual(gates.lines_are_their_references(), [])

    def test_the_rows_and_their_arms(self):
        self.assertEqual(plan.ROWS, ("NE-a", "NE-b", "NE-c", "NE-d", "NE-e", "NE-f"))
        self.assertEqual(plan.ROW_KIND, {"NE-a": "label", "NE-b": "yes_no", "NE-c": "label",
                                         "NE-d": "label", "NE-e": "label", "NE-f": "label"})
        self.assertEqual(plan.ONCALL, "ONCALL_ESCALATION")
        self.assertEqual(set(score.LINES), set(plan.ROWS) - {"NE-c"})

    def test_the_rankings_are_the_indices_named(self):
        perms = H.rankings()
        for t in plan.L_RUNS:
            self.assertEqual(perms[plan.RANKING_INDEX[t]], plan.DECLARED_RANKING[t])

    def test_the_material_is_section_1s(self):
        m = plan.MATERIAL
        self.assertEqual(set(m), set(plan.L_RUNS))
        self.assertEqual([(m[t]["rules"], m[t]["nested_in_another_queue"], m[t]["candidates"],
                           m[t]["units"], m[t]["copies"]["units"], m[t]["copies"]["rules"])
                          for t in plan.L_RUNS],
                         [(282, 122, 65, 60, 5, 10), (274, 117, 77, 69, 6, 14),
                          (273, 87, 39, 37, 1, 3)])
        self.assertEqual([m[t]["reaches"]["move_nothing"] for t in plan.L_RUNS], [26, 24, 16])
        self.assertEqual([(m[t]["space_pool"]["points"], m[t]["space_pool"]["cells"])
                          for t in plan.L_RUNS], [(87720, 1465), (91620, 1429), (93240, 1687)])
        self.assertEqual([(m[t]["arrivals_pool"]["tickets"], m[t]["arrivals_pool"]["cells"])
                          for t in plan.L_RUNS], [(1241, 537), (1122, 499), (1076, 425)])
        for t in plan.L_RUNS:
            self.assertEqual(sum(m[t]["by_queue"].values()), m[t]["candidates"])
            self.assertFalse({"SECURITY_INCIDENT", "ONCALL_ESCALATION", "ACCOUNT_MANAGER"}
                             & set(m[t]["by_queue"]))
        self.assertEqual(plan.DISTINCT_ARRIVALS, 1743)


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
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-07)**\n")["passes"])

    def test_a_blank_line_beside_a_signed_one_does_not_pass(self):
        self.assertFalse(self.gate(
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-07)**\n"
            "**Signed by Sergi: ________________ (date: __________)**\n")["passes"])

    def test_refuse_unsigned_exits(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            p.write_text("**Signed by Sergi: ______ (date: ______)**\n")
            with self.assertRaises(SystemExit):
                plan.refuse_unsigned("a test", p)

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature()["found"], 1)


class TestTheMaterialByHand(unittest.TestCase):

    def test_the_candidates_units_and_cells(self):
        b = two()
        m = b.m
        self.assertEqual(m.candidates, frozenset({"R2", "R3"}))
        self.assertEqual([(u.name, u.rules, u.queue, u.points) for u in m.units],
                         [("R2", ("R2",), T2, 4), ("R3", ("R3",), T1, 2)])
        self.assertEqual([(c.signature, c.points, c.pool) for c in m.cells],
                         [(("R1", "R2"), [0, 1, 2, 3], True), (("R1", "R3"), [4, 5], True),
                          (("R1",), [6, 7], False)])
        self.assertEqual(m.pool_cells(), [0, 1])
        self.assertEqual(list(m.unit_cells), [frozenset({0}), frozenset({1})])

    def test_a_rule_under_a_lower_queue_is_no_candidate(self):
        b = base([("R1", T1, range(8)), ("R2", SEC, range(4))], 8)
        self.assertEqual(b.m.candidates, frozenset())
        self.assertEqual(NM.nested_in_another_queue(b.m.rules), ["R2"])

    def test_copies_make_one_unit_named_by_the_first_born(self):
        b = base([("R1", SEC, range(8)), ("R5", T2, range(4)), ("R2", T2, range(4)),
                  ("R3", T1, range(4))], 8)
        self.assertEqual([(u.name, u.rules, u.queue) for u in b.m.units],
                         [("R5", ("R5", "R2"), T2), ("R3", ("R3",), T1)])
        self.assertEqual(b.m.unit_of, {"R5": 0, "R2": 0, "R3": 1})

    def test_the_units_most_points_first_ties_to_the_earliest_birth(self):
        b = base([("R1", SEC, range(8)), ("R3", T1, (6, 7)), ("R2", T2, range(4)),
                  ("R4", T2, (4, 5))], 8)
        self.assertEqual([u.name for u in b.m.units], ["R2", "R3", "R4"])

    def test_the_pools(self):
        b = base([("R1", SEC, range(8)), ("R2", T2, range(4)), ("R3", T1, (4, 5))], 8,
                 arrivals=[(5, 0), (0, 1), (6, 2), (1, 3)])
        arr, space = b.m.pools["arrivals"], b.m.pools["space"]
        self.assertEqual(arr.tickets, [5, 0, 1])
        self.assertEqual(arr.ticket_of, {1: 5, 0: 0})
        self.assertEqual(space.tickets, [0, 1, 2, 3, 4, 5])
        self.assertEqual(space.ticket_of, {0: 0, 1: 4})


class TestTheBuilderByHand(unittest.TestCase):

    def test_keep_and_the_guard(self):
        b = two()
        self.assertEqual(b.order(NB.EMPTY), ("R2", "R3", "R1"))
        self.assertEqual(queues(b, NB.EMPTY), [T2, T1, SEC])
        self.assertEqual(queues(b, frozenset({0, 1})), [SEC, SEC, SEC])
        self.assertEqual(b.with_unit(NB.EMPTY, 0), b.decisions(frozenset({0})))

    def test_a_label_scores_for_the_side_it_names(self):
        b = two()
        built = b.build(NB.tally([label(b, 0, SEC)]))
        self.assertEqual(built.aside, frozenset({0}))
        self.assertEqual(built.steps[0].evidence, F(4))
        self.assertEqual(b.build(NB.tally([label(b, 0, T2)])).steps[0].evidence, F(-4))
        self.assertEqual(b.build(NB.tally([label(b, 0, T2)])).aside, frozenset())

    def test_zero_keeps(self):
        b = two()
        built = b.build(NB.tally([label(b, 0, T1)]))
        self.assertEqual(built.steps[0].evidence, 0)
        self.assertEqual(built.aside, frozenset())

    def test_a_yes_and_a_no(self):
        b = two()
        self.assertEqual(b.build(NB.tally([yes_no(b, 0, T2, "yes")])).aside, frozenset())
        self.assertEqual(b.build(NB.tally([yes_no(b, 0, T2, "no")])).aside, frozenset({0}))
        self.assertEqual(b.build(NB.tally([yes_no(b, 0, T2, "no")])).steps[0].evidence, F(4))
        self.assertEqual(b.build(NB.tally([yes_no(b, 0, SEC, "yes")])).aside, frozenset({0}))
        with self.assertRaises(ValueError):
            NB.tally([yes_no(b, 0, T2, "maybe")])

    def test_a_cell_asked_again_adds_no_weight(self):
        b = two()
        once = b.build(NB.tally([label(b, 0, SEC)])).steps[0].evidence
        twice = b.build(NB.tally([label(b, 0, SEC), label(b, 1, SEC)])).steps[0].evidence
        self.assertEqual(once, twice)
        split = b.build(NB.tally([label(b, 0, SEC), label(b, 1, T2)]))
        self.assertEqual(split.steps[0].evidence, 0)
        self.assertEqual(split.aside, frozenset())

    def test_an_answer_outside_every_reach_moves_nothing(self):
        b = two()
        self.assertEqual(b.build(NB.tally([label(b, 6, T1)])).aside, frozenset())

    def test_a_narrower_unit_reaches_once_the_broader_goes(self):
        b = tower()
        self.assertEqual([u.name for u in b.m.units], ["R2", "R4"])
        self.assertEqual(b.reach(NB.EMPTY, 1), ((), 0))
        self.assertEqual(b.reach(NB.EMPTY, 0), ((1,), 2))
        self.assertEqual(b.reach(frozenset({0}), 1), ((0,), 2))
        both = b.build(NB.tally([label(b, 2, SEC), label(b, 0, SEC)]))
        self.assertEqual(both.aside, frozenset({0, 1}))
        alone = b.build(NB.tally([label(b, 0, SEC)]))
        self.assertEqual(alone.aside, frozenset())

    def test_the_answers_a_configuration_decides_against(self):
        b = two()
        answers = [label(b, 0, SEC), yes_no(b, 4, T1, "no"), yes_no(b, 6, SEC, "yes")]
        self.assertEqual(NB.against(b, NB.EMPTY, answers), 2)
        self.assertEqual(NB.against(b, frozenset({0, 1}), answers), 0)


def everywhere(queue):
    return lambda p: queue


class TestTheChosenArmByHand(unittest.TestCase):

    def test_the_heavier_reach_first_then_the_unit_asked_least(self):
        b = two()
        arm = NS.chosen(b, b.m.pools["space"], "label", everywhere(SEC), BUDGETS)
        self.assertEqual([(a.ticket, a.cell) for a in arm.asked], [(0, 0), (4, 1)])
        self.assertEqual(arm.picks, [0, 1])
        self.assertEqual(arm.stopped, 2)
        self.assertEqual(arm.aside, {1: frozenset({0}), 2: frozenset({0, 1}),
                                     4: frozenset({0, 1})})

    def test_it_asks_where_a_reach_appears(self):
        b = tower()
        arm = NS.chosen(b, b.m.pools["space"], "label", everywhere(SEC), BUDGETS)
        self.assertEqual([a.ticket for a in arm.asked], [2, 0])
        self.assertEqual(arm.picks, [0, 1])
        kept = NS.chosen(b, b.m.pools["space"], "label", everywhere(T2), BUDGETS)
        self.assertEqual([a.ticket for a in kept.asked], [2])
        self.assertEqual(kept.stopped, 1)
        self.assertEqual(kept.aside[4], frozenset())

    def test_the_first_question_reads_no_answer(self):
        b = tower()
        firsts = set()
        for q in (SEC, T2, T1):
            a = NS.chosen(b, b.m.pools["arrivals"], "yes_no", everywhere(q), BUDGETS).asked[0]
            firsts.add((a.ticket, a.cell, a.about))
        self.assertEqual(firsts, {(2, 1, T2)})

    def test_the_arrivals_pool_asks_a_cell_at_its_first_arrival(self):
        b = base([("R1", SEC, range(8)), ("R2", T2, range(4)), ("R3", T1, (4, 5))], 8,
                 arrivals=[(5, 0), (3, 1), (0, 2), (4, 3)])
        arm = NS.chosen(b, b.m.pools["arrivals"], "label", everywhere(SEC), BUDGETS)
        self.assertEqual([a.ticket for a in arm.asked], [3, 5])

    def test_a_yes_or_no_asks_about_keeps_queue(self):
        b = two()
        arm = NS.chosen(b, b.m.pools["space"], "yes_no", everywhere(SEC), BUDGETS)
        self.assertEqual([(a.about, a.answer) for a in arm.asked], [(T2, "no"), (T1, "no")])
        self.assertEqual(arm.aside[4], frozenset({0, 1}))

    def test_a_reviewer_must_name_a_queue(self):
        b = two()
        with self.assertRaises(ValueError):
            NS.question(b, "label", 0, everywhere("NOBODY"))
        with self.assertRaises(ValueError):
            NS.question(b, "ballot", 0, everywhere(SEC))

    def test_the_replay_holds_the_arm_to_its_rules(self):
        b = two()
        pool = b.m.pools["space"]
        arm = NS.chosen(b, pool, "label", everywhere(SEC), BUDGETS)
        self.assertEqual(NS.replay(b, pool, arm, True), [])
        swapped = NS.Arm(pool=arm.pool, kind=arm.kind, asked=arm.asked[::-1], aside=arm.aside,
                         stopped=arm.stopped, picks=arm.picks[::-1])
        self.assertTrue(NS.replay(b, pool, swapped, True))
        outside = NS.Arm(pool=arm.pool, kind=arm.kind, asked=[label(b, 6, SEC)],
                         aside={1: frozenset()})
        self.assertTrue(NS.replay(b, pool, outside, False))
        wrong = NS.Arm(pool=arm.pool, kind=arm.kind, asked=arm.asked,
                       aside={1: frozenset(), 2: frozenset({0, 1}), 4: frozenset({0, 1})})
        self.assertTrue(NS.replay(b, pool, wrong, False))


class TestTheDrawsByHand(unittest.TestCase):

    def test_a_draw_is_seeded_by_its_pool_and_kind(self):
        b = two()
        pool = b.m.pools["arrivals"]
        for kind, offset in (("label", 0), ("yes_no", 100)):
            want = list(pool.tickets)
            random.Random(21000 + offset + 3).shuffle(want)
            self.assertEqual(NS.sequence(pool, kind, 3), want)
        space = b.m.pools["space"]
        want = list(space.tickets)
        random.Random(21300 + 24).shuffle(want)
        self.assertEqual(NS.sequence(space, "yes_no", 24), want)

    def test_the_budgets_nest(self):
        b = two()
        pool = b.m.pools["space"]
        arm = NS.drawn(b, pool, "label", everywhere(SEC), 5, BUDGETS)
        self.assertEqual([a.ticket for a in arm.asked], NS.sequence(pool, "label", 5)[:4])
        for k in BUDGETS:
            self.assertEqual(arm.aside[k], b.build(NB.tally(arm.asked[:k])).aside)
        self.assertEqual(NS.replay(b, pool, arm, False), [])

    def test_the_units_at_random(self):
        for d in (0, 24):
            want = frozenset(random.Random(21400 + d).sample(range(37), 5))
            self.assertEqual(NS.random_units(37, 5, d), want)


class TestTheSelectionsNeverNameTheTruth(unittest.TestCase):

    def test_the_three_modules_name_none(self):
        for mod in gates.CHECKED:
            self.assertEqual(gates.names_leaked(Path(mod.__file__)), [], mod.__name__)

    def test_the_literal_check_catches_a_subscript(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m.py"
            p.write_text("def f(r):\n    return r['truth']\n")
            self.assertEqual(gates.names_leaked(p), ["truth"])

    def imported(self, name):
        tree = ast.parse((REPO / "nested" / name).read_text())
        out = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                out |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                out.add((n.module or "") + ":" + ",".join(a.name for a in n.names))
        return out

    def test_what_they_import(self):
        self.assertEqual(self.imported("select.py"),
                         {"__future__:annotations", "random", "dataclasses:dataclass,field",
                          "typing:Callable,Sequence", "harness.domain:ACTIONS", ":plan",
                          "build:EMPTY,Builder,Built,tally", "material:NONE,Pool"})
        self.assertEqual(self.imported("build.py"),
                         {"__future__:annotations", "collections:Counter",
                          "dataclasses:dataclass", "fractions:Fraction",
                          "itertools:compress", "operator:ne", "typing:Any,Iterable",
                          "corrections:hierarchy", "corrections:online",
                          "harness.domain:ACTIONS", ":plan", "material:CODE,NONE,Material"})
        self.assertEqual(self.imported("material.py"),
                         {"__future__:annotations", "array:array", "dataclasses:dataclass",
                          "typing:Sequence", "corrections:guard", "corrections:hierarchy",
                          "harness.domain:ACTIONS", "questions.candidates:points_of"})


class TestTheDryRunAnswersOnlyThroughTheStandIns(unittest.TestCase):
    """`NE-g2` runs the arms under reviewers built by `stand_in`, which reads a
    configuration's decisions; the truth enters `gates.py` only through
    `truth_of`, called by `check_run` and handed to `gate_ng1_run` alone, which
    reproduces the published figures of keep, the guard and the best ranking
    (`PLAN_NESTED.md` §5, rule G)."""

    def setUp(self):
        self.tree = ast.parse((REPO / "nested/gates.py").read_text())

    def calls(self, attr, owner="NS"):
        return [c for c in ast.walk(self.tree) if isinstance(c, ast.Call)
                and isinstance(c.func, ast.Attribute) and c.func.attr == attr
                and isinstance(c.func.value, ast.Name) and c.func.value.id == owner]

    def callers(self, name):
        out = set()
        for f in ast.walk(self.tree):
            if isinstance(f, ast.FunctionDef):
                for c in ast.walk(f):
                    if isinstance(c, ast.Call) and (
                            (isinstance(c.func, ast.Name) and c.func.id == name)
                            or (isinstance(c.func, ast.Attribute) and c.func.attr == name)):
                        out.add(f.name)
        return out

    def test_every_arm_is_answered_by_a_stand_in(self):
        arms = self.calls("chosen") + self.calls("drawn")
        self.assertEqual(len(arms), 4)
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

    def test_no_question_is_asked_of_anyone_else(self):
        self.assertEqual(self.calls("question"), [])

    def test_the_truth_is_read_only_to_reproduce_published_figures(self):
        self.assertEqual(self.callers("space_truth"), {"truth_of"})
        self.assertEqual(self.callers("truth_of"), {"check_run"})
        self.assertEqual(self.callers("reading"), {"gate_ng1_run"})
        self.assertEqual(self.callers("moved"), {"gate_ng1_run"})
        check_run = next(f for f in ast.walk(self.tree)
                         if isinstance(f, ast.FunctionDef) and f.name == "check_run")
        truths = {t.id for n in ast.walk(check_run) if isinstance(n, ast.Assign)
                  and isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Name)
                  and n.value.func.id == "truth_of" for t in n.targets}
        self.assertEqual(truths, {"tr", "btr"})
        users = {c.func.id for c in ast.walk(check_run) if isinstance(c, ast.Call)
                 and isinstance(c.func, ast.Name)
                 and any(isinstance(a, ast.Name) and a.id in truths for a in c.args)}
        self.assertEqual(users, {"gate_ng1_run"})


def reading(share, outside=60000, oncall="1"):
    return {"share": str(share), "halves": {"keyword": 0, "outside": outside},
            "recall": {plan.ONCALL: oncall}}


def runs(value, draws=None, rebuilt=None, outside=60000, oncall="1"):
    """Every run's arms with the same configuration, read alike."""
    chosen = {"budgets": {str(plan.ROW_BUDGET): reading(value, outside, oncall)}}
    drawn = [{"budgets": {str(plan.ROW_BUDGET): reading(d)}}
             for d in (draws if draws is not None else [F(1, 2)] * plan.DRAWS)]
    thin = [reading(x, outside, oncall)
            for x in (rebuilt if rebuilt is not None else [value] * plan.ROW_BUDGET)]
    arm = {"chosen": chosen, "drawn": drawn}
    return {t: {"arms": {f"{p}|{k}": arm for p in plan.POOLS for k in plan.KINDS},
                "thin": {k: thin for k in plan.KINDS}} for t in plan.L_RUNS}


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def test_above_every_line(self):
        v = score.verdicts(runs(F(9, 10)))
        self.assertTrue(all(v[r]["holds"] for r in plan.ROWS))
        self.assertTrue(all(v[r]["verdict"] == "holds" for r in plan.ROWS))
        self.assertFalse(any(v[r]["thin"] for r in plan.ROWS))
        self.assertEqual(v["NE-b"]["kind"], "yes_no")

    def test_at_a_line_the_claim_loses(self):
        at = plan.NE_A_LINE["l_r1"]
        v = score.verdicts(runs(at))
        self.assertFalse(v["NE-a"]["holds"])
        self.assertFalse(v["NE-a"]["per_run"]["l_r1"]["holds"])
        self.assertTrue(v["NE-a"]["per_run"]["l_r2"]["holds"])
        self.assertEqual(v["NE-a"]["per_run"]["l_r1"]["line"], "20147/26880")

    def test_ne_e_reads_the_outside_in_points(self):
        v = score.verdicts(runs(F(9, 10), outside=41935))
        self.assertFalse(v["NE-e"]["per_run"]["l_r1"]["holds"])
        self.assertTrue(v["NE-e"]["per_run"]["l_r3"]["holds"] is False)
        v = score.verdicts(runs(F(9, 10), outside=46871))
        self.assertTrue(v["NE-e"]["holds"])
        self.assertEqual(v["NE-e"]["per_run"]["l_r1"]["value"], "46871")

    def test_ne_f_reads_the_rarest_queues_recall(self):
        v = score.verdicts(runs(F(9, 10), oncall="7/15"))
        self.assertFalse(v["NE-f"]["per_run"]["l_r1"]["holds"])
        self.assertTrue(v["NE-f"]["per_run"]["l_r1"]["value"] == "7/15")
        v = score.verdicts(runs(F(9, 10), oncall="59/60"))
        self.assertTrue(v["NE-f"]["holds"])

    def test_ne_c_reads_the_draws_median(self):
        draws = [F(k, 100) for k in range(40, 65)]    # median 52/100
        v = score.verdicts(runs(F(53, 100), draws=draws))
        self.assertTrue(v["NE-c"]["holds"])
        self.assertTrue(v["NE-c"]["thin"])            # 0.53 inside 0.40..0.64
        self.assertEqual(v["NE-c"]["per_run"]["l_r1"]["line"], "13/25")
        v = score.verdicts(runs(F(52, 100), draws=draws))
        self.assertFalse(v["NE-c"]["holds"])          # at the median, the claim loses
        v = score.verdicts(runs(F(65, 100), draws=draws))
        self.assertFalse(v["NE-c"]["thin"])

    def test_the_thin_label_reads_the_answers_less_one(self):
        rebuilt = [F(9, 10)] * (plan.ROW_BUDGET - 1) + [F(1, 10)]
        v = score.verdicts(runs(F(9, 10), rebuilt=rebuilt))
        self.assertTrue(v["NE-a"]["holds"])
        self.assertTrue(v["NE-a"]["thin"])            # a hold is thin if any run is
        self.assertEqual(v["NE-a"]["per_run"]["l_r1"]["rebuilt"], {"least": "1/10",
                                                                   "most": "9/10"})
        v = score.verdicts(runs(F(1, 10)))
        self.assertFalse(v["NE-a"]["holds"])
        self.assertFalse(v["NE-a"]["thin"])           # no refuting run is thin
        rebuilt = [F(1, 10)] * (plan.ROW_BUDGET - 1) + [F(99, 100)]
        v = score.verdicts(runs(F(1, 10), rebuilt=rebuilt))
        self.assertTrue(v["NE-a"]["thin"])            # every refuting run is thin

    def test_a_refutation_with_one_firm_run_is_not_thin(self):
        r = runs(F(1, 10), rebuilt=[F(1, 10)] * (plan.ROW_BUDGET - 1) + [F(99, 100)])
        r["l_r2"]["thin"] = {k: [reading(F(1, 10))] * plan.ROW_BUDGET for k in plan.KINDS}
        v = score.verdicts(r)
        self.assertFalse(v["NE-a"]["holds"])
        self.assertFalse(v["NE-a"]["thin"])

    def test_the_statistic_of_each_row(self):
        r = reading(F(3, 4), outside=41000, oncall="2/3")
        self.assertEqual(score.statistic("NE-a", r), F(3, 4))
        self.assertEqual(score.statistic("NE-e", r), 41000)
        self.assertEqual(score.statistic("NE-f", r), F(2, 3))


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


if __name__ == "__main__":
    unittest.main()
