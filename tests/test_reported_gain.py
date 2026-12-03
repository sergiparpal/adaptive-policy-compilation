"""
`reported/gain.py` — the POST-RUN reading of whether the gain in the function is
the notice's or the draws'. No figure of the reading.

What is pinned:
- a loop's first call's text: v2b's paragraph under v1b and v1c, and under v1n
  and v1r away from their notices; none under v1d or at v1n's impasses; the
  notice under v1r where `notice_at` names a decision;
- the prompts rebuilt in their order: v1r's first call at a reported error one
  paragraph apart from v1c's, the asks' `v` the loop's bytes, and
  `PLAN_DECIDED.md`'s arm `d` the notice filled with its frozen error;
- a birth classed against the other run in each of its four classes;
- a gap's points by their parting births: holders of the true queue in the
  winning run and takers of other queues in the losing run, a birth drawn alike
  parting nothing, and each class alone, downstream, mixed and among;
- what met a birth of one run alone in the other run, one step up;
- a pool's share whole over its right-queue draws, and a run's mean over its
  first calls with a pool left out when it has no right-queue draw;
- G1 to G5 at their edges, and clauses without value failing;
- the gates' parts on records built by hand, each failing on its own, and the
  gates' refusal of empty sets;
- added after the first run: a birth of the notice split by whether the other
  run drew the same draft, a side recounted with such a birth parting nothing,
  a pool's draws counted against each run's draft and each thing wanted, and
  the conflicts a gap's points stand in, with their edges and an untried pair's
  round;
- the record's private keys dropped, and that it is POST-RUN;
- that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from unittest import mock

from manual import instrument as MI
from reported import gain as G
from reported import plan, protocol

F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}


def esc(idx, kind="IMPASSE", rule_id=None, verdict=None, payload=None, retries=None, rnd=0):
    return {"idx": idx, "kind": kind, "rule_id": rule_id, "verdict": verdict,
            "calls": [{"round": rnd, "payload": payload or {}, "retries": retries or []}]}


def a_run(escs, digests, drafts, born=None, notice=None, rows=None):
    return {"escalations": {e["idx"]: e for e in escs}, "digests": digests, "drafts": drafts,
            "born": born or {}, "notice": notice or {}, "rows": rows or {}}


class TestTheText(unittest.TestCase):

    def test_each_protocol(self):
        e = {"idx": 7}
        self.assertEqual(G.loop_text({"protocol": "v1c"}, e), G.V)
        self.assertEqual(G.loop_text({"protocol": "v1b"}, e), G.V)
        self.assertIsNone(G.loop_text({"protocol": "v1d"}, e))
        self.assertIsNone(G.loop_text({"protocol": "v1n", "notice_at": [7]}, e))
        self.assertEqual(G.loop_text({"protocol": "v1n", "notice_at": [3]}, e), G.V)
        named = {"protocol": "v1r", "notice_at": [{"idx": 7, "queue": "Q", "rule_id": "R1",
                                                   "rule": "r"}]}
        self.assertEqual(G.loop_text(named, e), G.N)
        self.assertEqual(G.loop_text(named, {"idx": 8}), G.V)

    def test_named_at_reads_decisions_alone(self):
        rec = {"notice_at": [3, {"idx": 5, "queue": "Q", "rule_id": "R1", "rule": "r"}]}
        self.assertEqual(list(G.named_at(rec)), [5])


class TestThePrompts(unittest.TestCase):

    def decision(self):
        return protocol.Decision("T2_TECHNICAL", "R0007", (("severity", "eq", 1),))

    def test_the_notice_one_paragraph_from_v(self):
        t = 44
        d = self.decision()
        self.assertTrue(protocol.apart_by_the_notice(G.v_messages(t), G.n_messages(t, d), d))
        self.assertNotEqual(G.digest(G.n_messages(t, d)), G.v_digest(t))
        self.assertEqual(G.digest(G.v_messages(t)), G.v_digest(t))

    def test_the_decision_read_off_the_rules(self):
        rec = {"rules": [{"rule_id": "R0007", "action": "T2_TECHNICAL",
                          "conditions": [{"attr": "severity", "op": "eq", "value": 1}]}]}
        got = G.decision_of(rec, {"queue": "T2_TECHNICAL", "rule_id": "R0007"})
        self.assertEqual(got, self.decision())

    def test_the_asks_send_the_loops_bytes(self):
        from decided import errors as d_errors
        t = sorted(d_errors.ERRORS)[0]
        self.assertEqual(G.ask_digest("decided", G.V, t), G.v_digest(t))
        _, _, rid, queue, conditions = d_errors.ERRORS[t]
        d = protocol.Decision(queue, rid, tuple(tuple(c) for c in conditions))
        self.assertEqual(G.ask_digest("decided", "d", t), G.digest(G.n_messages(t, d)))


class TestBirthClasses(unittest.TestCase):

    def test_four_classes(self):
        mine = a_run([esc(1), esc(2), esc(3), esc(4, "ERROR")],
                     {1: "a", 2: "b", 3: "c", 4: "n"},
                     {1: ("Q", 1), 2: ("Q", 2), 3: ("Q", 3), 4: ("Q", 4)})
        other = a_run([esc(1), esc(2), esc(4, "ERROR")], {1: "a", 2: "b", 4: "v"},
                      {1: ("Q", 1), 2: ("Q", 5), 4: ("Q", 4)})
        self.assertEqual(G.birth_class(1, mine, other), G.ALIKE)
        self.assertEqual(G.birth_class(2, mine, other), G.DRAWN)
        self.assertEqual(G.birth_class(3, mine, other), G.ALONE)
        self.assertEqual(G.birth_class(4, mine, other), G.NOTICE)

    def test_another_queue_is_drawn(self):
        mine = a_run([esc(1)], {1: "a"}, {1: ("Q", 1)})
        other = a_run([esc(1)], {1: "a"}, {1: ("P", 1)})
        self.assertEqual(G.birth_class(1, mine, other), G.DRAWN)


class TestTheGap(unittest.TestCase):

    TRUTH = {"Q": 0b1111, "P": 0b110000}

    def runs(self):
        win = {"und": {"h1": 0b0011, "h2": 0b0110, "x": 0b110000},
               "action": {"h1": "Q", "h2": "Q", "x": "Q"}, "born": {"h1": 1, "h2": 2, "x": 3}}
        lose = {"und": {"t1": 0b0001, "t2": 0b1100, "y": 0b0010},
                "action": {"t1": "P", "t2": "P", "y": "Q"}, "born": {"t1": 4, "t2": 5, "y": 6}}
        return win, lose

    def test_holders_and_takers(self):
        win, lose = self.runs()
        with mock.patch.object(G.MI, "space_truth", return_value=self.TRUTH):
            got = G.parting(win, lose, 0b1111, {"h1": G.NOTICE, "h2": G.ALIKE, "x": G.DRAWN},
                            {"t1": G.ALONE, "t2": G.DRAWN, "y": G.NOTICE})
        sides = {r["rule_id"]: (r["side"], r["_m"]) for r in got["rules"]}
        # x stands on points of another true queue, and y of the point's own.
        self.assertEqual(sides, {"h1": (G.HOLDER, 0b0011), "h2": (G.HOLDER, 0b0110),
                                 "t1": (G.TAKER, 0b0001), "t2": (G.TAKER, 0b1100)})
        pts = got["points"]
        self.assertEqual(pts[G.P_NOTICE], 0b0010)          # h1 alone: h2 is drawn alike
        self.assertEqual(pts[G.P_DRAWN], 0b1100)           # t2
        self.assertEqual(pts[G.MIXED], 0b0001)             # h1 and t1
        self.assertEqual(pts[G.P_PATH], 0)
        self.assertEqual(pts["notice_among"], 0b0011)
        self.assertEqual(pts["alone_among"], 0b0001)

    def test_point_classes(self):
        by = {G.NOTICE: 0b00011, G.DRAWN: 0b00110, G.ALONE: 0b01000, G.ALIKE: 0b10000}
        got = G.point_classes(0b11111, by)
        self.assertEqual(got[G.P_NOTICE], 0b00001)
        self.assertEqual(got[G.P_DRAWN], 0b00100)
        self.assertEqual(got[G.P_PATH], 0b01000)
        self.assertEqual(got[G.DOWNSTREAM], 0b10000)
        self.assertEqual(got[G.MIXED], 0b00010)
        union = 0
        for k in G.POINT_CLASSES:
            self.assertFalse(union & got[k])
            union |= got[k]
        self.assertEqual(union, 0b11111)
        self.assertEqual(G.mixes(0b11111, by), {"notice+drawn": 1, "notice+alone": 0,
                                                "drawn+alone": 0, "all three": 0})


class TestStepUp(unittest.TestCase):

    def test_what_met_the_ticket(self):
        mine = a_run([esc(9, "ERROR")], {9: "a"}, {9: ("Q", 1)})
        other = a_run([esc(2, "ERROR")], {2: "n"}, {2: ("Q", 2)}, born={"R2": 2},
                      notice={2: {}}, rows={9: {"outcome": "ACTION", "predicted": "Q",
                                                "correct": True, "winner_id": "R2"}})
        got = G.step_up({"rule_id": "R9", "side": G.HOLDER, "born_at": 9}, mine, other,
                        {"R2": G.NOTICE})
        self.assertEqual((got["other_decided_by"], got["decider_born_at"], got["decider_class"],
                          got["decider_birth_cause"], got["decider_birth_carried_the_notice"]),
                         ("R2", 2, G.NOTICE, "ERROR", True))


class TestShares(unittest.TestCase):

    def test_whole_share_and_mean(self):
        kinds = iter(["whole", "not_whole", None, "whole"])
        with mock.patch.object(G, "shape", side_effect=lambda x: {"kind": next(kinds)}):
            got = G.whole_share([{}, {}, {}, {}])
        self.assertEqual((got["right_queue"], got["whole"], got["share"]), (3, 2, F(2, 3)))
        calls = [{"pool": {"share": F(1, 2)}}, {"pool": {"share": None}},
                 {"pool": {"share": F(1)}}]
        self.assertEqual(G.mean_share(calls), F(3, 4))
        self.assertIsNone(G.mean_share([{"pool": {"share": None}}]))


def pairs_with(g1, g2, g3a, g3b, masks):
    """Pairs whose gain holds the given masks of points among."""
    def side(points, among_notice, among_alone):
        return {"points": points.bit_count(),
                "by_class": {"alone_among": among_alone.bit_count()},
                "_points": {"notice_among": among_notice}}
    return {2: {"_gain": g1[0], "gain": side(g1[0], g1[1], g3a)},
            3: {"_gain": g2[0], "gain": side(g2[0], g2[1], g3b)}}


class TestExpectation(unittest.TestCase):

    MASKS = {"H04": 0b0000_1111, "H01": 0b1111_0000}

    def parts(self, d4, d1):
        def row(diff):
            return {"v1c": {"mean_share_whole": None if diff is None else F(0)},
                    "v1r": {"mean_share_whole": diff}, "v1r_less_v1c": diff}
        return {2: {"by_name": {"H04": row(d4)}}, 3: {"by_name": {"H01": row(d1)}}}

    def clauses(self, pairs, parts):
        return {c["clause"]: c["holds"] for c in G.expectation(pairs, self.MASKS, parts)}

    def test_at_their_edges(self):
        pairs = pairs_with((0b0000_1111, 0b0000_0011), (0b1111_0000, 0b0001_0000),
                           0b0000_0011, 0b0011_0000, self.MASKS)
        got = self.clauses(pairs, self.parts(F(1, 10), F(1, 10) - F(1, 1000)))
        self.assertEqual(got, {"G1": True, "G2": True, "G3": True, "G4": True, "G5": True})
        pairs = pairs_with((0b0000_1111, 0b0000_0001), (0b1111_0000, 0b0011_0000),
                           0b0000_0001, 0b0011_0000, self.MASKS)
        got = self.clauses(pairs, self.parts(F(1, 10) - F(1, 1000), F(1, 10)))
        self.assertEqual(got, {"G1": False, "G2": False, "G3": False, "G4": False, "G5": False})

    def test_no_value_fails(self):
        pairs = pairs_with((0, 0), (0, 0), 0, 0, self.MASKS)
        got = self.clauses(pairs, self.parts(None, None))
        self.assertEqual(got, {"G1": False, "G2": False, "G3": False, "G4": False, "G5": False})
        got = self.clauses(pairs, {2: {"by_name": {}}, 3: {"by_name": {}}})
        self.assertFalse(got["G4"] or got["G5"])


class TestGates(unittest.TestCase):

    def v1r(self, **over):
        rec = {"protocol": "v1r", "notice_at": [{"idx": 3, "queue": "Q", "rule_id": "R1",
                                                 "rule": "R1: x"}],
               "rules": [{"rule_id": "R1", "action": "Q",
                          "conditions": [{"attr": "severity", "op": "eq", "value": 1}]}]}
        rec.update(over)
        run = {"record": rec, "escalations": {3: esc(3, "ERROR"), 4: esc(4)},
               "notice": G.named_at(rec),
               "rows": {3: {"engine_action": "Q", "engine_rule": "R1"}}}
        return run

    def test_the_notice_where_the_records_say(self):
        with mock.patch.object(G.RG, "rendered", return_value="R1: x"):
            self.assertTrue(G.notices_ok({"v1r_r1": self.v1r()}))
            bad = self.v1r()
            bad["rows"][3]["engine_action"] = "P"
            self.assertFalse(G.notices_ok({"v1r_r1": bad}))
            missing = self.v1r(notice_at=[])
            missing["notice"] = {}
            self.assertFalse(G.notices_ok({"v1r_r1": missing, "v1r_r2": self.v1r()}))
            c = {"record": {"protocol": "v1c", "notice_at": [3]}, "escalations": {},
                 "notice": {}, "rows": {}}
            self.assertFalse(G.notices_ok({"v1r_r1": self.v1r(), "v1c_r1": c}))
        with mock.patch.object(G.RG, "rendered", return_value="R1: y"):
            self.assertFalse(G.notices_ok({"v1r_r1": self.v1r()}))

    def test_asked_once(self):
        self.assertTrue(G.once_ok({"r": {"escalations": {1: esc(1)}}}))
        self.assertFalse(G.once_ok({"r": {"escalations": {1: esc(1, retries=["parse"])}}}))
        self.assertFalse(G.once_ok({"r": {"escalations": {1: esc(1, rnd=1)}}}))

    def test_the_bases(self):
        rules = [{"rule_id": "R1", "action": "Q",
                  "conditions": [{"attr": "severity", "op": "eq", "value": 1}]}]
        payload = {"action": "Q", "conditions": rules[0]["conditions"]}
        run = {"record": {"rules": rules}, "born": {"R1": 1}, "right": 0b11,
               "escalations": {1: esc(1, rule_id="R1", verdict=G.L.BORN, payload=payload)}}
        good = {"r": {"space": {"fraction": str(F(2, G.TOTAL))}}}
        self.assertTrue(G.bases_ok({"r": run}, good))
        self.assertFalse(G.bases_ok({"r": run}, {"r": {"space": {"fraction": "1/2"}}}))
        other = dict(run, escalations={1: esc(1, rule_id="R1", verdict=G.L.BORN,
                                               payload={"action": "P",
                                                        "conditions": payload["conditions"]})})
        self.assertFalse(G.bases_ok({"r": other}, good))
        self.assertFalse(G.bases_ok({}, good))

    def test_the_gates_refuse_empty_sets(self):
        self.assertFalse(G.notices_ok({}))
        self.assertFalse(G.v_bytes_ok([]))
        self.assertFalse(G.ask_digests_ok({}))
        self.assertFalse(G.served_ok({}, {}, {"asks": []}))
        self.assertFalse(G.gap_ok({}, {}, {}))

    def test_each_gate_its_facts(self):
        facts = {k: True for k in ("bases", "gap", "notices", "v_bytes", "ask_digests",
                                   "bridge_bytes", "decided_d", "request", "served", "once",
                                   "classes")}
        self.assertTrue(all(g["passes"] for g in G.gates(facts)))
        owner = {"bases": 1, "gap": 2, "notices": 3, "v_bytes": 3, "ask_digests": 3,
                 "bridge_bytes": 3, "decided_d": 3, "request": 4, "served": 4, "once": 4,
                 "classes": 5}
        for k, n in owner.items():
            with self.subTest(fact=k):
                got = G.gates({**facts, k: False})
                self.assertEqual([g["gate"] for g in got if not g["passes"]], [n])


class TestTheRecord(unittest.TestCase):

    def test_private_keys_dropped(self):
        self.assertEqual(G.private({"a": 1, "_m": 2, "b": [{"_c": 3, "d": 4}]}),
                         {"a": 1, "b": [{"d": 4}]})

    def test_post_run(self):
        self.assertTrue(G.PROVENANCE.startswith("POST-RUN"))
        self.assertEqual(G.record_path(), plan.OUT / "gain.json")

    def test_refuses_unsigned_before_reading(self):
        with mock.patch.object(G.plan, "gate_signature", return_value=UNSIGNED), \
                mock.patch.object(G, "read_runs", side_effect=AssertionError("read")), \
                mock.patch.object(G, "load", side_effect=AssertionError("read")):
            with self.assertRaises(SystemExit):
                G.main([])
            with self.assertRaises(SystemExit):
                G.main(["--dry-run"])


class TestTheSpace(unittest.TestCase):

    def test_the_true_queues_partition_it(self):
        union, total = 0, 0
        for m in MI.space_truth().values():
            self.assertFalse(union & m)
            union |= m
            total += m.bit_count()
        self.assertEqual(total, G.TOTAL)


class TestAddedAfterTheFirstRun(unittest.TestCase):
    """The part added after the first run: the notice split, the two prompts,
    and the conflicts."""

    def runs(self):
        mine = a_run([esc(1, "ERROR"), esc(2, "ERROR"), esc(3)], {1: "n1", 2: "n2", 3: "a"},
                     {1: ("Q", 1), 2: ("Q", 2), 3: ("Q", 3)}, born={"A": 1, "B": 2, "C": 3})
        other = a_run([esc(1, "ERROR"), esc(2, "ERROR"), esc(3)], {1: "v1", 2: "v2", 3: "a"},
                      {1: ("Q", 1), 2: ("Q", 9), 3: ("Q", 3)})
        return mine, other

    def test_the_notice_split(self):
        mine, other = self.runs()
        self.assertEqual(G.split_of("A", G.NOTICE, mine, other), G.NOTICE_ALIKE)
        self.assertEqual(G.split_of("B", G.NOTICE, mine, other), G.NOTICE_OTHER)
        self.assertEqual(G.split_of("C", G.ALIKE, mine, other), G.ALIKE)

    def test_resplit_parts_nothing_where_the_notice_drew_alike(self):
        win, lose = self.runs()
        side = {"_rules": [{"side": G.HOLDER, "rule_id": "A", "class": G.NOTICE, "_m": 0b0011},
                           {"side": G.HOLDER, "rule_id": "B", "class": G.NOTICE, "_m": 0b0100},
                           {"side": G.HOLDER, "rule_id": "C", "class": G.ALIKE, "_m": 0b1000}]}
        got = G.resplit(side, 0b1111, win, lose, {"H": 0b1111})
        self.assertEqual(got["by_class"][G.P_NOTICE], 1)
        self.assertEqual(got["by_class"][G.DOWNSTREAM], 3)
        self.assertEqual(got["parting_births"][G.NOTICE_ALIKE], 1)
        self.assertEqual(got["parting_births"][G.NOTICE_OTHER], 1)

    def test_pool_counts(self):
        shapes = iter([{"action": "Q", "ext": 0b111, "kind": "whole"},
                       {"action": "Q", "ext": 0b001, "kind": "not_whole"},
                       {"action": "P", "ext": 0b111, "kind": None}])
        with mock.patch.object(G, "shape", side_effect=lambda x: next(shapes)):
            got = G.pool_counts([{}, {}, {}], ("Q", 0b001), ("Q", 0b111),
                                {"w": ("Q", 0b011), "p": ("P", 0b100)})
        self.assertEqual((got["draws"], got["right_queue"], got["whole"]), (3, 2, 1))
        self.assertEqual((got["drew_v1c_s_draft"], got["drew_v1r_s_draft"]), (1, 1))
        self.assertEqual(got["holding"], {"w": 1, "p": 1})

    def test_conflicts_name_their_edges_and_untried_pairs(self):
        run = {"engine": None, "und": {"q1": 0b11, "x1": 0b01, "x2": 0b10},
               "action": {"q1": "Q", "x1": "P", "x2": "P"},
               "born": {"q1": 5, "x1": 2, "x2": 3},
               "record": {"edge_log": [["q1", "x1", "ciclo"]]}}
        with mock.patch.object(G.L, "ways", return_value={"conflict": 0b11}), \
                mock.patch.object(G.IL, "why_untried", return_value={"later": "q1"}):
            got = G.conflicts_on(run, 0b11, 0b11, "Q")
        self.assertEqual([(p["other_rule"], p["points"]) for p in got], [("x1", 1), ("x2", 1)])
        self.assertEqual(got[0]["edges"], [{"winner": "q1", "loser": "x1", "verdict": "ciclo"}])
        self.assertNotIn("untried", got[0])
        self.assertEqual(got[1]["untried"], {"later": "q1"})
        with mock.patch.object(G.L, "ways", return_value={"conflict": 0}):
            self.assertEqual(G.conflicts_on(run, 0b11, 0b11, "Q"), [])


if __name__ == "__main__":
    unittest.main()
