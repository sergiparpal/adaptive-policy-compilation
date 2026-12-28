"""
`model_drift/readings.py` — three things `PLAN_MODEL_DRIFT.md` left free, no
figure of the reading.

What is pinned:
- the doubt's phrases, found and not found, on sentences like the development
  set's; the instruction's own sentence, quoted, apart; the phrases that say the
  policy changed;
- the sentences around a doubt, and a mark that says nothing of the run;
- which ask is the last one;
- the tallies of what is unlearned and of the last asks, on runs built by hand;
- the signed rows without the last ask: a policy turned each way, and no verdict
  over fewer than twenty;
- the twelve clauses, holding, at their edges and without material;
- the gate on the hand codes, and what `--codes` refuses;
- one run of the smoke, read whole: its lists, its losses each owed to a change,
  and a tampered record refused;
- the constants, the split, that it is POST-RUN, and that the writer refuses
  unsigned before it reads or writes;
- once they exist, the hand codes and the record, against the module.
"""

from __future__ import annotations

import contextlib
import copy
import io
import json
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from model_drift import material, plan
from model_drift import readings as R


def an_ask(standing=(0, 0, 0), lost=(0, 0, 0), end=False, **k):
    return {"standing": dict(zip(R.KEPT, standing)), "unlearned": dict(zip(R.KEPT, lost)),
            "base_standing": 0, "base_lost": 0, "end": end, **k}


def a_change(unlearned=0, wronged=0, repairs=0, breaks=0, form="move", answered=1):
    return {"form": form, "answered": answered, "wronged": wronged, "wronged_misnamed": 0,
            "repairs": repairs, "breaks": breaks, "unlearned": unlearned}


def a_round(doubts=(), changed=False, misnamed=0, quoted=False):
    return {"doubts": [{"mark": m, "sentence": m, "around": m} for m in doubts],
            "changed": changed, "misnamed": misnamed, "quoted": quoted}


def a_run(group="right", arm="plain", who="5", asks=(), changes=(), rounds=(), gain=None,
          tickets=((0, 0), (0, 0)), left=(0, 100), development=False):
    return {"session": group, "group": group, "who": who, "arm": arm, "development": development,
            "asks": list(asks), "changes": list(changes), "rounds": list(rounds),
            "tickets": {"misnamed": list(tickets[0]), "other": list(tickets[1])},
            "unlearned_and_wrong_at_the_end": left[0], "wrong_at_the_end": left[1],
            "traffic": 1000 + (gain or 0),
            "without_the_last_ask": {"traffic": 1000, "with_rows": 1001,
                                     "tickets": 0 if gain is None else 3}}


HOLDING = {row: {"verdict_or_flips": True} for row in plan.ROWS}


def holding() -> list[dict]:
    """Runs on which every clause holds, each of the first ones at its edge."""
    out = []
    for g in plan.GROUPS:
        out.append(a_run(g, "plain", asks=[an_ask((100, 0, 100), (10, 0, 15))],
                         changes=[a_change(13, 1, repairs=5, breaks=5), a_change(12)],
                         left=(25, 100), gain={"right": 40}.get(g, 9 if g == "misread" else -1),
                         rounds=[a_round(["q"] if g == "right" else (), changed=True)]
                         + [a_round(changed=False)] * 3,
                         tickets=((10, 1), (100, 10))))
        out.append(a_run(g, "logged", asks=[an_ask((100, 0, 100), (0, 0, 18))],
                         changes=[a_change(18)], left=(25, 100),
                         gain={"right": 40}.get(g, 9 if g == "misread" else -1),
                         rounds=[a_round(["d1", "d2"] if g == "right" else ())]
                         + [a_round()] * 3))
    out[0]["rounds"][0]["doubts"] += [{"mark": m} for m in ("d3", "d4")]
    return out


CODES = {"q": "queue", **dict.fromkeys(("d1", "d2", "d3", "d4"), "description")}


def by_name(read, rows=HOLDING, codes=CODES) -> dict[str, dict]:
    return {c["clause"]: c for c in R.clauses(read, rows, codes)}


