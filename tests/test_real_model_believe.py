"""
`real_model/believe.py` — which of the two to believe at a notice, the model or the program,
a POST-RUN reading of `PLAN_REAL_MODEL.md`'s session.

WHAT IS PINNED HERE, AND WHY.
  * That the development lists are chosen by their names alone.
  * That a year whose distinct lines are read once is the year the package reads.
  * The widest folder: that it climbs while one owner has everything, takes what is already
    the right owner's, stops short of the root, and is the file alone where nothing is so.
  * When the program can answer: not with the file alone, not past the check's edge, and
    not where no line had decided the file.
  * The two programs played whole: the line where it can, and the other rule elsewhere.
  * That the model from its kept answers is the model, with an answer nobody could read and
    a call that failed; and what an unreadable first answer counts for.
  * What an answer is worth over the arrivals that follow, against a count by hand.
  * The nine clauses at their edges, and that a share over nothing fails.
  * The gates, that it says it is POST-RUN, refuses unsigned before it reads, writes nothing
    in a dry run, and that its record gives its clauses back with no history at hand.

**No test here opens a history or an answer of the drafter's, and none pins a figure.** They
live in `results_real_model/believe.json` and in the FINDINGS.
"""

from __future__ import annotations

import json
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_drift import material as RM
from real_drift.play import Field
from real_model import believe as B
from real_model import gates, loop, material, plan, run, sample, score
from tests.test_real_drift import history
from tests.test_real_model import (FILES, SIGNED, InAFolder, Paid, a_year, an_arm, said,
                                   telling)

REPO = Path(__file__).resolve().parent.parent


def asked(model: bool = False, line: bool = False, widest: bool = False, *, can: bool = True,
          same: bool = False, turns: int = 0, worth: int = 0, other: bool = False) -> B.Asked:
    """A notice, by who is right at it. `worth` is the line's over the model's."""
    return B.Asked(0, True, can, can, same, turns, dict.fromkeys(B.WEIGHED, 1),
                   {B.MODEL: model, B.LINE: line, B.WIDEST: widest, B.OWN: other, B.MOVE: False,
                    B.FILE: False}, {B.MODEL: 0, B.LINE: worth, B.WIDEST: 0})


def a_list_of(*some: B.Asked, case: str = "x", pair: int = 0) -> B.List:
    right = dict.fromkeys((*B.CLOSED, *B.PAIRS, *B.ADDED), 50)
    return B.List(case, 100, list(some), right | {B.PAIR: 50 + pair})


def holds(*some: B.Asked, **more) -> dict[str, bool]:
    return {c["clause"]: c["holds"] for c in B.clauses([a_list_of(*some, **more)])}


class TestTheLists(unittest.TestCase):

    def test_they_are_drawn_by_their_names(self):
        some = [f"a/{k}" for k in range(40)]
        self.assertEqual(B.drawn(some), B.drawn(some[::-1]))
        self.assertEqual(sorted(B.drawn(some)), sorted(some))
        self.assertNotEqual(B.drawn(some), sorted(some))

    def test_a_year_is_the_one_the_package_reads(self):
        for h in (a_year(3), history("* @a", {2: "* @b\n\n# no\n/x @c # why\n!y @d", 4: None},
                                     "p", "CODEOWNERS", "p", "CODEOWNERS", "x/1")):
            ours, theirs = B.Year(h), RM.Year(h)
            for name in ("versions", "since", "arrivals", "paths", "first", "last"):
                self.assertEqual(getattr(ours, name), getattr(theirs, name), name)


def a_notice(arm: loop.Taken, j: int, path: str, owner: str) -> loop.Notice:
    k = arm.field.bit[path]
    at = next((i for i, r in enumerate(arm.rules) if r.holds >> k & 1), len(arm.rules))
    above = 0
    for r in arm.rules[:at]:
        above |= r.holds
    arm.log.notice(j, k, (owner,))
    arm.past.append((j, k, (owner,), True))
    return loop.Notice(j, k, (owner,), at, above)


