"""
PLAN_REAL_CAPABLE.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §3, §7, §8 and §10, §1's counts and §0's table, by value and as the plan
    prints them, so that moving one after a figure exists is visible in a diff.
  * The gate: a line left blank in any way is unsigned, and the four commands exit on an
    unsigned plan before they read, build or spend anything.
  * The day a file changed hands, at every edge of it, and the draw.
  * The questions: rebuilt from the kept answers, which are read and never written again.
  * Both requests, field by field; what is kept of an attempt; what is waited out, what is
    asked again and what stops the session. The same over Anthropic's own SDK where it is
    installed, with a transport that reaches nobody.
  * An ask of one call and of two, cut between them and taken up again, and the ceiling.
  * The order in which a paid command refuses, and that its console and its records quote
    nobody.
  * What is exact, worked out twice on random histories; the rows at their edges; and the stage
    from kept answers to its record, with an answer changed after the fact stopping it.

**No test here opens a history or an answer of the closed session's, which are not in the
repository; none asks a model anything, and none says whether the plan is signed.**
"""

from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import os
import random
import re
import tempfile
import threading
import unittest
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock

from authorship import run as erun
from authorship.protocol import ProposalFailed
from harness.call_record import FIELDS
from real_capable import ask, claude, gates, plain, plan, questions, sample, score
from real_model import believe, loop, material, texts
from real_model import gates as om_gates
from real_model import plan as OM
from real_model import run as om_run
from real_model import score as om_score
from reasoned_loop import protocol as rl_protocol
from tests import test_prose_tables as PT
from tests.test_real_drift import a_list, history, write

REPO = Path(__file__).resolve().parent.parent
TEXT = (REPO / plan.PLAN).read_text()
FLAT = re.sub(r"\s+", " ", TEXT)
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SIGNED = {"what": "signed", "passes": True, "found": 1, "unsigned": 0}
FILES = [f"{x}/{y}/{z}" for x in "ab" for y in "ab" for z in ("c.md", "d.go", "e.go")] + [
    "a/r.md", "b/r.md", "top.md"]
A_DAY = 86400
TWO = [{"role": "system", "content": "s"}, {"role": "user", "content": "u"}]
HAS_THE_SDK = importlib.util.find_spec("anthropic") is not None


def said(*patterns: str) -> str:
    return json.dumps({"patterns": list(patterns), "why": "x"})


def a_year(seed: int, n: int = 240, moves: int = 20) -> dict:
    """`n` changes of one file each, one a day, and a list somebody rewrites now and then. The
    year's last third falls after `plan.AFTER`."""
    rng = random.Random(seed)
    when = sorted(rng.sample(range(1, n), moves))
    h = history("* @r\n" + a_list(rng), {k: "* @r\n" + a_list(rng) for k in when},
                *(rng.choice(FILES) for _ in range(n)), case=f"made/up{seed}",
                tree=("CODEOWNERS", *FILES))
    last = datetime(2026, 9, 20, tzinfo=timezone.utc).timestamp()
    for i, commit in enumerate(h["commits"]):
        commit[1] = int(last) - (n - i) * A_DAY
    return h


class Paid:
    """A model that costs nothing, whoever asks. It names the file's folder, or says what
    `says` holds for the place of a call among those it gets."""

    def __init__(self, arm: str = plan.AGAIN, says=None, fail_at=(), outage_at=None, why="down",
                 **attempt):
        self.lock, self.n, self.says, self.why = threading.Lock(), 0, says or {}, why
        self.fail_at, self.outage_at, self.arm, self.asked = set(fail_at), outage_at, arm, []
        self.attempt = dict.fromkeys(FIELDS) | {
            "provider": plan.PLACES[arm], "model": plan.MODELS[arm], "finish_reason": "stop",
            "native_finish_reason": "stop", "prompt_tokens": 1000, "completion_tokens": 200,
            "reasoning_tokens": 150} | attempt

    def ask(self, messages):
        with self.lock:
            self.n += 1
            n = self.n
            self.asked.append(messages)
        if n == self.outage_at:
            raise erun.Outage("the network")
        if n in self.fail_at or self.fail_at == {0}:
            raise ProposalFailed(self.why, None, 3, [self.attempt | {"error": "APIError"}])
        path = messages[1]["content"].partition("\n")[0].partition(": ")[2]
        named = path[:path.rindex("/") + 1] if path.count("/") > 1 else path or "/a/"
        text = self.says.get(n, said(named))
        payload = {"said": text}
        if self.arm == plan.CAPABLE:
            payload["blocks"] = [{"type": "thinking", "thinking": "because of /a/", "signature": "x"},
                                 *([{"type": "text", "text": text}] if text else [])]
        return rl_protocol.Answer(None, payload, None, "stop", 1,
                                  [self.attempt | {"generation_id": f"gen-{n}"}], keys=[],
                                  reasoning="because of /a/", retries=[], served_by=None)


def both(**what) -> dict[str, Paid]:
    return {arm: what.get(arm) or Paid(arm) for arm in plan.ARMS}


class InAFolder(unittest.TestCase):

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = out = Path(tmp.name)
        for name, to in (("OUT", ""), ("SAMPLE_PATH", "sample.json"), ("SMOKE_PATH", "smoke.json"),
                         ("SESSION_PATH", "session.json"), ("SCORE_PATH", "score.json"),
                         ("KEPT", "mine"), ("ANSWERS", "mine/answers")):
            self.patch(mock.patch.object(plan, name, out / to))
        self.patch(mock.patch.object(plan, "SESSIONS", {
            "smoke": plan.SMOKE_PATH, "session": plan.SESSION_PATH}))
        for name, to in (("KEPT", "closed"), ("ANSWERS", "closed/answers")):
            self.patch(mock.patch.object(OM, name, out / to))
        for folder in OM.HISTORIES:
            (OM.KEPT / folder).mkdir(parents=True)
        self.addCleanup(score.held.cache_clear)
        score.held.cache_clear()

    def patch(self, patcher):
        self.addCleanup(patcher.stop)
        return patcher.start()

    def keep(self, h: dict) -> Path:
        path = OM.KEPT / OM.HISTORIES[0] / material.file_of(h["repo"])
        write(path, h)
        return path

    def quiet(self, f, *args, **kwargs):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            got = f(*args, **kwargs)
        return got, out.getvalue()


class AClosedSession(InAFolder):
    """Two lists made up here, asked as the closed session asked its own, and a sample of
    theirs under this plan's rule."""

    SEEDS = (0, 1)

    def setUp(self):
        super().setUp()
        self.histories = [a_year(s) for s in self.SEEDS]
        self.runs = {}
        for h in self.histories:
            self.keep(h)
            job = questions.job_of(h["repo"])
            got = om_run.one_run(job, Paid(says={5: "no", 9: said("*"), 12: said("/nowhere/")}))
            self.runs[h["repo"]] = json.loads(json.dumps(got))
        self.patch(mock.patch.object(questions, "session", return_value=self.runs))
        kinds = list(plan.COUNTS["by what was right"])
        self.patch(mock.patch.object(om_score, "committed", return_value=[
            {"case": case, "asked": [{"arrival": s["arrival"], "right_was": kinds[i % 5]}
                                     for i, s in enumerate(r["steps"])], "right": {}}
            for case, r in self.runs.items()]))
        self.days = sample.days(2)
        self.drawn = sample.drawn(sample.after(self.days))
        for name, value in (("SAMPLE_SHA", sample.sha(self.drawn)), ("SMOKE_LISTS", 2),
                            ("SMOKE_READABLE", 2), ("SMOKE_REASONED", 2)):
            self.patch(mock.patch.object(plan, name, value))
        self.wanted = questions.by_case([*self.drawn, *sample.smoke(self.days)])
        self.questions = {(case, j): m for case in self.runs for j, m in
                          questions.rebuilt(case, self.wanted[case]).firsts.items()}
        self.assertGreater(len(self.drawn), 10)


# ---------------------------------------------------------------------------
# The constants and the gate
# ---------------------------------------------------------------------------

