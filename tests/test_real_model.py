"""
PLAN_REAL_MODEL.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §10, §7's digests, §1's counts and §0's tables, by value and as the
    plan prints them, so that moving one after a figure exists is visible in a diff.
  * The gate: it counts every signature line, a line left blank in any way is unsigned, and
    the four commands exit on an unsigned plan before they read, build or spend anything.
  * That nothing of a list is read past its first quarter before the session, and that a
    run is played over a year whose later lists are not there.
  * §13's texts, the masks, and each limit of a message.
  * An answer read as a list's line is, and what makes one unreadable.
  * The loop: what the check counts, at both of its edges; the second ask, the spare one,
    a call that failed, and the last notice anybody is asked about; the two versions alike
    on random histories.
  * A run whole, cut and taken up again, and replayed; what the record holds of an answer;
    an outage, five failures, the ceiling, the smoke check, the order in which a paid
    command refuses, and the client over an SDK that calls nobody.
  * The rows at their edges and the thin label both ways; and the scoring from kept answers
    to rows, with an answer changed after the fact stopping it.

**No test here opens a history of the drafter's, which are not in the repository; none
reads a figure of a row, and none says whether the plan is signed.**
"""

from __future__ import annotations

import contextlib
import dataclasses
import io
import json
import random
import re
import tempfile
import threading
import unittest
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock

from authorship import run as erun
from authorship.protocol import ProposalFailed
from corrections import ask as cr_ask
from model_drift import plan as MD
from real_drift import material as RM
from real_drift import plan as RD
from real_drift.play import Field, Rule
from real_model import (gates, loop, material, plain, plan, readings, rows, run, sample, score,
                        texts)
from reasoned_loop import protocol as rl_protocol
from tests import test_prose_tables as PT
from tests.test_real_drift import a_list, history, write

REPO = Path(__file__).resolve().parent.parent
TEXT = (REPO / plan.PLAN).read_text()
FLAT = re.sub(r"\s+", " ", TEXT)
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
SIGNED = {"passes": True, "found": 1, "unsigned": 0}
FILES = [f"{x}/{y}/{z}" for x in "ab" for y in "ab" for z in ("c.md", "d.go", "e.go")] + [
    "a/r.md", "b/r.md", "top.md"]


def a_year(seed: int, n: int = 240, moves: int = 6, case: str | None = None) -> dict:
    """`n` changes of one file each, and a list that somebody rewrites now and then."""
    rng = random.Random(seed)
    when = sorted(rng.sample(range(1, n), moves))
    return history("* @r\n" + a_list(rng), {k: "* @r\n" + a_list(rng) for k in when},
                   *(rng.choice(FILES) for _ in range(n)), case=case or f"made/up{seed}",
                   tree=("CODEOWNERS", *FILES))


def said(*patterns: str) -> str:
    return json.dumps({"patterns": list(patterns), "why": "x"})


class InAFolder(unittest.TestCase):

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = out = Path(tmp.name)
        for name, to in (("OUT", ""), ("KEPT", "kept"), ("ANSWERS", "kept/answers"),
                         ("POPULATION_PATH", "population.json"), ("SMOKE_PATH", "smoke.json"),
                         ("SESSION_PATH", "session.json"), ("RUNS_PATH", "runs.json.gz"),
                         ("SCORE_PATH", "score.json")):
            self.patch(mock.patch.object(plan, name, out / to))
        self.patch(mock.patch.object(plan, "SESSIONS", {
            "smoke": plan.SMOKE_PATH, "session": plan.SESSION_PATH}))
        for folder in plan.HISTORIES:
            (plan.KEPT / folder).mkdir(parents=True)

    def patch(self, patcher):
        self.addCleanup(patcher.stop)
        return patcher.start()

    def keep(self, h: dict, folder: str = "held") -> Path:
        path = plan.KEPT / folder / material.file_of(h["repo"])
        write(path, h)
        return path

    def quiet(self, f, *args, **kwargs):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            got = f(*args, **kwargs)
        return got, out.getvalue()


# ---------------------------------------------------------------------------
# The constants and the gate
# ---------------------------------------------------------------------------

class TestTheConstants(unittest.TestCase):

    def test_section_10s_by_value(self):
        self.assertEqual(plan.LINES, {"OM-a": F(1, 2), "OM-b": F(1, 100), "OM-c": F(1, 2),
                                      "OM-d": F(9, 10), "OM-e": F(1, 10), "OM-f": F(1, 2)})
        self.assertEqual((plan.ROOM, plan.FIVE, plan.QUARTER, plan.FLAG, plan.DRAW),
                         (F(1, 20), 5, 4, F(1, 20), 0))
        self.assertEqual((plan.ALL, plan.SINCE, plan.WINDOW, plan.NOTICES, plan.ASKS, plan.PATTERNS),
                         (60, 2, 500, 150, 2, 50))
        self.assertEqual((plan.SHOWN_OWNERS, plan.SHOWN_NAMES, plan.SHOWN_LINES,
                          plan.SHOWN_NOTICES, plan.SHOWN_CHANGES), (5, 40, 30, 40, 10))
        self.assertEqual((plan.AT_A_TIME, plan.MAX_TOKENS, plan.STOP_AT), (8, 32000, 10))
        self.assertEqual((plan.SMOKE_CASES, plan.SMOKE_NOTICES, plan.SMOKE_READABLE),
                         (("airbytehq/airbyte", "apache/airflow"), 12, 20))
        self.assertEqual((plan.MODEL, plan.PROVIDER, plan.PROVIDER_NAME, plan.COVERAGE),
                         ("deepseek/deepseek-v4-flash",
                          {"order": ["deepinfra/fp8"], "allow_fallbacks": False}, "DeepInfra", .5))
        self.assertEqual((plan.TIMES, plan.SEEDS, plan.SPENT, plan.HELD_OUT), (1500, (0, 1, 2), 37, 25))

    def test_what_closed_plans_define_is_theirs(self):
        self.assertIs(plan.DRAWS, RD.DRAWS)
        self.assertEqual((plan.WINDOW, plan.PROVIDER), (RD.WINDOW, MD.PROVIDER))
        self.assertEqual(plan.settings(), MD.settings())
        self.assertEqual(plan.FREE, ("table", "folder", "told", "checked", "climbs", "line"))
        self.assertEqual((plan.UNTOUCHED, plan.CLIMBS, plan.REFERENCE),
                         ("untouched", "climbs", "reference"))

    def test_the_plan_prints_them(self):
        for name, line in (("OM-a", "≥ 1/2"), ("OM-b", "≥ 0.01"), ("OM-c", "≥ 1/2"),
                           ("OM-d", "≥ 9/10"), ("OM-e", "≥ 0.10"), ("OM-f", "≥ 1/2")):
            row = next(x for x in TEXT.splitlines() if x.startswith(f"| **{name}** |"))
            self.assertIn(f"| **{line}** |", row)
            self.assertEqual(plan.LINES[name], F(line[2:]))
        for what, (n, sha) in plan.DIGESTS.items():
            self.assertRegex(TEXT, rf"the {n} {what}[^|]*\| `{sha}` \|")
        for words in ("turned > 60 * righted or since > 2 * righted", "the first 150 of the run",
                      "`ALL = 60`, `SINCE = 2` and `WINDOW = 500`", "`NOTICES = 150`", "`ASKS = 2`",
                      "`PATTERNS = 50`", "`AT_A_TIME = 8`", "`MAX_TOKENS = 32000`",
                      "`STOP_AT = 10` dollars", "5 owners a folder, 40 names a folder, 30 lines a "
                      "section, those that decide the most files, and the 40 latest notices"):
            self.assertIn(words, FLAT, words)

    def test_the_arithmetic_as_the_plan_prints_it(self):
        names = {"always right": (1, ""), "right 3 in 4, else its own folder": (.75, "own"),
                 "right 3 in 4, else a near miss": (.75, "near"),
                 "right 1 in 2, else its own folder": (.5, "own"),
                 "right 1 in 2, else a near miss": (.5, "near"),
                 "right 1 in 4, else its own folder": (.25, "own"),
                 "never right, a near miss": (0, "near")}
        cells = {x.split(" | ")[0].strip("| "): tuple(
            y.strip(" |").replace("−", "-") for y in x.split(" | ")[1:]) for x in TEXT.splitlines()
            if x.startswith("| ")}
        self.assertEqual({names[k]: cells[k] for k in names}, plan.ARITHMETIC)
        a, b, c, d = cells["*`line`*"]
        self.assertEqual(((a, c, d), b), (plan.ARITHMETIC_LINE, "—"))
        n, p = plan.ARITHMETIC_ROOM
        self.assertIn(f"was {n.split()[0]} of these {n.split()[-1]}, and holds {p} of the time", FLAT)

    def test_the_counts_as_the_plan_prints_them(self):
        n = plan.COUNTS["lists"]
        self.assertEqual(n["histories"], n["short"] + n["no line at the start"] + n["startable"])
        cells = {x.split(" | ")[0].strip("| "): [y.strip(" |") for y in x.split(" | ")[1:]]
                 for x in TEXT.splitlines() if x.startswith("| ")}
        self.assertEqual(cells["whose history was fetched"], [str(n["histories"])])
        self.assertEqual(cells["with 200 arrivals, and a line in the list at the start"],
                         [str(n["startable"])])
        self.assertEqual(cells["**flagged in draw 0**"], [f"**{n['flagged']}**"])
        for name, key in (("arrivals", "arrivals"), ("lines at the start", "lines"),
                          ("files at the start", "files")):
            for group, cell in zip(("flagged", "startable"), cells[name]):
                self.assertEqual([float(x.replace(",", "")) for x in cell.split(" · ")],
                                 [round(x) for x in plan.COUNTS[group][key]], (name, group))
        said_ = plan.COUNTS["said"]
        self.assertIn("8, 19 and 32 in quartiles", FLAT)
        self.assertIn("0.068, 0.108 and 0.217 of its arrivals", FLAT)
        self.assertIn(f"The rows read {said_['arrivals after it']:,} arrivals", FLAT)
        self.assertIn("It takes 33, 31 and 31 lists in the three, and 27 in all of them", FLAT)
        self.assertIn("starts with 2,495 lines", FLAT)
        self.assertIn("The next longest has 731 lines", FLAT)
        self.assertIn("They have 220 to 392 arrivals, and 55 to 98 of them in the first quarter", FLAT)
        section = TEXT.split("**The 33**, by name:\n")[1].split("\n\n")[0]
        self.assertEqual(len(re.findall(r"[\w.-]+/[\w.-]+\b", section)), n["flagged"])


