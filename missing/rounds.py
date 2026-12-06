"""
HOW OFTEN A v1c ROUND'S ANSWER SETS THE LISTED RULES THE TICKET MATCHES APART
FROM THE REST.
`missing/gain.py`'s part added after its first run read six rounds that left a
draft unplaced where v1m's runs and v1n's parted. At 954 and at 513 the answer
placed exactly the listed rules the ticket matches and left every other; at
1951 it placed one rule the ticket does not match and left the four it does,
which its text took for rules that contain the draft (`FINDINGS_MISSING.md`,
*Where a round parted the runs*). That record's *What it does not settle*, item
2, and `IDEAS.md`, *What `PLAN_MISSING.md` opens*, ask how often a v1c round's
answer sets the listed rules the ticket matches apart from the rest. Asked for
by Sergi on 2026-12-06, after he was told what the project leaves open. Free on
the records. POST-RUN.

--------------------------------------------------------------------------
THE ROUNDS
--------------------------------------------------------------------------
**The material** is every run of five plans whose placement round is v1c's:
`PLAN_PLACEMENT.md`'s v1c, `PLAN_WHOLE.md`'s v1c and v1d, `PLAN_IMPASSE.md`'s
v1c and v1n, `PLAN_REPORTED.md`'s v1c and v1r, and this plan's v1n and v1m, three
runs an arm: 27 runs. v1d, v1n, v1r and v1m change the first call and not the
round. v1b's runs, whose round lists nested rules too, and the smoke runs are
left out.

- **A round** is an escalation whose draft met a rule of the base that v1c's
  list keeps, so that a placement call was sent (`placement/protocol.py`'s
  `propose_v1c`).
- **The ticket** is the escalated case, a ticket of the corpus. **The ticket's
  rules** are the listed rules whose conditions match it, and **the others** the
  rest of the list. **Both kinds are listed** when the list holds at least one of
  each.
- **An answer** is the placement call's payload when it came back with the same
  rule: the record then keeps the listed rules it left without a side. A round
  whose call failed, whose answer changed the rule, or whose rule the validator
  refused has no answer here, and is counted apart.
- **A listed rule is placed** when the answer cites it in `beats` or in
  `loses_to`, as the loop reads a citation (`authorship/protocol.py`'s
  `unplaced`). **An unplaced answer** leaves at least one listed rule without a
  side, and the round refuses its draft.

**An unplaced answer's class:**
- **the ticket's rules alone**: both kinds listed, and it placed exactly the
  ticket's rules;
- **the others alone**: both kinds listed, and it placed exactly the others;
- **none placed**;
- **some placed**: any other.

An answer **sets the ticket's rules apart** when it is of the first two
classes, which only a list of both kinds allows. At an impasse no rule of the
base matches the ticket, so no listed rule does (gate 4), and no answer there
sets them apart.

**What is read beside:**
- every class by plan, arm, run, cause, the list's length (1, 2 to 5, 6 to 10,
  11 or more, the bands four of the five FINDINGS read, the fifth's runs among
  them) and the kinds the list holds;
- the rounds that listed both kinds, by how many of the ticket's rules the list
  held: one, two, or three or more;
- pooled over the unplaced answers that listed both kinds, the share of the
  ticket's rules the answers placed, and the share of the others;
- at reported errors, of the answered rounds that listed two rules or more, the
  share unplaced where both kinds were listed and where the ticket matches none
  of the listed rules, and by the list's length;
- at a reported error, whether the rule that decided the ticket was listed;
- the sides the answers that set the ticket's rules apart gave the rules they
  placed: `beats`, `loses_to`, or both;
- every citation an unplaced answer made outside its list: an identifier of the
  manual, `H01` to `H29`; a rule of the base the round did not list; or anything
  else;
- every unplaced answer, with its run, ticket, cause, list, the ticket's rules,
  the rules it placed, the citations outside its list, and its class.

**It reads no truth and no text**: no label, note or reasoning. A class says
what an answer placed, not why. 1951's answer, which `FINDINGS_MISSING.md` read
by its text, is *some placed* here.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. **The runs.** The 27 records are the five plans' runs of those arms, three
     from `PLAN_PLACEMENT.md` and six from each other plan; each is its arm's
     protocol; and its plan's Stage C rebuilt each from its record
     (`rebuilt_is_the_run`).
  2. **The answers are the records'.** At every round the escalation's list is
     its first call's, and the rules v1c kept are the list's. At every answered
     round the rules the answer leaves without a side, recomputed from its
     payload, are the record's, and its verdict is *born* where it leaves none
     and *unplaced* where it leaves some. No round without an answer is born.
  3. **The lists are v1c's.** Every listed rule is a rule of the base born
     before the ticket, of another queue than the draft, crossing the draft or
     equal to it, and listed once.
  4. **At an impasse the ticket matches no listed rule.**
  5. **The six rounds are `gain.json`'s.** At the six tickets `missing/gain.py`'s
     added part read, both runs' rounds give the lists, the ticket's rules, the
     rules placed and those left without a side that `gain.json` keeps.

It refuses to write if any gate fails, and while the plan is unsigned, like
every writer of the package. `--dry-run` runs the gates, prints pass or fail
alone, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
  Q1. **Where it can, an unplaced answer often sets the ticket's rules apart.**
      Of the unplaced answers that listed both kinds, at least a third set them
      apart.
  Q2. **The ticket's rules are the ones placed.** Pooled over the unplaced
      answers that listed both kinds, the share of the ticket's rules placed is
      above the share of the others placed.
  Q3. **Not one plan's.** At least four of the five plans hold an answer that
      sets the ticket's rules apart.
  Q4. **Not most of the unplaced answers.** Of every unplaced answer, fewer than
      half set the ticket's rules apart.
  Q5. **Listing the ticket's rules makes a round unplaced more often.** At
      reported errors, of the answered rounds that listed two rules or more, the
      share unplaced is higher where both kinds were listed than where the ticket
      matches none of the listed rules.

A share over nothing has no value, and a clause that reads one fails.

**The drafter's account.**
- **Q4, trusted most.** Most unplaced answers cannot set the ticket's rules
  apart. A list of one rule never holds both kinds, and four of the five
  FINDINGS table 30 of their 118 unplaced answers at lists of one rule. At an
  impasse no listed rule matches the ticket. At a reported error the rule that
  decided it matches it, but v1c lists that rule only where it crosses the draft
  on a region not yet governed: a rule nested in the draft, or holding it, is
  left out, and v1r's first call nests its draft in that rule about half the
  time (`FINDINGS_REPORTED.md`, *Why the loop's first call nests*). The drafter
  expects fewer than half of the unplaced answers to list both kinds at all.
- **Q2.** At a reported error the ticket's rules hold the rule that decided it
  wrongly, wherever it is listed, and an answer drafted for the ticket has that
  rule's ticket in front of it. The drafter expects an answer that leaves rules
  out to leave those its ticket does not touch. 1951 is the counter-case: its
  answer left the four the ticket matches. In the three rounds the drafter has
  seen that listed both kinds and left the draft unplaced, the answers placed 5
  of the 9 ticket's rules and 1 of the 41 others.
- **Q3.** Every arm's runs left between 10 and 23 answers unplaced, by their
  FINDINGS, and the two that set the ticket's rules apart that the drafter knows
  are this plan's. A habit of reading the round for its ticket should belong to
  the model and the round, which the five plans share, and not to one plan's
  first call.
- **Q1.** Of the three rounds above, two set the ticket's rules apart, at 954
  and 513, and one did not, at 1951. They were chosen by where `missing/gain.py`'s
  chains met them, not at random. The drafter expects fewer than two in three
  over the 27 runs, and a third or more.
- **Q5, the bet.** An answer that reads the round for its ticket places the
  listed rules the ticket matches and leaves the rest. Where the list holds none
  of them, the same reading leaves every rule, and the round is unplaced too: the
  reading alone gives both kinds of list one rate. The drafter bets that a rule
  the ticket matches, listed beside others, draws the answer to the ticket more
  often than a list the ticket never meets. Lists of both kinds are longer as
  well, and the five FINDINGS do not show the unplaced share rising with the
  list's length; under v1d it did not.

**What the drafter had seen**:
- `FINDINGS_MISSING.md`'s *The placement rounds, the drafts and the edges*,
  *Each row's runs*, *The six runs* and its POST-RUN section whole, with the six
  rounds' counts and what their answers did; and the placement-round tables of
  `FINDINGS_PLACEMENT.md`, `FINDINGS_WHOLE.md`, `FINDINGS_IMPASSE.md` and
  `FINDINGS_REPORTED.md`: rounds sent, rules listed and left out, unplaced
  answers by run and by the list's length. Also `FINDINGS_REPORTED.md`'s
  POST-RUN section on why the loop's first call nests, and the items `STATUS.md`
  and `IDEAS.md` carry on `PLAN_MISSING.md`, `PLAN_DEFAULT.md` and
  `PLAN_REPORTED.md`;
- the code of `placement/protocol.py`'s `listing_of`, `relation` and
  `propose_v1c`, of `authorship/protocol.py`'s `citations`, `unplaced` and
  verdicts, of v2b's placement template, and of `missing/gain.py` whole, its
  `round_at` above all. Also the loaders of `impasse/draws.py` and
  `reported/gain.py`, `fidelity/replay.py`'s `rule_from`, `edges/rebuild.py`'s
  `births`, `placement/oncall.py`'s `draft_ext`, and the helpers this module
  calls;
- the field names of a loop record, an escalation, its calls and an answer, read
  in this plan's `loop_smoke.json`, with that run's verdicts and causes by name
  and how many of its escalations sent a placement call; the key names of the
  five plans' `score.json`, and that each rebuilt every run; and the key names of
  `gain.json`'s six rounds, with their tickets and runs.

**What the drafter had not seen**: any list, answer, citation or class of the
27 runs beyond the six rounds `FINDINGS_MISSING.md` tables; any count of rounds
or answers by the kinds their list holds or by cause; and
`results_missing/rounds.json`, which did not exist.

The dry run ran before the expectation was committed, and printed pass or fail
alone.

--------------------------------------------------------------------------
ADDED AFTER THE FIRST RUN
--------------------------------------------------------------------------
The first run's record counted 35 unplaced answers that cited an identifier of
the manual, 30 of them answers that placed no listed rule. Read in its rows, 29
of those 30 cited `H13`, and every one of the 29 listed `R0001`. So this part,
added after that run, reads:
- **each run's first rule**, the earliest born and the lowest identifier among
  those, grouped by its queue, its conditions and its birth;
- **the rounds that listed it**: how many came back, how many answers left it
  without a side, how many of those cited an identifier of the manual, which
  identifiers on which side, and where those answers fall, by class, cause,
  plan and the list's length, with their runs and their latest ticket;
- **every identifier of the manual the unplaced answers cited**, each counted
  once an answer.

It carries no expectation, and no clause was changed. It reads no truth either:
which line of the manual a rule's conditions are is read outside the module.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Asked for by Sergi on 2026-12-06, after `missing/gain.py`'s
reading. The expectation above was written and committed before the reading
ran. Not a signed row, not on `STATUS.md`'s scoreboard, not a calibration event.
Zero API calls.

Usage:  python3 -m missing.rounds --dry-run   # gates 1 to 5; writes nothing
        PYTHONHASHSEED=0 python3 -m missing.rounds
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from harness.provenance import describe, environment

from authorship import protocol as e
from fidelity.replay import rule_from
from impasse import plan as im_plan
from manual import instrument as MI
from placement import oncall as PO
from placement import plan as pl_plan
from placement import protocol as PP
from reported import plan as rp_plan
from reuse import structure as st
from whole import plan as whole_plan

from . import gain as G
from . import plan

F = Fraction
load, private, jsonable = G.load, G.private, G.jsonable

# The five plans, the block their Stage C keeps its runs in, and how many runs of
# a v1c round each holds.
PLANS = (("placement", pl_plan, "PL-g", 3), ("whole", whole_plan, "WR-g", 6),
         ("impasse", im_plan, "IM-g", 6), ("reported", rp_plan, "RP-g", 6),
         ("missing", plan, "MS-g", 6))
V1C_ROUND = ("v1c", "v1d", "v1n", "v1r", "v1m")      # v1b's round lists nested rules too
N_RUNS = 27
IMPASSE, CONFLICT, ERROR = plan.IMPASSE, plan.CONFLICT, plan.ERROR
CAUSES = (IMPASSE, CONFLICT, ERROR)

TICKET_ALONE, OTHERS_ALONE = "the_ticket_s_rules_alone", "the_others_alone"
NONE_PLACED, SOME_PLACED = "none_placed", "some_placed"
CLASSES = (TICKET_ALONE, OTHERS_ALONE, NONE_PLACED, SOME_PLACED)
APART = (TICKET_ALONE, OTHERS_ALONE)

BOTH, TICKET_ONLY, OTHERS_ONLY = "both_kinds", "the_ticket_s_rules_only", "the_others_only"
KINDS = (BOTH, TICKET_ONLY, OTHERS_ONLY)
BANDS = ("1", "2-5", "6-10", "11+")

MANUAL, BASE_RULE, ELSE = "an_identifier_of_the_manual", "a_rule_not_listed", "anything_else"
OUTSIDE = (MANUAL, BASE_RULE, ELSE)
MANUAL_ID = re.compile(r"^H\d{2}$")
BEATS, LOSES_TO, BOTH_SIDES = "beats", "loses_to", "both"

THIRD, HALF = F(1, 3), F(1, 2)
LEAST_PLANS = 4

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-06, after missing/gain.py's reading. The "
    "expectation was written and committed before the reading ran. Not a signed row, not on "
    "STATUS.md's scoreboard, not a calibration event. Zero API calls.")
ADDED = (
    "Added after the first run, with no expectation: each run's first rule, the rounds that "
    "listed it, the answers that left it without a side and cited an identifier of the manual, "
    "and every identifier of the manual the unplaced answers cited.")


def record_path() -> Path:
    return plan.OUT / "rounds.json"


def ratio(part: int, whole: int) -> Fraction | None:
    return F(part, whole) if whole else None


def count(part: int, whole: int) -> dict[str, Any]:
    """A share with its two counts, since a fraction the record keeps is reduced."""
    return {"of": whole, "count": part, "share": ratio(part, whole)}


def band(n: int) -> str:
    return "1" if n == 1 else "2-5" if n <= 5 else "6-10" if n <= 10 else "11+"


# ---------------------------------------------------------------------------
# The runs
# ---------------------------------------------------------------------------

def schedule() -> list[tuple[str, Any, str, int]]:
    """Every run of a v1c round: its plan's key and module, its arm and rep."""
    return [(key, mod, arm, rep) for key, mod, _, _ in PLANS for arm, rep in mod.schedule()
            if arm in V1C_ROUND]


