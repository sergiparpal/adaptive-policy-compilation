"""
The population of `PLAN_REAL_LISTS.md` §1, and THE ABSTRACT FORM of a list (§2.6).

The texts are other people's and stay outside git, in `plan.TEXTS`. What the
repository keeps is which lists were read, with their digests, and each list as
numbers: of every rule its action and its counts, and which rules lie inside
which, which cross, and how many files each set of rules matches. `shape.py`
takes every statistic from that form, so the record reproduces with nothing
fetched.

`ownership` and `firewalls` build the form from the texts, `hidden` from the
hidden policy's extensions over the exhaustive space. **Nothing here builds the
form of a held-out list but `held_out`**, which `score.py` alone calls, behind
the plan's signature.
"""

from __future__ import annotations

import gzip
import hashlib
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from harness.ceiling_check import build_rules
from harness.default_rule_control import effective_specificity
from rung2.engine2 import Space, strictly_below
from sensitivity.measure import CorpusUniverse

from . import paths, plan, walls

OWNERSHIP, FIREWALL, HIDDEN = "ownership", "firewall", "hidden"
WHERE = {"a": ".github/CODEOWNERS", "b": "CODEOWNERS", "c": "docs/CODEOWNERS"}   # GitHub's order

Abstract = dict[str, Any]


def digest(rows: Any) -> str:
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


# ---------------------------------------------------------------------------
# The texts
# ---------------------------------------------------------------------------

class Owned(NamedTuple):
    """One ownership file and the files of its repository."""
    name: str
    commit: str
    path: str
    blob: str
    text: str
    listed: bytes                  # the repository's files, one a line
    truncated: bool

    @property
    def row(self) -> list[Any]:
        return [self.name, self.commit, self.path, self.blob,
                hashlib.sha256(self.listed).hexdigest(), self.truncated]

    @property
    def files(self) -> list[str]:
        return self.listed.decode("utf8", "surrogatepass").split("\n")


class Kept(NamedTuple):
    """The dump kept of one firewall source."""
    name: str
    file: str
    raw: bytes

    @property
    def table(self) -> walls.Table:
        return walls.read(self.raw.decode("utf8", "replace"))


def present() -> bool:
    """The texts are on this machine."""
    return all((plan.TEXTS / x).exists() for x in ("held/heads.json", "codeowners_dev", "netnet",
                                                   "patterns.json"))


@lru_cache(maxsize=None)
def heads() -> dict[str, Any]:
    return json.loads((plan.TEXTS / "held/heads.json").read_text())


def owned(name: str) -> Owned:
    head = heads()[name]
    key = next(k for k in WHERE if head[k] and head[k].get("text") is not None)
    raw = gzip.decompress((plan.TEXTS / f"held/{name.replace('/', '__')}.files.gz").read_bytes())
    said, _, listed = raw.partition(b"\n")
    return Owned(name, head["defaultBranchRef"]["target"]["oid"], WHERE[key], head[key]["oid"],
                 head[key]["text"], listed, json.loads(said)["truncated"])


def development_owned() -> dict[str, tuple[str, list[str]]]:
    """The ownership lists spent on drafting: the text and the files of each."""
    out = {}
    for f in sorted((plan.TEXTS / "codeowners_dev").glob("*.json")):
        d = json.loads(f.read_text())
        out[d["repo"]] = (d["text"], d["files"])
    return out


@lru_cache(maxsize=None)
def firewall_sources() -> dict[str, Kept]:
    root = plan.TEXTS / "netnet"
    return {who: Kept(who, f, (root / f).read_bytes()) for who, f in walls.sources(root).items()}


@lru_cache(maxsize=None)
def held_firewalls() -> tuple[str, ...]:
    """The sources a row reads: not spent, and with a chain that can be read."""
    return tuple(who for who, k in firewall_sources().items()
                 if who not in plan.DEVELOPMENT_WALLS and k.table.lists)


# ---------------------------------------------------------------------------
# The population: which lists, their digests and §1's sizes
# ---------------------------------------------------------------------------

