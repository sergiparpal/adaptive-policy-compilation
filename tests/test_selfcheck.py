"""
PLAN_SELFCHECK.md — the package that executes it.

WHAT IS PINNED HERE, AND WHY.
  * The constants of §9, §1's counts and §7's digests, so that moving one after a
    figure exists is visible in a diff; and that the family, the channel and the
    reviewers' rates are `PLAN_EDIT.md`'s, imported.
  * The gate: it reads every signature line, and the stage exits on an unsigned
    plan before it measures, builds or writes anything.
  * The log, held to a plain count, and what a notice pays for, at its edges.
  * The check on lists of two rules: the silent passes that turn an edit into a
    row, the notices that buy them back, and the rows left out of the log.
  * With the check off the loop is `edit/editor.py`'s, and with everything
    refused its `table`: on seeded random lists, under both coins too.
  * The plain version on random lists, and that it is told apart.
  * The material: the names of the starts, and the seeds each one keeps.
  * What is read of a run, and that each thing that must hold is caught when it
    does not.
  * The checks: that none of their runs starts from one of the twenty new
    policies, and `selfcheck/check.py` naming no truth.
  * The verdicts at their edges, the thin label both ways, and the record's rows
    as `tests/test_prose_tables.py` reads them.

**No test here runs an arm on one of the twenty new policies, none pins a figure
of the plan, and none says whether the plan is signed.**
"""

from __future__ import annotations

import ast
import json
import random
import tempfile
import unittest
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from edit import editor
from edit import gates as EG
from edit import material as M
from edit import plan as EP
from edit import runs as ER
from edit.lists import QUEUE, Rule, beaten_by, values
from harness.domain import ACTIONS, ATTRIBUTES, DOMAINS
from selfcheck import check, gates, material, plan, runs, score
from selfcheck.check import Coin, Counts, Price, Told
from tests import test_prose_tables as PT
from tests.test_edit import channel, random_rules, rule, ticket

REPO = Path(__file__).resolve().parent.parent
UNSIGNED = {"passes": False, "found": 1, "unsigned": 1}
T1, T2, T3, BIL, SEC, AM, ONC, SELF = ACTIONS
THREE = Price(3, 1)


def play(rules, ch, price=None, coin=None, marks=()):
    return check.run(M.points(), rules, ch, price, coin, marks)


def told(rules, ch):
    return editor.run(M.points(), rules, ch, editor.PARTS["told"])


def random_channel(rng, tickets=6, arrivals=24, reported=0.5):
    """A few tickets that come back often, some of them in silence."""
    some = [tuple(1 << rng.randrange(len(DOMAINS[a])) for a in ATTRIBUTES)
            for _ in range(tickets)]
    says = {t: rng.choice(ACTIONS) for t in some}
    heard = [rng.choice(some) for _ in range(arrivals)]
    return editor.Channel(tuple(heard), tuple(says[t] for t in heard),
                          tuple(rng.random() < reported for _ in heard))


def random_starts(n, name):
    for i in range(n):
        rng = random.Random(f"tests/test_selfcheck/{name}/{i}")
        yield random_rules(rng, rng.randint(4, 8), least=1), random_channel(rng)


