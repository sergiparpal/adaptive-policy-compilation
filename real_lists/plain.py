"""
The same statistics THE LONG WAY, straight from the texts. It is what the
drafter wrote while drafting, put in order. **It shares no code with the rest of
the package**, and `RE-g3` holds the two together on every development list; the
stage reads the shorter held-out ones with it too, and records where they part.

What it does otherwise:
  * a pattern is inside another when none of its canonical paths, a few letters
    for each star and up to some segments for each gap, escapes a regular
    expression of the other; two overlap when a walk over their segments meets;
  * a firewall's conditions are Python's own networks and sets of whole ports;
  * nothing is kept as numbers in between: pairs, files and orders are read off
    the rules themselves.
"""

from __future__ import annotations

import collections
import graphlib
import ipaddress
import itertools
import re
import shlex
from functools import lru_cache

GAP = "<gap>"

# ---------------------------------------------------------------------------
# Ownership files
# ---------------------------------------------------------------------------


def owned_rules(text):
    """(pattern, owners), the line that decides first at the front."""
    out = []
    for raw in text.splitlines():
        said = re.sub(r"(^|\s)#.*$", "", raw).strip()
        if not said:
            continue
        words = re.split(r"(?<!\\)\s+", said)
        pattern = words[0].replace("\\ ", " ")
        if pattern[0] == "!" or any(c in pattern for c in "[]\\") or not pattern.strip("/"):
            continue
        out.append((pattern, frozenset(o.lower() for o in words[1:])))
    return out[::-1]


@lru_cache(None)
def segments(p):
    if p in ("*", "**", "/**", "**/*", "/**/*"):
        return (GAP,)
    names = p.strip("/").split("/")
    out = [] if p[0] == "/" or len(names) > 1 else [GAP]
    for name in names[:-1]:
        out.append(GAP if name == "**" else re.sub(r"\*+", "*", name))
    last = names[-1]
    if last == "**" or p[-1] == "/":
        out += ([] if last == "**" else [re.sub(r"\*+", "*", last)]) + ["*", GAP]
    elif last == "*":
        out.append("*")
    else:
        out += [re.sub(r"\*+", "*", last), GAP]
    return tuple(x for x, before in zip(out, [None, *out]) if not x == before == GAP)


@lru_cache(None)
def pattern_rx(p):
    said = ""
    for x in segments(p):
        if x == GAP:
            said += "(?:[^/]+/)*"
        elif x == "*":
            said += "[^/]+/"
        else:
            said += "".join({"*": "[^/]*", "?": "[^/]"}.get(c, re.escape(c)) for c in x) + "/"
    return re.compile(said + r"\Z")


@lru_cache(None)
def canonical(p, gaps):
    choices = []
    for x in segments(p):
        if x == GAP:
            choices.append([tuple(f"\u03be{k}\u03be" for k in range(n)) for n in range(gaps + 1)])
            continue
        said = {""}
        for c in x:
            grown = ("", "\u03bb", "\u03bb\u03bc\u03bb") if c == "*" else (
                ("\u03bd",) if c == "?" else (c,))
            said = {a + b for a in said for b in grown}
        choices.append([(s,) for s in sorted(said) if s])
    paths = ("/".join(s for part in choice for s in part) for choice in itertools.product(*choices))
    return [x for x in paths if x]


def named(x):
    return x != GAP and not set(x) & set("*?")


@lru_cache(1 << 18)
def owned_inside(p, q):
    a, b = segments(p), segments(q)
    if b == (GAP,):
        return True
    if named(a[0]) and named(b[0]) and a[0] != b[0]:
        return False
    rx = pattern_rx(q)
    return all(rx.match(x + "/") for x in canonical(p, min(len(b) + 1, 4)))


@lru_cache(None)
def globs_meet(a, b):
    """Two globs over one segment allow the same name."""
    if not a or not b:
        return not (a + b).strip("*")
    if a[0] == "*":
        return globs_meet(a[1:], b) or globs_meet(a, b[1:])
    if b[0] == "*":
        return globs_meet(a, b[1:]) or globs_meet(a[1:], b)
    return (a[0] == b[0] or "?" in (a[0], b[0])) and globs_meet(a[1:], b[1:])


@lru_cache(1 << 18)
def owned_meet(p, q):
    def walk(a, b):
        if not a or not b:
            return all(x == GAP for x in a + b)
        if a[0] == GAP:
            return walk(a[1:], b) or walk(a, b[1:])
        if b[0] == GAP:
            return walk(a, b[1:]) or walk(a[1:], b)
        return globs_meet(a[0], b[0]) and walk(a[1:], b[1:])
    return walk(segments(p), segments(q))


def owned_count(p):
    return len([x for x in p.split("/") if x.replace("*", "")])


# ---------------------------------------------------------------------------
# Firewalls
# ---------------------------------------------------------------------------

PLAIN = {"-s": "src", "-d": "dst", "-p": "proto", "-i": "in", "-o": "out", "--dport": "dport",
         "--dports": "dport", "--sport": "sport", "--sports": "sport", "--state": "state",
         "--ctstate": "state", "--icmp-type": "icmp"}
ENDS = {"ACCEPT": True, "DROP": False, "REJECT": False}


