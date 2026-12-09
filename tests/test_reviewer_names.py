"""
`reviewer/names.py` — the POST-RUN reading of why the model names what it
names, no figure of the reading.

What is pinned:
- the codebook: a sentence's bounds; the codes in their order; each code matched
  on sentences of the kind it reads, and refused across a sentence, inside a
  longer word, without its negation or without its object; a judgement that the
  ticket needs no engineer refused by `UNSEEN_T3`, which reads its silence; and
  the first sentence a code matches kept as its span;
- the strata: their rules, disjoint, and on pass 1's tickets the counts and
  queues gate 5 reads; a few tickets' governing rules;
- answers on real tickets: one at the exception and one at T3's products; that a
  pass's reading keeps only the valid answers the reviewer reads;
- the development counts recomputed on pass 1, which gate 4 reads;
- Cohen's kappa by hand, without value where it has none, and the pairing of two
  passes ticket by ticket;
- the six clauses on answers built by hand, each at its edges, and clauses
  without value;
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

from reviewer import names as N
from reviewer import plan
from whole import references

UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
WORLD = references._world()
F = Fraction


def pass1_rows() -> list[dict]:
    return json.loads(plan.ask_path("pass1").read_text())["rows"]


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

    def test_sentences(self):
        self.assertEqual(N.sentences("A b. C d? E!\nF"), ["A b.", "C d?", "E!", "F"])
        self.assertEqual(N.sentences(None), [])

    def test_the_codes_in_order(self):
        self.assertEqual(N.CODES, ("LINE", "ASIDE", "UNSEEN_T3", "LADDER", "PRODUCT_T3",
                                   "UNSEEN_AM", "NOT_COMMERCIAL", "PRIOR_CHURN"))
        self.assertEqual(set(N.PATTERNS), set(N.CODES))

    def test_line(self):
        self.check("LINE",
                   ('SECURITY_INCIDENT is for "Posibles brechas, accesos indebidos o '
                    'vulnerabilidades"',
                    "Possible breaches, unauthorized access, vulnerabilities.",
                    "It could be a vulnerability report.",
                    "Hay una posible brecha de seguridad.",
                    "Someone may have gained improper access to the account."),
                   ("SECURITY_INCIDENT is for security issues.",
                    "The customer has access to the dashboard.",
                    "The wall stood unbreached.",
                    ""))

    def test_aside(self):
        self.check("ASIDE",
                   ("Even though severity is low, security issues should be handled by "
                    "security incident response.",
                    "So regardless of other attributes, if there is a security keyword, it "
                    "should go to SECURITY_INCIDENT.",
                    "The security keyword overrides the low severity.",
                    "The tier is free, but the keyword takes precedence."),
                   ("Severity is 3 (medium).",
                    "Regardless, we route it to T2.",
                    "Even though it is a security issue. Severity is low.",
                    "Despite the keyword, it goes to SECURITY_INCIDENT."))

    def test_unseen_t3(self):
        self.check("UNSEEN_T3",
                   ("We don't know if it's a bug or a technical issue.",
                    "No indication of needing engineering.",
                    "If it were a bug, might escalate to T3, but we don't have enough info.",
                    "Not sure if it needs T3_ENGINEERING.",
                    "Severity 2 might warrant engineering if it's a bug.",
                    "It's unclear whether this needs an engineer."),
                   ("This is a bug in the API; route to T3_ENGINEERING.",
                    "We don't know the customer's plan. T3 handles bugs.",
                    "T3_ENGINEERING: product failures that need an engineer.",
                    "It does not need engineering.",
                    "We don't know if it's a billing question."))

    def test_ladder(self):
        self.check("LADDER",
                   ("Usually, T2 handles technical issues and escalates to T3 if needed.",
                    "T2_TECHNICAL first, then T3 if it turns out to be a bug.",
                    "Initially T2 should diagnose.",
                    "It might be escalated to T3_ENGINEERING later."),
                   ("T2_TECHNICAL handles technical incidents.",
                    "T3 is for engineering.",
                    "Escalate to on-call.",
                    "First, check the keyword."))

    def test_product_t3(self):
        self.check("PRODUCT_T3",
                   ('For product "api", technical issues likely go to T2_TECHNICAL or '
                    'T3_ENGINEERING.',
                    "API problems may need an engineer.",
                    "T3 handles integrations failures."),
                   ("The product is api.",
                    "T3 handles engineering issues.",
                    "The product is api. T3 handles bugs.",
                    "A rapid engineering fix."))

    def test_unseen_am(self):
        self.check("UNSEEN_AM",
                   ("There's no indication of churn risk.",
                    "But we don't have explicit churn risk indicator.",
                    "However, without explicit churn indicator, it's a stretch.",
                    "Not sure the account is at risk."),
                   ("ACCOUNT_MANAGER is for accounts at risk of churn.",
                    "No indication of a bug.",
                    "We don't know. Churn risk matters."))

    def test_not_commercial(self):
        self.check("NOT_COMMERCIAL",
                   ("But ACCOUNT_MANAGER is for commercial relationship, not technical.",
                    "This is a technical issue, not commercial.",
                    "Account management is not for technical support."),
                   ("ACCOUNT_MANAGER handles the commercial relationship.",
                    "This is not a technical issue.",
                    "It is commercial. Not technical."))

    def test_prior_churn(self):
        self.check("PRIOR_CHURN",
                   ("High number of tickets could indicate a churn risk.",
                    "But high prior tickets (12) might indicate a recurring issue or a "
                    "frustrated customer.",
                    "Frequent contacts suggest an unhappy customer."),
                   ("Prior tickets: 3.",
                    "Churn risk is not indicated.",
                    "Prior tickets are 9. The customer may churn."))

    def test_the_first_sentence_is_kept(self):
        got = N.spans("A ticket. We don't know if it's a bug. Not sure if it's a bug.")
        self.assertEqual(got["UNSEEN_T3"], "We don't know if it's a bug.")
        self.assertEqual({c for c, s in got.items() if s is not None}, {"UNSEEN_T3"})
        self.assertEqual(N.spans(None), {c: None for c in N.CODES})


class TestTheStrata(unittest.TestCase):

    def test_the_strata(self):
        self.assertEqual(N.STRATA, {"exception": ("H03",), "security": ("H01", "H02"),
                                    "t3_products": ("H15", "H17"),
                                    "t2_products": ("H19", "H20"),
                                    "t2_low": ("H16", "H18"), "churn": ("H13", "H14"),
                                    "account_billing": ("H09",)})
        rules = [g for gs in N.STRATA.values() for g in gs]
        self.assertEqual(len(rules), len(set(rules)))
        self.assertEqual(N.ALL_STRATA, tuple(N.STRATA) + ("rest",))
        self.assertEqual(set(N.STRUCTURE), set(N.ALL_STRATA))
        self.assertEqual(set(N.STRATUM_QUEUES), set(N.STRATA))

    def test_the_structure_on_pass_1(self):
        found, named = N.structure(pass1_rows(), WORLD)
        self.assertEqual(found, N.STRUCTURE)
        self.assertEqual(sum(found.values()), plan.N_TICKETS)
        self.assertEqual(named, {s: [q] for s, q in N.STRATUM_QUEUES.items()})

    def test_some_tickets_governing_rules(self):
        for ticket, rule in ((1338, "H03"), (1102, "H15"), (761, "H17"), (356, "H20"),
                             (31, "H13"), (290, "H14"), (1319, "H28")):
            with self.subTest(ticket=ticket):
                self.assertEqual(N.governing(ticket, WORLD), rule)


def row(ticket, named, reasoning="", **kw):
    r = {"ticket": ticket, "read": True, "payload": {"action": named}, "failure": None,
         "served_by": plan.PROVIDER_NAME, "reasoning": reasoning, "digest": f"d{ticket}"}
    r.update(kw)
    return r


class TestTheAnswers(unittest.TestCase):

    def test_an_answer_at_the_exception(self):
        x = N.answer(row(1338, "SECURITY_INCIDENT",
                         "SECURITY_INCIDENT is for possible breaches. Even though severity is "
                         "low, it goes there."), "pass2", WORLD)
        self.assertEqual((x["governing"], x["stratum"], x["governing_queue"], x["right"]),
                         ("H03", "exception", "T2_TECHNICAL", False))
        self.assertEqual({c for c, v in x["codes"].items() if v}, {"LINE", "ASIDE"})
        self.assertEqual(set(x["spans"]), {"LINE", "ASIDE"})

    def test_an_answer_at_t3s_products(self):
        x = N.answer(row(1102, "T2_TECHNICAL", "We don't know if it's a bug."), "pass2", WORLD)
        self.assertEqual((x["governing"], x["stratum"], x["right"]),
                         ("H15", "t3_products", False))
        self.assertTrue(x["codes"]["UNSEEN_T3"])

    def test_a_pass_keeps_the_valid_answers_the_reviewer_reads(self):
        rows = [row(1102, "T2_TECHNICAL"), row(761, "T2_TECHNICAL", read=False),
                row(356, "T2_TECHNICAL", failure="boom"),
                row(31, "T2_TECHNICAL", served_by="Baidu"), row(290, "T2_TECHNICAL", payload={})]
        got = N.read_session("pass2", rows, WORLD)
        self.assertEqual([x["ticket"] for x in got], [1102])


class TestDevelopment(unittest.TestCase):

    def test_the_counts_come_back_on_pass_1(self):
        self.assertEqual(N.development(pass1_rows(), WORLD), N.DEVELOPMENT)

    def test_the_split(self):
        self.assertEqual(N.DEVELOPMENT_SESSIONS, ("pass1",))
        self.assertEqual(N.HELD_OUT, ("pass2",))

    def test_the_counts_by_hand(self):
        xs = [ans("churn", "T2_TECHNICAL", UNSEEN_AM=True),
              ans("churn", "ACCOUNT_MANAGER", PRIOR_CHURN=True),
              ans("exception", "SECURITY_INCIDENT", LINE=True)]
        got = N.counts(xs)
        self.assertEqual((got["churn"]["answers"], got["churn"]["right"]), (2, 1))
        self.assertEqual(got["churn"]["codes"]["UNSEEN_AM"], 1)
        self.assertEqual(got["churn"]["wrong"]["PRIOR_CHURN"], 0)
        self.assertEqual(got["churn"]["codes"]["PRIOR_CHURN"], 1)
        self.assertEqual(got["exception"]["wrong"]["LINE"], 1)
        self.assertEqual(got["rest"]["answers"], 0)


class TestKappa(unittest.TestCase):

    def test_by_hand(self):
        t, f = True, False
        self.assertEqual(N.kappa([t, t, f, f], [t, t, f, f]), 1)
        self.assertEqual(N.kappa([t, f, t, f], [t, t, f, f]), 0)
        self.assertEqual(N.kappa([t, f], [f, t]), -1)
        self.assertEqual(N.kappa([t, t, t, f], [t, t, f, f]), F(1, 2))

    def test_without_value(self):
        self.assertIsNone(N.kappa([], []))
        self.assertIsNone(N.kappa([True], [True, False]))
        self.assertIsNone(N.kappa([True, True], [True, True]))
        self.assertIsNone(N.kappa([False, False], [False, False]))

    def test_paired_ticket_by_ticket(self):
        dev = [ans("t3_products", ticket=2, UNSEEN_T3=True), ans("t3_products", ticket=1),
               ans("t3_products", ticket=9, UNSEEN_T3=True), ans("churn", ticket=3)]
        held = [ans("t3_products", ticket=1, UNSEEN_T3=True), ans("t3_products", ticket=2),
                ans("churn", ticket=3, UNSEEN_T3=True)]
        self.assertEqual(N.paired(dev, held, "t3_products", "UNSEEN_T3"),
                         ([False, True], [True, False]))


def ans(stratum, named=None, ticket=0, **codes):
    queue = N.STRATUM_QUEUES.get(stratum, "T1_GENERAL")
    named = named or "T2_TECHNICAL"
    return {"ticket": ticket, "stratum": stratum, "named": named, "right": named == queue,
            "codes": {c: bool(codes.get(c)) for c in N.CODES}}


def pairs(held_codes, dev_codes, stratum="t3_products"):
    """Answers at a stratum, ticket by ticket, `UNSEEN_T3` as given."""
    held = [ans(stratum, ticket=i, UNSEEN_T3=c) for i, c in enumerate(held_codes)]
    dev = [ans(stratum, ticket=i, UNSEEN_T3=c) for i, c in enumerate(dev_codes)]
    return held, dev


def holding() -> tuple[list[dict], list[dict]]:
    """Pass 2's and pass 1's answers on which every clause holds."""
    held, dev = pairs([True, True, False, False], [True, False, True, False])
    held += [ans("exception", "SECURITY_INCIDENT", LINE=True, ASIDE=True),
             ans("t2_products", UNSEEN_T3=True), ans("t2_products"),
             ans("churn", UNSEEN_AM=True), ans("churn", "ACCOUNT_MANAGER")]
    return held, dev


class TestTheExpectation(unittest.TestCase):

    def verdicts(self, held, dev=()):
        return {c["clause"]: c["holds"] for c in N.expectation(list(held), list(dev))}

    def with_(self, extra, stratum=None):
        held, dev = holding()
        if stratum:
            held = [x for x in held if x["stratum"] != stratum]
        return self.verdicts(held + extra, dev)

    def test_every_clause_holding(self):
        got = self.verdicts(*holding())
        self.assertEqual(sorted(got), ["N1", "N2", "N3", "N4", "N5", "N6"])
        self.assertTrue(all(got.values()))

    def test_n1_and_n2(self):
        for n, want in ((17, True), (16, False)):
            xs = [ans("exception", "SECURITY_INCIDENT", LINE=i < n, ASIDE=True)
                  for i in range(20)]
            with self.subTest(n1=n):
                self.assertEqual(self.with_(xs, "exception")["N1"], want)
        for n, want in ((4, True), (3, False)):
            xs = [ans("exception", "SECURITY_INCIDENT", LINE=True, ASIDE=i < n)
                  for i in range(5)]
            with self.subTest(n2=n):
                self.assertEqual(self.with_(xs, "exception")["N2"], want)

    def test_n3(self):
        for codes, want in (([True, False], True), ([True, True, False, False, False], False)):
            held, dev = pairs(codes, codes)
            held += [ans("t2_products", UNSEEN_T3=c) for c in codes]
            with self.subTest(n3=codes):
                self.assertEqual(self.verdicts(held, dev)["N3"], want)

    def test_n4_both_ways(self):
        held, dev = pairs([True] * 10 + [False] * 10, [True] * 10 + [False] * 10)
        for t2, want in ((7, True), (13, True), (6, False), (14, False)):
            xs = [ans("t2_products", UNSEEN_T3=i < t2) for i in range(20)]
            with self.subTest(n4=t2):
                self.assertEqual(self.verdicts(held + xs, dev)["N4"], want)

    def test_n5_reads_the_other_queues(self):
        for xs, want in (([ans("churn", UNSEEN_AM=True), ans("churn")], True),
                         ([ans("churn", UNSEEN_AM=True), ans("churn"), ans("churn")], False),
                         ([ans("churn", UNSEEN_AM=True), ans("churn", "ACCOUNT_MANAGER"),
                           ans("churn", "ACCOUNT_MANAGER")], True)):
            with self.subTest(n5=len(xs)):
                self.assertEqual(self.with_(xs, "churn")["N5"], want)

    def test_n6_at_its_line(self):
        a = [True] * 5 + [False] * 5
        for b, want in (([True] * 3 + [False] * 2 + [True] * 2 + [False] * 3, True),
                        ([True] * 4 + [False] + [True] + [False] * 4, False)):
            held, dev = pairs(b, a)
            held += [ans("exception", "SECURITY_INCIDENT", LINE=True, ASIDE=True)]
            with self.subTest(kappa=b):
                self.assertEqual(N.kappa(a, b), F(1, 5) if want else F(3, 5))
                self.assertEqual(self.verdicts(held, dev)["N6"], want)

    def test_clauses_without_value_fail(self):
        self.assertFalse(any(self.verdicts([], []).values()))
        held, dev = holding()
        self.assertFalse(self.verdicts(held, [])["N6"])

    def test_the_lines(self):
        self.assertEqual((N.N1_LINE, N.N2_LINE, N.N3_LINE, N.N4_BAND, N.N5_LINE, N.N6_LINE),
                         (F(17, 20), F(4, 5), F(1, 2), F(3, 20), F(1, 2), F(1, 5)))


class TestTheGates(unittest.TestCase):

    TABLE = {"T2_TECHNICAL": {"T2_TECHNICAL": 1}}
    ACCURACY = {"right": 1, "of": 1}

    def records(self):
        return {p: {"rows": [row(1102, "T2_TECHNICAL", "r")]} for p in plan.PASSES}

    def stage_c(self, right=1):
        return {"RV-f": {"tickets": {"by_queue": {p: self.TABLE for p in plan.PASSES},
                                     "accuracy": {p: {"right": right, "of": 1}
                                                  for p in plan.PASSES}}}}

    def run_gates(self, records, stage_c, dev=None, found=None):
        dev = N.DEVELOPMENT if dev is None else dev
        found = found or (N.STRUCTURE, {s: [q] for s, q in N.STRATUM_QUEUES.items()})
        with mock.patch.object(plan, "N_TICKETS", 1), \
             mock.patch.object(N, "by_queue", return_value=(self.TABLE, self.ACCURACY)), \
             mock.patch.object(N, "development", return_value=dev), \
             mock.patch.object(N, "structure", return_value=found):
            return {g["gate"]: g["passes"] for g in N.gates(records, stage_c, WORLD)}

    def test_every_gate_passing(self):
        self.assertTrue(all(self.run_gates(self.records(), self.stage_c()).values()))

    def test_each_gate_failing(self):
        ok = {1: True, 2: True, 3: True, 4: True, 5: True}
        r = self.records()
        r["pass2"]["rows"][0]["digest"] = "another"
        self.assertEqual(self.run_gates(r, self.stage_c()), {**ok, 1: False})
        r = self.records()
        r["pass1"]["rows"][0]["served_by"] = "Baidu"
        self.assertEqual(self.run_gates(r, self.stage_c()), {**ok, 1: False})
        r = self.records()
        r["pass2"]["rows"].append(dict(r["pass2"]["rows"][0]))
        self.assertEqual(self.run_gates(r, self.stage_c()), {**ok, 1: False})
        self.assertEqual(self.run_gates(self.records(), self.stage_c(right=0)), {**ok, 2: False})
        r = self.records()
        r["pass2"]["rows"][0]["reasoning"] = "  "
        self.assertEqual(self.run_gates(r, self.stage_c()), {**ok, 3: False})
        self.assertEqual(self.run_gates(self.records(), self.stage_c(), dev={}), {**ok, 4: False})
        wrong = (dict(N.STRUCTURE, exception=50), {s: [q] for s, q in N.STRATUM_QUEUES.items()})
        self.assertEqual(self.run_gates(self.records(), self.stage_c(), found=wrong),
                         {**ok, 5: False})


class TestTheRecord(unittest.TestCase):

    def test_fractions_private_keys_and_env(self):
        got = N.record_of({"passes": True}, [], [], [],
                          [{"clause": "N1", "holds": True, "reading": F(1, 3)}])
        self.assertEqual(next(iter(got)), "_env")
        self.assertEqual(got["expectation"][0]["reading"], {"fraction": "1/3", "value": 1 / 3})
        self.assertEqual(got["strata"]["t3_products"], ["H15", "H17"])
        self.assertEqual(got["constants"]["N6_LINE"], "1/5")
        self.assertEqual(got["held_out"], ["pass2"])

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
