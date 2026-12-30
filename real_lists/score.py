"""
THE STAGE of `PLAN_REAL_LISTS.md` §8: 149 ownership files and 35 firewalls, read
for how their rules meet. Zero API calls.

It refuses while §0 is unsigned, before it reads or writes anything; no flag
skips that. `--dry-run` runs `RE-g1` to `RE-g3`, prints §1's sizes and writes
nothing. Then:

  1. the checks, which stop the stage before any held-out list has a figure;
  2. the abstract form of the 184 held-out lists and of the 23 spent on
     drafting, each list in a process of its own;
  3. every list read FROM THAT FORM, `RE-a` to `RE-h` with §0's label, and the
     readings of `RE-i`.

**Where the lists' texts are not on the machine**, step 2 reads the committed
form instead, and the rows come out the same.

**The record keeps every list as a row**, in `columns`' order. What a row of §0
reads is kept as whole counts, with the decimal beside them.

**The shorter held-out lists are read twice**, by `plain.py` from the texts as
well. Where the two part, the record names the list and gives both readings; the
rows read the first (§5, rule C).

PROVENANCE: PRE-REGISTERED. §0 was signed before any statistic of a row had been
read on a held-out list; the gate is what says so. The 23 development lists are
the drafter's, and no row reads them.

    python3 -m real_lists.score --dry-run           # RE-g1..RE-g3, blocking; writes nothing
    PYTHONHASHSEED=0 python3 -m real_lists.score    # RE-a to RE-h, and the readings of RE-i
"""

from __future__ import annotations

import hashlib
import multiprocessing
import sys
import time
from fractions import Fraction as F
from typing import Any, Callable, Iterable, NamedTuple, Sequence

from erring.score import dumps
from harness.provenance import describe, environment

from . import gates, material, plan, shape
from .material import FIREWALL, OWNERSHIP

Read = dict[str, Any]
FAMILIES = (OWNERSHIP, FIREWALL)


# ---------------------------------------------------------------------------
# The rows
# ---------------------------------------------------------------------------

class Row(NamedTuple):
    family: str
    enters: Callable[[Read], bool]
    has: Callable[[Read], bool]
    statistic: str


def share(r: Read, a: str, b: str) -> F:
    return F(r[a], r[b])


def files_enter(r: Read) -> bool:
    return not r["truncated"] and r["contested"] >= plan.LEAST_FILES


def right_by(key: str, line: F = plan.FILES_RIGHT) -> Callable[[Read], bool]:
    return lambda r: r[key] >= line * r["contested"]


def crosses_as_much(r: Read) -> bool:
    return share(r, "crossing", "pairs") >= plan.HIDDEN_SHARE


ROWS: dict[str, Row] = {
    "RE-a": Row(FIREWALL, lambda r: r["pairs"] > 0, crosses_as_much,
                "firewalls whose crossing share is at least 199/253, over those with a pair"),
    "RE-b": Row(OWNERSHIP, lambda r: r["pairs"] > 0, crosses_as_much,
                "ownership lists whose crossing share is at least 199/253, over those with a pair"),
    "RE-c": Row(FIREWALL, lambda r: r["pairs"] > 0, lambda r: r["violated"] > 0,
                "firewalls with a pair violated by the counts, over those with a pair"),
    "RE-d": Row(OWNERSHIP, lambda r: r["pairs"] > 0, lambda r: r["violated"] > 0,
                "ownership lists with a pair violated by the counts, over those with a pair"),
    "RE-e": Row(OWNERSHIP, files_enter, right_by("right_by_counts"),
                "ownership lists where the counts decide right 19/20 of the contested files, over "
                "those with 20 or more"),
    "RE-f": Row(FIREWALL, lambda r: r["crossing"] >= plan.LEAST_CROSSINGS,
                lambda r: r["one_order"],
                "firewalls one order settles, over those with four crossing pairs or more"),
    "RE-g": Row(OWNERSHIP, lambda r: r["crossing"] >= plan.LEAST_CROSSINGS,
                lambda r: r["one_order"],
                "ownership lists one order settles, over those with four crossing pairs or more"),
    "RE-h": Row(OWNERSHIP, lambda r: r["overruled"] + r["nested"] > 0,
                lambda r: r["overruled"] == 0,
                "ownership lists with no rule inside a rule above it of other owners, over those "
                "with a rule inside another of other owners, on either side"),
}


