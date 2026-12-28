"""
`MD-g1` to `MD-g4` of `PLAN_MODEL_DRIFT.md` §7. All free: they build no client, make
no call and write nothing, and they print no figure of the new policies but §1's
counts. `python3 -m model_drift.run --dry-run` runs them; `run.py` runs them again
before each paid command, and refuses on any failure.

- **MD-g1**, the material: the suite is green; the policies, their bases, changes
  and misreadings give §7's digests; each policy is decided exactly by its own
  list, and every changed or misread list decides every point; none is a policy an
  earlier plan drew; §1's counts come back; under `PLAN_DRIFT.md`'s seeds the same
  code draws that plan's.
- **MD-g2**, the texts and the request: the texts are §13's, read from the plan
  itself, and the two arms differ in what it marks and nowhere else; every rule of
  every list a run starts from reads back as the same region; no message holds a
  real queue name or the group a run is of; the request is the loops'; the model's
  path names no truth.
- **MD-g3**, the loop, on policies already spent: `PLAN_MODEL_EDIT.md`'s recorded
  answers give its recorded lists; `checked_window`'s and `window`'s own choices
  give theirs; the one change that undoes the policy's leaves a right list exact;
  changes at random bring up every refusal, and leave nothing of what must hold
  broken; a fresh rung 2 engine decides every last list as the loop read it.
- **MD-g4**, the signature.

**No arm runs here on any of the twenty new policies** (§5, rule B). `jobs` is the
whole list of what does run, and a test reads it.
"""

from __future__ import annotations

import json
import random
import re
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

from corrections import ask as cr_ask
from corrections import prompts as cr_prompts
from drift import loop as drift_loop
from drift import plan as DP
from drift import runs as DR
from edit import gates as edit_gates
from edit import material as M
from edit import runs as ER
from edit.lists import WHOLE, Rule, queue_at
from escalations import gates as esc_gates
from harness.domain import ACTIONS
from model_edit import gates as MG
from model_edit import loop as ML
from model_edit import material as MM
from model_edit import plan as MP
from model_edit import texts as T
from nested import gates as nested_gates
from reasoned_loop import plan as rl_plan
from reuse.gates import run_suite

from . import loop, material, plan, texts

HERE = Path(__file__).resolve().parent
MODEL_PATH = (HERE / "texts.py", HERE / "loop.py")
TOLD = {"truth", "changed", "misread", "misreading", "group", "right", "damaged"}

SPENT = tuple(f"edit/{i}" for i in range(DP.POLICIES))       # PLAN_DRIFT.md's rehearsal
SERVED = SPENT[:10]
ONE_A_KIND = SPENT[:5]                                          # KINDS[i % 5]
SERVED_ARMS = {"logged": "checked_window", "plain": "window"}
WILD = tuple((w, g, arm) for w in SPENT[12:15] for g in plan.GROUPS for arm in plan.ARMS)
KINDS_REFUSED = ("invalid", "unknown", "breaks", "nothing", "silent")
TICKET = "{<ticket>}"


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
                for name, g in (("MD-g1", self.g1), ("MD-g2", self.g2), ("MD-g3", self.g3))}


# ---------------------------------------------------------------------------
# MD-g1: the material
# ---------------------------------------------------------------------------

def gate_material(tests: dict[str, Any], drifts: Sequence[dict[str, list[Any]]],
                  ) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    got = material.digests()
    problems += [f"the {name} give {got[name]}, not §7's" for name, want in plan.DIGESTS.items()
                 if got[name] != want]
    spent, seen = material.other_policies(), set()
    for w in material.new_policies():
        d = material.drawn(w)
        if ER.in_engine(d.policy.rules) != (d.policy.truth, 0, 0):
            problems.append(f"policy {w}: its own list does not decide it")
        for what, way in (("changed", d.change), ("misread", d.misreading)):
            if ER.in_engine(way.rules) != (material.truth_of(way.rules), 0, 0):
                problems.append(f"policy {w}: the {what} list leaves a point undecided")
        problems += [f"policy {w} is one of {whose}'s" for whose, them in spent.items()
                     if d.policy.rules in them]
        if d.policy.rules in seen:
            problems.append(f"policy {w} was drawn twice")
        seen.add(d.policy.rules)
    counts = material.counted()
    problems += [f"§1's {k}: {counts[k]}, not {plan.COUNTED[k]}"
                 for k in plan.COUNTED if counts[k] != plan.COUNTED[k]]
    theirs = material.drifts_digests(drifts)
    problems += [f"under PLAN_DRIFT.md's seeds, the {name} are not that plan's"
                 for name in plan.DIGESTS if theirs[name] != DP.DIGESTS[name]]
    return {"what": "the material is the one §1 and §7 counted, and the suite is green",
            "digests": got, "suite": tests, "problems": problems,
            "passes": not problems}, counts


