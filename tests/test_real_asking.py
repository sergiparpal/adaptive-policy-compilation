"""
PLAN_REAL_ASKING.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, §7's digests, §1's counts and §0's two tables, by value and as
    the plan prints them, so that moving one after a figure exists is visible in a diff;
    and what closed plans define, imported from them as the same objects.
  * The gate: it counts every signature line, a line left blank in any way is unsigned,
    and the stage exits on an unsigned plan before it reads or writes anything.
  * That a new list is played in the stage alone.
  * The reviewers: how often one fails, that the same file at the same arrival fails alike
    whoever asks, and what becomes of a reply and of a check.
  * `asks`: the pattern written counts no file that had not been seen, and the rest of it is
    the closed reading's. `checks`: what a complaint buys, and when it is spent.
  * Every program against a second version, on made-up lists with known answers and on random
    histories; and a run that comes out the same from its replies alone.
  * The rows at their edges, the thin label both ways, each reading, and the stage whole from
    histories made up to the record as `tests/test_prose_tables.py` reads it.

**No test here opens a history of the drafter's, which are not in the repository; none
reads a figure of a row, and none says whether the plan is signed.**
"""

from __future__ import annotations

import ast
import gzip
import json
import random
import re
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from real_asking import fetch, gates, material, plain, plan, play, rows, score
from real_asking.play import Arm
from real_capable import asking, unsure
from real_drift import plan as RD
from real_drift.gates import decisions
from real_drift.material import row, sha
from real_model import loop
from real_model import material as OM_material
from real_model import plan as OM
from tests import test_prose_tables as PT

REPO = Path(__file__).resolve().parent.parent
TEXT = (REPO / plan.PLAN).read_text()
FLAT = re.sub(r"\s+", " ", TEXT)
EVERY = [f"{x}/{y}/{z}" for x in "ab" for y in "ab" for z in ("c.md", "d.go", "e.md")] + [
    f"{x}/{y}" for x in "ab" for y in ("c.md", "d.go")] + ["c.md", "d.go", "Makefile"]
PATTERNS = ("*", "/a/", "/b/", "/a/b/", "/b/a/", "b", "*.md", "/a/*.go", "/b/a", "/a/b/c.md")


def a_list(rng: random.Random) -> str:
    out = ["* @r"] if rng.random() < .5 else []
    for _ in range(rng.randint(1, 5)):
        who = rng.choice("rstn")
        out.append(rng.choice(PATTERNS) + ("" if who == "n" else f" @{who}"))
    return "\n".join(out)


def a_year(seed: int, n: int = 120, case: str | None = None) -> dict:
    """A random year whose list moves now and then."""
    rng = random.Random(seed)
    files = [rng.choice(EVERY) for _ in range(n)]
    moves = sorted({0, *rng.sample(range(1, n), 4)})
    return {"repo": case or f"made/up{seed}", "start": "s", "end": "e",
            "first": sorted({"CODEOWNERS", *rng.sample(EVERY, 9)}),
            "last": sorted({"CODEOWNERS", *files}),
            "commits": [[str(k), 0, [f]] for k, f in enumerate(files, 1)],
            "versions": [[k, a_list(rng)] for k in moves]}


def narrower(arm: plain.Arm, path: str, owner: tuple) -> str | None:
    """The second version's `widest` as it was first written, blind to such a file."""
    two, out = (arm.list.owner(path), owner), None
    for folder in plain.folders(path)[:-1]:
        if any(arm.list.owner(p) not in two for p in arm.holding[folder]):
            break
        out = folder
    return out


def write(path: Path, h: dict) -> None:
    path.write_bytes(gzip.compress(json.dumps(h).encode()))