def tally(reads: Iterable[Read], row: Row) -> dict[str, Any]:
    """How many lists have it, of how many."""
    some = [r for r in reads if r["family"] == row.family and row.enters(r)]
    n = sum(bool(row.has(r)) for r in some)
    return {"lists": n, "of": len(some), "decimal": n / len(some) if some else None}


def on_side(name: str, n: int, of: int) -> bool:
    line = plan.LINES[name]
    return n >= line * of if plan.HOLDS_AT[name] == ">=" else n <= line * of


def adjudicated(name: str, reads: Iterable[Read]) -> dict[str, Any]:
    """A row's count and its label: thin when leaving out one list turns it."""
    got = tally(reads, ROWS[name])
    n, of, line = got["lists"], got["of"], plan.LINES[name]
    out = {"statistic": ROWS[name].statistic, "value": got, "holds_at": plan.HOLDS_AT[name],
           "line": {"exact": str(line), "decimal": float(line)}}
    if of < plan.LEAST_LISTS:
        return out | {"verdict": "unadjudicable", "unadjudicable": True,
                      "why": f"fewer than {plan.LEAST_LISTS} lists in its denominator"}
    holds = on_side(name, n, of)
    without = [on_side(name, *x) for x in ((n - 1, of - 1), (n, of - 1)) if 0 <= x[0] <= x[1]]
    return out | {"holds": holds, "thin": any(x != holds for x in without)}


def verdicts(reads: Sequence[Read]) -> dict[str, Any]:
    return {name: adjudicated(name, reads) for name in ROWS}


def the_rows(reads: Iterable[Read]) -> dict[str, Any]:
    """The rows' statistics over lists no row reads by itself: no verdict."""
    reads = list(reads)
    return {name: tally(reads, row) for name, row in ROWS.items()
            if any(r["family"] == row.family for r in reads)}


# ---------------------------------------------------------------------------
# The readings of RE-i
# ---------------------------------------------------------------------------

def five(xs: Iterable[Any]) -> dict[str, Any] | None:
    """How many, and the least, the quartiles and the most."""
    xs = sorted(xs)
    if not xs:
        return None
    return {"of": len(xs), "least_quartiles_most":
            [x if isinstance(x, int) else round(float(x), 4) for x in material.quartiles(xs)]}


def shares(reads: Sequence[Read], a: str, b: str) -> dict[str, Any] | None:
    return five(share(r, a, b) for r in reads if r.get(b))


def distributions(reads: Sequence[Read]) -> dict[str, Any]:
    out = {"crossing_of_pairs": shares(reads, "crossing", "pairs"),
           "violated_of_pairs": shares(reads, "violated", "pairs"),
           "dead_of_rules": five(1 - share(r, "live", "rules") for r in reads)}
    if reads and reads[0]["family"] == OWNERSHIP:
        whole = [r for r in reads if not r["truncated"]]
        out |= {"contested_of_matched_files": shares(whole, "contested", "matched"),
                **{f"{k}_of_contested": shares([r for r in whole if files_enter(r)], k, "contested")
                   for k in ("right_by_counts", "right_by_containment", "right_by_other")}}
        out["right_by_chance_of_contested"] = five(
            r["right_by_chance"] / r["contested"] for r in whole if files_enter(r))
    return out


def priorities(reads: Sequence[Read]) -> dict[str, Any]:
    """What a list must declare: its crossing pairs, those some file meets, and
    those the counts would not already decide right."""
    keys = ["crossing", "crossing_violated"]
    if reads and "crossing_met" in reads[0]:
        keys += ["crossing_met", "crossing_violated_met"]
    return {k: {**(five(r[k] for r in reads) or {}), "in_all": sum(r[k] for r in reads),
                "lists_with_none": sum(r[k] == 0 for r in reads)} for k in keys}


