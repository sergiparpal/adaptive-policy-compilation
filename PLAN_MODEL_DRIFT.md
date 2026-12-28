# PLAN_MODEL_DRIFT — at a reported error, a model writes the repair, when the policy changes and when the reviewer misreads a rule

> **[CLOSED 2026-12-28] Executed in full, with §0 signed.** Sergi signed §0 on
> 2026-12-28, before any figure of its rows existed. The smoke run, the three
> sessions and the stage ran that same day, each launched by the agent at
> Sergi's word, and the seven rows were read from them.
> - **`MD-a`, `MD-b`, `MD-c`, `MD-d` and `MD-e` hold**, `MD-c` thinly. `MD-e`
>   was the drafter's bet.
> - **`MD-f` and `MD-g` are refuted**, both thinly.
> - `MD-h` is reported.
>
> **The figures are owned by
> [`results_model_drift/FINDINGS_MODEL_DRIFT.md`](results_model_drift/FINDINGS_MODEL_DRIFT.md)**,
> and no result is to be read off this file. §0's figures are of policies
> already spent, and stand as what the drafter had seen. The scoreboard is in
> [`STATUS.md`](STATUS.md).
>
> **Of *What it would change*, these outcomes apply.**
> - **`MD-a` and `MD-b` hold**, so a model is worth its price where a policy can
>   move, beside the free repair built for that. A later plan can put it to work
>   on a list a loop has grown.
> - **`MD-e` holds**, so a model can be left to run under a reviewer who
>   misreads a rule.
> - **`MD-f` and `MD-g` do not say whether the model needs the log.** Each fell
>   one short of its line. `MD-a` to `MD-c` say little of the model by
>   themselves, as §0 warned.
>
> **Six of the seven verdicts were the ones §0 expected.** Two things went
> otherwise than this file argues, and the findings give both.
> - **`MD-f` was to hold.** In each run it lost, the model without its log broke
>   more elsewhere than the model with it.
> - **No run reached §2.6's limit of notices**, so it stopped nothing.
>
> **The status line immediately below says `unsigned`.** That was this file's
> status while it was drafted, and it has been false since the signature. The
> line is kept unedited and this banner is its correction. The banner touches no
> line of §0, adds no signature line, and travels alone.

**Status: drafted by Claude on 2026-12-28, unsigned.** Sergi asked for the draft
that day, and on the same day accepted §2's choices as drafted, before the
package was written. **`MD-e`'s line at 17 of 20 (§2.9) was put to Sergi beside
18, and Sergi chose 17.** The draft rests on a prototype in the drafter's
git-ignored kit. The package was then written, and its blocking checks run,
before the signature (§0, *What writing the package showed*). Under hard rule 2
of `CLAUDE.md` a model may draft a band and may not sign it. **No call is made,
nothing is scored and no record is written until Sergi has signed §0**, in a
commit of its own, staged by name.

**This plan exists because a model's repairs have only been tried on a policy
that stood still and a reviewer who was always right.**
- **`PLAN_MODEL_EDIT.md`** closed on 2026-12-23. A model shown a damaged list
  and a few notices wrote the changes, and left better lists than both free
  repairs it was set beside. Its record is
  [`results_model_edit/FINDINGS_MODEL_EDIT.md`](results_model_edit/FINDINGS_MODEL_EDIT.md).
- **`PLAN_DRIFT.md`** closed on 2026-12-28, with no model. It moved the policy
  halfway through the run, and it had the reviewer misread a rule. The best free
  repair was an edit that checks itself against the decisions nobody complained
  about, and forgets what is 500 arrivals old. Its record is
  [`results_drift/FINDINGS_DRIFT.md`](results_drift/FINDINGS_DRIFT.md).
- **`IDEAS.md` left this plan open** when it closed: *"The free arm to set
  beside it is the checked edit with a window."*

**What this plan asks.** Hearing the same reviewer, remembering as much and held
to the same check, does a model that writes the change leave a better list than
the best free repairs, when what it hears goes out of date or is wrong?
- **The policy changes**, under a list that was right and under a damaged one.
- **The reviewer misreads one rule**, all through the run.
- **The model is never told which of these is happening.** One text serves all
  three cases. It says that the list may have been miscopied, that the policy
  may have changed, and that the reviewer may misread a rule.

**What it would change.**
- **If `MD-a` and `MD-b` hold**, a model is worth its price where a policy can
  move, beside a free repair built for that. A later plan can put it to work on
  a list a loop has grown.
- **If they do not**, the free checked edit with a window is enough there, and
  the case for paying for repairs from notices alone is weaker than
  `PLAN_MODEL_EDIT.md` left it.
- **If `MD-e` holds**, a model can be left to run under a reviewer who misreads
  a rule. The checked edit could not: it ended above its base in 149 of 180 runs
  of `PLAN_DRIFT.md`. The tickets' own rows did in 165, by learning nothing past
  the tickets they were told of. If only `MD-c` holds, the model is the better
  repair and still needs somebody to check the reviewer.
- **`MD-f` and `MD-g` say whether the model needs the log** of what nobody
  complained about, or only its notices.

**None of the rows' figures exists.** No model has read any of §13's texts, and
no repair, free or paid, has run on any of this plan's twenty policies. §0 says
what the drafter had already seen.

---

## 0. Predictions — bands and refutation lines

Drafted, unsigned. One row is one event. **A band's edge is its own refutation
line**, so nothing can fall between a hold and a refutation.

**The words the rows use.** §3 defines each exactly.
- **A policy** is a list of 29 rules over the tree's eight attributes. The first
  rule that matches a ticket names its queue, and that list is its truth.
- **A run** goes over the frozen corpus's 2,000 arrivals in their order. A list
  decides each as rung 2's engine would.
- **A notice** names a queue for one arriving ticket. It comes at every arrival
  the list leaves undecided, and at about half of those it decides otherwise
  than the reviewer.
- **By traffic** means that each of the 134,400 combinations weighs its
  probability under `harness/domain.py`'s sampling distribution. Every row reads
  the traffic the run's last list decides right.
- **Right** is always the policy's answer, and never the reviewer's. Where the
  policy changes, it is the changed policy's.
- **A run ends above another list** when that share is strictly larger. A tie
  counts against the claim.

**The three groups.** Each has one run per policy and arm, on the same twenty
new policies.

| group | the list a run starts from | what happens |
|---|---|---|
| `right` | the policy's own list | at arrival 1,000 the policy changes in one rule, over 1/20 to 1/4 of the traffic |
| `damaged` | the policy's list with six damages | the same change |
| `misread` | the policy's list with six damages | the policy stays, and the reviewer misreads one rule from the first arrival to the last, over 1/100 to 1/20 of the traffic |

**The arms.**

| arm | who writes the change | what it remembers | what its check refuses |
|---|---|---|---|
| `logged` | the model, ten notices at a time | the notices of the last 500 arrivals, and the decisions among them nobody complained about | a change that puts no notice right, one that wrongs a notice, and one that alters too many of those decisions |
| `plain` | the model, ten notices at a time | the notices of the last 500 arrivals | the first two |
| `checked_window` | `PLAN_DRIFT.md`'s edit, with no model, at every notice | what `logged` remembers | what `logged`'s refuses |
| `checked` | the same edit | the same, from the start of the run | the same |

- **`logged` and `checked_window` differ in who writes the change**, and in how
  many notices are looked at together. They hear the same reviewer and hold to
  the same memory and the same check.
