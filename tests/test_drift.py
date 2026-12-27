"""
PLAN_DRIFT.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, §1's counts and §7's digests, so that moving one after a
    figure exists is visible in a diff; and that the family, the channel and what
    a notice weighs are the closed plans', imported.
  * The gate: it reads every signature line, and the stage exits on an unsigned
    plan before it measures, builds or writes anything.
  * What a run has heard, held to a plain list of it while it forgets.
  * The loop on lists of a few rules: a second notice at a ticket, an old answer
    that holds an edit back until it is forgotten, and a log that does; and, on
    seeded random lists, that it is `edit/editor.py`'s and `selfcheck/check.py`'s
    where nothing changes, and a fresh rung 2 engine's where it does.
  * The material: the names of the policies, what a change is and what it is
    not, what each reviewer says, what a run is scored against, the old answers.
  * What is read of a run, and that each thing that must hold is caught when it
    does not.
  * The checks: that none of their runs is on one of the twenty new policies, and
    `drift/loop.py` naming no truth.
  * The verdicts at their edges, the thin label both ways, and the record's rows
    as `tests/test_prose_tables.py` reads them.

**No test here runs an arm on one of the twenty new policies, none pins a figure
of the plan, and none says whether the plan is signed.**
"""

from __future__ import annotations

import ast
import json
import random
import re
import statistics
import tempfile
import unittest
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from drift import gates, loop, material, plan, runs, score
from drift.loop import How
from drift.material import Cell
from drift.runs import Measured, Side
from edit import editor
from edit import gates as EG
from edit import material as M
from edit import plan as EP
from edit import runs as ER
from edit.lists import QUEUE, WHOLE, Rule, queue_at
from harness.domain import ACTIONS, ATTRIBUTES, DOMAINS
from selfcheck import check as SK
from selfcheck import plan as SP
from selfcheck.check import Price, Told
from tests import test_prose_tables as PT
from tests.test_edit import channel, random_rules, rule, ticket

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
T1, T2, T3, BIL, SEC, AM, ONC, SELF = ACTIONS
THREE = Price(3, 1)
SPENT = "edit/0"


def play(rules, ch, how=How(), marks=()):
    return loop.run(M.points(), rules, ch, how, marks)


def random_channel(rng, tickets=6, arrivals=24, reported=0.5, changes_at=None):
    """A few tickets that come back often, some in silence. From `changes_at` on
    the reviewer names another queue at half of them."""
    some = [tuple(1 << rng.randrange(len(DOMAINS[a])) for a in ATTRIBUTES)
            for _ in range(tickets)]
    says = {t: rng.choice(ACTIONS) for t in some}
    later = {t: rng.choice(ACTIONS) if n % 2 else says[t] for n, t in enumerate(some)}
    heard = [rng.choice(some) for _ in range(arrivals)]
    return editor.Channel(
        tuple(heard), tuple((says if changes_at is None or j < changes_at else later)[t]
                            for j, t in enumerate(heard)),
        tuple(rng.random() < reported for _ in heard))


def random_starts(n, name, **more):
    for i in range(n):
        rng = random.Random(f"tests/test_drift/{name}/{i}")
        yield random_rules(rng, rng.randint(4, 8), least=1), random_channel(rng, **more)


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual(str(plan.PLAN), "PLAN_DRIFT.md")
        self.assertEqual(str(plan.SCORE_PATH), "results_drift/score.json")
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_material(self):
        self.assertEqual((plan.POLICIES, plan.DAMAGES, plan.READINGS), (20, 6, 3))
        for name in ("KINDS", "RHO", "STEPS", "LEAST_GAP", "DRAWS", "COVERAGE", "N"):
            self.assertIs(getattr(plan, name), getattr(EP, name), name)
        self.assertEqual(plan.KINDS, ("out", "cut", "wide", "queue", "moved"))
        self.assertEqual((plan.N, plan.COVERAGE), (2000, F(1, 2)))
        self.assertEqual(plan.STARTS, ("six", "right"))

    def test_the_seeds(self):
        self.assertEqual(plan.POLICY_SEED, "PLAN_DRIFT/policy/{i}")
        self.assertEqual(plan.DAMAGE_SEED, "PLAN_DRIFT/damage/{who}/{level}")
        self.assertEqual(plan.CHANGE_SEED, "PLAN_DRIFT/change/{i}/{kind}")
        self.assertEqual(plan.MISREAD_SEED, "PLAN_DRIFT/misread/{i}")
        self.assertEqual(plan.SCATTER_SEED, "PLAN_DRIFT/scatter/{i}/{n}")

    def test_the_change_the_misreading_and_the_forgetting(self):
        self.assertEqual((plan.CHANGE, plan.WINDOW), (1000, 500))
        self.assertEqual(plan.CHANGED, (F(1, 20), F(1, 4)))
        self.assertEqual(plan.MISREAD, (F(1, 100), F(1, 20)))

    def test_the_check_is_plan_selfchecks(self):
        self.assertEqual((plan.AT_DECIDED, plan.AT_UNDECIDED), (3, 1))
        self.assertEqual((plan.AT_DECIDED, plan.AT_UNDECIDED), (SP.AT_DECIDED, SP.AT_UNDECIDED))
        self.assertEqual(runs.CHECK, THREE)

    def test_the_arms(self):
        self.assertEqual(plan.ARMS, ("told", "no_memory", "forgets", "window", "checked",
                                     "checked_forgets", "checked_window", "table"))
        self.assertEqual(tuple(runs.HOW), plan.ARMS)
        self.assertEqual(runs.HOW, {
            "told": How(True, True, None, None, None),
            "no_memory": How(True, False, None, None, None),
            "forgets": How(True, True, None, 1000, None),
            "window": How(True, True, None, None, 500),
            "checked": How(True, True, THREE, None, None),
            "checked_forgets": How(True, True, THREE, 1000, None),
            "checked_window": How(True, True, THREE, None, 500),
            "table": How(False, True, None, None, None)})
        err = ("told", "no_memory", "checked", "table")
        self.assertEqual(plan.PLAYED, {
            "change": plan.ARMS, "misread": err, "scatter": err,
            "steady": ("told", "window", "checked", "checked_window", "table")})

    def test_the_lines(self):
        self.assertEqual(plan.LINES, {
            "DR-a": F(9, 10), "DR-b": F(1, 100), "DR-c": F(1, 100), "DR-d": F(1, 100),
            "DR-e": F(9, 10), "DR-f": F(1, 100), "DR-g": F(9, 10), "DR-h": F(1, 100),
            "DR-i": F(1, 100)})
        self.assertEqual(score.CONTRASTS, {
            "DR-b": ("six", "told", "no_memory"), "DR-c": ("six", "forgets", "told"),
            "DR-d": ("six", "window", "told"), "DR-h": ("right", "checked_forgets", "checked"),
            "DR-i": ("right", "checked_window", "checked")})
        self.assertEqual(score.WITH_AN_OLD_ANSWER, ("DR-c", "DR-d"))

    def test_the_digests_and_the_counts_are_the_plans(self):
        self.assertEqual({k: v[:16] for k, v in plan.DIGESTS.items()}, {
            "policies": "646238721fc66fcd", "bases": "9bcb7689f37b6e16",
            "changes": "e37950622d5e6ad5", "misreadings": "cbfdf6a591909762",
            "scattered": "a1bd000315eb30aa"})
        self.assertEqual(plan.REHEARSED_R1_SHA[:16], "b9fdf3f487848e13")
        self.assertEqual(plan.REHEARSED_SHA[:16], "27a8a378492f4c36")
        text = re.sub(r"\s+", " ", (REPO / plan.PLAN).read_text())
        for sha in (*plan.DIGESTS.values(), plan.REHEARSED_R1_SHA, plan.REHEARSED_SHA):
            self.assertIn(sha, text)
        for kind, row in plan.COUNTED["changes"].items():
            self.assertIn(row, text, kind)
        for name, x in plan.COUNTED.items():
            if isinstance(x, str):
                self.assertIn(x, text, name)
        self.assertEqual((plan.COUNTED["changes_that_close_the_gap"],
                          plan.COUNTED["changes_with_no_old_answer"],
                          plan.COUNTED["policies_with_none"]), (8, 52, [4, 6]))
        for said in ("In 8 of the 100 the change brings", "In 52 of the 100 changes",
                     "policies 4 and 6 have none"):
            self.assertIn(said, text)


