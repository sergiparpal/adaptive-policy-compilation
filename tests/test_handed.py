"""
`PLAN_HANDED.md`'s instrument, `handed/`. **No figure of the plan**: no test
pins a figure §0 declares. The figures are recomputed by `HD-g1` to `HD-g3` and
Stage A, never here; what is pinned here is that `DECLARED` is the plan's text.
Tickets, runs and records are built by hand, but for two things read off the
tree: the seed, installed from its record, and one smoke run per arm, through
`handed/run.py`'s own `a_run` over the smoke stream's first 33 cases, with a
model double that answers the same draft in every arm.

What is pinned:

  1. §11's constants, the client and the pin `PLAN_PLACEMENT.md`'s, the lines
     with their sides, `DECLARED` against §0's text, the order's seed no earlier
     plan's, the schedule and the smoke runs' order, the paths, and the gate,
     which counts every signature line, never whether the plan is signed.
  2. The texts: level 2's system prompt in place of level 3's and level 1's,
     and each arm's other texts the closed plans' by digest; `at` refusing a
     first message that is not level 3's system prompt.
  3. The seed: read by its identifier and digest, refused when either departs;
     installed with its rules marked as the seed's; a record held to it, and
     refused when its section, a rule or an edge departs; rebuilt with each
     birth seen as it happens.
  4. The arms: each proposer's messages the closed ones under level 2's system
     prompt; the label's route, at a reported error alone; on a corpus built by
     hand, the same record under the three arms, with `d`'s notice and `l`'s
     report at the reported error alone; and the record's texts read back.
  5. The resume: a partial under another arm, run or seed refused, and a
     resumed run giving back its notices and its reports.
  6. Nothing built, asked or written unsigned; the dry runs build no client and
     write nothing; a run and a session refuse before the key without what
     comes before them; the turn.
  7. A smoke run end to end in every arm: the record `a_run` writes passes the
     smoke check, holds the seed's section as it stood before the first case,
     and is read by the scorer; and the check failing on each fault.
  8. The at-once asks: the design, `A_0` the seed's own bytes, `A_l` the labels
     of an `l` record and refused on a report that is not one, the re-asks, the
     request through the SDK double, the smoke session's check and the turn.
  9. Stage C's terms: the breadth classes, a draft the DSL refuses, an empty
     object and a failed call read as no rule, a compile read with a rule the
     DSL refuses, its reading of *muchisimos*, exact lines on every side,
     medians and every thin rule, every reason a row has no value, and the word
     for a row of no value the prose test reads.
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from harness.domain import Case
from harness.dsl import Condition

from authorship import run as erun
from corrections import ask as c_ask
from corrections import plan as c_plan
from corrections import prompts as cprompts
from corrections import protocol as cprotocol
from manual import instrument as MI
from manual import prompts as mprompts
from placement import loop as pl_loop
from placement import plan as pl_plan
from placement import protocol as pl_protocol
from reasoned_loop import protocol as p
from reported import protocol as rprotocol
from rung2.engine2 import EDGE_OK, PriorityEngine, Rule2, Space

from handed import ask, gates, plan, protocol, references, run, sample, score, seed

from tests import test_prose_tables as prose
from tests.doubles import FixedResponses, OpenRouterShapedClient, fake_sdk

REPO = Path(__file__).resolve().parent.parent
F = Fraction
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1, "what": "", "source": ""}
SIGNED = {"passes": True, "found": 1, "unsigned": 0, "what": "", "source": ""}
T1, T2, T3, AM = "T1_GENERAL", "T2_TECHNICAL", "T3_ENGINEERING", "ACCOUNT_MANAGER"
PLAN_TEXT = (REPO / "PLAN_HANDED.md").read_text()
FLAT = " ".join(PLAN_TEXT.split())


class TempOut:
    """Points `plan.OUT` at a temporary directory for the block."""

    def __enter__(self) -> Path:
        self._d = tempfile.TemporaryDirectory()
        self._p = mock.patch.object(plan, "OUT", Path(self._d.name))
        self._p.start()
        return Path(self._d.name)

    def __exit__(self, *exc) -> None:
        self._p.stop()
        self._d.cleanup()


def ticket(**kw) -> dict:
    base = {"has_security_keyword": False, "severity": 3, "customer_tier": "pro",
            "product": "dashboard", "channel": "email", "prior_tickets_30d": 1,
            "off_hours": False, "language": "en"}
    return {**base, **kw}


def case(**kw) -> Case:
    return Case(**ticket(**kw))


def payload(action: str, *conds, beats=(), loses_to=(), **extra) -> dict:
    return {"action": action,
            "conditions": [{"attr": a, "op": o, "value": v} for a, o, v in conds],
            "beats": list(beats), "loses_to": list(loses_to), "note": "una regla", **extra}


ATTEMPT = {"provider": "DeepInfra", "reasoning_tokens": 12, "finish_reason": "stop",
           "native_finish_reason": "stop", "model": plan.MODEL, "error": None,
           "generation_id": "gen", "prompt_tokens": 10, "completion_tokens": 5}


def answer(pl: dict) -> p.Answer:
    return p.Answer(pl.get("action"), pl, json.dumps(pl), "stop", 1, [dict(ATTEMPT)],
                    reasoning="razonado", served_by="DeepInfra")


def as_json(x):
    return json.loads(json.dumps(x, default=str))


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


API = (T2, ("product", "eq", "api"))
API_LOW = (T3, ("product", "eq", "api"), ("severity", "gte", 3))
SEVERE = (T3, ("severity", "lte", 2))
DECISION = rprotocol.Decision(T2, "R0001", (("product", "eq", "api"),))


class LiveScript:
    """A live model that answers or raises what it is handed, one per call, and
    keeps every message list it was sent."""

    def __init__(self, *items):
        self.items, self.extra, self.sent = list(items), {}, []

    def ask(self, messages):
        self.sent.append(messages)
        got = self.items.pop(0)
        if isinstance(got, Exception):
            raise got
        self.extra = got.extra()
        return got


# ---------------------------------------------------------------------------
# 1. The constants, the schedule and the gate
# ---------------------------------------------------------------------------

class TestTheConstantsAreTheDraftedOnes(unittest.TestCase):

    def test_the_client_and_the_pin_are_plan_placements(self):
        for k in ("MODEL", "PROMPT", "TEMPERATURE", "REASONING", "MAX_TOKENS", "MAX_RETRIES",
                  "CALL_RETRY_WAIT", "RATE_LIMITED", "RATE_LIMIT_WAIT", "PROVIDER",
                  "PROVIDER_NAME", "COVERAGE", "N", "SEED", "IMPASSE", "CONFLICT", "ERROR",
                  "CAUSES", "STREAMS"):
            with self.subTest(k):
                self.assertEqual(getattr(plan, k), getattr(pl_plan, k))
        self.assertEqual(plan.PROVIDER, {"order": ["deepinfra/fp8"], "allow_fallbacks": False})
        self.assertEqual(plan.PROVIDER_NAME, "DeepInfra")
        self.assertEqual(plan.settings(), pl_plan.settings())
        self.assertEqual(plan.at_once_settings(),
                         {**pl_plan.settings(), "max_tokens": c_plan.AT_ONCE_MAX_TOKENS})
        self.assertEqual((plan.AT_ONCE_MAX_TOKENS, plan.MAX_REASKS),
                         (c_plan.AT_ONCE_MAX_TOKENS, c_plan.MAX_REASKS))

    def test_the_arms_the_runs_and_the_seed(self):
        self.assertEqual(plan.ARMS, ("c", "d", "l"))
        self.assertEqual((plan.BLIND, plan.DECIDED, plan.LABELLED), plan.ARMS)
        self.assertEqual(plan.LEVEL, 2)
        self.assertEqual(plan.COVERAGE, F(1, 2))
        self.assertEqual((plan.REPS, plan.N, plan.SEED, plan.SMOKE_N), (3, 2000, 17, 33))
        self.assertEqual((plan.MAX_ESCALATIONS, plan.MAX_CONSECUTIVE_FAILURES), (400, 5))
        self.assertEqual(plan.MIN_SIGNATURES, 1)
        self.assertEqual((plan.SEED_SOURCE, plan.SEED_ID),
                         (Path("results_family/ask_compile.json"), "deepseek/C2:1"))
        self.assertEqual((plan.SEED_MODEL, plan.SEED_LEVEL, plan.SEED_K, plan.SEED_BORN_AT),
                         ("deepseek", 2, 1, -1))
        self.assertEqual((plan.GAP_RULE, plan.GAP_QUEUE), ("H14", AM))
        self.assertEqual((plan.SESSIONS, plan.WORKERS, plan.PRIOR_ASKS),
                         (("smoke", "at_once"), 1, 3))
        self.assertEqual(references.everything().bit_count(), plan.SPACE_POINTS)

    def test_the_seeds_constants_are_declareds(self):
        s = plan.DECLARED["seed"]
        self.assertEqual((plan.SEED_RULES, plan.SEED_EDGES, plan.GAP_POINTS),
                         (s["rules"], s["edges"], s["gap"]))
        self.assertEqual(plan.KEPT_POINTS, plan.SPACE_POINTS - plan.GAP_POINTS)
        self.assertEqual(plan.KEPT_POINTS, s["space"])
        self.assertEqual(s["payload_sha256_16"], plan.SEED_SHA256[:16])
        self.assertEqual(s["id"], plan.SEED_ID)

    def test_the_lines_are_section_0s_as_fractions_on_their_sides(self):
        self.assertEqual(plan.LINES, {"HD-a": F(1, 2), "HD-b": F(1, 2), "HD-c": F(1, 2),
                                      "HD-d": 5, "HD-e": F(0), "HD-f": F(1, 2)})
        self.assertEqual(plan.SIDES, {"HD-a": ">=", "HD-b": ">=", "HD-c": "<", "HD-d": ">=",
                                      "HD-e": ">=", "HD-f": "<"})
        self.assertEqual(plan.HD_D_HARM, F(134_400, 1000))
        self.assertEqual((plan.MIN_RUNS, plan.HD_D_MIN_RUNS, plan.HD_E_MIN, plan.HD_F_MIN),
                         (2, 7, 2, 3))
        for rid, line in plan.LINES.items():
            with self.subTest(rid):
                self.assertIsInstance(line, (int, Fraction))
                self.assertNotIsInstance(line, float)

    def test_the_plan_states_them(self):
        rows = {m.group(1): m.group(0) for m in re.finditer(r"^\| \*\*(HD-[a-f])\*\* \|.*$",
                                                             PLAN_TEXT, re.M)}
        self.assertEqual(sorted(rows), ["HD-a", "HD-b", "HD-c", "HD-d", "HD-e", "HD-f"])
        bands = {"HD-a": ("≥ 1/2", "< 1/2"), "HD-b": ("≥ 1/2", "< 1/2"),
                 "HD-c": ("< 1/2", "≥ 1/2"), "HD-d": ("≥ 5", "≤ 4"),
                 "HD-e": ("≥ 0", "< 0"), "HD-f": ("< 1/2", "≥ 1/2")}
        for rid, (band, refuted) in bands.items():
            with self.subTest(rid):
                self.assertTrue(rows[rid].endswith(f"| **{band}** | **{refuted}** |"))
        self.assertIn("at most 1/1000 of the 134,400 points", rows["HD-d"])
        self.assertIn("`ORDER_SEED = 179`", PLAN_TEXT)
        self.assertIn('random.Random("PLAN_HANDED/order/179")', PLAN_TEXT)

    def test_declared_transcribes_figure_2(self):
        s = plan.DECLARED["seed"]
        table = [line for line in PLAN_TEXT.splitlines()
                 if re.match(r"^\s+\| \d+ \| \d \| [a-z]+ \| \d \| `R\d{4}` \|", line)]
        got, marks = [], {name: [] for name in ("r1", "r2", "r3", "smoke")}
        for line in table:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            idx = int(cells[0])
            got.append([idx, int(cells[1]), cells[2], int(cells[3]), cells[4].strip("`")])
            for name, cell in zip(("r1", "r2", "r3", "smoke"), cells[5:9]):
                if cell == "✓":
                    marks[name].append(idx)
        self.assertEqual(got, s["wrong"])
        self.assertEqual(marks, s["reported"])
        self.assertEqual({k: v[0] for k, v in s["reported"].items() if k != "smoke"},
                         s["first_reported"])
        self.assertIn("26 rules of 26, and the install derives 151 edges", FLAT)
        self.assertIn("**The reports** are 5, 7 and 10 under the three draws", FLAT)
        self.assertIn("first reported gap ticket is case 307, 288 and 32", FLAT)
        self.assertIn("1,996, 1,998 and 2,000 of the arrivals as they come", FLAT)
        self.assertEqual(s["transcriber_online"], {"r1": 1996, "r2": 1998, "r3": 2000})
        self.assertIn("**The smoke stream** reports case 32 and no other of the first 33 "
                      "cases", FLAT)
        self.assertEqual(s["smoke_reported_in_its_cases"], [32])

    def test_the_order_seed_is_the_next_prime_after_173_and_no_earlier_plans(self):
        def prime(n):
            return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))
        self.assertEqual(plan.ORDER_SEED, next(n for n in range(174, 300) if prime(n)))
        taken = set()
        for path in REPO.glob("*/plan.py"):
            if path.parent.name == "handed":
                continue
            for node in ast.walk(ast.parse(path.read_text())):
                if (isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant)
                        and isinstance(node.value.value, int)
                        and any(isinstance(t, ast.Name) and t.id.endswith("SEED")
                                for t in node.targets)):
                    taken.add(node.value.value)
        self.assertNotIn(plan.ORDER_SEED, taken)
        # Below this plan's own seed, as `PLAN_DEFAULT.md`'s lesson asks: a later
        # thread's may be larger.
        self.assertEqual(max(x for x in taken if x < plan.ORDER_SEED), 173)

    def test_the_schedule_alternates_from_the_shuffled_order(self):
        order = list(plan.ARMS)
        random.Random("PLAN_HANDED/order/179").shuffle(order)
        self.assertEqual(plan.arm_order(), order)
        self.assertEqual(list(plan.SMOKE_ARMS), order)
        sched = plan.schedule()
        self.assertEqual([list(x) for x in sched], plan.DECLARED["schedule"])
        self.assertEqual(sched, [(a, r) for r in (1, 2, 3) for a in order])

    def test_the_schedule_is_the_same_under_any_hash_seed(self):
        code = "import json; from handed import plan; print(json.dumps(plan.schedule()))"
        outs = set()
        for hs in ("0", "1", "4242"):
            env = {**os.environ, "PYTHONHASHSEED": hs}
            outs.add(subprocess.run([sys.executable, "-c", code], cwd=REPO, env=env,
                                    capture_output=True, text=True, check=True).stdout)
        self.assertEqual(len(outs), 1)

    def test_the_records_land_in_their_directory(self):
        with TempOut() as d:
            for path in (plan.sample_path(), plan.score_path(), plan.smoke_path("d"),
                         plan.run_path("l", 3), plan.partial_path("c_r2"),
                         plan.ask_path("at_once"), plan.ask_partial_path("smoke")):
                self.assertEqual(path.parent, d)
        self.assertEqual(plan.OUT, Path("results_handed"))
        for bad in (lambda: plan.run_path("v1c", 1), lambda: plan.run_path("l", 4),
                    lambda: plan.smoke_path("x"), lambda: plan.ask_path("pass1"),
                    lambda: plan.stream("x", 1)):
            with self.assertRaises(ValueError):
                bad()
        self.assertEqual((plan.tag("c", None), plan.tag("d", 2)), ("smoke_c", "d_r2"))

    def test_every_arm_reads_plan_placements_draws(self):
        for arm in plan.ARMS:
            for rep in (1, 2, 3):
                with self.subTest(arm=arm, rep=rep):
                    self.assertEqual(plan.stream(arm, rep), f"r{rep}")
                    self.assertEqual(plan.channel_of(arm, rep), pl_plan.channel_of("v1c", rep))
            self.assertEqual(plan.channel_of(arm, None), pl_plan.channel_of("v1c", None))
            self.assertEqual(plan.stream(arm, None), "smoke")

    def test_the_partial_files_are_ignored_by_git(self):
        self.assertIn("results_handed/*.partial.jsonl",
                      (REPO / ".gitignore").read_text().splitlines())


class TestTheGateCountsEverySignature(unittest.TestCase):

    def test_every_line_is_counted_and_one_is_needed(self):
        signed = "**Signed by Sergi: Sergi Parpal (date: 2026-12-12)**\n"
        blank = "**Signed by Sergi: ________ (date: ________)**\n"
        cases = ((blank, False), (signed, True), (signed + blank, False),
                 (signed * 2, True), (blank + signed, False),
                 ("no signature line at all\n", False))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "PLAN.md"
            for text, ok in cases:
                path.write_text(text)
                with self.subTest(text=text):
                    self.assertEqual(plan.gate_signature(path)["passes"], ok)
            self.assertFalse(plan.gate_signature(Path(d) / "absent.md")["passes"])

    def test_the_plan_carries_its_one_signature_line(self):
        """§0's, and no other. Whether it is filled in is not pinned: a test
        that pinned a draft's blank line would fail at the signature."""
        self.assertEqual(plan.gate_signature(REPO / "PLAN_HANDED.md")["found"],
                         plan.MIN_SIGNATURES)

    def test_the_gate_reads_this_plan(self):
        self.assertEqual(plan.PLAN, Path("PLAN_HANDED.md"))
        self.assertEqual(plan.gate_signature()["source"], "PLAN_HANDED.md")


