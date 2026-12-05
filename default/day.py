"""
DRAW OR DAY: WHY THE IMPASSE NOTICE MOVED BETWEEN PERIODS.
`DF-a` asked the impasse notice, `PLAN_CAUSE.md`'s arm `i`, again at the same 136
tickets, and read its share whole a tenth below that plan's: −13/126, the mean
over 126 tickets of today's share less that plan's, with an error of 0.0335
(`DF-a` refuted, thin). The empty base, asked beside it on the same days, did
not move. `FINDINGS_DEFAULT.md`'s *What Stage C does not settle*, item 6, asks
whether the notice moved by the draw or by the day: whether two draws a ticket
in each period differ that much by chance, or something between 2026-11-26 and
2026-12-03 changed what the notice draws. Asked for by Sergi on 2026-12-05,
after Stage C. Free on the records. POST-RUN.

--------------------------------------------------------------------------
THE DRAWS
--------------------------------------------------------------------------
A draw is one answer to one prompt: level 3's system prompt and one user
message, a paragraph and the ticket. Every draw read here was asked under
`PLAN_DEFAULT.md`'s request, which is `PLAN_CAUSE.md`'s and the loop's first
call's: the model, temperature 0, reasoning at high effort, 16,000 tokens, and
DeepInfra's fp8 endpoint with no fallback. Eight plans' records hold such
draws, in four windows, dated in UTC as the records keep them:

  early     PLAN_PLACEMENT.md  its smoke run, the bridge's DeepInfra half and
                               its six runs, v1b and v1c: 2026-11-07 and 08;
            PLAN_WHOLE.md      its smoke run and its six runs, v1c and v1d:
                               2026-11-09 and 10;
            PLAN_HALVES.md     its four sessions: 2026-11-10 and 11;
  late      PLAN_CAUSE.md      its four sessions: 2026-11-25 and 26;
            PLAN_IMPASSE.md    its smoke run and its six runs, v1c and v1n:
                               2026-11-28;
  turn      PLAN_DECIDED.md    its four sessions: 2026-11-30 and 12-01;
            PLAN_REPORTED.md   its smoke run and its six runs, v1c and v1r:
                               2026-12-02;
  December  PLAN_DEFAULT.md    its four sessions: 2026-12-03 and 04.

A loop's draw is an escalation's first call. Its placement call carries the
draft, so it is not one.

**A prompt** is a text and a ticket. The texts read:
- `i`, v2b's paragraph and the impasse notice: `PLAN_CAUSE.md`'s and
  `PLAN_DEFAULT.md`'s arm `i`, and v1n's first call where the notice was sent,
  at its impasses. Late and December;
- `e`, the empty base: arm `e` of `PLAN_HALVES.md`, `PLAN_CAUSE.md` and
  `PLAN_DEFAULT.md`. Early, late and December;
- `v`, v2b's paragraph: arm `v` of `PLAN_HALVES.md`, `PLAN_CAUSE.md` and
  `PLAN_DECIDED.md`; every first call of v1b and v1c; v1n's away from its
  impasses, v1r's away from its reported errors; and the bridge's. Early, late
  and turn: no record of December sent it;
- `n` and `s`, `PLAN_DEFAULT.md`'s arms. December alone, so read only inside it.

Not read: `PLAN_WHOLE.md`'s T1, `PLAN_HALVES.md`'s `h` and `o`,
`PLAN_CAUSE.md`'s and `PLAN_DECIDED.md`'s `r`, `PLAN_DECIDED.md`'s `q` and `d`,
and v1r's notice. **Left out**, as `impasse/draws.py` leaves them out: an answer
that failed, that is not an object, or that another provider served; and an
answer kept after a retry for a failed parse, which is not a draw of the
prompt's bytes.

--------------------------------------------------------------------------
WHAT IT READS OF EACH DRAW
--------------------------------------------------------------------------
- **its class**, as Stage C classes a first-call draft (`whole/paragraph.py`'s
  `classed`), and a draft whose operator the DSL refuses classed *no rule*, as
  `default/score.py`'s `refused_by_the_dsl` does;
- **its kind**: whole or not whole, for a draft of the right queue that names a
  valid rule; none otherwise (`impasse/notice.py`'s `kind`). A share of kinds is
  `DF-a`'s `W`;
- **whether it names the governing rule's queue**, whatever its conditions;
- **the reasoning tokens of the attempt kept**, beside, for no clause.

--------------------------------------------------------------------------
THE MOVE AND ITS NULL
--------------------------------------------------------------------------
For a text and two sides of its draws, A and B (two windows, or two sources
inside one), and a label of each draw (its kind, or whether it names the
governing rule's queue):
- **the prompts read** are those with a labelled draw on each side;
- **the move** is the mean over them of B's share less A's, each prompt
  weighed alike, as `DF-a` weighs its tickets;
- **its null** keeps every draw on its prompt and deals the prompt's labels
  between the sides again, as many to each side as it drew: if the day did
  nothing, every deal is as likely as the one the records hold. `N_PERM` deals,
  seeded from a string, `PERM_SEED` and the test's name, so that no test's draws
  depend on another's or on `PYTHONHASHSEED`;
- **p** is the share of deals, the records' own counted once, whose move lies
  as far from zero as the records', either way. Every move is compared as an
  integer, so a tie is a tie.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. **The bytes.** Every ask's digest is its builder's for its arm, ticket and
     repetition, and every `PLAN_DEFAULT.md` session was produced under its
     protocol. At every ticket a draw reads, `i`'s messages are the same in
     `PLAN_CAUSE.md`, `PLAN_DEFAULT.md` and `impasse/protocol.py`; `e`'s in
     `PLAN_HALVES.md`, `PLAN_CAUSE.md` and `PLAN_DEFAULT.md`; and `v`'s in
     `PLAN_HALVES.md`, `PLAN_CAUSE.md`, `PLAN_DECIDED.md`, the loop's and
     `impasse/protocol.py`'s. Every loop record keeps the system prompt, the
     paragraphs and the fingerprint its protocol sends; v1n sent the notice at
     its impasses and nowhere else, v1r named a decision at its reported errors
     and nowhere else, and no other record sent either. Every draw of the
     bridge's DeepInfra half carries the digest of `v`'s messages.
  2. **The request.** Every record kept `PLAN_DEFAULT.md`'s model,
     temperature, settings and provider, and the bridge's DeepInfra half too.
  3. **The provider and the call.** No answer was served by another provider,
     and every loop draw is its escalation's first call.
  4. **The classes are the records'.** Each session's classes are its Stage
     C's, arm by arm: `PLAN_HALVES.md`'s, `PLAN_CAUSE.md`'s and
     `PLAN_DECIDED.md`'s over their passes, `PLAN_DEFAULT.md`'s over its passes
     and the defaults' session. The loops' first calls are `PLAN_IMPASSE.md`'s,
     `PLAN_WHOLE.md`'s and `PLAN_REPORTED.md`'s Stage C's, run by run, and
     `PLAN_PLACEMENT.md`'s as `placement/cost.py` recorded them; the bridge's
     as `PLAN_PLACEMENT.md`'s Stage C counts. The smoke runs and sessions, and
     the rarest queue's sessions but `PLAN_DEFAULT.md`'s, have no class on
     record, and are classed here alone.
  5. **The windows.** Every record was asked inside its window.
  6. **The null is a function of its seed.** Every test, at `N_CHECK` deals,
     gives the same count twice.
  7. **The move is `DF-a`'s and `DE-a`'s.** On their own selections, both
     passes against `PLAN_CAUSE.md`'s and every valid answer kept, the move
     under `i` is `DF-a`'s value over its 126 tickets, and under `v`, with
     `PLAN_DECIDED.md`'s passes, `DE-a`'s over its 110.

It refuses to write if any gate fails, and while the plan is unsigned, like
every writer of the package. `--dry-run` runs the gates, prints pass or fail
alone, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
A clause whose test reads no prompt has no value, and fails.

  Y1. **The notice moved by the day.** Under `i`, from late to December, the
      move of the kind is below zero, and its p is at most 1/20.
  Y2. **The empty base did not.** Under `e`, from late to December, the p of
      the move of the kind is above 1/20.
  Y3. **Nor did the notice inside the late window.** Under `i`, from
      `PLAN_CAUSE.md`'s asks to `PLAN_IMPASSE.md`'s loops, the p of the move of
      the kind is above 1/20.
  Y4. **Nor inside December.** Under `i`, from `PLAN_DEFAULT.md`'s first pass
      to its second, the p of the move of the kind is above 1/20.
  Y5. **Nor did v2b's paragraph across the turn.** Under `v`, from late to the
      turn, the p of the move of the kind is above 1/20.
  Y6. **The notice moved in the region and not in the queue.** Under `i`, from
      late to December, the p of the move of whether a draw names the governing
      rule's queue is above 1/20.

**The drafter's account.**
- **Y1 is the instrument, not a bet.** `DF-a` lay 3.1 of its errors below
  zero on the passes, and the null here reads every draw of each window, the
  loops' and the rarest queue's sessions included. A move of that size inside
  the deals of two draws a ticket would be rarer than one in twenty.
- **Y2 is trusted most.** Over both passes, `e` wrote the region whole in 195
  of 272 answers, against `PLAN_CAUSE.md`'s 200.
- **Y3 and Y4 say when.** `FINDINGS_IMPASSE.md`'s D found v1n's first calls
  under the notice drawing what `PLAN_CAUSE.md`'s asks drew, and `DF-a` read
  each of today's passes below that plan's, −1/12 and −13/113. So the drafter
  expects neither window to move inside itself, and the move to lie between
  2026-11-28 and 2026-12-03.
- **Y5 says whether the turn carried it.** `DE-a` read `v`'s share on
  `PLAN_DECIDED.md`'s passes 1/22 above `PLAN_CAUSE.md`'s (error 0.0357). The
  loops add draws on both sides, and the drafter expects them not to move it.
  `i` was not asked in the turn, and `v` was not asked in December, so if Y5
  holds the records cannot say whether `v` moved after 2026-12-02.
- **Y6 is the bet.** Today, `i` named another queue in 49 of its 384 answers
  over the passes and the defaults' session, and `e` in 6. The drafter reads
  that as the notice's own reading, stable across days: told that no rule
  matches, the model sometimes takes the ticket for one the manual's rules
  leave out. So it bets that what moved is whether the region is written
  whole, and not which queue is named.
- **If Y1 to Y5 hold**, the move is the day's: it lies between the late window
  and December, neither window moved inside itself, and the empty base, asked
  beside the notice on the same days, did not move with it. Six tests at 1/20
  each, so one clause could turn by chance alone.

**What the drafter had seen**:
- `results_default/FINDINGS_DEFAULT.md` whole, with `DF-a`'s value, its error
  and its value by pass, and the shares the account above cites; the notes
  `STATUS.md`, `IDEAS.md` and `CLAUDE.md` carry on `PLAN_HALVES.md`,
  `PLAN_CAUSE.md`, `PLAN_IMPASSE.md`, `PLAN_DECIDED.md`, `PLAN_REPORTED.md` and
  `PLAN_DEFAULT.md`; and `DE-a`'s value, error, tickets and values by pass in
  `results_decided/score.json`;
- `impasse/draws.py` and its expectation, E1 to E5, all of which held: under
  `v` and under `e` the draw did not move between the early window and the
  late one, κ under `v` was 0.44 early and 0.34 late, and case 44 was drawn
  whole in 4 of 16; and `reported/gain.py`'s pools of `v`, not split by window;
- the builders, classifiers and Stage C scorers this module calls;
- before writing the clauses, with no class, kind, queue, note or reasoning
  printed: which records hold draws under the request and when each was asked;
  how many draws each prompt has under each text, in each window and in each
  record; that `i` has 136 prompts in both the late window and December, `e`
  136 in every pair of its windows, and `v` 191 in the early and late windows
  and 149 in the late window and the turn; that five answers followed a retry
  for a failed parse; and the keys under which each plan's records keep their
  classes, not their counts.

**What the drafter had not seen**: any class, kind, queue, note or reasoning of
any draw beyond what the FINDINGS and the notes above quote; in particular
`PLAN_CAUSE.md`'s `i` and `e` by class, ticket or session, `PLAN_IMPASSE.md`'s
loops' draws but through D, and how often any record's `i` named another queue
beyond today's counts; the reasoning tokens of any record but the medians
`FINDINGS_DEFAULT.md` gives; and `results_default/day.json`, which did not
exist.

The dry run ran before the expectation was committed, and printed pass or fail
alone.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Asked for by Sergi on 2026-12-05, after Stage C of
`PLAN_DEFAULT.md`. The expectation above was written and committed before the
reading ran. Not a signed row, not on `STATUS.md`'s scoreboard, not a
calibration event. Zero API calls.

Usage:  python3 -m default.day --dry-run   # gates 1 to 7; writes nothing
        PYTHONHASHSEED=0 python3 -m default.day
"""

