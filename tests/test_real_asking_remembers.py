"""
`real_asking/remembers.py` — whoever replies by an older list, a POST-RUN reading of
`PLAN_REAL_ASKING.md`.

WHAT IS PINNED HERE, AND WHY.
  * Which older list somebody goes by, over years made up: the last where the file was not yet that
    owner's, or the one of so many arrivals before, and the one in force where there is none.
  * What each reviewer says, and that the two beside each are wrong as often and file by file: one
    either way, and the other at a yes alone.
  * What is counted of a run, by hand: the complaints misled whole, and whether an answer that was
    not right left files out, took others or both.
  * The clauses at their edges, that none holds over nothing, and the lists one turns on.
  * The gates: a run that is not the stage's and a history that is another, each refused.
  * That it says it is POST-RUN, refuses unsigned or without the histories before it plays,
    writes nothing in a dry run, writes no path and no owner, and that its record gives its
    clauses back with no history at hand.

**No test here opens a history of the drafter's, and none pins a figure.** They live in
`results_real_asking/remembers.json` and in the FINDINGS.
"""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from real_asking import gates, material, plan, play, rows, score
from real_asking import remembers as M
from real_asking.play import Arm
from real_drift.fetch import file_of
from real_drift.material import row
from real_model import loop
from tests.test_real_asking import a_year, write

REPO = Path(__file__).resolve().parent.parent
CLAUSES = [f"M{k}" for k in range(1, 12)]
SIGNED = {"passes": True, "what": "", "found": 1, "unsigned": 0}


def notice(j: int, k: int, owner: tuple = ("@a",)) -> loop.Notice:
    return loop.Notice(j, k, owner, 0, 0)


class TestTheOlderList(unittest.TestCase):

    def test_over_years_made_up(self):
        old = late = same = 0
        for seed in range(12):
            opened = material.Opened(a_year(seed))
            lists, arrivals = M.Lists(opened), opened.year.arrivals
            for j, a in enumerate(arrivals):
                n = notice(j, opened.bits[j], a.owner)
                self.assertEqual(lists.owned(a.version, a.owner), opened.knows.owned(j, a.owner))
                v = lists.remembered(n, None)
                theirs = [bool(lists.owned(u, a.owner) >> n.k & 1) for u in range(a.version + 1)]
                if all(theirs):
                    self.assertEqual(v, a.version)
                    same += 1
                else:
                    self.assertEqual((theirs[v], all(theirs[v + 1:])), (False, True))
                    old += 1
                self.assertEqual(lists.remembered(n, 25), arrivals[max(0, j - 25)].version)
                late += lists.remembered(n, 25) < a.version
        self.assertTrue(old and late and same)