class TestTheConstantsAreTheSignedOnes(unittest.TestCase):

    def test_the_paths_and_the_signatures(self):
        self.assertEqual(str(plan.PLAN), "PLAN_SELFCHECK.md")
        self.assertEqual(str(plan.SCORE_PATH), "results_selfcheck/score.json")
        self.assertEqual(plan.MIN_SIGNATURES, 1)

    def test_the_material(self):
        self.assertEqual(plan.POLICIES, 20)
        for name in ("KINDS", "MANY", "LEVELS", "RHO", "STEPS", "LEAST_GAP", "DRAWS", "COVERAGE",
                     "N"):
            self.assertIs(getattr(plan, name), getattr(EP, name), name)
        self.assertEqual(plan.LEVELS, ("out", "cut", "wide", "queue", "moved", 3, 6))
        self.assertEqual(plan.QUARTER, 500)

    def test_the_seeds(self):
        self.assertEqual(plan.POLICY_SEED, "PLAN_SELFCHECK/policy/{i}")
        self.assertEqual(plan.DAMAGE_SEED, "PLAN_SELFCHECK/damage/{who}/{level}")
        self.assertEqual(plan.REVIEWER_SEED, "PLAN_SELFCHECK/reviewer/{who}/{level}/{k}/{err}")
        self.assertEqual(plan.COIN_SEED, "PLAN_SELFCHECK/coin/{who}/{level}/{k}")

    def test_the_check_comes_from_the_coverage(self):
        self.assertEqual(plan.COVERAGE, F(1, 2))
        self.assertEqual((plan.AT_DECIDED, plan.AT_UNDECIDED), (3, 1))
        self.assertEqual(plan.OTHER_WEIGHTS, {"weighs_1": 1, "weighs_7": 7})
        self.assertEqual(runs.CHECK, THREE)
        self.assertEqual(runs.PRICES, {"checked": THREE, "checked_100": THREE,
                                       "checked_20": THREE, "weighs_1": Price(1, 1),
                                       "weighs_7": Price(7, 1)})

    def test_the_arms(self):
        self.assertEqual(plan.ARMS, ("checked", "checked_100", "checked_20", "weighs_1",
                                     "weighs_7", "coin", "coin_each"))
        self.assertEqual(plan.EVERY_ARM, (*plan.BESIDE, *plan.ARMS))
        self.assertEqual(plan.ERRS, {
            "told_100": F(1, 100), "table_100": F(1, 100), "checked_100": F(1, 100),
            "told_20": F(1, 20), "table_20": F(1, 20), "checked_20": F(1, 20)})
        for ours, theirs in plan.IN_EDIT.items():
            err = EP.ERRS.get(theirs) or ER.TABLE_ERRS.get(theirs)
            self.assertEqual(err, plan.ERRS.get(ours), ours)
            self.assertEqual(ours.startswith("table"), theirs.startswith("table"), ours)

    def test_the_lines(self):
        self.assertEqual(plan.LINES, {
            "SC-a": F(9, 10), "SC-b": F(4, 5), "SC-c": F(9, 10), "SC-d": F(1, 100),
            "SC-e": F(1, 100), "SC-f": F(1, 100), "SC-g": F(1, 100)})
        self.assertEqual((plan.SC_A, plan.SC_B, plan.SC_C), (EP.ED_B, EP.ED_A, EP.ED_F))
        self.assertEqual(plan.SC_D, EP.ED_D)
        self.assertEqual(plan.ROW_MANY, 6)
        self.assertEqual(score.CONTRASTS, {
            "SC-d": ("checked", "told"), "SC-e": ("checked", "table"),
            "SC-f": ("checked", "coin"), "SC-g": ("checked_100", "table_100")})

    def test_the_digests_and_the_counts_are_the_plans(self):
        self.assertEqual(plan.POLICIES_SHA[:16], "a817fde467bb5aaa")
        self.assertEqual(plan.BASES_SHA[:16], "604fd56da23b98ab")
        self.assertEqual(plan.REHEARSAL_SHA[:16], "82993eb92c723a92")
        text = (REPO / plan.PLAN).read_text()
        for sha in (plan.POLICIES_SHA, plan.BASES_SHA, plan.REHEARSAL_SHA):
            self.assertIn(sha, text)
        for level, row in plan.COUNTED["bases"].items():
            self.assertIn(row, text, level)
        self.assertEqual((plan.COUNTED["least_notices"], plan.COUNTED["with_an_undecided_arrival"],
                          plan.COUNTED["one_damage_under_a_tenth"]), (5, 17, 81))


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
        self.assertIn("REFUSED: this while PLAN_SELFCHECK.md is unsigned", str(e.exception))

    def test_the_plan_on_disk_carries_one_line(self):
        self.assertEqual(plan.gate_signature(REPO / plan.PLAN)["found"], 1)


class TestTheLog(unittest.TestCase):

    def test_it_counts_as_a_plain_count_does(self):
        pts, rng = M.points(), random.Random("tests/test_selfcheck/log")
        some = [tuple(1 << rng.randrange(len(DOMAINS[a])) for a in ATTRIBUTES)
                for _ in range(40)]
        log, plain, named = check.Log(), Counter(), {}
        for _ in range(600):
            t, q = rng.choice(some[:30]), rng.choice(ACTIONS[:3])
            log.passed(pts.mask(t), q)
            plain[t, q] += 1
        for t in some[30:]:
            named[t] = rng.choice(ACTIONS[:3]), rng.random() < 0.5
            log.noticed(pts.mask(t), *named[t])
        self.assertEqual(log.passes, 600)
        self.assertGreater(max(plain.values()), 8)       # more than three planes
        for _ in range(5):
            d = pts.decide(random_rules(rng, 6))
            at = {t: next((q for q, m in zip(ACTIONS, d.by_queue) if m & pts.mask(t)), None)
                  for t in some}
            self.assertEqual(log.reads(d), Told(
                sum(n for (t, q), n in plain.items() if at[t] == q),
                *(sum(at[t] == q for t, (q, was) in named.items() if was is kind)
                  for kind in (True, False))))

    def test_what_a_notice_pays_for(self):
        before = Told(100, 5, 5)
        self.assertTrue(check.pays(before, Told(97, 6, 5), THREE))       # three for one
        self.assertFalse(check.pays(before, Told(96, 6, 5), THREE))
        self.assertTrue(check.pays(before, Told(99, 5, 6), THREE))       # one, if undecided
        self.assertFalse(check.pays(before, Told(98, 5, 6), THREE))
        self.assertTrue(check.pays(before, Told(96, 6, 6), THREE))
        self.assertTrue(check.pays(before, Told(100, 5, 5), THREE))      # it turns nothing
        self.assertTrue(check.pays(before, Told(103, 4, 5), THREE))      # what it wins back pays
        self.assertFalse(check.pays(before, Told(102, 4, 5), THREE))
        self.assertTrue(check.pays(before, Told(93, 6, 5), Price(7, 1)))
        self.assertFalse(check.pays(before, Told(98, 6, 5), Price(1, 1)))


