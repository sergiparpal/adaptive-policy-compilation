"""
`DF-g1` to `DF-g4` of `PLAN_DEFAULT.md` §6: the blocking checks, all free.

They run before any record of the plan is written, and **any failure stops the
plan before a figure exists**. They were written and run before the signature,
so that a failure would become a fix to the draft rather than a signed
amendment.

  DF-g1  The texts. `i`'s and `e`'s prompts are `PLAN_CAUSE.md`'s, digest for
         digest: as its Stage A record froze them, and as its three session
         records asked them, under the same system prompt. `i`'s messages are
         v1n's first call at an impasse, `impasse.protocol.messages_for`, at every
         ticket. `n`'s paragraph is `i`'s and the notice's sentence; `s`'s system
         prompt holds the system prompt's sentence once, after its anchor, and
         with it taken out is the loop's; no other arm's prompt holds either
         sentence, and neither names a queue, a rule or a placeholder. Every arm's
         user message is `i`'s with the paragraph replaced, under the loop's
         system prompt but `s`'s, and every repetition asks its prompt's messages.
         No builder takes a row, and the digests have teeth. The suite is green.
  DF-g2  The request and the instrument. The request is `PLAN_CAUSE.md`'s,
         `placement.protocol.request_with` over the loop's request, with
         DeepInfra's pin, and that plan's three session records carry the same
         model, temperature, settings and pin. No module on the asker's path
         names a label, in a name or a string literal, as `N-g2` reads them. And
         the instrument gives back `PLAN_CAUSE.md`'s records before it reads a
         new answer: `cause/score.py` gives back that plan's six verdicts and its
         classes by arm, fraction for fraction.
  DF-g3  The design. The 136 tickets are `PLAN_CAUSE.md`'s, as its Stage A record
         keeps them, which are `PLAN_HALVES.md`'s; `T_D`, frozen in
         `plan.DEFAULTS`, is the 28 of them whose governing rule is in
         `cause/narrow.py`'s group *many*, by `held` and `group` over all 29
         rules, and the many are `H08`, `H27`, `H28` and `H29`. 544 prompts, 136
         an arm; each pass every prompt once, in its order rebuilt from
         `ORDER_SEED`; the defaults' session its 112 prompts four times each; the
         smoke run two distinct prompts of each arm, outside `T_D`. The partial
         files are ignored by git, and the asker's validity flag is §0's on an
         empty object.
  DF-g4  The signature (`default/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**This module is offline.** It reads `PLAN_CAUSE.md`'s answers for one thing
only: to hold the classes to the record that published them, which that plan's
Stage C did with the same functions. It reads level 3's list over the space
through `whole.references`, never the oracle. It sends nothing, and it prints no
figure of any plan: a check passes or fails.
"""

from __future__ import annotations

import ast
import inspect
import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from harness.domain import ACTIONS

from cause import narrow
from cause import plan as cplan
from cause import prompts as cprompts
from cause import score as cscore
from escalations import gates as esc_gates
from halves import sample as hsample
from impasse import protocol as iprotocol
from placement import protocol as pl_protocol
from reasoned_loop import protocol as p
from reuse.gates import run_suite
from whole import references

from . import plan, population, prompts

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

# What a builder may be handed. A row of a record carries the label (rule B).
BUILDER_PARAMETERS = {"ask": ("arm", "ticket", "case", "rep"),
                      "paragraph": ("arm",),
                      "system_prompt": ("arm",),
                      "user_message": ("arm", "case")}

# The modules on the asker's path, and the names they may not carry. These are
# `PLAN_SPOTCHECK.md`'s `N-g2` names: the label's, and the record fields that
# carry it or the system's own decision.
ASKER_PATH = ("plan.py", "prompts.py", "population.py", "ask.py")
FORBIDDEN = esc_gates.TRUTH_NAMES | {"truth_rule", "correct", "proposal_action_correct",
                                     "predicted"}
RULE_ID = re.compile(r"\b(?:H\d\d|R\d{4})\b")
CAUSE_SESSIONS = ("pass1", "pass2", "oncall")
OURS = (prompts.IMPASSE, prompts.EMPTY)     # the arms PLAN_CAUSE.md asked
MANY = narrow.MANY
DEFAULT_RULES = ("H08", "H27", "H28", "H29")  # §0's defaults, the group many over all 29 rules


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
        return {"DF-g1": self.g1, "DF-g2": self.g2, "DF-g3": self.g3, "DF-g4": self.g4}


