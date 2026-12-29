"""
Where every run of `PLAN_GROWN.md` starts, what it hears and what it is scored
against. This module reads the hidden policy, and hands the loop none of it: a run
gets its list and `edit/editor.py`'s channel, the arrivals with the queue the
reviewer names at each and whether a wrong decision there is reported.

**A list has a name**, `<plan>/<arm>_r<run>`, which is where its loop's record is:
`corrections/l_r1` is `results_corrections/loop_l_r1.json`.

**A grown list is the loop's last base in an order** (§3). The base is read off the
record: its rules, containment, and the edges its engine accepted. `GL-g1` holds
the list to that base as rung 2's engine, rebuilt from the same record, decides it.

**A copy is `model_edit/material.py`'s `damaged`**, called on the hidden policy
under this plan's seed. `plan.COPY_DRAWS` says which draw matched, and `GL-g1`
draws from the first again.

**No repair runs here.** What §1 counts is read of the untouched lists.
"""

from __future__ import annotations

import hashlib
import heapq
import json
import statistics
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from typing import Any, Iterable, NamedTuple, Sequence

from drift.material import Truth, agreed
from edit import material as M
from edit import runs as ER
from edit.editor import Channel
from edit.lists import (CROSS, INSIDE, QUEUE, Box, Decided, Rule, Rules, box_of, queue_at,
                        relation, values)
from harness.dsl import Condition
from model_edit import material as MM
from model_edit.loop import list_sha

from . import plan

RAREST, KEYWORD = "ONCALL_ESCALATION", "SECURITY_INCIDENT"


# ---------------------------------------------------------------------------
# A loop's last base, and the list made of it
# ---------------------------------------------------------------------------

def path_of(who: str) -> Path:
    """The record a list is taken from. The loops before the authority channel
    named theirs by the arrivals."""
    loop, run = who.split("/")
    out = Path(f"results_{loop}")
    new = out / f"loop_{run}.json"
    return new if new.exists() else out / f"run_n2000_{run}.json"


def record_of(who: str) -> dict[str, Any]:
    return json.loads(path_of(who).read_text())


class Base(NamedTuple):
    rules: Rules                   # in the order they were born
    above: tuple[frozenset[int], ...]      # for each rule, those that beat it


def base_of(record: dict[str, Any]) -> Base:
    rules = tuple(Rule(box_of([Condition(**c) for c in r["conditions"]]), r["action"])
                  for r in record["rules"])
    above = [{i for i, a in enumerate(rules) if i != j and relation(a.box, b.box) == INSIDE}
             for j, b in enumerate(rules)]
    at = {r["rule_id"]: i for i, r in enumerate(record["rules"])}
    for winner, loser, said in record["edge_log"]:
        if said == "ok" and winner in at and loser in at:
            i, j = at[winner], at[loser]
            if relation(rules[i].box, rules[j].box) == CROSS:
                above[j].add(i)
    return Base(rules, tuple(map(frozenset, above)))


def in_order(b: Base, newest_first: bool = False) -> Rules:
    """Again and again the oldest rule that no untaken rule beats; or the newest,
    which §1 says changes no share."""
    key = (lambda i: -i) if newest_first else (lambda i: i)
    waits = [len(a) for a in b.above]
    ready = [key(i) for i, n in enumerate(waits) if not n]
    heapq.heapify(ready)
    out: list[int] = []
    while ready:
        i = abs(heapq.heappop(ready))
        out.append(i)
        for j, a in enumerate(b.above):
            if i in a:
                waits[j] -= 1
                if not waits[j]:
                    heapq.heappush(ready, key(j))
    if len(out) != len(b.rules):
        raise ValueError("the base's rules beat each other in a cycle")
    return tuple(b.rules[i] for i in out)


def without_the_idle(rules: Rules) -> Rules:
    """The rules that are first at some point."""
    pts, taken, out = M.points(), 0, []
    for r in rules:
        m = pts.mask(r.box)
        if m & ~taken:
            out.append(r)
            taken |= m
    return tuple(out)


@lru_cache(maxsize=None)
def grown(who: str) -> Rules:
    return without_the_idle(in_order(base_of(record_of(who))))


# ---------------------------------------------------------------------------
# Its copy
# ---------------------------------------------------------------------------

def right(rules: Rules) -> int:
    """What a list decides right, in the traffic's units."""
    return M.traffic().of(agreed(M.points().decide(rules).by_queue, M.hidden().truth))


