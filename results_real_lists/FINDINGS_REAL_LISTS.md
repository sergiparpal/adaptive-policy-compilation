# Rule lists people keep, read for how their rules meet — findings

Record opened on December 30, 2026, under
[`PLAN_REAL_LISTS.md`](../PLAN_REAL_LISTS.md). Sergi signed §0 on 2026-12-30,
before any statistic of a row had been read on a held-out list, in a commit of
its own: `513b259` on the branch of #397, which is `ec1327d` on `main`.
- **The plan, its package, the signature, the stage, this record, the indexes and
  the banner that closes the plan** reached `main` in #397, merged by rebase on
  2026-12-30 at Sergi's word. GitHub's auto-merge merged it on the first green
  `ci-complete`, while the other run, on the same head, was still going. That run
  ended green too.
- **The rebase gave the branch's commits new hashes.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`: the package's
  `a36c407` is `77f7f2d`, the signature's `513b259` is `ec1327d`, and the stage's
  `87779d3` is `4c0e7b9`. The record's `_env` names a commit of the branch, as it
  was when the record was written.

**Every hour here is UTC**, as the record keeps it. The machine's commits carry
CET, an hour ahead.

The stage's record, [`score.json`](score.json), names in its `_env` the commit
it was written from: `513b259`, the signature's.
- **Its code digest is `820a77dbdb2fe4d3`, and `code_dirty` is false.** Rebuilt
  from git's trees, it is the same at the package's commit, the signature's, the
  stage's and #397's last, `f8f6777`: no line of code changed between the package
  and the stage.
- **`git_dirty` is true, for files that are not the repository's.** Empty
  placeholder files sat untracked in the repository's root, named `.bashrc`,
  `.gitconfig`, `.claude/` and the like. No module reads them, and no commit
  staged one.

**This record owns every figure in it**, those §0 and §1 of the plan give on the
development lists and on the hidden policy included.

**What it asked.** Every figure in this repository was about one policy, written
by the author of the engine that fails on it, or about policies drawn from it.
[`ARBITRATION_REPORT.md`](../ARBITRATION_REPORT.md) §9.1 left open how often real
ones have its shape. This plan counted it, with no model and no call, on two
families of lists that people wrote and use, where one match decides:
- **149 ownership files.** The `CODEOWNERS` of public repositories with 16,000
  stars or more, one an organisation. The last pattern that matches a path says
  who reviews it. The repository's files are its arrivals.
- **35 firewalls.** The `filter` tables of `diekmann/net-network`, one a source,
  most from 2013 to 2016. The first rule that matches a packet decides. Nobody
  published the packets, so they are read on their rules.

**The stage ran on 2026-12-30 and adjudicated the eight signed rows. `RE-b`,
`RE-c` and `RE-h` hold. `RE-a`, `RE-d`, `RE-e`, `RE-f` and `RE-g` are refuted.
None is thin. `RE-i` is reported.** Zero API calls.

- **The hidden policy's shape is not rare in either family.** Of its pairs of
  rules that meet and disagree, 0.787 cross. 5 of 30 firewalls cross as much
  (`RE-a` refuted), and so do 46 of 115 ownership lists (`RE-b` holds).
- **A pair that counting conditions decides wrongly, or ties, is in 20 of 30
  firewalls** (`RE-c` holds) **and in 66 of 115 ownership lists** (`RE-d`
  refuted, for a line of 69).
- **On the files a repository has, counting conditions decides right at least 19
  in 20 of the contested ones in 66 lists of 90** (`RE-e` refuted, the bet, for a
  line of 68). 48 of the 90 have every one right, and 8 fail as often as the
  hidden policy does at its arrivals, or more.
- **No one order of the actions settles most lists.** One does in 6 of 21
  firewalls (`RE-f` refuted) and in 35 of 66 ownership lists (`RE-g` refuted).
- **People mostly put the exception above its default**: 81 of 104 ownership
  lists have no rule buried under a rule of other owners (`RE-h` holds).

**What follows, by the plan's own terms.**
- **`RE-a` is refuted, so the plan's first outcome does not come out as
  drafted.** It had expected the shape to belong to some families and not to
  others. It is in both. What rung 1 failed on is not peculiar to the policy its
  author wrote.
- **`RE-e` is refuted, by two lists.** So *"a list can hold the shape and hardly
  pay for it"* is not established for three lists in four. It is what happens in
  most: 28 of the 51 lists of `RE-e` that have a violated pair still meet the 19
  in 20 (read after the verdicts).
- **`RE-f` and `RE-g` are refuted**, so the plan's third outcome does not apply.
  An engine that settles its conflicts by one order of the actions, as
  [`PLAN_RANKED.md`](../PLAN_RANKED.md)'s does, runs some of these lists whole and
  not most. In the rest some priorities have to be declared pair by pair.
- **`RE-h` holds**, so most ownership lists can be handed as they stand to an
  engine that puts containment first. 23 of the 104 cannot, without obeying a
  rule that never acts.

