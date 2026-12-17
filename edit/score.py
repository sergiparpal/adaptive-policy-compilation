"""
THE STAGE of `PLAN_EDIT.md` §8: an edit with no model, told of errors by a
channel, on twenty policies it has never run on, scored. Zero API calls.

It refuses while §0 is unsigned, before it builds or measures anything; no flag
skips that. `--dry-run` runs `ED-g1` to `ED-g3`, prints §1's counts and writes
nothing. Then, each run in one process and the runs side by side:

  1. the rehearsal: every arm on the hidden policy's 60 damaged copies, under
     the three draws. Its outcomes must give §8's digest, or the stage stops
     before any arm runs on one of the twenty policies;
  2. the four recorded compiles, every arm but `undo`;
  3. the stage: every arm on the twenty policies' 140 bases;
  4. `ED-a` to `ED-g`, each with §0's label, and the readings of `ED-h`.

`table` is also run under the two reviewers who err, which `ED-h` reads.

**Every final list is installed in a fresh rung 2 engine**, and the stage stops
before it writes if one is decided otherwise than it was read, or if a run
breaks what `ED-g3` asks: that is an instrument failure, not a row.

**The record keeps every run as a row**, in `COLUMNS["runs"]`' order, and every
base with its damages. A share of traffic is kept exactly where a row or a run's
end rests on it: `right` is the integer weight the final list decides right,
over `traffic_total`. Everything else of a run is a decimal. Tables are written
one row a line.

Surfaces: the traffic of `harness/domain.py`'s sampling distribution, for every
row; the exhaustive space, 134,400 points, beside it. Neither is the corpus.

PROVENANCE: PRE-REGISTERED. §0 was signed before any figure here existed; the
gate is what says so. The rehearsal's and the compiles' figures are the
drafter's of §0, measured again by this package.

    python3 -m edit.score --dry-run           # ED-g1..ED-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m edit.score    # ED-a to ED-g, and the readings of ED-h
"""

from __future__ import annotations

import statistics
import sys
import time
from fractions import Fraction as F
from functools import lru_cache
from typing import Any, Callable, Iterable, Sequence

from erring import score as ES
from harness.provenance import describe, environment

from . import gates, material, plan, runs
from .lists import values
from .material import Level
from .runs import Measured

dumps = ES.dumps                   # JSON with every table one row a line, PLAN_ERRING.md's
LOST_AS = ("no_rule", "absent", "beaten")
COLUMNS = {
    "runs": ["who", "level", "draw", "arm", "right", "traffic", "closed", "points", "repaired",
             "broke", "broke_unnoticed", *(f"repaired_{x}" for x in LOST_AS), "notices", "false",
             "undecided", "edits_by_widened", "rows", "nothing", "lists_tried", "idle", "moved",
             "served", "rules", "seconds"],
    "bases": ["who", "level", "right", "traffic", "gap", "points", "served",
              *(f"lost_{x}" for x in LOST_AS), "redrawn", "damages"],
}
GROUPS: dict[str, tuple[Level, ...]] = {"one": plan.KINDS, "three": (3,), "six": (6,)}
PARTS_READ = {"keeping": ("told", "no_keep"), "remembering": ("told", "no_memory"),
              "widening": ("told", "priorities"),
              "keeping_without_memory": ("no_memory", "neither")}


# ---------------------------------------------------------------------------
# A run against its base
# ---------------------------------------------------------------------------

Base_of = tuple[int | str, Level | None]
Runs = dict[tuple[int | str, Level | None, int, str], Measured]


def exact(x: F) -> dict[str, Any]:
    return {"fraction": f"{x.numerator}/{x.denominator}", "decimal": float(x)}


