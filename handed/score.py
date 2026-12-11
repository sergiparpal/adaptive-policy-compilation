"""
Stage C of `PLAN_HANDED.md`: scoring, and the six adjudications (§10). **Free,
and gated**: it refuses while §0 is unsigned, because what the gate protects is
the order of events, not money (§11 of the plan).

THE ROWS ARE §0's, AND ALL OF THEIR TERMS ARE SETTLED THERE, NOT HERE.

  HD-a  the median over `l`'s runs of `repair(B)`; holds at or above 1/2.
  HD-b  the same over `d`'s runs; holds at or above 1/2.
  HD-c  the same over `c`'s runs; holds below 1/2.
  HD-d  of the nine runs, the number whose `harm(B)` is at most 1/1000 of the
        134,400 points; holds at five or more. No value under seven complete
        runs. Thin at exactly five or exactly four.
  HD-e  the median over `l`'s runs of `space(B)`, less the median over the same
        runs of `space(A_l)`; holds at or above 0. The same runs are the complete
        `l` runs whose `A_l` has a valid answer, and under two there is no
        value. Thin when any one of those runs' `space(B)`, put in place of its
        median, or any one's `space(A_l)`, put in place of its, puts the
        difference on the other side of the line.
  HD-f  `am_c`: over `c`'s complete runs pooled, the share of the first-call
        drafts at ERROR escalations at gap tickets that name a queue, naming
        `ACCOUNT_MANAGER`; holds below 1/2. No value under three such drafts.
        Thin when leaving out any one of `c`'s runs puts the share on the other
        side.

A verdict on one arm's median is thin when any one of the arm's runs, put in
place of the median, puts the statistic on the other side of its line. An arm
with fewer than two complete runs leaves the rows that read it without value.
Every statistic is a fraction of counts, compared with its line exactly, and
written beside its decimal.

`HD-g` is reported and adjudicates nothing.

**What it reads.** The runs' records, the at-once session's and the smoke
runs'. It rebuilds every `B` from its record through `handed/seed.py`, which
holds it to the record's rules and edge log. It reads the truth only to score.

    python3 -m handed.score --dry-run   # HD-g1 to HD-g3; writes nothing
    PYTHONHASHSEED=0 python3 -m handed.score
"""

from __future__ import annotations

import argparse
import collections
import json
import sys
from fractions import Fraction
from typing import Any, Callable

from harness.domain import ACTIONS
from harness.dsl import Condition
from harness.provenance import describe, environment

from edges.rebuild import edges_by_birth
from manual import compile as C
from manual import instrument as MI
from reasoned_loop import score as rl_score
from rung2.engine2 import EDGE_OK, PriorityEngine

from . import gates, plan, references, seed

F = Fraction
HOLDS, REFUTED, NO_VALUE = rl_score.HOLDS, rl_score.REFUTED, rl_score.NO_VALUE
frac = rl_score.frac
median = rl_score.median
GAP_TICKETS = tuple(w[0] for w in plan.DECLARED["seed"]["wrong"])


def holds(rid: str, x: Fraction) -> bool:
    line, at = plan.LINES[rid], plan.SIDES[rid]
    return x >= line if at == ">=" else x < line


# ---------------------------------------------------------------------------
# The masks
# ---------------------------------------------------------------------------

def masks() -> dict[str, int]:
    """`K`, `G`, the gap at 8 and at 9, and the keyword half."""
    k, g = references.seed_masks()
    return {"K": k, "G": g,
            "G8": g & references.mask_of([("prior_tickets_30d", "eq", 8)]),
            "G9": g & references.mask_of([("prior_tickets_30d", "eq", 9)]),
            "keyword": references.mask_of([("has_security_keyword", "eq", True)])}


def draft_mask(payload: Any) -> int | None:
    """A draft's extension over the space, or None where the DSL refuses its
    conditions or it has none: such a draft is no rule."""
    if not isinstance(payload, dict):
        return None
    conds = payload.get("conditions")
    if not isinstance(conds, list) or not conds:
        return None
    try:
        return references.space().extension([Condition(**c) for c in conds])
    except Exception:              # an operator, attribute or value the DSL refuses
        return None