@lru_cache(maxsize=None)
def copy(who: str, i: int | None = None) -> M.Base:
    """The hidden policy with six damages, the draw that matched `who`'s list or
    the `i`-th."""
    i = plan.COPY_DRAWS[who] if i is None else i
    return MM.damaged(M.hidden(), f"{who}/{i}", plan.DAMAGES, plan.DAMAGE_SEED)


def matches(who: str, i: int) -> bool:
    return (F(abs(right(copy(who, i).rules) - right(grown(who))), M.traffic().total)
            <= plan.WITHIN)


def first_match(who: str) -> int:
    i = 0
    while not matches(who, i):
        i += 1
    return i


# ---------------------------------------------------------------------------
# What a run is played on
# ---------------------------------------------------------------------------

def draws_of(who: str) -> tuple[int, int]:
    """The two draws of the channel that the run's own number leaves."""
    a, b = (k for k in plan.RUNS if k != int(who[-1]))
    return a, b


class Field(NamedTuple):
    who: str
    group: str
    draw: int
    rules: Rules                   # the untouched list
    channel: Channel               # what the run hears
    truth: Truth                   # the policy every list is scored against


def heard_by(k: int) -> Channel:
    """The arrivals, with the hidden policy's queue at each, under draw `k`."""
    return M.channel(M.labels(M.hidden()), k)


@lru_cache(maxsize=None)
def field(who: str, group: str, draw: int) -> Field:
    if group not in plan.GROUPS:
        raise ValueError(f"no group {group!r}: {plan.GROUPS}")
    rules = grown(who) if group == "grown" else copy(who).rules
    return Field(who, group, draw, rules, heard_by(draw), M.hidden().truth)


@lru_cache(maxsize=None)
def smoke_fields() -> tuple[Field, Field]:
    """§8's two bases, neither of them this plan's: the last base of a loop the
    rehearsal had, and the first copy that `PLAN_MODEL_EDIT.md` repaired."""
    who, k = plan.SMOKE_LIST
    job = next(j for j in MM.jobs_of("tens_project") if j.who == plan.SMOKE_COPY)
    return (Field(plan.SMOKE_COPY, "copies", job.draw, job.rules, job.channel, M.hidden().truth),
            Field(who, "grown", k, grown(who), heard_by(k), M.hidden().truth))


@dataclass(frozen=True)
class Job:
    """One run of the model."""
    session: str
    field: Field
    most: int                      # the notices the model hears

    @property
    def name(self) -> str:
        return f"{self.field.group} {self.field.who} r{self.field.draw}"

    def header(self) -> dict[str, Any]:
        """What a partial file must hold to be resumed by this run."""
        f = self.field
        return {"plan": str(plan.PLAN), "session": self.session, "group": f.group,
                "arm": plan.MODEL_ARM, "who": f.who, "draw": f.draw, "size": plan.SIZE,
                "most": self.most, "asks": plan.ASKS, "window": plan.WINDOW,
                "model": plan.MODEL, "provider": plan.PROVIDER, "settings": plan.settings(),
                "list_sha": list_sha(f.rules), "says_sha": M.sha(list(f.channel.says))}

    def partial(self) -> Path:
        f = self.field
        return plan.partial_path(self.session, f.group, f.who, f.draw)


def jobs_of(session: str) -> list[Job]:
    """The runs of the smoke run or of a session: list by list and draw by draw."""
    if session == "smoke":
        return [Job(session, f, plan.SMOKE_NOTICES) for f in smoke_fields()]
    plan.session_path(session)
    return [Job(session, field(w, session, k), plan.NOTICES)
            for w in plan.LISTS for k in draws_of(w)]


# ---------------------------------------------------------------------------
# §7's digests
# ---------------------------------------------------------------------------

def written(rules: Rules) -> list[Any]:
    """A rule is the attributes it limits, each with the values it allows, and
    then its queue."""
    return [[*values(r.box), r.queue] for r in rules]


def digests() -> dict[str, str]:
    return {
        "records": M.sha([[w, hashlib.sha256(path_of(w).read_bytes()).hexdigest()[:16]]
                          for w in plan.LISTS]),
        "grown": M.sha([[w, written(grown(w))] for w in plan.LISTS]),
        "copies": M.sha([[w, plan.COPY_DRAWS[w], written(copy(w).rules)] for w in plan.LISTS])}


# ---------------------------------------------------------------------------
# §1's counts, of the untouched lists
# ---------------------------------------------------------------------------

