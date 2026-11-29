"""
Stage A of `PLAN_DECIDED.md`: the design and the references. Free, and gated: it
writes nothing while the plan is unsigned, because a reference written before
the signature would be a figure that existed before its band (§10 of the plan).

WHAT IT WRITES, `results_decided/sample.json`:

  - **the design**: the 110 tickets, every ask with its digest, and the four
    sessions in their orders; the texts, their digests and the fingerprint; and
    the frozen errors;
  - **each ticket's governing rule and its queue**, the first rule of level 3's
    list whose region holds the ticket, through `halves.sample.governing`,
    called; **its error's relation** to that region; the provider of the run the
    error came from; and whether the base held, at the error, a rule of the
    ticket's queue that matched it (§0's figure 5);
  - **the references**, ticket by ticket:
    - `PLAN_CAUSE.md`'s arms `v` and `r`, every answer of its two passes and its
      rarest queue's session at the tickets of `T_r`, valid as that plan's §0
      reads it, classed as its Stage C classed it, with the queue it names;
    - `DE-a`'s comparator: that plan's `v` at each ticket, over its two passes;
    - `PLAN_HALVES.md`'s `v`, the same way, for `DE-h`;
  - **§0's five figures, recomputed**, and which of them did not come back as
    §0 declares them.

It reads the closed records and level 3's list, and asks nothing.

    python3 -m decided.sample --dry-run   # the checks; writes nothing
    PYTHONHASHSEED=0 python3 -m decided.sample
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from typing import Any

from harness.dsl import Condition
from harness.provenance import describe, environment

from cause import plan as cplan
from halves import plan as hplan
from halves import sample as hsample
from placement import oncall as PO
from reasoned_loop import governed as gv
from rung2.engine2 import strictly_below
from whole import paragraph as W
from whole import references

from . import errors, gates, plan, prompts

PROVENANCE = ("Stage A of PLAN_DECIDED.md, written after §0 was signed. Its five figures were "
              "computed while drafting, from the records as main held them at 3c34c23, and "
              "seen before §0's lines were drawn. Its references, PLAN_CAUSE.md's and "
              "PLAN_HALVES.md's answers classed ticket by ticket at T_r, were not.")

PROVIDERS = {"reasoned_loop": "Baidu", "channel": "Baidu", "placement": "DeepInfra",
             "whole_v1c": "DeepInfra", "whole_v1d": "DeepInfra", "impasse": "DeepInfra"}
CROSSES, HOLDS, INSIDE, EQUAL, APART = "crosses", "holds", "inside", "equal", "apart"
HALVES_SESSIONS = ("pass1", "pass2", "oncall")

# §0's figures as the plan declares them, which `not_back` holds the record to.
DECLARED = {
    "runs": {"reasoned_loop": 6, "channel": 6, "placement": 6, "whole_v1c": 3,
             "whole_v1d": 3, "impasse": 6},
    "reported_errors": 1247,
    "by_provider": {"Baidu": 581, "DeepInfra": 666},
    "by_group": {"reasoned_loop": [242, 112], "channel": [339, 134],
                 "placement": [266, 109], "whole_v1c": [126, 49], "whole_v1d": [100, 54],
                 "impasse": [174, 82]},
    "tickets": 440,
    "tickets_at_T": 110,
    "errors_at_T": 540,
    "T_tickets_by_decided_queues": {"1": 90, "2": 20},
    "at_T7": {"257": 13, "710": 10, "954": 13, "982": 3, "1432": 16, "1783": 1, "1951": 22},
    "deepinfra_tickets": 246,
    "deepinfra_tickets_at_T": 66,
    "deepinfra_T7": [257, 710, 954, 1432, 1951],
    "runner_up": {"all": 1009, "Baidu": 431, "DeepInfra": 578, "at_T": 447},
    "relation": {"all": {CROSSES: 839, HOLDS: 222, INSIDE: 186},
                 "at_T": {CROSSES: 370, HOLDS: 146, INSIDE: 24},
                 "at_T7": {CROSSES: 70, HOLDS: 8}},
    "drawn": {
        "by_provider": {"Baidu": 64, "DeepInfra": 46},
        "decided_queues": {"T2_TECHNICAL": 39, "T1_GENERAL": 32, "SELF_SERVICE_DEFLECT": 22,
                           "T3_ENGINEERING": 10, "BILLING_SPECIALIST": 4, "ACCOUNT_MANAGER": 3},
        "runner_up": 85,
        "governing_queues": {"T2_TECHNICAL": 39, "SECURITY_INCIDENT": 19, "T3_ENGINEERING": 11,
                             "SELF_SERVICE_DEFLECT": 10, "T1_GENERAL": 10,
                             "ACCOUNT_MANAGER": 9, "ONCALL_ESCALATION": 7,
                             "BILLING_SPECIALIST": 5},
        "relation": {CROSSES: 62, HOLDS: 33, INSIDE: 15},
        "conditions": {"1": 36, "2": 53, "3": 19, "4": 2},
        "at_T7": {"257": ["T2_TECHNICAL", CROSSES], "710": ["T3_ENGINEERING", CROSSES],
                  "954": ["ACCOUNT_MANAGER", CROSSES], "982": ["ACCOUNT_MANAGER", CROSSES],
                  "1432": ["T3_ENGINEERING", CROSSES], "1783": ["T3_ENGINEERING", HOLDS],
                  "1951": ["T2_TECHNICAL", CROSSES]},
    },
    "held_a_right_rule": {"all": {"held": 509, "none": 738},
                          "drawn": {"held": 33, "none": 77}, "drawn_at_T7_held": 0},
}


# ---------------------------------------------------------------------------
# The space, the errors and their relations
# ---------------------------------------------------------------------------

def extension(conditions, space) -> int:
    return space.extension([Condition(a, o, v) for a, o, v in conditions])


def relation(ext: int, region: int) -> str:
    """A rule's extension against the governing rule's region."""
    if ext == region:
        return EQUAL
    if strictly_below(ext, region):
        return INSIDE
    if strictly_below(region, ext):
        return HOLDS
    return CROSSES if ext & region else APART


def matched(ticket: int, world) -> list[str]:
    space, cases, regions, _, _ = world
    return PO.matched(gv.point_of(cases[ticket], space), regions)


def runner_up(ticket: int, world, governing_queue: str) -> str | None:
    """The first matched rule's queue that is not the governing rule's."""
    queues = world[4]
    return next((queues[x] for x in matched(ticket, world) if queues[x] != governing_queue),
                None)


def held_a_right_rule(rec: dict, ticket: int, queue: str, world) -> bool:
    """Whether a rule of the run born before the error, of the ticket's queue,
    matched the ticket (§0's figure 5)."""
    space, cases = world[0], world[1]
    point = gv.point_of(cases[ticket], space)
    return any(r["action"] == queue and r["born_at"] < ticket
               and extension(tuple((c["attr"], c["op"], c["value"]) for c in r["conditions"]),
                             space) & point
               for r in rec["rules"])


# ---------------------------------------------------------------------------
# §0's figures
# ---------------------------------------------------------------------------

def figures(loops: dict[str, list[tuple[str, dict]]], gov: dict[int, tuple[str, str]],
            world) -> tuple[dict[str, Any], dict[int, dict[str, Any]]]:
    """§0's five figures, from the closed records, and the drawn error at each
    ticket with its relation, its runner-up and whether the base held a right
    rule. None reads an answer."""
    space, _, regions, _, _ = world
    recs = {(g, n): rec for g, runs in loops.items() for n, rec in runs}
    T, T7 = set(hplan.TICKETS), set(plan.ONCALL)
    every = gates.reported_errors(loops)
    for e in every:
        e["provider"] = PROVIDERS[e["group"]]
        e["relation"] = relation(extension(e["conditions"], space),
                                 regions[gov[e["ticket"]][0]])
        e["runner_up"] = e["queue"] == runner_up(e["ticket"], world, gov[e["ticket"]][1])
        e["held"] = held_a_right_rule(recs[(e["group"], e["run"])], e["ticket"],
                                      gov[e["ticket"]][1], world)
    at_t = [e for e in every if e["ticket"] in T]
    di = [e for e in every if e["provider"] == "DeepInfra"]
    queues_at: dict[int, set[str]] = {}
    for e in at_t:
        queues_at.setdefault(e["ticket"], set()).add(e["queue"])
    pick = {(t, *errors.ERRORS[t][:2]) for t in plan.TICKETS}
    chosen = {e["ticket"]: e for e in at_t if (e["ticket"], e["group"], e["run"]) in pick}
    count = lambda xs: dict(Counter(xs))                      # noqa: E731
    return {
        "runs": {g: len(runs) for g, runs in loops.items()},
        "reported_errors": len(every),
        "by_provider": count(e["provider"] for e in every),
        "by_group": {g: [sum(e["group"] == g for e in every), sum(e["group"] == g for e in at_t)]
                     for g in plan.LOOP_GROUPS},
        "tickets": len({e["ticket"] for e in every}),
        "tickets_at_T": len(queues_at),
        "errors_at_T": len(at_t),
        "T_tickets_by_decided_queues": {str(k): v for k, v in
                                        sorted(Counter(len(q) for q in queues_at.values()).items())},
        "at_T7": {str(t): sum(e["ticket"] == t for e in every) for t in plan.ONCALL},
        "deepinfra_tickets": len({e["ticket"] for e in di}),
        "deepinfra_tickets_at_T": len({e["ticket"] for e in di} & T),
        "deepinfra_T7": sorted({e["ticket"] for e in di} & T7),
        "runner_up": {"all": sum(e["runner_up"] for e in every),
                      **{p: sum(e["runner_up"] for e in every if e["provider"] == p)
                         for p in ("Baidu", "DeepInfra")},
                      "at_T": sum(e["runner_up"] for e in at_t)},
        "relation": {"all": count(e["relation"] for e in every),
                     "at_T": count(e["relation"] for e in at_t),
                     "at_T7": count(e["relation"] for e in every if e["ticket"] in T7)},
        "drawn": {
            "by_provider": count(e["provider"] for e in chosen.values()),
            "decided_queues": count(e["queue"] for e in chosen.values()),
            "runner_up": sum(e["runner_up"] for e in chosen.values()),
            "governing_queues": count(gov[t][1] for t in chosen),
            "relation": count(e["relation"] for e in chosen.values()),
            "conditions": {str(k): v for k, v in
                           sorted(Counter(len(e["conditions"]) for e in chosen.values()).items())},
            "at_T7": {str(t): [chosen[t]["queue"], chosen[t]["relation"]] for t in plan.ONCALL},
        },
        "held_a_right_rule": {
            "all": {"held": sum(e["held"] for e in every),
                    "none": sum(not e["held"] for e in every)},
            "drawn": {"held": sum(e["held"] for e in chosen.values()),
                      "none": sum(not e["held"] for e in chosen.values())},
            "drawn_at_T7_held": sum(chosen[t]["held"] for t in plan.ONCALL)},
    }, chosen


def not_back(got: dict[str, Any]) -> list[str]:
    """The figures §0 declared that did not come back."""
    return sorted(k for k, v in DECLARED.items() if got.get(k) != v)


# ---------------------------------------------------------------------------
# The references
# ---------------------------------------------------------------------------

def answers_at(records: dict[str, dict], arms, valid, gov: dict[int, tuple[str, str]]
               ) -> dict[str, dict[str, list[dict]]]:
    """A closed plan's answers at `T_r`, by arm and ticket: valid as that plan's §0
    reads it, its class, and whether it names the ticket's queue."""
    out: dict[str, dict[str, list[dict]]] = {a: {} for a in arms}
    for session, rec in records.items():
        for r in rec["rows"]:
            if r["arm"] not in arms or r["ticket"] not in plan.TICKETS:
                continue
            ok = valid(r)
            payload = r.get("payload") if isinstance(r.get("payload"), dict) else {}
            out[r["arm"]].setdefault(str(r["ticket"]), []).append(
                {"session": session, "valid": ok,
                 "class": W.classed(r["ticket"], r.get("payload")) if ok else None,
                 "right_queue": ok and payload.get("action") == gov[r["ticket"]][1]})
    return {a: dict(sorted(by.items(), key=lambda x: int(x[0]))) for a, by in out.items()}


def comparator(answers: dict[str, list[dict]]) -> dict[str, dict[str, int]]:
    """`DE-a`'s: a closed plan's `v` at each ticket, over its two passes."""
    out = {}
    for t, xs in answers.items():
        passes = [x for x in xs if x["session"] in plan.PASSES and x["valid"]]
        right = [x for x in passes if x["class"] not in W.RIGHT_OUT]
        out[t] = {"answers": len(passes), "right_queue": len(right),
                  "whole": sum(1 for x in right if x["class"] == "whole")}
    return out


def cause_valid(r: dict) -> bool:
    return cplan.valid(r.get("failure"), r.get("payload"), r.get("served_by"))


def halves_valid(r: dict) -> bool:
    return (r.get("failure") is None and isinstance(r.get("payload"), dict)
            and r.get("served_by") == hplan.PROVIDER_NAME)


def references_at(gov: dict[int, tuple[str, str]]) -> dict[str, Any]:
    _, cause_sessions = gates.cause_records()
    halves_sessions = {s: json.loads(plan.halves_ask(s).read_text()) for s in HALVES_SESSIONS}
    cause = answers_at(cause_sessions, gates.OURS, cause_valid, gov)
    halves = answers_at(halves_sessions, (prompts.V2B,), halves_valid, gov)
    return {"cause": cause, "de_a_comparator": comparator(cause[prompts.V2B]),
            "halves_v": halves[prompts.V2B],
            "halves_v_comparator": comparator(halves[prompts.V2B])}


def sample_record(checks: gates.Checks, gate: dict) -> dict[str, Any]:
    loops = gates.loop_records()
    gov = hsample.governing()
    world = references._world()
    got, chosen = figures(loops, gov, world)
    tickets = {}
    for t in plan.TICKETS:
        group, run, rule, queue, _ = errors.ERRORS[t]
        e = chosen[t]
        tickets[str(t)] = {"governing": gov[t][0], "queue": gov[t][1],
                           "error": {"group": group, "run": run, "rule": rule, "queue": queue},
                           "provider": PROVIDERS[group], "relation": e["relation"],
                           "runner_up": e["runner_up"], "held_a_right_rule": e["held"]}
    return {"_env": environment(), "plan": str(plan.PLAN), "stage": "A",
            "provenance": PROVENANCE, "signature": gate, "gates": checks.summary(),
            "design": checks.design.summary(),
            "texts": prompts.texts(), "texts_sha16": prompts.digests(),
            "fingerprint": prompts.fingerprint(),
            "errors": {str(t): list(e) for t, e in sorted(errors.ERRORS.items())},
            "tickets": tickets,
            "references": references_at(gov),
            "figures": got, "figures_not_back": not_back(got)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage A of PLAN_DECIDED.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run DE-g1 to DE-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("decided/sample.py writes Stage A")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    record = sample_record(checks, gate)
    plan.sample_path().parent.mkdir(parents=True, exist_ok=True)
    plan.sample_path().write_text(json.dumps(record, indent=2, default=str))
    print(f"\nfigures §0 declared that did not come back: "
          f"{record['figures_not_back'] or 'none'}")
    print(f"\n-> {plan.sample_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
