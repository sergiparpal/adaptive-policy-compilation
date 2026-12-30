"""
`real_drift/early.py` — whether the lists with room can be told in their first quarter,
a POST-RUN reading of `PLAN_REAL_DRIFT.md`'s runs.

WHAT IS PINNED HERE, AND WHY.
  * What a notice is and what a repeat is, on runs made up for it, and that neither
    counts an arrival the quarter has not reached.
  * That the quarter and the room share no arrival, and that the room over the whole year
    is the stage's own value.
  * The two flags at their line, that a list flagged narrow is flagged wide, and what a
    flag takes, leaves and holds.
  * The room over the best free arm of a list, which no clause reads.
  * The order a signal gives: a tie for half, and nothing where one side is empty.
  * The nine clauses at their edges, and that a share over nothing fails.
  * The gates: a history that is another, a run whose notices are not the channel's, a room
    that is not the stage's and a group short of a list, each refused.
  * That it says it is POST-RUN, refuses unsigned before it reads, writes nothing in a
    dry run, and that its record gives its clauses back with no history at hand.

**No test here opens a history of the drafter's, and none pins a figure.** They live in
`results_real_drift/early.json` and in the FINDINGS.
"""

from __future__ import annotations

import json
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_drift import early as E
from real_drift import gates, material, plan, play, rows, score
from tests.test_real_drift import a_year, counted, history, write

REPO = Path(__file__).resolve().parent.parent
ALL = [True] * 200


def made(case: str = "x", group: str = material.MOVES, n: int = 400, notices: int = 0,
         repeats: int = 0, room: F | int = 0, so_far: F | int = 0, rules: int = 10,
         later: F | int | None = None, half: int | None = None, beyond: F | int | None = None,
         gain: F | int = 0) -> E.List:
    """A list whose three draws agree: what was heard by the first quarter, and the room."""
    room, half = F(room), repeats * 2 if half is None else half
    return E.List(case, group, n, rules, room,
                  {1: room, 2: room if later is None else F(later)}, {1: F(so_far), 2: F(so_far)},
                  {1: F(so_far), 2: F(so_far)},
                  {q: {arm: [notices * q] * 3 for arm in E.ARMS} for q in E.QUARTERS},
                  {1: [repeats] * 3, 2: [half] * 3},
                  {q: room if beyond is None else F(beyond) for q in E.QUARTERS},
                  {q: F(gain) for q in E.QUARTERS})


def a_run(n: int, wrong: dict[str, list[int]], notices: int = 0) -> rows.Read:
    """A list whose arms get wrong the arrivals they are given."""
    c = counted("x", n, 0)
    out = []
    for arm in plan.ARMS:
        bad = wrong.get(arm, [])
        mask = sum(1 << (n - 1 - j) for j in range(n) if j not in bad)
        out += [{"case": "x", "draw": d, "arm": arm, "right": format(mask, "x"), "rules": 1,
                 "notices": notices, "last_right": 1, "did": {}} for d in plan.DRAWS]
    return rows.Read(c, out)


class TestWhatIsHeard(unittest.TestCase):

    def test_a_notice_is_a_wrong_arrival_that_somebody_reports(self):
        r = a_run(200, {"climbs": [0, 3, 199]})
        with mock.patch.object(material, "heard", return_value=ALL):
            self.assertEqual(E.noticed(r, "climbs", 0), [0, 3, 199])
            self.assertEqual(E.noticed(r, "folder", 0), [])
        with mock.patch.object(material, "heard", return_value=[False] + ALL[1:]):
            self.assertEqual(E.noticed(r, "climbs", 0), [3, 199])

    def test_a_repeat_names_an_owner_already_named(self):
        owners = [("a",), ("b",), ("a",), (), (), ("a",)]
        self.assertEqual(E.repeated([0, 1], owners), 0)
        self.assertEqual(E.repeated([0, 2, 5], owners), 2)
        self.assertEqual(E.repeated([3, 4], owners), 1)         # nobody is an owner like another
        self.assertEqual(E.repeated([], owners), 0)
        self.assertEqual(E.repeated([1, 2], owners), 0)         # an owner seen, and not noticed

    def test_nothing_after_the_quarter_is_heard_in_it(self):
        r = a_run(200, {"climbs": [48, 49, 50, 99, 100], "reference": [150]})
        with mock.patch.object(material, "heard", return_value=ALL):
            x = E.listed(r, ["a"] * 200)
        self.assertEqual((x.heard[1]["climbs"], x.heard[2]["climbs"]), ([2] * 3, [4] * 3))
        self.assertEqual((x.repeats[1], x.repeats[2]), ([1] * 3, [3] * 3))
        self.assertEqual((x.erred[1], x.so_far[1]), (F(2, 50), F(2, 50)))
        self.assertEqual(x.room[1], F(3 - 1, 150))
        self.assertEqual(x.room[2], F(1 - 1, 100))
        self.assertEqual(x.year, r.value("reference", "climbs"))
        self.assertEqual((x.beyond[1], x.gain[1]), (F(-1, 150), F(-3, 150)))

    def test_the_estimate_doubles_a_channel_that_hears_half(self):
        x = made(n=400)
        self.assertEqual(E.estimate(x, 5, 1), F(1, 10))
        self.assertEqual(E.estimate(x, 5, 2), F(1, 20))


