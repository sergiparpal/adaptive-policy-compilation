"""
WHY THE MODEL'S CHANGES REPAIR AND SELDOM BREAK.
`PLAN_MODEL_EDIT.md` closed on 2026-12-23 with every row held: at a reported
error the loops' own model, writing the changes a damaged list needs, ended above
both free repairs, and where one thing was wrong it almost never harmed.
`FINDINGS_MODEL_EDIT.md` left free *why its changes repair and seldom break*
(*What this does not settle*, item 11; `IDEAS.md`, *What `PLAN_MODEL_EDIT.md`
opens*): which changes write a damage back, which broaden or move a rule, which
are exceptions, and what the check refused. Opened at Sergi's word on
2026-12-23. Free on the records. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**Every run is played again from its recorded answers**, as Stage C played it,
each message held to its recorded digest. Inside each round, each change of the
answer is tried here as `model_edit/loop.py` tries it, on the list as it stood
when the change came, and the list that comes out of the round is held to the
round's recorded digest, change by change made or refused as recorded.

**A change's form** is read off the list it was tried on, by its two keys:
- `replaces` null: a **new rule**. *point* if it fixes all eight attributes, a
  ticket's own row as the model writes one; *exception* if it lies strictly
  inside a rule of the list that names another queue; *other* otherwise.
- `replaces` a rule of the list: the same region and queue is a **move**; the
  same region under another queue, **requeue**; the same queue over a region
  strictly around the old one, **widen**, strictly inside it, **narrow**, and
  any other region, **reshape**; another queue over another region, **recast**.
  Whether the rule changed its place among the others is read apart.

**Written back** is `model_edit/score.py`'s: the change's rule is a damaged
rule of the policy as the policy has it, and a moved one stands between the
policy's rules on either side of it that the list holds.

**What a change does** is read by the policy's truth, by traffic, against the
list it was tried on: the traffic it puts right (*repairs*) and the traffic it
puts wrong (*breaks*). A refused change is read the same way, as if it had been
made: what the check kept out.

**What a run's last list owes to each change.** A point the last list decides
right and the base did not is owed to the last change or row that put it right;
a point the base decided right and the last list does not, to the last change
that put it wrong. So each run's repaired and broken traffic, as Stage C reads
them, is shared out exactly among the changes and the rows. A ticket's own row
puts one point right, its ticket, and is read as one more kind of change.

**Which damage a change aims at.** Each damage has a region, Stage C's: the
traffic the base loses that undoing that damage alone puts right. A change aims
at the damage whose region holds most of what it repairs, if any does.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. every run plays again to its record: the same lists after every round, the
     same rows, the same last list;
  2. inside every round, each change tried here is made or refused as the
     record says, with the refusal's kind, and the round's last list is the
     recorded one;
  3. what each run's last list owes to its changes and rows adds up to the
     repaired and broken traffic `score.json` keeps for that run;
  4. the plan is signed, as every writer of the package checks.
It refuses to write if any gate fails, and while `PLAN_MODEL_EDIT.md` is
unsigned, like every writer of the package. `--dry-run` runs the gates over every
run, prints only whether each passed, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
Every clause reads the six sessions' 120 runs, pooled, but X1, which reads each
session. *Rows aside* leaves out the tickets' own rows. *As tried* reads a change
against the list it was tried on; *owed*, against what the last list owes it.

  X1. **Rows carry little.** In every session, the rows are owed at most 1/20
      of the repaired traffic.
  X2. **Writing a damage back carries a minority of the repair.** The changes
      that write a damage back are owed at most 1/3 of the repaired traffic.
  X3. **The model seldom makes the change that undoes the damage it repairs.**
      Of the made changes, rows aside, that aim at a damage, at most 1/2 have
      the form that undoes its kind: a new rule for a rule left out, a widening
      for a narrowed one, a narrowing for a widened one, a requeue for one given
      another queue, a move for a moved one.
  X4. **Its replacements find the damaged rule.** Of the made changes that
      replace a rule, at least 1/4 replace a rule a damage made.
  X5. **Exceptions break less for what they repair.** The new exceptions are
      owed less broken traffic, for each unit of repaired traffic owed them,
      than the replacing changes together.
  X6. **The check refuses the larger harms.** A change the check refused as
      breaking would have broken, on average and as tried, at least twice the
      traffic a made change broke as tried, rows aside.
  X7. **And keeps out less harm than it lets in.** Summed, the changes refused
      as breaking would have broken less traffic, as tried, than the made
      changes broke as tried.
  X8. **Later changes undo much of what earlier ones break.** The last lists
      owe at most 1/2 of the traffic the made changes broke as tried.
  X9. **What is undone lay where tickets arrive** (the bet). Of the traffic
      the made changes broke as tried, the share at a ticket some arrival had
      is at least twice that share of the traffic the last lists still owe as
      broken.

A share over nothing fails the clause that reads it.

**On the smoke run**, two of `PLAN_EDIT.md`'s bases under both arms and ten
notices a run, 29 changes made, rows aside, and none refused as breaking:
X1 0.0427, X2 0.2643, X3 0.3846 of 26, X4 0.4737 of 19, X5 0.3391 against
0.6026: those hold. X6 has no material, X7 holds with nothing refused, X8 reads
0.5574 and X9 1.3535: those two fail.

**The drafter's account.** The model repairs mostly with rules of its own, few
of them the damaged rule written back, and with exceptions nested in the rule
that decided, which take points from that rule alone and so break little for
what they repair. Its replacements do find the damaged rule more often than one
in four, as told the five kinds. What its changes break as tried is mostly put
right again by later changes and rows, at tickets that arrive after the break
and are noticed: so what the last lists still owe lies where no ticket arrives,
which is what Stage C saw. The check refuses few changes, and the ones it
refuses are large harms, but the harm it lets in is larger than the harm it
keeps out. So the model seldom breaks because the channel shows it its
breakage, not because the check stops it.
- **Trusted most**: X1 and X6, then X2, X4 and X5.
- **X8 and X9 go against the development set**, where they fail. The smoke run
  heard ten notices a run, the sessions up to forty, and the account says later
  notices undo the breakage. X9 is the bet: the arriving tickets hold 0.2295 of
  the traffic, and what the last lists owe there is 0.090 to 0.160 of what they
  owe, by session.
- **X3 and X7 are guesses**, on a development set too small to set them: X7
  held there with nothing refused.

**What the drafter had seen**:
- `FINDINGS_MODEL_EDIT.md` whole and `score.json`'s readings it prints: what
  each session repaired and broke, the share of the breakage at arriving
  tickets, the damages written back, the changes made and refused by kind of
  refusal, and the repair by kind of damage and of error;
- the smoke run, the development set, read with this module: its answers, its
  changes and every figure above;
- one answer of the smoke run's `tens` run on policy 0, whole;
- the share of the traffic the arriving tickets hold, 0.2295 over 1,743
  tickets, which reads the corpus and no run.

**What the drafter had not seen**: any change, answer or reasoning of the six
sessions, and any figure of this reading on them. The gates were run over every
run before the expectation was committed, printing only whether each passed.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** The expectation above was written on the smoke run, which no row
reads, and committed before the reading ran on any of the six sessions. Not a
signed row, not on `STATUS.md`'s scoreboard, not a calibration event. Zero API
calls.

Usage:  python3 -m model_edit.changes --dry-run           # the gates; writes nothing
        PYTHONHASHSEED=0 python3 -m model_edit.changes    # minutes
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Any, Sequence

from edit import material as M
from edit import runs
from edit.lists import AROUND, INSIDE, Rule, Rules, queue_at, relation
from harness.provenance import describe, environment
from reuse import structure as st

from . import loop, material, plan, score, texts

F = Fraction
DEVELOPMENT = ("smoke",)
HELD_OUT = plan.SESSIONS
RECORD = plan.OUT / "changes.json"

NEW_FORMS = ("point", "exception", "other")
REPLACE_FORMS = ("move", "requeue", "widen", "narrow", "reshape", "recast")
FORMS = tuple(f"new_{f}" for f in NEW_FORMS) + REPLACE_FORMS + ("row",)
REFUSALS = ("nothing", "breaks", "unknown", "invalid")
# The change that would undo each kind of damage, read as a form.
UNDOES = {"out": ("new_point", "new_exception", "new_other"), "cut": ("widen",),
          "wide": ("narrow",), "queue": ("requeue",), "moved": ("move",)}

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-23, after PLAN_MODEL_EDIT.md closed. The forms, "
    "the gates and the expectation in the module's docstring were written on the smoke run, "
    "which no row reads, and committed before the reading ran on any of the six sessions. Not "
    "a signed row; no verdict moves.")


# ---------------------------------------------------------------------------
# A change, read
# ---------------------------------------------------------------------------

def is_point(rule: Rule) -> bool:
    return all(b & (b - 1) == 0 for b in rule.box)


def form_of(rules: Rules, rule: Rule, replaces: int | None) -> str:
    """The form of a change tried on `rules`: `replaces` the place of the rule it
    replaces, or None."""
    if replaces is None:
        if is_point(rule):
            return "new_point"
        if any(r.queue != rule.queue and relation(rule.box, r.box) == INSIDE for r in rules):
            return "new_exception"
        return "new_other"
    old = rules[replaces]
    same_queue = old.queue == rule.queue
    if old.box == rule.box:
        return "move" if same_queue else "requeue"
    if not same_queue:
        return "recast"
    rel = relation(rule.box, old.box)
    return {AROUND: "widen", INSIDE: "narrow"}.get(rel, "reshape")


def moved_place(rules: Rules, trial: Rules, at: int | None, now: int | None) -> bool:
    """Whether a replacing change, at `at` in `rules` and `now` in `trial`,
    changed which rules stand above it."""
    if at is None:
        return False
    return tuple(trial[:now]) != tuple(rules[:at])


def written_back(b: M.Base, pol: M.Policy, rules: Sequence[Rule]) -> list[bool]:
    return score.written_back(b, pol, list(rules))


@dataclass
class Event:
    """One change of an answer, made or refused, or one group of rows."""
    session: str
    run: int
    ask: int | None
    round: int | None
    n: int | None                  # its place in the answer; None for rows
    form: str
    made: bool
    refused: str | None
    moved: bool = False
    rows: int = 0
    damaged_rule: bool = False     # it replaces a rule a damage made
    written_back: int | None = None    # the damage it writes back, by index
    policy_rule: bool = False      # it is one of the policy's rules
    repairs: int = 0               # traffic it puts right, on the list it was tried on
    breaks: int = 0                # traffic it puts wrong
    breaks_arrived: int = 0        # of that, at a ticket an arrival had
    reach: int = 0                 # traffic whose decision it changes
    aims: int | None = None        # the damage whose region holds most of what it repairs
    aims_kind: str | None = None
    owed_repaired: int = 0         # of the run's repaired traffic, what is owed to it
    owed_broken: int = 0
    owed_broken_arrived: int = 0
    masks: dict[str, int] = field(default_factory=dict, repr=False)

    def as_dict(self) -> dict[str, Any]:
        return {k: v for k, v in self.__dict__.items() if k != "masks"}


# ---------------------------------------------------------------------------
# A run, played again with each change read
# ---------------------------------------------------------------------------

class Mismatch(Exception):
    """A run played again here does not give back its record."""


@dataclass
class Read:
    events: list[Event]
    start: int                     # the base's right mask
    end: int                       # the last list's right mask
    run: loop.Run


def read_run(session: str, i: int, job: material.Job, rec: dict[str, Any],
             pol: M.Policy, b: M.Base, here: int) -> Read:
    pts, t = M.points(), M.traffic()
    right = lambda rules: M.agreed(pts.decide(tuple(rules)), pol)
    start = right(job.rules)
    regions = []
    for x in b.damages:
        undone = right(M.Base.rules_of(M.Base.undone(b.placed, [x])))
        regions.append(undone & ~start)
    damaged = {x.after.rule for x in b.damages if x.after is not None}
    names = texts.NAMES[job.names]
    rounds = {(a["idx"], rd["round"]): rd for a in rec["asks"] for rd in a["rounds"]}
    events: list[Event] = []
    cur = [tuple(job.rules), start]        # the list, and what it decides right

    def rows_event(rules: Rules, ask: int | None) -> None:
        n = len(rules) - len(cur[0])
        if n <= 0 or tuple(rules[n:]) != cur[0] or not all(is_point(r) for r in rules[:n]):
            raise Mismatch(f"{session} run {i}: the list moved between rounds by more than rows")
        after = right(rules)
        e = Event(session, i, ask, None, None, "row", True, None, rows=n)
        measure(e, cur[1], after)
        events.append(e)
        cur[0], cur[1] = tuple(rules), after

    def measure(e: Event, before: int, after: int, rules: Rules | None = None,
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

    def answer(idx: int, round_: int, messages: list[dict[str, str]], state: Any) -> Any:
        rd = rounds.get((idx, round_))
        if rd is None:
            raise Mismatch(f"{session} run {i}: ask {idx}, round {round_} is not in the record")
        if rd["digest"] != loop.digest(messages):
            raise Mismatch(f"{session} run {i}: ask {idx}, round {round_}: another message")
        if tuple(state.rules) != cur[0]:
            rows_event(tuple(state.rules), idx)
        if rd["failed"]:
            raise loop.Failed("recorded as failed")
        payload = rd["answer"]["payload"]
        rules, d = cur[0], pts.decide(cur[0])
        shown = {texts.identifier(k): k for k in range(len(rules))}
        every = list(state.kept.items()) + list(state.waiting)
        raw = payload.get("changes") if isinstance(payload, dict) else None
        recorded = {c["n"]: c for c in rd["changes"]}
        for n, c in enumerate(raw if isinstance(raw, list) else [], 1):
            want = recorded.get(n)
            try:
                rule, replaces, before = loop.read_change(c, shown, names)
            except loop.Refused as r:
                e = Event(session, i, idx, round_, n, "invalid" if r.kind == "invalid"
                          else "unknown", False, r.kind)
                if want is None or want["made"] or want["kind"] != r.kind:
                    raise Mismatch(f"{session} run {i}: ask {idx}.{round_} change {n} "
                                   f"refused here as {r.kind}, recorded {want}")
                events.append(e)
                continue
            at = shown[replaces] if replaces is not None else None
            trial, moved = loop.placed(rules, shown, rule, replaces, before)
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
                raise Mismatch(f"{session} run {i}: ask {idx}.{round_} change {n} "
                               f"{'made' if made else kind} here, recorded {want}")
            e = Event(session, i, idx, round_, n, form_of(rules, rule, at), made, kind,
                      moved=moved_place(rules, trial, at,
                                        moved[replaces] if replaces is not None else None),
                      damaged_rule=at is not None and rules[at] in damaged,
                      policy_rule=rule in pol.rules)
            back = [k for k, (was, now) in enumerate(zip(written_back(b, pol, rules),
                                                         written_back(b, pol, trial)))
                    if now and not was and b.damages[k].before.rule == rule]
            e.written_back = back[0] if back else None
            after = right(trial)
            measure(e, cur[1], after, rules, trial)
            events.append(e)
            if made:
                rules, d, shown = trial, e_dec, moved
                cur[0], cur[1] = rules, after
        if loop.list_sha(cur[0]) != rd["list_sha"]:
            raise Mismatch(f"{session} run {i}: ask {idx}.{round_}: the round's list is not "
                           "the record's")
        return payload

    def queue(d: Any, tk: Any) -> str | None:
        return queue_at(d, pts.mask(tk))

    r = loop.play(pts, job.rules, job.channel, answer, job.size, job.most, names)
    again = r.as_dict()
    for key in ("heard", "rows", "kept", "final", "final_sha"):
        if again[key] != rec[key]:
            raise Mismatch(f"{session} run {i}: its {key} is not the record's")
    if tuple(r.rules) != cur[0]:
        rows_event(tuple(r.rules), None)
    end = cur[1]
    owe(events, start, end, here, t.of)
    return Read(events, start, end, r)


def owe(events: list[Event], start: int, end: int, here: int, weigh: Any) -> None:
    """Shares out what the run's last list repaired and broke among the changes
    made and the rows: each point to the last of them that put it where the
    last list has it. `weigh` is what a set of points weighs."""
    repaired, broken = end & ~start, start & ~end
    for e in reversed([e for e in events if e.made]):
        got = repaired & e.masks["to_right"]
        e.owed_repaired = weigh(got)
        repaired &= ~got
        lost = broken & e.masks["to_wrong"]
        e.owed_broken, e.owed_broken_arrived = weigh(lost), weigh(lost & here)
        broken &= ~lost
    if repaired or broken:
        raise Mismatch("a point the last list moved is owed to no change")


# ---------------------------------------------------------------------------
# A session
# ---------------------------------------------------------------------------

def session_jobs(session: str) -> list[tuple[material.Job, M.Policy, M.Base]]:
    out = []
    for job in material.jobs_of(session):
        if session == "smoke":
            pol, b = material.smoke_base(job.who, job.level)
        else:
            pol, b = material.policy_of(job.who), material.base(job.who, job.level)
        out.append((job, pol, b))
    return out


def _one(args: tuple[str, int]) -> list[dict[str, Any]]:
    session, i = args
    reads, _ = read_session_runs(session, [i])
    return reads


def read_session_runs(session: str, which: Sequence[int]) -> tuple[list[dict], None]:
    rec = json.loads((plan.SMOKE_PATH if session == "smoke"
                      else plan.session_path(session)).read_text())
    here = score.arrived()
    jobs = session_jobs(session)
    out = []
    for i in which:
        job, pol, b = jobs[i]
        rd = read_run(session, i, job, rec["runs"][i], pol, b, here)
        out.append({"session": session, "run": i, "who": str(job.who), "level": job.level,
                    "start": M.traffic().of(rd.start), "end": M.traffic().of(rd.end),
                    "repaired": M.traffic().of(rd.end & ~rd.start),
                    "broken": M.traffic().of(rd.start & ~rd.end),
                    "events": [e.as_dict() for e in rd.events]})
    return out, None




# ---------------------------------------------------------------------------
# Tallies
# ---------------------------------------------------------------------------

TRAFFIC_KEYS = ("repairs", "breaks", "breaks_arrived", "reach", "owed_repaired", "owed_broken",
                "owed_broken_arrived")


def tally(runs_read: list[dict]) -> dict[str, Any]:
    """By form: the changes made and refused, and the traffic each puts right and
    wrong, on the list it was tried on and in what the last list owes it."""
    by: dict[str, Counter] = defaultdict(Counter)
    for r in runs_read:
        for e in r["events"]:
            c = by[e["form"]]
            if e["made"]:
                c["made"] += 1 if e["form"] != "row" else e["rows"]
                for k in TRAFFIC_KEYS:
                    c[k] += e[k]
                c["moved"] += e["moved"]
                c["damaged_rule"] += e["damaged_rule"]
                c["written_back"] += e["written_back"] is not None
                c["owed_repaired_written_back"] += e["owed_repaired"] * (
                    e["written_back"] is not None)
                c["policy_rule"] += e["policy_rule"]
                c["aimed"] += e["aims"] is not None
                c["aims_undone"] += undoes(e)
            else:
                c[f"refused_{e['refused']}"] += 1
                c[f"refused_{e['refused']}_repairs"] += e["repairs"]
                c[f"refused_{e['refused']}_breaks"] += e["breaks"]
    return {f: dict(sorted(by[f].items())) for f in FORMS + ("invalid", "unknown") if f in by}


def undoes(e: dict[str, Any]) -> bool:
    """Whether a change aims at a damage and has the form that undoes its kind."""
    return e["aims_kind"] is not None and e["form"] in UNDOES[e["aims_kind"]]


def totals(runs_read: list[dict]) -> dict[str, int]:
    return {k: sum(r[k] for r in runs_read) for k in ("repaired", "broken")}


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

# The lines of the clauses, fixed with the docstring before any session was read.
X1_ROWS = F(1, 20)            # rows: at most this share of a session's repaired traffic
X2_BACK = F(1, 3)             # written back: at most this share of the repaired traffic
X3_UNDO = F(1, 2)             # aimed changes with the undoing form: at most this share
X4_DAMAGED = F(1, 4)          # replacements of a damaged rule: at least this share
X6_TIMES = 2                  # refused as breaking: at least this many times a made change's
X8_OWED = F(1, 2)             # broken still owed at the end: at most this share
X9_TIMES = 2                  # arrived share as tried: at least this many times as owed


def share(a: int, b: int) -> F | None:
    return F(a, b) if b else None


def clauses(read: dict[str, list[dict]], sessions: Sequence[str]) -> list[dict[str, Any]]:
    """X1 to X9 over `sessions`' runs, pooled where a clause pools them."""
    every = [r for s in sessions for r in read[s]]
    events = [e for r in every for e in r["events"]]
    made = [e for e in events if e["made"] and e["form"] != "row"]
    rows = [e for e in events if e["form"] == "row"]
    replacing = [e for e in made if e["form"] in REPLACE_FORMS]
    exceptions = [e for e in made if e["form"] == "new_exception"]
    refused_breaks = [e for e in events if e["refused"] == "breaks"]
    tot = totals(every)
    owed = lambda xs, k: sum(e[k] for e in xs)

    x1 = {s: share(sum(e["owed_repaired"] for r in read[s] for e in r["events"]
                       if e["form"] == "row"), totals(read[s])["repaired"]) for s in sessions}
    x2 = share(sum(e["owed_repaired"] for e in made if e["written_back"] is not None),
               tot["repaired"])
    aimed = [e for e in made if e["aims"] is not None]
    x3 = share(sum(undoes(e) for e in aimed), len(aimed))
    x4 = share(sum(e["damaged_rule"] for e in replacing), len(replacing))
    x5 = {"exception": share(owed(exceptions, "owed_broken"), owed(exceptions, "owed_repaired")),
          "replacing": share(owed(replacing, "owed_broken"), owed(replacing, "owed_repaired"))}
    x6 = {"refused": share(owed(refused_breaks, "breaks"), len(refused_breaks)),
          "made": share(owed(made, "breaks"), len(made))}
    x7 = {"refused": owed(refused_breaks, "breaks"), "made": owed(made, "breaks")}
    x8 = share(tot["broken"], owed(made, "breaks"))
    x9 = {"tried": share(owed(made, "breaks_arrived"), owed(made, "breaks")),
          "owed": share(sum(e["owed_broken_arrived"] for e in made), tot["broken"])}

    def le(x, line):
        return x is not None and x <= line

    def ge(x, line):
        return x is not None and x >= line

    return [
        {"clause": "X1", "what": "in every session rows are owed at most 1/20 of the repaired "
                                 "traffic", "by_session": x1,
         "reading": max((v for v in x1.values() if v is not None), default=None),
         "holds": all(le(v, X1_ROWS) for v in x1.values())},
        {"clause": "X2", "what": "changes that write a damage back are owed at most 1/3 of the "
                                 "repaired traffic", "reading": x2, "holds": le(x2, X2_BACK)},
        {"clause": "X3", "what": "of the made changes that aim at a damage, at most 1/2 have the "
                                 "form that undoes its kind", "aimed": len(aimed),
         "reading": x3, "holds": le(x3, X3_UNDO)},
        {"clause": "X4", "what": "of the made replacing changes, at least 1/4 replace a rule a "
                                 "damage made", "replacing": len(replacing),
         "reading": x4, "holds": ge(x4, X4_DAMAGED)},
        {"clause": "X5", "what": "exceptions are owed less broken traffic for what they repair "
                                 "than the replacing changes", **x5, "reading": x5["exception"],
         "holds": x5["exception"] is not None and x5["replacing"] is not None
                  and x5["exception"] < x5["replacing"]},
        {"clause": "X6", "what": "a change the check refused as breaking would have broken, on "
                                 "average, at least twice what a made change broke as tried",
         **x6, "refused_n": len(refused_breaks), "made_n": len(made),
         "reading": share_of(x6["refused"], x6["made"]),
         "holds": x6["refused"] is not None and x6["made"] is not None
                  and x6["refused"] >= X6_TIMES * x6["made"]},
        {"clause": "X7", "what": "summed, the changes refused as breaking would have broken less "
                                 "traffic than the made changes broke as tried", **x7,
         "reading": share_of(x7["refused"], x7["made"]), "holds": x7["refused"] < x7["made"]},
        {"clause": "X8", "what": "the last lists owe at most 1/2 of the traffic the made changes "
                                 "broke as tried", "reading": x8, "holds": le(x8, X8_OWED)},
        {"clause": "X9", "what": "the share of the made changes' breakage, as tried, at a ticket "
                                 "some arrival had is at least twice that share of what the last "
                                 "lists still owe (the bet)", **x9,
         "reading": share_of(x9["tried"], x9["owed"]),
         "holds": x9["tried"] is not None and x9["owed"] is not None
                  and x9["tried"] >= X9_TIMES * x9["owed"]},
    ]