class Read:
    """The runs of a set of bases, each set against its base."""

    def __init__(self, done: Runs, bases: Sequence[Base_of]) -> None:
        self.done, self.bases = done, list(bases)
        self.total, self.n = material.traffic().total, material.points().n
        self.had = {}              # what each base decides right, by traffic and over the space
        self.lost = {}
        for b in self.bases:
            s = runs.start(*b)
            self.had[b] = (material.traffic().of(s.agreed), s.agreed.bit_count())
            self.lost[b] = tuple(material.traffic().of(m) for m in s.lost)

    def of(self, b: Base_of, k: int, arm: str) -> Measured:
        return self.done[b[0], b[1], k, arm]

    def closed(self, b: Base_of, k: int, arm: str, surface: str = "traffic") -> F:
        m = self.of(b, k, arm)
        end, had, whole = ((m.traffic, self.had[b][0], self.total) if surface == "traffic"
                           else (m.points, self.had[b][1], self.n))
        return 1 - F(whole - end, whole - had)

    def side(self, b: Base_of, k: int, arm: str, surface: str = "traffic") -> int:
        """1 where the run ends above its untouched base, 0 level, -1 below."""
        m = self.of(b, k, arm)
        d = (m.traffic - self.had[b][0] if surface == "traffic" else m.points - self.had[b][1])
        return (d > 0) - (d < 0)

    def more(self, b: Base_of, k: int, arm: str, other: str, surface: str = "traffic") -> F:
        """What one arm's final list decides right beyond another's."""
        x, y = self.of(b, k, arm), self.of(b, k, other)
        return (F(x.traffic - y.traffic, self.total) if surface == "traffic"
                else F(x.points - y.points, self.n))

    def at(self, levels: Iterable[Level | None]) -> list[Base_of]:
        levels = tuple(levels)
        return [b for b in self.bases if b[1] in levels]


def over_draws(f: Callable[[int], F]) -> F:
    """A base's value: the median over its three draws."""
    return statistics.median(f(k) for k in (1, 2, 3))


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

def median_row(name: str, value: dict[int | str, F], holds: Callable[[F], bool]
               ) -> dict[str, Any]:
    """A row read on the median of the policies' values; thin when the median of
    the other nineteen would turn it, whichever is left out."""
    got = statistics.median(value.values())
    turn = [p for p in value if holds(statistics.median(v for q, v in value.items() if q != p))
            != holds(got)]
    return _row(name, holds(got), turn, got,
                per_policy={str(p): exact(v) for p, v in value.items()})


def count_row(name: str, counts: dict[int | str, tuple[int, int]], holds: Callable[[F], bool]
              ) -> dict[str, Any]:
    """A row read on a share of runs; thin when leaving out one policy's would
    turn it."""
    n, of = (sum(c[i] for c in counts.values()) for i in (0, 1))
    turn = [p for p, (a, b) in counts.items() if holds(F(n - a, of - b)) != holds(F(n, of))]
    return _row(name, holds(F(n, of)), turn, F(n, of), runs=n, of=of,
                per_policy={str(p): list(c) for p, c in counts.items()})


def _row(name: str, holds: bool, turn: Sequence[Any], value: F, **more: Any) -> dict[str, Any]:
    line = plan.LINES[name]
    return {"verdict": "holds" if holds else "refuted", "holds": holds, "thin": bool(turn),
            "value": exact(value), "line": exact(line), "holds_at": ">" if name == "ED-c" else ">=",
            "turned_without": [str(p) for p in turn], **more}


def verdicts(r: Read) -> dict[str, Any]:
    """`ED-a` to `ED-g` over a set of bases, by §0's statistics. `who` stands for
    the policy: at one damage it has five bases, at six it has one."""
    one, six = r.at(plan.KINDS), r.at((plan.ROW_MANY,))
    line = plan.LINES

    def at_least(name: str) -> Callable[[F], bool]:
        return lambda v: v >= line[name]

    def part(name: str, other: str) -> dict[str, Any]:
        return median_row(name, {b[0]: over_draws(lambda k: r.more(b, k, "told", other))
                                 for b in six}, at_least(name))

    def ends(bases: Sequence[Base_of], arm: str, side: int) -> dict[Any, tuple[int, int]]:
        out: dict[Any, tuple[int, int]] = {}
        for b in bases:
            n, of = out.get(b[0], (0, 0))
            out[b[0]] = (n + sum(r.side(b, k, arm) == side for k in (1, 2, 3)), of + 3)
        return out

    rows = {
        "ED-a": median_row("ED-a", {b[0]: over_draws(lambda k: r.closed(b, k, "told"))
                                    for b in six}, at_least("ED-a")),
        "ED-b": count_row("ED-b", ends(one, "told", 1), at_least("ED-b")),
        "ED-c": count_row("ED-c", ends(six, "only_wrong", -1), lambda v: v > line["ED-c"]),
        "ED-d": part("ED-d", "no_keep"),
        "ED-e": part("ED-e", "no_memory"),
        "ED-f": count_row("ED-f", ends(six, "errs_100", 1), at_least("ED-f")),
        "ED-g": part("ED-g", "priorities"),
    }
    rows["ED-a"]["gap_was_easy"] = F(rows["ED-a"]["value"]["fraction"]) < plan.EASY_GAP
    return rows


