"""
THREE THINGS THE READING OF THE CHANGES LEFT FREE.
`model_edit/changes.py` read why the model's changes in `PLAN_MODEL_EDIT.md`
repair and seldom break: they churn, and the churn ends mostly right.
`FINDINGS_MODEL_EDIT.md` (*Why its changes repair and seldom break*, *What it
does not settle*, items 1 to 3) and `IDEAS.md` (*What `PLAN_MODEL_EDIT.md`
opens*) left three things free on the records:
  1. **which later change undoes a break, and when**: in the same answer, the
     next round or a later ask; at a notice in the broken region or elsewhere;
     and whether the point broken had been right in the base or repaired first;
  2. **why the model nests a rule where the damage is a rule narrowed, widened
     or given another queue**, instead of mending the damaged rule;
  3. **why moves break so much as tried**: which of the orders a move changes
     were the damage's.
Opened at Sergi's word on 2026-12-23. Free on the records. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**Every run is played again from its recorded answers**, as `changes.py` plays
it, and every event read here is held to the one `changes.json` keeps: its form,
what it repaired and broke as tried, the damage it aims at, what the last list
owes it. What this module adds to each event is below. *As tried*, *aims* and
*rows aside* are `changes.py`'s.

**1. When and by what a break is undone.** Each point a made change breaks as
tried goes to the first later change or row that puts it right again, or to no
one.
- **When**: in the same answer; in the next round of the same ask; at a later
  ask; or by a ticket's own row. A later ask is **shown** a break when its new
  notices hold a point the break left broken as the ask began, and every later
  ask that began with some of the break still broken counts as an ask that
  **met** it.
- **By what**: a change that **revises** the rule the break wrote, that is,
  replaces it or a later version of it; a new rule that **nests** strictly
  inside it; or **another**.
- **The point**: right in the base, or wrong in the base and **repaired first**
  by an earlier change. A point no later change puts right is what the last
  list owes, and only a point right in the base is owed.

**2. Why a nest.** The changes made that aim at a rule narrowed (`cut`), widened
(`wide`) or given another queue (`queue`) are split into **nests**,
`changes.py`'s exceptions: new rules wider than a point, strictly inside a rule
of another queue; **mends**, the form that undoes the damage (a widening, a
narrowing, a requeue); and the others. For each is read:
- **What the notice named.** The rules the notice lines of the round named for
  the tickets the change puts right, as `texts.what_it_decides` names them: the
  rule that decided, or every rule of a clash. Whether the change lies strictly
  inside one of them, and whether the damaged rule is one of them.
- **What the reasoning said of a rule**: the codes the sentences that name its
  identifier carry, in the round's reasoning, by a codebook frozen on the
  development set, in English and Spanish: `broad` (too broad, too general,
  demasiado amplio...), `narrow` (too narrow, too specific...), `queue` (wrong
  queue, wrong cola, incorrect action...). A damage's **own fault** is `narrow`
  for a narrowed rule, `broad` for a widened one, `queue` for one given another
  queue. A tens round's reasoning covers every change of its answer: what it
  says of a rule is read for every change of that answer.

**3. Why a move breaks.** Each point a move puts right or wrong as tried goes to
the pair of rules whose order there changed: the first rule, in the list's
order, that the moved rule now beats there, or else the first that now beats it
or no longer loses to it; otherwise to no pair. A pair of the policy's rules, or
of damaged rules carrying their names, is classed by the policy's order and the
base's: the move **restores** an order the base held against the policy,
**inverts** one the base held as the policy does, or agrees with the base either
way (**rights**, **keeps**). A pair with a rule of the model's own or a row, with
a rule the base lacks, or of two rules of one name, is classed by that. Read
apart:
- the moves of a rule a moved damage **displaced**, and the others;
- the rules of another queue that each move **passes** and that cross its rule:
  the move turns their order with it, in the same classes. A rule of the same
  queue, or one in or around it, decides the same with either order.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. every run plays again to its record: the same lists after every round, the
     same rows, the same last list;
  2. inside every round, each change tried here is made or refused as the
     record says, with the refusal's kind, and the round's last list is the
     recorded one;
  3. every event read here gives back `changes.json`'s, field by field;
  4. each break's parts add up to its breakage as tried, and what no later
     change puts right at points the base had right adds up, in each run, to
     the broken traffic `score.json` keeps for it;
  5. each move's pairs add up to what it repairs and breaks as tried.
It refuses to write if any gate fails, and while `PLAN_MODEL_EDIT.md` is
unsigned. `--dry-run` runs the gates over every run, prints only whether each
passed, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**The development set is the smoke run and `tens_unseen`**, the first session
§8 ran: the smoke run alone held four nests and six moves, too few to freeze a
codebook on. Every clause reads the five other sessions' 100 runs: U1, U2 and
U4 in each session, the others pooled. A share over nothing fails the clause
that reads it.

  U1. **A break is undone at a later ask.** In every session, the later asks
      undo more of the breakage as tried than the same answer, the next round
      and the rows together.
  U2. **Where a notice shows it.** In every session, an ask shown a break
      undoes, on average, at least ten times as much of it as an ask that met
      it and was not shown it.
  U3. **By a change on the rule that broke.** At least 1/2 of the breakage
      later changes undo is undone by a change that revises the rule that broke
      it or nests a rule inside it.
  U4. **A repair broken again is undone less** (the bet). In every session, the
      breakage at points the base had right is undone in a larger share than
      the breakage at points repaired first.
  V1. **A move breaks the orders the base had right.** At least 1/2 of what the
      moves break as tried lies at pairs the base held in the policy's order,
      which the move sets against it.
  V2. **Moving the displaced rule breaks little.** The moves of a rule a moved
      damage displaced break, as tried, less for each unit they repair than the
      other moves.
  V3. **The other moves pass few of the damage's pairs.** The moves of a rule no
      moved damage displaced pass at least twice as many rules the base held in
      the policy's order with it as rules it held against it.
  N1. **The model nests in the rule the notice names.** At least 1/2 of the
      nests at a rule narrowed, widened or given another queue lie strictly
      inside a rule the notice named.
  N2. **It reads that rule as too broad.** At least 1/2 of those nests come with
      a reasoning that calls a rule the notice named too broad.
  N3. **And misses a narrowed rule's fault, or a wrong queue.** Of the nests at a
      rule narrowed or given another queue, the list showing it, at most 1/4
      come with a reasoning that says the damaged rule's own fault.

**On the development set**, 24 runs and 338 changes made, rows aside:
- U1: `tens_unseen` 0.7809 against 0.0253, the smoke run 0.2845 against 0.1308;
- U2: `tens_unseen` 394 times, the smoke run 181: the asks not shown a break
  undid 0.0033 and 0.0311 of what the later asks undid, and were 0.5676 and
  0.8537 of the asks that met one;
- U3: 0.7578 of the breakage changes undid;
- U4: `tens_unseen` 0.8227 against 0.5200, and the smoke run 0.3824 against
  0.7199, which fails;
- V1: 0.9264;
- V2: 0.1103 against 1.1596, over 10 moves of a displaced rule and 81 others;
- V3: 206 against 30, 6.87 times;
- N1: 64 of 83, 0.7711; N2: 68 of 83, 0.8193; N3: 1 of 36, 0.0278.
All hold in `tens_unseen`. In the smoke run U4 fails, and N1 and N3 on four
nests and one.

**The drafter's account.** The check holds the noticed tickets, so a change
breaks only where no notice has looked yet, and nothing in its own answer or
round can show it. It is undone when a later notice falls in what it broke. That
notice's line names the rule that took the point, which is mostly the rule the
break wrote or moved, and the model nests an exception in the rule a notice
names, or revises it. A point repaired and then broken again was broken later in
its run, after its repair: in `tens_unseen` that breakage fell at 0.59 of the
run's asks, the rest at 0.25, so fewer asks were left to show it. That is the
bet, U4. In `each` a run asks up to ten times as often, and in the smoke run's
two `each` runs both kinds of breakage fell at about the same point, 0.29 and
0.27, and U4 went the other way.

A move turns its rule's order with every rule of another queue it crosses on its
way. Most moves move a rule other than the one a moved damage displaced: of the
35 moves in the development set that aim at a moved damage, 8 move it. The rules
they cross stood mostly in the policy's order, so they set right pairs against
it, and that is what they break. The moves of the displaced rule cross mostly
the damage's own pairs.

The model nests because it reads the rule the notice names as too broad, and
repairs a rule too broad with an exception nested in it. At a narrowed rule the
rule named is not the damaged one, which no notice in its region can name. At a
rule given another queue it reads the wrong queue as too broad. At a widened
rule the reading is right, and the exception is its way of narrowing. The system
prompt tells it that nested exceptions order themselves.
- **Trusted most**: U1, V1 and V3, then U2, V2 and N1.
- **N2 and N3 rest on a codebook** frozen on one session, read sentence by
  sentence, and a tens reasoning covers several changes.
- **U3 is a guess**: after a narrowing another rule takes the point, and what
  undoes that break is mostly another change.
- **U4 is the bet.**

**What the drafter had seen**:
- `FINDINGS_MODEL_EDIT.md` whole, with the reading of the changes and every
  figure it prints, read from `changes.json`: the forms; the changes made by the
  damage they aim at, nests and mends among them, pooled over the six sessions;
  what the moves break for what they repair, pooled; and, by session, the share
  of the breakage as tried the last lists still owe, which is the part left
  broken at points the base had right;
- the development set, read with this module: every change, every note of a
  change aimed at a rule narrowed, widened or given another queue, the first
  1,800 characters of about ten reasonings, and the counts of phrasings of a
  fault over every reasoning in it;
- the system prompt, `model_edit/texts.py`.

**What the drafter had not seen**: any answer, note or reasoning of the five
held-out sessions, and any figure of these three readings on them. The gates
were run over every run before the expectation was committed, printing only
whether each passed.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** The expectation above was written on the smoke run and
`tens_unseen`, and committed before the reading ran on any of the other five
sessions. Not a signed row, not on `STATUS.md`'s scoreboard, not a calibration
event. Zero API calls.

Usage:  python3 -m model_edit.readings --dry-run           # the gates; writes nothing
        PYTHONHASHSEED=0 python3 -m model_edit.readings    # seconds, several processors
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Sequence

from edit import material as M
from edit import runs
from edit.lists import CROSS, INSIDE, Box, Rule, Rules, queue_at, relation
from harness.provenance import describe, environment
from reuse import structure as st

from . import changes as C
from . import loop, material, plan, score, texts

F = Fraction
DEVELOPMENT = ("smoke", "tens_unseen")
HELD_OUT = tuple(s for s in plan.SESSIONS if s not in DEVELOPMENT)
RECORD = plan.OUT / "readings.json"
CHANGES = plan.OUT / "changes.json"

PROVENANCE = (
    "POST-RUN: three readings model_edit/changes.py left free, opened at Sergi's word on "
    "2026-12-23. The expectation was written on the smoke run and tens_unseen and committed "
    "before the reading ran on the other five sessions. Not a signed row, not on STATUS.md's "
    "scoreboard. Zero API calls.")

# The damages a nest is read at, and the form that would undo each.
NESTED_AT = ("cut", "wide", "queue")
MENDS = {"cut": "widen", "wide": "narrow", "queue": "requeue"}

# When a break is undone: by a later change of the same answer, by a change of a
# later round of the same ask, by a change of a later ask whose notices hold a
# point it broke or by one whose notices hold none, or by a ticket's own row; or
# never, at a point the base had right or at one an earlier change had repaired.
WHEN = ("answer", "round", "ask_shown", "ask_unshown", "row", "left_owed", "left_lost")
# Which later change undoes it: one that replaces the rule the break wrote, or a
# later version of it; a new rule strictly inside it; or another.
WHICH = ("revises", "nests", "other")

# What a reasoning says of a rule, read in the sentences that name it by its
# identifier. Frozen on the development set, in English and in Spanish, the two
# languages the reasoning was written in there.
CODES = {
    "broad": re.compile(r"\btoo (?:broad(?:ly)?|general|generic|wide)\b"
                        r"|\boverly (?:broad|general)\b"
                        r"|\bdemasiado (?:ampli[ao]|general)\b", re.I),
    "narrow": re.compile(r"\btoo (?:narrow|specific|restrictive)\b"
                         r"|\boverly (?:narrow|specific|restrictive)\b"
                         r"|\bdemasiado (?:estrech[ao]|espec[ií]fic[ao]|restrictiv[ao])\b", re.I),
    "queue": re.compile(r"\b(?:wrong|incorrect|incorrecta|equivocada)\s+"
                        r"(?:queues?|colas?|actions?|acci[oó]n)\b"
                        r"|\b(?:queue|cola|action)\s+is\s+(?:wrong|incorrect)\b", re.I),
}
# The fault each damage is, in the codes' words.
FAULT = {"cut": "narrow", "wide": "broad", "queue": "queue"}
SENTENCE = re.compile(r"(?<=[.!?])\s+|\n+")


# ---------------------------------------------------------------------------
# A run, played again with what each reading needs
# ---------------------------------------------------------------------------

@dataclass
class Extra:
    """What these readings keep of one event beyond `changes.py`'s `Event`."""
    lineage: int | None = None           # the lineage of the rule it writes
    replaced_lineage: int | None = None  # the lineage of the rule it replaces
    box: Box | None = None               # the region of the rule it writes
    nest: dict[str, Any] | None = None   # what the nesting reading reads of it
    move: dict[str, Any] | None = None   # what the moves reading reads of it


