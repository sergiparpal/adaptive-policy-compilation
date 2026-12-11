"""
`HD-g1` to `HD-g4` of `PLAN_HANDED.md` §7: the blocking checks, all free.

They run before any record of the plan is written, and **any failure stops the
plan before a figure exists**. They are written and run before the signature, so
that a failure becomes a fix to the draft rather than a signed amendment.

  HD-g1  The seed and the suite. The suite is green. The seed is read off
         `PLAN_FAMILY.md`'s record by its digest, installs as §0's figure 2
         says, every one of its rules marked as the seed's, and leaves the gap
         and the wrong arrivals figure 2 lists, reported under every stream as
         figure 2 marks them.
  HD-g2  The texts and the requests. Every arm sends level 2's system prompt,
         the one `PLAN_MANUAL.md`'s level-2 loops sent, and v1c's other three
         texts; `d` adds `PLAN_REPORTED.md`'s notice and `l`
         `PLAN_CORRECTIONS.md`'s report, by digest. At every gap ticket of figure
         2 the three arms' first calls are v1c's messages under level 2's system
         prompt; `d`'s carry v1r's notice, filled with the seed's decision, in
         place of v2b's paragraph and nothing else, and `l`'s the report naming
         the ticket's label after v2b's paragraph and nothing else. The at-once
         messages are `PLAN_CORRECTIONS.md`'s at level 2, and `A_0`'s are
         `PLAN_MANUAL.md`'s level-2 compile messages, carrying the digest the
         seed's own row recorded. Every arm sends `PLAN_PLACEMENT.md`'s request
         with its pin, and the at-once asks the same with
         `PLAN_CORRECTIONS.md`'s budget, read without building a client. The
         proposer's path names no label. §0's figures come back.
  HD-g3  The replays and the schedule. Served by `channel.gates.Replay`, each
         of the closed runs the arms' proposers stand on comes back through
         this plan's loop from an empty base, with the system prompt set back:
         `PLAN_PLACEMENT.md`'s three v1c runs under `c`, `PLAN_REPORTED.md`'s
         three v1r runs under `d`, with the notice at the run's `notice_at`,
         and `PLAN_CORRECTIONS.md`'s three L runs under `l`, with its reports.
         Each closed proposer sends the same messages, and level 2's are the
         same but for the system prompt. On the L and v1r runs' answers, `c`'s
         messages are `l`'s and `d`'s at every call but those of a reported
         error. From the seed, the transcriber closes the gap at each stream's
         first escalation and ends at every point, and the copier changes no
         point. The schedule is §2.3's, the smoke §6's, the draws
         `PLAN_CHANNEL.md`'s, and the partial files are ignored by git.
  HD-g4  The signature (`handed/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**No float decides a check.** Counts are compared as integers and digests as
strings.

**This module is offline.** It reads the corpus labels to check the label's
route and to rebuild §0's figures, and the policy through
`handed/references.py`, which reads it through `manual/instrument.py` and
`reasoned_loop/references.py`. It sends nothing, and what a dry run prints is
pass or fail.
"""

from __future__ import annotations

import ast
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any

from harness.domain import ACTIONS

from channel import gates as ch_gates
from channel import plan as ch_plan
from corrections import plan as c_plan
from corrections import prompts as cprompts
from corrections import protocol as cprotocol
from escalations import gates as esc_gates
from family import prompts as fprompts
from manual import instrument as MI
from manual import plan as m_plan
from manual import prompts as mprompts
from placement import gates as pl_gates
from placement import loop as pl_loop
from placement import plan as pl_plan
from placement import protocol as pl_protocol
from placement import run as pl_run
from reasoned_loop import protocol as p
from reported import gates as r_gates
from reported import plan as r_plan
from reported import protocol as rprotocol
from reuse.gates import run_suite
from rung2.engine2 import PriorityEngine

from . import plan, protocol, references, seed

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
as_json = pl_gates.as_json
Replay = pl_gates.Replay
replay_is_the_run = ch_gates.replay_is_the_run

