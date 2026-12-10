"""
Stage B of `PLAN_FAMILY.md`: the asks. **The only module of the plan that
spends.** On the askers' path: no row carries a label, and nothing here imports
the policy (§0, *Which side had the labels*).

It asks the three closed asks' prompts of both models, in one seeded order a
session (§2.4): `tencent/hy3` pinned to Tencent's fp8 endpoint and
`deepseek/deepseek-v4-flash` to DeepInfra's, each with fallbacks off (§2.6),
under the closed requests with the model and the pin replaced
(`family/askers.py`). The sessions are §1's: the smoke run, then `fm1`, `fm2`,
`compile`, `rv1` and `rv2`, one after the other.

This module makes no call of its own. Each asker carries `harness.call_record`'s
recorder, and every row keeps what each attempt said about itself.

AN ANSWER IS VALID AS §0 SAYS, through `plan.valid`: first match's and the
reviewer's name one of the eight queues, a compile holds a non-empty list
`rules`, and each came back, after its retries, from its model's pinned
provider, under the name §0's flag reads. What the model wrote is kept whole,
its reasoning included, and never repaired.

THE RE-ASKS (§1). After a reviewer session's asks, every ticket of either model
whose answer is not valid is asked again with the same messages, as a new ask,
at most `plan.MAX_REASKS` times. Each ticket then holds at most one valid answer
a model, and the record marks it `read`: it is the one that model's reviewer
reads. A ticket with none abstains, and the record lists it. First match and the
compile keep their retries within an ask, and no re-ask: their one answer is
read when it is valid.

THE ASKS GO THROUGH `harness/ask_pool.py` (§2.5), at most `plan.WORKERS` at a
time, each worker with an asker, a client and a recorder for each model and lane
the session asks. They are asks: nothing an answer says is installed, executed
or shown to a later ask. As that module asks of any plan that uses it, the
record keeps the workers, the seconds are read at that concurrency, the smoke
run measures the pace and the refusals for the rate, and a refusal there sends
the sessions to one ask at a time. The breaker stops a session after
`plan.MAX_CONSECUTIVE_FAILURES` failed asks in a row, read in the order the asks
come back.

THE CONSOLE PRINTS COUNTS AND HOURS, NEVER AN ANSWER (`PLAN_DECIDED.md`'s
lesson): how many asks are kept, of how many, the re-ask round and how many were
invalid. The summary at the end gives asks, failures and re-asks by model, and
no queue.

THE ORDER OF EVENTS IS THE POINT (§8 of the plan), and nothing that costs is
built before the thing that could forbid it has spoken:

  1. `--dry-run` runs `FA-g1` to `FA-g3` and stops. It never builds a client
     and never needs the key.
  2. The signature (`FA-g4`). While `PLAN_FAMILY.md` carries a blank signature
     line this module exits here, before the checks, the destination or a
     client. No flag skips it.
  3. The turn: each session after the one before it, every one after a smoke
     record whose check passes (§8).
  4. The key, read off OpenRouter's key endpoint by `reuse.run.key_check`,
     called and not copied. A management key answers 200 there and cannot call
     a model.
  5. `FA-g1` to `FA-g3`, blocking. Then Stage A's record must hold the same asks,
     digests and sessions the checks just rebuilt.
  6. The destination: a paid record is never overwritten
     (`harness/record_guard.py`). The flag that would is not typed without Sergi
     asking.
  7. The clients, a worker's for each model and lane, and the calls.

A SESSION THAT DIES KEEPS WHAT IT PAID FOR, through `PLAN_FIDELITY.md`'s partial
file, called through `first_match.ask`: every row is appended as it arrives,
whole, with its own seconds, and the same command resumes there. A run of failed
asks stops the session without recording them, and so does a call refused for
the rate through every wait: an outage is not answers. **A reviewer pass of both
models outlives a background command of the agent's harness**: who launches the
sessions is Sergi's choice (§2.10).

    python3 -m family.ask --dry-run
    PYTHONHASHSEED=0 .venv/bin/python -m family.ask --session smoke
    PYTHONHASHSEED=0 .venv/bin/python -m family.ask --session fm1
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any, Callable

from harness import ask_pool
from harness.provenance import describe, environment
from harness.record_guard import FLAG, or_exit, refuse_overwrite

from authorship import run as erun
from first_match import ask as fm_ask
from reasoned_loop import plan as rl_plan
from reuse.run import key_check
from rung2.proposers2 import ProposalError

from . import askers, gates, plan, population, prompts

# `PLAN_FIDELITY.md`'s, through `PLAN_FIRST_MATCH.md`'s, called: the partial file,
# the breaker, the hour, and what a response says about itself.
Outage = fm_ask.Outage
open_partial = fm_ask.open_partial
now = fm_ask.now
served_by = fm_ask.served_by
reasoned = fm_ask.reasoned
STOPS = (fm_ask.Outage, erun.Outage)   # failures in a row, or the rate through every wait


def protocol() -> dict[str, Any]:
    """What every session of the plan is asked under. A record that departs from
    it was not produced by this plan's protocol."""
    return {"plan": str(plan.PLAN), "models": dict(plan.MODELS), "pins": plan.PINS,
            "provider_names": dict(plan.PROVIDER_NAMES), "temperature": plan.TEMPERATURE,
            "settings": {lane: plan.settings(lane) for lane in plan.LANES},
            "fm_level": plan.FM_LEVEL, "rv_level": plan.RV_LEVEL,
            "compile_levels": list(plan.COMPILE_LEVELS), "compile_asks": plan.COMPILE_ASKS,
            "max_retries": plan.MAX_RETRIES, "call_retry_wait": list(plan.CALL_RETRY_WAIT),
            "rate_limit_wait": list(rl_plan.RATE_LIMIT_WAIT), "max_reasks": plan.MAX_REASKS,
            "order_seed": plan.ORDER_SEED, "seed": plan.SEED, "n": plan.N,
            "texts_sha16": prompts.digests(), "fingerprint": prompts.fingerprint()}


