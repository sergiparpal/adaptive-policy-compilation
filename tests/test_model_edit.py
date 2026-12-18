"""
PLAN_MODEL_EDIT.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §10, §7's digests and §1's counts, so that moving one
    after a figure exists is visible in a diff; and that the channel's, the
    family's and the model's are imported from the closed plans.
  * The gate: it counts every signature line, and the paid command exits on an
    unsigned plan before it builds anything. **No test pins whether the plan is
    signed**: they pin the count of signature lines and the gate's verdicts on
    plans written here.
  * The material: this plan's sixty bases apart from `PLAN_EDIT.md`'s, which the
    smoke run reads under the same keys, and the channel each run hears.
  * The texts: one condition an attribute, so that no rule is written with more
    than the validator's eight; what the validator refuses, in its words; the
    queue names each group is shown; and the sentences §13 fixes.
  * The loop on lists of a few rules: a change made, each way one is refused, the
    second message, the rows a run leaves at the cap, at an ask that brought
    nothing and at one that failed, and the place a change puts its rule.
  * The paid path with a stand-in for the model and a folder of its own: the
    record it writes is the one the scorer plays again, a run stopped by an
    outage keeps no failure and resumes into the same record, an isolated
    failure is kept, the spend is priced, the smoke check reads what §8 asks,
    and the command refuses in its order before it asks for a key.
  * The verdicts at their edges, the thin label both ways, a row with no value,
    and the record's rows as `tests/test_prose_tables.py` reads them.

**No test here calls a model, and none pins a figure of the plan.** The
stand-in's runs read `PLAN_EDIT.md`'s base 0, as the smoke run does, and never
one of this plan's sixty.
"""

from __future__ import annotations

import ast
import contextlib
import io
import json
import re
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from authorship import run as erun
from channel import plan as CP
from corrections import plan as CRP
from edit import editor
from edit import gates as edit_gates
from edit import material as M
from edit import plan as EP
from edit import runs
from edit.lists import WHOLE, Rule, queue_at
from harness.domain import ACTIONS, ATTRIBUTES, DOMAINS
from model_edit import gates, loop, material, plan, run, score, texts
from placement import plan as PLP
from reasoned_loop import protocol as rl_protocol
from tests import test_prose_tables as PT
from tests.test_edit import limits, rule, ticket

REPO = Path(__file__).resolve().parent.parent
T1, T2, T3, BIL, SEC, AM, ONC, SELF = ACTIONS
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SIGNED = {"passes": True, "found": 1, "unsigned": 0}
NAME = texts.BLANK


def heard(*pairs, reports=True):
    """A channel of tickets with what the reviewer says of each."""
    return editor.Channel(tuple(t for t, _ in pairs), tuple(q for _, q in pairs),
                          (reports,) * len(pairs))


def play(rules, ch, answer, size=1, most=99):
    return loop.play(M.points(), tuple(rules), ch, answer, size, most, NAME)


def changes(*cs):
    """An answer that writes these changes at every ask."""
    return lambda idx, round_, messages, state: {"changes": list(cs)}


def change(r, replaces=None, before=None):
    return {"rule": texts.as_json(r, NAME), "replaces": replaces, "before": before}