def read_run(key: str, mod: Any, arm: str, rep: int, rec: dict) -> dict[str, Any]:
    """A run's rules, each with its queue, its birth and its extension, and its
    escalations and rows."""
    space = MI.space()
    rules: dict[str, dict[str, Any]] = {}
    for d in rec["rules"]:
        r = rule_from(d)
        rules[r.rule_id] = {"rule": r, "action": r.action, "born_at": d["born_at"],
                            "ext": space.extension(r.conditions)}
    return {"name": f"{key}/{mod.tag(arm, rep)}", "plan": key, "arm": arm, "rep": rep,
            "tag": mod.tag(arm, rep), "record": rec, "rules": rules,
            "escalations": list(rec["escalations"]),
            "rows": {r["idx"]: r for r in rec["records"]}}


def read_runs() -> dict[str, dict[str, Any]]:
    out = {}
    for key, mod, arm, rep in schedule():
        run = read_run(key, mod, arm, rep, load(mod.run_path(arm, rep)))
        out[run["name"]] = run
    return out


def stage_cs() -> dict[str, dict[str, Any]]:
    """Each plan's Stage C, by run."""
    return {key: load(mod.score_path())[block]["runs"] for key, mod, block, _ in PLANS}


# ---------------------------------------------------------------------------
# A round
# ---------------------------------------------------------------------------

