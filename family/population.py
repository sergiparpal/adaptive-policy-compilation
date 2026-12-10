"""
The design of `PLAN_FAMILY.md`: its asks and its sessions. **On the askers'
path**, and it opens no record of answers.

THE POPULATIONS ARE THE CLOSED PLANS', rebuilt by their own code (§0):
  - **first match**: `first_match.population.build()`, which rebuilds
    `PLAN_QUEUE_ALONE.md`'s design from `PLAN_MANUAL.md`'s loop records. Its
    plain arm's 171 prompts at level 3 serve the 320 decisions; each is asked
    here in arms `q` and `r`, of both models;
  - **the compile**: five asks a level, at levels 0 to 3, of both models;
  - **the reviewer**: `reviewer.population.build()`, the 1,743 distinct
    arrivals, each at its first arrival's case, of both models.

THE SESSIONS (§1, §2.4, §2.8). Each asks every prompt of its kind once, of both
models, in one order: the sorted ids shuffled by `plan.order_rng(session)`. The
smoke run asks, of each model, first match's two arms at `plan.SMOKE_FM`'s
tickets, the compile at `plan.SMOKE_COMPILE` and the reviewer at
`plan.SMOKE_RV`'s, in one order shuffled the same way. **A re-ask is not in the
design**: a session asks again, after its asks, each reviewer ticket whose answer
was not valid (`family/ask.py`).

NOTHING HERE READS A LABEL. `first_match.population` builds on
`apply.population`, which reads each loop row's `correct` to keep each rule's
counts, as the loop did; nothing this module returns carries a truth or the
loop's answer. Stage C joins those itself.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any

from first_match import population as fm_pop
from first_match import prompts as fm_prompts
from reviewer import population as rv_pop

from . import plan, prompts


@dataclass
class Design:
    fm: fm_pop.Design                  # first match's, rebuilt by its code
    rv: rv_pop.Design                  # the reviewer's, rebuilt by its code
    asks: dict[str, prompts.Ask]       # every first ask, by id
    sessions: dict[str, list[str]]     # each session's first asks, in order
    digests: dict[str, str]            # every first ask's digest, computed once

    @property
    def decisions(self) -> dict[str, Any]:
        """Level 3's 320 decisions, first match's."""
        return self.fm.decisions

    def serves(self, a: prompts.Ask) -> list[str]:
        """The decisions a first-match prompt serves: its plain prompt's."""
        return list(self.fm.serves[fm_prompts.ask_id(fm_prompts.PLAIN, a.ticket)])

    def of(self, model: str | None = None, lane: str | None = None) -> list[prompts.Ask]:
        return [a for a in self.asks.values()
                if (model is None or a.model == model) and (lane is None or a.lane == lane)]

    def summary(self) -> dict[str, Any]:
        """What Stage A's record carries, and what `family/ask.py` checks a
        rebuilt design against before it spends."""
        return {"asks": {i: {"model": a.model, "lane": a.lane, "prompt": a.prompt,
                             "level": a.level, "ticket": a.ticket, "k": a.k,
                             "digest": self.digests[i]}
                         for i, a in sorted(self.asks.items())},
                "sessions": self.sessions}


def fm_tickets(fm: fm_pop.Design) -> list[tuple[int, Any]]:
    """First match's 171 tickets with their cases, by ticket."""
    return sorted(((a.ticket, a.case) for a in fm.asks_of(fm_prompts.PLAIN)),
                  key=lambda tc: tc[0])


def every_ask(fm: fm_pop.Design, rv: rv_pop.Design) -> dict[str, prompts.Ask]:
    asks: list[prompts.Ask] = []
    cases = rv_pop.corpus()
    for model in plan.KEYS:
        for lane in plan.FM_ARMS:
            asks += [prompts.fm_ask(model, lane, t, c) for t, c in fm_tickets(fm)]
        asks += [prompts.compile_ask(model, lv, k) for lv in plan.COMPILE_LEVELS
                 for k in range(1, plan.COMPILE_ASKS + 1)]
        asks += [prompts.rv_ask(model, t, cases[t]) for t in rv.tickets]
    return {a.id: a for a in asks}


def smoke_ids() -> list[str]:
    """§2.8's nine asks a model, before their order is drawn."""
    out = []
    for model in plan.KEYS:
        for lane in plan.FM_ARMS:
            out += [prompts.ask_id(model, prompts.prompt_id(lane, ticket=t))
                    for t in plan.SMOKE_FM]
        out.append(prompts.ask_id(model, prompts.compile_prompt(*plan.SMOKE_COMPILE)))
        out += [prompts.ask_id(model, prompts.prompt_id("rv", ticket=t)) for t in plan.SMOKE_RV]
    return out


def sessions_for(asks: dict[str, prompts.Ask]) -> dict[str, list[str]]:
    """§1's six sessions: each a shuffle of its sorted ids at its own stream."""
    out: dict[str, list[str]] = {}
    for session in plan.SESSIONS:
        if session == "smoke":
            order = sorted(smoke_ids())
        else:
            kind = plan.KIND_OF_SESSION[session]
            order = sorted(i for i, a in asks.items() if a.kind == kind)
        plan.order_rng(session).shuffle(order)
        out[session] = order
    return out


@lru_cache(maxsize=None)
def build() -> Design:
    """The whole design. Cached, as the closed ones are."""
    fm, rv = fm_pop.build(), rv_pop.build()
    asks = every_ask(fm, rv)
    return Design(fm=fm, rv=rv, asks=asks, sessions=sessions_for(asks),
                  digests={i: a.digest for i, a in asks.items()})
