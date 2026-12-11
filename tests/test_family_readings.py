"""
`family/readings.py` — three POST-RUN readings `PLAN_FAMILY.md` left free, no
figure of the reading.

What is pinned:
- the codebook: each code matched on sentences of its kind in both languages,
  and refused without one of its halves, across a sentence or inside a longer
  word; the groups parting `rest` and `account_billing`; the language of a
  reasoning, and none without one;
- answers on real tickets, a pass keeping one model's valid answers the
  reviewer reads, `PLAN_REVIEWER.md`'s rows read as deepseek's, and the refused
  answers, the first asks and first match's reasoning arm;
- the development counts recomputed on pass 1, which gate 2 reads;
- the kappa within cells, on pairs built by hand;
- the sixteen clauses at their edges, and clauses without value;
- the rows: `G-b` by `manual/score.py`'s rule and without value, the `RV` rows
  by `reviewer/score.py`'s, and gate 7 on rebuilt configurations;
- gates 1 to 6, each failing on its own;
- the record's fractions, its `_env`, and that it is POST-RUN;
- that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import json
import unittest
from fractions import Fraction
from pathlib import Path
from unittest import mock

from family import plan
from family import readings as R
from reviewer import names as RN
from reviewer import plan as RP
from whole import references

UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
WORLD = references._world()
F = Fraction
ES_TEXT = "El ticket tiene severidad 3. La cola es la de soporte. Por tanto la respuesta es esta."
EN_TEXT = "We need to route the ticket. The user wants help with the product and it is for us."


def ticket_at(rule: str) -> int:
    return next(t for t in range(len(WORLD[1])) if RN.governing(t, WORLD) == rule)


def row(ticket: int, action: str, model: str = "hy3", lane: str = "rv", reasoning: str = ES_TEXT,
        reask: int = 0, read: bool = True, **kw) -> dict:
    out = {"ticket": ticket, "model": model, "lane": lane, "reask": reask, "read": read,
           "payload": {"action": action}, "failure": None, "reasoning": reasoning,
           "served_by": plan.provider_name(model), "digest": f"d{ticket}", "session": "rv1",
           "asked_at": "2026-12-10T22:00:00Z", "keys": ["action"], "level": 1}
    out.update(kw)
    return out


def answers(n: int, **kw) -> list[dict]:
    """`n` answers as `answer` reads them, with defaults the clauses need."""
    base = {"model": "hy3", "ticket": 0, "language": "es", "ticket_language": "en",
            "keyword": False, "off_hours": False, "severity": 3, "group": "critical",
            "stratum": "rest", "named": "ONCALL_ESCALATION",
            "codes": {c: False for c in R.CODES}}
    return [dict(base, ticket=i, **kw) for i in range(n)]


class TestTheCodebook(unittest.TestCase):

    def matches(self, c, text):
        return R.spans(text)[c] is not None

    def check(self, c, matched, refused):
        for text in matched:
            with self.subTest(code=c, matched=text):
                self.assertTrue(self.matches(c, text))
        for text in refused:
            with self.subTest(code=c, refused=text):
                self.assertFalse(self.matches(c, text))

    def test_critical(self):
        self.check("CRITICAL",
                   ["Dado que es severity 1 (critica), la accion es ONCALL_ESCALATION.",
                    "La severidad es 1, asi que va a guardia.",
                    "So severity 1 + off_hours true => ONCALL_ESCALATION."],
                   ["ONCALL_ESCALATION es para incidentes criticos.",
                    "The severity is 1. ONCALL_ESCALATION takes it.",
                    "severity: 12 and ONCALL_ESCALATION."])

    def test_billing_line(self):
        self.check("BILLING_LINE",
                   ["product: billing -> BILLING_SPECIALIST es la accion.",
                    "Since the product is billing, BILLING_SPECIALIST fits.",
                    "El especialista de facturacion atiende el producto de facturacion."],
                   ["BILLING_SPECIALIST: cobros, facturas y pagos.",
                    "El producto es billing. Elijo BILLING_SPECIALIST."])

    def test_tech_product(self):
        self.check("TECH_PRODUCT",
                   ["Como es severity 3 y product mobile, T2_TECHNICAL es la cola.",
                    "A dashboard issue is technical, so second-level support takes it.",
                    "El soporte tecnico diagnostica fallos de la app movil."],
                   ["T2_TECHNICAL diagnostica incidencias.",
                    "T2 handles automobile parts.",
                    "The product is mobile. T2_TECHNICAL takes it."])

    def test_general_default(self):
        self.check("GENERAL_DEFAULT",
                   ["Por descarte, T1_GENERAL es la mas adecuada.",
                    "T1 is the default for general queries.",
                    "Dado que no tenemos certeza, T1 es el default."],
                   ["T1_GENERAL: consultas generales.",
                    "Nothing else fits. T1_GENERAL then."])

    def test_the_groups(self):
        queues = WORLD[4]
        rest = {g for g in queues if g not in RN.STRATUM_OF} | set(RN.STRATA["account_billing"])
        self.assertEqual(set(R.GROUP_OF), rest)
        self.assertEqual(sum(len(v) for v in R.GROUPS.values()), len(rest))
        for k, gs in R.GROUPS.items():
            with self.subTest(group=k):
                self.assertEqual(sorted({queues[g] for g in gs}), R.GROUP_QUEUES[k])
        self.assertEqual(R.READ_STRATA, (RN.REST, "account_billing"))

    def test_the_language(self):
        self.assertEqual(R.language(ES_TEXT), "es")
        self.assertEqual(R.language(EN_TEXT), "en")
        self.assertIsNone(R.language("   "))
        self.assertIsNone(R.language(None))


class TestTheAnswers(unittest.TestCase):

    def test_an_answer_at_a_critical_ticket(self):
        t = ticket_at("H08")
        x = R.answer(row(t, "ONCALL_ESCALATION",
                         reasoning="La severidad es 1, asi que la guardia lo atiende."),
                     "rv1", WORLD)
        self.assertEqual((x["governing"], x["group"], x["stratum"]), ("H08", "critical", "rest"))
        self.assertFalse(x["right"])
        self.assertTrue(x["codes"]["CRITICAL"])
        self.assertEqual(x["language"], "es")
        self.assertEqual(x["severity"], WORLD[1][t].severity)
        self.assertIn("CRITICAL", x["spans"])

    def test_a_pass_keeps_one_models_valid_answers_the_reviewer_reads(self):
        t = ticket_at("H12")
        rows = [row(t, "BILLING_SPECIALIST"), row(t, "T1_GENERAL", model="deepseek"),
                row(t + 1, "T1_GENERAL", read=False), row(t + 2, "NOT_A_QUEUE"),
                row(t + 3, "T1_GENERAL", served_by="DeepInfra"),
                row(t, "T1_GENERAL", lane="r")]
        got = R.read_session("rv1", rows, WORLD)
        self.assertEqual([(x["ticket"], x["model"]) for x in got], [(t, "hy3")])
        ref = R.read_session("rv1", rows, WORLD, R.REFERENCE)
        self.assertEqual([x["model"] for x in ref], ["deepseek"])

    def test_the_closed_rows_are_deepseeks(self):
        t = ticket_at("H09")
        r = row(t, "BILLING_SPECIALIST", model="deepseek")
        del r["model"], r["lane"]
        got = R.read_closed("pass1", [r], WORLD)
        self.assertEqual([(x["model"], x["group"]) for x in got],
                         [("deepseek", "billing_enterprise")])

    def test_refused_first_asks_and_first_match(self):
        rows = [row(1, "T1_GENERAL", reasoning=EN_TEXT, payload={'action":"T1_GENERAL"}': ""}),
                row(1, "T1_GENERAL", reask=1), row(2, "T2_TECHNICAL", reasoning=""),
                row(3, "T2_TECHNICAL", model="deepseek", payload={})]
        self.assertEqual([(x["ticket"], x["language"]) for x in R.refused(rows)], [(1, "en")])
        self.assertEqual([(x["ticket"], x["language"], x["valid"]) for x in R.first_asks(rows)],
                         [(1, "en", False), (2, None, True)])
        fm = [row(5, "T1_GENERAL", lane="r", session="fm1"),
              row(6, "T1_GENERAL", lane="r", session="fm2", payload={"T1_GENERAL": ""}),
              row(7, "T1_GENERAL", lane="q", session="fm1")]
        self.assertEqual([(x["ticket"], x["valid"]) for x in R.fm_answers(fm)],
                         [(5, True), (6, False)])


class TestDevelopment(unittest.TestCase):

    def test_the_counts_come_back_on_pass_1(self):
        records = {"rv1": json.loads(plan.ask_path("rv1").read_text())}
        self.assertEqual(R.jsonable(R.development(records, WORLD)), R.DEVELOPMENT)

    def test_the_split(self):
        self.assertEqual(R.DEVELOPMENT_SESSIONS, ("rv1",))
        self.assertEqual(R.HELD_OUT, ("rv2",))
        self.assertEqual(R.FM_SESSIONS, ("fm1", "fm2"))
        self.assertEqual(R.MIDNIGHT, "2026-12-11T00:00:00Z")


class TestKappaWithin(unittest.TestCase):

    def test_agreement_beyond_the_cells(self):
        same = [("a", True, True), ("a", False, False), ("b", True, True), ("b", False, False)]
        self.assertEqual(R.kappa_within(same), 1)
        coin = [("a", True, True), ("a", True, False), ("a", False, True), ("a", False, False)]
        self.assertEqual(R.kappa_within(coin), 0)

    def test_the_cells_take_what_they_explain(self):
        pairs = [("a", True, True)] * 3 + [("a", False, True)] + [("b", False, False)] * 3 + [
            ("b", True, False)]
        plain = RN.kappa([x for _, x, _ in pairs], [y for _, _, y in pairs])
        self.assertGreater(plain, 0)
        self.assertEqual(R.kappa_within(pairs), 0)

    def test_without_value(self):
        self.assertIsNone(R.kappa_within([]))
        self.assertIsNone(R.kappa_within([("a", True, True), ("b", False, False)]))


class TestTheExpectation(unittest.TestCase):

    def lang(self, held=None, dev=None, refused=None, fm=None, firsts=None):
        held = held if held is not None else self.held()
        dev = dev if dev is not None else held
        refused = refused if refused is not None else [{"language": "en"}] * 3 + [
            {"language": "es"}]
        fm = fm if fm is not None else [{"language": "es", "valid": True}] * 2 + [
            {"language": "en", "valid": False}]
        firsts = firsts if firsts is not None else [
            {"asked_at": "2026-12-10T23:00:00Z", "language": "es"},
            {"asked_at": "2026-12-11T00:30:00Z", "language": "es"}]
        return {c["clause"]: c for c in R.language_clauses(held, dev, refused, fm, firsts)}

    def held(self):
        out = []
        for lang in R.LANGUAGES:
            out += answers(2, ticket_language=lang, language="es")
            out += answers(1, ticket_language=lang, language="en")
        out += answers(3, keyword=True, language="en", ticket_language="xx")
        out += answers(1, keyword=True, language="es", ticket_language="xx")
        out += answers(5, off_hours=True, language="es", ticket_language="xx")
        out += answers(5, off_hours=True, language="en", ticket_language="xx")
        return [dict(x, ticket=i) for i, x in enumerate(out)]

    def test_every_language_clause_holding(self):
        got = self.lang()
        self.assertTrue(all(c["holds"] for c in got.values()), {k: c["holds"] for k, c in
                                                                 got.items()})

    def test_l1_l2_l3_at_their_edges(self):
        even = [x for x in self.held() if x["ticket_language"] != "fr"] + answers(
            1, ticket_language="fr", language="es") + answers(1, ticket_language="fr",
                                                              language="en")
        even = [dict(x, ticket=i) for i, x in enumerate(even)]
        self.assertFalse(self.lang(held=even)["L1"]["holds"])
        kw = self.held() + answers(2, keyword=True, language="es")
        kw = [dict(x, ticket=i) for i, x in enumerate(kw)]
        self.assertFalse(self.lang(held=kw)["L2"]["holds"])
        inh = answers(10, language="es")
        inh = inh[:9] + [dict(inh[9], language="en")]
        off = answers(5, off_hours=True, language="es") + answers(5, off_hours=True,
                                                                  language="es")
        off = off[:8] + [dict(x, language="en") for x in off[8:]]
        edge = [dict(x, ticket=i) for i, x in enumerate(inh + off)]
        got = self.lang(held=edge)["L3"]
        self.assertEqual(got["reading"], F(1, 10))
        self.assertTrue(got["holds"])

    def test_l4_reads_both_passes(self):
        held = self.held()
        flipped = [dict(x, language="en" if x["language"] == "es" else "es") for x in held]
        self.assertFalse(self.lang(held=held, dev=flipped)["L4"]["holds"])
        self.assertEqual(self.lang(held=held, dev=held)["L4"]["reading"], 1)

    def test_l5_to_l8_at_their_edges(self):
        self.assertTrue(self.lang()["L5"]["holds"])
        two = [{"language": "en"}, {"language": "es"}]
        self.assertFalse(self.lang(refused=two)["L5"]["holds"])
        half = [{"language": "es", "valid": True}, {"language": "en", "valid": False}]
        self.assertFalse(self.lang(fm=half)["L6"]["holds"])
        self.assertFalse(self.lang(fm=half + [{"language": "es", "valid": False}])["L7"]["holds"])
        apart = [{"asked_at": "2026-12-10T23:00:00Z", "language": "es"}] * 9 + [
            {"asked_at": "2026-12-10T23:00:00Z", "language": "en"}] + [
            {"asked_at": "2026-12-11T00:30:00Z", "language": "es"}] * 4 + [
            {"asked_at": "2026-12-11T00:30:00Z", "language": "en"}]
        got = self.lang(firsts=apart)["L8"]
        self.assertEqual(got["reading"], F(1, 10))
        self.assertTrue(got["holds"])

    def away(self, held, reference=None):
        reference = reference if reference is not None else answers(4, group="free_low",
                                                                   named="T1_GENERAL")
        return {c["clause"]: c for c in R.elsewhere_clauses(held, reference)}

    def elsewhere(self):
        codes = lambda **kw: {c: kw.get(c, False) for c in R.CODES}
        out = answers(3, named="ONCALL_ESCALATION", codes=codes(CRITICAL=True))
        out += answers(1, named="BILLING_SPECIALIST")
        out += answers(3, group="billing_default", named="BILLING_SPECIALIST",
                       codes=codes(BILLING_LINE=True))
        out += answers(1, group="billing_enterprise", named="ACCOUNT_MANAGER")
        out += answers(2, group="free_low", severity=4, named="SELF_SERVICE_DEFLECT")
        out += answers(1, group="free_low", severity=4, named="T1_GENERAL", language="en")
        out += answers(3, group="free_low", severity=3, named="T2_TECHNICAL",
                       codes=codes(TECH_PRODUCT=True))
        out += answers(2, group="defaults", named="T1_GENERAL", language="en")
        return [dict(x, ticket=i) for i, x in enumerate(out)]

    def test_every_elsewhere_clause_holding(self):
        got = self.away(self.elsewhere())
        self.assertTrue(all(c["holds"] for c in got.values()), {k: c["holds"] for k, c in
                                                                 got.items()})
        self.assertEqual(got["E1"]["reading"], F(3, 4))
        self.assertEqual(got["E3"]["reading"], F(3, 4))
        self.assertEqual(got["E5"]["reading"], F(2, 3))
        self.assertEqual(got["E2"]["share"]["count"], 3)

    def test_elsewhere_clauses_failing(self):
        held = self.elsewhere()
        one_more = held + [dict(held[0], ticket=99, named="T2_TECHNICAL")]
        self.assertFalse(self.away(one_more)["E1"]["holds"])
        edge = answers(3, group="free_low", named="T2_TECHNICAL") + answers(
            9, group="free_low", named="T1_GENERAL")
        self.assertTrue(self.away(held, edge)["E7"]["holds"])
        ref_t2 = answers(4, group="free_low", named="T2_TECHNICAL") + answers(
            8, group="free_low", named="T1_GENERAL")
        got = self.away(held, ref_t2)
        self.assertEqual(got["E7"]["deepseek"]["count"], 4)
        self.assertFalse(got["E7"]["holds"])
        english_t2 = [dict(x, language="en") if x["named"] == "T2_TECHNICAL" else x for x in held]
        self.assertFalse(self.away(english_t2)["E8"]["holds"])
        t1_tech = [dict(x, codes=dict(x["codes"], TECH_PRODUCT=True))
                   if x["named"] == "T1_GENERAL" else x for x in held]
        self.assertFalse(self.away(t1_tech)["E6"]["holds"])

    def test_clauses_without_value_fail(self):
        empty = self.lang(held=[], dev=[], refused=[], fm=[], firsts=[])
        self.assertFalse(any(c["holds"] for c in empty.values()))
        self.assertFalse(any(c["holds"] for c in self.away([], []).values()))

    def test_the_lines(self):
        self.assertEqual((R.L1_LINE, R.L2_LINE, R.L3_GAP, R.L4_LINE),
                         (F(1, 2), F(1, 2), F(1, 10), F(1, 4)))
        self.assertEqual((R.L5_LINE, R.L6_LINE, R.L7_LINE, R.L8_BAND),
                         (F(3, 4), F(1, 2), F(3, 4), F(1, 10)))
        self.assertEqual((R.E1_LINE, R.E2_LINE, R.E3_LINE, R.E4_LINE, R.E5_GAP),
                         (F(3, 4), F(3, 4), F(3, 4), F(3, 4), F(1, 5)))
        self.assertEqual((R.E6_T2, R.E6_T1, R.E7_HY3, R.E7_REFERENCE, R.E8_GAP),
                         (F(3, 4), F(1, 2), F(1, 3), F(1, 4), F(1, 10)))


class TestTheRows(unittest.TestCase):

    def test_g_b_by_manuals_rule(self):
        asks = ([{"id": f"a{i}", "level": 1, "valid": True, "space": F(1, 2),
                  "macro_recall": F(1, 2), "recall": {q: {"right": 1, "of": 2} for q in
                                                      R.RECALL_QUEUES}} for i in range(3)]
                + [{"id": f"b{i}", "level": 0, "valid": True, "space": F(1, 2),
                    "macro_recall": F(2, 5), "recall": {q: {"right": 1, "of": 2} for q in
                                                        R.RECALL_QUEUES}} for i in range(3)])
        off = {"valid": 3, "reasoning": 0, "share": None, "no_value": False}
        with mock.patch.object(R, "compile_reads", return_value=asks), \
             mock.patch.object(R.FS, "off_rule", return_value=off):
            got = R.g_b([], "hy3")
        self.assertEqual(got["row"]["verdict"], "holds")
        self.assertEqual(got["row"]["statistic"], F(1, 10))
        with mock.patch.object(R, "compile_reads", return_value=asks), \
             mock.patch.object(R.FS, "off_rule", return_value=dict(off, no_value=True)):
            self.assertEqual(R.g_b([], "hy3")["row"]["verdict"], "unadjudicable")

    def run_out(self, share, outside, shuffled):
        p = {"model": {"share": share, "outside": outside},
             "abstaining": {"pool": 0, "of": 100, "in_fifty": 0}, "wrong_at_askable": 7}
        return {"models": {m: {"passes": {"pass1": p, "pass2": p},
                               "shuffled": {"pass1": {"wrong": 7, "shares": shuffled},
                                            "pass2": {"wrong": 7, "shares": shuffled}},
                               "leave_one_out": [{"share": share, "outside": outside}] * 50}
                           for m in R.KEYS}}

    def test_the_rv_rows_by_reviewers_rule(self):
        runs = {t: self.run_out(F(1, 2), 0, [F(3, 4)] * 25) for t in RP.L_RUNS}
        got = R.rv_rows(runs, "hy3")
        self.assertEqual(set(got), set(R.RV_ROWS))
        self.assertEqual(got["RV-b"]["verdict"], "refuted")
        self.assertEqual(got["RV-e"]["verdict"], "refuted")
        self.assertEqual(got["RV-c"]["verdict"], "holds")
        self.assertFalse(got["RV-c"]["thin"])
        runs = {t: self.run_out(F(1, 2), 0, [F(1, 4)] * 12 + [F(3, 4)] * 13) for t in RP.L_RUNS}
        got = R.rv_rows(runs, "hy3")["RV-c"]
        self.assertEqual((got["verdict"], got["thin"]), ("holds", True))
        runs[RP.L_RUNS[2]] = self.run_out(F(1, 2), 0, [F(1, 4)] * 25)
        self.assertEqual(R.rv_rows(runs, "hy3")["RV-c"]["verdict"], "refuted")

    def test_gate_7_reads_the_record(self):
        mine = {t: self.run_out(F(1, 2), 5, []) for t in RP.L_RUNS}
        kept = {"runs": {t: {"models": {m: {
            "passes": {p: {"model": {"share": "1/2", "outside": 5}, "wrong_at_askable": 7,
                           "abstaining": {"in_fifty": 0}} for p in ("pass1", "pass2")},
            "leave_one_out": [{"share": "1/2", "outside": 5}] * 50} for m in R.KEYS}}
            for t in RP.L_RUNS}}
        self.assertTrue(R.rebuilt(mine, kept))
        kept["runs"][RP.L_RUNS[0]]["models"]["hy3"]["passes"]["pass2"]["model"]["share"] = "1/3"
        self.assertFalse(R.rebuilt(mine, kept))
        kept["runs"][RP.L_RUNS[0]]["models"]["hy3"]["passes"]["pass2"]["model"]["share"] = "1/2"
        kept["runs"][RP.L_RUNS[1]]["models"]["deepseek"]["leave_one_out"][3] = {
            "share": "1/2", "outside": 4}
        self.assertFalse(R.rebuilt(mine, kept))


class TestTheGates(unittest.TestCase):

    def setUp(self):
        self.t = ticket_at("H24")

    def records(self):
        rv = lambda: {"rows": [row(self.t, "T2_TECHNICAL"),
                               row(self.t, "T1_GENERAL", model="deepseek", reasoning=EN_TEXT)]}
        fm = lambda s: {"rows": [row(i, "T1_GENERAL", lane="r", session=s) for i in range(171)]}
        return {"rv1": rv(), "rv2": rv(), "fm1": fm("fm1"), "fm2": fm("fm2"),
                "compile": {"rows": []}}

    def stage_c(self, space="1/2"):
        return {"FA-g": {"compile": {"by_model": {m: {"asks": [
            {"valid": True, "level": 1, "space": space}]} for m in R.KEYS}}}}

    def names(self, es=1):
        counts = {s: {"es": {"answers": 0}, "en": {"answers": 0}} for s in RN.ALL_STRATA}
        counts[RN.REST]["es"]["answers"] = es
        return {"by_language": {"rv1": counts}}

    def run_gates(self, records, stage_c=None, names=None, dev=None, group_of=None):
        dev = R.DEVELOPMENT if dev is None else dev
        reads = [{"valid": True, "space": F(1, 2)}]
        with mock.patch.object(plan, "N_TICKETS", 1), \
             mock.patch.object(R, "development", return_value=dev), \
             mock.patch.object(R, "compile_reads", return_value=reads), \
             mock.patch.object(R, "GROUP_OF", group_of or R.GROUP_OF):
            return {g["gate"]: g["passes"]
                    for g in R.gates(records, stage_c or self.stage_c(), names or self.names(),
                                     WORLD)}

    def test_every_gate_passing(self):
        got = self.run_gates(self.records())
        self.assertEqual(got, {k: True for k in range(1, 7)})

    def test_each_gate_failing(self):
        ok = {k: True for k in range(1, 7)}
        r = self.records()
        r["rv2"]["rows"][1]["digest"] = "another"
        self.assertEqual(self.run_gates(r), {**ok, 1: False})
        r = self.records()
        r["rv2"]["rows"].append(row(self.t, "T2_TECHNICAL", reask=1))
        self.assertEqual(self.run_gates(r), {**ok, 1: False})
        self.assertEqual(self.run_gates(self.records(), dev={}), {**ok, 2: False})
        less = {k: v for k, v in R.GROUP_OF.items() if k != "H27"}
        self.assertEqual(self.run_gates(self.records(), group_of=less), {**ok, 3: False})
        self.assertEqual(self.run_gates(self.records(), names=self.names(es=2)), {**ok, 4: False})
        self.assertEqual(self.run_gates(self.records(), stage_c=self.stage_c("1/3")),
                         {**ok, 5: False})
        r = self.records()
        r["fm2"]["rows"][7]["reasoning"] = " "
        self.assertEqual(self.run_gates(r), {**ok, 6: False})
        r = self.records()
        r["fm1"]["rows"].pop()
        self.assertEqual(self.run_gates(r), {**ok, 6: False})


class TestTheRecord(unittest.TestCase):

    def test_fractions_and_env(self):
        got = R.record_of({"passes": True}, [], {"language": {"expectation": [
            {"clause": "L1", "holds": True, "reading": F(1, 3)}]}})
        self.assertEqual(next(iter(got)), "_env")
        self.assertEqual(got["language"]["expectation"][0]["reading"],
                         {"fraction": "1/3", "value": 1 / 3})
        self.assertEqual(got["constants"]["E7_REFERENCE"], "1/4")
        self.assertEqual(len(got["constants"]), 18)
        self.assertEqual(got["held_out"], ["rv2"])
        self.assertEqual(got["codebook"]["patterns"], R.PATTERNS)

    def test_exact_keeps_the_counts(self):
        self.assertEqual(R.counted(answers(4), lambda x: x["ticket"] < 3),
                         {"fraction": "3/4", "decimal": 0.75, "count": 3, "of": 4})
        self.assertIsNone(R.counted([], lambda x: True))

    def test_it_is_post_run(self):
        self.assertIn("POST-RUN", R.PROVENANCE)
        self.assertIn("before the reading ran", R.PROVENANCE)
        self.assertEqual(R.record_path(), plan.OUT / "readings.json")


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
                    R.main(argv)
                read.assert_not_called()
                write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
