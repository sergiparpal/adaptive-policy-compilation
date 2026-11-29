"""
`DE-g1` to `DE-g4` of `PLAN_DECIDED.md` §6: the blocking checks, all free.

They run before any record of the plan is written, and **any failure stops the
plan before a figure exists**. They were written and run before the signature,
so that a failure would become a fix to the draft rather than a signed
amendment.

  DE-g1  The texts. `v`'s and `r`'s prompts are `PLAN_CAUSE.md`'s, digest for
         digest, at every ask of every session: as its Stage A record froze
         them, and as its three session records asked them, under the same
         system prompt and paragraphs. `v`'s messages are the loop's first
         call, `reasoned_loop.protocol.messages_for`, at every ticket. `q` is `r`
         and the queue line, and `d` is `q` and the rule lines, at every ticket:
         each names the frozen error's queue, and `d` its rule as `Rule2.render`
         writes it with no side. No paragraph names the ticket's own queue or
         keeps a placeholder. Every arm's message differs from `v`'s in the
         paragraph alone, and every repetition asks its prompt's messages. No
         builder takes a row, and the digests have teeth. The suite is green.
  DE-g2  The request and the instrument. The request is `PLAN_CAUSE.md`'s,
         `placement.protocol.request_with` over the loop's request, with
         DeepInfra's pin, and that plan's three session records carry the same
         model, temperature, settings and pin. No module on the asker's path
         names a label, in a name or a string literal, as `N-g2` reads them.
         And the instrument gives back `PLAN_CAUSE.md`'s records before it reads
         a new answer: `cause/score.py`, run over them, gives back its six
         verdicts, fraction for fraction, and its classes by arm.
  DE-g3  The design. The tickets are the 110 of `PLAN_HALVES.md`'s 136 at which
         one of the 30 runs met a reported error, and the seven are
         `PLAN_CAUSE.md`'s. Every frozen error is one of its ticket's reported
         errors, with the queue and the rule its run's record keeps, and the
         draw at `EVENT_SEED`, rebuilt from the 30 records, gives each one back.
         No frozen queue is its ticket's governing rule's. 440 prompts, 110 an
         arm; each pass every prompt once, in its order rebuilt from
         `ORDER_SEED`; the rarest queue's session its 28 prompts four times
         each; the smoke run two distinct prompts of each arm, outside the
         seven. The partial files are ignored by git, and the asker's validity
         flag is §0's on an empty object.
  DE-g4  The signature (`decided/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**This module is offline.** It reads `PLAN_CAUSE.md`'s answers for one thing
only: to hold the instrument to the record that published its verdicts, which
that plan's Stage C did with the same functions. It reads the 30 loop runs'
records to hold the tickets and the frozen errors, and level 3's list over the
space through `halves.sample.governing`, never the oracle. It sends nothing, and
it prints no figure of any plan: a check passes or fails.
"""

from __future__ import annotations

import ast
import inspect
import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from harness.domain import ACTIONS

from cause import gates as cgates
from cause import prompts as cprompts
from cause import score as cscore
from escalations import gates as esc_gates
from halves import gates as hgates
from halves import plan as hplan
from halves import sample as hsample
from impasse import plan as iplan
from placement import protocol as pl_protocol
from reasoned_loop import protocol as p
from reuse.gates import run_suite

from . import errors, plan, population, prompts

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

# What a builder may be handed. A row of a record carries the label (rule B).
BUILDER_PARAMETERS = {"ask": ("arm", "ticket", "case", "rep"),
                      "paragraph": ("arm", "ticket"),
                      "system_prompt": ("arm",),
                      "user_message": ("arm", "ticket", "case")}