from __future__ import annotations

import argparse
import json
import math
import random
import statistics
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable

from harness.provenance import describe, environment

from cause import plan as cause_plan
from cause import prompts as CPR
from decided import plan as decided_plan
from decided import prompts as DPR
from halves import plan as halves_plan
from halves import prompts as HPR
from impasse import draws as ID
from impasse import notice as NO
from impasse import plan as impasse_plan
from impasse import protocol as im_protocol
from manual import instrument as MI
from placement import oncall as PO
from placement import plan as pl_plan
from reasoned_loop import governed as gv
from reasoned_loop import protocol as LP
from reported import gain as RG
from reported import plan as reported_plan
from reported import protocol as reported_protocol
from reuse import structure as st
from whole import paragraph as WP
from whole import plan as whole_plan
from whole import references as WR

from . import ask as dask
from . import plan
from . import prompts as DFP
from . import score as dscore

F = Fraction
WHOLE, NOT_WHOLE = NO.WHOLE, NO.NOT_WHOLE
I, E, V, N, S = "i", "e", "v", "n", "s"
TEXTS = (I, E, V, N, S)
LOOP, ASK, BRIDGE = ID.LOOP, ID.ASK, ID.BRIDGE
EARLY, LATE, TURN, DECEMBER = "early", "late", "turn", "december"
WINDOWS = {EARLY: ("2026-11-07", "2026-11-11"), LATE: ("2026-11-25", "2026-11-28"),
           TURN: ("2026-11-30", "2026-12-02"), DECEMBER: ("2026-12-03", "2026-12-04")}
