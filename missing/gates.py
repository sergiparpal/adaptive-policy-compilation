"""
`MS-g1` to `MS-g4` of `PLAN_MISSING.md` §7: the blocking checks, all free.

They run before any record of the plan is written, and **any failure stops the
plan before a figure exists**. They are written and run before the signature, so
that a failure becomes a fix to the draft rather than a signed amendment.

  MS-g1  The inputs reproduce themselves. The suite is green. `PLAN_IMPASSE.md`'s
         and `PLAN_DEFAULT.md`'s verdicts come back from their records, through
         their scorers, called, and their own blocking checks pass, called. This
         plan's v1n is that plan's v1n: served each of its three v1n runs'
         answers by `placement.gates.Replay`, the loop gives back the run's rules
         and causes case for case, and sends the notice at exactly the run's
         `notice_at`. v1m with the sentence held off sends v1n's messages at every
         call and leaves the same record, and with the notice held off too it
         sends v1c's. v1m is v1n but for the sentence, at the impasses alone: at
         every call of an impasse escalation the messages are v1n's but for the
         first user message, where arm `n`'s paragraph stands in place of arm
         `i`'s, at the start and once; at every other call they are v1c's; and
         the sentence is sent at exactly the record's impasses. At every impasse
         whose ticket is one of `PLAN_HALVES.md`'s 136, v1m's first call is
         `PLAN_DEFAULT.md`'s arm `n`'s ask for the ticket, byte for byte, and
         carries the digest that plan's sessions recorded for it; v1n's is arm
         `i`'s, the same way.
  MS-g2  The protocol is §5's. v1n's five texts are the ones `PLAN_IMPASSE.md`'s
         v1n runs sent, by digest and fingerprint. v1m's paragraph at an impasse
         is `PLAN_DEFAULT.md`'s arm `n`'s by digest, as that plan's three session
         records carry it, digest and bytes; it opens with arm `i`'s paragraph,
         names no queue and no rule, ends in a newline, and is quoted in §5.2 of
         the plan byte for byte; v1m's other four texts are v1c's. Both arms send
         one request, `PLAN_PLACEMENT.md`'s with its pin, read without building a
         client, and it is the one `PLAN_DEFAULT.md`'s sessions were asked under.
         The proposer's path names no label, in a name or a string literal, as
         `N-g2` reads them. `DEFAULTS`, `CROSSING` and `CATCH_ALL` are the text's.
         §0's figures 1 to 9 come back from the records, the text and the seed.
  MS-g3  The schedule is §2.3's: six runs, the arms alternating from the arm
         `ORDER_SEED` draws; the smoke run 30 cases under v1m with
         `PLAN_CHANNEL.md`'s smoke draws; the coverage 1/2; the cap 400; run `k`
         of both arms reading `PLAN_CHANNEL.md`'s draws of run `k`, the draws
         `PLAN_IMPASSE.md`'s run `k` read; the partial files ignored by git.
  MS-g4  The signature (`missing/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**No float decides a check.** Values are compared as fractions and counts as
integers; a closed plan's verdicts are compared on their fractions, verdicts and
labels, never on a float beside them.

**This module is offline.** It reads labels to recompute closed plans' verdicts,
and the policy through `placement`'s, `whole`'s, `cause`'s and `default`'s own
readings, modules already allowed to carry it. It sends nothing, and what a dry
run prints is pass or fail.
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
from channel import plan as ch_plan
from default import gates as d_gates
from default import plan as d_plan
from default import population as d_population
from default import prompts as dprompts
from default import score as d_score
from escalations import gates as esc_gates
from impasse import gates as im_gates
from impasse import plan as im_plan
from impasse import protocol as iprotocol
from impasse import score as im_score
from manual import instrument as MI
from placement import gates as pl_gates
from placement import loop as pl_loop
from placement import plan as pl_plan
from placement import protocol as pl_protocol
from reasoned_loop import protocol as p
from reuse.gates import run_suite
from rung2.engine2 import PriorityEngine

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
DEFAULT_SESSIONS = d_score.WITH_DEFAULTS       # pass1, pass2 and defaults: the three records
TEXT_OF = {"v1n": dprompts.IMPASSE, "v1m": dprompts.NOTICE}   # the ask each first call is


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
        return {"MS-g1": self.g1, "MS-g2": self.g2, "MS-g3": self.g3, "MS-g4": self.g4}


# ---------------------------------------------------------------------------
# MS-g1: the closed plans
# ---------------------------------------------------------------------------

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


def default_verdicts() -> dict[str, Any]:
    """`PLAN_DEFAULT.md`'s six verdicts, again, from its three session records,
    through its scorer, called. Its reader exits on a record that is missing or
    was not produced under that plan's protocol; that is a failure here."""
    recorded = json.loads(d_plan.score_path().read_text())["verdicts"]
    sample = json.loads(d_plan.sample_path().read_text())
    try:
        records = d_score.read_records(d_population.build())
    except SystemExit as why:
        return {"rows": 0, "refused": str(why).strip(), "departing": sorted(recorded),
                "passes": False}
    got = d_score.score(records, sample)["verdicts"]
    off = [rid for rid in sorted(recorded)
           if rid not in got or projection(got[rid]) != projection(recorded[rid])]
    return {"rows": len(got), "departing": off,
            "passes": not off and len(got) == len(recorded) == 6}