- **`both`** below means `checked_window` and `checked`: a run has to end above
  the better of the two. A deployment could run either for nothing, and would
  not know beforehand which suits it.
- **A run of the model hears 120 notices.** After them each new one puts its
  ticket's own row on top of the list, and costs nothing.

| id | claim | statistic, with its denominator | band | refuted by |
|---|---|---|---|---|
| **MD-a** | **When the policy of a right list changes, the model repairs it better than both free edits.** | by traffic, of the 20 `right` runs, those where `logged` ends above `both` | **≥ 15 of 20** | **≤ 14** |
| **MD-b** | **When the policy of a damaged list changes, it does so too.** | the same, of the 20 `damaged` runs | **≥ 15 of 20** | **≤ 14** |
| **MD-c** | **When the reviewer misreads a rule, it does so too.** | the same, of the 20 `misread` runs | **≥ 15 of 20** | **≤ 14** |
| **MD-d** | **A right list whose policy changes can be left to it.** | by traffic, of the 20 `right` runs, those where `logged` ends above the untouched list | **≥ 18 of 20** | **≤ 17** |
| **MD-e** | **A damaged list can be left to it under a reviewer who misreads a rule.** | by traffic, of the 20 `misread` runs, those where `logged` ends above the untouched list | **≥ 17 of 20** | **≤ 16** |
| **MD-f** | **Without the log, it still beats both free edits when the policy of a damaged list changes.** | by traffic, of the 20 `damaged` runs, those where `plain` ends above `both` | **≥ 15 of 20** | **≤ 14** |
| **MD-g** | **The log makes the model's lists better.** | by traffic, of the 20 policies, those where `logged` less `plain`, summed over the three groups, is above zero | **≥ 15 of 20** | **≤ 14** |
| **MD-h** | *Reported, not adjudicated.* **What reading the rows needs.** | §9's readings: every run under every arm, where the repair and the harm lie, how soon a change is learned, the changes refused and why, the free arms the rows do not name, and what it cost | — | — |

**Signed by Sergi: Sergi Parpal (date: 2026-12-28)**

**A verdict is labelled *thin*** when one run, or in `MD-g` one policy, would
turn it: 15 or 14 of 20 in five rows, 18 or 17 in `MD-d`, 17 or 16 in `MD-e`.
The label changes no verdict.

**A row is read on twenty finished runs of each arm and group it names.** While
one is missing the row has no value, and neither holds nor is refuted.

**What a hold says and what a refutation says.**
- **`MD-a`, `MD-b`, `MD-c` and `MD-f`** holding say that the model ends above
  the better free edit more often than not. They do not say by how much, and
  `MD-h` gives that. Refuted, the model may still win more runs than it loses,
  by less than twenty can tell from luck.
- **`MD-a` to `MD-e` read the model with its log.** A hold there may owe much to
  the log (*What the stand-ins showed*). `MD-f` and `MD-g` are in the table to
  tell.
- **`MD-d` and `MD-e`** holding say that the model improves on doing nothing in
  nearly every run. They do not say that no decision gets worse.

**How the repair's memory ends.** `PLAN_DRIFT.md` left that to every later plan
to say.
- **What is heard is forgotten 500 arrivals later**, the notices and the silent
  decisions alike, in both arms of the model as in `checked_window`.
- **What is done stays.** A changed rule and a ticket's own row remain in the
  list until a later change or a later row takes their place.
- **Notices that wait to be asked about are not forgotten**, however long they
  wait.
- **A ticket's last notice stands for it.** An earlier one, from before the
  policy changed, is dropped when the new one comes.

**Why the lines lie there.**
- **15 of 20** is the fewest wins a fair coin reaches less than one time in
  twenty: 0.021, where 14 comes up 0.058 of the time. It is `ME-a`'s line.
- **18 of 20** is nine in ten, the line of `ED-b`, `ME-e` and `DR-e`.
- **17 of 20 in `MD-e`, because one policy is out of reach.** A list that
  decided everything exactly as the reviewer says would end above the untouched
  one on 19 of the twenty. On policy 12 the misread rule covers more of the
  traffic, 0.0300, than the six damages leave wrong, 0.0277. So 17 leaves room
  for two slips, as 18 does where nothing is out of reach. On policy 18 the same
  margin is 0.0033 of the traffic, so it may be lost to little.

**The rows lean on each other.** The three groups are the same twenty policies.
`right` and `damaged` share their change, and `damaged` and `misread` their
damaged list. Five rows read the same arm.

**Who had the label**, as `CLAUDE.md` asks of a plan that sets a baseline.
- **Every arm gets the same**: the queue the reviewer names at each notice, and
  nothing else of any truth. In `misread` that queue is wrong wherever the
  misread rule decides.
- **The model is also told the ways a list can differ from its policy.** It has
  a move for each. The free edits are told none, and can only widen a rule or
  move one.
- **`logged`, `checked` and `checked_window` know the channel's coverage**, one
  half: it is where the check's weight of three comes from.
- **No arm is told when or whether the policy changed**, or that a reviewer
  misreads.
- **The channel reads the truth at every arrival**, to tell which decisions the
  reviewer would dispute. To hear half of those, a deployment would review half
  of its decisions.

**What the drafter had already seen**, declared so that the signature is
auditable.
- **The records of `PLAN_EDIT.md`, `PLAN_MODEL_EDIT.md`, `PLAN_SELFCHECK.md` and
  `PLAN_DRIFT.md`**, and the hidden policy's rules.
- **How this design came about.** It was fixed on 2026-12-28 in a design note,
  before anything had run for this plan: the three groups, the two arms, the
  window, ten notices an ask, one text for all, and six of the seven rows with
  their lines. **What moved afterwards, with the free arms and the stand-ins
  read:**
  - **The control is the better of two free edits.** The note had
    `checked_window` alone for `MD-a` and `MD-b`. This makes them harder.
  - **`MD-e`'s line went from 18 to 17**, once the new policies had been counted
    and one was found out of reach. This makes it easier, and it is the row the
    drafter bets on (§2.9).
  - **`MD-f` was added**, because the stand-ins had shown what the log does for
    a poor repairer.
  - **A run stops at 120 notices**, where the note had no stop, and **a change
    may take a rule out**.
- **The free arms on forty policies already spent**, the twenty of
  `PLAN_DRIFT.md`'s rehearsal and the twenty of its stage, one run a policy, as
  this plan's rows would read them. By traffic, the median with its quartiles,
  and how many of the 40 runs end above the untouched list:

  | free arm | `right` | above the untouched list | `misread` | above | `damaged` | above |
  |---|---|---|---|---|---|---|
  | untouched | 0.908 [0.869, 0.938] | — | 0.876 [0.736, 0.923] | — | 0.778 [0.677, 0.840] | — |
  | `told` | 0.963 [0.871, 0.995] | 28 | 0.905 [0.871, 0.929] | 23 | 0.893 [0.864, 0.923] | 36 |
  | `checked` | 0.948 [0.934, 0.964] | 40 | 0.936 [0.921, 0.952] | 33 | 0.912 [0.883, 0.930] | 40 |
  | `checked_window` | 0.979 [0.964, 0.989] | 40 | 0.936 [0.910, 0.950] | 28 | 0.934 [0.920, 0.957] | 40 |
  | `table` | 0.913 [0.879, 0.940] | 40 | 0.882 [0.767, 0.931] | 33 | 0.802 [0.724, 0.862] | 40 |

  - **`checked_window` ended above `checked`** in all 40 `right` runs, 34
    `damaged` ones and 14 `misread` ones. That last group is new:
    `PLAN_DRIFT.md` never ran it there.