class TestTheGateCountsEverySignature(unittest.TestCase):

    BLANK = "**Signed by Sergi: ______________________ (date: __________)**\n"
    SIGNED = "**Signed by Sergi: Sergi (date: 2027-01-01)**\n"

    def gate(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "PLAN.md"
            p.write_text(text)
            return plan.gate_signature(p)

    def test_no_plan_no_pass(self):
        self.assertFalse(plan.gate_signature(Path("no such plan.md"))["passes"])
        self.assertFalse(self.gate("nothing here\n")["passes"])

    def test_every_line_counts(self):
        self.assertFalse(self.gate(self.BLANK)["passes"])
        self.assertTrue(self.gate(self.SIGNED)["passes"])
        got = self.gate(self.SIGNED + "\n" + self.BLANK)
        self.assertEqual((got["passes"], got["found"], got["unsigned"]), (False, 2, 1))

    def test_refuse_unsigned_exits(self):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED):
            with self.assertRaises(SystemExit) as e:
                plan.refuse_unsigned("this")
        self.assertIn("REFUSED: this while PLAN_DRIFT.md is unsigned", str(e.exception))

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature(REPO / plan.PLAN)["found"], 1)


class TestWhatARunHasHeard(unittest.TestCase):

    def test_it_counts_as_a_plain_list_does_while_it_forgets(self):
        """Passes and notices at a few tickets, the same ones over and over, under
        a window, and emptied once. `gates.plainly` never drops anything."""
        pts, rng = M.points(), random.Random("tests/test_drift/heard")
        some = [tuple(1 << rng.randrange(len(DOMAINS[a])) for a in ATTRIBUTES)
                for _ in range(12)]
        lists = [pts.decide(random_rules(rng, 6)) for _ in range(3)]
        heard, since, most = gates.Listening(), 0, 0
        for j in range(900):
            if j == 400:
                heard.empty()
                since = 400
            if j >= 600:
                heard.forget(j - 90)
                since = j - 89
            t, q = rng.choice(some), rng.choice(ACTIONS[:3])
            if rng.random() < 0.2:
                heard.noticed(j, t, pts.mask(t), q, rng.random() < 0.5)
            else:
                heard.passed(j, pts.mask(t), q)
            if j % 60 == 59:
                for d in lists:
                    got = heard.reads(d)
                    self.assertEqual(got, gates.plainly(heard.all, since, d), j)
                    most = max(most, got.passes)
        self.assertGreater(most, 20)
        self.assertEqual(len(heard.all), 900)

    def test_a_second_notice_takes_the_firsts_place(self):
        heard, t = loop.Heard(), ticket()
        bit = M.points().mask(t)
        heard.noticed(3, t, bit, BIL, True)
        heard.noticed(8, t, bit, AM, False)
        allowed = heard.allowed()
        self.assertEqual((allowed[QUEUE[BIL]], allowed[QUEUE[AM]]), (0, bit))
        d = M.points().decide((rule(AM),))
        self.assertEqual(heard.reads(d), Told(0, 0, 1))
        heard.forget(3)
        self.assertEqual(heard.reads(d), Told(0, 0, 1))
        heard.forget(8)
        self.assertEqual((heard.reads(d), heard.allowed()), (Told(0, 0, 0), [0] * 8))

    def test_a_log_that_counts_wrong_is_told_apart(self):
        with mock.patch.object(loop.Heard, "forget"):
            n, bad = gates.listened_faults(*gates.LISTENED[0])
        self.assertTrue(n and bad)


class TestASecondNoticeAtATicket(unittest.TestCase):
    """`T1` holds everything, so a ticket it wins can only get a row."""

    RULES = (rule(BIL, product="billing"), rule(T1))
    HERE = ticket(product="billing")

    def test_a_new_row_goes_above_the_old_one_and_decides(self):
        ch = channel((self.HERE, T1), (self.HERE, T1), (self.HERE, SEC), (self.HERE, SEC))
        got = play(self.RULES, ch)
        self.assertEqual([(s.arrival, s.decided, s.did) for s in got.steps],
                         [(0, BIL, "row"), (2, T1, "row")])
        self.assertEqual(got.rules, (Rule(self.HERE, SEC), Rule(self.HERE, T1), *self.RULES))
        self.assertEqual(got.served, [BIL, T1, T1, SEC])
        self.assertEqual(ER.in_engine(got.rules), got.final[:3])
        self.assertEqual(loop.last_notices(ch, got.steps, 0), {self.HERE: SEC})
        self.assertEqual(loop.last_notices(ch, got.steps, 3), {})

    def test_the_tickets_rows_alone_are_plan_edits_table(self):
        """`edit/editor.py`'s keeps one row a ticket, and this loop both. They
        decide the same."""
        for rules, ch in random_starts(12, "table", changes_at=12):
            a, b = editor.table(M.points(), rules, ch), play(rules, ch, How(edits=False))
            self.assertEqual((a.served, a.final[:3], [s.arrival for s in a.steps]),
                             (b.served, b.final[:3], [s.arrival for s in b.steps]))


