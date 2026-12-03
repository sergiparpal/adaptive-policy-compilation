"""
Stage A of `PLAN_DEFAULT.md`: the design and the references. Free, and gated: it
writes nothing while the plan is unsigned, because a reference written before
the signature would be a figure that existed before its band (§10 of the plan).

WHAT IT WRITES, `results_default/sample.json`:

  - **the design**: the 136 tickets and `T_D`, every ask with its digest, and the
    four sessions in their orders; the texts, their digests and the fingerprint;
  - **each ticket's governing rule, its queue and its group**, the first rule of
    level 3's list whose region holds the ticket, through
    `halves.sample.governing`, and its group by `cause/narrow.py`'s `held` and
    `group`, called;
  - **the references**, ticket by ticket:
    - `PLAN_CAUSE.md`'s arms `i` and `e`, every answer of its two passes, valid
      as that plan's §0 reads it and classed as its Stage C classed it;
    - `DF-a`'s comparator: that plan's `i` over its two passes, by ticket;
    - `PLAN_HALVES.md`'s arm `e` at `T_D`, the same way, for `DF-g`;
    - the causes the 36 reasoning loop runs met at each ticket, by loop group;
  - **§0's five figures, recomputed**, and which of them did not come back as
    §0 declares them.

It reads the closed records and level 3's list, and asks nothing.

    python3 -m default.sample --dry-run   # the checks; writes nothing
    PYTHONHASHSEED=0 python3 -m default.sample
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from fractions import Fraction
from typing import Any

from harness.provenance import describe, environment

from cause import narrow
from cause import score as cscore
from halves import gates as hgates
from halves import sample as hsample
from halves import score as hscore
from impasse import plan as iplan
from placement import oncall as PO
from reasoned_loop import governed as gv
from reported import plan as rpplan
from reasoned_loop import score as rl_score
from whole import paragraph as W
from whole import references

from . import gates, plan, prompts

F = Fraction
frac = rl_score.frac
PROVENANCE = ("Stage A of PLAN_DEFAULT.md, written after §0 was signed. Its five figures were "
              "computed while drafting, from the records as main held them at 0f6912b, and "
              "seen before §0's lines were drawn; figure 5 reads the classes of recorded "
              "answers. Its references, PLAN_CAUSE.md's and PLAN_HALVES.md's answers classed "
              "ticket by ticket, were not seen ticket by ticket.")

CAUSES = ("IMPASSE", "CONFLICT", "ERROR")
DEEPINFRA_GROUPS = ("placement", "whole_v1c", "whole_v1d", "impasse", "reported")
WHOLE = "whole"
RIGHT_OUT = W.RIGHT_OUT
PASSES = plan.PASSES

# §0's figures as the plan declares them, which `not_back` holds the record to.
DECLARED = {
    "groups": {"many": {"H08": 4, "H27": 8, "H28": 7, "H29": 26},
               "few": ["H03", "H06", "H12", "H16", "H18"], "none": 20},
    "parts": {"H08": 6720, "H27": 0, "H28": 1770, "H29": 2870},
    "parts_by_group": {"many": 11360, "few": 28420, "none": 94620},
    "crossing": {"H08": 14, "H28": 16, "H29": 0},
    "arrivals": {"H08": 60, "H27": 0, "H28": 89, "H29": 163},
    "arrival_points": {"H08": 58, "H27": 0, "H28": 79, "H29": 147},
    "tickets": {"T_D": {"H08": 9, "H28": 7, "H29": 12},
                "few": {"H03": 4, "H12": 4, "H16": 15, "H18": 16}, "none": 69,
                "the_seven_in_T_D": 0},
    "runs": {"reasoned_loop": 6, "channel": 6, "placement": 6, "whole_v1c": 3,
             "whole_v1d": 3, "impasse": 6, "reported": 6},
    "at_the_defaults": {"escalations": {"IMPASSE": 238, "ERROR": 204, "CONFLICT": 9},
                        "impasse_tickets": {"H08": 6, "H28": 13, "H29": 11},
                        "error_tickets": 83, "tickets": 99,
                        "deepinfra_impasses": 154, "deepinfra_impasse_tickets": 25},
    "t_d_met_at_an_impasse": {"any": 19, "deepinfra": 16},
    "impasses_by_group": {"all": {"many": 238, "few": 242, "none": 436},
                          "deepinfra": {"many": 154, "few": 169, "none": 289}},
    "cause_passes": {"e": {"A_D": "40/56", "W_D": "40/55", "A_O": "160/216", "W_O": "160/212"},
                     "i": {"A_D": "13/56", "W_D": "13/51", "A_O": "176/216", "W_O": "176/196"},
                     "v": {"A_D": "5/56", "W_D": "5/53", "A_O": "82/216", "W_O": "82/211"},
                     "r": {"A_D": "0/56", "W_D": None, "A_O": "9/216", "W_O": "9/13"}},
    "cause_w_by_default": {"i": {"H08": "6/14", "H28": "3/14", "H29": "4/23"},
                           "e": {"H08": "14/17", "H28": "9/14", "H29": "17/24"}},
    "cause_i_agreement_at_T_D": {"prompts": 28, "agree": 17},
    "halves_w_at_T_D": {"e": "34/51", "o": "36/52", "h": "5/51", "v": "1/50"},
}


# ---------------------------------------------------------------------------
# The records the figures read
# ---------------------------------------------------------------------------

def loop_records() -> dict[str, list[tuple[str, dict]]]:
    """Every run of a loop that sent level 3's manual with reasoning on, smoke
    runs aside: `PLAN_HALVES.md`'s five groups, and `PLAN_IMPASSE.md`'s and
    `PLAN_REPORTED.md`'s six runs each."""
    out = hgates.loop_records()
    out["impasse"] = [(f"{a}_r{k}", json.loads(iplan.run_path(a, k).read_text()))
                      for a, k in iplan.schedule()]
    out["reported"] = [(f"{a}_r{k}", json.loads(rpplan.run_path(a, k).read_text()))
                       for a, k in rpplan.schedule()]
    return out


