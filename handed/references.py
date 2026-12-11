"""
The references of `PLAN_HANDED.md` (§5.6) and §0's figures, recomputed. Free.
Stage A writes them, `HD-g1` and `HD-g2` hold §0's figures to `plan.DECLARED`,
and `HD-g3` runs the transcriber and the copier through the loop.

WHAT IT READS. The truth of the space and of the arrivals, through
`manual/instrument.py`; the hidden policy's text, through
`reasoned_loop/references.py`'s first match; `PLAN_MANUAL.md`'s and
`PLAN_FAMILY.md`'s compile records; `PLAN_QUEUE_ALONE.md`'s two passes;
`PLAN_PLACEMENT.md`'s three v1c records; and `PLAN_CHANNEL.md`'s draws. **No
answer this plan buys**, and nothing here is on the proposer's path.

THE SIDES. A draft is placed above a listed rule when, on the points the two
share, the policy names the draft's queue at more of them than the listed
rule's; otherwise below, ties included (§0's figure 4). The transcriber places
its drafts so, and figure 4's drafts are placed so, the sides installed in the
order v1c's list gives them, `placement.protocol.listing_of`'s `kept`.

THE TRANSCRIBER (§5.6) is `reasoned_loop/references.py`'s, which drafts the
hidden rule that governs the ticket by first match, with its placement replaced
by the sides above: that class places by the text's order, through the regions
of rules born of the text, and a seed rule is not one. It runs through
`placement.loop.run_loop` from the seed, under v1c's escalation.

THE COPIER (`HD-g3`) writes, at every escalation, the rule of the base that
decided the ticket, its own queue, and places it below every listed rule. It
changes no decision of the gap.
"""

from __future__ import annotations

import collections
import json
from functools import lru_cache
from pathlib import Path
from typing import Any, Sequence

from harness.domain import DOMAINS, Case
from harness.dsl import Condition

from manual import compile as C
from manual import instrument as MI
from placement import plan as pl_plan
from placement import protocol as pl_protocol
from queue_alone import prompts as qa_prompts
from reasoned_loop import protocol as p
from reasoned_loop import references as rl_refs
from rung2.engine2 import EDGE_OK, PriorityEngine, Rule2, Space

from . import plan, protocol, seed

QA_PASSES = (Path("results_queue_alone/ask_pass1.json"),
             Path("results_queue_alone/ask_pass2.json"))
COMPILE_RECORDS = {"manual": Path("results_manual/compile_session.json"),
                   "family": Path("results_family/ask_compile.json")}
MODELS = ("deepseek", "hy3")


# ---------------------------------------------------------------------------
# The surfaces
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def space() -> Space:
    return MI.space()


@lru_cache(maxsize=1)
def truth() -> dict[str, int]:
    return MI.space_truth()


@lru_cache(maxsize=1)
def corpus() -> tuple:
    return MI.corpus()


@lru_cache(maxsize=1)
def labels() -> tuple[str, ...]:
    return MI.corpus_truth()


@lru_cache(maxsize=1)
def regions() -> dict[str, dict[str, Any]]:
    return MI.hidden_regions()


def everything() -> int:
    return (1 << space().n) - 1


def mask_of(conditions: Sequence[tuple[str, str, Any]]) -> int:
    return space().extension([Condition(a, o, v) for a, o, v in conditions])


@lru_cache(maxsize=1)
def seed_masks() -> tuple[int, int]:
    """`(K, G)`: the points the seed decides right, and the rest."""
    right = MI.right_mask(seed.engine(space()))
    return right, everything() & ~right


def repair_and_harm(engine: PriorityEngine) -> tuple[int, int, int]:
    """`(right, repaired, harmed)` points of a base: the points it decides right,
    those of `G` among them, and those of `K` it does not."""
    k, g = seed_masks()
    right = MI.right_mask(engine)
    return right.bit_count(), (right & g).bit_count(), (k & ~right).bit_count()


def wrong_arrivals(engine: PriorityEngine) -> dict[str, list[int]]:
    """The arrivals a base, read whole, decides wrong, leaves in conflict and
    leaves at an impasse."""
    out = {"wrong": [], "conflict": [], "impasse": []}
    for i, (case, y) in enumerate(zip(corpus(), labels())):
        outcome, winner, _ = engine.decide(case)
        if outcome == "CONFLICT":
            out["conflict"].append(i)
        elif outcome == "IMPASSE":
            out["impasse"].append(i)
        elif winner.action != y:
            out["wrong"].append(i)
    return out


