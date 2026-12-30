"""
PLAN_REAL_DRIFT.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, §7's digests, §1's counts and §0's two tables, by value and as
    the plan prints them, so that moving one after a figure exists is visible in a diff.
  * The gate: it counts every signature line, a line left blank in any way is unsigned,
    and the stage exits on an unsigned plan before it reads or writes anything.
  * That a held-out list is played in the stage alone.
  * A history made of a few changes: which list is in force, what an arrival is, what is
    counted of it, and which group it falls in at each floor.
  * A repository's year out of a small repository made here, and that a clone cut short is
    refused.
  * The lists that decide fast against `real_lists/`'s own matching, and the masks against
    the same, on random lists over every path of a small world.
  * The arms: each on lists where the answer is worked out by hand, their memory, their
    price and their window, and the two versions alike on random histories.
  * The rows at their edges, the thin label both ways, what a list's value is, each
    reading, and the stage whole from histories made up to the record as
    `tests/test_prose_tables.py` reads it.

**No test here opens a history of the drafter's, which are not in the repository; none
reads a figure of a row, and none says whether the plan is signed.**
"""

from __future__ import annotations

import ast
import json
import random
import re
import subprocess
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_drift import fetch, gates, lists, material, plain, plan, play, rows, score
from real_lists import paths
from tests import test_prose_tables as PT

REPO = Path(__file__).resolve().parent.parent
TEXT = (REPO / plan.PLAN).read_text()
NAMES = ("a", "b", "c.md", "d.go")
EVERY = ["/".join(p) for p in (("a",), ("b",), ("c.md",), ("d.go",))] + [
    f"{x}/{y}" for x in "ab" for y in NAMES] + [f"{x}/{y}/{z}" for x in "ab" for y in "ab"
                                                for z in NAMES]
PATTERNS = ("*", "/a/", "/b/", "/a/b/", "a/", "b", "*.md", "/a/*.go", "/a/*", "/b/*/", "/b/a",
            "/a/**", "**/a", "/a/b/c.md", "?.md", "/*/b/")


def history(first: str, moves: dict[int, str], *files: str, case: str = "made/up",
            tree: tuple[str, ...] = ()) -> dict:
    """A year of one-file changes. `moves` gives the list after each change that moves it."""
    return {"repo": case, "start": "s", "end": "e", "first": list(tree or ("CODEOWNERS",)),
            "last": sorted({*tree, *files} or {"CODEOWNERS"}),
            "commits": [[str(k), 0, f.split("|")] for k, f in enumerate(files, 1)],
            "versions": [[0, first], *([k, text] for k, text in sorted(moves.items()))]}


def right(h: dict, arm: str, heard: list[bool] | None = None) -> str:
    year = material.Year(h)
    run = play.play(play.Field(year), arm, heard or [True] * len(year.arrivals))
    return "".join("01"[x] for x in run.right)


def a_list(rng: random.Random, owners: str = "rstn") -> str:
    out = []
    for _ in range(rng.randint(0, 7)):
        who = rng.choice(owners)
        out.append(rng.choice(PATTERNS) + ("" if who == "n" else f" @{who}"))
    return "\n".join(out)


def a_year(seed: int, n: int = 60) -> dict:
    """A random history whose list moves now and then."""
    rng = random.Random(seed)
    files = [rng.choice(EVERY) for _ in range(n)]
    moves = {k: a_list(rng) for k in rng.sample(range(1, n), 4)}
    return history(a_list(rng), moves, *files, case=f"made/up{seed}",
                   tree=tuple(rng.sample(EVERY, 12)))


