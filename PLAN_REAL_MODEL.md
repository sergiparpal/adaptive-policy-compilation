# PLAN_REAL_MODEL — ownership lists that are moving, and what a model adds to the free rules

> **[CLOSED 2026-12-31] Executed in full, with §0 signed.** Sergi signed §0 on
> 2026-12-31, before any call was made and before any arm had run past the first quarter of
> its lists, and §8's amendment the same day, before anyone had read an outcome. The smoke
> run, the session and the stage ran that same day, launched by the agent at Sergi's word,
> and the six rows were read from them.
> - **`OM-f` holds.**
> - **`OM-a`, `OM-b`, `OM-c`, `OM-d` and `OM-e` are refuted.** `OM-b`'s refutation was the
>   drafter's bet.
> - `OM-g` is reported. No verdict is thin.
>
> **The figures are owned by
> [`results_real_model/FINDINGS_REAL_MODEL.md`](results_real_model/FINDINGS_REAL_MODEL.md)**,
> and no result is to be read off this file. §0's figures are of the spent lists, §1 priced
> the session at more than it cost, and the status below is what it said before the
> signature.

**Status: drafted by Claude on 2026-12-30 and corrected on 2026-12-31, unsigned.** Sergi
asked for the draft, and then for its package with §2's choices as they stand. The package
is `real_model/`, and its checks pass. What writing it corrected here is listed at the end
of §0. Under hard rule 2 of `CLAUDE.md` a model may draft a band and may not sign it. **No
call is made until Sergi has signed §0**, before any figure its rows name exists, in a
commit of its own, staged by name.

**This plan exists because the free rules leave something on some lists, and nobody has
asked a model for it.**

- **`PLAN_REAL_DRIFT.md` played a year of real changes on 149 `CODEOWNERS` files.** Several
  rules that cost nothing followed them, and one reference was told, at each notice, all
  that had changed hands. On the typical list it added less than one arrival in twenty to
  the best-looking free rule. Its record is
  [`FINDINGS_REAL_DRIFT.md`](results_real_drift/FINDINGS_REAL_DRIFT.md).
- **A POST-RUN reading there** found that what a list's reviewer says in the first quarter
  of the year tells about half of the lists where the reference has something to add.

**What it does.** It takes lists nobody here has read, and keeps those whose first quarter
raises that flag. A free rule follows each list up to then. From there on a model takes its
place. At every notice it is shown the file, its owner and what surrounds it, and it says
which other files go to the same owner.

**What it would change.**
- **If the model beats the free program that stands in the same place** (`OM-b` holds),
  a list that moves is worth its calls.
- **If it does not, and names the right files more often** (`OM-e` holds), it understands
  the change, and what it gets wrong costs what it gains. The next question is then the
  check, and not the model.
- **If neither holds**, whoever keeps such a list should run a free rule.
- **`OM-f` says whether the flag itself carries** to lists it was not read on.

**None of the rows' figures exists.** Of the lists, the drafter has read their first quarter
under the free rule, and nothing after it (§0, §1).

---

## 0. Predictions — bands and refutation lines

Drafted, unsigned. One row is one event. **A band's edge is its own refutation line**, so
nothing can fall between a hold and a refutation.

**The words the rows use**, which §3 makes exact.
- **A list** is one repository's `CODEOWNERS`. The last line that matches a file names its
  owner. **Nobody** is an owner too, where no line matches or the line names none.
- **The year** runs from 2025-12-30 to 2026-12-30. **An arrival** is a change to the main
  branch, and one of its files drawn at random: up to 2,000 a list, in order.
- **The right owner** of an arrival is the one named by the list in force just before it.
- **A notice** comes at an arrival decided wrongly when that arrival's draw is below one
  half. It names the right owner. The reviewer never errs.
- **The first quarter** is the first quarter of a list's arrivals. **Every row reads the
  three quarters after it.**
- **A list is flagged** when `climbs`' notices in the first quarter say that it got one
  arrival in twenty wrong, or more. §1 counts 33 such lists.
- **A list's figure under an arm** is the share of those later arrivals decided right, in
  one draw of the channel.

**The arms.**

| arm | what it does at a notice | from |
|---|---|---|
| `untouched` | nothing | the start |
| `table`, `folder`, `told`, `checked`, `climbs` | `PLAN_REAL_DRIFT.md`'s five free rules, called and not changed | the start |
| `model` | the model says which files go to the named owner, as patterns | the second quarter, on `climbs`' list |
| `line` | the whole line that decided the file changes hands | the second quarter, on `climbs`' list |
| `reference` | is told the region that the line in force decides, whole, and copies it | the start |

- **`line` is the program in the model's place.** The two start from the same list, hear by
  the same channel and pass the same check. A refusal ends in the same free move. They
  differ in who names the files, and in the model's one second try.
- **The free arms** below are `table`, `folder`, `told`, `checked`, `climbs` and `line`.

| id | claim | statistic, with its denominator | band | refuted by |
|---|---|---|---|---|
| **OM-a** | **On most of the lists the flag takes, nothing free does as well as the model.** | of the flagged lists, those where `model` is above `untouched` and above every free arm | **≥ 1/2** | **< 1/2** |
| **OM-b** | **It is worth a point over the program in its place.** | the median over the flagged lists of `model` less `line` | **≥ 0.01** | **< 0.01** |
| **OM-c** | **It gets half of what a proposer that never errs would add.** | arrivals decided right, summed over the flagged lists: `model` less `climbs`, over `reference` less `climbs` | **≥ 1/2** | **< 1/2** |
| **OM-d** | **It can take over without doing harm.** | of the flagged lists, those where `model` is not below `climbs` | **≥ 9/10** | **< 9/10** |
| **OM-e** | **It names the right files more often than that program does.** | at the notices it was asked about, the share where its first answer moves exactly the files that the line in force would, less the same share for the line that had decided; the median over the flagged lists with five such notices or more | **≥ 0.10** | **< 0.10** |
| **OM-f** | **The flag carries to lists it was not read on.** | of the flagged lists, those where `reference` less `climbs` is 1/20 or more | **≥ 1/2** | **< 1/2** |
| **OM-g** | *Reported, not adjudicated.* **What reading the rows needs.** | §9's readings | — | — |

