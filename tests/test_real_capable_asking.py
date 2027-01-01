"""
`real_capable/asking.py` — what a question more to the reviewer is worth, a POST-RUN reading of
the lists of `PLAN_REAL_MODEL.md`'s session.

WHAT IS PINNED HERE, AND WHY.
  * The answers there are: `message.named`'s with every line that holds the file, each written as
    a pattern that gives those very files.
  * The files that part them: every file some answer moves falls in one cell, by which answers
    move it, and a cell they all move is not asked about.
  * The questions: the file chosen is the one that parts the weight most evenly, a reviewer whose
    answers all point to one answer leads there, nothing is asked once one is sure, and the
    first three of six are the three.
  * The reviewer: says whose a file is on the day, by the list in force, and nothing else. The
    program is handed a yes or a no and no list.
  * What an arm may hear: half of the errors, or all of them from the second quarter on.
  * The ten clauses at their edges, and that a share over nothing fails.
  * The gates, that it says it is POST-RUN, refuses unsigned before it reads, writes nothing in a
    dry run, and that its record gives its clauses back with no history at hand.

**No test here opens a history or an answer of the drafter's, and none pins a figure.** They live
in `results_real_capable/asking.json` and in the FINDINGS.
"""

from __future__ import annotations

import inspect
import json
import random
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_capable import asking as A
from real_capable import message, plan, questions, score
from real_drift import material as RM
from real_drift.play import Field, each
from real_model import believe, gates as om_gates, loop, material, run
from real_model import plan as OM
from real_model import score as om_score
from tests.test_real_capable import SIGNED, AClosedSession, a_year
from tests.test_real_model import a_notice, an_arm

REPO = Path(__file__).resolve().parent.parent


class TestTheAnswers(unittest.TestCase):

    def every_step(self, seed: int = 3):
        """Each notice of a made-up year, as an arm that answers at random meets it."""
        year = RM.Year(a_year(seed))
        field, channel, rng, some = Field(year), material.Channel(year), random.Random(1), []

        def who(arm, step):
            some.append(None)
            yield from self.look(arm, step)
            yield [rng.choice(["/a/", "/b/", "*.md", "/" + field.paths[step.n.k]])]
        self.endings = message.Endings(field)
        loop.play(field, channel, who)
        self.assertGreater(len(some), 10)

    def test_each_is_a_pattern_that_gives_those_files(self):
        def look(arm, step):
            n, me = step.n, 1 << step.n.k
            pairs = A.written(arm, n, self.endings)
            for holds, said in pairs:
                self.assertEqual(arm.field.holds(said), holds, said)
            page = message.Page(arm, n)
            page.shown |= {i for i, r in enumerate(arm.rules) if r.holds >> n.k & 1}
            self.assertEqual([h for h, _ in pairs],
                             [p.holds for p in message.named(page, self.endings)])
            some = A.answers_at(arm, step, self.endings)
            self.assertEqual(list(some), sorted(some, key=lambda m: (m.bit_count(), m)))
            self.assertEqual(set(some), {h & step.free | me for h, _ in pairs})
            for mask, said in some.items():
                self.assertEqual(arm.field.holds(said) & step.free | me, mask)
            return ()
        self.look = look
        self.every_step()

    def test_the_cells_part_every_file_once(self):
        def look(arm, step):
            masks, me = list(A.answers_at(arm, step, self.endings)), 1 << step.n.k
            parts, whole, met = A.cells(masks, me), 0, 0
            for m in masks:
                whole |= m
            for s, files in parts.items():
                self.assertNotIn(s, (0, (1 << len(masks)) - 1))
                self.assertFalse(met & files)
                met |= files
                for k in each(files):
                    self.assertEqual(s, sum((m >> k & 1) << i for i, m in enumerate(masks)))
            for k in each(whole & ~me & ~met):                         # in all of them
                self.assertTrue(all(m >> k & 1 for m in masks))
            return ()
        self.look = look
        self.every_step(4)

    def test_the_nth_file(self):
        rng = random.Random(2)
        for _ in range(200):
            files = rng.getrandbits(70) | 1 << rng.randrange(70)
            self.assertEqual([A.nth(files, r) for r in range(files.bit_count())],
                             list(each(files)))


