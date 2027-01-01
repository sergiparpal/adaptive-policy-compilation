# Ownership lists that start from nothing, and what a free program writes — findings

Record opened on December 31, 2026, under [`PLAN_REAL_BIRTHS.md`](../PLAN_REAL_BIRTHS.md). §0
was signed on 2026-12-31, before any program but the empty list had run on a held-out list, in
a commit of its own: `fbdf573` on the branch of #407, which is `b7f9b47` on `main`.
- **Claude wrote that signature, and Sergi did not.** Sergi could not sign that day, and told
  Claude to do it in their place, as an exception for this plan alone. A note under the
  line says so. Hard rule 2 of `CLAUDE.md` stays as it is for every other plan.
- **The plan, its package, the signature, the stage's record, this one, the indexes and the banner
  that closes the plan** reached `main` in #407, merged by rebase on 2026-12-31 at Sergi's word.
  GitHub merged it when the first of the two runs of CI on its last head came out green, and the
  other came out green a minute later.
- **The rebase gave the branch's commits new hashes.** Each pair has the same subject, the same
  tree and the same `git patch-id --stable`: the drafts' `deca5de` and `546e9d5` are `3c3f20b` and
  `0137733`, the package's `6601c49` is `a060b27`, the stage's `a16abf0` is `5d5514d`, and those of
  the closing, `5e858fa` and `fe8352f`, are `cbb3a1f` and `cb215f9`. The record's `_env` names a
  commit of the branch, as it was when the record was written.

**Every hour here is UTC**, as the record keeps it. The machine's commits carry CET, an hour
ahead.

The stage's record, [`score.json`](score.json), names in its `_env` the commit it was written
from: `fbdf573`, the signature's.
- **Its code digest is `4f740612490e6aa7`, and `code_dirty` is false.** Rebuilt from git's trees on
  `main`, it is the same at every commit from the package's, `a060b27`, to #407's last, `cb215f9`.
- **`git_dirty` is true, for files that are not the repository's.** Empty placeholder files sat
  untracked in the repository's root, named `.bashrc`, `.gitconfig`, `.claude/` and the like. No
  module reads them, and no commit staged one.

**This record owns every figure in it**, those §0 and §1 of the plan give on the rehearsal and on
the lists as they were counted included.

**What it asked.** The tree's free programs had always been given a list. This plan took 164
repositories and played the first year after each wrote its `CODEOWNERS` file, one file of each
change at a time. Every program starts with no list at all. At half of the arrivals it gets
wrong, somebody says whose the file is, and it writes a rule.

**The stage ran on 2026-12-31 and adjudicated the eight signed rows. `BI-a`, `BI-b`, `BI-c`,
`BI-e`, `BI-f`, `BI-g` and `BI-h` hold. `BI-d` is refuted. None is thin. `BI-i` is reported.**
Zero API calls.

- **A program that costs nothing can be left to start from nothing.** `line`, which hands over
  the whole of the rule that had just failed, ends above the empty list on 159 of the 164
  (`BI-a` holds). On the median list it decides 0.877 of the arrivals right, for the empty
  list's 0.456.
- **It is worth 2.5 points over the rule anybody would write**, the file's own folder (`BI-b`
  holds), and 3.3 where somebody owns the file (`BI-c` holds).
- **Writing the whole list again at each notice adds nothing** (`BI-d` refuted). It comes out
  level, with a list of 25 rules where `line` ends with 66.
- **The list people wrote on the first day is worth 10.1 points in the first quarter** (`BI-e`
  holds), **and 0.8 in the last** (`BI-f` holds).
- **A proposer that never errs would still add 6.2 points to `line`** on the median list, for a
  line of five (`BI-g` holds). **The bet was its refutation, and it is lost.** On 70 of the 164
  it is five points or more above every free program (`BI-h` holds).

**What follows, by the plan's own terms.**
- **`BI-a` and `BI-b` hold, so `line` is the free control of any loop on such a list**, from the
  first arrival on.
- **`BI-e` and `BI-f` hold, so on the typical list a first list buys time, and not a better
  policy.** Two readings below narrow it: where the first list was long it is still worth 2.2
  points at the end, and on 78 of the 164 lists it is worth more than one.
- **`BI-g` holds, so the typical list leaves room.** The plan had said what a paid loop should do
  if it did not. Its room is over `line` alone. Over the best free program of each list, chosen
  after the fact, it is 4.6 points, under the line. **So a paid plan should set its bar at every
  free program**, and `BI-h` counts the lists where that leaves five.

**The drafter called six of the eight verdicts, and lost the bet.** §0 expected `BI-g` and `BI-h`
to be refuted.

> **PROVENANCE: PRE-REGISTERED, WITH THE ROWS SET ON A DEVELOPMENT SET.** `BI-a` to `BI-h` were
> signed before any of their figures existed. **`BI-i` is reported, not adjudicated.**
> - **The drafter had read every program on 54 births that closed plans had spent**, and set the
>   rows on the 29 of them with four owners or more. `shortest` was built there. So a hold says
>   that a reading carries to new lists. The scoreboard marks the thread so.
> - **The readings chosen after the verdicts say so where they stand.** They read the runs the
>   stage committed, and move no verdict.
>
> **WHAT WAS SEEN BEFORE THE STAGE** is in §0, and its figures are below, in *What was seen before
> the signature*. Between the signature and the stage nothing ran but the commit hook's suite.

**Each figure names its surface.**
- **Over the arrivals**: up to 2,000 changes of a list's first year, one file each, decided as they
  come by the list the program holds then. Every row is read there.
- **Over the files**: the paths of the repository a year after the birth, decided by each program's
  last list. Only one reading of `BI-i` is.
- **Neither chains with the corpus, the space or the traffic** of the rest of this repository.

**The words** are the plan's.
- **An owner** is the whole set of names a line gives. **Nobody** is one too, where no line matches
  a file or the line names none.
- **The birth** is the commit that gave the main branch its first list with a rule, and **the first
  year** is the 365 days after it.
