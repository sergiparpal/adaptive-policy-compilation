"""
PLAN_REAL_BIRTHS.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, §7's digests, §1's counts and §0's two tables, by value and as
    the plan prints them, so that moving one after a figure exists is visible in a diff;
    and what closed plans define, imported from them as the same objects.
  * The gate: it counts every signature line, a line left blank in any way is unsigned,
    and the stage exits on an unsigned plan before it reads or writes anything.
  * That a held-out list is played in the stage alone.
  * A first year: which list is in force at its first arrivals, what is cut from a year of
    `PLAN_REAL_DRIFT.md`'s, what is counted of it, each floor at its edge, and what a closed
    plan had played.
  * A first year taken again out of a small repository made here, and each clone that does
    not reach the birth refused.
  * `shortest` against the definition of a cheapest list, tried whole on small worlds; its
    price, its ties, its window and what a notice does to older news of the same file.
  * `line` against the closed module that defines it, and every program against a second
    version on random histories.
  * The rows at their edges, the thin label both ways, each reading, and the stage whole from
    histories made up to the record as `tests/test_prose_tables.py` reads it.

**No test here opens a history of the drafter's, which are not in the repository; none
reads a figure of a row, and none says whether the plan is signed.**
"""

from __future__ import annotations

import ast
import gzip
import itertools
import json
import random
import re
import subprocess
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_births import fetch, gates, material, plain, plan, play, rows, score, shortest
from real_drift import plan as RD
from real_drift.fetch import Clone as ClosedClone
from real_drift.gates import decisions
from real_drift.material import heard
from real_model import loop
from real_model import plan as RM
from real_model.material import Channel, blind
from tests import test_prose_tables as PT

REPO = Path(__file__).resolve().parent.parent
TEXT = (REPO / plan.PLAN).read_text()
FLAT = re.sub(r"\s+", " ", TEXT)
EVERY = [f"{x}/{y}/{z}" for x in "ab" for y in "ab" for z in ("c.md", "d.go")] + [
    f"{x}/{y}" for x in "ab" for y in ("c.md", "d.go")] + ["c.md", "d.go"]
PATTERNS = ("*", "/a/", "/b/", "/a/b/", "b", "*.md", "/a/*.go", "/b/a", "/a/b/c.md")


def history(birth: str, moves: dict[int, str], *files: str, case: str = "made/up",
            tree: tuple[str, ...] = ("CODEOWNERS",)) -> dict:
    """A first year of changes. `moves` gives the list after each that moves it."""
    return {"repo": case, "start": "s", "end": "e", "born": 1500000000, "first": list(tree),
            "last": sorted({*tree, *files}),
            "commits": [[str(k), 0, f.split("|")] for k, f in enumerate(files, 1)],
            "versions": [[0, None], [0, birth], *([k, text] for k, text in sorted(moves.items()))]}


def a_list(rng: random.Random) -> str:
    out = ["* @r"] if rng.random() < .5 else []
    for _ in range(rng.randint(1, 5)):
        who = rng.choice("rstn")
        out.append(rng.choice(PATTERNS) + ("" if who == "n" else f" @{who}"))
    return "\n".join(out)


def a_year(seed: int, n: int = 60, **has) -> dict:
    """A random first year whose list moves now and then."""
    rng = random.Random(seed)
    files = [rng.choice(EVERY) for _ in range(n)]
    moves = {k: a_list(rng) for k in rng.sample(range(1, n), 3)}
    return history(a_list(rng), moves, *files, case=f"made/up{seed}",
                   tree=tuple(rng.sample(EVERY, 6))) | has


def write(path: Path, h: dict) -> None:
    with gzip.open(path, "wt", encoding="utf8", errors="surrogateescape") as f:
        json.dump(h, f)


