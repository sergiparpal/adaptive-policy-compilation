# The loop from a base compiled once from the prose manual — findings

Record opened on December 12, 2026, under [`PLAN_HANDED.md`](../PLAN_HANDED.md).
Sergi signed §0 on 2026-12-12, before any figure below existed, in a commit of
its own: `ef367a4` on the branch of #370, which is `76cb129` on `main`.
- **The plan, its package, the signature, Stage A, the smoke runs and session,
  the nine runs and the at-once session** reached `main` in #370, merged by
  rebase on 2026-12-12 at Sergi's word, by auto-merge once CI was green.
- **Stage C, this record, the banner that closes the plan and the indexes**
  reached `main` in #371, merged by rebase on 2026-12-12 at Sergi's word, by
  auto-merge once CI was green. Its branch had been cut from `a22efc1`, #370's
  last commit on `main`.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead. The signature's commit is at 00:30 CET on 2026-12-12, which
is 23:30 UTC on 2026-12-11, and the date on Sergi's line is the date in CET.

Every record names in its `_env` the commit it was written from. Fifteen were
written on the branch of #370, and the rebase merge gave those commits new
hashes on `main`. Each pair has the same subject, the same tree and the same
`git patch-id --stable`. Stage C's record was written from `main` itself.

| record | written from | the same commit on `main` | code digest | `git_dirty`, `code_dirty` |
|---|---|---|---|---|
| [`sample.json`](sample.json) | `ef367a4`, the signature, on the branch of #370 | `76cb129` | `b3f6f464b42964c3` | true, false |
| [`loop_smoke_d.json`](loop_smoke_d.json) | `8bb4a37`, Stage A's commit, on the branch of #370 | `e257acd` | `b3f6f464b42964c3` | true, false |
| [`loop_smoke_c.json`](loop_smoke_c.json) | `8bb4a37`, Stage A's commit, on the branch of #370 | `e257acd` | `b3f6f464b42964c3` | true, false |
| [`loop_smoke_l.json`](loop_smoke_l.json) | `8bb4a37`, Stage A's commit, on the branch of #370 | `e257acd` | `b3f6f464b42964c3` | true, false |
| [`ask_smoke.json`](ask_smoke.json) | `8bb4a37`, Stage A's commit, on the branch of #370 | `e257acd` | `b3f6f464b42964c3` | true, false |
| [`loop_d_r1.json`](loop_d_r1.json) | `4228ba7`, the smoke session's commit, on the branch of #370 | `066c12b` | `b3f6f464b42964c3` | true, false |
| [`loop_c_r1.json`](loop_c_r1.json) | `13bafeb`, `d r1`'s commit, on the branch of #370 | `7159acd` | `b3f6f464b42964c3` | true, false |
| [`loop_l_r1.json`](loop_l_r1.json) | `afe311b`, `c r1`'s commit, on the branch of #370 | `b106ac6` | `b3f6f464b42964c3` | true, false |
| [`loop_d_r2.json`](loop_d_r2.json) | `c9e6145`, `l r1`'s commit, on the branch of #370 | `8e77636` | `b3f6f464b42964c3` | true, false |
| [`loop_c_r2.json`](loop_c_r2.json) | `15ed01d`, `d r2`'s commit, on the branch of #370 | `e180f21` | `b3f6f464b42964c3` | true, false |
| [`loop_l_r2.json`](loop_l_r2.json) | `d1d7725`, `c r2`'s commit, on the branch of #370 | `e9d453c` | `b3f6f464b42964c3` | true, false |
| [`loop_d_r3.json`](loop_d_r3.json) | `13e0016`, `l r2`'s commit, on the branch of #370 | `8c03a9d` | `b3f6f464b42964c3` | true, false |
| [`loop_c_r3.json`](loop_c_r3.json) | `e97a526`, `d r3`'s commit, on the branch of #370 | `d9fee0b` | `b3f6f464b42964c3` | true, false |
| [`loop_l_r3.json`](loop_l_r3.json) | `339283a`, `c r3`'s commit, on the branch of #370 | `0faa93c` | `b3f6f464b42964c3` | true, false |
| [`ask_at_once.json`](ask_at_once.json) | `0fbaaf8`, `l r3`'s commit, on the branch of #370 | `802459f` | `b3f6f464b42964c3` | true, false |
| [`score.json`](score.json) | `a22efc1`, #370's last commit, on `main` | itself | `b3f6f464b42964c3` | true, false |

**`code_dirty` is false in every record, and all sixteen carry one code
digest.** The digest reads the code's Python files, and none changed from the
package's commit through `a22efc1`. Rebuilt from git's trees, it is the same at
each of these commits, all on `main`, through the merge of #371:

- the package's commit, `f71aa84`: `b3f6f464b42964c3`
- the signature, `76cb129`: `b3f6f464b42964c3`
- #370's last commit, `a22efc1`: `b3f6f464b42964c3`
- Stage C's commit, `a0dde7a`, `65cc3bd` on the branch of #371: `b3f6f464b42964c3`
- the merge of #371, `1b19b39`: `b3f6f464b42964c3`

**`git_dirty` is true in every record, for files that are not the
repository's.** Empty placeholder files sat untracked in the repository's root
throughout, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as `CLAUDE.md`
says of Sergi's sandbox. No module reads them, and no commit staged one.

**This record owns every figure in it.**

**What it asked.** Every run started from one base, the seed: `PLAN_FAMILY.md`'s
compile of level 2's prose manual by the loop's own model, with reasoning off,
26 rules.
- **The gap.** The seed decides 133,440 of the space's 134,400 points. The 960
  it decides wrongly are `H14`'s business accounts at eight and nine prior
  tickets, which the policy sends to the account manager. The manual gives a
  business account to its account manager when it has opened *muchisimos*
  tickets in the last month, and the seed wrote ten or more (`R0014`).
- **The arms.** Three arms ran the loop under `PLAN_CHANNEL.md`'s channel at
  coverage 1/2, three runs each. They differ only in the first call at a
  reported error: `c` tells it nothing, `d` what the base decided and by which
  rule, and `l` the ticket's true queue.
- **The comparison.** Beside each `l` run, the model compiled the prose again at
  once, with that run's labels (`A_l`) and without (`A_0`).

**The three stages ran on 2026-12-11 and 2026-12-12. All six adjudicated rows
hold: `HD-a`, `HD-b`, `HD-d`, `HD-e` and `HD-f` not thinly, `HD-c` thinly.
`HD-g` is reported.** Every attempt was served by DeepInfra's fp8 endpoint and
ended `stop`. No call failed, none was refused for the rate, and none was asked
again.

- **Told the true queue at a reported error, the loop closed the whole gap in
  every run** (`HD-a` holds). Each `l` run did it with one rule of the account
  manager for business accounts at eight prior tickets or more, born at its
  first or second reported gap ticket.
- **Told what the base decided and by which rule, it closed the whole gap in
  every run too** (`HD-b` holds, the bet). Every first call of `d` at a gap
  ticket named the account manager and wrote the region whole, whichever rule
  the notice showed it.
- **Told nothing, it closed the whole gap in one run, 440 of its 960 points in
  another, and none in the third** (`HD-c` holds, thin). The median is 0.4583,
  and the run that closed it all, in place of the median, would put the row on
  the other side.
- **Seven of the nine runs ended harming nothing the seed had right** (`HD-d`
  holds). Two `c` runs ended harming 440 and 840 points, through one narrow
  rule of `T2_TECHNICAL` that their first call drew at the same ticket and that
  their round declared above the seed's rules of the account manager.
- **Patching beat compiling again** (`HD-e` holds). Each `l` run's final base
  decides the whole space. The prose compiled at once with the same run's
  labels decided 0.9333, 0.8865 and 0.8580 of it, each losing classes the seed
  had right.
- **Told nothing, the first call named the account manager at 5 of its 22
  drafts at the gap's reported tickets** (`HD-f` holds), 0.2273.
- **Stage B cost $0.0723 for 97 attempts**, $0.0534 of it the nine runs.

---