def impasses_own_checks() -> dict[str, Any]:
    """`IM-g1` to `IM-g3`, called, without the suite this module runs once. They
    call `PLAN_WHOLE.md`'s and `PLAN_PLACEMENT.md`'s checks and verdicts."""
    got = im_gates.run_checks(suite=False)
    return {"IM-g1": got.g1["passes"], "IM-g2": got.g2["passes"], "IM-g3": got.g3["passes"],
            "placement_verdicts": got.g1["placement_verdicts"]["passes"],
            "whole_verdicts": got.g1["whole_verdicts"]["passes"],
            "whole_checks": got.g1["whole_checks"]["passes"],
            "passes": got.blocking_pass}


def defaults_own_checks() -> dict[str, Any]:
    """`DF-g1` to `DF-g3`, called, without the suite this module runs once."""
    got = d_gates.run_checks(suite=False)
    return {"DF-g1": got.g1["passes"], "DF-g2": got.g2["passes"], "DF-g3": got.g3["passes"],
            "passes": got.blocking_pass}


# ---------------------------------------------------------------------------
# MS-g1: the replays
# ---------------------------------------------------------------------------

def closed_runs_v1n() -> dict[str, dict[str, Any]]:
    """`PLAN_IMPASSE.md`'s three v1n runs, read-only, by name."""
    return {f"im_v1n_r{rep}": json.loads(im_plan.run_path("v1n", rep).read_text())
            for rep in range(1, im_plan.REPS + 1)}


def capturing(cls, paid: dict[str, Any], **attrs):
    """An instance of an arm's proposer class whose two calls build the messages
    the class would send, and whose `answer` keeps them and serves `paid`'s
    answer for the case and round instead of asking."""
    replay = Replay(paid)

    class Capture(cls):
        name = "replay"

        def __init__(self) -> None:
            self.sent: list[list[Any]] = []
            self.impasse = False
            self.notice_at: list[int] = []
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


def recorded_digests() -> dict[str, dict[int, list[str]]]:
    """The digests `PLAN_DEFAULT.md`'s sessions recorded for arm `n`'s asks and
    arm `i`'s, by ticket."""
    out: dict[str, dict[int, set[str]]] = {TEXT_OF[a]: {} for a in plan.ARMS}
    for s in d_plan.SESSIONS:
        for r in json.loads(d_plan.ask_path(s).read_text())["rows"]:
            if r["arm"] in out:
                out[r["arm"]].setdefault(r["ticket"], set()).add(r["digest"])
    return {a: {t: sorted(ds) for t, ds in by.items()} for a, by in out.items()}


