"""
`FA-g1` to `FA-g4` of `PLAN_FAMILY.md` §6: the blocking checks, all free.

They run before any record of the plan is written, and **any failure stops the
plan before a figure exists**. They were written and run before the signature,
so that a failure would become a fix to the draft rather than a signed
amendment. They print whether each check passes, and no figure of any plan.

  FA-g1  The texts. First match's 171 level-3 prompts an arm carry the digests
         `PLAN_FIRST_MATCH.md`'s Stage A record froze, under its system prompt;
         the compile's, at each level, the texts `PLAN_MANUAL.md`'s Stage A
         record froze, which its session sent; the reviewer's 1,743 the digests
         `PLAN_REVIEWER.md`'s Stage A record froze, under its system prompt. Both
         models are sent the same messages. The digests have teeth. The suite is
         green.
  FA-g2  The requests, the askers and the instrument. Each request is its
         closed plan's, as its record says it was sent, with the model and the
         pin replaced, on a first attempt and on a retry, for each model and
         lane. No module on the askers' path names a label, in a name or a
         string literal, as `N-g2` reads them. The package's scorer, run on the
         closed records, gives back `FM-e`'s and `FM-d`'s figures, `G-a`'s, and
         `RV-a`'s configurations, lines, thin labels and verdict, through
         `FA-e`'s exchange. With the hidden policy as reviewer, the lever gives
         back `PLAN_NESTED.md`'s record, as `RV-g2` checked it.
  FA-g3  The design. The populations are the closed plans', rebuilt by their
         code and equal to their Stage A records, and §0's figures 1 to 3 come
         back. Each session asks every prompt of its kind of both models once,
         in its order rebuilt from its seed; the smoke run is the frozen draw,
         drawn again from the same lists, and its reviewer tickets lie in no
         pool. Only the reviewer's asks are asked again, with the same messages,
         at most twice. The partial files are ignored by git, and the askers'
         flag is §0's.
  FA-g4  The signature (`family/plan.py`). It does not block a dry run, which
         writes nothing; it blocks every write.

**This module is offline.** It reads the truth in three places, each to give
back a record that published it: `apply/score.py`'s labels, which give back
`FM-e` and `FM-d`; `manual/instrument.py`'s space, which gives back `G-a`; and
`nested/gates.py`'s `truth_of`, which gives back `RV-a`'s configurations and
answers the lever as `PLAN_NESTED.md`'s oracle answered it. No answer of either
model on these days exists while it runs, and no configuration a row reads is
built. The suite and the three runs' checks run side by side, the runs in
processes of their own.
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass, field
from fractions import Fraction as F
from multiprocessing import get_context
from pathlib import Path
from typing import Any

from harness.domain import ACTIONS

from apply import score as AS
from erring import gates as EG
from erring import score as ES
from first_match import plan as FP
from first_match import prompts as fm_prompts
from manual import plan as MP
from manual import prompts as m_prompts
from nested import gates as NG
from reuse.gates import run_suite
from reviewer import gates as RG
from reviewer import plan as RP
from reviewer import reviewers as RV

from . import askers, plan, population, prompts
from . import score as S

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

# The modules on the askers' path, read for `N-g2`'s names (§10).
ASKER_PATH = ("plan.py", "prompts.py", "population.py", "askers.py", "ask.py")
ticket_points = RG.ticket_points
NO_POOL = 291                    # §2.8: the arrivals in no run's pool

# What every run's check reads, set by `run_checks` before the runs fork: the
# closed reviewer's answers, by pass.
HANDED: dict[str, Any] = {}


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    design: population.Design
    counts: dict
    material: dict = field(default_factory=dict)

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        """What a record carries about the checks it was written behind."""
        return {"FA-g1": self.g1, "FA-g2": self.g2, "FA-g3": self.g3, "FA-g4": self.g4}


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def same(a: str | None, b: str | None) -> bool:
    """Two exact fractions written as text, compared as fractions: the closed
    records write a whole one as `1/1` or as `1`, by the module that wrote it."""
    return a is not None and b is not None and F(a) == F(b)


def closed_samples() -> dict[str, dict[str, Any]]:
    """The three asks' Stage A records."""
    return {"first_match": json.loads(FP.sample_path().read_text()),
            "compile": json.loads(MP.sample_path().read_text()),
            "reviewer": json.loads(RP.sample_path().read_text())}


# ---------------------------------------------------------------------------
# FA-g1: the texts
# ---------------------------------------------------------------------------

