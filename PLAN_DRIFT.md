# PLAN_DRIFT — at a reported error, an edit with no model, when the policy changes and when the reviewer misreads a rule

> **[CLOSED 2026-12-28] Executed in full, with §0 signed.** Sergi signed §0 on
> 2026-12-27, before any figure of its rows existed. The stage ran once, that
> night, launched by the agent at his word, and the nine rows were read from it.
> - **`DR-a`, `DR-b`, `DR-f`, `DR-h` and `DR-i` hold**, none of them thinly.
> - **`DR-c`, `DR-d`, `DR-e` and `DR-g` are refuted**, `DR-c` thinly. `DR-c`'s
>   refutation was the drafter's bet.
> - `DR-j` is reported.
>
> **The figures are owned by
> [`results_drift/FINDINGS_DRIFT.md`](results_drift/FINDINGS_DRIFT.md)**, and no
> result is to be read off this file. The rehearsal's figures in §0 are of
> policies already spent, and stand as what the drafter had seen. The scoreboard
> is in [`STATUS.md`](STATUS.md).
>
> **Of *What it would change*, these outcomes apply.**
> - **Only the first of `DR-a` and `DR-e` holds**, so the edit is worth having
>   where much was wrong already, and a list that was right needs something
>   else.
> - **Neither way of forgetting the notices pays**, so that memory stays whole.
> - **The log has to be emptied, and a plain window does it.** The free control
>   for a policy that can move is the checked edit with a window.
> - **Errors that hold together cost less than scattered ones**, and a paid plan
>   that wants a reviewer who errs should take that kind.
>
> **The nine verdicts were the ones §0 expected.** It had rehearsed every arm on
> policies of the same family, so that says the reading carries to new draws.
> Two things went otherwise than this file argues, and the findings give both.
> - **`DR-c` is thin.** In §0's rehearsal no single policy turned it. Here half of
>   the policies gained from forgetting and half lost, and leaving out any one of
>   several turns it.
> - **The stage took longer than §1 measured**, on a machine shared with other
>   work.
>
> **The line immediately below says `unsigned`.** That was this file's status
> while it was drafted, and it has been false since 2026-12-27. The line is kept
> unedited and this banner is its correction. The banner touches no line of §0,
> adds no signature line, and travels alone.

**Status: drafted by Claude on 2026-12-27, unsigned.** Sergi asked for the draft
that day, and on the same day accepted §2's choices as drafted, `DR-i` included,
before the package was written. The package was then written, and its blocking
checks run, before the signature (§0, *What writing the package showed*). Under
hard rule 2 of `CLAUDE.md` a model may draft a band and may not sign it.
**Nothing is scored and no record is written until Sergi has signed §0**, before
any figure named here exists, in a commit of its own, staged by name. Nothing
here costs a call, and §9 says why the gate binds anyway.

**This plan exists because the edit with no model trusts everything it was
told.**

- **That edit remembers its notices.** `PLAN_EDIT.md`'s edit repairs a list of
  rules at each reported error, and never undoes an earlier notice. On policies
  that stay as they are the memory is most of what it is worth (`ED-e` holds).
- **Its record leaves two cases open** where the memory could defend a mistake.
  *"A policy that changes. A memory of notices would hold old answers."* And a
  reviewer *"who misreads a rule would err the same way wherever it applies, and
  the memory would defend the mistake."*
- **`PLAN_SELFCHECK.md` gave the edit a second memory**, a log of the decisions
  nobody complained about, and left the same two cases open.
- The records are
  [`results_edit/FINDINGS_EDIT.md`](results_edit/FINDINGS_EDIT.md) and
  [`results_selfcheck/FINDINGS_SELFCHECK.md`](results_selfcheck/FINDINGS_SELFCHECK.md).

**This plan runs both cases**, on twenty new policies and with no model.
- **The policy changes.** Halfway through the arrivals one of its rules is left
  out, narrowed, widened, given another queue or moved. The edit starts from a
  damaged copy of the old policy, or from the old policy itself. Beside it stand
  the same edit without a memory, and two that forget.
- **The reviewer misreads a rule.** Wherever that rule decides, they name
  another queue, all through the run. Beside them stands a reviewer who errs at
  as many arrivals, scattered.

**What it would change.**
- **If the edit goes on gaining when the policy changes, and a right base ends
  better too** (`DR-a` and `DR-e` hold), a list can be left to it while its
  policy moves, given somebody who names the right queue. If only the first
  holds, it is worth having where much was wrong already, and a list that was
  right needs something else.
- **If forgetting pays** (`DR-c` or `DR-d` holds), a deployment's edit needs a
  way to forget, and `DR-d` says whether a plain window is enough. **If neither
  does**, the memory stays whole.
- **If the log of silence has to be emptied** (`DR-h` holds), the check that
  made the edit safer is what holds it back when the policy moves. **If a plain
  window does it** (`DR-i` holds), the free control for a policy that can move
  is the checked edit with a window. If not, a deployment has to say when its
  policy changed.
- **If errors that hold together cost less than scattered ones** (`DR-f` holds),
  the reviewers of `ED-f` and `SC-c` were of the harder kind, and a paid plan
  that wants one who errs should take that kind.

**None of the rows' figures exists.** No arm has run on any of the twenty new
policies. The drafter ran every arm on policies already spent, after fixing
every line and every row but `DR-i`. §0 gives what they showed.

---

## 0. Predictions — bands and refutation lines

Drafted, unsigned. One row is one event. **A band's edge is its own refutation
line**, so band and refutation partition the axis and nothing can fall between
them. **Every row names its statistic, its denominator and its surface here,
before any figure.**

**The words the rows use** are `PLAN_EDIT.md`'s, and its §3 defines them.
- **A policy** is a list of 29 rules, and the first rule that matches a ticket
  names its queue.
- **By traffic** means that each of the 134,400 combinations weighs its
  probability under `harness/domain.py`'s sampling distribution. A ticket left
  in conflict, or that no rule matches, counts as decided wrongly.
- **A run** is one start under one of `PLAN_CHANNEL.md`'s three draws: 2,000
  arrivals in order. **A notice** comes at every arrival the list leaves
  undecided, and at an arrival the reviewer calls wrong when that arrival's draw
  is below one half. It names the queue the reviewer believes.

And six of this plan's, which §3 makes exact.
- **A change** moves one rule of the policy at arrival 1,000: it is left out,
  narrowed, widened, given another queue or moved, and between 1/20 and 1/4 of
  the traffic gets another queue. Each policy has five changes, one of each
  kind. The reviewer knows the changed policy from that arrival on, and every
  list is scored against it.
