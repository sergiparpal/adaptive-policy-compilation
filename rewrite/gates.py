"""
`RW-g1` to `RW-g4` of `PLAN_REWRITE.md` §7. All free: they build no client, make no
call and write nothing, and they print no figure of the lists but §1's counts.
`python3 -m rewrite.ask --dry-run` runs them. `sample.py`, `ask.py` and `score.py`
run them again before they write, and refuse on any failure.

- **RW-g1**, the material: the suite is green; the records and the lists give §7's
  digests; `checked`, played again, comes back with its published traffic; §1's
  counts come back.
- **RW-g2**, the texts and the request: the texts are §13's, read from the plan
  itself; every list shown, written for the model, reads back as itself, in eight
  conditions a rule at most; every message is laid out as §13's; the prompt holds no
  rule of the policy and no name of one but the queues'; the request is the loops'
  with this plan's budget; the model's path names no truth.
- **RW-g3**, the lists, on material already spent: `tree` gives §0's second table
  on the 27 bases and the 20 copies; the pick takes the best of three of the closed
  at-once answers, 18 times of 18; the hidden policy, handed in as an answer, is
  read whole; an answer of no use is classed as §0 says; a fresh rung 2 engine
  decides every one of those lists as it was read.
- **RW-g4**, the signature.

**No tree is fitted here to a decision on one of the twelve lists** (§5, rule B).
`jobs` is the whole list of what does run, and a test reads it. The runs that `RW-g1`
plays are handed on: the messages that are sampled, sent and scored are written from
them.
"""

from __future__ import annotations

import json
import re
import statistics
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable, NamedTuple

from corrections import prompts as cr_prompts
from drift.material import agreed
from edit import material as M
from edit import runs as ER
from edit.lists import QUEUE, Box, Rule, Rules, box_of, from_answer, ticket_of
from escalations import gates as esc_gates
from grown import gates as grown_gates
from grown import material as GM
from grown import plan as GP
from harness.domain import Case
from harness.dsl import Condition
from model_drift import gates as DG
from model_drift import texts as MX
from model_edit import material as MM
from model_edit import texts as T
from nested import gates as nested_gates
from reasoned_loop import plan as rl_plan

from . import lists, material, plan, texts

HERE = Path(__file__).resolve().parent
MODEL_PATH = (HERE / "material.py", HERE / "texts.py", HERE / "ask.py")
# The truth's names, whole, in a name or in a string: the closed plans' list, and
# what holds or reads the hidden policy in `edit/`, `drift/` and `grown/`.
TOLD = nested_gates.FORBIDDEN | {"hidden", "policy", "policy_of", "labels", "agreed",
                                 "traffic", "copy", "copies", "own", "recall"}
RARE = (GM.RAREST, GM.KEYWORD)
COPIES = 20                        # `PLAN_MODEL_EDIT.md`'s, with six damages


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    runs: dict[material.Key, material.Run]       # the plan's 48 and the smoke run's 4
    counts: dict[str, str]                       # §1's table, list by list
    seconds: float = 0.0

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        return {name: {"passes": g["passes"], "problems": g["problems"][:12]}
                for name, g in (("RW-g1", self.g1), ("RW-g2", self.g2), ("RW-g3", self.g3))}