**Signed by Sergi: Sergi Parpal (date: 2026-12-31)**

**One label, and it does not change a verdict.** A verdict is *thin* when leaving out one
list would turn it.

**Ties.** A statistic on the line holds. In `OM-a` a list that ends level counts against
the claim, and in `OM-d` for it.

**A row is read on the finished runs of every flagged list.** While one is missing, `OM-a`
to `OM-e` have no value. `OM-f` needs no call.

**What a hold says and what a refutation says.**
- **`OM-a`** sets the model beside the best of seven, chosen after the fact list by list. No
  deployment could choose so. It leans against the model, and a refutation does not say that
  it is worse than any one of them.
- **`OM-b`** is the row to pay by. `line` costs nothing and has what the model has, but for
  the reading.
- **`OM-c`**'s reference is no ceiling: a proposer that knew the repository could write what
  nobody has reported yet.
- **`OM-d`** counts a list that ends below by one arrival. `OM-g` says by how much.
- **`OM-e`** reads the first answer, whatever the check then said of it. A hold with `OM-b`
  refuted says that being right more often is not enough.
- **`OM-f`** repeats a POST-RUN clause on new lists. Refuted, the other rows were read on
  lists with less to gain than was thought.

**The rows lean on each other.** `OM-a` to `OM-e` read the same runs of the model, and four
of them share `climbs` or `line`.

**Why the lines lie there.** Half is a majority, in `OM-a`, `OM-c` and `OM-f`. A point is the
tree's line for what a part is worth, in `ED-d`, `SC-d`, `DR-b` and `OW-c`. Nine in ten is
its line for whether an arm can be left alone. One arrival in twenty is `OW-g`'s. `OM-e`'s is
new: at one notice in ten more, a list that hears seventy has seven of them right that the
program had wrong.

**Who had the label**, as `CLAUDE.md` asks of a plan that sets a baseline.
- **Every arm but `reference` gets the same**: the right owner of one file at each notice.
- **`reference` alone** is handed the region of the line in force.
- **The model is also told the ways a list can come to differ from what it should say**, and
  reads names. No free arm can use one.
- **`model`, `line`, `checked` and `climbs` know the channel's coverage**, one half. Their
  prices lean on it.
- **The channel reads the list in force at every arrival**, to tell a wrong decision from a
  right one.
- **What the model may have read.** OpenRouter has listed it since 2026-04-24. What the rows
  read begins between 2026-02-24 and 2026-09-17, by list, and on 2026-04-24 itself in the
  middle one. A list as it stood after that day cannot be in its training, unless the model has
  been changed since. An owner who took a folder over before may be.

**What the drafter had already seen, declared so that the signature is auditable.** All of it
is of 2026-12-30.

- **The record of `PLAN_REAL_DRIFT.md` whole**, with every arm on its 92 held-out lists and
  57 development cases, and the reading of the first quarter.
- **Of this plan's own lists**: their sizes, their stars and how many arrivals they have;
  `climbs`' notices in the first quarter, in three draws; and, for some, how many times the
  list changed in the year, which the script that fetched them printed beside the name. **No
  arm has run after the first quarter on any of them**, and no list, path or owner of theirs
  has been printed.
- **A rehearsal on spent lists**: the 25 of `PLAN_REAL_DRIFT.md`'s 92 that `early.py`'s flag
  takes, by the median of three draws where this plan reads draw 0, and 12 of its development
  cases. In the model's place stood programs that know the answer some of the time. **It moved
  the plan three times.**
  1. **The check of the closed edits would have stopped the model.** Behind it even a
     proposer that never errs got 0.22 of what `reference` adds on the 25 lists. With no
     check it got 0.79. Most refusals were of right answers: when a folder changes hands,
     the 500 arrivals remembered still speak for its old owner. So the check here asks
     something else (§2.4), and behind it that proposer gets 0.62.
  2. **A free rule turned up that the closed plan had not tried.** To give the named owner
     the whole line that had decided wrongly gets 0.31 of the same, behind this plan's
     check. On 10 of the 25 lists it beats every other free arm. It became `line`. Nine
     other free moves were tried in its place and dropped, and some twenty settings of the
     check it needs.
  3. **The bar went up with it.** `reference` itself is above every free arm on 22 of the 25,
     by 0.031 on the median list. It is above `climbs` alone by 0.068.
- **What a right answer looks like**, at the rehearsal's 2,701 notices. On the median list the
  file's own folder is right 0.29 of the time, the line that decided 0.35, and `climbs`' move
  0.39. Some folder above the file, or that line, is right 0.73 of the time. The rest is the
  file alone, a pattern with a wildcard, or a file that nobody is to own.
- **The model has read none of §13**, and has answered nothing about any `CODEOWNERS` here.

**The arithmetic.** Programs stood in the model's place on the 25 spent lists, three times
each. They answer right some of the time, with the pattern of the line in force. Otherwise
they give **the file's own folder**, or **a near miss**: the folder one step above or below
the smallest that holds everything right. The first figure is the statistic over the 25. The
one in parentheses is how often the row would hold on 33 lists drawn from them with
replacement, 1,500 times.

| who answers | `OM-a` ≥ 0.50 | `OM-b` ≥ 0.010 | `OM-c` ≥ 0.50 | `OM-d` ≥ 0.90 |
|---|---|---|---|---|
| always right | 0.64 (0.94) | +0.018 (0.95) | 0.64 (0.89) | 1.00 (1.00) |
| right 3 in 4, else its own folder | 0.57 (0.80) | +0.011 (0.70) | 0.56 (0.73) | 1.00 (1.00) |
| right 3 in 4, else a near miss | 0.43 (0.20) | +0.005 (0.26) | 0.43 (0.26) | 0.87 (0.35) |
| right 1 in 2, else its own folder | 0.45 (0.29) | +0.008 (0.35) | 0.50 (0.52) | 0.99 (1.00) |
| right 1 in 2, else a near miss | 0.33 (0.02) | +0.004 (0.02) | 0.33 (0.02) | 0.83 (0.15) |
| right 1 in 4, else its own folder | 0.31 (0.01) | +0.003 (0.02) | 0.39 (0.10) | 0.92 (0.72) |
| never right, a near miss | 0.03 (0.00) | −0.025 (0.00) | −0.05 (0.00) | 0.47 (0.00) |
| *`line`* | 0.40 | — | 0.31 | 0.80 |

