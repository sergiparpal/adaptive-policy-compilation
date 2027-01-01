"""
The four blocking checks of `PLAN_REAL_CAPABLE.md` §7. All free, all run by `--dry-run`, and
any failure stops the plan before a call is made or a record written.

  * **`CM-g1`**: the suite is green; the closed session's 33 runs come back from the answers it
    kept, with nothing asked; the sample is the one §7 prints, and §1's counts come back.
  * **`CM-g2`**: each question has the digest the closed session recorded, and names no owner by
    its handle; `again`'s request is that session's and `capable`'s is §2.4's; no module on the
    way to a model names a truth.
  * **`CM-g3`**: on the kept answers the scoring gives back what `believe.json` has; `plain.py`
    agrees at the 237; §0's table comes back.
  * **`CM-g4`**: the signature.

**They need the closed session's material**: its histories and the answers it kept, neither of
which is in the repository. Without them nothing here can run, and the checks say so and fail.

The programs of §0's table are here too. They know the list in force, and stand where a model
did. Their answers are played, and no model's is.
"""

from __future__ import annotations

import ast
import json
import multiprocessing
import os
import random
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Iterable, Iterator, Sequence

from corrections import prompts as cr_prompts
from grown.gates import run_suite
from real_drift.play import folders
from real_model import believe, loop, material, rows
from real_model import gates as om_gates
from real_model import plan as OM
from real_model import score as om_score

from . import claude, plan, questions, sample, score
from .questions import Key

WORKERS = min(8, os.cpu_count() or 1)


@dataclass
class Checks:
    g1: dict[str, Any]
    g2: dict[str, Any]
    g3: dict[str, Any]
    g4: dict[str, Any]
    questions: dict[Key, list[dict[str, str]]]     # the sample's, and the smoke run's
    seconds: float

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        """For a paid record: what passed, and no list."""
        return {name: {"passes": g["passes"], "what": g["what"]} for name, g in
                (("CM-g1", self.g1), ("CM-g2", self.g2), ("CM-g3", self.g3), ("CM-g4", self.g4))}


# ---------------------------------------------------------------------------
# §0's programs, and its table
# ---------------------------------------------------------------------------