# The modules on the asker's path, and the names they may not carry: `N-g2`'s,
# as `PLAN_CAUSE.md`'s checks read them.
ASKER_PATH = ("plan.py", "errors.py", "prompts.py", "population.py", "ask.py")
FORBIDDEN = cgates.FORBIDDEN
RULE_ID = cgates.RULE_ID
CAUSE_SESSIONS = ("pass1", "pass2", "oncall")
OURS = (prompts.V2B, prompts.REVIEW)     # the arms PLAN_CAUSE.md asked
ERROR = "ERROR"


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    design: population.Design

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        """What a record carries about the checks it was written behind."""
        return {"DE-g1": self.g1, "DE-g2": self.g2, "DE-g3": self.g3, "DE-g4": self.g4}


# ---------------------------------------------------------------------------
# The closed records
# ---------------------------------------------------------------------------

def cause_records() -> tuple[dict[str, Any], dict[str, dict]]:
    """`PLAN_CAUSE.md`'s Stage A record and its three session records."""
    sample = json.loads(plan.cause_sample().read_text())
    return sample, {s: json.loads(plan.cause_ask(s).read_text()) for s in CAUSE_SESSIONS}


def loop_records() -> dict[str, list[tuple[str, dict]]]:
    """The 30 runs §0's figure 1 counts, by loop group in figure 2's order:
    `PLAN_CAUSE.md`'s 24, as `halves/gates.py` reads them, and
    `PLAN_IMPASSE.md`'s six. Within a group, by run name."""
    loops = hgates.loop_records()
    loops["impasse"] = [(f"{arm}_r{rep}", json.loads(iplan.run_path(arm, rep).read_text()))
                        for arm, rep in iplan.schedule()]
    return {g: sorted(loops[g], key=lambda x: x[0]) for g in plan.LOOP_GROUPS}


def reported_errors(loops: dict[str, list[tuple[str, dict]]]) -> list[dict[str, Any]]:
    """Every reported error of the 30 runs, in figure 2's order of groups and
    then by run: the ticket, the run, the rule that decided and the queue the
    base sent the ticket to, with the rule's conditions as the run keeps them."""
    out = []
    for g in plan.LOOP_GROUPS:
        for name, rec in loops[g]:
            rules = {r["rule_id"]: r for r in rec["rules"]}
            for x in rec["records"]:
                if x.get("escalated") and x.get("cause") == ERROR:
                    rule = rules[x["engine_rule"]]
                    out.append({"ticket": x["idx"], "group": g, "run": name,
                                "rule": rule["rule_id"], "queue": x["engine_action"],
                                "conditions": tuple((c["attr"], c["op"], c["value"])
                                                    for c in rule["conditions"])})
    return out


def as_entry(e: dict[str, Any]) -> tuple:
    return (e["group"], e["run"], e["rule"], e["queue"], e["conditions"])


def drawn(loops: dict[str, list[tuple[str, dict]]]) -> dict[int, tuple]:
    """The draw of §0's figure 4, rebuilt: at each ticket of `PLAN_HALVES.md`'s
    136 that met a reported error, one of them at `plan.event_rng`."""
    at: dict[int, list[tuple]] = {}
    for e in reported_errors(loops):
        if e["ticket"] in hplan.TICKETS:
            at.setdefault(e["ticket"], []).append(as_entry(e))
    return {t: plan.event_rng(t).choice(evs) for t, evs in sorted(at.items())}


# ---------------------------------------------------------------------------
# DE-g1: the texts
# ---------------------------------------------------------------------------