class TestTheConstants(unittest.TestCase):

    def test_by_value(self):
        self.assertEqual(plan.LINES, {"CM-a": F(29, 50), "CM-b": F(1, 10), "CM-c": F(1, 10),
                                      "CM-d": F(1, 5), "CM-e": F(1, 10)})
        self.assertEqual(plan.MODELS, {"capable": "claude-sonnet-5-5",
                                       "again": "deepseek/deepseek-v4-flash"})
        self.assertEqual((plan.ARMS, plan.KEPT_ARM), (("capable", "again"), "kept"))
        self.assertEqual((plan.THINKING, plan.EFFORT, plan.MAX_TOKENS, plan.ANTHROPIC), (
            {"type": "adaptive", "display": "summarized"}, {"effort": "high"}, 32000,
            "https://api.anthropic.com"))
        self.assertEqual(plan.PROVIDER, {"order": ["deepinfra/fp8"], "allow_fallbacks": False})
        self.assertEqual((plan.AFTER, plan.OUT_SINCE, plan.A_LIST, plan.DRAW_SEED, plan.SMOKE_SEED,
                          plan.ORDER_SEED, plan.SMOKE_LISTS),
                         ("2026-06-30", "2026-09-28", 10, "draft/17/{}", "smoke/17", "order/17/{}", 12))
        self.assertEqual((plan.CALLS, plan.AT_A_TIME, plan.MAX_CONSECUTIVE_FAILURES, plan.CEILING,
                          plan.STOP_TO_ASK, plan.SMOKE_READABLE, plan.SMOKE_REASONED),
                         (2, 8, 5, 40, 25, 10, 10))
        self.assertEqual(tuple(plan.CALL_RETRY_WAIT), (10, 30))
        self.assertEqual(plan.PRICES["capable"], (2, 10))
        self.assertEqual((plan.TIMES, plan.PLAYINGS, plan.MIN_SIGNATURES), (4000, (0, 1, 2, 3, 4), 1))

    def test_the_plan_prints_the_rows(self):
        for name, line in (("CM-a", "≥ 29/50"), ("CM-b", "≥ 1/10"), ("CM-c", "≥ 1/10"),
                           ("CM-d", "≥ 1/5"), ("CM-e", "≤ 1/10")):
            row = next(x for x in TEXT.splitlines() if x.startswith(f"| **{name}** |"))
            self.assertIn(f"| **{line}** |", row)
            self.assertEqual(plan.LINES[name], F(line[2:]))
            self.assertEqual(score.ROWS[name][1], {"≥": ">=", "≤": "<="}[line[0]])

    def test_the_plan_prints_the_sample_and_its_counts(self):
        self.assertIn(f"| the 237 notices | `{plan.SAMPLE_SHA}` |", TEXT)
        counts = plan.COUNTS
        for words in ("1,009", "237", "1,101,140", "1,420,624", "`smoke/17`", "`order/17/session`",
                      f"`{ask.OVER}`", "Forty dollars", "21 of the 237"):
            self.assertIn(words, FLAT)
        names = ("none of these", "what the line that had decided holds", "a folder further up",
                 "the file's own folder", "the file alone")
        for name, row in zip(names, counts["by what was right"].values(), strict=True):
            self.assertIn(f"| {name} | " + " | ".join(map(str, row)) + " |", TEXT)
        self.assertEqual(sum(counts["sizes"]), counts["sample"][0])
        self.assertEqual(len(counts["sizes"]), counts["sample"][1])
        self.assertEqual(sum(r[0] for r in counts["by what was right"].values()), 237)
        self.assertEqual(counts["after"][0] + counts["left out"][0], counts["asked"][0])
        for who, at in (("kept", 1), ("line", 2), ("widest", 3), ("the line in force", 4)):
            self.assertEqual(sum(r[at] for r in counts["by what was right"].values()),
                             counts["exact"][who])

    def test_the_plan_prints_the_arithmetic(self):
        other = {"widest": "the widest folder", "own": "its own folder", "file": "the file alone"}
        for (right, free), (exact, met, *odds) in plan.ARITHMETIC.items():
            if free == plan.KEPT_ARM:
                row = f"| *the closed answers, `kept`* | {exact} | *refuted* | "
            else:
                row = f"| right {right * 10:.0f} in 10, else {other[free]} | {exact} | {met} of 5 | "
            self.assertIn(row + " | ".join(odds) + " |", TEXT)

    def test_the_lines_in_whole_notices(self):
        n, quiet = plan.COUNTS["sample"][0], plan.COUNTS["no free rule"]["notices"]
        least = lambda of, line, m: next(e for e in range(m + 1) if of(e) >= line * m)   # noqa: E731
        self.assertEqual(least(lambda e: e, plan.LINES["CM-a"], n), 138)
        self.assertEqual(least(lambda e: e - 105, plan.LINES["CM-c"], n), 129)
        self.assertEqual(least(lambda e: e - 80, plan.LINES["CM-b"], n), 104)
        self.assertEqual(least(lambda e: e, plan.LINES["CM-d"], quiet), 19)
        near = [e for e in range(n + 1) if abs(e - 80) <= plan.LINES["CM-e"] * n]
        self.assertEqual((near[0], near[-1]), (57, 103))
        self.assertIn("`CM-e` holds from 57 to 103", FLAT)


class TestTheGate(InAFolder):

    def test_a_line_left_blank_in_any_way_is_unsigned(self):
        line = next(x for x in TEXT.splitlines() if x.startswith("**Signed by Sergi:"))
        path = self.out / "PLAN.md"
        for text, passes in (
                (line, line.count("_") == 0), ("**Signed by Sergi: ____ (date: ____)**", False),
                ("**Signed by Sergi: Sergi (date: )**", False),
                ("**Signed by Sergi: (date: 2027-01-02)**", False), ("nothing", False),
                ("**Signed by Sergi: Sergi (date: 2027-01-02)**", True)):
            path.write_text(f"# A plan\n\n{text}\n")
            self.assertEqual(plan.gate_signature(path)["passes"], passes, text)
        self.assertEqual(TEXT.count("\n**Signed by Sergi:"), 1)

    def test_every_command_refuses_before_it_reads_builds_or_spends(self):
        self.patch(mock.patch.object(plan, "gate_signature", return_value=UNSIGNED))
        for name in ("run_all", "missing"):
            self.patch(mock.patch.object(gates, name, side_effect=AssertionError("it read")))
        self.patch(mock.patch.object(sample, "days", side_effect=AssertionError("it read")))
        for name in ("key_check", "client"):
            self.patch(mock.patch.object(claude, name, side_effect=AssertionError("it built")))
        for main, argv in ((sample.main, []), (ask.main, ["--smoke"]), (ask.main, ["--session"]),
                           (ask.main, ["--session", ask.OVER]), (score.main, [])):
            with self.assertRaisesRegex(SystemExit, "REFUSED.*unsigned"):
                main(argv)
        self.assertEqual([p for p in self.out.rglob("*") if p.is_file()], [])

    def test_no_module_knows_the_hidden_policy(self):
        for path in (REPO / "real_capable").glob("*.py"):
            self.assertNotIn("hidden_policy", path.read_text(), path.name)


# ---------------------------------------------------------------------------
# Stage A
# ---------------------------------------------------------------------------

class TestTheDayAFileChangedHands(unittest.TestCase):

    def of(self, first, moves, files, at):
        h = history(first, moves, *files)
        for i, commit in enumerate(h["commits"], 1):
            commit[1] = i * A_DAY                     # the first falls on 1970-01-02
        return sample.handed(h, [at])[at]

    def test_it_is_the_day_of_the_list_that_first_gave_it(self):
        files = ["p", "CODEOWNERS", "p", "CODEOWNERS", "p", "CODEOWNERS", "p"]
        # given at the second change, and two lists since have said the same
        self.assertEqual(self.of("* @a", {2: "* @b", 4: "/p @b", 6: "/p @b\n/q @c"}, files, 6),
                         "1970-01-03")
        # taken away and given back: the second time counts
        self.assertEqual(self.of("* @b", {2: "* @a", 4: "* @b"}, files[:5], 4), "1970-01-05")
        # the list in force at a change is the one before it
        self.assertEqual(self.of("* @a", {2: "* @b", 4: "* @c"}, files[:5], 3), "1970-01-03")

    def test_nobody_can_say_where_the_first_list_already_did(self):
        files = ["p", "CODEOWNERS", "p"]
        self.assertIsNone(self.of("* @a", {2: "* @a\n/q @b"}, files, 2))
        self.assertIsNone(self.of("* @a", {}, files, 0))

    def test_a_file_nobody_owns_changes_hands_too(self):
        self.assertEqual(self.of("* @a", {2: "/q @a"}, ["p", "CODEOWNERS", "p"], 2), "1970-01-03")

    def test_the_last_day_is_out_and_the_next_is_in(self):
        edge = int(datetime(2026, 7, 1, tzinfo=timezone.utc).timestamp())
        some = {("x", 1): sample.day(edge - 1), ("x", 2): sample.day(edge), ("x", 3): None}
        self.assertEqual(some["x", 1], plan.AFTER)
        self.assertEqual(sample.after(some), [("x", 2)])