- **The same free edits on `PLAN_MODEL_EDIT.md`'s sixty bases**, where nothing
  changes and the reviewer never errs, beside the lists its model left. That
  plan had not set them side by side:

  | `PLAN_MODEL_EDIT.md`'s bases | `tens`, recorded | `checked` | `checked_window` | `tens` above both | tied with the better | `each` above both |
  |---|---|---|---|---|---|---|
  | `unseen` | 0.985 [0.968, 0.994] | 0.968 [0.959, 0.983] | 0.963 [0.947, 0.981] | 17 | 0 | 11 |
  | `near` | 1.000 [0.992, 1.000] | 0.986 [0.976, 0.999] | 0.982 [0.972, 1.000] | 13 | 2 | 13 |
  | `project` | 0.997 [0.993, 0.999] | 0.982 [0.972, 0.990] | 0.978 [0.965, 0.988] | 19 | 0 | 20 |

- **Stand-ins for the model**, on the forty spent policies, below.
- **This plan's own policies, counted and never run**: §1's table, which reads
  each policy's truth, and §7's digests.
- **The prototype of the loop**, on spent policies.
  - Handed `PLAN_MODEL_EDIT.md`'s recorded answers, never forgetting, it gave
    back all 120 of its last lists.
  - Handed the choices of `PLAN_DRIFT.md`'s `checked_window` and `window` edits
    at every notice, it gave back their lists and every decision they served, in
    60 runs of 60.
  - **It had a fault, which the first of those checks found.** In a second ask,
    the notices the first had put right were no longer defended. The stand-ins
    had run by then. They ran again after the correction, and only those runs
    are given here.
- **No answer of this model to any of these texts.**
- **What writing the package showed, on 2026-12-28.** No arm, free or paid, has
  run on any of the twenty new policies, and no call was made. **No row, line,
  constant, arm or expectation moved.**
  - The package was written anew, and `MD-g1` to `MD-g3` passed. The suite
    passes on Python 3.12 and on 3.10.
  - **The scoring was tried end to end on the twenty policies of
    `PLAN_DRIFT.md`'s rehearsal**, in place of the new ones. In the model's
    place stood the program described below that finds a fault one time in four
    and otherwise guesses half the time, and it heard every notice. The file it
    wrote is no record of this plan. The rows came out at 16, 20, 18, 19, 17, 11
    and 18 of 20, `MD-a` to `MD-g`. Of the program's 120 runs, 94 are among
    those of the table below, read again, and 26 have another misreading.
  - **The package ends its runs where the prototype did**: 92 runs of 92 with
    that program and 188 of 188 of the free arms, wherever both had the same
    run.
  - **One reading of `MD-h` was worded so that it has one value** (§9): what
    became of the notices that a change the log refused would have put right.
  - §1 gives the times measured, and §7 what else the checks hold.

**What the stand-ins showed.** In the model's place the drafter put a program
that knows the list the reviewer speaks for. At each ask, for each rule of that
list behind some of the tickets, it writes the rule back with a given chance.
Otherwise it guesses, or writes nothing, which leaves the ticket its own row. A
guess is a new rule of the named queue that fixes three of the ticket's
attributes, directly above the rule that decided. Whatever it writes goes
through the arm's check. Each figure counts runs of 40, one a policy, read as
the rows would read them; the last column counts policies of 40.

  | writes a rule back | otherwise guesses | arm | `right`: above both | above the untouched list | `misread`: above both | above the untouched list | `damaged`: above both | `logged` above `plain` |
  |---|---|---|---|---|---|---|---|---|
  | always | — | `plain` | 38 | 40 | 39 | 36 | 38 |  |
  | always | — | `logged` | 38 | 40 | 39 | 36 | 39 | 4, 32 tied |
  | half the time | never | `plain` | 38 | 40 | 39 | 36 | 38 |  |
  | half the time | never | `logged` | 39 | 40 | 39 | 36 | 39 | 6, 26 tied |
  | one time in 4 | never | `plain` | 38 | 40 | 38 | 35 | 38 |  |
  | one time in 4 | never | `logged` | 37 | 40 | 38 | 36 | 39 | 11, 16 tied |
  | half the time | half the time | `plain` | 37 | 39 | 32 | 33 | 36 |  |
  | half the time | half the time | `logged` | 38 | 40 | 38 | 36 | 39 | 25, 4 tied |
  | one time in 4 | half the time | `plain` | 29 | 37 | 19 | 28 | 17 |  |
  | one time in 4 | half the time | `logged` | 35 | 39 | 35 | 34 | 39 | 33, 0 tied |
  | never | half the time | `logged` | 0 | 26 | 2 | 15 | 0 |  |
  | never | always | `logged` | 0 | 28 | 0 | 8 | 0 |  |

- **With the log, a poor repairer already meets the first three lines.** One
  that finds a fault one time in four and otherwise guesses half the time ends
  above both free edits in 35, 35 and 39 of 40. Without the log it does so in
  29, 19 and 17.
- **So holds of `MD-a` to `MD-c` say little of the model by themselves.** What
  it adds without that net is `MD-f`'s question.
- **One that never finds a fault meets no line**, even with the log.
- **A repairer that writes only what it knows gains little from the log.** It
  ties or nearly ties on most policies. One that guesses gains, and the more it
  guesses the more it gains.
- **The log holds back even the exact repair.** The drafter handed every `right`
  run the one change that undoes the policy's, each time it was asked. Without
  the log it was made at the first ask in 40 of 40. With it, the check refused
  it at the first ask in 24 of 40 and let it in at the second in 18 and at the
  third in 6: the last 500 arrivals were still full of the old policy's silence.
  All 80 runs ended exact.
- **On those forty, learning everything the reviewer says ends above the
  untouched list in 36 `misread` runs**, and not in 40.
- **Even the one that always writes the rule back** falls short in two `right`
  runs. One change would have undone the whole of it in both. The stand-in wrote
  another first, which put the same notices right, and the right one then put
  none right and was refused (§6).
- **They heard every notice**, with no stop at 120. Of the 1,401 that
  finished, 99 went past it.
- **A run that took more than 15 seconds of processor time was cut off**, and
  counts as a loss: 4 of 1,200 in the first ten lines of the table and 35 of 240
  in the last two.
- **A stand-in guesses blindly, and the model will not.** The table says what
  each line asks for, and not what the model will do.

**What the drafter expects, written down so that the scoreboard can score it.**
**`MD-a` to `MD-f` hold, and `MD-g` is refuted.** **The bet is `MD-e`**, a line
neither free edit has met.
- **`MD-a` to `MD-c`, from the two tables.** With nothing going out of date,
  this model asked ten at a time ended above both free edits on 17, 13 and 19 of
  20 bases, with no log. The 13 are the bases with one damage, where the free
  edits leave little and two runs tied. In `right` a change covers more, and
  `checked_window` left 0.021 of the traffic wrong in the median spent run.
- **`MD-d`**, because the model left the base below in one run of 40 where one
  thing was wrong.
- **`MD-e`**, by little. The model has to learn nearly everything the damages
  hide and break almost nothing. What it loses to the misread rule it cannot
  help.
- **`MD-f`**, because it is `ME-b`'s case with less time after the change, and
  the free edits have less time too.
