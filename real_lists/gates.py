"""
The four blocking checks of `PLAN_REAL_LISTS.md` §7. All free, all run by
`--dry-run`, and any failure stops the plan before a figure exists.

  * **`RE-g1`**: the suite is green, the population is the one §1 counted, by
    §7's digests and §1's sizes, and no list spent on drafting is in it.
  * **`RE-g2`**: the readers read what is written. Patterns against the test
    cases of an implementation nobody here wrote, and against every path of a
    small world; firewalls against simulated packets that follow the chains call
    by call.
  * **`RE-g3`**: the statistics are §3's. They give §0's development table back,
    cell by cell, from the abstract form; `plain.py`, which shares no code, gives
    the same from the texts; and the hidden policy gives its known pairs.
  * **`RE-g4`**: the signature.

**NO CHECK PRINTS ANYTHING OF A HELD-OUT LIST BUT §1'S SIZES.** The packets run
on every source, held-out ones among them: they compare two readings of one
table, count no pair, and name a source only where the readings part.

**A clone without the texts can still run the stage** (§9). What needs them is
then left out, the report says so, and the committed lists stand in their place,
held to the digest their own record gives.
"""

from __future__ import annotations

import itertools
import json
import multiprocessing
import os
import random
import time
from dataclasses import dataclass
from typing import Any, Sequence

from grown.gates import run_suite

from . import material, paths, plain, plan, shape, walls

WORKERS = min(8, os.cpu_count() or 1)

# --- the small world of RE-g2 -------------------------------------------------
NAMES = ("a", "b", "ab", "a.c", "b.c", "ab.c")
DEEP = 4
PATTERNS = ("*", "**", "/*", "/**", "*/", "**/*", "a", "/a", "a/", "/a/", "/a/*", "a/*", "a/**",
            "/a/**/", "**/b", "*/b", "a/**/b", "/a/b", "a/b/", "/a/b/", "*.c", "/*.c", "/a/*.c",
            "/a/**/*.c", "a*", "a?", "?.c", "ab.c", "/b/a.c")


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    counts: dict

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]


# ---------------------------------------------------------------------------
# RE-g1: the population
# ---------------------------------------------------------------------------

def spent(population: dict[str, Any], development: Sequence[str]) -> list[str]:
    """What the drafter opened and is in the population all the same: the lists
    themselves, and any other of the same organisations."""
    organisations = {n.split("/")[0].lower() for n in (*development, plan.COUNTED_ONLY)
                     if n not in plan.DEVELOPMENT_WALLS}
    return [r[0] for r in population["ownership"] if r[0].split("/")[0].lower() in organisations] + [
        r[0] for r in population["firewalls"] if r[0] in plan.DEVELOPMENT_WALLS]


def gate_material(tests: dict[str, Any], texts: bool) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    counts: dict[str, Any] = {}
    if texts:
        population, counts = material.population()
        problems += [f"§1's {family}, {name}: {counts[family][name]}, not {want}"
                     for family, wants in plan.SIZES.items() for name, want in wants.items()
                     if counts[family][name] != want]
    elif plan.POPULATION_PATH.exists() and plan.LISTS_PATH.exists():
        population = json.loads(plan.POPULATION_PATH.read_text())
    else:
        return {"what": "the material is the one §1 counted, and the suite is green",
                "suite": tests, "texts": False,
                "problems": problems + [f"neither the texts, in {plan.TEXTS}, nor the committed "
                                        "lists are here"], "passes": False}, counts
    got = {k: material.digest(population[k]) for k in ("ownership", "firewalls")}
    for k, want in (("ownership", plan.OWNERSHIP_SHA), ("firewalls", plan.FIREWALLS_SHA)):
        if got[k] != want:
            problems.append(f"the {k} give {got[k]}, not §7's digest")
    problems += [f"{who} was opened for drafting" for who in spent(population,
                                                                  list(plan.DEVELOPMENT))]
    return {"what": "the material is the one §1 counted, and the suite is green",
            "digests": got, "texts": texts, "suite": tests, "problems": problems,
            "passes": not problems}, counts