# ---------------------------------------------------------------------------
# 2. The texts
# ---------------------------------------------------------------------------

class TestTheTexts(unittest.TestCase):

    def test_level_2s_system_prompt_and_the_plans_digests(self):
        self.assertEqual(protocol.SYSTEM_PROMPT, mprompts.loop_system_prompt(2))
        self.assertEqual(sha16(protocol.SYSTEM_PROMPT), plan.SYSTEM_PROMPT_SHA16)
        self.assertEqual(sha16(mprompts.compile_system_prompt(2)), plan.COMPILE_PROMPT_SHA16)
        self.assertEqual(sha16(mprompts.COMPILE_USER), plan.COMPILE_USER_SHA16)
        self.assertEqual(sha16(protocol.LEVEL3_SYSTEM_PROMPT), plan.LEVEL3_SYSTEM_PROMPT_SHA16)
        self.assertEqual(sha16(protocol.LEVEL1_SYSTEM_PROMPT), plan.LEVEL1_SYSTEM_PROMPT_SHA16)
        self.assertEqual(protocol.LEVEL3_SYSTEM_PROMPT, p.SYSTEM_PROMPT)
        self.assertEqual(protocol.LEVEL1_SYSTEM_PROMPT, cprotocol.SYSTEM_PROMPT)
        self.assertEqual(len({protocol.SYSTEM_PROMPT, protocol.LEVEL3_SYSTEM_PROMPT,
                              protocol.LEVEL1_SYSTEM_PROMPT}), 3)

    def test_each_arm_sends_the_closed_texts_but_the_system_prompt(self):
        closed = {"c": p.digests(), "d": rprotocol.digests("v1r"), "l": cprotocol.digests("l")}
        for arm in plan.ARMS:
            with self.subTest(arm):
                mine = protocol.digests(arm)
                self.assertEqual(mine["system_prompt"], plan.SYSTEM_PROMPT_SHA16)
                self.assertEqual({k: v for k, v in mine.items() if k != "system_prompt"},
                                 {k: v for k, v in closed[arm].items() if k != "system_prompt"})
        self.assertEqual(len({protocol.fingerprint(a) for a in plan.ARMS}), 3)
        self.assertEqual(protocol.digests("d")["review_paragraph"], plan.REVIEW_PARAGRAPH_SHA16)
        self.assertEqual(protocol.digests("l")["report"], plan.REPORT_SHA16)
        self.assertEqual(protocol.digests("c")["blind_base"], plan.BLIND_BASE_SHA16)
        self.assertEqual((protocol.notice_template("d"), protocol.notice_template("c"),
                          protocol.notice_template("l")), (rprotocol.TEMPLATE, None, None))
        self.assertEqual((protocol.report_template("l"), protocol.report_template("c"),
                          protocol.report_template("d")), (cprotocol.REPORT, None, None))
        with self.assertRaises(ValueError):
            protocol.texts("v1c")

    def test_at_replaces_level_3s_system_prompt_and_nothing_else(self):
        msgs = p.messages_for(case())
        got = protocol.at(protocol.SYSTEM_PROMPT, msgs)
        self.assertEqual(got[0], {"role": "system", "content": protocol.SYSTEM_PROMPT})
        self.assertEqual(got[1:], msgs[1:])
        self.assertEqual(got, cprotocol.messages_for(case(), system=protocol.SYSTEM_PROMPT))
        for bad in ([], protocol.at(protocol.SYSTEM_PROMPT, msgs),
                    cprotocol.messages_for(case())):
            with self.assertRaises(protocol.NotTheSystemPrompt):
                protocol.at(protocol.SYSTEM_PROMPT, bad)

    def test_the_gates_on_the_texts_and_the_requests(self):
        self.assertTrue(gates.texts()["passes"])
        self.assertTrue(gates.requests()["passes"])
        self.assertTrue(gates.at_once()["passes"])