class TestAnOldAnswerHoldsAnEditBack(unittest.TestCase):
    """Two rules that cross. The first ticket is reported as the lower one's, which
    goes above. Then another ticket of both is reported as the other's."""

    RULES = (rule(BIL, product="api"), rule(AM, customer_tier="enterprise"), rule(T1))
    BOTH = [ticket(product="api", customer_tier="enterprise", severity=s) for s in (1, 2)]

    def ends(self, how, between=0):
        idle = [(ticket(product="mobile"), T1)] * between
        got = play(self.RULES, channel((self.BOTH[0], AM), *idle, (self.BOTH[1], BIL)), how)
        self.assertEqual(got.steps[0].did, "edit")
        return got.steps[1].did, queue_at(got.final, M.points().mask(self.BOTH[0]))

    def test_remembered_it_leaves_a_row(self):
        self.assertEqual(self.ends(How()), ("row", AM))

    def test_forgotten_the_edit_goes_in_and_undoes_the_first(self):
        self.assertEqual(self.ends(How(remembers=False)), ("edit", BIL))
        self.assertEqual(self.ends(How(empties_at=1)), ("edit", BIL))
        self.assertEqual(self.ends(How(window=1)), ("edit", BIL))

    def test_when_each_forgets(self):
        self.assertEqual(self.ends(How(empties_at=2)), ("row", AM))        # too late
        self.assertEqual(self.ends(How(empties_at=0)), ("row", AM))        # too early
        self.assertEqual(self.ends(How(window=2)), ("row", AM))
        self.assertEqual(self.ends(How(window=2), between=1), ("edit", BIL))

    def test_forgetting_leaves_the_list_as_it_was(self):
        """Everything done stays; only what was heard goes."""
        ch = channel((self.BOTH[0], AM), (ticket(product="mobile"), T1))
        got = play(self.RULES, ch, How(empties_at=1), marks=(0, 1))
        self.assertEqual(got.rules, (self.RULES[1], self.RULES[0], self.RULES[2]))
        self.assertEqual(got.stood[0], M.points().decide(self.RULES))
        self.assertEqual(got.stood[1], got.final)


class TestALogHoldsAnEditBack(unittest.TestCase):
    """As in `tests/test_selfcheck.py`: `BIL` widened to the api takes from `T1`
    what it had decided there in silence, and one notice pays for three."""

    RULES = (rule(BIL, product="billing"), rule(T1))
    LIKE = [ticket(product="api", severity=s) for s in (1, 2, 3, 4)]

    def did(self, how):
        ch = channel(*[(t, T1) for t in self.LIKE],
                     (ticket(product="api", prior_tickets_30d=5), BIL))
        step, = play(self.RULES, ch, how).steps
        return step.did, step.refused

    def test_four_silent_passes_leave_a_row(self):
        self.assertEqual(self.did(How(price=THREE))[0], "row")
        self.assertGreater(self.did(How(price=THREE))[1], 0)
        self.assertEqual(self.did(How()), ("edit", 0))

    def test_an_emptied_log_lets_the_edit_in(self):
        self.assertEqual(self.did(How(price=THREE, empties_at=4)), ("edit", 0))
        self.assertEqual(self.did(How(price=THREE, empties_at=1)), ("edit", 0))   # three left
        self.assertEqual(self.did(How(price=THREE, empties_at=0))[0], "row")

    def test_a_window_forgets_one_pass_and_that_is_enough(self):
        self.assertEqual(self.did(How(price=THREE, window=4)), ("edit", 0))
        self.assertEqual(self.did(How(price=THREE, window=5))[0], "row")


class TestTheLoopIsTheClosedOnes(unittest.TestCase):

    def test_where_nothing_changes(self):
        seen, pts = Counter(), M.points()
        for rules, ch in random_starts(25, "closed"):
            for arm, how in (("told", How()), ("no_memory", How(remembers=False))):
                a, b = editor.run(pts, rules, ch, editor.PARTS[arm]), play(rules, ch, how)
                self.assertEqual((a.rules, a.served, a.final[:3]),
                                 (b.rules, b.served, b.final[:3]), arm)
                self.assertEqual([(s.arrival, s.decided, s.did) for s in a.steps],
                                 [s[:3] for s in b.steps])
                seen.update(s.did for s in b.steps)
            a, b = SK.run(pts, rules, ch, THREE), play(rules, ch, How(price=THREE))
            self.assertEqual((a.run.rules, a.run.served, a.counts.refused),
                             (b.rules, b.served, sum(s.refused for s in b.steps)))
            seen["refused"] += a.counts.refused
        self.assertTrue(all(seen[x] for x in ("edit", "row", "refused")), seen)

    def test_where_the_reviewer_changes_every_list_is_the_engines(self):
        seen, pts = Counter(), M.points()
        ways = {"told": How(), "forgets": How(empties_at=12), "window": How(window=6),
                "checked": How(price=THREE), "checked_forgets": How(price=THREE, empties_at=12)}
        for rules, ch in random_starts(8, "changes", changes_at=12, reported=0.8):
            for name, how in ways.items():
                got = play(rules, ch, how)
                self.assertEqual(ER.in_engine(got.rules), got.final[:3], name)
                since = 24 - how.window if how.window else how.empties_at or 0
                for t, q in loop.last_notices(ch, got.steps, since).items():
                    self.assertEqual(queue_at(got.final, pts.mask(t)), q, name)
                seen[name] += len(got.steps) - len({ch.arrivals[s.arrival] for s in got.steps})
        self.assertTrue(seen["told"], "no ticket was ever noticed twice")