class TestTheGate(InAFolder):

    def signed(self, *lines: str) -> dict:
        path = self.out / "PLAN_X.md"
        path.write_text("# a plan\n\n" + "\n".join(lines) + "\n")
        return plan.gate_signature(path)

    def test_it_reads_this_plan_and_counts_every_line(self):
        self.assertEqual(plan.PLAN, Path("PLAN_REAL_MODEL.md"))
        self.assertEqual((plan.gate_signature()["found"], plan.MIN_SIGNATURES), (2, 2))
        name = "**Signed by Sergi: Sergi Parpal (date: 2026-12-31)**"
        self.assertTrue(self.signed(name, name)["passes"])
        self.assertFalse(self.signed(name)["passes"])          # §8's amendment needs its own
        self.assertFalse(self.signed()["passes"])
        self.assertFalse(plan.gate_signature(self.out / "none.md")["passes"])
        for blank in ("**Signed by Sergi: ______ (date: ______)**", "**Signed by Sergi:  (date: )**",
                      "**Signed by Sergi: (date: 2026-12-31)**", "**Signed by Sergi: Sergi**",
                      "**Signed by Sergi: Sergi (date: ____)**"):
            self.assertFalse(self.signed(blank)["passes"], blank)
            got = self.signed(name, blank)
            self.assertEqual((got["passes"], got["found"], got["unsigned"]), (False, 2, 1), blank)

    def test_every_writer_refuses_before_it_reads_builds_or_spends(self):
        touched = [self.patch(mock.patch.object(*x)) for x in (
            (gates, "run_all"), (material, "histories"), (run, "key_check"), (run, "Asker"))]
        self.patch(mock.patch.object(plan, "gate_signature", return_value=UNSIGNED))
        for main, argv in ((sample.main, []), (run.main, ["--smoke"]), (run.main, ["--session"]),
                           (score.main, [])):
            with self.assertRaisesRegex(SystemExit, "REFUSED.*is unsigned"):
                main(argv)
        for f in touched:
            f.assert_not_called()
        self.assertFalse(list(self.out.glob("*.json*")))

    def test_no_module_knows_the_hidden_policy(self):
        for f in (REPO / "real_model").glob("*.py"):
            self.assertNotIn("hidden_policy", f.read_text(), f.name)


# ---------------------------------------------------------------------------
# The lists
# ---------------------------------------------------------------------------

class TestTheLists(InAFolder):

    def test_nothing_past_the_first_quarter_is_read(self):
        h = a_year(1)
        after = [k for k, _ in h["versions"] if k > 60]
        self.assertTrue(after)
        other = json.loads(json.dumps(h))
        for v in other["versions"]:
            if v[0] in after:
                v[1] = "* @somebody-else\n"
        a, b = (material.looked(self.keep(x)) for x in (h, other))
        self.assertEqual(a[1:], b[1:])
        self.assertNotEqual(a.row, b.row)                  # a digest sees all of it
        self.assertGreater(sum(a.notices), 0)

    def test_it_plays_the_quarter_and_stops(self):
        h, seen = a_year(2), []
        real = material.Channel.notice
        with mock.patch.object(material.Channel, "notice", autospec=True,
                               side_effect=lambda c, j, gave: seen.append(j) or real(c, j, gave)):
            got = material.looked(self.keep(h))
        self.assertEqual((got.arrivals, max(seen), len(seen)), (240, 59, 180))

    def test_the_first_quarter_is_what_climbs_hears_in_a_whole_run(self):
        for seed in range(6):
            h = a_year(seed)
            year = RM.Year(h)
            for draw in plan.DRAWS:
                channel, heard = material.Channel(year, draw), 0
                arm = loop.Taken(Field(year), 240, None)
                for j, path in enumerate(channel.files[:60]):
                    arm.forget(j)
                    k = arm.field.bit[path]
                    owner = channel.notice(j, arm.owner[k])
                    heard += owner is not None
                    arm.silence(j, k) if owner is None else arm.hear(j, k, owner)
                self.assertEqual(material.looked(self.keep(h)).notices[draw], heard)

    def looked(self, n: int, *notices: int, lines: int = 3) -> material.Looked:
        return material.Looked(["made/up"], n, n, lines, 9, notices)

    def test_the_flag_at_its_edge(self):
        self.assertTrue(self.looked(800, 5, 4, 0).flagged())         # 5 of a half of 200
        self.assertFalse(self.looked(800, 4, 5, 0).flagged())
        self.assertTrue(self.looked(800, 4, 5, 0).flagged(1))
        self.assertEqual(self.looked(803, 5, 0, 0).wrong(), F(1, 20))    # 200 of the 803
        self.assertFalse(self.looked(199, 9, 9, 9).flagged())
        self.assertFalse(self.looked(800, 9, 9, 9, lines=0).flagged())

    def test_where_they_are_and_in_what_order(self):
        for x, folder in (("made/B", "held"), ("made/a", "held3"), ("made/c", "held")):
            self.keep(a_year(3, case=x), folder)
        self.assertEqual(len(material.histories()), 3)
        self.assertEqual(material.path_of("made/a").parent.name, "held3")
        some = [material.looked(p) for p in material.histories()]
        self.assertEqual([x.case for x in sorted(some, key=lambda x: material.by_name(x.case))],
                         ["made/a", "made/B", "made/c"])
        self.assertEqual(material.digests(some)["histories"][0], 3)

    def test_the_channel_lets_out_a_wrong_decision_it_caught_and_no_other(self):
        year = RM.Year(a_year(4))
        channel = material.Channel(year)
        for j, a in enumerate(year.arrivals):
            self.assertIsNone(channel.notice(j, a.owner))
            self.assertEqual(channel.notice(j, ("@nobody-else",)),
                             a.owner if channel.speaks[j] else None)
        self.assertEqual(channel.speaks, RM.heard(year.case, 0, 240))

    def test_a_run_is_played_over_a_year_without_its_later_lists(self):
        h = a_year(5)
        blind, whole = material.blind(h), Field(RM.Year(h))
        self.assertEqual(len(blind.year.versions), 1)
        self.assertEqual((blind.paths, blind.known), (whole.paths, whole.known))
        self.assertEqual([a.path for a in blind.year.arrivals], [a.path for a in whole.year.arrivals])

    def test_the_rehearsals_lists_come_from_the_closed_record(self):
        some = material.spent()
        self.assertEqual((len(some), sum(x.held for x in some)), (plan.SPENT, plan.HELD_OUT))
        self.assertEqual(tuple(x.case for x in some if x.held)[:2], plan.SMOKE_CASES)
        self.assertTrue(all(set(x.right) == set(RD.ARMS) for x in some))

    def test_what_the_list_in_force_says(self):
        h = history("* @r\n/a/ @a\n", {2: "* @r\n/a/ @b\n/b/\n"}, "a/r.md", "top.md", "a/r.md",
                    "b/r.md", tree=tuple(FILES))
        year = RM.Year(h)
        force = material.Force(year, material.blind(h))
        self.assertEqual([force.pattern(j) for j in range(4)], ["/a/", "*", "/a/", "/b/"])
        self.assertEqual(force.nobody(), "1")
        field = Field(year)
        self.assertEqual(force.region(2), field.beneath("a"))