# The modules on the proposer's path, and the names they may not carry: `PLAN_SPOTCHECK.md`'s
# `N-g2` names, the label's and the record fields that carry it or the system's own decision.
# Arm `l`'s label reaches its prompt through `corrections/loop.py`'s route, called, which
# reads `labels[idx][0]`: no name below.
PROPOSER_PATH = ("plan.py", "seed.py", "protocol.py", "run.py")
FORBIDDEN = esc_gates.TRUTH_NAMES | {"truth_rule", "correct", "proposal_action_correct",
                                     "predicted"}
CLOSED = {plan.BLIND: (pl_plan, "v1c"), plan.DECIDED: (r_plan, "v1r"),
          plan.LABELLED: (c_plan, c_plan.LABELLED)}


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
        return {"HD-g1": self.g1, "HD-g2": self.g2, "HD-g3": self.g3, "HD-g4": self.g4}


# ---------------------------------------------------------------------------
# HD-g1: the seed
# ---------------------------------------------------------------------------

def the_seed() -> dict[str, Any]:
    """§0's figure 2, rebuilt from the record by its digest, and every seed
    rule marked as the seed's."""
    try:
        got = references.figure_2()
        inst = seed.install(references.space())
    except seed.SeedError as why:
        return {"refused": str(why), "passes": False}
    out = {"read_by_its_digest": got["payload_sha256_16"] == plan.SEED_SHA256[:16],
           "rules": len(inst.rules) == plan.SEED_RULES == got["rules"],
           "edges_all_accepted": got["edges"] == got["edges_ok"] == plan.SEED_EDGES,
           "space": got["space"] == plan.KEPT_POINTS,
           "the_gap_is_H14s": got["gap"] == got["gap_in_H14"] == plan.GAP_POINTS,
           "marked_as_the_seed": all(r.born_at == plan.SEED_BORN_AT for r in inst.rules),
           "ids_in_order": [r.rule_id for r in inst.rules]
                           == [f"R{k:04d}" for k in range(1, plan.SEED_RULES + 1)],
           "as_declared": got == plan.DECLARED["seed"]}
    return {**out, "passes": all(out.values())}


def gate_g1(suite: bool = True) -> dict[str, Any]:
    s = the_seed()
    tests = run_suite() if suite else {"ran": False, "passes": None}
    return {"what": "the seed is PLAN_FAMILY.md's compile, read by its digest; it installs "
                    "as figure 2 says, its rules marked as the seed's, and leaves figure 2's "
                    "gap and wrong arrivals, reported as figure 2 marks them; the suite green",
            "seed": s, "suite": tests,
            "passes": s["passes"] and tests["passes"] is not False}


# ---------------------------------------------------------------------------
# HD-g2: the texts and the requests
# ---------------------------------------------------------------------------

def level_2_loops() -> dict[str, str | None]:
    """The system prompt `PLAN_MANUAL.md`'s three level-2 loop runs recorded."""
    return {f"L2_r{k}": json.loads(m_plan.loop_path(2, k).read_text()).get("system_prompt")
            for k in range(1, 4)}