@dataclass
class Played:
    events: list[C.Event]
    extras: list[Extra]
    start: int
    end: int
    notices: dict[int, list[Box]]        # each ask's new notices, at its first round
    ask_start: dict[int, int]            # the first event that came after each ask began
    run: loop.Run


def names_of(pol: M.Policy, b: M.Base) -> dict[Rule, str]:
    """The policy's name of each rule that is one of its rules, or a damaged rule
    of the base."""
    out = {p.rule: p.name for p in b.placed}
    out.update({r: n for n, r in zip(pol.names, pol.rules)})
    return out


def position_after(x: int, at: int | None, ins: int) -> int:
    """Where the rule at `x` of a list stands once the rule at `at` (or none, for
    a new rule) is taken out and one is put in at `ins` of what is left."""
    y = x - (at is not None and x > at)
    return y + (y >= ins)


def insertion(rules: Rules, shown: dict[str, int], moved: dict[str, int],
              replaces: str | None, before: str | None) -> int:
    """Where `loop.placed` put the change's rule."""
    if replaces is not None:
        return moved[replaces]
    return shown[before] if before is not None else len(rules)


def shown_deciders(d: Any, bit: int) -> list[int]:
    """The rules a notice line names at a ticket, as `texts.what_it_decides`
    names them: the first unbeaten rule where the list names a queue, every
    unbeaten rule where they clash, none where no rule matches."""
    by = [k for k, u in enumerate(d.unbeaten) if u & bit]
    return by[:1] if queue_at(d, bit) is not None else by


