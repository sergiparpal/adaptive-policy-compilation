# The model as its own reviewer, on the nested rules' lever — findings

Record opened on December 9, 2026, under [`PLAN_REVIEWER.md`](../PLAN_REVIEWER.md).
Sergi signed §0 on 2026-12-09, before any figure below existed, in a commit of
its own: `f3f8b79` on the branch of #353, which is `2eb38f8` on `main`.
- **The plan, its package, the signature, Stage A, the smoke run and both
  passes** reached `main` in #353, merged by rebase on 2026-12-09 at Sergi's
  word, once CI was green.
- **Stage C, this record, the banner that closes the plan and the indexes**
  reached `main` in #354, merged by rebase on 2026-12-09 at Sergi's word, once
  CI was green. Its branch had been cut from `00547fa`, #353's last commit on
  `main`.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

Every record names in its `_env` the commit it was written from. Four were
written on the branch of #353, and the rebase merge gave those commits new
hashes on `main`. Each pair has the same subject, the same tree and the same
`git patch-id --stable`. Stage C's record was written from `main` itself.

| record | written from | the same commit on `main` | code digest | `git_dirty`, `code_dirty` |
|---|---|---|---|---|
| `sample.json` | `f3f8b79`, the signature, on the branch of #353 | `2eb38f8` | `803e38b4b88761d0` | true, false |
| `ask_smoke.json` | `22a10b6`, Stage A's commit, on the branch of #353 | `f282ea0` | `803e38b4b88761d0` | true, false |
| `ask_pass1.json` | `b565d16`, the smoke run's commit, on the branch of #353 | `8c79079` | `803e38b4b88761d0` | true, false |
| `ask_pass2.json` | `a31b9b3`, pass 1's commit, on the branch of #353 | `d844791` | `803e38b4b88761d0` | true, false |
| `score.json` | `00547fa`, pass 2's commit, on `main` | itself; `a2f3b95` on the branch of #353 | `803e38b4b88761d0` | true, false |

**`code_dirty` is false in every record, and all five carry one code digest.**
The digest reads the code's Python files, and none changed from the package's
commit, `6bf0918` on `main`, through `00547fa`. Rebuilt from git's trees, it is
still the same at the merge of #354, `5951cd6`: no file it reads changed from
the package's commit through it.

**`git_dirty` is true in every record, for files that are not the
repository's.** Empty placeholder files sat untracked in the repository's root
throughout, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as §5 of
the plan foresaw. No module reads them, and no commit staged one.

**This record owns every figure in it.**

**All three stages ran on 2026-12-09. `RV-c` holds, thinly. `RV-a`, `RV-b`,
`RV-d` and `RV-e` are refuted, none thinly. `RV-f` is reported.** All 3,494 asks
came back valid at their first attempt, from the pinned provider, and no ticket
abstained.

- **Fifty of the model's own answers built about what setting every nested rule
  aside builds** (`RV-a` refuted). Its configuration decides 0.6567, 0.6827 and
  0.6757 of the space, against the guard's 0.6547, 0.6781 and 0.6783 and keep's
  0.7495, 0.6861 and 0.5987. It lies under the higher of the two in every run:
  by 12,470 points in L r1, 455 in L r2 and 340 in L r3, where leaving out any
  one of four answers would lift it above.
- **It reaches the higher of the best ranking and at once in no run** (`RV-b`
  refuted): 16,515, 3,550 and 13,000 points short. It lies above at once in
  L r2, and above the best ranking in L r3.
- **In the keyword half it decides as many points right as the guard, 50,400 of
  67,200, in every run and both passes**, and so does every compiled reviewer.
  At every unit of §0's figure 3 that an answer reached, the answers named
  `SECURITY_INCIDENT`, as the catalogue's one line on security reads. So the
  model set aside the loop's rule for the policy's exception, `R0085` in L r1
  and `R0210` in L r3, which the oracle kept, and `R0120` in L r2.
- **Its wrong answers cost the lever more than as many placed at random**
  (`RV-c` holds, thin). In L r1 its configuration lies under all 25 shuffled
  reviewers, 13 of which decide the whole keyword half. In L r2 and L r3 it
  lies inside their range, and in L r3 pass 2 lies above its own median, which
  fell in another cluster.
- **Asked ticket by ticket, it reviewed worse than the same catalogue compiled
  in one answer** (`RV-d` refuted, the bet). Every compiled reviewer was wrong
  less often at the askable tickets, in every run, and the median compile
  decides 3,390, 395 and 535 points more.
- **Outside the keyword half its answers gain nothing over keep** (`RV-e`
  refuted): 37,865, 41,355 and 40,420 points, against 41,935, 45,170 and
  46,870.
- **The model named the policy's queue at 801 of the 1,743 arriving tickets in
  pass 1, and at 807 in pass 2**, and the same queue in both at 1,431. At the
  fifty tickets the lever asked first it was right at 11, 13 and 14 in pass 1.

---

## Stage A — the checks, the design and the references

**What was run.** `PYTHONHASHSEED=0 python3 -m reviewer.sample`, on 2026-12-09,
from `f3f8b79`, the signature, on the branch of #353. It wrote its record at
14:40, in four and a half minutes, most of them the suite's.
- **`RV-g1` to `RV-g3` passed, with the suite green, 4,720 tests, and `RV-g4`
  read the plan signed**: one signature line, and no blank one.
- **The design:** the 1,743 distinct arriving tickets, one ask each with its
  digest, and three sessions: the smoke run's 8 asks and each pass's 1,743, each
  pass in its own seeded order.
- **§0's figures 1, 2 and 4 came back as declared.** Stage A recomputed them
  and wrote them, and none failed to come back.
- **The record** is [`sample.json`](sample.json). It keeps the texts and their
  digests; each run's pool, cells, askable tickets and units, each unit with its
  queue, points, rules, conditions and reach under keep; `PLAN_NESTED.md`'s
  comparators and the oracle's arms, with that record's hash; the five compiled
  bases, installed, with how many tickets each decides and with which queue; the
  catalogue at once, as `PLAN_CORRECTIONS.md`'s record scored it; and
  `PLAN_QUEUE_ALONE.md`'s 81 level-1 plain asks, in both of its passes.