**The drafter called three of the eight verdicts, and lost the bet.** §0 expected
`RE-a` to `RE-f` to hold and `RE-g` and `RE-h` to be refuted. `RE-b`, `RE-c` and
`RE-g` came out so.

> **PROVENANCE: PRE-REGISTERED, WITH THE LINES SET ON A DEVELOPMENT SET.** `RE-a`
> to `RE-h` were signed before any of their figures existed. **`RE-i` is
> reported, not adjudicated.**
> - **The drafter had read 17 ownership lists and 6 firewalls whole**, and set the
>   lines, two floors and `RE-h`'s denominator with their figures in sight. So a
>   hold says that a reading carries to lists drawn the same way, and not that the
>   drafter foresaw it. The scoreboard marks the thread so.
> - **The readings chosen after the verdicts say so where they stand.** They read
>   the abstract form the stage committed, and move no verdict.
>
> **WHAT WAS SEEN BEFORE THE STAGE** is in §0, and its figures are below, in
> *What was seen before the signature*. Between the signature and the stage
> nothing ran but the test suite of the commit hook.

**Each figure names its family and its surface.**
- **Over the rules**: two rules are compared by all they could match, over every
  path or every packet, whether or not one exists.
- **Over the files**: the paths of the repository at the commit read. `RE-e` alone
  is read there.
- **The two families are never pooled**, and neither chains with the corpus, the
  space or the traffic of the rest of this repository.

**The words** are the plan's.
- **A pair** is two live rules that can match the same thing and name different
  actions. It is **nested** when the upper lies inside the lower, and
  **crossing** when it does not.
- **A rule never acts**, or is dead, when one rule above it holds all it matches.
  It is **overruled** when such a rule names another action.
- **A pair is violated by the counts** when the upper rule has no more conditions
  than the lower.
- **A contested file** matches rules of different owners.

**A verdict is *thin*** when leaving out one list would turn it.

---

## What was run

**The stage**, `PYTHONHASHSEED=0 python3 -m real_lists.score`, on 2026-12-30 from
`513b259`, `ec1327d` on `main`, by the agent at Sergi's word, detached from its
harness.
- **It ran from 15:55 to 15:58**, through one launch: 140.6 seconds, 123.4 of them
  the checks and 9.3 the reading of the 207 lists on eight processes. §1 had
  estimated ten minutes.
- **It wrote** the population, the abstract form of the 184 held-out lists and of
  the 23 development ones, and the record, committed alone as `87779d3`, `4c0e7b9`
  on `main`.
- **A recount** from the record's table, written apart from the scorer, gives the
  same eight counts.

**The blocking checks passed again before it read a held-out list.**
- **`RE-g1`, the material.** The suite is green: 5,644 tests, 5 skipped. The
  population gives §7's two digests, and §1's sizes came back.
- **`RE-g2`, the readers.** 144 of the 145 cases of `hmarr/codeowners`'s fixture
  that use syntax GitHub accepts, with the one exception §7 names. The 841 pairs
  of 29 patterns agree with brute force. 30,800 simulated packets over the 46
  sources, 21,622 of them on two rules or more besides the default, and no list
  parted from its chains.
- **`RE-g3`, the statistics.** The development table came back cell by cell, from
  the texts, from the abstract form, and from the second version. The hidden
  policy gave 54, 199 and 149, and no order that settles it.
- **`RE-g4`.** One signature line, signed.

### Read twice

**The stage read the held-out lists of fewer than 200 rules with the second
version too**, which shares no code with the first. Of the 166, 157 came out the
same cell by cell. The other nine are the firewalls with a chain left out: the
second version refuses such a dump whole. **None parted.**

**The 18 longer lists were read with it after the verdicts**, since they hold
0.757 of the ownership lists' crossing pairs and 0.742 of the firewalls'.
17 of the 18 came out the same cell by cell.
- **They part on `cockroachdb/cockroach`, by one rule.** The first version gives
  495 live rules and 4 overruled, the second 494 and 5.
- **The rule is a slip of the list's own.** Its pattern has two slashes together,
  so no path matches it. By §3's letter a rule that matches nothing lies inside
  every rule above it, and the second version is right. The first, which the rows
  read, takes it for a live rule.
- **No row moves.** The list has the same pairs in both, and counts in `RE-h` as
  one with an overruled rule in both. It is the only held-out ownership list
  with such a pattern. **By rule C of the plan the reader stays as it was**, and
  this is the erratum.

### What the readers left out

- **No ownership list has a line the reader refuses.** 34 have no pair, 23 of them
  because they name one owner set.
- **GitHub cut the list of files short for six repositories**, which are out of
  `RE-e`: `gradle/gradle`, `llvm/llvm-project`, `openclaw/openclaw`,
  `OpenAPITools/openapi-generator`, `PostHog/posthog` and `servo/servo`.
- **Nine firewalls have a chain left out**, eight for a conditional `RETURN`, one
  of those for a target nobody defined too, and one for an address the reader
  cannot read. Five of the 35 have no pair.

