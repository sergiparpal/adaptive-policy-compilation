"""
Ownership patterns as languages of paths (`PLAN_REAL_LISTS.md` §3): what a
`CODEOWNERS` line matches, when one pattern lies inside another, and when two can
match the same path. Over every possible path, and not over the files a
repository has today.

A PATH is its segments, each closed by a slash: `src/a.go` is read `src/a.go/`.
A PATTERN is a sequence of segments. Each is a name, a glob over one segment, or
`GAP`, any number of segments, none included. An automaton that reads a path one
character at a time decides the sequence, and both questions are asked of the
automata: two overlap when a path drives both to the end, and one lies inside the
other when no path drives it to the end and leaves the other short. **Neither
answer samples anything.**

`plain.py` answers the same two questions another way, and shares no code.
"""

from __future__ import annotations

import re
from bisect import bisect_left
from collections import Counter
from functools import lru_cache
from itertools import takewhile
from typing import Iterable, NamedTuple, Sequence

GAP = None                         # any number of whole segments
ANY = "any"                        # one character that is not a slash
OTHER = ""                         # a character the other pattern never names
FRESH = "\u03be"


class Line(NamedTuple):
    pattern: str
    owners: tuple[str, ...]


def read(text: str) -> tuple[list[Line], int]:
    """The lines of a `CODEOWNERS` file, in the file's order, and how many were
    refused: GitHub takes no `!`, no `[ ]` and no `\\` but before a space."""
    lines, refused = [], 0
    for raw in text.splitlines():
        said = re.sub(r"(^|\s)#.*$", "", raw).strip()
        if not said:
            continue
        first, *owners = re.split(r"(?<!\\)\s+", said)
        pattern = first.replace("\\ ", " ")
        if pattern.startswith("!") or set(pattern) & set("[]\\") or not pattern.strip("/"):
            refused += 1
            continue
        lines.append(Line(pattern, tuple(sorted({o.lower() for o in owners}))))
    return lines, refused


@lru_cache(maxsize=None)
def items(pattern: str) -> tuple:
    """The pattern as segments and gaps."""
    names = pattern.strip("/").split("/")
    if pattern == "*":
        return (GAP,)
    out: list = [] if pattern.startswith("/") or len(names) > 1 else [GAP]
    for k, name in enumerate(names):
        last = k == len(names) - 1
        if name == "**":
            out += ["*", GAP] if last else [GAP]
        else:
            out.append(re.sub(r"\*+", "*", name))
    if pattern.endswith("/"):
        if out[-1] is not GAP:
            out += ["*", GAP]
    elif names[-1] not in ("*", "**"):
        out.append(GAP)
    out = [x for k, x in enumerate(out) if not (k and x is GAP and out[k - 1] is GAP)]
    # one segment or more, with no name asked of any: every path there is
    return (GAP,) if set(out) == {"*", GAP} and out.count("*") == 1 else tuple(out)


def plain_name(item) -> bool:
    return item is not GAP and "*" not in item and "?" not in item


@lru_cache(maxsize=None)
def start(pattern: str) -> tuple[str, ...]:
    """The names every path it matches begins with."""
    out = []
    for item in items(pattern):
        if not plain_name(item):
            break
        out.append(item)
    return tuple(out)


def count(pattern: str) -> int:
    """§2.5's conditions: the segments that name something."""
    return sum(1 for name in pattern.strip("/").split("/") if name.strip("*"))


def loose(pattern: str) -> bool:
    """§6.6: it has a wildcard, or no fixed start."""
    return "*" in pattern or "?" in pattern or items(pattern)[0] is GAP


# ---------------------------------------------------------------------------
# The automaton
# ---------------------------------------------------------------------------

class Automaton(NamedTuple):
    moves: tuple[tuple[tuple[str, int], ...], ...]     # of each state: (a character or ANY, to)
    ends: frozenset[int]
    names: tuple[str, ...]                             # the characters it tells apart


@lru_cache(maxsize=1 << 16)
def automaton(seq: tuple) -> Automaton:
    moves: list[list[tuple[str, int]]] = [[]]
    free: dict[int, int] = {}                          # a move that reads nothing

    def new() -> int:
        moves.append([])
        return len(moves) - 1

    at = 0
    for item in seq:
        if item is GAP:
            inner = new()
            moves[at].append((ANY, inner))
            moves[inner] += [(ANY, inner), ("/", at)]
            free[at] = at = new()
            continue
        if item.strip("*") == "":                      # a segment of any name, never an empty one
            item = "?*"
        for c in item:
            if c == "*":
                loop = new()
                moves[loop].append((ANY, loop))
                free[at] = loop
                at = new()
                free[loop] = at
            else:
                to = new()
                moves[at].append((ANY if c == "?" else c, to))
                at = to
        to = new()
        moves[at].append(("/", to))
        at = to

    def reach(s: int) -> list[int]:
        out = [s]
        while out[-1] in free:
            out.append(free[out[-1]])
        return out

    full = tuple(tuple(m for t in reach(s) for m in moves[t]) for s in range(len(moves)))
    ends = frozenset(s for s in range(len(moves)) if at in reach(s))
    return Automaton(full, ends, tuple(sorted({c for m in moves for c, _ in m if c != ANY})))