class TestTheMaterial(unittest.TestCase):
    """Read on `PLAN_EDIT.md`'s first policy, which the rehearsal spent."""

    def setUp(self):
        self.p, self.d = material.policy(SPENT), material.drawn(SPENT)

    def test_the_names(self):
        self.assertEqual(material.new_policies(), list(range(20)))
        self.assertEqual(material.spent_policies()[7], "edit/7")
        self.assertEqual([material.index(w) for w in (7, "edit/7")], [7, 7])
        self.assertIs(self.p, M.policy(0))
        self.assertIs(material.base(SPENT), M.base(0, 6))
        self.assertNotEqual(material.policy(0).rules, self.p.rules)
        for bad in (20, "edit/20"):
            with self.assertRaises(ValueError):
                material.policy(bad)
        with self.assertRaises(ValueError):
            material.start(SPENT, "wrong")

    def test_a_new_base_has_six_damages_of_this_plans(self):
        b = material.base(3)
        self.assertEqual((len(b.damages), b.who, b.level), (6, 3, 6))
        self.assertEqual(M.points().decide(material.policy(3).rules)[:3],
                         (material.policy(3).truth, 0, 0))

    def test_a_change_is_one_rule_and_never_the_last(self):
        t = M.traffic()
        for kind, way in self.d.changes.items():
            with self.subTest(kind):
                self.assertNotEqual(way.rule, self.p.names[-1])
                self.assertEqual(way.rules[-1], self.p.rules[-1])
                had = self.p.rules[self.p.names.index(way.rule)]
                gone = Counter(self.p.rules) - Counter(way.rules)
                new = Counter(way.rules) - Counter(self.p.rules)
                self.assertEqual(sum(gone.values()), 0 if kind == "moved" else 1)
                self.assertEqual(sum(new.values()), 0 if kind in ("moved", "out") else 1)
                if kind != "moved":
                    self.assertEqual(list(gone), [had])
                if kind == "queue":
                    self.assertEqual(next(iter(new)).box, had.box)
                truth = material.changed(SPENT, kind)
                moved = 1 - t.share(material.agreed(truth, self.p.truth))
                self.assertEqual(moved, F(way.moves, t.total))
                self.assertTrue(F(1, 20) <= moved <= F(1, 4))
                self.assertEqual(sum(m.bit_count() for m in truth), M.points().n)

    def test_the_ways_are_the_ones_inside_the_bounds(self):
        some = material.ways(SPENT, "queue", plan.MISREAD)
        self.assertEqual({len(w.rules) for w in some}, {len(self.p.rules)})
        self.assertTrue(all(F(1, 100) <= F(w.moves, M.traffic().total) <= F(1, 20)
                            for w in some))
        self.assertEqual(self.d.many["queue"],
                         len(material.ways(SPENT, "queue", plan.CHANGED)))
        self.assertEqual(self.d.misreadings, tuple(
            random.Random("PLAN_DRIFT/misread/0").sample(some, 3)))
        every = material.ways(SPENT, "out", (F(0), F(1)))
        self.assertLessEqual({w.rule for w in every}, set(self.p.names[:-1]))

    def test_what_is_said_and_what_is_right(self):
        then = material.labels(self.p.truth)
        self.assertEqual(then, M.labels(self.p))
        c = Cell("change", SPENT, "six", "queue")
        now = material.labels(material.changed(SPENT, "queue"))
        self.assertEqual(material.real(c), then[:1000] + now[1000:])
        self.assertEqual(material.says(c), material.real(c))
        self.assertEqual(material.scored(c), material.changed(SPENT, "queue"))
        for what in ("misread", "scatter", "steady"):
            c = Cell(what, SPENT, "six", None if what == "steady" else 1)
            self.assertEqual((material.real(c), material.scored(c)), (then, self.p.truth))
        self.assertEqual(material.says(c), then)
        c = Cell("misread", SPENT, "six", 1)
        self.assertEqual(material.says(c), material.labels(material.misread(SPENT, 1)))
        self.assertEqual(material.hears(c, 2).reports, M.reports(2))

    def test_scattered_errors_fall_at_as_many_arrivals(self):
        then = material.labels(self.p.truth)
        for n in range(3):
            says = material.scattered(SPENT, n)
            self.assertEqual(gates.named_otherwise(SPENT, says),
                             gates.named_otherwise(SPENT, material.labels(
                                 material.misread(SPENT, n))))
            held = {}
            for t, q in zip(M.arrivals(), says):
                self.assertEqual(held.setdefault(t, q), q)      # one belief a ticket
        self.assertGreater(len({a for a, b in zip(says, then) if a != b}), 1)

    def test_where_the_change_or_the_error_lies(self):
        pts = M.points()
        there = material.touched(Cell("change", SPENT, "right", "cut"))
        self.assertEqual(M.traffic().of(there), self.d.changes["cut"].moves)
        self.assertEqual(material.touched(Cell("steady", SPENT, "six", None)), 0)
        c = Cell("scatter", SPENT, "six", 0)
        wrong = {t for t, a, b in zip(M.arrivals(), material.says(c), material.real(c)) if a != b}
        self.assertEqual(material.touched(c).bit_count(), len(wrong))
        self.assertTrue(all(material.touched(c) & pts.mask(t) for t in wrong))

    def test_the_old_answers_the_long_way(self):
        pts = M.points()
        for kind in plan.KINDS:
            d = pts.decide(material.base(SPENT).rules)
            now, want = material.changed(SPENT, kind), []
            for k in (1, 2, 3):
                old, reports = set(), M.reports(k)
                for j, t in enumerate(M.arrivals()[:1000]):
                    bit = pts.mask(t)
                    right = next(q for q, m in zip(ACTIONS, self.p.truth) if m & bit)
                    if reports[j] and queue_at(d, bit) != right and not (
                            now[QUEUE[right]] & bit):
                        old.add(t)
                want.append(len(old))
            self.assertEqual(material.old_answers(SPENT, kind), tuple(want), kind)
            self.assertIs(material.has_old(SPENT, kind), statistics.median(want) >= 1)

    def test_the_runs(self):
        todo = material.run_list(material.new_policies())
        self.assertEqual((len(todo), len(set(todo))), (6540, 6540))
        by = Counter(c.what for c, _, _ in todo)
        self.assertEqual(by, {"change": 4800, "misread": 720, "scatter": 720, "steady": 300})
        self.assertEqual(len(material.run_list(material.spent_policies(), (1,))), 2180)
        self.assertEqual({c.start for c, _, _ in todo if c.what != "change"}, {"six"})


