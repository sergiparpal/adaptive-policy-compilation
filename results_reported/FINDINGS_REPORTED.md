# The loop whose first call is told, at a reported error, what the base decided — findings

Record opened on December 2, 2026, under [`PLAN_REPORTED.md`](../PLAN_REPORTED.md).
Sergi signed §0 on 2026-12-02, before any figure below existed, in a commit of
its own: `7030562` on `main`.
- **The plan, its package, the signature, Stage A, the smoke run and the six
  runs** reached `main` in #323, merged by auto-merge on 2026-12-02 once CI was
  green, at Sergi's word.
- **Stage C, this record, the banner that closes the plan and the indexes**
  reached it in #324, merged on 2026-12-02 at Sergi's word.
- **The POST-RUN reading of whether the gain in the function is the notice's or
  the draws'** reached it in #327, merged on 2026-12-03 at Sergi's word.
- **The POST-RUN reading of why the loop's first call nests in a crossing rule**
  reached it in #329, merged by auto-merge on 2026-12-03 once CI was green, at
  Sergi's word.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

Every record names in its `_env` the commit it was written from. Eight were
written on the branch of #323, and the rebase merge gave each of those commits
a new hash on `main`. Each pair has the same subject, the same tree and the same
`git patch-id --stable`, and the GitHub API names #323 behind each of the
thirteen `main` commits.

| record | written from | the same commit on `main` | code digest | `git_dirty`, `code_dirty` |
|---|---|---|---|---|
| `sample.json` | `f5341e2`, the signature, on the branch of #323 | `7030562` | `dc3fd5d62faa7e79` | true, false |
| `loop_smoke.json` | `1af482f`, Stage A's commit, on the branch of #323 | `d99c515` | `dc3fd5d62faa7e79` | true, false |
| `loop_v1r_r1.json` | `3454697`, the smoke run's commit, on the branch of #323 | `03431ce` | `dc3fd5d62faa7e79` | true, false |
| `loop_v1c_r1.json` | `1ae5ff7`, v1r r1's commit, on the branch of #323 | `682165b` | `dc3fd5d62faa7e79` | true, false |
| `loop_v1r_r2.json` | `568c3f6`, v1c r1's commit, on the branch of #323 | `66c3b97` | `dc3fd5d62faa7e79` | true, false |
| `loop_v1c_r2.json` | `d62b79a`, v1r r2's commit, on the branch of #323 | `dbffa2e` | `dc3fd5d62faa7e79` | true, false |
| `loop_v1r_r3.json` | `f5e6762`, v1c r2's commit, on the branch of #323 | `db5439f` | `dc3fd5d62faa7e79` | true, false |
| `loop_v1c_r3.json` | `f310cb2`, v1r r3's commit, on the branch of #323 | `7b4282e` | `dc3fd5d62faa7e79` | true, false |
| `score.json` | `7313777`, v1c r3's commit, on `main` (#323) | itself | `dc3fd5d62faa7e79` | true, false |

**`code_dirty` is false in every record, and every record carries one code
digest.** No file of the code changed between the package's commit, `da7c4ee`
on `main`, and `7313777`: the commits between them touch the plan and
`results_reported/` alone. So `main` computes that digest at the signature and
after it, with `harness.provenance`. It computes it still at the merge of #324,
`def77fb`. The package's code did not change between the signature and Stage C,
and no commit of #324 changed code the digest reads.

**`git_dirty` is true in every record, for files that are not the
repository's.** Empty placeholder files sat untracked in the repository's root
throughout, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as in
`PLAN_DECIDED.md`'s records. No module reads them, and no commit staged one.

**[NOTE 2026-12-03] And one POST-RUN record.** [`gain.json`](gain.json) is the
POST-RUN reading of whether the gain in the function is the notice's or the
draws', which Stage C left free.
- **It was written from `8ed166d`**, on the branch of #327, which is `e057c3e` on
  `main`: the commit that adds the part the reading read after its first run.
  The first run's record, from `77c7a93`, `1313865` on `main`, went in as
  `115fe01` on `main`.
- **Its code digest is `f7694ed3ae6d3bc4`**, because `reported/gain.py` was added
  after Stage C. `main` computes it at `e057c3e`, and still at the merge of #327.
  Its `_env` says `git_dirty`, for the same files, and `code_dirty` is false. The
  modules Stage C ran did not change.

**[NOTE 2026-12-03, later] And a second.** [`nest.json`](nest.json) is the
POST-RUN reading of why the loop's first call nests in a crossing rule, which
Stage C left free too.
- **It was written from `a2a9045`**, on the branch of #329, which is `deef9ae` on
  `main`: the commit that adds the part the reading read after its first run.
  The first run's record, from `f4f4e43`, `0fff5f5` on `main`, went in as
  `b34bc4d` on `main`.
- **Its code digest is `48edf9d9a57329dc`**, because `reported/nest.py` was added
  after Stage C. `main` computes it at `deef9ae`, and still at the merge of #329.
  Its `_env` says `git_dirty`, for the same files, and `code_dirty` is false. The
  modules Stage C ran did not change.

**This record owns every figure in it.**

**All three stages ran on 2026-12-02, and the six rows are adjudicated. `RP-d`
and `RP-e` hold. `RP-b` and `RP-c` hold, thinly, and `RP-a` and `RP-f` are
refuted, thinly. `RP-g` is reported.** Every one of the 644 attempts of the six
runs was served by DeepInfra and ended `stop`.

- **Told at a reported error what the base decided, the loop's first call did
  not write the governing region whole more often where the rule that decided
  crosses it.** v1r's median run wrote it whole in 7 of its 22 right-queue
  first-call drafts there, 0.3182, and v1c's in 8 of 21, 0.3810: 0.0628 less
  (`RP-a` refuted, thin). Pooled over the three runs, v1r wrote 25 of 66 whole,
  and v1c 26 of 74.
  - **It nested its draft in the rule that decided instead.** 44 of v1r's 78
    first-call drafts at its reported errors lay inside that rule, and 40 were
    exactly the governing region cut by it. Of v1c's 90 right-queue drafts
    there, 32 lay inside the rule and 26 were that cut.
  - **Thin:** v1r r2 wrote 11 of its 21 whole, and in place of v1r's median it
    would read 1/7, 0.1429.
- **The births at the reported errors won their tickets more often.** v1r's
  median run's births there decided their own ticket right just after birth in
  22 of 23, 0.9565, and v1c's in 26 of 29, 0.8966: 0.0600 more (`RP-b` holds,
  thin). Every birth that lay inside the rule that decided won its ticket, in
  both arms: 42 of 42 under v1r and 29 of 29 under v1c.
  - **Thin, two ways:** v1r r2's 7/8 in place of v1r's median reads −0.0216,
    and v1c r2's 10/11 in place of v1c's reads 0.0474.
- **The base decided more of the function.** v1r's median base decides 0.9798
  of the space, and v1c's 0.9223: 0.0574 more (`RP-c` holds, thin; `RP-d`
  holds). Pair by pair, v1r's base decided more under all three draws: 0.0012,
  0.0356 and 0.0670 more.
  - **Thin:** v1c r1's 0.9786 in place of v1c's median reads 0.0012.
  - **Where v1c lost it.** v1c r2's base lost 10,440 points and v1c r3's
    10,770, 8,400 of them `SECURITY_INCIDENT`'s under `H01`. v1r's lost 2,720,
    5,660 and 1,770.
- **At the rarest queue's reported errors the first call told the decision
  wrote the region whole in 5 of its 6 drafts**, pooled over v1r's runs
  (`RP-e` holds). v1c's first calls there were whole in 3 of 8.
- **And the base did not recall the rarest queue better** (`RP-f` refuted,
  thin). v1r's median base recalls 2/3 of its points over the space, and v1c's
  11/15: 1/15 less. That was the drafter's bet.
  - **Thin, two ways:** v1c r2's 2/15 in place of v1c's median reads 8/15, and
    v1r r3's 9/10 in place of v1r's reads 1/6, on the line.
  - **Pair by pair,** v1r recalled 1/3 less under run 1's draws, 158/315 more
    under run 2's, and 1/6 more under run 3's.
  - **v1r r1 lost `H05`'s third of the queue to the round.** Its first call at
    case 257 wrote the region whole, and the answer left one listed rule of
    `T2_TECHNICAL` without a side, so the round refused it. **Under run 2's
    draws no ticket of `H05` escalated** in either arm, and both lost its third.
- **v1r asked less.** Its three runs escalated 162 times and made 303 calls.
  v1c's escalated 182 times and made 341.
- **The drafter expected `RP-a`, `RP-d`, `RP-e` and `RP-f` to hold, and `RP-b`
  and `RP-c` to be refuted, and its bet was `RP-f`'s hold.** Two of the six came
  out so, `RP-d` and `RP-e`, and the bet failed. Four of the six verdicts are
  thin.

> **PROVENANCE, STAGE A: REPORTED, NOT ADJUDICATED.** Its references were
> recomputed after the signature. §0's figures 1 to 8 had been seen while
> drafting, as §0 says. Zero API calls.
>
> **PROVENANCE, STAGES B AND C: PRE-REGISTERED.** `RP-a` to `RP-f` were signed
> before any of their figures existed, and none of their bands was set on a
> development set. **`RP-e` replicates a closed row in the loop**: `DE-g`, read
> on answers asked alone, read here inside the loop. Its line was drawn after
> that row's figures had been seen, as §0 says, and the scoreboard should read
> it as a replication.
>
> **WHAT WAS SEEN BEFORE STAGE C.** The agent that launched the runs saw, before
> the scorer ran:
> - **Each record's commit message**, which the supervisor wrote from the
>   record. It gives the run's span and launches, the providers that served it,
>   its attempts' finish reasons, the attempts refused for the rate and its
>   `_env`. It gives no escalations by cause, no queue or class of any draft, and
>   no `whole_X`, `win_E`, `A_O`, `space`, recall or ratio (*What the runs'
>   commits and consoles may show*).
> - **The supervisor's log**: each launch, record, commit and push, with its
>   hour.
> - **The running run's progress line**, now and then. It gives the case
>   reached, and the rules born, escalations and calls so far. No run's closing
>   lines were read.
> - **Each record's calls, attempts, providers, finish reasons, attempts refused
>   for the rate and span**, read from the records after the sixth run to report
>   its end, as §0 lets the commits show them.
> - **The smoke run's record**, before the first run: its escalations by cause,
>   calls, attempts, rules born, the draft left unplaced, the cases the notice
>   was sent at, providers, finish reasons, pace by round, tokens and bill. No
>   row reads it.
> - **The bills**, read by generation id after the sixth run, and before the
>   scorer.
>
> No base, no `space`, no recall, no `whole_X`, no `win_E`, no `A_O`, no
> escalations by cause of the six runs, no `refused(r)` and no row was read
> before Stage C.

**Each figure names its surface.**
- **`RP-c`, `RP-d` and `RP-f`** read the exhaustive space of 134,400 points:
  `RP-f` its 6,300 points whose true queue is `ONCALL_ESCALATION`.
- **`RP-a`** reads the runs' first-call drafts at their reported errors, where
  the rule that decided crosses the governing region, and **`RP-e`** those at
  the reported errors whose ticket `H04` or `H05` governs.
- **`RP-b`** reads the births at the reported errors, each at its own ticket.
- **`RP-g`** reads both surfaces and says which.