class TestTheQuestions(unittest.TestCase):

    def test_what_each_weighs_before_any(self):
        self.assertEqual(A.start([1, 3, 7], []), [1, 1, 1])
        self.assertEqual(A.start([1, 3, 7], [3, 3, 7]), [1, 7, 4])
        self.assertEqual([A.top(w) for w in ([1, 1, 1], [1, 7, 7], [0, 1, 2])], [0, 1, 2])

    def test_the_file_that_parts_them_most_evenly(self):
        parts = {0b100: 0b1110000, 0b110: 0b1100}
        self.assertEqual(A.parting(parts, [1, 1, 1]), 0b100)           # level: the most files
        self.assertEqual(A.parting(parts, [1, 1, 2]), 0b100)
        self.assertEqual(A.parting(parts, [3, 1, 1]), 0b110)
        self.assertIsNone(A.parting({}, [1]))

    def test_a_reviewer_that_points_to_one_leads_there(self):
        rng = random.Random(5)
        for _ in range(300):
            masks = sorted({rng.getrandbits(12) << 1 | 1 for _ in range(rng.randint(1, 8))},
                           key=lambda m: (m.bit_count(), m))
            truth, liked = rng.choice(masks), rng.choices(masks, k=rng.randint(0, 3))
            put: list[int] = []

            def theirs(k: int) -> bool:
                put.append(k)
                return bool(truth >> k & 1)
            for drawn in (False, True):
                put.clear()
                with mock.patch.object(A, "SURE", F(1)):
                    got = A.asked(masks, liked, 1, 99, theirs, random.Random(1), drawn)
                self.assertEqual(masks[got[-1]], truth)
                self.assertEqual(len(got), len(put) + 1)
                self.assertNotIn(0, put)                               # never the file itself
                far = A.asked(masks, liked, 1, 6, theirs, random.Random(1), drawn)
                few = A.asked(masks, liked, 1, 3, theirs, random.Random(1), drawn)
                self.assertEqual(few, far[:4])

    def test_nothing_more_once_one_is_sure(self):
        never = mock.Mock(side_effect=AssertionError)
        self.assertEqual(A.asked([1], [], 1, 3, never, random.Random(1)), [0])
        self.assertEqual(A.asked([1, 3], [3] * 9, 1, 3, never, random.Random(1)), [1])
        self.assertEqual(A.asked([1, 3], [], 1, 0, never, random.Random(1)), [0])
        once = mock.Mock(return_value=True)
        self.assertEqual(A.asked([1, 3], [], 1, 3, once, random.Random(1)), [0, 1])
        once.assert_called_once_with(1)

    def test_one_wrong_answer_can_be_mended(self):
        """What the reviewer says makes an answer unlikely, and never impossible."""
        masks, put = [1, 3, 7, 15, 31], []

        def theirs(k: int) -> bool:                                    # all of them, but for one
            put.append(k)
            return len(put) > 1
        with mock.patch.object(A, "SURE", F(1)):
            got = A.asked(masks, [], 1, 9, theirs, random.Random(1))
        self.assertLess(masks[got[1]] >> put[0] & 1, 1)
        self.assertEqual(masks[got[-1]], 31)