def halves_records() -> dict[str, dict]:
    return {s: json.loads(plan.halves_ask(s).read_text()) for s in PASSES}


# ---------------------------------------------------------------------------
# §0's figures
# ---------------------------------------------------------------------------

def order_of(rules) -> list[str]:
    return sorted(rules, key=lambda h: int(h[1:]))


def structure() -> dict[str, Any]:
    """Figure 1: the groups, the parts over the space, and what each default
    crosses. It reads level 3's list over the space, and no truth."""
    space, _, regions, _, queues = references._world()
    held = {h: narrow.held(regions[h], h, regions, queues) for h in regions}
    grp = {h: narrow.group(len(held[h])) for h in regions}
    seen, part = 0, {}
    for h in order_of(regions):
        part[h] = bin(regions[h] & ~seen).count("1")
        seen |= regions[h]
    crossing = {}
    for d in ("H08", "H28", "H29"):
        r = regions[d]
        crossing[d] = sum(1 for h in regions if h != d and queues[h] != queues[d]
                          and regions[h] & r and regions[h] & r not in (regions[h], r))
    return {"groups": {"many": {h: len(held[h]) for h in order_of(regions) if grp[h] == narrow.MANY},
                       "few": [h for h in order_of(regions) if grp[h] == narrow.FEW],
                       "none": sum(1 for h in regions if grp[h] == narrow.NONE)},
            "parts": {h: part[h] for h in gates.DEFAULT_RULES},
            "parts_by_group": {g: sum(part[h] for h in regions if grp[h] == g)
                               for g in (narrow.MANY, narrow.FEW, narrow.NONE)},
            "crossing": crossing, "_group": grp}


def arrivals(gov: dict[int, tuple[str, str]]) -> dict[str, Any]:
    """Figure 2: the corpus's arrivals the defaults govern, and on how many
    distinct points."""
    space, cases, _, _, _ = references._world()
    by = {d: [i for i in range(len(cases)) if gov[i][0] == d] for d in gates.DEFAULT_RULES}
    return {"arrivals": {d: len(v) for d, v in by.items()},
            "arrival_points": {d: len({gv.point_of(cases[i], space) for i in v})
                               for d, v in by.items()}}


def tickets_figure(gov: dict[int, tuple[str, str]], grp: dict[str, str]) -> dict[str, Any]:
    """Figure 3: `T` by the governing rule's group."""
    def count(g: str) -> Counter:
        return Counter(gov[t][0] for t in plan.TICKETS if grp[gov[t][0]] == g)
    return {"T_D": dict(sorted(count(narrow.MANY).items())),
            "few": dict(sorted(count(narrow.FEW).items())),
            "none": sum(count(narrow.NONE).values()),
            "the_seven_in_T_D": len(set(plan.ONCALL) & set(plan.DEFAULTS))}


def escalations(loops: dict[str, list[tuple[str, dict]]]) -> list[dict[str, Any]]:
    """Every escalation of the 36 runs, with its group, its cause and its ticket."""
    return [{"group": g, "run": name, "idx": x["idx"], "cause": x.get("cause")}
            for g, runs in loops.items() for name, rec in runs
            for x in rec["records"] if x.get("escalated")]