class TestWhatIsReadOfARun(unittest.TestCase):
    """On the rehearsal's first policy, and never on a new one."""

    CELL = Cell("change", SPENT, "six", "queue")

    def test_what_is_repaired_and_broken_adds_up(self):
        base = score.untouched(self.CELL)
        for arm in ("told", "checked_window", "table"):
            with self.subTest(arm):
                got = runs.play(self.CELL, 1, arm)
                m = runs.measured(self.CELL, 1, arm, got)
                for s, had in ((m.traffic, base.right), (m.space, base.points)):
                    self.assertEqual(s.end, had + s.repaired - s.broke)
                    self.assertLessEqual(s.repaired_there, s.repaired)
                    self.assertLessEqual(s.broke_there, s.broke)
                self.assertEqual(sum(m.notices), len(got.steps))
                self.assertEqual(m.rows, tuple(n - e for n, e in zip(m.notices, m.edits)))
                self.assertEqual(sum(m.served), sum(
                    a == b for a, b in zip(got.served, material.real(self.CELL))))
                self.assertEqual(sum(m.refused) > 0, arm == "checked_window")
                self.assertEqual(sum(m.edits) == 0, arm == "table")
                self.assertEqual(runs.faults(self.CELL, 1, arm, got), [])

    def test_frozen_is_tolds_list_when_the_change_comes(self):
        got = runs.play(self.CELL, 1, "told")
        ch = material.hears(self.CELL, 1)
        first = editor.Channel(*(x[:1000] for x in ch))
        self.assertEqual(got.stood[0][:3], play(material.start(SPENT, "six").rules,
                                                first).final[:3])
        self.assertEqual(runs.measured(self.CELL, 1, "told", got).traffic.then, M.traffic().of(
            material.agreed(got.stood[0].by_queue, material.scored(self.CELL))))

    def test_the_halves(self):
        self.assertEqual(runs.halves([(0, 1), (999, 2), (1000, 4), (1999, 8)]), (3, 12))

    def test_what_each_arm_keeps(self):
        self.assertEqual({arm: runs.kept_since(how) for arm, how in runs.HOW.items()}, {
            "told": 0, "no_memory": None, "forgets": 1000, "window": 1500, "checked": 0,
            "checked_forgets": 1000, "checked_window": 1500, "table": 0})

    def test_what_must_hold_is_caught_when_it_does_not(self):
        got = runs.play(self.CELL, 1, "told")
        s = material.start(SPENT, "six")

        def bad(c, arm, x):
            return runs.faults(c, 1, arm, x)

        self.assertIn("a fresh engine decides its final list otherwise",
                      bad(self.CELL, "told", got._replace(rules=got.rules[1:]))[0])
        self.assertIn("noticed tickets end decided otherwise",
                      bad(self.CELL, "told", got._replace(rules=s.rules, final=s.decided))[0])
        right = self.CELL._replace(start="right")
        self.assertIn("a right base was reported before", bad(right, "told", got)[-1])
        worse = material.policy(SPENT).rules[1:]
        steady = Cell("steady", SPENT, "six", None)
        self.assertIn("table broke something", bad(steady, "table", got._replace(
            rules=worse, final=M.points().decide(worse)))[-1])

    def test_forgets_is_set_beside_told_on_a_right_base(self):
        a, b = a_run(self.CELL, 1, "told", 1), a_run(self.CELL, 1, "forgets", 1, list_sha="y")
        six = {(self.CELL, 1, m.arm): m for m in (a, b)}
        self.assertEqual(runs.pair_faults(six), [])
        c = self.CELL._replace(start="right")
        right = {(c, 1, m.arm): m._replace(cell=c) for m in (a, b)}
        self.assertEqual(len(runs.pair_faults(right)), 1)
        right[c, 1, "forgets"] = right[c, 1, "forgets"]._replace(list_sha="x")
        self.assertEqual(runs.pair_faults(right), [])

    def test_a_job(self):
        c = Cell("change", SPENT, "right", "queue")
        m, bad = runs.one((c, 2, "table"))
        self.assertEqual((m.cell, m.k, m.arm, bad), (c, 2, "table", []))
        self.assertEqual(m.notices[0], 0)


