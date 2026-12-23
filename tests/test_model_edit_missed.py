"""
`model_edit/missed.py` — two readings `model_edit/readings.py` left free, no
figure of either reading.

What is pinned:
- the halves, by `readings.timing`'s position;
- a break's two parts, on a run built by hand: undone by when, shown or not,
  what is left, the share, the window and the reports expected;
- that the parts give back `readings.undone`, on the same run, and the gate
  that holds them to it, passing and failing;
- the standardized share, and the five clauses of the first reading at their
  edges and without material;
- the draw: seeded, sorted, the same twice;
- the codebook's codes at a nest, read from the record's event;
- the gate on the hand codes, passing and failing on each of its conditions;
- the codings beside the codebook, and the six clauses of the second reading at
  their edges and without material;
- the smoke run, read whole: its parts give back `readings.json`'s;
- a pilot sheet: what it holds, and nothing of the codebook; the pilot's codes;
- the protocol's digest, the constants, and that it is POST-RUN;
- that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import contextlib
import copy
import io
import json
import tempfile
import unittest
from pathlib import Path
from fractions import Fraction
from types import SimpleNamespace
from unittest import mock

from edit.lists import WHOLE
from model_edit import changes as C
from model_edit import loop, plan, score
from model_edit import missed as X
from model_edit import readings as R

F = Fraction
POINT = lambda tk: 1 << tk           # noqa: E731 — tickets are points here


def event(form: str, ask: int | None, round_: int | None, n: int | None, to_right: int,
          to_wrong: int, made: bool = True) -> C.Event:
    e = C.Event("s", 0, ask, round_, n, form, made, None if made else "breaks")
    e.masks = {"to_right": to_right, "to_wrong": to_wrong}
    return e


def played(events, notices, ask_start, tickets, start=0b000111) -> R.Played:
    asks = [loop.Ask(a, ts) for a, ts in sorted(tickets.items())]
    extras = [R.Extra(lineage=k, box=WHOLE) for k in range(len(events))]
    return R.Played(events, extras, start, 0, notices, ask_start, SimpleNamespace(asks=asks))


class TestHalves(unittest.TestCase):

    def test_by_the_position_in_the_run(self):
        self.assertIsNone(X.half_of(0, 1))
        self.assertEqual([X.half_of(a, 2) for a in range(2)], ["first", "second"])
        self.assertEqual([X.half_of(a, 3) for a in range(3)], ["first", "second", "second"])
        self.assertEqual([X.half_of(a, 4) for a in range(4)],
                         ["first", "first", "second", "second"])


class TestTwoParts(unittest.TestCase):
    """Points 0 to 2 are right in the base, 3 to 5 are not; six points weigh 6."""

    def read(self, p, most=2, arrivals=20):
        return X.parts_of(p, most, arrivals, int.bit_count, POINT, 6)

    def run_one(self):
        events = [
            event("new_exception", 0, 0, 1, 0b001000, 0),      # repairs 3
            event("move", 0, 0, 2, 0, 0b001011),                # breaks 0 and 1, and 3
            event("new_exception", 0, 0, 3, 0b000001, 0),      # 0, in the same answer
            event("narrow", 1, 0, 1, 0b001000, 0),              # 3, at ask 1, shown it
        ]
        return played(events, {0: [], 1: [3]}, {0: 0, 1: 3},
                      {0: [(4, 5, "q")], 1: [(9, 3, "q")]})

    def test_each_part_by_when(self):
        got = self.read(self.run_one())
        self.assertEqual([g is None for g in got], [True, False, True, True])
        br, rf = got[1]["parts"]["base_right"], got[1]["parts"]["repaired_first"]
        self.assertEqual((br["weight"], br["answer"], br["left"]), (2, 1, 1))
        self.assertEqual((br["asks_met"], br["asks_shown"], br["ask_unshown"]), (1, 0, 0))
        self.assertEqual((rf["weight"], rf["ask_shown"], rf["left"]), (1, 1, 0))
        self.assertEqual((rf["asks_met"], rf["asks_shown"]), (1, 1))

    def test_share_window_and_reports_expected(self):
        got = self.read(self.run_one())[1]["parts"]
        # the run hears its second notice at arrival 9; the break's ask ended at 4
        self.assertEqual((got["base_right"]["share"], got["base_right"]["window"]), (F(1, 3), 5))
        self.assertEqual(got["base_right"]["expected"], F(1, 3) * 5 * plan.COVERAGE)
        self.assertEqual(got["repaired_first"]["expected"], F(1, 6) * 5 * plan.COVERAGE)

    def test_a_run_that_hears_fewer_runs_to_its_last_arrival(self):
        got = self.read(self.run_one(), most=3, arrivals=20)[1]["parts"]
        self.assertEqual(got["base_right"]["window"], 19 - 4)

    def test_a_round_a_row_and_an_ask_not_shown(self):
        events = [
            event("new_other", 0, 0, 1, 0, 0b000111),           # breaks 0, 1, 2
            event("widen", 0, 1, 1, 0b000001, 0),                # 0, in the next round
            event("move", 1, 0, 1, 0b000010, 0),                 # 1, at an ask shown 4 only
            event("row", 2, None, None, 0b000100, 0),            # 2, by a row
        ]
        p = played(events, {0: [], 1: [4], 2: [5]}, {0: 0, 1: 2, 2: 3},
                   {0: [(1, 5, "q")], 1: [(3, 4, "q")], 2: [(6, 5, "q")]})
        br = self.read(p)[0]["parts"]["base_right"]
        self.assertEqual((br["round"], br["ask_unshown"], br["row"], br["left"]), (1, 1, 1, 0))
        self.assertNotIn("repaired_first", self.read(p)[0]["parts"])

    def test_they_give_back_the_closed_reading(self):
        events = [event("new_other", 0, 0, 1, 0, 0b000111),
                  event("widen", 0, 1, 1, 0b000001, 0),
                  event("move", 1, 0, 1, 0b000010, 0),
                  event("row", 2, None, None, 0b000100, 0)]
        other = played(events, {0: [], 1: [4], 2: [5]}, {0: 0, 1: 2, 2: 3},
                       {0: [(1, 5, "q")], 1: [(3, 4, "q")], 2: [(6, 5, "q")]})
        for p in (self.run_one(), other):
            closed = [{"ask": e.ask, "round": e.round, "n": e.n, "form": e.form, "undone": u}
                      for e, u in zip(p.events, R.undone(p, int.bit_count, POINT))]
            parts = self.read(p)
            self.assertEqual(X.gate_parts(parts, closed), [])
            k = next(i for i, u in enumerate(closed) if u["undone"])
            for key in ("left_lost", "left_owed", "base_right", "round", "ask_unshown"):
                bad = copy.deepcopy(closed)
                bad[k]["undone"][key] = bad[k]["undone"].get(key, 0) + 1
                self.assertTrue(X.gate_parts(parts, bad), key)
            self.assertTrue(X.gate_parts(parts[:-1], closed))


# ---------------------------------------------------------------------------
# The first reading's clauses
# ---------------------------------------------------------------------------

def part(expected, shown, undone, share, window):
    return {"expected": expected, "shown": shown, "undone": undone,
            "median_share": share, "median_window": window}


def tally(**kw) -> dict:
    t = {}
    for h in X.HALVES:
        t[f"{h}/base_right"] = part(F(20), F(9, 10), F(9, 10), F(1, 100), F(800))
        t[f"{h}/repaired_first"] = part(F(2), F(7, 10), F(8, 10), F(3, 1000), F(600))
        t[f"{h}/standardized"] = {"base_right": F(8, 10), "repaired_first_left_out": F(0)}
    t["within"] = {"breaks": 5, "repaired_first": F(8, 10), "base_right_standardized": F(5, 10)}
    for k, v in kw.items():
        h, kind, field = k.split("__")
        t[f"{h}/{kind}"][field] = v
    return t


class TestTheFirstClauses(unittest.TestCase):

    def holds(self, t):
        return {c["clause"]: c["holds"] for c in X.late_clauses(t)}

    def test_every_clause_holding(self):
        self.assertTrue(all(self.holds(tally()).values()))

    def test_l1_at_its_edge(self):
        self.assertFalse(self.holds(tally(second__repaired_first__expected=F(10)))["L1"])
        self.assertTrue(self.holds(tally(second__repaired_first__expected=F(99, 10)))["L1"])

    def test_l2_at_its_edge(self):
        self.assertFalse(self.holds(tally(first__repaired_first__shown=F(9, 10)))["L2"])

    def test_l3_at_its_edge(self):
        self.assertTrue(self.holds(tally(first__repaired_first__undone=F(3, 4)))["L3"])
        self.assertFalse(self.holds(tally(first__repaired_first__undone=F(74, 100)))["L3"])

    def test_l4_at_its_edge(self):
        # size 3/10 of the other's, window 3/4: holds; size 3/4 too: fails
        self.assertFalse(self.holds(tally(first__repaired_first__median_share=F(3, 400)))["L4"])

    def test_l5_at_its_edge(self):
        t = tally()
        t["within"]["repaired_first"] = F(1, 2)
        self.assertTrue(self.holds(t)["L5"])
        t["within"]["repaired_first"] = F(49, 100)
        self.assertFalse(self.holds(t)["L5"])

    def test_without_material_fails(self):
        t = tally()
        for h in X.HALVES:
            t[f"{h}/repaired_first"] = None
            t[f"{h}/standardized"] = {"base_right": None, "repaired_first_left_out": None}
        t["within"] = {"breaks": 0, "repaired_first": None, "base_right_standardized": None}
        self.assertFalse(any(self.holds(t).values()))

    def test_the_standardized_share(self):
        rows = [{"from": F(0), "base_right": {"weight": 10, "undone": F(1, 10)},
                 "repaired_first": {"weight": 1, "undone": F(0)}},
                {"from": F(1), "base_right": {"weight": 10, "undone": F(9, 10)},
                 "repaired_first": {"weight": 3, "undone": F(1)}},
                {"from": F(4), "base_right": {"weight": 0, "undone": None},
                 "repaired_first": {"weight": 4, "undone": F(1)}}]
        got = X.standardized(rows)
        self.assertEqual(got["base_right"], (1 * F(1, 10) + 3 * F(9, 10)) / 4)
        self.assertEqual(got["repaired_first_left_out"], F(4, 8))


# ---------------------------------------------------------------------------
# The second reading
# ---------------------------------------------------------------------------

def nest_event(kind="cut", named=("broad",), damaged=()) -> dict:
    return {"made": True, "form": "new_exception", "aims_kind": kind,
            "nest": {"deciders_at": [2], "said_named": {"R03": list(named)},
                     "damaged_at": 4, "damaged_shown": True, "said_damaged": list(damaged)}}


def answer(yes: bool, quote: str = "") -> dict:
    return {"answer": "yes" if yes else "no", "quote": quote if yes else ""}


def coding(broad=True, fault=False, seen=True, missing=True) -> dict:
    return {"named_broad": answer(broad, "R03 is too broad"),
            "damaged_fault": answer(fault, "R05 should cover it"),
            "damaged_seen": answer(seen, "R05"),
            "missing": answer(missing, "no rule covers it")}


TEXT = "Here R03 is too broad. And R05 should cover it, says R05. So no rule covers  it."


class TestTheDraw(unittest.TestCase):

    def test_seeded_sorted_and_the_same_twice(self):
        ids = [f"each_near/{r}/0.0.1" for r in range(12)] + ["smoke/1/0.0.1"]
        a, b = X.draw(ids, 5, 7), X.draw(list(reversed(ids)), 5, 7)
        self.assertEqual(a, b)
        self.assertEqual(a, sorted(a, key=X.id_key))
        self.assertEqual(len(X.draw(ids, 99, 7)), len(ids))
        self.assertLess(X.id_key("smoke/9/0.0.1"), X.id_key("tens_unseen/0/0.0.1"))
        self.assertLess(X.id_key("each_near/2/0.0.1"), X.id_key("each_near/10/0.0.1"))

    def test_the_population_is_n3s(self):
        rec = {"runs": [{"session": "each_near", "run": 0, "events": [
            {**nest_event("cut"), "ask": 0, "round": 0, "n": 1},
            {**nest_event("wide"), "ask": 1, "round": 0, "n": 1},
            {**nest_event("queue"), "ask": 2, "round": 0, "n": 1, "made": False},
            {**nest_event("queue"), "ask": 3, "round": 0, "n": 1, "form": "widen"}]}]}
        self.assertEqual(list(X.hand_population(rec, ("each_near",))), ["each_near/0/0.0.1"])
        self.assertEqual(X.hand_population(rec, ("each_unseen",)), {})


class TestTheCodebookAtANest(unittest.TestCase):

    def test_named_and_damaged(self):
        self.assertEqual(X.codebook(nest_event("cut", ("broad",), ("narrow",))),
                         {"named_broad": True, "damaged_fault": True})
        self.assertEqual(X.codebook(nest_event("queue", (), ("narrow",))),
                         {"named_broad": False, "damaged_fault": False})
        self.assertEqual(X.codebook(nest_event("queue", ("narrow",), ("queue",))),
                         {"named_broad": False, "damaged_fault": True})


class TestTheGateOnTheCodes(unittest.TestCase):

    def codes(self):
        return {"protocol": X.digest(X.PROTOCOL), "sample": ["a/0/0.0.1"],
                "codings": {"a/0/0.0.1": [coding(), coding(fault=True)]}}

    def bad(self, codes):
        return X.gate_codes(codes, ["a/0/0.0.1"], {"a/0/0.0.1": TEXT})

    def test_passing(self):
        self.assertEqual(self.bad(self.codes()), [])

    def test_whitespace_aside(self):
        c = self.codes()
        c["codings"]["a/0/0.0.1"][0]["missing"]["quote"] = "no  rule\ncovers it"
        self.assertEqual(self.bad(c), [])

    def test_failing_on_each_condition(self):
        self.assertEqual(X.gate_codes(None, [], {}), ["no hand codes"])
        changes = [
            lambda c: c.update(protocol="another"),
            lambda c: c.update(sample=["b/0/0.0.1"]),
            lambda c: c["codings"]["a/0/0.0.1"].pop(),
            lambda c: c["codings"]["a/0/0.0.1"][0]["missing"].update(answer="maybe"),
            lambda c: c["codings"]["a/0/0.0.1"][0]["damaged_fault"].update(quote="R05"),
            lambda c: c["codings"]["a/0/0.0.1"][0]["named_broad"].update(quote=""),
            lambda c: c["codings"]["a/0/0.0.1"][0]["named_broad"].update(quote="x" * 301),
            lambda c: c["codings"]["a/0/0.0.1"][1]["named_broad"].update(quote="R03 is narrow"),
        ]
        for change in changes:
            c = self.codes()
            change(c)
            self.assertTrue(self.bad(c), change)


def hand(nests: list[tuple[str, dict, list[dict]]]) -> dict:
    events = {nid: e for nid, e, _ in nests}
    codes = {"codings": {nid: cs for nid, _, cs in nests}}
    return X.hand_tally([nid for nid, _, _ in nests], events, codes)


class TestTheSecondClauses(unittest.TestCase):

    def four(self):
        return hand([(f"each_near/{k}/0.0.1", nest_event("cut", ("broad",)), [coding(), coding()])
                     for k in range(4)])

    def holds(self, t):
        return {c["clause"]: c["holds"] for c in X.hand_clauses(t)}

    def test_every_clause_holding(self):
        self.assertTrue(all(self.holds(self.four()).values()))

    def test_recall_and_precision(self):
        nests = [(f"each_near/{k}/0.0.1", nest_event("cut", ("broad",) if k else ()),
                  [coding(), coding()]) for k in range(4)]
        t = hand(nests)
        self.assertEqual((t["codings"][0]["named_broad_recall"],
                          t["codings"][0]["named_broad_precision"]), (F(3, 4), F(1)))
        self.assertTrue(self.holds(t)["H1"])
        nests[1] = (nests[1][0], nest_event("cut", ()), nests[1][2])
        self.assertFalse(self.holds(hand(nests))["H1"])

    def test_h4_and_h5_at_their_edges(self):
        nests = [(f"each_near/{k}/0.0.1", nest_event("cut"),
                  [coding(fault=k == 0), coding(fault=k == 0)]) for k in range(4)]
        self.assertTrue(self.holds(hand(nests))["H4"])
        nests[1] = (nests[1][0], nests[1][1], [coding(fault=True), coding()])
        t = hand(nests)
        self.assertFalse(self.holds(t)["H4"])
        self.assertEqual(t["agreement"]["damaged_fault"], F(3, 4))
        self.assertTrue(self.holds(t)["H5"])

    def test_h3_and_h6_at_their_edges(self):
        nests = [(f"each_near/{k}/0.0.1", nest_event("cut"),
                  [coding(broad=k < 2, missing=k < 2)] * 2) for k in range(4)]
        found = self.holds(hand(nests))
        self.assertTrue(found["H3"] and found["H6"])
        nests[0] = (nests[0][0], nests[0][1], [coding(broad=False, missing=False)] * 2)
        found = self.holds(hand(nests))
        self.assertFalse(found["H3"] or found["H6"])

    def test_without_material_fails(self):
        nests = [(f"each_near/{k}/0.0.1", nest_event("cut", ()),
                  [coding(broad=False)] * 2) for k in range(4)]
        found = self.holds(hand(nests))
        self.assertFalse(found["H1"] or found["H2"])

    def test_by_group(self):
        nests = [("each_near/0/0.0.1", nest_event("cut"), [coding()] * 2),
                 ("tens_near/0/0.0.1", nest_event("queue"), [coding(missing=False)] * 2)]
        g = X.by_group(hand(nests))
        self.assertEqual((g["each"]["nests"], g["tens"]["nests"], g["queue"]["nests"]), (1, 1, 1))
        self.assertEqual(g["tens"]["missing"], [F(0), F(0)])


class TestGatheringTheCodes(unittest.TestCase):
    """`assemble` and `--codes`, on a directory written by hand."""

    IDS = ["a/0/0.0.1", "a/1/0.0.1"]

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.src = Path(self._tmp.name) / "src"
        for c in ("1", "2"):
            (self.src / c).mkdir(parents=True)
            for nid in self.IDS:
                (self.src / c / (nid.replace("/", "_") + ".json")).write_text(
                    json.dumps({"nest": nid, **coding(fault=c == "2")}))
        (self.src / "brief.txt").write_text("Read {SHEETS} as reader {CODING}.\n" + X.PROTOCOL)
        (self.src / "batches.json").write_text(json.dumps([self.IDS]))

    def test_it_gathers_what_passes_the_gate(self):
        block = X.assemble(self.src, self.IDS, "held_out")
        self.assertEqual(X.gate_codes(block, self.IDS, {n: TEXT for n in self.IDS}), [])
        self.assertEqual((block["seed"], block["coded_by"]),
                         (X.SAMPLE_SEED, X.CODED_BY["held_out"]))
        self.assertEqual(block["codings"]["a/1/0.0.1"][1]["damaged_fault"]["answer"], "yes")
        self.assertEqual(X.assemble(self.src, self.IDS, "pilot")["seed"], X.SAMPLE_SEED + 1)

    def test_a_file_of_another_nest_is_not_gathered(self):
        f = self.src / "2" / "a_1_0.0.1.json"
        f.write_text(json.dumps({"nest": "a/0/0.0.1", **coding()}))
        block = X.assemble(self.src, self.IDS, "held_out")
        self.assertEqual(len(block["codings"]["a/1/0.0.1"]), 1)
        self.assertIn("a/1/0.0.1: 1 codings",
                      X.gate_codes(block, self.IDS, {n: TEXT for n in self.IDS}))

    def test_it_refuses_a_brief_or_batches_that_do_not_fit(self):
        (self.src / "batches.json").write_text(json.dumps([self.IDS[:1]]))
        with self.assertRaises(ValueError):
            X.assemble(self.src, self.IDS, "held_out")
        (self.src / "batches.json").write_text(json.dumps([self.IDS]))
        (self.src / "brief.txt").write_text("Read {SHEETS} as reader {CODING}.\n")
        with self.assertRaises(ValueError):
            X.assemble(self.src, self.IDS, "held_out")

    def run_main(self, dest):
        signed = mock.patch.object(X.plan, "refuse_unsigned", return_value={})
        with signed, mock.patch.object(X, "HAND_CODES", dest), \
                mock.patch.object(X, "sample_ids", return_value=self.IDS), \
                mock.patch.object(X, "reasonings_of", return_value={n: TEXT for n in self.IDS}), \
                mock.patch.object(X, "read_all") as reading, \
                contextlib.redirect_stdout(io.StringIO()):
            X.main(["--codes", str(self.src)])
            reading.assert_not_called()

    def test_main_writes_the_block_once_with_its_environment(self):
        dest = Path(self._tmp.name) / "hand_codes.json"
        self.run_main(dest)
        written = json.loads(dest.read_text())
        self.assertIn("_env", written)
        self.assertEqual(written["sample"], self.IDS)
        with self.assertRaises(SystemExit):
            self.run_main(dest)

    def test_main_refuses_codes_the_gate_refuses(self):
        (self.src / "1" / "a_0_0.0.1.json").write_text(
            json.dumps({"nest": "a/0/0.0.1", **coding(), "missing": answer(True, "not here")}))
        dest = Path(self._tmp.name) / "hand_codes.json"
        with self.assertRaises(SystemExit):
            self.run_main(dest)
        self.assertFalse(dest.exists())


# ---------------------------------------------------------------------------
# The records
# ---------------------------------------------------------------------------

class TestTheSmokeRun(unittest.TestCase):
    """The first reading's development set's first part, read whole. No figure."""

    @classmethod
    def setUpClass(cls):
        here = score.arrived()
        cls.read = {"smoke": [X.read_one("smoke", i, here) for i in range(4)]}
        cls.closed = json.loads(X.READINGS.read_text())

    def test_its_parts_give_back_the_record(self):
        self.assertEqual(X.gate_late(self.read, self.closed), [])

    def test_the_clauses_read_it(self):
        self.assertEqual(len(X.late_clauses(X.late_tally(self.read, ("smoke",)))), 5)


class TestThePilot(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.closed = json.loads(X.READINGS.read_text())
        cls.ids = X.pilot_ids(cls.closed)

    @unittest.skipUnless(X.HAND_PILOT.exists(), "the pilot's codes are committed after the "
                                                 "module that writes them")
    def test_its_codes_pass_the_gate(self):
        pilot = json.loads(X.HAND_PILOT.read_text())
        self.assertIn("_env", pilot)
        self.assertEqual(pilot["brief_sha256"], X.digest(pilot["brief"]))
        self.assertEqual(pilot["sample"], self.ids)
        self.assertEqual(X.gate_codes(pilot, self.ids, X.reasonings_of(self.ids)), [])

    def test_a_sheet_holds_nothing_of_the_codebook(self):
        nid = self.ids[0]
        pop = X.hand_population(self.closed, X.HAND_DEVELOPMENT)
        _, run, _ = nid.split("/")
        got = X._sheets_one(("tens_unseen", int(run), [nid], {nid: pop[nid]}))[nid]
        self.assertTrue(got.startswith(f"SHEET {nid}\n"))
        for part in ("\nNAMED: R", "\nDAMAGED: R", "\nCHANGE (", "\nPROMPT\n[user]\n",
                     "\nREASONING\n"):
            self.assertIn(part, got)
        reasoning = X.reasoning_of(X.session_record("tens_unseen"), nid)
        self.assertTrue(got.endswith(reasoning + "\n"))
        for word in ("said_named", "said_damaged", "codebook", '"note"'):
            self.assertNotIn(word, got.split("\nPROMPT\n")[0])
        self.assertEqual(loop.play.__qualname__, "play")


class TestTheRecord(unittest.TestCase):

    def test_constants(self):
        self.assertEqual(X.LATE_DEVELOPMENT, ("smoke", "tens_unseen", "each_unseen"))
        self.assertEqual(X.LATE_HELD_OUT, ("tens_near", "tens_project", "each_near",
                                           "each_project"))
        self.assertEqual((X.HAND_DEVELOPMENT, X.HAND_HELD_OUT), (R.DEVELOPMENT, R.HELD_OUT))
        self.assertEqual(X.BINS, (F(0), F(1, 20), F(1, 4), F(1), F(4)))
        self.assertEqual((X.L1_LINE, X.L3_TOLERANCE), (F(1, 2), F(1, 20)))
        self.assertEqual((X.H1_LINE, X.H2_LINE, X.H3_LINE, X.H4_LINE, X.H5_LINE, X.H6_LINE),
                         (F(3, 4), F(3, 4), F(1, 2), F(1, 4), F(3, 4), F(1, 2)))
        self.assertEqual((X.SAMPLE_SEED, X.SAMPLE_SIZE, X.PILOT_SIZE, X.CODINGS, X.QUOTE_MOST),
                         (20261223, 16, 4, 2, 300))
        self.assertEqual(X.QUESTIONS, ("named_broad", "damaged_fault", "damaged_seen", "missing"))
        self.assertEqual(sorted(X.CODED_BY), ["held_out", "pilot"])
        self.assertEqual(str(X.RECORD), "results_model_edit/missed.json")
        self.assertEqual(str(X.HAND_CODES), "results_model_edit/hand_codes.json")
        self.assertEqual(str(X.HAND_PILOT), "results_model_edit/hand_pilot.json")

    def test_the_protocol_is_frozen(self):
        self.assertEqual(X.digest(X.PROTOCOL),
                         "3ec22d585ffcd3e5cd250d4f615ff800bc405293240ff79559df2f8363a2fb8e")

    def test_it_is_post_run(self):
        self.assertTrue(X.PROVENANCE.startswith("POST-RUN"))
        self.assertIn("committed before either reading ran", X.PROVENANCE)
        self.assertIn("WHAT IS EXPECTED, WRITTEN BEFORE THE READING", X.__doc__)

    def test_it_refuses_before_reading_or_writing(self):
        with mock.patch.object(X.plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(X, "read_all") as reading, \
                mock.patch.object(X, "sheets") as sheeting:
            with self.assertRaises(SystemExit):
                X.main([])
            for flag in ("--sheets", "--pilot-sheets", "--codes", "--pilot-codes"):
                with self.assertRaises(SystemExit):
                    X.main([flag, "nowhere"])
            reading.assert_not_called()
            sheeting.assert_not_called()


if __name__ == "__main__":
    unittest.main()
