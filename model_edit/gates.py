"""
`ME-g1` to `ME-g4` of `PLAN_MODEL_EDIT.md` §7. All free: they build no client,
make no call and write nothing, and they print no figure of this plan's bases
but §1's counts. `python3 -m model_edit.run --dry-run` runs them; `run.py` runs
them again before each paid command, and refuses on any failure.

- **ME-g1**: the suite is green; the policies and the bases give §7's digests;
  every policy is decided exactly by its own list, and every base loses at least
  1/100 of the traffic; §1's counts come back; under `PLAN_EDIT.md`'s seeds the
  same code draws that plan's policies and bases.
- **ME-g2**: the texts are §13's, read from the plan itself; every rule of every
  base reads back, through the path the model's rules take, as the same region;
  the names the model reads are the group's; the request is the loops', with
  their pin and §2.6's budget; no module on the model's path names a truth.
- **ME-g3**: the loop, served by stand-ins on `PLAN_EDIT.md`'s bases: the edit's
  own choice gives `told`'s list; nothing gives `table`'s rows; the damaged rules
  written back give the policy's list on a base with one damage; changes at
  random never leave a noticed ticket wrong; a fresh rung 2 engine decides every
  last list as the loop read it.
- **ME-g4**: the signature.
"""

from __future__ import annotations

import random
import re
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

from corrections import ask as cr_ask
from corrections import prompts as cr_prompts
from edit import editor
from edit import gates as edit_gates
from edit import material as M
from edit import plan as EP
from edit import runs
from edit.lists import WHOLE, Rule, Rules, queue_at
from harness.domain import ACTIONS
from reasoned_loop import plan as rl_plan
from reuse.gates import run_suite

from . import loop, material, plan, texts

HERE = Path(__file__).resolve().parent
MODEL_PATH = (HERE / "texts.py", HERE / "loop.py")

# ME-g3's bases: PLAN_EDIT.md's, under one draw each. Three with six damages, and
# one with a single damage of each kind; no move there takes a policy's last rule.
SIX = ((4, 6, 1), (0, 6, 2), ("hidden/3", 6, 1))
ONE = ((7, "out", 2), (3, "cut", 1), (5, "wide", 3), (16, "queue", 3), (9, "moved", 2))
WILD_SEEDS = ("ME-g3/wild/1", "ME-g3/wild/2")
EXAMPLE_TICKET = "{<ticket>}"


@dataclass
class Checks:
    g1: dict
    g2: dict
    g3: dict
    g4: dict
    counts: dict

    @property
    def blocking_pass(self) -> bool:
        return self.g1["passes"] and self.g2["passes"] and self.g3["passes"]

    def summary(self) -> dict[str, Any]:
        return {name: {"passes": g["passes"], "problems": g["problems"][:12]}
                for name, g in (("ME-g1", self.g1), ("ME-g2", self.g2), ("ME-g3", self.g3))}


# ---------------------------------------------------------------------------
# ME-g1: the material
# ---------------------------------------------------------------------------

