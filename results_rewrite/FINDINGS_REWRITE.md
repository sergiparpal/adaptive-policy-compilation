# Repair a grown list, or write it again — findings

Record opened on December 30, 2026, under
[`PLAN_REWRITE.md`](../PLAN_REWRITE.md). Sergi signed §0 on 2026-12-30, before
any figure of its rows existed, in a commit of its own: `ef34d2d` on the branch
of #395, which is `c2cfcb4` on `main`.
- **The plan, its package, the signature, the sample, the smoke run, the three
  passes, the stage, this record, the indexes and the banner that closes the
  plan** reached `main` in #395, merged by rebase on 2026-12-30 at Sergi's word.
  GitHub's auto-merge merged it on the first green `ci-complete`, while the
  other run, on the same head, was still going. That run ended green too.
- **The rebase gave the branch's commits new hashes.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`: the package's
  `e6d88b7` is `2c546ac`, the signature's `ef34d2d` is `c2cfcb4`, the last
  pass's `bb3c1e7` is `919d56d`, and the stage's `5dbf59f` is `af46fb9`. Every
  record's `_env` names a commit of the branch, as it was when the record was
  written.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

The stage's record, [`score.json`](score.json), names in its `_env` the commit
it was written from: `bb3c1e7`, the last pass's.
- **Its code digest is `dee969a1267edc11`, and `code_dirty` is false.** The
  sample, the smoke run and the three passes have the same digest. Rebuilt from
  git's trees, it is the same at the package's commit, the signature's, the last
  pass's, the stage's and #395's last, `8b0b048`: no line of code changed
  between the package and the stage.
- **`git_dirty` is true in every record, for files that are not the
  repository's.** Empty placeholder files sat untracked in the repository's
  root, named `.bashrc`, `.gitconfig`, `.claude/` and the like. No module reads
  them, and no commit staged one.

**This record owns every figure in it**, those §0 and §1 of the plan give on
closed answers, on spent bases and on the material included.

**What it asked.** `PLAN_GROWN.md` had left two ways out for a list that a loop
has grown: repair it with a program, or write it again. Nothing had set the two
side by side. This plan did, on that plan's twelve lists.
- **The lists** are the last bases of twelve paid runs of three loops, each in
  an order that keeps every decision its base made.
- **The channel** is `PLAN_CHANNEL.md`'s, over the corpus's 2,000 arrivals: a
  notice names the right queue at every arrival the list leaves undecided, and
  at about half of those it decides wrongly. The reviewer never errs. Each list
  runs twice under each arm, under the two draws its loop did not grow under.
- **Four arms**, and every one ends deciding each noticed ticket as it was told:

| arm | what serves the arrivals | who writes the last list | cost |
|---|---|---|---|
| `checked` | the list, repaired at every notice by `PLAN_DRIFT.md`'s checked edit, which never forgets | nobody writes it again | free |
| `again` | the grown list, untouched | the model, once, from that list, what each rule decided in silence and every notice | calls |
| `after` | the list `checked` repairs | the model, once, from `checked`'s last list, the same counts and the notices `checked` heard | calls |
| `tree` | the list `checked` repairs | `PLAN_STUDENTS.md`'s decision tree, fitted to what `checked`'s last list decides at the 2,000 arrivals | free |

- **The model** is the loops' own, `deepseek/deepseek-v4-flash`, on DeepInfra's
  fp8 endpoint, with reasoning on and no manual. It is asked three times a run,
  and the run's own log picks one answer. No truth enters the pick.

**The stage ran on 2026-12-30 and adjudicated the five signed rows. `RW-a`,
`RW-b` and `RW-d` hold, and `RW-c` and `RW-e` are refuted. None is thin. `RW-f`
is reported.** Stage B cost 150 attempts in the three passes, $1.2591 at §2.8's
rates and $1.1094 billed.

- **Repairing beats writing again on 12 of 12 lists** (`RW-a` holds). By traffic
  the median list goes from 0.779 right to 0.955 under `checked`, and to 0.855
  under `again`.
- **The program that writes the repaired list again ends above the repair on 11
  of 12** (`RW-b` holds), at 0.963 in the median list. It gains 0.0102 in the
  median, and loses the twelfth list by 0.0003.
- **The model that writes the repaired list again ends above it on 0 of 12**
  (`RW-c` refuted). Its median list comes to 0.857, level with `again`'s.
- **The program's list beats the model's on 12 of 12** (`RW-d` holds, the bet).
- **The program's list recalls less of the two rarest queues on 8 of 12**, where
  the line asked for 10 (`RW-e` refuted).
- **Over the space no row would hold.** There every combination counts the same,
  `tree` ends above `checked` on 3 of 12, and `after` ends above it on 7.

**What follows, by the plan's own terms.**
- **`RW-a` holds**, so *"patching at each notice is the thing to do with a grown
  list, and a rewriting from the same traffic is not worth its calls."*
- **`RW-b` holds**, so *"the repair has a free second step: a program that reads
  the repaired list's own decisions and writes them as a new list."*
- **`RW-e` is refuted, which does not make that step safe for the rarest
  queues.** It recalled less of them on eight lists of twelve, and less in the
  median list. What is refuted is that it does so nearly always.
- **`RW-c` is refuted and `RW-d` holds**, so *"a model has nothing to add to a
  repaired list that a decision tree does not add for nothing"*, for this model
  and this text.

**The drafter called four of the five verdicts, and won the bet.** §0 expected
`RW-a`, `RW-b`, `RW-d` and `RW-e` to hold and `RW-c` to be refuted. `RW-e` is
the one it missed.