def nothing(idx, round_, messages, state):
    return {"changes": []}


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual((plan.PLAN, plan.OUT, plan.SCORE_PATH, plan.SMOKE_PATH,
                          plan.MIN_SIGNATURES),
                         (Path("PLAN_MODEL_EDIT.md"), Path("results_model_edit"),
                          Path("results_model_edit/score.json"),
                          Path("results_model_edit/smoke.json"), 1))

    def test_the_material(self):
        self.assertEqual((plan.BASES, plan.MANY, plan.GROUPS),
                         (20, 6, ("unseen", "near", "project")))
        self.assertIs(plan.KINDS, EP.KINDS)
        self.assertIs(plan.LEAST_GAP, EP.LEAST_GAP)
        self.assertEqual((plan.KINDS, plan.LEAST_GAP),
                         (("out", "cut", "wide", "queue", "moved"), F(1, 100)))
        self.assertEqual(plan.NAMES, {"unseen": "blank", "near": "blank", "project": "real"})

    def test_the_seeds(self):
        self.assertEqual(plan.POLICY_SEED.format(i=7), "PLAN_MODEL_EDIT/policy/7")
        self.assertEqual(plan.DAMAGE_SEED.format(who="hidden/3", level=6),
                         "PLAN_MODEL_EDIT/damage/hidden/3/6")
        self.assertEqual(plan.DAMAGE_SEED.format(who=4, level="moved"),
                         "PLAN_MODEL_EDIT/damage/4/moved")

    def test_the_bases_of_each_group(self):
        self.assertEqual(plan.bases("unseen"), [(i, 6, i % 3 + 1) for i in range(20)])
        self.assertEqual(plan.bases("near")[:6], [(0, "out", 1), (1, "cut", 2), (2, "wide", 3),
                                                  (3, "queue", 1), (4, "moved", 2),
                                                  (5, "out", 3)])
        self.assertEqual(plan.bases("project"), [(f"hidden/{i}", 6, i % 3 + 1)
                                                 for i in range(20)])
        with self.assertRaises(ValueError):
            plan.bases("smoke")

    def test_the_channel_is_plan_edits(self):
        self.assertEqual((plan.DRAWS, plan.COVERAGE, plan.N, plan.SEED),
                         (("r1", "r2", "r3"), F(1, 2), 2000, 17))
        self.assertIs(plan.COVERAGE, CP.COVERAGE["c"])
        self.assertIs(plan.DRAWS, EP.DRAWS)

    def test_the_arms_and_the_limits(self):
        self.assertEqual((plan.ARMS, plan.SIZES, plan.NOTICES, plan.ASKS, plan.FREE),
                         (("each", "tens"), {"each": 1, "tens": 10}, 40, 2,
                          ("told", "table", "undo")))

    def test_the_smoke_run_and_the_sessions(self):
        self.assertEqual((plan.SMOKE_BASES, plan.SMOKE_NOTICES, plan.SMOKE_FIRST_ASKS),
                         (((0, 6, 1), ("hidden/0", 6, 1)), 10, 22))
        self.assertEqual(plan.SESSIONS, ("tens_unseen", "tens_near", "tens_project",
                                         "each_unseen", "each_near", "each_project"))
        self.assertEqual(plan.session_of("each_near"), ("each", "near"))
        self.assertEqual(plan.session_path("tens_project"),
                         Path("results_model_edit/tens_project.json"))
        with self.assertRaises(ValueError):
            plan.session_path("told_near")
        self.assertEqual(plan.partial_path("tens_project", "hidden/3"),
                         Path("results_model_edit/tens_project.hidden-3.partial.jsonl"))
        self.assertEqual(plan.partial_path("smoke", 0, "each"),
                         Path("results_model_edit/smoke.each.0.partial.jsonl"))

    def test_the_model_and_its_request(self):
        self.assertEqual((plan.MODEL, plan.TEMPERATURE, plan.PROVIDER, plan.PROVIDER_NAME),
                         ("deepseek/deepseek-v4-flash", 0,
                          {"order": ["deepinfra/fp8"], "allow_fallbacks": False}, "DeepInfra"))
        self.assertIs(plan.PROVIDER, PLP.PROVIDER)
        self.assertEqual((plan.CALL_RETRY_WAIT, plan.RATE_LIMIT_WAIT, plan.RATE_LIMITED),
                         (PLP.CALL_RETRY_WAIT, PLP.RATE_LIMIT_WAIT, PLP.RATE_LIMITED))
        self.assertEqual(plan.MAX_TOKENS, 32000)
        self.assertEqual(plan.settings(), CRP.at_once_settings())
        self.assertEqual(plan.settings(), {"reasoning": {"effort": "high"}, "max_tokens": 32000})
        self.assertEqual((plan.AT_A_TIME, plan.STOP_AT, plan.PRICE_READ, plan.PRICE_WRITTEN),
                         (4, 5, F(5, 100), F(18, 100)))
        self.assertIs(run.ASKER, run.cr_ask.AtOnceAsker)

    def test_the_rows_and_their_lines(self):
        self.assertEqual((plan.ABOVE_BOTH, plan.ABOVE_BASE), (15, 18))
        self.assertEqual(plan.LINES, {"both": 15, "base": 18})
        self.assertEqual(plan.ROWS, {
            "ME-a": ("each", "unseen", "both"), "ME-b": ("tens", "unseen", "both"),
            "ME-c": ("each", "project", "both"), "ME-d": ("tens", "project", "both"),
            "ME-e": ("each", "near", "base"), "ME-f": ("tens", "near", "base")})

    def test_the_digests(self):
        self.assertEqual(plan.POLICIES_SHA,
                         "1bb543b07f1a4c7d0299f583f0964f49b7068760c838cca8bfae8b6dbf8c4b04")
        self.assertEqual(plan.BASES_SHA, {
            "unseen": "4ee695956a9880de6633b44b0184af98748bf96f7356224fe107bb333e1ed8c0",
            "near": "8c4e481f59ab26553a6391194d0e1336a0402244b98d0c09925946328e283e09",
            "project": "c1b5e90e408c79631b1ac9ccafce3f56a3bd404406a276ea0efe3a037188c995"})

    def test_section_1s_counts(self):
        self.assertEqual(M.sha(plan.COUNTED),
                         "85fbc23b728e24c84ba3829ba85cde9e5e95f6388c85da268ffa367e0a615edd")
        self.assertEqual(set(plan.COUNTED["table"]), set(plan.GROUPS))


