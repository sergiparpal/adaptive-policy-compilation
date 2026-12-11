"""
`family/register.py` — the free readings `PLAN_FAMILY.md` still left, the
register and `t2_low`, no figure of the reading.

What is pinned:
- the instrument: `family/names.py`'s count calls a walk of rules written in
  English Spanish for its `no`s, and the corrected count does not; both give
  the same language on prose; neither gives one without a reasoning;
- the openings, the walk of all eight queues, and `OFF_DEFLECT` matched within
  a sentence and refused across one;
- answers on real tickets: a pass keeping one model's valid answers the reviewer
  reads, with both counts, and first match's reasoning arm;
- the development counts recomputed on pass 1 and `fm1`, which gate 2 reads;
- the fifteen clauses holding, failing at their edges, and without value;
- gates 1 to 4, each failing on its own;
- the record's constants and `_env`, and that it is POST-RUN;
- that the writer refuses unsigned before it reads or writes.
"""

from __future__ import annotations

import contextlib
import unittest
from fractions import Fraction
from pathlib import Path
from unittest import mock

from family import plan
from family import register as G
from reviewer import names as RN
from whole import references

UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
WORLD = references._world()
F = Fraction
WALK = ("We need to route the ticket. Go through the rules in order.\n"
        + "\n".join(f"H{i:02d}: severity eq 1? no." for i in range(1, 29))
        + "\nH29: matches. Thus action = T1_GENERAL.")
ES_TEXT = "El ticket tiene severidad 3. La cola es la de soporte. Por tanto no es la de guardia."
EN_TEXT = "We need to route the ticket. The user wants help with the product and it is for us."


def ticket_at(rule: str, **attrs) -> int:
    cases = WORLD[1]
    return next(t for t in range(len(cases)) if RN.governing(t, WORLD) == rule
                and all(getattr(cases[t], k) == v for k, v in attrs.items()))


def row(ticket: int, action: str, model: str = "hy3", lane: str = "rv",
        reasoning: str = ES_TEXT, **kw) -> dict:
    out = {"ticket": ticket, "model": model, "lane": lane, "reask": 0, "read": True,
           "payload": {"action": action}, "failure": None, "reasoning": reasoning,
           "served_by": plan.provider_name(model), "digest": f"d{ticket}", "session": "rv1",
           "asked_at": "2026-12-10T22:00:00Z", "keys": ["action"], "level": 1}
    out.update(kw)
    return out


def ans(**kw) -> dict:
    base = {"model": "hy3", "ticket": 0, "language": "es", "old": "es", "opening": "el_ticket",
            "keyword": False, "off_hours": False, "severity": 3, "stratum": "rest",
            "named": "T1_GENERAL", "all_queues": False, "off_deflect": False, "tier": "pro",
            "product": "api", "channel": "portal", "ticket_language": "en"}
    base.update(kw)
    return base


class TestTheInstrument(unittest.TestCase):

    def test_the_walk_is_spanish_to_the_old_count_and_english_to_the_new(self):
        self.assertEqual(G.old(WALK), "es")
        self.assertEqual(G.corrected(WALK), "en")

    def test_both_agree_on_prose(self):
        for text, lang in ((ES_TEXT, "es"), (EN_TEXT, "en")):
            self.assertEqual(G.old(text), lang)
            self.assertEqual(G.corrected(text), lang)

    def test_no_reasoning_has_no_language(self):
        for text in (None, "", "  \n"):
            self.assertIsNone(G.old(text))
            self.assertIsNone(G.corrected(text))


class TestTheCodes(unittest.TestCase):

    def test_openings(self):
        self.assertEqual(G.opening("We need to decide."), "we_need")
        self.assertEqual(G.opening("  The user wants me to route"), "user_wants")
        self.assertEqual(G.opening("El ticket tiene: x"), "el_ticket")
        self.assertEqual(G.opening("El usuario quiere"), "el_usuario")
        self.assertEqual(G.opening("Vamos a evaluar"), "other")
        self.assertEqual(G.opening("So we need to"), "other")
        self.assertEqual(G.opening(None), "other")

    def test_all_queues(self):
        self.assertTrue(G.all_queues(" ".join(G.QUEUES)))
        self.assertFalse(G.all_queues(" ".join(G.QUEUES[:-1])))

    def test_off_deflect(self):
        for s in ("Off hours, so SELF_SERVICE_DEFLECT fits.",
                  "Fuera de horario: autoservicio con documentacion.",
                  "Self-service can answer outside business hours."):
            self.assertTrue(G.code(s, "OFF_DEFLECT"), s)
        for s in ("Off hours. Then SELF_SERVICE_DEFLECT.", "Self-service fits.",
                  "off_hours: true\nautoservicio"):
            self.assertFalse(G.code(s, "OFF_DEFLECT"), s)