class TestTheConstants(unittest.TestCase):

    def test_the_lines_the_floors_and_the_stream(self):
        self.assertEqual(plan.LINES, {
            "OW-a": F(9, 10), "OW-b": F(9, 10), "OW-c": F(1, 100), "OW-d": F(9, 10),
            "OW-e": F(9, 10), "OW-f": F(1, 100), "OW-g": F(1, 20), "OW-h": F(1, 2)})
        self.assertEqual((plan.LEAST_ARRIVALS, plan.MOVING, plan.ARRIVALS, plan.COVERAGE,
                          plan.DRAWS, plan.PRICE, plan.WINDOW),
                         (200, F(1, 20), 2000, 0.5, (0, 1, 2), 3, 500))
        self.assertEqual((plan.ARRIVALS_SEED, plan.CHANNEL_SEED),
                         ("PLAN_REAL_DRIFT/arrivals/{case}", "PLAN_REAL_DRIFT/channel/{case}/{draw}"))
        self.assertEqual((plan.ARMS, plan.FREE), (
            ("untouched", "table", "folder", "told", "checked", "climbs", "reference"),
            ("table", "folder", "told", "checked", "climbs")))
        self.assertEqual(plan.SINCE, 1767052800)
        self.assertEqual((plan.TIMES, plan.CLOSEST), (2000, 5))

    def test_the_plan_prints_them(self):
        for said in ("`OW_A = OW_B = OW_D = OW_E = 9/10`", "`OW_C = OW_F = 0.01`",
                     "`OW_G = 0.05`", "`OW_H = 1/2`", *(x[1] for x in plan.DIGESTS.values()),
                     plan.RUNS_SHA, "PLAN_REAL_DRIFT/arrivals/{R}", "PLAN_REAL_DRIFT/channel/{R}/{d}",
                     f"the {plan.RUNS:,} runs of the 57 cases", f"the {plan.PLAIN_CASES} development"):
            self.assertIn(said, re.sub(r"\s+", " ", TEXT), said)
        for name, line in plan.LINES.items():
            edge = {F(1, 100): "0.01", F(1, 20): "0.05"}.get(line, str(line))
            self.assertRegex(TEXT, rf"(?m)^\| \*\*{name}\*\* .*\*\*≥ {edge}\*\* \| \*\*< {edge}\*\* \|$")

    def test_the_rehearsal_as_the_plan_prints_it(self):
        printed = {}
        for arm, a, b, c, d, e in re.findall(
                r"(?m)^  \| `(\w+)` \| ([\d.]+) \| (\S+|\d+ of 22) \| (\S+) \| ([\d.]+) \| "
                r"(\S+|\d of 8) \|$", TEXT):
            n = lambda x: 0 if x == "—" else int(x.split()[0])            # noqa: E731
            printed[arm] = (a, n(b), "0.0000" if c == "—" else c.replace("+", ""), d, n(e))
        self.assertEqual(printed, plan.REHEARSAL["table"])
        self.assertIn("57 cases, of which 22 are moving, 8 quiet and 9 born with something wrong",
                      re.sub(r"\s+", " ", TEXT))

    def test_the_arithmetic_as_the_plan_prints_it(self):
        printed = {}
        for name, x, a, b, c, lo, hi in re.findall(
                r"(?m)^\| `(OW-[a-h])` \| ([^|]+) \| ≥ [\d.]+ \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| "
                r"(\S+) to (\S+) \|$", TEXT):
            printed[name] = tuple(y.replace("−", "-").replace("+", "") for y in (x, a, b, c, lo, hi))
        self.assertEqual(printed, plan.ARITHMETIC)

    def test_the_counts_as_the_plan_prints_them(self):
        n = plan.COUNTS["lists"]
        self.assertEqual(sum(n.values()), plan.POPULATION)
        for said in (f"| no change to the main branch | {n['no change']} |",
                     f"| fewer than 200 arrivals | {n['short']} |", f"| **moving** | **{n['moving']}** |",
                     f"| quiet, wrong at least once | **{n['quiet']}** |",
                     f"| quiet, never wrong | {n['never wrong']} |", f"**born** | {n['born']} |",
                     f"{plan.COUNTS['moving']['arrivals']:,} arrivals",
                     f"One held-out list starts from {plan.LONGEST_START:,}"):
            self.assertIn(said, re.sub(r"\s+", " ", TEXT), said)
        for name, key, digits in (("arrivals the untouched list gets wrong", "wrong", 3),
                                  ("rules at the start", "rules_at_the_start", 0),
                                  ("rules at the end", "rules_at_the_end", 0),
                                  ("changes to the list in the year", "list_changes", 0),
                                  ("arrivals nobody owns", "nobody", 3)):
            row = next(x for x in TEXT.splitlines() if x.startswith(f"| {name} |"))
            for group, cell in zip(("moving", "all quiet", "born"), row.split(" | ")[1:]):
                if want := plan.COUNTS[group].get(key):
                    self.assertEqual([float(x) for x in cell.strip(" |").split(", ")], want, name)


class TestTheGate(unittest.TestCase):

    def signed(self, *lines: str) -> dict:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "PLAN_X.md"
            path.write_text("# a plan\n\n" + "\n".join(lines) + "\n")
            return plan.gate_signature(path)

    def test_it_reads_this_plan_and_counts_every_line(self):
        self.assertEqual(plan.PLAN, Path("PLAN_REAL_DRIFT.md"))
        self.assertEqual(plan.gate_signature()["found"], plan.MIN_SIGNATURES)
        name = "**Signed by Sergi: Sergi Parpal (date: 2026-12-31)**"
        self.assertTrue(self.signed(name)["passes"])
        self.assertTrue(self.signed("**Signed by Sergi: S. (date: 31 December 2026)**")["passes"])
        self.assertFalse(self.signed()["passes"])
        self.assertFalse(plan.gate_signature(Path("no such plan.md"))["passes"])
        for blank in ("**Signed by Sergi: ______________ (date: __________)**",
                      "**Signed by Sergi:  (date: )**", "**Signed by Sergi: (date: 2026-12-31)**",
                      "**Signed by Sergi: Sergi (date: )**", "**Signed by Sergi: Sergi**",
                      "**Signed by Sergi: Sergi (date: ____)**"):
            self.assertFalse(self.signed(blank)["passes"], blank)
            got = self.signed(name, blank)
            self.assertEqual((got["passes"], got["found"], got["unsigned"]), (False, 2, 1), blank)

    def test_unsigned_nothing_is_read_and_nothing_is_written(self):
        with mock.patch.object(plan, "gate_signature",
                               return_value={"passes": False, "found": 1, "unsigned": 1}), \
                mock.patch.object(gates, "run_all") as ran, \
                mock.patch.object(material, "held_out") as read, \
                self.assertRaisesRegex(SystemExit, "REFUSED"):
            score.main([])
        ran.assert_not_called()
        read.assert_not_called()

    def test_a_failed_check_writes_nothing(self):
        bad = {"passes": False, "what": "", "problems": ["x"], "suite": {}, "found": 1,
               "unsigned": 0, "runs_played_twice": 0, "cases_played_twice": 0, "made_up_lists": 0}
        checks = gates.Checks(bad, bad, bad, bad, {"seconds": 0}, [], [])
        with mock.patch.object(plan, "refuse_unsigned", return_value={}), \
                mock.patch.object(gates, "run_all", return_value=checks), \
                mock.patch.object(material, "held_out") as read, mock.patch("builtins.print"), \
                self.assertRaisesRegex(SystemExit, "blocking check failed"):
            score.main([])
        read.assert_not_called()

    def test_a_held_out_list_is_played_in_the_stage_alone(self):
        """`material.held_out` gives the files. The checks count them and play none, and
        `early.py`, written after the verdicts, takes the owners out of them and names no
        module that plays."""
        named = {f.name for f in (REPO / "real_drift").glob("*.py")
                 for node in ast.walk(ast.parse(f.read_text()))
                 if isinstance(node, ast.Attribute) and node.attr == "held_out"}
        self.assertEqual(named, {"gates.py", "score.py", "early.py"})
        early = ast.parse((REPO / "real_drift/early.py").read_text())
        reached = {a.name for node in ast.walk(early) if isinstance(node, ast.ImportFrom)
                   for a in node.names} | {node.attr for node in ast.walk(early)
                                           if isinstance(node, ast.Attribute)}
        self.assertFalse(reached & {"play", "plain", "played", "held_out_runs", "again", "twice"})
        with tempfile.TemporaryDirectory() as d, mock.patch.object(play, "played") as played, \
                mock.patch.object(play, "play") as one, mock.patch.object(plain, "Year") as long:
            path = Path(d) / "x.json.gz"
            write(path, a_year(1))
            seen = gates.do(("held", path))
        self.assertEqual((seen.runs, seen.parts), ([], None))
        for f in (played, one, long):
            f.assert_not_called()

    def test_no_module_knows_the_hidden_policy(self):
        for f in (REPO / "real_drift").glob("*.py"):
            self.assertNotIn("hidden_policy", f.read_text(), f.name)