def share(m: int) -> F:
    return F(M.traffic().of(m), M.traffic().total)


def every_base() -> list[str]:
    return [f"{arm}r{k}" for arm in plan.LOOPS for k in plan.RUNS]


class Shape(NamedTuple):
    """What a list looks like beside the policy, untouched."""
    rules: int
    right: F                       # by traffic
    space: F                       # and over the space
    own: int                       # the policy's rules it holds as they are
    err: int                       # rules that err somewhere
    mostly: F                      # of its rules that decide anything, those right
                                   # more often than wrong
    wronged: int                   # rules of the policy wronged somewhere
    behind: F                      # rules that err behind one of those, by traffic
    inside: F                      # of the wrong, what a rule holds by containment
    recall: dict[str, F]
    wrong: int                     # the points, as a mask
    wrong_arrivals: int
    noticed: dict[int, list[tuple[int, Box, str]]]       # by draw: arrival, ticket, queue
    first_ten: dict[int, tuple[int, int, int]]


def first_at(d: Decided, bit: int) -> int | None:
    """The rule that decides a point."""
    return next((i for i, u in enumerate(d.unbeaten) if u & bit), None)


def noticed(rules: Rules, channel: Channel) -> list[tuple[int, Box, str]]:
    """The tickets that would draw a notice if nothing were changed, each at the
    first arrival that does."""
    pts, d, out = M.points(), M.points().decide(rules), {}
    for j, t in enumerate(channel.arrivals):
        if t not in out and channel.notice(j, queue_at(d, pts.mask(t))):
            out[t] = (j, t, channel.says[j])
    return list(out.values())


def shape(rules: Rules, draws: Sequence[int]) -> Shape:
    pts, t, truth, pol = M.points(), M.traffic(), M.hidden().truth, M.hidden().rules
    d, p = pts.decide(rules), pts.decide(pol)
    good = agreed(d.by_queue, truth)
    wrong = pts.all & ~good
    err = mostly = held_inside = 0
    behind: dict[int, list[int]] = {}
    for r, u in zip(rules, d.unbeaten):
        bad = u & wrong
        err += bool(bad)
        mostly += t.of(u & good) > t.of(bad)
        for i, (h, m) in enumerate(zip(pol, p.unbeaten)):
            if bad & m:
                x = t.of(bad & m)
                behind.setdefault(i, []).append(x)
                if r.box == h.box or relation(r.box, h.box) == INSIDE:
                    held_inside += x
    lost = sum(map(sum, behind.values()))
    channels = {k: heard_by(k) for k in draws}
    says = channels[draws[0]].says
    seen = {k: noticed(rules, c) for k, c in channels.items()}
    ten = {}
    for k, tickets in seen.items():
        bits = [pts.mask(x) for _, x, _ in tickets[:plan.SIZE]]
        of_policy = Counter(first_at(p, b) for b in bits)
        ten[k] = (len(of_policy), len({first_at(d, b) for b in bits}),
                  sum(n == 1 for n in of_policy.values()))
    return Shape(
        len(rules), share(good), F(good.bit_count(), pts.n), len(set(rules) & set(pol)),
        err, F(mostly, sum(map(bool, d.unbeaten))), len(behind),
        F(sum(sum(xs) * len(xs) for xs in behind.values()), lost), F(held_inside, t.of(wrong)),
        {q: F(t.of(good & truth[QUEUE[q]]), t.of(truth[QUEUE[q]])) for q in (RAREST, KEYWORD)},
        wrong,
        sum(queue_at(d, pts.mask(x)) != q for x, q in zip(M.arrivals(), says)), seen, ten)


def as_queues(unbeaten: Iterable[tuple[str, int]]) -> tuple[tuple[int, ...], int]:
    """What rung 2's engine decides, by queue, of the points where each rule stands
    unbeaten; and what it leaves in conflict."""
    stands = [0] * len(QUEUE)
    for queue, m in unbeaten:
        stands[QUEUE[queue]] |= m
    once = twice = 0
    for m in stands:
        twice |= once & m
        once |= m
    return tuple(m & ~twice for m in stands), twice


class Engine(NamedTuple):
    """A loop's last base as rung 2's engine decides it, rebuilt from its record;
    and for arm K, as that arm's own engine does."""
    by_queue: tuple[int, ...]
    conflict: int
    own: tuple[int, ...] | None


