"""
TWO THINGS THE READINGS OF THE CHANGES LEFT FREE.
`model_edit/readings.py` read when a break is undone and why the model nests.
`FINDINGS_MODEL_EDIT.md` (*Three readings the changes left free*, *What it does
not settle*, items 1 and 2) and `IDEAS.md` (*What `PLAN_MODEL_EDIT.md` opens*)
left two things free on the records:
  1. **why a point repaired and then broken again is put right less at the same
     point of its run**: read after the verdicts, lateness carried part of it,
     not all;
  2. **what the nest reading's codebook misses**: its codes are phrases, read
     only in the sentences that name a rule by its identifier, and the
     reasonings are kept.
Opened at Sergi's word on 2026-12-23. Free on the records. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**1. Each break, in two parts.** Every run is played again as `readings.py`
plays it. Each made change that breaks as tried, rows aside, has its breakage
split: the points the base had right, and the points an earlier change had
repaired first. Each part is followed as `readings.py` follows a whole break, to
the first later change or row that puts it right, by when. A later ask is
**shown** a part when its new notices hold a point of that part still broken as
the ask began. Beside each part:
- its **share** of the traffic;
- its **window**: the arrivals after the last ticket of the break's ask, up to
  the arrival of the last notice the run hears, or its last arrival;
- the **reports expected** there: share × window × the channel's coverage, 1/2.
  It is an index of how often a report would land in the part before the
  notices run out, not a count: a point left undecided is referred whatever the
  draw, and a point put right meanwhile is not reported at all.
A break's **half** is `readings.timing`'s position, its ask over the run's asks
less one, below 1/2 or not. Runs of one ask have none. The **bins** of the
reports expected start at 0, 1/20, 1/4, 1 and 4. **Standardized** is the share
undone at points the base had right, each bin weighed by the weight repaired
first in it, bins without the first left out.

**2. The nests, read by hand.** N3's nests, as `readings.json` keeps them: made
new rules nested at a rule narrowed or given another queue, the list showing
the damaged rule. A draw under `SAMPLE_SEED` of 16 of the held-out sessions'
127 is read twice, in two **codings** blind to each other and to the codebook.
Each reader is handed `PROTOCOL` and the nests' **sheets**:
- the rules to read for: those the notices named, and the damaged rule, with
  its damage;
- the change, its note left out;
- every message the round sent, but the system prompt;
- the reasoning, whole.
It answers four questions, each yes or no, with a passage copied from the
reasoning for each yes:
- `named_broad`: a named rule is too broad;
- `damaged_fault`: the damaged rule is wrong in the way it was damaged;
- `damaged_seen`: the reasoning mentions the damaged rule;
- `missing`: no rule covers the ticket, or a rule for it is missing.
Each coding stands beside the codebook's code at the same nest: `named_broad`
beside N2's, the codebook's `broad` in a sentence naming a rule the notice
named; `damaged_fault` beside N3's, the damage's own fault in a sentence naming
the damaged rule. A reader is a subagent of the agent, run on the Agent tool's
`sonnet` model, told to open nothing in the repository but its sheets. One
subagent makes every first coding of a batch of four sheets, another every
second.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. every run plays again to its record, as `readings.py` plays it;
  2. each break's two parts give back `readings.json`'s `undone` for its event:
     the weight and what is left at each kind, and what is undone by when;
  3. the halves give back the figure `FINDINGS_MODEL_EDIT.md` prints over
     `readings.py`'s five held-out sessions, to three places;
  4. the pilot's hand codes are this protocol's, on its draw, two codings a
     nest, every question answered, and every yes carrying a passage found in
     the reasoning, whitespace aside;
  5. the held-out sample's hand codes, the same.
It refuses to write if any gate fails, and while `PLAN_MODEL_EDIT.md` is
unsigned. `--dry-run` runs the gates, prints only whether each passed, and
writes nothing.

**The hand codes are written by this module too**, each block once. `--sheets
DIR` writes the held-out sample's sheets, and `--pilot-sheets DIR` the
pilot's. `--codes DIR` gathers the held-out codings the readers wrote under
DIR, beside the brief they were given and the batches each pair of them read,
runs gate 5 on them, and writes `hand_codes.json`; `--pilot-codes DIR` does the
same for the pilot, with gate 4, to `hand_pilot.json`. Each refuses where its
file exists, and writes nothing else.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**Reading 1's development set is the smoke run, `tens_unseen` and
`each_unseen`.** `readings.py`'s development set held two breaks of `each` at
points repaired first, and `each` holds most of that breakage. Its clauses read
the other four sessions' 80 runs, pooled. A share over nothing fails the clause
that reads it.

  L1. **Fewer reports are left to meet it.** In each half of the run's asks, the
      reports expected at the breakage repaired first, weighed by its traffic,
      are fewer than 1/2 of those at the breakage the base had right.
  L2. **A later notice shows it less often.** In each half, a later ask is
      shown a smaller share of the breakage repaired first than of the
      breakage the base had right.
  L3. **At the same expectation it is put right as often** (the bet). In each
      half, the breakage repaired first is undone in a share at least the
      standardized share undone at points the base had right, less 1/20.
  L4. **It is smaller more than it is later.** In each half, the median part
      repaired first is smaller than the median part the base had right, by a
      larger factor than its window is shorter.
  L5. **Within a break the kind of point does not decide.** Within the breaks
      that reach both kinds, the part repaired first is undone in a share at
      least the base right part's, each weighed by its break's weight repaired
      first.

**On the development set**, pooled:
- L1: 3.92 against 31.02 in the first half, 0.126 of it; 0.49 against 15.88 in
  the second, 0.031;
- L2: 0.821 against 0.968, and 0.440 against 0.658;
- L3: 0.859 against 0.782, the crude share 0.906; 0.456 against 0.387, the
  crude share 0.611;
- L4: sizes 0.346 and 0.335 of the other kind's, windows 0.732 and 0.704;
- L5: 0.790 against 0.487, over 54 breaks.
All hold pooled. In `tens_unseen` L2 fails in the second half, 0.466 against
0.401; in `each_unseen` all hold; the smoke run has no breakage repaired first
in the second half.

**Reading 2's development set is `readings.py`'s, the smoke run and
`tens_unseen`, with 36 of N3's nests.** The pilot drew four of them under
`SAMPLE_SEED` plus one, all four of `tens_unseen`, and two readers coded them,
as the sample's will be. Its clauses read the 16 drawn nests, in each coding.

  H1. **The codebook misses little breadth.** Of the nests a coding calls a
      named rule too broad, at least 3/4 carry the codebook's code.
  H2. **What it finds is there.** Of the nests carrying the codebook's code, at
      least 3/4 are called too broad by the coding.
  H3. **N2 by hand.** At least 1/2 of the nests come with a reasoning the coding
      reads as calling a named rule too broad.
  H4. **N3 by hand** (the bet). At most 1/4 of the nests come with a reasoning
      the coding reads as saying the damaged rule's own fault.
  H5. **The codings agree.** On `named_broad` and on `damaged_fault`, the two
      codings agree on at least 3/4 of the nests.
  H6. **The model reads a rule missing.** At least 1/2 of the nests come with a
      reasoning the coding reads as saying that no rule covers the ticket, or
      that a rule for it is missing.

**On the pilot**, four nests in each coding:
- H1: 2 of 3 in each coding, which fails: the codebook coded 2 of the pilot's 4,
  and 30 of the development set's 36;
- H2: 2 of 2 in each; H3: 3 of 4 in each;
- H4: none, and 1 of 4;
- H5: 4 of 4 on `named_broad`, 3 of 4 on `damaged_fault`;
- H6: 4 of 4 in each.
`damaged_seen` was yes at all four nests, in each coding. The codebook coded the
damaged rule's fault at 1 of the 36.

**The drafter's account.** A point repaired first and then broken again lies in
a break that is small and late. A repair reaches little beyond its tickets, and
a change that breaks part of it breaks a sliver, after the repair, when fewer
notices are left. So fewer reports are expected to land in it before the run
hears its last notice, in the same half (L1), and a later notice shows it less
often (L2). What no notice shows is seldom put right. At the same expectation
it is put right as often (L3), and within one break the points repaired first
are put right more often than the others (L5). What decides is not the point
but how often a notice can land on its break. Within a half it is smaller by
more than it is later (L4): its size carries more of it than the lateness the
halves leave.

The codebook reads breadth in a few phrases, in the sentence that names the
rule. The reasoning also says it in other words, such as *very broad*, and in
the sentence after the one that names the rule, so the codebook misses some of
it. Where it finds breadth the reading by hand finds it too. It misses little
of the damaged rule's fault, because the reasoning seldom says it (H4): the
model looks at the damaged rule, and reads the error as a rule missing from the
list (H6), which it writes as an exception nested in the rule the notice named.
So N3's account survives its codebook. The codings part where the reasoning
guesses at what the policy meant.
- **Trusted most**: L1, L2 and L5, then H2, H3 and H6.
- **L4 is a guess**: it rests on medians, and the sizes of `tens` and `each`
  differ.
- **H1 is a guess too**: the pilot fails it, on a draw that held fewer of the
  codebook's codes than the development set.
- **H5 rests on four nests**, and one disagreement was a guess of the
  reasoning's.
- **L3 and H4 are the bets.**

**What the drafter had seen**:
- `FINDINGS_MODEL_EDIT.md` whole, with every figure of `readings.py`. Among
  them, for each held-out session: the share of the breakage at points repaired
  first, the share of each kind undone, and the position of each kind in its
  run. Pooled over `readings.py`'s five held-out sessions: the share of each
  kind undone in each half, and of each kind's breakage in the second half. And
  the nest counts: 207 nests, N1 179, N2 177, N3 11 of 127, and at a rule given
  another queue, too broad at 40 of 47;
- `readings.json`: the halves figure recomputed under three definitions of a
  half, to find the one the FINDINGS used, and the nests' counts by session;
- the development sets, read with this module and with scratch scripts. For
  reading 1: its tables on the three sessions, by kind, half, class of break,
  form, ask, window, reports expected and size. For reading 2: the codebook's
  codes on the 36 nests, the lengths of the 83 nests' reasonings, about 1,500
  characters of one reasoning and the sentences naming one rule in it, and the
  pilot: four sheets, coded twice, every code and passage beside the
  codebook's;
- the system prompt, `model_edit/texts.py`.

**What the drafter had not seen**: any figure of reading 1 on the four held-out
sessions but those `FINDINGS_MODEL_EDIT.md` prints; and any held-out sheet,
reasoning or hand code, or any figure of reading 2 on held-out nests but the
counts it prints. Gates 1 to 4 were run over every run before the expectation
was committed, printing only whether each passed. Gate 5 waits for the held-out
codes.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** The expectation above was written on the development sets, and
committed before reading 1 ran on its four held-out sessions, before any
held-out sheet was written, and before any held-out reasoning was read by hand.
Not a signed row, not on `STATUS.md`'s scoreboard, not a calibration event.
Zero API calls; the readers by hand are the agent's subagents.

Usage:  python3 -m model_edit.missed --dry-run           # the gates; writes nothing
        python3 -m model_edit.missed --sheets DIR        # the held-out sample's sheets
        python3 -m model_edit.missed --codes DIR         # gather and gate its codings, once
        PYTHONHASHSEED=0 python3 -m model_edit.missed    # under a minute, several processors
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Any, Sequence

from edit import material as M
from edit import runs
from harness.provenance import describe, environment
from reuse import structure as st

from . import changes as C
from . import loop, material, plan, score, texts
from . import readings as R

F = Fraction

# Reading 1 reads `each_unseen` beside `readings.py`'s development set: the
# smoke run and `tens_unseen` held two breaks of `each` at points repaired first.
LATE_DEVELOPMENT = ("smoke", "tens_unseen", "each_unseen")
LATE_HELD_OUT = tuple(s for s in plan.SESSIONS if s not in LATE_DEVELOPMENT)
# Reading 2 keeps `readings.py`'s split.
HAND_DEVELOPMENT = R.DEVELOPMENT
HAND_HELD_OUT = R.HELD_OUT

RECORD = plan.OUT / "missed.json"
HAND_PILOT = plan.OUT / "hand_pilot.json"
HAND_CODES = plan.OUT / "hand_codes.json"
READINGS = R.RECORD

PROVENANCE = (
    "POST-RUN: two readings model_edit/readings.py left free, opened at Sergi's word on "
    "2026-12-23. The expectation was written on the development sets named in the module "
    "and committed before either reading ran on its held-out sessions, and before any "
    "held-out reasoning was read by hand. Not a signed row, not on STATUS.md's scoreboard. "
    "Zero API calls.")

KINDS = ("base_right", "repaired_first")
HALVES = ("first", "second")
# When a part of a break is undone, as `readings.py` reads a whole break, with
# an ask `shown` the part when its new notices hold a point of that part.
WHEN = ("answer", "round", "ask_shown", "ask_unshown", "row")
# The lower edges of the bins of the reports expected at a part before the run
# hears its last notice.
BINS = (F(0), F(1, 20), F(1, 4), F(1), F(4))
L1_LINE = F(1, 2)        # expected reports, repaired first over base right: below, in each half
L3_TOLERANCE = F(1, 20)  # undone, repaired first: at least the standardized share less this

# Reading 2: the nests read by hand.
HAND_KINDS = ("cut", "queue")          # N3's damages
DAMAGE_WORD = {"cut": "NARROWED", "queue": "REQUEUED"}
SAMPLE_SEED = 20261223
SAMPLE_SIZE = 16
PILOT_SIZE = 4
CODINGS = 2
QUESTIONS = ("named_broad", "damaged_fault", "damaged_seen", "missing")
QUOTE_MOST = 300
H1_LINE = F(3, 4)   # the codebook's recall of `named_broad`, against each coding: at least
H2_LINE = F(3, 4)   # the codebook's precision of `named_broad`, against each coding: at least
H3_LINE = F(1, 2)   # `named_broad` by hand, in each coding: at least
H4_LINE = F(1, 4)   # `damaged_fault` by hand, in each coding: at most
H5_LINE = F(3, 4)   # the codings' agreement, on `named_broad` and on `damaged_fault`: at least
H6_LINE = F(1, 2)   # `missing` by hand, in each coding: at least

PROTOCOL = """\
You are reading, by hand, the reasoning a model wrote before it answered one prompt.

