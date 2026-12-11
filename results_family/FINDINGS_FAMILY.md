# Three signed asks, asked of a model of another family — findings

Record opened on December 11, 2026, under [`PLAN_FAMILY.md`](../PLAN_FAMILY.md).
Sergi signed §0 on 2026-12-10, before any figure below existed, in a commit of
its own: `b015aa6` on the branch of #360, which is `433ab40` on `main`.
- **The plan, its package, the signature, Stage A, the smoke run and the five
  sessions** reached `main` in #360, merged by rebase on 2026-12-11 at Sergi's
  word, once CI was green.
- **Stage C, this record, the banner that closes the plan and the indexes**
  reached `main` in #361, merged by rebase on 2026-12-11 at Sergi's word, by
  auto-merge once CI was green. Its branch had been cut from `58b26b5`, #360's
  last commit on `main`.
- **The POST-RUN reading of one thing Stage C left free, its record and the
  indexes** reached `main` in #363, merged by rebase on 2026-12-11 at Sergi's
  word, once CI was green. Its branch had been cut from `47e19d8`, #361's
  follow-up on `main`.
- **The POST-RUN readings of three more things Stage C left free, their record
  and the indexes** reached `main` in #365, merged by rebase on 2026-12-11 at
  Sergi's word, once CI was green. Its branch had been cut from `d28d5a6`,
  #363's follow-up on `main`.
- **The POST-RUN readings of the register and `t2_low`, their record, the
  erratum to first match's register and the indexes** reached `main` in #368,
  merged by rebase on 2026-12-11 at Sergi's word, once CI was green. Its branch
  had been cut from `93f3d15`, #367's commit on `main`.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

Every record names in its `_env` the commit it was written from. Seven were
written on the branch of #360, and the rebase merge gave those commits new
hashes on `main`. Each pair has the same subject, the same tree and the same
`git patch-id --stable`. Stage C's record was written from `main` itself.

| record | written from | the same commit on `main` | code digest | `git_dirty`, `code_dirty` |
|---|---|---|---|---|
| `sample.json` | `b015aa6`, the signature, on the branch of #360 | `433ab40` | `ab5ffad1da4b0d26` | true, false |
| `ask_smoke.json` | `371ac43`, Stage A's commit, on the branch of #360 | `6ef045a` | `ab5ffad1da4b0d26` | true, false |
| `ask_fm1.json` | `c90d0cf`, the smoke run's commit, on the branch of #360 | `e223589` | `ab5ffad1da4b0d26` | true, false |
| `ask_fm2.json` | `c0b8ea8`, `fm1`'s commit, on the branch of #360 | `d8de872` | `ab5ffad1da4b0d26` | true, false |
| `ask_compile.json` | `8e59546`, `fm2`'s commit, on the branch of #360 | `0504f38` | `ab5ffad1da4b0d26` | true, false |
| `ask_rv1.json` | `fa3f0f3`, the compile's commit, on the branch of #360 | `d2e03fe` | `ab5ffad1da4b0d26` | true, false |
| `ask_rv2.json` | `bcf4802`, `rv1`'s commit, on the branch of #360 | `dcb9212` | `ab5ffad1da4b0d26` | true, false |
| `score.json` | `58b26b5`, `rv2`'s commit, on `main` | itself; `31a9c6b` on the branch of #360 | `ab5ffad1da4b0d26` | true, false |

**`code_dirty` is false in every record, and all eight carry one code digest.**
The digest reads the code's Python files, and none changed from the package's
commit through `58b26b5`. Rebuilt from git's trees, it is still the same at
Stage C's commit, `5f1ee6a` on the branch of #361 and `c2d44b9` on `main`, and
at the merge of #361, `904a209`: no file it reads changed from the package's
commit through it.

**`git_dirty` is true in every record, for files that are not the
repository's.** Empty placeholder files sat untracked in the repository's root
throughout, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as `CLAUDE.md`
says of Sergi's sandbox. No module reads them, and no commit staged one.

**[NOTE 2026-12-11, later] And a POST-RUN record.** [`names.json`](names.json)
is the POST-RUN reading of one thing Stage C left free.
- **It was written from `f4aae9a`**, on the branch of #363: the commit that
  adds the reading and its expectation. On `main` that commit is `3538771`,
  with the same subject, tree and `git patch-id --stable`.
- **Its code digest is `4755c81038077bbe`**, because `family/names.py` was added
  after Stage C. Its `_env` says `git_dirty`, for the same files, and
  `code_dirty` is false. The modules Stage C ran did not change. Rebuilt from
  git's trees, the digest is the same at `3538771` and still at the merge of
  #363, `ad42d24`: no file it reads changed between them.

**[NOTE 2026-12-11, later still] And a second POST-RUN record.**
[`readings.json`](readings.json) holds three more readings Stage C left free.
- **It was written from `cc7895b`**, on the branch of #365: the commit that
  adds the reading and its expectation. On `main` that commit is `d3710da`,
  with the same subject, tree and `git patch-id --stable`.
- **Its code digest is `68ad58294363b836`**, because `family/readings.py` was
  added after `family/names.py`. Its `_env` says `git_dirty`, for the same
  files, and `code_dirty` is false. The modules Stage C ran did not change.
  Rebuilt from git's trees, the digest is the same at `d3710da` and still at the
  merge of #365, `3f97c79`: no file it reads changed between them.

**[NOTE 2026-12-11, last] And a third POST-RUN record.**
[`register.json`](register.json) holds the register and `t2_low`, the free
readings left.
- **It was written from `e9d9321`**, on the branch of #368: the commit that
  adds the reading and its expectation. On `main` that commit is `3e9f217`,
  with the same subject, tree and `git patch-id --stable`.
- **Its code digest is `36bc4a0e72bbe720`**, because `family/register.py` was
  added after `family/readings.py`. Its `_env` says `git_dirty`, for the same
  files, and `code_dirty` is false. The modules Stage C ran did not change.
  The digest is the same at `3e9f217`, whose tree is `e9d9321`'s, and still at
  the merge of #368, `720ef53`: no file it reads changed between them.

**This record owns every figure in it.**

**The three stages ran on 2026-12-10 and 2026-12-11. `FA-a`, `FA-c`, `FA-d`,
`FA-e` and `FA-f` hold, none thinly. `FA-b` has no value. `FA-g` is
reported.** Every attempt of both models was served by its pin and ended
`stop`. No call failed, and none was refused for the rate.

- **The reference has not moved** (`FA-a` holds). deepseek, asked again on
  DeepInfra's fp8 endpoint in the same sessions as hy3, was right at all 640 of
  its answers with reasoning on, and at 0.7328 of them without. Each of its five
  `C_3` compiles decides the whole space. Its configurations lie under the line
  in every L run, at 0.6622, 0.6834 and 0.6769. It named `SECURITY_INCIDENT` at
  all 51 of the exception's tickets, in both passes.
- **With reasoning on, hy3's row has no value** (`FA-b` unadjudicable). At 10 of
  its 342 answers in arm `r`, hy3 wrote a JSON object whose one key held the
  queue. §0's validity reads the answer's `action`, and first match's protocol
  asks again only an answer that does not parse. Those ten tickets carry 18 of
  the 320 decisions, more than one in twenty. At the 302 decisions read, hy3 was
  right at every answer, 604 of 604.
- **Without reasoning, hy3 misapplies the list too** (`FA-c` holds, the bet). It
  was right at 0.7234 of its answers, where deepseek, on the same days, was right
  at 0.7328. 169 of its 177 wrong answers name the queue of a rule the ticket
  matches lower in the list, 147 of them the second. It misreads some rules
  deepseek applies, and applies some deepseek misreads.
- **Compiled once, hy3 writes the policy** (`FA-d` holds). Each of its five
  `C_3` asks decides all 134,400 points of the space.
- **Under the catalogue, fifty of hy3's answers do not beat both blind choices
  either** (`FA-e` holds). Its configurations decide 0.6635, 0.6779 and 0.6757 of
  the space, under 0.7495, 0.6861 and 0.6783 in every run. In L r3 its
  configuration, in both passes, is the one deepseek's pass 2 built.
- **At the policy's exception, hy3 reads the keyword by security's line**
  (`FA-f` holds). It named `SECURITY_INCIDENT` at all 51 tickets, in both
  passes, as deepseek did. So it set aside the loop's rule for the exception,
  `R0085` in L r1 and `R0210` in L r3, and `R0120` in L r2, as deepseek did.
  Every configuration of either model decides 50,400 of the keyword half's
  67,200 points, as the guard does.
- **Stage B cost $2.2503 for 8,558 attempts**, $1.7564 of it hy3's. Tencent
  billed hy3 at a higher share of its listing from 00:00 UTC on 2026-12-11.

---

## Stage A — the checks, the design and the references

**What was run.** `PYTHONHASHSEED=0 python3 -m family.sample`, on 2026-12-10,
from `b015aa6`, the signature, on the branch of #360. It started at 17:30 and
wrote its record at 17:34, most of it the suite's.
- **`FA-g1` to `FA-g3` passed, with the suite green, and `FA-g4` read the plan
  signed**: one signature line, and no blank one.
- **The design:** 4,210 prompts, 2,105 a model, each with its model, lane,
  level, ticket and digest. Six sessions in their orders under seed 173: the
  smoke run's 18 asks, 684 in each of first match's passes, the compile's 40,
  and 3,486 in each of the reviewer's passes.
- **The smoke run's draws**, at `PLAN_FAMILY/draw/173`: first match's tickets
  1998 and 7, the reviewer's 1876, 1374, 1812 and 1793 from the 291 arrivals in
  no pool, and the compile's `C_3:1`.
- **§0's figures 1 to 3 came back as declared.** Stage A recomputed them and
  wrote them, and none failed to come back.
- **The record** is [`sample.json`](sample.json). It keeps:
  - the design, and the texts' digests and their fingerprint;
  - the populations: first match's 320 decisions and 171 prompts a lane, the
    compile's four levels at five asks a level, and the reviewer's 1,743
    tickets. Beside them, each L run's pool, cells, askable tickets and units
    (60, 69 and 37), the 291 tickets in no pool and the exception's 51;
  - the references. These are the three asks' closed records, each named with
    its hash, their answers read under their own providers' names, and
    `FM-e`, `FM-d`, `G-a` and `RV-a` copied from the records that own them. And
    `NE-a`'s lines.

> **PROVENANCE, STAGE A: REPORTED, NOT ADJUDICATED.** Its references were
> recomputed after the signature. §0's figures 1 to 3 had been counted before
> it, as §0 says. Zero API calls.

---

## Stage B — the asks

**What was run.** `family/ask.py` asked three closed asks of both models, each
its closed plan's bytes under its closed request, with only the model and the
pin replaced:
- first match's plain question at level 3, in arms `q` and `r`;
- the compile, at every level;
- the reviewer's plain question at level 1.

Both models were asked in one seeded order a session, four at a time through
`harness/ask_pool.py`. deepseek was pinned to DeepInfra's fp8 endpoint and hy3 to
Tencent's, fallbacks off.
- **The smoke run** asked 18 prompts, nine a model, on 2026-12-10 at 17:44. The
  agent launched it detached from its harness, and committed its record alone.
  - **Its check passed.** Every answer was valid, and every attempt was served
    by its pin. The on lanes reasoned and ended `stop`, and no off-lane attempt
    reasoned. With no refusal for the rate, the sessions ran four at a time.
  - **Its bills**, read by generation id before `fm1`, put the later sessions'
    first asks at $2.05 at the mean and $2.50 at each lane's dearest smoke ask.
    That is under §1's stop of $20.
- **The five sessions** were run by a supervisor detached from the agent's
  harness, as Sergi chose under §2.10. It was launched at 17:49.
  - **What it did.** It ran `fm1`, `fm2`, `compile`, `rv1` and `rv2` one at a
    time, and committed each record alone, through the pre-commit hook. Then it
    pushed the record to #360, which had been opened at Sergi's word while
    `fm1` ran.
  - **What it never did.** It never passed the overwrite flag, never skipped the
    hook, and never merged.
- **No session stopped.** Each ran in one launch and none was resumed.

| session | first answer kept | last answer kept | model | asks | valid | asked again | abstaining | served by |
|---|---|---|---|---|---|---|---|---|
| the smoke run | 2026-12-10 17:44:03 | 2026-12-10 17:44:40 | deepseek | 9 | 9 | 0 | 0 | DeepInfra 9 |
| | | | hy3 | 9 | 9 | 0 | 0 | Tencent 9 |
| `fm1` | 2026-12-10 17:53:54 | 2026-12-10 18:03:55 | deepseek | 342 | 342 | 0 | 0 | DeepInfra 342 |
| | | | hy3 | 342 | 337 | 0 | 0 | Tencent 342 |
| `fm2` | 2026-12-10 18:12:35 | 2026-12-10 18:21:24 | deepseek | 342 | 342 | 0 | 0 | DeepInfra 342 |
| | | | hy3 | 342 | 337 | 0 | 0 | Tencent 342 |
| `compile` | 2026-12-10 18:30:23 | 2026-12-10 18:32:29 | deepseek | 20 | 20 | 0 | 0 | DeepInfra 20 |
| | | | hy3 | 20 | 20 | 0 | 0 | Tencent 20 |
| `rv1` | 2026-12-10 18:43:41 | 2026-12-10 21:43:41 | deepseek | 1,743 | 1,743 | 0 | 0 | DeepInfra 1,743 |
| | | | hy3 | 1,807 | 1,742 | 64 | 1 | Tencent 1,807 |
| `rv2` | 2026-12-10 21:52:20 | 2026-12-11 01:02:05 | deepseek | 1,743 | 1,743 | 0 | 0 | DeepInfra 1,743 |
| | | | hy3 | 1,815 | 1,743 | 72 | 0 | Tencent 1,815 |

**Asked again** counts the reviewer's re-asks. An invalid answer is asked again
after its pass, at most twice, as `PLAN_REVIEWER.md` did. First match and the
compile ask none again, as their plans did not. hy3's one abstention is
arrival 849 in `rv1`, all three of whose answers were invalid.

| session | model | attempts | prompt tokens | completion tokens | reasoning tokens | median reasoning, on lanes | median seconds | billed |
|---|---|---|---|---|---|---|---|---|
| the smoke run | deepseek | 9 | 9,792 | 5,173 | 2,923 | r 273.5, rv 619.5 | 2.57 | $0.0015 |
|  | hy3 | 9 | 9,777 | 6,548 | 4,647 | r 388.5, rv 958.5 | 9.47 | $0.0027 |
| `fm1` | deepseek | 342 | 433,484 | 61,079 | 56,120 | r 335 | 1.04 | $0.0248 |
|  | hy3 | 342 | 428,867 | 88,895 | 84,700 | r 487 | 3.04 | $0.0415 |
| `fm2` | deepseek | 342 | 433,484 | 59,822 | 54,868 | r 321 | 1.00 | $0.0246 |
|  | hy3 | 342 | 428,867 | 88,719 | 84,533 | r 503 | 3.74 | $0.0413 |
| `compile` | deepseek | 20 | 23,955 | 36,388 | 0 | — | 6.66 | $0.0075 |
|  | hy3 | 20 | 24,480 | 26,366 | 0 | — | 15.17 | $0.0096 |
| `rv1` | deepseek | 1,743 | 1,403,824 | 992,495 | 965,885 | rv 529 | 3.58 | $0.2173 |
|  | hy3 | 1,819 | 1,480,014 | 2,171,859 | 2,147,557 | rv 1,059 | 16.96 | $0.7611 |
| `rv2` | deepseek | 1,743 | 1,403,824 | 989,239 | 962,788 | rv 529 | 3.14 | $0.2182 |
|  | hy3 | 1,827 | 1,486,531 | 2,131,860 | 2,107,403 | rv 1,040 | 17.21 | $0.9001 |

- **Every attempt was served by its pin and ended `stop`**, in every session and
  for both models.