def names_rule(text: str, k: int) -> bool:
    """Whether a text names the rule shown at `k`, by its identifier."""
    return re.search(rf"(?<![A-Za-z0-9]){texts.identifier(k)}(?![0-9])", text) is not None


def said_of(sentences: Sequence[str], k: int) -> list[str]:
    """The codes the sentences that name the rule shown at `k` carry."""
    named = [x for x in sentences if names_rule(x, k)]
    return sorted(c for c, pat in CODES.items() if any(pat.search(x) for x in named))


def play_again(session: str, i: int, job: material.Job, rec: dict[str, Any], pol: M.Policy,
               b: M.Base, here: int) -> Played:
    """`changes.read_run`, with the lineage of every rule, each round's notices
    and the rules their lines named, and what each move does pair by pair."""
    pts, t = M.points(), M.traffic()
    right = lambda rules: M.agreed(pts.decide(tuple(rules)), pol)
    start = right(job.rules)
    regions = []
    for x in b.damages:
        undone = right(M.Base.rules_of(M.Base.undone(b.placed, [x])))
        regions.append(undone & ~start)
    damaged = {x.after.rule for x in b.damages if x.after is not None}
    named = names_of(pol, b)
    pol_at = {n: k for k, n in enumerate(pol.names)}
    base_at = {p.name: k for k, p in enumerate(b.placed)}
    names = texts.NAMES[job.names]
    rounds = {(a["idx"], rd["round"]): rd for a in rec["asks"] for rd in a["rounds"]}
    displaced = {x.after.rule for x in b.damages if x.kind == "moved"}
    events: list[C.Event] = []
    extras: list[Extra] = []
    notices: dict[int, list[Box]] = {}
    ask_start: dict[int, int] = {}
    cur = [tuple(job.rules), start]
    lin = [list(range(len(job.rules)))]          # each rule's lineage, in the list's order
    rows_lineages: set[int] = set()
    fresh = [len(job.rules)]

    def new_lineage() -> int:
        fresh[0] += 1
        return fresh[0] - 1

    def queue(dd: Any, tk: Box) -> str | None:
        return queue_at(dd, pts.mask(tk))

    def rows_event(rules: Rules, ask: int | None) -> None:
        n = len(rules) - len(cur[0])
        if n <= 0 or tuple(rules[n:]) != cur[0] or not all(C.is_point(r) for r in rules[:n]):
            raise C.Mismatch(f"{session} run {i}: the list moved between rounds by more than rows")
        after = right(rules)
        e = C.Event(session, i, ask, None, None, "row", True, None, rows=n)
        measure(e, cur[1], after)
        events.append(e)
        ids = [new_lineage() for _ in range(n)]
        rows_lineages.update(ids)
        extras.append(Extra())
        lin[0] = ids + lin[0]
        cur[0], cur[1] = tuple(rules), after

    def measure(e: C.Event, before: int, after: int, rules: Rules | None = None,
                trial: Rules | None = None) -> None:
        rep, brk = after & ~before, before & ~after
        e.repairs, e.breaks, e.breaks_arrived = t.of(rep), t.of(brk), t.of(brk & here)
        if rules is not None:
            d0, d1 = pts.decide(rules), pts.decide(trial)
            changed = 0
            for m0, m1 in zip(d0.by_queue, d1.by_queue):
                changed |= m0 ^ m1
            e.reach = t.of(changed)
        else:
            e.reach = e.repairs + e.breaks
        best = max(range(len(regions)), key=lambda k: t.of(regions[k] & rep), default=None)
        if best is not None and regions[best] & rep:
            e.aims, e.aims_kind = best, b.damages[best].kind
        e.masks = {"to_right": rep, "to_wrong": brk}

    def kind_of(rule: Rule, lineage: int) -> str:
        """A rule of the list: a ticket's own row, a rule of the policy as the
        policy has it, a damaged rule of the base, or one the model wrote."""
        if lineage in rows_lineages:
            return "row"
        if rule in pol.rules:
            return "policy"
        return "damaged" if rule in named else "own"

    def pair_entry(what: str, side: str, moved_rule: Rule, mine: str, other: Rule,
                   theirs: str, got: int) -> dict[str, Any]:
        """One pair a move reordered at these points: the moved rule now `above`
        the other, or `below` it. Where both rules carry a name of the policy, by
        the policy's order and by the base's."""
        entry: dict[str, Any] = {"what": what, "side": side, "moved": mine, "other": theirs,
                                 "class": pair_class(moved_rule, mine, other, theirs,
                                                     side == "above"),
                                 "traffic": t.of(got), "arrived": t.of(got & here)}
        return entry

    def pair_class(moved_rule: Rule, mine: str, other: Rule, theirs: str, above: bool) -> str:
        """A pair a move sets in one order: `restores` where the base held it
        against the policy's order and the move sets it in that order, `inverts`
        where the base held it in the policy's order and the move sets it
        against, `rights` and `keeps` where the base and the move agree, in the
        policy's order or against it. `same` where both rules carry one name,
        `absent` where the base lacks one of them, and the other rule's kind,
        `own` or `row`, where either is no rule of the policy's."""
        if mine in ("own", "row") or theirs in ("own", "row"):
            return "row" if "row" in (mine, theirs) else "own"
        a, o = named[moved_rule], named[other]
        if a == o:
            return "same"
        if a not in base_at or o not in base_at:
            return "absent"
        policy_above = pol_at[a] < pol_at[o]
        now = above == policy_above
        base = (base_at[a] < base_at[o]) == policy_above
        return {(True, False): "restores", (False, True): "inverts",
                (True, True): "rights", (False, False): "keeps"}[(now, base)]

    def pairs_of(rules: Rules, trial: Rules, d0: Any, d1: Any, at: int, now: int,
                 masks: dict[str, int]) -> dict[str, Any]:
        """What a move does pair by pair. Each point it puts right or wrong goes to
        the first rule, in the list's order, that the moved rule now beats there,
        or else to the first that now beats it or is no longer beaten by it, or
        else to neither: `indirect`."""
        lineages = lin[0]
        moved_rule = rules[at]
        mine = kind_of(moved_rule, lineages[at])
        to = {x: position_after(x, at, now) for x in range(len(rules)) if x != at}
        back = {y: x for x, y in to.items()}
        passed = [x for x in range(len(rules))
                  if x != at and (x < at) != (to[x] < now)
                  and rules[x].queue != moved_rule.queue
                  and relation(moved_rule.box, rules[x].box) == CROSS]
        out: dict[str, Any] = {
            "from": at, "to": now, "moved": mine, "displaced": moved_rule in displaced,
            "passed": dict(Counter(
                pair_class(moved_rule, mine, rules[x], kind_of(rules[x], lineages[x]),
                           to[x] > now) for x in passed)),
            "pairs": []}
        for what, m in (("repairs", masks["to_right"]), ("breaks", masks["to_wrong"])):
            if not m:
                continue
            wins_after, wins_before = d1.unbeaten[now], d0.unbeaten[at]
            left = m
            for x in range(len(rules)):
                if x == at or not left:
                    continue
                got = left & wins_after & d0.unbeaten[x] & ~d1.unbeaten[to[x]]
                if got:
                    out["pairs"].append(pair_entry(what, "above", moved_rule, mine, rules[x],
                                                   kind_of(rules[x], lineages[x]), got))
                    left &= ~got
            for y in range(len(trial)):
                if y == now or not left:
                    continue
                x = back[y]
                got = left & wins_before & d1.unbeaten[y] & (~wins_after | ~d0.unbeaten[x])
                if got:
                    out["pairs"].append(pair_entry(what, "below", moved_rule, mine, rules[x],
                                                   kind_of(rules[x], lineages[x]), got))
                    left &= ~got
            if left:
                out["pairs"].append({"what": what, "side": None, "moved": mine,
                                     "other": "indirect", "traffic": t.of(left),
                                     "arrived": t.of(left & here)})
        return out

    def answer(idx: int, round_: int, messages: list[dict[str, str]], state: Any) -> Any:
        rd = rounds.get((idx, round_))
        if rd is None:
            raise C.Mismatch(f"{session} run {i}: ask {idx}, round {round_} is not in the record")
        if rd["digest"] != loop.digest(messages):
            raise C.Mismatch(f"{session} run {i}: ask {idx}, round {round_}: another message")
        if tuple(state.rules) != cur[0]:
            rows_event(tuple(state.rules), idx)
        new = list(state.waiting)
        if round_ == 0:
            notices[idx] = [tk for tk, _ in new]
            ask_start[idx] = len(events)
        if rd["failed"]:
            raise loop.Failed("recorded as failed")
        payload = rd["answer"]["payload"]
        reasoning = rd["answer"].get("reasoning") or ""
        sentences = SENTENCE.split(reasoning)
        rules, d = cur[0], pts.decide(cur[0])
        shown_rules = rules                                  # the list the message showed
        deciders = {tk: shown_deciders(d, pts.mask(tk)) for tk, _ in new}
        shown = {texts.identifier(k): k for k in range(len(rules))}
        every = list(state.kept.items()) + list(state.waiting)
        kept = list(state.kept)
        raw = payload.get("changes") if isinstance(payload, dict) else None
        recorded = {c["n"]: c for c in rd["changes"]}
        for n, c in enumerate(raw if isinstance(raw, list) else [], 1):
            want = recorded.get(n)
            note = c.get("note") if isinstance(c, dict) else None
            try:
                rule, replaces, before = loop.read_change(c, shown, names)
            except loop.Refused as r:
                e = C.Event(session, i, idx, round_, n, "invalid" if r.kind == "invalid"
                            else "unknown", False, r.kind)
                if want is None or want["made"] or want["kind"] != r.kind:
                    raise C.Mismatch(f"{session} run {i}: ask {idx}.{round_} change {n} "
                                     f"refused here as {r.kind}, recorded {want}")
                events.append(e)
                extras.append(Extra())
                continue
            at = shown[replaces] if replaces is not None else None
            trial, moved = loop.placed(rules, shown, rule, replaces, before)
            now = insertion(rules, shown, moved, replaces, before)
            if trial[now] != rule:
                raise C.Mismatch(f"{session} run {i}: ask {idx}.{round_} change {n}: "
                                 "its rule is not where it was placed")
            e_dec = pts.decide(trial)
            kind = None
            broken = [(tk, q) for tk, q in every
                      if queue(d, tk) == q and queue(e_dec, tk) != q]
            if broken:
                kind = "breaks"
            elif not any(queue(e_dec, tk) == q and queue(d, tk) != q for tk, q in every):
                kind = "nothing"
            made = kind is None
            if want is None or want["made"] != made or (not made and want["kind"] != kind):
                raise C.Mismatch(f"{session} run {i}: ask {idx}.{round_} change {n} "
                                 f"{'made' if made else kind} here, recorded {want}")
            e = C.Event(session, i, idx, round_, n, C.form_of(rules, rule, at), made, kind,
                        moved=C.moved_place(rules, trial, at,
                                            moved[replaces] if replaces is not None else None),
                        damaged_rule=at is not None and rules[at] in damaged,
                        policy_rule=rule in pol.rules)
            back = [k for k, (was, nw) in enumerate(zip(C.written_back(b, pol, rules),
                                                        C.written_back(b, pol, trial)))
                    if nw and not was and b.damages[k].before.rule == rule]
            e.written_back = back[0] if back else None
            after = right(trial)
            measure(e, cur[1], after, rules, trial)
            events.append(e)
            x = Extra(box=rule.box,
                      replaced_lineage=lin[0][at] if at is not None else None)
            fixed = [tk for tk, q in new if queue(e_dec, tk) == q and queue(d, tk) != q]
            by = sorted({k for tk in fixed for k in deciders.get(tk, [])})
            nest: dict[str, Any] = {
                "fixed": len(fixed),
                "deciders_at": by,
                "in_decider": any(relation(rule.box, shown_rules[k].box) == INSIDE for k in by),
                "said_named": {texts.identifier(k): said_of(sentences, k) for k in by},
                "note": note if isinstance(note, str) else None}
            if e.aims is not None:
                xd = b.damages[e.aims]
                drule = xd.after.rule if xd.after is not None else None
                dat = shown_rules.index(drule) if drule in shown_rules else None
                nest.update({
                    "damaged_at": dat,
                    "damaged_shown": dat is not None,
                    "damaged_decides": dat is not None and dat in by,
                    "said_damaged": said_of(sentences, dat) if dat is not None else None,
                    "in_damaged": dat is not None
                                  and relation(rule.box, shown_rules[dat].box) == INSIDE,
                    "region_new": sum(1 for tk, _ in new if pts.mask(tk) & regions[e.aims]),
                    "region_kept": sum(1 for tk in kept if pts.mask(tk) & regions[e.aims])})
            x.nest = nest
            if e.form == "move":
                x.move = pairs_of(rules, trial, d, e_dec, at, now, e.masks)
            extras.append(x)
            if made:
                order = list(lin[0])
                carried = order.pop(at) if at is not None else new_lineage()
                order.insert(now, carried)
                x.lineage = carried
                lin[0] = order
                rules, d, shown = trial, e_dec, moved
                cur[0], cur[1] = rules, after
        if loop.list_sha(cur[0]) != rd["list_sha"]:
            raise C.Mismatch(f"{session} run {i}: ask {idx}.{round_}: the round's list is not "
                             "the record's")
        return payload

    r = loop.play(pts, job.rules, job.channel, answer, job.size, job.most, names)
    again = r.as_dict()
    for key in ("heard", "rows", "kept", "final", "final_sha"):
        if again[key] != rec[key]:
            raise C.Mismatch(f"{session} run {i}: its {key} is not the record's")
    if tuple(r.rules) != cur[0]:
        rows_event(tuple(r.rules), None)
    if len(lin[0]) != len(cur[0]):
        raise C.Mismatch(f"{session} run {i}: the lineages fell out of step with the list")
    end = cur[1]
    C.owe(events, start, end, here, t.of)
    return Played(events, extras, start, end, notices, ask_start, r)