def gate_material(tests: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    problems = ["the suite is not green"] if tests["passes"] is False else []
    got = material.digests()
    want = {"policies": plan.POLICIES_SHA, **plan.BASES_SHA}
    problems += [f"the {k} give {got[k]}, not §7's" for k in want if got[k] != want[k]]
    for i in range(plan.BASES):
        p = material.policy(i)
        if runs.in_engine(p.rules) != (p.truth, 0, 0):
            problems.append(f"policy {i}: its own list does not decide it")
        if [r.box == WHOLE for r in p.rules] != [False] * (len(p.rules) - 1) + [True]:
            problems.append(f"policy {i}: its last rule is not its only catch-all")
    for g in plan.GROUPS:
        for who, level, _ in plan.bases(g):
            d = material.decided(material.base(who, level).rules)
            gap = 1 - M.traffic().share(M.agreed(d, material.policy_of(who)))
            if gap < plan.LEAST_GAP:
                problems.append(f"base {who} {level}: it loses less than {plan.LEAST_GAP}")
    counts = material.counted()
    problems += [f"§1's {k}: {counts[k]}, not {plan.COUNTED[k]}"
                 for k in plan.COUNTED if counts[k] != plan.COUNTED[k]]
    closed = [i for i in range(EP.POLICIES)
              if material.drawn(i, EP.POLICY_SEED) != M.policy(i)]
    problems += [f"under PLAN_EDIT.md's seeds, policy {i} is not that plan's" for i in closed]
    bases = M.stage_bases() + M.rehearsal_bases()
    other = [b for b in bases
             if material.damaged(M.policy_of(b[0]), *b, EP.DAMAGE_SEED) != M.base(*b)]
    problems += [f"under PLAN_EDIT.md's seeds, base {b} is not that plan's" for b in other[:5]]
    return {"what": "the material is the one §1 and §7 counted, and the suite is green",
            "digests": got, "suite": tests, "closed_bases": len(bases),
            "problems": problems, "passes": not problems}, counts


# ---------------------------------------------------------------------------
# ME-g2: the texts, the names, the request
# ---------------------------------------------------------------------------

def blocks(path: Path = plan.PLAN) -> list[str]:
    """§13's three blocks: the system prompt, the first message, the second."""
    text = path.read_text()
    return re.findall(r"```\n(.*?)\n```", text[text.index("## 13. The texts"):], re.S)


def example_first() -> str:
    """§13's first message, written by the package's line builders with §13's
    own example values."""
    rule = Rule(tuple(1 << 2 if a == "customer_tier" else
                      sum(1 << n for n in range(3, 21)) if a == "prior_tickets_30d" else w
                      for a, w in zip(texts.ATTRIBUTES, WHOLE)), ACTIONS[2])
    t = EXAMPLE_TICKET
    return "\n".join([
        texts.LISTED, texts.rule_line(0, texts.written(rule, texts.BLANK)), "  ...", "",
        texts.EARLIER, texts.kept_line(t, "COLA_5"), "  ...", "",
        texts.NEW,
        texts.notice_line(t, texts.WENT.format("COLA_3", "R12"), "COLA_5"),
        texts.notice_line(t, texts.UNMATCHED, "COLA_2"),
        texts.notice_line(t, texts.CLASH.format(texts.joined(["R03", "R07"])), "COLA_2"),
        "", texts.FIRST_CLOSE])


def example_second() -> str:
    t = EXAMPLE_TICKET
    return "\n".join([
        texts.made([1]), "", texts.REFUSED,
        texts.refused_line(2, texts.why("nothing")),
        texts.refused_line(3, texts.why("breaks", t, "COLA_5")),
        texts.refused_line(4, texts.why("unknown", '"R41"')),
        texts.refused_line(5, texts.why("invalid", "<el motivo>")),
        "", texts.LISTED, "  ...", "", texts.STILL, "  ...", "", texts.AGAIN_CLOSE])


FIXED_LINES = re.compile(r"^(  R\d\d: |  \{|  - el cambio |    \{|  \.\.\.$)")


def skeleton(message: str) -> list[str]:
    """A message's lines that no base, ticket or answer changes, in order."""
    return [line for line in message.split("\n") if not FIXED_LINES.match(line)]


def gate_texts() -> tuple[list[str], dict[str, Any]]:
    problems: list[str] = []
    found = blocks()
    if len(found) != 3:
        return [f"§13 holds {len(found)} blocks, not 3"], {}
    system, first, second = found
    if texts.SYSTEM.replace("{{", "{").replace("}}", "}") != system:
        problems.append("the system prompt is not §13's")
    if example_first() != first:
        problems.append("the first message's lines are not §13's")
    if example_second() != second:
        problems.append("the second message's lines are not §13's")
    section = " ".join(plan.PLAN.read_text().split("## 13. The texts")[1].split())
    for line in (texts.made([]), texts.made([1, 2, 4])):
        if f"*{line}*" not in section:
            problems.append(f"§13 does not give the first line {line!r}")
    # The builders put the same lines in the same order on a real base.
    pol, b = M.policy_of(4), M.base(4, 6)
    ch = material.channel(pol, 1)
    pts = M.points()
    d = pts.decide(b.rules)
    heard = [(t, ch.says[j]) for j, t in enumerate(ch.arrivals)
             if ch.notice(j, queue_at(d, pts.mask(t)))]
    with_old = texts.first(b.rules, d, pts.mask, heard[:3], heard[3:5], texts.BLANK)
    without = texts.first(b.rules, d, pts.mask, [], heard[:2], texts.BLANK)
    later = texts.again(b.rules, d, pts.mask, [1], [(2, texts.why("nothing"))],
                        heard[:2], texts.BLANK)
    if skeleton(with_old) != skeleton(first):
        problems.append("a first message with earlier notices is not laid out as §13's")
    plain = skeleton(first)
    plain = plain[:plain.index(texts.EARLIER)] + plain[plain.index(texts.EARLIER) + 2:]
    if skeleton(without) != plain:
        problems.append("a first message with no earlier notice is not §13's without them")
    if skeleton(later) != skeleton(second):
        problems.append("a second message is not laid out as §13's")
    return problems, {"system_characters": len(texts.system(texts.BLANK))}


def every_rule() -> list[tuple[str, Rules, dict[str, str]]]:
    out = [(f"policy {i}", material.policy(i).rules, texts.BLANK) for i in range(plan.BASES)]
    out.append(("the hidden policy", M.hidden().rules, texts.REAL))
    for g in plan.GROUPS:
        names = texts.NAMES[plan.NAMES[g]]
        out += [(f"{g} base {w} {l}", material.base(w, l).rules, names) for w, l, _ in plan.bases(g)]
    for w, l, _ in plan.SMOKE_BASES:
        out.append((f"smoke base {w} {l}", material.smoke_base(w, l)[1].rules,
                    texts.REAL if isinstance(w, str) else texts.BLANK))
    return out


def gate_names() -> list[str]:
    """What each group's model reads: no real name, or all eight."""
    problems: list[str] = []
    pts = M.points()
    for g in plan.GROUPS:
        names = texts.NAMES[plan.NAMES[g]]
        for who, level, k in plan.bases(g):
            b = material.base(who, level)
            ch = material.channel(material.policy_of(who), k)
            d = pts.decide(b.rules)
            heard = [(t, ch.says[j]) for j, t in enumerate(ch.arrivals)
                     if ch.notice(j, queue_at(d, pts.mask(t)))][:12]
            text = (texts.system(names) + texts.first(b.rules, d, pts.mask, heard[:2],
                                                      heard[2:], names)
                    + texts.again(b.rules, d, pts.mask, [], [], heard[2:], names))
            real = [q for q in ACTIONS if q in text]
            if plan.NAMES[g] == "blank" and real:
                problems.append(f"{g} base {who} {level}: the texts name {real[:2]}")
            if plan.NAMES[g] == "real" and len(real) != len(ACTIONS):
                problems.append(f"{g} base {who} {level}: the texts name {len(real)} queues")
    return problems


def gate_request() -> list[str]:
    from . import run
    problems: list[str] = []
    msgs = texts.messages(texts.system(texts.BLANK), "x")
    r0 = cr_prompts.request(plan.PROVIDER, plan.MODEL, rl_plan.PROTOCOL, msgs, 0)
    r1 = cr_prompts.request(plan.PROVIDER, plan.MODEL, rl_plan.PROTOCOL, msgs, 1)
    want = {"model": "deepseek/deepseek-v4-flash", "temperature": 0, "max_tokens": 32000,
            "messages": msgs}
    problems += [f"the request's {k} is {r0.get(k)!r}" for k, v in want.items() if r0.get(k) != v]
    body = r0.get("extra_body", {})
    if body.get("reasoning") != {"effort": "high"}:
        problems.append(f"the request reasons with {body.get('reasoning')!r}")
    if body.get("provider") != {"order": ["deepinfra/fp8"], "allow_fallbacks": False}:
        problems.append(f"the request is pinned to {body.get('provider')!r}")
    if r0.get("response_format") != {"type": "json_object"} or "response_format" in r1:
        problems.append("the request does not ask for JSON on the first attempt alone")
    if run.ASKER is not cr_ask.AtOnceAsker:
        problems.append("run.py does not ask through the at-once asker")
    return problems


def gate_texts_and_request() -> dict[str, Any]:
    problems, sizes = gate_texts()
    read = 0
    for what, rules, names in every_rule():
        for r in rules:
            read += 1
            try:
                back = texts.read_rule(texts.as_json(r, names), names)
            except texts.Invalid as exc:
                problems.append(f"{what}: a rule does not read back: {exc}")
                continue
            if back != r:
                problems.append(f"{what}: a rule reads back as another region")
    problems += gate_names()
    problems += gate_request()
    for path in MODEL_PATH:
        leaked = edit_gates.names_leaked(path)
        if leaked:
            problems.append(f"{path.name} names a truth: {leaked}")
    return {"what": "the texts are §13's, every rule reads back, the names are the "
                    "group's, the request is the loops', and the model's path names no truth",
            "rules_read": read, **sizes, "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------
# ME-g3: the loop, served by stand-ins
# ---------------------------------------------------------------------------

def as_change(old: Rules, new: Rules) -> tuple[int, int, Rule]:
    """One rule replaced, perhaps moved: its place before and after, and the
    rule now there."""
    gone = list((Counter(old) - Counter(new)).elements())
    come = list((Counter(new) - Counter(old)).elements())
    if not gone and not come:
        for i in range(len(old)):
            rest = old[:i] + old[i + 1:]
            for j in range(len(new)):
                if new[j] == old[i] and new[:j] + new[j + 1:] == rest:
                    return i, j, old[i]
        raise AssertionError("not one move")
    (g,), (c,) = gone, come
    i, j = old.index(g), new.index(c)
    if old[:i] + old[i + 1:] != new[:j] + new[j + 1:]:
        raise AssertionError("not one rule replaced")
    return i, j, c


def the_edit(points: Any, names: dict[str, str]) -> loop.Answer:
    """`told`'s own choice at each notice, written as a change."""
    def answer(idx, round_, messages, s):
        (t, q), = s.waiting
        allowed = [0] * len(ACTIONS)
        for x, y in s.kept.items():
            allowed[ACTIONS.index(y)] |= points.mask(x)
        e, _, _ = editor.choose(points, s.rules, s.decided, t, frozenset((q,)), allowed,
                                editor.PARTS["told"])
        if e is None:
            return {"changes": []}
        i, j, new = as_change(s.rules, e.rules)
        rest = [x for x in range(len(s.rules)) if x != i]
        before = None if i == j else texts.identifier(rest[j]) if j < len(rest) else None
        return {"changes": [{"rule": texts.as_json(new, names),
                             "replaces": texts.identifier(i), "before": before}]}
    return answer


def nothing(idx, round_, messages, s):
    return {"changes": []}


def undoer(pol: M.Policy, b: M.Base, names: dict[str, str]) -> loop.Answer:
    """It knows the damages, and writes each back that is not back: a rule left
    out where it stood, a rule changed in its own place, a rule moved above the
    rule that followed it in the policy."""
    order = {name: i for i, name in enumerate(pol.names)}
    stands = {}                                     # every rule that may stand for a name
    for x in b.placed:
        stands.setdefault(x.name, set()).add(x.rule)
    for i, (name, r) in enumerate(zip(pol.names, pol.rules)):
        stands.setdefault(name, set()).add(r)

    def after(rules: Rules, name: str, skip: Rule) -> str | None:
        for later in sorted((n for n in order if order[n] > order[name]), key=order.get):
            for i, r in enumerate(rules):
                if r != skip and r in stands[later]:
                    return texts.identifier(i)
        return None

    def answer(idx, round_, messages, s):
        out = []
        for x in b.damages:
            r, name = x.before.rule, x.before.name
            if x.kind == "moved":
                if r not in s.rules:
                    continue
                here, there = s.rules.index(r), after(s.rules, name, r)
                if there is None or (here + 1 < len(s.rules)
                                     and texts.identifier(here + 1) == there):
                    continue
                out.append({"rule": texts.as_json(r, names),
                            "replaces": texts.identifier(here), "before": there})
            elif r not in s.rules:
                if x.after is not None and x.after.rule in s.rules:
                    out.append({"rule": texts.as_json(r, names),
                                "replaces": texts.identifier(s.rules.index(x.after.rule)),
                                "before": None})
                else:
                    out.append({"rule": texts.as_json(r, names), "replaces": None,
                                "before": after(s.rules, name, r)})
        return {"changes": out}
    return answer


def wild(seed: str, names: dict[str, str]) -> loop.Answer:
    """Changes at random, some of them broken in every way §3 refuses."""
    rng = random.Random(seed)
    shown = list(names.values())
    other = [q for q in ACTIONS if q not in shown] + ["COLA_9", "", None, 3]

    def pick(rules: Rules) -> Any:
        return rng.choice([None, None, None, texts.identifier(rng.randrange(len(rules) + 1)),
                           "R00", 7, ["R01"]])

    def answer(idx, round_, messages, s):
        if rng.random() < 0.05:
            raise loop.Failed("a stand-in's ask that brought no answer")
        if rng.random() < 0.08:
            return rng.choice([{}, {"changes": "x"}, {"cambios": []}, {"changes": None}])
        out: list[Any] = []
        for t, q in s.waiting:
            for _ in range(rng.choice((1, 2, 3))):
                keep = set(rng.sample(range(8), rng.choice((1, 2, 3, 8))))
                box = tuple(x if i in keep else WHOLE[i] for i, x in enumerate(t))
                queue = q if rng.random() < 0.7 else rng.choice(ACTIONS)
                rule: Any = texts.as_json(Rule(box, queue), names)
                if rng.random() < 0.1:
                    rule["action"] = rng.choice(other)
                roll = rng.random()
                if roll < 0.04:
                    rule["conditions"] = []
                elif roll < 0.08:
                    rule["conditions"].append({"attr": "severity", "op": "gte", "value": 9})
                elif roll < 0.11:
                    rule["conditions"] = [{"attr": "severity", "op": "gte", "value": 4},
                                          {"attr": "severity", "op": "lte", "value": 1}]
                elif roll < 0.13:
                    rule = "una regla"
                out.append({"rule": rule, "replaces": pick(s.rules), "before": pick(s.rules)})
            if rng.random() < 0.1:
                out.append("un cambio")
        return {"changes": out}
    return answer


def holds(points: Any, r: loop.Run) -> list[str]:
    """What must hold at the end of any run."""
    problems = []
    if runs.in_engine(r.rules) != (tuple(r.decided.by_queue), r.decided.conflict,
                                   r.decided.unmatched):
        problems.append("a fresh engine decides the last list otherwise")
    if points.decide(r.rules) != r.decided:
        problems.append("the last list is not decided as the loop read it")
    if any(queue_at(r.decided, points.mask(t)) != q for t, q in r.kept.items()):
        problems.append("a noticed ticket ends decided against its notice")
    return problems


def gate_loop() -> dict[str, Any]:
    problems: list[str] = []
    pts = M.points()
    far = 10 ** 9
    runs_, notices, refusals, failed = 0, 0, Counter(), 0

    def play(who, level, k, answer, size, most) -> loop.Run:
        nonlocal runs_, notices, failed
        names = texts.REAL if isinstance(who, str) else texts.BLANK
        ch = M.channel(M.labels(M.policy_of(who)), k)
        r = loop.play(pts, M.base(who, level).rules, ch, answer, size, most, names)
        runs_ += 1
        notices += r.heard
        failed += sum(rd.failed for a in r.asks for rd in a.rounds)
        for a in r.asks:
            for rd in a.rounds:
                refusals.update(c.kind for c in rd.changes if not c.made)
        problems.extend(f"{who} {level} r{k}: {p}" for p in holds(pts, r))
        return r

    for who, level, k in SIX + ONE:
        names = texts.REAL if isinstance(who, str) else texts.BLANK
        told = runs.play(who, level, k, "told")
        table = runs.play(who, level, k, "table")
        if play(who, level, k, the_edit(pts, names), 1, far).rules != told.rules:
            problems.append(f"{who} {level} r{k}: served the edit, it does not end with told's list")
        if play(who, level, k, nothing, 1, far).rules != table.rules:
            problems.append(f"{who} {level} r{k}: served nothing, it does not end with table's rows")
        if set(play(who, level, k, nothing, 10, plan.NOTICES).rules) != set(table.rules):
            problems.append(f"{who} {level} r{k}: served nothing ten at a time, it does not "
                            "end with table's rows")
        pol, b = M.policy_of(who), M.base(who, level)
        for size in (1, 10):
            r = play(who, level, k, undoer(pol, b, names), size, plan.NOTICES)
            written_back = sum(x.before.rule in r.rules for x in b.damages if x.kind != "moved")
            if (who, level, k) in ONE:
                rows = {Rule(t, q) for _, t, q, _ in r.rows}
                if tuple(x for x in r.rules if x not in rows) != pol.rules:
                    problems.append(f"{who} {level} r{k}, size {size}: served the damaged "
                                    "rule, it does not end with the policy's list")
            elif not written_back:
                problems.append(f"{who} {level} r{k}, size {size}: served the damaged rules, "
                                "it writes none back")
        for seed in WILD_SEEDS:
            for size in (1, 10):
                play(who, level, k, wild(f"{seed}/{who}/{level}/{size}", names), size,
                     plan.NOTICES)
    for kind in ("nothing", "breaks", "unknown", "invalid"):
        if not refusals[kind]:
            problems.append(f"no stand-in's change was refused as {kind}")
    if not failed:
        problems.append("no stand-in's ask failed, so that path was never run")
    return {"what": "the loop does what §3 says, served by stand-ins on PLAN_EDIT.md's bases",
            "runs": runs_, "notices": notices, "refused": dict(sorted(refusals.items())),
            "failed_asks": failed, "problems": problems, "passes": not problems}


# ---------------------------------------------------------------------------

def run_all(suite: bool = True) -> Checks:
    t0 = time.time()
    tests = run_suite() if suite else {"ran": False, "passes": None}
    g1, counts = gate_material(tests)
    g2 = gate_texts_and_request()
    g3 = gate_loop()
    counts["seconds"] = round(time.time() - t0, 1)
    return Checks(g1, g2, g3, plan.gate_signature(), counts)


def report(c: Checks) -> None:
    for name, g in (("ME-g1", c.g1), ("ME-g2", c.g2), ("ME-g3", c.g3)):
        print(f"  {name}: {'PASS' if g['passes'] else 'FAIL'}  {g['what']}")
        for p in g["problems"][:12]:
            print(f"        - {p}")
    s = c.g1["suite"]
    if s.get("ran"):
        print(f"        suite: {s.get('tests')} tests, {s.get('result')}, {s.get('seconds')} s")
    else:
        print("        suite: LEFT OUT, so nothing here says it is green")
    print(f"        ME-g1: {c.g1['closed_bases']} of PLAN_EDIT.md's bases drawn again")
    print(f"        ME-g2: {c.g2['rules_read']} rules read back")
    print(f"        ME-g3: {c.g3['runs']} runs, {c.g3['notices']} notices heard, "
          f"refused {c.g3['refused']}, {c.g3['failed_asks']} asks failed")
    g4 = c.g4
    print(f"  ME-g4: {'PASS' if g4['passes'] else 'UNSIGNED'}  {g4['found']} "
          f"signature line(s), {g4['unsigned']} blank")
    t = c.counts["table"]
    print("\n  §1's counts (gap by traffic, quartiles | least · most | gap over the space, "
          "quartiles | wrong arrivals, median | tickets noticed, least · median | "
          "no rule · absent · beaten):")
    for g in plan.GROUPS:
        print(f"    {g:<8} {t[g]}")
    print(f"    under forty noticed tickets: {c.counts['under_forty']}; capped at forty: "
          f"{c.counts['capped_at_forty']}; damage that shows: {c.counts['showing']}")
    print(f"    {c.counts['seconds']} s")