def write(path: Path, h: dict) -> None:
    import gzip
    with gzip.open(path, "wt", encoding="utf8", errors="surrogateescape") as f:
        json.dump(h, f)


class TestTheMaterial(unittest.TestCase):

    def test_the_list_in_force_is_the_one_before_the_change(self):
        year = material.Year(history("* @a", {2: "* @b", 4: "/x @c"}, "p", "CODEOWNERS", "p",
                                     "CODEOWNERS", "p", "x/1"))
        got = [(a.change, a.path, a.owner, a.version, a.line) for a in year.arrivals]
        self.assertEqual(got, [(1, "p", ("@a",), 0, 0), (2, "CODEOWNERS", ("@a",), 0, 0),
                               (3, "p", ("@b",), 1, 0), (4, "CODEOWNERS", ("@b",), 1, 0),
                               (5, "p", (), 2, -1), (6, "x/1", ("@c",), 2, 0)])

    def test_a_change_with_no_file_is_no_arrival_and_no_list_is_nobody(self):
        h = history("", {}, "p", "q")
        h["commits"][0][2] = []
        h["versions"] = [[0, None]]
        year = material.Year(h)
        self.assertEqual([(a.change, a.path, a.owner) for a in year.arrivals], [(2, "q", ())])

    def test_two_thousand_at_most_in_order_and_one_file_of_each(self):
        h = history("* @a", {}, *("x|y|z" for _ in range(2300)))
        year = material.Year(h)
        some = year.arrivals
        self.assertEqual(len(some), 2000)
        self.assertEqual([a.change for a in some], sorted({a.change for a in some}))
        self.assertEqual({a.path for a in some}, {"x", "y", "z"})
        self.assertEqual(some, material.Year(h).arrivals)

    def test_the_channel(self):
        a, b = (material.heard("made/up", d, 2000) for d in (0, 1))
        self.assertNotEqual(a, b)
        self.assertEqual(a[:50], material.heard("made/up", 0, 50))
        self.assertTrue(900 < sum(a) < 1100)

    def test_what_is_counted_of_a_list(self):
        h = history("* @a\n/x/ @b\n/n/", {2: "* @a\n/x/ @c\n/y/ @b\n/z/"},
                    "x/1", "CODEOWNERS", "x/1", "y/1", "z/1", "n/1", "q", tree=("q",))
        c = material.counted(material.Year(h), False)
        say = lambda k: gates.decisions(c[k], 7)                         # noqa: E731
        #      x/1 @b, CODEOWNERS @a, x/1 @c, y/1 @b, z/1 nobody, n/1 @a (was nobody), q @a
        self.assertEqual([say(k) for k in ("wrong", "nobody", "new", "gone")],
                         ["0011110", "0000100", "0010000", "0000000"])
        self.assertEqual((c["rules_at_the_start"], c["rules_at_the_end"], c["list_changes"],
                          c["files"], c["paths"], c["changes"], c["ever"]), (3, 4, 1, 6, 6, 7, True))
        h["versions"][1][1] = "* @a\n/x/ @c"
        c = material.counted(material.Year(h), False)
        self.assertEqual(gates.decisions(c["gone"], 7), "0010000")
        self.assertEqual(set(c), set(material.COLUMNS))

    def test_the_groups_at_their_floors(self):
        def of(n: int, wrong: int, start: int = 1, ever: bool = True) -> str:
            return material.group({"arrivals": n, "rules_at_the_start": start, "ever": ever,
                                   "wrong": format((1 << wrong) - 1, "x")})
        self.assertEqual([of(200, 10), of(200, 9), of(200, 1), of(200, 0), of(199, 100),
                          of(200, 100, 0), of(200, 0, 0, False), of(0, 0)],
                         ["moving", "quiet", "quiet", "never wrong", "short", "born", "no list",
                          "no change"])

    def test_a_digest_moves_with_anything_in_a_history(self):
        h = a_year(3)
        was = material.row(h)
        self.assertEqual(was[:4], ["made/up3", "s", "e", 60])
        for key, at in (("commits", 4), ("versions", 5), ("first", 6), ("last", 7)):
            other = json.loads(json.dumps(h))
            other[key].append(["9", 0, ["zz"]] if key == "commits" else "zz")
            now = material.row(other)
            self.assertNotEqual(now[at], was[at], key)
            self.assertEqual([k for k in range(5, 8) if now[k] != was[k]],
                             [at] if at > 4 else [], key)

    def test_a_half_is_rounded_away_from_zero(self):
        self.assertEqual([material.shown(F(x, 2000), 3) for x in (13, -13, 1, 12, 0, -1999)],
                         ["0.007", "-0.007", "0.001", "0.006", "0.000", "-1.000"])


