"""
`shortest`: THE CHEAPEST LIST that fits what is remembered (`PLAN_REAL_BIRTHS.md` §3).

A list here has at most one rule a folder and one a file. The deepest that holds a file
decides it, and nobody owns what none holds. It costs 2 for each folder it names, 2.5
for each file, and the weight of every entry whose file it gives to somebody else.

**A tree of folders keeps, for each, what the cheapest list beneath it costs**, whoever
is given the folder from above: a number for anybody not named in it, and how much less
for each owner that is. An entry that comes or goes changes the numbers of the folders
above it and no other, so a year is played without writing any list from the start.
`plain.py` does write each from the start.

All is counted in halves, so that it is whole.
"""

from __future__ import annotations

from typing import Iterator

from real_drift.lists import NOBODY, Owners

from . import plan

FOLDER, FILE, SILENCE, NOTICE = (int(2 * x) for x in (
    plan.FOR_A_FOLDER, plan.FOR_A_FILE, plan.FOR_A_SILENCE, plan.FOR_A_NOTICE))
List = dict[str, Owners]               # a folder or a file, `""` the root; and whose it is


class Node:
    __slots__ = ("kids", "anybody", "less", "gives", "entries", "own")

    def __init__(self) -> None:
        self.kids: dict[str, Node] = {}
        self.anybody = 0                       # with no rule here: the cost if it comes to
        self.less: dict[Owners, int] = {}      # someone not named beneath; and how much less
        self.gives: tuple[int, dict[Owners, int]] = (0, {})     # the same, a rule here allowed
        self.entries = self.own = 0            # those remembered in it, and at that very name

    def cheapest(self) -> int:
        return self.anybody + min(self.less.values(), default=0)


class Tree:
    def __init__(self) -> None:
        self.root = Node()

    def price(self, node: Node) -> int:
        """A name with an entry beneath it is a folder, and so is the root."""
        return FOLDER if node is self.root or node.entries > node.own else FILE

    def ruled(self, node: Node) -> tuple[int, dict[Owners, int]]:
        with_a_rule = self.price(node) + node.cheapest()
        anybody = min(node.anybody, with_a_rule)
        less = {who: x for who, n in node.less.items()
                if (x := min(node.anybody + n, with_a_rule) - anybody)}
        return anybody, less

    def add(self, path: str, owner: Owners, weight: int) -> None:
        """An entry comes; or goes, with its weight below zero."""
        one, chain = 1 if weight > 0 else -1, [self.root]
        for name in path.split("/"):
            chain.append(chain[-1].kids.setdefault(name, Node()))
        for node in chain:
            node.entries += one
        leaf = chain[-1]
        leaf.own += one
        leaf.anybody += weight
        shift(leaf.less, {owner: -weight}, {})
        for above, node in zip(chain[-2::-1], chain[:0:-1]):
            was, node.gives = node.gives, self.ruled(node)
            above.anybody += node.gives[0] - was[0]
            shift(above.less, node.gives[1], was[1])

    def write(self) -> List:
        """The cheapest list. From the root down, a folder takes a rule of its own if the
        list costs the same with it as without; of two owners that cost the same, the
        first by name."""
        out: List = {}
        todo: list[tuple[Node, str, Owners]] = [(self.root, "", NOBODY)]
        while todo:
            node, at, who = todo.pop()
            as_it_is, least = node.anybody + node.less.get(who, 0), node.cheapest()
            if as_it_is >= least + self.price(node):
                who = min(o for o, n in node.less.items() if node.anybody + n == least)
                out[at] = who
            todo += [(kid, f"{at}/{name}" if at else name, who)
                     for name, kid in node.kids.items() if kid.entries]
        return out


def shift(sums: dict[Owners, int], more: dict[Owners, int], fewer: dict[Owners, int]) -> None:
    for who in {**more, **fewer}:
        n = sums.get(who, 0) + more.get(who, 0) - fewer.get(who, 0)
        if n:
            sums[who] = n
        else:
            sums.pop(who, None)


def upwards(path: str) -> Iterator[str]:
    """A file, and the folders above it up to the root."""
    while path:
        yield path
        path = path.rpartition("/")[0]
    yield ""


def owner(rules: List, path: str) -> Owners:
    return next((rules[x] for x in upwards(path) if x in rules), NOBODY)