def cause_records() -> tuple[dict[str, Any], dict[str, dict]]:
    """`PLAN_CAUSE.md`'s Stage A record and its three session records."""
    sample = json.loads(plan.cause_sample().read_text())
    return sample, {s: json.loads(plan.cause_ask(s).read_text()) for s in CAUSE_SESSIONS}


# ---------------------------------------------------------------------------
# The groups, read off level 3's list over the space
# ---------------------------------------------------------------------------

def groups() -> dict[str, str]:
    """Every listed rule's group, `cause/narrow.py`'s, by how many rules of
    another queue its region holds."""
    _, _, regions, _, queues = references._world()
    return {h: narrow.group(len(narrow.held(regions[h], h, regions, queues)))
            for h in regions}


def defaults_of(tickets) -> tuple[int, ...]:
    """The tickets whose governing rule is a default."""
    gov, grp = hsample.governing(), groups()
    return tuple(t for t in tickets if grp[gov[t][0]] == MANY)


# ---------------------------------------------------------------------------
# DF-g1: the texts
# ---------------------------------------------------------------------------

def i_and_e_are_the_causes(design: population.Design, sample: dict[str, Any],
                           sessions: dict[str, dict]) -> dict[str, Any]:
    """At every ask of `i` and `e`, the digest `PLAN_CAUSE.md` froze in its Stage A
    record and asked in its sessions, under the same system prompt and texts."""
    theirs = sample["design"]["asks"]
    mine = {a.id: a.digest for a in design.asks.values() if a.arm in OURS}
    by_prompt = {a.prompt: a.digest for a in design.asks.values() if a.arm in OURS}
    off = sorted(i for i, a in design.asks.items() if a.arm in OURS
                 and theirs.get(a.prompt, {}).get("digest") != a.digest)
    asked = [(r["prompt"], r["digest"]) for rec in sessions.values() for r in rec["rows"]
             if r["arm"] in OURS]
    rows_off = sorted(i for i, d in asked if by_prompt.get(i) != d)
    texts = sample["texts"]
    out = {"asks": len(mine), "departing": off[:10], "rows_read": len(asked),
           "rows_departing": rows_off[:10],
           "the_system_prompt": (sample["texts_sha16"]["system_prompt"]
                                 == prompts.sha16(prompts.SYSTEM_PROMPT)
                                 and texts["system_prompt"] == prompts.SYSTEM_PROMPT),
           "the_paragraphs": (texts["paragraph_i"] == prompts.PARAGRAPHS[prompts.IMPASSE]
                              and texts["paragraph_e"] == prompts.PARAGRAPHS[prompts.EMPTY])}
    out["passes"] = (not off and not rows_off and out["the_system_prompt"]
                     and out["the_paragraphs"]
                     and len(mine) == len(OURS) * (plan.N_TICKETS
                                                    + plan.N_DEFAULTS * plan.DEFAULTS_REPEATS)
                     and len(asked) == len(OURS) * (2 * plan.N_TICKETS
                                                     + len(cplan.ONCALL) * cplan.ONCALL_REPEATS))
    return out


def i_is_v1ns(design: population.Design) -> dict[str, Any]:
    """`i`'s messages are v1n's first call at an impasse, at every ticket."""
    off = [t for t in design.tickets
           if design.asks[prompts.ask_id(prompts.IMPASSE, t)].messages()
           != iprotocol.messages_for(design.asks[prompts.ask_id(prompts.IMPASSE, t)].case,
                                     impasse=True)]
    return {"tickets": len(design.tickets), "departing": off[:10], "passes": not off}