# ---------------------------------------------------------------------------
# When, where and by what a break is undone
# ---------------------------------------------------------------------------

def undone(played: Played, weigh: Any, mask_of: Any) -> list[dict[str, int] | None]:
    """For each made change that breaks as tried, where each point it broke
    went: to the first later change or row that put it right again, read by when
    (`WHEN`) and by which (`WHICH`), or nowhere, and whether the base had it
    right. An ask is `shown` a break when its new notices hold a point the break
    left broken as the ask began; `asks_met` counts the later asks that began
    with some of it still broken, and `asks_shown` those shown it. `weigh` is
    what a set of points weighs and `mask_of` a ticket's point. None for every
    other event."""
    ev, ex = played.events, played.extras
    made = [k for k, e in enumerate(ev) if e.made]
    shown_at = {a: 0 for a in played.notices}
    for a, tks in played.notices.items():
        for tk in tks:
            shown_at[a] |= mask_of(tk)
    starts = sorted((s, a) for a, s in played.ask_start.items())
    out: list[dict[str, int] | None] = [None] * len(ev)
    for pos, k in enumerate(made):
        e = ev[k]
        broke = e.masks["to_wrong"]
        if e.form == "row" or not broke:
            continue
        got: Counter = Counter()
        got["base_right"] = weigh(broke & played.start)
        got["repaired_first"] = weigh(broke & ~played.start)
        left = broke
        later = [(s, a) for s, a in starts if s > k]
        shown: dict[int, bool] = {}

        def begin(upto: int | None) -> None:
            while later and (upto is None or later[0][0] <= upto):
                _, a = later.pop(0)
                if left:
                    shown[a] = bool(shown_at[a] & left)
                    got["asks_met"] += 1
                    got["asks_shown"] += shown[a]

        for l in made[pos + 1:]:
            begin(l)
            if not left:
                break
            f = ev[l]
            fix = left & f.masks["to_right"]
            if not fix:
                continue
            w = weigh(fix)
            if f.form == "row":
                when = "row"
            elif f.ask == e.ask and f.round == e.round:
                when = "answer"
            elif f.ask == e.ask:
                when = "round"
            else:
                when = "ask_shown" if shown[f.ask] else "ask_unshown"
            got[when] += w
            if f.form != "row":
                if ex[l].replaced_lineage is not None and ex[l].replaced_lineage == ex[k].lineage:
                    which = "revises"
                elif f.form.startswith("new_") and relation(ex[l].box, ex[k].box) == INSIDE:
                    which = "nests"
                else:
                    which = "other"
                got[f"by_{which}"] += w
            got[f"{when}_base_right"] += weigh(fix & played.start)
            left &= ~fix
        begin(None)
        got["left_owed"] = weigh(left & played.start)
        got["left_lost"] = weigh(left & ~played.start)
        out[k] = dict(got)
    return out


