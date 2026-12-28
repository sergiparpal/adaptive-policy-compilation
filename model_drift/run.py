"""
Stage B of `PLAN_MODEL_DRIFT.md` (§8): the smoke run and the three sessions. **The
only module of this package that spends.**

Every paid command does, in this order, and stops at the first that fails:

  1. the signature: §0 signed, or nothing is built;
  2. the record it would write is not there, or `harness/record_guard.py` refuses;
  3. for a session, the smoke run passed and the sessions before it have records;
  4. the key: loaded, and not a management key;
  5. `MD-g1` to `MD-g3`, the suite among them;
  6. its runs, four at a time, each strictly in order.

**A run that dies keeps what it paid for.** Each answer goes at once to a
git-ignored partial file, and the same command resumes there. The waits, the
retries and what counts as an outage are the loops', called
(`reasoned_loop/protocol.py`, `corrections/ask.py`), as `model_edit/run.py` calls
them.

**Rule C**: the console shows counts, tokens and hours. It names the arm and the
policy's index of a run that ended, and no queue, rule or score, nor how many
notices it heard.

    python3 -m model_drift.run --dry-run                        # MD-g1..MD-g4; spends nothing
    PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --smoke
    PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --session right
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
from model_edit.run import attempts_in, kept_rows, tokens, with_answers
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
    partial, f = job.partial(), job.field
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
    r = loop.play(M.points(), f.rules, f.channel, answer, texts.NAMES, job.arm == "logged",
                  most=job.most)
    res.flush()
    return {"who": str(job.who), "group": job.group, "arm": job.arm, "draw": f.draw,
            "kind": None if job.group == "misread" else material.kind_of(job.who),
            "list_sha": loop.list_sha(f.rules), "resumed": resumed, "served": res.served,
            "asked": res.asked, "seconds": round(time.monotonic() - t0, 1),
            **with_answers(r.as_dict(), partial)}


# ---------------------------------------------------------------------------
# What has been spent
# ---------------------------------------------------------------------------

def priced(attempts: list[dict[str, Any]]) -> F:
    read = sum(a.get("prompt_tokens") or 0 for a in attempts)
    written = sum(a.get("completion_tokens") or 0 for a in attempts)
    return (read * plan.PRICE_READ + written * plan.PRICE_WRITTEN) / 1_000_000


def spent(out: Path | None = None) -> F:
    """What every record and partial file of this plan has paid for, at §2.8's
    rates."""
    out = plan.OUT if out is None else out
    attempts: list[dict[str, Any]] = []
    for p in sorted(out.glob("*.json")) if out.exists() else []:
        attempts += attempts_in(json.loads(p.read_text()))
    for p in sorted(out.glob("*.partial.jsonl")) if out.exists() else []:
        attempts += attempts_in(kept_rows(p))
    return priced(attempts)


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
                    stop = f"${plan.STOP_AT} spent, by §2.8's rates"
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
                    stop = stop or f"run {job.group} {job.who} {job.arm}: {exc}"
                    continue
                calls, toks = tokens(done[i])
                print(f"  {len(done):>2}/{len(jobs)} runs: {job.group} {job.who} {job.arm} "
                      f"done · {calls} attempts, {toks} tokens, {done[i]['seconds']:.0f} s",
                      flush=True)
    return done, stop


def prompts() -> dict[str, str]:
    return {arm: texts.system(texts.NAMES, arm == "logged") for arm in plan.ARMS}


def a_command(session: str, overwrite: bool, checks: gates.Checks) -> int:
    target = or_exit(refuse_overwrite,
                     plan.SMOKE_PATH if session == "smoke" else plan.session_path(session),
                     overwrite=overwrite,
                     exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))
    jobs = material.jobs_of(session)
    material.ready(job.who for job in jobs)
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print(f"\n{plan.PLAN} · stage B · {session}: {len(jobs)} runs, "
          f"{plan.AT_A_TIME} at a time, with {plan.MODEL} on {plan.PROVIDER_NAME}")
    print(f"  spent so far, by §2.8's rates: ${float(spent()):.4f}\n")
    done, stop = run_all(jobs)
    if stop or len(done) != len(jobs):
        sys.exit(f"\nSTOPPED: {stop or 'a run did not finish'}.\n  {len(done)} of {len(jobs)} "
                 "runs finished. Every answer is kept in its partial file; the same "
                 "command resumes there.\n")
    record = {"_env": environment(), "plan": str(plan.PLAN), "stage": "B",
              "session": session, "model": plan.MODEL, "provider": plan.PROVIDER,
              "settings": plan.settings(), "notices": jobs[0].most, "size": plan.SIZE,
              "asks": plan.ASKS, "window": plan.WINDOW, "started_at": started,
              "system_prompts": prompts(), "gates": checks.summary(),
              "runs": [done[i] for i in range(len(jobs))]}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, indent=2, default=str))
    for job in jobs:
        job.partial().unlink(missing_ok=True)
    print(f"\n-> {target}\n  {describe()}")
    print(f"  spent in all, by §2.8's rates: ${float(spent()):.4f}")
    if session == "smoke":
        ok, why = smoke_check(target)
        print(f"\nsmoke check: {'PASS' if ok else 'FAIL'} · {why}")
        return 0 if ok else 1
    print(f"\nnext session in §8's order: {next_session() or 'none: the sessions are complete'}")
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
    if rec.get("system_prompts") != prompts():
        return False, f"{path} did not keep this plan's system prompts"
    want = [(g, arm) for g in plan.GROUPS for arm in plan.ARMS]
    if [(run["group"], run["arm"]) for run in rec["runs"]] != want:
        return False, f"{path} does not hold the six runs of §8"
    if not all(run["asks"] for run in rec["runs"]):
        return False, f"a run in {path} asked nothing"
    rounds = [rd for run in rec["runs"] for a in run["asks"] for rd in a["rounds"]]
    firsts = sum(rd["round"] == 0 for rd in rounds)
    if firsts > plan.SMOKE_MOST_ASKS:
        return False, f"{path} holds {firsts} first asks, more than {plan.SMOKE_MOST_ASKS}"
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
    if not sum(c["made"] for rd in rounds for c in rd["changes"]):
        return False, f"no change was made in {path}"
    return True, (f"{path}: {len(rounds)} asks, {firsts} of them first asks; every attempt "
                  f"that reached the model served by {plan.PROVIDER_NAME}, reasoned and "
                  f"ended `stop`, {limited} refused for the rate and not read; some change "
                  f"was made")


def next_session() -> str | None:
    return next((s for s in plan.SESSIONS if not plan.session_path(s).exists()), None)


def refuse(what: str, why: str) -> None:
    sys.exit(f"\nREFUSED: {what} — {why}.\n  Nothing was built, spent or written.\n")


def before(session: str) -> gates.Checks:
    """Steps 3 to 5."""
    if session != "smoke":
        ok, why = smoke_check()
        if not ok:
            refuse(session, why)
        print(f"check: {why}")
        earlier = plan.SESSIONS[:plan.SESSIONS.index(session)]
        missing = [s for s in earlier if not plan.session_path(s).exists()]
        if missing:
            refuse(session, f"§8's order: {missing[0]} has no record yet")
    ok, why = key_check()
    if not ok:
        refuse(session, why)
    print(f"key check: {why}")
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was spent.\n")
    return checks


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Stage B of PLAN_MODEL_DRIFT.md: a model writes the repair when the "
                    "policy changes and when the reviewer misreads a rule (spends).")
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--dry-run", action="store_true",
                       help="run MD-g1 to MD-g4 and stop; spends nothing, writes nothing")
    which.add_argument("--smoke", action="store_true",
                       help="the smoke run: a spent policy, the three groups and both arms, "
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
    plan.refuse_unsigned(f"model_drift/run.py spends ({session})")
    # the guard comes before the checks, so that a record in the way costs no wait
    or_exit(refuse_overwrite,
            plan.SMOKE_PATH if session == "smoke" else plan.session_path(session),
            overwrite=args.overwrite_record,
            exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))
    checks = before(session)
    return a_command(session, args.overwrite_record, checks)


if __name__ == "__main__":
    sys.exit(main())
