"""
The references of `PLAN_REPORTED.md` §5.5 and Stage A, all free, and the readings
of a run that Stage C shares with them. **Never on the proposer's path.**

A FIRST-CALL DRAFT, AND ITS CAUSE. Every escalation's first-call draft is classed
by `whole/references.py`'s `first_drafts`, called, which is `placement/cost.py`'s
`draft_class` with the draft's breadth against its ticket's governing rule, the
first listed rule whose region holds the ticket. Its cause is the one the
record's escalation keeps, `channel.loop.escalates`'s: IMPASSE, CONFLICT or
ERROR. A draft of another queue is `wrong_queue`, one naming no valid rule
`no_rule`, an empty object among them; both are left out of every share of the
right-queue drafts, above and below, and counted.

THE RULE THAT DECIDED, at a reported error, is the record's `engine_rule`, with
its conditions off the record's rules. Its relation to the governing region, and
the draft's to it, are read by their extensions over the whole space:

  `rule_vs_region`  `holding` when the region lies strictly inside the rule,
                    `inside` when the rule lies strictly inside the region,
                    `crossing` when they meet and neither contains the other;
  `draft_vs_rule`   `inside`, `holding`, `equal`, `crossing` or `apart`.

THE STATISTICS OF §0, on any run's record:

  `whole_X(r)`  of the right-queue first-call drafts naming a valid rule at the
                reported errors whose rule that decided crosses the governing
                region, the share classed `whole`;
  `win_E(r)`    of the reported errors that ended with the rule born, the share
                whose newborn decides its own ticket right just after its birth,
                its sides tried: `corrections/forgotten.py`'s `replay` and
                `why_not`, called, over the reported points, each the ticket of a
                reported error with the record's label beside it;
  `A_O`         over a set of runs, of the first calls at the rarest queue's
                reported errors that came back with a payload, the share classed
                `whole`. Stage C pools it over an arm's runs.

THE DRAFTING READING, §0's figures 1 to 7, on the fifteen closed DeepInfra loop
runs at level 3, read-only: `PLAN_PLACEMENT.md`'s three v1c runs,
`PLAN_WHOLE.md`'s six and `PLAN_IMPASSE.md`'s six. Figure 2's last column reads
each base as it stood before each escalation, through `whole/references.py`'s
`bases_before`. Figure 6 sets every point a final base does not decide right
against the listed rule that governs it, as `placement/cost.py`'s `read_run`
reads it, and each rule against the causes of the escalations at its tickets.
Figure 7's space and recall are `channel/score.py`'s `read_run`'s.

THE TRANSCRIBER is `placement/references.py`'s, through `whole/references.py`,
called. It writes the governing rule's region and places it by the list's order,
and ignores the text either arm carries: its figures under v1r are its figures
under v1c.

It reads the proposer's answers `PLAN_PLACEMENT.md`, `PLAN_WHOLE.md` and
`PLAN_IMPASSE.md` paid for, and no answer this plan buys.
"""

from __future__ import annotations

import collections
import json
from fractions import Fraction
from functools import lru_cache
from typing import Any, Sequence

from harness.dsl import Condition

from authorship import protocol as e
from channel import lost as ch_lost
from channel import score as ch_score
from corrections import forgotten as FG
from impasse import plan as im_plan
from manual import instrument as MI
from placement import cost as PC
from placement import plan as pl_plan
from rung2.engine2 import strictly_below
from whole import plan as wh_plan
from whole import references as W

from . import plan, protocol

F = Fraction
LEFT_OUT_OF_THE_SHARE = W.LEFT_OUT_OF_THE_SHARE        # wrong_queue, no_rule
WHOLE = "whole"
INSIDE, HOLDING, EQUAL, CROSSING, APART = "inside", "holding", "equal", "crossing", "apart"
RELATIONS = (HOLDING, CROSSING, INSIDE)
_world = W._world
median = W.median


def relation(a: int, b: int) -> str:
    """Extension `a` against extension `b`."""
    if a == b:
        return EQUAL
    if strictly_below(a, b):
        return INSIDE
    if strictly_below(b, a):
        return HOLDING
    return CROSSING if a & b else APART


