"""
PLAN_REAL_LISTS.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, §7's digests, §1's sizes and §0's development table, by
    value and as the plan prints them, so that moving one after a figure exists
    is visible in a diff.
  * The gate: it reads every signature line, and the stage exits on an unsigned
    plan before it reads or writes anything.
  * The pattern reader: what each kind of pattern matches, the lines it refuses,
    and containment and overlap against every path of a small world.
  * The firewall reader on dumps written by hand: the calls, the chains it leaves
    out and why, what a rule implies, and which dump of a source is kept.
  * The statistics on lists of a few rules worked out by hand, and against the
    plain version on seeded random lists of both families.
  * That the checks catch what they are for: a reader that claims too much, a
    cell of the table moved, a list that was opened for drafting.
  * The abstract form, whole after its round trip, and enough for the statistics:
    `shape.py` imports no reader, and `plain.py` nothing of the package.
  * The verdicts at their edges, the thin label both ways, the floor of ten
    lists, and the record's rows as `tests/test_prose_tables.py` reads them.

**No test here opens the lists' texts, which are not in the repository; none
reads a statistic of a held-out list, and none says whether the plan is signed.**
"""

from __future__ import annotations

import ast
import itertools
import json
import random
import re
import tempfile
import unittest
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from unittest import mock

from real_lists import gates, material, paths, plain, plan, score, shape, walls
from tests import test_prose_tables as PT

REPO = Path(__file__).resolve().parent.parent
TEXT = (REPO / plan.PLAN).read_text()


def owned(*lines: str, files: tuple[str, ...] = ()) -> dict:
    """A list written as its file is, last line first in force."""
    return shape.read(material.ownership("made/up", "\n".join(lines), files))


def table(*rules: str, policy: str = "DROP", more: str = "") -> str:
    return ("*filter\n:INPUT " + policy + " [0:0]\n:FORWARD ACCEPT [0:0]\n:OUTPUT ACCEPT [0:0]\n"
            + more + "\n".join(rules) + "\nCOMMIT\n")


def wall(*rules: str, **how: str) -> dict:
    return shape.read(material.firewall("made up", walls.read(table(*rules, **how))))


def a_read(family: str = "ownership", **has) -> dict:
    """A list's reading with what a row looks at."""
    return {"name": "x", "family": family, "rules": 9, "live": 9, "overruled": 0, "nested": 0,
            "crossing": 0, "pairs": 0, "violated": 0, "one_order": None, "truncated": False,
            "contested": 0, "right_by_counts": 0} | has


class TestTheConstants(unittest.TestCase):

    def test_the_lines(self):
        self.assertEqual(plan.LINES, {
            "RE-a": F(1, 10), "RE-b": F(1, 4), "RE-c": F(3, 5), "RE-d": F(3, 5),
            "RE-e": F(3, 4), "RE-f": F(3, 4), "RE-g": F(3, 4), "RE-h": F(3, 4)})
        self.assertEqual({n for n, way in plan.HOLDS_AT.items() if way == "<="}, {"RE-a"})
        self.assertEqual((plan.HIDDEN_SHARE, plan.FILES_RIGHT), (F(199, 253), F(19, 20)))
        self.assertEqual((plan.LEAST_FILES, plan.LEAST_CROSSINGS, plan.LEAST_LISTS), (20, 4, 10))
        self.assertEqual((plan.COIN_SEED, plan.COIN_TOSSES, plan.PACKETS), ("17/{name}", 1000, 400))

    def test_the_plan_prints_them(self):
        for said in ("RE_A = 1/10", "RE_B = 1/4", "RE_C = RE_D = 3/5", "`199/253`", "`19/20`",
                     "20 contested files, 4 crossing pairs, 10 lists", plan.OWNERSHIP_SHA,
                     plan.FIREWALLS_SHA, "Of its 153 cases, 145", "400 simulated packets"):
            self.assertIn(said, TEXT)
        for name, line in plan.LINES.items():
            way = "≤" if plan.HOLDS_AT[name] == "<=" else "≥"
            self.assertRegex(TEXT, rf"(?m)^\| \*\*{name}\*\* .*\| \*\*{way} {line}\*\* \|")

    def test_the_sizes_as_the_plan_prints_them(self):
        own, fire = plan.SIZES["ownership"], plan.SIZES["firewalls"]
        for name, key in (("rules", "rules"), ("different owner sets", "owner_sets"),
                          ("files in the repository", "files")):
            a, *q, z = own[key]
            row = f"| {name} | {a:,} | " + " · ".join(f"{x:,}" for x in q) + f" | {z:,} |"
            self.assertIn(row, TEXT)
        self.assertIn(f"**The ownership lists: {own['lists']}, one an organisation.**", TEXT)
        self.assertIn(f"**The firewalls: {fire['lists']}, one a source.**", TEXT)
        self.assertIn(f"hold {fire['chains']} readable chains**", TEXT)

    def test_the_development_table_as_the_plan_prints_it(self):
        printed = {}
        for name, cells in re.findall(r"^  \| `([^`]+)` \| (\d.*) \|$", TEXT, re.M):
            c = [x.strip().replace(",", "") for x in cells.split(" | ")]
            del c[5]                                   # the crossing share, worked out below
            printed[name] = tuple(None if x == "—" else {"yes": True, "no": False}.get(x) if
                                  x in ("yes", "no") else x if "." in x else int(x) for x in c)
        self.assertEqual(printed, plan.DEVELOPMENT)
        self.assertEqual(len(printed), 23)
        self.assertEqual({len(row) for row in printed.values()}, {len(plan.TABLE_COLUMNS)})

    def test_the_crossing_shares_as_the_plan_prints_them(self):
        for name, cells in re.findall(r"^  \| `([^`]+)` \| (\d.*) \|$", TEXT, re.M):
            nested, crossing = plan.DEVELOPMENT[name][3:5]
            want = f"{crossing / (nested + crossing):.3f}" if nested + crossing else "—"
            self.assertEqual(cells.split(" | ")[5], want, name)

    def test_the_six_firewalls_and_the_laboratory(self):
        self.assertEqual({n for n, row in plan.DEVELOPMENT.items() if row[7] is None},
                         set(plan.DEVELOPMENT_WALLS))
        self.assertEqual(len(plan.LABORATORY), 15)
        self.assertFalse(set(plan.LABORATORY) & set(plan.DEVELOPMENT_WALLS))