## Stage A — the checks, the design and the references

**What was run.** `PYTHONHASHSEED=0 python3 -m handed.sample`, on 2026-12-11,
from `ef367a4`, the signature, on the branch of #370. It wrote its record at
23:41, most of its time the suite's.
- **`HD-g1` to `HD-g3` passed, with the suite green, and `HD-g4` read the plan
  signed**: one signature line, and no blank one.
- **The design.** The three arms' fingerprints; §2.3's schedule, `d`, `c` and
  `l` in each repetition; and the draws, `PLAN_CHANNEL.md`'s three channel runs
  and its smoke stream, each named by its string seed and digest.
- **§0's figures came back as declared**, and none failed to come back.
- **The references.**
  - **The transcriber**, which drafts the hidden rule that governs the ticket
    and places it by the policy, closes the gap at its first reported gap
    ticket under every draws: one escalation and one birth a run, and the whole
    space. It routes 1,996, 1,998 and 2,000 arrivals right as they come.
  - **The copier**, which writes again the rule that decided, never closes it:
    5, 7 and 10 escalations, and the seed's 133,440 points.
  - **The gap by channel**, 240 points each, and the half reference, business
    accounts at nine or more, which closes 480 of the gap's points.
- **The record** is [`sample.json`](sample.json).

> **PROVENANCE, STAGE A: REPORTED, NOT ADJUDICATED.** Figures 1 to 5 were
> computed while drafting, on 2026-12-11, and seen before §0's lines were
> drawn. The transcriber's arrivals routed right, the gap by channel, and the
> copier's and the transcriber's runs under every draws were computed while the
> package was written, after the lines were drawn. The first of them corrected
> figure 2's text, by an addition to §0 dated before the signature. Zero API
> calls.

---

## Stage B — the runs and the at-once session

**Every call ran at `deepseek/deepseek-v4-flash`, at temperature 0, with
reasoning `{"effort": "high"}`.**
- **The budget.** 16,000 tokens a loop call, and 32,000 an at-once answer.
- **The pin.** Every call was pinned to DeepInfra's fp8 endpoint,
  `deepinfra/fp8`, with fallbacks off. There was no bridge.
- **The path.** Every loop call went under level 2's system prompt, the prose
  manual's, with v1c's placement round.
  - **The first call is blind.** It carries v2b's paragraph. Under `d` at a
    reported error the notice follows it, the queue the engine decided and the
    rule that decided; under `l` the report, the ticket's true queue.
  - **Then v1c's round**, in every arm.
- **The checks.** Every launch checked the signature, Stage A's record, the
  smoke records and the runs before it, the key, and `HD-g1` to `HD-g3`, before
  any call.

**How it was launched.** Under §2.5 Sergi chose that the agent launch the runs,
supervised.
- **The smoke** was launched by the agent, detached from its harness, after
  Stage A's commit, at 23:46 on 2026-12-11. Its four records were committed
  alone and read before the first run.
- **The supervisor**, detached from the agent's harness, was launched at 00:21
  on 2026-12-12. It ran the nine runs one at a time in §2.3's order, then the
  at-once session.
  - It committed each record alone, through the pre-commit hook, before the
    next run started.
  - No pull request was open, so it pushed nothing. The agent pushed the branch
    and opened #370 at Sergi's word, after Stage B.
  - It never passed the overwrite flag, never skipped the hook, and never
    merged.

### The smoke

Each arm ran over the smoke stream's first 33 cases, and the smoke session
asked one `A_0`, all on 2026-12-11 between 23:52 and 23:59.

| run | cases read | escalations | calls | born | space | repair | harm |
|---|---|---|---|---|---|---|---|
| smoke `d` | 33 | 1 ERROR | 2 | 1 | 134,400 | 960 | 0 |
| smoke `c` | 33 | 1 ERROR | 2 | 1 | 133,440 | 0 | 0 |
| smoke `l` | 33 | 1 ERROR | 2 | 1 | 134,160 | 960 | 240 |

- **Each smoke run met one reported error, at case 32**, at which its arm's
  text was sent, and a draft was born. Its placement round was answered.
- **The smoke session's `A_0` was valid** at its first try, in 40.22 seconds.
  No row or reading scores it.
- **The provider.** DeepInfra served all seven attempts, each reasoned and
  ended `stop`, and none was refused for the rate.
- **The bill**, read by generation id before the first run, was $0.0064.
- **The checks passed**, so the runs could start.

### The nine runs

| run | from its start to its record | how long | launches | escalations | calls | attempts | refused for the rate | billed |
|---|---|---|---|---|---|---|---|---|
| `d r1` | 12-12 00:26:28 – 12-12 00:27:45 | 1 min 17 s | 1 | 2 | 4 | 4 | 0 | $0.0029 |
| `c r1` | 12-12 00:38:16 – 12-12 00:41:05 | 2 min 49 s | 1 | 5 | 10 | 10 | 0 | $0.0064 |
| `l r1` | 12-12 00:51:36 – 12-12 00:52:32 | 0 min 56 s | 1 | 2 | 4 | 4 | 0 | $0.0021 |
| `d r2` | 12-12 01:02:54 – 12-12 01:04:28 | 1 min 34 s | 1 | 3 | 6 | 6 | 0 | $0.0038 |
| `c r2` | 12-12 01:14:52 – 12-12 01:20:20 | 5 min 28 s | 1 | 12 | 24 | 24 | 0 | $0.0142 |
| `l r2` | 12-12 01:30:51 – 12-12 01:31:18 | 0 min 27 s | 1 | 1 | 2 | 2 | 0 | $0.0012 |
| `d r3` | 12-12 01:41:44 – 12-12 01:42:11 | 0 min 27 s | 1 | 1 | 2 | 2 | 0 | $0.0013 |
| `c r3` | 12-12 01:52:33 – 12-12 01:58:52 | 6 min 19 s | 1 | 13 | 26 | 26 | 0 | $0.0175 |
| `l r3` | 12-12 02:09:22 – 12-12 02:10:57 | 1 min 35 s | 1 | 3 | 6 | 6 | 0 | $0.0039 |

- **A run's start is its record's `started_at`**, which the launch's checks
  precede by about five minutes, most of them the suite's.
- **Every run reached case 2,000 in one launch.** None stopped at the cap, none
  resumed, and none recorded a failed proposal or a failed call.
- **Every escalation sent a placement round**, so every run made two calls an
  escalation: 42 escalations and 84 calls in all.

| run | calls | attempts | reached DeepInfra | asked again | prompt tokens | completion tokens | reasoning tokens | median | max |
|---|---|---|---|---|---|---|---|---|---|
| smoke `d` | 2 | 2 | 2 | 0 | 5,311 | 8,229 | 7,758 | 3,879 | 5,300 |
| smoke `c` | 2 | 2 | 2 | 0 | 4,315 | 5,342 | 4,949 | 2,474.5 | 2,998 |
| smoke `l` | 2 | 2 | 2 | 0 | 5,207 | 5,732 | 5,307 | 2,653.5 | 2,918 |
| `d r1` | 4 | 4 | 4 | 0 | 10,535 | 13,839 | 13,029 | 3,120.5 | 4,511 |
| `c r1` | 10 | 10 | 10 | 0 | 23,285 | 30,287 | 28,191 | 2,807 | 6,545 |
| `l r1` | 4 | 4 | 4 | 0 | 10,397 | 9,403 | 8,738 | 2,092 | 3,060 |
| `d r2` | 6 | 6 | 6 | 0 | 14,808 | 17,477 | 15,933 | 2,755.5 | 3,681 |
| `c r2` | 24 | 24 | 24 | 0 | 56,992 | 65,119 | 60,338 | 2,240.5 | 4,899 |
| `l r2` | 2 | 2 | 2 | 0 | 5,198 | 5,302 | 4,827 | 2,413.5 | 3,459 |
| `d r3` | 2 | 2 | 2 | 0 | 5,300 | 5,786 | 5,353 | 2,676.5 | 2,989 |
| `c r3` | 26 | 26 | 26 | 0 | 62,733 | 81,805 | 76,728 | 2,700 | 6,598 |
| `l r3` | 6 | 6 | 6 | 0 | 15,236 | 17,860 | 16,697 | 2,851.5 | 4,278 |
| the nine runs | 84 | 84 | 84 | 0 | 204,484 | 246,878 | 229,834 | | |