# ---------------------------------------------------------------------------
# A session
# ---------------------------------------------------------------------------

# The fields of `changes.py`'s events, which every event read here must repeat.
CHANGES_FIELDS = ("session", "run", "ask", "round", "n", "form", "made", "refused", "moved",
                  "rows", "damaged_rule", "written_back", "policy_rule", "repairs", "breaks",
                  "breaks_arrived", "reach", "aims", "aims_kind", "owed_repaired",
                  "owed_broken", "owed_broken_arrived")
# What the record keeps of each event: what names it, and what these readings read.
RECORD_FIELDS = ("session", "run", "ask", "round", "n", "form", "made", "refused", "aims_kind",
                 "repairs", "breaks", "lineage", "replaced_lineage", "undone", "nest", "move")


def read_one(session: str, i: int, rec: dict[str, Any], here: int) -> dict[str, Any]:
    job, pol, b = C.session_jobs(session)[i]
    p = play_again(session, i, job, rec["runs"][i], pol, b, here)
    t = M.traffic()
    u = undone(p, t.of, M.points().mask)
    events = []
    for e, x, w in zip(p.events, p.extras, u):
        d = e.as_dict()
        d.update({"lineage": x.lineage, "replaced_lineage": x.replaced_lineage,
                  "nest": x.nest, "move": x.move, "undone": w})
        events.append(d)
    return {"session": session, "run": i, "who": str(job.who), "level": job.level,
            "arm": job.arm, "start": t.of(p.start), "end": t.of(p.end),
            "repaired": t.of(p.end & ~p.start), "broken": t.of(p.start & ~p.end),
            "asks": len(p.notices), "events": events}