> **PROVENANCE: PRE-REGISTERED.** `RW-a` to `RW-e` were signed before any of
> their figures existed. **`RW-f` is reported, not adjudicated.**
> - **`RW-b` and `RW-e` were chosen on a rehearsal**, as §0 declares: the
>   drafter had tried learners on bases kept out of the plan, one beat the
>   repair every time and lost the rarest queues doing it, and these two rows
>   were written for that. `RW-b`'s hold says that the reading carries to twelve
>   other lists of the same kind, and no more. `RW-e`'s refutation says that the
>   loss did not carry as often.
> - **`checked`'s figures on these lists were published before the signature**,
>   and the drafter had read them. `again`, `after` and `tree` nobody had seen.
> - **The readings chosen after the verdicts say so where they stand.** They
>   read figures the records hold, and move no verdict.
>
> **WHAT WAS SEEN BEFORE THE STAGE.** §0 declares what the drafter had seen
> before the signature. The figures are below, in *What was seen before the
> signature*.
>
> **Between the signature and the stage** the sample, the smoke run and the
> three passes ran. The consoles, the logs and the commits showed counts (rule
> C): attempts, tokens, seconds and spend. The bills were read by generation id.
> No answer, no list and no row was read before the stage.

**Each figure names its surface.**
- **Every row reads the traffic**: each of the 134,400 combinations weighs its
  probability under `harness/domain.py`'s sampling distribution. It is an exact
  share, where the corpus is a sample of 2,000 drawn from it.
- **The space**, where every combination weighs the same, and **the arrivals**,
  the corpus's 2,000, stand beside it in `RW-f`. The lists were born on those
  arrivals, and the tree is fitted to them.

**The words** are the plan's.
- **A list's figure under an arm** is the sum of its two runs, given here as
  their mean. One arm ends above another when its sum is strictly larger.
- **The untouched list** is the one a run starts from, never edited.
- **A loop** is one of three: L, the arms L of `PLAN_CORRECTIONS.md` and
  `PLAN_RANKED.md`, six lists; K, that second plan's arm K, three; and I,
  `PLAN_REASONED_LOOP.md`'s impasse arm, three.

**A verdict is *thin*** when one list would turn it: 10 or 9 of 12.

---

## What was run

**Stage A**, `PYTHONHASHSEED=0 python3 -m rewrite.sample`, on 2026-12-30 from
`ef34d2d`, `c2cfcb4` on `main`, written at 09:18. It built the 48 messages and
wrote their digests and §1's counts to [`sample.json`](sample.json). It scored
nothing.

**Stage B**, at Sergi's *"Lánzalas tú"*, by the agent, detached from its
harness.
- **The smoke run** was launched at 09:20, on two bases kept out of the plan,
  and its calls ran from 09:23 to 09:27: four asks, each answered `stop` by
  DeepInfra with a list of use. It read 116,702 tokens and wrote 134,599:
  $0.0401 at §2.8's rates and $0.0332 billed. Its longest answer took 54,639
  tokens of its 64,000.
- **The three passes** went by a supervisor, one at a time, each through one
  launch and with six asks side by side. Each pass asked every run of both arms
  once. The supervisor committed each record alone through the pre-commit hook,
  with a message that gives no queue, no rule and no score, and never pushed.

| pass | launched | calls | asks | attempts | cut at 64,000 tokens | tokens read | written | reasoning | at §2.8's rates | billed |
|---|---|---|---|---|---|---|---|---|---|---|
| `pass1` | 09:31 | 09:36 to 09:54 | 48 | 49 | 1 | 802,386 | 1,498,844 | 1,220,254 | $0.4020 | $0.3899 |
| `pass2` | 09:57 | 10:00 to 10:18 | 48 | 48 | 0 | 790,112 | 1,478,687 | 1,247,678 | $0.3964 | $0.3211 |
| `pass3` | 10:23 | 10:27 to 10:52 | 49 | 53 | 5 | 888,048 | 1,730,927 | 1,443,175 | $0.4607 | $0.3984 |
| **all three** |  |  | 145 | 150 | 6 | 2,480,546 | 4,708,458 | 3,911,107 | **$1.2591** | **$1.1094** |

- **Every attempt was served by DeepInfra** and reasoned. None was refused for
  the rate, and no pass was resumed.
- **One ask brought no answer of use**: `again` on `corrections/l_r3` under r1,
  in the third pass, was cut three times. Asked once more, it answered. The
  other three cuts were followed by an answer inside the same ask. So all 144
  answers are of use, and no run kept its list for want of one.
- **With the smoke run Stage B cost $1.1426 billed** and $1.2992 at §2.8's
  rates, under the ceiling of four dollars. §1 had said about $1, and perhaps
  half as much again. It had given the passes an hour and a half to two hours,
  and they took an hour and twenty-one minutes.
- **What an attempt was billed varied**, from 0.64 to 1.50 times the
  endpoint's listed rates of that day, $0.09 a million read and $0.18 written.

**Stage C**, `PYTHONHASHSEED=0 python3 -m rewrite.score`, on 2026-12-30 from
`bb3c1e7`, `919d56d` on `main`, at Sergi's *"Lánzala"*, detached from the
agent's harness.
- **It ran from 11:39 to 11:43**, through one launch, 46.1 seconds of it the
  scoring.
- **It held every ask to its digest** in the sample, read each answer as §3
  says, and decided every list on a fresh rung 2 engine too, which decided them
  alike.
- **The record** is [`score.json`](score.json), committed alone as `5dbf59f`,
  `af46fb9` on `main`. Zero API calls.
- **A recount** from the record's runs, written apart from the scorer, gives the
  same five counts. `checked`'s twenty-four runs came back as `PLAN_GROWN.md`
  published them, integer for integer.

**The blocking checks passed again before it read a record.**
- **`RW-g1`, the material.** The suite is green: 5,589 tests, 5 skipped. The
  records and the lists give §7's digests, and §1's counts came back.
- **`RW-g2`, the texts and the request.** The texts are §13's, every rule shown
  reads back as the same region, none of the policy's rules is in the prompt,
  the request is the loops' with §2.8's budget, and the model's path names no
  truth.