class TestTheConstants(unittest.TestCase):

    def test_the_lines_the_floors_and_the_prices(self):
        self.assertEqual(plan.LINES, {
            "BI-a": F(9, 10), "BI-b": F(1, 100), "BI-c": F(1, 100), "BI-d": F(1, 100),
            "BI-e": F(1, 20), "BI-f": F(1, 100), "BI-g": F(1, 20), "BI-h": F(1, 3)})
        self.assertEqual((plan.AT_MOST, plan.BI_H_ROOM), (("BI-f",), F(1, 20)))
        self.assertEqual((plan.LEAST_ARRIVALS, plan.LEAST_BYTES, plan.LEAST_OWNERS), (200, 1000, 4))
        self.assertEqual((plan.YEAR, plan.BEFORE), (31536000, 1767052800))
        self.assertEqual((plan.FOR_A_FOLDER, plan.FOR_A_FILE, plan.FOR_A_SILENCE,
                          plan.FOR_A_NOTICE), (2, F(5, 2), 1, 3))
        self.assertEqual((shortest.FOLDER, shortest.FILE, shortest.SILENCE, shortest.NOTICE),
                         (4, 5, 2, 6))
        self.assertEqual((plan.ARITHMETIC_SEED, plan.WAYS, plan.TIMES, plan.CLOSEST),
                         ("PLAN_REAL_BIRTHS/arithmetic/{row}/{way}",
                          ("drawn", "twice", "matched"), 2000, 5))

    def test_the_programs(self):
        self.assertEqual(plan.PROGRAMS, (
            "untouched", "table", "folder", "told", "checked", "climbs", "line", "shortest",
            "reference", "born", "given"))
        self.assertEqual(plan.FREE, plan.PROGRAMS[1:8])
        self.assertEqual(plan.PLAYED, (*plan.PROGRAMS, "asks"))
        self.assertEqual(plan.TWICE, ("line", "shortest", "given", "asks"))

    def test_what_closed_plans_define(self):
        for name in ("WHERE", "LEAST_ARRIVALS", "ARRIVALS", "COVERAGE", "DRAWS", "WINDOW", "PRICE"):
            self.assertIs(getattr(plan, name), getattr(RD, name), name)
        self.assertEqual((plan.ARRIVALS, plan.COVERAGE, plan.DRAWS, plan.WINDOW, plan.PRICE),
                         (2000, 0.5, (0, 1, 2), 500, 3))
        self.assertEqual((plan.ALL, plan.SINCE), (60, 2))
        self.assertIs(plan.ALL, RM.ALL)
        self.assertIs(plan.SINCE, RM.SINCE)

    def test_the_plan_prints_them(self):
        for said in ("`BI_A = 9/10`", "`BI_B = BI_C = BI_D = BI_F = 0.01`",
                     "`BI_E = BI_G = BI_H_ROOM = 0.05`", "`BI_H = 1/3`",
                     *(x[1] for x in plan.DIGESTS.values()), plan.RUNS_SHA,
                     f"{plan.RUNS:,} runs", f"| the {plan.DIGESTS['held_out'][0]} held-out histories |",
                     f"| the {plan.DIGESTS['rehearsed'][0]} rehearsed births, cut at the birth |",
                     "`PLAN_REAL_BIRTHS/arithmetic/{row}/{way}`"):
            self.assertIn(said, FLAT, said)
        for name, line in plan.LINES.items():
            edge = {F(1, 100): "0.01", F(1, 20): "0.05"}.get(line, str(line))
            yes, no = ("≤", ">") if name in plan.AT_MOST else ("≥", "<")
            self.assertRegex(TEXT, rf"(?m)^\| \*\*{name}\*\* .*\*\*{yes} {edge}\*\* \| "
                                   rf"\*\*{no} {edge}\*\* \|$")

    def test_the_rehearsal_as_the_plan_prints_it(self):
        printed = {}
        for name, *some in re.findall(r"(?m)^  \| `(\w+)` \|" + r" ([\d.]+) \|" * 4
                                      + r" (\S+) \|" * 2 + r" (\d+) \|" * 2 + "$", TEXT):
            printed[name] = (*some[:4], *(0 if x == "—" else int(x) for x in some[4:]))
        self.assertEqual(printed, plan.REHEARSAL["table"])
        small = plan.REHEARSAL["with_the_small_ones"]
        for said in (f"they were {plan.REHEARSAL['births']}, of which "
                     f"{plan.REHEARSAL['with_200_arrivals']} had 200 arrivals or more",
                     f"**{plan.REHEARSAL['read']} of those had four owners or more**",
                     f"and {plan.REHEARSAL['development']} from development",
                     f"had {plan.REHEARSAL['rules_at_the_birth']} rules at the birth and "
                     f"{plan.REHEARSAL['rules_at_the_end']} at the end",
                     f"`untouched` on {small['BI-a']}, is {small['BI-b']} above `folder`, and is "
                     f"{small['BI-g']} below `reference`", f"is worth {small['BI-e']}"):
            self.assertIn(said, FLAT, said)

    def test_the_arithmetic_as_the_plan_prints_it(self):
        printed = {}
        for name, x, a, b, c, lo, hi in re.findall(
                r"(?m)^\| `(BI-[a-h])` \| ([^|]+) \| [≥≤] [\d./]+ \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| "
                r"(\S+) to (\S+) \|$", TEXT):
            printed[name] = tuple(y.replace("−", "-") for y in (x, a, b, c, lo, hi))
        self.assertEqual(printed, plan.ARITHMETIC)

    def test_the_counts_as_the_plan_prints_them(self):
        n, read = plan.COUNTS["lists"], plan.COUNTS["read"]
        steps = [int(x.replace(",", "").strip("*")) for x in re.findall(
            r"(?m)^\| [^|]+ \| (\**[\d,]+\**) \|$", TEXT.split("| step | repositories |")[1]
            .split("\n\n")[0])]
        self.assertEqual(steps, [*plan.FRAME, *n.values()])
        for name, key in (("arrivals nobody owns", "nobody"), ("arrivals", "arrivals"),
                          ("rules at the birth", "rules_at_the_birth"),
                          ("rules a year later", "rules_at_the_end"),
                          ("changes to the list in the year", "list_changes"),
                          ("owners among the arrivals", "owners"), ("files a year later", "files")):
            row = next(x for x in TEXT.splitlines() if x.startswith(f"| {name} |"))
            cell = row.split(" | ")[1].strip(" |")
            self.assertEqual([float(x.replace(",", "")) for x in cell.split(", ")], read[key], name)
        years = ", ".join(f"{y} ({k})" for y, k in read["born"].items())
        for said in (f"**They have {read['arrivals_in_all']:,} arrivals**, and {read['full']} of",
                     f"Nobody owns {read['nobody_in_all']:,} of them", years,
                     f"{read['met']} of the {n['read']} had a list",
                     f"which keeps {read['of_an_organisation_not_met']} of the {n['read']}",
                     f"needs {-(-9 * n['read'] // 10)} of the {n['read']} lists**, and `BI-h` "
                     f"{-(-n['read'] // 3)}.", f"{plan.RESERVE} repositories had their list"):
            self.assertIn(said, FLAT, said)
        self.assertEqual(sum(read["born"].values()), n["read"])


class TestTheGate(unittest.TestCase):

    def signed(self, *said: str) -> dict:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "PLAN_X.md"
            path.write_text("# a plan\n\n" + "\n".join(said) + "\n")
            return plan.gate_signature(path)

    def test_it_reads_this_plan_and_counts_every_line(self):
        self.assertEqual(plan.PLAN, Path("PLAN_REAL_BIRTHS.md"))
        self.assertEqual(plan.gate_signature()["found"], plan.MIN_SIGNATURES)
        name = "**Signed by Sergi: Sergi Parpal (date: 2027-01-01)**"
        self.assertTrue(self.signed(name)["passes"])
        self.assertFalse(self.signed()["passes"])
        self.assertFalse(plan.gate_signature(Path("no such plan.md"))["passes"])
        for blank in ("**Signed by Sergi: ______ (date: ______)**", "**Signed by Sergi:  (date: )**",
                      "**Signed by Sergi: (date: 2027-01-01)**", "**Signed by Sergi: Sergi**",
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
               "unsigned": 0, "runs_played_twice": 0, "births_played_twice": 0, "made_up_lists": 0}
        checks = gates.Checks(bad, bad, bad, bad, {"seconds": 0}, [], [])
        with mock.patch.object(plan, "refuse_unsigned", return_value={}), \
                mock.patch.object(gates, "run_all", return_value=checks), \
                mock.patch.object(score, "spread") as played, mock.patch("builtins.print"), \
                self.assertRaisesRegex(SystemExit, "blocking check failed"):
            score.main([])
        played.assert_not_called()

    def test_a_held_out_list_is_played_in_the_stage_alone(self):
        """The checks count them and play none."""
        named = {(f.name, node.value.id) for f in (REPO / "real_births").glob("*.py")
                 for node in ast.walk(ast.parse(f.read_text()))
                 if isinstance(node, ast.Attribute) and node.attr == "held_out"
                 and isinstance(node.value, ast.Name)}
        self.assertEqual(named, {("gates.py", "material"), ("material.py", "RD")})
        self.assertEqual([f.name for f in (REPO / "real_births").glob("*.py")
                          if "held_out_runs" in f.read_text()], ["score.py"])
        with tempfile.TemporaryDirectory() as d, mock.patch.object(play, "played") as played, \
                mock.patch.object(plain, "Year") as long:
            path = Path(d) / "x.json.gz"
            write(path, a_year(1))
            seen = gates.do((gates.HELD, path))
            write(path, a_year(1, case="o/x") | {"repo": "elastic/kibana", "born": plan.BEFORE - 9})
            with mock.patch.object(material, "met", return_value={"": frozenset({"elastic/kibana"})}):
                self.assertIsNone(gates.do((gates.HELD, path)))
        self.assertEqual((seen.runs, seen.parts, seen.twice), ([], [], 0))
        played.assert_not_called()
        long.assert_not_called()

    def test_no_module_knows_the_hidden_policy(self):
        for f in (REPO / "real_births").glob("*.py"):
            self.assertNotIn("hidden_policy", f.read_text(), f.name)