class TestTheGateCountsEverySignature(unittest.TestCase):

    def gate(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            if text is not None:
                p.write_text(text)
            return plan.gate_signature(p)

    def test_no_plan_no_pass(self):
        self.assertFalse(self.gate(None)["passes"])

    def test_the_drafted_line_does_not_pass(self):
        self.assertFalse(self.gate(
            "**Signed by Sergi: ________________ (date: __________)**\n")["passes"])

    def test_one_signed_line_passes(self):
        self.assertTrue(self.gate(
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-18)**\n")["passes"])

    def test_a_blank_line_beside_a_signed_one_does_not_pass(self):
        self.assertFalse(self.gate(
            "**Signed by Sergi: Sergi Parpal (date: 2026-12-18)**\n"
            "**Signed by Sergi: ________________ (date: __________)**\n")["passes"])

    def test_refuse_unsigned_exits(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            p.write_text("**Signed by Sergi: ______ (date: ______)**\n")
            with self.assertRaises(SystemExit):
                plan.refuse_unsigned("a test", p)

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature()["found"], 1)


class TestTheMaterial(unittest.TestCase):

    def test_this_plans_bases_are_not_plan_edits(self):
        """The smoke run's keys name other bases in `PLAN_EDIT.md`: `base` gives
        this plan's sixty, and `smoke_base` that plan's two."""
        pol, smoke = material.smoke_base(0, 6)
        self.assertEqual(smoke.rules, M.base(0, 6).rules)
        self.assertIs(pol, M.policy_of(0))
        self.assertNotEqual(material.base(0, 6).rules, smoke.rules)
        self.assertEqual(material.smoke_base("hidden/0", 6)[1].rules, M.base("hidden/0", 6).rules)
        for who, level in ((0, 3), (20, 6), ("hidden/20", 6), (5, "cut")):
            with self.subTest(who=who, level=level), self.assertRaises(ValueError):
                material.base(who, level)
        with self.assertRaises(ValueError):
            material.smoke_base(1, 6)

    def test_the_draw_is_plan_edits_under_its_seed(self):
        self.assertEqual(material.drawn(0, EP.POLICY_SEED).rules, M.policy(0).rules)
        self.assertNotEqual(material.policy(0).rules, M.policy(0).rules)
        self.assertIs(material.policy_of("hidden/7"), M.hidden())

    def test_how_many_damages_and_of_which_kind(self):
        for i in range(5):
            with self.subTest(i):
                self.assertEqual([x.kind for x in material.base(i, plan.KINDS[i]).damages],
                                 [plan.KINDS[i]])
        self.assertEqual(len(material.base(0, 6).damages), 6)
        self.assertEqual(len(material.base("hidden/4", 6).damages), 6)

    def test_the_channel_hears_its_own_policy(self):
        """`edit.material.labels` keys a policy by its name, which this plan's
        policies share with `PLAN_EDIT.md`'s; this package's keys it by its truth."""
        p = material.policy(2)
        ch = material.channel(p, 3)
        self.assertEqual((ch.arrivals, ch.reports), (M.arrivals(), M.reports(3)))
        pts = M.points()
        self.assertEqual(ch.says, tuple(queue_at(pts.decide(p.rules), pts.mask(t))
                                        for t in M.arrivals()))
        self.assertEqual(material.channel(M.policy(0), 1), M.channel(M.labels(M.policy(0)), 1))

    def test_the_runs_of_the_smoke_run_and_of_a_session(self):
        smoke = material.jobs_of("smoke")
        self.assertEqual([(j.arm, j.who, j.names, j.most, j.size, j.draw) for j in smoke],
                         [("each", 0, "blank", 10, 1, 1), ("tens", 0, "blank", 10, 10, 1),
                          ("each", "hidden/0", "real", 10, 1, 1),
                          ("tens", "hidden/0", "real", 10, 10, 1)])
        self.assertEqual(smoke[0].rules, M.base(0, 6).rules)
        jobs = material.jobs_of("each_project")
        self.assertEqual([(j.who, j.level, j.draw) for j in jobs], plan.bases("project"))
        self.assertEqual({(j.arm, j.names, j.most) for j in jobs}, {("each", "real", 40)})
        self.assertEqual(jobs[3].rules, material.base("hidden/3", 6).rules)
        self.assertEqual(jobs[3].partial(), plan.partial_path("each_project", "hidden/3"))
        self.assertEqual(jobs[3].header()["base_sha"], loop.list_sha(jobs[3].rules))


class TestTheTexts(unittest.TestCase):

    def test_one_condition_an_attribute(self):
        def at(**given):
            return texts.conditions(limits(**given))
        self.assertEqual(at(severity=2), [("severity", "eq", 2)])
        self.assertEqual(at(severity=(1, 2)), [("severity", "lte", 2)])
        self.assertEqual(at(severity=(3, 4)), [("severity", "gte", 3)])
        self.assertEqual(at(severity=(2, 3)), [("severity", "in", [2, 3])])
        self.assertEqual(at(severity=(1, 3)), [("severity", "in", [1, 3])])
        self.assertEqual(at(prior_tickets_30d=range(4, 21)), [("prior_tickets_30d", "gte", 4)])
        self.assertEqual(at(prior_tickets_30d=range(2, 9)),
                         [("prior_tickets_30d", "in", list(range(2, 9)))])
        self.assertEqual(at(customer_tier=("free", "pro")),
                         [("customer_tier", "in", ["free", "pro"])])
        self.assertEqual(at(), [("severity", "gte", 1)])

    def test_every_region_of_one_attribute_reads_back_with_one_condition(self):
        prior = ATTRIBUTES.index("prior_tickets_30d")
        n = 0
        for i, a in enumerate(ATTRIBUTES):
            w = WHOLE[i]
            if i == prior:
                runs_ = [((1 << b) - 1) ^ ((1 << lo) - 1) for lo in range(21)
                         for b in range(lo + 1, 22)]
                boxes = runs_ + [r & ~(1 << h) for r in runs_ for h in range(21)
                                 if r >> h & 1 and r & ~(1 << h)]
            else:
                boxes = range(1, w)
            for b in boxes:
                if b == w:
                    continue
                box = tuple(b if j == i else x for j, x in enumerate(WHOLE))
                r = Rule(box, T1)
                n += 1
                self.assertEqual(len(texts.conditions(box)), 1, (a, b))
                self.assertEqual(texts.read_rule(texts.as_json(r, NAME), NAME), r, (a, b))
        self.assertGreater(n, 300)

    def test_no_rule_of_a_group_is_written_with_more_than_eight(self):
        for who, level, _ in plan.bases("project"):
            for r in material.base(who, level).rules:
                written = texts.as_json(r, texts.REAL)
                self.assertLessEqual(len(written["conditions"]), 8)
                self.assertEqual(texts.read_rule(written, texts.REAL), r)

    def test_what_the_validator_refuses_in_its_words(self):
        def refused(raw, names=NAME):
            with self.assertRaises(texts.Invalid) as cm:
                texts.read_rule(raw, names)
            return str(cm.exception)
        self.assertEqual(refused("una regla"), "accion invalida: None")
        self.assertEqual(refused({"conditions": [{"attr": "severity", "op": "eq", "value": 1}],
                                  "action": "BILLING_SPECIALIST"}),
                         "accion invalida: 'BILLING_SPECIALIST'")
        self.assertEqual(refused({"conditions": [{"attr": "severity", "op": "gte", "value": 4},
                                                 {"attr": "severity", "op": "lte", "value": 1}],
                                  "action": "COLA_1"}), texts.EMPTY)
        nine = [{"attr": "severity", "op": "gte", "value": 1}] * 9
        self.assertIn("demasiadas condiciones", refused({"conditions": nine, "action": "COLA_1"}))
        self.assertIn("no vacia", refused({"conditions": [], "action": "COLA_1"}))
        self.assertEqual(texts.read_rule({"conditions": [{"attr": "product", "op": "eq",
                                                          "value": "billing"}],
                                          "action": "COLA_4"}, NAME),
                         rule(BIL, product="billing"))

    def test_the_names_each_group_is_shown(self):
        self.assertEqual(list(texts.BLANK.values()), [f"COLA_{i}" for i in range(1, 9)])
        self.assertEqual(texts.REAL, {q: q for q in ACTIONS})
        blank, real = texts.system(texts.BLANK), texts.system(texts.REAL)
        self.assertFalse([q for q in ACTIONS if q in blank])
        self.assertEqual([q for q in ACTIONS if q in real], list(ACTIONS))

    def test_the_fixed_sentences(self):
        self.assertEqual(texts.made([]), "No se ha aplicado ninguno de tus cambios.")
        self.assertEqual(texts.made([3]), "Se ha aplicado el cambio 3.")
        self.assertEqual(texts.made([1, 2, 4]), "Se han aplicado los cambios 1, 2 y 4.")
        self.assertEqual(texts.joined(["R03", "R07"]), "R03 y R07")
        self.assertEqual(texts.joined(["R03", "R07", "R09"]), "R03, R07 y R09")
        self.assertEqual((texts.identifier(0), texts.identifier(11)), ("R01", "R12"))
        self.assertEqual(texts.why("unknown", json.dumps("R09")),
                         'la base no tiene ninguna regla "R09"')

    def test_what_a_list_decides_at_a_ticket(self):
        rules = (rule(T2, severity=(1, 2)), rule(BIL, product="billing"),
                 rule(T2, customer_tier="enterprise"), rule(SEC, severity=(1, 2), product="api"))
        pts = M.points()
        d = pts.decide(rules)
        at = lambda **g: texts.what_it_decides(d, pts.mask(ticket(**g)), NAME)
        self.assertEqual(at(severity=1, customer_tier="enterprise", product="api"),
                         "queda sin decidir: chocan R03 y R04")
        self.assertEqual(at(product="billing"), "va a COLA_4, por R02")
        empty = pts.decide((rule(BIL, product="billing"),))
        self.assertEqual(texts.what_it_decides(empty, pts.mask(ticket()), NAME),
                         "queda sin decidir: no casa ninguna regla")


class TestWhereAChangePutsItsRule(unittest.TestCase):

    a, b, c, x = (rule(T1, severity=1), rule(T2, severity=2), rule(T3, severity=3),
                  rule(BIL, severity=4))
    shown = {"R01": 0, "R02": 1, "R03": 2}

    def placed(self, replaces, before):
        return loop.placed((self.a, self.b, self.c), self.shown, self.x, replaces, before)

    def test_in_the_place_of_the_rule_it_replaces(self):
        self.assertEqual(self.placed("R02", None),
                         ((self.a, self.x, self.c), {"R01": 0, "R02": 1, "R03": 2}))

    def test_a_new_rule_with_no_place_goes_to_the_end(self):
        self.assertEqual(self.placed(None, None),
                         ((self.a, self.b, self.c, self.x), self.shown))

    def test_before_a_rule(self):
        self.assertEqual(self.placed(None, "R02"),
                         ((self.a, self.x, self.b, self.c), {"R01": 0, "R02": 2, "R03": 3}))

    def test_replaced_and_moved_up_or_down(self):
        self.assertEqual(self.placed("R03", "R01"),
                         ((self.x, self.a, self.b), {"R01": 1, "R02": 2, "R03": 0}))
        self.assertEqual(self.placed("R01", "R03"),
                         ((self.b, self.x, self.c), {"R01": 1, "R02": 0, "R03": 2}))

    def test_placed_before_itself_it_stays(self):
        self.assertEqual(self.placed("R02", "R02"), self.placed("R02", None))

    def test_what_a_change_names_that_was_not_shown(self):
        for raw, kind in (({"rule": texts.as_json(self.x, NAME), "replaces": "R09"}, "unknown"),
                          ({"rule": texts.as_json(self.x, NAME), "before": 7}, "unknown"),
                          ({"rule": texts.as_json(self.x, NAME), "before": ["R01"]}, "unknown"),
                          ("un cambio", "invalid")):
            with self.subTest(raw), self.assertRaises(loop.Refused) as cm:
                loop.read_change(raw, self.shown, NAME)
            self.assertEqual(cm.exception.kind, kind)
        with self.assertRaises(loop.Refused) as cm:
            loop.read_change({"rule": texts.as_json(self.x, NAME), "before": 7}, self.shown, NAME)
        self.assertEqual(cm.exception.text, "la base no tiene ninguna regla 7")


class TestTheLoop(unittest.TestCase):
    """Every list here is one to three rules, over the tree's own attributes."""

    billing = ticket(product="billing")
    big = ticket(product="billing", customer_tier="enterprise")

    def test_a_change_made_keeps_its_ticket(self):
        r = play((rule(T1),), heard((self.billing, BIL), (self.billing, BIL)),
                 changes(change(rule(BIL, product="billing"), before="R01")))
        self.assertEqual(r.rules, (rule(BIL, product="billing"), rule(T1)))
        self.assertEqual((r.heard, len(r.asks), r.rows, r.kept), (1, 1, [], {self.billing: BIL}))
        (a,) = r.asks
        self.assertEqual([(rd.round, rd.failed, rd.left) for rd in a.rounds], [(0, False, 0)])
        self.assertEqual([c.as_dict() for c in a.rounds[0].changes],
                         [{"n": 1, "made": True, "kind": None, "text": None}])
        self.assertEqual(r.served, [T1, BIL])
        self.assertEqual(r.after, [r.rules])

    def test_every_refusal_then_the_second_message_then_a_row(self):
        start = (rule(T1),)
        first = changes(change(rule(BIL, product="billing"), before="R01"))
        seen = []

        def answer(idx, round_, messages, state):
            seen.append(messages)
            if idx == 0:
                return first(idx, round_, messages, state)
            if round_ == 0:
                return {"changes": [change(rule(AM, product="billing"), replaces="R01"),
                                    {"rule": "una regla"},
                                    change(rule(AM, customer_tier="enterprise"), replaces="R09"),
                                    change(rule(SELF, severity=1)),
                                    "un cambio"]}
            return {"changes": []}

        r = play(start, heard((self.billing, BIL), (self.big, AM)), answer)
        self.assertEqual(len(r.asks), 2)
        kinds = [(c.n, c.made, c.kind) for c in r.asks[1].rounds[0].changes]
        self.assertEqual(kinds, [(1, False, "breaks"), (2, False, "invalid"),
                                 (3, False, "unknown"), (4, False, "nothing"),
                                 (5, False, "invalid")])
        self.assertEqual(r.asks[1].rounds[0].changes[0].text,
                         "saca de su cola a un ticket de los avisos que ya iba bien:\n    "
                         f"{texts.ticket(self.billing)} -> COLA_4")
        self.assertEqual([(rd.round, rd.left) for rd in r.asks[1].rounds], [(0, 1), (1, 1)])
        self.assertEqual(r.rows, [(1, self.big, AM, "ask")])
        self.assertEqual(r.rules, (Rule(self.big, AM), rule(BIL, product="billing"), rule(T1)))
        second = seen[-1]
        self.assertEqual([m["role"] for m in second], ["system", "user", "assistant", "user"])
        self.assertEqual(json.loads(second[2]["content"])["changes"][1], {"rule": "una regla"})
        text = second[3]["content"]
        self.assertTrue(text.startswith("No se ha aplicado ninguno de tus cambios.\n\nDescartados:\n"))
        self.assertIn("  - el cambio 2: la regla no es valida: accion invalida: None.", text)
        self.assertIn('  - el cambio 3: la base no tiene ninguna regla "R09".', text)
        self.assertIn(f"  {texts.ticket(self.big)} va a COLA_4, por R01. Debe ir a COLA_6.", text)
        self.assertTrue(text.endswith(texts.AGAIN_CLOSE))
        self.assertIn(texts.EARLIER, seen[1][1]["content"])
        self.assertIn(f"  {texts.ticket(self.billing)} -> COLA_4", seen[1][1]["content"])

    def test_at_the_cap_a_row_and_no_ask(self):
        other = ticket(product="api")
        r = play((rule(T1),), heard((self.billing, BIL), (other, T3)), nothing, most=1)
        self.assertEqual((r.heard, len(r.asks)), (1, 1))
        self.assertEqual(len(r.asks[0].rounds), 2)
        self.assertEqual(r.rows, [(0, self.billing, BIL, "ask"), (1, other, T3, "cap")])
        self.assertEqual(r.rules, (Rule(other, T3), Rule(self.billing, BIL), rule(T1)))

    def test_ten_at_a_time_and_what_waits_at_the_end(self):
        tickets = [ticket(product=p) for p in ("billing", "api", "mobile")]
        pairs = [(tickets[0], BIL), (tickets[0], BIL), (tickets[1], T3), (tickets[2], T2)]
        r = play((rule(T1),), heard(*pairs), nothing, size=10, most=40)
        self.assertEqual((r.heard, len(r.asks)), (3, 1))
        self.assertEqual([j for j, *_ in r.asks[0].tickets], [0, 2, 3])
        self.assertEqual(r.asks[0].rows, 3)

    def test_an_ask_that_failed_leaves_its_tickets_rows(self):
        def failing(idx, round_, messages, state):
            raise loop.Failed("no answer")
        r = play((rule(T1),), heard((self.billing, BIL)), failing)
        (a,) = r.asks
        self.assertEqual([(rd.failed, rd.changes, rd.left) for rd in a.rounds], [(True, [], 1)])
        self.assertEqual(r.rows, [(0, self.billing, BIL, "ask")])

    def test_an_answer_of_another_shape_changes_nothing(self):
        for payload in ({}, {"changes": "x"}, {"cambios": []}, [], None):
            with self.subTest(payload):
                r = play((rule(T1),), heard((self.billing, BIL)), lambda *a: payload)
                self.assertEqual([len(rd.changes) for rd in r.asks[0].rounds], [0, 0])
                self.assertEqual(r.rows, [(0, self.billing, BIL, "ask")])

    def test_the_record_of_a_run(self):
        r = play((rule(T1),), heard((self.billing, BIL)), nothing)
        d = r.as_dict()
        self.assertEqual(set(d), {"heard", "asks", "rows", "kept", "final", "final_sha"})
        self.assertEqual(d["final_sha"], M.sha(d["final"]))
        self.assertEqual(d["rows"], [[0, list(map(list, d["rows"][0][1])), BIL, "ask"]])
        self.assertEqual(set(d["asks"][0]["rounds"][0]),
                         {"round", "digest", "failed", "changes", "list_sha", "left"})


class TestTheFreeRepairsUnderTheLimit(unittest.TestCase):

    def test_a_repair_that_hears_fewer_notices_is_the_whole_run(self):
        pol, b = material.smoke_base(0, 6)
        ch, pts = material.channel(pol, 1), M.points()
        told = lambda c: editor.run(pts, b.rules, c, editor.PARTS["told"])
        whole = told(ch)
        self.assertEqual(loop.limited(pts, told, ch, len(whole.steps) + 5),
                         (whole.rules, len(whole.steps)))

    def test_after_the_limit_rows(self):
        pol, b = material.smoke_base(0, 6)
        ch, pts = material.channel(pol, 1), M.points()
        table = lambda c: editor.table(pts, b.rules, c)
        self.assertEqual(loop.limited(pts, table, ch, 10)[0], table(ch).rules)
        told = lambda c: editor.run(pts, b.rules, c, editor.PARTS["told"])
        rules, n = loop.limited(pts, told, ch, 10)
        self.assertEqual(n, 10)
        j = told(ch).steps[9].arrival + 1
        head = told(editor.Channel(ch.arrivals[:j], ch.says[:j], ch.reports[:j])).rules
        self.assertEqual(rules[len(rules) - len(head):], head)


# ---------------------------------------------------------------------------
# The paid path, with a stand-in for the model
# ---------------------------------------------------------------------------

NOTICE = re.compile(r"^  (\{.*\}) .*Debe ir a (\S+)\.$")


class Live:
    """In the model's place: at every ask, a row for each ticket the message
    says is decided wrongly, on top. Its answer depends on the messages alone,
    so a resumed run is asked what the whole run was."""

    def __init__(self, outage_at=None, fail_at=()):
        self.n, self.extra = 0, {}
        self.outage_at, self.fail_at = outage_at, set(fail_at)

    def ask(self, messages):
        self.n += 1
        attempt = {"generation_id": f"gen-{loop.digest(messages)[:12]}", "provider": "DeepInfra",
                   "model": plan.MODEL, "finish_reason": "stop", "prompt_tokens": 1000,
                   "completion_tokens": 200, "reasoning_tokens": 150, "error": None}
        if self.n == self.outage_at:
            raise erun.Outage("the network")
        if self.n in self.fail_at:
            raise rl_protocol.e.ProposalFailed("sin objeto JSON", "stop", 3, [attempt])
        back = {v: k for k, v in texts.REAL.items()} | {v: k for k, v in texts.BLANK.items()}
        out = []
        for line in messages[-1]["content"].splitlines():
            m = NOTICE.match(line)
            if m:
                case = json.loads(m.group(1))
                out.append({"rule": {"conditions": [{"attr": a, "op": "eq", "value": v}
                                                    for a, v in case.items()],
                                     "action": m.group(2)},
                            "replaces": None, "before": "R01"})
                assert m.group(2) in back
        payload = {"changes": out}
        self.extra = {"keys": ["changes"], "reasoning": "...", "retries": [],
                      "served_by": "DeepInfra"}
        return rl_protocol.Answer(None, payload, json.dumps(payload), "stop", 1, [attempt],
                                  **self.extra)


class InAFolder(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        out = Path(self.tmp.name)
        for name, value in (("OUT", out), ("SMOKE_PATH", out / "smoke.json"),
                            ("SCORE_PATH", out / "score.json")):
            patcher = mock.patch.object(plan, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.out = out


def bare(record):
    """A run's record without what a resume or the clock changes."""
    out = {k: v for k, v in record.items() if k not in ("served", "asked", "resumed", "seconds")}
    for a in out["asks"]:
        for rd in a["rounds"]:
            if rd.get("answer"):
                rd["answer"] = {k: v for k, v in rd["answer"].items() if k != "seconds"}
    return out


class TestTheRun(InAFolder):

    def job(self, arm):
        return next(j for j in material.jobs_of("smoke") if j.arm == arm and j.who == 0)

    def test_the_record_is_the_one_the_scorer_plays_again(self):
        job = self.job("tens")
        rec = run.one_run(job, live=Live())
        self.assertEqual((rec["heard"], len(rec["asks"]), rec["served"], rec["asked"]),
                         (10, 1, 0, 1))
        (rd,) = rec["asks"][0]["rounds"]
        self.assertEqual(sum(c["made"] for c in rd["changes"]), 10)
        self.assertEqual(rd["answer"]["call_attempts"][0]["generation_id"],
                         f"gen-{rd['digest'][:12]}")
        self.assertEqual(rd["answer"]["reasoning"], "...")
        self.assertTrue(job.partial().exists())
        again = score.replay(job, rec)
        self.assertEqual(loop.list_sha(again.rules), rec["final_sha"])
        changed = json.loads(json.dumps(rec))
        changed["asks"][0]["rounds"][0]["answer"]["payload"]["changes"].pop()
        with self.assertRaises(score.Mismatch):
            score.replay(job, changed)
        other = json.loads(json.dumps(rec))
        other["asks"][0]["rounds"][0]["digest"] = "0" * 64
        with self.assertRaises(score.Mismatch):
            score.replay(job, other)

    def test_an_outage_keeps_nothing_and_the_run_resumes_into_the_same_record(self):
        job = self.job("each")
        with self.assertRaises(erun.Outage):
            run.one_run(job, live=Live(outage_at=4))
        self.assertEqual(len(run.kept_rows(job.partial())), 3)
        rec = run.one_run(job, live=Live())
        self.assertEqual((rec["resumed"], rec["served"], rec["asked"]), (True, 3, 7))
        job.partial().unlink()
        whole = run.one_run(job, live=Live())
        self.assertEqual(bare(rec), bare(whole))

    def test_five_failures_in_a_row_are_an_outage_and_keep_nothing(self):
        job = self.job("each")
        with self.assertRaises(erun.Outage):
            run.one_run(job, live=Live(fail_at=range(1, 6)))
        self.assertEqual(run.kept_rows(job.partial()), [])

    def test_an_isolated_failure_is_kept_and_played_again(self):
        job = self.job("each")
        rec = run.one_run(job, live=Live(fail_at={2}))
        failed = [rd for a in rec["asks"] for rd in a["rounds"] if rd["failed"]]
        self.assertEqual(len(failed), 1)
        self.assertIsNone(failed[0]["answer"]["payload"])
        self.assertIn("sin objeto JSON", failed[0]["answer"]["failure"])
        self.assertEqual(sum(why == "ask" for *_, why in rec["rows"]), 1)
        score.replay(job, rec)

    def test_the_spend_is_priced_from_records_and_partial_files(self):
        attempt = {"prompt_tokens": 1_000_000, "completion_tokens": 100_000}
        (self.out / "smoke.json").write_text(json.dumps(
            {"runs": [{"asks": [{"rounds": [{"answer": {"call_attempts": [attempt]}}]}]}]}))
        (self.out / "tens_near.3.partial.jsonl").write_text(
            json.dumps({"header": 1}) + "\n" + json.dumps({"call_attempts": [attempt]}) + "\n"
            + '{"call_attempts": [{"prompt_tok')
        self.assertEqual(run.spent(), 2 * (F(5, 100) + F(18, 1000)))


class TestTheSmokeCommand(InAFolder):
    """`a_command` from the jobs to the record, with the stand-in for the model."""

    def a_command(self, session="smoke"):
        real = run.one_run
        checks = mock.Mock()
        checks.summary.return_value = {"passes": True}
        out = io.StringIO()
        with mock.patch.object(run, "one_run", lambda job: real(job, live=Live())), \
             contextlib.redirect_stdout(out):
            code = run.a_command(session, False, checks)
        return code, out.getvalue()

    def test_the_smoke_run_writes_its_record_and_passes_its_check(self):
        code, said = self.a_command()
        self.assertEqual(code, 0)
        rec = json.loads(plan.SMOKE_PATH.read_text())
        self.assertIn("_env", rec)
        self.assertEqual([(r["arm"], r["who"]) for r in rec["runs"]],
                         [("each", "0"), ("tens", "0"), ("each", "hidden/0"),
                          ("tens", "hidden/0")])
        self.assertEqual(sum(len(r["asks"]) for r in rec["runs"]), plan.SMOKE_FIRST_ASKS)
        self.assertEqual(list(self.out.glob("*.partial.jsonl")), [])
        self.assertIn("smoke check: PASS", said)
        self.assertFalse([q for q in ACTIONS if q in said])
        self.assertNotIn("COLA_", said)

    def test_no_run_starts_once_the_money_is_spent(self):
        with mock.patch.object(run, "spent", return_value=F(5)), \
             self.assertRaises(SystemExit) as cm:
            self.a_command()
        self.assertIn("$5 spent", str(cm.exception.code))
        self.assertFalse(plan.SMOKE_PATH.exists())

    def test_what_is_read_of_a_run(self):
        job = next(j for j in material.jobs_of("smoke") if j.arm == "tens" and j.who == 0)
        rec = run.one_run(job, live=Live())
        pol, b = material.smoke_base(0, 6)
        got = score.readings_of_run(job, rec, score.replay(job, rec), pol, b, score.arrived())
        self.assertEqual(got["traffic"] - got["base_traffic"], got["repaired"] - got["broken"])
        self.assertEqual(sum(got["repaired_by_error"]), got["repaired"])
        self.assertEqual(sum(got["lost_by_error"]), M.traffic().total - got["base_traffic"])
        self.assertEqual((len(got["damages"]), len(got["written_back"])), (6, 6))
        self.assertEqual(got["changes"], {"rounds": 1, "failed": 0, "made": 10})
        self.assertEqual((got["asks"], got["second_asks"], set(got["rows"])), (1, 0, {"cap"}))
        self.assertEqual(got["attempts"], 1)


def smoke_record(**over):
    attempt = {"provider": "DeepInfra", "finish_reason": "stop", "reasoning_tokens": 10,
               "error": None, **over.pop("attempt", {})}
    made = over.pop("made", True)
    rd = {"round": 0, "failed": False,
          "changes": [{"n": 1, "made": made, "kind": None if made else "nothing", "text": None}],
          "answer": {"payload": over.pop("payload", {"changes": [{}]}),
                     "call_attempts": [attempt] + over.pop("more", []), "reasoning": None}}
    asks = over.pop("asks", 22)
    return {"model": plan.MODEL, "provider": plan.PROVIDER, "settings": plan.settings(),
            "system_prompts": {n: texts.system(texts.NAMES[n]) for n in texts.NAMES},
            "runs": [{"asks": [{"idx": i, "rounds": [rd]} for i in range(asks)]}], **over}


class TestTheSmokeCheck(InAFolder):

    def check(self, record):
        plan.SMOKE_PATH.write_text(json.dumps(record))
        return run.smoke_check()

    def test_it_passes_on_what_section_8_asks(self):
        ok, why = self.check(smoke_record())
        self.assertTrue(ok, why)
        self.assertIn("0 refused for the rate", why)

    def test_an_attempt_refused_for_the_rate_is_not_read(self):
        limited = {"provider": None, "finish_reason": None, "reasoning_tokens": 0,
                   "error": plan.RATE_LIMITED}
        ok, why = self.check(smoke_record(more=[limited]))
        self.assertTrue(ok, why)
        self.assertIn("22 refused for the rate", why)

    def test_what_fails_it(self):
        for name, record in (
                ("no record", None),
                ("another provider", smoke_record(attempt={"provider": "Baidu"})),
                ("no reasoning", smoke_record(attempt={"reasoning_tokens": 0})),
                ("cut off", smoke_record(attempt={"finish_reason": "length"})),
                ("no list", smoke_record(payload={"cambios": []})),
                ("nothing made", smoke_record(made=False)),
                ("too few asks", smoke_record(asks=21)),
                ("another request", smoke_record(settings={"max_tokens": 16000})),
                ("another model", smoke_record(model="tencent/hy3"))):
            with self.subTest(name):
                if record is None:
                    plan.SMOKE_PATH.unlink(missing_ok=True)
                    ok, _ = run.smoke_check()
                else:
                    ok, _ = self.check(record)
                self.assertFalse(ok)
        failed = smoke_record()
        failed["runs"][0]["asks"][0]["rounds"] = [{"round": 0, "failed": True, "changes": [],
                                                   "answer": {"payload": None,
                                                              "call_attempts": []}}]
        self.assertFalse(self.check(failed)[0])


class TestTheCommandRefusesInItsOrder(InAFolder):
    """Nothing here builds a client: every refusal comes before the key."""

    def setUp(self):
        super().setUp()
        for name in ("key_check",):
            patcher = mock.patch.object(run, name, side_effect=AssertionError("asked for a key"))
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = mock.patch.object(run.gates, "run_all", side_effect=AssertionError("checks"))
        patcher.start()
        self.addCleanup(patcher.stop)

    def refused(self, argv):
        with self.assertRaises(SystemExit) as cm:
            run.main(argv)
        return str(cm.exception.code)

    def test_unsigned_it_refuses_first(self):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED):
            self.assertIn("is unsigned", self.refused(["--smoke"]))
            self.assertIn("is unsigned", self.refused(["--session", "tens_unseen"]))

    def test_a_session_needs_the_smoke_run(self):
        with mock.patch.object(plan, "gate_signature", return_value=SIGNED):
            self.assertIn("no smoke record", self.refused(["--session", "tens_unseen"]))

    def test_a_session_needs_the_sessions_before_it(self):
        with mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch.object(run, "smoke_check", return_value=(True, "ok")), \
             contextlib.redirect_stdout(io.StringIO()):
            self.assertIn("tens_unseen has no record yet",
                          self.refused(["--session", "tens_near"]))

    def test_a_record_already_there_is_not_overwritten(self):
        plan.SMOKE_PATH.write_text("{}")
        with mock.patch.object(run, "material", side_effect=AssertionError("built")):
            with self.assertRaises(SystemExit):
                run.a_command("smoke", False, None)


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def row(self, name, n):
        return score.adjudicate(name, [True] * n + [False] * (20 - n))

    def test_above_both_free_repairs(self):
        for n, verdict, thin in ((16, "holds", False), (15, "holds", True),
                                 (14, "refuted", True), (13, "refuted", False)):
            with self.subTest(n):
                r = self.row("ME-a", n)
                self.assertEqual((r["count"], r["verdict"], r["thin"], r["share"]),
                                 (n, verdict, thin, n / 20))

    def test_above_the_base(self):
        for n, verdict, thin in ((19, "holds", False), (18, "holds", True),
                                 (17, "refuted", True), (16, "refuted", False)):
            with self.subTest(n):
                r = self.row("ME-f", n)
                self.assertEqual((r["line"], r["verdict"], r["thin"]), (18, verdict, thin))

    def test_a_row_with_no_value(self):
        r = score.adjudicate("ME-c", None)
        self.assertEqual((r["verdict"], r["count"], r["thin"]), ("unadjudicable", None, None))
        self.assertEqual(PT.verdict(r), PT.NONE)
        self.assertIsNone(score.adjudicate("ME-c", [True] * 19)["count"])

    def test_the_prose_test_reads_the_rows(self):
        self.assertEqual(PT.verdict(self.row("ME-b", 15)), PT.HOLDS)
        self.assertEqual(PT.verdict(self.row("ME-b", 14)), PT.REFUTED)
        self.assertTrue(PT.thin_of(self.row("ME-b", 14)))
        self.assertEqual({PT.thread_of(r) for r in plan.ROWS}, {"ME"})
        self.assertTrue(all(PT.ROW.fullmatch(r) for r in plan.ROWS))

    def test_a_tie_counts_against(self):
        free = [{"told": {"traffic": 10}, "table": {"traffic": 9}}]
        self.assertEqual(score.above([{"traffic": 10, "base_traffic": 10}], free, "both"), [False])
        self.assertEqual(score.above([{"traffic": 11, "base_traffic": 10}], free, "both"), [True])
        self.assertEqual(score.above([{"traffic": 10, "base_traffic": 10}], free, "base"), [False])
        self.assertIsNone(score.above(None, free, "both"))


class TestTheChecks(unittest.TestCase):

    def test_the_models_path_names_no_truth(self):
        self.assertEqual(gates.MODEL_PATH, (REPO / "model_edit/texts.py",
                                            REPO / "model_edit/loop.py"))
        for path in gates.MODEL_PATH:
            self.assertEqual(edit_gates.names_leaked(path), [], path.name)

    def test_what_the_models_path_imports(self):
        def imported(name):
            out = set()
            for n in ast.walk(ast.parse((REPO / "model_edit" / name).read_text())):
                if isinstance(n, ast.Import):
                    out |= {a.name for a in n.names}
                elif isinstance(n, ast.ImportFrom):
                    out.add("." * n.level + (n.module or ""))
            return out - {"__future__", "typing", "json", "hashlib", "dataclasses"}
        self.assertEqual(imported("texts.py"), {"edit.lists", "harness.domain", "rung2.engine2"})
        self.assertEqual(imported("loop.py"), {"authorship.run", "edit", "edit.editor",
                                               "edit.lists", "."})

    def test_the_texts_and_the_request_are_the_plans(self):
        problems, sizes = gates.gate_texts()
        self.assertEqual(problems, [])
        self.assertGreater(sizes["system_characters"], 3000)
        self.assertEqual(gates.gate_request(), [])

    def test_one_change_from_one_list_to_another(self):
        a, b, c, x = TestWhereAChangePutsItsRule.a, TestWhereAChangePutsItsRule.b, \
            TestWhereAChangePutsItsRule.c, TestWhereAChangePutsItsRule.x
        self.assertEqual(gates.as_change((a, b, c), (a, x, c)), (1, 1, x))
        self.assertEqual(gates.as_change((a, b, c), (b, a, c)), (0, 1, a))
        self.assertEqual(gates.as_change((a, b, c), (x, a, c)), (1, 0, x))
        self.assertEqual(gates.as_change((a, b, c), (x, a, b)), (2, 0, x))
        with self.assertRaises(AssertionError):
            gates.as_change((a, b, c), (x, c, b))

    def test_what_must_hold_is_caught_when_it_does_not(self):
        billing = ticket(product="billing")
        r = play((rule(T1),), heard((billing, BIL)),
                 changes(change(rule(BIL, product="billing"), before="R01")))
        pts = M.points()
        self.assertEqual(gates.holds(pts, r), [])
        other = loop.Run((rule(T1),), r.decided, r.kept, r.asks, r.rows, r.heard)
        self.assertEqual(gates.holds(pts, other)[:2],
                         ["a fresh engine decides the last list otherwise",
                          "the last list is not decided as the loop read it"])
        wrong = loop.Run((rule(T1),), pts.decide((rule(T1),)), r.kept, r.asks, r.rows, r.heard)
        self.assertEqual(gates.holds(pts, wrong),
                         ["a noticed ticket ends decided against its notice"])

    def test_a_stand_in_that_knows_the_damage_writes_it_back(self):
        """`ME-g3`'s undoer on one of `PLAN_EDIT.md`'s bases with one damage."""
        who, level, k = gates.ONE[0]
        pol, b = M.policy_of(who), M.base(who, level)
        ch = M.channel(M.labels(pol), k)
        r = loop.play(M.points(), b.rules, ch, gates.undoer(pol, b, NAME), 1, plan.NOTICES, NAME)
        rows = {Rule(t, q) for _, t, q, _ in r.rows}
        self.assertEqual(tuple(x for x in r.rules if x not in rows), pol.rules)
        self.assertEqual(score.written_back(b, pol, r.rules), [True])


if __name__ == "__main__":
    unittest.main()
