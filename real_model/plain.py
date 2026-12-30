"""
WHOEVER TAKES OVER FROM `climbs`, AGAIN, THE LONG WAY, from §3's words: a list walked
from the top, file by file. **It shares no code with `loop.py`, nor with what that
module calls.** It stands on `real_drift/plain.py`, the closed plan's own second
version, whose `climbs` it takes as it is.

`OM-g3` holds the two together on the rehearsal's lists, for `line` and three of §0's
programs, which are written again here too. Stage C plays the model's kept answers
through it.

It asks every rule of every file, so it is slow where a list is long.
"""

from __future__ import annotations

import random

from real_drift import plain
from real_drift.plain import Rule, governs, hits, under


def folders(path):
    """Those above a file, from its own to the root."""
    out = []
    while "/" in path:
        path = path.rpartition("/")[0]
        out.append(path)
    return [*out, ""]


def written(folder):
    return f"/{folder}/" if folder else "*"


def said(pattern, owner, holds=None):
    """A rule that knows how it is written."""
    rule = Rule(holds or (lambda p: hits(pattern, p)), owner, "")
    rule.pattern = pattern
    return rule


class Place(plain.Arm):
    """`climbs`, and what somebody else says in its place."""

    def __init__(self, start):
        super().__init__("climbs", start)
        self.past = []             # (arrival, file, owner, noticed), all of it
        self.known, self.holding = set(), {}           # the files, and those under each folder

    def learn(self, files):
        for path in files:
            if path not in self.known:
                self.known.add(path)
                for folder in folders(path):
                    self.holding.setdefault(folder, []).append(path)

    def since(self, holds, owner, j):
        """The silent decisions there for anybody else, after the first notice for that
        owner."""
        some = [x for x in self.past if x[0] > j - 500 and holds(x[1])]
        named = [q for q, _, who, noticed in some if noticed and who == owner]
        return sum(1 for q, _, who, noticed in some
                   if named and q > named[0] and not noticed and who != owner)

    def answer(self, j, path, owner, patterns):
        """The list an answer leaves, or None if it is refused."""
        old, place = self.list, self.list.at(path)
        rules = [said(p, owner) for p in patterns]
        if not any(r.holds(path) for r in rules):
            rules.append(said("/" + path, owner, lambda p: p == path))
        new = old
        for r in reversed(rules):
            new = new.put(r, place)
        over = old.rules[:place]
        changes = lambda p: (any(r.holds(p) for r in rules)                # noqa: E731
                             and not any(r.holds(p) for r in over))
        _, righted, turned = self.weigh(new)
        if turned > 60 * righted or self.since(changes, owner, j) > 2 * righted:
            return None
        return new

    def climb(self, path, owner):
        """`climbs`' move: the folder whose silence pays best, the one that moves the most
        files among those level; and the file alone where each would undo a notice."""
        old, place, some = self.list, self.list.at(path), []
        for folder in folders(path):
            new = old.put(said(written(folder), owner, under(folder)), place)
            undone, righted, turned = self.weigh(new)
            if not undone:
                some.append((turned - 3 * righted, folder, new))
        level = [x for x in some if x[0] == min(some, key=lambda y: y[0])[0]]
        if not level:
            return old.put(said("/" + path, owner, lambda p: p == path), place)
        if len(level) > 1:
            moved = {folder: sum(old.owner(p) != new.owner(p) for p in self.holding[folder])
                     for _, folder, new in level}
            level.sort(key=lambda x: (-moved[x[1]], x[1]))
        return level[0][2]


# ---------------------------------------------------------------------------
# The rehearsal's programs: who answers, handed what the list in force says
# ---------------------------------------------------------------------------

def the_line(arm, path, force, line):
    place = arm.list.at(path)
    return [[arm.list.rules[place].pattern]] if place < len(arm.list.rules) else []


def program(right, other, rng):
    """Right so often, and otherwise its own folder or a near miss."""
    def who(arm, path, force, line):
        pattern = force[line][0] if line >= 0 else None
        above = folders(path)
        if rng.random() < right:
            return [[pattern]] if pattern else []
        if other == "own":
            return [[written(above[0])]]
        if not pattern:
            return []
        some = [p for p in arm.known if hits(pattern, p)]
        n = next((i for i, x in enumerate(above) if all(map(under(x), some))), len(above) - 1)
        return [[written(above[min(max(n + rng.choice((-1, 1)), 0), len(above) - 1)])]]
    return who


# ---------------------------------------------------------------------------
# A year
# ---------------------------------------------------------------------------

class Year(plain.Year):
    def __init__(self, history):
        super().__init__(history)
        rules = [said(p, owner) for p, owner in reversed(self.versions[0][1])]
        self.start = plain.List(rules)

    def after(self, who, draw=0):
        """Which arrivals the arm decides right, a character each."""
        coin = random.Random(f"PLAN_REAL_DRIFT/channel/{self.case}/{draw}")
        heard = [coin.random() < 0.5 for _ in self.drawn]
        arm, out, asked = Place(self.start), "", 0
        arm.learn(self.first)
        takes = len(self.drawn) // 4
        for k, files in self.changes:
            arm.learn(files)
            if k not in self.drawn:
                continue
            j, path = len(out), self.drawn[k]
            arm.forget(j)
            force = [some for since, some in self.versions if since < k][-1]
            line = governs(force, path)
            owner, now = force[line][1] if line >= 0 else (), arm.list.owner(path)
            out += "01"[now == owner]
            if now == owner or not heard[j]:
                arm.silent.append((j, path, now))
                arm.past.append((j, path, now, False))
                continue
            arm.notes[path] = (j, owner)
            arm.past.append((j, path, owner, True))
            new = None
            if j >= takes and asked < 150:
                asked += 1
                for patterns in who(arm, path, force, line):
                    new = arm.answer(j, path, owner, patterns)
                    if new:
                        break
            arm.list = (new or arm.climb(path, owner)).settled(True)
        return out


def kept(answers):
    """A run's readable answers, by the arrival they were given at."""
    left = {j: list(some) for j, some in answers.items()}
    order = iter(sorted(left))
    return lambda arm, path, force, line: left[next(order)]