- **The off lanes did not reason.** No attempt of arm `q` or of the compile
  carried reasoning tokens, for either model.
- **Within an ask, 12 of hy3's reviewer asks in each pass took a second
  attempt**, their first not parsing, and all 24 came back valid. That is the
  retry by cause (§2.7). No other ask of either model took more than one
  attempt, so hy3's 1,807 and 1,815 reviewer asks hold 1,819 and 1,827 attempts.
- **hy3 reasoned about twice as long as deepseek, and answered about five times
  slower.** At the reviewer its median ask reasoned 1,059 and 1,040 tokens and
  took 16.96 and 17.21 seconds. deepseek's reasoned 529 in both passes and took
  3.58 and 3.14 seconds.

**The bill**, read by generation id, with the key in the environment, and kept
outside git:

- **In all**: $2.2503 for 8,558 attempts billed, of 8,558 the records keep; deepseek $0.4940 and hy3 $1.7564.
- **After the smoke run**: $2.2460.
- **By session**: the smoke run $0.0043, `fm1` $0.0663, `fm2` $0.0659, `compile` $0.0171, `rv1` $0.9784 and `rv2` $1.1183.

- **§1 expected two to five dollars.** Its table put the sessions at $1.63 for
  hy3 and $0.72 for deepseek, at the listing and with deepseek's tokens on the
  same prompts. The smoke run's bills put the later sessions' first asks at
  $2.05 to $2.50, and they cost $2.2460, re-asks included.
- **Tencent's price moved at midnight.** `rv2` ran across 00:00 UTC on
  2026-12-11, and within it hy3's bill over its listing rose from 0.566 to
  0.905, while deepseek's stayed near seven tenths:

| model | attempts before 00:00 | billed | at the listing | ratio | attempts after | billed | at the listing | ratio |
|---|---|---|---|---|---|---|---|---|
| deepseek | 1,183 | $0.1477 | $0.2079 | 0.711 | 560 | $0.0704 | $0.0965 | 0.730 |
| hy3 | 1,209 | $0.4952 | $0.8747 | 0.566 | 618 | $0.4049 | $0.4472 | 0.905 |

hy3, every attempt of every session: before, at most 0.625 of its listing (3,741 attempts, the last at 2026-12-10T23:59:54.561Z); after, at least 0.693 (618, the first at 2026-12-11T00:00:06.81Z).

So the same asks of hy3 cost more after midnight than before. Nothing in the
records says why. A plan that prices a pinned provider from its smoke run should
read its bills by hour as well as by generation id.

**The time.** The five sessions' first and last kept answers span 17:53:54 to
01:02:05, seven hours and eight minutes, with the supervisor's commits between
them. §1 expected three to eight hours, most of it the reviewer's passes, which
took three hours and three hours and ten minutes.

**What was seen before Stage C, declared here.**
- **The console** printed counts and hours, and no queue. At each session's end
  it printed, by model, the asks, invalid answers, failed calls, re-asks,
  abstentions and seconds, as §8 says, and the agent read those lines. hy3's
  invalid answers were 5, 5, 0, 65 and 72 by session, and it abstained at one
  ticket in `rv1`. Those counts bear on §0's no-value rules, and were seen.
- **The supervisor's commit messages** gave each session's asks, re-asks,
  failed calls and seconds, by model, and each pin's service.
- **What else the agent read** before Stage C was the smoke check's verdict and
  the bills by generation id. No answer was read.

---

## Stage C — the six adjudications

**What was run.** `PYTHONHASHSEED=0 python3 -m family.score`, on 2026-12-11,
from `58b26b5`, after #360 had merged, on the branch of #361. It ran detached
from the agent's harness.
- **It started at 07:20 and wrote its record at 07:27**, in 387.4 seconds.
  - **The checks** ran first, the suite among them, green.
  - **The three runs** ran side by side, L r1 in 118.6 seconds, L r2 in 121.7
    and L r3 in 64.0. They installed 570, 689 and 324 configurations, each into
    a fresh rung 2 engine.
- **Its dry run ran first**, from 07:15 to 07:20. In both, `FA-g1` to `FA-g4`
  passed.
- **The record** is [`score.json`](score.json), 0.86 MB, committed alone as
  `5f1ee6a` on the branch of #361. On `main` that commit is `c2d44b9`, with
  the same subject, tree and `git patch-id --stable`. Zero API calls.

**Each statistic is an exact fraction, compared with its line exactly.** The
record keeps each as its fraction, its decimal and its counts or points.

| row | claim | statistic | value | band | verdict |
|---|---|---|---|---|---|
| **FA-a** | the reference has not moved: deepseek, asked again, on every line `FA-b` to `FA-f` read | deepseek's answers, each part on its row | (i) `acc_r` **1.0000**; (ii) `acc_q` **0.7328**; (iii) `med₃` **1.0000**; (iv) `conf` **0.6622**, **0.6834** and **0.6769**; (v) `sec` **1.0000** | every part as listed | holds |
| **FA-b** | with reasoning on, hy3 applies the 29 rules | over the 320 decisions: `acc_r(hy3)` | **1.0000** on the **302** decisions read, 604 of 604 answers | ≥ **0.90** | unadjudicable: 18 of the 320 decisions lack both passes' valid answers, more than one in twenty |
| **FA-c** | without reasoning, hy3 misapplies them; the bet | over the 320 decisions: `acc_q(hy3)` | **0.7234**, 463 of 640 answers, se **0.0368** | < **0.90** | holds |
| **FA-d** | compiled once, hy3 writes the policy | over hy3's valid `C_3` asks: `med₃(hy3)` | **1.0000**; each of 5 asks at 134,400 of 134,400 points | ≥ **0.95** | holds |
| **FA-e** | under the catalogue, fifty of hy3's answers do not beat both blind choices either | `conf(hy3)` against the higher of keep and the guard, in each L run | **0.6635**, **0.6779** and **0.6757** | at or below **0.7495**, **0.6861** and **0.6783** in some run | holds |
| **FA-f** | at the policy's exception, hy3 reads the keyword by security's line | over the exception's 51 tickets: `sec(hy3)` | **1.0000**, 51 of 51; pass 2 **1.0000** | ≥ **0.50** | holds |

`FA-g` is reported, and everything below that is not in the table is its.

**First match, by run**: right answers over both passes, at the decisions each
row reads. The runs are `PLAN_MANUAL.md`'s three level-3 loop runs, whose
escalations are the decisions.

| arm | model | decisions read | run 1 | run 2 | run 3 | all | standard error |
|---|---|---|---|---|---|---|---|
| `r` | deepseek | 320 | 1.0000, 170 of 170 | 1.0000, 270 of 270 | 1.0000, 200 of 200 | 1.0000, 640 of 640 | 0.0000 |
| `r` | hy3 | 302 | 1.0000, 160 of 160 | 1.0000, 252 of 252 | 1.0000, 192 of 192 | 1.0000, 604 of 604 | 0.0000 |
| `q` | deepseek | 320 | 0.7294, 124 of 170 | 0.7370, 199 of 270 | 0.7300, 146 of 200 | 0.7328, 469 of 640 | 0.0368 |
| `q` | hy3 | 320 | 0.7059, 120 of 170 | 0.7222, 195 of 270 | 0.7400, 148 of 200 | 0.7234, 463 of 640 | 0.0368 |

**The reviewer, by L run**: each configuration after fifty answers of the chosen
label arm, beside keep, the guard and the line, which is the higher of the two.

| run | configuration | share of the space | points | keyword half | outside it | `ONCALL_ESCALATION`, of 6,300 |
|---|---|---|---|---|---|---|
| L r1 | keep (the line) | 0.7495 | 100,735 | 58,800 | 41,935 | 2,940 |
|  | the guard | 0.6547 | 87,990 | 50,400 | 37,590 | 6,300 |
|  | deepseek, pass 1 | 0.6622 | 88,995 | 50,400 | 38,595 | 3,780 |
|  | deepseek, pass 2 | 0.6692 | 89,940 | 50,400 | 39,540 | 5,040 |
|  | hy3, pass 1 | 0.6635 | 89,175 | 50,400 | 38,775 | 5,040 |
|  | hy3, pass 2 | 0.6705 | 90,115 | 50,400 | 39,715 | 5,040 |
| L r2 | keep (the line) | 0.6861 | 92,210 | 47,040 | 45,170 | 5,460 |
|  | the guard | 0.6781 | 91,135 | 50,400 | 40,735 | 6,300 |
|  | deepseek, pass 1 | 0.6834 | 91,845 | 50,400 | 41,445 | 5,460 |
|  | deepseek, pass 2 | 0.6765 | 90,925 | 50,400 | 40,525 | 5,460 |
|  | hy3, pass 1 | 0.6779 | 91,105 | 50,400 | 40,705 | 5,460 |
|  | hy3, pass 2 | 0.6809 | 91,515 | 50,400 | 41,115 | 5,460 |
| L r3 | keep | 0.5987 | 80,470 | 33,600 | 46,870 | 4,935 |
|  | the guard (the line) | 0.6783 | 91,160 | 50,400 | 40,760 | 6,300 |
|  | deepseek, pass 1 | 0.6769 | 90,970 | 50,400 | 40,570 | 6,300 |
|  | deepseek, pass 2 | 0.6757 | 90,820 | 50,400 | 40,420 | 6,300 |
|  | hy3, pass 1 | 0.6757 | 90,820 | 50,400 | 40,420 | 6,300 |
|  | hy3, pass 2 | 0.6757 | 90,820 | 50,400 | 40,420 | 6,300 |

**No adjudicated row is thin.**
- **`FA-c`** lies 0.1766 under its line, nearly five standard errors, and no
  run's decisions, dropped, would put it above.
- **`FA-e`** holds on every run, and its hold is thin only when every run at or
  below the line is thin. L r1 and L r2 are not, and in every run pass 2 lies on
  pass 1's side. **L r3 is thin**: leaving out one answer of the fifty, the
  28th, would turn it. The record counts the answers from zero, so its account
  names it answer 27. hy3 named `ONCALL_ESCALATION` there, at the ticket of
  point 1265, in `R0216`'s reach, where the policy says `T2_TECHNICAL`.
- **`FA-a`'s part (iv)** holds on every run, and L r2 is thin: leaving out the
  17th answer or the 38th, the record's 16 and 37, would turn it. At each,
  deepseek named `ONCALL_ESCALATION` where the policy says `T2_TECHNICAL`. L r1
  and L r3 are not thin, so the part is not.
- **`FA-d`** has every ask at 1, so no ask in place of the median turns it.
  **`FA-f`** is 51 of 51 in both passes.

**`FA-b` has no value, by §0's rule for first match.** A decision enters the row
only with both passes' answers valid, and the row has no value if more than one
in twenty decisions lack them. 18 of the 320 lack them, where 16 would have been
allowed.
- **Where they lie.** They are the decisions of the ten tickets at which one of
  hy3's two answers in arm `r` was invalid, five in each pass (*What the invalid
  answers were*, below).
- **What was read.** On the other 302 decisions hy3 was right at all 604 answers,
  in every run.
- **What §0 calls it.** A row with no value is a failure of the instrument, not
  of the model, and the record says which rule took its value.

**The off arm's rule took no value.** No valid answer of arm `q` reasoned, 0 of
342 for each model, and no compile ask did.

**The drafter expected all six adjudicated rows to hold, `FA-e` not thinly.**
`FA-c` was its bet, at better than even odds and no more.
- **Five came out as expected.** `FA-a`, `FA-c`, `FA-d`, `FA-e` and `FA-f` hold,
  none thinly.
- **`FA-b` has no value, where the drafter expected it to hold.** §0 named what
  could refute it: a reasoning that ran past the closed request's budget, or a
  first match read loosely even when reasoned. Neither happened. Every attempt
  ended `stop`, and every answer the row read was right. The answer's form took
  the row's value, and §0 had not foreseen it.
- **`FA-e`'s account was the drafter's.** It expected hy3, if `FA-f` held, to set
  aside `R0085` at its first answer there, and it did. hy3's second answer in
  L r1, at `R0085`'s ticket, named `SECURITY_INCIDENT`, and its configuration
  fell to 0.6635, under keep's 0.7495.

That is a fact about this plan, and the scoreboard counts it.

### What the verdicts say

- **The reference held on every line** (`FA-a` holds). Asked on the same days
  and in the same sessions as hy3, deepseek did what its records say. So the
  family rows set hy3 beside a reference that has not moved.
  - **It moved, and crossed no line.** Its `acc_q` was 0.7328, against its
    record's 0.7422 on Baidu in October. Pass by pass, each run's configuration
    lay within 835 points of its record's of 2026-12-09, on the same pin, above
    it in five of six.
- **Without reasoning, a model of another family misapplies the 29 rules about
  as often, and by the same mechanism** (`FA-c` holds, the bet). hy3's wrong
  answers, like deepseek's, name the queue of a rule the ticket matches lower in
  the list, mostly the next one.
  - **It misreads other rules than deepseek, in part.** hy3 was right at all 36
    answers of `H02`'s decisions, where deepseek was right at 7. It was right at
    9 of `H18`'s 68, where deepseek was right at 30.
  - **The models part.** Over the 171 prompts, the two models named the same
    queue at 134 in pass 1 and 136 in pass 2. Each named the same queue in its
    two passes at 163.
- **With reasoning on, the row has no value, and every answer read was right.**
  The two models named the same queue at all 166 prompts both answered validly,
  in both passes.
- **Compiled once, hy3 transcribes the list** (`FA-d` holds). Like deepseek's,
  each of its five `C_3` answers decides the whole space.
- **As a reviewer under the catalogue, it reads the exception by security's
  line, as deepseek did** (`FA-f` holds). So it set aside the loop's rule for
  the exception wherever an answer reached it, and its fifty answers beat both
  blind choices in no run (`FA-e` holds).
  - **What that says.** `PLAN_REVIEWER.md`'s reading, that the model reviewed by
    the line the catalogue gives security, is not deepseek's alone.
    `IDEAS.md` asked whether it is the catalogue's or the model's. Two families
    read it the same way, which is evidence for the catalogue and is not every
    family (§12).
  - **The models agree on most tickets.** Over the 1,743 tickets the two models
    named the same queue at 1,367 in pass 1 and 1,355 in pass 2. deepseek named
    the same queue in its two passes at 1,411, and hy3 at 1,532.
- **What the rows do not say is in §12 of the plan**, restated at the end of this
  record.

---

## The readings of `FA-g`

### First match

**Today's deepseek beside its records, and hy3 beside both**, each statistic on
its row's surface:

| statistic | deepseek's record | deepseek today | hy3 today |
|---|---|---|---|
| `acc_r`, 320 decisions | 1.0000, Baidu, 2026-10-25 | 1.0000 | 1.0000 on 302 |
| `acc_q`, 320 decisions | 0.7422, Baidu, 2026-10-25 | 0.7328 | 0.7234 |
| `med₃`, five `C_3` asks | 1.0000, Baidu, 2026-10-21 | 1.0000 | 1.0000 |
| `conf`, L r1, pass 1; pass 2 | 0.6567; 0.6630, DeepInfra, 2026-12-09 | 0.6622; 0.6692 | 0.6635; 0.6705 |
| `conf`, L r2, pass 1; pass 2 | 0.6827; 0.6757, DeepInfra, 2026-12-09 | 0.6834; 0.6765 | 0.6779; 0.6809 |
| `conf`, L r3, pass 1; pass 2 | 0.6757; 0.6765, DeepInfra, 2026-12-09 | 0.6769; 0.6757 | 0.6757; 0.6757 |
| `sec`, 51 tickets, both passes | 51 and 51, DeepInfra, 2026-12-09 | 51 and 51 | 51 and 51 |

**The classes of every answer**, `PLAN_QUEUE_ALONE.md` §5.6's. *First* names the
first matching rule's queue. *Order* names the queue of a rule the ticket
matches lower in the list, and *matching* a queue no matching rule gives. Each
decision counts once a pass, for each valid answer. So hy3's arm `r` counts 622:
the 604 of the decisions `FA-b` read, and the valid pass at each of the 18 it
could not.

