"""
`real_capable/unsure.py` — what is left of a question more where the reviewer does not know, or
errs, a POST-RUN reading of the lists of `real_capable/asking.py`.

WHAT IS PINNED HERE, AND WHY.
  * The reviewers: each says what its name says and nothing else, at as many files as its rate,
    the same ones whatever the shape, and a higher rate takes in a lower one's.
  * The reviewer who recalls the first list replies by it, and the one who knows up to a folder
    says nothing of a file beyond it.
  * The questions: with a reply to each they are `asking.asked`'s, one left unanswered moves
    nothing and counts as put, and a wary program mends a wrong reply the other does not.
  * The eleven clauses at their edges, and that over no list none holds.
  * The gates, that it says it is POST-RUN, refuses unsigned before it reads, writes nothing in a
    dry run, and that its record gives its clauses back with no history at hand.

**No test here opens a history of the drafter's, and none pins a figure.** They live in
`results_real_capable/unsure.json` and in the FINDINGS.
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
from real_capable import plan, score
from real_capable import unsure as U
from real_drift import material as RM
from real_drift.play import Field, each, folders
from real_model import loop, material
from real_model import plan as OM
from tests.test_real_capable import SIGNED, AClosedSession, a_year

REPO = Path(__file__).resolve().parent.parent


class TestTheReviewers(unittest.TestCase):

    def setUp(self):
        self.year = RM.Year(a_year(3))
        self.field, self.channel = Field(self.year), material.Channel(self.year)
        self.knows = A.Reviewer(material.Force(self.year, self.field), self.channel)
        self.notices = [loop.Notice(j, j % len(self.field.paths), owner, 0, 0)
                        for j in range(0, len(self.channel.in_force), 9)
                        for owner in {x.owners for x in self.year.versions[0]} | {()}]

    def every(self, shape: str, rate: F | int, reviewer: int = 0) -> dict:
        who = U.Unsure(self.knows, U.Arm(shape, F(rate)), "x", 0, reviewer)
        out = {}
        for n in self.notices:
            says, true = who.of(n), self.knows.of(n)
            for k in range(len(self.field.paths)):
                out[n.j, n.owner, k] = (true(k), says(k))
        self.assertEqual(who.silent, sum(s is None for _, s in out.values()))
        self.assertEqual(who.wrong, sum(s is not None and s != t for t, s in out.values()))
        return out

    def test_each_says_what_its_name_says(self):
        met = {}
        for shape, allowed in {
                U.KNOWS: {(True, True), (False, False)},
                U.SILENT: {(True, True), (False, False), (True, None), (False, None)},
                U.WRONG: {(True, True), (False, False), (True, False), (False, True)},
                U.YES: {(True, True), (False, False), (False, True)},
                U.NO: {(True, True), (False, False), (True, False)},
                U.TOGETHER: {(True, True), (False, False), (True, False), (False, True)}}.items():
            met[shape] = self.every(shape, F(3, 10))
            self.assertEqual(set(met[shape].values()), allowed, shape)
        at = {s: {k for k, (t, said) in some.items() if said != t} for s, some in met.items()}
        self.assertEqual(at[U.SILENT], at[U.WRONG])                    # the same files
        self.assertEqual(at[U.YES] | at[U.NO], at[U.WRONG])
        self.assertFalse(at[U.YES] & at[U.NO])
        for j in {k[0] for k in met[U.TOGETHER]}:                      # a whole notice, or none
            self.assertEqual(len({t == s for k, (t, s) in met[U.TOGETHER].items() if k[0] == j}), 1)

    def test_the_rate(self):
        less, more = ({k for k, (t, s) in self.every(U.WRONG, r).items() if s != t}
                      for r in (F(1, 10), F(1, 2)))
        whole = len(self.notices) * len(self.field.paths)
        self.assertTrue(less < more)
        self.assertAlmostEqual(len(more) / whole, 0.5, delta=0.1)
        self.assertAlmostEqual(len(less) / whole, 0.1, delta=0.06)
        other = {k for k, (t, s) in self.every(U.WRONG, F(1, 2), 1).items() if s != t}
        self.assertNotEqual(other, more)

    def test_by_the_first_list(self):
        whose = {}
        for i, line in enumerate(self.year.versions[0]):
            for k in each(self.field.decided(0, i)):
                whose[k] = line.owners
        for (_, owner, k), (_, said) in self.every(U.RECALLS, 1).items():
            self.assertIs(said, whose.get(k, ()) == owner)

    def test_up_to_a_folder(self):
        paths = self.field.paths
        for up in range(4):
            named = {(n.j, n.owner): n.k for n in self.notices}
            for (j, owner, k), (true, said) in self.every(U.NEAR, up).items():
                above = folders(paths[named[j, owner]])
                folder = above[min(up, len(above) - 1)]
                known = not folder or paths[k].startswith(folder + "/")
                self.assertIs(said, true if known else None)

    def test_the_program_is_handed_no_list_and_no_rate(self):
        text = inspect.getsource(U.Asking) + inspect.getsource(U.asked)
        for name in ("force", "version", "owned", "rate", "shape", "true"):
            self.assertNotRegex(text, rf"\b{name}\b")


class TestTheQuestions(unittest.TestCase):

    def drawn(self, rng: random.Random) -> tuple[list[int], list[int], int]:
        masks = sorted({rng.getrandbits(12) << 1 | 1 for _ in range(rng.randint(1, 8))},
                       key=lambda m: (m.bit_count(), m))
        return masks, rng.choices(masks, k=rng.randint(0, 3)), rng.choice(masks)

    def test_with_a_reply_to_each_they_are_the_last_readings(self):
        rng = random.Random(5)
        for _ in range(300):
            masks, liked, truth = self.drawn(rng)
            theirs = lambda k: bool(truth >> k & 1)                    # noqa: E731
            self.assertEqual(
                U.asked(masks, liked, 1, 3, theirs, random.Random(1), A.UNLIKELY),
                A.asked(masks, liked, 1, 3, theirs, random.Random(1)))

    def test_one_left_unanswered_moves_nothing_and_counts(self):
        rng = random.Random(6)
        for _ in range(100):
            masks, liked, _ = self.drawn(rng)
            put: list[int] = []
            got = U.asked(masks, liked, 1, 3, put.append, random.Random(1), A.UNLIKELY)
            self.assertEqual(len(set(got)), 1)
            self.assertEqual(len(got), len(put) + 1)
            self.assertLessEqual(len(put), 3)
            self.assertEqual(len(set(put)), len(put))                  # and never the same again

    def test_a_wary_program_asks_on_where_the_other_is_sure(self):
        """The widest is right, and the first reply is not so. After the second the one is sure
        of an answer that is wrong, and the other asks again."""
        masks, ends = [0b0001, 0b0011, 0b0111, 0b1111], {}
        for unlikely in (A.UNLIKELY, U.WARY):
            put: list[int] = []

            def theirs(k: int) -> bool:
                put.append(k)
                return len(put) > 1
            got = U.asked(masks, [], 1, 3, theirs, random.Random(1), unlikely)
            ends[unlikely] = (len(put), got[2])
        self.assertEqual(ends, {A.UNLIKELY: (2, 1), U.WARY: (3, 1)})

    def test_three_free_rules_that_agree_stand_against_one_reply_to_a_wary_program(self):
        masks = [0b0001, 0b0011, 0b0111, 0b1111]
        for unlikely, stands in ((A.UNLIKELY, False), (U.WARY, True)):
            got = U.asked(masks, [0b1111] * 3, 1, 1, lambda k: False, random.Random(1), unlikely)
            self.assertIs(got[-1] == 3, stands)

    def test_what_a_reply_is_worth_of_who_errs_one_time_in_ten(self):
        self.assertEqual(U.WARY, (1 - F(1, 10)) / F(1, 10))


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

def a_list(case: str = "x", line: int = 0, climbs: int = 0, free: int = 0, rest: int = 0,
           **right: int) -> U.List:
    """A list of 1000 arrivals, and what each arm named has over the 500 of the rest."""
    names = {"knows": U.of(U.KNOWS), "wary": U.of(U.KNOWS, 0, U.TAKES_CARE),
             "silent": U.of(U.SILENT, F(1, 5)), "silent_half": U.of(U.SILENT, F(1, 2)),
             "tenth": U.of(U.WRONG, F(1, 10)), "fifth": U.of(U.WRONG, F(1, 5)),
             "tenth_wary": U.of(U.WRONG, F(1, 10), U.TAKES_CARE),
             "fifth_wary": U.of(U.WRONG, F(1, 5), U.TAKES_CARE), "yes": U.of(U.YES, F(1, 5)),
             "no": U.of(U.NO, F(1, 5)), "recalls": U.of(U.RECALLS, 1),
             "near": U.of(U.NEAR, 0), "further": U.of(U.NEAR, 1)}
    at = {names[k]: v for k, v in right.items()}
    closed = {U.LINE: line, OM.CLIMBS: climbs, A.WIDEST: free}
    arms = (A.UNTOUCHED, *A.FREE, A.NEVER, A.NEVER_FREE, *A.ASKS, *A.DRAWN, A.BEHIND, *A.TOLD_ALL)
    many = {a.name: U.REVIEWERS if a.by_chance else 1 for a in U.ARMS}
    return U.List(case, 1000, {a: U.Played(((500 + at.get(a, rest),) * k,) * 3, 4, 5, 0, 0)
                               for a, k in many.items()},
                  {a: [A.Played(500 + closed.get(a, 0), 4, 5, 0)] * 3 for a in arms})


def holds(*lists: U.List) -> dict[str, bool]:
    return {c["clause"]: c["holds"] for c in U.clauses(lists)}


class TestTheClauses(unittest.TestCase):

    def test_above_every_free_rule_on_half(self):
        for name, clause, when in (("silent_half", "R1", True), ("tenth", "R3", False),
                                   ("tenth_wary", "R4", True), ("fifth_wary", "R5", False)):
            up, level = a_list(free=5, **{name: 6}), a_list(free=5, **{name: 5})
            self.assertIs(holds(up, level)[clause], when, clause)      # half of them
            self.assertIs(holds(up, level, level)[clause], not when, clause)

    def test_a_hundredth_on_the_typical_list(self):
        for less, more, clause in (("fifth", "silent", "R2"), ("yes", "no", "R7")):
            for by, said in ((10, True), (9, False)):
                self.assertIs(holds(a_list(**{less: -by}))[clause], said, clause)
                self.assertIs(holds(a_list(**{more: by}))[clause], said, clause)

    def test_what_being_wary_costs(self):
        for by, said in ((-10, False), (-9, True), (0, True), (30, True)):
            self.assertIs(holds(a_list(wary=by))["R6"], said, by)

    def test_left_alone_and_worse_than_nobody(self):
        below = a_list(climbs=5, tenth_wary=4)
        level = a_list(climbs=5, tenth_wary=5)
        self.assertTrue(holds(below, *[level] * 9)["R8"])
        self.assertFalse(holds(below, *[level] * 8)["R8"])
        under, over = a_list(line=5, recalls=4), a_list(line=5, recalls=5)
        self.assertTrue(holds(under, over)["R9"])
        self.assertFalse(holds(under, over, over)["R9"])

    def test_how_far_one_has_to_know(self):
        for by, near, further in ((9, True, False), (10, False, True)):
            got = holds(a_list(near=by, further=by))
            self.assertEqual((got["R10"], got["R11"]), (near, further), by)

    def test_over_nothing_none_holds(self):
        self.assertFalse(any(holds().values()))

    def test_the_mean_of_the_reviewers_and_the_lists_one_turns_on(self):
        x = a_list(free=5)
        name = U.of(U.WRONG, F(1, 10), U.TAKES_CARE)
        mean = x.played[name]._replace(right=((500, 510, 505, 505, 506),) * 3)
        x = x._replace(played={**x.played, name: mean})
        self.assertEqual(U.over(x, name), F(1, 5000))
        self.assertEqual([U.sides([U.with_one(x, r)], name)["above"] for r in range(5)],
                         [0, 1, 0, 0, 1])
        up, other = a_list("up", free=5, tenth_wary=6), a_list("other", free=5)
        self.assertEqual(U.turning([up, other])["R4"], ["up"])


# ---------------------------------------------------------------------------
# The whole of it
# ---------------------------------------------------------------------------

class TestTheReading(AClosedSession):
    SEEDS = (0, 1, 2)

    def setUp(self):
        super().setUp()
        self.record, self.last = self.out / "unsure.json", self.out / "asking.json"
        lists = [A.kept_as(self.closed(case)) for case in self.runs]
        self.write({"development": {"lists": lists[:2]}, "lists": lists[2:]})
        for m in (mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(A, "RECORD", self.last),
                  mock.patch.object(plan, "OUT", self.out),
                  mock.patch.object(U, "RECORD", self.record), mock.patch.object(U, "WORKERS", 2),
                  mock.patch.dict("os.environ", {"REAL_MODEL_KEPT": str(OM.KEPT)})):
            self.patch(m)

    def write(self, some: dict) -> None:
        self.last.write_text(json.dumps(some))

    def closed(self, case: str) -> A.List:
        """The last reading's arms over a made-up list."""
        n = len(score.held(case).channel.files)
        none = {"stage": {"right": {}}, "believe": {"right": {}}}
        by = [{a: x for k in range(A.PARTS)
               for a, x in A.over_the_list(case, d, k, none)[0].items()} for d in A.DRAWS]
        return A.List(case, n - material.in_the_quarter(n), {a: [x[a] for x in by] for a in by[0]},
                      [])

    def test_whole(self):
        for how in ("--dry-run", "--development"):
            code, _ = self.quiet(U.main, [how])
            self.assertEqual(code, 0)
            self.assertFalse(self.record.exists())
        code, out = self.quiet(U.main, [])
        self.assertEqual(code, 0, out)
        raw = self.record.read_text()
        self.assertNotRegex(raw, r"/[ab]/|c\.md|@[a-z]")               # no path and no owner
        got, closed = json.loads(raw), json.loads(self.last.read_text())
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual([x["case"] for x in got["lists"]], list(self.runs)[2:])
        for part, theirs in ((got, closed), (got["development"], closed["development"])):
            for x in self.again(part, theirs):
                for arm in U.ARMS:
                    p = x.played[arm.name]
                    self.assertEqual([len(row) for row in p.right],
                                     [U.REVIEWERS if arm.by_chance else 1] * 3)
                    self.assertLessEqual(p.questions, p.notices * U.MOST)
                    self.assertLessEqual(p.silent + p.wrong, p.questions)
                    if arm.shape not in (U.SILENT, U.NEAR):
                        self.assertEqual(p.silent, 0)
                    if arm.shape in (U.KNOWS, U.SILENT, U.NEAR):
                        self.assertEqual(p.wrong, 0)

    def again(self, part: dict, theirs: dict) -> list[U.List]:
        closed = {x["case"]: A.back(x) for x in theirs["lists"]}
        lists = [U.back(x, closed[x["case"]]) for x in part["lists"]]
        self.assertEqual(json.loads(json.dumps(list(map(U.kept_as, lists)))), part["lists"])
        self.assertEqual(json.loads(json.dumps(U.plain(U.clauses(lists)))), part["expectation"])
        self.assertEqual(json.loads(json.dumps(U.plain(U.tables(lists)))), part["readings"])
        self.assertEqual(U.turning(lists), part["turns_without"])
        return lists

    def test_another_record_is_a_gate_that_fails(self):
        for k, change in ((1, lambda x: x["played"][A.ASKS[-1]][0].__setitem__(0, 0)),
                          (2, lambda x: x.__setitem__("after", x["after"] + 1))):
            kept = json.loads(self.last.read_text())
            before = json.dumps(kept)
            change(kept["development"]["lists"][0])
            self.write(kept)
            with self.assertRaisesRegex(SystemExit, "a gate failed"):
                self.quiet(U.main, ["--development"])
            self.assertFalse(self.record.exists(), k)
            self.last.write_text(before)

    def test_without_the_histories_or_the_signature_it_refuses(self):
        with mock.patch.object(OM, "KEPT", self.out / "none"):
            with self.assertRaisesRegex(SystemExit, "histories are not in"):
                U.main([])
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(U, "closed_lists", side_effect=AssertionError):
            with self.assertRaisesRegex(SystemExit, "unsigned"):
                U.main([])


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", U.__doc__)
        self.assertEqual(str(U.RECORD), "results_real_capable/unsure.json")

    def test_each_arm_has_a_name_of_its_own_and_a_list_is_left_out(self):
        self.assertEqual(len(set(U.NAMES)), len(U.ARMS))
        held, development = U.closed_lists()
        self.assertEqual((len(held), len(development)), (22, 10))
        self.assertFalse({*held, *development} & {*U.TOO_LARGE})

    @unittest.skipUnless((REPO / U.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got, closed = (json.loads((REPO / r).read_text()) for r in (U.RECORD, A.RECORD))
        for part, theirs in ((got, closed), (got["development"], closed["development"])):
            TestTheReading.again(self, part, theirs)


if __name__ == "__main__":
    unittest.main()
