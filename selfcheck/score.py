"""
THE STAGE of `PLAN_SELFCHECK.md` §8: at a reported error, an edit with no model
that checks itself against its own log, on twenty policies no arm has run on,
scored. Zero API calls.

It refuses while §0 is unsigned, before it builds or measures anything; no flag
skips that. `--dry-run` runs `SC-g1` to `SC-g3`, prints §1's counts and writes
nothing. Then, each run in one process and the runs side by side:

  1. the checks, and with them the rehearsal: the seven new arms on 204 starts
     already spent. Its digest must be §7's, or the stage stops before any arm
     runs on one of the twenty new policies;
  2. the stage: thirteen arms on the twenty policies' 140 bases, under the three
     draws;
  3. `SC-a` to `SC-g`, each with §0's label, and the readings of `SC-h`.

**Every final list is installed in a fresh rung 2 engine**, and the stage stops
before it writes if one is decided otherwise than it was read, or if a run
breaks what `SC-g3` asks: that is an instrument failure, not a row.

**The record keeps every run as a row**, in `COLUMNS["runs"]`' order, and every
base with its damages. What a row of §0 reads is kept as an exact fraction, with
its decimal beside it; `right` is the integer weight a final list decides right,
over `traffic_total`. Tables are written one row a line.

**On the rehearsal's starts `told` and `table` are not run again.**
`results_edit/score.json` holds those runs, exactly, and owns them; they are read
from there, so that §0's rows can be read on the rehearsal as the plan did.

Surfaces: the traffic of `harness/domain.py`'s sampling distribution, for every
row; the exhaustive space, 134,400 points, beside it. Neither is the corpus.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure of the twenty new
policies existed; the gate is what says so. The rehearsal's figures are the
drafter's of §0, measured again by this package.

    python3 -m selfcheck.score --dry-run           # SC-g1..SC-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m selfcheck.score    # SC-a to SC-g, and the readings of SC-h
"""

from __future__ import annotations

import json
import statistics
import sys
import time
from fractions import Fraction as F
from functools import lru_cache
from typing import Any, NamedTuple, Sequence

from edit import material as M
from edit import plan as EP
from edit import runs as ER
from edit import score as ESC
from edit.lists import values
from erring.score import dumps
from harness.provenance import describe, environment

from . import gates, material, plan, runs
from .material import Base_of, Level, Who
from .runs import Measured

exact, spread, over_draws, LOST_AS = ESC.exact, ESC.spread, ESC.over_draws, ESC.LOST_AS
COLUMNS = {
    "runs": ["who", "level", "draw", "arm", "right", "traffic", "closed", "points", "repaired",
             "broke", "broke_unnoticed", "broke_unseen", *(f"repaired_{x}" for x in LOST_AS),
             "notices", "false", "undecided", "edits_by_widened", "rows", "lists_tried", "idle",
             "moved", "served", "rules", "silent_passes", "counted", "refused", "only_row",
             "passes_turned", "coin_p", "broken_by_quarter", "seconds"],
    "bases": ESC.COLUMNS["bases"],
}
GROUPS: dict[str, tuple[Level, ...]] = {"one": plan.KINDS, "three": (3,), "six": (6,)}
CONTRASTS = {"SC-d": ("checked", "told"), "SC-e": ("checked", "table"),
             "SC-f": ("checked", "coin"), "SC-g": ("checked_100", "table_100")}


# ---------------------------------------------------------------------------
# A run against its base
# ---------------------------------------------------------------------------

class Ended(NamedTuple):
    """What a row reads of a run another record holds."""
    traffic: int
    points: int


class Read(ESC.Read):
    """The runs of a set of bases, each set against its base. A base's `who` may
    be one of this plan's, which `edit/score.py` does not know."""

    def __init__(self, done: dict[runs.Run_of, Any], bases: Sequence[Base_of]) -> None:
        self.done, self.bases = done, list(bases)
        self.total, self.n = M.traffic().total, M.points().n
        self.had, self.lost = {}, {}
        for b in self.bases:
            s = material.start(*b)
            self.had[b] = (M.traffic().of(s.agreed), s.agreed.bit_count())
            self.lost[b] = tuple(M.traffic().of(m) for m in s.lost)