- **A list's value**, for a program less another, is the median over three draws of the channel of
  the difference between their shares decided right.
- **A quarter** is a fourth of a list's arrivals, in order, and not three months.
- **The programs that start from nothing**: `untouched` gives every file to nobody. `table` gives
  the owner the file alone, and `folder` its own folder. `told` is `PLAN_EDIT.md`'s edit carried to
  paths, and `checked` the same with `PLAN_DRIFT.md`'s log and window. `climbs` takes the folder
  above the file that the log favours most. **`line`** hands over the whole of the rule that had
  just failed, or does as `climbs`. **`shortest`** writes at each notice the cheapest list that fits
  the last 500 arrivals. Those from `table` to `shortest` are **the seven free programs**.
- **`reference`** is told the whole region of the line in force. **`asks`** is `line`, and also asks
  wherever none of its rules holds the file.
- **The programs that start from the list as it was born**: `born` leaves it alone, and `given` does
  as `line`.

**A verdict is *thin*** when leaving out one list would turn it.

---

## What was run

**The stage**, `PYTHONHASHSEED=0 python3 -m real_births.score`, on 2026-12-31 from `fbdf573`,
`b7f9b47` on `main`, by the agent, detached from its harness.
- **It ran from 18:12 to 19:44**, through one launch: 5,508.3 seconds, 172.6 of them the checks,
  154.1 the twelve programs on the held-out lists, three draws each, and nearly all the rest the
  second playing, on eight processes. The second version of `shortest` writes the cheapest list
  from its definition at every notice, and that is slow.
- **It wrote** the population, the runs and the record, committed alone as `a16abf0`,
  `5d5514d` on `main`.
- **A recount** of the eight rows from the committed runs, which shares no code with the package,
  gives the same values, verdicts and labels. It is not committed.

**The blocking checks passed again before a program ran on a held-out list.**
- **`BI-g1`, the material.** The suite is green: 5,883 tests, 6 skipped. The 190 held-out histories
  and the 54 rehearsed births have §7's digests, and §1's counts came back.
- **`BI-g2`, the programs.** 349 runs of the 54 rehearsed births, played by two versions that share
  no code, and no arrival parted. The two made-up lists gave their known answers in both.
- **`BI-g3`, the rehearsal.** §0's two tables came back, and the 1,944 runs have §7's digest.
- **`BI-g4`.** One signature line, filled in.

**The held-out lists were played twice in the first draw.** The second versions of `line`, `given`,
`shortest` and `asks` decided every arrival alike on all 176 lists. The other two draws, and the
other programs, were played once.

**176 lists were played, and the rows read 164.** The other 12 have fewer than four owners among
the right ones of their arrivals, and one reading below lets them in.

---

## The eight rows

| row | statistic, over the arrivals | line | value | share or median | in the rehearsal | §0's middle nine tenths, the rehearsal drawn again | verdict |
|---|---|---|---|---|---|---|---|
| `BI-a` | lists where `line` ends above `untouched` | ≥ 9/10 | **159** of 164 | **0.9695** | 28 of 29 | 0.896 to 1.000 | **holds** |
| `BI-b` | `line` less `folder`, median list | ≥ 0.01 | 164 lists | **0.0249** | +0.0309 | +0.015 to +0.052 | **holds** |
| `BI-c` | the same, over the arrivals somebody owns | ≥ 0.01 | 164 lists | **0.0331** | +0.0270 | +0.013 to +0.069 | **holds** |
| `BI-d` | `shortest` less `line`, median list | ≥ 0.01 | 164 lists | **−0.0013** | +0.0015 | −0.006 to +0.008 | **refuted** |
| `BI-e` | first quarter: `given` less `line`, median list | ≥ 0.05 | 164 lists | **0.1012** | +0.0640 | +0.018 to +0.116 | **holds** |
| `BI-f` | last quarter: `given` less `line`, median list | ≤ 0.01 | 164 lists | **0.0080** | +0.0040 | +0.000 to +0.026 | **holds** |
| `BI-g` (the bet was its refutation) | `reference` less `line`, median list | ≥ 0.05 | 164 lists | **0.0624** | +0.0491 | +0.021 to +0.090 | **holds** |
| `BI-h` | lists where `reference` is 0.05 or more above each of the seven free programs | ≥ 1/3 | **70** of 164 | **0.4268** | 8 of 29 | 0.128 to 0.433 | **holds** |

`BI-i` is reported, and everything below that is not in the table is its.

- **`BI-f` is the one near its line**, by two thousandths. No list left out turns it, so it is not
  thin by §0's words.
- **Each draw of the channel alone gives the same eight verdicts** (read after the verdicts).

How the lists spread on each row (read after the verdicts but for the medians):

| row | least | quartiles | most | lists above zero | lists on the band's side of the line |
|---|---|---|---|---|---|
| `BI-a`, `line` less `untouched` | −0.1377 | 0.175 · 0.373 · 0.775 | 0.9795 | 159 | 159 |
| `BI-b`, `line` less `folder` | −0.0870 | 0.001 · 0.025 · 0.061 | 0.4495 | 124 | 104 |
| `BI-c`, the same, somebody's | −0.3889 | −0.002 · 0.033 · 0.078 | 0.4495 | 116 | 105 |
| `BI-d`, `shortest` less `line` | −0.2007 | −0.041 · −0.001 · 0.022 | 0.2853 | 77 | 60 |
| `BI-e`, `given` less `line`, first quarter | −0.0800 | 0.025 · 0.101 · 0.184 | 0.6981 | 155 | 103 |
| `BI-f`, the same, last quarter | −0.0960 | 0.000 · 0.008 · 0.030 | 0.3273 | 102 | 86 |
| `BI-g`, `reference` less `line` | −0.0195 | 0.030 · 0.062 · 0.107 | 0.3155 | 160 | 100 |
| `BI-h`, `reference` less the free program it is least above | −0.0368 | 0.021 · 0.046 · 0.077 | 0.2690 | 156 | 70 |

