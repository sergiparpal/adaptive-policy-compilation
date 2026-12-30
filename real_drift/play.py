"""
THE CHANNEL AND THE SEVEN ARMS (`PLAN_REAL_DRIFT.md` §3).

**A year is a line of bits.** Every path the year names has one, and so a pattern, a
folder, all that an owner is given and all that somebody has said are whole numbers,
and a change is weighed by a few intersections. `plain.py` plays the same arms path by
path, and `OW-g2` holds the two together.

At a notice that a file is somebody's, an arm chooses a region and gives it to that
owner. The rule goes in just above the one that had decided the file, so what it
changes is the region less all that the rules above already take. The reference's goes
on top.

**No arm is handed anything but the notice**, `reference` apart, which is told the line
of the list in force.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import Counter, defaultdict
from functools import cached_property
from typing import Iterator, NamedTuple, Sequence

from real_lists import paths

from . import plan
from .lists import AT, NOBODY, Deciding, Owners, fixed
from .material import Year, bits, heard

UNTOUCHED, TABLE, FOLDER, TOLD, CHECKED, CLIMBS, REFERENCE = plan.ARMS
REMEMBERS = (TOLD, CHECKED, CLIMBS)    # the notices, and never undoes one
LOGS = (CHECKED, CLIMBS)               # the silent decisions too; and forgets both


class Rule(NamedTuple):
    holds: int
    owner: Owners
    starts: str                        # the folder its pattern begins at


class Change(NamedTuple):
    kind: str
    holds: int
    folder: str


class Run(NamedTuple):
    right: list[bool]                  # of each arrival, before its own notice is heard
    rules: int
    last_right: int                    # of the files at the end, by the last list in force
    did: dict[str, int]


def each(mask: int) -> Iterator[int]:
    said = bin(mask)[:1:-1]
    k = said.find("1")
    while k >= 0:
        yield k
        k = said.find("1", k + 1)


class Field:
    """Every path of a year, each with its bit."""

    def __init__(self, year: Year):
        self.year = year
        self.paths = year.paths
        self.bit = {p: k for k, p in enumerate(self.paths)}
        self.all = (1 << len(self.paths)) - 1
        self._beneath: dict[str, int] = {}
        self._holds: dict[str, int] = {}

    def mask(self, some: Sequence[int]) -> int:
        out = bytearray(len(self.paths) // 8 + 1)
        for k in some:
            out[k >> 3] |= 1 << (k & 7)
        return int.from_bytes(out, "little")

    def beneath(self, folder: str) -> int:
        """A folder: itself, and all under it. The paths are in order, so what lies
        under it is one stretch, from its slash to the character after a slash."""
        if folder not in self._beneath:
            if not folder:
                return self.all
            a, b = (bisect_left(self.paths, folder + c) for c in "/0")
            own = 1 << self.bit[folder] if folder in self.bit else 0
            self._beneath[folder] = ((1 << (b - a)) - 1) << a | own
        return self._beneath[folder]

    def holds(self, pattern: str) -> int:
        """The paths a line's pattern matches."""
        if pattern not in self._holds:
            if said := fixed(pattern):
                folder = "/".join(said[1])
                got = self.beneath(folder)
                if said[0] != AT and folder in self.bit:
                    got &= ~(1 << self.bit[folder])
            else:
                rx = paths.expression(pattern)
                got = self.mask([k for k, p in enumerate(self.paths) if rx.match(p + "/")])
            self._holds[pattern] = got
        return self._holds[pattern]

    def decided(self, version: int, line: int) -> int:
        """All that one line of a list decides: what it matches and no later line
        does. Line -1 is what none matches."""
        lines = self.year.versions[version]
        later = 0
        for x in lines[line + 1:]:
            later |= self.holds(x.pattern)
        return (self.holds(lines[line].pattern) if line >= 0 else self.all) & ~later

    @cached_property
    def known(self) -> list[int]:
        """At each arrival, the files of the starting tree and of every change up to it."""
        out, now, at = [], self.mask([self.bit[p] for p in self.year.first]), 0
        for a in self.year.arrivals:
            some: list[int] = []
            while at < len(self.year.changes) and self.year.changes[at][0] <= a.change:
                some += [self.bit[p] for p in self.year.changes[at][1]]
                at += 1
            now |= self.mask(some)
            out.append(now)
        return out


