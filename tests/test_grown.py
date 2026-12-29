"""
PLAN_GROWN.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §10, §7's digests and §1's counts, by value and as the plan
    prints them, so that moving one after a figure exists is visible in a diff; and
    that what closed plans define is imported from them.
  * The gate: it counts every signature line, and the paid command exits on an
    unsigned plan before it builds anything. **No test pins whether the plan is
    signed.**
  * The material: a loop's base put in an order that keeps what it decided, on a
    base of a few rules and on one the rehearsal had; the draws a run hears; the
    copy's drawing.
  * The texts against §13, read from the plan, and that a word changed in either is
    caught.
  * A change's places and identifiers on lists of a few rules: one rule for several,
    several taken out, which identifiers go on naming what, and what is refused
    first. And the list the rows read, before the ask the end of the arrivals makes.
  * The paid path with a stand-in for the model and a folder of its own: the record
    it writes is the one the scorer plays again, a run stopped by an outage resumes
    into the same record, the smoke check reads what §8 asks, the command refuses in
    its order before it asks for a key, and the console shows no queue.
  * The scorer whole, on records of spent lists that hold an empty object and a rule
    the DSL refuses; what each kind of change put right; the verdicts at their edges,
    a row with no value, and the rows as `tests/test_prose_tables.py` reads them.

**No test here calls a model, runs an arm on one of the twenty-four lists, or pins a
figure of a row.**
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
from drift import plan as DP
from edit import editor
from edit import material as M
from edit import runs as ER
from edit.lists import Rule
from grown import gates, loop, material, plan, run, score, texts
from harness.domain import ACTIONS
from model_drift import loop as ML
from model_drift import plan as MD
from model_drift import run as MR
from model_drift import texts as MX
from model_edit import texts as T
from reasoned_loop import protocol as rl_protocol
from tests import test_prose_tables as PT
from tests.test_edit import rule, ticket

REPO = Path(__file__).resolve().parent.parent
T1, T2, T3, BIL, SEC, AM, ONC, SELF = ACTIONS
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SIGNED = {"passes": True, "found": 1, "unsigned": 0}
NAME = texts.NAMES
SPENT = "corrections/n_r2"         # a base the rehearsal had: none of the twelve
API, BILLING = ticket(product="api"), ticket(product="billing")
BIG = ticket(product="billing", customer_tier="enterprise")


def heard(*pairs, reports=True):
    """A channel of tickets with what the reviewer says of each."""
    return editor.Channel(tuple(t for t, _ in pairs), tuple(q for _, q in pairs),
                          (reports,) * len(pairs))


def play(rules, ch, answer, **how):
    return loop.play(M.points(), tuple(rules), ch, answer,
                     **{"size": 1, "most": 99, "logged": False, **how})


def changes(*cs):
    """An answer that writes these changes at every ask."""
    return lambda idx, round_, messages, state: {"changes": list(cs)}


def change(r, replaces=(), before=None):
    return {"rule": None if r is None else T.as_json(r, NAME),
            "replaces": list(replaces) if isinstance(replaces, tuple) else replaces,
            "before": before}


def nothing(idx, round_, messages, state):
    return {"changes": []}


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual(plan.PLAN, Path("PLAN_GROWN.md"))
        self.assertEqual(plan.OUT, Path("results_grown"))
        self.assertEqual(plan.SCORE_PATH, Path("results_grown/score.json"))
        self.assertEqual(plan.SMOKE_PATH, Path("results_grown/smoke.json"))
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_lists_and_the_loops_they_come_from(self):
        self.assertEqual(plan.LISTS, (
            "corrections/l_r1", "corrections/l_r2", "corrections/l_r3",
            "ranked/l_r1", "ranked/l_r2", "ranked/l_r3",
            "ranked/k_r1", "ranked/k_r2", "ranked/k_r3",
            "reasoned_loop/i_r1", "reasoned_loop/i_r2", "reasoned_loop/i_r3"))
        self.assertEqual((len(plan.LOOPS), len(set(plan.LOOPS)), plan.RUNS), (29, 29, (1, 2, 3)))
        self.assertEqual(plan.BETWEEN, (F(2, 3), F(9, 10)))
        self.assertEqual({k: len(v) for k, v in score.loops_of(plan.LISTS).items()},
                         {"L": 6, "K": 3, "I": 3})
        self.assertNotIn(plan.SMOKE_LIST[0], plan.LISTS)

    def test_the_copies(self):
        self.assertEqual((plan.DAMAGES, plan.WITHIN), (6, F(1, 100)))
        self.assertEqual(plan.DAMAGE_SEED.format(who="ranked/k_r1/9", level=6),
                         "PLAN_GROWN/damage/ranked/k_r1/9/6")
        self.assertEqual(list(plan.COPY_DRAWS.values()), [5, 14, 5, 1, 13, 9, 9, 2, 3, 4, 45, 18])

    def test_the_groups_the_arms_and_the_limits(self):
        self.assertEqual((plan.GROUPS, plan.SESSIONS), (("copies", "grown"),) * 2)
        self.assertEqual(plan.BOTH, ("checked_window", "checked"))
        self.assertEqual(plan.FREE, ("checked_window", "checked", "told", "window", "table"))
        self.assertEqual((plan.WINDOW, plan.NOTICES, plan.SIZE, plan.ASKS), (500, 200, 10, 2))
        self.assertEqual((plan.COVERAGE, plan.N, plan.AT_DECIDED, plan.AT_UNDECIDED),
                         (F(1, 2), 2000, 3, 1))
        self.assertEqual(loop.CHECK, (3, 1))
        for name in ("DAMAGES", "WINDOW", "DRAWS", "N", "COVERAGE", "AT_DECIDED", "AT_UNDECIDED"):
            self.assertIs(getattr(plan, name), getattr(DP, name), name)

    def test_the_smoke_run_and_the_sessions(self):
        self.assertEqual((plan.SMOKE_LIST, plan.SMOKE_COPY), (("corrections/n_r1", 2), "hidden/0"))
        self.assertEqual((plan.SMOKE_NOTICES, plan.SMOKE_MOST_ASKS), (30, 6))
        self.assertEqual(plan.SMOKE_MOST_ASKS, 2 * plan.SMOKE_NOTICES // plan.SIZE)
        self.assertEqual((plan.AT_A_TIME, plan.STOP_AT), (4, 8))
        self.assertEqual(plan.session_path("grown"), Path("results_grown/grown.json"))
        with self.assertRaises(ValueError):
            plan.session_path("smoke")
        self.assertEqual(plan.partial_path("grown", "grown", "ranked/k_r1", 3).name,
                         "grown.ranked-k_r1.d3.partial.jsonl")
        self.assertEqual(plan.partial_path("smoke", "copies", "hidden/0", 1).name,
                         "smoke.copies.hidden-0.d1.partial.jsonl")

    def test_the_model_its_request_and_its_price(self):
        for name in ("MODEL", "PROVIDER", "PROVIDER_NAME", "MAX_TOKENS", "RATE_LIMITED", "ASKS",
                     "PRICE_READ", "PRICE_WRITTEN", "BOTH", "FREE"):
            self.assertIs(getattr(plan, name), getattr(MD, name), name)
        self.assertEqual((plan.MODEL, plan.PROVIDER_NAME, plan.MAX_TOKENS),
                         ("deepseek/deepseek-v4-flash", "DeepInfra", 32000))
        self.assertEqual((plan.PRICE_READ, plan.PRICE_WRITTEN), (F(6, 100), F(22, 100)))
        self.assertEqual(plan.settings(), MD.settings())
        self.assertIs(run.priced, MR.priced)                   # at those rates

    def test_the_rows_and_their_line(self):
        self.assertEqual((plan.LINE, plan.NEARLY_RIGHT), (10, F(19, 20)))
        self.assertEqual(list(plan.ROWS), ["GL-a", "GL-b", "GL-c", "GL-d"])
        self.assertEqual(set(score.READ), set(plan.ROWS))

    def test_what_the_plan_prints(self):
        """§0's lines, §7's digests and §1's counts, in the plan's own text."""
        text = plan.PLAN.read_text()
        for row in plan.ROWS:
            (found,) = re.findall(rf"^\| \*\*{row}\*\* \|.*$", text, re.M)
            self.assertIn("**≥ 10 of 12**", found)
            self.assertIn("**≤ 9**", found)
        for name, digest in plan.DIGESTS.items():
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertEqual(text.count(digest), 1, name)
        for part in ("beside", "first ten"):
            for what, counted in plan.COUNTED[part].items():
                self.assertIn(f"| {what} | {counted} |", text)
        for who, counted in plan.COUNTED["lists"].items():
            self.assertIn(counted.split(" | ")[4], text, who)
        self.assertEqual(tuple(plan.COUNTED["lists"]), plan.LISTS)


class TestTheGateCountsEverySignature(unittest.TestCase):

    def gate(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            if text is not None:
                p.write_text(text)
            return plan.gate_signature(p)["passes"]

    def test_its_verdicts(self):
        blank = "**Signed by Sergi: ________________ (date: __________)**\n"
        signed = "**Signed by Sergi: Sergi Parpal (date: 2026-12-30)**\n"
        self.assertFalse(self.gate(None))
        self.assertFalse(self.gate("no line at all\n"))
        self.assertFalse(self.gate(blank))
        self.assertTrue(self.gate(signed))
        self.assertFalse(self.gate(signed + blank))

    def test_refuse_unsigned_exits(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            p.write_text("**Signed by Sergi: ______ (date: ______)**\n")
            with self.assertRaises(SystemExit):
                plan.refuse_unsigned("a test", p)

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature()["found"], 1)


class TestTheMaterial(unittest.TestCase):

    def record(self, *rules, edges=()):
        return {"rules": [{"rule_id": f"R{i:04d}", "conditions": T.as_json(r, NAME)["conditions"],
                           "action": r.queue} for i, r in enumerate(rules)],
                "edge_log": [[f"R{a:04d}", f"R{b:04d}", said] for a, b, said in edges]}

    def test_an_order_that_keeps_containment_and_the_edges(self):
        wide, billing, high = rule(T1), rule(BIL, product="billing"), rule(ONC, severity=1)
        both = rule(AM, product="billing", severity=1)
        for edges, want in (
                ((), (both, billing, high, wide)),
                (((2, 1, "ok"),), (both, high, billing, wide)),
                (((2, 1, "cycle"),), (both, billing, high, wide)),      # an edge it refused
                (((1, 0, "ok"),), (both, billing, high, wide))):        # containment had said it
            b = material.base_of(self.record(wide, billing, high, both, edges=edges))
            self.assertEqual(material.in_order(b), want, edges)
        self.assertEqual(material.in_order(b, newest_first=True), (both, high, billing, wide))

    def test_a_base_in_a_circle_has_no_order(self):
        b = material.Base((rule(T1, severity=1), rule(T2, product="api")),
                          (frozenset({1}), frozenset({0})))
        with self.assertRaises(ValueError):
            material.in_order(b)

    def test_a_rule_that_is_first_nowhere_is_left_out(self):
        wide, twice = rule(BIL, product="billing"), rule(AM, product="billing")
        self.assertEqual(material.without_the_idle((wide, twice, rule(T1))), (wide, rule(T1)))

    def test_a_spent_base_in_its_order_decides_as_its_engine(self):
        rules, e = material.grown(SPENT), material.engine_of(SPENT)
        d = M.points().decide(rules)
        self.assertEqual(d.conflict, 0)
        for mine, theirs in zip(d.by_queue, e.by_queue):
            self.assertEqual(theirs & ~mine, 0)

    def test_the_draws_a_run_hears_are_not_its_loops(self):
        self.assertEqual([material.draws_of(f"ranked/l_r{k}") for k in plan.RUNS],
                         [(2, 3), (1, 3), (1, 2)])
        ch = material.heard_by(2)
        self.assertEqual((ch.arrivals, len(ch.says)), (M.arrivals(), 2000))
        self.assertEqual(ch.says, tuple(M.labels(M.hidden())))
        self.assertNotEqual(ch.reports, material.heard_by(1).reports)

    def test_a_copy_is_the_closed_plans_drawing(self):
        c = material.copy(SPENT, 0)
        self.assertEqual(len(c.damages), 6)
        self.assertNotEqual(c.rules, M.hidden().rules)
        self.assertNotEqual(c.rules, material.copy(SPENT, 1).rules)

    def test_the_runs_of_the_smoke_run_and_of_a_session(self):
        smoke = material.jobs_of("smoke")
        self.assertEqual([(j.name, j.most) for j in smoke],
                         [("copies hidden/0 r1", 30), ("grown corrections/n_r1 r2", 30)])
        jobs = material.jobs_of("copies")
        self.assertEqual([(j.name, j.most) for j in jobs[:3]],
                         [("copies corrections/l_r1 r2", 200), ("copies corrections/l_r1 r3", 200),
                          ("copies corrections/l_r2 r1", 200)])
        self.assertEqual(len(jobs), 24)
        self.assertEqual(len({j.partial() for s in ("smoke", *plan.SESSIONS)
                              for j in material.jobs_of(s)}), 50)
        with self.assertRaises(ValueError):
            material.jobs_of("damaged")
        header = smoke[0].header()
        self.assertEqual((header["window"], header["most"], header["draw"]), (500, 30, 1))


class TestTheTexts(unittest.TestCase):

    def test_they_are_section_13s(self):
        self.assertEqual(gates.gate_texts(), [])

    def test_a_word_changed_is_caught(self):
        for where, name, value in (
                (texts, "OPENING", texts.OPENING.replace("mal", "bien")),
                (texts, "CHANGE", texts.CHANGE.replace("varias", "dos")),
                (MX, "SILENCE_CHECKED", MX.SILENCE_CHECKED + "\n"),
                (T, "EARLIER", T.EARLIER + "."),
                (MX, "SILENTLY", "cambia {} decisiones, y arregla {}")):
            with self.subTest(name), mock.patch.object(where, name, value):
                self.assertTrue(gates.gate_texts())

    def test_the_policy_is_not_in_the_prompt_and_a_rule_of_it_would_be_caught(self):
        self.assertEqual(gates.gate_prompt(), [])
        said, pol = texts.system(), M.hidden()
        for extra in (T.written(pol.rules[0], NAME), pol.names[0]):
            with mock.patch.object(texts, "system", return_value=f"{said}\n{extra}"):
                self.assertEqual(len(gates.gate_prompt()), 1, extra)

    def test_the_request_is_the_loops(self):
        self.assertEqual(gates.gate_request(), [])


class TestAChange(unittest.TestCase):
    """Its places and its identifiers, on lists of a few rules."""

    BASE = (rule(BIL, product="billing"), rule(AM, customer_tier="enterprise"),
            rule(T2, severity=3), rule(T1))
    SHOWN = {"R01": 0, "R02": 1, "R03": 2, "R04": 3}
    NEW = rule(SELF, channel="chat")

    def tried(self, raw, rules=BASE, shown=SHOWN):
        return loop.tried(rules, shown, raw, NAME)

    def test_one_rule_for_several(self):
        a, b, c, d = self.BASE
        got, shown = self.tried(change(self.NEW, ("R03", "R01")))
        self.assertEqual(got, (self.NEW, b, d))                # in the first's place, by the list
        self.assertEqual(shown, {"R01": 0, "R02": 1, "R04": 2})

    def test_one_rule_for_several_above_another(self):
        a, b, c, d = self.BASE
        for before, want, shown in (
                ("R04", (a, self.NEW, d), {"R01": 0, "R02": 1, "R04": 2}),
                ("R01", (self.NEW, a, d), {"R01": 1, "R02": 0, "R04": 2}),
                ("R03", (a, self.NEW, d), {"R01": 0, "R02": 1, "R04": 2}),    # one it replaces
                ("R02", (a, self.NEW, d), {"R01": 0, "R02": 1, "R04": 2})):
            self.assertEqual(self.tried(change(self.NEW, ("R02", "R03"), before)),
                             (want, shown), before)

    def test_every_way_of_writing_one_or_none(self):
        a, b, c, d = self.BASE
        for replaces in ("R02", ("R02",), ("R02", "R02")):
            self.assertEqual(self.tried(change(self.NEW, replaces)),
                             ((a, self.NEW, c, d), self.SHOWN), replaces)
        for replaces in (None, ()):
            got, shown = self.tried(change(self.NEW, replaces))
            self.assertEqual((got, shown), ((*self.BASE, self.NEW), self.SHOWN))
            got, shown = self.tried(change(self.NEW, replaces, "R02"))
            self.assertEqual((got, shown), ((a, self.NEW, b, c, d),
                                            {"R01": 0, "R02": 2, "R03": 3, "R04": 4}))

    def test_several_taken_out(self):
        a, b, c, d = self.BASE
        raw = {"rule": None, "replaces": ["R03", "R01"], "before": "no se lee"}
        self.assertEqual(self.tried(raw), ((b, d), {"R02": 0, "R04": 1}))

    def test_what_is_refused_and_what_is_said_first(self):
        bad = {"rule": {"conditions": [], "action": "NADIE"}, "replaces": ["R09"]}
        for raw, kind, says in (
                (bad, "invalid", None), ("x", "invalid", None),
                (change(self.NEW, ("R01", "R09")), "unknown", '"R09"'),
                (change(self.NEW, (), "R09"), "unknown", '"R09"'),
                (change(self.NEW, (3,)), "unknown", "3"),
                (change(self.NEW, (["R01"],)), "unknown", '["R01"]'),
                (change(self.NEW, {"a": 1}), "unknown", '{"a": 1}'),
                ({"rule": None, "replaces": []}, "unknown", "[]"),
                ({"rule": None, "replaces": None}, "unknown", "null"),
                ({"rule": None}, "unknown", "null"),
                ({"rule": None, "replaces": ["R01", "R09"]}, "unknown", '"R09"')):
            with self.subTest(raw), self.assertRaises(ML.Refused) as cm:
                self.tried(raw)
            self.assertEqual(cm.exception.kind, kind)
            if says is not None:
                self.assertEqual(cm.exception.text, f"la base no tiene ninguna regla {says}")

    def test_with_one_identifier_it_is_the_closed_change(self):
        for raw in (change(self.NEW, "R02"), change(self.NEW, None, "R03"),
                    change(self.NEW, "R04", "R01"), change(self.NEW, "R02", "R02"),
                    change(self.NEW, None), {"rule": None, "replaces": "R03"}):
            self.assertEqual(self.tried(raw), ML.tried(self.BASE, self.SHOWN, raw, NAME), raw)


class TestTheLoop(unittest.TestCase):

    def kinds(self, r, ask=0, round_=0):
        return [(c.made, c.kind) for c in r.asks[ask].rounds[round_].changes]

    def test_the_identifiers_a_change_took_stop_being_valid(self):
        start = (rule(AM, product="billing", customer_tier="free"), rule(AM, product="api"),
                 rule(T2, severity=1), rule(T1))
        r = play(start, heard((BILLING, BIL), (API, T3)), changes(
            change(rule(BIL, product="billing"), ("R02", "R01")),
            change(rule(T3, product="api"), ("R02",)),                  # gone with the first
            change(rule(T3, product="api"), (), "R01")), size=2)        # which names the new one
        self.assertEqual(self.kinds(r), [(True, None), (False, "unknown"), (True, None)])
        self.assertEqual(r.rules, (rule(T3, product="api"), rule(BIL, product="billing"),
                                   *start[2:]))

    def test_the_list_the_rows_read_is_before_the_last_ask(self):
        put_right = change(rule(BIL, product="billing"), (), "R01")
        r = play((rule(T1),), heard((BILLING, BIL), (API, T1)), changes(put_right), size=2)
        self.assertEqual((r.stands, r.tail), ((rule(T1),), True))
        self.assertEqual(r.rules, (rule(BIL, product="billing"), rule(T1)))
        self.assertEqual([a.at for a in r.asks], [1])
        r = play((rule(T1),), heard((BILLING, BIL), (API, T1)), changes(put_right))
        self.assertEqual((r.stands, r.tail), (r.rules, False))
        self.assertEqual({"tail", "stands", "stands_sha"}, set(r.as_dict()) - {
            "heard", "asks", "rows", "lists", "final", "final_sha"})

    def test_past_the_limit_a_row_and_no_ask(self):
        r = play((rule(T1),), heard((BILLING, BIL), (API, T3)), nothing, most=1)
        self.assertEqual((len(r.notices), len(r.asks)), (1, 1))
        self.assertEqual(r.rows, [(0, BILLING, BIL, "ask"), (1, API, T3, "cap")])
        self.assertEqual(r.stands, (Rule(API, T3), Rule(BILLING, BIL), rule(T1)))

    def test_what_is_remembered_and_what_speaks_against_a_change(self):
        """§3's defaults: the window of 500 and the log are on."""
        wide = change(rule(AM), ("R01",))
        for silent, made in ((3, True), (4, False)):
            r = loop.play(M.points(), (rule(T1),), heard(*[(API, T1)] * silent, (BIG, AM)),
                          changes(wide), size=1)
            self.assertEqual(self.kinds(r)[0], (made, None if made else "silent"), silent)

    def test_the_messages_carry_this_plans_prompt_and_the_queues_names(self):
        seen = []

        def answer(idx, round_, messages, state):
            seen.append(messages)
            return {"changes": []}
        loop.play(M.points(), (rule(T1),), heard((API, T1), (BILLING, BIL)), answer)
        self.assertEqual(seen[0][0], {"role": "system", "content": texts.system()})
        self.assertRegex(seen[0][1]["content"], r"(?m)^  R01: .* ENTONCES T1_GENERAL \[1\]$")
        self.assertIn("Debe ir a BILLING_SPECIALIST.", seen[0][1]["content"])