class TestTheGate(unittest.TestCase):

    def signed(self, *lines: str) -> dict:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "PLAN_X.md"
            path.write_text("# a plan\n\n" + "\n".join(lines) + "\n")
            return plan.gate_signature(path)

    def test_it_reads_this_plan_and_counts_every_line(self):
        self.assertEqual(plan.PLAN, Path("PLAN_REAL_LISTS.md"))
        self.assertEqual(plan.gate_signature()["found"], plan.MIN_SIGNATURES)
        blank = "**Signed by Sergi: ______________ (date: __________)**"
        name = "**Signed by Sergi: Sergi Parpal (date: 2026-12-31)**"
        self.assertTrue(self.signed(name)["passes"])
        self.assertFalse(self.signed(blank)["passes"])
        self.assertFalse(self.signed(name, blank)["passes"])
        self.assertFalse(self.signed()["passes"])

    def test_unsigned_nothing_is_read_and_nothing_is_written(self):
        with mock.patch.object(plan, "gate_signature",
                               return_value={"passes": False, "found": 1, "unsigned": 1}), \
                mock.patch.object(gates, "run_all") as ran, \
                mock.patch.object(material, "held_out") as read, \
                self.assertRaisesRegex(SystemExit, "REFUSED"):
            score.main([])
        ran.assert_not_called()
        read.assert_not_called()

    def test_held_out_lists_are_compared_in_the_stage_alone(self):
        """`material.held_out` is where a held-out list's rules meet; the packets
        of `RE-g2` compare two readings of a table, and count no pair."""
        named = {f.name for f in (REPO / "real_lists").glob("*.py")
                 for node in ast.walk(ast.parse(f.read_text()))
                 if (isinstance(node, ast.Attribute) and node.attr in ("held_out", "held_names"))
                 or (isinstance(node, ast.Name) and node.id in ("held_out", "held_names"))}
        self.assertEqual(named, {"score.py"})