class TestTheMaterial(unittest.TestCase):

    def test_the_first_arrival_meets_the_list_that_was_born(self):
        year = material.Year(history("* @a", {2: "/x @c"}, "p", "CODEOWNERS", "p", "x"))
        self.assertEqual(year.versions[0], ())
        self.assertEqual([(a.path, a.owner, a.version) for a in year.arrivals],
                         [("p", ("@a",), 1), ("CODEOWNERS", ("@a",), 1), ("p", (), 2),
                          ("x", ("@c",), 2)])

    def test_a_year_cut_at_the_birth(self):
        h = history("", {}, "p", "CODEOWNERS|q", "p", "CODEOWNERS", "r", tree=("z",))
        h["commits"][1][1] = 77
        h["versions"] = [[0, None], [1, "# none yet"], [2, "* @a"], [4, "* @b"]]
        got = material.cut(h)
        self.assertEqual(got["versions"], [[0, None], [0, "* @a"], [2, "* @b"]])
        self.assertEqual((got["born"], got["first"]), (77, ["CODEOWNERS", "p", "q", "z"]))
        self.assertEqual([c[2] for c in got["commits"]], [["p"], ["CODEOWNERS"], ["r"]])
        self.assertEqual([a.owner for a in material.Year(got).arrivals],
                         [("@a",), ("@a",), ("@b",)])
        self.assertEqual((h["versions"][1], len(h["commits"])), ([1, "# none yet"], 5))
        for some in ([[0, "* @a"], [2, "* @b"]], [[0, None]], [[0, None], [1, "#"]]):
            self.assertIsNone(material.cut(h | {"versions": some}), some)

    def test_what_is_counted(self):
        h = history("* @a\n/x/ @b\n/n/", {2: "* @a\n/x/ @c"}, "x/1", "CODEOWNERS", "n/1", "x/1",
                    "y", case="o/none")
        with mock.patch.object(material, "met", return_value={"f": frozenset({"O/other"})}):
            material.organisations_met.cache_clear()
            c = material.counted(h, True, True)
        material.organisations_met.cache_clear()
        self.assertEqual(c, {
            "case": "o/none", "rehearsal": True, "development": True, "born": 1500000000,
            "changes": 5, "arrivals": 5, "bytes": 11, "owners": 3, "nobody": "0",
            "rules_at_the_birth": 3, "rules_at_the_end": 2, "list_changes": 1, "files": 4,
            "met": False, "organisation_met": True})
        self.assertEqual(tuple(c), material.COLUMNS)
        c = material.counted(history("/x/ @b", {}, "y", "x/1", "y"))
        self.assertEqual((decisions(c["nobody"], 3), c["owners"]), ("101", 2))

    def test_the_floors_at_their_edges(self):
        def of(arrivals: int, size: int, owners: int, rehearsal: bool = False) -> tuple:
            c = {"arrivals": arrivals, "bytes": size, "owners": owners, "rehearsal": rehearsal}
            return material.long_enough(c), material.is_read(c)
        self.assertEqual([of(200, 1000, 4), of(199, 1000, 4), of(200, 999, 4), of(200, 1000, 3),
                          of(200, 1, 4, True), of(199, 1, 4, True)],
                         [(True, True), (False, False), (False, False), (True, False), (True, True),
                          (False, False)])

    def test_what_a_closed_plan_had_played(self):
        year = plan.YEAR
        with mock.patch.object(material, "met", return_value={"f": frozenset({"o/x"})}):
            self.assertTrue(material.played_before("o/x", plan.BEFORE - year + 1))
            self.assertFalse(material.played_before("o/x", plan.BEFORE - year))
            self.assertFalse(material.played_before("o/y", plan.BEFORE - 1))
        got = material.met()
        self.assertEqual({f: len(some) > 9 for f, some in got.items()}, dict.fromkeys(
            material.MET, True))
        self.assertTrue(all("/" in x and "@" not in x for some in got.values() for x in some))

    def test_the_counts_of_some(self):
        some = [counted(f"o/{k}", n=200 + k, nobody_of=10 * k, bytes=999 if k == 4 else 1000,
                        owners=3 if k == 3 else 4, met=k == 0) for k in range(5)]
        got = material.counts([*some, counted("o/short", n=199)])
        self.assertEqual(got["lists"], {"histories": 6, "200 arrivals": 5, "1,000 bytes": 4, "read": 3})
        self.assertEqual((got["read"]["arrivals"], got["read"]["arrivals_in_all"], got["read"]["met"],
                          got["read"]["nobody_in_all"], got["read"]["born"]),
                         ([200.5, 201, 201.5], 603, 1, 30, {"2017": 3}))
        self.assertNotIn("read", material.counts(some[:1]))