- **`RW-g3`, the lists read as §3 says**, on material already spent: the tree
  and the pick came back with §0's figures, and the hidden policy handed in as
  an answer decided the whole traffic right.
- **`RW-g4`.** One signature line, signed.

### The material

Counted without scoring anything. *Tickets noticed* are the distinct ones a run
hears of, under its two draws:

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

- **In `again` every noticed ticket is still decided wrongly**, since nothing
  was repaired. In `after` every one is already right.
- **`again` hears 2.3 times as many tickets**: 4,745 in its twenty-four runs,
  and `after` 2,046.

---

## The five rows

| row | statistic, by traffic | line | count | verdict |
|---|---|---|---|---|
| `RW-a` | lists where `checked` ends above `again` | ≥ 10 of 12 | **12** of 12 | **holds** |
| `RW-b` (chosen on a rehearsal) | lists where `tree` ends above `checked` | ≥ 10 of 12 | **11** of 12 | **holds** |
| `RW-c` | lists where `after` ends above `checked` | ≥ 10 of 12 | **0** of 12 | **refuted** |
| `RW-d` | lists where `tree` ends above `after` | ≥ 10 of 12 | **12** of 12 | **holds** |
| `RW-e` (chosen on a rehearsal) | lists where `tree` recalls less than `checked` of the two rarest queues together | ≥ 10 of 12 | **8** of 12 | **refuted** |

`RW-f` is reported, and everything below that is not in the table is its.

**What each list ends deciding right**, by traffic, the mean of its two runs:

| list | rules | untouched | `again` | `after` | `checked` | `tree` |
|---|---|---|---|---|---|---|
| `corrections/l_r1` | 106 | 0.7902 | 0.7767 | 0.8454 | 0.9546 | 0.9628 |
| `corrections/l_r2` | 124 | 0.7537 | 0.8622 | 0.8697 | 0.9548 | 0.9589 |
| `corrections/l_r3` | 102 | 0.7686 | 0.8485 | 0.8194 | 0.9581 | 0.9631 |
| `ranked/l_r1` | 107 | 0.7298 | 0.8960 | 0.9150 | 0.9538 | 0.9615 |
| `ranked/l_r2` | 119 | 0.7530 | 0.8653 | 0.8681 | 0.9568 | 0.9719 |
| `ranked/l_r3` | 117 | 0.7977 | 0.8619 | 0.7852 | 0.9508 | 0.9656 |
| `ranked/k_r1` | 91 | 0.8509 | 0.8616 | 0.8130 | 0.9666 | 0.9788 |
| `ranked/k_r2` | 86 | 0.8233 | 0.8176 | 0.8415 | 0.9554 | 0.9685 |
| `ranked/k_r3` | 89 | 0.8278 | 0.8173 | 0.8512 | 0.9594 | 0.9591 |
| `reasoned_loop/i_r1` | 35 | 0.7400 | 0.9498 | 0.8633 | 0.9503 | 0.9571 |
| `reasoned_loop/i_r2` | 25 | 0.6957 | 0.6949 | 0.8989 | 0.9484 | 0.9638 |
| `reasoned_loop/i_r3` | 16 | 0.8021 | 0.6626 | 0.8786 | 0.9367 | 0.9533 |
| median |  | 0.7794 | 0.8551 | 0.8573 | 0.9547 | 0.9630 |

**How far each row's first arm ends above its second**, by traffic:

| list | `RW-a`: `checked` over `again` | `RW-b`: `tree` over `checked` | `RW-c`: `after` over `checked` | `RW-d`: `tree` over `after` |
|---|---|---|---|---|
| `corrections/l_r1` | +0.1779 | +0.0082 | −0.1092 | +0.1174 |
| `corrections/l_r2` | +0.0926 | +0.0042 | −0.0850 | +0.0892 |
| `corrections/l_r3` | +0.1096 | +0.0050 | −0.1387 | +0.1437 |
| `ranked/l_r1` | +0.0578 | +0.0076 | −0.0388 | +0.0465 |
| `ranked/l_r2` | +0.0915 | +0.0151 | −0.0888 | +0.1038 |
| `ranked/l_r3` | +0.0888 | +0.0148 | −0.1655 | +0.1803 |
| `ranked/k_r1` | +0.1049 | +0.0122 | −0.1535 | +0.1657 |
| `ranked/k_r2` | +0.1378 | +0.0131 | −0.1139 | +0.1270 |
| `ranked/k_r3` | +0.1421 | −0.0003 | −0.1082 | +0.1079 |
| `reasoned_loop/i_r1` | +0.0005 | +0.0068 | −0.0870 | +0.0938 |
| `reasoned_loop/i_r2` | +0.2535 | +0.0154 | −0.0495 | +0.0649 |
| `reasoned_loop/i_r3` | +0.2740 | +0.0166 | −0.0581 | +0.0747 |
| median | +0.1073 | +0.0102 | −0.0985 | +0.1059 |

**What each list recalls of `ONCALL_ESCALATION` and `SECURITY_INCIDENT`
together**, by traffic. The two are 0.0165 of it:

| list | untouched | `again` | `after` | `checked` | `tree` | `tree` recalls less than `checked` |
|---|---|---|---|---|---|---|
| `corrections/l_r1` | 0.438 | 0.770 | 0.809 | 0.689 | 0.509 | yes |
| `corrections/l_r2` | 0.264 | 0.832 | 0.694 | 0.417 | 0.472 | **no** |
| `corrections/l_r3` | 0.210 | 0.815 | 0.814 | 0.624 | 0.517 | yes |
| `ranked/l_r1` | 0.430 | 0.801 | 0.663 | 0.532 | 0.385 | yes |
| `ranked/l_r2` | 0.714 | 0.455 | 0.414 | 0.600 | 0.445 | yes |
| `ranked/l_r3` | 0.458 | 0.832 | 0.577 | 0.522 | 0.546 | **no** |
| `ranked/k_r1` | 0.469 | 0.824 | 0.809 | 0.514 | 0.493 | yes |
| `ranked/k_r2` | 0.235 | 0.914 | 0.891 | 0.386 | 0.417 | **no** |
| `ranked/k_r3` | 0.481 | 0.856 | 0.786 | 0.505 | 0.366 | yes |
| `reasoned_loop/i_r1` | 0.091 | 0.792 | 0.843 | 0.503 | 0.361 | yes |
| `reasoned_loop/i_r2` | 0.456 | 0.468 | 0.443 | 0.495 | 0.325 | yes |
| `reasoned_loop/i_r3` | 0.000 | 0.616 | 0.496 | 0.288 | 0.441 | **no** |
| median | 0.434 | 0.808 | 0.740 | 0.509 | 0.443 |  |

- **`RW-a` was won by 0.0578 or more on eleven lists, and by 0.0005 on one**,
  `reasoned_loop/i_r1`. There one of `again`'s two runs ended above `checked`'s,
  the only one of the twenty-four that did.
- **`RW-b` lost `ranked/k_r3`**, by 0.0003. Run by run `tree` ended above
  `checked` in 22 of 24, by 0.0183 at most, and below it by 0.0045 at most (read
  after the verdicts).
- **`RW-c` lost every list**, by 0.0388 to 0.1655. In two runs of 24 `after`
  ended above `checked` (read after the verdicts).
- **`RW-d` was won by 0.0465 or more everywhere.** The three short lists of loop
  I, which §0 feared for it, went to the program by 0.0649 to 0.0938.
- **`RW-e` missed its line by two lists.** Three of the four lists where `tree`
  recalls more are the three where `checked` recalls least (read after the
  verdicts).

**What the drafter expected.** Four of the five verdicts came out as §0 wrote
them.
- **`RW-a`** was given four chances in five.
- **`RW-b`** had held on 27 bases of 27 in the rehearsal, under two draws. §0
  warned of how little it added there, and it added little here.
- **`RW-c`** holding was given one chance in six or seven.
- **`RW-d` was the bet**, a little better than even. It was not close.
- **`RW-e` is the one missed.** The tree had lost the two queues on 23 bases of
  27, and at that rate the row would have held 0.74 of the time.

### What the verdicts say

- **`RW-a` compares two ways of spending the same arrivals**, not two readers of
  the same notices. `again` heard more than twice as many, and still ended ten
  points lower in the median list.
- **It does not say that nobody could write a grown list again better.** It says
  that this model did not, from this text, with three tries.
- **`RW-b` says that a repaired list's decisions at the arrivals hold more than
  the list carries to the rest of the traffic.** It is no evidence of anything
  learnt from the reviewer: `tree` hears nothing that `checked` did not.
- **`RW-c` and `RW-d` read the same `after`.** Its lists end so far below the
  repair they were handed that the two could hardly part.
- **The twelve lists are three loops**, one policy and one stream of arrivals,
  as §0 said. They are not twelve cases.

---

## The readings of `RW-f`

### Every arm

Every arm's twenty-four runs, in medians with their quartiles, and the lists of
the twelve that end above, by traffic. The last three rows are the tree fitted
to other lists' decisions: `PLAN_GROWN.md`'s `model`, its `checked_window`, and
the untouched list put right by its notices.

| arm | right, by traffic | over the space | of the arrivals | rules | lists above the untouched one | above `checked` |
|---|---|---|---|---|---|---|
| untouched | 0.779 [0.743, 0.818] | 0.579 [0.483, 0.645] | 0.793 [0.759, 0.837] | 96.5 [47.8, 114.5] | — | 0 |
| `checked` | 0.955 [0.950, 0.960] | 0.779 [0.703, 0.791] | 0.975 [0.972, 0.978] | 103.5 [59.2, 120.8] | 12 | — |
| `checked_window` | 0.951 [0.940, 0.956] | 0.757 [0.631, 0.783] | 0.968 [0.956, 0.973] | 102.0 [57.8, 120.0] | 12 | 2 |
| `model` | 0.958 [0.947, 0.968] | 0.800 [0.771, 0.881] | 0.974 [0.967, 0.978] | 116.0 [80.5, 146.0] | 12 | 6 |
| `again` | 0.854 [0.784, 0.876] | 0.758 [0.727, 0.802] | 0.849 [0.790, 0.872] | 47.5 [35.0, 63.0] | 7 | 0 |
| `after` | 0.842 [0.800, 0.907] | 0.755 [0.707, 0.841] | 0.846 [0.806, 0.917] | 50.0 [41.2, 63.8] | 10 | 0 |
| `tree` | 0.964 [0.957, 0.969] | 0.699 [0.673, 0.725] | 0.978 [0.975, 0.983] | 79.5 [70.0, 90.8] | 12 | 11 |
| the tree over `model` | 0.962 [0.958, 0.968] | 0.707 [0.690, 0.739] | 0.979 [0.974, 0.983] | 83.5 [72.8, 95.8] | 12 | 9 |
| the tree over `checked_window` | 0.955 [0.946, 0.964] | 0.690 [0.648, 0.714] | 0.972 [0.963, 0.978] | 92.0 [80.2, 104.8] | 12 | 5 |
| the tree over the untouched list | 0.934 [0.909, 0.946] | 0.592 [0.549, 0.639] | 0.956 [0.934, 0.965] | 86.0 [72.8, 118.2] | 12 | 0 |

- **By traffic the best list of the table is free**: `tree`. It ends above
  `PLAN_GROWN.md`'s `model`, which cost that plan its calls, on 8 of 12.