def v_and_r_are_causes(design: population.Design, sample: dict[str, Any],
                       sessions: dict[str, dict]) -> dict[str, Any]:
    """At every ask of `v` and `r`, the digest `PLAN_CAUSE.md` froze in its Stage A
    record and asked in its sessions, under the same system prompt and
    paragraphs."""
    theirs = sample["design"]["asks"]
    mine = {i: a.digest for i, a in design.asks.items() if a.arm in OURS}
    off = sorted(i for i, d in mine.items() if theirs.get(i, {}).get("digest") != d)
    asked = [(r["id"], r["digest"]) for rec in sessions.values() for r in rec["rows"]
             if r["id"] in mine]
    rows_off = sorted(i for i, d in asked if mine.get(i) != d)
    texts = sample["texts"]
    out = {"asks": len(mine), "departing": off[:10], "rows_read": len(asked),
           "rows_departing": rows_off[:10],
           "the_system_prompt": texts["system_prompt"] == prompts.SYSTEM_PROMPT,
           "the_paragraphs": (texts["paragraph_v"] == prompts.BLIND_BASE
                              and texts["paragraph_r"] == prompts.REVIEW_PARAGRAPH)}
    n_reps = len(plan.ONCALL) * plan.ONCALL_REPEATS
    out["passes"] = (not off and not rows_off and out["the_system_prompt"]
                     and out["the_paragraphs"]
                     and len(mine) == len(OURS) * (plan.N_TICKETS + n_reps)
                     and len(asked) == len(OURS) * (2 * plan.N_TICKETS + n_reps))
    return out


def v_is_the_loops(design: population.Design) -> dict[str, Any]:
    """`v`'s messages are the loop's first call at every ticket."""
    off = [t for t in design.tickets
           if design.asks[prompts.ask_id(prompts.V2B, t)].messages()
           != p.messages_for(design.asks[prompts.ask_id(prompts.V2B, t)].case)]
    return {"tickets": len(design.tickets), "departing": off[:10], "passes": not off}


def the_lines(governing: dict[int, tuple[str, str]] | None = None) -> dict[str, Any]:
    """§2.1's texts at every ticket: `v` and `r` as `PLAN_CAUSE.md` sent them, `q`
    as `r` and the queue line, `d` as `q` and the rule lines, the rule written
    with no side, and no paragraph naming the ticket's own queue."""
    governing = governing or hsample.governing()
    off: dict[str, list[int]] = {}

    def flag(what: str, t: int) -> None:
        off.setdefault(what, []).append(t)

    for t in plan.TICKETS:
        v, r, q, d = (prompts.paragraph(a, t) for a in prompts.ARMS)
        rule, queue = prompts.rule_of(t), prompts.queue_of(t)
        written = rule.render()
        if q != r + prompts.QUEUE_LINE.format(cola=queue):
            flag("q_is_r_and_the_queue_line", t)
        if d != q + prompts.RULE_LINES.format(regla=written):
            flag("d_is_q_and_the_rule_lines", t)
        if "[gana a" in written or "[pierde con" in written or rule.beats or rule.loses_to:
            flag("the_rule_has_no_side", t)
        if rule.action != queue or queue not in ACTIONS:
            flag("the_rule_sends_to_the_queue_named", t)
        if RULE_ID.findall(d) != [rule.rule_id] or RULE_ID.search(q):
            flag("only_d_names_a_rule_and_only_its_own", t)
        if queue == governing[t][1] or any(governing[t][1] in x for x in (q, d)):
            flag("no_paragraph_names_the_tickets_queue", t)
        if any("{" in x or "}" in x for x in (v, r, q, d)):
            flag("no_placeholder_is_left", t)
        if len({v, r, q, d}) != 4 or not all(x.endswith("\n") for x in (v, r, q, d)):
            flag("the_four_differ_and_end_their_lines", t)
    fixed = {"v_is_causes_v_and_v2bs": (prompts.BLIND_BASE == cprompts.PARAGRAPHS["v"]
                                        == p.BLIND_BASE),
             "r_is_causes_r": prompts.REVIEW_PARAGRAPH == cprompts.PARAGRAPHS["r"]}
    out = {**fixed, "departing": {k: v[:10] for k, v in sorted(off.items())},
           "tickets": len(plan.TICKETS)}
    out["passes"] = all(fixed.values()) and not off
    return out


