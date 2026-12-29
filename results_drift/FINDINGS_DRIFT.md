# At a reported error, an edit with no model, when the policy changes and when the reviewer misreads a rule — findings

Record opened on December 28, 2026, under [`PLAN_DRIFT.md`](../PLAN_DRIFT.md).
Sergi signed §0 on 2026-12-27, before any figure below existed, in a commit of
its own: `8a8728a` on the branch of #385, which is `880b71f` on `main`.
- **The plan, its package, the signature, the stage, this record, the indexes
  and the banner that closes the plan** reached `main` in #385, merged by rebase
  on 2026-12-28 at Sergi's word. GitHub's auto-merge merged it on the first
  green `ci-complete`, while the other run, on the same head, was still going.
- **The rebase gave the branch's commits new hashes.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`: the package's
  `74fb4c5` is `0b5912e`, the signature's `8a8728a` is `880b71f`, and the
  stage's `0527852` is `212c2d5`. The record's `_env` names a commit of the
  branch, as it was when the record was written.

**Every hour here is UTC**, as the record keeps it. The machine's commits carry
CET, an hour ahead.

The stage's record, [`score.json`](score.json), names in its `_env` the commit
it was written from: `8a8728a`, the signature's.
- **Its code digest is `b6ceb0123b04307c`, and `code_dirty` is false.** The
  digest reads the code's Python files. Rebuilt from git's trees, it is the same
  at the package's commit, the signature's, the record's own and #385's last,
  `58f4495`: none of those files changed between them.
- **`git_dirty` is true, for files that are not the repository's.** Empty
  placeholder files sat untracked in the repository's root, named `.bashrc`,
  `.gitconfig`, `.claude/` and the like, as §10 of the plan foresaw. No module
  reads them, and no commit staged one.

**This record owns every figure in it**, the rehearsal's included.

**What it asked.** `PLAN_EDIT.md`'s edit needs no model. At a notice that names
a queue it widens one rule of that queue just enough to hold the ticket, and it
never undoes an earlier notice. `PLAN_SELFCHECK.md` gave it a second memory, a
log of the decisions nobody complained about. This plan asked what the two
memories do when what they hold is wrong.
- **The policy changes.** At arrival 1,000 of 2,000 one of its rules is left
  out, narrowed, widened, given another queue or moved, over 1/20 to 1/4 of the
  traffic. The reviewer knows the new policy from that arrival on, and every
  list is scored against it.
- **The reviewer misreads a rule.** Wherever it decides they name another queue,
  all through the run, over 1/100 to 1/20 of the traffic. The policy does not
  change. Beside them stands a reviewer whose errors fall at as many arrivals,
  on tickets and with queues drawn at random.
- **The policies** are twenty new ones of `PLAN_SENSITIVITY.md`'s family, each a
  list of 29 rules over the tree's attributes and queues. The first rule that
  matches a ticket names its queue.
- **The starts** are two. *The damaged base* is the old policy's list with six
  known damages. *The right base* is the old policy's list as it was.
- **The channel** is `PLAN_CHANNEL.md`'s, over the corpus's 2,000 arrivals under
  three draws: every arrival the list leaves undecided, and about half of those
  it decides wrongly.
- **The arms** are the edit, whole and without its memory, the edit with a
  memory that forgets, the same with the log beside it, and the tickets' own
  rows (*The arms*, below).

**The stage ran on the night of 2026-12-27 and adjudicated the nine signed rows.
`DR-a`, `DR-b`, `DR-f`, `DR-h` and `DR-i` hold, and `DR-c`, `DR-d`, `DR-e` and
`DR-g` are refuted. `DR-c` is thin. `DR-j` is reported.** Zero API calls.

- **When the policy changes under a damaged base, the edit goes on gaining.**
  293 of 300 runs end above the list the edit had at the change (`DR-a` holds).
  The median run gains 0.0898 of the traffic.
- **Its memory is worth keeping**: 0.1762 of the traffic over the same edit
  without one (`DR-b` holds). Without it the edit does harm.
- **Forgetting the old notices does not pay a point.** Emptying the memory at
  the change is worth 0.0051 where a notice is out of date (`DR-c` refuted,
  thin, the drafter's bet), and a window of 500 arrivals loses 0.0235 (`DR-d`
  refuted).
- **A list that was right cannot be left to the edit alone.** 225 of 300 runs
  end above the old policy's list (`DR-e` refuted), and the line asked for 270.
- **The log of silence defends the old policy.** On a right base, emptying it at
  the change is worth 0.0315 to the checked edit (`DR-h` holds), and a plain
  window, which does not know that anything changed, 0.0307 (`DR-i` holds).
- **When the policy changed, the checked edit with a window ended below its base
  in no run.** It ended above in 300 of 300 runs from the damaged bases and in
  300 of 300 from the right ones. On the rehearsal's policies it had in 292 of
  300 and 300 of 300. Where nothing changes the window costs it 0.0001 in the
  median policy.
- **A misread rule costs the edit 0.0681 less than as many scattered errors**
  (`DR-f` holds). Under the misreading 115 of 180 runs end above the base
  (`DR-g` refuted), and under a reviewer who never errs 42 of 60.

**What follows, by the plan's own terms.**
- **Only the first of `DR-a` and `DR-e` holds.** The edit, in the plan's words,
  is *"worth having where much was wrong already, and a list that was right
  needs something else"*.
- **The memory of notices stays whole.** Neither way of forgetting paid.
- **The log is what holds the checked edit back when the policy moves**, and a
  window is enough. Then, the plan says, *"the free control for a policy that
  can move is the checked edit with a window"*.
- **The reviewers of `ED-f` and `SC-c`, who err ticket by ticket, were the
  harder kind.** The plan gives that kind to a paid plan that wants a reviewer
  who errs.

**The drafter called the nine verdicts, and won the bet.** §0 had rehearsed
every arm on twenty policies of the same family, so the holds say that the
reading carries to new ones, and not that the drafter foresaw it.

> **PROVENANCE: PRE-REGISTERED.** `DR-a` to `DR-i` were signed before any of
> their figures existed. `DR-a` to `DR-g` were written before any arm had run
> under a change or a misreading, and `DR-h` before the rehearsal had been
> opened. **`DR-i` was added with the rehearsal read**, for what its arm had
> done there (§2.9 of the plan). **`DR-j` is reported, not adjudicated.**
> - **The rehearsal's figures** were seen before the signature, and §0 gives
>   them. The stage measured them again, and they are kept here because no
>   record owned them.
> - **The readings chosen after the verdicts say so where they stand**: what a
>   run gained or lost, the split by how many answers were old, and how much of
>   a misreading the lists had learnt. They read figures this record holds, and
>   move no verdict.
>
> **WHAT WAS SEEN BEFORE THE STAGE.** §0 declares what the drafter had seen
> before the signature: the documents; the hidden policy's rules; every arm on
> `PLAN_EDIT.md`'s twenty policies; and the twenty new policies, their bases,
> changes and misreadings, counted with no arm.
>
> **Between the signature and the stage** nothing ran but the suite of the
> signature's commit. While that suite and the stage ran, the drafter laid out
> this file's tables on the file of the trial that §0 names, which holds two of
> `PLAN_EDIT.md`'s policies.

**Each figure names its surface.**
- **Every row reads the traffic**: each of the 134,400 combinations weighs its
  probability under `harness/domain.py`'s sampling distribution. It is an exact
  share, where the corpus is a sample of 2,000 drawn from it.
- **The space**, where every combination weighs the same, stands beside it in
  `DR-j`.
- **The arrivals** are the corpus's. Counts of arrivals and of notices are
  counts over those 2,000.