def reported(wrong: Sequence[int], stream: str, n: int | None = None) -> list[int]:
    """The wrong arrivals the channel reports under a stream's draws, among the
    first `n`."""
    d = plan.draws(stream)
    return [i for i in wrong if (n is None or i < n) and plan.reportable(plan.COVERAGE, d[i])]


# ---------------------------------------------------------------------------
# Figure 1: every valid compile, by what it loses
# ---------------------------------------------------------------------------

def compile_rows() -> list[dict[str, Any]]:
    """Every valid compile of the two closed records, as `(record, model, k)`
    with its level and payload: `PLAN_MANUAL.md`'s named by its position."""
    out = []
    for name, path in COMPILE_RECORDS.items():
        for r in json.loads(path.read_text())["rows"]:
            if not r.get("valid"):
                continue
            model = r.get("model", "deepseek") if name == "family" else "deepseek"
            k = r["k"] if name == "family" else r["position"]
            out.append({"record": name, "model": model, "k": k, "level": r["level"],
                        "payload": r["payload"]})
    order = {n: i for i, n in enumerate(COMPILE_RECORDS)}
    out.sort(key=lambda x: (x["level"], order[x["record"]], MODELS.index(x["model"]), x["k"]))
    return out


def read_compile(payload: Any) -> dict[str, Any]:
    raw, why = C.rules_of(payload)
    inst = C.install(raw, space())
    right = MI.right_mask(inst.engine)
    lost = {}
    for rid, reg in regions().items():
        missed = (reg["mask"] & ~right).bit_count()
        if missed:
            lost[rid] = missed
    arr = wrong_arrivals(inst.engine)
    n_wrong = len(arr["wrong"])
    return {"answered": len(raw), "rules": len(inst.rules), "space": right.bit_count(),
            "arrivals": [plan.N - n_wrong - len(arr["conflict"]) - len(arr["impasse"]),
                         n_wrong, len(arr["conflict"]), len(arr["impasse"])],
            "reported": [len(reported(arr["wrong"], s)) for s in ("r1", "r2", "r3")],
            "lost": lost}


CLASS_NAMES = {(): "none", ("H14",): "h14", ("H14", "H23"): "h14_h23",
               ("H14", "H28", "H29"): "h14_defaults"}


def class_name(lost: dict[str, int]) -> str:
    key = tuple(sorted(lost))
    return CLASS_NAMES.get(key, "lost:" + "+".join(key))


def figure_1() -> dict[str, Any]:
    by_class: dict[str, dict[str, Any]] = {}
    refused, level_1, undecided = [], [], 0
    for row in compile_rows():
        got = read_compile(row["payload"])
        name = [row["record"], row["model"], row["k"]]
        if got["answered"] - got["rules"] == 1 and row["level"] in (2, 3):
            refused.append(name)
        if row["level"] in (0, 1):
            undecided += got["arrivals"][2] + got["arrivals"][3]
            if row["level"] == 1:
                level_1.append(got)
            continue
        c = by_class.setdefault(class_name(got["lost"]), {
            "level": set(), "space": set(), "arrivals": set(), "reported": set(),
            "lost": set(), "compiles": []})
        c["level"].add(row["level"])
        c["space"].add(got["space"])
        c["arrivals"].add(tuple(got["arrivals"]))
        c["reported"].add(tuple(got["reported"]))
        c["lost"].add(json.dumps(got["lost"], sort_keys=True))
        c["compiles"].append(name)

    def one(values: set) -> Any:
        if len(values) != 1:
            return sorted(values)
        v = next(iter(values))
        if isinstance(v, tuple):
            return list(v)
        return json.loads(v) if isinstance(v, str) else v

    classes = {n: {k: (one(v) if k != "compiles" else v) for k, v in c.items()}
               for n, c in by_class.items()}
    return {"compiles": classes, "refused_one_rule": refused,
            "level_1": {"compiles": len(level_1),
                        "space": [min(x["space"] for x in level_1),
                                  max(x["space"] for x in level_1)],
                        "wrong": [min(x["arrivals"][1] for x in level_1),
                                  max(x["arrivals"][1] for x in level_1)],
                        "reported": [min(min(x["reported"]) for x in level_1),
                                     max(max(x["reported"]) for x in level_1)]},
            "levels_0_1_undecided_arrivals": undecided}


# ---------------------------------------------------------------------------
# Figure 2: the seed
# ---------------------------------------------------------------------------

