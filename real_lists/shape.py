"""
The statistics of `PLAN_REAL_LISTS.md` §3, FROM THE ABSTRACT FORM ALONE: this
module opens no text and imports nothing that does.

`read` gives what one list says, as whole counts. A list of several chains adds
them, and one order has to settle all of its chains together.

A set of rules is a mask, bit `j` for rule `j`: the longest list has thousands of
rules, and its pairs could be millions.
"""

from __future__ import annotations

import math
import random
from collections import Counter, defaultdict
from fractions import Fraction as F
from typing import Any, Iterable, Iterator

from . import plan

Pair = tuple[int, int]


def bits(mask: int) -> Iterator[int]:
    said, at = bin(mask)[:1:-1], -1
    while (at := said.find("1", at + 1)) >= 0:
        yield at


def settles(directions: Iterable[Pair]) -> bool:
    """Some order puts the first of every pair above the second."""
    below: dict[int, set[int]] = defaultdict(set)
    above: Counter[int] = Counter()
    for a, b in set(directions):
        if a == b:
            return False
        below[a].add(b)
        above[b] += 1
        above[a] += 0
    free, placed = [x for x, n in above.items() if n == 0], 0
    while free:
        x = free.pop()
        placed += 1
        for y in below[x]:
            above[y] -= 1
            if above[y] == 0:
                free.append(y)
    return placed == len(above)


def by_a_coin(name: str, directions: Counter[Pair]) -> F | None:
    """How often a coin's directions, one toss a crossing pair, leave one order
    that settles them.

    An order without cycles is fixed by how many each action beats, so there are
    at most the product of `neighbours + 1` of them. Where that over two to the
    tosses is under `COIN_NEVER`, nothing is tossed."""
    if not directions:
        return None
    meet: Counter[Pair] = Counter()
    for (a, b), n in directions.items():
        meet[min(a, b), max(a, b)] += n
    beside = Counter(x for pair in meet for x in pair)
    if sum(math.log2(n + 1) for n in beside.values()) - sum(meet.values()) < plan.COIN_NEVER:
        return F(0)
    # several tosses between two actions fall the same way, or no order settles them
    alike = 2.0 ** -sum(n - 1 for n in meet.values())
    rng, good = random.Random(plan.COIN_SEED.format(name=name)), 0
    pairs = sorted(meet)
    for _ in range(plan.COIN_TOSSES):
        if rng.random() < alike:
            good += settles((a, b) if rng.random() < 0.5 else (b, a) for a, b in pairs)
    return F(good, plan.COIN_TOSSES)


class Chain:
    """One chain of a list, with its pairs."""

    def __init__(self, c: dict[str, Any]) -> None:
        self.actions, self.counts, self.others = c["actions"], c["counts"], c["others"]
        self.loose, self.n = c.get("loose"), len(c["actions"])
        a = self.actions
        of: dict[int, int] = defaultdict(int)          # the rules of each action
        for k, action in enumerate(a):
            of[action] |= 1 << k
        covers, within, crosses = (self.masks(c[k]) for k in ("covers", "within", "crosses"))
        dead = over = 0
        for i, low in covers.items():
            dead |= low
            over |= low & ~of[a[i]]
        self.dead, self.overruled = dead.bit_count(), over.bit_count()

        def live(met: dict[int, int]) -> dict[int, int]:
            kept = {i: low & ~dead & ~of[a[i]] for i, low in met.items() if not dead >> i & 1}
            return {i: low for i, low in kept.items() if low}

        self.nested, self.crossing = live(within), live(crosses)
        self.holds: dict[int, int] = defaultdict(int)  # a rule, those strictly inside it
        for i, low in covers.items():
            self.holds[i] |= low & ~within.get(i, 0)
        for i, low in within.items():
            for j in bits(low & ~covers.get(i, 0)):
                self.holds[j] |= 1 << i

    @staticmethod
    def masks(rows: list[list[int]]) -> dict[int, int]:
        out = {}
        for i, *runs in rows:
            out[i] = sum(((1 << many) - 1) << j for j, many in zip(runs[::2], runs[1::2]))
        return out

    def directions(self) -> Counter[Pair]:
        a = self.actions
        return Counter((a[i], a[j]) for i, low in self.crossing.items() for j in bits(low))

    def violated(self, pairs: dict[int, int], by: list[int]) -> int:
        """The pairs where the upper rule counts no more than the lower."""
        no_less: dict[int, int] = {}
        for n in {by[i] for i in pairs}:
            no_less[n] = sum(1 << j for j, m in enumerate(by) if m >= n)
        return sum((low & no_less[by[i]]).bit_count() for i, low in pairs.items())

    def with_a_loose_rule(self) -> int:
        free = sum(1 << k for k, x in enumerate(self.loose) if x)
        return sum((low if free >> i & 1 else low & free).bit_count()
                   for i, low in self.crossing.items())

    def fewest(self) -> Pair:
        """Taking each time the rule in most of the crossing pairs left: the
        pairs the first is in, and how many rules it takes to be in half."""
        beside: dict[int, int] = defaultdict(int)
        for i, low in self.crossing.items():
            beside[i] |= low
            for j in bits(low):
                beside[j] |= 1 << i
        many = {k: m.bit_count() for k, m in beside.items()}
        whole, first, taken, met = sum(many.values()) // 2, 0, 0, 0
        while 2 * met < whole:
            k = min(many, key=lambda k: (-many[k], k))
            first, taken, met = first or many[k], taken + 1, met + many[k]
            for j in bits(beside[k]):
                if j in many:
                    many[j] -= 1
            del many[k]
        return first, taken