class TestTheReviewers(unittest.TestCase):
    """A file each: 0 and 2 are that owner's today, and 1 and 2 were by the older list."""
    NOW, THEN = 0b0101, 0b0110

    def person(self, name: str, rate: F = F(0), copy: int = 0) -> M.Person:
        knows = mock.Mock()
        knows.owned.return_value = self.NOW
        lists = SimpleNamespace(owned=lambda v, who: self.NOW if v == 7 else self.THEN,
                                remembered=lambda n, late: 3,
                                arrivals=[SimpleNamespace(version=7)] * 5000)
        return M.Person(SimpleNamespace(knows=knows), lists, name, ("o/r", 0, copy), rate)

    def at(self, name: str, who: float, u: float, rate: F = F(0)) -> list:
        with mock.patch.object(play, "lot", side_effect=lambda c, d, r, j, file:
                               who if file == M.WHO else u):
            says = self.person(name, rate).of(notice(4, 0))
            return [says(k) for k in range(4)]

    def test_what_each_says(self):
        now, then = ([bool(x >> k & 1) for k in range(4)] for x in (self.NOW, self.THEN))
        nothing, other, no = [None] * 4, [not x for x in now], [False] * 4
        for name, share in ((M.SIXTH, 1 / 6), (M.THIRD, 1 / 3), (M.SIXTH_SILENT, 1 / 6)):
            self.assertEqual(self.at(name, share - .001, .9), then, name)
            self.assertEqual(self.at(name, share + .001, .9), now, name)
        for name in (M.ALWAYS, M.LATE_25, M.LATE_100):
            self.assertEqual(self.at(name, .999, .9), then, name)
        self.assertEqual([self.at(M.SIXTH_SILENT, .1, u) for u in (.2499, .25)], [nothing, then])
        r = F(1, 5)
        for name in M.BESIDE:
            quiet = M.REVIEWERS[name].silent
            edge = float(quiet + (1 - quiet) * r)
            for how, wrong in ((M.EITHER, other), (M.NOES, no)):
                got = [self.at(M.scattered(name, how), 0, u, r) for u in (edge - .001, edge + .001)]
                self.assertEqual(got, [wrong, now], (name, how))
            self.assertEqual(self.at(M.scattered(name), 0, 0, r), nothing if quiet else other)

    def test_what_is_counted_of_them(self):
        p = self.person(M.ALWAYS)
        for j, files in ((1, (0, 1, 2)), (2, (2, 3)), (3, (0, 1)), (4, ())):
            says = p.of(notice(j, 0))
            for k in files:
                says(k)
        self.assertEqual((p.wrong, p.yes, p.due, p.silent), (4, 2, 4, 0))
        self.assertEqual(p.by, {1: [True, True, False], 2: [False, False], 3: [True, True]})
        self.assertEqual(len(p.about), 7)

    def test_as_often_and_apart(self):
        rate = F(1, 5)
        for how, of in ((M.EITHER, lambda j: True), (M.NOES, lambda j: j % 2 == 0)):
            p = self.person(M.scattered(M.THIRD, how), rate)
            for j in range(4000):
                p.of(notice(j, 0))(j % 2)                    # a file of theirs, and one that is not
            self.assertAlmostEqual(p.wrong / sum(map(of, range(4000))), .2, delta=.03)
            self.assertEqual(p.yes > 0, how == M.EITHER)

    def test_how_often_they_have_to_be(self):
        runs = [(0, c, "0", tuple({"questions": 50, "silent": 10, "wrong": 6, "due": 12}.get(k, 0)
                                  for k in M.COUNTS)) for c in range(3)]
        self.assertEqual((M.rate_of(runs, M.EITHER), M.rate_of(runs, M.NOES)), (F(6, 40), F(6, 12)))
        none = [(0, 0, "0", (0,) * len(M.COUNTS))]
        self.assertEqual((M.rate_of(none, M.EITHER), M.rate_of(none, M.NOES)), (0, 0))

    def test_what_an_answer_left_out_and_took(self):
        opened = SimpleNamespace(force=SimpleNamespace(region=lambda j: 0b00111))
        log = [play.Asked(SimpleNamespace(n=notice(0, 0), free=0b11101), 0, after, "")
               for after in (0b00101, 0b00001, 0b01101, 0b11001, 0b01001)]
        self.assertEqual(M.shapes(opened, log), (1, 1, 2))   # of what it was free to move


def made(case: str = "o/x", right: dict[str, int] | None = None, best: int = 500,
         climbs: int = 400, **counts: dict[str, int]) -> M.List:
    """A list of a thousand arrivals after the first quarter, where every draw and copy agree. With
    each reviewer the program decides 600 right, or what `right` says. `counts` gives a count a run
    by reviewer, and it is zero elsewhere."""
    def played(name: str) -> M.Played:
        times = 3 * M.copies(name)
        return M.Played(tuple((((right or {}).get(name, 600)),) * M.copies(name) for _ in plan.DRAWS),
                        *(times * counts.get(k, {}).get(name, 0) for k in M.COUNTS))
    return M.List(case, 1000, {name: played(name) for name in M.REVIEWERS}, F(best, 1000),
                  F(climbs, 1000), F(450, 1000))


def holds(*lists: M.List) -> dict[str, bool]:
    return {c["clause"]: c["holds"] for c in M.clauses(lists)}


E, N = M.scattered(M.THIRD), M.scattered(M.THIRD, M.NOES)


