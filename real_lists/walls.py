"""
Firewall tables as lists where the first match decides (`PLAN_REAL_LISTS.md`
§3). One `iptables-save` dump gives up to three lists, its `filter` table's
`INPUT`, `FORWARD` and `OUTPUT`, each closed by its default policy.

A RULE is a tuple of `Limit`s: an attribute, a value and whether it is denied.
Addresses are spans of integers, ports are spans joined where they touch, states
are sets, an interface may end in `+`, and a match this module does not know is
opaque: a value equal only to itself. `inside` and `apart` go limit by limit, so
**neither claims a containment or a separation that is false, and both can miss
one** (§6.4).

A chain another calls is written out in its place. A chain with a conditional
`RETURN`, a `goto`, a target nobody defined or a match that cannot be read is
left out whole, and `Table.left_out` says why.
"""

from __future__ import annotations

import ipaddress
import re
import shlex
from pathlib import Path
from typing import Any, Iterable, NamedTuple, Sequence

ACCEPT, DENY = "accept", "deny"
VERDICTS = {"ACCEPT": ACCEPT, "DROP": DENY, "REJECT": DENY}
CHAINS = ("INPUT", "FORWARD", "OUTPUT")
# targets that mark, count or log a packet and let it go on
GO_ON = frozenset("LOG NFLOG ULOG MARK CONNMARK TCPMSS SET TRACE CLASSIFY DSCP TOS AUDIT CT "
                  "NOTRACK".split())
ATTRIBUTE = {option: name for name, options in {
    "src": "-s --source --src", "dst": "-d --destination --dst", "proto": "-p --protocol",
    "in": "-i --in-interface", "out": "-o --out-interface",
    "dport": "--dport --dports --destination-port --destination-ports",
    "sport": "--sport --sports --source-port --source-ports",
    "state": "--state --ctstate", "icmp": "--icmp-type", "mac": "--mac-source",
}.items() for option in options.split()}
PROTOCOLS = {"1": "icmp", "2": "igmp", "6": "tcp", "17": "udp", "47": "gre", "50": "esp",
             "51": "ah", "58": "ipv6-icmp", "89": "ospf", "132": "sctp", "icmpv6": "ipv6-icmp"}
ICMP = {"echo-reply": "0", "pong": "0", "destination-unreachable": "3",
        "network-unreachable": "3/0", "host-unreachable": "3/1", "protocol-unreachable": "3/2",
        "port-unreachable": "3/3", "fragmentation-needed": "3/4", "source-quench": "4",
        "redirect": "5", "echo-request": "8", "ping": "8", "router-advertisement": "9",
        "router-solicitation": "10", "time-exceeded": "11", "ttl-exceeded": "11",
        "ttl-zero-during-transit": "11/0", "parameter-problem": "12", "timestamp-request": "13",
        "timestamp-reply": "14", "address-mask-request": "17", "address-mask-reply": "18"}
# a translated connection is also in some other state
BESIDE_A_STATE = frozenset({"SNAT", "DNAT"})


class Unreadable(Exception):
    """Why a chain is left out, in a few words."""


class Span(NamedTuple):
    version: int                   # of the address; 0 for ports
    low: int
    high: int


class Limit(NamedTuple):
    on: str
    denied: bool
    to: Any                        # a tuple of `Span`s, a frozenset of states, or a word


class Rule(NamedTuple):
    limits: tuple[Limit, ...]
    action: str


class Table(NamedTuple):
    lists: dict[str, list[Rule]]
    left_out: dict[str, str]


# ---------------------------------------------------------------------------
# One line of a dump
# ---------------------------------------------------------------------------

def address(said: str) -> tuple[Span, ...] | None:
    """A network, or None if it holds every address of its version."""
    if "," in said:
        raise Unreadable("a list of addresses")
    try:
        net = ipaddress.ip_network(said, strict=False)
    except ValueError:
        raise Unreadable("an address") from None
    if net.prefixlen == 0:
        return None
    return (Span(net.version, int(net.network_address), int(net.broadcast_address)),)


def ports(said: str) -> tuple[Span, ...]:
    spans = []
    for part in said.split(","):
        low, _, high = part.partition(":")
        if not low.isdigit() or (high and not high.isdigit()):
            raise Unreadable("a port")
        spans.append((int(low), int(high or low)))
    joined: list[list[int]] = []
    for low, high in sorted(spans):
        if joined and low <= joined[-1][1] + 1:
            joined[-1][1] = max(joined[-1][1], high)
        else:
            joined.append([low, high])
    return tuple(Span(0, low, high) for low, high in joined)