- **`MD-g`, refuted.** The closed record's model seldom ended with much broken.
  The stand-in that finds a fault half the time and guesses half of the rest
  gained from the log on 25 policies of 40, which is under the line. In `right`
  the log also holds the first right change back, since it is full of the old
  policy's silence.
- **The record argues against comfort.** On `STATUS.md`'s scoreboard 102 of 274
  adjudicated rows were refuted.

---

## 1. What is bought, the material, and what it costs

**The material, counted without running any arm.** For each group, on the list
the runs start from: what it decides wrongly under the policy that scores it, by
traffic and over the space; the arrivals it decides otherwise than the reviewer
as they come; and the distinct tickets a notice would name if nothing were
changed, under the run's own draw.

| group | wrong by traffic, quartiles | least · most | wrong over the space, quartiles | wrong arrivals, median | tickets noticed, least · median · most |
|---|---|---|---|---|---|
| `right` | 0.0691 · 0.0896 · 0.1003 | 0.0500 · 0.1544 | 0.0173 · 0.0424 · 0.0776 | 86.5 | 21 · 42 · 92 |
| `misread` | 0.0586 · 0.1320 · 0.2257 | 0.0277 · 0.4294 | 0.0223 · 0.1538 · 0.2043 | 292.5 | 54 · 142 · 404 |
| `damaged` | 0.1367 · 0.2238 · 0.3026 | 0.0920 · 0.4862 | 0.0818 · 0.1956 · 0.2367 | 342.5 | 65 · 172 · 409 |

- **The change moves** 0.0500 to 0.1544 of the traffic, which is all that is
  wrong in `right`. It moves the queue of 52 to 144 of the last 1,000 arrivals,
  86.5 in the median policy.
- **The misread rule covers** 0.0100 to 0.0417 of the traffic, with quartiles
  0.0159 · 0.0273 · 0.0375, and 17 to 86 of the 2,000 arrivals, 58 in the median
  policy.
- **A `right` list hears nothing before the change.** If nothing were changed,
  its tenth ticket would be noticed at arrival 1,104 at the earliest, 1,225 in
  the median policy and 1,472 at the latest. The model answers for the first
  time there.
- **Few notices are old answers.** In 13 of the `damaged` runs no ticket noticed
  on the untouched list before the change names a queue the change moves. In the
  other seven there are 1, 1, 1, 1, 2, 4 and 17.
- **More than 120 tickets** would be noticed in 11 `misread` runs and 13
  `damaged` ones if nothing were changed, and in no `right` one.
- **The kinds of change** go by policy, four of each. A policy has 1 way at
  least and 41 in the median to be changed by its kind, and 21 and 59.5 to be
  misread.
- **Every policy is decided exactly by its own list**, and none is one of
  `PLAN_EDIT.md`'s, `PLAN_MODEL_EDIT.md`'s, `PLAN_SELFCHECK.md`'s or
  `PLAN_DRIFT.md`'s.

**What is bought: the model's answers in 120 runs**, forty in each group, and a
smoke run.
- **The asks.** 120 notices make twelve asks a run, and a second ask can double
  them, so the ceiling is 2,880. The stand-ins that guess half the time needed
  about 710 and 1,300 over as many runs.
- **The price.** `PLAN_MODEL_EDIT.md`'s three sessions at ten notices an ask
  were billed $0.0015, $0.0021 and $0.0025 an attempt, and answered in 50
  seconds or so. At 700 to 1,300 attempts that is **$1.50 to $3.50, and two and
  a half to five hours with four runs at a time**.
- **The texts are longer here**, with ages and counts and a list that takes more
  rows. The smoke run's bills say how much that costs (§2.8).

**What is free**: the material, the free arms, the checks and the scoring.
**Measured with the package written, on 2026-12-28**: the dry run took 7.7
minutes, which are the suite's: the other checks take one. The scoring of the
twenty spent policies took 2.2 minutes, and the stage runs every check first. So
the stage is about ten minutes, and longer where the machine is busy. Every paid
command runs the checks before its first call.

---

## 2. The choices that have to be made at signature time

Ten, and only §2.9 moves a band. **Signing §0 adopts the drafter's choice in
each unless the signature line says otherwise.**

### 2.1 Two questions in one plan — the drafter recommends it

- **A policy that changes and a reviewer who misreads** both ask what a repair
  does with notices that are wrong together. `PLAN_DRIFT.md` ran both, and its
  free arms are the ones to beat.
- **One text serves both**, and says that either may be happening. In two plans
  the model could be told which, and no deployment could.

### 2.2 Ten notices at a time, and no arm at every notice — the drafter recommends it

- **It cost a sixth of the asks and did at least as well** in
  `PLAN_MODEL_EDIT.md`: `tens` ended above `each` on 33 of 60 bases, below it on
  20, and level on 7.
- **It learns a change later.** A list that was right waits for its tenth
  notice.
- **The alternative**: `each` beside it, at some six times the calls.

### 2.3 Two arms, with the log and without it — the drafter recommends it

- **`logged` is the free control with another author.** What separates it from
  `checked_window` is who writes the change.
- **The log has a price that §0 measured.** For an ask or two after a policy
  moves it refuses even the change that undoes it exactly.
- **`plain` says what the log is worth to a model**, and it is the closest to
  what `PLAN_MODEL_EDIT.md` ran.
- **The log both shows and refuses.** The model reads how many decisions of each
  rule nobody complained about, and the check uses the same count. No row
  separates the two.
- **The cheaper alternative: `logged` alone**, at half the cost. It drops `MD-f`
  and `MD-g`, and with them any way to tell the model from its net.

### 2.4 One window of 500 arrivals, for notices and silence alike — the drafter recommends it

- **It is `checked_window`'s**, so that nothing but the author differs.
- **`IDEAS.md` warns against it, from `PLAN_DRIFT.md`**: *"Read what each memory
  protects before setting one window for both."* Forgetting old notices lets a
  repairer undo its own repairs, and it cost the free edit about what it gained.
- **An arm that never forgets its notices is not bought.** In 13 of the 20
  `damaged` runs no old answer stands in the way (§1), so a difference would
  rest on seven runs.
- **The alternative**: the notices kept whole and only the log with a window. No
  free arm of the tree does that, so it would have no control.

### 2.5 The model may take a rule out — the drafter recommends it

- **`PLAN_MODEL_EDIT.md`'s protocol had no way to.** There a rule could be
  missing from the list, and never left over. When a policy drops a rule, the
  list has one too many.
- **The free edits cannot take one out either.** That is part of what the model
  is paid for.

### 2.6 A hundred and twenty notices a run, and after them rows — the drafter recommends it

- **Why more than `PLAN_MODEL_EDIT.md`'s forty.** Twelve of the sixty runs of
  its `tens` spent them, six of those before arrival 1,000. Here the change
  comes at that arrival, and such a run could not hear it.
- **Why a limit at all.** A run that repairs badly would go on asking. It makes
  §1's ceiling a true one.
- **It weighs against the model**, since the free edits hear every notice.

### 2.7 Twenty new policies, and one run of each per group and arm — the drafter recommends it

- **The eighty the tree has drawn for these repairs are spent.**
- **One run and not three**, because the rows count policies.
- **No copy of the hidden policy**, and so no queue whose name means something.
  The model did best there with nothing changing, and it is one policy.

### 2.8 The model, its pin, and how its runs are launched

- **The model — recommended**: `deepseek/deepseek-v4-flash` on DeepInfra's fp8
  endpoint, by the rule agreed on 2026-11-06. No figure of this plan is set
  beside Baidu's records, so there is no bridge. Reasoning is on at high effort,
  and an answer may run to 32,000 tokens, as in `PLAN_MODEL_EDIT.md`.
