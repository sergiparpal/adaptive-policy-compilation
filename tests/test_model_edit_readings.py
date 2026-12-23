"""
`model_edit/readings.py` — three readings `model_edit/changes.py` left free, no
figure of the reading.

What is pinned:
- the helpers: where a placed rule lands and where the others go, the rules a
  notice line names, and the codebook read sentence by sentence;
- when, where and by what a break is undone, on a run built by hand: in the
  same answer, the next round, a later ask shown it or not, a row, or never;
- the ten clauses holding, failing at their edges, and without material;
- gates 3, 4 and 5 failing on their own;
- the smoke run, read whole: every run plays again, every event gives back
  `changes.json`'s, and the gates pass;
- the constants, and that it is POST-RUN;
- that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import copy
import json
import unittest
from fractions import Fraction
from unittest import mock

from edit.lists import WHOLE, Rule
from model_edit import changes as C
from model_edit import loop, plan, score
from model_edit import readings as R

F = Fraction


def box(**limits: int) -> tuple[int, ...]:
    """WHOLE with some attributes limited, by their place in ATTRIBUTES."""
    out = list(WHOLE)
    for k, v in limits.items():
        out[int(k[1:])] = v
    return tuple(out)


WIDE = box(a1=0b0011)                   # severity 1 or 2
INNER = box(a1=0b0001)
CROSSING = box(a1=0b0110)


# ---------------------------------------------------------------------------
# The helpers
# ---------------------------------------------------------------------------

class TestWhereRulesGo(unittest.TestCase):

    def rules(self) -> tuple[Rule, ...]:
        return tuple(Rule(box(a1=1 << k), q) for k, q in
                     enumerate(("T1_GENERAL", "T2_TECHNICAL", "T3_ENGINEERING", "BILLING_SPECIALIST")))

    def test_where_a_placed_rule_lands(self):
        rules = self.rules()
        shown = {f"R0{k + 1}": k for k in range(4)}
        new = Rule(INNER, "SELF_SERVICE")
        for replaces, before in ((None, None), (None, "R02"), ("R03", None), ("R03", "R01"),
                                 ("R01", "R04"), ("R02", "R02")):
            rule = rules[shown[replaces]] if replaces else new
            trial, moved = loop.placed(rules, shown, rule, replaces, before)
            at = R.insertion(rules, shown, moved, replaces, before)
            self.assertEqual(trial[at], rule, (replaces, before))

    def test_where_the_others_go(self):
        rules = self.rules()
        shown = {f"R0{k + 1}": k for k in range(4)}
        for replaces, before in (("R03", "R01"), ("R01", "R04"), (None, "R02")):
            rule = rules[shown[replaces]] if replaces else Rule(INNER, "SELF_SERVICE")
            trial, moved = loop.placed(rules, shown, rule, replaces, before)
            at = shown[replaces] if replaces else None
            now = R.insertion(rules, shown, moved, replaces, before)
            for x in range(4):
                if x != at:
                    self.assertEqual(trial[R.position_after(x, at, now)], rules[x])

    def test_the_rules_a_notice_line_names(self):
        pts = R.M.points()
        a, b = Rule(WIDE, "T1_GENERAL"), Rule(CROSSING, "T2_TECHNICAL")
        both = pts.mask(box(a1=0b0010)) & -pts.mask(box(a1=0b0010))   # one point of severity 2
        self.assertEqual(R.shown_deciders(pts.decide((a, b)), both), [0])
        self.assertEqual(R.shown_deciders(pts.decide((b, a)), both), [0])
        nowhere = pts.mask(box(a1=0b1000)) & -pts.mask(box(a1=0b1000))
        self.assertEqual(R.shown_deciders(pts.decide((a, b)), nowhere), [])


class TestTheCodebook(unittest.TestCase):

    def test_a_rule_is_named_by_its_identifier_alone(self):
        self.assertTrue(R.names_rule("so R03 wins", 2))
        self.assertFalse(R.names_rule("so R030 wins", 2))
        self.assertFalse(R.names_rule("so XR03 wins", 2))
        self.assertFalse(R.names_rule("so R13 wins", 2))

    def test_the_codes_in_both_languages(self):
        said = lambda text: R.said_of(R.SENTENCE.split(text), 2)
        self.assertEqual(said("R03 is too broad: it catches all pro tickets."), ["broad"])
        self.assertEqual(said("Perhaps R03 is overly general."), ["broad"])
        self.assertEqual(said("R03 es demasiado amplia."), ["broad"])
        self.assertEqual(said("R03 is too narrow, or too specific."), ["narrow"])
        self.assertEqual(said("R03 es demasiado estrecho."), ["narrow"])
        self.assertEqual(said("R03 sends them to the wrong queue."), ["queue"])
        self.assertEqual(said("R03 tiene la cola equivocada? No: R03 has the wrong cola."),
                         ["queue"])
        self.assertEqual(said("R03's action is wrong, and R03 is too broad."), ["broad", "queue"])

    def test_only_the_sentences_that_name_the_rule(self):
        said = lambda text: R.said_of(R.SENTENCE.split(text), 2)
        self.assertEqual(said("R04 is too broad. R03 is right."), [])
        self.assertEqual(said("R03 is right.\nR04 is too broad"), [])
        self.assertEqual(said(""), [])

    def test_each_damage_has_its_fault(self):
        self.assertEqual(set(R.FAULT), set(R.NESTED_AT))
        self.assertEqual(set(R.FAULT.values()), set(R.CODES))
        self.assertEqual(R.MENDS, {"cut": "widen", "wide": "narrow", "queue": "requeue"})


# ---------------------------------------------------------------------------
# When a break is undone
# ---------------------------------------------------------------------------

def event(form: str, ask: int | None, round_: int | None, n: int | None, to_right: int,
          to_wrong: int, made: bool = True) -> C.Event:
    e = C.Event("s", 0, ask, round_, n, form, made, None if made else "breaks")
    e.masks = {"to_right": to_right, "to_wrong": to_wrong}
    return e


class TestWhenABreakIsUndone(unittest.TestCase):
    """Points 0 to 2 are right in the base, 3 to 5 are not. Tickets are points."""

    def played(self, events, extras, notices, ask_start, start=0b000111):
        return R.Played(events, extras, start, 0, notices, ask_start, None)

    def read(self, played):
        return R.undone(played, int.bit_count, lambda tk: 1 << tk)

    def test_in_the_answer_the_round_and_a_later_ask(self):
        events = [
            event("new_exception", 0, 0, 1, 0b001000, 0),          # repairs 3
            event("move", 0, 0, 2, 0, 0b001011),                    # breaks 0, 1 and 3
            event("new_exception", 0, 0, 3, 0b000001, 0),          # 0, in the same answer
            event("narrow", 0, 1, 1, 0b000010, 0),                  # 1, in the next round
            event("new_exception", 1, 0, 1, 0b001000, 0),          # 3, at ask 1, shown it
        ]
        extras = [R.Extra(lineage=10, box=INNER), R.Extra(lineage=5, box=WIDE),
                  R.Extra(lineage=11, box=CROSSING), R.Extra(lineage=5, replaced_lineage=5,
                                                             box=INNER),
                  R.Extra(lineage=12, box=INNER)]
        got = self.read(self.played(events, extras, {0: [], 1: [3]}, {0: 0, 1: 4}))
        u = got[1]
        self.assertEqual((u["base_right"], u["repaired_first"]), (2, 1))
        self.assertEqual((u["answer"], u["round"], u["ask_shown"]), (1, 1, 1))
        self.assertEqual((u["by_other"], u["by_revises"], u["by_nests"]), (1, 1, 1))
        self.assertEqual((u["asks_met"], u["asks_shown"]), (1, 1))
        self.assertEqual((u["left_owed"], u["left_lost"]), (0, 0))
        self.assertEqual((u["answer_base_right"], u["ask_shown_base_right"]), (1, 0))
        self.assertIsNone(got[0])
        self.assertEqual(sum(u.get(k, 0) for k in R.WHEN), 2 + 1)

    def test_an_ask_not_shown_it_a_row_and_never(self):
        events = [
            event("new_other", 0, 0, 1, 0, 0b000111),               # breaks 0, 1, 2
            event("move", 1, 0, 1, 0b000001, 0),                    # 0, at an ask shown 4
            event("row", 2, None, None, 0b000010, 0),               # 1, by a row
            event("new_exception", 2, 0, 1, 0, 0, made=False),
        ]
        extras = [R.Extra(lineage=9, box=WIDE), R.Extra(lineage=3, replaced_lineage=3,
                                                        box=CROSSING),
                  R.Extra(), R.Extra(box=INNER)]
        got = self.read(self.played(events, extras, {0: [], 1: [4], 2: [5]}, {0: 0, 1: 1, 2: 3}))
        u = got[0]
        self.assertEqual((u["ask_unshown"], u["row"], u["left_owed"]), (1, 1, 1))
        self.assertEqual((u["asks_met"], u["asks_shown"]), (2, 0))
        self.assertEqual(u["by_other"], 1)

    def test_a_break_left_where_the_base_was_wrong_is_lost(self):
        events = [event("widen", 0, 0, 1, 0b001000, 0),
                  event("narrow", 1, 0, 1, 0, 0b001000)]
        extras = [R.Extra(lineage=1, box=WIDE), R.Extra(lineage=1, replaced_lineage=1, box=INNER)]
        u = self.read(self.played(events, extras, {0: [], 1: []}, {0: 0, 1: 1}))[1]
        self.assertEqual((u["repaired_first"], u["left_lost"], u["left_owed"]), (1, 1, 0))
        self.assertEqual(u.get("asks_met", 0), 0)


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

def ev(form: str = "new_exception", **kw) -> dict:
    out = {"session": "s", "run": 0, "ask": 0, "round": 0, "n": 1, "form": form, "made": True,
           "refused": None, "aims_kind": None, "repairs": 0, "breaks": 0, "undone": None,
           "nest": None, "move": None}
    out.update(kw)
    return out


def nest(in_decider=True, named=("broad",), damaged=(), **kw) -> dict:
    out = {"in_decider": in_decider, "damaged_decides": False, "in_damaged": False,
           "said_named": {"R03": list(named)},
           "said_damaged": None if damaged is None else list(damaged)}
    out.update(kw)
    return out


def holding_run() -> dict:
    events = [
        ev("move", breaks=100, repairs=50, undone={
            "base_right": 90, "repaired_first": 10, "answer": 0, "round": 5, "ask_shown": 70,
            "ask_unshown": 1, "row": 4, "left_owed": 17, "left_lost": 3, "by_revises": 40,
            "by_nests": 20, "by_other": 16, "asks_met": 10, "asks_shown": 4},
           move={"displaced": False, "passed": {"inverts": 6, "rights": 1, "restores": 2,
                                                "own": 3},
                 "pairs": [{"what": "breaks", "side": "above", "class": "inverts",
                            "traffic": 49},
                           {"what": "breaks", "side": "below", "class": "own", "traffic": 10},
                           {"what": "breaks", "side": None, "other": "indirect",
                            "traffic": 41},
                           {"what": "repairs", "side": "above", "class": "restores",
                            "traffic": 50}]}),
        ev("move", breaks=2, repairs=20, move={
            "displaced": True, "passed": {"restores": 5},
            "pairs": [{"what": "repairs", "side": "above", "class": "restores", "traffic": 20},
                      {"what": "breaks", "side": "above", "class": "inverts", "traffic": 2}]}),
        ev("new_exception", aims_kind="cut", nest=nest(damaged=[])),
        ev("new_exception", aims_kind="queue", nest=nest(damaged=["broad"])),
        ev("new_exception", aims_kind="wide", nest=nest(in_decider=False, named=(),
                                                       damaged=None)),
        ev("requeue", aims_kind="queue", nest=nest(in_decider=False, damaged=["queue"])),
        ev("new_exception", aims_kind="cut", made=False, nest=nest(damaged=["narrow"])),
        ev("row", rows=2),
    ]
    return {"session": "s", "run": 0, "arm": "each", "asks": 5, "repaired": 0, "broken": 17,
            "events": events}


def holding() -> dict[str, list[dict]]:
    return {s: [holding_run()] for s in R.HELD_OUT}


def found(read: dict[str, list[dict]]) -> dict[str, dict]:
    return {c["clause"]: c for c in R.clauses(read, R.HELD_OUT)}


def first(read: dict[str, list[dict]]) -> list[dict]:
    return read[R.HELD_OUT[0]][0]["events"]


class TestTheClauses(unittest.TestCase):

    def test_every_clause_holding(self):
        got = found(holding())
        self.assertEqual([k for k, c in got.items() if not c["holds"]], [])
        self.assertEqual(list(got), ["U1", "U2", "U3", "U4", "V1", "V2", "V3", "N1", "N2", "N3"])

    def test_later_asks_at_their_edge(self):
        read = holding()
        u = first(read)[0]["undone"]
        self.assertEqual(found(read)["U1"]["by_session"][R.HELD_OUT[0]],
                         {"early": F(9, 100), "later": F(71, 100)})
        u["round"], u["ask_shown"] = 36, 39                      # early 40 against later 40
        self.assertFalse(found(read)["U1"]["holds"])
        u["round"], u["ask_shown"] = 35, 40                      # 39 against 41
        self.assertTrue(found(read)["U1"]["holds"])

    def test_shown_asks_at_their_edge(self):
        read = holding()
        u = first(read)[0]["undone"]
        self.assertEqual(found(read)["U2"]["by_session"][R.HELD_OUT[0]]["times"], F(105))
        u["ask_shown"], u["ask_unshown"], u["left_owed"] = 60, 9, 19      # 60·6 against 10·9·4
        self.assertTrue(found(read)["U2"]["holds"])
        u["ask_shown"], u["left_owed"] = 59, 20                          # 59·6 against 10·9·4
        self.assertFalse(found(read)["U2"]["holds"])
        u["ask_shown"], u["ask_unshown"], u["left_owed"] = 0, 0, 88      # nothing undone
        self.assertFalse(found(read)["U2"]["holds"])
        u["ask_shown"], u["left_owed"], u["asks_shown"] = 60, 28, 10     # no ask unshown
        self.assertFalse(found(read)["U2"]["holds"])

    def test_which_change_at_its_edge(self):
        read = holding()
        self.assertEqual(found(read)["U3"]["reading"], F(60, 76))
        for s in R.HELD_OUT:
            read[s][0]["events"][0]["undone"].update({"by_revises": 18, "by_nests": 19,
                                                      "by_other": 39})
        self.assertFalse(found(read)["U3"]["holds"])
        for s in R.HELD_OUT:
            read[s][0]["events"][0]["undone"].update({"by_revises": 19, "by_nests": 19,
                                                      "by_other": 38})
        self.assertTrue(found(read)["U3"]["holds"])

    def test_the_bet_at_its_edge(self):
        read = holding()
        got = found(read)["U4"]["by_session"][R.HELD_OUT[0]]
        self.assertEqual((got["base_right"], got["repaired_first"]), (F(73, 90), F(7, 10)))
        u = first(read)[0]["undone"]
        u["left_owed"], u["left_lost"], u["round"] = 27, 3, 0      # 63/90 against 7/10
        u["ask_shown"], u["ask_unshown"] = 65, 1
        self.assertFalse(found(read)["U4"]["holds"])

    def test_the_moves_at_their_edges(self):
        read = holding()
        got = found(read)
        self.assertEqual(got["V1"]["reading"], F(1, 2))         # 49 + 2 of 102
        self.assertTrue(got["V1"]["holds"])
        for s in R.HELD_OUT:
            pairs = read[s][0]["events"][0]["move"]["pairs"]
            pairs[0]["traffic"], pairs[2]["traffic"] = 48, 42
        got = found(read)
        self.assertEqual(got["V1"]["reading"], F(50, 102))
        self.assertFalse(got["V1"]["holds"])
        self.assertEqual((got["V2"]["displaced"], got["V2"]["other"]), (F(1, 10), F(2)))
        for s in R.HELD_OUT:
            read[s][0]["events"][1]["breaks"] = 40                 # 2 against 2
        self.assertFalse(found(read)["V2"]["holds"])
        self.assertEqual((got["V3"]["right"], got["V3"]["damage"]), (35, 10))
        for s in R.HELD_OUT:
            read[s][0]["events"][0]["move"]["passed"]["keeps"] = 2   # 35 against 2·20
        self.assertFalse(found(read)["V3"]["holds"])

    def test_the_nests_at_their_edges(self):
        read = holding()
        got = found(read)
        self.assertEqual((got["N1"]["nests"], got["N1"]["reading"]), (15, F(2, 3)))
        self.assertEqual(got["N2"]["reading"], F(2, 3))
        self.assertEqual((got["N3"]["nests"], got["N3"]["reading"]), (10, F(0)))
        for s in R.HELD_OUT:
            read[s][0]["events"][2]["nest"]["in_decider"] = False
            read[s][0]["events"][3]["nest"]["said_named"] = {"R05": ["queue"]}
        got = found(read)
        self.assertEqual(got["N1"]["reading"], F(1, 3))
        self.assertEqual(got["N2"]["reading"], F(1, 3))
        self.assertFalse(got["N1"]["holds"] or got["N2"]["holds"])
        read = holding()
        for s in R.HELD_OUT[:3]:
            read[s][0]["events"][3]["nest"]["said_damaged"] = ["queue"]
        self.assertEqual(found(read)["N3"]["reading"], F(3, 10))
        self.assertFalse(found(read)["N3"]["holds"])

    def test_without_material_fails(self):
        read = {s: [{"session": s, "run": 0, "arm": "each", "asks": 2, "repaired": 0,
                     "broken": 0, "events": [ev("row", rows=1)]}] for s in R.HELD_OUT}
        got = found(read)
        self.assertEqual([k for k, c in got.items() if c["holds"]], [])


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

class TestTheGates(unittest.TestCase):

    def material(self):
        e = {k: 0 for k in R.CHANGES_FIELDS}
        e.update({"session": "s", "form": "move", "made": True, "breaks": 4, "repairs": 2,
                  "undone": {"base_right": 3, "repaired_first": 1, "ask_shown": 2,
                             "left_owed": 2},
                  "move": {"pairs": [{"what": "breaks", "traffic": 4},
                                     {"what": "repairs", "traffic": 2}]}})
        read = {s: [{"session": s, "run": 0, "broken": 2, "events": [e]}] for s in R.HELD_OUT}
        kept = {"runs": [{"session": s, "run": 0,
                          "events": [{k: e[k] for k in R.CHANGES_FIELDS}]} for s in R.HELD_OUT]}
        stage = {"readings": {"model": {s: [{"broken": 2}] for s in R.HELD_OUT}}}
        return read, kept, stage

    def passes(self, *args) -> list[bool]:
        return [g["passes"] for g in R.gates(*args)]

    def test_all_pass(self):
        self.assertEqual(self.passes(*self.material()), [True] * 5)

    def test_gate_3(self):
        read, kept, stage = self.material()
        kept["runs"][0]["events"][0]["aims_kind"] = "wide"
        self.assertEqual(self.passes(read, kept, stage), [True, True, False, True, True])

    def test_gate_4(self):
        read, kept, stage = self.material()
        read[R.HELD_OUT[0]][0]["events"][0]["undone"]["ask_shown"] = 1
        self.assertEqual(self.passes(read, kept, stage), [True, True, True, False, True])
        read, kept, stage = self.material()
        stage["readings"]["model"][R.HELD_OUT[1]][0]["broken"] = 3
        self.assertEqual(self.passes(read, kept, stage), [True, True, True, False, True])

    def test_gate_5(self):
        read, kept, stage = self.material()
        read[R.HELD_OUT[2]][0]["events"][0]["move"]["pairs"][1]["traffic"] = 1
        self.assertEqual(self.passes(read, kept, stage), [True, True, True, True, False])


# ---------------------------------------------------------------------------
# The smoke run
# ---------------------------------------------------------------------------

class TestTheSmokeRun(unittest.TestCase):
    """The development set's first part, read whole. No figure is pinned."""

    @classmethod
    def setUpClass(cls):
        rec = json.loads(plan.SMOKE_PATH.read_text())
        here = score.arrived()
        cls.read = {"smoke": [R.read_one("smoke", i, rec, here) for i in range(4)]}
        cls.kept = json.loads(R.CHANGES.read_text())

    def test_the_gates_pass(self):
        self.assertTrue(all(g["passes"] for g in R.gates(self.read, self.kept, None)))

    def test_every_event_has_its_readings(self):
        for r in self.read["smoke"]:
            for e in r["events"]:
                made = e["made"] and e["form"] != "row"
                if made and e["breaks"]:
                    self.assertIsNotNone(e["undone"])
                if e["form"] == "move":
                    self.assertIn("displaced", e["move"])
                if e["form"] not in ("row", "invalid", "unknown"):
                    self.assertIn("said_named", e["nest"])

    def test_the_clauses_read_it(self):
        found = R.clauses(self.read, ("smoke",))
        self.assertEqual(len(found), 10)


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