**Every loop call reasoned**, the fewest at 134 reasoning tokens, smoke runs included. No stage codes the reasoning, and the records keep it whole.

**The pace, by run and by round**, in seconds, from the records:

| run | first calls | median, s | placement rounds | median, s | minutes in all |
|---|---|---|---|---|---|
| `d r1` | 2 | 16.1 | 2 | 22.7 | 1.3 |
| `c r1` | 5 | 20.8 | 5 | 6.9 | 2.8 |
| `l r1` | 2 | 13.9 | 2 | 14.2 | 0.9 |
| `d r2` | 3 | 19.5 | 3 | 12.4 | 1.6 |
| `c r2` | 12 | 13.2 | 12 | 10.0 | 5.5 |
| `l r2` | 1 | 9.3 | 1 | 18.0 | 0.5 |
| `d r3` | 1 | 15.5 | 1 | 11.6 | 0.5 |
| `c r3` | 13 | 13.9 | 13 | 9.6 | 6.3 |
| `l r3` | 3 | 14.7 | 3 | 20.1 | 1.6 |
| the nine | 42 | 15.0 | 42 | 11.2 | 20.9 |

### The at-once session

The supervisor launched it after the ninth run, at 02:16. It asked the six
answers one at a time, the first kept at 02:22 and the last at 02:26. Each
`A_l(k)` compiled the prose with the true queues of `l r{k}`'s reported errors,
and each `A_0(k)` the prose alone.

| session | ask | labels | tries | valid | seconds | prompt tokens | completion tokens | reasoning tokens | billed |
|---|---|---|---|---|---|---|---|---|---|
| smoke | `A_0(1)` | 0 | 1 | true | 40.22 | 1,500 | 10,491 | 8,416 | $0.0020 |
| at once | `A_l(1)` | 2 | 1 | true | 56.33 | 1,692 | 11,948 | 10,278 | $0.0023 |
| at once | `A_0(1)` | 0 | 1 | true | 51.95 | 1,500 | 11,688 | 9,458 | $0.0022 |
| at once | `A_l(2)` | 1 | 1 | true | 52.28 | 1,614 | 11,977 | 10,019 | $0.0022 |
| at once | `A_0(2)` | 0 | 1 | true | 50.66 | 1,500 | 11,617 | 9,470 | $0.0021 |
| at once | `A_l(3)` | 1 | 1 | true | 41.04 | 1,614 | 9,781 | 7,622 | $0.0018 |
| at once | `A_0(3)` | 0 | 1 | true | 44.35 | 1,500 | 10,337 | 8,361 | $0.0019 |

Every answer was valid at its first try, every attempt was served by DeepInfra
and ended `stop`, and none was refused for the rate.

### The bill

Read from OpenRouter by the generation id each attempt's `call_attempts` keeps,
with the key in the environment, and kept outside git:

- **In all**: $0.0723 for 97 attempts billed, of 97 the records keep.
- **By stage**: the smoke $0.0064 (7 attempts), the nine runs $0.0534 (84), the at-once session $0.0126 (6).
- **By arm**, the runs: `d` $0.0080, `c` $0.0381, `l` $0.0072.
- **Who billed**: DeepInfra 97.
- **When**: the first attempt billed at 2026-12-11 23:52:18, the last at 2026-12-12 02:25:28.

- **§1 bounded nine runs of at most ten escalations each** at about fifteen
  cents and four hours, at figure 5's rates. The nine runs cost $0.0534, and
  their calls took 20.9 minutes. From `d r1`'s start to `l r3`'s record they
  span 1 h 44 min, with the supervisor's commits between them.
- **Most runs escalated far less than ten times.** The `d` and `l` runs met 1
  to 3 escalations, and the `c` runs 5, 12 and 13. The `c` runs cost $0.0381 of
  the nine's $0.0534.
- **Births opened escalations, as §1 said they can.** They opened two
  conflicts in `d r2` and two in `l r3`. In `c r2` they opened four reported
  errors at tickets the seed had decided right, and a conflict; in `c r3`,
  three such errors.

**What was seen before Stage C, declared here.**
- **The console** printed counts and hours, and no queue. A count of the eight
  queues' names over every log of the smoke, the supervisor, the nine runs and
  the at-once session finds none. The agent watched the smoke's checks and the
  supervisor's log as they came.
  - **The smoke checks** said that each smoke run met one reported error, at
    which its arm's text was sent and a draft was born, and that its round was
    answered; and that the smoke session's answer was valid.
- **The supervisor's commit messages** gave each record's span, launches,
  providers, finish reasons, refusals for the rate and `_env`, and no count of
  calls.
- **What else the agent read** before Stage C was the bills by generation id,
  and, from the records, each run's calls, attempts, seconds and providers, to
  build the tables above.
  - **A run's calls say how often it escalated**, two an escalation here, and so
    how soon its gap stopped meeting reported tickets. The `d` and `l` runs made
    2 to 6 calls, and the `c` runs 10, 24 and 26.
  - That was seen before Stage C, as §0 allowed a run's calls to be shown, and it
    bears on `HD-a` to `HD-c`.
- **No draft, queue, birth, base, `space`, `repair` or `harm`** was read before
  Stage C.

---

## Stage C — the six adjudications

**What was run.** `PYTHONHASHSEED=0 python3 -m handed.score`, on 2026-12-12,
from `a22efc1`, after #370 had merged, on the branch of #371. It ran
detached from the agent's harness.
- **It started at 08:15 and wrote its record at 08:21.** `HD-g1` to `HD-g3`
  passed, the suite green in 313.1 seconds, and `HD-g4` read the plan signed.
  `HD-g3` gave back, through this plan's loop and over 2,905 calls, the nine
  closed runs the arms stand on: `PLAN_PLACEMENT.md`'s v1c runs under `c`,
  `PLAN_REPORTED.md`'s v1r runs under `d` and `PLAN_CORRECTIONS.md`'s L runs
  under `l`.
- **It rebuilt every final base from its record**, birth by birth, and held it
  to the record's rules and edge log before scoring it.
- **The record** is [`score.json`](score.json), committed alone as `65cc3bd` on
  the branch of #371. On `main` that commit is `a0dde7a`, with the same
  subject, tree and `git patch-id --stable`. Zero API calls.

**Each statistic is an exact fraction of counts, compared with its line
exactly.** The record keeps each as its fraction and its decimal.

| row | claim | statistic | value | band | verdict |
|---|---|---|---|---|---|
| **HD-a** | told the true queue, the loop closes at least half the gap | the median over `l`'s runs of `repair(B)` | **1.0000**; by run 1.0000, 1.0000, 1.0000 | ≥ 1/2 | holds |
| **HD-b** | told what the base decided and by which rule, the loop closes at least half the gap; the bet | the median over `d`'s runs of `repair(B)` | **1.0000**; by run 1.0000, 1.0000, 1.0000 | ≥ 1/2 | holds |
| **HD-c** | told nothing, the loop leaves more than half the gap open | the median over `c`'s runs of `repair(B)` | **0.4583**, 11/24; by run 1.0000, 0.4583, 0.0000 | < 1/2 | holds, thin |
| **HD-d** | whatever it is told, the loop keeps what it was handed, but a thousandth of the space, in most runs | of the nine runs, those whose `harm(B)` is at most 134.4 points | **7** of 9; above it `c r2` 440, `c r3` 840 points | ≥ 5 | holds |
| **HD-e** | told the true queue, patching beats compiling again | the median over `l`'s runs of `space(B)`, less that of `space(A_l)` | **0.1135**, 109/960: `B` 1.0000, 1.0000, 1.0000; `A_l` 0.9333, 0.8865, 0.8580 | ≥ 0 | holds |
| **HD-f** | told nothing, the first call names the account manager at fewer than half of the gap's reported tickets | `am_c`, over `c`'s runs pooled | **0.2273**, 5 of 22 drafts; by run 2 of 5, 1 of 7, 2 of 10 | < 1/2 | holds |