def engine_of(who: str) -> Engine:
    from blind import rows as brows
    from edges import rebuild as erb
    from manual import instrument as I
    from ranked import engine as RE

    record = record_of(who)
    engine = erb.rebuild(record, list(I.corpus()), I.space(), only=set()).engine
    queue = {r.rule_id: r.action for r in engine.rules}
    stand = [(queue[x], m) for x, m in brows.undefeated_masks(engine).items()]
    by_queue, conflict = as_queues(stand)
    if not who.startswith(plan.OF_LOOP["K"]):
        return Engine(by_queue, conflict, None)
    left, own = conflict, list(by_queue)
    for q in RE.tally_of(record).ranking:
        mine = left & sum_of(m for x, m in stand if x == q)
        own[QUEUE[q]] |= mine
        left &= ~mine
    return Engine(by_queue, conflict, tuple(own))


def sum_of(masks: Iterable[int]) -> int:
    out = 0
    for m in masks:
        out |= m
    return out


class Counted(NamedTuple):
    """One list of the plan and its copy, counted."""
    who: str
    born: int                      # the loop's rules
    kept: bool                     # the list decides all its base decided, alike
    backwards: bool                # and the newest first gives the same share
    draw: int                      # the copy's, drawn again from the first
    engine: Engine
    grown: Shape
    copy: Shape


def count(who: str) -> Counted:
    pts, rules, b = M.points(), grown(who), base_of(record_of(who))
    e, d = engine_of(who), pts.decide(rules)
    kept = (not d.conflict and all(not was & ~now for was, now in zip(e.by_queue, d.by_queue))
            and not d.unmatched & ~(pts.all & ~sum_of(e.by_queue) & ~e.conflict))
    back = without_the_idle(in_order(b, newest_first=True))
    ks = draws_of(who)
    return Counted(who, len(b.rules), kept, right(back) == right(rules), first_match(who), e,
                   shape(rules, ks), shape(copy(who).rules, ks))


def share_of_base(who: str) -> tuple[str, F, int]:
    """For §2.1's rule: a base's share right once it is a list; and the most tickets
    a run on it would notice under one draw."""
    rules = grown(who)
    return (who, F(right(rules), M.traffic().total),
            max(len(noticed(rules, heard_by(k))) for k in plan.RUNS))


def num(x: Any, places: int) -> str:
    """As the plan prints it: a whole number bare, the rest to its places."""
    return str(int(x)) if x == int(x) else format(float(x), f".{places}f")


def row(xs: Iterable[Any], places: int = 4) -> str:
    return " · ".join(num(x, places) for x in xs)


def three(xs: Sequence[Any], places: int = 3) -> str:
    return row((min(xs), statistics.median(xs), max(xs)), places)


def loop_of(who: str) -> str:
    return next(name for name, arms in plan.OF_LOOP.items() if who.startswith(arms))


def overlaps(some: Sequence[tuple[str, int]]) -> tuple[F, F, F]:
    """Of what either of two lists gets wrong, the share that both do: the medians
    of the pairs one loop grew, of the rest, and what chance would give."""
    t = M.traffic()
    same, other, chance = [], [], []
    for (a, x), (b, y) in combinations(some, 2):
        (same if loop_of(a) == loop_of(b) else other).append(F(t.of(x & y), t.of(x | y)))
        p, q = share(x), share(y)
        chance.append(p * q / (p + q - p * q))
    return tuple(map(statistics.median, (same, other, chance)))