- **The tree raises whichever repair it reads.** Fitted to `checked_window`'s
  lists it ends above them on 12 of 12, and fitted to `model`'s, on 8 (read
  after the verdicts). A model's repair before it is worth nothing more: `tree`
  over `checked` ends above the tree over `model` on 8 lists.
- **From what `again` reads the tree does better than the model.** Fitted to the
  untouched list's decisions, put right by its notices, it leaves 0.934 right in
  the median run, where `again` leaves 0.854, and ends above it on 11 of 12
  (read after the verdicts). It reaches `checked` on none. Over the space it
  ends below `again` on all twelve.
- **Both of the model's rewritings end below every repair** in the median, and
  above the untouched list on 7 lists and on 10.

**The rows on other surfaces.** No row asked them.

| surface | `RW-a` | `RW-b` | `RW-c` | `RW-d` |
|---|---|---|---|---|
| the traffic, as signed | 12 | 11 | 0 | 12 |
| the arrivals | 12 | 12 | 0 | 12 |
| the space | 5 | 3 | 7 | 2 |

- **Over the space the order turns round.** `tree` leaves 0.699 of it right in
  the median run, under `checked`'s 0.779, `again`'s 0.758 and `after`'s 0.755.
  The rehearsal had shown it for the tree.
- **The tree learns from tickets drawn as the traffic draws them**, and what
  hardly ever arrives it hardly ever sees. The model reads the queues' names and
  the rules' shapes, which say something of those tickets too. Neither is tested
  here.

### The three answers, and the pick

| | `again` | `after` |
|---|---|---|
| answers of use | 72 of 72 | 72 of 72 |
| right, by traffic, all of them | 0.792 [0.732, 0.852] | 0.798 [0.747, 0.863] |
| from the best of a run's three to the worst | 0.089 [0.037, 0.151] | 0.093 [0.056, 0.160] |
| runs whose pick is the best of the three | 22 of 24 | 20 of 24 |
| answers above their run's `checked` | 1 of 72 | 2 of 72 |
| runs whose log scores the pick above the list the model was handed | 13 of 24 | 0 of 24 |