class TestTheFetcher(unittest.TestCase):

    def test_a_first_year_out_of_a_repository(self):
        with tempfile.TemporaryDirectory() as d:
            at = Path(d) / "repo"
            at.mkdir()

            def git(*said: str, when: int = 0) -> str:
                env = {"GIT_AUTHOR_DATE": f"{when} +0000", "GIT_COMMITTER_DATE": f"{when} +0000",
                       "HOME": d, "PATH": "/usr/bin:/bin:/usr/local/bin", "GIT_CONFIG_NOSYSTEM": "1"}
                return subprocess.run(["git", "-C", str(at), "-c", "user.name=x", "-c",
                                       "user.email=x", "-c", "init.defaultBranch=main", "-c",
                                       "commit.gpgsign=false", *said], check=True,
                                      capture_output=True, text=True, env=env).stdout.strip()

            def commit(files: dict[str, str], when: int) -> str:
                for name, text in files.items():
                    f = at / name
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.write_text(text)
                git("add", "-A", when=when)
                git("commit", "-q", "-m", "x", when=when)
                return git("rev-parse", "HEAD")

            git("init", "-q")
            t = 1500000000
            root = commit({"a/1": "1"}, t)
            empty = commit({"CODEOWNERS": "# soon"}, t + 1)
            born = commit({"CODEOWNERS": "* @a"}, t + 2)
            commit({"a/2": "2"}, t + 3)
            last = commit({"docs/CODEOWNERS": "* @b", ".github/CODEOWNERS": "* @c"}, t + 4)
            branch = git("log", "--first-parent", "--reverse", "--format=%H").split()
            git("config", "uploadpack.allowAnySHA1InWant", "true")
            git("config", "uploadpack.allowFilter", "true")

            clone = object.__new__(ClosedClone)
            clone.at, clone.env = str(at), None
            got = fetch.year(clone, "o/x", born, last, branch)
            self.assertEqual(got["versions"], [[0, None], [0, "* @a"], [2, "* @c"]])
            self.assertEqual((got["born"], got["first"], [c[2] for c in got["commits"]]),
                             (t + 2, ["CODEOWNERS", "a/1"],
                              [["a/2"], [".github/CODEOWNERS", "docs/CODEOWNERS"]]))
            self.assertEqual((got["start"], got["end"], len(got["last"])), (born, last, 5))
            for first in (root, empty, branch[3]):
                with self.assertRaisesRegex(ValueError, "no list was born there"):
                    fetch.year(clone, "o/x", first, last, branch)
            with self.assertRaisesRegex(ValueError, "not the main branch"):
                fetch.year(clone, "o/x", born, last, [*branch[:-1], "0" * 40])

            # the same through a clone, held to what the record fixes
            fetched = fetch.Clone(f"file://{at}", f"{d}/bare", last, "--filter=tree:0")
            self.assertEqual([c for c, _ in fetched.branch(last)], branch)
            row = material.row(got)
            real, to = fetch.Clone, Path(d) / "held" / "o__x.json.gz"
            local = lambda url, *said: real(f"file://{at}", *said)       # noqa: E731
            with mock.patch.object(fetch, "Clone", local):
                self.assertEqual(fetch.fetch(fetch.Wanted(row, to)),
                                 {"case": "o/x", "changes": 2, "versions": 3})
                self.assertEqual(material.row(material.load(to)), row)
                to.unlink()
                other = [*row[:5], "0" * 64, *row[6:]]
                self.assertIn("not the history", fetch.fetch(fetch.Wanted(other, to))["failed"])
                self.assertIn("no list was born", fetch.fetch(fetch.Wanted(
                    ["o/x", empty, *row[2:]], to))["failed"])
                self.assertFalse(to.exists())

            # a clone that begins at the birth is refused; a repository that does is not
            shallow = fetch.Clone(f"file://{at}", f"{d}/cut", last, "--depth=3")
            with self.assertRaisesRegex(ValueError, "does not reach"):
                fetch.year(shallow, "o/x", born, last, branch)
            self.assertEqual(fetch.year(shallow, "o/x", born, last, branch[2:]), got)

    def test_what_is_wanted(self):
        with tempfile.TemporaryDirectory() as d:
            at = Path(d)
            with mock.patch.multiple(plan, POPULATION_PATH=at / "population.json", HISTORIES=at):
                with self.assertRaises(SystemExit):
                    fetch.wanted()
                rows_ = [["o/x", "f", "l", 3], ["o/y", "f", "l", 3]]
                (at / "population.json").write_text(json.dumps({"held_out": rows_}))
                (at / "o__y.json.gz").write_text("")
                self.assertEqual(fetch.wanted(), [fetch.Wanted(rows_[0], at / "o__x.json.gz")])


class TestTheCheapestList(unittest.TestCase):

    def cost(self, rules: dict, entries: list[tuple]) -> int:
        folders = {x for p, _, _ in entries for x in plain.above(p)} | {""}
        return sum(4 if x in folders else 5 for x in rules) + sum(
            w for p, who, w in entries if plain.decides(rules, p) != who)

    def some(self, rng: random.Random, files: list[str], n: int) -> list[tuple]:
        return [(rng.choice(files), rng.choice(((), ("@a",), ("@b",))), rng.choice((2, 2, 6)))
                for _ in range(n)]

    def written(self, entries: list[tuple]) -> dict:
        tree = shortest.Tree()
        for e in entries:
            tree.add(*e)
        return tree.write()

    def test_no_list_there_is_costs_less(self):
        """Every list over a small world, tried."""
        files, owners = ["x/1", "x/2", "y", "x/z/3"], ((), ("@a",), ("@b",))
        names = ["", "x", "x/z", *files]
        every = [{x: who for x, who in zip(names, said) if who is not None}
                 for said in itertools.product((None, *owners), repeat=len(names))]
        rng = random.Random(3)
        for _ in range(6):
            entries = self.some(rng, files, rng.randint(1, 9))
            got = self.written(entries)
            self.assertEqual(self.cost(got, entries), min(self.cost(r, entries) for r in every))

    def test_the_two_versions_write_the_same_as_entries_come_and_go(self):
        rng, lists = random.Random(5), 0
        for _ in range(60):
            tree, held = shortest.Tree(), []
            for _ in range(40):
                if held and rng.random() < .3:
                    path, who, weight = held.pop(rng.randrange(len(held)))
                    tree.add(path, who, -weight)
                else:
                    held += self.some(rng, EVERY + ["a/b"], 1)       # a name both file and folder
                    tree.add(*held[-1])
                got = tree.write()
                self.assertEqual(got, plain.cheapest(held), held)
                for path in EVERY + ["elsewhere/x"]:
                    self.assertEqual(shortest.owner(got, path), plain.decides(got, path))
                lists += bool(got)
        self.assertGreater(lists, 1500)

    def test_the_ties(self):
        a, b = ("@a",), ("@b",)
        self.assertEqual(self.written([("x/1", a, 6)]), {"": a})          # of root, x and the file
        self.assertEqual(self.written([("x/1", a, 4)]), {"": a})          # as cheap with it as without
        self.assertEqual(self.written([("x/1", a, 3)]), {})
        self.assertEqual(self.written([("x/1", b, 6), ("y/1", a, 6)]), {"": a, "x": b})
        self.assertEqual(self.written([("x/1", a, 6), ("x/2", (), 5)]), {"x/1": a})
        self.assertEqual(self.written([]), {})

    def test_a_folder_is_a_name_with_something_beneath(self):
        """A file costs a half more, and the same name with an entry under it does not."""
        said = [("q", (), 9), ("x/y", ("@a",), 5), ("x/z", (), 9)]
        self.assertEqual(self.written(said), {"x/y": ("@a",)})
        self.assertEqual(self.written([(p, w, 4 if p == "x/y" else n) for p, w, n in said]), {})
        self.assertEqual(self.written([("q", (), 9), ("x/y", ("@a",), 2), ("x/y/k", ("@a",), 2),
                                       ("x/z", (), 9)]), {"x/y": ("@a",)})