- **The damaged base** is the old policy's list with six damages. **The right
  base** is the old policy's list.
- **The untouched base** is the list a run starts from, never edited.
  **`frozen`** is `told`'s list at arrival 1,000, never edited again.
- **An old answer** is a ticket reported before the change whose queue the
  change moves. It is counted on the untouched base.
- **A misreading** is a rule of the policy the reviewer reads with another
  queue, all through the run, over 1/100 to 1/20 of the traffic. The policy does
  not change. **Scattered errors** fall at as many arrivals, on tickets drawn at
  random, each with a queue drawn at random. Each policy has three of each.
- **A policy's value**, on a row that reads one arm less another, is the mean
  over its bases, each the median over the three draws, of what the first arm's
  final list decides right less what the second's does.

**The arms.** Each hears the same channel over the same arrivals.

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

| id | claim | statistic, with its denominator | band | refuted by |
|---|---|---|---|---|
| **DR-a** | **When the policy changes under a damaged base, the edit is worth keeping on.** | by traffic, the damaged bases: of the 300 runs (20 policies × 5 changes × 3 draws), those `told` ends above `frozen`, over 300 | **≥ 9/10** | **< 9/10** |
| **DR-b** | **The memory is still worth a point of traffic.** | by traffic, the damaged bases: the median over the 20 policies of `told` less `no_memory`, over each one's five changes | **≥ 0.01** | **< 0.01** |
| **DR-c** | **Old answers cost: emptying the memory at the change is worth a point.** | by traffic, the damaged bases: the median over the policies of `forgets` less `told`, over the changes whose median draw leaves an old answer | **≥ 0.01** | **< 0.01** |
| **DR-d** | **So is a plain window, which knows nothing of the change.** | the same, `window` less `told` | **≥ 0.01** | **< 0.01** |
| **DR-e** | **A list that was right ends better with the edit than left alone, when its policy changes.** | by traffic, the right bases: of the 300 runs, those `told` ends above the untouched base, over 300 | **≥ 9/10** | **< 9/10** |
| **DR-f** | **Errors that hold together cost the edit less than as many scattered ones.** | by traffic, the damaged bases, no change: the median over the 20 policies of `told` under the misreading less `told` under its scattered errors, over each one's three misreadings | **≥ 0.01** | **< 0.01** |
| **DR-g** | **Told by a reviewer who misreads a rule, it rarely leaves a base worse.** | the same runs under the misreading: of the 180 (20 policies × 3 misreadings × 3 draws), those `told` ends above the untouched base, over 180 | **≥ 9/10** | **< 9/10** |
| **DR-h** | **The log defends the old policy: emptying it at the change is worth a point.** | by traffic, the right bases: the median over the 20 policies of `checked_forgets` less `checked`, over each one's five changes | **≥ 0.01** | **< 0.01** |
| **DR-i** | **A plain window is worth a point to the checked edit too.** *Added after the rehearsal had been read.* | the same, `checked_window` less `checked` | **≥ 0.01** | **< 0.01** |
| **DR-j** | *Reported, not adjudicated.* **What reading the rows needs.** | §8's readings: every arm, start and surface; the kinds of change; where the harm and the repair lie; the arrivals routed right on the way; what a window costs when nothing changes; the check under the two reviewers; the rehearsal's bases | — | — |

**Signed by Sergi: Sergi Parpal (date: 2026-12-27)**

**One label, and it does not change a verdict.** A verdict is *thin* when
leaving out one policy, with all its bases and runs, would turn it.

**Ties.** A statistic on the line holds. In `DR-a`, `DR-e` and `DR-g` a run that
ends level counts against the claim.

**What a hold says and what a refutation says.**

- **`DR-a` and `DR-e` ask one question of two starts**: is the edit better kept
  on than stopped when the policy changes? On a right base `frozen` is the
  untouched base, because nothing is reported before the change.
- **`DR-a`** refuted says that a deployment would do better, too often, by
  stopping the edit at the change.
- **`DR-b`** holding does not say that the memory is harmless, but that it earns
  more than it costs.
- **`DR-c`** holding prices the old answers for somebody who knows when the
  policy changed. Refuted, they cost less than a point even there, or forgetting
  loses as much with the answers that still hold.
- **`DR-d`** is the one of the two that a deployment could use as it is.
- **`DR-e`** refuted says that a list that was right should not be left to the
  edit alone when its policy moves.
- **`DR-f`** compares two kinds of error and says nothing of what either costs
  (§6.7).
- **`DR-g`** refuted does not lay the harm on the misreading (§6.6).
- **`DR-h`** reads the log and nothing else. On a right base nothing is reported
  before the change, so the memory `checked_forgets` empties holds no notice,
  and all that goes is the silence.
- **`DR-i`** is to `DR-h` what `DR-d` is to `DR-c`: the arm that a deployment
  could use as it is.

**The rows lean on each other.** All read the same twenty policies. `DR-a` to
`DR-d` read the same 300 runs of `told`, `DR-f` and `DR-g` the same 180, and
`DR-h` and `DR-i` the same 300 of `checked`.

**Why the lines lie there.** `DR-a` to `DR-g` were written on 2026-12-24, in a
design note, before any arm had run under a change or a misreading, and `DR-h`
on 2026-12-27, before anybody had opened the rehearsal. The two lines are ones
Sergi has signed twice. Nine runs of ten is `ED-b`'s and `SC-a`'s, and one
arrival in a hundred is `ED-d`'s and `SC-d`'s, for the worth of a part. None has
moved. **`DR-i` was written with the rehearsal read** (§2.9). Its line is the
others', but the row was chosen by what its arm had done there.

**Who had the label**, as `CLAUDE.md` asks of a plan that sets a baseline.
- **The channel** reads the truth at every arrival to tell a wrong decision from
  a right one, and from arrival 1,000 on, the changed policy's. To hear half the
  errors, a deployment would review half of all decisions, with somebody who
  knows of the change at once.
- **Every arm** gets the reviewer's queue at each notice, and nothing else of
  the truth.
- **`forgets` and `checked_forgets` also know when the policy changed**, which
  no deployment would. They are told the arrival, and nothing of what changed.
  `window` and `checked_window` do not know it.
- **`checked` and its two variants know the coverage**, one half, and that every
  undecided ticket is referred.
- **How far the notices reach into what is scored.** The rows read all the
  traffic, the noticed tickets included. `table` earns what the noticed tickets
  are worth and no more, and `DR-j` gives it beside every arm.

**What the drafter had already seen, declared so that the signature is
auditable.**