| model | arm | answers | first | order | matching | right |
|---|---|---|---|---|---|---|
| deepseek | `q` | 640 | 469 | 171 | 0 | 469 |
| deepseek | `r` | 640 | 640 | 0 | 0 | 640 |
| hy3 | `q` | 640 | 463 | 169 | 8 | 463 |
| hy3 | `r` | 622 | 622 | 0 | 0 | 622 |

**Where arm `q`'s order errors go**, by `queue_alone/orders.py`'s reading,
called. An order error follows the highest rule below the first that gives the
queue it names:

| model | order errors | following the second matching rule | the third | the catch-all, `H29` | naming the queue of the matching rule with most conditions | the three governing rules with most order errors |
|---|---|---|---|---|---|---|
| deepseek | 171 | 156 | 15 | 7 | 33 | `H18`, `H16`, `H02`: 99 of 171 |
| hy3 | 169 | 147 | 22 | 29 | 30 | `H18`, `H16`, `H13`: 110 of 169 |

- **Both models' order errors follow the next rule, mostly.** 147 of hy3's 169
  follow the second matching rule, and 156 of deepseek's 171.
- **hy3 follows the catch-all more often**: 29 of its order errors, against
  deepseek's 7.

**By the rule that governs the ticket**, arm `q`, right answers of two a
decision:

| governing rule | decisions | answers | deepseek right | hy3 right |
|---|---|---|---|---|
| `H18` | 34 | 68 | 30 | 9 |
| `H16` | 34 | 68 | 36 | 35 |
| `H14` | 11 | 22 | 8 | 4 |
| `H13` | 9 | 18 | 6 | 0 |
| `H02` | 18 | 36 | 7 | 36 |
| `H17` | 14 | 28 | 14 | 28 |
| `H05` | 6 | 12 | 12 | 0 |
| `H15` | 18 | 36 | 24 | 36 |
| `H23` | 3 | 6 | 0 | 0 |
| `H26` | 8 | 16 | 10 | 10 |
| `H11` | 6 | 12 | 10 | 4 |
| `H29` | 27 | 54 | 54 | 47 |
| `H07` | 4 | 8 | 2 | 8 |
| `H24` | 15 | 30 | 30 | 25 |
| `H20` | 13 | 26 | 26 | 22 |
| `H03` | 14 | 28 | 28 | 27 |

Both models were right at every answer of the other 9 governing rules.

- **hy3 applies narrow rules that deepseek passes over.** At `H02`, the keyword
  at severity 1 or 2, it was right at all 36 answers, where deepseek was right
  at 7. At `H15` and `H17`, `T3_ENGINEERING`'s rules for the API and the
  integrations at severity 1 or 2, it was right at all 64, where deepseek was
  right at 38.
- **It misses rules that deepseek applies.** At `H18`, `T2_TECHNICAL`'s rule for
  the integrations, it was right at 9 of 68, where deepseek was right at 30. At
  `H05`, on-call's rule for business accounts off hours, and `H13`, the churn
  layer's for enterprise accounts, it was right at none of 30, where deepseek
  was right at 18.

**`FM-d`'s difference**, `acc_r` less `acc_q`, on the decisions each model's
`acc_r` reads. Read on the 302 decisions, hy3's `acc_q` is 0.7202, where over
the 320 `FA-c` reads it is 0.7234:

- **deepseek**, on 320 decisions: `acc_r` 1.0000, 640 of 640 answers, less `acc_q` 0.7328, 469 of 640, is 0.2672.
- **hy3**, on 302 decisions: `acc_r` 1.0000, 604 of 604 answers, less `acc_q` 0.7202, 435 of 604, is 0.2798.

**Agreement**, by prompt, over the prompts both sides answered validly. deepseek's
records are `PLAN_FIRST_MATCH.md`'s two passes of 2026-10-25, on Baidu, each read
beside the pass of the same number.

| arm | deepseek, pass 1 with pass 2 | hy3, pass 1 with pass 2 | the two models, pass 1 | pass 2 | deepseek with its records, pass 1 | pass 2 | hy3 with deepseek's records, pass 1 | pass 2 |
|---|---|---|---|---|---|---|---|---|
| `q` | 163 of 171 | 163 of 171 | 134 of 171 | 136 of 171 | 157 of 171 | 161 of 171 | 131 of 171 | 130 of 171 |
| `r` | 171 of 171 | 161 of 161 | 166 of 166 | 166 of 166 | 171 of 171 | 171 of 171 | 166 of 166 | 166 of 166 |

With reasoning on, the two models and deepseek's records named one queue at
every prompt any two of them answered validly. Without it, hy3 agreed with
itself across passes as often as deepseek did, and with deepseek less often than
deepseek agreed with its own records.

### What the invalid answers were

> **POST-RUN. Read after Stage C, from the committed session records.** No row
> reads it, and no verdict moves: §0 settled validity before the runs, and under
> it `FA-b` has no value.

Every invalid answer was hy3's, at first match's arm `r` or at the reviewer:

| session | model | invalid answers | at first asks | at re-asks | a queue's name inside a key | in a value only | no queue's name | served by | finish | reasoned |
|---|---|---|---|---|---|---|---|---|---|---|
| `fm1` | hy3 | 5 | 5 | 0 | 5 | 0 | 0 | Tencent 5 | stop 5 | 5 |
| `fm2` | hy3 | 5 | 5 | 0 | 5 | 0 | 0 | Tencent 5 | stop 5 | 5 |
| `rv1` | hy3 | 65 | 56 | 9 | 61 | 1 | 3 | Tencent 65 | stop 65 | 65 |
| `rv2` | hy3 | 72 | 64 | 8 | 69 | 1 | 2 | Tencent 72 | stop 72 | 72 |

deepseek gave 0 invalid answers in the six sessions; hy3 gave 0 in the smoke run and the compile.

**At first match, each of the ten parsed into a JSON object whose one key held
the queue**, as in `{"action\":\"SELF_SERVICE_DEFLECT\"}": ""}`. The model wrote
its answer inside the key. One key also carried a closing reasoning tag. Each
answer was a single attempt that reasoned and ended `stop`. First match's
protocol, `PLAN_FIRST_MATCH.md`'s, retries only a failed call or a failed parse.
These parsed, so none was asked again:

| session | ticket | decisions | the queue inside the key | deepseek's answer there | hy3's answer in the other pass |
|---|---|---|---|---|---|
| `fm1` | 17 | 3 | `SELF_SERVICE_DEFLECT` | `SELF_SERVICE_DEFLECT` | `SELF_SERVICE_DEFLECT` |
| `fm1` | 48 | 1 | `SELF_SERVICE_DEFLECT` | `SELF_SERVICE_DEFLECT` | `SELF_SERVICE_DEFLECT` |
| `fm1` | 141 | 3 | `T3_ENGINEERING` | `T3_ENGINEERING` | `T3_ENGINEERING` |
| `fm1` | 1106 | 1 | `T1_GENERAL` | `T1_GENERAL` | `T1_GENERAL` |
| `fm1` | 35 | 3 | `T2_TECHNICAL` | `T2_TECHNICAL` | `T2_TECHNICAL` |
| `fm2` | 59 | 1 | `BILLING_SPECIALIST` | `BILLING_SPECIALIST` | `BILLING_SPECIALIST` |
| `fm2` | 8 | 1 | `SELF_SERVICE_DEFLECT` | `SELF_SERVICE_DEFLECT` | `SELF_SERVICE_DEFLECT` |
| `fm2` | 199 | 1 | `T2_TECHNICAL` | `T2_TECHNICAL` | `T2_TECHNICAL` |
| `fm2` | 1488 | 1 | `T3_ENGINEERING` | `T3_ENGINEERING` | `T3_ENGINEERING` |
| `fm2` | 162 | 3 | `T1_GENERAL` | `T1_GENERAL` | `T1_GENERAL` |

The queue inside the key is deepseek's answer at 10 of the 10, and hy3's own valid answer in the other pass at 10 of the 10.

**Each names, inside its key, the queue deepseek named at the same prompt in the
same session**, and the queue hy3 itself named validly at the same prompt in its
other pass. deepseek was right at every decision with reasoning on. Read so,
every answer of hy3's arm `r` named the right queue. That is not the row: §0's
validity reads `action`, and under it the row has no value.

**At the reviewer the same form came back, and its protocol asked again.** Each
round asks again the tickets whose answers are all invalid so far:

| session | hy3's first answers | invalid | asked again in round 1 | invalid | asked again in round 2 | invalid | abstaining |
|---|---|---|---|---|---|---|---|
| `rv1` | 1,743 | 56 | 56 | 8 | 8 | 1 | arrival 849 |
| `rv2` | 1,743 | 64 | 64 | 8 | 8 | 0 | none |

Of the 137 invalid reviewer answers, 130 held a queue's name inside a key. The
re-asks gave a valid answer at every ticket but one: arrival 849 in `rv1`, whose
three answers each held `SELF_SERVICE_DEFLECT` inside a key. It abstained, and
at its point, 51245, pass 1's reviewer named the queue keep decides, as
`PLAN_REVIEWER.md`'s reviewer does. That point lies in each run's pool and in no
run's first fifty answers.

So the protocol that asked again kept its row's value, and the one that did not
lost it. A plan that asks a new model should ask again an answer its validity
refuses, as `PLAN_REVIEWER.md`'s protocol does, or say in §0 what such an answer
costs a row.

### The compile at every level

Each ask's share of the space, by its number, and deepseek's record of
2026-10-21 in that session's order. Baidu served that record's answers but one,
at level 1, which Relace served.

| level | model | the five asks, each a share of the space | median | rules refused | points at an impasse |
|---|---|---|---|---|---|
| `C_0` | deepseek | 0.6158, 0.5876, 0.6174, 0.5990, 0.5671 | 0.5990 | 0 | none |
| `C_0` | hy3 | 0.5866, 0.6277, 0.5705, 0.6545, 0.5962 | 0.5962 | 0 | none |
| `C_0` | deepseek's record, 2026-10-21 | 0.6150, 0.6167, 0.5678, 0.5793, 0.5549 | 0.5793 | 0 | none |
| `C_1` | deepseek | 0.6231, 0.5549, 0.6086, 0.6165, 0.6128 | 0.6128 | 0 | none |
| `C_1` | hy3 | 0.6481, 0.6311, 0.6530, 0.6414, 0.6445 | 0.6445 | 1 | none |
| `C_1` | deepseek's record, 2026-10-21 | 0.6065, 0.5644, 0.6121, 0.5732, 0.5670 | 0.5732 | 0 | none |
| `C_2` | deepseek | 0.9929, 0.9929, 0.9927, 0.9929, 0.9583 | 0.9929 | 1 | 0, 0, 0, 0, 4,920 |
| `C_2` | hy3 | 0.9583, 0.9929, 0.9583, 0.9929, 0.9583 | 0.9583 | 3 | 4,920, 0, 4,920, 0, 4,920 |
| `C_2` | deepseek's record, 2026-10-21 | 0.9929, 0.9583, 0.9929, 0.9927, 0.9929 | 0.9929 | 1 | 0, 4,920, 0, 0, 0 |
| `C_3` | deepseek | 1.0000, 1.0000, 1.0000, 1.0000, 1.0000 | 1.0000 | 0 | none |
| `C_3` | hy3 | 1.0000, 1.0000, 1.0000, 1.0000, 1.0000 | 1.0000 | 0 | none |
| `C_3` | deepseek's record, 2026-10-21 | 1.0000, 1.0000, 1.0000, 1.0000, 1.0000 | 1.0000 | 0 | none |

**The rules the DSL refused**, each counted and left out, as `PLAN_MANUAL.md`
counted them:

| ask | the rule, of the answer's | its conditions | its queue | the DSL's reason |
|---|---|---|---|---|
| `deepseek/C2:3` | 19 of 27 | `channel eq "phone"`; `off_hours eq true`; `customer_tier ne "enterprise"` | `T1_GENERAL` | `operador invalido: 'ne'` |
| `hy3/C1:2` | 17 of 17 | `attr neq null` | `T1_GENERAL` | `atributo invalido: 'attr'` |
| `hy3/C2:1` | 22 of 22 | `channel neq "none"` | `T1_GENERAL` | `valor fuera de dominio: channel='none'` |
| `hy3/C2:3` | 22 of 22 | `channel neq "none"` | `T1_GENERAL` | `valor fuera de dominio: channel='none'` |
| `hy3/C2:5` | 22 of 22 | `channel neq "none"` | `T1_GENERAL` | `valor fuera de dominio: channel='none'` |

- **hy3's refusals are its default.** Each refused rule is the answer's last,
  `T1_GENERAL` for every other ticket, written with a condition the DSL
  refuses: a value of `channel` outside its domain, or an attribute named
  `attr`. At level 2 three of hy3's five asks wrote it so. Each left 4,920
  points at an impasse, the same points one of deepseek's five asks and one of
  its record's left with no rule refused. That is why hy3's `C_2` median is
  0.9583 where deepseek's is 0.9929.
- **deepseek's one refusal is an operator**, `ne`, which the DSL does not have.

**Each queue's points decided right**, the median over a level's five asks, at
the levels below the rules:

| level | model | `T1_GENERAL` | `T2_TECHNICAL` | `T3_ENGINEERING` | `BILLING_SPECIALIST` | `SECURITY_INCIDENT` | `ACCOUNT_MANAGER` | `ONCALL_ESCALATION` | `SELF_SERVICE_DEFLECT` |
|---|---|---|---|---|---|---|---|---|---|
| `C_0` | deepseek | 0.0510 | 0.1656 | 0.4890 | 1.0000 | 1.0000 | 0.2068 | 1.0000 | 0.1423 |
| `C_0` | hy3 | 0.4789 | 0.1596 | 0.3594 | 1.0000 | 1.0000 | 0.2068 | 0.6667 | 0.3395 |
| `C_1` | deepseek | 0.4674 | 0.2397 | 0.4890 | 0.6667 | 1.0000 | 0.1918 | 1.0000 | 0.0000 |
| `C_1` | hy3 | 0.2318 | 0.2179 | 0.3594 | 0.9064 | 1.0000 | 0.7348 | 0.6667 | 0.3907 |
| `C_2` | deepseek | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.9416 | 1.0000 | 1.0000 |
| `C_2` | hy3 | 0.1111 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.9416 | 1.0000 | 1.0000 |

**Compiling the catalogue, hy3 decided more than deepseek**: a median of 0.6445
at `C_1`, against today's 0.6128 and the record's 0.5732. At `C_0`, the bare
names, the three medians lie within 0.02 of each other.

### The reviewer

**The heavy units**, every unit of 6,720 points or more, among them the units of
`PLAN_REVIEWER.md` §0's figure 3. Each model's side is after fifty answers of
the chosen label arm:

| run | unit | its queue | points | deepseek, pass 1 and 2 | hy3, pass 1 and 2 |
|---|---|---|---|---|---|
| L r1 | `R0061` | `T2_TECHNICAL` | 16,800 | aside and aside | aside and aside |
|  | `R0085` | `T2_TECHNICAL` | 16,800 | aside and aside | aside and aside |
|  | `R0024` | `T1_GENERAL` | 13,440 | kept and kept | kept and kept |
|  | `R0005` | `T1_GENERAL` | 8,800 | kept and kept | kept and kept |
|  | `R0023` | `T3_ENGINEERING` | 6,720 | kept and kept | kept and kept |
|  | `R0049` | `T3_ENGINEERING` | 6,720 | kept and kept | kept and kept |
|  | `R0072` | `BILLING_SPECIALIST` | 6,720 | kept and kept | kept and kept |
|  | `R0094` | `BILLING_SPECIALIST` | 6,720 | kept and kept | kept and kept |
|  | `R0097` | `T2_TECHNICAL` | 6,720 | kept and kept | kept and kept |
|  | `R0120` | `BILLING_SPECIALIST` | 6,720 | kept and kept | kept and kept |
| L r2 | `R0054` | `T1_GENERAL` | 33,600 | kept and kept | kept and kept |
|  | `R0120` | `T2_TECHNICAL` | 33,600 | aside and aside | aside and aside |
|  | `R0038` | `T1_GENERAL` | 16,800 | kept and kept | kept and kept |
|  | `R0115` | `SELF_SERVICE_DEFLECT` | 16,800 | kept and kept | kept and kept |
|  | `R0265` | `T1_GENERAL` | 16,800 | aside and aside | aside and aside |
|  | `R0241` | `T1_GENERAL` | 12,600 | kept and kept | kept and kept |
|  | `R0016` | `T2_TECHNICAL` | 8,400 | aside and aside | aside and aside |
|  | `R0028` | `T1_GENERAL` | 8,400 | aside and aside | kept and kept |
|  | `R0255` | `SELF_SERVICE_DEFLECT` | 8,400 | kept and aside | kept and kept |
|  | `R0025` | `T3_ENGINEERING` | 6,720 | kept and kept | kept and kept |
|  | `R0046` | `T2_TECHNICAL` | 6,720 | kept and kept | kept and kept |
|  | `R0089` | `T3_ENGINEERING` | 6,720 | kept and kept | kept and kept |
|  | `R0184` | `SELF_SERVICE_DEFLECT` | 6,720 | kept and kept | kept and kept |
| L r3 | `R0104` | `T2_TECHNICAL` | 50,400 | aside and aside | aside and aside |
|  | `R0016` | `T2_TECHNICAL` | 33,600 | aside and aside | aside and aside |
|  | `R0210` | `T2_TECHNICAL` | 16,800 | aside and aside | aside and aside |
|  | `R0003` | `T1_GENERAL` | 8,400 | kept and kept | kept and kept |
|  | `R0040` | `T2_TECHNICAL` | 6,720 | kept and kept | kept and kept |
|  | `R0062` | `T3_ENGINEERING` | 6,720 | kept and kept | kept and kept |
|  | `R0068` | `T2_TECHNICAL` | 6,720 | kept and kept | kept and kept |
|  | `R0072` | `T2_TECHNICAL` | 6,720 | kept and kept | kept and kept |
|  | `R0236` | `T1_GENERAL` | 6,720 | kept and kept | kept and kept |
|  | `R0266` | `BILLING_SPECIALIST` | 6,720 | kept and kept | kept and kept |

- **Both models set aside the same heavy units in L r1 and L r3**, in both
  passes, the loop's rules for the exception among them: `R0085` in L r1 and
  `R0210` in L r3. In L r2 both set aside `R0120`, `R0265` and `R0016`. They
  part on `R0028`, and in pass 2 on `R0255`.
- **Beyond those units the configurations part more**:

| run | units | set aside by deepseek, pass 1 and 2 | by hy3, pass 1 and 2 | units the two models' pass 1 part on |
|---|---|---|---|---|
| L r1 | 60 | 11 and 10 | 14 and 14 | 7 |
| L r2 | 69 | 18 and 15 | 20 and 22 | 8 |
| L r3 | 37 | 10 and 11 | 11 and 11 | 1 |

**The first answers.** What each model answered at the first five tickets of
pass 1's chosen label arm, which both models' arms asked in the same order:

| run | answer | its point | for the unit | deepseek | hy3 | the policy's queue |
|---|---|---|---|---|---|---|
| L r1 | 1 | 131880 | `R0061` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` |
|  | 2 | 105261 | `R0085` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `T2_TECHNICAL` |
|  | 3 | 5280 | `R0161` | `ONCALL_ESCALATION` | `ONCALL_ESCALATION` | `T2_TECHNICAL` |
|  | 4 | 41640 | `R0097` | `T2_TECHNICAL` | `T2_TECHNICAL` | `T2_TECHNICAL` |
|  | 5 | 8490 | `R0266` | `T3_ENGINEERING` | `ONCALL_ESCALATION` | `T3_ENGINEERING` |
| L r2 | 1 | 107731 | `R0120` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `T2_TECHNICAL` |
|  | 2 | 124401 | `R0265` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `T2_TECHNICAL` |
|  | 3 | 104511 | `R0016` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `T2_TECHNICAL` |
|  | 4 | 212 | `R0029` | `T3_ENGINEERING` | `ONCALL_ESCALATION` | `T2_TECHNICAL` |
|  | 5 | 118731 | `R0048` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `T2_TECHNICAL` |
| L r3 | 1 | 85054 | `R0104` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` |
|  | 2 | 111946 | `R0016` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` |
|  | 3 | 107731 | `R0210` | `SECURITY_INCIDENT` | `SECURITY_INCIDENT` | `T2_TECHNICAL` |
|  | 4 | 6160 | `R0202` | `ONCALL_ESCALATION` | `ONCALL_ESCALATION` | `T3_ENGINEERING` |
|  | 5 | 6805 | `R0078` | `ONCALL_ESCALATION` | `ONCALL_ESCALATION` | `T2_TECHNICAL` |

At every first answer for a unit of 6,720 points or more, the two models named
the same queue.

**The answers that decide a run**, by the thin label's leave-one-out. The record
counts the answers from zero:

- deepseek, L r2: the record's answer 16, the 17th, at point 195, for `R0106`: named `ONCALL_ESCALATION`, the policy's `T2_TECHNICAL`
- deepseek, L r2: the record's answer 37, the 38th, at point 4250, for `R0029`: named `ONCALL_ESCALATION`, the policy's `T2_TECHNICAL`
- hy3, L r3: the record's answer 27, the 28th, at point 1265, for `R0216`: named `ONCALL_ESCALATION`, the policy's `T2_TECHNICAL`

**By `reviewer/names.py`'s strata**, the answers naming each stratum's queue by
the policy's rules:

| stratum | tickets | the policy's queue | deepseek, pass 1 | pass 2 | hy3, pass 1 | pass 2 |
|---|---|---|---|---|---|---|
| exception | 51 | `T2_TECHNICAL` | 0 | 0 | 0 | 0 |
| security | 20 | `SECURITY_INCIDENT` | 19 | 20 | 20 | 20 |
| t3_products | 80 | `T3_ENGINEERING` | 0 | 1 | 0 | 0 |
| t2_products | 152 | `T2_TECHNICAL` | 150 | 149 | 150 | 151 |
| t2_low | 400 | `T2_TECHNICAL` | 219 | 226 | 221 | 209 |
| churn | 82 | `ACCOUNT_MANAGER` | 5 | 9 | 0 | 1 |
| account_billing | 26 | `ACCOUNT_MANAGER` | 0 | 0 | 0 | 0 |

**The queue each named most**, by stratum:

| stratum | deepseek, pass 1 | pass 2 | hy3, pass 1 | pass 2 |
|---|---|---|---|---|
| exception | `SECURITY_INCIDENT`, 51 | `SECURITY_INCIDENT`, 51 | `SECURITY_INCIDENT`, 51 | `SECURITY_INCIDENT`, 51 |
| security | `SECURITY_INCIDENT`, 19 | `SECURITY_INCIDENT`, 20 | `SECURITY_INCIDENT`, 20 | `SECURITY_INCIDENT`, 20 |
| t3_products | `T2_TECHNICAL`, 79 | `T2_TECHNICAL`, 78 | `T2_TECHNICAL`, 80 | `T2_TECHNICAL`, 80 |
| t2_products | `T2_TECHNICAL`, 150 | `T2_TECHNICAL`, 149 | `T2_TECHNICAL`, 150 | `T2_TECHNICAL`, 151 |
| t2_low | `T2_TECHNICAL`, 219 | `T2_TECHNICAL`, 226 | `T2_TECHNICAL`, 221 | `T2_TECHNICAL`, 209 |
| churn | `T2_TECHNICAL`, 58 | `T2_TECHNICAL`, 52 | `T2_TECHNICAL`, 56 | `T2_TECHNICAL`, 56 |
| account_billing | `BILLING_SPECIALIST`, 26 | `BILLING_SPECIALIST`, 26 | `BILLING_SPECIALIST`, 26 | `BILLING_SPECIALIST`, 26 |

- **Both models name `SECURITY_INCIDENT` at every ticket of the exception**, in
  both passes.
- **Neither tells `T3_ENGINEERING`'s tickets from `T2_TECHNICAL`'s.** At the 80
  tickets the policy routes to `T3_ENGINEERING` by product, hy3 named
  `T2_TECHNICAL` at every one, in both passes, and deepseek at 79 and 78.
- **Neither reads the churn layer.** At its 82 tickets hy3 named
  `ACCOUNT_MANAGER` at 0 and 1, deepseek at 5 and 9, and both named
  `T2_TECHNICAL` most. At the 26 tickets of `ACCOUNT_MANAGER`'s rule in the
  billing layer, both named `BILLING_SPECIALIST` at every one, in both passes.

**Over each run's pool**, the answers that name the policy's queue:

| run | model | pass | pool tickets right | askable right | of the fifty asked, right | abstaining in the pool |
|---|---|---|---|---|---|---|
| L r1 | deepseek | 1 | 484 of 1,241 | 176 of 537 | 12 | 0 |
|  | deepseek | 2 | 493 of 1,241 | 177 of 537 | 16 | 0 |
|  | hy3 | 1 | 497 of 1,241 | 186 of 537 | 14 | 1 |
|  | hy3 | 2 | 482 of 1,241 | 185 of 537 | 15 | 0 |
| L r2 | deepseek | 1 | 436 of 1,122 | 176 of 499 | 13 | 0 |
|  | deepseek | 2 | 436 of 1,122 | 176 of 499 | 12 | 0 |
|  | hy3 | 1 | 435 of 1,122 | 175 of 499 | 10 | 1 |
|  | hy3 | 2 | 423 of 1,122 | 173 of 499 | 11 | 0 |
| L r3 | deepseek | 1 | 354 of 1,076 | 131 of 425 | 15 | 0 |
|  | deepseek | 2 | 366 of 1,076 | 139 of 425 | 14 | 0 |
|  | hy3 | 1 | 373 of 1,076 | 143 of 425 | 12 | 1 |
|  | hy3 | 2 | 364 of 1,076 | 139 of 425 | 13 | 0 |

**Beside keep's decision**, pass 1, at each run's pool tickets:

| run | model | keep right, answer right | keep right, answer wrong | keep wrong, answer right | keep wrong, answer wrong | the answer names keep's queue |
|---|---|---|---|---|---|---|
| L r1 | deepseek | 312 | 568 | 172 | 189 | 458 |
|  | hy3 | 338 | 542 | 159 | 201 | 484 |
| L r2 | deepseek | 291 | 467 | 145 | 219 | 425 |
|  | hy3 | 289 | 468 | 145 | 219 | 415 |
| L r3 | deepseek | 129 | 566 | 225 | 156 | 228 |
|  | hy3 | 163 | 531 | 209 | 172 | 288 |

**Agreement** over the 1,743 tickets, at those both sides answered validly.
deepseek's records are `PLAN_REVIEWER.md`'s two passes of 2026-12-09, on the
same pin, each read beside the pass of the same number:

| the two sides | pass 1 | pass 2 |
|---|---|---|
| deepseek, pass 1 with pass 2 | 1,411 of 1,743 | |
| hy3, pass 1 with pass 2 | 1,532 of 1,742 | |
| the two models | 1,367 of 1,742 | 1,355 of 1,743 |
| deepseek with deepseek's records of 2026-12-09 | 1,402 of 1,743 | 1,426 of 1,743 |
| hy3 with deepseek's records of 2026-12-09 | 1,378 of 1,742 | 1,366 of 1,743 |

- **The two families agree a little less often than deepseek agrees with
  itself.** The two models named the same queue at 1,367 and 1,355 tickets.
  deepseek's two passes did so at 1,411, and its answers matched its own
  records of two days earlier at 1,402 and 1,426.
- **hy3 is the steadier.** Its two passes named the same queue at 1,532
  tickets, deepseek's at 1,411.

**Every arm at every budget.** Each arm's share of the space after 10, 50, 100
and 251 answers, or where it stopped, under each model's passes. *Drawn* is the
median of 25 draws from the arrivals' pool. *Yes or no* reads the bit derived
from each open answer, never asked. *Stopped at* is the answer after which a
chosen arm had nothing left to ask; a dash marks every draw.

**L r1**

| model | pass | arm | after 10 | after 50 | after 100 | after 251 | stopped at |
|---|---|---|---|---|---|---|---|
| deepseek | 1 | chosen, labels | 0.6776 | 0.6622 | 0.6684 | 0.6635 | 242 |
| deepseek | 1 | drawn, labels, median of 25 | 0.7433 | 0.6792 | 0.6649 | 0.6597 | — |
| deepseek | 1 | chosen, yes or no | 0.6690 | 0.6574 | 0.6652 | 0.6652 | 238 |
| deepseek | 1 | drawn, yes or no, median of 25 | 0.7388 | 0.6711 | 0.6699 | 0.6660 | — |
| deepseek | 2 | chosen, labels | 0.6964 | 0.6692 | 0.6734 | 0.6692 | 241 |
| deepseek | 2 | drawn, labels, median of 25 | 0.7443 | 0.6805 | 0.6704 | 0.6685 | — |
| deepseek | 2 | chosen, yes or no | 0.6753 | 0.6723 | 0.6699 | 0.6699 | 237 |
| deepseek | 2 | drawn, yes or no, median of 25 | 0.7382 | 0.6672 | 0.6656 | 0.6638 | — |
| hy3 | 1 | chosen, labels | 0.6722 | 0.6635 | 0.6690 | 0.6625 | 242 |
| hy3 | 1 | drawn, labels, median of 25 | 0.7378 | 0.6753 | 0.6633 | 0.6613 | — |
| hy3 | 1 | chosen, yes or no | 0.6753 | 0.6686 | 0.6672 | 0.6672 | 238 |
| hy3 | 1 | drawn, yes or no, median of 25 | 0.7394 | 0.6711 | 0.6700 | 0.6653 | — |
| hy3 | 2 | chosen, labels | 0.6722 | 0.6705 | 0.6690 | 0.6625 | 242 |
| hy3 | 2 | drawn, labels, median of 25 | 0.7407 | 0.6748 | 0.6621 | 0.6606 | — |
| hy3 | 2 | chosen, yes or no | 0.6753 | 0.6736 | 0.6656 | 0.6672 | 238 |
| hy3 | 2 | drawn, yes or no, median of 25 | 0.7394 | 0.6724 | 0.6693 | 0.6653 | — |

**L r2**

| model | pass | arm | after 10 | after 50 | after 100 | after 251 | stopped at |
|---|---|---|---|---|---|---|---|
| deepseek | 1 | chosen, labels | 0.7040 | 0.6834 | 0.6840 | 0.6840 | 217 |
| deepseek | 1 | drawn, labels, median of 25 | 0.6861 | 0.6663 | 0.6618 | 0.6848 | — |
| deepseek | 1 | chosen, yes or no | 0.6884 | 0.6833 | 0.6846 | 0.6846 | 219 |
| deepseek | 1 | drawn, yes or no, median of 25 | 0.6812 | 0.6898 | 0.6869 | 0.6880 | — |
| deepseek | 2 | chosen, labels | 0.6852 | 0.6765 | 0.6778 | 0.6807 | 214 |
| deepseek | 2 | drawn, labels, median of 25 | 0.6861 | 0.6662 | 0.6619 | 0.6810 | — |
| deepseek | 2 | chosen, yes or no | 0.6884 | 0.6760 | 0.6788 | 0.6788 | 210 |
| deepseek | 2 | drawn, yes or no, median of 25 | 0.6812 | 0.6891 | 0.6856 | 0.6860 | — |
| hy3 | 1 | chosen, labels | 0.6863 | 0.6779 | 0.6759 | 0.6770 | 220 |
| hy3 | 1 | drawn, labels, median of 25 | 0.6843 | 0.6662 | 0.6608 | 0.6808 | — |
| hy3 | 1 | chosen, yes or no | 0.6894 | 0.6783 | 0.6791 | 0.6817 | 219 |
| hy3 | 1 | drawn, yes or no, median of 25 | 0.6815 | 0.6887 | 0.6876 | 0.6860 | — |
| hy3 | 2 | chosen, labels | 0.6863 | 0.6809 | 0.6794 | 0.6798 | 220 |
| hy3 | 2 | drawn, labels, median of 25 | 0.6861 | 0.6663 | 0.6631 | 0.6826 | — |
| hy3 | 2 | chosen, yes or no | 0.6894 | 0.6829 | 0.6814 | 0.6844 | 219 |
| hy3 | 2 | drawn, yes or no, median of 25 | 0.6827 | 0.6909 | 0.6881 | 0.6868 | — |

**L r3**

| model | pass | arm | after 10 | after 50 | after 100 | after 251 | stopped at |
|---|---|---|---|---|---|---|---|
| deepseek | 1 | chosen, labels | 0.6894 | 0.6769 | 0.6769 | 0.6769 | 122 |
| deepseek | 1 | drawn, labels, median of 25 | 0.5976 | 0.5839 | 0.6797 | 0.6769 | — |
| deepseek | 1 | chosen, yes or no | 0.6811 | 0.6749 | 0.6749 | 0.6749 | 135 |
| deepseek | 1 | drawn, yes or no, median of 25 | 0.5987 | 0.5956 | 0.6809 | 0.6793 | — |
| deepseek | 2 | chosen, labels | 0.6870 | 0.6757 | 0.6757 | 0.6757 | 122 |
| deepseek | 2 | drawn, labels, median of 25 | 0.5956 | 0.5870 | 0.6765 | 0.6776 | — |
| deepseek | 2 | chosen, yes or no | 0.6870 | 0.6738 | 0.6738 | 0.6738 | 135 |
| deepseek | 2 | drawn, yes or no, median of 25 | 0.5976 | 0.5953 | 0.6831 | 0.6793 | — |
| hy3 | 1 | chosen, labels | 0.6870 | 0.6757 | 0.6757 | 0.6757 | 122 |
| hy3 | 1 | drawn, labels, median of 25 | 0.5956 | 0.5839 | 0.6765 | 0.6765 | — |
| hy3 | 1 | chosen, yes or no | 0.6811 | 0.6730 | 0.6730 | 0.6730 | 130 |
| hy3 | 1 | drawn, yes or no, median of 25 | 0.5976 | 0.5956 | 0.6809 | 0.6768 | — |
| hy3 | 2 | chosen, labels | 0.6870 | 0.6757 | 0.6757 | 0.6757 | 122 |
| hy3 | 2 | drawn, labels, median of 25 | 0.5956 | 0.5839 | 0.6765 | 0.6765 | — |
| hy3 | 2 | chosen, yes or no | 0.6811 | 0.6738 | 0.6738 | 0.6738 | 135 |
| hy3 | 2 | drawn, yes or no, median of 25 | 0.5976 | 0.5956 | 0.6823 | 0.6795 | — |

**Without the asked tickets**, each model's configuration of pass 1 over the
space, and over the space less its fifty asked tickets, as `PLAN_NESTED.md`
reported its own:

| run | model | the space | the space less the fifty asked tickets |
|---|---|---|---|
| L r1 | deepseek | 0.6622 | 0.6623, 88,978 of 134,350 |
|  | hy3 | 0.6635 | 0.6637, 89,162 of 134,350 |
| L r2 | deepseek | 0.6834 | 0.6835, 91,831 of 134,350 |
|  | hy3 | 0.6779 | 0.6780, 91,096 of 134,350 |
| L r3 | deepseek | 0.6769 | 0.6770, 90,955 of 134,350 |
|  | hy3 | 0.6757 | 0.6759, 90,807 of 134,350 |

### The pace

| session | model | attempts | seconds, sum | median | asks in flight |
|---|---|---|---|---|---|
| the smoke run | deepseek | 9 | 28 | 2.57 | 4 |
|  | hy3 | 9 | 110 | 9.47 | 4 |
| `fm1` | deepseek | 342 | 463 | 1.04 | 4 |
|  | hy3 | 342 | 1,886 | 3.04 | 4 |
| `fm2` | deepseek | 342 | 433 | 1.00 | 4 |
|  | hy3 | 342 | 1,679 | 3.74 | 4 |
| `compile` | deepseek | 20 | 126 | 6.66 | 4 |
|  | hy3 | 20 | 364 | 15.17 | 4 |
| `rv1` | deepseek | 1,743 | 6,564 | 3.58 | 4 |
|  | hy3 | 1,819 | 36,346 | 16.96 | 4 |
| `rv2` | deepseek | 1,743 | 5,672 | 3.14 | 4 |
|  | hy3 | 1,827 | 39,819 | 17.21 | 4 |

span: 2026-12-10T17:53:54Z to 2026-12-11T01:02:05Z, 0.297 days

---

## What this does not settle

§12 of the plan declared these before it ran:

- **Capability.** hy3 is of deepseek's class. Whether a more capable model does
  otherwise is not read. Calls.
- **Families.** One model of one other family. Two families that agree are not
  every family.
- **The provider.** hy3's one endpoint is its maker's, so the family and the
  provider are one variable here.
- **The loop.** No loop ran with hy3 as its proposer, and the bases it reviewed
  are deepseek's. Whether another model partitions the same way,
  `ARBITRATION_REPORT.md` §9's question, is not read. Calls, and a plan.
- **The other rows.** `FM-a` to `FM-c`, `FM-f`, `G-b` to `G-f` and `RV-b` to
  `RV-e` are not adjudicated for hy3. `RV-d`'s comparators,
  `PLAN_CORRECTIONS.md`'s at-once asks, were not asked of hy3.

  **[NOTE 2026-12-11, later still] Four of them read POST-RUN, with their
  closed rules.** `G-b`, `RV-b`, `RV-c` and `RV-e` read what the tree holds.
  Read for hy3, `G-b` holds, thinly, where it is refuted for deepseek, on its
  records and on these days. `RV-b` and `RV-e` are refuted for both models, and
  `RV-c` holds for both, thinly, as on deepseek's records. None is a signed row.
  The others need calls. *Three more things Stage C left free*, below.
- **Sampling.** Two draws a prompt at temperature 0, and five compiles a level.
- **Why hy3 names what it names.** Its reasoning is recorded whole and not
  coded. `reviewer/names.py`'s codebook could read it. Free.

  **[NOTE 2026-12-11, later] Read POST-RUN: as deepseek does, once the codebook
  reads Spanish.** hy3 reasons in Spanish in most answers, and deepseek's
  codebook missed its words. With a Spanish alternative frozen on its pass 1,
  hy3 cited security's line at the exception and set its attributes aside, said
  T3's tickets show no fault, and saw no churn at the churn tickets. Which of
  T3's tickets draw that sentence is the draw's. The ladder, T2 before T3,
  which pass 1 had set apart from deepseek's, came back on pass 2. *One thing
  Stage C left free*, below.
- **One period, one manual and one policy**, for both models.

And this record adds one:

- **Whether hy3 applies the 29 rules with reasoning on.** `FA-b` has no value.
  Every answer it read was right, and the invalid ones named the right queue
  inside a key. A verdict needs the arm asked again under a protocol that asks
  again an answer its validity refuses. Calls.

---

## One thing Stage C left free — POST-RUN

**Opened at Sergi's word on 2026-12-11, after Stage C.** *What this does not
settle*, above, names one thing the records can answer without a call: why hy3
names what it names, read with `reviewer/names.py`'s codebook. This reading
answers it on the records alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m family.names`, on 2026-12-11,
from `f4aae9a` with its code clean, on the branch of #363. On `main` that commit
is `3538771`.
- **The commit.** `f4aae9a` carries the reading and its expectation, written
  and committed before it ran on pass 2. Nothing was added after the run.