def causes_figure(loops: dict[str, list[tuple[str, dict]]], gov: dict[int, tuple[str, str]],
                  grp: dict[str, str]) -> dict[str, Any]:
    """Figure 4: the causes the reasoning loops met, at the defaults' tickets and
    by the governing rule's group. It reads each escalation's cause, which is
    the loop's trigger; a reported error's reads the truth of the base's
    decision."""
    esc = escalations(loops)
    at_d = [e for e in esc if grp[gov[e["idx"]][0]] == narrow.MANY]
    imp = [e for e in at_d if e["cause"] == "IMPASSE"]
    imp_t = {e["idx"] for e in imp}
    deep = [e for e in imp if e["group"] in DEEPINFRA_GROUPS]
    by_group = {"all": Counter(), "deepinfra": Counter()}
    for e in esc:
        if e["cause"] == "IMPASSE":
            g = grp[gov[e["idx"]][0]]
            by_group["all"][g] += 1
            if e["group"] in DEEPINFRA_GROUPS:
                by_group["deepinfra"][g] += 1
    return {
        "runs": {g: len(runs) for g, runs in loops.items()},
        "at_the_defaults": {
            "escalations": {c: sum(1 for e in at_d if e["cause"] == c) for c in
                            ("IMPASSE", "ERROR", "CONFLICT")},
            "impasse_tickets": dict(sorted(Counter(gov[t][0] for t in imp_t).items())),
            "error_tickets": len({e["idx"] for e in at_d if e["cause"] == "ERROR"}),
            "tickets": len({e["idx"] for e in at_d}),
            "deepinfra_impasses": len(deep),
            "deepinfra_impasse_tickets": len({e["idx"] for e in deep})},
        "t_d_met_at_an_impasse": {"any": len(set(plan.DEFAULTS) & imp_t),
                                  "deepinfra": len(set(plan.DEFAULTS)
                                                   & {e["idx"] for e in deep})},
        "impasses_by_group": {k: {g: v[g] for g in (narrow.MANY, narrow.FEW, narrow.NONE)}
                              for k, v in by_group.items()},
    }


def fraction_text(h: int, n: int) -> str | None:
    return f"{h}/{n}" if n else None


def recorded_figure(cause_rows: list[dict], halves_rows: list[dict],
                    gov: dict[int, tuple[str, str]]) -> dict[str, Any]:
    """Figure 5: the recorded answers at `T`, classed as their plans' Stage C
    classed them. `PLAN_CAUSE.md`'s `A` and `W` at `T_D` and `T_O`, its `W` at
    `T_D` by default, and `i`'s agreement there; `PLAN_HALVES.md`'s `W` at `T_D`.
    Counts are printed as `whole/denominator`, unreduced."""
    t_d = set(plan.DEFAULTS)

    def counts(rows, arm, where) -> tuple[int, int, int]:
        xs = [r for r in rows if r["arm"] == arm and r["session"] in PASSES and where(r["ticket"])
              and r.get("valid")]
        right = [r for r in xs if r["class"] not in RIGHT_OUT]
        return sum(r["class"] == WHOLE for r in xs), len(xs), len(right)

    out: dict[str, Any] = {"cause_passes": {}, "cause_w_by_default": {}}
    for arm in ("e", "i", "v", "r"):
        hd, vd, rd = counts(cause_rows, arm, lambda t: t in t_d)
        ho, vo, ro = counts(cause_rows, arm, lambda t: t not in t_d)
        out["cause_passes"][arm] = {"A_D": fraction_text(hd, vd), "W_D": fraction_text(hd, rd),
                                    "A_O": fraction_text(ho, vo), "W_O": fraction_text(ho, ro)}
    for arm in ("i", "e"):
        out["cause_w_by_default"][arm] = {}
        for d in ("H08", "H28", "H29"):
            h, _, r = counts(cause_rows, arm, lambda t, d=d: t in t_d and gov[t][0] == d)
            out["cause_w_by_default"][arm][d] = fraction_text(h, r)
    by_prompt: dict[int, list[bool]] = {}
    for r in cause_rows:
        if r["arm"] == "i" and r["session"] in PASSES and r["ticket"] in t_d and r.get("valid"):
            by_prompt.setdefault(r["ticket"], []).append(r["class"] == WHOLE)
    pairs = [v for v in by_prompt.values() if len(v) == 2]
    out["cause_i_agreement_at_T_D"] = {"prompts": len(pairs),
                                       "agree": sum(1 for v in pairs if v[0] == v[1])}
    out["halves_w_at_T_D"] = {}
    for arm in ("e", "o", "h", "v"):
        h, _, r = counts(halves_rows, arm, lambda t: t in t_d)
        out["halves_w_at_T_D"][arm] = fraction_text(h, r)
    return out


def figures(loops: dict[str, list[tuple[str, dict]]], gov: dict[int, tuple[str, str]],
            cause_rows: list[dict], halves_rows: list[dict]) -> dict[str, Any]:
    """§0's five figures, from the closed records."""
    st = structure()
    grp = st.pop("_group")
    return {**st, **arrivals(gov), "tickets": tickets_figure(gov, grp),
            **causes_figure(loops, gov, grp),
            **recorded_figure(cause_rows, halves_rows, gov)}