class TestPatterns(unittest.TestCase):

    def test_what_each_kind_matches(self):
        for pattern, yes, no in (
                ("*", ("a", "a/b/c"), ()),
                ("*.js", ("x.js", "a/b/x.js", "x.js/y"), ("x.jsx", "js")),
                ("/build/logs/", ("build/logs/x", "build/logs/a/b"), ("a/build/logs/x",
                                                                       "build/logs")),
                ("docs/*", ("docs/x",), ("docs/a/x", "b/docs/x")),
                ("apps/", ("apps/x", "a/apps/b/c"), ("apps", "myapps/x")),
                ("/scripts", ("scripts", "scripts/a/b"), ("a/scripts",)),
                ("**/logs", ("logs", "a/logs/x", "a/b/logs"), ("a/mylogs",)),
                ("/a/**/z", ("a/z", "a/b/c/z", "a/z/x"), ("b/a/z", "a/zz")),
                ("/a/**", ("a/x", "a/b/c"), ("a", "b/a/x")),
                ("/a?c", ("abc", "abc/x"), ("ac", "a/c")),
                ("my\\ file", ("my file",), ("my",))):
            (line,), refused = paths.read(pattern + " @x")
            self.assertEqual(refused, 0)
            for path in yes:
                self.assertTrue(paths.matches(line.pattern, path), (pattern, path))
            for path in no:
                self.assertFalse(paths.matches(line.pattern, path), (pattern, path))

    def test_the_lines_it_reads_and_the_ones_it_refuses(self):
        lines, refused = paths.read(
            "# owners\n\n*  @B @a # everyone\n/x\n!/y @c\n/[ab] @c\n/z\\w @c\n/ @c\n#/q @c\n")
        self.assertEqual(lines, [("*", ("@a", "@b")), ("/x", ())])
        self.assertEqual(refused, 4)

    def test_a_small_world(self):
        pairs, wrong = gates.small_world()
        self.assertEqual((pairs, wrong), (len(gates.PATTERNS) ** 2, []))
        self.assertGreaterEqual(len(set(gates.PATTERNS)), 29)

    def test_random_patterns_by_the_automata_and_by_the_plain_version(self):
        rng = random.Random(17)
        parts = ("a", "b", "a*", "*b", "*", "**", "?", "a?b")
        some = sorted({rng.choice(("", "/")) + "/".join(rng.choice(parts)
                       for _ in range(rng.randint(1, 4))) + rng.choice(("", "/"))
                       for _ in range(90)})
        for p, q in itertools.product(some, repeat=2):
            self.assertEqual(paths.inside(p, q), plain.owned_inside(p, q), (p, q))
            self.assertEqual(paths.overlap(p, q), plain.owned_meet(p, q), (p, q))

    def test_a_pattern_matches_its_own_witness_and_not_all(self):
        for p in gates.PATTERNS:
            self.assertTrue(paths.expression(p).match(paths.witness(p)), p)
        self.assertFalse(paths.inside("*.c", "?.c"))
        self.assertTrue(paths.inside("?.c", "*.c"))

    def test_the_counts_of_a_pattern(self):
        self.assertEqual([paths.count(p) for p in ("*", "**", "/src/api/*.go", "/a/**/b/", "*/x")],
                         [0, 0, 3, 2, 1])
        self.assertEqual([paths.loose(p) for p in ("/a/b", "/a/", "/a/*.c", "b", "a/b")],
                         [False, False, True, True, False])

    def test_the_files_by_the_patterns_that_match_them(self):
        rng = random.Random(3)
        files = sorted({"/".join(rng.choice(gates.NAMES) for _ in range(rng.randint(1, 4)))
                        for _ in range(200)})
        want = Counter(tuple(k for k, p in enumerate(gates.PATTERNS) if paths.matches(p, x))
                       for x in files)
        self.assertEqual(paths.groups(gates.PATTERNS, files),
                         {ks: n for ks, n in want.items() if ks})