def conditions_of(rule: Rule2) -> list[list[Any]]:
    return [[c.attr, c.op, list(c.value) if isinstance(c.value, (list, tuple)) else c.value]
            for c in rule.conditions]


def figure_2() -> dict[str, Any]:
    r = seed.row()
    inst = seed.install(space())
    eng = inst.engine
    k, g = seed_masks()
    by = {}
    for attr, values in (("prior_tickets_30d", (8, 9)),
                         ("product", ("api", "integrations", "mobile", "dashboard"))):
        by[attr] = {str(v): (g & mask_of([(attr, "eq", v)])).bit_count() for v in values}
    arr = wrong_arrivals(eng)
    cases = corpus()
    wrong, deciding = [], {}
    for i in arr["wrong"]:
        _, winner, _ = eng.decide(cases[i])
        c = cases[i]
        wrong.append([i, c.prior_tickets_30d, c.product, c.severity, winner.rule_id])
        deciding[winner.rule_id] = conditions_of(winner)
    reports = {s: reported(arr["wrong"], s) for s in plan.STREAMS}
    attempts = r.get("call_attempts") or []
    return {
        "id": r["id"], "asked_at": r["asked_at"], "served_by": r["served_by"],
        "reasoning_tokens": sum(a.get("reasoning_tokens") or 0 for a in attempts),
        "payload_sha256_16": seed.payload_digest(r["payload"])[:16],
        "rules_in_answer": len(seed.raw_rules()), "rules": len(inst.rules),
        "edges": len(eng.edge_log),
        "edges_ok": sum(1 for *_, why in eng.edge_log if why == EDGE_OK),
        "space": k.bit_count(), "gap": g.bit_count(),
        "gap_in_H14": (g & regions()[plan.GAP_RULE]["mask"]).bit_count(),
        "gap_by_prior": by["prior_tickets_30d"], "gap_by_product": by["product"],
        "gap_keyword": (g & mask_of([("has_security_keyword", "eq", True)])).bit_count(),
        "account_manager_rules": [conditions_of(x) for x in inst.rules
                                  if x.action == plan.GAP_QUEUE],
        "arrivals": [plan.N - len(arr["wrong"]) - len(arr["conflict"]) - len(arr["impasse"]),
                     len(arr["wrong"]), len(arr["conflict"]), len(arr["impasse"])],
        "wrong": wrong,
        "wrong_tier": sorted({cases[i].customer_tier for i in arr["wrong"]}) == ["business"]
        and "business",
        "wrong_truth": sorted({labels()[i] for i in arr["wrong"]}) == [plan.GAP_QUEUE]
        and plan.GAP_QUEUE,
        "deciding_rules": dict(sorted(deciding.items())),
        "reported": reports,
        "first_reported": {s: reports[s][0] for s in ("r1", "r2", "r3")},
        "smoke_reported_in_its_cases": [i for i in reports["smoke"] if i < plan.SMOKE_N],
        "transcriber_online": {s: transcriber(s)["online"] for s in ("r1", "r2", "r3")},
    }


def gap_by_channel() -> dict[str, int]:
    """The gap by channel, which §8 asks Stage A to record and §0 does not
    declare."""
    _, g = seed_masks()
    return {v: (g & mask_of([("channel", "eq", v)])).bit_count() for v in DOMAINS["channel"]}


# ---------------------------------------------------------------------------
# Figure 3: PLAN_QUEUE_ALONE.md's answers at level 2 at H14's tickets
# ---------------------------------------------------------------------------

def figure_3() -> dict[str, Any]:
    cases = corpus()
    out: dict[str, Any] = {"tickets": {}}
    arms = {qa_prompts.RULE: "t", qa_prompts.IMPASSE: "i", qa_prompts.PLAIN: "q"}
    for name in arms.values():
        out[name] = {"8_9": [], "10_up": []}
    for path in QA_PASSES:
        counts = collections.Counter()
        tickets: dict[str, set[int]] = {"8_9": set(), "10_up": set()}
        for r in json.loads(path.read_text())["rows"]:
            if r["level"] != 2:
                continue
            c = cases[r["ticket"]]
            if rl_refs.governing(c).id != plan.GAP_RULE:
                continue
            part = "8_9" if c.prior_tickets_30d in (8, 9) else "10_up"
            tickets[part].add(r["ticket"])
            counts[(arms[r["arm"]], part)] += bool(r["valid"] and r["action"] == plan.GAP_QUEUE)
        for name in arms.values():
            for part in ("8_9", "10_up"):
                out[name][part].append(counts[(name, part)])
        sizes = {part: len(t) for part, t in tickets.items()}
        if out["tickets"] and out["tickets"] != sizes:
            out["tickets"] = {"passes_differ": True}
        elif not out["tickets"]:
            out["tickets"] = sizes
    return out


