"""
`missing/rounds.py` — the POST-RUN reading of how often a v1c round's answer
sets the listed rules the ticket matches apart from the rest. No figure of the
reading.

What is pinned:
- an unplaced answer's class in each of its four classes, the ticket's rules
  alone and the others alone only where both kinds are listed;
- the kinds a list holds, the bands of its length at their edges, a placed
  rule's side, and what a citation outside the list is;
- a round read off an escalation: the ticket's rules and the others in the
  list's order, the rules placed and left, their sides, the citations outside
  the list, the rule that decided at a reported error, an answer that placed
  every rule without a class, and no answer where the call never came back,
  where the answer changed the rule, or where no round was sent;
- the tallies, the rule shares, the shares at reported errors by the kinds
  listed, the sides of the answers that set apart, the citations outside the
  list by class, and the rule that decided, on rounds built by hand;
- Q1 to Q5 at their edges, and clauses over nothing failing;
- the gates' parts on records built by hand, each failing on its own, and
  refusing empty sets;
- the 27 runs scheduled, three of `PLAN_PLACEMENT.md`'s v1c and six of each
  other plan, and no v1b run;
- the record's path, that it is POST-RUN, and that the writer refuses unsigned
  before it reads or writes.
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from unittest import mock

from missing import rounds as R

F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}


class Rule:
    def __init__(self, rule_id, hit):
        self.rule_id, self.hit = rule_id, hit

    def matches(self, case):
        return self.hit


def a_row(ticket_rules, others, placed=None, cause="ERROR", plan="missing", verdict=None,
          answer=True, sides=None, outside=()):
    """A round as `round_of` gives it, built by hand."""
    listed = list(ticket_rules) + list(others)
    row = {"run": f"{plan}/v1c_r1", "plan": plan, "arm": "v1c", "ticket": 5, "cause": cause,
           "verdict": verdict, "listed": listed, "band": R.band(len(listed)),
           "ticket_rules": list(ticket_rules), "others": list(others),
           "kinds": R.kinds_of(list(ticket_rules), list(others)), "decided_by": None,
           "decided_by_listed": None, "answer": None}
    if answer:
        placed = list(listed if placed is None else placed)
        left = [x for x in listed if x not in placed]
        row["answer"] = {"placed": placed, "left_without_a_side": left,
                         "sides": sides or {x: R.BEATS for x in placed},
                         "cited_outside_the_list": [{"cited": c, "in": "beats", "is": k}
                                                    for c, k in outside],
                         "class": R.class_of(list(ticket_rules), list(others), placed)
                         if left else None}
    return row


class TheClasses(unittest.TestCase):

    def test_each_class(self):
        m, o = ["R1", "R2"], ["R3", "R4"]
        self.assertEqual(R.class_of(m, o, ["R1", "R2"]), R.TICKET_ALONE)
        self.assertEqual(R.class_of(m, o, ["R4", "R3"]), R.OTHERS_ALONE)
        self.assertEqual(R.class_of(m, o, []), R.NONE_PLACED)
        self.assertEqual(R.class_of(m, o, ["R1"]), R.SOME_PLACED)
        self.assertEqual(R.class_of(m, o, ["R1", "R2", "R3"]), R.SOME_PLACED)
        self.assertEqual(R.class_of(m, o, ["R3"]), R.SOME_PLACED)

    def test_apart_only_where_both_kinds_are_listed(self):
        self.assertEqual(R.class_of(["R1", "R2"], [], ["R1"]), R.SOME_PLACED)
        self.assertEqual(R.class_of([], ["R3", "R4"], ["R3"]), R.SOME_PLACED)
        self.assertEqual(R.class_of([], ["R3"], []), R.NONE_PLACED)
        self.assertEqual(R.class_of(["R1"], [], []), R.NONE_PLACED)

    def test_kinds(self):
        self.assertEqual(R.kinds_of(["R1"], ["R2"]), R.BOTH)
        self.assertEqual(R.kinds_of(["R1"], []), R.TICKET_ONLY)
        self.assertEqual(R.kinds_of([], ["R2"]), R.OTHERS_ONLY)

    def test_bands_at_their_edges(self):
        self.assertEqual([R.band(n) for n in (1, 2, 5, 6, 10, 11, 40)],
                         ["1", "2-5", "2-5", "6-10", "6-10", "11+", "11+"])

    def test_sides(self):
        self.assertEqual(R.side_of("R1", {"R1"}, set()), R.BEATS)
        self.assertEqual(R.side_of("R1", set(), {"R1"}), R.LOSES_TO)
        self.assertEqual(R.side_of("R1", {"R1"}, {"R1"}), R.BOTH_SIDES)

    def test_outside_the_list(self):
        rules = {"R1": {}, "R9": {}}
        self.assertIsNone(R.outside_of("R1", ["R1"], rules))
        self.assertEqual(R.outside_of("H13", ["R1"], rules), R.MANUAL)
        self.assertEqual(R.outside_of("R9", ["R1"], rules), R.BASE_RULE)
        self.assertEqual(R.outside_of("H130", ["R1"], rules), R.ELSE)
        self.assertEqual(R.outside_of("R0099", ["R1"], rules), R.ELSE)


class TheRound(unittest.TestCase):

    def run_with(self, calls, kind="ERROR", listed=("R2", "R1", "R3"), verdict="sin_situar"):
        hits = {"R1": True, "R2": False, "R3": True, "R9": False}
        return {"name": "missing/v1c_r1", "plan": "missing", "arm": "v1c",
                "rules": {rid: {"rule": Rule(rid, h), "action": "B", "born_at": 1, "ext": 0}
                          for rid, h in hits.items()},
                "rows": {5: {"engine_rule": "R3"}},
                "escalations": [{"idx": 5, "kind": kind, "verdict": verdict,
                                 "listed": list(listed), "calls": calls}]}

    def calls(self, unplaced, beats=(), loses=()):
        return [{"round": 0, "payload": {"action": "A"}, "listed": ["R2", "R1", "R3"],
                 "unplaced": ["R1", "R2", "R3"]},
                {"round": 1, "payload": {"action": "A", "beats": list(beats),
                                         "loses_to": list(loses)}, "unplaced": unplaced}]

    def read(self, run):
        return R.round_of(run, run["escalations"][0])

    def test_the_ticket_s_rules_and_the_others_in_the_list_s_order(self):
        got = self.read(self.run_with(self.calls(["R2"], beats=["R3"], loses=["R1"])))
        self.assertEqual(got["listed"], ["R2", "R1", "R3"])
        self.assertEqual(got["ticket_rules"], ["R1", "R3"])
        self.assertEqual(got["others"], ["R2"])
        self.assertEqual(got["kinds"], R.BOTH)
        self.assertEqual(got["band"], "2-5")

    def test_the_answer(self):
        got = self.read(self.run_with(self.calls(["R2"], beats=["R3", "H13", "R9"],
                                                 loses=["R1", "R3", "foo"])))
        a = got["answer"]
        self.assertEqual(a["placed"], ["R1", "R3"])
        self.assertEqual(a["left_without_a_side"], ["R2"])
        self.assertEqual(a["sides"], {"R1": R.LOSES_TO, "R3": R.BOTH_SIDES})
        self.assertEqual([(x["cited"], x["in"], x["is"]) for x in a["cited_outside_the_list"]],
                         [("H13", "beats", R.MANUAL), ("R9", "beats", R.BASE_RULE),
                          ("foo", "loses_to", R.ELSE)])
        self.assertEqual(a["class"], R.TICKET_ALONE)

    def test_the_rule_that_decided_at_an_error_alone(self):
        got = self.read(self.run_with(self.calls([])))
        self.assertEqual((got["decided_by"], got["decided_by_listed"]), ("R3", True))
        got = self.read(self.run_with(self.calls([]), kind="IMPASSE"))
        self.assertEqual((got["decided_by"], got["decided_by_listed"]), (None, None))

    def test_every_rule_placed_has_no_class(self):
        got = self.read(self.run_with(self.calls([]), verdict="nacida"))
        self.assertEqual(got["answer"]["placed"], ["R2", "R1", "R3"])
        self.assertIsNone(got["answer"]["class"])
        self.assertFalse(R.unplaced(got))
        self.assertTrue(R.answered(got))

    def test_no_answer(self):
        calls = self.calls([])
        calls[1]["payload"] = None
        self.assertIsNone(self.read(self.run_with(calls))["answer"])     # never came back
        calls = self.calls([])
        del calls[1]["unplaced"]
        self.assertIsNone(self.read(self.run_with(calls))["answer"])     # the rule changed
        self.assertIsNone(self.read(self.run_with(self.calls([])[:1]))["answer"])

    def test_no_round_sent(self):
        run = self.run_with(self.calls([]), listed=())
        self.assertIsNone(self.read(run))
        self.assertEqual(R.read_rounds({"m": run}), [])


class TheReading(unittest.TestCase):

    def test_tally(self):
        rows = [a_row(["R1"], ["R2"]),
                a_row(["R1"], ["R2"], placed=["R1"]),
                a_row(["R1"], ["R2"], answer=False, verdict="cambiada"),
                a_row([], ["R2", "R3"], placed=[])]
        got = R.tally(rows)
        self.assertEqual((got["rounds"], got["answered"], got["unplaced"]), (4, 3, 2))
        self.assertEqual(got["without_an_answer"], {"cambiada": 1})
        self.assertEqual(got["classes"], {R.TICKET_ALONE: 1, R.OTHERS_ALONE: 0,
                                          R.NONE_PLACED: 1, R.SOME_PLACED: 0})
        self.assertEqual((got["set_apart"], got["unplaced_listing_both_kinds"]), (1, 1))

    def test_rule_shares_over_unplaced_answers_of_both_kinds(self):
        rows = [a_row(["R1", "R2"], ["R3"], placed=["R1"]),
                a_row(["R1"], ["R3", "R4"], placed=["R1", "R3"]),
                a_row(["R1"], ["R3"]),                         # every rule placed
                a_row([], ["R3", "R4"], placed=["R3"])]         # no ticket's rule listed
        got = R.rule_shares(rows)
        self.assertEqual(got["answers"], 2)
        self.assertEqual(got["the_ticket_s_rules"], {"of": 3, "count": 2, "share": F(2, 3)})
        self.assertEqual(got["the_others"], {"of": 3, "count": 1, "share": F(1, 3)})

    def test_at_reported_errors(self):
        rows = [a_row(["R1"], ["R2"], placed=["R1"]),
                a_row(["R1"], ["R2"]),
                a_row([], ["R2", "R3"], placed=[]),
                a_row([], ["R2", "R3"]),
                a_row([], ["R2", "R3"]),
                a_row(["R1"], ["R2"], placed=[], cause="CONFLICT"),   # not an error
                a_row([], ["R2"], placed=[]),                         # one rule
                a_row(["R1"], ["R2"], answer=False)]                  # no answer
        got = R.at_errors(rows)
        self.assertEqual(got[R.BOTH]["all"], {"of": 2, "count": 1, "share": F(1, 2)})
        self.assertEqual(got[R.OTHERS_ONLY]["all"], {"of": 3, "count": 1, "share": F(1, 3)})
        self.assertEqual(got[R.TICKET_ONLY]["all"], {"of": 0, "count": 0, "share": None})
        self.assertEqual(got[R.BOTH]["by_length"]["2-5"]["of"], 2)
        self.assertEqual(got[R.BOTH]["by_length"]["11+"]["of"], 0)

    def test_the_rule_that_decided(self):
        a = a_row(["R1"], ["R2"], placed=["R1"])
        a.update(decided_by="R1", decided_by_listed=True)
        b = a_row([], ["R2", "R3"], placed=[])
        b.update(decided_by="R7", decided_by_listed=False)
        c = a_row([], ["R2"], cause="IMPASSE")
        got = R.decided_listed([a, b, c])
        self.assertEqual(got["rounds"], {"of": 2, "count": 1, "share": F(1, 2)})
        self.assertEqual(got["unplaced"][R.TICKET_ALONE], {"of": 1, "count": 1, "share": F(1)})
        self.assertEqual(got["unplaced"][R.NONE_PLACED], {"of": 1, "count": 0, "share": F(0)})

    def test_sides_and_citations_outside(self):
        rows = [a_row(["R1", "R2"], ["R3"], placed=["R1", "R2"],
                      sides={"R1": R.BEATS, "R2": R.BOTH_SIDES}, outside=[("H13", R.MANUAL)]),
                a_row(["R1"], ["R3", "R4"], placed=["R3", "R4"],
                      sides={"R3": R.LOSES_TO, "R4": R.LOSES_TO}),
                a_row([], ["R3"], placed=[], outside=[("H13", R.MANUAL), ("R9", R.BASE_RULE)])]
        got = R.sides(rows)
        self.assertEqual(got[R.TICKET_ALONE], {R.BEATS: 1, R.LOSES_TO: 0, R.BOTH_SIDES: 1})
        self.assertEqual(got[R.OTHERS_ALONE], {R.BEATS: 0, R.LOSES_TO: 2, R.BOTH_SIDES: 0})
        out = R.outside(rows)
        self.assertEqual((out["answers"], out["citing_outside"]), (3, 2))
        self.assertEqual(out["by_what"], {R.MANUAL: 2, R.BASE_RULE: 1, R.ELSE: 0})
        self.assertEqual(out["by_class"][R.NONE_PLACED][R.BASE_RULE], 1)
        self.assertEqual(out["by_class"][R.TICKET_ALONE][R.MANUAL], 1)


class TheExpectation(unittest.TestCase):

    def clauses(self, rows):
        return {c["clause"]: c for c in R.expectation(rows)}

    def test_q1_at_a_third(self):
        rows = [a_row(["R1"], ["R2"], placed=["R1"]),
                a_row(["R1"], ["R2"], placed=[]),
                a_row(["R1"], ["R2", "R3"], placed=["R1", "R2"])]
        self.assertTrue(self.clauses(rows)["Q1"]["holds"])                  # 1 of 3
        rows.append(a_row(["R1"], ["R2"], placed=[]))
        self.assertFalse(self.clauses(rows)["Q1"]["holds"])                 # 1 of 4
        self.assertFalse(self.clauses([a_row([], ["R2"], placed=[])])["Q1"]["holds"])

    def test_q2_needs_more_not_as_much(self):
        rows = [a_row(["R1"], ["R2"], placed=["R1"])]
        self.assertTrue(self.clauses(rows)["Q2"]["holds"])
        rows = [a_row(["R1", "R2"], ["R3", "R4"], placed=["R1", "R3"])]
        self.assertFalse(self.clauses(rows)["Q2"]["holds"])                 # 1/2 against 1/2
        self.assertFalse(self.clauses([a_row([], ["R2"], placed=[])])["Q2"]["holds"])

    def test_q3_four_plans(self):
        rows = [a_row(["R1"], ["R2"], placed=["R1"], plan=p)
                for p in ("placement", "whole", "impasse", "reported")]
        self.assertTrue(self.clauses(rows)["Q3"]["holds"])
        self.assertFalse(self.clauses(rows[:3])["Q3"]["holds"])
        rows[3] = a_row(["R1"], ["R2"], placed=[], plan="reported")
        self.assertFalse(self.clauses(rows)["Q3"]["holds"])

    def test_q4_below_half(self):
        rows = [a_row(["R1"], ["R2"], placed=["R1"]), a_row([], ["R2"], placed=[]),
                a_row([], ["R2", "R3"], placed=["R2"])]
        self.assertTrue(self.clauses(rows)["Q4"]["holds"])                  # 1 of 3
        self.assertFalse(self.clauses(rows[:2])["Q4"]["holds"])             # 1 of 2
        self.assertFalse(self.clauses([a_row(["R1"], ["R2"])])["Q4"]["holds"])

    def test_q5_higher_where_both_kinds_are_listed(self):
        rows = [a_row(["R1"], ["R2"], placed=["R1"]), a_row(["R1"], ["R2"]),
                a_row([], ["R2", "R3"], placed=[]), a_row([], ["R2", "R3"]),
                a_row([], ["R2", "R3"])]
        self.assertTrue(self.clauses(rows)["Q5"]["holds"])                  # 1/2 against 1/3
        rows.append(a_row([], ["R2", "R3"], placed=[]))
        self.assertFalse(self.clauses(rows)["Q5"]["holds"])                 # 1/2 against 1/2
        self.assertFalse(self.clauses(rows[:2])["Q5"]["holds"])             # nothing to set beside


class TheGates(unittest.TestCase):

    def runs(self):
        out, stage_c = {}, {}
        for key, _, _, n in R.PLANS:
            for i in range(n):
                tag = f"v1c_r{i}"
                out[f"{key}/{tag}"] = {"plan": key, "arm": "v1c", "tag": tag,
                                       "record": {"protocol": "v1c"}}
                stage_c.setdefault(key, {})[tag] = {"rebuilt_is_the_run": True}
        return out, stage_c

    def test_the_runs(self):
        runs, stage_c = self.runs()
        self.assertTrue(R.runs_ok(runs, stage_c))
        name = next(iter(runs))
        broken = dict(runs)
        broken.pop(name)
        self.assertFalse(R.runs_ok(broken, stage_c))
        runs[name]["record"]["protocol"] = "v1b"
        self.assertFalse(R.runs_ok(runs, stage_c))
        runs, stage_c = self.runs()
        stage_c["whole"]["v1c_r0"]["rebuilt_is_the_run"] = False
        self.assertFalse(R.runs_ok(runs, stage_c))
        runs, stage_c = self.runs()
        runs["whole/v1c_r0"]["plan"] = "missing"                          # 27, but 5 and 7
        self.assertFalse(R.runs_ok(runs, stage_c))
        self.assertFalse(R.runs_ok({}, stage_c))

    def answered_run(self, record_left=("R2",), verdict="sin_situar", listed=("R2", "R1"),
                     kept=("R1", "R2"), answer=True):
        calls = [{"round": 0, "listed": ["R2", "R1"], "unplaced": list(kept),
                  "payload": {"action": "A"}}]
        if answer:
            calls.append({"round": 1, "payload": {"action": "A", "beats": ["R1"]},
                          "unplaced": list(record_left)})
        return {"m": {"escalations": [{"idx": 5, "kind": "ERROR", "verdict": verdict,
                                       "listed": list(listed), "calls": calls}]}}

    def test_the_answers(self):
        self.assertTrue(R.answers_ok(self.answered_run()))
        self.assertFalse(R.answers_ok(self.answered_run(record_left=("R1",))))
        self.assertFalse(R.answers_ok(self.answered_run(verdict="nacida")))
        self.assertFalse(R.answers_ok(self.answered_run(listed=("R1", "R2"))))
        self.assertFalse(R.answers_ok(self.answered_run(kept=("R1",))))
        self.assertFalse(R.answers_ok(self.answered_run(answer=False, verdict="nacida")))
        self.assertFalse(R.answers_ok(self.answered_run(answer=False)))     # nothing answered
        self.assertFalse(R.answers_ok({}))

    def listed_run(self, ext=0b0011, born_at=1, action="B", listed=("R1",)):
        return {"m": {"rules": {"R1": {"ext": ext, "born_at": born_at, "action": action}},
                      "escalations": [{"idx": 5, "listed": list(listed),
                                       "calls": [{"round": 0, "payload": {"action": "A"}}]}]}}

    def test_the_lists(self):
        with mock.patch.object(R.PO, "draft_ext", return_value=0b0110):
            self.assertTrue(R.lists_ok(self.listed_run()))                  # crossing
            self.assertTrue(R.lists_ok(self.listed_run(ext=0b0110)))        # equal
            self.assertFalse(R.lists_ok(self.listed_run(ext=0b0010)))       # inside
            self.assertFalse(R.lists_ok(self.listed_run(ext=0b1110)))       # containing
            self.assertFalse(R.lists_ok(self.listed_run(born_at=5)))
            self.assertFalse(R.lists_ok(self.listed_run(action="A")))
            self.assertFalse(R.lists_ok(self.listed_run(listed=("R1", "R1"))))
            self.assertFalse(R.lists_ok(self.listed_run(listed=("R7",))))
            self.assertFalse(R.lists_ok({}))
        with mock.patch.object(R.PO, "draft_ext", return_value=None):
            self.assertFalse(R.lists_ok(self.listed_run()))

    def test_impasses(self):
        self.assertTrue(R.impasses_ok([a_row([], ["R2"], cause="IMPASSE"),
                                       a_row(["R1"], ["R2"])]))
        self.assertFalse(R.impasses_ok([a_row(["R1"], ["R2"], cause="IMPASSE")]))
        self.assertFalse(R.impasses_ok([a_row(["R1"], ["R2"])]))

    def six(self):
        rows, rounds = [], []
        for t in range(6):
            pair = {}
            for side, run in (("the_run_where_it_was_born", "v1m_r1"),
                              ("the_run_that_left_it_unplaced", "v1n_r1")):
                r = a_row(["R1"], ["R2"], placed=["R1"])
                r.update(run=f"missing/{run}", ticket=t)
                rows.append(r)
                pair[side] = {"run": run, "listed": ["R1", "R2"],
                              "listed_the_ticket_matches": ["R1"],
                              "answer": {"placed": ["R1"], "left_without_a_side": ["R2"]}}
            rounds.append({"ticket": t, **pair})
        return rows, {"added_after_the_first_run": {"rounds": rounds}}

    def test_the_six_rounds(self):
        rows, gain = self.six()
        self.assertTrue(R.six_ok(rows, gain))
        gain["added_after_the_first_run"]["rounds"][2]["the_run_that_left_it_unplaced"][
            "answer"]["placed"] = []
        self.assertFalse(R.six_ok(rows, gain))
        rows, gain = self.six()
        self.assertFalse(R.six_ok(rows[1:], gain))
        rows, gain = self.six()
        gain["added_after_the_first_run"]["rounds"].pop()
        self.assertFalse(R.six_ok(rows, gain))
        self.assertFalse(R.six_ok(rows, {}))

    def test_five_gates(self):
        facts = {k: True for k in ("runs", "answers", "lists", "impasses", "six")}
        self.assertEqual([g["gate"] for g in R.gates(facts)], list(range(1, 6)))
        self.assertTrue(all(g["passes"] for g in R.gates(facts)))
        for k in facts:
            self.assertEqual(sum(not g["passes"] for g in R.gates({**facts, k: False})), 1, k)


class TheRuns(unittest.TestCase):

    def test_twenty_seven_runs_of_a_v1c_round(self):
        got = R.schedule()
        self.assertEqual(len(got), R.N_RUNS)
        by_plan = {}
        for key, _, arm, _ in got:
            by_plan[key] = by_plan.get(key, 0) + 1
            self.assertIn(arm, R.V1C_ROUND)
        self.assertEqual(by_plan, {"placement": 3, "whole": 6, "impasse": 6, "reported": 6,
                                   "missing": 6})


class TheRecord(unittest.TestCase):

    def test_post_run(self):
        self.assertTrue(R.PROVENANCE.startswith("POST-RUN"))
        self.assertEqual(R.record_path(), R.plan.OUT / "rounds.json")

    def test_refuses_unsigned_before_reading(self):
        with mock.patch.object(R.plan, "gate_signature", return_value=UNSIGNED), \
                mock.patch.object(R, "read_runs", side_effect=AssertionError("read")), \
                mock.patch.object(R, "load", side_effect=AssertionError("read")):
            with self.assertRaises(SystemExit):
                R.main([])
            with self.assertRaises(SystemExit):
                R.main(["--dry-run"])


if __name__ == "__main__":
    unittest.main()
