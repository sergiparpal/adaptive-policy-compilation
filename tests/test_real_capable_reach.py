"""
`real_capable/reach.py` — how far what they took reaches, a POST-RUN reading of the lists of
`real_capable/asking.py`.

WHAT IS PINNED HERE, AND WHY.
  * The folder that is named, against the owner of every file read one by one, for each measure.
  * That the program is handed a number of steps and no list, and what it does with it: the folder,
    the file alone, the step back where it looks, and the free pair where nobody knows.
  * How a reply fails: a step at most, never off the ladder, and at the same notices for every arm.
  * What the folder named gives at a notice, and what the line that decides the file holds.
  * The twelve clauses at their edges, and that over no list none holds.
  * The gates, that it says it is POST-RUN, refuses unsigned before it reads, writes nothing in a
    dry run, and that its record gives its clauses back with no history at hand.

**No test here opens a history of the drafter's, and none pins a figure.** They live in
`results_real_capable/reach.json` and in the FINDINGS.
"""

from __future__ import annotations

import inspect
import json
import unittest
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from real_capable import asking as A
from real_capable import plan, questions, score
from real_capable import reach as R
from real_capable import unsure as U
from real_drift import material as RM
from real_drift.play import Field
from real_model import believe, loop, material, run
from real_model import plan as OM
from tests.test_real_capable import SIGNED, AClosedSession, a_year

REPO = Path(__file__).resolve().parent.parent


