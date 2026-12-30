"""
§13 of `PLAN_REAL_MODEL.md`: what the model reads, and how what it writes is read back.
Nothing here calls the model, and nothing here has seen the list in force: a message
holds what the arm knows at that arrival, which is its own list, what it remembers and
the files that exist (§3). `OM-g2` holds the three texts and the example to §13,
character for character.

**No person is named, and no organisation nor repository** (§2.7). `Masks` gives each
owner a name of its own for a run: a team keeps its own without the organisation, and a
person is numbered. A path is shown as it stands.

**A pattern is read by `real_lists/paths.py`, as a line of a list is.** A blank inside
one belongs to it, since a path may hold one and the message shows it bare.
"""

from __future__ import annotations

import hashlib
import re
from typing import TYPE_CHECKING, Any, Iterable, Sequence

from real_drift.lists import Owners
from real_drift.play import each, folders
from real_lists import paths
from rung2.proposers2 import ProposalError, parse_payload

from . import plan

if TYPE_CHECKING:
    from .loop import Notice, Taken

SYSTEM = """You keep the ownership list of a software repository. Each line of the list gives an
owner the files that a pattern matches. When somebody changes a file, its owner is
asked to review the change.

The list was right once. Since then a folder may have been handed over whole, a team
may have been renamed, split or joined to another, a new part may have been given an
owner, or somebody may have been added to a line or taken off it. Nobody has told you
which.

Now and then a reviewer tells you that one file belongs to another owner. They are
never wrong, and they speak of one file at a time. They catch about half of the
mistakes, so that nobody complained of a file does not prove that its owner is right.
And a file that was right months ago may have changed hands since.

YOUR TASK. A reviewer has just named the owner of one file. Say which files go to that
owner along with it: all those that changed hands for the same reason, and no others.
- Too narrow, and the same mistake will come back file by file.
- Too wide, and you take files from owners who had them rightly.

HOW A PATTERN IS WRITTEN
  /src/net/          everything under that folder
  /src/net/http.go   one file
  /src/net/*.go      the files of that kind directly in that folder, and not deeper
  /src/**/tests/     every folder of that name under /src, at any depth
  *.md               the files of that kind anywhere
  *                  everything
There are no exceptions with "!" and no "[ ]". The last line that matches a file
decides it. Your patterns are written just below the line that decides the file now,
so the lines further down go on deciding what they match, and you do not have to
avoid their files. To hand over all that a line decides, repeat its pattern.

WHAT YOU ARE SHOWN
- Owners are written "team:name", or "person-7" for a person. Several joined by " + "
  own a file together, and are one owner. "nobody" means that the file has no owner.
- Only the last 500 changes are remembered, and only what they say is counted.
- "The last changes there" gives up to ten of them in order. "ok" is a change that drew
  no complaint, "named" one where the reviewer named this same owner, the change you are
  asked about included, and "other" one where the reviewer named somebody else. If a
  folder changed hands, about half of the changes after that day are "named", and those
  before it are "ok".

WHEN YOUR ANSWER IS REFUSED. For each reviewer's notice that it puts right, it may take
away at most 60 of the changes remembered that drew no complaint, and at most 2 of those
that came after the first notice for this owner on a file that your lines would decide.
Past either, it is refused.

Answer with one JSON object and nothing else:
{"patterns": ["<pattern>", ...], "why": "<one sentence>"}"""

UNREAD = """That could not be read. Answer with one JSON object and nothing else:
{"patterns": ["<pattern>", ...], "why": "<one sentence>"}
Write at least one pattern, in the form explained above."""

REFUSED = """Refused. Those patterns put right {righted} of the reviewer's notices, and take away {turned}
changes remembered that drew no complaint, {since} of them after the first notice for this
owner on a file that they would decide.

Answer again, with other patterns, in the same form."""



def digest() -> str:
    """What the three texts are, for a record that must not repeat them."""
    return hashlib.sha256("\n\n".join((SYSTEM, UNREAD, REFUSED)).encode()).hexdigest()


# ---------------------------------------------------------------------------
# Owners, counts and names
# ---------------------------------------------------------------------------

