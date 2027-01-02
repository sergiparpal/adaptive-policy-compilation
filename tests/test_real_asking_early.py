"""
`real_asking/early.py` — whether the complaints of a list's first quarter say where asking pays, a
POST-RUN reading of `PLAN_REAL_ASKING.md`.

WHAT IS PINNED HERE, AND WHY.
  * What the signal is, by hand: the complaints doubled, over the first quarter, by the median draw or
    by one; and that a list on the line is marked.
  * What a list brings, from runs made by hand: nothing of the first quarter is in its lead, and the
    signal reads nothing after it.
  * How often asking pays, the order a signal gives, and what a question is worth.
  * The nine clauses at their edges, that none holds over nothing, and the lists one turns on.
  * The gates: complaints that are not the record's, and a lead or a count that is not the stage's, each
    refused alone.
  * That it says it is POST-RUN, refuses unsigned before it reads, writes nothing in a dry run nor with
    the development lists, and that its record gives its clauses back.

**No test here pins a figure.** They live in `results_real_asking/early.json` and in the FINDINGS.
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

from real_asking import early as E
from real_asking import play, plan, rows, score
from real_asking.play import Arm
from real_drift import material as RM

REPO = Path(__file__).resolve().parent.parent
CLAUSES = [f"P{k}" for k in range(1, 10)]
SIGNED = {"passes": True, "what": "", "found": 1, "unsigned": 0}


def made(case: str = "o/x", heard: int | tuple = 50, fails: F | int = 10, knows: F | int = 10,
         pair: int = 10, questions: int = 10, arrivals: int = 4000, files: int = 1, lines: int = 1,
         group: str = "one") -> E.List:
    """A list of a thousand arrivals in its first quarter: 50 complaints put it on the line. Its leads
    are in thousandths."""
    return E.List(case, group, arrivals, files, lines, heard if isinstance(heard, tuple) else (heard,) * 3,
                  {play.KNOWS: F(knows, 1000), play.FAILS: F(fails, 1000)},
                  {play.PAIR: F(pair), play.CLIMBS: F(pair), play.CHECKS: F(pair), play.HEARS_ALL: F(pair)},
                  F(questions))


def clause(name: str, *lists: E.List) -> bool:
    return {c["clause"]: c["holds"] for c in E.clauses(lists)}[name]


class TestTheSignal(unittest.TestCase):

    def test_the_complaints_doubled_over_the_quarter(self):
        x = made(heard=(40, 60, 45))
        self.assertEqual([x.wrong(), *map(x.wrong, range(3))],
                         [F(9, 100), F(8, 100), F(12, 100), F(9, 100)])
        self.assertEqual(made(heard=3, arrivals=223).wrong(), F(6, 55))       # the quarter is whole

    def test_on_the_line_is_marked(self):
        on, under = made("o/on", 50), made("o/under", 49)
        self.assertEqual((E.marked([on, under]), E.others([on, under])), ([on], [under]))
        one = made(heard=(49, 49, 50))
        self.assertEqual([E.marked([one], draw=d) for d in (None, 0, 2)], [[], [], [one]])
        self.assertEqual(E.marked([under], F(3, 40)), [under])


def read(case: str = "o/r", group: str = "new", right: dict[Arm, str] | None = None,
         notices: tuple = (1, 1, 1), replies: int = 4) -> rows.Read:
    """Eight arrivals, two of them the first quarter. Every program decides the first four right, but
    for what `right` says of it."""
    def bits(a: Arm) -> str:
        return format(int((right or {}).get(a, "11110000"), 2), "x")
    return rows.Read(
        {"case": case, "group": group, "arrivals": 8, "files": 5, "lines": 3, "notices": list(notices),
         "nobody": "0"},
        [{"program": a.program, "reviewer": a.reviewer, "draw": d, "copy": c, "right": bits(a),
          "met": "0", "notices": 1, "replies": replies}
         for a in rows.ARMS for d in plan.DRAWS
         for c in range(plan.REVIEWERS if a.reviewer == play.FAILS else 1)])


class TestWhatAListBrings(unittest.TestCase):

    def test_by_hand(self):
        x = E.a_list(read(right={Arm(play.ASKS, play.FAILS): "00111100",      # four of six, the best two
                                 Arm(play.ASKS, play.KNOWS): "00111110",
                                 Arm(play.PAIR): "00100000", Arm(play.HEARS_ALL): "00111111"}))
        self.assertEqual(x.lead, {play.FAILS: F(2, 6), play.KNOWS: F(3, 6)})
        self.assertEqual({k: x.over[k] for k in (play.PAIR, play.CLIMBS, play.HEARS_ALL)},
                         {play.PAIR: 3, play.CLIMBS: 2, play.HEARS_ALL: -2})
        self.assertEqual((x.questions, x.arrivals, x.files, x.lines, x.heard), (4, 8, 5, 3, (1, 1, 1)))

    def test_the_first_quarter_is_in_no_lead(self):
        a = Arm(play.ASKS, play.FAILS)
        self.assertEqual(E.a_list(read(right={a: "00111100"})).lead, E.a_list(read(right={a: "11111100"})).lead)

    def test_the_complaints_again_read_that_quarter_alone(self):
        for right, want in (("01110000", 1), ("00111111", 2), ("11000000", 0)):
            with mock.patch.object(RM, "heard", return_value=[True] * 8):
                self.assertEqual(E.heard_again(read(right={Arm(play.CLIMBS): right})), [want] * 3)
        with mock.patch.object(RM, "heard", side_effect=lambda c, d, n: [d == 1] * n):
            self.assertEqual(E.heard_again(read(right={Arm(play.CLIMBS): "00111111"})), [0, 2, 0])


class TestWhatIsCounted(unittest.TestCase):

    def test_how_often_and_the_gap(self):
        some = [made(fails=1), made(fails=0), made(heard=0, fails=1), *[made(heard=0, fails=0)] * 3]
        self.assertEqual((E.how_often(some), E.gap(some)), (F(1, 3), F(1, 4)))
        self.assertIsNone(E.gap(some[:2]))
        self.assertIsNone(E.how_often([]))

    def test_the_order(self):
        some = [made(heard=3, fails=1), made(heard=2, fails=1), made(heard=2, fails=0), made(heard=1, fails=-1)]
        self.assertEqual(E.order(some, E.share), F(7, 8))
        self.assertIsNone(E.order(some[:2], E.share))

    def test_what_a_question_is_worth(self):
        self.assertEqual(E.a_question([made(pair=9, questions=10), made(pair=-3, questions=20)]), F(1, 5))
        self.assertIsNone(E.a_question([made(questions=0)]))


class TestTheClauses(unittest.TestCase):

    def test_the_order_and_no_size(self):
        up, down = made(heard=60, fails=1, files=2), made(heard=40, fails=0)
        wrong = made(heard=70, fails=0)
        self.assertTrue(clause("P1", up, down, down, down, wrong, wrong))      # three pairs in five
        self.assertFalse(clause("P1", up, down, wrong))
        self.assertFalse(clause("P8", up, down))                               # the files do as well
        self.assertTrue(clause("P8", up._replace(files=1), down))

    def test_the_gaps(self):
        yes, no = made(fails=1, knows=1), made(fails=0, knows=0)
        y, n = (x._replace(heard=(0,) * 3) for x in (yes, no))
        self.assertTrue(clause("P2", yes, yes, yes, no, no, y, y, n, n, n))    # 3/5 and 2/5
        self.assertFalse(clause("P2", yes, no, y, n))
        self.assertTrue(clause("P7", yes, yes, yes, no, no, y, n))             # 3/5 and 1/2
        self.assertFalse(clause("P7", yes, no, y, n))
        self.assertTrue(clause("P9", yes, n))
        self.assertFalse(clause("P9", yes, n, n._replace(heard=(0, 0, 60)), n._replace(heard=(0, 0, 60)),
                                y._replace(heard=(0, 0, 49))))

    def test_the_typical_lists(self):
        for lead, want in ((5, True), (F(49, 10), False)):
            self.assertEqual(clause("P3", made(fails=lead), made(heard=0)), want)
        for lead, want in ((0, True), (1, False)):
            self.assertEqual(clause("P4", made(), made(heard=0, fails=lead)), want)

    def test_a_question_and_what_is_kept(self):
        here = made(pair=9, questions=30)
        for there, want in ((1, True), (2, False), (-5, True)):               # 0.3 for 0.1, 0.2 and less
            self.assertEqual(clause("P5", here, made(heard=0, pair=there, questions=10)), want)
        self.assertFalse(clause("P5", made(pair=0), made(heard=0, pair=-5)))
        for pair, questions, want in ((1, 10, True), (2, 10, False), (1, 9, False), (-20, 10, False)):
            self.assertEqual(clause("P6", here, made(heard=0, pair=pair, questions=questions)), want)

    def test_over_nothing_none_holds(self):
        self.assertEqual({c["clause"]: c["holds"] for c in E.clauses([])}, dict.fromkeys(CLAUSES, False))
        self.assertEqual(E.tables([])["in_thirds"], [])

    def test_the_lists_one_turns_on(self):
        self.assertEqual(E.turning([made("o/a", fails=4), made("o/b", fails=6), made("o/c", heard=0)])["P3"],
                         ["o/b"])

    def test_the_cuts_take_each_list_once(self):
        some = [made(f"o/{k}", heard=k * 10, group="ab"[k % 2]) for k in range(7)]
        got = E.tables(some)
        self.assertEqual([x["lists"] for x in got["in_thirds"]], [2, 2, 3])
        halves = got["in_halves_by_complaints"]
        self.assertEqual((halves["middle"], halves["fewer"]["lists"], halves["as_many_or_more"]["lists"]),
                         (30, 3, 4))
        self.assertEqual({k: v["marked"]["lists"] + v["others"]["lists"] for k, v in got["by_group"].items()},
                         {"a": 4, "b": 3})


class TestTheReading(unittest.TestCase):
    """Whole, over runs made by hand: two lists of the rows and three rehearsed."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.at = Path(d.name)
        self.record = self.at / "early.json"
        asks = Arm(play.ASKS, play.FAILS)
        self.now = [read("o/a", right={asks: "00111100", Arm(play.CLIMBS): "01110000"}),
                    read("o/b", notices=(0, 0, 0))]
        self.then = [read(f"o/{k}", "old", {asks: bits}, (0, 0, 0))
                     for k, bits in (("c", "00111110"), ("d", "00100000"), ("e", "00111100"))]
        self.scored(rehearsed=2)
        for m in (mock.patch.object(plan, "OUT", self.at), mock.patch.object(E, "RECORD", self.record),
                  mock.patch.object(plan, "RUNS_PATH", self.at / "runs.json.gz"),
                  mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(RM, "heard", side_effect=lambda c, d, n: [True] * n),
                  mock.patch.object(score, "committed", side_effect=lambda: (self.now, self.then))):
            m.start()
            self.addCleanup(m.stop)

    def scored(self, rehearsed: int, lead: float = .333333) -> None:
        (self.at / "score.json").write_text(json.dumps({
            "by_list": {"columns": ["case", "AK-a", "AK-d"], "lists": [["o/a", 0.0, lead], ["o/b", 0.0, 0.0]]},
            "readings": {"the_rehearsal": {"rows": {"AK-a": {"lists": 0}, "AK-d": {"lists": rehearsed}}}}}))

    def quiet(self, *args: str) -> str:
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(E.main(list(args)), 0)
        return out.getvalue()

    def refused(self) -> None:
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            self.quiet()
        self.assertFalse(self.record.exists())

    def test_whole(self):
        for how in ("--dry-run", "--development"):
            self.assertNotRegex(self.quiet(how), "o/[cde]")
            self.assertFalse(self.record.exists())
        self.quiet()
        got = json.loads(self.record.read_text())
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual([x["case"] for x in got["lists"]], ["o/c", "o/d", "o/e"])
        again(self, got)
        again(self, got["development"])

    def test_each_gate_fails_alone(self):
        self.scored(rehearsed=3)
        self.refused()
        self.scored(rehearsed=2, lead=.3)
        self.refused()
        self.scored(rehearsed=2)
        self.then[1] = read("o/d", "old", {Arm(play.ASKS, play.FAILS): "00100000"}, (0, 1, 0))
        self.refused()

    def test_unsigned_it_refuses_before_it_reads(self):
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(score, "committed", side_effect=AssertionError):
            with self.assertRaisesRegex(SystemExit, "unsigned"):
                E.main([])