- **No median here speaks for all the lists.** Between 60 and 105 of the 164 stand on the band's side
  of each line that a median is read against. On 78 the first list is worth more than a point in the
  last quarter, and on 64 `reference` adds under five points to `line`.
- **`BI-g` counts 100 lists and `BI-h` 70.** On the other 30 some free program that is not `line`
  comes within five points of the `reference`.

### What the verdicts say

- **`BI-a` asks only whether a list is better than none, and it is an easy line.** Six of the seven
  free programs meet it, `table`, which writes down one file at a time, on 162 of the 164. `told`
  does not, on 140. What `line` earns over `table` is 20.0 points on the median list (read after the
  verdicts).
- **`BI-b` reads the climbing, the memory and the handing over together.** `climbs`, which does all
  but hand over, is 1.3 points above the folder, and `line` 1.4 above `climbs` (the last read after
  the verdicts).
- **`BI-d` refuted does not say that `shortest` is worse.** It is ahead on 77 lists and behind on 85.
  It is ahead by 1.9 points in the first quarter, and level or a little behind from there on.
- **`BI-e` and `BI-f` do not say that the first list was free.** Somebody wrote it, and nothing here
  prices that.
- **`BI-g` is no ceiling, and no model's.** A proposer that knew the repository could write what
  nobody had reported yet. In `PLAN_REAL_MODEL.md` a model got nothing that a program did not.

---

## The readings of `BI-i`

### Every program

Over the arrivals of the 164, but for the last two columns, which read the last list over the
repository's files. Medians, and the lists that end above, level with and below the empty list:

| program | decided right | where somebody owns | first quarter | second | third | fourth | above · level · below | notices | rules at the end | files alike |
|---|---|---|---|---|---|---|---|---|---|---|
| `untouched` | 0.4556 | 0.0000 | 0.4563 | 0.4944 | 0.4186 | 0.3709 | — | 0 | 0 | 0.2850 |
| `table` | 0.6368 | 0.2989 | 0.5857 | 0.6673 | 0.6556 | 0.6390 | 162 · 1 · 1 | 203 | 203 | 0.3452 |
| `folder` | 0.8448 | 0.7414 | 0.7941 | 0.8630 | 0.8782 | 0.8706 | 151 · 0 · 13 | 87.5 | 87.5 | 0.8510 |
| `told` | 0.8100 | 0.7178 | 0.7646 | 0.8260 | 0.8352 | 0.8480 | 140 · 0 · 24 | 116.5 | 116.5 | 0.7642 |
| `checked` | 0.8324 | 0.6204 | 0.8130 | 0.8349 | 0.8519 | 0.8470 | 158 · 1 · 5 | 97 | 97 | 0.8075 |
| `climbs` | 0.8540 | 0.7615 | 0.8126 | 0.8698 | 0.8820 | 0.8790 | 152 · 1 · 11 | 86.5 | 86.5 | 0.8478 |
| `line` | 0.8772 | 0.7782 | 0.8239 | 0.9064 | 0.9089 | 0.9120 | 159 · 0 · 5 | 66 | 66 | 0.8935 |
| `shortest` | 0.8770 | 0.7377 | 0.8617 | 0.9061 | 0.9024 | 0.8990 | 162 · 0 · 2 | 79 | 25 | 0.8758 |
| `reference` | 0.9487 | 0.8889 | 0.9180 | 0.9670 | 0.9700 | 0.9700 | 164 · 0 · 0 | 29 | 29 | 0.9687 |
| `born` | 0.7398 | 0.3687 | 0.8949 | 0.7590 | 0.7515 | 0.6470 | 144 · 5 · 15 | 0 | 13 | 0.6347 |
| `given` | 0.9342 | 0.8707 | 0.9685 | 0.9470 | 0.9450 | 0.9321 | 163 · 0 · 1 | 41 | 60 | 0.9327 |
| `asks` | 0.8770 | 0.8053 | 0.8400 | 0.9153 | 0.9127 | 0.9160 | 159 · 0 · 5 | 68 | 68 | 0.9087 |

- **`line` learns most of what it learns in the first quarter.** From the second on its share hardly
  moves.
- **People had 33.5 rules by the end of the year**, on the median list. `shortest` ends with fewer
  than they did on 123 of the 164, and `line` on 37 (the counts read after the verdicts).
- **Over the files `line` ends above the empty list on 153, level on 1 and below on 10** (read after
  the verdicts).

### How the differences move over the year

The median over the lists of each difference, by quarter (read after the verdicts but for `line`
less `born` and the cells the rows read):

| | first | second | third | fourth |
|---|---|---|---|---|
| `given` less `line` | 0.1012 | 0.0210 | 0.0120 | 0.0080 |
| `line` less `born` | −0.0241 | 0.1009 | 0.1400 | 0.2260 |
| `line` less `folder` | 0.0100 | 0.0180 | 0.0280 | 0.0328 |
| `shortest` less `line` | 0.0193 | 0.0000 | −0.0030 | −0.0036 |
| `reference` less `line` | 0.0800 | 0.0549 | 0.0556 | 0.0497 |

- **What people wrote on the first day and left alone is passed by a program that started with
  nothing.** Over the whole year `line` is 11.8 points above `born` on the median list, above on 118,
  level on 1 and below on 45. By twentieths of the arrivals the two are level in the third and
  fourth, and `line` is ahead from the fifth on.
- **The room above `line` does not close.** From the second quarter on it stays at about five points.

### Where the first list is still worth something at the end

`given` less `line`, by how long the list was when it was born (read after the verdicts):

| rules at the birth | lists | first quarter | second | third | fourth | lists with more than a point in the fourth |
|---|---|---|---|---|---|---|
| fewer than 13 | 78 | 0.0371 | 0.0020 | 0.0000 | 0.0000 | 22 |
| 13 or more | 86 | 0.1671 | 0.0456 | 0.0328 | 0.0220 | 56 |

- **`BI-f` holds on the typical list because half of the first lists were short.** Where people wrote
  13 rules or more, a year of notices does not give all of it back.

