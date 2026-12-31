"""
Stage B of `PLAN_REAL_MODEL.md` (§8): the smoke run and the session. **The only module
of this package that spends.**

Every paid command does, in this order, and stops at the first that fails:

  1. the signature: §0 signed, or nothing is built;
  2. the record it would write is not there, or `harness/record_guard.py` refuses;
  3. Stage A has fixed the lists, and for the session the smoke run passed;
  4. the key: loaded, and not a management key;
  5. `OM-g1` to `OM-g3`, the suite among them;
  6. its runs, eight at a time, each strictly in order.

**An answer quotes other people's paths, so none enters git** (§2.7). Each goes at once to
a file under `plan.ANSWERS`, which git ignores, and stays there. The record holds what is
left without the words: digests, tokens, seconds and generation ids.

**A run that dies keeps what it paid for**: the same command resumes from that file. The
waits, the retries and what counts as an outage are the loops', called
(`reasoned_loop/protocol.py`, `corrections/ask.py`), but for a call refused for lack of
credit: that is an outage at once, and what a run had kept from such a call on is set aside and
asked again (§8's amendment of 2026-12-31). `Asker` changes one thing of theirs. It
hands back the text of a response as it came, and `texts.read` reads it in a live run, a
resumed one and a replay alike. The loops' asker reads it itself, and meets one it cannot
read with a message of another plan's.

**Rule C**: the console shows counts, tokens and seconds. It names no list, path or owner.

    python3 -m real_model.run --dry-run                       # OM-g1..OM-g4; spends nothing
    PYTHONHASHSEED=0 .venv/bin/python -m real_model.run --smoke
    PYTHONHASHSEED=0 .venv/bin/python -m real_model.run --session
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Callable

from authorship import run as erun
from corrections import ask as cr_ask
from first_match import ask as fm_ask
from harness.provenance import describe, environment
from harness.record_guard import FLAG, or_exit, refuse_overwrite
from model_drift.run import priced
from model_edit.run import attempts_in, kept_rows, tokens
from real_drift import material as RM
from real_drift.fetch import file_of
from reasoned_loop import protocol as rl_protocol
from reasoned_loop.run import reasoned
from reuse.run import key_check

from . import gates, loop, material, plan, texts


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


# ---------------------------------------------------------------------------
# The client
# ---------------------------------------------------------------------------

class Asker(cr_ask.AtOnceAsker):
    """The loops' asker, pinned, with an at-once ask's budget. A failed call is asked again
    with the same messages, after the loops' waits; whatever text comes back is the answer.
    Its client is the one `first_match/ask.py` builds, with `harness/call_record.py` around
    it, so every attempt is kept."""

    def ask(self, a: Any) -> dict[str, Any]:
        causes: list[str] = []
        last: Exception | None = None
        for attempt in range(self.max_retries + 1):
            if attempt:
                self.sleep(plan.CALL_RETRY_WAIT[attempt - 1])
            try:
                said = self._client.chat.completions.create(
                    **self.request(a.arm, a.messages(), attempt)).choices[0].message
            except Exception as exc:  # noqa: BLE001 — recorded, then retried
                last = exc
                causes.append(fm_ask.CALL)
                continue
            return {"action": None, "payload": {"said": said.content or ""}, "keys": [],
                    "reasoning": fm_ask.reasoning_of(said), "retries": causes}
        raise fm_ask.AskFailed(f"{type(last).__name__}: {last}", causes)


def make_live() -> rl_protocol.Live:
    return rl_protocol.Live(Asker(pin=plan.PROVIDER))


def refused_for_credit(failure: str | None) -> bool:
    return failure is not None and plan.NO_CREDIT in failure


class Kept(rl_protocol.Resumable):
    """The loops' resumable proposer, with the hour each answer was kept at. A call refused
    for lack of credit stops the run at once, and nothing of it is kept."""

    def keep(self, row: dict) -> None:
        super().keep({**row, "kept_at": now()})

    def answer(self, idx: int, round_: int, messages: list[dict[str, str]]) -> Any:
        try:
            return super().answer(idx, round_, messages)
        except erun.ProposalError as exc:
            if refused_for_credit(str(exc)):
                raise erun.Outage("a call was refused for lack of credit") from exc
            raise


class Unpaid(Exception):
    """A replay came to a call that nobody paid for."""


class Nobody:
    """The live end of a replay: there is none."""

    def ask(self, messages: list[dict[str, str]]) -> Any:
        raise Unpaid("a replay asked for an answer that was not kept")


def calls_of(kept: erun.Resumable) -> loop.Call:
    """What `loop.Model` is handed: the text that came back, or None for a call that failed
    on every attempt. An outage goes through, and stops the run."""
    def call(j: int, which: int, messages: list[dict[str, str]]) -> str | None:
        try:
            return kept.answer(j, which, messages).payload["said"]
        except erun.ProposalError:
            return None
    return call


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Job:
    session: str
    case: str
    path: Path                     # of its history
    most: int                      # notices it asks about
    stop: bool = False             # whether the run ends with the last of them
    kept: Path | None = None       # where its answers go, if not where the plan's do

    @property
    def answers(self) -> Path:
        name = file_of(self.case).replace(".json.gz", ".jsonl")
        return (self.kept or plan.ANSWERS / self.session) / name

    def header(self, history: dict[str, Any]) -> dict[str, Any]:
        """What an answer was paid for under. A file written under another is refused."""
        return json.loads(json.dumps({
            "plan": str(plan.PLAN), "session": self.session, "case": self.case,
            "history": RM.row(history), "draw": plan.DRAW, "notices": self.most,
            "model": plan.MODEL, "provider": plan.PROVIDER, "settings": plan.settings(),
            "texts": texts.digest(), "check": [plan.ALL, plan.SINCE, plan.ASKS, plan.WINDOW]}))


def jobs_of(session: str, population: dict[str, Any] | None = None) -> list[Job]:
    """The runs of a command. The session's go first where the first quarter heard the
    most: those are the longest."""
    if session == "smoke":
        where = {x.case: x.path for x in material.spent()}
        return [Job(session, c, where[c], plan.SMOKE_NOTICES, True) for c in plan.SMOKE_CASES]
    population = population or json.loads(plan.POPULATION_PATH.read_text())
    some = [x for x in population["lists"] if x["flagged"][plan.DRAW]]
    some.sort(key=lambda x: (-x["notices"][plan.DRAW], material.by_name(x["case"])))
    return [Job(session, x["case"], material.path_of(x["case"]), plan.NOTICES) for x in some]


def without_words(row: dict[str, Any]) -> dict[str, Any]:
    """A kept answer as the record holds it: no word of it, nor of its reasoning."""
    said = (row["payload"] or {}).get("said")
    return {"arrival": row["idx"], "call": row["round"], "asked": row["digest"],
            "said": None if said is None else sha(said), "failed": row["failure"] is not None,
            "reasoned": len(row.get("reasoning") or ""), "retries": row.get("retries") or [],
            "seconds": row["seconds"], "kept_at": row["kept_at"],
            "call_attempts": row["call_attempts"]}


def played(job: Job, live: Any, watch: Callable[[loop.Who], loop.Who] = lambda who: who
           ) -> tuple[loop.Run, material.Channel, Kept, bool]:
    """A run, from the answers it kept and then from `live`. The scoring stands behind the
    model with `watch`."""
    history = RM.load(job.path)
    rows, resumed = erun.open_partial(job.answers, job.header(history))
    kept = Kept(live, job.answers, rows)
    channel = material.Channel(RM.Year(history))
    # An outage or a desync leaves the run here and keeps no failure: an outage is not
    # answers. Failures still pending at the end were isolated: kept.
    run = loop.play(material.blind(history), channel, watch(loop.Model(calls_of(kept))),
                    job.most, job.stop)
    kept.flush()
    return run, channel, kept, resumed


def said(job: Job, run: loop.Run, channel: material.Channel) -> dict[str, Any]:
    """What a run did, which a replay of its answers has to bring back."""
    return {"right": channel.agreed(run.gave), **run.as_dict(),
            "calls": [without_words(r) for r in kept_rows(job.answers)]}


def apart(job: Job) -> Path:
    """Where what a run set aside stays: beside the kept answers, and counted with them."""
    return plan.ANSWERS / "set_aside" / job.answers.name


def set_aside(job: Job) -> int:
    """§8's amendment: a run goes back to its first call refused for lack of credit. Says how
    many kept rows left the run's file. They are written apart before they leave it."""
    rows = kept_rows(job.answers)
    at = next((i for i, r in enumerate(rows) if refused_for_credit(r["failure"])), None)
    if at is None:
        return 0
    lines, to = job.answers.read_text().splitlines(keepends=True), apart(job)
    gone = "".join([lines[0], *lines[1 + at:]])
    if to.exists() and to.read_text() != gone:
        refuse("a run sets answers aside twice", f"look at {to.parent} first")
    to.parent.mkdir(parents=True, exist_ok=True)
    to.write_text(gone)
    job.answers.write_text("".join(lines[:1 + at]))
    return len(rows) - at


