"""
Stage C of `PLAN_DEFAULT.md`: the six adjudications, and `DF-g`. Free, and gated:
it writes nothing while the plan is unsigned.

WHAT IT READS. Stage B's three records, the passes and the defaults' session, and
Stage A's record, whose design they must hold and whose tickets, `DF-a`
comparator and causes it reads. Every valid answer is classed by
`whole/paragraph.py`'s `classed`, which is `placement/cost.py`'s `draft_class`,
as `PLAN_CAUSE.md`'s Stage C classed it, and every right-queue answer is coded
by `cause/narrow.py`'s codebook, called and not edited, for `DF-g` alone (§0).

VALIDITY IS §0's, `plan.valid`, the one the asker's flag reads: the call came
back, after its retries, with a payload that parses, from the pinned provider. An
empty object is valid, and classed *no rule*.

THE STATISTICS ARE §0's, and every one is a ratio of integer counts, or a
difference or a minimum of such ratios, compared with its line exactly.

  - `A_x` over a selection of answers is `H_x / V_x`: `V_x` counts arm `x`'s valid
    answers, `H_x` those classed *whole*. So an answer of the wrong queue, or
    with no rule, counts against the arm.
  - `W_x` is `H_x / R_x`, `R_x` the valid answers of the right queue that name a
    valid rule. Only `DF-a` reads it.
  - `DF-b`, `DF-c` and `DF-d` read both passes and the defaults' session at `T_D`;
    `DF-e` the same at `H29`'s tickets of `T_D`; `DF-f` both passes at `T_O`.
  - `DF-a` is the mean over tickets of `i`'s `W` at the ticket, both passes, less
    `PLAN_CAUSE.md`'s `i` there, over its two passes.

THE ERROR, *THIN* AND NO VALUE ARE §0's, settled there and not here.

  - **The standard error is clustered by ticket.** For `Σ c_x S_x`, ticket `t`
    contributes `u_t = Σ c_x (n_{x,t} − S_x d_{x,t}) / D_x`, and the variance is
    `C/(C−1) · Σ u_t²` over the row's `C` tickets. `halves.score.contrast`
    computes it, called. `DF-a`'s is its mean's. `DF-f`'s is the error of the
    contrast that attains its minimum.
  - **A verdict is *thin*** when the statistic lies within one standard error of
    its line, or of the nearer edge of `DF-a`'s band; or when one session alone
    puts it on the other side: a pass, or for the rows at `T_D` and at `H29`'s
    tickets the defaults' session; or, for `DF-b`, `DF-c` and `DF-d`, when
    leaving out one default's tickets does, and for `DF-e`, one of `H29`'s
    tickets.
  - **A row has no value** when more than a twentieth of the answers it reads
    are invalid; `DF-a` with fewer than 50 tickets; `DF-c` and `DF-d` when
    `A_eᴰ − A_iᴰ` is a tenth or less; `DF-e` when `A_eᴴ²⁹ − A_iᴴ²⁹` is.

    python3 -m default.score --dry-run   # the checks; writes nothing
    PYTHONHASHSEED=0 python3 -m default.score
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

from harness.dsl import OPS
from harness.provenance import describe, environment

from cause import narrow
from halves import score as hscore
from placement import oncall as PO
from reasoned_loop import score as rl_score
from whole import paragraph as W
from whole import references

from . import ask as dask
from . import gates, plan, population, prompts

F = Fraction
HOLDS, REFUTED, NO_VALUE = rl_score.HOLDS, rl_score.REFUTED, rl_score.NO_VALUE
frac = rl_score.frac
WHOLE = "whole"
NO_RULE = "no_rule"
RIGHT_OUT = W.RIGHT_OUT
PASSES = plan.PASSES
WITH_DEFAULTS = PASSES + ("defaults",)
RULE_ID = re.compile(r"^H\d\d$")
SPLIT = ("H08", "H28", "H29")      # the defaults that govern tickets, which thin leaves out in turn
DEEPINFRA_GROUPS = ("placement", "whole_v1c", "whole_v1d", "impasse", "reported")

# `PLAN_HALVES.md`'s, called: the selection, the tally of W, the share, the
# contrast and its clustered error, the share of invalid answers, the breadths
# and the calls. Each reads the rows it is handed and nothing of that plan.
selected, tally, share, contrast = hscore.selected, hscore.tally, hscore.share, hscore.contrast
invalid_share, ticket_weighted = hscore.invalid_share, hscore.ticket_weighted
breadths, calls = hscore.breadths, hscore.calls

MIDPOINT = {"i": F(-1, 2), "e": F(-1, 2)}
COEFFS: dict[str, dict[str, Fraction]] = {
    "DF-b": {"e": F(1), "i": F(-1)},
    "DF-c": {"n": F(1), **MIDPOINT},
    "DF-d": {"s": F(1), **MIDPOINT},
    "DF-e": {"n": F(1), **MIDPOINT},
}
GAP = COEFFS["DF-b"]
DF_F_ARMS = ("n", "s")


def holds(rid: str, x: Fraction) -> bool:
    """§0's side of the line."""
    line, side = plan.LINES[rid], plan.SIDES[rid]
    if side == ">=":
        return x >= line
    if side == ">":
        return x > line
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