def by_policy(r: Read, bases: Sequence[Base_of], arm: str, other: str,
              surface: str = "traffic") -> dict[Who, F]:
    """§3's value of a policy: the mean over its bases of the median over the
    draws of what one arm's final list decides right beyond the other's."""
    each: dict[Who, list[F]] = {}
    for b in bases:
        each.setdefault(b[0], []).append(
            over_draws(lambda k: r.more(b, k, arm, other, surface)))
    return {who: sum(xs) / len(xs) for who, xs in each.items()}


def above(r: Read, bases: Sequence[Base_of], arm: str) -> dict[Who, tuple[int, int]]:
    """For each policy, the runs that end above their untouched base, and all."""
    out: dict[Who, tuple[int, int]] = {}
    for b in bases:
        n, of = out.get(b[0], (0, 0))
        out[b[0]] = (n + sum(r.side(b, k, arm) == 1 for k in (1, 2, 3)), of + 3)
    return out


# ---------------------------------------------------------------------------
# The rows. All of them hold on their line
# ---------------------------------------------------------------------------

def median_row(name: str, value: dict[Who, F]) -> dict[str, Any]:
    """A row read on the median of the policies' values."""
    return _row(name, value, lambda v: statistics.median(v.values()),
                per_policy={str(p): exact(v) for p, v in value.items()})


def count_row(name: str, counts: dict[Who, tuple[int, int]]) -> dict[str, Any]:
    """A row read on a share of runs."""
    return _row(name, counts, lambda c: F(sum(n for n, _ in c.values()),
                                          sum(of for _, of in c.values())),
                runs=sum(n for n, _ in counts.values()), of=sum(of for _, of in counts.values()),
                per_policy={str(p): list(c) for p, c in counts.items()})


def _row(name: str, by: dict[Who, Any], statistic: Any, **more: Any) -> dict[str, Any]:
    """Thin where leaving out one policy, whichever, would turn the verdict."""
    line, value = plan.LINES[name], statistic(by)
    holds = value >= line
    turn = [p for p in by
            if (statistic({q: x for q, x in by.items() if q != p}) >= line) != holds]
    return {"verdict": "holds" if holds else "refuted", "holds": holds, "thin": bool(turn),
            "value": exact(value), "line": exact(line), "holds_at": ">=",
            "turned_without": [str(p) for p in turn], **more}


def verdicts(r: Read) -> dict[str, Any]:
    """`SC-a` to `SC-g` over a set of bases, by §0's statistics."""
    one, six = r.at(plan.KINDS), r.at((plan.ROW_MANY,))
    return {
        "SC-a": count_row("SC-a", above(r, one, "checked")),
        "SC-b": median_row("SC-b", {b[0]: over_draws(lambda k: r.closed(b, k, "checked"))
                                    for b in six}),
        "SC-c": count_row("SC-c", above(r, six, "checked_100")),
        **{name: median_row(name, by_policy(r, one, *arms)) for name, arms in CONTRASTS.items()},
    }


def as_the_rows_read(r: Read) -> dict[str, Any]:
    """§0's statistics over bases no row reads: no verdict and no label."""
    return {name: {k: row[k] for k in ("value", "runs", "of", "per_policy") if k in row}
            | {"would_hold": row["holds"]} for name, row in verdicts(r).items()}


# ---------------------------------------------------------------------------
# The readings of SC-h
# ---------------------------------------------------------------------------