class TestTheReviewer(unittest.TestCase):

    def test_says_whose_a_file_is_on_the_day(self):
        year = RM.Year(a_year(3))
        field, channel = Field(year), material.Channel(year)
        reviewer, asked = A.Reviewer(material.Force(year, field), channel), 0
        for j in range(0, len(channel.in_force), 7):
            version = channel.in_force[j].version
            whose = {}
            for i, line in enumerate(year.versions[version]):
                for k in each(field.decided(version, i)):
                    whose[k] = line.owners
            for owner in {*whose.values(), ()}:
                theirs = reviewer.of(loop.Notice(j, 0, owner, 0, 0))
                for k in range(len(field.paths)):
                    self.assertIs(theirs(k), whose.get(k, ()) == owner)
                    asked += 1
        self.assertEqual(reviewer.times, asked)

    def test_the_program_sees_no_list_in_force(self):
        text = inspect.getsource(A.Asking) + inspect.getsource(A.asked)
        for name in ("force", "region", "version", "owned", "want"):
            self.assertNotIn(name, text)

    def test_whoever_is_told_of_every_error(self):
        year = RM.Year(a_year(3))
        half, all_ = A.Heard(year, 0), A.Heard(year, 0, True)
        plain, after = material.Channel(year), half.after
        self.assertEqual(half.speaks, plain.speaks)
        self.assertEqual(all_.speaks[:after], plain.speaks[:after])
        self.assertTrue(all(all_.speaks[after:]))
        for j, x in enumerate(half.in_force):
            self.assertIsNone(all_.notice(j, x.owner))
            for c in (half, all_):
                c.notice(j, ("@nobody here",))
        self.assertEqual(half.times, sum(plain.speaks[after:]))
        self.assertEqual(all_.times, len(all_.speaks) - after)

    def test_without_the_check_nothing_is_refused(self):
        arm = an_arm("* @r\n/a/b/ @b\n", *["a/a/d.go"] * 200)
        for j in range(200):
            arm.silence(j, arm.field.bit["a/a/d.go"])
        n = a_notice(arm, 200, "a/b/c.md", "@new")
        step = loop.Step(n, 0, 0)
        masks = [arm.field.holds("/a/")]
        self.assertFalse(arm.weigh(step.n, masks).taken)
        before = arm.weigh(step.n, masks)
        list(A.unchecked(lambda a, s: iter([["/a/"]]))(arm, step))
        after = arm.weigh(step.n, masks)
        self.assertTrue(after.taken)
        self.assertEqual((after.region, after.turned), (before.region, before.turned))


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

def a_row(named: bool = True, pair: bool = False, chosen: int = 0, two: int | None = None,
          one: int | None = None, drawn: int = 0, straight: int = 3, found: int = 0) -> A.Row:
    """A notice: exact in so many of the three draws after three questions, two and one."""
    at = (0, chosen if one is None else one, chosen if two is None else two,
          *[chosen] * (A.FAR - 2))
    return A.Row("x", 0, 5, named, False, False, pair, at, (drawn,) * (A.FAR + 1), 9, straight,
                 found)


def a_list(rows=(), case: str = "x", **right: int) -> A.List:
    """A list of 100 arrivals, and what each arm named has over the 50 of the rest."""
    names = {"one": A.ASKS[0], "three": A.ASKS[-1], "all_line": A.ALL_LINE,
             "never": A.NEVER_FREE, "line": A.LINE, "climbs": OM.CLIMBS, "widest": A.WIDEST}
    at = {names[k]: v for k, v in right.items()}
    arms = (A.UNTOUCHED, *A.FREE, A.NEVER, A.NEVER_FREE, *A.ASKS, *A.DRAWN, A.BEHIND, *A.TOLD_ALL)
    return A.List(case, 100, {a: [A.Played(50 + at.get(a, 0), 4, 5, 0)] * 3 for a in arms},
                  list(rows))


def holds(*lists: A.List) -> dict[str, bool]:
    return {c["clause"]: c["holds"] for c in A.clauses(lists)}