# ---------------------------------------------------------------------------
# MD-g2: the texts, the names, the request
# ---------------------------------------------------------------------------

def blocks(path: Path = plan.PLAN) -> list[str]:
    """§13's three blocks: the system prompt with its marks, the first message, the
    second."""
    text = path.read_text()
    return re.findall(r"```\n(.*?)\n```", text[text.index("## 13. The texts"):], re.S)


def of_arm(block: str, logged: bool) -> str:
    """§13's system prompt for an arm: `logged`'s without the marks, `plain`'s
    without the marked paragraphs, nor the blank line before one that had it."""
    if logged:
        return re.sub(r"\[/?REGISTRO\]\n", "", block)
    return re.sub(r"(?:(?<=\n)\n)?\[REGISTRO\]\n.*?\[/REGISTRO\]\n", "", block, flags=re.S)


def example_first() -> str:
    """§13's first message, by the package's line builders with §13's values."""
    rule = Rule(tuple(1 << 2 if a == "customer_tier" else
                      sum(1 << n for n in range(3, 21)) if a == "prior_tickets_30d" else w
                      for a, w in zip(T.ATTRIBUTES, WHOLE)), ACTIONS[2])
    news = [(87, T.WENT.format("COLA_3", "R12"), "COLA_5"), (31, T.UNMATCHED, "COLA_2"),
            (0, T.CLASH.format(T.joined(["R03", "R07"])), "COLA_2")]
    return "\n".join([
        T.LISTED, texts.rule_line(0, T.written(rule, T.BLANK), 41), "  ...", "",
        T.EARLIER, texts.aged(212, T.kept_line(TICKET, "COLA_5")), "  ...", "",
        T.NEW, *(texts.aged(ago, T.notice_line(TICKET, what, name)) for ago, what, name in news),
        "", T.FIRST_CLOSE])


def example_second() -> str:
    return "\n".join([
        T.made([1]), "", T.REFUSED, T.refused_line(2, T.why("nothing")),
        T.refused_line(3, texts.SILENTLY.format(47, 6)), "", T.LISTED, "  ...", "", T.STILL,
        "  ...", "", T.AGAIN_CLOSE])


FILLED = re.compile(r"^(  R\d\d: |  \(hace \d+\) |  - el cambio |    \{|  \.\.\.$)")


def skeleton(message: str) -> list[str]:
    """A message's lines that no list, ticket or answer fills, in order."""
    return [line for line in message.split("\n") if not FILLED.match(line)]


def gate_texts() -> list[str]:
    found = blocks()
    if len(found) != 3:
        return [f"§13 holds {len(found)} blocks, not 3"]
    system, first, second = found
    problems = []
    system = system.replace("{domains}", json.dumps(T.DOMAINS)).replace(
        "{queues}", json.dumps([texts.NAMES[q] for q in ACTIONS]))
    for logged in (True, False):
        if texts.system(texts.NAMES, logged) != of_arm(system, logged):
            problems.append(f"the system prompt with{'' if logged else 'out'} the log is not §13's")
    if example_first() != first:
        problems.append("the first message's lines are not §13's")
    if example_second() != second:
        problems.append("the second message's lines are not §13's")
    return problems


def a_message(f: material.Field, logged: bool) -> dict[str, str]:
    """The three texts a run on this list would send, with the first notices the
    untouched list draws, or none where it draws none."""
    pts = M.points()
    d = pts.decide(f.rules)
    heard = [(j, t, f.channel.says[j]) for j, t in enumerate(f.channel.arrivals)
             if f.channel.notice(j, queue_at(d, pts.mask(t)))][:12]
    silent = list(range(len(f.rules))) if logged else None
    shape, now = (f.rules, d, pts.mask), plan.N - 1
    return {"system": texts.system(texts.NAMES, logged),
            "first": texts.first(*shape, heard[:2], heard[2:], texts.NAMES, now, silent),
            "alone": texts.first(*shape, [], heard[2:], texts.NAMES, now, silent),
            "again": texts.again(*shape, [1], [(2, T.why("nothing"))], heard[2:], texts.NAMES,
                                 now, silent)}


COUNT = re.compile(r"^(  R\d\d: .*) \[\d+\]$", re.M)


