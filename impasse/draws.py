"""
HOW WIDE ONE PROMPT'S DRAW IS, OVER EVERY RECORD THAT SENT IT.
`impasse/notice.py` found one prompt's draw wide. Of the prompts the loop sent
with two right-queue draws or more, the asks included, 49 of 94 drew one kind
every time under `v`, and 13 of 24 under `i`. Case 44, `H01`'s first ticket, was
drawn five times under `v`, and twice whole (`FINDINGS_IMPASSE.md`, *Four things
Stage C left free*, D). That record's *What it does not settle*, item 2, and
`IDEAS.md`, *What `PLAN_IMPASSE.md` opens*, ask how wide one prompt's draw is over
every record that sent it. `PLAN_HALVES.md`'s arm `v`, and `PLAN_PLACEMENT.md`'s
and `PLAN_WHOLE.md`'s v1c runs, sent `v`'s bytes too, pinned to the same
provider. Asked for by Sergi on 2026-11-29, after the four readings. Free on the
records. POST-RUN.

--------------------------------------------------------------------------
THE DRAWS
--------------------------------------------------------------------------
A draw is one answer to one prompt: level 3's system prompt and one user
message, a paragraph and the ticket. Every draw read here was asked under the
request `PLAN_IMPASSE.md`'s runs used: the model, temperature 0, reasoning at
high effort, 16,000 tokens, and DeepInfra's fp8 endpoint with no fallback. Five
plans' records hold such draws, dated in UTC as the records keep them:

  PLAN_PLACEMENT.md  its smoke run, the bridge's DeepInfra half, and its six
                     runs, v1b and v1c: 2026-11-07 and 08;
  PLAN_WHOLE.md      its smoke run and its six runs, v1c and v1d: 2026-11-09
                     and 10;
  PLAN_HALVES.md     its four sessions, arms e, v, h and o: 2026-11-10 and 11;
  PLAN_CAUSE.md      its four sessions, arms e, v, i and r: 2026-11-25 and 26;
  PLAN_IMPASSE.md    its smoke run and its six runs, v1c and v1n: 2026-11-28.

A loop's draw is an escalation's first call. Its placement call carries the
draft, so it is not one.

**A prompt** is a text and a ticket. The texts:
- `v`, v2b's paragraph: every first call of v1b and v1c, v1n's away from its
  impasses, the bridge's, and arm `v` of both plans' sessions;
- `i`, v2b's paragraph and the impasse notice: v1n's first call where the
  notice was sent, at its impasses, and `PLAN_CAUSE.md`'s arm `i`;
- `d`, `PLAN_WHOLE.md`'s T1: every first call of v1d;
- `e`, the empty base, asked by both plans' sessions; `h` and `o`,
  `PLAN_HALVES.md`'s; and `r`, `PLAN_CAUSE.md`'s.

**Left out:**
- an answer that failed, that is not an object, or that another provider
  served: §0's validity in `PLAN_HALVES.md` and `PLAN_CAUSE.md`, held here to
  every draw;
- an answer kept after a retry for a failed parse. v1's retry message was sent
  after the model's first answer, so the answer kept is not a draw of the
  prompt's bytes. A retry after a failed call resends the same messages, and
  its answer is kept;
- Baidu's records: `PLAN_REASONED_LOOP.md`'s and `PLAN_CHANNEL.md`'s runs and the
  bridge's other half sent `v`'s bytes under another provider;
- level 1's records, `PLAN_CORRECTIONS.md`'s and `PLAN_RANKED.md`'s, which send
  another system prompt.

--------------------------------------------------------------------------
WHAT IT READS OF EACH DRAW
--------------------------------------------------------------------------
- **its class**, as Stage C classes a first-call draft (`placement/cost.py`'s
  `draft_class`, called through `whole/paragraph.py`'s `classed`): whole, which
  holds its part; cut by one listed rule or by two; other; of another queue; or
  naming no valid rule;
- **its kind**: whole or not whole, for a draft of the right queue. A draft of
  another queue, or naming no valid rule, has no kind, and is left out of every
  share of kinds, as Stage C leaves it out;
- **its queue**, the action it names, where that is one of the eight;
- **its rule**, for a draft with a kind: the queue and the points it covers
  over the space.

--------------------------------------------------------------------------
HOW WIDE
--------------------------------------------------------------------------
For a text, over its prompts with two right-queue draws or more, each prompt
weighed alike, so that a prompt drawn often does not outweigh the rest:
- **p**, the mean of the prompts' shares whole;
- **agreement**, the mean over prompts of the share of a prompt's pairs of
  draws that drew the same kind;
- **chance**, p² + (1 − p)²: the agreement if every draw of every prompt were a
  coin that comes up whole at p;
- **κ** = (agreement − chance) / (1 − chance), the share of one draw's spread
  that lies between prompts. At 0 a ticket says nothing of the kind its next
  draw takes, and at 1 a prompt draws one kind every time;
- **one kind**, the prompts that drew one kind every time, beside how many
  would if every draw were that coin.

The same agreement is read for **the queue**, over the prompts with two draws or
more naming a queue, and for **the rule**, over the pairs of draws with a kind.

--------------------------------------------------------------------------
THE TWO WINDOWS
--------------------------------------------------------------------------
The records fall in two windows: 2026-11-07 to 11, `PLAN_PLACEMENT.md`'s,
`PLAN_WHOLE.md`'s and `PLAN_HALVES.md`'s, and 2026-11-25 to 28, `PLAN_CAUSE.md`'s
and `PLAN_IMPASSE.md`'s. In each window `PLAN_HALVES.md` or `PLAN_CAUSE.md` asked
`v` and `e` at the same 136 tickets twice, and at the rarest queue's seven six
times. So the
drift between the windows is read on those asks, prompt by prompt (E1), before
anything pools the windows; and the width is read in each window apart (E3).

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. **The bytes.** Every ask's digest is its builder's for its ticket. At
     every ticket asked, `v`'s messages in both plans, and `i`'s in
     `PLAN_CAUSE.md`, are the ones `impasse/protocol.py` sends, and `e`'s are the
     same in both plans. Every loop record keeps the system prompt and the
     paragraphs its text sends, and its protocol's fingerprint; v1n sent the
     notice at its impasses and nowhere else, and no other record sent it. At
     every ticket a loop draw reads, v1c's first call is v1b's, and v1d's is
     v1c's with T1 in v2b's place. Every draw of the bridge's DeepInfra half
     carries the digest of `v`'s messages for its ticket.
  2. **The request.** Every record kept `PLAN_IMPASSE.md`'s model,
     temperature, settings and provider, and the bridge's DeepInfra half too.
  3. **The provider and the call.** No answer in these records was served by
     another provider, and every loop draw is its escalation's first call.
  4. **The classes are the records'.** The first calls' classes are
     `PLAN_IMPASSE.md`'s and `PLAN_WHOLE.md`'s Stage C's, run by run, and
     `PLAN_PLACEMENT.md`'s as `placement/cost.py` recorded them. The passes'
     classes are `PLAN_HALVES.md`'s and `PLAN_CAUSE.md`'s Stage C's, arm by arm.
     The bridge's DeepInfra half answered, and named the right queue, as
     `PLAN_PLACEMENT.md`'s Stage C counts. The smoke runs, and the smoke and
     rarest-queue sessions, have no class on record, and are classed here alone.
  5. **The windows.** Every record was asked inside its window.

It refuses to write if any gate fails, and while the plan is unsigned, like
every writer of the package. `--dry-run` runs the gates, prints pass or fail
alone, and writes nothing.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
*The early window's loops* are `PLAN_PLACEMENT.md`'s smoke run and six runs and
`PLAN_WHOLE.md`'s three v1c runs. A share over nothing has no value, and a
clause that reads one fails.

  E1. **The draw did not move between the windows.** At the prompts both plans
      asked with a right-queue ask in each window, the mean over prompts of the
      late window's share whole less the early window's is at most 1/10 from
      zero, under `v` and under `e`.
  E2. **The early window's loops draw what the prompt drew alone.** Their share
      whole under `v`, over their right-queue first calls at the prompts
      `PLAN_HALVES.md` asked, and those asks' share at the loops' tickets,
      differ by at most 3/20. That is D4's line and D4's weighing, in the other
      window.
  E3. **The ticket decides part of the kind, and the draw the rest.** In each
      window, under `v`, κ lies between 1/5 and 1/2.
  E4. **`H01`'s first ticket is a coin.** Case 44's prompt under `v` has at
      least ten right-queue draws over both windows, and its share whole lies
      between 1/5 and 3/5.
  E5. **The draw is wider in the region than in the queue.** Under `v`, over
      both windows, the agreement on the queue is above the agreement on the
      kind.

**The drafter's account.**
- **E1 and E2 are the controls.** Stage C of `PLAN_HALVES.md` and of
  `PLAN_CAUSE.md` read `v`'s share whole at 0.3600 and 0.3295, and `e`'s at
  0.7731 and 0.7491, at the same tickets two weeks apart. So the drafter expects
  the windows to agree prompt by prompt as well (E1). D4 found the late
  window's loops drawing what the late asks drew, and E2 asks the same of the
  early window.
- **E3 is the bet.** The prompts D read had two to twelve draws each, most of
  them three to five, by the records' structure. A beta-binomial draw at a
  share whole near a third, over prompts of those sizes, gives one kind every
  time on about a quarter of them when κ is 0, on half when κ is 0.35, and on
  seven in ten when κ is 0.6. D found 49 of 94, so the drafter expects κ near
  0.37 in each window.
- **E4.** Case 44 drew two whole of five in the late window. The drafter
  expects the early window not to make it one kind, so that a next plan's §0
  reads a coin at `H01`'s first ticket.
- **E5 is trusted most.** Asked for a rule with reasoning on, the model chose
  the queue nearly as often as asked for the queue alone
  (`FINDINGS_REASONED_RULE.md`), and under `v` it drafts the region whole about
  a third of the time.

**What the drafter had seen**:
- `results_impasse/FINDINGS_IMPASSE.md` from *Four things Stage C left free* to
  its end, `impasse/notice.py` whole, and the notes `STATUS.md` and `IDEAS.md`
  carry on `PLAN_WHOLE.md`, `PLAN_HALVES.md`, `PLAN_CAUSE.md` and
  `PLAN_IMPASSE.md`, with the pooled shares the account above cites;
- the builders and classifiers this module calls, and the gates of
  `whole/paragraph.py`, `halves/score.py` and `placement/score.py`;
- before writing the clauses, with no class, kind, queue, note or reasoning
  printed: which records hold draws under the request; every record's model,
  settings, provider, fingerprint and system prompt's digest; how many draws
  each prompt has under each text, and in each window; that case 44's prompt
  has 16 draws under `v` and 3 under `i`, and in which records; that two draws
  followed a retry for a failed parse, and that DeepInfra served every first
  call of the loops and every half of the bridge it was asked; and the keys
  under which each plan's records keep their classes, not their counts.

**What the drafter had not seen**: any class, kind, queue, note or reasoning of
`PLAN_PLACEMENT.md`'s, `PLAN_WHOLE.md`'s or `PLAN_HALVES.md`'s draws, or of
`PLAN_CAUSE.md`'s and `PLAN_IMPASSE.md`'s beyond what `FINDINGS_IMPASSE.md` and
`STATUS.md` quote; the counts under `HV-g`'s and `CA-g`'s classes and agreement
between the passes, and under `PL-g`'s bridge; and `results_impasse/draws.json`,
which did not exist.

The dry run ran before the expectation was committed, and printed pass or fail
alone.

--------------------------------------------------------------------------
ADDED AFTER THE FIRST RUN: THE COUNTS BEHIND THE TABLES
--------------------------------------------------------------------------
The first run's record carries its shares as fractions, which a reader would
recount by hand to write a table. So this part writes the counts down:
- **every plan, source and text**: its draws, those of the right queue, and
  those whole;
- **every text's prompts with two right-queue draws or more**, over both
  windows and in each: how many were never whole, how many always, how many
  drew both kinds;
- **the prompts of `v` with four right-queue draws or more in each window**:
  the late window's share whole less the early window's, prompt by prompt, how
  many moved by 2/5 or more either way, and the mean move;
- **E1's and E2's shares as counts**.

It was written after the five clauses above had been read. It carries no
expectation and moves no clause.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN.** Asked for by Sergi on 2026-11-29, after the four readings of
`FINDINGS_IMPASSE.md`. The expectation above was written and committed before
the reading ran. Not a signed row, not on `STATUS.md`'s scoreboard, not a
calibration event. Zero API calls.

Usage:  python3 -m impasse.draws --dry-run   # gates 1 to 5; writes nothing
        PYTHONHASHSEED=0 python3 -m impasse.draws
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any, Callable

from harness.provenance import describe, environment

from authorship import run as erun
from cause import plan as cause_plan
from cause import prompts as CPR
from halves import plan as halves_plan
from halves import prompts as HPR
from placement import oncall as PO
from placement import plan as pl_plan
from reasoned_loop import governed as gv
from reasoned_loop import protocol as LP
from reuse import structure as st
from whole import paragraph as WP
from whole import plan as whole_plan
from whole import protocol as wprotocol
from whole import references as WR

from . import notice as NO
from . import plan, protocol
from . import references as R

F = Fraction
WHOLE, NOT_WHOLE = NO.WHOLE, NO.NOT_WHOLE
V, I, D, E = "v", "i", "d", "e"
TEXTS = (V, I, D, E, "h", "o", "r")
LOOP, ASK, BRIDGE = "loop", "ask", "bridge"
EARLY, LATE = "early", "late"
WINDOWS = {EARLY: ("2026-11-07", "2026-11-11"), LATE: ("2026-11-25", "2026-11-28")}
PLAN_WINDOW = {"placement": EARLY, "whole": EARLY, "halves": EARLY,
               "cause": LATE, "impasse": LATE}
EARLY_LOOPS = ("placement", "whole")
PARSE = "parse"
INVALID, PARSE_RETRY = "invalid", "parse_retry"
DEEPINFRA = "deepinfra"
CASE_44 = R.CASE_44
REQUEST_KEYS = ("model", "temperature", "settings", "provider")

# The expectation's lines.
E1_GAP = F(1, 10)
E2_GAP = F(3, 20)
E3_LOW, E3_HIGH = F(1, 5), F(1, 2)
E4_MIN_DRAWS = 10
E4_LOW, E4_HIGH = F(1, 5), F(3, 5)

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-11-29, after the four readings of "
    "FINDINGS_IMPASSE.md. The expectation in the module's docstring was written and "
    "committed before the reading ran. Not a signed row; no verdict moves.")
ADDED = (
    "Added after the first run, after its five clauses were read: the counts behind the "
    "tables, by plan, source and text, by prompt, and by window. No expectation; no clause "
    "moves.")
# ADDED AFTER THE FIRST RUN: how far a prompt's share moves between the windows to be
# counted, and how many right-queue draws it has in each window to be read so.
MOVED = F(2, 5)
AT_LEAST_EACH = 4


def record_path() -> Path:
    return plan.OUT / "draws.json"


def load(path: Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


share = NO.share
frac = NO.frac
jsonable = NO.jsonable


# ---------------------------------------------------------------------------
# The records
# ---------------------------------------------------------------------------

def loop_records() -> dict[str, tuple[str, dict]]:
    """Every loop record under the request, by name: its plan and its record."""
    out: dict[str, tuple[str, dict]] = {}
    for key, mod in (("placement", pl_plan), ("whole", whole_plan), ("impasse", plan)):
        out[f"{key}/smoke"] = (key, load(mod.smoke_path()))
        for arm, rep in mod.schedule():
            out[f"{key}/{mod.tag(arm, rep)}"] = (key, load(mod.run_path(arm, rep)))
    return out


def ask_records() -> dict[str, tuple[str, dict]]:
    """Every session of `PLAN_HALVES.md` and `PLAN_CAUSE.md`, by name."""
    out: dict[str, tuple[str, dict]] = {}
    for key, mod in (("halves", halves_plan), ("cause", cause_plan)):
        for s in mod.SESSIONS:
            out[f"{key}/{s}"] = (key, load(mod.ask_path(s)))
    return out


def bridge_record() -> dict[str, Any]:
    return load(pl_plan.bridge_path())


# ---------------------------------------------------------------------------
# Each draw
# ---------------------------------------------------------------------------

def left_out(failure: Any, payload: Any, served_by: Any, retries: Any) -> str | None:
    """Why an answer is not a draw of its prompt's bytes, or None."""
    if not cause_plan.valid(failure, payload, served_by):
        return INVALID
    if PARSE in (retries or []):
        return PARSE_RETRY
    return None