class TestFirewalls(unittest.TestCase):

    def test_a_table_as_a_list(self):
        t = walls.read(table("-A INPUT -i lo -j ACCEPT",
                             "-A INPUT -p tcp -m tcp --dport 22 -j ACCEPT",
                             "-A INPUT -j LOG --log-prefix \"no \"",
                             "-A INPUT -s 10.0.0.0/8 -j REJECT --reject-with icmp"))
        self.assertEqual(t.left_out, {})
        self.assertEqual(set(t.lists), {"INPUT"})
        self.assertEqual([r.action for r in t.lists["INPUT"]], ["accept", "accept", "deny", "deny"])
        self.assertEqual([len(r.limits) for r in t.lists["INPUT"]], [1, 2, 1, 0])

    def test_a_called_chain_is_written_out_with_its_callers_conditions(self):
        t = walls.read(table("-A INPUT -i eth0 -j web", "-A web -p tcp -j ACCEPT",
                             "-A web -i eth1 -j DROP", "-A web -j RETURN", "-A web -j DROP",
                             more=":web - [0:0]\n"))
        self.assertEqual([(len(r.limits), r.action) for r in t.lists["INPUT"]],
                         [(2, "accept"), (0, "deny")])     # the second cannot hold on eth0

    def test_the_chains_left_out_and_why(self):
        for rule, why in (("-A INPUT -s 1.2.3.4 -j RETURN", "a conditional RETURN"),
                          ("-A INPUT -g web", "a goto"), ("-A INPUT -j nobody", "a target nobody"),
                          ("-A INPUT -s nonsense -j DROP", "an address"),
                          ("-A INPUT -p tcp --dport http -j DROP", "a port"),
                          ("-A INPUT -j web", "a chain that calls itself")):
            t = walls.read(table(rule, "-A web -j web", more=":web - [0:0]\n"))
            self.assertEqual(t.lists, {}, rule)
            self.assertIn(why, t.left_out["INPUT"], rule)

    def limits(self, said: str) -> tuple:
        return walls.line(said).limits

    def test_what_implies_what(self):
        for a, b in (("-s 10.1.0.0/16", "-s 10.0.0.0/8"), ("--dport 22", "--dports 20:25,80"),
                     ("--state NEW", "--state NEW,RELATED"), ("-i eth0", "-i eth+"),
                     ("-p tcp -s 10.0.0.1", "-p tcp"), ("-s 10.0.0.1", "! -s 11.0.0.0/8"),
                     ("! -i eth+", "! -i eth0"),
                     ("--icmp-type 3/4", "--icmp-type destination-unreachable")):
            self.assertTrue(walls.inside(self.limits(a), self.limits(b)), (a, b))
            self.assertFalse(walls.inside(self.limits(b), self.limits(a)), (b, a))
            self.assertFalse(walls.apart(self.limits(a), self.limits(b)), (a, b))

    def test_two_ways_to_say_one_thing(self):
        for a, b in (("-p 6", "-p tcp"), ("--dport 5", "--dport 5:5"), ("--dports 5,6", "--dport 5:6"),
                     ("--icmp-type ping", "--icmp-type 8"), ("! -s 10.0.0.1", "-s ! 10.0.0.1/32"),
                     ("--state DN AT", "--ctstate DNAT")):
            self.assertEqual(self.limits(a), self.limits(b))

    def test_what_keeps_two_rules_apart(self):
        for a, b in (("-s 10.0.0.0/8", "-s 11.0.0.0/8"), ("--dport 22", "--dport 23:30"),
                     ("-p tcp", "-p udp"), ("-i eth0", "-i ppp+"), ("-i eth0", "! -i eth+"),
                     ("--state NEW", "--state ESTABLISHED,RELATED")):
            self.assertTrue(walls.apart(self.limits(a), self.limits(b)), (a, b))
            self.assertTrue(walls.apart(self.limits(b), self.limits(a)), (b, a))
        for a, b in (("-s 10.0.0.0/8", "-d 11.0.0.0/8"), ("--state NEW", "--state DNAT"),
                     ("-m limit --limit 5/s", "-m limit --limit 9/s"), ("! -p tcp", "! -p udp")):
            self.assertFalse(walls.apart(self.limits(a), self.limits(b)), (a, b))

    def test_a_rule_keeps_only_what_it_asks(self):
        for said, left in (("-p tcp -p tcp", 1), ("-s 10.0.0.0/8 -s 10.0.0.1", 1),
                           ("-i eth0 ! -i eth1", 1), ("-s 0.0.0.0/0", 0), ("-p tcp --dport 5", 2)):
            self.assertEqual(len(walls.tidy(self.limits(said))), left, said)
        self.assertIsNone(walls.tidy(self.limits("-p tcp -p udp")))

    def test_the_longest_prefix(self):
        for said, n in (("-s 10.0.0.0/8 -d 10.1.2.3", 32), ("-s 10.0.0.0/8", 8), ("-p tcp", 0),
                        ("! -s 10.0.0.1", 0)):
            self.assertEqual(walls.longest_prefix(self.limits(said)), n, said)

    def test_which_dump_of_a_source_is_kept(self):
        body = table("-A INPUT -j DROP")
        with tempfile.TemporaryDirectory() as d:
            for name in ("lab/iptables-save-2013-05-01", "lab/iptables-save-2015-01-02",
                         "lab/a_note", "lab/ip6tables-save-2016-01-01", "home/a", "home/b",
                         "found_online/one/x", "found_online/two/x"):
                path = Path(d) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("nothing" if name == "lab/a_note" else body)
            self.assertEqual(walls.sources(Path(d)), {
                "lab": "lab/iptables-save-2015-01-02", "home": "home/b",
                "found_online/one": "found_online/one/x", "found_online/two": "found_online/two/x"})
        self.assertEqual([walls.dated(x) for x in ("2015_aug_x", "x_mainfw_31.01.2016", "x")],
                         ["201508", "20160131", ""])