def _one(args: tuple[str, int]) -> dict[str, Any]:
    session, i = args
    rec = json.loads((plan.SMOKE_PATH if session == "smoke"
                      else plan.session_path(session)).read_text())
    return read_one(session, i, rec, score.arrived())


def read_all(sessions: Sequence[str]) -> dict[str, list[dict]]:
    runs.warm()
    for s in sessions:
        for job, pol, _ in C.session_jobs(s):
            material.labels(pol)
    score.arrived()
    todo = [(s, i) for s in sessions for i in range(len(C.session_jobs(s)))]
    with runs.pool() as workers:
        done = workers.map(_one, todo, chunksize=1)
    read: dict[str, list[dict]] = {s: [] for s in sessions}
    for (s, _), got in zip(todo, done):
        read[s].append(got)
    return read


# ---------------------------------------------------------------------------
# Tallies
# ---------------------------------------------------------------------------

def changes_made(runs_read: Sequence[dict]) -> list[dict]:
    """The changes made, rows aside."""
    return [e for r in runs_read for e in r["events"] if e["made"] and e["form"] != "row"]


def undone_tally(runs_read: Sequence[dict]) -> dict[str, int]:
    """Summed over the changes made: their breakage as tried, by where it went."""
    c: Counter = Counter()
    for e in changes_made(runs_read):
        if e["undone"]:
            c["breaks"] += e["breaks"]
            c.update(e["undone"])
    return dict(sorted(c.items()))


def by_breaker(runs_read: Sequence[dict]) -> dict[str, dict[str, int]]:
    """The same, by the form of the change that broke."""
    by: dict[str, Counter] = defaultdict(Counter)
    for e in changes_made(runs_read):
        if e["undone"]:
            by[e["form"]]["breaks"] += e["breaks"]
            by[e["form"]].update(e["undone"])
    return {f: dict(sorted(c.items())) for f, c in sorted(by.items())}


def timing(runs_read: Sequence[dict]) -> dict[str, F | None]:
    """When the breakage fell: the ask of the change that broke, as a share of
    its run's asks counted from the first, weighed by the traffic broken; for the
    points the base had right and for those repaired first."""
    got: dict[str, list] = {"base_right": [F(0), 0], "repaired_first": [F(0), 0]}
    for r in runs_read:
        for e in changes_made([r]):
            if e["undone"] and r["asks"] > 1:
                for k in got:
                    w = e["undone"].get(k, 0)
                    got[k][0] += F(e["ask"], r["asks"] - 1) * w
                    got[k][1] += w
    return {k: (a / b if b else None) for k, (a, b) in got.items()}


def moves_tally(runs_read: Sequence[dict]) -> dict[str, Any]:
    """The moves made: what they repair and break as tried, by the class of the
    pair each point goes to; and the crossing pairs they pass, by class, for the
    moves of a rule a moved damage displaced and for the others."""
    out: dict[str, Any] = {}
    for key, test in (("displaced", True), ("other", False)):
        ms = [e for e in changes_made(runs_read)
              if e["form"] == "move" and e["move"]["displaced"] == test]
        pairs: dict[str, Counter] = {"repairs": Counter(), "breaks": Counter()}
        passed: Counter = Counter()
        for e in ms:
            for q in e["move"]["pairs"]:
                pairs[q["what"]][q["class"] if q["side"] else "indirect"] += q["traffic"]
            passed.update(e["move"]["passed"])
        out[key] = {"moves": len(ms), "repairs": sum(e["repairs"] for e in ms),
                    "breaks": sum(e["breaks"] for e in ms),
                    "aims": dict(Counter(str(e["aims_kind"]) for e in ms)),
                    "pairs": {w: dict(sorted(c.items())) for w, c in pairs.items()},
                    "passed": dict(sorted(passed.items()))}
    return out


