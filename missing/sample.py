"""
Stage A of `PLAN_MISSING.md`: the references (§8). **Free, and gated**: it refuses
while §0 is unsigned, because what the gate protects is the order of events, not
money (§11 of the plan).

It records, after `MS-g1` to `MS-g3` have passed, §0's figures 1 to 9, each with
whether it came back as §0 declares it:

- 1. the impasses at the defaults' tickets in `PLAN_IMPASSE.md`'s period, and the
  share whole by the text each arm's first call carried at an impasse;
- 2. the whole drafts at the defaults' impasses on the 24 closed runs, what the
  round did with them, and the space where a catch-all over it was born;
- 3. `PLAN_DEFAULT.md`'s asks at the defaults' tickets, and the same weighed by
  how often the loops met each ticket at an impasse;
- 4. how cases 0 and 1 met the 24 bases, and the asks at tickets 1, 50 and 64;
- 5. where each base lost its points, against the rules the crossing defaults
  hold;
- 6. the impasses a first whole draft at `H08` or `H28` would have taken away;
- 7. the rarest queue's escalations by cause;
- 8. the groups, off the text's 29 regions alone, and the 136 tickets by group;
- 9. the schedule.

And the transcriber's figures under every draw, the channel of every run, the
streams, both arms' texts, digests and fingerprints, and the pooled draws of the
prompt each arm's first call sends at an impasse (§5.5).

**It produces nothing adjudicable.** A figure §0 declared that does not come back
is recorded so, and the findings carry an erratum to §0, dated; no band moves.

**Its figures were seen before the signature**, and the record says so in its
`provenance` (`EXTERNAL_REVIEW.md` §3): all nine while drafting, on 2026-12-05,
most before §0's lines were drawn and the rest after. None of them is a figure of
the runs this plan buys.

    python3 -m missing.sample --dry-run   # the checks; writes nothing
    PYTHONHASHSEED=0 python3 -m missing.sample
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from harness.provenance import describe, environment

from reasoned_loop import protocol as p

from . import gates, plan, protocol, references

PROVENANCE = (
    "Figures 1 to 9 were computed while drafting, on 2026-12-05, from the records of "
    "PLAN_PLACEMENT.md, PLAN_WHOLE.md, PLAN_IMPASSE.md, PLAN_REPORTED.md and PLAN_DEFAULT.md, "
    "from level 3's text and from the seed. Figures 1 to 5, 7, 8 and 9 were seen before §0's "
    "lines were drawn; figure 6, the extensions in figure 4, the medians in figure 2 and the "
    "tickets by group in figure 8 were computed after the lines were drawn, before the draft "
    "was committed, and moved no line. The pooled draws were read on 2026-12-05 while the "
    "package was written, after the lines were drawn. This record recomputes them all and "
    "owns them. None of them is a figure of the runs this plan buys.")


def references_record() -> dict[str, Any]:
    drafting = references.drafting_reading()
    order = [list(x) for x in plan.schedule()]
    return {
        "drafting": {**drafting, "as_declared": references.drafting_as_declared(drafting)},
        "groups": references.groups(),
        "the_defaults_from_the_text": references.the_defaults_from_the_text(),
        "transcriber": references.transcriber_figures(),
        "pools": references.pools(),
        "schedule": order, "schedule_as_declared": order == plan.DECLARED["schedule"],
        "channels": {plan.tag(a, r): plan.channel_of(a, r) for a, r in plan.schedule()},
        "streams": {name: {"seed": plan.draw_seed(name), "sha16": plan.draws_digest(name)}
                    for name in plan.STREAMS},
        "texts_sha16": {arm: protocol.digests(arm) for arm in plan.ARMS},
        "fingerprints": {arm: protocol.fingerprint(arm) for arm in plan.ARMS},
        "base_text": p.BLIND_BASE,
        "notice_texts": {"v1n": protocol.NOTICE_BASE, "v1m": protocol.SENTENCE_BASE},
    }


def not_back(refs: dict[str, Any]) -> list[str]:
    """Every figure §0 declared that did not come back as declared."""
    off = [f"drafting {k}" for k, v in refs["drafting"]["as_declared"].items() if not v]
    if not refs["schedule_as_declared"]:
        off.append("schedule")
    return off


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage A of PLAN_MISSING.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run MS-g1 to MS-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("missing/sample.py writes Stage A")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    refs = references_record()
    record = {"_env": environment(), "plan": str(plan.PLAN), "stage": "A",
              "provenance": PROVENANCE, "signature": gate, "gates": checks.summary(),
              "references": refs}
    plan.sample_path().parent.mkdir(parents=True, exist_ok=True)
    plan.sample_path().write_text(json.dumps(record, indent=2, default=str))
    print(f"\nfigures §0 declared that did not come back: {not_back(refs) or 'none'}")
    print(f"\n-> {plan.sample_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