def answer_call(esc: dict) -> dict | None:
    """The placement call, where it came back with the same rule: the record then
    keeps the listed rules its answer left without a side."""
    c1 = next((c for c in esc.get("calls") or [] if c.get("round") == 1), None)
    if c1 is None or c1.get("payload") is None or "unplaced" not in c1:
        return None
    return c1


def kinds_of(ticket_rules: list[str], others: list[str]) -> str:
    if ticket_rules and others:
        return BOTH
    return TICKET_ONLY if ticket_rules else OTHERS_ONLY


def class_of(ticket_rules: list[str], others: list[str], placed: list[str]) -> str:
    """An unplaced answer's class."""
    p = set(placed)
    if ticket_rules and others and p == set(ticket_rules):
        return TICKET_ALONE
    if ticket_rules and others and p == set(others):
        return OTHERS_ALONE
    return NONE_PLACED if not p else SOME_PLACED


def side_of(rid: str, beats: set[str], loses: set[str]) -> str:
    if rid in beats and rid in loses:
        return BOTH_SIDES
    return BEATS if rid in beats else LOSES_TO


def outside_of(ref: str, listed: list[str], rules: dict[str, Any]) -> str | None:
    """What a citation outside the list is, or None for a listed rule."""
    if ref in listed:
        return None
    if MANUAL_ID.match(ref):
        return MANUAL
    return BASE_RULE if ref in rules else ELSE


