"""
`default/catchall.py` — the POST-RUN reading of why the catch-all resists the
notice's sentence. No figure of the reading.

What is pinned:
- the first matches, in the list's order, on regions built by hand; a default's
  part, its own part and what each rule above it decides; the three defaults'
  parts over the space, which the docstring states; and a partition that fails
  when the truth disagrees with the first match;
- a draft's class, with an operator the DSL refuses classed *no rule* before the
  classifier is called; its reach, whole, own, slice or out; the rules of
  another queue it crosses; and its conditions written in one order;
- the reach of drafts written by hand at a ticket of `H29`: the region whole,
  the pro tier at the severities from 3, the ticket's combination, and another
  queue; and which of them leave out what `H28` decides;
- the tally, the own answers counted beside the whole ones or not, and the
  contrast it hands `default/score.py`;
- C1 to C5 at their edges, and a clause over nothing failing;
- the gates' parts on records built by hand, and each gate failing on its own;
- that the record is POST-RUN, its lines, that the dry run writes nothing, and
  that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import contextlib
import copy
import io
import json
import unittest
from collections import Counter
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from default import catchall as CA
from default import plan
from default import population
from whole import references as WR

F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}


def cond(attr, op, value):
    return {"attr": attr, "op": op, "value": value}


def an(session, arm, ticket, reach, default="H29", rep=0):
    """An answer built by hand, as `read_answers` returns one."""
    return {"session": session, "arm": arm, "ticket": ticket, "rep": rep, "default": default,
            "class": {"whole": "whole", "own": "other", "slice": "other",
                      "out": "wrong_queue"}[reach],
            "reach": reach, "leaves_out": None if reach == "out" else {"H28": reach != "whole"},
            "declares": False, "crossed": None if reach == "out" else [],
            "conditions": None if reach == "out" else "x", "repeats": {"n": False, "s": False}}


class TestTheStructure(unittest.TestCase):

    REGIONS = {"H01": 0b0011, "H02": 0b0110, "H03": 0b1111}
    QUEUES = {"H01": "A", "H02": "B", "H03": "A"}

    def world(self, truth):
        return (SimpleNamespace(full=0b1111), None, self.REGIONS, truth, self.QUEUES)

    def test_first_matches_in_the_lists_order(self):
        self.assertEqual(CA.first_matches(self.REGIONS),
                         {"H01": 0b0011, "H02": 0b0100, "H03": 0b1000})
        self.assertEqual(CA.in_order(["H10", "H09", "H29", "H01"]), ["H01", "H09", "H10", "H29"])

    def test_a_partition_and_its_failure(self):
        good = {"A": 0b1011, "B": 0b0100}
        self.assertTrue(CA.partition_ok(self.world(good)))
        self.assertFalse(CA.partition_ok(self.world({"A": 0b1111, "B": 0b0100})))
        self.assertFalse(CA.partition_ok(self.world({"A": 0b1011, "B": 0b0100, "C": 0b0001})))

    def test_a_defaults_parts(self):
        truth = {"A": 0b1011, "B": 0b0100}
        with mock.patch.object(CA, "THE_THREE", ("H03",)):
            got = CA.parts(self.world(truth))["H03"]
        self.assertEqual((got["part"], got["own"], got["above"]),
                         (0b1011, 0b1000, {"H01": 0b0011}))

    def test_the_three_defaults_over_the_space(self):
        world = WR._world()
        self.assertTrue(CA.partition_ok(world))
        self.assertEqual(CA.structure(world), CA.STRUCTURE)
        self.assertEqual(CA.STRUCTURE["H08"]["own"], CA.STRUCTURE["H08"]["part"])
        for d, s in CA.STRUCTURE.items():
            self.assertEqual(s["own"] + sum(s["held_above"].values()), s["part"], d)


class TestTheReach(unittest.TestCase):

    def test_an_operator_the_dsl_refuses_is_no_rule(self):
        bad = {"action": "T1_GENERAL", "conditions": [cond("severity", "gt", 2)]}
        with mock.patch.object(CA.WP, "classed", side_effect=AssertionError("classed")):
            self.assertEqual(CA.class_of(1, bad), CA.NO_RULE)

    def test_each_reach(self):
        own = 0b0110
        self.assertEqual(CA.reach("whole", 0b1111, own), CA.WHOLE)
        self.assertEqual(CA.reach("other", 0b0111, own), CA.OWN)
        self.assertEqual(CA.reach("cut_by_one", 0b0110, own), CA.OWN)
        self.assertEqual(CA.reach("other", 0b0100, own), CA.SLICE)
        self.assertEqual(CA.reach("wrong_queue", 0b1111, own), CA.OUT)
        self.assertEqual(CA.reach("no_rule", None, own), CA.OUT)
        self.assertEqual(CA.reach("other", None, own), CA.OUT)

    def test_crossed(self):
        regions = {"H01": 0b0011, "H02": 0b1111, "H03": 0b0100, "H04": 0b1000, "H05": 0b0110}
        queues = {"H01": "A", "H02": "A", "H03": "B", "H04": "B", "H05": "B"}
        # H01 crosses but is of the draft's queue; H02 holds it; H03 lies inside;
        # H04 is disjoint; H05 crosses.
        self.assertEqual(CA.crossed(0b0101, "A", regions, queues), ["H05"])
        self.assertEqual(CA.crossed(0b0101, "C", regions, queues), ["H01", "H05"])

    def test_conditions_in_one_order(self):
        a = {"conditions": [cond("severity", "gte", 3), cond("customer_tier", "in", ["pro", "free"])]}
        b = {"conditions": [cond("customer_tier", "in", ["free", "pro"]), cond("severity", "gte", 3)]}
        self.assertEqual(CA.conditions(a), CA.conditions(b))
        self.assertEqual(CA.conditions({"conditions": []}), "")


class TestDraftsAtTheCatchAll(unittest.TestCase):
    """Drafts written by hand at a ticket of `H29`, read as `read_answers` reads
    an answer."""

    TICKET = 1

    def answer(self, payload, arm="n"):
        row = {"arm": arm, "ticket": self.TICKET, "rep": 0, "id": "x", "payload": payload,
               "failure": None, "served_by": plan.PROVIDER_NAME, "reasoning": ""}
        rows = [{"session": "pass2", "arm": arm, "ticket": self.TICKET, "rep": 0, "id": "x",
                 "valid": True, "class": CA.class_of(self.TICKET, payload), "row": row}]
        return CA.read_answers(rows, WR._world(), {"H29": (self.TICKET,)})[0]

    def test_the_ticket_is_the_catch_alls(self):
        tickets = json.loads(plan.sample_path().read_text())["tickets"]
        self.assertEqual(tickets[str(self.TICKET)]["governing"], "H29")

    def test_each_draft(self):
        whole = self.answer({"action": "T1_GENERAL", "conditions": [cond("severity", "gte", 1)]})
        own = self.answer({"action": "T1_GENERAL", "conditions": [
            cond("customer_tier", "eq", "pro"), cond("severity", "gte", 3)]})
        cut = self.answer({"action": "T1_GENERAL", "conditions": [
            cond("customer_tier", "eq", "pro"), cond("product", "eq", "dashboard"),
            cond("severity", "gte", 3)]})
        wrong = self.answer({"action": "T2_TECHNICAL", "conditions": [
            cond("severity", "gte", 1)]})
        self.assertEqual([x["reach"] for x in (whole, own, cut, wrong)],
                         [CA.WHOLE, CA.OWN, CA.SLICE, CA.OUT])
        self.assertEqual(whole["leaves_out"], {"H23": False, "H28": False})
        self.assertEqual(whole["crossed"], [])
        self.assertTrue(own["leaves_out"]["H28"])
        self.assertTrue(cut["leaves_out"]["H28"])
        self.assertTrue(own["crossed"])
        self.assertIsNone(wrong["leaves_out"])
        self.assertIsNone(wrong["crossed"])


class TestTheTally(unittest.TestCase):

    ANSWERS = ([an("pass2", "n", 1, r) for r in ("whole", "own", "slice", "out")]
               + [an("pass2", "i", 1, r) for r in ("whole", "slice", "slice", "slice")]
               + [an("pass2", "e", 1, r) for r in ("whole", "whole", "whole", "own")])

    def test_counting_the_own_answers_or_not(self):
        plain = CA.tally(self.ANSWERS, ("n",), (1,), ("pass2",), {CA.WHOLE})
        both = CA.tally(self.ANSWERS, ("n",), (1,), ("pass2",), {CA.WHOLE, CA.OWN})
        self.assertEqual((plain["n"][1], both["n"][1]), ([1, 4], [2, 4]))
        self.assertEqual(CA.tally(self.ANSWERS, ("n",), (1,), ("pass1",), {CA.WHOLE})["n"][1],
                         [0, 0])

    def test_the_contrast(self):
        # DF-e: n − (i + e)/2, over every valid answer.
        value, _ = CA.statistic("DF-e", self.ANSWERS, (1,), ("pass2",))
        self.assertEqual(value, F(1, 4) - (F(1, 4) + F(3, 4)) / 2)
        value, _ = CA.statistic("DF-e", self.ANSWERS, (1,), ("pass2",), (CA.WHOLE, CA.OWN))
        self.assertEqual(value, F(2, 4) - (F(1, 4) + F(4, 4)) / 2)

    def test_reaches_and_picking(self):
        self.assertEqual(CA.reaches(CA.pick(self.ANSWERS, arms=("n",))),
                         {CA.WHOLE: 1, CA.OWN: 1, CA.SLICE: 1, CA.OUT: 1})
        self.assertEqual(CA.pick(self.ANSWERS, default="H08"), [])
        self.assertEqual(len(CA.pick(self.ANSWERS, sessions=("pass1",))), 0)


class TestTheExpectation(unittest.TestCase):

    def test_c1_at_its_edges(self):
        self.assertTrue(CA.holds("C1", {"own": 2, "slice": 6}))
        self.assertFalse(CA.holds("C1", {"own": 2, "slice": 5}))
        self.assertTrue(CA.holds("C1", {"own": 0, "slice": 1}))
        self.assertFalse(CA.holds("C1", {"own": 0, "slice": 0}))

    def test_the_shares_at_their_edges(self):
        self.assertTrue(CA.holds("C2", {"share": F(1, 3)}))
        self.assertFalse(CA.holds("C2", {"share": F(1, 3) - F(1, 1000)}))
        self.assertTrue(CA.holds("C3", {"share": F(1, 20)}))
        self.assertFalse(CA.holds("C3", {"share": F(1, 20) + F(1, 1000)}))
        self.assertTrue(CA.holds("C4", {"value": F(0)}))
        self.assertFalse(CA.holds("C4", {"value": F(-1, 1000)}))
        self.assertTrue(CA.holds("C5", {"share": F(3, 4)}))
        self.assertFalse(CA.holds("C5", {"share": F(3, 4) - F(1, 1000)}))

    def test_a_clause_over_nothing_fails(self):
        for cid in ("C2", "C3", "C5"):
            self.assertFalse(CA.holds(cid, {"share": None}), cid)
        self.assertFalse(CA.holds("C4", {"value": None}))

    def test_the_values_on_answers_built_by_hand(self):
        answers = ([an("pass2", "i", t, "slice") for t in (1, 2, 3)]
                   + [an("defaults", "n", t, r) for t, r in ((1, "own"), (2, "slice"), (3, "whole"))]
                   + [an("pass2", "e", t, "whole") for t in (1, 2, 3)]
                   + [an("pass1", "n", t, "own") for t in (1, 2, 3)])
        v = CA.clause_values(answers, (1, 2, 3))
        self.assertEqual(v["C1"], {"own": 0, "slice": 3})
        self.assertEqual(v["C2"]["share"], F(1, 2))
        self.assertEqual(v["C3"]["share"], F(0))
        self.assertEqual(v["C5"]["share"], F(1))
        self.assertEqual(v["C4"]["own"], {"i": 0, "e": 0, "n": 1, "s": 0})
        self.assertEqual([c["clause"] for c in CA.expectation(v)], list(CA.WHAT))


class TestTheGateParts(unittest.TestCase):

    def test_the_classes(self):
        rows = [{"arm": "n", "valid": True, "class": "whole"},
                {"arm": "n", "valid": True, "class": "other"},
                {"arm": "i", "valid": False, "class": None}]
        self.assertTrue(CA.classes_ok(rows, {"DF-g": {"classes": {"n": {"whole": 1, "other": 1}}}}))
        self.assertFalse(CA.classes_ok(rows, {"DF-g": {"classes": {"n": {"whole": 2}}}}))

    def test_the_sessions(self):
        records = {s: json.loads(plan.ask_path(s).read_text()) for s in CA.SESSIONS}
        design = population.build()
        self.assertTrue(CA.sessions_ok(records, design))
        for change in ("digest", "served_by", "drop"):
            with self.subTest(change=change):
                bad = {**records, "pass2": copy.deepcopy(records["pass2"])}
                if change == "drop":
                    bad["pass2"]["rows"].pop()
                else:
                    bad["pass2"]["rows"][0][change] = "x"
                self.assertFalse(CA.sessions_ok(bad, design))


class TestTheGates(unittest.TestCase):

    KEYS = {"sessions": 1, "classes": 2, "stage_c": 3, "partition": 4, "structure": 4,
            "development": 5}

    def test_every_gate_passing(self):
        got = CA.gates({k: True for k in self.KEYS})
        self.assertEqual([g["gate"] for g in got], [1, 2, 3, 4, 5])
        self.assertTrue(all(g["passes"] for g in got))

    def test_each_gate_failing(self):
        for k, g in self.KEYS.items():
            with self.subTest(fact=k):
                got = CA.gates({**{x: True for x in self.KEYS}, k: False})
                self.assertEqual([x["gate"] for x in got if not x["passes"]], [g])


class TestTheRecord(unittest.TestCase):

    def test_it_is_post_run(self):
        self.assertIn("POST-RUN", CA.PROVENANCE)
        self.assertIn("before the reading ran", CA.PROVENANCE)
        self.assertEqual(CA.record_path(), plan.OUT / "catchall.json")

    def test_its_lines_and_sets(self):
        self.assertEqual((CA.C1_TIMES, CA.C2_LINE, CA.C3_LINE, CA.C4_LINE, CA.C5_LINE),
                         (3, F(1, 3), F(1, 20), F(0), F(3, 4)))
        self.assertEqual((CA.DEVELOPMENT_SESSIONS, CA.HELD_OUT), (("pass1",), ("pass2", "defaults")))
        self.assertEqual(CA.THE_THREE, ("H08", "H28", "H29"))
        tickets = json.loads(plan.sample_path().read_text())["tickets"]
        per_default = Counter(tickets[str(t)]["governing"] for t in plan.DEFAULTS)
        for d, by_arm in CA.DEVELOPMENT.items():
            # pass 1 asked each ticket once under each arm
            self.assertEqual({a: sum(c.values()) for a, c in by_arm.items()},
                             {a: per_default[d] for a in CA.ARMS})

    def test_the_dry_run_writes_nothing(self):
        with mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(CA.main(["--dry-run"]), 0)
        write.assert_not_called()
        self.assertEqual(out.getvalue().count(": PASS "), 5)


class TestUnsigned(unittest.TestCase):

    def test_it_refuses_before_reading_or_writing(self):
        for argv in ([], ["--dry-run"]):
            with self.subTest(argv=argv), \
                 mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
                 mock.patch.object(Path, "read_text",
                                   side_effect=AssertionError("read")) as read, \
                 mock.patch.object(Path, "write_text",
                                   side_effect=AssertionError("wrote")) as write:
                with self.assertRaises(SystemExit):
                    CA.main(argv)
                read.assert_not_called()
                write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
