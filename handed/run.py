"""
Stage B of `PLAN_HANDED.md`: the three smoke runs and the nine runs. **It
spends**, and so does `handed/ask.py`. On the proposer's path: the labels the
trigger reads are handed to the loop off `PLAN_REUSE.md`'s first record, the
draws off `PLAN_CHANNEL.md`'s seed strings, the seed off `PLAN_FAMILY.md`'s
record by its digest, and nothing here imports the policy.

THE ORDER OF EVENTS IS THE POINT (§9 of the plan), and nothing that costs is
built before the thing that could forbid it has spoken:

  1. `--dry-run` runs `HD-g1` to `HD-g3` and stops. It never builds a client
     and never needs the key.
  2. The signature (`HD-g4`). While `PLAN_HANDED.md` carries a blank signature
     line this module exits here, before the checks, the destination or a
     client. No flag skips it.
  3. What comes before: Stage A's record, under these protocols, this schedule
     and these draws; for a run, the three smoke runs, each with every attempt
     that reached the model served by the pinned provider, reasoned and ended
     `stop`, its one escalation the smoke's reported gap ticket, its arm's text
     sent there and nowhere else, and the trigger's record kept; the smoke
     session's `A_0` answer, valid (`handed/ask.py`); and every run before it in
     §2.3's order.
  4. The key, read off OpenRouter's key endpoint by `reuse.run.key_check`,
     called and not copied. A management key answers 200 there and cannot call
     a model.
  5. `HD-g1` to `HD-g3`, blocking.
  6. The destination: a paid record is never overwritten
     (`harness/record_guard.py`). The flag that would is not typed without Sergi
     asking.
  7. The client, and the calls: sequential (hard rule 3).

THE LOOP, THE ASKER AND THE RESUME ARE `PLAN_PLACEMENT.md`'S v1c, called:
`placement.loop.run_loop`, over `reasoned_loop.protocol.Live`, over
`placement.protocol.Asker` with its pin, and `authorship/run.py`'s partial file.
The engine holds the seed before the first case, installed by `handed/seed.py`.
The escalation and the proposer are `handed/protocol.py`'s, by arm: `c`'s is
`propose_v1c`, `d`'s `PLAN_REPORTED.md`'s `propose_v1r` and `l`'s
`PLAN_CORRECTIONS.md`'s arm L, each under level 2's system prompt. Every answer
is appended as it arrives, with the hour it was kept, and the same command
serves each stored answer after checking that the request is the one paid for.
Five failed calls in a row stop the run without recording them, because an
outage is not answers, and so does a call refused for the rate through every
wait. A call served from the partial file keeps the seconds the file kept. The
partial file's header carries the protocol, the texts' digests, the seed and the
draws, so a run cannot resume under another arm, seed or draws. A record keeps
the hour of the first answer the run kept, so that a resumed run's span is taken
from its first launch; the seed's section, so that the scorer rebuilds the base
from the record alone; and, by arm, where the notice was sent and what it named,
or which labels the proposer was handed.

THE CONSOLE PRINTS COUNTS: the case, the rules, the escalations and the calls
asked, and never an answer's queue (§0, `PLAN_DECIDED.md`'s lesson).

    python3 -m handed.run --dry-run
    PYTHONHASHSEED=0 .venv/bin/python -m handed.run --smoke            # the three smoke runs, in order
    PYTHONHASHSEED=0 .venv/bin/python -m handed.run --arm d --rep 1    # §2.3's order; the module says what is next
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from harness.domain import generate_corpus
from harness.provenance import describe, environment
from harness.record_guard import FLAG, or_exit, refuse_overwrite

from authorship import run as erun
from blind import plan as bplan
from channel import gates as ch_gates
from placement import loop as pl_loop
from placement import protocol as pl_protocol
from placement import run as pl_run
from reasoned_loop import protocol as p
from reasoned_loop.run import reasoned
from reported import run as r_run
from reuse.run import key_check
from rung2.engine2 import Space

from . import gates, plan, protocol, seed

Outage, Desync = erun.Outage, erun.Desync
now = pl_run.now
first_kept = pl_run.first_kept


def protocol_header(arm: str, n: int, name: str, rep: int | None) -> dict[str, Any]:
    """What a run is written under, and what its partial file must have been
    written under to be resumed: `PLAN_PLACEMENT.md`'s header, with this plan,
    the arm, its texts and the seed."""
    return json.loads(json.dumps({
        "plan": str(plan.PLAN), "protocol": f"v1c+{arm}", "level": plan.LEVEL,
        "model": plan.MODEL, "temperature": plan.TEMPERATURE, "settings": plan.settings(),
        "provider": plan.PROVIDER, "call_retry_wait": list(plan.CALL_RETRY_WAIT),
        "rate_limit_wait": list(plan.RATE_LIMIT_WAIT),
        "seed": plan.SEED, "n": n, "arm": arm, "run": name, "cap": plan.MAX_ESCALATIONS,
        "listing_seed": bplan.LISTING_SEED, "fingerprint": protocol.fingerprint(arm),
        "texts_sha16": protocol.digests(arm),
        "base_seed": {"source": str(plan.SEED_SOURCE), "id": plan.SEED_ID,
                      "payload_sha256": plan.SEED_SHA256},
        **plan.channel_of(arm, rep)}))


def references_sha16() -> dict[str, Any]:
    """What Stage A's record must carry for the runs to start: the protocols,
    the schedule and the draws they read."""
    return {"fingerprints": {arm: protocol.fingerprint(arm) for arm in plan.ARMS},
            "schedule": [list(x) for x in plan.schedule()],
            "streams": {name: {"seed": plan.draw_seed(name), "sha16": plan.draws_digest(name)}
                        for name in plan.STREAMS}}


# ---------------------------------------------------------------------------
# What comes before (step 3)
# ---------------------------------------------------------------------------

def sample_check(path: Path | None = None) -> tuple[bool, str]:
    """Stage A's record, under these protocols, this schedule and these draws."""
    path = path or plan.sample_path()
    if not path.exists():
        return False, f"no Stage A record at {path}; run handed.sample first"
    design = json.loads(path.read_text()).get("design", {})
    want = references_sha16()
    if any(design.get(k) != v for k, v in want.items()):
        return False, f"{path} was not written under these protocols, schedule and draws"
    return True, f"{path}: Stage A's record, under these protocols"