def gate_lists() -> tuple[list[str], int]:
    """Every list a run starts from: its rules read back, and what is written of it."""
    problems, read = [], 0
    if len(blocks()) != 3:
        return ["§13 does not hold its three blocks"], 0
    _, first, second = blocks()
    alone = skeleton(first)
    at = alone.index(T.EARLIER)
    alone = alone[:at] + alone[at + 2:]
    fields = [material.field(w, g) for w in (plan.SMOKE_POLICY, *material.new_policies())
              for g in plan.GROUPS]
    for f in fields:
        for r in f.rules:
            read += 1
            try:
                back = T.read_rule(T.as_json(r, texts.NAMES), texts.NAMES)
            except T.Invalid as exc:
                problems.append(f"{f.group} {f.who}: a rule does not read back: {exc}")
                continue
            if back != r:
                problems.append(f"{f.group} {f.who}: a rule reads back as another region")
        logged, plain = a_message(f, True), a_message(f, False)
        for name, want in (("first", skeleton(first)), ("alone", alone),
                           ("again", skeleton(second))):
            if skeleton(plain[name]) != want:
                problems.append(f"{f.group} {f.who}: a message is not laid out as §13's")
            if COUNT.sub(r"\1", logged[name]) != plain[name] or logged[name] == plain[name]:
                problems.append(f"{f.group} {f.who}: the arms' messages differ in more than the "
                                "counts, or in nothing")
        whole = "\n".join([*logged.values(), *plain.values()])
        real = [q for q in ACTIONS if q in whole]
        if real:
            problems.append(f"{f.group} {f.who}: the texts name {real[:2]}")
        said = [g for g in plan.GROUPS if re.search(rf"\b{g}\b", whole)]
        if said:
            problems.append(f"{f.group} {f.who}: the texts say {said}")
    return problems, read


def gate_request() -> list[str]:
    from . import run
    problems: list[str] = []
    msgs = T.messages(texts.system(texts.NAMES, True), "x")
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
    """The names of a truth, of the change or of the misreading a module uses, and
    of a group, in its code or whole in a string (§5, rule D)."""
    names = esc_gates.names_in(path) | nested_gates.literals_in(path)
    return sorted((names & TOLD) | set(edit_gates.names_leaked(path)))