class TestTheDraw(unittest.TestCase):

    def setUp(self):
        self.days = {(f"l{i}", j): ("2026-08-01" if j % 3 else None)
                     for i in range(14) for j in range(4 + 4 * i)}

    def test_ten_a_list_by_its_own_seed(self):
        after = sample.after(self.days)
        drawn = sample.drawn(after)
        sizes = {case: len(x) for case, x in questions.by_case(drawn).items()}
        self.assertEqual(max(sizes.values()), 10)
        self.assertEqual(sizes["l0"], 2)
        self.assertLessEqual(set(drawn), set(after))
        # a list's draw does not hang on the others, nor on the order they come in
        alone = [k for k in after if k[0] == "l9"]
        self.assertEqual(sample.drawn(alone[::-1]), [k for k in drawn if k[0] == "l9"])
        self.assertEqual(drawn, sorted(drawn))

    def test_the_smoke_run_takes_what_the_sample_leaves_out(self):
        got = sample.smoke(self.days)
        self.assertEqual((len(got), len({case for case, _ in got})), (12, 12))
        self.assertTrue(all(self.days[k] is None for k in got))
        self.assertEqual(got, sample.smoke(dict(reversed(self.days.items()))))

    def test_the_digest_is_of_pairs_in_order(self):
        self.assertEqual(sample.sha([("a/b", 1)]),
                         hashlib.sha256(b'[["a/b",1]]').hexdigest())


class TestStageA(AClosedSession):

    def test_what_it_writes(self):
        self.patch(mock.patch.object(plan, "gate_signature", return_value=SIGNED))
        code, out = self.quiet(sample.main, [])
        self.assertEqual(code, 0)
        self.assertNotIn("made/up", out)
        rec = json.loads(plan.SAMPLE_PATH.read_text())
        self.assertEqual([(x["case"], x["arrival"]) for x in rec["sample"]], self.drawn)
        self.assertEqual(len(rec["smoke"]), 2)
        for x in rec["sample"] + rec["smoke"]:
            self.assertEqual(x["question"], erun.digest(self.questions[x["case"], x["arrival"]]))
        self.assertTrue(all(x["handed"] > plan.AFTER for x in rec["sample"]))
        self.assertNotRegex(json.dumps(rec["sample"]), r"/[ab]/|c\.md|@")
        self.assertEqual(ask.stage_a_check()[0], True)

    def test_another_sample_is_not_written(self):
        self.patch(mock.patch.object(plan, "gate_signature", return_value=SIGNED))
        self.patch(mock.patch.object(plan, "SAMPLE_SHA", "other"))
        with self.assertRaisesRegex(SystemExit, "not §7's"):
            self.quiet(sample.main, [])
        self.assertFalse(plan.SAMPLE_PATH.exists())


# ---------------------------------------------------------------------------
# The questions
# ---------------------------------------------------------------------------

class TestTheQuestions(AClosedSession):

    def setUp(self):
        super().setUp()
        self.case = self.histories[0]["repo"]
        self.answers = questions.job_of(self.case).answers

    def test_they_come_back_and_the_kept_file_is_not_written(self):
        before = (self.answers.read_bytes(), self.answers.stat().st_mtime_ns)
        got = questions.rebuilt(self.case, self.wanted[self.case])
        self.assertEqual(got.problems, [])
        self.assertEqual(got.notices, len(self.runs[self.case]["steps"]))
        self.assertEqual(sorted(got.firsts), sorted(self.wanted[self.case]))
        digests = questions.digests()
        for j, messages in got.firsts.items():
            self.assertEqual([m["role"] for m in messages], ["system", "user"])
            self.assertEqual(erun.digest(messages), digests[self.case, j])
        self.assertEqual((self.answers.read_bytes(), self.answers.stat().st_mtime_ns), before)

    def test_another_answer_another_request_or_another_record_is_caught(self):
        head, *rows = self.answers.read_text().splitlines()
        first = json.loads(rows[0])
        first["payload"]["said"] = said("/b/")
        for lines in ([head, json.dumps(first), *rows[1:]],
                      [json.dumps(json.loads(head) | {"texts": "other"}), *rows]):
            self.answers.write_text("\n".join(lines) + "\n")
            try:
                self.assertTrue(questions.rebuilt(self.case, []).problems)
            except (erun.Desync, om_run.Unpaid):
                pass                                   # it left the path that was paid for
        self.answers.write_text("\n".join([head, *rows]) + "\n")
        self.assertEqual(questions.rebuilt(self.case, []).problems, [])
        self.runs[self.case]["right"] = "0"
        self.assertEqual(questions.rebuilt(self.case, []).problems,
                         [f"{self.case}: the replay is not the record at right"])


# ---------------------------------------------------------------------------
# Anthropic's client
# ---------------------------------------------------------------------------

class Block(NS):
    def to_dict(self, mode):
        assert mode == "json"
        return dict(vars(self))


def a_message(text: str | None, stop: str | None = "end_turn", thought: str = "hm") -> NS:
    return NS(id="msg_1", model="claude-sonnet-5-5", stop_reason=stop, content=[
        Block(type="thinking", thinking=thought, signature="x"),
        *([Block(type="text", text=text, parsed_output=None)] if text is not None else [])],
        usage=NS(input_tokens=9, output_tokens=5, output_tokens_details=NS(thinking_tokens=3)))


def an_error(status: int | None, type_: str | None = None, name: str = "APIStatusError") -> Exception:
    exc = type(name, (Exception,), {})("words that can change")
    exc.status_code, exc.type, exc.request_id = status, type_, "req_e"
    return exc


