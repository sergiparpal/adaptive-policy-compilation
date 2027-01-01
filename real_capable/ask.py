"""
Stage B of `PLAN_REAL_CAPABLE.md` (§8): the smoke run and the session. **The only module of
this package that spends.**

Every paid command does, in this order, and stops at the first that fails:

  1. the signature: §0 signed, or nothing is built;
  2. the record it would write is not there, or `harness/record_guard.py` refuses;
  3. Stage A has written the sample; and for the session, the smoke run passed and prices it
     at no more than `plan.STOP_TO_ASK`, or Sergi has given his word;
  4. both credentials: OpenRouter's, which may not be a management key, and Anthropic's;
  5. `CM-g1` to `CM-g3`, the suite among them, which hand over the questions;
  6. the asks, both arms shuffled together, eight at a time.

THE ASKS GO THROUGH `harness/ask_pool.py`. They are asks and no loop: every question is built
before the first is sent, and nothing an answer says is installed, played or shown to another
ask. The seconds are read at that concurrency. While a call waits, for a refusal for the rate
or after a failure, no new ask starts. Five failed asks in a row, as they come back, stop the
session as an outage.

**An ask is one call, or two** (§3): the question, and where the answer cannot be read, what
the closed protocol sends after it. Each call is written to a file under `plan.ANSWERS`,
outside git, the moment it comes back, so a session that dies keeps every answer it paid for,
the first of an ask that was cut before its second included. A call that failed on every
attempt leaves nothing there. If any is missing at the end there is no record, and the same
command asks for what is missing.

**Rule C**: the console shows counts, tokens and seconds. It names no list, path or owner,
and says nothing of whether an answer is right: nobody has worked that out yet.

    python3 -m real_capable.ask --dry-run                        # CM-g1..CM-g4; spends nothing
    PYTHONHASHSEED=0 .venv/bin/python -m real_capable.ask --smoke
    PYTHONHASHSEED=0 .venv/bin/python -m real_capable.ask --session
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
import threading
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence

from authorship import run as erun
from harness import ask_pool
from harness.provenance import describe, environment
from harness.record_guard import FLAG, or_exit, refuse_overwrite
from model_edit.run import kept_rows
from real_model import loop, texts
from real_model import run as om_run
from reasoned_loop import protocol as rl_protocol
from reasoned_loop.run import reasoned
from reuse.run import key_check
from rung2.proposers2 import ProposalError

from . import claude, gates, plan, sample
from .questions import Key

OVER = "--over-25"


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Ceiling(RuntimeError):
    """`plan.CEILING` dollars are spent: no new ask starts."""


STOPS = (erun.Outage, Ceiling)


# ---------------------------------------------------------------------------
# The asks
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Ask:
    case: str
    arrival: int
    arm: str
    question: tuple[tuple[str, str], ...]          # (role, content), as they are sent

    @property
    def id(self) -> str:
        return f"{self.case}:{self.arrival}:{self.arm}"

    def messages(self) -> list[dict[str, Any]]:
        return [{"role": r, "content": c} for r, c in self.question]


def design(session: str, asked: dict[Key, list[dict[str, str]]]) -> list[Ask]:
    """Each notice under both arms, shuffled together by the session's seed."""
    out = [Ask(case, j, arm, tuple((m["role"], m["content"]) for m in asked[case, j]))
           for case, j in sorted(asked) for arm in plan.ARMS]
    random.Random(plan.ORDER_SEED.format(session)).shuffle(out)
    return out


def then(messages: list[dict[str, Any]], row: dict[str, Any]) -> list[dict[str, Any]]:
    """What is sent after an answer that cannot be read: the model's own turn, and §13's
    message. Anthropic's takes its blocks back as they came, and refuses a turn without a
    word; three dots stand for one, as in the closed protocol."""
    if row["blocks"] is None:
        mine = row["said"] or loop.EMPTY
    else:
        mine = row["blocks"] if row["said"].strip() else loop.EMPTY
    return [*messages, {"role": "assistant", "content": mine},
            {"role": "user", "content": texts.UNREAD}]