def one_run(job: Job, live: Any = None) -> dict[str, Any]:
    """Its record: numbers and digests, and no word of the list or of the model."""
    t0 = time.monotonic()
    run, channel, kept, resumed = played(job, live or make_live())
    return {"case": job.case, "draw": plan.DRAW, **said(job, run, channel),
            "resumed": resumed, "served": kept.served, "asked": kept.asked,
            "seconds": round(time.monotonic() - t0, 1)}


# ---------------------------------------------------------------------------
# What has been spent
# ---------------------------------------------------------------------------

def spent() -> F:
    """What every kept answer of this plan was billed at, by §1's rates. The records repeat
    them, and are not counted."""
    files = sorted(plan.ANSWERS.glob("*/*.jsonl")) if plan.ANSWERS.exists() else []
    return priced([a for p in files for a in attempts_in(kept_rows(p))])


# ---------------------------------------------------------------------------
# The runs of a command, eight at a time
# ---------------------------------------------------------------------------

def run_all(jobs: list[Job], live: Any = None) -> tuple[dict[int, dict[str, Any]], str | None]:
    """Every run, `plan.AT_A_TIME` at a time, each strictly in order. No run starts once the
    spend reaches `plan.STOP_AT`, or once a run has stopped."""
    done: dict[int, dict[str, Any]] = {}
    stop: str | None = None
    queue = list(enumerate(jobs))
    with ThreadPoolExecutor(plan.AT_A_TIME) as pool:
        pending: dict[Any, int] = {}
        while queue or pending:
            while queue and stop is None and len(pending) < plan.AT_A_TIME:
                if spent() >= plan.STOP_AT:
                    stop = f"${plan.STOP_AT} spent, by §1's rates"
                    break
                i, job = queue.pop(0)
                pending[pool.submit(one_run, job, live)] = i
            if not pending:
                break
            finished, _ = wait(pending, return_when=FIRST_COMPLETED)
            for f in finished:
                i = pending.pop(f)
                try:
                    done[i] = f.result()
                except (erun.Outage, erun.Desync) as exc:
                    stop = stop or f"run {i + 1} of {len(jobs)}: {type(exc).__name__}: {exc}"
                    continue
                n, toks = tokens(done[i])
                print(f"  {len(done):>2}/{len(jobs)} runs done · {n} attempts, {toks} tokens, "
                      f"{done[i]['seconds']:.0f} s", flush=True)
    return done, stop


