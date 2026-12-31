"""
`line` AND `shortest` AGAIN, THE LONG WAY, from §3's words: a list walked from the top,
file by file, and the cheapest list written from its definition at every notice. **It
shares no code with the rest of the package, nor with what the package calls to play**:
a year is drawn by `real_drift/plain.py`, that plan's own second version, and lines are
read by `real_lists/plain.py`.

`BI-g2` holds the two versions together on the rehearsal's births, and the stage plays
the held-out ones again with this, one draw. It is slow where a list is long.
"""

from __future__ import annotations

import random
from functools import lru_cache

from real_drift import plain
from real_drift.plain import governs, hits, lines


# ---------------------------------------------------------------------------
# The cheapest list
# ---------------------------------------------------------------------------

def above(path):
    """Every folder over a file or a folder, the root last."""
    out = []
    while path:
        path = path.rpartition("/")[0]
        out.append(path)
    return out


def cheapest(entries):
    """The list, a folder or a file to an owner, out of `(path, owner, weight)`. Costs are
    in halves: 4 a folder, 5 a file."""
    owners = sorted({who for _, who, _ in entries} | {()})
    folders = {x for path, _, _ in entries for x in above(path)} | {""}
    beneath, said, rules = {}, {}, {}
    for x in sorted((folders | {path for path, _, _ in entries}) - {""}):
        beneath.setdefault(x.rpartition("/")[0], []).append(x)
    for path, who, weight in entries:
        said.setdefault(path, []).append((who, weight))

    @lru_cache(None)
    def as_given(x, who):
        """The cost of all there is at `x` where it is `who`'s and has no rule."""
        return sum(w for o, w in said.get(x, ()) if o != who) + sum(
            choice(y, who)[0] for y in beneath.get(x, ()))

    @lru_cache(None)
    def choice(x, who):
        """The least cost, and the owner a rule gives `x`, if it has one."""
        stay, others = as_given(x, who), [(as_given(x, o), o) for o in owners if o != who]
        if others:
            cost, other = min(others)
            cost += 4 if x in folders else 5
            if cost <= stay:
                return cost, other
        return stay, None

    def walk(x, who):
        other = choice(x, who)[1]
        if other is not None:
            rules[x] = who = other
        for y in beneath.get(x, ()):
            walk(y, who)

    walk("", ())
    return rules


def decides(rules, path):
    return next((rules[x] for x in [path, *above(path)] if x in rules), ())


# ---------------------------------------------------------------------------
# `line`
# ---------------------------------------------------------------------------

class Rule:
    def __init__(self, pattern, owner, folder=None, file=None):
        self.pattern, self.owner, self.folder, self.file = pattern, owner, folder, file

    def holds(self, path):
        if self.file is not None:
            return path == self.file
        if self.folder is not None:
            return not self.folder or path == self.folder or path.startswith(self.folder + "/")
        return hits(self.pattern, path)


def first_that_holds(rules, path):
    return next((i for i, r in enumerate(rules) if r.holds(path)), len(rules))


def owner(rules, path):
    return next((r.owner for r in rules if r.holds(path)), ())