class TestTheFetcher(unittest.TestCase):

    def test_a_year_out_of_a_repository(self):
        with tempfile.TemporaryDirectory() as d:
            at = Path(d)

            def git(*said: str, when: int = 0) -> str:
                env = {"GIT_AUTHOR_DATE": f"{when} +0000", "GIT_COMMITTER_DATE": f"{when} +0000",
                       "HOME": d, "PATH": "/usr/bin:/bin:/usr/local/bin", "GIT_CONFIG_NOSYSTEM": "1"}
                return subprocess.run(["git", "-C", d, "-c", "user.name=x", "-c", "user.email=x",
                                       "-c", "init.defaultBranch=main", "-c", "commit.gpgsign=false",
                                       *said], check=True, capture_output=True, text=True,
                                      env=env).stdout.strip()

            def commit(files: dict[str, str | None], when: int) -> str:
                for name, text in files.items():
                    f = at / name
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.unlink() if text is None else f.write_text(text)
                git("add", "-A", when=when)
                git("commit", "-q", "--allow-empty", "-m", "x", when=when)
                return git("rev-parse", "HEAD")

            git("init", "-q")
            t = plan.SINCE
            commit({"a/1": "1", "docs/CODEOWNERS": "* @old"}, t - 9)
            first = commit({"a/2": "2"}, t)
            commit({"CODEOWNERS": "* @new"}, t + 1)
            git("mv", "a/1", "a/é", when=t + 2)
            git("commit", "-q", "-m", "x", when=t + 2)
            commit({}, t + 3)
            git("checkout", "-q", "-b", "side", first, when=t + 4)
            commit({"s/1": "1", "s/2": "2"}, t + 4)
            git("checkout", "-q", "main", when=t + 5)
            git("merge", "-q", "--no-ff", "-m", "x", "side", when=t + 5)
            last = commit({"CODEOWNERS": None}, t + 6)
            clone = object.__new__(fetch.Clone)
            clone.at, clone.env = d, None
            got = fetch.year(clone, fetch.Wanted("made/up", last, None, at))
            named = fetch.year(clone, fetch.Wanted("made/up", last, first, at))
            self.assertEqual(got, named)
            self.assertEqual((got["start"], got["end"]), (first, last))
            self.assertEqual([sorted(c[2]) for c in got["commits"]], [
                ["CODEOWNERS"], ["a/1", "a/é"], [], ["s/1", "s/2"], ["CODEOWNERS"]])
            # the root's list goes before docs', and docs' decides again without it
            self.assertEqual(got["versions"], [[0, "* @old"], [1, "* @new"], [5, "* @old"]])
            self.assertEqual(got["first"], ["a/1", "a/2", "docs/CODEOWNERS"])
            self.assertEqual(sorted(got["last"]), ["a/2", "a/é", "docs/CODEOWNERS", "s/1", "s/2"])
            # a clone that begins inside the year is refused, a repository that does is not
            (at / ".git" / "shallow").write_text(first + "\n")
            clone.at = str(at / ".git")
            self.assertEqual(clone.changes(last)[0][0], first)
            with self.assertRaisesRegex(ValueError, "does not reach"):
                fetch.year(clone, fetch.Wanted("made/up", last, None, at))
            self.assertEqual(fetch.year(clone, fetch.Wanted("made/up", last, first, at)), got)

    def test_what_is_wanted(self):
        with tempfile.TemporaryDirectory() as d:
            at = Path(d)
            (at / "population.json").write_text(json.dumps({
                "held_out": [["o/x", "f1", "l1", 3]], "development": [["o/y@2023", "f2", "l2", 3],
                                                                     ["o/z", "f3", "l3", 3]]}))
            with mock.patch.multiple(plan, POPULATION_PATH=at / "population.json", HISTORIES=at):
                self.assertEqual(fetch.wanted(False), [
                    fetch.Wanted("o/x", "l1", "f1", at / "held" / "o__x.json.gz")])
                self.assertEqual([w.to.relative_to(at).as_posix() for w in fetch.wanted(True)],
                                 ["devyears/o__y@2023.json.gz", "dev/o__z.json.gz"])
                (at / "held").mkdir()
                (at / "held" / "o__x.json.gz").write_text("")
                self.assertEqual(fetch.wanted(False), [])
            with mock.patch.multiple(plan, POPULATION_PATH=at / "none.json", HISTORIES=at):
                some = fetch.wanted(False)
                self.assertEqual((len(some), {w.first for w in some}), (plan.POPULATION, {None}))
                with self.assertRaises(SystemExit):
                    fetch.wanted(True)


class TestTheLists(unittest.TestCase):

    def test_fast_against_every_line_tried(self):
        rng = random.Random(4)
        for _ in range(150):
            some = lists.read(a_list(rng))
            fast = lists.Deciding(some)
            for path in EVERY:
                hit = [k for k, x in enumerate(some) if paths.matches(x.pattern, path)]
                self.assertEqual(fast.line(path), hit[-1] if hit else -1, (some, path))
                self.assertEqual(fast.owner(path), some[hit[-1]].owners if hit else ())

    def test_what_is_looked_up(self):
        self.assertEqual(lists.fixed("/a/b"), (lists.AT, ("a", "b")))
        self.assertEqual(lists.fixed("/a/"), (lists.BENEATH, ("a",)))
        for loose in ("*", "a/", "*.md", "/a/*.go", "/*/b/", "a"):
            self.assertIsNone(lists.fixed(loose), loose)

    def test_the_masks_against_the_matching(self):
        year = material.Year(history("", {}, *EVERY))
        field = play.Field(year)
        self.assertEqual(field.paths, sorted([*EVERY, "CODEOWNERS"]))
        for p in PATTERNS:
            want = {x for x in field.paths if paths.matches(p, x)}
            self.assertEqual({field.paths[k] for k in play.each(field.holds(p))}, want, p)
        for folder in ("", "a", "a/b", "b"):
            want = {x for x in field.paths
                    if not folder or x == folder or x.startswith(folder + "/")}
            self.assertEqual({field.paths[k] for k in play.each(field.beneath(folder))}, want)

    def test_all_that_a_line_decides(self):
        rng = random.Random(6)
        for _ in range(40):
            text = a_list(rng)
            year = material.Year(history(text, {}, *EVERY))
            field, by = play.Field(year), lists.Deciding(year.versions[0])
            for k in range(-1, len(year.versions[0])):
                self.assertEqual({field.paths[b] for b in play.each(field.decided(0, k))},
                                 {x for x in field.paths if by.line(x) == k})


