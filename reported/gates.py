"""
`RP-g1` to `RP-g4` of `PLAN_REPORTED.md` §7: the blocking checks, all free.

They run before any record of the plan is written, and **any failure stops the
plan before a figure exists**. They are written and run before the signature, so
that a failure becomes a fix to the draft rather than a signed amendment.

  RP-g1  The inputs reproduce themselves. The suite is green.
         `PLAN_IMPASSE.md`'s verdicts come back from its runs, through its scorer,
         called, and its own blocking checks pass, which call `PLAN_WHOLE.md`'s
         and `PLAN_PLACEMENT.md`'s, verdicts included. This plan's v1c is those
         plans' v1c: served each of their nine v1c runs' answers by
         `placement.gates.Replay`, the loop gives back the run's rules and causes
         case for case. On the twelve closed runs that send v1c's text at their
         reported errors, v1r handed nothing is v1c, call for call; and v1r is v1c
         but for the notice, at the reported errors alone: at every call of a
         reported error's escalation the messages are v1c's but for the first user
         message's paragraph, the notice naming the queue and the rule the record
         keeps for the case, at every other call they are v1c's, and the notice was
         sent at exactly the record's reported errors.
  RP-g2  The protocol is §5's. v1c's four texts are the ones the nine v1c runs
         sent, by digest. v1r's are v1c's four and the notice's three parts, which
         are `PLAN_CAUSE.md`'s arm `r`'s paragraph and `PLAN_DECIDED.md`'s two
         lines, by the digests that plan's Stage A record froze. Filled at each of
         that plan's 110 frozen errors, v1r's paragraph is its `d` paragraph, byte
         for byte. The template names no queue and no rule but its two slots, and
         is quoted in §5.2 of the plan byte for byte. Both arms send one request,
         `PLAN_PLACEMENT.md`'s with its pin, read without building a client. The
         proposer's path names no label, in a name or a string literal, as `N-g2`
         reads them. §0's figures 1 to 8 come back from the records and the seed,
         and `ONCALL_RULES` is the text's two rules of `ONCALL_ESCALATION`.
  RP-g3  The schedule is §2.3's: six runs, the arms alternating from the arm
         `ORDER_SEED` draws; the smoke run 60 cases under v1r with
         `PLAN_CHANNEL.md`'s smoke draws; the coverage 1/2; the cap 400; run `k`
         of both arms reading `PLAN_PLACEMENT.md`'s draws of run `k`; the partial
         files ignored by git.
  RP-g4  The signature (`reported/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**No float decides a check.** Values are compared as fractions and counts as
integers; a closed plan's verdicts are compared on their fractions, verdicts and
labels, never on a float beside them.

**This module is offline.** It reads labels to recompute closed plans' verdicts,
and the policy through `placement`'s, `whole`'s, `impasse`'s and `corrections`'s
own readings, modules already allowed to carry it. It sends nothing, and what a
dry run prints is pass or fail.
"""

from __future__ import annotations

import ast
import json
import re
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any

from channel import gates as ch_gates
from decided import errors as d_errors
from decided import plan as d_plan
from decided import prompts as d_prompts
from escalations import gates as esc_gates
from impasse import gates as im_gates
from impasse import plan as im_plan
from impasse import score as im_score
from manual import instrument as MI
from placement import gates as pl_gates
from placement import loop as pl_loop
from placement import plan as pl_plan
from placement import protocol as pl_protocol
from reasoned_loop import protocol as p
from reuse.gates import run_suite
from rung2.engine2 import PriorityEngine
from whole import protocol as wprotocol

from . import plan, protocol, references

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
as_json = pl_gates.as_json
projection = pl_gates.projection
Replay = pl_gates.Replay
replay_is_the_run = ch_gates.replay_is_the_run

# The modules on the proposer's path, and the names they may not carry: `PLAN_SPOTCHECK.md`'s
# `N-g2` names, the label's and the record fields that carry it or the system's own decision.
PROPOSER_PATH = ("plan.py", "protocol.py", "run.py")
FORBIDDEN = esc_gates.TRUTH_NAMES | {"truth_rule", "correct", "proposal_action_correct",
                                     "predicted"}


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        """What a record carries about the checks it was written behind."""
        return {"RP-g1": self.g1, "RP-g2": self.g2, "RP-g3": self.g3, "RP-g4": self.g4}