def as_the_rows_read(r: Read) -> dict[str, Any]:
    """§0's statistics over the hidden policy's copies, which no row reads: no
    verdict, and no thin label, which is about leaving out a policy."""
    return {name: {k: row[k] for k in ("value", "runs", "of") if k in row}
            | {"would_hold": row["holds"]} for name, row in verdicts(r).items()}


# ---------------------------------------------------------------------------
# The readings of ED-h
# ---------------------------------------------------------------------------

def spread(xs: Sequence[Any]) -> dict[str, float]:
    """The median with its quartiles, and the ends."""
    xs = list(xs)
    q = statistics.quantiles(xs, n=4) if len(xs) > 1 else [xs[0]] * 3
    return {"median": float(statistics.median(xs)), "q1": float(q[0]), "q3": float(q[2]),
            "least": float(min(xs)), "most": float(max(xs))}


def an_arm(r: Read, bases: Sequence[Base_of], arm: str) -> dict[str, Any]:
    """One arm over some bases: what it closes, on which side of its base each
    run ends, what it repairs and breaks, and what it hears and does."""
    ms = [r.of(b, k, arm) for b in bases for k in (1, 2, 3)]
    gap = 3 * sum(r.total - r.had[b][0] for b in bases)
    broke = sum(m.broke for m in ms)
    out: dict[str, Any] = {"runs": len(ms)}
    for surface in ("traffic", "space"):
        sides = [r.side(b, k, arm, surface) for b in bases for k in (1, 2, 3)]
        each = [over_draws(lambda k: r.closed(b, k, arm, surface)) for b in bases]
        out[surface] = {
            "closed": spread(each), "above": sides.count(1), "level": sides.count(0),
            "below": sides.count(-1), "closed_by_base": [float(x) for x in each]}
    lost = [3 * sum(r.lost[b][i] for b in bases) for i in range(3)]
    tried = sum(m.tried for m in ms)
    notices = sum(m.notices for m in ms)
    out |= {
        "repaired_of_gap": sum(m.repaired for m in ms) / gap,
        "broke_of_gap": broke / gap,
        "broke_unnoticed": sum(m.unnoticed for m in ms) / broke if broke else None,
        "runs_that_break_nothing": sum(m.broke == 0 for m in ms),
        "repaired_by_error": {name: sum(m.by_error[i] for m in ms) / n if n else None
                              for i, (name, n) in enumerate(zip(LOST_AS, lost))},
        "notices": {"all": notices, "median": statistics.median(m.notices for m in ms),
                    "false": sum(m.false for m in ms), "undecided": sum(m.undecided for m in ms)},
        "did": {"edits_by_widened": [sum(m.edits[n] for m in ms)
                                     for n in range(runs.EDITS_LISTED + 1)],
                "rows": sum(m.rows for m in ms), "nothing": sum(m.nothing for m in ms)},
        "lists_tried": {"all": tried, "a_notice": tried / notices if notices else None},
        "idle_placements": sum(m.idle for m in ms),
        "choices_moved_by_keeping": sum(m.moved for m in ms),
        "served_more": spread([m.served - served(b) for b in bases
                               for m in [r.of(b, k, arm) for k in (1, 2, 3)]]),
        "seconds": {"all": round(sum(m.seconds for m in ms), 1),
                    "most": max(m.seconds for m in ms)},
    }
    return out


@lru_cache(maxsize=None)
def served(b: Base_of) -> int:
    """The arrivals an untouched base routes right."""
    s, pts = runs.start(*b), material.points()
    bits = (pts.mask(t) for t in material.arrivals())
    return sum(1 for bit in bits if s.agreed & bit)


def part_worth(r: Read, bases: Sequence[Base_of], arm: str, without: str) -> dict[str, Any]:
    return {surface: spread([over_draws(lambda k: r.more(b, k, arm, without, surface))
                             for b in bases]) for surface in ("traffic", "space")}