def breadth(ext: int | None, decided_by: int | None, m: dict[str, int]) -> str:
    """A draft against `H14`'s region (§0, `HD-g`): whole at 8, whole at 9,
    nested in the rule that decided, other; `no rule` where it has none."""
    if ext is None:
        return "no rule"
    if ext & m["G"] == m["G"]:
        return "whole at 8"
    if ext & m["G9"] == m["G9"]:
        return "whole at 9"
    if decided_by is not None and ext & ~decided_by == 0:
        return "nested in the rule that decided"
    return "other"


# ---------------------------------------------------------------------------
# One run, read
# ---------------------------------------------------------------------------

def complete(record: dict[str, Any]) -> bool:
    """§0: a run reaches case 2,000, or the cap."""
    return (len(record.get("records") or []) == plan.N
            or len(record.get("escalations") or []) >= plan.MAX_ESCALATIONS)


def first_calls(record: dict[str, Any], engine: PriorityEngine,
                m: dict[str, int]) -> list[dict[str, Any]]:
    """Every first-call draft at an ERROR escalation at a gap ticket."""
    rows = {r["idx"]: r for r in record.get("records") or []}
    out = []
    for esc in record.get("escalations") or []:
        if esc["kind"] != plan.ERROR or esc["idx"] not in GAP_TICKETS:
            continue
        calls = esc.get("calls") or []
        first = calls[0] if calls else {}
        payload = None if first.get("failure") else first.get("payload")
        action = payload.get("action") if isinstance(payload, dict) else None
        decided = rows.get(esc["idx"], {}).get("engine_rule")
        out.append({"idx": esc["idx"], "queue": action if action in ACTIONS else None,
                    "names_a_queue": action in ACTIONS,
                    "empty_object": payload == {},
                    "breadth": breadth(draft_mask(payload),
                                       engine.ext.get(decided) if decided else None, m),
                    "decided_by": decided, "verdict": esc["verdict"],
                    "born": esc.get("rule_id")})
    return out


def surfaces(engine: PriorityEngine, m: dict[str, int]) -> dict[str, Any]:
    """`B` on the space, whole and on each keyword half, and on the arrivals,
    with the recall of every queue."""
    def counts(sp: dict[str, Any], n: int) -> dict[str, Any]:
        return {"right": sp["correct"], "of": n, "share": frac(F(sp["correct"], n)),
                "recall": {q: [v["right"], v["of"]] for q, v in sp["recall"].items()}}

    whole = MI.over_space(engine)
    kw = MI.over_space(engine, m["keyword"])
    rest = MI.over_space(engine, references.everything() & ~m["keyword"])
    corp = MI.over_corpus(engine)
    return {"space": counts(whole, plan.SPACE_POINTS),
            "keyword": counts(kw, m["keyword"].bit_count()),
            "no_keyword": counts(rest, plan.SPACE_POINTS - m["keyword"].bit_count()),
            "corpus": {"right": corp["correct"], "of": corp["n"],
                       "share": frac(F(corp["correct"], corp["n"])),
                       "conflict": corp["conflict"], "impasse": corp["impasse"],
                       "recall": {q: [v["right"], v["of"]] for q, v in corp["recall"].items()}}}