**The words** are the plan's.
- **The untouched base** is the list a run starts from, never edited.
  **`frozen`** is `told`'s list when arrival 1,000 comes, never edited again.
- **A run** is one start under one of the three draws. **An old answer** is a
  ticket reported before the change whose queue the change moves.
- **A policy's value**, on a row that reads one arm less another, is the mean
  over its bases, each the median over its three draws.
- A ticket left in conflict, or that no rule matches, counts as decided wrongly.

**A verdict is *thin*** when leaving out one policy, with all its bases and
runs, would turn it.

---

## What was run

`PYTHONHASHSEED=0 python3 -m drift.score`, on 2026-12-27, from `8a8728a`,
`880b71f` on `main`. It ran detached from the agent's harness.
- **It started at 22:46:06 and ended at 23:34:35**, and was launched once. It
  counted 2,908 seconds: 639 of checks, the suite and a third of the rehearsal
  among them, 1,193 on the rest of the rehearsal, and 1,036 on the twenty
  policies. The machine was shared with other work.
- **It played 6,540 runs on the twenty policies**, over 13 processes, and as
  many on the rehearsal's.
- **Every final list was installed into a fresh rung 2 engine**, which decided
  every point as the stage had read it: 13,080 runs.
- **The record** is [`score.json`](score.json), 5.4 MB, a run a line, committed
  alone after the stage as `0527852`, `212c2d5` on `main`. Zero API calls.
- **A recount** from the record's runs, written apart from the scorer, gives the
  same rows, verdicts and labels, and the same 13,096 values behind the tables,
  the rehearsal's among them.

**The blocking checks passed before anything was written.**
- **`DR-g1`, the material.** The suite is green: 5,340 tests, 5 skipped. The
  policies, bases, changes, misreadings and scattered errors give §7's digests,
  none is a policy already spent, and §1's counts came back.
- **`DR-g2`, the arms.** Where nothing changes and nothing is forgotten they are
  `PLAN_EDIT.md`'s and `PLAN_SELFCHECK.md`'s, in 20 runs at 3,279 notices. The
  rehearsal's 2,180 runs of draw r1 give §7's digest, and so did all 6,540
  before a new policy was played.
- **`DR-g3`, what must hold.** In those 2,180 runs, at 260,204 notices, every
  notice an arm still remembered was obeyed at the end, and a fresh engine
  decided every final list as it had been read. The stage held its own runs to
  the same. The module that edits names no truth and no weight, in a name or a
  string.
- **`DR-g4`.** One signature line, signed.

### The material

Each policy has one damaged base, five changes and three misreadings, counted
without running any arm. By traffic, but the arrivals and the answers. *Old
answers* are the tickets reported before the change whose queue the change
moves, on the untouched base.

| the changed rule is | ways it could be, least · median | traffic the change moves, quartiles | what the damaged base gets wrong after it, quartiles | arrivals after it whose queue it moves, least · median · most | old answers, median policy · most | changes `DR-c` reads, of 20 |
|---|---|---|---|---|---|---|
| left out | 2 · 5 | 0.0712 · 0.0917 · 0.1180 | 0.1588 · 0.2159 · 0.2719 | 46 · 98 · 156 | 1 · 83 | 11 |
| narrowed | 38 · 69 | 0.0620 · 0.0835 · 0.1259 | 0.1338 · 0.1658 · 0.2368 | 53 · 87.5 · 188 | 0 · 59 | 9 |
| widened | 7 · 22 | 0.0699 · 0.0841 · 0.1140 | 0.1567 · 0.1908 · 0.2876 | 48 · 93 · 202 | 3 · 79 | 12 |
| another queue | 7 · 35 | 0.0814 · 0.1179 · 0.1543 | 0.1654 · 0.2382 · 0.3587 | 52 · 118 · 262 | 0 · 93 | 6 |
| moved | 45 · 116.5 | 0.0614 · 0.1033 · 0.1525 | 0.1802 · 0.2286 · 0.3077 | 42 · 97.5 · 234 | 0.5 · 46 | 10 |
| **all 100** | 2 · 35 | 0.0696 · 0.0975 · 0.1298 | 0.1596 · 0.2070 · 0.3000 | 42 · 97.5 · 262 | 0 · 93 | 48 |

- **The damaged bases**, before any change, get 0.0643, 0.1176 and 0.2101 of the
  traffic wrong by quartiles, 0.0270 at least and 0.5242 at most. In 8 of the
  100 changes the policy moves closer to the base.
- **Old answers are few.** In 52 of the 100 changes the median draw leaves none.
  In the other 48, which `DR-c` and `DR-d` read, it leaves 15 in the median.
  They belong to 18 of the 20 policies: policies 4 and 6 have none.
- **The sixty misreadings** move 0.0141, 0.0252 and 0.0353 of the traffic by
  quartiles, and name another queue at 30, 47 and 66.75 of the 2,000 arrivals.
  Each one's scattered errors fall at exactly as many.
- **Every policy is decided exactly by its own list**, and none is one of
  `PLAN_EDIT.md`'s twenty, of `PLAN_MODEL_EDIT.md`'s twenty, of
  `PLAN_SELFCHECK.md`'s twenty or the hidden one.

### The arms

| arm | what it remembers | what it does at a notice |
|---|---|---|
| `told` | every notice | `PLAN_EDIT.md`'s edit, whole and unchanged |
| `no_memory` | nothing | the same edit, free to undo an earlier notice |
| `forgets` | every notice since the change | the same as `told`; it empties its memory at arrival 1,000 |
| `window` | the notices of the last 500 arrivals | the same as `told` |
| `checked` | every notice, and every decision nobody reported | `PLAN_SELFCHECK.md`'s edit: `told`, but a change is refused if it turns more than three silent decisions for each notice it puts right |
| `checked_forgets` | the same, since the change | `checked`; it empties memory and log at arrival 1,000 |
| `checked_window` | the same, of the last 500 arrivals | `checked` |
| `table` | nothing | the ticket's own row on top, and no rule is ever edited |

- **Beside them stand two lists nobody edits**: the untouched base, and
  `frozen`, which is `told`'s list when arrival 1,000 comes.
- **Forgetting drops what was heard, and never what was done.** The rules
  already edited and the rows already placed stay.
- **`forgets` and `checked_forgets` are told when the policy changed**, which no
  deployment would be. `window` and `checked_window` are not.

---

## The nine rows

| row | statistic, by traffic | line | value | verdict |
|---|---|---|---|---|
| `DR-a` | damaged bases: runs `told` ends above `frozen` | ≥ 9/10 | **293** of 300, **0.9767** | **holds** |
| `DR-b` | damaged bases: `told` less `no_memory`, median of 20 policies | ≥ 0.01 | **0.1762** | **holds** |
| `DR-c` | damaged bases, the changes with an old answer: `forgets` less `told`, median of the policies that have one | ≥ 0.01 | **0.0051** | **refuted**, thin |
| `DR-d` | the same: `window` less `told` | ≥ 0.01 | **−0.0235** | **refuted** |
| `DR-e` | right bases: runs `told` ends above the untouched base | ≥ 9/10 | **225** of 300, **0.7500** | **refuted** |
| `DR-f` | damaged bases, no change: `told` under the misreading less under its scattered errors, median of 20 policies | ≥ 0.01 | **0.0681** | **holds** |
| `DR-g` | the same runs under the misreading: `told` ends above the untouched base | ≥ 9/10 | **115** of 180, **0.6389** | **refuted** |
| `DR-h` | right bases: `checked_forgets` less `checked`, median of 20 policies | ≥ 0.01 | **0.0315** | **holds** |
| `DR-i` | right bases: `checked_window` less `checked`, median of 20 policies | ≥ 0.01 | **0.0307** | **holds** |