class TestTheConstants(unittest.TestCase):

    def test_the_lines_and_the_programs_numbers(self):
        self.assertEqual(plan.LINES, {"AK-a": F(1, 2), "AK-b": F(1, 100), "AK-c": 0,
                                      "AK-d": F(1, 2), "AK-e": F(1, 100), "AK-f": F(9, 10)})
        self.assertEqual((plan.QUESTIONS, plan.WEIGHS, plan.ENOUGH, plan.CHECKS, plan.CLOSED_WEIGHS),
                         (3, 9, F(9, 10), 2, 50))
        self.assertEqual((plan.UNKNOWN, plan.MISTAKEN, plan.LESS_MISTAKEN, plan.MORE_MISTAKEN,
                          plan.REVIEWERS), (F(1, 4), F(1, 10), F(1, 20), F(1, 5), 3))
        self.assertEqual((plan.FAILS_SEED, plan.AT_A_CHECK, plan.ARITHMETIC_SEED, plan.TIMES),
                         ("PLAN_REAL_ASKING/rehearsal/{case}/{draw}/{reviewer}/{arrival}/{file}",
                          "check", "PLAN_REAL_ASKING/arithmetic/{row}", 2000))

    def test_the_programs(self):
        self.assertEqual(play.FREE, ("untouched", "table", "folder", "told", "checked", "climbs",
                                     "line", "widest", "pair"))
        self.assertEqual([tuple(a) for a in play.ROWS], [
            ("asks", "knows"), ("checks", "knows"), ("hears all", "nobody"), ("never errs", "nobody"),
            ("asks", "fails"), ("checks", "fails")])
        self.assertEqual(sum(a.copies for a in play.ARMS) * len(plan.DRAWS), 132)
        self.assertEqual(len(set(play.ARMS)), len(play.ARMS))
        self.assertEqual({a.program for a in play.TWICE}, {"asks", "checks"})

    def test_what_closed_plans_define(self):
        for name in ("LEAST_ARRIVALS", "ARRIVALS", "COVERAGE", "DRAWS", "WINDOW", "PRICE"):
            self.assertIs(getattr(plan, name), getattr(RD, name), name)
        for name in ("QUARTER", "FLAG", "SHORT", "ALL", "SINCE"):
            self.assertIs(getattr(plan, name), getattr(OM, name), name)
        self.assertEqual((plan.LEAST_ARRIVALS, plan.ARRIVALS, plan.COVERAGE, plan.DRAWS, plan.WINDOW,
                          plan.PRICE, plan.QUARTER, plan.FLAG, plan.FLAG_DRAW, plan.SHORT, plan.ALL,
                          plan.SINCE), (200, 2000, .5, (0, 1, 2), 500, 3, 4, F(1, 20), 0, 400, 60, 2))
        self.assertEqual((plan.QUESTIONS, plan.ENOUGH, plan.CLOSED_WEIGHS, plan.WEIGHS),
                         (asking.MOST, asking.SURE, asking.UNLIKELY, unsure.WARY))

    def test_the_plan_prints_them(self):
        n = plan.DIGESTS
        for said in ("`AK_A = AK_D = 1/2`", "`AK_B = AK_E = 0.01`", "`AK_C = 0`", "`AK_F = 9/10`",
                     *(x[1] for x in n.values()), plan.RUNS_SHA, f"{plan.RUNS:,} runs",
                     f"| the {n['histories'][0]} histories |", f"| the {n['flagged'][0]} flagged |",
                     f"| the {n['rehearsed'][0]} rehearsed |", f"`{plan.FAILS_SEED}`",
                     f"`{plan.ARITHMETIC_SEED}`"):
            self.assertIn(said, FLAT, said)
        for name, line in plan.LINES.items():
            edge = {F(1, 100): "0.01"}.get(line, str(line))
            self.assertRegex(TEXT, rf"(?m)^\| \*\*{name}\*\* .*\*\*≥ {edge}\*\* \| "
                                   rf"\*\*< {edge}\*\* \|$")

    def test_the_counts_as_the_plan_prints_them(self):
        n, taken = plan.COUNTS["lists"], plan.COUNTS["flagged"]
        steps = [int(x.replace(",", "").strip("*")) for x in re.findall(
            r"(?m)^\| .+ \| (\**[\d,]+\**) \|$", TEXT.split("| step | repositories |")[1]
            .split("\n\n")[0])]
        self.assertEqual(steps, [*plan.FRAME, n["histories"], n["startable"], n["flagged"]])
        for name, want in (("arrivals in the year", taken["arrivals"]),
                           ("lines when the year began", taken["lines"]),
                           ("files when the year began", taken["files"]),
                           ("notices in the first quarter, in the first draw",
                            plan.COUNTS["first quarter"]["notices"]),
                           ("of its arrivals, said to be wrong",
                            plan.COUNTS["first quarter"]["said wrong"])):
            cell = next(x for x in TEXT.splitlines() if x.startswith(f"| {name} |"))
            cell = cell.split(" | ")[1].strip(" |")
            self.assertEqual([float(x.replace(",", "")) for x in cell.split(", ")],
                             [round(x, 3) for x in want], name)
        said = plan.COUNTS["said"]
        for words in (f"**They have {said['arrivals after it']:,} arrivals after the first quarter**, "
                      f"and {taken['full']} of the lists have the full 2,000.",
                      f"{['None', 'One', 'Two', 'Three', 'Four'][said['short']]} have fewer than 400",
                      f"`AK-a` and `AK-d` hold from {-(-n['flagged'] // 2)} of the {n['flagged']}, "
                      f"and `AK-f` from {-(-9 * n['flagged'] // 10)}."):
            self.assertIn(words, FLAT, words)

    def test_the_rehearsal_as_the_plan_prints_it(self):
        printed = {}
        for line in TEXT.split("| program | decided right, median |")[1].split("\n\n")[0].splitlines():
            cells = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(cells) == 7 and cells[1][:2] == "0.":
                name = re.sub(r"[*`]", "", cells[0]).replace(", asking one who fails",
                                                              ", the reviewer fails")
                name += ", the reviewer knows" if name in ("asks", "checks") else ""
                printed[name] = (cells[1], cells[2].replace("−", "-"), cells[3], int(cells[4]),
                                 *cells[5:])
        self.assertEqual(printed, plan.REHEARSAL["table"])
        got, n = plan.REHEARSAL["above_every_free_rule"], plan.DIGESTS["rehearsed"][0]
        for words in (f"the program is above every free rule on "
                      f"{got['asks, fifty a reply, the reviewer knows']} lists when the reviewer "
                      f"knows, and on {got['asks, fifty a reply, the reviewer fails']} when they fail",
                      f"With one question it is so on {got['asks 1, the reviewer knows']}",
                      f"nine still weighs too much: {got['asks, the reviewer fails 1/5']}",
                      f"the {n} are {plan.REHEARSAL['repositories']} repositories"):
            self.assertIn(words, FLAT, words)
        self.assertEqual(sum(plan.REHEARSAL["lists"].values()), n)

    def test_the_arithmetic_as_the_plan_prints_it(self):
        printed = {}
        for cells in re.findall(r"(?m)^\| `(AK-[a-f])` \| ([^|]+) \| ≥ [\d./]+ \| ([\d.]+) \| ([\d.]+) "
                                r"\| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", TEXT):
            printed[cells[0]] = tuple(x.replace("−", "-") for x in cells[1:])
        self.assertEqual(printed, plan.ARITHMETIC)