class TestTheArms(unittest.TestCase):

    def test_the_made_up_lists(self):
        self.assertEqual(gates.worked(), [])
        for m in gates.MADE_UP:
            self.assertEqual(set(m.right), set(plan.ARMS))
        some = gates.MADE_UP[0]
        with mock.patch.object(gates, "MADE_UP", (some._replace(
                right=some.right | {"climbs": "1111111"}),)):
            self.assertEqual(len(gates.worked()), 2)

    def test_the_two_versions_on_random_histories(self):
        """Without the channel's draw, and with it."""
        moved = 0
        for seed in range(40):
            h = a_year(seed)
            year, long = material.Year(h), plain.Year(h)
            field = play.Field(year)
            for arm in plan.ARMS:
                for draw in (None, 1):
                    said = [True] * 60 if draw is None else material.heard(year.case, draw, 60)
                    got = "".join("01"[x] for x in play.play(field, arm, said).right)
                    self.assertEqual(got, long.play(arm, draw, heard=said if draw is None else None),
                                     (seed, arm, draw))
                    moved += got.count("0")
        self.assertGreater(moved, 3000)

    def test_an_arm_not_told_changes_nothing(self):
        h = a_year(2)
        want = right(h, "untouched")
        for arm in plan.ARMS:
            self.assertEqual(right(h, arm, [False] * 60), want)

    def test_a_notice_is_kept_by_the_arms_that_remember(self):
        """x/1 is @b's, and then x/2 is @a's: the folder's rule forgets the first."""
        h = history("* @r", {1: "* @r\n/x/1 @b\n/x/2 @a\n/x/3 @a"}, "CODEOWNERS", "x/1", "x/2",
                    "x/3", "x/3", "x/1")
        self.assertEqual(right(h, "folder"), "100110")
        self.assertEqual(right(h, "told"), "100011")
        self.assertEqual(right(h, "climbs"), "100011")

    def test_three_silent_decisions_for_a_notice_and_no_more(self):
        """@d has x/1; then x/s is @d's, and the folder x holds the silent files too."""
        for silent, want in ((3, "1"), (4, "0")):
            files = [f"x/{k}" for k in range(5, 5 + silent)]
            text = "* @r\n/x/1 @d\n/x/s @d\n/x/t @d"
            h = history("* @r\n/x/1 @d", {1: text}, "CODEOWNERS", *files, "x/s", "x/t")
            self.assertEqual(right(h, "checked")[-1], want, silent)
            self.assertEqual(right(h, "told")[-1], "1")

    def test_what_is_forgotten_after_the_window(self):
        """Four silent decisions hold the folder back until they leave the window."""
        files = [f"x/{k}" for k in range(5, 9)]
        text = "* @r\n/x/1 @d\n/x/s @d\n/x/t @d"
        h = history("* @r\n/x/1 @d", {1: text}, "CODEOWNERS", *files, "q", "q", "x/s", "x/t")
        # x/s comes at 7: what came at 7 - window or before is gone, and x/5 came at 1
        for window, want in ((500, "0"), (7, "0"), (6, "1"), (2, "1")):
            with mock.patch.object(plan, "WINDOW", window):
                self.assertEqual(right(h, "checked")[-1], want, window)

    def test_the_log_counts_as_a_plain_list_does(self):
        rng, log, kept = random.Random(8), play.Log(), []
        for j in range(400):
            log.forget(j - 50)
            k, who = rng.randrange(6), rng.choice((("@a",), ("@b",), ()))
            log.silence(j, k, who)
            kept.append((j, k, who))
            kept = [x for x in kept if x[0] > j - 50]
            region = rng.randrange(64)
            for o in (("@a",), ("@b",), ()):
                self.assertEqual(log.times(o, region),
                                 sum(o == w and region >> b & 1 for _, b, w in kept))

    def test_what_a_run_keeps(self):
        h = gates.history_of(gates.MADE_UP[0])
        year = material.Year(h)
        some = play.played(year)
        self.assertEqual(len(some), 21)
        self.assertEqual({tuple(r) for r in some}, {rows.RUN})
        for r in some:
            self.assertEqual(sum(r["did"].values()), r["notices"])
            self.assertEqual(r["rules"], 3 + r["notices"])
        run = play.play(play.Field(year), "reference", [True] * 7)
        self.assertEqual((run.rules, run.last_right, run.did), (5, 6, {"line": 2}))
        self.assertEqual(play.play(play.Field(year), "climbs", [True] * 7).did,
                         {"up 1": 1, "up 0": 1})


def counted(case: str, n: int = 200, wrong: int = 10, **has) -> dict:
    """A list whose first arrivals are the wrong ones."""
    mask = ((1 << wrong) - 1) << (n - wrong)
    return {"case": case, "development": False, "changes": n, "arrivals": n,
            "rules_at_the_start": 1, "rules_at_the_end": 2, "list_changes": 1, "files": 10,
            "paths": 12, "ever": True, "wrong": format(mask, "x"), "nobody": "0",
            "new": format(mask, "x"), "gone": "0"} | has


