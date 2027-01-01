"""
`real_capable/wording.py` — how the question to the reviewer is put, a POST-RUN reading of the
lists of `real_capable/asking.py`.

WHAT IS PINNED HERE, AND WHY.
  * The three ways of asking, against the lines of each version read file by file: whose it is,
    whether it has been theirs since the same change, and whether the same line decides it.
  * That the program is handed a yes or a no whatever is asked, and puts no more than it may.
  * At a notice, which reply is astray, and what the next arrivals make of two answers.
  * The eleven clauses at their edges, and that over no list none holds.
  * The gates, that it says it is POST-RUN, refuses unsigned before it reads, writes nothing in a
    dry run, and that its record gives its clauses back with no history at hand.

**No test here opens a history of the drafter's, and none pins a figure.** They live in
`results_real_capable/wording.json` and in the FINDINGS.
"""

from __future__ import annotations

import inspect
import json
import unittest
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_capable import asking as A
from real_capable import plan, questions, score
from real_capable import unsure as U
from real_capable import wording as W
from real_drift import material as RM
from real_drift.play import Field
from real_model import believe, loop, material, run
from real_model import plan as OM
from tests.test_real_capable import SIGNED, AClosedSession, a_year

REPO = Path(__file__).resolve().parent.parent


class TestTheThreeWays(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.year = RM.Year(a_year(3))
        cls.field, cls.channel = Field(cls.year), material.Channel(cls.year)
        cls.force = material.Force(cls.year, cls.field)
        cls.by_file = [[(d.owner(p), d.line(p)) for p in cls.field.paths]
                       for d in map(RM.Deciding, cls.year.versions)]
        cls.notices = [loop.Notice(j, cls.field.bit[a.path], a.owner, 0, 0)
                       for j, a in enumerate(cls.channel.in_force)]

    def since(self, version: int, k: int) -> int:
        """The version at which a file came to be of whoever has it, read file by file."""
        owner = self.by_file[version][k][0]
        while version and self.by_file[version - 1][k][0] == owner:
            version -= 1
        return version

    def test_each_says_what_its_name_says(self):
        met = {f: Counter() for f in W.FORMS}
        for form in W.FORMS:
            reviewer = W.Reviewer(self.force, self.channel, form)
            for n in self.notices:
                v, theirs = self.channel.in_force[n.j].version, reviewer.of(n)
                for k in range(len(self.field.paths)):
                    (owner, line), (_, its) = self.by_file[v][k], self.by_file[v][n.k]
                    want = {W.WHOSE: owner == n.owner, W.BY: line == its,
                            W.WITH: owner == n.owner and self.since(v, k) == self.since(v, n.k)}
                    self.assertIs(theirs(k), want[form], (form, n.j, k))
                    met[form][theirs(k)] += 1
                self.assertTrue(theirs(n.k))
        self.assertEqual(len({tuple(c.items()) for c in met.values()}), 3)     # and they differ

    def test_asked_whose_it_is_it_is_the_first_readings(self):
        mine, theirs = W.Reviewer(self.force, self.channel, W.WHOSE), A.Reviewer(self.force,
                                                                                  self.channel)
        for n in self.notices[::7]:
            a, b = mine.of(n), theirs.of(n)
            self.assertEqual([a(k) for k in range(len(self.field.paths))],
                             [b(k) for k in range(len(self.field.paths))])
        self.assertEqual(mine.times, theirs.times)

    def test_neither_of_the_others_gives_a_file_that_is_not_theirs(self):
        whose, with_it, by_it = (W.Reviewer(self.force, self.channel, f) for f in W.FORMS)
        for n in self.notices:
            self.assertFalse(with_it.yes(n) & ~whose.yes(n))
            self.assertFalse(by_it.yes(n) & ~whose.yes(n))

    def test_going_back_over_the_versions_skips_no_change(self):
        """Gone back over in order, each version gives an owner what it gives worked out whole."""
        for seed in (3, 4, 5):
            field = Field(RM.Year(a_year(seed, moves=60)))
            lists, versions = W.Owned(field), field.year.versions
            owners = {x.owners for lines in versions for x in lines} | {()}
            kept = 0
            for owner in sorted(owners):
                for v in reversed(range(len(versions))):
                    with mock.patch.object(lists, "whole", wraps=lists.whole) as whole:
                        got = lists.held(v, owner)
                    kept += not whole.called
                    self.assertEqual(got, W.Owned(field).held(v, owner), (seed, owner, v))
                    self.assertEqual(got, field.mask([
                        k for k, p in enumerate(field.paths)
                        if RM.Deciding(versions[v]).owner(p) == owner]))
            self.assertGreater(kept, 0)

    def test_the_program_is_handed_no_list(self):
        text = inspect.getsource(W.Asking)
        for name in ("force", "version", "held", "since", "form", "line", "yes"):
            self.assertNotRegex(text, rf"\b{name}\b")


class TestAtANotice(AClosedSession):

    def test_what_is_astray_and_what_the_next_arrivals_say(self):
        case = list(self.runs)[0]
        h = score.held(case)
        rows = W.at_the_notices(case)
        watched = believe.Watched(h.force, h.channel, believe.given(
            run.kept_rows(questions.job_of(case).answers)))
        steps = loop.play(h.field, h.channel, watched).steps
        self.assertEqual([r.arrival for r in rows], [s.n.j for s in steps])
        for r in rows:
            self.assertEqual(r.lineless, h.channel.in_force[r.arrival].line < 0)
            self.assertEqual(r.told[W.WHOSE][-3:], (0, 0, 0))
            if not r.lineless:
                self.assertEqual(r.told[W.BY].astray, 0)               # never, by construction
            for t in r.told.values():
                self.assertEqual(len(t.exact), W.FAR + 1)
                self.assertLessEqual(t.astray, t.put)
                self.assertLessEqual(t.draws, min(t.astray, len(W.DRAWS)))
                self.assertLessEqual(t.put, W.MOST * len(W.DRAWS))
                self.assertLessEqual(t.better + t.level + t.worse, len(W.DRAWS))
                if not r.named:
                    self.assertEqual(sum(t.exact), 0)
        self.assertTrue(any(r.told[W.WHOSE].draws for r in rows))

    def test_what_giving_some_files_gains(self):
        coming = Counter({0: 2, 1: -1, 3: 1})
        self.assertEqual([W.worth(m, coming) for m in (0b0001, 0b0011, 0b1111, 0b0100)],
                         [2, 1, 2, 0])


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

LESS, CARE = (U.SILENT, W.FIFTH), (U.WRONG, W.TENTH, U.TAKES_CARE)


def told(exact: int = 0, two: int | None = None, draws: int = 0, beside=(0, 0, 0)) -> W.Told:
    two = exact if two is None else two
    return W.Told((0, 0, two, exact, exact, exact, exact), 9, draws, draws, *beside)


def a_list(case: str = "x", whose=told(), with_it=told(), by_it=told(), n: int = 1,
           **right: int) -> W.List:
    """A list of 1000 arrivals, and what each arm named has over the 500 of the rest."""
    names = {"with_3": W.of(W.WITH), "by_3": W.of(W.BY), "by_1": W.of(W.BY, 1),
             "by_less": W.of(W.BY, W.MOST, *LESS), "by_care": W.of(W.BY, W.MOST, *CARE)}
    at = {names[k]: v for k, v in right.items()}
    return W.List(case, 1000, {a.name: U.Played(
        ((500 + at.get(a.name, 0),) * (U.REVIEWERS if a.reviewer.by_chance else 1),) * 3, 4, 5, 0, 0)
        for a in W.ARMS}, {a: [A.Played(500, 4, 5, 0)] * 3 for a in (*A.FREE, *A.ASKS)},
        [W.Row(j, True, False, dict(zip(W.FORMS, (whose, with_it, by_it)))) for j in range(n)])


def holds(*lists: W.List) -> dict[str, bool]:
    return {c["clause"]: c["holds"] for c in W.clauses(lists)}


class TestTheClauses(unittest.TestCase):

    def test_how_often_a_reply_is_astray(self):
        for left, said in ((2, True), (1, False)):
            self.assertIs(holds(a_list(whose=told(draws=3), with_it=told(draws=left)))["W1"], said)
        self.assertFalse(holds(a_list())["W1"])                        # a share of none

    def test_a_twentieth_of_the_notices(self):
        """Of 20 notices in three draws, a twentieth is three."""
        def at(by: int) -> dict[str, bool]:
            some = a_list(n=20)
            rows = [r._replace(told={**r.told, W.WITH: told(int(j < by)), W.BY: told(int(j < by))})
                    for j, r in enumerate(some.rows)]
            return holds(some._replace(rows=rows))
        for by, less, more in ((2, True, False), (3, False, True)):
            self.assertEqual((at(by)["W2"], at(by)["W3"]), (less, more), by)

    def test_two_as_often_as_three(self):
        for two, said in ((2, True), (1, False)):
            self.assertIs(holds(a_list(whose=told(2), by_it=told(3, two=two)))["W4"], said)

    def test_whose_side_the_next_arrivals_take(self):
        for beside, said in (((1, 0, 1), True), ((2, 1, 0), False), ((2, 1, 1), True),
                             ((0, 0, 0), False)):
            self.assertIs(holds(a_list(by_it=told(beside=beside)))["W5"], said, beside)

    def test_a_hundredth_on_the_typical_list(self):
        for name, clause in (("with_3", "W6"), ("by_3", "W7"), ("by_care", "W10")):
            for by, said in ((-10, False), (-9, True), (0, True), (9, True), (10, False)):
                self.assertIs(holds(a_list(**{name: by}))[clause], said, (clause, by))
        for by, said in ((-10, True), (-9, False), (10, False)):
            self.assertIs(holds(a_list(by_1=by))["W9"], said, by)

    def test_on_half_of_the_lists(self):
        up, level, down = a_list(by_3=1), a_list(), a_list(by_less=-1)
        self.assertFalse(holds(up, level)["W8"])
        self.assertTrue(holds(up, level, level)["W8"])
        self.assertTrue(holds(down, level)["W11"])
        self.assertFalse(holds(down, level, level)["W11"])

    def test_over_nothing_none_holds(self):
        self.assertEqual(len(holds()), 11)
        self.assertFalse(any(holds().values()))

    def test_the_lists_one_turns_on(self):
        up, level, other = a_list("up", by_3=1), a_list("level"), a_list("other")
        self.assertEqual(W.turning([up, level, other])["W8"], ["level", "other"])


# ---------------------------------------------------------------------------
# The whole of it
# ---------------------------------------------------------------------------

class TestTheReading(AClosedSession):
    SEEDS = (0, 1, 2)

    def setUp(self):
        super().setUp()
        self.record = self.out / "wording.json"
        self.first, self.second = self.out / "asking.json", self.out / "unsure.json"
        cases = list(self.runs)
        lists = [A.kept_as(self.asked(case)) for case in cases]
        failing = [self.failing(case) for case in cases]
        for path, some in ((self.first, lists), (self.second, failing)):
            path.write_text(json.dumps({"development": {"lists": some[:2]}, "lists": some[2:]}))
        for m in (mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(A, "RECORD", self.first),
                  mock.patch.object(U, "RECORD", self.second),
                  mock.patch.object(plan, "OUT", self.out),
                  mock.patch.object(W, "RECORD", self.record), mock.patch.object(W, "WORKERS", 2),
                  mock.patch.dict("os.environ", {"REAL_MODEL_KEPT": str(OM.KEPT)})):
            self.patch(m)

    def asked(self, case: str) -> A.List:
        """The first record's list, made up."""
        h = score.held(case)
        n = len(h.channel.files)
        watched = believe.Watched(h.force, h.channel, believe.given(
            run.kept_rows(questions.job_of(case).answers)))
        got = loop.play(h.field, h.channel, watched)
        rows, _ = A.at_the_notices(case, {"session": self.runs[case], "believe": believe.kept(
            believe.List(case, n, watched.asked(got.steps), {}))})
        none = {"stage": {"right": {}}, "believe": {"right": {}}}
        by = [{a: x for k in range(A.PARTS)
               for a, x in A.over_the_list(case, d, k, none)[0].items()} for d in A.DRAWS]
        return A.List(case, n - material.in_the_quarter(n), {a: [x[a] for x in by] for a in by[0]},
                      rows)

    def failing(self, case: str) -> dict:
        """And the second one's, of the three arms that are played again."""
        arms = tuple(a for a in U.ARMS if a.name in W.AGAIN.values())
        self.assertEqual(len(arms), len(W.AGAIN))
        with mock.patch.object(U, "ARMS", arms):
            some = [[x for k in range(len(arms)) for x in U.one((case, d, k))[3].items()]
                    for d in A.DRAWS]
        out = {}
        for name in [a.name for a in arms]:
            rows = [dict(x)[name] for x in some]
            out[name] = [[[x[0] for x in row] for row in rows],
                         *(sum(x[i] for row in rows for x in row) for i in range(1, 5))]
        return {"case": case, "after": 0, "played": out}

    def test_whole(self):
        for how in ("--dry-run", "--development"):
            code, _ = self.quiet(W.main, [how])
            self.assertEqual(code, 0)
            self.assertFalse(self.record.exists())
        code, out = self.quiet(W.main, [])
        self.assertEqual(code, 0, out)
        raw = self.record.read_text()
        self.assertNotRegex(raw, r"/[ab]/|c\.md|@[a-z]")               # no path and no owner
        got, closed = json.loads(raw), json.loads(self.first.read_text())
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual([x["case"] for x in got["lists"]], list(self.runs)[2:])
        for part, theirs in ((got, closed), (got["development"], closed["development"])):
            for x in self.again(part, theirs):
                for arm in W.ARMS:
                    p = x.played[arm.name]
                    self.assertEqual([len(row) for row in p.right],
                                     [U.REVIEWERS if arm.reviewer.by_chance else 1] * 3)
                    self.assertLessEqual(p.questions, p.notices * arm.most)
                    self.assertEqual(p.silent > 0, arm.shape == U.SILENT)
                    self.assertEqual(p.wrong > 0, arm.shape == U.WRONG)

    def again(self, part: dict, theirs: dict) -> list[W.List]:
        closed = {x["case"]: A.back(x) for x in theirs["lists"]}
        lists = [W.back(x, closed[x["case"]]) for x in part["lists"]]
        self.assertEqual(json.loads(json.dumps(list(map(W.kept_as, lists)))), part["lists"])
        self.assertEqual(json.loads(json.dumps(W.plain(W.clauses(lists)))), part["expectation"])
        self.assertEqual(json.loads(json.dumps(W.plain(W.tables(lists)))), part["readings"])
        self.assertEqual(W.turning(lists), part["turns_without"])
        return lists

    def test_another_record_is_a_gate_that_fails(self):
        arm = next(iter(W.AGAIN.values()))
        for k, path, change in (
                (1, self.first, lambda x: x["notices"][0][6].__setitem__(1, 9)),
                (2, self.first, lambda x: x["played"][A.ASKS[0]][0].__setitem__(0, 0)),
                (3, self.second, lambda x: x["played"][arm].__setitem__(1, 0)),
                (4, self.first, lambda x: x.__setitem__("after", x["after"] + 1))):
            before = path.read_text()
            kept = json.loads(before)
            change(kept["development"]["lists"][0])
            path.write_text(json.dumps(kept))

            def run_() -> None:
                with self.assertRaisesRegex(SystemExit, "a gate failed"):
                    W.main(["--development"])
            _, out = self.quiet(run_)
            self.assertEqual([f"gate {g}: FAIL" in out for g in range(1, 5)],
                             [g == k for g in range(1, 5)], k)
            self.assertFalse(self.record.exists())
            path.write_text(before)

    def test_without_the_answers_or_the_signature_it_refuses(self):
        with mock.patch.object(OM, "ANSWERS", self.out / "none"):
            with self.assertRaisesRegex(SystemExit, "kept answers are not in"):
                W.main([])
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(U, "closed_lists", side_effect=AssertionError):
            with self.assertRaisesRegex(SystemExit, "unsigned"):
                W.main([])


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", W.__doc__)
        self.assertEqual(str(W.RECORD), "results_real_capable/wording.json")

    def test_each_arm_has_a_name_of_its_own(self):
        self.assertEqual(len(set(W.NAMES)), len(W.ARMS))
        self.assertTrue({*W.AGAIN} <= {*W.NAMES})
        self.assertTrue({*W.AGAIN.values()} <= {*U.NAMES})

    @unittest.skipUnless((REPO / W.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got, closed = (json.loads((REPO / r).read_text()) for r in (W.RECORD, A.RECORD))
        for part, theirs in ((got, closed), (got["development"], closed["development"])):
            TestTheReading.again(self, part, theirs)


if __name__ == "__main__":
    unittest.main()