### Which lists have the room

The rows' statistics on parts of the 164 (read after the verdicts, and no verdict is read here):

| lists | `BI-a` | `BI-b` | `BI-d` | `BI-e` | `BI-f` | `BI-g` | `BI-h` |
|---|---|---|---|---|---|---|---|
| nobody owns under 0.456 of the arrivals (82) | 82 of 82 | 0.0362 | −0.0100 | 0.1340 | 0.0096 | 0.0973 | 49 of 82 |
| 0.456 or more (82) | 77 of 82 | 0.0216 | −0.0003 | 0.0556 | 0.0071 | 0.0483 | 21 of 82 |
| the list changed fewer than 10 times (78) | 75 of 78 | 0.0177 | 0.0008 | 0.1172 | 0.0128 | 0.0451 | 21 of 78 |
| 10 times or more (86) | 84 of 86 | 0.0328 | −0.0110 | 0.0520 | 0.0040 | 0.0825 | 49 of 86 |
| fewer than 15 owners (78) | 75 of 78 | 0.0228 | 0.0010 | 0.1092 | 0.0102 | 0.0451 | 23 of 78 |
| 15 or more (86) | 84 of 86 | 0.0272 | −0.0092 | 0.0877 | 0.0050 | 0.0846 | 47 of 86 |

- **The room is where somebody owns most of the files, where the list changes often and where there
  are many owners.** On the other half of each cut the bet would have been won.
- **This does not explain why the rehearsal missed it.** The rehearsed births had fewer changes to
  their lists, 5 for 10 on the median, and fewer owners, 8 for 15, and none of them had a whole
  year. But among them the room went the other way: 8.1 points on the 18 that changed fewer than ten times, and 3.0 on the 11 others.

### What §0's arithmetic was worth

§0 drew the rehearsal again in three ways, and printed the range of one. The middle nine tenths of
each, beside what came out (the first and the last read after the verdicts):

| row | what came out | as drawn | the rehearsal drawn again | matched on how much nobody owns |
|---|---|---|---|---|
| `BI-a` | 0.9695 | 0.939 to 0.988 | 0.896 to 1.000 | **0.976 to 1.000** |
| `BI-b` | 0.0249 | **0.027 to 0.031** | 0.015 to 0.052 | **0.031 to 0.031** |
| `BI-c` | 0.0331 | **0.018 to 0.033** | 0.013 to 0.069 | 0.033 to 0.062 |
| `BI-d` | −0.0013 | **0.000 to 0.002** | −0.006 to 0.008 | **0.001 to 0.002** |
| `BI-e` | 0.1012 | **0.050 to 0.074** | 0.018 to 0.116 | **0.058 to 0.072** |
| `BI-f` | 0.0080 | 0.000 to 0.016 | 0.000 to 0.026 | **0.000 to 0.007** |
| `BI-g` | 0.0624 | 0.030 to 0.081 | 0.021 to 0.090 | **0.030 to 0.040** |
| `BI-h` | 0.4268 | **0.220 to 0.329** | 0.128 to 0.433 | **0.232 to 0.335** |

- **In bold, the ranges that missed**: 5 of 8 as drawn, none with the rehearsal drawn again, and 7 of
  8 matched. `BI-c`'s, as drawn, stops at 0.0327.
- **All three put the bet above even**, and by very different odds: 67 chances in 100 as drawn, 99
  matched, and 56 with the rehearsal drawn again. §0 had said that the last was the one to read.
  Read so, the bet was close to a coin.

### The rows on other lists

No verdict is read here:

| row | as signed | with the 12 small lists | on the 61 no closed plan had read | on the 48 whose organisation none had met | where somebody owns the file (after the verdicts) |
|---|---|---|---|---|---|
| `BI-a` | 159 of 164 | 171 of 176 | 58 of 61 | 47 of 48 | 164 of 164 |
| `BI-b` | 0.0249 | 0.0231 | 0.0325 | 0.0316 | 0.0331 |
| `BI-c` | 0.0331 | 0.0325 | 0.0451 | 0.0448 | 0.0331 |
| `BI-d` | −0.0013 | −0.0013 | −0.0076 | −0.0083 | −0.0205 |
| `BI-e` | 0.1012 | 0.0890 | 0.0875 | 0.1046 | 0.1966 |
| `BI-f` | 0.0080 | 0.0061 | 0.0094 | 0.0115 | 0.0116 |
| `BI-g` | 0.0624 | 0.0591 | 0.0663 | 0.0660 | 0.1022 |
| `BI-h` | 70 of 164 | 72 of 176 | 25 of 61 | 20 of 48 | 92 of 164 |

- **Only `BI-f` changes sides anywhere**, on the 48 lists of organisations no plan had met and where
  somebody owns the file, by under two thousandths each time.
- **The repositories the closed plans had met do not carry the rows.** Without them every row keeps
  its side.
- **By the year of the birth**, in [`score.json`](score.json), `BI-a` holds in each of the nine years,
  and `BI-g` is under its line in two, 2018 and 2021. No row moves steadily with the year.

### The rows for the other free programs

| program | `BI-a`'s count | `BI-b`: it less `folder` | `BI-g`: `reference` less it | lists where it is the best of the seven |
|---|---|---|---|---|
| `table` | 162 of 164 | −0.1817 | 0.2950 | 5 |
| `folder` | 151 of 164 | — | 0.0938 | 26 |
| `told` | 140 of 164 | −0.0345 | 0.1355 | 5 |
| `checked` | 158 of 164 | −0.0241 | 0.1029 | 8 |
| `climbs` | 152 of 164 | 0.0126 | 0.0817 | 23 |
| `line` | 159 of 164 | 0.0249 | 0.0624 | 53 |
| `shortest` | 162 of 164 | 0.0215 | 0.0658 | 44 |
| the best of each list, after the fact | — | — | 0.0460 | — |

- **`line` and `shortest` are the best on 97 of the 164 between them.** Which of the two a list wants
  is not known beforehand.
