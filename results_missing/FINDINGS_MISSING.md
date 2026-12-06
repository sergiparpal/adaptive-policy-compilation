# The loop whose first call is told, at an impasse, to write a missing rule that holds others whole — findings

Record opened on December 6, 2026, under [`PLAN_MISSING.md`](../PLAN_MISSING.md).
Sergi signed §0 on 2026-12-05, before any figure below existed, in a commit of
its own: `312a994` on `main`.
- **The plan, its package, the signature, Stage A, the smoke run and the six
  runs** reached `main` in #336, merged on 2026-12-05 at Sergi's word.
- **Stage C, this record, the banner that closes the plan and the indexes**
  reached it in #337, merged on 2026-12-06 at Sergi's word.
- **The POST-RUN reading of whether the gain in the function is the rule over
  the space's or the draws'** reached it in #340, merged by auto-merge on
  2026-12-06 once CI was green, at Sergi's word.
- **The POST-RUN reading of how often a v1c round's answer sets the listed
  rules the ticket matches apart from the rest** reached it in #342, merged by
  auto-merge on 2026-12-06 once CI was green, at Sergi's word.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

Every record names in its `_env` the commit it was written from. Eight were
written on the branch of #336, and the rebase merge gave each of those commits
a new hash on `main`. Each pair has the same subject, the same tree and the same
`git patch-id --stable`, and the GitHub API names #336 behind each of the
thirteen `main` commits.

| record | written from | the same commit on `main` | code digest | `git_dirty`, `code_dirty` |
|---|---|---|---|---|
| `sample.json` | `c7920ef`, the signature, on the branch of #336 | `312a994` | `a007aa6a2653f95b` | true, false |
| `loop_smoke.json` | `304f010`, Stage A's commit, on the branch of #336 | `4cf46bf` | `a007aa6a2653f95b` | true, false |
| `loop_v1m_r1.json` | `3975973`, the smoke run's commit, on the branch of #336 | `449026c` | `a007aa6a2653f95b` | true, false |
| `loop_v1n_r1.json` | `ed45ee6`, v1m r1's commit, on the branch of #336 | `1f80997` | `a007aa6a2653f95b` | true, false |
| `loop_v1m_r2.json` | `477d6bd`, v1n r1's commit, on the branch of #336 | `010d508` | `a007aa6a2653f95b` | true, false |
| `loop_v1n_r2.json` | `4980ef6`, v1m r2's commit, on the branch of #336 | `09296dc` | `a007aa6a2653f95b` | true, false |
| `loop_v1m_r3.json` | `fc8f824`, v1n r2's commit, on the branch of #336 | `b0018d2` | `a007aa6a2653f95b` | true, false |
| `loop_v1n_r3.json` | `ac2f3ca`, v1m r3's commit, on the branch of #336 | `2e5dbd2` | `a007aa6a2653f95b` | true, false |
| `score.json` | `8cfaaf1`, v1n r3's commit, on `main` (#336) | itself | `a007aa6a2653f95b` | true, false |

**`code_dirty` is false in every record, and every record carries one code
digest.** No file of the code changed between the package's commit, `9b0409a`
on `main`, and `8cfaaf1`: the commits between them touch the plan and
`results_missing/` alone. So `main` computes that digest at the signature and
after it, with `harness.provenance`. It computes it still at the merge of #337,
`34d95d7`. The package's code did not change between the signature and Stage C,
and no commit of #337 changed code the digest reads.

**`git_dirty` is true in every record, for files that are not the
repository's.** Empty placeholder files sat untracked in the repository's root
throughout, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as in
`PLAN_DECIDED.md`'s records. No module reads them, and no commit staged one.

**[NOTE 2026-12-06] And one POST-RUN record.** [`gain.json`](gain.json) is the
POST-RUN reading of whether the gain in the function is the rule over the
space's or the draws', which Stage C left free.
- **It was written from `b88cfc6`**, on the branch of #340, which is `ef67508` on
  `main`: the commit that adds the part the reading read after its first run.
  The first run's record, from `f42acb2`, `88e948e` on `main`, went in as
  `6b1b8ef` on `main`.
- **Its code digest is `4b422196610050b6`**, because `missing/gain.py` was added
  after Stage C. `main` computes it at `ef67508`, and still at the merge of #340.
  Its `_env` says `git_dirty`, for the same files, and `code_dirty` is false. The
  modules Stage C ran did not change.

**[NOTE 2026-12-06, later] And a second.** [`rounds.json`](rounds.json) is the
POST-RUN reading of how often a v1c round's answer sets the listed rules the
ticket matches apart from the rest, which the first left free.
- **It was written from `8318e5c`**, on the branch of #342, which is `11a222c` on
  `main`: the commit that adds the part the reading read after its first run.
  The first run's record, from `5a1bec9`, `9c8bff2` on `main`, went in as
  `120c0dc` on `main`.
- **Its code digest is `a5b4ee33f4799f47`**, because `missing/rounds.py` was
  added after the first reading. `main` computes it at `11a222c`, and still at
  the merge of #342. Its `_env` says `git_dirty`, for the same files, and
  `code_dirty` is false. The modules Stage C ran did not change.

**This record owns every figure in it.**

**Stages A and B ran on 2026-12-05, and Stage C on 2026-12-06. Five of the six
rows are adjudicated. `MS-d`, `MS-e` and `MS-f` hold, `MS-c` holds, thinly, and
`MS-b` is refuted. `MS-a` has no value: it is unadjudicable. `MS-g` is
reported.** Every one of the 535 attempts of the six runs was served by
DeepInfra and ended `stop`.

- **Told at an impasse to write a missing rule that holds others whole, the
  loop's first call wrote the catch-all's region, the whole space, and the loop
  met almost no impasse after it.**
  - **v1m r1 and v1m r2 wrote it at case 1**, the catch-all's first ticket, and
    it was born. Neither run met another impasse in the 1,998 cases left.
  - **v1m r3 wrote a slice of it there**, met 8 more impasses, and wrote the
    space at case 50, the catch-all's second ticket. It met none after.
  - **v1n's runs met 14, 12 and 16 impasses**, and v1m's 2, 2 and 10. v1m's
    median run met 1/7 of v1n's median's (`MS-e` holds).
- **So the sentence moved the catch-all, where §0 expected it not to.** Pooled,
  v1m's first calls at the catch-all's impasses wrote its part whole in 3 of 4,
  and v1n's in 0 of 6: 3/4 more (`MS-b` refuted). `MS-b` replicated `DF-e`'s
  verdict, read on answers asked alone, and in the loop it did not replicate.
  - **The asks had parted the two texts most at that ticket.** At ticket 1,
    `PLAN_DEFAULT.md`'s arm `n` wrote the catch-all's part whole in 3 of its 5
    right-queue answers, and arm `i` in 2 of 9. The loop's first calls there
    wrote it whole in 2 of 3 under v1m and 0 of 2 under v1n.
- **The sentence never met a default that crosses other rules.** v1m's runs met
  no impasse whose ticket `H08`, `H27` or `H28` governs, so `MS-a` has no value:
  §0 asks three right-queue first-call drafts there of each arm. v1n's runs wrote
  3 of 7 whole there.
- **The whole defaults the sentence drew were born**, 3 of 3 (`MS-f` holds). All
  three were the catch-all over the space, which crosses no rule, so the round
  had nothing to list and was not sent.
- **The base decided more of the function.** v1m's median base decides 0.9829 of
  the space, and v1n's 0.9703: 0.0126 more (`MS-c` holds, thin; `MS-d` holds).
  Pair by pair, v1m's base decided more under all three draws: 0.0067, 0.0164
  and 0.0126 more.
  - **Thin, both ways:** v1m r2's 0.9679 in place of v1m's median reads
    −0.0025, and v1n r1's 0.9847 in place of v1n's reads −0.0018.
  - **Where the bases lost.** v1m's lost 1,160, 4,320 and 2,300 points, and
    v1n's 2,060, 6,520 and 3,988. v1n r2 lost 4,200 under `H04`, two thirds of
    the rarest queue, where the round left both whole drafts unplaced, and v1n
    r3 3,200 of `SECURITY_INCIDENT`'s under `H01`. v1m lost part of `H06`,
    `T3_ENGINEERING`'s, in every run, 1,100, 480 and 640 points, and v1n none of
    it.
- **v1m asked about as much.** Its three runs escalated 142 times and made 264
  calls, and v1n's escalated 145 times and made 271. What v1m saved in
  impasses it met as reported errors: 124 of its escalations, against v1n's 98.
- **The drafter expected `MS-a`, `MS-b`, `MS-d` and `MS-f` to hold, and `MS-c`
  and `MS-e` to be refuted, and its bet was `MS-c`'s refutation.** Two of the six
  came out so, `MS-d` and `MS-f`. `MS-a` has no value, and the bet failed. One
  verdict is thin, both ways.