def round_of(run: dict[str, Any], esc: dict) -> dict[str, Any] | None:
    """A round: its list, the ticket's rules and the others, and its answer; None
    for an escalation that sent no placement call."""
    listed = list(esc.get("listed") or [])
    if not listed:
        return None
    idx, rules = esc["idx"], run["rules"]
    case = MI.corpus()[idx]
    ticket_rules = [rid for rid in listed if rid in rules and rules[rid]["rule"].matches(case)]
    others = [rid for rid in listed if rid not in ticket_rules]
    decided = run["rows"].get(idx, {}).get("engine_rule") if esc["kind"] == ERROR else None
    row: dict[str, Any] = {
        "run": run["name"], "plan": run["plan"], "arm": run["arm"], "ticket": idx,
        "cause": esc["kind"], "verdict": esc.get("verdict"), "listed": listed,
        "band": band(len(listed)), "ticket_rules": ticket_rules, "others": others,
        "kinds": kinds_of(ticket_rules, others), "decided_by": decided,
        "decided_by_listed": decided in listed if decided else None, "answer": None}
    c1 = answer_call(esc)
    if c1 is None:
        return row
    payload = c1["payload"]
    left = list(c1["unplaced"])
    placed = [rid for rid in listed if rid not in left]
    beats, loses = set(e.citations(payload, "beats")), set(e.citations(payload, "loses_to"))
    outside = []
    for d in ("beats", "loses_to"):
        for ref in e.citations(payload, d):
            k = outside_of(ref, listed, rules)
            if k is not None:
                outside.append({"cited": ref, "in": d, "is": k})
    row["answer"] = {
        "placed": placed, "left_without_a_side": left,
        "sides": {rid: side_of(rid, beats, loses) for rid in placed},
        "cited_outside_the_list": outside,
        "class": class_of(ticket_rules, others, placed) if left else None}
    return row