The corpus is `generate_corpus(2000, seed=17)` in every run. **Both arms run
`PLAN_CHANNEL.md`'s channel arm, under `PLAN_PLACEMENT.md`'s v1c round, at
level 3 with reasoning on.** A case escalates on an IMPASSE or a CONFLICT, and
on a wrong decision whose draw falls below 1/2. Run `k` of either arm reads the
draws of `PLAN_CHANNEL.md`'s c r`k`.
- **v1c** is `PLAN_PLACEMENT.md`'s v1c arm, called and not changed.
- **v1r** is v1c with one change, at the first call of an escalation whose cause
  is an ERROR. There v2b's paragraph on the base is followed by
  `PLAN_DECIDED.md`'s arm `d` notice: that a reviewer marked the engine's
  decision wrong, the queue the engine sent the ticket to, and the rule of the
  base that decided it, written without its sides. The loop fills the queue and
  the rule from the engine's decision. The placement call repeats the
  conversation, so it carries the notice too. At an impasse and at a conflict,
  v1r's calls are v1c's.

---

## Stage A — the checks and the references

**What was run.** `PYTHONHASHSEED=0 python3 -m reported.sample`, on 2026-12-02,
from `f5341e2`, the signature's commit, which is `7030562` on `main`. It wrote
its record at 07:24. The record is [`sample.json`](sample.json).

**The blocking checks passed before anything was written.**
- **`RP-g1`.** `PLAN_IMPASSE.md`'s six verdicts each came back from their runs,
  and `IM-g1` to `IM-g3` passed, with `PLAN_PLACEMENT.md`'s and
  `PLAN_WHOLE.md`'s verdicts and checks.
  - **This plan's v1c is those plans' v1c.** With each of their nine v1c runs'
    answers replayed, it gives back the run's rules and causes, case for case.
  - **v1r handed nothing is v1c.** Over the twelve closed runs that send v1c's
    text at their reported errors, the nine v1c runs and `PLAN_IMPASSE.md`'s
    three v1n runs, v1r's proposer with no decision handed to it sends v1c's
    messages at every one of the 1,537 calls, byte for byte, and leaves the same
    record.
  - **v1r is v1c but for the notice, at the reported errors alone.** Handed the
    decision, it sends the same messages but for the one paragraph at the 836
    calls of the runs' 429 reported errors, their first calls and the placement
    calls that followed them, and v1c's at the other 701. Each notice named the
    queue and the rule the record keeps for its case, and showed the rule as the
    record writes it.
  - **The suite was green**: 4,095 tests, 5 skipped, in 247 seconds.
- **`RP-g2`.** v1c's texts are the ones the nine v1c runs sent, and v1r's are
  v1c's four and the notice's three parts.
  - **The notice** has §5.2's digests. Filled at each of `PLAN_DECIDED.md`'s 110
    frozen errors, it is that plan's `d` paragraph, byte for byte. It opens with
    v2b's paragraph, names no queue and no rule but its two slots, is ASCII, and
    is quoted in the plan.
  - **Both arms send `PLAN_PLACEMENT.md`'s request**, with its pin.
  - **The proposer's path names no label**: `reported/plan.py`, `protocol.py`
    and `run.py`.
  - **`ONCALL_RULES`** is the text's, `H04` and `H05`, and the drafting reading
    gives back §0's figures.
- **`RP-g3`.** `ORDER_SEED` drew v1r first, so the schedule is v1r r1, v1c r1,
  v1r r2, v1c r2, v1r r3, v1c r3: §0's figure 8.
  - The smoke run is 60 cases under v1r, with `PLAN_CHANNEL.md`'s smoke draws.
  - The coverage is 1/2, and the cap is 400 escalations.
  - Run `k` of both arms reads `PLAN_PLACEMENT.md`'s draws of run `k`.
  - The partial files are ignored by git.
- **`RP-g4`.** One signature line, signed.

**Every figure §0 lists as computed while drafting came back**, figures 1 to 8,
so §0 needs no erratum.

**The transcriber.** It writes, at every escalation, the rule of level 3's text
that governs the ticket, and places it by the text's order. Under v1c and each
run's draws:

| under | escalations | calls | `space`, of 134,400 | `corpus` | `ONCALL_ESCALATION` recall |
|---|---|---|---|---|---|
| run 1's draws | 23: 2 impasses and 21 errors | 42 | 134,380 | 1,999 of 2,000 | 1 |
| run 2's draws | 22: 2 impasses and 20 errors | 40 | 132,280 | 1,996 of 2,000 | 2/3 |
| run 3's draws | 23: 2 impasses and 21 errors | 42 | 134,380 | 1,999 of 2,000 | 1 |
| the smoke run's draws, 60 cases | 9: 2 impasses and 7 errors | 16 | 49,420 | 1,107 of 2,000 | 0 |

> **[ERRATUM 2026-12-06] The last row is the transcriber over the smoke draws'
> first 30 cases, not 60.** Its label, *the smoke run's draws, 60 cases*, gives
> the length of this plan's smoke run (§2.4), and not the row's.
> - **What the row is.** [`sample.json`](sample.json) keeps it as
>   `references/transcriber/v1c_smoke`. `reported/references.py` takes it,
>   through `whole/references.py`, from `placement/references.py`'s
>   transcriber, called, as §5.5 says. That transcriber runs the smoke draws
>   over the first `SMOKE_N` cases, `placement/plan.py`'s 30, the length of
>   `PLAN_PLACEMENT.md`'s smoke run. Recomputed on 2026-12-06,
>   `placement.references.transcriber("v1c", None)` ran 30 cases and gave back
>   every figure of the row.
> - **The record keeps no count of the cases.** Its `corpus` reads the base they
>   leave over all 2,000 arrivals, as every row of the table does.
> - **The same figures are labelled 30 cases** in Stage A of
>   [`FINDINGS_PLACEMENT.md`](../results_placement/FINDINGS_PLACEMENT.md),
>   [`FINDINGS_WHOLE.md`](../results_whole/FINDINGS_WHOLE.md) and
>   [`FINDINGS_IMPASSE.md`](../results_impasse/FINDINGS_IMPASSE.md).
> - **Nothing reads the row.** No check of Stage A compares it with a declared
>   figure, and `reported/score.py` reads the transcriber under run 1's to run
>   3's draws alone. This record never sets the row beside the smoke run's own
>   figures, which Stage B gives over its 60 cases. No figure and no verdict
>   moves.

**The draws are `PLAN_CHANNEL.md`'s.** Each stream is 2,000 floats from a string
seed through SHA-512.

| stream | seed string | digest |
|---|---|---|
| run 1 | `PLAN_CHANNEL/channel/97/r1` | `1347b9525a1e06a3` |
| run 2 | `PLAN_CHANNEL/channel/97/r2` | `e81548d721b99577` |
| run 3 | `PLAN_CHANNEL/channel/97/r3` | `1f60e3d5e68553d4` |
| the smoke run | `PLAN_CHANNEL/channel/97/smoke` | `029047351ae2d471` |

**The texts.** The two arms share the system prompt (`7b883f03a863d647`), v2b's
paragraph (`8de0ebf50ce9a54b`), the placement template (`ccfd0eceba1468b2`) and
the retry message (`ca7b3803f1bef2dd`). v1r's first call at a reported error
adds the notice's three parts: the review paragraph (`58f4614d2a3d123e`), the
queue line (`57b2e67173e05d2c`) and the rule lines (`4a804548dc1acac4`). The
arms' fingerprints are `8dc358cab48635e6` and `e142c4d6d6b8abed`.

---

## Stage B — the runs

**Every call ran at `deepseek/deepseek-v4-flash`, at temperature 0, with
reasoning `{"effort": "high"}` and 16,000 tokens.**
- **The pin.** The smoke run and the six runs were pinned to DeepInfra's fp8
  endpoint, `deepinfra/fp8`, with fallbacks off. There was no bridge (§2.6).
- **The path.** Every call went through `PLAN_FIRST_MATCH.md`'s asker with
  `PLAN_REASONED_LOOP.md`'s request, under level 3's system prompt.
  - The first call is blind. It carries v2b's paragraph, and under v1r at a
    reported error the notice after it.
  - Then comes v1c's placement round, in both arms.
- **The checks.** Every launch checked the signature, Stage A's record, the
  smoke record and the runs before it, the key, and `RP-g1` to `RP-g3`, before
  any call.

**How the runs were launched.** Under §2.5 Sergi chose that the agent launch
them.
- **The smoke run** was launched by the agent, detached from its harness, after
  Stage A's commit, and its record read before the first run.
- **The supervisor**, detached from the agent's harness, ran the six runs one
  at a time, in §2.3's order.
  - It committed each record alone, through the pre-commit hook, before the
    next run started, and pushed it to #323.
  - It never passed the overwrite flag, never skipped the hook, and never
    merged.
- **Every push went through on its first attempt.**

### The smoke run

[`loop_smoke.json`](loop_smoke.json) ran 60 cases under v1r, with
`PLAN_CHANNEL.md`'s smoke draws, on 2026-12-02, its calls from 07:34 to 07:54.
- **What it did.**
  - It met 20 escalations: 15 impasses and 5 reported errors.
  - It made 34 calls: 20 first calls and 14 placement rounds.
  - 19 rules were born. No proposal failed, and one draft was left unplaced by
    its round.
- **The notice** was sent at the first calls of the 5 reported errors, cases 9,
  19, 32, 34 and 58, and at no other. Each named the queue and the rule the
  record keeps for its case.
- **The provider.** DeepInfra served every attempt, every one reasoned and
  ended `stop`, none was refused for the rate, and none was asked again.
- **The pace.** The first calls took a median of 50.6 seconds and the placement
  rounds 12.2. It rests on 34 calls.
- **The bill**, read by generation id before the first run, was $0.0297 for its
  34 attempts. That is $0.0799 per million prompt tokens, taking completion
  tokens at twice the prompt price, as every listing of the model gives them.
- **The check passed**, so the runs could start. No row reads its answers.

### The six runs

| run | from its start to its record | how long | launches | escalations | calls | attempts | refused for the rate | billed |
|---|---|---|---|---|---|---|---|---|
| `v1r r1` | 12-02 08:07 – 12-02 09:06 | 0 h 58 min | 1 | 58 | 105 | 105 | 0 | $0.0789 |
| `v1c r1` | 12-02 09:14 – 12-02 10:16 | 1 h 02 min | 1 | 65 | 125 | 125 | 0 | $0.0962 |
| `v1r r2` | 12-02 10:25 – 12-02 11:27 | 1 h 02 min | 1 | 56 | 107 | 107 | 0 | $0.0887 |
| `v1c r2` | 12-02 11:35 – 12-02 12:41 | 1 h 06 min | 1 | 60 | 109 | 109 | 0 | $0.0903 |
| `v1r r3` | 12-02 12:50 – 12-02 13:42 | 0 h 52 min | 1 | 48 | 91 | 91 | 0 | $0.0679 |
| `v1c r3` | 12-02 13:52 – 12-02 14:55 | 1 h 03 min | 1 | 57 | 107 | 107 | 0 | $0.0861 |

- **A run's start is its record's `started_at`**, which the launch's checks
  precede by four to six minutes.
- **Every run reached case 2,000 in one launch.** None stopped at the cap, none
  resumed, and none recorded a failed proposal or a failed call.
- **No attempt was refused for the rate.** Every one of the 644 attempts in the
  six runs reached the model. DeepInfra served each, and each ended `stop`. No
  call was asked again, so every call is one attempt, and its seconds are its
  own.
- **No answer was an empty object**, at a first call or at a placement round, in
  any run.
- **What was billed** was read from OpenRouter on 2026-12-02, by the generation
  id that each attempt's `call_attempts` keeps. It is not a record of this
  repository.
  - Every attempt was found.
  - The six runs came to $0.5082: v1c's three to $0.2726, and v1r's to $0.2356,
    each summed over its attempts. With the smoke run, $0.5379.
- **The price per token did not move much.** By run, the price per million
  prompt tokens, completion at twice it, was between $0.0778 and $0.0794.