def births(record: dict[str, Any], m: dict[str, int]) -> tuple[PriorityEngine, list[dict]]:
    """`B`, rebuilt from the record and held to it, and every birth: what its
    round listed, its sides beside the policy's, the edges refused, and what it
    repaired and harmed, with the kept points it lost by the edge whose shared
    region holds them."""
    corpus = list(MI.corpus())
    esc = {e["idx"]: e for e in record.get("escalations") or []}
    by_birth = edges_by_birth(seed.births_view(record))
    k_mask, g_mask = m["K"], m["G"]
    out: list[dict[str, Any]] = []
    state = {"right": MI.right_mask(seed.engine(references.space()))}

    def on_birth(idx: int, eng: PriorityEngine) -> None:
        before, after = state["right"], MI.right_mask(eng)
        state["right"] = after
        e = esc.get(idx, {})
        rule = next(r for r in eng.rules if r.born_at == idx)
        edges = by_birth.get(idx, [])
        lost = k_mask & before & ~after
        by_edge = {}
        for x in edges:
            if x.verdict == EDGE_OK:
                part = lost & eng.ext[x.winner] & eng.ext[x.loser]
                if part:
                    by_edge[f"{x.winner}>{x.loser}"] = part.bit_count()
        rest = lost
        for x in edges:
            if x.verdict == EDGE_OK:
                rest &= ~(eng.ext[x.winner] & eng.ext[x.loser])
        out.append({
            "idx": idx, "cause": e.get("kind"), "rule_id": rule.rule_id,
            "queue": rule.action, "points": eng.ext[rule.rule_id].bit_count(),
            "copy_of": e.get("copy_of"), "listed": list(e.get("listed") or []),
            "beats": list(rule.beats), "loses_to": list(rule.loses_to),
            "policy_sides": {rid: references.policy_side(eng, eng.ext[rule.rule_id],
                                                         rule.action, rid)
                             for rid in e.get("listed") or [] if rid in eng.ext},
            "refused": [{"winner": x.winner, "loser": x.loser, "verdict": x.verdict,
                         "shared_points_wrong_in_B": None}
                        for x in edges if x.verdict != EDGE_OK],
            "repaired": (g_mask & after & ~before).bit_count(),
            "unrepaired": (g_mask & before & ~after).bit_count(),
            "harmed": lost.bit_count(),
            "restored": (k_mask & after & ~before).bit_count(),
            "harmed_by_edge": by_edge, "harmed_otherwise": rest.bit_count()})

    eng = seed.rebuild(record, corpus, references.space(), only=set(),
                       on_birth=on_birth).engine
    final = seed.final_engine(record, corpus, references.space())
    if [seed.identity(r.as_dict()) for r in eng.rules] != [seed.identity(r.as_dict())
                                                            for r in final.rules]:
        raise seed.RebuildError("the step-by-step rebuild is not the record's base")
    right = MI.right_mask(final)
    for b in out:
        for x in b["refused"]:
            shared = final.ext[x["winner"]] & final.ext[x["loser"]]
            x["shared_points_wrong_in_B"] = (shared & ~right).bit_count()
    return final, out


def calls_of(record: dict[str, Any]) -> dict[str, Any]:
    """The calls: providers, finish reasons, empty objects, tokens, reasoning
    tokens over the attempts that reached the model, seconds by round, and
    retries."""
    providers, finishes, retries = (collections.Counter() for _ in range(3))
    tokens = {"prompt": 0, "completion": 0, "reasoning": 0}
    seconds: dict[int, list[float]] = collections.defaultdict(list)
    empty = limited = 0
    for esc in record.get("escalations") or []:
        for c in esc.get("calls") or []:
            seconds[c["round"]].append(c.get("seconds") or 0.0)
            empty += c.get("payload") == {}
            retries.update(str(x) for x in c.get("retries") or [])
            for a in c.get("call_attempts") or []:
                if a.get("error") == plan.RATE_LIMITED:
                    limited += 1
                    continue
                providers[a.get("provider") or "none"] += 1
                finishes[a.get("finish_reason") or "none"] += 1
                tokens["prompt"] += a.get("prompt_tokens") or 0
                tokens["completion"] += a.get("completion_tokens") or 0
                tokens["reasoning"] += a.get("reasoning_tokens") or 0
    return {"providers": dict(providers), "finish_reasons": dict(finishes),
            "empty_objects": empty, "refused_for_the_rate": limited, "tokens": tokens,
            "seconds_by_round": {str(k): {"calls": len(v), "total": round(sum(v), 2)}
                                 for k, v in sorted(seconds.items())},
            "retries": dict(retries)}