def refused_by_the_dsl(payload: Any) -> bool:
    """Whether a draft names a condition whose operator the DSL refuses, one
    outside `harness.dsl.OPS`.

    `placement/oncall.py`'s `draft_ext` declares an extension of None for *"one
    the DSL refuses"*, and `placement/cost.py`'s `draft_class` classes such a
    draft *no rule*. An operator outside `OPS` never reaches that `except`:
    `rung2/engine2.py`'s `condition_mask` raises `AssertionError` first. No
    closed record held one, and Stage C's first launch, on 2026-12-04, stopped on
    one before it wrote or printed a row. This keeps the contract the two
    functions declare without editing either: such a draft is classed *no
    rule*, as §0's classes say, and it stays valid."""
    conds = payload.get("conditions") if isinstance(payload, dict) else None
    return isinstance(conds, list) and any(isinstance(c, dict) and c.get("op") not in OPS
                                           for c in conds)


def classed_rows(records: dict[str, dict], tickets: dict[str, dict] | None = None
                 ) -> list[dict[str, Any]]:
    """Every answer of the sessions, valid as §0 reads it, with its class when it
    is valid, whether it names its governing rule's queue, and `cause/narrow.py`'s
    codes when it names the right queue and a valid rule. The asker's flag is
    kept as `valid_as_recorded`. A draft with an operator the DSL refuses is
    classed *no rule* (`refused_by_the_dsl`)."""
    out = []
    for session, rec in records.items():
        for r in rec["rows"]:
            ok = plan.valid(r.get("failure"), r.get("payload"), r.get("served_by"))
            c = ((NO_RULE if refused_by_the_dsl(r.get("payload"))
                  else W.classed(r["ticket"], r.get("payload"))) if ok else None)
            gov = (tickets or {}).get(str(r["ticket"])) or {}
            codes = None
            if ok and c not in RIGHT_OUT and gov:
                codes = {"INSIDE": narrow.inside(r.get("reasoning"), gov["governing"]) is not None,
                         "CONTAINER": narrow.container(r.get("reasoning")) is not None}
            action = r["payload"].get("action") if ok else None
            out.append({**r, "session": session, "valid_as_recorded": r.get("valid"),
                        "valid": ok, "class": c, "codes": codes,
                        "right_queue": bool(ok and gov and action == gov.get("queue"))})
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


def tally_q(rows: list[dict], arms, tickets, sessions) -> dict[str, dict[int, list[int]]]:
    """`k` and `v` by arm and ticket: the valid answers, and those naming the
    governing rule's queue, whatever their conditions."""
    out = {a: {t: [0, 0] for t in tickets} for a in arms}
    for r in selected(rows, arms, tickets, sessions):
        if r.get("valid"):
            out[r["arm"]][r["ticket"]][1] += 1
            out[r["arm"]][r["ticket"]][0] += bool(r.get("right_queue"))
    return out