- **The folder is right by itself at 0.32 of the notices**, so the second row is right at
  about 0.83 of them, and the fourth at 0.66.
- **`OM-a`, `OM-b` and `OM-c` ask for a model that is right at some eight notices in ten, and
  errs narrowly.** `OM-d` asks how it errs: one that errs narrowly mostly holds it even in the
  sixth row.
- **`OM-e`** asks for about 0.45 on a list where the line is right at 0.35.
- **The check does not carry a poor answerer**: the program that is never right is above
  every free arm on 0.03 of the lists.
- **`OM-f`** was 15 of these 25, and holds 0.88 of the time.
- **A stand-in errs blindly, and the model will not.** The table says what each line asks
  for, and forecasts nothing.
- **On all 37 lists**, development included, the same table reads alike, a little lower in
  its lower half.

**What the drafter expects, written down so the scoreboard can score it.** **`OM-d`, `OM-e`
and `OM-f` hold; `OM-a`, `OM-b` and `OM-c` are refuted. The bet is `OM-b`'s refutation**: that
the model is not worth a point over a program that hands over the line that failed. The
drafter thinks it will be right at about half of the notices, and will err on the narrow side,
since its text tells it what a wide answer takes away. **Trusted most**: `OM-f`. **Trusted
least**: `OM-d`. On `STATUS.md`'s scoreboard, 117 of 306 adjudicated rows were refuted.

**What writing the package corrected in this draft**, on 2026-12-31, with no line, row or
choice of §2 moved.
- **One sentence of the system prompt, and one of the refusal** (§13). They said that at most 2
  of the silent decisions counted could come *after the reviewer first named this owner there*.
  §3 counts from the first notice on a file that the new lines would decide, which leaves out
  the files that a later line already gives to that owner. The texts now say what §3 counts.
  On the 37 spent lists, a proposer that never errs had 1,735 answers taken, and the old words
  would have called 35 of them refused.
- **What §3 had left open**: a space in a pattern, which notices start `since`, what a proposer
  that never errs does where no line is in force, and an empty answer.
- **What a run may read.** A run is played over a year from which every later list has been
  taken out, and `OM-g2` checks that nothing it does or says hangs on them.
- **§7's `OM-g1` does not count again** the stars or the steps of the search, which no history
  holds.
- **§8**: the two smoke lists have their names, and the session starts with the lists whose
  first quarter heard the most, since those runs are the longest.
- **§9**: the second version plays the session too.
- **§10's tree** has two modules more, and says where the answers stay.
- **§0's table and §1's counts came back as they were.**

---

## 1. What is being bought, and what is already paid for

**Nothing is paid for.** The histories are public, and the drafter's machine already holds
them, taken by `real_drift/fetch.py`.

**The lists, by a rule fixed before any was fetched.** Public repositories that are nobody's
fork, with 3,000 to 15,999 stars on 2026-12-30, whose `CODEOWNERS` weighs 1,000 bytes or more.
One an organisation, the most starred. No organisation of `PLAN_REAL_LISTS.md`'s or
`PLAN_REAL_DRIFT.md`'s lists enters.

| step | repositories |
|---|---|
| with those stars | 19,835 |
| with a `CODEOWNERS` | 1,729 |
| of 1,000 bytes or more | 333 |
| of an organisation not read before | 264 |
| with 200 commits in the year, and a list at its start | 157 |
| one an organisation | 145 |
| whose history was fetched | 145 |
| with 200 arrivals, and a line in the list at the start | 136 |
| **flagged in draw 0** | **33** |

**The 33**, by name:
ag2ai/faststream · apecloud/kubeblocks · armbian/build · awslabs/mcp · brave/brave-core ·
camunda/camunda · cloudflare/workerd · DataDog/datadog-agent · element-hq/element-web ·
firebase/firebase-js-sdk · flashinfer-ai/flashinfer · fleetdm/fleet · freebsd/freebsd-src ·
kubevela/kubevela · kvcache-ai/Mooncake · LearningCircuit/local-deep-research ·
loft-sh/vcluster · mdn/content · MetaMask/metamask-extension ·
modelcontextprotocol/modelcontextprotocol · open-edge-platform/anomalib ·
open-quantum-safe/liboqs · paradedb/paradedb · paradigmxyz/reth · pytorch/torchtitan ·
raycast/extensions · RevenueCat/purchases-ios · RLinf/RLinf · root-project/root ·
SchemaStore/schemastore · unitycatalog/unitycatalog · wasm-micro-runtime/wasm-micro-runtime
· ydb-platform/ydb.

| quartiles | the 33 | all 136 |
|---|---|---|
| arrivals | 725 · 2,000 · 2,000 | 730 · 1,580 · 2,000 |
| lines at the start | 15 · 42 · 84 | 13 · 30 · 65 |
| files at the start | 1,351 · 3,087 · 13,496 | 1,914 · 4,430 · 12,897 |
| stars | 4,500 · 6,284 · 9,647 | 4,393 · 6,626 · 10,068 |

- **One list is far larger than the rest.** `raycast/extensions` starts with 2,495 lines over
  70,022 files, and changed its list some 2,670 times. The next longest has 731 lines. No row weighs
  it more than another list, but for `OM-c`, where it has 1,500 arrivals of 35,744.
- **In the first quarter** their notices were 8, 19 and 32 in quartiles, and said that `climbs`
  got 0.068, 0.108 and 0.217 of its arrivals wrong.