- **`checked` is not the one to run here.** The edit the tree had been improving is 2.4 points below
  the plain folder, as `OW-c` had found on lists that were already there.

### What each notice buys

All the arrivals of the 164 together, 228,941, the mean of the three draws (read after the verdicts):

| program | wrong in all | put right | turned wrong | notices heard | net put right, a notice |
|---|---|---|---|---|---|
| `untouched` | 130,785 | — | — | — | — |
| `table` | 86,365 | 44,948 | 528 | 43,076 | 1.03 |
| `folder` | 40,272 | 96,740 | 6,227 | 20,089 | 4.51 |
| `told` | 47,795 | 96,416 | 13,426 | 23,820 | 3.48 |
| `checked` | 47,814 | 86,363 | 3,392 | 23,779 | 3.49 |
| `climbs` | 37,807 | 100,522 | 7,545 | 18,875 | 4.93 |
| `line` | 31,258 | 103,480 | 3,953 | 15,619 | 6.37 |
| `shortest` | 33,131 | 100,093 | 2,439 | 16,489 | 5.92 |
| `reference` | 13,412 | 117,572 | 199 | 6,698 | 17.52 |
| `born` | 87,408 | 51,064 | 7,687 | — | — |
| `given` | 20,380 | 112,453 | 2,048 | 10,179 | 10.85 |
| `asks` | 30,776 | 104,867 | 4,858 | 16,306 | 6.13 |

- **`line` breaks about half of what `climbs` breaks, and puts more right**, on fewer notices.
- **It leaves about a quarter of the wrong arrivals**, 31,258 of 130,785, and `reference` a tenth.

**What came of `line`'s notices**, over the three draws: 23,192 handed over the rule that had failed,
and 23,665 did as `climbs`. `given` handed over 16,128 and climbed at 14,409.

### Where a program does harm

The lists where each ends below the empty one, by how much at the median and at most, and the
arrivals that nobody owns and it gave to somebody there, over the three draws:

| program | lists below | at the median | at most | turned wrong there | put right there | nobody's share of those lists, median |
|---|---|---|---|---|---|---|
| `table` | 1 | −0.0025 | −0.0025 | 18 | 0 | 0.9965 |
| `folder` | 13 | −0.0311 | −0.1818 | 5,342 | 2,673 | 0.9304 |
| `told` | 24 | −0.0428 | −0.1187 | 13,462 | 8,260 | 0.8395 |
| `checked` | 5 | −0.0200 | −0.0968 | 2,425 | 2,035 | 0.8280 |
| `climbs` | 11 | −0.0395 | −0.1190 | 6,367 | 4,294 | 0.8430 |
| `line` | 5 | −0.0035 | −0.1377 | 1,347 | 1,105 | 0.9547 |
| `shortest` | 2 | −0.0013 | −0.0020 | 27 | 12 | 0.9955 |
| `reference` | 0 | — | — | 0 | 0 | — |
| `born` | 15 | −0.0495 | −0.5355 | 17,334 | 4,668 | 0.6605 |
| `given` | 1 | −0.0135 | −0.0135 | 98 | 18 | 0.9965 |
| `asks` | 5 | −0.0034 | −0.1377 | 2,066 | 1,210 | 0.9429 |

The five lists where `line` does. The gains are over the arrivals (read after the verdicts):

| list | nobody's | `folder` | `climbs` | `line` | `shortest` | `given` | `reference` |
|---|---|---|---|---|---|---|---|
| `elastic/elasticsearch` | 0.9945 | −0.0015 | 0.0000 | −0.0005 | −0.0005 | 0.0025 | 0.0005 |
| `home-assistant/home-assistant.io` | 0.5365 | −0.1818 | −0.0657 | −0.1377 | 0.1476 | 0.3240 | 0.1755 |
| `python/cpython` | 0.7925 | −0.0060 | −0.0530 | −0.0035 | 0.1035 | 0.0685 | 0.1780 |
| `symfony/symfony` | 0.9547 | −0.0227 | −0.0957 | −0.0042 | 0.0034 | 0.0260 | 0.0294 |
| `tensorflow/tensorflow` | 0.9965 | −0.0025 | −0.0080 | −0.0010 | −0.0020 | −0.0135 | 0.0015 |

- **On four of the five it loses less than half a point**, and nobody owns nearly eight arrivals in
  ten there, or more. The fifth is `home-assistant/home-assistant.io`, where it loses 13.8 points and `shortest`
  gains 14.8.
- **Writing the list again is the safer of the two.** `shortest` ends below on 2 lists, by a fifth of
  a point at most.
- **The first list can do harm too, left alone**: `born` ends below the empty list on 15.

### When the room is there

`reference` less `line`, on the 70 lists `BI-h` counts and on the other 94:

| lists | median | above · level · below | where somebody owns | first quarter | second | third | fourth |
|---|---|---|---|---|---|---|---|
| the 70 | 0.1087 | 70 · 0 · 0 | 0.1302 | 0.1569 | 0.1071 | 0.1079 | 0.0880 |
| the 94 | 0.0373 | 90 · 1 · 3 | 0.0658 | 0.0350 | 0.0305 | 0.0220 | 0.0216 |

- **On the 70 it is there all year**, and most of all at the start, where every program is learning.
- **They are told apart by the whole year.** Whether the first notices say which they are was not
  looked at. **[NOTE 2027-01-01]** It has been since, POST-RUN, in *Whether the lists with room can
  be told early*, below.
- **On 25 of the 164 it is ten points or more** (read after the verdicts).

### What asking at an impasse adds

- **On the median list nothing**: `asks` is level with `line` on 72 lists, above on 70 and below on
  22, and the median difference is 0.0000. It asks once.
- **`line`'s first rule is often the whole tree.** From then on no file is without a rule. On 89 lists
  `asks` asked once in the median draw, on 6 between two and ten times, and on 69 more often, on 19 of
  them over a thousand times (the counts read after the verdicts).