# ---------------------------------------------------------------------------
# The texts
# ---------------------------------------------------------------------------

class TestTheTexts(unittest.TestCase):

    def test_they_are_section_13s_and_the_example_is_what_the_package_writes(self):
        self.assertEqual(gates.of_the_plan(REPO / plan.PLAN),
                         [texts.SYSTEM, gates.example(), texts.UNREAD, texts.REFUSED])
        self.assertIn(f"The text is {len(texts.SYSTEM):,} characters", FLAT)

    def test_the_masks(self):
        m = texts.Masks()
        self.assertEqual(m.all(("@a/web", "@ana", "@b/web", "x@y.z", "@ana", "@c/web")),
                         ("team:web", "person-1", "team:web-2", "person-2", "person-1", "team:web-3"))
        self.assertEqual(m.one("@d/web-2"), "team:web-2-2")    # what somebody else was called
        self.assertEqual(texts.owner(m.all(("@a/web", "@ana"))), "team:web + person-1")
        self.assertEqual(texts.owner(()), "nobody")

    def test_the_counts_and_the_names_have_a_limit(self):
        many = {(f"o{i}",): 9 - i for i in range(7)}
        self.assertEqual(texts.tally(many), "9 o0, 8 o1, 7 o2, 6 o3, 5 o4, 7 of others")
        self.assertEqual(texts.tally({("b",): 1, ("a",): 1}), "1 a, 1 b")
        names = [str(i) for i in range(42)]
        self.assertTrue(texts.listed(names).endswith("39, and 2 more"))
        self.assertEqual(texts.listed(names[:40]), ", ".join(names[:40]))

    def test_a_pattern_is_read_as_a_line_of_a_list_is(self):
        for given, want in (("/a/b/", "/a/b/"), (" *.md ", "*.md"), ("/a/My File.md", "/a/My File.md"),
                            (r"/a/My\ File.md", "/a/My File.md"), ("*", "*"), ("!/a/", None),
                            ("/a[b]/", None), ("# a", None), ("", None), (3, None), (None, None),
                            (["/a/"], None)):
            self.assertEqual(texts.pattern(given), want, given)

    def test_an_answer_and_what_makes_one_unreadable(self):
        self.assertEqual(texts.read(said("/a/", "/b/", "/a/")), ["/a/", "/b/"])
        self.assertEqual(texts.read("so:\n```json\n" + said("/a/", "!/b/") + "\n```"), ["/a/"])
        for bad in (None, "", "/a/", "{}", "[]", '{"patterns": "/a/"}', '{"patterns": []}',
                    said("!/a/"), said(*(f"/{i}/" for i in range(51))), '{"patterns": ["/a/"',
                    "{" * 5000 + "}" * 5000):
            self.assertIsNone(texts.read(bad), str(bad)[:40])
        self.assertEqual(len(texts.read(said(*(f"/{i}/" for i in range(50))))), 50)

    def message(self, first: str, *heard: tuple[str, str], tree: tuple[str, ...] = tuple(FILES),
                ask: str = "a/a/c.md", to: str = "@new", between: int = 0) -> str:
        """What is asked about `ask`, once the notices of `heard` have been."""
        h = history(first, {}, *(p for p, _ in heard), *["top.md"] * between, ask, tree=tree)
        arm = loop.Taken(Field(RM.Year(h)), 99, None)
        for j, (path, who) in enumerate(heard):
            arm.hear(j, arm.field.bit[path], (who,))
        j, k = len(heard) + between, arm.field.bit[ask]
        for x in range(len(heard), j):
            arm.silence(x, arm.field.bit["top.md"])
        seen = []

        def who(arm_, step):
            seen.append(texts.message(arm_, step.n))
            return iter(())
        arm.who, arm.takes = who, 0
        arm.hear(j, k, (to,))
        return seen[0]

    def test_the_head_where_no_line_decides(self):
        got = self.message("/b/ @b\n")
        self.assertIn("THE LIST GIVES IT TO: nobody, since no line matches it\n\nTHE FOLDERS", got)
        self.assertNotIn("THAT LINE", got)

    def test_the_sections_the_example_has_not(self):
        got = self.message("* @r\n/b/ @new\n/b/a/ @new @x\n/b/b/ @r\n")
        self.assertIn("WHAT ELSE person-1 IS GIVEN\n  /b/  person-1  [1 files]", got)
        self.assertIn("SHARE A NAME WITH THEM\n  /b/a/  person-1 + person-3  [3 files]", got)
        self.assertIn("WHAT ELSE person-2 IS GIVEN\n  /b/b/  person-2  [3 files]", got)
        self.assertNotIn("THE REVIEWER'S LATEST", got)
        self.assertNotIn("@", got)

    def test_since_the_first_notice_for_them(self):
        got = self.message("* @r\n", ("a/a/d.go", "@new"), ("top.md", "@z"), between=3)
        self.assertIn("  /  15 files", got)
        self.assertIn("ok ok ok named. Since the first notice for them, 5 changes ago: 2 notices, "
                      "3 with no complaint", got)
        self.assertIn("other files named by the reviewer lately: 1 person-1", got)

    def test_a_section_shows_thirty_lines_and_forty_notices(self):
        tree = tuple(f"b/{i:02}/{x}" for i in range(45) for x in ("f", "g")[:1 + (i < 30)]) + (
            "a/a/c.md",)
        got = self.message("* @r\n/b/ @new\n" + "".join(f"/b/{i:02}/ @new\n" for i in range(45)),
                           tree=tree)
        section = got.split("WHAT ELSE person-1 IS GIVEN\n")[1].split("\n\n")[0].splitlines()
        self.assertEqual((len(section), section[-1]), (31, "  and 15 more"))
        self.assertTrue(all("[2 files]" in x for x in section[:30]))
        self.assertEqual(section[0].split()[0], "/b/00/")             # the list's own order
        got = self.message("* @r\n", *((f"b/{i:02}/f", "@z") for i in range(45)), tree=tree)
        self.assertEqual(got.count(" changes ago) /b/"), 40)
        self.assertIn("(1 changes ago) /b/44/f", got)
        self.assertNotIn("/b/04/f belongs", got)


# ---------------------------------------------------------------------------
# The loop
# ---------------------------------------------------------------------------

def an_arm(first: str, *files: str, tree: tuple[str, ...] = tuple(FILES)) -> loop.Taken:
    return loop.Taken(Field(RM.Year(history(first, {}, *files, tree=tree))), 0, None)


def a_notice(arm: loop.Taken, j: int, path: str, owner: str) -> loop.Notice:
    k, above = arm.field.bit[path], 0
    for at, r in enumerate(arm.rules):
        if r.holds >> k & 1:
            break
        above |= r.holds
    arm.log.notice(j, k, (owner,))
    arm.past.append((j, k, (owner,), True))
    return loop.Notice(j, k, (owner,), at, above)