# ---------------------------------------------------------------------------
# The paid path, with a stand-in for the model
# ---------------------------------------------------------------------------

NOTICE = re.compile(r"^  \(hace \d+\) (\{.*\}) .*Debe ir a (\S+)\.$")


class Live:
    """In the model's place: at every ask, a row for each ticket the message says is
    decided wrongly, on top. Its answer depends on the messages alone, so a resumed
    run is asked what the whole run was. `odd` makes its first answer an empty
    object, and puts before every other a rule the DSL refuses. `says` answers with
    the same changes at every ask."""

    def __init__(self, outage_at=None, fail_at=(), odd=False, says=None):
        self.n, self.extra = 0, {}
        self.outage_at, self.fail_at = outage_at, set(fail_at)
        self.odd, self.says = odd, says

    def ask(self, messages):
        self.n += 1
        attempt = {"generation_id": f"gen-{erun.digest(messages)[:12]}", "provider": "DeepInfra",
                   "model": plan.MODEL, "finish_reason": "stop", "prompt_tokens": 1000,
                   "completion_tokens": 200, "reasoning_tokens": 150, "error": None}
        if self.n == self.outage_at:
            raise erun.Outage("the network")
        if self.n in self.fail_at:
            raise rl_protocol.e.ProposalFailed("sin objeto JSON", "stop", 3, [attempt])
        out = list(self.says or [])
        if self.odd:
            out.append({"rule": {"conditions": [{"attr": "product", "op": "entre", "value": 3}],
                                 "action": "T1_GENERAL"}, "replaces": ["R01"], "before": None})
        for line in messages[-1]["content"].splitlines():
            m = NOTICE.match(line)
            if m and self.says is None:
                out.append({"rule": {"conditions": [
                    {"attr": a, "op": "eq", "value": v} for a, v in json.loads(m.group(1)).items()],
                    "action": m.group(2)}, "replaces": [], "before": "R01"})
        payload = {} if self.odd and self.n == 1 else {"changes": out}
        self.extra = {"keys": list(payload), "reasoning": "...", "retries": [],
                      "served_by": "DeepInfra"}
        return rl_protocol.Answer(None, payload, json.dumps(payload), "stop", 1, [attempt],
                                  **self.extra)


