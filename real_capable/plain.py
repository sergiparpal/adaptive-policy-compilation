"""
WHAT IS EXACT, A SECOND TIME, file by file, from §3's words. It is handed a notice as text:
the files known then, the run's list and its owners, the lists of the year and the patterns
of an answer. **It shares no code with `score.py`**, nor with what that calls: it matches a
pattern with `real_drift/plain.py`, which was the closed plans' second reading.

It asks every rule about a file, so it asks only about the files that an answer or the line
in force could touch. It works out the line that had decided, the widest folder, the file's
own folder and the file alone for itself. `climbs`' move, which hangs on all the run
remembers, it leaves to the closed stage, which played it twice.
"""

from __future__ import annotations

from collections import namedtuple

from real_drift.plain import governs, hits, lines

# `known` are paths; `ours` the run's list, the rule that decides first in front, as
# (pattern, owner); `versions` the year's lists, as (the change that wrote it, its text).
Notice = namedtuple("Notice", "path owner change known ours versions")


def holds(pattern, path):
    """A rule for one file names it as it is, whatever a pattern makes of its letters."""
    return pattern == "/" + path or hits(pattern, path)


class Read:
    """A notice, and what is right at it."""

    def __init__(self, n):
        self.n, self.mine = n, {}
        self.place = self.at(n.path)
        text = [t for since, t in n.versions if since < n.change][-1]
        self.theirs = lines(text)
        self.line = governs(self.theirs, n.path)
        self.right = {n.path}
        if self.line >= 0:
            pattern = self.theirs[self.line][0]
            self.right |= {p for p in n.known if hits(pattern, p) and self.open(p)
                           and governs(self.theirs, p) == self.line}

    def at(self, path):
        """The first rule of the run's list that holds it."""
        if path not in self.mine:
            self.mine[path] = next((i for i, (pattern, _) in enumerate(self.n.ours)
                                    if holds(pattern, path)), len(self.n.ours))
        return self.mine[path]

    def owner(self, path):
        i = self.at(path)
        return self.n.ours[i][1] if i < len(self.n.ours) else ()

    def open(self, path):
        """An answer could give it to the owner, who has not got it."""
        return self.at(path) >= self.place and self.owner(path) != self.n.owner

    def exact(self, patterns):
        if not any(holds(x, self.n.path) for x in patterns):
            patterns = [*patterns, "/" + self.n.path]
        return {p for p in self.n.known
                if any(holds(x, p) for x in patterns) and self.open(p)} == self.right

    # --- the free rules ---------------------------------------------------------------

    def folder(self, name):
        """All that lies under a folder above the file."""
        return {p for p in self.n.known if p.startswith(name + "/" if name else "")
                and self.open(p)} | {self.n.path} == self.right

    def widest(self):
        whose, best = {self.owner(self.n.path), self.n.owner}, None
        parts = self.n.path.split("/")[:-1]
        for i in range(len(parts), 0, -1):
            name = "/".join(parts[:i])
            if any(p.startswith(name + "/") and self.owner(p) not in whose for p in self.n.known):
                break
            best = name
        return self.folder(best) if best is not None else self.right == {self.n.path}

    def all(self):
        """Who is exact, of those this reading works out for itself."""
        said = self.n.ours[self.place][0] if self.place < len(self.n.ours) else None
        return {"line": said is not None and self.exact([said]), "widest": self.widest(),
                "own folder": self.folder(self.n.path.rpartition("/")[0]),
                "file": self.right == {self.n.path},
                "the line in force": self.exact(
                    [self.theirs[self.line][0]] if self.line >= 0 else [])}
