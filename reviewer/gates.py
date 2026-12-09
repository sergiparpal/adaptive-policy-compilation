"""
`RV-g1` to `RV-g4` of `PLAN_REVIEWER.md` §6: the blocking checks, all free.

They run before any record of the plan is written, and **any failure stops the
plan before a figure exists**. They were written and run before the signature,
so that a failure would become a fix to the draft rather than a signed
amendment.

  RV-g1  The texts. At each of `PLAN_QUEUE_ALONE.md`'s 81 plain asks at level 1,
         the digest its Stage A record froze and its two passes asked, and its
         system prompt; at every ticket, the system prompt `ce1c518c9a34eb7a`.
         The user message is `TICKET:` and the ticket's eight attributes, as
         `json.dumps` writes them, naming no queue and no rule. No builder takes
         a row, and the digests have teeth. The suite is green.
  RV-g2  The request, the asker and the instrument. The request is the loop's,
         `placement.protocol.request_with` with DeepInfra's pin, on the first
         attempt and on a retry, and `PLAN_CORRECTIONS.md`'s three L runs carry
         the same model, temperature, settings, pin and level. No module on the
         asker's path names a label, in a name or a string literal, as `N-g2`
         reads them. With the hidden policy as reviewer, built as this plan
         builds the model's, from an answer at every ticket, `nested/`'s chosen
         and drawn arms on the arrivals' pool give back `PLAN_NESTED.md`'s
         record, questions and configurations, at every budget, in both kinds
         and every run. The five compiled bases, installed, decide the space as
         `PLAN_CORRECTIONS.md`'s record scored them, fraction for fraction. The
         shuffled reviewer is §0's on stand-ins, and its streams do not move
         under three `PYTHONHASHSEED` values.
  RV-g3  The design. The tickets are the 1,743 distinct arrivals, each asked at
         its first arrival's case, one point each. Each pass asks every ticket
         once, in its order rebuilt from its seed; the smoke run's eight
         tickets lie in no pool, and drawn again from the arrivals in none they
         come back. A re-ask sends its ticket's messages again. §0's figures 1,
         2 and 4 come back. The partial files are ignored by git, and the
         asker's flag is §0's.
  RV-g4  The signature (`reviewer/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**This module is offline, and prints pass or fail.** It reads the truth in two
places, each to give back a record that published it: `nested/gates.py`'s
`truth_of`, which answers the lever as `PLAN_NESTED.md`'s oracle answered it, and
`corrections/score.py`'s `answer_space`, which scores the five compiled bases as
`PLAN_CORRECTIONS.md` scored them. No answer of the model exists while it runs,
and no configuration a row reads is built. The suite and the three runs' checks
run side by side, the runs in processes of their own.
"""

from __future__ import annotations

import hashlib
import inspect
import json
import os
import random
import re
import statistics
import subprocess
import sys
import time
from dataclasses import dataclass
from multiprocessing import get_context
from pathlib import Path
from typing import Any

from harness.domain import ACTIONS

from corrections import plan as CP
from corrections import score as CS
from erring import gates as EG
from manual import instrument as MI
from nested import gates as NG
from nested import plan as NP
from nested import select as NS
from placement import protocol as pl_protocol
from queue_alone import plan as QA
from questions import candidates as QC
from reuse.gates import run_suite

from . import plan, population, prompts, reviewers

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

# What a builder may be handed. A row of a record carries the label (§0, *Which
# side had the labels*).
BUILDER_PARAMETERS = {"system_prompt": (), "user_message": ("case",),
                      "ask_id": ("ticket", "reask"), "ask": ("ticket", "case", "reask"),
                      "again": ("a", "reask")}
# The modules on the asker's path, read for `N-g2`'s names.
ASKER_PATH = ("plan.py", "prompts.py", "population.py", "ask.py")
RULE_ID = re.compile(r"\b(?:H\d\d|R\d{4})\b")
ATTRIBUTES = 8
QA_SESSIONS = ("pass1", "pass2")
HASH_SEEDS = ("0", "1", "2")
STAND_IN = f"PLAN_REVIEWER/stand-in/{plan.SHUFFLE_SEED}"   # the stand-ins' string seeds
STAND_IN_ASKABLE = 537                     # as many stand-in askable points as L r1 has
STAND_IN_COUNTS = (0, 1, 60, STAND_IN_ASKABLE)


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    design: population.Design
    counts: dict

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        """What a record carries about the checks it was written behind."""
        return {"RV-g1": self.g1, "RV-g2": self.g2, "RV-g3": self.g3, "RV-g4": self.g4}