---

## The eight rows

| row | statistic | surface | line | count | share | §0's draws where it held | nine tenths of them | verdict |
|---|---|---|---|---|---|---|---|---|
| `RE-a` | firewalls whose crossing share is 199/253 or more, over those with a pair | rules | ≤ 1/10 | **5** of 30 | 0.1667 | 0.78 | 0.00 to 0.30 | **refuted** |
| `RE-b` | the same, over the ownership lists with a pair | rules | ≥ 1/4 | **46** of 115 | 0.4000 | 0.89 | 0.20 to 0.63 | **holds** |
| `RE-c` | firewalls with a pair violated by the counts, over those with a pair | rules | ≥ 3/5 | **20** of 30 | 0.6667 | 0.63 | 0.30 to 0.93 | **holds** |
| `RE-d` | the same, over the ownership lists with a pair | rules | ≥ 3/5 | **66** of 115 | 0.5739 | 0.51 | 0.38 to 0.79 | **refuted** |
| `RE-e` (the bet) | ownership lists where the counts decide right 19/20 of the contested files, over those with 20 or more | files | ≥ 3/4 | **66** of 90 | 0.7333 | 0.73 | 0.59 to 0.96 | **refuted** |
| `RE-f` | firewalls one order of accept and deny settles, over those with four crossing pairs or more | rules | ≥ 3/4 | **6** of 21 | 0.2857 | 0.65 | 0.48 to 1.00 | **refuted** |
| `RE-g` | ownership lists one order of the owners settles, over those with four crossing pairs or more | rules | ≥ 3/4 | **35** of 66 | 0.5303 | 0.11 | 0.28 to 0.81 | **refuted** |
| `RE-h` | ownership lists with no rule inside a rule of others above it, over those with a rule inside another of others | rules | ≥ 3/4 | **81** of 104 | 0.7788 | 0.33 | 0.45 to 0.87 | **holds** |

`RE-i` is reported, and everything below that is not in the table is its. The two
columns before the last are §0's arithmetic: each development share taken as a sample
of its family, and the held-out share drawn from it 4,000 times. The drafter expected
a row to hold where it held in more than half of those draws.

- **None came within one list of its line.** The nearest are `RE-a` and `RE-e`,
  each two lists off, and `RE-c`, with two to spare.
- **`RE-a`** needed three firewalls or fewer. The five are `config_veroneau.net`,
  `configs_openlab`, `configs_medium-sized-company`, `found_online/in-bad-schmiedeberg.de`
  and `configs_chair_for_Network_Architectures_and_Services`.
- **`RE-f`** is the row furthest from what the development lists had shown: 5 of 6
  there, and 6 of 21 here. It is the only one outside the nine tenths of its
  draws. **The six development firewalls had been picked by hand.**

### What the verdicts say

- **`RE-a` and `RE-b` place the hidden policy among real lists**, and nothing
  more. It crosses more than most of them, and is no outlier.
- **`RE-c` and `RE-d` ask for one violated pair.** One is enough for no engine
  that goes by the counts to run the list whole. It says nothing of how often it
  errs.
- **`RE-d` is refuted at 0.574 against a line of 0.6**, so a majority of the
  ownership lists with a pair still have a violated one.
- **`RE-e` counts lists, each once.** Over the 90 lists together the counts decide
  294,055 of 304,784 contested files right, 0.965. Netdata and Node.js have 0.462
  of the wrong ones between them (read after the verdicts).
- **These are not manuals.** An ownership file and a firewall are rule lists
  people keep. The clause of §9.1 stays open for the support manual it had in
  mind.

---

## The readings of `RE-i`

### The distributions

Least, quartiles and most, over the lists that have the denominator:

| family | what | least | quartiles | most | lists |
|---|---|---|---|---|---|
| ownership | crossing share: crossing pairs over pairs | 0.000 | 0.000 · 0.577 · 0.952 | 1.000 | 115 |
| ownership | violated share: violated pairs over pairs | 0.000 | 0.000 · 0.071 · 0.653 | 1.000 | 115 |
| ownership | rules that never act, over the rules | 0.000 | 0.000 · 0.000 · 0.000 | 0.938 | 149 |
| ownership | contested files over the files some rule matches | 0.000 | 0.000 · 0.051 · 0.360 | 0.996 | 143 |
| ownership | contested files the counts decide right | 0.000 | 0.940 · 1.000 · 1.000 | 1.000 | 90 |
| ownership | contested files containment decides right | 0.000 | 0.940 · 1.000 · 1.000 | 1.000 | 90 |
| ownership | contested files the pattern's length decides right | 0.098 | 0.982 · 1.000 · 1.000 | 1.000 | 90 |
| ownership | contested files a rule drawn at random decides right | 0.351 | 0.490 · 0.499 · 0.500 | 0.533 | 90 |
| firewalls | crossing share: crossing pairs over pairs | 0.000 | 0.000 · 0.493 · 0.767 | 0.996 | 30 |
| firewalls | violated share: violated pairs over pairs | 0.000 | 0.000 · 0.391 · 0.534 | 0.996 | 30 |
| firewalls | rules that never act, over the rules | 0.000 | 0.000 · 0.050 · 0.081 | 0.381 | 35 |