> **PROVENANCE, STAGE A: REPORTED, NOT ADJUDICATED.** Its references were
> recomputed after the signature. §0's figures 1, 2 and 4 had been counted
> before it, as §0 says. Zero API calls.

---

## Stage B — the asks

**What was run.** `reviewer/ask.py`: `PLAN_QUEUE_ALONE.md`'s plain question at
level 1, byte for byte, with reasoning on at high effort and 16,000 tokens,
pinned to DeepInfra's fp8 endpoint (§2.8). It asks through
`placement/protocol.py`'s asker, `PLAN_FIRST_MATCH.md`'s calls under the loop's
request, four at a time through `harness/ask_pool.py` (§2.5).
- **The smoke run** asked eight of the 291 arrivals in no pool, on 2026-12-09 at
  14:56. The agent launched it detached from its harness, and committed its
  record alone. Its check passed: every answer was valid, and every attempt was
  served by DeepInfra, reasoned and ended `stop`. With no refusal for the rate,
  the passes ran four at a time.
- **The two passes** were launched by the agent, as Sergi chose under §2.7,
  through a supervisor detached from the agent's harness, at 15:22.
  - **What it did.** It ran pass 1, then pass 2, and committed each record
    alone, through the pre-commit hook. Then it pushed the record to #353, which
    had been opened at Sergi's word after the smoke run.
  - **What it never did.** It never passed the overwrite flag, never skipped the
    hook, and never merged.
- **No session stopped.** Each ran in one launch and none was resumed. No ask
  was asked again, since every first answer was valid.

| session | asks | first answer kept | last answer kept | valid | failed | asked again | abstaining |
|---|---|---|---|---|---|---|---|
| smoke run | 8 | 2026-12-09 14:56:28 | 2026-12-09 14:56:33 | 8 | 0 | 0 | 0 |
| pass 1 | 1,743 | 2026-12-09 15:26:22 | 2026-12-09 15:53:29 | 1,743 | 0 | 0 | 0 |
| pass 2 | 1,743 | 2026-12-09 16:01:57 | 2026-12-09 16:29:11 | 1,743 | 0 | 0 | 0 |

**Every attempt of the three sessions was served by DeepInfra, reasoned and
ended `stop`.** None was refused for the rate, so none was waited out, and every
ask is one attempt.

| session | median prompt tokens | median completion tokens | median reasoning tokens | median seconds | mean seconds | billed, by generation id |
|---|---|---|---|---|---|---|
| smoke run | 805.5 | 530.5 | 515 | 3.71 | 3.72 | $0.0012 |
| pass 1 | 805 | 544 | 529 | 3.55 | 3.74 | $0.2142 |
| pass 2 | 805 | 535 | 520 | 3.58 | 3.75 | $0.2080 |

**The bill was $0.4234 in all**, the smoke run's $0.0012 included, for 3,494
attempts, every one billed. It is read by generation id, with the key in the
environment, and kept outside git.
- **§1 expected one to three dollars.** The 3,486 asks of the two passes cost
  $0.4222.
- **The effective price** is the bill over the prompt tokens plus twice the
  completion tokens. A million such tokens cost $0.0826 in the smoke run,
  $0.0629 in pass 1 and $0.0616 in pass 2.
- **The time.** Each pass took 27 minutes from its first kept answer to its
  last, with four asks in flight. §1 expected five to ten hours for both. The
  model reasoned a median of 529 and 520 tokens an ask, where the loop's first
  call reasoned medians of 4,296 to 4,790 in `PLAN_DEFAULT.md`'s sessions, on
  the same pin.

**What was seen before Stage C, declared here.** The asker's console printed
counts and hours, and no answer. No log of the three sessions and no commit
message holds a queue's name. What the agent read of the sessions before Stage C
was the smoke check's verdict, each session's counts, and the bills by
generation id. No answer was read.

---

## Stage C — the five adjudications

**What was run.** `PYTHONHASHSEED=0 python3 -m reviewer.score`, on 2026-12-09,
from `00547fa`, after #353 had merged, on the branch of #354. It ran detached
from the agent's harness.
- **It started at 16:55 and wrote its record at 17:02**, in 410.8 seconds.
  - **The checks** ran first, the suite among them, green: 4,720 tests, 5
    skipped.
  - **The three runs** ran side by side, L r1 in 138.1 seconds, L r2 in 129.0
    and L r3 in 84.8. They installed 510, 548 and 353 configurations, each into
    a fresh rung 2 engine.
- **Its dry run ran first.** In both, `RV-g1` to `RV-g4` passed again.
- **Every arm replayed.** Each chosen, drawn and walked arm asked its reviewer's
  answers again and built the same configurations. Each pass's configuration
  at fifty, rebuilt from its answers, was the arm's.
- **The record** is [`score.json`](score.json), 0.45 MB, committed alone as
  `19a616e` on the branch of #354. On `main` that commit is `7fc685f`, with the
  same subject, tree and `git patch-id --stable`. Zero API calls.

**No ticket abstained**, so every row has its value in every run, and no run's
fifty answers hold an abstention.

**Each statistic is an exact fraction of the space, or a count of points,
compared with its line exactly.** The record keeps each as its fraction, its
decimal and its points.

| row | the model's configuration after fifty answers, over the space, against the line | L r1 | L r2 | L r3 | verdict |
|---|---|---|---|---|---|
| `RV-a` | above the higher of keep and the guard | **0.6567** against **0.7495** | **0.6827** against **0.6861** | **0.6757** against **0.6783** | **refuted** |
| `RV-b` | above the higher of the best ranking and at once | **0.6567** against **0.7796** | **0.6827** against **0.7091** | **0.6757** against **0.7725** | **refuted** |
| `RV-c` | below the median of the 25 shuffled reviewers' shares | **0.6567** against **0.7899** | **0.6827** against **0.7019** | **0.6757** against **0.7284** | **holds**, thin |
| `RV-d` | above the median of the five compiled reviewers' shares | **0.6567** against **0.6820** | **0.6827** against **0.6856** | **0.6757** against **0.6797** | **refuted** |
| `RV-e` | outside the keyword half, in points, above keep's | **37,865** against **41,935** | **41,355** against **45,170** | **40,420** against **46,870** | **refuted** |