def an_arm(r: Read, bases: Sequence[Base_of], arm: str) -> dict[str, Any]:
    """One arm over some bases: what it closes, on which side of its base each
    run ends, what it repairs and breaks and when, and what it hears and does."""
    ms: list[Measured] = [r.of(b, k, arm) for b in bases for k in (1, 2, 3)]
    gap = 3 * sum(r.total - r.had[b][0] for b in bases)
    broke, notices = sum(m.broke for m in ms), sum(m.notices for m in ms)
    out: dict[str, Any] = {"runs": len(ms)}
    for surface in ("traffic", "space"):
        sides = [r.side(b, k, arm, surface) for b in bases for k in (1, 2, 3)]
        each = [over_draws(lambda k: r.closed(b, k, arm, surface)) for b in bases]
        out[surface] = {
            "closed": spread(each), "above": sides.count(1), "level": sides.count(0),
            "below": sides.count(-1), "closed_by_base": [float(x) for x in each]}
    lost = [3 * sum(r.lost[b][i] for b in bases) for i in range(3)]
    fell = [r.had[m.base][0] - m.traffic for m in ms if m.traffic < r.had[m.base][0]]
    out |= {
        "repaired_of_gap": sum(m.repaired for m in ms) / gap,
        "broke_of_gap": broke / gap,
        "broke_unnoticed": sum(m.unnoticed for m in ms) / broke if broke else None,
        "broke_unseen": sum(m.unseen for m in ms) / broke if broke else None,
        "runs_that_break_nothing": sum(m.broke == 0 for m in ms),
        "a_run_below_lost": spread([F(x, r.total) for x in fell]) if fell else None,
        "broken_of_gap_by_quarter": [sum(m.standing[q] for m in ms) / gap
                                     for q in range(len(runs.MARKS))] if ms[0].standing else None,
        "repaired_by_error": {name: sum(m.by_error[i] for m in ms) / n if n else None
                              for i, (name, n) in enumerate(zip(LOST_AS, lost))},
        "notices": {"all": notices, "median": statistics.median(m.notices for m in ms),
                    "false": sum(m.false for m in ms), "undecided": sum(m.undecided for m in ms)},
        "did": {"edits_by_widened": [sum(m.edits[n] for m in ms)
                                     for n in range(ER.EDITS_LISTED + 1)],
                "rows": sum(m.rows for m in ms)},
        "the_check": {name: sum(getattr(m.counts, name) for m in ms)
                      for name in ms[0].counts._fields} if ms[0].counts else None,
        "coin_p": spread([m.p for m in ms]) if ms[0].p is not None else None,
        "lists_tried": sum(m.tried for m in ms),
        "served_more": spread([r.of(b, k, arm).served - served(b)
                               for b in bases for k in (1, 2, 3)]),
        "seconds": {"all": round(sum(m.seconds for m in ms), 1),
                    "most": max(m.seconds for m in ms)},
    }
    return out


@lru_cache(maxsize=None)
def served(b: Base_of) -> int:
    """The arrivals an untouched base routes right."""
    agreed = material.start(*b).agreed
    return sum(1 for t in M.arrivals() if agreed & M.points().mask(t))


def groups(r: Read) -> dict[str, list[Base_of]]:
    return {name: r.at(levels) for name, levels in GROUPS.items()}


def readings(r: Read, arms: Sequence[str]) -> dict[str, Any]:
    """`SC-h` over the bases of one set of policies: each arm, by how much was
    wrong and by the kind of damage."""
    return {"arms": {name: {arm: an_arm(r, bases, arm) for arm in arms}
                     for name, bases in groups(r).items()},
            "by_kind": {kind: {arm: an_arm(r, r.at((kind,)), arm) for arm in arms}
                        for kind in plan.KINDS}}


def the_rows_elsewhere(r: Read) -> dict[str, Any]:
    """The rows' statistics at every level and over both surfaces: the runs above
    their base, and the four contrasts."""
    out = {}
    for name, bases in groups(r).items():
        ends = {}
        for arm in ("checked", "checked_100", "checked_20"):
            each = above(r, bases, arm).values()
            n, of = sum(x for x, _ in each), sum(x for _, x in each)
            ends[arm] = {"above": n, "of": of, "at_nine_tenths": F(n, of) >= plan.SC_A}
        out[name] = {"above": ends, "contrasts": {
            row: {surface: spread(by_policy(r, bases, *arms, surface).values())
                  for surface in ("traffic", "space")} for row, arms in CONTRASTS.items()}}
    return out


# ---------------------------------------------------------------------------
# The rehearsal, with the two arms PLAN_EDIT.md's record holds
# ---------------------------------------------------------------------------