def the_first_match(design: population.Design, sample: dict[str, Any]) -> dict[str, Any]:
    """At each of `PLAN_FIRST_MATCH.md`'s level-3 prompts, in arms `q` and `r`,
    the digest its Stage A record froze, for both models; and its system
    prompt."""
    theirs = sample["design"]["asks"]
    system = prompts.texts()["first_match"]
    off, sent = [], []
    for m in plan.KEYS:
        for lane in plan.FM_ARMS:
            for a in design.of(m, lane):
                want = theirs.get(a.prompt)
                if (want is None or want["digest"] != a.digest or want["ticket"] != a.ticket
                        or want["arm"] != lane or want["level"] != plan.FM_LEVEL):
                    off.append(a.id)
                sent.append(a.system == system)
    per_arm = {f"{m} {lane}": len(design.of(m, lane)) for m in plan.KEYS for lane in plan.FM_ARMS}
    figure = plan.FIGURES["prompts"]["first_match"]
    out = {"prompts_an_arm": per_arm, "departing": off[:10],
           "its_system_prompt": all(sample["system_prompts"][lane]
                                    == {"sha256": sha256(system), "text": system}
                                    for lane in plan.FM_ARMS),
           "every_ask_sends_it": all(sent),
           "its_digest": prompts.sha16(system) == figure["system_sha16"],
           "its_length": len(system) == figure["system_chars"]}
    out["passes"] = (not off and set(per_arm.values()) == {figure["prompts_an_arm"]}
                     and out["its_system_prompt"] and out["every_ask_sends_it"]
                     and out["its_digest"] and out["its_length"])
    return out


def the_compile(design: population.Design, sample: dict[str, Any],
                session: dict[str, Any]) -> dict[str, Any]:
    """At each level, the system prompt `PLAN_MANUAL.md`'s Stage A record froze,
    which its session says it sent, and its user message; every compile ask of
    both models sends them."""
    theirs = sample["design"]["prompts"]["compile"]
    levels, off = {}, []
    for lv in plan.COMPILE_LEVELS:
        s = m_prompts.compile_system_prompt(lv)
        levels[str(lv)] = {"frozen": theirs[str(lv)] == {"sha256": sha256(s), "text": s},
                           "sent": session["prompts_sha256"][str(lv)] == sha256(s)}
        for m in plan.KEYS:
            asks = [a for a in design.of(m, "compile") if a.level == lv]
            if len(asks) != plan.COMPILE_ASKS:
                off.append(f"{m} C{lv}: {len(asks)} asks")
            off += [a.id for a in asks if a.system != s or a.user != m_prompts.COMPILE_USER]
    user = m_prompts.COMPILE_USER
    out = {"levels": levels, "departing": off[:10],
           "its_user_message": user == sample["design"]["compile_user"] == session["compile_user"]}
    out["passes"] = (not off and out["its_user_message"]
                     and all(v["frozen"] and v["sent"] for v in levels.values())
                     and len(levels) == len(plan.COMPILE_LEVELS))
    return out


def the_reviewer(design: population.Design, sample: dict[str, Any]) -> dict[str, Any]:
    """At each of the 1,743 tickets, the digest `PLAN_REVIEWER.md`'s Stage A
    record froze, for both models; and its system prompt."""
    theirs = sample["design"]["asks"]
    system = prompts.texts()["reviewer"]
    off, sent = [], []
    for m in plan.KEYS:
        for a in design.of(m, "rv"):
            want = theirs.get(a.prompt)
            if want is None or want["digest"] != a.digest or want["ticket"] != a.ticket:
                off.append(a.id)
            sent.append(a.system == system)
    figure = plan.FIGURES["prompts"]["reviewer"]
    per_model = {m: len(design.of(m, "rv")) for m in plan.KEYS}
    out = {"tickets": per_model, "departing": off[:10], "every_ask_sends_it": all(sent),
           "its_digest": prompts.sha16(system) == figure["system_sha16"],
           "its_length": len(system) == figure["system_chars"]}
    out["passes"] = (not off and set(per_model.values()) == {figure["tickets"]}
                     and len(theirs) == figure["tickets"] and out["every_ask_sends_it"]
                     and out["its_digest"] and out["its_length"])
    return out


def the_same_messages(design: population.Design) -> dict[str, Any]:
    """§0, *Which side had the labels*, said here: both models get the same
    prompts. Each prompt's messages are the same for both."""
    by_prompt: dict[str, set[str]] = {}
    for a in design.asks.values():
        by_prompt.setdefault(a.prompt, set()).add(a.digest)
    split = sorted(p for p, d in by_prompt.items() if len(d) != 1)
    both = all(design.asks.get(f"{m}/{p}") is not None for p in by_prompt for m in plan.KEYS)
    return {"prompts": len(by_prompt), "split": split[:10], "both_models_ask_each": both,
            "passes": not split and both}