`RV-f` is reported, and everything below that is not in the table is its.

**Each run, beside its line and pass 2:**

| row | run | pass 1 | the line | pass 2 | its own line | thin, and why |
|---|---|---|---|---|---|---|
| `RV-a` | L r1 | 0.6567 | 0.7495 | 0.6630 | the same | — |
| `RV-a` | L r2 | 0.6827 | 0.6861 | 0.6757 | the same | — |
| `RV-a` | L r3 | 0.6757 | 0.6783 | 0.6765 | the same | one answer decides it: leaving out the 24th, the 27th, the 31st or the 42nd of the fifty answers turns it |
| `RV-b` | L r1 | 0.6567 | 0.7796 | 0.6630 | the same | — |
| `RV-b` | L r2 | 0.6827 | 0.7091 | 0.6757 | the same | — |
| `RV-b` | L r3 | 0.6757 | 0.7725 | 0.6765 | the same | — |
| `RV-c` | L r1 | 0.6567 | 0.7899 | 0.6630 | 0.7666 | — |
| `RV-c` | L r2 | 0.6827 | 0.7019 | 0.6757 | 0.7103 | the model's share lies inside the comparators' range |
| `RV-c` | L r3 | 0.6757 | 0.7284 | 0.6765 | 0.6041 | the model's share lies inside the comparators' range; pass 2 falls on the other side |
| `RV-d` | L r1 | 0.6567 | 0.6820 | 0.6630 | 0.6820 | — |
| `RV-d` | L r2 | 0.6827 | 0.6856 | 0.6757 | 0.6856 | the model's share lies inside the comparators' range |
| `RV-d` | L r3 | 0.6757 | 0.6797 | 0.6765 | 0.6797 | — |
| `RV-e` | L r1 | 37,865 | 41,935 | 38,705 | the same | — |
| `RV-e` | L r2 | 41,355 | 45,170 | 40,415 | the same | — |
| `RV-e` | L r3 | 40,420 | 46,870 | 40,525 | the same | — |

**One hold is thin, and no refutation is.**
- **`RV-c`'s hold is thin in L r2 and L r3.** In both, the model's share lies
  inside the shuffled reviewers' range. In L r3, pass 2's share, 0.6765, lies
  above the median of its own 25 shuffled reviewers, 0.6041, which fell in
  another cluster (*The shuffled reviewers*, below).
- **`RV-a`'s L r3 is thin, and turns nothing.** Leaving out any one of four
  answers would lift the configuration above the guard (*The fifty answers*,
  below). The record counts the answers from zero, so its account names the
  24th as answer 23. L r1 and L r2 refute the row, and neither is thin.
- **`RV-d`'s L r2 is thin, and turns nothing.** The model's share lies inside
  the five compiled reviewers' range. L r1 and L r3 refute the row, each under
  every compiled reviewer.
- **Pass 2 turned one run of one row**: `RV-c`'s L r3. In every other run of
  every row it falls on pass 1's side.

**The comparators' spread**, each the share of its configuration after fifty
answers of the chosen label arm:

| run | reviewer | least | lower quartile | median | upper quartile | most | wrong at the askable tickets |
|---|---|---|---|---|---|---|---|
| L r1 | 25 shuffled, at pass 1's count | 0.6898 | 0.7606 | 0.7899 | 0.8186 | 0.8302 | 361 |
| L r1 | 25 shuffled, at pass 2's count | 0.6974 | 0.7504 | 0.7666 | 0.8159 | 0.8294 | 357 |
| L r1 | the five compiled | 0.6638 | 0.6811 | 0.6820 | 0.6820 | 0.6847 | 319, 355, 341, 295, 291 |
| L r2 | 25 shuffled, at pass 1's count | 0.6693 | 0.6871 | 0.7019 | 0.7164 | 0.7228 | 328 |
| L r2 | 25 shuffled, at pass 2's count | 0.6622 | 0.6917 | 0.7103 | 0.7198 | 0.7295 | 330 |
| L r2 | the five compiled | 0.6794 | 0.6806 | 0.6856 | 0.7005 | 0.7061 | 270, 325, 310, 269, 271 |
| L r3 | 25 shuffled, at pass 1's count | 0.5753 | 0.6022 | 0.7284 | 0.8452 | 0.8533 | 295 |
| L r3 | 25 shuffled, at pass 2's count | 0.5742 | 0.5987 | 0.6041 | 0.8393 | 0.8533 | 296 |
| L r3 | the five compiled | 0.6792 | 0.6792 | 0.6797 | 0.6917 | 0.6956 | 253, 287, 275, 245, 225 |

**The drafter expected `RV-a`, `RV-b`, `RV-c` and `RV-e` to be refuted, `RV-a`
thinly, and `RV-d` to hold.** `RV-d` was its bet, at no better than even odds.
Its expectations on the keyword's region were a reading of closed records, and
§0 said so.
- **Three of the five came out as expected**: `RV-a`, `RV-b` and `RV-e` are
  refuted. `RV-a`'s refutation is not thin, though one of its runs is.
- **`RV-c` holds, thinly, where the drafter expected it refuted.** It expected
  so in L r2 if the model read `R0120`'s ticket by the keyword's line, and the
  model did: both answers in `R0120`'s reach named `SECURITY_INCIDENT`, and its
  configuration set the unit aside, in both passes. The error that helps did not
  lift the model's configuration to the median of the shuffled reviewers'.
- **`RV-d`, the bet, is refuted.** The compile read the same line, and outside
  the keyword half it decided more.

That is a fact about this plan, and the scoreboard counts it.

### What the verdicts say

- **Under the catalogue, the model reviews the keyword's region by the one line
  it gives security.** At every unit of §0's figure 3 that an answer reached, in
  every run and both passes, the answers named `SECURITY_INCIDENT`. Its
  configuration then decides as many points of the keyword half as the guard,
  50,400 of 67,200, in every run, and so does every compiled reviewer. The
  16,800 points between it and the oracle there, in L r1 and L r3, are as many
  as the region of the rule the oracle kept and the model set aside: `R0085` and
  `R0210`, the loop's rules for the policy's exception, of the same conditions
  in both runs. The drafter's first reading, in §0, was the model's.
