"""
THE PROGRAMS AGAIN, THE LONG WAY, from §3's words: a list walked from the top, file by
file, and the answers, the groups and the weights of a notice worked out as sets of names.
**It shares no code with `play.py` or `material.py`, nor with what those call.** It stands
on `real_model/plain.py` and `real_drift/plain.py`, the closed plans' own second versions,
which it takes as they are for `climbs`, the check and the six closed rules.

`AK-g2` holds the two versions together on the rehearsal's lists, and the stage plays
`asks` and `checks` on the new ones again with this, one draw. It asks every pattern of
every file, so it is slow where a list is long.
"""

from __future__ import annotations

import random

from real_drift import plain as drift
from real_drift.plain import governs, hits, under
from real_model import plain as closed
from real_model.plain import folders, said, written

NEVER_FAILS, FAILS = (0, 0), (1 / 4, 1 / 10)       # how many files they do not know; get wrong
CLOSED_RULES = ("untouched", "table", "folder", "told", "checked", "climbs")


class Arm(closed.Place):
    """A list as it stands, with `climbs`' memory and its move."""

    def give(self, path, owner, patterns):
        """The list an answer leaves, whatever it turns."""
        rules, new, place = [said(p, owner) for p in patterns], self.list, self.list.at(path)
        if not any(r.holds(path) for r in rules):
            rules.append(said("/" + path, owner, lambda p: p == path))
        for r in reversed(rules):
            new = new.put(r, place)
        return new

    def below(self, path):
        """The known files that no rule above the one that decides this file decides."""
        place = self.list.at(path)
        return {p for p in self.known if self.list.at(p) >= place}

    def widest(self, path, owner):
        """The widest folder short of the root with no known file of anybody but the two. A
        file of the folder's very name, from before it was one, counts as in it."""
        two, out = (self.list.owner(path), owner), None
        for folder in folders(path)[:-1]:
            if any(self.list.owner(p) not in two
                   for p in (*self.holding[folder], *({folder} & self.known))):
                break
            out = folder
        return out


def the_line(arm, j, path, owner):
    place = arm.list.at(path)
    if place < len(arm.list.rules):
        return arm.answer(j, path, owner, [arm.list.rules[place].pattern])
    return None


def the_widest(arm, j, path, owner):
    folder = arm.widest(path, owner)
    return arm.answer(j, path, owner, [written(folder) if folder else "/" + path])


def the_pair(arm, j, path, owner):
    place = arm.list.at(path)
    if place < len(arm.list.rules):
        holds = arm.list.rules[place].holds
        if any(holds(p) and arm.list.owner(p) != owner for p in arm.below(path) - {path}):
            new = the_line(arm, j, path, owner)
            if new:
                return new
    return the_widest(arm, j, path, owner)