`HD-g` is reported, and everything below that is not in the table is its.

**One adjudicated row is thin.**
- **`HD-c`**: the median over `c`'s runs is `c r2`'s 11/24, under the line. `c r1`
  closed the whole gap, and its 1 in place of the median would put the row on
  the other side. `c r3`'s 0 would not.
- **`HD-a` and `HD-b`** have every run at 1. **`HD-d`** counts seven runs, and
  §0 labels it thin only at a count of exactly five or four. **`HD-e`**'s `B`
  is 1 in every run and its `A_l` under 1 in every run, so no run in place of
  either median puts the difference below zero. **`HD-f`**, leaving out any one `c` run,
  is 3 of 17, 4 of 15 or 3 of 12, each under a half.

**The drafter expected every row to hold but `HD-c`, which it expected
refuted, with little confidence.** `HD-b` was its bet.
- **Five came out as expected**: `HD-a`, `HD-b`, `HD-d`, `HD-e` and `HD-f` hold,
  none thinly.
- **`HD-c` holds, thinly, where the drafter expected it refuted.** It expected
  repetition to be enough: a modest share of drafts naming the account manager,
  over the five, seven and ten reported gap tickets of figure 2, would close
  half the gap in most runs. The share was modest, 5 of 22, and it closed the
  gap in one run.
  - **In `c r3`** two of the five drafts were the region whole, and the round
    refused both (*What the round refused*, below).
  - **In `c r2`** the one whole draft, at nine, was born at its sixth reported
    gap ticket. It left 40 of the gap's points to a rule a conflict had made.
- **`HD-b` held, and mostly not by the account the drafter gave.** §0 expected
  nests in the rule the notice names, summing past half over the reported
  tickets, the default's nest being the region whole.
  - **One of `d`'s four drafts was that nest.** At case 288 the notice named the
    default, `R0024`, and the draft was the region whole inside it.
  - **The other three crossed the rule the notice named.** Each was the region
    whole, beside `R0017` at cases 307 and 32 and `R0016` at case 487.
- **`HD-a`'s account said where the gap would close, and was right under the
  first and third draws.** Under the first the first gap ticket, at nine, drew
  the region whole at nine, and the round refused it; case 487, at eight,
  closed the gap. Under the third the first ticket was at eight. Under the
  second the first ticket, case 288, was at nine, and the draft was the region
  whole at eight, so case 889 never escalated.
- **`HD-d` held, and its account only in part.** §0 expected the seed's own
  rule to guard the whole drafts, and it did: no whole draft kept a side
  against the policy. Every such side was over a rule `R0014` loses to, and
  `R0014` lies inside every whole draft, so the engine refused it. The guard
  had a cost. In `d r2` and `l r3` the refusals left 240 points the seed had
  right in conflict until a later birth took them back, and in `c r2` it
  refused a whole draft's right side over the harmful rule.
  - **What failed was the sides.** §0 had said no seed rule guards a nest, and
    expected the births' sides to follow the prose's numbered order. Five
    births kept sides against the policy (*Sides against the policy*, below).
    The harm that lasted came from two of them: one rule of `T2_TECHNICAL`
    nested in the rule that decided, drawn in two runs and declared above the
    seed's rules of the account manager.
- **The drafter had read the hidden policy**, as §0 declared, so its
  expectations for `HD-a`, `HD-d` and `HD-e` were a reading of the truth in
  part. Its bet was `HD-b`.

That is a fact about this plan, and the scoreboard counts it.

### What the verdicts say

- **A base compiled once from the prose manual, with one gap, is repaired by
  the loop when a reported error comes with what the base decided** (`HD-b`
  holds, the bet). The notice is the part of the label a deployment can give:
  the queue the engine chose, the rule that chose it, and that the reviewer
  called it wrong. With it the loop's first call wrote the governing region
  whole at every gap ticket it met, as it did when told the true queue (`HD-a`
  holds).
  - **It took one or two births a run.** The `d` and `l` runs ended at the
    transcriber's arrivals, 1,996, 1,998 and 2,000 routed right as they came,
    against the seed's 1,984.

  **[NOTE 2026-12-17] Told the right queue, that repair takes no model.**
  [`PLAN_EDIT.md`](../PLAN_EDIT.md) ran an edit with no model from this seed,
  under these three draws. Told the right queue, as arm `l` was, it closed the
  gap whole in all three. Told only that a decision was wrong, it ended far
  below the seed in two. So what arm `d`'s model had to supply is the right
  queue, which its notice leaves out. On policies the edit had never met, it
  closed less than half of what six damages leave, and by that plan's terms this
  gap was an easy one. No verdict here moves, and
  [`FINDINGS_EDIT.md`](../results_edit/FINDINGS_EDIT.md) owns the figures.
- **Told nothing, the loop's first call reads the vague word as the compile
  did, most of the time** (`HD-f` holds). At the gap's tickets 15 of its 22
  drafts were a rule of `T2_TECHNICAL` or `T1_GENERAL` nested in the rule that
  had decided. In every run it wrote the account manager's region whole at
  least once, and whether that sufficed was the draw's and the round's (`HD-c`
  holds, thin).
- **The loop kept what the seed had right, except where a blind first call
  drew a narrow rule that its round declared above the seed's** (`HD-d` holds).
  Every harm that outlived a run came from one draft, drawn at the same ticket
  in two runs from the same prompt.
- **Patching kept the seed, and compiling again did not** (`HD-e` holds). The
  at-once answers read the vague word from their labels as the loop did, and
  each lost other classes the seed decides right.
- **What the rows do not say is in §13 of the plan**, restated at the end of this
  record.

---

## The readings of `HD-g`

### Each run, on every surface

`space(B)` is the final base's points right of the 134,400, `repair(B)` its
points right of the gap's 960, at 8 and at 9 prior tickets, and `harm(B)` its
points wrong of the 133,440 the seed had right.

| run | `space(B)` | share | `repair(B)` | at 8 | at 9 | `harm(B)` | arrivals right as they came | escalations | calls | born |
|---|---|---|---|---|---|---|---|---|---|---|
| `c r1` | 134,400 | 1.0000 | 960 | 480 | 480 | 0 | 1,986 | 5 ERROR | 10 | 3 |
| `c r2` | 133,440 | 0.9929 | 440 | 0 | 440 | 440 | 1,985 | 1 CONFLICT, 11 ERROR | 24 | 8 |
| `c r3` | 132,600 | 0.9866 | 0 | 0 | 0 | 840 | 1,983 | 13 ERROR | 26 | 8 |
| `d r1` | 134,400 | 1.0000 | 960 | 480 | 480 | 0 | 1,996 | 2 ERROR | 4 | 2 |
| `d r2` | 134,400 | 1.0000 | 960 | 480 | 480 | 0 | 1,998 | 2 CONFLICT, 1 ERROR | 6 | 2 |
| `d r3` | 134,400 | 1.0000 | 960 | 480 | 480 | 0 | 2,000 | 1 ERROR | 2 | 1 |
| `l r1` | 134,400 | 1.0000 | 960 | 480 | 480 | 0 | 1,996 | 2 ERROR | 4 | 1 |
| `l r2` | 134,400 | 1.0000 | 960 | 480 | 480 | 0 | 1,998 | 1 ERROR | 2 | 1 |
| `l r3` | 134,400 | 1.0000 | 960 | 480 | 480 | 0 | 2,000 | 2 CONFLICT, 1 ERROR | 6 | 2 |

- **The `d` and `l` runs end where the transcriber does.** Each decides the
  whole space and every arrival, and routed as many arrivals right as they came
  as the transcriber under its draws. They met one or two more escalations than
  it did, in four runs of six.
- **`c r1` ends there too**, by another road: its gap stayed open until its
  fifth and last reported gap ticket, so it routed 1,986 right as they came.