def quartiles(xs: Sequence[int]) -> list[int]:
    """Least, the three quartiles and most, each a value of the sample."""
    xs = sorted(xs)
    return [*(xs[int(len(xs) * q)] for q in (0, 0.25, 0.5, 0.75)), xs[-1]]


def population() -> tuple[dict[str, Any], dict[str, Any]]:
    """The lists' rows as §7's digests take them, and §1's sizes. No two rules
    are compared here."""
    rows, rules, owners, files, refused = [], [], [], [], 0
    for name in sorted(heads()):
        o = owned(name)
        lines, bad = paths.read(o.text)
        rows.append(o.row)
        rules.append(len(lines))
        owners.append(len({x.owners for x in lines}))
        files.append(o.listed.count(b"\n") + 1)
        refused += bad
    found = firewall_sources()
    tables = {who: k.table for who, k in found.items() if who not in plan.DEVELOPMENT_WALLS}
    read = {who: t for who, t in tables.items() if t.lists}
    kept = [[who, found[who].file, hashlib.sha256(found[who].raw).hexdigest(), sorted(t.lists)]
            for who, t in read.items()]
    chains = [len(rules) for t in read.values() for rules in t.lists.values()]
    sizes = {
        "ownership": {"lists": len(rows), "rules": quartiles(rules),
                      "owner_sets": quartiles(owners), "files": quartiles(files),
                      "one_owner_set": sum(x < 2 for x in owners),
                      "truncated": sum(r[-1] for r in rows), "refused_lines": refused},
        "firewalls": {"sources": len(found), "unreadable": len(tables) - len(read),
                      "lists": len(read), "chains": len(chains), "rules": quartiles(chains),
                      "with_a_chain_left_out": sum(bool(t.left_out) for t in read.values())},
    }
    return {"ownership": rows, "firewalls": kept}, sizes


# ---------------------------------------------------------------------------
# The abstract form
# ---------------------------------------------------------------------------

def numbered(actions: Sequence[Any]) -> list[int]:
    """Actions as integers, in the order they first appear."""
    seen: dict[Any, int] = {}
    return [seen.setdefault(a, len(seen)) for a in actions]


def related(actions: Sequence[int], pairs: Iterable[tuple[int, int]],
            inside: Callable[[int, int], bool], overlap: Callable[[int, int], bool]
            ) -> dict[str, list[list[int]]]:
    """How the rules of a list meet, upper rule first: the lower inside the
    upper (`covers`), the upper inside the lower (`within`), and neither, with
    different actions (`crosses`). `pairs` come in order.

    A row is `[upper, lower, how many in a row, lower, how many, ...]`, so that a
    list whose rules all meet stays small."""
    out: dict[str, list[list[int]]] = {"covers": [], "within": [], "crosses": []}

    def add(kind: str, i: int, j: int) -> None:
        rows = out[kind]
        if not rows or rows[-1][0] != i:
            rows.append([i, j, 1])
        elif rows[-1][-2] + rows[-1][-1] == j:
            rows[-1][-1] += 1
        else:
            rows[-1] += [j, 1]

    for i, j in pairs:
        if not overlap(i, j):
            continue
        lower, upper = inside(j, i), inside(i, j)
        if lower:
            add("covers", i, j)
        if upper:
            add("within", i, j)
        if not lower and not upper and actions[i] != actions[j]:
            add("crosses", i, j)
    return out


def every(n: int) -> Iterable[tuple[int, int]]:
    return ((i, j) for i in range(n) for j in range(i + 1, n))


def candidates(patterns: Sequence[str]) -> Iterable[tuple[int, int]]:
    """The pairs of patterns, upper first, whose fixed starts do not already
    part them."""
    starts = [paths.start(p) for p in patterns]
    for i, a in enumerate(starts):
        for j in range(i + 1, len(starts)):
            b = starts[j]
            if a and b and a[0] != b[0]:
                continue
            n = min(len(a), len(b))
            if a[:n] == b[:n]:
                yield i, j