- **The hidden policy, read the same way**: a crossing share of 0.787 and a
  violated share of 0.589. 31 of the 115 ownership lists and 6 of the 30 firewalls
  have a violated share as large (read after the verdicts).
- **At its contested arrivals the counts decide 0.643 right.** 8 of the 90
  ownership lists do no better at their files, and 6 do no better than the 0.320
  it gets over the space (read after the verdicts).

### Where the counts fail on files

The 24 lists that miss `RE-e`'s line, the worst first. *Tied* are the wrong files
where the winner's action shares the highest count with another. *A dead rule's*
are those that would be right with the rules that never act left out. The last
four columns were read after the verdicts:

| list | rules | crossing | violated | overruled | contested files | right by the counts | right by containment | wrong | tied | a dead rule's | right without the dead rules |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `php/php-src` | 68 | 65 | 65 | 0 | 88 | 0.000 | 0.000 | 88 | 3 | 0 | 0.000 |
| `astral-sh/ruff` | 30 | 16 | 8 | 0 | 1,459 | 0.026 | 0.991 | 1,421 | 1,421 | 0 | 0.026 |
| `flutter/flutter` | 43 | 46 | 46 | 2 | 112 | 0.062 | 0.062 | 105 | 29 | 59 | 0.589 |
| `reactos/reactos` | 182 | 3,432 | 3,315 | 12 | 963 | 0.097 | 0.084 | 870 | 30 | 142 | 0.244 |
| `nodejs/node` | 179 | 358 | 186 | 9 | 2,532 | 0.122 | 0.113 | 2,224 | 199 | 2,014 | 0.917 |
| `bazelbuild/bazel` | 40 | 31 | 1 | 3 | 70 | 0.214 | 0.157 | 55 | 0 | 55 | 1.000 |
| `envoyproxy/envoy` | 382 | 1,956 | 326 | 16 | 259 | 0.320 | 0.320 | 176 | 0 | 176 | 1.000 |
| `bitwarden/server` | 101 | 2,400 | 1,850 | 0 | 1,144 | 0.610 | 0.610 | 446 | 34 | 0 | 0.610 |
| `ethereum/go-ethereum` | 28 | 241 | 223 | 1 | 20 | 0.650 | 0.650 | 7 | 0 | 7 | 1.000 |
| `python/cpython` | 392 | 16,960 | 6,524 | 3 | 231 | 0.701 | 0.636 | 69 | 36 | 2 | 0.710 |
| `dotnet/aspnetcore` | 36 | 79 | 79 | 0 | 639 | 0.757 | 0.757 | 155 | 0 | 0 | 0.757 |
| `vllm-project/vllm` | 259 | 1,423 | 1,107 | 3 | 1,241 | 0.792 | 0.786 | 258 | 177 | 25 | 0.812 |
| `vitessio/vitess` | 95 | 257 | 27 | 1 | 356 | 0.817 | 0.817 | 65 | 20 | 45 | 0.944 |
| `netdata/netdata` | 42 | 478 | 422 | 0 | 16,617 | 0.835 | 0.835 | 2,738 | 247 | 0 | 0.835 |
| `getsentry/sentry` | 871 | 17,918 | 4,969 | 12 | 2,825 | 0.844 | 0.833 | 441 | 277 | 113 | 0.884 |
| `flutter-team-archive/plugins` | 56 | 55 | 16 | 0 | 2,654 | 0.907 | 0.907 | 248 | 248 | 0 | 0.907 |
| `apache/airflow` | 126 | 264 | 221 | 4 | 602 | 0.917 | 0.917 | 50 | 10 | 34 | 0.973 |
| `ceph/ceph` | 284 | 1,357 | 55 | 2 | 517 | 0.930 | 0.147 | 36 | 27 | 30 | 0.988 |
| `discourse/discourse` | 58 | 693 | 280 | 0 | 30 | 0.933 | 0.367 | 2 | 2 | 0 | 0.933 |
| `temporalio/temporal` | 59 | 261 | 255 | 0 | 2,196 | 0.937 | 0.935 | 139 | 9 | 0 | 0.937 |
| `airbytehq/airbyte` | 34 | 18 | 5 | 1 | 2,595 | 0.937 | 0.948 | 164 | 82 | 0 | 0.937 |
| `cilium/cilium` | 551 | 1,180 | 733 | 4 | 3,934 | 0.939 | 0.935 | 241 | 157 | 16 | 0.942 |
| `verl-project/verl` | 24 | 0 | 0 | 3 | 116 | 0.940 | 0.940 | 7 | 0 | 7 | 1.000 |
| `swiftlang/swift` | 277 | 95 | 89 | 0 | 1,059 | 0.949 | 0.978 | 54 | 54 | 0 | 0.949 |

