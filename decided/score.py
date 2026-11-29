"""
Stage C of `PLAN_DECIDED.md`: the seven adjudications, and `DE-h`. Free, and
gated: it writes nothing while the plan is unsigned.

WHAT IT READS. Stage B's three records, the passes and the rarest queue's
session, and Stage A's record, whose design they must hold and whose `DE-a`
comparator, tickets and references it reads. Every valid answer is classed by
`whole/paragraph.py`'s `classed`, which is `placement/cost.py`'s `draft_class`,
as `PLAN_CAUSE.md`'s Stage C classed it; every right-queue answer is coded by
`halves/hidden.py`'s codebook, called and not edited; and every answer that
names a valid rule is set against its ticket's frozen rule.

VALIDITY IS §0's, `plan.valid`, the one the asker's flag reads: the call came
back, after its retries, with a payload that parses, from the pinned provider. An
empty object is valid, and classed *no rule*.

THE STATISTICS ARE §0's, and every one is a ratio of integer counts, compared
with its line exactly.

  - `Q_x` is `K_x / V_x`: `V_x` counts arm `x`'s valid answers, `K_x` those whose
    `action` is the ticket's governing rule's queue, whatever their conditions.
  - `W_x` is `H_x / R_x`: `R_x` counts its valid answers of the right queue that
    name a valid rule, `H_x` those classed *whole*.
  - `A_x` is `H_x / V_x`, over every valid answer.
  - `DE-b` to `DE-f` read both passes at the 110 tickets; `DE-g` reads both
    passes and the rarest queue's session at its seven.
  - `DE-a` is the mean over tickets of `v`'s share at the ticket, both passes,
    less `PLAN_CAUSE.md`'s `v` share there, over its two passes.

THE ERROR, *THIN* AND NO VALUE ARE §0's, settled there and not here.

  - **The standard error is clustered by ticket.** For `Σ c_x S_x`, where `S_x`
    is a ratio `N_x / D_x`, ticket `t` contributes
    `u_t = Σ c_x (n_{x,t} − S_x d_{x,t}) / D_x`, and the variance is
    `C/(C−1) · Σ u_t²` over the row's `C` tickets. `halves.score.contrast`
    computes it for any such ratio, called. `DE-a`'s is its mean's.
  - **A verdict is *thin*** when the statistic lies within one standard error of
    its line, or of the nearer edge of `DE-a`'s band; or when either pass alone
    puts it on the other side; for `DE-g`, when leaving out any one of its
    seven tickets does.
  - **A row has no value** when more than a twentieth of the answers it reads
    are invalid; `DE-a` with fewer than 50 tickets; `DE-e` when `R_q` or `R_v`
    is below 50, and `DE-f` when `R_q` or `R_d` is.

    python3 -m decided.score --dry-run   # the checks; writes nothing
    PYTHONHASHSEED=0 python3 -m decided.score
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from fractions import Fraction
from typing import Any, Callable

from harness.domain import ACTIONS
from harness.provenance import describe, environment

from halves import hidden as hhidden
from halves import score as hscore
from placement import oncall as PO
from reasoned_loop import score as rl_score
from whole import paragraph as W
from whole import references

from . import ask as dask
from . import gates, plan, population, prompts
from .sample import extension, matched, relation

F = Fraction
HOLDS, REFUTED, NO_VALUE = rl_score.HOLDS, rl_score.REFUTED, rl_score.NO_VALUE
frac = rl_score.frac
WHOLE = "whole"
RIGHT_OUT = W.RIGHT_OUT
PASSES = plan.PASSES
WITH_ONCALL = PASSES + ("oncall",)
MANUAL_ID = re.compile(r"^H\d\d$")

# `PLAN_HALVES.md`'s, called: the selection, the tally of W, the share, the
# contrast and its clustered error, the share of invalid answers, the breadths
# and the calls. Each reads the rows it is handed and nothing of that plan.
selected, tally, share, contrast = hscore.selected, hscore.tally, hscore.share, hscore.contrast
invalid_share, ticket_weighted = hscore.invalid_share, hscore.ticket_weighted
breadths, calls = hscore.breadths, hscore.calls

# Each contrast row: its statistic's arms and coefficients, and the ratio it reads.
Q, W_, A = "Q", "W", "A"
COEFFS: dict[str, dict[str, Fraction]] = {
    "DE-b": {"v": F(1), "r": F(-1)},
    "DE-c": {"q": F(1), "v": F(-1)},
    "DE-d": {"d": F(1), "v": F(-1)},
    "DE-e": {"q": F(1), "v": F(-1)},
    "DE-f": {"q": F(1), "d": F(-1)},
    "DE-g": {"d": F(1), "v": F(-1)},
}
RATIO = {"DE-b": Q, "DE-c": Q, "DE-d": Q, "DE-e": W_, "DE-f": W_, "DE-g": A}
NEEDS_R = {"DE-e": ("q", "v"), "DE-f": ("q", "d")}   # the arms whose R must reach 50


def holds(rid: str, x: Fraction) -> bool:
    """§0's side of the line."""
    line, side = plan.LINES[rid], plan.SIDES[rid]
    if side == ">=":
        return x >= line
    if side == "within":
        return -line <= x <= line
    raise ValueError(f"no side {side!r} for {rid}")