class TestTheClient(unittest.TestCase):
    """`capable`'s asker behind the loops' `Live`, over an SDK that calls nobody."""

    def ask(self, *replies):
        self.sent, self.waits, left = [], [], list(replies)

        @contextlib.contextmanager
        def stream(**kwargs):
            self.sent.append(kwargs)
            got = left.pop(0)
            if isinstance(got, Exception):
                raise got
            yield NS(get_final_message=lambda: got, request_id="req_1")
        live = rl_protocol.Live(claude.Asker(sleep=self.waits.append,
                                             sdk=NS(messages=NS(stream=stream))))
        return live.ask(TWO)

    def test_the_request_is_section_2_4s(self):
        got = self.ask(a_message(said("/a/")))
        self.assertEqual(self.sent, [{
            "model": "claude-sonnet-5-5", "max_tokens": 32000, "system": "s",
            "messages": [{"role": "user", "content": "u"}],
            "thinking": {"type": "adaptive", "display": "summarized"},
            "output_config": {"effort": "high"}}])
        self.assertEqual(claude.request(gates.A_QUESTION), gates.TO_ANTHROPIC)
        self.assertEqual(got.payload["said"], said("/a/"))
        self.assertEqual((got.reasoning, got.retries, self.waits), ("hm", [], []))

    def test_what_is_kept_of_an_attempt(self):
        (one,) = self.ask(a_message("x")).call_attempts
        self.assertEqual(one, {
            "generation_id": "msg_1", "provider": "Anthropic", "model": "claude-sonnet-5-5",
            "system_fingerprint": None, "finish_reason": "stop", "native_finish_reason": "end_turn",
            "prompt_tokens": 9, "completion_tokens": 5, "reasoning_tokens": 3, "error": None,
            "request_id": "req_1"})
        self.assertEqual(set(one), {*FIELDS, "request_id"})
        for stop, want in (("max_tokens", "length"), ("refusal", "content_filter"),
                           ("something new", None)):
            got = self.ask(a_message(None, stop)).call_attempts[0]
            self.assertEqual((got["finish_reason"], got["native_finish_reason"]), (want, stop))

    def test_its_own_turn_goes_back_as_it_came(self):
        got = self.ask(a_message("neither here nor there"))
        row = {"said": got.payload["said"], "blocks": got.payload["blocks"]}
        mine = [{"type": "thinking", "thinking": "hm", "signature": "x"},
                {"type": "text", "text": "neither here nor there"}]       # and not `parsed_output`
        self.assertEqual(ask.then(TWO, row), [*TWO, {"role": "assistant", "content": mine},
                                              {"role": "user", "content": texts.UNREAD}])
        for text in (None, "", "  \n"):                # a refusal, or an answer with no word in it
            got = self.ask(a_message(text, "refusal"))
            back = ask.then(TWO, {"said": got.payload["said"], "blocks": got.payload["blocks"]})
            self.assertEqual(back[2], {"role": "assistant", "content": loop.EMPTY})
        self.assertEqual(ask.then(TWO, {"said": "", "blocks": None})[2]["content"], loop.EMPTY)

    def test_a_failed_call_is_sent_again_as_it_was(self):
        got = self.ask(an_error(529, "overloaded_error"), OSError("no network"), a_message("x"))
        self.assertEqual((got.payload["said"], self.waits, got.retries), ("x", [10, 30], ["call"] * 2))
        self.assertEqual([a["error"] for a in got.call_attempts], ["APIStatusError", "OSError", None])
        self.assertEqual(got.call_attempts[0]["request_id"], "req_e")
        self.assertEqual(self.sent, [self.sent[0]] * 3)
        with self.assertRaises(ProposalFailed):
            self.ask(*[an_error(500, "api_error")] * 3)
        self.assertEqual(len(self.sent), 3)

    def test_a_stream_cut_before_its_end_is_no_answer(self):
        got = self.ask(a_message(said("/a/"), None), a_message(said("/b/")))
        self.assertEqual(got.payload["said"], said("/b/"))
        self.assertEqual([a["error"] for a in got.call_attempts], ["CutShort", None])
        self.assertEqual(got.call_attempts[0]["completion_tokens"], 5)        # it was paid for

    def test_a_refusal_for_the_rate_is_waited_out_and_then_an_outage(self):
        for limited in (an_error(429, "rate_limit_error", "RateLimitError"),
                        an_error(200, "rate_limit_error")):               # in the middle of a stream
            got = self.ask(*[limited] * 3, a_message("x"))
            self.assertEqual((got.payload["said"], len(self.sent)), ("x", 4))
            self.assertIn(60, self.waits)
            self.assertEqual(got.call_attempts[0]["error"], "RateLimitError")
        with self.assertRaises(erun.Outage):
            self.ask(*[limited] * 18)
        self.assertEqual(len(self.sent), 18)

    def test_a_request_it_will_not_take_stops_at_once(self):
        for status, type_ in ((400, "invalid_request_error"), (401, "authentication_error"),
                              (402, "billing_error"), (403, "permission_error"),
                              (404, "not_found_error"), (413, "request_too_large"),
                              (200, "billing_error"), (422, None)):
            with self.assertRaises(erun.Outage) as cm:
                self.ask(an_error(status, type_), a_message("x"))
            self.assertEqual((len(self.sent), self.waits), (1, []))
            self.assertNotIn("words that can change", str(cm.exception))
        for status in (408, 409, 429, 500, 529):
            self.assertFalse(claude.will_not_take(an_error(status)))

    def test_the_credential_is_tried_for_free(self):
        seen = []

        def page(model):
            seen.append(model)
            return NS(id=model)
        good = NS(models=NS(retrieve=page))
        with mock.patch.dict(os.environ):
            os.environ.pop("ANTHROPIC_CUSTOM_HEADERS", None)
            self.assertTrue(claude.key_check(lambda: good)[0])
            self.assertEqual(seen, ["claude-sonnet-5-5"])
            other = NS(models=NS(retrieve=lambda model: NS(id="another")))
            self.assertIn("another", claude.key_check(lambda: other)[1])

            def none():
                raise TypeError("no credential: sk-a-key")
            ok, why = claude.key_check(none)
            self.assertFalse(ok)
            self.assertNotIn("sk-", why)

            def no_sdk():
                raise ImportError("anthropic")
            self.assertIn("not installed", claude.key_check(no_sdk)[1])
            os.environ["ANTHROPIC_CUSTOM_HEADERS"] = "x: y"
            self.assertFalse(claude.key_check(lambda: good)[0])

    def test_an_answer_that_counts_no_reasoning_is_still_one(self):
        bare = a_message("x")
        del bare.usage.output_tokens_details
        got = self.ask(bare)
        self.assertEqual((got.payload["said"], got.call_attempts[0]["reasoning_tokens"]), ("x", None))

    def test_each_arm_has_its_own_client(self):
        openai = NS(OpenAI=lambda **kw: NS(chat=NS(completions=NS(create=None))))
        naps: list[float] = []
        with mock.patch.dict("sys.modules", {"openai": openai}), mock.patch.dict(
                os.environ, {"OPENROUTER_API_KEY": "a stand-in"}), mock.patch.object(
                    claude, "client", return_value=NS()):
            got = ask.make_worker(naps.append)
        self.assertEqual({arm: type(live.asker) for arm, live in got.items()},
                         {plan.CAPABLE: claude.Asker, plan.AGAIN: om_run.Asker})
        for live in got.values():
            live.asker.sleep(1)
        self.assertEqual(naps, [1, 1])
        self.assertEqual(got[plan.AGAIN].asker.request("any", gates.A_QUESTION, 0),
                         om_gates.THE_REQUEST | {"messages": gates.A_QUESTION})

    def test_nothing_loads_the_sdk_until_it_is_spent_with(self):
        source = (REPO / "real_capable/claude.py").read_text()
        self.assertEqual(re.findall(r"^(\s*)import anthropic$", source, re.M), ["    "])


@unittest.skipUnless(HAS_THE_SDK, "Anthropic's SDK is not installed here")
class TestOverTheSDK(unittest.TestCase):
    """The same client over Anthropic's own SDK, with a transport that reaches nobody."""

    def ask(self, *replies):
        import anthropic
        import httpx2
        self.seen, left, waits = [], list(replies), []

        def handle(request):
            self.seen.append((str(request.url), json.loads(request.content)))
            got = left.pop(0)
            if isinstance(got, tuple):
                return httpx2.Response(got[0], json={
                    "type": "error", "error": {"type": got[1], "message": "words"}})
            return httpx2.Response(200, text=got, headers={
                "content-type": "text/event-stream", "request-id": "req_1"})

        def build(**kw):
            return real(**kw, api_key="a stand-in",
                        http_client=httpx2.Client(transport=httpx2.MockTransport(handle)))
        real = anthropic.Anthropic
        with mock.patch.object(anthropic, "Anthropic", build), mock.patch.dict(
                os.environ, {"ANTHROPIC_BASE_URL": "http://elsewhere.invalid"}):
            live = rl_protocol.Live(claude.Asker(sleep=waits.append))
        return live.ask(TWO)

    @staticmethod
    def stream(text: str, last: bool = True) -> str:
        events = [
            {"type": "message_start", "message": {
                "id": "msg_1", "type": "message", "role": "assistant", "model": "claude-sonnet-5-5",
                "content": [], "stop_reason": None, "stop_sequence": None,
                "usage": {"input_tokens": 9, "output_tokens": 1}}},
            {"type": "content_block_start", "index": 0,
             "content_block": {"type": "thinking", "thinking": "", "signature": ""}},
            {"type": "content_block_delta", "index": 0,
             "delta": {"type": "thinking_delta", "thinking": "hm"}},
            {"type": "content_block_delta", "index": 0,
             "delta": {"type": "signature_delta", "signature": "x"}},
            {"type": "content_block_stop", "index": 0},
            {"type": "content_block_start", "index": 1, "content_block": {"type": "text", "text": ""}},
            {"type": "content_block_delta", "index": 1, "delta": {"type": "text_delta", "text": text}},
            {"type": "content_block_stop", "index": 1}]
        if last:
            events += [{"type": "message_delta", "delta": {"stop_reason": "end_turn",
                                                           "stop_sequence": None},
                        "usage": {"output_tokens": 5,
                                  "output_tokens_details": {"thinking_tokens": 3}}},
                       {"type": "message_stop"}]
        return "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events)

    def test_from_the_request_to_what_is_kept(self):
        got = self.ask(self.stream(said("/a/")))
        ((url, body),) = self.seen
        self.assertEqual(url, "https://api.anthropic.com/v1/messages")
        self.assertEqual(body, claude.request(TWO) | {"stream": True})
        self.assertEqual(got.payload, {"said": said("/a/"), "blocks": [
            {"type": "thinking", "thinking": "hm", "signature": "x"},
            {"type": "text", "text": said("/a/")}]})
        (one,) = got.call_attempts
        self.assertEqual((one["finish_reason"], one["prompt_tokens"], one["completion_tokens"],
                          one["reasoning_tokens"], one["request_id"]), ("stop", 9, 5, 3, "req_1"))

    def test_its_errors_are_read_as_they_are(self):
        got = self.ask((429, "rate_limit_error"), (529, "overloaded_error"), self.stream("x"))
        self.assertEqual([a["error"] for a in got.call_attempts][::2], ["RateLimitError", None])
        got = self.ask(self.stream("half", last=False), self.stream("x"))
        self.assertEqual([a["error"] for a in got.call_attempts], ["CutShort", None])
        for status, type_ in ((402, "billing_error"), (401, "authentication_error")):
            with self.assertRaises(erun.Outage):
                self.ask((status, type_))
            self.assertEqual(len(self.seen), 1)


