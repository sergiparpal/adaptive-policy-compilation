# At a reported error, an edit with no model, on policies it had never met — findings

Record opened on December 17, 2026, under [`PLAN_EDIT.md`](../PLAN_EDIT.md).
Sergi signed §0 on 2026-12-17, before any figure below existed, in a commit of
its own: `8ca740c` on the branch of #373, which is `160ee6d` on `main`.
- **The plan, its package, the signature, the stage, this record, the indexes
  and the banner that closes the plan** reached `main` in #373, merged by rebase
  on 2026-12-17 at Sergi's word, once CI was green.
- **The rebase gave the branch's commits new hashes.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`: the package's
  `7db5ce0` is `38c36f5`, the signature's `8ca740c` is `160ee6d`, and the
  stage's `11e095c` is `6138c1f`.

**Every hour here is UTC**, as the record keeps it. The machine's commits carry
CET, an hour ahead.

The stage's record, [`score.json`](score.json), names in its `_env` the commit
it was written from: `8ca740c`, the signature's.
- **Its code digest is `d40f854a9334fd93`, and `code_dirty` is false.** The
  digest reads the code's Python files. Rebuilt from git's trees, it is the same
  at the package's commit, the signature's, the stage's and #373's last,
  `3bb16d4`.
- **`git_dirty` is true, for files that are not the repository's.** Empty
  placeholder files sat untracked in the repository's root, named `.bashrc`,
  `.gitconfig`, `.claude/` and the like, as §10 of the plan foresaw. No module
  reads them, and no commit staged one.

**This record owns every figure in it**, the rehearsal's included.

**What it asked.** `PLAN_HANDED.md` started the loop from a base compiled once
from a manual, and a model told the true queue at a reported error closed the
base's one gap. An edit with no model closes that gap too. This plan asked
whether such an edit repairs policies it had never met.
- **The policies** are twenty of `PLAN_SENSITIVITY.md`'s family, each a list of
  29 rules over the tree's attributes and queues. The first rule that matches a
  ticket names its queue, and that list is the policy's truth.
- **The bases** are those lists *damaged* in known ways: 140 of them, seven a
  policy. Five have one damage, a rule left out, narrowed, widened, given
  another queue or moved. One has three damages, and one six.
- **The edit** hears a notice at a ticket, which names a queue. It widens one
  rule of that queue just enough to hold the ticket, where it stands or directly
  above the rule that decided. It never undoes what an earlier notice said
  (*remembering*). Among the edits that widen the fewest conditions it takes the
  one that changes the fewest decisions (*keeping*). If none serves, the
  ticket's own combination goes on top of the list.
- **The channel** is `PLAN_CHANNEL.md`'s, over the corpus's 2,000 arrivals under
  three draws: every arrival the list leaves undecided, and about half of those
  it decides wrongly.
- **The arms** drop one part of the edit, or tell it less (*The arms*, below).

**The stage ran on 2026-12-17 and adjudicated the seven signed rows. `ED-c`,
`ED-e` and `ED-g` hold, and `ED-a`, `ED-b`, `ED-d` and `ED-f` are refuted. None
is thin. `ED-h` is reported.** Zero API calls.

- **Told the right queue, the edit closes less than half of the gap that six
  damages leave** (`ED-a` refuted). The median policy's share is 0.4497 of the
  gap, against a line of 0.80.
- **Where only one thing is wrong, two runs in five end worse than the base they
  were handed** (`ED-b` refuted): 181 of 300 end above it, and 119 below.
- **Told only that a decision was wrong, it does harm** (`ED-c` holds): 57 of 60
  runs end below the untouched base.
- **Remembering earlier notices is what holds the edit up** (`ED-e` holds). It
  is worth 0.2055 of the traffic at six damages.
- **Widening rules is worth 0.0397 there over moving them alone** (`ED-g`
  holds). At one damage it is worth nothing, and at three less than nothing.
  **Counting the decisions an edit changes is worth nothing at six** (`ED-d`
  refuted).
- **A reviewer who errs at one ticket in a hundred leaves 34 of 60 runs above
  the untouched base** (`ED-f` refuted), where the line asked nine in ten.
- **The edit repairs nearly all that is wrong, and breaks what was right.** At
  six damages it put right 0.911 of what the bases had wrong. It broke 0.320
  times as much of what they had right, all of it at tickets no notice ever
  touched.
- **It repairs the two kinds of damage it has a move to undo**, a rule narrowed
  and a rule moved. Where a rule was left out, widened or given another queue,
  the median base ended below where it began.

**What follows, by the plan's own terms.** *"If it closes less than half,
`ED-a`'s median below 1/2, `PLAN_HANDED.md`'s gap was an easy one. Having a
model write the rule regains its interest."* So the edit does not become the
control that every later plan has to run beside its model. A repair without a
model still costs nothing to set there, and `PLAN_HANDED.md` had none.

**The drafter called the seven verdicts, and lost the bet's number.** The bet
was `ED-a`'s refutation with a median between 1/2 and 0.80. The row is refuted,
and the median fell below that range.

> **PROVENANCE: PRE-REGISTERED.** `ED-a` to `ED-g` were signed before any of
> their figures existed, and none of their bands was set on a development set.
> **`ED-h` is reported, not adjudicated.**
> - **The rehearsal's figures and the four recorded compiles'** were seen before
>   the lines were signed, and §0 gives them. The stage measured them again, the
>   same to every digit §0 prints, and they are kept here because no record
>   owned them.
> - **The readings chosen after the verdicts say so where they stand**: what a
>   run breaks against the size of its gap, how a run ended by the notices it
>   used, the kinds of damage against the size of the gap, what the runs that
>   ended below lost, and each row's statistic on the copies beside the twenty
>   policies. They read figures this record holds, and move no verdict.
>
> **WHAT WAS SEEN BEFORE THE STAGE.** §0 declares what the drafter had seen
> before the signature: the documents; the hidden policy's rules; the review's
> figures; every arm on 60 damaged copies of the hidden policy and on four
> recorded compiles; and the twenty policies and their 140 bases, counted with
> no arm.
>
> **Between the signature and the stage** nothing ran on the twenty policies.
> What ran, on the hidden policy's copies, was the suite of the signature's
> commit, four runs to measure the memory a process takes, and the stage's own
> program from end to end with the 60 copies standing in for the twenty
> policies, to lay out this file's tables.

**Each figure names its surface.**
- **Every row reads the traffic**: each of the 134,400 combinations weighs its
  probability under `harness/domain.py`'s sampling distribution. No record of
  this tree had read that surface. It is an exact share, where the corpus is a
  sample of 2,000 drawn from it.
- **The space**, where every combination weighs the same, stands beside it in
  `ED-h`.
- **The arrivals** are the corpus's. Counts of arrivals and of notices are
  counts over those 2,000.

**The words.**
- **A base's gap** is the share of the traffic it decides wrongly. A ticket left
  in conflict, or that no rule matches, counts as wrong.
- **The gap closed** by a run is the part of that gap its final list no longer
  loses: 1 when nothing is lost, 0 when the run ends where it began, negative
  when it ends below.
- **A run** is one base under one of the three draws. **A base's value** is the
  median over its three draws, and **a policy's value** on a row is the value of
  its base at the row's level.

**A verdict is *thin*** when leaving out one policy, with all its bases and
runs, would turn it.

---

## What was run