def rule_of(action: Any, ext: int | None) -> str | None:
    if ext is None:
        return None
    return f"{action}|{hashlib.sha256(format(ext, 'x').encode()).hexdigest()[:16]}"


def draw(plan_key: str, name: str, source: str, text: str, ticket: int, payload: dict,
         world: tuple, **where) -> dict[str, Any]:
    space, cases, regions, truth, queues = world
    cls = WP.classed(ticket, payload)
    k = NO.kind(cls)
    action = payload.get("action")
    gov = PO.matched(gv.point_of(cases[ticket], space), regions)[0]
    return {"plan": plan_key, "record": name, "source": source,
            "window": PLAN_WINDOW[plan_key], "text": text, "ticket": ticket,
            "governing": gov, "default": gov in plan.DEFAULTS, "class": cls, "kind": k,
            "queue": action if action in set(queues.values()) else None,
            "rule": rule_of(action, PO.draft_ext(payload, space)) if k is not None else None,
            **where}


def loop_text(record: dict, esc: dict) -> str:
    if record["protocol"] == "v1d":
        return D
    return I if esc["idx"] in set(record.get("notice_at") or []) else V


def loop_draws(loops: dict[str, tuple[str, dict]], world: tuple
               ) -> tuple[list[dict], Counter]:
    out, dropped = [], Counter()
    for name, (key, rec) in loops.items():
        for esc in sorted(rec["escalations"], key=lambda x: x["idx"]):
            c0 = (esc.get("calls") or [{}])[0]
            why = left_out(c0.get("failure"), c0.get("payload"), c0.get("served_by"),
                           c0.get("retries"))
            if why:
                dropped[why] += 1
                continue
            out.append(draw(key, name, LOOP, loop_text(rec, esc), esc["idx"], c0["payload"],
                            world, arm=rec["arm"], cause=esc["kind"]))
    return out, dropped


