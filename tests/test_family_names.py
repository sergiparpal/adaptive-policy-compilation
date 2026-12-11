"""
`family/names.py` — the POST-RUN reading of why hy3 names what it names, no
figure of the reading.

What is pinned:
- the codebook: every code is `reviewer/names.py`'s pattern or a Spanish
  alternative, so deepseek's sentences still match; each alternative matched on
  Spanish sentences of the kind it reads and refused without its negation or
  its object, across a sentence or inside a longer word; *fallo* and *failure*
  read as deepseek's *bug*; and the language of a reasoning;
- answers on real tickets of hy3's pass 1, and that a pass's reading keeps only
  hy3's valid answers the reviewer reads, or deepseek's when asked;
- the development counts recomputed on hy3's pass 1, which gate 4 reads;
- the seven clauses on answers built by hand, each at its edges, `F7` on both
  models, and clauses without value;
- the five gates, each failing on its own;
- the record's fractions, its `_env`, and that it is POST-RUN;
- that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import json
import unittest
from fractions import Fraction
from pathlib import Path
from unittest import mock

from family import names as N
from family import plan
from reviewer import names as RN
from whole import references

UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
WORLD = references._world()
F = Fraction


def rv1_rows() -> list[dict]:
    return json.loads(plan.ask_path("rv1").read_text())["rows"]


class TestTheCodebook(unittest.TestCase):

    def matches(self, c, text):
        return N.spans(text)[c] is not None

    def check(self, c, matched, refused):
        for text in matched:
            with self.subTest(code=c, matched=text):
                self.assertTrue(self.matches(c, text))
        for text in refused:
            with self.subTest(code=c, refused=text):
                self.assertFalse(self.matches(c, text))

    def test_the_codes_are_reviewer_names(self):
        self.assertEqual(N.CODES, RN.CODES)
        self.assertEqual(set(N.ES), set(RN.CODES))
        for c in N.CODES:
            with self.subTest(code=c):
                self.assertEqual(N.PATTERNS[c], f"(?:{RN.PATTERNS[c]})|(?:{N.ES[c]})")

    def test_deepseeks_sentences_still_match(self):
        for c, text in (("LINE", "Possible breaches, unauthorized access, vulnerabilities."),
                        ("ASIDE", "The security keyword overrides the low severity."),
                        ("UNSEEN_T3", "We don't know if it's a bug or a technical issue."),
                        ("LADDER", "T2_TECHNICAL first, then T3 if it turns out to be a bug."),
                        ("UNSEEN_AM", "There's no indication of churn risk."),
                        ("NOT_COMMERCIAL", "This is a technical issue, not commercial."),
                        ("PRIOR_CHURN", "High number of tickets could indicate a churn risk.")):
            with self.subTest(code=c):
                self.assertTrue(self.matches(c, text))
                self.assertIsNotNone(RN.spans(text)[c])

    def test_line(self):
        self.check("LINE", ("Podria ser un acceso no autorizado.",
                            "Posibles brechas, accesos indebidos o vulnerabilidades."),
                   ("La cuenta esta autorizada.", "Es un ticket de seguridad."))

    def test_aside(self):
        self.check("ASIDE",
                   ("Debe ir a seguridad, independientemente de la severidad.",
                    "Aunque la severidad es baja (4) y el tier es free, tiene la palabra clave.",
                    "La palabra clave manda sobre la gravedad."),
                   ("Aunque es un ticket de seguridad, va a SECURITY_INCIDENT.",
                    "La severidad es baja.",
                    "Aunque es de seguridad. La severidad es baja."))

    def test_unseen_t3(self):
        self.check("UNSEEN_T3",
                   ("No sabemos si es un fallo de codigo.",
                    "No tenemos informacion de que sea un fallo que necesite investigacion de "
                    "código.",
                    "El ticket no especifica que necesite un ingeniero.",
                    "No hay indicación de que sea un bug.",
                    "We don't know if it's a failure needing code investigation.",
                    "Podria ser T3 a menos que se indique que es un bug.",
                    "No esta claro si hace falta un ingeniero."),
                   ("Es un fallo del codigo; va a T3_ENGINEERING.",
                    "T3_ENGINEERING: fallos del producto que necesitan que un ingeniero "
                    "investigue el codigo.",
                    "No sabemos el plan del cliente. T3 es para fallos.",
                    "No sabemos si es una consulta de facturacion.",
                    "No es un fallo crítico."))

    def test_ladder(self):
        self.check("LADDER",
                   ("El triaje enviaria a T2_TECHNICAL primero para diagnosticar.",
                    "Si hace falta, T2 lo escalaria a T3.",
                    "Inicialmente T2 deberia diagnosticarlo."),
                   ("T2_TECHNICAL: soporte tecnico de segundo nivel.",
                    "T1_GENERAL: primer nivel.",
                    "No es ONCALL_ESCALATION. T3 es ingenieria."))

    def test_product_t3(self):
        self.check("PRODUCT_T3",
                   ("Las integraciones pueden necesitar un ingeniero.",
                    "Un fallo de la api iria a T3_ENGINEERING."),
                   ("El producto es integraciones.",
                    "T3 es para ingenieria. El producto es api."))

    def test_unseen_am(self):
        self.check("UNSEEN_AM",
                   ("No hay indicador de riesgo de baja.",
                    "No dice que sea relación comercial.",
                    "No hay indicación de riesgo de churn, solo 11 tickets previos."),
                   ("ACCOUNT_MANAGER es para cuentas en riesgo de darse de baja.",
                    "No hay indicación de que sea un bug.",
                    "No hay indicador. El riesgo importa."))

    def test_not_commercial(self):
        self.check("NOT_COMMERCIAL",
                   ("Un ticket técnico de dashboard no es relacion comercial.",
                    "El gestor de cuenta es para relación comercial, no para resolver incidencias "
                    "técnicas."),
                   ("ACCOUNT_MANAGER lleva la relacion comercial.",
                    "No es un problema técnico.",
                    "Es técnico. No es comercial."))

    def test_prior_churn(self):
        self.check("PRIOR_CHURN",
                   ("Muchos tickets previos, pero no indica riesgo de baja.",
                    "Con 14 tickets el cliente podria estar frustrado.",
                    "Contactos reiterados sugieren un cliente descontento."),
                   ("Tickets previos: 3.",
                    "El riesgo es alto.",
                    "Tickets previos: 9. El cliente puede darse de baja."))

    def test_the_language(self):
        self.assertEqual(N.language("El ticket es de un cliente que no es enterprise."), "es")
        self.assertEqual(N.language("The ticket is not for the security queue."), "en")
        self.assertEqual(N.language(None), "en")


def row(ticket, named, reasoning="r", model="hy3", **kw):
    r = {"ticket": ticket, "model": model, "lane": "rv", "read": True,
         "payload": {"action": named}, "failure": None,
         "served_by": plan.provider_name(model), "reasoning": reasoning,
         "digest": f"d{ticket}"}
    r.update(kw)
    return r


class TestTheAnswers(unittest.TestCase):

    def test_an_answer_at_t3s_products(self):
        x = N.answer(row(1102, "T2_TECHNICAL", "No sabemos si es un fallo de codigo."),
                     "rv2", WORLD)
        self.assertEqual((x["governing"], x["stratum"], x["right"], x["language"]),
                         ("H15", "t3_products", False, "es"))
        self.assertEqual({c for c, v in x["codes"].items() if v}, {"UNSEEN_T3"})

    def test_a_pass_keeps_hy3s_valid_answers_the_reviewer_reads(self):
        rows = [row(1102, "T2_TECHNICAL"), row(761, "T2_TECHNICAL", read=False),
                row(356, "T2_TECHNICAL", failure="boom"),
                row(31, "T2_TECHNICAL", served_by="DeepInfra"),
                row(290, "T2_TECHNICAL", payload={}),
                row(1338, "SECURITY_INCIDENT", model="deepseek"),
                row(1319, "T1_GENERAL", lane="q")]
        self.assertEqual([x["ticket"] for x in N.read_session("rv2", rows, WORLD)], [1102])
        self.assertEqual([x["ticket"] for x in N.read_session("rv2", rows, WORLD, "deepseek")],
                         [1338])


class TestDevelopment(unittest.TestCase):

    def test_the_counts_come_back_on_hy3s_pass_1(self):
        self.assertEqual(N.development(rv1_rows(), WORLD), N.DEVELOPMENT)

    def test_the_split(self):
        self.assertEqual((N.DEVELOPMENT_SESSIONS, N.HELD_OUT), (("rv1",), ("rv2",)))
        self.assertEqual((N.MODEL, N.REFERENCE), ("hy3", "deepseek"))


def ans(stratum, named=None, ticket=0, **codes):
    queue = RN.STRATUM_QUEUES.get(stratum, "T1_GENERAL")
    named = named or "T2_TECHNICAL"
    return {"ticket": ticket, "stratum": stratum, "named": named, "right": named == queue,
            "codes": {c: bool(codes.get(c)) for c in N.CODES}}


def pairs(held_codes, dev_codes, stratum="t3_products"):
    held = [ans(stratum, ticket=i, UNSEEN_T3=c) for i, c in enumerate(held_codes)]
    dev = [ans(stratum, ticket=i, UNSEEN_T3=c) for i, c in enumerate(dev_codes)]
    return held, dev


def holding():
    """hy3's pass 2, its pass 1 and deepseek's pass 2, on which every clause holds."""
    held, dev = pairs([True, True, False, False], [True, False, True, False])
    held += [ans("exception", "SECURITY_INCIDENT", LINE=True, ASIDE=True),
             ans("t2_products", UNSEEN_T3=True), ans("t2_products"),
             ans("churn", UNSEEN_AM=True), ans("churn", "ACCOUNT_MANAGER")]
    reference = [ans("t3_products", LADDER=True), ans("t3_products")]
    return held, dev, reference


class TestTheExpectation(unittest.TestCase):

    def verdicts(self, held, dev=(), reference=()):
        return {c["clause"]: c["holds"]
                for c in N.expectation(list(held), list(dev), list(reference))}

    def with_(self, extra, stratum):
        held, dev, ref = holding()
        held = [x for x in held if x["stratum"] != stratum]
        return self.verdicts(held + extra, dev, ref)

    def test_every_clause_holding(self):
        got = self.verdicts(*holding())
        self.assertEqual(sorted(got), ["F1", "F2", "F3", "F4", "F5", "F6", "F7"])
        self.assertTrue(all(got.values()))

    def test_f1_and_f2(self):
        for n, want in ((17, True), (16, False)):
            xs = [ans("exception", "SECURITY_INCIDENT", LINE=i < n, ASIDE=True)
                  for i in range(20)]
            with self.subTest(f1=n):
                self.assertEqual(self.with_(xs, "exception")["F1"], want)
        for n, want in ((4, True), (3, False)):
            xs = [ans("exception", "SECURITY_INCIDENT", LINE=True, ASIDE=i < n)
                  for i in range(5)]
            with self.subTest(f2=n):
                self.assertEqual(self.with_(xs, "exception")["F2"], want)

    def test_f3_and_f4(self):
        held, dev = pairs([True] * 10 + [False] * 10, [True] * 10 + [False] * 10)
        for t2, want in ((7, True), (13, True), (6, False), (14, False)):
            xs = [ans("t2_products", UNSEEN_T3=i < t2) for i in range(20)]
            with self.subTest(f4=t2):
                got = self.verdicts(held + xs, dev)
                self.assertEqual(got["F4"], want)
                self.assertTrue(got["F3"])
        held, dev = pairs([True, False, False], [True, False, False])
        self.assertFalse(self.verdicts(held, dev)["F3"])

    def test_f5_reads_the_other_queues(self):
        for xs, want in (([ans("churn", UNSEEN_AM=True), ans("churn")], True),
                         ([ans("churn", UNSEEN_AM=True), ans("churn"), ans("churn")], False),
                         ([ans("churn", UNSEEN_AM=True), ans("churn", "ACCOUNT_MANAGER"),
                           ans("churn", "ACCOUNT_MANAGER")], True)):
            with self.subTest(f5=len(xs)):
                self.assertEqual(self.with_(xs, "churn")["F5"], want)

    def test_f6_at_its_line(self):
        a = [True] * 5 + [False] * 5
        for b, want in (([True] * 3 + [False] * 2 + [True] * 2 + [False] * 3, True),
                        ([True] * 4 + [False] + [True] + [False] * 4, False)):
            held, dev = pairs(b, a)
            with self.subTest(kappa=b):
                self.assertEqual(self.verdicts(held, dev)["F6"], want)

    def test_f7_reads_both_models(self):
        held = [ans("t3_products", LADDER=i < 1) for i in range(10)]
        ref = [ans("t3_products", LADDER=i < 1) for i in range(4)]
        self.assertTrue(self.verdicts(held, [], ref)["F7"])
        held2 = [ans("t3_products", LADDER=i < 2) for i in range(10)]
        self.assertFalse(self.verdicts(held2, [], ref)["F7"])
        ref2 = [ans("t3_products", LADDER=i < 1) for i in range(5)]
        self.assertFalse(self.verdicts(held, [], ref2)["F7"])
        self.assertFalse(self.verdicts(held, [], [])["F7"])

    def test_clauses_without_value_fail(self):
        self.assertFalse(any(self.verdicts([], [], []).values()))
        held, dev, ref = holding()
        self.assertFalse(self.verdicts(held, [], ref)["F6"])

    def test_the_lines(self):
        self.assertEqual((N.F1_LINE, N.F2_LINE, N.F3_LINE, N.F4_BAND, N.F5_LINE, N.F6_LINE,
                          N.F7_HY3, N.F7_REFERENCE),
                         (F(17, 20), F(4, 5), F(1, 2), F(3, 20), F(1, 2), F(1, 5), F(1, 10),
                          F(1, 4)))
        self.assertEqual((N.F1_LINE, N.F2_LINE, N.F3_LINE, N.F4_BAND, N.F5_LINE, N.F6_LINE),
                         (RN.N1_LINE, RN.N2_LINE, RN.N3_LINE, RN.N4_BAND, RN.N5_LINE,
                          RN.N6_LINE))


class TestTheGates(unittest.TestCase):

    def records(self):
        return {p: {"rows": [row(1102, "T2_TECHNICAL"), row(1102, "T2_TECHNICAL",
                                                             model="deepseek")]}
                for p in N.PASSES}

    def stage_c(self, named=None):
        named = named or {"T2_TECHNICAL": 1}
        return {"FA-g": {"reviewer": {"strata": {"hy3": {
            p: {"t3_products": {"named": named}} for p in ("pass1", "pass2")}}}}}

    def run_gates(self, records, stage_c, dev=None, found=None):
        dev = N.DEVELOPMENT if dev is None else dev
        found = found or (RN.STRUCTURE, {s: [q] for s, q in RN.STRATUM_QUEUES.items()})
        strata = lambda rows, world: {"t3_products": {"T2_TECHNICAL": 1}}
        with mock.patch.object(plan, "N_TICKETS", 1), \
             mock.patch.object(N, "ABSTAINING", {"rv1": 0, "rv2": 0}), \
             mock.patch.object(N, "strata_of", side_effect=strata), \
             mock.patch.object(N, "development", return_value=dev), \
             mock.patch.object(RN, "structure", return_value=found):
            return {g["gate"]: g["passes"] for g in N.gates(records, stage_c, WORLD)}

    def test_every_gate_passing(self):
        self.assertTrue(all(self.run_gates(self.records(), self.stage_c()).values()))

    def test_each_gate_failing(self):
        ok = {1: True, 2: True, 3: True, 4: True, 5: True}
        r = self.records()
        r["rv2"]["rows"][0]["digest"] = "another"
        self.assertEqual(self.run_gates(r, self.stage_c()), {**ok, 1: False})
        r = self.records()
        r["rv1"]["rows"][0]["served_by"] = "DeepInfra"
        self.assertEqual(self.run_gates(r, self.stage_c()), {**ok, 1: False})
        r = self.records()
        r["rv1"]["rows"][0]["read"] = False
        self.assertEqual(self.run_gates(r, self.stage_c()), {**ok, 1: False})
        self.assertEqual(self.run_gates(self.records(), self.stage_c({"T2_TECHNICAL": 2})),
                         {**ok, 2: False})
        r = self.records()
        r["rv2"]["rows"][0]["reasoning"] = "  "
        self.assertEqual(self.run_gates(r, self.stage_c()), {**ok, 3: False})
        self.assertEqual(self.run_gates(self.records(), self.stage_c(), dev={}), {**ok, 4: False})
        wrong = (dict(RN.STRUCTURE, exception=50), {s: [q] for s, q in RN.STRATUM_QUEUES.items()})
        self.assertEqual(self.run_gates(self.records(), self.stage_c(), found=wrong),
                         {**ok, 5: False})

    def test_deepseeks_rows_are_not_hy3s(self):
        r = self.records()
        r["rv1"]["rows"][1]["served_by"] = "Baidu"
        r["rv2"]["rows"][1]["reasoning"] = ""
        self.assertTrue(all(self.run_gates(r, self.stage_c()).values()))

    def test_the_abstaining_tickets(self):
        self.assertEqual(N.ABSTAINING, {"rv1": 1, "rv2": 0})


class TestTheRecord(unittest.TestCase):

    def test_fractions_and_env(self):
        got = N.record_of({"passes": True}, [], [], [], {"rv1": [], "rv2": []},
                          [{"clause": "F1", "holds": True, "reading": F(1, 3)}])
        self.assertEqual(next(iter(got)), "_env")
        self.assertEqual(got["expectation"][0]["reading"], {"fraction": "1/3", "value": 1 / 3})
        self.assertEqual(got["constants"]["F7_HY3"], "1/10")
        self.assertEqual(got["held_out"], ["rv2"])
        self.assertEqual(got["codebook"]["reference_patterns"], RN.PATTERNS)

    def test_it_is_post_run(self):
        self.assertIn("POST-RUN", N.PROVENANCE)
        self.assertIn("before the reading ran", N.PROVENANCE)
        self.assertEqual(N.record_path(), plan.OUT / "names.json")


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
                    N.main(argv)
                read.assert_not_called()
                write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