def digests(design: population.Design) -> dict[str, Any]:
    seen: dict[str, set[tuple[str, str]]] = {}
    for a in design.asks.values():
        seen.setdefault(a.digest, set()).add((a.system, a.user))
    collisions = [d for d, t in seen.items() if len(t) > 1]
    moved = []
    for lane in plan.LANES:
        a = design.of(plan.FAMILY, lane)[0]
        moved.append(prompts.digest(a.system, a.user + " ") != a.digest
                     and prompts.digest(a.system + " ", a.user) != a.digest)
    return {"digests": len(seen), "collisions": collisions[:10],
            "one_changed_character_moves_the_digest": all(moved),
            "passes": not collisions and all(moved)}


def gate_g1(design: population.Design, samples: dict[str, dict], compile_session: dict,
            tests: dict[str, Any]) -> dict[str, Any]:
    fm = the_first_match(design, samples["first_match"])
    cp = the_compile(design, samples["compile"], compile_session)
    rv = the_reviewer(design, samples["reviewer"])
    sm, dg = the_same_messages(design), digests(design)
    return {"what": "first match's, the compile's and the reviewer's texts are their closed "
                    "plans', byte for byte, for both models; the digests have teeth; the suite "
                    "green",
            "the_first_match": fm, "the_compile": cp, "the_reviewer": rv,
            "the_same_messages": sm, "digests": dg, "suite": tests,
            "passes": all(x["passes"] for x in (fm, cp, rv, sm, dg))
            and tests["passes"] is not False}


# ---------------------------------------------------------------------------
# FA-g2: the requests, the askers and the instrument
# ---------------------------------------------------------------------------

def closed_settings(closed: dict[str, Any]) -> dict[str, Any]:
    """Each lane's settings and temperature, as its closed record says it sent
    them."""
    fm = closed["first_match"][1]
    cp = closed["compile"]
    rv = closed["reviewer"][1]
    return {"q": (fm["settings"]["q"], fm["temperature"]),
            "r": (fm["settings"]["r"], fm["temperature"]),
            "compile": ({"reasoning": cp["reasoning"], "max_tokens": cp["max_tokens"]},
                        cp["temperature"]),
            "rv": (rv["settings"], rv["temperature"])}


def the_requests(design: population.Design, closed: dict[str, Any]) -> dict[str, Any]:
    """What each asker sends, built without a client, for each model and lane,
    on a first attempt and on a retry: its closed record's settings and
    temperature, the model and the pin replaced, and `response_format` on the
    first attempt alone."""
    settings = closed_settings(closed)
    off = []
    for m in plan.KEYS:
        for lane in plan.LANES:
            s, temperature = settings[lane]
            msgs = design.of(m, lane)[0].messages()
            for attempt in (0, 1):
                want = {"model": plan.MODELS[m], "messages": msgs,
                        "max_tokens": s["max_tokens"], "temperature": temperature,
                        "extra_body": {"reasoning": s["reasoning"], "provider": plan.PINS[m]}}
                if attempt == 0:
                    want["response_format"] = {"type": "json_object"}
                if askers.request(m, lane, msgs, attempt) != want:
                    off.append(f"{m} {lane} attempt {attempt}")
    out = {"departing": off,
           "the_settings": all(plan.settings(lane) == settings[lane][0] for lane in plan.LANES),
           "the_temperature": all(t == plan.TEMPERATURE == 0 for _, t in settings.values()),
           "the_models": plan.MODELS == {"deepseek": "deepseek/deepseek-v4-flash",
                                         "hy3": "tencent/hy3"},
           "the_pins": plan.PINS == {
               "deepseek": {"order": ["deepinfra/fp8"], "allow_fallbacks": False},
               "hy3": {"order": ["tencent/fp8"], "allow_fallbacks": False}},
           "the_names": plan.PROVIDER_NAMES == {"deepseek": "DeepInfra", "hy3": "Tencent"},
           "the_reference_is_the_reviewers": (plan.MODELS["deepseek"] == RP.MODEL
                                              and plan.PINS["deepseek"] == RP.PROVIDER),
           "the_retries": (plan.MAX_RETRIES == FP.MAX_RETRIES == MP.COMPILE_MAX_RETRIES == 2
                           and tuple(plan.CALL_RETRY_WAIT) == tuple(FP.CALL_RETRY_WAIT))}
    out["passes"] = not off and all(v for k, v in out.items() if k != "departing")
    return out