def readable(row: dict[str, Any]) -> bool:
    return texts.read(row["said"]) is not None


# ---------------------------------------------------------------------------
# What is kept, outside git
# ---------------------------------------------------------------------------

class Store:
    """Each call of a session, written the moment it comes back. Several asks write to it at
    once, a whole line each."""

    def __init__(self, path: Path, header: dict[str, Any]):
        self.path, self.lock = path, threading.Lock()
        rows, self.resumed = erun.open_partial(path, header)
        self.calls = {(r["id"], r["call"]): r for r in rows}

    def keep(self, row: dict[str, Any]) -> None:
        with self.lock:
            with self.path.open("a") as f:
                f.write(json.dumps(row) + "\n")
            self.calls[row["id"], row["call"]] = row

    def of(self, a: Ask) -> list[dict[str, Any]]:
        """An ask's calls so far, each held to the messages it was paid for under."""
        out, messages = [], a.messages()
        while (row := self.calls.get((a.id, len(out)))) is not None:
            if row["digest"] != erun.digest(messages):
                raise erun.Desync("a kept answer was paid for under another question")
            out.append(row)
            messages = then(messages, row)
        return out

    def dollars(self) -> F:
        with self.lock:
            return priced((r["arm"], r["call_attempts"]) for r in self.calls.values())


def answers_path(session: str) -> Path:
    return plan.ANSWERS / f"{session}.jsonl"


def header(session: str, keys: Iterable[Key]) -> dict[str, Any]:
    """What an answer was paid for under. A file written under another is refused."""
    return json.loads(json.dumps({
        "plan": str(plan.PLAN), "session": session, "requests": plan.requests(),
        "texts": texts.digest(), "notices": sample.sha(sorted(keys)), "calls": plan.CALLS}))


def over(calls: Sequence[dict[str, Any]]) -> bool:
    """Whether an ask has its answer: one that can be read, or the last it may give."""
    return len(calls) == plan.CALLS or bool(calls) and readable(calls[-1])


# ---------------------------------------------------------------------------
# What has been spent
# ---------------------------------------------------------------------------

def priced(some: Iterable[tuple[str, list[dict[str, Any]]]]) -> F:
    """Attempts by arm, in dollars, at §1's rates."""
    total = F(0)
    for arm, attempts in some:
        read, written = plan.PRICES[arm]
        total += sum(((a.get("prompt_tokens") or 0) * read
                      + (a.get("completion_tokens") or 0) * written for a in attempts), F(0))
    return total / 1_000_000


def of_the_record(rec: dict[str, Any], arm: str | None = None) -> F:
    return priced((a["arm"], c["call_attempts"]) for a in rec["asks"] for c in a["calls"]
                  if arm in (None, a["arm"]))


def spent(session: str) -> F:
    """What a session has paid for, from its record or else from what it keeps."""
    path = plan.SESSIONS[session]
    if path.exists():
        return of_the_record(json.loads(path.read_text()))
    return priced((r["arm"], r["call_attempts"]) for r in kept_rows(answers_path(session)))


def projected(rec: dict[str, Any]) -> F:
    """The session at the smoke run's bills: twelve asks an arm."""
    each = plan.COUNTS["sample"][0]
    return sum((of_the_record(rec, arm) / sum(a["arm"] == arm for a in rec["asks"]) * each
                for arm in plan.ARMS), F(0))


# ---------------------------------------------------------------------------
# One ask
# ---------------------------------------------------------------------------

def make_worker(sleep: Callable[[float], None]) -> dict[str, rl_protocol.Live]:
    """A client of its own for each arm. Anthropic's asker stands behind the loops' `Live`,
    as the closed session's does."""
    return {plan.CAPABLE: rl_protocol.Live(claude.Asker(sleep=sleep)),
            plan.AGAIN: rl_protocol.Live(om_run.Asker(pin=plan.PROVIDER, sleep=sleep))}