- **The documents.** The two records this plan starts from, their plans,
  `PLAN_MODEL_EDIT.md`'s record, the entries of `IDEAS.md` and `STATUS.md` on
  the three threads, and the hidden policy's rules.
- **One reading of a policy that changes**, made in the review of 2026-12-16
  that led to `PLAN_EDIT.md`, and quoted in its §0. `PLAN_HANDED.md`'s seed
  stood in for the base, and one rule of the hidden policy got another queue at
  arrival 1,000. By traffic, over twelve runs, the edit ended at 0.874 with its
  memory and 0.809 without it, and the base left alone at 0.976. That is
  `DR-e`'s question, on one rule.
- **How this design came about.** It was fixed on 2026-12-24, in a design note,
  before any edit had run under a change. The session that wrote it launched the
  rehearsal and was cut off before reading it. The files stayed closed until
  2026-12-27. **What was added that day, before opening them:**
  - `checked` and its two variants, and `DR-h`, because `PLAN_SELFCHECK.md` had
    closed in between (§2.2). `DR-h` came with its arithmetic, given below.
  - **The statistic of the rows that read one arm less another.** The note did
    not say how a policy's runs make one value. The one taken is
    `PLAN_SELFCHECK.md`'s, the mean over the bases of the median over the draws.
    The note's reading script took the median over all of a policy's runs, and
    the table below gives both.
  - One stray line of the rehearsal had been seen by then, while checking that
    the file was whole: how `table` ended on policy 0, with one rule left out,
    in draw r2.
- **The rehearsal**: every arm, on `PLAN_EDIT.md`'s twenty policies, each with
  its base of six damages, five changes and three misreadings of its own, drawn
  as §3 says. Every row but `DR-i`, and every line, had been written before it
  was read, and none has moved since. **By traffic**, what the final list
  decides right, median over the runs with its quartiles, and the runs that end
  above. A policy that changes:

  | arm | damaged base: right at the end | above the untouched base | above `frozen` | right base: right at the end | above the untouched base |
  |---|---|---|---|---|---|
  | untouched | 0.759 [0.646, 0.844] | — | 132 of 300 | 0.908 [0.866, 0.935] | — |
  | `frozen` | 0.785 [0.736, 0.843] | 168 of 300 | — | the untouched base | — |
  | `told` | 0.897 [0.867, 0.919] | 277 of 300 | 292 of 300 | 0.966 [0.911, 0.998] | 239 of 300 |
  | `no_memory` | 0.703 [0.574, 0.824] | 117 of 300 | 95 of 300 | 0.964 [0.855, 0.999] | 206 of 300 |
  | `forgets` | 0.895 [0.850, 0.929] | 270 of 300 | 282 of 300 | 0.966 [0.911, 0.998] | 239 of 300 |
  | `window` | 0.871 [0.832, 0.910] | 244 of 300 | 268 of 300 | 0.956 [0.880, 0.998] | 208 of 300 |
  | `checked` | 0.910 [0.884, 0.928] | 294 of 300 | 299 of 300 | 0.950 [0.927, 0.963] | 300 of 300 |
  | `checked_forgets` | 0.936 [0.915, 0.957] | 289 of 300 | 298 of 300 | 0.983 [0.962, 0.998] | 287 of 300 |
  | `checked_window` | 0.938 [0.917, 0.955] | 292 of 300 | 300 of 300 | 0.980 [0.971, 0.988] | 300 of 300 |
  | `table` | 0.780 [0.696, 0.860] | 300 of 300 | 159 of 300 | 0.916 [0.879, 0.940] | 300 of 300 |

  - **Kept on, the edit gained, and without a memory it lost.** From the damaged
    base `told` ended above `frozen` in all but 8 of 300 runs. The median run
    gained 0.104, and those 8 lost 0.022 in the median. `no_memory` ended below
    `frozen` in 205.
  - **Forgetting the notices paid little, and only where an answer was old.**
    There `forgets` was worth +0.0044 over `told`, and in the other changes
    −0.0066. The window lost in both.
  - **A list that was right ended worse in 61 of 300 runs**, by 0.057 in the
    median and 0.216 at most. Where the changed rule had been given another
    queue, `told` ended above in 34 runs of 60.
  - **The checked edit never left a right base worse, and learned the change
    late.** It ended 0.0084 below `told` there in the median policy, and
    emptying its log at the change took it from 0.950 to 0.983, at the price of
    13 runs that ended below their base. The window, which does not know of the
    change, took it to 0.980, and left no right base worse.
- **The two reviewers**, on the damaged bases with a policy that does not
  change, and beside them one who never errs:

  | arm | misreads a rule: right at the end | above the untouched base | scattered errors: right at the end | above | never errs: right at the end | above |
  |---|---|---|---|---|---|---|
  | `told` | 0.903 [0.873, 0.933] | 108 of 180 | 0.840 [0.805, 0.878] | 92 of 180 | 0.932 [0.894, 0.957] | 43 of 60 |
  | `no_memory` | 0.664 [0.535, 0.818] | 45 of 180 | 0.535 [0.427, 0.675] | 26 of 180 | — | — |
  | `window` | — | — | — | — | 0.871 [0.832, 0.924] | 32 of 60 |
  | `checked` | 0.937 [0.916, 0.953] | 145 of 180 | 0.917 [0.888, 0.943] | 125 of 180 | 0.963 [0.947, 0.974] | 57 of 60 |
  | `checked_window` | — | — | — | — | 0.959 [0.942, 0.973] | 53 of 60 |
  | `table` | 0.876 [0.757, 0.919] | 152 of 180 | 0.877 [0.758, 0.918] | 160 of 180 | 0.882 [0.759, 0.923] | 60 of 60 |

  - **When nothing changes a window costs `told` 0.0347 and the checked edit
    0.0053**, in the median policy.
  - The edit's shortfall under the reviewer who misreads is not all theirs:
    under one who never errs it ended above in 43 of the same bases' 60 runs.
- **What moved after the rehearsal had been read: no row and no line.** One row
  was added, `DR-i` (§2.9), and the readings of `DR-j` gained what a window
  costs when nothing changes.
- **The loop that ran the arms is the drafter's.** On spent policies it gave the
  same lists and the same served arrivals as `edit/editor.py` and
  `selfcheck/check.py` wherever those can run, and as the script of 2026-12-24
  in the arms both have.
- **The twenty new policies, without any arm.** The drafter drew them, their
  bases, changes and misreadings, and counted §1's figures, which read each
  policy's truth. No arm has run on any of them.
