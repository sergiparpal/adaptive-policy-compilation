"""
`impasse/draws.py` — the POST-RUN reading of how wide one prompt's draw is, over
every record that sent it. No figure of the reading.

What is pinned:
- an answer left out when it failed, is not an object, or another provider
  served it, and when it was kept after a retry for a failed parse; an answer
  kept after a retry for a failed call is a draw;
- a loop draw's text: T1 under v1d, the notice's text where v1n sent the notice,
  and v2b's paragraph everywhere else;
- a draw's kind, queue and rule;
- the share of a list's pairs alike; the width's p as the mean of the prompts'
  shares, its agreement, chance and kappa, at one kind every time and at a draw
  that never repeats; prompts with fewer than two right-queue draws, and draws
  without a kind, left out; a width over nothing without value;
- the agreement on the queue and on the rule;
- the drift read on the asks alone, prompt by prompt;
- the early window's loops beside `PLAN_HALVES.md`'s asks, weighed as D4 weighs;
- case 44's draws, and what its share does to medians of three;
- E1 to E5 at their edges, and clauses without value failing;
- the gates' parts on records built by hand, and each gate failing on its own;
- added after the first run, the counts behind the tables: draws by plan,
  source and text; each text's prompts never whole, always whole and of both
  kinds; the prompts read in each window, a move of 2/5 counted at its edge and
  a prompt with fewer than four draws in a window left out; and E1's and E2's
  counts;
- that the record is POST-RUN, that the dry run writes nothing, and that the
  writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import contextlib
import io
import unittest
from fractions import Fraction
from pathlib import Path
from unittest import mock

from cause import prompts as CPR
from halves import prompts as HPR
from impasse import draws as DR
from impasse import plan
from impasse import protocol
from manual import instrument as MI
from reasoned_loop import protocol as LP
from whole import protocol as wprotocol

F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
CASES = MI.corpus()
KINDS = {"w": DR.WHOLE, "n": DR.NOT_WHOLE, None: None}
CLASSES = {"w": "whole", "n": "other", None: "wrong_queue"}


def dr(text, ticket, k, plan_key="placement", source=None, queue="T2_TECHNICAL", gov="H13"):
    source = source or (DR.ASK if plan_key in ("halves", "cause") else DR.LOOP)
    return {"plan": plan_key, "record": f"{plan_key}/x", "source": source,
            "window": DR.PLAN_WINDOW[plan_key], "text": text, "ticket": ticket,
            "governing": gov, "default": gov in plan.DEFAULTS, "class": CLASSES[k],
            "kind": KINDS[k], "queue": queue,
            "rule": None if k is None else f"{queue}|{ticket}{k}"}


def holding():
    xs = []
    for t, asks, loop in ((1, "ww", "w"), (2, "nn", "n"), (3, "wn", "n"), (4, "wn", "w")):
        xs += [dr("v", t, k, "halves") for k in asks] + [dr("v", t, loop, "placement")]
        xs += [dr("v", t, k, "cause") for k in asks] + [dr("v", t, loop, "impasse")]
    xs += [dr("e", 1, "w", key) for key in ("halves", "halves", "cause", "cause")]
    xs += [dr("v", 44, k, "placement") for k in "wwnnn"]
    xs += [dr("v", 44, k, "impasse") for k in "wwnnn"]
    return xs


def verdicts(xs):
    return {c["clause"]: c["holds"] for c in DR.expectation(xs)}


class TestLeftOut(unittest.TestCase):

    def test_why(self):
        ok = {"action": "T2_TECHNICAL"}
        self.assertIsNone(DR.left_out(None, ok, "DeepInfra", []))
        self.assertIsNone(DR.left_out(None, ok, "DeepInfra", ["rate_limited", "call"]))
        self.assertEqual(DR.left_out("boom", ok, "DeepInfra", []), DR.INVALID)
        self.assertEqual(DR.left_out(None, "text", "DeepInfra", []), DR.INVALID)
        self.assertEqual(DR.left_out(None, ok, "Baidu", []), DR.INVALID)
        self.assertEqual(DR.left_out(None, ok, "DeepInfra", ["parse"]), DR.PARSE_RETRY)


class TestTheText(unittest.TestCase):

    def test_a_loop_draws_text(self):
        v1n = {"protocol": "v1n", "notice_at": [7]}
        self.assertEqual(DR.loop_text(v1n, {"idx": 7}), DR.I)
        self.assertEqual(DR.loop_text(v1n, {"idx": 8}), DR.V)
        self.assertEqual(DR.loop_text({"protocol": "v1c"}, {"idx": 7}), DR.V)
        self.assertEqual(DR.loop_text({"protocol": "v1b"}, {"idx": 7}), DR.V)
        self.assertEqual(DR.loop_text({"protocol": "v1d"}, {"idx": 7}), DR.D)


class TestADraw(unittest.TestCase):

    def test_kind_queue_and_rule(self):
        world = DR.R._world()
        payload = {"action": "T2_TECHNICAL",
                   "conditions": [{"attr": "severity", "op": "eq", "value": 2}]}
        with mock.patch.object(DR.WP, "classed", return_value="whole"):
            got = DR.draw("placement", "placement/v1c_r1", DR.LOOP, DR.V, 44, payload, world)
        self.assertEqual((got["kind"], got["queue"], got["window"]),
                         (DR.WHOLE, "T2_TECHNICAL", DR.EARLY))
        self.assertTrue(got["rule"].startswith("T2_TECHNICAL|"))
        with mock.patch.object(DR.WP, "classed", return_value="wrong_queue"):
            got = DR.draw("cause", "cause/pass1", DR.ASK, DR.V, 44, payload, world)
        self.assertEqual((got["kind"], got["rule"], got["window"]), (None, None, DR.LATE))
        got = DR.draw("cause", "cause/pass1", DR.ASK, DR.V, 44, {"action": "nowhere"}, world)
        self.assertEqual((got["class"], got["kind"], got["queue"]), ("no_rule", None, None))

    def test_the_same_rule_is_the_same_points(self):
        self.assertEqual(DR.rule_of("Q", 5), DR.rule_of("Q", 5))
        self.assertNotEqual(DR.rule_of("Q", 5), DR.rule_of("Q", 6))
        self.assertNotEqual(DR.rule_of("Q", 5), DR.rule_of("P", 5))
        self.assertIsNone(DR.rule_of("Q", None))


class TestHowWide(unittest.TestCase):

    def test_pairs_alike(self):
        self.assertEqual(DR.pairs_alike(["w", "w", "n"]), F(1, 3))
        self.assertEqual(DR.pairs_alike(["w", "n"]), 0)
        self.assertEqual(DR.pairs_alike(["w", "w"]), 1)

    def groups(self, *prompts):
        return {t: [dr("v", t, k) for k in ks] for t, ks in enumerate(prompts)}

    def test_one_kind_every_time(self):
        got = DR.width(self.groups("ww", "nnn"))
        self.assertEqual((got["p"], got["agreement"], got["chance"], got["kappa"]),
                         (F(1, 2), 1, F(1, 2), 1))
        self.assertEqual(got["one_kind"], 2)
        self.assertAlmostEqual(got["one_kind_if_a_coin"], 1 / 2 + 1 / 4)

    def test_a_draw_that_never_repeats(self):
        got = DR.width(self.groups("wn", "nw"))
        self.assertEqual((got["agreement"], got["kappa"], got["one_kind"]), (0, -1, 0))

    def test_each_prompt_weighed_alike(self):
        got = DR.width(self.groups("wwww", "nn"))
        self.assertEqual(got["p"], F(1, 2))                  # pooled, it would be 4/6
        self.assertEqual((got["prompts"], got["draws"]), (2, 6))

    def test_left_out(self):
        groups = self.groups("w", "wn")
        groups[1].append(dr("v", 1, None))
        got = DR.width(groups)
        self.assertEqual((got["prompts"], got["draws"]), (1, 2))
        self.assertIsNone(DR.width(self.groups("w", "n"))["kappa"])
        self.assertIsNone(DR.width(self.groups("ww", "www"))["kappa"])   # chance is 1

    def test_the_queue(self):
        g = {1: [dr("v", 1, "w", queue="A"), dr("v", 1, "n", queue="A"),
                 dr("v", 1, None, queue="B")],
             2: [dr("v", 2, "w", queue=None), dr("v", 2, "w", queue="A")]}
        got = DR.agreement_on(g, "queue")
        self.assertEqual((got["prompts"], got["agreement"]), (1, F(1, 3)))
        self.assertIsNone(DR.agreement_on({}, "queue")["agreement"])

    def test_the_rule(self):
        g = {1: [dr("v", 1, "w", queue="A"), dr("v", 1, "w", queue="A")],
             2: [dr("v", 2, "w", queue="A"), dr("v", 2, "n", queue="A")],
             3: [dr("v", 3, None), dr("v", 3, None)]}
        got = DR.agreement_on(g, "rule")
        self.assertEqual((got["prompts"], got["agreement"], got["one_value"]), (2, F(1, 2), 1))


class TestTheWindows(unittest.TestCase):

    def test_drift_reads_the_asks_alone(self):
        xs = [dr("v", 1, "w", "halves"), dr("v", 1, "n", "halves"),
              dr("v", 1, "w", "cause"), dr("v", 1, "w", "cause"),
              dr("v", 2, "n", "halves"), dr("v", 2, "n", "cause"),
              dr("v", 3, "w", "halves"),                        # asked in one window
              dr("v", 2, "w", "impasse"), dr("v", 2, "w", "placement")]   # loops
        got = DR.drift(xs, DR.V)
        self.assertEqual(got["prompts"], 2)
        self.assertEqual(got["mean_late_less_early"], F(1, 4))  # (1/2 + 0) / 2
        self.assertEqual((got["late_above"], got["late_below"], got["level"]), (1, 0, 1))
        self.assertEqual(got["pooled"], {DR.EARLY: F(1, 3), DR.LATE: F(2, 3)})
        self.assertIsNone(DR.drift([], DR.E)["mean_late_less_early"])

    def test_the_early_loops_beside_halves_asks(self):
        xs = [dr("v", 1, "w", "halves"), dr("v", 1, "n", "halves"),
              dr("v", 1, "w", "placement"), dr("v", 1, "w", "whole"),
              dr("v", 1, "n", "impasse"),                       # the late window's loop
              dr("v", 1, "n", "cause"),                         # the late window's ask
              dr("v", 1, "w", "placement", source=DR.BRIDGE),   # the bridge is no loop
              dr("v", 9, "w", "placement")]                     # never asked
        got = DR.early_beside_the_asks(xs)
        self.assertEqual((got["draws"], got["left_out"]), (2, 1))
        self.assertEqual((got["loop"], got["asks"], got["difference"]),
                         (1, F(1, 2), F(1, 2)))

    def test_inside(self):
        self.assertTrue(DR.inside("2026-11-11T23:59:59Z", DR.EARLY))
        self.assertFalse(DR.inside("2026-11-12T00:00:00Z", DR.EARLY))
        self.assertTrue(DR.inside("2026-11-25T00:00:00+00:00", DR.LATE))
        self.assertFalse(DR.inside("2026-11-29T00:00:00+00:00", DR.LATE))
        self.assertFalse(DR.inside(None, DR.LATE))


class TestCase44(unittest.TestCase):

    def test_its_draws(self):
        xs = [dr("v", 44, k, "placement") for k in "wn"] + [dr("v", 44, None, "impasse"),
                                                            dr("v", 44, "w", "cause"),
                                                            dr("i", 44, "w", "cause")]
        got = DR.case_44(xs)
        self.assertEqual((got["draws"], got["right_queue"], got["whole"]), (4, 3, 2))
        self.assertEqual(got["share"], F(2, 3))
        self.assertEqual(got["by_window"], {DR.EARLY: [1, 2], DR.LATE: [1, 1]})

    def test_what_it_does_to_medians(self):
        loops = {"impasse/v1c_r1": ("impasse", {"protocol": "v1c",
                                                "escalations": [{"idx": 44, "kind": "IMPASSE"}]}),
                 "impasse/v1n_r1": ("impasse", {"protocol": "v1n", "notice_at": [44],
                                                "escalations": [{"idx": 44, "kind": "IMPASSE"}]}),
                 "whole/v1c_r1": ("whole", {"protocol": "v1c", "escalations": []}),
                 "whole/smoke": ("whole", {"protocol": "v1d", "escalations": [{"idx": 44}]})}
        got = DR.for_a_section_0([dr("v", 44, "w"), dr("v", 44, "n")], loops)
        self.assertEqual((got["p"], got["median_of_three_whole"], got["two_arms_medians_part"]),
                         (F(1, 2), F(1, 2), F(1, 2)))
        self.assertEqual(got["runs_that_sent_case_44"],
                         {"impasse/v1c_r1": [{"text": DR.V, "cause": "IMPASSE"}],
                          "impasse/v1n_r1": [{"text": DR.I, "cause": "IMPASSE"}],
                          "whole/v1c_r1": None})
        self.assertIsNone(DR.for_a_section_0([], {})["median_of_three_whole"])


class TestTheExpectation(unittest.TestCase):

    def test_every_clause_holding(self):
        got = verdicts(holding())
        self.assertEqual(sorted(got), ["E1", "E2", "E3", "E4", "E5"])
        self.assertTrue(all(got.values()), got)

    def test_e1(self):
        def with_e(late_whole):
            # five more e prompts at 1/2 early, at 1 late on `late_whole` of them
            # and at 0 on the rest; ticket 1 is level: the mean is (2k - 5) / 12
            xs = holding()
            for t in range(10, 15):
                late = "w" if t < 10 + late_whole else "n"
                xs += [dr("e", t, "w", "halves"), dr("e", t, "n", "halves"),
                       dr("e", t, late, "cause"), dr("e", t, late, "cause")]
            return xs
        for k, want in ((3, True), (4, False)):
            with self.subTest(late_whole=k):
                self.assertEqual(DR.drift(with_e(k), DR.E)["mean_late_less_early"],
                                 F(2 * k - 5, 12))
                self.assertEqual(verdicts(with_e(k))["E1"], want)
        xs = holding()
        xs += [dr("e", t, "w", "halves") for t in range(10, 20)] \
            + [dr("e", t, "w", "cause") for t in range(10, 19)] + [dr("e", 19, "n", "cause")]
        self.assertEqual(DR.drift(xs, DR.E)["mean_late_less_early"], F(-1, 11))
        self.assertTrue(verdicts(xs)["E1"])
        xs = holding() + [dr("v", 10, "w", "halves"), dr("v", 10, "n", "cause")]
        self.assertEqual(DR.drift(xs, DR.V)["mean_late_less_early"], F(-1, 5))
        self.assertFalse(verdicts(xs)["E1"])                     # v moved; e did not

    def test_e2(self):
        base = [x for x in holding() if x["plan"] != "placement"]
        for n, want in ((3, True), (4, False)):
            # twenty early loops at prompts asked never whole alone, n of them whole
            loops = [dr("v", 100 + i, "w" if i < n else "n", "placement") for i in range(20)]
            alone = [dr("v", 100 + i, "n", "halves") for i in range(20)]
            with self.subTest(whole=n):
                self.assertEqual(verdicts(base + loops + alone)["E2"], want)

    def test_e3(self):
        xs = [x for x in holding() if x["window"] == DR.LATE]
        self.assertFalse(verdicts(xs)["E3"])                       # no early window
        def kappa(prompts):
            return DR.width({t: [dr("v", t, k) for k in ks]
                             for t, ks in enumerate(prompts)})["kappa"]
        self.assertEqual(kappa(["ww", "nn", "wn", "wn", "ww", "nn"]), F(1, 3))
        self.assertEqual(kappa(["wwww", "nnnn", "wwnn", "wwnn"]), F(1, 3))
        wide = ["wwww", "nnnn", "wwww", "nnnn", "wwnn"]
        self.assertEqual(kappa(wide), F(11, 15))
        self.assertTrue(DR.between(DR.E3_LOW, DR.E3_LOW, DR.E3_HIGH))
        self.assertTrue(DR.between(DR.E3_HIGH, DR.E3_LOW, DR.E3_HIGH))
        self.assertFalse(DR.between(F(11, 15), DR.E3_LOW, DR.E3_HIGH))
        self.assertFalse(DR.between(None, DR.E3_LOW, DR.E3_HIGH))
        early = [dr("v", t, k, "placement") for t, ks in enumerate(wide) for k in ks]
        late = [x for x in holding() if x["window"] == DR.LATE]
        self.assertFalse(verdicts(early + late)["E3"])
        half = ["ww", "nn", "ww", "nn", "wn", "wn", "ww", "nn"]   # 1/2 exactly
        early = [dr("v", t, k, "placement") for t, ks in enumerate(half) for k in ks]
        self.assertEqual(DR.width(DR.by_prompt(early, DR.V))["kappa"], F(1, 2))
        self.assertTrue(verdicts(early + late)["E3"])

    def test_e4(self):
        rest = [x for x in holding() if x["ticket"] != 44]
        for ks, want in (("wwnnnnnnnn", True), ("wnnnnnnnnn", False),
                         ("wwwwwwnnnn", True), ("wwwwwwwnnn", False),
                         ("wwnnnnnnn", False)):                     # nine draws
            xs = rest + [dr("v", 44, k, "placement") for k in ks]
            with self.subTest(draws=ks):
                self.assertEqual(verdicts(xs)["E4"], want)

    def test_e5(self):
        xs = holding()
        self.assertTrue(verdicts(xs)["E5"])
        # every queue drawn apart: the queue's agreement is 0, below the kind's
        for i, x in enumerate(xs):
            x["queue"] = f"Q{i}"
        self.assertFalse(verdicts(xs)["E5"])

    def test_clauses_without_value_fail(self):
        self.assertFalse(any(verdicts([]).values()))

    def test_the_lines(self):
        self.assertEqual((DR.E1_GAP, DR.E2_GAP, DR.E3_LOW, DR.E3_HIGH, DR.E4_MIN_DRAWS,
                          DR.E4_LOW, DR.E4_HIGH),
                         (F(1, 10), F(3, 20), F(1, 5), F(1, 2), 10, F(1, 5), F(3, 5)))
        self.assertEqual(DR.WINDOWS, {DR.EARLY: ("2026-11-07", "2026-11-11"),
                                      DR.LATE: ("2026-11-25", "2026-11-28")})


class TestTheGateParts(unittest.TestCase):

    def test_the_paragraphs(self):
        v1c = {"protocol": "v1c", "system_prompt": LP.SYSTEM_PROMPT,
               "blind_base": LP.BLIND_BASE, "fingerprint": LP.fingerprint()}
        self.assertTrue(DR.paragraphs_ok(v1c))
        self.assertTrue(DR.paragraphs_ok({**{k: v for k, v in v1c.items() if k != "blind_base"},
                                          "base_text": LP.BLIND_BASE, "protocol": "v1b"}))
        self.assertFalse(DR.paragraphs_ok({**v1c, "system_prompt": LP.SYSTEM_PROMPT + " "}))
        self.assertFalse(DR.paragraphs_ok({**v1c, "fingerprint": "0" * 16}))
        v1d = {"protocol": "v1d", "system_prompt": LP.SYSTEM_PROMPT,
               "base_text": wprotocol.WHOLE_BASE, "fingerprint": wprotocol.fingerprint("v1d")}
        self.assertTrue(DR.paragraphs_ok(v1d))
        self.assertFalse(DR.paragraphs_ok({**v1d, "base_text": LP.BLIND_BASE}))
        v1n = {"protocol": "v1n", "system_prompt": LP.SYSTEM_PROMPT,
               "base_text": LP.BLIND_BASE, "notice_text": protocol.NOTICE_BASE,
               "fingerprint": protocol.fingerprint("v1n")}
        self.assertTrue(DR.paragraphs_ok(v1n))
        self.assertFalse(DR.paragraphs_ok({**v1n, "notice_text": protocol.NOTICE}))
        self.assertFalse(DR.paragraphs_ok({**v1c, "protocol": "v2b"}))

    def test_the_notice_where_sent(self):
        esc = [{"idx": 1, "kind": plan.IMPASSE}, {"idx": 2, "kind": plan.ERROR}]
        self.assertTrue(DR.notice_where_sent({"protocol": "v1n", "notice_at": [1],
                                              "escalations": esc}))
        self.assertFalse(DR.notice_where_sent({"protocol": "v1n", "notice_at": [],
                                               "escalations": esc}))
        self.assertTrue(DR.notice_where_sent({"protocol": "v1c", "escalations": esc}))
        self.assertFalse(DR.notice_where_sent({"protocol": "v1c", "notice_at": [1],
                                               "escalations": esc}))

    def test_the_loops_messages(self):
        loops = {"a": ("placement", {"protocol": "v1c", "escalations": [{"idx": 44}]}),
                 "b": ("whole", {"protocol": "v1d", "escalations": [{"idx": 44}, {"idx": 1}]})}
        self.assertTrue(DR.loop_messages_ok(loops, CASES))
        with mock.patch.object(DR.wprotocol, "one_paragraph_apart", return_value=False):
            self.assertFalse(DR.loop_messages_ok(loops, CASES))
        with mock.patch.object(DR.protocol, "messages_for", return_value=[]):
            self.assertFalse(DR.loop_messages_ok(loops, CASES))

    def test_the_asks_bytes(self):
        def asks(digest=None):
            return {"halves/pass1": ("halves", {"rows": [
                        {"arm": "v", "ticket": 44, "rep": 0,
                         "digest": digest or HPR.ask("v", 44, CASES[44]).digest}]}),
                    "cause/oncall": ("cause", {"rows": [
                        {"arm": "i", "ticket": 257, "rep": 3,
                         "digest": CPR.ask("i", 257, CASES[257], 3).digest}]})}
        self.assertTrue(DR.bytes_of_the_asks(asks(), CASES))
        self.assertFalse(DR.bytes_of_the_asks(asks("0" * 16), CASES))
        real = protocol.messages_for
        with mock.patch.object(DR.protocol, "messages_for",
                               side_effect=lambda c, impasse=False: real(c, impasse=not impasse)):
            self.assertFalse(DR.bytes_of_the_asks(asks(), CASES))

    def test_the_bridge_bytes(self):
        good = DR.erun.digest(protocol.messages_for(CASES[44], impasse=False))
        bridge = {"asks": [{"idx": 44, "provider": DR.DEEPINFRA, "digest": good},
                           {"idx": 44, "provider": "baidu", "digest": "x"}]}
        self.assertTrue(DR.bytes_of_the_bridge(bridge, CASES))
        bridge["asks"][0]["digest"] = "y"
        self.assertFalse(DR.bytes_of_the_bridge(bridge, CASES))
        self.assertFalse(DR.bytes_of_the_bridge({"asks": []}, CASES))

    def test_the_request(self):
        want = DR.the_request()
        self.assertEqual(want["provider"], {"order": ["deepinfra/fp8"], "allow_fallbacks": False})
        loops = {"a": ("impasse", dict(want))}
        asks = {"b": ("cause", {**want, "system_prompt": LP.SYSTEM_PROMPT})}
        bridge = {"headers": {DR.DEEPINFRA: dict(want)}}
        self.assertTrue(DR.requests_ok(loops, asks, bridge))
        self.assertFalse(DR.requests_ok({"a": ("impasse", {**want, "temperature": 1})},
                                        asks, bridge))
        self.assertFalse(DR.requests_ok(loops, {"b": ("cause", {**want, "system_prompt": "s"})},
                                        bridge))
        self.assertFalse(DR.requests_ok(loops, asks, {"headers": {DR.DEEPINFRA: {
            **want, "provider": {"order": ["baidu"], "allow_fallbacks": False}}}}))

    def test_served(self):
        def loops(served="DeepInfra", rnd=0):
            return {"a": ("impasse", {"escalations": [{"calls": [
                {"round": rnd, "served_by": served}, {"round": 1, "served_by": None}]}]})}
        asks = {"b": ("cause", {"rows": [{"served_by": "DeepInfra"}]})}
        bridge = {"asks": [{"provider": DR.DEEPINFRA, "served_by": "DeepInfra"},
                           {"provider": "baidu", "served_by": "Baidu"}]}
        self.assertTrue(DR.served_ok(loops(), asks, bridge))
        self.assertFalse(DR.served_ok(loops("Baidu"), asks, bridge))
        self.assertFalse(DR.served_ok(loops(rnd=1), asks, bridge))

    def test_the_bridge_classes(self):
        draws = [dr("v", 1, "w", source=DR.BRIDGE), dr("v", 2, None, source=DR.BRIDGE),
                 dict(dr("v", 3, None, source=DR.BRIDGE), **{"class": "no_rule"}),
                 dr("v", 4, "n")]                                  # a loop's
        score = {"PL-g": {"bridge": {"providers": {DR.DEEPINFRA: {"answered": 2,
                                                                  "queue_right": 1}}}}}
        with mock.patch.object(DR, "load", return_value=score):
            self.assertTrue(DR.classes_of_the_bridge_ok(draws))
            score["PL-g"]["bridge"]["providers"][DR.DEEPINFRA]["queue_right"] = 2
            self.assertFalse(DR.classes_of_the_bridge_ok(draws))


class TestTheGates(unittest.TestCase):

    KEYS = {"asks_bytes": 1, "loops_bytes": 1, "bridge_bytes": 1, "request": 2, "served": 3,
            "loop_classes": 4, "ask_classes": 4, "bridge_classes": 4, "windows": 5}

    def test_every_gate_passing(self):
        got = DR.gates({k: True for k in self.KEYS})
        self.assertEqual([g["gate"] for g in got], [1, 2, 3, 4, 5])
        self.assertTrue(all(g["passes"] for g in got))

    def test_each_gate_failing(self):
        for k, g in self.KEYS.items():
            with self.subTest(fact=k):
                got = DR.gates({**{x: True for x in self.KEYS}, k: False})
                self.assertEqual([x["gate"] for x in got if not x["passes"]], [g])


class TestTheAddedPart(unittest.TestCase):
    """ADDED AFTER THE FIRST RUN: the counts behind the tables."""

    def test_structure(self):
        xs = [dr("v", 1, "w", "halves"), dr("v", 1, None, "halves"), dr("v", 2, "n", "placement")]
        self.assertEqual(DR.structure(xs), [
            {"plan": "halves", "source": DR.ASK, "text": "v", "draws": 2, "right_queue": 1,
             "whole": 1},
            {"plan": "placement", "source": DR.LOOP, "text": "v", "draws": 1, "right_queue": 1,
             "whole": 0}])

    def test_kinds_by_prompt(self):
        xs = [dr("v", 1, "w", "halves"), dr("v", 1, "w", "cause"),          # always, across
              dr("v", 2, "n", "placement"), dr("v", 2, "n", "placement"),  # never, early
              dr("v", 3, "w", "placement"), dr("v", 3, "n", "impasse"),    # both, across
              dr("v", 4, "w", "placement")]                                # one draw
        got = DR.kinds_by_prompt(xs)[DR.V]
        self.assertEqual(got["both"], {"prompts": 3, "never_whole": 1, "always_whole": 1,
                                       "both_kinds": 1})
        self.assertEqual(got[DR.EARLY], {"prompts": 1, "never_whole": 1, "always_whole": 0,
                                         "both_kinds": 0})
        self.assertEqual(got[DR.LATE]["prompts"], 0)

    def test_windows_by_prompt(self):
        xs = [dr("v", 1, k, "placement") for k in "wwnn"] + [dr("v", 1, k, "impasse")
                                                            for k in "nnnn"]      # -1/2
        xs += [dr("v", 2, k, "placement") for k in "wnnn"] + [dr("v", 2, k, "cause")
                                                             for k in "wwnn"]     # +1/4
        xs += [dr("v", 3, k, "placement") for k in "www"] + [dr("v", 3, k, "cause")
                                                            for k in "nnnn"]      # three early
        got = DR.windows_by_prompt(xs)
        self.assertEqual((got["prompts"], got["moved_down"], got["moved_up"]), (2, 1, 0))
        self.assertEqual(got["mean_moved"], F(-1, 8))
        self.assertEqual([r["ticket"] for r in got["rows"]], [1, 2])
        xs = [dr("v", 1, k, "placement") for k in "nnnnn"] + [dr("v", 1, k, "impasse")
                                                             for k in "wwnnn"]    # +2/5
        self.assertEqual(DR.windows_by_prompt(xs)["moved_up"], 1)
        self.assertIsNone(DR.windows_by_prompt([])["mean_moved"])

    def test_counted(self):
        xs = [dr("v", 1, "w", "halves"), dr("v", 1, "n", "halves"), dr("v", 1, "w", "cause"),
              dr("v", 2, "w", "halves"),                                   # one window only
              dr("v", 1, "w", "placement"), dr("v", 9, "n", "whole"),
              dr("v", 1, None, "placement")]
        got = DR.counted(xs)
        self.assertEqual(got["E1_v"], {DR.EARLY: [1, 2], DR.LATE: [1, 1]})
        self.assertEqual(got["E1_e"], {DR.EARLY: [0, 0], DR.LATE: [0, 0]})
        self.assertEqual(got["E2_loops"], {"at_asked_prompts": [1, 1], "right_queue": 2})

    def test_its_lines(self):
        self.assertEqual((DR.MOVED, DR.AT_LEAST_EACH), (F(2, 5), 4))
        self.assertIn("after the first run", DR.ADDED)
        self.assertIn("No expectation", DR.ADDED)


class TestTheRecord(unittest.TestCase):

    def test_it_is_post_run(self):
        self.assertIn("POST-RUN", DR.PROVENANCE)
        self.assertIn("before the reading ran", DR.PROVENANCE)
        self.assertEqual(DR.record_path(), plan.OUT / "draws.json")

    def test_the_dry_run_writes_nothing(self):
        with mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(DR.main(["--dry-run"]), 0)
        write.assert_not_called()
        self.assertEqual(out.getvalue().count(": PASS "), 5)      # IMPASSE holds PASS too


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
                    DR.main(argv)
                read.assert_not_called()
                write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