class TestThePrograms(unittest.TestCase):

    def right(self, h: dict, name: str, speaks: list[bool] | None = None) -> str:
        n = len(material.Year(h).arrivals)
        first, second = gates.every_answer(h, speaks or [True] * n)[name]
        self.assertEqual(first, second)
        return first

    def test_the_made_up_lists(self):
        self.assertEqual(gates.worked(), [])
        for m in gates.MADE_UP:
            self.assertEqual(tuple(m.right), plan.PLAYED)
        some = gates.MADE_UP[0]
        with mock.patch.object(gates, "MADE_UP", (some._replace(
                right=some.right | {"line": "11111"}),)):
            self.assertEqual(len(gates.worked()), 2)

    def test_the_two_versions_on_random_histories(self):
        wrong = 0
        for seed in range(25):
            h = a_year(seed)
            c, runs = material.counted(h), play.played(h, (0,))
            self.assertEqual([r["program"] for r in runs], list(plan.PLAYED))
            self.assertEqual(gates.apart(h, runs, 60, (*plan.TWICE, plan.BORN)), [], seed)
            self.assertEqual(gates.closed_apart(h, runs, 60), [], seed)
            wrong += sum(decisions(r["right"], c["arrivals"]).count("0") for r in runs)
        self.assertGreater(wrong, 4000)

    def test_line_is_the_closed_plans(self):
        for seed in range(12):
            h = a_year(seed)
            year = material.Year(h)
            for draw in plan.DRAWS:
                channel = Channel(year, draw)
                for over in (blind(h), blind(material.from_the_birth(h))):
                    want = loop.play(over, channel, loop.the_line, most=10 ** 9, takes=0)
                    got = play.line(over, channel, year.last)
                    self.assertEqual(got.right, [a.owner == x for a, x in
                                                 zip(year.arrivals, want.gave)])
                    self.assertEqual((got.rules, sum(got.did.values()), got.did.get("line", 0)),
                                     (want.rules, len(want.steps), sum(s.taken for s in want.steps)))

    def test_a_program_not_told_changes_nothing(self):
        h = a_year(2)
        got = gates.every_answer(h, [False] * 60)
        for name in plan.PLAYED[:9]:
            self.assertEqual(got[name], got["untouched"], name)
        self.assertEqual(got["given"], got["born"])
        self.assertNotEqual(got["born"], got["untouched"])

    def test_what_asks_is_told_where_no_rule_holds_the_file(self):
        """Nothing is noticed. It is told of a/1, and of b/1 no more once a rule holds it."""
        h = history("/a/ @a\n/b/ @b", {}, "q", "q", "a/1", "a/2", "b/1", "b/1", tree=("a/9",))
        year = material.Year(h)
        channel = Channel(year)
        channel.speaks = [False] * 6
        self.assertEqual("".join("01"[x] for x in play.line(blind(h), channel, year.last).right),
                         "110000")
        got = play.line(blind(h), channel, year.last, asks=True)
        self.assertEqual("".join("01"[x] for x in got.right), "110101")
        self.assertEqual(got.did, {"asked": 4, "climbs": 2})
        self.assertEqual(plain.Year(h).play("asks", heard=[False] * 6), "110101")

    def test_what_shortest_remembers(self):
        """A notice takes the place of older news of its file, and what is older than the
        window is gone."""
        h = history("* @a", {3: "* @b"}, "x", "x", "CODEOWNERS", "x", "x", "x", tree=("y",))
        self.assertEqual(self.right(h, "shortest"), "011011")
        with mock.patch.object(play, "Entry", side_effect=play.Entry) as made:
            run = play.rewriting(material.Year(h), [True] * 6)
        self.assertEqual([c.args[1:] for c in made.call_args_list], [
            ("x", ("@a",), 6), ("x", ("@a",), 2), ("CODEOWNERS", ("@a",), 2), ("x", ("@b",), 6),
            ("x", ("@b",), 2), ("x", ("@b",), 2)])
        self.assertEqual((run.rules, run.did), (1, {"written": 2}))
        # x is noticed at the first arrival and y at the last: is x still remembered by then?
        for last, rules in ((499, 2), (500, 1)):
            h = history("/x @a\n/y @b", {}, "x", *["y"] * last, tree=("z",))
            speaks = [k in (0, last) for k in range(last + 1)]
            self.assertEqual(play.rewriting(material.Year(h), speaks).rules, rules, last)
            year = plain.Year(h)
            year.play("shortest", heard=speaks)
            self.assertEqual(len(year.last_list), rules, last)

    def test_what_a_run_keeps(self):
        h = gates.history_of(gates.MADE_UP[0])
        some = play.played(h)
        self.assertEqual(len(some), 36)
        self.assertEqual({tuple(r) for r in some}, {play.RUN})
        by = {r["program"]: r for r in some if r["draw"] == 0}
        self.assertEqual([by["born"][k] for k in ("notices", "rules", "last_right")], [0, 2, 5])
        self.assertEqual([by["untouched"][k] for k in ("notices", "rules", "last_right")], [0, 0, 0])
        self.assertEqual(by["asks"]["did"]["asked"], 1)
        for r in some:
            self.assertEqual(sum(n for k, n in r["did"].items() if k != "asked"), r["notices"])

    def test_a_program_is_not_handed_the_later_lists(self):
        """`line` and `given` over a year whose later lists are left out."""
        h = a_year(4)
        for start, want in ((h, [None]), (material.from_the_birth(h), [h["versions"][1][1]])):
            field = blind(start)
            self.assertEqual(field.year.versions, [material.Year(h).versions[len(want[0] or "") > 0]])