class TestTheGate(unittest.TestCase):

    def signed(self, *said: str) -> dict:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "PLAN_X.md"
            path.write_text("# a plan\n\n" + "\n".join(said) + "\n")
            return plan.gate_signature(path)

    def test_it_reads_this_plan_and_counts_every_line(self):
        self.assertEqual(plan.PLAN, Path("PLAN_REAL_ASKING.md"))
        self.assertEqual(plan.gate_signature()["found"], plan.MIN_SIGNATURES)
        name = "**Signed by Sergi: Sergi Parpal (date: 2027-01-02)**"
        self.assertTrue(self.signed(name)["passes"])
        self.assertFalse(self.signed()["passes"])
        self.assertFalse(plan.gate_signature(Path("no such plan.md"))["passes"])
        for blank in ("**Signed by Sergi: ______ (date: ____)**", "**Signed by Sergi:  (date: )**",
                      "**Signed by Sergi: (date: 2027-01-02)**", "**Signed by Sergi: Sergi**",
                      "**Signed by Sergi: Sergi (date: ____)**"):
            self.assertFalse(self.signed(blank)["passes"], blank)
            got = self.signed(name, blank)
            self.assertEqual((got["passes"], got["found"], got["unsigned"]), (False, 2, 1), blank)

    def test_unsigned_nothing_is_read_and_nothing_is_written(self):
        with mock.patch.object(plan, "gate_signature",
                               return_value={"passes": False, "found": 1, "unsigned": 1}), \
                mock.patch.object(gates, "run_all") as ran, \
                mock.patch.object(material, "histories") as read, \
                self.assertRaisesRegex(SystemExit, "REFUSED"):
            score.main([])
        ran.assert_not_called()
        read.assert_not_called()

    def test_a_failed_check_writes_nothing(self):
        bad = {"passes": False, "what": "", "problems": ["x"], "suite": {}, "found": 1,
               "unsigned": 0, "lists_played_twice": 0, "made_up_lists": 0}
        checks = gates.Checks(bad, bad, bad, bad, {"seconds": 0}, [], [])
        with mock.patch.object(plan, "refuse_unsigned", return_value={}), \
                mock.patch.object(gates, "run_all", return_value=checks), \
                mock.patch.object(gates, "spread") as played, mock.patch("builtins.print"), \
                self.assertRaisesRegex(SystemExit, "blocking check failed"):
            score.main([])
        played.assert_not_called()

    def test_a_new_list_is_played_in_the_stage_alone(self):
        """The checks look at its first quarter, by the closed plan's own reading, and play none.
        After the verdicts a POST-RUN reading plays them too (`failures.the_28`)."""
        named = {f.name for f in (REPO / "real_asking").glob("*.py")
                 for node in ast.walk(ast.parse(f.read_text()))
                 if isinstance(node, ast.Attribute) and node.attr in ("new", "new_runs")}
        self.assertEqual(named, {"score.py"})
        self.assertIs(material.looked, OM_material.looked)
        with tempfile.TemporaryDirectory() as d, mock.patch.object(play, "played") as played, \
                mock.patch.object(material, "Opened") as opened, \
                mock.patch.object(plain, "Year") as long:
            write(Path(d) / "x.json.gz", a_year(1, 220))
            got = gates.look(Path(d) / "x.json.gz")
        self.assertEqual((got.case, got.arrivals, len(got.notices)), ("made/up1", 220, 3))
        for never in (played, opened, long):
            never.assert_not_called()

    def test_no_module_knows_the_hidden_policy(self):
        for f in (REPO / "real_asking").glob("*.py"):
            self.assertNotIn("hidden_policy", f.read_text(), f.name)


class TestTheReviewers(unittest.TestCase):

    def person(self, who: str, copy: int = 0) -> play.Person:
        knows = mock.Mock()
        knows.owned.return_value = 0b0101
        return play.Person(knows, who, ("o/r", 0, copy))

    def test_how_often_they_fail(self):
        for who, wrong in ((play.KNOWS, 0), (play.FAILS, .075), (play.LESS, .0375), (play.MORE, .15)):
            p = self.person(who)
            for j in range(4000):
                p.fate(j, 7)
            unknown = 0 if who == play.KNOWS else .25
            self.assertAlmostEqual(p.silent / 4000, unknown, delta=.03)
            self.assertAlmostEqual(p.wrong / 4000, wrong, delta=.02)

    def test_the_same_file_at_the_same_arrival_fails_alike(self):
        one, two, other = self.person(play.FAILS), self.person(play.FAILS), self.person(play.FAILS, 1)
        mine = [one.fate(j, j % 5) for j in range(200)]
        self.assertEqual(mine[::-1], [two.fate(j, j % 5) for j in reversed(range(200))])
        self.assertNotEqual(mine, [other.fate(j, j % 5) for j in range(200)])
        u = random.Random("PLAN_REAL_ASKING/rehearsal/o/r/0/0/3/check").random()
        self.assertEqual(play.lot("o/r", 0, 0, 3, plan.AT_A_CHECK), u)

    def test_what_they_say(self):
        n = loop.Notice(4, 0, ("@a",), 0, 0)
        sure = self.person(play.KNOWS).of(n)
        self.assertEqual([sure(k) for k in range(4)], [True, False, True, False])
        p = self.person(play.FAILS)
        for fate, want in (((True, False), [True, False]), ((True, True), [False, True]),
                           ((False, False), [None, None])):
            with mock.patch.object(p, "fate", return_value=fate):
                self.assertEqual([p.of(n)(k) for k in (0, 1)], want)
        self.assertEqual(p.about, [(4, 0), (4, 1)] * 3)

    def test_what_a_complaint_buys(self):
        """Each of the owners in force is `@now`, and the channel hears arrivals 2 and 5."""
        year = mock.Mock()
        year.case, year.arrivals = "o/r", [mock.Mock(path=f"f{k}") for k in range(12)]
        now, was, x = ("@now",), ("@was",), ("@x",)

        def channel(*fates) -> material.Checked:
            some = iter(fates)
            with mock.patch.object(material.Heard, "__init__", lambda self, *a: None):
                c = material.Checked(year, 0, lambda j, at: next(some))
            c.in_force = [SimpleNamespace(owner=now)] * 12
            c.hears_all, c.after, c.times = False, 1, 0
            c.hear([k in (2, 5) for k in range(12)])
            return c
        good, lost, bad = (True, False), (False, False), (True, True)
        c = channel(good, good)
        self.assertEqual([c.notice(j, was) for j in range(5)], [None, None, now, now, now])
        self.assertEqual((c.checked, c.times), ([3, 4], 1))
        self.assertIsNone(c.notice(6, was))                             # both were spent
        c = channel(good, good, good, good)                             # a second complaint buys two
        self.assertEqual([c.notice(j, was if j in (2, 5) else now) for j in range(2, 9)],
                         [now, None, None, now, None, None, None])
        self.assertEqual(c.checked, [3, 4, 6, 7])
        c = channel(lost, bad)
        self.assertEqual([c.notice(2, was), c.notice(3, x), c.notice(4, x)], [now, None, None])
        c = channel(bad, bad)                                           # right ones given away
        c.in_force[4] = SimpleNamespace(owner=x)
        self.assertEqual([c.notice(2, was), c.notice(3, now), c.notice(4, x)], [now, was, now])