def extension(conditions: list[dict[str, Any]]) -> int:
    space = MI.space()
    return space.extension([Condition(c["attr"], c["op"], c["value"]) for c in conditions])


def rendered_of(rule_id: str, queue: str, conditions) -> str:
    """A rule as the notice writes it: its identifier, its conditions and its
    queue, with no side."""
    return protocol.Decision(queue, rule_id, tuple(tuple(c) for c in conditions)).rendered()


# ---------------------------------------------------------------------------
# One run's drafts, with their causes and the rule that decided
# ---------------------------------------------------------------------------

def came_back(esc: dict[str, Any]) -> bool:
    """Whether the escalation's first call came back with a payload."""
    first = (esc.get("calls") or [{}])[0]
    return first.get("failure") is None and first.get("payload") is not None


def drafts_of(record: dict[str, Any]) -> list[dict[str, Any]]:
    """Every escalation's first-call draft, classed and with its breadth
    (`whole/references.py`), with its cause; at a reported error, with the rule
    that decided, its queue, its relation to the governing region and the
    draft's relation to it."""
    _, _, regions, _, queues = _world()
    escs = {esc["idx"]: esc for esc in record["escalations"]}
    rows = {r["idx"]: r for r in record["records"]}
    rules = {r["rule_id"]: r for r in record["rules"]}
    out = []
    for d in W.first_drafts(record):
        esc = escs[d["idx"]]
        row = {**d, "cause": esc["kind"], "came_back": came_back(esc),
               "queue": queues[d["governing"]]}
        if esc["kind"] == plan.ERROR:
            rid = rows[d["idx"]]["engine_rule"]
            r_ext = extension(rules[rid]["conditions"])
            row.update(decided_rule=rid, decided_queue=rows[d["idx"]]["engine_action"],
                       rule_vs_region=relation(r_ext, regions[d["governing"]]))
            payload = (esc.get("calls") or [{}])[0].get("payload") or {}
            row["draft_vs_rule"] = (None if d["class"] in LEFT_OUT_OF_THE_SHARE
                                    else relation(extension(payload["conditions"]), r_ext))
            row["cut_by_the_rule"] = (None if d["class"] in LEFT_OUT_OF_THE_SHARE
                                      else extension(payload["conditions"])
                                      == regions[d["governing"]] & r_ext)
        out.append(row)
    return out


def counted(drafts: list[dict[str, Any]]) -> list[int]:
    """`[held whole, right-queue drafts naming a valid rule]` over `drafts`."""
    right = [d for d in drafts if d["class"] not in LEFT_OUT_OF_THE_SHARE]
    return [sum(1 for d in right if d["class"] == WHOLE), len(right)]


def share(pair: list[int]) -> Fraction | None:
    return F(pair[0], pair[1]) if pair[1] else None


def at(drafts: list[dict[str, Any]], cause: str) -> list[dict[str, Any]]:
    return [d for d in drafts if d["cause"] == cause]


def errors_where(drafts: list[dict[str, Any]], rel: str) -> list[dict[str, Any]]:
    """The drafts at reported errors whose rule that decided stands in `rel` to
    the governing region."""
    return [d for d in at(drafts, plan.ERROR) if d["rule_vs_region"] == rel]


def whole_x_counts(drafts: list[dict[str, Any]]) -> list[int]:
    """`whole_X`'s counts: at the reported errors whose rule crosses the region."""
    return counted(errors_where(drafts, CROSSING))


def whole_x(drafts: list[dict[str, Any]]) -> Fraction | None:
    """`whole_X(r)`. None when no such draft names the right queue (§0)."""
    return share(whole_x_counts(drafts))


def by_relation(drafts: list[dict[str, Any]]) -> dict[str, list[int]]:
    """Whole and right-queue drafts at the reported errors, by the rule's
    relation to the governing region, and over all of them."""
    out = {rel: counted(errors_where(drafts, rel)) for rel in RELATIONS}
    out["all"] = counted(at(drafts, plan.ERROR))
    return out


def drafts_vs_rule(drafts: list[dict[str, Any]]) -> dict[str, int]:
    """The right-queue drafts at the reported errors, by their relation to the
    rule that decided."""
    c = collections.Counter(d["draft_vs_rule"] for d in at(drafts, plan.ERROR)
                            if d["class"] not in LEFT_OUT_OF_THE_SHARE)
    return {k: c.get(k, 0) for k in (INSIDE, CROSSING, HOLDING, EQUAL, APART)}