def ask_draws(asks: dict[str, tuple[str, dict]], world: tuple) -> tuple[list[dict], Counter]:
    out, dropped = [], Counter()
    for name, (key, rec) in asks.items():
        for r in rec["rows"]:
            why = left_out(r.get("failure"), r.get("payload"), r.get("served_by"),
                           r.get("retries"))
            if why:
                dropped[why] += 1
                continue
            out.append(draw(key, name, ASK, r["arm"], r["ticket"], r["payload"], world,
                            session=r["session"], rep=r.get("rep", 0), id=r["id"]))
    return out, dropped


def bridge_draws(bridge: dict, world: tuple) -> tuple[list[dict], Counter]:
    out, dropped = [], Counter()
    for a in bridge["asks"]:
        if a["provider"] != DEEPINFRA:
            continue
        why = left_out(a.get("failure"), a.get("payload"), a.get("served_by"),
                       a.get("retries"))
        if why:
            dropped[why] += 1
            continue
        out.append(draw("placement", "placement/bridge", BRIDGE, V, a["idx"], a["payload"],
                        world))
    return out, dropped


# ---------------------------------------------------------------------------
# How wide
# ---------------------------------------------------------------------------

def by_prompt(draws: list[dict], text: str, window: str | None = None,
              test: Callable[[dict], bool] | None = None) -> dict[int, list[dict]]:
    out: dict[int, list[dict]] = {}
    for x in draws:
        if (x["text"] == text and (window is None or x["window"] == window)
                and (test is None or test(x))):
            out.setdefault(x["ticket"], []).append(x)
    return out