`PYTHONHASHSEED=0 python3 -m edit.score`, on 2026-12-17, from `8ca740c`. It ran
detached from the agent's harness.
- **It started at 10:06:54 and ended at 12:40:57**, on a machine that other work
  kept loaded, and was launched once. It counted 9,237 seconds: 3,405 of checks,
  2,050 of rehearsal, 47 on the recorded compiles and 3,724 on the twenty
  policies.
- **That is longer than §1 of the plan had measured**, about an hour and a half.
  The suite inside the first check took 54 minutes, and the plan's whole dry run
  had taken eleven.
- **It played 5,040 runs on the twenty policies**, 2,160 on the hidden policy's
  copies and 132 on the recorded compiles, over 13 processes.
- **Every final list was installed into a fresh rung 2 engine**, which decided
  every point as the stage had read it: 7,332 runs.
- **The record** is [`score.json`](score.json), 2.5 MB, a run a line, committed
  alone as `11e095c`, `6138c1f` on `main`. Zero API calls.

**The blocking checks passed before anything was written.**
- **`ED-g1`, the material.** The suite is green: 5,049 tests, 5 skipped. The
  policies, the 140 bases, the rehearsal's 60 and the draws give §7's digests.
  Every policy is decided exactly by its own list, and §1's counts came back.
- **`ED-g2`, the edit.** The arms give §7's digest on the four recorded
  compiles, 108 runs. A plain version, which shares no code with the edit and
  installs every candidate in a fresh engine, ended with the same list in all 56
  of its runs, over 1,188 notices.
- **`ED-g3`, what must hold.** In 70 whole runs, at 7,480 notices, every noticed
  ticket of an arm that names a queue ended decided as its notice said, `table`
  broke nothing, and a fresh engine decided every final list as it had been
  read. The edit's module names no truth, in a name or a string.
- **`ED-g4`.** One signature line, signed.

**The rehearsal came back first**, before any arm ran on a generated policy:
every arm on the hidden policy's 60 copies, with §8's digest.

### The material

Seven bases a policy, counted without running any arm. Each base's gap; the
arrivals it sends to a wrong queue; the notices it would draw if nothing were
edited, over the three draws; and, of the traffic it loses, the part where no
rule matches, where no rule of the right queue holds the ticket (*absent*), and
where one does and loses (*beaten*).

| bases | gap by traffic, quartiles | most | gap over the space, quartiles | wrong arrivals, median | notices, least · median | no rule · absent · beaten |
|---|---|---|---|---|---|---|
| a rule left out (`out`) | 0.0169 · 0.0329 · 0.0900 | 0.2000 | 0.0038 · 0.0126 · 0.0754 | 62 | 7 · 36 | 0.05 · 0.68 · 0.27 |
| narrowed (`cut`) | 0.0138 · 0.0260 · 0.0483 | 0.2644 | 0.0017 · 0.0108 · 0.0309 | 53.5 | 9 · 25.5 | 0.01 · 0.81 · 0.18 |
| widened (`wide`) | 0.0190 · 0.0251 · 0.1048 | 0.1883 | 0.0043 · 0.0170 · 0.0261 | 45.5 | 12 · 24.5 | 0.00 · 0.00 · 1.00 |
| another queue (`queue`) | 0.0210 · 0.0386 · 0.0794 | 0.5364 | 0.0037 · 0.0131 · 0.0585 | 70 | 5 · 37 | 0.00 · 0.81 · 0.19 |
| moved (`moved`) | 0.0132 · 0.0438 · 0.0830 | 0.2383 | 0.0136 · 0.0394 · 0.0783 | 76.5 | 7 · 37 | 0.00 · 0.00 · 1.00 |
| **one damage, all 100** | 0.0173 · 0.0320 · 0.0812 | 0.5364 | 0.0047 · 0.0185 · 0.0468 | 61.5 | 5 · 32 | 0.01 · 0.48 · 0.51 |
| **three damages, 20** | 0.0282 · 0.0584 · 0.1882 | 0.5340 | 0.0257 · 0.0984 · 0.1817 | 123 | 11 · 60 | 0.00 · 0.33 · 0.66 |
| **six damages, 20** | 0.0874 · 0.1375 · 0.2901 | 0.6019 | 0.0632 · 0.1521 · 0.2017 | 269.5 | 16 · 138.5 | 0.00 · 0.35 · 0.65 |

- **Every base draws a notice in every draw**, five at least. In 18 of the 140
  some arrival is left undecided.
- **How these lists compare with compiles is in §1 of the plan.** A compile of
  the prose manual loses almost nothing to rules that are there and lose. A list
  with one damage, 0.51 of what it loses.

### The arms

| arm | what a notice tells it | how it differs from `told` |
|---|---|---|
| `told` | the right queue | it is the edit, whole |
| `priorities` | the right queue | no rule is widened: a rule that already holds the ticket moves above the one that decided it, or the ticket's row goes on top |
| `no_keep` | the right queue | among the edits that widen the fewest conditions it takes the first, whatever it changes |
| `no_memory` | the right queue | it does not look at earlier notices |
| `neither` | the right queue | neither keeping nor remembering |
| `errs_100`, `errs_20` | the queue a reviewer believes | the reviewer errs at one ticket in 100, or in 20, and reports right decisions too when it believes another queue |
| `only_wrong` | that the decision was wrong | it may try any queue not yet discarded at that ticket, and adds no row |
| `table` | the right queue | the ticket's row goes on top, and no rule is ever edited |
| `undo` | — | a reference that knows the damages, and undoes the one that put the ticket wrong |

---

## The seven rows

| row | statistic, by traffic | line | value | verdict |
|---|---|---|---|---|
| `ED-a` | six damages: the share of the gap `told` closes, median of 20 policies | ≥ 0.80 | **0.4497** | **refuted** |
| `ED-b` | one damage: runs `told` ends above the untouched base | ≥ 9/10 | **181** of 300, **0.6033** | **refuted** |
| `ED-c` | six damages: runs `only_wrong` ends below the untouched base | > 1/2 | **57** of 60, **0.9500** | **holds** |
| `ED-d` | six damages: `told` less `no_keep`, median of 20 policies | ≥ 0.01 | **0.0000** | **refuted** |
| `ED-e` | six damages: `told` less `no_memory`, median of 20 policies | ≥ 0.01 | **0.2055** | **holds** |
| `ED-f` | six damages: runs `errs_100` ends above the untouched base | ≥ 9/10 | **34** of 60, **0.5667** | **refuted** |
| `ED-g` | six damages: `told` less `priorities`, median of 20 policies | ≥ 0.01 | **0.0397** | **holds** |

`ED-h` is reported, and everything below that is not in the table is its.

**None is thin.** Leaving out any one policy, with all its bases and runs, turns
no verdict.

**Each policy's value in every row**, as §8 asks:

| policy | gap at six damages | `ED-a`: closed | `ED-d`: keeping | `ED-e`: remembering | `ED-g`: widening | `ED-b`: above, of 15 | `ED-c`: below, of 3 | `ED-f`: above, of 3 |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.1016 | 0.367 | +0.0112 | +0.1348 | +0.0651 | 13 | 3 | 2 |
| 1 | 0.2901 | 0.537 | −0.0219 | +0.3473 | +0.0160 | 9 | 3 | 3 |
| 2 | 0.0879 | −0.001 | −0.0165 | +0.3508 | −0.0271 | 10 | 3 | 0 |
| 3 | 0.0872 | 0.068 | +0.0391 | +0.0550 | −0.0154 | 9 | 3 | 0 |
| 4 | 0.3816 | 0.784 | +0.0408 | +0.3652 | +0.1916 | 11 | 3 | 3 |
| 5 | 0.0962 | −0.376 | −0.0037 | +0.3248 | −0.0797 | 10 | 3 | 0 |
| 6 | 0.2527 | 0.431 | −0.0421 | +0.2408 | +0.0705 | 5 | 3 | 3 |
| 7 | 0.1266 | 0.203 | +0.0134 | +0.3015 | +0.0634 | 10 | 3 | 1 |
| 8 | 0.0546 | −0.170 | +0.0098 | +0.3941 | +0.0023 | 8 | 3 | 0 |
| 9 | 0.0390 | −0.816 | −0.0080 | +0.1473 | −0.0366 | 6 | 3 | 0 |
| 10 | 0.0256 | −1.690 | −0.0066 | +0.1599 | −0.0465 | 10 | 3 | 0 |
| 11 | 0.3074 | 0.642 | −0.0188 | +0.2311 | +0.2574 | 10 | 3 | 3 |
| 12 | 0.1142 | 0.661 | +0.0281 | +0.2136 | +0.0803 | 7 | 3 | 1 |
| 13 | 0.2484 | 0.468 | −0.0469 | +0.2772 | +0.0129 | 9 | 3 | 3 |
| 14 | 0.2930 | 0.910 | 0.0000 | +0.1974 | +0.0054 | 7 | 3 | 3 |
| 15 | 0.2427 | 0.795 | +0.0275 | +0.1053 | +0.1707 | 9 | 3 | 3 |
| 16 | 0.0192 | −2.078 | 0.0000 | −0.0309 | −0.0515 | 11 | 1 | 0 |
| 17 | 0.6019 | 0.919 | −0.0070 | +0.1000 | +0.1094 | 8 | 2 | 3 |
| 18 | 0.2900 | 0.882 | +0.0232 | +0.0941 | +0.2066 | 12 | 3 | 3 |
| 19 | 0.1485 | 0.786 | 0.0000 | +0.0557 | +0.1639 | 7 | 3 | 3 |

- **On `ED-a` three of the twenty policies reach 0.80, and six end below zero.**
  Those six are among the seven whose gap is under a tenth of the traffic, and
  the seventh closed 0.068 of it.
- **Remembering is worth a point or more in 19 policies of 20**, widening in 12,
  and keeping in 7.

**What the drafter expected.** All seven verdicts came out as §0 wrote them. The
bet's number did not.
- **§0's arithmetic borrowed the hidden policy's runs**, and its closest way put
  `ED-a`'s median near 0.78. The twenty policies' is 0.4497.
- §0 had said what such arithmetic is worth: *"The shares are borrowed from that
  one policy, so they say little about the others."*

### What the verdicts say

- **`ED-a`: `PLAN_HANDED.md`'s gap was an easy one**, by the plan's own terms.
  The edit closes that gap under all three draws, and on policies it had never
  met it closes less than half of what is wrong. Having a model write the rule
  regains its interest.
- **`ED-b`: the edit cannot be left to run on a base that is nearly right.** It
  needs a check first. The 119 runs that ended below lost a median of 0.0374 of
  the traffic, and the worst 0.3027 (read after the verdicts).
- **`ED-c`: what a notice has to carry is the queue's name.** The row says that
  a bare "wrong" is not enough for this edit. It does not say that nothing else
  could use one.
- **`ED-c`'s consequence no longer stands whole.** The plan would have paid a
  model *"for the name alone, and let the edit write the rule"*. With `ED-a` and
  `ED-b` refuted, the second half is no safe hand-over: a later plan that asks a
  model for the name should set this edit beside the model writing the rule, and
  beside the ticket's own row.
- **`ED-e`: a repair that forgets its earlier notices undoes itself.** Without
  the memory the median base with six damages ends below where it began.
- **`ED-d` and `ED-g`** are read beside the other levels, under *The parts*.
  Each says something else there.
- **`ED-f`: no plan should feed this edit from a reviewer without a check on the
  notices.** About eight false ones a run were enough.

**The rows lean on each other.** `ED-a`, `ED-d`, `ED-e` and `ED-g` read the same
60 runs of `told`, and all seven read the same twenty policies.

---

## The readings of `ED-h`

### Every arm, at the three levels

The gap closed by each arm, median over the bases with its quartiles, and the
runs that ended above the untouched base, **by traffic**:

| arm | one damage: gap closed | above | three damages: gap closed | above | six damages: gap closed | above |
|---|---|---|---|---|---|---|
| `told` | 0.351 [−1.017, 0.959] | 181 of 300 | 0.095 [−2.061, 0.784] | 29 of 60 | 0.450 [−0.128, 0.785] | 43 of 60 |
| `priorities` | 0.246 [0.051, 0.535] | 246 of 300 | 0.066 [−0.511, 0.542] | 37 of 60 | 0.207 [−0.176, 0.455] | 42 of 60 |
| `no_keep` | 0.098 [−1.784, 0.885] | 162 of 300 | −0.368 [−1.905, 0.740] | 28 of 60 | 0.570 [−0.336, 0.736] | 41 of 60 |
| `no_memory` | −0.664 [−3.581, 0.943] | 132 of 300 | −0.584 [−5.387, 0.268] | 21 of 60 | −0.518 [−3.518, 0.154] | 15 of 60 |
| `neither` | −1.842 [−7.785, 0.786] | 109 of 300 | −5.435 [−10.921, −0.298] | 9 of 60 | −0.603 [−4.683, −0.030] | 14 of 60 |
| `errs_100` | −3.143 [−5.319, −0.510] | 49 of 300 | −1.287 [−3.355, 0.489] | 20 of 60 | 0.173 [−0.637, 0.525] | 34 of 60 |
| `errs_20` | −5.705 [−10.340, −1.561] | 14 of 300 | −2.719 [−6.266, −0.030] | 14 of 60 | −0.414 [−1.530, 0.222] | 23 of 60 |
| `only_wrong` | −10.649 [−26.647, −2.739] | 52 of 300 | −11.040 [−27.266, −2.635] | 0 of 60 | −2.590 [−6.683, −1.570] | 3 of 60 |
| `table` | 0.127 [0.072, 0.220] | 300 of 300 | 0.113 [0.064, 0.159] | 60 of 60 | 0.149 [0.109, 0.174] | 60 of 60 |
| `undo` | 1.000 [1.000, 1.000] | 300 of 300 | 1.000 [1.000, 1.000] | 60 of 60 | 1.000 [0.997, 1.000] | 60 of 60 |

- **The quartiles say more than the medians.** At one damage `told`'s run from
  −1.017 to 0.959: some bases are repaired whole, and others end a gap further
  down than they began.
- **`table` never harms.** It puts the noticed ticket's own row on top and edits
  nothing. Every run ends above, and it closes about an eighth of the gap:
  0.127, 0.113 and 0.149.
- **Moving rules alone harms less often, and repairs less.** `priorities` ends
  above in 246 of 300, 37 of 60 and 42 of 60 runs.
- **The channel hears enough, for whoever knows the damages.** `undo` closes the
  whole gap at the median, after 1, 3 and 5 notices.
- **One run ended level with its base**, an `only_wrong` at one damage. Every
  other that is not above is below.

The record keeps each base's value under every arm, on both surfaces.

