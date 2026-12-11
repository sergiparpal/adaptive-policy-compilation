"""
The seed of `PLAN_HANDED.md` (§2.1, §5.1), and the bases built on it.

WHAT THE SEED IS. `PLAN_FAMILY.md`'s deepseek compile of the prose at level 2,
`k = 1`: one row of `results_family/ask_compile.json`, read by its identifier
and held to its payload's digest, over `json.dumps` with sorted keys. It is
installed as `manual/compile.py` installs a compile, called and not edited: each
rule validated as rung 2 validates one, the valid ones added in the answer's
order, then the edges derived from that order.

WHAT IT READS. That record, and nothing of the truth: the install reads the
space and the answer alone. Every run's engine starts here, so
`tests/test_oracle_separation.py` watches this module on the proposer's path.

WHAT IT MARKS. The install numbers the seed's rules `R0001` to `R0026` and gives
each its position in the answer as `born_at`. A birth's `born_at` is its case,
so a seed rule would read as a birth at cases 0 to 25. After the install every
seed rule's `born_at` is `plan.SEED_BORN_AT`, which no case is. The install's
edges stand at the head of the engine's edge log, and a birth's after them.

WHAT A RECORD KEEPS, under `base` (its `seed` is the corpus's, 17). `section`
names the source, the row, the payload's digest,
the rules' identifiers in the order the install made them, their positions in
the answer, what the validator refused, and how many entries of the edge log are
the seed's. `births_view` cuts those rules and entries off a copy of a record,
so that a closed reader which assumes an empty start reads the births alone.
`rebuild` installs the seed again, holds it to the section, and replays the
births and their edges in the record's order, as `edges/rebuild.py` replays a
run from an empty base.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Sequence

from manual import compile as C
from edges.rebuild import Decision, Rebuild, RebuildError, births, edges_by_birth
from fidelity.replay import rule_from
from rung2.engine2 import EDGE_OK, PriorityEngine, Space

from . import plan


class SeedError(Exception):
    """The seed is not the one §2.1 chose, or a record's seed is not it. Nothing
    runs and nothing is scored."""


def payload_digest(payload: Any) -> str:
    return hashlib.sha256(json.dumps(payload, sort_keys=True,
                                     ensure_ascii=False).encode()).hexdigest()


def row(source: Path | None = None) -> dict[str, Any]:
    """The compile's row: one, by its identifier, of the model, level and `k`
    §2.1 names, valid, and with the payload's digest `plan.SEED_SHA256`."""
    source = source or plan.SEED_SOURCE
    rows = [r for r in json.loads(Path(source).read_text()).get("rows", [])
            if r.get("id") == plan.SEED_ID]
    if len(rows) != 1:
        raise SeedError(f"{source} holds {len(rows)} rows {plan.SEED_ID!r}, not one")
    r = rows[0]
    got = (r.get("model"), r.get("level"), r.get("k"), r.get("valid"))
    if got != (plan.SEED_MODEL, plan.SEED_LEVEL, plan.SEED_K, True):
        raise SeedError(f"{plan.SEED_ID} is {got}, not the valid compile §2.1 names")
    if payload_digest(r.get("payload")) != plan.SEED_SHA256:
        raise SeedError(f"{plan.SEED_ID}'s payload is not the one §2.1 chose")
    return r


def raw_rules(source: Path | None = None) -> list[Any]:
    raw, why = C.rules_of(row(source)["payload"])
    if why:
        raise SeedError(f"{plan.SEED_ID}: {why}")
    return raw


def install(space: Space | None = None, raw: list[Any] | None = None) -> C.Installed:
    """The seed, installed by `manual/compile.py`, its rules marked as the
    seed's."""
    inst = C.install(raw_rules() if raw is None else raw, space)
    for r in inst.rules:
        r.born_at = plan.SEED_BORN_AT
    return inst


def engine(space: Space | None = None) -> PriorityEngine:
    return install(space).engine


def section(inst: C.Installed) -> dict[str, Any]:
    """What a record keeps of the seed it started from. **Taken on a fresh
    install, before any case**: `edges` counts the engine's log as it then
    stands, and every birth's edges join that log."""
    return {"source": str(plan.SEED_SOURCE), "id": plan.SEED_ID,
            "payload_sha256": plan.SEED_SHA256,
            "rule_ids": [r.rule_id for r in inst.rules],
            "positions": list(inst.positions),
            "rejected": [dict(x) for x in inst.rejected],
            "edges": len(inst.engine.edge_log),
            "born_at": plan.SEED_BORN_AT}


# ---------------------------------------------------------------------------
# A record, read
# ---------------------------------------------------------------------------