def texts() -> dict[str, Any]:
    d = {arm: protocol.digests(arm) for arm in plan.ARMS}
    four = {k: v for k, v in p.digests().items() if k != "system_prompt"}
    out = {"system_prompt_digest": all(x["system_prompt"] == plan.SYSTEM_PROMPT_SHA16
                                       for x in d.values()),
           "system_prompt_is_level_2s": protocol.SYSTEM_PROMPT == mprompts.loop_system_prompt(2),
           "sent_by_plan_manuals_level_2_loops": all(
               s == protocol.SYSTEM_PROMPT for s in level_2_loops().values()),
           "level_3_and_level_1_replaced": (
               protocol.sha256(protocol.LEVEL3_SYSTEM_PROMPT)[:16]
               == plan.LEVEL3_SYSTEM_PROMPT_SHA16
               and protocol.sha256(protocol.LEVEL1_SYSTEM_PROMPT)[:16]
               == plan.LEVEL1_SYSTEM_PROMPT_SHA16),
           "v1cs_other_three": all({k: x[k] for k in four} == four for x in d.values()),
           "blind_base": d[plan.BLIND]["blind_base"] == plan.BLIND_BASE_SHA16,
           "c_keys": sorted(d[plan.BLIND]) == sorted(p.digests()),
           "d_adds_v1rs_notice": (
               {k: d[plan.DECIDED][k] for k in protocol.NOTICE_KEYS}
               == {k: v for k, v in rprotocol.digests("v1r").items() if k in protocol.NOTICE_KEYS}
               == {"review_paragraph": plan.REVIEW_PARAGRAPH_SHA16,
                   "queue_line": plan.QUEUE_LINE_SHA16, "rule_lines": plan.RULE_LINES_SHA16}
               and sorted(d[plan.DECIDED]) == sorted(rprotocol.digests("v1r"))),
           "l_adds_corrections_report": (
               d[plan.LABELLED]["report"] == plan.REPORT_SHA16
               == cprotocol.digests(c_plan.LABELLED)["report"]
               and sorted(d[plan.LABELLED]) == sorted(cprotocol.digests(c_plan.LABELLED))),
           "fingerprints_differ": len({protocol.fingerprint(a) for a in plan.ARMS}) == 3,
           "templates": (protocol.notice_template(plan.DECIDED) == rprotocol.TEMPLATE
                         and protocol.report_template(plan.LABELLED) == cprotocol.REPORT
                         and protocol.notice_template(plan.BLIND) is None
                         and protocol.report_template(plan.BLIND) is None)}
    return {**out, "passes": all(out.values())}


def first_messages(cls, case, idx: int, **attrs) -> list[dict[str, str]]:
    """The messages an arm's proposer class sends at a case's first call, built
    and never sent."""
    class Built(cls):
        def __init__(self) -> None:
            self.reports, self.decision, self.notice_at = {}, None, []
            for k, v in attrs.items():
                setattr(self, k, v)

        def answer(self, idx_: int, round_: int, messages) -> p.Answer:
            self.sent = messages
            return p.Answer(None, {}, None, "stop", 1)

    b = Built()
    b.first(case, idx)
    return as_json(b.sent)


def at_the_gap() -> dict[str, Any]:
    """§7: at every gap ticket of figure 2, the three arms' first calls."""
    eng = seed.engine(references.space())
    cases, labels = references.corpus(), plan.labels()
    off: dict[str, list[int]] = {arm: [] for arm in plan.ARMS}
    named = []
    for idx, *_ in plan.DECLARED["seed"]["wrong"]:
        case, label = cases[idx], labels[idx][0]
        dec = rprotocol.the_decision(eng, case, plan.ERROR)
        named.append([idx, dec.queue, dec.rule_id])
        c = first_messages(protocol.Reporting, case, idx)
        dd = first_messages(protocol.Decided, case, idx, decision=dec)
        ll = first_messages(protocol.Reporting, case, idx, reports={idx: label})
        if c != protocol.at(protocol.SYSTEM_PROMPT, p.messages_for(case)):
            off[plan.BLIND].append(idx)
        if not (dd == protocol.at(protocol.SYSTEM_PROMPT,
                                  rprotocol.messages_for(case, decision=dec))
                and rprotocol.apart_by_the_notice(c, dd, dec)):
            off[plan.DECIDED].append(idx)
        if not (ll == cprotocol.messages_for(case, queue=label, system=protocol.SYSTEM_PROMPT)
                and cprotocol.one_report_apart(c, ll, label) and label == plan.GAP_QUEUE):
            off[plan.LABELLED].append(idx)
    declared = [[w[0], None, w[4]] for w in plan.DECLARED["seed"]["wrong"]]
    out = {"tickets": len(named), "departing": off,
           "the_notice_names_the_seeds_decision": (
               [[i, r] for i, _, r in named] == [[i, r] for i, _, r in declared]
               and all(q != plan.GAP_QUEUE for _, q, _ in named))}
    out["passes"] = (out["tickets"] == 16 and not any(off.values())
                     and out["the_notice_names_the_seeds_decision"])
    return out