def ask_one(worker: dict[str, Any], position: int, a: Ask, store: Store, before: F = F(0),
            clock: Callable[[], float] = time.monotonic) -> dict[str, Any]:
    """The calls of an ask, those already paid for first. A call that failed on every
    attempt ends it with no answer, and nothing of that call is kept."""
    out = {"id": a.id, "position": position, "failure": None}
    calls = store.of(a)
    if not calls and (so_far := before + store.dollars()) >= plan.CEILING:
        raise Ceiling(f"${float(so_far):.2f} spent, by §1's rates, of ${plan.CEILING}")
    messages = a.messages()
    for row in calls:
        messages = then(messages, row)
    while not over(calls):
        t0 = clock()
        try:
            got = worker[a.arm].ask(messages)
        except ProposalError as exc:
            if om_run.refused_for_credit(str(exc)):
                raise erun.Outage("a call was refused for lack of credit") from exc
            return out | {"failure": type(exc).__name__, "calls": calls}
        row = {"id": a.id, "arm": a.arm, "call": len(calls), "digest": erun.digest(messages),
               "said": got.payload["said"], "blocks": got.payload.get("blocks"),
               "reasoning": got.reasoning, "retries": list(got.retries or []),
               "call_attempts": list(got.call_attempts or []),
               "seconds": round(clock() - t0, 2), "kept_at": now()}
        store.keep(row)
        calls, messages = [*calls, row], then(messages, row)
    return out | {"calls": calls}


# ---------------------------------------------------------------------------
# A session
# ---------------------------------------------------------------------------

def told(row: dict[str, Any], n: int, of: int) -> str:
    """The line an ask leaves on the console (§5, rule C)."""
    attempts = [a for c in row["calls"] for a in c["call_attempts"]]
    tokens = sum((a.get("prompt_tokens") or 0) + (a.get("completion_tokens") or 0)
                 for a in attempts)
    return (f"  {n:>3}/{of} asks: {len(row['calls'])} calls, {len(attempts)} attempts, {tokens} "
            f"tokens, {sum(c['seconds'] for c in row['calls']):.0f} s")


def run_session(asks: Sequence[Ask], store: Store, before: F = F(0),
                make: Callable[[Callable[[float], None]], Any] | None = None,
                sleep: Callable[[float], None] = time.sleep) -> list[dict[str, Any]]:
    """Every ask, in its seeded order, those already whole taken from what was kept. The
    store writes, and not the pool: an ask may be cut between its two calls."""
    by = {a.id: a for a in asks}
    done = [{"id": a.id, "position": i, "failure": None, "calls": calls}
            for i, a in enumerate(asks) if over(calls := store.of(a))]
    return ask_pool.run(
        list(by), done, lambda w, at, i: ask_one(w, at, by[i], store, before), make or make_worker,
        lambda row: None, workers=plan.AT_A_TIME, max_failures=plan.MAX_CONSECUTIVE_FAILURES,
        outage=erun.Outage, progress=lambda row, n, of: print(told(row, n, of), flush=True),
        sleep=sleep)


def without_words(row: dict[str, Any]) -> dict[str, Any]:
    """A kept call as the record holds it: no word of it, nor of its reasoning."""
    return {"call": row["call"], "asked": row["digest"],
            "said": hashlib.sha256(row["said"].encode()).hexdigest(), "read": readable(row),
            "reasoned": len(row["reasoning"] or ""), "retries": row["retries"],
            "seconds": row["seconds"], "kept_at": row["kept_at"],
            "call_attempts": row["call_attempts"]}