def asked_already(arm: str, sent: list[list[Any]], at: set[int],
                  digests: dict[str, dict[int, list[str]]]) -> dict[str, Any]:
    """At every impasse whose ticket is one of the 136, the arm's first call is
    `PLAN_DEFAULT.md`'s ask of its text at the ticket, byte for byte, and carries
    the one digest that plan's sessions recorded for that ask."""
    text, corpus, tickets = TEXT_OF[arm], MI.corpus(), set(d_plan.TICKETS)
    firsts = [x for x in sent if x[1] == 0 and x[0] in at and x[0] in tickets]
    off = []
    for idx, _, messages in firsts:
        ask = dprompts.ask(text, idx, corpus[idx])
        got = dprompts.digest(messages[0]["content"], messages[1]["content"])
        if not (as_json(messages) == as_json(ask.messages()) and got == ask.digest
                and digests[text].get(idx) == [got]):
            off.append(idx)
    return {"text": text, "first_calls": len(firsts), "departing": off,
            "passes": bool(firsts) and not off}


def v1n_replay(name: str, paid: dict[str, Any],
               digests: dict[str, dict[int, list[str]]]) -> dict[str, Any]:
    """§7: on one of `PLAN_IMPASSE.md`'s v1n runs, this plan's v1n is that run;
    v1m without the sentence is v1n, and without the notice too it is v1c; v1m is
    v1n but for the sentence, at the run's impasses alone; and each arm's first
    call at an impasse is `PLAN_DEFAULT.md`'s ask of its text."""
    draws = plan.draws(plan.stream("v1n", int(name[-1])))
    n = capturing(protocol.PROPOSERS["v1n"], paid)
    m0 = capturing(protocol.PROPOSERS["v1m"], paid, sentence=False)
    m00 = capturing(protocol.PROPOSERS["v1m"], paid, sentence=False, notice=False)
    c = capturing(iprotocol.PROPOSERS["v1c"], paid)
    m = capturing(protocol.PROPOSERS["v1m"], paid)
    rec_n = replayed_with(n, draws, protocol.ESCALATIONS["v1n"])
    rec_m0 = replayed_with(m0, draws, protocol.ESCALATIONS["v1m"])
    rec_m00 = replayed_with(m00, draws, protocol.ESCALATIONS["v1m"])
    rec_c = replayed_with(c, draws, iprotocol.ESCALATIONS["v1c"])
    rec_m = replayed_with(m, draws, protocol.ESCALATIONS["v1m"])
    impasses = sorted(esc["idx"] for esc in paid["escalations"]
                      if esc["kind"] == plan.IMPASSE)
    at = set(impasses)
    sent_n, sent_m, sent_c = as_json(n.sent), as_json(m.sent), as_json(c.sent)
    calls = len(sent_n)
    apart = (len(sent_m) == calls == len(sent_c) and all(
        x[:2] == y[:2] == z[:2]
        and (protocol.apart_by_the_sentence(x[2], y[2]) if x[0] in at else y[2] == z[2])
        for x, y, z in zip(sent_n, sent_m, sent_c)))
    out = {"calls": calls,
           "replay_is_the_run": replay_is_the_run(rec_n, paid),
           "notice_at_as_recorded": n.notice_at == paid.get("notice_at") == impasses,
           "records_alike": rec_n == rec_m0 == rec_m00 == rec_c == rec_m,
           "without_the_sentence_is_v1n": (as_json(m0.sent) == sent_n
                                           and m0.notice_at == n.notice_at),
           "without_the_notice_too_is_v1c": as_json(m00.sent) == sent_c and not m00.notice_at,
           "apart_at_the_impasses_alone": apart,
           "sentence_at_the_impasses": m.notice_at == impasses,
           "impasses": len(impasses),
           "first_calls": sum(1 for x in sent_n if x[1] == 0),
           "placement_calls": sum(1 for x in sent_n if x[1] == 1),
           "calls_with_the_sentence": sum(1 for x in sent_m if x[0] in at),
           "v1m_asked_already": asked_already("v1m", sent_m, at, digests),
           "v1n_asked_already": asked_already("v1n", sent_n, at, digests)}
    out["passes"] = (calls > 0 and out["replay_is_the_run"] and out["notice_at_as_recorded"]
                     and out["records_alike"] and out["without_the_sentence_is_v1n"]
                     and out["without_the_notice_too_is_v1c"]
                     and out["apart_at_the_impasses_alone"] and out["sentence_at_the_impasses"]
                     and out["impasses"] > 0 and out["placement_calls"] > 0
                     and out["v1m_asked_already"]["passes"]
                     and out["v1n_asked_already"]["passes"])
    return out