def distance(rid: str, x: Fraction) -> Fraction:
    """How far a statistic lies from its line, or from the nearer edge of a band."""
    line = plan.LINES[rid]
    if plan.SIDES[rid] == "within":
        return min(abs(x - line), abs(x + line))
    return abs(x - line)


# ---------------------------------------------------------------------------
# The answers
# ---------------------------------------------------------------------------

def note_of(r: dict[str, Any]) -> str:
    payload = r.get("payload") if isinstance(r.get("payload"), dict) else {}
    return str(payload.get("note") or "")


def classed_rows(records: dict[str, dict], tickets: dict[str, dict]) -> list[dict[str, Any]]:
    """Every answer of the sessions, valid as §0 reads it, with its class when it
    is valid, whether it names the ticket's queue, the codebook's codes when it
    names the right queue and a valid rule, and its relation to the ticket's
    frozen rule when it names a valid rule. The asker's flag is kept as
    `valid_as_recorded`."""
    space = references._world()[0]
    out = []
    for session, rec in records.items():
        for r in rec["rows"]:
            ok = plan.valid(r.get("failure"), r.get("payload"), r.get("served_by"))
            payload = r.get("payload") if ok else {}
            c = W.classed(r["ticket"], r.get("payload")) if ok else None
            codes = (hhidden.codes(r.get("reasoning"), note_of(r))
                     if ok and c not in RIGHT_OUT else None)
            ext = PO.draft_ext(payload, space) if ok else None
            rel = (relation(ext, extension(prompts.error_of(r["ticket"])[4], space))
                   if ext is not None else None)
            out.append({**r, "session": session, "valid_as_recorded": r.get("valid"),
                        "valid": ok, "class": c, "codes": codes,
                        "right_queue": ok and payload.get("action")
                        == tickets[str(r["ticket"])]["queue"],
                        "to_the_rule": rel})
    return out


def tally_q(rows: list[dict], arms, tickets, sessions) -> dict[str, dict[int, list[int]]]:
    """`k` and `v` by arm and ticket: the valid answers, and those of the right
    queue."""
    out = {a: {t: [0, 0] for t in tickets} for a in arms}
    for r in selected(rows, arms, tickets, sessions):
        if r.get("valid"):
            out[r["arm"]][r["ticket"]][1] += 1
            out[r["arm"]][r["ticket"]][0] += bool(r.get("right_queue"))
    return out


def tally_a(rows: list[dict], arms, tickets, sessions) -> dict[str, dict[int, list[int]]]:
    """`h` and `v` by arm and ticket: the valid answers, and those classed
    *whole*."""
    out = {a: {t: [0, 0] for t in tickets} for a in arms}
    for r in selected(rows, arms, tickets, sessions):
        if r.get("valid"):
            out[r["arm"]][r["ticket"]][1] += 1
            out[r["arm"]][r["ticket"]][0] += r["class"] == WHOLE
    return out