**Every attempt reasoned.** By run, the median reasoning ran from 3,324 to 3,948
tokens, and the most was 11,333. The records keep the reasoning whole, and no
stage codes it.

| run | calls | attempts | reached DeepInfra | refused for the rate | asked again | prompt tokens | completion tokens | reasoning tokens, median | max |
|---|---|---|---|---|---|---|---|---|---|
| `v1r r1` | 105 | 105 | 105 | 0 | 0 | 216,318 | 397,916 | 3324 | 9,622 |
| `v1c r1` | 125 | 125 | 125 | 0 | 0 | 262,495 | 479,916 | 3710 | 9,802 |
| `v1r r2` | 107 | 107 | 107 | 0 | 0 | 230,794 | 446,855 | 3693 | 10,505 |
| `v1c r2` | 109 | 109 | 109 | 0 | 0 | 226,904 | 455,040 | 3948 | 10,960 |
| `v1r r3` | 91 | 91 | 91 | 0 | 0 | 192,093 | 340,683 | 3706 | 11,333 |
| `v1c r3` | 107 | 107 | 107 | 0 | 0 | 226,755 | 430,729 | 3768 | 9,441 |

**The pace, by run and by round**, in seconds, from `score.json`:

| run | round | calls | median, s | minutes in all |
|---|---|---|---|---|
| `v1r r1` | first call | 58 | 45.4 | 46.7 |
| `v1r r1` | placement | 47 | 13.7 | 11.6 |
| `v1c r1` | first call | 65 | 36.8 | 43.5 |
| `v1c r1` | placement | 60 | 14.1 | 18.5 |
| `v1r r2` | first call | 56 | 40.6 | 40.2 |
| `v1r r2` | placement | 51 | 21.9 | 21.7 |
| `v1c r2` | first call | 60 | 48.1 | 50.0 |
| `v1c r2` | placement | 49 | 15.0 | 16.5 |
| `v1r r3` | first call | 48 | 40.4 | 39.8 |
| `v1r r3` | placement | 43 | 12.4 | 12.3 |
| `v1c r3` | first call | 57 | 45.1 | 44.1 |
| `v1c r3` | placement | 50 | 22.0 | 18.6 |

**How §1's estimates came out**, as §13 asks.
- **The calls.** §1 said v1r's should fall near v1c's. v1r's runs made 105, 107
  and 91 calls, and v1c's 125, 109 and 107: v1r's below v1c's under every
  draw, and both inside `PLAN_IMPASSE.md`'s 79 to 132.
- **The money.** §1 expected under a dollar for the six runs. They were billed
  $0.5082.
- **The time.** §1 expected 6 to 15 hours. The six runs took 6 hours 3 minutes
  between them, and 6 hours 47 minutes from the first's start to the last's
  record.
- **The smoke run's pace.** It measured the first calls at a median of 50.6
  seconds, on 20 calls. The runs' first calls took medians of 36.8 to 48.1
  seconds, by run.

---

## Stage C — the six adjudications

**What was run.** `PYTHONHASHSEED=0 python3 -m reported.score`, from `7313777`,
v1c r3's commit on `main` after #323 merged, on a tree whose code was clean.
- **When.** It wrote its record on 2026-12-02 at 15:18, on the branch of #324,
  cut from that commit. Its commit, `fc8a76d` there, is `f85b9e3` on `main`,
  with the same subject, tree and `git patch-id --stable`.
- **The checks.** Its dry run ran first. In both, `RP-g1` to `RP-g4` passed
  again, with the suite green, before anything was written.
- **The runs.** All six were read, and none is missing. Every run's rebuilt base
  is the base its record says it ended with, and every run's calls are the calls
  its record counts.
- **The record** is [`score.json`](score.json). Zero API calls.

**Every statistic is a ratio of integer counts, compared with its line
exactly.** The record keeps each as a fraction beside its float.

| row | statistic | line | reading | read | verdict |
|---|---|---|---|---|---|
| RP-a | the median over v1r's runs of `whole_X(r)`, less the median over v1c's | ≥ 1/10 | **−0.0628**, −29/462, from 7/22 and 8/21 | 3 runs an arm | **refuted, thin** |
| RP-b | the median over v1r's runs of `win_E(r)`, less the median over v1c's | ≥ 1/20 | **0.0600**, 40/667, from 22/23 and 26/29 | 3 runs an arm | **holds, thin** |
| RP-c | the median over v1r's runs of `space(B)`, less the median over v1c's | ≥ 1/100 | **0.0574**, 193/3360, from 823/840 and 1033/1120 | 3 runs an arm | **holds, thin** |
| RP-d | the median over v1c's runs of `space(B)`, less the median over v1r's | ≤ 1/40 | **−0.0574**, −193/3360 | 3 runs an arm | **holds** |
| RP-e | `A_O` over v1r's three runs pooled | ≥ 1/2 | **0.8333**, 5 of 6 | 3 runs, pooled | **holds** |
| RP-f | the median over v1r's runs of `oncall(B)`, less the median over v1c's | ≥ 1/6 | **−0.0667**, −1/15, from 2/3 and 11/15 | 3 runs an arm | **refuted, thin** |

`RP-g` is reported, and everything below that is not in the table is its.

**Four verdicts are thin.**
- **`RP-a`.** v1r r2's 11/21 in place of v1r's median reads 1/7, 0.1429, above
  1/10. No v1c run in place of v1c's median would move it: v1c r2's 6/23 comes
  nearest, at 0.0573.
- **`RP-b`.** v1r r2's 7/8 in place of v1r's median reads −0.0216, and v1c r2's
  10/11 in place of v1c's reads 0.0474, each under 1/20.
- **`RP-c`.** v1c r1's 0.9786 in place of v1c's median reads 0.0012, under
  1/100. No v1r run would move it: v1r r2's 0.9579 reads 0.0356.
- **`RP-f`.** v1c r2's 2/15 in place of v1c's median reads 8/15, and v1r r3's
  9/10 in place of v1r's reads 1/6, each on or above the line.

**Two are not.**
- **`RP-d`.** Every run of either arm in place of its median leaves the
  statistic at −0.0012 or below, under 1/40.
- **`RP-e`.** Leaving any one of v1r's runs out leaves 3/4, 1 or 3/4, all above
  1/2, and each on four first calls, §0's minimum.

**Every row had a value.** Each arm has three complete runs, and every run has
first-call drafts at its reported errors where the rule that decided crosses
the region, and births at its reported errors. v1r's runs hold six first calls
at the rarest queue's reported errors, above the four `RP-e` needs.

**Each row's runs:**

| run | escalations: impasses / conflicts / reported errors | `whole_X(r)` | `win_E(r)` | `space(B)` | `oncall(B)` | the rarest queue's reported errors: whole of the first calls |
|---|---|---|---|---|---|---|
| `v1r r1` | 32 / 0 / 26 | 7 of 23, 0.3043 | 22 of 23, 0.9565 | 823/840, 0.9798 | 2/3, 0.6667 | 2 of 2 |
| `v1c r1` | 23 / 7 / 35 | 12 of 30, 0.4000 | 26 of 29, 0.8966 | 137/140, 0.9786 | 1, 1.0000 | 2 of 3 |
| `v1r r2` | 25 / 5 / 26 | 11 of 21, 0.5238 | 21 of 24, 0.8750 | 6437/6720, 0.9579 | 40/63, 0.6349 | 1 of 2 |
| `v1c r2` | 29 / 5 / 26 | 6 of 23, 0.2609 | 20 of 22, 0.9091 | 1033/1120, 0.9223 | 2/15, 0.1333 | 0 of 2 |
| `v1r r3` | 22 / 0 / 26 | 7 of 22, 0.3182 | 24 of 24, 1.0000 | 4421/4480, 0.9868 | 9/10, 0.9000 | 2 of 2 |
| `v1c r3` | 22 / 4 / 31 | 8 of 21, 0.3810 | 24 of 28, 0.8571 | 4121/4480, 0.9199 | 11/15, 0.7333 | 1 of 3 |

**Each row's statistic, paired under the draws both runs of a pair read:**

| pair | `whole_X`, v1r less v1c | `win_E`, v1r less v1c | `space(B)`, v1r less v1c | `oncall(B)`, v1r less v1c |
|---|---|---|---|---|
| run 1's draws | −11/115, −0.0957 | 40/667, 0.0600 | 1/840, 0.0012 | −1/3, −0.3333 |
| run 2's draws | 127/483, 0.2629 | −3/88, −0.0341 | 239/6720, 0.0356 | 158/315, 0.5016 |
| run 3's draws | −29/462, −0.0628 | 1/7, 0.1429 | 15/224, 0.0670 | 1/6, 0.1667 |

**The drafter expected `RP-a`, `RP-d`, `RP-e` and `RP-f` to hold, and `RP-b` and
`RP-c` to be refuted.** It trusted `RP-d` most, then `RP-e`, `RP-a`, `RP-b`'s
refutation, `RP-f` and `RP-c`'s refutation, and its bet was `RP-f`'s hold.
- **Two of the six came out as expected**: the two it trusted most, `RP-d` and
  `RP-e`.
- **The bet failed**, and so did the next two it trusted. `RP-a` cleared its
  line in one pair of three, and `RP-b` held.
- **What §0 said of that expectation.** Sergi should read the bands as more
  likely too comfortable than too strict.

That is a fact about this plan, and the scoreboard counts it.

### The notice

**The notice was sent at exactly the first calls of v1r's reported errors**: 26
in each run, 78 in all, and at no other first call. The placement calls that
followed them repeated it, so 49, 52 and 51 calls carried it in v1r's runs, 152
in all. No v1c call carried it.

**It named the queue and the rule the record keeps for each case.** The queues
it named were the base's wrong queues at those tickets: most often
`T2_TECHNICAL`, 26 of the 78, then `SELF_SERVICE_DEFLECT`, 18.

### The first-call drafts at the reported errors

A first-call draft is the rule the first call of an escalation drafts, before
any placement round. It is *whole* when it names the governing rule's queue and
every point of its part lies in its extension, by `placement/cost.py`'s class.

**Every first call at a reported error came back with a draft**, and every
first call under v1r named the right queue: 78 of 78. Under v1c, 90 of 92 did.

**By how the rule that decided lies against the governing region**, whole of
the right-queue drafts:

| run | where the rule crosses the region (`whole_X`) | where it holds the region | where it lies inside it | over all reported errors | drafts that are the region cut by the rule |
|---|---|---|---|---|---|
| `v1r r1` | 7 of 23 | 1 of 1 | 0 of 2 | 8 of 26 | 13 |
| `v1c r1` | 12 of 30 | 2 of 2 | 0 of 3 | 14 of 35 | 9 |
| `v1r r2` | 11 of 21 | 5 of 5 | none | 16 of 26 | 12 |
| `v1c r2` | 6 of 23 | 0 of 1 | 0 of 1 | 6 of 25 | 4 |
| `v1r r3` | 7 of 22 | 4 of 4 | none | 11 of 26 | 15 |
| `v1c r3` | 8 of 21 | 6 of 8 | 0 of 1 | 14 of 30 | 13 |
| **v1r, pooled** | 25 of 66, 0.3788 | 10 of 10 | 0 of 2 | 35 of 78, 0.4487 | 40 of 78 |
| **v1c, pooled** | 26 of 74, 0.3514 | 8 of 11 | 0 of 5 | 34 of 90, 0.3778 | 26 of 90 |

- **Most rules that decided cross the region**, in both arms: 66 of v1r's 78
  reported errors and 76 of v1c's 92.
- **Where the rule holds the region, the notice's drafts were all whole**, 10 of
  10, as `PLAN_DECIDED.md` found them asked alone: a nest in a rule that holds
  the region is the region whole.
