"""
Stage B of `PLAN_HANDED.md`, its second half: the at-once asks (§2.4, §5.5).
**It spends.** On the proposer's path in the sense `tests/test_oracle_separation.py`
watches: it sends level 2's prose, and the labels arm `l`'s proposer was handed,
read off that arm's own records. Nothing here imports the policy in code.

WHAT AN ASK IS. Under level 2's compile prompt, `PLAN_MANUAL.md`'s shape C,
`manual.prompts.compile_system_prompt(2)`, the model is asked for the whole base
in one answer.
  * `A_l(k)` is handed the labelled tickets of `l`'s run `k`, all of them: the
    run's escalations caused by a reported error, in arrival order, each with
    the queue its report named. The user message is `PLAN_CORRECTIONS.md`'s
    header, one line per ticket and `PLAN_MANUAL.md`'s request, built by
    `corrections.prompts.user_message`, called.
  * `A_0(k)` is handed nothing: its messages are
    `manual.prompts.compile_messages(2)` exactly, the bytes the seed was asked
    with, which `HD-g2` holds to the seed's own row.

THE SESSIONS (§9), each a record of its own, in this order:

  smoke    one `A_0`, after the three smoke runs;
  at_once  the six, after the ninth run, `A_l(k)` and `A_0(k)` alternating,
           `k` from 1 to 3.

An ask whose answer is not valid is asked again, at most twice, as a new ask with
the same messages. **Valid** is `PLAN_CORRECTIONS.md`'s, called: an answer the
pinned provider served, that ended `stop`, and whose payload holds a non-empty
list `rules`, as `manual.compile.rules_of` reads it. What the model wrote is kept
whole, its reasoning included, and never repaired.

THE CLIENT is `PLAN_CORRECTIONS.md`'s at-once asker, called:
`placement.protocol.Asker` with DeepInfra's pin, behind
`reasoned_loop.protocol.Live`, with the at-once budget. The asks go through
`harness/ask_pool.py`, one at a time (`plan.WORKERS`). The breaker stops a
session after `plan.MAX_CONSECUTIVE_FAILURES` failed asks in a row.

THE ORDER OF EVENTS, as `handed/run.py`'s: the signature, what comes before, the
key, the blocking checks, the destination, and only then the client. The console
prints counts.

    python3 -m handed.ask --dry-run
    PYTHONHASHSEED=0 .venv/bin/python -m handed.ask --session smoke
    PYTHONHASHSEED=0 .venv/bin/python -m handed.ask --session at_once
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from harness import ask_pool
from harness.domain import generate_corpus
from harness.provenance import describe, environment
from harness.record_guard import FLAG, or_exit, refuse_overwrite

from authorship import run as erun
from corrections import ask as c_ask
from corrections import prompts as cprompts
from first_match import ask as fm_ask
from manual import prompts as mprompts
from placement import run as pl_run
from queue_alone import prompts as qprompts
from reasoned_loop import protocol as p
from reuse.run import key_check
from rung2.proposers2 import ProposalError

from . import gates, plan

Outage = fm_ask.Outage
STOPS = c_ask.STOPS                     # the breaker, or the rate through every wait
now = pl_run.now
KINDS = ("A_l", "A_0")


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


@lru_cache(maxsize=1)
def corpus() -> tuple:
    return tuple(generate_corpus(plan.N, seed=plan.SEED))


def texts() -> dict[str, str]:
    """The texts an ask sends: level 2's compile prompt, `PLAN_CORRECTIONS.md`'s
    header and `PLAN_MANUAL.md`'s request."""
    return {"compile_prompt": mprompts.compile_system_prompt(plan.LEVEL),
            "header": cprompts.HEADER, "compile_user": mprompts.COMPILE_USER}


def digests() -> dict[str, str]:
    return {k: sha256(v)[:16] for k, v in texts().items()}


# ---------------------------------------------------------------------------
# The labels an `l` run handed its proposer
# ---------------------------------------------------------------------------