TALLIES: dict[str, Callable] = {Q: tally_q, W_: tally, A: tally_a}


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def verdict(rid: str, value: Fraction | None, se: float | None, thin: bool,
            why: str | None, **parts) -> dict[str, Any]:
    line, at = plan.LINES[rid], plan.SIDES[rid]
    if value is None:
        return {"verdict": NO_VALUE, "why": why, "value": None, "line": frac(line),
                "holds_at": at, "se": None, "thin": False, **parts}
    return {"verdict": HOLDS if holds(rid, value) else REFUTED, "value": frac(value),
            "line": frac(line), "holds_at": at, "se": se, "thin": thin, "why": None, **parts}


def contrast_row(rid: str, rows: list[dict]) -> dict[str, Any]:
    """`DE-b` to `DE-g`: a contrast of ratios, its error, *thin* and no value."""
    coeffs = COEFFS[rid]
    oncall = rid == "DE-g"
    tickets = plan.ONCALL if oncall else plan.TICKETS
    sessions = WITH_ONCALL if oncall else PASSES
    arms = tuple(coeffs)
    count = TALLIES[RATIO[rid]]
    tal = count(rows, arms, tickets, sessions)
    value, se = contrast(coeffs, tal)
    parts: dict[str, Any] = {"ratio": RATIO[rid],
                             "shares": {a: frac(share(tal[a])) for a in arms},
                             "denominators": {a: sum(x[1] for x in tal[a].values())
                                              for a in arms}}
    bad = invalid_share(rows, arms, tickets, sessions)
    parts["invalid_share"] = frac(bad)
    if bad is None or bad > plan.MAX_INVALID_SHARE:
        return verdict(rid, None, None, False, "more than a twentieth of its answers invalid",
                       **parts)
    if rid in NEEDS_R:
        r_of = {a: sum(x[1] for x in tally(rows, (a,), tickets, sessions)[a].values())
                for a in NEEDS_R[rid]}
        parts["right_queue_answers"] = r_of
        if any(n < plan.DE_EF_MIN_R for n in r_of.values()):
            return verdict(rid, None, None, False,
                           "fewer than 50 right-queue answers under one of its arms", **parts)
    if value is None:
        return verdict(rid, None, None, False, "an arm has no answer the ratio reads", **parts)
    thin = se is not None and float(distance(rid, value)) < se
    others: dict[str, Any] = {}
    if oncall:
        for t in tickets:
            rest = tuple(x for x in tickets if x != t)
            v, _ = contrast(coeffs, count(rows, arms, rest, sessions))
            others[str(t)] = frac(v)
            thin |= v is not None and holds(rid, v) != holds(rid, value)
        parts["leaving_one_ticket_out"] = others
    else:
        for s in PASSES:
            v, _ = contrast(coeffs, count(rows, arms, tickets, (s,)))
            others[s] = frac(v)
            thin |= v is not None and holds(rid, v) != holds(rid, value)
        parts["by_pass"] = others
    return verdict(rid, value, se, thin, None, **parts)


def de_a_value(rows: list[dict], comparator: dict[str, dict], sessions
               ) -> tuple[Fraction | None, float | None, int]:
    tal = tally(rows, ("v",), plan.TICKETS, sessions)["v"]
    diffs = []
    for t in plan.TICKETS:
        h, r = tal[t]
        theirs = comparator.get(str(t))
        if r and theirs and theirs["right_queue"]:
            diffs.append(F(h, r) - F(theirs["whole"], theirs["right_queue"]))
    c = len(diffs)
    if not c:
        return None, None, 0
    mean = sum(diffs, F(0)) / c
    se = math.sqrt(sum(float(d - mean) ** 2 for d in diffs) / (c * (c - 1))) if c > 1 else None
    return mean, se, c