class TestTheFlags(unittest.TestCase):

    def test_at_the_line(self):
        self.assertEqual(E.ROOM, F(1, 20))
        at = made(notices=3, repeats=2)                        # 3 of 100 heard: 6 in 100
        got = E.flagged([at], E.WIDE), E.flagged([at], E.NARROW)
        self.assertEqual([g["flagged"] for g in got], [1, 0])
        line = made(n=800, notices=5, repeats=5)               # 5 of 200: five in 100
        self.assertEqual([E.flagged([line], f)["flagged"] for f in E.FLAGS], [1, 1])
        self.assertEqual(E.flagged([made(n=800, notices=4)], E.WIDE)["flagged"], 0)

    def test_what_a_flag_takes_leaves_and_holds(self):
        some = [made("a", notices=9, room=F(1, 10)), made("b", notices=9, room=F(1, 50)),
                made("c", n=800, notices=0, room=F(1, 20)), made("d", notices=0, room=0)]
        got = E.flagged(some, E.WIDE)
        self.assertEqual((got["lists"], got["with_room"], got["flagged"],
                          got["flagged_with_room"], got["left_with_room"]), (4, 2, 2, 1, 1))
        self.assertEqual((got["right"], got["found"], got["wrongly_left"]),
                         (F(1, 2), F(1, 2), F(1, 2)))
        self.assertEqual((got["room_flagged"], got["room_left"]), (F(3, 50), F(1, 40)))
        self.assertEqual(got["of_the_room"], F(36, 36 + 30))
        self.assertEqual(got["of_the_arrivals"], F(600, 1500))

    def test_a_flag_on_nothing(self):
        got = E.flagged([made(room=0)], E.WIDE)
        self.assertEqual((got["right"], got["found"], got["room_flagged"], got["of_the_room"]),
                         (None, None, None, None))
        self.assertEqual(E.flagged([], E.WIDE)["of_the_arrivals"], None)

    def test_one_draw_hears_what_the_median_does_not(self):
        x = made(notices=0, room=F(1, 10))
        x.heard[1]["climbs"][:] = [0, 0, 9]
        x.repeats[1][:] = [0, 9, 9]
        self.assertEqual(E.flagged([x], E.WIDE)["flagged"], 0)
        self.assertEqual([g["flagged"] for g in E.one_draw([x], E.WIDE)], [0, 0, 1])
        self.assertEqual([g["flagged"] for g in E.one_draw([x], E.NARROW)], [0, 1, 1])


    def test_the_room_over_the_best_that_costs_nothing(self):
        r = a_run(200, {"climbs": [60, 70, 80, 90], "folder": [60, 70], "told": [60, 70, 80],
                        "untouched": [60, 70, 80], "table": [60, 70, 80], "checked": [60, 70, 80]})
        x = E.listed(r, ["a"] * 200)
        self.assertEqual((x.room[1], x.beyond[1], x.gain[1]),
                         (F(4, 150), F(2, 150), F(-1, 150)))
        some = [made(notices=9, room=1), made(notices=9, room=1, beyond=0, gain=-1),
                made(room=1, beyond=F(1, 20)), made(gain=-1)]
        got = E.against_the_best(some)
        self.assertEqual((got["lists_with_it"], got["of_those_with_room_over_climbs"],
                          got["with_room_and_climbs_below_the_untouched"]), (2, 2, 1))
        self.assertEqual(got["order_of_climbs_notices"], F(2 + 1 + 1, 8))
        self.assertEqual(got[E.WIDE], {"flagged": 2, "flagged_with_it": 1, "left_with_it": 1,
                                       "flagged_median": F(1, 2), "left_median": F(1, 40)})
        self.assertEqual(got[E.NARROW]["flagged"], 0)
        self.assertIsNone(E.against_the_best([])[E.WIDE]["left_median"])


