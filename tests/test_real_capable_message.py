"""
`real_capable/message.py` — whether the message holds the answer, a POST-RUN reading of the
notices `PLAN_REAL_MODEL.md` and `PLAN_REAL_CAPABLE.md` paid for.

WHAT IS PINNED HERE, AND WHY.
  * What a message names: the file, its folders, the lines it shows and no other, and the file's
    ending as the patterns themselves would match it, a folder of such a name included.
  * That what the reader is told of what happened is what the arm counts: the notices, the
    silences since the first, and the silent decisions an answer would turn.
  * That an answer is right where the closed readings say so, and what two answers that hold the
    same changes are.
  * The reader: that it learns what the right answers share, gives the same weights twice, takes
    the narrowest of those level, and is not told what happened when it must not be.
  * The ten clauses at their edges, and that a share over nothing fails.
  * The gates, that it says it is POST-RUN, refuses unsigned before it reads, writes nothing in a
    dry run, and that its record gives its clauses back with no history at hand.

**No test here opens a history or an answer of the drafter's, and none pins a figure.** They live
in `results_real_capable/message.json` and in the FINDINGS.
"""

from __future__ import annotations

import json
import random
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_capable import message as M
from real_capable import plan, questions, score
from real_drift import material as RM
from real_drift import plan as RD
from real_drift.play import Field, folders
from real_model import believe, loop, material, run
from real_model import plan as OM
from tests.test_real_capable import SIGNED, AClosedSession, a_year
from tests.test_real_drift import history
from tests.test_real_model import a_notice, an_arm
from tests.test_real_model_believe import step_of

REPO = Path(__file__).resolve().parent.parent
NAMED = {"named": True, "near": True, "pattern": True}


def a_row(model: bool = False, reader: bool = False, *, case: str = "x", shapes: bool = False,
          worth: int = 0, two: tuple[bool, bool] | None = None, **more) -> M.Row:
    """A notice, by who is right at it. `worth` is the reader's over the model's."""
    free = more.pop("free", ())
    exact = {who: who in free for who in M.WHO} | {
        M.MODEL: model, M.READER: reader, M.SHAPES: shapes}
    what = {"named": False, "near": False, "pattern": False, "first": True, "same": False,
            "inside": False} | more
    return M.Row(case, 0, 3, **what, right_was="its own folder", exact=exact,
                 worth=dict.fromkeys(M.WORTH, 0) | {M.READER: worth}, two=two)


def holds(*some: M.Row) -> dict[str, bool]:
    return {c["clause"]: c["holds"] for c in M.clauses(some)}