class Log:
    """What an arm remembers: the last notice of each file, and how many times each
    file was decided in silence for each owner. Those numbers are kept by their binary
    digits, a mask for each."""

    def __init__(self) -> None:
        self.noticed: dict[Owners, int] = defaultdict(int)
        self.last: dict[int, tuple[int, Owners]] = {}
        self.silent: dict[Owners, list[int]] = defaultdict(list)
        self.queue: list[tuple[int, int, Owners]] = []
        self.gone = 0

    def _add(self, k: int, owner: Owners, one: int) -> None:
        digits, bit = self.silent[owner], 1 << k
        for d in range(len(digits) + 1):
            if d == len(digits):
                digits.append(0)
            digits[d] ^= bit
            if bool(digits[d] & bit) == (one > 0):     # nothing to carry, nor to borrow
                return

    def silence(self, j: int, k: int, owner: Owners) -> None:
        self.queue.append((j, k, owner))
        self._add(k, owner, 1)

    def notice(self, j: int, k: int, owner: Owners) -> None:
        if k in self.last:
            self.noticed[self.last[k][1]] &= ~(1 << k)
        self.last[k] = (j, owner)
        self.noticed[owner] |= 1 << k

    def forget(self, up_to: int) -> None:
        while self.gone < len(self.queue) and self.queue[self.gone][0] <= up_to:
            _, k, owner = self.queue[self.gone]
            self._add(k, owner, -1)
            self.gone += 1
        for k in [k for k, (j, _) in self.last.items() if j <= up_to]:
            self.noticed[self.last.pop(k)[1]] &= ~(1 << k)

    def times(self, owner: Owners, region: int) -> int:
        """The silent decisions for that owner in a region."""
        return sum((region & m).bit_count() << d for d, m in enumerate(self.silent[owner])) \
            if region and owner in self.silent else 0


def meeting(folder: str, path: str) -> str:
    """The deepest folder that holds both a folder and a file."""
    out = []
    for a, b in zip(folder.split("/") if folder else [], path.split("/")[:-1]):
        if a != b:
            break
        out.append(a)
    return "/".join(out)


def folders(path: str) -> list[str]:
    """Those above a file, from its own to the root."""
    names = path.split("/")
    return ["/".join(names[:n]) for n in range(len(names) - 1, -1, -1)]