# ---------------------------------------------------------------------------
# Where each row reads
# ---------------------------------------------------------------------------

def defaults_by_rule(tickets: dict[str, dict]) -> dict[str, tuple[int, ...]]:
    """`T_D`'s tickets, by the default that governs each, read off Stage A's
    record."""
    return {d: tuple(t for t in plan.DEFAULTS if tickets[str(t)]["governing"] == d)
            for d in SPLIT}


def t_o() -> tuple[int, ...]:
    return tuple(t for t in plan.TICKETS if t not in set(plan.DEFAULTS))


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


def contrast_row(rid: str, rows: list[dict], tickets: dict[str, dict]) -> dict[str, Any]:
    """`DF-b` to `DF-e`: a contrast of `A`, its error, *thin* and no value."""
    coeffs = COEFFS[rid]
    by_rule = defaults_by_rule(tickets)
    at = by_rule["H29"] if rid == "DF-e" else tuple(plan.DEFAULTS)
    arms = tuple(coeffs)
    tal = tally_a(rows, arms, at, WITH_DEFAULTS)
    value, se = contrast(coeffs, tal)
    parts: dict[str, Any] = {"tickets": len(at),
                             "shares": {a: frac(share(tal[a])) for a in arms}}
    bad = invalid_share(rows, arms, at, WITH_DEFAULTS)
    parts["invalid_share"] = frac(bad)
    if bad is None or bad > plan.MAX_INVALID_SHARE:
        return verdict(rid, None, None, False, "more than a twentieth of its answers invalid",
                       **parts)
    if rid != "DF-b":
        gap, _ = contrast(GAP, tally_a(rows, ("e", "i"), at, WITH_DEFAULTS))
        parts["gap"] = frac(gap)
        if gap is None or gap <= plan.DF_MIN_GAP:
            return verdict(rid, None, None, False, "the gap A_e − A_i is a tenth or less",
                           **parts)
    if value is None:
        return verdict(rid, None, None, False, "an arm has no valid answer", **parts)
    thin = se is not None and float(distance(rid, value)) < se
    by_session = {}
    for s in WITH_DEFAULTS:
        v, _ = contrast(coeffs, tally_a(rows, arms, at, (s,)))
        by_session[s] = frac(v)
        thin |= v is not None and holds(rid, v) != holds(rid, value)
    parts["by_session"] = by_session
    left_out: dict[str, Any] = {}
    if rid == "DF-e":
        for t in at:
            rest = tuple(x for x in at if x != t)
            v, _ = contrast(coeffs, tally_a(rows, arms, rest, WITH_DEFAULTS))
            left_out[str(t)] = frac(v)
            thin |= v is not None and holds(rid, v) != holds(rid, value)
        parts["leaving_one_ticket_out"] = left_out
    else:
        for d, ts in by_rule.items():
            rest = tuple(x for x in at if x not in set(ts))
            v, _ = contrast(coeffs, tally_a(rows, arms, rest, WITH_DEFAULTS))
            left_out[d] = frac(v)
            thin |= v is not None and holds(rid, v) != holds(rid, value)
        parts["leaving_one_default_out"] = left_out
    return verdict(rid, value, se, thin, None, **parts)


def df_f_value(rows: list[dict], sessions) -> tuple[Fraction | None, float | None, str | None]:
    """`min(A_nᴼ, A_sᴼ) − A_iᴼ`, the arm that attains it, and that contrast's error."""
    best: tuple[Fraction, float | None, str] | None = None
    for arm in DF_F_ARMS:
        v, se = contrast({arm: F(1), "i": F(-1)}, tally_a(rows, (arm, "i"), t_o(), sessions))
        if v is None:
            return None, None, None
        if best is None or v < best[0]:
            best = (v, se, arm)
    return best