# ---------------------------------------------------------------------------
# RP-g1
# ---------------------------------------------------------------------------

def closed_runs_v1c_text() -> dict[str, dict[str, Any]]:
    """The twelve closed runs that send v1c's text at their reported errors,
    read-only, by name: the nine v1c runs and `PLAN_IMPASSE.md`'s three v1n."""
    runs = references.closed_runs()
    return {name: runs[name] for name in references.v1c_text_runs()}


def impasse_verdicts() -> dict[str, Any]:
    """`PLAN_IMPASSE.md`'s six verdicts, again, from its six runs."""
    recorded = json.loads(im_plan.score_path().read_text())["verdicts"]
    records, missing = im_score.read_records()
    runs = {a: [im_score.read_run(rec) for rec in records[a]] for a in im_plan.ARMS}
    got = {rid: im_score.row(rid, runs) for rid in im_score.ALL_ROWS}
    off = [rid for rid in sorted(recorded)
           if rid not in got or projection(got[rid]) != projection(recorded[rid])]
    return {"rows": len(got), "missing_runs": missing, "departing": off,
            "passes": not off and not missing and len(got) == len(recorded) == 6}


def impasses_own_checks() -> dict[str, Any]:
    """`IM-g1` to `IM-g3`, called, without the suite this module runs once. They
    call `PLAN_WHOLE.md`'s and `PLAN_PLACEMENT.md`'s checks and verdicts."""
    got = im_gates.run_checks(suite=False)
    return {"IM-g1": got.g1["passes"], "IM-g2": got.g2["passes"], "IM-g3": got.g3["passes"],
            "placement_verdicts": got.g1["placement_verdicts"]["passes"],
            "whole_verdicts": got.g1["whole_verdicts"]["passes"],
            "whole_checks": got.g1["whole_checks"]["passes"],
            "passes": got.blocking_pass}


def capturing(cls, paid: dict[str, Any], **attrs):
    """An instance of an arm's proposer class whose two calls build the messages
    the class would send, and whose `answer` keeps them and serves `paid`'s
    answer for the case and round instead of asking."""
    replay = Replay(paid)

    class Capture(cls):
        name = "replay"

        def __init__(self) -> None:
            self.sent: list[list[Any]] = []
            self.decision = None
            self.notice_at: list[dict[str, Any]] = []
            for k, v in attrs.items():
                setattr(self, k, v)

        def answer(self, idx: int, round_: int, messages) -> p.Answer:
            self.sent.append([idx, round_, messages])
            return replay.answer(idx, round_)

    return Capture()


def replayed_with(proposer, draws, propose) -> dict[str, Any]:
    """`placement`'s loop over the corpus with `draws`, a fresh engine, `proposer`
    and `propose`, timed by a clock that reads 0."""
    engine = PriorityEngine(space=MI.space())
    res = pl_loop.run_loop(list(MI.corpus()), plan.labels(), engine, proposer, plan.COVERAGE,
                           draws, propose=propose, clock=lambda: 0.0)
    return as_json(pl_loop.record_of(res, engine))