def a_read(case: str = "x", n: int = 200, wrong: int = 10, **put_right) -> rows.Read:
    """Each arm puts right the first so many of the wrong ones, or, below zero, turns that
    many of the last; three numbers for the three draws."""
    c, out = counted(case, n, wrong), []
    base = (1 << (n - wrong)) - 1
    for arm in plan.ARMS:
        said = put_right.get(arm, 0)
        for d, k in enumerate(said if isinstance(said, tuple) else (said,) * 3):
            mask = base | ((1 << k) - 1) << (n - k) if k > 0 else base & ~((1 << -k) - 1)
            out.append({"case": case, "draw": d, "arm": arm, "right": format(mask, "x"),
                        "notices": abs(k), "rules": 1 + abs(k), "last_right": 5 + k,
                        "did": {"file": abs(k)} if k else {}})
    return rows.Read(c, out)


class TestTheRows(unittest.TestCase):

    def test_a_lists_value_is_the_median_of_the_draws_differences(self):
        r = a_read(checked=(2, 8, 4), folder=(8, 2, 3))
        self.assertEqual(r.value("checked", "folder"), F(1, 200))        # of -6, 6 and 1
        self.assertEqual(r.value("checked", "untouched"), F(4, 200))
        self.assertEqual(r.decided("checked"), F(194, 200))
        self.assertEqual(r.value("checked", "untouched", r.all & ~r.wrong), 0)
        self.assertIsNone(r.value("checked", "untouched", 0))

    def test_level_counts_against_a_and_for_b(self):
        moving = [a_read(f"m{k}", checked=k > 0, climbs=k > 1) for k in range(10)]
        got = {n: rows.adjudicated(n, moving) for n in ("OW-a", "OW-d")}
        self.assertEqual([(g["holds"], g["value"]["lists"], g["value"]["of"]) for g in got.values()],
                         [(True, 9, 10), (False, 8, 10)])
        quiet = [a_read(f"q{k}", wrong=9, checked=-(k < 1), climbs=-(k < 2)) for k in range(10)]
        got = {n: rows.adjudicated(n, quiet) for n in ("OW-b", "OW-e")}
        self.assertEqual([(g["holds"], g["value"]["lists"]) for g in got.values()],
                         [(True, 9), (False, 8)])

    def test_each_row_reads_its_own_group(self):
        some = [a_read("m", wrong=10), a_read("q", wrong=9), a_read("never", wrong=0),
                a_read("short", n=199, wrong=90)]
        self.assertEqual({n: rows.tally(some, r)["of"] for n, r in rows.ROWS.items()},
                         {n: 1 for n in rows.ROWS})
        self.assertEqual({n for n, r in rows.ROWS.items() if r.group == "quiet"}, {"OW-b", "OW-e"})
        self.assertEqual({n for n, r in rows.ROWS.items() if r.passes}, {"OW-a", "OW-b", "OW-d",
                                                                        "OW-e"})

    def test_a_median_on_its_line_holds(self):
        for name, arm, over in (("OW-c", "checked", "folder"), ("OW-f", "climbs", "folder")):
            some = [a_read(f"m{k}", **{arm: v + 1, over: 1}) for k, v in enumerate((0, 2, 9))]
            r = rows.adjudicated(name, some)
            self.assertEqual((r["holds"], r["thin"], r["value"]["exact"]), (True, True, "1/100"))
        g = [a_read(f"m{k}", wrong=20, reference=v, climbs=1) for k, v in enumerate((11, 11, 11))]
        r = rows.adjudicated("OW-g", g)
        self.assertEqual((r["holds"], r["thin"], r["value"]["decimal"]), (True, False, 0.05))
        self.assertFalse(rows.adjudicated("OW-g", [a_read(wrong=20, reference=10, climbs=1)])["holds"])

    def test_thin_both_ways(self):
        for n, of, holds, thin in ((10, 10, True, False), (18, 20, True, True),
                                   (17, 20, False, False), (17, 19, False, True),
                                   (19, 20, True, False)):
            r = rows.adjudicated("OW-a", [a_read(f"m{k}", checked=k < n) for k in range(of)])
            self.assertEqual((r["holds"], r["thin"]), (holds, thin), (n, of))

    def test_the_owners_nobody_had_named(self):
        r = a_read()
        self.assertEqual(rows.ROWS["OW-h"].each(r), 1)
        half = rows.Read(counted("y", new="1f" + "0" * 48), [])
        self.assertEqual(half.wrong.bit_count(), 10)
        self.assertEqual(rows.ROWS["OW-h"].each(half), F(5, 10))
        self.assertIsNone(rows.new_owners(a_read(wrong=0)))

    def test_the_verdicts_as_the_prose_test_reads_them(self):
        some = [a_read(f"m{k}", checked=2, climbs=-1) for k in range(3)]
        got = rows.verdicts(some)
        self.assertEqual({n: PT.verdict(r) for n, r in got.items()}, {
            "OW-a": PT.HOLDS, "OW-b": PT.NONE, "OW-c": PT.HOLDS, "OW-d": PT.REFUTED,
            "OW-e": PT.NONE, "OW-f": PT.REFUTED, "OW-g": PT.REFUTED, "OW-h": PT.HOLDS})

    def test_the_quarters_are_the_whole_year_once(self):
        for n in (7, 200, 2000):
            r = a_read(n=n, wrong=1)
            some = [r.quarter(q) for q in range(4)]
            self.assertEqual(sum(some), r.all)
            self.assertTrue(r.quarter(0) & r.wrong)                      # the first comes first

    def test_the_readings(self):
        held = [a_read("m0", wrong=40, table=5, folder=9, told=-3, checked=8, climbs=9,
                       reference=30),
                a_read("m1", wrong=60, table=6, folder=-4, told=7, checked=9, climbs=8,
                       reference=20),
                a_read("q0", wrong=2, told=-1), a_read("n0", wrong=0, climbs=-2)]
        got = rows.readings(held, held[:2])
        self.assertEqual(set(got), {
            "arms", "other_arms", "harm", "by_quarter", "last_list",
            "without_the_arrivals_nobody_owns", "without_the_wrong_arrivals_whose_old_owner_left",
            "by_length", "by_movement", "whose", "notices", "the_rehearsal"})
        json.dumps(got)
        self.assertEqual(got["arms"]["moving"]["told"] | {"decided_right": 0}, {
            "decided_right": 0, "less_untouched": 0.01, "above": 1, "level": 0, "below": 1})
        self.assertEqual(got["other_arms"]["the best free arm"], {"folder": 1, "checked": 1})
        self.assertEqual(got["other_arms"]["OW-g"][
            "the best free arm of each list, after the fact"]["exact"], str(F(21 + 11, 400)))
        lost = got["harm"]["moving"]["told"]
        self.assertEqual((lost["lists_below"], lost["by"], lost["arrivals_turned_wrong"],
                          lost["turned_wrong_by_quarter"]), (1, -0.015, 9, [0, 0, 0, 9]))
        self.assertEqual(got["harm"]["never wrong"]["climbs"]["lists_below"], 1)
        self.assertEqual(got["last_list"]["moving"]["told"]["below"], 1)
        self.assertEqual(got["whose"]["moving"]["somebody the old list never named"],
                         {"median": 1.0, "in_all": 100})
        self.assertEqual(got["notices"]["moving"]["folder"]["in_all"], 39)
        self.assertEqual({k: v["OW-a"]["of"] for k, v in got["by_movement"].items()},
                         {"share wrong untouched under 0.25": 1,
                          "share wrong untouched of 0.25 or more": 1})

    def test_a_row_without_some_arrivals(self):
        c = counted("x", wrong=20, nobody=format(((1 << 10) - 1) << 190, "x"))
        r = rows.Read(c, [{"arm": a, "draw": d, "right": format(
            (1 << 180) - 1 | (((1 << 10) - 1) << 190 if a == "checked" else 0), "x")}
            for a in plan.ARMS for d in plan.DRAWS])
        self.assertEqual(rows.ROWS["OW-a"].each(r), F(10, 200))
        self.assertEqual(rows.the_rows(lambda r: r.all & ~r.nobody)["OW-a"].each(r), 0)