def queue_alone_records() -> tuple[dict[str, Any], dict[str, dict]]:
    """`PLAN_QUEUE_ALONE.md`'s Stage A record and its two passes."""
    sample = json.loads(QA.sample_path().read_text())
    return sample, {s: json.loads(QA.ask_path(s).read_text()) for s in QA_SESSIONS}


def corrections_records() -> tuple[dict[str, Any], dict[str, Any], list[dict[str, Any]]]:
    """`PLAN_CORRECTIONS.md`'s at-once asks with no label, its Stage C record and
    its three L runs, whose request this plan sends."""
    prior = json.loads(CP.ask_path(plan.COMPILED_SESSION).read_text())
    score = json.loads(CP.score_path().read_text())
    runs = [json.loads(CP.run_path("l", k).read_text()) for k in (1, 2, 3)]
    return prior, score, runs


# ---------------------------------------------------------------------------
# RV-g1: the texts
# ---------------------------------------------------------------------------

def the_question(design: population.Design, qa: dict[str, Any],
                 qa_sessions: dict[str, dict]) -> dict[str, Any]:
    """At each of `PLAN_QUEUE_ALONE.md`'s plain asks at level 1, the digest it froze
    and asked, under its system prompt; at every ticket, §0's system prompt."""
    theirs = {k: v for k, v in qa["design"]["asks"].items()
              if v["arm"] == plan.ARM and v["level"] == plan.LEVEL}
    off = sorted(k for k, v in theirs.items()
                 if k not in design.asks or design.asks[k].digest != v["digest"]
                 or design.asks[k].ticket != v["ticket"])
    asked = [r for rec in qa_sessions.values() for r in rec["rows"] if r["id"] in theirs]
    asked_off = sorted({r["id"] for r in asked if r["digest"] != theirs[r["id"]]["digest"]})
    system = prompts.SYSTEM_PROMPT
    out = {"queue_alone_asks": len(theirs), "departing": off[:10],
           "rows_asked": len(asked), "rows_departing": asked_off[:10],
           "its_system_prompt": qa["system_prompts"][f"{plan.ARM} L{plan.LEVEL}"]
           == {"sha256": hashlib.sha256(system.encode()).hexdigest(), "text": system},
           "every_ask_sends_it": all(a.system == system for a in design.asks.values()),
           "its_digest": prompts.sha16(system) == plan.SYSTEM_SHA16,
           "its_length": len(system) == plan.SYSTEM_CHARS}
    out["passes"] = (not off and not asked_off
                     and len(theirs) == plan.FIGURES["question"]["queue_alone_asks"]
                     and len(asked) == len(theirs) * len(QA_SESSIONS)
                     and out["its_system_prompt"] and out["every_ask_sends_it"]
                     and out["its_digest"] and out["its_length"])
    return out


def the_ticket_alone(design: population.Design) -> dict[str, Any]:
    """Every user message is `TICKET:` and the ticket's eight attributes, written
    again here from the case, and names no queue and no rule."""
    off, named = [], []
    for a in design.asks.values():
        want = "TICKET:\n" + json.dumps(a.case.as_dict(), indent=2, default=str)
        body = json.loads(a.user.removeprefix(prompts.HEADER))
        if a.user != want or len(body) != ATTRIBUTES or body != a.case.as_dict():
            off.append(a.id)
        if any(q in a.user for q in ACTIONS) or RULE_ID.search(a.user):
            named.append(a.id)
    return {"asks": len(design.asks), "departing": off[:10], "naming": named[:10],
            "the_header": prompts.HEADER == "TICKET:\n",
            "passes": not off and not named and prompts.HEADER == "TICKET:\n"}


def builders() -> dict[str, Any]:
    got = {name: tuple(inspect.signature(getattr(prompts, name)).parameters)
           for name in BUILDER_PARAMETERS}
    return {"parameters": got, "passes": got == BUILDER_PARAMETERS}