def one_paragraph_apart(design: population.Design) -> dict[str, Any]:
    """At every ticket each arm sends the loop's system prompt, and a user
    message that is `v`'s with the paragraph replaced. Every repetition asks
    its prompt's messages."""
    off = []
    for t in design.tickets:
        rest = design.asks[prompts.ask_id(prompts.V2B, t)].user.removeprefix(prompts.BLIND_BASE)
        for arm in prompts.ARMS:
            a = design.asks[prompts.ask_id(arm, t)]
            par = prompts.paragraph(arm, t)
            if (a.system != prompts.SYSTEM_PROMPT or not a.user.startswith(par)
                    or a.user.removeprefix(par) != rest):
                off.append(a.id)
    reps = [a for a in design.asks.values() if a.rep]
    unlike = [a.id for a in reps if a.messages() != design.asks[a.prompt].messages()]
    return {"departing": off[:10], "repetitions": len(reps), "repetitions_departing": unlike[:10],
            "passes": not off and not unlike}


def builders() -> dict[str, Any]:
    got = {name: tuple(inspect.signature(getattr(prompts, name)).parameters)
           for name in BUILDER_PARAMETERS}
    return {"parameters": got, "passes": got == BUILDER_PARAMETERS}


def digests(design: population.Design) -> dict[str, Any]:
    seen: dict[str, set[tuple[str, str]]] = {}
    for a in design.asks.values():
        seen.setdefault(a.digest, set()).add((a.system, a.user))
    collisions = [d for d, t in seen.items() if len(t) > 1]
    a = design.asks[prompts.ask_id(prompts.DECIDED, design.tickets[0])]
    moved = prompts.digest(a.system, a.user + " ") != a.digest
    return {"digests": len(seen), "collisions": collisions[:10],
            "one_changed_character_moves_the_digest": moved,
            "passes": not collisions and moved}


def gate_g1(design: population.Design, sample: dict[str, Any], sessions: dict[str, dict],
            suite: bool = True) -> dict[str, Any]:
    vr, vl, ln = v_and_r_are_causes(design, sample, sessions), v_is_the_loops(design), \
        the_lines()
    op, bd, dg = one_paragraph_apart(design), builders(), digests(design)
    tests = run_suite() if suite else {"ran": False, "passes": None}
    return {"what": "v and r are PLAN_CAUSE.md's prompts and v the loop's first call; q and d "
                    "are r with the frozen error's queue, and its rule, as §2.1 says, naming "
                    "no ticket's own queue; the arms differ in the paragraph alone; no builder "
                    "takes a row; the digests have teeth; the suite green",
            "v_and_r_are_causes": vr, "v_is_the_loops": vl, "the_lines": ln,
            "one_paragraph_apart": op, "builders": bd, "digests": dg, "suite": tests,
            "passes": (all(x["passes"] for x in (vr, vl, ln, op, bd, dg))
                       and tests["passes"] is not False)}


# ---------------------------------------------------------------------------
# DE-g2: the request and the instrument
# ---------------------------------------------------------------------------

def the_request(design: population.Design, sessions: dict[str, dict]) -> dict[str, Any]:
    """What the asker sends, built without a client, and what `PLAN_CAUSE.md`'s
    session records say they sent."""
    msgs = design.asks[prompts.ask_id(prompts.DECIDED, design.tickets[0])].messages()
    first = {"model": plan.MODEL, "messages": msgs, "max_tokens": plan.MAX_TOKENS,
             "temperature": plan.TEMPERATURE,
             "extra_body": {"reasoning": plan.REASONING, "provider": plan.PROVIDER},
             "response_format": {"type": "json_object"}}
    later = {k: v for k, v in first.items() if k != "response_format"}
    got = [pl_protocol.request_with(plan.PROVIDER, plan.MODEL, prompts.DECIDED, msgs, k)
           for k in (0, 1)]
    same = [rec.get("model") == plan.MODEL and rec.get("temperature") == plan.TEMPERATURE
            and rec.get("settings") == plan.settings() and rec.get("provider") == plan.PROVIDER
            for rec in sessions.values()]
    out = {"first_attempt": got[0] == first, "a_retry": got[1] == later,
           "settings": plan.settings() == {"reasoning": plan.REASONING,
                                           "max_tokens": plan.MAX_TOKENS},
           "the_pin": plan.PROVIDER == {"order": ["deepinfra/fp8"], "allow_fallbacks": False},
           "cause_records": len(sessions), "cause_records_sent_it": all(same)}
    out["passes"] = (out["first_attempt"] and out["a_retry"] and out["settings"]
                     and out["the_pin"] and len(sessions) == len(CAUSE_SESSIONS) and all(same))
    return out


