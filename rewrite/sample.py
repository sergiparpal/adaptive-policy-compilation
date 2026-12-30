"""
Stage A of `PLAN_REWRITE.md` (§8): free. It writes `results_rewrite/sample.json`,
the digest of each of the 48 messages the passes will send, with §1's counts, and
scores nothing. `ask.py` refuses to send a message whose digest is not here.

The blocking checks play the runs and hold them to §1, so the messages are written
from the runs they return, and not from others.

    PYTHONHASHSEED=0 python3 -m rewrite.sample
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from typing import Any

from authorship.run import digest
from harness.provenance import describe, environment

from . import gates, material, plan, texts


def name_of(key: material.Key) -> str:
    arm, who, draw = key
    return f"{arm}:{who}:r{draw}"


def digests(runs: dict[material.Key, material.Run], session: str) -> dict[str, str]:
    """By run: the digest of the messages a session's ask on it sends."""
    return {name_of(k): digest(material.messages(runs[k])) for k in material.keys(session)}


def sampled(checks: gates.Checks) -> dict[str, Any]:
    keys = material.keys(plan.PASSES[0])
    return {"_env": environment(), "plan": str(plan.PLAN), "stage": "A",
            "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "system_prompt": texts.system(), "gates": checks.summary(),
            "messages": len(keys), "digests": digests(checks.runs, plan.PASSES[0]),
            "counts": {name_of(k): material.counted(checks.runs[k]) for k in keys}}


def main(argv: list[str] | None = None) -> int:
    argparse.ArgumentParser(description="Stage A of PLAN_REWRITE.md (free).").parse_args(argv)
    plan.refuse_unsigned("rewrite/sample.py writes the messages' digests")
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    out = sampled(checks)
    plan.OUT.mkdir(parents=True, exist_ok=True)
    plan.SAMPLE_PATH.write_text(json.dumps(out, indent=1, default=str))
    print(f"\n-> {plan.SAMPLE_PATH}: {out['messages']} messages\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
