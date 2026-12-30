"""
STAGE C of `PLAN_REAL_MODEL.md` (§9): the rows and the readings. Zero API calls.

It refuses while §0 is unsigned, before it reads or writes anything, and stops while the
session has no record. Then:

  1. the checks;
  2. every run of the model again from its kept answers, whose digests must be the
     record's, and whose decisions must be the recorded ones. If one is not, the stage
     stops and no row is read;
  3. the free arms, `line` and `reference` on the same lists, and what the readings ask
     for on the others;
  4. all of it written down as numbers, and `OM-a` to `OM-f` and the readings of `OM-g`
     taken from what is written: `rows.py` and `readings.py` read no history;
  5. `model` and `line` played again by `plain.py`, and what parts named.

**The records name repositories, and nothing in them** (§5, rule F).

PROVENANCE: PRE-REGISTERED. §0 was signed before any arm had run past the first quarter of
one of these lists; the gate is what says so.

    PYTHONHASHSEED=0 python3 -m real_model.score
"""

from __future__ import annotations

import gzip
import hashlib
import json
import multiprocessing
import sys
import time
from pathlib import Path
from typing import Any, Iterator, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment
from real_drift import material as RM
from real_drift import play as RP
from real_drift.play import Field, folders

from . import gates, loop, material, plain, plan, readings, rows, run, texts

ASKED = ("arrival", "nobody", "right_was", "files", "first", "exact", "too_many", "too_few",
         "line_exact", "folder_exact", "move_exact", "tries", "refused_for", "second_exact",
         "taken")
ALONE, FOLDER, WHOLE, ABOVE, NONE = readings.KINDS


# ---------------------------------------------------------------------------
# A run, watched
# ---------------------------------------------------------------------------

class Wanted(NamedTuple):
    """What the list in force would have given at a notice, and who names it."""
    region: int                    # all of it, known or not
    files: int                     # those an answer could give and the owner has not
    kind: str
    line: bool
    folder: bool
    move: bool