def by_size(r: Read, bases: Sequence[Base_of], arm: str = "told") -> dict[str, Any]:
    """The bases in order of their gap, and what the arm closes in the smaller
    half and in the larger."""
    got = sorted((F(r.total - r.had[b][0], r.total),
                  over_draws(lambda k: r.closed(b, k, arm)), str(b)) for b in bases)
    half = len(got) // 2
    return {"smaller_half": float(statistics.median(x[1] for x in got[:half])),
            "larger_half": float(statistics.median(x[1] for x in got[-half:])),
            "gap_and_closed": [[b, float(g), float(c)] for g, c, b in got]}


def readings(r: Read) -> dict[str, Any]:
    """`ED-h` over the bases of one set of policies, each reading by level."""
    groups = {name: r.at(levels) for name, levels in GROUPS.items()}
    lines = {"ED-b": ("told", plan.ED_B), "ED-f": ("errs_100", plan.ED_F)}
    every = {}
    for name, bases in groups.items():
        every[name] = {row: {"above": sum(r.side(b, k, arm) == 1 for b in bases for k in (1, 2, 3)),
                             "of": 3 * len(bases)} for row, (arm, _) in lines.items()}
        for row, (_, line) in lines.items():
            e = every[name][row]
            e["would_hold"] = F(e["above"], e["of"]) >= line
    return {
        "arms": {name: {arm: an_arm(r, bases, arm) for arm in runs.EVERY_ARM}
                 for name, bases in groups.items()},
        "by_kind": {kind: {arm: an_arm(r, r.at((kind,)), arm) for arm in runs.EVERY_ARM}
                    for kind in plan.KINDS},
        "parts": {name: {part: part_worth(r, bases, *arms) for part, arms in PARTS_READ.items()}
                  for name, bases in groups.items()},
        "gap_by_size": {name: by_size(r, bases) for name, bases in groups.items()},
        "harm_lines_by_level": every,
    }


def on_compiles(r: Read) -> dict[str, Any]:
    """§0's table of the recorded compiles: the traffic decided right at the end,
    by draw, with the points over the space."""
    out = {}
    for b in r.bases:
        arms = {arm: [r.of(b, k, arm) for k in (1, 2, 3)]
                for arm in runs.EVERY_ARM if arm != "undo"}
        out[b[0]] = {"untouched": {"traffic": r.had[b][0] / r.total, "points": r.had[b][1]},
                     **{arm: {"traffic": [m.traffic / r.total for m in ms],
                              "points": [m.points for m in ms],
                              "notices": [m.notices for m in ms]} for arm, ms in arms.items()}}
    return out


# ---------------------------------------------------------------------------
# The record's tables
# ---------------------------------------------------------------------------

def run_row(r: Read, m: Measured) -> list[Any]:
    t = r.total
    return [m.who, m.level, m.k, m.arm, m.traffic, m.traffic / t,
            float(r.closed(m.base, m.k, m.arm)), m.points, m.repaired / t, m.broke / t,
            m.unnoticed / t, *(x / t for x in m.by_error), m.notices, m.false, m.undecided,
            list(m.edits), m.rows, m.nothing, m.tried, m.idle, m.moved, m.served, m.rules,
            m.seconds]


def base_row(r: Read, b: Base_of) -> list[Any]:
    s, t = runs.start(*b), r.total
    had, points = r.had[b]
    damages = [] if s.base is None else [
        [d.kind, d.before.name, [values(d.before.rule.box), d.before.rule.queue],
         None if d.after is None else [values(d.after.rule.box), d.after.rule.queue],
         str(d.before.key), None if d.after is None else str(d.after.key)]
        for d in s.base.damages]
    return [*b, had, had / t, (t - had) / t, points, served(b), *(x / t for x in r.lost[b]),
            0 if s.base is None else s.base.redrawn, damages]


def tables(r: Read) -> dict[str, Any]:
    return {"bases": [base_row(r, b) for b in r.bases],
            "runs": [run_row(r, r.done[key]) for key in sorted(
                r.done, key=lambda x: (r.bases.index(x[:2]), x[2], runs.EVERY_ARM.index(x[3])))]}


# ---------------------------------------------------------------------------
# The runs
# ---------------------------------------------------------------------------

class Broken(SystemExit):
    """An instrument failure: the stage stops, and nothing is written."""