def read_run(arm: str, rep: Any, record: dict[str, Any], m: dict[str, int],
             stream: str) -> dict[str, Any]:
    eng, born = births(record, m)
    right = MI.right_mask(eng)
    escs = record.get("escalations") or []
    drafts = first_calls(record, eng, m)
    gap_escs = [e for e in escs if e["kind"] == plan.ERROR and e["idx"] in GAP_TICKETS]
    first_gap = gap_escs[0] if gap_escs else None
    t = references.transcriber(stream)
    return {
        "arm": arm, "rep": rep, "complete": complete(record),
        "cases_read": len(record.get("records") or []),
        "space": (right).bit_count(), "repair": (right & m["G"]).bit_count(),
        "repair_at_8": (right & m["G8"]).bit_count(),
        "repair_at_9": (right & m["G9"]).bit_count(),
        "repair_by_product": {p: (right & m["G"] & references.mask_of(
            [("product", "eq", p)])).bit_count()
            for p in ("api", "integrations", "mobile", "dashboard")},
        "harm": (m["K"] & ~right).bit_count(),
        "surfaces": surfaces(eng, m),
        "online_right": sum(1 for r in record.get("records") or [] if r.get("correct")),
        "seed_online_right": plan.DECLARED["seed"]["arrivals"][0],
        "transcriber": {k: t[k] for k in ("escalations", "births", "space", "repair",
                                          "online")},
        "escalations_by_cause": dict(collections.Counter(e["kind"] for e in escs)),
        "verdicts": dict(collections.Counter(e["verdict"] for e in escs)),
        "rounds_sent": sum(1 for e in escs if len(e.get("calls") or []) > 1),
        "calls": record.get("calls"),
        "first_gap_ticket": None if first_gap is None else {
            "idx": first_gap["idx"], "verdict": first_gap["verdict"],
            "born": first_gap.get("rule_id"),
            "breadth": next((d["breadth"] for d in drafts if d["idx"] == first_gap["idx"]),
                            None),
            "escalations_after": sum(1 for e in escs if e["idx"] > first_gap["idx"])},
        "first_calls_at_gap_tickets": drafts,
        "births": born, "call_stats": calls_of(record)}


# ---------------------------------------------------------------------------
# The at-once answers
# ---------------------------------------------------------------------------

def read_answer(payload: Any, m: dict[str, int]) -> dict[str, Any]:
    """One valid at-once answer, installed as the seed was: its space, its class
    as figure 1 reads it, and its reading of *muchisimos*."""
    got = references.read_compile(payload)
    raw, _ = C.rules_of(payload)
    inst = C.install(raw, references.space())
    right = MI.right_mask(inst.engine)
    at8, at9 = (right & m["G8"]).bit_count(), (right & m["G9"]).bit_count()
    n8, n9 = m["G8"].bit_count(), m["G9"].bit_count()
    reading = ("8" if (at8, at9) == (n8, n9) else "9" if (at8, at9) == (0, n9)
               else "10 or more" if (at8, at9) == (0, 0) else "partial")
    return {"rules": got["rules"], "space": got["space"],
            "class": references.class_name(got["lost"]), "lost": got["lost"],
            "repair": (right & m["G"]).bit_count(), "harm": (m["K"] & ~right).bit_count(),
            "arrivals": got["arrivals"], "muchisimos": reading}


def at_once(session: dict[str, Any] | None, m: dict[str, int]) -> dict[str, Any]:
    """Every ask of the at-once session, by kind and `k`: its first valid answer,
    read, and how many tries it took."""
    if session is None:
        return {}
    out: dict[str, Any] = {}
    for r in sorted(session.get("rows") or [], key=lambda r: (r["reask"], r["position"])):
        key = f"{r['kind']}:{r['k']}"
        e = out.setdefault(key, {"kind": r["kind"], "k": r["k"], "tries": 0, "valid": False,
                                 "labelled": len(r.get("labelled") or []), "answer": None})
        e["tries"] += 1
        if r.get("valid") and not e["valid"]:
            e["valid"] = True
            e["answer"] = read_answer(r["payload"], m)
    return out


# ---------------------------------------------------------------------------
# The six rows
# ---------------------------------------------------------------------------