`DR-j` is reported, and everything below that is not in the table is its.

**`DR-c` is thin.** Leaving out any one of nine of its eighteen policies would
turn it. No other verdict turns.

**Each policy's value in every row**:

| policy | `DR-a`: above `frozen`, of 15 | `DR-b`: the memory | `DR-c`: forgetting at the change | `DR-d`: a window | `DR-e`: above a right base, of 15 | `DR-f`: a misreading less scattered | `DR-g`: above, misread, of 9 | `DR-h`: the log emptied | `DR-i`: the log in a window |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 15 | +0.2942 | +0.0149 | −0.0678 | 13 | +0.0675 | 9 | +0.0289 | +0.0252 |
| 1 | 15 | +0.1192 | +0.0254 | +0.0093 | 9 | +0.0686 | 0 | +0.0321 | +0.0246 |
| 2 | 15 | +0.2874 | −0.0214 | −0.0246 | 12 | +0.0321 | 0 | +0.0211 | +0.0242 |
| 3 | 15 | +0.2994 | −0.0258 | −0.0147 | 11 | +0.0564 | 9 | +0.0475 | +0.0475 |
| 4 | 15 | +0.1953 | — | — | 11 | +0.0622 | 7 | +0.0508 | +0.0436 |
| 5 | 15 | +0.4053 | −0.0269 | −0.0368 | 12 | +0.0475 | 7 | +0.0204 | +0.0286 |
| 6 | 15 | +0.3377 | — | — | 9 | +0.0132 | 0 | +0.0315 | +0.0373 |
| 7 | 14 | +0.1473 | +0.0196 | +0.0003 | 9 | +0.0773 | 0 | +0.0387 | +0.0272 |
| 8 | 15 | +0.3882 | +0.0247 | −0.0215 | 12 | +0.0927 | 9 | +0.0359 | +0.0263 |
| 9 | 15 | +0.1114 | −0.0271 | −0.0281 | 12 | +0.0894 | 9 | +0.0310 | +0.0339 |
| 10 | 15 | +0.0555 | +0.0695 | +0.0088 | 15 | +0.0536 | 7 | +0.0315 | +0.0380 |
| 11 | 15 | +0.1731 | −0.0047 | −0.0031 | 14 | +0.0759 | 9 | +0.0459 | +0.0425 |
| 12 | 14 | +0.1680 | +0.0179 | −0.0223 | 12 | +0.1018 | 9 | +0.0310 | +0.0281 |
| 13 | 15 | +0.1637 | −0.0114 | −0.0289 | 9 | +0.0699 | 5 | +0.0168 | +0.0249 |
| 14 | 15 | +0.1784 | −0.0083 | −0.0346 | 10 | +0.0817 | 0 | +0.0490 | +0.0477 |
| 15 | 15 | +0.0641 | +0.0180 | +0.0032 | 15 | +0.1110 | 6 | +0.0213 | +0.0299 |
| 16 | 12 | +0.1594 | −0.0077 | −0.0625 | 12 | +0.0228 | 9 | +0.0201 | +0.0319 |
| 17 | 14 | +0.1739 | +0.0213 | −0.0125 | 9 | +0.0673 | 8 | +0.0161 | +0.0315 |
| 18 | 14 | +0.2713 | −0.0699 | −0.0440 | 10 | +0.1106 | 9 | +0.0450 | +0.0386 |
| 19 | 15 | +0.2850 | +0.0304 | −0.0328 | 9 | +0.0282 | 3 | +0.0416 | +0.0296 |

- **`DR-b`, `DR-f`, `DR-h` and `DR-i` are above a point in all twenty
  policies.**
- **On `DR-c` the eighteen policies split nine and nine**, from −0.0699 to
  +0.0695, and all nine above zero are above a point. That is why it is thin:
  its median lies in the gap between the two halves.
- **On `DR-d` no policy reaches a point**, and four are above zero.
- **On `DR-g` eight policies give all nine of their runs and five give none**,
  so it reads policies more than runs, as §6.11 of the plan had said.

**What the drafter expected.** §0 named the nine verdicts, all of them right,
and gave what each row had read on the rehearsal's policies:

| row | `PLAN_EDIT.md`'s twenty, in the rehearsal | the twenty new policies | line |
|---|---|---|---|
| `DR-a` | 292 of 300 | 293 of 300 | ≥ 9/10 |
| `DR-b` | +0.1990 | +0.1762 | ≥ 0.01 |
| `DR-c` | +0.0044 | +0.0051 | ≥ 0.01 |
| `DR-d` | −0.0089 | −0.0235 | ≥ 0.01 |
| `DR-e` | 239 of 300 | 225 of 300 | ≥ 9/10 |
| `DR-f` | +0.0616 | +0.0681 | ≥ 0.01 |
| `DR-g` | 108 of 180 | 115 of 180 | ≥ 9/10 |
| `DR-h` | +0.0316 | +0.0315 | ≥ 0.01 |
| `DR-i` | +0.0325 | +0.0307 | ≥ 0.01 |

**All nine values fell inside the middle nine tenths of §0's 4,000 draws**,
`DR-d`'s, `DR-e`'s and `DR-i`'s near the lower edge. `DR-c`'s hold had come in
0.14 of them, and it was the only verdict they left open.

### What the verdicts say

- **`DR-a`: a change of policy is no reason to stop the edit.** The 7 runs that
  ended below `frozen` lost 0.0209 in the median and 0.0458 at most (read after
  the verdicts).
- **`DR-b`: the memory defends old answers and is still most of what the edit is
  worth.** Without it 228 of 300 runs end below `frozen`, as each new edit
  undoes what earlier ones had put right.
- **`DR-c` and `DR-d`: forgetting gains where the policy changed and loses
  elsewhere.** `told` ends with 0.727 of the changed traffic right, `forgets`
  with 0.886 and `window` with 0.853. Elsewhere `told` breaks 0.0581 of the
  traffic, `forgets` 0.0766 and `window` 0.0971: the notices it drops were still
  holding edits back there.
- **`DR-e`: one change leaves a right list to the edit, and the edit breaks what
  nobody complains about.** It puts nearly all of the change right, 0.947, and
  breaks 0.0484 elsewhere. The 75 runs that ended below lost 0.0397 in the
  median (after the verdicts).
- **`DR-f` and `DR-g`: the edit learns the misreading, and elsewhere it breaks
  about what it breaks under a reviewer who never errs.** *A reviewer who
  misreads a rule*, below, says how much.
- **`DR-h` and `DR-i`: the check takes the old policy's silence for evidence
  against the new one.** §0's arithmetic had the whole log giving way 1,000
  arrivals after the change, which is all that was left. With the whole log the
  checked edit ends with 0.467 of the change right, and refused 74,961
  placements after it. With a window it ends with 0.817 and refused 29,667, and
  with the log emptied 0.941 and 6,164.

**The rows lean on each other.** All read the same twenty policies. `DR-a` to
`DR-d` read the same 300 runs of `told`, `DR-f` and `DR-g` the same 180, and
`DR-h` and `DR-i` the same 300 of `checked`.

---

## The readings of `DR-j`

### Every arm, when the policy changes

What the final list decides right, median over the runs with its quartiles, and
the runs that ended above, **by traffic**:

| arm | damaged base: right at the end | above the untouched base | above `frozen` | right base: right at the end | above the untouched base |
|---|---|---|---|---|---|
| untouched | 0.793 [0.700, 0.840] | — | — | 0.903 [0.870, 0.930] | — |
| `frozen` | 0.806 [0.764, 0.851] | 173 of 300 | — | the untouched base | — |
| `told` | 0.897 [0.874, 0.920] | 275 of 300 | 293 of 300 | 0.969 [0.907, 0.997] | 225 of 300 |
| `no_memory` | 0.680 [0.569, 0.803] | 111 of 300 | 72 of 300 | 0.949 [0.815, 0.997] | 180 of 300 |
| `forgets` | 0.892 [0.857, 0.923] | 264 of 300 | 260 of 300 | 0.969 [0.907, 0.997] | 225 of 300 |
| `window` | 0.867 [0.821, 0.900] | 234 of 300 | 240 of 300 | 0.966 [0.878, 0.997] | 208 of 300 |
| `checked` | 0.915 [0.891, 0.931] | 298 of 300 | 299 of 300 | 0.950 [0.929, 0.961] | 300 of 300 |
| `checked_forgets` | 0.943 [0.916, 0.961] | 295 of 300 | 298 of 300 | 0.980 [0.961, 0.997] | 289 of 300 |
| `checked_window` | 0.943 [0.925, 0.960] | 300 of 300 | 299 of 300 | 0.980 [0.969, 0.987] | 300 of 300 |
| `table` | 0.813 [0.733, 0.858] | 300 of 300 | 145 of 300 | 0.913 [0.877, 0.936] | 300 of 300 |

- **From a damaged base the checked edit with a window ended highest, with
  `checked_forgets`**, 0.943 and 0.943, and it does not know when the policy
  changed.
- **From a right base `told` and `checked_window` part in the tail more than in
  the median.** The median run ends at 0.969 and 0.980, and the lower quartile
  at 0.907 and 0.969.
- **No run ended level with its base**: every one that is not above is below.
- **`forgets` ends as `told` does from a right base**, because no notice comes
  before the change.
- **What the lines of `DR-a` and `DR-e` would say of the other arms.**
  `checked`, `checked_forgets` and `checked_window` meet both. `forgets`,
  `window` and `no_memory` miss both. `table` misses `DR-a`'s and meets
  `DR-e`'s. No row asked it of them.

**The same over the space**, where every combination weighs the same:

| arm | damaged base: right at the end | above the untouched base | above `frozen` | right base: right at the end | above the untouched base |
|---|---|---|---|---|---|
| untouched | 0.761 [0.683, 0.846] | — | — | 0.933 [0.866, 0.976] | — |
| `frozen` | 0.727 [0.640, 0.829] | 112 of 300 | — | the untouched base | — |
| `told` | 0.790 [0.719, 0.867] | 184 of 300 | 245 of 300 | 0.936 [0.811, 0.994] | 158 of 300 |
| `no_memory` | 0.601 [0.476, 0.747] | 69 of 300 | 63 of 300 | 0.937 [0.743, 0.994] | 151 of 300 |
| `forgets` | 0.770 [0.696, 0.857] | 172 of 300 | 207 of 300 | 0.936 [0.811, 0.994] | 158 of 300 |
| `window` | 0.751 [0.680, 0.822] | 151 of 300 | 188 of 300 | 0.938 [0.775, 0.994] | 156 of 300 |
| `checked` | 0.837 [0.754, 0.889] | 242 of 300 | 277 of 300 | 0.945 [0.889, 0.979] | 272 of 300 |
| `checked_forgets` | 0.849 [0.780, 0.909] | 248 of 300 | 262 of 300 | 0.966 [0.899, 0.995] | 200 of 300 |
| `checked_window` | 0.860 [0.787, 0.911] | 265 of 300 | 275 of 300 | 0.960 [0.915, 0.984] | 248 of 300 |
| `table` | 0.763 [0.684, 0.847] | 300 of 300 | 189 of 300 | 0.934 [0.867, 0.976] | 300 of 300 |

**Over the space no arm that edits rules meets the line of `DR-e` but
`checked`**, with 272 of 300 runs above. `checked_window` gives 248 of 300. The
log holds only what arrives.

### Which changes the edit cannot follow

From a right base, by the kind of change: the median of what the final list
decides right, by traffic, and the runs above the untouched base.

| arm | left out | above | narrowed | above | widened | above | another queue | above | moved | above |
|---|---|---|---|---|---|---|---|---|---|---|
| untouched | 0.908 | — | 0.916 | — | 0.916 | — | 0.882 | — | 0.897 | — |
| `told` | 0.975 | 50 of 60 | 0.907 | 28 of 60 | 0.999 | 53 of 60 | 0.907 | 36 of 60 | 0.998 | 58 of 60 |
| `no_memory` | 0.945 | 37 of 60 | 0.879 | 18 of 60 | 0.999 | 54 of 60 | 0.760 | 13 of 60 | 0.998 | 58 of 60 |
| `forgets` | 0.975 | 50 of 60 | 0.907 | 28 of 60 | 0.999 | 53 of 60 | 0.907 | 36 of 60 | 0.998 | 58 of 60 |
| `window` | 0.972 | 46 of 60 | 0.874 | 22 of 60 | 0.999 | 54 of 60 | 0.874 | 28 of 60 | 0.998 | 58 of 60 |
| `checked` | 0.948 | 60 of 60 | 0.953 | 60 of 60 | 0.958 | 60 of 60 | 0.943 | 60 of 60 | 0.944 | 60 of 60 |
| `checked_forgets` | 0.972 | 60 of 60 | 0.967 | 53 of 60 | 0.999 | 59 of 60 | 0.958 | 57 of 60 | 0.998 | 60 of 60 |
| `checked_window` | 0.974 | 60 of 60 | 0.977 | 60 of 60 | 0.983 | 60 of 60 | 0.980 | 60 of 60 | 0.985 | 60 of 60 |
| `table` | 0.916 | 60 of 60 | 0.923 | 60 of 60 | 0.923 | 60 of 60 | 0.894 | 60 of 60 | 0.902 | 60 of 60 |

- **`told` meets the line of `DR-e` only where a rule was moved**, 58 of 60, and
  misses it by a run where one was widened, 53 of 60.
- **The two worst are changes the edit has no move for.** It can widen a rule
  and place it, and cannot narrow one or give it another queue: 28 of 60 and 36
  of 60.
- **With the check and a window no kind leaves a run below its base**: 60 of 60
  above in each. Emptying the log at the change leaves some, 53 of 60 at a rule
  narrowed, because the check is blind again while its log fills.

From a damaged base, and against `frozen`:

| arm | left out | above | narrowed | above | widened | above | another queue | above | moved | above |
|---|---|---|---|---|---|---|---|---|---|---|
| untouched | 0.784 | — | 0.834 | — | 0.809 | — | 0.762 | — | 0.771 | — |
| `frozen` | 0.819 | — | 0.810 | — | 0.817 | — | 0.788 | — | 0.792 | — |
| `told` | 0.902 | 60 of 60 | 0.887 | 58 of 60 | 0.898 | 58 of 60 | 0.900 | 59 of 60 | 0.894 | 58 of 60 |
| `no_memory` | 0.698 | 12 of 60 | 0.638 | 7 of 60 | 0.701 | 19 of 60 | 0.641 | 9 of 60 | 0.746 | 25 of 60 |
| `forgets` | 0.894 | 52 of 60 | 0.877 | 47 of 60 | 0.908 | 53 of 60 | 0.883 | 54 of 60 | 0.911 | 54 of 60 |
| `window` | 0.864 | 49 of 60 | 0.864 | 41 of 60 | 0.870 | 48 of 60 | 0.850 | 51 of 60 | 0.885 | 51 of 60 |
| `checked` | 0.912 | 60 of 60 | 0.917 | 59 of 60 | 0.921 | 60 of 60 | 0.911 | 60 of 60 | 0.918 | 60 of 60 |
| `checked_forgets` | 0.938 | 60 of 60 | 0.924 | 59 of 60 | 0.956 | 60 of 60 | 0.929 | 59 of 60 | 0.958 | 60 of 60 |
| `checked_window` | 0.937 | 60 of 60 | 0.934 | 59 of 60 | 0.950 | 60 of 60 | 0.940 | 60 of 60 | 0.946 | 60 of 60 |
| `table` | 0.804 | 27 of 60 | 0.852 | 34 of 60 | 0.822 | 28 of 60 | 0.783 | 31 of 60 | 0.796 | 25 of 60 |