def digests(design: population.Design) -> dict[str, Any]:
    seen: dict[str, set[tuple[str, str]]] = {}
    for a in design.asks.values():
        seen.setdefault(a.digest, set()).add((a.system, a.user))
    collisions = [d for d, t in seen.items() if len(t) > 1]
    a = design.asks[prompts.ask_id(design.tickets[0])]
    moved = (prompts.digest(a.system, a.user + " ") != a.digest
             and prompts.digest(a.system + " ", a.user) != a.digest)
    return {"digests": len(seen), "collisions": collisions[:10],
            "one_changed_character_moves_the_digest": moved,
            "passes": not collisions and moved and len(seen) == len(design.asks)}


def gate_g1(design: population.Design, qa: dict[str, Any], qa_sessions: dict[str, dict],
            tests: dict[str, Any]) -> dict[str, Any]:
    q, t, b, d = (the_question(design, qa, qa_sessions), the_ticket_alone(design), builders(),
                  digests(design))
    return {"what": "the question is PLAN_QUEUE_ALONE.md's plain arm at level 1, byte for "
                    "byte; the user message is the ticket alone; no builder takes a row; the "
                    "digests have teeth; the suite green",
            "the_question": q, "the_ticket_alone": t, "builders": b, "digests": d,
            "suite": tests,
            "passes": all(x["passes"] for x in (q, t, b, d)) and tests["passes"] is not False}


# ---------------------------------------------------------------------------
# RV-g2: the request, the asker and the instrument
# ---------------------------------------------------------------------------

def the_request(design: population.Design, l_runs: list[dict[str, Any]]) -> dict[str, Any]:
    """What the asker sends, built without a client, and what `PLAN_CORRECTIONS.md`'s
    L runs say they sent."""
    msgs = design.asks[prompts.ask_id(design.tickets[0])].messages()
    first = {"model": plan.MODEL, "messages": msgs, "max_tokens": plan.MAX_TOKENS,
             "temperature": plan.TEMPERATURE,
             "extra_body": {"reasoning": plan.REASONING, "provider": plan.PROVIDER},
             "response_format": {"type": "json_object"}}
    later = {k: v for k, v in first.items() if k != "response_format"}
    got = [pl_protocol.request_with(plan.PROVIDER, plan.MODEL, plan.ARM, msgs, k)
           for k in (0, 1)]
    same = [rec.get("model") == plan.MODEL and rec.get("temperature") == plan.TEMPERATURE
            and rec.get("settings") == plan.settings() and rec.get("provider") == plan.PROVIDER
            and rec.get("level") == plan.LEVEL for rec in l_runs]
    out = {"first_attempt": got[0] == first, "a_retry": got[1] == later,
           "settings": plan.settings() == {"reasoning": plan.REASONING,
                                           "max_tokens": plan.MAX_TOKENS},
           "reasoning_high": plan.REASONING == {"effort": "high"},
           "the_pin": plan.PROVIDER == {"order": ["deepinfra/fp8"], "allow_fallbacks": False},
           "the_name": plan.PROVIDER_NAME == "DeepInfra",
           "l_runs": len(l_runs), "l_runs_sent_it": all(same)}
    out["passes"] = (out["first_attempt"] and out["a_retry"] and out["settings"]
                     and out["reasoning_high"] and out["the_pin"] and out["the_name"]
                     and len(l_runs) == 3 and all(same))
    return out


def no_label_on_the_asker_path() -> dict[str, Any]:
    leaked = {}
    for name in ASKER_PATH:
        found = NG.names_leaked(HERE / name)
        if found:
            leaked[name] = found
    return {"modules": [f"reviewer/{n}" for n in ASKER_PATH], "forbidden_names": leaked,
            "passes": not leaked}


def ticket_points(space: Any) -> dict[int, int]:
    """Each ticket's point, from `questions/candidates.py`'s arrivals."""
    return {t: x for x, t in QC.arrivals(space)}