class TestTheStatistics(unittest.TestCase):

    def test_a_nested_pair_a_crossing_and_a_dead_rule(self):
        r = owned("* @all", "/docs/ @docs", "*.md @text", "/docs/x @docs",
                  files=("docs/a.md", "docs/x", "b.md", "c"))
        # from the top: /docs/x, *.md, /docs/, *
        self.assertEqual((r["rules"], r["live"], r["overruled"]), (4, 4, 0))
        self.assertEqual((r["nested"], r["crossing"]), (3, 2))
        # *.md counts one, as /docs/ does, and less than /docs/x, which is above it
        self.assertEqual((r["violated"], r["crossing_violated"]), (1, 1))
        self.assertIs(r["one_order"], False)           # docs above text, and text above docs
        self.assertEqual((r["contested"], r["right_by_counts"], r["right_by_containment"]),
                         (3, 2, 2))

    def test_a_rule_below_the_one_that_holds_it(self):
        r = owned("/docs/x @one", "/docs/y @two", "/docs/ @two")
        self.assertEqual((r["live"], r["overruled"], r["pairs"]), (1, 1, 0))
        self.assertIsNone(r["one_order"])

    def test_any_rule_above_that_holds_it_counts_and_not_the_first_alone(self):
        """The drafter's prototype looked at the first, and read 2 where the
        definition of §3 gives 4 on one development list."""
        r = owned("/a/b/c @one", "/a/ @two", "/a/b/ @one")
        self.assertEqual((r["live"], r["overruled"]), (2, 1))

    def test_equal_patterns_kill_the_lower_one(self):
        r = owned("/a @one", "/a @two", "/a @two")
        self.assertEqual((r["live"], r["overruled"], r["pairs"]), (1, 1, 0))

    def test_one_order_over_all_the_chains_together(self):
        up, down = "-A {} -i a -j ACCEPT", "-A {} -p tcp -j DROP"
        r = wall(up.format("INPUT"), down.format("INPUT"), policy="ACCEPT")
        self.assertEqual((r["crossing"], r["one_order"]), (1, True))
        r = wall(up.format("INPUT"), down.format("INPUT"), down.format("OUTPUT"),
                 up.format("OUTPUT"), policy="ACCEPT")
        self.assertEqual((r["crossing"], r["one_order"], r["both_ways"]), (2, False, 1))

    def test_an_order_settles_when_there_is_one(self):
        rng = random.Random(5)
        for _ in range(300):
            some = [tuple(rng.sample(range(4), 2)) for _ in range(rng.randint(1, 5))]
            there_is = any(all(o.index(a) < o.index(b) for a, b in some)
                           for o in itertools.permutations(range(4)))
            self.assertEqual(shape.settles(some), there_is, some)

    def test_a_coin(self):
        """Four pairs between two actions fall the same way once in eight."""
        eighth = shape.by_a_coin("x", Counter({(0, 1): 3, (1, 0): 1}))
        self.assertAlmostEqual(float(eighth), 1 / 8, delta=0.04)
        triangle = shape.by_a_coin("x", Counter({(0, 1): 1, (1, 2): 1, (0, 2): 1}))
        self.assertAlmostEqual(float(triangle), 6 / 8, delta=0.05)
        self.assertEqual(shape.by_a_coin("x", Counter({(0, k): 1 for k in range(1, 60)})), 1)
        self.assertEqual(shape.by_a_coin("x", Counter({(0, 1): 60})), 0)
        self.assertIsNone(shape.by_a_coin("x", Counter()))

    def test_how_few_rules_carry_the_crossings(self):
        r = owned(*(f"/d{k}/ @o{k}" for k in range(5)), "*.md @text")
        self.assertEqual((r["crossing"], r["most_in_one_rule"], r["rules_in_half"]), (5, 5, 1))
        self.assertEqual((r["loose_rules"], r["crossing_with_a_loose_rule"]), (1, 5))

    def test_what_the_files_meet(self):
        r = owned("/a/ @a", "/b/ @b", "*.md @text", files=("a/x.md", "a/y", "b/y"))
        self.assertEqual((r["crossing"], r["crossing_met"], r["matched"]), (2, 1, 3))
        self.assertEqual((r["violated_met"], r["one_order_met"]), (1, True))
        self.assertEqual(r["right_by_chance"], 0.5)

    def test_two_versions_on_random_ownership_lists(self):
        rng = random.Random(17)
        for n in range(60):
            text = "\n".join(f"{p} @{rng.randrange(4)}" for p in
                             (rng.choice(gates.PATTERNS) for _ in range(rng.randint(1, 14))))
            files = sorted({"/".join(rng.choice(gates.NAMES) for _ in range(rng.randint(1, 3)))
                            for _ in range(20)})
            self.assertEqual(shape.table_row(owned(text, files=files)),
                             plain.owned_row(text, files), text)

    def random_wall(self, rng: random.Random) -> str:
        asks = ("-s 10.0.0.0/8", "-s 10.1.0.0/16", "! -s 10.1.2.0/24", "-p tcp", "-p udp",
                "-i eth0", "-i eth+", "! -i eth1", "-p tcp --dport 22", "-p tcp --dport 20:30",
                "-m state --state NEW", "-m state --state NEW,RELATED", "-m limit --limit 5/s")

        def rule(chain: str, targets: tuple[str, ...]) -> str:
            return " ".join((f"-A {chain}", *rng.sample(asks, rng.randint(0, 3)),
                             f"-j {rng.choice(targets)}"))
        return table(*(rule("web", ("ACCEPT", "DROP", "LOG")) for _ in range(3)),
                     *(rule("INPUT", ("ACCEPT", "DROP", "REJECT", "web")) for _ in range(6)),
                     *(rule("OUTPUT", ("ACCEPT", "DROP")) for _ in range(4)),
                     more=":web - [0:0]\n", policy=rng.choice(("ACCEPT", "DROP")))

    def test_two_versions_on_random_firewalls(self):
        rng = random.Random(17)
        for _ in range(80):
            text = self.random_wall(rng)
            got = shape.read(material.firewall("made up", walls.read(text)))
            self.assertEqual(shape.table_row({"contested": None} | got), plain.wall_row(text), text)

    def test_the_packets_follow_the_list(self):
        rng = random.Random(17)
        for k in range(6):
            sent, met, wrong = gates.packets(f"made up {k}", self.random_wall(rng))
            self.assertEqual((sent, wrong), (2 * plan.PACKETS, []))
            self.assertGreater(met, 0)

    def test_the_packets_catch_a_reader_that_claims_too_much(self):
        text = self.random_wall(random.Random(1))
        for name in ("inside", "apart"):
            with mock.patch.object(walls, name, return_value=True), \
                    mock.patch.object(walls, "tidy", side_effect=lambda x: tuple(x)):
                self.assertTrue(gates.packets("made up", text)[2], name)