def at_once() -> dict[str, Any]:
    """§5.5: `A_l`'s messages are `PLAN_CORRECTIONS.md`'s at level 2, and `A_0`'s
    are `PLAN_MANUAL.md`'s level-2 compile messages, the bytes the seed was
    asked with."""
    from . import ask                 # the asker; it is not imported at the module's top
    cases, labels = references.corpus(), plan.labels()
    labelled = tuple((idx, labels[idx][0]) for idx, *_ in plan.DECLARED["seed"]["wrong"])
    a_l = ask.Ask("t:A_l:1", "t", "A_l", 1, labelled).messages()
    a_0_ask = ask.Ask("t:A_0:1", "t", "A_0", 1, ())
    a_0 = a_0_ask.messages()
    want_l = [{"role": "system", "content": mprompts.compile_system_prompt(2)},
              {"role": "user", "content": cprompts.user_message(
                  [(cases[i], q) for i, q in labelled])}]
    out = {"a_l_is_corrections_at_level_2": a_l == want_l,
           "a_l_but_for_the_system_prompt": a_l[1:] == cprompts.messages(
               [(cases[i], q) for i, q in labelled])[1:],
           "a_0_is_the_compile": a_0 == mprompts.compile_messages(2),
           "compile_prompt_digest": (protocol.sha256(a_0[0]["content"])[:16]
                                     == plan.COMPILE_PROMPT_SHA16),
           "compile_user_digest": (protocol.sha256(a_0[1]["content"])[:16]
                                   == plan.COMPILE_USER_SHA16),
           "header_digest": protocol.sha256(cprompts.HEADER)[:16] == plan.AT_ONCE_HEADER_SHA16,
           "a_0_is_the_seeds_ask": (fprompts.digest(a_0[0]["content"], a_0[1]["content"])
                                    == a_0_ask.digest() == seed.row()["digest"]),
           "texts": ask.digests() == {"compile_prompt": plan.COMPILE_PROMPT_SHA16,
                                      "header": plan.AT_ONCE_HEADER_SHA16,
                                      "compile_user": plan.COMPILE_USER_SHA16}}
    return {**out, "passes": all(out.values())}


def requests() -> dict[str, Any]:
    """§5.4: every arm sends one request, `PLAN_PLACEMENT.md`'s, with its pin,
    on a first attempt and on a retry; the at-once asks the same with
    `PLAN_CORRECTIONS.md`'s budget."""
    holder = type("Holder", (), {"model": plan.MODEL})()
    msgs = [{"role": "system", "content": "s"}, {"role": "user", "content": "u"}]
    out: dict[str, Any] = {}
    for attempt in (0, 1):
        ours = {arm: pl_protocol.request_with(plan.PROVIDER, plan.MODEL, arm, msgs, attempt)
                for arm in plan.ARMS}
        theirs = p.Asker.request(holder, "v1b", msgs, attempt)
        out[f"same_for_every_arm_{attempt}"] = ours["c"] == ours["d"] == ours["l"]
        out[f"placements_but_for_the_pin_{attempt}"] = (
            {**ours["c"], "extra_body": {**ours["c"]["extra_body"], "provider": None}}
            == {**theirs, "extra_body": {**theirs["extra_body"], "provider": None}}
            and ours["c"]["extra_body"]["provider"] == plan.PROVIDER)
        once = cprompts.request(plan.PROVIDER, plan.MODEL, "at once", msgs, attempt)
        out[f"at_once_budget_{attempt}"] = (
            once == {**pl_protocol.request_with(plan.PROVIDER, plan.MODEL, "at once", msgs,
                                                attempt),
                     "max_tokens": plan.AT_ONCE_MAX_TOKENS}
            and plan.AT_ONCE_MAX_TOKENS == 32000)
    out["pin"] = (plan.PROVIDER == pl_plan.PROVIDER == r_plan.PROVIDER == c_plan.PROVIDER
                  == {"order": ["deepinfra/fp8"], "allow_fallbacks": False}
                  and plan.PROVIDER_NAME == pl_plan.PROVIDER_NAME == "DeepInfra")
    out["settings"] = (plan.settings() == pl_plan.settings()
                       and plan.at_once_settings() == c_plan.at_once_settings())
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
    return {"modules": [f"handed/{n}" for n in PROPOSER_PATH], "forbidden_names": leaked,
            "passes": not leaked}