def step_of(arm: loop.Taken, n: loop.Notice) -> loop.Step:
    free = arm.field.known[n.j] & ~n.above & ~arm.of[n.owner]
    return loop.Step(n, free, arm.rules[n.at].holds & free if n.at < len(arm.rules) else 0)


class TestTheCandidates(unittest.TestCase):

    def widest(self, first: str, path: str = "a/b/c.md", owner: str = "@new") -> str | None:
        arm = an_arm(first, path)
        return B.widest(arm, a_notice(arm, 0, path, owner))

    def test_the_widest_folder_of_one_owner(self):
        self.assertEqual(self.widest("* @r"), "a")                    # and never the root
        self.assertEqual(self.widest("* @r\n/a/a/ @s"), "a/b")
        self.assertEqual(self.widest("* @r\n/a/a/ @new"), "a")        # already the right one's
        self.assertIsNone(self.widest("* @r\n/a/b/d.go @s"))
        self.assertIsNone(self.widest("* @r", "top.md"))
        self.assertEqual(self.widest(""), "a")                        # nobody has all of it

    def test_a_file_that_does_not_exist_yet_counts_for_nothing(self):
        h = history("* @r\n/a/z/ @s", {}, "a/b/c.md", "a/z/new.go", tree=tuple(FILES))
        arm = loop.Taken(Field(RM.Year(h)), 0, None)
        self.assertEqual(B.widest(arm, a_notice(arm, 0, "a/b/c.md", "@new")), "a")
        self.assertEqual(B.widest(arm, a_notice(arm, 1, "a/b/c.md", "@new")), "a/b")

    def test_what_each_moves(self):
        arm = an_arm("* @r\n/a/ @s", "a/b/c.md")
        n = a_notice(arm, 0, "a/b/c.md", "@new")
        got, beneath = B.answers(arm, step_of(arm, n)), arm.field.beneath
        self.assertEqual(got[B.LINE], beneath("a"))
        self.assertEqual(got[B.WIDEST], beneath("a"))
        self.assertEqual(got[B.OWN], beneath("a/b"))
        self.assertEqual(got[B.FILE], 1 << n.k)
        self.assertEqual(set(got), set(B.FREE))

    def says(self, first: str, silent: int = 0) -> tuple[bool, bool | None]:
        arm = an_arm(first, *["a/b/d.go"] * 90)
        for j in range(silent):
            arm.silence(j, arm.field.bit["a/b/d.go"])
        beyond, got = B.says(arm, step_of(arm, a_notice(arm, silent, "a/b/c.md", "@new")))
        return beyond, got and got.taken

    def test_when_the_program_can_answer(self):
        self.assertEqual(self.says("* @r"), (True, True))
        self.assertEqual(self.says("* @r\n/a/b/c.md @s"), (False, True))
        self.assertEqual(self.says("/b/ @r"), (False, None))           # no line had decided it
        self.assertEqual(self.says("* @r", plan.ALL), (True, True))
        self.assertEqual(self.says("* @r", plan.ALL + 1), (True, False))

    def played(self, first: str, silent: int = 0) -> dict[str, list[list[str]]]:
        arm = an_arm(first, *["a/b/d.go"] * 90)
        for j in range(silent):
            arm.silence(j, arm.field.bit["a/b/d.go"])
        step = step_of(arm, a_notice(arm, silent, "a/b/c.md", "@new"))
        return {name: list(who(arm, step)) for name, who in B.PAIRS.items()}

    def test_the_two_programs(self):
        self.assertEqual(self.played("* @r\n/a/b/ @s"),
                         {B.PAIR: [["/a/b/"]], B.PAIR_MOVE: [["/a/b/"]]})
        self.assertEqual(self.played("* @r\n/a/b/c.md @s"),
                         {B.PAIR: [["/a/b/c.md"]], B.PAIR_MOVE: []})
        self.assertEqual(self.played("* @r\n/b/ @s", plan.ALL + 1),
                         {B.PAIR: [["/a/"]], B.PAIR_MOVE: []})

    def test_the_widest_at_every_notice(self):
        """Where the line could have answered too. No clause reads it."""
        arm = an_arm("* @r\n/a/b/ @s\n", "a/b/c.md", "a/a/c.md")
        for j, path, want in ((0, "a/b/c.md", "/a/b/"), (1, "a/a/c.md", "/a/a/")):
            step = step_of(arm, a_notice(arm, j, path, "@new"))
            self.assertEqual(list(B.everywhere(arm, step)), [[want]])
        some = [a_list_of(case="up"), a_list_of(case="down")]
        for x, n in zip(some, (53, 48)):
            x.right[B.ALONE] = n
        got = B.tables(some)["the_widest_at_every_notice"][B.ALONE]
        self.assertEqual(got["over_line"], {"median": F(1, 200), "above": 1, "below": 1,
                                            "arrivals": 1})
        self.assertEqual(got["above_every_free_arm"], 1)