- **Where it crosses, they were whole about as often as v1c's.** Pooled, 0.3788
  against 0.3514. Pair by pair the gap was −0.0957, 0.2629 and −0.0628.

**By the draft's relation to the rule that decided**, right-queue drafts:

| run | inside the rule | crossing it | holding it | equal to it | apart from it |
|---|---|---|---|---|---|
| `v1r r1` | 13 | 11 | 1 | 1 | 0 |
| `v1c r1` | 10 | 23 | 1 | 1 | 0 |
| `v1r r2` | 14 | 12 | 0 | 0 | 0 |
| `v1c r2` | 7 | 17 | 1 | 0 | 0 |
| `v1r r3` | 17 | 9 | 0 | 0 | 0 |
| `v1c r3` | 15 | 14 | 0 | 1 | 0 |

**Told the rule, the first call nested its draft in it more often.** 44 of v1r's
78 drafts lay inside the rule that decided, and 32 of v1c's 90. 40 of v1r's were
exactly the governing region cut by that rule, against 26 of v1c's. Where the
rule crosses the region, that cut is a part of the region, and not the whole.

**By cause**, whole of the first-call drafts:

| run | first-call drafts | whole at impasses | at conflicts | at reported errors |
|---|---|---|---|---|
| `v1r r1` | 58 | 13 of 32 | none | 8 of 26 |
| `v1c r1` | 65 | 11 of 23 | 3 of 7 | 14 of 35 |
| `v1r r2` | 56 | 9 of 25 | 3 of 5 | 16 of 26 |
| `v1c r2` | 60 | 11 of 29 | 5 of 5 | 6 of 26 |
| `v1r r3` | 48 | 13 of 22 | none | 11 of 26 |
| `v1c r3` | 57 | 11 of 22 | 2 of 4 | 14 of 31 |

### The births at the reported errors

`win_E(r)` reads each birth at a reported error in the base just after its
birth, its sides tried, with `corrections/forgotten.py`'s `replay` and
`why_not`.

| run | births right just after birth (`win_E`) | lost to a rule nested inside | of them the rule that decided | left in conflict | wrong queue | right, by the draft against the rule |
|---|---|---|---|---|---|---|
| `v1r r1` | 22 of 23 | 1 | 1 | 0 | 0 | inside 13 of 13; crossing 8 of 8; holding 0 of 1; equal 1 of 1 |
| `v1c r1` | 26 of 29 | 2 | 1 | 1 | 0 | inside 9 of 9; crossing 17 of 19; holding 0 of 1 |
| `v1r r2` | 21 of 24 | 3 | 0 | 0 | 0 | inside 13 of 13; crossing 8 of 11 |
| `v1c r2` | 20 of 22 | 1 | 1 | 0 | 1 | inside 7 of 7; crossing 13 of 13; holding 0 of 1 |
| `v1r r3` | 24 of 24 | 0 | 0 | 0 | 0 | inside 16 of 16; crossing 8 of 8 |
| `v1c r3` | 24 of 28 | 0 | 0 | 3 | 1 | inside 13 of 13; crossing 10 of 13; equal 1 of 1 |

No birth lost its ticket to an edge, and none failed to match it.

- **Every birth that lay inside the rule that decided won its ticket**, 42 of 42
  under v1r and 29 of 29 under v1c. Containment orders the newborn above the rule
  it nests in, and no side is needed.
- **The births that crossed it lost some**: v1r's 3 of 27 and v1c's 5 of 45.
  Those that held it lost every one, 1 under v1r and 2 under v1c.
- **Pooled, v1r's births won 67 of 71, and v1c's 70 of 79.**

**The reported points, in the final base.** Each reported ticket is a point the
final base decides right, or not.

| run | reported points | kept | never born | never right | taken back |
|---|---|---|---|---|---|
| `v1r r1` | 26 | 25 | 1 | 0 | 0 |
| `v1c r1` | 35 | 33 | 2 | 0 | 0 |
| `v1r r2` | 26 | 24 | 1 | 1 | 0 |
| `v1c r2` | 26 | 22 | 2 | 2 | 0 |
| `v1r r3` | 26 | 26 | 0 | 0 | 0 |
| `v1c r3` | 31 | 29 | 0 | 2 | 0 |

v1r's final bases kept 75 of their 78 reported tickets, and v1c's 84 of 92. No
base took a kept ticket back.

### The sides against the rule that decided

| run | reported errors | the round listed the rule | the first call: draft above it / below it | the placement answer: above / below | edges against the rule, by the engine's verdict |
|---|---|---|---|---|---|
| `v1r r1` | 26 | 12 | 5 / 0 | 12 / 0 | 9 installed |
| `v1c r1` | 35 | 24 | 0 / 0 | 24 / 0 | 17 installed, 2 refused for closing a cycle |
| `v1r r2` | 26 | 12 | 2 / 0 | 12 / 0 | 8 installed, 3 refused for closing a cycle |
| `v1c r2` | 26 | 17 | 0 / 0 | 16 / 0 | 13 installed |
| `v1r r3` | 26 | 9 | 1 / 0 | 9 / 0 | 8 installed |
| `v1c r3` | 31 | 15 | 0 / 0 | 15 / 0 | 12 installed, 2 refused for closing a cycle |

- **Told the rule, the first call sometimes declared its draft above it**: 8
  times under v1r. v1c's first call is not shown the rule, and never did.
- **The round listed the rule at fewer of v1r's reported errors**: 33 of 78,
  against 56 of 92. v1c's round lists only a rule that neither contains the
  draft nor lies inside it, and v1r's drafts lay inside the rule more often.
- **Every answer that declared a side against the rule put the draft above it.**
  None put it below.
- **The engine installed 25 such edges under v1r and 42 under v1c**, and
  refused 3 and 4 for closing a cycle.

**Citations.** The placement answers cited the manual's identifiers, `H01` to
`H29`, 267 times under v1r and 270 under v1c, and the base's rules 728 and 1,006
times.

### The rarest queue

**Every escalation at a ticket that `H04` or `H05` governs:**

| run | case | governing rule | cause | queue decided | the first call's draft | verdict |
|---|---|---|---|---|---|---|
| `v1r r1` | 257 | `H05` | reported error | `T2_TECHNICAL` | whole | unplaced |
| `v1r r1` | 1432 | `H04` | reported error | `T3_ENGINEERING` | whole | born |
| `v1c r1` | 257 | `H05` | reported error | `T2_TECHNICAL` | whole | born |
| `v1c r1` | 1432 | `H04` | reported error | `T3_ENGINEERING` | cut by one | born |
| `v1c r1` | 1951 | `H04` | reported error | `T2_TECHNICAL` | whole | born |
| `v1r r2` | 954 | `H04` | reported error | `ACCOUNT_MANAGER` | cut by one | born |
| `v1r r2` | 982 | `H04` | conflict | — | cut by one | born |
| `v1r r2` | 1951 | `H04` | reported error | `T2_TECHNICAL` | whole | born |
| `v1c r2` | 954 | `H04` | reported error | `T2_TECHNICAL` | cut by one | unplaced |
| `v1c r2` | 1951 | `H04` | reported error | `T2_TECHNICAL` | cut by one | born |
| `v1r r3` | 710 | `H05` | reported error | `T3_ENGINEERING` | whole | born |
| `v1r r3` | 1432 | `H04` | reported error | `T3_ENGINEERING` | whole | born |
| `v1c r3` | 710 | `H05` | reported error | `T3_ENGINEERING` | whole | born |
| `v1c r3` | 1432 | `H04` | reported error | `T3_ENGINEERING` | cut by one | born |
| `v1c r3` | 1951 | `H04` | reported error | `T2_TECHNICAL` | other | born |

- **`A_O`:** under v1r, 2 of 2, 1 of 2 and 2 of 2, pooled 5 of 6; under v1c, 2
  of 3, 0 of 2 and 1 of 3, pooled 3 of 8. Every first call at those tickets named
  the queue.
- **The queue's recall over its 6,300 points of the space:** v1r's bases 2/3,
  40/63 and 9/10; v1c's 1, 2/15 and 11/15. On the corpus's seven tickets of the
  queue, v1r's bases sent 4, 3 and 7 to it, and v1c's 7, 1 and 6.
- **v1r r1 lost `H05`'s 2,100 points at case 257.** The notice named `R0008`, a
  rule of `T2_TECHNICAL`, and the first call wrote `H05`'s region whole. The
  round listed twelve rules of other queues the draft crosses, the answer left
  `R0038`, another rule of `T2_TECHNICAL`, without a side, and the round refused
  it. No later ticket of `H05` escalated. Under the same draws v1c r1's first
  call at case 257 also wrote the region whole, and it was born.
- **Under run 2's draws no ticket of `H05` escalated**, in either arm, and both
  bases lost its 2,100 points. The transcriber loses them too under those draws.
  v1r r2 lost 200 more under `H04`, and v1c r2 3,360, after its first call at
  case 954 cut the region and the round left it unplaced.
- **Under run 3's draws both whole drafts of v1r r3 were born**, and its base
  still lost 630 of the queue's points under them, 525 under `H05` and 105 under
  `H04`. v1c r3 lost 1,680 under `H04`, whose two first calls cut the region or
  wrote another part of it.

### The function, on both surfaces

| run | `space` | without the keyword | with it | `corpus` | `K-a` | `cover(r)` |
|---|---|---|---|---|---|---|
| `v1r r1` | 0.9798 | 0.9595 | 1.0000 | 1,993 of 2,000 | 7/48 | case 423 |
| `v1c r1` | 0.9786 | 0.9792 | 0.9780 | 1,990 of 2,000 | 4/49 | never |
| `v1r r2` | 0.9579 | 0.9295 | 0.9863 | 1,977 of 2,000 | 1/10 | case 658 |
| `v1c r2` | 0.9223 | 0.8446 | 1.0000 | 1,961 of 2,000 | 11/46 | case 658 |
| `v1r r3` | 0.9868 | 0.9737 | 1.0000 | 1,998 of 2,000 | 4/37 | case 228 |
| `v1c r3` | 0.9199 | 0.9647 | 0.8750 | 1,994 of 2,000 | 4/43 | case 162 |

**Where each base lost its points**, by the causes its rules' tickets met, as
§0's figure 6 reads them:

| run | points lost | under rules whose tickets met a reported error | met other causes only | no ticket escalated |
|---|---|---|---|---|
| `v1r r1` | 2,720 | 2,660 | 40 | 20 |
| `v1c r1` | 2,880 | 2,860 | 0 | 20 |
| `v1r r2` | 5,660 | 2,500 | 1,040 | 2,120 |
| `v1c r2` | 10,440 | 8,320 | 0 | 2,120 |
| `v1r r3` | 1,770 | 1,750 | 0 | 20 |
| `v1c r3` | 10,770 | 10,755 | 0 | 15 |

- **Most of what a base lost lay under rules whose tickets met a reported
  error**, in five runs of six: v1r's 6,910 of 10,150 points, and v1c's 21,935 of
  24,090. v1r r2 is the exception, with `H05`'s 2,100 under no escalated ticket.
- **The largest losses were v1c's.** v1c r3 lost 8,400 of `SECURITY_INCIDENT`'s
  points under `H01`, though three of its later first calls wrote that region
  whole and were born. Its first call at case 44, the first of the queue's
  tickets to escalate, had cut it. v1r r3's first call there cut it too, and its
  base lost none of them. v1c r2 lost 3,360 under `H04`, 1,680 under `H08`, 1,280
  under `H13` and 1,040 under `H14`.

**The recall of the eight queues over the space:**