def recorded(asks: Sequence[Ask], rows: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    by = {a.id: a for a in asks}
    return [{"case": by[r["id"]].case, "arrival": by[r["id"]].arrival, "arm": by[r["id"]].arm,
             "position": r["position"], "calls": [without_words(c) for c in r["calls"]]}
            for r in rows]


def a_command(session: str, checks: gates.Checks) -> int:
    target, started = plan.SESSIONS[session], now()
    asked = {k: checks.questions[k] for k in sample.committed(
        "smoke" if session == "smoke" else "sample")}
    asks, head = design(session, asked), header(session, asked)
    before = sum((spent(s) for s in plan.SESSIONS if s != session), F(0))
    store = Store(answers_path(session), head)
    print(f"\n{plan.PLAN} · stage B · {session}: {len(asks)} asks, {plan.AT_A_TIME} at a time, "
          f"of {' and '.join(plan.MODELS.values())}")
    print(f"  spent so far, by §1's rates: ${float(before + store.dollars()):.2f}\n", flush=True)
    stop = "\n  Every answer is kept outside git; the same command resumes there.\n"
    try:
        rows = run_session(asks, store, before)
    except (*STOPS, KeyboardInterrupt) as exc:
        why = str(exc).split(", the last")[0]      # the breaker quotes its last failure
        sys.exit(f"\nSTOPPED: {type(exc).__name__}: {why}.{stop}")
    if without := sum(r["failure"] is not None for r in rows):
        sys.exit(f"\nSTOPPED: {without} of {len(asks)} asks have no answer: their calls failed on "
                 f"every attempt. No record was written.{stop}")
    record = {"_env": environment(anthropic=claude.sdk_version()), "stage": "B", **head,
              "order_seed": plan.ORDER_SEED.format(session), "at_a_time": plan.AT_A_TIME,
              "started_at": started, "ended_at": now(), "resumed": store.resumed,
              "gates": checks.summary(), "asks": recorded(asks, rows)}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, indent=1) + "\n")
    print(f"\n-> {target}\n  {describe()}")
    print(f"  spent in all, by §1's rates: ${float(before + of_the_record(record)):.2f}")
    if session == "smoke":
        ok, why = smoke_check(target)
        print(f"\nsmoke check: {'PASS' if ok else 'FAIL'} · {why}")
        print(f"the session, at these bills: ${float(projected(record)):.2f}")
        return 0 if ok else 1
    return 0


# ---------------------------------------------------------------------------
# What must come before
# ---------------------------------------------------------------------------

def from_its_place(arm: str, attempt: dict[str, Any]) -> bool:
    return (attempt.get("provider") == plan.PLACES[arm]
            and (attempt.get("model") or "").startswith(plan.MODELS[arm]))


def smoke_check(path: Path | None = None) -> tuple[bool, str]:
    """§8: every answer came from its model and its place and ended by itself; the first
    model reasoned at every one and `capable`, which decides when to, at ten; and ten of each
    arm's twelve can be read. An attempt that raised gave no answer, and is not read."""
    path = path or plan.SMOKE_PATH
    if not path.exists():
        return False, f"no smoke record at {path}; run --smoke first"
    rec, head = json.loads(path.read_text()), header("smoke", sample.committed("smoke"))
    if {k: rec.get(k) for k in head} != head:
        return False, f"{path} was not asked under this request, or of other notices"
    for arm in plan.ARMS:
        asks = [a for a in rec["asks"] if a["arm"] == arm]
        pairs = [(x, {"reasoning": c["reasoned"]}) for a in asks for c in a["calls"]
                 for x in c["call_attempts"] if x.get("error") is None]
        if len(asks) != plan.SMOKE_LISTS or len(pairs) < len(asks):
            return False, f"{path} does not hold {plan.SMOKE_LISTS} answers of {arm}"
        if not all(from_its_place(arm, x) for x, _ in pairs):
            return False, f"an answer of {arm} came from another model or place"
        if any(x.get("finish_reason") != "stop" for x, _ in pairs):
            return False, f"an answer of {arm} did not end by itself"
        thought, least = sum(reasoned(x, c) for x, c in pairs), (
            plan.SMOKE_REASONED if arm == plan.CAPABLE else len(pairs))
        if thought < least:
            return False, f"{arm} reasoned at {thought} of its {len(pairs)} answers"
        read = sum(a["calls"][-1]["read"] for a in asks)
        if read < plan.SMOKE_READABLE:
            return False, f"{read} of {arm}'s {len(asks)} asks got an answer that can be read"
    return True, (f"{path}: every answer from its model and its place, and ended by itself; at "
                  f"least {plan.SMOKE_READABLE} of each arm's {plan.SMOKE_LISTS} can be read")