class TestTheOrder(unittest.TestCase):

    def test_pairs_and_ties(self):
        by_rules = E.SIGNALS["how many rules at the start"]
        have, lack = made(rules=5, room=1), made(rules=3)
        self.assertEqual(E.order([have, lack], by_rules), 1)
        self.assertEqual(E.order([made(rules=3, room=1), lack], by_rules), F(1, 2))
        self.assertEqual(E.order([made(rules=1, room=1), lack], by_rules), 0)
        self.assertEqual(E.order([have, lack, made(rules=7)], by_rules), F(1, 2))
        self.assertIsNone(E.order([have], by_rules))
        self.assertIsNone(E.order([lack], by_rules))

    def test_half_a_year_is_read_against_the_other_half(self):
        some = [made(repeats=0, half=9, room=0, later=1), made(repeats=5, half=1, room=1, later=0)]
        self.assertEqual(E.order(some, E.again, 1), 1)
        self.assertEqual(E.order(some, E.again, 2), 1)


class TestTheClauses(unittest.TestCase):

    def says(self, some: list[E.List]) -> dict[str, bool]:
        got = E.clauses(some)
        self.assertEqual([c["clause"] for c in got], [f"E{k}" for k in range(1, 10)])
        return {c["clause"]: c["holds"] for c in got}

    def test_a_share_over_nothing_fails(self):
        for some in ([], [made()], [made(room=1)]):
            self.assertFalse(self.says(some)["E2"])
            self.assertFalse(self.says(some)["E5"])
        self.assertEqual(set(self.says([]).values()), {False})

    def test_the_wide_flag_at_its_edges(self):
        hit, miss = made(notices=9, room=F(1, 20)), made(notices=9)
        self.assertTrue(self.says([hit, miss])["E2"])                    # one of two
        self.assertFalse(self.says([hit, miss, miss])["E2"])
        late = made(room=F(1, 20))
        self.assertTrue(self.says([hit, late])["E3"])
        self.assertFalse(self.says([hit, late, late])["E3"])
        self.assertTrue(self.says([hit, late] + [made()] * 4)["E4"])     # one of five
        self.assertFalse(self.says([hit, late] + [made()] * 3)["E4"])
        self.assertTrue(self.says([hit, late])["E9"])
        self.assertFalse(self.says([hit, late, made(room=F(1, 100))])["E9"])

    def test_the_narrow_flag_at_its_edge(self):
        hit, miss = made(notices=9, repeats=9, room=1), made(notices=9, repeats=9)
        self.assertTrue(self.says([hit] * 3 + [miss])["E5"])
        self.assertFalse(self.says([hit] * 2 + [miss])["E5"])

    def test_the_orders_at_their_edges(self):
        # one list with room over four without: the order moves by quarters
        lack = [made(notices=k, so_far=k, rules=k) for k in (1, 2, 3, 4)]
        self.assertTrue(self.says([made(notices=3, room=1, so_far=9), *lack[:2],
                                   *lack[3:], made(notices=0)])["E1"])   # three of four
        self.assertFalse(self.says([made(notices=3, room=1), *lack[:2], lack[3]])["E1"])
        # what the truth adds
        self.assertFalse(self.says([made(notices=3, room=1, so_far=9), *lack])["E6"])
        self.assertTrue(self.says([made(notices=9, room=1, so_far=9), *lack])["E6"])
        # length, between one third and two thirds
        three = [made(rules=k) for k in (1, 2, 3)]
        self.assertTrue(self.says([made(rules=2, room=1), three[0], three[2]])["E8"])
        self.assertFalse(self.says([made(rules=9, room=1), *three])["E8"])
        self.assertFalse(self.says([made(rules=0, room=1), *three])["E8"])
        self.assertFalse(self.says([made(room=1, repeats=1, half=2), made()])["E7"])   # no better
        self.assertTrue(self.says([made(room=1, repeats=0, half=2), made()])["E7"])


class TestTheGates(unittest.TestCase):

    def setUp(self):
        self.h = a_year(4, 240)
        self.h["repo"] = "made/up"
        year = material.Year(self.h)
        c = material.counted(year, False)
        self.r = rows.Read(c, play.played(year))
        self.of = {"made/up": E.Owned(material.row(self.h), c, [a.owner for a in year.arrivals])}
        self.fixed = {"made/up": material.row(self.h)}
        self.worth = {"made/up": rows.said(self.r.value("reference", "climbs"))}
        self.lists = {g: int(g == self.r.group) for g in E.GROUPS}

    def passes(self) -> list[bool]:
        with mock.patch.dict(plan.COUNTS, lists=self.lists):
            return [g["passes"] for g in E.checked([self.r], self.of, self.fixed, self.worth)]

    def test_a_list_as_it_was_played(self):
        self.assertIn(self.r.group, E.GROUPS)
        self.assertEqual(self.passes(), [True] * 4)

    def test_another_history(self):
        self.fixed["made/up"] = material.row(a_year(5, 240))
        self.assertEqual(self.passes(), [False, True, True, True])
        self.of.clear()
        self.assertEqual(self.passes(), [False, True, False, True])

    def test_a_run_whose_notices_are_not_the_channels(self):
        self.r.runs["climbs", 1]["notices"] += 1
        self.assertEqual(self.passes(), [True, False, True, True])

    def test_a_room_that_is_not_the_stages(self):
        self.worth["made/up"] += 0.001
        self.assertEqual(self.passes(), [True, True, False, True])

    def test_a_group_short_of_a_list(self):
        self.lists[self.r.group] += 1
        self.assertEqual(self.passes(), [True, True, True, False])