def v1c_replay(name: str, paid: dict[str, Any]) -> dict[str, Any]:
    """§7: on one closed run, this plan's v1c gives back its rules and causes;
    v1r handed nothing is v1c; and v1r is v1c but for the notice, at the run's
    reported errors alone, naming the decision the record keeps there."""
    draws = plan.draws(plan.stream("v1c", int(name[-1])))
    c = capturing(protocol.PROPOSERS["v1c"], paid)
    r0 = capturing(protocol.PROPOSERS["v1r"], paid, notice=False)
    r = capturing(protocol.PROPOSERS["v1r"], paid)
    rec_c = replayed_with(c, draws, protocol.ESCALATIONS["v1c"])
    rec_r0 = replayed_with(r0, draws, protocol.ESCALATIONS["v1r"])
    rec_r = replayed_with(r, draws, protocol.ESCALATIONS["v1r"])
    rows = {x["idx"]: x for x in paid["records"]}
    rules = {x["rule_id"]: x for x in paid["rules"]}
    errors = sorted(esc["idx"] for esc in paid["escalations"] if esc["kind"] == plan.ERROR)
    named = {x["idx"]: x for x in r.notice_at}
    calls = len(c.sent)
    apart = len(r.sent) == calls
    for x, y in zip(as_json(c.sent), as_json(r.sent)):
        if x[:2] != y[:2]:
            apart = False
        elif x[0] in named:
            apart &= one_paragraph_apart(x[2], y[2], named[x[0]])
        else:
            apart &= x[2] == y[2]
    out = {"calls": calls,
           "replay_is_the_run": replay_is_the_run(rec_c, paid),
           "records_alike": rec_c == rec_r0 == rec_r,
           "handed_nothing_is_v1c": as_json(r0.sent) == as_json(c.sent) and not r0.notice_at,
           "apart_at_the_reported_errors_alone": apart,
           "notice_at_the_reported_errors": sorted(named) == errors,
           "naming_the_records_decision": all(
               (named[i]["queue"], named[i]["rule_id"])
               == (rows[i]["engine_action"], rows[i]["engine_rule"]) for i in named),
           "the_rule_as_the_record_keeps_it": all(
               named[i]["rule"] == rendered(rules[named[i]["rule_id"]]) for i in named),
           "reported_errors": len(errors),
           "first_calls": sum(1 for x in c.sent if x[1] == 0),
           "placement_calls": sum(1 for x in c.sent if x[1] == 1),
           "calls_with_the_notice": sum(1 for x in r.sent if x[0] in named)}
    out["passes"] = (calls > 0 and out["replay_is_the_run"] and out["records_alike"]
                     and out["handed_nothing_is_v1c"]
                     and out["apart_at_the_reported_errors_alone"]
                     and out["notice_at_the_reported_errors"]
                     and out["naming_the_records_decision"]
                     and out["the_rule_as_the_record_keeps_it"]
                     and out["reported_errors"] > 0 and out["placement_calls"] > 0)
    return out


def rendered(rule: dict[str, Any]) -> str:
    """A record's rule as the notice writes it: its identifier, its conditions
    and its queue, with no side."""
    return protocol.Decision(rule["action"], rule["rule_id"],
                             tuple((c["attr"], c["op"], c["value"])
                                   for c in rule["conditions"])).rendered()


def one_paragraph_apart(v1c: list[dict[str, str]], v1r: list[dict[str, str]],
                        named: dict[str, Any]) -> bool:
    """Whether two calls' messages are one paragraph apart, the notice's, filled
    with the decision `notice_at` keeps: the review paragraph, the queue line and
    the rule lines over the rule as it was rendered."""
    base = (protocol.REVIEW_PARAGRAPH + protocol.QUEUE_LINE.format(cola=named["queue"])
            + protocol.RULE_LINES.format(regla=named["rule"]))
    return wprotocol.one_paragraph_apart(v1c, v1r, base=base)


def gate_g1(suite: bool = True) -> dict[str, Any]:
    verdicts = impasse_verdicts()
    own = impasses_own_checks()
    replays = {name: v1c_replay(name, rec) for name, rec in closed_runs_v1c_text().items()}
    v1c_runs = [n for n in replays if n.split("_")[1] == "v1c"]
    tests = run_suite() if suite else {"ran": False, "passes": None}
    return {"what": "PLAN_IMPASSE.md's verdicts come back from its runs and its blocking "
                    "checks pass, with PLAN_WHOLE.md's and PLAN_PLACEMENT.md's; this plan's "
                    "v1c is those plans' v1c on their nine v1c runs' answers; on the twelve "
                    "runs that send v1c's text at their reported errors, v1r handed nothing "
                    "is v1c, and v1r is v1c but for the notice, at the reported errors alone "
                    "and at every one of them, naming the record's decision; the suite green",
            "impasse_verdicts": verdicts, "impasse_checks": own, "replays": replays,
            "v1c_runs": v1c_runs, "suite": tests,
            "passes": (verdicts["passes"] and own["passes"] and len(v1c_runs) == 9
                       and len(replays) == 12
                       and all(r["passes"] for r in replays.values())
                       and tests["passes"] is not False)}


