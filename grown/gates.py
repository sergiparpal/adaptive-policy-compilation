"""
`GL-g1` to `GL-g4` of `PLAN_GROWN.md` §7. All free: they build no client, make no
call and write nothing, and they print no figure of the lists but §1's counts.
`python3 -m grown.run --dry-run` runs them; `run.py` runs them again before each
paid command, and refuses on any failure.

- **GL-g1**, the material: the suite is green; the records, the lists and the
  copies give §7's digests; every grown list decides all that rung 2's engine,
  rebuilt from the same record, decides, and alike; §2.1's rule over the 87 bases
  gives the twelve; each copy is the first draw that matches; §1's counts come back.
- **GL-g2**, the texts and the request: the texts are §13's, read from the plan
  itself; every rule of the twenty-four lists reads back as the same region; every
  message is laid out as §13's; no text says the group, and the prompt holds no
  rule of the policy and no name of one; the request is the loops'; the model's
  path names no truth.
- **GL-g3**, the loop, on material already spent: `PLAN_MODEL_DRIFT.md`'s 120
  recorded runs come out as recorded, message by message and list by list;
  `checked_window`'s own choices, on three of the rehearsal's bases, give that arm's
  list and serve every arrival as it did; changes at random bring up every refusal,
  take several places and take rules out, and leave nothing of what must hold
  broken; a fresh rung 2 engine decides every last list as the loop read it.
- **GL-g4**, the signature.

**No repair runs here on any of the twenty-four lists** (§5, rule B). `jobs` is the
whole list of what does run, and a test reads it.
"""

from __future__ import annotations

import json
import random
import re
import subprocess
import sys
import time
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Sequence

from corrections import ask as cr_ask
from corrections import prompts as cr_prompts
from drift import loop as drift_loop
from drift import runs as DR
from edit import gates as edit_gates
from edit import material as M
from edit import runs as ER
from edit.lists import WHOLE, Rule, queue_at
from escalations import gates as esc_gates
from harness.domain import ACTIONS
from model_drift import gates as DG
from model_drift import loop as ML
from model_drift import material as DM
from model_drift import plan as MD
from model_drift import texts as MX
from model_edit import gates as MG
from model_edit import loop as model_edit_loop
from model_edit import texts as T
from nested import gates as nested_gates
from reasoned_loop import plan as rl_plan

from . import loop, material, plan, texts

HERE = Path(__file__).resolve().parent
MODEL_PATH = (HERE / "texts.py", HERE / "loop.py")
TOLD = {"truth", "group", "grown", "copies", "copy", "own", "right", "hidden"}

# Three of the rehearsal's bases (§0), each with a draw: loops this plan never names.
SPENT = (("corrections/n_r2", 1), ("manual/L1_r1", 2), ("reuse/r3", 1))
# At random, under the plan's limits, and again with every notice heard and a short
# memory, where a ticket already heard of comes to be decided wrongly again.
WILD = tuple((who, k, *limits) for who, k in SPENT
             for limits in ((plan.NOTICES, plan.WINDOW), (plan.N, 100)))
KINDS_REFUSED = DG.KINDS_REFUSED
TICKET = DG.TICKET


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    counts: dict

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        return {name: {"passes": g["passes"], "problems": g["problems"][:12]}
                for name, g in (("GL-g1", self.g1), ("GL-g2", self.g2), ("GL-g3", self.g3))}


# ---------------------------------------------------------------------------
# GL-g1: the material
# ---------------------------------------------------------------------------

def run_suite() -> dict[str, Any]:
    """The whole suite, as the hook and CI run it: `reuse/gates.py`'s, which the
    closed plans call, takes it in one process and some ten minutes."""
    t0 = time.time()
    p = subprocess.run([sys.executable, "-m", "tests.parallel"], capture_output=True, text=True)
    ran = re.search(r"Ran (\d+) tests of (\d+)", said := p.stdout + p.stderr)
    lines = [x for x in said.strip().splitlines() if x.strip()]
    return {"ran": True, "tests": int(ran.group(1)) if ran else None,
            "result": next((x for x in reversed(lines) if x.startswith(("OK", "FAILED"))), ""),
            "seconds": round(time.time() - t0, 1),
            "passes": p.returncode == 0 and bool(ran) and ran.group(1) == ran.group(2)}