def de_a(rows: list[dict], comparator: dict[str, dict]) -> dict[str, Any]:
    value, se, c = de_a_value(rows, comparator, PASSES)
    bad = invalid_share(rows, ("v",), plan.TICKETS, PASSES)
    parts: dict[str, Any] = {"tickets": c, "invalid_share": frac(bad)}
    if bad is None or bad > plan.MAX_INVALID_SHARE:
        return verdict("DE-a", None, None, False, "more than a twentieth of its answers invalid",
                       **parts)
    if c < plan.DE_A_MIN_TICKETS:
        return verdict("DE-a", None, None, False, "fewer than 50 tickets", **parts)
    thin = se is not None and float(distance("DE-a", value)) < se
    by_pass = {}
    for s in PASSES:
        v, _, _ = de_a_value(rows, comparator, (s,))
        by_pass[s] = frac(v)
        thin |= v is not None and holds("DE-a", v) != holds("DE-a", value)
    return verdict("DE-a", value, se, thin, None, by_pass=by_pass, **parts)


# ---------------------------------------------------------------------------
# DE-h: what the drafter could not band
# ---------------------------------------------------------------------------

def ratios(rows: list[dict], arm: str, tickets, sessions) -> dict[str, Any]:
    return {k: frac(share(TALLIES[k](rows, (arm,), tickets, sessions)[arm])) for k in (Q, W_, A)}


def by_key(rows: list[dict], key: Callable[[int], str]) -> dict[str, Any]:
    """Each arm's `Q`, `W` and `A` over both passes, by a key of the ticket."""
    groups: dict[str, list[int]] = {}
    for t in plan.TICKETS:
        groups.setdefault(key(t), []).append(t)
    return {k: {a: ratios(rows, a, tuple(ts), PASSES) for a in prompts.ARMS}
            for k, ts in sorted(groups.items())}


def agreement(rows: list[dict]) -> dict[str, Any]:
    """By arm, how often a prompt's two answers in the passes share a class."""
    got: dict[str, dict[str, dict[str, str]]] = {}
    for r in selected(rows, prompts.ARMS, plan.TICKETS, PASSES):
        if r.get("valid"):
            got.setdefault(r["arm"], {}).setdefault(r["prompt"], {})[r["session"]] = r["class"]
    out = {}
    for arm, by in got.items():
        both = [v for v in by.values() if len(v) == 2]
        same = sum(1 for v in both if v["pass1"] == v["pass2"])
        out[arm] = {"prompts": len(both), "same_class": same,
                    "share": frac(F(same, len(both))) if both else None}
    return out


def declarations(rows: list[dict]) -> dict[str, Any]:
    """By arm, the valid answers that declare a side, those citing the manual's
    identifiers, and those citing the frozen rule's."""
    out = {}
    for arm in prompts.ARMS:
        valid = [r for r in rows if r["arm"] == arm and r.get("valid")]
        cited = lambda r: [str(x) for x in (r["payload"].get("beats") or [])   # noqa: E731
                           + (r["payload"].get("loses_to") or [])]
        sides = [r for r in valid if cited(r)]
        manual = [r for r in sides if any(MANUAL_ID.match(x) for x in cited(r))]
        own = [r for r in sides if prompts.rule_of(r["ticket"]).rule_id in cited(r)]
        above = [r for r in valid if prompts.rule_of(r["ticket"]).rule_id
                 in [str(x) for x in (r["payload"].get("beats") or [])]]
        out[arm] = {"valid": len(valid), "declaring": len(sides), "citing_the_manual": len(manual),
                    "citing_the_frozen_rule": len(own),
                    "declaring_itself_above_it": len(above)}
    return out


def codes_by_class(rows: list[dict]) -> dict[str, Any]:
    """By arm and class, how many right-queue answers carry each code, over both
    passes."""
    out: dict[str, dict[str, Counter]] = {}
    for r in selected(rows, prompts.ARMS, plan.TICKETS, PASSES):
        if r.get("valid") and r["class"] not in RIGHT_OUT:
            k = hhidden.kind(r["class"])
            c = out.setdefault(r["arm"], {}).setdefault(k, Counter())
            c["answers"] += 1
            for code, on in (r.get("codes") or {}).items():
                c[code] += bool(on)
    return {a: {k: dict(c) for k, c in sorted(v.items())} for a, v in sorted(out.items())}