def program(force: material.Force, right: float, other: str, rng: random.Random) -> loop.Who:
    """Right so often, with the pattern of the line in force; and otherwise the widest folder,
    the file's own folder or the file alone."""
    def who(arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
        n, path = step.n, arm.field.paths[step.n.k]
        pattern = force.pattern(n.j)
        if rng.random() < right:
            if pattern:
                yield [pattern]
        elif other == "widest":
            yield [believe.the_widest(arm, step)]
        else:
            yield [om_gates.written(folders(path)[0]) if other == "own" else "/" + path]
    return who


PROGRAMS = [name for name in plan.ARITHMETIC if name[1] != plan.KEPT_ARM]
OTHERS = {"widest": "widest", "own": "own folder", "file": "file"}       # as the scoring says them


def played(case: str, name: tuple[float, str], seed: int) -> int:
    """How many of the later arrivals a list decides right with a program in the model's place."""
    h = score.held(case)
    rng = random.Random(f"{case}/{name[0]}/{name[1]}/{seed}")
    gave = loop.play(h.field, h.channel, program(h.force, *name, rng)).gave
    return (int(h.channel.agreed(gave), 16) & later(case)).bit_count()


def closed_lists() -> dict[str, dict[str, Any]]:
    return {x["case"]: x for x in om_score.committed() if "asked" in x}


def later(case: str) -> int:
    n = len(score.held(case).channel.files)
    return (1 << n - n // OM.QUARTER) - 1


def clears(right: dict[tuple[str, tuple[float, str], int], int], name: tuple[float, str]) -> int:
    """How many of a program's playings met `OM-b`'s line, on the 33 lists."""
    lists, met = closed_lists(), 0
    for seed in plan.PLAYINGS:
        some = [rows.Standing(case, mask.bit_count(), {
            a: (int(bits, 16) & mask).bit_count() for a, bits in x["right"].items()}
            | {OM.MODEL_ARM: right[case, name, seed]})
            for case, x in lists.items() for mask in [later(case)]]
        met += rows.om_b(some) >= OM.LINES["OM-b"]
    return met


def odds(name: tuple[float, str], some: Sequence[score.Row]) -> tuple[str, ...]:
    """How often `CM-a` to `CM-d` would hold on as many lists drawn from the sample's with
    replacement, with the program at each notice and `again` at what `kept` was."""
    right, other = name
    kept, by = plan.KEPT_ARM, defaultdict(list)
    for r in some:
        by[r["case"]].append((r[score.FORCE], score.exact(r, OTHERS.get(other, other)),
                              score.exact(r, kept), score.exact(r, score.PAIR),
                              not score.unsaid([r])))
    # The seed's words are those the table was first drawn with.
    word = {"widest": "x_widest", "own": "folder_exact", "file": "x_file", kept: "exact"}[other]
    rng, cases = random.Random(f"17/{right or 0}/{word}"), sorted(by)
    held = Counter()
    for _ in range(plan.TIMES):
        drawn = [x for _ in cases for x in by[rng.choice(cases)]]
        n = exact = was = pair = quiet = there = 0
        for force, free, before, two, said in drawn:
            got = force if rng.random() < right else free
            n, exact, was, pair = n + 1, exact + got, was + before, pair + two
            if not said:
                quiet, there = quiet + 1, there + got
        held["CM-a"] += F(exact, n) >= plan.LINES["CM-a"]
        held["CM-b"] += F(exact - was, n) >= plan.LINES["CM-b"]
        held["CM-c"] += F(exact - pair, n) >= plan.LINES["CM-c"]
        held["CM-d"] += bool(quiet) and F(there, quiet) >= plan.LINES["CM-d"]
    return tuple(f"{held[row] / plan.TIMES:.2f}" for row in ("CM-a", "CM-b", "CM-c", "CM-d"))


def on_the_sample(name: tuple[float, str], some: Sequence[score.Row]) -> str:
    right, other = name
    force, free = (score.count(some, who) for who in (score.FORCE, OTHERS.get(other, other)))
    return f"{(right * force + (1 - right) * free) / len(some):.3f}"


# ---------------------------------------------------------------------------
# What runs, and where: one pool, forked with every list already read
# ---------------------------------------------------------------------------

def rebuilt(case: str, wanted: list[int]) -> tuple[questions.Rebuilt, int]:
    """A run's questions again, and how many handles of its lists' owners they name."""
    got, h = questions.rebuilt(case, wanted), score.held(case)
    everything = "\n".join(m["content"] for ms in got.firsts.values() for m in ms)
    return got, sum(om_gates.names(x, everything) for x in om_gates.handles(h.year))


def handed(case: str, arrivals: list[int]) -> sample.Days:
    h = score.held(case)
    return {(case, j): d for j, d in sample.handed(h.history, arrivals, h.year).items()}


def do(job: tuple[str, tuple[Any, ...]]) -> Any:
    what, args = job
    return {"rebuilt": rebuilt, "handed": handed, "score": score.of_a_list,
            "odds": odds}[what](*args) if what != "play" else {
                (case, name, seed): played(case, name, seed) for case, name, seed in args}


def in_parallel(jobs: list[tuple[str, tuple[Any, ...]]]) -> list[Any]:
    with multiprocessing.get_context("fork").Pool(WORKERS) as pool:
        return pool.map(do, jobs, chunksize=1)


def plays(cases: Sequence[str]) -> list[tuple[str, tuple[Any, ...]]]:
    """Every program on every list. A list's playings share what a worker has worked out, so
    they go together; but the largest list's gain nothing by it, and would hold up the rest."""
    out = []
    for at, case in enumerate(cases):
        some = [(case, name, seed) for name in PROGRAMS for seed in plan.PLAYINGS]
        size = 5 if at == 0 else 30 if at < 8 else len(some)
        out += [("play", tuple(some[i:i + size])) for i in range(0, len(some), size)]
    return out


# ---------------------------------------------------------------------------
# CM-g1: the material
# ---------------------------------------------------------------------------

def gate_material(tests: dict[str, Any], days: sample.Days, runs: Sequence[questions.Rebuilt],
                  some: Sequence[score.Row]) -> dict[str, Any]:
    what = "the suite is green, the closed runs come back and the sample is §7's"
    problems = ["the suite is not green"] if tests["passes"] is False else []
    problems += [p for r in runs for p in r.problems]
    got = sample.sha(sample.drawn(sample.after(days)))
    if got != plan.SAMPLE_SHA:
        problems.append(f"the sample's digest is {got}, not §7's")
    counts = sample.counts(days) | of_the_rows(some)
    problems += [f"§1, {k}: {counts.get(k)}, not {want}" for k, want in plan.COUNTS.items()
                 if counts.get(k) != want]
    return {"what": what, "sample": got, "counts": counts, "suite": tests, "problems": problems,
            "passes": not problems}


def of_the_rows(some: Sequence[score.Row]) -> dict[str, Any]:
    """§1's counts of who was exact, from the kept answers and the free rules."""
    kept, quiet = plan.KEPT_ARM, score.unsaid(some)
    first = {(case, c["arrival"]): c for case, r in questions.session().items()
             for c in r["calls"] if c["call"] == 0}
    tries = [a for r in some for a in first[r["case"], r["arrival"]]["call_attempts"]]
    errs = score.errs(some, kept)
    return {
        "exact": {who: score.count(some, who) for who in (
            kept, believe.LINE, believe.WIDEST, "own folder", "move", "file", score.PAIR)}
        | {"some free rule": len(some) - len(quiet), score.FORCE: score.count(some, score.FORCE)},
        "no free rule": {"notices": len(quiet), kept: score.count(quiet, kept),
                         score.FORCE: score.count(quiet, score.FORCE)},
        "kept errs": {k: errs[k] for k in ("few", "many", "both")},
        "nobody's": sum(r["nobody"] for r in some),
        "tokens": [sum(a[k] or 0 for a in tries) for k in ("prompt_tokens", "completion_tokens")],
        "by what was right": {kind: [len(x), *(score.count(x, who) for who in (
            kept, believe.LINE, believe.WIDEST, score.FORCE))]
            for kind in plan.COUNTS["by what was right"]
            for x in [[r for r in some if r["right_was"] == kind]]}}


# ---------------------------------------------------------------------------
# CM-g2: the questions and the request
# ---------------------------------------------------------------------------

PATH = ("questions.py", "claude.py", "ask.py")     # the modules on the way to a model
A_QUESTION = [{"role": "system", "content": "what to do"}, {"role": "user", "content": "a file"}]
# §2.4's, whole, as Anthropic's SDK is called with it.
TO_ANTHROPIC = {
    "model": "claude-sonnet-5-5", "max_tokens": 32000, "system": "what to do",
    "messages": [{"role": "user", "content": "a file"}],
    "thinking": {"type": "adaptive", "display": "summarized"}, "output_config": {"effort": "high"}}


def named_truths(source: str) -> list[str]:
    """`real_model/gates.py`'s reading of a module, without the word its own list gives to the
    version of a package: a record says which SDK wrote it."""
    return [x for x in om_gates.named_truths(source) if not x.endswith(": version")]


def imports_the_truth(source: str) -> list[str]:
    """The modules that read the list in force, where one on the way to a model takes them or
    anything of theirs."""
    got = set()
    for x in ast.walk(ast.parse(source)):
        if isinstance(x, (ast.Import, ast.ImportFrom)):
            got |= {a.name.rpartition(".")[2] for a in x.names}
            got.add((getattr(x, "module", None) or "").rpartition(".")[2])
    return sorted(got & {"score", "plain", "believe", "rows"})


def gate_questions(asked: dict[Key, Any], named: int) -> dict[str, Any]:
    problems, digests = [], questions.digests()
    if set(asked) - set(digests):
        problems.append("a question was never the closed session's")
    bad = sum(questions.erun.digest(m) != digests.get(k) for k, m in asked.items())
    if bad:
        problems.append(f"{bad} questions are not what the closed session sent")
    if named:
        problems.append(f"{named} handles are in the questions")
    if cr_prompts.request(plan.PROVIDER, plan.MODELS[plan.AGAIN], "any", A_QUESTION, 0) != (
            om_gates.THE_REQUEST | {"messages": A_QUESTION}):
        problems.append("again's request is not the closed session's")
    if claude.request(A_QUESTION) != TO_ANTHROPIC:
        problems.append("capable's request is not §2.4's")
    here = Path(__file__).parent
    for name in PATH:
        source = (here / name).read_text()
        problems += [f"{name} names a truth at {x}" for x in named_truths(source)]
        problems += [f"{name} imports {x}" for x in imports_the_truth(source)
                     if (name, x) != ("questions.py", "believe")]      # its reader of a year alone
    return {"what": "the questions are the closed session's, and the requests are §2.4's",
            "questions": len(asked), "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# CM-g3: the scoring
# ---------------------------------------------------------------------------

def as_believed(r: score.Row) -> dict[str, Any]:
    """A notice as `believe.json` has it, of what the two say."""
    kept, free = r["answers"][plan.KEPT_ARM], r["free"]
    return {"arrival": r["arrival"], "read": kept["read"], "exact: model": kept["exact"],
            "files: model": kept["files"], "worth: model": kept["worth"],
            **{f"exact: {who}": free[who]["exact"] for who in score.FREE},
            **{f"{k}: {who}": free[who][k] for k in ("files", "worth")
               for who in (believe.LINE, believe.WIDEST)}}


def believed() -> dict[Key, dict[str, int]]:
    record = json.loads(OM.OUT.joinpath("believe.json").read_text())
    return {(x["case"], a[0]): dict(zip(record["asked_columns"], a, strict=True))
            for x in record["by_list"] + record["development"]["by_list"] for a in x["asked"]}


def gate_scoring(some: Sequence[score.Row], parted: Sequence[str], problems: Iterable[str],
                 table: dict[tuple[float, str], tuple[Any, ...]]) -> dict[str, Any]:
    problems, record = list(problems), believed()
    for r in some:
        want = record.get((r["case"], r["arrival"]), {})
        bad = [k for k, v in as_believed(r).items() if want.get(k) != v]
        if bad:
            problems.append(f"{r['case']}, {r['arrival']}: not the closed reading at {bad}")
    problems += [f"the second version parts at {x}" for x in parted]
    problems += [f"§0's table, {name}: {table.get(name)}, not {want}"
                 for name, want in plan.ARITHMETIC.items() if table.get(name) != want]
    return {"what": "the scoring gives back the closed reading, twice, and §0's table",
            "notices": len(some), "arithmetic": {f"{p} {o}": x for (p, o), x in table.items()},
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# All of them
# ---------------------------------------------------------------------------

def missing() -> list[str]:
    """What of the closed session's material is not on this machine."""
    return [what for what, there in (
        ("histories", lambda c: material.path_of(c).exists()),
        ("kept answers", lambda c: questions.job_of(c).answers.exists()))
        if not all(map(there, questions.session()))]


def nothing(why: str) -> Checks:
    none = {"what": "nothing could be checked", "problems": [why], "passes": False}
    return Checks(none | {"suite": {"ran": False, "passes": None}}, none, none,
                  plan.gate_signature(), {}, 0.)


def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    if gone := missing():
        return nothing(f"the closed session's {' and '.join(gone)} are not on this machine")
    asked = questions.by_case(questions.notices())
    cases = sorted(asked, key=lambda c: -material.path_of(c).stat().st_size)
    for case in cases:
        score.held(case)
    days = {k: d for some in in_parallel([("handed", (c, asked[c])) for c in cases])
            for k, d in some.items()}
    drawn = sample.drawn(sample.after(days))
    wanted = questions.by_case([*drawn, *sample.smoke(days)])
    kept = {k: {plan.KEPT_ARM: x} for k, x in score.closed_answers(drawn).items()}
    jobs = [("rebuilt", (c, wanted.get(c, []))) for c in cases]
    jobs = jobs[:1] + plays(cases) + [("score", (x,)) for x in score.jobs_for(kept)] + jobs[1:]
    by: dict[str, list[Any]] = defaultdict(list)
    for (what, _), x in zip(jobs, in_parallel(jobs)):
        by[what].append(x)
    some = score.completed((r for d in by["score"] for r in d.rows), days)
    right = {k: n for x in by["play"] for k, n in x.items()}
    held = in_parallel([("odds", (name, some)) for name in plan.ARITHMETIC])
    table = {name: (on_the_sample(name, some), clears(right, name) if name in PROGRAMS else None,
                    *x) for name, x in zip(plan.ARITHMETIC, held)}
    texts = {(r.case, j): m for r, _ in by["rebuilt"] for j, m in r.firsts.items()}
    tests = run_suite() if suite else {"ran": False, "passes": None}
    return Checks(
        gate_material(tests, days, [r for r, _ in by["rebuilt"]], some),
        gate_questions(texts, sum(n for _, n in by["rebuilt"])),
        gate_scoring(some, [p for d in by["score"] for p in d.parted],
                     [p for d in by["score"] for p in d.problems], table),
        plan.gate_signature(), texts, round(time.time() - t0, 1))


def report(c: Checks) -> None:
    """Counts, and no figure of an arm (§7)."""
    for name, g in (("CM-g1", c.g1), ("CM-g2", c.g2), ("CM-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
        if len(g["problems"]) > 12:
            print(f"        - and {len(g['problems']) - 12} more")
    s = c.g1["suite"]
    print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s"
          if s.get("ran") else "        suite: LEFT OUT, so nothing here says it is green")
    print(f"        {c.g2.get('questions', 0)} questions rebuilt; {c.g3.get('notices', 0)} notices "
          "scored twice")
    print(f"  CM-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} signature "
          f"line(s), {c.g4['unsigned']} blank")
    print(f"        the checks took {c.seconds} s")