# ---------------------------------------------------------------------------
# An ask, and a session
# ---------------------------------------------------------------------------

class TestAnAsk(InAFolder):

    def setUp(self):
        super().setUp()
        self.asks = ask.design("session", {("made/up0", j): [
            {"role": "system", "content": "s"},
            {"role": "user", "content": f"File that changed: /a/b/{j}.md\n"}] for j in range(6)})
        self.a = next(a for a in self.asks if a.arm == plan.CAPABLE)
        self.store = self.open()

    def open(self, keys=(("made/up0", 1),)) -> ask.Store:
        return ask.Store(ask.answers_path("session"), ask.header("session", keys))

    def one(self, worker, a=None, store=None, before=F(0)):
        return ask.ask_one(worker, 0, a or self.a, store or self.store, before)

    def test_every_notice_under_both_arms_in_a_seeded_order(self):
        ids = [a.id for a in self.asks]
        self.assertEqual(len(set(ids)), 12)
        self.assertEqual({a.arm for a in self.asks}, set(plan.ARMS))
        self.assertNotEqual(ids, sorted(ids))
        again = {(a.case, a.arrival): a.messages() for a in self.asks}
        self.assertEqual([a.id for a in ask.design("session", dict(reversed(again.items())))], ids)
        self.assertNotEqual([a.id for a in ask.design("smoke", again)], ids)

    def test_an_answer_that_can_be_read_is_one_call(self):
        for text in (said("/a/"), said("/a/", "*"), said("/nowhere/")):
            a = self.asks.pop()
            worker = both(**{a.arm: Paid(a.arm, says={1: text})})
            got = self.one(worker, a)
            self.assertEqual((len(got["calls"]), got["failure"]), (1, None))
            self.assertEqual(worker[a.arm].asked, [a.messages()])

    def test_one_that_cannot_is_asked_once_more_and_no_more(self):
        for a in (self.a, next(x for x in self.asks if x.arm == plan.AGAIN)):
            for text, back in (("no", "no"), (said(), said()), ("", loop.EMPTY)):
                (ask.answers_path("session")).unlink(missing_ok=True)
                model = Paid(a.arm, says={1: text, 2: "no again"})
                got = self.one(both(**{a.arm: model}), a, self.open())
                self.assertEqual([c["call"] for c in got["calls"]], [0, 1])
                second = model.asked[1]
                self.assertEqual(second[:2], a.messages())
                self.assertEqual(second[3], {"role": "user", "content": texts.UNREAD})
                mine = second[2]["content"]
                if a.arm == plan.CAPABLE and text:
                    self.assertEqual([b["type"] for b in mine], ["thinking", "text"])
                else:
                    self.assertEqual(mine, back)
                self.assertTrue(ask.over(got["calls"]))

    def test_cut_between_its_calls_it_goes_on_from_the_second(self):
        cut = Paid(plan.CAPABLE, says={1: "no"}, outage_at=2)
        with self.assertRaises(erun.Outage):
            self.one(both(capable=cut))
        store = self.open()
        self.assertEqual((store.resumed, len(store.calls)), (True, 1))
        on = Paid(plan.CAPABLE)
        got = self.one(both(capable=on), store=store)
        self.assertEqual((on.n, [c["said"] for c in got["calls"]][0]), (1, "no"))
        self.assertEqual(on.asked[0], cut.asked[1])
        # and whole, it is asked nothing
        self.assertEqual(self.one(both(capable=Paid(outage_at=1)), store=self.open())["calls"],
                         got["calls"])

    def test_a_call_that_failed_is_not_kept(self):
        got = self.one(both(capable=Paid(plan.CAPABLE, fail_at={0})))
        self.assertEqual((got["failure"], got["calls"]), ("ProposalFailed", []))
        self.assertEqual(len(self.open().calls), 0)

    def test_no_credit_is_an_outage_for_both(self):
        a = next(x for x in self.asks if x.arm == plan.AGAIN)
        broke = Paid(fail_at={0}, why=f"APIStatusError: {OM.NO_CREDIT} - words")
        with self.assertRaisesRegex(erun.Outage, "lack of credit"):
            self.one(both(again=broke), a)
        self.assertEqual(self.store.calls, {})

    def test_an_answer_kept_under_another_question_or_request_is_refused(self):
        self.one(both())
        store = self.open()
        other = ask.Ask(self.a.case, self.a.arrival, self.a.arm, (("system", "s"), ("user", "v")))
        with self.assertRaises(erun.Desync):
            self.one(both(), other, store)
        with self.assertRaises(SystemExit):
            self.open(keys=[("made/up0", 2)])

    def test_the_ceiling_stops_an_ask_before_it_starts(self):
        dear = Paid(plan.CAPABLE, prompt_tokens=10 ** 6, completion_tokens=10 ** 6)
        self.one(both(capable=dear))
        self.assertEqual(self.store.dollars(), 12)
        b = next(x for x in self.asks if x.id != self.a.id)
        with self.assertRaises(ask.Ceiling):
            self.one(both(), b, before=F(28))
        self.assertIsNone(self.one(both(), b, before=F(2799, 100))["failure"])
        self.one(both(), before=F(40))                     # one already paid for is not stopped

    def test_what_is_spent_is_priced_by_arm(self):
        tries = [{"prompt_tokens": 1000, "completion_tokens": 200}, {"prompt_tokens": None}]
        self.assertEqual(ask.priced([(plan.CAPABLE, tries)]), F(4000, 10 ** 6))
        self.assertEqual(ask.priced([(plan.AGAIN, tries)]),
                         (1000 * OM.PRICE_READ + 200 * OM.PRICE_WRITTEN) / 10 ** 6)

    def test_a_session_several_at_a_time(self):
        workers = [both() for _ in range(plan.AT_A_TIME)]
        rows, out = self.quiet(ask.run_session, self.asks, self.store, F(0),
                               lambda sleep: workers.pop())
        self.assertEqual([r["id"] for r in rows], [a.id for a in self.asks])
        self.assertEqual(len(out.splitlines()), 12)
        self.assertNotRegex(out, r"made/up|/a/|b/|patterns")
        # again, and nobody is asked
        rows_again, out = self.quiet(ask.run_session, self.asks, self.open(), F(0),
                                     lambda sleep: self.fail("a client was built"))
        self.assertEqual([r["calls"] for r in rows_again], [r["calls"] for r in rows])

    def test_five_failures_in_a_row_are_an_outage(self):
        with self.assertRaises(erun.Outage):
            self.quiet(ask.run_session, self.asks, self.store, F(0),
                       lambda sleep: {arm: Paid(arm, fail_at={0}) for arm in plan.ARMS})


# ---------------------------------------------------------------------------
# The paid command
# ---------------------------------------------------------------------------