def texts_as_the_record_says(arm: str, rec: dict[str, Any]) -> tuple[bool, str]:
    """The arm's text sent at the record's reported errors and nowhere else:
    `d`'s notice naming the record's decision, `l`'s report naming the case's
    label, and in `c` neither."""
    errors = sorted(esc["idx"] for esc in rec.get("escalations", [])
                    if esc.get("kind") == plan.ERROR)
    named, handed = rec.get("notice_at") or [], rec.get("reports_handed") or {}
    if arm == plan.DECIDED:
        if handed:
            return False, "arm d handed its proposer a report"
        return r_run.notices_as_the_record_says(rec)
    if named:
        return False, f"arm {arm} sent the notice"
    if arm == plan.BLIND:
        return (not handed), ("no notice and no report sent" if not handed
                              else "arm c handed its proposer a report")
    if not errors:
        return False, "it met no reported error, so no report was handed"
    labels = plan.labels()
    if sorted(int(k) for k in handed) != errors:
        return False, "it did not hand a report at its reported errors alone"
    if any(q != labels[int(k)][0] for k, q in handed.items()):
        return False, "a report did not name its case's label"
    return True, f"the report handed at the {len(errors)} reported errors alone"


def smoke_check(arm: str, path: Path | None = None) -> tuple[bool, str]:
    """§9: one arm's smoke run, over the first 33 cases of the smoke stream,
    under this protocol and from this seed. Every attempt that reached the
    model was served by the pinned provider, reasoned and ended `stop`; its one
    escalation is the smoke's reported gap ticket, caused by a reported error;
    the arm's text was sent there and nowhere else; the trigger's record is
    kept. An attempt refused for the rate reached nothing: it is counted, and
    not read. A birth and a placement round are counted, and not required: a
    draft nested in the rule that decided sends no round."""
    path = path or plan.smoke_path(arm)
    if not path.exists():
        return False, f"no smoke record at {path}; run --smoke first"
    rec = json.loads(path.read_text())
    want = protocol_header(arm, plan.SMOKE_N, plan.tag(arm, None), None)
    wrong = sorted(k for k, v in want.items() if rec.get(k) != v)
    if wrong:
        return False, f"{path} was not produced under this protocol: {wrong}"
    if (rec.get("system_prompt") != protocol.SYSTEM_PROMPT
            or rec.get("base_text") != p.BLIND_BASE
            or rec.get("notice_template") != protocol.notice_template(arm)
            or rec.get("report_template") != protocol.report_template(arm)):
        return False, f"{path} did not keep this arm's texts"
    if rec.get("base") != seed.section(seed.install(Space())):
        return False, f"{path} did not start from the seed"
    escalations = rec.get("escalations", [])
    smoke_tickets = plan.DECLARED["seed"]["smoke_reported_in_its_cases"]
    if [(e["idx"], e["kind"]) for e in escalations] != [(i, plan.ERROR) for i in smoke_tickets]:
        return False, f"{path} did not escalate the smoke's reported gap ticket alone"
    ok, why = texts_as_the_record_says(arm, rec)
    if not ok:
        return False, f"{path}: {why}"
    calls = [c for esc in escalations for c in esc.get("calls", [])]
    pairs = [(a, c) for c in calls for a in c.get("call_attempts") or []]
    limited = sum(1 for a, _ in pairs if a.get("error") == plan.RATE_LIMITED)
    pairs = [(a, c) for a, c in pairs if a.get("error") != plan.RATE_LIMITED]
    if not pairs:
        return False, f"{path} recorded no attempt that reached the model"
    elsewhere = sorted({a.get("provider") or "none" for a, _ in pairs} - {plan.PROVIDER_NAME})
    if elsewhere:
        return False, f"{path} has attempts served by {elsewhere}, not {plan.PROVIDER_NAME}"
    if not all(reasoned(a, c) for a, c in pairs):
        return False, f"an attempt in {path} did not reason, and every call must"
    if any(a.get("finish_reason") != "stop" for a, _ in pairs):
        return False, f"an attempt in {path} did not end `stop`: the budget must fit"
    rows = rec.get("records") or []
    draws = plan.draws(plan.stream(arm, None))
    if len(rows) != plan.SMOKE_N or not ch_gates.trigger_kept(rec, plan.COVERAGE, draws):
        return False, f"{path} did not keep the trigger's record for every case"
    born = sum(1 for e in escalations if e.get("rule_id"))
    placed = sum(1 for c in calls if c["round"] == 1 and c["failure"] is None)
    return True, (f"{path}: {len(calls)} calls, every attempt that reached the model "
                  f"served by {plan.PROVIDER_NAME}, reasoned and ended `stop`, "
                  f"{limited} refused for the rate and not read; {born} born, "
                  f"{placed} placements answered; {why}")