class TestTheAbstractForm(unittest.TestCase):

    def test_whole_after_its_round_trip(self):
        some = [material.ownership("made/up", "* @a\n/x/ @b\n*.md @c", ["x/y.md"]),
                material.firewall("w", walls.read(table("-A INPUT -p tcp -j ACCEPT")))]
        raw = material.packed(some, what="two lists")
        self.assertEqual(material.unpacked(raw), some)
        self.assertEqual(raw, material.packed(some, what="two lists"))

    def test_the_runs_of_a_row(self):
        met = material.related([0, 1, 1, 1, 0, 1], material.every(6), lambda i, j: False,
                               lambda i, j: i == 0)
        self.assertEqual(met["crosses"], [[0, 1, 3, 5, 1]])
        self.assertEqual(shape.Chain.masks(met["crosses"]), {0: 0b101110})

    def test_it_names_no_owner(self):
        said = json.dumps(material.ownership("made/up", "* @someone\n/x/ @other", ["x/y"]))
        self.assertNotIn("someone", said)
        self.assertNotIn("x/", said)

    def modules(self, name: str) -> set[str]:
        out = set()
        for node in ast.walk(ast.parse((REPO / "real_lists" / name).read_text())):
            if isinstance(node, ast.Import):
                out |= {a.name for a in node.names}
            elif isinstance(node, ast.ImportFrom):
                out |= {"." * node.level + (node.module or "")} | (
                    {"." + a.name for a in node.names} if node.level else set())
        return out

    def test_the_statistics_import_no_reader_and_the_plain_version_nothing(self):
        self.assertEqual({m for m in self.modules("shape.py") if m.startswith(".")},
                         {".", ".plan"})
        plain_ones = self.modules("plain.py")
        self.assertFalse({m for m in plain_ones if m.startswith(".") or "real_lists" in m})
        self.assertFalse(plain_ones & {"harness", "rung2", "reuse", "edges"})


class TestTheChecks(unittest.TestCase):

    def test_the_hidden_policy(self):
        reads = [gates.from_the_form(material.hidden(s)) for s in ("space", "arrivals")]
        self.assertEqual(gates.hidden_faults(reads), [])
        self.assertEqual((reads[0]["files"], reads[1]["files"]), (134_400, 2_000))
        # over every point, FINDINGS_DEFAULT_RULE.md's figure for the true rank
        for r, want in zip(reads, (0.3458, 0.6880)):
            alone = r["files"] - r["contested"]
            self.assertAlmostEqual((r["right_by_counts"] + alone) / r["files"], want, places=4)
        moved = [{**reads[0], "crossing": 198}, reads[1]]
        self.assertEqual(len(gates.hidden_faults(moved)), 1)

    def test_a_cell_moved_is_caught_in_either_version(self):
        good = {n: tuple(row) for n, row in plan.DEVELOPMENT.items()}
        with mock.patch.object(gates, "hidden_faults", return_value=[]):
            self.assertTrue(gates.gate_statistics(good, good, [])["passes"])
            name = "grafana/grafana"
            bad = {**good, name: (*good[name][:2], 2, *good[name][3:])}
            for rows, plains in ((bad, good), (good, bad)):
                got = gates.gate_statistics(rows, plains, [])
                self.assertEqual(len(got["problems"]), 1)
                self.assertIn("overruled: 2, not 4", got["problems"][0])
            self.assertFalse(gates.gate_statistics({}, None, [])["passes"])

    def test_a_list_opened_for_drafting_is_caught(self):
        population = {"ownership": [["other/x"], ["Elastic/beats"], ["grafana/loki"]],
                      "firewalls": [["config_vsrv"], ["config_home_router"]]}
        self.assertEqual(gates.spent(population, list(plan.DEVELOPMENT)),
                         ["Elastic/beats", "grafana/loki", "config_home_router"])

    def test_the_readers_gate(self):
        sent = [(1, 1, [])] * plan.SIZES["firewalls"]["sources"]
        self.assertTrue(gates.gate_readers(plan.FIXTURE, (1, []), sent)["passes"])
        self.assertTrue(gates.gate_readers(None, (1, []), None)["passes"])
        for case in ((plan.FIXTURE | {"but": []}, (1, []), sent), (plan.FIXTURE, (1, ["x"]), sent),
                     (plan.FIXTURE, (1, []), sent[1:]), (plan.FIXTURE, (1, []),
                                                         [(1, 1, ["part"]), *sent[1:]])):
            self.assertFalse(gates.gate_readers(*case)["passes"])

    def test_a_red_suite_or_a_missing_population_stops_the_stage(self):
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(plan, "POPULATION_PATH", Path(d) / "none.json"):
            g, _ = gates.gate_material({"ran": True, "passes": True}, texts=False)
        self.assertFalse(g["passes"])
        sizes = {k: dict(v) for k, v in plan.SIZES.items()}
        with mock.patch.object(material, "population",
                               return_value=({"ownership": [], "firewalls": []}, sizes)):
            g, _ = gates.gate_material({"ran": True, "passes": False}, texts=True)
        self.assertIn("the suite is not green", g["problems"])
        self.assertEqual(len(g["problems"]), 3)        # and neither digest is §7's

    def test_a_failed_check_writes_nothing(self):
        bad = {"passes": False, "what": "", "problems": ["x"], "suite": {}, "texts": True}
        ok = {"passes": True, "what": "", "problems": [], "pattern_pairs": 0, "packets": 0,
              "sources": 0, "packets_meeting_two_rules": 0, "lists": 0,
              "read_by_the_plain_version": 0, "found": 1, "unsigned": 0}
        with mock.patch.object(plan, "refuse_unsigned", return_value=ok), \
                mock.patch.object(gates, "run_all",
                                  return_value=gates.Checks(bad, ok, ok, ok, {"seconds": 0})), \
                mock.patch.object(score, "forms") as forms, mock.patch("builtins.print"), \
                self.assertRaisesRegex(SystemExit, "blocking check failed"):
            score.main([])
        forms.assert_not_called()