class TestTheCheck(unittest.TestCase):

    def weighed(self, silent: int, after: int = 0, file: str = "a/b/c.md") -> loop.Try:
        """One notice put right by `/a/`, against silent decisions there before an earlier
        notice for that owner and after it. That notice's file has its own line since."""
        arm = an_arm("* @r\n/a/b/ @b\n", *["a/a/d.go"] * 200)
        k = arm.field.bit["a/a/d.go"]
        for j in range(silent):
            arm.silence(j, k)
        if after:
            first = a_notice(arm, silent, "a/a/e.go", "@new")
            self.assertEqual(first.at, 1)
            arm.write(first, ["/a/a/e.go"], [1 << first.k], -2)
        for j in range(silent + 1, silent + 1 + after):
            arm.silence(j, k)
        n = a_notice(arm, silent + 1 + after, file, "@new")
        return arm.weigh(n, [arm.field.holds("/a/")])

    def test_sixty_silent_decisions_for_a_notice_and_no_more(self):
        self.assertEqual((self.weighed(60).righted, self.weighed(60).turned), (1, 60))
        self.assertTrue(self.weighed(60).taken)
        self.assertFalse(self.weighed(61).taken)

    def test_two_after_the_owner_was_first_named_there(self):
        got = self.weighed(10, after=2)
        self.assertEqual((got.righted, got.since, got.taken), (1, 2, True))
        got = self.weighed(10, after=3)
        self.assertEqual((got.since, got.taken), (3, False))

    def test_a_notice_whose_file_a_later_line_decides_does_not_start_that_count(self):
        """§6's twelfth trap: the earlier file keeps the line it was given, which stands
        above this one's place, so the answer does not reach it."""
        got = self.weighed(10, after=3, file="a/a/c.md")
        self.assertEqual((got.righted, got.since, got.taken), (1, 0, True))

    def test_silence_from_before_the_window_is_not_counted(self):
        arm = an_arm("* @r\n", *["a/a/d.go"] * 9)
        k = arm.field.bit["a/a/d.go"]
        for j in range(3):
            arm.silence(j, k)
        n = a_notice(arm, 500, "a/a/c.md", "@new")
        self.assertEqual(arm.seen(arm.field.all, ("@new",), 500).marks, ["ok", "ok", "named"])
        self.assertEqual(arm.seen(arm.field.all, ("@new",), 503).marks, ["named"])
        self.assertEqual(n.at, 0)

    def test_what_a_later_line_matches_is_out_of_reach(self):
        arm = an_arm("* @r\n/a/b/ @b\n", "a/a/c.md")
        n = a_notice(arm, 0, "a/a/c.md", "@new")
        got = arm.weigh(n, [arm.field.holds("/a/")])
        self.assertEqual(got.region, arm.field.beneath("a") & ~arm.field.beneath("a/b"))
        arm.write(n, ["/a/"], [arm.field.holds("/a/")], 0)
        self.assertEqual(arm.text, ["/a/b/", "/a/", "*"])
        self.assertEqual([r.owner for r in arm.rules], [("@b",), ("@new",), ("@r",)])
        self.assertEqual(arm.owner[arm.field.bit["a/b/c.md"]], ("@b",))

    def test_the_file_joins_an_answer_that_leaves_it_out(self):
        arm = an_arm("* @r\n", "a/a/c.md")
        n = a_notice(arm, 0, "a/a/c.md", "@new")
        said_, masks = arm.masked(n, ["/b/"])
        self.assertEqual(said_, ["/b/", "/a/a/c.md"])
        self.assertEqual(masks[1], 1 << n.k)
        self.assertEqual(arm.masked(n, ["/a/"])[0], ["/a/"])


def telling(*answers, kept: list | None = None):
    """In the model's place: these answers in turn, and then the last one for ever."""
    left = list(answers)

    def call(j, which, messages):
        if kept is not None:
            kept.append((j, which, [m["content"] for m in messages]))
        return left.pop(0) if len(left) > 1 else left[0]
    return loop.Model(call)


class TestWhoAnswers(unittest.TestCase):

    def play(self, who, first: str = "* @r\n", then: str = "* @r\n/a/ @new\n", silent: int = 0,
             files: tuple[str, ...] = ("a/a/c.md",), **more) -> tuple[loop.Run, material.Channel]:
        """`silent` arrivals of `b/` and then the files, every error named."""
        h = history(first, {1: then}, "CODEOWNERS", *["b/r.md"] * silent, *files,
                    tree=("CODEOWNERS", *FILES))
        channel = material.Channel(RM.Year(h))
        channel.speaks = [True] * len(channel.files)
        return loop.play(material.blind(h), channel, who, takes=0, **more), channel

    def test_an_answer_taken_at_once(self):
        seen = []
        got, channel = self.play(telling(said("/a/"), kept=seen),
                                 files=("a/a/c.md", "a/b/c.md", "b/r.md"))
        (step,) = got.steps
        self.assertEqual((step.calls, step.taken, got.moved), (["read"], True, 0))
        self.assertEqual([len(m) for *_, m in seen], [2])
        self.assertEqual(channel.agreed(got.gave), RM.bits([1, 0, 1, 1]))
        self.assertEqual(got.by, [loop.START, loop.START, 0, loop.START])

    def test_a_refusal_says_what_was_counted_and_a_second_ends_it(self):
        seen = []
        got, _ = self.play(telling(said("*"), kept=seen), silent=61)
        (step,) = got.steps
        self.assertEqual(([t.taken for t in step.tries], got.moved), ([False, False], 1))
        self.assertEqual([len(m) for *_, m in seen], [2, 4])
        self.assertEqual(seen[1][2][2:], [said("*"), texts.REFUSED.format(
            righted=1, turned=62, since=0)])
        self.assertEqual(got.as_dict()["ended"], {"moved": 1})

    def test_the_second_answer_may_be_taken(self):
        got, _ = self.play(telling(said("*"), said("/a/")), silent=61)
        self.assertEqual(([t.taken for t in got.steps[0].tries], got.moved), ([False, True], 0))

    def test_what_cannot_be_read_is_asked_once_more_and_is_not_the_second_try(self):
        seen = []
        got, _ = self.play(telling("", said("*"), said("/a/"), kept=seen), silent=61)
        self.assertEqual(got.steps[0].calls, ["unread", "read", "read"])
        self.assertTrue(got.steps[0].taken)
        self.assertEqual(seen[1][2][2:], [loop.EMPTY, texts.UNREAD])
        for again in (("no", "no"), (said("*"), "no", "no"), ("no", said("*"), "no")):
            got, _ = self.play(telling(*again, said("/a/")), silent=61)
            self.assertEqual((got.steps[0].calls[-1], got.steps[0].taken, got.moved),
                             ("unread", False, 1), again)

    def test_a_call_that_failed_leaves_the_free_move(self):
        got, _ = self.play(telling(None))
        self.assertEqual((got.steps[0].calls, got.steps[0].tries, got.moved), (["failed"], [], 1))

    def test_after_the_last_notice_nobody_is_asked(self):
        files = ("a/a/c.md", "a/a/d.go", "a/b/c.md", "a/b/d.go")
        who = telling(said("/never/"))
        got, _ = self.play(who, files=files, most=2)
        self.assertEqual((len(got.steps), len(got.gave)), (2, 5))
        self.assertGreater(got.moved, 0)
        got, _ = self.play(who, files=files, most=2, stop=True)
        self.assertEqual((len(got.steps), len(got.gave)), (2, 3))

    def test_the_line_that_had_decided(self):
        got, _ = self.play(loop.the_line, "* @r\n/a/ @old\n")
        self.assertEqual((got.steps[0].taken, got.rules), (True, 3))
        self.assertEqual(got.steps[0].whole.bit_count(), 7)
        got, _ = self.play(loop.the_line, "/b/ @b\n", "/b/ @b\n/a/ @new\n")
        self.assertEqual((got.steps[0].tries, got.steps[0].whole, got.moved), ([], 0, 1))

    def test_with_nobody_or_no_answer_it_is_climbs(self):
        from real_drift import play as RP
        for seed in range(12):
            h = a_year(seed)
            year = RM.Year(h)
            channel = material.Channel(year)
            want = RM.bits(RP.play(Field(year), plan.CLIMBS, channel.speaks).right)
            for who in (None, gates.nothing, telling(None)):
                got = loop.play(material.blind(h), channel, who)
                self.assertEqual(channel.agreed(got.gave), want, seed)

    def test_the_two_versions_on_random_histories(self):
        steps = 0
        for seed in range(16):
            h = a_year(seed, moves=9)
            year, long = RM.Year(h), plain.Year(h)
            field, channel = Field(year), material.Channel(year)
            force = material.Force(year, field)
            for name in (plan.LINE, *plan.ARITHMETIC):
                if name == plan.LINE:
                    who, again = loop.the_line, plain.the_line
                else:
                    who = gates.program(force, *name, gates.seeded(year.case, 0, name))
                    again = plain.program(*name, gates.seeded(year.case, 0, name))
                got = loop.play(field, channel, who)
                self.assertEqual(channel.agreed(got.gave), RM.bits(
                    c == "1" for c in long.after(again)), (seed, name))
                steps += len(got.steps)
        self.assertGreater(steps, 1000)


# ---------------------------------------------------------------------------
# The paid module, with nobody behind it
# ---------------------------------------------------------------------------

LIMITED = {"generation_id": None, "provider": None, "finish_reason": None,
           "prompt_tokens": None, "completion_tokens": None, "reasoning_tokens": None,
           "error": plan.RATE_LIMITED}


NO_CREDIT = f"APIStatusError: {plan.NO_CREDIT} - {{'error': 'no credit'}} (retries: call)"