def df_f(rows: list[dict]) -> dict[str, Any]:
    value, se, arm = df_f_value(rows, PASSES)
    bad = invalid_share(rows, ("i",) + DF_F_ARMS, t_o(), PASSES)
    parts: dict[str, Any] = {"tickets": len(t_o()), "invalid_share": frac(bad),
                             "attained_by": arm,
                             "shares": {a: frac(share(tally_a(rows, (a,), t_o(), PASSES)[a]))
                                        for a in ("i",) + DF_F_ARMS}}
    if bad is None or bad > plan.MAX_INVALID_SHARE:
        return verdict("DF-f", None, None, False, "more than a twentieth of its answers invalid",
                       **parts)
    if value is None:
        return verdict("DF-f", None, None, False, "an arm has no valid answer", **parts)
    thin = se is not None and float(distance("DF-f", value)) < se
    by_pass = {}
    for s in PASSES:
        v, _, _ = df_f_value(rows, (s,))
        by_pass[s] = frac(v)
        thin |= v is not None and holds("DF-f", v) != holds("DF-f", value)
    return verdict("DF-f", value, se, thin, None, by_pass=by_pass, **parts)


def df_a_value(rows: list[dict], comparator: dict[str, dict], sessions
               ) -> tuple[Fraction | None, float | None, int]:
    tal = tally(rows, ("i",), plan.TICKETS, sessions)["i"]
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


def df_a(rows: list[dict], comparator: dict[str, dict]) -> dict[str, Any]:
    value, se, c = df_a_value(rows, comparator, PASSES)
    bad = invalid_share(rows, ("i",), plan.TICKETS, PASSES)
    parts: dict[str, Any] = {"tickets": c, "invalid_share": frac(bad)}
    if bad is None or bad > plan.MAX_INVALID_SHARE:
        return verdict("DF-a", None, None, False, "more than a twentieth of its answers invalid",
                       **parts)
    if c < plan.DF_A_MIN_TICKETS:
        return verdict("DF-a", None, None, False, "fewer than 50 tickets", **parts)
    thin = se is not None and float(distance("DF-a", value)) < se
    by_pass = {}
    for s in PASSES:
        v, _, _ = df_a_value(rows, comparator, (s,))
        by_pass[s] = frac(v)
        thin |= v is not None and holds("DF-a", v) != holds("DF-a", value)
    return verdict("DF-a", value, se, thin, None, by_pass=by_pass, **parts)


# ---------------------------------------------------------------------------
# DF-g: what the drafter could not band
# ---------------------------------------------------------------------------

def ratios(rows: list[dict], arm: str, tickets, sessions) -> dict[str, Any]:
    return {"A": frac(share(tally_a(rows, (arm,), tickets, sessions)[arm])),
            "W": frac(share(tally(rows, (arm,), tickets, sessions)[arm])),
            "Q": frac(share(tally_q(rows, (arm,), tickets, sessions)[arm]))}


def by_key(rows: list[dict], key: Callable[[int], str]) -> dict[str, Any]:
    """Each arm's `A`, `W` and `Q` over both passes, by a key of the ticket."""
    keys: dict[str, list[int]] = {}
    for t in plan.TICKETS:
        keys.setdefault(key(t), []).append(t)
    return {k: {a: ratios(rows, a, ts, PASSES) for a in prompts.ARMS}
            for k, ts in sorted(keys.items())}


def agreement(rows: list[dict]) -> dict[str, Any]:
    """By arm, how often a prompt's two answers in the passes share a class, and
    at `T_D` how often its six share one, with the share of its modal class."""
    out: dict[str, Any] = {}
    for arm in prompts.ARMS:
        two: dict[int, dict[str, str]] = {}
        six: dict[int, list[str]] = {}
        for r in rows:
            if r["arm"] != arm or not r.get("valid"):
                continue
            if r["session"] in PASSES:
                two.setdefault(r["ticket"], {})[r["session"]] = r["class"]
            if r["ticket"] in set(plan.DEFAULTS) and r["session"] in WITH_DEFAULTS:
                six.setdefault(r["ticket"], []).append(r["class"])
        both = [v for v in two.values() if len(v) == 2]
        full = [v for v in six.values() if len(v) == 2 + plan.DEFAULTS_REPEATS]
        modal = sum(Counter(v).most_common(1)[0][1] for v in full)
        out[arm] = {"prompts": len(both),
                    "same_class": sum(1 for v in both if v["pass1"] == v["pass2"]),
                    "at_T_D_prompts_with_six": len(full),
                    "at_T_D_all_six_alike": sum(1 for v in full if len(set(v)) == 1),
                    "at_T_D_modal_share": frac(F(modal, sum(len(v) for v in full)))
                    if full else None}
    return out