class Year(closed.Year):
    def __init__(self, history):
        super().__init__(history)
        every = {*history["first"], *history["last"], *(f for _, some in self.changes for f in some)}
        self.in_order = sorted(every)
        self.number = {p: k for k, p in enumerate(self.in_order)}
        self.matched, self.inside = {}, {}
        self.closed = drift.Year(history)

    def files_of(self, pattern, folder):
        """Every file of the year that a pattern written from a folder holds."""
        if pattern not in self.matched:
            self.matched[pattern] = {p for p in self.files_in(folder) if hits(pattern, p)}
        return self.matched[pattern]

    def files_in(self, folder):
        if folder not in self.inside:
            self.inside[folder] = {p for p in self.in_order if under(folder)(p)}
        return self.inside[folder]

    # --- who replies ----------------------------------------------------------------

    def fate(self, j, file):
        """`knows`, `wrong` or `silent`, and how many of the last two there were."""
        unknown, mistaken = self.rates
        if not unknown and not mistaken:
            return "knows"
        u = random.Random(f"PLAN_REAL_ASKING/rehearsal/{self.case}/{self.draw}/{self.copy}/{j}/"
                          f"{file}").random()
        if u < unknown:
            return "silent"
        return "wrong" if u < unknown + (1 - unknown) * mistaken else "knows"

    def reply(self, j, path, owner, force):
        """Whether a file is now that owner's, by whoever is asked; or nothing."""
        line = governs(force, path)
        true = (force[line][1] if line >= 0 else ()) == owner
        fate = self.fate(j, self.number[path])
        return None if fate == "silent" else true if fate == "knows" else not true

    # --- `asks` ---------------------------------------------------------------------------

    def patterns(self, arm, path):
        """Every pattern that holds the file, with what it holds, in §3's order."""
        name = path.rpartition("/")[2]
        ending = "." + name.rpartition(".")[2] if "." in name[1:] else None
        out = [("/" + path, {path})]
        for folder in folders(path):
            at = f"/{folder}/" if folder else "/"
            if ending:
                for said_ in (f"{at}*{ending}", f"{at}**/*{ending}" if folder else f"*{ending}"):
                    out.append((said_, self.files_of(said_, folder)))
            out.append((written(folder), self.files_in(folder)))
        for r in arm.list.rules:
            if r.holds(path):
                if r not in self.held:
                    self.held[r] = {p for p in self.in_order if r.holds(p)}
                out.append((r.pattern, self.held[r]))
        return [(said_, holds) for said_, holds in out if path in holds]

    def asks(self, arm, j, path, owner, force, most, weighs):
        below = arm.below(path)
        could = {p for p in below if arm.list.owner(p) != owner}
        answers = {}
        for pattern, holds in sorted(self.patterns(arm, path), key=lambda x: len(x[1] & below)):
            answers.setdefault(frozenset(holds & could | {path}), pattern)
        files = sorted(answers, key=lambda some: (
            len(some), sorted((self.number[p] for p in some), reverse=True)))

        place, folder = arm.list.at(path), arm.widest(path, owner)
        rule = arm.list.rules[place].holds if place < len(arm.list.rules) else lambda p: False
        gives = [{p for p in could if rule(p)}] + [
            {p for p in could if holds(p)} | {path} for holds in (
                under(folder) if folder else lambda p: p == path,
                under(folders(path)[0]), lambda p: p == path)]
        weight = [1 + len(files) * sum(set(some) == x for x in gives) for some in files]

        groups = {}
        for p in set().union(*files) - {path}:
            groups.setdefault(tuple(i for i, some in enumerate(files) if p in some), []).append(p)
        groups.pop(tuple(range(len(files))), None)
        lot = random.Random(f"real-capable/asking/{self.case}/{self.draw}/{j}/0")
        put = 0
        while put < most and groups and 10 * max(weight) < 9 * sum(weight):
            def parts(group):
                there = sum(weight[i] for i in group)
                return min(there, sum(weight) - there), len(groups[group]), group[::-1]
            group = max(groups, key=parts)
            some = sorted(groups.pop(group), key=self.number.get)
            said_ = self.reply(j, some[lot.randrange(len(some))], owner, force)
            put += 1
            if said_ is not None:
                weight = [w * (weighs if (i in group) == said_ else 1) for i, w in enumerate(weight)]
        self.replies += put
        return arm.give(path, owner, [answers[files[weight.index(max(weight))]]])

    # --- a year ------------------------------------------------------------------------------

    def play(self, name, draw=0, rates=NEVER_FAILS, copy=0, heard=None, most=3, weighs=9):
        """Which arrivals a program decides right, a character each. `complaints` and
        `replies` are how many it had after the first quarter."""
        self.draw, self.rates, self.copy, self.complaints, self.replies = draw, rates, copy, 0, 0
        self.held = {}                                 # what each rule of the list holds
        if heard is None:
            coin = random.Random(f"PLAN_REAL_DRIFT/channel/{self.case}/{draw}")
            heard = [coin.random() < 0.5 for _ in self.drawn]
        if name in CLOSED_RULES:
            return self.closed.play(name, draw, heard=heard)
        arm, out, quarter = Arm(self.start), "", len(self.drawn) // 4
        left, was, now = 0, (), ()                     # of `checks`
        arm.learn(self.first)
        for k, files in self.changes:
            arm.learn(files)
            if k not in self.drawn:
                continue
            j, path = len(out), self.drawn[k]
            arm.forget(j)
            force = [some for since, some in self.versions if since < k][-1]
            line = governs(force, path)
            right, gave = force[line][1] if line >= 0 else (), arm.list.owner(path)
            out += "01"[gave == right]
            told = right if gave != right and (
                heard[j] or j >= quarter and name.endswith("hears all")) else None
            if j >= quarter and told is not None:
                self.complaints += 1
                left, was, now = left + 2, gave, right
            elif j >= quarter and name == "checks" and left:
                left, fate = left - 1, self.fate(j, "check")
                self.replies += 1
                if fate == "knows" and gave != right:
                    told = right
                elif fate == "wrong" and gave == right:
                    told = now if now != gave else was
            if told is None:
                arm.silent.append((j, path, gave))
                arm.past.append((j, path, gave, False))
                continue
            arm.notes[path] = (j, told)
            arm.past.append((j, path, told, True))
            new = self.answer(arm, name, j, path, told, force, line, most, weighs) \
                if j >= quarter else None
            arm.list = (new or arm.climb(path, told)).settled(True)
        return out

    def answer(self, arm, name, j, path, owner, force, line, most, weighs):
        if name.startswith("asks"):
            return self.asks(arm, j, path, owner, force, most, weighs)
        if name == "never errs":
            return arm.give(path, owner, [force[line][0]]) if line >= 0 else None
        return {"line": the_line, "widest": the_widest}.get(name, the_pair)(arm, j, path, owner)