def counted(case: str, n: int = 200, nobody_of: int = 0, **has) -> dict:
    """A list whose first arrivals are nobody's."""
    return {"case": case, "rehearsal": False, "development": False, "born": 1500000000,
            "changes": n, "arrivals": n, "bytes": 1000, "owners": 4,
            "nobody": format(((1 << nobody_of) - 1) << (n - nobody_of), "x"),
            "rules_at_the_birth": 2, "rules_at_the_end": 3, "list_changes": 1, "files": 10,
            "met": False, "organisation_met": False} | has


def a_read(case: str = "o/x", n: int = 200, nobody_of: int = 0, has: dict | None = None,
           **right) -> rows.Read:
    """Each program decides right the last so many arrivals; three numbers for three draws."""
    out = []
    for name in plan.PLAYED:
        said = right.get(name, 0)
        for d, k in enumerate(said if isinstance(said, tuple) else (said,) * 3):
            out.append({"case": case, "draw": d, "program": name, "right": format((1 << k) - 1, "x"),
                        "notices": k % 7, "rules": k % 5, "last_right": min(k, 10),
                        "did": {"line": k % 7} | ({"asked": 9} if name == "asks" else {})})
    return rows.Read(counted(case, n, nobody_of, **(has or {})), out)


class TestTheRows(unittest.TestCase):

    def test_a_lists_value_is_the_median_of_the_draws_differences(self):
        r = a_read(line=(20, 80, 40), folder=(80, 20, 30))
        self.assertEqual(r.value("line", "folder"), F(10, 200))
        self.assertEqual(r.decided("line"), F(40, 200))
        self.assertIsNone(r.value("line", "folder", 0))
        quarters = [r.quarter(q) for q in range(4)]
        self.assertEqual((sum(quarters), quarters[3]), (r.all, (1 << 50) - 1))
        self.assertEqual([a_read(n=7).quarter(q).bit_count() for q in range(4)], [1, 2, 2, 2])

    def test_the_surface_of_each_row(self):
        r = a_read(nobody_of=100, line=150, folder=140, shortest=151, given=190, reference=200)
        got = {name: row.each(r) for name, row in rows.ROWS.items()}
        self.assertEqual(got, {
            "BI-a": F(150, 200), "BI-b": F(10, 200), "BI-c": 0, "BI-d": F(1, 200),
            "BI-e": F(40, 50), "BI-f": 0, "BI-g": F(50, 200), "BI-h": F(49, 200)})
        self.assertEqual(rows.ROWS["BI-c"].each(a_read(nobody_of=100, line=90, folder=80)),
                         F(10, 100))
        self.assertEqual(rows.ROWS["BI-f"].each(a_read(given=30, line=20)), F(10, 50))

    def test_level_counts_against_a_and_room_on_its_line_for_h(self):
        some = [a_read(f"o/{k}", line=k > 0) for k in range(10)]
        r = rows.adjudicated("BI-a", some)
        self.assertEqual((r["holds"], r["thin"], r["value"]["lists"]), (True, True, 9))
        room = [a_read(f"o/{k}", reference=10 if k < 2 else 9) for k in range(6)]
        r = rows.adjudicated("BI-h", room)
        self.assertEqual((r["holds"], r["value"]["lists"], r["value"]["exact"]), (True, 2, "1/3"))
        self.assertFalse(rows.adjudicated("BI-h", room[1:] + [a_read("o/9")])["holds"])

    def test_the_room_is_over_the_free_program_it_is_least_above(self):
        for name in plan.FREE:
            self.assertEqual(a_read(reference=50, **{name: 45}).room(), F(5, 200), name)
        self.assertEqual(a_read(reference=50, born=50, given=50, asks=50).room(), F(50, 200))
        self.assertEqual(a_read(climbs=9, line=9, table=8).best_free(), "climbs")

    def test_each_line_from_both_sides(self):
        for name, better, worse, on in (("BI-b", "line", "folder", 2), ("BI-c", "line", "folder", 2),
                                        ("BI-d", "shortest", "line", 2), ("BI-g", "reference", "line", 10)):
            for more, want in ((0, True), (-1, False), (1, True)):
                r = rows.adjudicated(name, [a_read(**{better: 20 + on + more, worse: 20})])
                self.assertEqual((r["holds"], r["holds_at"]), (want, ">="), (name, more))
        for more in (0, -1, 1):                        # a quarter is a hundred arrivals
            first = rows.adjudicated("BI-e", [a_read(n=400, given=305 + more, line=300)])
            last = rows.adjudicated("BI-f", [a_read(n=400, given=1 + more)])
            self.assertEqual((first["holds"], first["holds_at"]), (more >= 0, ">="), more)
            self.assertEqual((last["holds"], last["holds_at"]), (more <= 0, "<="), more)

    def test_thin_both_ways(self):
        for n, of, held, thin in ((10, 10, True, False), (18, 20, True, True),
                                  (17, 20, False, False), (17, 19, False, True), (19, 20, True, False)):
            r = rows.adjudicated("BI-a", [a_read(f"o/{k}", line=k < n) for k in range(of)])
            self.assertEqual((r["holds"], r["thin"]), (held, thin), (n, of))

    def test_the_rows_read_the_lists_with_four_owners(self):
        some = [a_read("o/a", line=1), a_read("o/b", has={"owners": 3})]
        self.assertEqual(rows.verdicts(some)["BI-a"]["value"]["of"], 1)
        self.assertEqual(rows.tallies(some)["BI-a"]["of"], 2)
        lists = [r.of for r in some] + [counted("o/c", n=199), counted("o/d", bytes=999)]
        got = rows.reads(lists, [x for r in some for x in r.runs.values()])
        self.assertEqual([r.case for r in got], ["o/a", "o/b"])

    def test_the_verdicts_as_the_prose_test_reads_them(self):
        got = rows.verdicts([a_read(f"o/{k}", line=9, folder=1, shortest=9, given=190, reference=9)
                             for k in range(3)])
        self.assertEqual({n: PT.verdict(r) for n, r in got.items()}, {
            "BI-a": PT.HOLDS, "BI-b": PT.HOLDS, "BI-c": PT.HOLDS, "BI-d": PT.REFUTED,
            "BI-e": PT.HOLDS, "BI-f": PT.REFUTED, "BI-g": PT.REFUTED, "BI-h": PT.REFUTED})
        self.assertEqual({PT.verdict(r) for r in rows.verdicts([]).values()}, {PT.NONE})

    def test_the_readings(self):
        held = [a_read("o/a", nobody_of=100, line=90, folder=80, climbs=95, shortest=70, born=99,
                       given=120, reference=150, asks=91),
                a_read("o/b", nobody_of=20, line=150, folder=160, reference=165, born=10, asks=150,
                       has={"met": True, "organisation_met": True, "born": 1600000000}),
                a_read("o/c", line=5, has={"owners": 3})]
        got = rows.readings(held, held[:1])
        self.assertEqual(set(got), {
            "programs", "other_lists", "other_programs", "line_beside_born", "harm",
            "when_the_room_is_there", "asking_at_an_impasse", "at_the_end", "notices",
            "the_rehearsal"})
        json.dumps(got)
        self.assertEqual((got["programs"]["lists"], got["programs"]["line"]["decided_right"]), (2, .6))
        other = got["other_lists"]
        self.assertEqual([other[k]["BI-a"]["of"] for k in (
            "with_the_small_lists", "read_by_no_closed_plan", "of_an_organisation_no_plan_had_met")],
            [3, 1, 1])
        self.assertEqual({other[k]["BI-b"]["exact"] for k in (
            "read_by_no_closed_plan", "of_an_organisation_no_plan_had_met")}, {"1/20"})
        self.assertEqual({y: t["BI-a"]["of"] for y, t in other["by_the_year_of_the_birth"].items()},
                         {"2017": 1, "2020": 1})
        self.assertEqual(got["other_programs"]["the best free program"], {"climbs": 1, "folder": 1})
        self.assertEqual(got["other_programs"]["BI-g"][
            "the best free program of each list, after the fact"]["exact"], str(F(55 + 5, 400)))
        self.assertEqual({k: v["lists"] for k, v in got["when_the_room_is_there"].items()},
                         {"with_room": 1, "without": 1})
        self.assertEqual(got["when_the_room_is_there"]["with_room"]["by_quarter"], [0, 1.0, .2, 0])
        self.assertEqual((got["line_beside_born"]["above"], got["line_beside_born"]["below"]), (1, 1))
        asked = got["asking_at_an_impasse"]
        self.assertEqual((asked["asked"], asked["asked_in_all_over_the_draws"], asked["above"],
                          asked["level"]), (9, 54, 1, 1))
        self.assertEqual(got["at_the_end"]["people"], {"rules": 3})
        self.assertEqual(got["at_the_end"]["line"]["files_alike"], 1)
        self.assertEqual(got["harm"]["line"]["lists_below"], 0)

    def test_the_harm(self):
        """Nobody owns the first 150, which the empty list has right."""
        r = a_read(nobody_of=150, line=40)
        for d in plan.DRAWS:
            r.right["untouched", d] = r.nobody
        got = rows.harm([r])["line"]
        self.assertEqual((got["lists_below"], got["by"], got["arrivals_turned_wrong"],
                          got["arrivals_put_right"], got["turned_wrong_by_quarter"],
                          got["share_nobody_owns"]), (1, -.55, 450, 120, [150, 150, 150, 0], .75))


