"""
Stage B of `PLAN_REWRITE.md`: the smoke run and the three passes. **The only module
of the package that spends.**

An ask hands the model a run's messages (`material.py`, `texts.py`) and keeps its
answer. A pass asks each of the 48 runs once, in an order seeded by the pass's
number, and asks again, twice at most, those whose answer is of no use (§0).

THE ASKS GO THROUGH `harness/ask_pool.py`, `plan.AT_A_TIME` at a time. They are asks
and no loop: every message is written before the first is sent, and nothing an answer
says is installed, executed or shown to a later ask. The seconds are read at that
concurrency. If the smoke run met a refusal for the rate, the passes go one ask at a
time. The breaker reads failures in the order the asks come back.

THE ORDER OF EVENTS: the signature, the destination, what comes before the session,
the key, the blocking checks, and only then the client.

WHAT IS SHOWN is counts, tokens and seconds, and no queue, rule or score (§5, rule
C). Why an answer is of no use is kept in the record and never printed, because the
reason can quote the answer.

A SESSION THAT DIES KEEPS WHAT IT PAID FOR. Each answer goes at once to a
git-ignored partial file, and the same command resumes there. A call refused for the
rate through every wait stops the session, as an outage. So do five failed asks in a
row. No ask starts once `plan.STOP_AT` dollars are spent, by §2.8's rates.

    python3 -m rewrite.ask --dry-run
    PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session smoke
    PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session pass1    # then pass2, pass3
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
import time
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Callable

from authorship import run as erun
from corrections import ask as cr_ask
from corrections import prompts as cr_prompts
from first_match import ask as fm_ask
from harness import ask_pool
from harness.provenance import describe, environment
from harness.record_guard import FLAG, or_exit, refuse_overwrite
from model_edit.run import attempts_in, kept_rows
from reasoned_loop import protocol as rl_protocol
from reasoned_loop.run import reasoned
from reuse.run import key_check
from rung2.proposers2 import ProposalError

from . import gates, lists, material, plan, sample, texts

Outage = fm_ask.Outage
now = cr_ask.now


class Ceiling(RuntimeError):
    """`plan.STOP_AT` dollars are spent: no new ask starts."""


STOPS = (*cr_ask.STOPS, Ceiling)


# ---------------------------------------------------------------------------
# The client: the at-once asker, with this plan's budget
# ---------------------------------------------------------------------------

def request(pin: dict, model: str, arm: str, messages_: list[dict], attempt: int,
            ) -> dict[str, Any]:
    return {**cr_prompts.request(pin, model, arm, messages_, attempt),
            "max_tokens": plan.MAX_TOKENS}


class Asker(cr_ask.AtOnceAsker):
    """`corrections/ask.py`'s, for the budget alone."""

    def request(self, arm: str, messages_: list[dict], attempt: int) -> dict[str, Any]:
        return request(self.pin, self.model, arm, messages_, attempt)


def make_worker(sleep: Callable[[float], None]) -> rl_protocol.Live:
    return rl_protocol.Live(Asker(pin=plan.PROVIDER, sleep=sleep))


# ---------------------------------------------------------------------------
# What has been spent
# ---------------------------------------------------------------------------

def priced(attempts: list[dict[str, Any]]) -> F:
    """In dollars, at §2.8's rates."""
    read = sum(a.get("prompt_tokens") or 0 for a in attempts)
    written = sum(a.get("completion_tokens") or 0 for a in attempts)
    return (read * plan.PRICE_READ + written * plan.PRICE_WRITTEN) / 1_000_000


def spent(out: Path | None = None) -> F:
    """What every record and partial file of this plan has paid for."""
    out = plan.OUT if out is None else out
    attempts: list[dict[str, Any]] = []
    for s in plan.SESSIONS:
        done, partial = out / f"{s}.json", out / f"{s}.partial.jsonl"
        if done.exists():
            attempts += attempts_in(json.loads(done.read_text()))
        attempts += attempts_in(kept_rows(partial))      # none, where there is no such file
    return priced(attempts)


# ---------------------------------------------------------------------------
# The asks of a session
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Ask:
    id: str
    session: str
    arm: str
    who: str
    draw: int
    messages: tuple                    # (role, content), as they are sent
    reask: int = 0

    @property
    def key(self) -> material.Key:
        return self.arm, self.who, self.draw

    def turns(self) -> list[dict[str, str]]:
        return [{"role": r, "content": c} for r, c in self.messages]

    def digest(self) -> str:
        return erun.digest(self.turns())

    def again(self, reask: int) -> Ask:
        return Ask(ask_id(self.session, self.key, reask), self.session, *self.key,
                   self.messages, reask)