def right_queue(drafts: list[dict[str, Any]]) -> list[int]:
    """`[right queue, came back]` over the first calls at the reported errors."""
    back = [d for d in at(drafts, plan.ERROR) if d["came_back"]]
    return [sum(1 for d in back if d["action"] == d["queue"]), len(back)]


# ---------------------------------------------------------------------------
# The rarest queue's reported errors (A_O)
# ---------------------------------------------------------------------------

def at_the_rarest_queue(drafts: list[dict[str, Any]], cause: str | None = plan.ERROR
                        ) -> list[dict[str, Any]]:
    return [d for d in drafts if d["governing"] in plan.ONCALL_RULES
            and (cause is None or d["cause"] == cause)]


def a_o_counts(drafts: list[dict[str, Any]]) -> list[int]:
    """`[whole, first calls that came back]` at the rarest queue's reported
    errors."""
    back = [d for d in at_the_rarest_queue(drafts) if d["came_back"]]
    return [sum(1 for d in back if d["class"] == WHOLE), len(back)]


# ---------------------------------------------------------------------------
# The births at the reported errors, replayed in birth order (win_E)
# ---------------------------------------------------------------------------

def reported_points(record: dict[str, Any], corpus: Sequence) -> dict[tuple, dict[str, Any]]:
    """Every ticket of a reported error, keyed by its point, with the record's
    label beside it, its reports in arrival order and every arrival of it, in
    the shape `corrections/forgotten.py`'s `replay` reads."""
    rows = {r["idx"]: r for r in record["records"]}
    out: dict[tuple, dict[str, Any]] = {}
    for esc in sorted(record["escalations"], key=lambda x: x["idx"]):
        if esc["kind"] != plan.ERROR:
            continue
        idx = esc["idx"]
        pt = out.setdefault(corpus[idx].key(), {"case": corpus[idx],
                                                "label": rows[idx]["truth"],
                                                "reports": [], "labels": set()})
        pt["reports"].append(idx)
        pt["labels"].add(rows[idx]["truth"])
    for i, c in enumerate(corpus):
        if c.key() in out:
            out[c.key()].setdefault("arrivals", []).append(i)
    return out


def births_read(record: dict[str, Any]) -> dict[str, Any]:
    """Every birth at a reported error, read just after it; every reported point
    by its class in the final base; and the replay's gates."""
    corpus = MI.corpus()
    pts = reported_points(record, corpus)
    rp = FG.replay(record, corpus, MI.space(), pts)
    final = MI.final_engine(record)
    escs = {esc["idx"]: esc for esc in record["escalations"]}
    born = sorted((r for k in pts for r in rp["at_reports"][k]), key=lambda r: r["report"])
    classes = collections.Counter()
    for k, pt in pts.items():
        verdicts = [escs[i]["verdict"] for i in pt["reports"]]
        right = FG.read_point(final, pt["case"], pt["label"])["right"]
        classes[FG.class_of(verdicts, rp["start"][k], rp["events"][k], right)] += 1
    return {"births": born, "points": len(pts),
            "classes": {c: classes.get(c, 0) for c in FG.CLASSES},
            "replay_is_the_base": ch_lost.same_base(final, rp["engine"]),
            "engines_ok": rp["engines_ok"]}


def win_e_counts(read: dict[str, Any]) -> list[int]:
    """`[right just after birth, births at reported errors]`."""
    born = read["births"]
    return [sum(1 for r in born if r["right"]), len(born)]


def win_e(read: dict[str, Any]) -> Fraction | None:
    """`win_E(r)`. None when no reported error ended with the rule born (§0)."""
    return share(win_e_counts(read))


def why_not(read: dict[str, Any]) -> dict[str, int]:
    """The births that did not win their ticket, by why, and how many lost it to
    the rule that decided, nested inside them."""
    lost = [r for r in read["births"] if not r["right"]]
    c = collections.Counter(r["why"] for r in lost)
    out = {k: c.get(k, 0) for k in FG.WHY_NOT}
    out["the_rule_that_decided_nested"] = sum(1 for r in lost if r["why"] == FG.NESTED
                                              and r.get("erred_is_nested"))
    return out