class TestTheCheckOnTwoRules(unittest.TestCase):
    """`BIL` holds the billing product, and `T1` the rest. A ticket of the api
    product is reported as `BIL`'s, so the edit widens `BIL` to the api."""

    RULES = (rule(BIL, product="billing"), rule(T1))
    HERE = ticket(product="api")
    LIKE = [ticket(product="api", severity=s, language=lang)
            for s in (1, 2, 3, 4) for lang in ("es", "en")][:7]

    def heard(self, passes, notices=1, also=()):
        quiet = [(t, T1) for t in self.LIKE[:passes]]
        loud = [(ticket(product="api", prior_tickets_30d=5 + n, language=("en", "es")[n]), BIL)
                for n in range(notices)]
        return channel(*quiet, *also, *loud)

    def test_three_silent_passes_and_the_edit_stands(self):
        got = play(self.RULES, self.heard(3), THREE)
        self.assertEqual([s.did for s in got.run.steps], ["edit"])
        self.assertEqual(got.run.rules, (rule(BIL, product=("billing", "api")), rule(T1)))
        self.assertEqual(got.counts, Counts(passes=3, counted=2, refused=0, only_row=0, turned=3))

    def test_a_fourth_and_the_ticket_gets_a_row(self):
        got = play(self.RULES, self.heard(4), THREE)
        self.assertEqual([s.did for s in got.run.steps], ["row"])
        self.assertEqual(got.run.rules[0], Rule(ticket(product="api", prior_tickets_30d=5), BIL))
        self.assertEqual(got.run.rules[1:], self.RULES)
        self.assertEqual((got.counts.passes, got.counts.only_row, got.counts.turned), (4, 1, 0))
        self.assertEqual(got.counts.refused, got.counts.counted)
        self.assertEqual([s.did for s in told(self.RULES, self.heard(4)).steps], ["edit"])

    def test_a_second_notice_buys_the_edit_back(self):
        """The first ticket has its row by then. The log reads the rules alone, so
        it still counts as one more notice the edit would put right. The second
        ticket differs in two attributes, so the row is not the narrowest to widen."""
        got = play(self.RULES, self.heard(4, notices=2), THREE)
        self.assertEqual([s.did for s in got.run.steps], ["row", "edit"])
        self.assertEqual(got.counts.turned, 4)

    def test_other_weights(self):
        for n, price, did in ((1, 1, "edit"), (2, 1, "row"), (7, 7, "edit"), (4, 3, "row")):
            with self.subTest(n, price=price):
                got = play(self.RULES, self.heard(n), Price(price, 1))
                self.assertEqual(got.run.steps[0].did, did)

    def test_a_silent_pass_the_change_leaves_alone_costs_nothing(self):
        also = [(ticket(product="mobile", severity=s), T1) for s in (1, 2, 3, 4)]
        got = play(self.RULES, self.heard(3, also=also), THREE)
        self.assertEqual((got.run.steps[0].did, got.counts.passes, got.counts.turned),
                         ("edit", 7, 3))

    def test_an_arrival_a_row_served_is_no_silent_pass(self):
        t = ticket(product="api", prior_tickets_30d=5)
        ch = channel(*[(x, T1) for x in self.LIKE[:4]], (t, BIL), (t, BIL), (t, BIL))
        got = play(self.RULES, ch, THREE)
        self.assertEqual(got.run.served[-2:], [BIL, BIL])
        self.assertEqual(got.counts.passes, 4)

    def test_an_undecided_ticket_pays_for_one(self):
        """`T1` holds the api in English. A ticket in Spanish meets no rule, and
        `BIL` widened to hold it crosses `T1` and takes the English ones with it."""
        rules = (rule(BIL, product="billing", severity=(1, 2, 3)),
                 rule(T1, product="api", language="en"))
        for n, did in ((1, "edit"), (2, "row")):
            with self.subTest(n):
                like = [(ticket(product="api", severity=s), T1) for s in (1, 2)[:n]]
                got = play(rules, channel(*like, (ticket(product="api", severity=3, language="es"),
                                                  BIL)), THREE)
                self.assertEqual([(s.decided, s.did) for s in got.run.steps], [(None, did)])
                self.assertEqual(got.counts.turned, 1 if did == "edit" else 0)

    def test_what_stood_at_each_mark(self):
        got = play(self.RULES, self.heard(3), THREE, marks=(2, 4))
        self.assertEqual(len(got.stood), 2)
        self.assertEqual(got.stood[0].by_queue, M.points().decide(self.RULES).by_queue)
        self.assertEqual(got.stood[1], got.run.final)