class TestTheChecks(unittest.TestCase):

    def test_no_run_of_theirs_is_on_one_of_the_twenty(self):
        jobs = gates.jobs()
        self.assertEqual(Counter(what for what, _ in jobs),
                         {"rehearsal": 2180, "held": 5, "listened": 2})
        whos = {args[0] if what == "held" else args[0].who for what, args in jobs}
        self.assertEqual({type(w) for w in whos}, {str})
        self.assertLessEqual(whos, set(material.spent_policies()))
        self.assertEqual(gates.HELD, (("edit/0", 1), ("edit/1", 2), ("edit/2", 3), ("edit/3", 1),
                                      ("edit/4", 2)))
        self.assertTrue(all(args[0].x != "steady" for what, args in jobs if what == "listened"))

    def test_the_counts_are_made_without_any_arm(self):
        """`gate_material` and what it calls name neither the loop nor a run."""
        for name, funcs in (("drift/gates.py", ("of_change", "counted", "gate_material")),
                            ("drift/material.py", None)):
            tree = ast.parse((REPO / name).read_text())
            for f in ast.walk(tree):
                if isinstance(f, ast.FunctionDef) and (funcs is None or f.name in funcs):
                    used = {ast.unparse(n) for n in ast.walk(f) if isinstance(n, ast.Attribute)}
                    self.assertFalse({x for x in used if x.startswith(
                        ("loop.", "editor.", "SK."))}, f.name)
                    self.assertFalse(used & {"runs.play", "runs.one"}, f.name)

    def test_the_loop_names_no_truth(self):
        self.assertEqual(EG.names_leaked(REPO / "drift/loop.py"), [])
        self.assertTrue(gates.gate_holds({})["passes"])
        with mock.patch.object(EG, "names_leaked", return_value=["truth"]):
            self.assertFalse(gates.gate_holds({})["passes"])

    def test_what_the_loop_imports(self):
        out = set()
        for n in ast.walk(ast.parse((REPO / "drift/loop.py").read_text())):
            if isinstance(n, ast.Import):
                out |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                out.add("." * n.level + (n.module or ""))
        self.assertEqual(out - {"__future__", "typing", "collections"},
                         {"edit.editor", "edit.lists", "selfcheck.check"})

    def test_held_faults_tells_them_apart(self):
        real = runs.play

        def other(c, k, arm):
            got = real(c, k, arm)
            return got._replace(served=[None, *got.served[1:]])
        with mock.patch.object(runs, "play", side_effect=other):
            _, bad = gates.held_faults(*gates.HELD[0])
        self.assertEqual([b.split(": ")[1].split()[0] for b in bad],
                         ["told", "no_memory", "table", "checked"])

    def test_another_digest_is_a_problem(self):
        done = {("rehearsal", run): (a_run(*run, 1), [])
                for run in material.run_list(material.spent_policies(), (1,))}
        got = gates.gate_arms(done)
        self.assertFalse(got["passes"])
        self.assertIn("not §7's digest", got["problems"][0])
        rows = gates.outcomes({run: m for (_, run), (m, _) in done.items()})
        self.assertEqual(len(rows), 2180)
        self.assertEqual(rows, sorted(rows, key=lambda x: json.dumps(x, separators=(",", ":"))))
        self.assertEqual(len(rows[0]), 8)
        with mock.patch.object(plan, "REHEARSED_R1_SHA", got["digest"]):
            self.assertTrue(gates.gate_arms(done)["passes"])
            done["held", ("edit/0", 1)] = (3, ["a fault"])
            self.assertEqual(gates.gate_arms(done)["problems"], ["a fault"])

    def test_a_policy_already_spent_or_a_count_that_moved_is_a_problem(self):
        fake = SimpleNamespace(rules=("the list",), truth=(0,) * 8, names=())
        way = SimpleNamespace(rules=("another",))
        with mock.patch.object(gates, "counted", return_value={
                **plan.COUNTED, "changes_with_no_old_answer": 51}), \
             mock.patch.object(material, "digests", return_value={**plan.DIGESTS, "bases": "x"}), \
             mock.patch.object(material, "other_policies",
                               return_value={"PLAN_X.md": [("the list",)]}), \
             mock.patch.object(material, "new_policies", return_value=[0]), \
             mock.patch.object(material, "policy", return_value=fake), \
             mock.patch.object(material, "start", return_value=SimpleNamespace(
                 decided=SimpleNamespace(by_queue=(0,) * 8))), \
             mock.patch.object(material, "drawn", return_value=SimpleNamespace(
                 changes={kind: way for kind in plan.KINDS})), \
             mock.patch.object(material, "changed", return_value="truth"), \
             mock.patch.object(material, "misread"), \
             mock.patch.object(material, "scattered"), \
             mock.patch.object(material, "labels"), \
             mock.patch.object(gates, "named_otherwise", side_effect=(1, 1, 2, 3, 4, 4)), \
             mock.patch.object(runs, "in_engine", return_value=((0,) * 8, 0, 0)):
            got, _ = gates.gate_material({"ran": True, "passes": False})
        self.assertFalse(got["passes"])
        self.assertEqual([p.split(" give ")[0].split(":")[0] for p in got["problems"]], [
            "the suite is not green", "the bases", "policy 0 is one of PLAN_X.md's",
            *(f"policy 0, {kind}" for kind in plan.KINDS), "policy 0",
            "§1's changes_with_no_old_answer"])


def a_run(c, k, arm, end, points=50, then=400, **more):
    given = dict(cell=c, k=k, arm=arm, traffic=Side(end, then, 30, 20, 10, 5),
                 space=Side(points, 40, 3, 2, 1, 0), notices=(4, 6), edits=(3, 2),
                 refused=(1, 0) if arm.startswith("checked") else (0, 0), undecided=(0, 1),
                 served=(900, 800), rules=29, list_sha="x", seconds=0.5)
    return Measured(**{**given, **more})


class ByHand(unittest.TestCase):
    """A `Read` built by hand: traffic over 1,000 and points over 100, every base at
    500 and 50, `frozen` at 400, and policies 18 and 19 with no old answer."""

    def setUp(self):
        base = score.Untouched(500, 50, (100, 10), 0, (900, 700))
        for owner, name, to in (
                (score, "untouched", lambda c: base),
                (material, "has_old", lambda who, kind: who < 18 and kind != "out")):
            p = mock.patch.object(owner, name, side_effect=to)
            p.start()
            self.addCleanup(p.stop)

    def read(self, **arms):
        """`arms` gives an arm's end as a number, or as a function of cell and draw."""
        def end(c, k, arm):
            x = arms.get(arm, 500)
            return x(c, k) if callable(x) else x
        r = score.Read.__new__(score.Read)
        r.whos, r.whole = list(range(20)), {"traffic": 1000, "space": 100}
        r.done = {(c, k, arm): a_run(c, k, arm, end(c, k, arm))
                  for c, k, arm in material.run_list(r.whos)}
        return r

    def rows(self, **arms):
        return score.verdicts(self.read(**arms))