class TestTheClauses(unittest.TestCase):

    def notices(self, **more: list[A.Row]) -> dict[str, bool]:
        return holds(a_list(**more))

    def test_one_question_and_two(self):
        base = [a_row(pair=True, chosen=3)] * 4 + [a_row()] * 6
        self.assertTrue(self.notices(rows=base)["A1"])
        for more, one, two in ((1, True, False), (2, True, False), (3, False, False),
                               (5, False, False), (6, False, True)):   # of sixty draws
            rows = base * 2
            for i in range(more):
                at = 19 - i // 3
                rows[at] = a_row(chosen=i % 3 + 1)
            got = self.notices(rows=rows)
            self.assertEqual((got["A1"], got["A2"]), (one, two), more)

    def test_what_three_find_where_it_is_there(self):
        rest = [a_row(named=False)] * 9
        self.assertTrue(self.notices(rows=[a_row(chosen=2)] * 4 + rest)["A3"])
        self.assertFalse(self.notices(rows=[a_row(chosen=2)] * 3 + [a_row(chosen=1)] + rest)["A3"])

    def test_what_stops_them(self):
        """Missed in so many draws, and in so many of those no answer pointed elsewhere."""
        for straight, found, out in ((1, 0, False), (0, 0, True), (2, 1, False), (1, 1, True)):
            rows = [a_row(chosen=found, straight=straight, found=found),
                    a_row(chosen=2, straight=3, found=2), a_row(named=False)]
            missed = 3 - found + 1
            astray = missed - (straight - found) - 1
            self.assertEqual(self.notices(rows=rows)["A4"], 2 * astray >= missed)
        self.assertFalse(self.notices(rows=[a_row(chosen=3, found=3)])["A4"])      # none missed

    def test_two_drawn(self):
        rows = [a_row(chosen=3, drawn=3)] * 9
        self.assertTrue(self.notices(rows=[*rows, a_row(chosen=3)])["A5"])
        self.assertFalse(self.notices(rows=[*rows, a_row(chosen=3, drawn=1)])["A5"])

    def test_above_every_free_rule_on_half(self):
        up, level, down = a_list(three=5, line=4), a_list(three=4, line=4), a_list(widest=1)
        self.assertTrue(holds(up, level)["A6"])
        self.assertTrue(holds(up, down)["A6"])
        self.assertFalse(holds(up, level, down)["A6"])

    def test_one_question_over_the_line(self):
        self.assertTrue(holds(a_list(one=1), a_list(one=1), a_list(line=9))["A7"])
        self.assertFalse(holds(a_list(one=1), a_list(one=0), a_list(line=9))["A7"])

    def test_not_below_climbs(self):
        down = a_list(climbs=1)
        self.assertTrue(holds(*[a_list()] * 9, down)["A8"])
        self.assertFalse(holds(*[a_list()] * 8, down)["A8"])

    def test_beside_who_never_errs_and_who_is_told_of_all(self):
        for by, near, same in ((1, True, True), (2, False, False), (-1, True, True),
                               (-2, True, False)):
            got = holds(a_list(never=by, all_line=by))
            self.assertEqual((got["A9"], got["A10"]), (near, same), by)

    def test_over_nothing_none_holds(self):
        self.assertFalse(any(holds().values()))
        got = holds(a_list())
        self.assertFalse(any(got[f"A{k}"] for k in range(1, 6)))

    def test_the_lists_one_turns_on(self):
        up, other = a_list(case="up", three=5), a_list(case="other", line=1)
        self.assertEqual(A.turning([up, other])["A6"], ["up"])


# ---------------------------------------------------------------------------
# The whole of it
# ---------------------------------------------------------------------------