| run | `T1_GENERAL` | `T2_TECHNICAL` | `T3_ENGINEERING` | `BILLING_SPECIALIST` | `SECURITY_INCIDENT` | `ACCOUNT_MANAGER` | `ONCALL_ESCALATION` | `SELF_SERVICE_DEFLECT` |
|---|---|---|---|---|---|---|---|---|
| `v1r r1` | 0.9962 | 0.9989 | 1.0000 | 1.0000 | 1.0000 | 0.9659 | 0.6667 | 1.0000 |
| `v1c r1` | 0.9962 | 0.9978 | 0.8460 | 1.0000 | 0.9706 | 0.9976 | 1.0000 | 1.0000 |
| `v1r r2` | 0.9962 | 0.9946 | 0.8460 | 1.0000 | 0.9833 | 0.9367 | 0.6349 | 1.0000 |
| `v1c r2` | 0.9962 | 0.9412 | 0.9413 | 1.0000 | 1.0000 | 0.8589 | 0.1333 | 1.0000 |
| `v1r r3` | 0.9962 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.9319 | 0.9000 | 1.0000 |
| `v1c r3` | 0.9971 | 1.0000 | 0.9218 | 1.0000 | 0.8333 | 1.0000 | 0.7333 | 0.9919 |

### The placement rounds, the drafts and the edges

| run | rounds sent | rounds not sent | rules of another queue met | rules listed | left out: inside / containing / governed | answers unplaced | `refused(r)` |
|---|---|---|---|---|---|---|---|
| `v1r r1` | 47 | 4 | 260 | 212 | 7 / 20 / 21 | 7 | 7/58 |
| `v1c r1` | 60 | 2 | 481 | 384 | 10 / 33 / 54 | 9 | 9/65 |
| `v1r r2` | 51 | 0 | 434 | 344 | 11 / 31 / 48 | 3 | 3/56 |
| `v1c r2` | 49 | 0 | 398 | 320 | 15 / 18 / 45 | 6 | 1/10 |
| `v1r r3` | 43 | 1 | 278 | 233 | 2 / 21 / 22 | 6 | 1/8 |
| `v1c r3` | 50 | 2 | 543 | 377 | 38 / 51 / 77 | 2 | 2/57 |

- **Every unplaced answer left a crossing rule without a side.** The validator
  refused one draft, in v1c r3, for a condition written twice.
- **By the length of the list**, unplaced of the rounds: under v1r, 5 of 38 lists
  of one rule, 4 of 55 of two to five, 4 of 27 of six to ten and 3 of 21 longer;
  under v1c, 2 of 25, 3 of 55, 8 of 49 and 4 of 30.
- **The drafts.** 161 of v1r's 162 first-call drafts named the right queue, and
  179 of v1c's 182. v1r's runs bore 51, 53 and 42 rules, and v1c's 56, 54 and 54.

| run | births | their governing rule's region whole | cut by one rule | other | wrong queue | edges installed | refused for closing a cycle | outside the neighbourhood |
|---|---|---|---|---|---|---|---|---|
| `v1r r1` | 51 | 16 | 11 | 23 | 1 | 165 | 1 | 6 |
| `v1c r1` | 56 | 26 | 15 | 14 | 1 | 312 | 16 | 4 |
| `v1r r2` | 53 | 27 | 8 | 18 | 0 | 284 | 29 | 10 |
| `v1c r2` | 54 | 20 | 18 | 15 | 1 | 268 | 4 | 22 |
| `v1r r3` | 42 | 21 | 11 | 10 | 0 | 207 | 8 | 2 |
| `v1c r3` | 54 | 25 | 16 | 12 | 1 | 334 | 14 | 1 |

**The edges refused for closing a cycle**, read over the space at the end of
the run: of v1r's 38, 13 pointed at the pair's better rule, 14 at the worse and
11 at neither ever right; of v1c's 34, 24, 7 and 3, two of those three ties.
Without the keyword, v1c's read 12, 7 and 15. No refused edge joined two rules
of one queue.

**The direction of the placed edges**, as `RL-e` read it, over the strict pairs:

| arm | units | declared: strict pairs right | declared, by older rule | ranking: strict pairs right | ranking, by older rule | difference |
|---|---|---|---|---|---|---|
| v1c | 107 | 335 of 394 | 0.8772 | 357 of 394 | 0.9342 | −0.0570 |
| v1r | 92 | 295 of 350 | 0.8530 | 322 of 350 | 0.9236 | −0.0706 |

A fixed ranking of the queues pointed the pairs better than the declarations,
in both arms, as it did in `PLAN_REASONED_LOOP.md`'s runs (`RL-e` refuted).

### The channel's reports

| run | impasses | conflicts | wrong decisions | reported | reported and escalated | not reported |
|---|---|---|---|---|---|---|
| `v1r r1` | 32 | 0 | 42 | 26 | 26 | 16 |
| `v1c r1` | 23 | 7 | 69 | 35 | 35 | 34 |
| `v1r r2` | 25 | 5 | 58 | 26 | 26 | 32 |
| `v1c r2` | 29 | 5 | 55 | 26 | 26 | 29 |
| `v1r r3` | 22 | 0 | 46 | 26 | 26 | 20 |
| `v1c r3` | 22 | 4 | 56 | 31 | 31 | 25 |

v1r's bases decided wrongly 146 times over the three runs, and v1c's 180. Every
report escalated.

### Each run beside the transcriber, and beside the earlier periods

| run | escalations, the run / the transcriber | calls | `space` | `ONCALL_ESCALATION` recall |
|---|---|---|---|---|
| `v1r r1` | 58 / 23 | 105 / 42 | 0.9798 / 0.9999 | 2/3 / 1 |
| `v1c r1` | 65 / 23 | 125 / 42 | 0.9786 / 0.9999 | 1 / 1 |
| `v1r r2` | 56 / 22 | 107 / 40 | 0.9579 / 0.9842 | 40/63 / 2/3 |
| `v1c r2` | 60 / 22 | 109 / 40 | 0.9223 / 0.9842 | 2/15 / 2/3 |
| `v1r r3` | 48 / 23 | 91 / 42 | 0.9868 / 0.9999 | 9/10 / 1 |
| `v1c r3` | 57 / 23 | 107 / 42 | 0.9199 / 0.9999 | 11/15 / 1 |

**Beside the earlier periods**, run for run under the same draws, across dates.
`PLACEMENT`, `WHOLE` and `IMPASSE` are the v1c runs of `PLAN_PLACEMENT.md`,
`PLAN_WHOLE.md` and `PLAN_IMPASSE.md`, and `IMPASSE v1n` that plan's notice arm.

| draws | statistic | `PLACEMENT` | `WHOLE` | `IMPASSE` | `IMPASSE v1n` | this v1c | this v1r |
|---|---|---|---|---|---|---|---|
| run 1's | `space` | 0.9674 | 0.9192 | 0.9856 | 0.9393 | 0.9786 | 0.9798 |
| run 2's | `space` | 0.9683 | 0.9160 | 0.9580 | 0.9455 | 0.9223 | 0.9579 |
| run 3's | `space` | 0.9510 | 0.9222 | 0.8201 | 0.9560 | 0.9199 | 0.9868 |
| run 1's | `oncall` | 8/15 | 11/15 | 19/21 | 1/3 | 1 | 2/3 |
| run 2's | `oncall` | 128/315 | 2/3 | 32/63 | 32/63 | 2/15 | 40/63 |
| run 3's | `oncall` | 1/15 | 1 | 116/315 | 208/315 | 11/15 | 9/10 |
| run 1's | `whole_X` | 2/5 | 4/21 | 5/11 | 6/25 | 2/5 | 7/23 |
| run 2's | `whole_X` | 4/13 | 6/25 | 6/23 | 7/20 | 6/23 | 11/21 |
| run 3's | `whole_X` | 12/35 | 21/38 | 4/27 | 1/4 | 8/21 | 7/22 |
| run 1's | `win_E` | 29/35 | 33/52 | 30/31 | 7/8 | 26/29 | 22/23 |
| run 2's | `win_E` | 25/27 | 7/8 | 23/26 | 1 | 10/11 | 7/8 |
| run 3's | `win_E` | 9/11 | 3/4 | 8/9 | 1 | 6/7 | 1 |
| run 1's | `A_O` | 1 of 3 | 1 of 3 | 1 of 3 | 0 of 3 | 2 of 3 | 2 of 2 |
| run 2's | `A_O` | 0 of 2 | 1 of 1 | 0 of 2 | 0 of 2 | 0 of 2 | 1 of 2 |
| run 3's | `A_O` | 0 of 3 | 2 of 3 | 0 of 3 | 2 of 3 | 1 of 3 | 2 of 2 |

- **v1r r3's base decided more of the space than any of the five runs beside
  it under run 3's draws.** v1r r1's was 0.0058 below the best of them under run
  1's, and v1r r2's 0.0104 below under run 2's.
- **None of the six runs under run 2's draws passed two thirds of the rarest
  queue**, v1r r2 included: no ticket of `H05` escalates under them.
- **v1r's first calls at the queue's reported errors were whole in 5 of 6**,
  where each of the five arms beside it was whole in at most 4 of 7, pooled.

**Beside `PLAN_DECIDED.md`'s `d` answers**, at the tickets both asked. That plan
asked the rule notice alone, twice a ticket, at 110 tickets of `PLAN_HALVES.md`'s
design, each with one drawn error. v1r's runs met those tickets at 37 reported
errors: 12, 11 and 14. At 5 of them the loop's first call sent the same prompt,
byte for byte. The loop's first calls there were whole at 23 of the 37, and
`PLAN_DECIDED.md`'s `d` answers at the same tickets at 50 of 74.

### The online figures

| run | rules | escalations | coverage | reuse | end to end | silent errors | `prop` | not born | dead |
|---|---|---|---|---|---|---|---|---|---|
| `v1r r1` | 51 | 58 | 0.9840 | 0.9412 | 0.9760 | 0.0081 | 0.9828 | 7 | 3 |
| `v1c r1` | 56 | 65 | 0.9850 | 0.8571 | 0.9680 | 0.0173 | 0.9846 | 9 | 8 |
| `v1r r2` | 53 | 56 | 0.9850 | 0.8491 | 0.9690 | 0.0162 | 1.0000 | 3 | 8 |
| `v1c r2` | 54 | 60 | 0.9830 | 0.8519 | 0.9680 | 0.0153 | 0.9833 | 6 | 8 |
| `v1r r3` | 42 | 48 | 0.9890 | 0.9524 | 0.9790 | 0.0101 | 1.0000 | 6 | 2 |
| `v1c r3` | 54 | 57 | 0.9870 | 0.8333 | 0.9740 | 0.0132 | 0.9825 | 3 | 9 |

### What the verdicts say

§0 said how the rows read together. They came out as four of its readings.

- **`RP-e` holds and `RP-f` is refuted: the notice writes the region, and the
  loop loses it.** §0 asked whether the round refused the whole drafts, or later
  births took their points.
  - **Each, once.** In v1r r1 the round refused the whole draft of `H05` for a
    rule of another queue left without a side. In v1r r3 both whole drafts were
    born, and the base lost 630 of the queue's points under them all the same.
  - **And a third way, the supply.** Under run 2's draws no ticket of `H05`
    escalated, in either arm, and no text sent at a reported error can write
    what no ticket reports.
  - **It is thin both ways.** v1c r2 kept 2/15 of the queue, and in place of
    v1c's median it would have made the row hold. So would v1r r3's 9/10 in
    place of v1r's.
- **`RP-c` holds and `RP-d` holds: the notice moves the function in the loop**,
  which the impasse notice did not (`IM-c` refuted). It holds thinly. Under run
  1's draws the arms decided the same space within 0.0012. The gain lay where
  v1c's bases lost large regions: 8,400 points under `H01` in v1c r3, and 3,360
  under `H04`, 1,680 under `H08`, 1,280 under `H13` and 1,040 under `H14` in v1c
  r2. No v1r base lost more than 2,100 under one rule.
