"""
Stage A of `PLAN_REVIEWER.md` §7: the design and the references. **Free**, and
gated on the plan's signature: it refuses while §0 is unsigned, before it
measures, builds or writes anything.

It reads the bases, the corpus and the closed records, asks nothing, and **reads
no point's queue**: what it records is the design, the material, the comparators
published by `PLAN_NESTED.md` and `PLAN_CORRECTIONS.md`, copied with each
record's hash, what the five compiled bases decide at the tickets without
reading whether they are right, and `PLAN_QUEUE_ALONE.md`'s answers at its 81
plain asks at level 1, for `RV-f`. The blocking checks it runs first read the
truth only to give back the records that published it, and print pass or fail.

  - **The design**: the 1,743 tickets, every ask with its digest, the smoke
    run's tickets and each pass's order.
  - **The material**: each run's pool, its cells, its askable tickets and its
    units, each with its queue, its points, its conditions, its reach under
    keep and the askable cells in it: §0's figure 3 is the head of that list.
  - **The comparators**: §0's lines, and `PLAN_NESTED.md`'s comparators and
    chosen and drawn arms on the arrivals' pool, copied from its record with its
    hash; the five compiled bases, installed, with what each decides at the
    tickets; the catalogue at once, as `PLAN_CORRECTIONS.md`'s record scored it.
  - **The references**: `PLAN_QUEUE_ALONE.md`'s 81 asks, their digests and the
    queues its two passes answered.
  - **§0's figures, recomputed by `RV-g3`**, and which of them did not come back.

    python3 -m reviewer.sample --dry-run
    PYTHONHASHSEED=0 python3 -m reviewer.sample
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from typing import Any

from harness.provenance import describe, environment

from corrections import plan as CP
from manual import instrument as MI
from nested import build as NB
from nested import gates as NG
from nested import plan as NP
from queue_alone import plan as QA

from . import gates, plan, population, prompts, reviewers


def sha256_of(path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def conditions(rule: Any) -> str:
    return " ∧ ".join(f"{c.attr} {c.op} {c.value}" for c in rule.conditions)


def material(tag: str) -> dict[str, Any]:
    """A run's pool, its cells, its askable tickets, and its units, largest
    region first, each with its reach under keep."""
    run = NG.load(tag)
    pool = run.m.pools[plan.POOL]
    by_id = {r.rule_id: r for r in run.engine.rules}
    units = []
    for i, u in enumerate(run.m.units):
        reach, points = run.b.reach(NB.EMPTY, i)
        units.append({"unit": u.name, "queue": u.queue, "points": u.points,
                      "rules": len(u.rules), "conditions": conditions(by_id[u.name]),
                      "reach": {"cells": len(reach), "points": points,
                                "askable_cells": sum(1 for c in reach if c in pool.ticket_of)}})
    units.sort(key=lambda x: (-x["points"], x["unit"]))
    return {"pool": sorted(pool.tickets), "cells": len(pool.ticket_of),
            "askable": reviewers.askable(pool), "units": units}


def oracle_arms(nested: dict[str, Any]) -> dict[str, Any]:
    """`PLAN_NESTED.md`'s chosen and drawn arms on the arrivals' pool, each budget's
    share and the units the chosen arms set aside, as its record holds them."""
    out: dict[str, Any] = {}
    for tag in plan.L_RUNS:
        out[tag] = {}
        for kind in plan.KINDS:
            arms = nested["runs"][tag]["arms"][f"{plan.POOL}|{kind}"]
            ch = arms["chosen"]
            out[tag][kind] = {
                "stopped": ch["stopped"],
                "questions": ch["questions"],
                "chosen": {k: {"share": b["share"],
                               "set_aside": sorted(x["unit"] for x in b["units"]["set_aside"])}
                           for k, b in ch["budgets"].items()},
                "drawn": [{k: b["share"] for k, b in d["budgets"].items()}
                          for d in arms["drawn"]]}
    return out


def compiled(design: population.Design) -> list[dict[str, Any]]:
    """The five compiled bases, installed, and what each decides at the tickets:
    how many it decides, and with which queue, never whether rightly."""
    prior = json.loads(CP.ask_path(plan.COMPILED_SESSION).read_text())
    space, cases = MI.space(), population.corpus()
    out = []
    for row in reviewers.compiled_answers(prior):
        inst = reviewers.compiled_base(row["payload"], space)
        queues = reviewers.compiled_queues(inst, design.tickets, cases)
        out.append({"id": row["id"], "rules": len(inst.rules), "rejected": len(inst.rejected),
                    "decided": sum(1 for q in queues.values() if q is not None),
                    "by_queue": dict(sorted(Counter(q for q in queues.values()
                                                    if q is not None).items()))})
    return out


def references() -> dict[str, Any]:
    """`PLAN_QUEUE_ALONE.md`'s plain asks at level 1: their tickets and digests,
    and what each of its passes answered."""
    qa, sessions = gates.queue_alone_records()
    asks = {k: v for k, v in qa["design"]["asks"].items()
            if v["arm"] == plan.ARM and v["level"] == plan.LEVEL}
    out = {}
    for k, v in sorted(asks.items(), key=lambda kv: kv[1]["ticket"]):
        out[k] = {"ticket": v["ticket"], "digest": v["digest"]}
        for s, rec in sessions.items():
            row = next(r for r in rec["rows"] if r["id"] == k)
            out[k][s] = {"action": row.get("action"), "valid": row.get("valid"),
                         "served_by": row.get("served_by")}
    return {"record": str(QA.sample_path()), "sha256": sha256_of(QA.sample_path()),
            "asks": out}


def sample_record(checks: gates.Checks, gate: dict[str, Any]) -> dict[str, Any]:
    design = checks.design
    nested = json.loads(NP.SCORE_PATH.read_text())
    corrections = json.loads(CP.score_path().read_text())
    fig = checks.g3["the_figures"]
    return {
        "_env": environment(order_seed=plan.ORDER_SEED, shuffle_seed=plan.SHUFFLE_SEED),
        "plan": str(plan.PLAN),
        "stage": "A",
        "signature": gate,
        "gates": checks.summary(),
        "design": design.summary(),
        "texts": {"system_prompt": prompts.SYSTEM_PROMPT, "header": prompts.HEADER,
                  "sha16": prompts.digests(), "fingerprint": prompts.fingerprint()},
        "material": {tag: material(tag) for tag in plan.L_RUNS},
        "comparators": {
            "lines": {row: {t: NG.frac(v) for t, v in line.items()}
                      for row, line in plan.LINES.items()},
            "nested": {"record": str(NP.SCORE_PATH), "sha256": sha256_of(NP.SCORE_PATH),
                       "comparators": nested["comparators"],
                       "arms": oracle_arms(nested)},
            "compiled": compiled(design),
            "catalogue_at_once": {
                "record": str(CP.score_path()), "sha256": sha256_of(CP.score_path()),
                "asks": [x["space"]["fraction"]
                         for x in corrections["CR-g"]["prior"]["0"]["asks"]]},
        },
        "references": references(),
        "figures": fig["figures"],
        "figures_not_back": fig["not_back"],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage A of PLAN_REVIEWER.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run RV-g1 to RV-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("reviewer/sample.py writes Stage A")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    record = sample_record(checks, gate)
    plan.sample_path().parent.mkdir(parents=True, exist_ok=True)
    plan.sample_path().write_text(json.dumps(record, indent=2, default=str))
    print(f"\nfigures §0 declared that did not come back: "
          f"{record['figures_not_back'] or 'none'}")
    print(f"\n-> {plan.sample_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