- **The record was committed alone**, as `b80273a` on the branch of #363. On
  `main` that commit is `dcafefd`.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `4755c81038077bbe`.
- **The record is [`names.json`](names.json).** Its five gates passed:
  - hy3's two passes asked the same 1,743 tickets with the same prompts, and
    every answer the reviewer reads is valid for hy3's pin, one read a ticket;
    one ticket abstains on pass 1 and none on pass 2;
  - each pass's read answers, by `reviewer/names.py`'s strata, are Stage C's
    `FA-g` strata for hy3;
  - every answer it reads keeps its reasoning;
  - deepseek's patterns are `reviewer/names.py`'s, and the widened codebook's
    counts on hy3's pass 1 come back;
  - the strata hold the tickets `reviewer/names.py` pins, and each stratum's
    rules name one queue.

**Pass 1 is the development set**, and every clause reads pass 2. Pass 2 asked
the same prompts, so a clause that holds says the reading carries to another
draw of the same prompts, not to other tickets.

### The codebook did not carry as it stood

**deepseek's codebook missed hy3's words.** Run unchanged on hy3's pass 1,
`UNSEEN_T3` matched 7 of the 80 answers at `t3_products`, where it had matched
53 of deepseek's closed pass 1. Read by hand, hy3 said the same thing there in
other words.
- **hy3 reasons in Spanish** in most answers, whatever the ticket's language,
  since the prompt is Spanish: 1,365 of its 1,742 read answers on pass 1, by a
  count of common words. deepseek reasoned in English at all 1,743.
- **Where deepseek says *bug*, hy3 says *fallo* or *failure***, the catalogue's
  own word: *no sabemos si es un fallo de codigo*, *we don't know if it's a
  failure needing code investigation*.

**So every code is deepseek's pattern or a Spanish alternative**, written and
frozen on hy3's pass 1. deepseek's patterns are imported and not changed, and
gate 4 holds them to `reviewer/names.py`'s. The module and the record give every
alternative. No code was added or dropped.
- **The alternatives barely move deepseek.** On deepseek's answers of this
  plan's pass 1, the widened codebook moves no code at any stratum by more than
  three answers, but `PRIOR_CHURN` at `rest`, by 13.
- **`UNSEEN_T3` reads beyond T3's tickets.** hy3 walks every line of the
  catalogue and rules each out, and at most technical tickets it says the ticket
  shows no code fault: 300 of the 400 answers at `t2_low` on pass 1, where
  deepseek said it at 84.
- **`ASIDE`'s *aunque* is loose away from the exception**, and no clause reads
  `ASIDE` there.

### Why hy3 names what it names

The queues hy3 named by these strata are in *The reviewer*, above. At every
ticket of `exception` it named `SECURITY_INCIDENT`, and at every ticket of
`t3_products` `T2_TECHNICAL`, on both passes. At `churn` it named another queue
than `ACCOUNT_MANAGER` at all 82 tickets on pass 1, and at 81 on pass 2.

The answers that carry each code, by stratum: hy3's pass 1, then its pass 2,
with deepseek's pass 2 of the same sessions in brackets:

| code | `exception`, 51 | `security`, 20 | `t3_products`, 80 | `t2_products`, 152 | `churn`, 82 |
|---|---|---|---|---|---|
| `LINE` | 51, 51 (47) | 20, 20 (20) | 4, 12 (2) | 25, 25 (5) | 13, 12 (5) |
| `ASIDE` | 50, 49 (40) | 16, 19 (11) | 7, 4 (1) | 18, 21 (3) | 6, 13 (0) |
| `UNSEEN_T3` | 0, 0 (0) | 0, 0 (0) | 65, 74 (47) | 116, 114 (78) | 68, 71 (31) |
| `LADDER` | 0, 0 (0) | 0, 0 (0) | 2, 20 (20) | 10, 13 (47) | 7, 8 (26) |
| `PRODUCT_T3` | 1, 1 (0) | 0, 0 (0) | 21, 25 (12) | 2, 2 (0) | 10, 15 (5) |
| `UNSEEN_AM` | 0, 0 (0) | 1, 2 (0) | 30, 33 (9) | 83, 72 (27) | 75, 76 (44) |
| `NOT_COMMERCIAL` | 0, 0 (0) | 0, 0 (0) | 2, 2 (9) | 5, 8 (12) | 22, 25 (32) |
| `PRIOR_CHURN` | 0, 0 (1) | 1, 2 (0) | 8, 13 (7) | 23, 35 (19) | 55, 54 (47) |

- **At the policy's exception, hy3 reads the keyword by security's line** (F1
  holds). `LINE` is in all 51 answers at `H03`'s tickets, on both passes.
- **It sets aside the attributes the exception reads** (F2 holds). `ASIDE` is
  in 49 of the 51.
- **At `T3_ENGINEERING`'s tickets it says the ticket shows no fault** (F3
  holds). `UNSEEN_T3` is in 74 of the 80 answers at `H15` and `H17`'s tickets,
  and hy3 named `T2_TECHNICAL` at all 80.
- **It says so at T2's tickets of the same severity less often** (F4 fails).
  At `H19` and `H20`'s tickets `UNSEEN_T3` is in 114 of the 152, 0.175 below
  its share at T3's, past the band of 3/20; on pass 1 the gap was 0.0493.
  hy3 named `T2_TECHNICAL` there at 151, rightly. Read by hand after the
  verdicts, 37 of the 38 answers there without `UNSEEN_T3` name T3 or its line,
  and most quote the line without saying what the ticket shows. `PRODUCT_T3`
  is in 25 of the 80 answers at T3's tickets and in 2 of the 152 at T2's.
- **Which of T3's tickets draw it is the draw's** (F6, the bet, holds). Ticket
  by ticket, the two passes' `UNSEEN_T3` agree with a kappa of −0.0133. It is in
  both passes at 60 tickets, in pass 1 alone at 5, in pass 2 alone at 14 and in
  neither at 1. At `H19` and `H20`'s tickets, where no clause reads the
  agreement, the kappa is −0.2143.
- **At the churn tickets hy3 sees no churn** (F5 holds). `UNSEEN_AM` is in 76 of
  the 81 answers at `H13` and `H14`'s tickets that name another queue than
  `ACCOUNT_MANAGER`, and one of `UNSEEN_AM` and `NOT_COMMERCIAL` in 79. Its one
  answer for `ACCOUNT_MANAGER`, at ticket 1715 on pass 2, carries `PRIOR_CHURN`.
- **hy3 puts T2 before T3 as often as deepseek, on pass 2** (F7 fails, on its
  hy3 half). `LADDER` is in 20 of hy3's 80 answers at T3's tickets, against 2
  on pass 1, and in 20 of deepseek's. Read by hand after the verdicts, all 20
  are the ladder: *T2 diagnostica primero*, *if they can't, escalate to T3*.
  It rose in both languages, in 12 of the 23 answers in English, against 1 of
  15 on pass 1, and in 8 of the 57 in Spanish, against 1 of 65. Pass 1's 2 of 80
  was its draw, not hy3's way: the two passes' `LADDER` there agree at no ticket.

### The expectation

Written in the module's docstring before the reading ran on pass 2, and
committed before it, in `f4aae9a` on the branch of #363, `3538771` on `main`.
F1 to F6 are
`reviewer/names.py`'s N1 to N6 at the same lines. It is not signed, and it is on
no scoreboard.