# ---------------------------------------------------------------------------
# Figure 4: what v1c's round lists against drafts of H14's region
# ---------------------------------------------------------------------------

DRAFTS = {
    "business_8": [("customer_tier", "eq", "business"), ("prior_tickets_30d", "gte", 8)],
    "business_9": [("customer_tier", "eq", "business"), ("prior_tickets_30d", "gte", 9)],
    "api_integrations_8": [("product", "in", ["api", "integrations"]),
                           ("customer_tier", "eq", "business"),
                           ("prior_tickets_30d", "gte", 8)],
    "mobile_dashboard_severe_8": [("product", "in", ["mobile", "dashboard"]),
                                  ("severity", "lte", 2),
                                  ("customer_tier", "eq", "business"),
                                  ("prior_tickets_30d", "gte", 8)],
}


def policy_side(engine: PriorityEngine, draft_mask: int, action: str, rid: str) -> str:
    """§0's figure 4: above when the policy names the draft's queue at more of
    the shared points than the listed rule's queue; below otherwise."""
    t = truth()
    shared = engine.ext[rid] & draft_mask
    theirs = next(r.action for r in engine.rules if r.rule_id == rid)
    mine_n = (shared & t.get(action, 0)).bit_count()
    theirs_n = (shared & t.get(theirs, 0)).bit_count()
    return "above" if mine_n > theirs_n else "below"


def names_neither(engine: PriorityEngine, draft_mask: int, action: str, rid: str) -> bool:
    t = truth()
    shared = engine.ext[rid] & draft_mask
    theirs = next(r.action for r in engine.rules if r.rule_id == rid)
    return not (shared & t.get(action, 0)) and not (shared & t.get(theirs, 0))


def placed(conds, sides: dict[str, str], order: list[str]) -> tuple[PriorityEngine, list[str]]:
    """A fresh seed with the draft added and its sides installed in `order`."""
    eng = seed.engine(space())
    rule = Rule2(rule_id="R9999", conditions=[Condition(a, o, v) for a, o, v in conds],
                 action=plan.GAP_QUEUE)
    eng.add(rule, born_at=10_000, keep_id=True)
    verdicts = []
    for rid in order:
        w, l = ("R9999", rid) if sides[rid] == "above" else (rid, "R9999")
        verdicts.append(eng.try_edge(w, l))
    return eng, verdicts


def figure_4() -> dict[str, Any]:
    out = {}
    for name, conds in DRAFTS.items():
        eng = seed.engine(space())
        draft = mask_of(conds)
        got = pl_protocol.listing_of(eng, draft, plan.GAP_QUEUE)
        kept = list(got["kept"])
        sides = {rid: policy_side(eng, draft, plan.GAP_QUEUE, rid) for rid in kept}
        b, _ = placed(conds, sides, kept)
        right, repaired, _ = repair_and_harm(b)
        flips = {}
        for rid in kept:
            flipped = {**sides, rid: "below" if sides[rid] == "above" else "above"}
            f, verdicts = placed(conds, flipped, kept)
            _, rep, harm = repair_and_harm(f)
            flips[rid] = [sum(1 for v in verdicts if v != EDGE_OK), rep, harm]
        out[name] = {"conditions": [list(c) for c in conds], "points": draft.bit_count(),
                     "overlapped": len(got["overlapped"]), "listed": len(kept),
                     "left_out": dict(sorted(got["left_out"].items())),
                     "below": [r for r in kept if sides[r] == "below"],
                     "above": [r for r in kept if sides[r] == "above"],
                     "policy_names_neither": [r for r in kept
                                              if names_neither(eng, draft, plan.GAP_QUEUE, r)],
                     "space": right, "repair": repaired, "flips": flips}
    return out


def half_reference() -> dict[str, Any]:
    """§5.6: the seed with business accounts at 9 or more, placed by the
    policy."""
    got = figure_4()["business_9"]
    return {"conditions": got["conditions"], "space": got["space"], "repair": got["repair"]}


# ---------------------------------------------------------------------------
# Figure 5: PLAN_PLACEMENT.md's v1c runs
# ---------------------------------------------------------------------------