def conditions(body):
    """What a line asks, and its target. It knows the options the development
    dumps use, and raises on any other shape it cannot hold."""
    words, asked, no, k = shlex.split(body), [], False, 0
    while k < len(words):
        w = words[k]
        if w == "!":
            no, k = True, k + 1
            continue
        if w == "-j":
            return asked, words[k + 1]
        if w == "-m":
            k += 2
            continue
        if not w.startswith("-") or w in ("-g", "--goto"):
            raise ValueError(f"cannot read {w}")
        k += 1
        value = []
        while k < len(words) and words[k] != "!" and not words[k].startswith("-"):
            value.append(words[k])
            k += 1
        name, value = PLAIN.get(w, w), " ".join(value)
        if name in ("src", "dst"):
            value = ipaddress.ip_network(value, strict=False)
            if not value.prefixlen:
                continue
        elif name in ("dport", "sport"):
            value = frozenset(x for part in value.split(",") for x in range(
                int(part.split(":")[0]), int(part.split(":")[-1]) + 1))
        elif name == "state":
            value = frozenset(value.replace(" ", "").split(","))
        elif name == "--comment":
            continue
        asked.append((name, no, value))
        no = False
    return asked, None


def allows(b, a):
    """All that `a` allows, `b` allows."""
    if isinstance(a, (ipaddress.IPv4Network, ipaddress.IPv6Network)):
        return a.version == b.version and a.subnet_of(b)
    if isinstance(a, frozenset):
        return a <= b
    return a.startswith(b[:-1]) if b.endswith("+") else a == b


def exclude(name, a, b):
    if isinstance(a, (ipaddress.IPv4Network, ipaddress.IPv6Network)):
        return a.version != b.version or not a.overlaps(b)
    if isinstance(a, frozenset):
        return not a & b
    return name in ("proto", "in", "out", "icmp") and not allows(a, b) and not allows(b, a)


def gives(asked, wanted):
    name, no, w = wanted
    for n, m, v in asked:
        if n == name and ((m == no and (allows(v, w) if no else allows(w, v)))
                          or (no and not m and exclude(n, v, w))):
            return True
    return False


def wall_inside(a, b):
    return all(gives(a, x) for x in b)


def wall_meet(a, b):
    for n, m, v in a:
        for k, no, w in b:
            if n == k and ((not m and not no and exclude(n, v, w))
                           or (m != no and (allows(w, v) if no else allows(v, w)))):
                return False
    return True


def wall_lists(text):
    """Each built-in chain, written out, with its default policy at the end."""
    body = text.split("*filter", 1)[1].split("COMMIT", 1)[0]
    policy = dict(re.findall(r"^:(\S+) (\S+)", body, re.M))
    chains = collections.defaultdict(list)
    for chain, rest in re.findall(r"^(?:\[\d+:\d+\] )?-A (\S+)(.*)$", body, re.M):
        chains[chain].append(rest)

    def flat(chain, before):
        for rest in chains[chain]:
            asked, target = conditions(rest)
            if target in ENDS:
                yield before + asked, ENDS[target]
            elif target == "RETURN" and not asked:
                return
            elif target in policy or target in chains:
                yield from flat(target, before + asked)
            elif target not in (None, "LOG", "NFLOG", "ULOG"):
                raise ValueError(f"cannot follow {target}")

    out = []
    for chain in ("INPUT", "FORWARD", "OUTPUT"):
        rules = []
        for asked, action in flat(chain, []) if chain in policy else ():
            if not wall_meet(asked, asked):
                continue
            kept = []
            for x in asked:
                kept += [x] if x not in kept else []
            for x in list(kept):
                rest = [y for y in kept if y is not x]
                if gives(rest, x):
                    kept = rest
            rules.append((tuple(kept), action))
        if rules:
            out.append(rules + [((), ENDS.get(policy[chain], True))])
    return out


# ---------------------------------------------------------------------------
# The table's row
# ---------------------------------------------------------------------------

def one_order(directions):
    graph = collections.defaultdict(set)
    for first, second in directions:
        graph[second].add(first)
    try:
        tuple(graphlib.TopologicalSorter(graph).static_order())
        return True
    except graphlib.CycleError:
        return False


def shape(lists, inside, meet, count):
    """live, overruled, nested, crossing, violated, and whether one order settles."""
    live = overruled = nested = crossing = violated = 0
    directions = set()
    for rules in lists:
        over = [[u for u in rules[:k] if inside(r[0], u[0])] for k, r in enumerate(rules)]
        overruled += sum(any(u[1] != r[1] for u in us) for r, us in zip(rules, over))
        alive = [r for r, us in zip(rules, over) if not us]
        live += len(alive)
        for upper, lower in itertools.combinations(alive, 2):
            if upper[1] == lower[1] or not meet(upper[0], lower[0]):
                continue
            violated += count(upper[0]) <= count(lower[0])
            if inside(upper[0], lower[0]):
                nested += 1
            else:
                crossing += 1
                directions.add((upper[1], lower[1]))
    return (sum(map(len, lists)), live, overruled, nested, crossing, violated,
            one_order(directions) if crossing else None)


def owned_row(text, files):
    rules = owned_rules(text)
    contested = counts = held = 0
    for path in files:
        us = [r for r in rules if pattern_rx(r[0]).match(path + "/")]
        if len({r[1] for r in us}) < 2:
            continue
        contested += 1
        most = max(owned_count(r[0]) for r in us)
        counts += {r[1] for r in us if owned_count(r[0]) == most} == {us[0][1]}
        held += {r[1] for r in us if not any(
            owned_inside(u[0], r[0]) and not owned_inside(r[0], u[0]) for u in us)} == {us[0][1]}
    share = lambda n: f"{n / contested:.3f}" if contested else None      # noqa: E731
    return (*shape([rules], owned_inside, owned_meet, owned_count), contested, share(counts),
            share(held))


def wall_row(text):
    return (*shape(wall_lists(text), wall_inside, wall_meet, len), None, None, None)
