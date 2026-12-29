# At a reported error, a model writes the repair, beside two repairs that cost nothing — findings

Record opened on December 23, 2026, under
[`PLAN_MODEL_EDIT.md`](../PLAN_MODEL_EDIT.md). Sergi signed §0 on 2026-12-19,
before any figure below existed. The signature was committed alone on
2026-12-22, as `e57e92d` on the branch of #375, which is `eaa7efd` on `main`.
- **The plan, its package, the signature, the smoke run, the six sessions, the
  stage, this record, the indexes and the banner that closes the plan** reached
  `main` in #375, merged by rebase on 2026-12-23 at Sergi's word, once CI was
  green.
- **The rebase gave the branch's commits new hashes.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`: the package's
  `5d4a5ca` is `7fc8405`, the signature's `e57e92d` is `eaa7efd`, the last
  session's `01249a6` is `1fce798`, and the stage's `de10020` is `5a9181a`.
  Every record's `_env` names a commit of the branch, as it was when the record
  was written.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

The stage's record, [`score.json`](score.json), names in its `_env` the commit
it was written from: `01249a6`, the last session's.
- **Its code digest is `6d160d829b31d567`, and `code_dirty` is false.** The
  smoke run and the six sessions have the same digest. Rebuilt from git's trees,
  it is the same at the package's commit, the signature's, the last session's,
  the stage's and #375's last, `d6a972d`: no line of code changed between the
  package and the stage.
- **`git_dirty` is true in every record, for files that are not the
  repository's.** Empty placeholder files sat untracked in the repository's
  root, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as §11 of the
  plan foresaw. No module reads them, and no commit staged one.

**[NOTE 2026-12-23, later] And a POST-RUN record.** [`changes.json`](changes.json)
is the POST-RUN reading of one thing this record left free.
- **It was written from `87de31c`**, on the branch of #377: the commit that
  adds the reading and its expectation. On `main` that commit is `43027ab`,
  with the same subject, tree and `git patch-id --stable`.
- **Its code digest is `3c02ade81e37b3d5`**, because `model_edit/changes.py` was
  added. `code_dirty` is false, and `git_dirty` is true for the same
  placeholders. The digest is the same at #377's last commit on `main`,
  `9093f8b`: no file it reads changed between them.
- **The reading, its record and the section below** reached `main` in #377,
  merged by rebase on 2026-12-23 at Sergi's word, once CI was green.

**[NOTE 2026-12-23, later still] And a second POST-RUN record.**
[`readings.json`](readings.json) is the POST-RUN reading of three things the
first left free.
- **It was written from `4e4d362`**, on the branch of #379: the commit that
  adds the reading and its expectation. On `main` that commit is `efd05fe`,
  with the same subject, tree and `git patch-id --stable`.
- **Its code digest is `1d1e4a2e131a15e6`**, because `model_edit/readings.py`
  was added. `code_dirty` is false, and `git_dirty` is true for the same
  placeholders. The digest is the same at #379's last commit on `main`,
  `703362b`: no file it reads changed between them.
- **The reading, its record and the section below** reached `main` in #379,
  merged by rebase on 2026-12-23 at Sergi's word, once CI was green.

**[NOTE 2026-12-23, later again] And a third POST-RUN record.**
[`missed.json`](missed.json) is the POST-RUN reading of two things the second
left free, beside the hand codes it reads, [`hand_pilot.json`](hand_pilot.json)
and [`hand_codes.json`](hand_codes.json).
- **It was written from `65827e5`**, on the branch of #381: the commit that
  adds the held-out sample's hand codes. The reading and its expectation came in
  `616bc88`, and the pilot's codes in `0f1cf3b`. On `main` those three commits
  are `b598da0`, `286bee5` and `767ea3f`, each with the same subject, tree and
  `git patch-id --stable`.
- **Its code digest is `17d56b44191e27b9`**, because `model_edit/missed.py` was
  added. `code_dirty` is false in all three, and `git_dirty` is true for the
  same placeholders. The digest is the same at #381's last commit on `main`,
  `2710b94`: no file it reads changed between them.
- **The reading, its records and the section below** reached `main` in #381,
  merged by rebase on 2026-12-24 at Sergi's word. GitHub's auto-merge merged it
  on the first green `ci-complete`, and the other run's passed two minutes
  later.

**This record owns every figure in it.**

**What it asked.** `PLAN_EDIT.md` repaired damaged lists with no model. At each
reported error its edit widened one rule of the queue the notice named and
placed it, and on policies it had never met it closed less than half of what was
wrong and broke what had been right. Putting the ticket's own row on top never
harmed and closed little. This plan asked whether a model that writes the change
does better than both.
- **The bases** are three groups of twenty lists of 29 rules. `unseen` holds
  twenty policies nobody had drawn before, with six damages each. `near` holds
  the same twenty with one damage each: a rule left out, narrowed, widened,
  given another queue or moved, four of each. `project` holds twenty copies of
  the hidden policy with six damages each.
- **The channel** is `PLAN_CHANNEL.md`'s, over the corpus's 2,000 arrivals: a
  notice names the right queue at every arrival the list leaves undecided, and
  at about half of those it decides wrongly. Each base is run once, under one
  draw.
- **The model** is the loops' own, `deepseek/deepseek-v4-flash`, on DeepInfra's
  fp8 endpoint, with reasoning on. It reads the list, the ticket, what the list
  decided there and by which rule, the queue the notice names, and the tickets
  of earlier notices. It is told that the list is a damaged copy and the five
  ways it can be damaged. It is given no manual, and on `unseen` and `near` the
  queues are named `COLA_1` to `COLA_8`.
- **It is asked in two ways.** `each` asks at every notice; `tens` at every
  tenth, with the ten together. Either hears forty notices; after them, and for
  any ticket an ask leaves, the ticket's own row goes on top.
- **A change is made only if it puts right a ticket some notice named and wrongs
  none that was right**, a check that reads no truth. The model is asked once
  more if tickets are left, told what became of each change.
- **The free repairs** are `PLAN_EDIT.md`'s, run again on these bases: `told`,
  its edit whole, and `table`, the ticket's own row. Both hear every notice.
  `undo` knows the damages, as the most a notice could bring.

**The stage ran on 2026-12-23 and adjudicated the six signed rows. All six hold,
and none is thin. `ME-g` is reported.** Stage B cost 1,462 calls in the six
sessions, $1.9362 at §2.6's rates and $2.2004 billed.

- **Asked at every notice, the model ends above both free repairs on 17 of the
  20 `unseen` policies** (`ME-a` holds), **and asked ten at a time, on 19**
  (`ME-b` holds, the bet). The median policy's run closes 0.819 and 0.874 of its
  gap by traffic, where `told` closes 0.414 and `table` 0.129.
- **On the hidden policy's copies it does so on 20 and 19 of 20** (`ME-c` and
  `ME-d` hold): a median of 0.974 and 0.976 of the gap, where `told` closes
  0.707.
- **Where one thing is wrong, it leaves the base better than it found it on 20
  and 19 of 20** (`ME-e` and `ME-f` hold). Of the model's 120 runs, one ended
  below the base it was handed.
- **It repairs nearly all that is wrong and breaks little.** Over each session's
  runs it put right 0.894 to 0.989 of what the bases had wrong, and broke 0.020
  to 0.095 times as much of what they had right. Most of what it broke lay at
  tickets that never arrived.
- **It seldom writes a damaged rule back as it was.** Asked at every notice on
  `unseen`, its last lists hold 9 of 120 damaged rules as the policy has them.
  It repairs with rules of its own.
- **Ten at a time does at least as well, at a fraction of the calls.** `tens`
  ends above `each` on 12, 10 and 11 of the bases in the three groups, and below
  on 8, 5 and 7, for 208 calls against 1,254.
- **No run of the model reaches `undo`**, which knows the damages.

**What follows, by the plan's own terms.** *"If one way of asking beats both
free repairs on the new policies, a model has something to add at a reported
error from the notices alone. A later plan can then ask what it adds inside a
loop, or beside a manual."* Both ways do. And *"the bases where one thing is
wrong say whether the model can be left to run. The edit could not."* This model
could, under a reviewer who never errs.

**The drafter called two of the six verdicts.** §0 expected `ME-b` and `ME-f` to
hold and the other four to be refuted. The bet was `ME-b`, and it held. The four
refutations it expected all held instead.

> **PROVENANCE: PRE-REGISTERED.** `ME-a` to `ME-f` were signed before any of
> their figures existed, and none of their bands was set on a development set.
> **`ME-g` is reported, not adjudicated.**
> - **The readings chosen after the verdicts say so where they stand**: the
>   notices each run heard, the runs that ended below their base, the bases each
>   row lost, and the ties on `near`. They read figures the records hold, and
>   move no verdict.
>
> **WHAT WAS SEEN BEFORE THE STAGE.** §0 declares what the drafter had seen
> before the signature: `PLAN_EDIT.md`'s record and its bases read again, the
> hidden policy's rules, the stand-ins' table, §13's texts filled in for two of
> that plan's bases, and this plan's bases counted and never run. No answer of
> this model to any of §13's texts.
>
> **Between the signature and the stage** the smoke run and the six sessions
> ran, and nothing else on these bases. No free repair ran on them before the
> stage (rule B).
> - **The consoles and the commits showed counts** (rule C): for each run, the
>   notices it heard, its asks, attempts, tokens and seconds; for each session,
>   its attempts, providers, finishes, tokens and spend at §2.6's rates. A run
>   that repairs hears fewer notices, so those counts said something of the
>   outcome, as rule C allowed.
> - **The smoke check** said that some change was made, which §8 asks of it.
> - **No answer, list, change's fate or row** was read before the stage, and
>   nothing was replayed outside it. The bills by generation id were read after
>   it.

**Each figure names its surface.**
- **Every row reads the traffic**, as `PLAN_EDIT.md`'s did: each of the 134,400
  combinations weighs its probability under `harness/domain.py`'s sampling
  distribution. It is an exact share, where the corpus is a sample of 2,000
  drawn from it.
- **The space**, where every combination weighs the same, stands beside it in
  `ME-g`.
- **The arrivals** are the corpus's. Counts of arrivals and of notices are
  counts over those 2,000.

**The words.**
- **A base's gap** is the share of the traffic it decides wrongly. A ticket left
  in conflict, or that no rule matches, counts as wrong.
- **The gap closed** by a run is the part of that gap its last list no longer
  loses: 1 when nothing is lost, 0 when the run ends where it began, negative
  when it ends below.
- **A run ends above another** when it decides strictly more of the traffic
  right. A tie counts against the claim.
- **A run** is one base under one arm. Each base was run once by each arm, so a
  base's value is one run's.

**A verdict is *thin*** when one base would turn it: 15 or 14 of 20 in the first
four rows, 18 or 17 in the last two.

---

## What was run

