# PLAN_REWRITE — repair a grown list, or write it again

> **[CLOSED 2026-12-30] Executed in full, with §0 signed.** Sergi signed §0 on
> 2026-12-30, before any figure of its rows existed. The sample, the smoke run,
> the three passes and the stage ran that same day, each launched by the agent at
> Sergi's word, and the five rows were read from them.
> - **`RW-a`, `RW-b` and `RW-d` hold.** `RW-d`'s hold was the drafter's bet.
> - **`RW-c` and `RW-e` are refuted.**
> - `RW-f` is reported. No verdict is thin.
>
> **The figures are owned by
> [`results_rewrite/FINDINGS_REWRITE.md`](results_rewrite/FINDINGS_REWRITE.md)**,
> and no result is to be read off this file. §0's figures are of closed answers and
> of bases kept out of the plan, and stand as what the drafter had seen. The
> scoreboard is in [`STATUS.md`](STATUS.md).
>
> **Of *What it would change*, these outcomes apply.**
> - **`RW-a` holds**, so patching at each notice is the thing to do with a grown
>   list, and a rewriting from the same traffic is not worth its calls.
> - **`RW-b` holds**, so the repair has a free second step: a program that reads
>   the repaired list's own decisions and writes them as a new list.
> - **`RW-c` is refuted and `RW-d` holds**, so a model has nothing to add to a
>   repaired list that a decision tree does not add for nothing.
>
> **Four of the five verdicts were the ones §0 expected.** One went otherwise, and
> one reading bears on another. The findings give both.
> - **`RW-e` was to hold.** The tree recalled less of the rarest queues on most of
>   the lists, and not on as many as the line asked. Its refutation does not make
>   the free step safe for them.
> - **`again` has no free twin in the rows**, as §0 says. The one `RW-f` reads, the
>   tree fitted to the untouched list and its notices, ended above it.
>
> **The status line immediately below says `unsigned`.** That was this file's
> status while it was drafted, and it has been false since the signature. The
> line is kept unedited and this banner is its correction. The banner touches no
> line of §0, adds no signature line, and travels alone.

**Status: drafted by Claude on 2026-12-30, unsigned.** It rests on counts, on
closed records and on rehearsals over bases kept out of the plan. The same day, at
Sergi's word, the package `rewrite/` was written on §2 as the drafter recommends
it. Its blocking checks have run: `RW-g1` to `RW-g3` pass, and `RW-g4` waits for
the signature. Writing it corrected this draft in the places §7 lists, and in no
row, line, figure, text or digest. Under hard rule 2 of `CLAUDE.md` a model may
draft a band and may not sign it. **No call is made, nothing is scored and no
record is written until Sergi has signed §0**, in a commit of its own, staged by
name.

**This plan exists because a closed plan left two ways out and compared neither.**
- **`PLAN_GROWN.md`** closed on 2026-12-29. On twelve lists that this project's
  loops had grown, a model paid to repair them did not beat the free edits. By
  that plan's own terms such a list is then to be repaired by the free edit, or
  written again.
- **`IDEAS.md` keeps the question**: *"By the plan's own terms a grown list is to
  be repaired by the free edit or written again, and nothing sets the two side by
  side."*