class TestTheLoopIsPlanEdits(unittest.TestCase):

    def test_with_the_check_off_it_is_told(self):
        seen = Counter()
        for rules, ch in random_starts(25, "off"):
            a, b = told(rules, ch), play(rules, ch).run
            self.assertTrue(runs.same(a, b))
            self.assertEqual(a.steps, b.steps)
            seen.update(s.did for s in a.steps)
            seen["inverted"] += beaten_by(a.rules) is not None
            seen["undecided"] += sum(s.decided is None for s in a.steps)
            seen["idle"] += sum(s.idle for s in a.steps)
        for what in ("edit", "row", "inverted", "undecided", "idle"):
            self.assertTrue(seen[what], what)

    def test_the_coins_that_never_act_and_always_do(self):
        for rules, ch in random_starts(12, "coins"):
            a, t = told(rules, ch), editor.table(M.points(), rules, ch)
            for coin, like in ((Coin("x", 1), a), (Coin("x", 0), t),
                               (Coin("x", 0, True), a), (Coin("x", 1, True), t)):
                got = play(rules, ch, coin=coin).run
                self.assertEqual((got.served, got.final[:3]), (like.served, like.final[:3]), coin)

    def test_a_coin_is_thrown_once_a_notice(self):
        for rules, ch in random_starts(8, "once"):
            got = play(rules, ch, coin=Coin("tests/coin", F(1, 2)))
            rng = random.Random("tests/coin")
            tosses = [rng.random() < 0.5 for _ in got.run.steps]
            self.assertTrue(all(s.did == "row" for s, t in zip(got.run.steps, tosses) if not t))
            self.assertEqual(got.counts.only_row, tosses.count(False))
            self.assertEqual(got.counts.refused, 0)         # it refuses no placement

    def test_the_other_is_thrown_at_each_placement_that_counts(self):
        rules, ch = next(random_starts(1, "each"))
        got = play(rules, ch, coin=Coin("tests/coin", F(1, 2), True))
        rng = random.Random("tests/coin")
        self.assertEqual(got.counts.refused,
                         sum(rng.random() < 0.5 for _ in range(got.counts.counted)))
        self.assertTrue(got.counts.refused)

    def test_every_list_is_the_engines_and_every_notice_is_kept(self):
        for rules, ch in random_starts(10, "engine"):
            got = play(rules, ch, THREE).run
            f = got.final
            self.assertEqual(ER.in_engine(got.rules), (f.by_queue, f.conflict, f.unmatched))
            for s in got.steps:
                self.assertEqual(editor.queue_at(f, M.points().mask(ch.arrivals[s.arrival])),
                                 ch.says[s.arrival])


class TestThePlainVersion(unittest.TestCase):

    def test_it_agrees_on_random_lists(self):
        seen = Counter()
        for n, (rules, ch) in enumerate(random_starts(10, "plain")):
            for price in (THREE, Price(1, 1)):
                with self.subTest(n, price=price):
                    plain, heard, refused = gates.plain_run(rules, ch, price, 99)
                    got = play(rules, ch, price)
                    self.assertEqual(heard, [s.arrival for s in got.run.steps])
                    self.assertEqual(refused, got.counts.refused)
                    self.assertEqual(plain.rules, [({a: frozenset(vs) for a, vs in values(r.box)},
                                                    r.queue) for r in got.run.rules])
                    seen["refused"] += refused
                    seen["undecided"] += sum(s.decided is None for s in got.run.steps)
                    seen["only_row"] += got.counts.only_row
                    seen["turned"] += got.counts.turned
        self.assertTrue(all(seen[x] for x in ("refused", "undecided", "only_row", "turned")), seen)

    def test_it_is_told_apart(self):
        with mock.patch.object(gates, "plain_run",
                               return_value=(EG.Plain([({}, T1)]), [0], 10 ** 6)):
            n, bad = gates.plain_faults("hidden/0", "cut", 1, "checked")
        self.assertEqual((n, len(bad)), (1, 3))

    def test_the_two_ends_are_told_apart(self):
        self.assertEqual(gates.ends_faults("hidden/0", "cut", 1, "told")[1], [])
        rules = material.start("hidden/0", "cut").rules
        other = check.run(M.points(), rules[1:], material.hears("hidden/0", "cut", 1, None))
        with mock.patch.object(check, "run", return_value=other):
            self.assertEqual(len(gates.ends_faults("hidden/0", "cut", 1, "told")[1]), 2)


class TestTheMaterial(unittest.TestCase):

    def test_the_names_of_the_starts(self):
        self.assertEqual(len(material.stage_bases()), 140)
        self.assertEqual({type(who) for who, _ in material.stage_bases()}, {int})
        old = material.rehearsal()
        self.assertEqual({type(who) for who, _ in old}, {str})
        self.assertEqual((len(old), len(set(old))), (204, 204))
        self.assertEqual([material.in_edit(w) for w in ("edit/7", "hidden/7", "at_once:A_0:2")],
                         [7, "hidden/7", "at_once:A_0:2"])
        self.assertEqual(old[0], ("edit/0", "out"))
        self.assertEqual(old[-1], ("at_once:A_0:3", None))

    def test_the_old_starts_are_plan_edits(self):
        for who, level in (("edit/3", "wide"), ("hidden/2", 3), ("deepseek/C2:5", None)):
            with self.subTest(who):
                theirs = ER.start(material.in_edit(who), level)
                self.assertIs(material.start(who, level).policy, theirs.policy)
                self.assertEqual(material.start(who, level).rules, theirs.rules)
                for arm, name in (("told", None), ("errs_100", F(1, 100))):
                    self.assertEqual(material.hears(who, level, 2, name),
                                     ER.hears(material.in_edit(who), level, 2, arm))

    def test_a_new_start_is_drawn_from_this_plans_seeds(self):
        s = material.start(3, "wide")
        self.assertNotEqual(s.policy.rules, M.policy(3).rules)
        self.assertEqual(M.points().decide(s.policy.rules)[:3], (s.policy.truth, 0, 0))
        self.assertEqual([d.kind for d in s.base.damages], ["wide"])
        says = material.labels(3, "wide")
        for t, q in list(zip(M.arrivals(), says))[:50]:
            self.assertTrue(s.policy.truth[QUEUE[q]] & M.points().mask(t))
        ch = material.hears(3, "wide", 2, F(1, 20))
        self.assertEqual(ch.says, M.beliefs(says, "PLAN_SELFCHECK/reviewer/3/wide/2/1/20",
                                            F(1, 20)))
        self.assertEqual(ch.reports, M.reports(2))
        with self.assertRaises(ValueError):
            material.policy(20)
        with self.assertRaises(ValueError):
            material.base(0, 2)

    def test_the_coins_seed(self):
        self.assertEqual(material.coin_seed(4, 6, 1), "PLAN_SELFCHECK/coin/4/6/1")
        self.assertEqual(material.coin_seed("edit/4", 6, 1), "PLAN_SELFCHECK/coin/4/6/1")
        self.assertEqual(material.coin_seed("hidden/4", "out", 3),
                         "PLAN_SELFCHECK/coin/hidden/4/out/3")