def gate_g1(suite: bool = True) -> dict[str, Any]:
    impasse, default = impasse_verdicts(), default_verdicts()
    im_own, df_own = impasses_own_checks(), defaults_own_checks()
    digests = recorded_digests()
    replays = {name: v1n_replay(name, rec, digests) for name, rec in closed_runs_v1n().items()}
    tests = run_suite() if suite else {"ran": False, "passes": None}
    return {"what": "PLAN_IMPASSE.md's and PLAN_DEFAULT.md's verdicts come back from their "
                    "records and their blocking checks pass; this plan's v1n is that plan's "
                    "v1n on its three v1n runs' answers; v1m without the sentence is v1n, and "
                    "without the notice too v1c; v1m is v1n but for the sentence, at the "
                    "impasses alone and at every one of them; each arm's first call at an "
                    "impasse is PLAN_DEFAULT.md's ask of its text; the suite green",
            "impasse_verdicts": impasse, "default_verdicts": default,
            "impasse_checks": im_own, "default_checks": df_own, "replays": replays,
            "suite": tests,
            "passes": (impasse["passes"] and default["passes"] and im_own["passes"]
                       and df_own["passes"] and len(replays) == im_plan.REPS
                       and all(r["passes"] for r in replays.values())
                       and tests["passes"] is not False)}


# ---------------------------------------------------------------------------
# MS-g2
# ---------------------------------------------------------------------------

def quoted_in_the_plan(text: str, path: Path | None = None) -> bool:
    """Whether the plan quotes `text` in a fenced `text` block, byte for byte."""
    body = (path or plan.PLAN).read_text()
    blocks = re.findall(r"^```text\n(.*?)^```$", body, flags=re.S | re.M)
    return text in blocks


def default_sessions() -> dict[str, dict[str, Any]]:
    """`PLAN_DEFAULT.md`'s three session records, read-only."""
    return {s: json.loads(d_plan.ask_path(s).read_text()) for s in DEFAULT_SESSIONS}


def texts() -> dict[str, Any]:
    """§5: v1n's texts are the ones `PLAN_IMPASSE.md`'s v1n runs sent; v1m's are
    v1c's four and `PLAN_DEFAULT.md`'s arm `n`'s paragraph, as that plan's
    sessions sent it."""
    runs = {**closed_runs_v1n(), "im_smoke": json.loads(im_plan.smoke_path().read_text())}
    n, m = protocol.digests("v1n"), protocol.digests("v1m")
    key = protocol.NOTICE_KEY
    sent = {name: (rec.get("protocol") == "v1n" and rec.get("texts_sha16") == n
                   and rec.get("fingerprint") == protocol.fingerprint("v1n"))
            for name, rec in runs.items()}
    sb = protocol.SENTENCE_BASE
    para = f"paragraph_{dprompts.NOTICE}"
    sessions = default_sessions()
    v1m = protocol.texts("v1m")
    out = {"v1n_is_impasses": (protocol.texts("v1n") == iprotocol.texts("v1n")
                               and n == iprotocol.digests("v1n")
                               and protocol.fingerprint("v1n") == iprotocol.fingerprint("v1n")),
           "sent_by_the_v1n_runs": sent,
           "system_prompt_digest": n["system_prompt"] == plan.SYSTEM_PROMPT_SHA16,
           "notice_base_digest": n[key] == plan.NOTICE_BASE_SHA16,
           "blind_base_digest": n["blind_base"] == plan.BLIND_BASE_SHA16,
           "v1m_keys": sorted(m) == sorted(n),
           "v1m_shares_v1cs_four": {k: v1m[k] == v for k, v in p.texts().items()},
           "sentence_base_digest": m[key] == plan.SENTENCE_BASE_SHA16,
           "sentence_digest": protocol.sha256(protocol.SENTENCE)[:16] == plan.SENTENCE_SHA16,
           "sent_by_plan_defaults_sessions": {
               s: ((rec.get("texts_sha16") or {}).get(para) == plan.SENTENCE_BASE_SHA16
                   and (rec.get("paragraphs") or {}).get(dprompts.NOTICE) == sb)
               for s, rec in sessions.items()},
           "opens_with_arm_is_paragraph": (sb == protocol.NOTICE_BASE + protocol.SENTENCE
                                           and sb.startswith(protocol.NOTICE_BASE)
                                           and sb.count(protocol.NOTICE_BASE) == 1),
           "names_nothing": protocol.names_nothing(sb),
           "ascii": sb.isascii() and sb.endswith("\n"),
           "quoted_in_the_plan": quoted_in_the_plan(sb),
           "fingerprints_differ": protocol.fingerprint("v1n") != protocol.fingerprint("v1m")}
    out["passes"] = (all(all(v.values()) if isinstance(v, dict) else v for v in out.values())
                     and len(sessions) == 3 and len(runs) == im_plan.REPS + 1)
    return out