def ask_id(session: str, key: material.Key, reask: int = 0) -> str:
    return f"{session}:{sample.name_of(key)}" + (f":re{reask}" if reask else "")


def in_order(session: str) -> list[material.Key]:
    """A pass's runs, both arms together, in the order its number seeds. The smoke
    run's are asked as they stand."""
    keys = material.keys(session)
    if session != "smoke":
        random.Random(plan.ORDER_SEED.format(plan.PASSES.index(session) + 1)).shuffle(keys)
    return keys


def design(session: str, runs: dict[material.Key, material.Run]) -> list[Ask]:
    """The first asks of a session, one a run."""
    return [Ask(ask_id(session, k), session, *k,
                tuple((m["role"], m["content"]) for m in material.messages(runs[k])))
            for k in in_order(session)]


def reasks(asks: list[Ask], rows: list[dict[str, Any]], reask: int) -> list[Ask]:
    """The runs whose answer of the round before was of no use, asked again with the
    same messages."""
    useful = {r["id"] for r in rows if r["valid"]}
    return [a.again(reask) for a in asks if a.reask == reask - 1 and a.id not in useful]


# ---------------------------------------------------------------------------
# One ask
# ---------------------------------------------------------------------------

def validity(failure: str | None, payload: Any, finish: str | None,
             served: str | None) -> str | None:
    """Why an answer is of no use (§0), or None."""
    if failure is not None:
        return f"the call failed: {failure[:120]}"
    if served != plan.PROVIDER_NAME:
        return f"served by {served}, not {plan.PROVIDER_NAME}"
    if finish != "stop":
        return f"ended {finish!r}, not 'stop'"
    return lists.read(payload).why


def row_of(a: Ask, position: int, got: Any, failure: str | None,
           attempts: list[dict[str, Any]], seconds: float) -> dict[str, Any]:
    payload, finish = getattr(got, "payload", None), getattr(got, "finish_reason", None)
    served = fm_ask.served_by(attempts)
    why = validity(failure, payload, finish, served)
    return {"session": a.session, "position": position, "id": a.id, "arm": a.arm,
            "who": a.who, "draw": a.draw, "reask": a.reask, "digest": a.digest(),
            "served_by": served, "valid": why is None, "why_invalid": why,
            "payload": payload, "keys": getattr(got, "keys", None),
            "reasoning": getattr(got, "reasoning", None), "finish_reason": finish,
            "failure": failure, "attempts": len(attempts),
            "retries": getattr(got, "retries", None), "call_attempts": attempts,
            "seconds": round(seconds, 2), "asked_at": now()}


def ask_one(live: Any, position: int, a: Ask,
            clock: Callable[[], float] = time.monotonic) -> dict[str, Any]:
    if (so_far := spent()) >= plan.STOP_AT:
        raise Ceiling(f"${float(so_far):.4f} spent, by §2.8's rates, of ${plan.STOP_AT}")
    t0 = clock()
    try:
        got = live.ask(a.turns())
        failure, attempts = None, list(got.call_attempts or [])
    except STOPS:
        raise
    except ProposalError as exc:
        got, failure = None, str(exc)[:300]
        attempts = list(getattr(exc, "call_attempts", []) or [])
    return row_of(a, position, got, failure, attempts, clock() - t0)


# ---------------------------------------------------------------------------
# A session
# ---------------------------------------------------------------------------

def refusals_in(path: Path) -> int:
    """The attempts of a session refused for the rate."""
    return sum(a.get("error") == plan.RATE_LIMITED
               for a in attempts_in(json.loads(path.read_text())))


def workers_for(session: str) -> int:
    """§2.8: `plan.AT_A_TIME`, unless the smoke run met a refusal for the rate at
    that concurrency; then one ask at a time."""
    smoke = plan.session_path("smoke")
    return 1 if session != "smoke" and smoke.exists() and refusals_in(smoke) else plan.AT_A_TIME


def most_reasks(session: str) -> int:
    """The smoke run asks once: an answer of no use there stops the plan (§8)."""
    return 0 if session == "smoke" else plan.REASKS


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def header(session: str, workers: int) -> dict[str, Any]:
    """What a session is asked under, and what its partial file must have been
    written under to be resumed."""
    return json.loads(json.dumps({
        "plan": str(plan.PLAN), "session": session, "model": plan.MODEL,
        "provider": plan.PROVIDER, "settings": plan.settings(), "workers": workers,
        "reasks": most_reasks(session),
        "system_sha256": hashlib.sha256(texts.system().encode()).hexdigest(),
        "sample_sha256": sha256(plan.SAMPLE_PATH)}))