**The same over the space**, where every combination weighs the same:

| arm | one damage: gap closed | above | three damages: gap closed | above | six damages: gap closed | above |
|---|---|---|---|---|---|---|
| `told` | −1.040 [−7.405, 0.832] | 108 of 300 | −1.168 [−3.291, 0.027] | 16 of 60 | −0.717 [−1.869, 0.185] | 21 of 60 |
| `priorities` | 0.019 [−0.366, 0.153] | 197 of 300 | −0.046 [−0.388, 0.452] | 27 of 60 | −0.042 [−0.253, 0.131] | 25 of 60 |
| `no_keep` | −2.696 [−17.208, 0.066] | 88 of 300 | −1.103 [−4.218, 0.049] | 17 of 60 | −0.540 [−1.977, −0.029] | 14 of 60 |
| `no_memory` | −1.922 [−12.872, 0.752] | 109 of 300 | −1.359 [−7.141, 0.048] | 13 of 60 | −1.318 [−3.518, −0.361] | 5 of 60 |
| `neither` | −5.929 [−23.761, 0.307] | 83 of 300 | −4.201 [−8.629, −0.652] | 6 of 60 | −2.031 [−3.817, −0.681] | 3 of 60 |
| `errs_100` | −13.263 [−41.856, −3.241] | 16 of 300 | −1.302 [−12.099, −0.371] | 11 of 60 | −1.409 [−2.837, −0.375] | 6 of 60 |
| `errs_20` | −18.287 [−71.518, −6.460] | 6 of 300 | −3.139 [−14.032, −0.852] | 5 of 60 | −2.021 [−3.866, −0.791] | 2 of 60 |
| `only_wrong` | −28.173 [−90.401, −3.616] | 47 of 300 | −6.365 [−26.846, −3.617] | 0 of 60 | −3.006 [−9.537, −2.322] | 3 of 60 |
| `table` | 0.017 [0.007, 0.049] | 300 of 300 | 0.008 [0.003, 0.013] | 60 of 60 | 0.009 [0.005, 0.013] | 60 of 60 |
| `undo` | 1.000 [1.000, 1.000] | 300 of 300 | 1.000 [1.000, 1.000] | 60 of 60 | 0.999 [0.974, 1.000] | 60 of 60 |

**Over the space the median base ends below where it began, at every level.**
`told` breaks regions that few tickets reach, and no notice comes from there.

### On the hidden policy and on policies it had never met

The edit was built on the hidden policy, and §0's figures came from damaged
copies of it. **Each row's statistic on both** (set side by side after the
verdicts):

| statistic of | the hidden policy's copies | the twenty policies | line |
|---|---|---|---|
| `ED-a` | 0.8238 | 0.4497 | ≥ 0.80 |
| `ED-b` | 42 of 60 | 181 of 300 | ≥ 9/10 |
| `ED-c` | 60 of 60 | 57 of 60 | > 1/2 |
| `ED-d` | 0.0001 | 0.0000 | ≥ 0.01 |
| `ED-e` | 0.1218 | 0.2055 | ≥ 0.01 |
| `ED-f` | 47 of 60 | 34 of 60 | ≥ 9/10 |
| `ED-g` | 0.1009 | 0.0397 | ≥ 0.01 |

- **One line parts them.** `ED-a` would have held on the copies. The other six
  verdicts are the same on both.
- **The repair carries over, and the harm grows.** At six damages `told` put
  right 0.948 of what the copies had wrong and 0.911 of what the twenty
  policies' bases did. It broke 0.148 and 0.320 times as much.
- **By traffic the median run broke** 0.0064, 0.0178 and 0.0249 on the copies,
  at one, three and six damages, and 0.0303, 0.0570 and 0.0539 on the twenty.

### What sinks a run

Summed over the runs, as a multiple of what the bases had wrong: what each arm
put right, what it broke of what they had right, the part of that breakage at
tickets no notice ever touched, and the runs that broke nothing.

| arm | one damage: repaired | broke | of it, never noticed | runs that break nothing | three damages: repaired | broke | of it, never noticed | runs that break nothing | six damages: repaired | broke | of it, never noticed | runs that break nothing |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `told` | 0.949 | 0.662 | 1.000 | 62 of 300 | 0.928 | 0.493 | 1.000 | 0 of 60 | 0.911 | 0.320 | 1.000 | 0 of 60 |
| `priorities` | 0.471 | 0.246 | 1.000 | 147 of 300 | 0.555 | 0.233 | 1.000 | 6 of 60 | 0.541 | 0.253 | 1.000 | 6 of 60 |
| `no_keep` | 0.941 | 0.746 | 1.000 | 50 of 300 | 0.924 | 0.562 | 1.000 | 0 of 60 | 0.920 | 0.333 | 1.000 | 0 of 60 |
| `no_memory` | 0.745 | 2.027 | 0.946 | 62 of 300 | 0.683 | 1.510 | 0.948 | 0 of 60 | 0.675 | 1.156 | 0.948 | 0 of 60 |
| `neither` | 0.742 | 2.797 | 0.942 | 51 of 300 | 0.624 | 2.342 | 0.939 | 0 of 60 | 0.653 | 1.465 | 0.937 | 0 of 60 |
| `errs_100` | 0.890 | 1.856 | 0.988 | 0 of 300 | 0.881 | 0.846 | 0.990 | 0 of 60 | 0.867 | 0.546 | 0.990 | 0 of 60 |
| `errs_20` | 0.799 | 3.212 | 0.968 | 0 of 300 | 0.789 | 1.429 | 0.967 | 0 of 60 | 0.784 | 0.926 | 0.970 | 0 of 60 |
| `only_wrong` | 0.363 | 7.930 | 0.906 | 30 of 300 | 0.228 | 4.676 | 0.893 | 0 of 60 | 0.273 | 2.807 | 0.890 | 0 of 60 |
| `table` | 0.151 | 0.000 | — | 300 of 300 | 0.137 | 0.000 | — | 60 of 60 | 0.156 | 0.000 | — | 60 of 60 |
| `undo` | 1.000 | 0.000 | — | 300 of 300 | 0.999 | 0.000 | — | 60 of 60 | 0.997 | 0.000 | 1.000 | 57 of 60 |

- **All that `told` broke lies at tickets no notice ever touched.** That is so
  by construction: every noticed ticket ends decided as its notice said.
- **Without its memory the edit breaks three times as much or more, and repairs
  less.**
- **At six damages every run of `told` broke something.** At one, 62 of 300
  broke nothing.

### By kind of damage, at one damage

`told`, on the twenty bases of each kind, 60 runs:

| kind of damage | gap closed, median [quartiles] | above | repaired | broke | runs that break nothing | notices, median | above, over the space |
|---|---|---|---|---|---|---|---|
| `out` | −0.344 [−1.610, 0.246] | 25 of 60 | 0.904 | 1.061 | 0 of 60 | 94.5 | 7 of 60 |
| `cut` | 0.968 [−0.739, 1.000] | 44 of 60 | 0.973 | 0.549 | 27 of 60 | 6 | 36 of 60 |
| `wide` | −0.468 [−1.280, 0.766] | 28 of 60 | 0.935 | 0.860 | 1 of 60 | 70 | 10 of 60 |
| `queue` | −0.124 [−1.127, 0.636] | 31 of 60 | 0.954 | 0.658 | 4 of 60 | 88 | 10 of 60 |
| `moved` | 0.979 [0.511, 1.000] | 53 of 60 | 0.981 | 0.165 | 30 of 60 | 5 | 45 of 60 |