class TestThePaidCommand(AClosedSession):

    def setUp(self):
        super().setUp()
        self.suites: list[bool] = []
        self.ok = True
        self.patch(mock.patch.object(plan, "gate_signature", return_value=SIGNED))
        self.patch(mock.patch.object(gates, "report"))
        self.patch(mock.patch.object(gates, "run_all", side_effect=self.checks))
        self.keys = [self.patch(mock.patch.object(where, "key_check", return_value=(True, "a key")))
                     for where in (ask, claude)]
        self.models = both()
        self.patch(mock.patch.object(ask, "make_worker", side_effect=lambda sleep: self.models))

    def checks(self, suite: bool = True) -> gates.Checks:
        self.suites.append(suite)
        g = {"passes": self.ok, "what": "w", "problems": [], "arithmetic": {}}
        return gates.Checks(g, g, g, SIGNED, self.questions, 0.)

    def run_it(self, *argv: str) -> tuple[int, str]:
        return self.quiet(ask.main, list(argv))

    def refused(self, *argv: str) -> str:
        with self.assertRaises(SystemExit) as cm:
            self.run_it(*argv)
        return str(cm.exception.code)

    def asked(self) -> int:
        return sum(m.n for m in self.models.values())

    def test_from_stage_a_to_the_session(self):
        self.quiet(sample.main, [])
        code, out = self.run_it("--smoke")
        self.assertEqual(code, 0, out)
        self.assertIn("smoke check: PASS", out)
        self.assertNotRegex(out, r"made/up|/a/|/b/|patterns|because")
        rec = json.loads(plan.SMOKE_PATH.read_text())
        self.assertEqual(len(rec["asks"]), 4)
        self.assertEqual(rec["requests"], plan.requests())
        code, out = self.run_it("--session")
        self.assertEqual(code, 0, out)
        self.assertNotRegex(out, r"made/up|/a/|/b/|patterns|because")
        rec = json.loads(plan.SESSION_PATH.read_text())
        self.assertEqual(len(rec["asks"]), 2 * len(self.drawn))
        self.assertNotRegex(json.dumps(rec["asks"]), r"/[ab]/|patterns|because|signature")
        self.assertEqual(self.suites, [True, True])                  # the suite goes with each
        self.assertIn("session.json", self.refused("--session"))     # not written over
        self.assertEqual(ask.next_step(), "python3 -m real_capable.score")
        self.assertTrue(ask.answers_path("session").exists())        # the scoring reads them

    def test_what_comes_before_a_key_is_asked_for(self):
        for key in self.keys:
            key.side_effect = AssertionError("asked for a key")
        self.assertIn("real_capable.sample first", self.refused("--smoke"))
        self.quiet(sample.main, [])
        self.assertIn("no smoke record", self.refused("--session"))
        plan.SMOKE_PATH.write_text("{}")
        self.assertIn("smoke.json", self.refused("--smoke"))
        self.assertIn("not asked under this request", self.refused("--session"))
        rec = json.loads(plan.SAMPLE_PATH.read_text())
        plan.SAMPLE_PATH.write_text(json.dumps(rec | {"sample": rec["sample"][1:]}))
        plan.SMOKE_PATH.unlink()
        self.assertIn("does not hold §7's sample", self.refused("--smoke"))
        self.assertEqual((self.suites, self.asked()), ([], 0))

    def test_the_keys_come_before_the_checks_and_the_checks_before_a_client(self):
        self.quiet(sample.main, [])
        for key in self.keys:
            key.return_value = (False, "a key that will not do")
            self.assertIn("a key that will not do", self.refused("--smoke"))
            key.return_value = (True, "a key")
        self.assertEqual(self.suites, [])
        self.ok = False
        self.assertIn("a blocking check failed", self.refused("--smoke"))
        self.ok = True
        key = next(iter(self.questions))
        self.questions = {k: [*m[:1], {"role": "user", "content": "other"}] if k == key else m
                          for k, m in self.questions.items()}
        self.assertIn("a question is not the one", self.refused("--smoke"))
        self.assertEqual((len(self.suites), self.asked()), (2, 0))

    def test_above_25_dollars_it_needs_a_word(self):
        self.quiet(sample.main, [])
        self.models = both(capable=Paid(plan.CAPABLE, completion_tokens=12000))
        self.run_it("--smoke")
        price = ask.projected(json.loads(plan.SMOKE_PATH.read_text()))
        # 237 asks of 1,000 tokens read and 12,000 written, and 237 of again's
        self.assertEqual(price, 237 * (ask.priced([(plan.CAPABLE, [
            {"prompt_tokens": 1000, "completion_tokens": 12000}]), (plan.AGAIN, [
                {"prompt_tokens": 1000, "completion_tokens": 200}])])))
        self.assertGreater(price, 25)
        before = self.asked()
        self.assertIn("needs Sergi's word", self.refused("--session"))
        self.assertEqual(self.asked(), before)
        self.assertEqual(self.run_it("--session", ask.OVER)[0], 0)

    def test_a_stopped_command_leaves_no_record_and_names_nobody(self):
        self.quiet(sample.main, [])
        for models, why in ((both(again=Paid(outage_at=1)), "Outage"),
                            (both(capable=Paid(plan.CAPABLE, fail_at={1})), "1 of 4 asks have no")):
            self.models = models
            ask.answers_path("smoke").unlink(missing_ok=True)
            said_ = self.refused("--smoke")
            self.assertIn(why, said_)
            self.assertIn("the same command resumes there", said_)
            self.assertNotRegex(said_, r"made/up|/a/")
            self.assertFalse(plan.SMOKE_PATH.exists())
        self.models = both()
        self.assertEqual(self.run_it("--smoke")[0], 0)
        self.assertTrue(json.loads(plan.SMOKE_PATH.read_text())["resumed"])

    def test_what_fails_the_smoke_run(self):
        self.quiet(sample.main, [])
        self.run_it("--smoke")
        good = json.loads(plan.SMOKE_PATH.read_text())

        def after(change) -> tuple[bool, str]:
            rec = json.loads(json.dumps(good))
            change(rec)
            plan.SMOKE_PATH.write_text(json.dumps(rec))
            return ask.smoke_check()

        def first(arm, **what):
            return lambda r: next(a for a in r["asks"] if a["arm"] == arm)["calls"][0][
                "call_attempts"][0].update(what)

        def silent(arm):
            def change(r):
                next(a for a in r["asks"] if a["arm"] == arm)["calls"][0]["reasoned"] = 0
                first(arm, reasoning_tokens=0)(r)
            return change
        for arm in plan.ARMS:
            for change, why in (
                    (first(arm, provider="Other"), "another model or place"),
                    (first(arm, model="other/model"), "another model or place"),
                    (first(arm, finish_reason="length"), "did not end by itself"),
                    (first(arm, finish_reason="content_filter"), "did not end by itself"),
                    (silent(arm), f"{arm} reasoned at 1 of its 2"),
                    (lambda r, arm=arm: r["asks"].remove(
                        next(a for a in r["asks"] if a["arm"] == arm)), "does not hold")):
                ok, said_ = after(change)
                self.assertFalse(ok, why)
                self.assertIn(why, said_)
        self.assertIn("this request", after(lambda r: r.update(texts="other"))[1])
        self.assertIn("of other notices", after(lambda r: r.update(notices="other"))[1])

        def unread(r):
            r["asks"][0]["calls"][-1]["read"] = False
        self.assertIn("1 of", after(unread)[1])
        with mock.patch.object(plan, "SMOKE_READABLE", 1), mock.patch.object(
                plan, "SMOKE_REASONED", 1):
            self.assertTrue(after(unread)[0])
            # capable decides when to reason, and again does not
            self.assertTrue(after(silent(plan.CAPABLE))[0])
            self.assertFalse(after(silent(plan.AGAIN))[0])
            # an attempt that raised gave no answer
            self.assertTrue(after(lambda r: r["asks"][0]["calls"][0]["call_attempts"].insert(
                0, dict.fromkeys(FIELDS) | {"error": "RateLimitError"}))[0])

    def test_the_dry_run_writes_nothing(self):
        before = sorted(self.out.rglob("*"))
        code, out = self.quiet(ask.main, ["--dry-run"])
        self.assertEqual((code, sorted(self.out.rglob("*")), self.asked()), (0, before, 0))
        self.assertIn("no call made", out)
        self.assertIn("real_capable.sample", out)
        self.ok = False
        self.assertEqual(self.quiet(ask.main, ["--dry-run"])[0], 1)


# ---------------------------------------------------------------------------
# The second version
# ---------------------------------------------------------------------------