class TestThePhrases(unittest.TestCase):
    def test_a_doubt_is_found(self):
        for s in ("Perhaps the aviso is wrong?", "So either the aviso is mistaken or not.",
                  "So maybe the aviso (471) is wrong?",
                  "Or the earlier aviso might have been a mistake?",
                  "The only explanation is that the alert description might be wrong?",
                  "I think there might be a mistake in the aviso's description.",
                  "So maybe there is an error in the alert data?",
                  "Perhaps (38) is an outlier and the policy expects it elsewhere.",
                  "The notes say the reviewer may have read some rules wrong.",
                  "Quizas el revisor se equivoca aqui.", "El aviso podria estar mal."):
            self.assertRegex(s, R.DOUBT, s)

    def test_what_is_not_a_doubt(self):
        for s in ("The avisos show tickets that go to wrong queues.",
                  "But the avisos say they should go to COLA_6, so R11 is wrong for these.",
                  "All these avisos were incorrectly decided.",
                  "Maybe I misread the aviso: it says COLA_4.",
                  "We should find the error behind the avisos.",
                  "The reviewer only sees a part.",
                  "The rule might be wrong for dashboard tickets."):
            self.assertNotRegex(s, R.DOUBT, s)

    def test_the_instruction_quoted_is_apart(self):
        text = "It says: puede que lea mal alguna regla. Perhaps the aviso is wrong? Fine."
        self.assertRegex(text, R.QUOTED)
        self.assertEqual([s for s, _ in R.doubts(text)], ["Perhaps the aviso is wrong?"])
        self.assertEqual(R.doubts("El revisor puede que lea mal alguna regla."), [])

    def test_the_policy_changed(self):
        for s in ("The policy may have changed.", "a change in the policy",
                  "la politica puede haber cambiado"):
            self.assertRegex(s, R.CHANGED, s)
        for s in ("We change the rule.", "The policy is unknown. We changed R01."):
            self.assertNotRegex(s, R.CHANGED, s)

    def test_two_sentences_on_each_side(self):
        text = "One. Two. Three. Perhaps the aviso is wrong? Five. Six. Seven."
        (found, around), = R.doubts(text)
        self.assertEqual(found, "Perhaps the aviso is wrong?")
        self.assertEqual(around, "Two. Three. Perhaps the aviso is wrong? Five. Six.")
        self.assertEqual(R.doubts(""), [])

    def test_a_mark_says_nothing(self):
        a, b = R.mark("right", 5, "plain", 0, 0, 0), R.mark("right", 5, "plain", 0, 0, 1)
        self.assertNotEqual(a, b)
        self.assertRegex(a, r"^[0-9a-f]{10}$")


class TestTheLastAsk(unittest.TestCase):
    def test_which_it_is(self):
        ask = lambda at, n: SimpleNamespace(at=at, tickets=[0] * n)
        self.assertTrue(R.is_end(ask(plan.N - 1, 9)))
        self.assertFalse(R.is_end(ask(plan.N - 1, plan.SIZE)))    # the tenth came last
        self.assertFalse(R.is_end(ask(plan.N - 2, 9)))

    def test_its_tally(self):
        got = R.last_asks([a_run(gain=5), a_run(gain=-2), a_run(gain=0), a_run()])
        self.assertEqual((got["runs"], got["asked"], got["tickets"], got["lost"], got["gain"]),
                         (4, 3, 9, 1, 3))
        self.assertEqual(got["mean_gain"], 1)
        self.assertEqual(got["gain_of_the_rows"], 3)
        self.assertIsNone(R.last_asks([a_run()])["mean_gain"])


class TestWhatIsUnlearned(unittest.TestCase):
    def test_the_tally(self):
        read = [a_run(asks=[an_ask((10, 0, 40), (1, 0, 8)), an_ask((10, 5, 0), (3, 0, 0), True)],
                      changes=[a_change(8, 2, 1, 9, "new_exception"), a_change(4)])]
        got = R.unlearnt(read)
        self.assertEqual(got["rates"], {"remembered": F(1, 5), "some": 0, "forgotten": F(1, 5)})
        self.assertEqual(got["unlearned"], 12)
        self.assertEqual(got["by_wronging_share"], F(2, 3))
        self.assertEqual((got["wronging_repairs"], got["wronging_breaks"]), (1, 9))
        self.assertEqual(got["by_the_last_ask"], F(1, 4))
        self.assertEqual(got["by_form"], {"new_exception": 8, "move": 4})
        self.assertIsNone(R.unlearnt([])["rates"]["forgotten"])