class Paid:
    """In the model's place, whoever the caller. It names the file's folder, or says what
    `says` holds for the place of a call among those it gets."""

    extra = {"keys": [], "reasoning": "because of /a/", "retries": [], "served_by": "DeepInfra"}

    def __init__(self, says=None, fail_at=(), outage_at=None, limited_at=(), why="down", **attempt):
        self.lock, self.n, self.says, self.why = threading.Lock(), 0, says or {}, why
        self.fail_at, self.outage_at, self.limited_at = set(fail_at), outage_at, set(limited_at)
        self.attempt = attempt

    def ask(self, messages):
        with self.lock:
            self.n += 1
            n = self.n
        attempt = {"generation_id": f"gen-{n}", "provider": "DeepInfra", "model": plan.MODEL,
                   "finish_reason": "stop", "prompt_tokens": 1000, "completion_tokens": 200,
                   "reasoning_tokens": 150, "error": None, **self.attempt}
        if n == self.outage_at:
            raise erun.Outage("the network")
        if n in self.fail_at or self.fail_at == {0}:
            raise ProposalFailed(self.why, None, 3, [attempt])
        path = messages[1]["content"].partition("\n")[0].partition(": ")[2]
        named = path[:path.rindex("/") + 1] if path.count("/") > 1 else path
        return rl_protocol.Answer(None, {"said": self.says.get(n, said(named))}, None, "stop",
                                  1, [LIMITED] * (n in self.limited_at) + [attempt], **self.extra)


class TestARun(InAFolder):

    def job(self, seed: int = 0, **more) -> run.Job:
        h = a_year(seed, moves=9)
        return run.Job("session", h["repo"], self.keep(h), plan.NOTICES, **more)

    def test_the_record_holds_no_word_of_the_list_or_of_an_answer(self):
        job = self.job()
        got = run.one_run(job, Paid(says={2: "no", 3: "still no"}, fail_at=(5,)))
        text = json.dumps(got)
        for word in ("/a/", "/b/", "@r", "c.md", "patterns", "because", "why"):
            self.assertNotIn(word, text)
        for word in ("/a/", "patterns", "because", "why"):
            self.assertIn(word, job.answers.read_text())
        self.assertEqual(len(got["calls"]), got["asked"])
        self.assertEqual([c["failed"] for c in got["calls"]].count(True), 1)
        self.assertTrue(all(c["kept_at"] and c["call_attempts"] for c in got["calls"]))
        self.assertEqual(sum(c["said"] is not None for c in got["calls"]), len(got["calls"]) - 1)
        self.assertEqual(got["right"], got["right"].lstrip("0") or "0")

    def test_cut_and_taken_up_again_and_replayed(self):
        h = a_year(1, n=600, moves=20)
        spent = material.Spent(h["repo"], self.keep(h), True, {}, 450, {})
        self.assertEqual(gates.resumed(spent), [])

    def test_an_outage_leaves_the_run_and_keeps_what_was_paid(self):
        job = self.job()
        with self.assertRaises(erun.Outage):
            run.one_run(job, Paid(outage_at=4))
        self.assertEqual(len(run.kept_rows(job.answers)), 3)
        again = Paid()
        got = run.one_run(job, again)
        self.assertEqual((got["resumed"], got["served"], got["asked"]), (True, 3, again.n))

    def test_five_failures_in_a_row_are_an_outage_and_are_not_kept(self):
        job, model = self.job(), Paid(fail_at={0})
        with self.assertRaisesRegex(erun.Outage, "5 calls in a row"):
            run.one_run(job, model)
        self.assertEqual((model.n, run.kept_rows(job.answers)), (5, []))

    def test_a_call_refused_for_lack_of_credit_stops_the_run_and_is_not_kept(self):
        job, model = self.job(), Paid(fail_at=(3,), why=NO_CREDIT)
        with self.assertRaisesRegex(erun.Outage, "lack of credit"):
            run.one_run(job, model)
        self.assertEqual((model.n, len(run.kept_rows(job.answers))), (3, 2))
        again = Paid()
        got = run.one_run(job, again)
        self.assertEqual((got["served"], got["asked"]), (2, again.n))
        self.assertFalse(any(c["failed"] for c in got["calls"]))

    def refused_among_others(self, job: run.Job) -> list[str]:
        """The run as the first launch left it: two calls refused for lack of credit, kept as
        failed among the answers. The lines of its file."""
        run.one_run(job, Paid(fail_at=(3, 5)))
        job.answers.write_text(job.answers.read_text().replace(
            '"failure": "down"', f'"failure": {json.dumps(NO_CREDIT)}'))
        return job.answers.read_text().splitlines()

    def test_a_run_goes_back_to_its_first_call_refused_for_lack_of_credit(self):
        job, whole = self.job(), self.job(kept=self.out / "whole")
        kept = self.refused_among_others(job)
        paid = run.spent()
        self.assertEqual(run.set_aside(job), len(kept) - 3)
        self.assertEqual(job.answers.read_text().splitlines(), kept[:3])
        self.assertEqual(run.apart(job).read_text().splitlines(), kept[:1] + kept[3:])
        self.assertEqual((run.set_aside(job), run.spent()), (0, paid))   # once, and still counted
        got, fresh = run.one_run(job, Paid()), run.one_run(whole, Paid())
        self.assertEqual((got["served"], got["steps"], got["right"], got["moved"]),
                         (2, fresh["steps"], fresh["right"], fresh["moved"]))
        self.assertEqual(run.set_aside(job), 0)

    def test_any_other_failure_among_answers_stays_where_it_is(self):
        job = self.job()
        run.one_run(job, Paid(fail_at=(3,)))
        before = job.answers.read_text()
        self.assertEqual((run.set_aside(job), job.answers.read_text()), (0, before))
        self.assertFalse(run.apart(job).exists())

    def test_answers_are_not_set_aside_over_others(self):
        job = self.job()
        self.refused_among_others(job)
        run.apart(job).parent.mkdir(parents=True)
        run.apart(job).write_text("others\n")
        before = job.answers.read_text()
        with self.assertRaisesRegex(SystemExit, "REFUSED"):
            run.set_aside(job)
        self.assertEqual((job.answers.read_text(), run.apart(job).read_text()), (before, "others\n"))

    def test_answers_kept_under_another_request_are_refused(self):
        job = self.job()
        run.one_run(job, Paid())
        with mock.patch.object(plan, "ALL", 30), self.assertRaisesRegex(SystemExit, "REFUSED"):
            run.one_run(job, Paid())

    def test_the_spend_is_what_the_kept_answers_say(self):
        self.assertEqual(run.spent(), 0)
        got = run.one_run(self.job(), Paid(limited_at=(1,)))
        n = len(got["calls"])
        self.assertEqual(run.spent(), F(n * (1000 * 6 + 200 * 22), 100 * 1_000_000))
        plan.SESSION_PATH.write_text(json.dumps({"runs": [got]}))       # not counted twice
        self.assertEqual(run.spent(), F(n * (1000 * 6 + 200 * 22), 100 * 1_000_000))

    def test_several_at_a_time_give_the_same_runs_and_the_console_names_nothing(self):
        jobs = [self.job(s) for s in range(4)]
        (done, stop), out = self.quiet(run.run_all, jobs, Paid())
        self.assertEqual((stop, sorted(done)), (None, [0, 1, 2, 3]))
        self.assertEqual([done[i]["case"] for i in range(4)], [j.case for j in jobs])
        self.assertNotRegex(out, r"made|/[ab]/|person|team|right|@")
        self.assertEqual(out.count("runs done"), 4)

    def test_no_run_starts_once_the_money_is_spent_or_one_has_stopped(self):
        jobs = [self.job(s) for s in range(3)]
        with mock.patch.object(plan, "STOP_AT", 0):
            (done, stop), _ = self.quiet(run.run_all, jobs, Paid())
        self.assertEqual((done, "spent" in stop), ({}, True))
        with mock.patch.object(plan, "AT_A_TIME", 1):
            (done, stop), _ = self.quiet(run.run_all, jobs, Paid(outage_at=1))
        self.assertEqual((done, "Outage" in stop, "made" in stop), ({}, True, False))

    def test_the_sessions_runs_the_most_heard_first(self):
        lists = [{"case": c, "notices": [n, 0, 0], "flagged": [f, True, True]} for c, n, f in (
            ("made/b", 5, True), ("made/A", 5, True), ("made/c", 9, True), ("made/d", 99, False))]
        for x in lists:
            self.keep(a_year(0, case=x["case"]))
        got = run.jobs_of("session", {"lists": lists})
        self.assertEqual([j.case for j in got], ["made/c", "made/A", "made/b"])
        self.assertEqual({(j.most, j.stop) for j in got}, {(150, False)})
        got = run.jobs_of("smoke")
        self.assertEqual([(j.case, j.most, j.stop) for j in got],
                         [(c, 12, True) for c in plan.SMOKE_CASES])