- **Three sessions, one a group, with the two arms by turns — recommended.**
  `MD-g` compares the arms, so they are asked in the same hours.
- **Four runs at a time — recommended.** Inside a run the arrivals are strictly
  in order, as hard rule 3 asks. Runs share nothing.
- **A ceiling of eight dollars — recommended.** Every answer's tokens are added
  up at $0.06 a million read and $0.22 written, and at eight dollars no new run
  starts. Those rates are above every bill of `PLAN_MODEL_EDIT.md`: its ceiling,
  at $0.05 and $0.18, had run 3% to 19% under them. The smoke run's bills, read
  by generation id, say whether they hold.
- **Who launches them — Sergi's to say**, with no recommendation. The agent has
  done so for every paid plan since `PLAN_CHANNEL.md`, through a supervisor
  detached from its harness.

### 2.9 `MD-e` at 17 of 20, and not at 18 — the drafter recommends it

- **A model that obeyed every notice would reach 19 at most** (§0, *Why the
  lines lie there*). At 18 it could miss only one of those, and at 17 two, which
  is what 18 leaves where all twenty are in reach.
- **The design note had 18, and said that no line would move.** It moved on a
  count of the new policies' material, which runs no arm. Still, it moved
  towards the drafter's own bet, so it is put here to be decided and not only
  declared.
- **The alternative: 18**, the line of `MD-d`, and nine in ten as `ED-b`, `ME-e`
  and `DR-e` had it. The count is published either way. If it comes out at 17,
  the findings say that the note's line would have refused it.

### 2.10 The thread's name and letters

`PLAN_MODEL_DRIFT.md`, rows `MD-a` to `MD-h`, package `model_drift/`, records in
`results_model_drift/`. `MD` names no thread. The naming is Sergi's to overrule.

---

## 3. The groups, the loop and a change, exactly

**What closed plans define stays as they write it**, and is not written again
here.
- **`PLAN_EDIT.md` §3**: what a list decides, how a policy is drawn, the kinds
  of damage, the channel, the traffic and a ticket's own row.
- **`PLAN_DRIFT.md` §3**: a policy's change of a kind, a misreading, the two
  starts and the free arms.
- **`PLAN_SELFCHECK.md` §3**: the log and its condition.
- **`PLAN_MODEL_EDIT.md` §3**: a change, an identifier and a valid rule.

**The seeds are this plan's:**

```
policy i, i in 0 .. 19:        f"PLAN_MODEL_DRIFT/policy/{i}"
its base with six damages:     f"PLAN_MODEL_DRIFT/damage/{i}/6"
its change, of KINDS[i % 5]:   f"PLAN_MODEL_DRIFT/change/{i}/{kind}"
its misreading:                f"PLAN_MODEL_DRIFT/misread/{i}"
draw:                          r1, r2 or r3 of channel/plan.py, the (i % 3 + 1)-th

KINDS = out, cut, wide, queue, moved
```

- **The misreading** is `random.Random(seed).sample(ways, 1)[0]`, over
  `PLAN_DRIFT.md`'s ways.
- **The three groups of policy `i` share its draw**, `right` and `damaged` its
  change, and `damaged` and `misread` its damaged base.
- **The arrivals are counted from 0.** From arrival 1,000 on, in `right` and
  `damaged`, the reviewer names the changed policy's queues.
- **What scores a list** is the changed policy in `right` and `damaged`, and the
  policy in `misread`. The untouched list is scored the same way.

**The loop.**

```
L = the group's list;  memory = {};  silent = [];  waiting = [];  heard = 0
for each arrival j, at ticket T:
    drop from memory and silent whatever came at arrival j - 500 or before
    x = what L decides at T;   b = the queue the reviewer names there
    x is a queue, and (x == b or the arrival's draw >= 1/2):      # no notice
        unless T has a row of its own, silent gains (j, T, x);    go on
    T waits already, with b:                                      go on
    T waits already, with another queue:   it stops waiting
    heard == 120:   T's own row goes on top of L;  memory[T] = (j, b);  go on
    heard += 1;  T leaves memory;  T joins waiting, with (j, b)
    if len(waiting) == 10:   ask
at the end of the arrivals, if any ticket waits:   ask

ask:
    up to twice, while any ticket waits:
        the model is shown L, memory and what waits, and answers
        each change of the answer, in its order, is made or refused
        each waiting ticket that L now decides as its notice said joins memory
    each ticket that still waits gets its own row on top of L, and joins memory
```

- **A ticket joins memory with the arrival its notice came at**, and is
  forgotten 500 arrivals after that one, however late it was asked about.
- **A change** is a rule, the rule it *replaces* or none, and the rule it goes
  directly *before* or none, as in `PLAN_MODEL_EDIT.md`.
- **New here: a change whose `rule` is `null`** takes out of the list the rule
  that `replaces` names, and what it says in `before` is not read. The
  identifier stops being valid for the rest of the answer. With no rule named in
  `replaces`, it is refused as one that names no rule of the list.
- **A change is refused**, the reasons tried in this order:
  - *invalid* or *unknown*: its rule is not valid, or it names an identifier or
    a queue the model was not shown;
  - *breaks*: a ticket of `memory` or `waiting` that was decided as its notice
    says no longer is;
  - *nothing*: no ticket of `memory` or `waiting` that was decided otherwise is
    then decided as its notice says;
  - *silent*, in `logged` alone: `PLAN_SELFCHECK.md` §3's condition fails. The
    change turns more of the silent decisions than three for each notice it puts
    right, or one for each whose ticket the list had left undecided.
- **What the log reads** is the list's rules without the tickets' own rows, as
  there. It holds `silent`, and the notices of `memory` and of the ask.
- **What `logged` shows** beside each rule is how many of the silent decisions
  that rule now decides as they were served. Where several rules that name one
  queue are left unbeaten, it counts for the first of them.
- **An answer with no list of changes** changes nothing. If three tries bring no
  JSON, the ask ends there and its tickets get their rows.
- **A first ask is a new conversation**, and the second goes on with it (§13).

**What is scored.** The exact share of the traffic the last list decides right,
as a ratio of integers. `checked`, `checked_window`, `told`, `window` and
`table` are `drift/`'s, called, over the whole stream.

---

## 4. The reference figures, with the record that owns each

By traffic, as the final list decides. No row reads one: the free arms run again
on this plan's policies.

| figure | value | owning record |
|---|---|---|
| `tens`, six damages, new policies: above `told` and `table` | 19 of 20 | `results_model_edit/FINDINGS_MODEL_EDIT.md` |
| `tens`, one damage: above the untouched base | 19 of 20 | the same |
| six sessions, 1,462 attempts | $2.2004 | the same |
| `checked_window`, damaged bases whose policy changes: right at the end, median | 0.943 | `results_drift/FINDINGS_DRIFT.md` |
| `checked_window`, right lists whose policy changes, the same | 0.980 | the same |
| `checked_window`, both: above the untouched list | 600 of 600 | the same |
| `told`, `checked` and `table`, a reviewer who misreads a rule: above the untouched base | 115, 149 and 165 of 180 | the same |

---

## 5. Non-negotiable rules

`CLAUDE.md`'s own numbering, so that cross-references point at the right rule.

1. **Do not modify the frozen specification.** Nothing here touches it.
2. **Do not fill in or edit `PREDICTION.md`, and do not sign this plan.** A
   signed plan travels alone, staged by name, in its own commit.