- **The plan had said which damages the edit can undo** (§6.2): *"The edit can
  widen a rule and move it, which undoes `cut` and `moved`. It cannot narrow a
  rule, give it another queue or bring one back."*
- **Those two are the kinds it repairs.** The 48 runs that closed their gap
  whole are all of them on a rule narrowed or moved. On the other three kinds
  the median base ends below where it began.
- **No kind reaches nine runs in ten**, `ED-b`'s line. The nearest, a rule
  moved, has 53 of 60.
- **`PLAN_HANDED.md`'s gap was a rule narrowed.** On that kind the edit closes
  0.968 of the gap at the median, and 16 runs of 60 still end below.
- **On the hidden policy's copies the kinds came out in another order**, with
  four bases each: narrowed 1.000, widened 0.597, another queue 0.530, moved
  0.275 and left out 0.100.

**The size of the gap counts beside the kind** (read after the verdicts). Of the
100 bases with one damage, the 25 with the largest gaps against the other 75:

| kinds of damage | gaps under the largest quarter: above | gap closed, median | the largest quarter: above | gap closed, median |
|---|---|---|---|---|
| narrowed, moved | 67 of 90 | 0.951 | 30 of 30 | 0.997 |
| left out, widened, another queue | 42 of 135 | −0.732 | 42 of 45 | 0.633 |

**Every arm, by kind**: the median gap closed, by traffic, and the runs above of
60.

| arm | `out` | above | `cut` | above | `wide` | above | `queue` | above | `moved` | above |
|---|---|---|---|---|---|---|---|---|---|---|
| `told` | −0.344 | 25 of 60 | 0.968 | 44 of 60 | −0.468 | 28 of 60 | −0.124 | 31 of 60 | 0.979 | 53 of 60 |
| `priorities` | 0.061 | 41 of 60 | 0.131 | 52 of 60 | 0.355 | 41 of 60 | 0.193 | 55 of 60 | 0.968 | 57 of 60 |
| `no_keep` | −0.690 | 20 of 60 | 0.146 | 34 of 60 | −0.671 | 24 of 60 | −0.127 | 29 of 60 | 0.981 | 55 of 60 |
| `no_memory` | −1.704 | 15 of 60 | 0.955 | 41 of 60 | −3.304 | 7 of 60 | −1.320 | 17 of 60 | 0.979 | 52 of 60 |
| `neither` | −2.905 | 9 of 60 | −0.726 | 31 of 60 | −4.677 | 5 of 60 | −4.037 | 15 of 60 | 0.981 | 49 of 60 |
| `errs_100` | −2.459 | 8 of 60 | −3.915 | 5 of 60 | −4.220 | 13 of 60 | −2.091 | 13 of 60 | −1.457 | 10 of 60 |
| `errs_20` | −4.799 | 2 of 60 | −8.259 | 3 of 60 | −8.293 | 3 of 60 | −5.201 | 3 of 60 | −3.151 | 3 of 60 |
| `only_wrong` | −13.542 | 0 of 60 | −18.119 | 15 of 60 | −19.942 | 1 of 60 | −14.349 | 1 of 60 | −0.258 | 35 of 60 |
| `table` | 0.110 | 60 of 60 | 0.146 | 60 of 60 | 0.193 | 60 of 60 | 0.153 | 60 of 60 | 0.085 | 60 of 60 |
| `undo` | 1.000 | 60 of 60 | 1.000 | 60 of 60 | 1.000 | 60 of 60 | 1.000 | 60 of 60 | 1.000 | 60 of 60 |

### By kind of error

Of what the bases lost where no rule matched, where no rule of the right queue
held the ticket, and where one did and lost, the part each arm put right:

| arm | one damage: no rule | absent | beaten | three damages: no rule | absent | beaten | six damages: no rule | absent | beaten |
|---|---|---|---|---|---|---|---|---|---|
| `told` | 1.000 | 0.948 | 0.949 | 0.665 | 0.944 | 0.921 | — | 0.920 | 0.907 |
| `priorities` | 0.371 | 0.157 | 0.763 | 0.135 | 0.135 | 0.767 | — | 0.162 | 0.742 |
| `no_keep` | 0.954 | 0.940 | 0.941 | 0.808 | 0.933 | 0.921 | — | 0.928 | 0.915 |
| `no_memory` | 1.000 | 0.786 | 0.702 | 0.564 | 0.691 | 0.680 | — | 0.686 | 0.669 |
| `neither` | 0.832 | 0.776 | 0.709 | 0.516 | 0.635 | 0.619 | — | 0.658 | 0.651 |
| `errs_100` | 0.774 | 0.899 | 0.883 | 0.698 | 0.902 | 0.871 | — | 0.872 | 0.865 |
| `errs_20` | 0.595 | 0.807 | 0.797 | 0.530 | 0.808 | 0.781 | — | 0.781 | 0.786 |
| `only_wrong` | 0.356 | 0.279 | 0.442 | 0.270 | 0.158 | 0.263 | — | 0.286 | 0.266 |
| `table` | 0.371 | 0.157 | 0.140 | 0.135 | 0.135 | 0.138 | — | 0.162 | 0.153 |
| `undo` | 1.000 | 1.000 | 1.000 | 1.000 | 0.999 | 0.998 | — | 0.998 | 0.997 |

- **`told` puts right nine tenths or more of each part** at one damage and at
  six. So the kind of error is not what sinks a run. The tickets no rule matched
  are the exception at three damages, where one base alone loses any.
- **Moving rules alone repairs what was beaten and little of what was absent.**
  Where no rule of the right queue holds the ticket, there is nothing to move.

### The parts, at every level

What each part of the edit is worth, as the rows read it: the median over the
policies, or over the 100 bases at one damage, of the difference in what the two
final lists decide right, with its quartiles.

| part | one damage: traffic | space | three damages: traffic | space | six damages: traffic | space |
|---|---|---|---|---|---|---|
| keeping: `told` less `no_keep` | 0.0000 [0.0000, +0.0208] | 0.0000 [0.0000, +0.0325] | +0.0049 [−0.0095, +0.0265] | +0.0092 [−0.0387, +0.1013] | 0.0000 [−0.0144, +0.0208] | −0.0001 [−0.0119, +0.0426] |
| remembering: `told` less `no_memory` | +0.0115 [0.0000, +0.1543] | 0.0000 [−0.0050, +0.0714] | +0.1651 [−0.0029, +0.2968] | +0.1272 [−0.0001, +0.2101] | +0.2055 [+0.1013, +0.3190] | +0.1418 [+0.0264, +0.2243] |
| widening: `told` less `priorities` | 0.0000 [−0.0247, +0.0158] | −0.0090 [−0.0807, +0.0005] | −0.0165 [−0.0431, +0.0494] | −0.0852 [−0.1614, −0.0108] | +0.0397 [−0.0241, +0.1503] | −0.0402 [−0.1122, +0.0636] |
| keeping, the memory off: `no_memory` less `neither` | +0.0021 [0.0000, +0.0621] | +0.0013 [0.0000, +0.0824] | +0.1233 [−0.0016, +0.1942] | +0.0731 [−0.0126, +0.1464] | +0.0413 [−0.0638, +0.1369] | +0.0091 [−0.0415, +0.1647] |

- **Remembering is worth most where most is wrong**: +0.0115, +0.1651 and
  +0.2055.
