"""
Stage A of `PLAN_HANDED.md`: the references (§8). **Free, and gated**: it refuses
while §0 is unsigned, because what the gate protects is the order of events, not
money (§11 of the plan).

It records, after `HD-g1` to `HD-g3` have passed, §0's figures 1 to 5, each with
whether it came back as §0 declares it:
- 1. every valid compile at levels 2 and 3 of `PLAN_MANUAL.md`'s and
  `PLAN_FAMILY.md`'s records, by class, on both surfaces, and what the same
  reading gives at levels 0 and 1;
- 2. the seed: its rules and edges, its gap by region, prior count, product and
  channel, its wrong arrivals and their reports under every stream, and the
  transcriber's arrivals routed right;
- 3. `PLAN_QUEUE_ALONE.md`'s answers at level 2 at `H14`'s tickets;
- 4. what v1c's round lists against four drafts of `H14`'s region, and what a
  side costs, the sides installed in the list's order;
- 5. `PLAN_PLACEMENT.md`'s v1c runs' escalations and calls.
And the transcriber's and the copier's runs from the seed under every stream, the
half line's reference, and the design: the order of §2.3, the channels, the
streams' digests, and every text's digest and fingerprint.

**It produces nothing adjudicable.** A figure §0 declared that does not come back
is recorded so, and the findings carry an erratum to §0, dated; no band moves.

**Its figures were seen before the signature**, and the record says so in its
`provenance` (`EXTERNAL_REVIEW.md` §3). None of them is a figure of the runs this
plan buys.

    python3 -m handed.sample --dry-run   # the checks; writes nothing
    PYTHONHASHSEED=0 python3 -m handed.sample
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from harness.provenance import describe, environment

from . import ask, gates, plan, protocol, references, run

PROVENANCE = (
    "Figures 1 to 5 were computed while drafting, on 2026-12-11, from the compile records "
    "of PLAN_MANUAL.md and PLAN_FAMILY.md, PLAN_QUEUE_ALONE.md's two passes, PLAN_PLACEMENT.md's "
    "findings, PLAN_CHANNEL.md's draws, the seed and the truth, and were seen before §0's "
    "lines were drawn. The transcriber's arrivals routed right, the gap by channel, the "
    "copier's runs and the transcriber's runs under every stream were computed while the "
    "package was written, on 2026-12-11, after the lines were drawn; the first of them "
    "corrected figure 2's text, by an addition to §0 dated before the signature. This record "
    "recomputes them all and owns them. None of them is a figure of the runs this plan buys.")


def references_record() -> dict[str, Any]:
    drafting = references.drafting_reading()
    streams = ("r1", "r2", "r3", "smoke")
    return {
        "drafting": {**drafting, "as_declared": references.as_declared(drafting)},
        "gap_by_channel": references.gap_by_channel(),
        "transcriber": {s: references.transcriber(s) for s in streams},
        "copier": {s: references.copier(s) for s in streams},
        "half_reference": references.half_reference(),
        "channels": {plan.tag(a, r): plan.channel_of(a, r) for a, r in plan.schedule()},
        "texts_sha16": {arm: protocol.digests(arm) for arm in plan.ARMS},
        "at_once_texts_sha16": ask.digests(),
    }


def not_back(refs: dict[str, Any]) -> list[str]:
    """Every figure §0 declared that did not come back as declared."""
    return [f"drafting {k}" for k, v in refs["drafting"]["as_declared"].items() if not v]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage A of PLAN_HANDED.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run HD-g1 to HD-g3 and stop; writes nothing")
    args = ap.parse_args(argv)

    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("handed/sample.py writes Stage A")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    refs = references_record()
    record = {"_env": environment(), "plan": str(plan.PLAN), "stage": "A",
              "provenance": PROVENANCE, "signature": gate, "gates": checks.summary(),
              "design": run.references_sha16(), "references": refs}
    plan.sample_path().parent.mkdir(parents=True, exist_ok=True)
    plan.sample_path().write_text(json.dumps(record, indent=2, default=str))
    print(f"\nfigures §0 declared that did not come back: {not_back(refs) or 'none'}")
    print(f"\n-> {plan.sample_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
