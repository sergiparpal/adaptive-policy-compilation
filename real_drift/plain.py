"""
THE SEVEN ARMS AGAIN, THE LONG WAY, from §3's words: a list walked from the top, file
by file. It is what the drafter wrote to check the first version, put in order. **It
shares no code with the rest of the package**, the drawing of the arrivals included,
and it reads the lists with `real_lists/plain.py`, whose own second reader that is.
`OW-g2` holds the two together on the shorter development cases, and the stage plays
the held-out lists twice, up to `plan.PLAIN_WITHIN`.

It asks every rule of every file, so it is slow where a list is long.
"""

from __future__ import annotations

import random

from real_lists import plain

WEIGH = ("told", "checked", "climbs")


def hits(pattern, path):
    return plain.pattern_rx(pattern).fullmatch(path + "/") is not None


def lines(text):
    """(pattern, owners) in the file's order."""
    return [(p, tuple(sorted(o))) for p, o in reversed(plain.owned_rules(text or ""))]


def governs(some, path):
    """The last line that matches, or -1."""
    for i in range(len(some) - 1, -1, -1):
        if hits(some[i][0], path):
            return i
    return -1


def begins(pattern):
    """The folder a pattern starts at: the plain names before any wildcard, and the
    root if it can begin anywhere."""
    if "/" not in pattern.rstrip("/"):
        return ""
    out = []
    for name in pattern.strip("/").split("/"):
        if "*" in name or "?" in name:
            break
        out.append(name)
    return "/".join(out)


def under(folder):
    return lambda p: folder == "" or p == folder or p.startswith(folder + "/")


def deepest(folder, path):
    a, b, n = folder.split("/") if folder else [], path.split("/")[:-1], 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return "/".join(a[:n])


class Rule:
    def __init__(self, holds, owner, begins_at):
        self.holds, self.owner, self.begins_at = holds, owner, begins_at


class List:
    """Rules from the top, and what they decide. One made from another by a rule put
    in knows where the other stood: above the new rule nothing moves."""

    def __init__(self, rules, other=None, place=0):
        self.rules, self.other, self.place, self.seen = rules, other, place, {}

    def at(self, path):
        """The first rule that holds it."""
        if path not in self.seen:
            if self.other is not None and path in self.other.seen:
                was = self.other.seen[path]
                self.seen[path] = (was if was < self.place else
                                   self.place if self.rules[self.place].holds(path) else was + 1)
            else:
                self.seen[path] = next((i for i, r in enumerate(self.rules) if r.holds(path)),
                                       len(self.rules))
        return self.seen[path]

    def owner(self, path):
        i = self.at(path)
        return self.rules[i].owner if i < len(self.rules) else ()

    def put(self, rule, place):
        return List(self.rules[:place] + [rule] + self.rules[place:], self, place)

    def settled(self, weighs):
        """No more need of the list before it. An arm that weighs its changes will ask
        for every file again, and takes with it all that list knew."""
        for path in self.other.seen if weighs else ():
            self.at(path)
        self.other = None
        return self


class Arm:
    def __init__(self, name, start):
        self.name, self.list, self.silent, self.notes = name, start, [], {}

    def forget(self, j):
        if self.name in ("checked", "climbs"):
            self.silent = [s for s in self.silent if s[0] > j - 500]
            self.notes = {p: n for p, n in self.notes.items() if n[0] > j - 500}

    def weigh(self, new):
        """A notice undone?; the notices put right; the silent decisions turned."""
        old, undone, righted = self.list, False, 0
        for p, (_, owner) in self.notes.items():
            before, after = old.owner(p) == owner, new.owner(p) == owner
            undone |= before and not after
            righted += after and not before
        turned = sum((old.owner(p) == owner) - (new.owner(p) == owner)
                     for _, p, owner in self.silent)
        return undone, righted, turned

    def moved(self, new, known):
        return sum(self.list.owner(p) != new.owner(p) for p in known)

    def notice(self, j, path, owner, known, force, line):
        self.notes[path] = (j, owner)
        old, place, name = self.list, self.list.at(path), self.name
        above = ["/".join(path.split("/")[:n]) for n in range(path.count("/"), -1, -1)]
        alone = old.put(Rule(lambda p: p == path, owner, path), place)
        if name == "table":
            return alone
        if name == "folder":
            return old.put(Rule(under(above[0]), owner, above[0]), place)
        if name == "reference":
            return old.put(Rule(lambda p: governs(force, p) == line, owner, ""), 0)
        if name == "climbs":
            some = []
            for folder in above:
                new = old.put(Rule(under(folder), owner, folder), place)
                undone, righted, turned = self.weigh(new)
                if not undone:
                    some.append((turned - 3 * righted, -self.moved(new, known), folder, new))
            return min(some, key=lambda x: x[:3])[3] if some else alone
        mine = [r for r in old.rules if r.owner == owner]
        for step in ([(r.begins_at, r) for r in mine if r.holds(path)],
                     [(x, Rule(under(x), owner, x))
                      for x in sorted({deepest(r.begins_at, path) for r in mine})]):
            some = []
            for folder, rule in step:
                new = old.put(rule, place)
                undone, righted, turned = self.weigh(new)
                if not undone and (name == "told" or turned <= 3 * righted):
                    some.append((self.moved(new, known), folder, new))
            if some:
                return min(some, key=lambda x: x[:2])[2]
        return alone


class Year:
    """A history, drawn once; each arm then starts from the same list."""

    def __init__(self, history):
        self.case, self.first = history["repo"], history["first"]
        self.versions = [(k, lines(text)) for k, text in history["versions"]]
        self.changes = [(k, c[2]) for k, c in enumerate(history["commits"], 1) if c[2]]
        rng = random.Random("PLAN_REAL_DRIFT/arrivals/" + self.case)
        drawn = set(rng.sample([k for k, _ in self.changes], min(2000, len(self.changes))))
        self.drawn = {k: rng.choice(sorted(files)) for k, files in self.changes if k in drawn}
        self.start = List([Rule(lambda p, q=q: hits(q, p), owner, begins(q))
                           for q, owner in reversed(self.versions[0][1])])

    def play(self, name, draw=0, first=2000, heard=None):
        """Which of the year's first arrivals an arm decides right, a character each."""
        if heard is None:
            coin = random.Random(f"PLAN_REAL_DRIFT/channel/{self.case}/{draw}")
            heard = [coin.random() < 0.5 for _ in self.drawn]
        arm, known, out = Arm(name, self.start), set(self.first), ""
        for k, files in self.changes:
            known |= set(files)
            if k not in self.drawn:
                continue
            j, path = len(out), self.drawn[k]
            if j == first:
                break
            arm.forget(j)
            force = [some for since, some in self.versions if since < k][-1]
            line = governs(force, path)
            owner, said = force[line][1] if line >= 0 else (), arm.list.owner(path)
            out += "01"[said == owner]
            if said == owner or not heard[j] or name == "untouched":
                arm.silent.append((j, path, said))
            else:
                new = arm.notice(j, path, owner, known, force, line)
                arm.list = new.settled(name in WEIGH)
        return out