def requests() -> dict[str, Any]:
    """§2.6, §2.7: both arms send one request, `PLAN_PLACEMENT.md`'s, with its
    pin, on a first attempt and on a retry; and `PLAN_DEFAULT.md`'s sessions
    were asked under it."""
    holder = type("Holder", (), {"model": plan.MODEL})()
    msgs = [{"role": "system", "content": "s"}, {"role": "user", "content": "u"}]
    out: dict[str, Any] = {}
    for attempt in (0, 1):
        ours = {arm: pl_protocol.request_with(plan.PROVIDER, plan.MODEL, arm, msgs, attempt)
                for arm in plan.ARMS}
        theirs = p.Asker.request(holder, "v1b", msgs, attempt)
        out[f"same_for_both_arms_{attempt}"] = ours["v1n"] == ours["v1m"]
        out[f"placements_but_for_the_pin_{attempt}"] = (
            {**ours["v1m"], "extra_body": {**ours["v1m"]["extra_body"], "provider": None}}
            == {**theirs, "extra_body": {**theirs["extra_body"], "provider": None}}
            and ours["v1m"]["extra_body"]["provider"] == plan.PROVIDER)
    out["pin"] = (plan.PROVIDER == pl_plan.PROVIDER == im_plan.PROVIDER
                  == {"order": ["deepinfra/fp8"], "allow_fallbacks": False}
                  and plan.PROVIDER_NAME == pl_plan.PROVIDER_NAME == "DeepInfra")
    out["asker"] = pl_protocol.Asker.__mro__[1] is p.Asker
    out["plan_defaults_sessions_asked_under_it"] = all(
        rec.get("model") == plan.MODEL and rec.get("temperature") == plan.TEMPERATURE
        and rec.get("settings") == plan.settings() and rec.get("provider") == plan.PROVIDER
        for rec in default_sessions().values())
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
    return {"modules": [f"missing/{n}" for n in PROPOSER_PATH], "forbidden_names": leaked,
            "passes": not leaked}


def the_groups() -> dict[str, Any]:
    """§0's figure 8: `DEFAULTS` is `cause/narrow.py`'s group *many* over the 29
    rules, `CROSSING` the rules of it whose regions cross a rule of another
    queue, and `CATCH_ALL` the one that crosses none."""
    text = references.the_defaults_from_the_text()
    out = {"defaults": list(plan.DEFAULTS) == text["defaults"],
           "crossing": list(plan.CROSSING) == text["crossing"],
           "catch_all": [plan.CATCH_ALL] == text["catch_all"],
           "impasses_defaults": plan.DEFAULTS == im_plan.DEFAULTS}
    return {**out, "passes": all(out.values())}


def drafting() -> dict[str, Any]:
    """§0's figures 1 to 9, from the closed records, the text and the seed."""
    got = references.drafting_reading()
    declared = references.drafting_as_declared(got)
    return {"as_declared": declared, "passes": all(declared.values())}