def the_lever(run: NG.Run, tr: NG.Truth, rec: dict[str, Any], point: dict[int, int]
              ) -> dict[str, Any]:
    """With the hidden policy as reviewer, built from an answer at every ticket as
    the model's is, the chosen and drawn arms on the arrivals' pool give back
    `PLAN_NESTED.md`'s record."""
    problems: list[str] = []
    pool = run.m.pools[plan.POOL]
    answers = {t: ACTIONS[tr.codes[x]] for t, x in point.items()}
    held, abstaining = reviewers.beliefs(run.b, pool, run.m.cell_of, answers, point)
    if abstaining:
        problems.append(f"{len(abstaining)} pool tickets abstain under an answer at every one")
    rv = reviewers.reviewer(held)
    arms = 0
    for kind in plan.KINDS:
        key = f"{plan.POOL}|{kind}"
        want = rec["arms"][key]
        try:
            arm = NS.chosen(run.b, pool, kind, rv)
            arms += 1
            problems += [f"{key} chosen: {p}" for p in EG.same_arm(run, tr, arm, want["chosen"], True)]
            for d in range(plan.DRAWS):
                arm = NS.drawn(run.b, pool, kind, rv, d)
                arms += 1
                problems += [f"{key} draw {d}: {p}"
                             for p in EG.same_arm(run, tr, arm, want["drawn"][d], False)]
        except KeyError as exc:
            problems.append(f"{key}: the selector asked a point no ticket is: {exc}")
    return {"arms": arms, "points_held": len(held), "problems": problems,
            "passes": not problems and arms == len(plan.KINDS) * (1 + plan.DRAWS)}


def the_compiled(prior: dict[str, Any], score: dict[str, Any], design: population.Design
                 ) -> dict[str, Any]:
    """The five compiled bases, installed as `PLAN_CORRECTIONS.md` installed them,
    decide the space as its record scored them; and §0's figure 4."""
    space = MI.space()
    rows = reviewers.compiled_answers(prior)
    theirs = [x["space"]["fraction"] for x in score["CR-g"]["prior"]["0"]["asks"]]
    cases = population.corpus()
    got, rules, rejected, undecided = [], [], 0, 0
    for row in rows:
        inst = reviewers.compiled_base(row["payload"], space)
        got.append(NG.frac(CS.answer_space(row["payload"])["space"]))
        rules.append(len(inst.rules))
        rejected += len(inst.rejected)
        queues = reviewers.compiled_queues(inst, design.tickets, cases)
        undecided += sum(1 for q in queues.values() if q is None)
    figure = {"answers": len(rows), "rules": rules, "rejected": rejected,
              "decide_every_ticket": undecided == 0}
    out = {"answers": len(rows), "spaces_given_back": got == theirs,
           "figure_4": figure, "figure_4_back": figure == plan.FIGURES["compiled"]}
    out["passes"] = (len(rows) == plan.COMPILED and out["spaces_given_back"]
                     and out["figure_4_back"])
    return out


# ---------------------------------------------------------------------------
# The shuffled reviewer, on stand-ins
# ---------------------------------------------------------------------------

def stand_in_codes(n: int = plan.N_SPACE) -> bytes:
    """A seeded string of queues, one a point, which reads no truth."""
    return bytes(random.Random(f"{STAND_IN}/codes").choices(range(len(ACTIONS)), k=n))


def stand_in_askable(n: int = plan.N_SPACE) -> list[int]:
    return sorted(random.Random(f"{STAND_IN}/askable").sample(range(n), STAND_IN_ASKABLE))


def expected(codes: bytes, askable: list[int], wrong: int, rng: random.Random) -> dict[int, int]:
    """§0's shuffled reviewer written again: the places drawn among the askable
    tickets sorted, then at each, in the order drawn, one of the seven other
    queues, counted in `ACTIONS`' order."""
    places = rng.sample(sorted(askable), wrong)
    out = {}
    for x in places:
        others = [q for q in range(len(ACTIONS)) if q != codes[x]]
        out[x] = others[rng.randrange(len(others))]
    return out


def shuffled_digest() -> str:
    """The stand-ins' 25 shuffled reviewers of every run and pass, digested."""
    codes, askable = stand_in_codes(), stand_in_askable()
    h = hashlib.sha256()
    for tag in plan.L_RUNS:
        for session in plan.PASSES:
            for held in reviewers.shuffled_reviewers(tag, session, codes, askable, 60):
                h.update(held)
    return h.hexdigest()