def verdict(rid: str, value: Fraction | int | None, thin: bool, why: str | None,
            **parts) -> dict[str, Any]:
    line, at = plan.LINES[rid], plan.SIDES[rid]
    line_out = line if isinstance(line, int) else frac(line)
    if value is None:
        return {"verdict": NO_VALUE, "why": why, "value": None, "line": line_out,
                "holds_at": at, "thin": False, **parts}
    v = value if isinstance(value, int) else frac(value)
    return {"verdict": HOLDS if holds(rid, value) else REFUTED, "value": v,
            "line": line_out, "holds_at": at, "thin": thin, "why": None, **parts}


def median_row(rid: str, values: dict[str, list[Fraction]],
               stat: Callable[[dict[str, Fraction]], Fraction]) -> tuple[Fraction, bool]:
    """The statistic over the medians, and whether any one run put in place of
    its median puts it on the other side of the line."""
    meds = {a: median(xs) for a, xs in values.items()}
    v = stat(meds)
    thin = any(holds(rid, stat({**meds, a: x})) != holds(rid, v)
               for a, xs in values.items() for x in xs)
    return v, thin


def repair_row(rid: str, arm: str, runs: list[dict]) -> dict[str, Any]:
    done = [r for r in runs if r["complete"]]
    per_run = {str(r["rep"]): frac(F(r["repair"], plan.GAP_POINTS)) for r in done}
    if len(done) < plan.MIN_RUNS:
        return verdict(rid, None, False, f"arm {arm} has {len(done)} complete runs, "
                       f"under {plan.MIN_RUNS}", per_run=per_run)
    v, thin = median_row(rid, {arm: [F(r["repair"], plan.GAP_POINTS) for r in done]},
                         lambda med: med[arm])
    return verdict(rid, v, thin, None, per_run=per_run)


def harm_row(runs: dict[str, list[dict]]) -> dict[str, Any]:
    done = [r for a in plan.ARMS for r in runs[a] if r["complete"]]
    per_run = {f"{r['arm']}_r{r['rep']}": r["harm"] for r in done}
    if len(done) < plan.HD_D_MIN_RUNS:
        return verdict("HD-d", None, False, f"{len(done)} complete runs, under "
                       f"{plan.HD_D_MIN_RUNS}", per_run=per_run)
    count = sum(1 for r in done if r["harm"] <= plan.HD_D_HARM)
    return verdict("HD-d", count, count in (plan.HD_D_LINE, plan.HD_D_LINE - 1), None,
                   per_run=per_run, runs=len(done))


def patch_row(runs: list[dict], answers: dict[str, Any]) -> dict[str, Any]:
    pairs = []
    for r in runs:
        a = answers.get(f"A_l:{r['rep']}") or {}
        if r["complete"] and a.get("valid"):
            pairs.append((r["rep"], F(r["space"], plan.SPACE_POINTS),
                          F(a["answer"]["space"], plan.SPACE_POINTS)))
    per_run = {str(k): {"B": frac(b), "A_l": frac(a)} for k, b, a in pairs}
    if len(pairs) < plan.HD_E_MIN:
        return verdict("HD-e", None, False, f"{len(pairs)} complete l runs with a valid "
                       f"A_l, under {plan.HD_E_MIN}", per_run=per_run)
    v, thin = median_row("HD-e", {"B": [b for _, b, _ in pairs],
                                  "A": [a for _, _, a in pairs]},
                         lambda med: med["B"] - med["A"])
    return verdict("HD-e", v, thin, None, per_run=per_run)


def share_naming(drafts: list[dict]) -> tuple[int, int]:
    named = [d for d in drafts if d["names_a_queue"]]
    return sum(1 for d in named if d["queue"] == plan.GAP_QUEUE), len(named)