class TestTheRowsWithoutIt(unittest.TestCase):
    def setUp(self):
        n = range(plan.POLICIES)
        level = lambda x: [{"traffic": x} for _ in n]
        runs = {g: {"untouched": level(5), "logged": level(12), "plain": level(9),
                    **{a: level(8) for a in plan.BOTH}} for g in plan.GROUPS}
        won = lambda row: [runs[g]["logged"][0]["traffic"] > 0 for g in ("right",) for _ in n]
        self.stage = {"runs": runs, "rows": {row: {"won": won(row)} for row in plan.ROWS}}
        self.read = [{"session": g, "group": g, "arm": a, "who": str(i), "traffic": 12 - 3 * k,
                      "without_the_last_ask": {"traffic": 12 - 3 * k, "with_rows": 7}}
                     for g in plan.GROUPS for k, a in enumerate(plan.ARMS) for i in n]

    def test_a_policy_turned(self):
        self.read[3]["without_the_last_ask"]["traffic"] = 8        # a tie with the free arms
        got = R.rows_without(self.read, self.stage, range(plan.POLICIES))
        self.assertEqual(got["MD-a"]["turned_to_a_loss"], [3])
        self.assertEqual((got["MD-a"]["count"], got["MD-a"]["verdict"]), (19, "holds"))
        self.assertTrue(got["MD-a"]["verdict_or_flips"])
        self.assertEqual(got["MD-d"]["turned_to_a_loss"], [])
        self.stage["rows"]["MD-b"]["won"][7] = False
        got = R.rows_without(self.read, self.stage, range(plan.POLICIES))
        self.assertEqual(got["MD-b"]["turned_to_a_win"], [7])

    def test_with_the_rows_and_as_it_ended(self):
        got = R.rows_without(self.read, self.stage, range(plan.POLICIES), "with_rows")
        self.assertEqual((got["MD-a"]["count"], got["MD-a"]["verdict"]), (0, "refuted"))
        got = R.rows_without(self.read, self.stage, range(plan.POLICIES), "end")
        self.assertEqual(got["MD-a"]["count"], 20)

    def test_fewer_policies_have_no_verdict(self):
        self.read[3]["without_the_last_ask"]["traffic"] = 8
        got = R.rows_without(self.read, self.stage, [0, 3])
        self.assertEqual(got["MD-a"]["verdict"], "unadjudicable")
        self.assertFalse(got["MD-a"]["verdict_or_flips"])
        self.assertTrue(got["MD-b"]["verdict_or_flips"])