- **The code**: `edit/`, `selfcheck/`, `model_edit/material.py`,
  `channel/plan.py` and `reuse/plan.py`'s gate.
- **What writing the package showed, on 2026-12-27.** No arm has run on any of
  the twenty new policies. **No row, line, weight, arm or expectation moved.**
  - The package was written anew, and `DR-g1` to `DR-g3` passed. It played the
    rehearsal whole, and gave §7's digest of its 6,540 runs. The figures of the
    three tables of §0 that it measures were compared as printed, 86 of them,
    and none differs.
  - **The stage was tried end to end on two policies already spent**,
    `PLAN_EDIT.md`'s 3 and 8, in place of the twenty, and its file is no record
    of the plan. It printed the rows over those two, a part of the rehearsal:
    `DR-a` 30 of 30, `DR-b` +0.2472, `DR-c` −0.0017, `DR-d` −0.0384, `DR-e` 26
    of 30, `DR-f` +0.0543, `DR-g` 3 of 18, `DR-h` +0.0315 and `DR-i` +0.0403.
  - **One reading of `DR-j` was worded so that it has one value** (§8): how much
    traffic a change moves is read in two halves.
  - §7 says what else its checks hold, and §1 the times measured.

**What the drafter expects, written down so the scoreboard can score it.**
**`DR-a`, `DR-b`, `DR-f`, `DR-h` and `DR-i` hold; `DR-c`, `DR-d`, `DR-e` and
`DR-g` are refuted.** **The bet is `DR-c`'s refutation**, the one verdict the
rehearsal leaves open.
- **Before opening the rehearsal** the drafter had written the same down for
  `DR-b` to `DR-h`, and for `DR-a` the opposite: refuted by little. The edit had
  ended below its base in 17 runs of 60 under a fixed policy, and the drafter
  took that for a sign of what it would do under a change.
- **`DR-h`'s arithmetic, written before its arm had run.** Take a region that a
  share `r` of the arrivals crosses. When the change comes, the log holds about
  `1000r` silent passes there, all served by the old policy. After `x` more
  arrivals it holds `xr/2` notices and `xr/2` more silent passes. The check lets
  the right edit through once `1000r + xr/2 <= 3xr/2`, which is `x >= 1000`: all
  that is left of the run.

**The arithmetic.** The drafter drew twenty policies with replacement from the
rehearsal's twenty, 4,000 times, and read the rows.

| row | in the rehearsal | by the note's statistic | line | share of the draws where it holds | middle nine tenths of the draws |
|---|---|---|---|---|---|
| `DR-a` | 292 of 300, 0.9733 | the same | ≥ 0.90 | 1.00 | 0.953 to 0.990 |
| `DR-b` | +0.1990 | +0.2153 | ≥ 0.01 | 1.00 | +0.167 to +0.266 |
| `DR-c` | +0.0044 | +0.0080 | ≥ 0.01 | 0.14 | −0.001 to +0.017 |
| `DR-d` | −0.0089 | −0.0124 | ≥ 0.01 | 0.00 | −0.024 to −0.002 |
| `DR-e` | 239 of 300, 0.7967 | the same | ≥ 0.90 | 0.00 | 0.743 to 0.847 |
| `DR-f` | +0.0616 | +0.0633 | ≥ 0.01 | 1.00 | +0.056 to +0.070 |
| `DR-g` | 108 of 180, 0.6000 | the same | ≥ 0.90 | 0.00 | 0.439 to 0.756 |
| `DR-h` | +0.0316 | +0.0339 | ≥ 0.01 | 1.00 | +0.026 to +0.035 |
| `DR-i` | +0.0325 | +0.0304 | ≥ 0.01 | 1.00 | +0.030 to +0.039 |

- **The two statistics give the same nine verdicts** there, and no verdict turns
  when one policy is left out.
- **This is one family.** The rehearsal's policies and the stage's are draws of
  the same generator. A hold says that the reading generalises to new draws, not
  that the drafter foresaw it. The lines were not set
  on the rehearsal, and one row, `DR-i`, was.
- **The drafter's record argues against comfort.** On `STATUS.md`'s scoreboard,
  98 of 265 adjudicated rows were refuted.

---

## 1. What is being bought, and what is already paid for

**Nothing is bought.** Zero API calls. No loop runs and no model is asked.

**The material: twenty new policies**, each with a damaged base, five changes
and three misreadings, counted without running any arm. All of it is by traffic,
but the arrivals and the answers.

| the changed rule is | ways it could be, least · median | traffic the change moves, quartiles | what the damaged base gets wrong after it, quartiles | arrivals after it whose queue it moves, least · median · most | old answers, median policy · most | changes `DR-c` reads, of 20 |
|---|---|---|---|---|---|---|
| left out | 2 · 5 | 0.0712 · 0.0917 · 0.1180 | 0.1588 · 0.2159 · 0.2719 | 46 · 98 · 156 | 1 · 83 | 11 |
| narrowed | 38 · 69 | 0.0620 · 0.0835 · 0.1259 | 0.1338 · 0.1658 · 0.2368 | 53 · 87.5 · 188 | 0 · 59 | 9 |
| widened | 7 · 22 | 0.0699 · 0.0841 · 0.1140 | 0.1567 · 0.1908 · 0.2876 | 48 · 93 · 202 | 3 · 79 | 12 |
| another queue | 7 · 35 | 0.0814 · 0.1179 · 0.1543 | 0.1654 · 0.2382 · 0.3587 | 52 · 118 · 262 | 0 · 93 | 6 |
| moved | 45 · 116.5 | 0.0614 · 0.1033 · 0.1525 | 0.1802 · 0.2286 · 0.3077 | 42 · 97.5 · 234 | 0.5 · 46 | 10 |
| **all 100** | 2 · 35 | 0.0696 · 0.0975 · 0.1298 | 0.1596 · 0.2070 · 0.3000 | 42 · 97.5 · 262 | 0 · 93 | 48 of 100 |

- **The damaged bases**, before any change, get 0.0643, 0.1176 and 0.2101 of the
  traffic wrong by quartiles, 0.0270 at least and 0.5242 at most. In 8 of the
  100 the change brings the policy closer to the base.
- **Every policy has every change.** The fewest ways are two, for a rule left
  out.
- **Old answers are few.** In 52 of the 100 changes the median draw leaves none.
  In the other 48, which `DR-c` and `DR-d` read, it leaves 15 in the median.
  They belong to 18 of the 20 policies: policies 4 and 6 have none.