def am_row(runs: list[dict]) -> dict[str, Any]:
    done = [r for r in runs if r["complete"]]
    per_run = {str(r["rep"]): list(share_naming(r["first_calls_at_gap_tickets"]))
               for r in done}
    am, n = share_naming([d for r in done for d in r["first_calls_at_gap_tickets"]])
    left_out = sum(1 for r in done for d in r["first_calls_at_gap_tickets"]
                   if not d["names_a_queue"])
    if n < plan.HD_F_MIN:
        return verdict("HD-f", None, False, f"{n} first-call drafts naming a queue at gap "
                       f"tickets, under {plan.HD_F_MIN}", per_run=per_run,
                       naming_no_queue=left_out)
    v = F(am, n)
    thin = False
    for r in done:
        rest = [d for x in done if x is not r for d in x["first_calls_at_gap_tickets"]]
        a, k = share_naming(rest)
        if k and holds("HD-f", F(a, k)) != holds("HD-f", v):
            thin = True
    return verdict("HD-f", v, thin, None, per_run=per_run, pooled=[am, n],
                   naming_no_queue=left_out)


def rows(runs: dict[str, list[dict]], answers: dict[str, Any]) -> dict[str, Any]:
    return {"HD-a": repair_row("HD-a", plan.LABELLED, runs[plan.LABELLED]),
            "HD-b": repair_row("HD-b", plan.DECIDED, runs[plan.DECIDED]),
            "HD-c": repair_row("HD-c", plan.BLIND, runs[plan.BLIND]),
            "HD-d": harm_row(runs),
            "HD-e": patch_row(runs[plan.LABELLED], answers),
            "HD-f": am_row(runs[plan.BLIND])}


# ---------------------------------------------------------------------------
# All of it
# ---------------------------------------------------------------------------

def score(records: dict[tuple[str, int], dict[str, Any]], session: dict[str, Any] | None,
          smoke: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """The rows and `HD-g`, from the records alone."""
    m = masks()
    runs: dict[str, list[dict]] = {a: [] for a in plan.ARMS}
    for (arm, rep), rec in sorted(records.items()):
        runs[arm].append(read_run(arm, rep, rec, m, plan.stream(arm, rep)))
    answers = at_once(session, m)
    out_rows = rows(runs, answers)
    shares = {}
    for arm in plan.ARMS:
        am, n = share_naming([d for r in runs[arm] if r["complete"]
                              for d in r["first_calls_at_gap_tickets"]])
        shares[arm] = {"naming_the_account_manager": am, "naming_a_queue": n,
                       "share": frac(F(am, n)) if n else None}
    smoke_read = {arm: read_run(arm, "smoke", rec, m, "smoke")
                  for arm, rec in sorted(smoke.items())}
    return {"rows": out_rows,
            "HD-g": {"runs": runs, "missing": [f"{a}_r{r}" for a, r in plan.schedule()
                                               if (a, r) not in records],
                     "at_once": answers, "account_manager_share_by_arm": shares,
                     "smoke": smoke_read}}


def load() -> tuple[dict, dict | None, dict]:
    records = {(a, r): json.loads(plan.run_path(a, r).read_text())
               for a, r in plan.schedule() if plan.run_path(a, r).exists()}
    path = plan.ask_path("at_once")
    session = json.loads(path.read_text()) if path.exists() else None
    smoke = {a: json.loads(plan.smoke_path(a).read_text())
             for a in plan.ARMS if plan.smoke_path(a).exists()}
    return records, session, smoke


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage C of PLAN_HANDED.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run HD-g1 to HD-g3, say what would be read, and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        records, session, smoke = load()
        print(f"\nruns: {sorted(f'{a}_r{r}' for a, r in records)}; at-once session: "
              f"{'yes' if session else 'no'}; smoke runs: {sorted(smoke)}")
        print("dry run: nothing scored, nothing written")
        return 0 if checks.blocking_pass else 1
    gate = plan.refuse_unsigned("handed/score.py writes Stage C")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if not plan.sample_path().exists():
        sys.exit("\nREFUSED: no Stage A record; nothing was written.\n")
    records, session, smoke = load()
    got = score(records, session, smoke)
    record = {"_env": environment(), "plan": str(plan.PLAN), "stage": "C",
              "signature": gate, "gates": checks.summary(), **got}
    plan.score_path().parent.mkdir(parents=True, exist_ok=True)
    plan.score_path().write_text(json.dumps(record, indent=2, default=str))
    for rid, r in got["rows"].items():
        print(f"  {rid}  {r['verdict']}{' (thin)' if r['thin'] else ''}")
    print(f"\n-> {plan.score_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