def share_of(a: Any, b: Any) -> F | None:
    return None if a is None or not b else F(a) / F(b)


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def gates(read: dict[str, list[dict]], stage: dict[str, Any] | None) -> list[dict[str, Any]]:
    """Gates 1 and 2 are met by reading at all: `read_run` raises `Mismatch`
    where a run or a round does not give back its record. Gate 3 reads
    `score.json`'s runs for the six sessions, and the smoke run's own sums."""
    owed = True
    for s, runs_ in read.items():
        for r in runs_:
            here = (sum(e["owed_repaired"] for e in r["events"]) == r["repaired"]
                    and sum(e["owed_broken"] for e in r["events"]) == r["broken"])
            if s != "smoke":
                m = stage["readings"]["model"][s][r["run"]]
                here &= m["repaired"] == r["repaired"] and m["broken"] == r["broken"]
            owed &= here
    return [
        {"gate": 1, "what": "every run plays again to its record", "passes": True},
        {"gate": 2, "what": "inside every round each change is made or refused as recorded, and "
                            "the round's list is the recorded one", "passes": True},
        {"gate": 3, "what": "what each run's last list owes its changes and rows adds up to "
                            "score.json's repaired and broken traffic", "passes": owed},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def jsonable(x: Any) -> Any:
    if isinstance(x, F):
        return {"fraction": f"{x.numerator}/{x.denominator}", "decimal": float(x)}
    if isinstance(x, dict):
        return {k: jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    return x


def read_all(sessions: Sequence[str]) -> dict[str, list[dict]]:
    runs.warm()
    for s in sessions:
        for job, pol, _ in session_jobs(s):
            material.labels(pol)
    score.arrived()
    todo = [(s, i) for s in sessions for i in range(len(session_jobs(s)))]
    with runs.pool() as workers:
        done = workers.map(_one, todo, chunksize=1)
    read: dict[str, list[dict]] = {s: [] for s in sessions}
    for (s, _), got in zip(todo, done):
        read[s].extend(got)
    return read


def record_of(gate: dict, checked: list[dict], read: dict[str, list[dict]],
              found: list[dict]) -> dict[str, Any]:
    t = M.traffic()
    return {"_env": environment(), **jsonable({
        "plan": str(plan.PLAN), "signature": gate, "provenance": PROVENANCE,
        "source": {s: str(plan.SMOKE_PATH if s == "smoke" else plan.session_path(s))
                   for s in read},
        "surface": "the traffic: each of the 134,400 points weighs its probability under "
                   "harness/domain.py's sampling distribution",
        "total": t.total, "arrived_traffic": t.of(score.arrived()),
        "development": list(DEVELOPMENT), "held_out": list(HELD_OUT),
        "forms": list(FORMS), "undoes": {k: list(v) for k, v in UNDOES.items()},
        "constants": {k: str(v) for k, v in globals().items()
                      if k.startswith("X") and k[1].isdigit() and k.isupper()},
        "gates": checked,
        "by_session": {s: {"totals": totals(read[s]), "forms": tally(read[s])} for s in read},
        "held_out_forms": tally([r for s in HELD_OUT for r in read[s]]),
        "held_out_totals": totals([r for s in HELD_OUT for r in read[s]]),
        "expectation": found,
        "development_expectation": clauses(read, DEVELOPMENT),
        "runs": [{k: v for k, v in r.items()} for s in read for r in read[s]],
    })}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Why the model's changes repair and seldom break "
                                             "(POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run the gates over every run, print only whether each passed; "
                         "writes nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"model_edit/changes.py writes {RECORD}")
    sessions = DEVELOPMENT + HELD_OUT
    try:
        read = read_all(sessions)
    except Mismatch as exc:
        sys.exit(f"\nREFUSED: {exc}. Nothing was written.\n")
    stage = json.loads(plan.SCORE_PATH.read_text())
    checked = gates(read, stage)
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