def right_by_draft_vs_rule(drafts: list[dict[str, Any]], read: dict[str, Any]
                           ) -> dict[str, list[int]]:
    """The births at reported errors right just after birth, by how the draft
    lay against the rule that decided."""
    rel = {d["idx"]: d.get("draft_vs_rule") or "left_out" for d in at(drafts, plan.ERROR)}
    out: dict[str, list[int]] = {}
    for r in read["births"]:
        k = rel[r["report"]]
        out.setdefault(k, [0, 0])
        out[k][0] += r["right"]
        out[k][1] += 1
    return dict(sorted(out.items()))


# ---------------------------------------------------------------------------
# Where a base lost its points (figure 6), and the undefeated beside the rule
# ---------------------------------------------------------------------------

MET_AN_ERROR, OTHER_CAUSES, NO_ESCALATION = (
    "met_a_reported_error", "met_other_causes_only", "no_ticket_escalated")
LOST_TAGS = (MET_AN_ERROR, OTHER_CAUSES, NO_ESCALATION)


def lost_by_causes(record: dict[str, Any]) -> dict[str, Any]:
    """Every point the final base does not decide right, set against the listed
    rule that governs it (`placement/cost.py`'s `read_run`, called), and each rule
    against the causes of the escalations at its tickets in the run."""
    space, cases, regions, truth, queues = _world()
    kind = {esc["idx"]: esc["kind"] for esc in record["escalations"]}
    run = PC.read_run(record, space, regions, PC.governed_masks(regions), truth, queues,
                      cases)
    out = {t: 0 for t in LOST_TAGS}
    rules = {}
    for g, r in run["rules"].items():
        causes = {kind[d["idx"]] for d in r["drafts"]}
        t = (MET_AN_ERROR if plan.ERROR in causes else OTHER_CAUSES if causes
             else NO_ESCALATION)
        out[t] += r["lost"]
        if r["lost"]:
            rules[g] = [r["lost"], t]
    return {"lost": sum(out.values()), **out, "rules": dict(sorted(rules.items()))}


def alone_among_the_undefeated(record: dict[str, Any]) -> int:
    """At how many reported errors the rule that decided stood alone among the
    rules left undefeated at the ticket, in the base as it stood."""
    cases = MI.corpus()
    rows = {r["idx"]: r for r in record["records"]}
    n = 0
    for esc, engine in W.bases_before(record):
        if esc["kind"] != plan.ERROR:
            continue
        case = cases[esc["idx"]]
        outcome, winner, _ = engine.decide(case)
        if outcome != "ACTION" or winner.rule_id != rows[esc["idx"]]["engine_rule"]:
            raise ValueError(f"the base before case {esc['idx']} is not the run's")
        matched = [r for r in engine.rules if r.matches(case)]
        ids = {r.rule_id for r in matched}
        n += sum(1 for r in matched if not (engine.beats_me(r.rule_id) & ids)) == 1
    return n


# ---------------------------------------------------------------------------
# §0's figures 1 to 7: the drafting reading
# ---------------------------------------------------------------------------

def closed_runs() -> dict[str, dict[str, Any]]:
    """The fifteen runs the drafting reading reads, read-only, by name."""
    out = {}
    for rep in range(1, pl_plan.REPS + 1):
        out[f"pl_v1c_r{rep}"] = json.loads(pl_plan.run_path("v1c", rep).read_text())
    for arm in wh_plan.ARMS:
        for rep in range(1, wh_plan.REPS + 1):
            out[f"wh_{arm}_r{rep}"] = json.loads(wh_plan.run_path(arm, rep).read_text())
    for arm in im_plan.ARMS:
        for rep in range(1, im_plan.REPS + 1):
            out[f"im_{arm}_r{rep}"] = json.loads(im_plan.run_path(arm, rep).read_text())
    return out


def v1c_text_runs() -> list[str]:
    """The twelve runs that send v1c's text at their reported errors."""
    return [n for n in closed_runs() if n.split("_")[1] in ("v1c", "v1n")]