- **On those 69 it is above on 53 and below on 8, by 0.65 points at the median**, and it pays dearly:
  44,310 questions a draw over the 164, for 482 fewer wrong arrivals (both read after the verdicts).

### The last list, over the repository's files

The last two columns of *Every program*. Beside them:

- **`line`'s last list says the same as the people's of 0.894 of the files** on the median list, and
  `shortest`'s of 0.876 with 25 rules.
- **`given` ends level with `line` or a little above**: 0.4 points at the median, above on 107, level
  on 25 and below on 32 (read after the verdicts).

---

## What was seen before the signature

§0 and §1 gave these figures. They are kept here because no record owned them.

**How the lists were chosen**: 2,342 public repositories of 3,000 stars or more with a `CODEOWNERS` on
2026-12-30; 1,694 whose file was first added before 2025-12-30; 271 where it weighed 1,000 bytes a year
later; 263 with 200 commits in that year; 255 without the rehearsed births and the development
repositories; 221 taking the most starred of each organisation; 220 whose birth and year could be
followed; 190 where no closed plan had played any part of that year; 178 with 200 arrivals; 176 with
1,000 bytes at the end of the year on the main branch; and 164 with four owners or more. **83 more,
born since 2025-12-30, were counted and not read.**

| quartiles over the 164 | |
|---|---|
| arrivals nobody owns | 0.002, 0.456, 0.700 |
| arrivals | 756, 1,640.5, 2,000 |
| rules at the birth | 5, 13, 27 |
| rules a year later | 23, 33.5, 52 |
| changes to the list in the year | 4, 10, 19 |
| owners among the arrivals | 9, 15, 22 |
| files a year later | 1,752, 3,305, 9,058.5 |

They have 228,941 arrivals, nobody owns 98,156 of them, and 75 of the lists have the full 2,000. They
were born in 2017 (25), 2018 (16), 2019 (23), 2020 (23), 2021 (21), 2022 (19), 2023 (24), 2024 (10)
and 2025 (3).

**The rehearsal**: every program on 54 births that closed plans had spent, of which 29 have four
owners or more. Medians over the 29, over the arrivals but for the last column:

| program | decided right | where somebody owns | first quarter | second | third | fourth | above · level · below | notices | rules at the end | files alike |
|---|---|---|---|---|---|---|---|---|---|---|
| `untouched` | 0.1255 | 0.0000 | 0.1080 | 0.0080 | 0.1240 | 0.0060 | — | 0 | 0 | 0.0078 |
| `table` | 0.4571 | 0.2114 | 0.3440 | 0.4773 | 0.5124 | 0.5706 | 28 · 0 · 1 | 159 | 159 | 0.1096 |
| `folder` | 0.8859 | 0.7545 | 0.7580 | 0.8900 | 0.9100 | 0.9098 | 25 · 0 · 4 | 76 | 76 | 0.8815 |
| `told` | 0.8189 | 0.7823 | 0.7108 | 0.8800 | 0.9071 | 0.8808 | 23 · 0 · 6 | 73 | 73 | 0.8730 |
| `checked` | 0.8320 | 0.6766 | 0.7636 | 0.9042 | 0.8900 | 0.9120 | 26 · 1 · 2 | 60 | 60 | 0.8741 |
| `climbs` | 0.8565 | 0.7856 | 0.7980 | 0.9020 | 0.9464 | 0.9401 | 26 · 1 · 2 | 60 | 60 | 0.9183 |
| `line` | 0.9035 | 0.7892 | 0.8840 | 0.9380 | 0.9571 | 0.9403 | 28 · 0 · 1 | 46 | 46 | 0.9265 |
| `shortest` | 0.8845 | 0.7756 | 0.8571 | 0.9321 | 0.9540 | 0.9581 | 29 · 0 · 0 | 39 | 13 | 0.9307 |
| `reference` | 0.9668 | 0.8958 | 0.9398 | 0.9740 | 0.9829 | 0.9829 | 29 · 0 · 0 | 16 | 16 | 0.9760 |
| `born` | 0.9025 | 0.6159 | 0.9680 | 0.9500 | 0.8980 | 0.9080 | 20 · 3 · 6 | 0 | 8 | 0.8723 |
| `given` | 0.9630 | 0.9431 | 0.9680 | 0.9800 | 0.9773 | 0.9720 | 28 · 0 · 1 | 24 | 41 | 0.9760 |
| `asks` | 0.9220 | 0.8040 | 0.8678 | 0.9571 | 0.9620 | 0.9464 | 28 · 0 · 1 | 45 | 45 | 0.9152 |

- **The rows, there**, are in the table of the eight rows above. With the 25 small births in, they
  were 50 of 54, 0.0165, 0.0181, 0.0008, 0.0306, 0.0010, 0.0200 and 9 of 54.
- **§0's arithmetic** gave each row its chance of holding, as drawn, with the rehearsal drawn again,
  and matched: `BI-a` 1.00, 0.94 and 1.00; `BI-b` 1.00, 0.99 and 1.00; `BI-c` 1.00, 0.98 and 1.00;
  `BI-d` 0.00, 0.03 and 0.00; `BI-e` 0.99, 0.81 and 1.00; `BI-f` 0.90, 0.71 and 0.99; `BI-g` 0.33,
  0.44 and 0.01; `BI-h` 0.05, 0.26 and 0.05.
- **Its other readings are in [`score.json`](score.json)**, beside the held-out lists'.

---

## What this does not settle

The plan's §11 declared the first six before it ran, and nothing here moves them. The other six came
with the record.

1. **Whether a model would get any of the room.** That needs calls, a plan and the reserve.
2. **How to tell early the lists that leave room.** `PLAN_REAL_DRIFT.md`'s reading did it for lists
   that were already there.
   **[NOTE 2027-01-01]** Read POST-RUN: the first notices say something of it, and not enough to
   choose by alone. See *Whether the lists with room can be told early*, below.
3. **What the first list cost whoever wrote it**, and so whether it is worth writing.
4. **What a reviewer who errs would do to a list that starts from nothing.** Here every notice is
   right.