def gate_g2() -> dict[str, Any]:
    tx, rq, nl = texts(), requests(), no_label_on_the_proposers_path()
    gr, dr = the_groups(), drafting()
    return {"what": "v1n's texts are the ones PLAN_IMPASSE.md's v1n runs sent, and v1m's are "
                    "v1c's and PLAN_DEFAULT.md's arm n's paragraph, quoted in the plan; both "
                    "arms send PLAN_PLACEMENT.md's request with its pin, the one "
                    "PLAN_DEFAULT.md's sessions were asked under; the proposer's path names "
                    "no label; the defaults are the text's; §0's figures come back",
            "texts": tx, "requests": rq, "no_label_on_the_proposers_path": nl,
            "groups": gr, "drafting": dr,
            "passes": all(x["passes"] for x in (tx, rq, nl, gr, dr))}


# ---------------------------------------------------------------------------
# MS-g3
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
           "smoke": ([plan.SMOKE_N, plan.SMOKE_ARM] == [30, "v1m"]
                     and plan.stream(plan.SMOKE_ARM, None) == "smoke"
                     and plan.draws("smoke") == ch_plan.draws("smoke")),
           "coverage": plan.COVERAGE == Fraction(1, 2) == im_plan.COVERAGE,
           "cap": plan.MAX_ESCALATIONS == im_plan.MAX_ESCALATIONS == 400,
           "failures_in_a_row": plan.MAX_CONSECUTIVE_FAILURES == 5,
           "draws_are_the_channels": all(
               plan.draws(plan.stream(a, r)) == ch_plan.draws(f"r{r}")
               and plan.channel_of(a, r) == im_plan.channel_of("v1n", r)
               for a, r in order),
           "the_partial_files_are_ignored": f"{plan.OUT.name}/*.partial.jsonl" in ignored}
    out["passes"] = all(v for k, v in out.items() if k != "schedule")
    return {"what": "the six runs alternate from the arm the seed draws; the smoke run is 30 "
                    "cases under v1m with PLAN_CHANNEL.md's smoke draws; the coverage is 1/2; "
                    "the cap is 400 escalations; run k of both arms reads PLAN_CHANNEL.md's "
                    "draws of run k, as PLAN_IMPASSE.md's run k did; the partial files are "
                    "ignored by git", **out}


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
    print(f"\nMS-g1 {mark(g1)}  PLAN_IMPASSE.md's verdicts departing "
          f"{g1['impasse_verdicts']['departing'] or 'none'}, PLAN_DEFAULT.md's "
          f"{g1['default_verdicts']['departing'] or 'none'}; IM-g1 to IM-g3 "
          f"{g1['impasse_checks']['passes']}, DF-g1 to DF-g3 {g1['default_checks']['passes']}; "
          f"v1n is theirs on {sum(r['replay_is_the_run'] for r in reps.values())} of "
          f"{len(reps)} runs; v1m without the sentence is v1n "
          f"{all(r['without_the_sentence_is_v1n'] for r in reps.values())}, and apart by "
          f"the sentence at the impasses alone "
          f"{all(r['apart_at_the_impasses_alone'] for r in reps.values())}, over "
          f"{sum(r['calls'] for r in reps.values())} calls; first calls asked already "
          f"{all(r['v1m_asked_already']['passes'] and r['v1n_asked_already']['passes'] for r in reps.values())}")
    print(f"      suite {'not run' if not s.get('ran') else s.get('result')}")
    print(f"MS-g2 {mark(g2)}  texts {g2['texts']['passes']}; requests "
          f"{g2['requests']['passes']}; no label on the proposer's path "
          f"{g2['no_label_on_the_proposers_path']['passes']}; groups "
          f"{g2['groups']['passes']}; figures {g2['drafting']['passes']}")
    print(f"MS-g3 {mark(g3)}  the schedule {g3['schedule']}")
    print(f"MS-g4 {'SIGNED' if g4['passes'] else 'UNSIGNED'}  {g4['found']} signature "
          f"line(s), {g4['unsigned']} blank")
    print(f"\nblocking checks: {'PASS' if checks.blocking_pass else 'FAIL'}")