class TestTheClient(unittest.TestCase):
    """The asker as `make_live` builds it, over an SDK that calls nobody."""

    def ask(self, *replies):
        sent, left = [], list(replies)

        def create(**kwargs):
            sent.append(kwargs)
            got = left.pop(0)
            if isinstance(got, Exception):
                raise got
            return NS(id=f"gen-{len(sent)}", provider="DeepInfra", model=plan.MODEL,
                      usage=NS(prompt_tokens=9, completion_tokens=5,
                               completion_tokens_details=NS(reasoning_tokens=3)),
                      choices=[NS(finish_reason="stop", native_finish_reason="stop",
                                  message=NS(content=got, reasoning="hm"))])
        sdk = NS(OpenAI=lambda **kw: NS(chat=NS(completions=NS(create=create))))
        waits: list[float] = []
        with mock.patch.dict("sys.modules", {"openai": sdk}), \
             mock.patch.dict("os.environ", {"OPENROUTER_API_KEY": "a stand-in"}):
            live = run.make_live()
            live.asker.sleep = waits.append
            two = [{"role": "system", "content": "s"}, {"role": "user", "content": "u"}]
            try:
                return live.ask(two), sent, waits, live
            except Exception as exc:  # noqa: BLE001 — what the caller looks at
                return exc, sent, waits, live

    def test_the_request_and_whatever_text_comes_back(self):
        for text in (said("/a/"), "nothing to read", None):
            got, (sent,), waits, live = self.ask(text)
            self.assertEqual(got.payload, {"said": text or ""})
            self.assertEqual((live.extra["reasoning"], live.extra["retries"], waits), ("hm", [], []))
            self.assertEqual(got.call_attempts[0]["generation_id"], "gen-1")
            self.assertEqual(sent | {"messages": []}, gates.THE_REQUEST | {"messages": []})
            self.assertEqual(len(sent["messages"]), 2)

    def test_a_failed_call_is_asked_again_with_the_same_messages(self):
        got, sent, waits, _ = self.ask(OSError("x"), OSError("y"), said("/a/"))
        self.assertEqual((got.payload, waits, len(got.call_attempts)),
                         ({"said": said("/a/")}, [10, 30], 3))
        self.assertEqual([s["messages"] for s in sent], [sent[0]["messages"]] * 3)
        got, sent, *_ = self.ask(OSError("x"), OSError("y"), OSError("z"))
        self.assertIsInstance(got, ProposalFailed)
        self.assertEqual(len(sent), 3)

    def test_a_refusal_for_the_rate_is_waited_out_and_then_an_outage(self):
        limited = type(plan.RATE_LIMITED, (Exception,), {})
        got, sent, waits, _ = self.ask(*[limited("429")] * 3, said("/a/"))
        self.assertEqual((got.payload["said"], len(sent)), (said("/a/"), 4))
        self.assertIn(60, waits)
        got, sent, *_ = self.ask(*[limited("429")] * 18)
        self.assertIsInstance(got, erun.Outage)
        self.assertEqual(len(sent), 18)

    def test_it_changes_the_loops_asker_in_one_thing(self):
        self.assertTrue(issubclass(run.Asker, cr_ask.AtOnceAsker))
        self.assertEqual([n for n in vars(run.Asker) if not n.startswith("__")], ["ask"])
        self.assertEqual(gates.request(), gates.THE_REQUEST)


def checks(ok: bool = True) -> gates.Checks:
    g = {"passes": ok, "what": "w", "problems": [], "suite": {},
         "arithmetic": {"programs": plan.ARITHMETIC}}
    return gates.Checks(g, g, g, SIGNED | {"what": "w"}, [], 0.0)


class TestThePaidCommand(InAFolder):

    def setUp(self):
        super().setUp()
        self.asked: list[bool] = []
        self.checks = checks()
        self.patch(mock.patch.object(plan, "gate_signature", return_value=SIGNED))
        self.patch(mock.patch.object(gates, "report"))
        self.patch(mock.patch.object(gates, "run_all", side_effect=(
            lambda suite=True: self.asked.append(suite) or self.checks)))
        self.key = self.patch(mock.patch.object(run, "key_check", return_value=(True, "a key")))
        self.model = Paid()
        self.patch(mock.patch.object(run, "make_live", side_effect=lambda: self.model))
        cases = [a_year(s, moves=20, case=c) for s, c in enumerate(plan.SMOKE_CASES)]
        some = tuple(material.Spent(h["repo"], self.keep(h), True, {}, 180, {}) for h in cases)
        self.patch(mock.patch.object(material, "spent", return_value=some))

    def refused(self, *argv: str) -> str:
        with self.assertRaises(SystemExit) as cm:
            self.quiet(run.main, list(argv))
        return str(cm.exception.code)

    def population(self) -> None:
        some = [material.looked(p) for p in material.histories()]
        plan.POPULATION_PATH.write_text(json.dumps(sample.population(some)))

    def test_from_the_smoke_run_to_the_session(self):
        self.population()
        code, out = self.quiet(run.main, ["--smoke"])
        self.assertEqual(code, 0, out)
        self.assertIn("smoke check: PASS", out)
        self.assertNotRegex(out, r"airbyte|airflow|/a/|person|team:")
        rec = json.loads(plan.SMOKE_PATH.read_text())
        self.assertEqual([len(r["steps"]) for r in rec["runs"]], [12, 12])
        self.assertEqual((rec["notices"], rec["texts"]), (12, texts.digest()))
        code, out = self.quiet(run.main, ["--session"])
        self.assertEqual(code, 0, out)
        rec = json.loads(plan.SESSION_PATH.read_text())
        self.assertEqual({r["case"] for r in rec["runs"]}, set(plan.SMOKE_CASES))
        self.assertNotIn("/a/", json.dumps(rec["runs"]))
        self.assertEqual(self.asked, [True, True])             # the suite goes with each
        self.assertIn("session.json", self.refused("--session"))        # not written over
        self.assertEqual(run.next_step(), "python3 -m real_model.score")

    def test_the_session_sets_aside_what_lack_of_credit_spoiled_and_its_record_says_so(self):
        self.population()
        self.quiet(run.main, ["--smoke"])
        jobs = run.jobs_of("session")
        run.one_run(jobs[0], Paid(fail_at=(2,)))
        text = jobs[0].answers.read_text()
        jobs[0].answers.write_text(text.replace('"failure": "down"',
                                                f'"failure": {json.dumps(NO_CREDIT)}'))
        n = len(run.kept_rows(jobs[0].answers)) - 1
        code, out = self.quiet(run.main, ["--session"])
        self.assertEqual(code, 0, out)
        self.assertIn(f"{n} kept rows of 1 runs set aside", out)
        rec = json.loads(plan.SESSION_PATH.read_text())
        self.assertEqual([(x["case"], len(x["calls"])) for x in rec["set_aside"]], [(jobs[0].case, n)])
        self.assertNotRegex(json.dumps(rec["set_aside"]), r"/a/|/b/|patterns|because")
        self.assertFalse(any(c["failed"] for r in rec["runs"] for c in r["calls"]))

    def test_what_comes_before_a_key_is_asked_for(self):
        self.key.side_effect = AssertionError("asked for the key")
        self.assertIn("Stage A has not written", self.refused("--smoke"))
        plan.POPULATION_PATH.write_text("{}")
        self.assertIn("no smoke record", self.refused("--session"))
        plan.SMOKE_PATH.write_text("{}")
        self.assertIn("smoke.json", self.refused("--smoke"))
        self.assertIn("not asked under this request", self.refused("--session"))
        self.assertEqual((self.asked, self.model.n), ([], 0))

    def test_the_key_comes_before_the_checks_and_the_checks_before_the_client(self):
        plan.POPULATION_PATH.write_text("{}")
        self.key.return_value = (False, "a management key")
        self.assertIn("a management key", self.refused("--smoke"))
        self.assertEqual(self.asked, [])
        self.key.return_value, self.checks = (True, "a key"), checks(False)
        self.assertIn("a blocking check failed", self.refused("--smoke"))
        self.assertEqual((self.asked, self.model.n), ([True], 0))

    def test_a_stopped_command_leaves_no_record_and_says_no_answer(self):
        self.population()
        self.model = Paid(outage_at=2)
        why = self.refused("--smoke")
        self.assertIn("the same command resumes there", why)
        self.assertNotRegex(why, r"airbyte|airflow|/a/")
        self.assertFalse(plan.SMOKE_PATH.exists())

    def test_what_fails_the_smoke_run(self):
        self.population()
        self.quiet(run.main, ["--smoke"])
        good = json.loads(plan.SMOKE_PATH.read_text())

        def failing(change) -> str:
            rec = json.loads(json.dumps(good))
            change(rec)
            plan.SMOKE_PATH.write_text(json.dumps(rec))
            ok, why = run.smoke_check()
            self.assertFalse(ok)
            return why

        def attempts(**what):
            return lambda r: r["runs"][0]["calls"][0]["call_attempts"][0].update(what)
        self.assertIn("served by ['Other']", failing(attempts(provider="Other")))
        self.assertIn("did not end `stop`", failing(attempts(finish_reason="length")))
        self.assertIn("this request", failing(lambda r: r.update(texts="other")))
        self.assertIn("two lists", failing(lambda r: r["runs"].reverse()))
        self.assertIn("23 notices", failing(lambda r: r["runs"][0]["steps"].pop()))

        def unreadable(n):
            def change(r):
                for s in [s for x in r["runs"] for s in x["steps"]][:n]:
                    s["calls"] = ["unread", "unread"]
            return change
        self.assertIn("19 of the 24", failing(unreadable(5)))

        def silent(r):
            r["runs"][0]["calls"][0]["reasoned"] = 0
            attempts(reasoning_tokens=0)(r)
        self.assertIn("did not reason", failing(silent))
        rec = json.loads(json.dumps(good))
        unreadable(4)(rec)
        rec["runs"][0]["calls"][0]["call_attempts"].insert(0, LIMITED)
        plan.SMOKE_PATH.write_text(json.dumps(rec))
        ok, why = run.smoke_check()
        self.assertTrue(ok, why)
        self.assertIn("1 refused for the rate", why)

    def test_the_dry_run_writes_nothing(self):
        before = sorted(self.out.rglob("*"))
        code, out = self.quiet(run.main, ["--dry-run"])
        self.assertEqual((code, sorted(self.out.rglob("*")), self.model.n), (0, before, 0))
        self.assertIn("no call made", out)
        self.checks = checks(False)
        self.assertEqual(self.quiet(run.main, ["--dry-run"])[0], 1)


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def stands(case: str = "x", of: int = 100, exact: F | None = F(0), **right: int) -> rows.Standing:
    base = dict.fromkeys((plan.UNTOUCHED, *plan.FREE, plan.MODEL_ARM, plan.REFERENCE), 50)
    return rows.Standing(case, of, base | right, exact)