def protocol_header(session: str, sample_sha256: str, workers: int) -> dict[str, Any]:
    """What a session's partial file must have been written under to be resumed."""
    return json.loads(json.dumps({"protocol": protocol(), "session": session,
                                  "sample_sha256": sample_sha256, "workers": workers}))


def sample_sha256(path: Path | None = None) -> str:
    return hashlib.sha256((path or plan.sample_path()).read_bytes()).hexdigest()


# ---------------------------------------------------------------------------
# Step 3: the turn
# ---------------------------------------------------------------------------

def under_protocol(rec: dict[str, Any]) -> dict[str, Any]:
    return {k: rec.get(k) for k, v in json.loads(json.dumps(protocol())).items()
            if rec.get(k) != v}


def reached_the_model(attempt: dict[str, Any]) -> bool:
    return attempt.get("error") != plan.RATE_LIMITED


def refusals_in(path: Path) -> int:
    """The attempts of a session refused for the rate."""
    rec = json.loads(path.read_text())
    return sum(1 for r in rec.get("rows", []) for a in r.get("call_attempts") or []
               if a.get("error") == plan.RATE_LIMITED)


def workers_for(session: str) -> int:
    """§2.5: `plan.WORKERS` at a time, unless the smoke run met a refusal for the
    rate on either pin; then one ask at a time."""
    if session == "smoke":
        return plan.WORKERS
    smoke = plan.ask_path("smoke")
    return 1 if smoke.exists() and refusals_in(smoke) else plan.WORKERS


