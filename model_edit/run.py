"""
Stage B of `PLAN_MODEL_EDIT.md` (§8): the smoke run and the six sessions. The
only module of the package that spends.

A paid command goes through these steps, in this order, and stops at the first
that refuses:

  1. **The gate.** It refuses while §0 is unsigned, before anything is built.
  2. **What must come before.** A session needs the smoke run's record, and that
     record's check passed (rule E); and a record for every session before it
     in §8's order.
  3. **The key**, read off OpenRouter's key endpoint by `reuse.run.key_check`.
     A management key is refused.
  4. **`ME-g1` to `ME-g3`**, with the suite.
  5. **The record's path is free** (`harness/record_guard.py`). The flag that
     would overwrite one is not typed unless Sergi asks.
  6. **The spend so far**, priced from every record and partial file of this
     plan at §2.6's rates. Once it reaches `plan.STOP_AT` no run starts.
  7. **The runs**, four at a time. Each is strictly in order, with its own
     client and its own partial file.

A run that dies keeps what it paid for: each answer goes at once to its
git-ignored partial file, and the same command resumes there. A call refused for
the rate is waited out by the loops' asker; once every wait is spent, or five
asks of a run have failed in a row, the run stops, and the session after the
runs already started.

**What the console shows is rule C's**: counts, tokens and hours, never a queue,
a rule or a score.

    python3 -m model_edit.run --dry-run                                  # ME-g1..ME-g3
    PYTHONHASHSEED=0 .venv/bin/python -m model_edit.run --smoke          # spends
    PYTHONHASHSEED=0 .venv/bin/python -m model_edit.run --session tens_unseen   # then §8's order
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from datetime import datetime, timezone
from fractions import Fraction as F
from pathlib import Path
from typing import Any

from authorship import run as erun
from corrections import ask as cr_ask
from edit import material as M
from harness.provenance import describe, environment
from harness.record_guard import FLAG, or_exit, refuse_overwrite
from reasoned_loop import protocol as rl_protocol
from reasoned_loop.run import reasoned
from reuse.run import key_check

from . import gates, loop, material, plan, texts

ASKER = cr_ask.AtOnceAsker          # the loops' asker, pinned, with an at-once ask's budget


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------

def one_run(job: material.Job, live: Any = None) -> dict[str, Any]:
    """A run, from its partial file and the model. Returns its record."""
    t0 = time.monotonic()
    partial = job.partial()
    rows, resumed = erun.open_partial(partial, job.header())
    res = rl_protocol.Resumable(live or rl_protocol.Live(ASKER(pin=plan.PROVIDER)),
                                partial, rows)

    def answer(idx: int, round_: int, messages: list[dict[str, str]], state: Any) -> Any:
        try:
            return res.answer(idx, round_, messages).payload
        except erun.ProposalError as exc:
            raise loop.Failed(str(exc)[:300]) from exc

    # An outage or a desync leaves the run here, and keeps no failure: an outage
    # is not answers. Failures still pending at the end were isolated: kept.
    r = loop.play(M.points(), job.rules, job.channel, answer, job.size, job.most,
                  texts.NAMES[job.names])
    res.flush()
    return {"who": str(job.who), "level": job.level, "draw": job.draw,
            "names": job.names, "base_sha": loop.list_sha(job.rules),
            "resumed": resumed, "served": res.served, "asked": res.asked,
            "seconds": round(time.monotonic() - t0, 1), **with_answers(r.as_dict(), partial)}


def kept_rows(partial: Path) -> list[dict[str, Any]]:
    """The answers a partial file keeps. Another run may be writing its own
    file as this one is read, so a line cut off ends the reading."""
    out: list[dict[str, Any]] = []
    for line in partial.read_text().splitlines()[1:] if partial.exists() else []:
        try:
            out.append(json.loads(line))
        except ValueError:
            break
    return out


def with_answers(run: dict[str, Any], partial: Path) -> dict[str, Any]:
    """The run's record with each round's answer, as the partial file kept it."""
    kept = {(r["idx"], r["round"]): r for r in kept_rows(partial)}
    for a in run["asks"]:
        for rd in a["rounds"]:
            row = kept.get((a["idx"], rd["round"]))
            rd["answer"] = None if row is None else {
                k: v for k, v in row.items() if k not in ("idx", "round", "digest")}
            if row is not None and row["digest"] != rd["digest"]:
                raise erun.Desync(f"ask {a['idx']}, round {rd['round']}: the kept answer "
                                  "was paid for under another request")
    return run


# ---------------------------------------------------------------------------
# What has been spent, and what a run costs
# ---------------------------------------------------------------------------

def attempts_in(x: Any) -> list[dict[str, Any]]:
    """Every attempt a record or a partial row keeps, however deep."""
    out: list[dict[str, Any]] = []
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "call_attempts" and isinstance(v, list):
                out += [a for a in v if isinstance(a, dict)]
            else:
                out += attempts_in(v)
    elif isinstance(x, list):
        for v in x:
            out += attempts_in(v)
    return out


def priced(attempts: list[dict[str, Any]]) -> F:
    read = sum(a.get("prompt_tokens") or 0 for a in attempts)
    written = sum(a.get("completion_tokens") or 0 for a in attempts)
    return (read * plan.PRICE_READ + written * plan.PRICE_WRITTEN) / 1_000_000


def spent(out: Path | None = None) -> F:
    """What every record and partial file of this plan has paid for, at §2.6's
    rates."""
    out = plan.OUT if out is None else out
    attempts: list[dict[str, Any]] = []
    for p in sorted(out.glob("*.json")) if out.exists() else []:
        attempts += attempts_in(json.loads(p.read_text()))
    for p in sorted(out.glob("*.partial.jsonl")) if out.exists() else []:
        attempts += attempts_in(kept_rows(p))
    return priced(attempts)


def tokens(run: dict[str, Any]) -> tuple[int, int]:
    a = attempts_in(run)
    return len(a), sum((x.get("prompt_tokens") or 0) + (x.get("completion_tokens") or 0)
                       for x in a)


# ---------------------------------------------------------------------------
# The runs of a command, four at a time
# ---------------------------------------------------------------------------

def run_all(jobs: list[material.Job]) -> tuple[dict[int, dict[str, Any]], str | None]:
    """Every run, `plan.AT_A_TIME` at a time, each strictly in order. No run
    starts once the spend reaches `plan.STOP_AT`, or once a run has stopped."""
    done: dict[int, dict[str, Any]] = {}
    stop: str | None = None
    queue = list(enumerate(jobs))
    with ThreadPoolExecutor(plan.AT_A_TIME) as pool:
        pending: dict[Any, tuple[int, material.Job]] = {}
        while queue or pending:
            while queue and stop is None and len(pending) < plan.AT_A_TIME:
                if spent() >= plan.STOP_AT:
                    stop = f"${plan.STOP_AT} spent, by §2.6's rates"
                    break
                i, job = queue.pop(0)
                pending[pool.submit(one_run, job)] = (i, job)
            if not pending:
                break
            finished, _ = wait(pending, return_when=FIRST_COMPLETED)
            for f in finished:
                i, job = pending.pop(f)
                try:
                    done[i] = f.result()
                except (erun.Outage, erun.Desync) as exc:
                    stop = stop or f"run {job.who} {job.arm}: {exc}"
                    continue
                calls, toks = tokens(done[i])
                print(f"  {len(done):>2}/{len(jobs)} runs: {job.arm} {job.who} done · "
                      f"{done[i]['heard']} notices heard, {len(done[i]['asks'])} asks, "
                      f"{calls} attempts, {toks} tokens, {done[i]['seconds']:.0f} s", flush=True)
    return done, stop


def a_command(session: str, overwrite: bool, checks: gates.Checks) -> int:
    target = or_exit(refuse_overwrite,
                     plan.SMOKE_PATH if session == "smoke" else plan.session_path(session),
                     overwrite=overwrite,
                     exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))
    jobs = material.jobs_of(session)
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print(f"\n{plan.PLAN} · stage B · {session}: {len(jobs)} runs, "
          f"{plan.AT_A_TIME} at a time, with {plan.MODEL} on {plan.PROVIDER_NAME}")
    print(f"  spent so far, by §2.6's rates: ${float(spent()):.4f}\n")
    done, stop = run_all(jobs)
    if stop or len(done) != len(jobs):
        sys.exit(f"\nSTOPPED: {stop or 'a run did not finish'}.\n  {len(done)} of {len(jobs)} "
                 "runs finished. Every answer is kept in its partial file; the same "
                 "command resumes there.\n")
    arm = None if session == "smoke" else plan.session_of(session)[0]
    group = None if session == "smoke" else plan.session_of(session)[1]
    record = {"_env": environment(), "plan": str(plan.PLAN), "stage": "B",
              "session": session, "arm": arm, "group": group,
              "model": plan.MODEL, "provider": plan.PROVIDER, "settings": plan.settings(),
              "notices": plan.SMOKE_NOTICES if session == "smoke" else plan.NOTICES,
              "asks": plan.ASKS, "sizes": plan.SIZES, "started_at": started,
              "system_prompts": {n: texts.system(texts.NAMES[n]) for n in texts.NAMES},
              "gates": checks.summary(),
              "runs": [dict(done[i], arm=jobs[i].arm) for i in range(len(jobs))]}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, indent=2, default=str))
    for job in jobs:
        job.partial().unlink(missing_ok=True)
    print(f"\n-> {target}\n  {describe()}")
    print(f"  spent in all, by §2.6's rates: ${float(spent()):.4f}")
    if session == "smoke":
        ok, why = smoke_check(target)
        print(f"\nsmoke check: {'PASS' if ok else 'FAIL'} · {why}")
        return 0 if ok else 1
    nxt = next_session()
    print(f"\nnext session in §8's order: {nxt or 'none: the sessions are complete'}")
    return 0


# ---------------------------------------------------------------------------
# What must come before
# ---------------------------------------------------------------------------

def smoke_check(path: Path | None = None) -> tuple[bool, str]:
    """§8: every answer came from the pin, reasoned, ended `stop` and held a list
    of changes, and some change was made. An attempt refused for the rate
    reached nothing: it is counted, and not read. An ask that failed brought no
    answer, and so no list of changes."""
    path = plan.SMOKE_PATH if path is None else path
    if not path.exists():
        return False, f"no smoke record at {path}; run --smoke first"
    rec = json.loads(path.read_text())
    if (rec.get("model"), rec.get("provider"), rec.get("settings")) != (
            plan.MODEL, plan.PROVIDER, plan.settings()):
        return False, f"{path} was not asked under this request"
    if rec.get("system_prompts") != {n: texts.system(texts.NAMES[n]) for n in texts.NAMES}:
        return False, f"{path} did not keep this plan's system prompts"
    rounds = [rd for run in rec["runs"] for a in run["asks"] for rd in a["rounds"]]
    firsts = sum(rd["round"] == 0 for rd in rounds)
    if firsts != plan.SMOKE_FIRST_ASKS:
        return False, f"{path} holds {firsts} first asks, not {plan.SMOKE_FIRST_ASKS}"
    if any(rd["failed"] or rd["answer"] is None for rd in rounds):
        return False, f"an ask in {path} brought no answer"
    if any(not isinstance((rd["answer"]["payload"] or {}).get("changes"), list)
           for rd in rounds):
        return False, f"an answer in {path} held no list of changes"
    pairs = [(a, rd["answer"]) for rd in rounds for a in rd["answer"]["call_attempts"] or []]
    limited = sum(a.get("error") == plan.RATE_LIMITED for a, _ in pairs)
    pairs = [(a, c) for a, c in pairs if a.get("error") != plan.RATE_LIMITED]
    elsewhere = sorted({a.get("provider") or "none" for a, _ in pairs} - {plan.PROVIDER_NAME})
    if not pairs or elsewhere:
        return False, f"{path} has attempts served by {elsewhere or 'nobody'}"
    if not all(reasoned(a, c) for a, c in pairs):
        return False, f"an attempt in {path} did not reason, and every call must"
    if any(a.get("finish_reason") != "stop" for a, _ in pairs):
        return False, f"an attempt in {path} did not end `stop`: the budget must fit"
    made = sum(c["made"] for rd in rounds for c in rd["changes"])
    if not made:
        return False, f"no change was made in {path}"
    return True, (f"{path}: {len(rounds)} asks, {firsts} of them first asks; every attempt "
                  f"that reached the model served by {plan.PROVIDER_NAME}, reasoned and "
                  f"ended `stop`, {limited} refused for the rate and not read; some change "
                  f"was made")


def next_session() -> str | None:
    return next((s for s in plan.SESSIONS if not plan.session_path(s).exists()), None)


def refuse(what: str, why: str) -> None:
    sys.exit(f"\nREFUSED: {what} — {why}.\n  Nothing was built, spent or written.\n")


def before(what: str, session: str) -> gates.Checks:
    """Steps 2 to 4."""
    if session != "smoke":
        ok, why = smoke_check()
        if not ok:
            refuse(what, why)
        print(f"check: {why}")
        earlier = plan.SESSIONS[:plan.SESSIONS.index(session)]
        missing = [s for s in earlier if not plan.session_path(s).exists()]
        if missing:
            refuse(what, f"§8's order: {missing[0]} has no record yet")
    ok, why = key_check()
    if not ok:
        refuse(what, why)
    print(f"key check: {why}")
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was spent.\n")
    return checks


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Stage B of PLAN_MODEL_EDIT.md: a model writes the repair at a "
                    "reported error (spends).")
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--dry-run", action="store_true",
                       help="run ME-g1 to ME-g3 and stop; spends nothing, writes nothing")
    which.add_argument("--smoke", action="store_true",
                       help="the smoke run: two of PLAN_EDIT.md's bases, both arms, "
                            f"{plan.SMOKE_NOTICES} notices each")
    which.add_argument("--session", choices=plan.SESSIONS, help="one session, in §8's order")
    ap.add_argument(FLAG, dest="overwrite_record", action="store_true",
                    help="overwrite a paid record — only if Sergi asked for it")
    args = ap.parse_args(argv)

    if args.dry_run:
        checks = gates.run_all(suite=True)
        gates.report(checks)
        smoke = "done" if plan.SMOKE_PATH.exists() else "--smoke"
        print(f"\nsmoke run: {smoke}; next session in §8's order: "
              f"{next_session() or 'none'}")
        print("dry run: no client built, no call made, nothing written")
        return 0 if checks.blocking_pass else 1

    session = "smoke" if args.smoke else args.session
    plan.refuse_unsigned(f"model_edit/run.py spends ({session})")
    checks = before(session, session)
    return a_command(session, args.overwrite_record, checks)


if __name__ == "__main__":
    sys.exit(main())