def limit(option: str, denied: bool, said: str) -> Limit | None:
    """One condition, or None if it asks nothing."""
    on = ATTRIBUTE.get(option, option)
    to: Any = said
    if on == "--comment":
        return None
    if on in ("src", "dst"):
        to = address(said)
        if to is None:
            if denied:
                raise Unreadable("no address at all")
            return None
    elif on in ("dport", "sport"):
        to = ports(said)
    elif on == "state":
        to = frozenset("".join(said.split()).split(","))      # one dump wraps inside a word
    elif on == "proto":
        to = PROTOCOLS.get(said.lower(), said.lower())
        if to in ("all", "0") and not denied:
            return None
    elif on == "icmp":
        to = ICMP.get(said, said)
        if to == "any" and not denied:
            return None
    elif on == "mac":
        to = said.lower()
    elif on in ("in", "out") and said == "+" and not denied:
        return None
    return Limit(on, denied, to)


class Said(NamedTuple):
    limits: tuple[Limit, ...]
    target: str | None             # a verdict, a chain, or None
    jumps: bool = True             # False for a `goto`


def line(body: str) -> Said:
    words, limits, denied, k = shlex.split(body), [], False, 0
    while k < len(words):
        word = words[k]
        k += 1
        if word == "!":
            denied = True
        elif word in ("-j", "--jump", "-g", "--goto"):
            if k == len(words):
                raise Unreadable("no target")
            return Said(tuple(limits), words[k], word in ("-j", "--jump"))
        elif word in ("-m", "--match"):
            k += 1
        elif not word.startswith("-"):
            raise Unreadable("a word out of place")
        else:
            if k < len(words) and words[k] == "!":     # the old order, `-s ! 10.0.0.0/8`
                denied, k = True, k + 1
            said = []
            while k < len(words) and words[k] != "!" and not words[k].startswith("-"):
                said.append(words[k])
                k += 1
            found = limit(word, denied, " ".join(said))
            limits += [found] if found else []
            denied = False
    return Said(tuple(limits), None)


# ---------------------------------------------------------------------------
# Containment and separation, limit by limit
# ---------------------------------------------------------------------------

def icmp_within(a: str, b: str) -> bool:
    return a == b or a.startswith(b + "/")


def within(on: str, a: Any, b: Any) -> bool:
    """Every value `a` allows, `b` allows."""
    if on in ("src", "dst", "sport", "dport"):
        return all(any(y.version == x.version and y.low <= x.low and x.high <= y.high for y in b)
                   for x in a)
    if on == "state":
        return a <= b
    if on in ("in", "out") and b.endswith("+"):
        return a.startswith(b[:-1])
    if on == "icmp":
        return icmp_within(a, b)
    return a == b


def separate(on: str, a: Any, b: Any) -> bool:
    """No value is allowed by both, and that much is known."""
    if on in ("src", "dst", "sport", "dport"):
        return all(x.version != y.version or x.high < y.low or y.high < x.low
                   for x in a for y in b)
    if on == "state":
        return not (a & b or (a | b) & BESIDE_A_STATE)
    if on == "icmp" and not (a[0].isdigit() and b[0].isdigit()):
        return False
    return (on in ("proto", "in", "out", "icmp", "mac")
            and not within(on, a, b) and not within(on, b, a))


def follows(limits: Iterable[Limit], asked: Limit) -> bool:
    """One of `limits` is enough for `asked` to hold."""
    for have in limits:
        if have.on != asked.on:
            continue
        if have.denied == asked.denied:
            a, b = (asked.to, have.to) if asked.denied else (have.to, asked.to)
            if within(asked.on, a, b):
                return True
        elif asked.denied and separate(asked.on, have.to, asked.to):
            return True
    return False


def inside(a: Sequence[Limit], b: Sequence[Limit]) -> bool:
    return all(follows(a, asked) for asked in b)


def apart(a: Sequence[Limit], b: Sequence[Limit]) -> bool:
    for x in a:
        for y in b:
            if x.on != y.on or (x.denied and y.denied):
                continue
            if x.denied == y.denied:
                if separate(x.on, x.to, y.to):
                    return True
            else:
                allows, denies = (y, x) if x.denied else (x, y)
                if within(x.on, allows.to, denies.to):
                    return True
    return False


def tidy(limits: Sequence[Limit]) -> tuple[Limit, ...] | None:
    """Without what another limit of the same rule already asks, and None if the
    limits contradict each other."""
    if apart(limits, limits):
        return None
    kept = list(dict.fromkeys(limits))
    k = 0
    while k < len(kept):
        if follows(kept[:k] + kept[k + 1:], kept[k]):
            del kept[k]
        else:
            k += 1
    return tuple(kept)