def no_label_on_the_askers_path() -> dict[str, Any]:
    leaked = {}
    for name in ASKER_PATH:
        found = NG.names_leaked(HERE / name)
        if found:
            leaked[name] = found
    return {"modules": [f"family/{n}" for n in ASKER_PATH], "forbidden_names": leaked,
            "passes": not leaked}


def the_first_match_rows(design: population.Design, closed: dict[str, Any]) -> dict[str, Any]:
    """`FM-e`'s and `FM-d`'s figures, given back by this package's scorer from
    first match's two passes, read under Baidu's name."""
    rec = json.loads(FP.score_path().read_text())["verdicts"]
    us = S.units(design, S.by_pass(closed["first_match"]), AS.labels(), FP.PROVIDER_NAME)
    e, d = S.fm_row(us, "r", ">="), S.fm_difference(us)
    want_e, want_d = rec["FM-e"], rec["FM-d"]
    out = {"FM-e": (same(e.get("value", {}).get("fraction"), want_e["value"]["fraction"])
                    and e["read"] == want_e["read"] and e["missing"] == want_e["missing"]
                    and e.get("verdict") == want_e["verdict"] and e.get("thin") == want_e["thin"]
                    and set(e.get("per_run", {})) == set(want_e["per_run"])
                    and all(same(v["fraction"], want_e["per_run"][k]["fraction"])
                            for k, v in e.get("per_run", {}).items())),
           "FM-d": (d["value"] is not None
                    and same(d["value"]["fraction"], want_d["value"]["fraction"])
                    and d["read"] == want_d["read"])}
    out["passes"] = all(out.values())
    return out


def the_compile_row(closed: dict[str, Any]) -> dict[str, Any]:
    """`G-a`'s figures, given back by this package's scorer from the compile's
    session, read under any provider, as `PLAN_MANUAL.md` read them."""
    want = json.loads(MP.score_path().read_text())["verdicts"]["G-a"]
    rows = [r for r in closed["compile"]["rows"] if r["level"] == plan.COMPILE_LEVEL]
    got = S.compile_row(S.compile_asks(rows, None, halves=False), None)
    out = {"G-a": (same(got.get("value", {}).get("fraction"), want["statistic"]["fraction"])
                   and len(got["values"]) == len(want["values"])
                   and all(same(g["fraction"], w["fraction"])
                           for g, w in zip(got["values"], want["values"]))
                   and got["valid"] == want["n"] and got.get("verdict") == want["verdict"]
                   and got.get("thin") == want["thin"])}
    out["passes"] = all(out.values())
    return out


def the_reviewer_rows(per_run: list[dict[str, Any]]) -> dict[str, Any]:
    """`RV-a`'s configurations, lines, thin labels and verdict, given back by
    this package's scorer from the reviewer's two passes, read under
    DeepInfra's name, through `FA-e`'s exchange."""
    want = json.loads(RP.score_path().read_text())["rows"]["RV-a"]
    got = S.reviewer_row({r["tag"]: r["rv_a"] for r in per_run})
    problems = []
    if got["verdict"] != S.EXCHANGE.get(want["verdict"]) or got["thin"] != want["thin"]:
        problems.append("the verdict, exchanged, or its thin label is not the record's")
    for tag in plan.L_RUNS:
        g, w = got["per_run"].get(tag, {}), want["per_run"][tag]
        for key in ("value", "pass2", "line"):
            if not same(g.get(key, {}).get("fraction"), w[key]["fraction"]):
                problems.append(f"{tag}: its {key} is not the record's")
        if g.get("above_line") != w["holds"] or g.get("thin") != w["thin"]:
            problems.append(f"{tag}: its side of the line or its thin label is not the record's")
        if g.get("left_out_turning") != w.get("left_out_turning"):
            problems.append(f"{tag}: the answers that turn it are not the record's")
    return {"runs": len(got["per_run"]), "problems": problems,
            "passes": not problems and len(got["per_run"]) == len(plan.L_RUNS)}