class TestARunFromItsKeptAnswers(unittest.TestCase):

    def runs(self, *texts: str | None):
        """The same answers through the model itself and through `given`."""
        year = RM.Year(a_year(5, moves=20))
        field, channel, out = Field(year), material.Channel(year), []
        rows, inner = [], telling(*texts).call

        def call(j, which, messages):
            text = inner(j, which, messages)
            rows.append({"idx": j, "failure": "x" if text is None else None,
                         "payload": None if text is None else {"said": text}})
            return text
        for made in (lambda: loop.Model(call), lambda: B.given(rows)):
            watched = B.Watched(material.Force(year, field), channel, made())
            got = loop.play(field, channel, watched, most=12)
            out.append((got, watched.asked(got.steps)))
        return year, out

    def test_they_are_the_same_run(self):
        year, ((one, a), (two, b)) = self.runs("no", said("/a/b/"), None, said("*"), "no", "no",
                                               said("/b/"))
        self.assertEqual(one.as_dict(), two.as_dict())
        self.assertEqual((one.gave, a), (two.gave, b))
        self.assertGreater(len(a), 5)
        self.assertFalse(a[0].read)                                    # read at the second time
        self.assertEqual((a[0].files[B.MODEL], a[0].exact[B.MODEL]), (0, False))
        self.assertFalse(a[1].read)                                    # it failed
        self.assertTrue(a[2].read)

    def test_the_worth_of_an_answer_by_hand(self):
        year, ((got, some), _) = self.runs(said("/a/"))
        field, channel = Field(year), material.Channel(year)
        seen = []

        def who(arm, step):
            seen.append((step.n, list(arm.owner), step.free))
            return telling(said("/a/"))(arm, step)
        loop.play(field, channel, who, most=12)
        for (n, owner, free), a in zip(seen, some, strict=True):
            region = field.holds("/a/") & free if field.holds("/a/") >> n.k & 1 else (
                field.holds("/a/") & free | 1 << n.k)
            gain = 0
            for q in range(n.j + 1, min(n.j + 1 + plan.WINDOW, len(year.arrivals))):
                k, right = field.bit[year.arrivals[q].path], year.arrivals[q].owner
                gives = n.owner if region >> k & 1 else owner[k]
                gain += (gives == right) - (owner[k] == right)
            self.assertEqual(a.worth[B.MODEL], gain)
        self.assertTrue(any(a.worth[B.MODEL] for a in some))


