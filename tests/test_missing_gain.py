"""
`missing/gain.py` — the POST-RUN reading of whether the gain in the function is
the rule over the space's or the draws'. No figure of the reading.

What is pinned:
- a loop's first call's text: v2b's paragraph under v1b and v1c, and under v1n,
  v1m and v1r away from their notices; the impasse notice at v1n's impasses and
  the notice and the sentence at v1m's; none under v1d or at v1r's notices;
- the prompts rebuilt in their order: `i` v1n's first call at an impasse, `n`
  one sentence from it, `v` the loop's bytes, and the asks' `i` and `n` those
  texts' bytes;
- a draft the DSL refuses classed *no rule*;
- a birth classed against the other run in each of its five classes, and drawn
  alike where the other run's draft holds every point it stands on;
- a birth's roots: the rule over the space, drawn, the sentence, a step to what
  decided its ticket in the other run, a step to what matched it where no
  impasse was met, a round that left the other run's draft unplaced, downstream
  and unresolved;
- the replay of a run's births and edges, with every rule undefeated on a case
  when it arrived;
- a gap's parting births by the way the losing run loses each point, and the
  points among each root, alone, mixed and with none;
- a pool's share whole over its right-queue draws, and a run's mean with an
  empty pool left out;
- P1 to P5 at their edges, and clauses without value failing;
- the gates' parts on records built by hand, each failing on its own, and the
  gates' refusal of empty sets;
- the record's private keys dropped, and that it is POST-RUN;
- that the writer refuses unsigned before it reads or writes;
- the part added after the first run: a round that left the other run's draft
  unplaced leading downstream when rounds are not followed, the rounds a chain
  meets gathered, a round's listed rules, those its answer placed and left
  without a side and those the ticket matches, both rounds at each ticket a
  chain met, and a side recounted with the round downstream.
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from types import SimpleNamespace
from unittest import mock

from impasse import protocol as im_protocol
from manual import instrument as MI
from missing import gain as G
from missing import plan, protocol
from reasoned_loop import protocol as LP

F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}


def esc(idx, kind="IMPASSE", rule_id=None, verdict=None, payload=None, retries=None, rnd=0,
        placed=None):
    calls = [{"round": rnd, "payload": payload or {}, "retries": retries or []}]
    if placed is not None:
        calls.append({"round": 1, "payload": {"action": "Q"}, "unplaced": placed})
    return {"idx": idx, "kind": kind, "rule_id": rule_id, "verdict": verdict, "calls": calls}


def a_run(tag, escs, drafts, texts, born=None, action=None, over=(), at=None, digests=None):
    texts = dict(texts)
    return {"tag": tag, "escalations": {e["idx"]: e for e in escs}, "drafts": drafts,
            "texts": texts, "digests": digests or {i: f"{t}{i}" for i, t in texts.items()},
            "classes": {i: "x" for i in texts}, "born": born or {}, "action": action or {},
            "over_space": set(over), "at": at or {}}


class TestTheText(unittest.TestCase):

    def test_each_protocol(self):
        e = {"idx": 7}
        self.assertEqual(G.loop_text({"protocol": "v1c"}, e), G.V)
        self.assertEqual(G.loop_text({"protocol": "v1b"}, e), G.V)
        self.assertIsNone(G.loop_text({"protocol": "v1d"}, e))
        self.assertEqual(G.loop_text({"protocol": "v1n", "notice_at": [7]}, e), G.I)
        self.assertEqual(G.loop_text({"protocol": "v1n", "notice_at": [3]}, e), G.V)
        self.assertEqual(G.loop_text({"protocol": "v1m", "notice_at": [7]}, e), G.N)
        self.assertEqual(G.loop_text({"protocol": "v1m", "notice_at": [3]}, e), G.V)
        named = {"protocol": "v1r", "notice_at": [{"idx": 7, "queue": "Q", "rule_id": "R1",
                                                   "rule": "r"}]}
        self.assertIsNone(G.loop_text(named, e))
        self.assertEqual(G.loop_text(named, {"idx": 8}), G.V)

    def test_sent_at_reads_cases_alone(self):
        self.assertEqual(G.sent_at({"notice_at": [3, {"idx": 5}]}), {3})
        self.assertEqual(G.sent_at({}), set())


class TestThePrompts(unittest.TestCase):

    def test_i_is_v1n_at_an_impasse(self):
        t = 44
        case = MI.corpus()[t]
        self.assertEqual(G.messages(G.I, t), im_protocol.messages_for(case, impasse=True))
        self.assertEqual(G.messages(G.V, t), LP.messages_for(case))

    def test_n_is_one_sentence_from_i(self):
        t = 1
        self.assertTrue(protocol.apart_by_the_sentence(G.messages(G.I, t), G.messages(G.N, t)))
        self.assertNotEqual(G.text_digest(G.I, t), G.text_digest(G.N, t))

    def test_the_asks_send_the_loops_bytes(self):
        t = 1
        self.assertEqual(G.ask_digest("cause", "i", t), G.text_digest(G.I, t))
        self.assertEqual(G.ask_digest("default", "i", t), G.text_digest(G.I, t))
        self.assertEqual(G.ask_digest("default", "n", t), G.text_digest(G.N, t))
        self.assertEqual(G.ask_digest("halves", "v", t), G.text_digest(G.V, t))

    def test_windows(self):
        self.assertEqual(G.window_of("default"), G.DECEMBER)
        self.assertEqual(G.window_of("missing"), G.DECEMBER)
        self.assertEqual(G.window_of("cause"), G.EARLIER)


class TestTheShape(unittest.TestCase):

    def test_a_draft_the_dsl_refuses_is_no_rule(self):
        p = {"action": "T1_GENERAL",
             "conditions": [{"attr": "severity", "op": "between", "value": [1, 2]}]}
        got = G.shape_of(5, p)
        self.assertEqual((got["class"], got["ext"], got["kind"]), (G.NO_RULE, None, None))

    def test_an_empty_draft_is_no_rule(self):
        got = G.shape_of(5, {"action": "T1_GENERAL", "conditions": []})
        self.assertEqual(got["class"], "no_rule")
        self.assertIsNone(got["ext"])


class TestTheBirthClass(unittest.TestCase):

    def runs(self):
        mine = a_run("m", [esc(i) for i in (1, 2, 3, 4, 5)],
                     {1: ("Q", 1), 2: ("Q", 2), 3: ("Q", 3), 4: ("Q", 4), 5: ("Q", 0b0110)},
                     {1: G.V, 2: G.V, 3: G.N, 4: G.N, 5: G.V},
                     born={"A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "Z": 9},
                     action={"A": "Q", "B": "Q", "C": "Q", "D": "Q", "E": "Q", "Z": "Q"})
        other = a_run("n", [esc(i) for i in (1, 2, 3, 4, 5)],
                      {1: ("Q", 1), 2: ("Q", 9), 3: ("Q", 9), 4: ("Q", 9), 5: ("Q", 0b1110)},
                      {1: G.I, 2: G.V, 3: G.I, 4: G.V, 5: G.V})
        return mine, other

    def test_each_class(self):
        mine, other = self.runs()
        self.assertEqual(G.birth_class(9, mine, other), G.ALONE)
        self.assertEqual(G.birth_class(1, mine, other), G.ALIKE)     # whatever the messages
        self.assertEqual(G.birth_class(2, mine, other), G.DRAWN)
        self.assertEqual(G.birth_class(3, mine, other), G.SENTENCE)
        self.assertEqual(G.birth_class(4, mine, other), G.CAUSE)

    def test_drawn_alike_on_its_points(self):
        mine, other = self.runs()
        self.assertEqual(G.class_on("E", mine, other, 0b0100), G.ALIKE)
        self.assertEqual(G.class_on("E", mine, other, 0b0001), G.DRAWN)
        self.assertEqual(G.class_on("E", mine, other, None), G.DRAWN)
        other["drafts"][5] = ("P", 0b1110)
        self.assertEqual(G.class_on("E", mine, other, 0b0100), G.DRAWN)

    def test_classes_counted(self):
        mine, other = self.runs()
        got = G.classes_of(mine, other)
        self.assertEqual(sum(got.values()), 6)
        self.assertEqual(got[G.ALONE], 1)


class TestTheRoots(unittest.TestCase):
    """Two runs built by hand: m is v1m's, n is v1n's."""

    def setUp(self):
        full = MI.space().full
        self.full = full
        self.m = a_run("m", [esc(1, verdict="nacida", rule_id="S"), esc(2, "ERROR"),
                             esc(3, "ERROR"), esc(4, "ERROR"), esc(6, "ERROR")],
                       {1: ("T1", full), 2: ("Q", 2), 3: ("Q", 3), 4: ("Q", 4), 6: ("Q", 6)},
                       {1: G.N, 2: G.V, 3: G.V, 4: G.V, 6: G.V},
                       born={"S": 1, "Mb": 2, "Ma": 3, "Mc": 4, "Md": 6},
                       action={"S": "T1", "Mb": "Q", "Ma": "Q", "Mc": "Q", "Md": "Q"},
                       over={"S"},
                       at={5: {"outcome": "ACTION", "winner": "S", "undefeated": ["S"]},
                           7: {"outcome": "ACTION", "winner": "Mb", "undefeated": ["Mb"]}})
        self.n = a_run("n", [esc(1, verdict="nacida"), esc(2, "ERROR"),
                             esc(3, "ERROR", verdict="nacida"),
                             esc(4, "ERROR", verdict="sin_situar", placed=["Nx"]),
                             esc(6, "ERROR", verdict="sin_situar"),
                             esc(5), esc(7)],
                       {1: ("T1", 1), 2: ("Q", 98), 3: ("Q", 3), 4: ("Q", 4), 6: ("Q", 6),
                        5: ("P", 5), 7: ("P", 7)},
                       {1: G.I, 2: G.V, 3: G.V, 4: G.V, 6: G.V, 5: G.I, 7: G.I},
                       born={"N1": 1, "N5": 5, "N7": 7, "Nx": 5},
                       action={"N1": "T1", "N5": "P", "N7": "P", "Nx": "P"},
                       at={})
        self.n["born"]["Nx"] = 5
        self.p = mock.patch.object(G, "point_of", return_value=1)
        self.p.start()

    def tearDown(self):
        self.p.stop()

    def roots(self, rid, mine, other, on=None):
        return set(G.roots_of(rid, mine, other, {}, on))

    def test_the_rule_over_the_space(self):
        self.assertEqual(self.roots("S", self.m, self.n), {G.SPACE})

    def test_the_sentence_meets_the_rule_over_the_space(self):
        self.assertEqual(self.roots("N1", self.n, self.m), {G.SPACE})
        self.m["drafts"][1] = ("T1", 1 | 2)
        self.m["over_space"] = set()
        self.n["drafts"][1] = ("T1", 4)
        self.assertEqual(self.roots("N1", self.n, self.m), {G.R_SENTENCE})

    def test_drawn(self):
        self.assertEqual(self.roots("Mb", self.m, self.n), {G.R_DRAWN})

    def test_one_run_alone_steps_to_what_decided_there(self):
        self.assertEqual(self.roots("N5", self.n, self.m), {G.SPACE})
        self.assertEqual(self.roots("N7", self.n, self.m), {G.R_DRAWN})

    def test_another_cause_steps_to_what_matched_where_no_impasse(self):
        self.m["escalations"][5] = esc(5, "ERROR")
        self.m["texts"][5], self.m["digests"][5] = G.V, "v5"
        self.m["drafts"][5] = ("P", 55)
        self.assertEqual(G.birth_class(5, self.n, self.m), G.CAUSE)
        self.assertEqual(self.roots("N5", self.n, self.m), {G.SPACE})

    def test_drawn_alike_born_there_is_downstream(self):
        self.assertEqual(self.roots("Ma", self.m, self.n), {G.DOWNSTREAM})

    def test_drawn_alike_left_unplaced_there_follows_its_round(self):
        # Nx, the rule the round left without a side, was born at case 5, which m
        # met through its rule over the space
        self.assertEqual(self.roots("Mc", self.m, self.n), {G.SPACE})

    def test_a_round_with_no_answer_is_downstream(self):
        self.assertEqual(self.roots("Md", self.m, self.n), {G.DOWNSTREAM})

    def test_nothing_to_follow_is_unresolved(self):
        self.m["at"][5] = {"outcome": "ACTION", "winner": None, "undefeated": []}
        self.assertEqual(self.roots("N5", self.n, self.m), {G.UNRESOLVED})

    def test_a_trace_names_each_step(self):
        got = G.trace("N5", self.n, self.m, {}, None, 3, set())
        self.assertEqual(got["class"], G.ALONE)
        self.assertEqual(got["decided_there_by"][0]["rule_id"], "S")
        self.assertTrue(got["decided_there_by"][0]["the_rule_over_the_space"])
        self.assertEqual(got["roots"], [G.SPACE])
        shallow = G.trace("N5", self.n, self.m, {}, None, 0, set())
        self.assertEqual(shallow["more"], "deeper")

    # the part added after the first run

    def test_the_round_downstream_when_rounds_are_not_followed(self):
        self.assertEqual(set(G.roots_of("Mc", self.m, self.n, {}, None, False)), {G.DOWNSTREAM})
        self.assertEqual(set(G.roots_of("Mb", self.m, self.n, {}, None, False)), {G.R_DRAWN})
        self.assertEqual(set(G.roots_of("N5", self.n, self.m, {}, None, False)), {G.SPACE})

    def test_the_rounds_a_chain_meets(self):
        steps: set = set()
        G.roots_of("Mc", self.m, self.n, {}, None, True, steps)
        self.assertEqual(steps, {("m", "n", 4)})
        steps = set()
        G.roots_of("Md", self.m, self.n, {}, None, True, steps)      # no answer came back
        self.assertEqual(steps, {("m", "n", 6)})
        steps = set()
        G.roots_of("Mb", self.m, self.n, {}, None, True, steps)
        self.assertEqual(steps, set())
        x = {"rule_id": "Mc", "_mine": self.m, "_other": self.n, "_m": 1}
        self.assertEqual(G.steps_of(x), {("m", "n", 4)})

    def pair_of(self, rid, roots):
        x = {"rule_id": rid, "_mine": self.m, "_other": self.n, "_m": 0b11, "roots": roots,
             "side": G.HOLDER}
        return {"_gain": 0b111, "_loss": 0, "gain": {"_rules": [x]}, "loss": {"_rules": []}}

    def test_a_side_recounted_with_the_round_downstream(self):
        got = G.recounted({1: self.pair_of("Mc", [G.SPACE])}, {"H": 0b111})
        side = got["pairs"]["1"]["gain"]
        self.assertEqual(side["by_root"]["only"][G.DOWNSTREAM], 2)
        self.assertEqual(side["by_root"]["among"][G.SPACE], 0)
        self.assertEqual(side["by_root"]["none"], 1)
        self.assertEqual(side["births_whose_roots_change"][0]["roots_recounted"], [G.DOWNSTREAM])
        self.assertEqual(got["net_by_root"]["only"][G.DOWNSTREAM]["net"], 2)
        same = G.recounted({1: self.pair_of("Mb", [G.R_DRAWN])}, {"H": 0b111})
        self.assertEqual(same["pairs"]["1"]["gain"]["births_whose_roots_change"], [])

    def test_both_rounds_where_a_chain_met_one(self):
        for run in (self.m, self.n):
            run["engine"] = SimpleNamespace(rules=[])
            run["rows"] = {4: {"truth_rule": "H07"}}
        got = G.rounds_read({1: self.pair_of("Mc", [G.SPACE])}, {"m": self.m, "n": self.n})
        self.assertEqual(len(got), 1)
        self.assertEqual((got[0]["ticket"], got[0]["governing_rule"]), (4, "H07"))
        self.assertEqual(got[0]["births_whose_chains_meet_it"],
                         [{"pair": 1, "side": "gain", "rule_id": "Mc", "run": "m", "points": 2}])
        self.assertEqual(got[0]["the_run_where_it_was_born"]["run"], "m")
        self.assertIsNone(got[0]["the_run_where_it_was_born"]["answer"])
        left = got[0]["the_run_that_left_it_unplaced"]
        self.assertEqual((left["run"], left["verdict"]), ("n", "sin_situar"))
        self.assertEqual(left["answer"]["left_without_a_side"], ["Nx"])


class Rule:
    def __init__(self, rule_id, hit):
        self.rule_id, self.hit = rule_id, hit

    def matches(self, case):
        return self.hit


class TheRoundAtATicket(unittest.TestCase):

    def run_with(self, calls):
        return {"tag": "m", "texts": {5: G.V}, "classes": {5: "whole"},
                "engine": SimpleNamespace(rules=[Rule("R1", True), Rule("R2", False),
                                                 Rule("R3", False)]),
                "escalations": {5: {"idx": 5, "kind": "ERROR", "verdict": "sin_situar",
                                    "rule_id": None, "calls": calls}}}

    def calls(self, unplaced):
        return [{"round": 0, "payload": {"action": "Q"}, "listed": ["R2", "R1", "R3"]},
                {"round": 1, "payload": {"action": "Q"}, "unplaced": unplaced}]

    def test_the_answer_that_placed_what_the_ticket_matches(self):
        got = G.round_at(self.run_with(self.calls(["R2", "R3"])), 5)
        self.assertEqual(got["listed"], ["R2", "R1", "R3"])
        self.assertEqual(got["listed_the_ticket_matches"], ["R1"])
        self.assertEqual(got["answer"]["placed"], ["R1"])
        self.assertEqual(got["answer"]["left_without_a_side"], ["R2", "R3"])
        self.assertFalse(got["answer"]["placed_every_listed_rule"])
        self.assertTrue(got["answer"]["placed_the_listed_rules_the_ticket_matches_and_no_other"])

    def test_the_answer_that_placed_every_rule(self):
        got = G.round_at(self.run_with(self.calls([])), 5)
        self.assertEqual(got["answer"]["placed"], ["R2", "R1", "R3"])
        self.assertTrue(got["answer"]["placed_every_listed_rule"])
        self.assertFalse(got["answer"]["placed_the_listed_rules_the_ticket_matches_and_no_other"])

    def test_a_round_whose_answer_never_came_back(self):
        calls = self.calls([])
        calls[1]["payload"] = None
        self.assertIsNone(G.round_at(self.run_with(calls), 5)["answer"])
        self.assertIsNone(G.round_at(self.run_with(calls[:1]), 5)["answer"])

    def test_the_note(self):
        self.assertIn("after the first run", G.ADDED)
        self.assertIn("no clause moves", G.ADDED)


class TestTheReplay(unittest.TestCase):

    def record(self):
        corpus = MI.corpus()
        rules = [{"rule_id": "R1", "action": "T2_TECHNICAL", "born_at": 0,
                  "conditions": [{"attr": "severity", "op": "eq", "value": 1}]},
                 {"rule_id": "R2", "action": "ACCOUNT_MANAGER", "born_at": 1,
                  "conditions": [{"attr": "customer_tier", "op": "eq", "value": "enterprise"}]}]
        rows = [{"idx": i, "edge_reasons": ["ok"] if i == 1 else []} for i in range(len(corpus))]
        return {"rules": rules, "records": rows, "edge_log": [["R2", "R1", "ok"]]}

    def test_every_case_keeps_its_undefeated(self):
        engine, at = G.replay(self.record())
        corpus = MI.corpus()
        self.assertEqual(at[0], {"outcome": "IMPASSE", "winner": None, "undefeated": []})
        both = next(i for i, c in enumerate(corpus) if i > 1 and c.severity == 1
                    and c.customer_tier == "enterprise")
        one = next(i for i, c in enumerate(corpus) if i > 1 and c.severity == 1
                   and c.customer_tier != "enterprise")
        self.assertEqual(at[both]["undefeated"], ["R2"])
        self.assertEqual(at[both]["winner"], "R2")
        self.assertEqual(at[one]["undefeated"], ["R1"])
        self.assertEqual(len(engine.rules), 2)


class TestTheGap(unittest.TestCase):

    def runs(self):
        win = {"und": {"H": 0b0011, "X": 0b0100}, "action": {"H": "Q", "X": "P"},
               "born": {"H": 1, "X": 2}}
        lose = {"und": {"T": 0b0111, "U": 0b0001}, "action": {"T": "P", "U": "Q"},
                "born": {"T": 3, "U": 4}}
        return win, lose

    def test_takers_only_where_a_rule_of_the_queue_matches(self):
        win, lose = self.runs()
        ways = {k: 0 for k in G.WAYS}
        ways["unwritten"], ways["conflict"] = 0b0010, 0b0001
        with mock.patch.object(G.MI, "space_truth", return_value={"Q": 0b0011, "P": 0b0100}):
            got = G.parting(win, lose, 0b0011, ways)
            every = G.parting(win, lose, 0b0011, ways, everywhere=True)
        holders = [(x["rule_id"], x["_m"]) for x in got if x["side"] == G.HOLDER]
        takers = [(x["rule_id"], x["_m"]) for x in got if x["side"] == G.TAKER]
        self.assertEqual(holders, [("H", 0b0011)])
        self.assertEqual(takers, [("T", 0b0001)])
        self.assertEqual([(x["rule_id"], x["_m"]) for x in every if x["side"] == G.TAKER],
                         [("T", 0b0011)])

    def test_points_by_root(self):
        rules = [{"roots": [G.SPACE], "_m": 0b0011},
                 {"roots": [G.R_DRAWN], "_m": 0b0110},
                 {"roots": [G.DOWNSTREAM, G.SPACE], "_m": 0b1000}]
        got = G.point_roots(0b11111, rules)
        c = G.counted(got)
        self.assertEqual(c["among"][G.SPACE], 3)
        self.assertEqual(c["only"][G.SPACE], 1)
        self.assertEqual(c["only"][G.R_DRAWN], 1)
        self.assertEqual(c[G.MIXED], 2)
        self.assertEqual(c["none"], 1)


class TestTheShares(unittest.TestCase):

    def test_whole_share_over_right_queue_draws(self):
        kinds = iter([{"kind": "whole"}, {"kind": "not_whole"}, {"kind": None}])
        with mock.patch.object(G, "shape", side_effect=lambda x: next(kinds)):
            got = G.whole_share([{}, {}, {}])
        self.assertEqual((got["draws"], got["right_queue"], got["whole"], got["share"]),
                         (3, 2, 1, F(1, 2)))
        self.assertIsNone(G.whole_share([])["share"])

    def test_mean_leaves_out_a_pool_without_right_queue_draws(self):
        calls = [{"pool": {"share": F(1, 2)}}, {"pool": {"share": None}},
                 {"pool": {"share": F(1, 4)}}]
        self.assertEqual(G.mean_share(calls), F(3, 8))
        self.assertIsNone(G.mean_share([{"pool": {"share": None}}]))

    def test_in_december(self):
        pool = [{"window": G.DECEMBER}, {"window": G.EARLIER}]
        self.assertEqual(len(G.in_december(pool)), 1)


def a_pair(gain_part, among_part, loss_part=0, among_loss=0, root=None):
    """A pair whose gain and loss lie in part `H` (bits 0-7), with the given
    points among `root`."""
    root = root or G.SPACE
    zero = {r: 0 for r in G.ROOTS}

    def side(m, a):
        among = dict(zero)
        among[root] = a
        return {"_points": {"among": among, "only": dict(among), G.MIXED: 0, "none": 0}}

    return {"_gain": gain_part, "_loss": loss_part, "gain": side(gain_part, among_part),
            "loss": side(loss_part, among_loss)}


class TestTheExpectation(unittest.TestCase):

    def masks(self):
        return {"H04": 0b1111, "H01": 0b1111, "H06": 0b1111}

    def parts(self, shares):
        return {k: {"H06": {"v1m": {"mean_share_whole": s}}} for k, s in zip(G.PAIRS, shares)}

    def clauses(self, pairs, shares=(F(1, 4),) * 3):
        return {c["clause"]: c for c in G.expectation(pairs, self.masks(), self.parts(shares))}

    def test_p1_at_its_edge(self):
        pairs = {1: a_pair(0, 0), 2: a_pair(0b1111, 0b0011), 3: a_pair(0, 0)}
        self.assertTrue(self.clauses(pairs)["P1"]["holds"])
        pairs[2] = a_pair(0b1111, 0b0001)
        self.assertFalse(self.clauses(pairs)["P1"]["holds"])
        pairs[2] = a_pair(0, 0)
        self.assertFalse(self.clauses(pairs)["P1"]["holds"])     # a share over nothing

    def test_p2_and_p3_read_drawn(self):
        pairs = {1: a_pair(0, 0, 0b0011, 0b0001, G.R_DRAWN),
                 2: a_pair(0, 0, 0b0011, 0b0000, G.R_DRAWN),
                 3: a_pair(0b1111, 0b0011, 0, 0, G.R_DRAWN)}
        got = self.clauses(pairs)
        self.assertTrue(got["P2"]["holds"])
        self.assertFalse(got["P3"]["holds"])                       # 1 of 4
        pairs[2] = a_pair(0, 0, 0b0011, 0b0001, G.R_DRAWN)
        self.assertTrue(self.clauses(pairs)["P3"]["holds"])        # 2 of 4

    def test_p4_needs_more_not_as_much(self):
        pairs = {k: a_pair(0b0011, 0b0011) for k in G.PAIRS}
        self.assertTrue(self.clauses(pairs)["P4"]["holds"])
        pairs = {k: a_pair(0, 0) for k in G.PAIRS}
        self.assertFalse(self.clauses(pairs)["P4"]["holds"])       # 0 against 0

    def test_p5_below_half_in_every_pair(self):
        pairs = {k: a_pair(0, 0) for k in G.PAIRS}
        self.assertTrue(self.clauses(pairs, (F(0), F(1, 3), F(49, 100)))["P5"]["holds"])
        self.assertFalse(self.clauses(pairs, (F(0), F(1, 2), F(0)))["P5"]["holds"])
        self.assertFalse(self.clauses(pairs, (F(0), None, F(0)))["P5"]["holds"])


class TestTheGates(unittest.TestCase):

    def test_replay_holds_to_the_rows(self):
        run = {"rows": {0: {"outcome": "IMPASSE", "winner_id": None},
                        1: {"outcome": "ACTION", "winner_id": "R1"}},
               "at": {0: {"outcome": "IMPASSE", "winner": None},
                      1: {"outcome": "ACTION", "winner": "R1"}}}
        self.assertTrue(G.replay_ok({"m": run}))
        run["at"][1]["winner"] = "R2"
        self.assertFalse(G.replay_ok({"m": run}))
        self.assertFalse(G.replay_ok({}))

    def test_once(self):
        run = {"escalations": {1: esc(1)}}
        self.assertTrue(G.once_ok({"m": run}))
        run["escalations"][1] = esc(1, retries=["parse"])
        self.assertFalse(G.once_ok({"m": run}))
        run["escalations"][1] = esc(1, rnd=1)
        self.assertFalse(G.once_ok({"m": run}))
        self.assertFalse(G.once_ok({}))

    def test_classes(self):
        stage_c = {"m": {"first_drafts": [{"idx": 1, "class": "whole"}]}}
        self.assertTrue(G.classes_ok({"m": {"classes": {1: "whole"}}}, stage_c))
        self.assertFalse(G.classes_ok({"m": {"classes": {1: "cut"}}}, stage_c))
        self.assertFalse(G.classes_ok({}, stage_c))

    def test_the_rule_over_the_space(self):
        def run(prot, over, kind="IMPASSE", text=G.N):
            return {"record": {"protocol": prot}, "over_space": set(over), "born": {"S": 1},
                    "escalations": {1: esc(1, kind)}, "texts": {1: text}}
        self.assertTrue(G.space_rule_ok({"a": run("v1m", {"S"}), "b": run("v1n", ())}))
        self.assertFalse(G.space_rule_ok({"a": run("v1m", ())}))
        self.assertFalse(G.space_rule_ok({"a": run("v1n", {"S"})}))
        self.assertFalse(G.space_rule_ok({"a": run("v1m", {"S"}, kind="ERROR")}))
        self.assertFalse(G.space_rule_ok({"a": run("v1m", {"S"}, text=G.I)}))
        two = run("v1m", {"S", "T"})
        two["born"]["T"] = 1
        self.assertFalse(G.space_rule_ok({"a": two}))
        self.assertFalse(G.space_rule_ok({}))

    def notice_runs(self):
        def run(prot, text):
            rec = {"protocol": prot, "notice_at": [1], "texts_sha16": protocol.digests(prot),
                   "fingerprint": protocol.fingerprint(prot)}
            return {"record": rec, "escalations": {1: esc(1), 2: esc(2, "ERROR")},
                    "texts": {1: text, 2: G.V}}
        return run("v1m", G.N), run("v1n", G.I)

    def test_notices(self):
        m, n = self.notice_runs()
        self.assertTrue(G.notices_ok({"m": m, "n": n}, [(m, n)]))
        m["record"]["notice_at"] = [1, 2]
        self.assertFalse(G.notices_ok({"m": m, "n": n}, [(m, n)]))
        m, n = self.notice_runs()
        n["record"]["fingerprint"] = "0" * 16
        self.assertFalse(G.notices_ok({"m": m, "n": n}, [(m, n)]))
        m, n = self.notice_runs()
        m["texts"][1] = G.I
        self.assertFalse(G.notices_ok({"m": m, "n": n}, [(m, n)]))
        self.assertFalse(G.notices_ok({}, []))

    def test_seven_gates(self):
        facts = {k: True for k in ("bases", "gap", "replay", "notices", "bytes", "ask_digests",
                                   "bridge_bytes", "request", "served", "once", "classes",
                                   "space_rule")}
        self.assertEqual([g["gate"] for g in G.gates(facts)], list(range(1, 8)))
        self.assertTrue(all(g["passes"] for g in G.gates(facts)))
        for k in facts:
            broken = {**facts, k: False}
            self.assertEqual(sum(not g["passes"] for g in G.gates(broken)), 1, k)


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
        self.assertEqual(MI.space().full.bit_count(), G.TOTAL)


if __name__ == "__main__":
    unittest.main()