- **The sixty misreadings** move 0.0141, 0.0252 and 0.0353 of the traffic by
  quartiles, and name another queue at 30, 47 and 66.75 of the 2,000 arrivals,
  13 at least and 107 at most. Each one's scattered errors fall at exactly as
  many.
- **Every policy is decided exactly by its own list**, and none is one of
  `PLAN_EDIT.md`'s twenty, of `PLAN_MODEL_EDIT.md`'s twenty, of
  `PLAN_SELFCHECK.md`'s twenty or the hidden one.

**The cost.** Zero calls, and a machine's time. The stage has 6,540 runs: eight
arms on 600 starts under a change, four on 360 under the two reviewers, and five
on 60 with neither. The rehearsal has as many. **Measured with the package
written, on 2026-12-27**, on a machine shared with other work: the rehearsal's
runs took 14,045 seconds of one processor, and 654 of them, played as the stage
plays them, 89 seconds on 13 processes. The dry run, which plays a third of the
rehearsal beside the suite, took 9.9 minutes. The stage does that, then the rest
of the rehearsal and its own runs, so it is about 35 minutes, and longer where
the machine is busy. It outlives a background command of the agent's harness, so
it is to be launched detached from it.

---

## 2. The choices that have to be made at signature time

Ten, and none moves a band. **Signing §0 adopts the drafter's choice in each
unless the signature line says otherwise.**

### 2.1 Two questions in one plan — the drafter recommends it

- A policy that changes and a reviewer who misreads a rule both ask what the
  memory does with answers that are wrong **together**, in one region. The
  material, the arms and the statistics are the same.
- **They could be two plans.** Each would then draw its own twenty policies, and
  the second would be drafted by someone who had read the first.

### 2.2 `PLAN_SELFCHECK.md`'s check beside the edit — the drafter recommends it

- `DR-a` to `DR-g` were fixed on 2026-12-24, before that plan was drafted. It
  has closed since, and its `checked` is now the arm that a free control uses.
- Its log keeps what the old policy let pass in silence, which its own §11 left
  open: *"A log of silent passes would then hold old answers too."* `DR-h` reads
  that alone, on a base where nothing else can be forgotten (§0).
- **Two others were considered and dropped**: replacing `told` by `checked` in
  every row, which would move rows fixed before anything ran; and leaving the
  check out, which would answer for an edit the tree has already improved.

### 2.3 Twenty new policies — the drafter recommends it

- The sixty the tree has used are spent for this edit. The rehearsal used
  `PLAN_EDIT.md`'s twenty.
- The new ones are drawn as those were, from seeds of their own.

### 2.4 One rule, all at once, in the middle of the run — the drafter recommends it

- It is the plainest change, and leaves as many arrivals after it as before.
- **It moves from 1/20 to 1/4 of the traffic.** Below that, few arrivals would
  bring the news. Above it, the policy would be another.
- **Its five kinds are the five ways a list can differ from another by one
  rule**, and each counts the same.

### 2.5 Two starts — the drafter recommends it

- **A damaged base** has a memory full of notices when the change comes, so it
  is where old answers can cost.
- **A right base** has no notice before the change. It asks whether a list that
  was right can be left to an edit when the policy moves, and it isolates the
  log.

### 2.6 `DR-c` and `DR-d` read only the changes with an old answer — the drafter recommends it

- In half of them the median draw leaves none (§1), and forgetting could then
  only lose. The count reads no arm.
- `DR-j` gives both rows over all 100 changes, and over those left out.

### 2.7 The window is a quarter of the run — the drafter recommends it

- 500 arrivals, fixed on 2026-12-24 without looking at another. A deployment
  that does not know when its policy changed could use it.

### 2.8 `DR-g` kept, though the drafter expects it refuted — the drafter recommends it

- It is the line `PLAN_EDIT.md` and `PLAN_SELFCHECK.md` set, better than the
  untouched base in nine runs of ten, asked of the edit under one more kind of
  error. §6.6 says what its refutation cannot say.
- **Dropping it now would drop a row because the rehearsal refuted it.**

### 2.9 `DR-i`, added after the rehearsal had been read — the drafter recommends it

- The rehearsal's best arm for a deployment was one that no row read:
  `checked_window`, which does not know when the policy changed (§0).
- **Without a row the stage would only report it**, and the twenty policies
  would be spent for it. `PLAN_SELFCHECK.md` was left so with its stricter
  check: *"No row banded it, so it is a lead and no result."*
- **Its hold will say that the reading carries to new policies, and not that the
  drafter foresaw it.** The scoreboard should say so beside the thread, as it
  does of others whose rows were set on seen material.
- **Striking it leaves the rest as it stands.** The arm would stay in `DR-j`.

### 2.10 The thread's name and letters

`PLAN_DRIFT.md`, rows `DR-a` to `DR-j`, package `drift/`, record
`results_drift/`. `DR` names no thread. The naming is Sergi's to overrule.

---

## 3. The changes, the misreadings, the arms and what is scored, exactly

**What is `PLAN_EDIT.md`'s stays as its §3 writes it, and is not written again
here**: what a list decides, how a policy is drawn, the five kinds of damage and
their options, the channel, the edit, `no_memory`, `table` and the traffic
weight. The check is `PLAN_SELFCHECK.md` §3's. New here are the change, the
misreading, the scattered errors and the forgetting, and the seeds:

```
policy i, i in 0 .. 19:           f"PLAN_DRIFT/policy/{i}"
its base with six damages:        f"PLAN_DRIFT/damage/{i}/6"
its change of a kind:             f"PLAN_DRIFT/change/{i}/{kind}"
its three misreadings:            f"PLAN_DRIFT/misread/{i}"
the scattered errors, n in 0..2:  f"PLAN_DRIFT/scatter/{i}/{n}"
```

On the rehearsal's policies, which are `PLAN_EDIT.md`'s, the policy and the base
keep that plan's seeds, and the last three are this plan's.

**The arrivals are counted from 0**, so the change comes before the 1,001st.

**A policy's change of a kind.**

```
ways = []
for each rule r of the policy's list, in order, but the last:
    for each option of the kind for r, in PLAN_EDIT.md §3's order:
        L = the list with r replaced by the option, or left out
        keep (r, L) if L decides every point, and decides otherwise than the
            policy a share of the traffic from 1/20 to 1/4, both ends included
the change = random.Random(seed).choice(ways)
```

- **The last rule is left alone** because it is the family's catch-all.
- **The draw is over the ways and not over the rules**, so a rule that can be
  changed in many ways is changed more often.
- **From arrival 1,000 on**, the channel compares the list with the changed
  policy, and the reviewer names its queues. Every final list, and every list
  read at the change, is scored against the changed policy.