def by_default(rows: list[dict], tickets: dict[str, dict]) -> dict[str, Any]:
    """`DF-c`'s and `DF-d`'s statistics at each default's tickets, and `DF-e`'s
    for `s`; and `n` against `s` at `T_D`."""
    out: dict[str, Any] = {}
    for d, ts in defaults_by_rule(tickets).items():
        out[d] = {rid: frac(contrast(COEFFS[rid], tally_a(rows, tuple(COEFFS[rid]), ts,
                                                           WITH_DEFAULTS))[0])
                  for rid in ("DF-c", "DF-d")}
    h29 = defaults_by_rule(tickets)["H29"]
    s_at_h29, se = contrast(COEFFS["DF-d"], tally_a(rows, tuple(COEFFS["DF-d"]), h29,
                                                   WITH_DEFAULTS))
    n_less_s, se2 = contrast({"n": F(1), "s": F(-1)},
                             tally_a(rows, ("n", "s"), tuple(plan.DEFAULTS), WITH_DEFAULTS))
    out["DF-e_for_s"] = {"value": frac(s_at_h29), "se": se}
    out["A_n_less_A_s_at_T_D"] = {"value": frac(n_less_s), "se": se2}
    return out


def narrowings(rows: list[dict], tickets: dict[str, dict]) -> dict[str, Any]:
    """Every right-queue answer at `T_D` that is not whole, by whether it lies
    inside the governing region and whether it holds a rule of another queue, as
    `cause/narrow.py` reads them; and every whole answer that is wider than the
    region, by the listed rule whose region it writes, if any."""
    space, _, regions, _, queues = references._world()
    out: dict[str, Counter] = {}
    wider: dict[str, Counter] = {}
    for r in selected(rows, prompts.ARMS, plan.DEFAULTS, WITH_DEFAULTS):
        if not r.get("valid") or r["class"] in RIGHT_OUT:
            continue
        g = tickets[str(r["ticket"])]["governing"]
        ext = PO.draft_ext(r["payload"], space)
        if ext is None:
            continue
        if r["class"] == WHOLE:
            if ext != regions[g]:
                same = next((h for h in sorted(regions, key=lambda h: int(h[1:]))
                             if regions[h] == ext), "none")
                wider.setdefault(r["arm"], Counter())[same] += 1
            continue
        inside = ext & regions[g] == ext
        holds_none = not narrow.held(ext, g, regions, queues)
        out.setdefault(r["arm"], Counter())[
            f"{'inside' if inside else 'not_inside'}|"
            f"{'holds_none' if holds_none else 'holds_some'}"] += 1
    return {"not_whole": {a: dict(c) for a, c in sorted(out.items())},
            "wider_whole_by_rule": {a: dict(c) for a, c in sorted(wider.items())}}


def codes_by_class(rows: list[dict]) -> dict[str, Any]:
    """By arm and class, how many right-queue answers carry each of
    `cause/narrow.py`'s codes, at `T_D` and elsewhere, over every session. The
    sentences say what `CONTAINER` reads, so a reasoning that repeats them
    carries it by construction (§5)."""
    out: dict[str, dict[str, Counter]] = {}
    for r in rows:
        if not r.get("valid") or r["class"] in RIGHT_OUT or not r.get("codes"):
            continue
        where = "T_D" if r["ticket"] in set(plan.DEFAULTS) else "T_O"
        c = out.setdefault(r["arm"], {}).setdefault(f"{where}|{r['class']}", Counter())
        c["answers"] += 1
        for code, on in r["codes"].items():
            c[code] += bool(on)
    return {a: {k: dict(c) for k, c in sorted(v.items())} for a, v in sorted(out.items())}