def a_command(session: str, checks: gates.Checks) -> int:
    target, jobs, started = plan.SESSIONS[session], jobs_of(session), now()
    print(f"\n{plan.PLAN} · stage B · {session}: {len(jobs)} runs, {plan.AT_A_TIME} at a time, "
          f"with {plan.MODEL} on {plan.PROVIDER_NAME}")
    print(f"  spent so far, by §1's rates: ${float(spent()):.4f}")
    gone = [n for n in map(set_aside, jobs) if n]
    if gone:
        print(f"  {sum(gone)} kept rows of {len(gone)} runs set aside, by §8's amendment")
    print(flush=True)
    done, stop = run_all(jobs)
    if stop or len(done) != len(jobs):
        sys.exit(f"\nSTOPPED: {stop or 'a run did not finish'}.\n  {len(done)} of {len(jobs)} "
                 "runs finished. Every answer is kept outside git; the same command resumes "
                 "there.\n")
    record = {"_env": environment(), "plan": str(plan.PLAN), "stage": "B", "session": session,
              "model": plan.MODEL, "provider": plan.PROVIDER, "settings": plan.settings(),
              "notices": jobs[0].most, "asks": plan.ASKS, "all": plan.ALL, "since": plan.SINCE,
              "window": plan.WINDOW, "started_at": started, "ended_at": now(),
              "texts": texts.digest(), "gates": checks.summary(),
              "runs": [done[i] for i in range(len(jobs))],
              "set_aside": [{"case": j.case, "calls": [without_words(r) for r in kept_rows(apart(j))]}
                            for j in jobs if apart(j).exists()]}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, indent=1, default=str) + "\n")
    print(f"\n-> {target}\n  {describe()}")
    print(f"  spent in all, by §1's rates: ${float(spent()):.4f}")
    if session == "smoke":
        ok, why = smoke_check(target)
        print(f"\nsmoke check: {'PASS' if ok else 'FAIL'} · {why}")
        return 0 if ok else 1
    return 0


