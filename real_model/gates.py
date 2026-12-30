"""
The four blocking checks of `PLAN_REAL_MODEL.md` §7. All free, all run by `--dry-run`,
and any failure stops the plan before a call is made or a record written.

  * **`OM-g1`**: the suite is green, the histories have §7's digests, and §1's counts of
    them come back.
  * **`OM-g2`**: the texts are §13's, the example among them; no owner's handle is in a
    message of the rehearsal; the request is the loops', with their pin; the model's path
    names no truth, and its runs and messages are the same with every later list taken
    away.
  * **`OM-g3`**: with no answer the arm is `climbs`; `plain.py` decides every arrival alike;
    §0's table comes back; a run resumed gives the record it would have left whole.
  * **`OM-g4`**: the signature.

**No arm runs past the first quarter of one of this plan's lists here** (§5, rule B). What
runs further is the 37 lists of the rehearsal, which are spent, and a repository made up
for §13. **Without the histories none of this can run**, and the checks say so and fail.

The programs of the rehearsal are here too. They know the list in force, and stand where
the model will.
"""

from __future__ import annotations

import ast
import json
import multiprocessing
import os
import random
import re
import shutil
import tempfile
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, NamedTuple, Sequence

from authorship.protocol import ProposalFailed
from corrections import prompts as cr_prompts
from grown.gates import run_suite
from real_drift import material as RM
from real_drift.play import Field, folders
from reasoned_loop import protocol as rl_protocol

from . import loop, material, plain, plan, rows, texts

WORKERS = min(8, os.cpu_count() or 1)


@dataclass
class Checks:
    g1: dict[str, Any]
    g2: dict[str, Any]
    g3: dict[str, Any]
    g4: dict[str, Any]
    lists: list[material.Looked]
    seconds: float

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        """For a paid record: what passed, and no list."""
        return {name: {"passes": g["passes"], "what": g["what"]} for name, g in
                (("OM-g1", self.g1), ("OM-g2", self.g2), ("OM-g3", self.g3), ("OM-g4", self.g4))}


# ---------------------------------------------------------------------------
# Programs in the model's place: they know the list in force
# ---------------------------------------------------------------------------

def written(folder: str) -> str:
    return f"/{folder}/" if folder else "*"


def smallest(field: Field, up: Sequence[str], files: int) -> int:
    """The first of the folders above a file that holds all of some files."""
    return next((i for i, x in enumerate(up) if not files & ~field.beneath(x)), len(up) - 1)