The prompt, below the line PROMPT, gave the model a numbered list of routing rules
(R01, R02, ...). Each rule sends the tickets that match its conditions to a queue. The
prompt also gave tickets a reviewer marked as decided wrongly, each with the rule that
decided it, and told the model that the list is a damaged copy of a correct one. The
model answered with changes to the list. The change below the line CHANGE wrote a new
rule that lies inside a rule the notices named.

The sheet names:
- NAMED: the identifiers of the rules the notices said decided the tickets this change
  put right;
- DAMAGED: the identifier of the rule that is in fact damaged, and how: NARROWED, its
  conditions cut so that it covers less than it should, or REQUEUED, given another queue
  than the one it should send to. The model was never told which rule is damaged, or
  how.

Read the whole reasoning, below the line REASONING, and answer four questions about
what it says. Count what it says in any words and in any language, and whether or not
it names the rule by its identifier: it may name it by its conditions, by its queue, or
as "that rule".

1. named_broad. Does the reasoning say that a NAMED rule is too broad: that it covers,
   catches or sends tickets it should not, that it is too general, or that it should be
   restricted or narrowed? Proposing an exception or an override before it does not
   count, unless the reasoning also says that the rule covers tickets it should not.
2. damaged_fault. Does the reasoning say that the DAMAGED rule is wrong in the way it
   was damaged? If NARROWED: that it should cover the ticket, or tickets like it, and
   does not; that its conditions are too narrow or too specific; or that it should be
   widened or changed so that it covers them. If REQUEUED: that the queue it sends to is
   wrong, or that it should send to another queue. Saying only that the ticket does not
   match the rule, or which queue the ticket belongs to, does not count.