def hash_seed_digests() -> dict[str, str]:
    out = {}
    for seed in HASH_SEEDS:
        env = dict(os.environ, PYTHONHASHSEED=seed)
        p = subprocess.run([sys.executable, "-c",
                            "from reviewer import gates; print(gates.shuffled_digest())"],
                           capture_output=True, text=True, env=env, cwd=REPO)
        out[seed] = p.stdout.strip() if p.returncode == 0 else f"failed: {p.stderr[-200:]}"
    return out


def the_shuffled() -> dict[str, Any]:
    """On stand-ins: the count kept, the places seeded among the askable
    tickets, every wrong queue seeded among the seven others, the codes
    everywhere else; the streams distinct by run, pass and reviewer, and the
    same drawn twice and under three `PYTHONHASHSEED` values."""
    codes, askable = stand_in_codes(), stand_in_askable()
    problems = []
    for w in STAND_IN_COUNTS:
        for tag, session, s in (("l_r1", "pass1", 0), ("l_r3", "pass2", plan.SHUFFLED - 1)):
            held = reviewers.shuffled(codes, askable, w, plan.shuffle_rng(tag, session, s))
            want = expected(codes, askable, w, plan.shuffle_rng(tag, session, s))
            where = f"{w} errors, {tag} {session} reviewer {s}"
            differ = [x for x in range(len(codes)) if held[x] != codes[x]]
            if len(differ) != w:
                problems.append(f"{where}: errs at {len(differ)} points")
            if set(differ) != set(want) or any(held[x] != q for x, q in want.items()):
                problems.append(f"{where}: errs elsewhere, or names another queue, than §0")
            if not set(differ) <= set(askable):
                problems.append(f"{where}: errs outside the askable tickets")
            if held != reviewers.shuffled(codes, askable, w, plan.shuffle_rng(tag, session, s)):
                problems.append(f"{where}: drawn twice, it differs")
    some = reviewers.shuffled_reviewers("l_r2", "pass1", codes, askable, 60)
    if len(set(some)) != plan.SHUFFLED:
        problems.append("two shuffled reviewers of one run and pass are the same")
    streams = {plan.shuffle_rng(t, p, 0).random() for t in plan.L_RUNS for p in plan.PASSES}
    if len(streams) != len(plan.L_RUNS) * len(plan.PASSES):
        problems.append("two runs or passes share a stream")
    try:
        reviewers.shuffled(codes, askable, len(askable) + 1, plan.shuffle_rng("l_r1", "pass1", 0))
        problems.append("more errors than askable tickets did not stop it")
    except ValueError:
        pass
    here = shuffled_digest()
    seeds = hash_seed_digests()
    problems += [f"PYTHONHASHSEED={s}: the streams differ" for s, d in seeds.items() if d != here]
    return {"counts": list(STAND_IN_COUNTS), "digest": here, "hash_seeds": seeds,
            "problems": problems, "passes": not problems}


def gate_g2(design: population.Design, l_runs: list[dict[str, Any]],
            per_run: list[dict[str, Any]], compiled: dict[str, Any],
            shuffled: dict[str, Any]) -> dict[str, Any]:
    rq, nl = the_request(design, l_runs), no_label_on_the_asker_path()
    lever = {r["tag"]: r["lever"] for r in per_run}
    return {"what": "the request is the loop's with DeepInfra's pin, and PLAN_CORRECTIONS.md's L "
                    "runs sent it; the asker's path names no label; with the hidden policy as "
                    "reviewer the lever gives back PLAN_NESTED.md's record; the compiled bases "
                    "give back PLAN_CORRECTIONS.md's; the shuffled reviewer is §0's",
            "the_request": rq, "no_label_on_the_asker_path": nl, "the_lever": lever,
            "the_compiled": compiled, "the_shuffled": shuffled,
            "passes": (rq["passes"] and nl["passes"] and all(x["passes"] for x in lever.values())
                       and len(lever) == len(plan.L_RUNS) and compiled["passes"]
                       and shuffled["passes"])}


# ---------------------------------------------------------------------------
# RV-g3: the design
# ---------------------------------------------------------------------------