def literals_in(path: Path) -> set[str]:
    """Every string literal in a module, docstrings included."""
    tree = ast.parse(path.read_text(), filename=str(path))
    return {n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str)}


def no_label_on_the_asker_path() -> dict[str, Any]:
    leaked = {}
    for name in ASKER_PATH:
        path = HERE / name
        found = sorted((esc_gates.names_in(path) | literals_in(path)) & FORBIDDEN)
        if found:
            leaked[name] = found
    return {"modules": [f"decided/{n}" for n in ASKER_PATH], "forbidden_names": leaked,
            "passes": not leaked}


def the_instrument(sample: dict[str, Any], sessions: dict[str, dict]) -> dict[str, Any]:
    """`cause/score.py`, run over `PLAN_CAUSE.md`'s records, gives back that plan's
    six verdicts, fraction for fraction, and its classes by arm. Only whether
    each agrees is kept. The standard errors are floats, and are not compared
    (`CLAUDE.md`, on 3.10)."""
    theirs = json.loads(plan.cause_score().read_text())
    got = cscore.score(sessions, sample)
    verdicts = {rid: (v["verdict"] == theirs["verdicts"][rid]["verdict"]
                      and (v["value"] or {}).get("fraction")
                      == (theirs["verdicts"][rid]["value"] or {}).get("fraction"))
                for rid, v in got["verdicts"].items()}
    classes = got["CA-g"]["classes"] == theirs["CA-g"]["classes"]
    return {"verdicts": verdicts, "classes_by_arm": classes,
            "passes": (len(verdicts) == 6 and all(verdicts.values()) and classes)}


def gate_g2(design: population.Design, sample: dict[str, Any],
            sessions: dict[str, dict]) -> dict[str, Any]:
    rq, nl = the_request(design, sessions), no_label_on_the_asker_path()
    ins = the_instrument(sample, sessions)
    return {"what": "the request is PLAN_CAUSE.md's with DeepInfra's pin, and its records "
                    "sent it; the asker's path names no label; cause/score.py gives back "
                    "PLAN_CAUSE.md's verdicts and classes",
            "the_request": rq, "no_label_on_the_asker_path": nl, "the_instrument": ins,
            "passes": rq["passes"] and nl["passes"] and ins["passes"]}


# ---------------------------------------------------------------------------
# DE-g3: the design
# ---------------------------------------------------------------------------

def the_tickets(loops: dict[str, list[tuple[str, dict]]]) -> dict[str, Any]:
    """`plan.TICKETS` are `PLAN_HALVES.md`'s that met a reported error in the 30
    runs, and the seven are the rarest queue's."""
    met = sorted({e["ticket"] for e in reported_errors(loops)} & set(hplan.TICKETS))
    out = {"the_reported_tickets": tuple(met) == plan.TICKETS,
           "the_seven": (tuple(hgates.rarest_queue_tickets()) == plan.ONCALL == hplan.ONCALL
                         and set(plan.ONCALL) <= set(plan.TICKETS)),
           "the_thirty_runs": sum(len(r) for r in loops.values()) == plan.N_RUNS,
           "every_run_at_level_3": all(rec.get("level") == plan.LEVEL
                                       for runs in loops.values() for _, rec in runs)}
    out["passes"] = all(out.values()) and len(plan.TICKETS) == plan.N_TICKETS
    return out