def smoke_ask_check() -> tuple[bool, str]:
    from . import ask              # the asker's check; ask.py imports this module the same way
    return ask.smoke_check()


def turn_check(arm: str, rep: int) -> tuple[bool, str]:
    """§2.3: the runs in their order."""
    for a, r in plan.schedule():
        if (a, r) == (arm, rep):
            return True, f"run {arm} r{rep} is next in §2.3's order"
        if not plan.run_path(a, r).exists():
            return False, f"run {a} r{r} comes before {arm} r{rep} in §2.3's order"
    return False, f"no run {arm} r{rep} in the schedule"


def next_run() -> tuple[str, int] | None:
    for a, r in plan.schedule():
        if not plan.run_path(a, r).exists():
            return a, r
    return None


def next_smoke() -> str | None:
    for arm in plan.SMOKE_ARMS:
        if not plan.smoke_path(arm).exists():
            return arm
    return None


def refuse(what: str, why: str) -> None:
    sys.exit(f"\nREFUSED: {what} — {why}.\n  Nothing was built, spent or written.\n")


def before(what: str, checks_before) -> gates.Checks:
    """Steps 3 to 5: what comes before, the key and the blocking checks."""
    for check in checks_before:
        ok, why = check()
        if not ok:
            refuse(what, why)
        print(f"check: {why}")
    ok, why = key_check()
    if not ok:
        refuse("handed/run.py", why)
    print(f"key check: {why}")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was spent.\n")
    return checks


# ---------------------------------------------------------------------------
# A run (§9)
# ---------------------------------------------------------------------------