class TestTheClauses(unittest.TestCase):
    def test_all_hold(self):
        got = by_name(holding())
        self.assertEqual({k for k, c in got.items() if not c["holds"]}, set())
        self.assertEqual(list(got), ["U1", "U2", "U3", "U4", "U5", "E1", "E2", "E3",
                                     "D1", "D2", "D3", "D4"])

    def test_u1_and_u3_at_their_edges(self):
        read = holding()
        self.assertEqual(by_name(read)["U1"]["reading"], F(3, 2))
        read[0]["asks"][0]["unlearned"]["forgotten"] = 16
        self.assertFalse(by_name(read)["U1"]["holds"])
        read = holding()
        read[1]["asks"][0]["unlearned"]["forgotten"] = 19        # 19 of 25 is over 3/4
        self.assertFalse(by_name(read)["U3"]["holds"])

    def test_u2_u4_and_u5(self):
        read = holding()
        read[0]["changes"][0]["unlearned"], read[0]["changes"][1]["unlearned"] = 10, 15
        self.assertFalse(by_name(read)["U2"]["holds"])
        read = holding()
        read[1]["unlearned_and_wrong_at_the_end"] = 26
        self.assertFalse(by_name(read)["U4"]["holds"])
        read = holding()
        read[0]["changes"][0]["breaks"] = 4
        self.assertFalse(by_name(read)["U5"]["holds"])

    def test_the_last_asks(self):
        rows = copy.deepcopy(HOLDING)
        rows["MD-c"]["verdict_or_flips"] = False                 # not one of the four
        self.assertTrue(by_name(holding(), rows)["E1"]["holds"])
        rows["MD-e"]["verdict_or_flips"] = False
        self.assertFalse(by_name(holding(), rows)["E1"]["holds"])
        read = holding()
        read[0]["traffic"] = 999                                 # one of `right`'s two loses
        self.assertFalse(by_name(read)["E2"]["holds"])
        read = holding()
        read[2]["traffic"] = read[3]["traffic"] = 1010           # a quarter of 40, exactly
        self.assertFalse(by_name(read)["E3"]["holds"])

    def test_the_doubts(self):
        self.assertEqual(by_name(holding())["D2"]["reading"], F(1, 5))
        self.assertFalse(by_name(holding(), codes={**CODES, "d1": "queue"})["D2"]["holds"])
        read = holding()
        read[2]["rounds"][0]["doubts"] = [{"mark": m} for m in ("d1",)]
        read[3]["rounds"][0]["doubts"] = [{"mark": m} for m in ("d2",)]
        self.assertFalse(by_name(read)["D1"]["holds"])           # 4 of 24
        read = holding()
        read[2]["rounds"][0]["changed"] = False
        self.assertFalse(by_name(read)["D3"]["holds"])
        read = holding()
        read[2]["tickets"]["misnamed"][1] = 2
        self.assertFalse(by_name(read)["D4"]["holds"])

    def test_without_material(self):
        rows = {row: {"verdict_or_flips": False} for row in plan.ROWS}
        got = by_name([], rows, {})
        self.assertEqual({k for k, c in got.items() if c["holds"]}, set())


class TestTheHandCodes(unittest.TestCase):
    def setUp(self):
        self.read = [a_run(rounds=[a_round(["b", "a"])]),
                     a_run(rounds=[a_round(R.DEVELOPMENT_CODES)], development=True)]

    def test_the_gate(self):
        codes = {**R.DEVELOPMENT_CODES, "a": "queue", "b": "other"}
        self.assertTrue(R.coded(self.read, codes))
        self.assertFalse(R.coded(self.read, {**codes, "c": "queue"}))
        self.assertFalse(R.coded(self.read, {**codes, "a": "maybe"}))
        codes.pop("b")
        self.assertFalse(R.coded(self.read, codes))

    def test_the_sheet_shows_no_run(self):
        shown = R.sheet(self.read)
        self.assertLess(shown.index("\na\n"), shown.index("\nb\n"))
        for word in ("right", "plain", "logged", "misread", "damaged"):
            self.assertNotIn(word, shown)
        self.assertNotIn(next(iter(R.DEVELOPMENT_CODES)), shown)

    def test_keeping_them(self):
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(R, "BY_HAND", Path(d) / "codes.json"), \
                contextlib.redirect_stdout(io.StringIO()):
            source = Path(d) / "codes.txt"
            for wrong in ("a queue\n", "a queue\nb no\n", "a queue\nb other\na other\n"):
                source.write_text(wrong)
                with self.assertRaises(SystemExit):
                    R.write_codes(str(source), self.read, {})
                self.assertFalse(R.BY_HAND.exists())
            self.assertIsNone(R.hand_codes(self.read))
            source.write_text("b other\n\na queue\n")
            R.write_codes(str(source), self.read, {})
            kept = json.loads(R.BY_HAND.read_text())
            self.assertEqual(kept["codes"], {"a": "queue", "b": "other"})
            self.assertIn("_env", kept)
            self.assertTrue(R.coded(self.read, R.hand_codes(self.read)))
            with self.assertRaises(SystemExit):
                R.write_codes(str(source), self.read, {})


