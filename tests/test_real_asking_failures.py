"""
`real_asking/failures.py` — which of the reviewer's two failures costs the program its lead,
a POST-RUN reading of `PLAN_REAL_ASKING.md`.

WHAT IS PINNED HERE, AND WHY.
  * What each reviewer says where the lot falls, one by one; that the two the plan signed are
    `play.Person`'s, reply by reply; and that the others fail at the same files as the one who
    fails, so that a difference between two of them is the failure's and not the draw's.
  * What is counted of a run, by hand, and what a reviewer costs for each question that failed.
  * The eleven clauses at their edges, that none holds over nothing, and the lists one turns on.
  * The gates: a run that is not the stage's and a history that is another, each refused.
  * That it says it is POST-RUN, refuses unsigned or without the histories before it plays,
    writes nothing in a dry run, writes no path and no owner, and that its record gives its
    clauses back with no history at hand.

**No test here opens a history of the drafter's, and none pins a figure.** They live in
`results_real_asking/failures.json` and in the FINDINGS.
"""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_asking import failures as W
from real_asking import gates, material, plan, play, rows, score
from real_asking.play import Arm
from real_drift.fetch import file_of
from real_drift.material import row
from real_model import loop
from tests.test_real_asking import a_year, write

REPO = Path(__file__).resolve().parent.parent
CLAUSES = [f"D{k}" for k in range(1, 12)]
SIGNED = {"passes": True, "what": "", "found": 1, "unsigned": 0}


class TestTheReviewers(unittest.TestCase):

    def person(self, name: str, copy: int = 0, owned: int = 0b0101) -> W.Person:
        knows = mock.Mock()
        knows.owned.return_value = owned
        return W.Person(knows, name, ("o/r", 0, copy))

    def at(self, name: str, u: float, guess: float = .9) -> tuple:
        """What is said of a file that is theirs and of one that is not."""
        with mock.patch.object(play, "lot", side_effect=lambda c, d, r, j, file:
                               guess if str(file).endswith("/guess") else u):
            says = self.person(name).of(loop.Notice(4, 0, ("@a",), 0, 0))
            return says(0), says(1)

    def test_what_each_says(self):
        so, not_so, nothing = (True, False), (False, True), (None, None)
        yes, no = (True, True), (False, False)
        want = {                       # below a quarter; then up to 0.325; and from there on
            W.KNOWS: (so, so), W.FAILS: (nothing, not_so), W.SILENT: (nothing, so),
            W.WRONG: (so, not_so), W.ADMITS: (nothing, nothing), W.GUESSES: (no, not_so),
            W.DENIES: (no, not_so), W.WRONG_YES: (so, yes), W.WRONG_NO: (so, no)}
        for name, (there, then) in want.items():
            self.assertEqual([self.at(name, u) for u in (0, .2499, .25, .3249, .325, .99)],
                             [there, there, then, then, so, so], name)
        self.assertEqual(self.at(W.GUESSES, .1, guess=.4), yes)
        for name, ends, there, then in ((W.WRONG_10, .35, so, not_so), (W.WRONG_5, .45, so, not_so),
                                        (W.SILENT_2, .5, nothing, so), (W.SILENT_4, .75, nothing, so)):
            first = self.at(name, .2)
            self.assertEqual((first, self.at(name, ends - .001), self.at(name, ends + .001)),
                             (there, then if there == so else there, so), name)
        self.assertEqual({*W.REVIEWERS}, {*want, W.WRONG_10, W.WRONG_5, W.SILENT_2, W.SILENT_4})

    def test_the_two_signed_are_the_plans(self):
        for name in W.SIGNED:
            mine = self.person(name)
            his = play.Person(mine.knows, name, mine.key)
            n = [loop.Notice(j, 0, ("@a",), 0, 0) for j in range(300)]
            self.assertEqual([mine.of(x)(j % 4) for j, x in enumerate(n)],
                             [his.of(x)(j % 4) for j, x in enumerate(n)])
            self.assertEqual((mine.silent, mine.wrong, mine.about), (his.silent, his.wrong, his.about))

    def test_each_fails_where_the_one_who_fails_does(self):
        said = {}
        for name in W.REVIEWERS:
            p = self.person(name)
            said[name] = [p.of(loop.Notice(j, 0, ("@a",), 0, 0))(j % 4) for j in range(2000)]
            self.assertEqual(p.silent, said[name].count(None), name)
            self.assertEqual(p.wrong, sum(x is not None and x != (j % 2 == 0)
                                          for j, x in enumerate(said[name])), name)
            self.assertEqual(p.yes, sum(x is True and j % 2 for j, x in enumerate(said[name])), name)
        knows = said[W.KNOWS]
        lost, bad = ({j for j, (a, b) in enumerate(zip(said[name], knows)) if a != b}
                     for name in (W.SILENT, W.WRONG))
        self.assertFalse(lost & bad)
        for name, want in ((W.FAILS, lost | bad), (W.ADMITS, lost | bad)):
            self.assertEqual({j for j, (a, b) in enumerate(zip(said[name], knows)) if a != b}, want)
        self.assertEqual({j for name in (W.WRONG_YES, W.WRONG_NO)
                          for j, (a, b) in enumerate(zip(said[name], knows)) if a != b}, bad)
        for name, rate in ((W.SILENT, .25), (W.SILENT_2, .5), (W.SILENT_4, .75)):
            self.assertAlmostEqual(said[name].count(None) / 2000, rate, delta=.04)
        for name, rate in ((W.WRONG, .075), (W.WRONG_10, .1), (W.WRONG_5, .2)):
            self.assertAlmostEqual(sum(a != b for a, b in zip(said[name], knows)) / 2000, rate,
                                   delta=.03)