class AYear(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.year = RM.Year(a_year(3))
        cls.field, cls.channel = Field(cls.year), material.Channel(cls.year)
        cls.lists = R.Owned(cls.field)
        cls.notices = [loop.Notice(j, cls.field.bit[a.path], a.owner, 0, 0)
                       for j, a in enumerate(cls.channel.in_force)]

    def reviewer(self, *arm, reviewer: int = 0) -> R.Reviewer:
        return R.Reviewer(self.field, self.channel, self.lists, R.Arm(*arm), "x", 0, reviewer)


class TestTheFolderNamed(AYear):

    def by_hand(self, n: loop.Notice, measure: F) -> int:
        """Read file by file, from the whole repository down."""
        a, files = self.channel.in_force[n.j], self.field.paths
        whose = RM.Deciding(self.year.versions[a.version])
        there = [p for k, p in enumerate(files) if self.field.known[n.j] >> k & 1]
        parts = files[n.k].split("/")[:-1]
        for up in range(len(parts) + 1):
            start = "".join(x + "/" for x in parts[:up])
            inside = [p for p in there if p.startswith(start)]
            if sum(whose.owner(p) == n.owner for p in inside) >= measure * len(inside):
                return len(parts) + 1 - up
        return 0

    def test_it_is_the_widest_that_meets_the_measure(self):
        met = set()
        for measure in R.FIXED:
            who = self.reviewer(measure)
            for n in self.notices:
                got = who.how_far(n)
                self.assertEqual(got, self.by_hand(n, measure), (n.j, measure))
                met.add(got)
        self.assertGreater(len(met), 2)
        self.assertEqual((who.times, who.silent, who.wrong), (len(self.notices), 0, 0))

    def test_files_that_are_not_there_yet_count_for_nothing(self):
        later = Field(self.year)
        n = next(n for n in self.notices if self.reviewer(R.WHOLLY).how_far(n) == 0)
        theirs = self.reviewer().theirs(n)
        vars(later)["known"] = [theirs] * len(self.notices)
        who = R.Reviewer(later, self.channel, self.lists, R.Arm(R.WHOLLY))
        self.assertEqual(who.how_far(n), len(R.steps(self.field.paths[n.k])) - 1)

    def test_the_measures_are_one_inside_the_other(self):
        for n in self.notices:
            some = [self.reviewer(m).how_far(n) for m in sorted(R.FIXED)]
            self.assertEqual(some, sorted(some, reverse=True))
            own = self.reviewer(None).how_far(n)
            self.assertTrue(some[-1] <= own <= some[0])

    def test_the_steps_go_from_the_file_to_everything(self):
        self.assertEqual(R.steps("a/b/c.md"), [None, "a/b", "a", ""])
        k = next(i for i, p in enumerate(self.field.paths) if "/" in p)
        some = [R.holds(self.field, k, x) for x in R.steps(self.field.paths[k])]
        self.assertEqual((some[0], some[-1]), (1 << k, self.field.all))
        for inner, outer in zip(some, some[1:]):
            self.assertFalse(inner & ~outer)

    def test_how_a_reply_fails(self):
        for rate in (R.FIFTH, F(1)):
            right = [self.reviewer().how_far(n) for n in self.notices]
            short, far, silent = (self.reviewer(R.MOSTLY, how, rate)
                                  for how in (R.SHORT, R.FAR, R.SILENT))
            failed = [s.how_far(n) for s in (short, far, silent) for n in self.notices]
            m = len(right)
            a, b, c = failed[:m], failed[m:2 * m], failed[2 * m:]
            at = {j for j, x in enumerate(c) if x is None}
            self.assertEqual(at == set(range(m)), rate == 1)
            for j, x in enumerate(right):
                top = len(R.steps(self.field.paths[self.notices[j].k])) - 1
                self.assertEqual((a[j], b[j]), (max(x - 1, 0), min(x + 1, top))
                                 if j in at else (x, x))
                self.assertEqual(c[j], None if j in at else x)
            self.assertEqual((short.wrong, far.wrong, silent.silent),
                             (sum(x != y for x, y in zip(a, right)),
                              sum(x != y for x, y in zip(b, right)), len(at)))
            self.assertGreater(len(at), 0)

    def test_others_fail_elsewhere(self):
        some = {tuple(self.reviewer(R.MOSTLY, R.SILENT, R.FIFTH, reviewer=r).how_far(n) is None
                      for n in self.notices) for r in range(U.REVIEWERS)}
        self.assertEqual(len(some), U.REVIEWERS)


class Told:
    """A reviewer who says what the test wants, and owns some files."""

    def __init__(self, said, files=0):
        self.said, self.files, self.asked = said, files, []

    def how_far(self, n):
        return self.said

    def is_theirs(self, n, k):
        self.asked.append(k)
        return bool(self.files >> k & 1)

    def drawn(self, j, what):
        return A.random.Random(f"{j}/{what}")


class TestTheProgram(AYear):

    def a_step(self) -> tuple[loop.Taken, loop.Step]:
        """A notice of a run, at a file with two folders above it, as it stood there."""
        got = []

        def who(arm, step):
            if not got and len(R.steps(arm.field.paths[step.n.k])) > 3:
                got.append(step)
                raise StopAsyncIteration
            return iter(())
        arms = []
        real = loop.Taken

        def taken(*a):
            arms.append(real(*a))
            return arms[-1]
        with mock.patch.object(loop, "Taken", taken), self.assertRaises(StopAsyncIteration):
            loop.play(self.field, self.channel, who)
        return arms[0], got[0]

    def said(self, reviewer: Told, looks: bool = False) -> list[str]:
        arm, step = self.a_step()
        return next(R.Named(reviewer, looks)(arm, step))

    def test_it_writes_the_folder_it_is_told(self):
        _, step = self.a_step()
        path = self.field.paths[step.n.k]
        some = R.steps(path)
        for i, folder in enumerate(some):
            want = "/" + path if folder is None else f"/{folder}/" if folder else "*"
            self.assertEqual(self.said(Told(i)), [want])

    def test_it_looks_at_the_last_step_and_no_further(self):
        arm, step = self.a_step()
        n, some = step.n, R.steps(self.field.paths[step.n.k])
        top = len(some) - 1
        last = R.holds(self.field, n.k, some[top]) & ~R.holds(self.field, n.k, some[top - 1])
        took = [k for k in range(len(self.field.paths)) if (last & step.free) >> k & 1]
        self.assertGreater(len(took), 1)
        nobody, all_ = Told(top), Told(top, self.field.all)
        self.assertEqual(self.said(nobody, True), [f"/{some[top - 1]}/"])
        self.assertEqual(self.said(all_, True), ["*"])
        self.assertEqual((len(set(nobody.asked)), len(all_.asked)), (2, 1))
        self.assertTrue({*nobody.asked} <= {*took})
        for told in (Told(0), Told(top)):                              # the file, or no look
            self.said(told, told.said == 0)
            self.assertEqual(told.asked, [])

    def test_where_nobody_knows_it_is_the_free_pair(self):
        for draw in A.DRAWS:
            heard = A.Heard(self.year, draw), A.Heard(self.year, draw)
            who = R.Reviewer(self.field, self.channel, self.lists, R.NEVER_KNOWS, "x", draw)
            mine = loop.play(self.field, heard[0], R.Named(who, False), OM.NOTICES)
            pair = loop.play(self.field, heard[1], believe.PAIRS[believe.PAIR], OM.NOTICES)
            self.assertEqual((mine.gave, heard[0].times), (pair.gave, heard[1].times))
            self.assertEqual(who.silent, who.times)

    def test_and_the_pair_has_its_check_again(self):
        arm, step = self.a_step()
        told = Told(1)
        who = R.Named(told, False)
        next(who(arm, step))
        self.assertIn("weigh", vars(arm))
        told.said = None
        next(who(arm, step))
        self.assertNotIn("weigh", vars(arm))

    def test_nothing_refuses_it(self):
        who = self.reviewer(R.HALF)
        got = loop.play(self.field, self.channel, R.Named(who, False), OM.NOTICES)
        self.assertGreater(len(got.steps), 0)
        self.assertTrue(all(s.taken for s in got.steps))

    def test_it_is_handed_no_list(self):
        text = inspect.getsource(R.Named)
        for name in ("force", "in_force", "version", "held", "lists", "theirs", "measure",
                     "widest"):
            self.assertNotRegex(text, rf"\b{name}\b")


class TestAtANotice(AClosedSession):

    def test_what_a_folder_gives(self):
        self.assertEqual([R.missed(m, 0b0110) for m in (0b0110, 0b0010, 0b0111, 0b0011)],
                         [R.EXACT, R.LESS, R.MORE, R.ACROSS])

    def test_the_rows_are_the_notices_of_the_run(self):
        case = list(self.runs)[0]
        h = score.held(case)
        rows = R.at_the_notices(case)
        watched = believe.Watched(h.force, h.channel, believe.given(
            run.kept_rows(questions.job_of(case).answers)))
        steps = loop.play(h.field, h.channel, watched).steps
        self.assertEqual([r.arrival for r in rows], [s.n.j for s in steps])
        for r, (want, *_), s in zip(rows, watched.before, steps):
            path, me = h.field.paths[s.n.k], 1 << s.n.k
            gives = [R.holds(h.field, s.n.k, x) & s.free | me for x in R.steps(path)]
            self.assertEqual(r.there, want in gives)
            self.assertEqual(r.line == R.NONE, h.channel.in_force[r.arrival].line < 0)
            self.assertEqual(len(r.told), len(R.FIXED))
            if not r.there:
                self.assertNotIn(R.EXACT, r.told)
        self.assertTrue({R.EXACT, R.LESS} <= {x for r in rows for x in r.told})

    def test_what_the_line_holds(self):
        case = list(self.runs)[0]
        h = score.held(case)
        k = next(i for i, p in enumerate(h.field.paths) if p.count("/") == 1)
        path = h.field.paths[k]
        n = SimpleNamespace(j=0, k=k)
        for pattern, want in (("*", R.ALL), ("/" + path, R.FILE),
                              (f"/{path.split('/')[0]}/", R.FOLDER), ("*.none", R.OTHER)):
            year = SimpleNamespace(versions=[[SimpleNamespace(pattern=pattern)]])
            for line, said in ((0, want), (-1, R.NONE)):
                some = SimpleNamespace(
                    year=year, force=h.force,
                    channel=SimpleNamespace(in_force=[SimpleNamespace(version=0, line=line)]))
                self.assertEqual(R.line_of(some, n), said, pattern)


# ---------------------------------------------------------------------------
# The clauses
# ---------------------------------------------------------------------------

ARMS = {"mostly": R.of(), "wholly": R.of(R.WHOLLY), "own": R.of(None),
        "short": R.of(R.MOSTLY, R.SHORT, R.FIFTH), "far": R.of(R.MOSTLY, R.FAR, R.FIFTH),
        "looks": R.of(R.MOSTLY, R.FAR, R.FIFTH, True)}


def a_list(case: str = "x", n: int = 1, there: int = 0, mostly: int = 0, wholly: int = 0,
           three: int = 0, one: int = 500, asks: int = 500, **right: int) -> R.List:
    """A list of 1000 arrivals, and what each arm named has over the 500 of the rest. Of its `n`
    notices, the first so many are right; `three` counts draws."""
    at = {ARMS[k]: v for k, v in right.items()}
    told = [[R.LESS] * len(R.FIXED) for _ in range(n)]
    for m, many in ((R.MOSTLY, mostly), (R.WHOLLY, wholly)):
        for row in told[:many]:
            row[R.FIXED.index(m)] = R.EXACT
    return R.List(case, 1000, {a.name: U.Played(
        ((500 + at.get(a.name, 0),) * (U.REVIEWERS if a.by_chance else 1),) * 3, 4, 4, 0, 0)
        for a in R.ARMS},
        {a: [A.Played({A.ASKS[0]: one, A.ASKS[-1]: asks}.get(a, 500), 4, 5, 0)] * 3
         for a in (A.LINE, *A.FREE, *A.ASKS, A.NEVER_FREE, A.ALL_PAIR)},
        [R.Row(j, R.FOLDER, j < there, False, tuple(x)) for j, x in enumerate(told)],
        [A.Row(case, j, 9, True, False, False, False,
               (0, 0, 0, max(0, min(3, three - 3 * j)), 0, 0, 0), (0,) * 7, 0, 0, 0)
         for j in range(n)])


def holds(*lists: R.List) -> dict[str, bool]:
    return {c["clause"]: c["holds"] for c in R.clauses(lists)}


class TestTheClauses(unittest.TestCase):

    def test_at_the_notices(self):
        for there, said in ((20, True), (19, False)):
            self.assertIs(holds(a_list(n=30, there=there))["F1"], said)
        for three, said in ((44, True), (45, False), (46, False)):
            self.assertIs(holds(a_list(n=30, mostly=15, three=three))["F2"], said, three)
        for wholly, said in ((12, True), (13, False)):
            self.assertIs(holds(a_list(n=30, mostly=15, wholly=wholly))["F3"], said, wholly)

    def test_on_half_of_the_lists(self):
        level = a_list()
        up, down = (level._replace(played={**level.played, **{ARMS[k]: self.at(by) for k in some}})
                    for by, some in ((1, ("mostly", "short")), (-1, ("mostly", "wholly"))))
        for clause in ("F4", "F10"):
            self.assertTrue(holds(up, level)[clause])
            self.assertFalse(holds(up, level, level)[clause])
        self.assertTrue(holds(up, up, level)["F5"])
        self.assertFalse(holds(up, up, level, level)["F5"])
        self.assertTrue(holds(up, level, down, down)["F7"])
        self.assertFalse(holds(level, down, down)["F7"])
        self.assertTrue(holds(down, level)["F8"])
        self.assertFalse(holds(down, level, level)["F8"])

    @staticmethod
    def at(by: int) -> U.Played:
        return U.Played(((500 + by,),) * 3, 4, 4, 0, 0)

    def test_a_hundredth_on_the_typical_list(self):
        for name, clause, near, far in (("own", "F9", True, False), ("looks", "F12", True, False),
                                        ("far", "F11", False, True)):
            for by, said in ((-10, far), (-9, near), (9, near), (10, near)):
                self.assertIs(holds(a_list(**{name: by}))[clause], said, (clause, by))
        for by, said in ((510, False), (509, True), (400, True)):
            self.assertIs(holds(a_list(asks=by))["F6"], said, by)

    def test_over_nothing_none_holds(self):
        self.assertEqual(len(holds()), 12)
        self.assertFalse(any(holds().values()))

    def test_the_lists_one_turns_on(self):
        level, down = a_list("level"), a_list("down", asks=501)
        other = a_list("other", asks=501)
        self.assertEqual(R.turning([level, down, a_list("more")])["F7"], [])
        self.assertEqual(R.turning([level, down, other])["F7"], ["down", "other"])


# ---------------------------------------------------------------------------
# The whole of it
# ---------------------------------------------------------------------------

class TestTheReading(AClosedSession):
    SEEDS = (0, 1, 2)

    def setUp(self):
        super().setUp()
        self.record, self.first = self.out / "reach.json", self.out / "asking.json"
        lists = [A.kept_as(self.asked(case)) for case in self.runs]
        self.first.write_text(json.dumps({"development": {"lists": lists[:2]},
                                          "lists": lists[2:]}))
        for m in (mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(A, "RECORD", self.first),
                  mock.patch.object(plan, "OUT", self.out),
                  mock.patch.object(R, "RECORD", self.record), mock.patch.object(R, "WORKERS", 2),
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

    def test_whole(self):
        for how in ("--dry-run", "--development"):
            code, _ = self.quiet(R.main, [how])
            self.assertEqual(code, 0)
            self.assertFalse(self.record.exists())
        code, out = self.quiet(R.main, [])
        self.assertEqual(code, 0, out)
        raw = self.record.read_text()
        self.assertNotRegex(raw, r"/[ab]/|c\.md|@[a-z]")               # no path and no owner
        got, closed = json.loads(raw), json.loads(self.first.read_text())
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual([x["case"] for x in got["lists"]], list(self.runs)[2:])
        for part, theirs in ((got, closed), (got["development"], closed["development"])):
            for x in self.again(part, theirs):
                for arm in R.ARMS:
                    p = x.played[arm.name]
                    self.assertEqual([len(row) for row in p.right],
                                     [U.REVIEWERS if arm.by_chance else 1] * 3)
                    self.assertEqual(p.silent > 0, arm.fails == R.SILENT, arm)
                    if not arm.looks:
                        self.assertLessEqual(p.questions, p.notices)
                    self.assertLessEqual(p.questions, 3 * p.notices)
                    if arm.fails in (R.RIGHT, R.SILENT):
                        self.assertEqual(p.wrong, 0)

    def again(self, part: dict, theirs: dict) -> list[R.List]:
        closed = {x["case"]: A.back(x) for x in theirs["lists"]}
        lists = [R.back(x, closed[x["case"]]) for x in part["lists"]]
        self.assertEqual(json.loads(json.dumps(list(map(R.kept_as, lists)))), part["lists"])
        self.assertEqual(json.loads(json.dumps(R.plain(R.clauses(lists)))), part["expectation"])
        self.assertEqual(json.loads(json.dumps(R.plain(R.tables(lists)))), part["readings"])
        self.assertEqual(R.turning(lists), part["turns_without"])
        return lists

    def test_another_record_is_a_gate_that_fails(self):
        before = self.first.read_text()
        for k, change in (
                (1, lambda x: x["notices"][0].__setitem__(4, 1 - x["notices"][0][4])),
                (2, lambda x: x["played"][A.PAIR][1].__setitem__(1, 99)),
                (3, lambda x: x.__setitem__("after", x["after"] + 1))):
            kept = json.loads(before)
            change(kept["development"]["lists"][0])
            self.first.write_text(json.dumps(kept))

            def run_() -> None:
                with self.assertRaisesRegex(SystemExit, "a gate failed"):
                    R.main(["--development"])
            _, out = self.quiet(run_)
            self.assertEqual([f"gate {g}: FAIL" in out for g in range(1, 4)],
                             [g == k for g in range(1, 4)], k)
            self.assertFalse(self.record.exists())

    def test_without_the_answers_or_the_signature_it_refuses(self):
        with mock.patch.object(OM, "ANSWERS", self.out / "none"):
            with self.assertRaisesRegex(SystemExit, "kept answers are not in"):
                R.main([])
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(U, "closed_lists", side_effect=AssertionError):
            with self.assertRaisesRegex(SystemExit, "unsigned"):
                R.main([])


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", R.__doc__)
        self.assertEqual(str(R.RECORD), "results_real_capable/reach.json")

    def test_each_arm_has_a_name_of_its_own(self):
        self.assertEqual(len(set(R.NAMES)), len(R.ARMS))
        self.assertTrue({*ARMS.values()} <= {*R.NAMES})

    @unittest.skipUnless((REPO / R.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got, closed = (json.loads((REPO / r).read_text()) for r in (R.RECORD, A.RECORD))
        for part, theirs in ((got, closed), (got["development"], closed["development"])):
            TestTheReading.again(self, part, theirs)


if __name__ == "__main__":
    unittest.main()