5. **Whether the loop's question has the same answer in the invented domain.** There a case is a row
   of attributes, and nothing nests for free.
6. **What a young list does today.** These births are of 2017 to 2025.
7. **Why the rehearsal missed the room.** The cuts above say where it is, and among the rehearsed
   births one of them pointed the other way.
8. **Which of `line` and `shortest` a list wants**, and whether one program could do both: start by
   writing the list again, and hand over afterwards.
9. **Whether `line`'s two numbers are the right ones from nothing.** They were chosen on lists that
   were already there.
10. **Lists that were given up.** Every one here still stands, in a repository with 3,000 stars or
    more, and reached 1,000 bytes within a year.
11. **Whether the list in force was right.** Lists lag, and a program is right here when it agrees
    with the list of that day.
12. **Whether two people would write these programs alike.** The two versions share no code, and one
    hand wrote both.

---

## Whether the lists with room can be told early — POST-RUN

**Opened at Sergi's word on 2027-01-01, after the record above.** Item 2 of its *What this does not
settle* was free on the runs. This reading answers it. It spends nothing, moves no signed row and is
no calibration event.

**The first notices say something, and less than they seemed to.** With no flag, 52 of the 110 lists
read here have five points of room over every free program in the rest of the year. Of the 64 lists
the flag takes, 38 do. Of the 46 it leaves, 14 do too, and the expectation was nine at most. Seven of
the ten clauses hold, the bet among them, and three fail, all on the lists the flag leaves.

**What was run.** `PYTHONHASHSEED=0 python3 -m real_births.early`, on 2027-01-01, from `ec71383`
with its code clean, on the branch of #409. On `main` that commit is `79e1161`.
- **`ec71383` carries the reading and its expectation**, committed before what any of the 110 lists
  had heard by any moment, or its room after one, was read. The record was committed alone after it,
  as `b13b178`, which is `171456f` on `main`.
- **The reading, its record and this section** reached `main` in #409, merged by rebase on 2027-01-01
  at Sergi's word. GitHub's auto-merge merged it on the first green `ci-complete`, and the other
  run, on the same head, ended green two minutes later. Each pair of commits has the same subject,
  the same tree and the same `git patch-id --stable`: the write-up's `5b04b85` is `065b97e`.
- **The lists** are the 164 the rows read. **A third of them, 54 drawn by name, was the development
  set**: the measures, the flag and the lines of the ten clauses were looked for there. **The clauses
  read the other 110.** The 29 births the plan had rehearsed on were a second look, and no clause was
  written on them.
- **The record is [`early.json`](early.json).** Its four gates passed:
  - every history is the one `population.json` fixes, and gives back the counts of the runs;
  - the channel and the decisions give back every run's notices;
  - over the whole year the room is `BI-h`'s value, and over `line` alone `BI-g`'s, list by list;
  - the draw gives the same 54 names.
- **`git_dirty` is true** for the sandbox's placeholders. `code_dirty` is false, and the code digest
  is `f25905a0ca3bd6c9`. Rebuilt from git's trees, it is the same at each of #409's three commits on
  `main`, the last of them `065b97e`.
- **A second count, which shares no code with it**, gives every clause again, and the notices and the
  room of each of the 164 lists. It is not committed.

### How it is read

- **The room** of a list is `BI-h`'s, over the arrivals after a moment: what `reference` decides
  right less what each of the seven free programs does, and the least of the seven. A list **has
  room** where that is five points or more.
- **What is heard** is counted on `line`'s own run. A **repeat** is a notice whose right owner an
  earlier notice had already named. Repeats are counted as a share of the arrivals so far, doubled,
  since half of the wrong ones are reported, and the median over the draws is taken.
- **The flag** takes a list whose repeats put `line`'s errors at one arrival in ten or more by the
  end of its first quarter.
- **The order** a signal gives is the share of the pairs, one list with room and one without, in
  which the one with room has the higher signal. One half is chance.
- **The lists have four owners or more**, which is known at the end of the year. A deployment would
  not know it. With the 12 smaller ones in, the flag takes 65 and 38 of them have room, and 16 of the
  57 it leaves do.

### The clauses

| clause | what it says | line | the 54 | the 29 births | the 110 | |
|---|---|---|---|---|---|---|
| `Q1` | the repeats order the lists | at least 2/3 | 0.739 | 0.703 | 0.678 | holds |
| `Q2` | the closed reading's flag takes nearly every list | at least 3/4 | 46 of 54 | 24 of 29 | 97 of 110 | holds |
| `Q3` | few of the lists it leaves have room | at most 1/5 | 2 of 23 | 1 of 14 | 14 of 46 | **fails** |
| `Q4` | it finds most of the lists with room | at least 3/4 | 14 of 16 | 5 of 6 | 38 of 52 | **fails** |
| `Q5` | the lists it takes have room (**the bet**) | at least 1/2 | 14 of 31 | 5 of 15 | 38 of 64 | holds |
| `Q6` | by half the year the order is little better | at most 1/20 more | 0.004 less | 0.108 less | 0.033 more | holds |
| `Q7` | few of those left at an eighth have room | at most 1/5 | 1 of 22 | 4 of 14 | 15 of 43 | **fails** |
| `Q8` | the truth of that quarter orders them little better | at most 1/10 more | 0.065 more | 0.014 less | 0.025 more | holds |
| `Q9` | the length of the first day's list says nothing | 1/3 to 2/3 | 0.487 | 0.453 | 0.483 | holds |
| `Q10` | they tell the room over `line` alone better | above | 0.801 for 0.739 | 0.784 for 0.703 | 0.823 for 0.678 | holds |

- **`Q5` holds by six lists, and holding says little.** Nearly half of the 110 have room, so as many
  lists picked by lot would have met that line about one time in three. They would have found 38 or
  more two times in a thousand. So the flag does tell, and its line asked for too little. The
  expectation had seen that the base rate was higher here than where the clauses were written, and it
  was for that reason that the drafter expected it to hold.