# ---------------------------------------------------------------------------
# RP-g2
# ---------------------------------------------------------------------------

def quoted_in_the_plan(text: str, path: Path | None = None) -> bool:
    """Whether the plan quotes `text` in a fenced `text` block, byte for byte."""
    body = (path or plan.PLAN).read_text()
    blocks = re.findall(r"^```text\n(.*?)^```$", body, flags=re.S | re.M)
    return text in blocks


def decideds_d_paragraphs() -> dict[str, Any]:
    """Filled at each of `PLAN_DECIDED.md`'s 110 frozen errors, v1r's paragraph
    is that plan's `d` paragraph at the ticket, byte for byte."""
    off = []
    for ticket, (_, _, rid, queue, conditions) in sorted(d_errors.ERRORS.items()):
        mine = protocol.paragraph(protocol.Decision(queue, rid, tuple(conditions)))
        if mine != d_prompts.paragraph(d_prompts.DECIDED, ticket):
            off.append(ticket)
    return {"errors": len(d_errors.ERRORS), "departing": off,
            "passes": not off and len(d_errors.ERRORS) == d_plan.N_TICKETS == 110}


def texts() -> dict[str, Any]:
    """§5: v1c's texts are the ones the nine v1c runs sent; v1r's are v1c's and
    the notice's three parts, `PLAN_DECIDED.md`'s, as its Stage A record froze
    them."""
    runs = references.closed_runs()
    sent = {name: {"texts_sha16": runs[name].get("texts_sha16"),
                   "fingerprint": runs[name].get("fingerprint")}
            for name in references.v1c_text_runs() if name.split("_")[1] == "v1c"}
    sent["pl_smoke"] = {k: json.loads(pl_plan.smoke_path().read_text()).get(k)
                        for k in ("texts_sha16", "fingerprint")}
    by_digest = {name: rec["texts_sha16"] == protocol.digests("v1c")
                 and rec["fingerprint"] == protocol.fingerprint("v1c")
                 for name, rec in sent.items()}
    c, r = protocol.digests("v1c"), protocol.digests("v1r")
    frozen = json.loads(d_plan.sample_path().read_text())["texts_sha16"]
    out = {"v1c_is_reasoned_loops": (protocol.texts("v1c") == p.texts()
                                     and c == p.digests()
                                     and protocol.fingerprint("v1c") == p.fingerprint()),
           "sent_by_the_v1c_runs": by_digest,
           "system_prompt_digest": c["system_prompt"] == plan.SYSTEM_PROMPT_SHA16,
           "v1r_shares_v1cs_four": all(r[k] == c[k] for k in c),
           "v1r_keys": sorted(r) == sorted([*c, *protocol.NOTICE_KEYS]),
           "the_parts_digests": (r["review_paragraph"] == plan.REVIEW_PARAGRAPH_SHA16
                                 and r["queue_line"] == plan.QUEUE_LINE_SHA16
                                 and r["rule_lines"] == plan.RULE_LINES_SHA16),
           "frozen_by_plan_decided": (frozen.get("paragraph_r") == plan.REVIEW_PARAGRAPH_SHA16
                                      and frozen.get("queue_line") == plan.QUEUE_LINE_SHA16
                                      and frozen.get("rule_lines") == plan.RULE_LINES_SHA16
                                      and frozen.get("paragraph_v") == plan.BLIND_BASE_SHA16),
           "blind_base_digest": c["blind_base"] == plan.BLIND_BASE_SHA16,
           "decideds_d_paragraphs": decideds_d_paragraphs()["passes"],
           "opens_with_v2bs_paragraph": protocol.TEMPLATE.startswith(p.BLIND_BASE + "\n"),
           "names_nothing_but_its_slots": all(protocol.names_nothing(t)
                                              for t in protocol.NOTICE_KEYS.values()),
           "two_slots": (protocol.TEMPLATE.count("{cola}") == 1
                         and protocol.TEMPLATE.count("{regla}") == 1
                         and protocol.TEMPLATE.count("{") == 2),
           "ascii": protocol.TEMPLATE.isascii() and protocol.TEMPLATE.endswith("\n"),
           "quoted_in_the_plan": quoted_in_the_plan(protocol.TEMPLATE),
           "fingerprints_differ": protocol.fingerprint("v1c") != protocol.fingerprint("v1r")}
    out["passes"] = all(all(v.values()) if isinstance(v, dict) else v for v in out.values())
    return out