class Masks:
    """Each owner's name in a run, by order of appearance."""

    def __init__(self) -> None:
        self.names: dict[str, str] = {}
        self.persons = 0

    def one(self, handle: str) -> str:
        if handle not in self.names:
            if handle.startswith("@") and "/" in handle:
                name = said = "team:" + handle.split("/", 1)[1]
                n, taken = 1, set(self.names.values())
                while name in taken:
                    n += 1
                    name = f"{said}-{n}"
            else:
                self.persons += 1
                name = f"person-{self.persons}"
            self.names[handle] = name
        return self.names[handle]

    def all(self, who: Owners) -> Owners:
        return tuple(map(self.one, who))


def owner(who: Owners) -> str:
    return " + ".join(who) if who else "nobody"


def tally(counts: dict[Owners, int], most: int = plan.SHOWN_OWNERS) -> str:
    """Owners with a count, the largest first."""
    some = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    left = sum(n for _, n in some[most:])
    return ", ".join(f"{n} {owner(w)}" for w, n in some[:most]) + (
        f", {left} of others" if left else "")


def listed(names: Sequence[str], most: int = plan.SHOWN_NAMES) -> str:
    return ", ".join(names[:most]) + (
        f", and {len(names) - most} more" if len(names) > most else "")


def place(folder: str) -> str:
    return f"/{folder}/" if folder else "/"


# ---------------------------------------------------------------------------
# A message
# ---------------------------------------------------------------------------