- **Outside the keyword half, fifty answers set aside about what the guard sets
  aside.** In pass 1 the model's configuration lies 275 points above the
  guard's there in L r1, 620 above in L r2 and 340 under in L r3, and 3,815 to
  6,450 points under keep's. At the fifty tickets the lever asked first, the
  model was right at 11, 13 and 14. Over every arriving ticket, at the tickets
  of three queues it was almost never right: `T3_ENGINEERING`'s, 6 of 105;
  `ACCOUNT_MANAGER`'s, 7 of 108; and `SELF_SERVICE_DEFLECT`'s, 53 of 379.
- **Its errors cost more than random ones at the same count, in the keyword
  half and outside it** (`RV-c` holds, thin). A shuffled reviewer errs at the
  exception's ticket only where its draw puts an error, and then names one of
  seven queues at random. In L r1, 13 of the 25 shuffled reviewers decide the
  whole keyword half and 8 more decide 58,800 of it, where the model's errors
  set the exception's rule aside in both passes. The four that decide 50,400 of
  it, as the model does, still decide more of the space. In L r2 no reviewer,
  the oracle included, decides the whole half, and the model's share lies
  inside the shuffled reviewers' range.
- **Ticket by ticket did not beat a compile in one answer** (`RV-d` refuted,
  the bet). The bet was that a ticket asked alone is read whole, where a
  compiled base decides contested cells by its list's order. At the askable
  tickets every compiled reviewer was wrong less often than the model asked
  alone: at 291 to 355 of 537 in L r1, against 361; at 269 to 325 of 499 in
  L r2, against 328; and at 225 to 287 of 425 in L r3, against 295. In the
  keyword half both read the same line.
- **Read together, the rows point at what the catalogue says more than at how
  the model is asked.** In the keyword half the model's own answers, every
  compile of the same catalogue and the guard decide as many points, and in
  L r1 and L r3 the oracle decides more by as many points as the exception's
  rule holds. Outside it, the answers and every compile fall under keep, the
  median compile less far. A reviewer of this lever has to know what the
  catalogue does not say. Whether a manual that says it, another model or a
  reviewer asked whether to defer does better is §12's, and is not settled
  here.
- **Pass 2 says the same.** Its configurations decide 0.6630, 0.6757 and 0.6765
  of the space, the same keyword half, and the same side of every line but
  `RV-c`'s in L r3.

---

## The readings of `RV-f`

### Both halves

Each configuration after fifty answers of the chosen label arm, in points right
of each half of the space:

| run | configuration | over the space | the keyword half, of 67,200 | outside it, of 67,200 |
|---|---|---|---|---|
| L r1 | keep | 0.7495 | 58,800 | 41,935 |
| L r1 | the guard | 0.6547 | 50,400 | 37,590 |
| L r1 | the oracle at fifty | 0.8386 | 67,200 | 45,510 |
| L r1 | the model, pass 1 | 0.6567 | 50,400 | 37,865 |
| L r1 | the model, pass 2 | 0.6630 | 50,400 | 38,705 |
| L r1 | the five compiled | 0.6638 to 0.6847 | 50,400 | 38,815 to 41,620 |
| L r2 | keep | 0.6861 | 47,040 | 45,170 |
| L r2 | the guard | 0.6781 | 50,400 | 40,735 |
| L r2 | the oracle at fifty | 0.7286 | 50,400 | 47,530 |
| L r2 | the model, pass 1 | 0.6827 | 50,400 | 41,355 |
| L r2 | the model, pass 2 | 0.6757 | 50,400 | 40,415 |
| L r2 | the five compiled | 0.6794 to 0.7061 | 50,400 | 40,910 to 44,500 |
| L r3 | keep | 0.5987 | 33,600 | 46,870 |
| L r3 | the guard | 0.6783 | 50,400 | 40,760 |
| L r3 | the oracle at fifty | 0.8549 | 67,200 | 47,700 |
| L r3 | the model, pass 1 | 0.6757 | 50,400 | 40,420 |
| L r3 | the model, pass 2 | 0.6765 | 50,400 | 40,525 |
| L r3 | the five compiled | 0.6792 to 0.6956 | 50,400 | 40,880 to 43,090 |

### The units, and the answers behind them

The units of §0's figure 3, by the points each matches, with the oracle's side
and the model's after fifty answers of pass 1. Pass 2 set each on the same side,
on the same answers.

| run | unit | queue | points it matches | its reach | the oracle at fifty | the model at fifty, pass 1 | the answers in its reach, pass 1 |
|---|---|---|---|---|---|---|---|
| L r1 | `R0061` | `T2_TECHNICAL` | 16,800 | 8,400 | set aside | set aside | `SECURITY_INCIDENT`, `SECURITY_INCIDENT` |
| L r1 | `R0085` | `T2_TECHNICAL` | 16,800 | 16,800 | kept | set aside | `SECURITY_INCIDENT`, `SECURITY_INCIDENT` |
| L r1 | `R0024` | `T1_GENERAL` | 13,440 | — | kept | kept | none |
| L r2 | `R0054` | `T1_GENERAL` | 33,600 | — | kept | kept | none |
| L r2 | `R0120` | `T2_TECHNICAL` | 33,600 | 12,600 | kept | set aside | `SECURITY_INCIDENT`, `SECURITY_INCIDENT` |
| L r2 | `R0038` | `T1_GENERAL` | 16,800 | — | kept | kept | none |
| L r2 | `R0115` | `SELF_SERVICE_DEFLECT` | 16,800 | — | kept | kept | none |
| L r2 | `R0265` | `T1_GENERAL` | 16,800 | 10,080 | set aside | set aside | `SECURITY_INCIDENT`, `SECURITY_INCIDENT` |
| L r3 | `R0104` | `T2_TECHNICAL` | 50,400 | 16,800 | set aside | set aside | `SECURITY_INCIDENT`, `SECURITY_INCIDENT`, `SECURITY_INCIDENT` |
| L r3 | `R0016` | `T2_TECHNICAL` | 33,600 | 16,800 | set aside | set aside | `SECURITY_INCIDENT`, `SECURITY_INCIDENT`, `SECURITY_INCIDENT` |
| L r3 | `R0210` | `T2_TECHNICAL` | 16,800 | 16,800 | kept | set aside | `SECURITY_INCIDENT`, `SECURITY_INCIDENT`, `SECURITY_INCIDENT` |