def told(row: dict[str, Any], n: int, of: int) -> str:
    """The line an answer leaves on the console (§5, rule C)."""
    tokens = sum((a.get("prompt_tokens") or 0) + (a.get("completion_tokens") or 0)
                 for a in row["call_attempts"])
    return (f"  {n:>2}/{of} asks: {row['attempts']} attempts, {tokens} tokens, "
            f"{row['seconds']:.0f} s")


def why_stopped(exc: BaseException) -> str:
    """The breaker's message ends with the last failure, which can quote an answer
    (§5, rule C): it is left out."""
    return f"{type(exc).__name__}: {str(exc).split(', the last')[0]}"


def run_session(asks: list[Ask], make: Callable[[Callable[[float], None]], Any],
                partial: Path, head: dict[str, Any], *,
                sleep: Callable[[float], None] = time.sleep,
                ) -> tuple[list[Ask], list[dict[str, Any]], bool]:
    """Every round of a session: the first asks, then up to `head["reasks"]` rounds
    of those still without an answer of use. Returns the asks, their rows, and
    whether it resumed."""
    rows, resumed = erun.open_partial(partial, head)
    asks, rows = list(asks), list(rows)

    def keep(row: dict[str, Any]) -> None:
        with partial.open("a") as f:
            f.write(json.dumps(row) + "\n")
            f.flush()

    this = asks
    for reask in range(head["reasks"] + 1):
        if reask:
            this = reasks(asks, rows, reask)
            asks += this
        if not this:
            break
        by_id = {a.id: a for a in this}
        before = len({r["id"] for r in rows} - set(by_id))
        rows = ask_pool.run(
            list(by_id), rows, lambda live, at, aid: ask_one(live, at, by_id[aid]), make, keep,
            workers=head["workers"], max_failures=plan.MAX_CONSECUTIVE_FAILURES, outage=Outage,
            progress=lambda row, n, of: print(told(row, n - before, of), flush=True),
            sleep=sleep)
    return asks, sorted(rows, key=lambda r: (r["reask"], r["position"])), resumed


def a_command(session: str, overwrite: bool, checks: gates.Checks) -> int:
    target = guarded(session, overwrite)
    asks = design(session, checks.runs)
    head, partial = header(session, workers_for(session)), plan.partial_path(session)
    partial.parent.mkdir(parents=True, exist_ok=True)
    started = now()
    print(f"\n{plan.PLAN} · stage B · {session}: {len(asks)} asks, {head['workers']} at a "
          f"time, of {plan.MODEL} on {plan.PROVIDER_NAME}")
    print(f"  spent so far, by §2.8's rates: ${float(spent()):.4f}\n")
    try:
        asks, rows, resumed = run_session(asks, make_worker, partial, head)
    except (*STOPS, KeyboardInterrupt) as exc:
        sys.exit(f"\nSTOPPED: {why_stopped(exc)}.\n  Every answer is kept in {partial}; the same "
                 "command resumes there.\n")
    record = {"_env": environment(), "stage": "B", **head, "started_at": started,
              "first_asked_at": min(r["asked_at"] for r in rows), "finished_at": now(),
              "resumed": resumed, "system_prompt": texts.system(),
              "retry_message": rl_protocol.RETRY_MSG, "gates": checks.summary(),
              "asks": len([a for a in asks if not a.reask]), "rows": rows}
    target.write_text(json.dumps(record, indent=1, default=str))
    partial.unlink(missing_ok=True)
    print(f"\n-> {target}: {len(rows)} asks, {sum(r['valid'] for r in rows)} of use\n"
          f"  {describe()}\n  spent in all, by §2.8's rates: ${float(spent()):.4f}")
    if session == "smoke":
        ok, why = smoke_check(target)
        print(f"\nsmoke check: {'PASS' if ok else 'FAIL'} · {why}")
        return 0 if ok else 1
    print(f"\nnext in §8's order: {next_session() or 'none: the passes are complete'}")
    return 0


# ---------------------------------------------------------------------------
# What must come before
# ---------------------------------------------------------------------------