def the_tickets(design: population.Design, point: dict[int, int]) -> dict[str, Any]:
    cases = MI.corpus()
    out = {"tickets": len(design.tickets),
           "the_arrivals_by_first_arrival": list(design.tickets) == list(point),
           "one_point_each": len(set(point.values())) == len(point),
           "each_at_its_first_arrival": all(design.asks[prompts.ask_id(t)].case == cases[t]
                                            for t in design.tickets)}
    out["passes"] = all(v for k, v in out.items() if k != "tickets") \
        and len(design.tickets) == plan.N_TICKETS
    return out


def the_sessions(design: population.Design, no_pool: list[int]) -> dict[str, Any]:
    every = sorted(population.first_ids(design.tickets))
    smoke = design.sessions["smoke"]
    drawn = plan.order_rng("smoke").sample(sorted(no_pool), plan.SMOKE_TICKETS)
    out = {"rebuilt_from_the_seed": population.sessions_for(design.tickets) == design.sessions,
           "each_pass_asks_every_ticket_once": {s: sorted(design.sessions[s]) == every
                                                for s in plan.PASSES},
           "the_passes_differ": design.sessions["pass1"] != design.sessions["pass2"],
           "smoke": smoke,
           "the_smoke_run_is_the_frozen_draw": smoke == [prompts.ask_id(t) for t in plan.SMOKE],
           "drawn_again_it_comes_back": tuple(drawn) == plan.SMOKE,
           "in_no_pool": set(plan.SMOKE) <= set(no_pool)}
    out["passes"] = (out["rebuilt_from_the_seed"]
                     and all(out["each_pass_asks_every_ticket_once"].values())
                     and out["the_passes_differ"] and out["the_smoke_run_is_the_frozen_draw"]
                     and out["drawn_again_it_comes_back"] and out["in_no_pool"]
                     and len(set(smoke)) == plan.SMOKE_TICKETS)
    return out


def the_reasks(design: population.Design) -> dict[str, Any]:
    """§1: a re-ask sends its ticket's messages again, under its own id, at most
    `plan.MAX_REASKS` times; a round asks again exactly the asks of the round
    before whose answer was not valid."""
    from . import ask as asker       # imported here: the asker imports this module

    a = design.asks[prompts.ask_id(design.tickets[0])]
    again = [prompts.again(a, k) for k in range(1, plan.MAX_REASKS + 1)]
    firsts = [design.asks[prompts.ask_id(t)] for t in design.tickets[:4]]
    rows = [{"id": x.id, "valid": i % 2 == 0} for i, x in enumerate(firsts)]
    round1 = asker.reasks(firsts, rows, 1)
    try:
        prompts.ask_id(a.ticket, plan.MAX_REASKS + 1)
        bounded = False
    except ValueError:
        bounded = True
    out = {"same_messages": all(x.messages() == a.messages() and x.digest == a.digest
                                for x in again),
           "own_ids": len({a.id, *(x.id for x in again)}) == 1 + plan.MAX_REASKS,
           "same_prompt": all(x.prompt == a.prompt for x in again),
           "at_most_twice": bounded and plan.MAX_REASKS == 2,
           "a_round_asks_the_invalid": [x.ticket for x in round1]
           == [x.ticket for i, x in enumerate(firsts) if i % 2]}
    out["passes"] = all(out.values())
    return out