**Beyond those units the configurations part more.** The model's configuration
sets aside more units than the oracle's in every run and both passes, and the
two differ in 13 to 28 units:

| run | configuration | units set aside | set aside where the oracle kept them | kept where the oracle set them aside |
|---|---|---|---|---|
| L r1 | the oracle at fifty | 10 | — | — |
| L r1 | the model, pass 1 | 12 | 10: `R0085`, `R0128`, `R0130`, `R0155`, `R0117`, `R0129`, `R0065`, `R0091`, `R0208`, `R0218` | 8: `R0108`, `R0161`, `R0048`, `R0046`, `R0280`, `R0068`, `R0177`, `R0007` |
| L r1 | the model, pass 2 | 14 | 11: `R0085`, `R0128`, `R0130`, `R0155`, `R0266`, `R0117`, `R0129`, `R0065`, `R0091`, `R0208`, `R0218` | 7: `R0108`, `R0161`, `R0048`, `R0046`, `R0280`, `R0068`, `R0177` |
| L r2 | the oracle at fifty | 12 | — | — |
| L r2 | the model, pass 1 | 18 | 13: `R0120`, `R0016`, `R0028`, `R0029`, `R0048`, `R0236`, `R0263`, `R0085`, `R0260`, `R0138`, `R0106`, `R0129`, `R0242` | 7: `R0198`, `R0209`, `R0240`, `R0134`, `R0058`, `R0166`, `R0156` |
| L r2 | the model, pass 2 | 22 | 19: `R0120`, `R0016`, `R0028`, `R0255`, `R0029`, `R0005`, `R0048`, `R0236`, `R0263`, `R0131`, `R0085`, `R0175`, `R0260`, `R0112`, `R0138`, `R0082`, `R0093`, `R0106`, `R0242` | 9: `R0198`, `R0209`, `R0240`, `R0134`, `R0058`, `R0166`, `R0217`, `R0156`, `R0152` |
| L r3 | the oracle at fifty | 7 | — | — |
| L r3 | the model, pass 1 | 11 | 9: `R0210`, `R0078`, `R0202`, `R0059`, `R0178`, `R0267`, `R0140`, `R0216`, `R0039` | 5: `R0232`, `R0011`, `R0242`, `R0208`, `R0156` |
| L r3 | the model, pass 2 | 12 | 9: `R0210`, `R0078`, `R0202`, `R0059`, `R0178`, `R0267`, `R0140`, `R0216`, `R0039` | 4: `R0232`, `R0011`, `R0242`, `R0156` |

### The fifty answers

What the model answered at the fifty tickets the chosen label arm asked first:

| run | wrong, of the fifty | named `SECURITY_INCIDENT` | of them wrong | what the wrong answers named most |
|---|---|---|---|---|
| L r1, pass 1 | 39 | 4 | 2 | `T2_TECHNICAL` 13, `ONCALL_ESCALATION` 10, `T1_GENERAL` 7 |
| L r1, pass 2 | 39 | 4 | 2 | `T2_TECHNICAL` 13, `ONCALL_ESCALATION` 11, `T1_GENERAL` 6 |
| L r2, pass 1 | 37 | 8 | 8 | `T2_TECHNICAL` 9, `SECURITY_INCIDENT` 8, `ONCALL_ESCALATION` 7 |
| L r2, pass 2 | 41 | 8 | 8 | `T2_TECHNICAL` 10, `ONCALL_ESCALATION` 9, `T1_GENERAL` 9 |
| L r3, pass 1 | 36 | 9 | 3 | `ONCALL_ESCALATION` 13, `T2_TECHNICAL` 10, `SELF_SERVICE_DEFLECT` 5 |
| L r3, pass 2 | 34 | 9 | 3 | `ONCALL_ESCALATION` 14, `T2_TECHNICAL` 11, `SECURITY_INCIDENT` 3 |

**In L r3, four answers each decide `RV-a`.** Without any one of them, the
configuration rebuilt from the other 49 lies above the guard's 91,160 points:

| answer, of the fifty | ticket | its unit | the model named | the policy's queue | without it, over the space |
|---|---|---|---|---|---|
| 24th | 5946 | `R0202` | `ONCALL_ESCALATION` | `T3_ENGINEERING` | 91,660, 0.6820 |
| 27th | 1265 | `R0216` | `ONCALL_ESCALATION` | `T2_TECHNICAL` | 91,660, 0.6820 |
| 31st | 38038 | `R0267` | `T2_TECHNICAL` | `T1_GENERAL` | 91,240, 0.6789 |
| 42nd | 10090 | `R0202` | `ONCALL_ESCALATION` | `T3_ENGINEERING` | 91,660, 0.6820 |

Three of the four named `ONCALL_ESCALATION` at a ticket of another queue, in the
reach of `R0202` or `R0216`. The model's configuration sets both units aside,
and the oracle's keeps them.

### The model's answers over the tickets

| where | pass 1 right | pass 2 right | of |
|---|---|---|---|
| the 1,743 tickets | 801 (46.0%) | 807 (46.3%) | 1,743 |
| L r1, the arrivals' pool | 484 (39.0%) | 485 (39.1%) | 1,241 |
| L r1, the askable tickets | 176 (32.8%) | 180 (33.5%) | 537 |
| L r1, the fifty asked | 11 (22.0%) | 11 (22.0%) | 50 |
| L r2, the arrivals' pool | 435 (38.8%) | 435 (38.8%) | 1,122 |
| L r2, the askable tickets | 171 (34.3%) | 169 (33.9%) | 499 |
| L r2, the fifty asked | 13 (26.0%) | 9 (18.0%) | 50 |
| L r3, the arrivals' pool | 356 (33.1%) | 362 (33.6%) | 1,076 |
| L r3, the askable tickets | 130 (30.6%) | 129 (30.4%) | 425 |
| L r3, the fifty asked | 14 (28.0%) | 16 (32.0%) | 50 |

**By the policy's queue**, over the 1,743 tickets:

| the policy's queue | tickets | named right, pass 1 | pass 2 | what pass 1 named most otherwise |
|---|---|---|---|---|
| `T1_GENERAL` | 229 | 119 | 110 | `T2_TECHNICAL` 90, `SELF_SERVICE_DEFLECT` 20 |
| `T2_TECHNICAL` | 661 | 361 | 374 | `T1_GENERAL` 123, `SELF_SERVICE_DEFLECT` 63 |
| `T3_ENGINEERING` | 105 | 6 | 5 | `T2_TECHNICAL` 80, `ONCALL_ESCALATION` 19 |
| `BILLING_SPECIALIST` | 234 | 228 | 233 | `SELF_SERVICE_DEFLECT` 2, `ONCALL_ESCALATION` 2 |
| `SECURITY_INCIDENT` | 20 | 20 | 20 |  |
| `ACCOUNT_MANAGER` | 108 | 7 | 8 | `T2_TECHNICAL` 60, `BILLING_SPECIALIST` 26 |
| `ONCALL_ESCALATION` | 7 | 7 | 7 |  |
| `SELF_SERVICE_DEFLECT` | 379 | 53 | 50 | `T1_GENERAL` 188, `BILLING_SPECIALIST` 109 |

**Beside keep's decision**, at each run's pool tickets:

| run | keep right, model right | keep right, model wrong | keep wrong, model right | keep wrong, model wrong | names keep's queue | of |
|---|---|---|---|---|---|---|
| L r1, pass 1 | 314 | 566 | 170 | 191 | 456 | 1,241 |
| L r1, pass 2 | 309 | 571 | 176 | 185 | 453 | 1,241 |
| L r2, pass 1 | 289 | 469 | 146 | 218 | 436 | 1,122 |
| L r2, pass 2 | 291 | 467 | 144 | 220 | 421 | 1,122 |
| L r3, pass 1 | 125 | 570 | 231 | 150 | 215 | 1,076 |
| L r3, pass 2 | 135 | 560 | 227 | 154 | 224 | 1,076 |

**Across the two passes** the model named the same queue at 1,431 of the 1,743
tickets, and another at 312. It was right in both at 697, wrong in both at 832,
right in pass 1 alone at 104 and in pass 2 alone at 110.

**Beside `PLAN_QUEUE_ALONE.md`'s answers**, at the 81 tickets where that plan
asked the same bytes with reasoning off, this plan's passes were right at 39 and
34, and that plan's at 34 and 36. This plan's pass 1 named the same queue as
that plan's first pass at 63 of the 81, and its pass 2 at 66.

### The shuffled reviewers

Each shuffled reviewer is the hidden policy, but at as many askable tickets as
the model's pass answered wrongly, where it names one of the seven other queues.
Their configurations fall in clusters by what they decide of the keyword half:

| run | reviewers | deciding 33,600 of the half | 50,400 | 67,200 | another count | the 13th's count |
|---|---|---|---|---|---|---|
| L r1 | 25 shuffled, at pass 1's count | 0 | 4 | 13 | 8 (58,800) | 67,200 |
| L r1 | 25 shuffled, at pass 2's count | 0 | 1 | 12 | 12 (58,800) | 58,800 |
| L r2 | 25 shuffled, at pass 1's count | 0 | 14 | 0 | 11 (43,680, 46,200, 47,040, 51,240) | 50,400 |
| L r2 | 25 shuffled, at pass 2's count | 0 | 13 | 0 | 12 (43,680, 46,200, 47,040, 51,240) | 50,400 |
| L r3 | 25 shuffled, at pass 1's count | 7 | 8 | 10 | 0 | 50,400 |
| L r3 | 25 shuffled, at pass 2's count | 13 | 4 | 8 | 0 | 33,600 |

**`RV-c`'s median says which cluster its 13th reviewer fell in.** In L r3 pass
1's median lies in the middle cluster and pass 2's in the lowest, so the two
passes' medians are 0.7284 and 0.6041 though the model's two configurations lie
105 points apart. The thin label caught it, as `PLAN_SPOTCHECK.md`'s lesson on
banding a median of draws that fall in clusters warned.

### The compiled reviewers

`PLAN_CORRECTIONS.md`'s five at-once asks with no label, each installed as that
plan installed it, answer at a ticket the queue they decide there. None
abstains at any ticket.

| run | compiled reviewer | share | wrong at the askable tickets | abstaining |
|---|---|---|---|---|
| L r1 | 1 | 0.6847 | 319 of 537 | 0 |
| L r1 | 2 | 0.6638 | 355 of 537 | 0 |
| L r1 | 3 | 0.6820 | 341 of 537 | 0 |
| L r1 | 4 | 0.6820 | 295 of 537 | 0 |
| L r1 | 5 | 0.6811 | 291 of 537 | 0 |
| L r2 | 1 | 0.7061 | 270 of 499 | 0 |
| L r2 | 2 | 0.7005 | 325 of 499 | 0 |
| L r2 | 3 | 0.6806 | 310 of 499 | 0 |
| L r2 | 4 | 0.6856 | 269 of 499 | 0 |
| L r2 | 5 | 0.6794 | 271 of 499 | 0 |
| L r3 | 1 | 0.6956 | 253 of 425 | 0 |
| L r3 | 2 | 0.6917 | 287 of 425 | 0 |
| L r3 | 3 | 0.6792 | 275 of 425 | 0 |
| L r3 | 4 | 0.6792 | 245 of 425 | 0 |
| L r3 | 5 | 0.6797 | 225 of 425 | 0 |

### Every arm at every budget

Each arm's share of the space after 10, 50, 100 and 251 answers, or where it
stopped, under the oracle and under each pass's reviewer. *Drawn* is the median
of 25 draws from the arrivals' pool; *repeat* and *spread* are
`PLAN_AGAIN.md`'s selectors; *yes or no* reads the bit derived from each open
answer, never asked. *Stopped at* is the answer after which an arm had nothing
left to ask; a dash marks an arm that had not stopped by 251, and every draw.

