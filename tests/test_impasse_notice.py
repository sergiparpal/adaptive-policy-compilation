"""
`impasse/notice.py` — the POST-RUN reading of the notice's first calls, prompt
by prompt. No figure of the reading.

What is pinned:
- a loop's first call carrying `i` at a v1n impasse and `v` everywhere else;
- the asks' messages the loop's on real tickets, and a first call that is not
  refused; one request kept by every session and run, and a request that
  differs or lacks a key refused;
- an answer's kind, and the five codes on texts and drafts built by hand;
- the asks' share at the loop's tickets weighing each of the loop's draws by its
  prompt's share, and a draw whose prompt was never asked left out of both
  sides;
- the prompts drawn twice or more, and how many drew one kind every time;
- C1 to C4 and D1 to D4 at their edges, and clauses without value failing;
- the five gates, each failing on its own;
- added after the first run: the words of absence of an `ABSENT` span, of a
  condition or of the base; the reported errors ticket by ticket, a ticket one
  arm alone reported left out, and run by run; and the spans by arm and cause;
- that the record is POST-RUN, and the writer refuses unsigned before it reads
  or writes.
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path
from unittest import mock

from impasse import notice as NO
from impasse import plan
from impasse import protocol
from manual import instrument as MI
from whole import references

UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
WORLD = references._world()
CASES = MI.corpus()


def ans(source=NO.LOOP, arm="v1n", cause=plan.IMPASSE, ticket=1, gov="H29", k=NO.NOT_WHOLE,
        text=None, **codes):
    x = {"source": source, "where": "v1n_r1" if source == NO.LOOP else "pass1",
         "text": text or (NO.text_of(arm, cause) if source == NO.LOOP else NO.I_TEXT),
         "ticket": ticket, "governing": gov, "default": gov in plan.DEFAULTS,
         "class": "whole" if k == NO.WHOLE else "other", "kind": k,
         "codes": {c: bool(codes.get(c.lower())) for c in NO.CODES}}
    if source == NO.LOOP:
        x.update(arm=arm, cause=cause)
    return x


def ask(text, ticket, k, gov="H29"):
    return ans(NO.ASK, ticket=ticket, gov=gov, k=k, text=text)


def holding():
    loop = [ans(ticket=1, absent=True, inside=True, holds_none=True),
            ans(ticket=50, absent=True, inside=True, holds_none=True),
            ans(ticket=7, gov="H13", k=NO.WHOLE, absent=True),
            ans(ticket=7, gov="H13", k=NO.WHOLE, absent=True),
            ans(arm="v1c", ticket=7, gov="H13", k=NO.WHOLE, between=True),
            ans(arm="v1c", ticket=1, between=True),
            ans(arm="v1c", cause=plan.ERROR, ticket=257, gov="H05"),
            ans(cause=plan.ERROR, ticket=257, gov="H05")]
    asks = [ask("i", 1, NO.NOT_WHOLE), ask("i", 1, NO.NOT_WHOLE),
            ask("i", 50, NO.NOT_WHOLE), ask("i", 50, NO.NOT_WHOLE),
            ask("i", 7, NO.WHOLE, "H13"), ask("i", 7, NO.WHOLE, "H13"),
            ask("v", 7, NO.WHOLE, "H13"), ask("v", 7, NO.WHOLE, "H13"),
            ask("v", 1, NO.NOT_WHOLE), ask("v", 1, NO.NOT_WHOLE)]
    return loop, asks


class TestThePrompts(unittest.TestCase):

    def test_the_text_a_first_call_carries(self):
        self.assertEqual(NO.text_of("v1n", plan.IMPASSE), NO.I_TEXT)
        for arm, cause in (("v1c", plan.IMPASSE), ("v1n", plan.ERROR), ("v1n", plan.CONFLICT),
                           ("v1c", plan.ERROR)):
            with self.subTest(arm=arm, cause=cause):
                self.assertEqual(NO.text_of(arm, cause), NO.V_TEXT)

    def test_the_asks_are_the_loops_first_calls(self):
        self.assertTrue(NO.same_bytes([1, 44, 257], CASES))
        real = protocol.messages_for
        with mock.patch.object(NO.protocol, "messages_for",
                               side_effect=lambda c, impasse=False: real(c, impasse=not impasse)):
            self.assertFalse(NO.same_bytes([1], CASES))

    def test_one_request(self):
        req = {"model": "m", "temperature": 0, "settings": {"a": 1}, "provider": {"p": 1},
               "system_prompt": "s"}
        self.assertTrue(NO.same_request({"pass1": dict(req)}, {"v1c_r1": dict(req)}))
        self.assertFalse(NO.same_request({"pass1": dict(req)},
                                         {"v1c_r1": {**req, "temperature": 1}}))
        self.assertFalse(NO.same_request({"pass1": {**req, "provider": None}},
                                         {"v1c_r1": {**req, "provider": None}}))


class TestAnAnswer(unittest.TestCase):

    def test_the_kind(self):
        self.assertEqual(NO.kind("whole"), NO.WHOLE)
        self.assertEqual(NO.kind("cut_by_one"), NO.NOT_WHOLE)
        self.assertEqual(NO.kind("other"), NO.NOT_WHOLE)
        self.assertIsNone(NO.kind("wrong_queue"))
        self.assertIsNone(NO.kind("no_rule"))

    def test_the_codes(self):
        narrow = {"conditions": [{"attr": "customer_tier", "op": "eq", "value": "pro"},
                                 {"attr": "product", "op": "eq", "value": "mobile"},
                                 {"attr": "severity", "op": "eq", "value": 3}]}
        whole = {"conditions": [{"attr": "severity", "op": "gte", "value": 1}]}
        text = ("H29 is not present in the base. There is a conflict between H13 and H16. "
                "Our rule is a subset of H29.")
        got = NO.codes_of(text, "", narrow, "H29", WORLD)
        self.assertEqual(got, {"ABSENT": True, "BETWEEN": True, "INSIDE": True,
                               "CONTAINER": False, "HOLDS_NONE": True})
        got = NO.codes_of("So all rules are subsets of the catch-all.", "", whole, "H29", WORLD)
        self.assertEqual(got, {"ABSENT": False, "BETWEEN": False, "INSIDE": False,
                               "CONTAINER": True, "HOLDS_NONE": False})


class TestBesideTheAsks(unittest.TestCase):

    def test_each_draw_weighed_by_its_prompt(self):
        asks = [ask("i", 1, NO.WHOLE), ask("i", 1, NO.NOT_WHOLE),
                ask("i", 2, NO.NOT_WHOLE), ask("i", 2, NO.NOT_WHOLE)]
        loop = [ans(ticket=1, k=NO.WHOLE), ans(ticket=1), ans(ticket=1, k=NO.WHOLE),
                ans(ticket=2), ans(ticket=3, k=NO.WHOLE)]
        got = NO.beside_the_asks(loop, asks)
        self.assertEqual(got["draws"], 4)
        self.assertEqual(got["left_out"], 1)
        self.assertEqual(got["loop"], Fraction(1, 2))
        self.assertEqual(got["asks"], Fraction(3, 8))
        self.assertEqual(got["difference"], Fraction(1, 8))

    def test_nothing_asked(self):
        self.assertEqual(NO.beside_the_asks([ans()], [])["difference"], None)


class TestThePromptsDrawn(unittest.TestCase):

    def test_agreement(self):
        loop = [ans(ticket=1), ans(ticket=1), ans(ticket=2, k=NO.WHOLE), ans(ticket=3)]
        asks = [ask("i", 2, NO.NOT_WHOLE), ask("i", 4, NO.WHOLE)]
        ps = NO.prompts(loop, asks)
        self.assertEqual([(p["text"], p["ticket"]) for p in ps], [("i", 1), ("i", 2), ("i", 3)])
        self.assertEqual(NO.agreement(ps)["i"], {"prompts": 2, "one_kind": 1})


class TestTheExpectation(unittest.TestCase):

    def verdicts(self, loop, asks):
        return {c["clause"]: c["holds"] for c in NO.expectation(loop, asks)}

    def test_every_clause_holding(self):
        got = self.verdicts(*holding())
        self.assertEqual(sorted(got), ["C1", "C2", "C3", "C4", "D1", "D2", "D3", "D4"])
        self.assertTrue(all(got.values()), got)

    def test_c1(self):
        loop, asks = holding()
        asks[0] = ask("i", 1, NO.WHOLE)
        self.assertTrue(self.verdicts(loop, asks)["C1"])
        asks[1] = ask("i", 1, NO.WHOLE)
        self.assertFalse(self.verdicts(loop, asks)["C1"])
        loop, asks = holding()
        self.assertFalse(self.verdicts(loop, asks[1:])["C1"])      # three asks

    def test_c2_c3_c4(self):
        for n, want in ((1, True), (2, False)):
            loop = [ans(ticket=t, k=NO.WHOLE if t < n else NO.NOT_WHOLE) for t in range(5)]
            asks = [ask("i", t, NO.NOT_WHOLE) for t in range(5)]
            with self.subTest(c2=n):
                self.assertEqual(self.verdicts(loop, asks)["C2"], want)
        for n, want in ((1, True), (0, False)):
            loop = [ans(ticket=1, inside=n > 0), ans(ticket=50)]
            with self.subTest(c3=n):
                self.assertEqual(self.verdicts(loop, [])["C3"], want)
        for n, want in ((17, True), (16, False)):
            loop = [ans(ticket=i, holds_none=i < n) for i in range(20)]
            with self.subTest(c4=n):
                self.assertEqual(self.verdicts(loop, [])["C4"], want)

    def test_d1_d2(self):
        for n, want in ((9, True), (8, False)):
            loop = [ans(ticket=i, gov="H13", absent=i < n) for i in range(10)] \
                + [ans(arm="v1c", ticket=1)]
            with self.subTest(d1_v1n=n):
                self.assertEqual(self.verdicts(loop, [])["D1"], want)
        for n, want in ((13, True), (14, False)):
            loop = [ans(ticket=1, absent=True)] \
                + [ans(arm="v1c", ticket=i, absent=i < n) for i in range(20)]
            with self.subTest(d1_v1c=n):
                self.assertEqual(self.verdicts(loop, [])["D1"], want)
        for n, want in ((1, True), (0, False)):
            loop = [ans(ticket=1)] * 5 + [ans(arm="v1c", ticket=1, between=i < n)
                                          for i in range(5)]
            with self.subTest(d2=n):
                self.assertEqual(self.verdicts(loop, [])["D2"], want)

    def test_d3_d4(self):
        for n, want in ((1, True), (2, False)):
            loop = [ans(arm="v1c", cause=plan.ERROR, ticket=i, gov="H05", absent=i < n)
                    for i in range(10)] \
                + [ans(cause=plan.ERROR, ticket=i, gov="H05") for i in range(10)]
            with self.subTest(d3=n):
                self.assertEqual(self.verdicts(loop, [])["D3"], want)
        loop, asks = holding()
        for n, want in ((3, True), (4, False)):
            # v1n's twenty impasses, n whole, at prompts never written whole alone
            draws = [ans(ticket=100 + i, gov="H13", k=NO.WHOLE if i < n else NO.NOT_WHOLE)
                     for i in range(20)]
            alone = [ask("i", 100 + i, NO.NOT_WHOLE, "H13") for i in range(20)]
            v1c = [x for x in loop if x.get("arm") == "v1c"]
            with self.subTest(d4=n):
                self.assertEqual(self.verdicts(draws + v1c, alone + asks)["D4"], want)

    def test_clauses_without_value_fail(self):
        self.assertFalse(any(self.verdicts([], []).values()))

    def test_the_lines(self):
        self.assertEqual((NO.C1_MIN_ASKS, NO.C1_MAX_WHOLE, NO.C2_GAP, NO.C3_LINE, NO.C4_LINE,
                          NO.D1_V1N, NO.D1_V1C, NO.D2_GAP, NO.D3_GAP, NO.D4_GAP),
                         (4, 1, Fraction(1, 5), Fraction(1, 2), Fraction(17, 20),
                          Fraction(9, 10), Fraction(13, 20), Fraction(1, 5), Fraction(1, 10),
                          Fraction(3, 20)))


class TestTheGates(unittest.TestCase):

    KEYS = {"bytes": 1, "request": 1, "loop_classes": 2, "ask_classes": 2, "kept": 3,
            "codebooks": 4, "notice": 5}

    def test_every_gate_passing(self):
        got = NO.gates({k: True for k in self.KEYS})
        self.assertEqual([g["gate"] for g in got], [1, 2, 3, 4, 5])
        self.assertTrue(all(g["passes"] for g in got))

    def test_each_gate_failing(self):
        for k, g in self.KEYS.items():
            with self.subTest(fact=k):
                got = NO.gates({**{x: True for x in self.KEYS}, k: False})
                self.assertEqual([x["gate"] for x in got if not x["passes"]], [g])


class TestTheAddedPart(unittest.TestCase):
    """ADDED AFTER THE FIRST RUN: the reported errors, and what ABSENT matched."""

    def test_the_words_of_absence(self):
        for span, want in (("H18 does not have", NO.OF_A_CONDITION_NAME),
                           ("H03 doesn't include", NO.OF_A_CONDITION_NAME),
                           ("H13 lacks", NO.OF_A_CONDITION_NAME),
                           ("H29 is not present", NO.OF_THE_BASE),
                           ("H08 is missing", NO.OF_THE_BASE),
                           ("H28 is not in the base", NO.OF_THE_BASE),
                           (None, None)):
            with self.subTest(span=span):
                self.assertEqual(NO.absent_words(span), want)

    def test_the_errors_ticket_by_ticket(self):
        def err(arm, t, where, absent):
            x = ans(arm=arm, cause=plan.ERROR, ticket=t, gov="H18", absent=absent)
            x["where"] = where
            return x
        loop = [err("v1c", 5, "v1c_r1", False), err("v1c", 5, "v1c_r2", True),
                err("v1n", 5, "v1n_r1", True),
                err("v1c", 9, "v1c_r1", True), err("v1n", 9, "v1n_r1", True),
                err("v1n", 11, "v1n_r1", True)]                 # reported by v1n alone
        got = NO.errors_by_ticket(loop)
        self.assertEqual(got["tickets"], 2)
        a = got["ABSENT"]
        self.assertEqual(a["mean_v1n_less_v1c"], Fraction(1, 4))     # (1 - 1/2 + 0) / 2
        self.assertEqual((a["v1n_above"], a["v1n_below"], a["level"]), (1, 0, 1))
        self.assertEqual(a["answers"], {"v1c": [2, 3], "v1n": [2, 2]})
        self.assertEqual(got["by_run"]["v1n_r1"]["ABSENT"], [3, 3])
        self.assertEqual(got["by_run"]["v1c_r1"]["ABSENT"], [1, 2])

    def test_absent_by_words(self):
        x = ans(gov="H18", absent=True)
        x["absent_span"] = "H18 does not have"
        y = ans(gov="H29", absent=True)
        y["absent_span"] = "H29 is not present"
        got = NO.absent_by_words([x, y, ans(gov="H29")])
        self.assertEqual(got["v1n"][plan.IMPASSE],
                         {"answers": 3, NO.OF_A_CONDITION_NAME: 1, NO.OF_THE_BASE: 1})


class TestTheRecord(unittest.TestCase):

    def test_it_is_post_run(self):
        self.assertIn("POST-RUN", NO.PROVENANCE)
        self.assertIn("before the reading ran", NO.PROVENANCE)
        self.assertEqual(NO.record_path(), plan.OUT / "notice.json")

    def test_fractions(self):
        self.assertEqual(NO.jsonable({"a": [Fraction(1, 4)]}),
                         {"a": [{"fraction": "1/4", "value": 0.25}]})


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
                    NO.main(argv)
                read.assert_not_called()
                write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