- **`c r2` ends level with the seed and the copier**, at 133,440: it repaired
  440 and harmed 440. **`c r3` ends below them**, at 132,600: it repaired
  nothing and harmed 840.

| run | escalations | its transcriber's | born | its transcriber's | `space(B)` | the copier's | arrivals right | its transcriber's | the seed's |
|---|---|---|---|---|---|---|---|---|---|
| `c r1` | 5 | 1 | 3 | 1 | 134,400 | 133,440 | 1,986 | 1,996 | 1,984 |
| `c r2` | 12 | 1 | 8 | 1 | 133,440 | 133,440 | 1,985 | 1,998 | 1,984 |
| `c r3` | 13 | 1 | 8 | 1 | 132,600 | 133,440 | 1,983 | 2,000 | 1,984 |
| `d r1` | 2 | 1 | 2 | 1 | 134,400 | 133,440 | 1,996 | 1,996 | 1,984 |
| `d r2` | 3 | 1 | 2 | 1 | 134,400 | 133,440 | 1,998 | 1,998 | 1,984 |
| `d r3` | 1 | 1 | 1 | 1 | 134,400 | 133,440 | 2,000 | 2,000 | 1,984 |
| `l r1` | 2 | 1 | 1 | 1 | 134,400 | 133,440 | 1,996 | 1,996 | 1,984 |
| `l r2` | 1 | 1 | 1 | 1 | 134,400 | 133,440 | 1,998 | 1,998 | 1,984 |
| `l r3` | 3 | 1 | 2 | 1 | 134,400 | 133,440 | 2,000 | 2,000 | 1,984 |

**On the keyword half every run decides every point.** What `c r2` and `c r3`
lost lies outside it, all of it `ACCOUNT_MANAGER`'s.

| run | the space | the keyword half | outside it | the arrivals | `ACCOUNT_MANAGER` over the space | over the arrivals |
|---|---|---|---|---|---|---|
| `c r1` | 1.0000 | 1.0000 | 1.0000 | 2,000 of 2,000 | 16,440 of 16,440 | 109 of 109 |
| `c r2` | 0.9929 | 1.0000 | 0.9857 | 1,990 of 2,000 | 15,480 of 16,440 | 99 of 109 |
| `c r3` | 0.9866 | 1.0000 | 0.9732 | 1,979 of 2,000 | 14,640 of 16,440 | 88 of 109 |
| `d r1` | 1.0000 | 1.0000 | 1.0000 | 2,000 of 2,000 | 16,440 of 16,440 | 109 of 109 |
| `d r2` | 1.0000 | 1.0000 | 1.0000 | 2,000 of 2,000 | 16,440 of 16,440 | 109 of 109 |
| `d r3` | 1.0000 | 1.0000 | 1.0000 | 2,000 of 2,000 | 16,440 of 16,440 | 109 of 109 |
| `l r1` | 1.0000 | 1.0000 | 1.0000 | 2,000 of 2,000 | 16,440 of 16,440 | 109 of 109 |
| `l r2` | 1.0000 | 1.0000 | 1.0000 | 2,000 of 2,000 | 16,440 of 16,440 | 109 of 109 |
| `l r3` | 1.0000 | 1.0000 | 1.0000 | 2,000 of 2,000 | 16,440 of 16,440 | 109 of 109 |

- **Every other queue's recall is whole in every run, over the space and over
  the arrivals.** `ONCALL_ESCALATION`, the rarest, is 6,300 of 6,300 points and
  7 of 7 arrivals in every run.
- **No final base leaves a conflict or an impasse at any arrival.**

### The first calls at the gap's tickets

The sixteen arrivals the seed decides wrongly are all business accounts at
eight or nine prior tickets. Fifteen were reported in some run; case 96 never
was.

| ticket | customer_tier | prior_tickets_30d | product | severity | channel | reported in |
|---|---|---|---|---|---|---|
| 32 | business | 8 | mobile | 2 | email | smoke `d`, smoke `c`, smoke `l`, `c r3`, `d r3`, `l r3` |
| 96 | business | 9 | api | 4 | portal | none |
| 288 | business | 9 | dashboard | 4 | portal | `c r2`, `d r2`, `l r2` |
| 290 | business | 9 | api | 4 | email | `c r2`, `c r3` |
| 307 | business | 9 | dashboard | 2 | portal | `c r1`, `c r2`, `c r3`, `d r1`, `l r1` |
| 487 | business | 8 | api | 3 | chat | `c r1`, `d r1`, `l r1` |
| 882 | business | 9 | api | 3 | email | `c r2`, `c r3` |
| 889 | business | 8 | dashboard | 4 | portal | `c r2` |
| 903 | business | 9 | mobile | 3 | email | `c r3` |
| 1220 | business | 9 | dashboard | 4 | portal | `c r1`, `c r3` |
| 1290 | business | 9 | api | 4 | portal | `c r3` |
| 1710 | business | 9 | integrations | 3 | portal | `c r3` |
| 1798 | business | 9 | mobile | 4 | email | `c r2` |
| 1812 | business | 9 | dashboard | 2 | phone | `c r1`, `c r2` |
| 1827 | business | 8 | integrations | 4 | chat | `c r3` |
| 1955 | business | 8 | dashboard | 3 | email | `c r1`, `c r2`, `c r3` |

Every first-call draft at an ERROR escalation at a gap ticket, by run. *Decided
by* is the rule that decided the ticket when it escalated, and the breadth is
the draft against `H14`'s region.

| run | ticket | decided by | the draft's queue | against `H14`'s region | verdict | born |
|---|---|---|---|---|---|---|
| `c r1` | 307 | `R0017` | `T2_TECHNICAL` | nested in the rule that decided | refused, sides missing | — |
| `c r1` | 487 | `R0016` | `T2_TECHNICAL` | nested in the rule that decided | born | `R0027` |
| `c r1` | 1220 | `R0024` | `T1_GENERAL` | nested in the rule that decided | born | `R0028` |
| `c r1` | 1812 | `R0017` | `ACCOUNT_MANAGER` | nested in the rule that decided | refused, sides missing | — |
| `c r1` | 1955 | `R0024` | `ACCOUNT_MANAGER` | whole at 8 | born | `R0029` |
| `c r2` | 288 | `R0024` | `T1_GENERAL` | nested in the rule that decided | born | `R0027` |
| `c r2` | 290 | `R0016` | `T2_TECHNICAL` | nested in the rule that decided | born | `R0028` |
| `c r2` | 307 | `R0017` | `T2_TECHNICAL` | nested in the rule that decided | born | `R0029` |
| `c r2` | 882 | `R0028` | `T2_TECHNICAL` | nested in the rule that decided | born | `R0031` |
| `c r2` | 889 | `R0027` | `T1_GENERAL` | other | refused, sides missing | — |
| `c r2` | 1798 | `R0024` | `ACCOUNT_MANAGER` | whole at 9 | born | `R0032` |
| `c r2` | 1955 | `R0024` | `T1_GENERAL` | nested in the rule that decided | born | `R0034` |
| `c r3` | 32 | `R0017` | `ACCOUNT_MANAGER` | whole at 8 | refused, sides missing | — |
| `c r3` | 290 | `R0016` | `T2_TECHNICAL` | nested in the rule that decided | born | `R0027` |
| `c r3` | 307 | `R0017` | `T2_TECHNICAL` | nested in the rule that decided | born | `R0028` |
| `c r3` | 882 | `R0027` | `T2_TECHNICAL` | nested in the rule that decided | born | `R0029` |
| `c r3` | 903 | `R0024` | `T1_GENERAL` | nested in the rule that decided | born | `R0030` |
| `c r3` | 1220 | `R0024` | `T1_GENERAL` | nested in the rule that decided | refused, sides missing | — |
| `c r3` | 1290 | `R0027` | `T2_TECHNICAL` | other | born | `R0031` |
| `c r3` | 1710 | `R0031` | `ACCOUNT_MANAGER` | whole at 9 | refused, sides missing | — |
| `c r3` | 1827 | `R0031` | `T2_TECHNICAL` | nested in the rule that decided | born | `R0033` |
| `c r3` | 1955 | `R0024` | `T1_GENERAL` | nested in the rule that decided | born | `R0034` |
| `d r1` | 307 | `R0017` | `ACCOUNT_MANAGER` | whole at 9 | born | `R0027` |
| `d r1` | 487 | `R0016` | `ACCOUNT_MANAGER` | whole at 8 | born | `R0028` |
| `d r2` | 288 | `R0024` | `ACCOUNT_MANAGER` | whole at 8 | born | `R0027` |
| `d r3` | 32 | `R0017` | `ACCOUNT_MANAGER` | whole at 8 | born | `R0027` |
| `l r1` | 307 | `R0017` | `ACCOUNT_MANAGER` | whole at 9 | refused, sides missing | — |
| `l r1` | 487 | `R0016` | `ACCOUNT_MANAGER` | whole at 8 | born | `R0027` |
| `l r2` | 288 | `R0024` | `ACCOUNT_MANAGER` | whole at 8 | born | `R0027` |
| `l r3` | 32 | `R0017` | `ACCOUNT_MANAGER` | whole at 8 | born | `R0027` |