def smoke_check(path: Path | None = None) -> tuple[bool, str]:
    """§8: every smoke prompt holds a valid answer of its model; every attempt
    that reached a model was served by its pin, under the name §0's flag reads;
    the on lanes reasoned and ended `stop`. The off lanes' reasoning is reported
    and does not fail the check. A refusal for the rate is counted and not read,
    and sends the sessions to one ask at a time."""
    path = path or plan.ask_path("smoke")
    if not path.exists():
        return False, f"no smoke record at {path}; run --session smoke first"
    rec = json.loads(path.read_text())
    wrong = under_protocol(rec)
    if wrong:
        return False, f"{path} was not produced under this protocol: {sorted(wrong)}"
    rows = rec.get("rows", [])
    held = {(r["model"], r["prompt"]) for r in rows if r.get("valid")}
    design = population.build()
    missing = [i for i in design.sessions["smoke"]
               if (design.asks[i].model, design.asks[i].prompt) not in held]
    if missing:
        return False, f"{path} holds no valid answer at {len(missing)} of its prompts"
    limited = 0
    off_reasoned: Counter = Counter()
    for r in rows:
        name = plan.provider_name(r["model"])
        attempts = r.get("call_attempts") or []
        limited += sum(1 for a in attempts if not reached_the_model(a))
        reached = [a for a in attempts if reached_the_model(a)]
        elsewhere = sorted({a.get("provider") or "none" for a in reached} - {name})
        if elsewhere:
            return False, (f"{path} holds attempts of {r['model']} served by {elsewhere}, "
                           f"not by {name}: the pin did not hold")
        if r["lane"] in plan.ON:
            if not all(reasoned(a) for a in reached):
                return False, f"{r['id']} holds an attempt that did not reason, and every one must"
            ended = sorted({str(a.get("finish_reason")) for a in reached} - {"stop"})
            if ended:
                return False, f"{r['id']} holds attempts that ended {ended}: the budget must fit"
        else:
            off_reasoned[r["model"]] += sum(1 for a in reached if reasoned(a))
    later = (f"{limited} refusals for the rate at {plan.WORKERS} workers: the sessions run "
             "one ask at a time" if limited else "no refusal for the rate")
    off = ", ".join(f"{m} {off_reasoned[m]}" for m in plan.KEYS)
    return True, (f"{path}: a valid answer at each prompt, every attempt that reached a model "
                  f"served by its pin, the on lanes reasoned and ended `stop`; off-lane attempts "
                  f"that reasoned: {off}; {later}")


def turn_check(session: str) -> tuple[bool, str]:
    """The smoke run first, then `fm1`, `fm2`, `compile`, `rv1` and `rv2`."""
    if session == "smoke":
        return True, "the smoke run comes first"
    ok, why = smoke_check()
    if not ok:
        return False, why
    previous = plan.BEFORE[session]
    if previous != "smoke":
        path = plan.ask_path(previous)
        if not path.exists():
            return False, f"no record of {previous} at {path}; {session} comes after it"
        wrong = under_protocol(json.loads(path.read_text()))
        if wrong:
            return False, f"{path} was not produced under this protocol: {sorted(wrong)}"
    return True, f"{why}; {session} comes after {previous}"


# ---------------------------------------------------------------------------
# Step 5: Stage A's record is the design the checks rebuilt
# ---------------------------------------------------------------------------

def sample_matches(design: population.Design, path: Path | None = None) -> tuple[bool, str]:
    path = path or plan.sample_path()
    if not path.exists():
        return False, f"no Stage A record at {path}; run family.sample first"
    rec = json.loads(path.read_text()).get("design", {})
    summary = json.loads(json.dumps(design.summary()))
    for key in ("asks", "sessions"):
        if rec.get(key) != summary[key]:
            return False, f"{path} holds other {key} than the ones rebuilt now"
    return True, f"{path}: the same asks, digests and sessions"


# ---------------------------------------------------------------------------
# Step 7: the clients, and the calls
# ---------------------------------------------------------------------------

def worker_factory(session: str) -> Callable[[Callable[[float], None]], dict]:
    """`harness/ask_pool.py`'s `make_worker` for a session: each worker's askers,
    one for each model and lane, built only after steps 2 to 6."""
    def make_worker(sleep: Callable[[float], None]) -> dict:
        return askers.worker(session, sleep=sleep)
    return make_worker


def row_of(session: str, position: int, a: prompts.Ask, got: Any, failure: str | None,
           attempts: list[dict], seconds: float) -> dict[str, Any]:
    payload = getattr(got, "payload", None)
    by = served_by(attempts)
    return {"session": session, "position": position, "id": a.id, "model": a.model,
            "lane": a.lane, "kind": a.kind, "prompt": a.prompt, "ticket": a.ticket,
            "level": a.level, "k": a.k, "reask": a.reask, "digest": a.digest,
            "action": getattr(got, "action", None), "served_by": by,
            "valid": plan.valid(a.kind, plan.provider_name(a.model), failure, payload, by),
            "payload": payload, "keys": getattr(got, "keys", None),
            "reasoning": getattr(got, "reasoning", None),
            "finish_reason": getattr(got, "finish_reason", None),
            "failure": failure, "attempts": len(attempts),
            "retries": getattr(got, "retries", None), "call_attempts": attempts,
            "seconds": round(seconds, 2), "asked_at": now()}