def requests() -> dict[str, Any]:
    """§2.6, §2.7: both arms send one request, `PLAN_PLACEMENT.md`'s, with its
    pin, on a first attempt and on a retry."""
    holder = type("Holder", (), {"model": plan.MODEL})()
    msgs = [{"role": "system", "content": "s"}, {"role": "user", "content": "u"}]
    out: dict[str, Any] = {}
    for attempt in (0, 1):
        ours = {arm: pl_protocol.request_with(plan.PROVIDER, plan.MODEL, arm, msgs, attempt)
                for arm in plan.ARMS}
        theirs = p.Asker.request(holder, "v1b", msgs, attempt)
        out[f"same_for_both_arms_{attempt}"] = ours["v1c"] == ours["v1r"]
        out[f"placements_but_for_the_pin_{attempt}"] = (
            {**ours["v1r"], "extra_body": {**ours["v1r"]["extra_body"], "provider": None}}
            == {**theirs, "extra_body": {**theirs["extra_body"], "provider": None}}
            and ours["v1r"]["extra_body"]["provider"] == plan.PROVIDER)
    out["pin"] = (plan.PROVIDER == pl_plan.PROVIDER
                  == {"order": ["deepinfra/fp8"], "allow_fallbacks": False}
                  and plan.PROVIDER_NAME == pl_plan.PROVIDER_NAME == "DeepInfra")
    out["asker"] = pl_protocol.Asker.__mro__[1] is p.Asker
    return {**out, "passes": all(out.values())}


def literals_in(path: Path) -> set[str]:
    """Every string literal in a module, docstrings included."""
    tree = ast.parse(path.read_text(), filename=str(path))
    return {n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str)}


def no_label_on_the_proposers_path() -> dict[str, Any]:
    leaked = {}
    for name in PROPOSER_PATH:
        path = HERE / name
        found = sorted((esc_gates.names_in(path) | literals_in(path)) & FORBIDDEN)
        if found:
            leaked[name] = found
    return {"modules": [f"reported/{n}" for n in PROPOSER_PATH], "forbidden_names": leaked,
            "passes": not leaked}


def oncall_rules() -> dict[str, Any]:
    """`ONCALL_RULES` is the text's two listed rules of `ONCALL_ESCALATION`."""
    _, _, _, _, queues = references._world()
    got = tuple(sorted((g for g, q in queues.items() if q == plan.ONCALL),
                       key=lambda g: int(g[1:])))
    return {"rules": list(got), "passes": got == plan.ONCALL_RULES}


def drafting() -> dict[str, Any]:
    """§0's figures 1 to 8, from the closed records and the seed."""
    got = references.drafting_reading()
    declared = references.drafting_as_declared(got)
    return {"as_declared": declared, "passes": all(declared.values())}


def gate_g2() -> dict[str, Any]:
    tx, rq, nl, oc, dr = (texts(), requests(), no_label_on_the_proposers_path(),
                          oncall_rules(), drafting())
    return {"what": "v1c's texts are the ones the nine v1c runs sent, and v1r's are v1c's and "
                    "PLAN_DECIDED.md's notice, its d paragraph at every frozen error, quoted in "
                    "the plan; both arms send PLAN_PLACEMENT.md's request with its pin; the "
                    "proposer's path names no label; ONCALL_RULES is the text's; §0's figures "
                    "come back",
            "texts": tx, "requests": rq, "no_label_on_the_proposers_path": nl,
            "oncall_rules": oc, "drafting": dr,
            "passes": all(x["passes"] for x in (tx, rq, nl, oc, dr))}