**A misreading.** `ways` is built the same way from the kind *another queue*,
with the share from 1/100 to 1/20, and `random.Random(seed).sample(ways, 3)`
draws a policy's three. The reviewer believes that list from the first arrival
to the last. The policy does not change, and the final list is scored against
it.

**The scattered errors**, beside the `n`-th misreading. `W` is how many arrivals
that misreading names another queue for.

```
rng = random.Random(seed);  got = 0
tickets = the distinct tickets, by first arrival;  rng.shuffle(tickets)
for t in tickets, while got < W:
    if t's arrivals would take got past W:  go on to the next
    the reviewer believes, at t, rng.choice(the other queues, in ACTIONS' order)
    got += t's arrivals
```

**The two starts.** `six` is the policy's list with six damages, and `right` is
the policy's own list. A misreading and its scattered errors start from `six`.

**The memory** is what `PLAN_EDIT.md`'s edit remembers: each noticed ticket with
the queue it was named. **The log** is `PLAN_SELFCHECK.md`'s: the silent passes,
and the notices.
- **Here a ticket may bring a second notice**, once its queue has changed. The
  last one stands for the ticket in the memory and in the log, and the first is
  dropped. In those two plans no ticket could bring two.
- **A ticket that has a row of its own is decided by it.** No edit can win
  there, since the row lies inside every rule that holds the ticket. A new
  notice at it puts a new row above the old one.

**Forgetting drops what was heard, and never what was done.** The rules already
edited and the rows already placed stay in the list.
- **`forgets` and `checked_forgets`** empty the memory, and the second the log
  too, when arrival 1,000 comes and before it is decided.
- **`window` and `checked_window`** drop, when arrival `j` comes, whatever was
  heard at arrival `j - 500` or before.

**`frozen`** is the list `told` has when arrival 1,000 comes, left alone from
there. On `right` it is the policy as it was, since no notice can come before
the change.

**An old answer** is a distinct ticket among the first 1,000 arrivals that the
untouched base decides otherwise than the policy, that the draw would report,
and whose queue the change moves. It is counted on the untouched base, and no
arm runs. An undecided ticket counts only if the draw would report it. Counting
all of those, which the channel always reports, reads the same 48 changes.

**What a row's difference is.** For two arms, a base's value is the median over
its three draws of what the first arm's final list decides right less what the
second's does, by traffic. **A policy's value** is the mean over its bases:
- on `DR-b`, `DR-h` and `DR-i`, its five changes;
- on `DR-c` and `DR-d`, those of its five changes whose median over the three
  draws is at least one old answer; a policy with none has no value, and is not
  counted;
- on `DR-f`, its three misreadings, each less its own scattered errors.

The row reads the median over the policies that have a value.

---

## 4. The reference figures, with the record that owns each

Nothing here is produced by this plan. All of it is **by traffic**, on policies
that do not change and with six damages, and no row compares its figures with
these.

| figure | `PLAN_EDIT.md`'s twenty | `PLAN_SELFCHECK.md`'s twenty |
|---|---|---|
| `told`: runs above the untouched base | 43 of 60 | 53 of 60 |
| `told`: gap closed, median base | 0.450 | 0.481 |
| `told` less `no_memory`, median policy (`ED-e`) | +0.2055 | — |
| `checked`: runs above the untouched base | — | 60 of 60 |
| `checked`: gap closed, median base | — | 0.676 |
| `told`, a reviewer who errs at one ticket in 100: runs above | 34 of 60 | 32 of 60 |

The first column is
[`results_edit/FINDINGS_EDIT.md`](results_edit/FINDINGS_EDIT.md)'s, and the
second
[`results_selfcheck/FINDINGS_SELFCHECK.md`](results_selfcheck/FINDINGS_SELFCHECK.md)'s.

---

## 5. Non-negotiable rules

`CLAUDE.md`'s own numbering, so that cross-references point at the right rule.

1. **Do not modify the frozen specification.** Nothing here touches it.
2. **Do not fill in or edit `PREDICTION.md`, and do not sign this plan.** A
   signed plan travels alone, staged by name, in its own commit.
3. **Do not parallelise the loop.** Nothing here runs it. Runs of this stage are
   independent and may go side by side; within a run the arrivals are strictly
   in order.
4. **Seed 17, no regeneration, and every record this plan reads is read-only.**
   The arrivals are the frozen corpus's. Their labels come from each policy, in
   memory, and are written nowhere as a corpus.
5. **Do not adjust a prompt or a schema.** Nothing here touches either.
6. **If the numbers come out badly, report them.**
7. **No API key is needed**, and none is loaded.

And this plan's own, lettered:

A. **`edit/` and `selfcheck/` are called and not edited**, and so are
   `model_edit/material.py`'s `drawn` and `damaged`, `channel/`, `manual/`,
   `sensitivity/`, `rung2/` and `reuse/`. Neither of the first two can forget or
   hear a second notice at a ticket, so the loop is written anew here, and
   `DR-g2` holds it to theirs where the policy does not change.
B. **Nothing outside `results_drift/` is written.**
C. **Every new record carries `_env`**, and every figure-producing command runs
   with `PYTHONHASHSEED=0` set explicitly.
D. **The constants of §9 are pinned by tests**, so that moving one after a
   figure exists is visible in a diff.
E. **No module of this plan imports the oracle**, and the list of modules
   allowed to see it does not grow.
F. **Neither the edit nor the check is fitted.** Once any arm has run on one of
   the twenty policies, a change to either closes this thread as it stands. So
   does a change to the window.
G. **The editing code never sees the truth, nor the traffic weights, nor that
   the policy changed.** It is handed the arrivals, what the reviewer says and
   whether a notice came. `forgets` and `checked_forgets` are also told when to
   forget, and nothing of what changed.
H. **The dry run runs no arm on any of the twenty policies**, and prints nothing
   of them but §1's counts.

---

## 6. Known traps

**6.1 — `forgets` knows when the policy changed, and no deployment would.** It
is the best case of forgetting. `window` knows nothing of the change. So
`DR-c` holding would not say that a deployment can have what it reads, and
`DR-d` says that. `DR-h` and `DR-i` stand the same way.

**6.2 — Half of the changes leave no old answer to forget** (§1). The memory
holds noticed tickets, few of them lie where the policy changes, and a change
anywhere else leaves it right. Read over all 100 bases, `DR-c` and `DR-d` would
mostly read nothing, so they read the bases that have one.

**6.3 — Forgetting does not undo.** An old edit and an old row stay in the list,
and only a new notice puts them right. A row answers for one ticket alone. So an
arm that forgets everything still carries the old policy where nobody complains
again.