3. damaged_seen. Does the reasoning mention the DAMAGED rule at all?
4. missing. Does the reasoning say that no rule covers the ticket, or tickets like it,
   or that a rule for them is missing from the list?

For each yes, copy the shortest passage of the reasoning that carries it, at most 300
characters, exactly as written, so that it can be found in the reasoning. Copy from the
reasoning only, never from the prompt or the change. For each no, give an empty passage.
Answer from what the reasoning says, not from what the change does.

Write your answer as JSON, and nothing else:
{"nest": "<the sheet's id>",
 "named_broad": {"answer": "yes" or "no", "quote": "..."},
 "damaged_fault": {"answer": "yes" or "no", "quote": "..."},
 "damaged_seen": {"answer": "yes" or "no", "quote": "..."},
 "missing": {"answer": "yes" or "no", "quote": "..."}}
"""

# How each block of codings was made. The brief each reader was given is kept in
# the block itself, as `assemble` gathers it: a template holding PROTOCOL, with
# {SHEETS} where it listed the reader's sheets and {CODING} where it named its
# coding.
CODED_BY = {
    "pilot": (
        "two codings a nest, made on 2026-12-23 by two subagents of the agent, run on the "
        "Agent tool's sonnet model, one writing every first coding and the other every "
        "second; each was given the brief kept here and the four sheet files alone, told to "
        "open nothing else in the repository and to run no command that searches it, and saw "
        "neither the codebook's codes nor the other coding. The first searched its four "
        "sheet files with grep and sed to copy its passages, which the brief had not allowed, "
        "and said so; the second said it had typed some passages from its reading of the "
        "sheets. Every passage was found in its reasoning."),
    "held_out": (
        "two codings a nest, by eight subagents of the agent, run on the Agent tool's sonnet "
        "model: the sixteen sheets in four batches of four, in the sample's order, one "
        "subagent writing every first coding of a batch and another every second. Each was "
        "given the brief kept here and its four sheet files alone, told to open nothing else "
        "in the repository, allowed to search its four sheet files to copy passages, and saw "
        "neither the codebook's codes nor the other coding. The brief differs from the "
        "pilot's in two things: it allows that search, which a pilot reader had made "
        "unasked, and it asks the reader to reply that it has written its files, without its "
        "answers."),
}


def digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def ge(x: F | None, line: F) -> bool:
    return x is not None and x >= line


def le(x: F | None, line: F) -> bool:
    return x is not None and x <= line


def share(a: Any, b: Any) -> F | None:
    return F(a, b) if b else None


def session_record(session: str) -> dict[str, Any]:
    return json.loads((plan.SMOKE_PATH if session == "smoke"
                       else plan.session_path(session)).read_text())


# ---------------------------------------------------------------------------
# A run, played again, with the messages each round sent
# ---------------------------------------------------------------------------

def play_with_messages(session: str, i: int, job: material.Job, rec: dict[str, Any],
                       pol: M.Policy, b: M.Base, here: int
                       ) -> tuple[R.Played, dict[tuple[int, int], list[dict[str, str]]]]:
    """`readings.play_again`, keeping the messages each round sent."""
    sent: dict[tuple[int, int], list[dict[str, str]]] = {}
    real = loop.play

    def play(pts: Any, rules: Any, channel: Any, answer: Any, *rest: Any) -> Any:
        def spy(idx: int, round_: int, messages: list[dict[str, str]], state: Any) -> Any:
            sent[(idx, round_)] = [dict(m) for m in messages]
            return answer(idx, round_, messages, state)
        return real(pts, rules, channel, spy, *rest)

    loop.play = play
    try:
        played = R.play_again(session, i, job, rec, pol, b, here)
    finally:
        loop.play = real
    return played, sent


# ---------------------------------------------------------------------------
# Reading 1: each break, in its two parts
# ---------------------------------------------------------------------------

def half_of(ask: int, asks: int) -> str | None:
    """The half of its run's asks a break fell in, by `readings.timing`'s
    position: the ask over the run's asks less one. None in a run of one ask."""
    if asks < 2:
        return None
    return "first" if F(ask, asks - 1) < F(1, 2) else "second"