# ---------------------------------------------------------------------------
# RE-g2: the readers
# ---------------------------------------------------------------------------

def fixture() -> dict[str, Any]:
    """`hmarr/codeowners`' own cases, at the commit §7 names."""
    cases = [(t["pattern"], path, says)
             for t in json.loads((plan.TEXTS / "patterns.json").read_text())
             for path, says in t["paths"].items()]
    read = [c for c in cases if not set(c[0]) & set("[]\\")]
    return {"cases": len(cases), "read": len(read),
            "but": [[p, path] for p, path, says in read if paths.matches(p, path) != says]}


def small_world() -> tuple[int, list[str]]:
    """Every pair of `PATTERNS`, by the reader and by every path there is."""
    every = ["/".join(p) for k in range(1, DEEP + 1) for p in itertools.product(NAMES, repeat=k)]
    has = {p: {x for x in every if paths.matches(p, x)} for p in PATTERNS}
    wrong = []
    for p, q in itertools.product(PATTERNS, repeat=2):
        if paths.inside(p, q) != (has[p] <= has[q]):
            wrong.append(f"{p} inside {q}: the reader says {paths.inside(p, q)}")
        if paths.overlap(p, q) != bool(has[p] & has[q]):
            wrong.append(f"{p} and {q} overlap: the reader says {paths.overlap(p, q)}")
    return len(PATTERNS) ** 2, wrong


Packet = dict[str, Any]
STATES = ("NEW", "ESTABLISHED", "RELATED", "INVALID", "UNTRACKED")
WITH_PORTS = ("tcp", "udp", "sctp")


def holds(x: walls.Limit, packet: Packet) -> bool:
    """One packet against one condition, read straight."""
    to = x.to
    if x.on in ("src", "dst"):
        found = any(s.version == 4 and s.low <= packet[x.on] <= s.high for s in to)
    elif x.on in ("sport", "dport"):
        found = packet["proto"] in WITH_PORTS and any(s.low <= packet[x.on] <= s.high for s in to)
    elif x.on == "state":
        found = bool(packet["state"] & to)
    elif x.on in ("in", "out"):
        found = packet[x.on].startswith(to[:-1]) if to.endswith("+") else packet[x.on] == to
    elif x.on == "icmp" and to[:1].isdigit():
        kind, _, code = packet["icmp"].partition("/")
        found = (kind, code) == tuple(to.split("/")) if "/" in to else kind == to
    elif x.on in ("proto", "mac"):
        found = packet[x.on] == to
    else:
        found = packet["opaque"].setdefault((x.on, to), packet["coin"].random() < 0.5)
    return found is not x.denied


def packet(rng: random.Random, limits: Sequence[walls.Limit], aim: Sequence[walls.Limit]) -> Packet:
    """A packet of values the rules name, made to meet one rule's conditions."""
    said: dict[str, list[Any]] = {}
    for x in limits:
        said.setdefault(x.on, []).append(x.to)

    def one(on: str, to: Any) -> Any:
        if on in ("src", "dst", "sport", "dport"):
            s = rng.choice(to)
            return rng.choice((s.low, s.high, rng.randint(s.low, s.high)))
        if on == "state":
            return frozenset({rng.choice(sorted(to))} | ({"NEW"} if to <= {"DNAT", "SNAT"} else set()))
        if on in ("in", "out"):
            return to.replace("+", str(rng.randrange(3)))
        if on == "icmp":
            return to if "/" in to else f"{to}/{rng.randrange(3)}"
        return to

    top = {"src": 2 ** 32 - 1, "dst": 2 ** 32 - 1, "sport": 65535, "dport": 65535}
    p: Packet = {on: one(on, rng.choice(said[on])) if on in said and rng.random() < 0.7
                 else rng.randint(0, most) for on, most in top.items()}
    p["state"] = frozenset({rng.choice(STATES)} | ({"DNAT"} if rng.random() < 0.1 else set()))
    for on, other in (("in", "none0"), ("out", "none0"), ("proto", "tcp"), ("icmp", "8/0"),
                      ("mac", "00:00:00:00:00:00")):
        p[on] = one(on, rng.choice(said[on])) if on in said and rng.random() < 0.8 else other
    p["opaque"], p["coin"] = {}, rng
    for x in aim:
        if x.on in p and not x.denied:
            p[x.on] = one(x.on, x.to)
        elif x.on not in p:
            p["opaque"][x.on, x.to] = not x.denied
    return p