def counted(some: Sequence[Counted], bases: Sequence[tuple[str, F, int]]) -> dict[str, Any]:
    """§1's counts and §0's of the lists, in `plan.COUNTED`'s form."""
    both = lambda f, how: f"{how([f(c.grown) for c in some])} | {how([f(c.copy) for c in some])}"
    ten = lambda i: " | ".join(
        row(statistics.quantiles([x[i] for c in some for x in getattr(c, g).first_ten.values()],
                                 n=4), 2) for g in ("grown", "copy"))
    seen = {g: [x for c in some for x in getattr(c, g).noticed.values()] for g in ("grown", "copy")}
    of = lambda q: [sum(x == q for *_, x in s) for s in seen["grown"]]
    lists = {}
    for c in some:
        rung2 = agreed(c.engine.by_queue, M.hidden().truth)
        tickets = lambda s: row(len(s.noticed[k]) for k in draws_of(c.who))
        lists[c.who] = " | ".join((
            str(c.born), num(share(rung2), 4), num(share(c.engine.conflict), 4),
            str(c.grown.rules), num(c.grown.right, 4), str(c.grown.wrong_arrivals),
            tickets(c.grown), " · ".join(f"r{k}" for k in draws_of(c.who)),
            num(c.copy.right, 4), str(c.copy.rules), tickets(c.copy)))
    own = [c for c in some if c.engine.own]
    alike = [share(agreed(c.engine.own, M.points().decide(grown(c.who)).by_queue)
                   | M.points().decide(grown(c.who)).unmatched) for c in own]
    low, high = plan.BETWEEN
    below = [s for _, s, _ in bases if s < low]
    above = [(s, n) for _, s, n in bases if s > high]
    idle = [c.born - c.grown.rules for c in some]
    better = [1 - F(c.grown.wrong_arrivals, plan.N) - c.grown.right for c in some]
    wrong = {g: overlaps([(c.who, getattr(c, g).wrong) for c in some]) for g in ("grown", "copy")}
    return {
        "lists": lists,
        "beside": {
            "rules": both(lambda s: s.rules, lambda x: three(x, 1)),
            "decided right, by traffic": both(lambda s: s.right, lambda x: three(x, 4)),
            "decided right, over the space": both(lambda s: s.space, lambda x: three(x, 4)),
            "the policy's own rules, as they are, of 29": both(lambda s: s.own, three),
            "rules that err somewhere": both(lambda s: s.err, lambda x: three(x, 1)),
            "rules of the policy wronged somewhere, of 29":
                both(lambda s: s.wronged, lambda x: three(x, 1)),
            "rules that err behind one of those, weighed by traffic":
                both(lambda s: s.behind, lambda x: three(x, 1)),
            "share of the wrong that a rule holds by lying inside the policy's":
                both(lambda s: s.inside, three),
            "`ONCALL_ESCALATION` recalled, by traffic": both(lambda s: s.recall[RAREST], three),
            "`SECURITY_INCIDENT` recalled, by traffic": both(lambda s: s.recall[KEYWORD], three)},
        "first ten": {
            "rules of the policy behind them": ten(0),
            "rules of the list behind them": ten(1),
            "rules of the policy met by a single ticket": ten(2)},
        "said": {
            "the tenth ticket, arrivals": " | ".join(
                row((min(at), max(at))) for g in ("grown", "copy")
                for at in ([s[plan.SIZE - 1][0] for s in seen[g]],)),
            "tickets noticed of the rarest queue, and of SECURITY_INCIDENT":
                f"{three(of(RAREST))} | {row((min(of(KEYWORD)), max(of(KEYWORD))))}",
            "runs that would notice more than 200": " | ".join(
                str(sum(len(s) > plan.NOTICES for s in seen[g])) for g in ("grown", "copy")),
            "rules right more often than wrong, least and median": both(
                lambda s: s.mostly, lambda x: row((min(x), statistics.median(x)), 3)),
            "rules that err somewhere, of a grown list's, median":
                num(statistics.median(F(c.grown.err, c.grown.rules) for c in some), 2),
            "rules of a base left out of its list":
                row((min(idle), max(idle))),
            "between a copy's share right and its list's, at most":
                num(max(abs(c.grown.right - c.copy.right) for c in some), 4),
            "what a grown list decides right of the arrivals, beyond the traffic":
                row((min(better), max(better)), 3),
            "what K's engine decided right, and alike": " | ".join((
                row(share(agreed(c.engine.own, M.hidden().truth)) for c in own), row(alike, 3))),
            "wrong in both of two lists, of one loop, of two, by chance":
                f"{row(wrong['grown'], 3)} | {row(wrong['copy'][:2], 3)}",
            "the bases below, in and above, and the nearest outside":
                f"{row((len(below), len(bases) - len(below) - len(above), len(above)))} | "
                f"{row((max(below), min(s for s, _ in above)))}",
            "the bases above on which no draw would show ten tickets":
                str(sum(n < plan.SIZE for _, n in above))},
    }


def chosen(bases: Sequence[tuple[str, F, int]]) -> set[str]:
    """§2.1's rule, over the bases handed."""
    return {who for who, s, *_ in bases if plan.BETWEEN[0] <= s <= plan.BETWEEN[1]}


def count_all() -> tuple[list[Counted], list[tuple[str, F, int]]]:
    """The twelve pairs and the 87 bases, side by side."""
    M.points(), M.traffic(), M.arrivals(), M.hidden()
    with ER.pool() as workers:
        some = workers.map_async(count, plan.LISTS, chunksize=1)
        bases = workers.map(share_of_base, every_base(), chunksize=1)
        return some.get(), bases