def a_run(arm: str, rep: int | None, overwrite: bool, checks: gates.Checks) -> int:
    smoke = rep is None
    name = plan.tag(arm, rep)
    target = or_exit(refuse_overwrite,
                     plan.smoke_path(arm) if smoke else plan.run_path(arm, rep),
                     overwrite=overwrite,
                     exits=(f"{FLAG}    overwrite it — only if Sergi asked for it",))
    n = plan.SMOKE_N if smoke else plan.N
    corpus = generate_corpus(n, seed=plan.SEED)
    labels = plan.labels()[:n]
    draws = plan.draws(plan.stream(arm, rep))[:n]
    header = protocol_header(arm, n, name, rep)
    partial = plan.partial_path(name)
    rows, resumed = erun.open_partial(partial, header)
    proposer = protocol.PROPOSERS[arm](p.Live(pl_protocol.Asker()), partial, rows)
    inst = seed.install(Space())
    base = seed.section(inst)          # before the loop: the births' edges join the log
    engine = inst.engine
    started = now()
    print(f"\n{plan.PLAN} · stage B · run {name}: {n} cases, arm {arm}, coverage "
          f"{plan.COVERAGE}, from the seed's {len(inst.rules)} rules, with {proposer.name}"
          + (f" · resuming, {len(rows)} answers already paid for" if resumed else ""))
    print("(only escalations cost a call)\n")

    def progress(idx: int, total: int, n_rules: int, n_esc: int) -> None:
        if idx % 25 == 0 or idx == total - 1:
            print(f"  case {idx + 1:>5}/{total}   rules={n_rules:<5} "
                  f"escalations={n_esc:<5} asked={proposer.asked:<5}", end="\r", flush=True)

    try:
        res = protocol.run_loop(arm, corpus, labels, engine, proposer, draws,
                                on_progress=progress)
    except (Outage, Desync) as exc:
        sys.exit(f"\n\nSTOPPED: {exc}.\n  Every answer before it is kept in "
                 f"{partial}; the same command resumes there.\n")
    proposer.flush()
    print("\n")
    m, v = res.loop.run.metrics, res.summary()
    for k in ("n_rules", "escalations", "failed_proposals", "rejected_rules"):
        print(f"  {k:<24}{m.get(k)}")
    print(f"  {'calls':<24}{res.loop.calls}")
    print(f"  {'stopped at the cap':<24}{v['stopped_at']}")
    print("  (the rows are scored by handed/score.py, not read here)")

    record = {"_env": environment(), **header, "stage": "B",
              "rep": "smoke" if smoke else rep, "rung": 2,
              "started_at": started, "first_kept": first_kept(partial), "resumed": resumed,
              "labels_from": str(plan.labels_path()),
              "system_prompt": protocol.SYSTEM_PROMPT, "base_text": p.BLIND_BASE,
              "notice_template": protocol.notice_template(arm),
              "notice_at": protocol.notice_at(proposer),
              "report_template": protocol.report_template(arm),
              "reports_handed": protocol.reports_handed(proposer),
              "placement_template": p.PLACEMENT_TEMPLATE,
              "base": base,
              "gates": checks.summary(), **pl_loop.record_of(res, engine)}
    seed.held_to(json.loads(json.dumps(record, default=str)), seed.install(Space()))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, indent=2, default=str))
    partial.unlink()
    print(f"\n-> {target}\n  {describe()}")
    if smoke:
        ok, why = smoke_check(arm, target)
        print(f"\nsmoke check: {'PASS' if ok else 'FAIL'} · {why}")
        return 0 if ok else 1
    nxt = next_run()
    print(f"\nnext run in §2.3's order: "
          f"{f'--arm {nxt[0]} --rep {nxt[1]}' if nxt else 'none: the runs are complete'}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Stage B of PLAN_HANDED.md: the loop that starts from a base compiled "
                    "once from the prose manual (spends).")
    which = ap.add_mutually_exclusive_group(required=True)
    which.add_argument("--dry-run", action="store_true",
                       help="run HD-g1 to HD-g3 and stop; spends nothing")
    which.add_argument("--smoke", action="store_true",
                       help=f"the three smoke runs, {plan.SMOKE_N} cases each, in "
                            f"{'-'.join(plan.SMOKE_ARMS)} order")
    which.add_argument("--arm", choices=plan.ARMS, help="the arm of one run; --rep says which")
    ap.add_argument("--rep", type=int, choices=range(1, plan.REPS + 1))
    ap.add_argument(FLAG, dest="overwrite_record", action="store_true",
                    help="overwrite a paid record — only if Sergi asked for it")
    args = ap.parse_args(argv)

    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        nxt, smk = next_run(), next_smoke()
        print(f"\nnext smoke run: {f'--smoke ({smk})' if smk else 'none'}; next run in "
              f"§2.3's order: {f'--arm {nxt[0]} --rep {nxt[1]}' if nxt else 'none'}")
        print("dry run: no client built, no call made, nothing written")
        return 0 if checks.blocking_pass else 1
    if args.arm is not None and args.rep is None:
        ap.error("--arm needs --rep")

    if args.smoke:
        plan.refuse_unsigned("handed/run.py spends (the smoke runs)")
        arm = next_smoke()
        if arm is None:
            refuse("the smoke runs", "all three have records")
        checks = before(f"smoke run {arm}", [sample_check])
        while arm is not None:
            code = a_run(arm, None, args.overwrite_record, checks)
            if code:
                return code
            arm = next_smoke()
        print("\nthe three smoke runs passed; the smoke session comes next: "
              "handed.ask --session smoke")
        return 0

    name = plan.tag(args.arm, args.rep)
    plan.refuse_unsigned(f"handed/run.py spends (run {name})")
    checks_before = [sample_check,
                     *[(lambda a=a: smoke_check(a)) for a in plan.SMOKE_ARMS],
                     smoke_ask_check,
                     lambda: turn_check(args.arm, args.rep)]
    checks = before(f"run {name}", checks_before)
    return a_run(args.arm, args.rep, args.overwrite_record, checks)


if __name__ == "__main__":
    sys.exit(main())