class TestThePrograms(unittest.TestCase):

    def test_the_made_up_lists(self):
        self.assertEqual(gates.worked(), [])
        for m in gates.MADE_UP:
            self.assertEqual(set(m.right), {a.program for a in (*map(Arm, play.FREE), *play.ROWS)})
            self.assertEqual({len(x) for x in m.right.values()}, {len(m.files.split())})
        with mock.patch.object(gates, "MADE_UP", [gates.MADE_UP[0]._replace(
                right=gates.MADE_UP[0].right | {"asks": "0" * 8})]):
            self.assertEqual(len(gates.worked()), 2)

    def test_the_two_versions_on_random_histories(self):
        every = (*map(Arm, play.FREE), *play.ROWS)
        notices = 0
        for seed in range(14):
            h = a_year(seed)
            opened = material.Opened(h)
            runs = [play.run_of(opened, a, 0) for a in every]
            notices += runs[9]["replies"]
            for a in every[:6]:                                         # their complaints were not kept
                got = plain.Year(h).play(a.program)
                self.assertEqual(got, decisions(runs[every.index(a)]["right"], 120), (seed, a))
            self.assertEqual(gates.apart(h, runs, 120, every[6:]), [], seed)
        self.assertGreater(notices, 100)

    def test_a_file_that_had_a_later_folders_name(self):
        """`a/b` is a file at the start, and then there are files under it: it counts as in the
        folder in both versions, and the folder's pattern does not hold it."""
        parted = 0
        for seed in range(10):
            h = a_year(seed)
            for key in ("first", "last"):
                h[key] = sorted({*h[key], "a/b", "b"})
            for k in range(3, 120, 9):
                h["commits"][k][2] = [("a/b", "b")[k % 2]]
            opened = material.Opened(h)
            self.assertGreater(opened.field.beneath("a/b"), opened.field.holds("/a/b/"))
            runs = [play.run_of(opened, a, 0) for a in play.ROWS]
            self.assertEqual(gates.apart(h, runs, 120, play.ROWS), [], seed)
            with mock.patch.object(plain.Arm, "widest", narrower):
                parted += bool(gates.apart(h, runs, 120, play.ROWS))
        self.assertGreater(parted, 0)

    def test_the_second_version_shares_no_code_with_the_first(self):
        """It stands on the closed plans' second versions, and on nothing else of the tree."""
        named = set()
        for node in ast.walk(ast.parse((REPO / "real_asking/plain.py").read_text())):
            if isinstance(node, ast.ImportFrom):
                named |= {f"{node.module}.{x.name}" if "." not in node.module else node.module
                          for x in node.names}
            elif isinstance(node, ast.Import):
                named |= {x.name for x in node.names}
        self.assertEqual(named, {"__future__.annotations", "random", "real_drift.plain",
                                 "real_model.plain"})

    def test_a_second_version_that_parts_is_named(self):
        h, opened = a_year(3), material.Opened(a_year(3))
        for a in play.TWICE:
            r = play.run_of(opened, a, 0)
            for other in ({"right": format(int(r["right"], 16) ^ 1, "x")},
                          {"notices": r["notices"] + 1}, {"replies": r["replies"] + 1}):
                self.assertEqual(gates.apart(h, [r | other], 120), [rows.name_of(a)])
            self.assertEqual(gates.apart(h, [r | {"draw": 1, "right": "0"}], 120), [])

    def test_no_program_counts_a_file_that_has_not_come(self):
        """Files that are in the repository a year later, and that no change had brought: the
        closed choice of a pattern moved with them, and nothing here does."""
        mine: dict[bool, list] = {}
        his: dict[bool, list] = {}
        for more in (False, True):
            mine[more], his[more] = [], []
            for seed in range(8):
                h = a_year(seed)
                h["last"] = sorted({*h["last"], *(f"{x}/{k}{e}" for x in ("a", "a/b", "b/a", "q")
                                                  for k in range(9) for e in (".md", ".go", "")
                                                  if more)})
                opened = material.Opened(h)

                def who(arm, step):
                    some = play.answers_at(arm, step, opened.endings)
                    mine[more].append(list(some.values()))
                    his[more].append(list(asking.answers_at(arm, step, opened.endings).values()))
                    yield [next(iter(some.values()))]
                loop.play(opened.field, material.Heard(opened.year, 0), who, plan.NO_LIMIT)
                mine[more].append([(r["right"], r["notices"], r["replies"]) for r in (
                    play.run_of(opened, Arm(a, "knows"), 0) for a in ("asks", "checks"))])
                mine[more].append(plain.Year(h).play("asks"))
        self.assertGreater(len(his[True]), 50)
        self.assertEqual(mine[False], mine[True])
        self.assertNotEqual(his[False], his[True])

    def test_an_answer_is_written_by_the_narrowest_pattern(self):
        def who(arm, step):
            n, me = step.n, 1 << step.n.k
            there = arm.field.known[n.j] & ~n.above
            some = play.answers_at(arm, step, opened.endings)
            his = asking.answers_at(arm, step, opened.endings)
            self.assertEqual(list(some), list(his))
            for mask, said in some.items():
                holds = arm.field.holds(said)
                self.assertEqual(holds & step.free | me, mask)
                self.assertLessEqual((holds & there).bit_count(),
                                     (arm.field.holds(his[mask]) & there).bit_count())
            yield [list(some.values())[-1]]
        for seed in range(8):
            opened = material.Opened(a_year(seed))
            loop.play(opened.field, material.Heard(opened.year, 0), who, plan.NO_LIMIT)

    def test_nothing_but_its_replies_brings_the_truth(self):
        for seed in range(4):
            h = a_year(seed)
            opened = material.Opened(h)
            for a in (Arm("asks", "knows"), Arm("asks", "fails"), Arm("checks", "fails"),
                      Arm("hears all")):
                self.assertTrue(gates.by_its_replies_alone(h, opened, a), (seed, a))
        text = Path(REPO / "real_asking/play.py").read_text()
        asks = text[text.index("class Asks:"):text.index("# A run")]
        for name in ("force", "in_force", "owned", "region", "Year"):
            self.assertNotIn(name, asks)

    def test_a_leak_is_caught(self):
        """An asker that peeks at the list in force has no list to peek at the second time."""
        h = a_year(2)

        class Peeks(play.Asks):
            def __call__(self, arm, step):
                self.opened.force.region(step.n.j)
                yield from super().__call__(arm, step)
        with mock.patch.object(play, "Asks", Peeks), self.assertRaises(AttributeError):
            gates.by_its_replies_alone(h, material.Opened(h), Arm("asks", "knows"))

    def test_what_a_run_keeps(self):
        opened = material.Opened(a_year(4))
        for a in play.ARMS:
            r = play.run_of(opened, a, 1, a.copies - 1)
            self.assertEqual(tuple(r), play.RUN)
            self.assertLessEqual(r["silent"] + r["wrong"], r["replies"])
            if a.program.startswith("asks"):
                self.assertEqual(sum(r["did"].values()), r["notices"])
                self.assertLessEqual(r["replies"], plan.QUESTIONS * r["notices"])
                continue
            self.assertEqual(r["did"], {})
            self.assertEqual(bool(r["replies"]), a.program == "checks" and bool(r["notices"]))
        text = json.dumps(play.played(opened))
        for word in ("c.md", "@r", "/a/"):
            self.assertNotIn(word, text)

    def test_which_arrivals_had_been_asked_about(self):
        opened = mock.Mock(bits=[3, 1, 3, 2, 1, 3])
        self.assertEqual(play.met(opened, [(1, 3), (4, 3), (4, 1), (4, 2)]), format(0b001001, "x"))

    def test_the_arms_hear_what_they_are_said_to(self):
        opened, person = material.Opened(a_year(1)), mock.Mock()
        for a in play.ARMS[6:]:
            channel = play.channel_of(opened, a.program, 0, person)
            self.assertEqual(all(channel.speaks[channel.after:]), a.program.endswith("hears all"), a)
            self.assertEqual(isinstance(channel, material.Checked), a.program == "checks")
        weighs = {a.program: (w.most, w.weighs) for a in play.ARMS if isinstance(
            w := play.who_answers(opened, a.program, 0, person), play.Asks) and a.program in (
                "asks", "asks 1", "asks 2", "asks, fifty a reply", "asks, hears all")}
        self.assertEqual(weighs, {"asks": (3, 9), "asks 1": (1, 9), "asks 2": (2, 9),
                                  "asks, fifty a reply": (3, 50), "asks, hears all": (3, 9)})
        self.assertIs(play.let_through(loop.the_line), loop.the_line)   # and so behind the check