def the_sentences_words(rows: list[dict]) -> dict[str, Any]:
    """How many reasonings repeat a sentence's own words, by arm: the phrase each
    sentence carries, read beside the codes (§0)."""
    marks = {"n": "siguen en pie", "s": "sigue ganando la contenida"}
    out = {}
    for arm in prompts.ARMS:
        xs = [r for r in rows if r["arm"] == arm and r.get("valid")]
        out[arm] = {"valid": len(xs),
                    **{f"repeats_{k}": sum(1 for r in xs if v in (r.get("reasoning") or ""))
                       for k, v in marks.items()}}
    return out


def declarations(rows: list[dict], tickets: dict[str, dict]) -> dict[str, Any]:
    """How many answers declare `beats` or `loses_to`, how many cite the manual's
    identifiers, and at `H08`'s and `H28`'s tickets how many whole answers declare
    a side against a rule the default crosses."""
    _, _, regions, _, queues = references._world()
    crossing = {d: {h for h in regions if h != d and queues[h] != queues[d]
                    and regions[h] & regions[d]
                    and regions[h] & regions[d] not in (regions[h], regions[d])}
                for d in ("H08", "H28")}
    out = {}
    for arm in prompts.ARMS:
        valid = [r for r in rows if r["arm"] == arm and r.get("valid")]
        sides = [r for r in valid if (r["payload"].get("beats") or r["payload"].get("loses_to"))]
        cites = [r for r in sides if any(RULE_ID.match(str(x)) for x in
                                         (r["payload"].get("beats") or [])
                                         + (r["payload"].get("loses_to") or []))]
        against: dict[str, list[int]] = {}
        for d in ("H08", "H28"):
            whole = [r for r in valid if r["class"] == WHOLE
                     and tickets[str(r["ticket"])]["governing"] == d]
            sided = [r for r in whole if {str(x) for x in (r["payload"].get("beats") or [])
                                          + (r["payload"].get("loses_to") or [])} & crossing[d]]
            against[d] = [len(sided), len(whole)]
        out[arm] = {"valid": len(valid), "declaring": len(sides), "citing_the_manual": len(cites),
                    "whole_declaring_against_a_crossing_rule": against}
    return out


def where_the_loops_met_an_impasse(rows: list[dict], causes: dict[str, dict]) -> dict[str, Any]:
    """Each row's statistic at the tickets of `T_D` a loop met at an impasse, and
    at those a DeepInfra loop did."""
    def met(groups) -> tuple[int, ...]:
        return tuple(t for t in plan.DEFAULTS
                     if any((causes.get(str(t)) or {}).get(g, {}).get("IMPASSE")
                            for g in groups))

    every = tuple({g for v in causes.values() for g in v})
    out = {}
    for name, ts in (("any_loop", met(every)), ("a_deepinfra_loop", met(DEEPINFRA_GROUPS))):
        out[name] = {"tickets": len(ts),
                     **{rid: frac(contrast(COEFFS[rid], tally_a(rows, tuple(COEFFS[rid]), ts,
                                                                 WITH_DEFAULTS))[0])
                        for rid in ("DF-b", "DF-c", "DF-d")}}
    return out


def beside_the_references(rows: list[dict], sample: dict) -> dict[str, Any]:
    """`i` and `e` beside `PLAN_CAUSE.md`'s, ticket by ticket, and `e` beside
    `PLAN_HALVES.md`'s at `T_D`, as `A` over both passes. Reported, never
    adjudicated."""
    refs = sample["references"]
    out: dict[str, Any] = {}
    for arm in ("i", "e"):
        tal = tally_a(rows, (arm,), plan.TICKETS, PASSES)[arm]
        theirs = refs["cause"][arm]
        out[f"{arm}_beside_cause"] = {
            str(t): {"today": tal[t],
                     "cause": [sum(1 for x in theirs.get(str(t), [])
                                   if x["valid"] and x["class"] == WHOLE),
                               sum(1 for x in theirs.get(str(t), []) if x["valid"])]}
            for t in plan.TICKETS}
    tal = tally_a(rows, ("e",), plan.DEFAULTS, PASSES)["e"]
    out["e_beside_halves_at_T_D"] = {
        str(t): {"today": tal[t],
                 "halves": [sum(1 for x in refs["halves_e_at_T_D"].get(str(t), [])
                                if x["valid"] and x["class"] == WHOLE),
                            sum(1 for x in refs["halves_e_at_T_D"].get(str(t), [])
                                if x["valid"])]}
        for t in plan.DEFAULTS}
    return out