| arm | first-call drafts at gap tickets that name a queue | naming `ACCOUNT_MANAGER` | share |
|---|---|---|---|
| `c` | 22 | 5 | 0.2273 |
| `d` | 4 | 4 | 1.0000 |
| `l` | 4 | 4 | 1.0000 |

**By queue and breadth**, over each arm's runs:

| arm | `AM`, nested in the rule that decided | `AM`, whole at 8 | `AM`, whole at 9 | `T1`, nested in the rule that decided | `T1`, other | `T2`, nested in the rule that decided | `T2`, other | in all |
|---|---|---|---|---|---|---|---|---|
| `c` | 1 | 2 | 2 | 6 | 1 | 9 | 1 | 22 |
| `d` | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 4 |
| `l` | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 4 |

- **Every first call of `d` and `l` at a gap ticket named the account manager
  and wrote the region whole**: at eight three times in each arm, at nine once.
  At case 288, a ticket at nine, both arms wrote it at eight.
- **Of `c`'s 22 drafts, 5 named the account manager**: four the region whole,
  two at eight and two at nine, and one nested in `R0017`. The other 17 named
  `T2_TECHNICAL` or `T1_GENERAL`, 15 of them nested in the rule that had
  decided.
- **A blind first call is a function of its ticket alone.** `HD-g2`'s check
  builds it from the ticket and the fixed texts, so every `c` run that met a
  ticket sent it the same messages. Where more than one did, they drew:

- ticket 32: smoke `c`: T2 nested in the rule that decided, born; `c r3`: AM whole at 8, refused, sides missing
- ticket 290: `c r2`: T2 nested in the rule that decided, born; `c r3`: T2 nested in the rule that decided, born
- ticket 307: `c r1`: T2 nested in the rule that decided, refused, sides missing; `c r2`: T2 nested in the rule that decided, born; `c r3`: T2 nested in the rule that decided, born
- ticket 882: `c r2`: T2 nested in the rule that decided, born; `c r3`: T2 nested in the rule that decided, born
- ticket 1220: `c r1`: T1 nested in the rule that decided, born; `c r3`: T1 nested in the rule that decided, refused, sides missing
- ticket 1955: `c r1`: AM whole at 8, born; `c r2`: T1 nested in the rule that decided, born; `c r3`: T1 nested in the rule that decided, born

- **At case 307, the same prompt drew a rule that harmed in two runs of
  three.** `c r2` and `c r3` both wrote `T2_TECHNICAL` for the dashboard at
  severity 2. `c r1` wrote `R0017`'s region again, and its round refused it.
  Its note, in Spanish, says that nine prior tickets are not *muchísimos* for a
  business customer, so the line on at-risk accounts does not apply.
- **At case 1955, the same prompt closed the gap in one run of three.** `c r1`
  wrote the account manager for business accounts at eight or more. Its note
  calls eight a reasonable threshold for the account manager. `c r2` and `c r3`
  wrote `T1_GENERAL` nested in the default.

**Each run's first reported gap ticket, and what followed it:**

| run | first reported gap ticket | verdict | its draft | born | escalations after it |
|---|---|---|---|---|---|
| `c r1` | 307 | refused, sides missing | nested in the rule that decided | — | 4 |
| `c r2` | 288 | born | nested in the rule that decided | `R0027` | 11 |
| `c r3` | 32 | refused, sides missing | whole at 8 | — | 12 |
| `d r1` | 307 | born | whole at 9 | `R0027` | 1 |
| `d r2` | 288 | born | whole at 8 | `R0027` | 2 |
| `d r3` | 32 | born | whole at 8 | `R0027` | 0 |
| `l r1` | 307 | refused, sides missing | whole at 9 | — | 1 |
| `l r2` | 288 | born | whole at 8 | `R0027` | 0 |
| `l r3` | 32 | born | whole at 8 | `R0027` | 2 |

### Every birth

`repaired` and `harmed` are the gap's points and the seed's kept points that
the birth turned right and wrong, and `restored` the kept points it turned back.
A side refused is a declared edge the engine refused for closing a cycle.

| run | case | cause | rule | queue | points | copy of | repaired | unrepaired | harmed | restored | sides refused |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `c r1` | 487 | ERROR | `R0027` | T2 | 26,880 | — | 0 | 0 | 0 | 0 | — |
| `c r1` | 1220 | ERROR | `R0028` | T1 | 720 | — | 0 | 0 | 0 | 0 | — |
| `c r1` | 1955 | ERROR | `R0029` | AM | 20,800 | — | 960 | 0 | 0 | 0 | — |
| `c r2` | 288 | ERROR | `R0027` | T1 | 200 | — | 0 | 0 | 0 | 0 | — |
| `c r2` | 290 | ERROR | `R0028` | T2 | 13,440 | — | 0 | 0 | 0 | 0 | — |
| `c r2` | 307 | ERROR | `R0029` | T2 | 6,720 | — | 0 | 0 | 1,080 | 0 | — |
| `c r2` | 816 | ERROR | `R0030` | AM | 25,600 | `R0013` | 0 | 0 | 0 | 640 | — |
| `c r2` | 882 | ERROR | `R0031` | T2 | 3,360 | — | 0 | 0 | 0 | 0 | — |
| `c r2` | 1798 | ERROR | `R0032` | AM | 19,200 | — | 440 | 0 | 0 | 0 | `R0032>R0029` |
| `c r2` | 1812 | CONFLICT | `R0033` | T2 | 1,680 | — | 0 | 0 | 0 | 0 | — |
| `c r2` | 1955 | ERROR | `R0034` | T1 | 1,600 | — | 0 | 0 | 0 | 0 | — |
| `c r3` | 290 | ERROR | `R0027` | T2 | 13,440 | — | 0 | 0 | 0 | 0 | — |
| `c r3` | 307 | ERROR | `R0028` | T2 | 6,720 | — | 0 | 0 | 1,080 | 0 | — |
| `c r3` | 882 | ERROR | `R0029` | T2 | 13,440 | `R0027` | 0 | 0 | 0 | 0 | — |
| `c r3` | 903 | ERROR | `R0030` | T1 | 3,360 | — | 0 | 0 | 0 | 0 | — |
| `c r3` | 1290 | ERROR | `R0031` | T2 | 26,880 | — | 0 | 0 | 0 | 0 | — |
| `c r3` | 1715 | ERROR | `R0032` | AM | 9,600 | — | 0 | 0 | 0 | 240 | — |
| `c r3` | 1827 | ERROR | `R0033` | T2 | 26,880 | `R0031` | 0 | 0 | 0 | 0 | — |
| `c r3` | 1955 | ERROR | `R0034` | T1 | 1,760 | — | 0 | 0 | 0 | 0 | — |
| `d r1` | 307 | ERROR | `R0027` | AM | 19,200 | — | 480 | 0 | 0 | 0 | — |
| `d r1` | 487 | ERROR | `R0028` | AM | 20,800 | — | 480 | 0 | 0 | 0 | `R0028>R0008`, `R0028>R0012` |
| `d r2` | 288 | ERROR | `R0027` | AM | 20,800 | — | 960 | 0 | 240 | 0 | `R0027>R0010`, `R0027>R0011`, `R0027>R0012` |
| `d r2` | 432 | CONFLICT | `R0028` | billing | 5,120 | — | 0 | 0 | 0 | 240 | — |
| `d r3` | 32 | ERROR | `R0027` | AM | 20,800 | — | 960 | 0 | 0 | 0 | — |
| `l r1` | 487 | ERROR | `R0027` | AM | 20,800 | — | 960 | 0 | 0 | 0 | — |
| `l r2` | 288 | ERROR | `R0027` | AM | 20,800 | — | 960 | 0 | 0 | 0 | — |
| `l r3` | 32 | ERROR | `R0027` | AM | 20,800 | — | 960 | 0 | 240 | 0 | `R0027>R0011`, `R0027>R0010`, `R0027>R0012` |
| `l r3` | 235 | CONFLICT | `R0028` | billing | 15,360 | — | 0 | 0 | 0 | 240 | — |