- **Of the 10,729 wrong files over the 90 lists, 7,135 were outvoted**: a rule
  with more conditions than any of the winner's names somebody else. 3,594 were
  tied.
- **2,966 of them are the work of a rule that never acts.** Such a rule lies
  inside one above it, so it tends to have more conditions, and an engine that
  goes by the counts obeys it. 2,014 of the 2,966 are Node.js's.
- **With the dead rules left out, `RE-e` would have come to 72 of 90**, over its
  line of 68, and containment to 71. Six lists change sides: `apache/airflow`,
  `bazelbuild/bazel`, `ceph/ceph`, `envoyproxy/envoy`, `ethereum/go-ethereum` and
  `verl-project/verl`. **That moves no verdict**: the row was signed over the list
  as an engine would be handed it. It says that part of what sank it is `RE-h`'s
  matter, and not crossing pairs.
- **It is no way out for the counts.** Which rules never act is read from the
  list's order, and the order is what the counts stand in for.
- **Having the shape is not paying for it.** Of the 51 lists of `RE-e` with a
  violated pair, 28 meet the line. Of the 39 without one, 38 do, and the one that
  does not is a dead rule's.

**The same row under other readings**, over the same 90 lists:

| what decides | the line | lists |
|---|---|---|
| the counts, as signed | 19/20 | 66 |
| the counts | 9/10 | 75 |
| the counts | 99/100 | 58 |
| containment | 19/20 | 66 |
| the length of the pattern | 19/20 | 72 |
| a rule drawn at random among those that match | 19/20 | 0 |

- **Containment and the counts meet the line on 64 lists together**, and each on
  two the other misses: `HumanSignal/label-studio` and `nextcloud/server` for the
  counts, `astral-sh/ruff` and `swiftlang/swift` for containment (read after the
  verdicts).
- **With the pattern's length `RE-e` would have held.** `RE-d` would still be
  refuted, at 63 of 115. In firewalls, with the longest network prefix, `RE-c`
  would be 30 of 30.

### One order of the actions

| | firewalls (`RE-f`) | ownership (`RE-g`) |
|---|---|---|
| settled, with four crossing pairs or more | 6 of 21 | 35 of 66 |
| settled, with any crossing pair | 6 of 21 | 39 of 70 |
| lists a coin's directions would settle, of the same | 0.04 | 0.41 |

- **What is settled is not luck.** A coin over the directions would settle less
  than one list in either family.
- **In a firewall one order means that all its crossings go one way.** In 15 of
  the 21 they go both ways: some accept lies above a denial it crosses, and some
  denial above an accept. In the median one of the 15 the rarer way has 0.24 of
  the crossings, from 0.06 to 0.44. **The six settled split evenly**: three put
  the denial first and three the accept (both read after the verdicts).
- **By files the ownership lists look tamer.** Counting a pair only where some
  file matches both rules, one order settles 29 of 32.

### The rows by files

A pair counts here only if a file of the repository matches both rules:

| row | over the rules, as signed | by files |
|---|---|---|
| `RE-b` | 46 of 115 | 5 of 99 |
| `RE-d` | 66 of 115 | 37 of 99 |
| `RE-g` | 35 of 66 | 29 of 32 |

- **`RE-b` would be refuted by files, and `RE-g` would hold.** The hidden policy's
  share is counted over its whole space, so the first is the like comparison
  (§2.4). The second says how much of a list's conflict is for files that nobody
  has written yet.
- 43 of the 149 lists have a crossing pair that some file meets (read after the
  verdicts).

### How many priorities a list would have to declare

Least, quartiles and most, over every list of the family:

| family | what | least | quartiles | most | lists | in all | lists with none |
|---|---|---|---|---|---|---|---|
| ownership | crossing pairs | 0 | 0 · 0 · 82 | 17,918 | 149 | 67,904 | 79 |
| ownership | those the counts do not already decide right | 0 | 0 · 0 · 48 | 6,522 | 149 | 29,542 | 84 |
| ownership | crossing pairs some file meets | 0 | 0 · 0 · 1 | 414 | 149 | 1,375 | 106 |
| ownership | those the counts do not already decide right, some file meeting them | 0 | 0 · 0 · 0 | 408 | 149 | 1,071 | 112 |
| firewalls | crossing pairs | 0 | 0 · 11 · 40 | 3,147 | 35 | 4,974 | 14 |
| firewalls | those the counts do not already decide right | 0 | 0 · 6 · 28 | 3,146 | 35 | 4,762 | 15 |

- **The median ownership list needs none, and the total is large**: two lists,
  `getsentry/sentry` and `python/cpython`, have 0.514 of the 67,904 (read after
  the verdicts).
- **1,375 of those 67,904 are met by a file.** Declared as files arrive, and only
  where the counts fail, they would be 1,071.

### How many rules carry the crossings

Over the lists with four crossing pairs or more:

| family | what | least | quartiles | most | lists |
|---|---|---|---|---|---|
| ownership | share of the crossing pairs that the busiest rule is in | 0.023 | 0.134 · 0.333 · 0.500 | 1.000 | 66 |
| ownership | rules that carry half of them | 1 | 1 · 2 · 4 | 23 | 66 |
| ownership | the same, over the list's rules | 0.004 | 0.018 · 0.046 · 0.105 | 0.286 | 66 |
| firewalls | share of the crossing pairs that the busiest rule is in | 0.077 | 0.153 · 0.419 · 0.636 | 1.000 | 21 |
| firewalls | rules that carry half of them | 1 | 2 · 2 · 5 | 7 | 21 |
| firewalls | the same, over the list's rules | 0.016 | 0.053 · 0.071 · 0.118 | 0.154 | 21 |

- **Few rules carry them.** In the median list two carry half, in both families.
- **Every crossing pair of the ownership lists has a rule with a wildcard or no
  fixed start**, as §6.6 said it would. Such rules are 0.133 of the median list's.

### Rules that never act

| | ownership | firewalls |
|---|---|---|
| rules | 17,936 | 1,519 |
| of them, dead | 162 | 97 |
| of them, overruled | 114 | 44 |
| lists with none overruled, of those that could have one | 81 of 104 | 16 of 30 |
| the same, over every list | 126 of 149 | 21 of 35 |

- **They are few**: 0.9% of the ownership rules. The overruled ones are in 23
  lists.
- **In firewalls the row would be refuted**, at 0.533. No row asked it.

### By length

Each family split at its median list, 33 rules in ownership and 21 in firewalls:

| family | lists | `RE-a` | `RE-b` | `RE-c` | `RE-d` | `RE-e` | `RE-f` | `RE-g` | `RE-h` |
|---|---|---|---|---|---|---|---|---|---|
| ownership | under 33 rules | — | 12 of 46 | — | 18 of 46 | 30 of 33 | — | 14 of 19 | 35 of 40 |
| ownership | 33 rules or more | — | 34 of 69 | — | 48 of 69 | 36 of 57 | — | 21 of 47 | 46 of 64 |
| firewalls | under 21 rules | 0 of 13 | — | 6 of 13 | — | — | 3 of 7 | — | — |
| firewalls | 21 rules or more | 5 of 17 | — | 14 of 17 | — | — | 3 of 14 | — | — |

- **The longer the list, the more it has of everything the rows look for.** The
  shorter ownership lists would meet `RE-e`'s line, at 30 of 33, and the longer
  ones miss it, at 36 of 57. The hidden policy has 29 rules.
- **All five firewalls of `RE-a` are among the longer.**

### Without the laboratory, and without the firewalls read in part

| firewalls left out | `RE-a` | `RE-c` | `RE-f` |
|---|---|---|---|
| the laboratory's | 2 of 17, 0.118 | 10 of 17, 0.588 | 4 of 11, 0.364 |
| those with a chain left out | 3 of 24, 0.125 | 15 of 24, 0.625 | 4 of 16, 0.250 |
| both | 1 of 13, 0.077 | 7 of 13, 0.538 | 2 of 8, 0.250 |

- **`RE-c` rests on the laboratory's firewalls.** Without the fifteen it comes to
  0.588, under its line of 0.6. It would then be refuted, by one list.
- **`RE-a` stays refuted without either group, and would hold without both**, at 1
  of 13.
- **`RE-f` is refuted in every reading.**

### Every firewall

Over its rules, the longest first. The ownership lists' rows are in
[`score.json`](score.json):