def gate_material(tests: dict[str, Any], some: Sequence[material.Counted],
                  bases: Sequence[Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    got = material.digests()
    problems += [f"the {name} give {got[name]}, not §7's" for name, want in plan.DIGESTS.items()
                 if got[name] != want]
    for c in some:
        if not c.kept:
            problems.append(f"{c.who}: the list does not keep all that its base decided")
        if not c.backwards:
            problems.append(f"{c.who}: the newest rule first gives another share")
        if c.draw != plan.COPY_DRAWS[c.who]:
            problems.append(f"{c.who}: the first draw that matches is {c.draw}")
    if (who := material.chosen(bases)) != set(plan.LISTS):
        problems.append(f"§2.1's rule gives {sorted(who ^ set(plan.LISTS))} besides or short")
    counts = material.counted(some, bases)
    for part, wants in plan.COUNTED.items():
        problems += [f"§1's {k}: {counts[part].get(k)}, not {want}" for k, want in wants.items()
                     if counts[part].get(k) != want]
        problems += [f"§1 does not count {k}" for k in counts[part] if k not in wants]
    return {"what": "the material is the one §1 and §7 counted, and the suite is green",
            "digests": got, "suite": tests, "problems": problems,
            "passes": not problems}, counts


# ---------------------------------------------------------------------------
# GL-g2: the texts and the request
# ---------------------------------------------------------------------------

def blocks(path: Path = plan.PLAN) -> list[str]:
    """§13's three blocks: the system prompt, the first message, the second."""
    return DG.blocks(path)


def example_first() -> str:
    """§13's first message, by the closed line builders with §13's values."""
    rule = Rule(tuple(1 << 2 if a == "customer_tier" else
                      sum(1 << n for n in range(3, 21)) if a == "prior_tickets_30d" else w
                      for a, w in zip(T.ATTRIBUTES, WHOLE)), "ACCOUNT_MANAGER")
    news = [(87, T.WENT.format("T1_GENERAL", "R12"), "T2_TECHNICAL"),
            (31, T.UNMATCHED, "T1_GENERAL")]
    return "\n".join([
        T.LISTED, MX.rule_line(0, T.written(rule, texts.NAMES), 41), "  ...", "",
        T.EARLIER, MX.aged(212, T.kept_line(TICKET, "T2_TECHNICAL")), "  ...", "",
        T.NEW, *(MX.aged(ago, T.notice_line(TICKET, what, name)) for ago, what, name in news),
        "", T.FIRST_CLOSE])


def gate_texts() -> list[str]:
    found = blocks()
    if len(found) != 3:
        return [f"§13 holds {len(found)} blocks, not 3"]
    system, first, second = found
    problems = []
    system = system.replace("{domains}", json.dumps(T.DOMAINS)).replace(
        "{queues}", json.dumps(list(ACTIONS)))
    if texts.system() != system:
        problems.append("the system prompt is not §13's")
    if example_first() != first:
        problems.append("the first message's lines are not §13's")
    if DG.example_second() != second:
        problems.append("the second message's lines are not §13's")
    return problems


FILLED = re.compile(r"^(  R\d\d+: |  \(hace \d+\) |  - el cambio |    \{|  \.\.\.$)")


def skeleton(message: str) -> list[str]:
    """`model_drift/gates.py`'s: a message's lines that no list, ticket or answer
    fills, in order. These lists pass the hundred rules, whose identifiers its
    pattern does not read."""
    return [line for line in message.split("\n") if not FILLED.match(line)]


def the_messages(f: material.Field) -> dict[str, str]:
    """The three user messages a run on this list could send, with the first
    notices the untouched list draws."""
    pts, d = M.points(), M.points().decide(f.rules)
    heard = [(j, t, q) for j, t, q in material.noticed(f.rules, f.channel)[:12]]
    silent = list(range(len(f.rules)))
    shape, now = (f.rules, d, pts.mask), plan.N - 1
    return {"first": MX.first(*shape, heard[:2], heard[2:], texts.NAMES, now, silent),
            "alone": MX.first(*shape, [], heard[2:], texts.NAMES, now, silent),
            "again": MX.again(*shape, [1], [(2, T.why("nothing"))], heard[2:], texts.NAMES,
                              now, silent)}


def every_field() -> list[material.Field]:
    """One a list, and the smoke run's two."""
    return [*material.smoke_fields(),
            *(material.field(w, g, material.draws_of(w)[0]) for g in plan.GROUPS
              for w in plan.LISTS)]


def gate_lists() -> tuple[list[str], int, list[int]]:
    """Every list a run starts from: its rules read back, and what is written of it."""
    if len(blocks()) != 3:
        return ["§13 does not hold its three blocks"], 0, []
    _, first, second = blocks()
    alone = skeleton(first)
    at = alone.index(T.EARLIER)
    want = {"first": skeleton(first), "alone": alone[:at] + alone[at + 2:],
            "again": skeleton(second)}
    problems, read, sizes = [], 0, []
    for f in every_field():
        for r in f.rules:
            read += 1
            raw = T.as_json(r, texts.NAMES)
            if len(raw["conditions"]) > 8:
                problems.append(f"{f.group} {f.who}: a rule takes more than eight conditions")
            try:
                if T.read_rule(raw, texts.NAMES) != r:
                    problems.append(f"{f.group} {f.who}: a rule reads back as another region")
            except T.Invalid as exc:
                problems.append(f"{f.group} {f.who}: a rule does not read back: {exc}")
            if f.who in plan.LISTS and all(x != w for x, w in zip(r.box, WHOLE)):
                problems.append(f"{f.group} {f.who}: a rule fixes all eight attributes, and "
                                "the prompt calls such a rule a ticket's")
        said = the_messages(f)
        sizes.append(len(said["alone"]))
        problems += [f"{f.group} {f.who}: the {name} message is not laid out as §13's"
                     for name in want if skeleton(said[name]) != want[name]]
        whole = "\n".join([texts.system(), *said.values()])
        problems += [f"{f.group} {f.who}: the texts say {w!r}" for w in (*plan.GROUPS, f.who)
                     if re.search(rf"\b{re.escape(w)}\b", whole)]
    return problems, read, sizes


def gate_prompt() -> list[str]:
    """What the prompt must not hold: the hidden policy, by a rule or by a name."""
    said, pol = texts.system(), M.hidden()
    return ([f"the prompt names the policy's {n}" for n in pol.names
             if re.search(rf"\b{re.escape(n)}\b", said)]
            + ["the prompt holds a rule of the policy" for r in pol.rules
               if T.written(r, texts.NAMES) in said])


def gate_request() -> list[str]:
    from . import run
    problems: list[str] = []
    msgs = T.messages(texts.system(), "x")
    r0 = cr_prompts.request(plan.PROVIDER, plan.MODEL, rl_plan.PROTOCOL, msgs, 0)
    r1 = cr_prompts.request(plan.PROVIDER, plan.MODEL, rl_plan.PROTOCOL, msgs, 1)
    want = {"model": "deepseek/deepseek-v4-flash", "temperature": 0, "max_tokens": 32000,
            "messages": msgs}
    problems += [f"the request's {k} is {r0.get(k)!r}" for k, v in want.items() if r0.get(k) != v]
    body = r0.get("extra_body", {})
    if body.get("reasoning") != {"effort": "high"}:
        problems.append(f"the request reasons with {body.get('reasoning')!r}")
    if body.get("provider") != {"order": ["deepinfra/fp8"], "allow_fallbacks": False}:
        problems.append(f"the request is pinned to {body.get('provider')!r}")
    if r0.get("response_format") != {"type": "json_object"} or "response_format" in r1:
        problems.append("the request does not ask for JSON on the first attempt alone")
    if run.ASKER is not cr_ask.AtOnceAsker:
        problems.append("run.py does not ask through the at-once asker")
    return problems


def leaked(path: Path) -> list[str]:
    """The names of a truth or of a group that a module uses, in its code or whole
    in a string (§5, rule D)."""
    names = esc_gates.names_in(path) | nested_gates.literals_in(path)
    return sorted((names & TOLD) | set(edit_gates.names_leaked(path)))


def gate_texts_and_request() -> dict[str, Any]:
    more, read, sizes = gate_lists()
    problems = gate_texts() + more + gate_prompt() + gate_request()
    problems += [f"{p.name} names a truth or a group: {leaked(p)}" for p in MODEL_PATH
                 if leaked(p)]
    return {"what": "the texts are §13's, every rule reads back, no text says the group or the "
                    "policy, the request is the loops', and the model's path names no truth",
            "rules_read": read, "system_characters": len(texts.system()),
            "first_message_characters": [min(sizes), max(sizes)] if sizes else [],
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# GL-g3: the loop, on material already spent
# ---------------------------------------------------------------------------

Job = tuple[str, tuple[Any, ...]]
Outcome = dict[str, Any]


@lru_cache(maxsize=1)
def their_runs(session: str) -> list[dict[str, Any]]:
    return json.loads(MD.session_path(session).read_text())["runs"]


def recorded(session: str, i: int) -> Outcome:
    """One of `PLAN_MODEL_DRIFT.md`'s runs, from its recorded answers, under its
    texts, its names and its 120 notices."""
    job, rec = DM.jobs_of(session)[i], their_runs(session)[i]
    said = {(a["idx"], rd["round"]): rd for a in rec["asks"] for rd in a["rounds"]}
    logged = job.arm == "logged"

    def answer(idx: int, round_: int, messages: Any, s: ML.State) -> Any:
        rd = said.get((idx, round_))
        if rd is None:
            return {}
        if rd["failed"]:
            raise ML.Failed("recorded as failed")
        return rd["answer"]["payload"]

    r = loop.play(M.points(), job.field.rules, job.field.channel, answer, MX.NAMES, logged,
                  most=job.most, system=MX.system(MX.NAMES, logged))
    out, got = DG.holds(r), r.as_dict()
    out += [f"its {what} are not the recorded ones" for what, key in
            (("lists", "lists"), ("rows", "rows"), ("last rules", "final")) if got[key] != rec[key]]
    for what, key in (("messages", "digest"), ("lists after a round", "list_sha"),
                      ("changes", "changes")):
        if ([[rd[key] for rd in a["rounds"]] for a in got["asks"]]
                != [[rd[key] for rd in a["rounds"]] for a in rec["asks"]]):
            out.append(f"its {what} are not the recorded ones")
    return DG.outcome(r, [f"{session} {job.who} {job.arm}: {p}" for p in out])


def spent_field(who: str, k: int) -> material.Field:
    if who in plan.LISTS:
        raise ValueError(f"{who} is one of the plan's: no repair runs on it here")
    return material.Field(who, "grown", k, material.grown(who), material.heard_by(k), ())


def served(who: str, k: int) -> Outcome:
    """`checked_window`'s own choice at each notice, one notice at a time."""
    f, pts, did = spent_field(who, k), M.points(), {}
    theirs = drift_loop.Play(pts, f.rules, DR.HOW["checked_window"])
    for j in range(plan.N):
        before, n = theirs.here.rules, len(theirs.steps)
        theirs.arrival(j, f.channel)
        if len(theirs.steps) > n:
            did[j] = before, theirs.here.rules, theirs.steps[-1].did

    def answer(idx: int, round_: int, messages: Any, s: ML.State) -> Any:
        before, after, what = did[s.now]
        if round_ or what != "edit":
            return {"changes": []}
        i, at, rule = MG.as_change(before, after)
        rest = [n for n in range(len(before)) if n != i]
        above = None if i == at or at == len(rest) else T.identifier(rest[at])
        if above is None and i != at:                     # moved to the end of the list
            raise AssertionError("no edit moves a rule below the last")
        return {"changes": [{"rule": T.as_json(rule, texts.NAMES),
                             "replaces": [T.identifier(i)], "before": above}]}

    r = loop.play(pts, f.rules, f.channel, answer, size=1, most=plan.N)
    out = DG.holds(r)
    if r.rules != theirs.here.rules or r.stands != r.rules:
        out.append("served checked_window, it does not end with that arm's list")
    if r.served != theirs.served:
        out.append("served checked_window, it serves some arrival otherwise")
    return {**DG.outcome(r, [f"{who} r{k}: {p}" for p in out]),
            "edits": sum(what == "edit" for *_, what in did.values())}


def wild(seed: str) -> ML.Answer:
    """`model_edit/gates.py`'s changes at random, some of them broken in every way §3
    refuses. Some are given several places, among them those of the rules that decided
    the waiting tickets, and some take several rules out."""
    theirs, rng = MG.wild(seed, texts.NAMES), random.Random(seed + "/several")

    def answer(idx: int, round_: int, messages: Any, s: ML.State) -> Any:
        got = theirs(idx, round_, messages, model_edit_loop.State(
            s.rules, s.decided, {}, [(t, q) for _, t, q in s.waiting]))
        if not isinstance(got.get("changes"), list):
            return got
        names = [T.identifier(i) for i in range(len(s.rules))]
        behind = [T.identifier(i) for i, u in enumerate(s.decided.unbeaten)
                  if any(u & M.points().mask(t) for _, t, _ in s.waiting)]

        def several() -> list[Any]:
            some = rng.sample(behind, min(len(behind), rng.choice((1, 2, 3))))
            return some + rng.choice(([], [], [rng.choice(names)], ["R00"], some[:1]))

        out = []
        for c in got["changes"]:
            if isinstance(c, dict) and rng.random() < 0.4:
                c = {**c, "replaces": several(), "before": rng.choice((None, c["before"]))}
            out.append(c)
        for _ in range(rng.choice((0, 0, 1, 2))):
            out.insert(rng.randrange(len(out) + 1),
                       {"rule": None, "replaces": rng.choice((several(), None, []))})
        return {"changes": out}
    return answer


def at_random(who: str, k: int, most: int, window: int) -> Outcome:
    f, ask = spent_field(who, k), wild(f"GL-g3/wild/{who}/{k}/{most}")
    said: dict[tuple[int, int], Any] = {}

    def answer(idx: int, round_: int, messages: Any, s: ML.State) -> Any:
        said[idx, round_] = got = ask(idx, round_, messages, s)
        return got

    r = loop.play(M.points(), f.rules, f.channel, answer, most=most, window=window)
    made = [said[a.idx, rd.round]["changes"][c.n - 1] for a in r.asks for rd in a.rounds
            for c in rd.changes if c.made]
    several = [c for c in made if isinstance(c.get("replaces"), list)
               and len(set(c["replaces"])) > 1]
    return {**DG.outcome(r, [f"random, {who} r{k}, {most}: {p}" for p in DG.holds(r, window)]),
            "taken_out": sum(map(MX.takes_out, made)),
            "several": sum(not MX.takes_out(c) for c in several),
            "capped": sum(why == "cap" for *_, why in r.rows), "tail": int(r.tail)}


def jobs() -> list[Job]:
    """Every run of the checks. None is on one of the twenty-four lists."""
    return [*(("random", x) for x in WILD), *(("served", x) for x in SPENT),
            *(("recorded", (s, i)) for s in MD.SESSIONS for i in range(len(DM.jobs_of(s))))]


DO = {"recorded": recorded, "served": served, "random": at_random,
      "count": material.count, "base": material.share_of_base}


def do(job: Job) -> tuple[Job, Any]:
    what, args = job
    return job, DO[what](*args)


def gate_loop(done: dict[Job, Outcome]) -> dict[str, Any]:
    by: dict[str, list[Outcome]] = {}
    for (what, _), x in done.items():
        by.setdefault(what, []).append(x)
    problems = [p for x in done.values() for p in x["problems"]]
    wilds = by["random"]
    refused = sum((x["refused"] for x in wilds), Counter())
    problems += [f"no change at random was refused as {kind}" for kind in KINDS_REFUSED
                 if not refused[kind]]
    for name, what in (("taken_out", "took a rule out"), ("several", "took several places"),
                       ("again", "drew a second notice"), ("failed", "met an ask that failed"),
                       ("capped", "went on past the notices the model hears"),
                       ("tail", "made an ask at the end of the arrivals")):
        if not sum(x[name] for x in wilds):
            problems.append(f"no run at random {what}, so that path was never run")
    if not all(x["edits"] for x in by["served"]):
        problems.append("checked_window made no edit on a base it was served on")
    return {"what": "the loop does what §3 says, on material already spent",
            "runs": {what: len(xs) for what, xs in by.items()},
            "notices": sum(x["notices"] for x in done.values()),
            "refused": dict(sorted(refused.items())),
            "taken_out": sum(x["taken_out"] for x in wilds),
            "several": sum(x["several"] for x in wilds),
            "failed_asks": sum(x["failed"] for x in wilds),
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------

def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    M.points(), M.traffic(), M.arrivals(), M.hidden()
    DM.ready(DM.new_policies())
    counting = [*(("count", (w,)) for w in plan.LISTS),
                *(("base", (w,)) for w in material.every_base())]
    with ER.pool() as workers:
        pending = workers.map_async(do, [*jobs(), *counting], chunksize=1)
        tests = run_suite() if suite else {"ran": False, "passes": None}
        g2 = gate_texts_and_request()
        done = dict(pending.get())
    some = [done.pop(("count", (w,))) for w in plan.LISTS]
    bases = [done.pop(("base", (w,))) for w in material.every_base()]
    g1, counts = gate_material(tests, some, bases)
    return Checks(g1, g2, gate_loop(done), plan.gate_signature(),
                  {**counts, "seconds": round(time.time() - t0, 1)})


def report(c: Checks) -> None:
    for name, g in (("GL-g1", c.g1), ("GL-g2", c.g2), ("GL-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        GL-g2: {c.g2['rules_read']} rules read back; the system prompt runs to "
          f"{c.g2['system_characters']} characters, and a first message to "
          f"{c.g2['first_message_characters']}")
    print(f"        GL-g3: runs {c.g3['runs']}, at {c.g3['notices']} notices; at random: "
          f"refused {c.g3['refused']}, {c.g3['several']} changes took several places, "
          f"{c.g3['taken_out']} took rules out, {c.g3['failed_asks']} asks failed")
    print(f"  GL-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
    print("\n  §1's counts:")
    for part in plan.COUNTED:
        for k in plan.COUNTED[part]:
            print(f"    {k}: {c.counts[part][k]}")
    print(f"    {c.counts['seconds']} s")