def gate_g2(design: population.Design, closed: dict[str, Any],
            per_run: list[dict[str, Any]]) -> dict[str, Any]:
    rq, nl = the_requests(design, closed), no_label_on_the_askers_path()
    fm, cp, rv = (the_first_match_rows(design, closed), the_compile_row(closed),
                  the_reviewer_rows(per_run))
    lever = {r["tag"]: r["lever"] for r in per_run}
    return {"what": "each request is its closed plan's with the model and the pin replaced; the "
                    "askers' path names no label; the scorer gives back FM-e, FM-d, G-a and "
                    "RV-a from the closed records; with the hidden policy as reviewer the lever "
                    "gives back PLAN_NESTED.md's record",
            "the_requests": rq, "no_label_on_the_askers_path": nl,
            "the_first_match_rows": fm, "the_compile_row": cp, "the_reviewer_rows": rv,
            "the_lever": lever,
            "passes": (rq["passes"] and nl["passes"] and fm["passes"] and cp["passes"]
                       and rv["passes"] and len(lever) == len(plan.L_RUNS)
                       and all(x["passes"] for x in lever.values()))}


# ---------------------------------------------------------------------------
# FA-g3: the design
# ---------------------------------------------------------------------------

def the_populations(design: population.Design, samples: dict[str, dict],
                    compile_session: dict[str, Any]) -> dict[str, Any]:
    """First match's and the reviewer's designs, rebuilt by their code, equal
    their Stage A records; the compile asks five a level, as its session did."""
    asked: dict[str, int] = {}
    for r in compile_session["rows"]:
        asked[str(r["level"])] = asked.get(str(r["level"]), 0) + 1
    out = {"first_match": json.loads(json.dumps(design.fm.summary()))
           == samples["first_match"]["design"],
           "reviewer": json.loads(json.dumps(design.rv.summary())) == samples["reviewer"]["design"],
           "compile": (asked == {str(lv): plan.COMPILE_ASKS for lv in plan.COMPILE_LEVELS}
                       and [int(lv) for lv in samples["compile"]["design"]["levels"]]
                       == list(plan.COMPILE_LEVELS)),
           "decisions": len(design.decisions) == plan.FM_DECISIONS}
    out["passes"] = all(out.values())
    return out


def figures(design: population.Design) -> dict[str, Any]:
    """§0's figures 1 to 3, counted again from the design and the texts."""
    t = prompts.texts()
    fm = design.of(plan.REFERENCE, "q")
    compile_systems = [m_prompts.compile_system_prompt(lv) for lv in plan.COMPILE_LEVELS]

    def asks(session: str, model: str | None = None) -> int:
        return sum(1 for i in design.sessions[session]
                   if model is None or design.asks[i].model == model)
    ref = plan.REFERENCE
    a_model = {"first_match": asks("fm1", ref) + asks("fm2", ref), "compile": asks("compile", ref),
               "reviewer": asks("rv1", ref) + asks("rv2", ref)}
    return {
        "prompts": {
            "first_match": {"system_chars": len(t["first_match"]),
                            "system_sha16": prompts.sha16(t["first_match"]),
                            "prompts_an_arm": len(fm),
                            "serving_none": sorted(a.ticket for a in fm if not design.serves(a))},
            "compile": {"system_chars": [len(s) for s in compile_systems],
                        "user_chars": len(m_prompts.COMPILE_USER),
                        "system_sha16": [prompts.sha16(s) for s in compile_systems]},
            "reviewer": {"system_chars": len(t["reviewer"]),
                         "system_sha16": prompts.sha16(t["reviewer"]),
                         "tickets": len(design.rv.tickets)}},
        "exception": len(S.exception_tickets(design.rv.tickets, population.rv_pop.corpus())),
        "asks": {**a_model, "a_model": sum(a_model.values()),
                 "both": sum(asks(s) for s in plan.SESSIONS if s != "smoke"),
                 "smoke": asks("smoke")}}


def the_figures(design: population.Design) -> dict[str, Any]:
    have = json.loads(json.dumps(figures(design)))
    want = json.loads(json.dumps(plan.FIGURES))
    not_back = sorted(k for k in want if have.get(k) != want[k])
    return {"figures": have, "not_back": not_back, "passes": not not_back}


def no_pool_tickets(per_run: list[dict[str, Any]], point: dict[int, int]) -> list[int]:
    """The arrivals whose point lies in no run's pool."""
    union = set().union(*(set(r["pool"]) for r in per_run))
    return sorted(t for t, x in point.items() if x not in union)