def pairs_alike(labels: list) -> Fraction:
    """The share of a list's pairs that carry the same label."""
    n = len(labels)
    return F(sum(c * (c - 1) // 2 for c in Counter(labels).values()), n * (n - 1) // 2)


def width(groups: dict[int, list[dict]]) -> dict[str, Any]:
    """p, agreement, chance and κ of the kind, over the prompts with two
    right-queue draws or more, each weighed alike; and the prompts of one kind."""
    rows = {t: [x["kind"] for x in xs if x["kind"] is not None] for t, xs in groups.items()}
    rows = {t: ks for t, ks in rows.items() if len(ks) >= 2}
    if not rows:
        return {"prompts": 0, "draws": 0, "p": None, "agreement": None, "chance": None,
                "kappa": None, "one_kind": 0, "one_kind_if_a_coin": None}
    p = sum((F(ks.count(WHOLE), len(ks)) for ks in rows.values()), F(0)) / len(rows)
    agreement = sum((pairs_alike(ks) for ks in rows.values()), F(0)) / len(rows)
    chance = p * p + (1 - p) * (1 - p)
    return {"prompts": len(rows), "draws": sum(len(ks) for ks in rows.values()), "p": p,
            "agreement": agreement, "chance": chance,
            "kappa": None if chance == 1 else (agreement - chance) / (1 - chance),
            "one_kind": sum(1 for ks in rows.values() if len(set(ks)) == 1),
            "one_kind_if_a_coin": float(sum(p ** len(ks) + (1 - p) ** len(ks)
                                            for ks in rows.values()))}


def agreement_on(groups: dict[int, list[dict]], key: str) -> dict[str, Any]:
    """The mean over prompts, with two draws or more carrying `key`, of the share
    of their pairs that carry the same value of it."""
    rows = {t: [x[key] for x in xs if x[key] is not None] for t, xs in groups.items()}
    rows = {t: v for t, v in rows.items() if len(v) >= 2}
    if not rows:
        return {"prompts": 0, "draws": 0, "agreement": None, "one_value": 0}
    return {"prompts": len(rows), "draws": sum(len(v) for v in rows.values()),
            "agreement": sum((pairs_alike(v) for v in rows.values()), F(0)) / len(rows),
            "one_value": sum(1 for v in rows.values() if len(set(v)) == 1)}


def drift(draws: list[dict], text: str) -> dict[str, Any]:
    """The asks of `text` at the prompts with a right-queue ask in each window:
    the mean over prompts of the late window's share whole less the early's."""
    by: dict[int, dict[str, list[str]]] = {}
    for x in draws:
        if x["source"] == ASK and x["text"] == text and x["kind"] is not None:
            by.setdefault(x["ticket"], {}).setdefault(x["window"], []).append(x["kind"])
    both = {t: d for t, d in by.items() if EARLY in d and LATE in d}
    diffs = [F(d[LATE].count(WHOLE), len(d[LATE])) - F(d[EARLY].count(WHOLE), len(d[EARLY]))
             for d in both.values()]
    pooled = {w: share([k for d in both.values() for k in d[w]], lambda k: k == WHOLE)
              for w in (EARLY, LATE)}
    return {"prompts": len(both),
            "mean_late_less_early": sum(diffs, F(0)) / len(diffs) if diffs else None,
            "late_above": sum(1 for x in diffs if x > 0),
            "late_below": sum(1 for x in diffs if x < 0),
            "level": sum(1 for x in diffs if x == 0), "pooled": pooled}


def early_beside_the_asks(draws: list[dict]) -> dict[str, Any]:
    """E2: the early window's loops under `v`, beside `PLAN_HALVES.md`'s `v` asks,
    weighed as D4 weighs them."""
    loops = [x for x in draws if x["source"] == LOOP and x["plan"] in EARLY_LOOPS
             and x["text"] == V]
    asks = [x for x in draws if x["source"] == ASK and x["plan"] == "halves" and x["text"] == V]
    return NO.beside_the_asks(loops, asks)


def case_44(draws: list[dict]) -> dict[str, Any]:
    xs = by_prompt(draws, V).get(CASE_44, [])
    right = [x for x in xs if x["kind"] is not None]
    return {"draws": len(xs), "right_queue": len(right),
            "whole": sum(1 for x in right if x["kind"] == WHOLE),
            "share": share(right, lambda x: x["kind"] == WHOLE),
            "by_window": {w: [sum(1 for x in right if x["window"] == w and x["kind"] == WHOLE),
                              sum(1 for x in right if x["window"] == w)]
                          for w in (EARLY, LATE)},
            "each": [{"record": x["record"], "source": x["source"], "window": x["window"],
                      "class": x["class"], "queue": x["queue"],
                      **({"cause": x["cause"]} if "cause" in x else {})} for x in xs]}


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

def between(x: Fraction | None, lo: Fraction, hi: Fraction) -> bool:
    return x is not None and lo <= x <= hi


def expectation(draws: list[dict]) -> list[dict[str, Any]]:
    d_v, d_e = drift(draws, V), drift(draws, E)
    e2 = early_beside_the_asks(draws)
    w = {win: width(by_prompt(draws, V, win)) for win in (EARLY, LATE)}
    c44 = case_44(draws)
    kind_v = width(by_prompt(draws, V))
    queue_v = agreement_on(by_prompt(draws, V), "queue")
    return [
        {"clause": "E1", "what": "at the prompts both plans asked with a right-queue ask in "
                                 "each window, the mean of the late window's share whole less "
                                 "the early window's is at most 1/10 from zero, under v and "
                                 "under e",
         "reading": {"v": d_v, "e": d_e},
         "holds": all(d["mean_late_less_early"] is not None
                      and abs(d["mean_late_less_early"]) <= E1_GAP for d in (d_v, d_e))},
        {"clause": "E2", "what": "the early window's loops' share whole under v at the prompts "
                                 "PLAN_HALVES.md asked, and those asks' share at the loops' "
                                 "tickets, differ by at most 3/20",
         "reading": e2,
         "holds": e2["difference"] is not None and abs(e2["difference"]) <= E2_GAP},
        {"clause": "E3", "what": "in each window, under v, kappa lies between 1/5 and 1/2",
         "reading": {win: {"kappa": w[win]["kappa"], "prompts": w[win]["prompts"]}
                     for win in (EARLY, LATE)},
         "holds": all(between(w[win]["kappa"], E3_LOW, E3_HIGH) for win in (EARLY, LATE))},
        {"clause": "E4", "what": "case 44's prompt under v has at least ten right-queue draws "
                                 "over both windows, and its share whole lies between 1/5 and "
                                 "3/5",
         "reading": {"right_queue": c44["right_queue"], "whole": c44["whole"],
                     "share": c44["share"]},
         "holds": c44["right_queue"] >= E4_MIN_DRAWS and between(c44["share"], E4_LOW,
                                                                 E4_HIGH)},
        {"clause": "E5", "what": "under v, over both windows, the agreement on the queue is "
                                 "above the agreement on the kind",
         "reading": {"queue": queue_v["agreement"], "kind": kind_v["agreement"],
                     "prompts": {"queue": queue_v["prompts"], "kind": kind_v["prompts"]}},
         "holds": None not in (queue_v["agreement"], kind_v["agreement"])
                  and queue_v["agreement"] > kind_v["agreement"]},
    ]


# ---------------------------------------------------------------------------
# What is reported beside the clauses
# ---------------------------------------------------------------------------

def widths(draws: list[dict]) -> dict[str, Any]:
    """Every text's width, over both windows and in each; and `v`'s at the
    defaults' prompts and elsewhere, and by source."""
    out: dict[str, Any] = {}
    for t in TEXTS:
        groups = by_prompt(draws, t)
        out[t] = {"both": width(groups),
                  **{win: width(by_prompt(draws, t, win)) for win in (EARLY, LATE)},
                  "queue": agreement_on(groups, "queue"),
                  "rule": agreement_on(groups, "rule")}
    out["v_by_governing"] = {
        "defaults": width(by_prompt(draws, V, test=lambda x: x["default"])),
        "elsewhere": width(by_prompt(draws, V, test=lambda x: not x["default"]))}
    out["v_by_source"] = {
        "loops": width(by_prompt(draws, V, test=lambda x: x["source"] == LOOP)),
        "asks": width(by_prompt(draws, V, test=lambda x: x["source"] == ASK))}
    return out


def most_drawn(draws: list[dict], text: str = V, at_least: int = 10) -> list[dict[str, Any]]:
    """The prompts of `text` with the most right-queue draws."""
    out = []
    for t, xs in by_prompt(draws, text).items():
        right = [x for x in xs if x["kind"] is not None]
        if len(right) < at_least:
            continue
        out.append({"ticket": t, "governing": xs[0]["governing"], "right_queue": len(right),
                    "whole": sum(1 for x in right if x["kind"] == WHOLE),
                    "by_window": {w: [sum(1 for x in right
                                          if x["window"] == w and x["kind"] == WHOLE),
                                      sum(1 for x in right if x["window"] == w)]
                                  for w in (EARLY, LATE)},
                    "rules": len({x["rule"] for x in right})})
    return sorted(out, key=lambda r: (-r["right_queue"], r["ticket"]))


def for_a_section_0(draws: list[dict], loops: dict[str, tuple[str, dict]]) -> dict[str, Any]:
    """What case 44's pooled share does to medians of three, if every run sends
    its prompt under `v` once; and which loop runs sent it a first call."""
    p = case_44(draws)["share"]
    if p is None:
        median = parts = None
    else:
        median = 3 * p * p - 2 * p * p * p
        parts = 2 * median * (1 - median)
    sent = {}
    for name, (_, rec) in loops.items():
        if name.endswith("/smoke"):
            continue
        esc = [e for e in rec["escalations"] if e["idx"] == CASE_44]
        sent[name] = ([{"text": loop_text(rec, e), "cause": e["kind"]} for e in esc]
                      or None)
    return {"p": p, "median_of_three_whole": median, "two_arms_medians_part": parts,
            "runs_that_sent_case_44": sent}


# ---------------------------------------------------------------------------
# ADDED AFTER THE FIRST RUN: the counts behind the tables
# ---------------------------------------------------------------------------

def structure(draws: list[dict]) -> list[dict[str, Any]]:
    """Every plan, source and text: its draws, those of the right queue, and
    those whole."""
    by: dict[tuple[str, str, str], list[int]] = {}
    for x in draws:
        c = by.setdefault((x["plan"], x["source"], x["text"]), [0, 0, 0])
        c[0] += 1
        c[1] += x["kind"] is not None
        c[2] += x["kind"] == WHOLE
    return [{"plan": p, "source": s, "text": t, "draws": c[0], "right_queue": c[1],
             "whole": c[2]} for (p, s, t), c in sorted(by.items())]


def kinds_by_prompt(draws: list[dict]) -> dict[str, Any]:
    """Every text's prompts with two right-queue draws or more, over both
    windows and in each: how many were never whole, how many always, and how
    many drew both kinds."""
    out: dict[str, Any] = {}
    for t in TEXTS:
        out[t] = {}
        for win in (None, EARLY, LATE):
            rows = [[x["kind"] for x in xs if x["kind"] is not None]
                    for xs in by_prompt(draws, t, win).values()]
            rows = [ks for ks in rows if len(ks) >= 2]
            out[t][win or "both"] = {
                "prompts": len(rows),
                "never_whole": sum(1 for ks in rows if WHOLE not in ks),
                "always_whole": sum(1 for ks in rows if set(ks) == {WHOLE}),
                "both_kinds": sum(1 for ks in rows if len(set(ks)) == 2)}
    return out


def windows_by_prompt(draws: list[dict], text: str = V) -> dict[str, Any]:
    """The prompts of `text` with four right-queue draws or more in each window:
    the late window's share whole less the early window's, prompt by prompt."""
    rows = []
    for t, xs in by_prompt(draws, text).items():
        e = [x["kind"] for x in xs if x["window"] == EARLY and x["kind"] is not None]
        la = [x["kind"] for x in xs if x["window"] == LATE and x["kind"] is not None]
        if len(e) >= AT_LEAST_EACH and len(la) >= AT_LEAST_EACH:
            rows.append({"ticket": t, "early": [e.count(WHOLE), len(e)],
                         "late": [la.count(WHOLE), len(la)],
                         "moved": F(la.count(WHOLE), len(la)) - F(e.count(WHOLE), len(e))})
    moved = [r["moved"] for r in rows]
    return {"prompts": len(rows),
            "mean_moved": sum(moved, F(0)) / len(moved) if moved else None,
            "moved_down": sum(1 for m in moved if m <= -MOVED),
            "moved_up": sum(1 for m in moved if m >= MOVED),
            "rows": sorted(rows, key=lambda r: (r["moved"], r["ticket"]))}


def counted(draws: list[dict]) -> dict[str, Any]:
    """E1's and E2's shares as counts: whole and right-queue draws."""
    out: dict[str, Any] = {}
    for text in (V, E):
        by: dict[int, dict[str, list[str]]] = {}
        for x in draws:
            if x["source"] == ASK and x["text"] == text and x["kind"] is not None:
                by.setdefault(x["ticket"], {}).setdefault(x["window"], []).append(x["kind"])
        both = [d for d in by.values() if EARLY in d and LATE in d]
        out[f"E1_{text}"] = {w: [sum(d[w].count(WHOLE) for d in both),
                                 sum(len(d[w]) for d in both)] for w in (EARLY, LATE)}
    loops = [x for x in draws if x["source"] == LOOP and x["plan"] in EARLY_LOOPS
             and x["text"] == V and x["kind"] is not None]
    asked = {x["ticket"] for x in draws if x["source"] == ASK and x["plan"] == "halves"
             and x["text"] == V and x["kind"] is not None}
    at = [x for x in loops if x["ticket"] in asked]
    out["E2_loops"] = {"at_asked_prompts": [sum(1 for x in at if x["kind"] == WHOLE), len(at)],
                       "right_queue": len(loops)}
    return out


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def asked_tickets(asks: dict[str, tuple[str, dict]]) -> list[int]:
    return sorted({r["ticket"] for _, rec in asks.values() for r in rec["rows"]})


def bytes_of_the_asks(asks: dict[str, tuple[str, dict]], cases) -> bool:
    builders = {"halves": HPR, "cause": CPR}
    digests = all(builders[key].ask(r["arm"], r["ticket"], cases[r["ticket"]],
                                    r.get("rep", 0)).digest == r["digest"]
                  for key, rec in asks.values() for r in rec["rows"])
    same = all(HPR.ask(V, t, cases[t]).messages() == protocol.messages_for(cases[t], impasse=False)
               and CPR.ask(V, t, cases[t]).messages()
               == protocol.messages_for(cases[t], impasse=False)
               and CPR.ask(I, t, cases[t]).messages()
               == protocol.messages_for(cases[t], impasse=True)
               and HPR.ask(E, t, cases[t]).messages() == CPR.ask(E, t, cases[t]).messages()
               for t in asked_tickets(asks))
    return digests and same


def paragraphs_ok(rec: dict) -> bool:
    """A loop record keeps the system prompt, the paragraphs and the fingerprint
    its protocol sends."""
    prot = rec["protocol"]
    if rec.get("system_prompt") != LP.SYSTEM_PROMPT:
        return False
    if prot in ("v1b", "v1c"):
        base = rec.get("blind_base", rec.get("base_text"))
        return base == LP.BLIND_BASE and rec.get("fingerprint") == LP.fingerprint()
    if prot == "v1d":
        return (rec.get("base_text") == wprotocol.WHOLE_BASE
                and rec.get("fingerprint") == wprotocol.fingerprint("v1d"))
    if prot == "v1n":
        return (rec.get("base_text") == LP.BLIND_BASE
                and rec.get("notice_text") == protocol.NOTICE_BASE
                and rec.get("fingerprint") == protocol.fingerprint("v1n"))
    return False


def notice_where_sent(rec: dict) -> bool:
    imp = sorted(e["idx"] for e in rec["escalations"] if e["kind"] == plan.IMPASSE)
    return sorted(rec.get("notice_at") or []) == (imp if rec["protocol"] == "v1n" else [])


def loop_messages_ok(loops: dict[str, tuple[str, dict]], cases) -> bool:
    """At every ticket a loop escalated, v1c's first call is v1b's, and v1d's is
    v1c's with T1 in v2b's place."""
    pairs = {(e["idx"], rec["protocol"]) for _, rec in loops.values() for e in rec["escalations"]}
    for t, prot in sorted(pairs):
        v1c = protocol.messages_for(cases[t], impasse=False)
        if v1c != LP.messages_for(cases[t]):
            return False
        if prot == "v1d" and not wprotocol.one_paragraph_apart(
                v1c, wprotocol.messages_for(cases[t])):
            return False
    return True


def bytes_of_the_bridge(bridge: dict, cases) -> bool:
    rows = [a for a in bridge["asks"] if a["provider"] == DEEPINFRA]
    return bool(rows) and all(
        a.get("digest") == erun.digest(protocol.messages_for(cases[a["idx"]], impasse=False))
        for a in rows)


def request_of(rec: dict) -> dict[str, Any]:
    return {k: rec.get(k) for k in REQUEST_KEYS}


def the_request() -> dict[str, Any]:
    return {"model": plan.MODEL, "temperature": plan.TEMPERATURE, "settings": plan.settings(),
            "provider": plan.PROVIDER}


def requests_ok(loops, asks, bridge) -> bool:
    want = the_request()
    return (all(request_of(rec) == want for _, rec in list(loops.values()) + list(asks.values()))
            and request_of(bridge["headers"][DEEPINFRA]) == want
            and all(rec.get("system_prompt") == LP.SYSTEM_PROMPT for _, rec in asks.values()))


def served_ok(loops, asks, bridge) -> bool:
    """No answer was served by another provider, and every loop draw is round 0."""
    served = ([c.get("served_by") for _, rec in loops.values() for e in rec["escalations"]
               for c in (e.get("calls") or [])]
              + [r.get("served_by") for _, rec in asks.values() for r in rec["rows"]]
              + [a.get("served_by") for a in bridge["asks"] if a["provider"] == DEEPINFRA])
    rounds = all(((e.get("calls") or [{}])[0].get("round")) == 0
                 for _, rec in loops.values() for e in rec["escalations"])
    return all(s in (pl_plan.PROVIDER_NAME, None) for s in served) and rounds


def classes_of_loops_ok(loops: dict[str, tuple[str, dict]], draws: list[dict]) -> bool:
    impasse_c = load(plan.score_path())["IM-g"]["runs"]
    whole_c = load(whole_plan.score_path())["WR-g"]["runs"]
    cost = load(Path(pl_plan.OUT) / "cost.json")["runs"]["placement"]
    mine = {(x["record"], x["ticket"]): x["class"] for x in draws if x["source"] == LOOP}
    for name, (key, rec) in loops.items():
        drafts = {d["idx"]: d["class"] for d in WR.first_drafts(rec)}
        if any(mine.get((name, t), c) != c for t, c in drafts.items()):
            return False
        tag = name.split("/", 1)[1]
        if tag == "smoke":
            continue
        if key == "impasse":
            stored = {d["idx"]: d["class"] for d in impasse_c[tag]["first_drafts"]}
        elif key == "whole":
            stored = {d["idx"]: d["class"] for d in whole_c[tag]["first_drafts"]}
        else:
            stored = {d["idx"]: d["class"] for g in cost[tag]["rules"].values()
                      for d in g["drafts"]}
        if stored != drafts:
            return False
    return True


def classes_of_asks_ok(asks: dict[str, tuple[str, dict]]) -> bool:
    stage_c = {"halves": load(halves_plan.score_path())["HV-g"]["classes"],
               "cause": load(cause_plan.score_path())["CA-g"]["classes"]}
    passes = {"halves": halves_plan.PASSES, "cause": cause_plan.PASSES}
    recount: dict[str, dict[str, Counter]] = {"halves": {}, "cause": {}}
    for name, (key, rec) in asks.items():
        if name.split("/", 1)[1] not in passes[key]:
            continue
        for r in rec["rows"]:
            if cause_plan.valid(r.get("failure"), r.get("payload"), r.get("served_by")):
                recount[key].setdefault(r["arm"], Counter())[
                    WP.classed(r["ticket"], r.get("payload"))] += 1
    return all({a: dict(c) for a, c in recount[k].items()} == stage_c[k] for k in recount)


def classes_of_the_bridge_ok(draws: list[dict]) -> bool:
    stored = load(pl_plan.score_path())["PL-g"]["bridge"]["providers"][DEEPINFRA]
    mine = [x for x in draws if x["source"] == BRIDGE]
    answered = [x for x in mine if x["class"] != "no_rule"]
    return (len(answered) == stored["answered"]
            and sum(1 for x in answered if x["class"] != "wrong_queue") == stored["queue_right"])


def inside(date: str | None, window: str) -> bool:
    lo, hi = WINDOWS[window]
    return date is not None and lo <= date[:10] <= hi


def windows_ok(loops, asks, bridge) -> bool:
    return (all(inside(rec.get("started_at"), PLAN_WINDOW[key]) for key, rec in loops.values())
            and all(inside(r.get("asked_at"), PLAN_WINDOW[key])
                    for key, rec in asks.values() for r in rec["rows"])
            and inside(bridge.get("started_at"), EARLY))


def facts_of(loops, asks, bridge, draws: list[dict], world: tuple) -> dict[str, bool]:
    space, cases, regions, truth, queues = world
    return {
        "asks_bytes": bytes_of_the_asks(asks, cases),
        "loops_bytes": all(paragraphs_ok(rec) and notice_where_sent(rec)
                           for _, rec in loops.values()) and loop_messages_ok(loops, cases),
        "bridge_bytes": bytes_of_the_bridge(bridge, cases),
        "request": requests_ok(loops, asks, bridge),
        "served": served_ok(loops, asks, bridge),
        "loop_classes": classes_of_loops_ok(loops, draws),
        "ask_classes": classes_of_asks_ok(asks),
        "bridge_classes": classes_of_the_bridge_ok(draws),
        "windows": windows_ok(loops, asks, bridge),
    }


def gates(facts: dict[str, bool]) -> list[dict[str, Any]]:
    return [
        {"gate": 1, "what": "every draw's messages are its text's for its ticket, byte for byte",
         "passes": facts["asks_bytes"] and facts["loops_bytes"] and facts["bridge_bytes"]},
        {"gate": 2, "what": "every record kept PLAN_IMPASSE.md's request",
         "passes": facts["request"]},
        {"gate": 3, "what": "no answer was served by another provider, and every loop draw is "
                            "a first call", "passes": facts["served"]},
        {"gate": 4, "what": "the classes are the records'",
         "passes": facts["loop_classes"] and facts["ask_classes"] and facts["bridge_classes"]},
        {"gate": 5, "what": "every record was asked inside its window",
         "passes": facts["windows"]},
    ]


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def every_draw(loops, asks, bridge, world) -> tuple[list[dict], dict[str, int]]:
    a, da = loop_draws(loops, world)
    b, db = ask_draws(asks, world)
    c, dc = bridge_draws(bridge, world)
    return a + b + c, dict(da + db + dc)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="How wide one prompt's draw is, over every "
                                             "record that sent it (POST-RUN, free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run gates 1 to 5, print pass or fail alone, and write nothing")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"impasse/draws.py writes {record_path()}")
    loops, asks, bridge = loop_records(), ask_records(), bridge_record()
    world = R._world()
    draws, dropped = every_draw(loops, asks, bridge, world)
    checked = gates(facts_of(loops, asks, bridge, draws, world))
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    clauses = expectation(draws)
    record_path().write_text(json.dumps(st._rounded({"_env": environment(), **jsonable({
        "plan": str(plan.PLAN),
        "signature": gate,
        "provenance": PROVENANCE,
        "source": {"loops": {n: k for n, (k, _) in loops.items()},
                   "asks": {n: k for n, (k, _) in asks.items()},
                   "bridge": str(pl_plan.bridge_path()),
                   "classes": {"impasse": str(plan.score_path()),
                               "whole": str(whole_plan.score_path()),
                               "placement": str(Path(pl_plan.OUT) / "cost.json"),
                               "halves": str(halves_plan.score_path()),
                               "cause": str(cause_plan.score_path()),
                               "bridge": str(pl_plan.score_path())}},
        "surface": "the corpus's escalated and asked tickets; each draft's region over the space",
        "request": the_request(),
        "windows": WINDOWS,
        "constants": {"E1_GAP": str(E1_GAP), "E2_GAP": str(E2_GAP), "E3_LOW": str(E3_LOW),
                      "E3_HIGH": str(E3_HIGH), "E4_MIN_DRAWS": E4_MIN_DRAWS,
                      "E4_LOW": str(E4_LOW), "E4_HIGH": str(E4_HIGH)},
        "gates": checked,
        "left_out": dropped,
        "draws_by_text": {t: {w: sum(1 for x in draws if x["text"] == t and x["window"] == w)
                              for w in (EARLY, LATE)} for t in TEXTS},
        "expectation": clauses,
        "widths": widths(draws),
        "drift": {V: drift(draws, V), E: drift(draws, E)},
        "early_beside_the_asks": early_beside_the_asks(draws),
        "case_44": case_44(draws),
        "most_drawn": most_drawn(draws),
        "for_a_section_0": for_a_section_0(draws, loops),
        "added_after_the_first_run": {"note": ADDED,
                                      "constants": {"MOVED": str(MOVED),
                                                    "AT_LEAST_EACH": AT_LEAST_EACH},
                                      "structure": structure(draws),
                                      "kinds_by_prompt": kinds_by_prompt(draws),
                                      "windows_by_prompt": windows_by_prompt(draws),
                                      "counted": counted(draws)},
        "draws": draws,
    })}), indent=2, default=str, ensure_ascii=False) + "\n")
    for c in clauses:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {record_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