class TestWhatIsReadOfARun(unittest.TestCase):
    """On one damaged copy of the hidden policy, and never on a new one."""

    WHERE = ("hidden/0", "cut", 1)

    def setUp(self):
        self.start = material.start(*self.WHERE[:2])

    def test_what_is_repaired_and_broken_adds_up(self):
        for arm in plan.EVERY_ARM:
            if arm.endswith("_20"):
                continue
            with self.subTest(arm):
                got = runs.play(*self.WHERE, arm)
                m = runs.measured(*self.WHERE, arm, got)
                self.assertEqual(m.traffic, M.traffic().of(self.start.agreed)
                                 + m.repaired - m.broke)
                self.assertEqual(sum(m.by_error), m.repaired)
                self.assertLessEqual(m.unseen, m.unnoticed)
                self.assertLessEqual(m.unnoticed, m.broke)
                self.assertEqual(m.notices, sum(m.edits) + m.rows)
                self.assertEqual(m.false > 0, arm.endswith("_100"))
                self.assertEqual(runs.faults(*self.WHERE, arm, got), [])
                self.assertEqual(m.counts is None, arm in plan.BESIDE)
                self.assertEqual(m.p is None, arm not in runs.COINS)
                if arm.startswith("table"):
                    self.assertEqual(m.standing, ())
                else:
                    self.assertEqual((len(m.standing), m.standing[-1]), (4, m.broke))

    def test_a_coin_acts_as_often_as_the_check_did(self):
        m = runs.measured(*self.WHERE, "checked", runs.play(*self.WHERE, "checked"))
        self.assertEqual(runs.play(*self.WHERE, "coin").p, F(sum(m.edits), m.notices))
        self.assertEqual(runs.play(*self.WHERE, "coin_each").p,
                         F(m.counts.refused, m.counts.counted))

    def test_what_must_hold_is_caught_when_it_does_not(self):
        got = runs.play(*self.WHERE, "checked")

        def bad(arm, x):
            return runs.faults(*self.WHERE, arm, x)

        self.assertIn("a fresh engine decides its final list otherwise",
                      bad("checked", got._replace(run=got.run._replace(
                          rules=got.run.rules[:-1])))[0])
        self.assertIn("noticed tickets end decided otherwise",
                      bad("checked", got._replace(run=got.run._replace(
                          rules=self.start.rules, final=self.start.decided)))[0])
        worse = self.start.policy.rules[1:]
        self.assertIn("table broke something", bad("table", got._replace(run=got.run._replace(
            rules=worse, final=M.points().decide(worse))))[-1])
        self.assertIn("with the check off", bad("told", got._replace(twice=False))[-1])

    def test_told_is_held_to_this_loop(self):
        got = runs.play(*self.WHERE, "told")
        self.assertTrue(got.twice)
        other = got.run._replace(rules=got.run.rules[1:])
        self.assertFalse(runs.same(got.run, other))

    def test_a_job(self):
        job = (*self.WHERE, "checked")
        m, bad = runs.one(job)
        self.assertEqual((m.who, m.level, m.k, m.arm, bad), (*job, []))
        self.assertEqual(m.base, self.WHERE[:2])
        self.assertLess(runs.weight((1, 6, 1, "told_20")), runs.weight((1, 6, 1, "checked")))