- **The flag hardly turns on the draw.** It takes 33, 31 and 31 lists in the three, and 27 in
  all of them.
- **The rows read 35,744 arrivals.** To hold, `OM-a` and `OM-f` need 17 of the 33 lists, and
  `OM-d` 30.

**What is bought: the model's answers in 33 runs**, one a list, and a smoke run.
- **The asks.** On the 25 lists a run asked about 57 notices on average with answers always
  right, and 88 with answers always wrong. **So 2,000 to 2,600 first asks** for a model in
  between, and the drafter expects a second for one in five.
- **The length.** The text is 2,791 characters, and a message 10,000 in the median and 28,600
  at the most. That is some 4,600 tokens read.
- **The price.** Asked about one notice at a time, this model wrote 4,800 to 6,300 tokens on
  average in `PLAN_MODEL_EDIT.md`'s sessions that did so. At $0.06 a million tokens read and $0.22
  written that is $0.0015 a call, and **some $3 to $5 in all**. If it wrote as much as
  at ten notices, it would be about $8. The bills have run up to a fifth above those rates.
- **The time.** Some 25 seconds a call, one after another inside a run. Eight runs at a time,
  **two to three hours**. The longest run, with 150 notices, is more than one.

**What is free**: every other arm, the checks and the scoring. All of them take minutes.

---

## 2. The choices that have to be made at signature time

Ten. **Signing §0 adopts the drafter's choice in each unless the signature line says
otherwise.** Sergi has asked for the package with all of them as they stand. Who launches
(§2.10) is still his to say.

### 2.1 New repositories, and not earlier years of the 149 — Sergi's to confirm

- **The drafter had proposed the earlier years** when Sergi asked for this plan. Two things
  argue against them. The model may have read those lists, and who kept each folder in 2024 is
  what the notices ask. And their last year has been read here, list by list.
- **The new ones are smaller**: 3,000 to 16,000 stars, where the 149 had 16,000 or more. What
  holds on one kind may not on the other.
- **The alternative** is the year before, on those of the 149 that had a list then. It would
  have to be fetched, and §1 counted again.

### 2.2 Only the lists the flag takes — the drafter recommends it

- **It is what a deployment could do**: run a free rule for a quarter, count what it was told,
  and decide. The flag is raised by the very notices the run hears, draw 0's.
- **Its line is `early.py`'s**, one arrival in twenty, and was not looked for here.
- **The alternative** is every list that moves, which only the whole year tells.

### 2.3 A program in the model's place — the drafter recommends it

- **Without `line`, a win over the closed plan's free arms could be the check's or the late
  start's.** In the rehearsal `line` beat every one of them on 10 lists of 25 with no model at
  all.
- **It was found on spent lists**, and its place in `OM-b` rests on them. If it does worse on
  these, `OM-b` is easier than §0 says, and `OM-a` is not.
- **The alternative** is `climbs` in `OM-b`. In the rehearsal a program right one time in four,
  and narrow otherwise, was 0.027 above it on the median list.

### 2.4 The check — the drafter recommends it

An answer is refused if, for each notice it puts right, it takes away more than 60 silent
decisions of the last 500 arrivals, or more than 2 of those made after the first notice for
that owner in the same files.

- **Silence before the first notice says little.** If a folder changed hands today, all that
  is remembered of it speaks for the old owner. Silence after it is evidence: once a folder
  has changed hands, about half of its arrivals draw a notice.
- **A refusal is not final.** The model is told the three counts and answers once more. If
  that is refused too, `climbs`' move is made.
- **60 and 2 were chosen on the spent lists**, among the last six pairs tried. With 30 and no
  second count, a program that never errs, or errs narrowly, got less, and one that errs by a
  near miss got as much.
- **No promise to old notices.** An answer may undo one, since a folder can change hands
  twice. `climbs` and `checked` never do, and in the rehearsal the promise alone cost a
  perfect proposer a quarter of what it would have got.
- **The alternatives**: no check, where a program that is right half of the time and guesses
  the other half ended below `climbs` on 14 of the 25 lists; or the closed plan's price of
  three, which refuses right answers.

### 2.5 One notice at a time, from the second quarter — the drafter recommends it

- **At once and not by tens**: nothing waits, as with the free arms, and the ask after the last
  arrival that `PLAN_GROWN.md` had to read apart does not exist.
- **150 notices a run at most.** After them `climbs`' move is made. In the rehearsal 1 of the
  37 runs reached it with a program that never errs, and 14 with one that always does.
- **The alternative** is to ask by tens, at a fifth of the calls. A deployment would wait with
  files going to the wrong owner.

### 2.6 One draw a list — the drafter recommends it

- **More lists say more than more draws of one.** All the flagged ones are in already.
- **The alternative** is two draws a list, at twice the price.

### 2.7 What leaves this machine, and what is committed — Sergi's to confirm

- **To OpenRouter and DeepInfra go paths, patterns and teams' names of public repositories.**
  A person's handle never goes: people are numbered as they appear, and a team loses its
  organisation. The repository is not named. Its paths may give it away.
- **To git go numbers and digests alone**, as in `PLAN_REAL_DRIFT.md`: which arrivals were
  decided right, what each answer moved, and its tokens, seconds and generation id. **The
  model's answers quote other people's paths**, so they stay in a folder outside git, with
  their digests in the record.
- **So the rows come again from the record, and nobody else can read the answers.** That is
  the price of rule F.

### 2.8 The model, the text and the ceiling — the drafter recommends them

- **`deepseek/deepseek-v4-flash` on DeepInfra's fp8 endpoint**, by the rule agreed on
  2026-11-06, with no bridge. Reasoning is on at high effort, and an answer may run to 32,000
  tokens.
- **The text is in English**, where the loops' are in Spanish: the paths and the names are.
- **Eight runs at a time.** Inside a run every arrival waits for the one before.
- **A ceiling of ten dollars**, counted at those same rates, as the closed plans count. Past it
  no new run starts.

### 2.9 The package before the signature — the drafter recommends it