class Page:
    """The message of one notice, over the arm as it stands."""

    def __init__(self, arm: "Taken", n: "Notice"):
        self.arm, self.n, self.field = arm, n, arm.field
        self.known = arm.field.known[n.j]
        self.path = arm.field.paths[n.k]
        self.decides = arm.decides(self.known)
        self.old = arm.owner[n.k]

    def name(self, who: Owners) -> str:
        return owner(self.arm.masks.all(who))

    def named(self, counts: dict[Owners, int]) -> str:
        return tally({self.arm.masks.all(w): c for w, c in counts.items()})

    def changes(self, region: int) -> str:
        """The last ones there, and what the check counts since the first notice."""
        seen = self.arm.seen(region, self.n.owner, self.n.j)
        marks = " ".join(seen.marks[-plan.SHOWN_CHANGES:])
        more = (f". Since the first notice for them, {self.n.j - seen.first} changes ago: "
                f"{seen.named} notices, {seen.since} with no complaint" if seen.named > 1 else "")
        return f"the last changes there, the oldest first: {marks}{more}"

    def head(self) -> list[str]:
        at, some = self.n.at, self.decides
        by = f"by the line {self.arm.text[at]}" if at < len(some) else "since no line matches it"
        out = [f"THE FILE: /{self.path}", f"IT BELONGS TO: {self.name(self.n.owner)}",
               f"THE LIST GIVES IT TO: {self.name(self.old)}, {by}", ""]
        if at < len(some):
            out += [f"THAT LINE decides {some[at].bit_count()} files",
                    "  " + self.changes(some[at]), ""]
        return out

    def above(self, up: Sequence[str]) -> list[str]:
        out = ["THE FOLDERS ABOVE IT, from its own to the root"]
        for folder in up:
            region = self.field.beneath(folder)
            now = region & self.known
            out.append(f"  {place(folder)}  {now.bit_count()} files, now of: "
                       + self.named(self.arm.split(now)))
            if lately := self.arm.lately(region):
                out.append(f"      changed lately, no complaint, while of: {self.named(lately)}")
            if told := self.arm.told(region & ~(1 << self.n.k)):
                out.append(f"      other files named by the reviewer lately: {self.named(told)}")
            out.append("      " + self.changes(region))
        return out

    def inside(self, title: str, folder: str) -> list[str]:
        """The names a folder holds, its folders first, each with its owner."""
        start = len(folder) + 1 if folder else 0
        kids: dict[str, set[Owners]] = {}
        for k in each(self.field.beneath(folder) & self.known):
            path = self.field.paths[k]
            if len(path) > start:
                name, slash, _ = path[start:].partition("/")
                kids.setdefault(name + slash, set()).add(self.arm.owner[k])
        names = []
        for name, who in sorted(kids.items(), key=lambda x: (not x[0].endswith("/"), x[0])):
            if name.endswith("/"):
                name += f" ({self.name(next(iter(who))) if len(who) == 1 else 'several owners'})"
            names.append(name)
        return ["", f"{title}, {place(folder)}", "  " + listed(names)]

    def lines(self, title: str, some: Iterable[int]) -> list[str]:
        """Those that decide the most files, in the list's own order."""
        some = sorted(some, key=lambda i: -self.decides[i].bit_count())
        if not some:
            return []
        shown, left = sorted(some[:plan.SHOWN_LINES], reverse=True), len(some) - plan.SHOWN_LINES
        return ["", title, *(f"  {self.arm.text[i]}  {self.name(self.arm.rules[i].owner)}  "
                             f"[{self.decides[i].bit_count()} files]" for i in shown),
                *([f"  and {left} more"] if left > 0 else [])]

    def around(self, near: int) -> list[str]:
        """The lines that decide files there, and what else each owner is given."""
        rules, some, new = self.arm.rules, self.decides, self.n.owner
        there = [i for i in range(len(rules)) if some[i] & near]
        shown = set(there)
        others = [i for i in range(len(rules)) if some[i] and i not in shown]
        out = self.lines("THE LINES THAT DECIDE FILES THERE, in the list's order", there)
        out += self.lines(f"WHAT ELSE {self.name(new)} IS GIVEN",
                          [i for i in others if new and rules[i].owner == new])
        out += self.lines("WHAT IS GIVEN TO OWNERS WHO SHARE A NAME WITH THEM",
                          [i for i in others if rules[i].owner != new
                           and set(new) & set(rules[i].owner)])
        return out + self.lines(f"WHAT ELSE {self.name(self.old)} IS GIVEN",
                                [i for i in others if self.old and rules[i].owner == self.old])

    def notices(self) -> list[str]:
        last = sorted(((j, k, who) for k, (j, who) in self.arm.log.last.items() if k != self.n.k),
                      reverse=True)[:plan.SHOWN_NOTICES]
        return ["", "THE REVIEWER'S LATEST NOTICES, the newest first",
                *(f"  ({self.n.j - j} changes ago) /{self.field.paths[k]} belongs to "
                  f"{self.name(who)}" for j, k, who in last)] if last else []

    def text(self) -> str:
        up = folders(self.path)
        out = self.head() + self.above(up) + self.inside("IN ITS FOLDER", up[0])
        if len(up) > 1:
            out += self.inside("AND IN THE ONE ABOVE", up[1])
        out += self.around(self.field.beneath(up[1] if len(up) > 1 else up[0])) + self.notices()
        return "\n".join([*out, "", f"Which files go to {self.name(self.n.owner)}?"])


def message(arm: "Taken", n: "Notice") -> str:
    return Page(arm, n).text()


def refused(righted: int, turned: int, since: int) -> str:
    return REFUSED.format(righted=righted, turned=turned, since=since)


# ---------------------------------------------------------------------------
# What the model writes
# ---------------------------------------------------------------------------

def pattern(said: Any) -> str | None:
    """One pattern as a list's line gives it, or None where GitHub would not take it."""
    if not isinstance(said, str) or not said.strip():
        return None
    bare = re.sub(r"(?<!\\)\s", r"\\ ", said.strip())
    lines, _ = paths.read(bare)
    return lines[0].pattern if len(lines) == 1 else None


def read(text: str | None) -> list[str] | None:
    """An answer's patterns, each once; None where it cannot be read."""
    try:
        got = parse_payload(text or "")
    except (ProposalError, ValueError, RecursionError):
        return None
    some = got.get("patterns") if isinstance(got, dict) else None
    if not isinstance(some, list):
        return None
    out = list(dict.fromkeys(p for p in map(pattern, some) if p is not None))
    return out if 0 < len(out) <= plan.PATTERNS else None