def drafting() -> dict[str, Any]:
    """§0's figures, from the closed records, the text, the truth and the seed."""
    declared = references.as_declared(references.drafting_reading())
    return {"as_declared": declared, "passes": all(declared.values())}


def gate_g2() -> dict[str, Any]:
    tx, gp, ao = texts(), at_the_gap(), at_once()
    rq, nl, dr = requests(), no_label_on_the_proposers_path(), drafting()
    return {"what": "every arm sends level 2's system prompt, PLAN_MANUAL.md's, and v1c's "
                    "other texts; d adds v1r's notice and l the corrections' report; at "
                    "every gap ticket the arms' first calls differ by that paragraph alone; "
                    "the at-once messages are PLAN_CORRECTIONS.md's at level 2 and A_0's the "
                    "seed's own ask; every arm sends PLAN_PLACEMENT.md's request with its pin; "
                    "the proposer's path names no label; §0's figures come back",
            "texts": tx, "at_the_gap": gp, "at_once": ao, "requests": rq,
            "no_label_on_the_proposers_path": nl, "drafting": dr,
            "passes": all(x["passes"] for x in (tx, gp, ao, rq, nl, dr))}


# ---------------------------------------------------------------------------
# HD-g3: the replays
# ---------------------------------------------------------------------------

def capturing(cls, paid: dict[str, Any], **attrs):
    """An instance of a proposer class whose two calls build the messages the
    class would send, and whose `answer` keeps them and serves `paid`'s answer
    for the case and round instead of asking."""
    replay = Replay(paid)

    class Capture(cls):
        name = "replay"

        def __init__(self) -> None:
            self.sent: list[list[Any]] = []
            self.reports, self.decision, self.notice_at = {}, None, []
            for k, v in attrs.items():
                setattr(self, k, v)

        def answer(self, idx: int, round_: int, messages) -> p.Answer:
            self.sent.append([idx, round_, messages])
            return replay.answer(idx, round_)

    return Capture()


def replayed_with(arm: str, proposer, draws) -> dict[str, Any]:
    """This plan's loop under `arm`'s escalation over the corpus, from an empty
    base, timed by a clock that reads 0."""
    engine = PriorityEngine(space=MI.space())
    res = protocol.run_loop(arm, list(MI.corpus()), plan.labels(), engine, proposer, draws,
                            clock=lambda: 0.0)
    return as_json(pl_loop.record_of(res, engine))


def only_the_system_apart(a: list, b: list, sys_a: str, sys_b: str) -> bool:
    """Two calls' messages, call for call, the same but for the system
    prompt, `sys_a` in one and `sys_b` in the other."""
    return len(a) == len(b) > 0 and all(
        x[:2] == y[:2] and len(x[2]) == len(y[2])
        and x[2][0] == {"role": "system", "content": sys_a}
        and y[2][0] == {"role": "system", "content": sys_b}
        and x[2][1:] == y[2][1:]
        for x, y in zip(a, b))


def apart_at_the_errors(c: list, other: list, errors: set[int], apart) -> bool:
    """`c`'s messages and another arm's, call for call: the same at every call
    but those of a reported error, where `apart(c, other, idx)` holds."""
    return len(c) == len(other) > 0 and all(
        x[:2] == y[:2] and (apart(x[2], y[2], x[0]) if x[0] in errors else x[2] == y[2])
        for x, y in zip(c, other))