def not_back(got: dict[str, Any]) -> list[str]:
    """The figures §0 declared that did not come back."""
    got = json.loads(json.dumps(got))
    return sorted(k for k, v in json.loads(json.dumps(DECLARED)).items() if got.get(k) != v)


# ---------------------------------------------------------------------------
# The references
# ---------------------------------------------------------------------------

def answers_by_ticket(rows: list[dict], arms, tickets) -> dict[str, dict[str, list[dict]]]:
    """By arm and ticket, every answer: its session, its validity and its class."""
    t = set(tickets)
    out: dict[str, dict[str, list[dict]]] = {a: {} for a in arms}
    for r in rows:
        if r["arm"] in out and r["ticket"] in t:
            out[r["arm"]].setdefault(str(r["ticket"]), []).append(
                {"session": r["session"], "valid": r["valid"], "class": r["class"]})
    return {a: dict(sorted(by.items(), key=lambda x: int(x[0]))) for a, by in out.items()}


def comparator(answers: dict[str, list[dict]]) -> dict[str, dict[str, int]]:
    """`DF-a`'s: `PLAN_CAUSE.md`'s `i` at each ticket, over its two passes."""
    out = {}
    for t, xs in answers.items():
        passes = [x for x in xs if x["session"] in PASSES and x["valid"]]
        right = [x for x in passes if x["class"] not in RIGHT_OUT]
        out[t] = {"answers": len(passes), "right_queue": len(right),
                  "whole": sum(1 for x in right if x["class"] == WHOLE)}
    return out


def causes_by_ticket(loops: dict[str, list[tuple[str, dict]]]) -> dict[str, dict]:
    """By ticket of `T`, the causes the 36 runs met there, by loop group."""
    t = set(plan.TICKETS)
    out: dict[str, dict[str, Counter]] = {}
    for e in escalations(loops):
        if e["idx"] in t and e["cause"]:
            out.setdefault(str(e["idx"]), {}).setdefault(e["group"], Counter())[e["cause"]] += 1
    return {k: {g: dict(sorted(c.items())) for g, c in sorted(v.items())}
            for k, v in sorted(out.items(), key=lambda x: int(x[0]))}


def references_at(cause_rows: list[dict], halves_rows: list[dict],
                  loops: dict[str, list[tuple[str, dict]]]) -> dict[str, Any]:
    cause = answers_by_ticket([r for r in cause_rows if r["session"] in PASSES],
                              gates.OURS, plan.TICKETS)
    halves = answers_by_ticket(halves_rows, ("e",), plan.DEFAULTS)
    return {"cause": cause, "df_a_comparator": comparator(cause[prompts.IMPASSE]),
            "halves_e_at_T_D": halves["e"], "causes": causes_by_ticket(loops)}


def sample_record(checks: gates.Checks, gate: dict) -> dict[str, Any]:
    _, cause_sessions = gates.cause_records()
    cause_rows = cscore.classed_rows({s: cause_sessions[s] for s in PASSES})
    halves_rows = hscore.classed_rows(halves_records())
    loops = loop_records()
    gov = hsample.governing()
    grp = gates.groups()
    got = figures(loops, gov, cause_rows, halves_rows)
    return {"_env": environment(), "plan": str(plan.PLAN), "stage": "A",
            "provenance": PROVENANCE, "signature": gate, "gates": checks.summary(),
            "design": checks.design.summary(),
            "texts": prompts.texts(), "texts_sha16": prompts.digests(),
            "fingerprint": prompts.fingerprint(),
            "tickets": {str(i): {"governing": gov[i][0], "queue": gov[i][1],
                                 "group": grp[gov[i][0]]} for i in plan.TICKETS},
            "references": references_at(cause_rows, halves_rows, loops),
            "figures": got, "figures_not_back": not_back(got)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage A of PLAN_DEFAULT.md (free).")
    ap.add_argument("--dry-run", action="store_true",
                    help="run DF-g1 to DF-g3 and stop; writes nothing")
    args = ap.parse_args(argv)
    if args.dry_run:
        checks = gates.run_checks(suite=True)
        gates.report(checks)
        print("\ndry run: nothing written")
        return 0 if checks.blocking_pass else 1

    gate = plan.refuse_unsigned("default/sample.py writes Stage A")
    checks = gates.run_checks(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    record = sample_record(checks, gate)
    plan.sample_path().parent.mkdir(parents=True, exist_ok=True)
    plan.sample_path().write_text(json.dumps(record, indent=2, default=str))
    print(f"\nfigures §0 declared that did not come back: "
          f"{record['figures_not_back'] or 'none'}")
    print(f"\n-> {plan.sample_path()}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