def made(case: str = "o/x", best: int = 500, climbs: int = 400, **right: int) -> W.List:
    """A list of a thousand arrivals after the first quarter, where every draw and copy agree.
    With who knows the program decides 600 right, and with anybody else as many as `right` says,
    or 600. Who does not know fails at 40 questions a run, and who is wrong at 10."""
    names = {name.replace(" ", "_").replace(",", "").replace("/", "_"): name for name in W.REVIEWERS}
    of = {names[k]: v for k, v in right.items()}
    return W.List(case, 1000, {name: W.Played(
        tuple((of.get(name, 600),) * W.copies(name) for _ in plan.DRAWS), *(
            3 * W.copies(name) * k for k in (
                50, 90, 40 if W.REVIEWERS[name].there == W.NOTHING else 0,
                10 if W.REVIEWERS[name].then == W.OTHER else 0, 0, 0, 0)))
        for name in W.REVIEWERS}, F(best, 1000), F(climbs, 1000))


def holds(*lists: W.List) -> dict[str, bool]:
    return {c["clause"]: c["holds"] for c in W.clauses(lists)}


class TestTheClauses(unittest.TestCase):

    def test_above_every_free_rule_on_half(self):
        for clause, name, below in (("D1", "does_not_know", False), ("D2", "is_wrong", False),
                                    ("D7", "admits_it", False), ("D10", "does_not_know_1_2", False),
                                    ("D11", "is_wrong_1_5", True)):
            up, level = made(**{name: 501}), made(**{name: 500})
            self.assertEqual(holds(up, level)[clause], not below, clause)
            self.assertEqual(holds(up, level, level)[clause], below, clause)

    def test_which_of_the_two_costs_the_lead(self):
        neither, one, other = made(), made(is_wrong=500), made(does_not_know=500)
        self.assertTrue(holds(neither, one)["D3"])
        self.assertFalse(holds(neither)["D3"])
        self.assertFalse(holds(neither, one, other)["D3"])
        self.assertFalse(holds(neither, other)["D3"])

    def test_being_wrong_costs_more(self):
        more, same = made(is_wrong=590, does_not_know=591), made(is_wrong=590, does_not_know=590)
        self.assertTrue(holds(more, more, more, same, same)["D4"])
        self.assertFalse(holds(more, same)["D4"])

    def test_what_a_failed_question_costs(self):
        x = made(does_not_know=560, is_wrong=550, fails=500)
        self.assertEqual([W.each_failure([x], n) for n in (W.SILENT, W.WRONG, W.FAILS, W.KNOWS)],
                         [1, 5, 2, None])
        self.assertTrue(holds(x)["D5"])
        self.assertFalse(holds(made(does_not_know=560, is_wrong=551))["D5"])
        self.assertTrue(holds(made(does_not_know=610, is_wrong=599))["D5"])    # a silence that helps
        self.assertFalse(holds(made(does_not_know=610, is_wrong=600))["D5"])   # and nothing that costs

    def test_more_than_the_two_apart(self):
        self.assertTrue(holds(made(does_not_know=590, is_wrong=590, fails=579))["D6"])
        self.assertFalse(holds(made(does_not_know=590, is_wrong=590, fails=580))["D6"])

    def test_to_have_to_answer(self):
        for lost, want in ((5, True), (4, False)):
            self.assertEqual(holds(made(fails=560, guesses=560 - lost))["D8"], want)
        down, level = made(guesses=399), made(guesses=400)
        self.assertTrue(holds(down, *[level] * 8)["D9"])
        self.assertFalse(holds(down, *[level] * 9)["D9"])

    def test_over_nothing_none_holds(self):
        self.assertEqual(holds(), dict.fromkeys(CLAUSES, False))
        self.assertEqual(W.tables([]), {})

    def test_the_lists_one_turns_on(self):
        lists = [made("o/up", does_not_know=501), made("o/down", does_not_know=500)]
        self.assertEqual(W.turning(lists)["D1"], ["o/up"])

    def test_the_mean_of_the_copies_and_each_alone(self):
        x = made()
        x = x._replace(played=x.played | {W.FAILS: x.played[W.FAILS]._replace(
            right=((500, 530, 560),) * 3)})
        self.assertEqual(W.right(x, W.FAILS), F(530, 1000))
        self.assertEqual([W.right(W.with_one(x, c), W.FAILS) for c in range(3)],
                         [F(1, 2), F(53, 100), F(56, 100)])
        self.assertEqual(W.tables([x])["above_by_copy"][W.FAILS], [0, 1, 1])


