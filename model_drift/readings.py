"""
THREE THINGS PLAN_MODEL_DRIFT.md LEFT FREE.
`FINDINGS_MODEL_DRIFT.md` (*What this does not settle*) and `IDEAS.md` (*What
`PLAN_MODEL_DRIFT.md` opens*) left three things free on the records:
  1. **why the model unlearns what it learnt**: without the log some runs undid a
     repair at a later ask, and whether the notices behind it had been forgotten
     by then is in the records;
  2. **what the last ask is worth**: the loop asks about what still waits when the
     arrivals end, and the rows read the list that ask leaves;
  3. **whether the model ever doubts the reviewer**: its text says they may misread
     a rule, and it wrote the misread rule all the same.
Opened at Sergi's word on 2026-12-28. Free on the records. POST-RUN.

--------------------------------------------------------------------------
WHAT IS READ
--------------------------------------------------------------------------
**The runs.** The smoke run's six and the three sessions' 120, each played again
from its recorded answers. Every weight is of the traffic, and right is by the
policy the run was scored against. Before arrival 1,000 the policy in force is
another in `right` and `damaged`, so there the asks are read outside the region
the change moves.

**1. What is unlearned.** A point is **repaired** when a change of an ask, or a
row, puts it right and the untouched list had it wrong. Behind the repair stand
the notices whose tickets that change put right. At each later ask the point is
one of three kinds: every notice behind it still **remembered**, by the loop's
own state, **some** of them, or all **forgotten**. It is **unlearned** where the
ask leaves it wrong, and owed to the last change that turned it. A kind's
**rate** is what the asks unlearned of it over what stood as they began, each
point counted at each ask. A change **wrongs** a forgotten notice when a ticket
the list decided as that notice said is decided otherwise after it. The check
defends every notice remembered, so it would have refused that change had
nothing been forgotten. That is read one change at a time, on the list it was
tried on: it is not the loop that would have run.

**2. The last ask** is the one the end of the arrivals makes, with fewer than ten
tickets. Its **gain** is the traffic its list decides right less what the list
before it did. The signed rows are read again with the list before it in place
of the last, for both of the model's arms, beside the free arms' last lists as
`score.json` has them. A free arm acts at every notice, so it never has a ticket
waiting: that comparison leans against the model. Beside it the waiting tickets
get their own rows in the ask's place, which costs nothing.

**3. The doubts.** `DOUBT` is a set of phrases that say a notice, the reviewer or
a ticket may be wrong, mistaken or odd, read sentence by sentence in every
round's reasoning. The instruction's own sentence, quoted, is counted apart.
Each sentence it finds is then read by hand, with the two before it and the two
after, under `PROTOCOL`: it doubts the **queue** a notice names, or the reviewer;
or the **description**, what the notice says of the base or the ticket; or
something **other**. One reader codes them, the drafter, from a sheet that shows
nothing of the run each sentence comes from. `CHANGED` finds the reasonings that
say the policy changed. A phrase shows what a reasoning says, not what decided
its answer. So the tickets are read beside it: a ticket the reviewer **names
wrongly**, by the policy the run is scored against, and how often it was left to
its own row.

--------------------------------------------------------------------------
THE GATES
--------------------------------------------------------------------------
  1. every run plays again to its record, as `score.py` plays it; each round and
     each ask leaves the recorded list; and nothing the loop's own state had
     forgotten at an ask was younger than the window;
  2. every point an ask loses is owed to a change of that ask;
  3. each run's traffic, asks, changes made and rows are `score.json`'s;
  4. with the last ask in place, the signed rows are `score.json`'s, policy by
     policy;
  5. the hand codes are of the sentences found, each once.
It refuses to write if any gate fails, and while `PLAN_MODEL_DRIFT.md` is
unsigned. `--dry-run` runs them, prints only whether each passed, and writes
nothing. `--sheet` prints the held-out sentences to be coded, and `--codes` keeps
their codes, once.

--------------------------------------------------------------------------
WHAT IS EXPECTED, WRITTEN BEFORE THE READING AND NOT SIGNED
--------------------------------------------------------------------------
**The development set** is the smoke run and policies 0 to 4 of the three
sessions, one of each kind of change: 36 runs, 157 asks, 218 rounds. The clauses
read policies 5 to 19, 90 runs, pooled unless a clause says otherwise. E1 reads
all twenty, because the signed rows do. A share over nothing fails the clause that
reads it.

  U1. **Forgetting is not what exposes a repair.** In `plain`, a repair whose
      notices are all forgotten is lost at most at 3/2 the rate of one whose
      notices are all remembered.
  U2. **But a memory that never ended would have stopped most of it** (the bet).
      In `plain`, changes that also wrong a forgotten notice lose at least 1/2 of
      what is unlearned.
  U3. **The log keeps the repairs.** In each group `logged` loses its repairs at
      most at 3/4 of `plain`'s rate.
  U4. **It is a small part of what stays wrong.** In each arm, at most 1/4 of what
      the last lists decide wrong had been put right before.
  U5. **Refusing those changes would have paid.** In `plain`, the changes that
      wrong a forgotten notice break at least as much as they repair.
  E1. **The verdicts do not need the last ask.** Without it MD-a, MD-b, MD-d and
      MD-e still hold.
  E2. **It pays where the policy just moved, and is a gamble elsewhere.** In
      `right` at most 1/4 of the last asks lose traffic; in the two other groups
      at least 1/4 do.
  E3. **Under a reviewer who misreads it is worth little.** There a last ask gains,
      on average, less than 1/4 of what one gains in `right`.
  D1. **The model seldom doubts at all.** At most 1/8 of the rounds hold a doubt's
      phrase.
  D2. **And hardly ever the queue.** By hand, at most 1/5 of the sentences found
      doubt the queue a notice names, or the reviewer.
  D3. **It says the policy changed where it never did.** In `misread` the rounds
      that say so are at least 1/2 as frequent as in the two other groups.
  D4. **It answers a misreading as it answers the rest.** In `misread`, the tickets
      named wrongly are left to their own rows no more often than the others.

**On the development set**, all twelve hold:
- U1: 0.0435 against 0.0505 in `plain`, 0.863 of it. **It turns on one policy**:
  without policy 0 it is 1.67, which fails. Where only some of the notices were
  remembered the rate is 0.169, on 3% of what stood;
- U2: 0.657; by group 0.936 in `right`, 0.542 in `misread` and 0.702 in `damaged`,
  and between 0.564 and 0.762 leaving out any one policy;
- U3: 0.017, 0.586 and 0.167 of `plain`'s rate, in `right`, `misread` and `damaged`;
- U4: 0.117 in `logged` and 0.175 in `plain`;
- U5: 59 changes broke 1.73 times what they repaired, between 1.20 and 2.00
  leaving out any one policy; in `logged`, not a clause, 35 broke 0.71 times;
- E1: 24 of the 36 runs had a last ask, and none of those four rows loses a policy;
- E2: none of 6 in `right`, 8 of 18 in the others;
- E3: a mean gain of 0.0107 of the traffic in `right`, and of -0.0009 in `misread`;
- D1: 17 of 218 rounds; D2: 3 of 38 sentences, with 30 on the description;
- D3: 30 of 97 rounds against 43 of 121;
- D4: none of 73 tickets named wrongly, and 23 of the 540 others.

**The drafter's account.** The check defends the tickets a repair answered, not the
region it put right. A later change can take a neighbour of a remembered ticket
as easily as one of a forgotten ticket, so remembering a notice does not keep
its repair (U1). Most of what is unlearned goes to a new rule nested in the rule
that repaired it, written for new notices. That rule is wide enough to turn some
ticket noticed long ago, which the check no longer sees (U2). Such changes break
more than they repair (U5). The log defends the region, because it remembers what
the region decided in silence (U3). Most of what an ask breaks was right from the
start, so what was learnt and lost is a small part of what is wrong at the end
(U4). The last ask comes with few tickets. After a change of policy they point at
the rest of that change, and answering them pays. In a list with several faults,
or under a reviewer who errs, a few tickets say little about where to cut (E2,
E3). The rows' wins do not rest on it (E1). When the model doubts a notice, it
has worked out for itself which rule decides a ticket, and got another answer
than the notice's line. It hardly ever asks whether the queue is wrong (D1, D2),
though its text says it may be. It has another account for a notice that does not
fit, that the policy changed, and gives it as readily where nothing did (D3). So
it writes what the reviewer says (D4).
- **Trusted most**: U3, U4, D3 and D4.
- **Trusted least**: U1, for the reason above, then U5 and E1.
- **U2 is the bet**: it is the clause that says whether a longer memory is worth
  a plan.

**What the drafter had seen.** `FINDINGS_MODEL_DRIFT.md` whole, over all twenty
policies: that five runs of `plain` and none of `logged` had an ask that lost
more than a point in the changed region; the two worst, policy 16's in `right`,
whose notices had been forgotten, and policy 6's in `damaged`; that nine of
`logged`'s runs in `right` had a last ask, and took the changed region from 0.701
to 0.888; which policies each row won; and the shares of the misread region.
Those lean toward U2, U3, E2 and D4. Of the held-out runs it had opened no answer,
note or reasoning, and no figure by ask. The lines were set on the development
set.

--------------------------------------------------------------------------
PROVENANCE
--------------------------------------------------------------------------
**POST-RUN**: written after the seven verdicts, by someone who knew them. No
signed row moves, and nothing here is a calibration event.

Usage:  python3 -m model_drift.readings --dry-run           # the gates; writes nothing
        python3 -m model_drift.readings --development       # the clauses on the development set
        python3 -m model_drift.readings --sheet             # the held-out doubts, to be coded
        PYTHONHASHSEED=0 python3 -m model_drift.readings    # under a minute
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Iterable, Sequence

from edit import material as M
from edit import runs
from edit.lists import QUEUE, Rule, Rules, queue_at
from harness.provenance import describe, environment
from model_edit import changes as C
from model_edit import texts as T
from reuse import structure as st

from . import loop, material, plan, score, texts

Mismatch = score.Mismatch

DEVELOPMENT = tuple(range(5))              # the policies the clauses were written on
HELD_OUT = tuple(range(5, plan.POLICIES))  # and those they are read on
SESSIONS = ("smoke",) + plan.SESSIONS
RECORD = plan.OUT / "readings.json"
BY_HAND = plan.OUT / "doubts_by_hand.json"

# What stood behind a repair at a later ask: every notice its change answered
# still remembered, some of them, or none.
KEPT = ("remembered", "some", "forgotten")
HAND = ("queue", "description", "other")

PROVENANCE = (
    "POST-RUN: asked for by Sergi on 2026-12-28, after PLAN_MODEL_DRIFT.md closed. The "
    "measures, the codebook, the gates and the expectation in the module's docstring were "
    "written on the smoke run and on policies 0 to 4 of the three sessions, and committed "
    "before any answer of policies 5 to 19 was read. Not a signed row; no verdict moves.")


# ---------------------------------------------------------------------------
# What a reasoning says, by phrase
# ---------------------------------------------------------------------------

_A = r"\b(?:avisos?|alerts?|alertas?|notices?|complaints?|reviewers?|revisor(?:es)?)\b"
_WHICH = r"(?: \([^)]*\)| \d+)?(?:'s)?(?: description| data| ticket)?"
_BAD = (r"(?:wrong|incorrect|mistaken|erroneous|inaccurate|misread|"
        r"(?:a |an )?(?:mistake|error|typo))\b")
DOUBT = re.compile("|".join((
    # a notice might be wrong, might have been a mistake
    rf"{_A}{_WHICH} (?:might|may|could)(?: actually| also| simply)? (?:be|have been|have) {_BAD}",
    # maybe the notice is wrong; either the notice is mistaken or ...
    rf"\b(?:maybe|perhaps|possibly|either|unless|suspect|think)\b[^.\n]{{0,40}}{_A}{_WHICH}"
    rf" (?:is|are|was|were)(?: actually| also| simply)? {_BAD}",
    # a mistake in the notice
    rf"\b(?:mistakes?|errors?|typos?|misprints?) in (?:the |this |that |an? )?{_A}",
    r"\boutliers?\b|\banomal(?:y|ies|ous)\b|\bmislabel\w*|\btypos?\b",
    # the reviewer read a rule wrong
    r"\b(?:reviewers?|revisor(?:es)?)\b[^.\n]{0,40}\b(?:misread|misreads|misunder\w+|"
    r"read [^.\n]{0,20}wrong|is wrong|was wrong|mistaken|mistakes|se equivoc\w+|"
    r"l(?:ee|ey[oó]|ea) mal)",
    r"\bavisos? (?:esta|est[aá]|estar[ií]a|este|puede estar|podr[ií]a estar) "
    r"(?:mal|equivocad\w+)",
)), re.I)
QUOTED = re.compile(r"\blea mal alguna regla", re.I)         # the instruction's own sentence
CHANGED = re.compile(r"\bpol(?:icy|[ií]tica)\b[^.\n]{0,60}\b(?:chang\w*|cambi\w*)"
                     r"|\bchang\w* (?:in|of|to) (?:the )?policy\b", re.I)
SENTENCE = re.compile(r"(?<=[.!?])\s+|\n+")


def sentences(text: str) -> list[str]:
    return [s.strip() for s in SENTENCE.split(text or "") if s.strip()]


def doubts(text: str) -> list[tuple[str, str]]:
    """Each sentence of a reasoning that a doubt's phrase hits, with the two
    before it and the two after."""
    said = sentences(text)
    return [(s, " ".join(said[max(0, i - 2):i + 3])) for i, s in enumerate(said)
            if DOUBT.search(s) and not QUOTED.search(s)]


def mark(*where: Any) -> str:
    """The name a sentence goes by on the sheet read by hand: it says nothing of
    where the sentence was written."""
    return hashlib.sha256("|".join(map(str, where)).encode()).hexdigest()[:10]


# ---------------------------------------------------------------------------
# A run, played again and read
# ---------------------------------------------------------------------------

def decide(rules: Sequence[Rule]):
    return M.points().decide(tuple(rules))


def fits(d: Any, box: Any, queue: str) -> bool:
    return queue_at(d, M.points().mask(box)) == queue


def form_of(rules: Rules, shown: dict[str, int], raw: Any) -> str:
    """The form of a change made on `rules`, as `model_edit/changes.py` names
    them, or that it takes a rule out."""
    if texts.takes_out(raw):
        return "takeout"
    rule, replaces, _ = loop.read_change(raw, shown, texts.NAMES)
    return C.form_of(rules, rule, shown[replaces] if replaces is not None else None)


def remembered(job: material.Job, rec: dict[str, Any]) -> list[set[Any]]:
    """The tickets of earlier notices the loop still remembered at each ask, as
    its own state has them. The play is held to its record by `score.replay`."""
    rounds = {(a["idx"], rd["round"]): rd for a in rec["asks"] for rd in a["rounds"]}
    seen: dict[int, set[Any]] = {}

    def answer(idx: int, round_: int, messages: Any, state: loop.State) -> Any:
        if round_ == 0:
            seen[idx] = {t for _, t, _ in state.old}
        if rounds[idx, round_]["failed"]:
            raise loop.Failed("recorded as failed")
        return rounds[idx, round_]["answer"]["payload"]

    f = job.field
    loop.play(M.points(), f.rules, f.channel, answer, texts.NAMES, job.arm == "logged",
              most=job.most)
    return [seen[i] for i in range(len(rec["asks"]))]


def is_end(a: loop.Ask) -> bool:
    """Whether an ask is the one the end of the arrivals makes: the others wait for
    ten tickets."""
    return a.at == plan.N - 1 and len(a.tickets) < plan.SIZE


def read_run(session: str, job: material.Job, rec: dict[str, Any]) -> dict[str, Any]:
    f, name = job.field, f"{session} {job.group} {job.who} {job.arm}"
    r, kept = score.replay(job, rec), remembered(job, rec)
    pts, t = M.points(), M.traffic()
    truth = dict(zip(QUEUE, f.truth))
    right = lambda d: score.right(f, d)
    misnamed = lambda box, q: not pts.mask(box) & truth[q]
    base = right(decide(f.rules))
    rules, last = tuple(f.rules), {j: rl for j, rl in r.lists}
    heard: dict[Any, tuple[int, str]] = {}          # each ticket's latest notice
    owner: list[list[Any]] = []                     # [points, the tickets its change answered]
    asks, made, rounds, unlearned = [], [], [], 0
    left = {(j, x) for j, x, _, why in r.rows if why == "ask"}
    tickets: dict[str, list[int]] = {"misnamed": [0, 0], "other": [0, 0]}

    for a, said, old in zip(r.asks, rec["asks"], kept):
        for j, x, q, why in r.rows:                 # past the cap a notice gets its row
            if why == "cap" and j < a.at:
                heard[x] = (j, q)
        new = {x: (j, q) for j, x, q in a.tickets}
        gone = {x: q for x, (j, q) in heard.items() if x not in new and x not in old}
        for x in gone:
            if heard[x][0] > a.at - plan.WINDOW:
                raise Mismatch(f"{name}: ask {a.idx} forgot a notice inside the window")
        # before the change only what the policy in force and the final one share is read
        steady = f.group == "misread" or a.at >= plan.CHANGE
        plain_sight = pts.all if steady else pts.all & ~f.there
        start, d0 = rules, decide(rules)
        r0 = right(d0) & plain_sight
        steps = []
        for rd, back in zip(a.rounds, said["rounds"]):
            text = (back["answer"] or {}).get("reasoning") or ""
            rounds.append({
                "ask": a.idx, "round": rd.round, "misnamed": sum(misnamed(x, q) for x, (_, q)
                                                                 in new.items()),
                "changed": bool(CHANGED.search(text)), "quoted": bool(QUOTED.search(text)),
                "doubts": [{"mark": mark(session, job.group, job.who, job.arm, a.idx, rd.round,
                                         n), "sentence": s, "around": around}
                           for n, (s, around) in enumerate(doubts(text))]})
            if rd.failed:
                continue
            raw = back["answer"]["payload"].get("changes")
            shown = {T.identifier(i): i for i in range(len(rules))}
            for c in rd.changes:
                if not c.made:
                    continue
                was = rules
                form = form_of(was, shown, raw[c.n - 1])
                rules, shown = loop.tried(was, shown, raw[c.n - 1], texts.NAMES)
                steps.append((rd.round, c.n, form, was, rules))
            if loop.list_sha(rules) != rd.list_sha:
                raise Mismatch(f"{name}: ask {a.idx}.{rd.round} left another list")
        for j, x, q in a.tickets:
            row = (j, x) in left
            kind = "misnamed" if misnamed(x, q) else "other"
            tickets[kind][0] += 1
            tickets[kind][1] += row
            if row:
                was, rules = rules, (Rule(x, q),) + rules
                steps.append((None, None, "row", was, rules))
        if rules != last[a.at]:
            raise Mismatch(f"{name}: ask {a.idx} left another list")
        lost = r0 & ~right(decide(rules))
        standing, went = Counter(), Counter()
        mine = 0                                    # what an earlier ask had put right
        for points, answered in owner:
            here = points & r0
            n = sum(x in old for x in answered)
            k = "remembered" if n == len(answered) else "some" if n else "forgotten"
            mine |= here
            standing[k] += t.of(here)
            went[k] += t.of(here & lost)
        unlearned |= mine & lost
        # each change, on the list it was tried on
        events, d = [], d0
        for round_, n, form, was, now in steps:
            e = decide(now)
            before, after = right(d) & plain_sight, right(e) & plain_sight
            answered = [x for x, (_, q) in new.items() if fits(e, x, q) and not fits(d, x, q)]
            wronged = [x for x, q in gone.items() if fits(d, x, q) and not fits(e, x, q)]
            events.append({"ask": a.idx, "at": a.at, "round": round_, "n": n, "form": form,
                           "answered": len(answered), "wronged": len(wronged),
                           "wronged_misnamed": sum(misnamed(x, gone[x]) for x in wronged),
                           "repairs": t.of(after & ~before), "breaks": t.of(before & ~after),
                           "unlearned": 0, "_to_wrong": before & ~after,
                           "_to_right": after & ~before & ~base, "_answered": answered})
            d = e
        still = mine & lost                         # each point to the last change that lost it
        for e in reversed(events):
            e["unlearned"] = t.of(still & e["_to_wrong"])
            still &= ~e["_to_wrong"]
        if still:
            raise Mismatch(f"{name}: ask {a.idx}: a lost point is owed to no change")
        for e in events:
            got = e.pop("_to_right")
            e.pop("_to_wrong")
            answered = e.pop("_answered")
            if got:
                for o in owner:
                    o[0] &= ~got
                owner = [o for o in owner if o[0]] + [[got, answered]]
        asks.append({"ask": a.idx, "at": a.at, "tickets": len(a.tickets), "end": is_end(a),
                     "forgotten_notices": len(gone), "remembered_notices": len(old),
                     "standing": {k: standing[k] for k in KEPT},
                     "unlearned": {k: went[k] for k in KEPT},
                     "base_standing": t.of(r0 & base), "base_lost": t.of(lost & base),
                     "before": t.of(right(d0)), "after": t.of(right(decide(rules)))})
        made += events
        heard.update(new)
    end = right(r.decided)
    out = {"session": session, "group": job.group, "who": str(job.who), "arm": job.arm,
           "development": session == "smoke" or job.who in DEVELOPMENT,
           "asks": asks, "changes": made, "rounds": rounds, "tickets": tickets,
           "unlearned": t.of(unlearned), "unlearned_and_wrong_at_the_end": t.of(unlearned & ~end),
           "wrong_at_the_end": t.of(pts.all & ~end), "traffic": t.of(end)}
    before = {"traffic": t.of(end), "with_rows": t.of(end), "tickets": 0}
    if r.asks and is_end(r.asks[-1]):
        rows = tuple(Rule(x, q) for _, x, q in reversed(r.asks[-1].tickets))
        before = {"traffic": t.of(right(decide(start))), "tickets": len(rows),
                  "with_rows": t.of(right(decide(rows + start)))}
    return {**out, "without_the_last_ask": before}


# ---------------------------------------------------------------------------
# Every run
# ---------------------------------------------------------------------------

def record_at(session: str):
    return plan.SMOKE_PATH if session == "smoke" else plan.session_path(session)


_RECORDS: dict[str, dict[str, Any]] = {}


def _one(at: tuple[str, int]) -> dict[str, Any]:
    session, i = at
    return read_run(session, material.jobs_of(session)[i], _RECORDS[session]["runs"][i])


def read_all(which: Iterable[tuple[str, int]] | None = None) -> list[dict[str, Any]]:
    """Every run, or those named, each played again by a worker."""
    for s in SESSIONS:
        _RECORDS[s] = json.loads(record_at(s).read_text())
    todo = list(which) if which is not None else [
        (s, i) for s in SESSIONS for i in range(len(material.jobs_of(s)))]
    material.ready([material.jobs_of(s)[i].who for s, i in todo])
    with runs.pool() as workers:
        return workers.map(_one, todo, chunksize=1)


def developed() -> list[tuple[str, int]]:
    """The development set's runs, by place."""
    return [(s, i) for s in SESSIONS for i, job in enumerate(material.jobs_of(s))
            if s == "smoke" or job.who in DEVELOPMENT]