class TestWhatAMessageNames(unittest.TestCase):

    def named(self, arm: loop.Taken, path: str = "a/b/c.md") -> dict[str, set[int]]:
        page = M.Page(arm, a_notice(arm, 0, path, "@new"))
        page.text()
        out: dict[str, set[int]] = {}
        for p in M.named(page, M.Endings(arm.field)):
            out.setdefault(p.kind, set()).add(p.holds)
        return out

    def test_the_file_its_folders_the_lines_and_its_ending(self):
        arm = an_arm("* @r\n/a/ @s\n/b/ @s\n*.md @t\n", "a/b/c.md")
        field, got = arm.field, self.named(arm)
        self.assertEqual(got["file"], {field.holds("/a/b/c.md")})
        self.assertEqual(got["folder"], {field.holds(x) for x in ("/a/b/", "/a/", "*")})
        self.assertEqual(got["line"], {field.holds(x) for x in ("/a/", "*.md")})  # `*` is idle
        self.assertEqual(got["ending"], {field.holds(x) for x in (
            "/a/b/*.md", "/a/b/**/*.md", "/a/*.md", "/a/**/*.md", "/*.md", "*.md")
            if field.holds(x) >> field.bit["a/b/c.md"] & 1})

    def test_a_line_that_is_not_shown_is_not_named(self):
        arm = an_arm("* @t\n/a/ @s\n/a/b/ @t\n", "a/b/c.md")
        whole = self.named(arm)["line"]
        self.assertEqual(len(whole), 3)
        with mock.patch.object(OM, "SHOWN_LINES", 0):
            page = M.Page(arm, a_notice(arm, 0, "a/b/c.md", "@new"))
            text = page.text()
            few = {p.holds for p in M.named(page, M.Endings(arm.field)) if p.kind == "line"}
        self.assertEqual(few, {arm.field.holds("/a/b/")})              # the one that decided
        self.assertIn("by the line /a/b/", text)

    def test_an_ending_is_what_the_pattern_matches(self):
        tree = ("a/x.md/one.go", "a/x.md/two.md", "a/b/.md", "a/b/n.md", "c.md/d/e.txt", "r.md",
                "a/b/c/deep.md", "a/bc/n.md", "plain")
        field = Field(RM.Year(history("* @r", {}, "r.md", tree=tree)))
        endings = M.Endings(field)
        for folder in ("", "a", "a/b", "a/b/c", "a/bc"):
            at = f"/{folder}/" if folder else "/"
            self.assertEqual(endings.directly(folder, ".md"), field.holds(at + "*.md"), folder)
            self.assertEqual(endings.under(folder, ".md"),
                             field.holds(at + "**/*.md" if folder else "*.md"), folder)
        self.assertEqual([M.ending_of(x) for x in ("a/b.tar.gz", "a/.env", "a/b", "a.d/b")],
                         [".gz", None, None, None])


class TestWhatHappened(unittest.TestCase):

    def test_what_the_reader_is_told_is_what_the_arm_counts(self):
        year = RM.Year(a_year(3))
        field, channel = Field(year), material.Channel(year)
        checked, rng = [0, 0, 0], random.Random(1)

        def who(arm, step):
            n, past = step.n, M.remembered(arm, step.n)
            for x in folders(field.paths[n.k]):
                takes = field.beneath(x) & ~n.above
                what, happened, notices = M.told(arm, n, [M.Pattern(takes, "folder", 0)], 0, takes,
                                                 believe.answers(arm, step), True, past)
                seen, turned = arm.seen(takes, n.owner, n.j), arm.turned(takes, n.owner)
                got = dict(zip(M.SIGNS, what, strict=True))
                self.assertEqual(notices, seen.named)
                self.assertEqual(got["silences since the first notice"], M.logged(seen.since) / 3)
                self.assertEqual(got["silences it would turn"], M.logged(turned) / 5)
                self.assertEqual(happened.bit_count(), sum(
                    takes >> q[1] & 1 for q in arm.past if q[0] > n.j - OM.WINDOW))
                for i, v in enumerate((seen.named > 1, seen.since, turned)):
                    checked[i] += bool(v)
            yield [rng.choice(["/a/", "/b/", "/" + field.paths[n.k]])]
        with mock.patch.object(OM, "WINDOW", 60), mock.patch.object(RD, "WINDOW", 60):
            loop.play(field, channel, who)
        self.assertTrue(all(checked), checked)                         # each was met

    def test_the_right_answer_and_the_ones_beside_it(self):
        arm = an_arm("* @r\n/a/ @s\n", *["a/b/d.go"] * 9)
        for j in range(3):
            arm.silence(j, arm.field.bit["a/b/d.go"])
        step = step_of(arm, a_notice(arm, 3, "a/b/c.md", "@new"))
        page, field = M.Page(arm, step.n), arm.field
        page.text()
        want = field.beneath("a") & step.free
        before = (want, believe.answers(arm, step), *believe.says(arm, step),
                  {field.bit["a/b/d.go"]: 2, field.bit["a/a/c.md"]: -1})
        answers, rest = M.seen(arm, step, page, M.Endings(field), "/a/", before)
        self.assertEqual([a.files for a in answers], sorted(a.files for a in answers))
        right, = (a for a in answers if a.right)
        self.assertEqual((right.files, right.worth, right.notices), (want.bit_count(), 1, 1))
        self.assertEqual(rest, {"files": want.bit_count(), "near": F(1), "pattern": True,
                                "first": True})
        own = next(a for a in answers if a.signs[M.SIGNS.index("its own folder")])
        alone = answers[0]
        self.assertEqual(own.happened, right.happened)                 # nothing tells them apart
        self.assertNotEqual(alone.happened, right.happened)
        self.assertEqual(alone.signs[M.SIGNS.index("the file alone")], 1)
        # and where a part of it is somebody else's, nothing named is right
        less = want & ~field.beneath("a/a")
        answers, rest = M.seen(arm, step, page, M.Endings(field), "/a/",
                               (less | field.bit["a/r.md"], *before[1:]))
        self.assertFalse(any(a.right for a in answers))
        self.assertTrue(rest["pattern"] and F(1, 2) < rest["near"] < 1)