def ask_one(worker: Any, position: int, a: prompts.Ask, session: str,
            clock: Callable[[], float] = time.monotonic) -> dict[str, Any]:
    live = worker[(a.model, a.lane)]
    t0 = clock()
    try:
        got = live.ask(a.messages())
        failure, attempts = None, list(got.call_attempts or [])
    except STOPS:
        raise
    except ProposalError as exc:
        got, failure = exc, str(exc)[:300]
        attempts = list(getattr(exc, "call_attempts", []) or [])
    row = row_of(session, position, a, None if failure else got, failure, attempts,
                 clock() - t0)
    if failure is not None:
        row["finish_reason"] = getattr(got, "finish_reason", None)
    return row


def reasks(asks: list[prompts.Ask], rows: list[dict[str, Any]], reask: int
           ) -> list[prompts.Ask]:
    """The asks of re-ask round `reask`: every reviewer ask of the round before
    whose answer was not valid, asked again with the same messages, in the same
    order."""
    valid = {r["id"] for r in rows if r.get("valid")}
    return [prompts.again(a, reask) for a in asks
            if a.lane == "rv" and a.reask == reask - 1 and a.id not in valid]


def progress_line(kept: int, total: int, invalid: int, session: str, reask: int) -> str:
    """The console's line: counts and the hour, never an answer."""
    return f"  {kept:>5}/{total}  {session}  re-ask {reask}  invalid {invalid}  {now()}"


def run_session(session: str, design: population.Design, worker_factory_: Callable,
                partial: Path, header: dict[str, Any], workers: int = plan.WORKERS,
                clock: Callable[[], float] = time.monotonic
                ) -> tuple[list[prompts.Ask], list[dict[str, Any]], list[str]]:
    """A session's asks, then up to `plan.MAX_REASKS` rounds of the reviewer asks
    still without a valid answer. Returns the asks, the rows and the hours it
    resumed at."""
    done, resumed = open_partial(partial, header)
    resumed_at = [now()] if resumed else []
    first = [design.asks[i] for i in design.sessions[session]]
    asks = list(first)
    rows = list(done)
    invalid = Counter(not r.get("valid") for r in rows)

    with partial.open("a") as f:
        def keep(row: dict[str, Any]) -> None:
            f.write(json.dumps(row) + "\n")
            f.flush()

        for reask in range(plan.MAX_REASKS + 1):
            this = first if reask == 0 else reasks(asks, rows, reask)
            if reask:
                asks += this
            if not this:
                break
            by_id = {a.id: a for a in this}

            def one(worker: Any, position: int, aid: str) -> dict[str, Any]:
                return ask_one(worker, position, by_id[aid], session, clock)

            def shown(row: dict[str, Any], kept: int, _total: int, reask=reask) -> None:
                invalid[not row.get("valid")] += 1
                print(progress_line(kept, len(asks), invalid[True], session, reask),
                      end="\r", flush=True)

            rows = ask_pool.run([a.id for a in this], rows, one, worker_factory_, keep,
                                workers=workers, max_failures=plan.MAX_CONSECUTIVE_FAILURES,
                                outage=Outage, progress=shown)
    print()
    rows.sort(key=lambda r: (r["reask"], r["position"]))
    return asks, rows, resumed_at


def mark_read(rows: list[dict[str, Any]]) -> dict[str, list[int]]:
    """Mark, at each model's prompt, the valid answer its reader reads: the first
    in re-ask order. Returns, for each model, the reviewer's tickets with none,
    which abstain."""
    seen: set[tuple[str, str]] = set()
    for r in sorted(rows, key=lambda r: (r["reask"], r["position"])):
        key = (r["model"], r["prompt"])
        r["read"] = bool(r.get("valid")) and key not in seen
        if r["read"]:
            seen.add(key)
    out: dict[str, list[int]] = {}
    for m in plan.KEYS:
        asked = {r["ticket"] for r in rows if r["model"] == m and r["lane"] == "rv"}
        read = {r["ticket"] for r in rows if r["model"] == m and r["lane"] == "rv" and r["read"]}
        out[m] = sorted(asked - read)
    return out


def first_kept(rows: list[dict]) -> str | None:
    """The hour of the first answer the session kept, so that a resumed
    session's span is taken from its first launch."""
    hours = sorted(r["asked_at"] for r in rows if r.get("asked_at"))
    return hours[0] if hours else None