def the_figures(design: population.Design, per_run: list[dict[str, Any]],
                compiled: dict[str, Any], qa_asks: int) -> dict[str, Any]:
    """§0's figures 1, 2 and 4, counted again without the truth."""
    pools = {r["tag"]: set(r["pool"]) for r in per_run}
    askable = {r["tag"]: set(r["askable"]) for r in per_run}
    union = set().union(*pools.values())
    points = {x for r in per_run for x in r["arrivals"]}
    nested = EG.nested_record()["runs"]
    at_fifty, to_stop = set(), set()
    stopped: dict[str, list[int]] = {k: [] for k in plan.KINDS}
    for tag in plan.L_RUNS:
        for kind in plan.KINDS:
            ch = nested[tag]["arms"][f"{plan.POOL}|{kind}"]["chosen"]
            q = [x[0] for x in ch["questions"]]
            at_fifty |= set(q[:plan.ROW_BUDGET])
            to_stop |= set(q)
            stopped[kind].append(ch["stopped"])
    lengths = sorted(len(a.user) for a in design.asks.values())
    got = {
        "tickets": len(design.tickets),
        "pools": {r["tag"]: [len(r["pool"]), r["cells"], r["units"]] for r in per_run},
        "union": [len(union), len(set.intersection(*pools.values())), len(points - union)],
        "askable": {**{t: len(a) for t, a in askable.items()},
                    "union": len(set().union(*askable.values()))},
        "oracle": {"at_fifty": len(at_fifty), "to_the_stop": len(to_stop), "stopped": stopped},
        "question": {"system_chars": len(prompts.SYSTEM_PROMPT),
                     "system_sha16": prompts.sha16(prompts.SYSTEM_PROMPT),
                     "user_chars": [lengths[0], statistics.median(lengths), lengths[-1]],
                     "queue_alone_asks": qa_asks},
        "compiled": compiled["figure_4"],
    }
    want = json.loads(json.dumps(plan.FIGURES))
    have = json.loads(json.dumps(got))
    not_back = sorted(k for k in want if have.get(k) != want[k])
    return {"figures": have, "not_back": not_back,
            "every_askable_ticket_is_asked": set().union(*askable.values()) <= points,
            "passes": not not_back and set().union(*askable.values()) <= points}


def the_guard() -> dict[str, Any]:
    """The partial files are ignored by git. That the paid records are guarded
    is pinned by `tests/test_writer_lists.py`, which reads the guard's name in
    the modules; naming it here would count this module as a writer."""
    ignored = (REPO / ".gitignore").read_text()
    out = {"the_partial_files_are_ignored": "results_reviewer/*.partial.jsonl" in ignored}
    out["passes"] = all(out.values())
    return out


def the_askers_flag(design: population.Design) -> dict[str, Any]:
    """§0's validity, as the asker writes it into a row: a queue from the pinned
    provider is valid; an empty object, a ninth queue, a failed call, a payload
    that is not an object and another provider's answer are not
    (`PLAN_HALVES.md`'s lesson)."""
    from . import ask as asker       # imported here: the asker imports this module

    a = design.asks[prompts.ask_id(design.tickets[0])]
    pinned = [{"provider": plan.PROVIDER_NAME}]

    def flag(payload, failure=None, attempts=pinned) -> bool:
        got = type("Got", (), {"payload": payload,
                               "action": payload.get("action")
                               if isinstance(payload, dict) else None})()
        return asker.row_of("pass1", 0, a, None if failure else got, failure, attempts,
                            0.0)["valid"]

    out = {"each_queue_is_valid": all(flag({"action": q}) is True for q in ACTIONS),
           "an_empty_object_is_not": flag({}) is False,
           "a_ninth_queue_is_not": flag({"action": "T4_NOWHERE"}) is False,
           "a_failed_call_is_not": flag(None, failure="RuntimeError: 429") is False,
           "a_string_is_not": flag("{\"action\": \"T1_GENERAL\"}") is False,
           "another_provider_is_not": flag({"action": ACTIONS[0]},
                                           attempts=[{"provider": "Baidu"}]) is False,
           "no_provider_is_not": flag({"action": ACTIONS[0]}, attempts=[]) is False}
    out["passes"] = all(out.values())
    return out


def gate_g3(design: population.Design, point: dict[int, int], per_run: list[dict[str, Any]],
            compiled: dict[str, Any], qa_asks: int) -> dict[str, Any]:
    union = set().union(*(set(r["pool"]) for r in per_run))
    ticket_of_point = {x: t for t, x in point.items()}
    no_pool = sorted(ticket_of_point[x] for x in ticket_of_point if x not in union)
    tk, ss, ra = the_tickets(design, point), the_sessions(design, no_pool), the_reasks(design)
    fg, gd, fl = the_figures(design, per_run, compiled, qa_asks), the_guard(), \
        the_askers_flag(design)
    return {"what": "the tickets are the distinct arrivals; the passes and the smoke run are "
                    "§2.4's and §2.6's; a re-ask is §1's; §0's figures 1, 2 and 4 come back; "
                    "the partial files are ignored; the asker's flag is §0's",
            "the_tickets": tk, "the_sessions": ss, "the_reasks": ra, "the_figures": fg,
            "the_guard": gd, "the_askers_flag": fl,
            "passes": all(x["passes"] for x in (tk, ss, ra, fg, gd, fl))}