class TestTheReader(unittest.TestCase):

    def some(self, n: int = 60, sign: int = 4, seed: int = 0) -> list[tuple[str, M.Seen]]:
        """Notices of three answers, where the right one is always the one with that sign."""
        rng, out = random.Random(seed), []
        for i in range(n):
            right = rng.randrange(3)
            answers = tuple(M.Answer(k + 1, k == right, tuple(
                float(k == right) if s == sign else round(rng.random(), 2)
                for s in range(len(M.SIGNS))), 0, 0, 0) for k in range(3))
            out.append((f"list {i % 2}", M.Seen(i, answers, 1, F(1), True, True, {}, {})))
        return out

    def test_it_learns_what_the_right_ones_share(self):
        weights = M.fitted(self.some())
        self.assertEqual(max(range(len(M.SIGNS)), key=lambda k: weights[k]), 4)
        self.assertTrue(all(M.says(weights, s).right for _, s in self.some(40, seed=9)))
        self.assertEqual(weights, M.fitted(self.some()))

    def test_the_record_has_no_two_columns_of_a_name(self):
        self.assertEqual(len(set(M.COLUMNS)), len(M.COLUMNS))

    def test_without_what_happened_it_is_not_told(self):
        last = len(M.SIGNS) - 1
        self.assertEqual(M.SIGNS[:len(M.SHAPE)] + M.HAPPENED, M.SIGNS)
        shapes = M.fitted(self.some(sign=last), len(M.SHAPE))
        self.assertEqual(len(shapes), len(M.SHAPE))
        whole = M.fitted(self.some(sign=last))
        held = self.some(60, last, seed=5)
        self.assertEqual(sum(M.says(whole, s).right for _, s in held), 60)
        self.assertLess(sum(M.says(shapes, s).right for _, s in held), 45)

    def test_the_narrowest_of_those_level_and_a_notice_with_no_right_answer(self):
        _, s = self.some(1)[0]
        self.assertEqual(M.says((0.0,) * len(M.SIGNS), s).files, 1)
        wrong = s._replace(answers=tuple(a._replace(right=False) for a in s.answers))
        self.assertEqual(M.fitted([*self.some(), ("list 0", wrong)]), M.fitted(self.some()))
        self.assertEqual(M.fitted([("x", wrong)]), (0.0,) * len(M.SIGNS))