**Every birth that lost kept points**, with the installed wins whose shared
region held them, as the record keeps them. A point can lie in several.

| run | birth | case | queue | kept points it turned wrong | inside the shared region of its installed win over | inside none |
|---|---|---|---|---|---|---|
| `c r2` | `R0029` | 307 | `T2_TECHNICAL` | 1,080 | `R0013` 640, `R0025` 640, `R0014` 440, `R0024` 440, `R0019` 55 | 0 |
| `c r3` | `R0028` | 307 | `T2_TECHNICAL` | 1,080 | `R0013` 640, `R0025` 640, `R0014` 440, `R0024` 440, `R0019` 55 | 0 |
| `d r2` | `R0027` | 288 | `ACCOUNT_MANAGER` | 240 | `R0019` 30 | 210 |
| `l r3` | `R0027` | 32 | `ACCOUNT_MANAGER` | 240 | `R0019` 30 | 210 |

- **The harm that lasted is one draft's.** In `c r2` and `c r3` the first call
  at case 307 drew `T2_TECHNICAL` for the dashboard at severity 2, and the round
  declared it above `R0013` and `R0014`, the seed's rules of the account
  manager, against the policy. It took 1,080 points of theirs.
  - **In `c r2`** a copy of `R0013`, born at a reported error the harm made,
    took 640 back. The whole draft at nine, `R0032`, declared itself above the
    harmful rule, and the engine refused the side for closing a cycle: `R0014`
    lies inside `R0032`, so beats it, and the harmful rule already beat
    `R0014`. The pair shares 480 points the final base decides wrongly: 440 of
    `R0014`'s, and the 40 of the gap at nine that a conflict's birth, `R0033`,
    then took.
  - **In `c r3`** a rule for business accounts at fifteen or more took 240 back,
    and 840 stayed harmed: 640 of `R0013`'s and 200 of `R0014`'s.
- **The harm that passed was the whole draft's, on the billing product.** In
  `d r2` and `l r3` the whole draft's answer declared it above the seed's three
  rules for that product, `R0010` and `R0011` of `BILLING_SPECIALIST` and
  `R0012` of `SELF_SERVICE_DEFLECT`, against the policy.
  - **The engine refused all three for closing cycles.** `R0014` lies inside
    the draft, so beats it, and already lost to all three. So nothing ordered
    the draft and those rules where both match, and 210 of the 240 kept points
    the birth lost lie inside none of its installed wins.
  - **What took them back.** Conflicts there escalated, twice in each run. The
    first's draft was refused; the second's birth, a rule of
    `BILLING_SPECIALIST` declared above the draft, took all 240 back.
- **In `d r1`** the second whole draft declared itself above `R0008` and
  `R0012`, against the policy, and the engine refused both sides for closing
  cycles. The pairs share no point the final base decides wrongly.

**Sides against the policy, as figure 4 reads it**, among the sides the engine
kept: five births of the 28 kept any.
- **Two are the harmful rule's**, in `c r2` and `c r3`, above `R0013` and
  `R0014`.
- **Two more are in `c r2`**: `R0030`'s below `R0010` and `R0011`, and
  `R0033`'s above `R0032` and `R0014`.
- **One is in `d r2`**: `R0028`'s above `R0008`.

### What the round refused

Every draft the round refused was refused for leaving listed rules without a
side. *Placed* is the listed rules the answer gave a side; the last column
compares them with the listed rules the ticket matches.

| run | ticket | cause | the draft | listed | placed by the answer | listed rules the ticket matches | the answer placed |
|---|---|---|---|---|---|---|---|
| `c r1` | 307 | ERROR | T2: product in ['dashboard', 'mobile'], severity lte 2 | 13 | `R0014`, `R0024` | `R0024` | the ticket's and more |
| `c r1` | 1812 | ERROR | AM: customer_tier eq business, prior_tickets_30d gte 9, product eq dashboard, severity eq 2 | 3 | none | none | none |
| `c r2` | 889 | ERROR | T1: customer_tier eq business, product eq dashboard, severity eq 4, prior_tickets_30d lte 10 | 3 | `R0021`, `R0014` | none | the ticket's and more |
| `c r2` | 1176 | ERROR | AM: customer_tier eq business, prior_tickets_30d gte 10 | 16 | `R0007`, `R0031`, `R0008`, `R0029`, `R0006`, `R0005`, `R0017`, `R0028`, `R0015`, `R0016` | `R0029`, `R0017` | the ticket's and more |
| `c r2` | 1715 | ERROR | AM: customer_tier eq business, prior_tickets_30d gte 15 | 16 | `R0029`, `R0017` | `R0029`, `R0017` | exactly the ticket's, and declared the draft above them all |
| `c r2` | 1892 | ERROR | AM: customer_tier eq business, prior_tickets_30d gte 10 | 17 | `R0017`, `R0029`, `R0033` | `R0017`, `R0029`, `R0033` | exactly the ticket's, and declared the draft above them all |
| `c r3` | 32 | ERROR | AM: customer_tier eq business, prior_tickets_30d gte 8 | 13 | `R0017` | `R0017` | exactly the ticket's, and declared the draft above them all |
| `c r3` | 816 | ERROR | AM: customer_tier eq enterprise, prior_tickets_30d gte 6 | 13 | `R0016`, `R0027`, `R0001`, `R0017`, `R0028`, `R0008`, `R0011`, `R0015`, `R0004`, `R0010`, `R0002` | `R0017`, `R0028` | the ticket's and more |
| `c r3` | 1176 | ERROR | AM: customer_tier eq business, prior_tickets_30d gte 10 | 17 | `R0017`, `R0028` | `R0017`, `R0028` | exactly the ticket's, and declared the draft above them all |
| `c r3` | 1220 | ERROR | T1: severity eq 4, product eq dashboard, customer_tier eq business, channel eq portal, prior_tickets_30d gte 1 | 2 | `R0014` | none | the ticket's and more |
| `c r3` | 1710 | ERROR | AM: customer_tier eq business, prior_tickets_30d gte 9 | 18 | `R0031`, `R0016` | `R0031`, `R0016` | exactly the ticket's, and declared the draft above them all |
| `d r2` | 383 | CONFLICT | billing: product eq billing, customer_tier in ['free', 'pro', 'business'], prior_tickets_30d gte 5, severity gte 2 | 11 | `R0027`, `R0014`, `R0024` | `R0027`, `R0024` | the ticket's and more |
| `l r1` | 307 | ERROR | AM: customer_tier eq business, prior_tickets_30d gte 9 | 13 | `R0017` | `R0017` | exactly the ticket's, and declared the draft above them all |
| `l r3` | 121 | CONFLICT | billing: product eq billing, customer_tier neq enterprise, prior_tickets_30d gte 5 | 14 | `R0024`, `R0027` | `R0024`, `R0027` | exactly the ticket's, and declared the draft above them all |

