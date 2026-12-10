"""
Stage A of `PLAN_FAMILY.md` §7: the design and the references. **Free**, and
gated on the plan's signature: it refuses while §0 is unsigned, before it
measures, builds or writes anything.

It reads the closed records, the frozen texts and the corpus, asks nothing, and
**reads no point's queue**: what it records is the design, the populations, the
closed records' answers and figures, copied with each record's hash, and
`NE-a`'s lines. The exception's tickets are counted, as §0's figure 2 says,
off level 3's text. The blocking checks it runs first read the truth only to
give back the records that published it, and print pass or fail.

  - **The design**: every prompt of every session, both models, with its
    digest, each session's order, and the smoke run's prompts.
  - **The populations**: first match's decisions and tickets, the compile's
    levels, the reviewer's tickets, each run's pool, its cells, its askable
    tickets and its units, and the exception's tickets.
  - **The references**, for `FA-g`: first match's two passes, the compile's
    session and the reviewer's two passes, each record named with its hash;
    their answers, read under their own providers' names as `family/score.py`
    reads them; the rows `FA-g2` gives back, `FM-e`, `FM-d`, `G-a` and `RV-a`,
    copied from the records that own them; and `NE-a`'s lines.
  - **§0's figures, recomputed by `FA-g3`**, and which of them did not come
    back.

    python3 -m family.sample --dry-run
    PYTHONHASHSEED=0 python3 -m family.sample
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from harness.provenance import describe, environment

from first_match import plan as FP
from manual import compile as MC
from manual import plan as MP
from nested import gates as NG
from nested import plan as NP
from reviewer import plan as RP

from . import gates, plan, population, prompts
from . import score as S


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def named(path: Path) -> dict[str, str]:
    return {"record": str(path), "sha256": sha256_of(path)}


def payload_sha16(payload: Any) -> str:
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]


def references(closed: dict[str, Any]) -> dict[str, Any]:
    """The closed records' answers and the rows `FA-g2` gives back, each record
    named with its hash."""
    bp = S.by_pass(closed["first_match"])
    fm_score = json.loads(FP.score_path().read_text())["verdicts"]
    m_score = json.loads(MP.score_path().read_text())["verdicts"]
    rv_score = json.loads(RP.score_path().read_text())["rows"]
    nested = json.loads(NP.SCORE_PATH.read_text())["rows"]["NE-a"]
    compile_rows = sorted(closed["compile"]["rows"], key=lambda r: r["position"])
    return {
        "first_match": {
            "records": {f"pass{k}": named(FP.ask_path(f"pass{k}")) for k in S.PASSES},
            "provider": FP.PROVIDER_NAME,
            "answers": {f"pass{k}": {lane: S.fm_answers(bp, lane, k, FP.PROVIDER_NAME)
                                     for lane in plan.FM_ARMS} for k in S.PASSES},
            "score": named(FP.score_path()),
            "rows": {row: fm_score[row] for row in ("FM-e", "FM-d")}},
        "compile": {
            **named(MP.compile_path("session")),
            "asks": [{"position": r["position"], "level": r["level"],
                      "valid": S.is_valid(r, "compile", None),
                      "rules": len(MC.rules_of(r["payload"])[0]),
                      "payload_sha16": payload_sha16(r["payload"]),
                      "providers": sorted({str(a.get("provider"))
                                           for a in r.get("call_attempts") or []})}
                     for r in compile_rows],
            "score": named(MP.score_path()),
            "rows": {"G-a": m_score["G-a"]}},
        "reviewer": {
            "records": {f"pass{k}": named(RP.ask_path(f"pass{k}")) for k in S.PASSES},
            "provider": RP.PROVIDER_NAME,
            "answers": {f"pass{k}": S.rv_answers(closed["reviewer"][k]["rows"],
                                                 RP.PROVIDER_NAME) for k in S.PASSES},
            "score": named(RP.score_path()),
            "rows": {"RV-a": rv_score["RV-a"]}},
        "nested": {**named(NP.SCORE_PATH),
                   "NE-a": {t: v["line"] for t, v in nested["per_run"].items()}},
    }


def populations(checks: gates.Checks, point: dict[int, int]) -> dict[str, Any]:
    design = checks.design
    pools = {}
    for tag, m in checks.material.items():
        held = set(m["pool"])
        pools[tag] = {"points": m["pool"], "tickets": sorted(t for t, x in point.items()
                                                              if x in held),
                      "cells": m["cells"], "askable": m["askable"], "units": m["units"]}
    return {
        "first_match": {"decisions": len(design.decisions),
                        "tickets": sorted({e.ticket for e in design.decisions.values()}),
                        "prompts_an_arm": len(design.of(plan.REFERENCE, "q"))},
        "compile": {"levels": list(plan.COMPILE_LEVELS), "asks_a_level": plan.COMPILE_ASKS},
        "reviewer": {"tickets": len(design.rv.tickets)},
        "pools": pools,
        "no_pool": gates.no_pool_tickets([{"pool": m["pool"]} for m in checks.material.values()],
                                         point),
        "exception": S.exception_tickets(design.rv.tickets, population.rv_pop.corpus()),
    }


def sample_record(checks: gates.Checks, gate: dict[str, Any]) -> dict[str, Any]:
    design = checks.design
    closed = S.closed_records()
    point = gates.ticket_points(S.MI.space())
    fig = checks.g3["the_figures"]
    lines = {"FA-b": NG.frac(plan.FM_E_LINE), "FA-c": NG.frac(plan.FM_E_LINE),
             "FA-d": NG.frac(plan.G_A_LINE),
             "FA-e": {t: NG.frac(v) for t, v in plan.NE_A_LINE.items()},
             "FA-f": NG.frac(plan.HALF)}
    return {
        "_env": environment(order_seed=plan.ORDER_SEED),
        "plan": str(plan.PLAN),
        "stage": "A",
        "signature": gate,
        "gates": checks.summary(),
        "design": design.summary(),
        "smoke": {"ids": design.sessions["smoke"], "fm_tickets": list(plan.SMOKE_FM),
                  "rv_tickets": list(plan.SMOKE_RV), "compile": list(plan.SMOKE_COMPILE)},
        "texts": {"sha16": prompts.digests(), "fingerprint": prompts.fingerprint()},
        "populations": populations(checks, point),
        "references": references(closed),
        "lines": lines,
        "figures": fig["figures"],
        "figures_not_back": fig["not_back"],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage A of PLAN_FAMILY.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run FA-g1 to FA-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("family/sample.py writes Stage A")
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