def total(pairs: dict[int, int]) -> int:
    return sum(low.bit_count() for low in pairs.values())


def of_files(c: Chain, files: list[list[Any]]) -> dict[str, Any]:
    """What the files say: which are contested, and who decides them right."""
    n: Counter[str] = Counter()
    chance, a = F(0), c.actions
    met: dict[int, int] = defaultdict(int)
    for many, rules in files:
        n["matched"] += many
        if len({a[k] for k in rules}) < 2:
            continue
        n["contested"] += many
        winner, them = a[rules[0]], sum(1 << k for k in rules)
        for i in rules:
            met[i] |= them
        for name, by in (("counts", c.counts), ("other", c.others)):
            most = max(by[k] for k in rules)
            n[name] += many * ({a[k] for k in rules if by[k] == most} == {winner})
        n["containment"] += many * ({a[k] for k in rules if not c.holds[k] & them} == {winner})
        chance += F(many * sum(a[k] == winner for k in rules), len(rules))
    nested, crossing = ({i: low & met[i] for i, low in pairs.items() if low & met[i]}
                        for pairs in (c.nested, c.crossing))
    directions = {(a[i], a[j]) for i, low in crossing.items() for j in bits(low)}
    return {"matched": n["matched"], "contested": n["contested"], "right_by_counts": n["counts"],
            "right_by_containment": n["containment"], "right_by_other": n["other"],
            "right_by_chance": round(float(chance), 4),
            "nested_met": total(nested), "crossing_met": total(crossing),
            "violated_met": c.violated(nested, c.counts) + c.violated(crossing, c.counts),
            "crossing_violated_met": c.violated(crossing, c.counts),
            "one_order_met": settles(directions) if crossing else None}


def read(x: dict[str, Any]) -> dict[str, Any]:
    """What one list says."""
    chains = [Chain(c) for c in x["chains"]]
    directions = sum((c.directions() for c in chains), Counter())
    crossing = sum(total(c.crossing) for c in chains)
    nested = sum(total(c.nested) for c in chains)
    crossing_violated = sum(c.violated(c.crossing, c.counts) for c in chains)
    coin = by_a_coin(x["name"], directions)
    carried = [c.fewest() for c in chains]
    out = {
        "name": x["name"], "family": x["family"],
        "rules": sum(c.n for c in chains), "live": sum(c.n - c.dead for c in chains),
        "overruled": sum(c.overruled for c in chains),
        "nested": nested, "crossing": crossing, "pairs": nested + crossing,
        "violated": crossing_violated + sum(c.violated(c.nested, c.counts) for c in chains),
        "crossing_violated": crossing_violated,
        "violated_by_other": sum(c.violated(pairs, c.others) for c in chains
                                 for pairs in (c.nested, c.crossing)),
        "one_order": settles(directions) if crossing else None,
        "action_pairs": len({frozenset(p) for p in directions}),
        "both_ways": sum((b, a) in directions for a, b in directions) // 2,
        "by_a_coin": None if coin is None else float(coin),
        "most_in_one_rule": max(first for first, _ in carried),
        "rules_in_half": sum(taken for _, taken in carried),
        "left_out": x.get("left_out", {}), "refused": x.get("refused", 0),
        "truncated": x.get("truncated", False),
    }
    if all(c.loose is not None for c in chains):
        out["loose_rules"] = sum(sum(c.loose) for c in chains)
        out["crossing_with_a_loose_rule"] = sum(c.with_a_loose_rule() for c in chains)
    if x.get("files") is not None:
        (only,) = chains
        out |= {"files": x["files_in_all"], **of_files(only, x["files"])}
    return out


def table_row(r: dict[str, Any]) -> tuple:
    """A list's row of §0's table, in `plan.TABLE_COLUMNS`' order."""
    n = r.get("contested")
    share = [f"{r[k] / n:.3f}" if n else None
             for k in ("right_by_counts", "right_by_containment")]
    return (*(r[k] for k in ("rules", "live", "overruled", "nested", "crossing", "violated",
                             "one_order")), n, *share)