**Stage B**, at Sergi's word, by the agent, detached from its harness.
- **The smoke run** was launched on 2026-12-22 at 22:11, at Sergi's *"Sí,
  lánzala"*, on two of `PLAN_EDIT.md`'s bases, policy 0 and copy `hidden/0`,
  with six damages, under draw r1, both arms, ten notices each. Its checks ran
  first, from 22:11, and its calls from 22:20 to 22:24.
  - **It passed its check**: 23 asks, 22 of them first asks; every attempt that
    reached the model was served by DeepInfra, reasoned and ended `stop`; none
    was refused for the rate; some change was made.
  - **Its bill**, read by generation id: $0.0259 for 23 attempts, 19% above the
    $0.0217 §2.6's rates give. §2.6 leaves that to Sergi, and he had the agent
    launch the six sessions with the ceiling as §2.6 prices it (*"Sí,
    lánzalas"*).
- **The six sessions** were run by a supervisor, one at a time in §8's order,
  each through one launch. Inside a session four runs went side by side, each
  strictly in order. It committed each record alone through the pre-commit hook,
  with a message that gives no queue, no rule and no score, and never pushed.

| session | launched | calls from | record written | how long | runs | asks | second asks | attempts | tokens read | written | reasoning | at §2.6's rates | billed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `tens_unseen` | 22:43 | 22:52 | 23:13 | 30 min | 20 | 70 | 19 | 89 | 380,029 | 1,049,943 | 1,004,815 | $0.2080 | $0.2234 |
| `tens_near` | 23:20 | 23:29 | 23:37 | 17 min | 20 | 36 | 3 | 39 | 127,321 | 281,025 | 269,658 | $0.0570 | $0.0588 |
| `tens_project` | 23:43 | 23:52 | 00:08 | 25 min | 20 | 63 | 17 | 80 | 330,588 | 753,996 | 722,416 | $0.1522 | $0.1682 |
| `each_unseen` | 00:14 | 00:24 | 01:48 | 1 h 34 min | 20 | 569 | 40 | 609 | 2,177,350 | 3,833,574 | 3,730,559 | $0.7989 | $0.9172 |
| `each_near` | 01:53 | 02:01 | 02:36 | 43 min | 20 | 236 | 20 | 256 | 825,507 | 1,556,337 | 1,514,003 | $0.3214 | $0.3685 |
| `each_project` | 02:42 | 02:50 | 03:30 | 48 min | 20 | 361 | 28 | 389 | 1,226,298 | 1,874,304 | 1,812,397 | $0.3987 | $0.4643 |
| **all six** |  |  |  | 4 h 48 min | 120 | 1,335 | 127 | 1,462 | 5,067,093 | 9,349,179 | 9,053,848 | **$1.9362** | **$2.2004** |

- **Every attempt reached the model**, was served by DeepInfra and ended `stop`.
  None failed and none was refused for the rate, so every ask is one attempt and
  no run was resumed.
- **An attempt read 3,466 tokens and wrote 6,395 on average**, 9,053,848 of the
  9,349,179 written being reasoning. §1 of the plan had assumed 6,000 tokens an
  answer.
- **The asks came under §1's estimate** of 1,500 to 3,000, and the hours inside
  its three to seven: a run that repairs hears fewer notices. 98 of the 120 runs
  heard fewer than forty.
- **The bill**, read by generation id after the stage: $2.2004 for all 1,462
  attempts, every lookup answered, every attempt billed by DeepInfra. That is
  14% above §2.6's rates; the smoke run's bills had been 19% above. With the
  smoke run, Stage B came to $2.2262 billed and $1.9579 at §2.6's rates, under
  the ceiling of five dollars, which read §2.6's rates.

**Stage C**, `PYTHONHASHSEED=0 python3 -m model_edit.score`, on 2026-12-23 from
`01249a6`, at Sergi's *"Lanza la etapa C"*, detached from the agent's harness.
- **It started at 09:51:51 and ended at 10:00:15**, through one launch. The
  checks took almost all of it, and the scoring 13.9 seconds.
- **It played every run again from its recorded answers**, each list held to its
  digest. Every list came back as recorded, and a fresh rung 2 engine decided
  each last list as the loop had read it: 120 runs.
- **It played `told`, `table` and `undo`** on the sixty bases, over the whole
  stream and under the model's limit.
- **The record** is [`score.json`](score.json), committed alone as `de10020`,
  `5a9181a` on `main`. Zero API calls.

**The blocking checks passed again before it read a record.**
- **`ME-g1`, the material.** The suite is green: 5,119 tests, 5 skipped. The
  policies and the bases give §7's digests, and §1's counts came back.
- **`ME-g2`, the texts and the request.** The texts are §13's, every rule reads
  back, the names are the group's, the request is the loops', and the model's
  path names no truth.
- **`ME-g3`, the loop**, served by stand-ins on `PLAN_EDIT.md`'s bases.
- **`ME-g4`.** One signature line, signed.

### The material

The stage printed §1's table again, the same to every digit:

| group | gap by traffic, quartiles | least · most | gap over the space, quartiles | wrong arrivals, median | tickets noticed, least · median | no rule · absent · beaten |
|---|---|---|---|---|---|---|
| `unseen` | 0.0603 · 0.1351 · 0.1889 | 0.0236 · 0.5497 | 0.0934 · 0.1087 · 0.2125 | 273 | 18 · 130.5 | 0.00 · 0.34 · 0.66 |
| `near` | 0.0180 · 0.0299 · 0.0933 | 0.0101 · 0.1875 | 0.0067 · 0.0282 · 0.0483 | 56 | 8 · 27.5 | 0.00 · 0.35 · 0.65 |
| `project` | 0.0730 · 0.1424 · 0.2200 | 0.0369 · 0.3747 | 0.0834 · 0.1103 · 0.1988 | 265 | 28 · 125.5 | 0.07 · 0.40 · 0.52 |

- **Fewer than forty tickets** would be noticed, if nothing were changed, on 3,
  13 and 1 of the bases, in the table's order. The tickets noticed, capped at
  forty a base, come to 2,110.
- **A damage shows** on 2, 0 and 3 of the bases: a narrowed or widened rule
  allows severities 2 and 4 and not 3, which no undamaged rule does.

---

## The six rows

| row | arm | bases | statistic, by traffic | line | count | verdict |
|---|---|---|---|---|---|---|
| `ME-a` | `each` | `unseen` | ends above `told` and above `table` | ≥ 15 of 20 | **17** of 20, **0.85** | **holds** |
| `ME-b` | `tens` | `unseen` | ends above `told` and above `table` | ≥ 15 of 20 | **19** of 20, **0.95** | **holds** |
| `ME-c` | `each` | `project` | ends above `told` and above `table` | ≥ 15 of 20 | **20** of 20, **1.00** | **holds** |
| `ME-d` | `tens` | `project` | ends above `told` and above `table` | ≥ 15 of 20 | **19** of 20, **0.95** | **holds** |
| `ME-e` | `each` | `near` | ends above the untouched base | ≥ 18 of 20 | **20** of 20, **1.00** | **holds** |
| `ME-f` | `tens` | `near` | ends above the untouched base | ≥ 18 of 20 | **19** of 20, **0.95** | **holds** |

`ME-g` is reported, and everything below that is not in the table is its.

**None is thin.** One base more or less turns no verdict.

**Each base under every arm**, by traffic: its gap, the share of it each arm's
run closes, `told`'s after forty notices, and whether each way of asking ends
above both free repairs (`ME-a` to `ME-d`) or above the base (`ME-e` and
`ME-f`). A `near` base is named with its one damage.

`unseen`:

| base | gap | `each` | `tens` | `told` | `table` | `undo` | `told`, forty | `each` wins | `tens` wins |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.2107 | 0.959 | 0.946 | 0.869 | 0.163 | 1.000 | 0.860 | yes | yes |
| 1 | 0.1481 | 0.353 | 0.834 | 0.805 | 0.151 | 1.000 | 0.643 | **no** | yes |
| 2 | 0.0564 | 0.698 | 0.768 | 0.226 | 0.037 | 1.000 | −0.090 | yes | yes |
| 3 | 0.1916 | 0.476 | 0.815 | 0.730 | 0.156 | 0.999 | −0.137 | **no** | yes |
| 4 | 0.0869 | 0.934 | 0.096 | 0.010 | 0.026 | 1.000 | −0.824 | yes | yes |
| 5 | 0.1295 | 0.543 | 0.665 | 0.232 | 0.065 | 0.999 | −0.748 | yes | yes |
| 6 | 0.0414 | 0.668 | 0.949 | −1.746 | 0.077 | 0.987 | −3.170 | yes | yes |
| 7 | 0.1118 | 0.730 | 0.927 | 0.546 | 0.210 | 1.000 | 0.271 | yes | yes |
| 8 | 0.2381 | 0.832 | 0.958 | 0.815 | 0.223 | 0.998 | −0.037 | yes | yes |
| 9 | 0.5497 | 0.781 | 0.796 | 0.936 | 0.154 | 1.000 | 0.624 | **no** | **no** |
| 10 | 0.0570 | 0.873 | 0.908 | −0.010 | 0.062 | 1.000 | −0.121 | yes | yes |
| 11 | 0.1408 | 0.811 | 0.958 | 0.643 | 0.111 | 1.000 | 0.258 | yes | yes |
| 12 | 0.0236 | 0.828 | 0.864 | −0.589 | 0.025 | 0.990 | −0.589 | yes | yes |
| 13 | 0.1735 | 0.937 | 0.880 | 0.331 | 0.121 | 1.000 | 0.321 | yes | yes |
| 14 | 0.1807 | 0.895 | 0.889 | 0.792 | 0.098 | 1.000 | 0.592 | yes | yes |
| 15 | 0.0703 | 0.806 | 0.748 | 0.356 | 0.136 | 0.986 | 0.194 | yes | yes |
| 16 | 0.4306 | 0.994 | 0.931 | 0.817 | 0.168 | 0.999 | 0.259 | yes | yes |
| 17 | 0.1713 | 0.743 | 0.805 | 0.471 | 0.109 | 0.994 | 0.775 | yes | yes |
| 18 | 0.0723 | 0.886 | 0.868 | 0.182 | 0.235 | 1.000 | −1.397 | yes | yes |
| 19 | 0.0414 | 0.979 | 0.959 | −0.445 | 0.221 | 0.997 | −0.445 | yes | yes |

`near`:

| base | gap | `each` | `tens` | `told` | `table` | `undo` | `told`, forty | `each` wins | `tens` wins |
|---|---|---|---|---|---|---|---|---|---|
| 0, `out` | 0.1181 | 0.778 | 0.852 | 0.540 | 0.063 | 1.000 | −0.550 | yes | yes |
| 1, `cut` | 0.0989 | 0.933 | 0.994 | 0.734 | 0.217 | 1.000 | 0.463 | yes | yes |
| 2, `wide` | 0.0221 | 0.723 | 0.743 | −1.486 | 0.152 | 1.000 | −11.286 | yes | yes |
| 3, `queue` | 0.1875 | 0.882 | 1.000 | 0.650 | 0.062 | 1.000 | −0.576 | yes | yes |
| 4, `moved` | 0.0179 | 0.977 | 0.531 | 0.990 | 0.140 | 1.000 | 0.990 | yes | yes |
| 5, `out` | 0.0316 | 0.977 | 1.000 | −0.706 | 0.240 | 1.000 | −3.531 | yes | yes |
| 6, `cut` | 0.0101 | 0.970 | −0.065 | 0.915 | 0.285 | 1.000 | 0.915 | yes | **no** |
| 7, `wide` | 0.0109 | 1.000 | 1.000 | 1.000 | 0.068 | 1.000 | 1.000 | yes | yes |
| 8, `queue` | 0.0250 | 1.000 | 1.000 | −1.386 | 0.086 | 1.000 | −2.290 | yes | yes |
| 9, `moved` | 0.0388 | 1.000 | 1.000 | 1.000 | 0.046 | 1.000 | 1.000 | yes | yes |
| 10, `out` | 0.0185 | 0.950 | 1.000 | −0.636 | 0.049 | 1.000 | −2.263 | yes | yes |
| 11, `cut` | 0.0281 | 0.831 | 0.954 | 1.000 | 0.049 | 1.000 | 1.000 | yes | yes |
| 12, `wide` | 0.0164 | 0.854 | 1.000 | −2.607 | 0.063 | 1.000 | −8.313 | yes | yes |
| 13, `queue` | 0.0222 | 1.000 | 1.000 | −2.914 | 0.278 | 1.000 | −12.046 | yes | yes |
| 14, `moved` | 0.0373 | 1.000 | 0.535 | −1.966 | 0.038 | 1.000 | −1.972 | yes | yes |
| 15, `out` | 0.0764 | 0.900 | 1.000 | 0.907 | 0.069 | 1.000 | 0.907 | yes | yes |
| 16, `cut` | 0.0495 | 0.972 | 0.922 | 1.000 | 0.102 | 1.000 | 1.000 | yes | yes |
| 17, `wide` | 0.1594 | 1.000 | 1.000 | 0.698 | 0.228 | 1.000 | −0.469 | yes | yes |
| 18, `queue` | 0.0172 | 1.000 | 0.989 | −1.445 | 0.346 | 1.000 | −1.445 | yes | yes |
| 19, `moved` | 0.1162 | 0.808 | 0.852 | −0.341 | 0.039 | 1.000 | −0.876 | yes | yes |

`project`:

| base | gap | `each` | `tens` | `told` | `table` | `undo` | `told`, forty | `each` wins | `tens` wins |
|---|---|---|---|---|---|---|---|---|---|
| hidden/0 | 0.0520 | 0.993 | 0.993 | −0.222 | 0.024 | 1.000 | −0.348 | yes | yes |
| hidden/1 | 0.2030 | 0.993 | 0.998 | 0.802 | 0.084 | 1.000 | 0.790 | yes | yes |
| hidden/2 | 0.0754 | 0.928 | 0.968 | −0.320 | 0.051 | 0.999 | −0.269 | yes | yes |
| hidden/3 | 0.2170 | 0.955 | 0.985 | 0.883 | 0.140 | 0.993 | 0.842 | yes | yes |
| hidden/4 | 0.2210 | 0.978 | 0.989 | 0.637 | 0.143 | 1.000 | 0.620 | yes | yes |
| hidden/5 | 0.0964 | 0.974 | 0.978 | 0.917 | 0.079 | 0.990 | 0.917 | yes | yes |
| hidden/6 | 0.2254 | 0.898 | 0.966 | 0.816 | 0.183 | 1.000 | 0.575 | yes | yes |
| hidden/7 | 0.1543 | 0.991 | 0.989 | 0.720 | 0.118 | 0.997 | −0.048 | yes | yes |
| hidden/8 | 0.0994 | 0.974 | 0.934 | 0.600 | 0.136 | 0.996 | −0.109 | yes | yes |
| hidden/9 | 0.1055 | 0.854 | 0.873 | 0.782 | 0.111 | 1.000 | 0.782 | yes | yes |
| hidden/10 | 0.1443 | 0.923 | 0.746 | 0.519 | 0.115 | 0.994 | 0.465 | yes | yes |
| hidden/11 | 0.0722 | 0.968 | 0.940 | 0.829 | 0.076 | 0.986 | 0.829 | yes | yes |
| hidden/12 | 0.2676 | 0.986 | 0.989 | 0.970 | 0.246 | 0.989 | 0.959 | yes | yes |
| hidden/13 | 0.0369 | 0.880 | 0.819 | −0.976 | 0.019 | 0.945 | −1.935 | yes | yes |
| hidden/14 | 0.1406 | 0.981 | 0.975 | 0.443 | 0.104 | 1.000 | 0.403 | yes | yes |
| hidden/15 | 0.1502 | 0.991 | 0.991 | 0.586 | 0.098 | 1.000 | 0.459 | yes | yes |
| hidden/16 | 0.0662 | 0.866 | 0.529 | 0.695 | 0.101 | 1.000 | −0.021 | yes | **no** |
| hidden/17 | 0.0451 | 0.762 | 0.860 | 0.223 | 0.061 | 1.000 | −1.918 | yes | yes |
| hidden/18 | 0.3747 | 0.979 | 1.000 | 0.943 | 0.158 | 1.000 | 0.835 | yes | yes |
| hidden/19 | 0.2401 | 0.998 | 0.998 | 0.845 | 0.159 | 0.998 | 0.818 | yes | yes |

- **`ME-a` lost policies 1, 3, 9**, and `ME-b` policy 9, whose gap is the
  largest of the twenty and where `told` closes 0.936.
- **`ME-d` lost `hidden/16`**, where `tens` closed 0.529.
- **`ME-f` lost base 6**, a narrowed rule, where `tens` ended below the base, at
  −0.065. It is the one run of the model's 120 that ended below.

**What the drafter expected.** Two of the six verdicts came out as §0 wrote
them.
- **The bet held.** §0 bet that `tens` would beat both free repairs on `unseen`,
  because *"ten notices together show a fault that one hides"*.
- **`ME-a` and `ME-e` held where §0 expected them refuted.** Its reason was that
  this model, told at a reported error which rule had decided, wrote its draft
  inside that rule (`PLAN_REPORTED.md`), and such an exception leaves the fault
  where it was. Asked at every notice, the model closed 0.819 of the median
  policy's gap, and broke little.
- **`ME-c` and `ME-d` held where §0 expected them refuted.** Its reason was that
  the edit was built on the hidden policy, and `told` closes most of the gap
  there. It closed 0.707, and the model 0.974 and 0.976.
- **The stand-ins had said what decides is the harm of a wrong guess.** A
  repairer that finds a fault at one notice in ten and otherwise does nothing
  holds `ME-a`'s line. The model wrote few damaged rules back, and its changes
  broke little.

### What the verdicts say

- **`ME-a` and `ME-b`: from the notices alone, a model has something to add at a
  reported error**, on policies whose queue names say nothing. A later plan can
  ask what it adds inside a loop, or beside a manual.
- **`ME-c` and `ME-d`: on the project's own policy too**, where the edit was
  built. Whether the names or the policy make the difference between `unseen`
  and `project` this plan cannot say (§6 of the plan): `project` changes both.
- **`ME-e` and `ME-f`: this model can be left to run on a base that is nearly
  right**, under a reviewer who never errs. The edit could not.
- **They do not say by how much.** `ME-g` gives that, below.

**The rows lean on each other.** The two ways of asking read the same bases, and
`unseen` and `near` the same twenty policies.

---

## The readings of `ME-g`

### Every base under every arm

The gap each arm's runs close, by traffic and over the space, with each free
repair's after forty notices. Quartiles over the twenty bases of a group.

| group | arm | gap closed by traffic, quartiles | least | below zero | gap closed over the space, quartiles | after forty notices, by traffic |
|---|---|---|---|---|---|---|
| `unseen` | `each` | 0.714 · 0.819 · 0.914 | 0.353 | 0 | 0.233 · 0.508 · 0.772 | the run itself |
| `unseen` | `tens` | 0.801 · 0.874 · 0.939 | 0.096 | 0 | 0.379 · 0.625 · 0.776 | the run itself |
| `unseen` | `told` | 0.096 · 0.414 · 0.799 | −1.746 | 4 | −0.999 · −0.277 · 0.273 | −0.517 · 0.079 · 0.456 |
| `unseen` | `table` | 0.071 · 0.129 · 0.165 | 0.025 | 0 | 0.006 · 0.009 · 0.014 | 0.071 · 0.129 · 0.165 |
| `unseen` | `undo` | 0.998 · 1.000 · 1.000 | 0.986 | 0 | 0.996 · 1.000 · 1.000 | 0.998 · 1.000 · 1.000 |
| `near` | `each` | 0.868 · 0.971 · 1.000 | 0.723 | 0 | 0.541 · 0.775 · 1.000 | the run itself |
| `near` | `tens` | 0.852 · 0.997 · 1.000 | −0.065 | 1 | 0.707 · 0.995 · 1.000 | the run itself |
| `near` | `told` | −1.416 · 0.595 · 0.952 | −2.914 | 9 | −12.690 · −0.251 · 0.745 | −2.277 · −0.563 · 0.952 |
| `near` | `table` | 0.056 · 0.077 · 0.222 | 0.038 | 0 | 0.005 · 0.011 · 0.027 | 0.056 · 0.077 · 0.222 |
| `near` | `undo` | 1.000 · 1.000 · 1.000 | 1.000 | 0 | 1.000 · 1.000 · 1.000 | 1.000 · 1.000 · 1.000 |
| `project` | `each` | 0.910 · 0.974 · 0.988 | 0.762 | 0 | 0.792 · 0.842 · 0.963 | the run itself |
| `project` | `tens` | 0.904 · 0.976 · 0.990 | 0.529 | 0 | 0.782 · 0.911 · 0.984 | the run itself |
| `project` | `told` | 0.481 · 0.707 · 0.837 | −0.976 | 3 | −0.135 · 0.326 · 0.502 | −0.079 · 0.520 · 0.824 |
| `project` | `table` | 0.077 · 0.108 · 0.141 | 0.019 | 0 | 0.004 · 0.007 · 0.010 | 0.077 · 0.108 · 0.141 |
| `project` | `undo` | 0.994 · 1.000 · 1.000 | 0.945 | 0 | 0.934 · 1.000 · 1.000 | 0.994 · 1.000 · 1.000 |

- **Over the space the model closes less of the gap than by traffic.** The
  notices come from arrivals, which are drawn by the traffic, so what is wrong
  where little arrives is seldom noticed.
- **`told` stopped at forty notices closes less**, and on `near` the median base
  ends below where it began, at −0.563. The model heard forty at most, and the
  free repairs every notice.
- **`table` never harms, and closes about a tenth.** `undo` closes the whole gap
  or nearly, stopped or not.

### What the model repairs and breaks

Over each session's twenty runs, by traffic: what its last lists put right, as a
share of what the bases had wrong; what they broke, against the same; how much
of what they broke lay at a ticket one of the 2,000 arrivals had; the runs that
broke nothing; and the runs that ended below the base.

| session | repaired, of what was wrong | broken, against what was wrong | of what it broke, where an arrival came | runs that broke nothing | runs that ended below the base |
|---|---|---|---|---|---|
| `tens_unseen` | 0.931 | 0.086 | 0.160 | 1 | 0 |
| `tens_near` | 0.989 | 0.065 | 0.149 | 13 | 1 |
| `tens_project` | 0.983 | 0.028 | 0.155 | 8 | 0 |
| `each_unseen` | 0.894 | 0.095 | 0.090 | 2 | 0 |
| `each_near` | 0.968 | 0.060 | 0.139 | 9 | 0 |
| `each_project` | 0.980 | 0.020 | 0.112 | 7 | 0 |

- **Of what it broke, 0.84 to 0.91 lay at tickets that never arrived**, which no
  notice could have shown.
- **`PLAN_EDIT.md`'s `told` broke 0.320 times what was wrong** on its own bases
  with six damages
  ([`results_edit/FINDINGS_EDIT.md`](../results_edit/FINDINGS_EDIT.md)). That
  figure is of other bases, and is set here for scale only.

**By kind of damage**: of the traffic the base had wrong and undoing that damage
alone would put right, the share the last list put right, over how many damages.

| session | left out (`out`) | narrowed (`cut`) | widened (`wide`) | another queue (`queue`) | moved (`moved`) |
|---|---|---|---|---|---|
| `tens_unseen` | 0.911 of 27 | 0.937 of 23 | 0.886 of 25 | 0.978 of 22 | 0.949 of 23 |
| `tens_near` | 0.964 of 4 | 0.990 of 4 | 1.000 of 4 | 0.999 of 4 | 0.995 of 4 |
| `tens_project` | 0.984 of 22 | 0.982 of 18 | 0.998 of 29 | 0.988 of 21 | 0.929 of 30 |
| `each_unseen` | 0.847 of 27 | 0.914 of 23 | 0.823 of 25 | 0.978 of 22 | 0.948 of 23 |
| `each_near` | 0.941 of 4 | 0.956 of 4 | 0.979 of 4 | 0.981 of 4 | 0.982 of 4 |
| `each_project` | 0.964 of 22 | 0.985 of 18 | 0.995 of 29 | 0.982 of 21 | 0.958 of 30 |

**By kind of error**, as §1 of the plan splits what a base loses: where no rule
matches, where no rule of the right queue holds the ticket (*absent*), and where
one does and loses (*beaten*). The share of each the last lists put right:

| session | no rule matches | no rule of the right queue holds it (*absent*) | one does, and loses (*beaten*) |
|---|---|---|---|
| `tens_unseen` | — | 0.918 | 0.937 |
| `tens_near` | — | 0.998 | 0.985 |
| `tens_project` | 1.000 | 0.987 | 0.978 |
| `each_unseen` | — | 0.874 | 0.904 |
| `each_near` | — | 0.980 | 0.961 |
| `each_project` | 1.000 | 0.973 | 0.983 |

### The damaged rules written back

A damage is written back when the last list holds the policy's rule as the
policy has it, and a moved rule also between the policy's rules on either side
of it that the list holds. A rule that repairs the same tickets in another way
is not counted.

| session | damages written back exactly | of | runs with one or more | the ask after which it first stands, median |
|---|---|---|---|---|
| `tens_unseen` | 15 | 120 | 12 | 1.0 |
| `tens_near` | 9 | 20 | 9 | 1.0 |
| `tens_project` | 45 | 120 | 19 | 1.0 |
| `each_unseen` | 9 | 120 | 8 | 6.0 |
| `each_near` | 4 | 20 | 4 | 1.5 |
| `each_project` | 37 | 120 | 17 | 3.0 |

- **The model repairs with rules of its own.** It wrote the damaged rule back
  for a minority of the damages in every session, and fewest asked at every
  notice.
- **Ten at a time wrote more of them back than one at a time**, in every group:
  15 of 120 against 9 of 120 on `unseen`, 9 of 20 against 4 of 20 on `near`, and
  45 of 120 against 37 of 120 on `project`. That is the bet's reason, read as
  strictly as a count can read it.
- **On `project` it wrote more back than on `unseen`.** The queue names may
  help, or the policy; `project` changes both.

### The asks and the changes

| session | notices heard, median | least · most | asks | second asks | tickets a second ask put right | changes made | refused: put nothing right | refused: broke a ticket | refused: not valid | rows after forty | rows after an ask |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `tens_unseen` | 33.5 | 10 · 40 | 70 | 19 | 40 | 309 | 25 | 16 | 3 | 242 | 21 |
| `tens_near` | 12.5 | 8 · 40 | 36 | 3 | 10 | 68 | 15 | 0 | 0 | 3 | 1 |
| `tens_project` | 28.0 | 10 · 40 | 63 | 17 | 41 | 190 | 45 | 6 | 4 | 32 | 26 |
| `each_unseen` | 30.5 | 8 · 40 | 569 | 40 | 32 | 561 | 64 | 26 | 2 | 379 | 8 |
| `each_near` | 5.5 | 1 · 40 | 236 | 20 | 15 | 231 | 33 | 15 | 0 | 10 | 5 |
| `each_project` | 15.0 | 6 · 34 | 361 | 28 | 22 | 355 | 27 | 19 | 5 | 0 | 6 |

- **A run that repairs hears fewer notices.** On `near` the median run asked at
  every notice heard 5.5, and on `project` no such run reached forty.
- **No ask failed.** Every answer held JSON.
- **The check refused 305 of the 2,019 changes the answers proposed**: 209 put
  nothing right, 82 would have wronged a ticket that was right, and 14 were not
  valid.
- **The rows after forty notices** fall mostly in `unseen`, where the gaps are
  largest.

### The two ways of asking side by side

Base by base, `each` against `tens`; and each against both free repairs stopped
after forty notices, and against `undo` stopped the same way.

| group | `each` above `tens` | tied | `tens` above `each` | `each` above both, forty | `tens` above both, forty | above `undo`, forty |
|---|---|---|---|---|---|---|
| `unseen` | 8 | 0 | 12 | 18 | 20 | 0 |
| `near` | 5 | 5 | 10 | 14 | 14 | 0 |
| `project` | 7 | 2 | 11 | 20 | 20 | 0 |

- **Ten at a time ends above one at a time on more bases in every group**, and
  below on fewer. It cost a fraction of the calls.
- **Against the free repairs stopped as the model was**, both ways of asking end
  above both on nearly every `unseen` and `project` base.
- **No run of the model ends above `undo`.**

### `near` against both free repairs

`ME-e` and `ME-f` read harm. Against both free repairs, as `ME-a` reads them,
each way of asking ends above on 14 and 14 of the 20 `near` bases.
- **Of the six each does not win, two are ties**, the same two bases for both:
  `told` closes the whole gap there, and so does the model.
- **On the other four, `told` ends above**: for `each` at bases 4 (`moved`), 11
  (`cut`), 15 (`out`) and 16 (`cut`), and for `tens` at 4 (`moved`), 6 (`cut`),
  11 (`cut`) and 16 (`cut`). Seven of those eight are a rule narrowed or moved,
  the two kinds `told` has a move to undo.

### The rows without the bases whose damage shows

A damage shows on two `unseen` bases and three `project` ones (§6 of the plan).
Without them:

| row | bases left | count | line, as a share of 20 |
|---|---|---|---|
| `ME-a` | 18 | 15 | 15 of 20 |
| `ME-b` | 18 | 17 | 15 of 20 |
| `ME-c` | 17 | 17 | 15 of 20 |
| `ME-d` | 17 | 16 | 15 of 20 |
| `ME-e` | 20 | 20 | 18 of 20 |
| `ME-f` | 20 | 19 | 18 of 20 |

Each row's count, as a share of the bases left, stays at or above its line's
share of 20.

### The arrivals routed right as they came

The median, over each group's twenty runs, of the 2,000 arrivals each arm sent
to the right queue as they came.

| group | `each` | `tens` | `told` | `table` | `undo` |
|---|---|---|---|---|---|
| `unseen` | 1,942.5 | 1,924.5 | 1,813.5 | 1,738.5 | 1,990.5 |
| `near` | 1,988.0 | 1,974.0 | 1,868.5 | 1,946.0 | 1,999.0 |
| `project` | 1,969.0 | 1,936.5 | 1,847.0 | 1,747.0 | 1,991.0 |

---

## What this does not settle

The plan's §12 declared before it ran what no row could settle, and nothing here
moves it:

1. **Another model, another prompt, another provider.** One of each. These holds
   are this model's under these texts.
2. **What a manual would add.** The model saw the list and the notices, and no
   text of the policy.
3. **What a better free repair would do.** The bar is the two the tree has.
   `told` cannot narrow a rule, give it another queue or bring one back.
4. **What the model would do with more help**: how many decisions a change
   alters, or tickets nobody complained about. The edit counts the first.
5. **A reviewer who errs.** This one never does. One wrong ticket in a hundred
   was enough to spoil the edit, and the check here trusts every notice.
   **[NOTE 2026-12-28] Asked since of one who misreads a rule**, by
   `PLAN_MODEL_DRIFT.md`, on twenty other policies of the family. With a log of
   its silent decisions the model ended above its base on 19 of 20 (`MD-e`
   holds), and learnt the misreading. One who errs at scattered tickets has
   still not met it.
   [`../results_model_drift/FINDINGS_MODEL_DRIFT.md`](../results_model_drift/FINDINGS_MODEL_DRIFT.md).
6. **A policy that changes**, for which earlier notices would be out of date.
   **[NOTE 2026-12-28] Asked since**, by the same plan, with a window of 500
   arrivals over the model's memories. From a right list it ended above both of
   `PLAN_DRIFT.md`'s checked edits on 17 of 20 policies (`MD-a` holds), and above
   its base on all of them (`MD-d` holds).
7. **Bases a loop grows or a model compiles.** These are a true list with a few
   faults put in by a program.
   **[NOTE 2026-12-29] Asked since of bases a loop grew**, by `PLAN_GROWN.md`,
   for this model with `PLAN_MODEL_DRIFT.md`'s log. By traffic it ended above
   both of `PLAN_DRIFT.md`'s checked edits on 6 of 12 (`GL-a` refuted), and on 11
   of 12 damaged copies as wrong (`GL-b` holds). A base a model compiled has still
   not been asked.
   [`../results_grown/FINDINGS_GROWN.md`](../results_grown/FINDINGS_GROWN.md).
8. **Whether the names or the policy make the difference** between `unseen` and
   `project` (§6 of the plan).
9. **What the channel costs.** To hear half the errors a deployment would have
   to review half of its decisions.

**Three more, which this record adds.**

10. **What the model would do with less help.** It was told that the list is a
    damaged copy, and the five ways it can be damaged. A deployment would not
    know its faults so well, and whether the model repairs without being told is
    not read.
11. **Why its changes repair and seldom break.** The records keep every answer,
    its reasoning and each change's fate, and no reading has classed them. A
    POST-RUN reading could.

    **[NOTE 2026-12-23, later] Read POST-RUN: by churn that ends mostly right.**
    As tried, the changes the check let in broke about two fifths of what they
    repaired, and the last lists owe a tenth of that; later changes put the rest
    right again, mostly where no ticket arrives. The check kept out little. The
    model repaired mostly with rules nested in a rule of another queue, and its
    replacements found the damaged rule about one time in five. *Why its changes
    repair and seldom break*, below.
12. **One run a base.** At temperature 0 this model still answers the same text
    in different ways, so a base's outcome is one draw. The rows count bases, as
    §2.3 of the plan chose.

---

## Why its changes repair and seldom break — POST-RUN

**Opened at Sergi's word on 2026-12-23, after the record above.** *What this
does not settle*, above, names one thing the records can answer without a call:
why the model's changes repair and seldom break, its eleventh item. This reading
answers it on the records alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m model_edit.changes`, on
2026-12-23, from `87de31c` with its code clean, on the branch of #377. On
`main` that commit is `43027ab`.
- **The commit.** `87de31c` carries the reading and its expectation, written on
  the smoke run and committed before the reading ran on any of the six
  sessions. Nothing was added after the run.
- **The record was committed alone**, as `f9191dd` on the branch of #377. On
  `main` that commit is `a5daa5c`.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `3c02ade81e37b3d5`.
- **The record is [`changes.json`](changes.json).** Its three gates passed:
  - every run played again from its recorded answers gives back its record;
  - inside every round, each change tried on the list it came to is made or
    refused as the record says, with the refusal's kind, and the round ends on
    the recorded list;
  - what each run's last list owes its changes and rows adds up to the repaired
    and broken traffic `score.json` keeps for that run.

**The smoke run is the development set**: two of `PLAN_EDIT.md`'s bases under
both arms, ten notices a run, 29 changes made. Every clause reads the six
sessions' 120 runs. What is read after the verdicts is marked so; it is read
from the same record.

### How a change is read

**Each change is tried here as the loop tried it**, on the list as it stood
when the change came. Its **form** is read off that list:
- **a new rule** is an *exception* when it lies strictly inside a rule of
  another queue, a *point* when it fixes every attribute, and *other* otherwise;
- **a replacement** is a *move* when it keeps the region and the queue, a
  *requeue* when it keeps the region only, a *widening* or a *narrowing* when it
  keeps the queue over a region strictly around or inside the old one, a
  *reshape* when it keeps the queue over another region, and a *recast* when it
  keeps neither.

**What a change does** is read by the policy's truth, by traffic. *As tried* is
what it puts right and wrong against the list it came to, for a refused change
as if it had been made. *Owed* is what the run's last list owes it: each point
the last list moved from the base goes to the last change, or row, that put it
there. So what each form is owed adds up to what the runs repaired and broke.
Every share below is summed over the 120 runs, each run's traffic weighed as a
share of the traffic.

**A change aims at a damage** when that damage's region, Stage C's, holds more
of what the change repairs as tried than any other damage's region does. The
region is the traffic the base loses that undoing that damage alone puts right.
1,164 of the 1,714 changes made aim at one; the rest repair nothing inside any
damage's region.

### What the changes were, and what each did

| form | made | refused, nothing right · a right ticket broken | owed, of the repaired | owed, of the broken | broken for each unit repaired, as tried | the same, owed | write a damage back | replace a damaged rule |
|---|---|---|---|---|---|---|---|---|
| exception | 713 | 30 · 8 | 0.363 | 0.380 | 0.342 | 0.065 | 23 | — |
| other new rule | 19 | 1 · 0 | 0.033 | 0.011 | 0.305 | 0.021 | 3 | — |
| move | 392 | 50 · 28 | 0.190 | 0.376 | 0.883 | 0.122 | 5 | 60 |
| requeue | 97 | 5 · 6 | 0.156 | 0.042 | 0.220 | 0.016 | 44 | 63 |
| widening | 95 | 4 · 9 | 0.044 | 0.047 | 0.582 | 0.066 | 9 | 10 |
| narrowing | 383 | 115 · 27 | 0.195 | 0.140 | 0.216 | 0.044 | 35 | 72 |
| reshape | 9 | 3 · 0 | 0.004 | 0.004 | 2.345 | 0.066 | 2 | 1 |
| recast | 6 | 1 · 4 | 0.013 | 0.000 | 0.655 | 0.000 | 0 | 2 |
| a ticket's own row | 733 rows | — | 0.003 | 0.000 | 0.000 | 0.000 | — | — |

- **No change was a point.** The model never wrote a ticket's own row; every
  row on the last lists is the loop's.
- **14 changes were not valid**, which the check refused before trying them.
  With the 209 that put nothing right and the 82 that broke a right ticket,
  they are the 305 `FINDINGS_MODEL_EDIT.md` counts.

**Read after the verdicts, by the damage each change aims at**:

| the damage aimed at | changes | with the form that undoes it | as an exception | the commonest other form |
|---|---|---|---|---|
| a rule left out | 313 | 186, a new rule | 183 | move, 47 |
| a rule narrowed | 212 | 26, a widening | 110 | move, 38 |
| a rule widened | 289 | 87, a narrowing | 103 | move, 70 |
| a rule given another queue | 158 | 48, a requeue | 73 | move, 17 |
| a rule moved | 192 | 128, a move | 15 | narrowing, 45 |

### What the changes broke, and what the last lists still owe

**As tried, the changes made broke 0.408 of the traffic they repaired**, and
0.643 of what the runs ended up repairing. The last lists owe 0.096 of it.

| session | owed, of what the changes broke as tried | at an arriving ticket, as tried | at an arriving ticket, owed |
|---|---|---|---|
| `tens_unseen` | 0.168 | 0.248 | 0.160 |
| `tens_near` | 0.150 | 0.199 | 0.149 |
| `tens_project` | 0.065 | 0.237 | 0.155 |
| `each_unseen` | 0.121 | 0.250 | 0.090 |
| `each_near` | 0.052 | 0.198 | 0.139 |
| `each_project` | 0.035 | 0.225 | 0.112 |
| **all six** | 0.096 | 0.233 | 0.129 |

- **The arriving tickets hold 0.2295 of the traffic**, at 1,743 tickets. As
  tried, the breakage fell on them as the traffic does.
- **The last column is `FINDINGS_MODEL_EDIT.md`'s** share of what each session
  broke at a ticket an arrival had, read again here from the changes.
- **The check refused 82 changes as breaking**, and as tried they would have
  broken 0.130 of what the changes made broke as tried: 2.71 times as much a
  change.

### The expectation

Written in the module's docstring on the smoke run, and committed before the
reading ran on any of the six sessions, in `87de31c` on the branch of #377,
`43027ab` on `main`. It is not signed, and it is on no scoreboard.

| clause | reading | |
|---|---|---|
| X1, in every session the rows are owed at most 1/20 of the repaired traffic | the largest, `each_unseen`'s, 0.0083 | **holds** |
| X2, the changes that write a damage back are owed at most 1/3 of the repaired traffic | 0.3027 | **holds** |
| X3, of the made changes that aim at a damage, at most 1/2 have the form that undoes its kind | 475 of 1,164, 0.4081 | **holds** |
| X4, of the made changes that replace a rule, at least 1/4 replace a rule a damage made | 208 of 982, 0.2118 | **fails** |
| X5, the exceptions are owed less broken traffic for each unit of repaired traffic than the replacing changes together | 0.0645, against 0.0624 | **fails** |
| X6, a change refused as breaking would have broken, as tried, at least twice what a made change broke | 2.71 times: 82 refused, 1,714 made | **holds** |
| X7, summed, the changes refused as breaking would have broken less, as tried, than the made changes broke | 0.1299 of it | **holds** |
| X8, the last lists owe at most 1/2 of what the made changes broke as tried | 0.0958 | **holds** |
| X9, the bet, the share of the breakage as tried at an arriving ticket at least twice that share of what the last lists owe | 0.2326, against 0.1289: 1.80 times | **fails** |

**Six of the nine hold, and the bet fails.** On the smoke run X8 and X9 had
failed. The account bet that the forty notices of a session would undo the
breakage the ten of the smoke run left, and at the tickets that arrive. The
first half held, far from its line; the second did not. Read after the verdicts,
X9 reaches twice in two sessions of six, `each_unseen` and `each_project`. X4
and X5 were trusted, and failed: X5 by a hair.

### What it says

- **The changes break, and later changes put most of it right again.** As
  tried, the changes the check let in broke about two fifths of what they
  repaired, and the last lists owe a tenth of that breakage. The rest was put
  right again by later changes, whether the point had been right in the base or
  had been repaired before it broke. So the model seldom breaks in the end
  because its changes churn and the churn ends mostly right, not because each
  change is safe.
- **The check is not why.** It refused the larger harms, one change at a time,
  but what it kept out would have broken about an eighth of what the changes it
  let in broke.
- **What the later changes put right is not mainly where tickets arrive.** As
  tried, the breakage fell on the arriving tickets as the traffic does. What
  the last lists still owe falls there less, but not by half, and most of what
  the changes broke where no ticket ever arrived was put right too, which no
  notice could show. The changes that undo it put regions right, not only the
  tickets that showed them.
- **The model repairs mostly with exceptions.** At every kind of damage but a
  moved rule, its commonest change is a rule nested in a rule of another queue.
  For a rule left out that is the undoing form. For a rule narrowed, widened or
  given another queue it is not: the model nests a rule of the right queue in a
  rule of another queue, instead of mending the damaged rule.
- **No form is safe, and moves are the riskiest.** Exceptions are owed about as
  much breakage for what they repair as the replacements together. A move
  breaks, as tried, nearly as much as it repairs, and the moves are owed more of
  the last lists' breakage than of their repair. Requeues are the precise form:
  two in three replace a damaged rule, and they are owed a sixth of the repair
  and a twenty-fifth of the breakage.
- **Its replacements find the damaged rule about one time in five**, and the
  requeues two times in three. **Writing a damage back carries three tenths of
  the repair.**

### What it does not settle

1. **Which later change undoes a break, and when**: in the same answer, the
   next round, or a later ask, and at a notice in the broken region or
   elsewhere; and whether the point broken had been right in the base or had
   been repaired first. The record keeps what each change did against the list
   it came to, not which later change undid which point. Free, with the
   module's functions.

   **[NOTE 2026-12-23, later still] Read POST-RUN: at a later ask whose notices
   show it, mostly by a change to the rule that broke.** Of the breakage as
   tried, 0.839 was put right at a later ask whose notices held a point it had
   left broken, and none in the next round. Of what later changes put right,
   0.484 came from revising the rule the break wrote and 0.211 from a rule
   nested in it. Points repaired first and broken again were put right less
   often, in every session. *Three readings the changes left free*, below.
2. **Why the model nests a rule where the damage is a rule narrowed, widened or
   given another queue.** Its notes and reasoning are kept, uncoded. Free, with
   a codebook frozen on one session.

   **[NOTE 2026-12-23, later still] Read POST-RUN: it nests inside the rule the
   notice names, and calls that rule too broad.** 179 of 207 such nests lie
   inside a rule the notice named. At a narrowed rule that rule is almost never
   the narrowed one; at a rule given another queue the reasoning reads the
   wrong queue as breadth. *Three readings the changes left free*, below.
3. **Why moves break so much as tried.** A move reorders the rule against every
   rule it overlaps, and which of those orders were the damage's is not read.
   Free.

   **[NOTE 2026-12-23, later still] Read POST-RUN: most moves move a rule no
   moved damage displaced, and turn orders the base had right.** 0.854 of what
   the moves broke as tried lay at pairs the base held in the policy's order.
   The moves of a displaced rule broke 0.378 for each unit they repaired, the
   others 0.948. *Three readings the changes left free*, below.
4. **Whether later changes would still undo the breakage under a reviewer who
   errs**, or with fewer notices than forty. Calls, and a plan.

---

## Three readings the changes left free — POST-RUN

**Opened at Sergi's word on 2026-12-23, after the reading above.** Its *What it
does not settle* names three things the records can answer without a call:
which later change undoes a break, and when; why the model nests a rule where
the damage is a rule narrowed, widened or given another queue; and why moves
break so much as tried. This reading answers them on the records alone. It
spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m model_edit.readings`, on
2026-12-23, from `4e4d362` with its code clean, on the branch of #379. On
`main` that commit is `efd05fe`.
- **The commit.** `4e4d362` carries the reading and its expectation, written on
  the smoke run and `tens_unseen` and committed before the reading ran on any
  of the other five sessions. Nothing was added after the run.
- **The record was committed alone**, as `c4bdef6` on the branch of #379. On
  `main` that commit is `1b38b1b`.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `1d1e4a2e131a15e6`.
- **The record is [`readings.json`](readings.json).** Its five gates passed:
  - every run played again from its recorded answers gives back its record;
  - inside every round, each change tried on the list it came to is made or
    refused as the record says, and the round ends on the recorded list;
  - every change read again gives back `changes.json`'s, field by field;
  - each break's parts add up to what it broke as tried, and what no later
    change puts right at points the base had right adds up, in each run, to the
    broken traffic `score.json` keeps for that run;
  - each move's pairs add up to what it repaired and broke as tried.

**The smoke run and `tens_unseen` are the development set**: 24 runs and 338
changes made, rows aside. The smoke run alone held four nests and six moves,
too few to freeze a codebook on. Every clause reads the other five sessions'
100 runs, and their 1,405 changes made. What is read after the verdicts is
marked so; it is read from the same record.

### How it is read

- **A break** is what a made change put wrong as tried, by traffic, as the
  reading above reads it. Each of its points goes to the first later change or
  row that puts it right again, or to none.
  - **An ask meets a break** when it begins with some of it still broken, and
    **is shown it** when its new notices hold such a point.
  - **A later change revises** the rule the break wrote when it replaces that
    rule, or a later version of it, and **nests** when it is a new rule
    strictly inside it.
- **A nest** is one of the reading above's exceptions, aimed at a rule
  narrowed, widened or given another queue.
  - **What the notice named** is the rules each notice line named at the
    tickets the change put right: the rule that decided, or each rule of a
    clash.
  - **What the reasoning said of a rule** is read in the sentences of the
    round's reasoning that name its identifier. A codebook frozen on the
    development set reads three codes there, in English and Spanish: too
    broad, too narrow, a wrong queue. A tens round's reasoning covers its whole
    answer.
- **A move's points** each go to the rule whose order with the moved rule
  changed there. A pair of rules that carry the policy's names is classed by
  the policy's order and the base's.
  - **The rules a move passes** are those of another queue that cross its rule,
    whose order with it the move turns.

### When and by what a break is undone

| session | in the same answer | in the next round | at a later ask shown it | at a later ask not shown it | by a row | left, right in the base | left, repaired first |
|---|---|---|---|---|---|---|---|
| `tens_near` | 0.000 | 0.000 | 0.826 | 0.020 | 0.000 | 0.150 | 0.004 |
| `tens_project` | 0.045 | 0.000 | 0.876 | 0.005 | 0.004 | 0.065 | 0.005 |
| `each_unseen` | 0.000 | 0.000 | 0.761 | 0.063 | 0.015 | 0.121 | 0.040 |
| `each_near` | 0.000 | 0.000 | 0.890 | 0.041 | 0.001 | 0.052 | 0.016 |
| `each_project` | 0.000 | 0.000 | 0.886 | 0.065 | 0.000 | 0.035 | 0.014 |
| **all five** | 0.008 | 0.000 | 0.839 | 0.047 | 0.006 | 0.080 | 0.021 |

- **Each figure is a share of the breakage as tried.** *Left, right in the
  base* is what the reading above calls owed.
- **No break was undone in the next round of its ask**, and little in its own
  answer: none in `each`, where no answer had two changes made.

**The asks that met a break**, counted once for each break they met:

| session | asks | shown it | not shown it, of those | what those undid, of what later asks undid | an ask shown it, against one not, on average |
|---|---|---|---|---|---|
| `tens_near` | 34 | 21 | 0.382 | 0.023 | 25.8 times |
| `tens_project` | 64 | 46 | 0.281 | 0.006 | 68.2 times |
| `each_unseen` | 3,736 | 256 | 0.931 | 0.077 | 163.4 times |
| `each_near` | 1,141 | 130 | 0.886 | 0.044 | 169.4 times |
| `each_project` | 1,152 | 167 | 0.855 | 0.068 | 80.5 times |

**By what**, pooled over the five sessions, by the form of the change that
broke:

| the change that broke | of the breakage | undone by a later change | of that, by revising its rule | by a rule nested in it | by another change | undone by a row | left |
|---|---|---|---|---|---|---|---|
| move | 0.362 | 0.921 | 0.548 | 0.159 | 0.293 | 0.007 | 0.072 |
| exception | 0.306 | 0.860 | 0.657 | 0.268 | 0.075 | 0.008 | 0.132 |
| narrowing | 0.170 | 0.863 | 0.223 | 0.040 | 0.736 | 0.004 | 0.133 |
| widening | 0.068 | 0.901 | 0.536 | 0.234 | 0.230 | 0.005 | 0.094 |
| requeue | 0.043 | 0.895 | 0.000 | 0.865 | 0.135 | 0.001 | 0.105 |
| reshape | 0.031 | 0.983 | 0.358 | 0.010 | 0.632 | 0.000 | 0.016 |
| recast | 0.018 | 1.000 | 0.000 | 0.572 | 0.428 | 0.000 | 0.000 |
| other new rule | 0.002 | 0.862 | 0.000 | 0.220 | 0.780 | 0.001 | 0.138 |
| **all** | 1 | 0.893 | 0.484 | 0.211 | 0.306 | 0.006 | 0.101 |

**The points broken**, by whether the base had them right:

| session | of the breakage, at points repaired first | undone, right in the base | undone, repaired first | where in its run it broke, right in the base | where, repaired first |
|---|---|---|---|---|---|
| `tens_near` | 0.004 | 0.849 | 0.013 | 0.085 | 0.667 |
| `tens_project` | 0.013 | 0.934 | 0.619 | 0.227 | 0.549 |
| `each_unseen` | 0.164 | 0.855 | 0.759 | 0.289 | 0.422 |
| `each_near` | 0.089 | 0.943 | 0.816 | 0.238 | 0.340 |
| `each_project` | 0.112 | 0.961 | 0.875 | 0.229 | 0.307 |
| **all five** | 0.101 | 0.911 | 0.794 | 0.239 | 0.382 |

- **Where in its run** is the ask of the change that broke, as a share of the
  run's asks counted from the first, weighed by what it broke. Runs of one ask
  are left out.
- **Read after the verdicts, the breakage at points repaired first was undone
  less within each half of its run too**: pooled, 0.906 against 0.955 in the
  first half of the asks, and 0.525 against 0.735 in the second. More of it
  fell in the second half: 0.294 of it, against 0.191 of the rest.
- **Read after the verdicts, what is left fell late, or where no notice showed
  it.** The second half of the runs' asks holds 0.593 of the breakage left, and
  0.202 of the breakage. Breaks no later ask was shown hold 0.504 of what is
  left and 0.077 of the breakage: they kept about two thirds of themselves
  broken, 0.632 where a later ask met them and 0.709 where none did. A break a
  later ask was shown kept 0.054.

### Why a nest

At the changes made that aim at a rule narrowed, widened or given another
queue:

| the damage aimed at | changes | nests | inside a rule the notice named | the damaged rule among those named | inside the damaged rule | a named rule called too broad | its own fault said, of those with the damaged rule on the list | mends | their own fault said, the same |
|---|---|---|---|---|---|---|---|---|---|
| a rule narrowed | 177 | 87 | 69 | 1 | 1 | 70 | 6 of 80 | 25 | 5 of 23 |
| a rule widened | 208 | 64 | 57 | 32 | 43 | 56 | 32 of 56 | 79 | 47 of 60 |
| a rule given another queue | 131 | 56 | 53 | 45 | 42 | 51 | 5 of 47 | 40 | 14 of 36 |

- **Its own fault** is *too narrow* for a narrowed rule, *too broad* for a
  widened one and *a wrong queue* for a rule given another queue, said in the
  sentences that name the damaged rule. A **mend** is a widening, a narrowing
  or a requeue, as the damage asks.
- **Read after the verdicts, at a rule given another queue the reasoning read
  the queue as breadth.** Of the 47 nests whose list showed the damaged rule,
  the reasoning called it too broad at 40 and said its queue was wrong at 5. Of
  the 36 requeues that mend it with the rule shown, at 26 and at 14.

### Why a move breaks

| moves made | moves | aimed at a moved damage | broken for each unit repaired, as tried | of what they broke, at pairs the base held in the policy's order, turned | rules passed, held by the base in the policy's order · against it · the model's own or a row |
|---|---|---|---|---|---|
| of the rule a moved damage displaced | 37 | 35 | 0.378 | 1.000 | 27 · 129 · 4 |
| of another rule | 270 | 61 | 0.948 | 0.841 | 532 · 54 · 311 |

- **The other moves aimed at a widened rule 46 times**, at a rule left out 38,
  a narrowed rule 34, a rule given another queue 14, and at no damage 77. They
  passed 11 rules more that the base lacks.
- **Of what they broke**, 0.091 lay at pairs with a rule of the model's own,
  and 0.061 where no single pair turned.
- **Read after the verdicts, a quarter of what the other moves repaired put
  back an order an earlier change had turned**: 0.258 of it lay at pairs the
  base held in the policy's order, which the list no longer did. 0.267 lay at
  pairs with a rule of the model's own.

### The expectation

Written in the module's docstring on the smoke run and `tens_unseen`, and
committed before the reading ran on any of the other five sessions, in
`4e4d362` on the branch of #379, `efd05fe` on `main`. It is not signed, and it
is on no scoreboard.

| clause | reading | |
|---|---|---|
| U1, in every session the later asks undo more of the breakage as tried than the same answer, the next round and the rows together | the closest, `each_unseen`'s, 0.8242 against 0.0151 | **holds** |
| U2, in every session an ask shown a break undoes, on average, at least ten times as much of it as an ask that met it and was not shown it | the least, `tens_near`'s, 25.8 times | **holds** |
| U3, at least 1/2 of the breakage later changes undo is undone by a change that revises the rule that broke it or nests a rule inside it | 0.6944 | **holds** |
| U4, the bet, in every session the breakage at points the base had right is undone in a larger share than the breakage at points repaired first | the closest, `each_project`'s, 0.9609 against 0.8753 | **holds** |
| V1, at least 1/2 of what the moves break as tried lies at pairs the base held in the policy's order, which the move sets against it | 0.8538 | **holds** |
| V2, the moves of a rule a moved damage displaced break, as tried, less for each unit they repair than the other moves | 0.3778 against 0.9476: 37 moves and 270 | **holds** |
| V3, the other moves pass at least twice as many rules the base held in the policy's order with them as rules it held against | 532 against 54, 9.85 times | **holds** |
| N1, at least 1/2 of the nests at a rule narrowed, widened or given another queue lie strictly inside a rule the notice named | 179 of 207, 0.8647 | **holds** |
| N2, at least 1/2 of those nests come with a reasoning that calls a rule the notice named too broad | 177 of 207, 0.8551 | **holds** |
| N3, of the nests at a rule narrowed or given another queue, the list showing it, at most 1/4 come with a reasoning that says its own fault | 11 of 127, 0.0866 | **holds** |

**All ten hold, and the bet with them.** On the development set the smoke run
had failed U4, and N1 and N3 on four nests and one. U4 holds in `tens_near` and
`tens_project` on almost nothing: points repaired first carry 0.004 and 0.013 of
their breakage. In the three `each` sessions they carry 0.089 to 0.164 of it,
and the clause holds there with room. The drafter had trusted U1, V1 and V3
most, called U3 a guess, and warned that N2 and N3 rest on a codebook frozen on
one session.

### What it says

- **A break is undone where a later notice shows it.** The check keeps every
  noticed ticket right, so a change breaks only where no notice has looked, and
  almost nothing it breaks is put right in its own answer or round. Most of the
  breakage was put right at a later ask whose notices held a point it had left
  broken. Such an ask undid, on average, 26 to 169 times what an ask that met
  the break without showing it did. In `each`, where one ticket comes at a
  time, most asks that met a break were not shown it.
- **The later change mostly works on the rule that broke.** Of what later
  changes put right, about half came from revising the rule the break wrote,
  and a fifth from a rule nested in it. A move or an exception that broke was
  mostly revised. A requeue that broke was never requeued again: rules nested
  in it put its breakage right. What a narrowing broke, other rules mostly put
  right, as the drafter guessed.
- **A point repaired and broken again is put right less often**, in every
  session: the bet. Its breakage fell later in its run, and read after the
  verdicts it was put right less within each half of the run too, so lateness
  carries part of it, not all. In `tens` such points were almost none of the
  breakage.
- **What is left was broken late, or where no notice looked.** Read after the
  verdicts, the second half of the runs' asks holds three fifths of what is
  left. A break no later ask was shown kept two thirds of itself broken, and
  one a later ask was shown a twentieth.
- **A move breaks the orders the base had right.** Most moves, 270 of 307, move
  a rule no moved damage displaced, and most of those repair something else: a
  rule widened, left out or narrowed, or nothing a damage explains. They pass
  mostly rules the base held in the policy's order, turn them, and break nearly
  as much as they repair. The moves of a displaced rule pass mostly the
  damage's own pairs, and break little. Read after the verdicts, a quarter of
  what the other moves repair puts back an order an earlier change had turned:
  the order churns too.
- **The model nests inside the rule the notice names, and calls it too broad.**
  At a narrowed rule the notice names the rule that took its points, almost
  never the narrowed one, and the model nests an exception in it. At a rule
  given another queue the notice names the damaged rule, and the model reads
  its wrong queue as breadth and nests inside it. At a widened rule, where too
  broad is right, it narrowed the rule more often than it nested.

So the churn ends mostly right because a later notice shows what a change
broke, and the model repairs there, mostly on the rule that broke it. What the
last lists still owe was broken late, or where no notice came, under forty
notices from a reviewer who never errs.

### What it does not settle

1. **Why a point repaired and broken again is put right less at the same point
   of its run.** Lateness carries part of it. The record keeps each break's
   parts by when and by what, and the module's functions read further. Free.

   **[NOTE 2026-12-23, later again] Read POST-RUN: its break is small, and
   fewer notices land on it.** A later notice showed the breakage repaired first
   less often, and shown, it was put right about as often as the rest. At the
   same expectation of reports it was put right as often, in each half of the
   runs' asks, and within one break a little more often. *Why a point repaired
   first is put right less, and what the codebook misses*, below.
2. **What the codebook misses.** Its codes are phrases, read only in the
   sentences that name a rule by its identifier. A reasoning that calls a rule
   too broad in other words, or names it otherwise, is not counted, so N2's
   share is a floor. N3's could miss a fault said in other words too. The
   reasonings are kept: a reading by hand would say how much. Free.

   **[NOTE 2026-12-23, later again] Read POST-RUN: a little breadth, and the
   fault about as seldom.** Read by hand twice, 16 of N3's 127 held-out nests
   called a named rule too broad at 14 and 16, against the codebook's 13, and
   both readers read every nest it coded so. They said the damaged rule's own
   fault at 1 and 4, against its 2. *Why a point repaired first is put right
   less, and what the codebook misses*, below.
3. **Whether the churn ends right under a reviewer who errs, or with fewer
   notices**: the reading above's fourth item. A false notice would show a
   break where there is none. Calls, and a plan.

---

## Why a point repaired first is put right less, and what the codebook misses — POST-RUN

**Opened at Sergi's word on 2026-12-23, after the reading above.** Its *What it
does not settle* names two things the records can answer without a call: why a
point repaired and broken again is put right less at the same point of its
run, and what the nest reading's codebook misses. This reading answers them on
the records, and on reasonings read by hand. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m model_edit.missed`, on
2026-12-23, from `65827e5` with its code clean, on the branch of #381. On
`main` that commit is `b598da0`.
- **The commits.** `616bc88` carries the reading and its expectation, written
  on the development sets; on `main` it is `286bee5`. It was committed before
  reading 1 ran on its held-out sessions, before any held-out sheet was
  written, and before any held-out reasoning was read by hand. Nothing was
  added to the module after it.
  - **The pilot's hand codes were committed alone**, as `0f1cf3b`, and the
    held-out sample's as `65827e5`. On `main` they are `767ea3f` and
    `b598da0`. Each was written by the module from the commit before it.
  - **The record was committed alone**, as `0f777df` on the branch of #381. On
    `main` that commit is `7a7c8bf`.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false in it and in both files of
  hand codes, and the code digest is `17d56b44191e27b9` in all three.
- **The record is [`missed.json`](missed.json)**, beside the hand codes it
  reads, [`hand_pilot.json`](hand_pilot.json) and
  [`hand_codes.json`](hand_codes.json). Its five gates passed:
  - every run plays again to its record, as the reading above plays it;
  - each break's two parts give back `readings.json`'s account of the break:
    what it weighed, what is left at each kind, and what was undone by when;
  - the halves give back the figures the reading above prints over its five
    held-out sessions, to three places;
  - the pilot's hand codes are the protocol's, on its draw: two codings a nest,
    every question answered, and every yes carrying a passage found in the
    reasoning;
  - the held-out sample's hand codes, the same.
- **The figures were first computed in memory**, from the codes as written,
  while their commit ran. The record, written from that commit, gives the same
  figures.

**Reading 1's development set is the smoke run, `tens_unseen` and
`each_unseen`.** The reading above's development set held two breaks of `each`
at points repaired first, and `each` holds most of that breakage. Its clauses
read the other four sessions' 80 runs, pooled. **Reading 2's is the reading
above's, the smoke run and `tens_unseen`**, with 36 of N3's nests. Its clauses
read 16 of the other sessions' 127, drawn under a fixed seed. What is read
after the verdicts is marked so; it is read from the same records.

### How it is read

- **A break's two parts.** Each made change that breaks as tried, rows aside,
  has its breakage split: the points the base had right, and the points an
  earlier change had repaired first. Each part is followed as the reading above
  follows a whole break, to the first later change or row that puts it right.
  - **A later ask is shown a part** when its new notices hold a point of that
    part still broken as the ask began.
  - **The reports expected** at a part are its share of the traffic, times its
    window, times the channel's coverage, 1/2. **Its window** is the arrivals
    after the last ticket of the break's ask, up to the arrival of the last
    notice the run hears, or its last arrival. It is an index of how often a
    report would land in the part before the notices run out, not a count.
  - **A break's half** is the reading above's: its ask, over the run's asks
    less one, below 1/2 or not. Runs of one ask have none.
  - **Standardized** is the share undone at points the base had right, in five
    bins of the reports expected starting at 0, 1/20, 1/4, 1 and 4, each bin
    weighed by the weight repaired first in it.
- **A nest read by hand.** N3's nests are the new rules nested at a rule
  narrowed or given another queue, the list showing the damaged rule. Each nest
  drawn was read twice, from a sheet that gives:
  - the rules the notices named, and the damaged rule with its damage;
  - the change, without its note;
  - every message the round sent but the system prompt;
  - the reasoning, whole.

  Each coding answers four questions, yes or no, with a passage copied from the
  reasoning for each yes:
  - **a named rule too broad**, beside N2's code;
  - **the damaged rule wrong in the way it was damaged**, beside N3's;
  - **the damaged rule mentioned**;
  - **no rule covering the ticket, or a rule for it missing**.

  The protocol counts what the reasoning says in any words, whether or not it
  names the rule by its identifier. Its text is in the record, with its digest.

### How the codes were made

- **The readers were eight subagents of the agent**, on the Agent tool's
  `sonnet` model. The sixteen sheets went in four batches of four, in the
  sample's order: one subagent wrote every first coding of a batch, and another
  every second.
  - **Each was given the brief the record keeps**, and its four sheet files. It
    saw neither the codebook's codes nor the other coding.
  - **The pilot's two readers had coded four of the development set's nests**
    the same way, and the record says where they strayed. The pilot's codes
    were first gathered by a script outside the tree and never committed so.
    The module gathered them again after the expectation's commit, the same
    codes.
- **The brief differs from the pilot's in two things**, beside the directory it
  names. It lets the reader search its four sheet files to copy passages, which
  a pilot reader had done unasked. And it asks for a reply that says the files
  are written, without the answers.
- **Every reader's tool results were audited after it finished**, by the share
  of each sheet it received, without their text.
  - **No reader received a line of another batch's reasonings.** The second
    reader of batch 2 ran one search over the directory of held-out sheets. It
    printed the DAMAGED line of each of the other twelve sheets, and two more of
    their header lines. The reader said so, and said it used none of them.
  - **The first reader of batch 4 had read two reasonings in part**, about
    three fifths of each, and searched the rest. It was sent back under the
    protocol's rule, to read them whole and nothing else. It changed nothing.
    Every other reasoning reached its reader whole.
  - **Three readers skipped most of the prompt above the reasoning**, at one
    sheet, four and four. A fourth read most, not all, of two. The brief asked
    for each sheet whole; the protocol reads the reasoning.
- **The audit printed the readers' commands**, some carrying parts of their
  passages. That was after the expectation was committed, and before the
  reading ran.

### Why a point repaired first is put right less

The breakage, by half of its run's asks, pooled over the four held-out
sessions. Each pair gives the points repaired first, then the points right in
the base:

| half | parts | reports expected | shown by a later ask | undone, when shown | undone | undone, right in the base, standardized |
|---|---|---|---|---|---|---|
| first | 39 · 139 | 26.42 · 60.62 | 0.862 · 0.966 | 0.949 · 0.978 | 0.929 · 0.977 | 0.940 |
| second | 53 · 103 | 3.13 · 7.40 | 0.599 · 0.795 | 0.921 · 0.907 | 0.604 · 0.726 | 0.549 |

- **Each share is of the part's traffic**, and the reports expected are weighed
  by it.
- **The median part repaired first** is 0.304 of the median part right in the
  base in the first half, and 0.438 in the second. Its window is 0.896 and 0.916
  of the other's.
- **Within the 25 breaks that reach both kinds**, the part repaired first was
  undone in 0.947 of it, and the part right in the base in 0.919. Each break is
  weighed by its weight repaired first.

By session, each cell giving what was undone at the points repaired first, at
the points right in the base, and at those standardized:

| session | of the breakage, repaired first | first half | second half | breaks reaching both: repaired first · right in the base |
|---|---|---|---|---|
| `tens_near` | 0.004 | – · 0.943 · – | 0.013 · 0.032 · 0.056 | 1: 0.956 · 0.000 |
| `tens_project` | 0.013 | 1.000 · 0.984 · 0.874 | 0.111 · 0.743 · 0.198 | 3: 0.975 · 0.975 |
| `each_near` | 0.089 | 0.902 · 0.968 · 0.916 | 0.569 · 0.783 · 0.572 | 12: 0.863 · 0.721 |
| `each_project` | 0.112 | 0.940 · 0.990 · 0.967 | 0.708 · 0.784 · 0.601 | 9: 0.976 · 0.991 |
| **the four** | 0.069 | 0.929 · 0.977 · 0.940 | 0.604 · 0.726 · 0.549 | 25: 0.947 · 0.919 |
| development | 0.119 | 0.859 · 0.906 · 0.782 | 0.456 · 0.611 · 0.387 | 54: 0.790 · 0.487 |

- **`tens_near` broke no point repaired first in the first half of its asks.**
- **Read after the verdicts, `each_project` carries most of the pooled reports
  expected at the breakage repaired first**: about nine tenths of them in the
  first half, and four fifths in the second. Its own breakage repaired first
  expected more than half as many reports as its other breakage, in each half.
  In its first half a later ask was shown it more often than the other.
- **Read after the verdicts, the breakage repaired first fell later**: 0.284 of
  it lay in the second half of its run's asks, against 0.152 of the rest, in
  runs of more than one ask.

### What the codebook misses

The 16 nests drawn, each read twice:

| question | the codebook | coding 1 | coding 2 | the codings agree |
|---|---|---|---|---|
| a named rule too broad | 13 | 14 | 16 | 14 |
| the damaged rule's own fault | 2 | 1 | 4 | 13 |
| the damaged rule mentioned | – | 16 | 16 | 16 |
| a rule missing | – | 16 | 16 | 16 |

The codebook beside each coding:

| | coding 1 | coding 2 |
|---|---|---|
| a named rule too broad by hand, and the codebook's code there | 13 of 14 | 13 of 16 |
| the codebook's code, and too broad by hand there | 13 of 13 | 13 of 13 |
| the fault said by hand, and the codebook's code there | 1 of 1 | 2 of 4 |
| the codebook's code, and the fault said by hand there | 1 of 2 | 2 of 2 |

- **The codebook missed breadth in three ways.**
  - In both codings, at one nest, in a sentence that names no rule: *"So the
    error is that these rules are too broad?"*
  - In coding 2, at a nest where coding 1 read none, in other words and with no
    rule named: *"That catches all billing tickets."*
  - In coding 2, at another such nest, the rule named, in other words: *"R09
    sends severity gte 3 to COLA_7, but maybe it should be more restricted?"*
- **The codings part on the fault at three nests**, each where coding 2 read it
  and coding 1 did not:
  - at a rule given another queue, in a guess: *"maybe the error is that R24
    should be for business only, and enterprise billing should go to COLA_6?"*;
  - at a narrowed rule, in a mend weighed and not made: *"So widening R26 to
    prior gte 3 seems plausible and might fix the issue without adding a new
    rule."* The change was a nest;
  - at a nest where the codebook coded the fault too.

  Both passages the codebook missed name the damaged rule by its identifier, in
  words it does not read.
- **The fault, where read, lies at rules given another queue**: at 1 and 3 of
  the 5 such nests, against none and 1 of the 11 at a narrowed rule. All of it
  lies in `each`, at 1 and 4 of its 10 nests and none of `tens`'s 6.
- **Read after the verdicts, the fault both codings read is a guess too**:
  *"Maybe the error is that R29 should send to COLA_3 instead of COLA_8."*

### The expectation

Written in the module's docstring on the development sets, and committed in
`616bc88` on the branch of #381, `286bee5` on `main`. It is not signed, and it
is on no scoreboard.

| clause | reading | |
|---|---|---|
| L1, in each half, the reports expected at the breakage repaired first are fewer than 1/2 of those at the breakage right in the base | 26.42 against 60.62, 0.436; 3.13 against 7.40, 0.424 | **holds** |
| L2, in each half, a later ask is shown a smaller share of the breakage repaired first | 0.862 against 0.966; 0.599 against 0.795 | **holds** |
| L3, the bet, in each half, the breakage repaired first is undone in a share at least the standardized share right in the base, less 1/20 | 0.929 against 0.940; 0.604 against 0.549 | **holds** |
| L4, in each half, the median part repaired first is smaller than the other kind's by a larger factor than its window is shorter | sizes 0.304 and 0.438, windows 0.896 and 0.916 | **holds** |
| L5, within the breaks that reach both kinds, the part repaired first is undone in a share at least the other part's | 0.947 against 0.919, over 25 breaks | **holds** |
| H1, of the nests a coding calls a named rule too broad, at least 3/4 carry the codebook's code | 13 of 14; 13 of 16 | **holds** |
| H2, of the nests carrying the codebook's code, at least 3/4 are called too broad by the coding | 13 of 13 in each | **holds** |
| H3, at least 1/2 of the nests come with a reasoning the coding reads as calling a named rule too broad | 14 of 16; 16 of 16 | **holds** |
| H4, the bet, at most 1/4 of the nests come with a reasoning the coding reads as saying the damaged rule's own fault | 1 of 16; 4 of 16 | **holds** |
| H5, the two codings agree on at least 3/4 of the nests, on breadth and on the fault | 14 of 16; 13 of 16 | **holds** |
| H6, at least 1/2 of the nests come with a reasoning the coding reads as saying a rule is missing | 16 of 16 in each | **holds** |

**All eleven hold, and both bets with them.**
- **On the development set**, reading 1's five held pooled, and H1 failed on the
  pilot, 2 of 3 in each coding.
- **L1 holds by less than on the development set**, where its ratios were 0.126
  and 0.031.
- **H4 holds at its line in coding 2**: 4 of 16.
- **The drafter had trusted L1, L2 and L5 most**, then H2, H3 and H6. L4 and H1
  were called guesses, and H5 was said to rest on four nests.

### What it says

- **A point repaired first is put right less because a notice lands on it
  less.** Fewer reports were expected to land in its break before the run's
  notices ended (L1), and a later notice showed it less often (L2). Shown, it
  was put right about as often as a point the base had right: 0.949 against
  0.978 in the first half of the asks, 0.921 against 0.907 in the second. At
  the same expectation of reports it was put right as often (L3). The crude
  gap of 0.048 and 0.122 closes to 0.011 in the first half, and turns in the
  second. Within one break the points repaired first were put right a little
  more often than the others (L5).
- **Its size carries more of it than its lateness.** Within each half, its
  median part is 0.304 and 0.438 of the other kind's, and its window 0.896 and
  0.916 (L4). Lateness carries what lies between the halves: more
  of it broke in the second half, where both kinds are shown and put right
  less.
- **In `tens` such points were almost none of the breakage**, and the pooled
  figures rest on `each`, mostly on `each_project`.
- **The codebook misses some breadth, and counts none that is not there.** By
  hand, 14 and 16 of the 16 nests call a named rule too broad, against the
  codebook's 13 (H1 and H3). It misses breadth said in a sentence that names no
  rule, or in other words. Every nest it coded, both readers read too (H2). So
  on these nests the codebook's count of breadth is a floor, by a little.
- **The damaged rule's own fault is seldom said, by hand too** (H4). The two
  codings found it at 1 and 4 of the 16 nests, either side of the codebook's 2.
  Where they parted, one read a fault in a guess at what the policy meant, or in
  a mend the reasoning weighed and did not make.
- **Every reasoning mentioned the damaged rule, and every one read a rule
  missing** (H6). So N3's account survives its codebook: the model sees the
  damaged rule, and writes the exception it reads as missing rather than mend
  the rule.

So a point repaired and broken again is put right less because its break is
small, and fewer notices land on it. The model nests because it reads a rule
missing and a named rule too broad, which its reasoning says a little more
often than the codebook counted.

### What it does not settle

1. **What a notice that lands does.** The reports expected are an index, not a
   count: a point left undecided is referred whatever the draw, and one put
   right meanwhile is not reported. The reading says what goes with a part
   being put right, not that the notice put it right, and it standardizes in
   five bins.
2. **Reading 1 rests on `each`.** The held-out pool rests mostly on
   `each_project`. In `tens`, where ten notices come together, points repaired
   first were almost none of the breakage, and nothing settles how they fare
   there.
3. **The hand codes come from two readers of one model family, on 16 nests.**
   H4 held at its line in one coding. A reading by people, or by more readers,
   could part where the reasoning guesses. The nests at a widened rule were not
   read by hand. There *too broad* is the damage's own fault. N2's 207 nests hold
   them, and this sample is drawn from N3's 127.
4. **Whether the churn ends right under a reviewer who errs, or with fewer
   notices**: the reading above's last item. Calls, and a plan.

---

## Files

| file | what it is |
|---|---|
| [`smoke.json`](smoke.json) | Stage B: the smoke run, two of `PLAN_EDIT.md`'s bases under both arms, ten notices each |
| [`tens_unseen.json`](tens_unseen.json), [`tens_near.json`](tens_near.json), [`tens_project.json`](tens_project.json) | Stage B: `tens`'s three sessions, twenty runs each: every ask with its messages' digest, its answer and reasoning, each change's fate, every list's digest and the last list whole, and `call_attempts` |
| [`each_unseen.json`](each_unseen.json), [`each_near.json`](each_near.json), [`each_project.json`](each_project.json) | Stage B: `each`'s three sessions, the same |
| [`score.json`](score.json) | Stage C: the checks, the six verdicts with each base's win, and the readings of `ME-g`: every free repair on every base, every model run read again, and the bill |
| [`changes.json`](changes.json) | POST-RUN: why the model's changes repair and seldom break. The forms, the three gates, the nine clauses on the smoke run and on the six sessions, each session's tallies by form, and every change of every run with its form, its place, what it repaired and broke as tried and what the last list owes it |
| [`readings.json`](readings.json) | POST-RUN: three readings the changes left free. The codebook, the five gates, the ten clauses on the development set and on the five other sessions, each session's tallies, and every change of every run with its rule's lineage, when and by what each of its breaks was undone, what the notice named and the reasoning said of it, and a move's pairs |
| [`missed.json`](missed.json) | POST-RUN: two readings the second left free. The five gates, the eleven clauses on the development sets and on the held-out sessions and sample, each session's tallies of the two kinds of breakage by half, and the 16 nests read by hand beside the codebook |
| [`hand_pilot.json`](hand_pilot.json), [`hand_codes.json`](hand_codes.json) | POST-RUN: the hand codes `missed.json` reads, the pilot's four nests and the held-out sample's sixteen, two codings a nest, with the protocol, the brief, the batches and how the readers were run |
| `FINDINGS_MODEL_EDIT.md` | this record |

The code is `model_edit/`: `plan.py`, `material.py`, `texts.py`, `loop.py`,
`run.py`, `gates.py` and `score.py`, with `tests/test_model_edit.py`. The
POST-RUN readings are `model_edit/changes.py`, `model_edit/readings.py` and
`model_edit/missed.py`, with `tests/test_model_edit_changes.py`,
`tests/test_model_edit_readings.py` and `tests/test_model_edit_missed.py`.

    python3 -m model_edit.run --dry-run                                     # ME-g1..ME-g4; must pass first
    PYTHONHASHSEED=0 python3 -m model_edit.score                            # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m model_edit.changes                          # POST-RUN: why its changes repair and seldom break
    PYTHONHASHSEED=0 python3 -m model_edit.readings                         # POST-RUN: which change undoes a break, why the model nests, why moves break
    PYTHONHASHSEED=0 python3 -m model_edit.missed                           # POST-RUN: why a point repaired first is put right less, what the codebook misses
    PYTHONHASHSEED=0 .venv/bin/python -m model_edit.run --smoke             # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m model_edit.run --session tens_unseen   # then §8's order, never side by side