def read_rounds(runs: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    out = []
    for run in runs.values():
        for esc in run["escalations"]:
            r = round_of(run, esc)
            if r is not None:
                out.append(r)
    return out


def answered(r: dict[str, Any]) -> bool:
    return r["answer"] is not None


def unplaced(r: dict[str, Any]) -> bool:
    return answered(r) and bool(r["answer"]["left_without_a_side"])


def apart(r: dict[str, Any]) -> bool:
    return unplaced(r) and r["answer"]["class"] in APART


# ---------------------------------------------------------------------------
# The reading
# ---------------------------------------------------------------------------

def tally(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Rounds, answers, unplaced answers and their classes."""
    un = [r for r in rows if unplaced(r)]
    return {"rounds": len(rows), "answered": sum(answered(r) for r in rows),
            "without_an_answer": {v: sum(1 for r in rows if not answered(r) and r["verdict"] == v)
                                  for v in sorted({r["verdict"] for r in rows if not answered(r)},
                                                  key=str)},
            "unplaced": len(un), "classes": {c: sum(r["answer"]["class"] == c for r in un)
                                            for c in CLASSES},
            "set_apart": sum(apart(r) for r in un),
            "unplaced_listing_both_kinds": sum(r["kinds"] == BOTH for r in un)}


def by(rows: list[dict[str, Any]], key: str, order: tuple | list) -> dict[str, Any]:
    return {k: tally([r for r in rows if r[key] == k]) for k in order}


def rule_shares(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Pooled over the unplaced answers that listed both kinds, the ticket's
    rules placed and the others placed."""
    both = [r for r in rows if unplaced(r) and r["kinds"] == BOTH]
    tm = sum(len(r["ticket_rules"]) for r in both)
    pm = sum(len(set(r["answer"]["placed"]) & set(r["ticket_rules"])) for r in both)
    to = sum(len(r["others"]) for r in both)
    po = sum(len(set(r["answer"]["placed"]) & set(r["others"])) for r in both)
    return {"answers": len(both), "the_ticket_s_rules": count(pm, tm),
            "the_others": count(po, to)}


def at_errors(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """At reported errors, of the answered rounds that listed two rules or more,
    the share unplaced by the kinds the list holds, and by its length."""
    err = [r for r in rows if r["cause"] == ERROR and answered(r) and len(r["listed"]) >= 2]

    def share(rs):
        return count(sum(unplaced(r) for r in rs), len(rs))
    return {k: {"all": share([r for r in err if r["kinds"] == k]),
                "by_length": {b: share([r for r in err if r["kinds"] == k and r["band"] == b])
                              for b in BANDS[1:]}}
            for k in KINDS}


def decided_listed(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """At reported errors, whether the rule that decided the ticket was listed,
    over every round and over the unplaced answers, by class."""
    err = [r for r in rows if r["cause"] == ERROR and r["decided_by"]]
    un = [r for r in err if unplaced(r)]
    return {"rounds": count(sum(bool(r["decided_by_listed"]) for r in err), len(err)),
            "unplaced": {c: count(sum(bool(r["decided_by_listed"]) for r in un
                                      if r["answer"]["class"] == c),
                                  sum(r["answer"]["class"] == c for r in un))
                         for c in CLASSES}}


def sides(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """The sides the answers that set the ticket's rules apart gave the rules they
    placed."""
    out = {}
    for c in APART:
        got = [s for r in rows if unplaced(r) and r["answer"]["class"] == c
               for s in r["answer"]["sides"].values()]
        out[c] = {s: got.count(s) for s in (BEATS, LOSES_TO, BOTH_SIDES)}
    return out


def outside(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """The unplaced answers that cited something outside their list, by what it
    was, overall and by class."""
    un = [r for r in rows if unplaced(r)]

    def cited(rs, k):
        return sum(any(x["is"] == k for x in r["answer"]["cited_outside_the_list"]) for r in rs)
    return {"answers": len(un),
            "citing_outside": sum(bool(r["answer"]["cited_outside_the_list"]) for r in un),
            "by_what": {k: cited(un, k) for k in OUTSIDE},
            "by_class": {c: {k: cited([r for r in un if r["answer"]["class"] == c], k)
                             for k in OUTSIDE} for c in CLASSES}}


def by_matched(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Every round that listed both kinds, tallied by how many of the ticket's
    rules its list held."""
    both = [r for r in rows if r["kinds"] == BOTH]
    keys = {"1": lambda n: n == 1, "2": lambda n: n == 2, "3+": lambda n: n >= 3}
    return {k: tally([r for r in both if f(len(r["ticket_rules"]))]) for k, f in keys.items()}


def unplaced_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{"run": r["run"], "ticket": r["ticket"], "cause": r["cause"],
             "listed": r["listed"], "the_ticket_s_rules": r["ticket_rules"],
             "placed": r["answer"]["placed"], "sides": r["answer"]["sides"],
             "cited_outside_the_list": r["answer"]["cited_outside_the_list"],
             "decided_by": r["decided_by"], "class": r["answer"]["class"]}
            for r in rows if unplaced(r)]


def read_everything(runs: dict[str, dict[str, Any]], rows: list[dict[str, Any]]) -> dict[str, Any]:
    arms = sorted({(r["plan"], r["arm"]) for r in rows})
    return {
        "all": tally(rows),
        "by_plan": by(rows, "plan", [k for k, _, _, _ in PLANS]),
        "by_arm": {f"{p}/{a}": tally([r for r in rows if (r["plan"], r["arm"]) == (p, a)])
                   for p, a in arms},
        "by_run": by(rows, "run", list(runs)),
        "by_cause": by(rows, "cause", CAUSES),
        "by_length": by(rows, "band", BANDS),
        "by_kinds": by(rows, "kinds", KINDS),
        "by_how_many_of_the_ticket_s_rules": by_matched(rows),
        "rule_shares": rule_shares(rows),
        "at_reported_errors": at_errors(rows),
        "the_rule_that_decided": decided_listed(rows),
        "the_sides_of_the_answers_that_set_apart": sides(rows),
        "citations_outside_the_list": outside(rows),
        "unplaced_answers": unplaced_rows(rows),
    }


# ---------------------------------------------------------------------------
# Added after the first run: each run's first rule, and the manual's identifiers
# ---------------------------------------------------------------------------

def first_rule(run: dict[str, Any]) -> str:
    """A run's first rule: the earliest born, the lowest identifier among those."""
    return min(run["rules"], key=lambda rid: (run["rules"][rid]["born_at"], rid))


def conditions_of(rule: Any) -> list[list[Any]]:
    return [[c.attr, c.op, c.value] for c in rule.conditions]


def manual_cited(r: dict[str, Any]) -> list[dict[str, Any]]:
    """An answer's citations of an identifier of the manual, in its order."""
    return [x for x in r["answer"]["cited_outside_the_list"] if x["is"] == MANUAL]


def identifier_sides(rs: list[dict[str, Any]]) -> dict[str, dict[str, int]]:
    """Each identifier of the manual the answers cited, with the side each answer
    gave it, counted once an answer."""
    out: dict[str, dict[str, int]] = {}
    for r in rs:
        cited = manual_cited(r)
        beats = {x["cited"] for x in cited if x["in"] == BEATS}
        loses = {x["cited"] for x in cited if x["in"] == LOSES_TO}
        for i in dict.fromkeys(x["cited"] for x in cited):
            out.setdefault(i, {BEATS: 0, LOSES_TO: 0, BOTH_SIDES: 0})[side_of(i, beats, loses)] += 1
    return dict(sorted(out.items(), key=lambda kv: (-sum(kv[1].values()), kv[0])))


def first_rules(runs: dict[str, dict[str, Any]], rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Each run's first rule, grouped by its queue, its conditions and its birth;
    the rounds that listed it, the answers that left it without a side, those of
    them that cited an identifier of the manual, and where those answers fall."""
    firsts = {name: first_rule(run) for name, run in runs.items()}
    groups: dict[str, dict[str, Any]] = {}
    for name, run in runs.items():
        rid = firsts[name]
        r = run["rules"][rid]
        conds = conditions_of(r["rule"])
        g = groups.setdefault(json.dumps([r["action"], conds, r["born_at"]], default=str),
                              {"queue": r["action"], "conditions": conds,
                               "born_at": r["born_at"], "ids": [], "runs": []})
        if rid not in g["ids"]:
            g["ids"].append(rid)
        g["runs"].append(name)
    listing = [r for r in rows if firsts[r["run"]] in r["listed"]]
    ans = [r for r in listing if answered(r)]
    left = [r for r in ans if firsts[r["run"]] in r["answer"]["left_without_a_side"]]
    citing = [r for r in left if manual_cited(r)]
    return {
        "the_first_rules": sorted(groups.values(), key=lambda g: (-len(g["runs"]), g["runs"][0])),
        "the_rounds_that_listed_it": len(listing),
        "answered": len(ans),
        "left_it_without_a_side": count(len(left), len(ans)),
        "of_those_citing_an_identifier_of_the_manual": count(len(citing), len(left)),
        "the_identifiers_they_cited": identifier_sides(citing),
        "those_answers": {
            "of_every_unplaced_answer": count(len(citing), sum(unplaced(r) for r in rows)),
            "classes": {c: sum(r["answer"]["class"] == c for r in citing) for c in CLASSES},
            "causes": {c: sum(r["cause"] == c for r in citing) for c in CAUSES},
            "plans": {k: sum(r["plan"] == k for r in citing) for k, _, _, _ in PLANS},
            "lengths": {b: sum(r["band"] == b for r in citing) for b in BANDS},
            "runs": len({r["run"] for r in citing}),
            "the_latest_ticket": max((r["ticket"] for r in citing), default=None)},
    }


def manual_identifiers(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Every identifier of the manual the unplaced answers cited, with its side,
    each counted once an answer."""
    citing = [r for r in rows if unplaced(r) and manual_cited(r)]
    return {"answers": len(citing), "by_identifier": identifier_sides(citing)}


def added_after_the_first_run(runs: dict[str, dict[str, Any]],
                              rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {"what": ADDED, "the_first_rule": first_rules(runs, rows),
            "the_manual_s_identifiers": manual_identifiers(rows)}


# ---------------------------------------------------------------------------
# What is expected
# ---------------------------------------------------------------------------

def expectation(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    un = [r for r in rows if unplaced(r)]
    both = [r for r in un if r["kinds"] == BOTH]
    q1 = ratio(sum(apart(r) for r in both), len(both))
    shares = rule_shares(rows)
    sm, so = shares["the_ticket_s_rules"]["share"], shares["the_others"]["share"]
    plans_apart = sorted({r["plan"] for r in un if apart(r)})
    q4 = ratio(sum(apart(r) for r in un), len(un))
    err = at_errors(rows)
    ra, rb = err[BOTH]["all"]["share"], err[OTHERS_ONLY]["all"]["share"]
    return [
        {"clause": "Q1", "what": "of the unplaced answers that listed both kinds, at least a "
                                 "third set the ticket's rules apart",
         "reading": count(sum(apart(r) for r in both), len(both)),
         "holds": q1 is not None and q1 >= THIRD},
        {"clause": "Q2", "what": "pooled over the unplaced answers that listed both kinds, the "
                                 "share of the ticket's rules placed above the others'",
         "reading": shares,
         "holds": sm is not None and so is not None and sm > so},
        {"clause": "Q3", "what": "at least four of the five plans hold an answer that sets the "
                                 "ticket's rules apart",
         "reading": {"plans": plans_apart},
         "holds": len(plans_apart) >= LEAST_PLANS},
        {"clause": "Q4", "what": "of every unplaced answer, fewer than half set the ticket's "
                                 "rules apart",
         "reading": count(sum(apart(r) for r in un), len(un)),
         "holds": q4 is not None and q4 < HALF},
        {"clause": "Q5", "what": "at reported errors, of the answered rounds that listed two "
                                 "rules or more, the share unplaced higher where both kinds "
                                 "were listed than where the ticket matches none",
         "reading": {BOTH: err[BOTH]["all"], OTHERS_ONLY: err[OTHERS_ONLY]["all"]},
         "holds": ra is not None and rb is not None and ra > rb},
    ]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def runs_ok(runs: dict[str, dict[str, Any]], stage_c: dict[str, dict[str, Any]]) -> bool:
    """The 27 runs, by plan, each its arm's protocol, each rebuilt by Stage C."""
    if len(runs) != N_RUNS:
        return False
    want = {key: n for key, _, _, n in PLANS}
    got = {key: sum(1 for r in runs.values() if r["plan"] == key) for key in want}
    if got != want:
        return False
    for run in runs.values():
        if run["record"].get("protocol") != run["arm"] or run["arm"] not in V1C_ROUND:
            return False
        stored = stage_c.get(run["plan"], {}).get(run["tag"])
        if not stored or stored.get("rebuilt_is_the_run") is not True:
            return False
    return True


def answers_ok(runs: dict[str, dict[str, Any]]) -> bool:
    """Every list its first call's and v1c's kept rules; every answer's rules
    without a side its payload's; born exactly where it leaves none."""
    seen = 0
    for run in runs.values():
        for esc in run["escalations"]:
            listed = list(esc.get("listed") or [])
            if not listed:
                continue
            c0 = (esc.get("calls") or [{}])[0]
            kept = list(c0.get("unplaced") or [])
            if list(c0.get("listed") or []) != listed or sorted(kept) != sorted(listed):
                return False
            c1 = answer_call(esc)
            if c1 is None:
                if esc.get("verdict") == e.BORN:
                    return False
                continue
            seen += 1
            left = e.unplaced(kept, c1["payload"], set(listed))
            if left != list(c1["unplaced"]):
                return False
            if esc.get("verdict") != (e.UNPLACED if left else e.BORN):
                return False
    return seen > 0


def lists_ok(runs: dict[str, dict[str, Any]]) -> bool:
    """Every listed rule born before the ticket, of another queue, crossing the
    draft or equal to it, and listed once."""
    seen = 0
    space = MI.space()
    for run in runs.values():
        for esc in run["escalations"]:
            listed = list(esc.get("listed") or [])
            if not listed:
                continue
            payload = ((esc.get("calls") or [{}])[0].get("payload")) or {}
            ext = PO.draft_ext(payload, space)
            if ext is None or len(set(listed)) != len(listed):
                return False
            for rid in listed:
                r = run["rules"].get(rid)
                if r is None or r["born_at"] >= esc["idx"] or r["action"] == payload.get("action"):
                    return False
                if PP.relation(r["ext"], ext) not in (PP.CROSSING, PP.EQUAL):
                    return False
            seen += 1
    return seen > 0


def impasses_ok(rows: list[dict[str, Any]]) -> bool:
    at = [r for r in rows if r["cause"] == IMPASSE]
    return bool(at) and all(not r["ticket_rules"] for r in at)


def six_ok(rows: list[dict[str, Any]], gain: dict[str, Any]) -> bool:
    """Both runs' rounds at the six tickets `gain.json`'s added part read."""
    mine = {(r["run"], r["ticket"]): r for r in rows}
    rounds = (gain.get("added_after_the_first_run") or {}).get("rounds") or []
    if len(rounds) != 6:
        return False
    for x in rounds:
        for side in ("the_run_where_it_was_born", "the_run_that_left_it_unplaced"):
            g = x[side]
            r = mine.get((f"missing/{g['run']}", x["ticket"]))
            if r is None or r["listed"] != g["listed"]:
                return False
            if r["ticket_rules"] != g["listed_the_ticket_matches"]:
                return False
            ga = g.get("answer")
            if ga is None or r["answer"] is None:
                return False
            if (r["answer"]["placed"] != ga["placed"]
                    or r["answer"]["left_without_a_side"] != ga["left_without_a_side"]):
                return False
    return True


def facts_of(runs, rows, stage_c, gain) -> dict[str, bool]:
    return {"runs": runs_ok(runs, stage_c), "answers": answers_ok(runs),
            "lists": lists_ok(runs), "impasses": impasses_ok(rows), "six": six_ok(rows, gain)}


def gates(facts: dict[str, bool]) -> list[dict[str, Any]]:
    return [
        {"gate": 1, "what": "the 27 runs of a v1c round, by plan, each its arm's protocol and "
                            "each rebuilt by its plan's Stage C", "passes": facts["runs"]},
        {"gate": 2, "what": "every list its first call's and v1c's kept rules, every answer's "
                            "rules without a side its payload's, born exactly where it leaves "
                            "none", "passes": facts["answers"]},
        {"gate": 3, "what": "every listed rule born before the ticket, of another queue, "
                            "crossing the draft or equal to it, and listed once",
         "passes": facts["lists"]},
        {"gate": 4, "what": "at an impasse the ticket matches no listed rule",
         "passes": facts["impasses"]},
        {"gate": 5, "what": "both runs' rounds at the six tickets gain.json's added part read "
                            "are gain.json's", "passes": facts["six"]},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="How often a v1c round's answer sets the listed "
                                             "rules the ticket matches apart from the rest "
                                             "(POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 5, print pass or fail alone, and write nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"missing/rounds.py writes {record_path()}")
    runs = read_runs()
    rows = read_rounds(runs)
    checked = gates(facts_of(runs, rows, stage_cs(), load(G.record_path())))
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    clauses = expectation(rows)
    got = read_everything(runs, rows)
    record_path().write_text(json.dumps(st._rounded({"_env": environment(), **jsonable(private({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {"runs": {name: str(next(mod.run_path(r["arm"], r["rep"])
                                           for key, mod, _, _ in PLANS if key == r["plan"]))
                            for name, r in runs.items()},
                   "stage_c": {key: str(mod.score_path()) for key, mod, _, _ in PLANS},
                   "gain": str(G.record_path())},
        "surface": "the placement rounds of the 27 runs; the corpus's tickets",
        "constants": {"THIRD": str(THIRD), "HALF": str(HALF), "LEAST_PLANS": LEAST_PLANS,
                      "BANDS": list(BANDS)},
        "gates": checked,
        "expectation": clauses,
        **got,
        "added_after_the_first_run": added_after_the_first_run(runs, rows),
    }))}), indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