- **`RP-a` is refuted: a notice that moved the region asked alone did not in the
  loop.** §0 asked whether the mix of relations, the period or the draws took
  it.
  - **Not the mix.** Most rules that decided crossed the region in both arms,
    66 of v1r's 78 and 76 of v1c's 92, and `RP-a` reads only those.
  - **What the notice did there was nest.** Shown a crossing rule, the first call
    wrote the part of the region the rule covers, and not the region.
  - **The draws are as wide as the effect.** Pair by pair the gap ran from −0.0957
    to 0.2629, and pooled it was 0.0274.
  - **[NOTE 2026-12-03, later] Read POST-RUN, the arms' tickets differ, and at
    its own the notice beat v2b's paragraph.** At v1r's crossing tickets the
    notice wrote the part whole a tenth more often than v2b's paragraph draws
    there, and v1c's crossing errors fell at tickets where v2b's paragraph writes
    it whole more often. *Why the loop's first call nests in a crossing rule*,
    below.
- **`RP-b` holds: the notice moved births into the rule that decided, and they
  won their tickets.** §0 had read a hold as births moved from holding the rule
  to nesting in it. What moved was the births that crossed it: under v1r 27 of
  71, under v1c 45 of 79. Every birth inside the rule won.

### What Stage C does not settle

- **Why the loop's first call nests in a crossing rule.** Asked alone, at
  `PLAN_DECIDED.md`'s tickets, the rule notice wrote the region whole more often
  where the rule crosses it. In the loop it wrote the part of the region the
  rule covers. The notes and the reasoning are recorded whole, and no stage codes
  them. Free on the records.

  **[NOTE 2026-12-03, later] Read POST-RUN: as asked alone, but at narrow
  rules.** No rule that crosses the region holds the governing rule's part, so
  every nest in one is a cut. Where the rule covers a quarter of the part or
  more, the loop's first call nested and wrote the part whole as the asks did.
  Where it covers less, it nested more and wrote the part whole less, and so it
  did at the same tickets and at the five prompts the asks sent byte for byte.
  *Why the loop's first call nests in a crossing rule*, below.
- **Why v1r r1's answer at case 257 left `R0038` without a side.** The notice had
  named another rule of `T2_TECHNICAL`. The answer's reasoning is in the record.
  Free.
- **What took the rarest queue's points from v1r r3's whole births**, and
  `SECURITY_INCIDENT`'s 8,400 from v1c r3's base, after their regions were
  written. `impasse/lost.py` read such losses by way, pair and edge. Free.

  **[NOTE 2026-12-03] Its second half read POST-RUN.** `SECURITY_INCIDENT`'s 8,400
  points are the enterprise tier's of severity 3 and 4, left in a conflict. A
  rule of `T2_TECHNICAL` born at case 394 crosses the three whole rules v1c r3
  wrote later, and the engine refused each one's side over it for closing a
  cycle. *One thing Stage C left free*, below. The first half, v1r r3's rarest
  queue, is still to read.
- **Whether the gain in the function is the notice's or the draws'.** It rests on
  v1c r2's and v1c r3's losses. *"One ticket's draw can carry a pair, and so a
  median"* (`IDEAS.md`, *What `PLAN_IMPASSE.md` opens*). Pooling the draws the
  records hold of the same prompts would say how often each arm's first call
  cuts where those losses lie. Free.

  **[NOTE 2026-12-03] Read POST-RUN: under run 3's draws the notice's, under
  run 2's part notice, part draw, part round.** v1c r3's loss traces to case 19,
  where v2b's paragraph drew a cut 21 times in 22 and the notice drew `H03`
  whole 4 times in 5. Of v1c r2's, one first-call draw, at case 1318, cost 1,680
  points, and the round refused two drafts v1r r2's kept. The row does not rest
  on a draw the records can name. *One thing Stage C left free*, below.
- **The rarest queue's supply under run 2's draws.** No ticket of `H05`
  escalates under them, so no text sent at an escalation reaches that third of
  the queue. A trigger that reads more of the truth would, as
  `PLAN_REASONED_LOOP.md`'s error arm did. Calls.

---

## One thing Stage C left free — POST-RUN

**Asked for by Sergi on 2026-12-03, after he was told what the project leaves
open.** *What Stage C does not settle*, above, names whether the gain in the
function is the notice's or the draws', its fourth item. This reading answers it
on the records alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m reported.gain`, on 2026-12-03,
on the branch of #327.
- **The expectation came first.** `1313865` on `main` carries `reported/gain.py`
  and its five clauses, written and committed before the reading ran.
- **It ran first from `77c7a93`**, `1313865` on `main`, and printed the verdicts
  below. Its record was committed alone, as `115fe01` on `main`.
- **The module then gained a part read after that run**, in `8ed166d`, `e057c3e`
  on `main`: where the notice parted the runs, and the two prompts there. It
  carries no expectation, and no clause was changed. The reading ran again from
  `8ed166d` and printed the same verdicts. Apart from `_env` and that part, the
  two records are the same, key for key.
- **The second record was committed alone**, as `c341052` on `main`, and this
  section reads it.
- **On #327's branch the seven commits were `77c7a93`, `bf1ca66`, `8ed166d`,
  `c7c16ef`, `0cd23e0`, `aaa9159` and `918ef91`.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`, and the GitHub
  API names #327 behind the seven `main` commits.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `f7694ed3ae6d3bc4`.
- **The record is [`gain.json`](gain.json).** Its five gates passed:
  - every run's final base, replayed, decides Stage C's `space(B)`, and every
    rule of it was born of its escalation's first-call draft;
  - in every pair the gain less the loss is Stage C's difference in
    `space(B)`, and in every run the ways partition every queue's points;
  - the notice is where the records say, each naming the record's decision and
    the rule as the record keeps it. `v`'s bytes are one under every builder
    that sent them. The asks' and the bridge's digests are their builders', and
    `PLAN_DECIDED.md`'s arm `d` is the notice filled with its frozen error, byte
    for byte;
  - every record pooled kept this plan's request, no answer pooled was served by
    another provider, and every first call of the six runs is its escalation's
    round 0, asked once;
  - the six runs' first-call classes are Stage C's, case by case.

### F. Whether the gain in the function is the notice's or the draws'

**What it reads.** Run `k` of either arm reads the same draws, so v1c r`k` and
v1r r`k` are a pair. Their first calls are sent the same messages everywhere but
at v1r's reported errors, where v1r's carried the notice.
- **The gain** under run `k`'s draws is the points of the space v1r r`k`'s base
  decides right and v1c r`k`'s does not, and **the loss** the converse.
- **A point's holders** are the rules of its true queue undefeated on it in the
  run that decides it right, and **its takers** the rules of other queues
  undefeated on it in the run that does not.
- **Each holder and taker is classed by its birth against the other run.** *The
  notice*: its ticket escalated in both runs, and the two first calls were sent
  different messages, v1r's carrying the notice. *Drawn*: the same messages,
  another draft. *Drawn alike*: the same messages and the same draft. *One run
  alone*: its ticket escalated in its run and not in the other.
- **A birth drawn alike parts nothing.** A point's parting births are its
  holders and takers of the other three classes, and the notice is *among* them
  when one of them is of the notice.
- **The draws** pooled are every answer, in seven plans' records under this
  plan's request, to one of the two prompts the six runs sent at a first call:
  2,205 of `v`'s bytes and 333 of the notice. Three kept after a retry for a
  failed parse were left out.

**The gap, pair by pair.** The gain less the loss is Stage C's difference in
`space(B)`, in points.

| draws | the gain | the loss | the gain less the loss | Stage C's difference |
|---|---|---|---|---|
| run 1's | 2,780 | 2,620 | 160 | 1/840 |
| run 2's | 6,600 | 1,820 | 4,780 | 239/6720 |
| run 3's | 10,755 | 1,755 | 9,000 | 15/224 |

**Where the gain lies, and how v1c lost it.** The parts that hold it, and the
ways v1c's base leaves its points:

| draws | the gain's parts | in v1c's base: conflict | unwritten | outranked by an edge | by containment |
|---|---|---|---|---|---|
| run 2's | `H04` 3,160, `H08` 1,680, `H13` 1,280, `H18` 480 | 480 | 3,160 | 1,560 | 1,400 |
| run 3's | `H01` 8,400, `H04` 1,680, `H06` 640, `H26` 35 | 9,240 | 1,320 | 35 | 160 |

**By the births that parted the runs**, as the clauses read them:

| draws | the gain | the notice alone | drawn | the path | downstream | mixed, the notice and one run alone | the notice among | one run alone among |
|---|---|---|---|---|---|---|---|---|
| run 1's | 2,780 | 740 | 0 | 640 | 0 | 1,360 | 2,140 | 2,000 |
| run 2's | 6,600 | 3,160 | 0 | 480 | 0 | 2,960 | 6,120 | 3,440 |
| run 3's | 10,755 | 1,000 | 0 | 35 | 0 | 9,720 | 10,720 | 9,755 |

Under run 1's draws 40 more points were mixed of the notice and a birth drawn.

- **No birth drawn parts the runs on run 2's or run 3's gain.** Wherever the two
  runs sent the same messages at a birth that stands there, they drew the same
  rule.
- **The notice is among the parting births on 6,120 of run 2's 6,600 points,
  and on every point of `H04`'s 3,160** (G1 holds). Under run 3's draws it is
  among them on 10,720 of 10,755, and on every point of `H01`'s 8,400 (G2, the
  bet, fails).
- **A birth of one run alone is among them on 3,440 of run 2's points and
  9,755 of run 3's** (G3 holds).

### Where the notice parted the runs, and the two prompts there — added after the first run

**A birth of the notice says where the notice was sent, not what it did.** The
two runs sent different messages at its ticket, and one prompt's draw is wide.
So this part, read after the first run, splits every birth of the notice by
whether the other run's first call drew the same draft. A birth of the notice
drawn alike parts nothing, as a birth drawn alike does. It also reads the two
prompts' draws at the tickets where the notice parted the runs.

**Recounted so:**

| draws | the gain | the notice alone | the path | downstream | mixed | the notice among | births of the notice: another draft / drawn alike |
|---|---|---|---|---|---|---|---|
| run 2's | 6,600 | 1,880 | 1,960 | 1,280 | 1,480 | 3,360 | 4 / 3 |
| run 3's | 10,755 | 1,000 | 8,435 | 0 | 1,320 | 2,320 | 3 / 2 |

- **Under run 3's draws, `H01`'s 8,400 points are the path's.** At case 1264 both
  runs drew `SECURITY_INCIDENT`'s region whole, the same rule, so that birth parts
  nothing. What stands on the points in v1c r3 and not in v1r r3 is a rule of
  `T2_TECHNICAL` born at case 394, which escalated in v1c r3 alone.
- **Under run 2's draws, 1,280 of `H04`'s points are downstream.** At case 954
  both runs drew the same cut of `H04`'s region, and v1c r2's round left it
  unplaced where v1r r2's kept it.

**Why `H01`'s points were lost in v1c r3, and kept in v1r r3.**
1. **Case 19**, a ticket of `H03`, was a reported error in both runs. Under the
   notice, v1r r3's first call drew `has_security_keyword eq True` for
   `T2_TECHNICAL`: `H03` as the manual writes it. v1c r3's drew
   `has_security_keyword eq True AND customer_tier eq free AND severity gte 3`,
   a cut by one rule.