# ---------------------------------------------------------------------------
# What must come before
# ---------------------------------------------------------------------------

def smoke_check(path: Path | None = None) -> tuple[bool, str]:
    """§8: every answer came from the pin, reasoned and ended `stop`, and at least twenty of
    the twenty-four notices got a readable one. An attempt refused for the rate reached
    nothing: it is counted, and not read."""
    path = path or plan.SMOKE_PATH
    if not path.exists():
        return False, f"no smoke record at {path}; run --smoke first"
    rec = json.loads(path.read_text())
    if (rec.get("model"), rec.get("provider"), rec.get("settings"), rec.get("texts")) != (
            plan.MODEL, plan.PROVIDER, plan.settings(), texts.digest()):
        return False, f"{path} was not asked under this request"
    if tuple(run["case"] for run in rec["runs"]) != plan.SMOKE_CASES:
        return False, f"{path} does not hold §8's two lists"
    notices = [s for run in rec["runs"] for s in run["steps"]]
    if len(notices) != plan.SMOKE_NOTICES * len(plan.SMOKE_CASES):
        return False, f"{path} asked about {len(notices)} notices"
    pairs = [(a, {"reasoning": c["reasoned"]}) for run in rec["runs"] for c in run["calls"]
             for a in c["call_attempts"]]
    limited = sum(a.get("error") == plan.RATE_LIMITED for a, _ in pairs)
    pairs = [(a, c) for a, c in pairs if a.get("error") != plan.RATE_LIMITED]
    elsewhere = sorted({a.get("provider") or "none" for a, _ in pairs} - {plan.PROVIDER_NAME})
    if not pairs or elsewhere:
        return False, f"{path} has attempts served by {elsewhere or 'nobody'}"
    if not all(reasoned(a, c) for a, c in pairs):
        return False, f"an attempt in {path} did not reason, and every call must"
    if any(a.get("finish_reason") != "stop" for a, _ in pairs):
        return False, f"an attempt in {path} did not end `stop`: the budget must fit"
    readable = sum(loop.READ in s["calls"] for s in notices)
    if readable < plan.SMOKE_READABLE:
        return False, f"{readable} of the {len(notices)} notices got a readable answer"
    return True, (f"{path}: {len(pairs)} attempts, each served by {plan.PROVIDER_NAME}, reasoned "
                  f"and ended `stop`; {limited} refused for the rate and not read; {readable} of "
                  f"the {len(notices)} notices got a readable answer")


def refuse(what: str, why: str) -> None:
    sys.exit(f"\nREFUSED: {what} — {why}.\n  Nothing was built, spent or written.\n")


def before(session: str) -> gates.Checks:
    """Steps 3 to 5."""
    if not plan.POPULATION_PATH.exists():
        refuse(session, f"Stage A has not written {plan.POPULATION_PATH}")
    if session != "smoke":
        ok, why = smoke_check()
        if not ok:
            refuse(session, why)
        print(f"check: {why}")
    ok, why = key_check()
    if not ok:
        refuse(session, why)
    print(f"key check: {why}")
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was spent.\n")
    return checks


def next_step() -> str:
    if not plan.POPULATION_PATH.exists():
        return "python3 -m real_model.sample"
    return next((f"--{s}" for s, path in plan.SESSIONS.items() if not path.exists()),
                "python3 -m real_model.score")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Stage B of PLAN_REAL_MODEL.md: a model follows the ownership lists that "
                    "are moving (spends).")
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--dry-run", action="store_true",
                       help="run OM-g1 to OM-g4 and stop; spends nothing, writes nothing")
    which.add_argument("--smoke", action="store_true",
                       help=f"the smoke run: two spent lists, {plan.SMOKE_NOTICES} notices each")
    which.add_argument("--session", action="store_true", help="the flagged lists, a run each")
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
    plan.refuse_unsigned(f"real_model/run.py spends ({session})")
    # the guard comes before the checks, so that a record in the way costs no wait
    or_exit(refuse_overwrite, plan.SESSIONS[session], overwrite=args.overwrite_record,
            exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))
    return a_command(session, before(session))


if __name__ == "__main__":
    sys.exit(main())