| firewall | rules | live | overruled | nested | crossing | crossing share | violated | one order settles |
|---|---|---|---|---|---|---|---|---|
| `configs_openlab` | 310 | 300 | 6 | 13 | 542 | 0.977 | 542 | no |
| `config_veroneau.net` | 265 | 259 | 2 | 13 | 3,147 | 0.996 | 3,146 | no |
| `found_online/sargon` | 91 | 86 | 5 | 78 | 76 | 0.494 | 76 | no |
| `configs_medium-sized-company` | 81 | 79 | 0 | 20 | 488 | 0.961 | 484 | no |
| `configs_sqrl_shorewall` | 79 | 64 | 12 | 70 | 31 | 0.307 | 27 | yes |
| `configs_ugent` | 59 | 56 | 0 | 55 | 0 | 0.000 | 0 | — |
| `configs_psa` | 52 | 49 | 0 | 46 | 0 | 0.000 | 0 | — |
| `config_home_user` | 51 | 51 | 0 | 66 | 232 | 0.779 | 142 | no |
| `configs_serverfault/769294.txt` | 50 | 33 | 2 | 29 | 44 | 0.603 | 39 | no |
| `configs_chair_for_Network_Architectures_and_Services` | 47 | 43 | 4 | 38 | 163 | 0.811 | 147 | no |
| `configs_tails_os` | 38 | 37 | 0 | 35 | 30 | 0.462 | 12 | no |
| `config_kornwall` | 37 | 34 | 1 | 45 | 6 | 0.118 | 6 | yes |
| `config_memphis_testbed` | 32 | 29 | 3 | 20 | 40 | 0.667 | 34 | no |
| `configs_ipv6_server` | 28 | 26 | 1 | 27 | 28 | 0.509 | 28 | no |
| `found_online/in-bad-schmiedeberg.de` | 28 | 27 | 0 | 4 | 23 | 0.852 | 22 | no |
| `configs_serverfault/758088.txt` | 27 | 27 | 0 | 24 | 0 | 0.000 | 0 | — |
| `configs_serverfault/759927.txt` | 25 | 22 | 2 | 18 | 15 | 0.455 | 14 | yes |
| `found_online/lafibre.info` | 21 | 13 | 0 | 0 | 0 | — | 0 | — |
| `found_online/linux.gda.pl` | 20 | 20 | 0 | 14 | 46 | 0.767 | 0 | yes |
| `found_online/sourceforge.net_fwbuilder` | 20 | 19 | 0 | 3 | 11 | 0.786 | 10 | yes |
| `found_online/pastebin.com_bbWXHaTn` | 18 | 13 | 3 | 11 | 0 | 0.000 | 0 | — |
| `found_online/solaris.unsoft.hu` | 18 | 17 | 0 | 7 | 11 | 0.611 | 5 | yes |
| `blog_a-unikernel-firewall-for-qubesos` | 17 | 16 | 0 | 12 | 11 | 0.478 | 9 | no |
| `config_eduroam_laptop` | 16 | 15 | 1 | 11 | 12 | 0.522 | 11 | no |
| `found_online/myiptables` | 13 | 12 | 1 | 10 | 9 | 0.474 | 3 | no |
| `found_online/openvpn.eu` | 13 | 13 | 0 | 7 | 9 | 0.562 | 7 | no |
| `configs_serverfault/765855.txt` | 11 | 11 | 0 | 9 | 0 | 0.000 | 0 | — |
| `found_online/jvehent` | 11 | 10 | 1 | 9 | 0 | 0.000 | 0 | — |
| `found_online/prol.etari.at-documentation` | 9 | 9 | 0 | 1 | 0 | 0.000 | 0 | — |
| `config_random_srv` | 7 | 7 | 0 | 6 | 0 | 0.000 | 0 | — |
| `found_online/pastebin.com_FNwfaEED` | 6 | 6 | 0 | 0 | 0 | — | 0 | — |
| `config_vsrv` | 5 | 5 | 0 | 0 | 0 | — | 0 | — |
| `configs_srvs_ufw` | 5 | 5 | 0 | 0 | 0 | — | 0 | — |
| `found_online/openwrt.org` | 5 | 5 | 0 | 0 | 0 | — | 0 | — |
| `configs_serverfault/795234.txt` | 4 | 4 | 0 | 3 | 0 | 0.000 | 0 | — |

---

## What was seen before the signature

§0 gave these figures. They are kept here because no record owned them.

**The development lists**, as the package reads them. No row reads them:

| development list | rules | live | overruled | nested | crossing | crossing share | violated | one order settles | contested files | right by the counts | right by containment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `config_home_router` | 10 | 9 | 0 | 6 | 8 | 0.571 | 8 | yes | — | — | — |
| `config_internal_office_fw` | 41 | 41 | 0 | 20 | 70 | 0.778 | 61 | no | — | — | — |
| `configs_corny_docker` | 28 | 28 | 0 | 26 | 6 | 0.188 | 0 | yes | — | — | — |
| `examples_ferm` | 7 | 7 | 0 | 5 | 4 | 0.444 | 4 | yes | — | — | — |
| `found_online/pastebin.com_2hux32dS` | 18 | 18 | 0 | 8 | 4 | 0.333 | 4 | yes | — | — | — |
| `found_online/tptp.cc` | 17 | 17 | 0 | 14 | 8 | 0.364 | 0 | yes | — | — | — |
| `GoogleCloudPlatform/generative-ai` | 64 | 64 | 0 | 104 | 0 | 0.000 | 0 | — | 1,440 | 1.000 | 1.000 |
| `TryGhost/Ghost` | 18 | 18 | 0 | 0 | 17 | 1.000 | 4 | yes | 0 | — | — |
| `backstage/backstage` | 91 | 90 | 1 | 132 | 88 | 0.400 | 93 | yes | 12,752 | 0.984 | 0.999 |
| `discordjs/discord.js` | 30 | 30 | 0 | 29 | 46 | 0.613 | 0 | yes | 1,688 | 1.000 | 0.985 |
| `espressif/arduino-esp32` | 52 | 49 | 1 | 53 | 43 | 0.448 | 45 | no | 2,618 | 0.848 | 0.849 |
| `flipperdevices/flipperzero-firmware` | 52 | 51 | 0 | 42 | 0 | 0.000 | 0 | — | 1,756 | 1.000 | 1.000 |
| `forem/forem` | 19 | 19 | 0 | 18 | 0 | 0.000 | 0 | — | 2,264 | 1.000 | 1.000 |
| `grafana/grafana` | 1,356 | 1,352 | 4 | 299 | 8,821 | 0.967 | 5,288 | no | 5,965 | 0.999 | 0.995 |
| `harvard-edge/cs249r_book` | 29 | 29 | 0 | 0 | 0 | — | 0 | — | 0 | — | — |
| `home-assistant/core` | 2,373 | 2,373 | 0 | 2 | 28,862 | 1.000 | 1,317 | no | 2 | 1.000 | 1.000 |
| `horizon-rust/horizon` | 18 | 18 | 0 | 1 | 0 | 0.000 | 0 | — | 1,545 | 1.000 | 1.000 |
| `kortix-ai/CompanyOS` | 7 | 7 | 0 | 4 | 0 | 0.000 | 0 | — | 68 | 1.000 | 1.000 |
| `langfuse/langfuse` | 65 | 65 | 0 | 2 | 58 | 0.967 | 2 | no | 31 | 1.000 | 1.000 |
| `microsoft/vscode` | 14 | 14 | 0 | 0 | 25 | 1.000 | 25 | yes | 0 | — | — |
| `prestodb/presto` | 120 | 118 | 2 | 41 | 234 | 0.851 | 219 | yes | 5,030 | 0.932 | 0.932 |
| `ray-project/ray` | 86 | 86 | 0 | 70 | 1 | 0.014 | 1 | yes | 5,884 | 1.000 | 1.000 |
| `wazuh/wazuh` | 8 | 8 | 0 | 0 | 0 | — | 0 | — | 0 | — | — |