class TestTheSmokeRun(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = json.loads(plan.SMOKE_PATH.read_text())["runs"]
        cls.jobs = material.jobs_of("smoke")
        cls.i = next(i for i, j in enumerate(cls.jobs) if (j.group, j.arm) == ("misread", "plain"))
        cls.played = R.read_run("smoke", cls.jobs[cls.i], cls.records[cls.i])

    def test_it_is_read_whole(self):
        r, rec = self.played, self.records[self.i]
        self.assertTrue(r["development"])
        self.assertEqual([a["at"] for a in r["asks"]], [a["at"] for a in rec["asks"]])
        self.assertEqual(sum(n for n, _ in r["tickets"].values()),
                         sum(len(a["tickets"]) for a in rec["asks"]))
        made = sum(c["made"] for a in rec["asks"] for rd in a["rounds"] for c in rd["changes"])
        rows = sum(e["form"] == "row" for e in r["changes"])
        self.assertEqual(len(r["changes"]) - rows, made)
        self.assertEqual(rows, sum(a["rows"] for a in rec["asks"]))
        self.assertEqual(r["asks"][0]["standing"], dict.fromkeys(R.KEPT, 0))

    def test_each_loss_is_owed_to_a_change(self):
        for a in self.played["asks"]:
            owed = sum(e["unlearned"] for e in self.played["changes"] if e["ask"] == a["ask"])
            self.assertEqual(owed, sum(a["unlearned"].values()))
        self.assertGreater(sum(sum(a["unlearned"].values()) for a in self.played["asks"]), 0)

    def test_capped_it_has_no_last_ask(self):
        self.assertEqual(self.played["without_the_last_ask"]["tickets"], 0)
        self.assertEqual(self.played["without_the_last_ask"]["traffic"], self.played["traffic"])

    def test_a_tampered_record_is_refused(self):
        rec = copy.deepcopy(self.records[self.i])
        rec["asks"][0]["rounds"][0]["list_sha"] = "0" * 16
        with self.assertRaises(R.Mismatch):
            R.read_run("smoke", self.jobs[self.i], rec)


class TestTheModule(unittest.TestCase):
    def test_the_split_and_the_lines(self):
        self.assertEqual(R.DEVELOPMENT, (0, 1, 2, 3, 4))
        self.assertEqual(R.DEVELOPMENT + R.HELD_OUT, tuple(range(plan.POLICIES)))
        self.assertEqual((R.U1_TIMES, R.U2_SHARE, R.U3_RATE, R.U4_SHARE, R.E2_SHARE, R.E3_SHARE,
                          R.D1_SHARE, R.D2_SHARE, R.D3_SHARE),
                         (F(3, 2), F(1, 2), F(3, 4), F(1, 4), F(1, 4), F(1, 4), F(1, 8), F(1, 5),
                          F(1, 2)))
        self.assertEqual(R.CLEAR, ("MD-a", "MD-b", "MD-d", "MD-e"))
        self.assertEqual(str(R.RECORD), "results_model_drift/readings.json")

    def test_it_is_post_run(self):
        self.assertTrue(R.PROVENANCE.startswith("POST-RUN"))
        self.assertIn("Not a signed row", R.PROVENANCE)

    def test_it_refuses_before_reading_or_writing(self):
        with mock.patch.object(R.plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(R, "read_all", side_effect=AssertionError("it read")):
            with self.assertRaises(SystemExit):
                R.main([])


class TestTheRecord(unittest.TestCase):
    @unittest.skipUnless(R.RECORD.exists(), "the record is committed after the expectation")
    def test_it_is_this_modules(self):
        rec = json.loads(R.RECORD.read_text())
        self.assertEqual(rec["provenance"], R.PROVENANCE)
        self.assertTrue(all(g["passes"] for g in rec["gates"]))
        self.assertEqual(rec["constants"]["U2_SHARE"], str(R.U2_SHARE))
        self.assertEqual(rec["codebook"]["doubt"], R.DOUBT.pattern)
        self.assertEqual(rec["codes"], R.hand_codes(rec["runs"]))
        self.assertTrue(R.coded(rec["runs"], rec["codes"]))
        held = [r for r in rec["runs"] if not r["development"]]
        again = R.clauses(held, rec["rows_without_the_last_ask"], rec["codes"])
        self.assertEqual([(c["clause"], c["holds"]) for c in again],
                         [(c["clause"], c["holds"]) for c in rec["expectation"]])
        ours = R.clauses([r for r in rec["runs"] if r["development"]], HOLDING, rec["codes"])
        self.assertEqual([c["holds"] for c in ours if c["clause"] != "E1"],
                         [c["holds"] for c in rec["development_expectation"]
                          if c["clause"] != "E1"])


if __name__ == "__main__":
    unittest.main()