| run | reviewer | arm | at 10 | at 50 | at 100 | at 251 | stopped at |
|---|---|---|---|---|---|---|---|
| L r1 | the oracle | chosen, labels | 0.8276 | 0.8386 | 0.8391 | 0.8391 | 222 |
| L r1 | the oracle | chosen, yes or no | 0.8276 | 0.8391 | 0.8391 | 0.8391 | 222 |
| L r1 | pass 1 | chosen, labels | 0.6776 | 0.6567 | 0.6683 | 0.6610 | 242 |
| L r1 | pass 1 | drawn, labels, median of 25 | 0.7433 | 0.6797 | 0.6696 | 0.6640 | — |
| L r1 | pass 1 | repeat, labels | 0.6776 | 0.6567 | 0.6610 | 0.6610 | — |
| L r1 | pass 1 | spread, labels | 0.6776 | 0.6630 | 0.6683 | 0.6610 | 242 |
| L r1 | pass 1 | chosen, yes or no | 0.6690 | 0.6589 | 0.6636 | 0.6636 | 238 |
| L r1 | pass 1 | drawn, yes or no, median of 25 | 0.7378 | 0.6708 | 0.6679 | 0.6624 | — |
| L r1 | pass 1 | repeat, yes or no | 0.6690 | 0.6589 | 0.6651 | 0.6636 | — |
| L r1 | pass 1 | spread, yes or no | 0.6690 | 0.6651 | 0.6636 | 0.6636 | 238 |
| L r1 | pass 2 | chosen, labels | 0.6839 | 0.6630 | 0.6634 | 0.6728 | 242 |
| L r1 | pass 2 | drawn, labels, median of 25 | 0.7430 | 0.6786 | 0.6661 | 0.6604 | — |
| L r1 | pass 2 | repeat, labels | 0.6839 | 0.6630 | 0.6610 | 0.6728 | — |
| L r1 | pass 2 | spread, labels | 0.6839 | 0.6630 | 0.6634 | 0.6728 | 242 |
| L r1 | pass 2 | chosen, yes or no | 0.6753 | 0.6660 | 0.6651 | 0.6651 | 238 |
| L r1 | pass 2 | drawn, yes or no, median of 25 | 0.7382 | 0.6708 | 0.6669 | 0.6615 | — |
| L r1 | pass 2 | repeat, yes or no | 0.6753 | 0.6573 | 0.6573 | 0.6588 | — |
| L r1 | pass 2 | spread, yes or no | 0.6753 | 0.6636 | 0.6651 | 0.6651 | 238 |
| L r2 | the oracle | chosen, labels | 0.7209 | 0.7286 | 0.7286 | 0.7286 | 179 |
| L r2 | the oracle | chosen, yes or no | 0.7176 | 0.7231 | 0.7242 | 0.7242 | 180 |
| L r2 | pass 1 | chosen, labels | 0.6852 | 0.6827 | 0.6824 | 0.6824 | 216 |
| L r2 | pass 1 | drawn, labels, median of 25 | 0.6861 | 0.6670 | 0.6625 | 0.6839 | — |
| L r2 | pass 1 | repeat, labels | 0.6852 | 0.6796 | 0.6809 | 0.6824 | 241 |
| L r2 | pass 1 | spread, labels | 0.6852 | 0.6796 | 0.6824 | 0.6824 | 213 |
| L r2 | pass 1 | chosen, yes or no | 0.6884 | 0.6843 | 0.6840 | 0.6840 | 216 |
| L r2 | pass 1 | drawn, yes or no, median of 25 | 0.6812 | 0.6891 | 0.6872 | 0.6860 | — |
| L r2 | pass 1 | repeat, yes or no | 0.6884 | 0.6812 | 0.6840 | 0.6840 | 240 |
| L r2 | pass 1 | spread, yes or no | 0.6884 | 0.6812 | 0.6840 | 0.6840 | 213 |
| L r2 | pass 2 | chosen, labels | 0.6863 | 0.6757 | 0.6765 | 0.6772 | 223 |
| L r2 | pass 2 | drawn, labels, median of 25 | 0.6850 | 0.6659 | 0.6624 | 0.6813 | — |
| L r2 | pass 2 | repeat, labels | 0.6863 | 0.6757 | 0.6768 | 0.6775 | — |
| L r2 | pass 2 | spread, labels | 0.6863 | 0.6757 | 0.6765 | 0.6772 | 223 |
| L r2 | pass 2 | chosen, yes or no | 0.6872 | 0.6782 | 0.6767 | 0.6767 | 219 |
| L r2 | pass 2 | drawn, yes or no, median of 25 | 0.6812 | 0.6886 | 0.6872 | 0.6844 | — |
| L r2 | pass 2 | repeat, yes or no | 0.6872 | 0.6782 | 0.6770 | 0.6770 | — |
| L r2 | pass 2 | spread, yes or no | 0.6872 | 0.6782 | 0.6767 | 0.6767 | 219 |
| L r3 | the oracle | chosen, labels | 0.8487 | 0.8549 | 0.8552 | 0.8552 | 123 |
| L r3 | the oracle | chosen, yes or no | 0.8487 | 0.8549 | 0.8552 | 0.8552 | 131 |
| L r3 | pass 1 | chosen, labels | 0.6933 | 0.6757 | 0.6757 | 0.6757 | 122 |
| L r3 | pass 1 | drawn, labels, median of 25 | 0.5956 | 0.5851 | 0.6765 | 0.6776 | — |
| L r3 | pass 1 | repeat, labels | 0.6933 | 0.6757 | 0.6757 | 0.6757 | 138 |
| L r3 | pass 1 | spread, labels | 0.6933 | 0.6757 | 0.6757 | 0.6757 | 122 |
| L r3 | pass 1 | chosen, yes or no | 0.6873 | 0.6730 | 0.6730 | 0.6730 | 130 |
| L r3 | pass 1 | drawn, yes or no, median of 25 | 0.5987 | 0.5953 | 0.6839 | 0.6790 | — |
| L r3 | pass 1 | repeat, yes or no | 0.6873 | 0.6730 | 0.6730 | 0.6730 | 143 |
| L r3 | pass 1 | spread, yes or no | 0.6873 | 0.6730 | 0.6730 | 0.6730 | 130 |
| L r3 | pass 2 | chosen, labels | 0.6808 | 0.6765 | 0.6765 | 0.6765 | 127 |
| L r3 | pass 2 | drawn, labels, median of 25 | 0.5976 | 0.5839 | 0.6797 | 0.6797 | — |
| L r3 | pass 2 | repeat, labels | 0.6808 | 0.6765 | 0.6765 | 0.6765 | 143 |
| L r3 | pass 2 | spread, labels | 0.6808 | 0.6757 | 0.6765 | 0.6765 | 127 |
| L r3 | pass 2 | chosen, yes or no | 0.6811 | 0.6738 | 0.6738 | 0.6738 | 135 |
| L r3 | pass 2 | drawn, yes or no, median of 25 | 0.5987 | 0.5987 | 0.6859 | 0.6776 | — |
| L r3 | pass 2 | repeat, yes or no | 0.6811 | 0.6738 | 0.6738 | 0.6738 | 148 |
| L r3 | pass 2 | spread, yes or no | 0.6811 | 0.6738 | 0.6738 | 0.6738 | 135 |