def nests_tally(runs_read: Sequence[dict]) -> dict[str, dict[str, dict[str, int]]]:
    """The changes made that aim at a rule narrowed, widened or given another
    queue: by the damage and by whether each is an exception (`nest`), the form
    that undoes the damage (`mend`) or another form; with what the notice named,
    and what the reasoning said of the rules it named and of the damaged rule."""
    out: dict[str, dict[str, Counter]] = {k: defaultdict(Counter) for k in NESTED_AT}
    for e in changes_made(runs_read):
        k = e["aims_kind"]
        if k not in NESTED_AT:
            continue
        g = ("nest" if e["form"] == "new_exception" else
             "mend" if e["form"] == MENDS[k] else "other")
        n, c = e["nest"], out[k][g]
        c["changes"] += 1
        c["in_decider"] += n["in_decider"]
        c["damaged_decides"] += n["damaged_decides"]
        c["in_damaged"] += n["in_damaged"]
        c["named_broad"] += any("broad" in v for v in n["said_named"].values())
        if n["said_damaged"] is not None:
            c["damaged_shown"] += 1
            c["damaged_own_fault"] += FAULT[k] in n["said_damaged"]
            for code in CODES:
                c[f"damaged_{code}"] += code in n["said_damaged"]
    return {k: {g: dict(sorted(c.items())) for g, c in sorted(v.items())}
            for k, v in out.items()}


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

# The lines of the clauses, fixed with the docstring before any held-out session
# was read.
U2_TIMES = 10                 # an ask shown a break undoes at least this many times one not shown it
U3_LINE = F(1, 2)             # undone by a revision of the rule that broke, or a nest in it: at least
V1_LINE = F(1, 2)             # moves' breakage at pairs they set against the policy: at least
V3_TIMES = 2                  # other moves pass at least this many right pairs for each of the damage's
N1_LINE = F(1, 2)             # nests inside a rule the notice named: at least
N2_LINE = F(1, 2)             # nests whose reasoning calls a rule the notice named too broad: at least
N3_LINE = F(1, 4)             # nests whose reasoning says the damaged rule's own fault: at most


def share(a: Any, b: Any) -> F | None:
    return F(a) / F(b) if b else None