class TestTheChecks(unittest.TestCase):

    def seen(self, seed: int, held: bool = False, n: int = 200) -> gates.Seen:
        h = a_year(seed, n)
        return gates.Seen(material.row(h), material.counted(h, not held),
                          [] if held else play.played(h), [], 0 if held else 11)

    def test_without_the_histories_the_checks_say_so_and_fail(self):
        g, _ = gates.gate_material({"passes": True}, [], [])
        self.assertFalse(g["passes"])
        self.assertIn("the histories are not in", g["problems"][0])
        self.assertFalse(gates.gate_rehearsal([], [])["passes"])
        self.assertFalse(gates.gate_programs([], [])["passes"])

    def test_the_material(self):
        held, spent = [self.seen(k, True) for k in range(3)], [self.seen(9)]
        digests = {"held_out": [3, material.sha(sorted(s.row for s in held))],
                   "rehearsed": [1, material.sha([spent[0].row])]}
        counts = material.counts([s.counted for s in held])
        with mock.patch.multiple(plan, DIGESTS=digests, COUNTS=counts):
            self.assertTrue(gates.gate_material({"passes": True}, held, spent)[0]["passes"])
            self.assertFalse(gates.gate_material({"passes": False}, held, spent)[0]["passes"])
            self.assertFalse(gates.gate_material({"passes": True}, held[1:], spent)[0]["passes"])
            self.assertFalse(gates.gate_material({"passes": True}, held, held)[0]["passes"])
            with mock.patch.multiple(plan, COUNTS={"lists": {"read": 9}}):
                self.assertFalse(gates.gate_material({"passes": True}, held, spent)[0]["passes"])

    def test_the_programs_part(self):
        s = self.seen(5, n=60)
        with mock.patch.dict(plan.DIGESTS, rehearsed=[1, ""]):
            self.assertTrue(gates.gate_programs([s], [])["passes"])
            self.assertFalse(gates.gate_programs([s], ["x"])["passes"])
            self.assertFalse(gates.gate_programs([s._replace(parts=["line"])], [])["passes"])
        self.assertFalse(gates.gate_programs([s], [])["passes"])
        h = a_year(5)
        by = {r["program"]: r for r in s.runs if r["draw"] == 0}
        for name in plan.TWICE:
            for key, other in (("right", format(int(by[name]["right"], 16) ^ 1, "x")),
                               ("rules", by[name]["rules"] + 1)):
                self.assertEqual(gates.apart(h, [by[name] | {key: other}], 60, plan.TWICE), [name])
        turned = by["told"] | {"right": format(int(by["told"]["right"], 16) ^ 1, "x")}
        self.assertEqual(gates.closed_apart(h, [turned], 60), ["told"])
        self.assertEqual(gates.apart(h, [turned], 60, plan.TWICE), [])

    def test_what_is_done_with_a_rehearsed_one(self):
        whole = a_year(6, 230)
        h = whole | {"versions": [[0, None], [20, whole["versions"][1][1]],
                                  *(v for v in whole["versions"][2:] if v[0] > 20)]}
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "x.json.gz"
            write(path, h)
            seen = gates.do((gates.DEVELOPMENT, path))
            self.assertEqual((seen.counted["development"], seen.counted["arrivals"], len(seen.runs),
                              seen.parts, seen.twice), (True, 210, 36, [], 11))
            write(path, h | {"versions": [[0, "* @a"]]})
            self.assertIsNone(gates.do((gates.SPENT, path)))
            write(path, h | {"versions": [[0, None], [40, "* @a"]]})
            self.assertEqual(gates.do((gates.SPENT, path)).runs, [])

    def rehearsal(self) -> tuple[list[gates.Seen], list[gates.Seen]]:
        spent, held = [], []
        for k in range(6):
            r = a_read(f"o/{k}", nobody_of=30 * k, line=20 * k, folder=3, reference=20 * k + 9,
                       given=60, has={"rehearsal": True, "bytes": 1})
            spent.append(gates.Seen([], r.of, list(r.runs.values()), [], 0))
            held.append(gates.Seen([], counted(f"h/{k}", nobody_of=20 * k), [], [], 0))
        return spent, held

    def test_the_rehearsal_comes_back_or_the_plan_stops(self):
        spent, held = self.rehearsal()
        reads = rows.reads([s.counted for s in spent], [r for s in spent for r in s.runs])
        sums = rows.arithmetic(reads, [s.counted for s in held])
        want = {"REHEARSAL": rows.rehearsed(reads), "RUNS": 216, "RUNS_SHA": gates.runs_digest(spent),
                "ARITHMETIC": sums}
        self.assertEqual((sums["BI-a"][0], sums["BI-g"][:4]),
                         ("5 of 6", ("+0.0450", "0.00", "0.00", "0.00")))
        self.assertEqual(sums["BI-h"][:4], ("0 of 6", "0.00", "0.00", "0.00"))
        self.assertGreater(float(sums["BI-a"][1]), .1)
        with mock.patch.multiple(plan, **want):
            self.assertTrue(gates.gate_rehearsal(spent, held)["passes"])
            for name, of in (("REHEARSAL", "read"), ("ARITHMETIC", "BI-a")):
                with mock.patch.dict(getattr(plan, name), {of: None}):
                    self.assertFalse(gates.gate_rehearsal(spent, held)["passes"])
            moved = spent[0].runs[-1]
            moved["right"] = format(int(moved["right"], 16) ^ 1, "x")
            self.assertFalse(gates.gate_rehearsal(spent, held)["passes"])

    def test_the_arithmetic_draws_as_a_plain_loop_does(self):
        spent, held = self.rehearsal()
        reads = rows.reads([s.counted for s in spent], [r for s in spent for r in s.runs])
        value = {r.case: r.value("line", "folder") for r in reads}
        rng = random.Random("PLAN_REAL_BIRTHS/arithmetic/BI-b/twice")
        got = []
        for _ in range(2000):
            pool = [rng.choice(sorted(value)) for _ in value]
            s = sorted(value[rng.choice(pool)] for _ in held)
            got.append((s[2] + s[3]) / 2)
        got.sort()
        said = rows.arithmetic(reads, [s.counted for s in held])["BI-b"]
        self.assertEqual((said[2], *said[4:]), (f"{sum(x >= F(1, 100) for x in got) / 2000:.2f}",
                                                f"{float(got[100]):+.3f}", f"{float(got[1899]):+.3f}"))