def to_the_rule(rows: list[dict]) -> dict[str, Any]:
    """By arm, each right-queue answer's relation to its ticket's frozen rule; and
    under `d`, how many write exactly the governing region cut by that rule."""
    world = references._world()
    space, _, regions, _, _ = world
    out: dict[str, Any] = {}
    for arm in prompts.ARMS:
        right = [r for r in selected(rows, (arm,), plan.TICKETS, PASSES)
                 if r.get("valid") and r["class"] not in RIGHT_OUT]
        exact = 0
        for r in right:
            g = matched(r["ticket"], world)[0]
            cut = regions[g] & extension(prompts.error_of(r["ticket"])[4], space)
            exact += PO.draft_ext(r["payload"], space) == cut
        out[arm] = {"by_relation": dict(Counter(str(r["to_the_rule"]) for r in right)),
                    "the_governing_region_cut_by_the_rule": exact}
    return out


def wrong_queue_places(rows: list[dict], tickets: dict[str, dict]) -> dict[str, Any]:
    """By arm, every valid answer that names a queue other than its ticket's, by
    the place of the queue it names: the queue the base decided, the
    runner-up's, a later matched rule's, or none of theirs. An answer that names
    no queue, as an empty object does, names no place."""
    world = references._world()
    queues = world[4]
    out: dict[str, Counter] = {}
    for r in selected(rows, prompts.ARMS, plan.TICKETS, WITH_ONCALL):
        named = (r.get("payload") or {}).get("action") if r.get("valid") else None
        if not r.get("valid") or r.get("right_queue") or named not in ACTIONS:
            continue
        own = tickets[str(r["ticket"])]["queue"]
        later = [queues[x] for x in matched(r["ticket"], world) if queues[x] != own]
        if named == prompts.queue_of(r["ticket"]):
            place = "the_decided_queue"
        elif later and named == later[0]:
            place = "the_runner_ups"
        elif named in later:
            place = "a_later_matched_rules"
        else:
            place = "none_of_theirs"
        out.setdefault(r["arm"], Counter())[place] += 1
    return {a: dict(c) for a, c in sorted(out.items())}


def precision(rows: list[dict]) -> dict[str, Any]:
    """By arm, over its right-queue answers that name a valid rule, the share of
    each draft's points whose true queue is its queue: the mean, and how many
    are right at every point."""
    space, _, _, truth, _ = references._world()
    out = {}
    for arm in prompts.ARMS:
        shares = []
        for r in selected(rows, (arm,), plan.TICKETS, PASSES):
            if r.get("valid") and r["class"] not in RIGHT_OUT:
                ext = PO.draft_ext(r["payload"], space)
                if ext:
                    shares.append(F((ext & truth[r["payload"]["action"]]).bit_count(),
                                    ext.bit_count()))
        out[arm] = {"answers": len(shares),
                    "mean": frac(sum(shares, F(0)) / len(shares)) if shares else None,
                    "right_at_every_point": sum(1 for x in shares if x == 1)}
    return out


def the_seven(rows: list[dict]) -> dict[str, Any]:
    at: dict[str, dict[str, Counter]] = {}
    for r in selected(rows, prompts.ARMS, plan.ONCALL, WITH_ONCALL):
        at.setdefault(str(r["ticket"]), {}).setdefault(r["arm"], Counter())[
            r["class"] if r.get("valid") else "invalid"] += 1
    return {t: {a: dict(c) for a, c in sorted(v.items())}
            for t, v in sorted(at.items(), key=lambda x: int(x[0]))}