class TestTheReading(unittest.TestCase):
    """Whole, over histories made up: two rehearsed and two of the rows'."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.at = Path(d.name)
        self.record = self.at / "failures.json"
        years = [a_year(k, 210) for k in (1, 3, 6, 8)]
        for h in years:
            write(self.at / file_of(h["repo"]), h)
        groups = [material.OF_A_YEAR] * 2 + [material.NEW] * 2
        lists, runs = [], []
        for h, group in zip(years, groups):
            opened = material.Opened(h)
            lists.append(material.counted(opened, group, (9,) * 3))
            runs += play.played(opened)
        (self.at / "runs.json.gz").write_bytes(score.packed(lists, runs))
        self.rows = [row(h) for h in years]
        self.fixed(self.rows)
        spent = [material.Case(material.OF_A_YEAR, h["repo"], self.at / file_of(h["repo"]))
                 for h in years[:2]]
        for m in (mock.patch.multiple(plan, OUT=self.at, HISTORIES=self.at,
                                      RUNS_PATH=self.at / "runs.json.gz",
                                      POPULATION_PATH=self.at / "population.json"),
                  mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(material, "spent", return_value=spent),
                  mock.patch.object(W, "RECORD", self.record), mock.patch.object(gates, "WORKERS", 2)):
            m.start()
            self.addCleanup(m.stop)

    def fixed(self, some: list) -> None:
        (self.at / "population.json").write_text(json.dumps({"rehearsed": some[:2], "new": some[2:]}))

    def quiet(self, *args: str) -> str:
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(W.main(list(args)), 0)
        return out.getvalue()

    def test_whole(self):
        for how in ("--dry-run", "--development"):
            self.assertNotIn("made/up6", self.quiet(how))
            self.assertFalse(self.record.exists())
        self.quiet()
        raw = self.record.read_text()
        self.assertNotRegex(raw, r"/[ab]/|c\.md|@[a-z]")               # no path and no owner
        got = json.loads(raw)
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual([x["case"] for x in got["lists"]], ["made/up6", "made/up8"])
        now, then = score.committed()
        for part, reads in ((got, now), (got["development"], then)):
            for x in again(self, part, reads):
                for name, p in x.played.items():
                    self.assertEqual([len(r) for r in p.right], [W.copies(name)] * 3)
                    self.assertLessEqual(p.silent + p.wrong, p.questions)
                    self.assertLessEqual(p.wrong_yes, p.wrong)
                    self.assertLessEqual(p.mended + p.misled, p.notices)
                    who = W.REVIEWERS[name]
                    if W.NOTHING not in (who.there, who.then):
                        self.assertEqual(p.silent, 0)
                    if {who.there, who.then} <= {W.TRUE, W.NOTHING}:
                        self.assertEqual(p.wrong, 0)

    def test_another_run_and_another_history_are_gates_that_fail(self):
        lists, runs = score.unpacked((self.at / "runs.json.gz").read_bytes())
        mine = next(r for r in runs if (r["program"], r["reviewer"], r["draw"], r["copy"])
                    == (play.ASKS, play.FAILS, 1, 2))
        (self.at / "runs.json.gz").write_bytes(score.packed(
            lists, [r | {"silent": r["silent"] + 1} if r is mine else r for r in runs]))
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            self.quiet()
        (self.at / "runs.json.gz").write_bytes(score.packed(lists, runs))
        self.fixed([*self.rows[:3], [*self.rows[3][:-1], "another"]])
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            self.quiet()
        self.assertFalse(self.record.exists())

    def test_without_a_history_or_the_signature_it_refuses(self):
        with mock.patch.object(W, "one", side_effect=AssertionError):
            (self.at / file_of("made/up8")).unlink()
            with self.assertRaisesRegex(SystemExit, "1 of 4 histories are not here"):
                W.main([])
            with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                    mock.patch.object(score, "committed", side_effect=AssertionError):
                with self.assertRaisesRegex(SystemExit, "unsigned"):
                    W.main([])


def again(case: unittest.TestCase, part: dict, reads: list[rows.Read]) -> list[W.List]:
    """The clauses and the readings, from the record and the stage's runs alone."""
    by = {r.case: r for r in reads}
    lists = [W.back(x, by[x["case"]]) for x in part["lists"]]
    case.assertEqual(len(lists), len(reads))
    for what, want in ((list(map(W.kept_as, lists)), part["lists"]),
                       (W.plain(W.clauses(lists)), part["expectation"]),
                       (W.plain(W.tables(lists)), part["readings"]),
                       (W.turning(lists), part["turns_without"])):
        case.assertEqual(json.loads(json.dumps(what)), want)
    return lists


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", W.__doc__)
        self.assertEqual(str(W.RECORD), "results_real_asking/failures.json")
        self.assertEqual([c["clause"] for c in W.clauses([])], CLAUSES)
        for name in CLAUSES:
            self.assertRegex(W.__doc__, rf"(?m)^ +{name}\. ")

    @unittest.skipUnless((REPO / W.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got = json.loads((REPO / W.RECORD).read_text())
        now, then = score.committed(REPO / plan.RUNS_PATH)
        again(self, got, now)
        again(self, got["development"], then)
        for part, reads in ((got, now), (got["development"], then)):
            by = {r.case: r for r in reads}
            for x in part["lists"]:                       # the two signed, as the stage left them
                for name in W.SIGNED:
                    self.assertEqual(W.right(W.back(x, by[x["case"]]), name),
                                     by[x["case"]].right(Arm(play.ASKS, name)))


if __name__ == "__main__":
    unittest.main()