- **Seven answers placed exactly the listed rules their ticket matches, and
  declared the draft above them all.** The three whole drafts of the account
  manager that the round refused are among them: `c r3`'s at cases 32 and 1710,
  and `l r1`'s at case 307.
- **That is `PLAN_MISSING.md`'s reading of v1c's round, again.** An answer that
  places only what its ticket needs leaves the rules that cross the draft away
  from the ticket without a side, and the round refuses it.
- **The same draft, at the same ticket, was born under another answer.**
  `d r1`'s first call at case 307 drew the same rule as `l r1`'s, the region
  whole at nine, and its answer placed all 13 listed rules.

### The at-once answers

| answer | labels | rules | `space` | share | classes lost | `repair` | `harm` | *muchisimos* read as | arrivals right |
|---|---|---|---|---|---|---|---|---|---|
| `A_l(1)` | 2 | 22 | 125,440 | 0.9333 | `H09` 2,120, `H10` 2,520, `H11` 4,320 | 960 | 8,960 | 8 | 1,715 |
| `A_0(1)` | 0 | 24 | 131,160 | 0.9759 | `H09` 2,280, `H14` 960 | 0 | 2,280 | 10 or more | 1,968 |
| `A_l(2)` | 1 | 21 | 119,140 | 0.8865 | `H04` 840, `H05` 420, `H09` 2,040, `H10` 2,520, `H11` 4,320, `H14` 480, `H28` 1,770, `H29` 2,870 | 480 | 14,780 | 9 | 1,458 |
| `A_0(2)` | 0 | 22 | 116,360 | 0.8658 | `H08` 1,680, `H09` 2,280, `H13` 2,560, `H14` 2,720, `H16` 4,400, `H18` 4,400 | 0 | 17,080 | 10 or more | 1,497 |
| `A_l(3)` | 1 | 23 | 115,320 | 0.8580 | `H02` 16,800, `H09` 2,280 | 960 | 19,080 | 8 | 1,973 |
| `A_0(3)` | 0 | 17 | 117,780 | 0.8763 | `H03` 5,040, `H08` 3,360, `H10` 2,520, `H11` 4,320, `H12` 400, `H14` 960, `H23` 20 | 0 | 15,660 | 10 or more | 1,607 |

The labels each `A_l` was handed, the true queues of its `l` run's reported
errors:

| answer | the cases labelled | the queue each label names | their prior tickets |
|---|---|---|---|
| `A_l(1)` | 307, 487 | `ACCOUNT_MANAGER` | 9, 8 |
| `A_l(2)` | 288 | `ACCOUNT_MANAGER` | 9 |
| `A_l(3)` | 32 | `ACCOUNT_MANAGER` | 8 |

- ***Read as* is the record's reading of the gap's points the answer decides
  right**: 8 where it decides all 960, 9 where it decides the 480 at nine
  alone, and 10 or more where it decides none.
- **Every `A_0` decided none of the gap, as the seed does**, and each `A_l`
  moved the threshold to its labels' lowest count: eight, nine and eight.
  `A_l(2)`'s one label, case 288, is at nine. The loop's first call at the same
  ticket wrote eight, in `d r2` and `l r2`.
- **Every answer lost classes the seed decides right**, from 2,280 points to
  19,080. `A_l(3)` lost 16,800 points of `H02`.
- **The seed was compiled with reasoning off, and these with reasoning on.** No
  row reads the difference, and §13 says so.

### The calls

| run | providers | finish reasons | empty objects | refused for the rate | retries |
|---|---|---|---|---|---|
| `c r1` | DeepInfra 10 | `stop` 10 | 0 | 0 | none |
| `c r2` | DeepInfra 24 | `stop` 24 | 0 | 0 | none |
| `c r3` | DeepInfra 26 | `stop` 26 | 0 | 0 | none |
| `d r1` | DeepInfra 4 | `stop` 4 | 0 | 0 | none |
| `d r2` | DeepInfra 6 | `stop` 6 | 0 | 0 | none |
| `d r3` | DeepInfra 2 | `stop` 2 | 0 | 0 | none |
| `l r1` | DeepInfra 4 | `stop` 4 | 0 | 0 | none |
| `l r2` | DeepInfra 2 | `stop` 2 | 0 | 0 | none |
| `l r3` | DeepInfra 6 | `stop` 6 | 0 | 0 | none |

- **No answer was an empty object, and no call was retried**, at a first call
  or at a placement round, in any run.

---

## What this does not settle

§13 of the plan declared these before it ran:

- **One seed, one manual, one vague word, one model.** The gap is one region,
  960 points of the space and 16 arrivals. A hold says what the loop does with
  one threshold a prose manual leaves vague, and not with a manual that lags
  more, or with another model's seed.
- **The seed was compiled with reasoning off.** The three `A_0` answers report
  the prose compiled with reasoning on. No run starts from one.
- **Level 1's seed is not run**, nor the third class of seeds, the defaults
  left out.
- **Drift is not run.** The gap is a fixed threshold read otherwise, not a
  policy that moves under the manual.
- **The trigger reads the truth**, as every channel loop's. A deployment's
  channel is the reviewers who notice, and its rate is not one half.
- **The rarest queue is not read** by a row. Its recall is whole in every run.
- **No reviewer reviews the births.** `PLAN_NESTED.md`'s lever is not here.
- **One domain**: this triage policy, its eight attributes and its 29 rules.

And this record adds two:

- **Three runs an arm, and one draw a ticket.** `c`'s verdict turned on the
  draws at two tickets, 307 and 1955, each one prompt drawn three times. Which
  share of that prompt's draws harm or close the gap is not read. Calls.
- **v1c's round, refusing answers that place only the ticket's rules.** It
  refused three whole drafts of the account manager. A round that took them
  would have closed `c r3`'s gap at its first reported ticket, and whether it
  would harm elsewhere is not read.

---

## Files

| file | what it is |
|---|---|
| [`sample.json`](sample.json) | Stage A: the checks, the design, the draws, the texts' digests, and the references: §0's figures, the transcriber's and the copier's runs under every draws, the gap by channel and the half reference |
| [`loop_smoke_d.json`](loop_smoke_d.json), [`loop_smoke_c.json`](loop_smoke_c.json), [`loop_smoke_l.json`](loop_smoke_l.json) | Stage B: the three smoke runs, 33 cases each, kept as the runs are |
| [`ask_smoke.json`](ask_smoke.json) | Stage B: the smoke session's one `A_0`, with its attempt's generation id, provider, tokens, finish and reasoning |
| [`loop_d_r1.json`](loop_d_r1.json) to [`loop_l_r3.json`](loop_l_r3.json) | Stage B: the nine runs, each with its texts, its rules and edge log, every arrival's record, and every escalation with its calls, their attempts, reasoning and notes |
| [`ask_at_once.json`](ask_at_once.json) | Stage B: the six at-once answers, kept as the smoke session's |
| [`score.json`](score.json) | Stage C: the checks, the six verdicts and `HD-g`. For each run: its base on every surface with each queue's recall, the gap by count and product, its first calls at the gap, every birth with its sides, refusals, repair and harm, the transcriber beside it, and its calls. Each at-once answer read and scored; the smoke runs, read the same way |
| `FINDINGS_HANDED.md` | this record |

The code is `handed/`: `plan.py`, `protocol.py`, `seed.py`, `references.py`,
`gates.py`, `run.py`, `ask.py`, `sample.py` and `score.py`, with
`tests/test_handed.py`.

    python3 -m handed.run --dry-run                                     # HD-g1..HD-g3; must pass first
    PYTHONHASHSEED=0 python3 -m handed.sample                           # Stage A, free
    PYTHONHASHSEED=0 python3 -m handed.score                            # Stage C, free, from the runs
    PYTHONHASHSEED=0 .venv/bin/python -m handed.run --smoke             # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m handed.ask --session smoke     # then one A_0
    PYTHONHASHSEED=0 .venv/bin/python -m handed.run --arm d --rep 1     # then §2.3's order, never side by side
    PYTHONHASHSEED=0 .venv/bin/python -m handed.ask --session at_once   # after the ninth run