def follow(d: walls.Dump, chain: str, p: Packet) -> str | None:
    """What a chain does with a packet, rule by rule and call by call."""
    for said in d.chains.get(chain, []):
        assert not isinstance(said, walls.Unreadable)
        if not all(holds(x, p) for x in said.limits):
            continue
        if said.target in walls.VERDICTS:
            return walls.VERDICTS[said.target]
        if said.target == "RETURN":
            return None
        if said.target in d.policy or said.target in d.chains:
            if done := follow(d, said.target, p):
                return done
    return None


def packets(name: str, text: str) -> tuple[int, int, list[str]]:
    """The packets sent through one dump's readable chains, how many of them
    met two rules, and where the list and the chains part."""
    d, table = walls.dump(text), walls.read(text)
    rng, sent, met, wrong = random.Random(f"17/{name}"), 0, 0, set()
    for chain, rules in table.lists.items():
        every = [x for r in rules for x in r.limits]
        inside = [[walls.inside(a.limits, b.limits) for b in rules] for a in rules]
        apart = [[walls.apart(a.limits, b.limits) for b in rules] for a in rules]
        for _ in range(plan.PACKETS):
            p = packet(rng, every, rng.choice(rules).limits)
            got = [all(holds(x, p) for x in r.limits) for r in rules]
            in_ = [k for k, yes in enumerate(got) if yes]
            sent, met = sent + 1, met + (len(in_) > 2)
            policy = walls.VERDICTS.get(d.policy[chain], walls.ACCEPT)
            if rules[in_[0]].action != (follow(d, chain, p) or policy):
                wrong.add(f"{name}, {chain}: the list and its chains part")
            if any(inside[i][j] and not got[j] for i in in_ for j in range(len(rules))):
                wrong.add(f"{name}, {chain}: a packet leaves a containment")
            if any(apart[i][j] for i in in_ for j in in_):
                wrong.add(f"{name}, {chain}: a packet meets two rules said apart")
    return sent, met, sorted(wrong)