def the_sessions(design: population.Design, no_pool: list[int]) -> dict[str, Any]:
    """Each session asks every prompt of its kind of both models once, in its
    order rebuilt from its seed; the smoke run is §2.8's frozen draw."""
    every = {kind: sorted(i for i, a in design.asks.items() if a.kind == kind)
             for kind in plan.KINDS}
    fm_tickets = [t for t, _ in population.fm_tickets(design.fm)]
    rng = plan.draw_rng()
    drawn = (tuple(rng.sample(fm_tickets, plan.SMOKE_FM_TICKETS)),
             tuple(rng.sample(sorted(no_pool), plan.SMOKE_RV_TICKETS)))
    smoke = design.sessions["smoke"]
    out = {"rebuilt_from_the_seed": population.sessions_for(design.asks) == design.sessions,
           "each_asks_every_prompt_once": {s: sorted(design.sessions[s])
                                           == every[plan.KIND_OF_SESSION[s]]
                                           for s in plan.SESSIONS if s != "smoke"},
           "the_passes_differ": (design.sessions["fm1"] != design.sessions["fm2"]
                                 and design.sessions["rv1"] != design.sessions["rv2"]),
           "the_smoke_run_is_the_frozen_draw": sorted(smoke) == sorted(population.smoke_ids()),
           "drawn_again_it_comes_back": drawn == (plan.SMOKE_FM, plan.SMOKE_RV),
           "nine_a_model": all(sum(1 for i in smoke if design.asks[i].model == m)
                               == plan.SMOKE_PER_MODEL for m in plan.KEYS),
           "its_reviewer_tickets_in_no_pool": set(plan.SMOKE_RV) <= set(no_pool),
           "no_pool": len(no_pool) == NO_POOL}
    out["passes"] = (out["rebuilt_from_the_seed"]
                     and all(out["each_asks_every_prompt_once"].values())
                     and out["the_passes_differ"] and out["the_smoke_run_is_the_frozen_draw"]
                     and out["drawn_again_it_comes_back"] and out["nine_a_model"]
                     and out["its_reviewer_tickets_in_no_pool"] and out["no_pool"]
                     and len(set(smoke)) == len(smoke))
    return out


def the_reasks(design: population.Design) -> dict[str, Any]:
    """§1: a reviewer ask is asked again with its messages, under its own id, at
    most `plan.MAX_REASKS` times; a round asks again exactly the reviewer asks
    of the round before whose answer was not valid; first match and the compile
    are never asked again."""
    from . import ask as asker       # imported here: the asker imports this module

    a = design.of(plan.FAMILY, "rv")[0]
    again = [prompts.again(a, k) for k in range(1, plan.MAX_REASKS + 1)]
    firsts = [design.of(m, "rv")[k] for k in range(2) for m in plan.KEYS]
    others = [design.of(plan.FAMILY, "q")[0], design.of(plan.FAMILY, "compile")[0]]
    rows = [{"id": x.id, "valid": i % 2 == 0} for i, x in enumerate(firsts)]
    rows += [{"id": x.id, "valid": False} for x in others]
    round1 = asker.reasks(firsts + others, rows, 1)
    bounded = never = False
    try:
        prompts.ask_id(a.model, a.prompt, plan.MAX_REASKS + 1)
    except ValueError:
        bounded = True
    try:
        prompts.again(others[0], 1)
    except ValueError:
        never = True
    out = {"same_messages": all(x.messages() == a.messages() and x.digest == a.digest
                                for x in again),
           "own_ids": len({a.id, *(x.id for x in again)}) == 1 + plan.MAX_REASKS,
           "same_prompt_and_model": all(x.prompt == a.prompt and x.model == a.model
                                        for x in again),
           "at_most_twice": bounded and plan.MAX_REASKS == 2,
           "a_round_asks_the_invalid": [x.id for x in round1]
           == [prompts.again(x, 1).id for i, x in enumerate(firsts) if i % 2],
           "only_the_reviewer": never}
    out["passes"] = all(out.values())
    return out


def the_guard() -> dict[str, Any]:
    """The partial files are ignored by git. That the paid records are guarded
    is pinned by `tests/test_writer_lists.py`, which reads the guard's name in
    the modules; naming it here would count this module as a writer."""
    ignored = (REPO / ".gitignore").read_text()
    out = {"the_partial_files_are_ignored": "results_family/*.partial.jsonl" in ignored}
    out["passes"] = all(out.values())
    return out