def beside(rows: list[dict], sample: dict) -> dict[str, Any]:
    """`v` and `r` beside `PLAN_CAUSE.md`'s, and `v` beside `PLAN_HALVES.md`'s, over
    both passes, pooled and by ticket. Reported, never adjudicated."""
    refs = sample["references"]

    def theirs(xs_by_ticket: dict[str, list[dict]]) -> dict[str, list[int]]:
        out = {}
        for t, xs in xs_by_ticket.items():
            passes = [x for x in xs if x["session"] in PASSES and x["valid"]]
            right = [x for x in passes if x["class"] not in RIGHT_OUT]
            out[t] = [sum(x["right_queue"] for x in passes), len(passes),
                      sum(x["class"] == WHOLE for x in right), len(right)]
        return out

    def pooled(by: dict[str, list[int]]) -> dict[str, Any]:
        k, v, h, n = (sum(x[i] for x in by.values()) for i in range(4))
        return {"Q": frac(F(k, v)) if v else None, "W": frac(F(h, n)) if n else None}

    out = {}
    for name, arm, xs in (("v_beside_cause", "v", refs["cause"]["v"]),
                          ("r_beside_cause", "r", refs["cause"]["r"]),
                          ("v_beside_halves", "v", refs["halves_v"])):
        th = theirs(xs)
        q = tally_q(rows, (arm,), plan.TICKETS, PASSES)[arm]
        w = tally(rows, (arm,), plan.TICKETS, PASSES)[arm]
        out[name] = {"today": ratios(rows, arm, plan.TICKETS, PASSES), "then": pooled(th),
                     "by_ticket": {str(t): {"today": q[t] + w[t], "then": th.get(str(t))}
                                   for t in plan.TICKETS}}
    return out


def by_ticket(rows: list[dict]) -> dict[str, Any]:
    """Each arm's counts at each ticket, both passes: right-queue answers over
    valid ones, and whole answers over right-queue ones."""
    q = tally_q(rows, prompts.ARMS, plan.TICKETS, PASSES)
    w = tally(rows, prompts.ARMS, plan.TICKETS, PASSES)
    return {str(t): {a: {"right_queue": q[a][t][0], "valid": q[a][t][1],
                         "whole": w[a][t][0], "right_queue_rules": w[a][t][1]}
                     for a in prompts.ARMS} for t in plan.TICKETS}


def rows_within(rows: list[dict], key: Callable[[int], str]) -> dict[str, Any]:
    """`DE-b` to `DE-f`'s statistics within each group of tickets a key makes.
    Values only: no line, no error and no verdict is read within a group."""
    groups: dict[str, list[int]] = {}
    for t in plan.TICKETS:
        groups.setdefault(key(t), []).append(t)
    out = {}
    for k, ts in sorted(groups.items()):
        got = {}
        for rid in ("DE-b", "DE-c", "DE-d", "DE-e", "DE-f"):
            tal = TALLIES[RATIO[rid]](rows, tuple(COEFFS[rid]), tuple(ts), PASSES)
            got[rid] = frac(contrast(COEFFS[rid], tal)[0])
        out[k] = {"tickets": len(ts), **got}
    return out


def names_a_queue(rows: list[dict]) -> dict[str, Any]:
    """By arm, the valid answers whose action is not one of the eight queues."""
    return {arm: sum(1 for r in rows if r["arm"] == arm and r.get("valid")
                     and not r.get("names_a_queue")) for arm in prompts.ARMS}