**Under the model's answers, more answers did not help the chosen arm.** In L
r1 it decides 0.6776 after ten answers and 0.6567 after fifty, in L r3 0.6933
and 0.6757. **`PLAN_AGAIN.md`'s selectors moved it little**: at fifty in pass
1, spread decides 0.6630 in L r1 against plain's 0.6567, and the same as plain
or less in the other runs.

### The alarm

A configuration never abstains, so the answers it decides against are its only
alarm. Each configuration's answers that are wrong, and those it decides
against, among the fifty and to 251 or the stop:

| run | reviewer | wrong among the fifty | decided against, of the fifty | at 251 or the stop: wrong | decided against |
|---|---|---|---|---|---|
| L r1 | the oracle | 0 | 7 | 0 | 29 |
| L r1 | pass 1 | 39 | 16 | 182 | 111 |
| L r1 | pass 2 | 39 | 13 | 182 | 96 |
| L r2 | the oracle | 0 | 6 | 0 | 33 |
| L r2 | pass 1 | 37 | 6 | 169 | 42 |
| L r2 | pass 2 | 41 | 7 | 174 | 49 |
| L r3 | the oracle | 0 | 6 | 0 | 14 |
| L r3 | pass 1 | 36 | 15 | 91 | 26 |
| L r3 | pass 2 | 34 | 9 | 97 | 17 |

### The rarest queue

`ONCALL_ESCALATION`'s points each configuration decides right, of the space's
6,300:

| run | keep | the guard | the oracle at fifty | pass 1 at fifty | pass 2 at fifty |
|---|---|---|---|---|---|
| L r1 | 2,940 of 6,300 | 6,300 of 6,300 | 2,940 of 6,300 | 3,780 of 6,300 | 5,040 of 6,300 |
| L r2 | 5,460 of 6,300 | 6,300 of 6,300 | 5,460 of 6,300 | 5,460 of 6,300 | 5,460 of 6,300 |
| L r3 | 4,935 of 6,300 | 6,300 of 6,300 | 4,935 of 6,300 | 6,300 of 6,300 | 6,300 of 6,300 |

### Without the asked tickets

The model's configuration over the space, and over the space less its fifty
asked tickets, as `PLAN_NESTED.md` reported its own:

| run | pass 1, over the space | without its fifty asked tickets |
|---|---|---|
| L r1 | 88,265 of 134,400, 0.6567 | 88,250 of 134,350, 0.6569 |
| L r2 | 91,755 of 134,400, 0.6827 | 91,740 of 134,350, 0.6828 |
| L r3 | 90,820 of 134,400, 0.6757 | 90,807 of 134,350, 0.6759 |

---

## What this does not settle

- **Another model.** The reviewer is the proposer's own model, as §0 said, and
  the plan reads self-review. A reviewer of another family is §12's. Calls.
- **Deference.** The yes or no was derived from the open answer and never asked
  (§2.2). Whether the model, asked about keep's queue, defers to it is a plan of
  its own. Calls.
- **Another level.** Level 2 adds the prose to the catalogue, and level 3 gives
  the 29 rules, where the model applies the list (`FM-e` holds): the oracle at a
  price. Whether a manual that states the exception, short of the rules, lets
  the model review the keyword's region is not settled. Calls.
- **Why the model names what it names.** Each attempt's reasoning is kept, whole
  and uncoded. Whether it read the keyword tickets by the catalogue's security
  line, as the answers at the units suggest, is a reading of those texts. Free.
- **What each unit's move is worth.** The record keeps every configuration it
  built, and none that moves a single unit from the model's. Which units carry
  the gap to keep outside the keyword half is a reading over the closed bases.
  Free.
- **A loop that asks its reviewer as it goes.** No base grows here. Calls.
- **The space's pool and other bases.** The answers are at every arriving
  ticket, so other bases' arrivals' pools can be read with them. Free.
- **Whether its answer is the queue its rule-writing call drafts** at the same
  ticket. The loops' records hold first calls at some of these tickets. Free.
- **One model, one provider, one manual and one period.**

---

## Files

| file | what it is |
|---|---|
| [`sample.json`](sample.json) | Stage A: the checks, the design, the texts, the material, the comparators and the references |
| [`ask_smoke.json`](ask_smoke.json) | Stage B: the smoke run's 8 asks, every attempt with its provider, tokens, finish and reasoning |
| [`ask_pass1.json`](ask_pass1.json), [`ask_pass2.json`](ask_pass2.json) | Stage B: each pass's 1,743 asks, kept the same way |
| [`score.json`](score.json) | Stage C: the checks, the five verdicts and `RV-f`. For each run: the material, keep, the guard and the oracle's arms; each pass's chosen, drawn and walked arms of both kinds, its first questions, the units behind its configuration, its accuracy and abstentions; the shuffled and compiled reviewers' arms; the leave-one-out; and every configuration once, with its points by half, on the arrivals and by queue |
| `FINDINGS_REVIEWER.md` | this record |

The code is `reviewer/`: `plan.py`, `prompts.py`, `population.py`, `ask.py`,
`reviewers.py`, `gates.py`, `sample.py` and `score.py`, with
`tests/test_reviewer.py`.

    python3 -m reviewer.ask --dry-run                                  # RV-g1..RV-g3; must pass first
    PYTHONHASHSEED=0 python3 -m reviewer.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m reviewer.score                         # Stage C, free, from the sessions
    PYTHONHASHSEED=0 .venv/bin/python -m reviewer.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m reviewer.ask --session pass1  # then pass2, never side by side