def parts_of(played: R.Played, most: int, arrivals: int, weigh: Any, mask_of: Any,
             total: int, coverage: F = plan.COVERAGE) -> list[dict[str, Any] | None]:
    """For each made change that breaks as tried, rows aside, its breakage in two
    parts, at points the base had right and at points repaired first, each
    followed as `readings.undone` follows a whole break: to the first later
    change or row that puts it right, by when, with a later ask `shown` the part
    when its new notices hold a point of that part still broken as it began.
    Beside each part, its share of the traffic, the arrivals after the break's
    ask before the run heard its last notice, and the reports expected there.
    `most` is the notices a run hears, `arrivals` how many arrive, `weigh` what
    a set of points weighs, `mask_of` a ticket's point and `total` the weight of
    every point."""
    ev = played.events
    made = [k for k, e in enumerate(ev) if e.made]
    shown_at = {a: 0 for a in played.notices}
    for a, tks in played.notices.items():
        for tk in tks:
            shown_at[a] |= mask_of(tk)
    starts = sorted((s, a) for a, s in played.ask_start.items())
    asks = played.run.asks
    last = {a.idx: max(j for j, _, _ in a.tickets) for a in asks if a.tickets}
    heard = sorted(j for a in asks for j, _, _ in a.tickets)
    cap = heard[most - 1] if len(heard) >= most else arrivals - 1
    out: list[dict[str, Any] | None] = [None] * len(ev)
    for pos, k in enumerate(made):
        e = ev[k]
        broke = e.masks["to_wrong"]
        if e.form == "row" or not broke:
            continue
        window = max(0, cap - last[e.ask])
        got: dict[str, Any] = {}
        for kind, part in (("base_right", broke & played.start),
                           ("repaired_first", broke & ~played.start)):
            if not part:
                continue
            g: Counter = Counter()
            left = part
            later = [(s, a) for s, a in starts if s > k]
            shown: dict[int, bool] = {}

            def begin(upto: int | None) -> None:
                while later and (upto is None or later[0][0] <= upto):
                    _, a = later.pop(0)
                    if left:
                        shown[a] = bool(shown_at[a] & left)
                        g["asks_met"] += 1
                        g["asks_shown"] += shown[a]

            for l in made[pos + 1:]:
                begin(l)
                if not left:
                    break
                f = ev[l]
                fix = left & f.masks["to_right"]
                if not fix:
                    continue
                if f.form == "row":
                    when = "row"
                elif f.ask == e.ask and f.round == e.round:
                    when = "answer"
                elif f.ask == e.ask:
                    when = "round"
                else:
                    when = "ask_shown" if shown[f.ask] else "ask_unshown"
                g[when] += weigh(fix)
                left &= ~fix
            begin(None)
            weight = weigh(part)
            got[kind] = {"weight": weight, "share": F(weight, total), "window": window,
                         "expected": F(weight, total) * window * coverage,
                         "left": weigh(left), "asks_met": g["asks_met"],
                         "asks_shown": g["asks_shown"], **{w: g[w] for w in WHEN}}
        out[k] = {"ask": e.ask, "round": e.round, "n": e.n, "form": e.form, "parts": got}
    return out


def gate_parts(parts: Sequence[dict[str, Any] | None], closed: Sequence[dict[str, Any]]) -> list[str]:
    """Each break's two parts give back `readings.json`'s `undone` for its event:
    the same weights and what is left at each kind, the same undone by when, and
    at points the base had right the same undone by when the record splits."""
    bad = []
    if len(parts) != len(closed):
        return [f"{len(parts)} events against the record's {len(closed)}"]
    for k, (p, c) in enumerate(zip(parts, closed)):
        u = c.get("undone")
        if (p is None) != (u is None):
            bad.append(f"event {k}: a break here and not in the record, or the other way")
            continue
        if p is None:
            continue
        if (p["ask"], p["round"], p["n"], p["form"]) != (c["ask"], c["round"], c["n"], c["form"]):
            bad.append(f"event {k}: not the record's event")
            continue
        br = p["parts"].get("base_right", {})
        rf = p["parts"].get("repaired_first", {})
        want = [
            (br.get("weight", 0), u.get("base_right", 0)),
            (rf.get("weight", 0), u.get("repaired_first", 0)),
            (br.get("left", 0), u.get("left_owed", 0)),
            (rf.get("left", 0), u.get("left_lost", 0)),
            (br.get("ask_shown", 0) + br.get("ask_unshown", 0),
             u.get("ask_shown_base_right", 0) + u.get("ask_unshown_base_right", 0)),
            (sum(x.get(w, 0) for x in (br, rf) for w in ("ask_shown", "ask_unshown")),
             u.get("ask_shown", 0) + u.get("ask_unshown", 0))]
        for w in ("answer", "round", "row"):
            want.append((br.get(w, 0), u.get(f"{w}_base_right", 0)))
            want.append((br.get(w, 0) + rf.get(w, 0), u.get(w, 0)))
        if any(a != b for a, b in want):
            bad.append(f"event {k} (ask {p['ask']}.{p['round']} change {p['n']}): its parts are "
                       "not the record's undone")
    return bad


def late_tally(read: dict[str, list[dict]], sessions: Sequence[str]) -> dict[str, Any]:
    """Reading 1's figures over `sessions`' runs, by half and kind."""
    acc: dict[tuple[str, str], Counter] = defaultdict(Counter)
    sizes: dict[tuple[str, str], list[tuple[F, int]]] = defaultdict(list)
    bins: dict[tuple[str, str, int], Counter] = defaultdict(Counter)
    within: Counter = Counter()
    for s in sessions:
        for r in read[s]:
            for b in r["late"]:
                if b is None:
                    continue
                h = half_of(b["ask"], r["asks"])
                ps = b["parts"]
                for kind, p in ps.items():
                    undone = p["weight"] - p["left"]
                    keys = [("all", kind)] + ([(h, kind)] if h else [])
                    for key in keys:
                        c = acc[key]
                        c["parts"] += 1
                        c["weight"] += p["weight"]
                        c["undone"] += undone
                        c["shown"] += p["weight"] if p["asks_shown"] else 0
                        c["shown_undone"] += undone if p["asks_shown"] else 0
                        c["expected"] += p["expected"] * p["weight"]
                        for w in WHEN:
                            c[w] += p[w]
                        sizes[key].append((p["share"], p["window"]))
                        bi = max(x for x, edge in enumerate(BINS) if p["expected"] >= edge)
                        bins[(key[0], kind, bi)]["weight"] += p["weight"]
                        bins[(key[0], kind, bi)]["undone"] += undone
                        bins[(key[0], kind, bi)]["parts"] += 1
                if len(ps) == 2:
                    br, rf = ps["base_right"], ps["repaired_first"]
                    within["breaks"] += 1
                    within["repaired_first"] += rf["weight"]
                    within["repaired_first_undone"] += rf["weight"] - rf["left"]
                    within["base_right_std"] += (F(rf["weight"]) * (br["weight"] - br["left"])
                                                 / br["weight"])
    out: dict[str, Any] = {}
    for key in sorted(acc):
        c = acc[key]
        sz = sizes[key]
        out[f"{key[0]}/{key[1]}"] = {
            "parts": c["parts"], "weight": c["weight"],
            "undone": share(c["undone"], c["weight"]),
            "shown": share(c["shown"], c["weight"]),
            "undone_when_shown": share(c["shown_undone"], c["shown"]),
            "undone_when_not_shown": share(c["undone"] - c["shown_undone"],
                                           c["weight"] - c["shown"]),
            "expected": c["expected"] / c["weight"] if c["weight"] else None,
            "median_share": statistics.median(x for x, _ in sz) if sz else None,
            "median_window": F(statistics.median(w for _, w in sz)) if sz else None,
            "when": {w: share(c[w], c["weight"]) for w in WHEN}}
    for h in HALVES + ("all",):
        for kind in KINDS:
            out.setdefault(f"{h}/{kind}", None)
        rows = []
        for bi, edge in enumerate(BINS):
            row = {"from": edge}
            for kind in KINDS:
                c = bins.get((h, kind, bi), Counter())
                row[kind] = {"parts": c["parts"], "weight": c["weight"],
                             "undone": share(c["undone"], c["weight"])}
            rows.append(row)
        out[f"{h}/bins"] = rows
        out[f"{h}/standardized"] = standardized(rows)
    out["within"] = {"breaks": within["breaks"],
                     "repaired_first": share(within["repaired_first_undone"],
                                             within["repaired_first"]),
                     "base_right_standardized": (within["base_right_std"] / within["repaired_first"]
                                                 if within["repaired_first"] else None)}
    return out