class TestTheClauses(unittest.TestCase):

    def test_over_nothing_none_holds_but_the_one_over_the_lists(self):
        self.assertEqual([k for k, v in holds().items() if v], ["B9"])
        self.assertFalse(any(c["holds"] for c in B.clauses([])))

    def test_b1_three_for_two(self):
        some = [asked(model=True)] * 2
        self.assertTrue(holds(*some, *[asked(line=True)] * 3)["B1"])
        self.assertFalse(holds(*some, *[asked(line=True)] * 2)["B1"])
        self.assertFalse(holds(*some, *[asked(line=True, can=False)] * 9)["B1"])
        self.assertFalse(holds(*some, *[asked(line=True, model=True, same=True)] * 9)["B1"])

    def test_b2_and_b4_where_it_cannot(self):
        cannot = dict(can=False)
        some = [asked(model=True, **cannot)] * 9 + [asked(line=True, **cannot)] * 3
        self.assertTrue(holds(*some)["B2"])
        self.assertFalse(holds(*some, asked(line=True, **cannot))["B2"])
        self.assertTrue(holds(*some, *[asked(widest=True, **cannot)] * 9)["B4"])
        self.assertFalse(holds(*some, *[asked(widest=True, **cannot)] * 8)["B4"])
        self.assertFalse(holds(*some, *[asked(widest=True)] * 9)["B4"])

    def test_b3_a_twentieth_over_the_better(self):
        some = [asked(line=True)] * 10 + [asked()] * 9
        self.assertTrue(holds(*some, asked(model=True, can=False))["B3"])
        self.assertFalse(holds(*some, asked(), asked(model=True, can=False))["B3"])

    def test_b5_and_b6(self):
        alone = asked(model=True)
        self.assertTrue(holds(*[asked()] * 49, alone)["B5"])
        self.assertFalse(holds(*[asked()] * 48, alone)["B5"])
        self.assertTrue(holds(*[asked()] * 9, asked(model=True, other=True))["B5"])
        both = asked(model=True, line=True, same=True)
        self.assertTrue(holds(both, asked(same=True))["B6"])
        self.assertFalse(holds(both, *[asked(same=True)] * 2)["B6"])

    def test_b7_twice_the_lead_where_it_was_quiet(self):
        many = [asked(line=True, turns=B.MANY)] + [asked(turns=B.MANY)] * 3        # 1/4
        few = [asked(line=True, turns=B.MANY - 1)]
        self.assertTrue(holds(*many, *few, asked())["B7"])                         # 1/2
        self.assertFalse(holds(*many, *few, asked(), asked())["B7"])               # 1/3
        self.assertFalse(holds(*few)["B7"])                                        # one side
        self.assertFalse(holds(asked(model=True, turns=B.MANY), asked(), asked(model=True))["B7"])

    def test_b8_and_b9(self):
        self.assertTrue(holds(asked(worth=1), asked(worth=9), asked(worth=-9), asked())["B8"])
        self.assertFalse(holds(asked(worth=1), asked(worth=-1))["B8"])
        self.assertTrue(holds(pair=1)["B9"])
        self.assertFalse(holds(pair=2)["B9"])
        self.assertFalse(holds(pair=-2)["B9"])

    def test_the_lists_a_clause_turns_on(self):
        some = [a_list_of(*[asked(line=True)] * 9, case="much"),
                a_list_of(asked(model=True), asked(line=True), case="little")]
        self.assertEqual(B.turning(some)["B1"], ["much"])