def result(what: str, problems: list[str], **more: Any) -> dict[str, Any]:
    return {"what": what, **more, "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# What the workers do
# ---------------------------------------------------------------------------

def engine_agrees(rules: Rules) -> bool:
    d = M.points().decide(rules)
    return ER.in_engine(rules) == (tuple(d.by_queue), d.conflict, d.unmatched)


@lru_cache(maxsize=None)
def closed_answers(who: str) -> tuple[dict[str, Any], ...]:
    """A closed plan's at-once answers with all its loop's labels, in the order they
    were asked."""
    loop, run = who.split("/")
    rows = json.loads(Path(f"results_{loop}/atonce_{run}.json").read_text())["rows"]
    most = max(r["checkpoint"] for r in rows)
    return tuple(r["payload"] for r in rows if r["valid"] and r["checkpoint"] == most)


def a_run(who: str, draw: int) -> dict[str, Any]:
    """Both arms' runs of a list under a draw, as their asks will find them; and on
    the lists that have closed answers, whether each arm's log picks the best."""
    runs = {arm: material.run(arm, who, draw) for arm in plan.WRITTEN}
    out: dict[str, Any] = {
        "runs": runs, "counts": {arm: material.counted(r) for arm, r in runs.items()},
        "traffic": GM.right(runs["after"].heard.rules), "problems": []}
    if who not in plan.CLOSED:
        return out
    answers = [lists.read(p) for p in closed_answers(who)]
    good = [GM.right(a.rules) for a in answers]
    out["closed"] = GM.row([x / M.traffic().total for x in good])
    out["best"] = {arm: lists.picked([lists.by_the_log(r.heard.log, a.rules) for a in answers])
                   == lists.picked(good) for arm, r in runs.items()}
    for a, p in zip(answers, closed_answers(who)):
        if a.why or a.rules != from_answer(p["rules"], M.points().space)[0]:
            out["problems"].append(f"{who}: a closed answer is read otherwise than its plan did")
        elif not engine_agrees(a.rules):
            out["problems"].append(f"{who}: a fresh engine decides a closed answer otherwise")
    return out


class Left(NamedTuple):
    """What a list decides right, for §0's second table."""
    traffic: int
    space: int
    rare: int
    rules: int


def left_by(rules: Rules) -> Left:
    t, by_queue = M.traffic(), M.points().decide(rules).by_queue
    good = agreed(by_queue, M.hidden().truth)
    return Left(t.of(good), good.bit_count(), t.of(good & rare_points()), len(rules))


def rare_points() -> int:
    truth = M.hidden().truth
    return truth[QUEUE[RARE[0]]] | truth[QUEUE[RARE[1]]]


def rehearsed(group: str, i: int) -> dict[str, Any]:
    """`checked` and `tree` on one of the rehearsal's bases, or one of its copies."""
    if group == "grown":
        who = plan.SPENT[i]
        if who in plan.LISTS:
            raise ValueError(f"{who} is one of the plan's: no tree is fitted on it here")
        rules, channel = GM.grown(who), GM.heard_by(GM.draws_of(who)[1])
    else:
        job = MM.jobs_of("tens_project")[i]
        who, rules, channel = job.who, job.rules, job.channel
    heard = material.repaired(rules, channel)
    tree, _ = lists.tree_of(heard.rules, heard.told)
    return {"checked": left_by(heard.rules), "tree": left_by(tree),
            "problems": [f"{who}: a fresh engine decides {name}'s list otherwise"
                         for name, x in (("checked", heard.rules), ("tree", tree))
                         if not engine_agrees(x)]}


Job = tuple[str, tuple[Any, ...]]
DO = {"run": a_run, "rehearsed": rehearsed}


def jobs() -> list[Job]:
    """Every run of the checks. A tree is fitted in `rehearsed` alone."""
    return [*(("run", x) for x in (*plan.SMOKE, *material.places())),
            *(("rehearsed", ("grown", i)) for i in range(len(plan.SPENT))),
            *(("rehearsed", ("copies", i)) for i in range(COPIES))]


def do(job: Job) -> tuple[Job, dict[str, Any]]:
    what, args = job
    return job, DO[what](*args)


# ---------------------------------------------------------------------------
# RW-g1: the material
# ---------------------------------------------------------------------------

def digests() -> dict[str, str]:
    got = GM.digests()
    return {name: got[name] for name in plan.DIGESTS}


def published() -> dict[tuple[str, int], int]:
    """`checked`'s traffic on the twenty-four runs, from `PLAN_GROWN.md`'s record."""
    rec = json.loads(GP.SCORE_PATH.read_text())
    if rec["total"] != M.traffic().total:
        raise ValueError(f"{GP.SCORE_PATH} counts the traffic in other units")
    return {(r["who"], r["draw"]): r["stands"]["traffic"] for r in rec["runs"]["grown"]["checked"]}


def counted(done: dict[Job, dict[str, Any]]) -> dict[str, str]:
    """§1's table, as the plan prints it."""
    out = {}
    for who in plan.LISTS:
        ks = GM.draws_of(who)
        two = lambda arm, what: [done["run", (who, k)]["counts"][arm][what] for k in ks]
        row = lambda xs, form="d": " · ".join(format(x, form) for x in xs)
        out[who] = " | ".join([
            str(two("again", "rules")[0]), " · ".join(f"r{k}" for k in ks),
            row(two("again", "tickets")), row(two("after", "rules")), row(two("after", "tickets")),
            row(two("again", "characters"), ","), row(two("after", "characters"), ",")])
    return out


def gate_material(tests: dict[str, Any], done: dict[Job, dict[str, Any]],
                  ) -> tuple[dict[str, Any], dict[str, str]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    got, was, counts = digests(), published(), counted(done)
    problems += [f"the {name} give {got[name]}, not §7's" for name, want in plan.DIGESTS.items()
                 if got[name] != want]
    for (who, k) in material.places():
        x = done["run", (who, k)]
        if x["traffic"] != was.get((who, k)):
            problems.append(f"{who} r{k}: checked does not come back as published")
        for arm, still in (("again", x["counts"]["again"]["tickets"]), ("after", 0)):
            if x["counts"][arm]["still_disputed"] != still:
                problems.append(f"{who} r{k}: {arm}'s message holds both sections of §13")
    problems += [f"§1's {who}: {counts[who]}, not {want}" for who, want in plan.COUNTS.items()
                 if counts[who] != want]
    for who, k in plan.SMOKE:
        x = done["run", (who, k)]["counts"]
        if tuple(round(x[arm]["characters"] / 1000) for arm in plan.WRITTEN) != (
                plan.SMOKE_COUNTS[who]):
            problems.append(f"the smoke run's messages on {who} are not as long as §8 says")
    return result("the material is the one §1 and §7 counted, checked comes back as published, "
                  "and the suite is green", problems, digests=got, suite=tests), counts


# ---------------------------------------------------------------------------
# RW-g2: the texts and the request
# ---------------------------------------------------------------------------

def blocks(path: Path = plan.PLAN) -> list[str]:
    """§13's three blocks: the system prompt, `again`'s message, `after`'s section."""
    return DG.blocks(path)


def unwrapped(block: str) -> str:
    """A block with the lines §13 broke to fit the page put together again."""
    return re.sub(r"\n {3,}", " ", block)


def example() -> tuple[str, str]:
    """§13's message and section, by the package's titles and the closed line
    builders, with §13's values."""
    rule = Rule(box_of([Condition("severity", "eq", 2),
                        Condition("customer_tier", "eq", "business"),
                        Condition("product", "eq", "dashboard")]), "T2_TECHNICAL")
    ticket = lambda *xs: T.ticket(ticket_of(Case(*xs)))
    one = ticket(False, 3, "pro", "dashboard", "email", 2, True, "de")
    two = ticket(False, 4, "free", "mobile", "email", 1, False, "es")
    return ("\n".join([
        T.LISTED, MX.rule_line(0, T.written(rule, texts.NAMES), 17), "  R02: ...", "",
        texts.DISPUTED, T.notice_line(one, T.WENT.format("T2_TECHNICAL", "R40"), "T1_GENERAL"),
        "  ...", "", texts.CLOSE]),
        "\n".join([texts.SETTLED, T.kept_line(two, "SELF_SERVICE_DEFLECT"), "  ..."]))


def gate_texts() -> list[str]:
    found = blocks()
    if len(found) != 3:
        return [f"§13 holds {len(found)} blocks, not 3"]
    message, section = example()
    return [f"{what} is not §13's" for what, got, want in (
        ("the system prompt", texts.SYSTEM, found[0]),
        ("again's message", message, unwrapped(found[1])),
        ("after's section", section, unwrapped(found[2]))) if got != want]


FILLED = re.compile(r"^(  R\d\d+: |  \{)")


def skeleton(message: str) -> list[str]:
    """A message's lines that no rule and no ticket fills, in order."""
    return [line for line in message.split("\n") if not FILLED.match(line)]


LAYOUT = {"again": [T.LISTED, "", texts.DISPUTED, "", texts.CLOSE],
          "after": [T.LISTED, "", texts.SETTLED, "", texts.CLOSE]}


def as_payload(rules: Iterable[Rule]) -> dict[str, Any]:
    """A list as an answer would give it, each rule as the model is shown it."""
    return {"rules": [T.as_json(r, texts.NAMES) for r in rules]}


def gate_lists(runs: dict[material.Key, material.Run]) -> tuple[list[str], int, list[int]]:
    """Every list a message shows, read back as an answer; and every message's
    layout."""
    problems, n, sizes = [], 0, []
    for r in runs.values():
        rules, said = r.heard.rules, as_payload(r.heard.rules)
        n += len(rules)
        if any(len(x["conditions"]) > 8 for x in said["rules"]):
            problems.append(f"{r.name}: a rule takes more than eight conditions")
        back = lists.read(said)
        if back.rules != rules or back.refused:
            problems.append(f"{r.name}: the list shown does not read back as itself")
        message = material.message(r)
        sizes.append(len(message))
        if skeleton(message) != LAYOUT[r.arm]:
            problems.append(f"{r.name}: the message is not laid out as §13's")
    return problems, n, sizes


def gate_prompt() -> list[str]:
    """What the prompt must not hold: the hidden policy, by a rule or by a name."""
    said, pol = texts.system(), M.hidden()
    return ([f"the prompt names the policy's {n}" for n in pol.names
             if re.search(rf"\b{re.escape(n)}\b", said)]
            + ["the prompt holds a rule of the policy" for r in pol.rules
               if T.written(r, texts.NAMES) in said])


def gate_request() -> list[str]:
    from . import ask
    problems, msgs = [], texts.messages("x")
    for attempt in (0, 1):
        got = ask.request(plan.PROVIDER, plan.MODEL, rl_plan.PROTOCOL, msgs, attempt)
        theirs = cr_prompts.request(plan.PROVIDER, plan.MODEL, rl_plan.PROTOCOL, msgs, attempt)
        if {k for k in {*got, *theirs} if got.get(k) != theirs.get(k)} != {"max_tokens"}:
            problems.append("the request is not the at-once asks' but for the budget")
        want = {"model": "deepseek/deepseek-v4-flash", "temperature": 0, "max_tokens": 64000,
                "messages": msgs}
        problems += [f"the request's {k} is {got.get(k)!r}" for k, v in want.items()
                     if got.get(k) != v]
        body = got.get("extra_body", {})
        if body.get("reasoning") != {"effort": "high"}:
            problems.append(f"the request reasons with {body.get('reasoning')!r}")
        if body.get("provider") != {"order": ["deepinfra/fp8"], "allow_fallbacks": False}:
            problems.append(f"the request is pinned to {body.get('provider')!r}")
        if got.get("response_format") != (None if attempt else {"type": "json_object"}):
            problems.append("the request does not ask for JSON on the first attempt alone")
    return problems


def leaked(path: Path) -> list[str]:
    """The names of a truth a module uses, in its code or whole in a string (§5,
    rule D)."""
    return sorted((esc_gates.names_in(path) | nested_gates.literals_in(path)) & TOLD)


def gate_texts_and_request(runs: dict[material.Key, material.Run]) -> dict[str, Any]:
    more, n, sizes = gate_lists(runs)
    problems = gate_texts() + more + gate_prompt() + gate_request()
    problems += [f"{p.name} names a truth: {leaked(p)}" for p in MODEL_PATH if leaked(p)]
    return result("the texts are §13's, every list shown reads back, no text says the policy, "
                  "the request is the loops' with this plan's budget, and the model's path "
                  "names no truth", problems, rules_read=n,
                  system_characters=len(texts.system()),
                  message_characters=[min(sizes), max(sizes)])


# ---------------------------------------------------------------------------
# RW-g3: the lists, on material already spent
# ---------------------------------------------------------------------------

def table_row(xs: list[Left]) -> str:
    """A line of §0's second table."""
    whole = (M.traffic().total, M.points().n, M.traffic().of(rare_points()))
    cells = [GM.row(statistics.quantiles([x[i] / of for x in xs], n=4), 3)
             for i, of in enumerate(whole)]
    return " | ".join([*cells, GM.num(statistics.median(x.rules for x in xs), 1)])


def gate_tree(done: dict[Job, dict[str, Any]]) -> list[str]:
    problems = []
    for group, want in plan.REHEARSED_COUNTS.items():
        xs = [x for (what, args), x in done.items() if what == "rehearsed" and args[0] == group]
        for arm in ("checked", "tree"):
            if (got := table_row([x[arm] for x in xs])) != plan.REHEARSED[group, arm]:
                problems.append(f"{group} {arm}: {got}, not §0's {plan.REHEARSED[group, arm]}")
        pairs = [(x["tree"], x["checked"]) for x in xs]
        got = (sum(t.traffic > c.traffic for t, c in pairs),
               sum(t.space > c.space for t, c in pairs),
               sum(t.rare < c.rare for t, c in pairs), len(pairs))
        if got != want:
            problems.append(f"{group}: tree beside checked counts {got}, not §0's {want}")
    return problems


def gate_pick(done: dict[Job, dict[str, Any]]) -> tuple[list[str], int]:
    problems, best = [], 0
    for who, want in plan.CLOSED.items():
        for k in GM.draws_of(who):
            x = done["run", (who, k)]
            if x["closed"] != want:
                problems.append(f"{who}: the closed answers' shares are {x['closed']}, not §0's")
            for arm, won in x["best"].items():
                best += won
                if not won:
                    problems.append(f"{who} r{k}: {arm}'s log does not pick the best answer")
    return problems, best


NO_USE = {
    "an empty object": ({}, "stop"),
    "no list": ({"rules": "ninguna"}, "stop"),
    "an empty list": ({"rules": []}, "stop"),
    "no rule the engine takes": (
        {"rules": [{"conditions": [], "action": "T1_GENERAL"}, "R01", None]}, "stop"),
    "an operator the DSL refuses": (
        {"rules": [{"conditions": [{"attr": "severity", "op": "gt", "value": 2}],
                    "action": "T1_GENERAL"}]}, "stop"),
    "an operator that is a list": (
        {"rules": [{"conditions": [{"attr": "severity", "op": ["eq"], "value": 2}],
                    "action": "T1_GENERAL"}]}, "stop"),
    "a cut answer": ({"rules": [{"conditions": [{"attr": "severity", "op": "gte", "value": 1}],
                                 "action": "T1_GENERAL"}]}, "length")}


def gate_answers(told: Iterable[tuple[tuple[Box, str], ...]]) -> list[str]:
    """The hidden policy handed in as an answer, and the answers of no use."""
    from . import ask
    pol = M.hidden()
    got = lists.read(as_payload(pol.rules))
    problems = []
    if got.why or got.refused or GM.right(got.rules) != M.traffic().total:
        problems.append("the hidden policy, handed in as an answer, is not all right")
    if any(lists.with_rows(got.rules, t)[1] for t in told):
        problems.append("the hidden policy, handed in as an answer, gets a row")
    if not engine_agrees(got.rules):
        problems.append("a fresh engine decides the hidden policy's list otherwise")
    problems += [f"{what} is taken for an answer of use" for what, (payload, finish)
                 in NO_USE.items()
                 if ask.validity(None, payload, finish, plan.PROVIDER_NAME) is None]
    if ask.validity(None, NO_USE["a cut answer"][0], "stop", plan.PROVIDER_NAME) is not None:
        problems.append("an answer with one rule the engine takes is taken for one of no use")
    return problems


def gate_the_lists(done: dict[Job, dict[str, Any]],
                   runs: dict[material.Key, material.Run]) -> dict[str, Any]:
    picks, best = gate_pick(done)
    problems = [p for x in done.values() for p in x["problems"]] + gate_tree(done) + picks
    problems += gate_answers(r.heard.told for r in runs.values())
    return result("the tree, the pick and the answers are read as §3 says, on material already "
                  "spent", problems, trees=sum(what == "rehearsed" for what, _ in done),
                  best_picked=best)


# ---------------------------------------------------------------------------

def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    M.points(), M.traffic(), M.arrivals(), M.hidden(), lists.cases()
    with ER.pool() as workers:
        pending = workers.map_async(do, jobs(), chunksize=1)
        tests = grown_gates.run_suite() if suite else {"ran": False, "passes": None}
        done = dict(pending.get())
    runs = {(arm, *args): r for (what, args), x in done.items() if what == "run"
            for arm, r in x["runs"].items()}
    g1, counts = gate_material(tests, done)
    return Checks(g1, gate_texts_and_request(runs), gate_the_lists(done, runs),
                  plan.gate_signature(), runs, counts, round(time.time() - t0, 1))


def report(c: Checks) -> None:
    for name, g in (("RW-g1", c.g1), ("RW-g2", c.g2), ("RW-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        RW-g2: {c.g2['rules_read']} rules read back; the system prompt runs to "
          f"{c.g2['system_characters']} characters, and a message to "
          f"{c.g2['message_characters']}")
    print(f"        RW-g3: {c.g3['trees']} trees fitted on spent bases; the best closed answer "
          f"picked {c.g3['best_picked']} times")
    print(f"  RW-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
    print("\n  §1's counts:")
    for who, row in c.counts.items():
        print(f"    {who}: {row}")
    print(f"    {c.seconds} s")