- **No way of choosing among the answers would move a row.** With the first
  answer in the pick's place, or the median one, the counts are the same five.
  With the best by the truth, `again` and `after` would still end above
  `checked` on no list (the last is read after the verdicts, and so is the
  table's fifth row).
- **One prompt's answers lie far apart**, nine points in the median run, as the
  closed asks' had. The pick is worth 0.030 over the median answer in `again`,
  and 0.033 in `after` (read after the verdicts).
- **The run's own log would have refused every rewriting of the repaired list.**
  §6 warned that the log leans towards `checked`, whose decisions it is made of.
  Here it was right in 22 of the 24.
- **On the untouched list it would have adopted 13, and all 13 are better by
  traffic.** Of the 11 it would have refused, five are better too (read after
  the verdicts).

### What a rewriting wrote

Least, median and most, of each arm's twenty-four last lists:

|  | `again` | `after` | `tree` |
|---|---|---|---|
| rules written | 23 · 41.5 · 145 | 23 · 48 · 165 | 43 · 76.5 · 115 |
| rules left out as not installable | 0 · 0 · 1 | 0 · 0 · 8 | — |
| rows added on top | 0 · 3 · 28 | 0 · 2 · 28 | 0 · 3 · 14 |
| rules at the end | 28 · 47.5 · 148 | 27 · 50 · 174 | 52 · 79.5 · 115 |
| rules of the shown list, as they were | 0 · 5.5 · 30 | 0 · 7.5 · 112 | 0 · 0 · 2 |
| rules of the policy, as they are | 0 · 3 · 10 | 0 · 3 · 9 | 0 · 0 · 0 |

- **The model wrote short lists**, half as long as what it read: 41.5 and 48
  rules in the median, from 96.5 and 103.5. The policy has 29, and three of them
  are in the median list as they are.
- **It satisfied the notices.** The rules it wrote sent 4,623 of `again`'s 4,745
  noticed tickets where the reviewer had said, and 1,928 of `after`'s 2,046. The
  rest got a row on top (read after the verdicts).
- **It seldom copied.** One `after` run kept 112 of the 115 rules it wrote, on
  `ranked/l_r1` under r2, and ended at 0.9580 where the list it was handed stood
  at 0.9576. It is one of the two that ended above `checked` (read after the
  verdicts).

### What it put right, and what it broke

In the mean run, by traffic, of the list each was written from: the untouched
one for `again`, `checked`'s last one for `after` and for `tree`. The tickets
that arrived are 0.229 of the traffic.

| arm | put right where a ticket arrived | elsewhere | broke where a ticket arrived | elsewhere | in all |
|---|---|---|---|---|---|
| `again` | 0.0389 | 0.1691 | 0.0410 | 0.1185 | +0.0485 |
| `after` | 0.0018 | 0.0284 | 0.0276 | 0.1023 | −0.0997 |
| `tree` | 0.0007 | 0.0202 | 0.0001 | 0.0109 | +0.0099 |

- **`after` puts right 0.0302 and breaks 0.1299.** It was handed a list with
  0.955 of the traffic right, and most of what it loses is where no ticket had
  arrived. The rest, 0.0276, is at tickets that had arrived, and that the list
  had decided right in silence.
- **`again` puts right 0.2080 and breaks 0.1595**, of a list that had less to
  lose.
- **`tree` moves little, and twice as much for the better as for the worse.**
- **So handing the model a much better list did not get a better one back.**
  `after` ended above `again` on 8 of 12, and their median lists are level,
  0.857 and 0.855 (read after the verdicts). Most of what it writes is new: in
  the median 5.5 and 7.5 of its rules are the list's as they were.

### Beside the closed at-once answers

§0 had read what this model wrote from the labels and the catalogue alone, for
nine of these lists. `again`'s message has the list, its counts and more
notices, and no catalogue. On the same nine its 54 answers leave 0.818 [0.773,
0.855] of the traffic right, and those 27 leave 0.868 [0.820, 0.908] (set side
by side after the verdicts). The closed ones were asked weeks earlier, under
another text and with another list of labels, so this is no comparison of the
two texts. It says that the list and its counts did not lift the answers above
what the closed plans had bought.

### Each loop alone

| loop | lists | alone: `RW-a` | `RW-b` | `RW-c` | `RW-d` | `RW-e` | without it: `RW-a` | `RW-b` | `RW-c` | `RW-d` | `RW-e` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L | 6 | 6 | 6 | 0 | 6 | 4 | 6 of 6 | 5 of 6 | 0 of 6 | 6 of 6 | 4 of 6 |
| K | 3 | 3 | 2 | 0 | 3 | 2 | 9 of 9 | 9 of 9 | 0 of 9 | 9 of 9 | 6 of 9 |
| I | 3 | 3 | 3 | 0 | 3 | 2 | 9 of 9 | 8 of 9 | 0 of 9 | 9 of 9 | 6 of 9 |

The median run of each, by traffic:

| loop | untouched | `again` | `after` | `checked` | `tree` |
|---|---|---|---|---|---|
| L | 0.7612 | 0.8622 | 0.8417 | 0.9555 | 0.9648 |
| K | 0.8278 | 0.8495 | 0.8210 | 0.9607 | 0.9692 |
| I | 0.7400 | 0.6949 | 0.8989 | 0.9457 | 0.9581 |

- **No verdict rests on one loop.** Without any of the three, each row that
  holds still wins at least five lists in six, the line's own share, and each
  that is refuted wins at most two in three.
- **On loop I `again` was at its best and its worst**: 0.9498 on one list, and
  0.6626 on another that stood at 0.8021 before it was written again.

### The rarest queues, each apart

What of each queue's traffic the lists recall, in medians with quartiles over
the runs, and how many of its tickets were noticed in the twenty-four runs
behind each arm:

| queue | arm | recalled, by traffic | tickets noticed, 24 runs |
|---|---|---|---|
| `ONCALL_ESCALATION` | untouched | 0.329 [0.023, 0.486] | 38 |
| `ONCALL_ESCALATION` | `checked` | 0.208 [0.085, 0.362] | 46 |
| `ONCALL_ESCALATION` | `checked_window` | 0.143 [0.079, 0.388] | 48 |
| `ONCALL_ESCALATION` | `model` | 0.321 [0.157, 0.497] | 39 |
| `ONCALL_ESCALATION` | `again` | 0.503 [0.152, 0.612] | 38 |
| `ONCALL_ESCALATION` | `after` | 0.475 [0.161, 0.578] | 46 |
| `ONCALL_ESCALATION` | `tree` | 0.198 [0.124, 0.331] | 46 |
| `ONCALL_ESCALATION` | the tree over `model` | 0.160 [0.098, 0.316] | — |
| `ONCALL_ESCALATION` | the tree over `checked_window` | 0.142 [0.101, 0.295] | — |
| `ONCALL_ESCALATION` | the tree over the untouched list | 0.100 [0.001, 0.210] | — |
| `SECURITY_INCIDENT` | untouched | 0.472 [0.121, 0.605] | 151 |
| `SECURITY_INCIDENT` | `checked` | 0.638 [0.552, 0.670] | 115 |
| `SECURITY_INCIDENT` | `checked_window` | 0.631 [0.529, 0.663] | 113 |
| `SECURITY_INCIDENT` | `model` | 0.707 [0.615, 0.921] | 101 |
| `SECURITY_INCIDENT` | `again` | 1.000 [0.692, 1.000] | 151 |
| `SECURITY_INCIDENT` | `after` | 0.941 [0.635, 1.000] | 115 |
| `SECURITY_INCIDENT` | `tree` | 0.559 [0.461, 0.610] | 115 |
| `SECURITY_INCIDENT` | the tree over `model` | 0.563 [0.517, 0.618] | — |
| `SECURITY_INCIDENT` | the tree over `checked_window` | 0.545 [0.437, 0.594] | — |
| `SECURITY_INCIDENT` | the tree over the untouched list | 0.327 [0.173, 0.465] | — |

- **The model's rewritings recall more of both than any repair does.** Together,
  `again` ends above `checked` on 10 of 12 lists and `after` on 10 (read after
  the verdicts). The queues' names are in the prompt, and nothing here says that
  they are the reason.
- **The tree loses `SECURITY_INCIDENT` on 8 lists of 12 and `ONCALL_ESCALATION`
  on 6** (read after the verdicts). The first is most of the two, so it carries
  `RW-e`.
- **They are few tickets**: 46 of `ONCALL_ESCALATION` in twenty-four runs.

### What waiting costs

`again` leaves the grown list serving the whole stream. Arrivals routed right as
they came, of 2,000, in the median run:

| the list that serves | arrivals routed right, of 2,000 |
|---|---|
| untouched | 1586.5 [1518.5, 1674.75] |
| `checked` | 1832 [1809, 1859.5] |
| `checked_window` | 1826.5 [1803, 1854.75] |
| `model` | 1860 [1818.75, 1881.5] |

**So the way that ends lower also serves worse**, by 245.5 arrivals of 2,000 in
the median. No row reads it.

### The calls

| arm | asks | attempts | cut | tokens read | written | reasoning | at §2.8's rates | seconds an ask |
|---|---|---|---|---|---|---|---|---|
| `again` | 73 | 75 | 3 | 1,622,342 | 2,273,697 | 1,880,995 | $0.6462 | 113 [93, 130] |
| `after` | 72 | 75 | 3 | 858,204 | 2,434,761 | 2,030,112 | $0.6129 | 124 [108, 140] |

An ask's seconds are those of six at a time. A tree took no call.

---

## Every run

By traffic. The model's three answers stand in the order of the passes, each
with its rows, and then the one the run's log picked.

| list | draw | untouched | `again`: its three answers | the pick | `checked` | `after`: its three answers | the pick | `tree` |
|---|---|---|---|---|---|---|---|---|
| `corrections/l_r1` | r2 | 0.7902 | 0.7722 · 0.8053 · 0.7095 | 0.8053 | 0.9493 | 0.8514 · 0.8634 · 0.7433 | 0.8514 | 0.9566 |
| `corrections/l_r1` | r3 | 0.7902 | 0.7482 · 0.6376 · 0.6850 | 0.7482 | 0.9600 | 0.7461 · 0.8102 · 0.8394 | 0.8394 | 0.9691 |
| `corrections/l_r2` | r1 | 0.7537 | 0.7788 · 0.8663 · 0.7289 | 0.8663 | 0.9596 | 0.7899 · 0.7030 · 0.7527 | 0.7899 | 0.9651 |
| `corrections/l_r2` | r3 | 0.7537 | 0.8582 · 0.8235 · 0.8477 | 0.8582 | 0.9499 | 0.9496 · 0.8626 · 0.7909 | 0.9496 | 0.9527 |
| `corrections/l_r3` | r1 | 0.7686 | 0.8167 · 0.7060 · 0.8777 | 0.8777 | 0.9611 | 0.8112 · 0.7463 · 0.8326 | 0.8326 | 0.9595 |
| `corrections/l_r3` | r2 | 0.7686 | 0.7908 · 0.7910 · 0.8193 | 0.8193 | 0.9551 | 0.7814 · 0.7462 · 0.8062 | 0.8062 | 0.9667 |
| `ranked/l_r1` | r2 | 0.7298 | 0.9087 · 0.8929 · 0.8680 | 0.9087 | 0.9576 | 0.9580 · 0.9056 · 0.8690 | 0.9580 | 0.9642 |
| `ranked/l_r1` | r3 | 0.7298 | 0.7718 · 0.8889 · 0.8833 | 0.8833 | 0.9500 | 0.7406 · 0.8720 · 0.6116 | 0.8720 | 0.9587 |
| `ranked/l_r2` | r1 | 0.7530 | 0.8367 · 0.8960 · 0.7092 | 0.8960 | 0.9577 | 0.8469 · 0.7924 · 0.8440 | 0.8440 | 0.9698 |
| `ranked/l_r2` | r3 | 0.7530 | 0.7933 · 0.7726 · 0.8347 | 0.8347 | 0.9560 | 0.8777 · 0.8921 · 0.8742 | 0.8921 | 0.9740 |
| `ranked/l_r3` | r1 | 0.7977 | 0.7679 · 0.7432 · 0.8544 | 0.8544 | 0.9508 | 0.7713 · 0.7495 · 0.7777 | 0.7713 | 0.9644 |
| `ranked/l_r3` | r2 | 0.7977 | 0.8420 · 0.8637 · 0.8695 | 0.8695 | 0.9507 | 0.7991 · 0.8049 · 0.6601 | 0.7991 | 0.9667 |
| `ranked/k_r1` | r2 | 0.8509 | 0.8164 · 0.8581 · 0.8264 | 0.8581 | 0.9697 | 0.7933 · 0.7701 · 0.7441 | 0.7933 | 0.9810 |
| `ranked/k_r1` | r3 | 0.8509 | 0.8652 · 0.7827 · 0.8392 | 0.8652 | 0.9635 | 0.8328 · 0.7974 · 0.8033 | 0.8328 | 0.9766 |
| `ranked/k_r2` | r1 | 0.8233 | 0.8528 · 0.8365 · 0.8377 | 0.8528 | 0.9598 | 0.8739 · 0.7892 · 0.5837 | 0.8739 | 0.9728 |
| `ranked/k_r2` | r3 | 0.8233 | 0.7470 · 0.7824 · 0.7551 | 0.7824 | 0.9510 | 0.7136 · 0.8091 · 0.5654 | 0.8091 | 0.9643 |
| `ranked/k_r3` | r1 | 0.8278 | 0.7908 · 0.8445 · 0.8462 | 0.8462 | 0.9572 | 0.6860 · 0.7557 · 0.7780 | 0.7780 | 0.9527 |
| `ranked/k_r3` | r2 | 0.8278 | 0.7889 · 0.7778 · 0.7884 | 0.7884 | 0.9616 | 0.9244 · 0.8481 · 0.7273 | 0.9244 | 0.9655 |
| `reasoned_loop/i_r1` | r2 | 0.7400 | 0.8005 · 0.8402 · 0.9579 | 0.9579 | 0.9464 | 0.8843 · 0.8827 · 0.9233 | 0.9233 | 0.9545 |
| `reasoned_loop/i_r1` | r3 | 0.7400 | 0.9418 · 0.7879 · 0.9165 | 0.9418 | 0.9542 | 0.7433 · 0.8033 · 0.7880 | 0.8033 | 0.9597 |
| `reasoned_loop/i_r2` | r1 | 0.6957 | 0.6970 · 0.6836 · 0.5551 | 0.6970 | 0.9519 | 0.8858 · 0.7995 · 0.7247 | 0.8858 | 0.9682 |
| `reasoned_loop/i_r2` | r3 | 0.6957 | 0.6266 · 0.6929 · 0.6391 | 0.6929 | 0.9449 | 0.7593 · 0.9121 · 0.8655 | 0.9121 | 0.9595 |
| `reasoned_loop/i_r3` | r1 | 0.8021 | 0.6487 · 0.4566 · 0.4322 | 0.6487 | 0.9418 | 0.7719 · 0.6551 · 0.9592 | 0.9592 | 0.9568 |
| `reasoned_loop/i_r3` | r2 | 0.8021 | 0.5904 · 0.6765 · 0.4367 | 0.6765 | 0.9315 | 0.7980 · 0.7569 · 0.6574 | 0.7980 | 0.9498 |

---

## What was seen before the signature

§0 gave these figures. They are kept here because no record owned them.

**What this model had written from the labels alone**, in
`PLAN_CORRECTIONS.md`'s and `PLAN_RANKED.md`'s at-once asks: three answers for
each of nine of these lists, with the catalogue and 173 to 235 labels. Read by
traffic:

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
  and 0.946. All of them have 0.820, 0.868 and 0.908.
- **The pick, on those answers**, was the best of the three in all 18 pairs of a
  list and a draw, under `again`'s log and under `after`'s. `checked`'s own list
  scored above every answer in all 18 under its own log.

**Learners with no model, on 27 bases kept out of the plan**: the last ones of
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

**The tree run whole**, on the same bases under their other draw and on
`PLAN_MODEL_EDIT.md`'s twenty copies of the hidden policy with six damages, in
quartiles:

| bases | arm | right, by traffic | right, over the space | the two rarest queues | rules, median |
|---|---|---|---|---|---|
| 27 grown | `checked` | 0.922 · 0.934 · 0.945 | 0.563 · 0.714 · 0.764 | 0.356 · 0.550 · 0.621 | 63 |
| 27 grown | `tree` | 0.945 · 0.954 · 0.963 | 0.621 · 0.668 · 0.704 | 0.282 · 0.452 · 0.529 | 91 |
| 20 copies | `checked` | 0.972 · 0.982 · 0.990 | 0.865 · 0.944 · 0.973 | 0.806 · 0.943 · 1 | 34.5 |
| 20 copies | `tree` | 0.971 · 0.978 · 0.981 | 0.738 · 0.763 · 0.769 | 0.558 · 0.592 · 0.602 | 74.5 |

- **It ended above `checked` on all 27 grown bases, under both draws**, by
  0.0006 to 0.0483. On the copies it won 7 of 20.
- **What it added shrank as the repair got better.** Where `checked` ended
  between 0.945 and 0.97 it added 0.0006 to 0.0103, in ten runs of ten.
- **It lost the two rarest queues** on 23 of the 27 and on all 20 copies.
- **Over the space** it was above `checked` on 9 of 27 and on 2 of 20.

**What the lines asked for.** The hidden policy's own list with some of its
rules damaged, sixty draws of each, by traffic. 0.955 is `checked`'s median on
the twelve lists:

| rules damaged | right | above 0.955, of 60 |
|---|---|---|
| 1 | 0.970 · 0.989 · 0.996 | 46 |
| 2 | 0.925 · 0.968 · 0.983 | 36 |
| 3 | 0.848 · 0.926 · 0.970 | 18 |
| 4 | 0.815 · 0.889 · 0.951 | 12 |
| 6 | 0.775 · 0.827 · 0.888 | 4 |

---

## What this does not settle

The plan's §12 declared the first ten before it ran, and nothing here moves
them. The other five came with the record.

1. **Lists grown from another policy, another stream or by another model.**
   There is one of each here.
2. **Whether another text or another model would write a better list.**
3. **What the catalogue or the manual would add** to a rewriting.
4. **What becomes of a list written again.** No arrival comes after it. Whether
   a short list is easier to repair than a patched one nobody has read.
5. **Why the tree gains.** Its pruning, its splits and the labels it reads come
   together.
6. **A tree over anything but this traffic.** It learns from tickets drawn from
   the distribution that scores it, and over the space it loses.
7. **How to keep the rarest queues in a rewriting.** `RW-e` offers no guard.
8. **A reviewer who errs, and a policy that changes.** A rewriting spreads what
   it reads.
9. **Writing the list again more than once**, or in the middle of a run.
10. **What the channel costs.** To hear half the errors a deployment would have
    to review half of its decisions.
11. **Why the model loses so much of a list it was told is mostly right.** The
    prompt says that what it does not write is lost, and its reasoning is kept,
    uncoded.
12. **Whether the tree would go on gaining** if its list were repaired in turn.
    It is a list of 80 rules in the median, none of them the policy's.
13. **Whether a person could keep such a list.** None of the tree's rules is the
    policy's, and nobody has read them for sense.
14. **Whether the model and the tree could be put together.** The model recalls
    more of the rarest queues and the tree more of the traffic, and no arm took
    from both.
15. **What a model would do with the counts of its own answer.** The log refused
    every rewriting of the repaired list, and no arm showed the model what it
    had lost.

---

## Files

| file | what it is |
|---|---|
| [`sample.json`](sample.json) | Stage A: the system prompt, the 48 messages' digests and §1's counts |
| [`smoke.json`](smoke.json) | the smoke run: an ask an arm on each of two bases kept out of the plan. No row reads it |
| [`pass1.json`](pass1.json), [`pass2.json`](pass2.json), [`pass3.json`](pass3.json) | the three passes: every ask with its messages' digest, its answer and reasoning, its use, and `call_attempts` |
| [`score.json`](score.json) | Stage C: the checks, the five verdicts with each list's, the readings of `RW-f`, and every run of every arm with all its answers |
| `FINDINGS_REWRITE.md` | this record |

The code is `rewrite/`: `plan.py`, `material.py`, `texts.py`, `lists.py`,
`ask.py`, `sample.py`, `gates.py` and `score.py`, with `tests/test_rewrite.py`.

    python3 -m rewrite.ask --dry-run               # RW-g1..RW-g4; must pass first
    PYTHONHASHSEED=0 python3 -m rewrite.sample     # Stage A: the messages' digests
    PYTHONHASHSEED=0 python3 -m rewrite.score      # Stage C: RW-a to RW-e, the readings of RW-f
    PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session smoke   # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session pass1   # then pass2 and pass3, in that order