class TestTheReading(InAFolder):
    """From kept answers to the record, on lists made up here."""

    def setUp(self):
        super().setUp()
        for s in range(4):
            self.keep(a_year(s, moves=20))
        looked = [material.looked(p) for p in material.histories()]
        population = json.loads(json.dumps(sample.population(looked)))
        plan.POPULATION_PATH.write_text(json.dumps(population))
        self.jobs = run.jobs_of("session", population)
        self.assertGreaterEqual(len(self.jobs), 3)
        (done, _), _ = self.quiet(run.run_all, self.jobs, Paid(says={7: "no", 9: said("*")}))
        session = json.loads(json.dumps({"runs": [done[i] for i in range(len(done))]}))
        plan.SESSION_PATH.write_text(json.dumps(session))
        plan.RUNS_PATH.write_bytes(score.packed(
            [score.one(t).row for t in score.tasks_of(looked, session)]))
        self.record = self.out / "believe.json"
        for m in (mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED),
                  mock.patch.object(B, "RECORD", self.record),
                  mock.patch.object(B, "DEVELOPMENT", 1), mock.patch.object(gates, "WORKERS", 2),
                  mock.patch.dict("os.environ", {"REAL_MODEL_KEPT": str(plan.KEPT)})):
            self.patch(m)

    def test_whole(self):
        for how in ("--dry-run", "--development"):
            (code, _) = self.quiet(B.main, [how])
            self.assertEqual(code, 0)
            self.assertFalse(self.record.exists())
        code, out = self.quiet(B.main, [])
        self.assertEqual(code, 0, out)
        raw = self.record.read_text()
        self.assertNotRegex(raw, r"/[ab]/|c\.md|@[a-z]|because")       # no path, owner or word
        got = json.loads(raw)
        self.assertTrue(got["provenance"].startswith("POST-RUN"))
        self.assertFalse(got["adjudicates"])
        self.assertEqual(len(got["by_list"]), len(self.jobs) - 1)
        for part in (got, got["development"]):
            some = list(map(B.back, part["by_list"]))
            self.assertEqual(json.loads(json.dumps(B.plain(B.clauses(some)))), part["expectation"])
            self.assertEqual(json.loads(json.dumps(B.plain(B.tables(some)))), part["readings"])
            self.assertEqual(B.turning(some), part["turns_without"])

    def test_an_answer_changed_after_the_fact_is_a_gate_that_fails(self):
        job = self.jobs[0]
        lines = job.answers.read_text().splitlines()
        row = json.loads(lines[1])
        row["payload"] = {"said": said("/nowhere/")}
        job.answers.write_text("\n".join([lines[0], json.dumps(row), *lines[2:]]) + "\n")
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            self.quiet(B.main, [])
        self.assertFalse(self.record.exists())

    def test_a_history_that_is_another_is_a_gate_that_fails(self):
        job = self.jobs[0]
        lines = job.answers.read_text().splitlines()
        header = json.loads(lines[0])
        job.answers.write_text("\n".join([json.dumps(header | {"draw": 9}), *lines[1:]]) + "\n")
        with self.assertRaisesRegex(SystemExit, "a gate failed"):
            self.quiet(B.main, ["--dry-run"])

    def test_without_the_answers_or_the_signature_it_refuses(self):
        with mock.patch.object(plan, "ANSWERS", self.out / "none"):
            with self.assertRaisesRegex(SystemExit, "kept answers are not in"):
                B.main([])
        with mock.patch.object(plan, "refuse_unsigned", side_effect=SystemExit("unsigned")), \
                mock.patch.object(score, "committed", side_effect=AssertionError):
            with self.assertRaisesRegex(SystemExit, "unsigned"):
                B.main([])


class TestTheRecord(unittest.TestCase):

    def test_it_says_what_it_is(self):
        self.assertIn("POST-RUN", B.__doc__)
        self.assertEqual(str(B.RECORD), "results_real_model/believe.json")

    @unittest.skipUnless((REPO / B.RECORD).exists(), "the reading has not run")
    def test_the_committed_clauses_again_from_the_committed_counts(self):
        got = json.loads((REPO / B.RECORD).read_text())
        stage = {x["case"]: x for x in score.committed(REPO / plan.RUNS_PATH) if "right" in x}
        order = B.drawn(list(stage))
        for part, cases in ((got, order[B.DEVELOPMENT:]),
                            (got["development"], order[:B.DEVELOPMENT])):
            some = list(map(B.back, part["by_list"]))
            self.assertEqual([x.case for x in some], cases)
            self.assertEqual([len(x.asked) for x in some], [len(stage[c]["asked"]) for c in cases])
            self.assertEqual(json.loads(json.dumps(B.plain(B.clauses(some)))), part["expectation"])
            self.assertEqual(json.loads(json.dumps(B.plain(B.tables(some)))), part["readings"])


if __name__ == "__main__":
    unittest.main()