- **The rows, there**: `RE-a` 0 of 6, `RE-b` 6 of 15, `RE-c` 4 of 6, `RE-d` 9 of
  15, `RE-e` 10 of 12, `RE-f` 5 of 6, `RE-g` 5 of 9 and `RE-h` 9 of 13.
- **One cell had been wrong in the draft.** `grafana/grafana` has 4 overruled
  rules, and the draft said 2. §0 says how it was found, before the signature.
- **The readings of `RE-i` had been tried on them too**, and §0 gives them.

**The hidden policy**, over its rules: 54 nested pairs, 199 crossing, 149 violated
by the counts. No order of its queues settles it: 10 of the 28 pairs of queues win
both ways. Of its contested points the counts decide 0.3195 right over the space,
41,281 of 129,200, and 0.6426 over the arrivals, 1,122 of 1,746. Containment alone
decides 0.2314 and 0.5779. The catch-all counts no condition.

---

## What this does not settle

The plan's §11 declared the first six before it ran, and nothing here moves them.
The other five came with the record.

1. **Whether support manuals have this shape.** It needs manuals, and somebody to
   turn them into rules.
2. **Whether the loop works in another domain.** It needs a proposer with a prior
   there, and calls.
3. **How a firewall errs in use.** There are no packets.
4. **How a real policy changes.**
5. **Whether the order a list has is the one its author meant.** A rule that never
   acts may be a mistake or a leftover.
6. **Lists shorter than 1,000 bytes and repositories with fewer stars.**
7. **Today's firewalls.** These are ten years old, thirteen of the thirty with a
   pair come from one laboratory, and `RE-c` rests on them.
8. **Whether the lists that pay have something in common** besides their length.
   24 lists miss `RE-e`'s line, for three reasons at least: outvoted, tied, and
   obeying a rule that never acts.
9. **How far one order of the actions is from settling a list it does not
   settle.** It is read here for firewalls, whose actions are two. For owners it
   needs a search.
10. **What an engine would cost that asked for each priority as a file needed it.**
    The counts are here, and no such run is.
11. **Whether two people would read these lists alike.** The two versions of the
    statistics share no code, and one hand wrote both.

---

## Files

| file | what it is |
|---|---|
| [`population.json`](population.json) | the 149 repositories, each with its commit, the path and blob of its file and the digest of its list of files; the 35 sources, each with its dump, its digest and the chains read |
| [`lists.json.gz`](lists.json.gz) | the abstract form of the 184 held-out lists and of the 23 development ones: for each, its rules as numbers, their pairs, and the files grouped by the rules they match. No text and no owner's name |
| [`score.json`](score.json) | the checks, the eight verdicts, the readings of `RE-i`, and every list's row |
| `FINDINGS_REAL_LISTS.md` | this record |

The code is `real_lists/`: `plan.py`, `paths.py`, `walls.py`, `material.py`,
`shape.py`, `plain.py`, `gates.py` and `score.py`, with
`tests/test_real_lists.py`. **The lists' texts are not here**: they are other
people's, under many licences. Without them the stage reads the abstract form, and
its checks say what they could not check.

    python3 -m real_lists.score --dry-run          # RE-g1..RE-g4; must pass first
    PYTHONHASHSEED=0 python3 -m real_lists.score   # the stage: RE-a to RE-h, the readings of RE-i