class TestTheClauses(unittest.TestCase):

    def test_over_nothing_none_holds(self):
        self.assertEqual(set(holds().values()), {False})
        self.assertEqual(len(holds()), 10)

    def test_s1_and_s2(self):
        there, near, far = a_row(**NAMED), a_row(near=True), a_row()
        self.assertTrue(holds(*[there] * 7, *[far] * 3)["S1"])
        self.assertFalse(holds(*[there] * 69, *[far] * 31)["S1"])
        self.assertTrue(holds(there, near, far)["S2"])
        self.assertFalse(holds(*[there] * 9, near, far, far)["S2"])

    def test_s3_and_s4(self):
        there, same = a_row(**NAMED), a_row(**NAMED, same=True)
        self.assertTrue(holds(there, there, same)["S3"])
        self.assertFalse(holds(there, there, there, same)["S3"])
        missed, there = a_row(two=(False, False)), a_row(**NAMED, two=(False, False))
        beside = [a_row(**NAMED, two=(True, False)), a_row(**NAMED)] * 5      # neither counts
        self.assertTrue(holds(missed, there, *beside)["S4"])
        self.assertFalse(holds(missed, missed, there, *beside)["S4"])

    def test_s5_and_s6(self):
        none, reader, model = a_row(), a_row(reader=True), a_row(model=True)
        free = a_row(free=(believe.WIDEST,))
        self.assertTrue(holds(*[none] * 17, reader, reader, free)["S5"])
        self.assertFalse(holds(*[none] * 18, reader, reader, free)["S5"])
        self.assertTrue(holds(*[none] * 16, *[reader] * 3, free)["S5"])
        self.assertTrue(holds(*[none] * 15, *[reader] * 4, model)["S6"])
        self.assertFalse(holds(*[none] * 16, *[reader] * 4, model)["S6"])

    def test_s7_four_fifths(self):
        both, one = a_row(reader=True, shapes=True), a_row(reader=True)
        self.assertTrue(holds(*[both] * 4, one)["S7"])
        self.assertFalse(holds(*[both] * 79, *[one] * 21)["S7"])

    def test_s8_and_s9_by_the_notices_there_are(self):
        first, late = {"first": True}, {"first": False}
        some = [a_row(True, **first), a_row(**first), a_row(True, **late), a_row(**late)]
        self.assertTrue(holds(*some, a_row(**late), a_row(**late))["S8"])
        self.assertFalse(holds(*some, a_row(**late))["S8"])
        self.assertTrue(holds(a_row(True, **first))["S8"] is False)    # nothing came later
        twice = [a_row(reader=True, **late)] * 2
        self.assertTrue(holds(*twice, a_row(True, **late))["S9"])
        self.assertFalse(holds(*twice, a_row(True, True, **late), a_row(True, **late))["S9"])
        self.assertFalse(holds(*twice, a_row(True, **first))["S9"] is False)

    def test_s10_twice_as_often_as_less(self):
        more, less = a_row(worth=1), a_row(worth=-50)
        self.assertTrue(holds(more, more, less)["S10"])
        self.assertFalse(holds(more, less)["S10"])
        self.assertFalse(holds(a_row())["S10"])

    def test_the_lists_a_clause_turns_on(self):
        some = [a_row(**NAMED, case="much")] * 8 + [a_row(case="little")] * 2
        turns = M.turning(some)
        self.assertEqual((turns["S1"], turns["S2"]), (["much"], []))