class Player:
    """One arm with one list, notice by notice."""

    def __init__(self, field: Field, arm: str):
        self.field, self.arm, self.log = field, arm, Log()
        self.rules = [Rule(field.holds(x.pattern), x.owners, "/".join(paths.start(x.pattern)))
                      for x in reversed(field.year.versions[0])]
        self.of: dict[Owners, int] = defaultdict(int)       # what each owner is given
        taken = 0
        for r in self.rules:
            self.of[r.owner] |= r.holds & ~taken
            taken |= r.holds
        self.of[NOBODY] |= field.all & ~taken
        self.owner: list[Owners] = [NOBODY] * len(field.paths)
        for who, mask in self.of.items():
            for k in each(mask):
                self.owner[k] = who

    # --- what a change would do ------------------------------------------------

    def undoes(self, region: int, owner: Owners) -> bool:
        """It turns a remembered notice that is right."""
        return any(region & said & self.of[who] for who, said in self.log.noticed.items()
                   if who != owner)

    def righted(self, region: int, owner: Owners) -> int:
        return (region & self.log.noticed[owner] & ~self.of[owner]).bit_count()

    def turned(self, region: int, owner: Owners) -> int:
        """Silent decisions it makes otherwise, less those it makes the same again."""
        otherwise = sum(self.log.times(who, region & self.of[who])
                        for who in list(self.log.silent) if who != owner)
        return otherwise - self.log.times(owner, region & ~self.of[owner])

    def moves(self, region: int, owner: Owners, j: int) -> int:
        return (region & ~self.of[owner] & self.field.known[j]).bit_count()

    # --- the choice --------------------------------------------------------------

    def best(self, some: Sequence[Change], above: int, owner: Owners, j: int) -> Change | None:
        """§3's pick among the candidates of one step; the first of those level."""
        out, least = None, None
        for c in some:
            region = c.holds & ~above
            if self.undoes(region, owner):
                continue
            key: tuple = (self.moves(region, owner, j), c.folder)
            if self.arm in LOGS:
                gain = plan.PRICE * self.righted(region, owner) - self.turned(region, owner)
                if self.arm == CLIMBS:
                    key = (-gain, -key[0], c.folder)
                elif gain < 0:
                    continue
            if least is None or key < least:
                out, least = c, key
        return out

    def chosen(self, j: int, k: int, owner: Owners, above: int) -> Change:
        path, arm, field = self.field.paths[k], self.arm, self.field
        alone = Change("file", 1 << k, path)
        if arm == TABLE:
            return alone
        up = folders(path)
        if arm == FOLDER:
            return Change("folder", field.beneath(up[0]), up[0])
        if arm == CLIMBS:
            steps = [[Change(f"up {n}", field.beneath(x), x) for n, x in enumerate(up)]]
        else:
            own = [r for r in self.rules if r.owner == owner]
            steps = [[Change("rule", r.holds, r.starts) for r in own if r.holds >> k & 1],
                     [Change("folder", field.beneath(x), x)
                      for x in sorted({meeting(r.starts, path) for r in own})]]
        for some in steps:
            if got := self.best(some, above, owner, j):
                return got
        return alone

    # --- the arrivals ------------------------------------------------------------

    def silence(self, j: int, k: int) -> None:
        if self.arm in LOGS:
            self.log.silence(j, k, self.owner[k])

    def forget(self, j: int) -> None:
        if self.arm in LOGS:
            self.log.forget(j - plan.WINDOW)

    def notice(self, j: int, k: int, owner: Owners, version: int, line: int) -> str:
        """The file is that owner's: what was done about it."""
        if self.arm in REMEMBERS:
            self.log.notice(j, k, owner)
        at = above = 0
        if self.arm == REFERENCE:
            c = Change("line", self.field.decided(version, line), "")
        else:
            for r in self.rules:
                if r.holds >> k & 1:
                    break
                above |= r.holds
                at += 1
            c = self.chosen(j, k, owner, above)
        region = c.holds & ~above
        self.rules.insert(at, Rule(c.holds, owner, c.folder))
        for who in list(self.of):
            self.of[who] &= ~region
        self.of[owner] |= region
        for x in each(region):
            self.owner[x] = owner
        return c.kind


def play(field: Field, arm: str, speaks: Sequence[bool]) -> Run:
    """A year, one arrival at a time: decided, then noticed or not."""
    player, right = Player(field, arm), []
    did: Counter[str] = Counter()
    for j, (a, said) in enumerate(zip(field.year.arrivals, speaks)):
        player.forget(j)
        k = field.bit[a.path]
        right.append(player.owner[k] == a.owner)
        if right[-1] or not said:
            player.silence(j, k)
        elif arm != UNTOUCHED:
            did[player.notice(j, k, a.owner, a.version, a.line)] += 1
    end = Deciding(field.year.versions[-1])
    last = sum(player.owner[field.bit[p]] == end.owner(p) for p in field.year.last)
    return Run(right, len(player.rules), last, dict(did))


def played(year: Year) -> list[dict]:
    """Every arm under every draw, as the record keeps a run."""
    field, out = Field(year), []
    for draw in plan.DRAWS:
        speaks = heard(year.case, draw, len(year.arrivals))
        for arm in plan.ARMS:
            r = play(field, arm, speaks)
            out.append({"case": year.case, "draw": draw, "arm": arm, "right": bits(r.right),
                        "notices": sum(r.did.values()), "rules": r.rules,
                        "last_right": r.last_right, "did": r.did})
    return out