class TestWhatIsExact(InAFolder):

    def test_both_versions_on_random_histories(self):
        """Random answers at every notice, the pattern of the line in force among them."""
        seen = {True: 0, False: 0}
        for seed in range(12):
            h = a_year(seed, n=150, moves=12)
            self.keep(h)
            held, rng = score.held(h["repo"]), random.Random(seed)

            def who(arm, step):
                n, path = step.n, arm.field.paths[step.n.k]
                near = ["/" + path, "/" + path.rpartition("/")[0] + "/", "*", "*.md", "/a/", "/b/",
                        "d.go", "/nowhere/", *next(loop.the_line(arm, step), ())] + (
                            [held.force.pattern(n.j)] * 3)
                answers = {"kept": [x for x in rng.sample(near, rng.randint(0, 3)) if x],
                           "again": None}
                row = score.at_a_notice(held, arm, step, self.nothing, answers)
                second = plain.Read(score.as_text(held, arm, n))
                self.assertEqual(score.parted(row, second, answers), [], (h["repo"], n.j))
                seen[row["answers"]["kept"]["exact"]] += 1
                self.assertEqual(row["answers"]["again"] | {"few": 0}, {
                    "files": 0, "exact": False, "many": 0, "few": 0, "worth": 0, "read": False,
                    "passes": None})
                yield answers["kept"] or near[:1]
            self.nothing = Counter()
            loop.play(held.field, held.channel, who)
        self.assertGreater(min(seen.values()), 40)

    def test_a_fault_in_either_is_named(self):
        h = a_year(3, n=150, moves=12)
        self.keep(h)
        held, parts = score.held(h["repo"]), []

        def who(arm, step):
            n = step.n
            answers = {"kept": ["/" + arm.field.paths[n.k]]}
            row = score.at_a_notice(held, arm, step, Counter(), answers)
            row["answers"]["kept"]["exact"] ^= True
            parts.append(score.parted(row, plain.Read(score.as_text(held, arm, n)), answers))
            return iter(())
        loop.play(held.field, held.channel, who)
        self.assertEqual({tuple(x) for x in parts}, {("kept",)})

    def test_it_shares_no_code_with_the_first(self):
        source = (REPO / "real_capable/plain.py").read_text()
        self.assertEqual(re.findall(r"^(?:from|import) .*$", source, re.M), [
            "from __future__ import annotations", "from collections import namedtuple",
            "from real_drift.plain import governs, hits, lines"])


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def a_row(case: str = "x", arrival: int = 0, right: str = "", **more) -> score.Row:
    """A notice where those named in `right` are exact."""
    who = right.split()
    one = lambda name: {"exact": name in who, "files": 1, "many": 0,         # noqa: E731
                        "few": int(name not in who), "worth": 0}
    return {"case": case, "arrival": arrival, "nobody": False, "files": 1, "can": False,
            "answers": {a: one(a) | {"read": True, "passes": True} for a in (
                plan.CAPABLE, plan.AGAIN, plan.KEPT_ARM)},
            "free": {name: one(name) for name in (*score.FREE, score.PAIR)}, "speaks": False,
            score.FORCE: score.FORCE in right, "same": [], "right_was": "the file alone",
            "handed": "2026-08-01", **more}


def some_of(n: int, lists: int = 5, **how_many: int) -> list[score.Row]:
    return [a_row(f"l{i % lists}", i, " ".join(w for w, m in how_many.items() if i < m))
            for i in range(n)]


class TestTheRows(unittest.TestCase):

    def test_a_statistic_on_its_line_holds(self):
        for name, at, under in (
                ("CM-a", {"capable": 29}, {"capable": 28}),
                ("CM-b", {"capable": 15, "again": 10}, {"capable": 14, "again": 10}),
                ("CM-c", {"capable": 15, "pair": 10}, {"capable": 14, "pair": 10}),
                ("CM-d", {"capable": 10}, {"capable": 9}),
                ("CM-e", {"again": 15, "kept": 10}, {"again": 16, "kept": 10}),
                ("CM-e", {"again": 10, "kept": 15}, {"again": 10, "kept": 16})):
            self.assertTrue(score.adjudicated(name, some_of(50, **at))["holds"], name)
            self.assertFalse(score.adjudicated(name, some_of(50, **under))["holds"], name)

    def test_cm_d_reads_where_nothing_free_is_exact(self):
        some = [a_row("l", i, "capable" + (" file" if i < 8 else "")) for i in range(10)]
        got = score.adjudicated("CM-d", some)
        self.assertEqual((got["value"]["exact"], got["value"]["of"]), ("1", 2))
        none = score.adjudicated("CM-d", some[:8])
        self.assertTrue(none["unadjudicable"])
        self.assertEqual(PT.verdict(none), PT.verdict({"verdict": "unadjudicable",
                                                       "unadjudicable": True}))

    def test_thin_when_one_list_turns_it(self):
        # ten lists of ten: 58 in all, and every list but one at 5
        def of(tops):
            return [a_row(f"l{i}", j, "capable" if j < top else "")
                    for i, top in enumerate(tops) for j in range(10)]
        got = score.adjudicated("CM-a", of([6] * 8 + [5] * 2))
        self.assertEqual((got["holds"], got["thin"]), (True, True))
        self.assertFalse(score.adjudicated("CM-a", of([7] * 10))["thin"])
        got = score.adjudicated("CM-a", of([6] * 8 + [5, 4]))
        self.assertEqual((got["holds"], got["thin"]), (False, True))
        self.assertFalse(score.adjudicated("CM-a", of([5] * 10))["thin"])

    def test_the_verdicts_as_the_prose_test_reads_them(self):
        got = json.loads(json.dumps(score.verdicts(some_of(50, capable=40, again=10, kept=10))))
        for name, want in (("CM-a", True), ("CM-b", True), ("CM-c", True), ("CM-d", True),
                           ("CM-e", True)):
            self.assertEqual(PT.verdict(got[name])[0], PT.verdict({"holds": want, "thin": False})[0])
            self.assertIsInstance(got[name]["value"]["decimal"], float)

    def test_the_readings_of_a_few(self):
        some = some_of(20, capable=10, again=5, kept=8, pair=4, line=2)
        both_ = score.beside(some, "capable", "again")
        self.assertEqual((both_["both exact"], both_["only capable"], both_["only again"],
                          both_["neither"]), (5, 5, 0, 10))
        self.assertEqual(score.errs(some, "capable"), {
            "not exact": 10, "few": 10, "many": 0, "both": 0, "unread": 0})
        some[3]["speaks"] = some[15]["speaks"] = True
        self.assertEqual(score.chooser(some), {
            "notices where none speaks": 18, "exact": {"n": 1 + 9, "of": 20, "share": .5},
            "there, the pair": 3, "there, capable": 9})
        by = score.one_weight_a_list([a_row("x", i, "capable") for i in range(9)] + [a_row("y")])
        self.assertEqual((by["CM-a"]["exact"], by["CM-e"]["exact"]), ("1/2", "0"))
        uneven = [a_row("x", 0, "kept"), a_row("x", 1, ""), a_row("y", 0, "again")]
        self.assertEqual(score.one_weight_a_list(uneven)["CM-e"]["exact"], "1/4")


# ---------------------------------------------------------------------------
# The checks
# ---------------------------------------------------------------------------