def carriers(reads: Sequence[Read]) -> dict[str, Any]:
    """§6.6: how few rules carry the crossings, and what those rules are like."""
    some = [r for r in reads if r["crossing"] >= plan.LEAST_CROSSINGS]
    out = {"lists": len(some),
           "crossings_of_the_first_rule": shares(some, "most_in_one_rule", "crossing"),
           "rules_that_carry_half": five(r["rules_in_half"] for r in some),
           "those_of_all_the_rules": shares(some, "rules_in_half", "rules")}
    if some and "loose_rules" in some[0]:
        out |= {"rules_with_a_wildcard_or_no_start": shares(reads, "loose_rules", "rules"),
                "crossings_with_such_a_rule": shares(some, "crossing_with_a_loose_rule",
                                                     "crossing")}
    return out


def by_files(reads: Sequence[Read]) -> dict[str, Any]:
    """`RE-b`, `RE-d` and `RE-g` where a pair exists only if a file meets both."""
    seen = [{**r, "crossing": r["crossing_met"], "pairs": r["crossing_met"] + r["nested_met"],
             "violated": r["violated_met"], "one_order": r["one_order_met"]}
            for r in reads if r["family"] == OWNERSHIP and not r["truncated"]]
    return {name: tally(seen, ROWS[name]) for name in ("RE-b", "RE-d", "RE-g")}


def other_counts(reads: Sequence[Read]) -> dict[str, Any]:
    """§2.5's other counts: the pattern's length, the longest network prefix."""
    other = [{**r, "violated": r["violated_by_other"],
              "right_by_counts": r.get("right_by_other")} for r in reads]
    return {name: tally(other, ROWS[name]) for name in ("RE-c", "RE-d", "RE-e")}


def beside_e(reads: Sequence[Read]) -> dict[str, Any]:
    row = ROWS["RE-e"]
    say = lambda has: tally(reads, row._replace(has=has))                # noqa: E731
    return {"counts_at_9_10": say(right_by("right_by_counts", F(9, 10))),
            "counts_at_99_100": say(right_by("right_by_counts", F(99, 100))),
            "containment": say(right_by("right_by_containment")),
            "a_rule_at_random": say(right_by("right_by_chance"))}


def beside_orders(reads: Sequence[Read]) -> dict[str, Any]:
    out = {}
    for name in ("RE-f", "RE-g"):
        row = ROWS[name]
        some = [r for r in reads if r["family"] == row.family and row.enters(r)]
        coins = [r["by_a_coin"] for r in some]
        out[name] = {
            "with_any_crossing": tally(reads, row._replace(enters=lambda r: r["crossing"] > 0)),
            "a_coin_would_settle": sum(coins), "of": len(some),
            "lists_a_coin_settles_half_the_time": sum(x >= 0.5 for x in coins),
            "pairs_of_actions_both_ways": shares(some, "both_ways", "action_pairs")}
    return out


def exceptions(reads: Sequence[Read]) -> dict[str, Any]:
    row, out = ROWS["RE-h"], {}
    for family in FAMILIES:
        some = [r for r in reads if r["family"] == family]
        out[family] = {
            "the_row": tally(some, row._replace(family=family)),
            "over_every_list": tally(some, row._replace(family=family, enters=lambda r: True)),
            "overruled_rules": sum(r["overruled"] for r in some),
            "dead_rules": sum(r["rules"] - r["live"] for r in some),
            "rules": sum(r["rules"] for r in some)}
    return out


