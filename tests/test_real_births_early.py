"""
`real_births/early.py` — whether the lists with room can be told early, where every
program started from nothing, a POST-RUN reading of `PLAN_REAL_BIRTHS.md`'s runs.

WHAT IS PINNED HERE, AND WHY.
  * What a notice, a repeat and a named owner are, on runs made up for it, and that none
    of them counts an arrival the moment has not reached.
  * That a moment and the room after it share no arrival, that the room is over the free
    program the reference is least above, and that a moment that leaves less than it took
    is not read.
  * The flag at its line, and what it takes, leaves and holds.
  * The order a signal gives: a tie for half, and nothing where one side is empty.
  * The ten clauses at their edges, and that a share over nothing fails.
  * The draw of the development third: a third, by name, the same whatever the order of
    the lists.
  * The gates: a history that is another, a run whose notices are not the channel's, a room
    that is not the stage's and a draw that is another, each refused.
  * That it says it is POST-RUN, refuses unsigned before it reads, writes nothing in a dry
    run, prints nothing of the lists set apart where it prints the development's, and that
    its record gives its clauses back with no history at hand.

**No test here opens a history of the drafter's, and none pins a figure.** They live in
`results_real_births/early.json` and in the FINDINGS.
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

from real_births import early as E
from real_births import gates, material, plan, play, rows, score
from real_births.plan import FOLDER, FREE, LINE, REFERENCE, SHORTEST
from tests.test_real_births import a_year, counted, write

REPO = Path(__file__).resolve().parent.parent
CLAUSES = [f"Q{k}" for k in range(1, 11)]


def made(case: str = "o/x", n: int = 800, notices: int = 0, repeats: int = 0, room: F | int = 0,
         over_line: F | int | None = None, so_far: F | int = 0, rules: int = 10,
         half: dict | None = None, eighth: dict | None = None) -> E.List:
    """A list whose three draws agree. Of 800 arrivals the quarter is 200, so 10 notices
    say that one arrival in ten was wrong."""
    def one(came: int, notices: int, repeats: int, room: F | int, over_line: F | int | None = None,
            so_far: F | int = 0) -> E.Then:
        return E.Then(came, F(room), F(room if over_line is None else over_line), LINE, F(so_far),
                      F(so_far), {a: [notices] * 3 for a in E.COUNTED}, [notices // 2] * 3,
                      [repeats] * 3, [notices - repeats] * 3)
    here = dict(notices=notices, repeats=repeats, room=room, over_line=over_line, so_far=so_far)
    return E.List(case, n, rules, F(room), F(room), {
        E.EIGHTH: one(n // 8, **here | (eighth or {})), E.QUARTER: one(n // 4, **here),
        E.HALF: one(n // 2, **here | {"repeats": 2 * repeats} | (half or {}))})


def a_run(n: int, wrong: dict[str, list[int]], case: str = "o/x") -> rows.Read:
    """A list whose programs get wrong the arrivals they are given."""
    out = []
    for a in plan.PLAYED:
        mask = sum(1 << (n - 1 - j) for j in range(n) if j not in wrong.get(a, []))
        out += [{"case": case, "draw": d, "program": a, "right": format(mask, "x"), "rules": 1,
                 "notices": 0, "last_right": 1, "did": {}} for d in plan.DRAWS]
    return rows.Read(counted(case, n), out)


def everyone(but: dict[str, list[int]], wrong: list[int]) -> dict[str, list[int]]:
    """Every free program wrong at the same arrivals, but some."""
    return {a: wrong for a in FREE} | but


class TestWhatIsHeard(unittest.TestCase):

    def test_a_notice_is_a_wrong_arrival_that_somebody_reports(self):
        r = a_run(200, {LINE: [0, 3, 199]})
        with mock.patch.object(E, "speaking", return_value=[True] * 200):
            self.assertEqual(E.noticed(r, LINE, 0), [0, 3, 199])
            self.assertEqual(E.noticed(r, FOLDER, 0), [])
        with mock.patch.object(E, "speaking", return_value=[False] + [True] * 199):
            self.assertEqual(E.noticed(r, LINE, 0), [3, 199])

    def test_nothing_after_the_moment_is_heard_in_it(self):
        r = a_run(200, everyone({LINE: [10, 24, 25, 49, 50, 99, 100]}, [150, 151, 152])
                  | {REFERENCE: [150]})
        owners = ["a", "b"] * 100
        with mock.patch.object(E, "speaking", return_value=[True] * 200):
            x = E.listed(r, owners)
        self.assertEqual(set(x.at), {E.EIGHTH, E.QUARTER, E.HALF, "100 arrivals"})
        at = {m: (t.came, t.heard[LINE][0], t.repeats[0], t.owners[0], t.late[0])
              for m, t in x.at.items()}
        self.assertEqual(at[E.EIGHTH], (25, 2, 1, 1, 1))        # 10 and 24, both of `a`
        self.assertEqual(at[E.QUARTER], (50, 4, 2, 2, 2))       # and 25 and 49, both of `b`
        self.assertEqual(at[E.HALF], (100, 6, 4, 2, 2))
        self.assertEqual(at[E.HALF], at["100 arrivals"])
        quarter = x.at[E.QUARTER]
        self.assertEqual((quarter.erred, quarter.so_far), (F(4, 50), F(0)))
        self.assertEqual((quarter.over_line, quarter.room), (F(2, 150), F(2, 150)))
        self.assertEqual((x.at[E.HALF].over_line, x.at[E.HALF].room), (F(0), F(0)))
        self.assertEqual((quarter.heard[SHORTEST], quarter.heard[FOLDER]), ([0] * 3, [0] * 3))
        self.assertEqual((x.year, x.year_over_line), (r.room(), r.value(REFERENCE, LINE)))

    def test_the_room_is_over_the_program_it_is_least_above(self):
        r = a_run(200, everyone({SHORTEST: [60], LINE: [60, 70]}, [60, 70, 80]))
        with mock.patch.object(E, "speaking", return_value=[True] * 200):
            t = E.listed(r, ["a"] * 200).at[E.QUARTER]
        self.assertEqual((t.room, t.over_line, t.beside), (F(1, 150), F(2, 150), SHORTEST))

    def test_a_moment_that_leaves_less_than_it_took_is_not_read(self):
        with mock.patch.object(E, "speaking", return_value=[True] * 399):
            x = E.listed(a_run(399, {}), ["a"] * 399)
        self.assertEqual(set(x.at), {E.EIGHTH, E.QUARTER, E.HALF, "100 arrivals"})
        self.assertEqual(E.flagged([x], m="200 arrivals")["lists"], 0)

    def test_the_estimate_doubles_a_channel_that_hears_half(self):
        self.assertEqual(E.estimate(10, 200), F(1, 10))
        x = made(notices=10, repeats=5)
        self.assertEqual((E.heard(LINE)(x, E.QUARTER), E.again(x, E.QUARTER),
                          E.late(x, E.QUARTER)), (F(1, 10), F(1, 20), F(1, 10)))


class TestTheFlag(unittest.TestCase):

    def test_at_its_line(self):
        self.assertEqual((E.ROOM, E.ENOUGH, E.CLOSED), (F(1, 20), F(1, 10), F(1, 20)))
        self.assertEqual(E.flagged([made(notices=10, repeats=10)])["flagged"], 1)
        self.assertEqual(E.flagged([made(notices=99, repeats=9)])["flagged"], 0)
        self.assertEqual(E.flagged([made(notices=5)], E.heard(LINE), E.CLOSED)["flagged"], 1)
        self.assertEqual(E.flagged([made(notices=4)], E.heard(LINE), E.CLOSED)["flagged"], 0)

    def test_what_it_takes_leaves_and_holds(self):
        some = [made("a", repeats=20, room=F(1, 10)), made("b", repeats=20, over_line=F(1, 5)),
                made("c", n=1600, room=F(1, 20)), made("d")]
        got = E.flagged(some)
        self.assertEqual((got["lists"], got["with_room"], got["flagged"], got["left"],
                          got["flagged_with_room"], got["left_with_room"]), (4, 2, 2, 2, 1, 1))
        self.assertEqual((got["right"], got["found"], got["wrongly_left"]), (F(1, 2),) * 3)
        self.assertEqual((got["room_flagged"], got["room_left"]), (F(1, 20), F(1, 40)))
        self.assertEqual((got["over_line_flagged"], got["without_room_but_over_line"]),
                         (F(3, 20), 1))
        self.assertEqual(got["of_the_room"], F(60, 60 + 60))
        self.assertEqual(got["of_the_arrivals"], F(1200, 3000))

    def test_on_nothing(self):
        got = E.flagged([made()])
        self.assertEqual((got["right"], got["found"], got["room_flagged"], got["of_the_room"]),
                         (None,) * 4)
        self.assertIsNone(E.flagged([])["of_the_arrivals"])

    def test_one_draw_hears_what_the_median_does_not(self):
        x = made(room=F(1, 10))
        x.at[E.QUARTER].repeats[:] = [0, 0, 10]
        self.assertEqual(E.flagged([x])["flagged"], 0)
        self.assertEqual([g["flagged_with_room"] for g in E.one_draw([x])], [0, 0, 1])


class TestTheOrder(unittest.TestCase):

    def test_pairs_and_ties(self):
        by_rules = E.SIGNALS["how many rules people wrote the first day"]
        have, lack = made(rules=5, room=1), made(rules=3)
        self.assertEqual(E.order([have, lack], by_rules), 1)
        self.assertEqual(E.order([made(rules=3, room=1), lack], by_rules), F(1, 2))
        self.assertEqual(E.order([made(rules=1, room=1), lack], by_rules), 0)
        self.assertIsNone(E.order([have], by_rules))
        self.assertIsNone(E.order([lack], by_rules))
        self.assertEqual(E.order([made(rules=5, over_line=1), lack], by_rules,
                                 has=E.roomy_over_line), 1)


class TestTheClauses(unittest.TestCase):

    def says(self, some: list[E.List]) -> dict[str, bool]:
        got = E.clauses(some)
        self.assertEqual([c["clause"] for c in got], CLAUSES)
        return {c["clause"]: c["holds"] for c in got}

    def test_a_share_over_nothing_fails(self):
        self.assertEqual(set(self.says([]).values()), {False})
        for some in ([made()], [made(room=1)]):
            self.assertFalse(self.says(some)["Q5"])

    def test_the_flag_at_its_edges(self):
        hit, miss = made(notices=10, repeats=10, room=F(1, 20)), made(notices=10, repeats=10)
        self.assertTrue(self.says([hit, miss])["Q5"])                    # one of two
        self.assertFalse(self.says([hit, miss, miss])["Q5"])
        late = made(room=F(1, 20))
        self.assertTrue(self.says([hit] * 3 + [late])["Q4"])             # three of four
        self.assertFalse(self.says([hit] * 2 + [late])["Q4"])
        self.assertTrue(self.says([hit, late] + [made()] * 4)["Q3"])     # one of five
        self.assertFalse(self.says([hit, late] + [made()] * 3)["Q3"])
        self.assertTrue(self.says([made(notices=5)] * 3 + [made()])["Q2"])
        self.assertFalse(self.says([made(notices=5)] * 2 + [made()])["Q2"])

    def test_the_eighth_alone_reads_the_eighth(self):
        missed = made(eighth={"room": 1})
        self.assertTrue(self.says([missed] + [made()] * 4)["Q7"])
        self.assertFalse(self.says([missed] + [made()] * 3)["Q7"])
        self.assertTrue(self.says([missed] + [made()] * 3)["Q3"])

    def test_the_orders_at_their_edges(self):
        lack = [made(repeats=k, so_far=k, rules=k) for k in (1, 2, 4)]
        self.assertTrue(self.says([made(repeats=3, room=1), *lack])["Q1"])        # two of three
        self.assertFalse(self.says([made(repeats=2, room=1), *lack])["Q1"])
        self.assertTrue(self.says([made(repeats=9, room=1, so_far=9), *lack])["Q8"])
        self.assertFalse(self.says([made(repeats=3, room=1, so_far=9), *lack])["Q8"])
        three = [made(rules=k) for k in (1, 2, 3)]
        self.assertTrue(self.says([made(rules=2, room=1), three[0], three[2]])["Q9"])
        self.assertFalse(self.says([made(rules=9, room=1), *three])["Q9"])
        self.assertFalse(self.says([made(rules=0, room=1), *three])["Q9"])

    def test_waiting_and_the_room_over_line(self):
        knows = made(repeats=5, room=1)
        self.assertTrue(self.says([knows, made()])["Q6"])
        self.assertFalse(self.says([made(repeats=0, room=1, half={"repeats": 9}), made()])["Q6"])
        other = made(repeats=5, over_line=1)                   # another free program has it
        self.assertTrue(self.says([knows, other, made()])["Q10"])
        self.assertFalse(self.says([knows, made()])["Q10"])    # no better


class TestTheDraw(unittest.TestCase):

    def test_a_third_by_name(self):
        some = [mock.Mock(case=f"o/{k}") for k in range(20)]
        development, held = E.parted(some)
        self.assertEqual((len(development), len(held)), (6, 14))
        again = E.parted(some[::-1])
        self.assertEqual({r.case for r in again[0]}, {r.case for r in development})
        self.assertFalse({r.case for r in development} & {r.case for r in held})

    @unittest.skipUnless((REPO / plan.RUNS_PATH).exists(), "the stage has not run")
    def test_the_committed_lists_part_as_pinned(self):
        played, _ = score.committed(REPO / plan.RUNS_PATH)
        self.assertEqual(E.split_of(*E.parted(rows.of_the_rows(played))), E.SPLIT)


class TestTheGates(unittest.TestCase):

    def setUp(self):
        self.h = a_year(4, 240)
        self.case = self.h["repo"]
        c = material.counted(self.h)
        self.r = rows.Read(c, play.played(self.h))
        self.of = {self.case: E.Owned(material.row(self.h), c, [
            a.owner for a in material.Year(self.h).arrivals])}
        self.fixed = {self.case: material.row(self.h)}
        self.values = {self.case: (rows.said(self.r.room()),
                                   rows.said(self.r.value(REFERENCE, LINE)))}
        self.split = dict(E.SPLIT)

    def passes(self) -> list[bool]:
        return [g["passes"] for g in E.checked([self.r], self.of, self.fixed, self.values,
                                               self.split)]

    def test_a_list_as_it_was_played(self):
        self.assertEqual(self.passes(), [True] * 4)

    def test_another_history(self):
        self.fixed[self.case] = material.row(a_year(5, 240))
        self.assertEqual(self.passes(), [False, True, True, True])
        self.of.clear()
        self.assertEqual(self.passes(), [False, True, True, True])

    def test_a_run_whose_notices_are_not_the_channels(self):
        for a in (LINE, SHORTEST, REFERENCE):
            self.r.runs[a, 1]["notices"] += 1
            self.assertEqual(self.passes(), [True, False, True, True])
            self.r.runs[a, 1]["notices"] -= 1

    def test_a_room_that_is_not_the_stages(self):
        h, g = self.values[self.case]
        for other in ((h + .001, g), (h, g + .001)):
            self.values[self.case] = other
            self.assertEqual(self.passes(), [True, True, False, True])
        self.values = {self.case: (h, g), "o/gone": (0, 0)}
        self.assertEqual(self.passes(), [True, True, False, True])

    def test_another_draw(self):
        self.split["development"] += 1
        self.assertEqual(self.passes(), [True, True, True, False])


class TestTheReading(unittest.TestCase):

    def test_a_list_comes_back_from_the_record(self):
        x = made(notices=3, repeats=1, room=F(2, 7), so_far=F(1, 9))
        self.assertEqual(E.back(json.loads(json.dumps(E.plain(E.kept(x))))), x)

    def test_unsigned_nothing_is_read(self):
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(score, "committed") as read, \
                mock.patch.object(E, "histories") as opened:
            with self.assertRaises(SystemExit):
                E.main([])
            read.assert_not_called()
            opened.assert_not_called()

    def test_without_the_histories_it_says_so(self):
        with mock.patch.object(plan, "refuse_unsigned", return_value={}), \
                mock.patch.object(E, "histories", return_value=({}, {})):
            with self.assertRaisesRegex(SystemExit, "fetch.py"):
                E.main([])

    def test_whole_on_histories_made_up(self):
        """Every process real; a dry run and a failed gate write nothing."""
        long = "\n".join(f"# {k:060d}" for k in range(20))
        with tempfile.TemporaryDirectory() as d:
            at = Path(d)
            files, read, fixed = [], [], []
            for k, seed in enumerate((21, 22, 24, 25, 26, 27, 28)):       # four owners each
                h = a_year(seed, 240)
                h["versions"][-1][1] += "\n" + long
                files.append(at / f"{k}.json.gz")
                write(files[-1], h)
                h = material.cut(h) if k == 6 else h
                read.append(rows.Read(material.counted(h, k == 6), play.played(h)))
                fixed.append(material.row(h))
            self.assertTrue(all(material.is_read(r.of) for r in read))
            (at / "population.json").write_text(json.dumps({"held_out": fixed[:6],
                                                            "rehearsed": fixed[6:]}))
            (at / "score.json").write_text(json.dumps({
                "by_list": rows.by_list(read[:6]),
                "readings": {"the_rehearsal": {"by_list": rows.by_list(read[6:])}}}))
            record = at / "early.json"
            split = E.split_of(*E.parted(read[:6]))
            self.assertEqual((split["development"], split["held out"]), (2, 4))
            here = [mock.patch.object(plan, "refuse_unsigned", return_value={"passes": True}),
                    mock.patch.object(score, "committed", return_value=(read[:6], read[6:])),
                    mock.patch.object(material, "held_out", return_value=files[:6]),
                    mock.patch.object(material.RD, "held_out", return_value=files[6:]),
                    mock.patch.object(material.RD, "development", return_value=[]),
                    mock.patch.object(plan, "POPULATION_PATH", at / "population.json"),
                    mock.patch.object(plan, "SCORE_PATH", at / "score.json"),
                    mock.patch.object(E, "RECORD", record), mock.patch.object(gates, "WORKERS", 2),
                    mock.patch.dict(E.SPLIT, split)]
            for m in here:
                m.start()
                self.addCleanup(m.stop)
            said = io.StringIO()
            with redirect_stdout(said):
                self.assertEqual(E.main(["--dry-run"]), 0)
                self.assertNotIn("Q1", said.getvalue())
                self.assertEqual(E.main(["--development"]), 0)
            self.assertIn("a third of the lists: 2 lists", said.getvalue())
            self.assertFalse(record.exists())
            with mock.patch.dict(E.SPLIT, lists=9), redirect_stdout(io.StringIO()):
                with self.assertRaisesRegex(SystemExit, "a gate failed"):
                    E.main([])
            self.assertFalse(record.exists())
            with redirect_stdout(io.StringIO()):
                self.assertEqual(E.main([]), 0)
            raw = record.read_text()
        got = json.loads(raw)
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual([len(part["by_list"]) for part in (
            got, got["development"], got["the_rehearsed_births"])], [4, 2, 1])
        again = E.clauses([E.back(x) for x in got["by_list"]])
        self.assertEqual(json.loads(json.dumps(E.plain(again))), got["expectation"])
        for word in ("@r", "@s", "c.md", "/a/"):             # no owner and no path
            self.assertNotIn(word, raw)

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", E.__doc__)
        self.assertEqual(str(E.RECORD), "results_real_births/early.json")
        for clause in CLAUSES:
            self.assertIn(f"  {clause}. ", E.__doc__)

    @unittest.skipUnless((REPO / E.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got = json.loads((REPO / E.RECORD).read_text())
        played, spent = score.committed(REPO / plan.RUNS_PATH)
        development, held = E.parted(rows.of_the_rows(played))
        for part, read in ((got, held), (got["development"], development),
                           (got["the_rehearsed_births"], rows.of_the_rows(spent))):
            some = list(map(E.back, part["by_list"]))
            self.assertEqual(json.loads(json.dumps(E.plain(E.clauses(some)))), part["expectation"])
            self.assertEqual(json.loads(json.dumps(E.plain(E.tables(some)))), part["readings"])
            self.assertEqual([x.case for x in some], [r.case for r in read])


if __name__ == "__main__":
    unittest.main()