2. **Case 394**, another ticket of `H03`, at the pro tier, was decided right in
   v1r r3 by that rule. In v1c r3 the base sent it to `T1_GENERAL`, the draw
   reported it, and the first call drew `has_security_keyword eq True AND severity
   gte 3`. That rule crosses `SECURITY_INCIDENT`'s region on the keyword's
   business and enterprise tickets of severity 3 and 4.
3. **v1c r3 wrote `H01`'s region whole three times**, at cases 1264, 1704 and
   1802, and each was born. Each answer declared its rule above the rule of case
   394, as the policy orders them, and the engine refused all three edges for
   closing a cycle.
4. **A rule born at case 1998, for the business tier alone, was declared above it
   too, and that edge was installed.** So the business tier's points there were
   decided right, and the enterprise tier's stayed in a conflict: the gain's
   8,400 points in `H01`'s part.
5. **In v1r r3 no rule of another queue stands on them.** Its rule of case 1264
   lies inside the rule of case 19, so containment orders it above with no side
   declared.

**The two prompts at the tickets where the notice parted the runs.** Each row
counts the draws of `v`'s bytes at the ticket, which v1c sent, and of the notice
at the ticket, whatever decision it named, which v1r sent. *As wanted* counts
the draws of the queue in question whose extension holds the points named.

| draws | ticket | what it holds | v1c's draft | v1r's draft | `v`'s draws | whole | v1c's draft | v1r's draft | as wanted | the notice's draws | whole | v1c's draft | v1r's draft | as wanted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run 3's | 19 | case 394, which the rule v1r r3 drew there decided right | a cut by one | whole | 22 | 0 | 21 | 0 | 0 | 5 | 4 | 1 | 4 | 4 |
| run 3's | 1432 | 1,680 of the gain, `H04`'s | a cut by one | whole | 31 | 5 | 24 | 5 | 5 | 8 | 7 | 1 | 7 | 7 |
| run 2's | 1318 | 1,680 of the gain, `H08`'s, held by v1r's draft and taken by v1c's | of the wrong queue | whole | 12 | 0 | 1 | 0 | 10 | 4 | 1 | 0 | 1 | 4 |
| run 2's | 1964 | 1,280 of the gain, `H13`'s | a cut by one, unplaced | whole | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |

Of the 31 draws at case 1432 under `v`, 30 named the right queue. At case 1318
the queue in question is `T2_TECHNICAL`, the governing rule's, and 10 of `v`'s 12
draws there named it.

- **At case 19, v2b's paragraph drew v1c's cut in 21 of its 22 draws, and never
  a rule that covers case 394.** The notice drew the whole keyword in 4 of its 5.
  Three of those are v1r's own bytes, which the smoke run and v1r r2 sent there
  too.
- **At case 1432, v2b's paragraph wrote `H04`'s region whole in 5 of its 30
  right-queue draws, and the notice in 7 of 8.**
- **At case 1318, v1c r2 drew a rule of `T3_ENGINEERING`, the wrong queue.** No
  other of v2b's paragraph's 12 draws there named it. 10 named the governing
  queue, each holding the 1,680 points, and one named no valid rule. That part of
  the gain is a draw.
- **At case 1964 each pool is the run's own answer**, and says nothing of a draw.
  v1c r2's draft there held the 1,280 points too, and its round left it
  unplaced.

**The conflicts the gap's points stand in.** Under run 3's draws `H04`'s 840
points left in a conflict in v1c r3 lie between a rule of `ONCALL_ESCALATION`
born at case 1951 and one of `T2_TECHNICAL` born at case 851. The edge the first
declared over the second was refused for closing a cycle. Under run 1's draws the
three conflicts on `H01`'s points were refused edges too.

### The parts' own tickets

`IDEAS.md`'s measure: how often each arm's first call writes the part whole
where the losses lie. A first call's pool is every draw of its prompt, `v`'s
bytes, or the notice at its ticket whatever decision it named. A run's mean
weighs its first calls at the part's tickets alike.

| draws | part | v1c's first calls: case, cause, pool whole | v1c's mean | v1r's first calls | v1r's mean | v1r less v1c |
|---|---|---|---|---|---|---|
| run 3's | `H01` | 44 error 5/20, 1264 error 4/13, 1704 conflict 3/10, 1802 conflict 5/10, 1998 conflict 7/8 | 0.4465 | 44 error 3/4, 1264 error 3/3 | 0.8750 | **0.4285** |
| run 2's | `H04` | 954 error 11/25, 1951 error 11/35 | 0.3771 | 954 error 5/7, 982 conflict 2/20, 1951 error 3/7 | 0.4143 | **0.0371** |
| run 3's | `H04` | 1432 error 5/30, 1951 error 11/35 | 0.2405 | 1432 error 7/8 | 0.8750 | 0.6345 |

At `H08`'s and `H13`'s tickets under run 2's draws, v1r r2's mean less v1c r2's
is 0.0721 and 0.

- **At `H01`'s tickets the notice wrote the region whole far more often** (G4
  fails). But v1c r3 wrote it whole three times there and still lost it, to the
  rule of case 394.
- **At `H04`'s tickets under run 2's draws, the notice's pools were more often
  whole** (5/7 and 3/7, against 11/25 and 11/35). v1r r2's conflict at case 982,
  sent v2b's paragraph, drew it whole in 2 of 20, and v1r r2's mean cleared v1c
  r2's by 0.0371 (G5 fails).

### The expectation

| clause | what it says | the reading | verdict |
|---|---|---|---|
| G1 | the notice among the parting births on at least half of run 2's gain in `H04`'s part | 3,160 of 3,160 | **holds** |
| G2 | the notice among them on less than half of run 3's gain in `H01`'s part | 8,400 of 8,400 | **fails** |
| G3 | a birth of one run alone among them on at least half of each of run 2's and run 3's gain | 3,440 of 6,600 and 9,755 of 10,755 | **holds** |
| G4 | v1r r3's mean share whole at `H01`'s tickets less v1c r3's below 1/10 | 0.4285 | **fails** |
| G5 | v1r r2's mean share whole at `H04`'s tickets less v1c r2's at least 1/10 | 0.0371 | **fails** |

**The drafter expected all five to hold, and two did.** It trusted G1 most, and
G1 held. Its bet was G2, and G2 failed: the notice is among the parting births
on every point of `H01`'s gain, and, read after the run, it is what parted
them, two steps up, at case 19. G4 failed too: at `H01`'s tickets the notice
wrote the region whole far more often. G5 failed on a conflict v1r r2 met at
`H04`'s tickets, sent v2b's paragraph.

### What it says

- **Under run 3's draws the gain is the notice's.** Its 8,400 points of `H01`
  trace to case 19, where v2b's paragraph drew a cut 21 times in 22 and the
  notice drew `H03` whole 4 times in 5. Its 1,680 points of `H04` lie under the
  region the notice wrote whole at case 1432, which v2b's paragraph wrote whole
  5 times in 30. At case 19 v2b's paragraph never drew the notice's way, and at
  case 1432 one time in six.
- **Under run 2's draws it is part notice, part draw, part round.** `H08`'s 1,680
  points, a quarter of the gain, are a draw: at case 1318 v1c r2 drew the wrong
  queue, which v2b's paragraph drew in no other of its 12 draws there. Two parts
  are the round's. At case 954 both runs drew the same cut of `H04`'s region,
  and at case 1964 v1c r2's draft held the gain's points of `H13`'s part, as v1r
  r2's did. v1c r2's round left both unplaced, and v1r r2's kept them. The
  notice wrote `H04`'s region whole at case 1951.
- **The row.** `RP-c` holds while v1c's median base decides at most 130,336
  points of the space. v1c r2's decided 6,376 fewer, and v1c r3's 6,706 fewer,
  and either one above the line would have refuted the row. v1c r3's loss is the
  notice's. Of v1c r2's, the pools name one first-call draw, at case
  1318, worth 1,680 points. The rounds that refused v1c r2's drafts were not
  draws of one prompt: the two runs' rounds were sent different lists. So the
  row does not rest on a draw the records can name. It still rests on three runs
  an arm, and run 3's pair parted at two tickets.
- **Where the notice wrote a default whole, the rules it should lose to nested in
  it.** `has_security_keyword eq True` for `T2_TECHNICAL` holds every rule that
  reads the keyword, so a rule of `SECURITY_INCIDENT` that reads it lies inside
  it, and containment orders it above with no side declared. The cut v2b's
  paragraph drew left the rest of `H03`'s part to a later rule that kept severity
  and dropped the tier. That rule crossed them, and needed edges the engine
  refused.

### What it does not settle

- **Why the engine refused v1c r3's three sides over the rule of case 394, and
  kept the fourth.** Each declared the policy's order. The three whole rules
  closed a cycle, and the business tier's rule of case 1998 did not. Through
  which rules, as `ranked/refusals.py` reads a refused edge, is free on the
  records.
- **Why v1c r2's round refused at case 954 the cut v1r r2's kept.** The two
  bases differed by then, and so did the lists their rounds sent. Free.
- **Whether the notice at `H03`'s tickets writes the whole keyword where no loop
  run sent it.** Its 5 draws at case 19 are all the records hold there. Calls.

---

## Why the loop's first call nests in a crossing rule — POST-RUN

**Asked for by Sergi on 2026-12-03, after he was told what the project leaves
open.** *What Stage C does not settle*, above, names why the loop's first call
nests in a crossing rule, its first item. This reading answers it on the records
alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m reported.nest`, on 2026-12-03,
on the branch of #329.
- **The expectation came first.** `0fff5f5` on `main` carries `reported/nest.py`
  and its five clauses, written and committed before the reading ran.
- **It ran first from `f4f4e43`**, `0fff5f5` on `main`, and printed the verdicts
  below. Its record was committed alone, as `b34bc4d` on `main`.
- **The module then gained a part read after that run**, in `a2a9045`, `deef9ae`
  on `main`: the same prompts, the notice at the ticket, and how much of the
  part the rule covers. It carries no expectation, and no clause was changed.
  The reading ran again from `a2a9045` and printed the same verdicts. Apart from
  `_env` and that part, the two records are the same, key for key.
- **The second record was committed alone**, as `4e5269d` on `main`, and this
  section reads it.
- **On #329's branch the seven commits were `f4f4e43`, `4a0652c`, `a2a9045`,
  `8d422f1`, `d9743da`, `8d1ca5f` and `2e97bad`.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`, and the GitHub
  API names #329 behind the seven `main` commits.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `48edf9d9a57329dc`.
- **The record is [`nest.json`](nest.json).** Its five gates passed:
  - every first call at a reported error of the six runs, rebuilt, is Stage C's,
    and each run's crossing counts are its `whole_X` counts;
  - every frozen rule of `PLAN_DECIDED.md` stands against its region as that
    plan's Stage A says, and its arms `d` and `v`, at the crossing tickets and
    against the rule, are its Stage C's;
  - the notice is where the records say, arm `d` is the notice filled with its
    frozen error, `v`'s bytes are one under every builder, and the asks' digests
    are their builders';
  - every record pooled kept this plan's request, no answer pooled was served by
    another provider, and every first call of the six runs is its escalation's
    round 0, asked once;
  - the parts partition the space, every ticket read lies in its governing
    rule's part, every rule that decided meets that part, and no whole draft
    lies inside a rule that cuts it.

### N. Why the loop's first call nests in a crossing rule

**What it reads.** v1r's first call at a reported error is arm `d`'s prompt
with the loop's decision in place of the frozen one, under one model, request
and provider. What can part the loop from the asks is the ticket, the rule the
notice names, and the draw.
- **A crossing first call** is a right-queue first-call draft at a reported
  error whose rule that decided crosses the governing region: `whole_X`'s 66
  under v1r and 74 under v1c. **A crossing answer** is a right-queue answer of
  `PLAN_DECIDED.md`'s two passes at a ticket whose frozen rule crosses the
  region: `DE-f`'s 124 under arm `d` and 121 under arm `v`.