def oncall_rows(drafts: list[dict[str, Any]]) -> list[list[Any]]:
    """Every escalation at the rarest queue's tickets: the case, the governing
    rule, the cause, the queue decided, the draft's class and the verdict."""
    return [[d["idx"], d["governing"], d["cause"], d.get("decided_queue"), d["class"],
             d["verdict"]] for d in at_the_rarest_queue(drafts, cause=None)]


def _one(rec: dict[str, Any]) -> dict[str, Any]:
    ds = drafts_of(rec)
    kinds = collections.Counter(x["kind"] for x in rec["escalations"])
    rel = collections.Counter(d["rule_vs_region"] for d in at(ds, plan.ERROR))
    read = births_read(rec)
    why = why_not(read)
    got = ch_score.read_run(rec)
    lb = lost_by_causes(rec)
    return {
        "escalations": [len(rec["escalations"]), *(kinds.get(c, 0) for c in
                                                   (plan.IMPASSE, plan.CONFLICT, plan.ERROR))],
        "decided_rule": [kinds.get(plan.ERROR, 0), rel.get(HOLDING, 0), rel.get(CROSSING, 0),
                         rel.get(INSIDE, 0), alone_among_the_undefeated(rec)],
        "first_calls": [*right_queue(ds), *counted(at(ds, plan.ERROR)), *whole_x_counts(ds)],
        "drafts_vs_rule": [counted(at(ds, plan.ERROR))[1],
                           *(drafts_vs_rule(ds)[k] for k in (INSIDE, CROSSING, HOLDING,
                                                             EQUAL))],
        "births_by_relation": right_by_draft_vs_rule(ds, read),
        "births": [*reversed(win_e_counts(read)), why[FG.NESTED],
                   why["the_rule_that_decided_nested"], why[FG.WRONG_QUEUE],
                   why[FG.CONFLICT], why[FG.EDGE], read["points"],
                   read["classes"][FG.KEPT]],
        "replay_gates": read["replay_is_the_base"] and read["engines_ok"],
        "lost": [lb["lost"], *(lb[t] for t in LOST_TAGS)],
        "lost_rules": lb["rules"],
        "oncall": {"escalations": oncall_rows(ds), "recall": str(got["oncall"]),
                   "space": str(got["space"])},
    }


@lru_cache(maxsize=None)
def _drafting_reading() -> str:
    per = {name: _one(rec) for name, rec in closed_runs().items()}
    out: dict[str, Any] = {k: {n: per[n][k] for n in per}
                           for k in ("escalations", "decided_rule", "first_calls",
                                     "drafts_vs_rule", "births", "lost", "oncall")}
    pooled: dict[str, dict[str, list[int]]] = {"v1c": {}, "v1n": {}}
    for n, got in per.items():
        arm = n.split("_")[1]
        if arm not in pooled:
            continue
        for k, (a, b) in got["births_by_relation"].items():
            pooled[arm].setdefault(k, [0, 0])
            pooled[arm][k][0] += a
            pooled[arm][k][1] += b
    out["births_by_relation"] = {a: dict(sorted(v.items())) for a, v in pooled.items()}
    out["replay_gates"] = all(per[n]["replay_gates"] for n in per)
    out["schedule"] = [list(x) for x in plan.schedule()]
    return json.dumps(out)


def drafting_reading() -> dict[str, Any]:
    """§0's figures 1 to 8, recomputed from the closed records and the seed."""
    return json.loads(_drafting_reading())


DECLARED_KEYS = ("escalations", "decided_rule", "first_calls", "drafts_vs_rule",
                 "births_by_relation", "births", "lost", "oncall", "schedule")


def drafting_as_declared(got: dict[str, Any]) -> dict[str, bool]:
    """Each of §0's figures against `got`, and whether every replay's gates
    passed."""
    d = plan.DECLARED
    out = {k: got.get(k) == d.get(k) for k in DECLARED_KEYS}
    out["schedule_from_the_seed"] = [list(x) for x in plan.schedule()] == d.get("schedule")
    out["replay_gates"] = bool(got.get("replay_gates"))
    return out


def transcriber_figures() -> dict[str, Any]:
    """The transcriber under v1c and every draw, `placement/references.py`'s."""
    return W.transcriber_figures()