class TestTheChecks(unittest.TestCase):

    def test_no_run_of_theirs_starts_from_one_of_the_twenty(self):
        jobs = gates.jobs()
        self.assertEqual({what for what, _ in jobs}, {"rehearsal", "ends", "plain", "whole"})
        self.assertEqual({type(run[0]) for _, run in jobs}, {str})
        self.assertEqual(len(jobs), 204 * 3 * 7 + 7 * (4 + 2 + 6))
        self.assertEqual(len(set(jobs)), len(jobs))
        self.assertEqual({run[3] for what, run in jobs if what != "plain"
                          and run[:3] == ("hidden/0", 6, 1)}, set(plan.EVERY_ARM))

    def test_the_counts_are_made_without_any_arm(self):
        """`gate_material` and what it calls name neither the check nor a run."""
        tree = ast.parse((REPO / "selfcheck/gates.py").read_text())
        funcs = {f.name: f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef)}
        for name in ("of_base", "counted", "gate_material"):
            used = {ast.unparse(n) for n in ast.walk(funcs[name]) if isinstance(n, ast.Attribute)}
            self.assertFalse({x for x in used if x.startswith(("check.", "editor."))}, name)
            self.assertFalse(used & {"runs.play", "runs.one", "material.hears"}, name)

    def test_check_names_no_truth(self):
        self.assertEqual(EG.names_leaked(REPO / "selfcheck/check.py"), [])
        self.assertTrue(gates.gate_holds({})["passes"])
        with mock.patch.object(EG, "names_leaked", return_value=["truth"]):
            self.assertFalse(gates.gate_holds({})["passes"])

    def test_what_check_imports(self):
        out = set()
        for n in ast.walk(ast.parse((REPO / "selfcheck/check.py").read_text())):
            if isinstance(n, ast.Import):
                out |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                out.add("." * n.level + (n.module or ""))
        self.assertEqual(out - {"__future__", "typing", "random"}, {"edit.editor", "edit.lists"})

    def test_another_digest_is_a_problem(self):
        m = SimpleNamespace(points=1, notices=1)
        done = {("rehearsal", (*b, k, arm)): (m, []) for b in material.rehearsal()
                for k in (1, 2, 3) for arm in plan.ARMS}
        got = gates.gate_check(done)
        self.assertFalse(got["passes"])
        self.assertIn("not §7's digest", got["problems"][0])
        rows = gates.outcomes({run: x for (_, run), (x, _) in done.items()}, material.rehearsal())
        self.assertEqual((rows[0], rows[-1]),
                         ([0, "out", 1, [1] * 7], ["at_once:A_0:3", None, 3, [1] * 7]))
        with mock.patch.object(plan, "REHEARSAL_SHA", got["digest"]):
            self.assertTrue(gates.gate_check(done)["passes"])
            done["ends", ("hidden/0", 6, 1, "told")] = (3, ["a fault"])
            self.assertEqual(gates.gate_check(done)["problems"], ["a fault"])

    def test_a_policy_already_spent_or_a_count_that_moved_is_a_problem(self):
        fake = SimpleNamespace(rules=("the list",), truth="truth")
        with mock.patch.object(gates, "counted", return_value={**plan.COUNTED,
                                                               "least_notices": 4}), \
             mock.patch.object(material, "digests", return_value={**gates.EXPECTED,
                                                                  "bases": "x"}), \
             mock.patch.object(material, "other_policies",
                               return_value={"PLAN_X.md": [("the list",)]}), \
             mock.patch.object(material, "policy", return_value=fake), \
             mock.patch.object(material, "stage_bases", return_value=[]), \
             mock.patch.object(runs, "in_engine", return_value=("truth", 0, 0)):
            got, _ = gates.gate_material({"ran": False, "passes": None})
            red, _ = gates.gate_material({"ran": True, "passes": False})
        self.assertFalse(got["passes"])
        self.assertEqual([p.split(" give ")[0].split(":")[0] for p in got["problems"]],
                         ["the bases", *(f"policy {i} is one of PLAN_X.md's" for i in range(20)),
                          "§1's least_notices"])
        self.assertIn("the suite is not green", red["problems"])


def a_run(who, level, k, arm, traffic, points=50, **more):
    checks = arm in plan.ARMS
    given = dict(who=who, level=level, k=k, arm=arm, traffic=traffic, points=points, repaired=0,
                 broke=0, unnoticed=0, unseen=0, by_error=(0, 0, 0), notices=2, false=0,
                 undecided=0, edits=(0, 2) + (0,) * 7, rows=0, tried=4, idle=0, moved=0, served=9,
                 rules=29, counts=Counts(5, 4, 3, 2, 1) if checks else None,
                 p=F(1, 3) if arm in runs.COINS else None,
                 standing=() if arm.startswith("table") else (1, 2, 3, 0), seconds=0.5)
    return runs.Measured(**{**given, **more})