class TestTheReading(AClosedSession):
    SEEDS = (0, 1, 2)

    def setUp(self):
        super().setUp()
        self.record = self.out / "asking.json"
        closed = {case: self.closed(case) for case in self.runs}
        lists = [believe.kept(x) for x, _ in closed.values()]
        (self.out / "believe.json").write_text(json.dumps(
            {"development": {"by_list": lists[:2]}, "by_list": lists[2:]}))
        self.stage = [{"case": case, "right": bits} for case, (_, bits) in closed.items()]
        for m in (mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(om_score, "committed", return_value=self.stage),
                  mock.patch.object(A, "RECORD", self.record), mock.patch.object(A, "WORKERS", 2),
                  mock.patch.object(believe, "RECORD", self.out / "believe.json"),
                  mock.patch.dict("os.environ", {"REAL_MODEL_KEPT": str(OM.KEPT)})):
            self.patch(m)

    def closed(self, case: str) -> tuple[believe.List, dict[str, str]]:
        h = score.held(case)
        n = len(h.channel.files)
        quarter = material.in_the_quarter(n)

        def bits(who: loop.Who) -> str:
            return h.channel.agreed(loop.play(h.field, h.channel, who).gave)

        def later(x: str) -> int:
            return format(int(x, 16), f"0{n}b")[quarter:].count("1")
        watched = believe.Watched(h.force, h.channel, believe.given(
            run.kept_rows(questions.job_of(case).answers)))
        got = loop.play(h.field, h.channel, watched)
        arms = {x: om_score.closed(h.field, h.channel, x) for x in (OM.UNTOUCHED, *OM.FREE[:-1])}
        arms |= {OM.LINE: bits(loop.the_line), A.NEVER: bits(om_gates.program(
            h.force, 1, "", om_gates.seeded(case, 0, (1, ""))))}
        return believe.List(case, n - quarter, watched.asked(got.steps), {
            believe.ALONE: later(bits(believe.everywhere)),
            believe.PAIR: later(bits(believe.PAIRS[believe.PAIR]))}), arms

    def test_whole(self):
        for how in ("--dry-run", "--development"):
            code, _ = self.quiet(A.main, [how])
            self.assertEqual(code, 0)
            self.assertFalse(self.record.exists())
        code, out = self.quiet(A.main, [])
        self.assertEqual(code, 0, out)
        raw = self.record.read_text()
        self.assertNotRegex(raw, r"/[ab]/|c\.md|@[a-z]")               # no path and no owner
        got = json.loads(raw)
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        last = list(self.runs)[2]
        self.assertEqual([x["case"] for x in got["lists"]], [last])
        self.assertEqual(len(got["lists"][0]["notices"]), len(self.runs[last]["steps"]))
        for part in (got, got["development"]):
            self.again(part)
            for x in map(A.back, part["lists"]):
                for a, some in x.played.items():
                    self.assertEqual(len(some), len(A.DRAWS))
                    for p in some:
                        self.assertEqual(p.other, 0)
                        self.assertLessEqual(p.right, x.after)
                        self.assertEqual(p.questions > 0, a in (*A.ASKS, *A.DRAWN, A.BEHIND))
                        if a in A.ASKS:
                            self.assertLessEqual(p.questions, p.notices * (A.ASKS.index(a) + 1))
                for r in x.rows:
                    if not r.named:
                        self.assertEqual((sum(r.chosen), sum(r.drawn)), (0, 0))
                    self.assertLessEqual(r.found, min(r.straight, r.chosen[A.MOST]))

    def again(self, part: dict) -> None:
        lists = list(map(A.back, part["lists"]))
        self.assertEqual(json.loads(json.dumps(list(map(A.kept_as, lists)))), part["lists"])
        self.assertEqual(json.loads(json.dumps(A.plain(A.clauses(lists)))), part["expectation"])
        self.assertEqual(json.loads(json.dumps(A.plain(A.tables(lists)))), part["readings"])
        self.assertEqual(A.turning(lists), part["turns_without"])

    def refused(self) -> str:
        def run_() -> None:
            with self.assertRaisesRegex(SystemExit, "a gate failed"):
                A.main([])
        _, out = self.quiet(run_)
        self.assertFalse(self.record.exists())
        return out

    def test_another_record_is_a_gate_that_fails(self):
        self.stage[0]["right"][OM.LINE] = "0"
        self.assertIn("gate 3: FAIL", self.refused())

    def test_a_run_or_a_notice_changed_is_a_gate_that_fails(self):
        case = list(self.runs)[1]
        kept = json.loads((self.out / "believe.json").read_text())
        kept["development"]["by_list"][1]["asked"].pop()
        (self.out / "believe.json").write_text(json.dumps(kept))
        with mock.patch.dict(self.runs[case], {"right": "0"}):
            out = self.refused()
        for k, said in enumerate(("FAIL", "FAIL", "PASS", "FAIL"), 1):
            self.assertIn(f"gate {k}: {said}", out)

    def test_without_the_answers_or_the_signature_it_refuses(self):
        with mock.patch.object(OM, "ANSWERS", self.out / "none"):
            with self.assertRaisesRegex(SystemExit, "kept answers are not in"):
                A.main([])
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(om_score, "committed", side_effect=AssertionError):
            with self.assertRaisesRegex(SystemExit, "unsigned"):
                A.main([])


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", A.__doc__)
        self.assertEqual(str(A.RECORD), "results_real_capable/asking.json")

    @unittest.skipUnless((REPO / A.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got = json.loads((REPO / A.RECORD).read_text())
        closed = json.loads((REPO / believe.RECORD).read_text())
        for part, theirs in ((got, closed), (got["development"], closed["development"])):
            TestTheReading.again(self, part)
            self.assertEqual([(x["case"], r[0]) for x in part["lists"] for r in x["notices"]],
                             [(x["case"], a[0]) for x in theirs["by_list"] for a in x["asked"]])


if __name__ == "__main__":
    unittest.main()