**By how much traffic the change moves**, the 100 changes in two halves by their
median, against the same lists. From a damaged base:

| arm | the smaller half | above | the larger half | above |
|---|---|---|---|---|
| untouched | 0.811 | — | 0.761 | — |
| `frozen` | 0.832 | — | 0.769 | — |
| `told` | 0.902 | 143 of 150 | 0.887 | 150 of 150 |
| `no_memory` | 0.676 | 23 of 150 | 0.685 | 49 of 150 |
| `forgets` | 0.893 | 119 of 150 | 0.891 | 141 of 150 |
| `window` | 0.873 | 107 of 150 | 0.855 | 133 of 150 |
| `checked` | 0.928 | 149 of 150 | 0.896 | 150 of 150 |
| `checked_forgets` | 0.948 | 149 of 150 | 0.938 | 149 of 150 |
| `checked_window` | 0.947 | 149 of 150 | 0.934 | 150 of 150 |
| `table` | 0.830 | 67 of 150 | 0.782 | 78 of 150 |

From a right one:

| arm | the smaller half | above | the larger half | above |
|---|---|---|---|---|
| untouched | 0.930 | — | 0.871 | — |
| `told` | 0.975 | 96 of 150 | 0.960 | 129 of 150 |
| `no_memory` | 0.979 | 90 of 150 | 0.926 | 90 of 150 |
| `forgets` | 0.975 | 96 of 150 | 0.960 | 129 of 150 |
| `window` | 0.978 | 93 of 150 | 0.954 | 115 of 150 |
| `checked` | 0.961 | 150 of 150 | 0.929 | 150 of 150 |
| `checked_forgets` | 0.986 | 143 of 150 | 0.973 | 146 of 150 |
| `checked_window` | 0.984 | 150 of 150 | 0.971 | 150 of 150 |
| `table` | 0.936 | 150 of 150 | 0.877 | 150 of 150 |

**A small change is the harder one to leave to the edit.** From a right base
`told` ends above in 96 of 150 runs where the change is among the smaller and in
129 of 150 where it is among the larger. It breaks 0.0491 elsewhere in the first
half and 0.0477 in the second, where there is more to gain.

### Where the repair and the harm lie

A run's mean, by traffic: what each arm put right of what its base had wrong and
what it broke of what the base had right, where the policy changed and
elsewhere; and the share of the changed traffic right at the end.

| base | arm | where the policy changed: repaired | broke | elsewhere: repaired | broke | of the change, right at the end |
|---|---|---|---|---|---|---|
| damaged | `told` | 0.0732 | 0.0021 | 0.1313 | 0.0581 | 0.727 |
|  | `no_memory` | 0.0636 | 0.0023 | 0.0926 | 0.2242 | 0.634 |
|  | `forgets` | 0.0887 | 0.0008 | 0.1231 | 0.0766 | 0.886 |
|  | `window` | 0.0854 | 0.0009 | 0.1196 | 0.0971 | 0.853 |
|  | `checked` | 0.0470 | 0.0032 | 0.1328 | 0.0202 | 0.469 |
|  | `checked_forgets` | 0.0904 | 0.0006 | 0.1308 | 0.0375 | 0.904 |
|  | `checked_window` | 0.0806 | 0.0011 | 0.1322 | 0.0258 | 0.806 |
|  | `table` | 0.0077 | 0.0003 | 0.0181 | 0.0000 | 0.125 |
| right | `told` | 0.1003 | 0.0000 | 0.0000 | 0.0484 | 0.947 |
|  | `no_memory` | 0.0858 | 0.0000 | 0.0000 | 0.0948 | 0.810 |
|  | `forgets` | 0.1003 | 0.0000 | 0.0000 | 0.0484 | 0.947 |
|  | `window` | 0.0970 | 0.0000 | 0.0000 | 0.0591 | 0.916 |
|  | `checked` | 0.0495 | 0.0000 | 0.0000 | 0.0007 | 0.467 |
|  | `checked_forgets` | 0.0996 | 0.0000 | 0.0000 | 0.0205 | 0.941 |
|  | `checked_window` | 0.0865 | 0.0000 | 0.0000 | 0.0043 | 0.817 |
|  | `table` | 0.0081 | 0.0000 | 0.0000 | 0.0000 | 0.077 |

- **The edit without the check follows a change nearly whole**, 0.947 from a
  right base, and pays elsewhere.
- **The check with its whole log follows half of it**, 0.467, and breaks almost
  nothing.
- **With a window it follows 0.817 and breaks 0.0043**, less than a tenth of
  what `told` breaks.

### Old answers

`DR-c` and `DR-d` read the 48 changes whose median draw leaves an old answer.
Over the others, and over all:

- **`forgets` less `told`**: +0.0051 where an answer is old, −0.0185 where none
  is, and −0.0090 over all 100.
- **`window` less `told`**: −0.0235, −0.0387 and −0.0312.
- **More old answers do not make forgetting pay** (read after the verdicts). In
  the 25 changes that leave 15 or fewer, `forgets` is worth +0.0073 in the
  median change, and in the 23 that leave more, −0.0069.

### The arrivals routed right on the way

Of the 1,000 arrivals after the change, those routed right as they came, and the
same less what the untouched base routes right, median with its quartiles:

| arm | damaged base: routed right after the change, median | beyond the untouched base | right base: routed right, median | beyond the untouched base |
|---|---|---|---|---|
| `told` | 864.5 | +87.0 [+7.2, +181.5] | 939 | +40.5 [−39.2, +81.0] |
| `no_memory` | 663 | −72.5 [−205.8, +53.8] | 937 | +36.0 [−69.5, +74.2] |
| `forgets` | 848 | +72.0 [−1.0, +171.5] | 939 | +40.5 [−39.2, +81.0] |
| `window` | 832.5 | +59.0 [−9.5, +164.0] | 940 | +41.5 [−43.2, +81.0] |
| `checked` | 888.5 | +101.5 [+46.2, +166.0] | 927 | +25.0 [+17.0, +36.0] |
| `checked_forgets` | 911 | +127.0 [+73.0, +214.8] | 965 | +59.0 [+27.0, +87.0] |
| `checked_window` | 912 | +128.5 [+66.2, +198.8] | 950 | +46.0 [+32.0, +62.0] |
| `table` | 796 | +13.0 [+7.0, +23.0] | 907 | +4.0 [+2.0, +6.0] |

**The three arms with a log route more arrivals right than `told` from a damaged
base.** From a right one `checked` learns the change late, 927 against 939, and
with a window it does not: 950.

### A reviewer who misreads a rule

The damaged bases, with a policy that does not change, **by traffic**:

| arm | misreads a rule: right at the end | above the untouched base | scattered errors: right at the end | above | never errs: right at the end | above |
|---|---|---|---|---|---|---|
| untouched | 0.882 [0.790, 0.936] | — | 0.882 [0.790, 0.936] | — | 0.882 [0.790, 0.936] | — |
| `told` | 0.909 [0.886, 0.928] | 115 of 180 | 0.835 [0.804, 0.871] | 65 of 180 | 0.926 [0.912, 0.956] | 42 of 60 |
| `no_memory` | 0.646 [0.550, 0.774] | 30 of 180 | 0.516 [0.420, 0.628] | 13 of 180 | — | — |
| `window` | — | — | — | — | 0.881 [0.828, 0.924] | 36 of 60 |
| `checked` | 0.939 [0.922, 0.954] | 149 of 180 | 0.916 [0.895, 0.940] | 138 of 180 | 0.968 [0.956, 0.980] | 58 of 60 |
| `checked_window` | — | — | — | — | 0.965 [0.954, 0.978] | 56 of 60 |
| `table` | 0.887 [0.818, 0.936] | 165 of 180 | 0.888 [0.819, 0.940] | 159 of 180 | 0.891 [0.822, 0.944] | 60 of 60 |

**Over the space**:

| arm | misreads a rule: right at the end | above the untouched base | scattered errors: right at the end | above | never errs: right at the end | above |
|---|---|---|---|---|---|---|
| untouched | 0.826 [0.735, 0.892] | — | 0.826 [0.735, 0.892] | — | 0.826 [0.735, 0.892] | — |
| `told` | 0.816 [0.748, 0.887] | 76 of 180 | 0.708 [0.651, 0.782] | 29 of 180 | 0.852 [0.777, 0.915] | 30 of 60 |
| `no_memory` | 0.597 [0.486, 0.760] | 23 of 180 | 0.447 [0.361, 0.592] | 3 of 180 | — | — |
| `window` | — | — | — | — | 0.764 [0.696, 0.859] | 18 of 60 |
| `checked` | 0.886 [0.805, 0.929] | 127 of 180 | 0.859 [0.793, 0.913] | 109 of 180 | 0.911 [0.844, 0.948] | 47 of 60 |
| `checked_window` | — | — | — | — | 0.918 [0.854, 0.946] | 49 of 60 |
| `table` | 0.827 [0.737, 0.893] | 175 of 180 | 0.827 [0.737, 0.893] | 173 of 180 | 0.827 [0.737, 0.893] | 60 of 60 |

Where the harm lies, a run's mean by traffic: where the reviewer names another
queue than the policy, and elsewhere.

| reviewer | arm | where the reviewer errs: repaired | broke | elsewhere: repaired | broke |
|---|---|---|---|---|---|
| misreads a rule | `told` | 0.0001 | 0.0186 | 0.1470 | 0.0554 |
|  | `no_memory` | 0.0003 | 0.0174 | 0.0974 | 0.2512 |
|  | `checked` | 0.0001 | 0.0182 | 0.1479 | 0.0252 |
|  | `table` | 0.0000 | 0.0034 | 0.0201 | 0.0000 |
| scattered errors | `told` | 0.0003 | 0.0032 | 0.1353 | 0.1264 |
|  | `no_memory` | 0.0004 | 0.0023 | 0.0810 | 0.3849 |
|  | `checked` | 0.0003 | 0.0031 | 0.1453 | 0.0586 |
|  | `table` | 0.0000 | 0.0029 | 0.0204 | 0.0000 |
| never errs | `told` | 0.0000 | 0.0000 | 0.1543 | 0.0533 |
|  | `window` | 0.0000 | 0.0000 | 0.1347 | 0.0979 |
|  | `checked` | 0.0000 | 0.0000 | 0.1547 | 0.0201 |
|  | `checked_window` | 0.0000 | 0.0000 | 0.1545 | 0.0231 |
|  | `table` | 0.0000 | 0.0000 | 0.0210 | 0.0000 |

- **The edit learns the misreading nearly whole** (read after the verdicts). Of
  the traffic the reviewer misreads, 0.961 ends decided wrongly under `told`,
  where the untouched bases had 0.238 of it wrong.
- **It costs about what the misreading moves**, 0.0255 of the traffic in the
  mean. Against a reviewer who never errs, on the same bases, `told` ends 0.0276
  lower in the median policy.
- **Scattered errors cost more because they break what they do not touch.**
  `told` breaks 0.1264 elsewhere under them, and 0.0554 under the misreading.
  Under them it ends 0.0935 below what it does with a reviewer who never errs.
- **The check does not help against a misreading.** It ends 0.0279 lower than
  under a reviewer who never errs, as `told` does, and 0.944 of the misread
  traffic ends wrong. By its rule several notices in one region outweigh the
  silence there. Against scattered errors it halves the cost: 0.0483.
- **`DR-g`'s shortfall is mostly the edit's own.** Under a reviewer who never
  errs `told` ends above in 42 of 60, which misses the same line. `checked` ends
  above in 149 of 180 under the misreading and in 58 of 60 without it.
- **`DR-f` read of the checked edit** is +0.0203: the same sign, and less than a
  third.

| contrast | policies | by traffic | over the space | by traffic, all of a policy's runs |
|---|---|---|---|---|
| `DR-f`: `told`, misread less scattered | 20 | +0.0681 [+0.0490, +0.0875] | +0.0774 [+0.0458, +0.1336] | +0.0729 [+0.0484, +0.0957] |
| the same of `checked` | 20 | +0.0203 [+0.0101, +0.0307] | +0.0081 [−0.0099, +0.0295] | +0.0204 [+0.0097, +0.0281] |
| `told`, misread less never errs | 20 | −0.0276 [−0.0416, −0.0152] | −0.0352 [−0.0541, −0.0081] | −0.0280 [−0.0413, −0.0125] |
| `told`, scattered less never errs | 20 | −0.0935 [−0.1080, −0.0743] | −0.1295 [−0.1709, −0.0751] | −0.0969 [−0.1135, −0.0673] |
| `checked`, misread less never errs | 20 | −0.0279 [−0.0383, −0.0202] | −0.0200 [−0.0329, −0.0036] | −0.0249 [−0.0340, −0.0170] |
| `checked`, scattered less never errs | 20 | −0.0483 [−0.0635, −0.0285] | −0.0270 [−0.0456, −0.0117] | −0.0493 [−0.0672, −0.0274] |
| `checked` less `told`, misread | 20 | +0.0278 [+0.0212, +0.0375] | +0.0438 [+0.0252, +0.0812] | +0.0308 [+0.0205, +0.0372] |
| `checked` less `told`, scattered | 20 | +0.0742 [+0.0633, +0.0968] | +0.1377 [+0.0806, +0.2027] | +0.0763 [+0.0635, +0.0881] |
| `window` less `told`, nothing changes | 20 | −0.0403 [−0.0699, −0.0153] | −0.0572 [−0.0855, −0.0159] | −0.0403 [−0.0699, −0.0153] |
| `checked_window` less `checked`, nothing changes | 20 | −0.0001 [−0.0044, +0.0028] | +0.0002 [−0.0067, +0.0066] | −0.0001 [−0.0044, +0.0028] |

### What a window costs when nothing changes

The damaged bases, a policy that stays and a reviewer who never errs.
- **The edit alone loses 0.0403 by it** in the median policy, and ends above its
  base in 36 of 60 runs instead of 42 of 60.
- **The checked edit loses 0.0001**, and ends above in 56 of 60 instead of 58 of
  60. On the rehearsal's policies it had lost 0.0053.

### Every contrast where the policy changes

The median over the policies, with its quartiles, by §0's statistic and by the
other it names, the median over all of a policy's runs:

| contrast | policies | by traffic | over the space | by traffic, all of a policy's runs |
|---|---|---|---|---|
| `DR-b`: `told` less `no_memory`, damaged | 20 | +0.1762 [+0.1503, +0.2925] | +0.1541 [+0.0975, +0.2451] | +0.1966 [+0.1497, +0.2929] |
| the same, right bases | 20 | +0.0489 [+0.0181, +0.0900] | +0.0303 [−0.0013, +0.0644] | 0.0000 [0.0000, +0.0120] |
| `DR-c`: `forgets` less `told`, damaged, with an old answer | 18 | +0.0051 [−0.0225, +0.0221] | +0.0247 [−0.0076, +0.0663] | +0.0043 [−0.0195, +0.0219] |
| the same, the changes with none | 18 | −0.0185 [−0.0298, +0.0004] | −0.0327 [−0.0519, −0.0007] | −0.0181 [−0.0283, +0.0062] |
| the same, all 100 changes | 20 | −0.0090 [−0.0200, +0.0063] | −0.0125 [−0.0400, +0.0270] | −0.0059 [−0.0116, +0.0057] |
| `DR-d`: `window` less `told`, damaged, with an old answer | 18 | −0.0235 [−0.0351, −0.0022] | −0.0252 [−0.0378, +0.0057] | −0.0248 [−0.0392, 0.0000] |
| the same, the changes with none | 18 | −0.0387 [−0.0549, −0.0293] | −0.0496 [−0.0645, −0.0266] | −0.0358 [−0.0524, −0.0281] |
| the same, all 100 changes | 20 | −0.0312 [−0.0444, −0.0189] | −0.0387 [−0.0503, −0.0170] | −0.0279 [−0.0459, −0.0194] |
| the same, right bases | 20 | −0.0083 [−0.0207, −0.0019] | −0.0044 [−0.0163, +0.0049] | 0.0000 [0.0000, 0.0000] |
| `DR-h`: `checked_forgets` less `checked`, right | 20 | +0.0315 [+0.0212, +0.0442] | +0.0217 [−0.0026, +0.0414] | +0.0346 [+0.0269, +0.0421] |
| the same, damaged bases | 20 | +0.0315 [+0.0190, +0.0361] | +0.0253 [+0.0039, +0.0404] | +0.0257 [+0.0212, +0.0382] |
| `DR-i`: `checked_window` less `checked`, right | 20 | +0.0307 [+0.0265, +0.0385] | +0.0148 [+0.0061, +0.0273] | +0.0289 [+0.0246, +0.0364] |
| the same, damaged bases | 20 | +0.0281 [+0.0245, +0.0351] | +0.0219 [+0.0095, +0.0302] | +0.0266 [+0.0224, +0.0345] |
| `checked` less `told`, damaged | 20 | +0.0093 [−0.0037, +0.0235] | +0.0200 [−0.0053, +0.0764] | +0.0101 [0.0000, +0.0259] |
| the same, right bases | 20 | −0.0080 [−0.0175, +0.0014] | +0.0333 [+0.0022, +0.0632] | −0.0257 [−0.0319, −0.0159] |
| `checked_window` less `told`, damaged | 20 | +0.0434 [+0.0279, +0.0594] | +0.0493 [+0.0172, +0.0942] | +0.0407 [+0.0276, +0.0596] |
| the same, right bases | 20 | +0.0226 [+0.0180, +0.0350] | +0.0606 [+0.0099, +0.0850] | +0.0022 [−0.0042, +0.0153] |

- **No verdict would change by the other statistic.**
- **Over the space two would**: `DR-a`'s, with 245 of 300 runs above, and
  `DR-c`'s, at +0.0247.
- **The checked edit with a window is worth 0.0434 over `told` from a damaged
  base and 0.0226 from a right one**, in the median policy. No row banded
  either.
- **The check alone, without forgetting, is worth 0.0093 from a damaged base and
  loses 0.0080 from a right one.**

### What the arms did

Over the 300 runs of each start, before arrival 1,000 and from it on:

| base | arm | notices a run, median | notices: before | after | edits: before | after | rows of a ticket: before | after | placements the check refused: before | after |
|---|---|---|---|---|---|---|---|---|---|---|
| damaged | `told` | 143 | 20,295 | 21,112 | 17,195 | 17,714 | 3,100 | 3,398 | 0 | 0 |
|  | `no_memory` | 292 | 34,550 | 50,397 | 33,505 | 49,517 | 1,045 | 880 | 0 | 0 |
|  | `forgets` | 157 | 20,295 | 24,052 | 17,195 | 21,549 | 3,100 | 2,503 | 0 | 0 |
|  | `window` | 165 | 21,765 | 25,775 | 18,760 | 23,182 | 3,005 | 2,593 | 0 | 0 |
|  | `checked` | 97 | 13,655 | 18,640 | 10,995 | 14,657 | 2,660 | 3,983 | 8,010 | 41,065 |
|  | `checked_forgets` | 89 | 13,655 | 15,179 | 10,995 | 13,451 | 2,660 | 1,728 | 8,010 | 8,775 |
|  | `checked_window` | 87 | 13,685 | 15,351 | 11,175 | 13,442 | 2,510 | 1,909 | 9,630 | 26,917 |
|  | `table` | 172 | 24,355 | 36,949 | 0 | 0 | 24,355 | 36,949 | 0 | 0 |
| right | `told` | 30 | 0 | 12,960 | 0 | 11,222 | 0 | 1,738 | 0 | 0 |
|  | `no_memory` | 32.5 | 0 | 17,150 | 0 | 16,787 | 0 | 363 | 0 | 0 |
|  | `forgets` | 30 | 0 | 12,960 | 0 | 11,222 | 0 | 1,738 | 0 | 0 |
|  | `window` | 30.5 | 0 | 13,322 | 0 | 11,681 | 0 | 1,641 | 0 | 0 |
|  | `checked` | 38 | 0 | 12,061 | 0 | 8,936 | 0 | 3,125 | 0 | 74,961 |
|  | `checked_forgets` | 18 | 0 | 7,233 | 0 | 5,970 | 0 | 1,263 | 0 | 6,164 |
|  | `checked_window` | 26.5 | 0 | 8,686 | 0 | 7,195 | 0 | 1,491 | 0 | 29,667 |
|  | `table` | 49.5 | 0 | 15,850 | 0 | 0 | 0 | 15,850 | 0 | 0 |

**Forgetting makes `told` ask for more, and the checked edit for less.** After
the change `forgets` heard 24,052 notices from the damaged bases against
`told`'s 21,112, and `checked_window` 15,351 against `checked`'s 18,640.

What each cost to run, over all its runs on the twenty policies. The seconds are
the machine's:

| arm | runs | CPU seconds, all | most in a run |
|---|---|---|---|
| `told` | 1,020 | 4,052 | 40.4 |
| `no_memory` | 960 | 1,547 | 8.9 |
| `forgets` | 600 | 1,272 | 13.6 |
| `window` | 660 | 1,524 | 12.2 |
| `checked` | 1,020 | 2,535 | 18.8 |
| `checked_forgets` | 600 | 693 | 8.6 |
| `checked_window` | 660 | 833 | 7.5 |
| `table` | 1,020 | 524 | 2.7 |

### The rehearsal's bases

§0 gave these figures before the signature, and the stage measured them again,
on `PLAN_EDIT.md`'s twenty policies and by traffic. When the policy changes:

| arm | damaged base: right at the end | above the untouched base | above `frozen` | right base: right at the end | above the untouched base |
|---|---|---|---|---|---|
| untouched | 0.759 [0.646, 0.844] | — | — | 0.908 [0.866, 0.935] | — |
| `frozen` | 0.785 [0.736, 0.843] | 168 of 300 | — | the untouched base | — |
| `told` | 0.897 [0.867, 0.919] | 277 of 300 | 292 of 300 | 0.966 [0.911, 0.998] | 239 of 300 |
| `no_memory` | 0.703 [0.574, 0.824] | 117 of 300 | 95 of 300 | 0.964 [0.855, 0.999] | 206 of 300 |
| `forgets` | 0.895 [0.850, 0.929] | 270 of 300 | 282 of 300 | 0.966 [0.911, 0.998] | 239 of 300 |
| `window` | 0.871 [0.832, 0.910] | 244 of 300 | 268 of 300 | 0.956 [0.880, 0.998] | 208 of 300 |
| `checked` | 0.910 [0.884, 0.928] | 294 of 300 | 299 of 300 | 0.950 [0.927, 0.963] | 300 of 300 |
| `checked_forgets` | 0.936 [0.915, 0.957] | 289 of 300 | 298 of 300 | 0.983 [0.962, 0.998] | 287 of 300 |
| `checked_window` | 0.938 [0.917, 0.955] | 292 of 300 | 300 of 300 | 0.980 [0.971, 0.988] | 300 of 300 |
| `table` | 0.780 [0.696, 0.860] | 300 of 300 | 159 of 300 | 0.916 [0.879, 0.940] | 300 of 300 |

- **`told` ended above `frozen` in all but 8 of 300 runs.** The median run
  gained 0.104, and those 8 lost 0.022 in the median. `no_memory` ended below in
  205.
- **A right list ended worse in 61 of 300 runs**, by 0.057 in the median and
  0.216 at most. Where the changed rule got another queue, `told` ended above in
  34 of 60.
- **`forgets` less `told`** was +0.0044 where an answer was old and −0.0066
  where none was. **`checked` less `told`**, from a right base, was −0.0084.

The two reviewers, and one who never errs:

| arm | misreads a rule: right at the end | above the untouched base | scattered errors: right at the end | above | never errs: right at the end | above |
|---|---|---|---|---|---|---|
| untouched | 0.862 [0.710, 0.913] | — | 0.862 [0.710, 0.913] | — | 0.862 [0.710, 0.913] | — |
| `told` | 0.903 [0.873, 0.933] | 108 of 180 | 0.840 [0.805, 0.878] | 92 of 180 | 0.932 [0.894, 0.957] | 43 of 60 |
| `no_memory` | 0.664 [0.535, 0.818] | 45 of 180 | 0.535 [0.427, 0.675] | 26 of 180 | — | — |
| `window` | — | — | — | — | 0.871 [0.832, 0.924] | 32 of 60 |
| `checked` | 0.937 [0.916, 0.953] | 145 of 180 | 0.917 [0.888, 0.943] | 125 of 180 | 0.963 [0.947, 0.974] | 57 of 60 |
| `checked_window` | — | — | — | — | 0.959 [0.942, 0.973] | 53 of 60 |
| `table` | 0.876 [0.757, 0.919] | 152 of 180 | 0.877 [0.758, 0.918] | 160 of 180 | 0.882 [0.759, 0.923] | 60 of 60 |

When nothing changed a window cost `told` 0.0347 and the checked edit 0.0053.

---

## What this does not settle

The plan's §11 declared the first eight before the stage. The other four came
with its record.

1. **What a model would do.** `PLAN_MODEL_EDIT.md`'s model saw the tickets of
   earlier notices, and its check kept a change only if it wronged none that was
   right. An old answer would then refuse the right change. That costs calls,
   and needs its own plan.
   **[NOTE 2026-12-28] Asked since**, by `PLAN_MODEL_DRIFT.md`, on twenty other
   policies of the family, one run each. With this record's window and check the
   model ended above both checked edits on 17 of 20 policies from a right list,
   on 17 of 20 from a damaged one and on 15 of 20 under a misreading (`MD-a`,
   `MD-b` and `MD-c` hold, the last thin). With the window alone it did so on 14
   of 20 damaged lists (`MD-f` refuted, thin).
   [`../results_model_drift/FINDINGS_MODEL_DRIFT.md`](../results_model_drift/FINDINGS_MODEL_DRIFT.md).
2. **A policy that moves under a manual.** Here no text says what the policy is.
   What a loop does when its prompt keeps the old one is still open.
3. **More than one change, a small one or a gradual one.** This one is a single
   rule, all at once, in the middle of the run, over 1/20 of the traffic at
   least.
4. **A reviewer who learns of the change late.** Here they name the new policy's
   queue from the first arrival after it.
5. **How to notice that a policy has changed.** No arm tries. A window forgets
   whether or not anything changed.
6. **Another window.** 500 is a quarter of the run, and was not chosen by
   looking. No row reads another.
7. **Bases a model compiles or a loop grows**, other shapes and other domains.
   The family is the hidden policy's neighbourhood: one ρ, one set of
   attributes, one set of conditions.
   **[NOTE 2026-12-29] Both edits have run since on bases a loop grew**, beside a
   model, in `PLAN_GROWN.md`, under a policy that stands still. By traffic the one
   that never forgets left 0.955 right in the median of twelve, from 0.779, and
   the one with a window 0.951. No row there bands them alone.
   [`../results_grown/FINDINGS_GROWN.md`](../results_grown/FINDINGS_GROWN.md).
8. **What a notice costs.** Hearing half the errors means reviewing half of all
   decisions, with somebody who knows of the change at once.
9. **Whether the checked edit with a window can be left to run.** By traffic it
   ended below no base it was handed when the policy changed, and over the space
   it ended below in 34 of 300 runs from the damaged ones and in 52 of 300 from
   the right ones. On the rehearsal's policies it had ended below its base in 8
   of 300 runs from the damaged ones and in none from the right ones. No row
   banded either, and both sets of policies are spent for that arm. When nothing
   changed it still ended below its base in 4 of 60 runs with six damages, and
   nobody has read it with one.
   **[NOTE 2026-12-28] Read since on the same twenty policies as that model**, and
   by no row there either. It ended above the list it was handed in 20 of 20 runs
   from a right list and in 20 of 20 from a damaged one, by traffic.
10. **The checked edit with a window under a reviewer who misreads.** It did not
    run there. A window would forget a misreading only if the reviewer stopped
    repeating it.
    **[NOTE 2026-12-28] It has run since**, beside that model. It ended above the
    list it was handed in 15 of 20 runs, and 0.885 of the misread traffic ended
    as the reviewer said.
11. **What defends a list from a misreading.** Neither memory does, and the
    check trusts it. A second reviewer, or a question about the region, is
    another lever.
12. **Why forgetting the notices helped half of the policies and hurt the other
    half.** The number of old answers does not part them. The record keeps where
    each run's harm lies, and not its path.

---

## Files

| file | what it is |
|---|---|
| [`score.json`](score.json) | the stage: the checks, the nine verdicts with each policy's value, the readings of `DR-j`, every start and every run of the twenty new policies, a line each (`stage`), and the rehearsal's figures as this package measures them (`rehearsal`) |
| `FINDINGS_DRIFT.md` | this record |

The code is `drift/`: `plan.py`, `loop.py`, `material.py`, `runs.py`, `gates.py`
and `score.py`, with `tests/test_drift.py`.

    python3 -m drift.score --dry-run          # DR-g1..DR-g4; must pass first
    PYTHONHASHSEED=0 python3 -m drift.score   # DR-a to DR-i, the readings of DR-j