def read_of(ends, levels=plan.LEVELS, had=500):
    """A `Read` built by hand: traffic over 1,000, points over 100, every base at
    `had`, and `ends(policy, level, draw, arm)` what each run's list decides."""
    r = score.Read.__new__(score.Read)
    r.total, r.n = 1000, 100
    r.bases = [(p, level) for p in range(20) for level in levels]
    r.had = {b: (had, 50) for b in r.bases}
    r.lost = {b: (0, (1000 - had) // 2, 1000 - had - (1000 - had) // 2) for b in r.bases}
    r.done = {(p, level, k, arm): a_run(p, level, k, arm, ends(p, level, k, arm))
              for p, level in r.bases for k in (1, 2, 3) for arm in plan.EVERY_ARM}
    return r


def by_arm(default=500, **arms):
    """`arms` gives an arm's end for each policy, as a function or a number."""
    def ends(p, level, k, arm):
        x = arms.get(arm, default)
        return x(p, level, k) if callable(x) else x
    return ends


class TestTheVerdictsAtTheirEdges(unittest.TestCase):

    def rows(self, **arms):
        return score.verdicts(read_of(by_arm(**arms), (*plan.KINDS, 6)))

    def test_sc_a_counts_runs_above_and_a_tie_against(self):
        def checked(below):
            return lambda p, level, k: 500 if (p, k) in below and level == "out" else 501
        r = self.rows(checked=checked({(p, k) for p in range(10) for k in (1, 2, 3)}))["SC-a"]
        self.assertEqual((r["verdict"], r["runs"], r["of"], r["thin"]), ("holds", 270, 300, True))
        self.assertEqual(r["per_policy"]["0"], [12, 15])
        r = self.rows(checked=checked({(p, k) for p in range(11) for k in (1, 2, 3)}))["SC-a"]
        self.assertEqual((r["verdict"], r["runs"]), ("refuted", 267))
        self.assertFalse(self.rows(checked=500)["SC-a"]["holds"])

    def test_sc_b_reads_the_median_gap_closed_at_six(self):
        only_six = lambda at: (lambda p, level, k: at(p) if level == 6 else 0)
        r = self.rows(checked=only_six(lambda p: 900))["SC-b"]
        self.assertEqual((r["verdict"], r["thin"], r["value"]),
                         ("holds", False, {"fraction": "4/5", "decimal": 0.8}))
        r = self.rows(checked=only_six(lambda p: 1000 if p < 10 else 800))["SC-b"]
        self.assertEqual((r["verdict"], r["thin"], r["turned_without"]),
                         ("holds", True, [str(p) for p in range(10)]))
        r = self.rows(checked=only_six(lambda p: 900 if p < 10 else 898))["SC-b"]
        self.assertEqual((r["verdict"], r["thin"], r["value"]["fraction"]),
                         ("refuted", True, "399/500"))

    def test_sc_c_reads_the_reviewer_who_errs_at_six(self):
        r = self.rows(checked_100=lambda p, level, k: 501 if p < 18 and level == 6 else 500)["SC-c"]
        self.assertEqual((r["verdict"], r["runs"], r["of"], r["thin"]), ("holds", 54, 60, True))
        r = self.rows(checked_100=lambda p, *_: 501 if p < 17 else 499)["SC-c"]
        self.assertEqual((r["verdict"], r["runs"], r["thin"]), ("refuted", 51, False))

    def test_the_contrasts_read_the_mean_over_the_five_kinds(self):
        for row, (arm, other) in score.CONTRASTS.items():
            with self.subTest(row):
                one = lambda gain: {arm: lambda p, level, k: 600 + (gain if level == "wide" else 0),
                                    other: 600}
                r = self.rows(**one(50))[row]
                self.assertEqual((r["verdict"], r["value"]["fraction"]), ("holds", "1/100"))
                self.assertEqual((r["thin"], r["holds_at"]), (False, ">="))
                r = self.rows(**one(49))[row]
                self.assertEqual((r["verdict"], r["value"]["fraction"]), ("refuted", "49/5000"))

    def test_a_bases_value_is_the_median_of_its_three_draws(self):
        r = self.rows(checked=lambda p, level, k: {1: 0, 2: 610, 3: 990}[k], told=600)["SC-d"]
        self.assertEqual(r["per_policy"]["0"], {"fraction": "1/100", "decimal": 0.01})

    def test_six_damages_do_not_enter_a_contrast(self):
        r = self.rows(checked=lambda p, level, k: 0 if level == 6 else 610, told=600)["SC-d"]
        self.assertTrue(r["holds"])

    def test_the_prose_test_reads_the_rows(self):
        rows = self.rows(checked=900, checked_100=499)
        self.assertEqual(tuple(rows), tuple(plan.LINES))
        for name, r in json.loads(score.dumps(rows)).items():
            self.assertEqual(PT.verdict(r), PT.HOLDS if r["holds"] else PT.REFUTED, name)
            self.assertIs(PT.thin_of(r), r["thin"])
        self.assertTrue(PT.printed("0.80", rows["SC-b"]))
        self.assertTrue(PT.printed("300", rows["SC-a"]))
        self.assertFalse(PT.printed("0.81", rows["SC-b"]))

    def test_the_rehearsal_is_read_without_a_verdict(self):
        got = score.as_the_rows_read(read_of(by_arm(checked=900)))
        self.assertEqual(set(got), set(plan.LINES))
        self.assertTrue(got["SC-b"]["would_hold"])
        self.assertFalse({"verdict", "thin", "holds"} & set(got["SC-b"]))


class TestTheReadings(unittest.TestCase):

    def setUp(self):
        served = mock.patch.object(score, "served", return_value=7)
        served.start()
        self.addCleanup(served.stop)
        self.r = read_of(by_arm(checked=900, told=lambda p, *_: 400 if p < 5 else 700,
                                checked_20=400))

    def test_an_arm(self):
        got = score.an_arm(self.r, self.r.at((6,)), "checked")
        self.assertEqual(got["runs"], 60)
        self.assertEqual(got["traffic"]["closed"]["median"], 0.8)
        self.assertEqual([got["traffic"][x] for x in ("above", "level", "below")], [60, 0, 0])
        self.assertEqual([got["space"][x] for x in ("above", "level", "below")], [0, 60, 0])
        self.assertEqual(got["did"], {"edits_by_widened": [0, 120, 0, 0, 0, 0, 0, 0, 0], "rows": 0})
        self.assertEqual(got["the_check"], {"passes": 300, "counted": 240, "refused": 180,
                                            "only_row": 120, "turned": 60})
        self.assertEqual(got["broken_of_gap_by_quarter"], [0.002, 0.004, 0.006, 0.0])
        self.assertEqual(got["served_more"]["median"], 2.0)
        self.assertIsNone(got["repaired_by_error"]["no_rule"])
        for name in ("broke_unnoticed", "broke_unseen", "a_run_below_lost", "coin_p"):
            self.assertIsNone(got[name], name)
        told = score.an_arm(self.r, self.r.at((6,)), "told")
        self.assertAlmostEqual(told["a_run_below_lost"]["median"], 0.1)
        self.assertIsNone(told["the_check"])
        self.assertAlmostEqual(score.an_arm(self.r, self.r.at((6,)), "coin")["coin_p"]["median"],
                               1 / 3)
        table = score.an_arm(self.r, self.r.at((6,)), "table")
        self.assertIsNone(table["broken_of_gap_by_quarter"])

    def test_every_reading_is_there(self):
        got = score.readings(self.r, plan.EVERY_ARM)
        self.assertEqual(set(got["arms"]), {"one", "three", "six"})
        self.assertEqual(set(got["by_kind"]), set(plan.KINDS))
        for arms in (*got["arms"].values(), *got["by_kind"].values()):
            self.assertEqual(tuple(arms), plan.EVERY_ARM)
        got = score.the_rows_elsewhere(self.r)
        self.assertEqual(got["one"]["above"]["checked"],
                         {"above": 300, "of": 300, "at_nine_tenths": True})
        self.assertEqual(got["three"]["above"]["checked_20"]["above"], 0)
        self.assertAlmostEqual(got["six"]["contrasts"]["SC-d"]["traffic"]["median"], 0.2)
        self.assertEqual(got["six"]["contrasts"]["SC-d"]["space"]["median"], 0.0)

    def test_the_tables_of_section_0(self):
        got = score.closed_table(self.r, ("told", "checked"))
        self.assertEqual((got["one"]["told"]["above"], got["one"]["told"]["of"]), (225, 300))
        self.assertEqual(got["six"]["checked"]["closed"]["median"], 0.8)

    def test_a_runs_row_has_its_columns(self):
        for arm in ("checked", "coin", "table"):
            row = score.run_row(self.r, self.r.of((3, 6), 2, arm))
            self.assertEqual(len(row), len(score.COLUMNS["runs"]))
            got = dict(zip(score.COLUMNS["runs"], row))
            self.assertEqual((got["who"], got["level"], got["draw"], got["arm"]), (3, 6, 2, arm))
            self.assertEqual(got["coin_p"], "1/3" if arm == "coin" else None)
            self.assertEqual(got["passes_turned"], None if arm == "table" else 1)
        self.assertEqual(len(score.run_table(self.r, plan.ARMS)), 140 * 3 * 7)

    def test_a_bases_row_has_its_columns(self):
        b = ("hidden/0", 3)
        row = score.base_row(score.Read({}, [b]), b)
        got = dict(zip(score.COLUMNS["bases"], row))
        self.assertEqual(len(row), len(score.COLUMNS["bases"]))
        self.assertAlmostEqual(got["gap"], sum(got[f"lost_{x}"] for x in score.LOST_AS))
        self.assertEqual(len(got["damages"]), 3)
        self.assertEqual(json.loads(score.dumps({"bases": [row]}))["bases"][0],
                         json.loads(json.dumps(row)))

    def test_plan_edits_runs_are_read_from_its_record(self):
        """The arms by this plan's names, for every start of the rehearsal, and the
        weight a list decides right as this package reads it."""
        got = score.of_plan_edit()
        self.assertEqual(set(got), {(*b, k, arm) for b in material.rehearsal()
                                    for k in (1, 2, 3) for arm in plan.BESIDE})
        for arm in ("told", "table_100"):
            m, _ = runs.one(("hidden/0", "cut", 1, arm))
            self.assertEqual(got["hidden/0", "cut", 1, arm], (m.traffic, m.points))


class TestNothingIsMeasuredOrWrittenUnsigned(unittest.TestCase):

    GREEN = SimpleNamespace(blocking_pass=True, counts={"seconds": 1})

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

    def test_a_run_that_breaks_what_must_hold_stops_it(self):
        broken = (a_run("hidden/0", "cut", 1, "checked", 1), ["a fault"])
        pool = mock.MagicMock()
        pool.return_value.__enter__.return_value.map.return_value = [broken]
        with mock.patch.object(runs, "pool", pool), mock.patch.object(runs, "warm"):
            with self.assertRaises(score.Broken):
                score.run_all([("hidden/0", "cut")], ["checked"])


if __name__ == "__main__":
    unittest.main()