def run_all(bases: Sequence[Base_of], arms: Sequence[str]) -> Runs:
    """Every arm on every base under the three draws, side by side."""
    runs.warm({b[0] for b in bases})
    for b in bases:
        runs.start(*b)
    todo = sorted(((*b, k, arm) for b in bases for k in (1, 2, 3) for arm in arms),
                  key=runs.weight)
    with runs.pool() as workers:
        got = workers.map(runs.one, todo, chunksize=1)
    bad = [p for _, faults in got for p in faults]
    if bad:
        raise Broken(f"\nREFUSED: {len(bad)} times a run broke what must hold, and nothing was "
                     f"written: {bad[:3]}\n")
    return {(m.who, m.level, m.k, m.arm): m for m, _ in got}


def rehearsal_digest(done: Runs, bases: Sequence[Base_of]) -> str:
    """Of the ten arms' outcomes, by the level's name as text, then by number
    and by draw (§8)."""
    order = sorted(bases, key=lambda b: (str(b[1]), int(str(b[0]).split("/")[1])))
    return material.sha(gates.outcomes(done, order, plan.ARMS))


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
        gate = plan.refuse_unsigned("edit/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_EDIT.md — AT A REPORTED ERROR, AN EDIT WITH NO MODEL, ON TWENTY POLICIES")
    print("=" * 78)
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
    copies = material.rehearsal_bases()
    rehearsed = run_all(copies, runs.EVERY_ARM)
    digest = rehearsal_digest(rehearsed, copies)
    if digest != plan.REHEARSAL_OUTCOMES_SHA:
        raise Broken(f"\nREFUSED: the rehearsal gives {digest}, not §8's digest; no arm ran on "
                     "a generated policy, and nothing was written.\n")
    t2 = time.time()
    print(f"\n  the rehearsal: {len(rehearsed)} runs, with §8's digest ({t2 - t1:.0f} s)",
          flush=True)
    named = [(name, None) for name in plan.COMPILES]
    recorded = run_all(named, [a for a in runs.EVERY_ARM if a != "undo"])
    t3 = time.time()
    print(f"  the recorded compiles: {len(recorded)} runs ({t3 - t2:.0f} s)", flush=True)
    bases = material.stage_bases()
    done = run_all(bases, runs.EVERY_ARM)
    t4 = time.time()
    print(f"  the twenty policies: {len(done)} runs ({t4 - t3:.0f} s)\n", flush=True)

    stage, hidden, compiles = Read(done, bases), Read(rehearsed, copies), Read(recorded, named)
    rows = verdicts(stage)
    print_rows(rows)
    plan.OUT.mkdir(exist_ok=True)
    plan.SCORE_PATH.write_text(dumps({
        "_env": environment(policies=plan.POLICIES, rho=plan.RHO, kinds=list(plan.KINDS),
                            levels=list(plan.LEVELS), steps=list(plan.STEPS),
                            least_gap=str(plan.LEAST_GAP), draws=list(plan.DRAWS),
                            coverage=str(plan.COVERAGE), rates=[str(x) for x in plan.RATES],
                            arms=list(plan.ARMS)),
        "what": "at a reported error, an edit with no model, on PLAN_SENSITIVITY.md's family: "
                "twenty policies, 140 damaged bases, ten arms under three draws of the channel",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any figure here existed",
        "surface": "the traffic of harness/domain.py's sampling distribution, for every row; the "
                   "exhaustive space, 134,400 points, beside it",
        "columns": COLUMNS,
        "order": "a list `closed_by_base` follows its set's table of bases, at the levels it reads",
        "gates": {"ED-g1": checks.eg1, "ED-g2": checks.eg2, "ED-g3": checks.eg3,
                  "ED-g4": checks.eg4},
        "dry_run_counts": checks.counts,
        "traffic_total": stage.total,
        "rows": rows,
        "readings": readings(stage),
        "rehearsal": {"what": "the hidden policy's damaged copies, which no row reads",
                      "digest": digest, "as_the_rows_read_them": as_the_rows_read(hidden),
                      "readings": readings(hidden), **tables(hidden)},
        "compiles": {"what": "four recorded compiles of the hidden policy's prose manual",
                     "arms": on_compiles(compiles), **tables(compiles)},
        "stage": tables(stage),
        "installed_again": len(rehearsed) + len(recorded) + len(done),
        "seconds": {"checks": round(t1 - t0, 1), "rehearsal": round(t2 - t1, 1),
                    "compiles": round(t3 - t2, 1), "stage": round(t4 - t3, 1),
                    "all": round(time.time() - t0, 1), "workers": runs.WORKERS},
    }) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