class TestTheReading(unittest.TestCase):

    def test_the_lists_a_deployment_could_start_from(self):
        some = [mock.Mock(group=g) for g in material.GROUPS]
        self.assertEqual({r.group for r in E.startable(some)},
                         {material.MOVES, material.QUIET, material.NEVER_WRONG})

    def test_a_list_comes_back_from_the_record(self):
        x = made(notices=3, repeats=1, room=F(2, 7), so_far=F(1, 9))
        self.assertEqual(E.back(json.loads(json.dumps(E.plain(E.kept(x))))), x)

    def test_unsigned_nothing_is_read(self):
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(score, "committed") as read:
            with self.assertRaises(SystemExit):
                E.main([])
            read.assert_not_called()

    def test_without_the_histories_it_says_so(self):
        with mock.patch.object(plan, "refuse_unsigned", return_value={}), \
                mock.patch.object(score, "committed", return_value=([], [])), \
                mock.patch.object(material, "development", return_value=[]):
            with self.assertRaisesRegex(SystemExit, "fetch.py"):
                E.main([])

    def test_whole_on_histories_made_up(self):
        """Every process real; a dry run and a failed gate write nothing."""
        with tempfile.TemporaryDirectory() as d:
            at = Path(d)
            files, read, fixed = [], [], []
            for k in range(3):
                h = a_year(k + 20, 240)
                h["versions"][0][1] = "* @a"                 # a list at the start
                files.append(at / f"{k}.json.gz")
                write(files[-1], h)
                year = material.Year(h)
                read.append(rows.Read(material.counted(year, k == 2), play.played(year)))
                fixed.append(material.row(h))
            groups = [r.group for r in read[:2]]
            self.assertLessEqual(set(groups), set(E.GROUPS))
            (at / "population.json").write_text(json.dumps({"held_out": fixed[:2]}))
            (at / "score.json").write_text(json.dumps({"by_list": rows.by_list(read[:2])}))
            record = at / "early.json"
            here = [mock.patch.object(plan, "refuse_unsigned", return_value={"passes": True}),
                    mock.patch.object(score, "committed", return_value=(read[:2], read[2:])),
                    mock.patch.object(material, "held_out", return_value=files[:2]),
                    mock.patch.object(material, "development", return_value=files[2:]),
                    mock.patch.object(plan, "POPULATION_PATH", at / "population.json"),
                    mock.patch.object(plan, "SCORE_PATH", at / "score.json"),
                    mock.patch.object(E, "RECORD", record), mock.patch.object(gates, "WORKERS", 2),
                    mock.patch.dict(plan.COUNTS, lists={g: groups.count(g) for g in E.GROUPS}),
                    mock.patch("builtins.print")]
            for m in here:
                m.start()
                self.addCleanup(m.stop)
            self.assertEqual(E.main(["--dry-run"]), 0)
            self.assertEqual(E.main(["--development"]), 0)
            self.assertFalse(record.exists())
            with mock.patch.dict(plan.COUNTS, lists={g: 9 for g in E.GROUPS}):
                with self.assertRaisesRegex(SystemExit, "a gate failed"):
                    E.main([])
            self.assertFalse(record.exists())
            self.assertEqual(E.main([]), 0)
            raw = record.read_text()
        got = json.loads(raw)
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual(len(got["by_list"]), 2)
        again = E.clauses([E.back(x) for x in got["by_list"]])
        self.assertEqual(json.loads(json.dumps(E.plain(again))), got["expectation"])
        for word in ("@r", "@s", "c.md", "/a/"):             # no owner and no path
            self.assertNotIn(word, raw)

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", E.__doc__)
        self.assertEqual(str(E.RECORD), "results_real_drift/early.json")

    @unittest.skipUnless((REPO / E.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got = json.loads((REPO / E.RECORD).read_text())
        for part in (got, got["development"]):
            some = list(map(E.back, part["by_list"]))
            self.assertEqual(json.loads(json.dumps(E.plain(E.clauses(some)))), part["expectation"])
            self.assertEqual(json.loads(json.dumps(E.plain(E.tables(some)))), part["readings"])
        held, spent = score.committed(REPO / plan.RUNS_PATH)
        for part, read in ((got, held), (got["development"], spent)):
            self.assertEqual([x["case"] for x in part["by_list"]],
                             [r.case for r in E.startable(read)])


if __name__ == "__main__":
    unittest.main()