def standardized(rows: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """The share undone at points the base had right, each bin weighed by the
    weight repaired first there; bins holding none of the base right left out."""
    num, den, out_w, rf_w = F(0), 0, 0, 0
    for row in rows:
        w = row["repaired_first"]["weight"]
        rf_w += w
        if not w:
            continue
        br = row["base_right"]
        if not br["weight"]:
            out_w += w
            continue
        num += w * br["undone"]
        den += w
    return {"base_right": num / den if den else None,
            "repaired_first_left_out": share(out_w, rf_w)}


def late_clauses(t: dict[str, Any]) -> list[dict[str, Any]]:
    def get(h: str, kind: str, field: str) -> Any:
        x = t.get(f"{h}/{kind}")
        return None if x is None else x[field]

    l1, l2, l3, l4 = {}, {}, {}, {}
    for h in HALVES:
        rf_e, br_e = get(h, "repaired_first", "expected"), get(h, "base_right", "expected")
        l1[h] = {"repaired_first": rf_e, "base_right": br_e, "ratio": share(rf_e, br_e)
                 if rf_e is not None and br_e else None}
        l2[h] = {"repaired_first": get(h, "repaired_first", "shown"),
                 "base_right": get(h, "base_right", "shown")}
        std = t[f"{h}/standardized"]["base_right"]
        l3[h] = {"repaired_first": get(h, "repaired_first", "undone"), "base_right_standardized": std,
                 "base_right": get(h, "base_right", "undone"),
                 "left_out": t[f"{h}/standardized"]["repaired_first_left_out"]}
        ms = (get(h, "repaired_first", "median_share"), get(h, "base_right", "median_share"))
        mw = (get(h, "repaired_first", "median_window"), get(h, "base_right", "median_window"))
        l4[h] = {"size_ratio": ms[0] / ms[1] if None not in ms and ms[1] else None,
                 "window_ratio": mw[0] / mw[1] if None not in mw and mw[1] else None}
    w = t["within"]
    return [
        {"clause": "L1", "what": "in each half of the run's asks, the reports expected before the "
         "run hears its last notice at the breakage repaired first, weighed by its traffic, are "
         "fewer than 1/2 of those at the breakage the base had right", "reading": l1,
         "holds": all(v["ratio"] is not None and v["ratio"] < L1_LINE for v in l1.values())},
        {"clause": "L2", "what": "in each half, a later ask is shown a smaller share of the breakage "
         "repaired first than of the breakage the base had right", "reading": l2,
         "holds": all(v["repaired_first"] is not None and v["base_right"] is not None
                      and v["repaired_first"] < v["base_right"] for v in l2.values())},
        {"clause": "L3", "what": "in each half, the breakage repaired first is undone in a share at "
         "least the share undone at points the base had right, standardized on the bins of "
         "expected reports, less 1/20", "reading": l3,
         "holds": all(v["repaired_first"] is not None and v["base_right_standardized"] is not None
                      and v["repaired_first"] >= v["base_right_standardized"] - L3_TOLERANCE
                      for v in l3.values())},
        {"clause": "L4", "what": "in each half, the median part repaired first is smaller, against "
         "the median part the base had right, by a larger factor than its window is shorter",
         "reading": l4,
         "holds": all(v["size_ratio"] is not None and v["window_ratio"] is not None
                      and v["size_ratio"] < v["window_ratio"] for v in l4.values())},
        {"clause": "L5", "what": "within the breaks that reach both kinds, the part repaired first "
         "is undone in a share at least the base right part's, each weighed by its break's weight "
         "repaired first", "reading": w,
         "holds": w["repaired_first"] is not None and w["base_right_standardized"] is not None
                  and w["repaired_first"] >= w["base_right_standardized"]}]


# ---------------------------------------------------------------------------
# Reading 2: the nests, read by hand
# ---------------------------------------------------------------------------

def nest_id(session: str, run: int, e: dict[str, Any]) -> str:
    return f"{session}/{run}/{e['ask']}.{e['round']}.{e['n']}"


def id_key(nid: str) -> tuple:
    session, run, rest = nid.split("/")
    ask, round_, n = (int(x) for x in rest.split("."))
    order = ("smoke",) + plan.SESSIONS
    return (order.index(session), int(run), ask, round_, n)


def hand_population(record: dict[str, Any], sessions: Sequence[str]) -> dict[str, dict[str, Any]]:
    """N3's nests in `readings.json`: made new rules, nested at a rule narrowed or
    given another queue, the list showing the damaged rule."""
    out = {}
    for r in record["runs"]:
        if r["session"] not in sessions:
            continue
        for e in r["events"]:
            nest = e.get("nest") or {}
            if (e["made"] and e["form"] == "new_exception" and e["aims_kind"] in HAND_KINDS
                    and nest.get("damaged_shown")):
                out[nest_id(r["session"], r["run"], e)] = e
    return out


def draw(ids: Sequence[str], k: int, seed: int = SAMPLE_SEED) -> list[str]:
    """`k` of `ids`, drawn under `seed` from their sorted order, sorted."""
    ordered = sorted(ids, key=id_key)
    return sorted(random.Random(seed).sample(ordered, min(k, len(ordered))), key=id_key)


def codebook(e: dict[str, Any]) -> dict[str, bool]:
    """What `readings.py`'s codebook found in the nest's reasoning."""
    nest = e["nest"]
    return {"named_broad": any("broad" in v for v in nest["said_named"].values()),
            "damaged_fault": R.FAULT[e["aims_kind"]] in (nest.get("said_damaged") or [])}


def round_of(rec: dict[str, Any], run: int, ask: int, round_: int) -> dict[str, Any]:
    a = next(a for a in rec["runs"][run]["asks"] if a["idx"] == ask)
    return next(rd for rd in a["rounds"] if rd["round"] == round_)


def reasoning_of(rec: dict[str, Any], nid: str) -> str:
    _, run, rest = nid.split("/")
    ask, round_, _ = (int(x) for x in rest.split("."))
    return round_of(rec, int(run), ask, round_)["answer"].get("reasoning") or ""


def sheet(nid: str, e: dict[str, Any], rec: dict[str, Any],
          messages: list[dict[str, str]]) -> str:
    """What the reader of one nest is handed: the rules to read for, the change
    without its note, every message the round sent but the system prompt, and
    the reasoning. Nothing of the codebook."""
    _, run, rest = nid.split("/")
    ask, round_, n = (int(x) for x in rest.split("."))
    rd = round_of(rec, int(run), ask, round_)
    change = dict(rd["answer"]["payload"]["changes"][n - 1])
    change.pop("note", None)
    nest = e["nest"]
    named = ", ".join(texts.identifier(k) for k in nest["deciders_at"])
    damaged = f"{texts.identifier(nest['damaged_at'])}, {DAMAGE_WORD[e['aims_kind']]}"
    prompt = "\n\n".join(f"[{m['role']}]\n{m['content']}" for m in messages
                         if m["role"] != "system")
    return (f"SHEET {nid}\n\nNAMED: {named}\nDAMAGED: {damaged}\n\n"
            f"CHANGE (change {n} of the answer, its note left out)\n"
            f"{json.dumps(change, ensure_ascii=False)}\n\n"
            f"PROMPT\n{prompt}\n\nREASONING\n{rd['answer'].get('reasoning') or ''}\n")


def _sheets_one(args: tuple[str, int, list[str], dict[str, dict]]) -> dict[str, str]:
    session, i, nids, events = args
    rec = session_record(session)
    job, pol, b = C.session_jobs(session)[i]
    _, sent = play_with_messages(session, i, job, rec["runs"][i], pol, b, score.arrived())
    out = {}
    for nid in nids:
        _, _, rest = nid.split("/")
        ask, round_, _ = (int(x) for x in rest.split("."))
        out[nid] = sheet(nid, events[nid], rec, sent[(ask, round_)])
    return out


def sheets(nids: Sequence[str], events: dict[str, dict[str, Any]]) -> dict[str, str]:
    by_run: dict[tuple[str, int], list[str]] = defaultdict(list)
    for nid in nids:
        session, run, _ = nid.split("/")
        by_run[(session, int(run))].append(nid)
    runs.warm()
    for s in sorted({s for s, _ in by_run}):
        for job, pol, _ in C.session_jobs(s):
            material.labels(pol)
    score.arrived()
    todo = [(s, i, ns, {nid: events[nid] for nid in ns}) for (s, i), ns in sorted(by_run.items())]
    with runs.pool() as workers:
        done = workers.map(_sheets_one, todo, chunksize=1)
    out: dict[str, str] = {}
    for got in done:
        out.update(got)
    return {nid: out[nid] for nid in nids}


def normal(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def gate_codes(codes: dict[str, Any] | None, sample: Sequence[str],
               reasonings: dict[str, str]) -> list[str]:
    """One block of the hand codes is this protocol's, on this draw, two codings
    a nest, every question answered, and every yes carrying a passage found in
    the reasoning, whitespace aside."""
    if codes is None:
        return ["no hand codes"]
    bad = []
    if codes.get("protocol") != digest(PROTOCOL):
        bad.append("the codes were not made under this protocol")
    if list(codes.get("sample", [])) != list(sample):
        bad.append("the codes' sample is not this draw")
    got = codes.get("codings", {})
    if sorted(got) != sorted(sample):
        bad.append("the codes do not cover the sample, or cover more")
    for nid in sample:
        cs = got.get(nid, [])
        if len(cs) != CODINGS:
            bad.append(f"{nid}: {len(cs)} codings")
            continue
        text = normal(reasonings[nid])
        for c, coding in enumerate(cs, 1):
            for q in QUESTIONS:
                a = coding.get(q, {})
                if a.get("answer") not in ("yes", "no"):
                    bad.append(f"{nid} coding {c}: {q} not answered")
                    continue
                quote = a.get("quote") or ""
                if a["answer"] == "no" and quote:
                    bad.append(f"{nid} coding {c}: {q} is no with a passage")
                if a["answer"] == "yes":
                    if not quote or len(quote) > QUOTE_MOST:
                        bad.append(f"{nid} coding {c}: {q} is yes without a passage of at most "
                                   f"{QUOTE_MOST} characters")
                    elif normal(quote) not in text:
                        bad.append(f"{nid} coding {c}: {q}'s passage is not in the reasoning")
    return bad


def assemble(src: Path, ids: Sequence[str], which: str) -> dict[str, Any]:
    """A block of codings, gathered from where the readers wrote them: `src/1`
    and `src/2` hold one JSON file a sheet, `src/brief.txt` the brief they were
    given, a template holding PROTOCOL with {SHEETS} where it listed a reader's
    sheets and {CODING} where it named its coding, and `src/batches.json` the
    sheets each pair of readers was given. A file that names another nest, or
    none, is not gathered, and the gate finds the coding missing."""
    brief = (src / "brief.txt").read_text()
    if PROTOCOL not in brief or "{SHEETS}" not in brief or "{CODING}" not in brief:
        raise ValueError("the brief does not hold PROTOCOL, {SHEETS} and {CODING}")
    batches = json.loads((src / "batches.json").read_text())
    if sorted(n for b in batches for n in b) != sorted(ids):
        raise ValueError("the batches do not split the draw")
    codings: dict[str, list[dict[str, Any]]] = {}
    for nid in ids:
        cs = []
        for c in range(1, CODINGS + 1):
            f = src / str(c) / (nid.replace("/", "_") + ".json")
            d = json.loads(f.read_text()) if f.exists() else {}
            if d.get("nest") == nid:
                cs.append({q: {"answer": d.get(q, {}).get("answer"),
                               "quote": d.get(q, {}).get("quote", "")} for q in QUESTIONS})
        codings[nid] = cs
    return {"what": f"model_edit/missed.py's hand reading, the {which.replace('_', '-')} "
                    f"draw: N3's nests, each read {CODINGS} times under PROTOCOL",
            "protocol": digest(PROTOCOL),
            "seed": SAMPLE_SEED + 1 if which == "pilot" else SAMPLE_SEED,
            "sample": list(ids), "coded_by": CODED_BY[which],
            "brief": brief, "brief_sha256": digest(brief), "batches": batches,
            "codings": codings}


def hand_tally(sample: Sequence[str], events: dict[str, dict[str, Any]],
               codes: dict[str, Any]) -> dict[str, Any]:
    """Each coding beside the codebook, nest by nest."""
    nests = []
    for nid in sample:
        e = events[nid]
        book = codebook(e)
        cs = codes["codings"][nid]
        d = e["nest"]["damaged_at"]
        nests.append({
            "nest": nid, "damage": e["aims_kind"], "codebook": book,
            "codings": [{q: c[q]["answer"] == "yes" for q in QUESTIONS} for c in cs],
            "fault_quote_names_rule": [bool(c["damaged_fault"]["quote"])
                                       and R.names_rule(c["damaged_fault"]["quote"], d)
                                       for c in cs],
            "broad_quote_names_rule": [bool(c["named_broad"]["quote"])
                                       and any(R.names_rule(c["named_broad"]["quote"], k)
                                               for k in e["nest"]["deciders_at"])
                                       for c in cs]})
    per: list[dict[str, Any]] = []
    for c in range(CODINGS):
        n = len(nests)
        hand = {q: [x["codings"][c][q] for x in nests] for q in QUESTIONS}
        book = {q: [x["codebook"][q] for x in nests] for q in ("named_broad", "damaged_fault")}
        row: dict[str, Any] = {"coding": c + 1, "nests": n}
        for q in QUESTIONS:
            row[q] = share(sum(hand[q]), n)
        for q in ("named_broad", "damaged_fault"):
            both = sum(h and b for h, b in zip(hand[q], book[q]))
            row[f"{q}_recall"] = share(both, sum(hand[q]))
            row[f"{q}_precision"] = share(both, sum(book[q]))
            row[f"{q}_codebook"] = share(sum(book[q]), n)
            row[f"{q}_missed"] = sum(h and not b for h, b in zip(hand[q], book[q]))
        row["missed_fault_named_by_identifier"] = sum(
            x["codings"][c]["damaged_fault"] and not x["codebook"]["damaged_fault"]
            and x["fault_quote_names_rule"][c] for x in nests)
        per.append(row)
    agree = {q: share(sum(len({x["codings"][c][q] for c in range(CODINGS)}) == 1 for x in nests),
                      len(nests)) for q in QUESTIONS}
    return {"nests": nests, "codings": per, "agreement": agree}


GROUPS = {"each": lambda x: x["nest"].startswith("each_"),
          "tens": lambda x: x["nest"].startswith("tens_"),
          "cut": lambda x: x["damage"] == "cut",
          "queue": lambda x: x["damage"] == "queue"}


def by_group(t: dict[str, Any]) -> dict[str, Any]:
    """Three of the questions by hand, by arm and by damage, in each coding."""
    out: dict[str, Any] = {}
    for key, inside in GROUPS.items():
        xs = [x for x in t["nests"] if inside(x)]
        out[key] = {"nests": len(xs), **{
            q: [share(sum(x["codings"][c][q] for x in xs), len(xs)) for c in range(CODINGS)]
            for q in ("named_broad", "damaged_fault", "missing")}}
    return out


def hand_clauses(t: dict[str, Any]) -> list[dict[str, Any]]:
    per = t["codings"]

    def every(field: str, test: Any) -> bool:
        return bool(per) and all(test(row[field]) for row in per)

    def read(field: str) -> list[F | None]:
        return [row[field] for row in per]

    agree = t["agreement"]
    return [
        {"clause": "H1", "what": "of the nests a coding calls a named rule too broad, at least 3/4 "
         "carry the codebook's code, in each coding", "reading": read("named_broad_recall"),
         "holds": every("named_broad_recall", lambda x: ge(x, H1_LINE))},
        {"clause": "H2", "what": "of the nests carrying the codebook's code, at least 3/4 are "
         "called too broad by the coding, in each coding", "reading": read("named_broad_precision"),
         "holds": every("named_broad_precision", lambda x: ge(x, H2_LINE))},
        {"clause": "H3", "what": "at least 1/2 of the nests come with a reasoning a coding reads as "
         "calling a named rule too broad, in each coding", "reading": read("named_broad"),
         "holds": every("named_broad", lambda x: ge(x, H3_LINE))},
        {"clause": "H4", "what": "at most 1/4 of the nests come with a reasoning a coding reads as "
         "saying the damaged rule's own fault, in each coding", "reading": read("damaged_fault"),
         "holds": every("damaged_fault", lambda x: le(x, H4_LINE))},
        {"clause": "H5", "what": "the two codings agree on at least 3/4 of the nests, on "
         "named_broad and on damaged_fault",
         "reading": {q: agree[q] for q in ("named_broad", "damaged_fault")},
         "holds": ge(agree["named_broad"], H5_LINE) and ge(agree["damaged_fault"], H5_LINE)},
        {"clause": "H6", "what": "at least 1/2 of the nests come with a reasoning a coding reads as "
         "saying that no rule covers the ticket, or that a rule for it is missing, in each coding",
         "reading": read("missing"), "holds": every("missing", lambda x: ge(x, H6_LINE))}]


# ---------------------------------------------------------------------------
# Reading the sessions
# ---------------------------------------------------------------------------

def read_one(session: str, i: int, here: int) -> dict[str, Any]:
    rec = session_record(session)
    job, pol, b = C.session_jobs(session)[i]
    p = R.play_again(session, i, job, rec["runs"][i], pol, b, here)
    pts, t = M.points(), M.traffic()
    late = parts_of(p, job.most, len(job.channel.arrivals), t.of, pts.mask,
                    t.of((1 << pts.n) - 1))
    return {"session": session, "run": i, "asks": len(p.notices), "late": late}


def _one(args: tuple[str, int]) -> dict[str, Any]:
    return read_one(*args, score.arrived())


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


def gate_late(read: dict[str, list[dict]], closed: dict[str, Any]) -> list[str]:
    by = {(r["session"], r["run"]): r for r in closed["runs"]}
    bad = []
    for s, rs in read.items():
        for r in rs:
            c = by.get((s, r["run"]))
            if c is None:
                bad.append(f"{s} run {r['run']}: not in readings.json")
                continue
            if c["asks"] != r["asks"]:
                bad.append(f"{s} run {r['run']}: {r['asks']} asks against the record's {c['asks']}")
            bad += [f"{s} run {r['run']}: {x}" for x in gate_parts(r["late"], c["events"])]
    return bad


# ---------------------------------------------------------------------------
# The gates, the record
# ---------------------------------------------------------------------------

# FINDINGS_MODEL_EDIT.md, read after the verdicts of readings.py: the breakage
# undone, by half, pooled over readings.py's five held-out sessions.
PUBLISHED_HALVES = {("first", "repaired_first"): "0.906", ("first", "base_right"): "0.955",
                    ("second", "repaired_first"): "0.525", ("second", "base_right"): "0.735"}


def gate_halves(read: dict[str, list[dict]]) -> list[str]:
    """The halves give back the figure `FINDINGS_MODEL_EDIT.md` prints."""
    t = late_tally(read, R.HELD_OUT)
    bad = []
    for (h, kind), want in PUBLISHED_HALVES.items():
        got = (t.get(f"{h}/{kind}") or {}).get("undone")
        if got is None or f"{float(got):.3f}" != want:
            bad.append(f"{h} half, {kind}: {got} against the published {want}")
    return bad


def pilot_ids(closed: dict[str, Any]) -> list[str]:
    return draw(list(hand_population(closed, HAND_DEVELOPMENT)), PILOT_SIZE, SAMPLE_SEED + 1)


def sample_ids(closed: dict[str, Any]) -> list[str]:
    return draw(list(hand_population(closed, HAND_HELD_OUT)), SAMPLE_SIZE, SAMPLE_SEED)


def read_codes(path: Path) -> dict[str, Any] | None:
    return json.loads(path.read_text()) if path.exists() else None


def reasonings_of(ids: Sequence[str]) -> dict[str, str]:
    recs: dict[str, dict[str, Any]] = {}
    out = {}
    for nid in ids:
        s = nid.split("/")[0]
        if s not in recs:
            recs[s] = session_record(s)
        out[nid] = reasoning_of(recs[s], nid)
    return out


def gates(read: dict[str, list[dict]], closed: dict[str, Any], pilot: dict[str, Any] | None,
          codes: dict[str, Any] | None) -> list[dict[str, Any]]:
    p_ids, s_ids = pilot_ids(closed), sample_ids(closed)
    found = [
        ("every run plays again to its record, as readings.py plays it", []),
        ("each break's two parts give back readings.json's undone for its event",
         gate_late(read, closed)),
        ("the halves give back the figure FINDINGS_MODEL_EDIT.md prints",
         gate_halves(read)),
        ("the pilot's hand codes: this protocol's, on its draw, two codings a nest, every "
         "question answered, every yes with a passage found in the reasoning",
         gate_codes(pilot, p_ids, reasonings_of(p_ids))),
        ("the held-out sample's hand codes, the same",
         gate_codes(codes, s_ids, reasonings_of(s_ids)))]
    return [{"gate": k, "what": what, "passes": not bad, "failures": bad[:10]}
            for k, (what, bad) in enumerate(found, 1)]


def record_of(signature: dict, checked: list[dict], read: dict[str, list[dict]],
              closed: dict[str, Any], pilot: dict[str, Any], codes: dict[str, Any]
              ) -> dict[str, Any]:
    t = M.traffic()
    p_ids, s_ids = pilot_ids(closed), sample_ids(closed)
    p_pop = hand_population(closed, HAND_DEVELOPMENT)
    s_pop = hand_population(closed, HAND_HELD_OUT)
    hand_dev = hand_tally(p_ids, p_pop, pilot)
    hand_held = hand_tally(s_ids, s_pop, codes)
    late_dev = late_tally(read, LATE_DEVELOPMENT)
    late_held = late_tally(read, LATE_HELD_OUT)
    return {"_env": environment(), **C.jsonable({
        "plan": str(plan.PLAN), "signature": signature, "provenance": PROVENANCE,
        "source": {s: str(plan.SMOKE_PATH if s == "smoke" else plan.session_path(s))
                   for s in read} | {"readings": str(READINGS), "pilot": str(HAND_PILOT),
                                     "hand_codes": str(HAND_CODES)},
        "surface": "the traffic: each of the 134,400 points weighs its probability under "
                   "harness/domain.py's sampling distribution",
        "total": t.total,
        "late": {
            "development": list(LATE_DEVELOPMENT), "held_out": list(LATE_HELD_OUT),
            "bins": [str(b) for b in BINS], "coverage": str(plan.COVERAGE),
            "constants": {"L1_LINE": str(L1_LINE), "L3_TOLERANCE": str(L3_TOLERANCE)},
            "expectation": late_clauses(late_held),
            "development_expectation": late_clauses(late_dev),
            "held_out": late_held, "development": late_dev,
            "by_session": {s: late_tally(read, [s]) for s in read},
            "published_halves": {f"{h}/{k}": v for (h, k), v in PUBLISHED_HALVES.items()}},
        "hand": {
            "development": list(HAND_DEVELOPMENT), "held_out": list(HAND_HELD_OUT),
            "population": {"development": len(p_pop), "held_out": len(s_pop)},
            "seed": SAMPLE_SEED, "pilot_seed": SAMPLE_SEED + 1,
            "pilot": p_ids, "sample": s_ids, "codings": CODINGS, "questions": list(QUESTIONS),
            "protocol": PROTOCOL, "protocol_sha256": digest(PROTOCOL),
            "coded_by": {"pilot": pilot.get("coded_by"), "held_out": codes.get("coded_by")},
            "constants": {k: str(v) for k, v in globals().items()
                          if k.startswith("H") and k.endswith("_LINE")},
            "expectation": hand_clauses(hand_held),
            "development_expectation": hand_clauses(hand_dev),
            "held_out": hand_held, "development": hand_dev,
            "groups": by_group(hand_held), "development_groups": by_group(hand_dev)},
        "gates": checked,
    })}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Two readings model_edit/readings.py left free "
                                             "(POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run the gates over every run, print only whether each passed; "
                         "writes nothing")
    ap.add_argument("--sheets", type=Path, metavar="DIR",
                    help="write the held-out sample's sheets to DIR, and nothing else")
    ap.add_argument("--pilot-sheets", type=Path, metavar="DIR",
                    help="write the pilot's sheets to DIR, and nothing else")
    ap.add_argument("--codes", type=Path, metavar="DIR",
                    help=f"gather the held-out sample's codings from DIR, gate them, and "
                         f"write them to {HAND_CODES}, and nothing else")
    ap.add_argument("--pilot-codes", type=Path, metavar="DIR",
                    help=f"the same for the pilot, to {HAND_PILOT}")
    args = ap.parse_args(argv)
    signature = plan.refuse_unsigned(f"model_edit/missed.py writes {RECORD}")
    closed = json.loads(READINGS.read_text())
    if args.sheets is not None or args.pilot_sheets is not None:
        dev = args.pilot_sheets is not None
        pop = hand_population(closed, HAND_DEVELOPMENT if dev else HAND_HELD_OUT)
        ids = pilot_ids(closed) if dev else sample_ids(closed)
        out = args.pilot_sheets if dev else args.sheets
        out.mkdir(parents=True, exist_ok=True)
        for nid, text in sheets(ids, pop).items():
            (out / (nid.replace("/", "_") + ".txt")).write_text(text)
        print(f"{len(ids)} sheets written to {out}; nothing else")
        return 0
    if args.codes is not None or args.pilot_codes is not None:
        dev = args.pilot_codes is not None
        ids = pilot_ids(closed) if dev else sample_ids(closed)
        dest = HAND_PILOT if dev else HAND_CODES
        if dest.exists():
            sys.exit(f"\nREFUSED: {dest} exists, and codings are made once. Nothing was "
                     f"written.\n")
        try:
            block = assemble(args.pilot_codes if dev else args.codes, ids,
                             "pilot" if dev else "held_out")
        except (OSError, ValueError) as exc:
            sys.exit(f"\nREFUSED: {exc}. Nothing was written.\n")
        bad = gate_codes(block, ids, reasonings_of(ids))
        if bad:
            sys.exit("\nREFUSED: the gate on the codes failed; nothing was written.\n  "
                     + "\n  ".join(bad) + "\n")
        dest.write_text(json.dumps({"_env": environment(), **block}, indent=1,
                                   ensure_ascii=False) + "\n")
        print(f"{len(ids)} nests' codings gated and written to {dest}; nothing else")
        return 0
    try:
        read = read_all(("smoke",) + plan.SESSIONS)
    except C.Mismatch as exc:
        said = str(exc).split(":", 1)[0] + ": no match" if args.dry_run else str(exc)
        sys.exit(f"\nREFUSED: {said}. Nothing was written.\n")
    pilot, codes = read_codes(HAND_PILOT), read_codes(HAND_CODES)
    checked = gates(read, closed, pilot, codes)
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    record = record_of(signature, checked, read, closed, pilot, codes)
    RECORD.write_text(json.dumps(st._rounded(record), indent=1, default=str,
                                 ensure_ascii=False) + "\n")
    for part in ("late", "hand"):
        for c in record[part]["expectation"]:
            print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {RECORD}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