3. **Do not parallelise the loop.** Inside a run every arrival waits for the one
   before. Runs of different policies, groups or arms may go side by side.
4. **Seed 17, no regeneration, and every record this plan reads is read-only.**
   No paid record is overwritten (`harness/record_guard.py`), and the flag that
   would is not typed unless Sergi asks.
5. **Do not adjust the prompt or the format before a recorded result.** The
   signature fixes §13's texts.
6. **If the numbers come out badly, report them.**
7. **The key stays in the environment**, loaded without printing it. A
   management key is refused before any spend.

And this plan's own, lettered:

- **A. Closed packages are called, never edited**: `edit/`, `selfcheck/`,
  `drift/` and `model_edit/`, and the loops' asker for the calls.
  `drift/material.py` draws its own policies, so `model_drift/` holds a copy of
  its drawing under this plan's seeds, held to the original (`MD-g1`).
- **B. No repair runs on the new policies before its time**: a model's run only
  in its session, and no free arm before the scoring.
- **C. No outcome is read before the last session is recorded.** The console,
  the log and the commits show counts, tokens and hours. They show no queue, no
  rule and no score.
- **D. What the reviewer says reaches the model by one route**, a notice. No
  module on its path names the truth, the change or the misreading, and none
  tells the model which group a run is of.
- **E. A fault of the protocol that the smoke run shows** is corrected before
  any session, by a dated amendment Sergi signs. What the model repaired there
  is not a fault of the protocol, and is not read for one.
- **F. The constants of §10 are fixed here** and pinned by tests.

---

## 6. Known traps

1. **Every notice of the last 500 arrivals ends decided as it says**, by
   construction. That is no evidence of repair, which only the traffic shows. In
   `misread` part of it is harm.
2. **The log may carry the rows it is in.** The stand-ins say that with it a
   poor repairer would meet `MD-a` to `MD-c` (§0). It also refuses right changes
   for an ask or two after the policy moves, and a model told so may write a
   narrower one that stays.
3. **`misread` has a ceiling below twenty.** A model that obeys every notice to
   the letter loses the misread rule's traffic. The untouched list is above it
   on policy 12, and nearly level on policy 18.
4. **A misreading shows the model nothing odd.** It names the same queue
   wherever its rule decides, as a real rule would. The prompt says that a
   reviewer may misread, and nothing in the notices can say where.
5. **The prompt says three things that are false in some runs.** No list of
   `right` was miscopied, no policy of `misread` changes, and no reviewer of
   `right` or `damaged` misreads. A model that takes the doubt too far may
   disobey right notices. Those tickets then get their rows, so the cost is what
   goes unlearnt.
6. **`plain` is not `PLAN_MODEL_EDIT.md`'s `tens`.** It has another text, a
   memory that ends, a way to take a rule out and three times the notices. No
   figure of one is to be set against the other's.
7. **An ask can hold notices of two policies.** In `damaged` some of the ten may
   have waited since before the change. The ages beside the tickets are all the
   model has to tell.
8. **A row outlives its reason.** One placed before the change goes on deciding
   its ticket as the old policy did, until a new notice puts another over it or
   the model takes it away.
9. **After the change half the run is left.** `right` lists get two or three
   asks if the model repairs, and the last holds whatever waits at arrival
   2,000.
10. **Two faults over one ticket need two changes, and the check tries one at a
    time**, as in `PLAN_MODEL_EDIT.md`.
11. **A damage can show.** A narrowed or widened rule can allow severities 2 and
    4 and not 3, which no rule of a policy does. `MD-h` reads the rows without
    the bases that have one.
12. **A change that puts the notices right by a wrong route bars the right
    one.** The right one then puts no notice right, and is refused until a new
    notice needs it. It cost a stand-in that knew the policy two `right` runs
    (§0).
13. **One run is one draw.** At temperature 0 this model still answers the same
    text in different ways.
14. **An answer can come back empty or cut.** Both are counted.
15. **The free edits hear each notice as it comes**, and the model waits for
    ten. A final list says where a run ends, and not what it decided wrongly on
    the way. `MD-h` gives the arrivals routed right.
16. **The trigger reads the truth**, as in every channel loop.
17. **Figures never chain across surfaces.** A share of the traffic is not one
    of the space or of the corpus.
18. **CI runs Python 3.10 beside 3.12.** Scores are compared as integers.

---

## 7. Blocking checks, before any record is written

All free. `python3 -m model_drift.run --dry-run` runs them, spends nothing,
writes nothing, and prints no figure of the new policies but §1's counts. **Any
failure stops the plan.**

- **MD-g1 — The material is the one counted here.**
  - The suite is green.
  - The policies and what is drawn from them give these digests, each of JSON
    with no spaces in `PLAN_EDIT.md` §7's form, one entry a policy, in the order
    of `i`:

    | what | sha256 |
    |---|---|
    | the twenty policies | `4ec70995aba9b7109e009b01b917213d01f12570264a7cd6b95016cb078ed1b8` |
    | their bases with six damages | `04229978b1fb60c872cbe6f802d434fcfbdc190fe90a9de0943365cf88a4efee` |
    | their changes, `[i, kind, the rule's name, the changed list]` | `0334b8201e27fc477d80fcd6db2c5cd27450cd1fd63f8212428408921fb88fc9` |
    | their misreadings, `[i, the rule's name, the list as misread]` | `2961254fef74e7461caf10246763bca0cbc8707dadd16436fba3d12d71496a06` |

  - Every policy is decided exactly by its own list, every changed list decides
    every point, no policy is one an earlier plan drew, and §1's counts come
    back.
  - Under `PLAN_DRIFT.md`'s seeds the same code draws that plan's policies,
    bases, changes and misreadings.
- **MD-g2 — The texts and the request.**
  - The package's texts are §13's, character for character, and the two arms'
    differ in what §13 marks and in nothing else.
  - Every rule of every list a run starts from, written for the model, reads
    back as the same region.
  - No text holds a queue's real name, and none says which group a run is of.
  - The request is the loops', with their pin and §2.8's budget.
  - No module on the model's path names a truth, in a name or a string.
- **MD-g3 — The loop does what §3 says.** On policies already spent:
  - **Handed `PLAN_MODEL_EDIT.md`'s recorded answers**, never forgetting, with
    no log and stopped at forty notices, it ends every one of its 120 runs with
    the recorded list.
  - **Handed the choice of `PLAN_DRIFT.md`'s `checked_window` edit at every
    notice**, one notice at a time, `logged` ends with that arm's list and
    serves every arrival as it did. The same holds of `plain` and that plan's
    `window`. On ten policies of its rehearsal, in the three groups.
  - **Handed the one change that undoes the policy's**, a right list ends as the
    changed policy decides, on one policy for each of the five kinds.
  - **Handed changes at random**, every notice of the last 500 arrivals ends
    decided as it says, each reason a change is refused for comes up, some rule
    is taken out, some ticket brings a second notice, and some ask fails. On
    three policies of the rehearsal, in the three groups and both arms.
  - A fresh rung 2 engine decides every final list as the loop read it: 208
    runs, at 12,141 notices.
  - The tests hold the rest to lists of a few rules: what a second ask defends,
    when a notice is forgotten, the log's price at its edges, and a run resumed
    into the record it would have left whole.
- **MD-g4 — The signature** (§10).

---

## 8. The calls (gated on §0)