# ---------------------------------------------------------------------------
# 3. The seed
# ---------------------------------------------------------------------------

def seed_file(d: Path, **change) -> Path:
    """The seed's record, cut to its row, with `change` applied to the row."""
    row = copy.deepcopy(seed.row())
    for k, v in change.items():
        if k == "payload_rule_action":
            row["payload"]["rules"][0]["action"] = v
        else:
            row[k] = v
    path = d / "ask_compile.json"
    path.write_text(json.dumps({"rows": [row]}))
    return path


class TestTheSeed(unittest.TestCase):

    def test_it_is_read_by_its_identifier_and_its_digest(self):
        row = seed.row()
        self.assertEqual(row["id"], plan.SEED_ID)
        self.assertEqual(seed.payload_digest(row["payload"]), plan.SEED_SHA256)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(seed.row(seed_file(Path(d)))["id"], plan.SEED_ID)
            for change in ({"payload_rule_action": T3}, {"level": 3}, {"valid": False},
                           {"id": "deepseek/C2:2"}):
                with self.subTest(change=change), self.assertRaises(seed.SeedError):
                    seed.row(seed_file(Path(d), **change))
            twice = Path(d) / "twice.json"
            twice.write_text(json.dumps({"rows": [seed.row(), seed.row()]}))
            with self.assertRaises(seed.SeedError):
                seed.row(twice)

    def test_its_rules_are_marked_as_the_seeds_and_its_edges_accepted(self):
        inst = seed.install(MI.space())
        self.assertEqual([r.rule_id for r in inst.rules],
                         [f"R{i:04d}" for i in range(1, len(inst.rules) + 1)])
        self.assertTrue(all(r.born_at == plan.SEED_BORN_AT for r in inst.rules))
        self.assertTrue(all(why == EDGE_OK for *_, why in inst.engine.edge_log))
        sec = seed.section(inst)
        self.assertEqual((sec["id"], sec["payload_sha256"], sec["born_at"], sec["edges"]),
                         (plan.SEED_ID, plan.SEED_SHA256, plan.SEED_BORN_AT,
                          len(inst.engine.edge_log)))

    def test_a_record_is_held_to_it_and_refused_where_it_departs(self):
        inst = seed.install(MI.space())
        rec = as_json({"base": seed.section(inst),
                       "rules": [r.as_dict() for r in inst.rules],
                       "edge_log": [list(x) for x in inst.engine.edge_log]})
        seed.held_to(rec, seed.install(MI.space()))
        bad_section = copy.deepcopy(rec)
        bad_section["base"]["edges"] += 1
        bad_rule = copy.deepcopy(rec)
        bad_rule["rules"][3]["action"] = AM if bad_rule["rules"][3]["action"] != AM else T1
        bad_edge = copy.deepcopy(rec)
        bad_edge["edge_log"][5][2] = "cycle"
        no_rule = copy.deepcopy(rec)
        no_rule["rules"] = no_rule["rules"][1:]
        for name, r in (("section", bad_section), ("rule", bad_rule), ("edge", bad_edge),
                        ("missing", no_rule)):
            with self.subTest(name), self.assertRaises(seed.SeedError):
                seed.held_to(r, seed.install(MI.space()))
        with self.assertRaises(seed.SeedError):
            seed.births_view({"rules": [], "edge_log": []})

    def test_a_section_taken_after_a_birth_is_not_the_seeds(self):
        """`a_run` takes it before the first case: a birth's edges join the
        log the section counts."""
        inst = seed.install(MI.space())
        before = seed.section(inst)
        rule = Rule2(rule_id="", action=AM,
                     conditions=[Condition("customer_tier", "eq", "business"),
                                 Condition("prior_tickets_30d", "gte", 8)])
        inst.engine.add(rule, born_at=1)
        inst.engine.edge_log.append((rule.rule_id, "R0016",
                                     inst.engine.try_edge(rule.rule_id, "R0016")))
        self.assertNotEqual(seed.section(inst), before)
        self.assertEqual(seed.section(seed.install(MI.space())), before)


# ---------------------------------------------------------------------------
# 4. The arms
# ---------------------------------------------------------------------------

L2 = protocol.SYSTEM_PROMPT


def corpus() -> list[Case]:
    """Case 0 is an impasse on the empty base, which writes the API rule. Case 1
    is an api ticket the API rule decides wrongly, reported under its draw: a
    reported error, whose draft lies inside the API rule, so no round is sent.
    Case 2 is an impasse whose draft crosses the API rule, so a placement round
    is sent."""
    return [case(product="api"), case(product="api", severity=4),
            case(product="dashboard", severity=1)]


LABELS = [(T2, "H16"), (T3, "H15"), (T3, "H06")]
DRAWS = [0.9, 0.1, 0.9]


def answers() -> list[p.Answer]:
    return [answer(payload(*API)), answer(payload(*API_LOW)), answer(payload(*SEVERE)),
            answer(payload(*SEVERE, beats=["R0001"]))]


def looped(arm: str, d: Path, items=None, clock=None):
    """The loop under `arm`'s escalation and proposer, from an empty base, over a
    live double serving `answers()` in order."""
    live = LiveScript(*(items if items is not None else answers()))
    path = d / f"{arm}.partial.jsonl"
    rows, _ = erun.open_partial(path, {"plan": "test", "arm": arm})
    kw = {} if clock is None else {"clock": clock}
    prop = protocol.PROPOSERS[arm](live, path, rows, **kw)
    eng = PriorityEngine(space=MI.space())
    res = protocol.run_loop(arm, corpus(), LABELS, eng, prop, DRAWS, clock=lambda: 0.0)
    prop.flush()
    return res, eng, live.sent, prop