class TestTheChecks(unittest.TestCase):

    def seen(self, seed: int, spent: bool = True) -> gates.Seen:
        h = a_year(seed)
        year = material.Year(h)
        return gates.Seen(material.row(h), material.counted(year, spent),
                          play.played(year) if spent else [], [] if spent else None)

    def test_without_the_histories_the_checks_say_so_and_fail(self):
        g, _ = gates.gate_material({"passes": True}, [], [])
        self.assertFalse(g["passes"])
        self.assertIn("the histories are not in", g["problems"][0])
        self.assertFalse(gates.gate_rehearsal([], [])["passes"])
        self.assertFalse(gates.gate_arms([], [])["passes"])

    def test_the_material(self):
        held, spent = [self.seen(k, False) for k in range(3)], [self.seen(9)]
        digests = {"held_out": [3, material.sha(sorted(s.row for s in held))],
                   "development": [1, material.sha(sorted(s.row for s in spent))]}
        real = material.counts
        counts = {"lists": {"short": 3, "no change": 1}, "longest_start": 0}
        with mock.patch.multiple(plan, DIGESTS=digests, POPULATION=4, LONGEST_START=0,
                                 COUNTS={"lists": counts["lists"]}), \
                mock.patch.object(material, "counts", return_value=counts):
            self.assertTrue(gates.gate_material({"passes": True}, held, spent)[0]["passes"])
            self.assertFalse(gates.gate_material({"passes": False}, held, spent)[0]["passes"])
            self.assertFalse(gates.gate_material({"passes": True}, held[1:], spent)[0]["passes"])
            counts["longest_start"] = 1
            self.assertFalse(gates.gate_material({"passes": True}, held, spent)[0]["passes"])
        big = [counted(f"m{k}", wrong=10 * k) for k in range(1, 4)] + [
            counted(f"q{k}", wrong=k) for k in range(3)] + [
            counted(f"b{k}", rules_at_the_start=0) for k in range(2)]
        got = real(big, 9)
        self.assertEqual(got["lists"], {"moving": 3, "quiet": 2, "never wrong": 1, "born": 2,
                                        "short": 0, "no change": 1, "no list": 0})
        self.assertEqual((got["moving"]["wrong"], got["moving"]["wrong_in_all"],
                          got["all quiet"]["arrivals"]), ([0.075, 0.1, 0.125], 60, 600))

    def test_the_arms_part(self):
        s = self.seen(5)
        with mock.patch.object(plan, "PLAIN_CASES", 1):
            self.assertTrue(gates.gate_arms([s], [])["passes"])
            self.assertFalse(gates.gate_arms([s], ["x"])["passes"])
            self.assertFalse(gates.gate_arms([s._replace(parts=["told, draw 1"])], [])["passes"])
        self.assertFalse(gates.gate_arms([s], [])["passes"])
        h = a_year(5)
        self.assertEqual(gates.apart(h, s.runs, 60), [])
        turned = dict(s.runs[4], right=format(int(s.runs[4]["right"], 16) ^ 1, "x"))
        self.assertEqual(gates.apart(h, [turned], 60), [f"{turned['arm']}, draw 0"])
        self.assertEqual(gates.apart(h, [turned], 60, first=59), [])

    def rehearsal(self) -> tuple[list[gates.Seen], list[gates.Seen]]:
        spent, held = [], []
        for k in range(6):
            r = a_read(f"o{k % 3}/x@{k}", wrong=10 + 5 * k if k < 4 else 5, checked=k, climbs=3,
                       folder=2, reference=9)
            spent.append(gates.Seen([], r.of, list(r.runs.values()), None))
            held.append(gates.Seen([], counted(f"h{k}", wrong=12 + k if k < 4 else 3), [], None))
        return spent, held

    def test_the_rehearsal_comes_back_or_the_plan_stops(self):
        spent, held = self.rehearsal()
        reads = rows.reads([s.counted for s in spent], [r for s in spent for r in s.runs])
        want = {"REHEARSAL": rows.rehearsed(reads), "RUNS": 126, "RUNS_SHA": gates.runs_digest(spent),
                "ARITHMETIC": rows.arithmetic(reads, [s.counted for s in held])}
        self.assertEqual(want["REHEARSAL"]["repositories"], [3, 2, 0])
        self.assertEqual(want["ARITHMETIC"]["OW-a"][0], "3 of 4")
        self.assertEqual(want["ARITHMETIC"]["OW-g"][:4], ("0.0300", "0.00", "0.00", "0.00"))
        with mock.patch.multiple(plan, **want):
            self.assertTrue(gates.gate_rehearsal(spent, held)["passes"])
            moved = spent[0].runs[-1]
            moved["right"] = format(int(moved["right"], 16) ^ 1, "x")
            self.assertFalse(gates.gate_rehearsal(spent, held)["passes"])