def the_askers_flag(design: population.Design) -> dict[str, Any]:
    """§0's validity, as the asker writes it into a row, for each model and kind
    (`PLAN_HALVES.md`'s lesson): a queue, or a non-empty list of rules for the
    compile, from the model's pin is valid; an empty object, a ninth queue, an
    empty list, a failed call, a payload that is not an object, another
    provider's answer and none are not."""
    from . import ask as asker       # imported here: the asker imports this module

    def flag(a: prompts.Ask, payload: Any, failure: str | None = None,
             attempts: list | None = None) -> bool:
        if attempts is None:
            attempts = [{"provider": plan.provider_name(a.model)}]
        got = type("Got", (), {"payload": payload,
                               "action": payload.get("action")
                               if isinstance(payload, dict) else None})()
        return asker.row_of("smoke", 0, a, None if failure else got, failure, attempts,
                            0.0)["valid"]

    out: dict[str, Any] = {}
    rule = {"id": "R1", "conditions": [], "action": ACTIONS[0]}
    for m in plan.KEYS:
        other = [{"provider": plan.provider_name(k)} for k in plan.KEYS if k != m]
        for lane in ("q", "r", "rv"):
            a = design.of(m, lane)[0]
            out[f"{m} {lane}"] = {
                "each_queue_is_valid": all(flag(a, {"action": q}) is True for q in ACTIONS),
                "an_empty_object_is_not": flag(a, {}) is False,
                "a_ninth_queue_is_not": flag(a, {"action": "T4_NOWHERE"}) is False,
                "a_failed_call_is_not": flag(a, None, failure="RuntimeError: 429") is False,
                "a_string_is_not": flag(a, "{\"action\": \"T1_GENERAL\"}") is False,
                "another_provider_is_not": flag(a, {"action": ACTIONS[0]},
                                                attempts=other) is False,
                "no_provider_is_not": flag(a, {"action": ACTIONS[0]}, attempts=[]) is False}
        a = design.of(m, "compile")[0]
        out[f"{m} compile"] = {
            "a_list_of_rules_is_valid": flag(a, {"rules": [rule]}) is True,
            "an_empty_list_is_not": flag(a, {"rules": []}) is False,
            "an_empty_object_is_not": flag(a, {}) is False,
            "a_queue_is_not": flag(a, {"action": ACTIONS[0]}) is False,
            "a_failed_call_is_not": flag(a, None, failure="RuntimeError: 429") is False,
            "a_string_is_not": flag(a, "{\"rules\": []}") is False,
            "another_provider_is_not": flag(a, {"rules": [rule]}, attempts=other) is False,
            "no_provider_is_not": flag(a, {"rules": [rule]}, attempts=[]) is False}
    return {**out, "passes": all(all(v.values()) for v in out.values())}


def gate_g3(design: population.Design, samples: dict[str, dict], compile_session: dict,
            per_run: list[dict[str, Any]], point: dict[int, int]) -> dict[str, Any]:
    no_pool = no_pool_tickets(per_run, point)
    pp, fg = the_populations(design, samples, compile_session), the_figures(design)
    ss, ra = the_sessions(design, no_pool), the_reasks(design)
    gd, fl = the_guard(), the_askers_flag(design)
    return {"what": "the populations are the closed plans' and §0's figures 1 to 3 come back; "
                    "the sessions and the smoke run are §2.4's and §2.8's; a re-ask is §1's; "
                    "the partial files are ignored; the askers' flag is §0's",
            "the_populations": pp, "the_figures": fg, "the_sessions": ss, "the_reasks": ra,
            "the_guard": gd, "the_askers_flag": fl,
            "passes": all(x["passes"] for x in (pp, fg, ss, ra, gd, fl))}


# ---------------------------------------------------------------------------
# One run, in a process of its own
# ---------------------------------------------------------------------------

def the_records_configurations(run: NG.Run, table: ES.Table, pool: Any,
                               point: dict[int, int]) -> dict[str, Any]:
    """What `FA-e`'s rule reads of one run, from the closed reviewer's answers:
    each pass's configuration after fifty answers, the first's leave-one-out,
    and the abstentions, as `family.score.summary_of` gives them."""
    stats: dict[str, Any] = {"model": {}, "abstaining": {}}
    for k in S.PASSES:
        arm, reading, abstaining = S.configuration(run, table, pool, point, HANDED["closed"][k],
                                                   f"the record's pass {k}")
        first, abst = arm.asked[:plan.ROW_BUDGET], set(abstaining)
        stats["model"][S.PASS[k]] = {"share": reading["share"], "outside": reading["outside"]}
        stats["abstaining"][S.PASS[k]] = {"pool": len(abstaining), "of": len(pool.tickets),
                                          "in_fifty": sum(1 for x in first if x.ticket in abst)}
        if k == 1:
            stats["leave_one_out"] = [{"share": x["share"], "outside": x["outside"]}
                                      for x in S.RS.leave_one_out(run, table, arm)]
    return stats