NotHanded = c_ask.NotHanded
labelled = c_ask.labelled             # (case, queue) at every reported error, checked


# ---------------------------------------------------------------------------
# The design of a session
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Ask:
    id: str
    session: str
    kind: str                          # "A_l" or "A_0"
    k: int                             # the `l` run, or the number of an `A_0`
    labelled: tuple                    # ((case, queue), ...); empty for `A_0`
    reask: int = 0

    def messages(self) -> list[dict[str, str]]:
        cases = corpus()
        return [{"role": "system", "content": mprompts.compile_system_prompt(plan.LEVEL)},
                {"role": "user", "content": cprompts.user_message(
                    [(cases[i], q) for i, q in self.labelled])}]

    def digest(self) -> str:
        """`PLAN_QUEUE_ALONE.md`'s formula, the one `PLAN_FAMILY.md`'s rows
        carry: so `A_0`'s is the seed's own."""
        m = self.messages()
        return qprompts.digest(m[0]["content"], m[1]["content"])


def ask_id(session: str, kind: str, k: int, reask: int = 0) -> str:
    return f"{session}:{kind}:{k}" + (f":re{reask}" if reask else "")


def sources() -> dict[int, Path]:
    """The `l` records the at-once session reads its labels off."""
    return {k: plan.run_path(plan.LABELLED, k) for k in range(1, plan.REPS + 1)}


def design(session: str, records: dict[int, dict[str, Any]] | None = None) -> list[Ask]:
    """The first pass of a session's asks, in order (§2.4)."""
    if session not in plan.SESSIONS:
        raise ValueError(f"no session {session!r}: {plan.SESSIONS}")
    if session == "smoke":
        return [Ask(ask_id(session, "A_0", 1), session, "A_0", 1, ())]
    records = records or {}
    if sorted(records) != list(range(1, plan.REPS + 1)):
        raise NotHanded(f"the at-once session reads every l run: it has {sorted(records)}")
    out = []
    for k in range(1, plan.PRIOR_ASKS + 1):
        out.append(Ask(ask_id(session, "A_l", k), session, "A_l", k,
                       tuple(labelled(records[k]))))
        out.append(Ask(ask_id(session, "A_0", k), session, "A_0", k, ()))
    return out


def reasks(asks: list[Ask], rows: list[dict[str, Any]], reask: int) -> list[Ask]:
    """The asks of pass `reask`: every ask of the pass before whose answer was
    not valid, asked again with the same messages."""
    valid = {r["id"] for r in rows if r.get("valid")}
    before = [a for a in asks if a.reask == reask - 1]
    return [Ask(ask_id(a.session, a.kind, a.k, reask), a.session, a.kind, a.k, a.labelled,
                reask) for a in before if a.id not in valid]


# ---------------------------------------------------------------------------
# One ask
# ---------------------------------------------------------------------------

validity = c_ask.validity


def row_of(a: Ask, position: int, got: Any, failure: str | None, attempts: list[dict],
           seconds: float) -> dict[str, Any]:
    payload = getattr(got, "payload", None)
    finish = getattr(got, "finish_reason", None)
    served = fm_ask.served_by(attempts)
    why = validity(failure, payload, finish, served)
    return {"session": a.session, "position": position, "id": a.id, "kind": a.kind,
            "k": a.k, "reask": a.reask, "labelled": [list(x) for x in a.labelled],
            "digest": a.digest(), "served_by": served, "valid": why is None,
            "why_invalid": why, "payload": payload, "keys": getattr(got, "keys", None),
            "reasoning": getattr(got, "reasoning", None), "finish_reason": finish,
            "failure": failure, "attempts": len(attempts),
            "retries": getattr(got, "retries", None), "call_attempts": attempts,
            "seconds": round(seconds, 2), "asked_at": now()}