class TestReading(unittest.TestCase):

    def test_a_pass_keeps_one_models_valid_answers(self):
        t = ticket_at("H16", severity=4)
        rows = [row(t, "T1_GENERAL", reasoning=WALK),
                row(t, "T1_GENERAL", model="deepseek", reasoning=EN_TEXT),
                row(t, "T1_GENERAL", read=False),
                row(t, "NOPE")]
        got = G.reviewer_answers("rv1", rows, WORLD)
        self.assertEqual(len(got), 1)
        x = got[0]
        self.assertEqual((x["old"], x["language"], x["opening"]), ("es", "en", "we_need"))
        self.assertEqual((x["stratum"], x["severity"], x["named"]), ("t2_low", 4, "T1_GENERAL"))
        self.assertNotIn("spans", x)

    def test_first_matchs_arm(self):
        rows = [row(3, "T1_GENERAL", lane="r", reasoning=WALK, session="fm1"),
                row(3, "T1_GENERAL", lane="q", reasoning=WALK, session="fm1")]
        got = G.fm_answers(rows)
        self.assertEqual(len(got), 1)
        self.assertEqual((got[0]["old"], got[0]["language"], got[0]["valid"]), ("es", "en", True))

    def test_the_counts_come_back_on_pass_1(self):
        got = G.jsonable(G.development(G.read_all(), WORLD))
        self.assertEqual(got, G.DEVELOPMENT)
        self.assertEqual(got["agreement"]["answers"], got["agreement"]["agree"])


def held_out(**over) -> list[dict]:
    """hy3's pass 2 as the clauses read it, every clause holding."""
    xs = [ans(keyword=True, language="en", old="en", opening="user_wants", all_queues=True)] * 4
    xs += [ans(keyword=True, language="es")] * 2
    for s in (1, 2, 3, 4):
        xs += [ans(severity=s, tier=t) for t in ("free", "pro") for _ in range(50)]
        xs += [ans(severity=s, off_hours=True, language="en", old="en", opening="we_need",
                   tier=t) for t in ("free", "pro") for _ in range(30)]
    return xs


def t2(model: str, **over) -> list[dict]:
    """A model's `t2_low` on pass 2, every clause holding."""
    st = {"stratum": "t2_low", "model": model}
    xs = [ans(**st, severity=3, named="T2_TECHNICAL")] * 10
    xs += [ans(**st, severity=4, named="T1_GENERAL", tier=t) for t in ("free", "pro")] * 10
    xs += [ans(**st, severity=4, off_hours=True, named="SELF_SERVICE_DEFLECT", off_deflect=True,
               tier=t) for t in ("free", "pro")] * 5
    xs += [ans(**st, severity=4, off_hours=True, named="T1_GENERAL", tier="pro")] * 5
    return xs