It is written, and `--dry-run` passes but for the signature. The errors it found in this draft
are corrected, and dated in §0.

### 2.10 The name, and who launches

- **`PLAN_REAL_MODEL.md`**, rows `OM-a` to `OM-g`, for *owners* and *model*; package
  `real_model/`, records in `results_real_model/`. `OM` names no thread. The naming is Sergi's
  to overrule.
- **Who launches the session is Sergi's to say**, with no recommendation. The agent has done
  so for every paid plan since `PLAN_CHANNEL.md`.

---

## 3. The arms, the ask and what is scored, exactly

**What `PLAN_REAL_DRIFT.md` §3 defines stays as it writes it**, and is called from
`real_drift/` with its seeds: a history, the arrivals, the channel, the last list, the known
files, the seven closed arms, `righted`, `turned` and what is remembered. This plan reads draw
0 of its channel.

**The first quarter** is the first `n // 4` of a list's `n` arrivals. **The flag**: `climbs`'
notices in it, times two, over `n // 4`, is 1/20 or more.

**The places.** A new line goes just below the line that decides the file, in the order of a
`CODEOWNERS`, so it wins over that one and loses to every later one. If no line matches the
file, it goes first.

**`model` and `line`**, from the arrival `n // 4` on, over the list, the log and the notices
that `climbs` had then:

```
at a notice that file p is t's, the first 150 of the run:
    patterns = the model's answer          (line: the pattern of the line that decides p,
                                            or none if no line does)
    if none of them matches p, the pattern of p alone joins them
    R        = the paths they match, less those a later line matches
    righted  = the remembered notices, this one among them, wrong before and right after
    turned   = the silent decisions remembered that R makes otherwise,
               less those it makes the same again
    since    = the silent decisions remembered in R, not t's, that came after the first
               remembered notice in R that names t
    refused if turned > 60 * righted or since > 2 * righted
    not refused:  the patterns go to t, in their place
refused, or no pattern:  the model is asked once more; then, and for line at once,
    climbs' move
after the 150th notice:  climbs' move
```

- **A pattern** is read by `real_lists/paths.py`, as a line of a list is. A space in it is part
  of the name. One that GitHub would not take is dropped. An answer with none left, or with more
  than fifty, is unreadable.
- **An unreadable answer** is asked again with §13's message, once a notice, and does not count
  as the second ask. An empty one stands as `...` in that conversation, since an empty turn may
  be refused.
- **`since` is counted from any notice of the last 500 arrivals**, a file's older ones too, where
  `righted` reads the last of each file.
- **`climbs`' move** is that arm's own choice on the list as it stands.

**What the message holds** is §13's example, with these limits: 5 owners a folder, 40 names a
folder, 30 lines a section, those that decide the most files, and the 40 latest notices. **All
of it is what the arm knows at that arrival**: its own list, the log, the notices and the known
files. The list in force is in none of it but by the notices.

**The masks.** `@org/team` becomes `team:team`, with a number after it if two organisations
share the name. Anything else becomes `person-N`, by order of appearance in the run.

**An exact answer** (`OM-e`). Of the files known at that arrival that no later line of the
arm's list matches, take those the answer would give to `t` and that are not `t`'s already.
It is exact when they are the same files that the line in force would give so. Where that line
is none, the file alone is right. An unreadable first answer is not exact, and the line that had
decided is not either where no line did. §0's program that is always right has no pattern to give
where no line is in force, and `climbs`' move is made.

**Scores are whole counts** and are compared as integers. The channel's draw for an arrival is
the same in every arm.

---

## 4. The reference figures, with the record that owns each

No row reads one.

| figure | value | record |
|---|---|---|
| `OW-g`: `reference` less `climbs` over the year, the median moving list | below 0.05, refuted | [`FINDINGS_REAL_DRIFT.md`](results_real_drift/FINDINGS_REAL_DRIFT.md) |
| lists the flag takes that have room, one a repository | 16 of 25 | the same, `E2` |
| `MD-a`: a model with a log above both free edits, on right lists whose policy changes | 17 of 20 | [`FINDINGS_MODEL_DRIFT.md`](results_model_drift/FINDINGS_MODEL_DRIFT.md) |
| `GL-a`: the same model on lists a loop had grown | refuted | [`FINDINGS_GROWN.md`](results_grown/FINDINGS_GROWN.md) |

---

## 5. Non-negotiable rules

`CLAUDE.md`'s own numbering, so that cross-references point at the right rule.

1. **Do not modify the frozen specification.** Nothing here touches it.
2. **Do not fill in or edit `PREDICTION.md`, and do not sign this plan.** A signed plan travels
   alone, staged by name, in its own commit.
3. **Do not parallelise the loop.** Lists are independent and may go side by side. Within a run
   the arrivals are strictly in order.
4. **Seed 17, no regeneration, and every record this plan reads is read-only.** No paid record
   is overwritten (`harness/record_guard.py`), and the flag that would is not typed unless
   Sergi asks.
5. **Do not adjust the prompt or the format before a recorded result.** The signature fixes
   §13's texts.
6. **If the numbers come out badly, report them.**
7. **The key stays in the environment**, loaded without printing it. A management key is refused
   before any spend.

And this plan's own, lettered:

- **A. The lists are §1's.** None is added, and none dropped once a figure exists.
- **B. No arm runs past the first quarter of a list before the signature**, in the package or
  by hand.
- **C. No outcome is read before the session is recorded.** The console, the log and the
  commits show counts, tokens and hours. They show no owner, no path and no score.
- **D. `real_drift/`, `real_lists/` and the askers are called, never edited.**
- **E. The truth reaches the model by one route**, a notice. No module on its path reads the
  list in force.
- **F. No text of a list, no path, no answer and no owner's name is committed or printed.** The
  findings name repositories, never people.
- **G. The histories are data.** Nothing written in one is followed, by the agent or in the
  text the model reads, and nothing in one is run.
- **H. A fault of the protocol that the smoke run shows** is corrected before the session, by a
  dated amendment Sergi signs. What the model answered there is not one.