class TestTheStage(unittest.TestCase):

    def test_a_round_trip(self):
        year = material.Year(a_year(3))
        c, runs = material.counted(year, False), play.played(year)
        raw = score.packed([c], runs, what="x")
        self.assertEqual(raw, score.packed([c], runs, what="x"))
        self.assertEqual(score.unpacked(raw), ([c], runs))
        said = raw and json.dumps(score.unpacked(raw))
        for word in ("c.md", "@r", "/a/"):
            self.assertNotIn(word, said)

    def test_the_stage_whole_and_the_rows_again_from_its_record(self):
        """Histories made up, one of them with no change; every process real."""
        ok = {"passes": True, "what": "", "problems": [], "suite": {}, "found": 1, "unsigned": 0,
              "runs_played_twice": 0, "cases_played_twice": 0, "made_up_lists": 0}
        with tempfile.TemporaryDirectory() as d:
            at = Path(d)
            some = [a_year(k, 210) for k in range(3)] + [history("* @a", {}, case="made/none")]
            files = [at / f"{k}.json.gz" for k in range(len(some))]
            for f, h in zip(files, some):
                write(f, h)
            held = [gates.do(("held", f)) for f in files]
            spent = [gates.Seen(material.row(a_year(9)), material.counted(
                material.Year(a_year(9)), True), play.played(material.Year(a_year(9))), [])]
            out = at / "results"
            paths_ = {"POPULATION_PATH": out / "population.json", "RUNS_PATH": out / "runs.json.gz",
                      "SCORE_PATH": out / "score.json"}
            with mock.patch.multiple(plan, OUT=out, **paths_), \
                    mock.patch.object(plan, "refuse_unsigned", return_value=ok), \
                    mock.patch.object(material, "held_out", return_value=files), \
                    mock.patch.object(gates, "WORKERS", 2), mock.patch.object(
                        gates, "run_all", return_value=gates.Checks(ok, ok, ok, ok, {"seconds": 0},
                                                                    held, spent)), \
                    mock.patch("builtins.print"):
                self.assertEqual(score.main([]), 0)
                self.assertEqual({p.name for p in out.iterdir()},
                                 {"population.json", "runs.json.gz", "score.json"})
                got = json.loads((out / "score.json").read_text())
                now, rehearsal = score.committed(out / "runs.json.gz")
                population = json.loads((out / "population.json").read_text())
        self.assertEqual(([r.case for r in now], [r.case for r in rehearsal]),
                         (["made/up0", "made/up1", "made/up2"], ["made/up9"]))
        self.assertEqual(json.loads(json.dumps(rows.verdicts(now))),
                         {n: r for n, r in got["rows"].items() if n != "OW-i"})
        self.assertEqual(set(got["rows"]), {f"OW-{x}" for x in "abcdefghi"})
        self.assertEqual(PT.verdict(got["rows"]["OW-i"]), PT.REPORTED)
        self.assertEqual((got["played_twice"]["agree"], got["played_twice"]["lists"],
                          got["played_twice"]["part"]), (3, 3, {}))
        self.assertEqual((len(population["held_out"]), len(population["development"])), (4, 1))
        self.assertEqual({len(r) for r in population["held_out"]}, {len(population["columns"])})
        self.assertIn("_env", got)

    def test_the_second_reading_names_where_the_two_part(self):
        c = counted("x", rules_at_the_start=0)
        jobs = [(Path("x"), c, [{"draw": 0}, {"draw": 1}]),
                (Path("y"), counted("y", paths=plan.PLAIN_WITHIN + 1), [{"draw": 0}])]

        class Pool:
            def __init__(self, n): pass
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def map(self, f, some, chunksize): return [["told, draw 0"] for _ in some]
        with mock.patch.object(score.multiprocessing, "get_context") as ctx:
            ctx.return_value.Pool = Pool
            got = score.twice(jobs)
        self.assertEqual((got["lists"], got["runs"], got["agree"], got["part"],
                          got["left_out_for_their_size"]), (1, 1, 0, {"x": ["told, draw 0"]}, ["y"]))

    @unittest.skipUnless((REPO / plan.RUNS_PATH).exists(), "the stage has not run")
    def test_the_committed_rows_again_from_the_committed_runs(self):
        now, rehearsal = score.committed(REPO / plan.RUNS_PATH)
        got = json.loads((REPO / plan.SCORE_PATH).read_text())["rows"]
        self.assertEqual(json.loads(json.dumps(rows.verdicts(now))),
                         {n: r for n, r in got.items() if n != "OW-i"})
        self.assertEqual(rows.rehearsed(rehearsal)["table"], plan.REHEARSAL["table"])


if __name__ == "__main__":
    unittest.main()