def back(x: dict) -> E.List:
    f = lambda some: {k: F(v["exact"]) for k, v in some.items()}            # noqa: E731
    return E.List(x["case"], x["group"], x["arrivals"], x["files"], x["lines"], tuple(x["heard"]),
                  f(x["lead"]), f(x["over"]), F(x["questions"]["exact"]))


def again(case: unittest.TestCase, part: dict) -> list[E.List]:
    """The clauses and the readings, from the record alone."""
    lists = [back(x) for x in part["lists"]]
    for what, want in ((E.plain([E.kept(x) for x in lists]), part["lists"]),
                       (E.plain(E.clauses(lists)), part["expectation"]),
                       (E.plain(E.tables(lists)), part["readings"]), (E.turning(lists), part["turns_without"])):
        case.assertEqual(json.loads(json.dumps(what)), want)
    return lists


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", E.__doc__)
        self.assertEqual(str(E.RECORD), "results_real_asking/early.json")
        self.assertEqual([c["clause"] for c in E.clauses([])], CLAUSES)
        for name in CLAUSES:
            self.assertRegex(E.__doc__, rf"(?m)^ +{name}\. ")

    @unittest.skipUnless((REPO / E.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_runs(self):
        got = json.loads((REPO / E.RECORD).read_text())
        now, then = score.committed(REPO / plan.RUNS_PATH)
        for part, reads in ((got, then), (got["development"], now)):
            self.assertEqual(again(self, part), [E.a_list(r) for r in reads])


if __name__ == "__main__":
    unittest.main()