def of_plan_edit() -> dict[runs.Run_of, Ended]:
    """`told` and `table` on the rehearsal's starts, under every reviewer."""
    d = json.loads(EP.SCORE_PATH.read_text())
    at = {name: i for i, name in enumerate(d["columns"]["runs"])}
    called = {theirs: ours for ours, theirs in plan.IN_EDIT.items()}
    out = {}
    for part in ("stage", "rehearsal", "compiles"):
        for x in d[part]["runs"]:
            if x[at["arm"]] in called:
                who = x[at["who"]]
                who = f"{material.OF_EDIT}{who}" if isinstance(who, int) else who
                out[who, x[at["level"]], x[at["draw"]], called[x[at["arm"]]]] = Ended(
                    x[at["right"]], x[at["points"]])
    return out


def closed_table(r: Read, arms: Sequence[str]) -> dict[str, Any]:
    """§0's tables: by traffic, the gap closed and the runs above, by level."""
    return {name: {arm: {"closed": spread([over_draws(lambda k: r.closed(b, k, arm))
                                           for b in bases]),
                         "above": sum(r.side(b, k, arm) == 1 for b in bases for k in (1, 2, 3)),
                         "of": 3 * len(bases)} for arm in arms}
            for name, bases in groups(r).items()}


def rehearsal(rehearsed: dict[runs.Run_of, Measured], digest: str) -> dict[str, Any]:
    done = {**of_plan_edit(), **rehearsed}
    on_edit, on_copies = Read(done, material.edit_bases()), Read(done, material.copies())
    named = Read(done, material.compiles())
    return {
        "what": "bases already spent, which no row reads: PLAN_EDIT.md's 140, the hidden "
                "policy's 60 copies and four recorded compiles",
        "beside": f"told and table are read from {EP.SCORE_PATH}, which owns them",
        "digest": digest,
        "plan_edit": {"as_the_rows_read_them": as_the_rows_read(on_edit),
                      "section_0": closed_table(on_edit, plan.EVERY_ARM),
                      "readings": readings(on_edit, plan.ARMS)},
        "hidden": {"section_0": closed_table(on_copies, plan.EVERY_ARM),
                   "readings": readings(on_copies, plan.ARMS)},
        "compiles": {b[0]: {"untouched": named.had[b][0] / named.total,
                            **{arm: [named.of(b, k, arm).traffic / named.total for k in (1, 2, 3)]
                               for arm in plan.EVERY_ARM}} for b in named.bases},
        "runs": run_table(Read(done, material.rehearsal()), plan.ARMS),
    }


# ---------------------------------------------------------------------------
# The record's tables
# ---------------------------------------------------------------------------

def run_row(r: Read, m: Measured) -> list[Any]:
    t = r.total
    return [m.who, m.level, m.k, m.arm, m.traffic, m.traffic / t,
            float(r.closed(m.base, m.k, m.arm)), m.points, m.repaired / t, m.broke / t,
            m.unnoticed / t, m.unseen / t, *(x / t for x in m.by_error), m.notices, m.false,
            m.undecided, list(m.edits), m.rows, m.tried, m.idle, m.moved, m.served, m.rules,
            *(m.counts or [None] * 5), None if m.p is None else str(m.p),
            [x / t for x in m.standing], m.seconds]


def run_table(r: Read, arms: Sequence[str]) -> list[list[Any]]:
    return [run_row(r, r.of(b, k, arm)) for b in r.bases for k in (1, 2, 3) for arm in arms]


def base_row(r: Read, b: Base_of) -> list[Any]:
    s, t = material.start(*b), r.total
    had, points = r.had[b]
    damages = [[d.kind, d.before.name, [values(d.before.rule.box), d.before.rule.queue],
                None if d.after is None else [values(d.after.rule.box), d.after.rule.queue],
                str(d.before.key), None if d.after is None else str(d.after.key)]
               for d in s.base.damages]
    return [*b, had, had / t, (t - had) / t, points, served(b), *(x / t for x in r.lost[b]),
            s.base.redrawn, damages]


# ---------------------------------------------------------------------------
# The runs
# ---------------------------------------------------------------------------

class Broken(SystemExit):
    """An instrument failure: the stage stops, and nothing is written."""