def by_length(reads: Sequence[Read]) -> dict[str, Any]:
    out = {}
    for family in FAMILIES:
        some = sorted((r for r in reads if r["family"] == family), key=lambda r: r["rules"])
        if not some:
            continue
        middle = some[len(some) // 2]["rules"]
        out[family] = {f"under {middle} rules": the_rows(r for r in some if r["rules"] < middle),
                       f"{middle} rules or more": the_rows(r for r in some if r["rules"] >= middle)}
    return out


def readings(held: Sequence[Read], development: Sequence[Read], hidden: Sequence[Read]
             ) -> dict[str, Any]:
    of = {family: [r for r in held if r["family"] == family] for family in FAMILIES}
    walls = of[FIREWALL]
    return {
        "distributions": {k: distributions(v) for k, v in of.items()},
        "priorities": {k: priorities(v) for k, v in of.items()},
        "carriers": {k: carriers(v) for k, v in of.items()},
        "by_files": by_files(held),
        "other_counts": other_counts(held),
        "beside_RE-e": beside_e(held),
        "beside_RE-f_and_RE-g": beside_orders(held),
        "beside_RE-h": exceptions(held),
        "by_length": by_length(held),
        "without": {
            "the laboratory's": the_rows(r for r in walls if r["name"] not in plan.LABORATORY),
            "those with a chain left out": the_rows(r for r in walls if not r["left_out"]),
            "both": the_rows(r for r in walls
                             if r["name"] not in plan.LABORATORY and not r["left_out"])},
        "development": the_rows(development),
        "the_hidden_policy": list(hidden),
    }


# ---------------------------------------------------------------------------
# The second reading, and the record's table
# ---------------------------------------------------------------------------

def again(job: tuple[str, str]) -> tuple | None:
    """`plain.py`'s row of a held-out list, or None if it cannot read it."""
    from . import plain
    family, name = job
    try:
        if family == FIREWALL:
            return plain.wall_row(material.firewall_sources()[name].raw.decode("utf8", "replace"))
        o = material.owned(name)
        return plain.owned_row(o.text, o.files)
    except ValueError:
        return None


def read_twice(held: Sequence[Read], rows: dict[str, tuple | None]) -> dict[str, Any]:
    first = {r["name"]: shape.table_row(r) for r in held}
    return {"columns": list(plan.TABLE_COLUMNS), "lists": len(rows),
            "agree": sum(row == first[n] for n, row in rows.items()),
            "not_read_by_the_plain_version": sorted(n for n, row in rows.items() if row is None),
            "part": {n: {"the_rows_read": list(first[n]), "the_plain_version": list(row)}
                     for n, row in rows.items() if row is not None and row != first[n]}}


COLUMNS = ("name", "family", "rules", "live", "overruled", "nested", "crossing", "pairs",
           "violated", "crossing_violated", "violated_by_other", "one_order", "action_pairs",
           "both_ways", "by_a_coin", "most_in_one_rule", "rules_in_half", "loose_rules",
           "crossing_with_a_loose_rule", "files", "matched", "contested", "right_by_counts",
           "right_by_containment", "right_by_other", "right_by_chance", "nested_met",
           "crossing_met", "violated_met", "crossing_violated_met", "one_order_met", "truncated",
           "refused", "left_out")


def table(reads: Iterable[Read]) -> list[list[Any]]:
    return [[r.get(k) for k in COLUMNS] for r in sorted(reads, key=lambda r: (r["family"],
                                                                             r["name"]))]


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------

def forms(texts: bool) -> list[material.Abstract]:
    """Every list as numbers: from the texts, or as committed."""
    if not texts:
        return material.committed()
    with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
        spent = pool.map_async(material.development, list(plan.DEVELOPMENT), chunksize=1)
        held = pool.map(material.held_out, material.held_names(), chunksize=1)
        return sorted(held, key=lambda x: (x["family"], x["name"])) + spent.get()


def print_rows(rows: dict[str, Any]) -> None:
    for name, r in rows.items():
        v = r["value"]
        said = ("NOT ADJUDICATED" if r.get("unadjudicable") else
                ("holds" if r["holds"] else "REFUTED") + (", thin" if r["thin"] else ""))
        print(f"  {name}: {said}  {v['lists']} of {v['of']}, "
              f"{'—' if v['decimal'] is None else format(v['decimal'], '.4f')} against "
              f"{r['holds_at']} {r['line']['decimal']:g}")


def print_counts(counts: dict[str, Any]) -> None:
    for family in plan.SIZES:
        if family in counts:
            print(f"        {family}: " + ", ".join(f"{k.replace('_', ' ')} {v}"
                                                    for k, v in counts[family].items()))
    print(f"        the checks took {counts['seconds']} s")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    if not dry:
        gate = plan.refuse_unsigned("real_lists/score.py writes nothing")
    t0 = time.time()
    print("=" * 78)
    print("PLAN_REAL_LISTS.md — RULE LISTS PEOPLE KEEP, READ FOR HOW THEIR RULES MEET")
    print("=" * 78, flush=True)
    checks = gates.run_all(suite=True)
    gates.report(checks)
    print_counts(checks.counts)
    if not checks.blocking_pass:
        sys.exit("\nREFUSED: a blocking check failed; nothing was written.\n")
    if dry:
        print(f"\n  --dry-run: the checks ran and nothing was written ({time.time() - t0:.0f} s).")
        return 0

    t1, texts = time.time(), checks.g1["texts"]
    lists = forms(texts)
    env = environment(texts=texts, packets=plan.PACKETS, coin=plan.COIN_SEED,
                      tosses=plan.COIN_TOSSES)
    plan.OUT.mkdir(exist_ok=True)
    if texts:
        population, _ = material.population()
        plan.POPULATION_PATH.write_text(dumps({
            "_env": env, "plan": str(plan.PLAN),
            "what": "the lists the rows read, with what fixes each; their texts are other "
                    "people's and are not kept here",
            "columns": {"ownership": ["repository", "commit", "path", "blob",
                                      "sha256 of the list of files", "that list is cut short"],
                        "firewalls": ["source", "file, in diekmann/net-network at 0fb55c5",
                                      "sha256", "chains read"]},
            **population}) + "\n")
        plan.LISTS_PATH.write_bytes(material.packed(
            lists, _env=env, plan=str(plan.PLAN),
            what="each list as numbers, its winner first; a row of covers, within or crosses is "
                 "[upper rule, lower rule, how many in a row, ...]"))
        lists = material.committed()                   # the rows read what is committed
    t2 = time.time()
    reads = [shape.read(x) for x in lists]
    held = [r for r in reads if r["name"] not in plan.DEVELOPMENT]
    development = [r for r in reads if r["name"] in plan.DEVELOPMENT]
    want = plan.SIZES["ownership"]["lists"] + plan.SIZES["firewalls"]["lists"]
    if (len(held), len(development)) != (want, len(plan.DEVELOPMENT)):
        sys.exit(f"\nREFUSED: {len(held)} held-out lists and {len(development)} of drafting, not "
                 f"{want} and {len(plan.DEVELOPMENT)}; no score was written.\n")
    twice = None
    if texts:
        short = [(r["family"], r["name"]) for r in held if r["rules"] < plan.PLAIN_BELOW]
        with multiprocessing.get_context("spawn").Pool(gates.WORKERS) as pool:
            twice = read_twice(held, dict(zip([n for _, n in short],
                                              pool.map(again, short, chunksize=1))))
    rows = verdicts(held)
    print_rows(rows)
    hidden = [shape.read(material.hidden(s)) for s in ("space", "arrivals")]
    plan.SCORE_PATH.write_text(dumps({
        "_env": env,
        "what": "how the rules of 149 CODEOWNERS files and 35 firewalls meet, whether counting "
                "conditions keeps their order, and whether one order of the actions does",
        "plan": str(plan.PLAN),
        "gate": gate,
        "provenance": "PRE-REGISTERED: §0 signed before any statistic of a row had been read on a "
                      "held-out list",
        "surface": "the rules of each list, over all they could match; and, for RE-e, the files "
                   "each repository has. No row pools the two families",
        "gates": {"RE-g1": checks.g1, "RE-g2": checks.g2, "RE-g3": checks.g3, "RE-g4": checks.g4},
        "dry_run_counts": checks.counts,
        "lists_sha256": hashlib.sha256(plan.LISTS_PATH.read_bytes()).hexdigest(),
        "rows": rows | {"RE-i": {"adjudicates": False, "what": "the readings below"}},
        "readings": readings(held, development, hidden),
        "read_twice": twice,
        "columns": list(COLUMNS),
        "held_out": table(held),
        "development": table(development),
        "seconds": {"checks": round(t1 - t0, 1), "forms": round(t2 - t1, 1),
                    "all": round(time.time() - t0, 1), "workers": gates.WORKERS},
    }) + "\n")
    print(f"\n-> {plan.SCORE_PATH}\n  {describe()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