def closed_replay(arm: str, rep: int) -> dict[str, Any]:
    """§7: one closed run the arm stands on, back through this plan's loop."""
    cplan, proto = CLOSED[arm]
    paid = json.loads(cplan.run_path(proto, rep).read_text())
    draws = plan.draws(plan.stream(arm, rep))
    closed_system = {plan.LABELLED: protocol.LEVEL1_SYSTEM_PROMPT}.get(
        arm, protocol.LEVEL3_SYSTEM_PROMPT)
    theirs_cls = {plan.BLIND: pl_run.Stamped, plan.DECIDED: rprotocol.Stamped,
                  plan.LABELLED: cprotocol.Reporting}[arm]
    ours = capturing(protocol.PROPOSERS[arm], paid, system=closed_system)
    theirs = capturing(theirs_cls, paid)
    level2 = capturing(protocol.PROPOSERS[arm], paid)
    blind2 = capturing(protocol.PROPOSERS[plan.BLIND], paid)
    rec = replayed_with(arm, ours, draws)
    recs = [replayed_with(arm, x, draws) for x in (theirs, level2)]
    rec_c = replayed_with(plan.BLIND, blind2, draws)
    sent, sent2 = as_json(ours.sent), as_json(level2.sent)
    errors = {esc["idx"] for esc in paid["escalations"] if esc["kind"] == plan.ERROR}
    out = {"run": f"{cplan.PLAN.name} {proto} r{rep}", "calls": len(sent),
           "replay_is_the_run": replay_is_the_run(rec, paid),
           "records_alike": all(r == rec for r in recs),
           "the_closed_proposers_messages": sent == as_json(theirs.sent),
           "level_2_but_for_the_system_prompt": only_the_system_apart(
               sent, sent2, closed_system, protocol.SYSTEM_PROMPT),
           "draws_are_the_runs": (paid.get("draws_sha16") == plan.draws_digest(f"r{rep}")
                                  and paid.get("channel_coverage") == str(plan.COVERAGE))}
    if arm == plan.DECIDED:
        named = {x["idx"]: x for x in as_json(level2.notice_at)}
        out["notice_at_as_recorded"] = (as_json(ours.notice_at) == paid.get("notice_at")
                                        == as_json(level2.notice_at)
                                        and sorted(named) == sorted(errors))
        out["c_apart_from_d_at_the_errors_alone"] = (
            rec_c == rec and apart_at_the_errors(
                as_json(blind2.sent), sent2, errors,
                lambda a, b, idx: r_gates.one_paragraph_apart(a, b, named[idx])))
    if arm == plan.LABELLED:
        handed = protocol.reports_handed(ours)
        out["reports_as_recorded"] = (handed == paid.get("reports_handed")
                                      == protocol.reports_handed(level2)
                                      and sorted(int(k) for k in handed) == sorted(errors))
        out["c_apart_from_l_at_the_errors_alone"] = (
            rec_c == rec and apart_at_the_errors(
                as_json(blind2.sent), sent2, errors,
                lambda a, b, idx: cprotocol.one_report_apart(a, b, handed[str(idx)])))
    out["passes"] = all(v for k, v in out.items() if k not in ("run", "calls"))
    return out


def from_the_seed() -> dict[str, Any]:
    """§7: from the seed, the transcriber closes the gap at each stream's first
    escalation and ends at every point; the copier changes no point."""
    first = plan.DECLARED["seed"]["first_reported"]
    reports = plan.DECLARED["seed"]["reported"]
    out: dict[str, Any] = {}
    for s in ("r1", "r2", "r3", "smoke"):
        t, c = references.transcriber(s), references.copier(s)
        at = first[s] if s in first else plan.DECLARED["seed"]["smoke_reported_in_its_cases"][0]
        out[s] = {
            "transcriber_closes_it_at_once": (
                [x[:2] for x in t["escalations"]] == [[at, plan.ERROR]]
                and t["births"] == 1 and t["space"] == plan.SPACE_POINTS
                and t["repair"] == plan.GAP_POINTS and t["harm"] == 0),
            "copier_changes_nothing": (
                [x[0] for x in c["escalations"]]
                == [i for i in reports[s] if i < c["cases"]]
                and all(x[1] == plan.ERROR for x in c["escalations"])
                and c["space"] == plan.KEPT_POINTS and c["repair"] == 0 and c["harm"] == 0)}
    out["passes"] = all(all(v.values()) for v in out.values() if isinstance(v, dict))
    return out