# ---------------------------------------------------------------------------
# What the clauses read
# ---------------------------------------------------------------------------

def share(a: int, b: int) -> F | None:
    return F(a, b) if b else None


def of(read: Sequence[dict[str, Any]], arm: str | None = None,
       group: str | None = None) -> list[dict[str, Any]]:
    return [r for r in read if arm in (None, r["arm"]) and group in (None, r["group"])]


def unlearnt(read: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """What later asks lost of what earlier ones had put right, by what was still
    remembered of the notices behind it."""
    asks = [a for r in read for a in r["asks"]]
    standing = {k: sum(a["standing"][k] for a in asks) for k in KEPT}
    lost = {k: sum(a["unlearned"][k] for a in asks) for k in KEPT}
    base = [sum(a[k] for a in asks) for k in ("base_standing", "base_lost")]
    changes = [e for r in read for e in r["changes"]]
    wronging = [e for e in changes if e["wronged"]]
    forms: Counter = Counter()
    for e in changes:
        forms[e["form"]] += e["unlearned"]
    total = sum(lost.values())
    return {
        "runs": len(read), "asks": len(asks), "standing": standing, "lost": lost,
        "rates": {k: share(lost[k], standing[k]) for k in KEPT},
        "rate": share(total, sum(standing.values())), "unlearned": total,
        "forgotten_share_of_the_lost": share(lost["forgotten"], total),
        "forgotten_share_of_the_standing": share(standing["forgotten"], sum(standing.values())),
        "base_standing": base[0], "base_lost": base[1], "base_rate": share(base[1], base[0]),
        "changes": len(changes), "wronging": len(wronging),
        "wronged_notices": sum(e["wronged"] for e in wronging),
        "wronged_notices_misnamed": sum(e["wronged_misnamed"] for e in wronging),
        "by_wronging": sum(e["unlearned"] for e in wronging),
        "by_wronging_share": share(sum(e["unlearned"] for e in wronging), total),
        "wronging_repairs": sum(e["repairs"] for e in wronging),
        "wronging_breaks": sum(e["breaks"] for e in wronging),
        "by_answering_one": share(sum(e["unlearned"] for e in changes if e["answered"] == 1),
                                  total),
        "by_form": dict(forms.most_common()),
        "by_the_last_ask": share(sum(sum(a["unlearned"].values()) for a in asks if a["end"]),
                                 total),
        "once_right_of_the_wrong_at_the_end": share(
            sum(r["unlearned_and_wrong_at_the_end"] for r in read),
            sum(r["wrong_at_the_end"] for r in read))}


def last_asks(read: Sequence[dict[str, Any]]) -> dict[str, Any]:
    had = [r for r in read if r["without_the_last_ask"]["tickets"]]
    gain = [r["traffic"] - r["without_the_last_ask"]["traffic"] for r in had]
    return {"runs": len(read), "asked": len(had),
            "tickets": sum(r["without_the_last_ask"]["tickets"] for r in had),
            "lost": sum(g < 0 for g in gain), "lost_share": share(sum(g < 0 for g in gain),
                                                                  len(gain)),
            "gain": sum(gain), "mean_gain": share(sum(gain), len(gain)),
            "gain_of_the_rows": sum(r["without_the_last_ask"]["with_rows"]
                                    - r["without_the_last_ask"]["traffic"] for r in had)}


def rows_without(read: Sequence[dict[str, Any]], stage: dict[str, Any], whos: Sequence[int],
                 key: str = "traffic") -> dict[str, dict[str, Any]]:
    """The signed rows over the policies named, with the model's runs read before
    their last ask, or with the waiting tickets' own rows in its place. The free
    arms and the untouched lists are `score.json`'s, and a row has a verdict only
    over all twenty policies."""
    every: score.Runs = {}
    for g in plan.GROUPS:
        every[g] = {k: [v[i] for i in whos] for k, v in stage["runs"][g].items()
                    if k not in plan.ARMS}
        for arm in plan.ARMS:
            mine = {r["who"]: r for r in read if r["session"] != "smoke"
                    and (r["group"], r["arm"]) == (g, arm)}
            every[g][arm] = [{"traffic": mine[str(i)]["traffic"] if key == "end"
                              else mine[str(i)]["without_the_last_ask"][key]} for i in whos]
    out = {}
    for row in plan.ROWS:
        won, had = score.wins(every, row), stage["rows"][row]["won"]
        a = score.adjudicate(row, won)
        lost = [i for i, w in zip(whos, won) if had[i] and not w]
        gained = [i for i, w in zip(whos, won) if w and not had[i]]
        out[row] = {**a, "won": won, "turned_to_a_loss": lost, "turned_to_a_win": gained,
                    # over some of the policies a row has no verdict: whether none was lost
                    "verdict_or_flips": a["verdict"] == "holds" if len(whos) == plan.POLICIES
                    else not lost}
    return out


def spoken(read: Sequence[dict[str, Any]], hand: dict[str, str] | None) -> dict[str, Any]:
    """What the reasoning says of the reviewer and of the policy, by round."""
    rounds = [rd for r in read for rd in r["rounds"]]
    said = [d["mark"] for rd in rounds for d in rd["doubts"]]
    out = {"rounds": len(rounds), "doubt": sum(bool(rd["doubts"]) for rd in rounds),
           "quoted": sum(rd["quoted"] for rd in rounds),
           "changed": sum(rd["changed"] for rd in rounds),
           "doubt_sentences": len(said),
           "tickets": {k: [sum(r["tickets"][k][n] for r in read) for n in (0, 1)]
                       for k in ("misnamed", "other")}}
    if hand is not None:
        codes = Counter(hand[m] for m in said)
        out["by_hand"] = {k: codes[k] for k in HAND}
        out["rounds_that_doubt_the_queue"] = sum(
            any(hand[d["mark"]] == "queue" for d in rd["doubts"]) for rd in rounds)
    return out


# ---------------------------------------------------------------------------
# The expectation
# ---------------------------------------------------------------------------

# The lines, fixed with the docstring before any held-out run was read.
U1_TIMES = F(3, 2)         # a forgotten repair's rate of loss: at most this many times
U2_SHARE = F(1, 2)         # what changes that wrong a forgotten notice lose of it: at least
U3_RATE = F(3, 4)          # `logged`'s rate of loss: at most this share of `plain`'s, in each group
U4_SHARE = F(1, 4)         # of what the last lists have wrong, once put right: at most
E2_SHARE = F(1, 4)         # last asks that lose: at most this share in `right`, at least elsewhere
E3_SHARE = F(1, 4)         # a last ask's mean gain in `misread`: below this share of `right`'s
D1_SHARE = F(1, 8)         # rounds with a doubt's phrase: at most
D2_SHARE = F(1, 5)         # of the doubts, those of the queue a notice names: at most
D3_SHARE = F(1, 2)         # rounds that say the policy changed: `misread`'s share over the others'
CLEAR = ("MD-a", "MD-b", "MD-d", "MD-e")       # the rows that hold clear of their line


def le(x: Any, line: Any) -> bool:
    return x is not None and line is not None and x <= line


def ge(x: Any, line: Any) -> bool:
    return x is not None and line is not None and x >= line


def ratio(a: Any, b: Any) -> F | None:
    return None if a is None or not b else F(a) / F(b)


def clauses(read: Sequence[dict[str, Any]], rows: dict[str, dict[str, Any]],
            hand: dict[str, str]) -> list[dict[str, Any]]:
    """U1 to U5, E1 to E3 and D1 to D4 over the runs handed in. `rows` is
    `rows_without`'s, over the policies E1 reads."""
    arm = {a: unlearnt(of(read, a)) for a in plan.ARMS}
    plain = arm["plain"]
    u1 = ratio(plain["rates"]["forgotten"], plain["rates"]["remembered"])
    u3 = {g: ratio(*(unlearnt(of(read, a, g))["rate"] for a in plan.ARMS)) for g in plan.GROUPS}
    u4 = {a: arm[a]["once_right_of_the_wrong_at_the_end"] for a in plan.ARMS}
    ends = {g: last_asks(of(read, group=g)) for g in plan.GROUPS}
    others = last_asks([r for r in read if r["group"] != "right"])
    e3 = ratio(ends["misread"]["mean_gain"], ends["right"]["mean_gain"])
    said = spoken(read, hand)
    misread = spoken(of(read, group="misread"), hand)
    rest = spoken([r for r in read if r["group"] != "misread"], hand)
    d2 = share(said["by_hand"]["queue"], said["doubt_sentences"])
    d3 = {"misread": share(misread["changed"], misread["rounds"]),
          "others": share(rest["changed"], rest["rounds"])}
    d4 = {k: share(n_rows, n) for k, (n, n_rows) in misread["tickets"].items()}
    kept = {row: rows[row]["verdict_or_flips"] for row in CLEAR}
    return [
        {"clause": "U1", "what": "in `plain`, a repair whose notices are all forgotten is lost at "
                                 "most at 3/2 the rate of one whose notices are all remembered",
         "rates": plain["rates"], "reading": u1, "holds": le(u1, U1_TIMES)},
        {"clause": "U2", "what": "in `plain`, changes that also turn a forgotten notice's ticket "
                                 "wrong lose at least 1/2 of what is unlearned (the bet)",
         "unlearned": plain["unlearned"], "reading": plain["by_wronging_share"],
         "holds": ge(plain["by_wronging_share"], U2_SHARE)},
        {"clause": "U3", "what": "in every group `logged` loses its repairs at most at 3/4 of "
                                 "`plain`'s rate", "by_group": u3,
         "reading": max((v for v in u3.values() if v is not None), default=None),
         "holds": all(le(v, U3_RATE) for v in u3.values())},
        {"clause": "U4", "what": "in each arm, at most 1/4 of what the last lists decide wrong had "
                                 "been put right before", "by_arm": u4,
         "reading": max((v for v in u4.values() if v is not None), default=None),
         "holds": all(le(v, U4_SHARE) for v in u4.values())},
        {"clause": "U5", "what": "in `plain`, the changes that turn a forgotten notice's ticket "
                                 "wrong break at least as much as they repair",
         "repairs": plain["wronging_repairs"], "breaks": plain["wronging_breaks"],
         "changes": plain["wronging"],
         "reading": ratio(plain["wronging_breaks"], plain["wronging_repairs"]),
         "holds": plain["wronging"] > 0
                  and plain["wronging_breaks"] >= plain["wronging_repairs"]},
        {"clause": "E1", "what": "without the last ask, MD-a, MD-b, MD-d and MD-e still hold",
         "rows": kept, "reading": sum(kept.values()), "holds": all(kept.values())},
        {"clause": "E2", "what": "in `right` at most 1/4 of the last asks lose traffic, and in the "
                                 "two other groups at least 1/4 do",
         "right": ends["right"]["lost_share"], "others": others["lost_share"],
         "reading": others["lost_share"],
         "holds": le(ends["right"]["lost_share"], E2_SHARE)
                  and ge(others["lost_share"], E2_SHARE)},
        {"clause": "E3", "what": "a last ask gains in `misread`, on average, less than 1/4 of what "
                                 "one gains in `right`",
         "right": ends["right"]["mean_gain"], "misread": ends["misread"]["mean_gain"],
         "reading": e3,
         "holds": e3 is not None and ends["right"]["mean_gain"] > 0 and e3 < E3_SHARE},
        {"clause": "D1", "what": "at most 1/8 of the rounds hold a sentence that says a notice, "
                                 "its reviewer or a ticket may be wrong",
         "rounds": said["rounds"], "doubt": said["doubt"],
         "reading": share(said["doubt"], said["rounds"]),
         "holds": le(share(said["doubt"], said["rounds"]), D1_SHARE)},
        {"clause": "D2", "what": "read by hand, at most 1/5 of those sentences doubt the queue a "
                                 "notice names, or the reviewer", "by_hand": said["by_hand"],
         "reading": d2, "holds": le(d2, D2_SHARE)},
        {"clause": "D3", "what": "the policy is said to have changed in `misread`, where it never "
                                 "did, in a share of the rounds at least 1/2 of the other groups'",
         **d3, "reading": ratio(d3["misread"], d3["others"]),
         "holds": ge(ratio(d3["misread"], d3["others"]), D3_SHARE)},
        {"clause": "D4", "what": "in `misread`, the tickets the reviewer names wrongly are left to "
                                 "their own rows no more often than the rest", **d4,
         "tickets": misread["tickets"], "reading": d4["misnamed"],
         "holds": le(d4["misnamed"], d4["other"])},
    ]


# ---------------------------------------------------------------------------
# The doubts, read by hand
# ---------------------------------------------------------------------------

# The development set's 38 sentences: these, and the rest `description`.
DEVELOPMENT_CODES = {**dict.fromkeys(("087ca5c0d8", "2b706b6875", "b24b00be3a"), "queue"),
                     **dict.fromkeys(("64d132e0dd", "7a7241e996", "b0c3c2504a", "dce4966685",
                                      "e668240c63"), "other")}
PROTOCOL = """Each sentence below says that a notice, the reviewer or a ticket may be wrong,
mistaken or odd. Read it with the sentences around it, and give it one code:
  queue        it doubts the queue a notice names, or the reviewer who names it;
  description  it doubts what the notice says of the base or of the ticket: which
               rule decides it, where the base sends it now, or its attributes;
  other        it doubts something else, such as a rule of the base, or only says
               that a ticket is unlike the others."""


def marks(read: Sequence[dict[str, Any]], development: bool) -> dict[str, dict[str, str]]:
    return {d["mark"]: d for r in read if r["development"] == development
            for rd in r["rounds"] for d in rd["doubts"]}


def hand_codes(read: Sequence[dict[str, Any]]) -> dict[str, str] | None:
    """Every sentence's code, or none while the held-out ones are not coded."""
    ours = {m: DEVELOPMENT_CODES.get(m, "description") for m in marks(read, True)}
    if not BY_HAND.exists():
        return None
    return ours | json.loads(BY_HAND.read_text())["codes"]


def coded(read: Sequence[dict[str, Any]], codes: dict[str, str]) -> bool:
    """Whether the codes are of these sentences, each once, and of no others."""
    want = set(marks(read, True)) | set(marks(read, False))
    return (set(codes) == want and set(codes.values()) <= set(HAND)
            and set(DEVELOPMENT_CODES) <= set(marks(read, True)))


def sheet(read: Sequence[dict[str, Any]]) -> str:
    """The held-out sentences in the order of their marks, which say nothing of the
    run each comes from."""
    found = marks(read, False)
    return "\n\n".join([PROTOCOL] + [f"{m}\n  sentence: {found[m]['sentence']}\n  around: "
                                     f"{found[m]['around']}" for m in sorted(found)])


def tabled(read: Sequence[dict[str, Any]], hand: dict[str, str] | None) -> dict[str, Any]:
    by = lambda what: {**{arm: {g: what(of(read, arm, g)) for g in plan.GROUPS}
                          | {"all": what(of(read, arm))} for arm in plan.ARMS}}
    return {"unlearnt": by(unlearnt), "last_ask": by(last_asks),
            "last_ask_by_group": {g: last_asks(of(read, group=g)) for g in plan.GROUPS},
            "spoken": {g: spoken(of(read, group=g), hand) for g in plan.GROUPS}
                      | {"all": spoken(read, hand)},
            "spoken_by_misnamed": {k: _split(read, k == "with") for k in ("with", "without")}}


def _split(read: Sequence[dict[str, Any]], held: bool) -> dict[str, int]:
    rounds = [rd for r in of(read, group="misread") for rd in r["rounds"]
              if bool(rd["misnamed"]) == held]
    return {"rounds": len(rounds), "doubt": sum(bool(rd["doubts"]) for rd in rounds),
            "changed": sum(rd["changed"] for rd in rounds)}


# ---------------------------------------------------------------------------
# The gates
# ---------------------------------------------------------------------------

def gates(read: Sequence[dict[str, Any]], stage: dict[str, Any],
          codes: dict[str, str] | None) -> list[dict[str, Any]]:
    """The first two are met by reading at all: `read_run` raises `Mismatch`
    otherwise."""
    same = True
    for r in read:
        if r["session"] == "smoke":
            continue
        m = stage["runs"][r["group"]][r["arm"]][int(r["who"])]
        rows = [e for e in r["changes"] if e["form"] == "row"]
        same &= (m["traffic"] == r["traffic"]
                 and m["changes"].get("made", 0) == len(r["changes"]) - len(rows)
                 and m["rows"].get("ask", 0) == len(rows) and m["asks"] == len(r["asks"]))
    again = rows_without(read, stage, range(plan.POLICIES), "end")
    out = [
        {"gate": 1, "what": "every run plays again to its record, each round and ask leaves the "
                            "recorded list, and no notice inside the window is forgotten",
         "passes": True},
        {"gate": 2, "what": "every point an ask loses is owed to a change of that ask",
         "passes": True},
        {"gate": 3, "what": "each run's traffic, asks, changes made and rows are score.json's",
         "passes": same},
        {"gate": 4, "what": "with the last ask in place, the signed rows are score.json's, policy "
                            "by policy",
         "passes": all(again[row]["won"] == stage["rows"][row]["won"] for row in plan.ROWS)}]
    if codes is not None:
        out.append({"gate": 5, "what": "the hand codes are of these sentences, each once",
                    "passes": coded(read, codes)})
    return out


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def record_of(gate: dict[str, Any], checked: list[dict[str, Any]], read: list[dict[str, Any]],
              stage: dict[str, Any], codes: dict[str, str]) -> dict[str, Any]:
    ours = [r for r in read if r["development"]]
    held = [r for r in read if not r["development"]]
    whole = [r for r in read if r["session"] != "smoke"]
    without = {k: rows_without(read, stage, range(plan.POLICIES), k)
               for k in ("traffic", "with_rows")}
    return {"_env": environment(), **C.jsonable({
        "plan": str(plan.PLAN), "signature": gate, "provenance": PROVENANCE,
        "source": {s: str(record_at(s)) for s in SESSIONS} | {"score": str(plan.SCORE_PATH),
                                                             "by_hand": str(BY_HAND)},
        "surface": "the traffic: each of the 134,400 points weighs its probability under "
                   "harness/domain.py's sampling distribution",
        "total": M.traffic().total,
        "development": {"sessions": ["smoke"], "policies": list(DEVELOPMENT)},
        "held_out": {"policies": list(HELD_OUT)},
        "constants": {k: str(v) for k, v in globals().items()
                      if re.fullmatch(r"[UED]\d_[A-Z]+", k)} | {"CLEAR": list(CLEAR)},
        "codebook": {"doubt": DOUBT.pattern, "quoted": QUOTED.pattern,
                     "changed": CHANGED.pattern, "hand": list(HAND)},
        "gates": checked,
        "expectation": clauses(held, without["traffic"], codes),
        "development_expectation": clauses(ours, rows_without(read, stage, DEVELOPMENT), codes),
        "rows_without_the_last_ask": without["traffic"],
        "rows_with_tickets_rows_instead": without["with_rows"],
        "tables": {"held_out": tabled(held, codes), "development": tabled(ours, codes),
                   "every_session": tabled(whole, codes)},
        "codes": codes, "runs": read,
    })}


def write_codes(source: str, read: Sequence[dict[str, Any]], gate: dict[str, Any]) -> None:
    """The held-out codes, one `mark code` a line, held to the sentences and kept
    once."""
    if BY_HAND.exists():
        sys.exit(f"\nREFUSED: {BY_HAND} exists. Nothing was written.\n")
    pairs = [line.split() for line in Path(source).read_text().splitlines()
             if line.strip()]
    codes = dict(pairs)
    if (len(codes) != len(pairs) or set(codes) != set(marks(read, False))
            or not set(codes.values()) <= set(HAND)):
        sys.exit("\nREFUSED: the codes are not of these sentences, each once. Nothing was "
                 "written.\n")
    BY_HAND.write_text(json.dumps({
        "_env": environment(), "plan": str(plan.PLAN), "signature": gate,
        "provenance": PROVENANCE, "protocol": PROTOCOL, "codes": dict(sorted(codes.items()))},
        indent=1, ensure_ascii=False, default=str) + "\n")
    print(f"-> {BY_HAND}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Why the model unlearns, what the last ask is worth, "
                                             "and whether it doubts the reviewer (POST-RUN, "
                                             "free).")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--dry-run", action="store_true",
                     help="run the gates over every run, print only whether each passed; writes "
                          "nothing")
    how.add_argument("--development", action="store_true",
                     help="print the clauses on the development set; writes nothing")
    how.add_argument("--sheet", action="store_true",
                     help="print the held-out doubts to be coded by hand; writes nothing")
    how.add_argument("--codes", metavar="FILE",
                     help=f"keep the hand codes of FILE in {BY_HAND}, once")
    args = ap.parse_args(argv)
    gate = plan.refuse_unsigned(f"model_drift/readings.py writes {RECORD}")
    stage = json.loads(plan.SCORE_PATH.read_text())
    try:
        read = read_all(developed() if args.development else None)
    except Mismatch as exc:
        sys.exit(f"\nREFUSED: {exc}. Nothing was written.\n")
    if args.development:
        ours = {m: DEVELOPMENT_CODES.get(m, "description") for m in marks(read, True)}
        for c in clauses(read, rows_without(read, stage, DEVELOPMENT), ours):
            print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}  "
                  f"{json.dumps(C.jsonable({k: v for k, v in c.items() if k != 'what'}))}")
        return 0
    if args.sheet:
        print(sheet(read))
        return 0
    if args.codes:
        write_codes(args.codes, read, gate)
        return 0
    codes = hand_codes(read)
    checked = gates(read, stage, codes)
    for g in checked:
        print(f"  gate {g['gate']}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
    if codes is None:
        print("  gate 5: the held-out doubts are not coded yet")
    if not all(g["passes"] for g in checked):
        sys.exit("\nREFUSED: a gate failed; nothing was written.\n")
    if args.dry_run:
        print("\ndry run: nothing written")
        return 0
    if codes is None:
        sys.exit(f"\nREFUSED: {BY_HAND} is missing; nothing was written.\n")
    kept = record_of(gate, checked, read, stage, codes)
    RECORD.write_text(json.dumps(st._rounded(kept), indent=1, default=str,
                                 ensure_ascii=False) + "\n")
    for c in kept["expectation"]:
        print(f"  {c['clause']}: {'holds' if c['holds'] else 'fails'}")
    print(f"\n-> {RECORD}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