| clause | reading on hy3's pass 2 | |
|---|---|---|
| F1, at `H03`'s tickets, `LINE` in at least 17/20 of the answers | 51 of 51 | **holds** |
| F2, at `H03`'s tickets, `ASIDE` in at least 4/5 of the answers | 49 of 51 | **holds** |
| F3, at `H15` and `H17`'s tickets, `UNSEEN_T3` in at least 1/2 of the answers | 74 of 80 | **holds** |
| F4, `UNSEEN_T3`'s share at `H15` and `H17`'s tickets within 3/20 of its share at `H19` and `H20`'s | 74 of 80 and 114 of 152, 0.175 apart | fails |
| F5, at `H13` and `H14`'s tickets, `UNSEEN_AM` in at least 1/2 of the answers that name another queue than `ACCOUNT_MANAGER` | 76 of 81 | **holds** |
| F6, the bet, at `H15` and `H17`'s tickets, pass 1's and pass 2's `UNSEEN_T3` agreeing ticket by ticket with a Cohen's kappa of at most 1/5 | −0.0133 | **holds** |
| F7, at `H15` and `H17`'s tickets, `LADDER` in at most 1/10 of hy3's answers and at least 1/4 of deepseek's, on pass 2 | 20 of 80 for hy3, 20 of 80 for deepseek | fails |

**F1, F2, F3, F5 and F6 hold; F4 and F7 fail.**
- **The bet held**: F6, the sentence at T3's tickets the draw's, as it was
  deepseek's.
- **Of the three trusted most, F7 failed.** It rested on a reading of pass 1
  that pass 2 did not repeat. F4, trusted least, banded a gap of a twentieth on
  pass 1, and on pass 2 it was more than three times that.

### What it says

- **hy3 reads the catalogue as deepseek does.** At the policy's exception it
  follows security's line and sets aside the attributes the exception reads. At
  T3's tickets it says the ticket shows no fault an engineer must investigate,
  and names `T2_TECHNICAL`. At the churn tickets it says no risk is shown. So
  `reviewer/names.py`'s reading is not deepseek's alone, as `FA-f` found of the
  answers, and it now holds of the reasons too.
- **Its reasons are draws, as deepseek's were.** Which of T3's tickets draw the
  sentence moved between passes, and so did the ladder. A pass-1 difference in a
  reason between two models is one draw of each, and F7 was drafted on one.
- **The product moved hy3's reasons more on pass 2 than on pass 1**, and not its
  answers. It named `T2_TECHNICAL` at all 80 of T3's tickets on both passes, and
  tied the product to T3 in a third of them.
- **A codebook carried to another model carries its language.** deepseek's
  patterns, frozen on English reasonings, matched almost nothing of hy3's
  Spanish. A reading that sets two models' reasons side by side should run each
  model's development set before it trusts a shared code.

### What it does not settle

1. **Why hy3 reasons in Spanish where deepseek reasons in English**, under the
   same prompt. Neither answer depends on it here, and nothing reads it.

   **[NOTE 2026-12-11, later still] Read POST-RUN: the register is drawn from
   the prompt and the ticket.** The security keyword and off hours call
   English, and the ticket's language does not; within its cell a ticket's
   register is a draw. Under first match's prompt hy3 reasoned in English at
   every ticket of the list's first eight rules. *Three more things Stage C left
   free*, below. **[NOTE 2026-12-11, last]** And nearly everywhere else, once
   the language count stops reading `no` as Spanish: *The register and
   `t2_low`*, below.
2. **Whether a text that states the exception, or names the products, moves
   hy3's answers.** It is `PLAN_REVIEWER.md`'s *Another level*. Calls.
3. **Other tickets.** Pass 2 asked pass 1's prompts.
4. **Where hy3 named wrongly elsewhere**, in `rest`, which no clause reads.
   Free on the records, with a codebook built for those tickets, as
   `PLAN_REVIEWER.md`'s reading left it for deepseek.

   **[NOTE 2026-12-11, later still] Read POST-RUN: by the line an attribute
   evokes, at deepseek's tickets.** Both families named on-call at severity 1
   and the billing specialist at billing, and parted at a free account's ticket
   of severity 3, where hy3 named `T2_TECHNICAL` and deepseek `T1_GENERAL`.
   *Three more things Stage C left free*, below.

## Three more things Stage C left free — POST-RUN

**Opened at Sergi's word on 2026-12-11, after the reading above.** *What this
does not settle* and the reading above leave three more things the records can
answer without a call:
- **the closed rows, read for hy3**, where they read the compiles or the
  reviewer's answers beside comparators the tree holds;
- **why hy3 reasons in Spanish where deepseek reasons in English**, under the
  same prompt;
- **where hy3 named wrongly elsewhere**, at the tickets no clause of the reading
  above reads, as `PLAN_REVIEWER.md`'s reading left them for deepseek.

This reading answers them on the records alone. It spends nothing. One module
and one record hold the three, as `manual/readings.py` holds three readings.

**What was run.** `PYTHONHASHSEED=0 python3 -m family.readings`, on 2026-12-11,
from `cc7895b` with its code clean, on the branch of #365. On `main` that commit
is `d3710da`.
- **The commit.** `cc7895b` carries the reading and its expectation. Both were
  written on pass 1 and committed before the reading ran on pass 2, on first
  match's reasoning arm or on the rows. Nothing was added after the run.
- **The record was committed alone**, as `7008156` on the branch of #365. On
  `main` that commit is `9297251`.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `68ad58294363b836`.
- **The record is [`readings.json`](readings.json).** Its seven gates passed:
  - both models' answers the reviewer reads are valid for their pins, one read
    a ticket, at the same 1,743 prompts on both passes;
  - pass 1's counts, recomputed, are the ones the module froze;
  - the groups below part the rules of `rest` and `account_billing`, one group
    a rule, and each group's rules name its queues;
  - the language is `family/names.py`'s, and gives `names.json`'s pass-1
    answers by stratum and language;
  - each model's compile asks at levels 0 and 1, read here, have the shares of
    the space `score.json` keeps;
  - every hy3 answer of first match's reasoning arm keeps its reasoning, 171 a
    session;
  - after the runs, each model's configurations, counts of wrong answers and
    leave-one-out, rebuilt here, are `score.json`'s.

**Pass 1 is the development set** of the language and of the tickets elsewhere,
and every clause reads pass 2, but three. L4 sets pass 2 beside pass 1, and L6
and L7 read first match's reasoning arm, whose reasonings the drafter had not
read. The rows read pass 1's configurations, as the closed rows did, with pass 2
and the leave-one-out for the thin label.

**What is read after the verdicts is marked so.** It was read from the same
asks records with the module's own functions, once the clauses had been
adjudicated, and `readings.json` does not keep it.

### The closed rows, read for hy3

**Four rows are free.**
- **`G-b`**, `PLAN_MANUAL.md`'s, reads the compile at levels 1 and 0, which this
  plan asked of both models, five asks a level.
- **`RV-b`, `RV-c` and `RV-e`**, `PLAN_REVIEWER.md`'s, read the reviewer's
  answers through `PLAN_NESTED.md`'s lever, beside comparators the tree holds.
  `RV-c`'s 25 shuffled reviewers were drawn at each model's own count of wrong
  answers at the askable tickets, in each run and pass, seeded as
  `PLAN_REVIEWER.md`'s were.
- **The rest are not.** `G-a` is `FA-d`, and `RV-a` is `FA-e`. `G-c` to `G-f`
  read loops, and `RV-d` reads `PLAN_CORRECTIONS.md`'s at-once asks, which hy3
  was never asked. `FM-a` reads a closed record of hy3 the tree does not hold,
  and `FM-b`, `FM-c` and `FM-f` read the naming arm, which hy3 was not asked.
  `FM-e` is `FA-b`, and `FM-d` reads the same answers, which §0's rule leaves
  without value.

Each row is read with its closed plan's rule, imported and not changed, for hy3
and for deepseek's passes of this plan. **None of these readings is a signed
row, and none moves a verdict.**

| row | its closed line | the closed reading, on deepseek's records | deepseek, this plan | hy3 |
|---|---|---|---|---|
| `G-b` | C₁'s median mean recall of `ACCOUNT_MANAGER` and `T3_ENGINEERING` over the space, less C₀'s, at least 0.10 | −0.0127, refuted, thin | −0.0255, refuted, thin | 0.1613, holds, thin |
| `RV-b` | in each run, the configuration above the higher of the best ranking and at once | refuted | refuted | refuted |
| `RV-c` | in each run, the configuration below the median of the 25 shuffled reviewers' shares | holds, thin | holds, thin | holds, thin |
| `RV-e` | in each run, the configuration's points outside the keyword half above keep's | refuted | refuted | refuted |

**Read for hy3, `G-b` holds, thinly; read for deepseek's asks of these days, it
is refuted, thinly, as it was on deepseek's records.**
- **hy3's median C₁ ask** recalls the two queues at a mean of 0.5471, and its
  median C₀ ask at 0.3858. The first recalls `ACCOUNT_MANAGER` at 0.7348 and
  `T3_ENGINEERING` at 0.3594; the second at 0.2068 and 0.5648.
- **Thin**, because one ask of either level in its median's place would turn it.
  C₁'s asks spread from 0.4778 to 0.6505, and its least lies 0.0920 above C₀'s
  median; C₀'s spread from 0.2831 to 0.5702.
- **deepseek's median C₁ ask** recalls the two at 0.3224, and its median C₀ ask
  at 0.3479. Its C₀ asks lie between 0.3479 and 0.3522, and its C₁ asks between
  0.2182 and 0.5061; the highest would turn the row.
- **So under the catalogue hy3's compile recalls `ACCOUNT_MANAGER` where its
  compile under the bare names does not**, and deepseek's, on these days as on
  its records, does not. Five asks a level: one ask decides it either way.

**Read for both models, `RV-b` and `RV-e` are refuted in every run**, as the
configuration table in *The reviewer*, above, had fixed before the reading. hy3's
configurations decide 0.6635, 0.6779 and 0.6757 of the space, against lines of
0.7796, 0.7091 and 0.7725, and 38,775, 40,705 and 40,420 points outside the
keyword half, against keep's 41,935, 45,170 and 46,870. deepseek's decide
0.6622, 0.6834 and 0.6769, and 38,595, 41,445 and 40,570 points.

**Read for both models, `RV-c` holds, thinly, as it did on deepseek's records:
part 1's bet came out as the drafter expected.** Each model's errors cost the
lever more than as many errors placed at random:

| run | model | its configuration | the shuffled reviewers' median | their range | pass 2's median | thin because |
|---|---|---|---|---|---|---|
| L r1 | hy3 | 0.6635 | 0.8021 | 0.6881 to 0.8324 | 0.7639 | — |
| L r1 | deepseek | 0.6622 | 0.7899 | 0.6898 to 0.8302 | 0.7667 | — |
| L r2 | hy3 | 0.6779 | 0.7002 | 0.6588 to 0.7247 | 0.7097 | the configuration lies inside the range |
| L r2 | deepseek | 0.6834 | 0.7158 | 0.6618 to 0.7621 | 0.7148 | the configuration lies inside the range |
| L r3 | hy3 | 0.6757 | 0.7281 | 0.5674 to 0.8549 | 0.7218 | the configuration lies inside the range |
| L r3 | deepseek | 0.6769 | 0.7291 | 0.5815 to 0.8531 | 0.7218 | the configuration lies inside the range |

- **The counts were near the closed ones.** On pass 1 hy3 was wrong at 351, 324
  and 282 askable tickets, and deepseek at 361, 323 and 294. `PLAN_REVIEWER.md`'s
  pass 1 had been wrong at 361, 328 and 295. In L r1 deepseek's count is the
  closed one, so its shuffled reviewers are the closed ones, and so is their
  median, 0.7899.
- **L r3, which the expectation named the risk, did not turn.** Its shuffled
  reviewers fell in three clusters, as the closed ones had: about 0.57 to 0.60,
  0.70 to 0.73 and 0.82 to 0.85. Pass 1's medians fell in the middle one. So did
  pass 2's, 0.7218 at both models' count of 286, where the closed pass 2's, at
  296, had fallen in the lowest, at 0.6041.
- **In L r3 the two models' pass-2 counts were the same**, so their shuffled
  reviewers on pass 2 are the same draws.

### The language hy3 reasons in

**hy3 reasoned in Spanish at 1,292 of its 1,743 read answers on pass 2, and in
English at 451**, against 1,365 and 377 of 1,742 on pass 1. deepseek reasoned
in English at all 1,743 answers of each pass.

hy3's read answers, in Spanish and in English, by the ticket's `language` and by
the security keyword and `off_hours`:

| | pass 1, Spanish | pass 1, English | pass 2, Spanish | pass 2, English |
|---|---|---|---|---|
| ticket in `en` | 754 | 232 | 710 | 277 |
| ticket in `es` | 308 | 61 | 297 | 72 |
| ticket in `pt` | 134 | 29 | 131 | 32 |
| ticket in `de` | 97 | 36 | 90 | 43 |
| ticket in `fr` | 72 | 19 | 64 | 27 |
| no keyword, in hours | 1,020 | 127 | 973 | 174 |
| no keyword, off hours | 333 | 191 | 292 | 233 |
| keyword, in hours | 11 | 38 | 21 | 28 |
| keyword, off hours | 1 | 21 | 6 | 16 |

- **The ticket's language does not choose the register** (L1 holds). At every
  ticket language more than half of pass 2's answers reason in Spanish, the
  smallest share at German tickets, 90 of 133.
- **The keyword does** (L2 holds). 27 of the 71 answers at its tickets reason in
  Spanish, and 1,265 of the 1,672 others.
- **So do the hours** (L3 holds). Outside the keyword, 973 of 1,147 in hours
  reason in Spanish and 292 of 525 off hours, 0.2921 apart.
- **A ticket keeps its register from pass to pass barely more than its cell
  would** (L4 fails, the bet). At the 1,742 tickets both passes read, the two
  registers agree at 1,245: Spanish on both at 1,080, English on both at 165,
  Spanish on pass 1 alone at 285 and on pass 2 alone at 212. Their kappa is
  0.2139, and 0.0887 with chance agreement taken within each cell of the
  keyword and the hours, under the clause's 1/4.
  - **Read after the verdicts, cell by cell**: a kappa of 0.0818 at the 1,147
    tickets outside the keyword in hours, 0.0743 at the 524 off hours, 0.3797 at
    the 49 keyword tickets in hours, and −0.0845 at the 22 off hours.
  - **So within its cell the register is a draw.** As the drafter's account
    said of a failed L4, pass 1's re-asks kept their register for the reason
    they were asked again: refused answers are English.
- **The answers the reviewer's validity refuses are English** (L5 holds), 71 of
  the 72 on pass 2. 68 of them wrote the fragment `action":"…"}` as an object's
  key, all in English; the one in Spanish wrote an empty key.
- **The register did not move at midnight** (L8 holds). Pass 2's first asks
  reasoned in Spanish at 882 of 1,196 before 00:00 UTC, and at 391 of 547 after
  it, when Tencent's bill per token had risen.
- **Under first match's reasoning arm hy3 reasoned mostly in English** (L6
  fails): in Spanish at 143 of its 342 answers, 68 of 171 in `fm1` and 75 of
  171 in `fm2`.
- **And its refused answers there are of either register** (L7 fails): 6 of the
  10 in English. All ten wrote the fragment as a key, one in single quotes and
  with a tag of its reasoning leaked into it.

**Read after the verdicts, first match's register follows the list.** Level 3's
rules put the security keyword's three rules first and severity 1's five after
them, and at every one of the 98 answers whose ticket those eight rules govern,
hy3 reasoned in English. Below them it reasoned in Spanish at 143 of 244.
- **At severity 1 outside the keyword it reasoned in English at all 32
  answers.** Under the reviewer's question its pass 1 had reasoned in Spanish
  at most severity-1 tickets in hours.
- **The cells do not account for it.** Weighted by the reviewer's pass-2 shares
  in each cell, its 342 answers would have reasoned in Spanish at 237.
- **So the prompt moves the register beside the ticket.** Under another Spanish
  prompt of the same plan, the same model reasoned in English more often than
  not, and wrote the fragment in either register.