class Line:
    """The program: its rules, the one that decides in front, and what it remembers."""

    def __init__(self, first):
        self.rules = [Rule(p, who) for p, who in reversed(first)]
        self.past = []                             # (arrival, file, owner, noticed)

    def notice(self, j, path, to, known):
        at = first_that_holds(self.rules, path)
        over, recent = self.rules[:at], [x for x in self.past if x[0] > j - 500]
        latest = {p: who for _, p, who, noticed in recent if noticed}
        whose = {p: owner(self.rules, p) for p in {x[1] for x in recent}}
        free = {p for p in whose if first_that_holds(over, p) == len(over)}

        def weigh(rules):
            """The files remembered that they would change hands; the notices put right; the
            silent decisions turned, less those made the same again."""
            some = {p for p in free if any(r.holds(p) for r in rules)}
            righted = sum(latest.get(p) == to != whose[p] for p in some)
            turned = sum((who != to and whose[p] == who) - (who == to and whose[p] != to)
                         for _, p, who, noticed in recent if not noticed and p in some)
            return some, righted, turned

        alone = Rule("/" + path, to, file=path)
        if at < len(self.rules):
            failed = self.rules[at].pattern
            new = [Rule(failed, to)] + ([] if hits(failed, path) else [alone])
            some, righted, turned = weigh(new)
            named = min(i for i, p, who, noticed in recent if noticed and who == to and p in some)
            since = sum(i > named and who != to and p in some
                        for i, p, who, noticed in recent if not noticed)
            if turned <= 60 * righted and since <= 2 * righted:
                self.rules[at:at] = new
                return
        best = []
        for folder in above(path):
            rule = Rule(f"/{folder}/" if folder else "*", to, folder=folder)
            some, righted, turned = weigh([rule])
            if not any(latest.get(p) == whose[p] != to for p in some):
                best.append((turned - 3 * righted, folder, rule))
        level = [x for x in best if x[0] == min(b[0] for b in best)]
        if len(level) > 1:                         # the one that moves the most files
            below = self.rules[at:]
            others = [p for p in known() if owner(below, p) != to
                      and first_that_holds(over, p) == len(over)]
            level.sort(key=lambda x: (-sum(x[2].holds(p) for p in others), x[1]))
        self.rules[at:at] = [level[0][2] if level else alone]


# ---------------------------------------------------------------------------
# A year
# ---------------------------------------------------------------------------

class Year(plain.Year):
    """A first year: nothing, then the list that was born, and those after it."""

    def __init__(self, history):
        super().__init__(history)
        self.birth = lines(history["versions"][1][1])
        self.came = []                             # (change, file, right owner)
        for k, path in self.drawn_in_order():
            force = [some for since, some in self.versions if since < k][-1]
            at = governs(force, path)
            self.came.append((k, path, force[at][1] if at >= 0 else ()))

    def drawn_in_order(self):
        return [(k, self.drawn[k]) for k, _ in self.changes if k in self.drawn]

    def heard(self, draw):
        coin = random.Random(f"PLAN_REAL_DRIFT/channel/{self.case}/{draw}")
        return [coin.random() < 0.5 for _ in self.came]

    def files_by(self, change):
        return {*self.first, *(f for k, files in self.changes if k <= change for f in files)}

    def play(self, name, draw=0, heard=None):
        """Which arrivals a program decides right, a character each. From nothing, but for
        `given`; of `born` it is the first list, and what is said to it changes nothing.
        `last_list` is the one it ends with."""
        heard = heard or self.heard(draw)
        if name == "shortest":
            return self.shortest(heard)
        arm, out = Line(self.birth if name in ("given", "born") else []), ""
        for j, ((k, path, right), said) in enumerate(zip(self.came, heard)):
            gave = owner(arm.rules, path)
            out += "01"[gave == right]
            asked = name == "asks" and first_that_holds(arm.rules, path) == len(arm.rules)
            if gave == right or not (said or asked) or name == "born":
                arm.past.append((j, path, gave, False))
            else:
                arm.past.append((j, path, right, True))
                arm.notice(j, path, right, lambda k=k: self.files_by(k))
        self.last_list = arm.rules
        return out

    def shortest(self, heard):
        rules, entries, out = {}, [], ""
        for j, ((_, path, right), said) in enumerate(zip(self.came, heard)):
            entries = [x for x in entries if x[0] > j - 500]
            gave = decides(rules, path)
            out += "01"[gave == right]
            if gave == right or not said:
                entries.append((j, path, gave, 2))
                continue
            entries = [x for x in entries if x[1] != path] + [(j, path, right, 6)]
            rules = cheapest([x[1:] for x in entries])
        self.last_list = rules
        return out