class TestTheArms(unittest.TestCase):

    def test_the_proposers_and_the_escalations(self):
        self.assertTrue(issubclass(protocol.PROPOSERS["c"], cprotocol.Reporting))
        self.assertIs(protocol.PROPOSERS["c"], protocol.PROPOSERS["l"])
        self.assertTrue(issubclass(protocol.PROPOSERS["d"], rprotocol.Stamped))
        self.assertEqual({c.system for c in protocol.PROPOSERS.values()}, {L2})
        self.assertIs(protocol.escalation("c", LABELS), pl_protocol.propose_v1c)
        self.assertIs(protocol.escalation("d", LABELS), rprotocol.propose_v1r)
        with self.assertRaises(ValueError):
            protocol.escalation("v1c", LABELS)

    def test_each_proposer_sends_its_closed_messages_under_level_2(self):
        c, draft = case(product="api", severity=4), answer(payload(*API_LOW))
        with tempfile.TemporaryDirectory() as d:
            for arm in plan.ARMS:
                with self.subTest(arm):
                    live = LiveScript(answer(payload(*API_LOW)), answer(payload(*API_LOW)))
                    path = Path(d) / f"{arm}.partial.jsonl"
                    rows, _ = erun.open_partial(path, {"plan": "test"})
                    prop = protocol.PROPOSERS[arm](live, path, rows)
                    if arm == plan.DECIDED:
                        prop.decision = DECISION
                    if arm == plan.LABELLED:
                        prop.reports[3] = T3
                    prop.first(c, 3)
                    prop.placement(c, draft, "lista", 3)
                    if arm == plan.DECIDED:
                        want = [protocol.at(L2, rprotocol.messages_for(c, decision=DECISION)),
                                protocol.at(L2, rprotocol.messages_for(
                                    c, draft, "lista", decision=DECISION))]
                        self.assertEqual(protocol.notice_at(prop), [DECISION.kept(3)])
                    else:
                        queue = T3 if arm == plan.LABELLED else None
                        want = [cprotocol.messages_for(c, queue=queue, system=L2),
                                cprotocol.messages_for(c, draft, "lista", queue=queue,
                                                       system=L2)]
                    self.assertEqual(live.sent, want)
                    if arm == plan.BLIND:
                        self.assertEqual(want, [protocol.at(L2, p.messages_for(c)),
                                                protocol.at(L2, p.messages_for(c, draft,
                                                                               "lista"))])

    def test_the_label_reaches_l_at_a_reported_error_alone(self):
        seen = []

        def fake(engine, case_, idx, cause, proposer, channels, clock=None):
            seen.append((idx, cause, dict(proposer.reports)))
            return {}

        prop = SimpleNamespace(reports={})
        with mock.patch.object(pl_protocol, "propose_v1c", side_effect=fake):
            go = protocol.escalation("l", LABELS)
            for idx, cause in enumerate((plan.IMPASSE, plan.CONFLICT, plan.ERROR)):
                go(None, case(), idx, cause, prop, [])
        self.assertEqual(seen, [(0, plan.IMPASSE, {}), (1, plan.CONFLICT, {}),
                                (2, plan.ERROR, {2: LABELS[2][0]})])
        self.assertEqual(protocol.reports_handed(prop), {"2": LABELS[2][0]})

    def test_a_loop_gives_the_same_record_in_every_arm_with_each_text_at_the_error_alone(self):
        got = {}
        with tempfile.TemporaryDirectory() as d:
            for arm in plan.ARMS:
                res, eng, sent, prop = looped(arm, Path(d))
                got[arm] = (as_json(pl_loop.record_of(res, eng)), sent, prop)
        (rec_c, sent_c, prop_c), (rec_d, sent_d, prop_d), (rec_l, sent_l, prop_l) = (
            got["c"], got["d"], got["l"])
        self.assertEqual(rec_c, rec_d)
        self.assertEqual(rec_c, rec_l)
        self.assertEqual([x["kind"] for x in rec_c["escalations"]],
                         [plan.IMPASSE, plan.ERROR, plan.IMPASSE])
        self.assertEqual([len(m) for m in sent_c], [2, 2, 2, 4])   # a round at case 2 alone
        self.assertEqual((protocol.notice_at(prop_c), protocol.reports_handed(prop_c)), ([], {}))
        self.assertEqual((protocol.notice_at(prop_d), protocol.reports_handed(prop_d)),
                         ([DECISION.kept(1)], {}))
        self.assertEqual((protocol.notice_at(prop_l), protocol.reports_handed(prop_l)),
                         ([], {"1": T3}))
        for k, (c, dd, ll) in enumerate(zip(sent_c, sent_d, sent_l)):
            with self.subTest(call=k):
                self.assertTrue(all(m[0] == {"role": "system", "content": L2}
                                    for m in (c, dd, ll)))
                if k == 1:                       # case 1's first call: the reported error
                    self.assertTrue(rprotocol.apart_by_the_notice(c, dd, DECISION))
                    self.assertTrue(cprotocol.one_report_apart(c, ll, T3))
                else:
                    self.assertEqual(c, dd)
                    self.assertEqual(c, ll)

    def test_the_record_says_where_each_text_was_sent(self):
        with tempfile.TemporaryDirectory() as d:
            recs = {}
            for arm in plan.ARMS:
                res, eng, _, prop = looped(arm, Path(d))
                recs[arm] = {**as_json(pl_loop.record_of(res, eng)),
                             "notice_at": protocol.notice_at(prop),
                             "reports_handed": protocol.reports_handed(prop)}
        with mock.patch.object(plan, "labels", return_value=LABELS):
            for arm in plan.ARMS:
                with self.subTest(arm):
                    ok, why = run.texts_as_the_record_says(arm, recs[arm])
                    self.assertTrue(ok, why)
            c_told = {**recs["c"], "notice_at": recs["d"]["notice_at"]}
            c_reported = {**recs["c"], "reports_handed": {"1": T3}}
            d_reported = {**recs["d"], "reports_handed": {"1": T3}}
            l_elsewhere = {**recs["l"], "reports_handed": {"0": T2, "1": T3}}
            l_wrong = {**recs["l"], "reports_handed": {"1": T2}}
            l_none = {**recs["l"], "reports_handed": {}}
            l_no_error = {**l_none, "escalations": [e for e in recs["l"]["escalations"]
                                                    if e["kind"] != plan.ERROR]}
            d_misnamed = {**recs["d"], "notice_at": [{**DECISION.kept(1), "queue": T3}]}
            for name, arm, rec in (("c told", "c", c_told), ("c reported", "c", c_reported),
                                   ("d reported", "d", d_reported),
                                   ("l elsewhere", "l", l_elsewhere), ("l wrong", "l", l_wrong),
                                   ("l none", "l", l_none), ("l no error", "l", l_no_error),
                                   ("d misnamed", "d", d_misnamed)):
                with self.subTest(name):
                    self.assertFalse(run.texts_as_the_record_says(arm, rec)[0])

    def test_the_proposers_path_names_no_policy_and_compares_no_label(self):
        for rel in gates.PROPOSER_PATH:
            tree = ast.parse((REPO / "handed" / rel).read_text())
            names = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    names |= {a.name for a in node.names}
                elif isinstance(node, ast.ImportFrom):
                    names |= {node.module or ""} | {a.name for a in node.names}
            with self.subTest(rel):
                self.assertFalse({n for n in names for bad in (
                    "hidden_policy", "HIDDEN_DSL", "ceiling_check", "hidden_priority",
                    "rung4", "references", "score") if bad in n})
        self.assertTrue(gates.no_label_on_the_proposers_path()["passes"])


# ---------------------------------------------------------------------------
# 5. The resume
# ---------------------------------------------------------------------------