def reported(rows: list[dict], records: dict[str, dict], sample: dict) -> dict[str, Any]:
    tickets = sample["tickets"]
    valid = {a: [r for r in rows if r["arm"] == a and r.get("valid")
                 and r["session"] in PASSES] for a in prompts.ARMS}
    t7 = tally_a(rows, prompts.ARMS, plan.ONCALL, WITH_ONCALL)
    other_g, _ = contrast({"q": F(1), "v": F(-1)}, t7)
    return {
        "ratios": {a: {"pooled": ratios(rows, a, plan.TICKETS, PASSES),
                       "W_ticket_weighted": frac(ticket_weighted(
                           tally(rows, (a,), plan.TICKETS, PASSES)[a])),
                       "by_pass": {s: ratios(rows, a, plan.TICKETS, (s,)) for s in PASSES},
                       "at_the_seven": ratios(rows, a, plan.ONCALL, WITH_ONCALL)}
                   for a in prompts.ARMS},
        "DE_g_under_q": frac(other_g),
        "classes": {a: dict(Counter(r["class"] for r in valid[a])) for a in prompts.ARMS},
        "breadth": breadths(rows),
        "to_the_rule": to_the_rule(rows),
        "wrong_queue_places": wrong_queue_places(rows, tickets),
        "declarations": declarations(rows),
        "codes_by_class": codes_by_class(rows),
        "agreement_between_the_passes": agreement(rows),
        "the_seven": the_seven(rows),
        "by_governing_rule": by_key(rows, lambda t: tickets[str(t)]["governing"]),
        "by_queue": by_key(rows, lambda t: tickets[str(t)]["queue"]),
        "by_decided_queue": by_key(rows, lambda t: tickets[str(t)]["error"]["queue"]),
        "by_the_errors_provider": by_key(rows, lambda t: tickets[str(t)]["provider"]),
        "by_whether_the_base_held_a_right_rule": by_key(
            rows, lambda t: "held" if tickets[str(t)]["held_a_right_rule"] else "none"),
        "by_the_rules_relation": by_key(rows, lambda t: tickets[str(t)]["relation"]),
        "rows_within": {
            "the_errors_provider": rows_within(rows, lambda t: tickets[str(t)]["provider"]),
            "whether_the_base_held_a_right_rule": rows_within(
                rows, lambda t: "held" if tickets[str(t)]["held_a_right_rule"] else "none"),
            "the_rules_relation": rows_within(rows, lambda t: tickets[str(t)]["relation"])},
        "by_ticket": by_ticket(rows),
        "precision": precision(rows),
        "beside": beside(rows, sample),
        "valid_answers_naming_no_queue": names_a_queue(rows),
        "calls": calls(records),
    }


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def score(records: dict[str, dict], sample: dict) -> dict[str, Any]:
    rows = classed_rows(records, sample["tickets"])
    verdicts = {"DE-a": de_a(rows, sample["references"]["de_a_comparator"])}
    for rid in ("DE-b", "DE-c", "DE-d", "DE-e", "DE-f", "DE-g"):
        verdicts[rid] = contrast_row(rid, rows)
    return {"verdicts": verdicts, "DE-h": reported(rows, records, sample)}


def read_records(design: population.Design) -> dict[str, dict]:
    """The passes and the rarest queue's session, each under this protocol and
    holding its session's asks."""
    out = {}
    for s in WITH_ONCALL:
        path = plan.ask_path(s)
        if not path.exists():
            sys.exit(f"\nREFUSED: no record of {s} at {path}; nothing was written.\n")
        rec = json.loads(path.read_text())
        wrong = dask.under_protocol(rec)
        if wrong:
            sys.exit(f"\nREFUSED: {path} was not produced under this protocol: "
                     f"{sorted(wrong)}; nothing was written.\n")
        if sorted(r["id"] for r in rec["rows"]) != sorted(design.sessions[s]):
            sys.exit(f"\nREFUSED: {path} does not hold its session's asks; nothing was "
                     "written.\n")
        out[s] = rec
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage C of PLAN_DECIDED.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run DE-g1 to DE-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("decided/score.py writes Stage C")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    ok, why = dask.sample_matches(checks.design)
    if not ok:
        sys.exit(f"\nREFUSED: {why}; nothing was written.\n")
    sample = json.loads(plan.sample_path().read_text())
    records = read_records(checks.design)
    scored = score(records, sample)
    record = {"_env": environment(), "plan": str(plan.PLAN), "stage": "C",
              "signature": gate, "gates": checks.summary(),
              "sources": {s: str(plan.ask_path(s)) for s in WITH_ONCALL}, **scored}
    plan.score_path().parent.mkdir(parents=True, exist_ok=True)
    plan.score_path().write_text(json.dumps(record, indent=2, default=str))
    for rid, v in scored["verdicts"].items():
        print(f"  {rid}  {v['verdict']}{', thin' if v.get('thin') else ''}")
    print(f"\n-> {plan.score_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
