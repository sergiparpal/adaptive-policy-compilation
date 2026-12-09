"""
THE REVIEWERS of `PLAN_REVIEWER.md` §0: the pass's, the shuffled and the
compiled. **Not on the asker's path.** A reviewer is a function from a point to
a queue, as `nested/select.py` takes one, and this module builds each from what
it is handed: the rows of a session, the codes of a stand-in or of the truth,
the answers of a compile. It opens no record and names no source of the truth.

**A pass's reviewer, in run `tag`.** At the point of each ticket, the queue of
the answer the reviewer reads in that pass: the ticket's first valid answer in
re-ask order, valid as `plan.valid` says. A ticket with none abstains, and at an
abstaining ticket of the run's pool the reviewer names the queue keep decides
there, `nested.select.keep_queue`: a vote for the base as it stands. It holds
nothing at any other point, so a question it cannot answer stops the stage.

**The shuffled reviewers.** Handed each point's queue code and a run's askable
tickets, the pool cells' first arrivals, and a count `w`, shuffled reviewer `s`
holds the codes it was handed except at `w` askable tickets. Its stream,
`plan.shuffle_rng(tag, pass, s)`, first draws those tickets, `sample(askable,
w)` over the askable tickets sorted by point; then, at each in the order drawn,
`randrange(7)` names one of the seven other queues, counted in `ACTIONS`' order.

**The compiled reviewers.** Each of `PLAN_CORRECTIONS.md`'s five at-once asks
with no label, its first valid answer in re-ask order, installed by
`manual.compile.install` as that plan installed it. At each ticket it names the
queue its base decides at the ticket's case, through rung 2's `decide`; a ticket
where it decides none would abstain, as a pass's, and §0's figure 4 counted
none.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Sequence

from harness.domain import ACTIONS, Case

from manual import compile as MC
from nested import select as NS
from rung2.engine2 import Space

from . import plan

Reviewer = Callable[[int], str]
OTHERS = len(ACTIONS) - 1          # the queues a shuffled reviewer can name instead


# ---------------------------------------------------------------------------
# A session's answers
# ---------------------------------------------------------------------------

def answers_of(rows: Sequence[dict[str, Any]]) -> dict[int, str | None]:
    """At each ticket of a session, the queue of the answer the reviewer reads,
    or None where the ticket abstains."""
    out: dict[int, str | None] = {}
    for r in sorted(rows, key=lambda r: (r["reask"], r["position"])):
        t = r["ticket"]
        out.setdefault(t, None)
        if out[t] is None and plan.valid(r.get("failure"), r.get("payload"),
                                         r.get("served_by")):
            out[t] = r["payload"]["action"]
    return out


def points_of(tickets: Sequence[int], cases: Sequence[Case], space: Space,
              point_of: Callable[[Case, Space], int]) -> dict[int, int]:
    """Each ticket's point of the space."""
    return {t: point_of(cases[t], space) for t in tickets}


def beliefs(b: Any, pool: Any, cell_of: Sequence[int], answers: dict[int, str | None],
            point: dict[int, int]) -> tuple[dict[int, str], list[int]]:
    """A run's reviewer from a session's answers: the queue it names at each
    point it can be asked, and the run's pool points whose ticket abstains."""
    in_pool = set(pool.tickets)
    out: dict[int, str] = {}
    abstaining: list[int] = []
    for t, q in answers.items():
        x = point[t]
        if q is not None:
            if q not in ACTIONS:
                raise ValueError(f"ticket {t}: {q!r} is no queue")
            out[x] = q
        elif x in in_pool:
            out[x] = NS.keep_queue(b, cell_of[x])
            abstaining.append(x)
    return out, sorted(abstaining)


def reviewer(held: dict[int, str]) -> Reviewer:
    """A function from a point to the queue held there; a point it holds
    nothing at raises."""
    return held.__getitem__


def askable(pool: Any) -> list[int]:
    """The pool cells' first arrivals, by point: the only tickets the chosen
    selector asks."""
    return sorted(set(pool.ticket_of.values()))


def wrong_at(held: dict[int, str], codes: bytes, points: Sequence[int]) -> int:
    """How many of `points` a reviewer names another queue at than the codes."""
    return sum(1 for x in points if held[x] != ACTIONS[codes[x]])


# ---------------------------------------------------------------------------
# The shuffled reviewers
# ---------------------------------------------------------------------------

def shuffled(codes: bytes, askable_points: Sequence[int], wrong: int,
             rng: random.Random) -> bytes:
    """The codes, except at `wrong` askable tickets drawn by `rng`, where each
    names one of the seven other queues, also drawn."""
    points = sorted(askable_points)
    if not 0 <= wrong <= len(points):
        raise ValueError(f"{wrong} errors among {len(points)} askable tickets")
    if any(codes[x] >= len(ACTIONS) for x in points):
        raise ValueError("a shuffled reviewer is handed a queue at every askable ticket")
    out = bytearray(codes)
    for x in rng.sample(points, wrong):
        k = rng.randrange(OTHERS)
        out[x] = k if k < codes[x] else k + 1
    return bytes(out)


def shuffled_reviewers(tag: str, session: str, codes: bytes, askable_points: Sequence[int],
                       wrong: int) -> list[bytes]:
    """The `plan.SHUFFLED` shuffled reviewers of a run, at a pass's count."""
    return [shuffled(codes, askable_points, wrong, plan.shuffle_rng(tag, session, s))
            for s in range(plan.SHUFFLED)]


def from_codes(held: bytes) -> Reviewer:
    return lambda x: ACTIONS[held[x]]


# ---------------------------------------------------------------------------
# The compiled reviewers
# ---------------------------------------------------------------------------

def compiled_answers(record: dict[str, Any]) -> list[dict[str, Any]]:
    """`PLAN_CORRECTIONS.md`'s at-once asks of a session: each ask's first valid
    answer in re-ask order, by checkpoint and ask, as `corrections/score.py`'s
    `at_once` reads them."""
    chosen: dict[tuple[int, int], dict[str, Any]] = {}
    for r in sorted(record["rows"], key=lambda r: (r["reask"], r["position"])):
        if r["valid"] and (r["checkpoint"], r["k"]) not in chosen:
            chosen[(r["checkpoint"], r["k"])] = r
    return [chosen[k] for k in sorted(chosen)]


def compiled_base(payload: Any, space: Space) -> MC.Installed:
    """An at-once answer installed as `PLAN_CORRECTIONS.md` installed it."""
    raw, why = MC.rules_of(payload)
    if why:
        raise ValueError(f"an at-once answer without a base: {why}")
    return MC.install(raw, space)


def compiled_queues(inst: MC.Installed, tickets: Sequence[int], cases: Sequence[Case]
                    ) -> dict[int, str | None]:
    """At each ticket, the queue the compiled base decides at its case, or None
    where it decides none."""
    out: dict[int, str | None] = {}
    for t in tickets:
        kind, rule, _ = inst.engine.decide(cases[t])
        out[t] = rule.action if kind == "ACTION" else None
    return out