def the_sentences() -> dict[str, Any]:
    """§2.1's texts: `n` is `i` and the notice's sentence; `s`'s system prompt is
    the loop's with the system prompt's sentence after its anchor, once; no other
    arm carries either sentence, and neither names anything."""
    i, e, n, s = (prompts.PARAGRAPHS[a] for a in prompts.ARMS)
    loop, with_s = p.SYSTEM_PROMPT, prompts.SYSTEM_PROMPT_S
    ns, ss = prompts.NOTICE_SENTENCE, prompts.SYSTEM_SENTENCE
    sentences = (ns, ss)
    out = {
        "i_is_causes_i": i == cprompts.PARAGRAPHS[cprompts.IMPASSE] == iprotocol.NOTICE_BASE,
        "e_is_causes_e": e == cprompts.PARAGRAPHS[cprompts.EMPTY],
        "n_is_i_and_the_sentence": n == i + ns,
        "s_sends_is_paragraph": s == i,
        "the_loops_system_prompt": prompts.SYSTEM_PROMPT == loop == cprompts.SYSTEM_PROMPT,
        "one_anchor": loop.count(prompts.ANCHOR) == 1,
        "the_sentence_once_after_its_anchor": (with_s.count(ss) == 1
                                               and with_s.count(prompts.ANCHOR + ss) == 1),
        "taken_out_it_is_the_loops": with_s.replace(ss, "", 1) == loop,
        "only_s_carries_it": all((prompts.system_prompt(a) == with_s) == (a == prompts.SYSTEM)
                                 for a in prompts.ARMS),
        "only_n_carries_the_notices": all((ns in prompts.PARAGRAPHS[a]) == (a == prompts.NOTICE)
                                          and ns not in prompts.system_prompt(a)
                                          for a in prompts.ARMS),
        "the_four_differ": len({(prompts.system_prompt(a), prompts.PARAGRAPHS[a])
                                for a in prompts.ARMS}) == 4,
        "each_ends_its_line": all(x.endswith("\n") for x in (i, e, n, s, ns, ss)),
        "no_sentence_names_a_queue": not any(q in x for q in ACTIONS for x in sentences),
        "no_sentence_names_a_rule": not any(RULE_ID.search(x) for x in sentences),
        "no_sentence_keeps_a_placeholder": not any("{" in x or "}" in x for x in sentences),
    }
    out["passes"] = all(out.values())
    return out


def one_text_apart(design: population.Design) -> dict[str, Any]:
    """At every ticket each arm sends the loop's system prompt, but `s` its own,
    and a user message that is `i`'s with the paragraph replaced. Every
    repetition asks its prompt's messages."""
    off = []
    for t in design.tickets:
        rest = design.asks[prompts.ask_id(prompts.IMPASSE, t)].user.removeprefix(
            prompts.PARAGRAPHS[prompts.IMPASSE])
        for arm in prompts.ARMS:
            a = design.asks[prompts.ask_id(arm, t)]
            system = prompts.SYSTEM_PROMPT_S if arm == prompts.SYSTEM else p.SYSTEM_PROMPT
            if (a.system != system or not a.user.startswith(prompts.PARAGRAPHS[arm])
                    or a.user.removeprefix(prompts.PARAGRAPHS[arm]) != rest):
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
    a = design.asks[prompts.ask_id(prompts.NOTICE, design.tickets[0])]
    moved = (prompts.digest(a.system, a.user + " ") != a.digest
             and prompts.digest(a.system + " ", a.user) != a.digest)
    return {"digests": len(seen), "collisions": collisions[:10],
            "one_changed_character_moves_the_digest": moved,
            "passes": not collisions and moved}


def gate_g1(design: population.Design, sample: dict[str, Any], sessions: dict[str, dict],
            suite: bool = True) -> dict[str, Any]:
    ie, iv, st = (i_and_e_are_the_causes(design, sample, sessions), i_is_v1ns(design),
                  the_sentences())
    op, bd, dg = one_text_apart(design), builders(), digests(design)
    tests = run_suite() if suite else {"ran": False, "passes": None}
    return {"what": "i and e are PLAN_CAUSE.md's prompts and i v1n's first call at an impasse; "
                    "n and s carry §2.1's sentences where it says, once, naming nothing; the "
                    "arms differ in one text; no builder takes a row; the digests have teeth; "
                    "the suite green",
            "i_and_e_are_the_causes": ie, "i_is_v1ns": iv, "the_sentences": st,
            "one_text_apart": op, "builders": bd, "digests": dg, "suite": tests,
            "passes": (all(x["passes"] for x in (ie, iv, st, op, bd, dg))
                       and tests["passes"] is not False)}


# ---------------------------------------------------------------------------
# DF-g2: the request and the instrument
# ---------------------------------------------------------------------------