- **The smoke run**, on `PLAN_EDIT.md`'s policy 0 as `PLAN_DRIFT.md`'s rehearsal
  drew it, whose change takes a rule out: the three groups and both arms, thirty
  notices each.
  - **It passes** if every answer came from the pin, reasoned, ended `stop` and
    held a list of changes, and at least one change was made. If it does not,
    nothing else starts (rule E). An attempt refused for the rate reached
    nothing, and is counted and not read.
  - **Its bills, read by generation id, price the sessions.** It is 18 first
    asks at most, and the findings say so.
- **Three sessions, in this order**: `right`, `misread`, `damaged`. The cheapest
  comes first, so that a stop leaves whole rows.
- **A session is forty runs**, policy by policy with `logged` and then `plain`,
  four at a time, and one record: `results_model_drift/<group>.json`. It keeps
  every ask with its messages' digest, its answer and reasoning, what became of
  each change, the digest of every list the run went through and the last list
  whole, and `call_attempts` from `harness/call_record.py`.
- **A run that dies keeps what it paid for.** Each answer goes at once to a
  git-ignored partial file, and the same command resumes there. A call served
  from that file keeps its own seconds.
- **A call refused for the rate is waited out**, as in the loops. Once every
  wait is spent, or five asks of a run have failed in a row, the run stops and
  waits to be resumed.
- **A failed call is asked again with the same messages.** v1's retry message
  follows only a first answer that holds no JSON.

```
PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --smoke
PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --session right    # then the order above
```

- **If the agent launches them** (§2.8), a supervisor detached from its harness
  runs the sessions in that order. It commits each record alone through the
  pre-commit hook, with a message that shows no more than rule C allows. It
  never skips the hook, never overwrites a record, never pushes before Sergi
  asks for a pull request, and never merges.

---

## 9. Scoring (free)

`PYTHONHASHSEED=0 python3 -m model_drift.score` writes
`results_model_drift/score.json`, after `MD-g1` to `MD-g3` and once the sessions
have records. If Sergi closes them early, the rows of a missing session have no
value. `results_model_drift/FINDINGS_MODEL_DRIFT.md` then owns every figure.

1. **It plays every run again from its recorded answers.** The lists that come
   out must be the recorded ones, and a fresh rung 2 engine must decide each
   last list as it was read. Otherwise the stage stops, and no row is read.
2. **It plays the free arms** on the sixty cells, over the whole stream.
3. **It adjudicates `MD-a` to `MD-g`**, each with its label.

**`MD-h`, reported:**
- **Every run under every arm**: the traffic decided right, and the same over
  the space, beside the untouched list and beside a list that decides everything
  as the reviewer says.
- **How much of what the better free edit leaves wrong the model also leaves**,
  run by run. The rows do not say how large a win is.
- **Where the repair and the harm lie**: inside the region that changed or was
  misread, and outside it.
- **What of the misreading each arm learnt.**
- **How soon a change is learnt**: what the list decides right in the region
  that changed, after each ask, and the arrivals routed right, before the change
  and after it.
- **By kind of change**, and how often the changed rule is written exactly, or
  taken out where the policy dropped it.
- **The changes**: made, refused and for which reason; the second asks and what
  they saved; and the rows left.
- **What the log refused**, how much of it would have put right more traffic
  than it would have wronged; and of the new notices those changes would have
  put right, how many a later change put right and how many were left to a row.
- **`plain` against both free edits in `right` and `misread`, and against the
  untouched list.**
- **`logged` against `checked_window` alone and `checked` alone**, and `told`,
  `window` and `table` beside them.
- **`checked_window` against the untouched list** in the three groups.
  `IDEAS.md` asks whether it can be left to run.
- **The rows without the bases whose damage shows** (§6), and `MD-e` without
  policy 12.
- **The calls, the tokens, the bill and the seconds.**

---

## 10. The gate, and where the code lives

**The gate.** Every module of this plan that writes a record refuses while §0 is
unsigned, before it builds a client, measures or writes. It reads
`PLAN_MODEL_DRIFT.md` and no other plan, and counts every line that starts
`**Signed by Sergi:`. The counting is `reuse/plan.py`'s, called. No flag skips
it. `--dry-run` runs `MD-g1` to `MD-g3`.

**Constants fixed here and pinned by tests**: the seeds of §3; `POLICIES = 20`;
`DAMAGES = 6`; `CHANGE = 1000`, `CHANGED = (1/20, 1/4)`, `MISREAD = (1/100,
1/20)`, `WINDOW = 500` and the log's weights, 3 and 1, read from
`drift/plan.py`; `NOTICES = 120`; `SIZE = 10`; `ASKS = 2`; `AT_A_TIME = 4`;
`MAX_TOKENS = 32000`; `STOP_AT = 8` dollars; the lines, 15, 17 and 18; §7's
digests and §1's counts.

```
model_drift/__init__.py
model_drift/plan.py       the gate and the constants
model_drift/material.py   the policies, the lists, the changes, their counts and digests
model_drift/texts.py      §13, over model_edit/texts.py's pieces
model_drift/loop.py       §3's loop, its memory and its check
model_drift/run.py        the smoke run and the sessions; the only module that spends
model_drift/gates.py      MD-g1 to MD-g4
model_drift/score.py      the rows and the readings
tests/test_model_drift.py
```

**The plumbing, in the same commit as the modules.**
- `model_drift` joins `CODE_ROOTS` in `harness/provenance.py` and the roots of
  the oracle scan. `texts.py`, `loop.py` and `run.py` are watched as the model's
  path. They carry the reviewer's queue by `PLAN_CORRECTIONS.md`'s one route.
- `model_drift/run.py` joins the guarded writers, and the partial files join
  `.gitignore`. It builds no client of its own.
- The README's table of writers, its dry runs, its tree and its table of tests
  gain their lines.

---

## 11. Definition of done

- [ ] The smoke run and the three sessions have records with `code_dirty` false.
      Sergi's sandbox leaves placeholder files in the root, which set
      `git_dirty`.
- [ ] `MD-g1` to `MD-g4` passed before any record was written.
- [ ] `results_model_drift/score.json`, with `_env`, and
      `results_model_drift/FINDINGS_MODEL_DRIFT.md`, which owns every figure,
      §0's on spent policies included.
- [ ] The suite green on 3.10 and 3.12.
- [ ] Every figure in prose names its surface: traffic, space or arrivals.
- [ ] `STATUS.md`: the scoreboard gains the `MD` thread, seven adjudicated rows
      and one reported, and *What this does not show* gains its limits.
      `tests/test_prose_tables.py` gains its record and its findings.
- [ ] `IDEAS.md`: what this opens, with the file's opening and status date, and
      *A model's repairs when the policy changes* struck as answered.
- [ ] This plan indexed in `README.md` and `CLAUDE.md` once it is signed and
      operative, and not before.
- [ ] Code, each record and this plan in separate commits, the plan and its
      signature alone in theirs.

---

## 12. What this plan cannot settle, declared before it runs

1. **Another model, another prompt, another provider.** One of each. A
   refutation is this model's under these texts.
2. **What the model would do without being told how a list can differ**, or that
   the policy may have changed. Every arm of it is told both.
3. **Whether the log helps by what it shows or by what it refuses** (§2.3).
4. **Another memory**: another window, one for each kind of memory, one that
   empties when a change is noticed, or a model that says which notices are old.
5. **More than one change, a small one or a gradual one**, and a reviewer who
   learns of it late. All are open for the free edits too.