- **Outside this tree the question is old.** Kang, Preston and Compton patched a
  rule base error by error with simulated experts, and set it beside an inducer
  trained again on every case so far. The errors were comparable, the inducer
  *"marginally outperforms"* after many cases, and its base was always smaller
  ([KAW 1998](https://ksi.cpsc.ucalgary.ca/KAW/KAW98/kang), read for this draft).
  Their inducer had every case's label. A deployment hears only what somebody
  complains about.

**What this plan asks.** A grown list has served 2,000 arrivals, and a reviewer
has complained about some. Is it better to have patched it at each complaint, or
to write the whole list again at the end? And once it is patched, is there
anything to gain by writing it again, by a model or by a program?

**What it would change.**
- **If `RW-a` holds**, patching at each notice is the thing to do with a grown
  list, and a rewriting from the same traffic is not worth its calls.
- **If `RW-a` is refuted**, a grown list can be thrown away once its complaints
  are in, and the loops' growing is worth little beyond the notices it draws.
- **If `RW-b` holds**, the repair has a free second step: a program that reads the
  repaired list's own decisions and writes them as a new list. **If `RW-e` holds
  too**, that step pays with the rarest queues, and no deployment should take it
  without a guard on them.
- **If `RW-c` holds**, the calls of the closed repairs were spent at the wrong
  moment: a model earns more once, at the end, than at every tenth notice.
- **If `RW-c` is refuted and `RW-d` holds**, a model has nothing to add to a
  repaired list that a decision tree does not add for nothing.

**None of the rows' figures exists.** `checked`'s on these lists do. They are
published, and §0 says what that makes of the rows.

---

## 0. Predictions — bands and refutation lines

Drafted, unsigned. One row is one event. **A band's edge is its own refutation
line**, so nothing can fall between a hold and a refutation.

**The words the rows use.** §3 defines each exactly.
- **A list** is rules in an order. It decides as rung 2's engine would: a rule
  inside another wins, and between two that cross, the earlier.
- **A grown list** is a loop's last base put in an order that keeps everything
  the base decided. The twelve are `PLAN_GROWN.md`'s.
- **A run** goes over the frozen corpus's 2,000 arrivals in their order.
- **A notice** names the right queue of one arriving ticket. It comes at every
  arrival the list leaves undecided, and at about half of those it decides
  wrongly. The reviewer never errs.
- **By traffic** means that each of the 134,400 combinations weighs its
  probability under `harness/domain.py`'s sampling distribution.
- **A list's figure under an arm** is the sum of its two runs. One arm ends above
  another on a list when its sum is strictly larger. A tie counts against the
  claim.

**The arms.** Each runs on each list twice, under the two draws of the channel
its loop did not grow under: twenty-four runs an arm.

| arm | what serves the arrivals | who writes the last list | from what | cost |
|---|---|---|---|---|
| `checked` | the list, repaired at every notice | nobody writes it again | — | free |
| `again` | the grown list, untouched | the model, once, after the last arrival | that list, how many decisions each rule made in silence, and every notice | calls |
| `after` | the list `checked` repairs | the model, once, after the last arrival | `checked`'s last list, the same counts and the notices `checked` heard | calls |
| `tree` | the list `checked` repairs | a decision tree, with no model | what `checked`'s last list decides at the 2,000 arrivals | free |

- **`checked` is `PLAN_DRIFT.md`'s arm**: `PLAN_EDIT.md`'s edit behind
  `PLAN_SELFCHECK.md`'s check, with a memory that never ends. It is the best free
  repair the tree has on these lists.
- **`tree` is `PLAN_STUDENTS.md`'s**, called and not changed.
- **A model's run asks three times.** Its figure is that of one answer, picked
  without the truth: the one that agrees best with the run's own log (§3).
- **A list written again gets a row on top for each noticed ticket it would not
  send where the reviewer said.** So every arm ends deciding what it was told.

| id | claim | statistic, with its denominator | band | refuted by |
|---|---|---|---|---|
| **RW-a** | **Repairing a grown list at each notice ends above writing it again from the same arrivals.** | by traffic, of the 12 lists, those where `checked` ends above `again` | **≥ 10 of 12** | **≤ 9** |
| **RW-b** | **A program that writes the repaired list again, from its own decisions, ends above the repair.** | by traffic, of the 12 lists, those where `tree` ends above `checked` | **≥ 10 of 12** | **≤ 9** |
| **RW-c** | **A model that writes the repaired list again ends above the repair.** | by traffic, of the 12 lists, those where `after` ends above `checked` | **≥ 10 of 12** | **≤ 9** |
| **RW-d** | **The program's list ends above the model's.** | by traffic, of the 12 lists, those where `tree` ends above `after` | **≥ 10 of 12** | **≤ 9** |
| **RW-e** | **The program's list pays with the rarest queues.** | by traffic, of the 12 lists, those where `tree` recalls less than `checked` of `ONCALL_ESCALATION` and `SECURITY_INCIDENT`, taken together | **≥ 10 of 12** | **≤ 9** |
| **RW-f** | *Reported, not adjudicated.* **What reading the rows needs.** | §9's readings: every run under every arm, all three answers and the pick, each kind of loop apart, the space and the arrivals, each rare queue, the lists' lengths, what a rewriting puts right and breaks, what serving the untouched list cost, and the calls | — | — |

**Signed by Sergi: Sergi Parpal (date: 2026-12-30)**

**A verdict is labelled *thin*** when one list would turn it: 10 or 9 of 12. The
label changes no verdict.

**A row is read on the finished runs of every arm it names**, two a list.
- **An ask is valid** when its answer came from the pin, ended `stop`, held a
  list of rules, and at least one of them can be installed. Another is asked
  again, twice at most.
- **A run whose three asks all stay invalid keeps the list it was asked about**,
  as a deployment would: the grown one in `again`, `checked`'s in `after`.
- **If that happens in more than two runs of an arm**, the rows that name the arm
  have no value, and neither hold nor are refuted.

**What a hold says and what a refutation says.**
- **`RW-a`** holding says which of the two ways ends better by traffic, on most
  of these lists, for this model and this text. It does not say that nobody could
  write the list again better. Refuted, `again` may still lose more lists than it
  wins.
- **`RW-b`** holding says that a repaired list's decisions at the arrivals hold
  more than the list itself carries to the rest of the traffic. It is no evidence
  of anything learnt from the reviewer: `tree` hears nothing that `checked` did
  not.
- **`RW-c` and `RW-d`** read the same `after`. Both can fail together, if the
  model and the program each win some lists.
- **`RW-e`** holding is a cost, not a success. The two queues are 0.0165 of the
  traffic, so a list can lose them and still gain in `RW-b`.

**`RW-b` and `RW-e` were chosen on a rehearsal, and their holds say so.** The
drafter tried several learners on bases kept out of this plan, below. One beat
the repair every time, and lost the rarest queues doing it. These two rows were
written for that. A hold says that the reading carries to twelve other lists of
the same kind, and no more. The scoreboard is to mark them so.

**One side of three rows is already published.** `checked`'s twenty-four figures
are in `results_grown/score.json`, and the drafter has read them (§1). The lines
were set with them in view, and no line rests on where one of those figures lies.
What nobody has seen is `again`, `after` and `tree` on these lists.

**What a count over these twelve can support.** `PLAN_GROWN.md` §0 says it, and
it holds here unchanged.
- **They are twelve runs of three loops**, grown by one model from one policy over
  one stream of arrivals. Two of them share more of what they get wrong than
  chance would give. So they are fewer than twelve cases.
- **10 of 12 is the fewest wins a fair coin reaches less than one time in
  twenty**, 0.019, where 9 comes up 0.073 of the time. That is arithmetic for
  independent lists, and for these it is a bound to be read kindly.
- **An arm that wins nine lists in ten holds its row 0.89 of the time**, one that
  wins 0.85 of them 0.74, and one that wins three in four 0.39. A refutation by
  one is weak evidence.
- **No row bands a median.** `RW-f` gives the medians, each loop apart, and every
  row without each of the three.

**How each arm's memory ends**, as `PLAN_DRIFT.md` asks every later plan to say.
Nothing is forgotten here: the policy stands still, and every arm remembers its
whole run.

**Who had the label**, as `CLAUDE.md` asks of a plan that sets a baseline.
- **Every arm hears the same reviewer under the same draw.** What it hears
  depends on the list that serves, so the arms do not hear the same notices.
- **`again` hears more.** The untouched list errs more, so 130 to 284 distinct
  tickets are noticed in a run, where `checked` hears 53 to 117. That leans
  towards `again`, and against `RW-a`.
- **`tree` and `after` rest on what `checked` heard**, and hear nothing more.
- **The model reads the queues' real names**, and no program can use a name. One
  such as `SECURITY_INCIDENT` says something of the policy.
- **The model is told the ways a list can differ from its policy.** The programs
  are told nothing.
- **Nine of the twelve loops had labels too**, by the same channel under another
  draw. No arm is handed them, or the catalogue those loops had read (§2.4).
- **The channel reads the truth at every arrival**, to tell which decisions the
  reviewer would dispute.

**What the drafter had already seen**, declared so that the signature is
auditable.
- **The hidden policy's rules**, many times. No text of §13 uses them.
- **The records of the twelve loops and of `PLAN_GROWN.md`**, readings included,
  with every figure of its arms on these lists.
- **What a compile from the labels alone does, from closed records.** This is why
  it is no arm. `PLAN_CORRECTIONS.md` and `PLAN_RANKED.md` had asked this model
  to write a whole base from everything its loop had been told, three times for
  each of nine of these lists, with the catalogue and 173 to 235 labels. Those
  answers had been read over the space. For this draft they were read by traffic:

  | list | its three answers | `checked`, its two runs |
  |---|---|---|
  | `corrections/l_r1` | 0.8536 · 0.7952 · 0.9453 | 0.9493 · 0.9600 |
  | `corrections/l_r2` | 0.7759 · 0.7866 · 0.9078 | 0.9596 · 0.9499 |
  | `corrections/l_r3` | 0.8200 · 0.8808 · 0.7836 | 0.9611 · 0.9551 |
  | `ranked/l_r1` | 0.7860 · 0.8307 · 0.8683 | 0.9576 · 0.9500 |
  | `ranked/l_r2` | 0.8991 · 0.9458 · 0.9041 | 0.9577 · 0.9560 |
  | `ranked/l_r3` | 0.9112 · 0.9148 · 0.8201 | 0.9508 · 0.9507 |
  | `ranked/k_r1` | 0.9034 · 0.8555 · 0.7589 | 0.9697 · 0.9635 |
  | `ranked/k_r2` | 0.8747 · 0.8247 · 0.9569 | 0.9598 · 0.9510 |
  | `ranked/k_r3` | 0.9423 · 0.8420 · 0.8776 | 0.9572 · 0.9616 |

  - **Of the twenty-seven, one ends above one of `checked`'s two runs** on its
    list, and none above both. The best of each three has quartiles 0.892, 0.915
    and 0.946.
  - **So `IDEAS.md`'s own form of the question is answered**: the notices,
    compiled once at the end, lose to the repair. `again` gives the model what
    those asks lacked, the list and what it decided in silence.
- **The pick, on those answers.** Scored by the log of this plan's runs, as §3
  does, the pick was the best of the three in all 18 pairs of a list and a draw,
  for `again`'s log and for `after`'s. `checked`'s own list scored above every
  answer in all 18 under its own log.
- **Learners with no model, on 27 bases kept out of this plan**: the last bases of
  `PLAN_CORRECTIONS.md`'s arm N and of the loops of `PLAN_REUSE.md`,
  `PLAN_MANUAL.md`, `PLAN_BLIND.md`, `PLAN_OVERLAP.md` and `PLAN_AUTHORSHIP.md`,
  each under the first of its two draws. By traffic, in quartiles:

  | who writes the last list | from what | right | above `checked`, of 27 |
  |---|---|---|---|
  | nobody, untouched | — | 0.381 · 0.476 · 0.517 | 0 |
  | `checked` | its notices, one at a time | 0.914 · 0.925 · 0.934 | — |
  | the inducer of `PLAN_ILP.md` | the untouched list's notices | 0.574 · 0.647 · 0.711 | 0 |
  | the tree | the same | 0.605 · 0.658 · 0.744 | 1 |
  | the tree | the untouched list's decisions, put right by its notices | 0.750 · 0.797 · 0.820 | 0 |
  | the inducer | the notices `checked` heard | 0.573 · 0.661 · 0.726 | 0 |
  | the tree | the same | 0.692 · 0.738 · 0.797 | 1 |
  | **the tree** | **what `checked`'s last list decides at the arrivals** | **0.940 · 0.947 · 0.955** | **27** |

  - **No program that writes from the notices comes near the repair.** So
    `again` has no free twin in the rows, and `RW-f` reports the best of them.
- **The last line is this plan's `tree`, but for its rows.** It was then run
  whole, on the same bases under their other draw, and on `PLAN_MODEL_EDIT.md`'s
  twenty copies of the hidden policy with six damages:

  | bases | arm | right, by traffic | right, over the space | the two rarest queues | rules, median |
  |---|---|---|---|---|---|
  | 27 grown | `checked` | 0.922 · 0.934 · 0.945 | 0.563 · 0.714 · 0.764 | 0.356 · 0.550 · 0.621 | 63 |
  | 27 grown | `tree` | 0.945 · 0.954 · 0.963 | 0.621 · 0.668 · 0.704 | 0.282 · 0.452 · 0.529 | 91 |
  | 20 copies | `checked` | 0.972 · 0.982 · 0.990 | 0.865 · 0.944 · 0.973 | 0.806 · 0.943 · 1 | 34.5 |
  | 20 copies | `tree` | 0.971 · 0.978 · 0.981 | 0.738 · 0.763 · 0.769 | 0.558 · 0.592 · 0.602 | 74.5 |

  - **It ended above `checked` on all 27 grown bases, under both draws**, by
    0.0006 to 0.0483.
  - **What it adds shrinks as the repair gets better.** Where `checked` ended
    between 0.945 and 0.97, as in all but three of its runs on this plan's lists,
    it added 0.0006 to 0.0103, in ten runs of ten. On the copies, where `checked`
    ends higher still, it won 7 of 20.
  - **It loses the two rarest queues** on 23 of the 27 and on all 20 copies.
  - **It loses over the space**, where every point weighs the same: in this table
    it was above `checked` on 9 of 27 and 2 of 20.
- **No answer of this model to any text of this plan**, and no tree fitted to
  anything decided on the twelve lists.

**What the lines ask for.** The hidden policy's own list, with some of its rules
damaged by `PLAN_EDIT.md`'s kinds, sixty draws of each. By traffic:

  | rules damaged | right | above 0.955, of 60 |
  |---|---|---|
  | 1 | 0.970 · 0.989 · 0.996 | 46 |
  | 2 | 0.925 · 0.968 · 0.983 | 36 |
  | 3 | 0.848 · 0.926 · 0.970 | 18 |
  | 4 | 0.815 · 0.889 · 0.951 | 12 |
  | 6 | 0.775 · 0.827 · 0.888 | 4 |

- **0.955 is `checked`'s median on the twelve lists.** To end above it, a model
  that writes the whole list again has to come within one or two rules of the
  policy, of its 29, without having read it.
- **The table prices the line. It is no forecast** of what a model will write.

**What the drafter expects, written down so that the scoreboard can score it.**
**`RW-a`, `RW-b`, `RW-d` and `RW-e` hold, and `RW-c` is refuted.** **The bet is
`RW-d`.**
- **Why `RW-a` holds.** With a catalogue and as many labels, this model ended
  above the repair once in twenty-seven. The list and its counts are new here,
  and three quarters of what the list decides is right. But the line is within
  two rules of the policy. The drafter gives it four chances in five.
- **Why `RW-b` holds.** It held on 27 bases of 27 under both draws, the ten runs
  that ended where these twelve lists do among them. What speaks against it is how
  little it added there: such a gain is one unlucky branch wide.
- **Why `RW-c` is refuted.** `checked`'s list already decides every notice, so the
  model reads a list with nothing visibly wrong. Whatever it writes from memory of
  a hundred rules can lose what no notice speaks for. It would be a surprise the
  other way, and the drafter gives that one chance in six or seven.
- **Why `RW-d` holds, by little, and why it is the bet.** Both read the same
  repaired list, and one costs nothing. **What speaks against it is the three
  short lists** of the impasse loop, which were written with the policy's text in
  the prompt. There `PLAN_GROWN.md`'s model won its clearest wins. If `after`
  takes those three, the row is refuted. The drafter gives it a little better than
  even.
- **Why `RW-e` holds.** 23 of 27. A tree pruned by how often it errs has little
  reason to keep a leaf for a queue that brings a handful of tickets. At that rate
  the row would hold 0.74 of the time.
- **The record argues against comfort.** On `STATUS.md`'s scoreboard 106 of 285
  adjudicated rows were refuted.

---

## 1. What is bought, the material, and what it costs

**The material**: `PLAN_GROWN.md` §1's twelve lists and draws, unchanged. What
each arm's message holds was counted by building it, without scoring anything.
`checked`'s runs there are its published ones, played again.

| list | rules | draws | tickets noticed, untouched | `checked`: rules | tickets it heard of | `again`, characters | `after`, characters |
|---|---|---|---|---|---|---|---|
| `corrections/l_r1` | 106 | r2 · r3 | 172 · 201 | 114 · 114 | 56 · 71 | 53,565 · 60,453 | 26,316 · 29,353 |
| `corrections/l_r2` | 124 | r1 · r3 | 233 · 227 | 129 · 132 | 92 · 103 | 70,957 · 69,441 | 35,655 · 38,364 |
| `corrections/l_r3` | 102 | r1 · r2 | 210 · 205 | 110 · 112 | 104 · 94 | 62,963 · 61,737 | 35,802 · 34,279 |
| `ranked/l_r1` | 107 | r2 · r3 | 229 · 242 | 113 · 114 | 89 · 102 | 67,330 · 70,314 | 32,619 · 35,671 |
| `ranked/l_r2` | 119 | r1 · r3 | 203 · 208 | 124 · 128 | 83 · 108 | 62,542 · 63,780 | 32,358 · 38,499 |
| `ranked/l_r3` | 117 | r1 · r2 | 177 · 172 | 124 · 123 | 87 · 72 | 56,103 · 54,939 | 33,468 · 30,146 |
| `ranked/k_r1` | 91 | r2 · r3 | 134 · 130 | 95 · 97 | 53 · 68 | 43,279 · 42,281 | 22,896 · 26,396 |
| `ranked/k_r2` | 86 | r1 · r3 | 149 · 142 | 93 · 97 | 65 · 83 | 46,117 · 44,518 | 25,389 · 30,088 |
| `ranked/k_r3` | 89 | r1 · r2 | 147 · 154 | 97 · 93 | 59 · 62 | 45,904 · 47,626 | 24,791 · 24,305 |
| `reasoned_loop/i_r1` | 35 | r2 · r3 | 239 · 243 | 48 · 47 | 85 · 84 | 60,413 · 61,385 | 24,049 · 23,766 |
| `reasoned_loop/i_r2` | 25 | r1 · r3 | 272 · 284 | 43 · 46 | 115 · 115 | 66,879 · 69,714 | 30,126 · 30,847 |
| `reasoned_loop/i_r3` | 16 | r1 · r2 | 180 · 192 | 36 · 38 | 79 · 117 | 44,194 · 47,056 | 22,297 · 30,749 |

- **In `again` every noticed ticket is still decided wrongly**, since nothing was
  repaired. **In `after` every one is already decided right.** So each message
  holds one of the two sections of §13, and no run holds both.
- **How far the lists are from right**, by traffic, in quartiles over the
  twenty-four runs: untouched 0.743, 0.779 and 0.818; `checked` 0.950, 0.955 and
  0.960. From `results_grown/score.json`.
- **What `again` costs while it waits.** The untouched list serves the whole
  stream: 1,586.5 arrivals of 2,000 decided right in the median run, against
  `checked`'s 1,832. No row reads it, and `RW-f` does.
- **The rarest queues weigh little**: `ONCALL_ESCALATION` is 0.0045 of the traffic
  and `SECURITY_INCIDENT` 0.0120. By traffic `checked` recalls 0.484, 0.509 and
  0.557 of the two together.

**What is bought: 144 answers and a smoke run.** Twelve lists, two draws, two
arms and three asks.
- **What an ask reads.** The prompt of §13 with a message of the table is 16,000
  to 26,000 tokens in `again` and 9,000 to 15,000 in `after`, at the closed asks'
  2.9 characters a token.
- **What it writes.** The nine closed sessions' asks with all their labels made 31
  attempts, which wrote 23,598 tokens on average. Four of the 31 were cut at their
  budget of 32,000. This plan gives an answer 64,000 (§2.8).
- **The price.** DeepInfra's fp8 endpoint was listed at $0.09 a million read and
  $0.18 written on 2026-12-30, and `PLAN_GROWN.md` had priced it at $0.06 and
  $0.22. At the dearer of each, an ask of `again` is $0.0072 and one of `after`
  $0.0062. **So the three passes cost about $1**, and perhaps half as much again
  if the answers run longer than those. If every answer ran to 64,000 tokens they
  would cost $2.25.
- **The time.** Those asks took 184 seconds in the median and 443 at most. Six at
  a time, the three passes take one and a half to two hours.

**What is free**: the material, `checked`, `tree`, the checks and the scoring. A
tree fitted to 2,000 decisions took half a minute on a busy machine.

---

## 2. The choices that have to be made at signature time

Nine. The drafter recommends an answer to each but the last. Signing §0 adopts
the choices as they stand here unless the signature line says otherwise.

### 2.1 `PLAN_GROWN.md`'s twelve lists and draws — the drafter recommends them

- **For.** The question is about these lists. `checked` and the closed plan's
  `model` stand beside at no cost, on the same runs.
- **Against.** `checked`'s figures are known (§0). And they are three loops of one
  policy, once more.
- **The alternative** is the 27 bases kept out of that plan. They start below two
  thirds right, and the drafter has rehearsed on all of them.

### 2.2 The model writes at the end, from two places — the drafter recommends it

- **`again` and `after` part what the closed record leaves together**: whether a
  rewriting can replace the repair, and whether it can add to it.
- **Without `after`** the plan costs half, and a held `RW-a` would say nothing of
  a model that starts from the repaired list.
- **The alternative of writing again in the middle**, say at arrival 1,000 and
  repairing from there, is a loop with two tools. It is worth a plan if `RW-c` or
  `RW-b` holds.

### 2.3 No arm that compiles from the labels alone — the drafter recommends it

- It is `IDEAS.md`'s own form of the question, and closed records answer it (§0).
  Buying it again would cost as much as an arm.

### 2.4 No manual, no catalogue and none of the loops' labels — the drafter recommends it

- **For.** The repairs beside it have none. The closed repair plans gave their
  models none, so `after` can be set beside `PLAN_GROWN.md`'s `model`.
- **Against.** A deployment would hand a model whatever it has. The catalogue
  would help `again` where a queue has no notice.
- **The alternative**, the catalogue in both arms, would leave no telling what the
  list and the notices are worth.

### 2.5 Three asks, and a pick that reads no truth — the drafter recommends it

- **Why three.** One prompt's answers are far apart: on the closed asks the three
  of a list differed by 0.100 in the median, and by 0.150 at most.
- **Why a pick.** A deployment can score each answer by its own log for nothing.
  On closed answers the pick was the best of three in 18 of 18 (§0).
- **It favours the model.** `tree` is one list and `checked` another, with no
  second try. That leans against `RW-a` and `RW-d`, and for `RW-c`.
- **The alternatives** are one ask, at a third of the cost, and the median of
  three, which no deployment could take.

### 2.6 The tree is fitted to decisions, not to notices — the drafter recommends it

- **What it is.** The repaired list labels the 2,000 arrivals, right or wrong, and
  the tree learns those labels. No truth enters but what the notices put there.
- **Why it may help.** A repair acts where a ticket arrived. So a repaired list
  decides the arrivals better than the traffic: on the 27 bases 1,926 of 2,000
  right in the median, 0.963, beside 0.934 (§0's second table). A learner may
  carry some of that to the tickets around them. That is a guess, and no row tests
  it.
- **The alternatives** were tried on the bases of §0, and lost.

### 2.7 A row for the rarest queues — the drafter recommends it

- **For.** `RW-b` alone would recommend a step whose cost the drafter already
  suspects.
- **Against.** `SECURITY_INCIDENT` is most of the two by traffic, and a queue
  with two or three notices a run is read on little. `RW-f` gives each apart.

### 2.8 The model, its pin, the budget, the ceiling and the passes — the drafter recommends them

- **The model** is the loops' own, `deepseek/deepseek-v4-flash`, on DeepInfra's
  fp8 endpoint with fallbacks off, by the rule agreed on 2026-11-06. No figure is
  set beside Baidu's records, so there is no bridge. Reasoning is on at high
  effort.
- **64,000 tokens an answer.** Four closed attempts of 31 were cut at 32,000. The
  endpoint allows more than this plan asks for.
- **Three passes.** Each asks every run of both arms once, in an order seeded in
  §10, so the arms share the hours.
- **Six at a time**, through `harness/ask_pool.py`. These are asks and not loops:
  no answer changes a later prompt. If the smoke run meets a refusal for the rate
  at that pace, the passes go one ask at a time. An ask's seconds are read at the
  pace it was asked at.
- **A ceiling of four dollars.** Every answer's tokens are added up at $0.09 a
  million read and $0.22 written. At four dollars no new ask starts.

### 2.9 Who launches the passes, and the name

- **Who launches them — the agent**, as Sergi said on 2026-12-30, once §0 is
  signed. It has done so for every paid plan since `PLAN_CHANNEL.md`, through a
  supervisor detached from its harness.
- **The name.** `PLAN_REWRITE.md`, rows `RW-a` to `RW-f`, package `rewrite/`,
  records in `results_rewrite/`. `RW` names no thread. The naming is Sergi's to
  overrule.

---

## 3. The arms, the messages and the pick, exactly

**What closed plans define stays as they write it**, and is not written again
here.
- **`PLAN_EDIT.md` §3**: what a list decides, the channel, the traffic and a
  ticket's own row.
- **`PLAN_GROWN.md` §3**: a grown list, and the draws.
- **`PLAN_DRIFT.md` §3**: `checked`. **`PLAN_SELFCHECK.md` §3**: its log.
- **`PLAN_STUDENTS.md` §3**: the tree, its splits, its pruning and its rules.

**A run's log.** An arrival leaves one entry: the ticket, and one of three
things.
- **Silent**: the list decided it and nobody complained. The entry keeps the queue
  it was sent to.
- **Noticed, decided**: the list sent it elsewhere, and the entry keeps the
  reviewer's queue.
- **Noticed, undecided**: the same, where the list decided nothing.

**Two arrivals leave none**, as in the log the closed plans keep, which the
package calls.
- **One whose ticket is noticed again later.** The last notice stands for them
  all. That happens in `again` alone, where nothing puts a ticket right.
- **One whose ticket already has its own row in `checked`'s list**, and is decided
  in silence. The row decides it whatever the rules do.

`again` reads the log of the untouched list serving all 2,000 arrivals. `after`
reads the log of `checked`'s run, whose list changes as it serves.

**A rule's count**, in the brackets of §13: the silent entries whose ticket the
rule decides in the list shown, and sends where the entry says.

**The tickets in a message**, one for each distinct noticed ticket, in the order
of its first notice, with its queue. A ticket the list shown sends elsewhere is
listed as decided wrongly, with what the list does with it. One it sends there is
listed as already right.

**A list written again.**

```
the answer's rules in the answer's order, each validated as rung 2 validates one;
    those it refuses are left out, and so is one that no ticket can match
then, for each noticed ticket the list does not send where the reviewer said:
    the ticket's own row, on top, for that queue
```

**The pick**, among a run's valid answers, each read as written, before its rows:

```
score = the silent entries the answer sends where the entry says
      + 3 x the noticed, decided entries it sends where the reviewer said
      + the noticed, undecided entries it sends there
the highest score; of equals, the first asked
```

- **The weights are `PLAN_SELFCHECK.md`'s**: half of the errors are heard, so one
  notice speaks for three times what a silent decision does.

**`tree`**, for a run of `checked` whose last list is `L`:

```
the 2,000 arrivals L decides, each with the queue L sends it to
students/tree.py's `fit`, and `rules` of what it returns
then the rows, for the tickets that run noticed
```

**What is scored.** The exact share of the traffic a list decides right, as a
ratio of integers. `RW-e` reads the traffic of the two queues decided right, over
all of it that is theirs.

---

## 4. The reference figures, with the record that owns each

By traffic, on the twelve lists, as the last arrival leaves each. The rows that
name `checked` run it again, and its runs must come back as published.

| figure | value | owning record |
|---|---|---|
| untouched, quartiles of 24 runs | 0.743 · 0.779 · 0.818 | `results_grown/score.json` |
| `checked`, the same | 0.950 · 0.955 · 0.960 | the same |
| `checked_window`, the same | 0.940 · 0.951 · 0.956 | the same |
| `PLAN_GROWN.md`'s `model`, the same | 0.947 · 0.958 · 0.968 | the same |
| arrivals served right, median: untouched, `checked`, `model` | 1,586.5 · 1,832 · 1,860 | the same |
| the closed at-once answers with every label, quartiles of 27 | 0.820 · 0.868 · 0.908 | this plan, §0, from `results_corrections/` and `results_ranked/` |

---

## 5. Non-negotiable rules

`CLAUDE.md`'s own numbering, so that cross-references point at the right rule.

1. **Do not modify the frozen specification.** Nothing here touches it.
2. **Do not fill in or edit `PREDICTION.md`, and do not sign this plan.** A
   signed plan travels alone, staged by name, in its own commit.
3. **Do not parallelise the loop.** `checked`'s arrivals go strictly in order.
   The asks are no loop.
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
  `drift/`, `model_drift/`, `grown/` and `students/`, and the at-once asker.
- **B. No tree is fitted to a decision on the twelve lists, and no answer is
  scored, before the third pass is recorded.**
- **C. No outcome is read before then either.** The console, the log and the
  commits show counts, tokens and hours. They show no queue, no rule and no score.
- **D. What the reviewer says reaches the model by one route**, a notice. No
  module on its path names the truth.
- **E. A fault of the protocol that the smoke run shows** is corrected before any
  pass, by a dated amendment Sergi signs. What the model wrote there is not a
  fault of the protocol, and is not read for one.
- **F. The constants of §10 are fixed here** and pinned by tests.

---

## 6. Known traps

1. **Every arm ends deciding every notice as told**, by its rows. That is no
   evidence of anything, and only the traffic shows more.
2. **These arrivals are the ones the lists grew on.** The lists decide them better
   than the traffic, untouched and repaired alike.
3. **`again` and `checked` do not hear the same.** `again` hears two to three
   times as many tickets, on a list that serves worse. `RW-a` compares two ways of
   spending the same arrivals, not two readers of the same notices.
4. **`tree` copies what the repaired list gets wrong at the arrivals.** Its labels
   are that list's decisions. It can end above only where it spreads the right
   ones further.
5. **A gain by traffic can be a loss over the space**, and was in the rehearsal.
   The space counts tickets that hardly ever arrive. `RW-f` gives both, and
   neither chains to the other.
6. **The three impasse lists are of another sort**: 16 to 35 rules, written with
   the policy's text in the prompt. `RW-f` gives every row without them.
7. **A rewriting may copy.** An `after` that hands the list back as it was ties
   with `checked`, and a tie counts against `RW-c`. `RW-f` counts the rules each
   answer keeps as they were.
8. **An answer can come back cut**, and long lists make long answers. Each is
   counted and asked again.
9. **A valid answer can hold rules the engine refuses.** They are left out one by
   one, counted, and the rest is read.
10. **The pick is not the model's.** `RW-c` reads the best of three by the log.
    `RW-f` gives all three, their median, and the answer asked first.
11. **`checked`'s log is made of `checked`'s own decisions**, so it scores
    `checked`'s list above others by build. It picks among answers here. It does
    not decide whether to adopt one, and `RW-f` says what it would have said.
12. **The names tell the model something**, and tell the programs nothing.
13. **A model name on one endpoint can still be served by more than one build.**
    The attempts keep the provider, and the findings give the hours.
14. **The trigger reads the truth**, as in every channel loop.
15. **CI runs Python 3.10 beside 3.12.** Scores are compared as integers.

---

## 7. Blocking checks, before any record is written

All free. `python3 -m rewrite.ask --dry-run` runs them, spends nothing, writes
nothing, and prints no figure of the lists but §1's counts. **Any failure stops
the plan.**

- **RW-g1 — The material is the one counted here.**
  - The suite is green, run across processes as the pre-commit hook runs it.
  - The twelve records and lists give `PLAN_GROWN.md` §7's digests:

    | what | sha256 |
    |---|---|
    | the records | `2323296d9dd74e5777c5ae3a924770ddf94b59e05c5a041c80549c023ed189f6` |
    | the grown lists | `f94fb80bd0c8d9c31795213c701981d5b86650dbc60050172bdb5d58c7b52f8d` |

  - `checked`, played again on the twenty-four runs, comes back with its published
    traffic, integer for integer.
  - §1's counts come back: rules, tickets and characters.
- **RW-g2 — The texts and the request.**
  - The package's texts are §13's, character for character.
  - Every rule of the lists shown, written for the model, reads back as the same
    region, in eight conditions at most.
  - None of the policy's rules or names is in the prompt but the queues'.
  - The request is the loops', with their pin and §2.8's budget.
  - No module on the model's path names a truth, in a name or a string.
- **RW-g3 — The lists are read as §3 says.** On material already spent:
  - **`tree`, on the 27 bases and the 20 copies of §0's second table**, comes back
    with its quartiles and counts.
  - **The pick, on the closed at-once answers**, takes the best of three in 18
    pairs of 18, and those answers' shares of the traffic are §0's.
  - **The hidden policy, handed in as an answer**, decides the whole traffic
    right, and gets no row.
  - **An answer of no use** is what §0 says: an empty object, a list with no rule
    the engine takes, a rule whose operator the DSL refuses, a cut answer.
  - A fresh rung 2 engine decides every one of those lists as it was read.
- **RW-g4 — The signature** (§10).

**They have run on the package**, on Python 3.12 and on 3.10. They take two
minutes, most of it the suite.

**What writing the package corrected here**, on 2026-12-30 and before any
signature:
- **§3 said that every arrival leaves an entry in the log.** Two kinds leave none.
  The figures of §0 and §1 were already counted so. Under the other reading the
  pick is the same on the closed answers, 18 times of 18, and four of the
  forty-eight messages change by one silent decision in a bracket.
- **§3 did not say what becomes of a rule that no ticket can match.** Rung 2 would
  take it, and it would never decide.
- **§2.8 and §8 left out two terms of `harness/ask_pool.py`**: one ask at a time
  after a refusal for the rate in the smoke run, and failures counted in the order
  the asks come back.
- **§8's smoke check reads every attempt that reached the model**, and not the
  answers alone, and an answer of no use is not asked again there.
- **§9 did not say which of two answers is the median.** It is the lower.

---

## 8. The calls (gated on §0)

- **Stage A is free**: `python3 -m rewrite.sample` builds the 48 messages, writes
  their digests and §1's counts to `results_rewrite/sample.json`, and scores
  nothing.
- **The smoke run**, on two bases kept out of the plan, both under draw r2: the
  last base of `PLAN_CORRECTIONS.md`'s N r1 and that of `PLAN_MANUAL.md`'s level
  3, run 1. One ask an arm, four in all.
  - **Their messages are longer than the plan's in both arms**, 53,000 and 43,000
    characters in `after` and 125,000 and 93,000 in `again`, since those lists err
    more.
  - **It passes** if every attempt that reached the model came from the pin,
    reasoned and ended `stop`, and every answer held a list with a rule the engine
    takes. None is asked again. If it does not pass, nothing else starts (rule E).
  - **Its bills, read by generation id, price the passes.** It is two asks an arm,
    and the findings say so. The endpoint's listing also shows a flexible and a
    priority variant, so the run is read for which one served.
- **Three passes, one after another**: `pass1`, `pass2` and `pass3`, of 48 asks
  each. A pass is one record, `results_rewrite/pass<n>.json`. It keeps every ask
  with its messages' digest, its answer and reasoning, why it was invalid if it
  was, its seconds and `call_attempts` from `harness/call_record.py`.
- **A pass that dies keeps what it paid for.** Each answer goes at once to a
  git-ignored partial file, and the same command resumes there.
- **A call refused for the rate is waited out**, and five failed asks in a row, in
  the order they come back, stop the pass, as an outage.
- **A failed call is asked again with the same messages.** v1's retry message
  follows only an answer that holds no JSON.

```
PYTHONHASHSEED=0 python3 -m rewrite.sample
PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session smoke
PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session pass1    # then pass2, pass3
```

- **If the agent launches them** (§2.9), a supervisor detached from its harness
  runs the passes in that order. It commits each record alone through the
  pre-commit hook, with a message that shows no more than rule C allows. It never
  skips the hook, never overwrites a record, never pushes before Sergi asks for a
  pull request, and never merges.

---

## 9. Scoring (free)

`PYTHONHASHSEED=0 python3 -m rewrite.score` writes `results_rewrite/score.json`,
after `RW-g1` to `RW-g3` and once the three passes have records. If Sergi closes
them early, each run is read on the asks it has, and the findings say so.
`results_rewrite/FINDINGS_REWRITE.md` then owns every figure.

1. **It reads every answer again from the record**, writes each list, and holds a
   fresh rung 2 engine to it. If the engine decides otherwise the stage stops, and
   no row is read.
2. **It plays `checked` again and fits `tree`** on the twenty-four runs.
3. **It adjudicates `RW-a` to `RW-e`**, each with its label.

**`RW-f`, reported:**
- **Every run under every arm**: the traffic decided right, and the same over the
  space and the arrivals, beside the untouched list, `checked_window` and
  `PLAN_GROWN.md`'s `model`, from its record.
- **All three answers of each run**, with their scores by the log, which one was
  picked, whether it was the best, and the rows with the first answer and with the
  median one in its place, the lower where there are two.
- **Whether the log would adopt**: the picked answer's score beside that of the
  list it was written from.
- **The rows without each of the three loops**, and each loop alone, with the
  medians and the size of each win.
- **Each rare queue apart**, by traffic, under every arm, with how many of its
  tickets each run noticed.
- **What a rewriting puts right and what it breaks**, against the list it was
  written from, and where: at arrivals, or where no ticket arrived.
- **The lists**: how many rules, how many kept as they were, how many are the
  policy's own, how many rows had to be added, and the rules the engine refused.
- **What serving the untouched list cost**: arrivals decided right along the way.
- **Three free lists that no row names**: the tree over the untouched list's
  decisions put right by its notices, the tree over `checked_window`'s last list
  and the tree over that of `PLAN_GROWN.md`'s `model`.
- **The calls, the tokens, the bill and the seconds**, by arm.

---

## 10. The gate, and where the code lives

**The gate.** Every module of this plan that writes a record refuses while §0 is
unsigned, before it builds a client, measures or writes. It reads
`PLAN_REWRITE.md` and no other plan, and counts every line that starts with the
words *Signed by Sergi* in bold. The counting is `reuse/plan.py`'s, called. No
flag skips it. `--dry-run` runs `RW-g1` to `RW-g3`.

**Constants fixed here and pinned by tests**: the twelve lists and their draws,
read from `grown/plan.py`; `ASKS = 3`; `REASKS = 2`; `AT_A_TIME = 6`;
`MAX_TOKENS = 64000`; the seed of a pass's order, `PLAN_REWRITE/order/<n>`; the
log's weights, 3 and 1, read from `drift/plan.py`; `STOP_AT = 4` dollars and its
rates; the line, 10 of 12; the two runs of an arm that may keep their list; §7's
digests and §1's counts.

```
rewrite/__init__.py
rewrite/plan.py       the gate and the constants
rewrite/material.py   the runs, their logs, the counts and the tickets of a message
rewrite/texts.py      §13, over model_edit/ and model_drift/'s pieces
rewrite/lists.py      an answer's list, its rows, the pick and the tree
rewrite/sample.py     Stage A
rewrite/ask.py        the smoke run and the passes; the only module that spends
rewrite/gates.py      RW-g1 to RW-g4
rewrite/score.py      the rows and the readings
tests/test_rewrite.py
```

**The plumbing, in the same commit as the modules.**
- `rewrite` joins `CODE_ROOTS` in `harness/provenance.py` and the roots of the
  oracle scan. `material.py`, `texts.py` and `ask.py` are watched as the model's
  path. They carry the reviewer's queue by `PLAN_CORRECTIONS.md`'s one route.
- `rewrite/ask.py` joins the guarded writers of `tests/test_writer_lists.py`, and
  the partial files join `.gitignore`. Its asker is `corrections/ask.py`'s
  at-once one, subclassed for the budget alone.
- The README's table of writers, its dry runs, its tree and its table of tests
  gain their lines.

---

## 11. Definition of done

- [ ] The smoke run and the three passes have records with `code_dirty` false.
      Sergi's sandbox leaves placeholder files in the root, which set
      `git_dirty`.
- [ ] `RW-g1` to `RW-g4` passed before any record was written.
- [ ] `results_rewrite/score.json`, with `_env`, and
      `results_rewrite/FINDINGS_REWRITE.md`, which owns every figure, §0's on
      closed answers and spent bases included.
- [ ] The suite green on 3.10 and 3.12.
- [ ] Every figure in prose names its surface: traffic, space or arrivals.
- [ ] `STATUS.md`: the scoreboard gains the `RW` thread, five adjudicated rows
      and one reported, with `RW-b` and `RW-e` marked as chosen on a rehearsal,
      and *What this does not show* gains its limits. `tests/test_prose_tables.py`
      gains its record and its findings.
- [ ] `IDEAS.md`: what this opens, with the file's opening and status date, and
      *Compile again, or repair* struck as answered.
- [ ] This plan indexed in `README.md` and `CLAUDE.md` once it is signed and
      operative, and not before.
- [ ] Code, each record and this plan in separate commits, the plan and its
      signature alone in theirs.

---

## 12. What this plan cannot settle, declared before it runs

1. **Lists grown from another policy, another stream or by another model.** There
   is one of each here.
2. **Whether another text or another model would write a better list.** A held
   `RW-a` is about this one.
3. **What the catalogue or the manual would add** to a rewriting (§2.4).
4. **What becomes of a list written again.** No arrival comes after it. Whether it
   is easier to repair than a patched one, being shorter or nearer to the policy,
   is another plan's.
5. **Why the tree gains, if it does.** Its pruning, its splits and the labels it
   reads come together. §2.6's guess is not tested.
6. **A tree over anything but this traffic.** It learns from tickets drawn from
   the distribution that scores it. A deployment whose tickets change would lose
   more of it than of a list written by hand.
7. **How to keep the rarest queues in a rewriting.** `RW-e` says whether they are
   lost, and offers no guard.
8. **A reviewer who errs, and a policy that changes.** A rewriting spreads what it
   reads, and nothing here says what it does with a mistake.
9. **Writing the list again more than once**, or in the middle of a run (§2.2).
10. **What the channel costs.** To hear half the errors a deployment would have to
    review half of its decisions.

---

## 13. The texts the model reads

A signature adopts them. The package holds them, and `RW-g2` holds the package to
this section. They are `PLAN_GROWN.md` §13's pieces with another task, and one
text serves both arms.

**The system prompt.** `{domains}` is `harness/domain.py`'s `DOMAINS` and
`{queues}` the eight queues' real names, both as `json.dumps` writes them.

```
Eres el responsable de mantener la base de reglas de un sistema de triaje de
tickets. El motor simbolico decide con ella a que cola va cada ticket.

La base tendria que decidir como la politica de la empresa, y no lo hace del
todo: se escribio regla a regla a partir de tickets sueltos, y puede que despues
se haya corregido aviso a aviso. La politica no la tienes delante. Las
diferencias que puede haber son estas:

  - falta una regla, o sobra;
  - una regla es demasiado estrecha, o demasiado amplia;
  - una regla nombra una cola que no es la suya;
  - una regla esta en un puesto que no es el suyo;
  - varias reglas se reparten lo que la politica dice con una sola, y unas
    aciertan y otras no.

La mayoria de las reglas acierta mas veces de las que falla, y hay reglas que
fallan solo en parte de lo que deciden.

Un revisor avisa de decisiones equivocadas y dice a que cola debe ir el ticket.
Nunca se equivoca, pero solo ve una parte: avisa de cada ticket que queda sin
decidir, y de mas o menos la mitad de los que van a una cola que no es la suya.
Que nadie avise de un ticket no quiere decir que este bien decidido.

Cada regla lleva detras, entre corchetes, cuantos de los tickets que han llegado
decidio sin que nadie avisara. Es un indicio de que acerto en ellos, y no una
prueba.

Tu tarea: escribir la base otra vez, ENTERA, para que decida como la politica en
los tickets de los avisos, en los que se les parecen y en los que aun no han
llegado. Tu base sustituye a la actual: lo que no escribas se pierde. Puedes
conservar las reglas que esten bien. Donde varias reglas digan lo mismo a trozos,
busca la regla que hay detras y escribela una vez, con sus excepciones. Una regla
demasiado estrecha deja tickets a otra regla, o sin decidir. Una demasiado amplia
estropea decisiones que estaban bien.

COMO APLICA EL MOTOR LA BASE

El motor aplica dos niveles:

  NIVEL 1, automatico: si el conjunto de casos que cubre una regla esta
  CONTENIDO en el de otra, la mas contenida gana. Las excepciones anidadas
  dentro de un caso general se ordenan solas.

  NIVEL 2, por el orden de la lista: cuando dos reglas se solapan sin que una
  contenga a la otra, gana la que aparece antes en la lista.

Por el nivel 1, una regla no gana a las que quedan contenidas en ella, este donde
este.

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

Una regla que fija los ocho atributos es un parche de un aviso, para un solo
ticket.

Responde UNICAMENTE con un objeto JSON, sin markdown, sin preambulo:

{
  "rules": [
    {"conditions": [{"attr": "...", "op": "...", "value": ...}],
     "action": "<cola>"}
  ]
}

Las reglas van en el orden en que el motor debe aplicar el nivel 2.
```

**The message**, `again`'s. The tickets are one a line, and a line here is broken
only to fit the page.

```
BASE ACTUAL, en el orden de la lista:
  R01: SI severity eq 2 AND customer_tier eq "business" AND product eq "dashboard"
       ENTONCES T2_TECHNICAL [17]
  R02: ...

AVISOS DEL REVISOR, de tickets que la base decide mal:
  {"has_security_keyword": false, "severity": 3, "customer_tier": "pro", "product":
   "dashboard", "channel": "email", "prior_tickets_30d": 2, "off_hours": true,
   "language": "de"} va a T2_TECHNICAL, por R40. Debe ir a T1_GENERAL.
  ...

Escribe la base entera.
```

**`after`'s** has the same first and last parts, and this section between them:

```
AVISOS DEL REVISOR, de tickets que la base ya manda a su cola:
  {"has_security_keyword": false, "severity": 4, "customer_tier": "free", "product":
   "mobile", "channel": "email", "prior_tickets_30d": 1, "off_hours": false,
   "language": "es"} -> SELF_SERVICE_DEFLECT
  ...
```

- **A section with no ticket is left out**, title and all.
- **The rules, the tickets and what the list does with each** are written by the
  closed plans' own functions, called.