def ask_one(live, position: int, a: Ask, clock=time.monotonic) -> dict[str, Any]:
    t0 = clock()
    try:
        got = live.ask(a.messages())
        failure, attempts = None, list(got.call_attempts or [])
    except STOPS:
        raise
    except ProposalError as exc:
        got, failure = exc, str(exc)[:300]
        attempts = list(getattr(exc, "call_attempts", []) or [])
    return row_of(a, position, None if failure else got, failure, attempts, clock() - t0)


def make_worker(sleep) -> p.Live:
    return p.Live(c_ask.AtOnceAsker(pin=plan.PROVIDER, sleep=sleep))


# ---------------------------------------------------------------------------
# A session
# ---------------------------------------------------------------------------

def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def protocol_header(session: str, sources_sha256: dict[str, str]) -> dict[str, Any]:
    """What a session is asked under, and what its partial file must have been
    written under to be resumed."""
    return json.loads(json.dumps({
        "plan": str(plan.PLAN), "shape": "at once", "level": plan.LEVEL,
        "model": plan.MODEL, "temperature": plan.TEMPERATURE,
        "settings": plan.at_once_settings(), "provider": plan.PROVIDER,
        "call_retry_wait": list(plan.CALL_RETRY_WAIT),
        "rate_limit_wait": list(plan.RATE_LIMIT_WAIT), "seed": plan.SEED, "n": plan.N,
        "workers": plan.WORKERS, "max_reasks": plan.MAX_REASKS, "session": session,
        "sources_sha256": sources_sha256, "texts_sha16": digests()}))


def run_session(session: str, records: dict[int, dict[str, Any]] | None, live_factory,
                partial: Path, header: dict[str, Any]) -> tuple[list, list, list]:
    """Every pass of a session: the first, then up to `plan.MAX_REASKS` passes
    of the asks still without a valid answer. Returns the asks, the rows and
    the hours it resumed at."""
    done, resumed = erun.open_partial(partial, header)
    resumed_at = [now()] if resumed else []
    asks = design(session, records)
    rows = list(done)

    def keep(row: dict[str, Any]) -> None:
        with partial.open("a") as f:
            f.write(json.dumps(row) + "\n")
            f.flush()

    for reask in range(0, plan.MAX_REASKS + 1):
        this = [a for a in asks if a.reask == reask] if reask == 0 else reasks(asks, rows,
                                                                                reask)
        if reask:
            asks += this
        if not this:
            break
        by_id = {a.id: a for a in this}
        rows = ask_pool.run([a.id for a in this], rows,
                            lambda w, pos, aid: ask_one(w, pos, by_id[aid]),
                            live_factory, keep, workers=plan.WORKERS,
                            max_failures=plan.MAX_CONSECUTIVE_FAILURES, outage=Outage)
    rows.sort(key=lambda r: (r["reask"], r["position"]))
    return asks, rows, resumed_at


def first_kept(rows: list[dict]) -> str | None:
    hours = sorted(r["asked_at"] for r in rows if r.get("asked_at"))
    return hours[0] if hours else None


# ---------------------------------------------------------------------------
# What comes before a session
# ---------------------------------------------------------------------------

def smoke_check(path: Path | None = None) -> tuple[bool, str]:
    """The smoke session: its `A_0` valid, every attempt that reached the model
    served by the pinned provider and reasoned. A refusal for the rate is
    counted and not read."""
    path = path or plan.ask_path("smoke")
    if not path.exists():
        return False, f"no smoke session at {path}; run --session smoke first"
    rec = json.loads(path.read_text())
    if rec.get("texts_sha16") != digests() or rec.get("settings") != plan.at_once_settings():
        return False, f"{path} was not asked under these texts and this request"
    rows = rec.get("rows", [])
    if not any(r.get("valid") for r in rows):
        return False, f"{path} holds no valid answer"
    attempts = [a for r in rows for a in r.get("call_attempts") or []]
    limited = sum(1 for a in attempts if a.get("error") == plan.RATE_LIMITED)
    reached = [a for a in attempts if a.get("error") != plan.RATE_LIMITED]
    elsewhere = sorted({a.get("provider") or "none" for a in reached} - {plan.PROVIDER_NAME})
    if elsewhere:
        return False, f"{path} holds attempts served by {elsewhere}: the pin did not hold"
    if not all(fm_ask.reasoned(a) for a in reached):
        return False, f"{path} holds an attempt that did not reason, and every one must"
    return True, (f"{path}: A_0 valid, served by {plan.PROVIDER_NAME}, reasoned; "
                  f"{limited} refusals for the rate")