PLAN_WINDOW = {"placement": EARLY, "whole": EARLY, "halves": EARLY, "cause": LATE,
               "impasse": LATE, "decided": TURN, "reported": TURN, "default": DECEMBER}
INVALID, PARSE_RETRY = ID.INVALID, ID.PARSE_RETRY
# The arms each plan's sessions asked that this reading reads.
READ = {"halves": (E, V), "cause": (I, E, V), "decided": (V,), "default": (I, E, N, S)}
BUILDERS = {"halves": HPR, "cause": CPR, "decided": DPR, "default": DFP}

# The null, fixed before the reading.
N_PERM = 10_000
N_CHECK = 500
PERM_SEED = 17
# The expectation's line.
P_LINE = F(1, 20)

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-05, after Stage C of PLAN_DEFAULT.md. The "
    "expectation in the module's docstring was written and committed before the reading "
    "ran. Not a signed row; no verdict moves.")


def record_path() -> Path:
    return plan.OUT / "day.json"


def load(path: Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


frac = NO.frac
jsonable = NO.jsonable


# ---------------------------------------------------------------------------
# The records
# ---------------------------------------------------------------------------

def loop_records() -> dict[str, tuple[str, dict]]:
    """Every loop record under the request, by name: `PLAN_PLACEMENT.md`'s,
    `PLAN_WHOLE.md`'s, `PLAN_IMPASSE.md`'s and `PLAN_REPORTED.md`'s."""
    return RG.loop_records()


def ask_records() -> dict[str, tuple[str, dict]]:
    """Every session of `PLAN_HALVES.md`, `PLAN_CAUSE.md`, `PLAN_DECIDED.md` and
    `PLAN_DEFAULT.md`, by name."""
    out = RG.ask_records()
    for s in plan.SESSIONS:
        out[f"default/{s}"] = ("default", load(plan.ask_path(s)))
    return out


def bridge_record() -> dict[str, Any]:
    return ID.bridge_record()


# ---------------------------------------------------------------------------
# Each draw
# ---------------------------------------------------------------------------

def loop_text(rec: dict, esc: dict) -> str | None:
    """The text a loop's first call sent, of those read: `i` where v1n sent the
    notice, `v` at every other first call of v1b, v1c, v1n and v1r, and None for
    v1d's T1 and v1r's notice."""
    prot, idx = rec["protocol"], esc["idx"]
    if prot in ("v1b", "v1c"):
        return V
    if prot == "v1n":
        return I if idx in {x for x in rec.get("notice_at") or [] if isinstance(x, int)} else V
    if prot == "v1r":
        return None if idx in RG.named_at(rec) else V
    return None


def class_of(ticket: int, payload: Any) -> str:
    """Stage C's class, a draft with an operator the DSL refuses classed *no
    rule*."""
    if dscore.refused_by_the_dsl(payload):
        return dscore.NO_RULE
    return WP.classed(ticket, payload)


def reasoning_tokens(call: dict) -> int | None:
    """The reasoning tokens of the attempt kept: the last that reached the
    model."""
    kept = [a for a in (call.get("call_attempts") or []) if not a.get("error")]
    return kept[-1].get("reasoning_tokens") if kept else None


@lru_cache(maxsize=None)
def governing(ticket: int) -> tuple[str, str]:
    """The rule of level 3's list that governs the ticket, and its queue."""
    space, cases, regions, truth, queues = WR._world()
    gov = PO.matched(gv.point_of(cases[ticket], space), regions)[0]
    return gov, queues[gov]


def a_draw(plan_key: str, name: str, source: str, text: str, ticket: int, call: dict,
           **where) -> dict[str, Any]:
    """One answer, with why it is left out, if it is; its class, kind and
    whether it names the governing rule's queue, if it is valid."""
    payload = call.get("payload")
    why = ID.left_out(call.get("failure"), payload, call.get("served_by"), call.get("retries"))
    gov, queue = governing(ticket)
    cls = class_of(ticket, payload) if why != INVALID else None
    return {"plan": plan_key, "record": name, "source": source,
            "window": PLAN_WINDOW[plan_key], "text": text, "ticket": ticket,
            "at_T_D": ticket in set(plan.DEFAULTS), "governing": gov,
            "left_out": why, "class": cls, "kind": NO.kind(cls) if cls is not None else None,
            "names_its_queue": None if cls is None else payload.get("action") == queue,
            "reasoning_tokens": reasoning_tokens(call), **where}


def loop_draws(loops: dict[str, tuple[str, dict]]) -> list[dict]:
    out = []
    for name, (key, rec) in loops.items():
        for esc in sorted(rec["escalations"], key=lambda x: x["idx"]):
            text = loop_text(rec, esc)
            if text is None:
                continue
            c0 = (esc.get("calls") or [{}])[0]
            out.append(a_draw(key, name, LOOP, text, esc["idx"], c0, cause=esc["kind"],
                              protocol=rec["protocol"]))
    return out


def ask_draws(asks: dict[str, tuple[str, dict]]) -> list[dict]:
    out = []
    for name, (key, rec) in asks.items():
        for r in rec["rows"]:
            if r["arm"] not in READ[key]:
                continue
            out.append(a_draw(key, name, ASK, r["arm"], r["ticket"], r,
                              session=r["session"], rep=r.get("rep", 0)))
    return out


def bridge_draws(bridge: dict) -> list[dict]:
    return [a_draw("placement", "placement/bridge", BRIDGE, V, a["idx"], a)
            for a in bridge["asks"] if a["provider"] == ID.DEEPINFRA]


def every_draw(loops, asks, bridge) -> list[dict]:
    return loop_draws(loops) + ask_draws(asks) + bridge_draws(bridge)


def kept(x: dict) -> bool:
    return x["left_out"] is None


# ---------------------------------------------------------------------------
# The move and its null
# ---------------------------------------------------------------------------

def KIND(x: dict) -> int | None:
    return None if x["kind"] is None else int(x["kind"] == WHOLE)


def QUEUE(x: dict) -> int | None:
    return None if x["names_its_queue"] is None else int(x["names_its_queue"])


def ALL_WHOLE(x: dict) -> int | None:
    """Whole among every valid draw, as `DF-b` to `DF-e` count `A`."""
    return None if x["class"] is None else int(x["class"] == WHOLE)


LABELS = {"kind": KIND, "queue": QUEUE, "whole_of_valid": ALL_WHOLE}


def sides(draws: list[dict], text: str, a: Callable[[dict], bool], b: Callable[[dict], bool],
          label: Callable[[dict], int | None], keep: Callable[[dict], bool] = kept
          ) -> dict[int, dict[str, list[int]]]:
    """By prompt, the labels of side A's and side B's draws, over the prompts
    with a labelled draw on each side."""
    by: dict[int, dict[str, list[int]]] = {}
    for x in draws:
        if x["text"] != text or not keep(x):
            continue
        lab = label(x)
        if lab is None:
            continue
        side = "a" if a(x) else "b" if b(x) else None
        if side is not None:
            by.setdefault(x["ticket"], {"a": [], "b": []})[side].append(lab)
    return {t: d for t, d in sorted(by.items()) if d["a"] and d["b"]}


def move(prompts: dict[int, dict[str, list[int]]]) -> Fraction | None:
    """The mean over prompts of B's share less A's, each prompt weighed alike."""
    if not prompts:
        return None
    return sum((F(sum(d["b"]), len(d["b"])) - F(sum(d["a"]), len(d["a"]))
                for d in prompts.values()), F(0)) / len(prompts)


def null(prompts: dict[int, dict[str, list[int]]], n_perm: int, name: str) -> dict[str, Any]:
    """The records' move against `n_perm` deals of each prompt's labels between
    the sides, as many to each as it drew: two-sided, every move an integer in
    units of 1/(L·P)."""
    if not prompts:
        return {"deals": n_perm, "as_far": None, "p": None}
    lcm = 1
    for d in prompts.values():
        lcm = math.lcm(lcm, len(d["a"]), len(d["b"]))
    # A prompt of one label adds nothing under any deal: its share is the same
    # on both sides. Only the others are dealt.
    moving = []
    for d in prompts.values():
        pool = d["a"] + d["b"]
        ones = sum(pool)
        if 0 < ones < len(pool):
            moving.append((pool, len(d["b"]), lcm // len(d["b"]), lcm // len(d["a"]), ones))
    observed = sum(sum(d["b"]) * (lcm // len(d["b"])) - sum(d["a"]) * (lcm // len(d["a"]))
                   for d in prompts.values())
    rng = random.Random(f"PLAN_DEFAULT/day/{PERM_SEED}/{name}")
    as_far = 0
    for _ in range(n_perm):
        total = 0
        for pool, nb, wb, wa, ones in moving:
            k = sum(rng.sample(pool, nb))
            total += k * wb - (ones - k) * wa
        as_far += abs(total) >= abs(observed)
    return {"deals": n_perm, "as_far": as_far, "p": F(1 + as_far, n_perm + 1)}


def test(draws: list[dict], name: str, text: str, a: Callable[[dict], bool],
         b: Callable[[dict], bool], label: str = "kind", n_perm: int = N_PERM,
         keep: Callable[[dict], bool] = kept) -> dict[str, Any]:
    prompts = sides(draws, text, a, b, LABELS[label], keep)
    pooled = {s: [sum(sum(d[s]) for d in prompts.values()),
                  sum(len(d[s]) for d in prompts.values())] for s in ("a", "b")}
    return {"test": name, "text": text, "label": label, "prompts": len(prompts),
            "a": pooled["a"], "b": pooled["b"], "move": move(prompts),
            **null(prompts, n_perm, name)}


# The sides, by what a draw carries.
def window(w: str) -> Callable[[dict], bool]:
    return lambda x: x["window"] == w


def of(plan_key: str, source: str | None = None, sessions: tuple[str, ...] | None = None
       ) -> Callable[[dict], bool]:
    return lambda x: (x["plan"] == plan_key and (source is None or x["source"] == source)
                      and (sessions is None or x.get("session") in sessions))


def both(f: Callable[[dict], bool], g: Callable[[dict], bool]) -> Callable[[dict], bool]:
    return lambda x: f(x) and g(x)


def at_t_d(flag: bool) -> Callable[[dict], bool]:
    return lambda x: x["at_T_D"] is flag


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def clause_tests(draws: list[dict], n_perm: int = N_PERM) -> dict[str, dict[str, Any]]:
    return {
        "Y1": test(draws, "Y1", I, window(LATE), window(DECEMBER), n_perm=n_perm),
        "Y2": test(draws, "Y2", E, window(LATE), window(DECEMBER), n_perm=n_perm),
        "Y3": test(draws, "Y3", I, of("cause", ASK), of("impasse", LOOP), n_perm=n_perm),
        "Y4": test(draws, "Y4", I, of("default", ASK, ("pass1",)),
                   of("default", ASK, ("pass2",)), n_perm=n_perm),
        "Y5": test(draws, "Y5", V, window(LATE), window(TURN), n_perm=n_perm),
        "Y6": test(draws, "Y6", I, window(LATE), window(DECEMBER), "queue", n_perm=n_perm),
    }


WHAT = {
    "Y1": "under i, from late to December, the move of the kind is below zero, and its p is "
          "at most 1/20",
    "Y2": "under e, from late to December, the p of the move of the kind is above 1/20",
    "Y3": "under i, from PLAN_CAUSE.md's asks to PLAN_IMPASSE.md's loops, the p of the move "
          "of the kind is above 1/20",
    "Y4": "under i, from PLAN_DEFAULT.md's first pass to its second, the p of the move of the "
          "kind is above 1/20",
    "Y5": "under v, from late to the turn, the p of the move of the kind is above 1/20",
    "Y6": "under i, from late to December, the p of the move of whether a draw names the "
          "governing rule's queue is above 1/20",
}


def expectation(tests: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    out = []
    for cid in ("Y1", "Y2", "Y3", "Y4", "Y5", "Y6"):
        t = tests[cid]
        p, m = t["p"], t["move"]
        if p is None or m is None:
            ok = False
        elif cid == "Y1":
            ok = m < 0 and p <= P_LINE
        else:
            ok = p > P_LINE
        out.append({"clause": cid, "what": WHAT[cid], "reading": t, "holds": ok})
    return out


# ---------------------------------------------------------------------------
# What is reported beside the clauses
# ---------------------------------------------------------------------------

def beside_tests(draws: list[dict], groups: dict[str, str], n_perm: int = N_PERM
                 ) -> dict[str, dict[str, Any]]:
    """The moves no clause reads: the other windows, the sessions inside each
    plan, where `i`'s move lies, and its share of every valid draw."""
    late, dec, early, turn = window(LATE), window(DECEMBER), window(EARLY), window(TURN)
    passes = plan.PASSES
    cases = {
        "e_early_to_late": (E, early, late, "kind"),
        "e_early_to_december": (E, early, dec, "kind"),
        "v_early_to_late": (V, early, late, "kind"),
        "v_early_to_turn": (V, early, turn, "kind"),
        "i_late_to_december_asks_alone": (I, of("cause", ASK), of("default", ASK), "kind"),
        "i_late_to_december_passes": (I, of("cause", ASK, passes), of("default", ASK, passes),
                                      "kind"),
        "i_late_to_december_at_T_D": (I, both(late, at_t_d(True)), both(dec, at_t_d(True)),
                                      "kind"),
        "i_late_to_december_at_T_O": (I, both(late, at_t_d(False)), both(dec, at_t_d(False)),
                                      "kind"),
        "i_late_to_december_whole_of_valid": (I, late, dec, "whole_of_valid"),
        "e_late_to_december_whole_of_valid": (E, late, dec, "whole_of_valid"),
        "e_late_to_december_queue": (E, late, dec, "queue"),
        "v_late_to_turn_queue": (V, late, turn, "queue"),
        "i_cause_pass1_to_pass2": (I, of("cause", ASK, ("pass1",)), of("cause", ASK, ("pass2",)),
                                   "kind"),
        "e_cause_pass1_to_pass2": (E, of("cause", ASK, ("pass1",)), of("cause", ASK, ("pass2",)),
                                   "kind"),
        "e_default_pass1_to_pass2": (E, of("default", ASK, ("pass1",)),
                                     of("default", ASK, ("pass2",)), "kind"),
        "n_default_pass1_to_pass2": (N, of("default", ASK, ("pass1",)),
                                     of("default", ASK, ("pass2",)), "kind"),
        "s_default_pass1_to_pass2": (S, of("default", ASK, ("pass1",)),
                                     of("default", ASK, ("pass2",)), "kind"),
    }
    for arm in (I, E, N, S):
        cases[f"{arm}_default_passes_to_the_defaults_session"] = (
            arm, of("default", ASK, passes), of("default", ASK, ("defaults",)), "kind")
    out = {name: test(draws, name, *spec, n_perm=n_perm) for name, spec in cases.items()}
    for g in sorted(set(groups.values())):
        name = f"i_late_to_december_group_{g}"
        in_g = (lambda g: lambda x: groups.get(str(x["ticket"])) == g)(g)
        out[name] = test(draws, name, I, both(late, in_g), both(dec, in_g), n_perm=n_perm)
    return out


def by_prompt(draws: list[dict], text: str, a, b, label: str = "kind") -> list[dict[str, Any]]:
    """A test's prompts, each with its counts on each side."""
    return [{"ticket": t, "a": [sum(d["a"]), len(d["a"])], "b": [sum(d["b"]), len(d["b"])]}
            for t, d in sides(draws, text, a, b, LABELS[label]).items()]


def classes_by_window(draws: list[dict], text: str, windows: tuple[str, str]
                      ) -> dict[str, dict[str, int]]:
    """Every class of the text's valid draws, by window, at the prompts drawn in
    both."""
    asked = {w: {x["ticket"] for x in draws if x["text"] == text and kept(x)
                 and x["window"] == w} for w in windows}
    shared = asked[windows[0]] & asked[windows[1]]
    return {w: dict(sorted(Counter(x["class"] for x in draws if x["text"] == text and kept(x)
                                   and x["window"] == w and x["ticket"] in shared).items()))
            for w in windows}


def reasoning(draws: list[dict]) -> dict[str, Any]:
    """The median reasoning tokens of the attempt kept, by text and window, and
    by kind."""
    out: dict[str, Any] = {}
    for text in TEXTS:
        for w in WINDOWS:
            xs = [x for x in draws if x["text"] == text and x["window"] == w and kept(x)
                  and x["reasoning_tokens"] is not None]
            if not xs:
                continue
            row = {"draws": len(xs),
                   "median": statistics.median(x["reasoning_tokens"] for x in xs)}
            for k in (WHOLE, NOT_WHOLE, None):
                ys = [x["reasoning_tokens"] for x in xs if x["kind"] == k]
                row[f"median_{k or 'no_kind'}"] = statistics.median(ys) if ys else None
            out.setdefault(text, {})[w] = row
    return out


def structure(draws: list[dict]) -> list[dict[str, Any]]:
    """Every plan, source and text: its draws, those left out, those of the
    right queue with a valid rule, and those whole."""
    by: dict[tuple[str, str, str], list[int]] = {}
    for x in draws:
        c = by.setdefault((x["plan"], x["source"], x["text"]), [0, 0, 0, 0])
        c[0] += 1
        c[1] += not kept(x)
        c[2] += kept(x) and x["kind"] is not None
        c[3] += kept(x) and x["kind"] == WHOLE
    return [{"plan": p, "source": s, "text": t, "draws": c[0], "left_out": c[1],
             "right_queue": c[2], "whole": c[3]} for (p, s, t), c in sorted(by.items())]


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def digests_ok(asks: dict[str, tuple[str, dict]]) -> bool:
    """Every ask's digest is its builder's, and every `PLAN_DEFAULT.md` session
    was produced under its protocol."""
    cases = MI.corpus()
    seen = set()
    for name, (key, rec) in asks.items():
        if key == "default" and dask.under_protocol(rec):
            return False
        for r in rec["rows"]:
            if BUILDERS[key].ask(r["arm"], r["ticket"], cases[r["ticket"]],
                                 r.get("rep", 0)).digest != r["digest"]:
                return False
        seen.add(key)
    return seen == set(BUILDERS)


def messages_ok(draws: list[dict]) -> bool:
    """At every ticket a draw reads, each text's messages are one under every
    builder that sent them."""
    cases = MI.corpus()
    by_text = {t: sorted({x["ticket"] for x in draws if x["text"] == t}) for t in (I, E, V)}
    if not all(by_text.values()):
        return False
    for t in by_text[I]:
        c = cases[t]
        want = im_protocol.messages_for(c, impasse=True)
        if not (DFP.ask(I, t, c).messages() == CPR.ask(I, t, c).messages() == want):
            return False
    for t in by_text[E]:
        c = cases[t]
        if not (DFP.ask(E, t, c).messages() == CPR.ask(E, t, c).messages()
                == HPR.ask(E, t, c).messages()):
            return False
    for t in by_text[V]:
        c = cases[t]
        want = RG.v_messages(t)
        if not (HPR.ask(V, t, c).messages() == CPR.ask(V, t, c).messages()
                == DPR.ask(V, t, c).messages() == want == LP.messages_for(c)
                == im_protocol.messages_for(c, impasse=False)):
            return False
    return True


def reported_texts_ok(rec: dict) -> bool:
    """A `PLAN_REPORTED.md` record keeps the system prompt, v2b's paragraph and
    its arm's fingerprint; v1r named a decision at every reported error and
    nowhere else, and v1c named none."""
    if (rec.get("system_prompt") != LP.SYSTEM_PROMPT or rec.get("base_text") != LP.BLIND_BASE
            or rec.get("fingerprint") != reported_protocol.fingerprint(rec["protocol"])):
        return False
    errors = sorted(e["idx"] for e in rec["escalations"] if e["kind"] == reported_plan.ERROR)
    if rec["protocol"] == "v1c":
        return not rec.get("notice_at")
    return rec["protocol"] == "v1r" and sorted(RG.named_at(rec)) == errors


def loops_ok(loops: dict[str, tuple[str, dict]]) -> bool:
    cases = MI.corpus()
    earlier = {n: kr for n, kr in loops.items() if kr[0] != "reported"}
    return (all(ID.paragraphs_ok(rec) and ID.notice_where_sent(rec)
                for _, rec in earlier.values())
            and ID.loop_messages_ok(earlier, cases)
            and all(reported_texts_ok(rec) for key, rec in loops.values() if key == "reported"))


def the_request() -> dict[str, Any]:
    return {"model": plan.MODEL, "temperature": plan.TEMPERATURE, "settings": plan.settings(),
            "provider": plan.PROVIDER}


def requests_ok(loops, asks, bridge) -> bool:
    want = the_request()
    recs = [rec for _, rec in list(loops.values()) + list(asks.values())]
    return (bool(recs) and all(ID.request_of(rec) == want for rec in recs)
            and ID.request_of(bridge["headers"][ID.DEEPINFRA]) == want)


def served_ok(loops, asks, bridge) -> bool:
    """No answer was served by another provider, and every loop draw is round 0."""
    served = ([c.get("served_by") for _, rec in loops.values() for e in rec["escalations"]
               for c in (e.get("calls") or [])]
              + [r.get("served_by") for _, rec in asks.values() for r in rec["rows"]]
              + [a.get("served_by") for a in bridge["asks"] if a["provider"] == ID.DEEPINFRA])
    rounds = all(((e.get("calls") or [{}])[0].get("round")) == 0
                 for _, rec in loops.values() for e in rec["escalations"])
    return bool(served) and all(s in (plan.PROVIDER_NAME, None) for s in served) and rounds


def ask_classes_ok(asks: dict[str, tuple[str, dict]]) -> bool:
    """Each plan's sessions' classes, recounted, are its Stage C's, arm by arm."""
    stage_c = {"halves": load(halves_plan.score_path())["HV-g"]["classes"],
               "cause": load(cause_plan.score_path())["CA-g"]["classes"],
               "decided": load(decided_plan.score_path())["DE-h"]["classes"],
               "default": load(plan.score_path())["DF-g"]["classes"]}
    counted = {"halves": halves_plan.PASSES, "cause": cause_plan.PASSES,
               "decided": decided_plan.PASSES, "default": dscore.WITH_DEFAULTS}
    recount: dict[str, dict[str, Counter]] = {k: {} for k in stage_c}
    for name, (key, rec) in asks.items():
        if name.split("/", 1)[1] not in counted[key]:
            continue
        for r in rec["rows"]:
            if plan.valid(r.get("failure"), r.get("payload"), r.get("served_by")):
                recount[key].setdefault(r["arm"], Counter())[
                    class_of(r["ticket"], r.get("payload"))] += 1
    return all({a: dict(c) for a, c in recount[k].items()} == stage_c[k] for k in stage_c)


def loop_classes_ok(loops: dict[str, tuple[str, dict]], draws: list[dict]) -> bool:
    """The loops' first calls are their Stage C's classes: `impasse/draws.py`'s
    check for the earlier plans, and the same for `PLAN_REPORTED.md`'s."""
    earlier = {n: kr for n, kr in loops.items() if kr[0] != "reported"}
    if not ID.classes_of_loops_ok(earlier, [x for x in draws if x["class"] is not None]):
        return False
    stored_c = load(reported_plan.score_path())["RP-g"]["runs"]
    mine = {(x["record"], x["ticket"]): x["class"] for x in draws
            if x["source"] == LOOP and x["class"] is not None}
    for name, (key, rec) in loops.items():
        if key != "reported":
            continue
        drafts = {d["idx"]: d["class"] for d in WR.first_drafts(rec)}
        if any(mine.get((name, t), c) != c for t, c in drafts.items()):
            return False
        tag = name.split("/", 1)[1]
        if tag == "smoke":
            continue
        if {d["idx"]: d["class"] for d in stored_c[tag]["first_drafts"]} != drafts:
            return False
    return True


def inside(date: str | None, w: str) -> bool:
    lo, hi = WINDOWS[w]
    return date is not None and lo <= date[:10] <= hi


def windows_ok(loops, asks, bridge) -> bool:
    return (all(inside(rec.get("started_at"), PLAN_WINDOW[key]) for key, rec in loops.values())
            and all(inside(r.get("asked_at"), PLAN_WINDOW[key])
                    for key, rec in asks.values() for r in rec["rows"])
            and inside(bridge.get("started_at"), EARLY))


def seeded_ok(draws: list[dict], groups: dict[str, str]) -> bool:
    """Every test, at `N_CHECK` deals, gives the same count twice."""
    def counts() -> dict[str, Any]:
        tests = {**clause_tests(draws, N_CHECK), **beside_tests(draws, groups, N_CHECK)}
        return {k: t["as_far"] for k, t in tests.items()}
    first, second = counts(), counts()
    return first == second and all(v is not None for v in first.values())


def stage_c_moves_ok(draws: list[dict]) -> bool:
    """On their own selections, every valid answer kept, the move under `i` is
    `DF-a`'s and under `v` `DE-a`'s, over as many tickets."""
    valid = lambda x: x["left_out"] != INVALID                      # noqa: E731
    df_a = load(plan.score_path())["verdicts"]["DF-a"]
    de_a = load(decided_plan.score_path())["verdicts"]["DE-a"]
    mine_i = sides(draws, I, of("cause", ASK, cause_plan.PASSES),
                   of("default", ASK, plan.PASSES), KIND, valid)
    mine_v = sides(draws, V, of("cause", ASK, cause_plan.PASSES),
                   of("decided", ASK, decided_plan.PASSES), KIND, valid)
    return (move(mine_i) == F(df_a["value"]["fraction"]) and len(mine_i) == df_a["tickets"]
            and move(mine_v) == F(de_a["value"]["fraction"]) and len(mine_v) == de_a["tickets"])


def facts_of(loops, asks, bridge, draws, groups) -> dict[str, bool]:
    return {
        "digests": digests_ok(asks),
        "messages": messages_ok(draws),
        "loops": loops_ok(loops),
        "bridge_bytes": ID.bytes_of_the_bridge(bridge, MI.corpus()),
        "request": requests_ok(loops, asks, bridge),
        "served": served_ok(loops, asks, bridge),
        "ask_classes": ask_classes_ok(asks),
        "loop_classes": loop_classes_ok(loops, draws),
        "bridge_classes": ID.classes_of_the_bridge_ok(
            [x for x in draws if x["source"] == BRIDGE and kept(x)]),
        "windows": windows_ok(loops, asks, bridge),
        "seeded": seeded_ok(draws, groups),
        "stage_c_moves": stage_c_moves_ok(draws),
    }


def gates(facts: dict[str, bool]) -> list[dict[str, Any]]:
    return [
        {"gate": 1, "what": "every draw's messages are its text's for its ticket, byte for byte",
         "passes": (facts["digests"] and facts["messages"] and facts["loops"]
                    and facts["bridge_bytes"])},
        {"gate": 2, "what": "every record kept PLAN_DEFAULT.md's request",
         "passes": facts["request"]},
        {"gate": 3, "what": "no answer was served by another provider, and every loop draw is "
                            "a first call", "passes": facts["served"]},
        {"gate": 4, "what": "the classes are the records'",
         "passes": facts["ask_classes"] and facts["loop_classes"] and facts["bridge_classes"]},
        {"gate": 5, "what": "every record was asked inside its window",
         "passes": facts["windows"]},
        {"gate": 6, "what": "every test, at N_CHECK deals, gives the same count twice",
         "passes": facts["seeded"]},
        {"gate": 7, "what": "on their own selections, the move under i is DF-a's and under v "
                            "DE-a's", "passes": facts["stage_c_moves"]},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def ticket_groups() -> dict[str, str]:
    """Each ticket's group, as `PLAN_DEFAULT.md`'s Stage A recorded it."""
    return {t: v["group"] for t, v in load(plan.sample_path())["tickets"].items()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Draw or day: why the impasse notice moved "
                                             "between periods (POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 7, print pass or fail alone, and write nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"default/day.py writes {record_path()}")
    loops, asks, bridge = loop_records(), ask_records(), bridge_record()
    draws = every_draw(loops, asks, bridge)
    groups = ticket_groups()
    checked = gates(facts_of(loops, asks, bridge, draws, groups))
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    tests = clause_tests(draws)
    clauses = expectation(tests)
    late, dec = window(LATE), window(DECEMBER)
    record_path().write_text(json.dumps(st._rounded({"_env": environment(), **jsonable({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {"loops": {n: k for n, (k, _) in loops.items()},
                   "asks": {n: k for n, (k, _) in asks.items()},
                   "bridge": str(pl_plan.bridge_path()),
                   "classes": {"halves": str(halves_plan.score_path()),
                               "cause": str(cause_plan.score_path()),
                               "decided": str(decided_plan.score_path()),
                               "default": str(plan.score_path()),
                               "impasse": str(impasse_plan.score_path()),
                               "whole": str(whole_plan.score_path()),
                               "reported": str(reported_plan.score_path()),
                               "placement": str(Path(pl_plan.OUT) / "cost.json"),
                               "bridge": str(pl_plan.score_path())},
                   "groups": str(plan.sample_path())},
        "surface": "the corpus's escalated and asked tickets; each draft's region over the space",
        "request": the_request(),
        "windows": WINDOWS,
        "constants": {"N_PERM": N_PERM, "N_CHECK": N_CHECK, "PERM_SEED": PERM_SEED,
                      "P_LINE": str(P_LINE)},
        "gates": checked,
        "left_out": dict(Counter(x["left_out"] for x in draws if not kept(x))),
        "draws_by_text": {t: {w: sum(1 for x in draws if x["text"] == t and x["window"] == w
                                     and kept(x)) for w in WINDOWS} for t in TEXTS},
        "expectation": clauses,
        "beside": beside_tests(draws, groups),
        "by_prompt": {"Y1": by_prompt(draws, I, late, dec),
                      "Y2": by_prompt(draws, E, late, dec),
                      "Y6": by_prompt(draws, I, late, dec, "queue")},
        "classes_by_window": {I: classes_by_window(draws, I, (LATE, DECEMBER)),
                              E: classes_by_window(draws, E, (LATE, DECEMBER)),
                              V: classes_by_window(draws, V, (LATE, TURN))},
        "reasoning": reasoning(draws),
        "structure": structure(draws),
        "draws": [{k: x[k] for k in ("plan", "record", "source", "window", "text", "ticket",
                                     "left_out", "class", "kind", "names_its_queue",
                                     "reasoning_tokens")} for x in draws],
    })}), indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
