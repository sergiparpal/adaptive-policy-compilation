"""
`model_edit/changes.py` — why the model's changes repair and seldom break, no
figure of the reading.

What is pinned:
- the forms: a new rule as a point, an exception or another rule; a replacement
  as a move, a requeue, a widening, a narrowing, a reshape or a recast; and
  whether a replacement changed its place;
- what the last list owes each change: every moved point to the last change
  that put it where the last list has it, adding up to what the run moved;
- the nine clauses holding, failing at their edges, and without material;
- gate 3 failing on its own;
- the smoke run, the development set, read whole: every run plays again, every
  event has a form, and what is owed adds up;
- the constants, and that it is POST-RUN;
- that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from unittest import mock

from edit.lists import WHOLE, Rule
from model_edit import changes as C

F = Fraction


def box(**limits: int) -> tuple[int, ...]:
    """WHOLE with some attributes limited, by their place in ATTRIBUTES."""
    out = list(WHOLE)
    for k, v in limits.items():
        out[int(k[1:])] = v
    return tuple(out)


POINT = tuple(1 for _ in WHOLE)
WIDE = box(a1=0b0011)                   # severity 1 or 2
WIDER = box(a1=0b0111)
NARROW = box(a1=0b0001)
CROSSING = box(a1=0b0110)


def ev(form: str = "new_exception", made: bool = True, **kw) -> dict:
    out = {"session": "s", "run": 0, "ask": 0, "round": 0, "n": 1, "form": form, "made": made,
           "refused": None, "moved": False, "rows": 0, "damaged_rule": False,
           "written_back": None, "policy_rule": False, "repairs": 0, "breaks": 0,
           "breaks_arrived": 0, "reach": 0, "aims": None, "aims_kind": None,
           "owed_repaired": 0, "owed_broken": 0, "owed_broken_arrived": 0}
    out.update(kw)
    return out


def run(events: list[dict], repaired: int = 0, broken: int = 0, i: int = 0) -> dict:
    return {"session": "s", "run": i, "who": "0", "level": 6, "start": 0, "end": 0,
            "repaired": repaired, "broken": broken, "events": events}


def holding() -> dict[str, list[dict]]:
    """Six sessions whose pooled runs hold every clause."""
    events = [
        ev("row", rows=3, owed_repaired=1, repairs=1, reach=1),
        ev("new_exception", owed_repaired=45, owed_broken=2, breaks=10, breaks_arrived=6,
           repairs=45, aims=0, aims_kind="wide"),
        ev("widen", owed_repaired=30, owed_broken=6, breaks=10, breaks_arrived=6, repairs=30,
           damaged_rule=True, aims=0, aims_kind="cut", written_back=0),
        ev("reshape", owed_repaired=24, owed_broken=2, breaks=10, breaks_arrived=6,
           repairs=24, aims=1, aims_kind="moved"),
        ev("move", made=False, refused="breaks", breaks=25),
    ]
    one = run(events, repaired=100, broken=10)
    for e in one["events"]:
        if e["made"]:
            e["owed_broken_arrived"] = 1 if e["owed_broken"] else 0
    return {s: [one] for s in C.HELD_OUT}


def found(read: dict[str, list[dict]]) -> dict[str, dict]:
    return {c["clause"]: c for c in C.clauses(read, C.HELD_OUT)}


class TestTheForms(unittest.TestCase):

    def test_new_rules(self):
        rules = (Rule(WIDE, "T1_GENERAL"),)
        self.assertEqual(C.form_of(rules, Rule(POINT, "T2_TECHNICAL"), None), "new_point")
        self.assertEqual(C.form_of(rules, Rule(NARROW, "T2_TECHNICAL"), None), "new_exception")
        self.assertEqual(C.form_of(rules, Rule(NARROW, "T1_GENERAL"), None), "new_other")
        self.assertEqual(C.form_of(rules, Rule(WIDER, "T2_TECHNICAL"), None), "new_other")

    def test_replacements(self):
        rules = (Rule(WIDE, "T1_GENERAL"),)
        self.assertEqual(C.form_of(rules, Rule(WIDE, "T1_GENERAL"), 0), "move")
        self.assertEqual(C.form_of(rules, Rule(WIDE, "T2_TECHNICAL"), 0), "requeue")
        self.assertEqual(C.form_of(rules, Rule(WIDER, "T1_GENERAL"), 0), "widen")
        self.assertEqual(C.form_of(rules, Rule(NARROW, "T1_GENERAL"), 0), "narrow")
        self.assertEqual(C.form_of(rules, Rule(CROSSING, "T1_GENERAL"), 0), "reshape")
        self.assertEqual(C.form_of(rules, Rule(WIDER, "T2_TECHNICAL"), 0), "recast")

    def test_a_point_is_one_value_an_attribute(self):
        self.assertTrue(C.is_point(Rule(POINT, "T1_GENERAL")))
        self.assertFalse(C.is_point(Rule(NARROW, "T1_GENERAL")))

    def test_its_place(self):
        a, b, c = (Rule(box(a1=1 << k), "T1_GENERAL") for k in range(3))
        self.assertFalse(C.moved_place((a, b, c), (a, b, c), 1, 1))
        self.assertTrue(C.moved_place((a, b, c), (b, a, c), 1, 0))
        self.assertFalse(C.moved_place((a, b, c), (a, b, c, a), None, None))

    def test_the_undoing_forms(self):
        self.assertEqual(set(C.UNDOES), {"out", "cut", "wide", "queue", "moved"})
        self.assertTrue(C.undoes(ev("narrow", aims=0, aims_kind="wide")))
        self.assertFalse(C.undoes(ev("new_exception", aims=0, aims_kind="wide")))
        self.assertTrue(C.undoes(ev("new_other", aims=0, aims_kind="out")))
        self.assertFalse(C.undoes(ev("move")))


class TestWhatIsOwed(unittest.TestCase):

    def event(self, to_right: int, to_wrong: int, made: bool = True) -> C.Event:
        e = C.Event("s", 0, 0, 0, 1, "widen", made, None)
        e.masks = {"to_right": to_right, "to_wrong": to_wrong}
        return e

    def test_the_last_change_that_put_a_point_there(self):
        start, end, here = 0b0011, 0b1100 | 0b0001, 0b0110
        first = self.event(0b0100, 0b0010)        # puts 3rd right, 2nd wrong
        refused = self.event(0b1000, 0b0001, made=False)
        second = self.event(0b1100, 0b0000)       # puts 3rd and 4th right
        events = [first, refused, second]
        C.owe(events, start, end, here, int.bit_count)
        self.assertEqual((second.owed_repaired, second.owed_broken), (2, 0))
        self.assertEqual((first.owed_repaired, first.owed_broken), (0, 1))
        self.assertEqual(first.owed_broken_arrived, 1)
        self.assertEqual((refused.owed_repaired, refused.owed_broken), (0, 0))

    def test_a_point_owed_to_nothing_stops_it(self):
        with self.assertRaises(C.Mismatch):
            C.owe([self.event(0b01, 0)], 0, 0b11, 0, int.bit_count)


class TestTheClauses(unittest.TestCase):

    def test_every_clause_holding(self):
        got = found(holding())
        self.assertEqual([k for k, c in got.items() if not c["holds"]], [])
        self.assertEqual(list(got), [f"X{i}" for i in range(1, 10)])

    def test_rows_at_their_edge(self):
        read = holding()
        read[C.HELD_OUT[0]] = [run([ev("row", rows=1, owed_repaired=5)], repaired=100)]
        self.assertTrue(found(read)["X1"]["holds"])
        read[C.HELD_OUT[0]] = [run([ev("row", rows=1, owed_repaired=6)], repaired=100)]
        self.assertFalse(found(read)["X1"]["holds"])

    def test_the_shares_at_their_edges(self):
        read = holding()
        r = read[C.HELD_OUT[0]][0]
        self.assertEqual(found(read)["X2"]["reading"], F(3, 10))
        self.assertTrue(found(read)["X2"]["holds"])
        r["events"][3]["written_back"] = 1               # 30 + 24 of 100
        self.assertFalse(found(read)["X2"]["holds"])

    def test_undoing_at_its_edge(self):
        read = holding()
        r = read[C.HELD_OUT[0]][0]
        self.assertEqual(found(read)["X3"]["reading"], F(1, 3))
        r["events"][3]["form"] = "move"
        self.assertEqual(found(read)["X3"]["reading"], F(2, 3))
        self.assertFalse(found(read)["X3"]["holds"])

    def test_damaged_rules_at_their_edge(self):
        read = holding()
        r = read[C.HELD_OUT[0]][0]
        self.assertEqual(found(read)["X4"]["reading"], F(1, 2))
        r["events"][2]["damaged_rule"] = False
        self.assertFalse(found(read)["X4"]["holds"])

    def test_exceptions_against_replacements(self):
        read = holding()
        r = read[C.HELD_OUT[0]][0]
        self.assertTrue(found(read)["X5"]["holds"])
        r["events"][1]["owed_broken"] = 8                 # 8/45 against 8/54
        self.assertFalse(found(read)["X5"]["holds"])

    def test_the_check_at_its_edges(self):
        read = holding()
        r = read[C.HELD_OUT[0]][0]
        got = found(read)
        self.assertEqual(got["X6"]["reading"], F(25, 10))
        self.assertTrue(got["X7"]["holds"])
        r["events"][4]["breaks"] = 19                     # 19 against 2·10
        self.assertFalse(found(read)["X6"]["holds"])
        r["events"][4]["breaks"] = 30                     # 30·6 against 30·6
        self.assertFalse(found(read)["X7"]["holds"])

    def test_what_is_undone_at_its_edges(self):
        read = holding()
        got = found(read)
        self.assertEqual(got["X8"]["reading"], F(1, 3))
        self.assertEqual(got["X9"]["tried"], F(18, 30))
        self.assertEqual(got["X9"]["owed"], F(3, 10))
        self.assertTrue(got["X9"]["holds"])
        for s in C.HELD_OUT:
            read[s][0]["broken"] = 16
        self.assertFalse(found(read)["X8"]["holds"])

    def test_without_material_fails(self):
        read = {s: [run([ev("row", rows=1)])] for s in C.HELD_OUT}
        got = found(read)
        for k in ("X1", "X2", "X3", "X4", "X5", "X6", "X8", "X9"):
            self.assertFalse(got[k]["holds"], k)


class TestTheGates(unittest.TestCase):

    def stage(self, read: dict[str, list[dict]]) -> dict:
        return {"readings": {"model": {s: {r["run"]: {"repaired": r["repaired"],
                                                         "broken": r["broken"]}
                                             for r in rs} for s, rs in read.items()}}}

    def test_gate_3(self):
        e = ev("widen", owed_repaired=5, owed_broken=1)
        read = {s: [run([e], repaired=5, broken=1)] for s in C.HELD_OUT}
        self.assertTrue(all(g["passes"] for g in C.gates(read, self.stage(read))))
        stage = self.stage(read)
        stage["readings"]["model"][C.HELD_OUT[0]][0]["repaired"] = 6
        self.assertFalse(C.gates(read, stage)[2]["passes"])
        read[C.HELD_OUT[1]] = [run([e], repaired=4, broken=1)]
        self.assertFalse(C.gates(read, self.stage(read))[2]["passes"])


class TestTheSmokeRun(unittest.TestCase):
    """The development set, read whole. No figure is pinned."""

    @classmethod
    def setUpClass(cls):
        cls.read, _ = C.read_session_runs("smoke", range(4))

    def test_every_event_has_a_form_and_the_sums_hold(self):
        self.assertEqual(len(self.read), 4)
        for r in self.read:
            for e in r["events"]:
                self.assertIn(e["form"], C.FORMS + ("invalid", "unknown"))
                if not e["made"]:
                    self.assertIn(e["refused"], C.REFUSALS)
            self.assertEqual(sum(e["owed_repaired"] for e in r["events"]), r["repaired"])
            self.assertEqual(sum(e["owed_broken"] for e in r["events"]), r["broken"])


class TestTheRecord(unittest.TestCase):

    def test_constants(self):
        self.assertEqual((C.X1_ROWS, C.X2_BACK, C.X3_UNDO, C.X4_DAMAGED, C.X6_TIMES,
                          C.X8_OWED, C.X9_TIMES),
                         (F(1, 20), F(1, 3), F(1, 2), F(1, 4), 2, F(1, 2), 2))
        self.assertEqual(C.DEVELOPMENT, ("smoke",))
        self.assertEqual(len(C.HELD_OUT), 6)
        self.assertEqual(str(C.RECORD), "results_model_edit/changes.json")

    def test_it_is_post_run(self):
        self.assertTrue(C.PROVENANCE.startswith("POST-RUN"))
        self.assertIn("committed before the reading ran", C.PROVENANCE)
        self.assertIn("WHAT IS EXPECTED, WRITTEN BEFORE THE READING", C.__doc__)

    def test_it_refuses_before_reading_or_writing(self):
        with mock.patch.object(C.plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(C, "read_all") as reading:
            with self.assertRaises(SystemExit):
                C.main([])
            reading.assert_not_called()


if __name__ == "__main__":
    unittest.main()