IDENTITY = ("rule_id", "conditions", "action", "born_at", "beats", "loses_to",
            "dropped_edges", "note")


def identity(d: dict[str, Any]) -> str:
    """What makes a rule of a record the rule it is: everything `as_dict`
    keeps but the counts the loop updates as it decides."""
    return json.dumps({k: d.get(k) for k in IDENTITY}, sort_keys=True, ensure_ascii=False)


def seed_ids(record: dict[str, Any]) -> set[str]:
    return set((record.get("base") or {}).get("rule_ids") or [])


def births_view(record: dict[str, Any]) -> dict[str, Any]:
    """A copy of the record without the seed: its rules left out of `rules`,
    and its entries cut off the head of `edge_log`. Every entry cut must join
    two seed rules."""
    sec = record.get("base")
    if not sec:
        raise SeedError("the record keeps no seed section")
    ids, n = set(sec["rule_ids"]), sec["edges"]
    log = list(record.get("edge_log") or [])
    if any(w not in ids or l not in ids for w, l, _ in log[:n]):
        raise SeedError("the head of the edge log is not the seed's")
    out = dict(record)
    out["rules"] = [r for r in record.get("rules", []) if r["rule_id"] not in ids]
    out["edge_log"] = log[n:]
    return out


def held_to(record: dict[str, Any], inst: C.Installed) -> None:
    """The record's seed is the one installed: the same section, and the same
    rules and edges at their head."""
    sec = record.get("base")
    if sec != section(inst):
        raise SeedError("the record's seed section is not the seed's")
    kept = {r["rule_id"]: r for r in record.get("rules", [])}
    for r in inst.rules:
        d = kept.get(r.rule_id)
        if d is None or identity(d) != identity(r.as_dict()):
            raise SeedError(f"the record's {r.rule_id} is not the seed's")
    head = [list(x) for x in (record.get("edge_log") or [])[:sec["edges"]]]
    if head != [list(x) for x in inst.engine.edge_log]:
        raise SeedError("the record's first edges are not the seed's")


def rebuild(record: dict[str, Any], corpus: Sequence, space: Space, *,
            only: set[int] | None = None, on_birth=None) -> Rebuild:
    """`edges.rebuild.rebuild` from the seed: each case decided over the base as
    it stood when it arrived, then the case's birth and its edges, as recorded.
    Every edge must come back with the verdict its record logged. With `only`,
    just those cases are decided; every birth still happens. `on_birth(idx,
    engine)` is called after each birth and its edges, with the base as it then
    stands."""
    inst = install(space)
    held_to(record, inst)
    view = births_view(record)
    born = births(view)
    by_birth = edges_by_birth(view)
    eng = inst.engine
    decisions: dict[int, Decision] = {}
    tried: dict[int, str] = {}
    installed: set[int] = set()
    for idx, case in enumerate(corpus):
        if only is None or idx in only:
            outcome, winner, involved = eng.decide(case)
            decisions[idx] = Decision(
                outcome, winner.rule_id if winner else None,
                winner.action if winner else None, len(involved),
                tuple(r.rule_id for r in involved) if outcome == "CONFLICT" else ())
        d = born.get(idx)
        if d is None:
            continue
        eng.add(rule_from(d), born_at=idx, keep_id=True)
        for e in by_birth.get(idx, []):
            before = e.loser in eng.decl_above.get(e.winner, set())
            got = eng.try_edge(e.winner, e.loser)
            if got != e.verdict:
                raise RebuildError(f"case {idx}: {e.winner} over {e.loser} came back "
                                   f"{got}, the record logged {e.verdict}")
            eng.edge_log.append((e.winner, e.loser, got))
            tried[e.key] = got
            if got == EDGE_OK and not before and e.loser in eng.decl_above.get(e.winner, set()):
                installed.add(e.key)
        if on_birth is not None:
            on_birth(idx, eng)
    return Rebuild(decisions, tried, installed, eng)


def final_engine(record: dict[str, Any], corpus: Sequence, space: Space) -> PriorityEngine:
    """A run's final base `B`, rebuilt from its record, and held to it: the same
    rules, in the same order, with the same edge log."""
    eng = rebuild(record, corpus, space, only=set()).engine
    if ([identity(r.as_dict()) for r in eng.rules]
            != [identity(d) for d in record.get("rules", [])]):
        raise RebuildError("the rebuilt base's rules are not the record's")
    if [list(x) for x in eng.edge_log] != [list(x) for x in record.get("edge_log", [])]:
        raise RebuildError("the rebuilt base's edge log is not the record's")
    return eng
