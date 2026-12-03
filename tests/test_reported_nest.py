"""
`reported/nest.py` — the POST-RUN reading of why the loop's first call nests in
a crossing rule. No figure of the reading.

What is pinned:
- a rule against a part: holding every point of it, cutting it, or missing it;
- the rows read: right queue and a valid rule, at a rule that crosses the
  governing region;
- a population's tally: how many, whole, nesting, whole nests and exactly cut,
  the share whose rule holds the part, and each stratum the same way;
- a population's whole share weighed by another's mix, and no value where a
  stratum it weighs is empty;
- the pools: a row whose pool holds no right-queue draw left out of both its own
  share and the mean, each other row weighed alike;
- the tickets the loop and the asks both read, and the loop's first calls that
  sent an ask's bytes;
- `PLAN_DECIDED.md`'s names for a relation and this reading's, both ways;
- N1 to N5 at their edges, and clauses without value failing;
- the gates' parts on rows built by hand, each failing on its own, and every
  fact owned by one gate;
- that the record is POST-RUN, and that the writer refuses unsigned before it
  reads or writes;
- added after the first run: a loop's own draw left out of its prompt's pool,
  the same prompts' other draws counted, whole and nesting in the rule the
  prompt names, the notice's other draws at a ticket beside the first calls'
  own share, and how much of the part a rule covers, in bands at their edges.
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from unittest import mock

from reported import nest as N
from reported import plan

F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}


def row(arm="v1r", ticket=1, cls="whole", rel=N.CROSSING, part=N.HOLDS_PART,
        to_rule=N.INSIDE, cut=True, held=False, queue="Q", rule="R1", digest="x", **over):
    r = {"arm": arm, "rep": 1, "ticket": ticket, "class": cls,
         "right_queue": cls not in N.LEFT_OUT,
         "rule_vs_region": rel, "rule_vs_part": part, "draft_vs_rule": to_rule,
         "cut_by_the_rule": cut, "held": held, "queue": queue, "governing": "H01",
         "rule": rule, "rule_queue": "P", "digest": digest, "in_the_part": True,
         "whole_nest_where_cut": False}
    r.update(over)
    return r


class TestThePart(unittest.TestCase):

    def test_holds_cuts_misses(self):
        part = 0b0110
        self.assertEqual(N.against_the_part(0b1111, part), N.HOLDS_PART)
        self.assertEqual(N.against_the_part(0b0110, part), N.HOLDS_PART)
        self.assertEqual(N.against_the_part(0b0011, part), N.CUTS_PART)
        self.assertEqual(N.against_the_part(0b1001, part), N.MISSES_PART)

    def test_the_parts_are_the_listed_rules_less_the_earlier(self):
        with mock.patch.object(N.R, "_world",
                               return_value=(None, None, {"H01": 0b0011, "H02": 0b0110},
                                             None, None)):
            N.parts.cache_clear()
            try:
                self.assertEqual(N.parts(), {"H01": 0b0011, "H02": 0b0100})
            finally:
                N.parts.cache_clear()


class TestTheRowsRead(unittest.TestCase):

    def test_crossing_and_right_queue_alone(self):
        rows = [row(), row(rel=N.R.HOLDING), row(rel=N.INSIDE), row(cls="wrong_queue"),
                row(cls="no_rule"), row(cls="cut_by_one")]
        got = N.crossing(rows)
        self.assertEqual([r["class"] for r in got], ["whole", "cut_by_one"])


class TestTally(unittest.TestCase):

    def rows(self):
        return [row(cls="whole", part=N.HOLDS_PART, to_rule=N.INSIDE, cut=True),
                row(cls="other", part=N.HOLDS_PART, to_rule=N.CROSSING, cut=False),
                row(cls="cut_by_one", part=N.CUTS_PART, to_rule=N.INSIDE, cut=True),
                row(cls="whole", part=N.CUTS_PART, to_rule=N.CROSSING, cut=False),
                row(cls="other", part=N.CUTS_PART, to_rule=N.R.EQUAL, cut=False)]

    def test_counts_and_strata(self):
        got = N.tally(self.rows())
        self.assertEqual((got["n"], got["whole"], got["nests"], got["whole_nests"],
                          got["exactly_cut"]), (5, 2, 2, 1, 2))
        self.assertEqual((got["share_whole"], got["share_nests"]), (F(2, 5), F(2, 5)))
        self.assertEqual((got["holds_the_part"], got["share_holds"]), (2, F(2, 5)))
        h, c = got["by_part"][N.HOLDS_PART], got["by_part"][N.CUTS_PART]
        self.assertEqual((h["n"], h["whole"], h["nests"], h["whole_nests"]), (2, 1, 1, 1))
        self.assertEqual((c["n"], c["whole"], c["nests"], c["whole_nests"]), (3, 1, 1, 0))
        self.assertEqual(c["share_whole"], F(1, 3))
        self.assertEqual(got["by_draft_vs_rule"], {"crossing": 2, "equal": 1, "inside": 2})

    def test_over_nothing(self):
        got = N.tally([])
        self.assertIsNone(got["share_whole"])
        self.assertIsNone(got["share_holds"])
        self.assertIsNone(got["by_part"][N.CUTS_PART]["share_whole"])

    def test_standardised(self):
        within = N.tally(self.rows())                     # 1/2 within holds, 1/3 within cuts
        mix = {"share_holds": F(1, 4)}
        self.assertEqual(N.standardised(within, mix), F(1, 4) * F(1, 2) + F(3, 4) * F(1, 3))
        no_holds = N.tally([row(part=N.CUTS_PART, cls="whole")])
        self.assertEqual(N.standardised(no_holds, {"share_holds": F(0)}), F(1))
        self.assertIsNone(N.standardised(no_holds, {"share_holds": F(1, 2)}))
        self.assertIsNone(N.standardised(within, {"share_holds": None}))

    def test_grouped(self):
        got = N.grouped([row(queue="A"), row(queue="B", cls="other"), row(queue="A")],
                        lambda r: r["queue"])
        self.assertEqual({k: (v["n"], v["whole"]) for k, v in got.items()},
                         {"A": (2, 2), "B": (1, 0)})


class TestThePools(unittest.TestCase):

    def test_a_row_without_a_pool_is_left_out(self):
        shares = {1: F(1, 2), 2: None, 3: F(1, 4)}
        rows = [row(ticket=1, cls="whole"), row(ticket=2, cls="whole"),
                row(ticket=3, cls="other")]
        with mock.patch.object(N, "pool_share", side_effect=lambda p, t: {"share": shares[t]}):
            got = N.at_the_pools(rows, {})
        self.assertEqual((got["rows"], got["with_a_pool"], got["without_a_pool"]), (3, 2, 1))
        self.assertEqual(got["own_share_whole"], F(1, 2))
        self.assertEqual(got["mean_pool_share"], F(3, 8))
        self.assertEqual(got["own_less_pool"], F(1, 8))

    def test_no_pool_no_value(self):
        with mock.patch.object(N, "pool_share", return_value={"share": None}):
            got = N.at_the_pools([row()], {})
        self.assertIsNone(got["own_share_whole"])
        self.assertIsNone(got["mean_pool_share"])
        self.assertIsNone(got["own_less_pool"])


class TestWhereTheyMeet(unittest.TestCase):

    def test_shared_tickets(self):
        pop = {N.V1R: [row(ticket=5, rule="R9", part=N.CUTS_PART, cls="cut_by_one"),
                       row(ticket=6)],
               N.D: [row(arm="d", ticket=5, rule="R2"), row(arm="d", ticket=5, rule="R2",
                                                            cls="other", to_rule=N.CROSSING),
                     row(arm="d", ticket=7)]}
        got = N.shared_tickets(pop)
        self.assertEqual([g["ticket"] for g in got], [5])
        self.assertEqual(got[0][N.V1R]["rules"], [("R9", "P", N.CUTS_PART)])
        self.assertEqual((got[0][N.D]["n"], got[0][N.D]["whole"], got[0][N.D]["nests"]),
                         (2, 1, 1))

    def test_same_bytes(self):
        pop = {N.V1R: [row(ticket=5, digest="a"), row(ticket=6, digest="b", cls="other")]}
        asks = [row(arm="d", digest="b"), row(arm="v", digest="a")]
        got = N.same_bytes(pop, asks)
        self.assertEqual((got["first_calls"], got["tickets"], got["whole"]), (1, [6], 0))


class TestNames(unittest.TestCase):

    def test_both_ways(self):
        for k, v in N.TO_REPORTED.items():
            self.assertEqual(N.TO_DECIDED[v], k)
        self.assertEqual(N.TO_REPORTED["crosses"], N.CROSSING)
        self.assertEqual(N.TO_REPORTED["inside"], N.INSIDE)


def tallies(n1=(5, 10, 5, 10), n2=(2, 10, 3, 10), n3=(1, 4, 1, 4)):
    """Tallies whose N1 to N3 statistics are set by counts: nests, n; holds, n;
    whole where the rule cuts the part, n."""
    def one(nests, n, holds, whole_c, n_c):
        return {"n": n, "nests": nests, "share_nests": F(nests, n) if n else None,
                "holds_the_part": holds, "share_holds": F(holds, n) if n else None,
                "by_part": {N.CUTS_PART: {"n": n_c, "whole": whole_c,
                                          "share_whole": F(whole_c, n_c) if n_c else None}}}
    return {N.V1R: one(n1[0], n1[1], n2[0], n3[0], n3[1]),
            N.D: one(n1[2], n1[3], n2[2], n3[2], n3[3])}


def pools(n4=F(0), mean_r=F(1, 2), mean_c=F(1, 2)):
    return {N.V1R: {"own_less_pool": n4, "mean_pool_share": mean_r},
            N.V1C: {"own_less_pool": None, "mean_pool_share": mean_c}}


class TestExpectation(unittest.TestCase):

    def clauses(self, t, p):
        return {c["clause"]: c["holds"] for c in N.expectation(t, p)}

    def test_at_their_edges(self):
        # N1 +1/10, N2 -1/10, N3 -1/10, N4 just below 1/10, N5 +1/10.
        t = tallies(n1=(6, 10, 5, 10), n2=(2, 10, 3, 10), n3=(0, 10, 1, 10))
        p = pools(F(1, 10) - F(1, 1000), F(6, 10), F(1, 2))
        self.assertEqual(self.clauses(t, p),
                         {"N1": True, "N2": True, "N3": True, "N4": True, "N5": True})
        # each one step past its line
        t = tallies(n1=(61, 100, 50, 100), n2=(21, 100, 30, 100), n3=(0, 100, 11, 100))
        p = pools(F(1, 10), F(61, 100), F(1, 2))
        self.assertEqual(self.clauses(t, p),
                         {"N1": False, "N2": False, "N3": False, "N4": False, "N5": False})
        # and the other side of the two-sided lines
        t = tallies(n1=(39, 100, 50, 100), n3=(21, 100, 10, 100))
        p = pools(F(0), F(39, 100), F(1, 2))
        got = self.clauses(t, p)
        self.assertFalse(got["N1"] or got["N3"] or got["N5"])

    def test_no_value_fails(self):
        t = tallies(n1=(0, 0, 5, 10), n2=(0, 0, 3, 10), n3=(0, 0, 1, 4))
        p = {N.V1R: {"own_less_pool": None, "mean_pool_share": None},
             N.V1C: {"own_less_pool": None, "mean_pool_share": F(1, 2)}}
        self.assertEqual(self.clauses(t, p),
                         {"N1": False, "N2": False, "N3": False, "N4": False, "N5": False})


class TestGates(unittest.TestCase):

    def stage_c(self, **over):
        d = {"idx": 3, "cause": plan.ERROR, "class": "whole", "governing": "H01",
             "decided_rule": "R1", "rule_vs_region": N.CROSSING, "draft_vs_rule": N.INSIDE,
             "cut_by_the_rule": True}
        d.update(over)
        return {"v1r_r1": {"first_drafts": [d, {"idx": 4, "cause": "IMPASSE"}],
                           "whole_X_counts": [1, 1]}}

    def loop(self, **over):
        return {"v1r_r1": [row(ticket=3, **over)]}

    def test_the_first_calls(self):
        self.assertTrue(N.firsts_ok(self.loop(), self.stage_c()))
        self.assertFalse(N.firsts_ok(self.loop(cls="other"), self.stage_c()))
        self.assertFalse(N.firsts_ok(self.loop(rule="R2"), self.stage_c()))
        self.assertFalse(N.firsts_ok(self.loop(), self.stage_c(draft_vs_rule=N.CROSSING)))
        sc = self.stage_c()
        sc["v1r_r1"]["whole_X_counts"] = [0, 1]
        self.assertFalse(N.firsts_ok(self.loop(), sc))
        self.assertFalse(N.firsts_ok({"v1r_r1": [row(ticket=3), row(ticket=9)]},
                                     self.stage_c()))
        self.assertFalse(N.firsts_ok({}, self.stage_c()))
        self.assertFalse(N.firsts_ok({"v1r_r1": []}, self.stage_c()))

    def test_the_parts(self):
        loop = {"v1r_r1": [row()]}
        asks = [row(arm="d")]
        with mock.patch.object(N.PC, "partitions", return_value=True), \
                mock.patch.object(N, "parts", return_value={}):
            self.assertTrue(N.parts_ok(loop, asks))
            self.assertFalse(N.parts_ok({"v1r_r1": [row(in_the_part=False)]}, asks))
            self.assertFalse(N.parts_ok({"v1r_r1": [row(part=N.MISSES_PART)]}, asks))
            self.assertFalse(N.parts_ok(loop, [row(arm="d", whole_nest_where_cut=True)]))
            self.assertFalse(N.parts_ok({}, []))
        with mock.patch.object(N.PC, "partitions", return_value=False), \
                mock.patch.object(N, "parts", return_value={}):
            self.assertFalse(N.parts_ok(loop, asks))

    def test_each_gate_its_facts(self):
        keys = ("firsts", "answers", "notices", "decided_d", "v_bytes", "ask_digests",
                "request", "served", "once", "parts")
        facts = {k: True for k in keys}
        self.assertTrue(all(g["passes"] for g in N.gates(facts)))
        owner = {"firsts": 1, "answers": 2, "notices": 3, "decided_d": 3, "v_bytes": 3,
                 "ask_digests": 3, "request": 4, "served": 4, "once": 4, "parts": 5}
        self.assertEqual(set(owner), set(keys))
        for k, n in owner.items():
            with self.subTest(fact=k):
                got = N.gates({**facts, k: False})
                self.assertEqual([g["gate"] for g in got if not g["passes"]], [n])

    def test_the_answers_refuse_nothing(self):
        self.assertFalse(N.answers_ok([], {"tickets": {"1": {}}}, {}))
        self.assertFalse(N.answers_ok([row(arm="d")], {"tickets": {}}, {}))


class TestTheRecord(unittest.TestCase):

    def test_post_run(self):
        self.assertTrue(N.PROVENANCE.startswith("POST-RUN"))
        self.assertEqual(N.record_path(), plan.OUT / "nest.json")

    def test_private_keys_dropped_from_a_row(self):
        self.assertEqual(N.row_out({"a": 1, "_m": 2}), {"a": 1})

    def test_refuses_unsigned_before_reading(self):
        with mock.patch.object(N.plan, "gate_signature", return_value=UNSIGNED), \
                mock.patch.object(N, "loop_runs", side_effect=AssertionError("read")), \
                mock.patch.object(N, "load", side_effect=AssertionError("read")):
            with self.assertRaises(SystemExit):
                N.main([])
            with self.assertRaises(SystemExit):
                N.main(["--dry-run"])


class TestAddedAfterTheFirstRun(unittest.TestCase):
    """The part added after the first run: the same prompts, the notice at the
    ticket, and how much of the part the rule covers."""

    def test_bands_at_their_edges(self):
        self.assertEqual(N.band_of(F(0)), "below 1/4")
        self.assertEqual(N.band_of(F(1, 4) - F(1, 1000)), "below 1/4")
        self.assertEqual(N.band_of(F(1, 4)), "1/4 to 1/2")
        self.assertEqual(N.band_of(F(1, 2)), "1/2 to 3/4")
        self.assertEqual(N.band_of(F(3, 4)), "3/4 or more")
        self.assertEqual(N.band_of(F(1)), "3/4 or more")

    def test_the_own_draw_left_out(self):
        r = row(ticket=7, rep=2)
        pool = [{"record": "reported/v1r_r2", "ticket": 7},
                {"record": "reported/v1r_r1", "ticket": 7},
                {"record": "decided/pass1", "ticket": 7}]
        self.assertEqual([x["record"] for x in N.others_than(pool, r)],
                         ["reported/v1r_r1", "decided/pass1"])

    def test_same_prompts(self):
        r = row(ticket=7, rep=1, digest="n7", rule="R1", cls="cut_by_one")
        pool = [{"record": "reported/v1r_r1", "ticket": 7, "k": "own"},
                {"record": "decided/pass1", "ticket": 7, "k": "whole"},
                {"record": "decided/pass2", "ticket": 7, "k": "nest"},
                {"record": "decided/oncall", "ticket": 7, "k": "wrong"}]
        shapes = {"whole": {"kind": "whole", "ext": 0b1110},
                  "nest": {"kind": "not_whole", "ext": 0b0010},
                  "wrong": {"kind": None, "ext": 0b0010}}
        rules = {"v1r_r1": {"R1": 0b0011}}
        with mock.patch.object(N.G, "shape", side_effect=lambda x: shapes[x["k"]]):
            got = N.same_prompts({N.V1R: [r, row(ticket=8, digest="n8")]},
                                 {"n7": pool}, rules)
        self.assertEqual((got["first_calls"], got["whole"], got["nests"]), (1, 0, 1))
        self.assertEqual((got["others"], got["others_right_queue"], got["others_whole"],
                          got["others_nest"]), (3, 2, 1, 1))
        self.assertEqual(got["rows"][0]["by_record"],
                         {"decided/oncall": 1, "decided/pass1": 1, "decided/pass2": 1})

    def test_notice_at_the_ticket(self):
        rows = [row(ticket=7, rep=1, cls="whole"), row(ticket=8, rep=1, cls="other"),
                row(ticket=9, rep=1, cls="whole")]
        at = {7: [{"record": "reported/v1r_r1", "ticket": 7}, {"record": "x", "ticket": 7}],
              8: [{"record": "x", "ticket": 8}], 9: [{"record": "reported/v1r_r1", "ticket": 9}]}
        shares = {7: F(1, 2), 8: F(1, 4)}

        def whole_share(pool):
            if not pool:
                return {"draws": 0, "right_queue": 0, "whole": 0, "share": None}
            return {"draws": len(pool), "right_queue": 1, "whole": 0,
                    "share": shares[pool[0]["ticket"]]}
        with mock.patch.object(N.G, "notice_at_ticket", return_value=at), \
                mock.patch.object(N.G, "whole_share", side_effect=whole_share):
            got = N.notice_at_the_ticket({N.V1R: rows}, [])
        self.assertEqual((got["first_calls"], got["with_other_draws"]), (3, 2))
        self.assertEqual(got["own_share_whole"], F(1, 2))
        self.assertEqual(got["mean_share"], F(3, 8))
        self.assertEqual(got["own_less_mean"], F(1, 8))

    def test_the_cover(self):
        r = row(rep=1, rule="R1")
        with mock.patch.object(N, "parts", return_value={"H01": 0b1111}):
            self.assertEqual(N.cover_of(r, {"v1r_r1": {"R1": 0b0111}}), F(3, 4))
            self.assertEqual(N.cover_of(r, {"v1r_r1": {"R1": 0b10001}}), F(1, 4))

    def test_covers_by_band(self):
        rows = [row(rep=1, rule="A", to_rule=N.INSIDE, cls="cut_by_one"),
                row(rep=1, rule="B", to_rule=N.CROSSING, cls="whole")]
        rules = {"v1r_r1": {"A": 0b0001, "B": 0b0111}}
        pop = {k: [] for k in N.POPULATIONS}
        pop[N.V1R] = rows
        with mock.patch.object(N, "parts", return_value={"H01": 0b1111}):
            got = N.covers(pop, rules)[N.V1R]
        self.assertEqual(got["mean_cover"], F(1, 2))
        self.assertEqual(got["mean_cover_where_it_nests"], F(1, 4))
        self.assertEqual(got["mean_cover_where_it_does_not"], F(3, 4))
        self.assertEqual(got["by_band"]["1/4 to 1/2"]["n"], 1)
        self.assertEqual(got["by_band"]["3/4 or more"]["whole"], 1)
        self.assertEqual(got["by_band"]["below 1/4"]["n"], 0)


if __name__ == "__main__":
    unittest.main()