def program(force: material.Force, right: float, other: str, rng: random.Random) -> loop.Who:
    """Right so often, with the pattern of the line in force; and otherwise the file's own
    folder, or a near miss: one step above or below the smallest that holds it all."""
    def who(arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
        n, field = step.n, arm.field
        pattern, up = force.pattern(n.j), folders(field.paths[n.k])
        if rng.random() < right:
            said = pattern
        elif other == "own":
            said = written(up[0])
        elif pattern:
            at = smallest(field, up, field.holds(pattern) & field.known[n.j])
            said = written(up[min(max(at + rng.choice((-1, 1)), 0), len(up) - 1)])
        else:
            said = None
        if said:
            yield [said]
    return who


def seeded(case: str, seed: int, name: tuple[float, str]) -> random.Random:
    return random.Random(f"{case}/0/{seed}/{name}")


def nothing(arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
    return iter(())


# ---------------------------------------------------------------------------
# What runs, and where
# ---------------------------------------------------------------------------

class Rehearsed(NamedTuple):
    case: str
    problems: dict[str, list[str]]     # by check
    right: dict[Any, list[int]]        # by program, of the later arrivals, a time each
    asked: int                         # notices put to `line`


def handles(year: RM.Year) -> list[str]:
    return sorted({who for v in year.versions for x in v for who in x.owners}, key=len)


def names(handle: str, message: str) -> bool:
    """Whether a message says it anywhere but inside a path."""
    return handle in message and re.search(
        rf"(?<![\w/.-]){re.escape(handle)}(?![\w/.-])", message) is not None


def rehearse(x: material.Spent) -> Rehearsed:
    history = RM.load(x.path)
    year = RM.Year(history)
    whole, channel = Field(year), material.Channel(year)
    force, later = material.Force(year, whole), (1 << x.after) - 1
    problems: dict[str, list[str]] = {"OM-g2": [], "OM-g3": []}

    def play(who: loop.Who | None, field: Field = whole) -> tuple[str, int]:
        bits = channel.agreed(loop.play(field, channel, who).gave)
        return bits, (int(bits, 16) & later).bit_count()

    for what, who in (("nobody in the model's place", None), ("no answer at all", nothing)):
        if play(who)[0] != x.bits[plan.CLIMBS]:
            problems["OM-g3"].append(f"{x.case}: with {what} the arm is not climbs")

    said: list[list[str]] = []
    asked = 0
    for field in (whole, material.blind(history)):
        some: list[str] = []

        def reads(arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
            some.append(texts.message(arm, step.n))
            return loop.the_line(arm, step)
        bits, line = play(reads, field)
        said.append([bits, *some])
        asked = len(some)
    if said[0] != said[1]:
        problems["OM-g2"].append(f"{x.case}: a run hangs on a list that came later")
    everything = "\n".join(said[0][1:])
    shown = sum(names(h, everything) for h in handles(year))
    if shown:
        problems["OM-g2"].append(f"{x.case}: {shown} handles are in its messages")

    right: dict[Any, list[int]] = {plan.LINE: [line]}
    for name in plan.ARITHMETIC:
        right[name] = [play(program(force, *name, seeded(x.case, s, name)))[1]
                       for s in plan.SEEDS]
    return Rehearsed(x.case, problems, right, asked)


def twice(x: material.Spent, name: Any) -> str | None:
    """Where `plain.py` decides a year otherwise."""
    history = RM.load(x.path)
    year, long = RM.Year(history), plain.Year(history)
    field, channel = Field(year), material.Channel(year)
    if name == plan.LINE:
        who, again = loop.the_line, plain.the_line
    else:
        who = program(material.Force(year, field), *name, seeded(x.case, 0, name))
        again = plain.program(*name, seeded(x.case, 0, name))
    same = channel.agreed(loop.play(field, channel, who).gave) == RM.bits(
        c == "1" for c in long.after(again))
    return None if same else f"{x.case}: the two versions part with {name}"


def do(job: tuple[str, Any]) -> Any:
    what, x = job
    return {"look": material.looked, "rehearse": rehearse}[what](x) if what != "twice" \
        else twice(*x)


# ---------------------------------------------------------------------------
# OM-g1: the material
# ---------------------------------------------------------------------------

def gate_material(tests: dict[str, Any], some: Sequence[material.Looked]) -> dict[str, Any]:
    what = "the suite is green, and the lists are the ones §1 counted"
    problems = ["the suite is not green"] if tests["passes"] is False else []
    if not some:
        problems.append(f"the histories are not in {plan.KEPT}")
        return {"what": what, "suite": tests, "problems": problems, "passes": False}
    got, counts = material.digests(some), material.counts(some)
    problems += [f"the {k}: {got[k]}, not §7's" for k, want in plan.DIGESTS.items()
                 if got[k] != want]
    problems += [f"§1, {part}, {name}: {counts.get(part, {}).get(name)}, not {want}"
                 for part, wants in plan.COUNTS.items() for name, want in wants.items()
                 if counts.get(part, {}).get(name) != want]
    return {"what": what, "digests": got, "suite": tests, "problems": problems,
            "passes": not problems}


# ---------------------------------------------------------------------------
# OM-g2: the texts and the request
# ---------------------------------------------------------------------------

def made_up() -> dict[str, Any]:
    """The repository of §13's example, which is nobody's."""
    files = [f"src/net/http/{x}.go" for x in ("server", "client", "h2_frame", "h2_conn")]
    files += [f"src/net/dns/{x}.go" for x in ("resolve", "cache")]
    files += [f"src/ui/{x}.ts" for x in ("app", "menu", "theme")] + ["docs/net.md", "README.md"]
    first = "* @acme/core\n/src/net/ @acme/network\n/src/ui/ @acme/web @ana\n"
    commits = [[f"c{i}", 0, [files[i % len(files)]]] for i in range(1, 60)]
    commits[20][2].append("CODEOWNERS")
    return {"repo": "made/up", "start": "c0", "end": "c59", "commits": commits, "first": files,
            "last": files, "versions": [
                [0, first], [21, first + "/src/net/http/h2_* @acme/http2\n/docs/ @bob\n"]]}


def example() -> str:
    """The third message of its year, with every other error noticed."""
    history, some = made_up(), []
    channel = material.Channel(RM.Year(history))
    channel.speaks = [not j % 2 for j in range(len(channel.files))]

    def reads(arm: loop.Taken, step: loop.Step) -> Iterator[list[str]]:
        some.append(texts.message(arm, step.n))
        return iter(())
    loop.play(material.blind(history), channel, reads, takes=5)
    return some[2]


def of_the_plan(path: Path = plan.PLAN) -> list[str]:
    """§13's blocks, in order: the system prompt, a message, and what is asked again."""
    section = path.read_text().split("\n## 13.")[1]
    return re.findall(r"^```\n(.*?)\n```$", section, re.M | re.S)


# What a module on the model's path may not name: the list in force, and who reads it.
TRUTH = {"Force", "force", "Truth", "truth", "in_force", "year", "versions", "version", "decided",
         "governs", "wanted", "nobody", "arrivals", "pattern_in_force"}
PATH = ("texts.py", "loop.py", "run.py")


def named_truths(source: str) -> list[str]:
    """The names, attributes and strings of a module that are in `TRUTH`. What the texts
    say in words is not a name, and `nobody` is an owner's."""
    out = []
    for x in ast.walk(ast.parse(source)):
        got = (x.id if isinstance(x, ast.Name) else x.attr if isinstance(x, ast.Attribute) else
               x.name if isinstance(x, ast.alias) else x.arg if isinstance(x, ast.arg) else
               x.value if isinstance(x, ast.Constant) and isinstance(x.value, str) else None)
        if got in TRUTH and not (got == "nobody" and isinstance(x, ast.Constant)):
            out.append(f"line {x.lineno}: {got}")
    return out


def request() -> dict[str, Any]:
    """What a first attempt sends, without a client to send it."""
    return cr_prompts.request(plan.PROVIDER, plan.MODEL, "any", [{"role": "user", "content": ""}], 0)


THE_REQUEST = {
    "model": "deepseek/deepseek-v4-flash", "max_tokens": 32000, "temperature": 0.0,
    "messages": [{"role": "user", "content": ""}], "response_format": {"type": "json_object"},
    "extra_body": {"reasoning": {"effort": "high"},
                   "provider": {"order": ["deepinfra/fp8"], "allow_fallbacks": False}}}


def gate_texts(done: Sequence[Rehearsed]) -> dict[str, Any]:
    problems = [p for r in done for p in r.problems["OM-g2"]]
    ours = {"the system prompt": texts.SYSTEM, "the example": example(),
            "the message for an answer that cannot be read": texts.UNREAD,
            "the message for one that is refused": texts.REFUSED}
    theirs = of_the_plan()
    if len(theirs) != len(ours):
        problems.append(f"§13 holds {len(theirs)} texts, not {len(ours)}")
    problems += [f"{name} is not §13's" for (name, a), b in zip(ours.items(), theirs) if a != b]
    here = Path(__file__).parent
    problems += [f"{name} names a truth at {x}" for name in PATH
                 for x in named_truths((here / name).read_text())]
    if request() != THE_REQUEST:
        problems.append("the request is not the loops' with their pin")
    return {"what": "the texts are §13's, and the model's path sees no list in force",
            "messages": sum(r.asked for r in done), "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# OM-g3: the runs
# ---------------------------------------------------------------------------

class Scripted:
    """A model that costs nothing. What it does hangs on the messages alone: it names a
    folder, or everything, or writes what cannot be read, or fails."""

    extra = {"keys": [], "reasoning": "none", "retries": [], "served_by": "nobody"}

    def ask(self, messages: list[dict[str, str]]) -> rl_protocol.Answer:
        by = int(rl_protocol.sha256(json.dumps(messages)), 16)
        attempt = {"generation_id": f"{by:x}"[:12], "provider": "nobody", "finish_reason": "stop",
                   "prompt_tokens": 1, "completion_tokens": 1, "reasoning_tokens": 1, "error": None}
        if not by % 13:
            raise ProposalFailed("scripted", None, 3, [attempt | {"error": "scripted"}])
        path = messages[1]["content"].partition("\n")[0].partition(" /")[2]
        said = "neither here nor there" if not by % 5 else json.dumps(
            {"patterns": ["*" if not by % 7 else written(folders(path)[0])]})
        return rl_protocol.Answer(None, {"said": said}, None, "stop", 1, [attempt], **self.extra)


def resumed(x: material.Spent) -> list[str] | None:
    """A run cut in the middle of a line and taken up again, against the same run whole.
    None where its list is too short to meet every kind of answer."""
    from . import run                  # it calls these checks

    def once(folder: Path) -> tuple[dict[str, Any], Path]:
        job = run.Job("resumed", x.case, x.path, plan.NOTICES, kept=folder)
        return run.one_run(job, Scripted()), job.answers

    with tempfile.TemporaryDirectory() as tmp:
        whole, first = once(Path(tmp) / "whole")
        did = Counter(c for s in whole["steps"] for c in s["calls"])
        if min(did[c] for c in (loop.READ, loop.UNREAD, loop.FAILED)) < 1:
            return None
        cut = Path(tmp) / "cut"
        cut.mkdir()
        lines = first.read_text().splitlines(keepends=True)
        half = len(lines) // 2
        (cut / first.name).write_text("".join(lines[:half]) + lines[half][:40])
        again, second = once(cut)
        replay = run.one_run(run.Job("resumed", x.case, x.path, plan.NOTICES, kept=cut),
                             run.Nobody())
        shutil.rmtree(cut)
    problems = [] if again["served"] else ["a resumed run takes up nothing"]
    kept = half - 1
    if [c["seconds"] for c in again["calls"][:kept]] != [c["seconds"] for c in whole["calls"][:kept]]:
        problems.append("a resumed run loses the seconds of what it had paid for")

    def bare(r: dict[str, Any]) -> dict[str, Any]:
        out = {k: v for k, v in r.items() if k not in ("resumed", "served", "asked", "seconds")}
        return out | {"calls": [{k: v for k, v in c.items() if k not in ("seconds", "kept_at")}
                                for c in r["calls"]]}
    if bare(again) != bare(whole):
        problems.append("a resumed run is not the run it would have been")
    if bare(replay) != bare(whole) or replay["asked"]:
        problems.append("a replay is not the run it replays")
    return problems


def standings(spent: Sequence[material.Spent], done: Sequence[Rehearsed], name: Any
              ) -> list[list[rows.Standing]]:
    """The lists held out there, with a program in the model's place, a time each."""
    by = {r.case: r.right for r in done}
    return [[rows.Standing(x.case, x.after, x.right | {
        plan.LINE: by[x.case][plan.LINE][0], plan.MODEL_ARM: got}) for got in by[x.case][name]]
        for x in sorted(spent, key=lambda x: x.case) if x.held]


def arithmetic(spent: Sequence[material.Spent], done: Sequence[Rehearsed]) -> dict[str, Any]:
    """§0's table, as the plan prints it."""
    four = (rows.om_a, rows.om_b, rows.om_c, rows.om_d)
    lines = [plan.LINES[x] for x in ("OM-a", "OM-b", "OM-c", "OM-d")]
    out: dict[str, Any] = {}
    for name in plan.ARITHMETIC:
        some = standings(spent, done, name)
        flat, held = [s for x in some for s in x], rows.often(
            f"{name[0]} {name[1]}", some, four, lines)
        out[name] = tuple(f"{float(of(flat)):{shape}} ({p})" for of, shape, p in zip(
            four, (".2f", "+.3f", ".2f", ".2f"), held))
    some = standings(spent, done, plan.LINE)
    flat = [s for x in some for s in x]
    room = rows.often(plan.LINE, some, (rows.om_f,), (plan.LINES["OM-f"],))[0]
    got = rows.om_f(flat)
    return {"programs": out,
            "line": tuple(f"{float(of(flat, plan.LINE)):.2f}" for of in
                          (rows.om_a, rows.om_c, rows.om_d)),
            "room": (f"{int(got * len(flat))} of {len(flat)}", room)}


def gate_runs(spent: Sequence[material.Spent], done: Sequence[Rehearsed],
              parts: Iterable[str | None], more: Iterable[str]) -> dict[str, Any]:
    what = "the runs do what §3 says, and §0's table comes back"
    if len(spent) != plan.SPENT or not done:
        return {"what": what, "passes": False, "problems": [
            f"{len(spent)} lists of the rehearsal and not {plan.SPENT}, or no history of theirs"]}
    parts = list(parts)
    problems = [p for r in done for p in r.problems["OM-g3"]] + [p for p in parts if p] + list(more)
    if sum(x.held for x in spent) != plan.HELD_OUT:
        problems.append(f"{sum(x.held for x in spent)} of them held out, not {plan.HELD_OUT}")
    got = arithmetic(spent, done)
    problems += [f"§0's table, {name}: {got['programs'][name]}, not {want}"
                 for name, want in plan.ARITHMETIC.items() if got["programs"][name] != want]
    problems += [f"§0's table, {name}: {got[name]}, not {want}" for name, want in
                 (("line", plan.ARITHMETIC_LINE), ("room", plan.ARITHMETIC_ROOM))
                 if got[name] != want]
    return {"what": what, "lists": len(done), "played_twice": len(parts), "arithmetic": got,
            "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# All of them
# ---------------------------------------------------------------------------

def rehearsal() -> list[material.Spent]:
    return [x for x in material.spent() if x.path.exists()]


def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    spent = rehearsal()
    jobs: list[tuple[str, Any]] = [("look", p) for p in material.histories()]
    big = sorted(spent, key=lambda x: -x.path.stat().st_size)
    jobs = jobs[:4] + [("rehearse", x) for x in big] + [
        ("twice", (x, name)) for x in big for name in (plan.LINE, *plan.TWICE)] + jobs[4:]
    with multiprocessing.get_context("spawn").Pool(WORKERS) as pool:
        got = pool.map(do, jobs, chunksize=1) if jobs else []
    by: dict[str, list[Any]] = {"look": [], "rehearse": [], "twice": []}
    for (what, _), x in zip(jobs, got):
        by[what].append(x)
    more = next((x for x in map(resumed, reversed(big)) if x is not None),
                ["no list of the rehearsal meets every kind of answer"])
    tests = run_suite() if suite else {"ran": False, "passes": None}
    return Checks(gate_material(tests, by["look"]), gate_texts(by["rehearse"]),
                  gate_runs(spent, by["rehearse"], by["twice"], more),
                  plan.gate_signature(), by["look"], round(time.time() - t0, 1))


def report(c: Checks) -> None:
    for name, g in (("OM-g1", c.g1), ("OM-g2", c.g2), ("OM-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
        if len(g["problems"]) > 12:
            print(f"        - and {len(g['problems']) - 12} more")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        OM-g2: {c.g2.get('messages')} messages of the rehearsal read; OM-g3: "
          f"{c.g3.get('lists')} lists, {c.g3.get('played_twice')} runs played twice")
    print(f"  OM-g4: {'PASS' if c.g4['passes'] else 'UNSIGNED'}  {c.g4['found']} "
          f"signature line(s), {c.g4['unsigned']} blank")
    print(f"        the checks took {c.seconds} s")