def smoke_check(path: Path | None = None) -> tuple[bool, str]:
    """§8: every answer came from the pin, reasoned, ended `stop` and held a list
    with a rule the engine takes. An attempt refused for the rate reached nothing: it
    is counted, sends the passes to one ask at a time, and is not read."""
    path = plan.session_path("smoke") if path is None else path
    if not path.exists():
        return False, f"no smoke record at {path}; run --session smoke first"
    rec = json.loads(path.read_text())
    if (rec.get("model"), rec.get("provider"), rec.get("settings")) != (
            plan.MODEL, plan.PROVIDER, plan.settings()):
        return False, f"{path} was not asked under this request"
    if rec.get("system_prompt") != texts.system():
        return False, f"{path} did not keep this plan's system prompt"
    rows = rec["rows"]
    if sorted((r["arm"], r["who"], r["draw"]) for r in rows) != sorted(material.keys("smoke")):
        return False, f"{path} does not hold §8's four asks"
    if not all(r["valid"] for r in rows):
        return False, f"{sum(not r['valid'] for r in rows)} answers in {path} are of no use"
    pairs = [(a, r) for r in rows for a in r["call_attempts"]]
    limited = sum(a.get("error") == plan.RATE_LIMITED for a, _ in pairs)
    pairs = [(a, r) for a, r in pairs if a.get("error") != plan.RATE_LIMITED]
    if any(a.get("provider") != plan.PROVIDER_NAME for a, _ in pairs):
        return False, f"an attempt in {path} was served by another provider: the pin did not hold"
    if not all(reasoned(a, r) for a, r in pairs):
        return False, f"an attempt in {path} did not reason, and every one must"
    if any(a.get("finish_reason") != "stop" for a, _ in pairs):
        return False, f"an attempt in {path} did not end `stop`: the budget must fit"
    return True, (f"{path}: {len(rows)} asks, every attempt that reached the model served by "
                  f"{plan.PROVIDER_NAME}, reasoned and ended `stop`; {limited} refused for "
                  "the rate and not read")


def next_session() -> str | None:
    return next((s for s in plan.SESSIONS if not plan.session_path(s).exists()), None)


def refuse(what: str, why: str) -> None:
    sys.exit(f"\nREFUSED: {what} — {why}.\n  Nothing was built, spent or written.\n")


def guarded(session: str, overwrite: bool) -> Path:
    return or_exit(refuse_overwrite, plan.session_path(session), overwrite=overwrite,
                   exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))


def turn_check(session: str) -> tuple[bool, str]:
    """§8's order: Stage A, the smoke run, and the passes one after another."""
    if not plan.SAMPLE_PATH.exists():
        return False, f"no {plan.SAMPLE_PATH}; run rewrite.sample first"
    if session == "smoke":
        return True, "the messages are sampled; the smoke run comes next"
    ok, why = smoke_check()
    if not ok:
        return False, why
    for s in plan.PASSES[:plan.PASSES.index(session)]:
        if not plan.session_path(s).exists():
            return False, f"§8's order: {s} has no record yet"
    return True, why


def sampled_check(session: str, runs: dict[material.Key, material.Run]) -> tuple[bool, str]:
    """A pass sends the messages Stage A wrote down, and no others."""
    if session == "smoke":
        return True, "the smoke run's messages are not Stage A's"
    kept = json.loads(plan.SAMPLE_PATH.read_text())["digests"]
    if sample.digests(runs, session) != kept:
        return False, f"the messages are not those of {plan.SAMPLE_PATH}"
    return True, f"the {len(kept)} messages are those of {plan.SAMPLE_PATH}"


def before(session: str) -> gates.Checks:
    """The turn, the key, the blocking checks and the messages, in that order."""
    for check in (lambda: turn_check(session), key_check):
        ok, why = check()
        if not ok:
            refuse(session, why)
        print(f"check: {why}")
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was spent.\n")
    ok, why = sampled_check(session, checks.runs)
    if not ok:
        refuse(session, why)
    print(f"check: {why}")
    return checks


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Stage B of PLAN_REWRITE.md: a model writes a grown list again (spends).")
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--dry-run", action="store_true",
                       help="run RW-g1 to RW-g4 and stop; spends nothing, writes nothing")
    which.add_argument("--session", choices=plan.SESSIONS, help="one session, in §8's order")
    ap.add_argument(FLAG, dest="overwrite_record", action="store_true",
                    help="overwrite a paid record — only if Sergi asked for it")
    args = ap.parse_args(argv)

    if args.dry_run:
        checks = gates.run_all(suite=True)
        gates.report(checks)
        print(f"\nnext in §8's order: {next_session() or 'none'}")
        print("dry run: no client built, no call made, nothing written")
        return 0 if checks.blocking_pass else 1

    plan.refuse_unsigned(f"rewrite/ask.py spends ({args.session})")
    # the guard comes before the checks, so that a record in the way costs no wait
    guarded(args.session, args.overwrite_record)
    checks = before(args.session)
    return a_command(args.session, args.overwrite_record, checks)


if __name__ == "__main__":
    sys.exit(main())
