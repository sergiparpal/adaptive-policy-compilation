"""
The references of `PLAN_MISSING.md` §5.5 and Stage A, all free, and the readings
of a run that Stage C shares with them. **Never on the proposer's path.**

A FIRST-CALL DRAFT, AND ITS CAUSE. Every escalation's first-call draft is classed
by `impasse/references.py`'s `drafts_of`, called, which is `whole/references.py`'s
`first_drafts` with the escalation's cause and the governing rule's group: the
class is `placement/cost.py`'s `draft_class`, against the ticket's governing rule,
the first listed rule whose region holds the ticket. A draft of another queue is
`wrong_queue`, one naming no valid rule `no_rule`, an empty object among them;
both are left out of every share, above and below, and counted.

A DRAFT THE DSL REFUSES (§6.21). A condition whose operator lies outside the
DSL's never reaches the `except` of `placement/oncall.py`'s `draft_ext`:
`rung2/engine2.py`'s `condition_mask` raises first, as `default/score.py`'s
`refused_by_the_dsl` records. `classable` reads a copy of the record in which
every such draft carries no condition, so that it is classed *no rule*, as that
function classes it and as `draft_ext` declares. Nothing else of the record
changes, and a record that holds no such draft is read as it is.

THE STATISTICS OF §0, on any run's record:

  `impasses(r)`  the run's escalations whose cause is an IMPASSE;
  `whole_X`      of the first-call drafts at impasses whose ticket a rule of
                 `plan.CROSSING` governs, those that name the right queue and a
                 valid rule, the share classed `whole`, pooled over an arm's runs
                 by Stage C from each run's counts, `at_the_crossing`;
  `whole_29`     the same at the impasses whose ticket `plan.CATCH_ALL` governs,
                 `at_the_catch_all`;
  `born_D`       of the first-call drafts at impasses whose ticket a rule of
                 `plan.DEFAULTS` governs that are classed `whole`, the share whose
                 escalation ended with the rule born, pooled over v1m's runs from
                 each run's counts, `born_at_the_defaults`;
  `whole_I(r)`   `PLAN_IMPASSE.md`'s, of the run's right-queue first-call drafts
                 at its impasses, the share classed `whole`. Reported.

THE GROUPS, §0's figure 8, off the text's 29 regions alone: `cause/narrow.py`'s
`held` and `group`, called through `impasse/references.py`, over every listed
rule; the rules of another queue each default crosses; the points each governs;
and `PLAN_HALVES.md`'s 136 tickets by group, as `PLAN_DEFAULT.md`'s sample
records them.

THE DRAFTING READING, §0's figures 1 to 8, on the 24 closed DeepInfra loop runs
at level 3 with reasoning on, `PLAN_PLACEMENT.md`'s, `PLAN_WHOLE.md`'s,
`PLAN_IMPASSE.md`'s and `PLAN_REPORTED.md`'s, and `PLAN_DEFAULT.md`'s three
sessions, read-only. Figure 3 classes that plan's asks by `default/score.py`'s
`classed_rows`, called. Figure 5 sets every point a final base does not decide
right against the listed rule that governs it, by the governed masks of
`placement/cost.py`.

THE POOLS (§5.5). Every closed draw of the prompt a first call at an impasse
sends: `PLAN_DEFAULT.md`'s arm `n`'s asks for v1m; arm `i`'s asks in
`PLAN_CAUSE.md`'s and `PLAN_DEFAULT.md`'s sessions and v1n's first calls where
`PLAN_IMPASSE.md`'s runs sent the notice, for v1n. A draw is left out as
`impasse/draws.py` leaves it out: a failed or invalid answer, one another
provider served, and one kept after a retry for a failed parse.

THE TRANSCRIBER is `placement/references.py`'s, through `whole/references.py`,
called. It writes the governing rule's region and places it by the list's order,
and ignores the text either arm carries: its figures under v1n and v1m are its
figures under v1c.

It reads the proposer's answers the closed plans paid for, and no answer this
plan buys.
"""

from __future__ import annotations

import collections
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any

from authorship import protocol as e
from cause import plan as c_plan
from default import catchall as DC
from default import plan as d_plan
from default import score as DS
from impasse import draws as IDR
from impasse import plan as im_plan
from impasse import references as IR
from placement import cost as PC
from placement import oncall as PO
from placement import plan as pl_plan
from reasoned_loop import governed as gv
from reported import plan as rp_plan
from whole import paragraph as WP
from whole import plan as wh_plan
from whole import references as W