class TestTheRows(unittest.TestCase):

    def firewalls(self, n: int, of: int, **has) -> list[dict]:
        got = {"pairs": 253, "crossing": 199} | has
        return ([a_read("firewall", **got)] * n
                + [a_read("firewall", pairs=253, crossing=198)] * (of - n))

    def test_which_lists_enter_and_which_have_it(self):
        for name, enters, out, has, lacks in (
                ("RE-a", {"pairs": 1}, {"pairs": 0}, {"pairs": 253, "crossing": 199},
                 {"pairs": 253, "crossing": 198}),
                ("RE-d", {"pairs": 1}, {"pairs": 0}, {"pairs": 1, "violated": 1}, {"pairs": 1}),
                ("RE-e", {"contested": 20}, {"contested": 19},
                 {"contested": 20, "right_by_counts": 19}, {"contested": 20,
                                                            "right_by_counts": 18}),
                ("RE-e", {"contested": 20}, {"contested": 900, "truncated": True},
                 {"contested": 40, "right_by_counts": 38}, {"contested": 40,
                                                            "right_by_counts": 37}),
                ("RE-g", {"crossing": 4}, {"crossing": 3}, {"one_order": True},
                 {"one_order": False}),
                ("RE-h", {"overruled": 1}, {"overruled": 0}, {"nested": 1}, {"overruled": 1})):
            row = score.ROWS[name]
            self.assertTrue(row.enters(a_read(**enters)), name)
            self.assertFalse(row.enters(a_read(**out)), name)
            self.assertTrue(row.has(a_read(**has)), name)
            self.assertFalse(row.has(a_read(**lacks)), name)
        self.assertTrue(score.ROWS["RE-h"].enters(a_read(nested=1)))
        self.assertEqual({n for n, r in score.ROWS.items() if r.family == "firewall"},
                         {"RE-a", "RE-c", "RE-f"})

    def test_a_tie_holds_and_is_thin(self):
        r = score.adjudicated("RE-a", self.firewalls(2, 20))
        self.assertEqual((r["holds"], r["thin"], r["value"]["lists"], r["value"]["of"]),
                         (True, True, 2, 20))
        self.assertEqual(r["value"]["decimal"], 0.1)
        self.assertFalse(score.adjudicated("RE-a", self.firewalls(3, 20))["holds"])

    def test_thin_both_ways(self):
        for n, of, holds, thin in ((0, 20, True, False), (3, 30, True, True), (4, 30, False, False),
                                   (3, 29, False, True), (1, 30, True, False)):
            r = score.adjudicated("RE-a", self.firewalls(n, of))
            self.assertEqual((r["holds"], r["thin"]), (holds, thin), (n, of))

    def test_fewer_than_ten_lists_are_not_adjudicated(self):
        r = score.adjudicated("RE-a", self.firewalls(0, 9))
        self.assertNotIn("holds", r)
        self.assertEqual(PT.verdict(r), PT.NONE)
        self.assertEqual(PT.verdict(score.adjudicated("RE-a", self.firewalls(0, 10))), PT.HOLDS)
        self.assertEqual(PT.verdict(score.adjudicated("RE-a", self.firewalls(9, 10))),
                         PT.REFUTED)

    def some(self) -> list[dict]:
        rng = random.Random(9)
        out = []
        for k in range(12):
            text = "\n".join(f"{p} @{rng.randrange(3)}" for p in
                             (rng.choice(gates.PATTERNS) for _ in range(rng.randint(2, 9))))
            files = ["/".join(rng.choice(gates.NAMES) for _ in range(3)) for _ in range(30)]
            out.append(material.ownership(f"made/up{k}", text, files))
        make = TestTheStatistics.random_wall
        out += [material.firewall(name, walls.read(make(None, rng))) for name in
                (*plan.LABORATORY[:6], *(f"w{k}" for k in range(5)))]
        return out

    def test_the_stage_from_the_committed_form_alone(self):
        """A clone without the texts: nothing but the committed lists is read,
        and what is written is read back as the prose test does."""
        lists = self.some()
        ok = {"passes": True, "what": "", "problems": [], "pattern_pairs": 0, "packets": None,
              "sources": None, "packets_meeting_two_rules": None, "lists": 0, "suite": {},
              "read_by_the_plain_version": 0, "found": 1, "unsigned": 0, "texts": False}
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            (out / "lists.json.gz").write_bytes(material.packed(lists))
            sizes = {"ownership": {"lists": 11}, "firewalls": {"lists": 11}}
            with mock.patch.multiple(plan, OUT=out, SCORE_PATH=out / "score.json",
                                     LISTS_PATH=out / "lists.json.gz", SIZES=sizes,
                                     DEVELOPMENT={"made/up0": ()}), \
                    mock.patch.object(material.committed, "__defaults__",
                                      (out / "lists.json.gz",)), \
                    mock.patch.object(plan, "refuse_unsigned", return_value=ok), \
                    mock.patch.object(material, "owned", side_effect=AssertionError), \
                    mock.patch.object(gates, "run_all",
                                      return_value=gates.Checks(ok, ok, ok, ok, {"seconds": 0})), \
                    mock.patch("builtins.print"):
                self.assertEqual(score.main([]), 0)
                self.assertEqual({p.name for p in out.iterdir()}, {"lists.json.gz", "score.json"})
                got = json.loads((out / "score.json").read_text())
        self.assertEqual(set(got["rows"]), {f"RE-{x}" for x in "abcdefghi"})
        self.assertEqual(PT.verdict(got["rows"]["RE-i"]), PT.REPORTED)
        self.assertEqual((len(got["held_out"]), len(got["development"])), (22, 1))
        self.assertEqual({len(r) for r in got["held_out"]}, {len(got["columns"])})
        self.assertIsNone(got["read_twice"])
        self.assertIn("_env", got)
        first = dict(zip(got["columns"], got["development"][0]))
        want = shape.read(lists[0])
        self.assertEqual(first, {k: want.get(k) for k in score.COLUMNS})

    def test_the_readings(self):
        reads = [shape.read(x) for x in self.some()]
        got = score.readings(reads, reads[:2], [])
        self.assertEqual(set(got), {
            "distributions", "priorities", "carriers", "by_files", "other_counts", "beside_RE-e",
            "beside_RE-f_and_RE-g", "beside_RE-h", "by_length", "without", "development",
            "the_hidden_policy"})
        json.dumps(got)
        self.assertEqual(got["without"]["the laboratory's"]["RE-c"]["of"],
                         sum(r["pairs"] > 0 for r in reads if r["name"].startswith("w")))
        self.assertEqual(got["priorities"]["ownership"]["crossing"]["in_all"],
                         sum(r["crossing"] for r in reads if r["family"] == "ownership"))
        for r in reads:                                # what §6.6 says of ownership lists
            if r["family"] == "ownership":
                self.assertEqual(r["crossing"], r["crossing_with_a_loose_rule"])
        halves = got["by_length"]["ownership"].values()
        self.assertEqual(sum(h["RE-d"]["of"] for h in halves),
                         sum(r["pairs"] > 0 for r in reads if r["family"] == "ownership"))

    def test_the_second_reading_names_where_the_two_part(self):
        reads = [shape.read(x) for x in self.some()[:3]]
        rows = {r["name"]: shape.table_row(r) for r in reads}
        a, b, c = rows
        got = score.read_twice(reads, {a: rows[a], b: None, c: (0, *rows[c][1:])})
        self.assertEqual((got["agree"], got["not_read_by_the_plain_version"], list(got["part"])),
                         (1, [b], [c]))


if __name__ == "__main__":
    unittest.main()