def longest_prefix(limits: Sequence[Limit]) -> int:
    """§2.5's other count: the bits of the longest network a rule asks for."""
    bits = {4: 32, 6: 128}
    return max((bits[s.version] - (s.high - s.low + 1).bit_length() + 1
                for x in limits if x.on in ("src", "dst") and not x.denied for s in x.to),
               default=0)


# ---------------------------------------------------------------------------
# A dump
# ---------------------------------------------------------------------------

class Dump(NamedTuple):
    policy: dict[str, str]
    chains: dict[str, list[Said | Unreadable]]


def dump(text: str) -> Dump:
    table = text.split("*filter", 1)[1].split("COMMIT", 1)[0]
    policy = dict(re.findall(r"^:(\S+) (\S+)", table, re.M))
    chains: dict[str, list[Said | Unreadable]] = {}
    for chain, body in re.findall(r"^(?:\[\d+:\d+\] )?-A (\S+)(.*)$", table, re.M):
        try:
            said: Said | Unreadable = line(body)
        except Unreadable as why:
            said = why
        except ValueError:
            said = Unreadable("a quote left open")
        chains.setdefault(chain, []).append(said)
    return Dump(policy, chains)


def written_out(d: Dump, chain: str, asked: tuple[Limit, ...], callers: tuple[str, ...]
                ) -> list[Rule]:
    """A chain's rules with the chains it calls in their places."""
    out: list[Rule] = []
    for said in d.chains.get(chain, []):
        if isinstance(said, Unreadable):
            raise said
        limits, target = asked + said.limits, said.target
        if not said.jumps:
            raise Unreadable("a goto")
        if target in VERDICTS:
            out.append(Rule(limits, VERDICTS[target]))
        elif target is None or target in GO_ON:
            continue
        elif target == "RETURN":
            if said.limits:
                raise Unreadable("a conditional RETURN")
            break
        elif target in d.policy or target in d.chains:
            if target in callers:
                raise Unreadable("a chain that calls itself")
            out += written_out(d, target, limits, (*callers, target))
        else:
            raise Unreadable("a target nobody defined")
    return out


def read(text: str) -> Table:
    d = dump(text)
    lists, left_out = {}, {}
    for chain in CHAINS:
        if chain not in d.policy:
            continue
        try:
            rules = written_out(d, chain, (), (chain,))
        except Unreadable as why:
            left_out[chain] = str(why)
            continue
        kept = [Rule(limits, r.action) for r in rules if (limits := tidy(r.limits)) is not None]
        if kept:
            lists[chain] = kept + [Rule((), VERDICTS.get(d.policy[chain], ACCEPT))]
    return Table(lists, left_out)


# ---------------------------------------------------------------------------
# One dump a source
# ---------------------------------------------------------------------------

MONTHS = {m: k for k, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def dated(name: str) -> str:
    """The date a file's name carries, as a key that sorts; empty if none."""
    if m := re.search(r"(20\d\d)-(\d\d)-(\d\d)(?:_(\d\d-\d\d-\d\d))?", name):
        return "".join(m.group(1, 2, 3)) + (m.group(4) or "")
    if m := re.search(r"(\d\d)\.(\d\d)\.(20\d\d)", name):
        return "".join(m.group(3, 2, 1))
    for year, month, form in ((1, 2, r"(20\d\d)[_-]([a-z]{3})"), (2, 1, r"([a-z]{3})_(20\d\d)")):
        if (m := re.search(form, name)) and m.group(month) in MONTHS:
            return f"{m.group(year)}{MONTHS[m.group(month)]:02d}"
    return ""


def is_dump(name: str, text: str) -> bool:
    return ("*filter" in text
            and re.search(r"^(?:\[\d+:\d+\] )?-A ", text, re.M) is not None
            and not ("ip6tables" in name or "NOTRACK" in name or "bash_history" in name
                     or name.endswith((".py", ".sh", ".out.txt"))))


def sources(root: Path) -> dict[str, str]:
    """The file kept of each source, by the source's name (§1)."""
    found: dict[str, list[str]] = {}
    for f in sorted(p for p in root.rglob("*") if p.is_file()):
        name = f.relative_to(root).as_posix()
        if not is_dump(f.name, f.read_text(encoding="utf8", errors="replace")):
            continue
        parts = name.split("/")
        many = parts[0] in ("found_online", "configs_serverfault")
        found.setdefault("/".join(parts[:2]) if many else parts[0], []).append(name)
    return {who: max(names, key=lambda n: (dated(n), n)) for who, names in sorted(found.items())}