class TestTheRecord(unittest.TestCase):

    def test_constants(self):
        self.assertEqual((R.U2_TIMES, R.U3_LINE, R.V1_LINE, R.V3_TIMES, R.N1_LINE, R.N2_LINE,
                          R.N3_LINE), (10, F(1, 2), F(1, 2), 2, F(1, 2), F(1, 2), F(1, 4)))
        self.assertEqual(R.DEVELOPMENT, ("smoke", "tens_unseen"))
        self.assertEqual(R.HELD_OUT, ("tens_near", "tens_project", "each_unseen", "each_near",
                                      "each_project"))
        self.assertEqual(str(R.RECORD), "results_model_edit/readings.json")
        self.assertEqual(R.WHEN, ("answer", "round", "ask_shown", "ask_unshown", "row",
                                  "left_owed", "left_lost"))

    def test_it_is_post_run(self):
        self.assertTrue(R.PROVENANCE.startswith("POST-RUN"))
        self.assertIn("committed before the reading ran", R.PROVENANCE)
        self.assertIn("WHAT IS EXPECTED, WRITTEN BEFORE THE READING", R.__doc__)

    def test_it_refuses_before_reading_or_writing(self):
        with mock.patch.object(R.plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(R, "read_all") as reading:
            with self.assertRaises(SystemExit):
                R.main([])
            reading.assert_not_called()


if __name__ == "__main__":
    unittest.main()