6. **A reviewer who errs at scattered tickets.** `PLAN_DRIFT.md` found that kind
   the dearer for the free edit, and advised a paid plan to take this one.
7. **A change and a misreading at once.** No group has both, though the prompt
   says that both can be.
8. **What defends a list from a misread rule.** Nothing here does.
9. **What a manual would add**, or what a manual that kept the old policy would
   cost.
10. **Lists a loop grows or a model compiles.** These are a true list, or one
    with a few faults put in by a program, in one family.
11. **What the channel costs.** To hear half the errors a deployment would have
    to review half of its decisions, with somebody who knows of the change at
    once.

---

## 13. The texts the model reads

They are `PLAN_MODEL_EDIT.md` §13's, with what a list that can go out of date
needs. A signature adopts them. The package holds them, and `MD-g2` holds the
package to this section.

**The system prompt of `logged`.** `{domains}` and `{queues}` are filled as that
plan fills them. **`plain`'s is the same without the two paragraphs between
marks**, and the marks are in neither.

```
Eres el responsable de mantener la base de reglas de un sistema de triaje de
tickets. El motor simbolico decide con ella a que cola va cada ticket.

La base tendria que decidir como la politica vigente de la empresa, y puede que
no lo haga: pudo copiarse mal, y la politica puede haber cambiado despues. La
politica no la tienes delante. Las diferencias que puede haber son estas:

  - falta una regla, o sobra;
  - una regla es demasiado estrecha, o demasiado amplia;
  - una regla nombra una cola que no es la suya;
  - una regla esta en un puesto que no es el suyo.

La mayoria de las reglas estan bien.

Un revisor avisa de decisiones equivocadas y dice a que cola debe ir el ticket.
Habla por la politica vigente cuando llego el ticket, y puede que lea mal alguna
regla. Solo ve una parte: que nadie avise de un ticket no quiere decir que este
bien decidido.

Cada ticket lleva delante, entre parentesis, cuantos tickets hace que llego. Los
avisos se olvidan a los 500 tickets, y lo que se cambio por ellos se queda en la
base.

[REGISTRO]
Cada regla lleva detras, entre corchetes, cuantos de los ultimos 500 tickets
decidio sin que nadie avisara. Es un indicio de que acerto en ellos, y no dice si
la politica ha cambiado despues.
[/REGISTRO]

Tu tarea: escribir los cambios que la base necesita para decidir como la
politica, en los tickets de los avisos y en los que se les parecen. Un mismo
error suele estar detras de varios avisos: busca el error de la base, no solo la
forma de llevar un ticket a su cola. Un cambio demasiado estrecho deja el error
en los tickets parecidos. Uno demasiado amplio estropea decisiones que estaban
bien, y puede que nadie avise.

COMO APLICA EL MOTOR LA BASE

El motor aplica dos niveles:

  NIVEL 1, automatico: si el conjunto de casos que cubre una regla esta
  CONTENIDO en el de otra, la mas contenida gana. Las excepciones anidadas
  dentro de un caso general se ordenan solas.

  NIVEL 2, por el orden de la lista: cuando dos reglas se solapan sin que una
  contenga a la otra, gana la que aparece antes en la lista.

Un ticket que no casa ninguna regla queda sin decidir. Toda regla necesita al
menos una condicion: una regla por defecto lleva una que casan todos los tickets,
como severity gte 1.

ATRIBUTOS DISPONIBLES Y SUS DOMINIOS:
{domains}

severity: 1 = critica, 4 = baja.

COLAS:
{queues}

OPERADORES: eq, neq, lte, gte, in
  - lte y gte SOLO sobre severity y prior_tickets_30d
  - in requiere una lista de valores del dominio

COMO SE ESCRIBE UN CAMBIO

Cada cambio escribe una regla entera y dice que puesto ocupa:

  - "replaces": el identificador de la regla a la que sustituye, o null si la
    regla es nueva.
  - "before": el identificador de la regla justo encima de la cual se pone, o
    null. Con null, la regla se queda en el puesto de la que sustituye, y si es
    nueva va al final de la lista.

Para mover una regla, sustituyela por ella misma y di encima de cual va. Para
quitarla, escribe null en "rule" y su identificador en "replaces". Los
identificadores son los de la base que se te muestra. Si un cambio sustituye a
una regla, su identificador pasa a nombrar a la nueva en los cambios siguientes;
si la quita, deja de valer.

Una regla que fija los ocho atributos es un parche de un aviso anterior, para un
solo ticket. Puedes sustituirla si encuentras el error que hay detras.

El motor prueba tus cambios uno a uno, en el orden en que los escribes. Aplica un
cambio solo si gracias a ese cambio algun ticket de los avisos que ves pasa a ir
a su cola, y ninguno que ya iba a la suya deja de ir. Si no, lo descarta.
[REGISTRO]
Tambien lo descarta si cambia demasiadas decisiones de las que nadie aviso, entre
los ultimos 500 tickets: mas de tres por cada aviso que arregla, o mas de una si
el ticket de ese aviso estaba sin decidir.
[/REGISTRO]

Responde UNICAMENTE con un objeto JSON, sin markdown, sin preambulo:

{
  "changes": [
    {"rule": {"conditions": [{"attr": "...", "op": "...", "value": ...}],
              "action": "<cola>"},
     "replaces": "<identificador, o null>",
     "before": "<identificador, o null>",
     "note": "<una frase>"}
  ]
}
```

**What it changes in the closed plan's prompt:**
- the list may also be out of date, a rule may be left over, and the reviewer
  may misread one, where that text said *"Nunca se equivoca"*;
- the ages of the tickets, and what is forgotten;
- how to take a rule out;
- the two marked paragraphs, for the log.

**The first message.** The second paragraph is left out while no earlier notice
is remembered. The counts between brackets are `logged`'s alone.

```
BASE ACTUAL, en el orden de la lista:
  R01: SI customer_tier eq "business" AND prior_tickets_30d gte 3 ENTONCES COLA_3 [41]
  ...

TICKETS DE AVISOS ANTERIORES, que la base ya manda a su cola:
  (hace 212) {<ticket>} -> COLA_5
  ...

AVISOS NUEVOS, de tickets que la base decide mal:
  (hace 87) {<ticket>} va a COLA_3, por R12. Debe ir a COLA_5.
  (hace 31) {<ticket>} queda sin decidir: no casa ninguna regla. Debe ir a COLA_2.
  (hace 0) {<ticket>} queda sin decidir: chocan R03 y R07. Debe ir a COLA_2.

Escribe los cambios que hagan falta, y ninguno mas.
```

- **A ticket, a rule and what the list decides** are written as that plan writes
  them. A rule's count comes after it, between brackets, and a ticket's age
  before it, between parentheses: how many arrivals ago it came.
- **An arriving ticket's own row** is shown with the rules, as there, since the
  model may replace it or take it out.

**The second message**, after the first and the model's answer to it.

```
Se ha aplicado el cambio 1.

Descartados:
  - el cambio 2: no hace que ningun ticket de los avisos pase a ir a su cola.
  - el cambio 3: cambia 47 decisiones de las que nadie aviso, y arregla 6.

BASE ACTUAL, en el orden de la lista:
  ...

AVISOS NUEVOS que la base sigue decidiendo mal:
  ...

Escribe otros cambios, con el mismo formato y los identificadores de esta base.
```

Its first line and the reasons a change is refused are that plan's, and one is
new: *cambia N decisiones de las que nadie aviso, y arregla M*. In `logged` the
rules carry their counts again.