> **PROVENANCE, STAGE A: REPORTED, NOT ADJUDICATED.** Its references were
> recomputed after the signature. §0's figures 1 to 9 had been seen while
> drafting, as §0 says. Zero API calls.
>
> **PROVENANCE, STAGES B AND C: PRE-REGISTERED.** `MS-a` to `MS-f` were signed
> before any of their figures existed, and none of their bands was set on a
> development set. **`MS-b` replicates a closed row's verdict in the loop**:
> `DF-e`'s, read on answers asked alone, read here inside the loop. Its line is
> `MS-a`'s, drawn after `DF-e`'s figures had been seen, as §0 says, and the
> scoreboard should read it as a replication.
>
> **WHAT WAS SEEN BEFORE STAGE C.** The agent that launched the runs saw, before
> the scorer ran:
> - **Each record's commit message**, which the supervisor wrote from the
>   record. It gives the run's span and launches, the provider that served its
>   attempts, their finish reasons, the attempts refused for the rate and its
>   `_env`. It gives no escalations by cause, no queue or class of any draft,
>   and no `whole_X`, `whole_29`, `born_D`, `space`, recall or ratio (*What the
>   runs' commits may show*).
> - **The supervisor's log**: each launch, record, commit and push, with its
>   hour. A watch on it told Sergi as each run ended, at his request. The watch
>   read the log and the supervisor's pid alone.
> - **Now and then, the running process**: how long it had run, the hour its
>   partial file was last written, and the size of each record on disk. Of the
>   runs' consoles, the first run's launch checks and its closing line were
>   read. No progress line was read, and no partial file's answers.
> - **The smoke run's record**, before the first run: its escalations by cause,
>   calls, rules born, verdicts, the cases the sentence was sent at, providers,
>   finish reasons, empty objects, pace by round, tokens and bill. No row reads
>   it.
>
> No base, no `space`, no recall, no `whole_X`, no `whole_29`, no `born_D`, no
> escalations by cause of the six runs, no `refused(r)` and no row was read
> before Stage C. **The six runs' bills were read after Stage C**, by
> generation id.

**Each figure names its surface.**
- **`MS-c` and `MS-d`** read the exhaustive space of 134,400 points.
- **`MS-a` and `MS-b`** read the runs' first-call drafts at their impasses whose
  ticket a rule of `D×`, or `H29`, governs. **`MS-f`** reads the whole ones at
  the impasses whose ticket a rule of `D` governs.
- **`MS-e`** counts each run's impasses over its 2,000 arrivals.
- **`MS-g`** reads both surfaces and says which.

**The groups are §0's**, read off the text's 29 regions by `cause/narrow.py`'s
group, with no truth. **`D`**, the defaults, are the four rules whose regions
hold four or more rules of another queue: `H08`, `H27`, `H28` and `H29`. **`D×`**
are the three of them that cross rules of other queues, `H08`, `H27` and `H28`.
**The catch-all** is `H29`, whose region is the whole space: it holds all 26
rules of other queues and crosses none. `H27` governs no point.

The corpus is `generate_corpus(2000, seed=17)` in every run. **Both arms run
`PLAN_IMPASSE.md`'s v1n: `PLAN_PLACEMENT.md`'s v1c round, under
`PLAN_CHANNEL.md`'s channel arm, at level 3 with reasoning on.** A case escalates
on an IMPASSE or a CONFLICT, and on a wrong decision whose draw falls below 1/2.
Run `k` of either arm reads the draws of `PLAN_CHANNEL.md`'s c r`k`.
- **v1n** is `PLAN_IMPASSE.md`'s notice arm, called and not changed. At the first
  call of an escalation whose cause is an IMPASSE, v2b's paragraph is followed by
  `PLAN_CAUSE.md`'s arm `i`'s notice: that no rule of the base matches the
  ticket, and that this is why the engine could not decide it.
- **v1m** is v1n with one sentence after the notice, at the same calls and at no
  other. Its paragraph is `PLAN_DEFAULT.md`'s arm `n`'s, byte for byte, and the
  sentence is *"Si la regla que falta contiene otras reglas de la lista,
  escribela entera: las que caen dentro de ella siguen en pie y le ganan alli
  sin declarar nada."* The placement call repeats the conversation, so it
  carries the sentence too. At a conflict and at a reported error, v1m's calls
  are v1n's, which are v1c's.

---

## Stage A — the checks and the references

**What was run.** `PYTHONHASHSEED=0 python3 -m missing.sample`, on 2026-12-05,
from `c7920ef`, the signature's commit, which is `312a994` on `main`. It wrote
its record at 17:39. The record is [`sample.json`](sample.json).

**The blocking checks passed before anything was written.**
- **`MS-g1`.** `PLAN_IMPASSE.md`'s six verdicts and `PLAN_DEFAULT.md`'s six each
  came back from their records, none departing. `IM-g1` to `IM-g3` and `DF-g1`
  to `DF-g3` passed, with `PLAN_PLACEMENT.md`'s and `PLAN_WHOLE.md`'s verdicts
  and checks.
  - **This plan's v1n is `PLAN_IMPASSE.md`'s v1n.** Served each of that plan's
    three v1n runs' answers, it gives back the run's rules and causes, case for
    case, and sends the notice at exactly the run's `notice_at`: 17, 19 and 18
    impasses.
  - **v1m without the sentence is v1n**, at every one of the three runs' 266
    calls, byte for byte, and leaves the same record. **Without the notice too,
    it is v1c.**
  - **v1m is v1n but for the sentence, at the impasses alone.** With the
    sentence it sends v1n's messages but for the one paragraph at the 96 calls
    of the 54 impasse escalations, 32 in each run, and v1n's at the other 170.
  - **Those first calls were asked already.** At the 51 of those impasses whose
    ticket is one of `PLAN_HALVES.md`'s 136, 17, 18 and 16 by run, v1m's first
    call is `PLAN_DEFAULT.md`'s arm `n`'s ask, byte for byte, and v1n's is arm
    `i`'s.
  - **The suite was green**: 4,334 tests, 5 skipped, in 240 seconds.
- **`MS-g2`.** v1n's texts are the ones `PLAN_IMPASSE.md`'s v1n runs and its smoke
  run sent, and v1m's are v1c's four and arm `n`'s paragraph.
  - **The paragraph** has §5.2's digests, and `PLAN_DEFAULT.md`'s three sessions
    sent it. It opens with arm `i`'s paragraph, names no queue, no rule and no
    ticket, is ASCII, and is quoted in the plan.
  - **Both arms send `PLAN_PLACEMENT.md`'s request**, with its pin, and
    `PLAN_DEFAULT.md`'s sessions were asked under it.
  - **The proposer's path names no label**: `missing/plan.py`, `protocol.py` and
    `run.py`.
  - **The groups** are §0's, and the drafting reading gives back §0's figures.
- **`MS-g3`.** `ORDER_SEED` drew v1m first, so the schedule is v1m r1, v1n r1,
  v1m r2, v1n r2, v1m r3, v1n r3: §0's figure 9.
  - The smoke run is 30 cases under v1m, with `PLAN_CHANNEL.md`'s smoke draws.
  - The coverage is 1/2, the cap is 400 escalations, and five failed calls in a
    row stop a run.
  - Run `k` of both arms reads `PLAN_CHANNEL.md`'s draws of c r`k`.
  - The partial files are ignored by git.
- **`MS-g4`.** One signature line, signed.

**Every figure §0 lists as computed while drafting came back**, figures 1 to 9,
so §0 needs no erratum.

**The transcriber.** It writes, at every escalation, the rule of level 3's text
that governs the ticket, and places it by the text's order. Under v1c and each
run's draws:

| under | escalations | calls | `space`, of 134,400 | `corpus` | `ONCALL_ESCALATION` recall |
|---|---|---|---|---|---|
| run 1's draws | 23: 2 impasses and 21 errors | 42 | 134,380 | 1,999 of 2,000 | 1 |
| run 2's draws | 22: 2 impasses and 20 errors | 40 | 132,280 | 1,996 of 2,000 | 2/3 |
| run 3's draws | 23: 2 impasses and 21 errors | 42 | 134,380 | 1,999 of 2,000 | 1 |
| the smoke run's draws, 30 cases | 9: 2 impasses and 7 errors | 16 | 49,420 | 1,107 of 2,000 | 0 |

**Under every draw the transcriber writes `H29` at case 1**, the catch-all's
region over the whole space, and meets no impasse after it.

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
the retry message (`ca7b3803f1bef2dd`). At an impasse, v1n's first call carries
arm `i`'s paragraph (`24b1b5c42568dd32`), and v1m's arm `n`'s
(`6348841de1884ded`): arm `i`'s, then the sentence (`7b92056cb794bf51`). The
arms' fingerprints are `c8808ef1bf07d1f6` and `7a277101486a4763`.

---

## Stage B — the runs

**Every call ran at `deepseek/deepseek-v4-flash`, at temperature 0, with
reasoning `{"effort": "high"}` and 16,000 tokens.**
- **The pin.** The smoke run and the six runs were pinned to DeepInfra's fp8
  endpoint, `deepinfra/fp8`, with fallbacks off. There was no bridge (§2.6).
- **The path.** Every call went through `PLAN_FIRST_MATCH.md`'s asker with
  `PLAN_REASONED_LOOP.md`'s request, under level 3's system prompt.
  - The first call is blind. It carries v2b's paragraph, and at an impasse the
    notice after it, and under v1m the sentence after that.
  - Then comes v1c's placement round, in both arms.
- **The checks.** Every launch checked the signature, Stage A's record, the
  smoke record and the runs before it, the key, and `MS-g1` to `MS-g3`, before
  any call.

**How the runs were launched.** Under §2.5 Sergi chose that the agent launch
them.
- **The smoke run** was launched by the agent, detached from its harness, after
  Stage A's commit, and its record read before the first run.
- **The supervisor**, detached from the agent's harness, ran the six runs one
  at a time, in §2.3's order.
  - It committed each record alone, through the pre-commit hook, before the
    next run started, and pushed it to #336.
  - It never passed the overwrite flag, never skipped the hook, and never
    merged.
- **Every push went through on its first attempt.**

### The smoke run

[`loop_smoke.json`](loop_smoke.json) ran 30 cases under v1m, with
`PLAN_CHANNEL.md`'s smoke draws, on 2026-12-05, its calls from 17:49 to 18:01.
- **What it did.**
  - It met 12 escalations: 8 impasses and 4 reported errors.
  - It made 19 calls: 12 first calls and 7 placement rounds.
  - 11 rules were born. No proposal failed, and one draft was left unplaced by
    its round.
- **The sentence** was sent at the first calls of the 8 impasses, cases 0, 1,
  2, 3, 10, 11, 13 and 26, and at no other.
- **The provider.** DeepInfra served every attempt, every one reasoned and
  ended `stop`, none was refused for the rate, none was asked again, and no
  answer was an empty object.
- **The pace.** The first calls took a median of 52.4 seconds and the placement
  rounds 11.9. It rests on 19 calls.
- **The bill**, read by generation id before the first run, was $0.0175 for its
  19 attempts. That is $0.0804 per million prompt tokens, taking completion
  tokens at twice the prompt price, as every listing of the model gives them.
- **The check passed**, so the runs could start. No row reads its answers.

### The six runs

| run | from its start to its record | how long | launches | escalations | calls | attempts | refused for the rate | billed |
|---|---|---|---|---|---|---|---|---|
| `v1m r1` | 12-05 18:10 – 12-05 18:49 | 0 h 39 min | 1 | 41 | 76 | 76 | 0 | $0.0568 |
| `v1n r1` | 12-05 18:58 – 12-05 19:48 | 0 h 50 min | 1 | 52 | 99 | 99 | 0 | $0.0761 |
| `v1m r2` | 12-05 19:57 – 12-05 20:31 | 0 h 34 min | 1 | 44 | 82 | 82 | 0 | $0.0625 |
| `v1n r2` | 12-05 20:39 – 12-05 21:14 | 0 h 34 min | 1 | 41 | 77 | 77 | 0 | $0.0601 |
| `v1m r3` | 12-05 21:23 – 12-05 22:06 | 0 h 43 min | 1 | 57 | 106 | 106 | 0 | $0.0806 |
| `v1n r3` | 12-05 22:15 – 12-05 22:55 | 0 h 40 min | 1 | 52 | 95 | 95 | 0 | $0.0746 |

- **A run's start is its record's `started_at`**, which the launch's checks
  precede by about four and a half minutes.
- **Every run reached case 2,000 in one launch.** None stopped at the cap, none
  resumed, and none recorded a failed proposal or a failed call.
- **No attempt was refused for the rate.** Every one of the 535 attempts in the
  six runs reached the model. DeepInfra served each, and each ended `stop`. No
  call was asked again, so every call is one attempt, and its seconds are its
  own.
- **No answer was an empty object**, at a first call or at a placement round, in
  any run.
- **What was billed** was read from OpenRouter on 2026-12-06, after Stage C, by
  the generation id that each attempt's `call_attempts` keeps. It is not a
  record of this repository.
  - Every attempt was found.
  - The six runs came to $0.4109: v1n's three to $0.2109, and v1m's to $0.2000,
    each summed over its attempts. With the smoke run, $0.4284.
- **The price per token did not move much.** By run, the price per million
  prompt tokens, completion at twice it, was between $0.0783 and $0.0787.

**Every attempt reasoned.** By run, the median reasoning ran from 3,200.5 to
3,622 tokens, and the most was 12,012. The records keep the reasoning whole, and
no stage codes it.

| run | calls | attempts | reached DeepInfra | refused for the rate | asked again | prompt tokens | completion tokens | reasoning tokens, median | max |
|---|---|---|---|---|---|---|---|---|---|
| `v1m r1` | 76 | 76 | 76 | 0 | 0 | 155,650 | 284,821 | 3200.5 | 8,511 |
| `v1n r1` | 99 | 99 | 99 | 0 | 0 | 209,049 | 380,473 | 3242 | 12,012 |
| `v1m r2` | 82 | 82 | 82 | 0 | 0 | 168,075 | 313,900 | 3622 | 9,614 |
| `v1n r2` | 77 | 77 | 77 | 0 | 0 | 162,774 | 300,893 | 3350 | 10,563 |
| `v1m r3` | 106 | 106 | 106 | 0 | 0 | 220,143 | 404,240 | 3404 | 10,371 |
| `v1n r3` | 95 | 95 | 95 | 0 | 0 | 195,248 | 376,670 | 3603 | 10,395 |

**The pace, by run and by round**, in seconds, from `score.json`:

| run | round | calls | median, s | minutes in all |
|---|---|---|---|---|
| `v1m r1` | first call | 41 | 42.6 | 30.0 |
| `v1m r1` | placement | 35 | 15.3 | 9.1 |
| `v1n r1` | first call | 52 | 35.3 | 34.0 |
| `v1n r1` | placement | 47 | 14.1 | 15.8 |
| `v1m r2` | first call | 44 | 30.2 | 23.4 |
| `v1m r2` | placement | 38 | 14.0 | 10.5 |
| `v1n r2` | first call | 41 | 30.5 | 23.9 |
| `v1n r2` | placement | 36 | 13.7 | 10.4 |
| `v1m r3` | first call | 57 | 29.6 | 30.9 |
| `v1m r3` | placement | 49 | 14.1 | 11.9 |
| `v1n r3` | first call | 52 | 30.0 | 28.6 |
| `v1n r3` | placement | 43 | 11.5 | 11.8 |

**How §1's estimates came out**, as §13 asks.
- **The calls.** §1 said v1m should make about as many as v1n, and fewer in a
  run whose rule over the space is born early. v1m's runs made 76, 82 and 106
  calls, and v1n's 99, 77 and 95: 264 and 271. The two runs whose rule over the
  space was born at case 1 made 76 and 82, beside v1n's 99 and 77 under the
  same draws.
- **The money.** §1 expected under a dollar for the six runs. They were billed
  $0.4109.
- **The time.** §1 expected 5 to 10 hours. The six runs took 4 hours 0 minutes
  between them, and 4 hours 45 minutes from the first's start to the last's
  record: below the range.
- **The smoke run's pace.** It measured the first calls at a median of 52.4
  seconds, on 12 calls. The runs' first calls took medians of 29.6 to 42.6
  seconds, by run.

---

## Stage C — the six adjudications

**What was run.** `PYTHONHASHSEED=0 python3 -m missing.score`, from `8cfaaf1`,
v1n r3's commit on `main` after #336 merged, on a tree whose code was clean.
- **When.** It wrote its record on 2026-12-06 at 00:03. Its commit, `ea14041`
  on the branch of #337, is `4afdd05` on `main`, with the same subject and
  `git patch-id --stable`. Their trees differ by
  `results_reported/FINDINGS_REPORTED.md` alone, which #338 corrected on `main`
  before #337 merged.
- **The checks.** Its dry run ran first. In both, `MS-g1` to `MS-g4` passed
  again, with the suite green, before anything was written.
- **The runs.** All six were read, and none is missing. Every run's rebuilt base
  is the base its record says it ended with, and every run's calls are the calls
  its record counts.
- **The record** is [`score.json`](score.json). Zero API calls.

**Every statistic is a ratio of integer counts, compared with its line
exactly.** The record keeps each as a fraction beside its float.

| row | statistic | line | reading | read | verdict |
|---|---|---|---|---|---|
| MS-a | `whole_X` over v1m's three runs pooled, less `whole_X` over v1n's three runs pooled | ≥ 1/5 | no value: v1m's runs hold no right-queue first-call draft at the impasses of `D×`, where §0 asks three; v1n's hold 7, 3 of them whole | 3 runs, pooled | **unadjudicable** |
| MS-b | `whole_29` over v1m's three runs pooled, less `whole_29` over v1n's three runs pooled | < 1/5 | **0.7500**, 3/4, from 3 of 4 and 0 of 6 | 3 runs, pooled | **refuted** |
| MS-c | the median over v1m's runs of `space(B)`, less the median over v1n's | ≥ 1/100 | **0.0126**, 211/16800, from 1321/1344 and 32603/33600 | 3 runs an arm | **holds, thin** |
| MS-d | the median over v1n's runs of `space(B)`, less the median over v1m's | ≤ 1/40 | **−0.0126**, −211/16800 | 3 runs an arm | **holds** |
| MS-e | the median over v1m's runs of `impasses(r)`, over the median over v1n's | ≤ 3/4 | **0.1429**, 1/7, from 2 and 14 | 3 runs an arm | **holds** |
| MS-f | `born_D` over v1m's three runs pooled | ≥ 3/4 | **1.0000**, 3 of 3 | 3 runs, pooled | **holds** |

`MS-g` is reported, and everything below that is not in the table is its.

**One verdict is thin, both ways.**
- **`MS-c`.** v1m r2's 0.9679 in place of v1m's median reads −0.0025, and v1n
  r1's 0.9847 in place of v1n's reads −0.0018, each under 1/100. The runs of both
  arms straddle the line, as §0 asked the findings to say beside it. Pair by
  pair, v1m's base still decided more under every draw.

**Four are not.**
- **`MS-b`.** Leaving any one of v1m's runs out leaves 2 of 3, 2 of 3 or 2 of 2,
  and any one of v1n's 0 of 5, 0 of 3 or 0 of 4. Every difference is 2/3 or
  more, above 1/5.
- **`MS-d`.** Every run of either arm in place of its median leaves the
  statistic at 0.0025 or below, under 1/40.
- **`MS-e`.** v1m r3's 10 in place of v1m's median reads 5/7, 0.7143, under 3/4.
  No other run comes nearer.
- **`MS-f`.** Leaving any one of v1m's runs out leaves 2 of 2.

**One row has no value.** `MS-a` needs three right-queue first-call drafts at the
impasses of `D×` in each arm's runs. v1m's runs hold none, because they met no
impasse whose ticket `H08`, `H27` or `H28` governs. §0 had said so of a run with
a rule over the space born at case 1: two of v1m's runs had one, and the third
had one born at case 50. The record writes the verdict `unadjudicable`, and the
row is signed and not adjudicated.

**Every other row had a value.** Each arm has three complete runs. v1m's runs
hold 4 right-queue first-call drafts at the catch-all's impasses, and v1n's 6,
above the three `MS-b` needs. v1m's hold 3 whole first-call drafts at the
defaults' impasses, the three `MS-f` needs.

**Each row's runs:**

| run | escalations: impasses / conflicts / reported errors | `D×`: whole of right-queue first-call drafts | `H29`: whole of right-queue first-call drafts | `born_D`: born of whole drafts at `D` | `space(B)` |
|---|---|---|---|---|---|
| `v1m r1` | 2 / 0 / 39 | none | 1 of 1 | 1 of 1 | 3331/3360, 0.9914 |
| `v1n r1` | 14 / 2 / 36 | 0 of 3 | 0 of 1 | none whole | 6617/6720, 0.9847 |
| `v1m r2` | 2 / 0 / 42 | none | 1 of 1 | 1 of 1 | 271/280, 0.9679 |
| `v1n r2` | 12 / 0 / 29 | 1 of 1 | 0 of 3 | 1 of 1 | 3197/3360, 0.9515 |
| `v1m r3` | 10 / 4 / 43 | none | 1 of 2 | 1 of 1 | 1321/1344, 0.9829 |
| `v1n r3` | 16 / 3 / 33 | 2 of 3 | 0 of 2 | 2 of 2 | 32603/33600, 0.9703 |

`born_D` is read over v1m's runs alone. v1n's whole drafts at the defaults were
born too, 3 of 3.

**Each row's statistic, paired under the draws both runs of a pair read:**

| pair | `whole_29`, v1m less v1n | `space(B)`, v1m less v1n | `impasses(r)`, v1m over v1n | `whole_I(r)`, v1m less v1n |
|---|---|---|---|---|
| run 1's draws | 1 | 3/448, 0.0067 | 1/7 | 5/14, 0.3571 |
| run 2's draws | 1 | 11/672, 0.0164 | 1/6 | 1/4, 0.2500 |
| run 3's draws | 1/2 | 211/16800, 0.0126 | 5/8 | 1/6, 0.1667 |

`whole_X` has no pair: v1m's runs hold no draft at `D×`.

**The drafter expected `MS-a`, `MS-b`, `MS-d` and `MS-f` to hold, and `MS-c` and
`MS-e` to be refuted.** It trusted `MS-f` most, then `MS-a`, `MS-d`, `MS-c`'s
refutation, `MS-b` and `MS-e`'s refutation, and its bet was `MS-c`'s
refutation.
- **Two of the six came out as expected**: `MS-f` and `MS-d`, the first and the
  third it trusted.
- **`MS-a`, the second, has no value**, for the reason §0 gave it.
- **The three it trusted least failed, the bet among them.** `MS-c` held, `MS-b`
  was refuted, and `MS-e` held.
- **What §0 said of that expectation.** Sergi should read the bands as more
  likely too comfortable than too strict.

That is a fact about this plan, and the scoreboard counts it.

### The sentence

**The sentence was sent at exactly the first calls of v1m's impasses**: 2, 2 and
10 of them, 14 in all. They were cases 0 and 1 in the first two runs, and cases
0, 1, 2, 3, 6, 10, 12, 33, 35 and 50 in the third. The placement calls that
followed them repeated it, so 2, 2 and 16 calls carried it, 20 in all. No v1n
call carried it. v1n's notice, without the sentence, was carried by 25, 20 and
28 calls.

**At its impasses, v1m's first call wrote the governing rule's region whole in
13 of its 14 right-queue drafts, and v1n's in 29 of 41.** At the conflicts and
the reported errors, where both arms send v1c's text, v1m's were whole in 0 of 4
and 55 of 120, and v1n's in 0 of 4 and 42 of 96.

### Case 1 and the catch-all

Case 1 is the catch-all's first ticket, and every run met it as an impasse, the
second of the run, after case 0's empty base. The catch-all's part is 5,220
points. It decides 2,870 of them itself, and rules of its own queue decide the
rest above it, `H23` 580 and `H28` 1,770, as `default/catchall.py` read it.

| run | its first call at case 1 | against the catch-all's part | verdict | impasses after it | the catch-all's region born whole |
|---|---|---|---|---|---|
| `v1m r1` | whole, the space | the space | born | 0 | at case 1, `R0002` |
| `v1n r1` | other | the 2,870 points it decides itself, and not the rest | born | 12 | never |
| `v1m r2` | whole, the space | the space | born | 0 | at case 1, `R0002` |
| `v1n r2` | other | a slice | born | 10 | never |
| `v1m r3` | other | a slice | born | 8 | at case 50, `R0014` |
| `v1n r3` | another queue, `T2_TECHNICAL` | — | born | 14 | never |

- **A rule over the space, born, leaves no impasse.** Every later ticket matches
  it, so the base decides it, `T1_GENERAL` where no other rule matches.
- **v1n's first calls at the catch-all's later tickets**, 50, 64 and 162, were
  all slices of it, and so were v1m r3's at case 1. Its second ticket, case 50,
  met v1m r3 and v1n r2 as an impasse: v1m r3 wrote the space, and v1n r2 a
  slice.
- **Beside the asks.** The closed records hold, for each prompt, the draws of
  the same messages under the same request (§5.5).

  | ticket | arm `n`'s pool: whole of right-queue draws | arm `i`'s pool | the loop under v1m | the loop under v1n |
  |---|---|---|---|---|
  | 1 | 3 of 5 | 2 of 9 | 2 of 3 | 0 of 2 |
  | 50 | 2 of 6 | 1 of 10 | 1 of 1 | 0 of 1 |
  | 64 | 3 of 6 | 1 of 7 | — | 0 of 2 |
  | 162 | 0 of 5 | 0 of 10 | — | 0 of 1 |

  At ticket 1 the pools part the two texts by 17/45, 0.3778, the widest gap of
  the four. The loop met that ticket first, in every run.

### The first-call drafts at the impasses

| run | first-call drafts at impasses | another queue | no rule | whole | cut by one rule | cut by two | other | cases |
|---|---|---|---|---|---|---|---|---|
| `v1m r1` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0, 1 |
| `v1n r1` | 14 | 0 | 0 | 9 | 0 | 0 | 5 | 0, 1, 2, 3, 10, 11, 12, 13, 33, 35, 55, 105, 106, 658 |
| `v1m r2` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0, 1 |
| `v1n r2` | 12 | 0 | 0 | 9 | 0 | 0 | 3 | 0, 1, 2, 3, 6, 10, 13, 17, 50, 55, 64, 106 |
| `v1m r3` | 10 | 0 | 0 | 9 | 0 | 0 | 1 | 0, 1, 2, 3, 6, 10, 12, 33, 35, 50 |
| `v1n r3` | 16 | 1 | 0 | 11 | 0 | 0 | 4 | 0, 1, 2, 3, 6, 10, 13, 17, 35, 42, 64, 105, 120, 162, 342, 658 |

**No first call at an impasse cut the region by a listed rule**, in either arm.

**By the governing rule's group**, whole of the right-queue drafts at impasses.
A rule's group is how many rules of another queue its region holds: none, few
(one to three) or many, which are the defaults `D`.

| run | none | few | many, `D` |
|---|---|---|---|
| `v1m r1` | 1 of 1 | none | 1 of 1 |
| `v1n r1` | 7 of 7 | 2 of 3 | 0 of 4 |
| `v1m r2` | 1 of 1 | none | 1 of 1 |
| `v1n r2` | 6 of 6 | 2 of 2 | 1 of 4 |
| `v1m r3` | 5 of 5 | 3 of 3 | 1 of 2 |
| `v1n r3` | 6 of 6 | 3 of 4 | 2 of 5 |
| **v1n, pooled** | 19 of 19 | 7 of 9 | 3 of 13 |
| **v1m, pooled** | 7 of 7 | 3 of 3 | 3 of 4 |

**At the rules that hold none or few rules of another queue, both arms wrote the
region whole almost always**: v1m 10 of 10, v1n 26 of 28. At the defaults, v1n
wrote it whole in 3 of 13, and v1m in 3 of 4, all three the catch-all's.

**The defaults' impasses, by rule**, whole of the right-queue drafts:

| run | `H08` | `H27` | `H28` | `H29` |
|---|---|---|---|---|
| `v1m r1` | none | none | none | 1 of 1 |
| `v1n r1` | 0 of 1 | none | 0 of 2 | 0 of 1 |
| `v1m r2` | none | none | none | 1 of 1 |
| `v1n r2` | none | none | 1 of 1 | 0 of 3 |
| `v1m r3` | none | none | none | 1 of 2 |
| `v1n r3` | 1 of 1 | none | 1 of 2 | 0 of 2, of 3 met |
| **v1n, pooled** | 1 of 2 | none | 2 of 5 | 0 of 6 |
| **v1m, pooled** | none | none | none | 3 of 4 |

**`whole_I(r)`**, whole of each run's right-queue first-call drafts at its
impasses: v1m's 2 of 2, 2 of 2 and 9 of 10, and v1n's 9 of 14, 9 of 12 and 11
of 15. **By governing rule**, pooled by arm:

| governing rule | group | v1n, three runs | v1m, three runs |
|---|---|---|---|
| `H02` | none | 1 of 1 | — |
| `H08` | many | 1 of 2 | — |
| `H10` | none | 1 of 1 | — |
| `H11` | none | 2 of 2 | 1 of 1 |
| `H12` | few | 2 of 3 | 1 of 1 |
| `H13` | none | 3 of 3 | 3 of 3 |
| `H14` | none | 2 of 2 | — |
| `H16` | few | 3 of 3 | 1 of 1 |
| `H18` | few | 2 of 3 | 1 of 1 |
| `H19` | none | 4 of 4 | 2 of 2 |
| `H20` | none | 3 of 3 | — |
| `H24` | none | 3 of 3 | 1 of 1 |
| `H28` | many | 2 of 5 | — |
| `H29` | many | 0 of 6 | 3 of 4 |

**Every first-call draft, by class:**

| run | first-call drafts | right queue | another queue | no rule | whole | cut by one rule | cut by two | other |
|---|---|---|---|---|---|---|---|---|
| `v1m r1` | 41 | 41 | 0 | 0 | 23 | 12 | 0 | 6 |
| `v1n r1` | 52 | 50 | 2 | 0 | 23 | 18 | 0 | 9 |
| `v1m r2` | 44 | 43 | 1 | 0 | 21 | 18 | 1 | 3 |
| `v1n r2` | 41 | 40 | 1 | 0 | 24 | 10 | 0 | 6 |
| `v1m r3` | 57 | 54 | 3 | 0 | 24 | 19 | 1 | 10 |
| `v1n r3` | 52 | 51 | 1 | 0 | 24 | 9 | 1 | 17 |

Of the whole drafts, 20, 22, 17, 22, 20 and 23 were exactly the governing
rule's region, by run. No answer was an empty object, and no draft named an
operator the DSL refuses.

### Each first call beside its prompt's draws

**Each first call at an impasse, set beside the draws its prompt holds in the
closed records** (§5.5): arm `n`'s for v1m, arm `i`'s for v1n, ticket by
ticket. Summed over the drafts whose prompt has draws, the pools' shares whole
say how many whole drafts the pools would give.

| arm | right-queue first calls at impasses whose prompt has draws | whole | the pools' shares, summed | at the catch-all: whole | its pools' shares, summed |
|---|---|---|---|---|---|
| v1m | 13 | 12 | 9.13 | 3 of 4 | 2.13 |
| v1n | 39 | 27 | 22.44 | 0 of 6 | 0.83 |

- **Both loops wrote whole more often than their pools**: v1m about three
  drafts more, and v1n about four and a half.
- **Three first calls had no draws to stand beside**: v1n r1's at cases 11 and
  12, and v1m r3's at case 12.

### The whole defaults born, and what took their points

| run | case | the default | rule | its round | its sides | later escalations at the tickets of the rules it holds |
|---|---|---|---|---|---|---|
| `v1m r1` | 1 | `H29`, the space | `R0002` | listed nothing, not sent | none | 39 reported errors: 37 born, 2 unplaced |
| `v1m r2` | 1 | `H29`, the space | `R0002` | listed nothing, not sent | none | 42 reported errors: 40 born, 1 refused, 1 unplaced |
| `v1m r3` | 50 | `H29`, the space | `R0014` | listed nothing, not sent | none | 37 reported errors and 4 conflicts: 35 born, 6 unplaced |
| `v1n r2` | 106 | `H28` | `R0019` | 9 rules listed | below all 9 | 9 reported errors: 7 born, 2 unplaced |
| `v1n r3` | 120 | `H28` | `R0021` | 10 rules listed | below 8; its two wins refused for closing a cycle | 9 reported errors: 9 born |
| `v1n r3` | 658 | `H08` | `R0038` | 11 rules listed | above `R0021`, below the other 10 | 4 reported errors: 4 born |

- **No whole default drafted at an impasse went unborn**, in either arm.
- **v1m's bases lost no point under `H08`, `H28` or `H29`.**
- **v1n r1 lost 840 under `H08`**, whose drafts were all narrow: no whole default
  of it was born.
- **v1n r3 lost 768 of `H08`'s 6,720 points after `R0038` was born**, all to two
  rules of `BILLING_SPECIALIST` the engine ordered above it by edges: `R0006`,
  born at case 6, and `R0014`, born at case 62. `R0038`'s own answer put it
  below both, and so had an earlier cut of `H08`'s at case 85. Each of those
  edges is wrong by the policy.

### The function, on both surfaces

| run | `space` | without the keyword | with it | `corpus` | `K-a` | `cover(r)` |
|---|---|---|---|---|---|---|
| `v1m r1` | 0.9914 | 0.9827 | 1.0000 | 1,996 of 2,000 | 1/33 | case 1 |
| `v1n r1` | 0.9847 | 0.9693 | 1.0000 | 1,983 of 2,000 | 3/43 | case 658 |
| `v1m r2` | 0.9679 | 0.9440 | 0.9917 | 1,993 of 2,000 | 1/33 | case 1 |
| `v1n r2` | 0.9515 | 0.9036 | 0.9994 | 1,984 of 2,000 | 3/31 | case 106 |
| `v1m r3` | 0.9829 | 0.9658 | 1.0000 | 1,988 of 2,000 | 3/43 | case 50 |
| `v1n r3` | 0.9703 | 0.9883 | 0.9524 | 1,993 of 2,000 | 3/43 | case 658 |

**Where each base lost its points**, by the causes its rules' tickets met, as
§0's figure 5 reads them:

| run | points lost | under rules whose tickets met no impasse | met an impasse and another cause | met only impasses | no ticket escalated | of them, under the eight rules `H08` and `H28` hold |
|---|---|---|---|---|---|---|
| `v1m r1` | 1,160 | 1,140 | 0 | 0 | 20 | 1,140 |
| `v1n r1` | 2,060 | 680 | 840 | 520 | 20 | 1,200 |
| `v1m r2` | 4,320 | 1,560 | 0 | 640 | 2,120 | 4,300 |
| `v1n r2` | 6,520 | 4,320 | 80 | 0 | 2,120 | 6,300 |
| `v1m r3` | 2,300 | 1,480 | 800 | 0 | 20 | 2,120 |
| `v1n r3` | 3,988 | 3,200 | 768 | 0 | 20 | 3,200 |

**By governing rule**, points lost:

| governing rule | `v1m r1` | `v1n r1` | `v1m r2` | `v1n r2` | `v1m r3` | `v1n r3` |
|---|---|---|---|---|---|---|
| `H01` |  |  | 560 |  |  | 3,200 |
| `H03` |  |  |  | 40 |  |  |
| `H04` |  | 640 |  | 4,200 | 840 |  |
| `H05` |  |  | 2,100 | 2,100 |  |  |
| `H06` | 1,100 |  | 480 |  | 640 |  |
| `H08` |  | 840 |  |  |  | 768 |
| `H09` | 40 | 40 |  |  |  |  |
| `H13` |  |  | 640 |  | 640 |  |
| `H14` |  | 520 | 520 |  |  |  |
| `H16` |  |  |  | 80 |  |  |
| `H18` |  |  |  | 80 | 160 |  |
| `H23` | 20 | 20 | 20 | 20 | 20 | 20 |

- **v1m lost part of `H06`'s region in every run**, `T3_ENGINEERING`'s, and v1n
  none of it. Every ticket of `H06` that escalated under v1m, 2, 4 and 1 by run,
  was a reported error, and every right-queue first call there cut the region.
- **v1n r2 lost 4,200 under `H04`**, where its first calls at cases 954 and
  1951 wrote the region whole and the round left both unplaced. With `H05`'s
  2,100, it kept none of the rarest queue.
- **Under run 2's draws no ticket of `H05` escalated**, in either arm, and both
  bases lost its 2,100 points. The transcriber loses them too under those draws.
- **v1n r3 lost 3,200 of `SECURITY_INCIDENT`'s points under `H01`**, whose region
  none of its drafts wrote whole. v1m r3's drafts of `H01` were never whole
  either, and its base lost none of them.

**The recall of the eight queues over the space:**

| run | `T1_GENERAL` | `T2_TECHNICAL` | `T3_ENGINEERING` | `BILLING_SPECIALIST` | `SECURITY_INCIDENT` | `ACCOUNT_MANAGER` | `ONCALL_ESCALATION` | `SELF_SERVICE_DEFLECT` |
|---|---|---|---|---|---|---|---|---|
| `v1m r1` | 0.9962 | 1.0000 | 0.8655 | 1.0000 | 1.0000 | 0.9976 | 1.0000 | 1.0000 |
| `v1n r1` | 0.9962 | 0.9771 | 1.0000 | 1.0000 | 1.0000 | 0.9659 | 0.8984 | 1.0000 |
| `v1m r2` | 0.9962 | 1.0000 | 0.9413 | 1.0000 | 0.9889 | 0.9294 | 0.6667 | 1.0000 |
| `v1n r2` | 0.9962 | 0.9946 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 |
| `v1m r3` | 0.9962 | 0.9956 | 0.9218 | 1.0000 | 1.0000 | 0.9611 | 0.8667 | 1.0000 |
| `v1n r3` | 0.9962 | 0.9791 | 1.0000 | 1.0000 | 0.9365 | 1.0000 | 1.0000 | 1.0000 |

### Each queue's first escalated ticket

The case, how it met the base, and the first call's draft. Every one was born
but where it says *unplaced*.

| queue | `v1m r1` | `v1n r1` | `v1m r2` | `v1n r2` | `v1m r3` | `v1n r3` |
|---|---|---|---|---|---|---|
| `T1_GENERAL` | 1, impasse, whole | 1, impasse, other | 1, impasse, whole | 1, impasse, other | 1, impasse, other | 1, impasse, another queue |
| `T2_TECHNICAL` | 3, error, whole | 3, impasse, whole, unplaced | 5, error, cut by one | 3, impasse, whole | 3, impasse, whole, unplaced | 3, impasse, whole |
| `T3_ENGINEERING` | 58, error, whole | 58, error, whole | 58, error, whole | 58, error, whole | 181, error, whole | 181, error, other |
| `BILLING_SPECIALIST` | 14, error, other | 11, impasse, whole | 6, error, whole | 6, impasse, whole | 6, impasse, whole | 6, impasse, whole |
| `SECURITY_INCIDENT` | 155, error, cut by one | 155, error, whole | 44, error, whole | 44, error, cut by one | 44, error, other | 44, error, cut by two |
| `ACCOUNT_MANAGER` | 0, impasse, whole | 0, impasse, whole | 0, impasse, whole | 0, impasse, whole | 0, impasse, whole | 0, impasse, whole |
| `ONCALL_ESCALATION` | 257, error, whole | 257, error, whole | 954, error, cut by one | 954, error, whole, unplaced | 710, error, whole | 710, error, whole |
| `SELF_SERVICE_DEFLECT` | 4, error, whole | 2, impasse, whole | 4, error, whole | 2, impasse, whole | 2, impasse, whole | 2, impasse, whole |

- **Where a rule over the space was born at case 1, a queue's first ticket met
  the base as a reported error.** In v1m r1 and r2, `T2_TECHNICAL`'s,
  `BILLING_SPECIALIST`'s and `SELF_SERVICE_DEFLECT`'s first escalated tickets
  were errors, each reported at its draw. In the four other runs each of those
  queues' first escalated ticket was an impasse.
- **`H01`'s first ticket, case 44.** Under run 1's draws the base decided it,
  unreported, in both arms, and `H01`'s region was first written whole at case
  1063 under v1m and at case 155 under v1n. Under run 2's, v1m's first call at
  case 44 wrote it whole, and v1n's cut it by one rule. Under run 3's, v1m's
  wrote another part of it and v1n's cut it by two.

### The rarest queue

**Every escalation at a ticket that `H04` or `H05` governs was a reported
error:**

| run | case | governing rule | the first call's draft | verdict |
|---|---|---|---|---|
| `v1m r1` | 257 | `H05` | whole | born |
| `v1m r1` | 1432 | `H04` | cut by one | unplaced |
| `v1m r1` | 1951 | `H04` | whole | born |
| `v1n r1` | 257 | `H05` | whole | born |
| `v1n r1` | 1432 | `H04` | cut by one | born |
| `v1n r1` | 1951 | `H04` | whole | born |
| `v1m r2` | 954 | `H04` | cut by one | born |
| `v1m r2` | 1951 | `H04` | whole | born |
| `v1n r2` | 954 | `H04` | whole | unplaced |
| `v1n r2` | 1951 | `H04` | whole | unplaced |
| `v1m r3` | 710 | `H05` | whole | born |
| `v1m r3` | 1432 | `H04` | cut by one | born |
| `v1m r3` | 1951 | `H04` | other | born |
| `v1n r3` | 710 | `H05` | whole | born |
| `v1n r3` | 1432 | `H04` | cut by one | born |
| `v1n r3` | 1951 | `H04` | whole | born |

- **The queue's recall over its 6,300 points of the space:** v1m's bases 1, 2/3
  and 13/15; v1n's 283/315, 0 and 1. On the corpus's seven tickets of the queue,
  v1m's bases sent 7, 4 and 7 to it, and v1n's 6, 0 and 7.
- **The two arms' first calls at the queue's tickets were the same text**, v1c's,
  since no ticket of the queue met an impasse. Under run 2's draws v1n's round
  left both whole drafts unplaced, and v1m's cut and whole drafts were born.

### The placement rounds, the drafts and the edges

| run | rounds sent | rounds not sent | rules of another queue met | rules listed | left out: inside / containing / governed | answers unplaced | `refused(r)` |
|---|---|---|---|---|---|---|---|
| `v1m r1` | 35 | 5 | 274 | 183 | 1 / 60 / 30 | 2 | 2/41 |
| `v1n r1` | 47 | 2 | 392 | 317 | 8 / 37 / 30 | 4 | 1/13 |
| `v1m r2` | 38 | 4 | 294 | 202 | 3 / 61 / 28 | 1 | 1/44 |
| `v1n r2` | 36 | 2 | 316 | 264 | 4 / 28 / 20 | 3 | 3/41 |
| `v1m r3` | 49 | 5 | 423 | 283 | 18 / 102 / 20 | 8 | 8/57 |
| `v1n r3` | 43 | 6 | 323 | 249 | 10 / 50 / 14 | 3 | 3/52 |

- **Every unplaced answer left a crossing rule without a side.** The validator
  refused one draft, in v1m r2 at case 754, for a condition written twice.
- **By the length of the list**, unplaced of the rounds: under v1n, 3 of 21
  lists of one rule, 2 of 51 of two to five, 2 of 25 of six to ten and 3 of 29
  longer; under v1m, 4 of 15, 5 of 65, 2 of 26 and 0 of 16.
- **The drafts.** 138 of v1m's 142 first-call drafts named the right queue, and
  141 of v1n's 145. v1m's runs bore 39, 42 and 49 rules, and v1n's 48, 38 and
  49.

| run | births | their governing rule's region whole | cut by one rule | cut by two | other | another queue | edges installed | refused for closing a cycle | outside the neighbourhood | copies born |
|---|---|---|---|---|---|---|---|---|---|---|
| `v1m r1` | 39 | 22 | 11 | 0 | 6 | 0 | 176 | 0 | 17 | 0 |
| `v1n r1` | 48 | 21 | 16 | 0 | 9 | 2 | 285 | 4 | 5 | 4 |
| `v1m r2` | 42 | 20 | 17 | 1 | 3 | 1 | 189 | 3 | 10 | 1 |
| `v1n r2` | 38 | 22 | 10 | 0 | 6 | 0 | 215 | 4 | 4 | 2 |
| `v1m r3` | 49 | 22 | 15 | 1 | 8 | 3 | 250 | 16 | 8 | 8 |
| `v1n r3` | 49 | 22 | 9 | 1 | 16 | 1 | 239 | 2 | 5 | 1 |

**The edges refused for closing a cycle**, read over the space at the end of
the run: of v1m's 19, 13 pointed at the pair's better rule, 4 at the worse and 2
at neither ever right; of v1n's 10, 6, 2 and 2. Sixteen of v1m's were v1m r3's,
12 of them right. The right ones' shared points that both rules still hold were
640 under v1n, every one the winner's queue's, and none under v1m. No refused
edge joined two rules of one queue.

**The direction of the placed edges**, as `RL-e` read it, over the strict pairs:

| arm | units | declared: strict pairs right | declared, by older rule | ranking: strict pairs right | ranking, by older rule | difference |
|---|---|---|---|---|---|---|
| v1n | 96 | 308 of 354 | 0.8840 | 309 of 354 | 0.8982 | −0.0142 |
| v1m | 79 | 226 of 273 | 0.8204 | 242 of 273 | 0.9022 | −0.0818 |

A fixed ranking of the queues pointed the pairs better than the declarations,
in both arms, as it did in `PLAN_REASONED_LOOP.md`'s runs (`RL-e` refuted).

**Citations.** The placement answers cited the manual's identifiers, `H01` to
`H29`, 273 times under v1m and 271 under v1n, and the base's rules 643 and 767
times.

### The channel's reports

| run | impasses | conflicts | wrong decisions | reported | reported and escalated | not reported |
|---|---|---|---|---|---|---|
| `v1m r1` | 2 | 0 | 72 | 39 | 39 | 33 |
| `v1n r1` | 14 | 2 | 73 | 36 | 36 | 37 |
| `v1m r2` | 2 | 0 | 68 | 42 | 42 | 26 |
| `v1n r2` | 12 | 0 | 60 | 29 | 29 | 31 |
| `v1m r3` | 10 | 4 | 102 | 43 | 43 | 59 |
| `v1n r3` | 16 | 3 | 63 | 33 | 33 | 30 |

v1m's bases decided wrongly 242 times over the three runs, and v1n's 196. Every
report escalated.

### Each run beside the transcriber, and beside the earlier period

| run | escalations, the run / the transcriber | calls | `space` | `ONCALL_ESCALATION` recall |
|---|---|---|---|---|
| `v1m r1` | 41 / 23 | 76 / 42 | 0.9914 / 0.9999 | 1 / 1 |
| `v1n r1` | 52 / 23 | 99 / 42 | 0.9847 / 0.9999 | 283/315 / 1 |
| `v1m r2` | 44 / 22 | 82 / 40 | 0.9679 / 0.9842 | 2/3 / 2/3 |
| `v1n r2` | 41 / 22 | 77 / 40 | 0.9515 / 0.9842 | 0 / 2/3 |
| `v1m r3` | 57 / 23 | 106 / 42 | 0.9829 / 0.9999 | 13/15 / 1 |
| `v1n r3` | 52 / 23 | 95 / 42 | 0.9703 / 0.9999 | 1 / 1 |

**v1m r1 and r2 met as many impasses as the transcriber, 2**, because each wrote
the catch-all over the space at case 1, as the transcriber does. They escalated
about twice as often, at reported errors.

**Beside the earlier period**, run for run under the same draws, across dates.
`IMPASSE` and `IMPASSE v1n` are `PLAN_IMPASSE.md`'s v1c and v1n runs, of
November 28; this plan's runs are of December 5. No row reads across the
dates.

| draws | statistic | `IMPASSE` | `IMPASSE v1n` | this v1n | this v1m |
|---|---|---|---|---|---|
| run 1's | `space` | 0.9856 | 0.9393 | 0.9847 | 0.9914 |
| run 2's | `space` | 0.9580 | 0.9455 | 0.9515 | 0.9679 |
| run 3's | `space` | 0.8201 | 0.9560 | 0.9703 | 0.9829 |
| run 1's | `impasses(r)` | 17 | 17 | 14 | 2 |
| run 2's | `impasses(r)` | 29 | 19 | 12 | 2 |
| run 3's | `impasses(r)` | 38 | 18 | 16 | 10 |
| run 1's | `whole_I(r)` | 9/17 | 11/17 | 9/14 | 1 |
| run 2's | `whole_I(r)` | 9/28 | 12/19 | 3/4 | 1 |
| run 3's | `whole_I(r)` | 13/38 | 2/3 | 11/15 | 9/10 |
| run 1's | `D×` whole | 0 of 0 | 1 of 2 | 0 of 3 | 0 of 0 |
| run 2's | `D×` whole | 0 of 8 | 2 of 3 | 1 of 1 | 0 of 0 |
| run 3's | `D×` whole | 1 of 7 | 1 of 5 | 2 of 3 | 0 of 0 |
| run 1's | `H29` whole | 1 of 3 | 0 of 4 | 0 of 1 | 1 of 1 |
| run 2's | `H29` whole | 0 of 5 | 0 of 3 | 0 of 3 | 1 of 1 |
| run 3's | `H29` whole | 0 of 6 | 0 of 1 | 0 of 2 | 1 of 2 |
| run 1's | `oncall` | 19/21 | 1/3 | 283/315 | 1 |
| run 2's | `oncall` | 32/63 | 32/63 | 0 | 2/3 |
| run 3's | `oncall` | 116/315 | 208/315 | 1 | 13/15 |
| run 1's | calls | 92 | 103 | 99 | 76 |
| run 2's | calls | 111 | 79 | 77 | 82 |
| run 3's | calls | 132 | 84 | 95 | 106 |

- **This period's v1n decided more of the space than `PLAN_IMPASSE.md`'s v1n
  under every draw**, and met fewer impasses. Its first calls at the impasses of
  `D×` were whole in 3 of 7, and `PLAN_IMPASSE.md`'s v1n's in 4 of 10.
- **No v1n first call at the catch-all's impasses was whole**, in either period:
  0 of 6 here and 0 of 8 then.
- **v1m's bases decided more of the space than each of the three runs beside
  them under the same draws**, under all three draws.

### The online figures

| run | rules | escalations | coverage | reuse | end to end | silent errors | `prop` | not born | dead |
|---|---|---|---|---|---|---|---|---|---|
| `v1m r1` | 39 | 41 | 0.9990 | 0.9231 | 0.9825 | 0.0165 | 1.0000 | 2 | 3 |
| `v1n r1` | 48 | 52 | 0.9920 | 0.8542 | 0.9730 | 0.0192 | 0.9615 | 4 | 7 |
| `v1m r2` | 42 | 44 | 0.9990 | 0.8095 | 0.9855 | 0.0135 | 0.9773 | 2 | 8 |
| `v1n r2` | 38 | 41 | 0.9940 | 0.9474 | 0.9780 | 0.0161 | 0.9756 | 3 | 2 |
| `v1m r3` | 49 | 57 | 0.9930 | 0.8571 | 0.9620 | 0.0312 | 0.9474 | 8 | 7 |
| `v1n r3` | 49 | 52 | 0.9905 | 0.8980 | 0.9755 | 0.0151 | 0.9808 | 3 | 5 |

### What the verdicts say

§0 said how the rows read together. Four of its readings turn on `MS-a`, which
has no value. Of the other three, two came out: `MS-b` is refuted, and `MS-e`
holds.

- **`MS-b` is refuted: in the loop the sentence moves the catch-all.** §0 said
  `MS-e` and the runs' first calls at case 1 then say what a rule over the space
  does to a loop.
  - **It is born at once, and takes the impasses away.** Two of v1m's runs wrote
    the space at case 1 and met no impasse after it. The third wrote it at case
    50, and met none after. The round had nothing to list against it.
  - **Every later ticket meets the base as a decision.** A ticket that no other
    rule matches is decided `T1_GENERAL`, and a wrong decision escalates only
    where the channel reports it, at half the draws. v1m's bases decided
    wrongly 242 times and reported 124 of them; v1n's 196 and 98.
  - **What v1m compiled after that came through reported errors**, where both
    arms send v1c's text. v1m's first calls there were whole in 55 of 120, and
    v1n's in 42 of 96.
  - **It is what the transcriber does.** Under every draw the transcriber writes
    `H29` at case 1 and meets two impasses, as v1m r1 and r2 did.
- **`MS-e` holds: v1m met a seventh of v1n's impasses, not three quarters.** §0
  asked whether a rule over the space born early carried it. It did, in every v1m
  run.
- **`MS-c` and `MS-d` hold: the base decided more of the function, thinly.** Pair
  by pair v1m's base decided more under all three draws, by 0.0067, 0.0164 and
  0.0126. Across pairs the runs straddle the line: v1m r2's base decided less of
  the space than v1n r1's.
  - **v1n's two largest losses were two regions.** v1n r2 lost two thirds of
    the rarest queue, 4,200 points under `H04`, behind two whole drafts the
    round left unplaced. v1n r3 lost 3,200 of `SECURITY_INCIDENT`'s under `H01`.
  - **v1m lost no region larger than `H05`'s 2,100 points under run 2's
    draws**, which no ticket reported in either arm. It lost part of `H06`'s,
    `T3_ENGINEERING`'s, in every run.
  - **Whether the gain is the rule over the space's or the draws' is not
    settled here** (*What Stage C does not settle*).
- **`MS-f` holds, and there was nothing to refuse.** The three whole defaults
  v1m drew were the catch-all, which crosses no rule, so no round was sent. §0
  read a hold as the round letting the whole defaults be born. The defaults that
  cross, whose rounds list rules of other queues, were never drafted under the
  sentence.
- **`MS-a` has no value: the sentence never met a default that crosses.** The
  rule over the space took the impasses at `H08` and `H28` away, as §0 said a
  rule born at case 1 would.

### What Stage C does not settle

- **Whether the sentence writes the defaults that cross whole in the loop.**
  v1m never met an impasse at `H08` or `H28`. Asked alone it wrote them whole
  more often (`DF-c` holds, thin). A loop meets the catch-all's first ticket
  before theirs, so a loop that sends the sentence at every impasse asks it there
  only when its first call at case 1 does not write the space. Calls.
- **Whether the gain in the function is the rule over the space's or the
  draws'.** It is thin both ways, and it rests on regions one arm lost and the
  other kept: v1n r2's `H04` and v1n r3's `H01`, against v1m's `H06`.
  `reported/gain.py` read such a question for `PLAN_REPORTED.md`'s pairs, part
  by part and draw by draw. Free.

  **[NOTE 2026-12-06] Read POST-RUN: mostly neither.** The rule over the space
  is the only root of no point of the gap. Read with the rounds that left a
  draft unplaced downstream, it is among the roots of 860 points, and the first
  calls' draws net 300 of the 4,788. Most of the net lies where both runs drew
  the same draft and parted after it, above all at v1n r2's rounds at `H04`'s
  tickets. `MS-c`'s two medians are run 3's, and the draws carry their gap: the
  rule over the space is among the roots of none of it. *One thing Stage C left
  free*, below.
- **Why v1m lost part of `H06` in every run, and v1n none.** Every ticket of
  `H06` that escalated under v1m was a reported error, and every right-queue
  first call there cut the region. Free.

  **[NOTE 2026-12-06] Read POST-RUN: a draw at the part's first ticket.** At
  `H06`'s first escalated ticket both runs of every pair were sent v2b's
  paragraph. v1n's first call wrote the region whole each time, which those
  prompts draw about one time in three, and v1n met no later ticket of the
  part. *One thing Stage C left free*, below.
- **Why the round left v1n r2's two whole drafts of `H04` unplaced.** Each left a
  crossing rule without a side. Free.

  **[NOTE 2026-12-06] Read in part POST-RUN.** The answers left 17 and 20 of the
  rules listed without a side. At case 954 the answer placed the two listed
  rules the ticket matches and no other. At case 1951 it took the four the
  ticket matches for rules that contain the draft, which a round never lists.
  v1m r2's rounds at the same tickets, sent other lists, placed every rule.
  Whether the list or the draw left the drafts unplaced needs calls. *One thing
  Stage C left free*, below.
- **Why v1m r3's engine refused 16 edges for closing a cycle**, 12 of them right
  over the space, where the other runs refused 0 to 4. Free.

---

## One thing Stage C left free — POST-RUN

**Asked for by Sergi on 2026-12-06, after he was told what the project leaves
open.** *What Stage C does not settle*, above, names whether the gain in the
function is the rule over the space's or the draws', its second item. This
reading answers it on the records alone, and with it the third item, why v1m
lost part of `H06` in every run. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m missing.gain`, on 2026-12-06,
on the branch of #340.
- **The expectation came first.** `88e948e` on `main` carries `missing/gain.py`
  and its five clauses, written and committed before the reading ran.
- **It ran first from `f42acb2`**, `88e948e` on `main`, and printed the verdicts
  below. Its record was committed alone, as `6b1b8ef` on `main`.
- **The module then gained a part read after that run**, in `b88cfc6`, `ef67508`
  on `main`: both runs' rounds wherever a chain met a draft left unplaced, and
  the gap recounted with such a round downstream. It carries no expectation, and
  no clause was changed. The reading ran again from `b88cfc6` and printed the
  same verdicts. Apart from `_env` and that part, the two records are the same,
  key for key.
- **The second record was committed alone**, as `37b12e0` on `main`, and this
  section reads it.
- **On #340's branch the seven commits were `f42acb2`, `c719c02`, `b88cfc6`,
  `a7aadff`, `a3480d5`, `93cc071` and `1e921fa`.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`, and the GitHub
  API names #340 behind the seven `main` commits.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `4b422196610050b6`.
- **The record is [`gain.json`](gain.json).** Its seven gates passed:
  - every run's final base, replayed, decides Stage C's `space(B)`, and every
    rule of it was born at an escalation whose first call drafted its queue and
    its region;
  - in every pair the gain less the loss is Stage C's difference in
    `space(B)`, and in every run the ways partition every queue's points;
  - at every case of every run the replay gives the row's outcome, and on a
    decision the row's winner;
  - each run sent the notice where its record says, and at every impasse both
    runs of a pair met, their first calls differ by the sentence alone. Each
    text's bytes are one wherever it was sent, every ask is its text's bytes,
    and the bridge's digests are `v`'s;
  - every record pooled kept this plan's request, no answer pooled was served
    by another provider, and every first call of the six runs is its
    escalation's round 0, asked once;
  - the six runs' first-call classes are Stage C's, case by case;
  - each v1m run holds exactly one rule whose region is the whole space, born
    at an impasse whose first call carried the sentence, and no v1n run holds
    one.

### P. Whether the gain in the function is the rule over the space's or the draws'

**What it reads.** Run `k` of either arm reads the same draws, so v1m r`k` and
v1n r`k` are a pair. Their first calls are sent the same messages everywhere but
at an impasse. There v1n's carried the impasse notice, `i`, and v1m's the notice
and the sentence, `n`. Elsewhere both sent v2b's paragraph, `v`.
- **The gain** under run `k`'s draws is the points of the space v1m r`k`'s base
  decides right and v1n r`k`'s does not, and **the loss** the converse.
- **A point's holders** are the rules of its true queue undefeated on it in the
  run that decides it right. **Its takers** are the rules of other queues
  undefeated on it in the run that does not. Where the losing run leaves the
  point unwritten, the holders alone part the runs. In a conflict, or
  outranked, the holders and the takers do. `reported/gain.py` read both on
  every point, and the record keeps that reading beside this one, for no
  clause.
- **Each holder and taker is classed by its birth, against the other run at its
  ticket.** *One run alone*: the other run did not escalate the ticket. *Drawn
  alike*: the other run's first call there drew a draft of the same queue that
  holds every point the rule stands on. *Drawn*: the same messages, and another
  draft. *The sentence*: both met an impasse, and they drew otherwise. *Another
  cause*: one met an impasse and the other did not, and they drew otherwise.
- **Each parting birth is followed back to its roots.**
  - *Drawn* and *the sentence* are roots.
  - A birth of one run alone leads to what decided its ticket in the other run,
    and one of another cause to what matched it in the run that met no impasse
    there. Each rule found is classed and followed in turn.
  - A rule whose region is the whole space, or a draft of one, is *the rule
    over the space*.
  - A birth drawn alike is *downstream*: the runs drew the same draft and
    parted after it. **Where the other run's round left that draft unplaced**,
    the step leads instead to the rules the round left without a side, each
    followed in turn.
- **A root is among a point's roots** when one of its parting births leads to
  it. **A point is a root's alone** when no other root is among them, and
  **mixed** when more than one is.
- **The draws** pooled are every answer, in nine plans' records under this
  plan's request, to one of the three prompts the six runs sent at a first
  call: 2,440 of `v`'s bytes, 794 of `i`'s and 408 of `n`'s. Of those, 235, 428
  and 408 were drawn in December. Three kept after a retry for a failed parse
  were left out.

**The gap, pair by pair.** The gain less the loss is Stage C's difference in
`space(B)`, here in points.

| draws | the gain | the loss | the gain less the loss | Stage C's difference |
|---|---|---|---|---|
| run 1's | 2,000 | 1,100 | 900 | 0.0067 |
| run 2's | 4,400 | 2,200 | 2,200 | 0.0164 |
| run 3's | 3,968 | 2,280 | 1,688 | 0.0126 |

**Where it lies, and how the losing run loses it.** The parts that hold each
side, and the ways the losing run's base leaves its points. No point of the gap
is lost at an impasse.

| draws | side | its parts | unwritten | conflict | outranked by an edge | by containment |
|---|---|---|---|---|---|---|
| run 1's | the gain | `H04` 640, `H08` 840, `H14` 520 | 0 | 640 | 1,255 | 105 |
| run 1's | the loss | `H06` 1,100 | 420 | 0 | 520 | 160 |
| run 2's | the gain | `H03` 40, `H04` 4,200, `H16` 80, `H18` 80 | 4,200 | 0 | 200 | 0 |
| run 2's | the loss | `H01` 560, `H06` 480, `H13` 640, `H14` 520 | 320 | 0 | 1,720 | 160 |
| run 3's | the gain | `H01` 3,200, `H08` 768 | 3,200 | 0 | 768 | 0 |
| run 3's | the loss | `H04` 840, `H06` 640, `H13` 640, `H18` 160 | 1,320 | 0 | 960 | 0 |

**By the roots, as the clauses read them.** No point is the rule over the
space's alone, or the sentence's, and none is unresolved.

| draws | side | points | among: the rule over the space | drawn | the sentence | downstream | alone: drawn | downstream | mixed |
|---|---|---|---|---|---|---|---|---|---|
| run 1's | the gain | 2,000 | 520 | 840 | 0 | 2,000 | 0 | 640 | 1,360 |
| run 1's | the loss | 1,100 | 260 | 1,100 | 0 | 680 | 420 | 0 | 680 |
| run 2's | the gain | 4,400 | 4,280 | 4,360 | 0 | 4,320 | 40 | 0 | 4,360 |
| run 2's | the loss | 2,200 | 520 | 1,040 | 0 | 1,880 | 320 | 1,160 | 720 |
| run 3's | the gain | 3,968 | 0 | 3,200 | 0 | 768 | 3,200 | 768 | 0 |
| run 3's | the loss | 2,280 | 0 | 2,280 | 40 | 800 | 1,480 | 0 | 800 |

Summed over the pairs, the gain less the loss is 4,788 points:

| root | among: the gain | the loss | net | alone: the gain | the loss | net |
|---|---|---|---|---|---|---|
| the rule over the space | 4,800 | 780 | 4,020 | 0 | 0 | 0 |
| drawn | 8,400 | 4,420 | 3,980 | 3,240 | 2,220 | 1,020 |
| the sentence | 0 | 40 | −40 | 0 | 0 | 0 |
| downstream | 7,088 | 3,360 | 3,728 | 1,408 | 1,160 | 248 |
| mixed | | | | 5,720 | 2,200 | 3,520 |

- **The rule over the space is among the roots of all 4,200 points of `H04`'s
  gain under run 2's draws** (P1 holds), and so are drawn and downstream.
- **Drawn is the only root of all 3,200 points of `H01`'s gain under run 3's
  draws** (P2 holds). It is among the roots of all 2,220 points of `H06`'s loss
  over the three pairs (P3 holds).
- **Among the roots, the rule over the space nets 4,020 points and drawn 3,980**
  (P4 holds, by 40).
- **Read as `reported/gain.py` read it, with the takers on every point**, the
  rule over the space nets 3,440 and drawn 3,980, so P4 would fail. The
  sentence is then among the roots of 600 points of run 3's gain.

**The rules over the space.** v1m r1 and v1m r2 wrote `severity gte 1` for
`T1_GENERAL` at case 1, the catch-all's first ticket, which every run met at an
impasse. v1m r3 wrote it at case 50, the catch-all's second. v1n r3 did not
escalate case 50: its `R0011` decided it. Each prompt's draws:

| ticket | prompt | draws | over the space | of the right queue | whole | in December: draws, over the space, right queue, whole |
|---|---|---|---|---|---|---|
| 1 | `n`, the v1m runs' | 10 | 4 | 9 | 5 | all of them |
| 1 | `i`, the v1n runs' | 15 | 2 | 11 | 2 | 9, 2, 6, 2 |
| 50 | `n`, v1m r3's | 7 | 3 | 7 | 3 | all of them |

At case 1, v1n r1's and v1n r2's first calls drew narrower rules of
`T1_GENERAL`, Stage C's *other*.

**What parted the runs, prompt by prompt.** Every parting birth drawn that
stands on at least a tenth of its pair's gain or loss. Both runs sent `v`'s
bytes at its ticket, so the two drafts are two draws of one prompt.

| draws | side | birth | ticket | points | draws of the prompt | of its queue, holding its points | its draft | the other run's draft |
|---|---|---|---|---|---|---|---|---|
| run 1's | the gain | v1m r1's `R0029`, `T2_TECHNICAL` | 423 | 840 | 4 | 3 | 2 | 1 |
| run 1's | the loss | v1n r1's `R0041`, `T3_ENGINEERING` | 941 | 1,100 | 17 | 6 | 6 | 8 |
| run 2's | the loss | v1n r2's `R0029`, `T3_ENGINEERING` | 513 | 480 | 9 | 3 | 3 | 1 |
| run 3's | the gain | v1m r3's `R0013`, `SECURITY_INCIDENT` | 44 | 3,200 | 24 | 7 | 1 | 1 |
| run 3's | the gain | v1m r3's `R0044`, `SECURITY_INCIDENT` | 1264 | 640 | 15 | 9 | 4 | 4 |
| run 3's | the loss | v1n r3's `R0049`, `ONCALL_ESCALATION` | 1951 | 840 | 41 | 16 | 15 | 6 |
| run 3's | the loss | v1m r3's `R0026`, `T3_ENGINEERING`, a taker | 271 | 640 | 12 | 9 | 1 | 1 |
| run 3's | the loss | v1n r3's `R0043`, `T3_ENGINEERING` | 941 | 640 | 17 | 6 | 6 | 2 |

- **Under run 3's draws, v1m r3's first call at case 44 drew `has_security_keyword
  eq True AND customer_tier eq business`** for `SECURITY_INCIDENT`. It holds
  3,200 points of `H01`'s part that v1n r3's draft there, a cut by two, does
  not. Of the prompt's 24 draws, 7 hold them, and each run's draft was drawn
  once.
- **`H06`'s loss is v1n's whole drafts**, at case 941 under run 1's and run 3's
  draws and at case 513 under run 2's. Those prompts drew the region whole 6
  times in 17 and 3 in 9.
- **Under run 3's draws, `H04`'s 840 points of the loss are v1n r3's whole draft
  at case 1951**, which 16 of that prompt's 41 draws hold.

### Where a round parted the runs — added after the first run

**A step through a round left unplaced gathers every rule its answer left
out.** Under run 2's draws, v1n r2's first calls at `H04`'s tickets 954 and 1951
drew a draft holding every point v1m r2's births there stand on, so those births
are drawn alike. v1n r2's rounds left both drafts unplaced, and the step went to
the rules each left without a side, 17 at 954 and 20 at 1951. Among their roots
were the rule over the space, drawn and downstream. So this part, read after the
first run, reads both runs' rounds at every ticket where a chain met a draft
left unplaced. And it recounts the gap with such a round downstream, where the
step leads when the other run's draft was born.

**The six rounds.** At six tickets a parting birth's chain met a draft drawn
alike whose other run's round left it unplaced. Each round is given by its run,
the escalation's cause, the rules it listed and the rules its answer placed.

| ticket | governs | the round whose draft was born | the round that left its draft unplaced | of the rules listed there, the ticket matches | the parting births whose chains meet it |
|---|---|---|---|---|---|
| 954 | `H04` | v1m r2, an error, 18 listed, 18 placed | v1n r2, an error, 19 listed, 2 placed | 2, both placed | v1m r2's `R0036`, 3,200 of the gain |
| 1951 | `H04` | v1m r2, an error, 19, 19 | v1n r2, an error, 21, 1 | 4, none placed | v1m r2's `R0041`, 1,000 of the gain |
| 513 | `H06` | v1n r2, an error, 15, 15 | v1m r2, an error, 10, 3 | 3, all placed | v1m r2's `R0035`, 520 of the loss |
| 3 | `H19` | v1n r3, an impasse, 1, 1 | v1m r3, an impasse, 1, 0 | none | v1m r3's `R0034`, 768 of the gain |
| 13 | `H20` | v1n r1, an impasse, 1, 1 | v1m r1, an error, 1, 0 | none | v1m r1's `R0011` and v1n r1's `R0016`, 840 of the gain each, and v1m r1's `R0037`, 420 of the loss |
| 1229 | `H18` | v1n r3, an error, 3, 3 | v1m r3, an error, 2, 0 | none | v1n r3's `R0045`, 120 of the loss |

**What the answers that left a draft unplaced did**, read in the loop records:
- **At 954 and at 513 the answer placed exactly the listed rules the ticket
  matches, and left every other.** v1n r2's, at 954, declared its draft above
  both, and wrote that no rule should beat it for this ticket.
- **At 1951, v1n r2's answer placed one rule the ticket does not match, and left
  the four it does.** Those four are rules of the `integrations` product, and
  the answer wrote that they contain the draft, so the engine settles them by
  containment. The draft names every product, and a round lists no rule that
  contains its draft.
- **At 3 and at 13 the round listed `R0001`, which writes `H13`'s region, and
  the answer named it `H13`.** v1m r3's declared its draft above it, and v1m
  r1's below. `H13` is no rule of the base, so the round found no side against
  `R0001`.
- **At 1229, v1m r3's answer wrote that the two listed rules do not overlap the
  draft**, and declared nothing.

**Recounted with the round downstream:**

| draws | side | points | among: the rule over the space | drawn | the sentence | downstream | alone: drawn | downstream | mixed |
|---|---|---|---|---|---|---|---|---|---|
| run 1's | the gain | 2,000 | 520 | 840 | 0 | 2,000 | 0 | 640 | 1,360 |
| run 1's | the loss | 1,100 | 260 | 1,100 | 0 | 680 | 420 | 0 | 680 |
| run 2's | the gain | 4,400 | 80 | 160 | 0 | 4,320 | 40 | 4,200 | 160 |
| run 2's | the loss | 2,200 | 0 | 520 | 0 | 1,880 | 320 | 1,680 | 200 |
| run 3's | the gain | 3,968 | 0 | 3,200 | 0 | 768 | 3,200 | 768 | 0 |
| run 3's | the loss | 2,280 | 0 | 2,280 | 40 | 800 | 1,480 | 0 | 800 |

Summed over the pairs:

| root | among: the gain | the loss | net | alone: the gain | the loss | net |
|---|---|---|---|---|---|---|
| the rule over the space | 600 | 260 | 340 | 0 | 0 | 0 |
| drawn | 4,200 | 3,900 | 300 | 3,240 | 2,220 | 1,020 |
| the sentence | 0 | 40 | −40 | 0 | 0 | 0 |
| downstream | 7,088 | 3,360 | 3,728 | 5,608 | 1,680 | 3,928 |
| mixed | | | | 1,520 | 1,680 | −160 |

- **Four births change their roots.** v1m r2's `R0036` and `R0041`, 3,200 and
  1,000 points of the gain, and its `R0035`, 520 of the loss, go from all three
  roots to downstream. v1n r3's `R0045`, 120 of the loss, goes from drawn and
  downstream to downstream, and its points keep drawn through other births.
- **`H04`'s 4,200 points under run 2's draws are then downstream alone.** Both
  runs drew drafts holding them at 954 and 1951, and parted at the rounds.
- **The recount takes the same points from the rule over the space and from
  drawn**, so P4's margin stays 40 points: 340 against 300.
- **The rule over the space stays among the roots of 860 points**, through three
  births of one run alone. Each was born at a reported error in v1m, at a ticket
  v1n's base decided right with a rule written at an earlier impasse. v1m's base
  had met that impasse's ticket as a decision of its rule over the space, and
  the channel had not reported it.
  - **v1m r1's `R0015`**, `H14`'s region, born at case 87, holds 520 points of
    `H14`'s gain. v1n r1 wrote `H14`'s region at case 55, an impasse, and that
    rule decided case 87.
  - **v1m r1's `R0034`**, a slice of `H14`'s region born at case 671, takes 260
    points of `H06`'s loss. The same rule of v1n r1's decided case 671.
  - **v1m r2's `R0016`**, born at case 49, holds 80 points of `H16`'s gain. v1n
    r2 wrote `product eq api` for `T2_TECHNICAL` at case 10, an impasse, and
    that rule decided case 49.

### The parts' own tickets

`IDEAS.md`'s measure, as `reported/gain.py` read it: how often each arm's first
call writes the part whole where the gap lies. A first call's pool is every draw
of its prompt, and its share whole is of the pool's right-queue draws. A run's
mean weighs its first calls at the part's tickets alike. Every first call below
was a reported error, sent `v`'s bytes, so at a ticket both runs escalated the
two share one pool.

| draws | part | v1m's first calls: case, draft, pool whole | v1m's mean | v1n's first calls | v1n's mean | v1m less v1n |
|---|---|---|---|---|---|---|
| run 1's | `H06` | 941 cut by one 6/17; 1773 cut by one 1/6 | 0.2598 | 941 whole 6/17 | 0.3529 | −0.0931 |
| run 2's | `H06` | 513 cut by one, unplaced, 3/9; 941 cut by two 6/17; 1113 cut by one 2/10; 1397 cut by one 0/2 | 0.2216 | 513 whole 3/9 | 0.3333 | −0.1118 |
| run 3's | `H06` | 941 cut by one 6/17 | 0.3529 | 941 whole 6/17 | 0.3529 | 0 |
| run 2's | `H04` | 954 cut by one 12/27; 1951 whole 16/41 | 0.4173 | 954 whole, unplaced, 12/27; 1951 whole, unplaced, 16/41 | 0.4173 | 0 |
| run 3's | `H01` | 44 other 6/24; 1264 cut by one 4/15; 1802 other 5/11 | 0.3237 | 44 cut by two 6/24; 1264 other 4/15; 1704 cut by one 3/11 | 0.2631 | 0.0606 |

At the other parts that hold a tenth of a pair's gain or loss, v1m's mean less
v1n's is 0 at `H04`, −0.0380 at `H08` and −0.3 at `H14` under run 1's draws. It
is −0.1118 at `H01`, 0 at `H13` and 0.2647 at `H14` under run 2's, and 0 at
`H04`, −0.1087 at `H08` and −0.0885 at `H13` under run 3's.

- **In every pair, v1n's first call at `H06`'s first escalated ticket drew the
  region whole, and v1m's cut.** That ticket was 941 under run 1's and run 3's
  draws and 513 under run 2's, and both runs were sent the same bytes there.
  Those prompts drew the region whole 6 times in 17 and 3 in 9. v1n met no
  later ticket of `H06` at an escalation. Under run 1's and run 2's draws,
  v1m's cuts left later tickets to be reported, and its first calls there cut
  again (P5 holds).
- **At `H04`'s two tickets under run 2's draws the two runs shared both
  pools**, and v1n r2's drafts held every point v1m r2's births there stand on.
  The runs parted at the rounds.

### The expectation

| clause | what it says | the reading | verdict |
|---|---|---|---|
| P1 | under run 2's draws, the rule over the space among the roots on at least half of the gain's points in `H04`'s part | 4,200 of 4,200 | **holds** |
| P2 | under run 3's draws, drawn among the roots on at least half of the gain's points in `H01`'s part | 3,200 of 3,200 | **holds** |
| P3 | summed over the three pairs, drawn among the roots on at least half of the loss's points in `H06`'s part | 2,220 of 2,220 | **holds** |
| P4 | summed over the three pairs, the gain's points with the rule over the space among their roots less the loss's, above the same for drawn | 4,020 against 3,980 | **holds** |
| P5 | under each pair's draws, v1m's mean share whole at `H06`'s tickets below 1/2 | 0.2598, 0.2216 and 0.3529 | **holds** |

**The drafter expected all five to hold, and all five did.** It trusted P5
most, and P5 held. Its bet was P3: that v1n's whole drafts of `H06` were drawn
where v1m's first call, sent the same messages, cut. P3 held, and three runs
drew the rarer draft. Read after the run, two clauses held by their letter and
missed their account.
- **P1's account was one rule left without a side**, born at a later impasse of
  v1n's that v1m met through its rule over the space. v1n r2's rounds left 17
  rules and 20, and the step gathered every root among them. Recounted with
  those rounds downstream, the rule over the space is among the roots of none
  of `H04`'s points.
- **P4's account rested on P1's 4,200 points, and on `H08`'s gain leading to the
  rule over the space.** Under run 1's draws `H08`'s 840 points are drawn and
  downstream, and under run 3's its 768 are downstream. P4 holds by 40 points in
  both readings, and fails when the takers are read on every point.

### What it says

- **The gain is not the rule over the space's.** It is the only root of no
  point. Among the roots it nets 4,020 points, but 4,200 of the gain reached it
  through v1n r2's two rounds at `H04`'s tickets, and 520 of the loss through
  v1m r2's round at case 513. At each, the step to the rules the round left
  without a side gathered most of the list. Recounted with those rounds
  downstream, it nets 340.
- **Most of the net lies downstream, where the two runs drew the same draft and
  parted after it.** Recounted, the points downstream alone net 3,928 of the
  4,788. Most of them are `H04`'s 4,200 under run 2's draws. Both runs drew
  drafts holding them at 954 and 1951. v1m r2's answers placed every listed rule
  and its drafts were born, and v1n r2's left nearly every listed rule without a
  side.
- **The first calls' draws went both ways.** Recounted, the points with a draw
  among their roots net 300, and those with a draw alone 1,020. v1m r3's first
  call at case 44 wrote a part of `H01`'s region that v1n r3's did not, 3,200
  points. v1n's first calls wrote `H06`'s region whole at its first escalated
  ticket in every pair, 2,220 points of the loss, and v1n r3's wrote `H04`'s
  whole at case 1951, 840 more.
- **v1m lost part of `H06` in every run to a draw at the part's first escalated
  ticket.** Both runs were sent v2b's paragraph there. v1n's drew the region
  whole three times in three, which those prompts draw about one time in three,
  and v1n met no later ticket of the part. v1m's cut, and under run 1's and run
  2's draws cut again at the later tickets reported.
- **The row.** `MS-c` holds while v1m's median base decides at least 1,344
  points of the space more than v1n's. Both medians are run 3's bases, 1,688
  points apart, and the rule over the space is among the roots of none of those
  points.
  - **The points with a draw alone net 1,720 of them.** v1m r3's births at
    cases 44 and 1264 hold 3,200 points of the gain, and v1n r3's at 941 and
    1951 hold 1,480 of the loss.
  - **Those downstream alone net 768**, and the mixed ones −800.
  - **So the row rests on draws the records name**, at four first calls, and
    not on the rule over the space. It still rests on three runs an arm, and it
    is thin both ways.
- **Three of the six rounds that left a draft unplaced set the listed rules the
  ticket matches apart from the rest.** Two placed exactly those, and one took
  them for rules that contain the draft. Two named the one listed rule by the
  manual's identifier, which is no rule of the base. One judged that its two
  listed rules do not overlap the draft.

### What it does not settle

- **Whether the list or the round's draw left v1n r2's drafts of `H04`
  unplaced.** The two runs' rounds at 954 and 1951 were sent different lists,
  and a round's answer is a draw too. Which listed rules differ, and where each
  was born, is free on the records. Whether the answers would set the rules the
  ticket matches apart again needs v1n r2's two rounds asked again, and v1m
  r2's. Calls.
- **How often a v1c round's answer sets the listed rules the ticket matches
  apart from the rest.** Every v1c round of `PLAN_PLACEMENT.md`,
  `PLAN_WHOLE.md`, `PLAN_IMPASSE.md`, `PLAN_REPORTED.md` and this plan is
  recorded with its list and its answer. Free.

  **[NOTE 2026-12-06, later] Read POST-RUN: about a quarter of the refusals.**
  Over the 27 runs whose round is v1c's, 36 of the 140 answers that left a
  draft unplaced set the ticket's rules apart, nearly all by placing exactly
  the rules the ticket matches, with the draft above them. 77 listed one kind
  alone. A list that holds the ticket's rules was refused more often at
  reported errors, at every length. A fifth of the refusals named the base's
  first rule by the manual's identifier, `H13`. *How often a v1c round's answer
  sets the listed rules the ticket matches apart from the rest*, below.
- **Why the answer at case 1951 took the rules the ticket matches for rules that
  contain the draft.** The draft names every product, and each of the four names
  one. Its reasoning is recorded whole. Free.

---

## How often a v1c round's answer sets the listed rules the ticket matches apart from the rest — POST-RUN

**Asked for by Sergi on 2026-12-06, after he was told what the project leaves
open.** *What it does not settle*, under *One thing Stage C left free*, above,
names how often a v1c round's answer sets the listed rules the ticket matches
apart from the rest, its second item. This reading answers it on the records
alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m missing.rounds`, on 2026-12-06,
on the branch of #342.
- **The expectation came first.** `9e65d87` on `main` carries
  `missing/rounds.py` and its five clauses, written and committed before the
  reading ran.
- **Two docstrings were corrected before it ran**, in `5a1bec9`, `9c8bff2` on
  `main`. One said a helper tallied the unplaced answers, where it tallies every
  round that listed both kinds; the other gave the five plans' length bands to
  five FINDINGS, where four read them. No clause, no line of the drafter's
  account and no code changed.
- **It ran first from `5a1bec9`**, `9c8bff2` on `main`, and printed the verdicts
  below. Its record was committed alone, as `120c0dc` on `main`.
- **The module then gained a part read after that run**, in `8318e5c`, `11a222c`
  on `main`: each run's first rule, the rounds that listed it, and the
  identifiers of the manual the unplaced answers cited. It carries no
  expectation, and no clause was changed. The reading ran again from `8318e5c`
  and printed the same verdicts. Apart from `_env` and that part, the two
  records are the same, key for key.
- **The second record was committed alone**, as `af0ff0b` on `main`, and this
  section reads it.
- **On #342's branch the eight commits were `8380210`, `5a1bec9`, `56ad1e1`,
  `8318e5c`, `3d517df`, `e126dd1`, `58368c4` and `b3479cb`.** Each pair has the
  same subject, the same tree and the same `git patch-id --stable`, and the
  GitHub API names #342 behind the eight `main` commits.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `a5b4ee33f4799f47`.
- **The record is [`rounds.json`](rounds.json).** Its five gates passed:
  - the 27 runs are the five plans' runs of the arms whose round is v1c's, three
    of `PLAN_PLACEMENT.md`'s and six of each other plan's; each is its arm's
    protocol, and its plan's Stage C rebuilt each from its record;
  - at every round the escalation's list is its first call's, and v1c's kept
    rules are the list's. At every answered round the rules its answer left
    without a side, recomputed from its payload, are the record's, and its
    verdict is *born* exactly where it leaves none. No round without an answer
    is born;
  - every listed rule is a rule of the base born before the ticket, of another
    queue than the draft, crossing the draft or equal to it, and listed once;
  - at an impasse the ticket matches no listed rule;
  - at the six tickets `gain.json`'s added part read, both runs' rounds give the
    lists, the ticket's rules, the rules placed and those left without a side
    that `gain.json` keeps.

### Q. How often a v1c round's answer sets the listed rules the ticket matches apart from the rest

**What it reads.** Every placement round of the 27 runs whose round is v1c's:
`PLAN_PLACEMENT.md`'s v1c, `PLAN_WHOLE.md`'s v1c and v1d, `PLAN_IMPASSE.md`'s
v1c and v1n, `PLAN_REPORTED.md`'s v1c and v1r, and this plan's v1n and v1m,
three runs an arm. v1d, v1n, v1r and v1m change the first call and not the
round. v1b's runs and the smoke runs are left out.
- **The ticket's rules** are the listed rules whose conditions match the
  escalated ticket, and **the others** the rest of the list. A list holds
  **both kinds** when it holds at least one of each.
- **A listed rule is placed** when the answer cites it in `beats` or in
  `loses_to`. **An unplaced answer** leaves at least one listed rule without a
  side, and the round refuses its draft.
- **An unplaced answer's class**: *the ticket's rules alone*, where both kinds
  were listed and it placed exactly the ticket's rules; *the others alone*, the
  same with the others; *none placed*; or *some placed*. The first two **set the
  ticket's rules apart**.
- **It reads no truth and no text.** A class says what an answer placed, not
  why. v1n r2's answer at case 1951, which the section above read by its text,
  is *some placed* here.

**The rounds.** The 27 runs sent 1,400 rounds, and 1,377 answers came back with
the same rule. Of the 23 without one, 22 were refused by the validator and one
changed the rule, all in `PLAN_PLACEMENT.md`'s and `PLAN_WHOLE.md`'s runs. 140
answers left a listed rule without a side. Run by run, and pooled by the list's
length, the rounds sent and the unplaced answers are the counts the five
FINDINGS table.

| plan, arms | rounds sent | answered | unplaced | of which listed both kinds | the ticket's rules alone | the others alone | none placed | some placed |
|---|---|---|---|---|---|---|---|---|
| `PLAN_PLACEMENT.md`, v1c | 226 | 218 | 22 | 7 | 2 | 1 | 7 | 12 |
| `PLAN_WHOLE.md`, v1c and v1d | 350 | 335 | 43 | 19 | 11 | 1 | 19 | 12 |
| `PLAN_IMPASSE.md`, v1c and v1n | 276 | 276 | 21 | 11 | 7 | 0 | 5 | 9 |
| `PLAN_REPORTED.md`, v1c and v1r | 300 | 300 | 33 | 18 | 9 | 0 | 10 | 14 |
| this plan, v1n and v1m | 248 | 248 | 21 | 8 | 5 | 0 | 10 | 6 |
| **all** | **1,400** | **1,377** | **140** | **63** | **34** | **2** | **51** | **53** |

| cause | rounds sent | answered | unplaced | of which listed both kinds | the ticket's rules alone | the others alone | none placed | some placed |
|---|---|---|---|---|---|---|---|---|
| an impasse | 438 | 434 | 45 | 0 | 0 | 0 | 35 | 10 |
| a conflict | 98 | 97 | 12 | 9 | 4 | 1 | 2 | 5 |
| a reported error | 864 | 846 | 83 | 54 | 30 | 1 | 14 | 38 |

| rules listed | rounds sent | answered | unplaced | of which listed both kinds | the ticket's rules alone | the others alone | none placed | some placed |
|---|---|---|---|---|---|---|---|---|
| 1 | 237 | 236 | 36 | 0 | 0 | 0 | 36 | 0 |
| 2 to 5 | 583 | 570 | 44 | 14 | 7 | 1 | 14 | 22 |
| 6 to 10 | 335 | 331 | 32 | 23 | 15 | 0 | 0 | 17 |
| 11 or more | 245 | 240 | 28 | 26 | 12 | 1 | 1 | 14 |

- **36 of the 140 unplaced answers set the ticket's rules apart**, in all five
  plans: 34 placed exactly the ticket's rules, and 2 exactly the others. One
  run, `PLAN_WHOLE.md`'s v1c r3, holds 7 of the 34.
- **77 listed one kind alone, and could not.** 45 of them came at impasses,
  where no listed rule matches the ticket.
- **Of the 63 that listed both kinds, 36 set the ticket's rules apart.** At
  lists of six rules or more, 28 of 49 did.
- **The rounds that listed both kinds were 530**, 515 of them answered, and 63
  of those answers were unplaced. The rounds that listed the others only were
  853, 845 of them answered, and 76 of those answers were unplaced.

**The rules placed.** Pooled over the 63 unplaced answers that listed both
kinds, the answers placed 95 of the 126 listed rules the ticket matches, 0.7540,
and 125 of the 588 others, 0.2126.
- **The more of the ticket's rules a list held, the less often an answer placed
  exactly those.** Where it held one, 20 of the 34 unplaced answers did; two, 9
  of 14; three or more, 5 of 15, and 9 of those 15 placed some.

**What the answers that set the ticket's rules apart declared.**
- **The 34 that placed the ticket's rules alone declared the draft above every
  rule they placed**, 54 rules, and below none. The 2 that placed the others
  alone put the draft above 7 and below 7.
- **At a reported error the rule that decided matches the ticket**, so where the
  round lists it, it is one of the ticket's rules. The rounds listed it at 406
  of the 864 reported errors, 0.4699. It was listed in 26 of the 30 answers
  there that placed the ticket's rules alone, which declared the draft above it;
  in 4 of the 14 that placed none; and in 17 of the 38 that placed some.

**The share unplaced at reported errors, by what the list holds.** Of the
answered rounds at reported errors that listed two rules or more:

| the list holds | unplaced, all lengths | 2 to 5 rules | 6 to 10 | 11 or more |
|---|---|---|---|---|
| both kinds | 54 of 448, 0.1205 | 11 of 109, 0.1009 | 21 of 166, 0.1265 | 22 of 173, 0.1272 |
| the others only | 22 of 328, 0.0671 | 13 of 232, 0.0560 | 7 of 73, 0.0959 | 2 of 23, 0.0870 |
| the ticket's rules only | 0 of 2 | 0 of 2 | none | none |

- **A list that holds the ticket's rules was refused more often at every
  length.** Lists of both kinds are the longer ones, and in both rows the share
  is higher at six rules or more than at two to five. The longer bands of the
  others only rest on 73 and 23 rounds.

**The answers that placed none.** 51 placed no listed rule: 36 at lists of one
rule, and 35 at impasses. 30 of them cited an identifier of the manual, `H01` to
`H29`, and so did 5 other unplaced answers. No unplaced answer cited anything
else outside its list: no rule of the base the round did not list, and nothing
that is not an identifier.

**Added after the first run: each run's first rule.**
- **In 26 of the 27 runs the first rule, born at case 0, is `ACCOUNT_MANAGER`
  where `customer_tier` is `enterprise` and `prior_tickets_30d` is 5 or more.**
  Those are the conditions `H13`'s line gives in the manual level 3 hands the
  proposer, `manual/texts/rules.txt`. In `PLAN_REPORTED.md`'s v1c r2 the first
  rule adds `product` `dashboard`.
- **The rounds listed it 695 times, and 686 came back.** 56 answers left it
  without a side, 0.0816. 29 of those 56 cited an identifier of the manual, and
  every one of the 29 cited `H13`: 12 put the draft above `H13`, and 17 below.
  The other 27 cited none.
- **The 29 placed no listed rule.** They fall in 15 runs of all five plans, all
  by case 58: 26 at lists of one rule and 3 at lists of two to five, 24 at
  impasses and 5 at reported errors.
- **Over the 35 unplaced answers that cited an identifier of the manual, `H13`
  was cited in 30**, and 18 other identifiers in 1 to 6 answers each.

### The expectation

| clause | what it says | the reading | verdict |
|---|---|---|---|
| Q1 | of the unplaced answers that listed both kinds, at least a third set the ticket's rules apart | 36 of 63, 0.5714 | **holds** |
| Q2 | pooled over those answers, the share of the ticket's rules placed above the share of the others placed | 95 of 126, 0.7540, against 125 of 588, 0.2126 | **holds** |
| Q3 | at least four of the five plans hold an answer that sets the ticket's rules apart | all five | **holds** |
| Q4 | of every unplaced answer, fewer than half set the ticket's rules apart | 36 of 140, 0.2571 | **holds** |
| Q5 | at reported errors, of the answered rounds that listed two rules or more, the share unplaced higher where both kinds were listed than where the ticket matches none of the listed rules | 54 of 448, 0.1205, against 22 of 328, 0.0671 | **holds** |

**The drafter expected all five to hold, and all five did.** It trusted Q4
most, and Q4 held with room: fewer than half of the unplaced answers listed both
kinds at all, 63 of 140, as its account expected. Its bet was Q5, and Q5 held
pooled and in each band of the list's length. Q1's account expected fewer than
two in three and at least a third, and the reading is four in seven.
- **Q5's account said the five plans' tables did not show the unplaced share
  rising with the list's length.** Over every band they do not: lists of one
  rule were refused most, 36 of 237 rounds sent. From two rules on, pooled over
  the 27 runs, they do: 44 of 583, 32 of 335 and 28 of 245. This was read in
  the tables while the expectation's commit ran its checks, before the reading
  ran. Lists of both kinds are the longer ones, so the bet could have held by
  length alone, and the reading split it by length: it held in each band.

### What it says

- **About a quarter of the round's refusals set the ticket's rules apart, and
  most of the rest could not.** 36 of the 140 unplaced answers did, in all five
  plans, nearly all by placing exactly the rules the ticket matches. 77 listed
  one kind alone. Where the list held both kinds, four unplaced answers in seven
  set the ticket's rules apart.
- **An answer that placed exactly the ticket's rules placed what its own ticket
  needs.** Each of the 34 declared its draft above every listed rule the ticket
  matches, and at a reported error the rule that decided the ticket was mostly
  among them. The rules it left without a side cross the draft away from the
  ticket.
- **A list that holds the ticket's rules is refused more often than one that
  holds none of them**, at reported errors and at every length of the list.
  Where the list held none of them, the answers placed every rule more often.
- **A fifth of the refusals named the base's first rule by the manual's
  identifier.** 29 of the 140 cited `H13` and left `R0001` without a side: 26 of
  the 36 refusals at lists of one rule. `R0001` writes `H13`'s line whole in 26
  of the 27 runs, and `H13` is no rule of the base, so the round found no side
  against it. `PLAN_MANUAL.md` found the loop's proposer citing the manual's
  numbers, and its engine dropped every such declaration; v1c's round refuses
  the draft instead.
- **Two of the six rounds the section above read set the ticket's rules apart
  here**, at 954 and 513. The answer at 1951 is *some placed*, and the two at 3
  and 13 that named `R0001` `H13` are among the 29.

### What it does not settle

- **Why an answer leaves out the listed rules its ticket does not match.** A
  class says what an answer placed, not why. The notes and the reasoning of
  every answer are recorded whole, and no stage codes them. Free on the records.
- **What a round that read an identifier of the manual as the listed rule that
  writes its line would have let be born.** How many of the 29 drafts it would
  have let be born is free on the records, beside the manual's lines. What the
  loops would have done after them takes calls.
- **Whether a round that asked for a side against the ticket's rules apart from
  the others would be refused less**, or one that showed each listed rule's
  region shared with the draft. Either is a change of protocol. Calls.

---

## Files

| file | what it is |
|---|---|
| [`sample.json`](sample.json) | Stage A: the checks, §0's figures 1 to 9 recomputed, the transcriber, the draws, the pools, the texts |
| [`loop_smoke.json`](loop_smoke.json) | the smoke run, 30 cases under v1m |
| [`loop_v1m_r1.json`](loop_v1m_r1.json) to [`loop_v1n_r3.json`](loop_v1n_r3.json) | the six runs, in §2.3's order |
| [`score.json`](score.json) | Stage C: the six verdicts and `MS-g` |
| [`gain.json`](gain.json) | POST-RUN: whether the gain in the function is the rule over the space's or the draws': each pair's gain and loss by part, by the way the losing run loses them and by the roots of the births that parted the runs, every parting birth with its class and its roots, the rules over the space and their prompts' draws, the prompts' draws where a draw parted the runs, each arm's share whole at the parts that carry the gap, and, added after the first run, both rounds wherever a chain met a draft left unplaced and the gap recounted with such a round downstream |
| [`rounds.json`](rounds.json) | POST-RUN: how often a v1c round's answer sets the listed rules the ticket matches apart from the rest: every placement round of the 27 runs whose round is v1c's, each unplaced answer classed by the rules it placed, by plan, arm, run, cause, the list's length and the kinds it lists, the rules placed, the share unplaced at reported errors by the kinds listed, the rule that decided, the sides, the citations outside the list, and, added after the first run, each run's first rule, the rounds that listed it and the identifiers of the manual the answers cited |
| `FINDINGS_MISSING.md` | this record |

The code is `missing/`: `plan.py`, `protocol.py`, `references.py`, `gates.py`,
`run.py`, `sample.py` and `score.py`, with `tests/test_missing.py`; and the
POST-RUN readings `gain.py`, with `tests/test_missing_gain.py`, and `rounds.py`,
with `tests/test_missing_rounds.py`.

    python3 -m missing.run --dry-run                                    # MS-g1..MS-g3; must pass first
    PYTHONHASHSEED=0 python3 -m missing.sample                          # Stage A, free
    PYTHONHASHSEED=0 python3 -m missing.score                           # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m missing.gain                            # POST-RUN: whether the gain is the rule over the space's or the draws'
    PYTHONHASHSEED=0 python3 -m missing.rounds                          # POST-RUN: how often a round sets the ticket's rules apart
    PYTHONHASHSEED=0 .venv/bin/python -m missing.run --smoke            # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m missing.run --arm v1m --rep 1  # then §2.3's order, never side by side