class Watched:
    """Somebody in `climbs`' place, with what was right written down at each notice."""

    def __init__(self, force: material.Force, who: loop.Who):
        self.force, self.who, self.wanted = force, who, []

    def __call__(self, arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
        n, field = step.n, arm.field
        region = self.force.region(n.j) | 1 << n.k
        want, up = region & step.free, folders(field.paths[n.k])

        def right(mask: int) -> bool:
            return (mask & step.free | 1 << n.k) == want
        some = [right(field.beneath(x)) for x in up]
        line = bool(step.whole) and step.whole == want
        kind = (ALONE if want == 1 << n.k else FOLDER if some[0] else WHOLE if line else
                ABOVE if any(some) else NONE)
        self.wanted.append(Wanted(region, want, kind, line, some[0], right(
            arm.chosen(n.j, n.k, n.owner, n.above).holds)))
        return self.who(arm, step)


def exact(step: loop.Step, want: Wanted) -> bool:
    """§3's exact answer, of the first one. One that nobody could read is not."""
    first = not step.calls or step.calls[0] == loop.READ
    return first and bool(step.tries) and step.tries[0].region & step.free == want.files


def asked(steps: Sequence[loop.Step], wanted: Sequence[Wanted]) -> list[list[Any]]:
    """Of each notice somebody was asked about, `ASKED`."""
    out = []
    for s, w in zip(steps, wanted):
        first = (s.tries[0].region & s.free) if s.tries else 0
        t = s.tries[0] if s.tries else None
        why = [] if t is None or t.taken else (
            ["all"] if t.turned > plan.ALL * t.righted else []) + (
            ["since"] if t.since > plan.SINCE * t.righted else [])
        out.append([
            s.n.j, not s.n.owner, w.kind, w.files.bit_count(), first.bit_count(), exact(s, w),
            (first & ~w.files).bit_count(), (w.files & ~first).bit_count() if s.tries else 0,
            w.line, w.folder, w.move, len(s.tries), "+".join(why),
            s.tries[1].region & s.free == w.files if len(s.tries) > 1 else None,
            len(s.tries) if s.taken else 0])
    return out


def costs(got: loop.Run, wanted: Sequence[Wanted], channel: material.Channel, field: Field
          ) -> dict[str, int]:
    """The later arrivals it gets wrong, by whose doing."""
    out = dict.fromkeys(readings.DOING, 0)
    for j in range(material.in_the_quarter(len(got.gave)), len(got.gave)):
        a, by = channel.in_force[j], got.by[j]
        if got.gave[j] == a.owner:
            continue
        bit = 1 << field.bit[a.path]
        if by >= 0 and not wanted[by].region & bit:
            out[readings.WIDE] += 1
            continue
        named = next((i for i in range(len(got.steps) - 1, -1, -1) if got.steps[i].n.j < j
                      and wanted[i].region & bit and got.steps[i].n.owner == a.owner), None)
        if named is not None and not (got.steps[named].taken
                                      and got.steps[named].tries[-1].region & bit):
            out[readings.NARROW if got.steps[named].taken else readings.REFUSED] += 1
        else:
            out[readings.MOVE if by == loop.MOVED else readings.UNSAID] += 1
    return out


# ---------------------------------------------------------------------------
# A list
# ---------------------------------------------------------------------------

def closed(field: Field, channel: material.Channel, arm: str) -> str:
    """One of `PLAN_REAL_DRIFT.md`'s arms, in one draw."""
    return RM.bits(RP.play(field, arm, channel.speaks).right)


class Task(NamedTuple):
    looked: material.Looked
    path: Path
    record: dict[str, Any] | None      # the model's run, for a list of the session


class Done(NamedTuple):
    row: dict[str, Any]
    problems: list[str]


def one(task: Task) -> Done:
    """Everything the rows and the readings ask of a list, as numbers."""
    x, history = task.looked, RM.load(task.path)
    year = RM.Year(history)
    field, channels = Field(year), [material.Channel(year, d) for d in plan.DRAWS]
    force, channel = material.Force(year, field), channels[plan.DRAW]
    row: dict[str, Any] = {
        "case": x.case, "arrivals": x.arrivals, "lines": x.lines, "files": x.files,
        "notices": list(x.notices), "flagged": [x.flagged(d) for d in plan.DRAWS],
        "nobody": force.nobody(),
        "draws": {arm: [closed(field, c, arm) for c in channels]
                  for arm in (plan.CLIMBS, plan.REFERENCE)}}
    if task.record is None:
        return Done(row, [])
    right = {arm: row["draws"][arm][plan.DRAW] for arm in row["draws"]}
    right |= {arm: closed(field, channel, arm) for arm in (plan.UNTOUCHED, *plan.FREE[:-2])}
    stand_ins = {plan.LINE: loop.the_line,
                 readings.OWN: gates.program(force, 0, "own", gates.seeded(x.case, 0, (0, "own"))),
                 readings.NEVER_ERRS: gates.program(force, 1, "", gates.seeded(x.case, 0, (1, "")))}
    for name, who in stand_ins.items():
        right[name] = channel.agreed(loop.play(field, channel, who).gave)

    job = run.Job("session", x.case, task.path, plan.NOTICES)
    watched: list[Watched] = []

    def watch(who: loop.Who) -> loop.Who:
        watched.append(Watched(force, who))
        return watched[-1]
    got, _, kept, _ = run.played(job, run.Nobody(), watch)
    said = json.loads(json.dumps(run.said(job, got, channel)))
    problems = [f"{x.case}: the replay is not the record at {k}" for k, v in said.items()
                if task.record.get(k) != v]
    if kept.asked:
        problems.append(f"{x.case}: the replay asked {kept.asked} times")
    wanted = watched[0].wanted
    right[plan.MODEL_ARM] = said["right"]
    return Done(row | {"right": right, "asked": asked(got.steps, wanted), "moved": got.moved,
                       "costs": costs(got, wanted, channel, field),
                       "rules": got.rules}, problems)


# ---------------------------------------------------------------------------
# The second reading
# ---------------------------------------------------------------------------

def again(job: tuple[str, Path, str, dict[str, Any]]) -> list[str]:
    """Where `plain.py` decides a list's year otherwise."""
    case, path, line, record = job
    answers: dict[int, list[list[str]]] = {s["arrival"]: [] for s in record["steps"]}
    kept = run.Job("session", case, path, plan.NOTICES).answers
    for r in run.kept_rows(kept):
        if (said := texts.read((r["payload"] or {}).get("said"))) is not None:
            answers[r["idx"]].append(said)
    history = RM.load(path)
    return [f"{case}, {name}" for name, who, want in (
        (plan.LINE, plain.the_line, line),
        (plan.MODEL_ARM, plain.kept(answers), record["right"]))
        if RM.bits(c == "1" for c in plain.Year(history).after(who)) != want]


def twice(tasks: Sequence[Task], lists: Sequence[dict[str, Any]]) -> dict[str, Any]:
    line = {x["case"]: x["right"][plan.LINE] for x in lists if "right" in x}
    size = lambda t: t.looked.files * t.looked.lines                    # noqa: E731
    some = sorted((t for t in tasks if t.record), key=lambda t: -size(t))
    able = [t for t in some if size(t) <= plan.PLAIN_WITHIN]
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        got = pool.map(again, [(t.looked.case, t.path, line[t.looked.case], t.record)
                               for t in able], chunksize=1)
    return {"lists": len(able), "runs": 2 * len(able), "part": [x for some in got for x in some],
            "left_out_for_their_size": [t.looked.case for t in some if t not in able]}


# ---------------------------------------------------------------------------
# The record of the runs
# ---------------------------------------------------------------------------

def packed(lists: Sequence[dict[str, Any]], **more: Any) -> bytes:
    said = {**more, "asked_columns": list(ASKED), "lists": list(lists)}
    return gzip.compress(json.dumps(said, separators=(",", ":")).encode(), 9, mtime=0)


def unpacked(raw: bytes) -> list[dict[str, Any]]:
    said = json.loads(gzip.decompress(raw))
    return [x | ({"asked": [dict(zip(said["asked_columns"], a)) for a in x["asked"]]}
                 if "asked" in x else {}) for x in said["lists"]]


def committed(path: Path | None = None) -> list[dict[str, Any]]:
    """The lists as numbers, from the record alone."""
    return unpacked((path or plan.RUNS_PATH).read_bytes())


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def print_rows(got: dict[str, Any]) -> None:
    for name, r in got.items():
        v = r["value"]["decimal"]
        said = ("NOT ADJUDICATED" if r.get("unadjudicable") else
                ("holds" if r["holds"] else "REFUTED") + (", thin" if r["thin"] else ""))
        print(f"  {name}: {said}  {'—' if v is None else format(v, '.4f')} over "
              f"{r['value']['of']} lists, against >= {r['line']['decimal']:g}")


def tasks_of(some: Sequence[material.Looked], session: dict[str, Any]) -> list[Task]:
    record = {r["case"]: r for r in session["runs"]}
    want = {x.case for x in material.flagged(some)}
    if set(record) != want:
        sys.exit(f"\nREFUSED: the session holds {len(record)} runs, and the flag takes "
                 f"{len(want)} lists. Nothing was written.\n")
    return [Task(x, material.path_of(x.case), record.get(x.case)) for x in some if x.startable]


def main(argv: list[str] | None = None) -> int:
    gate = plan.refuse_unsigned("real_model/score.py writes nothing")
    if not plan.SESSION_PATH.exists():
        sys.exit(f"\nREFUSED: the session has no record at {plan.SESSION_PATH}.\n")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_REAL_MODEL.md — OWNERSHIP LISTS THAT ARE MOVING, AND WHAT A MODEL ADDS")
    print("=" * 78, flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")

    t1, session = time.time(), json.loads(plan.SESSION_PATH.read_text())
    tasks = tasks_of(checks.lists, session)
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        done = pool.map(one, sorted(tasks, key=lambda t: -t.path.stat().st_size), chunksize=1)
    if problems := [p for d in done for p in d.problems]:
        sys.exit("\nSTOPPED: " + "\n  ".join(problems) + "\n  No row was read.\n")
    env = environment(draw=plan.DRAW, coverage=plan.COVERAGE, window=plan.WINDOW, all=plan.ALL,
                      since=plan.SINCE, notices=plan.NOTICES)
    lists = sorted((d.row for d in done), key=lambda x: material.by_name(x["case"]))
    plan.RUNS_PATH.write_bytes(packed(
        lists, _env=env, plan=str(plan.PLAN),
        what="each list as numbers, and which of its arrivals each arm decided right: in base "
             "sixteen, a bit an arrival, the first arrival the highest of as many bits as the "
             "list has arrivals"))
    lists = committed()
    second = twice(tasks, lists)
    got = rows.verdicts([rows.standing(x) for x in lists if "right" in x])
    print()
    print_rows(got)
    print(f"  played twice: {second['runs']} runs of {second['lists']} lists, "
          f"{len(second['part'])} part")
    plan.SCORE_PATH.write_text(dumps({
        "_env": env, "plan": str(plan.PLAN), "gate": gate,
        "what": "ownership lists whose first quarter drew many notices: whether a model that says "
                "which files go with each one adds to the free rules",
        "provenance": "PRE-REGISTERED: §0 signed before any arm had run past the first quarter of "
                      "one of these lists",
        "surface": "the arrivals after a list's first quarter, one file of each change, decided as "
                   "they come, in one draw of the channel",
        "gates": checks.summary(),
        "arithmetic": {str(k): v for k, v in checks.g3["arithmetic"]["programs"].items()},
        "runs_sha256": hashlib.sha256(plan.RUNS_PATH.read_bytes()).hexdigest(),
        "session_sha256": hashlib.sha256(plan.SESSION_PATH.read_bytes()).hexdigest(),
        "rows": got | {"OM-g": {"adjudicates": False, "what": "the readings below"}},
        "by_list": readings.by_list(lists),
        "readings": readings.readings(lists, session),
        "played_twice": second,
        "seconds": {"checks": round(t1 - t0, 1), "all": round(time.time() - t0, 1),
                    "workers": gates.WORKERS}}) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