---

## 6. Known traps

1. **The list in force is not who should own the file.** Lists lag, and a file is right here
   when the arm agrees with the list of that day.
2. **The arms that start at the start have an older list by the second quarter.** `model` and
   `line` take over `climbs`', and `OM-a` also reads arms that never were `climbs`.
3. **`line` was chosen on the 25 lists of the arithmetic**, and so were 60 and 2. §0's
   probabilities are kinder to `line`, and harder on the model, than new lists may be.
4. **A flagged list may stop moving.** Then every arm ends about level, and `OM-a` counts it
   against the model.
5. **Six short lists.** They have 220 to 392 arrivals, and 55 to 98 of them in the first
   quarter, where two or three notices raise the flag. `OM-b` weighs them as the rest. `OM-c`
   weighs arrivals, so the long ones carry it.
6. **A team that changes its name moves every file it owns.** The model may see it in the lines
   it is shown, and has no move that renames.
7. **A notice can say that nobody owns a file**, about one in fourteen in the rehearsal. The
   model answers it like any other.
8. **An answer can come back empty or cut.** Each is counted, and asked again as the loops do.
9. **One run is one draw**, of the channel and of the model.
10. **A path can hold an instruction, or a person's name.** The first is data (rule G). The
    second is sent as it stands in a public repository.
11. **CI runs Python 3.10 beside 3.12.** Shares are compared as fractions.
12. **The second count of the check forgets a folder that was handed over file by file.** Each of
    those files has its own line by then, above the new one's place, so the new lines do not
    decide it and its notice starts no count. The check is as §0's table measured it, and the
    texts say so.

---

## 7. Blocking checks, before any record is written

All free. `python3 -m real_model.run --dry-run` runs them, spends nothing, writes nothing, and
prints no figure of the lists but §1's counts. **Any failure stops the plan.**

- **OM-g1 — The material is the one counted here.** The suite is green. The histories have
  these digests, of `PLAN_REAL_DRIFT.md` §7's rows, and §1's counts come back from the 145 on.
  The stars and the search before them are not in the histories, and are not counted again.

  | what | sha256 |
  |---|---|
  | the 145 histories | `1a7bab21465bdc41040245e0724b4287660f3dc302ce5bc4b2e259c3fe725815` |
  | the 33 flagged | `3c200d5d51c2e30defc8029688bb4f44327f0ab7ded7d8bc6cfcd6079cbc141d` |

- **OM-g2 — The texts and the request.** The package's texts are §13's, character for
  character, the example among them. No handle of a person is in any message of the rehearsal's
  runs. The request is the loops', with their pin. No module on the model's path names a truth,
  in a name or a string. A run over a year without its later lists says and decides the same.
- **OM-g3 — The runs do what §3 says**, on the rehearsal's 37 lists.
  - With no answer at all, `model` decides every arrival as `climbs` does.
  - A second version, plain and sharing no code with the first, decides every arrival alike for
    `line` and for three of §0's programs. It stands on `real_drift/plain.py`, that plan's own.
  - §0's table comes back.
  - A run resumed gives the record it would have left whole.
- **OM-g4 — The signature** (§10).

---

## 8. The calls (gated on §0)

- **The smoke run**, on two spent lists: the first two by name of the 25, `airbytehq/airbyte` and
  `apache/airflow`. Twelve notices each, from the second quarter.
  - **It passes** if every answer came from the pin, reasoned and ended `stop`, and at least
    twenty of the twenty-four notices got a readable one. If it does not, nothing else starts
    (rule H).
  - **Its bills, read by generation id, price the session.** They are 24 first asks, and the
    findings say so.
- **One session**: the 33 runs, eight at a time, those whose first quarter heard the most first.
  It is one record, `results_real_model/session.json`, with `call_attempts` from
  `harness/call_record.py`.
- **A run that dies keeps what it paid for.** Each answer goes at once to a file of its run in
  `scratch/real-model-2026-12/answers/`, outside git, and the same command resumes there. A call
  served from that file keeps its own seconds. The files stay there: the record has their
  answers' digests, and the scoring needs their words.
- **A call refused for the rate is waited out**, as in the loops. Once every wait is spent, or
  five asks of a run have failed in a row, that run stops and waits to be resumed.
- **A failed call is asked again with the same messages.**

```
PYTHONHASHSEED=0 .venv/bin/python -m real_model.run --smoke
PYTHONHASHSEED=0 .venv/bin/python -m real_model.run --session
```

- **If the agent launches it**, a supervisor detached from its harness runs it, and commits the
  record alone through the pre-commit hook, with a message that shows no more than rule C
  allows. It never overwrites a record, never pushes before Sergi asks, and never merges.

> **[AMENDED 2026-12-31 — drafted by Claude after the session's first launch, with 30 of its 33
> runs finished and before anyone had read an outcome. One change to how a call refused for
> lack of credit is recorded.]**
>
> **What happened.** From about 11:33 UTC the account had no credit left, and OpenRouter began to
> refuse calls with HTTP 402. The session stopped at 11:51. The 30 finished runs hold no failed
> call. The other three, the 24th, the 29th and the 32nd in this section's order, went on for a
> while, because some of their calls still came back. Between them they kept 11 calls as failed,
> each refused on its three attempts, and 29 answers given after the first of those.
>
> **What the text as signed does with that.** It stops a run at five failed calls in a row, and
> keeps a call that failed among others as one the model did not answer. So 11 notices would
> count as unanswered by a model that never saw them.
>
> **The change.**
> - **A call refused for lack of credit on its last attempt is an outage, never an answer.** Its
>   run stops there, at the first one. Nothing of the call is kept, and the same command resumes
>   there.
> - **The three runs go back to their first such call.** What they kept from it on, the 11
>   refusals and the 29 answers, is set aside in a folder of its own beside the kept answers, and
>   is asked again. The 29 were given on lists that lacked what the refused calls would have
>   written.
> - **What was set aside stays counted.** It cost $0.05 at §1's rates, which the ceiling goes on
>   counting. The session's record holds those calls apart from the runs, under rule F, and no
>   row reads them.
>
> **What does not move**: the lists, the texts, the check, the asks, the rows, their lines, the
> pin and the ceiling. No finished run is asked anything again. The code's digest moves with this
> change, so the session's differs from the smoke run's.
>
> **The gate now asks for two signatures**, §0's and this one. Until this line is filled in,
> every writer of the plan refuses.