class TestTheReading(AClosedSession):
    """From kept answers to the record, on lists made up here."""

    SEEDS = (0, 1, 2)

    def setUp(self):
        super().setUp()
        lists = [believe.kept(self.closed(case)) for case in self.runs]
        self.record = self.out / "message.json"
        (self.out / "believe.json").write_text(json.dumps(
            {"development": {"by_list": lists[:2]}, "by_list": lists[2:]}))
        rows = []
        for case, arrivals in questions.by_case(self.drawn).items():
            rows += score.of_a_list((case, {j: {plan.CAPABLE: ["/a/"], plan.AGAIN: ["/b/"]}
                                            for j in arrivals}, False)).rows
        plan.SCORE_PATH.write_text(json.dumps({"notices": rows}))
        for m in (mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(M, "RECORD", self.record), mock.patch.object(M, "WORKERS", 2),
                  mock.patch.object(believe, "RECORD", self.out / "believe.json"),
                  mock.patch.dict("os.environ", {"REAL_MODEL_KEPT": str(OM.KEPT)})):
            self.patch(m)

    def closed(self, case: str) -> believe.List:
        h = score.held(case)
        watched = believe.Watched(h.force, h.channel, believe.given(
            run.kept_rows(questions.job_of(case).answers)))
        got = loop.play(h.field, h.channel, watched)
        return believe.List(case, 1, watched.asked(got.steps), {})

    def test_whole(self):
        for how in ("--dry-run", "--development"):
            (code, _) = self.quiet(M.main, [how])
            self.assertEqual(code, 0)
            self.assertFalse(self.record.exists())
        code, out = self.quiet(M.main, [])
        self.assertEqual(code, 0, out)
        raw = self.record.read_text()
        self.assertNotRegex(raw, r"/[ab]/|c\.md|@[a-z]|because")       # no path, owner or word
        got = json.loads(raw)
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual([len(w) for w in got["weights"].values()], [len(M.SIGNS), len(M.SHAPE)])
        last = list(self.runs)[2]
        self.assertEqual({r[0] for r in got["notices"]}, {last})
        self.assertEqual(len(got["notices"]), len(self.runs[last]["steps"]))
        for part in (got, got["development"]):
            some = list(map(M.back, part["notices"]))
            self.assertEqual([M.kept_as(r) for r in some], part["notices"])
            self.assertEqual(json.loads(json.dumps(M.plain(M.clauses(some)))), part["expectation"])
            self.assertEqual(json.loads(json.dumps(M.plain(M.tables(some)))), part["readings"])
            self.assertEqual(M.turning(some), part["turns_without"])
            for r in some:
                self.assertFalse(r.exact[M.READER] and not r.named)
                self.assertTrue(r.near or not r.named)
        self.assertTrue(any(M.back(r).two for r in got["notices"]))

    def test_an_answer_changed_after_the_fact_is_a_gate_that_fails(self):
        path = questions.job_of(list(self.runs)[0]).answers
        lines = path.read_text().splitlines()
        row = json.loads(lines[1])
        row["payload"] = {"said": json.dumps({"patterns": ["/nowhere/"], "why": "x"})}
        path.write_text("\n".join([lines[0], json.dumps(row), *lines[2:]]) + "\n")
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            self.quiet(M.main, [])
        self.assertFalse(self.record.exists())

    def test_another_question_or_another_sample_is_a_gate_that_fails(self):
        call = self.runs[list(self.runs)[1]]["calls"][0]
        with mock.patch.dict(call, {"asked": "another"}):
            _, out = self.quiet(self.refused)
            self.assertIn("gate 1: FAIL", out)
        got = json.loads(plan.SCORE_PATH.read_text())
        got["notices"][0]["files"] += 1
        plan.SCORE_PATH.write_text(json.dumps(got))
        _, out = self.quiet(self.refused)
        self.assertIn("gate 1: PASS", out)
        self.assertIn("gate 4: FAIL", out)

    def refused(self):
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            M.main(["--dry-run"])

    def test_without_the_answers_or_the_signature_it_refuses(self):
        with mock.patch.object(OM, "ANSWERS", self.out / "none"):
            with self.assertRaisesRegex(SystemExit, "kept answers are not in"):
                M.main([])
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(M.om_score, "committed", side_effect=AssertionError):
            with self.assertRaisesRegex(SystemExit, "unsigned"):
                M.main([])


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", M.__doc__)
        self.assertEqual(str(M.RECORD), "results_real_capable/message.json")

    @unittest.skipUnless((REPO / M.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got = json.loads((REPO / M.RECORD).read_text())
        closed = json.loads((REPO / believe.RECORD).read_text())
        for part, theirs in ((got, closed), (got["development"], closed["development"])):
            some = list(map(M.back, part["notices"]))
            self.assertEqual([(r.case, r.arrival) for r in some],
                             [(x["case"], a[0]) for x in theirs["by_list"] for a in x["asked"]])
            self.assertEqual(json.loads(json.dumps(M.plain(M.clauses(some)))), part["expectation"])
            self.assertEqual(json.loads(json.dumps(M.plain(M.tables(some)))), part["readings"])


if __name__ == "__main__":
    unittest.main()