def clauses(read: dict[str, list[dict]], sessions: Sequence[str]) -> list[dict[str, Any]]:
    """U1 to U4, V1 to V3 and N1 to N3 over `sessions`' runs: U1, U2 and U4 in
    each session, the others pooled."""
    every = [r for s in sessions for r in read[s]]
    per = {s: undone_tally(read[s]) for s in sessions}

    def early_later(u: dict[str, int]) -> dict[str, F | None]:
        """Shares of the breakage as tried."""
        return {"early": share(u.get("answer", 0) + u.get("round", 0) + u.get("row", 0),
                               u.get("breaks", 0)),
                "later": share(u.get("ask_shown", 0) + u.get("ask_unshown", 0),
                               u.get("breaks", 0))}

    u1 = {s: early_later(u) for s, u in per.items()}

    def per_ask(u: dict[str, int]) -> dict[str, Any]:
        shown, met = u.get("asks_shown", 0), u.get("asks_met", 0)
        a, b = u.get("ask_shown", 0), u.get("ask_unshown", 0)
        return {"asks_met": met, "asks_shown": shown,
                "asks_unshown_share": share(met - shown, met),
                "undone_unshown_share": share(b, a + b),
                "times": share(share(a, shown) or 0, share(b, met - shown)) if shown else None,
                "holds": shown > 0 and met > shown and a > 0
                         and a * (met - shown) >= U2_TIMES * b * shown}

    u2 = {s: per_ask(u) for s, u in per.items()}
    pooled = undone_tally(every)
    by_change = sum(pooled.get(f"by_{w}", 0) for w in WHICH)
    u3 = share(pooled.get("by_revises", 0) + pooled.get("by_nests", 0), by_change)

    def kinds(u: dict[str, int]) -> dict[str, F | None]:
        br, rf = u.get("base_right", 0), u.get("repaired_first", 0)
        return {"base_right": share(br - u.get("left_owed", 0), br),
                "repaired_first": share(rf - u.get("left_lost", 0), rf)}

    u4 = {s: kinds(u) for s, u in per.items()}
    mv = moves_tally(every)
    both = {w: Counter(mv["displaced"]["pairs"][w]) + Counter(mv["other"]["pairs"][w])
            for w in ("repairs", "breaks")}
    v1 = share(both["breaks"]["inverts"], sum(both["breaks"].values()))
    v2 = {k: share(mv[k]["breaks"], mv[k]["repairs"]) for k in ("displaced", "other")}
    p = mv["other"]["passed"]
    v3 = {"right": p.get("inverts", 0) + p.get("rights", 0),
          "damage": p.get("restores", 0) + p.get("keeps", 0)}
    nt = nests_tally(every)
    nests = [nt[k].get("nest", {}) for k in NESTED_AT]
    n_nests = sum(c.get("changes", 0) for c in nests)
    n1 = share(sum(c.get("in_decider", 0) for c in nests), n_nests)
    n2 = share(sum(c.get("named_broad", 0) for c in nests), n_nests)
    shown_cq = sum(nt[k].get("nest", {}).get("damaged_shown", 0) for k in ("cut", "queue"))
    n3 = share(sum(nt[k].get("nest", {}).get("damaged_own_fault", 0) for k in ("cut", "queue")),
               shown_cq)

    def le(x, line):
        return x is not None and x <= line

    def ge(x, line):
        return x is not None and x >= line

    def u4_holds(v: dict[str, F | None]) -> bool:
        return (v["base_right"] is not None and v["repaired_first"] is not None
                and v["base_right"] > v["repaired_first"])

    return [
        {"clause": "U1", "what": "in every session the later asks undo more of the breakage as "
                                 "tried than the same answer, the next round and the rows together",
         "by_session": u1, "holds": all(v["later"] is not None and v["later"] > v["early"]
                                        for v in u1.values())},
        {"clause": "U2", "what": "in every session an ask shown a break undoes, on average, at least "
                                 "ten times as much of it as an ask not shown it",
         "by_session": u2, "holds": all(v["holds"] for v in u2.values())},
        {"clause": "U3", "what": "at least 1/2 of the breakage later changes undo is undone by a "
                                 "change that revises the rule that broke it or nests a rule in it",
         "undone_by_change": share(by_change, pooled.get("breaks", 0)), "reading": u3,
         "holds": ge(u3, U3_LINE)},
        {"clause": "U4", "what": "in every session the breakage at points the base had right is "
                                 "undone in a larger share than the breakage at points repaired "
                                 "first (the bet)", "by_session": u4,
         "holds": all(u4_holds(v) for v in u4.values())},
        {"clause": "V1", "what": "at least 1/2 of what the moves break as tried lies at pairs the "
                                 "base held in the policy's order, which the move sets against it",
         "reading": v1, "holds": ge(v1, V1_LINE)},
        {"clause": "V2", "what": "the moves of a rule a moved damage displaced break, as tried, less "
                                 "for each unit they repair than the other moves", **v2,
         "moves": {k: mv[k]["moves"] for k in ("displaced", "other")},
         "holds": v2["displaced"] is not None and v2["other"] is not None
                  and v2["displaced"] < v2["other"]},
        {"clause": "V3", "what": "the other moves pass at least twice as many rules the base "
                                 "held in the policy's order with them as rules it held against",
         **v3, "reading": share(v3["right"], v3["damage"]),
         "holds": v3["right"] >= V3_TIMES * v3["damage"] and v3["right"] > 0},
        {"clause": "N1", "what": "at least 1/2 of the nests at a rule narrowed, widened or given "
                                 "another queue lie strictly inside a rule the notice named",
         "nests": n_nests, "reading": n1, "holds": ge(n1, N1_LINE)},
        {"clause": "N2", "what": "at least 1/2 of those nests come with a reasoning that calls a rule "
                                 "the notice named too broad", "nests": n_nests, "reading": n2,
         "holds": ge(n2, N2_LINE)},
        {"clause": "N3", "what": "of the nests at a rule narrowed or given another queue, the list "
                                 "showing it, at most 1/4 come with a reasoning that says its own "
                                 "fault", "nests": shown_cq, "reading": n3, "holds": le(n3, N3_LINE)},
    ]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def gates(read: dict[str, list[dict]], kept: dict[str, Any], stage: dict[str, Any] | None,
          ) -> list[dict[str, Any]]:
    """Gates 1 and 2 are met by reading at all: `play_again` raises `Mismatch`
    where a run or a round does not give back its record. Gate 3 holds every
    event to `changes.json`'s, gate 4 the breakage's parts to the breakage, and
    gate 5 the moves' pairs to what the moves did."""
    theirs = {(r["session"], r["run"]): r for r in kept["runs"]}
    same, whole, paired = True, True, True
    for s, runs_ in read.items():
        for r in runs_:
            w = theirs.get((s, r["run"]))
            same &= (w is not None and len(w["events"]) == len(r["events"])
                     and all(a[k] == b[k] for a, b in zip(r["events"], w["events"])
                             for k in CHANGES_FIELDS))
            left = 0
            for e in r["events"]:
                if e["undone"]:
                    whole &= sum(e["undone"].get(k, 0) for k in WHEN) == e["breaks"]
                    whole &= (e["undone"]["base_right"] + e["undone"]["repaired_first"]
                              == e["breaks"])
                    left += e["undone"].get("left_owed", 0)
                if e["move"]:
                    for what in ("repairs", "breaks"):
                        paired &= sum(q["traffic"] for q in e["move"]["pairs"]
                                      if q["what"] == what) == e[what]
            whole &= left == r["broken"]
            if s != "smoke":
                whole &= stage["readings"]["model"][s][r["run"]]["broken"] == r["broken"]
    return [
        {"gate": 1, "what": "every run plays again to its record", "passes": True},
        {"gate": 2, "what": "inside every round each change is made or refused as recorded, and "
                            "the round's list is the recorded one", "passes": True},
        {"gate": 3, "what": "every event read here gives back changes.json's, field by field",
         "passes": same},
        {"gate": 4, "what": "each break's parts add up to its breakage as tried, and what is left "
                            "broken where the base was right to score.json's broken traffic",
         "passes": whole},
        {"gate": 5, "what": "each move's pairs add up to what it repairs and breaks as tried",
         "passes": paired},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def summary(read: dict[str, list[dict]], sessions: Sequence[str]) -> dict[str, Any]:
    every = [r for s in sessions for r in read[s]]
    return {"undone": undone_tally(every), "by_breaker": by_breaker(every),
            "timing": timing(every), "moves": moves_tally(every), "nests": nests_tally(every),
            "by_session": {s: {"undone": undone_tally(read[s]), "timing": timing(read[s]),
                               "moves": moves_tally(read[s]), "nests": nests_tally(read[s])}
                           for s in sessions}}


def record_of(gate: dict, checked: list[dict], read: dict[str, list[dict]],
              found: list[dict]) -> dict[str, Any]:
    t = M.traffic()
    return {"_env": environment(), **C.jsonable({
        "plan": str(plan.PLAN), "signature": gate, "provenance": PROVENANCE,
        "source": {s: str(plan.SMOKE_PATH if s == "smoke" else plan.session_path(s))
                   for s in read} | {"changes": str(CHANGES)},
        "surface": "the traffic: each of the 134,400 points weighs its probability under "
                   "harness/domain.py's sampling distribution",
        "total": t.total, "development": list(DEVELOPMENT), "held_out": list(HELD_OUT),
        "when": list(WHEN), "which": list(WHICH), "nested_at": list(NESTED_AT),
        "mends": MENDS, "fault": FAULT,
        "codes": {k: v.pattern for k, v in CODES.items()}, "sentence": SENTENCE.pattern,
        "constants": {k: str(v) for k, v in globals().items()
                      if k[0] in "UVN" and k[1].isdigit() and k.isupper()},
        "gates": checked,
        "held_out_summary": summary(read, HELD_OUT),
        "development_summary": summary(read, DEVELOPMENT),
        "expectation": found,
        "development_expectation": clauses(read, DEVELOPMENT),
        "runs": [{**{k: v for k, v in r.items() if k != "events"},
                  "events": [{k: e[k] for k in RECORD_FIELDS} for e in r["events"]]}
                 for s in read for r in read[s]],
    })}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Three readings PLAN_MODEL_EDIT's changes left "
                                             "free (POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run the gates over every run, print only whether each passed; "
                         "writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"model_edit/readings.py writes {RECORD}")
    try:
        read = read_all(DEVELOPMENT + HELD_OUT)
    except C.Mismatch as exc:
        # The dry run reads the held-out sessions before the expectation is
        # committed: it names the run, and nothing its record holds.
        said = str(exc).split(":", 1)[0] + ": no match" if args.dry_run else str(exc)
        sys.exit(f"\nREFUSED: {said}. Nothing was written.\n")
    kept = json.loads(CHANGES.read_text())
    stage = json.loads(plan.SCORE_PATH.read_text())
    checked = gates(read, kept, stage)
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    found = clauses(read, HELD_OUT)
    RECORD.write_text(json.dumps(st._rounded(record_of(gate, checked, read, found)),
                                 indent=1, default=str, ensure_ascii=False) + "\n")
    for c in found:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {RECORD}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