# ---------------------------------------------------------------------------
# RP-g3
# ---------------------------------------------------------------------------

def gate_g3() -> dict[str, Any]:
    order = plan.schedule()
    arms = [a for a, _ in order]
    ignored = (REPO / ".gitignore").read_text()
    out = {"schedule": [list(x) for x in order],
           "as_declared": [list(x) for x in order] == plan.DECLARED["schedule"],
           "six_runs_three_an_arm": (len(order) == len(set(order)) == 2 * plan.REPS
                                     and all(arms.count(a) == plan.REPS for a in plan.ARMS)),
           "the_arms_alternate": all(a != b for a, b in zip(arms, arms[1:])),
           "each_repetition_in_order": [r for _, r in order] == sorted(r for _, r in order),
           "smoke": ([plan.SMOKE_N, plan.SMOKE_ARM] == [60, "v1r"]
                     and plan.stream(plan.SMOKE_ARM, None) == "smoke"),
           "coverage": plan.COVERAGE == Fraction(1, 2) == pl_plan.COVERAGE,
           "cap": plan.MAX_ESCALATIONS == pl_plan.MAX_ESCALATIONS == 400,
           "draws_are_placements": all(plan.channel_of(a, r) == pl_plan.channel_of("v1c", r)
                                       for a, r in order),
           "the_partial_files_are_ignored": f"{plan.OUT.name}/*.partial.jsonl" in ignored}
    out["passes"] = all(v for k, v in out.items() if k != "schedule")
    return {"what": "the six runs alternate from the arm the seed draws; the smoke run is 60 "
                    "cases under v1r with PLAN_CHANNEL.md's smoke draws; the coverage is 1/2; "
                    "the cap is 400 escalations; run k of both arms reads PLAN_PLACEMENT.md's "
                    "draws of run k; the partial files are ignored by git", **out}


# ---------------------------------------------------------------------------
# All four
# ---------------------------------------------------------------------------

def run_checks(suite: bool = True) -> Checks:
    return Checks(g1=gate_g1(suite=suite), g2=gate_g2(), g3=gate_g3(),
                  g4=plan.gate_signature())


def report(checks: Checks) -> None:
    def mark(g: dict) -> str:
        return "PASS" if g["passes"] else "FAIL"

    g1, g2, g3, g4 = checks.g1, checks.g2, checks.g3, checks.g4
    s, reps = g1["suite"], g1["replays"]
    print(f"\nRP-g1 {mark(g1)}  PLAN_IMPASSE.md's verdicts departing "
          f"{g1['impasse_verdicts']['departing'] or 'none'}; IM-g1 to IM-g3 "
          f"{g1['impasse_checks']['passes']}; v1c is their v1c on "
          f"{sum(reps[n]['replay_is_the_run'] for n in g1['v1c_runs'])} of "
          f"{len(g1['v1c_runs'])} runs; v1r handed nothing is v1c "
          f"{all(r['handed_nothing_is_v1c'] for r in reps.values())}, and apart by the "
          f"notice at the reported errors alone "
          f"{all(r['apart_at_the_reported_errors_alone'] for r in reps.values())}, over "
          f"{sum(r['calls'] for r in reps.values())} calls of {len(reps)} runs")
    print(f"      suite {'not run' if not s.get('ran') else s.get('result')}")
    print(f"RP-g2 {mark(g2)}  texts {g2['texts']['passes']}; requests "
          f"{g2['requests']['passes']}; no label on the proposer's path "
          f"{g2['no_label_on_the_proposers_path']['passes']}; ONCALL_RULES "
          f"{g2['oncall_rules']['passes']}; figures {g2['drafting']['passes']}")
    print(f"RP-g3 {mark(g3)}  the schedule {g3['schedule']}")
    print(f"RP-g4 {'SIGNED' if g4['passes'] else 'UNSIGNED'}  {g4['found']} signature "
          f"line(s), {g4['unsigned']} blank")
    print(f"\nblocking checks: {'PASS' if checks.blocking_pass else 'FAIL'}")
