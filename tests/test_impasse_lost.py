"""
`impasse/lost.py` — the POST-RUN reading of what two of v1n's bases lost, and
through what. No figure of the reading.

What is pinned:
- the edges a base installed, each with the birth whose `ok` put it in the
  declared graph, and a redundant `ok` that put nothing there left out;
- a contested pair no edge names: the later rule's round leaving the earlier
  out with its reason, listing it, or never meeting it;
- the first call's messages rebuilt: v1n's at an impasse apart from v1c's by the
  notice alone, and the two arms' the same at a reported error and at a
  conflict;
- a rule of the queue classed by its birth against the other run, in each of
  the five classes, and the gap's points by class, a point two classes share
  counted mixed;
- W1 to W4 and Q1 to Q4 at their edges, and clauses without value failing;
- the six gates, each failing on its own;
- added after the first run: what stood at a ticket as it arrived, before and
  after a rule nested in the others was born, each beaten rule with what beat it
  and the birth that installed an edge; and the seventh gate refusing an arrival
  whose replay is not the row's outcome;
- the record's private keys dropped and its `_env` kept first, and that it is
  POST-RUN;
- that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path
from unittest import mock

from fidelity.replay import rule_from
from harness.domain import Case
from impasse import lost as LO
from impasse import plan
from impasse import references as R
from manual import instrument as MI
from rung2.engine2 import PriorityEngine

UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SPACE = MI.space()


def cond(attr, op, value):
    return {"attr": attr, "op": op, "value": value}


def rule(rid, action, conditions, born_at):
    return {"rule_id": rid, "action": action, "conditions": conditions, "born_at": born_at,
            "beats": [], "loses_to": [], "note": ""}


def engine_of(rules):
    eng = PriorityEngine(space=SPACE)
    for r in rules:
        eng.add(rule_from(r), born_at=r["born_at"], keep_id=True)
    return eng


SEV1 = [cond("severity", "eq", 1)]
ENT = [cond("customer_tier", "eq", "enterprise")]
SEV1_ENT = SEV1 + ENT
SEV1_BUS_OFF = SEV1 + [cond("customer_tier", "eq", "business"), cond("off_hours", "eq", True)]


class TestInstalled(unittest.TestCase):

    def test_the_birth_that_installed_each_edge(self):
        rules = [rule("R0001", "T2_TECHNICAL", SEV1, 1),
                 rule("R0002", "ONCALL_ESCALATION", SEV1_ENT, 2),
                 rule("R0003", "ACCOUNT_MANAGER", ENT, 3)]
        eng = engine_of(rules)
        self.assertEqual(eng.try_edge("R0003", "R0001"), "ok")
        record = {"rules": rules,
                  "records": [{"idx": 1, "edge_reasons": []},
                              {"idx": 2, "edge_reasons": ["ok"]},
                              {"idx": 3, "edge_reasons": ["ok"]}],
                  # R0002 lies inside R0001: an ok that installs nothing.
                  "edge_log": [["R0002", "R0001", "ok"], ["R0003", "R0001", "ok"]]}
        self.assertEqual(LO.installed_at(record, eng), {("R0003", "R0001"): 3})


class TestUntried(unittest.TestCase):

    def record(self, left_out=None, listed=None):
        return {"escalations": [
            {"idx": 5, "rule_id": "R0001", "verdict": "nacida", "kind": "IMPASSE",
             "calls": [{"left_out": {}}]},
            {"idx": 9, "rule_id": "R0002", "verdict": "nacida", "kind": "ERROR",
             "listed": listed or [], "calls": [{"left_out": left_out or {}}]}]}

    def test_the_later_round(self):
        born = {"R0001": 5, "R0002": 9}
        for record, how in ((self.record(left_out={"R0001": "governed"}), "governed"),
                            (self.record(listed=["R0001"]), LO.LISTED),
                            (self.record(), LO.NOT_MET)):
            with self.subTest(how=how):
                got = LO.why_untried(record, "R0002", "R0001", born)
                self.assertEqual((got["earlier"], got["later"], got["later_cause"],
                                  got["earlier_in_later_round"]),
                                 ("R0001", "R0002", "ERROR", how))


class TestTheMessages(unittest.TestCase):

    def test_the_notice_alone_parts_the_arms(self):
        case = MI.corpus()[0]
        self.assertNotEqual(LO.first_messages(case, "v1n", plan.IMPASSE),
                            LO.first_messages(case, "v1c", plan.IMPASSE))
        for cause in (plan.CONFLICT, plan.ERROR, None):
            with self.subTest(cause=cause):
                self.assertEqual(LO.first_messages(case, "v1n", cause),
                                 LO.first_messages(case, "v1c", cause))


def tickets(rows):
    return [{"idx": i, "escalated": True, "first_call": {"messages": m}} for i, m in rows]


def esc(idx, conditions):
    return {"idx": idx, "calls": [{"payload": {"action": "ONCALL_ESCALATION",
                                               "conditions": conditions}}]}


class TestTheBirths(unittest.TestCase):

    def setUp(self):
        self.c_rules = [rule("R0001", "ONCALL_ESCALATION", SEV1_ENT, 10),
                        rule("R0002", "ONCALL_ESCALATION", SEV1_BUS_OFF, 20),
                        rule("R0003", "ONCALL_ESCALATION", SEV1_ENT, 30),
                        rule("R0004", "ONCALL_ESCALATION", SEV1_ENT, 40),
                        rule("R0005", "ONCALL_ESCALATION", SEV1_ENT, 50),
                        rule("R0006", "T2_TECHNICAL", SEV1, 60)]
        self.c_record = {"rules": self.c_rules,
                         "escalations": [esc(10, SEV1_ENT), esc(20, SEV1_BUS_OFF),
                                         esc(30, SEV1_ENT), esc(40, SEV1_ENT)]}
        self.n_record = {"rules": [],
                         "escalations": [esc(10, SEV1_ENT + [cond("product", "eq", "api")]),
                                         esc(20, SEV1_BUS_OFF), esc(40, SEV1_ENT)]}
        self.c_t = tickets([(10, "a"), (20, "b"), (30, "c"), (40, "d")])
        self.n_t = tickets([(10, "a"), (20, "b"), (40, "x")])

    def test_each_class(self):
        got = LO.classify_births(self.c_t, self.n_t, self.c_record, self.n_record, SPACE)
        self.assertEqual(got, {"R0001": LO.DRAWN, "R0002": LO.DRAWN_ALIKE, "R0003": LO.ALONE,
                               "R0004": LO.OTHER_MESSAGES, "R0005": LO.ELSEWHERE})

    def test_the_gap_by_class(self):
        engine = engine_of(self.c_rules[:3])
        ent, off = engine.ext["R0001"], engine.ext["R0002"]
        parts = {LO.H04: ent, LO.H05: off}
        c = {"_right": ent | off, "_engine": engine, "tickets": self.c_t}
        n = {"_right": 0, "tickets": self.n_t}
        c_record = {"rules": self.c_rules[:3], "escalations": self.c_record["escalations"][:3]}
        got = LO.read_gap(c, n, c_record, self.n_record, SPACE, parts)
        self.assertEqual(got["gap_by_part"], {LO.H04: ent.bit_count(), LO.H05: off.bit_count()})
        # R0001 and R0003 share their extension: drawn beside this-run-alone is mixed.
        self.assertEqual(got["mixed"][LO.H04], ent.bit_count())
        self.assertEqual(got["by_class"][LO.DRAWN_ALIKE][LO.H05], off.bit_count())
        self.assertEqual(got["by_class"][LO.ALONE][LO.H04], 0)
        self.assertEqual(got["back"], 0)
        r2 = next(r for r in got["rules"] if r["rule_id"] == "R0002")
        self.assertTrue(r2["inside_it"][LO.H05])
        self.assertFalse(r2["inside_it"][LO.H04])


def part(lost=100, conflict=60, held=50, refused=()):
    return {"ways": {"lost": lost, "conflict": conflict},
            "held_by_refused_of_the_queue": held, "refused": list(refused)}


def refused(side=LO.RF.LOSS, closes=LO.RF.OWN, ours=True):
    return {"winner": "R1", "loser": "R2", "winner_of_the_queue": ours,
            "at_its_try": {"side": side, "closes": closes}}


class TestExpectationA(unittest.TestCase):

    def verdicts(self, parts):
        return {c["clause"]: c["holds"] for c in LO.expectation_a({"parts": parts})}

    def test_every_clause_holding(self):
        got = self.verdicts({"H13": part(refused=[refused()]), "H01": part()})
        self.assertEqual(sorted(got), ["W1", "W2", "W3", "W4"])
        self.assertTrue(all(got.values()))

    def test_the_edges(self):
        self.assertTrue(self.verdicts({"H13": part(conflict=50)})["W1"])
        self.assertFalse(self.verdicts({"H13": part(conflict=49)})["W1"])
        self.assertTrue(self.verdicts({"H13": part(held=50)})["W2"])
        self.assertFalse(self.verdicts({"H13": part(held=49)})["W2"])
        mixed = [refused(), refused(side=LO.RF.WIN, closes=LO.RF.CONTAINMENT)]
        got = self.verdicts({"H13": part(refused=mixed)})
        self.assertFalse(got["W3"])
        self.assertTrue(got["W4"])                     # one of two, at the line
        got = self.verdicts({"H13": part(refused=[refused(closes=LO.RF.EITHER),
                                                  refused(closes=None),
                                                  refused(closes=LO.RF.CONTAINMENT)])})
        self.assertTrue(got["W3"])
        self.assertFalse(got["W4"])
        # an edge whose winner is of another queue is read by neither clause
        got = self.verdicts({"H13": part(refused=[refused(), refused(side=LO.RF.WIN,
                                                                     ours=False)])})
        self.assertTrue(got["W3"] and got["W4"])

    def test_clauses_without_value_fail(self):
        got = self.verdicts({"H13": part(lost=0, conflict=0, held=0)})
        self.assertFalse(any(got.values()))


def ticket(idx, escalated, decided_by=None):
    t = {"idx": idx, "escalated": escalated}
    if decided_by is not None:
        t["decided_by"] = decided_by
    return t


class TestExpectationB(unittest.TestCase):

    def runs(self, inside=True, alone=60, gap04=100, noticed=True, unwritten=50, lost=100):
        c = {"tickets": [{"idx": LO.CASE_257, "escalated": True,
                          "first_call": {"rule_born": "R0007"}},
                         ticket(954, True)]}
        n = {"tickets": [ticket(LO.CASE_257, True),
                         ticket(954, False, {"rule_id": "R0003", "born_at": 13,
                                             "birth_cause": "IMPASSE",
                                             "birth_carried_the_notice": noticed})],
             "reading": {"ways": {"unwritten": unwritten, "lost": lost}}}
        gap = {"gap_by_part": {LO.H04: gap04, LO.H05: 40},
               "by_class": {LO.ALONE: {LO.H04: alone, LO.H05: 0}},
               "rules": [{"rule_id": "R0007", "inside_it": {LO.H04: False, LO.H05: inside}}]}
        return c, n, gap

    def verdicts(self, **kw):
        return {x["clause"]: x["holds"] for x in LO.expectation_b(*self.runs(**kw))}

    def test_every_clause_holding(self):
        got = self.verdicts()
        self.assertEqual(sorted(got), ["Q1", "Q2", "Q3", "Q4"])
        self.assertTrue(all(got.values()))

    def test_the_edges(self):
        self.assertFalse(self.verdicts(inside=False)["Q1"])
        self.assertTrue(self.verdicts(alone=50)["Q2"])
        self.assertFalse(self.verdicts(alone=49)["Q2"])
        self.assertFalse(self.verdicts(noticed=False)["Q3"])
        self.assertTrue(self.verdicts(unwritten=50)["Q4"])
        self.assertFalse(self.verdicts(unwritten=49)["Q4"])

    def test_clauses_without_value_fail(self):
        c, n, gap = self.runs(gap04=0, lost=0, unwritten=0)
        gap["gap_by_part"][LO.H05] = 0
        n["tickets"] = [ticket(LO.CASE_257, True), ticket(954, True)]
        got = {x["clause"]: x["holds"] for x in LO.expectation_b(c, n, gap)}
        self.assertEqual(got, {"Q1": False, "Q2": False, "Q3": False, "Q4": False})

    def test_the_lines(self):
        self.assertEqual((LO.W_HALF, LO.Q_HALF, LO.CASE_257, LO.A_RUN, LO.B_DRAWS),
                         (Fraction(1, 2), Fraction(1, 2), 257, ("v1n", 2), 1))
        self.assertEqual(LO.CLOSED_BY_OWN, (LO.RF.OWN, LO.RF.EITHER))


class TestTheGates(unittest.TestCase):

    KEYS = ("walked", "lost_is_stage_c", "parts_partition", "wholes_hold",
            "refusals_are_the_log", "queue_is_stage_c", "notice_where_said")
    OF = {"walked": 1, "lost_is_stage_c": 1, "parts_partition": 2, "wholes_hold": 3,
          "refusals_are_the_log": 4, "queue_is_stage_c": 5, "notice_where_said": 6}

    def run_gates(self, **off):
        facts = {"v1c_r1": {k: True for k in self.KEYS},
                 "v1n_r1": {k: not off.get(k, False) for k in self.KEYS}}
        return {(g["run"], g["gate"]): g["passes"] for g in LO.gates(facts)}

    def test_every_gate_passing(self):
        got = self.run_gates()
        self.assertEqual(len(got), 12)
        self.assertTrue(all(got.values()))

    def test_each_gate_failing(self):
        for k, g in self.OF.items():
            with self.subTest(fact=k):
                got = self.run_gates(**{k: True})
                self.assertEqual({key for key, v in got.items() if not v}, {("v1n_r1", g)})


PRIOR5 = ENT + [cond("prior_tickets_30d", "gte", 5)]
ONCALL_CUT = SEV1 + PRIOR5


class TestTheArrival(unittest.TestCase):
    """ADDED AFTER THE FIRST RUN: what stood at a ticket as it arrived."""

    def record(self, outcome="ACTION"):
        rules = [rule("R0001", "ACCOUNT_MANAGER", PRIOR5, 0),
                 rule("R0002", "T2_TECHNICAL", SEV1, 5),
                 rule("R0003", "ONCALL_ESCALATION", ONCALL_CUT, 9)]
        return {"rules": rules, "notice_at": [0],
                "records": [{"idx": 0, "edge_reasons": []},
                            {"idx": 5, "edge_reasons": ["ok"]},
                            {"idx": 7, "edge_reasons": [], "outcome": outcome},
                            {"idx": 9, "edge_reasons": []},
                            {"idx": 10, "edge_reasons": [], "outcome": "ACTION"}],
                "edge_log": [["R0001", "R0002", "ok"]],
                "escalations": [{"idx": 0, "kind": plan.IMPASSE}, {"idx": 5, "kind": plan.ERROR},
                                {"idx": 9, "kind": plan.CONFLICT}]}

    def case(self):
        return Case(has_security_keyword=False, severity=1, customer_tier="enterprise",
                    product="mobile", channel="portal", prior_tickets_30d=6, off_hours=False,
                    language="en")

    def test_before_and_after_a_nested_rule_is_born(self):
        cases = {7: self.case(), 10: self.case()}
        got = LO.at_arrival(self.record(), 7, SPACE, cases)
        self.assertEqual((got["outcome"], got["stood_queues"]), ("ACTION", ["ACCOUNT_MANAGER"]))
        by = {r["rule_id"]: r for r in got["matched"]}
        self.assertEqual(sorted(by), ["R0001", "R0002"])
        self.assertTrue(by["R0001"]["stood"] and by["R0001"]["birth_carried_the_notice"])
        self.assertEqual([(b["rule_id"], b["by"], b["installed_at"], b["birth_cause"])
                          for b in by["R0002"]["beaten_by"]],
                         [("R0001", "edge", 5, plan.IMPASSE)])
        got = LO.at_arrival(self.record(), 10, SPACE, cases)
        by = {r["rule_id"]: r for r in got["matched"]}
        self.assertEqual(got["stood_queues"], ["ONCALL_ESCALATION"])
        self.assertEqual([(b["rule_id"], b["by"]) for b in by["R0001"]["beaten_by"]],
                         [("R0003", "containment")])
        self.assertEqual(sorted((b["rule_id"], b["by"]) for b in by["R0002"]["beaten_by"]),
                         [("R0001", "edge"), ("R0003", "containment")])

    def test_the_seventh_gate(self):
        arrivals = {"v1n_r1": [{"idx": 7, "outcome": "ACTION"}]}
        self.assertTrue(LO.arrivals_gate({"v1n_r1": self.record()},
                                         {"arrivals": arrivals})[0]["passes"])
        self.assertFalse(LO.arrivals_gate({"v1n_r1": self.record("CONFLICT")},
                                          {"arrivals": arrivals})[0]["passes"])
        self.assertFalse(LO.arrivals_gate({"v1n_r1": self.record()},
                                          {"arrivals": {"v1n_r1": []}})[0]["passes"])


class TestTheRecord(unittest.TestCase):

    def test_private_keys_dropped(self):
        got = LO.private({"a": 1, "_b": 2, "c": [{"_d": 3, "e": 4}]})
        self.assertEqual(got, {"a": 1, "c": [{"e": 4}]})

    def test_it_is_post_run(self):
        self.assertIn("POST-RUN", LO.PROVENANCE)
        self.assertIn("before the reading ran", LO.PROVENANCE)
        self.assertEqual(LO.record_path(), plan.OUT / "lost.json")
        self.assertIs(LO.WHOLE, R.WHOLE)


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
                    LO.main(argv)
                read.assert_not_called()
                write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