- **Keeping adds nothing to an edit that remembers, where much is wrong.** At
  six damages `told` ends with more decided right than `no_keep` in 30 runs and
  with less in 28.
  - **It earns its place on a base that is nearly right**, as the plan asked a
    refuted part to show. At one damage it ends with more in 134 runs and with
    less in 93, and above the untouched base in 181 of 300 against 162 of 300.
  - On the four recorded compiles `told` ends with more in 10 of 12 runs.
    `no_keep` ends below the untouched base in 3, and `told` in none.
  - With the memory off it is worth more at three and at six damages.
- **Widening pays only where much is wrong.** `ED-g` was signed at six damages
  and holds there. At one damage the median difference is nothing and at three
  it is against widening. Over the space it is against it at every level.

### Notices, and the arrivals routed right as they came

| arm | one damage: notices, median | false | undecided | arrivals routed right, more than untouched | three damages: notices, median | false | undecided | arrivals routed right, more than untouched | six damages: notices, median | false | undecided | arrivals routed right, more than untouched |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `told` | 50 | 0 | 194 | −1.5 [−107.2, +51.8] | 102 | 0 | 71 | −46.5 [−179.2, +216.2] | 125.5 | 0 | 47 | +75.0 [−115.8, +292.8] |
| `priorities` | 25.5 | 0 | 508 | +7.0 [0.0, +31.0] | 67 | 0 | 96 | +2.0 [−43.5, +106.2] | 133.5 | 0 | 106 | +35.5 [−17.5, +124.0] |
| `no_keep` | 68 | 0 | 185 | −27.0 [−142.8, +45.0] | 120 | 0 | 56 | −118.0 [−204.8, +169.8] | 133 | 0 | 47 | +65.0 [−119.0, +207.8] |
| `no_memory` | 53 | 0 | 549 | −25.5 [−201.5, +33.0] | 133 | 0 | 211 | −74.0 [−291.0, +122.5] | 227 | 0 | 232 | −102.0 [−358.5, +130.2] |
| `neither` | 97.5 | 0 | 706 | −99.5 [−420.5, +27.5] | 260 | 0 | 324 | −328.5 [−532.2, −60.5] | 318.5 | 0 | 232 | −233.0 [−572.0, +54.5] |
| `errs_100` | 160 | 2,446 | 381 | −205.5 [−297.5, −108.8] | 182 | 487 | 102 | −200.5 [−323.0, +74.8] | 183 | 466 | 69 | −26.5 [−242.2, +189.8] |
| `errs_20` | 280 | 10,731 | 316 | −402.5 [−476.8, −310.8] | 294.5 | 2,116 | 108 | −352.5 [−489.8, −55.2] | 302.5 | 2,155 | 63 | −163.0 [−380.0, +19.2] |
| `only_wrong` | 439.5 | 0 | 130 | −746.0 [−1,038.5, −207.0] | 647 | 0 | 19 | −931.5 [−1,192.0, −662.5] | 638.5 | 0 | 10 | −890.5 [−1,176.8, −659.8] |
| `table` | 29.5 | 0 | 561 | +4.0 [+2.0, +11.0] | 57 | 0 | 567 | +10.5 [+2.0, +21.0] | 128.5 | 0 | 123 | +21.0 [+7.0, +46.5] |
| `undo` | 1 | 0 | 20 | +60.0 [+30.0, +156.8] | 3 | 0 | 4 | +117.0 [+50.0, +368.2] | 5 | 0 | 7 | +259.0 [+150.0, +562.2] |

The last column of each level counts, of the 2,000 arrivals, those routed right
as they came, less those the untouched base routes right: the median, with its
quartiles.

- **At six damages `told` routed a median of 75 more arrivals right** than the
  untouched base. At one damage and at three it routed fewer.
- **Told only "wrong", the edit heard five times as many notices as `told` at
  six damages, and could do nothing at most of them**: 31,138 of 36,597.
- **A reviewer who errs at one ticket in a hundred sends about eight false
  notices a run whatever the gap**, as §6.11 of the plan had said: 8.2, 8.1 and
  7.8.

### What the edit did at a notice, and what it costs to run

| level | notices | choices keeping moved | placements containment undid | lists tried | a notice |
|---|---|---|---|---|---|
| one damage | 19,777 | 1,214 | 10,975 | 142,898 | 7.2 |
| three damages | 6,740 | 387 | 3,920 | 53,391 | 7.9 |
| six damages | 7,408 | 449 | 4,360 | 56,804 | 7.7 |

| arm | one damage: lists a notice | CPU seconds, all | most | three damages: lists a notice | CPU seconds, all | most | six damages: lists a notice | CPU seconds, all | most |
|---|---|---|---|---|---|---|---|---|---|
| `told` | 7.2 | 616 | 18.5 | 7.9 | 250 | 16.1 | 7.7 | 265 | 14.0 |
| `priorities` | 0.6 | 322 | 38.5 | 0.7 | 185 | 50.0 | 0.7 | 258 | 37.1 |
| `no_keep` | 5.4 | 535 | 12.0 | 5.6 | 183 | 9.1 | 5.8 | 223 | 12.6 |
| `no_memory` | 2.4 | 252 | 6.9 | 2.3 | 83 | 6.8 | 2.1 | 95 | 5.1 |
| `neither` | 1.7 | 264 | 8.3 | 1.7 | 94 | 7.0 | 1.6 | 94 | 6.5 |
| `errs_100` | 8.7 | 2,199 | 30.4 | 9.1 | 543 | 28.8 | 8.8 | 539 | 25.5 |
| `errs_20` | 11.4 | 9,199 | 93.3 | 11.5 | 2,007 | 62.1 | 11.4 | 2,120 | 74.4 |
| `only_wrong` | 36.6 | 9,574 | 81.8 | 36.8 | 2,699 | 76.7 | 35.8 | 2,494 | 78.0 |
| `table` | 0.0 | 18 | 0.3 | 0.0 | 6 | 0.5 | 0.0 | 7 | 0.4 |
| `undo` | 1.0 | 14 | 0.1 | 1.6 | 3 | 0.1 | 2.6 | 4 | 0.1 |

- **How many conditions each edit of `told` widened**, or whether the ticket's
  own row went on top:

| level | notices | widened 0 | widened 1 | widened 2 | widened 3 | widened 4 | widened 5 | widened 6 | widened 7 | widened 8 | row on top |
|---|---|---|---|---|---|---|---|---|---|---|---|
| one damage | 19,777 | 3,821 | 7,724 | 2,827 | 1,378 | 800 | 343 | 132 | 21 | 2 | 2,729 |
| three damages | 6,740 | 1,125 | 2,601 | 1,020 | 502 | 280 | 157 | 70 | 8 | 0 | 977 |
| six damages | 7,408 | 1,120 | 3,043 | 1,130 | 527 | 310 | 158 | 55 | 15 | 0 | 1,050 |

- **Keeping seldom acts** (§6.8): it chose another placement than the order of
  ties would have at 0.061, 0.057 and 0.061 of the notices, at one, three and
  six damages.
- **It is cheap.** `told` tries seven or eight lists at a notice. Its slowest
  run took 18.5 seconds of one processor, over 2,000 arrivals. The seconds are
  the machine's.

### The size of the gap

| level | the half with the smaller gaps | the half with the larger gaps |
|---|---|---|
| one damage | −0.517 | 0.566 |
| three damages | −2.048 | 0.757 |
| six damages | −0.086 | 0.785 |