class TestTheVerdictsAtTheirEdges(ByHand):

    def test_dr_a_counts_runs_above_frozen_and_a_tie_against(self):
        def told(below):
            return lambda c, k: 400 if c.who < below and c.x == "out" else 401
        r = self.rows(told=told(10))["DR-a"]
        self.assertEqual((r["verdict"], r["runs"], r["of"], r["thin"]), ("holds", 270, 300, True))
        self.assertEqual(r["per_policy"]["0"], [12, 15])
        r = self.rows(told=told(11))["DR-a"]
        self.assertEqual((r["verdict"], r["runs"]), ("refuted", 267))

    def test_dr_e_reads_the_right_base_against_the_untouched_one(self):
        r = self.rows(told=lambda c, k: 501 if c.start == "right" else 0)["DR-e"]
        self.assertEqual((r["verdict"], r["runs"], r["thin"]), ("holds", 300, False))
        self.assertEqual(self.rows(told=500)["DR-e"]["runs"], 0)

    def test_dr_g_reads_the_misreadings(self):
        r = self.rows(told=lambda c, k: 501 if c.what == "misread" and c.who < 18 else 500)["DR-g"]
        self.assertEqual((r["verdict"], r["runs"], r["of"], r["thin"]), ("holds", 162, 180, True))

    def test_the_contrasts_read_the_mean_over_the_five_changes(self):
        for row, (start, arm, other) in score.CONTRASTS.items():
            if row in score.WITH_AN_OLD_ANSWER:
                continue
            with self.subTest(row):
                def one(gain):
                    return {arm: lambda c, k: 600 + (gain if (c.start, c.x) == (start, "wide")
                                                     else 0), other: 600}
                r = self.rows(**one(50))[row]
                self.assertEqual((r["verdict"], r["value"]["fraction"], r["policies"]),
                                 ("holds", "1/100", 20))
                self.assertEqual((r["thin"], r["holds_at"]), (False, ">="))
                r = self.rows(**one(49))[row]
                self.assertEqual((r["verdict"], r["value"]["fraction"]), ("refuted", "49/5000"))

    def test_dr_c_and_dr_d_read_only_where_an_answer_is_old(self):
        for row, arm in (("DR-c", "forgets"), ("DR-d", "window")):
            with self.subTest(row):
                r = self.rows(told=600, **{arm: lambda c, k: 610 if c.x != "out" else 0})[row]
                self.assertEqual((r["verdict"], r["value"]["fraction"], r["policies"]),
                                 ("holds", "1/100", 18))
                self.assertNotIn("18", r["per_policy"])

    def test_dr_f_sets_each_misreading_beside_its_own_errors(self):
        """The base's own end cancels, and the third pair's gain carries the mean."""
        def told(c, k):
            return (700 + 10 * c.x + 30 * (c.what == "misread" and c.x == 2)
                    if c.what in ("misread", "scatter") else 0)
        r = self.rows(told=told)["DR-f"]
        self.assertEqual((r["verdict"], r["value"]["fraction"]), ("holds", "1/100"))

    def test_a_bases_value_is_the_median_of_its_three_draws(self):
        r = self.rows(told=lambda c, k: {1: 0, 2: 610, 3: 990}[k], no_memory=600)["DR-b"]
        self.assertEqual(r["per_policy"]["0"], {"fraction": "1/100", "decimal": 0.01})

    def test_the_other_statistic_takes_all_the_runs_at_once(self):
        r = self.read(told=lambda c, k: 600 + (100 if c.x == "out" else 0), no_memory=600)
        cells, f = r.cells("change", "six"), score.of_arms(r, "told", "no_memory")
        self.assertEqual(set(score.by_policy(cells, f).values()), {F(1, 50)})
        self.assertEqual(set(score.by_policy(cells, f, pooled=True).values()), {F(0)})

    def test_the_thin_label_both_ways(self):
        r = self.rows(told=lambda c, k: 620 if c.who < 10 else 600, no_memory=600)["DR-b"]
        self.assertEqual((r["verdict"], r["thin"], r["value"]["fraction"]),
                         ("holds", True, "1/100"))
        self.assertEqual(r["turned_without"], [str(w) for w in range(10)])
        r = self.rows(told=lambda c, k: 619 if c.who < 10 else 600, no_memory=600)["DR-b"]
        self.assertEqual((r["verdict"], r["thin"]), ("refuted", True))

    def test_the_prose_test_reads_the_rows(self):
        rows = self.rows(told=lambda c, k: 900, checked_window=530)
        self.assertEqual(tuple(rows), tuple(plan.LINES))
        for name, r in json.loads(score.dumps(rows)).items():
            self.assertEqual(PT.verdict(r), PT.HOLDS if r["holds"] else PT.REFUTED, name)
            self.assertIs(PT.thin_of(r), r["thin"])
        self.assertTrue(PT.printed("0.0300", rows["DR-i"]))
        self.assertTrue(PT.printed("300", rows["DR-a"]))
        self.assertFalse(PT.printed("0.0301", rows["DR-i"]))

    def test_the_rehearsal_is_read_without_a_verdict(self):
        got = score.as_the_rows_read(self.read(told=900))
        self.assertEqual(set(got), set(plan.LINES))
        self.assertTrue(got["DR-a"]["would_hold"])
        self.assertFalse({"verdict", "thin", "holds"} & set(got["DR-a"]))


class TestTheReadings(ByHand):

    def test_an_arm(self):
        r = self.read(told=lambda c, k: 450 if c.who < 5 else 700)
        got = score.an_arm(r, r.cells("change", "six"), "told")
        self.assertEqual(got["runs"], 300)
        self.assertEqual(got["traffic"]["right"]["median"], 0.7)
        self.assertEqual(got["traffic"]["untouched"], {"above": 225, "level": 0, "below": 75})
        self.assertEqual(got["traffic"]["frozen"], {"above": 300, "level": 0, "below": 0})
        self.assertEqual(got["space"]["untouched"], {"above": 0, "level": 300, "below": 0})
        self.assertEqual(got["a_run_below_lost"]["median"], 0.05)
        self.assertEqual([round(got[x], 6) for x in (
            "repaired_there", "repaired_elsewhere", "broke_there", "broke_elsewhere",
            "right_there")], [0.01, 0.02, 0.005, 0.015, 0.05])
        self.assertEqual(got["served_after_beyond_untouched"]["median"], 100)
        self.assertEqual(got["did"]["notices"], {"before": 1200, "after": 1800})
        self.assertEqual(got["did"]["rows"], {"before": 300, "after": 1200})
        self.assertIsNone(score.an_arm(self.read(checked=900), r.cells("steady"), "checked")
                          ["a_run_below_lost"])

    def test_the_two_lists_beside(self):
        r = self.read()
        got = score.beside_them(r, r.cells("change", "six"))
        self.assertEqual([got["traffic"][x]["median"] for x in ("untouched", "frozen")], [0.5, 0.4])
        self.assertEqual(got["space"]["frozen_against_untouched"],
                         {"above": 0, "level": 0, "below": 300})

    def test_every_reading_is_there(self):
        r = self.read(checked=520, told=510)
        got = score.everything(r)
        self.assertEqual(set(got), {"arms", "contrasts", "ends"})
        change = got["arms"]["change"]
        self.assertEqual(set(change), set(plan.STARTS))
        # every change by hand moves as much, so no half is the larger and none is read
        self.assertEqual(set(change["right"]), {"all", *plan.KINDS, "smaller"})
        self.assertEqual(set(change["six"]) - set(change["right"]),
                         {"with_an_old_answer", "with_none"})
        self.assertEqual((change["six"]["with_an_old_answer"]["cells"],
                          change["six"]["with_none"]["cells"]), (72, 28))
        for what, arms in plan.PLAYED.items():
            where = change["right"]["all"] if what == "change" else got["arms"]["reviewers"][what]
            self.assertEqual(set(where), {"beside", "cells", *arms}, what)
        self.assertLessEqual({*score.CONTRASTS, "DR-f"}, set(got["contrasts"]))
        self.assertEqual(got["contrasts"]["DR-c"]["policies"], 18)
        self.assertEqual(got["contrasts"]["DR-c over all"]["cells"], 100)
        self.assertEqual(got["contrasts"]["checked less told, on six"]["traffic"]["median"], 0.01)
        self.assertEqual(got["contrasts"]["told, misread less never errs"]["traffic"]["median"], 0)
        self.assertEqual(got["ends"]["DR-e"]["checked"]["traffic"],
                         {"above": 300, "of": 300, "at_nine_tenths": True})
        self.assertEqual(got["ends"]["DR-g"]["table"]["traffic"]["above"], 0)

    def test_the_rows_of_the_record_have_their_columns(self):
        r = self.read()
        rows = score.run_table(r)
        self.assertEqual((len(rows), {len(x) for x in rows}),
                         (6540, {len(score.COLUMNS["runs"])}))
        got = dict(zip(score.COLUMNS["runs"], rows[0]))
        self.assertEqual((got["what"], got["who"], got["start"], got["x"], got["draw"],
                          got["arm"]), ("change", 0, "six", "out", 1, "told"))
        self.assertEqual((got["right"], got["traffic"], got["points"], got["broke_there"]),
                         (500, 0.5, 0.5, 0.005))
        self.assertEqual((got["rows_before"], got["rows_after"], got["served_after"]),
                         (1, 4, 800))