class InAFolder(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out = out = Path(self.tmp.name)
        for name, value in (("OUT", out), ("SMOKE_PATH", out / "smoke.json"),
                            ("SCORE_PATH", out / "score.json")):
            patcher = mock.patch.object(plan, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)


def bare(record):
    """A run's record without what a resume or the clock changes."""
    out = {k: v for k, v in record.items() if k not in ("served", "asked", "resumed", "seconds")}
    for a in out["asks"]:
        for rd in a["rounds"]:
            if rd.get("answer"):
                rd["answer"] = {k: v for k, v in rd["answer"].items() if k != "seconds"}
    return out


def short(job, n=400):
    """The same run over the first arrivals: every row past the limit is a list
    decided again, and the whole stream adds nothing these tests read."""
    ch = job.field.channel
    return material.Job(job.session, job.field._replace(channel=editor.Channel(
        ch.arrivals[:n], ch.says[:n], ch.reports[:n])), job.most)


def smoke_jobs():
    return list(map(short, material.jobs_of("smoke")))


def a_few_rules(rules, ch, most=30):
    """A run on a list of a few rules, scored against the hidden policy."""
    return material.Job("grown", material.Field("corrections/x_r1", "grown", 2, tuple(rules), ch,
                                                M.hidden().truth), most)


class TestTheRun(InAFolder):

    def test_the_record_is_the_one_the_scorer_plays_again(self):
        job = smoke_jobs()[1]
        rec = run.one_run(job, live=Live())
        self.assertEqual((rec["heard"], len(rec["asks"]), rec["served"], rec["asked"]),
                         (30, 3, 0, 3))
        self.assertEqual((rec["who"], rec["group"], rec["arm"], rec["draw"]),
                         (plan.SMOKE_LIST[0], "grown", "model", 2))
        rd = rec["asks"][0]["rounds"][0]
        self.assertEqual(rd["answer"]["call_attempts"][0]["generation_id"],
                         f"gen-{rd['digest'][:12]}")
        self.assertEqual(rd["answer"]["reasoning"], "...")
        r, shown = score.replay(job, rec)
        self.assertEqual(loop.list_sha(r.rules), rec["final_sha"])
        self.assertEqual(loop.list_sha(r.stands), rec["stands_sha"])
        self.assertEqual(shown[0, 0], job.field.rules)
        for spoil in (lambda r: r["asks"][0]["rounds"][0]["answer"]["payload"]["changes"].pop(),
                      lambda r: r["asks"][0]["rounds"][0].update(digest="0" * 64),
                      lambda r: r["asks"][1].update(at=0), lambda r: r.update(draw=1),
                      lambda r: r["asks"].pop(), lambda r: r["lists"][-1].append(""),
                      lambda r: r.update(stands_sha="0" * 64)):
            other = json.loads(json.dumps(rec))
            spoil(other)
            with self.assertRaises(score.Mismatch):
                score.replay(job, other)

    def test_an_outage_keeps_nothing_and_the_run_resumes_into_the_same_record(self):
        job = material.jobs_of("smoke")[0]
        with self.assertRaises(erun.Outage):
            run.one_run(job, live=Live(outage_at=3))
        self.assertEqual(len(run.kept_rows(job.partial())), 2)
        rec = run.one_run(job, live=Live())
        self.assertEqual((rec["resumed"], rec["served"], rec["asked"]), (True, 2, 1))
        job.partial().unlink()
        self.assertEqual(bare(rec), bare(run.one_run(job, live=Live())))

    def test_an_isolated_failure_is_kept_and_played_again(self):
        job = material.jobs_of("smoke")[0]
        rec = run.one_run(job, live=Live(fail_at={2}))
        failed = [rd for a in rec["asks"] for rd in a["rounds"] if rd["failed"]]
        self.assertEqual(len(failed), 1)
        self.assertIn("sin objeto JSON", failed[0]["answer"]["failure"])
        self.assertEqual(sum(why == "ask" for *_, why in rec["rows"]), 10)
        score.replay(job, rec)

    def test_the_spend_is_priced_from_records_and_partial_files(self):
        attempt = {"prompt_tokens": 1_000_000, "completion_tokens": 100_000}
        (self.out / "smoke.json").write_text(json.dumps(
            {"runs": [{"asks": [{"rounds": [{"answer": {"call_attempts": [attempt]}}]}]}]}))
        (self.out / "copies.x.d3.partial.jsonl").write_text(
            json.dumps({"header": 1}) + "\n" + json.dumps({"call_attempts": [attempt]}) + "\n"
            + '{"call_attempts": [{"prompt_tok')
        self.assertEqual(run.spent(), 2 * (F(6, 100) + F(22, 1000)))


class TestTheSmokeCommand(InAFolder):
    """`a_command` from the jobs to the record, with the stand-in for the model."""

    def a_command(self, session="smoke"):
        real, jobs = run.one_run, smoke_jobs()
        checks = mock.Mock()
        checks.summary.return_value = {"passes": True}
        out = io.StringIO()
        with mock.patch.object(run, "one_run", lambda job: real(job, live=Live())), \
             mock.patch.object(material, "jobs_of", return_value=jobs), \
             contextlib.redirect_stdout(out):
            code = run.a_command(session, False, checks)
        return code, out.getvalue()

    def test_the_smoke_run_writes_its_record_and_passes_its_check(self):
        code, said = self.a_command()
        self.assertEqual(code, 0)
        rec = json.loads(plan.SMOKE_PATH.read_text())
        self.assertIn("_env", rec)
        self.assertEqual([(r["group"], r["who"]) for r in rec["runs"]],
                         [("copies", "hidden/0"), ("grown", "corrections/n_r1")])
        self.assertLessEqual(sum(len(r["asks"]) for r in rec["runs"]), plan.SMOKE_MOST_ASKS)
        self.assertEqual(rec["system_prompt"], texts.system())
        self.assertEqual(list(self.out.glob("*.partial.jsonl")), [])
        self.assertIn("smoke check: PASS", said)
        self.assertFalse([q for q in ACTIONS if q in said])
        self.assertNotIn("notice", said)
        with self.assertRaises(SystemExit):                    # and it is not written over
            self.a_command()

    def test_the_whole_path_of_a_paid_command(self):
        """From the argument to the record, past every refusal: the smoke run, then a
        session of two runs, and the one after it."""
        real, asked = run.one_run, []
        checks = mock.Mock(blocking_pass=True)
        checks.summary.return_value = {}
        two = smoke_jobs()
        out = io.StringIO()
        with mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch.object(run, "key_check", return_value=(True, "a stand-in")), \
             mock.patch.object(run.gates, "run_all",
                               side_effect=lambda suite: asked.append(suite) or checks), \
             mock.patch.object(run.gates, "report"), \
             mock.patch.object(run, "one_run", lambda job: real(job, live=Live())), \
             mock.patch.object(material, "jobs_of", return_value=two), \
             contextlib.redirect_stdout(out):
            self.assertEqual(run.main(["--smoke"]), 0)
            self.assertEqual(run.main(["--session", "copies"]), 0)
        self.assertEqual(asked, [True, True])                  # the suite goes with each
        rec = json.loads(plan.session_path("copies").read_text())
        self.assertEqual(len(rec["runs"]), 2)
        self.assertEqual((rec["window"], rec["size"], rec["asks"]), (500, 10, 2))
        self.assertIn("next session in §8's order: grown", out.getvalue())

    def test_no_run_starts_once_the_money_is_spent(self):
        with mock.patch.object(run, "spent", return_value=F(8)), \
             self.assertRaises(SystemExit) as cm:
            self.a_command()
        self.assertIn("$8 spent", str(cm.exception.code))
        self.assertFalse(plan.SMOKE_PATH.exists())


def smoke_record(**over):
    attempt = {"provider": "DeepInfra", "finish_reason": "stop", "reasoning_tokens": 10,
               "error": None, **over.pop("attempt", {})}
    made = over.pop("made", True)
    rd = {"round": 0, "failed": False,
          "changes": [{"n": 1, "made": made, "kind": None if made else "nothing", "text": None}],
          "answer": {"payload": over.pop("payload", {"changes": [{}]}),
                     "call_attempts": [attempt] + over.pop("more", []), "reasoning": None}}
    asks = over.pop("asks", 3)
    return {"model": plan.MODEL, "provider": plan.PROVIDER, "settings": plan.settings(),
            "system_prompt": texts.system(),
            "runs": [{"group": g, "who": who, "asks": [{"idx": i, "rounds": [rd]}
                                                       for i in range(asks)]}
                     for g, who in (("copies", "hidden/0"), ("grown", "corrections/n_r1"))],
            **over}


class TestTheSmokeCheck(InAFolder):

    def check(self, record):
        plan.SMOKE_PATH.write_text(json.dumps(record))
        return run.smoke_check()

    def test_it_passes_on_what_section_8_asks(self):
        for asks in (1, 3):                       # six first asks at most, and no exact count
            ok, why = self.check(smoke_record(asks=asks))
            self.assertTrue(ok, why)
            self.assertIn("0 refused for the rate", why)
        limited = {"provider": None, "finish_reason": None, "reasoning_tokens": 0,
                   "error": plan.RATE_LIMITED}
        ok, why = self.check(smoke_record(more=[limited]))
        self.assertTrue(ok, why)
        self.assertIn("6 refused for the rate", why)

    def test_what_fails_it(self):
        self.assertFalse(run.smoke_check()[0])                 # no record
        lost, failed = smoke_record(), smoke_record()
        lost["runs"].pop()
        failed["runs"][0]["asks"][0]["rounds"] = [{"round": 0, "failed": True, "changes": [],
                                                   "answer": {"payload": None,
                                                              "call_attempts": []}}]
        for name, record in (
                ("another provider", smoke_record(attempt={"provider": "Baidu"})),
                ("no reasoning", smoke_record(attempt={"reasoning_tokens": 0})),
                ("cut off", smoke_record(attempt={"finish_reason": "length"})),
                ("no list", smoke_record(payload={"cambios": []})),
                ("an empty object", smoke_record(payload={})),
                ("nothing made", smoke_record(made=False)),
                ("too many asks", smoke_record(asks=4)), ("a run asked nothing",
                                                          smoke_record(asks=0)),
                ("another request", smoke_record(settings={"max_tokens": 16000})),
                ("another model", smoke_record(model="tencent/hy3")),
                ("another text", smoke_record(system_prompt="")),
                ("a run lost", lost), ("an ask failed", failed)):
            with self.subTest(name):
                self.assertFalse(self.check(record)[0])


class TestTheCommandRefusesInItsOrder(InAFolder):
    """Nothing here builds a client: every refusal comes before the key."""

    def setUp(self):
        super().setUp()
        for where, name in ((run, "key_check"), (run.gates, "run_all")):
            patcher = mock.patch.object(where, name, side_effect=AssertionError(name))
            patcher.start()
            self.addCleanup(patcher.stop)

    def refused(self, argv, gate=SIGNED):
        with mock.patch.object(plan, "gate_signature", return_value=gate), \
             contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as cm:
            run.main(argv)
        return str(cm.exception.code)

    def test_unsigned_it_refuses_first(self):
        self.assertIn("is unsigned", self.refused(["--smoke"], UNSIGNED))
        self.assertIn("is unsigned", self.refused(["--session", "copies"], UNSIGNED))

    def test_what_a_session_needs(self):
        self.assertIn("no smoke record", self.refused(["--session", "copies"]))
        with mock.patch.object(run, "smoke_check", return_value=(True, "ok")):
            self.assertIn("copies has no record yet", self.refused(["--session", "grown"]))

    def test_a_record_already_there_stops_it_before_the_checks(self):
        plan.SMOKE_PATH.write_text("{}")
        self.assertIn("smoke.json", self.refused(["--smoke"]))

    def test_the_scorer_refuses_too(self):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             self.assertRaises(SystemExit) as cm:
            score.main([])
        self.assertIn("is unsigned", str(cm.exception.code))
        with self.assertRaises(SystemExit) as cm:              # rule C
            score.score()
        self.assertIn("copies has no record", str(cm.exception.code))


# ---------------------------------------------------------------------------
# The scorer
# ---------------------------------------------------------------------------

class TestTheScorerWhole(InAFolder):
    """One spent base and a damaged copy of the policy, from the stand-in's answers
    to the record, with an empty object and a rule the DSL refuses among them."""

    def jobs(self):
        fields = {"grown": material.grown(SPENT), "copies": material.copy(SPENT, 0).rules}
        return {g: [short(material.Job(g, material.Field(
            SPENT, g, k, fields[g], material.heard_by(k), M.hidden().truth), 30))
            for k in material.draws_of(SPENT)] for g in plan.GROUPS}

    def test_from_the_answers_to_the_readings(self):
        jobs = self.jobs()
        records = {g: {"runs": [run.one_run(j, live=Live(odd=True)) for j in jobs[g]]}
                   for g in plan.GROUPS}
        every = score.played(records, jobs)
        for g in plan.GROUPS:
            for arm in (plan.MODEL_ARM, *plan.FREE):
                for x, b in zip(every[g][arm], every[g][score.UNTOUCHED], strict=True):
                    for when in (score.STANDS, score.LAST):
                        with self.subTest((g, arm, when)):
                            self.assertEqual(x[when]["traffic"] - b[when]["traffic"],
                                             x[when]["repaired"] - x[when]["broke"])
            for m in every[g][plan.MODEL_ARM]:
                self.assertEqual(m["changes"]["invalid"], m["changes"]["rounds"] - 1)
                self.assertEqual((m["changes"]["failed"], m["second_asks"]), (0, 1))
                whole = [c for a in m["steps"] for c in a["changes"]]
                self.assertEqual(len(whole), m["changes"]["made"] + m["rows"].get("ask", 0))
        whos = ["ranked/k_x"]
        readings = score.readings(every, whos)
        self.assertEqual(set(readings["arms"][score.STANDS]["grown"]),
                         {score.UNTOUCHED, plan.MODEL_ARM, *plan.FREE})
        for g in plan.GROUPS:
            (w,) = readings["size_of_a_win"][g]
            self.assertIn(w["better"], plan.BOTH)
            self.assertLessEqual(w["both"], min(w["it"], w["model"]))
        self.assertEqual(list(readings["by_loop"]), ["K"])
        self.assertIn("rung2", every["grown"][score.UNTOUCHED][0])
        said = json.dumps({"runs": score.kept(every), "readings": readings,
                           "bill": score.bill(records["grown"])})
        self.assertNotIn('"good"', said)
        early = score.played({**records, "grown": None}, jobs)
        self.assertIsNone(early["grown"][plan.MODEL_ARM])
        for row, there in (("GL-a", False), ("GL-b", True), ("GL-c", False), ("GL-d", False)):
            self.assertEqual(score.READ[row](early, score.STANDS) is not None, there, row)
        score.readings(early, whos)

    def test_what_each_kind_of_change_put_right(self):
        """The hidden policy sends billing at severity 2 to BILLING_SPECIALIST, from
        the business tier too, so one rule for two rows' sake is `several`."""
        gold = ticket(product="billing", customer_tier="pro", severity=3)
        silver = ticket(product="billing", severity=3)
        says = dict(zip(M.arrivals(), M.labels(M.hidden())))
        want = [q for t, q in says.items() if t in (gold, silver)] or [BIL, BIL]
        start = (rule(T2, product="billing", customer_tier="pro"),
                 rule(T2, product="billing", customer_tier="free"), rule(T1))
        job = a_few_rules(start, heard((gold, want[0]), (silver, want[-1])))
        merged = change(rule(want[0], product="billing"), ("R01", "R02"))
        rec = run.one_run(job, live=Live(says=[merged, change(rule(T1), ("R09",))]))
        m = score.modelled((job, rec))
        self.assertEqual([c["kind"] for a in m["steps"] for c in a["changes"]], ["several"])
        self.assertEqual((m["changes"]["made"], m["changes"]["unknown"], m["tail"]), (1, 1, True))
        self.assertEqual(m[score.STANDS]["rules"], 3)
        self.assertEqual(m[score.LAST]["rules"], 2)
        kinds = score.how_it_repairs([m])
        self.assertEqual(kinds["several"]["changes"], 1)
        self.assertEqual(kinds["several"]["repaired"] - kinds["several"]["broke"],
                         m[score.LAST]["traffic"] - m[score.STANDS]["traffic"])
        for raw, kind in ((change(rule(T1)), "new"), (change(rule(T1), "R01"), "one"),
                          (change(rule(T1), ("R01", "R01")), "one"),
                          ({"rule": None, "replaces": ["R01"]}, "out")):
            self.assertEqual(score.kind_of(raw), kind)

    def test_a_row_left_by_an_ask_is_read_apart(self):
        job = a_few_rules((rule(T1),), heard(*[(t, BIL) for t in (BILLING, BIG)]))
        m = score.modelled((job, run.one_run(job, live=Live(says=[]))))
        self.assertEqual([c["kind"] for a in m["steps"] for c in a["changes"]], ["row", "row"])
        self.assertEqual((m[score.LAST]["patches"], m[score.STANDS]["patches"]), (2, 0))


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def row(self, name, n):
        return score.adjudicate(name, [True] * n + [False] * (12 - n))

    def test_the_line_and_its_thin_label(self):
        for name in plan.ROWS:
            for n, verdict, thin in ((11, "holds", False), (10, "holds", True),
                                     (9, "refuted", True), (8, "refuted", False)):
                with self.subTest((name, n)):
                    r = self.row(name, n)
                    self.assertEqual((r["count"], r["verdict"], r["thin"], r["line"]),
                                     (n, verdict, thin, 10))

    def test_a_row_with_no_value(self):
        for won in (None, [True] * 11):
            r = score.adjudicate("GL-c", won)
            self.assertEqual((r["verdict"], r["count"], r["thin"]), ("unadjudicable", None, None))
            self.assertEqual(PT.verdict(r), PT.NONE)

    def test_the_prose_test_reads_the_rows(self):
        self.assertEqual(PT.verdict(self.row("GL-a", 10)), PT.HOLDS)
        self.assertEqual(PT.verdict(self.row("GL-d", 9)), PT.REFUTED)
        self.assertTrue(PT.thin_of(self.row("GL-d", 9)))
        self.assertEqual({PT.thread_of(r) for r in plan.ROWS}, {"GL"})
        self.assertTrue(all(PT.ROW.fullmatch(r) for r in plan.ROWS))

    def runs(self, grown=None, copies=None):
        """One list a group, its two runs at the traffic given under each arm."""
        at = {"untouched": (5, 5), "checked": (7, 7), "checked_window": (6, 9), "told": (1, 1),
              "window": (1, 1), "table": (1, 1), "model": (8, 8)}
        return {g: {arm: None if two is None else [{w: {"traffic": x} for w in ("stands", "last")}
                                                   for x in two]
                    for arm, two in {**at, **(over or {})}.items()}
                for g, over in (("grown", grown), ("copies", copies))}

    def test_above_the_better_of_the_two_sums_and_a_tie_counts_against(self):
        for model, won in (((8, 8), True), ((8, 7), False), ((1, 14), False), ((0, 16), True)):
            every = self.runs(grown={"model": model})
            self.assertEqual(score.READ["GL-a"](every, "stands"), [won], model)
        self.assertEqual(score.READ["GL-b"](every, "stands"), [True])

    def test_what_is_left_of_what_was_wrong_by_cross_products(self):
        """The untouched lists leave wrong 90 of 100 and 80; the model, 45 and 40,
        which is half of each; one more unit on the grown side turns the pair."""
        with mock.patch.object(score, "whole_of", return_value=100):
            for left, won in ((90, False), (91, True), (89, False)):
                every = self.runs(grown={"untouched": (10, 10), "model": (100, 100 - left)},
                                  copies={"untouched": (20, 20), "model": (60, 60)})
                self.assertEqual(score.READ["GL-c"](every, "stands"), [won], left)
            every["copies"]["model"] = None
            self.assertIsNone(score.READ["GL-c"](every, "stands"))

    def test_nineteen_in_twenty_is_met_at_its_edge(self):
        with mock.patch.object(score, "whole_of", return_value=100):
            for two, won in (((95, 95), True), ((90, 100), True), ((94, 95), False)):
                self.assertEqual(score.READ["GL-d"](self.runs(grown={"model": two}), "stands"),
                                 [won], two)


class TestTheChecks(unittest.TestCase):

    def test_no_check_plays_an_arm_on_one_of_the_lists(self):
        jobs = gates.jobs()
        self.assertEqual(len(set(jobs)), len(jobs))
        for what, args in jobs:
            self.assertIn(args[0], MD.SESSIONS if what == "recorded"
                          else [w for w in material.every_base() if w not in plan.LISTS])
        self.assertEqual(sum(w == "recorded" for w, _ in jobs), 120)
        self.assertEqual(sum(w == "served" for w, _ in jobs), 3)
        with self.assertRaises(ValueError):
            gates.spent_field(plan.LISTS[0], 2)

    def test_the_models_path_names_no_truth(self):
        self.assertEqual(gates.MODEL_PATH, (REPO / "grown/texts.py", REPO / "grown/loop.py"))
        for path in gates.MODEL_PATH:
            self.assertEqual(gates.leaked(path), [], path.name)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.py"
            p.write_text('def f(r, group):\n    return r["truth"], r["copies"]\n')
            self.assertEqual(gates.leaked(p), ["copies", "group", "truth"])

    def test_what_the_models_path_imports(self):
        def imported(name):
            out = set()
            for n in ast.walk(ast.parse((REPO / "grown" / name).read_text())):
                if isinstance(n, ast.Import):
                    out |= {a.name for a in n.names}
                elif isinstance(n, ast.ImportFrom):
                    out |= ({f"{n.module}.{a.name}" for a in n.names} if n.level == 0
                            and n.module in ("model_drift", "model_edit") else
                            {f".{a.name}" for a in n.names} if n.level else {n.module})
            return out - {"__future__", "typing", "json", "dataclasses"}
        self.assertEqual(imported("texts.py"),
                         {"harness.domain", "model_drift.texts", "model_edit.texts"})
        self.assertEqual(imported("loop.py"), {
            "edit.editor", "edit.lists", "model_drift.loop", "model_drift.texts",
            "model_edit.texts", "model_edit.loop", "selfcheck.check", ".plan", ".texts"})

    def test_a_message_that_says_more_is_caught(self):
        real, smoke = gates.the_messages, list(material.smoke_fields())
        with mock.patch.object(gates, "every_field", return_value=smoke):
            self.assertEqual(gates.gate_lists()[0], [])
            for extra in ("una de las copies", "otra linea"):
                with self.subTest(extra), mock.patch.object(
                        gates, "the_messages", lambda f: {
                            k: v + "\n" + extra for k, v in real(f).items()}):
                    self.assertTrue(gates.gate_lists()[0])

    def test_the_loop_check_asks_for_every_path(self):
        blank = {"problems": [], "notices": 1, "refused": gates.Counter(), "failed": 0,
                 "again": 0, "taken_out": 0, "several": 0, "capped": 0, "tail": 0, "edits": 1}
        done = lambda x: {("random", (SPENT,)): x, ("served", (SPENT,)): blank}
        self.assertEqual(len(gates.gate_loop(done(blank))["problems"]),
                         len(gates.KINDS_REFUSED) + 6)
        full = {**blank, "refused": gates.Counter(gates.KINDS_REFUSED), "failed": 1, "again": 1,
                "taken_out": 1, "several": 1, "capped": 1, "tail": 1}
        self.assertTrue(gates.gate_loop(done(full))["passes"])
        self.assertFalse(gates.gate_loop(done({**full, "problems": ["x"]}))["passes"])

    def test_a_count_that_moved_and_a_copy_drawn_again_are_caught(self):
        c = material.Counted(SPENT, 0, False, False, 3, *[None] * 3)
        with mock.patch.object(gates.material, "digests", return_value=plan.DIGESTS), \
             mock.patch.object(gates.material, "chosen", return_value=set(plan.LISTS)), \
             mock.patch.object(gates.material, "counted", return_value={
                 **plan.COUNTED, "first ten": {}}), \
             mock.patch.dict(plan.COPY_DRAWS, {SPENT: 2}):
            g, _ = gates.gate_material({"passes": True}, [c], [])
        self.assertEqual(len(g["problems"]), 3 + len(plan.COUNTED["first ten"]))

    def test_a_recorded_run_of_the_closed_plan_comes_out(self):
        """One of `GL-g3`'s 120."""
        self.assertEqual(gates.recorded("damaged", 0)["problems"], [])

    def test_the_suite_is_green_only_if_every_test_ran(self):
        for code, said, green in ((0, "Ran 5 tests of 5 in 1.0s\n\nOK (skipped=1)", True),
                                  (0, "Ran 4 tests of 5 in 1.0s\n\nOK", False),
                                  (1, "Ran 5 tests of 5 in 1.0s\n\nFAILED (problems=1)", False),
                                  (1, "no such module", False)):
            with mock.patch.object(gates.subprocess, "run", return_value=mock.Mock(
                    returncode=code, stdout="", stderr=said)):
                self.assertEqual(gates.run_suite()["passes"], green, said)

    def test_the_pool_is_edits(self):
        self.assertIs(gates.ER, ER)


if __name__ == "__main__":
    unittest.main()