class TestTheResume(unittest.TestCase):

    def test_a_partial_under_another_arm_run_or_seed_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.partial.jsonl"
            mine = run.protocol_header("d", plan.N, "d_r1", 1)
            erun.open_partial(path, mine)
            other_seed = copy.deepcopy(mine)
            other_seed["base_seed"]["payload_sha256"] = "0" * 64
            for other in (run.protocol_header("c", plan.N, "d_r1", 1),
                          run.protocol_header("l", plan.N, "d_r1", 1),
                          run.protocol_header("d", plan.N, "d_r1", 2),
                          run.protocol_header("d", plan.SMOKE_N, "smoke_d", None),
                          other_seed):
                self.assertNotEqual(other, mine)
                with self.assertRaises(SystemExit):
                    erun.open_partial(path, other)

    def test_the_header_names_the_plan_the_arm_the_texts_the_seed_and_the_draws(self):
        h = run.protocol_header("l", plan.N, "l_r2", 2)
        self.assertEqual((h["plan"], h["protocol"], h["arm"], h["level"], h["provider"]),
                         ("PLAN_HANDED.md", "v1c+l", "l", 2, plan.PROVIDER))
        self.assertEqual(h["texts_sha16"], protocol.digests("l"))
        self.assertEqual(h["fingerprint"], protocol.fingerprint("l"))
        self.assertEqual(h["base_seed"], {"source": str(plan.SEED_SOURCE), "id": plan.SEED_ID,
                                          "payload_sha256": plan.SEED_SHA256})
        self.assertEqual(h["draws_seed"], "PLAN_CHANNEL/channel/97/r2")
        self.assertEqual((h["seed"], h["cap"], h["settings"]),
                         (plan.SEED, plan.MAX_ESCALATIONS, plan.settings()))

    def test_a_resumed_run_gives_back_its_answers_its_notices_and_its_reports(self):
        for arm in (plan.DECIDED, plan.LABELLED):
            with self.subTest(arm), tempfile.TemporaryDirectory() as d:
                res, eng, _, prop = looped(arm, Path(d))
                rows, resumed = erun.open_partial(Path(d) / f"{arm}.partial.jsonl",
                                                  {"plan": "test", "arm": arm})
                self.assertTrue(resumed)
                again, eng2, sent2, prop2 = looped(arm, Path(d), items=[])
                self.assertEqual(sent2, [])
                self.assertEqual(as_json(pl_loop.record_of(again, eng2)),
                                 as_json(pl_loop.record_of(res, eng)))
                self.assertEqual(protocol.notice_at(prop2), protocol.notice_at(prop))
                self.assertEqual(protocol.reports_handed(prop2), protocol.reports_handed(prop))


# ---------------------------------------------------------------------------
# 6. Nothing unsigned, and the order of events
# ---------------------------------------------------------------------------

def fake_checks(passes: bool = True) -> gates.Checks:
    g = {"passes": passes}
    return gates.Checks(g1=g, g2=g, g3=g, g4=SIGNED)


def stage_a(d: Path, **over) -> None:
    design = run.references_sha16()
    design.update(over)
    (d / "sample.json").write_text(json.dumps({"design": design}))