class TestTheRows(unittest.TestCase):

    def test_level_counts_against_a_and_for_d(self):
        level = [stands()]
        self.assertEqual((rows.om_a(level), rows.om_d(level)), (0, 1))
        self.assertEqual((rows.om_a([stands(model=51)]), rows.om_d([stands(model=49)])), (1, 0))
        for arm in (plan.UNTOUCHED, *plan.FREE):
            self.assertEqual(rows.om_a([stands(**{"model": 51, arm: 51})]), 0, arm)
        self.assertEqual(rows.om_a([stands(model=51, reference=90)]), 1)

    def test_a_statistic_on_its_line_holds(self):
        for name, some in (
                ("OM-a", [stands("x", model=51), stands("y")]), ("OM-b", [stands(model=51)]),
                ("OM-c", [stands(model=55, reference=60)]),
                ("OM-d", [stands(str(i), model=50 - (i == 9)) for i in range(10)]),
                ("OM-e", [stands(exact=F(1, 10))]), ("OM-f", [stands("x", reference=55), stands("y")])):
            got = rows.adjudicated(name, some)
            self.assertEqual((got["holds"], F(got["value"]["exact"])), (True, plan.LINES[name]), name)
        self.assertFalse(rows.adjudicated("OM-f", [stands("x", reference=54)])["holds"])

    def test_arrivals_are_summed_and_lists_are_not(self):
        some = [stands("x", of=100, model=60, reference=60), stands("y", of=1000, reference=140)]
        self.assertEqual(rows.om_c(some), F(1, 10))

    def test_thin_both_ways(self):
        above = [stands(str(i), model=51 + i) for i in range(3)]
        self.assertFalse(rows.adjudicated("OM-a", above)["thin"])
        for some, holds in ((above[:1] + [stands("y")], True), (above[:1] + [stands("y"), stands("z")],
                                                                False)):
            got = rows.adjudicated("OM-a", some)
            self.assertEqual((got["holds"], got["thin"]), (holds, True))

    def test_a_row_with_nothing_to_read_has_no_value(self):
        got = rows.verdicts([stands(exact=None)])
        self.assertEqual({n for n, r in got.items() if r.get("unadjudicable")}, {"OM-c", "OM-e"})
        self.assertEqual({n for n, r in rows.verdicts([]).items() if r.get("unadjudicable")},
                         set(plan.LINES))

    def test_the_verdicts_as_the_prose_test_reads_them(self):
        got = rows.verdicts([stands(str(i), model=60, exact=None) for i in range(3)])
        self.assertEqual({n: PT.verdict(r) for n, r in got.items()}, {
            "OM-a": PT.HOLDS, "OM-b": PT.HOLDS, "OM-c": PT.NONE, "OM-d": PT.HOLDS,
            "OM-e": PT.NONE, "OM-f": PT.REFUTED})

    def record(self, asked: int = 5, nobody: str = "0") -> dict:
        """Eight arrivals, so six after the quarter."""
        arms = {a: "3f" for a in (plan.UNTOUCHED, *plan.FREE, plan.REFERENCE)}
        return {"case": "x", "arrivals": 8, "nobody": nobody,
                "right": arms | {plan.MODEL_ARM: "f1"},
                "asked": [{"exact": i < 3, "line_exact": i < 1, "nobody": i == 0}
                          for i in range(asked)]}

    def test_a_list_from_the_record(self):
        s = rows.standing(self.record())
        self.assertEqual((s.of, s.right["model"], s.right["line"], s.exact), (6, 3, 6, F(2, 5)))
        self.assertIsNone(rows.standing(self.record(4)).exact)
        s = rows.standing(self.record(6, nobody="11"), owned=True)
        self.assertEqual((s.of, s.right["model"], s.right["line"], s.exact), (4, 1, 4, F(2, 5)))

    def test_how_often_draws_a_list_and_one_of_its_times(self):
        some = [[stands("x", model=51)] * 3, [stands("y")] * 3]
        got = rows.often("a name", some, (rows.om_a, rows.om_d), (F(1, 2), F(9, 10)))
        self.assertEqual(got[1], "1.00")
        self.assertTrue(.35 < float(got[0]) < .65)
        self.assertEqual(got, rows.often("a name", some, (rows.om_a, rows.om_d), (F(1, 2), F(9, 10))))


# ---------------------------------------------------------------------------
# The checks and the scoring
# ---------------------------------------------------------------------------

class TestTheChecks(InAFolder):

    def test_without_the_histories_they_say_so_and_fail(self):
        with mock.patch.object(gates, "rehearsal", return_value=[]):
            got = gates.run_all(suite=False)
        self.assertEqual((got.g1["passes"], got.g3["passes"], got.blocking_pass), (False,) * 3)
        _, out = self.quiet(gates.report, got)
        self.assertIn("the histories are not in", out)

    def test_a_truth_named_on_the_models_path_is_caught(self):
        for bad in ("force = 1", "x.in_force", "year.arrivals", "r['versions']", "def f(truth): pass",
                    "from material import Force"):
            self.assertTrue(gates.named_truths(bad), bad)
        self.assertEqual(gates.named_truths("x = 'nobody'\ny = 'the list in force'"), [])
        for name in gates.PATH:
            self.assertEqual(gates.named_truths((REPO / "real_model" / name).read_text()), [], name)

    def test_a_handle_said_outside_a_path_is_caught(self):
        self.assertTrue(gates.names("@ana", "it belongs to @ana + team:x"))
        self.assertTrue(gates.names("a@b.c", "(a@b.c)"))
        for path in ("/x/@ana/y", "/x/@ana.md", "@anais", "x@ana"):
            self.assertFalse(gates.names("@ana", path), path)

    def test_a_text_that_moved_is_caught(self):
        self.assertTrue(gates.gate_texts([])["passes"])
        with mock.patch.object(texts, "UNREAD", "other"):
            got = gates.gate_texts([])
        self.assertEqual(got["problems"], ["the message for an answer that cannot be read is not §13's"])

    def test_a_list_of_the_rehearsal(self):
        h = a_year(7, moves=9)
        year = RM.Year(h)
        channel = material.Channel(year)
        climbs = channel.agreed(loop.play(material.blind(h), channel, None).gave)
        x = material.Spent(h["repo"], self.keep(h), True, {}, 180, {plan.CLIMBS: climbs})
        got = gates.rehearse(x)
        self.assertEqual(got.problems, {"OM-g2": [], "OM-g3": []})
        self.assertGreater(got.asked, 5)
        self.assertEqual(set(got.right), {plan.LINE, *plan.ARITHMETIC})
        self.assertEqual(len(got.right[1, ""]), 3)
        other = x._replace(bits={plan.CLIMBS: "0"})
        self.assertEqual(len(gates.rehearse(other).problems["OM-g3"]), 2)
        self.assertIsNone(gates.twice(x, plan.LINE))
        with mock.patch.object(plain.Year, "after", return_value="0" * 240):
            self.assertIn("part with", gates.twice(x, (1, "")))

    def test_a_count_that_moved_is_caught(self):
        self.keep(a_year(8))
        some = [material.looked(p) for p in material.histories()]
        got = gates.gate_material({"passes": True}, some)
        self.assertFalse(got["passes"])
        with mock.patch.object(plan, "DIGESTS", material.digests(some)), \
                mock.patch.object(plan, "COUNTS", {"lists": {"histories": 1}}), \
                mock.patch.object(material, "counts", return_value={"lists": {"histories": 1}}):
            self.assertTrue(gates.gate_material({"passes": True}, some)["passes"])
            self.assertFalse(gates.gate_material({"passes": False}, some)["passes"])