def reads(label: str, c: str) -> bool:
    return label == c or (label == ANY and c != "/")


def both(a: str, b: str) -> bool:
    """Some character satisfies two moves."""
    return a == b or (a == ANY and b != "/") or (b == ANY and a != "/")


def common(a: tuple, b: tuple) -> bool:
    """A path drives both automata to the end."""
    x, y = automaton(a), automaton(b)
    seen, left = {(0, 0)}, [(0, 0)]
    while left:
        s, t = left.pop()
        if s in x.ends and t in y.ends:
            return True
        for c, s2 in x.moves[s]:
            for d, t2 in y.moves[t]:
                if both(c, d) and (s2, t2) not in seen:
                    seen.add((s2, t2))
                    left.append((s2, t2))
    return False


def contained(a: tuple, b: tuple) -> bool:
    """No path drives `a` to the end and leaves `b` short of it."""
    x, y = automaton(a), automaton(b)
    first = (0, frozenset({0}))
    seen, left = {first}, [first]
    every = [c for c in y.names if c != "/"] + [OTHER]
    while left:
        s, ts = left.pop()
        if s in x.ends and not ts & y.ends:
            return False
        for label, s2 in x.moves[s]:
            for c in (every if label == ANY else (label,)):
                to = frozenset(t2 for t in ts for d, t2 in y.moves[t] if reads(d, c))
                if not to:                             # from every state of `a` a path goes on
                    return False
                if (s2, to) not in seen:
                    seen.add((s2, to))
                    left.append((s2, to))
    return True


# ---------------------------------------------------------------------------
# The two questions
# ---------------------------------------------------------------------------

def rests(p: str, q: str) -> tuple[tuple, tuple]:
    """Both patterns without the names they share from the start: neither answer
    depends on those."""
    a, b = items(p), items(q)
    k = 0
    while k < len(a) and k < len(b) and a[k] == b[k] and plain_name(a[k]):
        k += 1
    return a[k:], b[k:]


def parted(a: tuple, b: tuple) -> bool:
    """They go on with different names."""
    return bool(a and b) and a[0] != b[0] and plain_name(a[0]) and plain_name(b[0])


def overlap(p: str, q: str) -> bool:
    a, b = rests(p, q)
    if parted(a, b):
        return False
    if a == b or (GAP,) in (a, b):
        return True
    if a and b and ((a[-1] is GAP and b[0] is GAP) or (b[-1] is GAP and a[0] is GAP)):
        return True                # what one asks, and beneath it what the other does
    return common(a, b)


@lru_cache(maxsize=None)
def witness(pattern: str) -> str:
    """One path it matches: each gap empty, or one segment where nothing else is,
    and each wildcard a letter no pattern has."""
    said = [x.replace("*", FRESH).replace("?", FRESH) for x in items(pattern) if x is not GAP]
    return "/".join(said or [FRESH]) + "/"


def inside(p: str, q: str) -> bool:
    """Every path `p` matches, `q` matches."""
    if not expression(q).match(witness(p)):
        return False
    a, b = rests(p, q)
    if a == b or b == (GAP,):
        return True
    return bool(b) and contained(a, b)


# ---------------------------------------------------------------------------
# The files
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def expression(pattern: str) -> re.Pattern:
    out = []
    for item in items(pattern):
        if item is GAP:
            out.append("(?:[^/]+/)*")
        else:
            some = "(?!/)" if item.strip("*") == "" else ""
            out.append(some + "".join("[^/]*" if c == "*" else "[^/]" if c == "?"
                                      else re.escape(c) for c in item) + "/")
    return re.compile("".join(out) + r"\Z")


def matches(pattern: str, path: str) -> bool:
    return expression(pattern).match(path + "/") is not None


def groups(patterns: Sequence[str], files: Iterable[str]) -> dict[tuple[int, ...], int]:
    """The files by the patterns that match them, and how many of each. A file no
    pattern matches is in none."""
    files = sorted(files)
    named: dict[str, list[int]] = {}                   # the files with a segment of that name
    for f, path in enumerate(files):
        for name in set(path.split("/")):
            named.setdefault(name, []).append(f)
    hit: list[list[int]] = [[] for _ in files]
    for k, p in enumerate(patterns):
        begin, rx = "/".join(start(p)), expression(p)
        names = [x for x in items(p) if plain_name(x)]
        if begin:
            lo = bisect_left(files, begin)
            some: Iterable[int] = takewhile(lambda f: files[f].startswith(begin),
                                            range(lo, len(files)))
        elif names:
            some = min((named.get(x, []) for x in names), key=len)
        else:
            some = range(len(files))
        for f in some:
            if rx.match(files[f] + "/"):
                hit[f].append(k)
    return dict(Counter(tuple(ks) for ks in hit if ks))