**6.4 — The change and the damages are drawn from the same kinds, on the same
list.** The change can fall on a rule the base has damaged, and can even move
the policy towards the base. Each base's gap after the change is counted in §1.

**6.5 — Half of the run is left after the change.** An arm has 1,000 arrivals to
learn it, and the channel reports half of what it gets wrong. What a longer run
would do is not read.

**6.6 — `DR-g` asks of a reviewer who misreads what the edit missed under one
who never errs.** With six damages and a fixed policy `told` ended above its
base in 43 of 60 runs of `PLAN_EDIT.md`'s stage. So a refuted `DR-g` does not
lay the harm on the misreading, and `DR-j` gives beside it the same bases under
a reviewer who never errs.

**6.7 — `DR-f` reads which errors cost more, and not what either costs.** Both
reviewers name another queue at the same number of arrivals. The misreading's
lie in one region of the space and name one queue. The scattered ones lie
anywhere and name any queue.

**6.8 — A misreading is drawn small, and a change large.** A change moves from
1/20 to 1/4 of the traffic, and a misreading from 1/100 to 1/20. So nothing here
compares what the one costs with what the other does.

**6.9 — One hand wrote the edit, the check, the damages, the changes and the
misreadings**, and had read the edit's and the check's failures on other
policies. The rows read twenty on which nothing has run.

**6.10 — The family is the hidden policy's neighbourhood**, as `PLAN_EDIT.md`
§6.1 says: its attributes, its conditions, its layers and its ρ.

**6.11 — The runs are not independent.** All share the same 2,000 tickets and
the same three draws. In the rehearsal 15 of the 20 policies gave `DR-g` all of
their nine runs or none, so that row reads policies more than runs. The thin
label drops a policy, never a run.

**6.12 — Figures never chain across surfaces.** A share of traffic is not one of
the space or of the arrivals.

---

## 7. Blocking checks, before any record is written

All are free, all run by `--dry-run`, and **any failure stops the plan before a
figure exists**.

- **DR-g1 — The material is the one counted here.**
  - The suite is green.
  - The twenty policies and what is drawn from them, by policy, give these
    digests, taken as `PLAN_EDIT.md` §7 takes its own:

    | what | sha256 |
    |---|---|
    | policies 0 to 19 | `646238721fc66fcd94a5ebbde4a413d65b9d98761b7a133f38840594eebb2d88` |
    | their bases with six damages | `9bcb7689f37b6e16093240862719c1e926e0192dc6f6814816e81c851acacbc4` |
    | the 100 changes, `[i, kind, rule's name, the changed list]`, by kind in `KINDS`' order | `e37950622d5e6ad5d9cc532910cd2bf78a75cf628f2b32f5795c13b8fcee1df3` |
    | the 60 misreadings, `[i, n, rule's name, the list as misread]` | `cbfdf6a591909762564f8710063157f7ea449029fc47a7e0042ab20a265a52f1` |
    | the 60 reviewers with scattered errors, `[i, n, [the queue believed at each arrival]]` | `a1bd000315eb30aa2716aed457189fc64eb000320d6cad42c210e40535a8e0ab` |

  - No policy is one of `PLAN_EDIT.md`'s, of `PLAN_MODEL_EDIT.md`'s or of
    `PLAN_SELFCHECK.md`'s.
  - Every policy is decided exactly by its own list, every damaged base loses at
    least 1/100 of the traffic, every changed list decides every point, and
    §1's counts come back.
- **DR-g2 — The arms are the ones the drafter ran.** The package is written
  anew, and held to the closed ones and to the drafter's by what it decides.
  - **Where nothing changes and nothing is forgotten**, `told` and `no_memory`
    leave the same list, rule by rule, and serve every arrival the same, as
    `edit/editor.py`'s, and `checked` as `selfcheck/check.py`'s, with as many
    placements refused. On `PLAN_EDIT.md`'s bases 0 to 4 with six damages, each
    in one draw. `table` is held to `edit/editor.py`'s there too, by what it
    serves and what its final list decides.
  - **On the rehearsal's runs of draw r1** the final lists give the digest
    `b9fdf3f487848e13af03a511bddc8310d8de7b6ad5da1ff8d4fc5784034b8869`.
    The stage gives the whole rehearsal's before it plays a new policy:
    `27a8a378492f4c3616ddb7dd86512517456ba7f364d6b93f00bae08ce3f2154a`.
    Each is of the rows `[what, i, start, change or number, k, arm, the traffic
    decided right at the end to twelve decimals, the notices]`, sorted by each
    row's JSON: 2,180 rows, and 6,540.
  - **The log forgets what it should.** Over one run of `checked_window` and one
    of `checked_forgets`, the counts it keeps are those of a plain list of what
    was heard, after each hundredth arrival, on the list the run has and on the
    one it started from: 80 readings.
- **DR-g3 — What must hold does, and the edit reads no truth.** On every run of
  the rehearsal's draw r1, policy 0's among them, run whole: 2,180 runs at
  260,204 notices. The stage asks the same of every run it plays.
  - every final list, installed in a fresh rung 2 engine, decides every point as
    the stage read it;
  - in `told`, `forgets`, `checked` and `checked_forgets`, every ticket noticed
    since the memory was last emptied ends decided as its last notice says; in
    `window` and `checked_window`, every ticket noticed in the last 500
    arrivals; in `table`, every one;
  - on the right base no notice comes before the change, and `forgets` ends as
    `told` does;
  - the module that holds the loop names no truth and no weight, in a name or in
    a string literal, as `ED-g3` reads `edit/editor.py`.
- **DR-g4 — The signature**, §9.

---

## 8. The stage — scoring (free)

**Deliverable.** `drift/score.py` → `results_drift/score.json`, and
`results_drift/FINDINGS_DRIFT.md`, which owns every figure.

**What it does.** `DR-g1` to `DR-g4` run first, in that order, and all block.
Then:
1. **the rehearsal's runs again**, whole. No arm runs on a new policy before
   their digest has come back;
2. **the stage**:
   - the eight arms on each policy's five changes, from `six` and from `right`,
     under the three draws;
   - `told`, `no_memory`, `checked` and `table` under the reviewer who misreads
     and under the scattered errors;
   - `told`, `window`, `checked`, `checked_window` and `table` from `six` with a
     fixed policy and a reviewer who never errs;
3. `DR-a` to `DR-i`, each with its label.

**What stops it.** A final list that a fresh rung 2 engine decides otherwise, or
a run that breaks what `DR-g3` asks, is an instrument failure and not a row.