from . import plan

F = Fraction
LEFT_OUT_OF_THE_SHARE = IR.LEFT_OUT_OF_THE_SHARE        # wrong_queue, no_rule
WHOLE = IR.WHOLE
NO_RULE = "no_rule"
NONE, FEW, MANY = IR.NONE, IR.FEW, IR.MANY
THE_REGION = "the_region"
_world = IR._world
median = IR.median
counted = IR.counted
share = IR.share
at = IR.at
impasses = IR.impasses
by_cause = IR.by_cause
by_group = IR.by_group
groups = IR.groups
group_of = IR.group_of
groups_of_rules = IR.groups_of_rules
lost_by_causes = IR.lost_by_causes
refused_by_the_dsl = DS.refused_by_the_dsl

# The 24 closed loop runs the drafting reading reads, by plan and arm, and the text each
# arm's first call carried at an impasse.
CLOSED = (("pl", pl_plan, ("v1b", "v1c")), ("wh", wh_plan, ("v1c", "v1d")),
          ("im", im_plan, ("v1c", "v1n")), ("rp", rp_plan, ("v1c", "v1r")))
TEXT_AT_AN_IMPASSE = {"v1b": "v2b", "v1c": "v2b", "v1r": "v2b", "v1d": "v1d", "v1n": "v1n"}
SHOWN = ("H08", "H28", "H29")      # the defaults that govern a ticket; H27 governs none
ONCALL_RULES = ("H04", "H05")
ASK_ARMS = ("i", "n", "e", "s")
SETS = {"H08": ("H08",), "H28": ("H28",), "Dx": ("H08", "H28"), "H29": ("H29",)}
SPACE, NARROWER = "space", "narrower"


# ---------------------------------------------------------------------------
# A record whose drafts can all be classed (§6.21)
# ---------------------------------------------------------------------------

def _refused(call: dict[str, Any]) -> bool:
    return refused_by_the_dsl(call.get("payload"))


def classable(record: dict[str, Any]) -> dict[str, Any]:
    """The record, or a copy of it in which every call's draft whose conditions
    name an operator the DSL refuses carries no condition, so that it is classed
    *no rule*. Nothing else changes."""
    if not any(_refused(c) for esc in record["escalations"] for c in esc.get("calls") or []):
        return record
    out = dict(record)
    out["escalations"] = [
        esc if not any(_refused(c) for c in esc.get("calls") or []) else
        {**esc, "calls": [{**c, "payload": {**c["payload"], "conditions": []}}
                          if _refused(c) else c for c in esc["calls"]]}
        for esc in record["escalations"]]
    return out


def refused_drafts(record: dict[str, Any]) -> list[list[int]]:
    """`[case, round]` of every call whose draft the DSL refuses (§6.21)."""
    return [[esc["idx"], c.get("round")] for esc in record["escalations"]
            for c in esc.get("calls") or [] if _refused(c)]


# ---------------------------------------------------------------------------
# One run's drafts, and the statistics of §0
# ---------------------------------------------------------------------------

def drafts_of(record: dict[str, Any]) -> list[dict[str, Any]]:
    """Every escalation's first-call draft, classed and with its breadth, its
    cause and its governing rule's group (`impasse/references.py`), a draft the
    DSL refuses classed *no rule*."""
    return IR.drafts_of(classable(record))


def at_the_crossing(drafts: list[dict[str, Any]]) -> list[int]:
    """`whole_X`'s counts in one run: `[whole, right-queue drafts naming a valid
    rule]` at the impasses whose ticket a rule of `plan.CROSSING` governs."""
    return counted([d for d in at(drafts, plan.IMPASSE) if d["governing"] in plan.CROSSING])


def at_the_catch_all(drafts: list[dict[str, Any]]) -> list[int]:
    """`whole_29`'s counts in one run, at the impasses whose ticket
    `plan.CATCH_ALL` governs."""
    return counted([d for d in at(drafts, plan.IMPASSE) if d["governing"] == plan.CATCH_ALL])