class TestACellsRow(unittest.TestCase):

    def test_it_has_its_columns(self):
        r = score.Read({}, [SPENT])
        for c in (Cell("change", SPENT, "six", "queue"), Cell("change", SPENT, "right", "cut"),
                  Cell("scatter", SPENT, "six", 2),
                  Cell("steady", SPENT, "six", None)):
            row = score.cell_row(r, c)
            got = dict(zip(score.COLUMNS["cells"], row))
            self.assertEqual(len(row), len(score.COLUMNS["cells"]), c.what)
            self.assertEqual(json.loads(score.dumps({"cells": [row]}))["cells"][0],
                             json.loads(json.dumps(row)))
            self.assertEqual(got["rule"] is None, c.what == "steady")
            self.assertEqual(got["old_answers"] is None, (c.what, c.start) != ("change", "six"))
            u = score.untouched(c)
            self.assertEqual(got["untouched_right"], u.right)
            self.assertLessEqual(u.right_there, u.there[0])
        self.assertEqual(got["arrivals_there"], 0)

    def test_what_the_untouched_base_would_route(self):
        c = Cell("change", SPENT, "right", "queue")
        u = score.untouched(c)
        self.assertEqual(u.served[0], 1000)        # the policy's own list, before it changes
        self.assertLess(u.served[1], 1000)
        self.assertEqual(u.right_there, 0)
        self.assertEqual(u.right, M.traffic().total - material.drawn(SPENT).changes["queue"].moves)


class TestNothingIsMeasuredOrWrittenUnsigned(unittest.TestCase):

    GREEN = SimpleNamespace(blocking_pass=True, counts={"seconds": 1}, rehearsed={})

    def test_the_stage_refuses_before_anything(self):
        with mock.patch.object(plan, "gate_signature", return_value=UNSIGNED), \
             mock.patch.object(gates, "run_all",
                               side_effect=AssertionError("checks ran")) as checks, \
             mock.patch.object(Path, "write_text", side_effect=AssertionError("wrote")) as write:
            with self.assertRaises(SystemExit):
                score.main([])
        checks.assert_not_called()
        write.assert_not_called()

    def test_the_dry_run_runs_no_arm_on_a_policy_and_writes_nothing(self):
        with mock.patch.object(gates, "run_all", return_value=self.GREEN), \
             mock.patch.object(gates, "report"), \
             mock.patch.object(score, "run_all", side_effect=AssertionError("ran")) as ran, \
             mock.patch.object(Path, "write_text", side_effect=AssertionError("wrote")) as write, \
             mock.patch("builtins.print"):
            self.assertEqual(score.main(["--dry-run"]), 0)
        write.assert_not_called()
        ran.assert_not_called()

    def test_a_failed_check_stops_the_stage_and_the_dry_run(self):
        red = SimpleNamespace(blocking_pass=False, counts={"seconds": 1})
        for argv in (["--dry-run"], []):
            with mock.patch.object(gates, "run_all", return_value=red), \
                 mock.patch.object(gates, "report"), \
                 mock.patch.object(plan, "refuse_unsigned", return_value={"passes": True}), \
                 mock.patch.object(score, "run_all", side_effect=AssertionError("ran")), \
                 mock.patch.object(Path, "write_text", side_effect=AssertionError("wrote")), \
                 mock.patch("builtins.print"):
                with self.assertRaises(SystemExit):
                    score.main(argv)

    def test_another_rehearsal_stops_it_before_a_new_policy(self):
        seen = []

        def ran(todo):
            seen.extend(c.who for c, _, _ in todo)
            return {run: a_run(*run, 1) for run in todo}
        r1 = {run: a_run(*run, 1) for run in material.run_list(material.spent_policies(), (1,))}
        green = SimpleNamespace(blocking_pass=True, counts={"seconds": 1}, rehearsed=r1)
        with mock.patch.object(gates, "run_all", return_value=green), \
             mock.patch.object(gates, "report"), \
             mock.patch.object(plan, "refuse_unsigned", return_value={"passes": True}), \
             mock.patch.object(score, "run_all", side_effect=ran), \
             mock.patch.object(Path, "write_text", side_effect=AssertionError("wrote")), \
             mock.patch("builtins.print"):
            with self.assertRaises(score.Broken) as e:
                score.main([])
        self.assertIn("not §7's digest", str(e.exception))
        self.assertEqual((len(seen), {type(w) for w in seen}), (4360, {str}))

    def test_a_run_that_breaks_what_must_hold_stops_it(self):
        c = Cell("change", SPENT, "six", "cut")
        pool = mock.MagicMock()
        pool.return_value.__enter__.return_value.map.return_value = [
            (a_run(c, 1, "told", 1), ["a fault"])]
        with mock.patch.object(runs, "pool", pool):
            with self.assertRaises(score.Broken):
                score.run_all([(c, 1, "told")])


if __name__ == "__main__":
    unittest.main()