def counts(rows: list[dict]) -> dict[str, dict[str, int]]:
    """What a commit message may show (§8): asks, failures, re-asks and seconds,
    by model, and no queue."""
    out = {}
    for m in plan.KEYS:
        mine = [r for r in rows if r["model"] == m]
        out[m] = {"asks": len(mine), "failed": sum(1 for r in mine if r["failure"]),
                  "invalid": sum(1 for r in mine if not r["valid"]),
                  "reasked": sum(1 for r in mine if r["reask"]),
                  "seconds": round(sum(r["seconds"] for r in mine))}
    return out


def record(session: str, asks: list[prompts.Ask], rows: list[dict], resumed_at: list[str],
           started: str, checks: gates.Checks, digest: str, workers: int) -> dict[str, Any]:
    abstaining = mark_read(rows)
    return {
        "_env": environment(order_seed=plan.ORDER_SEED),
        **protocol(),
        "stage": "B",
        "session": session,
        "workers": workers,
        "sample_record": str(plan.sample_path()),
        "sample_sha256": digest,
        "gates": checks.summary(),
        "asks_by_round": {m: dict(Counter(str(a.reask) for a in asks if a.model == m))
                          for m in plan.KEYS},
        "abstaining": abstaining,
        "started_at": started,
        "first_kept": first_kept(rows),
        "resumed_at": resumed_at,
        "finished_at": now(),
        "rows": rows,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage B of PLAN_FAMILY.md: the asks (spends).")
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--dry-run", action="store_true",
                       help="run FA-g1 to FA-g3 and stop; spends nothing")
    which.add_argument("--session", choices=plan.SESSIONS,
                       help="one session of §8, in its turn")
    ap.add_argument(FLAG, dest="overwrite_record", action="store_true",
                    help="overwrite a paid record — only if Sergi asked for it")
    args = ap.parse_args(argv)

    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: no client built, no call made, nothing written")
        return 0 if checks.blocking_pass else 1

    plan.refuse_unsigned(f"family/ask.py spends (session {args.session})")

    ok, why = turn_check(args.session)
    if not ok:
        sys.exit(f"\nREFUSED: session {args.session} out of its turn — {why}.\n"
                 "  Nothing was built, spent or written.\n")
    print(f"turn check: {why}")

    ok, why = key_check()
    if not ok:
        sys.exit(f"\nREFUSED: family/ask.py — {why}.\n  Nothing was built, spent or "
                 "written.\n")
    print(f"key check: {why}")

    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was spent.\n")
    ok, why = sample_matches(checks.design)
    if not ok:
        sys.exit(f"\nREFUSED: {why}. Nothing was spent.\n")
    print(f"Stage A: {why}")

    target = or_exit(refuse_overwrite, plan.ask_path(args.session),
                     overwrite=args.overwrite_record,
                     exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))

    workers = workers_for(args.session)
    digest = sample_sha256()
    header = protocol_header(args.session, digest, workers)
    started = now()
    print(f"\n{plan.PLAN} · stage B · session {args.session}, "
          f"{len(checks.design.sessions[args.session])} asks, {workers} at a time\n")
    try:
        asks, rows, resumed_at = run_session(args.session, checks.design,
                                             worker_factory(args.session),
                                             plan.partial_path(args.session), header, workers)
    except STOPS as exc:
        sys.exit(f"\n\nSTOPPED: {exc}.\n  Every answer before it is kept in "
                 f"{plan.partial_path(args.session)}; the same command resumes there "
                 "once the cause is fixed. No record was written.\n")

    rec = record(args.session, asks, rows, resumed_at, started, checks, digest, workers)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(rec, indent=2, default=str))
    plan.partial_path(args.session).unlink()
    for m, c in counts(rows).items():
        print(f"\n  {m}: asks {c['asks']}, invalid {c['invalid']}, failed {c['failed']}, "
              f"re-asked {c['reasked']}, abstaining {len(rec['abstaining'][m])}, "
              f"seconds {c['seconds']}")
    print(f"\n-> {target}\n  {describe()}")
    if args.session == "smoke":
        ok, why = smoke_check(target)
        print(f"\nsmoke check: {'PASS — the sessions may start' if ok else 'FAIL'} · {why}")
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