**Signed by Sergi: Sergi Parpal (date: 2026-12-31)**

---

## 9. Scoring (free)

`python3 -m real_model.sample` writes `results_real_model/population.json` first, before any call:
the commits that fix each history, and the flag of each list. `real_drift/fetch.py` can take the
histories again by them. `PYTHONHASHSEED=0 python3 -m real_model.score` writes
`results_real_model/score.json`, after `OM-g1` to `OM-g3` and once the session has its record.
`results_real_model/FINDINGS_REAL_MODEL.md` then owns every figure.

1. **It plays every run of the model again from its kept answers**, whose digests must be the
   record's. The decisions must be the recorded ones. Otherwise the stage stops and no row is
   read.
2. **It plays the free arms and `reference`** on every list, in draw 0.
3. **It adjudicates `OM-a` to `OM-f`**, each with its label.
4. **It plays `model` and `line` again in the second version**, on the lists of up to fifty million
   files times lines: all but `raycast/extensions`, which the record names and which is played
   apart, before the findings are written.

**`OM-g`, reported:**
- **Every arm on every flagged list**, by quarter, and over the whole year.
- **`model` against each free arm alone**, and how often each was the best.
- **The rows without the arrivals nobody owns**, without the six short lists, and with the rows
  that count lists read on those where `reference` has room.
- **What a right answer was**: the file, its folder, the line, another folder, or none of them;
  and how often the model, `line` and `climbs`' move named each.
- **How it errs**: too wide, too narrow or both, in files known and in the arrivals each error
  went on to cost.
- **The check**: how many first answers it refused, how many of those were exact, what the
  second answers did, and how often `climbs`' move was made.
- **`line` and the file's own folder in the model's place, and a proposer that never errs
  behind the same check.** With them, how much of what the model lacks is the check's.
- **The flag**: the unflagged lists' room beside the flagged ones', and the other two draws'.
- **The calls, the tokens, the bill and the seconds.**

---

## 10. The gate, and where the code lives

**The gate.** Every module of this plan that writes a record refuses while §0 is unsigned,
before it builds a client, measures or writes. It reads `PLAN_REAL_MODEL.md` and no other plan,
and counts every line that starts with the words *Signed by Sergi* in bold. The counting is
`reuse/plan.py`'s, called, and a line without a name or a date counts as blank too. No flag
skips it. `--dry-run` runs `OM-g1` to `OM-g3`.

**Constants fixed here and pinned by tests**: the lines, 1/2, 0.01, 1/2, 9/10, 0.10 and 1/2,
and `OM-f`'s 1/20; the floor of five notices; the flag's quarter and 1/20; draw 0; `ALL = 60`,
`SINCE = 2` and `WINDOW = 500`; `NOTICES = 150`; `ASKS = 2`; `PATTERNS = 50`; the message's
limits, 5, 40, 30, 40 and 10; `AT_A_TIME = 8`; `MAX_TOKENS = 32000`; `STOP_AT = 10` dollars; §7's
digests and §1's counts.

```
real_model/__init__.py
real_model/plan.py       the gate and the constants
real_model/material.py   the lists, their digests, the flag
real_model/sample.py     Stage A: which lists, and what fixes them
real_model/texts.py      §13, the masks and what a message holds
real_model/loop.py       §3's arms over real_drift/play.py
real_model/plain.py      the same from §3 over real_drift/plain.py, sharing no code with the rest
real_model/run.py        the smoke run and the session; the only module that spends
real_model/gates.py      OM-g1 to OM-g4
real_model/rows.py       the rows and §0's arithmetic, from whole counts
real_model/readings.py   the readings of OM-g, from the records alone
real_model/score.py      every run played again, and the rows and the readings written down
tests/test_real_model.py
```

**The plumbing, in the same commit as the modules.**
- `real_model` joins `CODE_ROOTS` in `harness/provenance.py` and the roots the oracle scan
  walks. `real_model/run.py` joins the guarded writers of `tests/test_writer_lists.py` and the
  call sites of `tests/test_call_record.py`.
- The histories and the answers live under `scratch/`, which `.gitignore` leaves out. A file of
  answers beside the records joins it.
- The README's table of writers, its dry runs, its tree and its table of tests gain their lines.

---

## 11. Definition of done

- [ ] The smoke run and the session have records with `code_dirty` false. Sergi's sandbox leaves
      placeholder files in the root, which set `git_dirty`.
- [ ] `OM-g1` to `OM-g4` passed before any record was written.
- [ ] `results_real_model/score.json`, with `_env`, and `FINDINGS_REAL_MODEL.md`, which owns
      every figure, the rehearsal's included.
- [ ] Every record and every text of the plan scanned for the lists' owners and paths before it
      is committed.
- [ ] The suite green on 3.10 and 3.12.
- [ ] `STATUS.md`: the scoreboard gains the `OM` thread, six adjudicated rows and one reported,
      with `OM-f` marked as repeating a POST-RUN clause, and *What this does not show* gains its
      limits. `tests/test_prose_tables.py` gains its record and its findings.
- [ ] `IDEAS.md`: *A model on the lists with room* struck as answered, what this opens, and the
      file's opening and status date.
- [ ] This plan indexed in `README.md` and `CLAUDE.md` once it is signed and operative, and not
      before.
- [ ] Code, each record and this plan in separate commits, the plan and its signature alone in
      theirs.

---

## 12. What this plan cannot settle, declared before it runs

1. **Another model.** A stronger one may be right as often as §0's table asks.
2. **What the model knows of a repository, apart from what it is shown.** No arm hides the names
   or the paths.