- **`Q4` fails by one list.** `Q3` fails by five, and `Q7` by seven.
- **`Q1` holds by a hundredth, and on the median of three draws.** No list left out turns it. But a
  deployment hears one channel, and on each draw alone the order is 0.647, 0.657 and 0.664, under the
  line.
- **The drafter's trust was worth little on two of the three that fail.** The spent lists, drawn
  again with that base rate, had given `Q3` 0.82 or more and `Q4` 0.85 or more, and the drafter had
  named `Q4` among the three trusted most. `Q7` was the one trusted least.

### What the flag finds, and what it leaves

| at the quarter | lists | with room | median room | with room over `line` alone |
|---|---|---|---|---|
| all | 110 | 52 | 4.6 points | 72 |
| flagged | 64 | 38 | 5.9 points | 55 |
| left | 46 | 14 | 2.2 points | 17 |

- **The flagged lists hold 0.75 of the room on 0.56 of the arrivals.** Of the 15 lists with ten
  points or more, 14 are flagged.
- **The room the flag leaves had mostly not begun.** In 13 of those 14 lists the first quarter itself
  left less than five points, 1.6 on the median one. In the last quarter 13 of the 14 have five or
  more. `PLAN_REAL_DRIFT.md`'s reading had found the same on lists that were already there. The
  drafter's account had said the contrary here, that a young list is set by its first weeks.
- **What the flag takes by mistake is mostly `line`'s own errors.** Of the 26 flagged lists with no
  room, 17 leave five points over `line`, and some other free program has them already, `shortest` on
  8. That is why the repeats tell the room over `line` well and the room over all seven less well.
- **It is not the channel that hides the rest.** With the truth of the quarter in hand, the room so
  far orders the lists at 0.703, for the repeats' 0.678.

### When to look

| after | lists | with room | order | flagged | of them with room | left | of them with room |
|---|---|---|---|---|---|---|---|
| an eighth | 110 | 51 | 0.645 | 67 | 36 | 43 | 15 |
| a quarter | 110 | 52 | 0.678 | 64 | 38 | 46 | 14 |
| half | 110 | 51 | 0.711 | 56 | 35 | 54 | 16 |
| 100 arrivals | 110 | 55 | 0.696 | 65 | 41 | 45 | 14 |
| 200 arrivals | 105 | 54 | 0.694 | 68 | 43 | 37 | 11 |
| 400 arrivals | 80 | 35 | 0.699 | 47 | 26 | 33 | 9 |

- **The first hundred arrivals say as much as a quarter of the year.** On the median list they are a
  fourteenth of it. Both flags take the same 57 lists, and 8 and 7 more.
- **At every moment read, more than one in four of the lists this flag leaves have room.** Waiting
  does not make it safe.
- **No other signal read does much better.** The notices of the second half of the quarter order the
  lists at 0.701, and `shortest`'s notices at 0.674. The closed reading's two flags leave 13 and
  28 lists at the quarter, and 4 and 8 of them have room.

### What it says for a plan

- **A paid plan on young lists can use the flag to save calls, and not to say where there is nothing
  to earn.** On these 110 it would have paid for 64 lists to find 38 with room, where paying for all
  finds 52.
- **It should expect two in five of the lists it takes to have no room**, and say so in §0. That
  weighs on a row that reads the median list: among the flagged the median room is under a point
  above the line, for a proposer that never errs.
- **Its bar is every free program.** The flag is far better at finding where `line` alone falls
  short, and there another free program is often enough.
- **If it flags, a hundred arrivals are enough.** That was read beside the clauses, and no clause
  banded it.
- **The 164 are spent for such a plan.** The repositories it was counted for were not read.

### What the reading does not settle

1. **What a model would earn on the lists flagged.** Nothing here is a model's.
2. **Which free program to run on each list.** The room was measured over the best of the seven, and
   that one was chosen with the rest of the year in hand.
3. **Whether anything seen before the first notice tells.** Only the length of the first list was
   read, and it says nothing. Who owns what on that day was not.
4. **Whether a flag raised again later would find the lists that start late.** Each moment was read
   alone.
5. **Why a third of the lists drawn by name was kinder to the flag than the rest.** Of the lists left
   there 2 of 23 had room, and here 14 of 46. Chance can do that, and so can having chosen the
   measures there.

---

## Files

| file | what it is |
|---|---|
| [`population.json`](population.json) | each history's repository, its first and last commit, its number of changes and four digests: the 190 held-out ones and the 54 rehearsed births, with the counts of each step that chose them |
| [`runs.json.gz`](runs.json.gz) | each list's first year as numbers, and for every run which arrivals it decided right, how many notices it heard, what it did with them and how its last list does. No path and no owner |
| [`score.json`](score.json) | the checks, the eight verdicts, the readings of `BI-i`, and what each list brings to each row |
| [`early.json`](early.json) | the POST-RUN reading: its gates, the ten clauses, its tables, and for each list what was heard by each moment and the room after it, the development third and the rehearsed births beside. No path and no owner |
| `FINDINGS_REAL_BIRTHS.md` | this record |

The code is `real_births/`: `plan.py`, `fetch.py`, `material.py`, `shortest.py`, `play.py`, `plain.py`,
`rows.py`, `gates.py` and `score.py`, with `tests/test_real_births.py`, and `early.py`, the POST-RUN
reading, with `tests/test_real_births_early.py`. **The histories are not here**: the lists, the paths
and the names are other people's. `real_births/fetch.py` takes each again by its commits, for as long
as its repository stands. **The rows reproduce without them**, from `runs.json.gz`.
The readings marked as read after the verdicts were counted from that file by a script that is not
committed.

    python3 -m real_births.score --dry-run          # BI-g1..BI-g3; must pass first
    PYTHONHASHSEED=0 python3 -m real_births.score   # the stage: BI-a to BI-h, the readings of BI-i
    PYTHONHASHSEED=0 python3 -m real_births.early   # POST-RUN: whether the lists with room can be told early