class TestTheClauses(unittest.TestCase):

    def verdicts(self, cs):
        return {c["clause"]: c["holds"] for c in cs}

    def fm(self, hy3=None, ref=None):
        return {"hy3": hy3 or [ans(language="en", old="es")] * 10,
                "deepseek": ref or [ans(language="en", old="en")] * 10}

    def test_every_clause_holding(self):
        cs = (G.instrument_clauses(held_out(), self.fm(), [ans(language="en")])
              + G.register_clauses(held_out())
              + G.t2_low_clauses({"hy3": t2("hy3"), "deepseek": t2("deepseek")}))
        self.assertEqual(len(cs), 15)
        self.assertTrue(all(self.verdicts(cs).values()), self.verdicts(cs))

    def test_the_instrument_at_its_edges(self):
        xs = held_out() + [ans(old="en")] * 10
        self.assertFalse(self.verdicts(G.instrument_clauses(xs, self.fm(), []))["I1"])
        hy3 = [ans(language="en", old="es")] * 9 + [ans(language="es", old="es")]
        v = self.verdicts(G.instrument_clauses(held_out(), self.fm(hy3=hy3), []))
        self.assertTrue(v["I2"])
        self.assertTrue(v["I3"])
        self.assertFalse(v["I4"])
        hy3 = [ans(language="en", old="es")] * 8 + [ans(language="es", old="es")] * 2
        self.assertFalse(self.verdicts(G.instrument_clauses(held_out(), self.fm(hy3=hy3),
                                                            []))["I2"])
        ref = [ans(language="en")] * 99 + [ans(language="es")]
        self.assertTrue(self.verdicts(G.instrument_clauses(held_out(), self.fm(ref=ref),
                                                           []))["I5"])
        ref = [ans(language="en")] * 98 + [ans(language="es")] * 2
        self.assertFalse(self.verdicts(G.instrument_clauses(held_out(), self.fm(ref=ref),
                                                            []))["I5"])

    def test_the_register_at_its_edges(self):
        xs = held_out() + [ans(keyword=True, language="en", opening="we_need",
                               all_queues=True)] * 2
        v = self.verdicts(G.register_clauses(xs))
        self.assertFalse(v["K1"])
        self.assertTrue(v["K3"])
        xs = held_out() + [ans(language="en", off_hours=True, opening="user_wants")] * 85
        self.assertFalse(self.verdicts(G.register_clauses(xs))["K2"])
        xs = held_out() + [ans(keyword=True, language="es", all_queues=True)] * 3
        self.assertFalse(self.verdicts(G.register_clauses(xs))["K3"])
        xs = [x for x in held_out() if not (x["severity"] == 2 and x["off_hours"])]
        self.assertFalse(self.verdicts(G.register_clauses(xs))["K4"])

    def test_k5_reads_the_spread_against_the_gap(self):
        xs = held_out()
        sp = G.spreads(xs)
        self.assertEqual(sp["customer_tier"]["spread"], 0)
        xs = [dict(x, language="en") if (x["tier"] == "free" and not x["off_hours"]
                                          and not x["keyword"] and x["severity"] in (1, 2, 3))
              else x for x in xs]
        self.assertFalse(self.verdicts(G.register_clauses(xs))["K5"])

    def test_t2_low_at_its_edges(self):
        def v(hy3=None, ref=None):
            return self.verdicts(G.t2_low_clauses({"hy3": hy3 or t2("hy3"),
                                                   "deepseek": ref or t2("deepseek")}))
        ok = {f"T{i}": True for i in range(1, 6)}
        self.assertEqual(v(), ok)
        st = {"stratum": "t2_low", "model": "hy3", "severity": 3}
        self.assertEqual(v(hy3=t2("hy3") + [ans(**st, named="T1_GENERAL")] * 2),
                         {**ok, "T1": False})
        st = {"stratum": "t2_low", "model": "deepseek", "severity": 4, "tier": "free"}
        self.assertEqual(v(ref=t2("deepseek") + [ans(**st, named="T2_TECHNICAL")] * 30),
                         {**ok, "T2": False})
        self.assertEqual(v(ref=t2("deepseek") + [ans(**st, named="T1_GENERAL",
                                                     off_deflect=True)] * 30),
                         {**ok, "T4": False})
        st = {"stratum": "t2_low", "model": "hy3", "severity": 4, "tier": "pro"}
        self.assertEqual(v(hy3=t2("hy3") + [ans(**st, named="SELF_SERVICE_DEFLECT")] * 2),
                         {**ok, "T5": False})

    def test_without_value_fails(self):
        cs = (G.instrument_clauses([], {"hy3": [], "deepseek": []}, [])
              + G.register_clauses([])
              + G.t2_low_clauses({"hy3": [], "deepseek": []}))
        self.assertFalse(any(self.verdicts(cs).values()))


class TestTheGates(unittest.TestCase):

    def test_every_gate_passing(self):
        got = G.gates(G.read_all(), WORLD)
        self.assertTrue(all(g["passes"] for g in got), got)
        self.assertEqual([g["gate"] for g in got], [1, 2, 3, 4])

    def test_each_gate_failing(self):
        records = G.read_all()

        def run(**patches):
            with mock.patch.multiple(G, **patches) if patches else contextlib.nullcontext():
                return {g["gate"]: g["passes"] for g in G.gates(records, WORLD)}

        ok = {1: True, 2: True, 3: True, 4: True}
        with mock.patch.object(plan, "N_TICKETS", 1):
            self.assertEqual(run(), {**ok, 1: False})
        self.assertEqual(run(DEVELOPMENT={}), {**ok, 2: False})
        self.assertEqual(run(ES_WORDS_CORRECTED=G.re.compile(r"\b(?:el|la)\b", G.re.I)),
                         {**ok, 3: False})
        with mock.patch.dict(RN.STRATA, {"t2_low": ("H16",)}):
            self.assertEqual(run(), {**ok, 4: False})


class TestTheRecord(unittest.TestCase):

    def test_constants_and_env(self):
        got = G.record_of({"passes": True}, [], {"expectation": [
            {"clause": "I1", "holds": True, "reading": F(1, 3)}]})
        self.assertEqual(next(iter(got)), "_env")
        self.assertEqual(got["constants"]["T5_IN"], "1/20")
        self.assertEqual(len(got["constants"]), 19)
        self.assertEqual(got["held_out"], ["rv2", "fm2"])
        self.assertEqual(got["codebook"]["patterns"], G.PATTERNS)

    def test_it_is_post_run(self):
        self.assertIn("POST-RUN", G.PROVENANCE)
        self.assertIn("before the reading ran", G.PROVENANCE)
        self.assertEqual(G.record_path(), plan.OUT / "register.json")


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
                    G.main(argv)
                read.assert_not_called()
                write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