def counted(case: str = "o/r", n: int = 400, nobody_of: int = 0, group: str = material.NEW, **has
            ) -> dict:
    """A list as numbers; the last `nobody_of` arrivals are nobody's."""
    return {"case": case, "group": group, "arrivals": n, "lines": 9, "files": 99,
            "notices": [30, 30, 30], "nobody": format((1 << nobody_of) - 1, "x")} | has


def a_read(case: str = "o/r", n: int = 400, has: dict | None = None, met: int = 0, nobody_of: int = 0,
           **right: int) -> rows.Read:
    """A list where a program decided right its last so many arrivals: `asks` and `checks` by the
    reviewer who knows, `asks_fails` and `checks_fails` by the other, and the free rules none."""
    runs = []
    for a in play.ARMS:
        name = a.program.replace(" ", "_") + ("_fails" if a.reviewer == play.FAILS else "")
        for d in plan.DRAWS:
            for c in range(a.copies):
                runs.append({"case": case, "draw": d, "program": a.program, "reviewer": a.reviewer,
                             "copy": c, "right": format((1 << right.get(name, 0)) - 1, "x"),
                             "notices": 2, "replies": 5 if a.program[:4] == "asks" else 4,
                             "silent": 0, "wrong": 0,
                             "met": format((1 << met) - 1 if a.program == "asks" else 0, "x"),
                             "did": {"somebody|another|01": 2} if a.program[:4] == "asks" else {}})
    return rows.Read(counted(case, n, nobody_of, **(has or {})), runs)