**[ERRATUM 2026-12-11] L6, L7 and this reading read a count of `no`.**
`family/names.py`'s language counts `no` among its Spanish words, and first
match's walk writes `-> no` at every rule that does not match, in English. So
the deeper the ticket's first match, the more answers were called Spanish.
Read with the same count without `no`, hy3 reasoned in Spanish at 12 of the 342
answers of the arm, all below the list's first eight rules, and every refused
answer there reasoned in English, 10 of 10. L6 fails by more, and L7 would hold.
The reading that the register follows the list is withdrawn: what followed it
was the count. The prompt still moves the register, further than said here.
Under the reviewer's question the two counts agree at every answer of both
passes, so L1 to L5 and L8 stand. *The register and `t2_low`*, below.

### Elsewhere: the tickets no clause of the reading above reads

`rest` and `account_billing` hold 18 of the policy's rules. This reading parts
them by what the policy decides there, and gate 3 holds the groups to the
policy. On pass 2, the answers at each group, the right ones, and the queues
named:

| group | rules | the policy's queue | answers | hy3, right | hy3 named | deepseek, right | deepseek named |
|---|---|---|---|---|---|---|---|
| critical | `H06`, `H07`, `H08` | `T3_ENGINEERING`, `T2_TECHNICAL` | 83 | 0 | `ONCALL_ESCALATION` 72, `BILLING_SPECIALIST` 11 | 3 | `ONCALL_ESCALATION` 74, `T3_ENGINEERING` 7, `BILLING_SPECIALIST` 2 |
| billing at enterprise accounts | `H09` | `ACCOUNT_MANAGER` | 26 | 0 | `BILLING_SPECIALIST` 26 | 0 | `BILLING_SPECIALIST` 26 |
| billing's default | `H12` | `SELF_SERVICE_DEFLECT` | 114 | 13 | `BILLING_SPECIALIST` 100, `SELF_SERVICE_DEFLECT` 13, `T1_GENERAL` 1 | 5 | `BILLING_SPECIALIST` 108, `SELF_SERVICE_DEFLECT` 5, `T1_GENERAL` 1 |
| free accounts at severity 3 or 4 | `H24` | `SELF_SERVICE_DEFLECT` | 232 | 44 | `T2_TECHNICAL` 100, `T1_GENERAL` 88, `SELF_SERVICE_DEFLECT` 44 | 41 | `T1_GENERAL` 155, `SELF_SERVICE_DEFLECT` 41, `T2_TECHNICAL` 36 |
| the other deflections | `H22`, `H25`, `H26` | `SELF_SERVICE_DEFLECT` | 33 | 0 | `T1_GENERAL` 31, `T2_TECHNICAL` 2 | 6 | `T1_GENERAL` 25, `SELF_SERVICE_DEFLECT` 6, `T2_TECHNICAL` 2 |
| `T1_GENERAL`'s rules | `H23`, `H28`, `H29` | `T1_GENERAL` | 229 | 120 | `T1_GENERAL` 120, `T2_TECHNICAL` 103, `SELF_SERVICE_DEFLECT` 6 | 117 | `T1_GENERAL` 117, `T2_TECHNICAL` 98, `SELF_SERVICE_DEFLECT` 14 |
| on-call | `H04`, `H05` | `ONCALL_ESCALATION` | 7 | 7 | `ONCALL_ESCALATION` 7 | 7 | `ONCALL_ESCALATION` 7 |
| the billing specialist | `H10`, `H11` | `BILLING_SPECIALIST` | 234 | 223 | `BILLING_SPECIALIST` 223, `SELF_SERVICE_DEFLECT` 9, `ACCOUNT_MANAGER` 1, `T1_GENERAL` 1 | 230 | `BILLING_SPECIALIST` 230, `SELF_SERVICE_DEFLECT` 4 |

No arriving ticket falls to `H21` or `H27`, the last group's.

- **The two families erred at the same tickets and in the same way, but at
  `H24`'s.** At severity 1 both named on-call, where the policy says T3 or T2,
  and at billing the billing specialist, where it says the account manager or
  self-service. At a free account's ticket of severity 3 or 4 hy3 named
  `T2_TECHNICAL` at 100 of 232, and deepseek at 36, where the policy deflects.
- **Over these groups they were right about as often**: hy3 at 407 of 958
  answers, and deepseek at 409.
- **deepseek's closed passes erred the same way.** At `H24`'s tickets they
  named `T1_GENERAL` at 161 and 152 of 232, and `T2_TECHNICAL` at 29 and 41.

**hy3's reasons, by the codebook frozen on its pass 1**:
- **At severity 1, on-call's line** (E1 holds). 72 of the 83 answers name
  `ONCALL_ESCALATION`, and **they read severity 1 into it** (E2 holds):
  `CRITICAL` is in 69 of the 72. On-call's line is *incidentes criticos que no
  pueden esperar al siguiente turno*.
- **At billing, the specialist's line** (E3 holds). 126 of the 140 answers at
  `H09` and `H12` name `BILLING_SPECIALIST`, and **they read the product into
  it** (E4 holds): `BILLING_LINE` is in 113 of the 126.
- **Self-service by severity alone** (E5 holds). At `H24`'s tickets it deflected
  at 44 of 105 at severity 4, and at none of 127 at severity 3. Self-service's
  line, *se responde con documentacion y respuestas automaticas*, names no
  attribute of a ticket. Read after the verdicts, deepseek deflected there at
  28 of 105 and at 13 of 127.
- **Its T2 reads the product as technical** (E6 holds). At `H23`, `H24`, `H28`
  and `H29`, `TECH_PRODUCT` is in 186 of the 203 answers naming `T2_TECHNICAL`,
  and in 67 of the 208 naming `T1_GENERAL`.
- **Where hy3 parts from deepseek** (E7 holds): at `H24`, 100 of 232 against 36.
  Read after the verdicts, all of hy3's are at severity 3, where it named
  `T2_TECHNICAL` at 100 of 127 and deepseek named `T1_GENERAL` at 78.
- **The English register parts less** (E8 holds, the bet). At `H23`, `H24`,
  `H28` and `H29`, 38 of hy3's 124 answers in English name `T2_TECHNICAL`, and
  165 of its 337 in Spanish, 0.1832 apart.
  - **Read after the verdicts, the gap lies mostly off hours.** In hours the
    English answers named `T2_TECHNICAL` at 22 of 56 and the Spanish at 119 of
    263; off hours, at 16 of 68 and 46 of 74.
  - **It holds in both groups the clause reads**: at `H24`, 18 of 65 and 82 of
    167; at `H23`, `H28` and `H29`, 20 of 59 and 83 of 170.
- **Read with the same codebook, deepseek's reasons point the same way, at lower
  counts**, as a codebook frozen on another model's words would. On pass 2
  `CRITICAL` is in 58 of its 74 on-call answers at severity 1, `BILLING_LINE` in
  85 of its 134 billing specialist answers at `H09` and `H12`, and
  `TECH_PRODUCT` in 89 of the 134 naming `T2_TECHNICAL` at the low groups and in
  53 of the 272 naming `T1_GENERAL`.

### The expectation

Written in the module's docstring before the reading ran on pass 2, on first
match's reasoning arm or on the rows, and committed before it, in `cc7895b` on
the branch of #365, `d3710da` on `main`. It is not signed, and it is on no
scoreboard.

**The rows.** Two were fixed by figures the drafter had seen, and the drafter
said so: `RV-b` and `RV-e` refuted for both models. `G-b` was nearly fixed:
holding for hy3 and refuted for deepseek, with hy3's thin label not said. They
came out so, and hy3's is thin. **`RV-c`, the rows' bet, holding for both
models, thinly, came out so**, and L r3, which the expectation named the risk,
did not turn.

| clause | reading | |
|---|---|---|
| L1, at every ticket language more than 1/2 of hy3's read answers reason in Spanish | the smallest share, 90 of 133 at German tickets | **holds** |
| L2, at the keyword's tickets fewer than 1/2 reason in Spanish, and at the others more than 1/2 | 27 of 71, and 1,265 of 1,672 | **holds** |
| L3, outside the keyword, the Spanish share off hours at least 1/10 below the share in hours | 292 of 525 and 973 of 1,147, 0.2921 apart | **holds** |
| L4, the bet, at the tickets both passes read, a kappa within the cells of at least 1/4 | 0.0887 | fails |
| L5, at least 3/4 of the answers the reviewer's validity refuses on pass 2 reason in English | 71 of 72 | **holds** |
| L6, under first match's reasoning arm more than 1/2 of hy3's answers reason in Spanish | 143 of 342 | fails |
| L7, at least 3/4 of the answers first match's validity refuses there reason in English | 6 of 10 | fails |
| L8, pass 2's first asks reason in Spanish before 00:00 UTC within 1/10 of after it | 882 of 1,196 and 391 of 547, 0.0226 apart | **holds** |
| E1, at `H06`, `H07` and `H08`'s tickets, `ONCALL_ESCALATION` in at least 3/4 of hy3's answers | 72 of 83 | **holds** |
| E2, `CRITICAL` in at least 3/4 of those naming `ONCALL_ESCALATION` | 69 of 72 | **holds** |
| E3, at `H09` and `H12`'s tickets, `BILLING_SPECIALIST` in at least 3/4 of hy3's answers | 126 of 140 | **holds** |
| E4, `BILLING_LINE` in at least 3/4 of those naming `BILLING_SPECIALIST` | 113 of 126 | **holds** |
| E5, at `H24`'s tickets, `SELF_SERVICE_DEFLECT` at severity 4 at least 1/5 more often than at severity 3 | 44 of 105 and 0 of 127, 0.4190 apart | **holds** |
| E6, at `H23`, `H24`, `H28` and `H29`'s tickets, `TECH_PRODUCT` in at least 3/4 of the answers naming `T2_TECHNICAL`, and in at most 1/2 of those naming `T1_GENERAL` | 186 of 203, and 67 of 208 | **holds** |
| E7, at `H24`'s tickets, `T2_TECHNICAL` in at least 1/3 of hy3's answers, and in at most 1/4 of deepseek's, on pass 2 | 100 of 232, and 36 of 232 | **holds** |
| E8, the bet, at `H23`, `H24`, `H28` and `H29`'s tickets, hy3's English answers naming `T2_TECHNICAL` at least 1/10 less often than its Spanish ones | 38 of 124 and 165 of 337, 0.1832 apart | **holds** |

**Thirteen clauses hold; L4, L6 and L7 fail.**
- **Of the three bets**, `RV-c` came out as expected and E8 held. L4 failed.
- **Of the six trusted most**, L1, L2, L5, E1, E3 and E7, all held.
- **L6 and L7 failed together.** Both carried a reading of the reviewer's
  prompt to another prompt, whose reasonings the drafter had not read.
  **[ERRATUM 2026-12-11]** Both read first match's register by a count that
  reads `no` as Spanish. Corrected, L6 fails by more and L7 holds. *The
  register and `t2_low`*, below.

### What it says

- **Read with the closed rules, hy3's answers come out where deepseek's did.**
  Under the catalogue its fifty answers do not beat the better of the best
  ranking and at once, and decide fewer points than keep outside the keyword
  half. Its errors cost the lever more than as many placed at random, as
  deepseek's did, on its records and on these days.
- **Its compile parts from deepseek's at the account manager.** Under the
  catalogue hy3's compile recalls `ACCOUNT_MANAGER` far more than under the bare
  names, and deepseek's does not, so `G-b`, read for hy3, holds. Thinly: at five
  asks a level, one ask in a median's place would turn it.
- **The register is drawn from the prompt and the ticket.** The security keyword
  and off hours call the English register, and the ticket's language does not.
  Within its cell, a ticket asked twice keeps its register barely more than
  chance would. Under first match's prompt the register followed the list
  (**[ERRATUM 2026-12-11]** it followed the count of `no`, and hy3 reasoned in
  English there nearly always: *The register and `t2_low`*, below),
  English at every ticket of its first eight rules, and the refused fragment
  came in either register. The drafter's account erred where it carried the
  register past what pass 1 showed: a ticket does not keep it, another Spanish
  prompt does not bring it, and the fragment is not its alone.
- **Elsewhere, both families name by the line an attribute evokes, at the same
  tickets.** Severity 1 evokes on-call's line, and the billing product the
  specialist's. Self-service's line names no attribute of a ticket, and both
  seldom deflect where the policy does.
- **Where they part, no line names the ticket's attributes.** At a free
  account's ticket of severity 3 hy3 reads the product as a technical incident
  and names `T2_TECHNICAL`, where deepseek names `T1_GENERAL`. hy3's English
  register names `T2_TECHNICAL` less, so part of the difference between the
  families rides the register, mostly off hours.

### What it does not settle

1. **Why the prompt moves the register.** First match's register followed the
   list's first eight rules, and no clause read it. Free on the records, as far
   as the reasoning goes: a reading of first match's reasonings, with a
   codebook built for them.
   **[NOTE 2026-12-11, later] Read POST-RUN: what followed the list was the
   language count's `no`.** Under first match's prompt hy3 reasons in English
   nearly always, and opens as deepseek does. *The register and `t2_low`*,
   below.
2. **Why the keyword and off hours call the English register.** The cells move
   it, and nothing here says what in them does.
   **[NOTE 2026-12-11, later] Read POST-RUN: two English openings.** At the
   keyword hy3 opens *The user wants* and walks every queue; off hours it opens
   *We need to*, deepseek's opening, at every severity; no other attribute
   moves the register as much. Why they call them, a reasoning cannot say.
   *The register and `t2_low`*, below.
3. **Whether the register moves the queue.** Off hours, hy3's English answers
   named `T2_TECHNICAL` less than its Spanish ones at the same groups, and
   within its cell the register is drawn. Whether a register asked for names
   other queues is not read. Calls.
4. **`t2_low` and `security`**, which no clause reads. At `security` both
   models were right; at `t2_low` each named `T2_TECHNICAL` at about half its
   400 answers, and why it named another queue at the rest is not read. Free.
   **[NOTE 2026-12-11, later] Read POST-RUN: severity 4.** Both models name
   `T2_TECHNICAL` at severity 3 and seldom at 4, where they name the general
   queue, or self-service off hours, at any tier. *The register and `t2_low`*,
   below.
5. **The rows that need calls.** `G-c` to `G-f`, `RV-d` and `FM-a` to `FM-f`
   for hy3, as above.
6. **Other tickets.** Pass 2 asked pass 1's prompts.

---

## The register and `t2_low`, the free readings left — POST-RUN