def the_errors(loops: dict[str, list[tuple[str, dict]]],
               governing: dict[int, tuple[str, str]] | None = None) -> dict[str, Any]:
    """Every frozen error is its ticket's draw, rebuilt from the records, and none
    names its ticket's own queue."""
    governing = governing or hsample.governing()
    again = drawn(loops)
    differ = sorted(t for t in plan.TICKETS if again.get(t) != errors.ERRORS.get(t))
    own = sorted(t for t, e in errors.ERRORS.items() if e[3] == governing[t][1])
    out = {"frozen": len(errors.ERRORS), "rebuilt": len(again), "departing": differ[:10],
           "naming_the_tickets_own_queue": own[:10],
           "the_draw_comes_back": not differ and set(again) == set(errors.ERRORS),
           "no_queue_is_the_tickets": not own}
    out["passes"] = (out["the_draw_comes_back"] and out["no_queue_is_the_tickets"]
                     and len(errors.ERRORS) == plan.N_TICKETS)
    return out


def asks_and_sessions(design: population.Design) -> dict[str, Any]:
    base = [a for a in design.asks.values() if a.rep == 0]
    reps = [a for a in design.asks.values() if a.rep]
    per = Counter(a.arm for a in base)
    every = sorted(population.base_ids(design.tickets))
    smoke = design.sessions["smoke"]
    smoke_per = Counter(design.asks[i].arm for i in smoke)
    out = {
        "prompts": {arm: per[arm] for arm in prompts.ARMS},
        "repetitions": len(reps),
        "rebuilt_from_the_seed": population.sessions_for(design.tickets) == design.sessions,
        "each_pass_holds_every_prompt_once": {s: sorted(design.sessions[s]) == every
                                              for s in plan.PASSES},
        "the_passes_differ": design.sessions["pass1"] != design.sessions["pass2"],
        "the_rarest_queues_session": (sorted(design.sessions["oncall"])
                                      == sorted(population.oncall_ids())
                                      and len(design.sessions["oncall"])
                                      == len(prompts.ARMS) * len(plan.ONCALL) * plan.ONCALL_REPEATS),
        "its_repetitions": all(a.ticket in plan.ONCALL and 1 <= a.rep <= plan.ONCALL_REPEATS
                               for a in reps),
        "smoke": smoke,
        "smoke_two_distinct_of_each_arm_outside_the_seven": (
            len(smoke) == len(set(smoke)) == len(prompts.ARMS) * plan.SMOKE_PER_ARM
            and all(smoke_per[arm] == plan.SMOKE_PER_ARM for arm in prompts.ARMS)
            and all(design.asks[i].ticket not in plan.ONCALL for i in smoke)),
    }
    out["passes"] = (all(per[arm] == plan.N_TICKETS for arm in prompts.ARMS)
                     and len(base) == len(prompts.ARMS) * plan.N_TICKETS
                     and out["rebuilt_from_the_seed"]
                     and all(out["each_pass_holds_every_prompt_once"].values())
                     and out["the_passes_differ"] and out["the_rarest_queues_session"]
                     and out["its_repetitions"]
                     and out["smoke_two_distinct_of_each_arm_outside_the_seven"])
    return out


def the_guard() -> dict[str, Any]:
    """The partial files are ignored by git. That the paid records are guarded
    is pinned by `tests/test_writer_lists.py`, which reads the guard's name in
    the modules; naming it here would count this module as a writer."""
    ignored = (REPO / ".gitignore").read_text()
    out = {"the_partial_files_are_ignored": "results_decided/*.partial.jsonl" in ignored}
    out["passes"] = all(out.values())
    return out