class TestTheRows(unittest.TestCase):

    def test_a_lists_share_is_over_its_draws_and_its_reviewers(self):
        r = a_read(asks=150, pair=120, checks=90)
        self.assertEqual((r.right(Arm("asks", "knows")), r.best()), (F(1, 2), Arm("pair")))
        self.assertEqual(r.over(Arm("asks", "knows"), None), F(30, 300))
        fails = Arm("asks", "fails")
        for d, row_ in enumerate(r.bits[fails, "right"]):
            r.bits[fails, "right"][d] = [(1 << 30 * (c + 1)) - 1 for c, _ in enumerate(row_)]
        self.assertEqual(r.right(fails), F(60, 300))
        self.assertEqual(r.over(fails, Arm("pair")), F(-60, 300))

    def test_only_what_came_after_the_first_quarter(self):
        r = a_read(asks=400)
        self.assertEqual((r.later.bit_count(), r.right(Arm("asks", "knows"))), (300, 1))
        self.assertEqual([a_read(n=7).quarter(q).bit_count() for q in range(4)], [1, 2, 2, 2])
        self.assertEqual(sum(r.quarter(q) for q in rows.QUARTERS), r.later)
        self.assertEqual(a_read(n=7).later, (1 << 6) - 1)

    def test_level_counts_against_a_and_d_and_for_f(self):
        for name, asks in (("AK-a", "asks"), ("AK-d", "asks_fails")):
            some = [a_read(f"o/{k}", widest=9, **{asks: 9 + (k < 2)}) for k in range(4)]
            r = rows.adjudicated(name, some)
            self.assertEqual((r["holds"], r["thin"], r["value"]["lists"]), (True, True, 2), name)
            self.assertFalse(rows.adjudicated(name, some[1:])["holds"])
        some = [a_read(f"o/{k}", climbs=9, asks_fails=9 - (k < 1)) for k in range(10)]
        r = rows.adjudicated("AK-f", some)
        self.assertEqual((r["holds"], r["thin"], r["value"]["exact"]), (True, True, "9/10"))
        self.assertFalse(rows.adjudicated("AK-f", some[:9])["holds"])

    def test_every_free_rule_stands_against_it(self):
        for name in play.FREE:
            r = rows.adjudicated("AK-a", [a_read(asks=50, **{name: 50})])
            self.assertEqual((r["holds"], r["value"]["lists"]), (False, 0), name)
        for other in ("checks", "hears_all", "never_errs"):
            self.assertTrue(rows.adjudicated("AK-a", [a_read(asks=50, **{other: 90})])["holds"])

    def test_each_line_from_both_sides(self):
        for name, a, b, on in (("AK-b", "asks", "checks", 3), ("AK-c", "asks", "hears_all", 0),
                               ("AK-e", "asks_fails", "checks_fails", 3)):
            for more in (0, -1, 1):
                r = rows.adjudicated(name, [a_read(**{a: 20 + on + more, b: 20})])
                self.assertEqual((r["holds"], r["holds_at"]), (more >= 0, ">="), (name, more))

    def test_thin_both_ways(self):
        for n, of, held, thin in ((4, 4, True, False), (2, 4, True, True), (1, 4, False, False),
                                  (1, 3, False, True), (3, 5, True, False)):
            r = rows.adjudicated("AK-a", [a_read(f"o/{k}", asks=k < n) for k in range(of)])
            self.assertEqual((r["holds"], r["thin"]), (held, thin), (n, of))

    def test_the_verdicts_as_the_prose_test_reads_them(self):
        got = rows.verdicts([a_read(f"o/{k}", asks=30, checks=20, hears_all=31, asks_fails=5,
                                    checks_fails=4, climbs=6) for k in range(3)])
        self.assertEqual({n: PT.verdict(r) for n, r in got.items()}, {
            "AK-a": PT.HOLDS, "AK-b": PT.HOLDS, "AK-c": PT.REFUTED, "AK-d": PT.REFUTED,
            "AK-e": PT.REFUTED, "AK-f": PT.REFUTED})
        self.assertEqual({PT.verdict(r) for r in rows.verdicts([]).values()}, {PT.NONE})

    def test_without_the_files_asked_about(self):
        """The last 60 arrivals had been asked about, and they were what `asks` had over `pair`."""
        r = a_read(asks=160, pair=100, met=60)
        self.assertEqual(r.over(Arm("asks", "knows"), None), F(60, 300))
        self.assertEqual(rows.unmet(r, rows.ROWS["AK-a"]), F(60, 240))
        for d in plan.DRAWS:
            r.bits[Arm("pair"), "right"][d][0] = ((1 << 100) - 1) << 60
        self.assertEqual(rows.unmet(r, rows.ROWS["AK-a"]), 0)

    def test_the_readings(self):
        some = [a_read("o/a", nobody_of=100, asks=150, pair=90, climbs=95, checks=99, asks_1=96,
                       asks_fails=94, hears_all=150),
                a_read("o/b", n=300, asks=10, line=20, climbs=11, has={"notices": [30, 1, 30]}),
                a_read("o/c", asks=10, checks_fails=300)]
        got = rows.readings(some, [a_read("s/a", has={"group": material.OF_A_YEAR}, asks=3)])
        json.dumps(got)
        self.assertEqual(set(got), {
            "programs", "asks_beside_each_free_rule", "the_best_free_rule", "replies",
            "other_askers_and_reviewers", "without_the_files_asked_about", "what_was_answered",
            "harm", "other_lists", "the_rehearsal"})
        mine = got["programs"]["asks, the reviewer knows"]
        self.assertEqual((mine["notices"], mine["replies"], mine["less_the_best_free_rule"]["above"]),
                         (6, 15, 2))
        self.assertEqual(got["programs"]["pair"]["where_nobody_owns"], .9)
        self.assertEqual(got["the_best_free_rule"], {"climbs": 1, "line": 1, "untouched": 1})
        self.assertEqual(got["asks_beside_each_free_rule"]["knows"]["line"]["below"], 1)
        self.assertEqual(got["replies"]["knows"]["checks_had_as_many"], 0)
        self.assertIsNone(got["replies"]["knows"]["AK-b"]["decimal"])
        other = got["other_askers_and_reviewers"]
        self.assertEqual(other["one question"]["AK-a"]["lists"], 1)
        self.assertEqual(set(other["wrong one time in five"]), {"AK-d", "AK-e", "AK-f"})
        self.assertEqual(got["what_was_answered"]["knows"]["somebody owns the file"],
                         {"notices": 18, "exact_before_any_question": 0, "exact_after_them": 18,
                          "put_right": 18, "misled": 0})
        self.assertEqual(got["other_lists"]["without_those_of_fewer_than_400_arrivals"]["AK-a"]["of"], 2)
        self.assertEqual(got["other_lists"]["flagged_in_every_draw"]["AK-a"]["of"], 2)
        harm = got["harm"]["knows"]
        self.assertEqual((harm["lists"], harm["turned_wrong_by_quarter"]),
                         ([["o/b", round(-1 / 225, 6)]], [0, 0, 3]))
        then = got["the_rehearsal"]
        self.assertEqual((then["rows, PLAN_REAL_DRIFT"]["AK-a"]["of"],
                          then["rows, PLAN_REAL_MODEL"]["AK-a"]["of"]), (1, 0))

    def test_a_reading_puts_another_program_in_the_place_of_asks(self):
        some = [a_read(asks=10, asks_2=40, checks=20, asks_2_fails=7, climbs=6)]
        got = rows.other_askers(some)["two questions"]
        self.assertEqual({k: v["exact"] for k, v in got.items()}, {
            "AK-a": "1", "AK-b": "1/15", "AK-c": "2/15", "AK-d": "1", "AK-e": "7/300", "AK-f": "1"})