def reported(rows: list[dict], records: dict[str, dict], sample: dict) -> dict[str, Any]:
    tickets = sample["tickets"]
    valid = {a: [r for r in rows if r["arm"] == a and r.get("valid")] for a in prompts.ARMS}
    return {
        "pooled": {a: {"T": ratios(rows, a, plan.TICKETS, PASSES),
                       "T_D": ratios(rows, a, plan.DEFAULTS, WITH_DEFAULTS),
                       "T_O": ratios(rows, a, t_o(), PASSES)} for a in prompts.ARMS},
        "by_session": {a: {s: ratios(rows, a, plan.DEFAULTS if s == "defaults"
                                     else plan.TICKETS, (s,))
                           for s in WITH_DEFAULTS} for a in prompts.ARMS},
        "by_group": by_key(rows, lambda t: tickets[str(t)]["group"]),
        "by_governing_rule": by_key(rows, lambda t: tickets[str(t)]["governing"]),
        "by_queue": by_key(rows, lambda t: tickets[str(t)]["queue"]),
        "at_T_D_by_ticket": {a: {str(t): c for t, c in
                                 tally_a(rows, (a,), plan.DEFAULTS, WITH_DEFAULTS)[a].items()}
                             for a in prompts.ARMS},
        "by_default": by_default(rows, tickets),
        "classes": {a: dict(Counter(r["class"] for r in valid[a])) for a in prompts.ARMS},
        "breadth": breadths(rows),
        "narrowings": narrowings(rows, tickets),
        "codes_by_class": codes_by_class(rows),
        "the_sentences_words": the_sentences_words(rows),
        "declarations": declarations(rows, tickets),
        "agreement": agreement(rows),
        "where_the_loops_met_an_impasse": where_the_loops_met_an_impasse(
            rows, sample["references"]["causes"]),
        "beside_the_references": beside_the_references(rows, sample),
        "valid_answers_naming_no_queue": {a: sum(1 for r in valid[a]
                                                 if not r.get("names_a_queue"))
                                          for a in prompts.ARMS},
        "valid_answers_with_an_operator_the_dsl_refuses": {
            a: sum(1 for r in valid[a] if refused_by_the_dsl(r.get("payload")))
            for a in prompts.ARMS},
        "calls": calls(records),
    }


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def score(records: dict[str, dict], sample: dict) -> dict[str, Any]:
    tickets = sample["tickets"]
    rows = classed_rows(records, tickets)
    comparator = sample["references"]["df_a_comparator"]
    verdicts = {"DF-a": df_a(rows, comparator)}
    for rid in ("DF-b", "DF-c", "DF-d", "DF-e"):
        verdicts[rid] = contrast_row(rid, rows, tickets)
    verdicts["DF-f"] = df_f(rows)
    return {"verdicts": verdicts, "DF-g": reported(rows, records, sample)}


def read_records(design: population.Design) -> dict[str, dict]:
    """The passes and the defaults' session, each under this protocol and
    holding its session's asks."""
    out = {}
    for s in WITH_DEFAULTS:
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
    ap = argparse.ArgumentParser(description="Stage C of PLAN_DEFAULT.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run DF-g1 to DF-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("default/score.py writes Stage C")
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
              "sources": {s: str(plan.ask_path(s)) for s in WITH_DEFAULTS}, **scored}
    plan.score_path().parent.mkdir(parents=True, exist_ok=True)
    plan.score_path().write_text(json.dumps(record, indent=2, default=str))
    for rid, v in scored["verdicts"].items():
        print(f"  {rid}  {v['verdict']}{', thin' if v.get('thin') else ''}")
    print(f"\n-> {plan.score_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