class TestTheScoring(InAFolder):
    """From kept answers to rows, on lists made up here."""

    def setUp(self):
        super().setUp()
        for s in range(4):
            self.keep(a_year(s, moves=20))
        self.keep(a_year(9, moves=1))
        self.looked = [material.looked(p) for p in material.histories()]
        self.assertTrue(4 <= len(material.flagged(self.looked)) <= 5)
        population = json.loads(json.dumps(sample.population(self.looked)))
        self.jobs = run.jobs_of("session", population)
        (done, _), _ = self.quiet(run.run_all, self.jobs, Paid(says={7: "no", 9: said("*")}))
        self.session = json.loads(json.dumps({"runs": [done[i] for i in range(len(done))]}))
        self.tasks = score.tasks_of(self.looked, self.session)

    def test_whole(self):
        done = [score.one(t) for t in self.tasks]
        self.assertEqual([d.problems for d in done], [[]] * len(done))
        plan.RUNS_PATH.write_bytes(score.packed([d.row for d in done]))
        lists = score.committed()
        self.assertNotRegex(json.dumps(lists), r"/[ab]/|c\.md|@")
        some = [rows.standing(x) for x in lists if "right" in x]
        self.assertEqual(len(some), len(self.jobs))
        got = rows.verdicts(some)
        self.assertEqual(set(got), set(plan.LINES))
        read = readings.readings(lists, self.session)
        n = sum(len(r["steps"]) for r in self.session["runs"])
        self.assertEqual(read["answers"]["notices"], n)
        self.assertEqual(sum(k["notices"] for k in read["answers"]["what_was_right"].values()), n)
        check = read["the_check"]
        self.assertEqual(check["taken"] + check["climbs_move_after_an_ask"], n)
        self.assertEqual(read["bill"]["calls"], sum(len(r["calls"]) for r in self.session["runs"]))
        wrong = sum(s.of - s.right[plan.MODEL_ARM] for s in some)
        self.assertEqual(sum(read["answers"]["later_arrivals_wrong_by"].values()), wrong)
        json.dumps([got, read, readings.by_list(lists)])
        self.assertEqual(score.unpacked(score.packed([d.row for d in done])), lists)
        for t in self.tasks:
            if t.record:
                line = next(x for x in lists if x["case"] == t.looked.case)["right"][plan.LINE]
                self.assertEqual(score.again((t.looked.case, t.path, line, t.record)), [])
                self.assertEqual(len(score.again((t.looked.case, t.path, "0", t.record))), 1)

    def stage(self) -> tuple[int | str, str]:
        """`score.main` as the command runs it, its other processes included."""
        given = dataclasses.replace(checks(), lists=self.looked)
        out = io.StringIO()
        with mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED), \
                mock.patch.object(gates, "report"), \
                mock.patch.object(gates, "run_all", return_value=given), \
                mock.patch.object(gates, "WORKERS", 2), \
                mock.patch.dict("os.environ", {"REAL_MODEL_KEPT": str(plan.KEPT)}), \
                contextlib.redirect_stdout(out):
            try:
                return score.main([]), out.getvalue()
            except SystemExit as exc:
                return str(exc.code), out.getvalue()

    def test_the_command_from_the_session_to_its_record(self):
        plan.SESSION_PATH.write_text(json.dumps(self.session))
        code, out = self.stage()
        self.assertEqual(code, 0, out)
        rec = json.loads(plan.SCORE_PATH.read_text())
        self.assertEqual(set(rec["rows"]), {*plan.LINES, "OM-g"})
        self.assertEqual(rec["rows"]["OM-g"]["adjudicates"], False)
        self.assertEqual({n: PT.verdict(rec["rows"][n]) for n in plan.LINES}, {
            n: PT.verdict(r) for n, r in rows.verdicts([
                rows.standing(x) for x in score.committed() if "right" in x]).items()})
        self.assertEqual(rec["played_twice"], {"lists": len(self.jobs), "runs": 2 * len(self.jobs),
                                               "part": [], "left_out_for_their_size": []})
        self.assertNotRegex(json.dumps(rec), r"/[ab]/|c\.md|@[a-z]")
        # and a session that says otherwise is read as nothing
        self.session["runs"][0]["right"] = "0"
        plan.SESSION_PATH.write_text(json.dumps(self.session))
        plan.SCORE_PATH.unlink()
        code, _ = self.stage()
        self.assertIn("No row was read", code)
        self.assertFalse(plan.SCORE_PATH.exists())

    def test_an_answer_changed_after_the_fact_stops_it(self):
        job, task = self.jobs[0], next(t for t in self.tasks if t.looked.case == self.jobs[0].case)
        lines = job.answers.read_text().splitlines()
        row = json.loads(lines[1])
        row["payload"] = {"said": said("/nowhere/")}
        job.answers.write_text("\n".join([lines[0], json.dumps(row), *lines[2:]]) + "\n")
        try:
            self.assertTrue(score.one(task).problems)
        except (erun.Desync, run.Unpaid):
            pass                                               # it left the path that was paid for

    def test_a_session_without_a_flagged_list_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "the flag takes"):
            score.tasks_of(self.looked, {"runs": self.session["runs"][1:]})

    def test_an_answer_that_could_not_be_read_is_not_exact(self):
        want = score.Wanted(1, 1, "", False, False, False)
        step = loop.Step(loop.Notice(0, 0, (), 0, 0), 3, 0, [loop.Try(1, 1, 0, 0, True)], ["read"])
        self.assertTrue(score.exact(step, want))
        step.calls = ["unread", "read"]
        self.assertFalse(score.exact(step, want))
        step.calls, step.tries = ["failed"], []
        self.assertFalse(score.exact(step, want))
        step.calls, step.tries = [], [loop.Try(3, 1, 0, 0, True)]
        self.assertFalse(score.exact(step, want))

    def test_the_stage_stops_before_a_row_when_a_replay_is_not_its_record(self):
        plan.SESSION_PATH.write_text("{}")
        self.patch(mock.patch.object(plan, "refuse_unsigned", return_value=SIGNED))
        self.patch(mock.patch.object(gates, "report"))
        self.patch(mock.patch.object(gates, "run_all", return_value=checks(False)))
        with self.assertRaisesRegex(SystemExit, "blocking check failed"):
            self.quiet(score.main, [])
        plan.SESSION_PATH.unlink()
        with self.assertRaisesRegex(SystemExit, "no record"):
            self.quiet(score.main, [])
        self.assertFalse(plan.SCORE_PATH.exists())


class TestStageA(InAFolder):

    def test_what_it_writes_and_what_it_would_fetch(self):
        self.keep(a_year(0))
        self.keep(history("* @r\n", {}, *["top.md"] * 5, case="made/short"), "held3")
        with mock.patch.object(plan, "gate_signature", return_value=SIGNED), \
                mock.patch.object(gates, "gate_material",
                                  return_value={"passes": True, "digests": {}}), \
                mock.patch.object(gates, "WORKERS", 1):
            self.assertEqual(self.quiet(sample.main, [])[0], 0)
        rec = json.loads(plan.POPULATION_PATH.read_text())
        self.assertEqual([(x["case"], x["folder"]) for x in rec["lists"]],
                         [("made/short", "held3"), ("made/up0", "held")])
        self.assertEqual(rec["lists"][0]["flagged"], [False] * 3)
        self.assertNotRegex(json.dumps(rec), r"/[ab]/|c\.md|@r")
        self.assertEqual(sample.wanted(rec), [])
        material.path_of("made/up0").unlink()
        (want,) = sample.wanted(rec)
        self.assertEqual((want.case, want.first, want.last, want.to.parent.name),
                         ("made/up0", "s", "e", "held"))


if __name__ == "__main__":
    unittest.main()