def turn_check(session: str) -> tuple[bool, str]:
    """§9's order: the three smoke runs, then the smoke session; the nine runs,
    then the at-once session."""
    from . import run as hrun      # the loops' checks; run.py imports this module the same way

    if session == "smoke":
        for arm in plan.SMOKE_ARMS:
            ok, why = hrun.smoke_check(arm)
            if not ok:
                return False, why
        return True, "the three smoke runs passed; the smoke session comes next"
    ok, why = smoke_check()
    if not ok:
        return False, why
    missing = [f"{a} r{r}" for a, r in plan.schedule() if not plan.run_path(a, r).exists()]
    if missing:
        return False, f"the at-once session follows the nine runs; missing {missing}"
    return True, "the nine runs have records; the at-once session comes next"


def refuse(what: str, why: str) -> None:
    sys.exit(f"\nREFUSED: {what} — {why}.\n  Nothing was built, spent or written.\n")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Stage B of PLAN_HANDED.md: the at-once asks (spends).")
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--dry-run", action="store_true",
                       help="run HD-g1 to HD-g3 and stop; spends nothing")
    which.add_argument("--session", choices=plan.SESSIONS, help="one session, in its turn")
    ap.add_argument(FLAG, dest="overwrite_record", action="store_true",
                    help="overwrite a paid record — only if Sergi asked for it")
    args = ap.parse_args(argv)

    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("dry run: no client built, no call made, nothing written")
        return 0 if checks.blocking_pass else 1

    session = args.session
    plan.refuse_unsigned(f"handed/ask.py spends (session {session})")
    ok, why = turn_check(session)
    if not ok:
        refuse(f"session {session}", why)
    print(f"check: {why}")
    ok, why = key_check()
    if not ok:
        refuse("handed/ask.py", why)
    print(f"key check: {why}")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was spent.\n")
    target = or_exit(refuse_overwrite, plan.ask_path(session),
                     overwrite=args.overwrite_record,
                     exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))
    paths = sources() if session == "at_once" else {}
    records = {k: json.loads(path.read_text()) for k, path in paths.items()}
    header = protocol_header(session, {str(path): file_sha256(path) for path in paths.values()})
    partial = plan.ask_partial_path(session)
    started = now()
    print(f"\n{plan.PLAN} · stage B · at-once session {session}: "
          f"{len(design(session, records))} asks, one at a time")
    try:
        asks, rows, resumed_at = run_session(session, records, make_worker, partial, header)
    except STOPS as exc:
        sys.exit(f"\n\nSTOPPED: {exc}.\n  Every answer before it is kept in "
                 f"{partial}; the same command resumes there.\n")
    out = {"_env": environment(), **header, "stage": "B",
           **{f"{k}_text": v for k, v in texts().items()},
           "labelled": {str(k): [list(x) for x in labelled(r)] for k, r in records.items()},
           "gates": checks.summary(), "started_at": started,
           "first_kept": first_kept(rows), "resumed_at": resumed_at,
           "finished_at": now(), "rows": rows}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(out, indent=2, default=str))
    partial.unlink()
    valid = sum(1 for r in rows if r["valid"])
    print(f"\n-> {target}\n  {len(rows)} asks, {valid} valid\n  {describe()}")
    if session == "smoke":
        ok, why = smoke_check(target)
        print(f"\nsmoke check: {'PASS' if ok else 'FAIL'} · {why}")
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