- **The half of the bases with the larger gaps closes more of them**, at every
  level.
- **What a run breaks does not shrink with its gap** (read after the verdicts).
  Each level's bases in four equal groups, by the size of the gap, all by
  traffic:

| level | bases, by gap | put right, median | broke, median | gap closed, median | above |
|---|---|---|---|---|---|
| one damage | 0.0100 to 0.0171 | 0.0114 | 0.0089 | 0.146 | 39 of 75 |
|  | 0.0179 to 0.0319 | 0.0201 | 0.0181 | −0.291 | 36 of 75 |
|  | 0.0320 to 0.0804 | 0.0456 | 0.0484 | −0.157 | 34 of 75 |
|  | 0.0815 to 0.5364 | 0.1289 | 0.0325 | 0.812 | 72 of 75 |
| three damages | 0.0132 to 0.0254 | 0.0113 | 0.0657 | −3.545 | 0 of 15 |
|  | 0.0368 to 0.0581 | 0.0408 | 0.0825 | −0.979 | 3 of 15 |
|  | 0.0588 to 0.1431 | 0.0644 | 0.0397 | 0.573 | 11 of 15 |
|  | 0.2033 to 0.5340 | 0.3350 | 0.0520 | 0.811 | 15 of 15 |
| six damages | 0.0192 to 0.0872 | 0.0254 | 0.0556 | −0.476 | 4 of 15 |
|  | 0.0879 to 0.1266 | 0.0900 | 0.0639 | 0.103 | 9 of 15 |
|  | 0.1485 to 0.2900 | 0.2219 | 0.0358 | 0.775 | 15 of 15 |
|  | 0.2901 to 0.6019 | 0.2913 | 0.0541 | 0.784 | 15 of 15 |

- **So the edit pays where much is wrong, and where little is it is a gamble.**
  Where the base lost a tenth of the traffic or more, `told` ended above in 54
  of 54, 21 of 21 and 38 of 39 runs, at one, three and six damages. Where it
  lost less, in 127 of 246, 8 of 39 and 5 of 21. The tenth was chosen after
  seeing these figures.
- **`PLAN_HANDED.md`'s seed lost less than a hundredth of the traffic.** At one
  damage, on the smallest gaps of the twenty policies, this edit ended below
  almost as often as above. That seed's gap was of a kind it can undo, a rule
  narrowed, and of the policy it was built on.

**How `told`'s runs ended, by the notices they used** (read after the verdicts):

| notices the run used | one damage: above | gap closed, median | three damages: above | gap closed, median | six damages: above | gap closed, median |
|---|---|---|---|---|---|---|
| 10 or fewer | 86 of 86 | 1.000 | 1 of 1 | 0.845 | — | — |
| 11 to 20 | 21 of 26 | 0.701 | 3 of 3 | 0.897 | 1 of 3 | −0.562 |
| 21 to 50 | 21 of 41 | 0.092 | 4 of 6 | 0.654 | 3 of 4 | 0.905 |
| 51 to 100 | 25 of 60 | −0.730 | 9 of 18 | 0.065 | 12 of 15 | 0.768 |
| more than 100 | 28 of 87 | −0.539 | 12 of 32 | −0.846 | 27 of 38 | 0.330 |

- **At one damage few notices went with a repair.** On the hidden policy's
  copies it was the same: 21 of 22 ended above with ten notices or fewer, and 6
  of 17 with more than fifty. At six damages the count says little.
- A count of notices needs no truth beyond the notices. No row tested it as an
  alarm, and these are the runs that suggested it.

### Harm, at every level

§2.4 chose one damage for `ED-b` and six for `ED-f`. The same lines at the
others:

| level | `told` above, `ED-b`'s line | `errs_100` above, `ED-f`'s line |
|---|---|---|
| one damage | 181 of 300, would not | 49 of 300, would not |
| three damages | 29 of 60, would not | 20 of 60, would not |
| six damages | 43 of 60, would not | 34 of 60, would not |

**Neither line is met at any level.** On the hidden policy's copies the choice
of level would have decided `ED-b`: 57 of 60 at six damages, and 42 of 60 at
one.

### `table` under the reviewers who err, and `undo`

| arm | one damage: gap closed | above | three damages: gap closed | above | six damages: gap closed | above |
|---|---|---|---|---|---|---|
| `table` | 0.127 [0.072, 0.220] | 300 of 300 | 0.113 [0.064, 0.159] | 60 of 60 | 0.149 [0.109, 0.174] | 60 of 60 |
| `table_errs_100` | 0.081 [0.016, 0.199] | 238 of 300 | 0.083 [0.019, 0.153] | 54 of 60 | 0.139 [0.076, 0.171] | 56 of 60 |
| `table_errs_20` | −0.037 [−0.266, 0.079] | 122 of 300 | 0.043 [−0.174, 0.110] | 34 of 60 | 0.101 [0.006, 0.148] | 48 of 60 |

**The ticket's own row stands up to a reviewer who errs far better than the edit
does.** A false notice costs `table` one ticket, and the edit a region. At one
error in a hundred `table` ends above in 238 of 300, 54 of 60 and 56 of 60 runs,
and the edit in 49 of 300, 20 of 60 and 34 of 60. `undo` is in the tables above.

### The hidden policy's copies

The rehearsal's figures, which §0 gave before the signature, measured again by
the stage, **by traffic**:

| arm | one damage: gap closed | above | three damages: gap closed | above | six damages: gap closed | above |
|---|---|---|---|---|---|---|
| `told` | 0.573 [−0.233, 0.987] | 42 of 60 | 0.659 [0.143, 0.930] | 47 of 60 | 0.824 [0.641, 0.910] | 57 of 60 |
| `priorities` | 0.246 [0.161, 0.704] | 58 of 60 | 0.298 [0.164, 0.524] | 58 of 60 | 0.389 [0.229, 0.551] | 57 of 60 |
| `no_keep` | 0.591 [−0.255, 0.749] | 42 of 60 | 0.636 [−0.137, 0.838] | 44 of 60 | 0.833 [0.618, 0.911] | 56 of 60 |
| `no_memory` | 0.425 [−0.392, 0.996] | 34 of 60 | 0.646 [−1.889, 0.935] | 37 of 60 | 0.126 [−0.235, 0.569] | 38 of 60 |
| `neither` | −0.257 [−2.055, 0.500] | 24 of 60 | 0.408 [−0.462, 0.762] | 37 of 60 | −0.017 [−1.582, 0.441] | 26 of 60 |
| `errs_100` | −1.971 [−3.187, −0.362] | 9 of 60 | −0.001 [−2.008, 0.330] | 29 of 60 | 0.455 [0.228, 0.686] | 47 of 60 |
| `errs_20` | −6.212 [−11.189, −2.534] | 0 of 60 | −1.119 [−5.978, −0.553] | 2 of 60 | −0.062 [−0.772, 0.322] | 27 of 60 |
| `only_wrong` | −22.474 [−45.531, −8.744] | 11 of 60 | −6.858 [−16.935, −3.547] | 2 of 60 | −2.525 [−4.925, −1.263] | 0 of 60 |
| `table` | 0.107 [0.028, 0.214] | 60 of 60 | 0.110 [0.049, 0.156] | 60 of 60 | 0.130 [0.103, 0.186] | 60 of 60 |
| `undo` | 1.000 [1.000, 1.000] | 60 of 60 | 1.000 [1.000, 1.000] | 60 of 60 | 0.999 [0.995, 1.000] | 60 of 60 |