class TestTheChecks(unittest.TestCase):

    def seen(self, seed: int, n: int = 120) -> gates.Seen:
        h = a_year(seed, n)
        opened = material.Opened(h)
        return gates.Seen(row(h), material.counted(opened, material.OF_A_YEAR, (9, 9, 9)),
                          play.played(opened, draws=(0,)), [], [])

    def test_without_the_histories_the_checks_say_so_and_fail(self):
        g, _ = gates.gate_material({"passes": True}, [], [])
        self.assertFalse(g["passes"])
        self.assertIn("the histories are not in", g["problems"][0])
        self.assertFalse(gates.gate_rehearsal([])["passes"])
        self.assertFalse(gates.gate_programs([], [])["passes"])

    def test_the_material(self):
        spent = [self.seen(9)]
        with tempfile.TemporaryDirectory() as d:
            for k in range(5):
                write(Path(d) / f"{k}.json.gz", a_year(k, 230))
            looked = sorted((gates.look(f) for f in Path(d).iterdir()), key=lambda x: x.case)
        digests = material.digests(looked) | {"rehearsed": [1, sha([spent[0].row])]}
        counts = material.counts(looked)
        self.assertEqual(counts["lists"], {"histories": 5, "startable": 5, "flagged": 3})
        ok = {"passes": True}
        with mock.patch.multiple(plan, DIGESTS=digests, COUNTS=counts):
            self.assertTrue(gates.gate_material(ok, looked, spent)[0]["passes"])
            self.assertFalse(gates.gate_material({"passes": False}, looked, spent)[0]["passes"])
            self.assertFalse(gates.gate_material(ok, looked[1:], spent)[0]["passes"])
            self.assertFalse(gates.gate_material(ok, looked, [self.seen(8)])[0]["passes"])
            with mock.patch.multiple(plan, COUNTS={"lists": {"flagged": 9}}):
                self.assertFalse(gates.gate_material(ok, looked, spent)[0]["passes"])

    def test_the_programs(self):
        s = self.seen(5)
        with mock.patch.dict(plan.DIGESTS, rehearsed=[1, ""]):
            self.assertTrue(gates.gate_programs([s], [])["passes"])
            self.assertFalse(gates.gate_programs([s], ["x"])["passes"])
            self.assertFalse(gates.gate_programs([s._replace(parts=["asks"])], [])["passes"])
            self.assertFalse(gates.gate_programs([s._replace(
                problems=["asks reads something besides what it is told"])], [])["passes"])
        self.assertFalse(gates.gate_programs([s], [])["passes"])

    def test_the_closed_records_come_back_or_it_says_so(self):
        """With the closed limit and weight, the closed module's own run of the same programs."""
        h = a_year(6, 200)
        opened = material.Opened(h)
        runs = play.played(opened, tuple(map(Arm, play.FREE)), (0, 1))
        later, want = (1 << 150) - 1, {}
        for name in (asking.LINE, asking.PAIR, asking.ALL_PAIR, asking.NEVER_FREE, *asking.ASKS):
            want[name] = [gates.with_the_limit(opened, name, d) for d in (0, 1)]
        want["climbs"] = [[(int(r["right"], 16) & later).bit_count(), None, None]
                          for r in runs if r["program"] == "climbs"]
        self.assertEqual(gates.unlike_the_closed(opened, runs, want), [])
        self.assertGreater(want[asking.ASKS[2]][0][2], want[asking.ASKS[0]][0][2])
        for name in ("climbs", asking.ASKS[2], asking.PAIR):
            moved = want | {name: [[want[name][0][0] + 1, *want[name][0][1:]], want[name][1]]}
            self.assertEqual(gates.unlike_the_closed(opened, runs, moved),
                             [f"{name} is not the closed record's"])
        self.assertIsNone(gates.with_the_limit(opened, "a program of no plan", 0))

    def test_what_is_done_with_a_rehearsed_one(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.json.gz"
            write(path, a_year(6, 210))
            case = material.Case(material.OF_A_MODEL, "made/up6", path)
            seen = gates.see((case, {}))
            self.assertEqual((seen.counted["group"], seen.counted["arrivals"], len(seen.runs),
                              seen.parts, seen.problems), ("PLAN_REAL_MODEL", 210, 132, [], []))
            self.assertEqual(seen.counted["notices"], list(OM_material.looked(path).notices))
            seen = gates.see((case, {"climbs": [[-1, None, None]]}))
            self.assertEqual(seen.problems, ["climbs is not the closed record's"])

    def rehearsal(self) -> list[gates.Seen]:
        out = []
        for k in range(6):
            r = a_read(f"o/{k}", asks=20 * k, pair=3, checks=10 * k, asks_fails=3, climbs=3 * (k > 1),
                       has={"group": material.SPENT[k % 2]})
            out.append(gates.Seen([], r.of, [
                run | {"right": format(r.bits[a, "right"][run["draw"]][run["copy"]], "x")}
                for a, draws in r.runs.items() for some in draws for run in some], [], []))
        return out

    def test_the_rehearsal_comes_back_or_the_plan_stops(self):
        spent = self.rehearsal()
        some = gates.read(spent)
        got, sums = rows.rehearsed(some), rows.arithmetic(some, 28)
        table = {rows.name_of(a): x for a, x in got["table"].items()}
        self.assertEqual(table["asks, the reviewer knows"],
                         ("0.1667", "+0.1567", "5, 0, 1", 0, "12", "30"))
        self.assertEqual((sums["AK-a"][0], sums["AK-a"][4:], sums["AK-d"][:3]),
                         ("5 of 6", ("2 of 3", "3 of 3"), ("0 of 6", "0.00", "0.00")))
        want = {"REHEARSAL": got | {"table": table}, "ARITHMETIC": sums,
                "RUNS": 792, "RUNS_SHA": gates.runs_digest(spent)}
        with mock.patch.multiple(plan, **want):
            self.assertTrue(gates.gate_rehearsal(spent)["passes"])
            for name, of in (("REHEARSAL", "repositories"), ("ARITHMETIC", "AK-a")):
                with mock.patch.dict(getattr(plan, name), {of: None}):
                    self.assertFalse(gates.gate_rehearsal(spent)["passes"])
            self.assertFalse(gates.gate_rehearsal([spent[0]._replace(
                problems=["pair is not the closed record's"]), *spent[1:]])["passes"])
            moved = spent[0].runs[-1]
            moved["right"] = format(int(moved["right"], 16) ^ 1, "x")
            self.assertFalse(gates.gate_rehearsal(spent)["passes"])

    def test_the_arithmetic_draws_as_a_plain_loop_does(self):
        some = gates.read(self.rehearsal())
        value = {r.case: r.over(Arm("asks", "knows"), Arm("checks", "knows")) for r in some}
        rng, got = random.Random("PLAN_REAL_ASKING/arithmetic/b"), [[], []]
        for again in (False, True):
            for _ in range(2000):
                pool = [rng.choice(sorted(value)) for _ in value] if again else sorted(value)
                s = sorted(value[rng.choice(pool)] for _ in range(28))
                got[again].append((s[13] + s[14]) / 2)
        said = rows.arithmetic(some, 28)["AK-b"]
        twice = sorted(got[1])
        self.assertEqual(said[1:4], (
            *(f"{sum(x >= F(1, 100) for x in g) / 2000:.2f}" for g in got),
            f"{float(twice[99]):+.3f} to {float(twice[1899]):+.3f}"))


class TestTheStage(unittest.TestCase):

    def test_a_round_trip(self):
        opened = material.Opened(a_year(3))
        c, runs = material.counted(opened, material.NEW, (1, 2, 3)), play.played(opened)
        raw = score.packed([c], runs, what="x")
        self.assertEqual(raw, score.packed([c], runs, what="x"))
        self.assertEqual(score.unpacked(raw), ([c], runs))
        said = json.dumps(score.unpacked(raw))
        for word in ("c.md", "@r", "/a/"):
            self.assertNotIn(word, said)

    def test_the_stage_whole_and_the_rows_again_from_its_record(self):
        """Histories made up; every process real."""
        ok = {"passes": True, "what": "", "problems": [], "suite": {}, "found": 1, "unsigned": 0,
              "lists_played_twice": 0, "made_up_lists": 0}
        with tempfile.TemporaryDirectory() as d:
            at = Path(d)
            for k, n in ((1, 210), (3, 210), (6, 150)):                  # the last is too short
                write(at / f"made__up{k}.json.gz", a_year(k, n))
            looked = sorted((gates.look(f) for f in at.glob("*.json.gz")), key=lambda x: x.case)
            then = material.Opened(a_year(9, 200))
            spent = [gates.Seen(row(a_year(9, 200)), material.counted(then, material.OF_A_YEAR, (9,) * 3),
                                play.played(then), [], [])]
            out = at / "results"
            paths = {"POPULATION_PATH": out / "population.json", "RUNS_PATH": out / "runs.json.gz",
                     "SCORE_PATH": out / "score.json"}
            with mock.patch.multiple(plan, OUT=out, HISTORIES=at, **paths), \
                    mock.patch.object(plan, "refuse_unsigned", return_value=ok), \
                    mock.patch.object(gates, "WORKERS", 2), mock.patch.object(
                        gates, "run_all", return_value=gates.Checks(ok, ok, ok, ok, {"seconds": 0},
                                                                    looked, spent)), \
                    mock.patch("builtins.print"):
                self.assertEqual(score.main([]), 0)
                self.assertEqual({p.name for p in out.iterdir()},
                                 {"population.json", "runs.json.gz", "score.json"})
                got = json.loads((out / "score.json").read_text())
                now, rehearsal = score.committed(out / "runs.json.gz")
                population = json.loads((out / "population.json").read_text())
                (at / "made__up1.json.gz").unlink()
                self.assertEqual([w.row[0] for w in fetch.wanted()], ["made/up1"])
        self.assertEqual(([r.case for r in now], [r.case for r in rehearsal]),
                         (["made/up1", "made/up3"], ["made/up9"]))
        self.assertEqual(json.loads(json.dumps(rows.verdicts(now))),
                         {n: r for n, r in got["rows"].items() if n != "AK-g"})
        self.assertEqual(set(got["rows"]), {f"AK-{x}" for x in "abcdefg"})
        self.assertEqual(PT.verdict(got["rows"]["AK-g"]), PT.REPORTED)
        self.assertEqual((got["played_twice"]["agree"], got["played_twice"]["lists"],
                          got["played_twice"]["part"]), (2, 2, {}))
        self.assertEqual((len(population["new"]), population["flagged"], len(population["rehearsed"])),
                         (3, ["made/up1", "made/up3"], 1))
        self.assertEqual({len(r) for r in population["new"]}, {len(population["columns"])})
        self.assertIn("_env", got)

    def test_the_second_reading_names_where_the_two_part(self):
        lists = [(Path("x"), counted("o/x"), [{"draw": 0}, {"draw": 1}]),
                 (Path("y"), counted("o/y"), [{"draw": 0}])]
        with mock.patch.object(gates, "spread", side_effect=lambda work, some: [
                ["asks"] if len(runs) == 1 and str(path) == "x" else [] for path, runs, _ in some]):
            got = score.twice(lists)
        self.assertEqual((got["lists"], got["agree"], got["part"]), (2, 1, {"o/x": ["asks"]}))

    def test_a_history_that_is_not_the_one_fixed_is_not_kept(self):
        with tempfile.TemporaryDirectory() as d:
            to = Path(d) / "x.json.gz"
            want = fetch.Wanted(row(a_year(1)), to)

            def comes(h: dict):
                def fetched(w):
                    self.assertEqual((w.case, w.last, w.first, w.to), ("made/up1", "e", "s", to))
                    write(to, h)
                    return {"case": "made/up1"}
                return fetched
            with mock.patch.object(fetch.RD, "fetch", side_effect=comes(a_year(1))):
                self.assertEqual(fetch.fetch(want), {"case": "made/up1"})
                self.assertTrue(to.exists())
            with mock.patch.object(fetch.RD, "fetch", side_effect=comes(a_year(2, case="made/up1"))):
                self.assertIn("failed", fetch.fetch(want))
                self.assertFalse(to.exists())

    @unittest.skipUnless((REPO / plan.RUNS_PATH).exists(), "the stage has not run")
    def test_the_committed_rows_again_from_the_committed_runs(self):
        now, rehearsal = score.committed(REPO / plan.RUNS_PATH)
        got = json.loads((REPO / plan.SCORE_PATH).read_text())["rows"]
        self.assertEqual(json.loads(json.dumps(rows.verdicts(now))),
                         {n: r for n, r in got.items() if n != "AK-g"})
        self.assertEqual({rows.name_of(a): x for a, x in rows.rehearsed(rehearsal)["table"].items()},
                         plan.REHEARSAL["table"])


if __name__ == "__main__":
    unittest.main()