def ownership(name: str, text: str, files: Sequence[str], truncated: bool = False) -> Abstract:
    lines, refused = paths.read(text)
    lines = lines[::-1]            # the last match decides, so the last line comes first
    patterns = [x.pattern for x in lines]
    actions = numbered([x.owners for x in lines])
    met = related(actions, candidates(patterns),
                  lambda i, j: paths.inside(patterns[i], patterns[j]),
                  lambda i, j: paths.overlap(patterns[i], patterns[j]))
    return {"name": name, "family": OWNERSHIP, "refused": refused, "truncated": truncated,
            "chains": [{"actions": actions, "counts": [paths.count(p) for p in patterns],
                        "others": [len(p) for p in patterns],
                        "loose": [int(paths.loose(p)) for p in patterns], **met}],
            "files": [[n, list(ks)] for ks, n in sorted(paths.groups(patterns, files).items())],
            "files_in_all": len(files)}


def firewall(name: str, table: walls.Table) -> Abstract:
    chains = []
    for chain, rules in table.lists.items():
        limits = [r.limits for r in rules]
        actions = [int(r.action == walls.ACCEPT) for r in rules]
        n = len(rules)
        met = related(actions, every(n),
                      lambda i, j: walls.inside(limits[i], limits[j]),
                      lambda i, j: not walls.apart(limits[i], limits[j]))
        chains.append({"chain": chain, "actions": actions, "counts": [len(x) for x in limits],
                       "others": [walls.longest_prefix(x) for x in limits], **met})
    return {"name": name, "family": FIREWALL, "left_out": table.left_out, "chains": chains}


def hidden(surface: str = "space") -> Abstract:
    """The hidden policy read as the lists are, and the points of a surface in
    the place of files. Containment is over the space either way."""
    rules = build_rules()
    space = Space()
    over = space if surface == "space" else CorpusUniverse()
    exts = [space.extension(r.conditions) for r in rules]
    n = len(rules)
    actions = numbered([r.action for r in rules])
    met = related(actions, every(n),
                  lambda i, j: exts[i] == exts[j] or strictly_below(exts[i], exts[j]),
                  lambda i, j: bool(exts[i] & exts[j]))
    columns = [bin(over.extension(r.conditions))[2:].zfill(over.n) for r in rules]
    points = Counter(zip(*columns))
    counts = [effective_specificity(r) for r in rules]
    return {"name": f"the hidden policy, {surface}", "family": HIDDEN,
            "chains": [{"actions": actions, "counts": counts, "others": counts, **met}],
            "files": sorted([k, [i for i, bit in enumerate(bits) if bit == "1"]]
                            for bits, k in points.items() if "1" in bits),
            "files_in_all": over.n}


# ---------------------------------------------------------------------------
# Every list of a kind
# ---------------------------------------------------------------------------

def development(name: str) -> Abstract:
    """One of the 23 lists the drafter read whole."""
    if name in plan.DEVELOPMENT_WALLS:
        return firewall(name, firewall_sources()[name].table)
    return ownership(name, *development_owned()[name])


def held_names() -> list[tuple[str, str]]:
    """The 184 held-out lists, the longest first."""
    long = sorted(heads(), key=lambda n: -len(owned(n).text))
    return [*((OWNERSHIP, n) for n in long), *((FIREWALL, n) for n in held_firewalls())]


def held_out(job: tuple[str, str]) -> Abstract:
    """ONE HELD-OUT LIST, its rules compared. `score.py` alone calls this, after
    the gate."""
    family, name = job
    if family == FIREWALL:
        return firewall(name, firewall_sources()[name].table)
    o = owned(name)
    return ownership(name, o.text, o.files, o.truncated)


def packed(lists: Sequence[Abstract], **head: Any) -> bytes:
    """The abstract form as it is committed: a line that says what it is, and
    then a list a line."""
    said = "\n".join(json.dumps(x, separators=(",", ":"), sort_keys=True) for x in (head, *lists))
    return gzip.compress(said.encode(), mtime=0)


def unpacked(raw: bytes) -> list[Abstract]:
    return [json.loads(x) for x in gzip.decompress(raw).decode().split("\n")[1:]]


def committed(path: Path = plan.LISTS_PATH) -> list[Abstract]:
    return unpacked(path.read_bytes())