class TestTheClauses(unittest.TestCase):

    def test_above_every_free_rule_on_half(self):
        for clause, name, fewer in (("M1", M.SIXTH, False), ("M2", M.SIXTH_SILENT, False),
                                    ("M10", M.LATE_100, True)):
            up, level = made(right={name: 501}), made(right={name: 500})
            self.assertEqual(holds(up, level)[clause], not fewer, clause)
            self.assertEqual(holds(up, level, level)[clause], fewer, clause)

    def test_beside_as_many_scattered(self):
        for clause, name, need, of in (("M3", E, 2, 3), ("M6", N, 3, 5)):
            higher, same = made(right={name: 599}), made()
            self.assertTrue(holds(*[higher] * need, *[same] * (of - need))[clause], clause)
            self.assertFalse(holds(*[higher] * (need - 1), *[same] * (of - need + 1))[clause], clause)

    def test_what_they_cost_together(self):
        for lost, want in ((20, True), (19, False)):
            self.assertEqual(holds(made(right={M.THIRD: 590, E: 600 - lost}))["M4"], want)
        self.assertFalse(holds(made(right={M.THIRD: 610}))["M4"])       # nothing is lost
        for noes, want in ((580, True), (579, False)):                  # half of the forty between
            self.assertEqual(holds(made(right={M.THIRD: 600, E: 560, N: noes}))["M5"], want)
        self.assertFalse(holds(made(right={M.THIRD: 590, E: 600, N: 610}))["M5"])

    def test_too_little_and_too_much(self):
        for little, much, want in ((6, 5, True), (5, 5, False), (6, 6, False), (6, 4, True)):
            x = made(too_little={M.THIRD: little, M.KNOWS: 5}, too_much={M.THIRD: much, M.KNOWS: 5})
            self.assertEqual(holds(x)["M7"], want, (little, much))

    def test_on_more_lists(self):
        self.assertTrue(holds(made(right={E: 500}), made())["M8"])
        self.assertFalse(holds(made(right={E: 500}), made(right={M.THIRD: 500}))["M8"])

    def test_what_a_wrong_reply_costs(self):
        wrong = {M.THIRD: 10, M.LATE_25: 20}
        for late, want in ((579, True), (580, False)):                  # 1 a reply, and 1.05 or 1
            x = made(right={M.THIRD: 590, M.LATE_25: late}, wrong=wrong)
            self.assertEqual(M.a_wrong_reply([x], M.THIRD), 1)
            self.assertEqual(holds(x)["M9"], want)
        self.assertFalse(holds(made())["M9"])                           # nobody was wrong

    def test_below_the_rule_it_takes_over_from(self):
        down, level = made(right={M.ALWAYS: 399}), made(right={M.ALWAYS: 400})
        self.assertTrue(holds(down, down, level)["M11"])
        self.assertFalse(holds(down, level)["M11"])

    def test_over_nothing_none_holds(self):
        self.assertEqual(holds(), dict.fromkeys(CLAUSES, False))
        self.assertEqual(M.tables([]), {})

    def test_the_lists_one_turns_on(self):
        lists = [made("o/up", right={M.SIXTH: 501}), made("o/down", right={M.SIXTH: 500})]
        self.assertEqual(M.turning(lists)["M1"], ["o/up"])

    def test_the_readings(self):
        x = made(right={E: 570}, questions={M.SIXTH_SILENT: 50}, silent={M.SIXTH_SILENT: 10},
                 wrong={M.SIXTH_SILENT: 6})
        got = M.tables([x, x])
        self.assertEqual(got["over_as_many"][M.THIRD][M.EITHER],
                         {"lists": {"above": 2, "level": 0, "below": 0}, "over": F(3, 100),
                          "arrivals": 60})
        self.assertEqual(got["reviewers"][M.SIXTH_SILENT]["wrong_part"], F(6, 40))
        self.assertEqual(got["above_by_copy"][M.ALWAYS], [2, 2, 2])
        self.assertEqual([x["M1"] for x in got["clauses_by_copy"]], [True] * 3)