**What the record keeps.** For each start, change and misreading, §1's counts
and what the untouched base decides right. For each run, on a line of its own,
by traffic and over the space:
- what the final list decides right, and what the list at arrival 1,000 did;
- what it repaired and what it broke, and the part of each that lies where the
  policy changed or was misread;
- the notices, the edits and the rows, before the change and after it, and what
  the check refused;
- the arrivals routed right, before the change and after it.

Shares that a row reads are kept as exact fractions, with their decimals beside
them.

**DR-j, reported:**

- **Every arm from every start, on both surfaces**: what the final list decides
  right, with its quartiles, and the runs above, level with and below the
  untouched base, and `frozen`.
- **By kind of change**, for every arm, and by how much traffic it moves: the
  changes up to the median one, and those above it.
- **Where the harm and the repair lie**: where the policy changed, and
  elsewhere.
- **The arrivals routed right after the change.** A final list says where a run
  ends, and this what it cost on the way.
- **`DR-b` on `right`, `DR-h` and `DR-i` on `six`, and `DR-c` and `DR-d` over
  all 100 changes and over those they leave out.**
- **`checked` under the reviewer who misreads and under the scattered errors**,
  with `DR-f` and `DR-g` read of it.
- **What a window costs when nothing changes**, by the two arms that have one.
- **The misreading against a reviewer who never errs**, on the same bases.
- **Each contrast by the median over all of a policy's runs**, the other
  statistic §0 names.
- **The rehearsal's bases**, as this package measures them, so that §0's figures
  have an owner.

---

## 9. The gate, and where the code lives

**Every module of this plan that writes a record refuses while §0 is unsigned**,
before it measures, builds or writes anything. What the gate protects is not
money but the order of events ([`PLAN_SENSITIVITY.md`](PLAN_SENSITIVITY.md) §8).
- **How it counts.** The gate reads `PLAN_DRIFT.md` and no other plan. Every
  line starting `**Signed by Sergi:` must be filled in, and there must be at
  least one. The counting is `reuse/plan.py`'s, called with this plan's path.
- **No flag skips the gate.** `--dry-run` runs `DR-g1` to `DR-g3` and writes
  nothing.

**Constants fixed here, before any figure exists, not to be tuned afterwards and
pinned by tests:**

- **The material**: `POLICIES = 20`, the seeds' strings of §3, `READINGS = 3`,
  and `PLAN_EDIT.md`'s ρ, kinds, steps and least gap, imported.
- **The change**: `CHANGE = 1000`, `CHANGED = (1/20, 1/4)` and `MISREAD =
  (1/100, 1/20)`.
- **The forgetting**: `WINDOW = 500`.
- **The channel**: its three draws and `COVERAGE = 1/2`, read from
  `channel/plan.py`.
- **The check**: `PLAN_SELFCHECK.md`'s weights, 3 and 1, read from
  `selfcheck/plan.py`.
- **The arms, in this order**: `told`, `no_memory`, `forgets`, `window`,
  `checked`, `checked_forgets`, `checked_window` and `table`.
- **The lines**: `DR_A = DR_E = DR_G = 9/10`, `DR_B = DR_C = DR_D = DR_F = DR_H
  = DR_I = 1/100`.
- **The digests** of §7, and §1's counts.

**The layout**, to be built before signature so that the checks can run first.
The naming is Sergi's to overrule:

```
drift/__init__.py
drift/plan.py        the gate and the constants of this section
drift/loop.py        the edit and the check, able to forget; names no truth
drift/material.py    the policies, bases, changes, reviewers and digests
drift/runs.py        an arm played from a start, and what must hold of it
drift/gates.py       DR-g1 to DR-g4
drift/score.py       the stage: DR-a to DR-i, the readings of DR-j
tests/test_drift.py
results_drift/score.json
results_drift/FINDINGS_DRIFT.md
```

**The plumbing, in the same commit as the modules**: `drift` joins `CODE_ROOTS`
in `harness/provenance.py` and the roots the oracle scan walks in
`tests/test_oracle_separation.py`; the README gains the writer's row, the dry
run, and the lines of its tree and its table of tests. **The standard library
only.**

---

## 10. Definition of done

- [ ] `results_drift/score.json` with `_env`, produced with `PYTHONHASHSEED=0`
      and `code_dirty` false. Sergi's sandbox leaves placeholder files untracked
      in the root, which set `git_dirty`.
- [ ] `DR-g1` to `DR-g4` passed before any record was written.
- [ ] The plumbing of §9, and tests pinning its constants; the whole suite green
      on 3.10 and 3.12.
- [ ] Every figure in prose names its surface: traffic, space or arrivals.
- [ ] `results_drift/FINDINGS_DRIFT.md` owns every figure, the rehearsal's
      included.
- [ ] `STATUS.md`: the scoreboard gains the `DR` thread, nine adjudicated rows
      and one reported, says that `DR-i` was set on the rehearsal, and *What
      this does not show* gains its limits. `tests/test_prose_tables.py` gains
      its record in `THREADS` and its FINDINGS in `TABLES`.
- [ ] `IDEAS.md`: what this opens, with the file's opening and status date, and
      *A reviewer who errs by region* and *A policy that changes* struck as
      answered.
- [ ] This plan indexed in `README.md` and `CLAUDE.md` once it is signed and
      operative, and not before.
- [ ] Code, record and this plan in separate commits; the plan and its signature
      alone in theirs.

---

## 11. What this plan cannot settle, declared before it runs

1. **What a model would do.** `PLAN_MODEL_EDIT.md`'s model saw the tickets of
   earlier notices, and its check kept a change only if it wronged none that was
   right. An old answer would then refuse the right change. That costs calls,
   and needs its own plan.
2. **A policy that moves under a manual.** Here no text says what the policy is.
   `IDEAS.md`'s *Drift under a manual that lags* asks what a loop does when its
   prompt keeps the old one, and is still open.
3. **More than one change, a small one or a gradual one.** This one is a single
   rule, all at once, in the middle of the run.
4. **A reviewer who learns of the change late.** Here they name the new policy's
   queue from the first arrival after it.
5. **How to notice that a policy has changed.** No arm tries. `window` forgets
   whether or not anything changed. What that costs when nothing changes is
   reported, and no row reads it.
6. **Another window.** 500 is a quarter of the run, and was not chosen by
   looking. No row reads another.
7. **Bases a model compiles or a loop grows**, other shapes and other domains
   (§6.10).
8. **What a notice costs.** Hearing half the errors means reviewing half of all
   decisions.