def gate_readers(cases: dict[str, Any] | None, world: tuple[int, list[str]],
                 sent: Sequence[tuple[int, int, list[str]]] | None) -> dict[str, Any]:
    pairs, wrong = world
    problems = list(wrong)
    if cases is not None and cases != plan.FIXTURE:
        problems.append(f"hmarr/codeowners' cases give {cases}, not {plan.FIXTURE}")
    if sent is not None:
        problems += [p for _, _, bad in sent for p in bad]
        if len(sent) != plan.SIZES["firewalls"]["sources"]:
            problems.append(f"{len(sent)} firewall sources, not §1's")
    return {"what": "the readers read what is written", "fixture": cases, "pattern_pairs": pairs,
            "sources": None if sent is None else len(sent),
            "packets": None if sent is None else sum(n for n, _, _ in sent),
            "packets_meeting_two_rules": None if sent is None else sum(n for _, n, _ in sent),
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# RE-g3: the statistics
# ---------------------------------------------------------------------------

def plain_row(name: str) -> tuple:
    if name in plan.DEVELOPMENT_WALLS:
        return plain.wall_row(material.firewall_sources()[name].raw.decode("utf8", "replace"))
    return plain.owned_row(*material.development_owned()[name])


def from_the_form(x: material.Abstract) -> dict[str, Any]:
    """A list's reading after the round trip through the committed form."""
    (back,) = material.unpacked(material.packed([x]))
    return shape.read(back)


def hidden_faults(reads: Sequence[dict[str, Any]]) -> list[str]:
    out = []
    for r, surface in zip(reads, ("space", "arrivals")):
        out += [f"the hidden policy, {k}: {r[k]}, not {plan.HIDDEN[k]}"
                for k in ("nested", "crossing", "violated", "one_order", "action_pairs", "both_ways")
                if r[k] != plan.HIDDEN[k]]
        got = [f"{r[k] / r['contested']:.4f}" for k in ("right_by_counts", "right_by_containment")]
        if got != plan.HIDDEN[surface]:
            out.append(f"the hidden policy, {surface}: {got}, not {plan.HIDDEN[surface]}")
    return out


def gate_statistics(rows: dict[str, tuple], plains: dict[str, tuple] | None,
                    hidden: Sequence[dict[str, Any]]) -> dict[str, Any]:
    problems = [f"no reading of {who}" for who in plan.DEVELOPMENT if who not in rows]
    for whose, them in (("the package", rows), ("the plain version", plains or {})):
        problems += [f"{whose}, {who}, {column}: {a}, not {b}" for who, row in them.items()
                     for column, a, b in zip(plan.TABLE_COLUMNS, row, plan.DEVELOPMENT[who])
                     if a != b]
    problems += hidden_faults(hidden)
    return {"what": "the statistics are §3's: the development table comes back",
            "lists": len(rows), "read_by_the_plain_version": len(plains or {}),
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# What runs, and where
# ---------------------------------------------------------------------------

def do(job: tuple[str, str]) -> Any:
    what, name = job
    if what == "plain":
        return plain_row(name)
    if what == "row":
        return shape.table_row(from_the_form(material.development(name)))
    if what == "packets":
        return packets(name, material.firewall_sources()[name].raw.decode("utf8", "replace"))
    if what == "hidden":
        return from_the_form(material.hidden(name))
    return small_world() if what == "world" else fixture()


def jobs(texts: bool) -> list[tuple[str, str]]:
    """The slowest first."""
    out = [("hidden", "space"), ("hidden", "arrivals"), ("world", "")]
    if texts:
        long = sorted(plan.DEVELOPMENT, key=lambda n: -plan.DEVELOPMENT[n][0])
        out = [("plain", n) for n in long[:2]] + out + [("fixture", "")]
        out += [(what, n) for n in long for what in ("row", "plain")
                if what == "row" or n not in long[:2]]
        out += [("packets", n) for n in material.firewall_sources()]
    return out


def run_all(suite: bool = True) -> Checks:
    texts, t0 = material.present(), time.time()
    todo = jobs(texts)
    with multiprocessing.get_context("spawn").Pool(WORKERS) as pool:
        pending = pool.map_async(do, todo, chunksize=1)
        tests = run_suite() if suite else {"ran": False, "passes": None}
        g1, counts = gate_material(tests, texts)
        done = dict(zip(todo, pending.get()))
    of = lambda what: {n: got for (w, n), got in done.items() if w == what}   # noqa: E731
    rows = of("row")
    if not texts and plan.LISTS_PATH.exists():
        rows = {x["name"]: shape.table_row(shape.read(x)) for x in material.committed()
                if x["name"] in plan.DEVELOPMENT}
    g2 = gate_readers(of("fixture").get("") if texts else None, done["world", ""],
                      list(of("packets").values()) if texts else None)
    g3 = gate_statistics(rows, of("plain") if texts else None,
                         [of("hidden")[s] for s in ("space", "arrivals")])
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(g1, g2, g3, plan.gate_signature(), counts)


def report(c: Checks) -> None:
    for name, g in (("RE-g1", c.g1), ("RE-g2", c.g2), ("RE-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
        if len(g["problems"]) > 12:
            print(f"        - and {len(g['problems']) - 12} more")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    if not c.g1["texts"]:
        print(f"        THE LISTS' TEXTS ARE NOT HERE ({plan.TEXTS}): the digests are of the "
              "committed population, and the fixture, the packets and the plain version did not run")
    print(f"        RE-g2: {c.g2['pattern_pairs']} pairs of patterns; {c.g2['packets']} packets "
          f"over {c.g2['sources']} sources, {c.g2['packets_meeting_two_rules']} of them on two "
          "rules or more")
    print(f"        RE-g3: {c.g3['lists']} development lists, {c.g3['read_by_the_plain_version']} "
          "read twice, and the hidden policy")
    print(f"  RE-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