class TestTheStage(unittest.TestCase):

    def test_a_round_trip(self):
        h = a_year(3)
        c, runs = material.counted(h), play.played(h)
        raw = score.packed([c], runs, what="x")
        self.assertEqual(raw, score.packed([c], runs, what="x"))
        self.assertEqual(score.unpacked(raw), ([c], runs))
        said = json.dumps(score.unpacked(raw))
        for word in ("c.md", "@r", "/a/"):
            self.assertNotIn(word, said)

    def test_the_stage_whole_and_the_rows_again_from_its_record(self):
        """Histories made up; every process real."""
        ok = {"passes": True, "what": "", "problems": [], "suite": {}, "found": 1, "unsigned": 0,
              "runs_played_twice": 0, "births_played_twice": 0, "made_up_lists": 0}
        long = "\n".join(f"# {k:060d}" for k in range(20))
        with tempfile.TemporaryDirectory() as d:
            at = Path(d)
            some = [a_year(k, 210 if k else 150) for k in range(3)]
            for h in some:
                h["versions"][-1][1] += "\n" + long
                write(at / f"{h['repo'].replace('/', '__')}.json.gz", h)
            held = [gates.do((gates.HELD, f)) for f in sorted(at.glob("*.json.gz"))]
            then = a_year(9, 200)
            spent = [gates.Seen(material.row(then), material.counted(then, True), play.played(then),
                                [], 11)]
            out = at / "results"
            paths = {"POPULATION_PATH": out / "population.json", "RUNS_PATH": out / "runs.json.gz",
                     "SCORE_PATH": out / "score.json"}
            with mock.patch.multiple(plan, OUT=out, HISTORIES=at, **paths), \
                    mock.patch.object(plan, "refuse_unsigned", return_value=ok), \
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
                         (["made/up1", "made/up2"], ["made/up9"]))
        self.assertEqual(json.loads(json.dumps(rows.verdicts(now))),
                         {n: r for n, r in got["rows"].items() if n != "BI-i"})
        self.assertEqual(set(got["rows"]), {f"BI-{x}" for x in "abcdefghi"})
        self.assertEqual(PT.verdict(got["rows"]["BI-i"]), PT.REPORTED)
        self.assertEqual((got["played_twice"]["agree"], got["played_twice"]["lists"],
                          got["played_twice"]["part"]), (2, 2, {}))
        self.assertEqual((len(population["held_out"]), len(population["rehearsed"])), (3, 1))
        self.assertEqual({len(r) for r in population["held_out"]}, {len(population["columns"])})
        self.assertIn("_env", got)

    def test_the_second_reading_names_where_the_two_part(self):
        lists = [(Path("x"), counted("o/x"), [{"draw": 0}, {"draw": 1}]),
                 (Path("y"), counted("o/y"), [{"draw": 0}])]
        with mock.patch.object(score, "spread", side_effect=lambda work, some: [
                ["line"] if len(runs) == 1 and str(path) == "x" else [] for path, runs, _ in some]):
            got = score.twice(lists)
        self.assertEqual((got["lists"], got["agree"], got["part"]), (2, 1, {"o/x": ["line"]}))

    @unittest.skipUnless((REPO / plan.RUNS_PATH).exists(), "the stage has not run")
    def test_the_committed_rows_again_from_the_committed_runs(self):
        now, rehearsal = score.committed(REPO / plan.RUNS_PATH)
        got = json.loads((REPO / plan.SCORE_PATH).read_text())["rows"]
        self.assertEqual(json.loads(json.dumps(rows.verdicts(now))),
                         {n: r for n, r in got.items() if n != "BI-i"})
        self.assertEqual(rows.rehearsed(rehearsal)["table"], plan.REHEARSAL["table"])


if __name__ == "__main__":
    unittest.main()