def gate_texts_and_request() -> dict[str, Any]:
    problems = gate_texts()
    more, read = gate_lists()
    problems += more + gate_request()
    problems += [f"{p.name} names a truth: {leaked(p)}" for p in MODEL_PATH if leaked(p)]
    return {"what": "the texts are §13's, every rule reads back, no text says a real name or a "
                    "group, the request is the loops', and the model's path names no truth",
            "rules_read": read,
            "system_characters": {arm: len(texts.system(texts.NAMES, arm == "logged"))
                                  for arm in plan.ARMS},
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# MD-g3: the loop, served by stand-ins on policies already spent
# ---------------------------------------------------------------------------

Job = tuple[str, tuple[Any, ...]]
Outcome = dict[str, Any]


def outcome(r: loop.Run, problems: list[str]) -> Outcome:
    """What a run leaves to be counted, small enough to come back from a worker."""
    changes = [c for a in r.asks for rd in a.rounds for c in rd.changes]
    heard = Counter(t for _, t, _ in r.notices)
    return {"problems": problems, "runs": 1, "notices": len(r.notices),
            "refused": Counter(c.kind for c in changes if not c.made),
            "made": sum(c.made for c in changes),
            "failed": sum(rd.failed for a in r.asks for rd in a.rounds),
            "again": sum(n > 1 for n in heard.values()), "rows": len(r.rows)}


def holds(r: loop.Run, window: int | None = plan.WINDOW) -> list[str]:
    """What must hold at the end of any run."""
    pts, problems = M.points(), []
    if ER.in_engine(r.rules) != (tuple(r.decided.by_queue), r.decided.conflict,
                                 r.decided.unmatched):
        problems.append("a fresh engine decides the last list otherwise")
    if pts.decide(r.rules) != r.decided:
        problems.append("the last list is not decided as the loop read it")
    since = 0 if window is None else plan.N - window
    last = {t: q for j, t, q in sorted([*r.notices, *(x[:3] for x in r.rows)]) if j >= since}
    if any(queue_at(r.decided, pts.mask(t)) != q for t, q in last.items()):
        problems.append("a notice still remembered ends decided otherwise than it says")
    return problems


def recorded(session: str, i: int) -> Outcome:
    """One of `PLAN_MODEL_EDIT.md`'s runs, from its recorded answers: never
    forgetting, with no log and stopped at that plan's notices."""
    job = MM.jobs_of(session)[i]
    rec = json.loads(MP.session_path(session).read_text())["runs"][i]
    said = {(a["idx"], rd["round"]): rd for a in rec["asks"] for rd in a["rounds"]}

    def answer(idx: int, round_: int, messages: Any, s: loop.State) -> Any:
        rd = said.get((idx, round_))
        if rd is None:
            return {}
        if rd["failed"]:
            raise ML.Failed("recorded as failed")
        return rd["answer"]["payload"]

    r = loop.play(M.points(), job.rules, job.channel, answer, T.NAMES[job.names], False,
                  size=job.size, most=job.most, window=None)
    out = holds(r, None)
    if r.as_dict()["final_sha"] != rec["final_sha"]:
        out.append("its last list is not the recorded one")
    if [[rd.list_sha for rd in a.rounds] for a in r.asks] != [
            [rd["list_sha"] for rd in a["rounds"]] for a in rec["asks"]]:
        out.append("the lists it went through are not the recorded ones")
    return outcome(r, [f"{session} {job.who}: {p}" for p in out])


def served(who: str, group: str, arm: str) -> Outcome:
    """`PLAN_DRIFT.md`'s own choice at each notice, one notice at a time."""
    f, pts, how = material.field(who, group), M.points(), DR.HOW[SERVED_ARMS[arm]]
    theirs, did = drift_loop.Play(pts, f.rules, how), {}
    for j in range(plan.N):
        before, n = theirs.here.rules, len(theirs.steps)
        theirs.arrival(j, f.channel)
        if len(theirs.steps) > n:
            did[j] = before, theirs.here.rules, theirs.steps[-1].did

    def answer(idx: int, round_: int, messages: Any, s: loop.State) -> Any:
        before, after, what = did[s.now]
        if round_ or what != "edit":
            return {"changes": []}
        i, at, rule = MG.as_change(before, after)
        rest = [n for n in range(len(before)) if n != i]
        above = None if i == at or at == len(rest) else T.identifier(rest[at])
        if above is None and i != at:                     # moved to the end of the list
            raise AssertionError("no edit moves a rule below the last")
        return {"changes": [{"rule": T.as_json(rule, texts.NAMES),
                             "replaces": T.identifier(i), "before": above}]}

    r = loop.play(pts, f.rules, f.channel, answer, texts.NAMES, arm == "logged", size=1,
                  most=plan.N)
    out = holds(r)
    if r.rules != theirs.here.rules:
        out.append(f"served {SERVED_ARMS[arm]}, it does not end with that arm's list")
    if r.served != theirs.served:
        out.append(f"served {SERVED_ARMS[arm]}, it serves some arrival otherwise")
    return outcome(r, [f"{arm} {group} {who}: {p}" for p in out])


def undoing(who: material.Who) -> loop.Answer:
    """The one change that makes the policy's own list the changed one, whenever it
    is asked and the rule it touches still stands."""
    was, now = material.the_change(who)
    order = material.drawn(who).change.rules

    def answer(idx: int, round_: int, messages: Any, s: loop.State) -> Any:
        if was not in s.rules:
            return {"changes": []}
        above = None
        if now == was:
            above = T.identifier(s.rules.index(order[order.index(was) + 1]))
        return {"changes": [{"rule": None if now is None else T.as_json(now, texts.NAMES),
                             "replaces": T.identifier(s.rules.index(was)), "before": above}]}
    return answer


def undone(who: str, arm: str) -> Outcome:
    f = material.field(who, "right")
    r = loop.play(M.points(), f.rules, f.channel, undoing(who), texts.NAMES, arm == "logged")
    out = holds(r)
    if r.decided.by_queue != f.truth:
        out.append("handed the change that undoes the policy's, it does not end exact")
    return outcome(r, [f"{arm} {who}, {material.kind_of(who)}: {p}" for p in out])


def wild(seed: str) -> loop.Answer:
    """`model_edit/gates.py`'s changes at random, some of them broken in every way §3
    refuses, and among them some that take a rule out."""
    theirs, rng = MG.wild(seed, texts.NAMES), random.Random(seed + "/out")

    def answer(idx: int, round_: int, messages: Any, s: loop.State) -> Any:
        got = theirs(idx, round_, messages, ML.State(
            s.rules, s.decided, {}, [(t, q) for _, t, q in s.waiting]))
        if not isinstance(got.get("changes"), list):
            return got
        out = list(got["changes"])
        for _ in range(rng.choice((0, 1, 2))):
            x = rng.choice([None, "R00", *(T.identifier(i) for i in range(len(s.rules)))])
            out.insert(rng.randrange(len(out) + 1), {"rule": None, "replaces": x})
        for _, t, _ in s.waiting:          # the rule that decided a waiting ticket, taken out
            by = next((i for i, u in enumerate(s.decided.unbeaten)
                       if u & M.points().mask(t)), None)
            if by is not None and rng.random() < 0.15:
                out.insert(0, {"rule": None, "replaces": T.identifier(by), "before": "R77"})
        return {"changes": out}
    return answer


def at_random(who: str, group: str, arm: str) -> Outcome:
    """In `damaged` the model hears every notice: random changes would spend the 120
    before the policy changes, and no ticket would be asked about twice."""
    f, taken = material.field(who, group), 0
    ask = wild(f"MD-g3/wild/{who}/{group}/{arm}")
    said: dict[tuple[int, int], Any] = {}

    def answer(idx: int, round_: int, messages: Any, s: loop.State) -> Any:
        said[idx, round_] = got = ask(idx, round_, messages, s)
        return got

    r = loop.play(M.points(), f.rules, f.channel, answer, texts.NAMES, arm == "logged",
                  most=plan.N if group == "damaged" else plan.NOTICES)
    for a in r.asks:
        for rd in a.rounds:
            if not rd.failed:
                taken += sum(c.made and texts.takes_out(said[a.idx, rd.round]["changes"][c.n - 1])
                             for c in rd.changes)
    return {**outcome(r, [f"random, {arm} {group} {who}: {p}" for p in holds(r)]),
            "taken_out": taken, "capped": sum(why == "cap" for *_, why in r.rows)}


def jobs() -> list[Job]:
    """Every run of the checks. None is on one of the twenty new policies."""
    return [*(("random", x) for x in WILD),
            *(("served", (w, g, arm)) for w in SERVED for g in plan.GROUPS for arm in plan.ARMS),
            *(("undone", (w, arm)) for w in ONE_A_KIND for arm in plan.ARMS),
            *(("recorded", (s, i)) for s in MP.SESSIONS for i in range(MP.BASES))]


DO = {"recorded": recorded, "served": served, "undone": undone, "random": at_random,
      "drifts": material.as_drift_drew}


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
    for name, what in (("taken_out", "took a rule out"), ("again", "drew a second notice"),
                       ("failed", "met an ask that failed"),
                       ("capped", "went on past the notices the model hears")):
        if not sum(x[name] for x in wilds):
            problems.append(f"no run at random {what}, so that path was never run")
    return {"what": "the loop does what §3 says, on policies already spent",
            "runs": {what: len(xs) for what, xs in by.items()},
            "notices": sum(x["notices"] for x in done.values()),
            "refused": dict(sorted(refused.items())),
            "taken_out": sum(x["taken_out"] for x in wilds),
            "second_notices": sum(x["again"] for x in wilds),
            "failed_asks": sum(x["failed"] for x in wilds),
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------

def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    material.ready([*material.new_policies(), *SPENT])
    todo = [*jobs(), *(("drifts", (i,)) for i in range(DP.POLICIES))]
    with ER.pool() as workers:
        pending = workers.map_async(do, todo, chunksize=1)
        tests = run_suite() if suite else {"ran": False, "passes": None}
        g2 = gate_texts_and_request()
        done = dict(pending.get())
    drifts = [done.pop(("drifts", (i,))) for i in range(DP.POLICIES)]
    g1, counts = gate_material(tests, drifts)
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(g1, g2, gate_loop(done), plan.gate_signature(), counts)


def report(c: Checks) -> None:
    for name, g in (("MD-g1", c.g1), ("MD-g2", c.g2), ("MD-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        MD-g2: {c.g2['rules_read']} rules read back; the system prompts run to "
          f"{c.g2['system_characters']} characters")
    print(f"        MD-g3: runs {c.g3['runs']}, at {c.g3['notices']} notices; at random: "
          f"refused {c.g3['refused']}, {c.g3['taken_out']} rules taken out, "
          f"{c.g3['second_notices']} tickets noticed again, {c.g3['failed_asks']} asks failed")
    print(f"  MD-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
    t = c.counts["table"]
    print("\n  §1's counts (wrong by traffic, quartiles | least · most | over the space, "
          "quartiles | wrong arrivals, median | tickets noticed, least · median · most):")
    for g in plan.GROUPS:
        print(f"    {g:<8} {t[g]}")
    for k in plan.COUNTED:
        if k != "table":
            print(f"    {k.replace('_', ' ')}: {c.counts[k]}")
    print(f"    {c.counts['seconds']} s")