def figure_5() -> dict[str, list[int]]:
    out = {}
    for rep in range(1, pl_plan.REPS + 1):
        rec = json.loads(pl_plan.run_path("v1c", rep).read_text())
        out[f"r{rep}"] = [len(rec["escalations"]), rec["calls"]]
    return out


# ---------------------------------------------------------------------------
# The transcriber and the copier, through the loop
# ---------------------------------------------------------------------------

class Transcriber(rl_refs.Transcriber):
    """`reasoned_loop/references.py`'s transcriber, placing its draft by the
    policy over the points it shares with each listed rule."""

    name = "transcriber, placed by the policy"

    def placement(self, case: Case, draft, message: str, idx: int,
                  listed: list[str] | None = None) -> p.Answer:
        d = self.engine.space.extension(
            [Condition(**c) for c in draft.payload["conditions"]])
        beats, loses = [], []
        for rid in listed or []:
            (beats if policy_side(self.engine, d, draft.action, rid) == "above"
             else loses).append(rid)
        return p.Answer(draft.action, dict(draft.payload, beats=beats, loses_to=loses),
                        None, "stop", 1)


class Copier:
    """At every escalation, the rule of the base that decided the ticket, as
    the base holds it, below every listed rule."""

    name = "copier"

    def __init__(self, engine: PriorityEngine):
        self.engine = engine

    def first(self, case: Case, idx: int) -> p.Answer:
        outcome, winner, _ = self.engine.decide(case)
        if outcome != "ACTION" or winner is None:
            return p.Answer(None, {}, None, "stop", 1)
        payload = {"action": winner.action,
                   "conditions": [{"attr": a, "op": o, "value": v}
                                  for a, o, v in conditions_of(winner)],
                   "beats": [], "loses_to": [], "note": winner.rule_id}
        return p.Answer(winner.action, payload, None, "stop", 1)

    def placement(self, case: Case, draft, message: str, idx: int,
                  listed: list[str] | None = None) -> p.Answer:
        return p.Answer(draft.action, dict(draft.payload, beats=[], loses_to=list(listed or [])),
                        None, "stop", 1)


def through_the_loop(make, stream: str, n: int | None = None,
                     engine: PriorityEngine | None = None) -> dict[str, Any]:
    """A stand-in proposer through the arms' loop, `protocol.run_loop`, under arm
    `c`'s escalation, v1c's, from the seed (or `engine`), under a stream's draws,
    timed by a clock that reads 0."""
    n = n or (plan.SMOKE_N if stream == "smoke" else plan.N)
    eng = engine if engine is not None else seed.engine(space())
    res = protocol.run_loop(plan.BLIND, list(corpus())[:n], plan.labels()[:n], eng, make(eng),
                            plan.draws(stream)[:n], clock=lambda: 0.0)
    right, repaired, harmed = repair_and_harm(eng)
    rows = res.loop.run.records
    return {"escalations": [[x.idx, x.kind, x.verdict, x.rule_id] for x in res.loop.escalations],
            "births": sum(1 for x in res.loop.escalations if x.rule_id),
            "calls": res.loop.calls,
            "edges": dict(collections.Counter(why for *_, why in eng.edge_log)),
            "space": right, "repair": repaired, "harm": harmed,
            "online": sum(1 for r in rows if r.correct), "cases": len(rows),
            "result": res, "engine": eng}


@lru_cache(maxsize=None)
def _transcriber(stream: str) -> dict[str, Any]:
    return through_the_loop(Transcriber, stream)


def transcriber(stream: str) -> dict[str, Any]:
    """The transcriber from the seed under a stream's draws (§5.6), without the
    loop's objects."""
    return {k: v for k, v in _transcriber(stream).items() if k not in ("result", "engine")}


def copier(stream: str) -> dict[str, Any]:
    got = through_the_loop(Copier, stream)
    return {k: v for k, v in got.items() if k not in ("result", "engine")}


# ---------------------------------------------------------------------------
# §0's figures, against `DECLARED`
# ---------------------------------------------------------------------------

def drafting_reading() -> dict[str, Any]:
    f1 = figure_1()
    return {**f1, "seed": figure_2(), "queue_alone": figure_3(), "lists": figure_4(),
            "placement_v1c": figure_5(), "schedule": [list(x) for x in plan.schedule()]}


def as_declared(got: dict[str, Any]) -> dict[str, bool]:
    """Each figure §0 declares, against what came back."""
    return {k: json.loads(json.dumps(got.get(k), default=str)) == v
            for k, v in plan.DECLARED.items()}