class TestTheReading(unittest.TestCase):
    """Whole, over histories made up: two rehearsed and two of the rows'."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.at_ = Path(d.name)
        self.record = self.at_ / "remembers.json"
        years = [a_year(k, 210) for k in (1, 3, 6, 8)]
        for h in years:
            write(self.at_ / file_of(h["repo"]), h)
        groups = [material.OF_A_YEAR] * 2 + [material.NEW] * 2
        lists, runs = [], []
        for h, group in zip(years, groups):
            opened = material.Opened(h)
            lists.append(material.counted(opened, group, (9,) * 3))
            runs += play.played(opened)
        (self.at_ / "runs.json.gz").write_bytes(score.packed(lists, runs))
        self.rows = [row(h) for h in years]
        self.fixed(self.rows)
        spent = [material.Case(material.OF_A_YEAR, h["repo"], self.at_ / file_of(h["repo"]))
                 for h in years[:2]]
        for m in (mock.patch.multiple(plan, OUT=self.at_, HISTORIES=self.at_,
                                      RUNS_PATH=self.at_ / "runs.json.gz",
                                      POPULATION_PATH=self.at_ / "population.json"),
                  mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(material, "spent", return_value=spent),
                  mock.patch.object(M, "RECORD", self.record), mock.patch.object(gates, "WORKERS", 2)):
            m.start()
            self.addCleanup(m.stop)

    def fixed(self, some: list) -> None:
        (self.at_ / "population.json").write_text(json.dumps({"rehearsed": some[:2], "new": some[2:]}))

    def quiet(self, *args: str) -> str:
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(M.main(list(args)), 0)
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
                    self.assertEqual([len(r) for r in p.right], [M.copies(name)] * 3)
                    self.assertLessEqual(p.silent + p.wrong, p.questions)
                    self.assertLessEqual(p.too_little + p.too_much + p.across, p.notices)
                    if name in M.SIGNED:
                        continue
                    self.assertLessEqual(p.all_wrong, p.misled_at)
                    self.assertLessEqual(p.misled_at, p.wrong)
                    self.assertEqual(p.silent > 0, name.startswith(M.SIXTH_SILENT))
                    if name.endswith(M.NOES):
                        self.assertEqual(p.wrong_yes, 0)

    def test_another_run_and_another_history_are_gates_that_fail(self):
        lists, runs = score.unpacked((self.at_ / "runs.json.gz").read_bytes())
        mine = next(r for r in runs if (r["program"], r["reviewer"], r["draw"], r["copy"])
                    == (play.ASKS, play.FAILS, 1, 2))
        (self.at_ / "runs.json.gz").write_bytes(score.packed(
            lists, [r | {"wrong": r["wrong"] + 1} if r is mine else r for r in runs]))
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            self.quiet("--dry-run")
        (self.at_ / "runs.json.gz").write_bytes(score.packed(lists, runs))
        self.fixed([*self.rows[:3], [*self.rows[3][:-1], "another"]])
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            self.quiet()
        self.assertFalse(self.record.exists())

    def test_without_a_history_or_the_signature_it_refuses(self):
        with mock.patch.object(M, "one", side_effect=AssertionError):
            (self.at_ / file_of("made/up8")).unlink()
            with self.assertRaisesRegex(SystemExit, "1 of 4 histories are not here"):
                M.main([])
            with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                    mock.patch.object(score, "committed", side_effect=AssertionError):
                with self.assertRaisesRegex(SystemExit, "unsigned"):
                    M.main([])


def again(case: unittest.TestCase, part: dict, reads: list[rows.Read]) -> list[M.List]:
    """The clauses and the readings, from the record and the stage's runs alone."""
    by = {r.case: r for r in reads}
    lists = [M.back(x, by[x["case"]]) for x in part["lists"]]
    case.assertEqual(len(lists), len(reads))
    for what, want in ((list(map(M.failures.kept_as, lists)), part["lists"]),
                       (M.plain(M.clauses(lists)), part["expectation"]),
                       (M.plain(M.tables(lists)), part["readings"]),
                       (M.turning(lists), part["turns_without"])):
        case.assertEqual(json.loads(json.dumps(what)), want)
    return lists


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", M.__doc__)
        self.assertEqual(str(M.RECORD), "results_real_asking/remembers.json")
        self.assertEqual([c["clause"] for c in M.clauses([])], CLAUSES)
        for name in CLAUSES:
            self.assertRegex(M.__doc__, rf"(?m)^ +{name}\. ")

    def test_every_reviewer_is_played_once(self):
        played = [*(x for part in M.PARTS for x in part),
                  *(M.scattered(x, how) for x in M.BESIDE for how in (M.EITHER, M.NOES))]
        self.assertEqual(sorted(played), sorted(M.REVIEWERS))
        self.assertEqual(M.PARTS[0][:2], M.SIGNED)                       # what a dry run plays

    @unittest.skipUnless((REPO / M.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got = json.loads((REPO / M.RECORD).read_text())
        now, then = score.committed(REPO / plan.RUNS_PATH)
        for part, reads in ((got, now), (got["development"], then)):
            by = {r.case: r for r in reads}
            for x in again(self, part, reads):            # the two signed, as the stage left them
                for name in M.SIGNED:
                    self.assertEqual(M.right(x, name), by[x.case].right(Arm(play.ASKS, name)))


if __name__ == "__main__":
    unittest.main()