# ---------------------------------------------------------------------------
# One run, in a process of its own
# ---------------------------------------------------------------------------

def check_run(tag: str) -> dict[str, Any]:
    t0 = time.time()
    run = NG.load(tag)
    pool = run.m.pools[plan.POOL]
    point = ticket_points(run.space)
    tr = NG.truth_of(run)
    lever = the_lever(run, tr, EG.nested_record()["runs"][tag], point)
    return {"tag": tag, "pool": sorted(pool.tickets), "cells": len(pool.ticket_of),
            "askable": reviewers.askable(pool), "units": len(run.m.units),
            "arrivals": sorted(point.values()), "lever": lever,
            "seconds": round(time.time() - t0, 1)}


def run_checks(suite: bool = True, processes: int = len(plan.L_RUNS)) -> Checks:
    design = population.build()
    if processes > 1:
        with get_context("fork").Pool(min(processes, len(plan.L_RUNS))) as pool:
            pending = pool.map_async(check_run, plan.L_RUNS)
            tests = run_suite() if suite else {"ran": False, "passes": None}
            per_run = pending.get()
    else:
        tests = run_suite() if suite else {"ran": False, "passes": None}
        per_run = [check_run(t) for t in plan.L_RUNS]
    qa, qa_sessions = queue_alone_records()
    prior, score, l_runs = corrections_records()
    point = ticket_points(MI.space())
    compiled = the_compiled(prior, score, design)
    shuffled = the_shuffled()
    g1 = gate_g1(design, qa, qa_sessions, tests)
    g2 = gate_g2(design, l_runs, per_run, compiled, shuffled)
    g3 = gate_g3(design, point, per_run, compiled, g1["the_question"]["queue_alone_asks"])
    counts = {r["tag"]: {"seconds": r["seconds"], "arms": r["lever"]["arms"]} for r in per_run}
    return Checks(g1=g1, g2=g2, g3=g3, g4=plan.gate_signature(), design=design, counts=counts)


def report(checks: Checks) -> None:
    def mark(g: dict) -> str:
        return "PASS" if g["passes"] else "FAIL"

    g1, g2, g3, g4 = checks.g1, checks.g2, checks.g3, checks.g4
    s = g1["suite"]
    print(f"\nRV-g1 {mark(g1)}  the question {g1['the_question']['passes']}; the ticket alone "
          f"{g1['the_ticket_alone']['passes']}; builders {g1['builders']['passes']}; digests "
          f"{g1['digests']['passes']}")
    print(f"      suite {'not run' if not s.get('ran') else s.get('result')}")
    lever = g2["the_lever"]
    print(f"RV-g2 {mark(g2)}  the request {g2['the_request']['passes']}; no label on the "
          f"asker's path {g2['no_label_on_the_asker_path']['passes']}; the lever "
          + ", ".join(f"{t} {x['passes']} ({x['arms']} arms)" for t, x in lever.items())
          + f"; the compiled {g2['the_compiled']['passes']}; the shuffled "
          f"{g2['the_shuffled']['passes']}")
    for t, v in lever.items():
        for p in v["problems"][:6]:
            print(f"        - {t}: {p}")
    for p in g2["the_shuffled"]["problems"][:6]:
        print(f"        - the shuffled: {p}")
    print(f"RV-g3 {mark(g3)}  the tickets {g3['the_tickets']['passes']}; the sessions "
          f"{g3['the_sessions']['passes']}; the re-asks {g3['the_reasks']['passes']}; §0's "
          f"figures {g3['the_figures']['passes']} (not back: "
          f"{g3['the_figures']['not_back'] or 'none'}); the guard {g3['the_guard']['passes']}; "
          f"the asker's flag {g3['the_askers_flag']['passes']}")
    print(f"RV-g4 {'SIGNED' if g4['passes'] else 'UNSIGNED'}  {g4['found']} signature "
          f"line(s), {g4['unsigned']} blank")
    print(f"\nblocking checks: {'PASS' if checks.blocking_pass else 'FAIL'}")