- **The part** is the governing rule's region less every earlier listed rule's,
  and a draft is whole when it names the rule's queue and holds the part.
- **A nest** is a draft strictly inside the rule that decided. It holds no point
  the rule lacks, so it is whole only where the rule holds the part.
- **v2b's paragraph's pool at a ticket** is every draw of its bytes there, in the
  records `reported/gain.py` pools. It hides the base, so its bytes at a ticket
  are one under every base.

**No rule that crosses the region holds the part**, in any of the four
populations: every one cuts it. So every nest in a crossing rule is a cut, and
no nest was whole. Every draft at a crossing rule lay inside the rule or crossed
it, and every whole draft crossed it.

| population | crossing | whole | nest | exactly the region cut by the rule | cross the rule | of them whole |
|---|---|---|---|---|---|---|
| v1r's first calls | 66 | 25, 0.3788 | 34, 0.5152 | 30 | 32 | 25 |
| v1c's first calls | 74 | 26, 0.3514 | 20, 0.2703 | 17 | 54 | 26 |
| arm `d`'s answers | 124 | 63, 0.5081 | 54, 0.4355 | 47 | 70 | 63 |
| arm `v`'s answers | 121 | 41, 0.3388 | 31, 0.2562 | 22 | 90 | 41 |

- **Told the rule, the loop nested about as often as asked alone**: 34 of 66
  against 54 of 124 (N1 holds). Run by run, v1r's nested 12 of 23, 9 of 21 and
  13 of 22, and v1c's 7 of 30, 6 of 23 and 7 of 21.
- **Told the rule, a draft that leaves it mostly writes the part whole**: 25 of
  32 in the loop, 63 of 70 asked alone. v2b's paragraph, which is not shown the
  rule, wrote the part whole in about half of its drafts that cross it, 26 of 54
  and 41 of 90.
- **So the loop's lower share has two parts**: it nested a little more, and its
  drafts that left the rule were whole less often.

**Where the rule covers less than a quarter of the part, and only there.** By the
share of the part's points the rule that decided holds:

| the rule covers of the part | v1r: first calls | nest | whole | arm `d`: answers | nest | whole |
|---|---|---|---|---|---|---|
| below 1/4 | 39 | 19 | 14 | 68 | 23 | 40 |
| 1/4 to 1/2 | 15 | 9 | 5 | 30 | 18 | 10 |
| 1/2 to 3/4 | 9 | 4 | 5 | 18 | 10 | 8 |
| 3/4 or more | 3 | 2 | 1 | 8 | 3 | 5 |

- **Where the rule covers a quarter of the part or more, the loop and the asks
  are one.** They nested at 15 of 27 and 31 of 56, and wrote the part whole at 11
  of 27 and 23 of 56.
- **Where it covers less, they part.** The loop nested at 19 of 39 and the asks
  at 23 of 68; the loop wrote the part whole at 14 of 39, and the asks at 40 of
  68.
- **On the mean, the rules cover about a quarter of the part in both**: 0.2607
  in the loop, 0.2756 asked alone.

**By whether the base held, at the error, a rule of the ticket's queue that
matched it** (`PLAN_DECIDED.md`'s figure 5):

| the base | v1r: first calls | whole | nest | arm `d`: answers | whole | nest |
|---|---|---|---|---|---|---|
| held one | 21 | 8 | 11 | 46 | 14 | 27 |
| held none | 45 | 17 | 23 | 78 | 49 | 27 |

Where the base held one, the loop wrote the part whole a little more often
than the asks. Where it held none, which is where the notice gave the region back asked
alone (`DE-e`, within), the loop wrote it whole at 17 of 45 and the asks at 49
of 78.

**Not the tickets.** v2b's paragraph's pools at v1r's crossing tickets are whole
at 0.2721 on the mean, over the 61 of the 66 whose pool holds a right-queue
draw, and at arm `d`'s 124 at 0.2934. The loop's tickets are no harder for v2b's
paragraph than the asks'.

**At its own tickets, the notice beat v2b's paragraph in the loop, by half what
it did asked alone.** Each population's own share whole beside its pools' mean,
over the rows whose pool holds a right-queue draw:

| population | rows with a pool | own share whole | the pools' mean share | own less the pools |
|---|---|---|---|---|
| v1r's first calls | 61 of 66 | 23 of 61, 0.3770 | 0.2721 | 0.1049 |
| v1c's first calls | 74 of 74 | 26 of 74, 0.3514 | 0.3494 | 0.0020 |
| arm `d`'s answers | 124 of 124 | 63 of 124, 0.5081 | 0.2934 | 0.2147 |
| arm `v`'s answers | 121 of 121 | 41 of 121, 0.3388 | 0.3006 | 0.0382 |

- **At v1r's own crossing tickets the notice wrote the part whole more often than
  v2b's paragraph draws there, by a tenth** (N4 fails). Asked alone, at arm `d`'s
  tickets, it did so by a fifth.
- **v1c's first calls drew as v2b's paragraph draws at their tickets**, and their
  tickets favour it more than v1r's: 0.3494 against 0.2721 (N5 holds, within a
  tenth).
- **So `RP-a`'s comparison set the notice beside tickets easier for v2b's
  paragraph.** Pooled, v1r's 25 of 66 stood 0.0274 above v1c's 26 of 74: about
  the notice's tenth at its own tickets, less what the two arms' tickets differ
  by.

**The same tickets, and the same bytes.** The notice's other draws at the loop's
tickets wrote the part whole more often than the loop did.
- **At the ticket, whatever decision the notice named.** 40 of v1r's crossing
  first calls had other draws of the notice at their ticket, 108 in all, from the
  other runs, the smoke run and `PLAN_DECIDED.md`'s sessions. Their mean share
  whole was 0.5137, and the 40 first calls' own 16 of 40.
- **At the same bytes.** Five of v1r's crossing first calls sent a prompt arm `d`
  also asked, byte for byte, at cases 34, 44, 257, 342 and 954. The loop wrote the
  part whole once and nested three times. The 19 other draws of those prompts, 18
  of them asks, wrote it whole 15 times and nested 4. At case 954, v1r r2 nested,
  and the six asks of the same prompt wrote the part whole five times.
- **Six more first calls share their bytes with other loop runs alone.** At case
  5 v1r r2 and r3 both nested, at case 19 both wrote the part whole, as the smoke
  run did, and at case 1318 one nested and one wrote it whole.

### The expectation

| clause | what it says | the reading | verdict |
|---|---|---|---|
| N1 | v1r's crossing first calls nest as often as arm `d`'s crossing answers, within 1/10 | 34 of 66 against 54 of 124, 0.0797 | **holds** |
| N2 | the share whose rule holds the part lower in the loop by 1/10 or more | 0 of 66 against 0 of 124, 0 | **fails** |
| N3 | where the rule cuts the part, the loop's share whole within 1/10 of the asks' | 25 of 66 against 63 of 124, −0.1293 | **fails** |
| N4 | at v1r's own crossing tickets, its share whole less the pools' mean below 1/10 | 23 of 61 against 0.2721, 0.1049 | **fails** |
| N5 | the pools' mean at v1r's crossing tickets within 1/10 of v1c's | 0.2721 against 0.3494, −0.0772 | **holds** |

**The drafter expected all five to hold, and two did**, the two it trusted most:
N5, then N1. Its bet was N2, and N2 failed on a stratum that was empty: no rule
that crosses the region holds the part, in the loop or in the asks. So N3 read
every crossing first call, and failed by the gap the reading set out to explain.
N4 failed just over its line: at its own tickets the notice beat v2b's paragraph
by a tenth.

### What it says

- **The loop's first call nests no more than asked alone, except where the rule
  it is shown covers little of the part.** Where the rule covers a quarter of the
  part or more, the loop and the asks nested alike and wrote the part whole
  alike. Where it covers less, the loop nested about half the time and the asks
  a third, and the asks wrote the part whole far more often. No rule that crosses
  the region holds the part, so every such nest is a cut.
- **It is not the tickets.** v2b's paragraph writes the loop's tickets whole
  about as rarely as the asks'. At the same tickets, the notice's other draws
  wrote the part whole more often than the loop's first calls. At the five
  prompts the loop and the asks sent byte for byte, the loop nested where the
  asks mostly wrote the part whole. What parted them there was the draw, or the
  day: the records hold too few draws of the same prompts to tell the two apart.
- **`RP-a`'s comparison hid half of what the notice did in the loop.** At v1r's
  own tickets the notice wrote the part whole more often than v2b's paragraph
  draws there, by a tenth; asked alone it did so by a fifth. v1c's crossing
  errors fell at tickets where v2b's paragraph writes the part whole more often.
  The row stays as signed.

### What it does not settle

- **Why the model nests at a narrow rule.** The notes and the reasoning of every
  first call and answer are recorded whole, and no stage codes them. Free on the
  records.
- **The draw or the day.** The asks were answered on 2026-11-30 and 2026-12-01,
  and the runs on 2026-12-02. Telling the loop's draws at narrow rules from a
  drift between those days needs the same prompts asked again in one period,
  beside each other. Calls.
- **Whether a nest is right where it nests**, as *What `PLAN_DECIDED.md` opens*
  still asks. Free on the records.

---

## Files

| file | what it is |
|---|---|
| [`sample.json`](sample.json) | Stage A: the checks, §0's figures 1 to 8 recomputed, the transcriber, the draws, the texts |
| [`loop_smoke.json`](loop_smoke.json) | the smoke run, 60 cases under v1r |
| [`loop_v1r_r1.json`](loop_v1r_r1.json) to [`loop_v1c_r3.json`](loop_v1c_r3.json) | the six runs, in §2.3's order |
| [`score.json`](score.json) | Stage C: the six verdicts and `RP-g` |
| [`gain.json`](gain.json) | POST-RUN: whether the gain in the function is the notice's or the draws': each pair's gain and loss by part, by the way the losing run loses them and by the births that parted the runs, every parting birth with its class, the prompts' draws where a draw parted them, each arm's share whole at the parts that carry the gain, and, added after the first run, the notice split by draft, the two prompts where it parted the runs and the conflicts the gap's points stand in |
| [`nest.json`](nest.json) | POST-RUN: why the loop's first call nests in a crossing rule: the crossing first calls of the six runs and the crossing answers of `PLAN_DECIDED.md`'s arms `d` and `v`, by the rule against the governing rule's part, how many nest and how many are whole, by run, by the ticket's queue, by the rule's queue and by whether the base held a right rule, v2b's paragraph's pools at the same tickets, the tickets the loop and the asks share, and, added after the first run, the same prompts' other draws, the notice's other draws at each ticket, and how much of the part each rule covers |
| `FINDINGS_REPORTED.md` | this record |

The code is `reported/`: `plan.py`, `protocol.py`, `references.py`, `gates.py`,
`run.py`, `sample.py` and `score.py`, with `tests/test_reported.py`; and the
POST-RUN readings `gain.py`, with `tests/test_reported_gain.py`, and `nest.py`,
with `tests/test_reported_nest.py`.

    python3 -m reported.run --dry-run                                    # RP-g1..RP-g3; must pass first
    PYTHONHASHSEED=0 python3 -m reported.sample                          # Stage A, free
    PYTHONHASHSEED=0 python3 -m reported.score                           # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m reported.gain                            # POST-RUN: whether the gain is the notice's or the draws'
    PYTHONHASHSEED=0 python3 -m reported.nest                            # POST-RUN: why the loop's first call nests in a crossing rule
    PYTHONHASHSEED=0 .venv/bin/python -m reported.run --smoke            # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m reported.run --arm v1r --rep 1  # then §2.3's order, never side by side