def schedule() -> dict[str, Any]:
    order = plan.schedule()
    arms = [a for a, _ in order]
    ignored = (REPO / ".gitignore").read_text()
    out = {"as_declared": [list(x) for x in order] == plan.DECLARED["schedule"],
           "nine_runs_three_an_arm": (len(order) == len(set(order)) == 3 * plan.REPS
                                      and all(arms.count(a) == plan.REPS for a in plan.ARMS)),
           "each_repetition_in_the_drawn_order": all(
               arms[3 * k:3 * k + 3] == plan.arm_order() for k in range(plan.REPS)),
           "each_repetition_in_turn": [r for _, r in order] == sorted(r for _, r in order),
           "smoke": (plan.SMOKE_N == 33 and list(plan.SMOKE_ARMS) == plan.arm_order()
                     and all(plan.stream(a, None) == "smoke" for a in plan.ARMS)
                     and plan.draws("smoke") == ch_plan.draws("smoke")),
           "coverage": plan.COVERAGE == Fraction(1, 2) == pl_plan.COVERAGE,
           "cap": plan.MAX_ESCALATIONS == pl_plan.MAX_ESCALATIONS == 400,
           "failures_in_a_row": plan.MAX_CONSECUTIVE_FAILURES == 5,
           "draws_are_the_channels": all(
               plan.draws(plan.stream(a, r)) == ch_plan.draws(f"r{r}")
               and plan.channel_of(a, r) == pl_plan.channel_of("v1c", r)
               for a, r in order),
           "order_seed_above_every_other": plan.ORDER_SEED > max(
               pl_plan.ORDER_SEED, r_plan.ORDER_SEED, c_plan.ORDER_SEED, 173),
           "the_partial_files_are_ignored": f"{plan.OUT.name}/*.partial.jsonl" in ignored}
    return {**out, "passes": all(out.values())}


def gate_g3() -> dict[str, Any]:
    replays = {f"{arm}_r{rep}": closed_replay(arm, rep)
               for arm in plan.ARMS for rep in range(1, plan.REPS + 1)}
    seeded, sch = from_the_seed(), schedule()
    return {"what": "PLAN_PLACEMENT.md's v1c runs come back under c, PLAN_REPORTED.md's v1r "
                    "runs under d with their notices, PLAN_CORRECTIONS.md's L runs under l "
                    "with their reports, through this plan's loop from an empty base with "
                    "the system prompt set back; level 2 changes the system prompt alone; c "
                    "differs from d and l at the reported errors alone; from the seed the "
                    "transcriber closes the gap at once and the copier changes nothing; the "
                    "schedule is §2.3's",
            "replays": replays, "from_the_seed": seeded, "schedule": sch,
            "schedule_list": [list(x) for x in plan.schedule()],
            "passes": (all(r["passes"] for r in replays.values()) and len(replays) == 9
                       and seeded["passes"] and sch["passes"])}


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
    s, reps = g1["suite"], g3["replays"]
    print(f"\nHD-g1 {mark(g1)}  the seed {g1['seed']['passes']}")
    print(f"      suite {'not run' if not s.get('ran') else s.get('result')}")
    print(f"HD-g2 {mark(g2)}  texts {g2['texts']['passes']}; at the gap tickets "
          f"{g2['at_the_gap']['passes']}; at-once messages {g2['at_once']['passes']}; requests "
          f"{g2['requests']['passes']}; no label on the proposer's path "
          f"{g2['no_label_on_the_proposers_path']['passes']}; figures "
          f"{g2['drafting']['passes']}")
    print(f"HD-g3 {mark(g3)}  closed runs back {sum(r['passes'] for r in reps.values())} of "
          f"{len(reps)}, over {sum(r['calls'] for r in reps.values())} calls; from the seed "
          f"{g3['from_the_seed']['passes']}; the schedule {g3['schedule_list']}")
    print(f"HD-g4 {'SIGNED' if g4['passes'] else 'UNSIGNED'}  {g4['found']} signature "
          f"line(s), {g4['unsigned']} blank")
    print(f"\nblocking checks: {'PASS' if checks.blocking_pass else 'FAIL'}")