These are §0's figures, and they have an owner now. §8's digest is of the runs
they summarise.

### Four recorded compiles

Bases a model wrote and nobody damaged, from level 2's prose manual. **The
traffic decided right at the end**, by draw:

| arm | `deepseek/C2:1` | `deepseek/C2:5` | `at_once:A_0:2` | `at_once:A_0:3` |
|---|---|---|---|---|
| untouched | 0.9919 | 0.8626 | 0.7678 | 0.7965 |
| `told` | 1.0000 · 1.0000 · 1.0000 | 0.9998 · 0.9998 · 0.9998 | 0.9576 · 0.9531 · 0.9537 | 0.9708 · 0.9812 · 0.9777 |
| `priorities` | 0.9921 · 0.9923 · 0.9923 | 0.8904 · 0.8905 · 0.8906 | 0.8028 · 0.8051 · 0.8016 | 0.8221 · 0.8230 · 0.8202 |
| `no_keep` | 0.8985 · 0.9560 · 0.9811 | 0.9892 · 0.9773 · 0.9422 | 0.9552 · 0.9850 · 0.9626 | 0.9609 · 0.9706 · 0.9521 |
| `no_memory` | 1.0000 · 1.0000 · 1.0000 | 0.9998 · 0.9998 · 0.9998 | 0.4944 · 0.7038 · 0.7560 | 0.8825 · 0.9420 · 0.8311 |
| `neither` | 0.9616 · 0.9739 · 0.9775 | 0.9852 · 0.9870 · 0.9881 | 0.7224 · 0.6516 · 0.6758 | 0.8572 · 0.8375 · 0.8497 |
| `errs_100` | 0.9312 · 0.8763 · 0.9047 | 0.8651 · 0.9109 · 0.8361 | 0.9480 · 0.9318 · 0.8518 | 0.9559 · 0.9181 · 0.9397 |
| `errs_20` | 0.8211 · 0.7756 · 0.8591 | 0.8013 · 0.7406 · 0.8073 | 0.8093 · 0.7691 · 0.7932 | 0.8309 · 0.8202 · 0.7841 |
| `only_wrong` | 0.2866 · 1.0000 · 0.1458 | 0.2719 · 0.2798 · 0.3729 | 0.2520 · 0.2365 · 0.2685 | 0.3501 · 0.1299 · 0.0716 |
| `table` | 0.9921 · 0.9923 · 0.9923 | 0.8904 · 0.8905 · 0.8906 | 0.7951 · 0.7987 · 0.7953 | 0.8221 · 0.8230 · 0.8202 |

- **On these the edit did well.** `told` ended above the untouched base in all
  12 runs, and closed `PLAN_HANDED.md`'s seed, `deepseek/C2:1`, whole.
  `only_wrong` ended below in 11.
- **They cannot say why.** All four are compiles of one policy, the hidden one,
  from its prose. Such a compile loses almost nothing to rules that are there
  and lose (§1 of the plan).

---

## What this does not settle

The plan's §11 declared before the stage what no row could settle, and nothing
here moves it. Items 5 and 9 add to it.

1. **What a model would do on these policies.** It would need a manual for each,
   and calls. What this gives is the bar: a model that writes the rule at a
   reported error has to beat the edit on the same notices, and `table`, which
   never harms.
   **[NOTE 2026-12-23] Asked since on twenty other policies of the family, with
   no manual.** `PLAN_MODEL_EDIT.md` had the loops' own model write the changes
   at each reported error, told that the list is a damaged copy and shown the
   notices alone, beside this edit and `table` run again on its own bases. It
   ended above both on most of them, and where one thing was wrong it almost
   never harmed
   ([`results_model_edit/FINDINGS_MODEL_EDIT.md`](../results_model_edit/FINDINGS_MODEL_EDIT.md)).
   No verdict here moves.
2. **Whether a model can name the queue** at a reported error, which is what the
   edit has to be told.
3. **Errors that hold across a region.** The reviewers here err ticket by
   ticket. One who misreads a rule would err the same way wherever it applies,
   and the memory would defend the mistake.
   **[NOTE 2026-12-28] Asked since**, by `PLAN_DRIFT.md`, on twenty other
   policies of the family. The edit learnt the mistake, and it cost less than as
   many scattered errors
   ([`results_drift/FINDINGS_DRIFT.md`](../results_drift/FINDINGS_DRIFT.md)). No
   verdict here moves.
4. **A policy that changes.** A memory of notices would hold old answers.
   **[NOTE 2026-12-28] Asked since**, by the same plan. From a base with six
   damages this edit went on gaining, and forgetting old notices did not pay its
   line. From a list that was right it ended too many runs below it. No verdict
   here moves.
5. **Another edit.** One that can narrow a rule, change its queue or bring one
   back would match the damages better. One that checks itself against its own
   log was tried on the hidden policy before the signature, and left for a plan
   of its own (§11 of the plan, item 5). Each is another lever, and would need
   other policies: these twenty are spent.
   **[NOTE 2026-12-27] The one that checks itself was asked since**, by
   `PLAN_SELFCHECK.md`, on twenty other policies of the family. It repaired as
   much as this edit and broke far less, and where one thing was wrong it still
   ended below its base too often for the line `ED-b` had
   ([`results_selfcheck/FINDINGS_SELFCHECK.md`](../results_selfcheck/FINDINGS_SELFCHECK.md)).
   No verdict here moves.
6. **Bases a model compiles or a loop grows.** Damaged lists are neither. The
   four recorded compiles are all the hidden policy's.
   **[NOTE 2026-12-29] Read since on bases a loop grew**, by `PLAN_GROWN.md`,
   where this edit, as `told`, stood beside a model. From twelve such bases it
   ended above the untouched list on all twelve, by traffic, and left 0.949 right
   in the median one, from 0.779. On damaged copies as wrong it left 0.970. No
   row there bands it alone.
   [`../results_grown/FINDINGS_GROWN.md`](../results_grown/FINDINGS_GROWN.md).
7. **Other shapes and other domains.** The family is the hidden policy's
   neighbourhood: one ρ, one set of attributes, one set of conditions.
8. **What a notice costs**, and a channel that hears late or at another rate.
   Hearing half the errors means reviewing half of all decisions.
9. **Why the edit breaks what it breaks, notice by notice.** The record keeps
   how each run ended and not its path. While writing this the drafter replayed
   `told`'s runs to look, outside the record, so a later reading of those paths
   is not a blind bet.
10. **The outside report's other ideas**, which are about loops and not about
    this edit.

---

## Files

| file | what it is |
|---|---|
| [`score.json`](score.json) | the stage: the checks, the seven verdicts with each policy's value, the readings of `ED-h`, and every base and every run, a line each, of the twenty policies (`stage`), the hidden policy's copies (`rehearsal`) and the recorded compiles (`compiles`) |
| `FINDINGS_EDIT.md` | this record |

The code is `edit/`: `plan.py`, `material.py`, `lists.py`, `editor.py`,
`runs.py`, `gates.py` and `score.py`, with `tests/test_edit.py`.

    python3 -m edit.score --dry-run          # ED-g1..ED-g4; must pass first
    PYTHONHASHSEED=0 python3 -m edit.score   # ED-a to ED-g, the readings of ED-h