def run_all(bases: Sequence[Base_of], arms: Sequence[str]) -> dict[runs.Run_of, Measured]:
    """Every arm on every base under the three draws, side by side."""
    runs.warm(bases)
    todo = sorted(((*b, k, arm) for b in bases for k in (1, 2, 3) for arm in arms),
                  key=runs.weight)
    with runs.pool() as workers:
        got = workers.map(runs.one, todo, chunksize=1)
    bad = [p for _, faults in got for p in faults]
    if bad:
        raise Broken(f"\nREFUSED: {len(bad)} times a run broke what must hold, and nothing was "
                     f"written: {bad[:3]}\n")
    return {(m.who, m.level, m.k, m.arm): m for m, _ in got}


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def print_counts(counts: dict[str, Any]) -> None:
    print("\n  §1's counts, from the material alone (no arm has run on the twenty policies):")
    for name, x in counts.items():
        if isinstance(x, dict):
            print(f"    {name}:")
            for k, v in x.items():
                print(f"      {k}: {v}")
        else:
            print(f"    {name}: {x}")


def print_rows(rows: dict[str, Any]) -> None:
    for name, r in rows.items():
        n = f"  ({r['runs']} of {r['of']})" if "of" in r else ""
        print(f"  {name}: {'holds' if r['holds'] else 'REFUTED'}{', thin' if r['thin'] else ''}  "
              f"{r['value']['decimal']:+.4f} against {r['holds_at']} {r['line']['decimal']:g}{n}")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("selfcheck/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_SELFCHECK.md — AN EDIT WITH NO MODEL THAT CHECKS ITSELF, ON TWENTY POLICIES")
    print("=" * 78, flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    print_counts(checks.counts)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if dry:
        print(f"\n  --dry-run: the checks ran and nothing was written "
              f"({time.time() - t0:.0f} s).")
        return 0

    t1 = time.time()
    bases = material.stage_bases()
    done = run_all(bases, plan.EVERY_ARM)
    t2 = time.time()
    print(f"\n  the twenty policies: {len(done)} runs ({t2 - t1:.0f} s)\n", flush=True)
    stage = Read(done, bases)
    rows = verdicts(stage)
    print_rows(rows)
    plan.OUT.mkdir(exist_ok=True)
    plan.SCORE_PATH.write_text(dumps({
        "_env": environment(policies=plan.POLICIES, rho=plan.RHO, kinds=list(plan.KINDS),
                            levels=list(plan.LEVELS), draws=list(plan.DRAWS),
                            coverage=str(plan.COVERAGE), rates=[str(x) for x in EP.RATES],
                            at_decided=str(plan.AT_DECIDED), at_undecided=plan.AT_UNDECIDED,
                            arms=list(plan.EVERY_ARM)),
        "what": "at a reported error, an edit with no model that refuses a change its own log "
                "speaks against: twenty new policies of PLAN_SENSITIVITY.md's family, 140 "
                "damaged bases, thirteen arms under three draws of the channel",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any figure of the twenty new policies "
                      "existed",
        "surface": "the traffic of harness/domain.py's sampling distribution, for every row; the "
                   "exhaustive space, 134,400 points, beside it",
        "columns": COLUMNS,
        "order": "a list `closed_by_base` follows its set's table of bases, at the levels it reads",
        "gates": {"SC-g1": checks.g1, "SC-g2": checks.g2, "SC-g3": checks.g3, "SC-g4": checks.g4},
        "dry_run_counts": checks.counts,
        "traffic_total": stage.total,
        "rows": rows,
        "readings": {**readings(stage, plan.EVERY_ARM), "elsewhere": the_rows_elsewhere(stage)},
        "rehearsal": rehearsal(checks.rehearsed, checks.g2["digest"]),
        "stage": {"bases": [base_row(stage, b) for b in bases],
                  "runs": run_table(stage, plan.EVERY_ARM)},
        "installed_again": len(checks.rehearsed) + len(done),
        "seconds": {"checks": round(t1 - t0, 1), "stage": round(t2 - t1, 1),
                    "all": round(time.time() - t0, 1), "workers": runs.WORKERS},
    }) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