def price_check(word: bool) -> tuple[bool, str]:
    """§8: above $25 the session waits for Sergi's word."""
    price = projected(json.loads(plan.SMOKE_PATH.read_text()))
    said = f"the session is some ${float(price):.2f}, by twelve asks an arm"
    if price > plan.STOP_TO_ASK and not word:
        return False, f"{said}: above ${plan.STOP_TO_ASK} it needs Sergi's word, and then {OVER}"
    return True, said


def stage_a_check(checks: gates.Checks | None = None) -> tuple[bool, str]:
    """The sample Stage A wrote is §7's, and its questions are those the checks rebuilt."""
    if not plan.SAMPLE_PATH.exists():
        return False, f"no {plan.SAMPLE_PATH}; run real_capable.sample first"
    some = {part: sample.committed(part) for part in ("sample", "smoke")}
    if sample.sha(sorted(some["sample"])) != plan.SAMPLE_SHA:
        return False, f"{plan.SAMPLE_PATH} does not hold §7's sample"
    if checks is not None:
        for k, x in (some["sample"] | some["smoke"]).items():
            if k not in checks.questions or erun.digest(checks.questions[k]) != x["question"]:
                return False, f"a question is not the one {plan.SAMPLE_PATH} has"
    return True, f"{len(some['sample'])} notices, and {len(some['smoke'])} for the smoke run"


def refuse(what: str, why: str) -> None:
    sys.exit(f"\nREFUSED: {what} — {why}.\n  Nothing was built, spent or written.\n")


def before_spending(session: str, word: bool) -> gates.Checks:
    """Steps 3 to 5."""
    first: list[Callable[[], tuple[bool, str]]] = [stage_a_check]
    if session != "smoke":
        first += [smoke_check, lambda: price_check(word)]
    for check in (*first, key_check, claude.key_check):
        ok, why = check()
        if not ok:
            refuse(session, why)
        print(f"check: {why}", flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was spent.\n")
    ok, why = stage_a_check(checks)
    if not ok:
        refuse(session, why)
    return checks


def next_step() -> str:
    if not plan.SAMPLE_PATH.exists():
        return "python3 -m real_capable.sample"
    return next((f"--{s}" for s, path in plan.SESSIONS.items() if not path.exists()),
                "python3 -m real_capable.score")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Stage B of PLAN_REAL_CAPABLE.md: the closed session's questions, asked of a "
                    "more capable model (spends).")
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--dry-run", action="store_true",
                       help="run CM-g1 to CM-g4 and stop; spends nothing, writes nothing")
    which.add_argument("--smoke", action="store_true",
                       help=f"{plan.SMOKE_LISTS} notices the sample leaves out, of both arms")
    which.add_argument("--session", action="store_true",
                       help=f"the {plan.COUNTS['sample'][0]} notices, of both arms")
    ap.add_argument(OVER, dest="word", action="store_true",
                    help=f"start a session priced above ${plan.STOP_TO_ASK} — only if Sergi has "
                         "given his word")
    ap.add_argument(FLAG, dest="overwrite_record", action="store_true",
                    help="overwrite a paid record — only if Sergi asked for it")
    args = ap.parse_args(argv)

    if args.dry_run:
        checks = gates.run_all(suite=True)
        gates.report(checks)
        print(f"\nnext in §8's order: {next_step()}")
        print("dry run: no client built, no call made, nothing written")
        return 0 if checks.blocking_pass else 1

    session = "smoke" if args.smoke else "session"
    plan.refuse_unsigned(f"real_capable/ask.py spends ({session})")
    # the guard comes before the checks, so that a record in the way costs no wait
    or_exit(refuse_overwrite, plan.SESSIONS[session], overwrite=args.overwrite_record,
            exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))
    return a_command(session, before_spending(session, args.word))


if __name__ == "__main__":
    sys.exit(main())
