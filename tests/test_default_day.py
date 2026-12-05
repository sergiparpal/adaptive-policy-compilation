"""
`default/day.py` — the POST-RUN reading of whether the impasse notice moved
between periods by the draw or by the day. No figure of the reading.

What is pinned:
- a loop draw's text: the notice's where v1n sent it, none where v1r named a
  decision or under v1d, and v2b's paragraph everywhere else;
- a draw's class, with an operator the DSL refuses classed *no rule*; an answer
  left out when it is invalid, kept with its class when it followed a retry for
  a failed parse; whether it names the governing rule's queue; and the
  reasoning tokens of the attempt kept;
- the three labels; the sides of a test, over the prompts with a labelled draw
  on each side, the left-out draws dropped unless the test keeps them;
- the move, each prompt weighed alike;
- the null: a prompt of one label dealt nothing, every deal as far when no deal
  can be nearer, the share of deals as far as the records' near its exact
  probability, the same count from the same seed and name, and no value over
  nothing;
- Y1 to Y6 at their edges, and a clause whose test reads nothing failing;
- the windows and each plan's;
- the gates' parts on records built by hand, and each gate failing on its own;
- that the record is POST-RUN, its constants, that the dry run writes nothing,
  and that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import contextlib
import io
import unittest
from fractions import Fraction
from pathlib import Path
from unittest import mock

from default import day as DY
from default import plan

F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
CLASSES = {"w": "whole", "n": "other", "q": "wrong_queue", None: None}
KINDS = {"w": DY.WHOLE, "n": DY.NOT_WHOLE, "q": None, None: None}


def dr(text, ticket, k, plan_key="cause", source=None, session="pass1", left=None):
    """A draw built by hand: `k` is whole, not whole, of the wrong queue, or
    invalid (None)."""
    source = source or (DY.ASK if plan_key in DY.READ else DY.LOOP)
    return {"plan": plan_key, "record": f"{plan_key}/x", "source": source,
            "window": DY.PLAN_WINDOW[plan_key], "text": text, "ticket": ticket,
            "at_T_D": ticket in set(plan.DEFAULTS), "governing": "H13",
            "left_out": DY.INVALID if k is None else left, "class": CLASSES[k],
            "kind": KINDS[k], "names_its_queue": None if k is None else k != "q",
            "reasoning_tokens": 100, "session": session if source == DY.ASK else None}


class TestTheText(unittest.TestCase):

    def test_a_loop_draws_text(self):
        v1n = {"protocol": "v1n", "notice_at": [7]}
        self.assertEqual(DY.loop_text(v1n, {"idx": 7}), DY.I)
        self.assertEqual(DY.loop_text(v1n, {"idx": 8}), DY.V)
        v1r = {"protocol": "v1r", "notice_at": [{"idx": 7, "queue": "Q", "rule_id": "R1"}]}
        self.assertIsNone(DY.loop_text(v1r, {"idx": 7}))
        self.assertEqual(DY.loop_text(v1r, {"idx": 8}), DY.V)
        for prot in ("v1b", "v1c"):
            self.assertEqual(DY.loop_text({"protocol": prot}, {"idx": 7}), DY.V)
        self.assertIsNone(DY.loop_text({"protocol": "v1d"}, {"idx": 7}))

    def test_what_each_plan_asked_that_is_read(self):
        self.assertEqual(DY.READ, {"halves": ("e", "v"), "cause": ("i", "e", "v"),
                                   "decided": ("v",), "default": ("i", "e", "n", "s")})
        self.assertEqual(set(DY.BUILDERS), set(DY.READ))


class TestADraw(unittest.TestCase):

    PAYLOAD = {"action": "T2_TECHNICAL",
               "conditions": [{"attr": "severity", "op": "eq", "value": 2}]}

    def call(self, **kw):
        return {"payload": self.PAYLOAD, "failure": None, "served_by": plan.PROVIDER_NAME,
                "retries": [], "call_attempts": [], **kw}

    def test_an_operator_the_dsl_refuses_is_no_rule(self):
        bad = {"action": "T2_TECHNICAL",
               "conditions": [{"attr": "severity", "op": "gt", "value": 2}]}
        with mock.patch.object(DY.WP, "classed", side_effect=AssertionError("classed")):
            self.assertEqual(DY.class_of(44, bad), "no_rule")
        with mock.patch.object(DY.WP, "classed", return_value="whole"):
            self.assertEqual(DY.class_of(44, self.PAYLOAD), "whole")

    def test_left_out_and_kept(self):
        with mock.patch.object(DY.WP, "classed", return_value="whole"):
            ok = DY.a_draw("cause", "cause/pass1", DY.ASK, DY.I, 44, self.call())
            parse = DY.a_draw("cause", "cause/pass1", DY.ASK, DY.I, 44,
                              self.call(retries=["parse"]))
            bad = DY.a_draw("cause", "cause/pass1", DY.ASK, DY.I, 44,
                            self.call(served_by="Baidu"))
        self.assertEqual((ok["left_out"], ok["class"], ok["kind"]), (None, "whole", DY.WHOLE))
        self.assertEqual((parse["left_out"], parse["class"]), (DY.PARSE_RETRY, "whole"))
        self.assertEqual((bad["left_out"], bad["class"], bad["kind"], bad["names_its_queue"]),
                         (DY.INVALID, None, None, None))
        self.assertEqual((ok["window"], ok["at_T_D"]), (DY.LATE, 44 in set(plan.DEFAULTS)))

    def test_names_its_queue(self):
        gov, queue = DY.governing(44)
        with mock.patch.object(DY.WP, "classed", return_value="other"):
            right = DY.a_draw("default", "default/pass1", DY.ASK, DY.I, 44,
                              self.call(payload={"action": queue}))
            other = DY.a_draw("default", "default/pass1", DY.ASK, DY.I, 44,
                              self.call(payload={"action": "nowhere"}))
        self.assertEqual((right["names_its_queue"], other["names_its_queue"]), (True, False))
        self.assertEqual((right["governing"], right["window"]), (gov, DY.DECEMBER))

    def test_the_reasoning_tokens_kept(self):
        call = {"call_attempts": [{"error": None, "reasoning_tokens": 5},
                                  {"error": "429", "reasoning_tokens": 0},
                                  {"error": None, "reasoning_tokens": 9},
                                  {"error": "boom", "reasoning_tokens": None}]}
        self.assertEqual(DY.reasoning_tokens(call), 9)
        self.assertIsNone(DY.reasoning_tokens({"call_attempts": [{"error": "x"}]}))
        self.assertIsNone(DY.reasoning_tokens({}))


class TestTheLabels(unittest.TestCase):

    def test_each_label(self):
        w, n, q, bad = dr("i", 1, "w"), dr("i", 1, "n"), dr("i", 1, "q"), dr("i", 1, None)
        self.assertEqual([DY.KIND(x) for x in (w, n, q, bad)], [1, 0, None, None])
        self.assertEqual([DY.QUEUE(x) for x in (w, n, q, bad)], [1, 1, 0, None])
        self.assertEqual([DY.ALL_WHOLE(x) for x in (w, n, q, bad)], [1, 0, 0, None])


class TestTheSides(unittest.TestCase):

    def test_prompts_with_a_labelled_draw_on_each_side(self):
        xs = [dr("i", 1, "w", "cause"), dr("i", 1, "n", "default"),
              dr("i", 2, "w", "cause"),                                 # one side alone
              dr("i", 3, "q", "cause"), dr("i", 3, "w", "default"),     # no kind in late
              dr("e", 1, "w", "cause"), dr("e", 1, "w", "default"),     # another text
              dr("i", 1, None, "default")]                              # invalid
        got = DY.sides(xs, DY.I, DY.window(DY.LATE), DY.window(DY.DECEMBER), DY.KIND)
        self.assertEqual(got, {1: {"a": [1], "b": [0]}})
        got = DY.sides(xs, DY.I, DY.window(DY.LATE), DY.window(DY.DECEMBER), DY.QUEUE)
        self.assertEqual(got, {1: {"a": [1], "b": [1]}, 3: {"a": [0], "b": [1]}})

    def test_a_parse_retry_only_when_kept(self):
        xs = [dr("i", 1, "w", "cause"), dr("i", 1, "n", "default", left=DY.PARSE_RETRY)]
        a, b = DY.window(DY.LATE), DY.window(DY.DECEMBER)
        self.assertEqual(DY.sides(xs, DY.I, a, b, DY.KIND), {})
        self.assertEqual(DY.sides(xs, DY.I, a, b, DY.KIND,
                                  lambda x: x["left_out"] != DY.INVALID),
                         {1: {"a": [1], "b": [0]}})

    def test_sessions_and_sources(self):
        xs = [dr("i", 1, "w", "default", session="pass1"),
              dr("i", 1, "n", "default", session="pass2"),
              dr("i", 1, "n", "default", session="defaults"),
              dr("i", 1, "w", "impasse"), dr("i", 1, "n", "cause")]
        got = DY.sides(xs, DY.I, DY.of("default", DY.ASK, ("pass1",)),
                       DY.of("default", DY.ASK, ("pass2",)), DY.KIND)
        self.assertEqual(got, {1: {"a": [1], "b": [0]}})
        got = DY.sides(xs, DY.I, DY.of("cause", DY.ASK), DY.of("impasse", DY.LOOP), DY.KIND)
        self.assertEqual(got, {1: {"a": [0], "b": [1]}})


class TestTheMove(unittest.TestCase):

    def test_each_prompt_weighed_alike(self):
        prompts = {1: {"a": [1, 1, 1, 1], "b": [0]}, 2: {"a": [0], "b": [0, 1]}}
        self.assertEqual(DY.move(prompts), (F(-1) + F(1, 2)) / 2)
        self.assertIsNone(DY.move({}))


class TestTheNull(unittest.TestCase):

    def test_one_label_deals_nothing(self):
        got = DY.null({1: {"a": [1, 1], "b": [1]}, 2: {"a": [0], "b": [0, 0]}}, 50, "x")
        self.assertEqual((got["as_far"], got["p"]), (50, F(1)))

    def test_every_deal_as_far(self):
        got = DY.null({1: {"a": [1], "b": [0]}}, 40, "x")       # either deal moves 1 or -1
        self.assertEqual((got["as_far"], got["p"]), (40, F(1)))

    def test_near_the_exact_probability(self):
        # Three prompts, each two whole late and two not in December: a deal is as
        # far only when every prompt deals both whole to one side, the same side:
        # 2 · (1/6)³ = 1/108.
        prompts = {t: {"a": [1, 1], "b": [0, 0]} for t in (1, 2, 3)}
        got = DY.null(prompts, 21_600, "exact")
        self.assertEqual(DY.move(prompts), -1)
        self.assertLess(abs(got["as_far"] - 200), 5 * 14)       # sd ≈ 14 at p = 1/108
        self.assertEqual(got["p"], F(1 + got["as_far"], 21_601))

    def test_the_same_seed_and_name(self):
        prompts = {t: {"a": [1, 0, 1], "b": [0, 1]} for t in range(1, 8)}
        self.assertEqual(DY.null(prompts, 300, "same"), DY.null(prompts, 300, "same"))

    def test_nothing(self):
        self.assertEqual(DY.null({}, 10, "x"), {"deals": 10, "as_far": None, "p": None})


class TestTheExpectation(unittest.TestCase):

    def built(self, **over):
        base = {c: {"move": F(-1, 10) if c == "Y1" else F(0), "p": F(1, 100) if c == "Y1"
                    else F(1, 2), "prompts": 9} for c in ("Y1", "Y2", "Y3", "Y4", "Y5", "Y6")}
        for c, kv in over.items():
            base[c] = {**base[c], **kv}
        return base

    def verdicts(self, **over):
        return {c["clause"]: c["holds"] for c in DY.expectation(self.built(**over))}

    def test_every_clause_holding(self):
        self.assertTrue(all(self.verdicts().values()))
        self.assertEqual([c["clause"] for c in DY.expectation(self.built())],
                         ["Y1", "Y2", "Y3", "Y4", "Y5", "Y6"])

    def test_y1_at_its_edges(self):
        self.assertTrue(self.verdicts(Y1={"p": F(1, 20)})["Y1"])
        self.assertFalse(self.verdicts(Y1={"p": F(1, 20) + F(1, 10**6)})["Y1"])
        self.assertFalse(self.verdicts(Y1={"move": F(0)})["Y1"])
        self.assertFalse(self.verdicts(Y1={"move": F(1, 10)})["Y1"])

    def test_the_others_at_their_edges(self):
        for c in ("Y2", "Y3", "Y4", "Y5", "Y6"):
            with self.subTest(clause=c):
                self.assertFalse(self.verdicts(**{c: {"p": F(1, 20)}})[c])
                self.assertTrue(self.verdicts(**{c: {"p": F(1, 20) + F(1, 10**6)}})[c])

    def test_a_test_over_nothing_fails(self):
        for c in ("Y1", "Y2", "Y3", "Y4", "Y5", "Y6"):
            with self.subTest(clause=c):
                self.assertFalse(self.verdicts(**{c: {"p": None, "move": None}})[c])

    def test_the_line(self):
        self.assertEqual(DY.P_LINE, F(1, 20))


class TestTheWindows(unittest.TestCase):

    def test_inside(self):
        self.assertTrue(DY.inside("2026-11-25T00:00:00", DY.LATE))
        self.assertTrue(DY.inside("2026-11-28T23:59:59", DY.LATE))
        self.assertFalse(DY.inside("2026-11-29T00:00:00", DY.LATE))
        self.assertTrue(DY.inside("2026-12-02T13:52:00", DY.TURN))
        self.assertFalse(DY.inside("2026-12-02T13:52:00", DY.DECEMBER))
        self.assertFalse(DY.inside(None, DY.EARLY))

    def test_each_plans_window(self):
        self.assertEqual(DY.PLAN_WINDOW, {
            "placement": DY.EARLY, "whole": DY.EARLY, "halves": DY.EARLY, "cause": DY.LATE,
            "impasse": DY.LATE, "decided": DY.TURN, "reported": DY.TURN,
            "default": DY.DECEMBER})
        self.assertEqual(DY.WINDOWS, {DY.EARLY: ("2026-11-07", "2026-11-11"),
                                      DY.LATE: ("2026-11-25", "2026-11-28"),
                                      DY.TURN: ("2026-11-30", "2026-12-02"),
                                      DY.DECEMBER: ("2026-12-03", "2026-12-04")})


class TestTheGateParts(unittest.TestCase):

    def reported(self, protocol, notice_at, kinds):
        return {"protocol": protocol, "system_prompt": DY.LP.SYSTEM_PROMPT,
                "base_text": DY.LP.BLIND_BASE,
                "fingerprint": DY.reported_protocol.fingerprint(protocol),
                "notice_at": notice_at,
                "escalations": [{"idx": i, "kind": k} for i, k in kinds]}

    def test_reported_texts(self):
        err, imp = DY.reported_plan.ERROR, DY.reported_plan.IMPASSE
        kinds = [(3, err), (5, imp), (8, err)]
        named = [{"idx": 3, "queue": "Q", "rule_id": "R1"},
                 {"idx": 8, "queue": "Q", "rule_id": "R2"}]
        self.assertTrue(DY.reported_texts_ok(self.reported("v1r", named, kinds)))
        self.assertFalse(DY.reported_texts_ok(self.reported("v1r", named[:1], kinds)))
        self.assertTrue(DY.reported_texts_ok(self.reported("v1c", [], kinds)))
        self.assertFalse(DY.reported_texts_ok(self.reported("v1c", named, kinds)))
        rec = self.reported("v1r", named, kinds)
        rec["fingerprint"] = DY.reported_protocol.fingerprint("v1c")
        self.assertFalse(DY.reported_texts_ok(rec))
        rec = self.reported("v1c", [], kinds)
        rec["base_text"] = "otra"
        self.assertFalse(DY.reported_texts_ok(rec))

    def test_the_windows(self):
        loops = {"impasse/x": ("impasse", {"started_at": "2026-11-28T21:30:00"})}
        asks = {"default/pass1": ("default", {"rows": [{"asked_at": "2026-12-04T06:00:00"}]})}
        bridge = {"started_at": "2026-11-07T18:48:41+00:00"}
        self.assertTrue(DY.windows_ok(loops, asks, bridge))
        asks["default/pass1"][1]["rows"].append({"asked_at": "2026-12-05T00:00:00"})
        self.assertFalse(DY.windows_ok(loops, asks, bridge))

    def test_served(self):
        name = plan.PROVIDER_NAME
        loops = {"impasse/x": ("impasse", {"escalations": [
            {"calls": [{"round": 0, "served_by": name}, {"round": 1, "served_by": None}]}]})}
        asks = {"cause/pass1": ("cause", {"rows": [{"served_by": name}]})}
        bridge = {"asks": [{"provider": DY.ID.DEEPINFRA, "served_by": name},
                           {"provider": "baidu", "served_by": "Baidu"}]}
        self.assertTrue(DY.served_ok(loops, asks, bridge))
        asks["cause/pass1"][1]["rows"].append({"served_by": "Baidu"})
        self.assertFalse(DY.served_ok(loops, asks, bridge))
        asks["cause/pass1"][1]["rows"].pop()
        loops["impasse/x"][1]["escalations"][0]["calls"][0]["round"] = 1
        self.assertFalse(DY.served_ok(loops, asks, bridge))

    def test_the_request(self):
        want = DY.the_request()
        loops = {"impasse/x": ("impasse", dict(want))}
        asks = {"default/pass1": ("default", dict(want))}
        bridge = {"headers": {DY.ID.DEEPINFRA: dict(want)}}
        self.assertTrue(DY.requests_ok(loops, asks, bridge))
        asks["default/pass1"] = ("default", {**want, "temperature": 1})
        self.assertFalse(DY.requests_ok(loops, asks, bridge))


class TestTheGates(unittest.TestCase):

    KEYS = {"digests": 1, "messages": 1, "loops": 1, "bridge_bytes": 1, "request": 2,
            "served": 3, "ask_classes": 4, "loop_classes": 4, "bridge_classes": 4,
            "windows": 5, "seeded": 6, "stage_c_moves": 7}

    def test_every_gate_passing(self):
        got = DY.gates({k: True for k in self.KEYS})
        self.assertEqual([g["gate"] for g in got], [1, 2, 3, 4, 5, 6, 7])
        self.assertTrue(all(g["passes"] for g in got))

    def test_each_gate_failing(self):
        for k, g in self.KEYS.items():
            with self.subTest(fact=k):
                got = DY.gates({**{x: True for x in self.KEYS}, k: False})
                self.assertEqual([x["gate"] for x in got if not x["passes"]], [g])


class TestTheRecord(unittest.TestCase):

    def test_it_is_post_run(self):
        self.assertIn("POST-RUN", DY.PROVENANCE)
        self.assertIn("before the reading ran", DY.PROVENANCE)
        self.assertEqual(DY.record_path(), plan.OUT / "day.json")

    def test_its_constants(self):
        self.assertEqual((DY.N_PERM, DY.N_CHECK, DY.PERM_SEED), (10_000, 500, 17))

    def test_the_dry_run_writes_nothing(self):
        with mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(DY.main(["--dry-run"]), 0)
        write.assert_not_called()
        self.assertEqual(out.getvalue().count(": PASS "), 7)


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
                    DY.main(argv)
                read.assert_not_called()
                write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
