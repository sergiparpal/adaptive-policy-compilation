"""
AN OWNERSHIP LIST THAT DECIDES FAST. `real_lists/paths.py` says what a line matches;
here a list answers which of its lines decides a path, in the file's order, where the
last that matches does.

Most patterns are a folder, or what lies beneath one. Those are looked up by the
path's own folders, and only the others are tried one by one.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Sequence

from real_lists import paths
from real_lists.paths import Line

Owners = tuple[str, ...]
NOBODY: Owners = ()
AT, BENEATH = "at", "beneath"      # a fixed path with all it holds; only what it holds


@lru_cache(maxsize=None)
def read(text: str | None) -> tuple[Line, ...]:
    """A list's lines in the file's order; no file is a list of none."""
    return tuple(paths.read(text or "")[0])


@lru_cache(maxsize=None)
def fixed(pattern: str) -> tuple[str, tuple[str, ...]] | None:
    """`AT` or `BENEATH` and the folder's names, where that is all the pattern says."""
    items = paths.items(pattern)
    for kind, tail in ((AT, (paths.GAP,)), (BENEATH, ("*", paths.GAP))):
        names = items[:-len(tail)]
        if items[-len(tail):] == tail and names and all(map(paths.plain_name, names)):
            return kind, names
    return None


class Deciding:
    """Which line of a list decides each path."""

    def __init__(self, lines: Sequence[Line]):
        self.lines = lines
        self.last: dict[str, dict[tuple[str, ...], int]] = {AT: {}, BENEATH: {}}
        self.loose: list[tuple[int, str]] = []
        for k, x in enumerate(lines):
            if said := fixed(x.pattern):
                self.last[said[0]][said[1]] = k
            else:
                self.loose.append((k, x.pattern))
        self.known: dict[str, int] = {}

    def line(self, path: str) -> int:
        """Its index, or -1 where none matches."""
        if path not in self.known:
            names = tuple(path.split("/"))
            above = [names[:n] for n in range(1, len(names) + 1)]
            best = max([self.last[AT].get(x, -1) for x in above]
                       + [self.last[BENEATH].get(x, -1) for x in above[:-1]])
            for k, pattern in reversed(self.loose):
                if k < best:
                    break
                if paths.matches(pattern, path):
                    best = k
                    break
            self.known[path] = best
        return self.known[path]

    def owner(self, path: str) -> Owners:
        k = self.line(path)
        return self.lines[k].owners if k >= 0 else NOBODY