def the_askers_flag(design: population.Design) -> dict[str, Any]:
    """§0's validity, as the asker writes it into a row: an empty object from the
    pinned provider is valid; a failed call, a payload that is not an object and
    another provider's answer are not (`PLAN_HALVES.md`'s lesson)."""
    from . import ask as asker       # imported here: the asker imports this module

    a = design.asks[prompts.ask_id(prompts.DECIDED, design.tickets[0])]
    pinned = [{"provider": plan.PROVIDER_NAME}]

    def flag(payload, failure=None, attempts=pinned) -> bool:
        got = type("Got", (), {"payload": payload, "action": None})()
        return asker.row_of("pass1", 0, a, None if failure else got, failure, attempts,
                            0.0)["valid"]

    out = {"an_empty_object_is_valid": flag({}) is True,
           "a_rule_is_valid": flag({"action": ACTIONS[0], "conditions": []}) is True,
           "a_failed_call_is_not": flag(None, failure="RuntimeError: 429") is False,
           "a_string_is_not": flag("{}") is False,
           "another_provider_is_not": flag({}, attempts=[{"provider": "Baidu"}]) is False}
    out["passes"] = all(out.values())
    return out


def gate_g3(design: population.Design,
            loops: dict[str, list[tuple[str, dict]]]) -> dict[str, Any]:
    tk, er = the_tickets(loops), the_errors(loops)
    ss, gd, fl = asks_and_sessions(design), the_guard(), the_askers_flag(design)
    return {"what": "the tickets are PLAN_HALVES.md's that met a reported error in the 30 "
                    "runs; every frozen error is its ticket's draw and names no ticket's own "
                    "queue; the prompts, the passes, the rarest queue's session and the smoke "
                    "run are §2.3's; the partial files are ignored; the asker's flag is §0's",
            "the_tickets": tk, "the_errors": er, "asks_and_sessions": ss, "the_guard": gd,
            "the_askers_flag": fl,
            "passes": (tk["passes"] and er["passes"] and ss["passes"] and gd["passes"]
                       and fl["passes"])}


# ---------------------------------------------------------------------------
# All four
# ---------------------------------------------------------------------------

def run_checks(suite: bool = True) -> Checks:
    design = population.build()
    sample, sessions = cause_records()
    loops = loop_records()
    return Checks(g1=gate_g1(design, sample, sessions, suite=suite),
                  g2=gate_g2(design, sample, sessions),
                  g3=gate_g3(design, loops), g4=plan.gate_signature(), design=design)


def report(checks: Checks) -> None:
    def mark(g: dict) -> str:
        return "PASS" if g["passes"] else "FAIL"

    g1, g2, g3, g4 = checks.g1, checks.g2, checks.g3, checks.g4
    s = g1["suite"]
    print(f"\nDE-g1 {mark(g1)}  v and r are PLAN_CAUSE.md's {g1['v_and_r_are_causes']['passes']}; "
          f"v is the loop's {g1['v_is_the_loops']['passes']}; the lines "
          f"{g1['the_lines']['passes']}; one paragraph apart "
          f"{g1['one_paragraph_apart']['passes']}; builders {g1['builders']['passes']}; "
          f"digests {g1['digests']['passes']}")
    print(f"      suite {'not run' if not s.get('ran') else s.get('result')}")
    print(f"DE-g2 {mark(g2)}  the request {g2['the_request']['passes']}; no label on the "
          f"asker's path {g2['no_label_on_the_asker_path']['passes']}; the instrument "
          f"{g2['the_instrument']['passes']}")
    ss = g3["asks_and_sessions"]
    print(f"DE-g3 {mark(g3)}  the tickets {g3['the_tickets']['passes']}; the errors "
          f"{g3['the_errors']['passes']}; prompts by arm {ss['prompts']}, repetitions "
          f"{ss['repetitions']}; sessions {ss['passes']}; the guard "
          f"{g3['the_guard']['passes']}; the asker's flag {g3['the_askers_flag']['passes']}")
    print(f"DE-g4 {'SIGNED' if g4['passes'] else 'UNSIGNED'}  {g4['found']} signature "
          f"line(s), {g4['unsigned']} blank")
    print(f"\nblocking checks: {'PASS' if checks.blocking_pass else 'FAIL'}")