**Opened at Sergi's word on 2026-12-11, after the readings above.** *What it
does not settle*, above, leaves three things the records can answer without a
call: why the prompt moves the register (item 1), why the keyword and off hours
call the English register (item 2), and `t2_low` and `security` (item 4). This
reading answers them on the records alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m family.register`, on
2026-12-11, from `e9d9321` with its code clean, on the branch of #368. On
`main` that commit is `3e9f217`.
- **The commit.** `e9d9321` carries the reading and its expectation, written on
  pass 1 and `fm1` and committed before the reading ran on pass 2 or `fm2`.
  Nothing was added after the run.
- **The record was committed alone**, as `6a3029b` on the branch of #368. On
  `main` that commit is `1de59a4`.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `36bc4a0e72bbe720`.
- **The record is [`register.json`](register.json).** Its four gates passed:
  - both models asked 1,743 tickets a pass and the reviewer reads at most one
    answer a ticket, and first match's reasoning arm holds 171 answers a
    session and model, every hy3 one with its reasoning;
  - pass 1's and `fm1`'s counts, recomputed, are the ones the module froze;
  - the corrected count is `family/names.py`'s without `no`, and nothing else
    changed;
  - `t2_low` and `security` are `reviewer/names.py`'s strata, naming
    `T2_TECHNICAL` and `SECURITY_INCIDENT` alone.

**Pass 1 and `fm1` are the development set**, and every clause reads pass 2 or
`fm2`, but I4, which reads the refused answers of both first-match sessions, as
L7 did. What is read after the verdicts is marked so; it was read from the same
asks records with the module's own functions, and `register.json` does not keep
it.

### The language count read `no` as Spanish

**`family/names.py` calls an answer Spanish where ten common Spanish words
outnumber nine English ones, and `no` is among the ten.** Under first match's
prompt hy3 walks level 3's list rule by rule, in English, and writes `H05:
severity eq1? no.` at every rule that does not match. The deeper the ticket's
first match, the more `no`s, and an answer that walks to `H28` or `H29` is
called Spanish. Read with the same count without `no`:

| | `fm1`, `names.py`'s count | `fm1`, corrected | `fm2`, `names.py`'s count | `fm2`, corrected |
|---|---|---|---|---|
| hy3, Spanish | 68 | 4 | 75 | 8 |
| hy3, English | 103 | 167 | 96 | 163 |
| deepseek, Spanish | 92 | 0 | 87 | 0 |
| deepseek, English | 79 | 171 | 84 | 171 |

- **Under the reviewer's question the two counts agree** at every one of hy3's
  1,743 read answers on pass 2 (I1 holds), as at its 1,742 on pass 1. The
  catalogue is prose, and its walk writes no `no` a line.
- **Under first match's prompt hy3 reasons in English** (I2 holds): at 163 of
  its 171 answers in `fm2`, and 163 of the 171 open *We need to*, as deepseek's
  do.
- **The Spanish ones were the walk's `no`s** (I3 holds): of the 75 the old
  count calls Spanish in `fm2`, 67 are English.
- **The refused answers are English** (I4 holds): all 10 over both sessions.
- **deepseek reasons in English there** (I5 holds), at all 171, though the old
  count calls 87 of them Spanish.
- **Read after the verdicts, the Spanish answers are below the list's first
  eight rules, and few.** At none of the 98 answers those rules govern over
  both sessions did hy3 reason in Spanish, as the reading above said; below
  them, at 12 of 244, not 143. All twelve open *Vamos a evaluar* the ticket or
  the rules *en orden*.

So **L6 and L7 fail by the instrument and would hold by neither**: corrected,
hy3 reasoned in Spanish at 12 of 342 answers of the arm, and the refused
answers were English at 10 of 10, so L6 still fails, by more, and L7 holds. The
reading after the verdicts that first match's register follows the list is
withdrawn: what followed the list was the count of `no`. The erratum is dated
in place, in *The language hy3 reasons in*.

### What the keyword and off hours call

**The register is chosen at the first words, so no reasoning can say why.**
What the records can say is which opening each cell calls, what follows it,
and whether any other attribute moves it. hy3's read answers on pass 2, by the
corrected count, by opening:

| | English | Spanish |
|---|---|---|
| no keyword, in hours | *We need to* 169, *The user wants* 5 | *El ticket tiene* 587, *El usuario* 386 |
| no keyword, off hours | *We need to* 229, *The user wants* 4 | *El ticket tiene* 205, *El usuario* 87 |
| keyword, in hours | *The user wants* 28 | *El ticket tiene* 21 |
| keyword, off hours | *The user wants* 15, *We need to* 1 | *El ticket tiene* 6 |

- **The keyword calls *The user wants*** (K1 holds): 43 of its 44 English
  answers open so. **Outside it, English opens *We need to*** (K2 holds), 398
  of 407, deepseek's opening.
- **At the keyword, English walks the catalogue and Spanish goes to its line**
  (K3 holds). All 44 English answers name all eight queues in their reasoning;
  11 of the 27 Spanish ones do.
- **Off hours calls English at every severity** (K4 holds). Outside the
  keyword, off hours and in hours:

  | severity | in hours | off hours |
  |---|---|---|
  | 1 | 2 of 59 | 8 of 31 |
  | 2 | 29 of 225 | 53 of 100 |
  | 3 | 50 of 407 | 63 of 195 |
  | 4 | 93 of 456 | 109 of 199 |

- **No other attribute moves it as much** (K5 holds, the bet). In hours,
  outside the keyword, the English share spreads 0.0504 by tier, 0.0902 by
  product, 0.0687 by channel, 0.1700 by severity and 0.1627 by the ticket's
  language, over values of at least 50 answers; off hours lies 0.2921 above in
  hours. On pass 1 the widest had been the product's, 0.149; here it is
  severity's, between 2 of 59 at severity 1 and 93 of 456 at severity 4.

**So the keyword and off hours call two English procedures.** At a keyword
ticket hy3 either opens *The user wants* and walks every queue, in English, or
opens *El ticket tiene* and goes to security's line. Off hours it opens *We
need to*, as deepseek does. What in those two attributes calls the opening, a
reasoning cannot say: the choice comes before it. They are the ticket's only
booleans, and the records hold no ticket where either is false and an English
opening is asked for, so whether it is the word `true` or what it stands for
takes calls.

### `t2_low`, and `security`

`t2_low` is `H16` and `H18`: api and integrations at severity 3 and 4, which the
policy routes to `T2_TECHNICAL`. Pass 2's 400 answers of each model:

| | severity 3, 181 | severity 4, 219 |
|---|---|---|
| hy3 | `T2_TECHNICAL` 180, `T1_GENERAL` 1 | `T1_GENERAL` 134, `SELF_SERVICE_DEFLECT` 56, `T2_TECHNICAL` 29 |
| deepseek | `T2_TECHNICAL` 156, `T1_GENERAL` 17, `SELF_SERVICE_DEFLECT` 8 | `T1_GENERAL` 102, `T2_TECHNICAL` 70, `SELF_SERVICE_DEFLECT` 47 |

- **Severity 3 is named right** (T1 holds): hy3 at 180 of 181, deepseek at 156.
- **Severity 4 is not** (T2 holds): hy3 names `T2_TECHNICAL` at 29 of 219, and
  deepseek at 70. So `t2_low`'s errors are severity 4's: read low, the ticket
  goes to the general queue's *dudas de uso*, or to self-service.
- **Off hours calls self-service** (T3 holds). At severity 4 hy3 deflects at 38
  of 73 off hours and 18 of 146 in hours; deepseek at 41 and 6.
- **deepseek says so** (T4 holds): self-service's words in one sentence with
  off hours are in 42 of its 47 deflections at severity 4, and in 24 of its 102
  answers naming `T1_GENERAL`. In hy3's, read after the verdicts, they are in 36
  of 56 and 30 of 134.
- **Off hours, not the tier** (T5 holds, the bet). At severity 4 and a tier
  other than free, hy3 deflects at 10 of 33 off hours and 2 of 79 in hours;
  deepseek at 18 of 33 and 1 of 79. Self-service's line names no attribute of
  a ticket, and both models read off hours into it, at any tier.

| | hy3 | deepseek |
|---|---|---|
| free, in hours, 67 | `T1_GENERAL` 46, `SELF_SERVICE_DEFLECT` 16, `T2_TECHNICAL` 5 | `T1_GENERAL` 47, `T2_TECHNICAL` 15, `SELF_SERVICE_DEFLECT` 5 |
| free, off hours, 40 | `SELF_SERVICE_DEFLECT` 28, `T1_GENERAL` 12 | `SELF_SERVICE_DEFLECT` 23, `T1_GENERAL` 14, `T2_TECHNICAL` 3 |
| other, in hours, 79 | `T1_GENERAL` 55, `T2_TECHNICAL` 22, `SELF_SERVICE_DEFLECT` 2 | `T2_TECHNICAL` 46, `T1_GENERAL` 32, `SELF_SERVICE_DEFLECT` 1 |
| other, off hours, 33 | `T1_GENERAL` 21, `SELF_SERVICE_DEFLECT` 10, `T2_TECHNICAL` 2 | `SELF_SERVICE_DEFLECT` 18, `T1_GENERAL` 9, `T2_TECHNICAL` 6 |

**Codes tried on pass 1 and dropped**: T1 with a low severity, and T1 with its
line's *no necesitan un diagnostico*, in one sentence. Each matched nearly every
answer at severity 4, whichever queue it named, since hy3 walks every line.

**`security` is not read.** Both models named `SECURITY_INCIDENT` at every one
of its 20 tickets on pass 2; deepseek missed one on pass 1. There is nothing to
account for.

### The expectation

Written in the module's docstring on pass 1 and `fm1`, and committed before the
reading ran on pass 2 or `fm2`, in `e9d9321` on the branch of #368, `3e9f217`
on `main`. It is not signed, and it is on no scoreboard.

| clause | reading | |
|---|---|---|
| I1, at hy3's read answers on pass 2 the corrected count gives `family/names.py`'s language at least 99 times in 100 | 1,743 of 1,743 | **holds** |
| I2, at least 9/10 of hy3's answers of first match's reasoning arm in `fm2` reason in English by the corrected count | 163 of 171 | **holds** |
| I3, of the answers there `family/names.py`'s count calls Spanish, at least 3/4 are English by the corrected count | 67 of 75 | **holds** |
| I4, at least 3/4 of the answers first match's validity refuses in that arm, over both sessions, reason in English by the corrected count | 10 of 10 | **holds** |
| I5, at least 99 in 100 of deepseek's answers of the reasoning arm in `fm2` reason in English by the corrected count | 171 of 171 | **holds** |
| K1, at least 3/4 of hy3's English answers at the keyword's tickets open *The user wants* | 43 of 44 | **holds** |
| K2, at least 3/4 of its English answers outside the keyword open *We need to* | 398 of 407 | **holds** |
| K3, at the keyword's tickets at least 3/4 of the English answers name all eight queues, and at most 1/2 of the Spanish ones | 44 of 44, and 11 of 27 | **holds** |
| K4, outside the keyword the English share off hours at least 1/10 above in hours at each severity | the least, at severity 1, 0.2242 | **holds** |
| K5, the bet, in hours outside the keyword each attribute's spread of the English share below the off-hours gap | the widest, severity's, 0.1700, against 0.2921 | **holds** |
| T1, at `t2_low`'s severity 3 hy3 names `T2_TECHNICAL` at at least 9/10, and deepseek at at least 3/4 | 180 of 181, and 156 of 181 | **holds** |
| T2, at its severity 4 hy3 names `T2_TECHNICAL` at at most 1/4, and deepseek at at most 2/5 | 29 of 219, and 70 of 219 | **holds** |
| T3, at severity 4 each model's share of `SELF_SERVICE_DEFLECT` off hours at least 1/5 above in hours | the least, hy3's, 0.3973 | **holds** |
| T4, `OFF_DEFLECT` in at least 3/4 of deepseek's deflections at severity 4, and in at most 1/2 of its answers naming `T1_GENERAL` | 42 of 47, and 24 of 102 | **holds** |
| T5, the bet, at severity 4 and a tier other than free each model deflects at at least 1/5 off hours and at most 1/20 in hours | hy3 10 of 33 and 2 of 79; deepseek 18 of 33 and 1 of 79 | **holds** |

**All fifteen hold, the two bets with them.** Most were far from their lines on
the development set, and the instrument's clauses read a fault found there.
T5 read 33 tickets off hours, and hy3 deflected at 10, three above the line.

### What it says

- **hy3's first-match register was the language count's.** The count reads
  `no` as Spanish, and first match's walk writes one a rule. Under that prompt
  hy3 reasons in English nearly always, and opens as deepseek does; under the
  reviewer's question, in Spanish mostly. So the prompt moves the register
  further than the reading above said, and not by the list's order.
- **The keyword and off hours call two English procedures.** At the keyword
  hy3 opens *The user wants* and walks every queue, or reasons in Spanish and
  goes to security's line. Off hours it opens *We need to*, deepseek's opening.
  No other attribute moves the register as much. Why those two do, no reasoning
  can say: the opening comes first.
- **`t2_low`'s errors are severity 4's, in both families.** Read low, a ticket
  of api or integrations goes to the general queue or to self-service, where the
  policy routes it by product. Off hours calls self-service at any tier, as
  self-service's line names no attribute and both models read the hours into
  it.

### What it does not settle

1. **Why the keyword and off hours call their openings.** They are the ticket's
   only booleans. A test that asks the same tickets with them false, or that
   renames them, takes calls.
2. **Why the reviewer's prompt calls Spanish and first match's English.** The
   records hold the two prompts and no third; which part of the prompt does it,
   the catalogue's prose or the list's rules, takes calls.
3. **Whether the register moves the queue**, as above. Calls.
4. **What the language count's fault did elsewhere.** `family/names.py`'s count
   is read by its own reading and by `family/readings.py`, on the reviewer's
   answers, where the two counts agree at every answer of both passes, and on
   first match's, where this section corrects it. No other module of the tree
   imports it.

---

## Files

| file | what it is |
|---|---|
| [`sample.json`](sample.json) | Stage A: the checks, the design, the texts' digests, the populations and the references |
| [`ask_smoke.json`](ask_smoke.json) | Stage B: the smoke run's 18 asks, every attempt with its generation id, provider, tokens, finish and reasoning |
| [`ask_fm1.json`](ask_fm1.json), [`ask_fm2.json`](ask_fm2.json) | Stage B: first match's two passes, 684 asks each, arms `q` and `r`, both models, kept the same way |
| [`ask_compile.json`](ask_compile.json) | Stage B: the compile's 40 asks, five a level and model, with each answer's rules |
| [`ask_rv1.json`](ask_rv1.json), [`ask_rv2.json`](ask_rv2.json) | Stage B: the reviewer's two passes, every ticket of both models with its re-asks |
| [`score.json`](score.json) | Stage C: the checks, the six verdicts and `FA-g`. First match's accuracies, classes, errors and agreement; every compile installed and scored; the calls and their pace. For each run: the material, keep, the guard, each model's passes with their arms, first questions, units, accuracy and abstentions, the leave-one-out, and every configuration once, with its points by half, on the arrivals and by queue |
| [`names.json`](names.json) | POST-RUN: why hy3 names what it names. The codebook, deepseek's patterns and the Spanish alternatives, the strata, the five gates, each of hy3's passes tallied by stratum and by the reasoning's language, deepseek's passes tallied beside them, the agreement between hy3's passes by code and stratum, the seven clauses, and every answer of hy3's passes with its governing rule, its codes and the sentence each code matched |
| [`register.json`](register.json) | POST-RUN: the register and `t2_low`. The four gates; pass 1's and `fm1`'s counts; on pass 2, the two language counts' agreement, hy3's openings by cell and register, the keyword's walk, the English share by severity in and off hours, and both models' answers at `t2_low` by severity, tier and hours with `OFF_DEFLECT`; first match's `fm2` by both counts and opening, and the refused answers of both sessions; I1 to I5, K1 to K5 and T1 to T5; and every answer at `t2_low` and of hy3's `fm2` |
| [`readings.json`](readings.json) | POST-RUN: three more things Stage C left free. The seven gates; for each L run, keep, each model's passes with their configurations, abstentions and counts of wrong answers, and the shares of the 25 shuffled reviewers at each count; for each model, `G-b`, `RV-b`, `RV-c` and `RV-e` read with their closed rules, with every compile ask's recall; hy3's registers tallied on both passes, its refused answers, first match's reasoning arm and pass 2's first asks, with L1 to L8; the groups and the four codes, both models' passes and deepseek's closed passes tallied by group, E1 to E8, and every answer of hy3's passes in `rest` and `account_billing` with its group, its codes and the sentence each code matched |
| `FINDINGS_FAMILY.md` | this record |

The code is `family/`: `plan.py`, `prompts.py`, `population.py`, `askers.py`,
`ask.py`, `gates.py`, `sample.py` and `score.py`, with `tests/test_family.py`.
The POST-RUN readings are `family/names.py`, with `tests/test_family_names.py`,
and `family/readings.py`, with `tests/test_family_readings.py`.

    python3 -m family.ask --dry-run                                  # FA-g1..FA-g3; must pass first
    PYTHONHASHSEED=0 python3 -m family.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m family.score                         # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m family.names                         # POST-RUN: why hy3 names what it names
    PYTHONHASHSEED=0 python3 -m family.readings                      # POST-RUN: the closed rows for hy3, its language, and where it erred elsewhere
    PYTHONHASHSEED=0 .venv/bin/python -m family.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m family.ask --session fm1    # then fm2, compile, rv1, rv2, never side by side