3. **The lists the flag misses**, about half of those with room.
4. **A reviewer who errs**, or who hears more or less than half.
5. **A loop that writes a list from nothing.** Here the list exists, and it is repaired.
6. **Whether another check, or none, would suit the model better.** `OM-g` says what the check
   refused, and not what the run would have become.
7. **What asking by tens would lose.**
8. **Support manuals.** These are ownership lists.

---

## 13. The texts the model reads

A signature adopts them. The package holds them, and `OM-g2` holds the package to this section.

**The system prompt.**

```
You keep the ownership list of a software repository. Each line of the list gives an
owner the files that a pattern matches. When somebody changes a file, its owner is
asked to review the change.

The list was right once. Since then a folder may have been handed over whole, a team
may have been renamed, split or joined to another, a new part may have been given an
owner, or somebody may have been added to a line or taken off it. Nobody has told you
which.

Now and then a reviewer tells you that one file belongs to another owner. They are
never wrong, and they speak of one file at a time. They catch about half of the
mistakes, so that nobody complained of a file does not prove that its owner is right.
And a file that was right months ago may have changed hands since.

YOUR TASK. A reviewer has just named the owner of one file. Say which files go to that
owner along with it: all those that changed hands for the same reason, and no others.
- Too narrow, and the same mistake will come back file by file.
- Too wide, and you take files from owners who had them rightly.

HOW A PATTERN IS WRITTEN
  /src/net/          everything under that folder
  /src/net/http.go   one file
  /src/net/*.go      the files of that kind directly in that folder, and not deeper
  /src/**/tests/     every folder of that name under /src, at any depth
  *.md               the files of that kind anywhere
  *                  everything
There are no exceptions with "!" and no "[ ]". The last line that matches a file
decides it. Your patterns are written just below the line that decides the file now,
so the lines further down go on deciding what they match, and you do not have to
avoid their files. To hand over all that a line decides, repeat its pattern.

WHAT YOU ARE SHOWN
- Owners are written "team:name", or "person-7" for a person. Several joined by " + "
  own a file together, and are one owner. "nobody" means that the file has no owner.
- Only the last 500 changes are remembered, and only what they say is counted.
- "The last changes there" gives up to ten of them in order. "ok" is a change that drew
  no complaint, "named" one where the reviewer named this same owner, the change you are
  asked about included, and "other" one where the reviewer named somebody else. If a
  folder changed hands, about half of the changes after that day are "named", and those
  before it are "ok".

WHEN YOUR ANSWER IS REFUSED. For each reviewer's notice that it puts right, it may take
away at most 60 of the changes remembered that drew no complaint, and at most 2 of those
that came after the first notice for this owner on a file that your lines would decide.
Past either, it is refused.

Answer with one JSON object and nothing else:
{"patterns": ["<pattern>", ...], "why": "<one sentence>"}
```

**A message**, whole, on a repository made up for this plan. Where the model is asked, these are
the sections, and one with nothing to show is left out.

```
THE FILE: /src/net/http/server.go
IT BELONGS TO: team:network
THE LIST GIVES IT TO: team:http2, by the line /src/net/http/

THAT LINE decides 4 files
  the last changes there, the oldest first: ok ok ok ok ok ok ok ok other named

THE FOLDERS ABOVE IT, from its own to the root
  /src/net/http/  4 files, now of: 4 team:http2
      changed lately, no complaint, while of: 10 team:network
      other files named by the reviewer lately: 1 team:http2
      the last changes there, the oldest first: ok ok ok ok ok ok ok ok other named
  /src/net/  6 files, now of: 4 team:http2, 2 team:network
      changed lately, no complaint, while of: 16 team:network
      other files named by the reviewer lately: 1 team:http2
      the last changes there, the oldest first: ok ok ok ok ok ok other ok ok named
  /src/  9 files, now of: 4 team:http2, 3 team:web + person-1, 2 team:network
      changed lately, no complaint, while of: 16 team:network, 9 team:web + person-1
      other files named by the reviewer lately: 1 team:http2
      the last changes there, the oldest first: ok ok ok other ok ok ok ok ok named
  /  12 files, now of: 4 team:http2, 3 team:web + person-1, 2 team:core, 2 team:network, 1 person-2
      changed lately, no complaint, while of: 16 team:network, 9 team:web + person-1, 5 team:core
      other files named by the reviewer lately: 1 person-2, 1 team:http2
      the last changes there, the oldest first: ok other ok ok ok ok ok other ok named

IN ITS FOLDER, /src/net/http/
  client.go, h2_conn.go, h2_frame.go, server.go

AND IN THE ONE ABOVE, /src/net/
  dns/ (team:network), http/ (team:http2)

THE LINES THAT DECIDE FILES THERE, in the list's order
  /src/net/  team:network  [2 files]
  /src/net/http/  team:http2  [4 files]

THE REVIEWER'S LATEST NOTICES, the newest first
  (2 changes ago) /docs/net.md belongs to person-2
  (8 changes ago) /src/net/http/h2_conn.go belongs to team:http2

Which files go to team:network?
```

Three sections are not in the example, because it has nothing for them: `WHAT ELSE <the owner>
IS GIVEN`, `WHAT IS GIVEN TO OWNERS WHO SHARE A NAME WITH THEM` and `WHAT ELSE <the owner the
list gives> IS GIVEN`, each with its lines as above. Where no line decides the file, the head
says *since no line matches it*. A place with two notices for the owner or more adds to its last
changes: *Since the first notice for them, N changes ago: n notices, m with no complaint*.

**When an answer cannot be read**, after it:

```
That could not be read. Answer with one JSON object and nothing else:
{"patterns": ["<pattern>", ...], "why": "<one sentence>"}
Write at least one pattern, in the form explained above.
```

**When it is refused**, after it, with the three counts of §3:

```
Refused. Those patterns put right {righted} of the reviewer's notices, and take away {turned}
changes remembered that drew no complaint, {since} of them after the first notice for this
owner on a file that they would decide.

Answer again, with other patterns, in the same form.
```