class TestNothingIsBuiltOrWrittenUnsigned(unittest.TestCase):

    def refuses(self, main, argv):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             mock.patch.object(gates, "run_checks",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch.object(pl_protocol, "Asker",
                               side_effect=AssertionError("asker built")) as asker, \
             mock.patch.object(c_ask, "AtOnceAsker",
                               side_effect=AssertionError("asker built")) as at_once, \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write:
            with self.assertRaises(SystemExit):
                main(argv)
        for m in (checks, asker, at_once, fetch, write):
            m.assert_not_called()

    def test_stage_b_refuses_before_anything(self):
        self.refuses(run.main, ["--smoke"])
        for arm, rep in plan.schedule():
            with self.subTest(arm=arm, rep=rep):
                self.refuses(run.main, ["--arm", arm, "--rep", str(rep)])
        for session in plan.SESSIONS:
            with self.subTest(session=session):
                self.refuses(ask.main, ["--session", session])

    def test_the_free_writers_refuse_too(self):
        self.refuses(sample.main, [])
        self.refuses(score.main, [])

    def test_the_dry_runs_build_no_client_need_no_key_and_write_nothing(self):
        with mock.patch.dict(os.environ), TempOut(), \
             mock.patch.object(gates, "run_checks", return_value=fake_checks()), \
             mock.patch.object(gates, "report"), \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(pl_protocol, "Asker",
                               side_effect=AssertionError("asker built")) as asker, \
             mock.patch.object(c_ask, "AtOnceAsker",
                               side_effect=AssertionError("asker built")) as at_once, \
             mock.patch.object(Path, "write_text",
                               side_effect=AssertionError("wrote")) as write, \
             mock.patch("builtins.print"):
            os.environ.pop("OPENROUTER_API_KEY", None)
            for main in (run.main, ask.main, sample.main, score.main):
                with self.subTest(main.__module__):
                    self.assertEqual(main(["--dry-run"]), 0)
        for m in (fetch, asker, at_once, write):
            m.assert_not_called()

    def test_a_failed_check_fails_the_dry_run(self):
        with TempOut(), mock.patch.object(gates, "run_checks", return_value=fake_checks(False)), \
             mock.patch.object(gates, "report"), mock.patch("builtins.print"):
            for main in (run.main, ask.main, sample.main, score.main):
                with self.subTest(main.__module__):
                    self.assertEqual(main(["--dry-run"]), 1)

    def test_a_run_refuses_before_the_key_without_what_comes_before_it(self):
        with TempOut() as d, \
             mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
             mock.patch("reuse.run.fetch_key_info",
                        side_effect=AssertionError("asked")) as fetch, \
             mock.patch.object(gates, "run_checks",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch("builtins.print"):
            first = plan.schedule()[0]
            for argv in (["--smoke"], ["--arm", first[0], "--rep", "1"]):
                with self.subTest(argv), self.assertRaises(SystemExit):
                    run.main(argv)           # no Stage A record
            stage_a(d)
            self.assertTrue(run.sample_check()[0])
            with self.assertRaises(SystemExit):
                run.main(["--arm", first[0], "--rep", "1"])      # no smoke record
            for session in plan.SESSIONS:
                with self.subTest(session), self.assertRaises(SystemExit):
                    ask.main(["--session", session])            # no smoke runs
        fetch.assert_not_called()
        checks.assert_not_called()

    def test_a_stage_a_record_under_another_schedule_draws_or_texts_is_refused(self):
        with TempOut() as d:
            for over in ({"schedule": [["c", 1]]},
                         {"streams": {"r1": {"seed": "x", "sha16": "y"}}},
                         {"fingerprints": {"c": "0" * 16, "d": "1" * 16, "l": "2" * 16}}):
                stage_a(d, **over)
                with self.subTest(over=list(over)):
                    self.assertFalse(run.sample_check()[0])

    def test_the_turn(self):
        with TempOut():
            (a1, _), (a2, _) = plan.schedule()[:2]
            self.assertTrue(run.turn_check(a1, 1)[0])
            self.assertFalse(run.turn_check(a2, 1)[0])
            plan.run_path(a1, 1).parent.mkdir(parents=True, exist_ok=True)
            plan.run_path(a1, 1).write_text("{}")
            self.assertTrue(run.turn_check(a2, 1)[0])
            self.assertEqual(run.next_run(), (a2, 1))
            self.assertEqual(run.next_smoke(), plan.SMOKE_ARMS[0])
            plan.smoke_path(plan.SMOKE_ARMS[0]).write_text("{}")
            self.assertEqual(run.next_smoke(), plan.SMOKE_ARMS[1])


# ---------------------------------------------------------------------------
# 7. A smoke run end to end, and its check
# ---------------------------------------------------------------------------

BUSINESS_8 = (AM, ("customer_tier", "eq", "business"), ("prior_tickets_30d", "gte", 8))


class Scripted:
    """A live model that drafts `BUSINESS_8` at every first call and, at a
    placement round, puts it above every rule the round's message names: the
    engine drops the ones the round did not list, and refuses some of the rest
    for closing a cycle."""

    def __init__(self):
        self.sent, self.extra = [], {}

    def ask(self, messages):
        self.sent.append(messages)
        if len(messages) == 2:
            got = answer(payload(*BUSINESS_8))
        else:
            listed = list(dict.fromkeys(re.findall(r"\bR\d{4}\b", messages[-1]["content"])))
            got = answer(payload(*BUSINESS_8, beats=listed))
        self.extra = got.extra()
        return got


def smoke_run(arm: str) -> tuple[int, dict, Scripted]:
    """`a_run` in smoke mode under `TempOut`, over the scripted model."""
    live = Scripted()
    with mock.patch.object(run.pl_protocol, "Asker", return_value=None), \
         mock.patch.object(run.p, "Live", return_value=live), \
         mock.patch("builtins.print"):
        code = run.a_run(arm, None, False, fake_checks())
    return code, json.loads(plan.smoke_path(arm).read_text()), live


class TestASmokeRunEndToEnd(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.out = TempOut()
        cls.d = cls.out.__enter__()
        cls.runs = {arm: smoke_run(arm) for arm in plan.SMOKE_ARMS}

    @classmethod
    def tearDownClass(cls):
        cls.out.__exit__(None, None, None)

    def test_the_record_a_run_writes_passes_the_smoke_check(self):
        for arm, (code, rec, live) in self.runs.items():
            with self.subTest(arm):
                self.assertEqual(code, 0, run.smoke_check(arm)[1])
                self.assertEqual([(e["idx"], e["kind"]) for e in rec["escalations"]],
                                 [(32, plan.ERROR)])
                self.assertEqual(len(live.sent), 2)            # the first call and a round
                self.assertEqual(rec["escalations"][0]["verdict"], "nacida")
                self.assertFalse(self.d.joinpath(f"loop_smoke_{arm}.partial.jsonl").exists())

    def test_the_seeds_section_is_taken_before_the_first_case(self):
        fresh = seed.section(seed.install(Space()))
        for arm, (_, rec, _) in self.runs.items():
            with self.subTest(arm):
                self.assertEqual(rec["base"], fresh)
                self.assertGreater(len(rec["edge_log"]), rec["base"]["edges"])
                seed.held_to(rec, seed.install(Space()))

    def test_each_arm_sends_its_text_at_the_reported_ticket(self):
        firsts = {arm: live.sent[0] for arm, (_, _, live) in self.runs.items()}
        rec_d = self.runs["d"][1]
        self.assertEqual(len(rec_d["notice_at"]), 1)
        named = rec_d["notice_at"][0]
        self.assertEqual(named["idx"], 32)
        decision = rprotocol.Decision(named["queue"], named["rule_id"], tuple(
            (c["attr"], c["op"], c["value"] if not isinstance(c["value"], list)
             else tuple(c["value"]))
            for c in next(r for r in rec_d["rules"]
                          if r["rule_id"] == named["rule_id"])["conditions"]))
        self.assertTrue(rprotocol.apart_by_the_notice(firsts["c"], firsts["d"], decision)
                        or named["rule"] in firsts["d"][1]["content"])
        self.assertTrue(cprotocol.one_report_apart(firsts["c"], firsts["l"],
                                                   plan.labels()[32][0]))
        self.assertEqual(self.runs["l"][1]["reports_handed"], {"32": plan.labels()[32][0]})
        self.assertEqual((self.runs["c"][1]["notice_at"], self.runs["c"][1]["reports_handed"]),
                         ([], {}))

    def test_the_scorer_reads_a_smoke_record(self):
        rec = self.runs["c"][1]
        got = score.read_run("c", "smoke", rec, score.masks(), "smoke")
        self.assertEqual(got["cases_read"], plan.SMOKE_N)
        self.assertFalse(got["complete"])
        self.assertEqual([b["idx"] for b in got["births"]], [32])
        self.assertEqual(got["first_gap_ticket"]["idx"], 32)
        self.assertEqual(got["first_calls_at_gap_tickets"][0]["breadth"], "whole at 8")
        self.assertEqual(got["first_calls_at_gap_tickets"][0]["queue"], AM)
        b = got["births"][0]
        self.assertEqual(set(b["beats"]) | {x["loser"] for x in b["refused"]}, set(b["listed"]))
        self.assertEqual(set(b["policy_sides"]), set(b["listed"]))
        self.assertTrue(b["refused"])
        for x in b["refused"]:
            self.assertEqual(x["winner"], b["rule_id"])
            self.assertIsInstance(x["shared_points_wrong_in_B"], int)
        self.assertEqual(got["call_stats"]["providers"], {"DeepInfra": 2})

    def test_each_fault_fails_the_check(self):
        rec = self.runs["d"][1]

        def check(r) -> bool:
            path = self.d / "faulty.json"
            path.write_text(json.dumps(r))
            return run.smoke_check("d", path)[0]

        self.assertTrue(check(rec))
        faults = {}
        r = copy.deepcopy(rec)
        r["escalations"][0]["calls"][0]["call_attempts"][0]["provider"] = "Baidu"
        faults["elsewhere"] = r
        r = copy.deepcopy(rec)
        for c in r["escalations"][0]["calls"]:
            c["reasoning"] = None
            for a in c["call_attempts"]:
                a["reasoning_tokens"] = 0
        faults["did not reason"] = r
        r = copy.deepcopy(rec)
        r["escalations"][0]["calls"][0]["call_attempts"][0]["finish_reason"] = "length"
        faults["cut"] = r
        r = copy.deepcopy(rec)
        r["base"]["edges"] += 1
        faults["another base"] = r
        faults["another protocol"] = {**rec, "protocol": "v1c+c"}
        faults["another system prompt"] = {**rec, "system_prompt": protocol.LEVEL3_SYSTEM_PROMPT}
        faults["no notice"] = {**rec, "notice_at": []}
        faults["a report"] = {**rec, "reports_handed": {"32": AM}}
        faults["rows"] = {**rec, "records": rec["records"][:-1]}
        r = copy.deepcopy(rec)
        r["escalations"] = []
        faults["no escalation"] = r
        r = copy.deepcopy(rec)
        r["records"][5]["draw"] = 0.999
        faults["trigger"] = r
        for name, r in faults.items():
            with self.subTest(name):
                self.assertFalse(check(r))

    def test_attempts_refused_for_the_rate_are_counted_and_not_read(self):
        rec = copy.deepcopy(self.runs["c"][1])
        refused = {"provider": None, "reasoning_tokens": None, "finish_reason": None,
                   "error": plan.RATE_LIMITED}
        rec["escalations"][0]["calls"][0]["call_attempts"][:0] = [refused, refused]
        path = self.d / "limited.json"
        path.write_text(json.dumps(rec))
        ok, why = run.smoke_check("c", path)
        self.assertTrue(ok, why)
        self.assertIn("2 refused for the rate", why)


# ---------------------------------------------------------------------------
# 8. The at-once asks
# ---------------------------------------------------------------------------

def l_record(reports: dict[int, str]) -> dict:
    """An `l` record built by hand: escalations at the cases of `reports`, all
    reported errors but case 9, an impasse; truth off the corpus labels."""
    labels = plan.labels()
    rows = [{"idx": i, "truth": labels[i][0]} for i in range(20)]
    escs = [{"idx": i, "kind": plan.ERROR} for i in sorted(reports)] + [
        {"idx": 9, "kind": plan.IMPASSE}]
    return {"records": rows, "escalations": sorted(escs, key=lambda e: e["idx"]),
            "reports_handed": {str(i): q for i, q in reports.items()}}


def l_records() -> dict[int, dict]:
    labels = plan.labels()
    return {k: l_record({i: labels[i][0] for i in (k, k + 3)}) for k in (1, 2, 3)}


class TestTheAtOnceAsks(unittest.TestCase):

    def test_the_design(self):
        (smoke,) = ask.design("smoke")
        self.assertEqual((smoke.id, smoke.kind, smoke.k, smoke.labelled),
                         ("smoke:A_0:1", "A_0", 1, ()))
        asks = ask.design("at_once", l_records())
        self.assertEqual([a.id for a in asks],
                         [f"at_once:{kind}:{k}" for k in (1, 2, 3) for kind in ("A_l", "A_0")])
        labels = plan.labels()
        for a in asks:
            with self.subTest(a.id):
                want = () if a.kind == "A_0" else ((a.k, labels[a.k][0]),
                                                   (a.k + 3, labels[a.k + 3][0]))
                self.assertEqual(a.labelled, want)
        with self.assertRaises(ask.NotHanded):
            ask.design("at_once", {1: l_records()[1]})
        with self.assertRaises(ValueError):
            ask.design("pass1")

    def test_a_report_that_is_not_the_label_is_refused(self):
        labels = plan.labels()
        wrong = next(q for q in (T1, T2, T3, AM) if q != labels[1][0])
        for rec in (l_record({1: wrong}), {**l_record({1: labels[1][0]}),
                                           "reports_handed": {"1": labels[1][0], "9": T1}}):
            with self.assertRaises(ask.NotHanded):
                ask.labelled(rec)

    def test_a_0_is_the_seeds_own_bytes_and_a_l_the_closed_prompt(self):
        (a0,) = ask.design("smoke")
        self.assertEqual(a0.messages(), mprompts.compile_messages(plan.LEVEL))
        self.assertEqual(a0.digest(), seed.row()["digest"])
        a_l = ask.design("at_once", l_records())[0]
        cases = ask.corpus()
        self.assertEqual(a_l.messages(), [
            {"role": "system", "content": mprompts.compile_system_prompt(plan.LEVEL)},
            {"role": "user", "content": cprompts.user_message(
                [(cases[i], q) for i, q in a_l.labelled])}])
        self.assertEqual(ask.digests(), {"compile_prompt": plan.COMPILE_PROMPT_SHA16,
                                         "header": plan.AT_ONCE_HEADER_SHA16,
                                         "compile_user": plan.COMPILE_USER_SHA16})
        self.assertIs(ask.validity, c_ask.validity)

    def test_the_reasks_are_the_asks_without_a_valid_answer(self):
        asks = ask.design("at_once", l_records())
        rows = [{"id": a.id, "valid": a.kind == "A_0"} for a in asks]
        again = ask.reasks(asks, rows, 1)
        self.assertEqual([a.id for a in again],
                         [f"at_once:A_l:{k}:re1" for k in (1, 2, 3)])
        self.assertEqual([a.messages() for a in again],
                         [a.messages() for a in asks if a.kind == "A_l"])
        self.assertEqual(ask.reasks(asks + again, rows + [{"id": a.id, "valid": True}
                                                           for a in again], 2), [])

    def test_the_request_through_the_sdk(self):
        client = DeepInfraReasons(FixedResponses(json.dumps(seed.row()["payload"])))
        (a0,) = ask.design("smoke")
        with fake_sdk(openai=client):
            ask.make_worker(lambda s: None).ask(a0.messages())
        (req,) = client.peticiones
        self.assertEqual(req["extra_body"]["provider"], plan.PROVIDER)
        self.assertEqual(req["extra_body"]["reasoning"], {"effort": "high"})
        self.assertEqual((req["temperature"], req["max_tokens"]),
                         (0, plan.AT_ONCE_MAX_TOKENS))
        self.assertEqual(req["messages"], a0.messages())

    def test_the_smoke_session_check(self):
        attempt = {"provider": "DeepInfra", "reasoning_tokens": 40, "finish_reason": "stop"}
        good = {"texts_sha16": ask.digests(), "settings": plan.at_once_settings(),
                "rows": [{"valid": True, "call_attempts": [dict(attempt)]}]}
        with TempOut() as d:
            path = d / "s.json"
            for name, rec, ok in (
                    ("clean", good, True),
                    ("no valid", {**good, "rows": [{"valid": False,
                                                    "call_attempts": [dict(attempt)]}]}, False),
                    ("elsewhere", {**good, "rows": [{"valid": True, "call_attempts": [
                        {**attempt, "provider": "Baidu"}]}]}, False),
                    ("quiet", {**good, "rows": [{"valid": True, "call_attempts": [
                        {**attempt, "reasoning_tokens": 0}]}]}, False),
                    ("texts", {**good, "texts_sha16": {}}, False),
                    ("budget", {**good, "settings": plan.settings()}, False)):
                path.write_text(json.dumps(rec))
                with self.subTest(name):
                    self.assertEqual(ask.smoke_check(path)[0], ok)

    def test_the_turn(self):
        with TempOut():
            self.assertFalse(ask.turn_check("smoke")[0])
            with mock.patch.object(run, "smoke_check", return_value=(True, "ok")):
                self.assertTrue(ask.turn_check("smoke")[0])
                self.assertFalse(ask.turn_check("at_once")[0])
                with mock.patch.object(ask, "smoke_check", return_value=(True, "ok")):
                    self.assertFalse(ask.turn_check("at_once")[0])
                    for a, r in plan.schedule():
                        plan.run_path(a, r).parent.mkdir(parents=True, exist_ok=True)
                        plan.run_path(a, r).write_text("{}")
                    self.assertTrue(ask.turn_check("at_once")[0])

    def test_the_session_header(self):
        h = ask.protocol_header("at_once", {"x": "y"})
        self.assertEqual((h["plan"], h["shape"], h["level"], h["workers"], h["max_reasks"]),
                         ("PLAN_HANDED.md", "at once", 2, 1, plan.MAX_REASKS))
        self.assertEqual((h["settings"], h["texts_sha16"], h["sources_sha256"]),
                         (plan.at_once_settings(), ask.digests(), {"x": "y"}))


class DeepInfraReasons(OpenRouterShapedClient):
    PROVIDER = "DeepInfra"


# ---------------------------------------------------------------------------
# 9. Stage C's terms
# ---------------------------------------------------------------------------

def run_row(arm, rep, *, complete=True, repair=0, harm=0, space=plan.KEPT_POINTS, drafts=()):
    return {"arm": arm, "rep": rep, "complete": complete, "repair": repair, "harm": harm,
            "space": space, "first_calls_at_gap_tickets": [
                {"names_a_queue": q is not None, "queue": q} for q in drafts]}


class TestTheBreadth(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.m = score.masks()

    def ext(self, *conds):
        return references.mask_of(list(conds))

    def test_the_classes(self):
        m, ext = self.m, self.ext
        biz8 = ext(("customer_tier", "eq", "business"), ("prior_tickets_30d", "gte", 8))
        biz9 = ext(("customer_tier", "eq", "business"), ("prior_tickets_30d", "gte", 9))
        api = ext(("product", "in", ["api", "integrations"]))
        api8 = api & biz8
        everything = references.everything()
        self.assertEqual(score.breadth(biz8, api, m), "whole at 8")
        self.assertEqual(score.breadth(everything, api, m), "whole at 8")
        self.assertEqual(score.breadth(biz9, api, m), "whole at 9")
        self.assertEqual(score.breadth(api8, api, m), "nested in the rule that decided")
        self.assertEqual(score.breadth(api, api, m), "nested in the rule that decided")
        self.assertEqual(score.breadth(api8, None, m), "other")
        self.assertEqual(score.breadth(ext(("product", "eq", "mobile")), api, m), "other")
        self.assertEqual(score.breadth(None, api, m), "no rule")

    def test_a_draft_the_dsl_refuses_an_empty_object_and_no_conditions_are_no_rule(self):
        for bad in ({}, None, [], "x", {"action": AM}, {"action": AM, "conditions": []},
                    {"action": AM, "conditions": ["x"]},
                    {"action": AM, "conditions": [{"attr": "prior_tickets_30d",
                                                   "op": "between", "value": [8, 9]}]},
                    {"action": AM, "conditions": [{"attr": "mood", "op": "eq",
                                                   "value": "sad"}]}):
            with self.subTest(bad=bad):
                self.assertIsNone(score.draft_mask(bad))
        self.assertEqual(score.draft_mask(payload(*BUSINESS_8)),
                         self.ext(("customer_tier", "eq", "business"),
                                  ("prior_tickets_30d", "gte", 8)))

    def test_first_calls_read_every_draft_at_a_gap_tickets_reported_error(self):
        eng = seed.engine(MI.space())
        gap = [w[0] for w in plan.DECLARED["seed"]["wrong"]]
        by = {w[0]: w[4] for w in plan.DECLARED["seed"]["wrong"]}
        refused = {"action": AM, "conditions": [{"attr": "prior_tickets_30d", "op": "between",
                                                 "value": [8, 9]}]}

        def esc(idx, pl, kind=plan.ERROR, failure=None):
            return {"idx": idx, "kind": kind, "verdict": "nacida", "rule_id": "R0099",
                    "calls": [{"payload": pl, "failure": failure}]}

        rec = {"records": [{"idx": i, "engine_rule": by[i]} for i in gap],
               "escalations": [esc(gap[0], payload(*BUSINESS_8)), esc(gap[1], {}),
                               esc(gap[2], refused), esc(gap[3], payload(*BUSINESS_8),
                                                         failure="parse"),
                               esc(gap[4], {"action": "NOT_A_QUEUE"}),
                               esc(gap[5], payload(*BUSINESS_8), kind=plan.IMPASSE),
                               esc(5, payload(*BUSINESS_8))]}
        got = score.first_calls(rec, eng, self.m)
        self.assertEqual([d["idx"] for d in got], gap[:5])
        self.assertEqual([(d["queue"], d["names_a_queue"], d["empty_object"], d["breadth"])
                          for d in got],
                         [(AM, True, False, "whole at 8"), (None, False, True, "no rule"),
                          (AM, True, False, "no rule"), (None, False, False, "no rule"),
                          (None, False, False, "no rule")])
        self.assertEqual([d["decided_by"] for d in got], [by[i] for i in gap[:5]])


class TestTheAtOnceReading(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.m = score.masks()

    def compile(self, *rules):
        return {"rules": [payload(*r) for r in rules]}

    def test_its_reading_of_muchisimos(self):
        biz = ("customer_tier", "eq", "business")
        for gte, reading in ((8, "8"), (9, "9"), (10, "10 or more")):
            with self.subTest(gte=gte):
                got = score.read_answer(self.compile((AM, biz, ("prior_tickets_30d", "gte",
                                                                 gte))), self.m)
                self.assertEqual(got["muchisimos"], reading)
        got = score.read_answer(self.compile((AM, biz, ("prior_tickets_30d", "gte", 8),
                                              ("product", "eq", "api"))), self.m)
        self.assertEqual(got["muchisimos"], "partial")

    def test_a_rule_the_dsl_refuses_is_left_out_without_a_raise(self):
        pl = self.compile((AM, ("customer_tier", "eq", "business"),
                           ("prior_tickets_30d", "gte", 8)))
        pl["rules"].append({"action": AM, "conditions": [
            {"attr": "prior_tickets_30d", "op": "between", "value": [8, 9]}]})
        pl["rules"].append("not a rule")
        got = score.read_answer(pl, self.m)
        self.assertEqual(got["rules"], 1)
        self.assertEqual(got["muchisimos"], "8")

    def test_the_session_first_valid_answer_and_its_tries(self):
        good = self.compile((AM, ("customer_tier", "eq", "business"),
                             ("prior_tickets_30d", "gte", 9)))
        rows = [{"kind": "A_l", "k": 1, "reask": 1, "position": 0, "valid": True,
                 "payload": good, "labelled": [[1, AM]]},
                {"kind": "A_l", "k": 1, "reask": 0, "position": 0, "valid": False,
                 "payload": {}, "labelled": [[1, AM]]},
                {"kind": "A_0", "k": 1, "reask": 0, "position": 1, "valid": False,
                 "payload": None, "labelled": []},
                {"kind": "A_0", "k": 1, "reask": 1, "position": 1, "valid": False,
                 "payload": None, "labelled": []}]
        got = score.at_once({"rows": rows}, self.m)
        self.assertEqual((got["A_l:1"]["tries"], got["A_l:1"]["valid"],
                          got["A_l:1"]["labelled"]), (2, True, 1))
        self.assertEqual(got["A_l:1"]["answer"]["muchisimos"], "9")
        self.assertEqual((got["A_0:1"]["tries"], got["A_0:1"]["valid"],
                          got["A_0:1"]["answer"]), (2, False, None))
        self.assertEqual(score.at_once(None, self.m), {})


class TestTheRows(unittest.TestCase):

    def test_the_lines_are_exact_on_every_side(self):
        for rid in ("HD-a", "HD-b", "HD-e"):
            line = plan.LINES[rid]
            self.assertTrue(score.holds(rid, line))
            self.assertFalse(score.holds(rid, line - F(1, 10 ** 9)))
        for rid in ("HD-c", "HD-f"):
            line = plan.LINES[rid]
            self.assertFalse(score.holds(rid, line))
            self.assertTrue(score.holds(rid, line - F(1, 10 ** 9)))
        self.assertTrue(score.holds("HD-d", 5))
        self.assertFalse(score.holds("HD-d", 4))

    def test_a_repair_row_its_median_and_its_thin(self):
        G = plan.GAP_POINTS
        for reps, value, verdict, thin in (
                ([G, G, G], F(1), score.HOLDS, False),
                ([G, G // 2, 0], F(1, 2), score.HOLDS, True),
                ([G, 0, 0], F(0), score.REFUTED, True),
                ([G // 2 - 1, 0, 0], F(0), score.REFUTED, False),
                ([G, 0], F(1, 2), score.HOLDS, True)):
            runs = [run_row("l", k + 1, repair=x) for k, x in enumerate(reps)]
            with self.subTest(reps=reps):
                row = score.repair_row("HD-a", "l", runs)
                self.assertEqual((row["verdict"], row["thin"]), (verdict, thin))
                self.assertEqual(F(row["value"]["fraction"]), value)
                self.assertEqual(row["value"]["value"], float(value))
        row = score.repair_row("HD-c", "c", [run_row("c", k, repair=x)
                                             for k, x in ((1, 0), (2, 0), (3, G))])
        self.assertEqual((row["verdict"], row["thin"]), (score.HOLDS, True))
        row = score.repair_row("HD-b", "d", [run_row("d", 1, repair=G),
                                             run_row("d", 2, complete=False, repair=G)])
        self.assertEqual(row["verdict"], score.NO_VALUE)
        self.assertIn("1 complete runs, under 2", row["why"])

    def test_the_harm_row_counts_runs_at_a_thousandth(self):
        def runs(harms):
            return {a: [run_row(a, r, harm=harms[i * 3 + r - 1]) for r in (1, 2, 3)]
                    for i, a in enumerate(plan.ARMS)}
        for harms, count, verdict, thin in (
                ([0] * 9, 9, score.HOLDS, False),
                ([134] * 5 + [135] * 4, 5, score.HOLDS, True),
                ([134] * 4 + [135] * 5, 4, score.REFUTED, True),
                ([0] * 6 + [9999] * 3, 6, score.HOLDS, False),
                ([0] * 3 + [9999] * 6, 3, score.REFUTED, False)):
            with self.subTest(harms=harms):
                row = score.harm_row(runs(harms))
                self.assertEqual((row["value"], row["verdict"], row["thin"]),
                                 (count, verdict, thin))
        seven = {**runs([0] * 9), "c": [run_row("c", r, complete=r == 1) for r in (1, 2, 3)]}
        self.assertEqual((score.harm_row(seven)["value"], score.harm_row(seven)["runs"]), (7, 7))
        six = {**seven, "c": [run_row("c", r, complete=False) for r in (1, 2, 3)]}
        row = score.harm_row(six)
        self.assertEqual(row["verdict"], score.NO_VALUE)
        self.assertIn("6 complete runs, under 7", row["why"])

    def test_the_patch_row_reads_the_same_runs_and_both_medians(self):
        S = plan.SPACE_POINTS

        def answers(*spaces):
            return {f"A_l:{k}": ({"valid": True, "answer": {"space": s}} if s is not None
                                 else {"valid": False, "answer": None})
                    for k, s in enumerate(spaces, 1)}

        l_runs = [run_row("l", k, space=s) for k, s in ((1, S), (2, S), (3, S - 960))]
        row = score.patch_row(l_runs, answers(S - 960, S - 960, S - 960))
        self.assertEqual((row["verdict"], row["thin"]), (score.HOLDS, False))
        self.assertEqual(F(row["value"]["fraction"]), F(960, S))
        row = score.patch_row([run_row("l", k, space=s) for k, s in
                               ((1, S - 1000), (2, S), (3, S))], answers(S - 960, S - 960, S))
        self.assertEqual((row["verdict"], row["thin"]), (score.HOLDS, True))
        row = score.patch_row(l_runs, answers(S, S, S - 960))     # 0, and B's S - 960 crosses
        self.assertEqual((row["verdict"], row["thin"]), (score.HOLDS, True))
        row = score.patch_row([run_row("l", k, space=S) for k in (1, 2, 3)],
                              answers(S, S, S - 960))
        self.assertEqual((row["verdict"], row["thin"]), (score.HOLDS, False))
        self.assertEqual(F(row["value"]["fraction"]), F(0))
        row = score.patch_row(l_runs, answers(S, None, None))
        self.assertEqual(row["verdict"], score.NO_VALUE)
        self.assertIn("1 complete l runs with a valid A_l, under 2", row["why"])
        incomplete = [run_row("l", 1, complete=False), *l_runs[1:]]
        self.assertEqual(score.patch_row(incomplete, answers(S, None, S))["verdict"],
                         score.NO_VALUE)

    def test_am_c_is_pooled_and_thin_by_leaving_a_run_out(self):
        row = score.am_row([run_row("c", 1, drafts=(AM, AM)), run_row("c", 2, drafts=(T2, T1)),
                            run_row("c", 3, drafts=(T2, None))])
        self.assertEqual((row["verdict"], row["thin"], row["pooled"], row["naming_no_queue"]),
                         (score.HOLDS, True, [2, 5], 1))
        self.assertEqual(F(row["value"]["fraction"]), F(2, 5))
        row = score.am_row([run_row("c", 1, drafts=(T2,)), run_row("c", 2, drafts=(T2,)),
                            run_row("c", 3, drafts=(T1, T2))])
        self.assertEqual((row["verdict"], row["thin"]), (score.HOLDS, False))
        row = score.am_row([run_row("c", 1, drafts=(AM, AM)), run_row("c", 2, drafts=(AM,)),
                            run_row("c", 3, drafts=(T2,))])
        self.assertEqual((row["verdict"], row["thin"]), (score.REFUTED, False))
        row = score.am_row([run_row("c", 1, drafts=(AM, None, None)),
                            run_row("c", 2, drafts=(T2,)),
                            run_row("c", 3, complete=False, drafts=(T2, T2))])
        self.assertEqual(row["verdict"], score.NO_VALUE)
        self.assertIn("2 first-call drafts naming a queue", row["why"])

    def test_the_rows_read_the_arms_section_0_says(self):
        G = plan.GAP_POINTS
        runs = {"c": [run_row("c", r, repair=0, drafts=(T2, T2)) for r in (1, 2, 3)],
                "d": [run_row("d", r, repair=G // 2) for r in (1, 2, 3)],
                "l": [run_row("l", r, repair=G, space=plan.SPACE_POINTS) for r in (1, 2, 3)]}
        answers = {f"A_l:{k}": {"valid": True, "answer": {"space": plan.KEPT_POINTS}}
                   for k in (1, 2, 3)}
        rows = score.rows(runs, answers)
        self.assertEqual({k: v["verdict"] for k, v in rows.items()},
                         {"HD-a": score.HOLDS, "HD-b": score.HOLDS, "HD-c": score.HOLDS,
                          "HD-d": score.HOLDS, "HD-e": score.HOLDS, "HD-f": score.HOLDS})
        self.assertEqual(F(rows["HD-b"]["value"]["fraction"]), F(1, 2))
        self.assertEqual(F(rows["HD-a"]["value"]["fraction"]), F(1))

    def test_a_row_of_no_value_reads_as_none_in_the_prose_test(self):
        row = score.repair_row("HD-a", "l", [])
        self.assertEqual(row["verdict"], "unadjudicable")
        self.assertEqual(prose.verdict(row), prose.NONE)
        self.assertEqual(prose.verdict(score.verdict("HD-a", F(1, 2), False, None)), prose.HOLDS)
        self.assertEqual(prose.verdict(score.verdict("HD-a", F(0), False, None)), prose.REFUTED)
        self.assertEqual(prose.verdict(score.verdict("HD-d", 4, True, None)), prose.REFUTED)

    def test_a_run_is_complete_at_the_last_case_or_the_cap(self):
        self.assertTrue(score.complete({"records": [{}] * plan.N}))
        self.assertTrue(score.complete({"records": [{}] * 10,
                                        "escalations": [{}] * plan.MAX_ESCALATIONS}))
        self.assertFalse(score.complete({"records": [{}] * (plan.N - 1),
                                         "escalations": [{}] * (plan.MAX_ESCALATIONS - 1)}))


if __name__ == "__main__":
    unittest.main()