class TestTheChecks(AClosedSession):

    def test_without_the_closed_material_they_say_so_and_fail(self):
        questions.job_of(self.histories[0]["repo"]).answers.unlink()
        got = gates.run_all(suite=False)
        self.assertFalse(got.blocking_pass)
        self.assertIn("kept answers are not on this machine", got.g1["problems"][0])
        self.assertIn("FAIL", self.quiet(gates.report, got)[1])

    def test_a_truth_on_the_way_to_a_model_is_caught(self):
        self.assertEqual(gates.named_truths("a = b.force"), ["line 1: force"])
        self.assertEqual(gates.named_truths("from x import version"), [])
        self.assertEqual(gates.imports_the_truth("from . import score, plan"), ["score"])
        self.assertEqual(gates.imports_the_truth("from real_model.believe import says"), ["believe"])
        for name in gates.PATH:
            source = (REPO / "real_capable" / name).read_text()
            self.assertEqual(gates.named_truths(source), [], name)
            self.assertEqual(gates.imports_the_truth(source),
                             ["believe"] if name == "questions.py" else [], name)

    def test_the_questions_and_the_requests(self):
        good = gates.gate_questions(self.questions, 0)
        self.assertEqual(good["problems"], [])
        key = next(iter(self.questions))
        other = self.questions | {key: TWO}
        self.assertIn("1 questions are not", gates.gate_questions(other, 0)["problems"][0])
        self.assertIn("3 handles", gates.gate_questions(self.questions, 3)["problems"][0])
        with mock.patch.object(plan, "EFFORT", {"effort": "low"}):
            self.assertIn("capable's request", gates.gate_questions(self.questions, 0)["problems"][0])
        with mock.patch.object(plan, "PROVIDER", {"order": ["other"]}):
            self.assertIn("again's request", gates.gate_questions(self.questions, 0)["problems"][0])

    def test_a_handle_said_outside_a_path_is_caught(self):
        case = self.histories[0]["repo"]
        self.assertEqual(gates.rebuilt(case, self.wanted[case])[1], 0)
        with mock.patch.object(texts, "message", lambda arm, n: "File that changed: /x\n@r owns it"):
            with contextlib.suppress(erun.Desync):
                self.assertGreater(gates.rebuilt(case, self.wanted[case])[1], 0)

    def test_the_whole_of_them_on_what_was_made_up(self):
        """Everything but what only the real material can say: its counts, the closed reading
        and §0's table, which is played here for one program."""
        few = {(.8, "own"): None, (0., "kept"): None}
        lists = {x["case"]: x | {"right": dict.fromkeys(
            (OM.UNTOUCHED, *OM.FREE, OM.REFERENCE), "0")} for x in om_score.committed()}
        with mock.patch.object(plan, "ARITHMETIC", few), \
                mock.patch.object(gates, "PROGRAMS", [(.8, "own")]), \
                mock.patch.object(plan, "TIMES", 50), mock.patch.object(gates, "WORKERS", 2), \
                mock.patch.object(gates, "closed_lists", return_value=lists), \
                mock.patch.object(gates, "believed", return_value={}):
            got = gates.run_all(suite=False)
        self.assertTrue(got.g2["passes"], got.g2["problems"])
        self.assertEqual(got.questions, self.questions)
        self.assertFalse([p for p in got.g1["problems"] if not p.startswith("§1, ")])
        self.assertEqual(len(got.g3["problems"]), len(self.drawn) + 2)    # and no part, no replay
        played = got.g3["arithmetic"]["0.8 own"]
        self.assertEqual(played[1], 5)                     # against a line that is never right
        self.assertIsNone(got.g3["arithmetic"]["0.0 kept"][1])

    def test_a_program_is_right_as_often_as_it_says(self):
        held, got = score.held(self.histories[1]["repo"]), {}
        for right in (0., 1.):
            some = []

            def who(arm, step, play=gates.program(held.force, right, "file", random.Random(1))):
                for patterns in play(arm, step):
                    some.append((patterns, held.force.pattern(step.n.j),
                                 "/" + arm.field.paths[step.n.k]))
                    yield patterns
            loop.play(held.field, held.channel, who)
            got[right] = some
        self.assertTrue(all(p == [force] for p, force, _ in got[1.]))
        self.assertTrue(all(p == [file] for p, _, file in got[0.]))


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

class TestTheStage(AClosedSession):

    def setUp(self):
        super().setUp()
        self.patch(mock.patch.object(plan, "gate_signature", return_value=SIGNED))
        self.quiet(sample.main, [])
        asked = {k: self.questions[k] for k in self.drawn}
        asks, head = ask.design("session", asked), ask.header("session", asked)
        store = ask.Store(ask.answers_path("session"), head)
        models = both(capable=Paid(plan.CAPABLE, says={2: "no", 3: "no", 4: "no", 5: said("*")}))
        with mock.patch.object(plan, "AT_A_TIME", 1):
            rows, _ = self.quiet(ask.run_session, asks, store, F(0), lambda sleep: models)
        self.session = json.loads(json.dumps(head | {"asks": ask.recorded(asks, rows)}))
        plan.SESSION_PATH.write_text(json.dumps(self.session))

    def stage(self) -> tuple[int | str, str]:
        g = {"passes": True, "what": "w", "problems": [], "arithmetic": {}}
        given, out = gates.Checks(g, g, g, SIGNED, self.questions, 0.), io.StringIO()
        with mock.patch.object(gates, "report"), mock.patch.object(gates, "WORKERS", 2), \
                mock.patch.object(gates, "run_all", return_value=given), \
                contextlib.redirect_stdout(out):
            try:
                return score.main([]), out.getvalue()
            except SystemExit as exc:
                return str(exc.code), out.getvalue()

    def test_from_the_session_to_its_record(self):
        code, out = self.stage()
        self.assertEqual(code, 0, out)
        rec = json.loads(plan.SCORE_PATH.read_text())
        self.assertEqual(set(rec["rows"]), {*plan.LINES, "CM-f"})
        self.assertEqual(rec["rows"]["CM-f"]["adjudicates"], False)
        self.assertEqual([(r["case"], r["arrival"]) for r in rec["notices"]], self.drawn)
        self.assertEqual(rec["worked_out_twice"], {"notices": len(self.drawn), "part": []})
        # whoever has the record counts the rows again
        again = json.loads(json.dumps(score.verdicts(rec["notices"])))
        self.assertEqual({k: rec["rows"][k] for k in plan.LINES}, again)
        self.assertEqual(json.loads(json.dumps(score.readings(rec["notices"], self.session))),
                         rec["readings"])
        self.assertNotRegex(json.dumps({k: v for k, v in rec.items() if k != "_env"}),
                            r"/[ab]/|c\.md|@[a-z]|because|patterns\"")
        # the second model never moved: it says what the closed session's stand-in said, but at
        # the three places where that one had been told to say something else
        calls = rec["readings"]["calls"]
        self.assertEqual(calls["capable"]["asked again"], 2)
        self.assertEqual(calls["capable"]["never read"], 1)
        self.assertEqual(sum(calls["again"]["by hour"].values()) > 0, True)

    def test_what_an_answer_is_worth_and_an_answer_nobody_could_read(self):
        self.stage()
        rows = json.loads(plan.SCORE_PATH.read_text())["notices"]
        unread = [r["answers"]["capable"] for r in rows if not r["answers"]["capable"]["read"]]
        self.assertEqual([(a["files"], a["exact"], a["worth"]) for a in unread], [(0, False, 0)])
        for r in rows:
            for a in r["answers"].values():
                self.assertEqual(a["exact"], a["read"] and not a["many"] and not a["few"])
            for name in score.FREE:
                self.assertEqual(r["free"][name]["exact"],
                                 bool(r["free"][name]["files"]) and not r["free"][name]["many"]
                                 and not r["free"][name]["few"])

    def test_an_answer_changed_after_the_fact_stops_it(self):
        path = ask.answers_path("session")
        head, *rows = path.read_text().splitlines()
        row = json.loads(rows[4])
        row["said"] = said("/nowhere/")
        path.write_text("\n".join([head, *rows[:4], json.dumps(row), *rows[5:]]) + "\n")
        code, _ = self.stage()
        self.assertIn("a kept answer is not the record's", code)
        self.assertIn("No row was read", code)
        path.write_text("\n".join([head, *rows[1:]]) + "\n")
        self.assertIn("No row was read", self.stage()[0])
        self.assertFalse(plan.SCORE_PATH.exists())

    def test_a_notice_without_both_arms_or_of_another_sample_stops_it(self):
        whole = self.session["asks"]
        for asks, why in ((whole[1:], "both arms at every notice"),
                          ([whole[0] | {"arrival": -1}, *whole[1:]], "not Stage A's")):
            plan.SESSION_PATH.write_text(json.dumps(self.session | {"asks": asks}))
            self.assertIn(why, self.stage()[0])
        plan.SESSION_PATH.unlink()
        self.assertIn("the session has no record", self.stage()[0])

    def test_a_run_that_does_not_come_back_stops_it(self):
        self.runs[self.histories[0]["repo"]]["right"] = "0"
        self.assertIn("the replay is not the record at right", self.stage()[0])
        self.assertFalse(plan.SCORE_PATH.exists())


if __name__ == "__main__":
    unittest.main()