def whole_defaults(drafts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The first-call drafts at impasses whose ticket a rule of `plan.DEFAULTS`
    governs, classed `whole`."""
    return [d for d in at(drafts, plan.IMPASSE)
            if d["governing"] in plan.DEFAULTS and d["class"] == WHOLE]


def born_at_the_defaults(drafts: list[dict[str, Any]]) -> list[int]:
    """`born_D`'s counts in one run: `[born, whole drafts at the defaults'
    impasses]`."""
    whole = whole_defaults(drafts)
    return [sum(1 for d in whole if d["verdict"] == e.BORN), len(whole)]


def whole_i(drafts: list[dict[str, Any]]) -> Fraction | None:
    """`whole_I(r)`, `PLAN_IMPASSE.md`'s. None with no right-queue draft at an
    impasse."""
    return share(counted(at(drafts, plan.IMPASSE)))


def at_the_defaults_by_rule(drafts: list[dict[str, Any]]) -> dict[str, list[int]]:
    """Figure 1: `[whole, right-queue]` at the impasses of each default that
    governs a ticket."""
    imp = at(drafts, plan.IMPASSE)
    return {g: counted([d for d in imp if d["governing"] == g]) for g in SHOWN}


def governing(idx: int) -> str:
    """The first listed rule whose region holds case `idx`'s point."""
    space, cases, regions, _, _ = _world()
    return PO.matched(gv.point_of(cases[idx], space), regions)[0]


def whole_i_by_rule(drafts: list[dict[str, Any]]) -> dict[str, list[int]]:
    """`[whole, right-queue]` at the impasses, by the rule that governs the
    ticket."""
    imp = at(drafts, plan.IMPASSE)
    rules = sorted({d["governing"] for d in imp}, key=lambda h: int(h[1:]))
    return {g: counted([d for d in imp if d["governing"] == g]) for g in rules}


# ---------------------------------------------------------------------------
# What `MS-g` reads of one run beyond the rows
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def _own_part() -> int:
    """The catch-all's own part: its part's points where it is the list's first
    match (`default/catchall.py`'s `parts`, called)."""
    return DC.parts(_world())[plan.CATCH_ALL]["own"]


def first_payload(record: dict[str, Any], idx: int) -> dict[str, Any]:
    esc = next(x for x in record["escalations"] if x["idx"] == idx)
    return ((esc.get("calls") or [{}])[0].get("payload")) or {}


def beside_its_own(record: dict[str, Any], drafts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """§6.11: every first-call draft at the catch-all's impasses, its class
    beside what it reaches of the catch-all's own part, as `default/catchall.py`
    reads an answer: whole, all of the own part, a slice of it, or out."""
    space = _world()[0]
    out = []
    for d in at(drafts, plan.IMPASSE):
        if d["governing"] != plan.CATCH_ALL:
            continue
        payload = first_payload(record, d["idx"])
        ext = (None if d["class"] in LEFT_OUT_OF_THE_SHARE or refused_by_the_dsl(payload)
               else PO.draft_ext(payload, space))
        out.append({"idx": d["idx"], "class": d["class"], "verdict": d["verdict"],
                    "reach": DC.reach(d["class"], ext, _own_part())})
    return out


def case_1(record: dict[str, Any], drafts: list[dict[str, Any]]) -> dict[str, Any]:
    """§6.10: how case 1, the catch-all's first ticket, met the base, its first
    call's class and verdict, and the impasses after it."""
    mine = next((d for d in drafts if d["idx"] == 1), None)
    return {"cause": mine and mine["cause"], "class": mine and mine["class"],
            "breadth": mine and mine["breadth"], "verdict": mine and mine["verdict"],
            "impasses_after": sum(1 for x in record["escalations"]
                                  if x["kind"] == plan.IMPASSE and x["idx"] > 1)}


def whole_defaults_born(record: dict[str, Any],
                        drafts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Every whole default born: its case, its rule, what its round listed, the
    sides its answer declared, the edges the log keeps for it, and the
    escalations after it at the tickets of the rules its default holds, by cause
    and by verdict."""
    escs = {x["idx"]: x for x in record["escalations"]}
    rules = {r["rule_id"]: r for r in record["rules"]}
    held_by = groups()
    out = []
    for d in whole_defaults(drafts):
        if d["verdict"] != e.BORN:
            continue
        esc = escs[d["idx"]]
        rid = esc.get("rule_id")
        rule = rules.get(rid) or {}
        held = set(held_by[d["governing"]]["holds"])
        later = [x for x in drafts if x["idx"] > d["idx"] and x["governing"] in held]
        out.append({
            "idx": d["idx"], "governing": d["governing"], "rule_id": rid,
            "breadth": d["breadth"], "listed": esc.get("listed") or [],
            "beats": rule.get("beats") or [], "loses_to": rule.get("loses_to") or [],
            "edges": [list(x) for x in record.get("edge_log") or [] if rid in x[:2]],
            "later_at_the_rules_it_holds": {
                "by_cause": dict(sorted(collections.Counter(x["cause"] for x in later).items())),
                "by_verdict": dict(sorted(collections.Counter(x["verdict"]
                                                              for x in later).items()))}})
    return out


def whole_defaults_not_born(record: dict[str, Any],
                            drafts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Every whole default not born, by its verdict, what its round left out of
    the list, and what its answer left without a side."""
    escs = {x["idx"]: x for x in record["escalations"]}
    out = []
    for d in whole_defaults(drafts):
        if d["verdict"] == e.BORN:
            continue
        calls = escs[d["idx"]].get("calls") or []
        out.append({"idx": d["idx"], "governing": d["governing"], "verdict": d["verdict"],
                    "listed": escs[d["idx"]].get("listed") or [],
                    "left_out_of_the_list": (calls[0].get("left_out") or {}) if calls else {},
                    "without_a_side": [c.get("unplaced") for c in calls if c.get("round") == 1]})
    return out


def empty_objects(record: dict[str, Any]) -> dict[str, dict[str, int]]:
    """§6.20: the calls answered with an empty object, by cause and by round."""
    out: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for esc in record["escalations"]:
        for c in esc.get("calls") or []:
            if c.get("failure") is None and c.get("payload") == {}:
                out[esc["kind"]][str(c.get("round"))] += 1
    return {k: dict(sorted(v.items())) for k, v in sorted(out.items())}


# ---------------------------------------------------------------------------
# The groups (figure 8)
# ---------------------------------------------------------------------------

def crosses(a: str, b: str) -> bool:
    """Whether two rules' regions cross: they share points and neither holds the
    other."""
    _, _, regions, _, _ = _world()
    inter = regions[a] & regions[b]
    return bool(inter) and inter != regions[a] and inter != regions[b]


def crossed_by(rule: str) -> list[str]:
    """The rules of another queue whose regions `rule`'s region crosses."""
    _, _, regions, _, queues = _world()
    return [x for x in sorted(regions, key=lambda h: int(h[1:]))
            if x != rule and queues[x] != queues[rule] and crosses(rule, x)]


def held_listed_first() -> bool:
    """Whether every rule of another queue that a listed rule holds comes before
    it in the list."""
    g = groups()
    return all(int(x[1:]) < int(h[1:]) for h in g for x in g[h]["holds"])


def tickets_by_group() -> dict[str, int]:
    """`PLAN_HALVES.md`'s 136 tickets by their governing rule's group, as
    `PLAN_DEFAULT.md`'s sample records them."""
    tickets = json.loads(d_plan.sample_path().read_text())["tickets"]
    c = collections.Counter(t["group"] for t in tickets.values())
    return {grp: c.get(grp, 0) for grp in (MANY, FEW, NONE)}


def the_defaults_from_the_text() -> dict[str, Any]:
    """`DEFAULTS`, `CROSSING` and `CATCH_ALL` as the text gives them: the group
    many, those of it that cross a rule of another queue, and the one that
    crosses none."""
    many = groups_of_rules()[MANY]
    return {"defaults": many, "crossing": [g for g in many if crossed_by(g)],
            "catch_all": [g for g in many if not crossed_by(g)]}


def figure_8() -> dict[str, Any]:
    _, _, regions, _, _ = _world()
    masks = PC.governed_masks(regions)
    g = groups()
    return {"groups_of_rules": groups_of_rules(),
            "held": {d: g[d]["holds"] for d in plan.DEFAULTS},
            "crosses": {d: len(crossed_by(d)) for d in plan.DEFAULTS},
            "governed": {d: masks[d].bit_count() for d in plan.DEFAULTS},
            "held_listed_first": held_listed_first(),
            "tickets_by_group": tickets_by_group()}


def the_eight() -> list[str]:
    """Figure 5: the rules `H08` and `H28` hold."""
    g = groups()
    return sorted(set(g["H08"]["holds"]) | set(g["H28"]["holds"]), key=lambda h: int(h[1:]))


# ---------------------------------------------------------------------------
# PLAN_DEFAULT.md's asks (figures 3 and 4), and the pools (§5.5)
# ---------------------------------------------------------------------------

def load(path: Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


def default_rows() -> tuple[list[dict[str, Any]], dict[int, str]]:
    """`PLAN_DEFAULT.md`'s passes and defaults' session, classed by its scorer,
    and the governing rule of each of its tickets."""
    tickets = load(d_plan.sample_path())["tickets"]
    records = {s: load(d_plan.ask_path(s)) for s in DS.WITH_DEFAULTS}
    gov = {int(t): v["governing"] for t, v in tickets.items()}
    return DS.classed_rows(records, tickets), gov


def kind_at_the_catch_all(row: dict[str, Any]) -> str | None:
    """A whole answer at the catch-all's ticket is a rule over the space or a
    narrower one; any other answer is its class."""
    if row["class"] != WHOLE:
        return row["class"]
    space, _, regions, _, _ = _world()
    return SPACE if PO.draft_ext(row["payload"], space) == regions[plan.CATCH_ALL] else NARROWER


def asks_at_the_defaults(rows: list[dict[str, Any]], gov: dict[int, str]) -> dict[str, Any]:
    """Figure 3: `[whole, right-queue answers naming a valid rule]` by the default
    that governs the ticket and arm, over the 28 tickets."""
    td = set(d_plan.DEFAULTS)
    acc: dict[tuple[int, str], list[int]] = collections.defaultdict(lambda: [0, 0])
    for r in rows:
        if r["ticket"] in td and r["valid"] and r["right_queue"] and r["class"] not in DS.RIGHT_OUT:
            acc[(r["ticket"], r["arm"])][1] += 1
            acc[(r["ticket"], r["arm"])][0] += r["class"] == DS.WHOLE
    out = {}
    for name, rules in SETS.items():
        ts = [t for t in sorted(td) if gov[t] in rules]
        out[name] = {"tickets": len(ts),
                     **{a: [sum(acc[(t, a)][0] for t in ts), sum(acc[(t, a)][1] for t in ts)]
                        for a in ASK_ARMS}}
    return {"by_set": out, "by_ticket": {f"{t}|{a}": acc[(t, a)] for t in sorted(td)
                                         for a in ASK_ARMS}}


def weighed(by_ticket: dict[str, list[int]], met: collections.Counter,
            gov: dict[int, str]) -> dict[str, Any]:
    """Figure 3: each arm's share at the tickets of a set, each ticket's share
    weighed by how often the runs met it at an impasse, over the tickets of the 28
    the runs met; and the gap `n` less `i`."""
    td = set(d_plan.DEFAULTS)
    out: dict[str, Any] = {"met": sum(met.values()),
                           "at_the_28": sum(v for t, v in met.items() if t in td)}
    for name in ("Dx", "H29"):
        shares = {}
        for a in ("i", "n"):
            num = den = F(0)
            for t, w in met.items():
                if t not in td or gov.get(t) not in SETS[name]:
                    continue
                held, of = by_ticket[f"{t}|{a}"]
                if of:
                    num += w * F(held, of)
                    den += w
            shares[a] = num / den if den else None
        gap = (shares["n"] - shares["i"]
               if shares["n"] is not None and shares["i"] is not None else None)
        out[name] = {a: None if v is None else str(v) for a, v in
                     (("i", shares["i"]), ("n", shares["n"]), ("gap", gap))}
    return out


def asks_at_tickets(rows: list[dict[str, Any]], gov: dict[int, str]) -> dict[str, Any]:
    """Figure 4: ticket 1's answers by kind, the catch-all's whole answers that
    are rules over the space, and the rules over the space at tickets 50 and 64."""
    td = set(d_plan.DEFAULTS)
    t1 = {a: collections.Counter() for a in ("i", "n", "e")}
    whole = {a: [0, 0] for a in ("i", "n")}
    at_50_64 = {a: {"50": 0, "64": 0} for a in ("i", "n")}
    for r in rows:
        if not r["valid"]:
            continue
        a, t = r["arm"], r["ticket"]
        k = kind_at_the_catch_all(r) if gov.get(t) == plan.CATCH_ALL else r["class"]
        if t == 1 and a in t1:
            t1[a][k] += 1
        if t in td and gov[t] == plan.CATCH_ALL and a in whole and r["class"] == WHOLE:
            whole[a][0] += k == SPACE
            whole[a][1] += 1
        if t in (50, 64) and a in at_50_64:
            at_50_64[a][str(t)] += k == SPACE
    return {"ticket_1_asks": {a: dict(sorted(c.items())) for a, c in t1.items()},
            "catch_all_whole_asks": whole, "tickets_50_64": at_50_64}


def _draw(out: dict[str, dict[int, list[str]]], arm: str, ticket: int, payload: Any,
          failure: Any, served_by: Any, retries: Any) -> None:
    if IDR.left_out(failure, payload, served_by, retries):
        return
    cls = NO_RULE if refused_by_the_dsl(payload) else WP.classed(ticket, payload)
    out[arm].setdefault(ticket, []).append(cls)


@lru_cache(maxsize=None)
def _pools() -> str:
    out: dict[str, dict[int, list[str]]] = {"n": {}, "i": {}}
    for s in d_plan.SESSIONS:
        for r in load(d_plan.ask_path(s))["rows"]:
            if r["arm"] in out:
                _draw(out, r["arm"], r["ticket"], r.get("payload"), r.get("failure"),
                      r.get("served_by"), r.get("retries"))
    for s in c_plan.SESSIONS:
        for r in load(c_plan.ask_path(s))["rows"]:
            if r["arm"] == "i":
                _draw(out, "i", r["ticket"], r.get("payload"), r.get("failure"),
                      r.get("served_by"), r.get("retries"))
    loops = [im_plan.run_path("v1n", rep) for rep in range(1, im_plan.REPS + 1)]
    if im_plan.SMOKE_ARM == "v1n":
        loops.insert(0, im_plan.smoke_path())
    for path in loops:
        rec = load(path)
        sent = set(rec.get("notice_at") or [])
        for esc in rec["escalations"]:
            if esc["idx"] in sent:
                c0 = (esc.get("calls") or [{}])[0]
                _draw(out, "i", esc["idx"], c0.get("payload"), c0.get("failure"),
                      c0.get("served_by"), c0.get("retries"))
    return json.dumps({arm: {str(t): cs for t, cs in sorted(by.items())}
                       for arm, by in out.items()})


def pools() -> dict[str, dict[str, list[str]]]:
    """§5.5: every closed draw of arm `n`'s prompt and of arm `i`'s, classed, by
    ticket: the asks v1m's and v1n's first calls at an impasse are set beside."""
    return json.loads(_pools())


def beside_the_pool(drafts: list[dict[str, Any]], arm: str,
                    pool: dict[str, dict[str, list[str]]]) -> list[dict[str, Any]]:
    """Every first call at an impasse, its class beside its prompt's pooled draws:
    arm `n`'s for v1m, arm `i`'s for v1n."""
    text = "n" if arm == "v1m" else "i"
    out = []
    for d in at(drafts, plan.IMPASSE):
        drawn = pool[text].get(str(d["idx"])) or []
        out.append({"idx": d["idx"], "governing": d["governing"], "class": d["class"],
                    "pooled": dict(sorted(collections.Counter(drawn).items())),
                    "pooled_share": None if share(counted([{"class": c} for c in drawn])) is None
                    else str(share(counted([{"class": c} for c in drawn])))})
    return out


# ---------------------------------------------------------------------------
# §0's figures 1 to 8: the drafting reading
# ---------------------------------------------------------------------------

def closed_run_paths() -> dict[str, Path]:
    """The 24 runs the drafting reading reads, by name, in the plans' order."""
    return {f"{key}_{arm}_r{rep}": mod.run_path(arm, rep)
            for key, mod, arms in CLOSED for arm in arms for rep in range(1, mod.REPS + 1)}


def after_the_first(record: dict[str, Any]) -> list[Any]:
    """Figure 6: the impasses; for `H08` and `H28`, the first impasse at a ticket
    it governs and the impasses after it whose ticket lies in its region; the
    impasses either takes; and those after case 1."""
    space, cases, regions, _, _ = _world()
    imps = sorted(x["idx"] for x in record["escalations"] if x["kind"] == plan.IMPASSE)
    pts = {i: gv.point_of(cases[i], space) for i in imps}
    gov = {i: PO.matched(pts[i], regions)[0] for i in imps}
    row: list[Any] = [len(imps)]
    removed: set[int] = set()
    for g in ("H08", "H28"):
        first = next((i for i in imps if gov[i] == g), None)
        after = [] if first is None else [i for i in imps if i > first and regions[g] & pts[i]]
        removed |= set(after)
        row += [first, len(after)]
    return row + [len(removed), sum(1 for i in imps if i > 1)]


def first_arrival(per_run: list[dict[str, Any] | None]) -> dict[str, Any]:
    """Figure 4: how one case met the 24 runs' bases: the impasses, the rules
    that governed it there, and its first calls' classes and verdicts."""
    imp = [d for d in per_run if d is not None and d["cause"] == plan.IMPASSE]
    return {"impasses": len(imp), "governing": sorted({d["governing"] for d in imp}),
            "classes": dict(sorted(collections.Counter(d["class"] for d in imp).items())),
            "verdicts": dict(sorted(collections.Counter(d["verdict"] for d in imp).items()))}


@lru_cache(maxsize=None)
def _drafting_reading() -> str:
    space, cases, regions, truth, queues = _world()
    masks = PC.governed_masks(regions)
    points = space.full.bit_count()
    eight = the_eight()
    imp_im, at_d_im, after_im = {}, {}, {}
    by_text = {t: {g: [0, 0] for g in SHOWN} for t in ("v2b", "v1d", "v1n")}
    h27, whole_rows, with_catch, spaces, lost = 0, [], set(), {}, {}
    met: dict[str, collections.Counter] = {}
    case0, case1, oncall = [], [], collections.Counter()
    either = imps_all = most = v1n_either = v1n_imps = 0
    after_case_1: list[int] = []
    catch_own = 0
    for name, path in closed_run_paths().items():
        rec = load(path)
        arm = name.split("_")[1]
        ds = drafts_of(rec)
        imp = at(ds, plan.IMPASSE)
        atd = [d for d in imp if d["governing"] in plan.DEFAULTS]
        if name.startswith("im_"):
            imp_im[name] = [impasses(rec), len(atd), counted(atd)[1]]
            at_d_im[name] = at_the_defaults_by_rule(ds)
        for g, c in at_the_defaults_by_rule(ds).items():
            t = by_text[TEXT_AT_AN_IMPASSE[arm]][g]
            t[0], t[1] = t[0] + c[0], t[1] + c[1]
        h27 += sum(1 for d in imp if d["governing"] == "H27")
        esc_by = {x["idx"]: x for x in rec["escalations"]}
        imp_idx = sorted(x["idx"] for x in rec["escalations"] if x["kind"] == plan.IMPASSE)
        for d in whole_defaults(ds):
            whole_rows.append([name, d["idx"], d["governing"], d["breadth"],
                               len(esc_by[d["idx"]].get("listed") or []), d["verdict"],
                               sum(1 for i in imp_idx if i > d["idx"])])
            if d["governing"] == plan.CATCH_ALL and d["verdict"] == e.BORN:
                with_catch.add(name)
        right = PC.right_mask(PC.MI.final_engine(rec), truth)
        n_right = right.bit_count()
        spaces[name] = F(n_right, points)
        lost[name] = [n_right, points - n_right,
                      sum((masks[h] & ~right).bit_count() for h in eight),
                      sum((masks[g] & ~right).bit_count() for g in plan.DEFAULTS)]
        catch_own += (masks[plan.CATCH_ALL] & ~right).bit_count()
        met[name] = collections.Counter(d["idx"] for d in atd)
        by_idx = {d["idx"]: d for d in ds}
        case0.append(by_idx.get(0))
        case1.append({**by_idx[1], "run": name} if 1 in by_idx else None)
        row = after_the_first(rec)
        if name.startswith("im_"):
            after_im[name] = row
        either += row[5]
        imps_all += row[0]
        most = max(most, row[5])
        after_case_1.append(row[6])
        if name.startswith("im_v1n"):
            v1n_either += row[5]
            v1n_imps += row[0]
        for x in rec["escalations"]:
            if governing(x["idx"]) in ONCALL_RULES:
                oncall[x["kind"]] += 1
    rows, gov = default_rows()
    asks = asks_at_the_defaults(rows, gov)
    by_set = asks["by_set"]
    gaps = {k: str(F(*by_set[k]["n"]) - F(*by_set[k]["i"])) for k in ("Dx", "H29")}
    v1n_met = sum((met[n] for n in met if n.startswith("im_v1n")), collections.Counter())
    all_met = sum(met.values(), collections.Counter())
    tickets = asks_at_tickets(rows, gov)
    tickets["tickets_50_64"]["met"] = {str(t): sum(1 for c in met.values() if c.get(t))
                                       for t in (50, 64)}
    c0 = first_arrival(case0)
    c1 = first_arrival(case1)
    others = [n for n in spaces if n not in with_catch]
    reading = {
        "impasses_im": imp_im, "at_the_defaults_im": at_d_im, "by_text": by_text,
        "impasses_at_h27": h27, "whole_defaults": whole_rows,
        "catch_alls_over_the_space": sum(1 for r in whole_rows
                                         if r[2] == plan.CATCH_ALL and r[3] == THE_REGION
                                         and regions[plan.CATCH_ALL] == space.full),
        "space_medians": {
            "with_a_catch_all": [len(with_catch),
                                 str(median([spaces[n] for n in sorted(with_catch)]))],
            "others": [len(others), str(median([spaces[n] for n in others]))]},
        "asks_at_the_defaults": by_set, "gaps": gaps,
        "weighed": {"v1n": weighed(asks["by_ticket"], v1n_met, gov),
                    "all": weighed(asks["by_ticket"], all_met, gov)},
        "case_0": {"impasses": c0["impasses"], "governing": c0["governing"],
                   "whole": c0["classes"].get(WHOLE, 0)},
        "case_1": {"impasses": c1["impasses"], "governing": c1["governing"],
                   "classes": c1["classes"], "verdicts": c1["verdicts"],
                   "unplaced_in": sorted(d["run"] for d in case1
                                         if d is not None and d["verdict"] == e.UNPLACED)},
        **tickets,
        "lost": lost,
        "lost_totals": {"lost": sum(v[1] for v in lost.values()),
                        "under_the_eight": sum(v[2] for v in lost.values()),
                        "more_than_half": sum(1 for v in lost.values() if 2 * v[2] > v[1]),
                        "defaults_own": sum(v[3] for v in lost.values()),
                        "runs_with_the_defaults_own": sum(1 for v in lost.values() if v[3]),
                        "catch_alls_own": catch_own},
        "the_eight": eight, "the_eight_govern": sum(masks[h].bit_count() for h in eight),
        "after_the_first": after_im,
        "after_the_first_totals": {"either": either, "impasses": imps_all,
                                   "most_in_a_run": most, "v1n": [v1n_either, v1n_imps],
                                   "after_case_1": [min(after_case_1), max(after_case_1)]},
        "oncall": {c: oncall.get(c, 0) for c in plan.CAUSES},
        **figure_8(),
    }
    return json.dumps(reading, default=str)


def drafting_reading() -> dict[str, Any]:
    """§0's figures 1 to 8, recomputed from the closed records and the text."""
    return json.loads(_drafting_reading())


def drafting_as_declared(got: dict[str, Any]) -> dict[str, bool]:
    """Each of §0's figures against `got`, figure 9, the schedule, and the
    defaults' three sets against the text."""
    d = plan.DECLARED
    out = {k: got.get(k) == d[k] for k in d if k != "schedule"}
    out["schedule"] = [list(x) for x in plan.schedule()] == d["schedule"]
    text = the_defaults_from_the_text()
    out["defaults"] = list(plan.DEFAULTS) == text["defaults"]
    out["crossing"] = list(plan.CROSSING) == text["crossing"]
    out["catch_all"] = [plan.CATCH_ALL] == text["catch_all"]
    return out


def transcriber_figures() -> dict[str, Any]:
    """The transcriber under v1c and every draw, `placement/references.py`'s."""
    return W.transcriber_figures()
