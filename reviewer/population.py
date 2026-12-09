"""
The design of `PLAN_REVIEWER.md`: its tickets, its asks and its sessions. **On
the asker's path**, and it opens no record.

  - **The tickets** are every distinct arrival of the corpus, 1,743, each named
    by its first arrival and asked at that arrival's case, in order of first
    arrival (§2.3).
  - **A pass** asks every ticket once, in its own order: a shuffle of the
    sorted ids at `plan.order_rng(pass)` (§2.4).
  - **The smoke run** asks `plan.SMOKE`'s eight tickets, in the order drawn
    (§2.6). They were drawn from the arrivals in no run's pool, which this
    module does not read: `RV-g3` draws them again from the pools.
  - **A re-ask** is not in the design. A session asks again, after its asks,
    each ticket whose answer was not valid (`reviewer/ask.py`).

NOTHING HERE READS A LABEL (§0, *Which side had the labels*). A case is the
corpus's, which carries the ticket's attributes and nothing else.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any

from harness.domain import Case, generate_corpus

from . import plan, prompts


@dataclass
class Design:
    tickets: tuple[int, ...]           # by first arrival
    asks: dict[str, prompts.Ask]       # the first ask of every ticket, by id
    sessions: dict[str, list[str]]     # each session's first asks, in order

    def summary(self) -> dict[str, Any]:
        """What Stage A's record carries, and what `reviewer/ask.py` checks a
        rebuilt design against before it spends."""
        return {"tickets": list(self.tickets),
                "asks": {i: {"ticket": a.ticket, "digest": a.digest}
                         for i, a in sorted(self.asks.items())},
                "sessions": self.sessions}


@lru_cache(maxsize=None)
def corpus() -> tuple[Case, ...]:
    return tuple(generate_corpus(plan.N, seed=plan.SEED))


def tickets_of(cases: tuple[Case, ...]) -> tuple[int, ...]:
    """The first arrival of every distinct ticket, in order of first arrival."""
    first: dict[tuple, int] = {}
    for i, c in enumerate(cases):
        first.setdefault(c.key(), i)
    return tuple(sorted(first.values()))


def first_ids(tickets: tuple[int, ...]) -> list[str]:
    return [prompts.ask_id(t) for t in tickets]


def sessions_for(tickets: tuple[int, ...]) -> dict[str, list[str]]:
    """§2.4 and §2.6: the smoke run's tickets in the order drawn, and each
    pass's order."""
    out = {"smoke": [prompts.ask_id(t) for t in plan.SMOKE]}
    for session in plan.PASSES:
        order = sorted(first_ids(tickets))
        plan.order_rng(session).shuffle(order)
        out[session] = order
    return out


@lru_cache(maxsize=None)
def build() -> Design:
    cases = corpus()
    tickets = tickets_of(cases)
    asks = {a.id: a for a in (prompts.ask(t, cases[t]) for t in tickets)}
    return Design(tickets=tickets, asks=asks, sessions=sessions_for(tickets))