def the_request(design: population.Design, sessions: dict[str, dict]) -> dict[str, Any]:
    """What the asker sends, built without a client, and what `PLAN_CAUSE.md`'s
    session records say they sent."""
    msgs = design.asks[prompts.ask_id(prompts.SYSTEM, design.tickets[0])].messages()
    first = {"model": plan.MODEL, "messages": msgs, "max_tokens": plan.MAX_TOKENS,
             "temperature": plan.TEMPERATURE,
             "extra_body": {"reasoning": plan.REASONING, "provider": plan.PROVIDER},
             "response_format": {"type": "json_object"}}
    later = {k: v for k, v in first.items() if k != "response_format"}
    got = [pl_protocol.request_with(plan.PROVIDER, plan.MODEL, prompts.SYSTEM, msgs, k)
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
    return {"modules": [f"default/{n}" for n in ASKER_PATH], "forbidden_names": leaked,
            "passes": not leaked}


def the_instrument(sample: dict[str, Any], sessions: dict[str, dict]) -> dict[str, Any]:
    """`cause/score.py` gives back `PLAN_CAUSE.md`'s six verdicts, fraction for
    fraction, and its classes by arm. Only whether each agrees is kept. The
    standard errors are floats, and are not compared (`CLAUDE.md`, on 3.10)."""
    theirs = json.loads(plan.cause_score().read_text())
    got = cscore.score(sessions, sample)
    verdicts = {rid: (v["verdict"] == theirs["verdicts"][rid]["verdict"]
                      and (v["value"] or {}).get("fraction")
                      == (theirs["verdicts"][rid]["value"] or {}).get("fraction"))
                for rid, v in got["verdicts"].items()}
    classes = got["CA-g"]["classes"] == theirs["CA-g"]["classes"]
    return {"verdicts": verdicts, "classes_by_arm": classes,
            "passes": set(verdicts) == set(cplan.ROWS) and all(verdicts.values()) and classes}


def gate_g2(design: population.Design, sample: dict[str, Any],
            sessions: dict[str, dict]) -> dict[str, Any]:
    rq, nl = the_request(design, sessions), no_label_on_the_asker_path()
    ins = the_instrument(sample, sessions)
    return {"what": "the request is PLAN_CAUSE.md's with DeepInfra's pin, and its records sent "
                    "it; the asker's path names no label; the classes give back "
                    "PLAN_CAUSE.md's records",
            "the_request": rq, "no_label_on_the_asker_path": nl, "the_instrument": ins,
            "passes": rq["passes"] and nl["passes"] and ins["passes"]}


# ---------------------------------------------------------------------------
# DF-g3: the design
# ---------------------------------------------------------------------------

def the_tickets(sample: dict[str, Any]) -> dict[str, Any]:
    """`plan.TICKETS` are `PLAN_CAUSE.md`'s, and `plan.DEFAULTS` is the tickets of
    them a default governs, by level 3's list."""
    grp = groups()
    many = tuple(sorted((h for h, g in grp.items() if g == MANY), key=lambda h: int(h[1:])))
    out = {"cause_tickets": tuple(sample["design"]["tickets"]) == tuple(plan.TICKETS),
           "the_defaults_are_the_many": many == DEFAULT_RULES,
           "t_d_is_the_defaults_tickets": defaults_of(plan.TICKETS) == tuple(plan.DEFAULTS),
           "t_d_is_sorted_and_distinct": list(plan.DEFAULTS) == sorted(set(plan.DEFAULTS)),
           "no_ticket_of_the_seven": not set(plan.ONCALL) & set(plan.DEFAULTS)}
    out["passes"] = (all(out.values()) and len(plan.TICKETS) == plan.N_TICKETS
                     == len(set(plan.TICKETS)) and len(plan.DEFAULTS) == plan.N_DEFAULTS
                     and set(plan.DEFAULTS) <= set(plan.TICKETS))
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
        "the_defaults_session": (sorted(design.sessions["defaults"])
                                 == sorted(population.defaults_ids())
                                 and len(design.sessions["defaults"])
                                 == len(prompts.ARMS) * plan.N_DEFAULTS * plan.DEFAULTS_REPEATS),
        "its_repetitions": all(a.ticket in plan.DEFAULTS and 1 <= a.rep <= plan.DEFAULTS_REPEATS
                               for a in reps),
        "smoke": smoke,
        "smoke_two_distinct_of_each_arm_outside_t_d": (
            len(smoke) == len(set(smoke)) == len(prompts.ARMS) * plan.SMOKE_PER_ARM
            and all(smoke_per[arm] == plan.SMOKE_PER_ARM for arm in prompts.ARMS)
            and all(design.asks[i].ticket not in plan.DEFAULTS for i in smoke)),
    }
    out["passes"] = (all(per[arm] == plan.N_TICKETS for arm in prompts.ARMS)
                     and len(base) == len(prompts.ARMS) * plan.N_TICKETS
                     and out["rebuilt_from_the_seed"]
                     and all(out["each_pass_holds_every_prompt_once"].values())
                     and out["the_passes_differ"] and out["the_defaults_session"]
                     and out["its_repetitions"]
                     and out["smoke_two_distinct_of_each_arm_outside_t_d"])
    return out