def check_run(tag: str) -> dict[str, Any]:
    t0 = time.time()
    run = NG.load(tag)
    pool = run.m.pools[plan.POOL]
    point = ticket_points(run.space)
    tr = NG.truth_of(run)
    lever = RG.the_lever(run, tr, EG.nested_record()["runs"][tag], point)
    rv_a = the_records_configurations(run, ES.Table(run, tr), pool, point)
    return {"tag": tag, "pool": sorted(pool.tickets), "cells": len(pool.ticket_of),
            "askable": RV.askable(pool), "units": len(run.m.units), "lever": lever,
            "rv_a": rv_a, "seconds": round(time.time() - t0, 1)}


def run_checks(suite: bool = True, processes: int = len(plan.L_RUNS)) -> Checks:
    design = population.build()
    closed = S.closed_records()
    HANDED["closed"] = {k: S.rv_answers(closed["reviewer"][k]["rows"], RP.PROVIDER_NAME)
                        for k in S.PASSES}
    if processes > 1:
        with get_context("fork").Pool(min(processes, len(plan.L_RUNS))) as pool:
            pending = pool.map_async(check_run, plan.L_RUNS)
            tests = run_suite() if suite else {"ran": False, "passes": None}
            per_run = pending.get()
    else:
        tests = run_suite() if suite else {"ran": False, "passes": None}
        per_run = [check_run(t) for t in plan.L_RUNS]
    samples = closed_samples()
    point = ticket_points(S.MI.space())
    g1 = gate_g1(design, samples, closed["compile"], tests)
    g2 = gate_g2(design, closed, per_run)
    g3 = gate_g3(design, samples, closed["compile"], per_run, point)
    for r in per_run:
        r.pop("rv_a")                # figures of a closed plan, which no check prints
    counts = {r["tag"]: {"seconds": r["seconds"], "arms": r["lever"]["arms"]} for r in per_run}
    material = {r["tag"]: {k: r[k] for k in ("pool", "cells", "askable", "units")}
                for r in per_run}
    return Checks(g1=g1, g2=g2, g3=g3, g4=plan.gate_signature(), design=design, counts=counts,
                  material=material)


def report(checks: Checks) -> None:
    def mark(g: dict) -> str:
        return "PASS" if g["passes"] else "FAIL"

    g1, g2, g3, g4 = checks.g1, checks.g2, checks.g3, checks.g4
    s = g1["suite"]
    print(f"\nFA-g1 {mark(g1)}  first match {g1['the_first_match']['passes']}; the compile "
          f"{g1['the_compile']['passes']}; the reviewer {g1['the_reviewer']['passes']}; the "
          f"same messages {g1['the_same_messages']['passes']}; digests "
          f"{g1['digests']['passes']}")
    print(f"      suite {'not run' if not s.get('ran') else s.get('result')}")
    lever = g2["the_lever"]
    print(f"FA-g2 {mark(g2)}  the requests {g2['the_requests']['passes']}; no label on the "
          f"askers' path {g2['no_label_on_the_askers_path']['passes']}; FM-e and FM-d back "
          f"{g2['the_first_match_rows']['passes']}; G-a back {g2['the_compile_row']['passes']}; "
          f"RV-a back {g2['the_reviewer_rows']['passes']}; the lever "
          + ", ".join(f"{t} {x['passes']} ({x['arms']} arms)" for t, x in lever.items()))
    for p in g2["the_requests"]["departing"][:6]:
        print(f"        - the requests: {p}")
    for name, found in g2["no_label_on_the_askers_path"]["forbidden_names"].items():
        print(f"        - {name} names {found}")
    for p in g2["the_reviewer_rows"]["problems"][:6]:
        print(f"        - RV-a: {p}")
    for t, v in lever.items():
        for p in v["problems"][:6]:
            print(f"        - {t}: {p}")
    print(f"FA-g3 {mark(g3)}  the populations {g3['the_populations']['passes']}; §0's figures "
          f"{g3['the_figures']['passes']} (not back: {g3['the_figures']['not_back'] or 'none'}); "
          f"the sessions {g3['the_sessions']['passes']}; the re-asks "
          f"{g3['the_reasks']['passes']}; the guard {g3['the_guard']['passes']}; the askers' "
          f"flag {g3['the_askers_flag']['passes']}")
    print(f"FA-g4 {'SIGNED' if g4['passes'] else 'UNSIGNED'}  {g4['found']} signature "
          f"line(s), {g4['unsigned']} blank")
    print(f"\nblocking checks: {'PASS' if checks.blocking_pass else 'FAIL'}")
