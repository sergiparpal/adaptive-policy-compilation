"""
The list an answer gives, its rows, the pick among a run's answers, and the tree
(`PLAN_REWRITE.md` §3). Nothing here reads a truth: the pick reads the run's own
log, and the tree what a list decides.

**An answer is read rule by rule, as rung 2 validates one.** A rule it refuses is
left out and counted, and so is one that holds no ticket: `severity lte 1` with
`severity gte 3`, say. Rung 2 would take such a rule, and it would never decide.

**The pick reads the answer as written**, before its rows, and all of it. A rule
that fixes a ticket's eight attributes is the answer's as much as any other.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Any, Iterable, NamedTuple, Sequence

from edit import material as M
from edit.lists import Decided, Rule, Rules, box_of, case_of, from_answer, queue_at
from manual import compile as C
from model_drift.loop import Memory
from rung2.engine2 import RuleValidationError, validate_conditions
from students import tree as ST

from . import plan


# ---------------------------------------------------------------------------
# An answer
# ---------------------------------------------------------------------------

class Answer(NamedTuple):
    rules: Rules                   # those that can be installed, in the answer's order
    refused: tuple[tuple[int, str], ...]   # the others: their place, and why
    why: str | None                # what makes the answer of no use, or None


def read(payload: Any) -> Answer:
    raw, why = C.rules_of(payload)
    if why:
        return Answer((), (), why)
    rules, refused = [], []
    for i, x in enumerate(raw):
        try:
            got = validate_conditions(x if isinstance(x, dict) else {}, case=None)
        except RuleValidationError as exc:
            refused.append((i, str(exc)))
            continue
        except TypeError:          # an operator that is itself a list, say
            refused.append((i, "una condicion que no se puede leer"))
            continue
        rule = Rule(box_of(got.conditions), got.action)
        if all(rule.box):
            rules.append(rule)
        else:
            refused.append((i, "no casa ningun ticket"))
    return Answer(tuple(rules), tuple(refused),
                  None if rules else f"ninguna de sus {len(raw)} reglas se puede instalar")


def with_rows(rules: Rules, told: Iterable[tuple[Any, str]]) -> tuple[Rules, int]:
    """The list with a row on top for each noticed ticket it does not send where
    the reviewer said; and how many that took."""
    pts, d = M.points(), M.points().decide(rules)
    rows = tuple(Rule(t, q) for t, q in told if queue_at(d, pts.mask(t)) != q)
    return rows + tuple(rules), len(rows)


# ---------------------------------------------------------------------------
# The pick
# ---------------------------------------------------------------------------

def by_the_log(log: Memory, rules: Rules) -> int:
    """How well a list agrees with a run's log: both weights are whole numbers."""
    got = log.reads(M.points().decide(rules))
    return int(got.passes + plan.AT_DECIDED * got.decided + plan.AT_UNDECIDED * got.undecided)


def picked(scores: Sequence[int]) -> int:
    """The place of the highest; of equals, the first."""
    return max(range(len(scores)), key=lambda i: (scores[i], -i))


# ---------------------------------------------------------------------------
# The tree
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def cases() -> tuple[Any, ...]:
    return tuple(case_of(t) for t in M.arrivals())


def decisions(d: Decided) -> list[str | None]:
    """The queue a list sends each arrival to."""
    pts = M.points()
    return [queue_at(d, pts.mask(t)) for t in M.arrivals()]


def tree(queues: Sequence[str | None]) -> Rules:
    """`students/tree.py`'s, fitted to the arrivals that have a queue here."""
    seen = [(c, q) for c, q in zip(cases(), queues, strict=True) if q is not None]
    got, _ = from_answer(ST.rules(ST.fit(*map(list, zip(*seen))).tree), M.points().space)
    return got


def tree_of(rules: Rules, told: Iterable[tuple[Any, str]]) -> tuple[Rules, int]:
    """§0's `tree`: a list written again from its own decisions at the arrivals,
    with the rows for what the run heard."""
    return with_rows(tree(decisions(M.points().decide(rules))), told)