def the_guard() -> dict[str, Any]:
    """The partial files are ignored by git. That the paid records are guarded
    is pinned by `tests/test_writer_lists.py`, which reads the guard's name in
    the modules; naming it here would count this module as a writer."""
    ignored = (REPO / ".gitignore").read_text()
    out = {"the_partial_files_are_ignored": "results_default/*.partial.jsonl" in ignored}
    out["passes"] = all(out.values())
    return out


def the_askers_flag(design: population.Design) -> dict[str, Any]:
    """§0's validity, as the asker writes it into a row: an empty object from the
    pinned provider is valid; a failed call, a payload that is not an object and
    another provider's answer are not (`PLAN_HALVES.md`'s lesson)."""
    from . import ask as asker       # imported here: the asker imports this module

    a = design.asks[prompts.ask_id(prompts.NOTICE, design.tickets[0])]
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


def gate_g3(design: population.Design, sample: dict[str, Any]) -> dict[str, Any]:
    tk, ss, gd = the_tickets(sample), asks_and_sessions(design), the_guard()
    fl = the_askers_flag(design)
    return {"what": "the tickets are PLAN_CAUSE.md's and T_D is the defaults' among them; the "
                    "prompts, the passes, the defaults' session and the smoke run are §2.3's; "
                    "the partial files are ignored; the asker's flag is §0's",
            "the_tickets": tk, "asks_and_sessions": ss, "the_guard": gd,
            "the_askers_flag": fl,
            "passes": tk["passes"] and ss["passes"] and gd["passes"] and fl["passes"]}


# ---------------------------------------------------------------------------
# All four
# ---------------------------------------------------------------------------

def run_checks(suite: bool = True) -> Checks:
    design = population.build()
    sample, sessions = cause_records()
    return Checks(g1=gate_g1(design, sample, sessions, suite=suite),
                  g2=gate_g2(design, sample, sessions),
                  g3=gate_g3(design, sample), g4=plan.gate_signature(), design=design)


def report(checks: Checks) -> None:
    def mark(g: dict) -> str:
        return "PASS" if g["passes"] else "FAIL"

    g1, g2, g3, g4 = checks.g1, checks.g2, checks.g3, checks.g4
    s = g1["suite"]
    print(f"\nDF-g1 {mark(g1)}  i and e are PLAN_CAUSE.md's {g1['i_and_e_are_the_causes']['passes']}; "
          f"i is v1n's {g1['i_is_v1ns']['passes']}; the sentences "
          f"{g1['the_sentences']['passes']}; one text apart "
          f"{g1['one_text_apart']['passes']}; builders {g1['builders']['passes']}; "
          f"digests {g1['digests']['passes']}")
    print(f"      suite {'not run' if not s.get('ran') else s.get('result')}")
    print(f"DF-g2 {mark(g2)}  the request {g2['the_request']['passes']}; no label on the "
          f"asker's path {g2['no_label_on_the_asker_path']['passes']}; the instrument "
          f"{g2['the_instrument']['passes']}")
    ss = g3["asks_and_sessions"]
    print(f"DF-g3 {mark(g3)}  the tickets {g3['the_tickets']['passes']}; prompts by arm "
          f"{ss['prompts']}, repetitions {ss['repetitions']}; sessions {ss['passes']}; the "
          f"guard {g3['the_guard']['passes']}; the asker's flag {g3['the_askers_flag']['passes']}")
    print(f"DF-g4 {'SIGNED' if g4['passes'] else 'UNSIGNED'}  {g4['found']} signature "
          f"line(s), {g4['unsigned']} blank")
    print(f"\nblocking checks: {'PASS' if checks.blocking_pass else 'FAIL'}")
