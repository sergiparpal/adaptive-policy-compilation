# The loop whose first call is told, at an impasse, that no rule of the base matches — findings

Record opened on November 29, 2026, under [`PLAN_IMPASSE.md`](../PLAN_IMPASSE.md).
Sergi signed §0 on 2026-11-28, before any figure below existed, in a commit of
its own: `a2bbc49` on `main`.
- **The plan, its package, the signature, Stage A, the smoke run, the six runs,
  Stage C, this record, the banner that closes the plan and the indexes**
  reached `main` in #314, the pull request this record was opened in, merged
  on 2026-11-29 at Sergi's word.
- **The POST-RUN reading of four things Stage C left free** reached it in
  #316, merged on 2026-11-29 at Sergi's word.
- **The POST-RUN reading of how wide one prompt's draw is** reached it in
  #318, merged on 2026-11-29 at Sergi's word.

Every record names in its `_env` the commit it was written from. All were
written on #314's branch. The rebase merge gave each of those commits a new hash
on `main`. Each pair has the same subject, the same tree and the same
`git patch-id --stable`: the branch sat on `main` throughout, so the rebase
moved nothing under it.

| record | written from, on #314's branch | the same commit on `main` | code digest | `git_dirty`, `code_dirty` |
|---|---|---|---|---|
| `sample.json` | `adbc977`, the signature | `a2bbc49` | `f7f9fd4f564355b9` | true, false |
| `loop_smoke.json` | `13f3e96`, Stage A's commit | `a39624b` | `f7f9fd4f564355b9` | true, false |
| `loop_v1c_r1.json` | `955fbb4`, the smoke run's commit | `bc1f979` | `f7f9fd4f564355b9` | true, false |
| `loop_v1n_r1.json` | `d1f81aa`, v1c r1's commit | `d1d642c` | `f7f9fd4f564355b9` | true, false |
| `loop_v1c_r2.json` | `f4b935c`, v1n r1's commit | `858c0b5` | `f7f9fd4f564355b9` | true, false |
| `loop_v1n_r2.json` | `7ab48eb`, v1c r2's commit | `43e2dd8` | `f7f9fd4f564355b9` | true, false |
| `loop_v1c_r3.json` | `7aaea62`, v1n r2's commit | `814e8c3` | `f7f9fd4f564355b9` | true, false |
| `loop_v1n_r3.json` | `f6ca1e0`, v1c r3's commit | `6b512b3` | `f7f9fd4f564355b9` | true, false |
| `score.json` | `b2bbbe4`, v1n r3's commit | `779a3da` | `f7f9fd4f564355b9` | true, false |

**`code_dirty` is false in every record, and every record carries one code
digest**, which `main` computes at `a2bbc49`, the signature, at `2f00ebb`,
Stage C's commit, and still at the merge of #314, `bb58750`, with
`harness.provenance.code_digest`. The package's code did not change between the
signature and Stage C, and no later commit of #314 changed code the digest
reads.

**`git_dirty` is true in every record, for files that are not the
repository's.** Empty placeholder files sat untracked in the repository's root
throughout, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as in
`PLAN_CORRECTIONS.md`'s and `PLAN_CAUSE.md`'s records. No module reads them, and
no commit staged one.

**[NOTE 2026-11-29, later] And two POST-RUN records.** [`lost.json`](lost.json)
and [`notice.json`](notice.json) are the POST-RUN reading of four things Stage C
left free.
- **They were written from `66fea4b`**, on the branch of #316, which is
  `46771c1` on `main`: the commit that adds the part each reading read
  after its first run.
- **Their code digest is `7eef62b0b5f9a8d0`**, because `impasse/lost.py` and
  `impasse/notice.py` were added after Stage C. `main` computes it at
  `46771c1`, and still at the merge of #316. Their `_env` says
  `git_dirty`, for the same files, and `code_dirty` is false. The modules
  Stage C ran did not change.

**[NOTE 2026-11-29, last] And one more POST-RUN record.** [`draws.json`](draws.json)
is the POST-RUN reading of how wide one prompt's draw is, which the four
readings left free.
- **It was written from `d5487e0`**, on the branch of #318, which is
  `587a976` on `main`: the commit that adds the part the reading read after
  its first run. The first run's record, from `cfba441`, `18ef60d` on
  `main`, went in as `cadcd0f` on `main`.
- **Its code digest is `0687ae71e825525e`**, because `impasse/draws.py` was
  added after the four readings. `main` computes it at `587a976`, and still
  at the merge of #318. Its `_env` says `git_dirty`, for the same files, and
  `code_dirty` is false. The modules Stage C and the four readings ran did not
  change.

**This record owns every figure in it.**

**All three stages ran on 2026-11-28, and the six rows are adjudicated. `IM-b`
and `IM-f` hold. `IM-a`, `IM-d` and `IM-e` hold, thinly, and `IM-c` is refuted,
thinly. `IM-g` is reported.** Every one of the 601 attempts of the six runs was
served by DeepInfra and ended `stop`.

- **Told at an impasse that no rule of the base matches, the loop's first call
  wrote the governing region whole about twice as often.** v1n's median run
  wrote it in 11 of its 17 right-queue first-call drafts at its impasses,
  0.6471, and v1c's in 13 of 38, 0.3421: 0.3050 more (`IM-a` holds, thin).
  - Pooled over the three runs, v1n wrote 35 of 54 whole, and v1c 31 of 83.
  - **Thin:** v1c r1 wrote 9 of its 17 whole without the notice, and in place of
    v1c's median it would leave 0.1176.
- **At the defaults it still narrowed.** Over v1n's three runs, 4 of the 18
  right-queue first-call drafts at the impasses that `H08`, `H27`, `H28` or
  `H29` govern were whole, 0.2222 (`IM-b` holds). None of the 8 at `H29`'s
  tickets was.
- **The round let every whole draft the notice drew be born**: 35 of 35, a
  median of 1 (`IM-f` holds). Under v1c, 30 of 31 were born.
- **The whole drafts took impasses away.** v1n's runs met 17, 19 and 18
  impasses, and v1c's 17, 29 and 38: a ratio of medians of 18/29, 0.6207
  (`IM-e` holds, thin). Under run 1's draws both arms met 17.
- **And the base decided no more of the function.** v1n's median base decides
  0.9455 of the space, and v1c's 0.9580: 0.0125 less (`IM-c` refuted, thin;
  `IM-d` holds, thin). That was the drafter's bet.
  - **Pair by pair**, v1n's base decided 0.0464 less under run 1's draws,
    0.0125 less under run 2's, and 0.1359 more under run 3's.
  - **The pair it gained turned on one ticket the notice never reached.** v1c
    r3's base lost 17,120 of `SECURITY_INCIDENT`'s 50,400 points under `H01`.
    Its first call at case 44, an impasse, cut `H01`'s region, and no later
    first call wrote it whole. In v1n r3 case 44 was no impasse but a reported
    error, and its first call, which carried v1c's text, wrote the region whole.
  - **Elsewhere v1n's bases lost more**, mostly beyond the keyword. v1n r1 lost
    two thirds of the rarest queue's points. v1n r2 lost 2,560 of
    `ACCOUNT_MANAGER`'s, under a rule whose region a whole draft at an impasse
    had written.
- **v1n asked less.** Its three runs escalated 142 times and made 266 calls.
  v1c's escalated 183 times and made 335.
- **The drafter expected `IM-a`, `IM-b`, `IM-d`, `IM-e` and `IM-f` to hold, and
  `IM-c` to be refuted, and that was its bet.** All six came out so. Four of
  the six verdicts are thin, and one run, v1c r3, would have turned the bet.

> **PROVENANCE, STAGE A: REPORTED, NOT ADJUDICATED.** Its references were
> recomputed after the signature. §0's figures 1 to 8 had been seen while
> drafting, as §0 says. Zero API calls.
>
> **PROVENANCE, STAGES B AND C: PRE-REGISTERED.** `IM-a` to `IM-f` were signed
> before any of their figures existed, and none of their bands was set on a
> development set. **`IM-b` replicates a POST-RUN reading**:
> `FINDINGS_CAUSE.md`'s reading C, made on answers asked alone, read here inside
> the loop. Its line was drawn after that reading's figures had been seen, as
> §0 says, and the scoreboard should read it as a replication.
>
> **WHAT WAS SEEN BEFORE STAGE C.** The agent that launched the runs saw, before
> the scorer ran:
> - **Each record's commit message**, which the supervisor wrote from the
>   record. It gives the run's span and launches, the providers that served it,
>   its attempts' finish reasons, the attempts refused for the rate and its
>   `_env`. It gives no `whole_I`, `whole_D`, `born_W`, `space`, recall or ratio,
>   and no escalations by cause (*What the runs' commits may show*).
> - **The supervisor's log**: each launch, record, commit and push, with its
>   hour.
> - **The runs' progress lines**, while they ran. Each gives the case reached,
>   and the rules born, escalations and calls so far. Each run's closing lines
>   give its rules, escalations, failed proposals, rules not born and calls, none
>   of them by cause.
> - **The smoke run's record**, before the first run: its escalations by cause,
>   calls, attempts, providers, finish reasons, pace by round, tokens and bill.
>   No row reads it.
> - **The bills**, read by generation id after the sixth run, and before the
>   scorer.
>
> No base, no `space`, no recall, no `whole_I`, no `impasses(r)`, no `born_W`,
> no `refused(r)` and no row was read before Stage C.

**Each figure names its surface.**
- **`IM-c` and `IM-d`** read the exhaustive space of 134,400 points.
- **`IM-a`, `IM-b` and `IM-f`** read the runs' first-call drafts at their
  impasses.
- **`IM-e`** reads the runs' escalations.
- **`IM-g`** reads both surfaces and says which.

The corpus is `generate_corpus(2000, seed=17)` in every run. **Both arms run
`PLAN_CHANNEL.md`'s channel arm, under `PLAN_PLACEMENT.md`'s v1c round, at
level 3 with reasoning on.** A case escalates on an IMPASSE or a CONFLICT, and
on a wrong decision whose draw falls below 1/2. Run `k` of either arm reads the
draws of `PLAN_CHANNEL.md`'s c r`k`.
- **v1c** is `PLAN_PLACEMENT.md`'s v1c arm, called and not changed.
- **v1n** is v1c with one change, at the first call of an escalation whose cause
  is an IMPASSE. There v2b's paragraph on the base is followed by a blank line
  and the impasse notice, `PLAN_CAUSE.md`'s arm `i`'s paragraph, byte for byte.
  The placement call repeats the conversation, so it carries the notice too. At
  a conflict and at a reported error, v1n's calls are v1c's.

---

## Stage A — the checks and the references

**What was run.** `PYTHONHASHSEED=0 python3 -m impasse.sample`, on 2026-11-28,
from `adbc977`, the signature's commit, which is `a2bbc49` on `main`. It wrote
its record at 13:53 UTC. The
record is [`sample.json`](sample.json).

**The blocking checks passed before anything was written.**
- **`IM-g1`.** `PLAN_PLACEMENT.md`'s and `PLAN_WHOLE.md`'s six verdicts each
  came back from their runs, and `PL-g1` to `PL-g3` and `WR-g1` to `WR-g3`
  passed.
  - **This plan's v1c is those plans' v1c.** With each of their six v1c runs'
    answers replayed, it gives back the run's rules and causes, case for case.
  - **v1n told no impasse is v1c.** At every one of those runs' 936 calls, 497
    first calls and 439 placement calls, v1n's proposer with the notice held off
    sends v1c's messages byte for byte, and leaves the same record.
  - **v1n is v1c but for the notice, at the impasses alone.** Told the cause, it
    sends the same messages but for the one paragraph at the 349 calls of the
    runs' 197 impasse escalations, and v1c's at the other 587. The notice was
    sent at exactly the records' impasses.
  - **The suite was green**: 3,897 tests, 5 skipped, in 239 seconds.
- **`IM-g2`.** v1c's texts are the ones the six v1c runs sent, and v1n's are
  v1c's four and the notice's paragraph.
  - **The paragraph** has §5.2's digest, was sent by `PLAN_CAUSE.md`'s three
    sessions, opens with v2b's paragraph, names no queue and no rule, is ASCII,
    and is quoted in the plan.
  - **Both arms send `PLAN_PLACEMENT.md`'s request**, with its pin.
  - **The proposer's path names no label**: `impasse/plan.py`, `protocol.py` and
    `run.py`.
  - **The drafting reading** gives back §0's figures 1 to 6 and 8, and `DEFAULTS`
    is `cause/narrow.py`'s group *many*.
- **`IM-g3`.** `ORDER_SEED` drew v1c first, so the schedule is v1c r1, v1n r1,
  v1c r2, v1n r2, v1c r3, v1n r3: §0's figure 7.
  - The smoke run is 30 cases under v1n, with `PLAN_CHANNEL.md`'s smoke draws.
  - The coverage is 1/2, and the cap is 400 escalations.
  - Run `k` of both arms reads `PLAN_PLACEMENT.md`'s draws of run `k`.
  - The partial files are ignored by git.
- **`IM-g4`.** One signature line, signed.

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
| the smoke run's draws, 30 cases | 9: 2 impasses and 7 errors | 16 | 49,420 | 1,107 of 2,000 | 0 |

**The groups, off the text's 29 regions alone.** `H08` holds 4 rules of another
queue, `H27` 8, `H28` 7 and `H29` 26: they are *many*, `D`. `H03`, `H06`,
`H12`, `H16` and `H18` hold one to three, *few*. The other twenty hold none.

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
the retry message (`ca7b3803f1bef2dd`). v1n's first call at an impasse carries
the notice's paragraph (`24b1b5c42568dd32`) in place of v2b's. The arms'
fingerprints are `8dc358cab48635e6` and `c8808ef1bf07d1f6`.

---

## Stage B — the runs

**Every call ran at `deepseek/deepseek-v4-flash`, at temperature 0, with
reasoning `{"effort": "high"}` and 16,000 tokens.**
- **The pin.** The smoke run and the six runs were pinned to DeepInfra's fp8
  endpoint, `deepinfra/fp8`, with fallbacks off. There was no bridge (§2.6).
- **The path.** Every call went through `PLAN_FIRST_MATCH.md`'s asker with
  `PLAN_REASONED_LOOP.md`'s request, under level 3's system prompt.
  - The first call is blind. It carries v2b's paragraph, and under v1n at an
    impasse the notice after it.
  - Then comes v1c's placement round, in both arms.
- **The checks.** Every launch checked the signature, the key, `IM-g1` to
  `IM-g3` and the records before it, before any call.

**How the runs were launched.** Under §2.5 Sergi chose that the agent launch
them.
- **The smoke run** was launched by the agent directly, and its record read
  before the first run.
- **The supervisor**, detached from the agent's harness, ran the six runs one
  at a time, in §2.3's order.
  - It committed each record alone, through the pre-commit hook, before the
    next run started, and pushed it to #314.
  - It never passed the overwrite flag, never skipped the hook, and never
    merged.
- **Every push went through on its first attempt.**

### The smoke run

[`loop_smoke.json`](loop_smoke.json) ran 30 cases under v1n, with
`PLAN_CHANNEL.md`'s smoke draws, on 2026-11-28 from 14:01 to 14:17 UTC.
- **What it did.**
  - It met 12 escalations: 10 impasses and 2 reported errors.
  - It made 22 calls: 12 first calls and 10 placement rounds.
  - 12 rules were born. No proposal failed, the validator refused none, and no
    round ended unplaced.
- **The notice** was sent at the first calls of the 10 impasses, cases 0, 1, 2,
  3, 4, 6, 10, 13, 17 and 25, and at no other.
- **v1c's list.** 10 rounds were sent, and none was not. In all, 2 rules were
  left out, each containing its draft.
- **The trigger's record.** Of 5 wrong decisions, the channel reported 2, which
  escalated. 3 stood.
- **The provider.** DeepInfra served every attempt, every one reasoned and
  ended `stop`, and none was refused for the rate.
- **The pace.** The first calls took a median of 63.0 seconds and the placement
  rounds 12.4.
- **The bill**, read by generation id before the first run, was $0.0157 for its
  22 attempts. That is $0.0802 per million prompt tokens, taking completion
  tokens at twice the prompt price, as every listing of the model gives them.
- **The check passed**, so the runs could start. No row reads its answers.

### The six runs

| run | from its start to its record, UTC | how long | launches | escalations | calls | attempts | refused for the rate | billed |
|---|---|---|---|---|---|---|---|---|
| `v1c r1` | 11-28 14:55 – 11-28 16:33 | 1 h 38 min | 1 | 51 | 92 | 92 | 0 | $0.0764 |
| `v1n r1` | 11-28 16:41 – 11-28 18:03 | 1 h 22 min | 1 | 53 | 103 | 103 | 0 | $0.0778 |
| `v1c r2` | 11-28 18:11 – 11-28 19:16 | 1 h 05 min | 1 | 59 | 111 | 111 | 0 | $0.0868 |
| `v1n r2` | 11-28 19:25 – 11-28 20:02 | 0 h 37 min | 1 | 44 | 79 | 79 | 0 | $0.0620 |
| `v1c r3` | 11-28 20:10 – 11-28 21:22 | 1 h 12 min | 1 | 73 | 132 | 132 | 0 | $0.1101 |
| `v1n r3` | 11-28 21:30 – 11-28 22:10 | 0 h 41 min | 1 | 45 | 84 | 84 | 0 | $0.0626 |

- **A run's start is its record's `started_at`**, which the launch's checks
  precede by about four minutes.
- **Every run reached case 2,000 in one launch.** None stopped at the cap, none
  resumed, and none recorded a failed proposal or a failed call.
- **No attempt was refused for the rate.** Every one of the 601 attempts in the
  six runs reached the model. DeepInfra served each, and each ended `stop`. No
  call was asked again, so every call is one attempt, and its seconds are its
  own.
- **No answer was an empty object**, at a first call or at a placement round, in
  any run.
- **What was billed** was read from OpenRouter on 2026-11-28, by the generation
  id that each attempt's `call_attempts` keeps. It is not a record of this
  repository.
  - Every attempt was found.
  - The six runs came to $0.4758: v1c's three to $0.2733, and v1n's to $0.2025,
    each summed over its attempts. With the smoke run, $0.4915.
- **The price per token did not move much.** By run, the price per million
  prompt tokens, completion at twice it, was between $0.0781 and $0.0795.

**Every attempt reasoned.** By run, the median reasoning ran from 3,271 to
3,884.5 tokens, and the most was 14,692. The records keep the reasoning whole,
and no stage codes it.

| run | calls | attempts | reached DeepInfra | refused for the rate | asked again | prompt tokens | completion tokens | reasoning tokens, median | max |
|---|---|---|---|---|---|---|---|---|---|
| `v1c r1` | 92 | 92 | 92 | 0 | 0 | 191,705 | 384,545 | 3874.5 | 9,653 |
| `v1n r1` | 103 | 103 | 103 | 0 | 0 | 213,030 | 390,761 | 3271 | 14,692 |
| `v1c r2` | 111 | 111 | 111 | 0 | 0 | 231,497 | 434,554 | 3565 | 10,268 |
| `v1n r2` | 79 | 79 | 79 | 0 | 0 | 161,590 | 313,727 | 3350 | 9,605 |
| `v1c r3` | 132 | 132 | 132 | 0 | 0 | 277,523 | 553,500 | 3884.5 | 9,887 |
| `v1n r3` | 84 | 84 | 84 | 0 | 0 | 175,643 | 313,095 | 3388.0 | 9,708 |

**The pace, by run and by round**, in seconds, from `score.json`:

| run | round | calls | median, s | minutes in all |
|---|---|---|---|---|
| `v1c r1` | first call | 51 | 70.6 | 71.4 |
| `v1c r1` | placement | 41 | 37.0 | 26.6 |
| `v1n r1` | first call | 53 | 45.7 | 54.3 |
| `v1n r1` | placement | 50 | 23.4 | 27.8 |
| `v1c r2` | first call | 59 | 38.3 | 48.0 |
| `v1c r2` | placement | 52 | 16.9 | 17.3 |
| `v1n r2` | first call | 44 | 34.3 | 26.7 |
| `v1n r2` | placement | 35 | 16.4 | 10.3 |
| `v1c r3` | first call | 73 | 39.3 | 51.2 |
| `v1c r3` | placement | 59 | 16.4 | 20.6 |
| `v1n r3` | first call | 45 | 35.6 | 29.1 |
| `v1n r3` | placement | 39 | 16.0 | 11.5 |

**The first run's first calls were the slowest.** In the order the runs ran,
their medians were 70.6, 45.7, 38.3, 34.3, 39.3 and 35.6 seconds.

> **[ERRATUM 2026-11-29] How far §1 was**, as §12 asks.
> - **The calls.** §1 set `PLAN_WHOLE.md`'s v1c runs' 168, 132 and 157 calls
>   beside its v1d runs' 91, 110 and 97, and said v1n's should fall between
>   them. v1n's made 103, 79 and 84, two of them below v1d's. This period's
>   v1c made 92, 111 and 132, below `PLAN_WHOLE.md`'s.
> - **The money.** §1 expected under a dollar for the six runs. They were billed
>   $0.4758.
> - **The time.** §1 expected 15 to 30 hours. The six runs took 6 hours 35
>   minutes between them, and 7 hours 15 minutes from the first's start to the
>   last's record. They escalated less than `PLAN_WHOLE.md`'s, and DeepInfra
>   answered faster.
> - **The smoke run's pace.** It measured the first calls at a median of 63.0
>   seconds, on 12 calls. The runs' first calls took medians of 34.3 to 70.6
>   seconds, by run.

---

## Stage C — the six adjudications

**What was run.** `PYTHONHASHSEED=0 python3 -m impasse.score`, from `b2bbbe4`,
the head of #314 after the sixth run, which is `779a3da` on `main`, on a tree
whose code was clean.
- **When.** It wrote its record on 2026-11-28 at 23:47 UTC. Its commit,
  `d6549c1`, which is `2f00ebb` on `main`, carries the next day's date, because
  the machine's clock is CET.
- **The checks.** Its dry run ran first. In both, `IM-g1` to `IM-g4` passed
  again, with the suite green, before anything was written.
- **The runs.** All six were read, and none is missing. Every run's rebuilt base
  is the base its record says it ended with, and every run's calls are the calls
  its record counts.
- **The record** is [`score.json`](score.json). Zero API calls.

**Every statistic is a ratio of integer counts, compared with its line
exactly.** The record keeps each as a fraction beside its float.

| row | statistic | line | reading | read | verdict |
|---|---|---|---|---|---|
| IM-a | the median over v1n's runs of `whole_I(r)`, less the median over v1c's | ≥ 1/5 | **0.3050**, 197/646, from 11/17 and 13/38 | 3 runs an arm | **holds, thin** |
| IM-b | `whole_D` over v1n's three runs pooled | < 1/3 | **0.2222**, 4 of 18 | 3 runs, pooled | **holds** |
| IM-c | the median over v1n's runs of `space(B)`, less the median over v1c's | ≥ 1/100 | **−0.0125**, −67/5376, from 1059/1120 and 25751/26880 | 3 runs an arm | **refuted, thin** |
| IM-d | the median over v1c's runs of `space(B)`, less the median over v1n's | ≤ 1/40 | **0.0125**, 67/5376 | 3 runs an arm | **holds, thin** |
| IM-e | the median over v1n's runs of `impasses(r)`, over the median over v1c's | ≤ 3/4 | **0.6207**, 18/29 | 3 runs an arm | **holds, thin** |
| IM-f | the median over v1n's runs of `born_W(r)` | ≥ 3/4 | **1**, from 1, 1 and 1 | 3 runs | **holds** |

`IM-g` is reported, and everything below that is not in the table is its.

**Four verdicts are thin**, each by one v1c run put in place of v1c's median.
No v1n run in place of v1n's median would move any of them.
- **`IM-a`.** v1c r1's 9/17 in place of v1c's median reads 2/17, 0.1176, under
  1/5. The v1n run that comes nearest, v1n r2's 12/19 in place of v1n's median,
  reads 0.2895.
- **`IM-c`.** v1c r3's 0.8201 in place of v1c's median reads 0.1254, above
  1/100. The v1n run that comes nearest, v1n r3's 0.9560, reads −0.0020.
- **`IM-d`.** v1c r1's 0.9856 in place of v1c's median reads 0.0401, above
  1/40.
- **`IM-e`.** v1c r1's 17 impasses in place of v1c's median read 18/17, above
  3/4.

**Two are not.**
- **`IM-b`.** Leaving any one of v1n's runs out leaves 1/4, 1/6 or 1/4, all
  under 1/3.
- **`IM-f`.** Every v1n run's `born_W(r)` is 1.

**Every row had a value.** Each arm has three complete runs, and every run has
right-queue first-call drafts at its impasses. v1n's runs hold 18 right-queue
drafts at the defaults' impasses, above the five `IM-b` needs. Every v1n run
has a whole draft at an impasse, and v1c's median `impasses(r)` is 29.

**Each row's runs:**

| run | `impasses(r)` | `whole_I(r)` | drafts at the defaults' impasses, whole of right-queue | `born_W(r)` | `space(B)` |
|---|---|---|---|---|---|
| `v1c r1` | 17 | 9 of 17, 0.5294 | 1 of 3 | 9 of 9, 1 | 13247/13440, 0.9856 |
| `v1n r1` | 17 | 11 of 17, 0.6471 | 1 of 6 | 11 of 11, 1 | 263/280, 0.9393 |
| `v1c r2` | 29 | 9 of 28, 0.3214 | 0 of 13 | 9 of 9, 1 | 25751/26880, 0.9580 |
| `v1n r2` | 19 | 12 of 19, 0.6316 | 2 of 6 | 12 of 12, 1 | 1059/1120, 0.9455 |
| `v1c r3` | 38 | 13 of 38, 0.3421 | 1 of 13 | 12 of 13, 12/13 | 110221/134400, 0.8201 |
| `v1n r3` | 18 | 12 of 18, 0.6667 | 1 of 6 | 12 of 12, 1 | 803/840, 0.9560 |

**Each row's statistic, paired under the draws both runs of a pair read:**

| pair | `whole_I`, v1n less v1c | `space(B)`, v1n less v1c | `impasses`, v1n over v1c | `born_W`, v1n less v1c |
|---|---|---|---|---|
| run 1's draws | 2/17, 0.1176 | −89/1920, −0.0464 | 1, 1.0000 | 0 |
| run 2's draws | 165/532, 0.3102 | −67/5376, −0.0125 | 19/29, 0.6552 | 0 |
| run 3's draws | 37/114, 0.3246 | 18259/134400, 0.1359 | 9/19, 0.4737 | 1/13 |

**The drafter expected `IM-a`, `IM-b`, `IM-d`, `IM-e` and `IM-f` to hold, and
`IM-c` to be refuted.** It trusted `IM-a` most, then `IM-e`, `IM-d`, `IM-b` and
`IM-f`, and its bet was `IM-c`'s refutation.
- **All six came out as expected**, the bet included.
- **Four are thin**: the three it trusted most, `IM-a`, `IM-e` and `IM-d`, and
  its bet, `IM-c`. `IM-c`'s refutation would have been a hold had v1c r3 stood
  at v1c's median.
- **What §0 said of that expectation.** Sergi should read the bands as more
  likely too comfortable than too strict.

That is a fact about this plan, and the scoreboard counts it.

### The notice

**The notice was sent at exactly the first calls of v1n's impasses**: 17, 19
and 18, 54 in all, and at no other first call. The placement calls that
followed them repeated it, so 32 calls carried it in each v1n run, 96 in all. No
v1c call carried it.

### The first-call drafts

A first-call draft is the rule the first call of an escalation drafts, before
any placement round. It is *whole* when it names the governing rule's queue and
every point of its part lies in its extension, by `placement/cost.py`'s class.
Its breadth sets its extension against the governing rule's region.

**By the escalation's cause**, whole of the right-queue drafts that name a
valid rule:

| run | at impasses | at conflicts | at reported errors |
|---|---|---|---|
| `v1c r1` | 9 of 17 | 0 of 1 | 14 of 31 |
| `v1n r1` | 11 of 17 | 0 of 1 | 11 of 32 |
| `v1c r2` | 9 of 28 | 1 of 3 | 7 of 26 |
| `v1n r2` | 12 of 19 | 0 of 0 | 9 of 25 |
| `v1c r3` | 13 of 38 | 1 of 4 | 5 of 30 |
| `v1n r3` | 12 of 18 | 0 of 2 | 9 of 25 |

- **At the impasses**, v1n wrote 35 of 54 whole, pooled, and v1c 31 of 83.
- **At the reported errors**, where both arms send v1c's text, v1n wrote 29 of
  82 whole and v1c 26 of 87. At the conflicts, v1n 0 of 3 and v1c 2 of 8.

**By class**, every first-call draft:

| run | first-call drafts | right queue | wrong queue | no rule | whole | cut by one rule | cut by two | other | whole: the region / wider / within or across |
|---|---|---|---|---|---|---|---|---|---|
| `v1c r1` | 51 | 49 | 2 | 0 | 23 | 14 | 1 | 11 | 20 / 0 / 3 |
| `v1n r1` | 53 | 50 | 3 | 0 | 22 | 18 | 1 | 9 | 21 / 0 / 1 |
| `v1c r2` | 59 | 57 | 2 | 0 | 17 | 19 | 1 | 20 | 14 / 0 / 3 |
| `v1n r2` | 44 | 44 | 0 | 0 | 21 | 11 | 0 | 12 | 17 / 0 / 4 |
| `v1c r3` | 73 | 72 | 1 | 0 | 19 | 22 | 0 | 31 | 15 / 0 / 4 |
| `v1n r3` | 45 | 45 | 0 | 0 | 21 | 17 | 0 | 7 | 21 / 0 / 0 |

**At the impasses alone**, every first-call draft:

| run | first-call drafts at impasses | wrong queue | no rule | whole | cut by one rule | cut by two | other |
|---|---|---|---|---|---|---|---|
| `v1c r1` | 17 | 0 | 0 | 9 | 2 | 0 | 6 |
| `v1n r1` | 17 | 0 | 0 | 11 | 1 | 0 | 5 |
| `v1c r2` | 29 | 1 | 0 | 9 | 4 | 0 | 15 |
| `v1n r2` | 19 | 0 | 0 | 12 | 0 | 0 | 7 |
| `v1c r3` | 38 | 0 | 0 | 13 | 6 | 0 | 19 |
| `v1n r3` | 18 | 0 | 0 | 12 | 1 | 0 | 5 |

- **Under the notice, a first call at an impasse was seldom cut by a listed
  rule**: 2 of v1n's 54, against 12 of v1c's 84. What it did not write whole was
  mostly *other*: 17 of v1n's 19.
- **No draft named no rule**, in either arm. Every first call answered with a
  rule, and no answer was an empty object.
- **v1n named the wrong queue at no impasse**, and v1c at one.

**At the impasses, by the governing rule's group**, whole of the right-queue
drafts:

| run | none | few | many, `D` |
|---|---|---|---|
| `v1c r1` | 6 of 8 | 2 of 6 | 1 of 3 |
| `v1n r1` | 7 of 8 | 3 of 3 | 1 of 6 |
| `v1c r2` | 6 of 9 | 3 of 6 | 0 of 13 |
| `v1n r2` | 9 of 11 | 1 of 2 | 2 of 6 |
| `v1c r3` | 8 of 17 | 4 of 8 | 1 of 13 |
| `v1n r3` | 7 of 8 | 4 of 4 | 1 of 6 |
| v1c, pooled | 20 of 34 | 9 of 20 | 2 of 29 |
| v1n, pooled | 23 of 27 | 8 of 9 | 4 of 18 |

- **`whole_D` under v1c** is 2 of 29, 0.0690, pooled over its three runs.
- **Asked alone, held out**, the notice wrote 91 of 95 whole where the region
  holds no rule of another queue, 25 of 29 where it holds one to three, and 5
  of 26 at the defaults (`FINDINGS_CAUSE.md`, C). In the loop it wrote 23 of 27,
  8 of 9 and 4 of 18.

**At the defaults' impasses, by rule**, whole of the right-queue drafts:

| run | `H08` | `H27` | `H28` | `H29` |
|---|---|---|---|---|
| `v1c r1` | 0 of 0 | 0 of 0 | 0 of 0 | 1 of 3 |
| `v1n r1` | 1 of 1 | 0 of 0 | 0 of 1 | 0 of 4 |
| `v1c r2` | 0 of 4 | 0 of 0 | 0 of 4 | 0 of 5 |
| `v1n r2` | 1 of 2 | 0 of 0 | 1 of 1 | 0 of 3 |
| `v1c r3` | 0 of 2 | 0 of 0 | 1 of 5 | 0 of 6 |
| `v1n r3` | 0 of 1 | 0 of 0 | 1 of 4 | 0 of 1 |
| v1c, pooled | 0 of 6 | 0 of 0 | 1 of 9 | 1 of 14 |
| v1n, pooled | 2 of 4 | 0 of 0 | 2 of 6 | 0 of 8 |

- **`H27` met no impasse**, in either arm, as in every v1c and v1d run before.
- **Every draft at the defaults that v1n did not write whole was *other*, within
  or across the region**: 14 of 14. v1c's were *other* 24 times and cut by one
  listed rule 3 times, all three at `H08`.
- **No v1n first call wrote `H29`'s region whole**: 0 of 8. v1c wrote it once in
  14.

**By governing rule**, over each arm's three runs, whole of the right-queue
drafts at its impasses:

| governing rule | group | v1c, three runs | v1n, three runs |
|---|---|---|---|
| `H01` | none | 1 of 2 | 1 of 1 |
| `H02` | none | 1 of 2 | 3 of 3 |
| `H03` | few | 0 of 0 | 1 of 1 |
| `H07` | none | 0 of 2 | 0 of 0 |
| `H08` | many | 0 of 6 | 2 of 4 |
| `H09` | none | 0 of 1 | 0 of 0 |
| `H10` | none | 2 of 2 | 1 of 1 |
| `H11` | none | 3 of 3 | 3 of 3 |
| `H12` | few | 3 of 3 | 2 of 2 |
| `H13` | none | 3 of 3 | 3 of 3 |
| `H14` | none | 1 of 2 | 2 of 2 |
| `H15` | none | 1 of 1 | 0 of 0 |
| `H16` | few | 3 of 11 | 3 of 3 |
| `H17` | none | 0 of 0 | 1 of 1 |
| `H18` | few | 3 of 6 | 2 of 3 |
| `H19` | none | 3 of 3 | 3 of 3 |
| `H20` | none | 2 of 5 | 2 of 4 |
| `H23` | none | 0 of 2 | 0 of 0 |
| `H24` | none | 3 of 5 | 3 of 5 |
| `H26` | none | 0 of 1 | 1 of 1 |
| `H28` | many | 1 of 9 | 2 of 6 |
| `H29` | many | 1 of 14 | 0 of 8 |

- **v1c had 29 more right-queue drafts at its impasses than v1n**, 83 against
  54, and 17 of them lie at `H16`, `H28` and `H29`: 11, 9 and 14 drafts there
  under v1c, and 3, 6 and 8 under v1n.

### `H01`'s first ticket, and the security queue

**Case 44, `H01`'s first ticket, decided the pair that `IM-c` turns on.**

| run | how case 44 met the base | its first call's draft | verdict | `H01`'s region drafted whole by a later first call |
|---|---|---|---|---|
| `v1c r1` | decided wrongly, as `T2_TECHNICAL`; draw 0.6988, not reported | — | — | at case 1264 |
| `v1n r1` | decided wrongly, as `T2_TECHNICAL`; draw 0.6988, not reported | — | — | at case 1063 |
| `v1c r2` | an impasse | whole | born | at case 1063 |
| `v1n r2` | an impasse, the notice sent | whole | born | never |
| `v1c r3` | an impasse | cut by one rule | born | never |
| `v1n r3` | decided wrongly, as `T2_TECHNICAL`; draw 0.1709, reported | whole | born | never |

- **Where case 44 was no impasse, a rule of `T2_TECHNICAL` born at case 13
  decided it.** Case 13 met an impasse in every run, and `H20` governs it. In
  v1c r1, v1n r1 and v1n r3, its first call wrote `H20`'s region whole, which
  reaches into `H01`'s, and that rule then held case 44. In the other three runs
  the draft at case 13 was narrower, and case 44 met an impasse. Under v1n the
  call at case 13 carried the notice. Under v1c r1 it did not.
- **So in v1n r3 a whole draft at an earlier impasse took case 44's impasse
  away**, as §0 said the notice might. Run 3's draws report the case, and its
  first call at that reported error carried v1c's text and wrote `H01`'s region
  whole.
- **The two first calls at case 44 under run 3's draws were sent the same
  messages.** v1c r3's, at its impasse, and v1n r3's, at its reported error,
  both carried v1c's text, and a blind first call under it reads the ticket
  alone. One cut `H01`'s region, and the other wrote it whole.
- **v1c r3 never wrote it whole after.** Its later first calls at `H01`'s
  tickets, at cases 1264 and 1704, were *other*, and the second ended unplaced.
  Its base lost 17,120 of the 33,600 points `H01` governs.

**Every first-call draft at a ticket that `H01` or `H02` governs**, the security
keyword's two rules:

| run | case | governing rule | cause | drafted queue | class | breadth | verdict |
|---|---|---|---|---|---|---|---|
| `v1c r1` | 155 | `H01` | a reported error | `SECURITY_INCIDENT` | cut by one | within or across | born |
| `v1c r1` | 448 | `H02` | a reported error | `SECURITY_INCIDENT` | whole | the region | born |
| `v1c r1` | 1063 | `H01` | a reported error | `SECURITY_INCIDENT` | other | within or across | born |
| `v1c r1` | 1264 | `H01` | a reported error | `SECURITY_INCIDENT` | whole | the region | born |
| `v1n r1` | 155 | `H01` | a reported error | `SECURITY_INCIDENT` | other | within or across | born |
| `v1n r1` | 342 | `H02` | an impasse | `SECURITY_INCIDENT` | whole | the region | born |
| `v1n r1` | 1063 | `H01` | a reported error | `SECURITY_INCIDENT` | whole | the region | born |
| `v1c r2` | 44 | `H01` | an impasse | `SECURITY_INCIDENT` | whole | the region | born |
| `v1c r2` | 342 | `H02` | an impasse | `SECURITY_INCIDENT` | cut by one | within or across | born |
| `v1c r2` | 580 | `H02` | a conflict | `SECURITY_INCIDENT` | cut by one | within or across | born |
| `v1c r2` | 599 | `H02` | a reported error | `SECURITY_INCIDENT` | whole | the region | born |
| `v1c r2` | 1063 | `H01` | a conflict | `SECURITY_INCIDENT` | whole | the region | born |
| `v1n r2` | 44 | `H01` | an impasse | `SECURITY_INCIDENT` | whole | the region | born |
| `v1n r2` | 342 | `H02` | an impasse | `SECURITY_INCIDENT` | whole | the region | born |
| `v1c r3` | 44 | `H01` | an impasse | `SECURITY_INCIDENT` | cut by one | within or across | born |
| `v1c r3` | 342 | `H02` | an impasse | `SECURITY_INCIDENT` | whole | the region | born |
| `v1c r3` | 1264 | `H01` | a reported error | `SECURITY_INCIDENT` | other | within or across | born |
| `v1c r3` | 1704 | `H01` | a reported error | `SECURITY_INCIDENT` | other | within or across | unplaced |
| `v1n r3` | 44 | `H01` | a reported error | `SECURITY_INCIDENT` | whole | the region | born |
| `v1n r3` | 342 | `H02` | an impasse | `SECURITY_INCIDENT` | whole | the region | born |

- **Under the notice, every first call at a security impasse wrote the region
  whole**: 4 of 4, at cases 44 and 342. v1c wrote it at 2 of its 4.
- **v1n escalated the keyword's tickets 7 times, and v1c 13.**

### The rarest queue's first calls

Every first-call draft at a ticket that `H04` or `H05` governs, the two rules of
`ONCALL_ESCALATION`:

| run | case | governing rule | cause | drafted queue | class | breadth | verdict |
|---|---|---|---|---|---|---|---|
| `v1c r1` | 257 | `H05` | a reported error | `ONCALL_ESCALATION` | whole | the region | born |
| `v1c r1` | 954 | `H04` | a conflict | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1c r1` | 1432 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1c r1` | 1951 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1n r1` | 257 | `H05` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1n r1` | 1432 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1n r1` | 1951 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1c r2` | 954 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1c r2` | 1951 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | unplaced |
| `v1n r2` | 954 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1n r2` | 1951 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | unplaced |
| `v1c r3` | 710 | `H05` | a reported error | `ONCALL_ESCALATION` | other | within or across | born |
| `v1c r3` | 1432 | `H04` | a reported error | `ONCALL_ESCALATION` | cut by one | within or across | born |
| `v1c r3` | 1951 | `H04` | a reported error | `ONCALL_ESCALATION` | other | within or across | born |
| `v1n r3` | 710 | `H05` | a reported error | `ONCALL_ESCALATION` | whole | the region | born |
| `v1n r3` | 1432 | `H04` | a reported error | `ONCALL_ESCALATION` | whole | the region | unplaced |
| `v1n r3` | 1951 | `H04` | a reported error | `ONCALL_ESCALATION` | other | within or across | born |

- **None of the queue's escalations was an impasse**, so the notice reached none
  of them, as §0 said. Every first call there carried v1c's text, in both arms.
- **Under run 1's draws v1c wrote `H05`'s region whole at case 257, and v1n cut
  it** at the same case. v1c r1 recalls 19/21 of the queue's points, and v1n r1
  1/3.
- **Under run 3's draws v1n wrote both regions whole**, and its whole draft of
  `H04` at case 1432 ended unplaced.

### The births, and the lost points

**The births by class**, as `placement/births.py` reads them:

| run | births | their governing rule's region whole | cut by one rule | cut by two | other | wrong queue | narrow | narrow where a cut is possible | of them cut by one rule | cut by a rule of another queue |
|---|---|---|---|---|---|---|---|---|---|---|
| `v1c r1` | 49 | 22 | 14 | 1 | 10 | 2 | 25 | 19 | 14 | 13 |
| `v1n r1` | 50 | 21 | 17 | 1 | 9 | 2 | 27 | 22 | 17 | 16 |
| `v1c r2` | 57 | 17 | 18 | 1 | 19 | 2 | 38 | 25 | 18 | 17 |
| `v1n r2` | 39 | 20 | 8 | 0 | 11 | 0 | 19 | 14 | 8 | 8 |
| `v1c r3` | 66 | 16 | 21 | 0 | 28 | 1 | 49 | 34 | 21 | 19 |
| `v1n r3` | 41 | 20 | 15 | 0 | 6 | 0 | 21 | 16 | 15 | 13 |

**Where each base lost its points**, by the causes its governing rules' tickets
met in the run, as §0's figure 5 reads them:

| run | points lost | under rules whose tickets met no impasse | met an impasse and another cause | met only impasses | no ticket escalated |
|---|---|---|---|---|---|
| `v1c r1` | 1,930 | 1,910 | 0 | 0 | 20 |
| `v1n r1` | 8,160 | 7,340 | 640 | 160 | 20 |
| `v1c r2` | 5,645 | 2,000 | 1,360 | 175 | 2,110 |
| `v1n r2` | 7,320 | 1,480 | 120 | 3,600 | 2,120 |
| `v1c r3` | 24,179 | 4,760 | 19,409 | 0 | 10 |
| `v1n r3` | 5,920 | 5,380 | 520 | 0 | 20 |

A rule none of whose tickets escalated met no impasse either, so the second
column and the last together are where no impasse reached.

**The same points by governing rule:**

| governing rule | `v1c r1` | `v1n r1` | `v1c r2` | `v1n r2` | `v1c r3` | `v1n r3` |
|---|---|---|---|---|---|---|
| `H01` | 0 | 0 | 0 | 840 | 17,120 | 2,600 |
| `H03` | 0 | 1,320 | 0 | 0 | 40 | 0 |
| `H04` | 600 | 2,520 | 1,000 | 1,000 | 2,520 | 840 |
| `H05` | 0 | 1,680 | 2,100 | 2,100 | 1,460 | 1,300 |
| `H06` | 1,100 | 1,260 | 480 | 480 | 740 | 640 |
| `H08` | 210 | 0 | 0 | 0 | 0 | 0 |
| `H09` | 0 | 40 | 0 | 0 | 0 | 0 |
| `H12` | 0 | 0 | 15 | 0 | 15 | 0 |
| `H13` | 0 | 640 | 1,280 | 2,560 | 960 | 0 |
| `H14` | 0 | 520 | 520 | 0 | 1,040 | 520 |
| `H16` | 0 | 0 | 0 | 0 | 10 | 0 |
| `H17` | 0 | 0 | 0 | 200 | 0 | 0 |
| `H18` | 0 | 0 | 0 | 120 | 264 | 0 |
| `H22` | 0 | 0 | 10 | 0 | 10 | 0 |
| `H23` | 20 | 20 | 0 | 20 | 0 | 20 |
| `H26` | 0 | 0 | 80 | 0 | 0 | 0 |
| `H28` | 0 | 160 | 160 | 0 | 0 | 0 |

**The same points by what was drafted for their governing rule**, as
`placement/cost.py` reads them. Each cell gives the points lost, and how many
rules:

| run | no escalation | a whole draft born | a whole draft, none born | cuts only | other narrow drafts | no right-queue draft |
|---|---|---|---|---|---|---|
| `v1c r1` | 20 (1) | 210 (1) | 0 (0) | 1,700 (2) | 0 (0) | 0 (0) |
| `v1n r1` | 20 (1) | 2,520 (4) | 1,260 (1) | 4,200 (2) | 160 (1) | 0 (0) |
| `v1c r2` | 2,110 (2) | 1,895 (4) | 0 (0) | 1,480 (2) | 160 (1) | 0 (0) |
| `v1n r2` | 2,120 (2) | 3,600 (3) | 0 (0) | 1,480 (2) | 120 (1) | 0 (0) |
| `v1c r3` | 10 (1) | 1,289 (5) | 0 (0) | 740 (1) | 22,140 (4) | 0 (0) |
| `v1n r3` | 20 (1) | 4,420 (3) | 840 (1) | 640 (1) | 0 (0) | 0 (0) |

- **What v1c's bases lost lay mostly where no impasse reached**, as §0's
  figure 5 found in the earlier periods, but for v1c r3. There 17,120 of the
  24,179 points lost lie under `H01`, whose first ticket met an impasse.
- **v1n's bases lost more than v1c's under two sets of draws of three**: 8,160
  against 1,930, and 7,320 against 5,645.
  - **Under run 1's draws** most of the difference is the rarest queue's. v1n
    r1 lost 4,200 points under `H04` and `H05`, whose tickets met only reported
    errors in that run, and v1c r1 lost 600.
  - **In v1n r2** 3,600 points were lost under rules whose tickets met only
    impasses, and a whole draft was born for each of them: `H13`'s 2,560,
    `H01`'s 840 and `H17`'s 200.
- **Under run 3's draws v1n's base lost 5,920 points, and v1c's 24,179.**
- **Under run 2's draws neither arm could report `H05`'s tickets**, and both
  bases lost its 2,100 points.

**A narrower rule of another queue inside a whole birth cost little.** By
governing rule with a whole birth:

| run | governing rules with a whole birth | with a narrower rule of another queue inside it | points they govern | of them inside such a rule | lost | lost inside such a rule |
|---|---|---|---|---|---|---|
| `v1c r1` | 19 | 14 | 106,430 | 1,040 | 210 | 0 |
| `v1n r1` | 19 | 13 | 119,940 | 3,780 | 2,520 | 1,320 |
| `v1c r2` | 16 | 9 | 109,340 | 1,760 | 1,895 | 80 |
| `v1n r2` | 18 | 8 | 115,110 | 0 | 3,600 | 0 |
| `v1c r3` | 16 | 11 | 73,470 | 0 | 1,289 | 0 |
| `v1n r3` | 20 | 11 | 117,090 | 0 | 4,420 | 0 |

- **In v1n r2 none of the 3,600 points lost under whole births lies inside a
  narrower rule of another queue.** Containment is not what took them.

### The two arms, on both surfaces

| run | `space` | without the keyword | with it | `corpus` | `K-a` | `cover(r)` |
|---|---|---|---|---|---|---|
| `v1c r1` | 0.9856 | 0.9713 | 1.0000 | 1,998 of 2,000 | 1/6 | case 64 |
| `v1n r1` | 0.9393 | 0.8982 | 0.9804 | 1,985 of 2,000 | 1/44 | never |
| `v1c r2` | 0.9580 | 0.9160 | 1.0000 | 1,980 of 2,000 | 7/50 | never |
| `v1n r2` | 0.9455 | 0.9036 | 0.9875 | 1,983 of 2,000 | 3/17 | case 658 |
| `v1c r3` | 0.8201 | 0.8956 | 0.7446 | 1,989 of 2,000 | 11/61 | case 658 |
| `v1n r3` | 0.9560 | 0.9506 | 0.9613 | 1,997 of 2,000 | 4/37 | case 658 |

- **With the keyword**, of its 67,200 points, v1c's bases lost 0, 0 and 17,160,
  and v1n's 1,320, 840 and 2,600.
- **Without it**, v1c's lost 1,930, 5,645 and 7,019, and v1n's 6,840, 6,480 and
  3,320.
- **On the arrivals**, v1n's bases decide 1,983 to 1,997 of the 2,000 cases
  right, and v1c's 1,980 to 1,998.
- **`cover(r)`** is the case at which the base's rules first cover every point.
  It came at case 658 in v1n r2, v1c r3 and v1n r3, and at case 64 in v1c r1.
  It never came in v1c r2 or v1n r1.

### The recall of the eight queues

Over the space:

| run | `T1_GENERAL` | `T2_TECHNICAL` | `T3_ENGINEERING` | `BILLING_SPECIALIST` | `SECURITY_INCIDENT` | `ACCOUNT_MANAGER` | `ONCALL_ESCALATION` | `SELF_SERVICE_DEFLECT` |
|---|---|---|---|---|---|---|---|---|
| `v1c r1` | 0.9962 | 0.9943 | 0.8655 | 1.0000 | 1.0000 | 1.0000 | 0.9048 | 1.0000 |
| `v1n r1` | 0.9655 | 0.9641 | 0.8460 | 1.0000 | 1.0000 | 0.9270 | 0.3333 | 1.0000 |
| `v1c r2` | 0.9693 | 1.0000 | 0.9413 | 1.0000 | 1.0000 | 0.8905 | 0.5079 | 0.9756 |
| `v1n r2` | 0.9962 | 0.9967 | 0.9169 | 1.0000 | 0.9833 | 0.8443 | 0.5079 | 1.0000 |
| `v1c r3` | 1.0000 | 0.9914 | 0.9095 | 1.0000 | 0.6603 | 0.8783 | 0.3683 | 0.9942 |
| `v1n r3` | 0.9962 | 1.0000 | 0.9218 | 1.0000 | 0.9484 | 0.9684 | 0.6603 | 1.0000 |

Over the corpus, for the four rarest queues:

| run | `ONCALL_ESCALATION` | `SECURITY_INCIDENT` | `T3_ENGINEERING` | `ACCOUNT_MANAGER` |
|---|---|---|---|---|
| `v1c r1` | 6 of 7 | 20 of 20 | 117 of 117 | 109 of 109 |
| `v1n r1` | 4 of 7 | 20 of 20 | 115 of 117 | 101 of 109 |
| `v1c r2` | 1 of 7 | 20 of 20 | 116 of 117 | 100 of 109 |
| `v1n r2` | 1 of 7 | 20 of 20 | 116 of 117 | 104 of 109 |
| `v1c r3` | 5 of 7 | 17 of 20 | 115 of 117 | 106 of 109 |
| `v1n r3` | 7 of 7 | 20 of 20 | 115 of 117 | 109 of 109 |

- **`SECURITY_INCIDENT`.** v1c's bases recall 1, 1 and 0.6603 of its points, and
  v1n's 1, 0.9833 and 0.9484.
- **`ONCALL_ESCALATION`.** v1c's bases recall 19/21, 32/63 and 116/315 of its
  points, and v1n's 1/3, 32/63 and 208/315. Both arms' medians are 32/63.
- **`ACCOUNT_MANAGER`.** v1c's recall 1, 0.8905 and 0.8783, and v1n's 0.9270,
  0.8443 and 0.9684.

### The placement rounds

`O` is every rule of another queue that a draft meets. v1c's list, in both arms,
lists a rule of `O` or leaves it out, and a left-out rule carries its reason:
inside the draft, containing it, or crossing it on a region already governed.

| run | rounds sent | rounds not sent | `O`, every rule of another queue met | rules listed | listed: crossing / equal | left out: inside / containing / governed |
|---|---|---|---|---|---|---|
| `v1c r1` | 41 | 2 | 379 | 279 | 277 / 2 | 18 / 65 / 17 |
| `v1n r1` | 50 | 2 | 332 | 256 | 255 / 1 | 6 / 47 / 23 |
| `v1c r2` | 52 | 2 | 369 | 316 | 314 / 2 | 7 / 21 / 25 |
| `v1n r2` | 35 | 2 | 232 | 180 | 180 / 0 | 7 / 27 / 18 |
| `v1c r3` | 59 | 3 | 511 | 419 | 418 / 1 | 20 / 42 / 30 |
| `v1n r3` | 39 | 2 | 317 | 248 | 248 / 0 | 10 / 34 / 25 |

- **Every unplaced answer left out only crossing rules**, in both arms: 10 under
  v1c and 11 under v1n.
- **Rounds not sent**, because every rule their draft met was left out: 7 under
  v1c and 6 under v1n.

**The refusals by the length of the list**, over each arm's three runs:

| arm, three runs | lists of 1 rule: unplaced of rounds | 2 to 5 | 6 to 10 | 11 or more |
|---|---|---|---|---|
| v1c | 1 of 25 | 5 of 63 | 2 of 35 | 2 of 29 |
| v1n | 0 of 19 | 8 of 57 | 1 of 34 | 2 of 14 |

| run | rounds | rules listed, median | the longest | lists at `ONCALL_ESCALATION` drafts | at `SECURITY_INCIDENT` drafts |
|---|---|---|---|---|---|
| `v1c r1` | 41 | 5 | 28 | 4, 5, 11, 12 | 2, 19, 22, 28 |
| `v1n r1` | 50 | 4 | 29 | 2, 4, 4 | 11, 13, 29 |
| `v1c r2` | 52 | 4 | 34 | 5, 14 | 10, 11, 11, 17, 34 |
| `v1n r2` | 35 | 4 | 17 | 4, 10 | 7, 17 |
| `v1c r3` | 59 | 5 | 41 | 5, 9, 17 | 9, 10, 22, 41 |
| `v1n r3` | 39 | 5 | 21 | 18, 20, 21 | 8, 19 |

**The lists a whole draft at an impasse met were short**, in both arms:

| run | rounds after a whole draft at an impasse | rules listed, median | rounds after another draft at an impasse | rules listed, median |
|---|---|---|---|---|
| `v1c r1` | 6 | 2.5 | 3 | 1 |
| `v1n r1` | 9 | 3 | 6 | 2 |
| `v1c r2` | 8 | 2 | 16 | 3 |
| `v1n r2` | 10 | 5.5 | 3 | 2 |
| `v1c r3` | 10 | 3.5 | 16 | 3.5 |
| `v1n r3` | 10 | 2.5 | 4 | 5.5 |

- **The one whole draft at an impasse not born** was v1c r3's at case 77, which
  `H16` governs. Its round listed five crossing rules, and its answer declared
  no side against any of them, so it ended unplaced.

### The drafts, the verdicts and the edges

| run | drafts of the right queue | born | unplaced | refused | placement rounds | rules listed, median [range] |
|---|---|---|---|---|---|---|
| `v1c r1` | 49 of 51, 0.9608 | 49 | 1 | 1 | 41 | 5 [1–28] |
| `v1n r1` | 50 of 53, 0.9434 | 50 | 3 | 0 | 50 | 4 [1–29] |
| `v1c r2` | 57 of 59, 0.9661 | 57 | 2 | 0 | 52 | 4 [1–34] |
| `v1n r2` | 44 of 44, 1.0000 | 39 | 4 | 1 | 35 | 4 [1–17] |
| `v1c r3` | 72 of 73, 0.9863 | 66 | 7 | 0 | 59 | 5 [1–41] |
| `v1n r3` | 45 of 45, 1.0000 | 41 | 4 | 0 | 39 | 5 [1–21] |

| run | citations of `H01` to `H29` | other citations | edges by the engine's verdict | copies born |
|---|---|---|---|---|
| `v1c r1` | 83 | 278 | 258 ok, 20 closing a cycle, 1 outside the neighbourhood | 4 |
| `v1n r1` | 63 | 252 | 231 ok, 8 closing a cycle, 6 outside the neighbourhood | 4 |
| `v1c r2` | 119 | 308 | 287 ok, 20 closing a cycle, 18 outside the neighbourhood | 3 |
| `v1n r2` | 88 | 170 | 162 ok, 3 closing a cycle, 33 outside the neighbourhood | 1 |
| `v1c r3` | 65 | 354 | 309 ok, 22 closing a cycle, 6 outside the neighbourhood | 3 |
| `v1n r3` | 130 | 213 | 201 ok, 6 closing a cycle, 15 outside the neighbourhood | 0 |

- **v1c bore 172 rules, and v1n 130.** The validator refused one rule in each
  arm. `refused(r)`, the escalations that ended unplaced, was 1 of 51, 2 of 59
  and 7 of 73 under v1c, and 3 of 53, 4 of 44 and 4 of 45 under v1n.
- **The citations** count every identifier in `beats` and `loses_to`, over both
  calls of every escalation.
  - The manual's identifiers made 267 of v1c's 1,207 citations, and 281 of
    v1n's 916.
  - None of them names a rule of a base, and each is dropped and recorded.
- **No edge was refused against containment**, in either arm.

| run | births whose round left a rule out | of them with the ticket's queue | rules born | the governing rule's region | some listed rule's region |
|---|---|---|---|---|---|
| `v1c r1` | 35 | 33 | 49 | 20 | 20 |
| `v1n r1` | 30 | 29 | 50 | 20 | 20 |
| `v1c r2` | 25 | 25 | 57 | 14 | 14 |
| `v1n r2` | 20 | 20 | 39 | 17 | 17 |
| `v1c r3` | 32 | 31 | 66 | 14 | 14 |
| `v1n r3` | 27 | 27 | 41 | 20 | 20 |

### The edges refused for closing a cycle

An edge the engine refused for closing a cycle is *right* when its declared
winner is the better rule over the pair's shared region, by
`rung3/edge_direction.py`'s `verdict`. It is read on the whole space and on the
half without the keyword. Beside each right edge are the points of the shared
region on which the final base leaves both rules undefeated, where the edge
would decide now. Of those, the record counts where its winner's queue is the
truth.

| run | edges refused for closing a cycle | space: right / wrong / tie or neither ever right | without the keyword: right / wrong / tie or neither | the right ones' shared points both rules still hold at the end | of them, where the winner's queue is the truth |
|---|---|---|---|---|---|
| v1c, three runs | 62 | 33 / 15 / 14 | 22 / 15 / 25 | 1,285 | 1,270 |
| v1n, three runs | 17 | 10 / 3 / 4 | 9 / 3 / 5 | 3,420 | 3,420 |
| `v1c r1` | 20 | 7 / 5 / 8 | 7 / 5 / 8 | 210 | 210 |
| `v1n r1` | 8 | 5 / 1 / 2 | 4 / 1 / 3 | 0 | 0 |
| `v1c r2` | 20 | 15 / 3 / 2 | 6 / 3 / 11 | 0 | 0 |
| `v1n r2` | 3 | 2 / 0 / 1 | 2 / 0 / 1 | 2,120 | 2,120 |
| `v1c r3` | 22 | 11 / 7 / 4 | 9 / 7 / 6 | 1,075 | 1,060 |
| `v1n r3` | 6 | 3 / 2 / 1 | 3 / 2 / 1 | 1,300 | 1,300 |

- **v1c's three runs had 62 refused edges, 33 of them right. v1n's had 17, 10
  of them right.**
- **The right ones leave more points open under v1n**: 3,420 against v1c's
  1,285. In v1n r2, two right edges refused leave 2,120 points that both rules
  still hold at the end, every one where the winner's queue is the truth.

### The channel's reports

| run | impasses | conflicts | wrong decisions | reported | reported and escalated | not reported |
|---|---|---|---|---|---|---|
| `v1c r1` | 17 | 2 | 56 | 32 | 32 | 24 |
| `v1n r1` | 17 | 2 | 68 | 34 | 34 | 34 |
| `v1c r2` | 29 | 3 | 59 | 27 | 27 | 32 |
| `v1n r2` | 19 | 0 | 49 | 25 | 25 | 24 |
| `v1c r3` | 38 | 4 | 57 | 31 | 31 | 26 |
| `v1n r3` | 18 | 2 | 52 | 25 | 25 | 27 |

- **Every reported wrong decision escalated**, in every run, as
  `PLAN_CHANNEL.md` §2.2 sets.
- **The channel reported 90 of v1c's 172 wrong decisions and 84 of v1n's 169.**
  The ones it did not report stood.

Reported and escalated, of the base's wrong decisions, for the rules that govern
the rarest tickets:

| governing rule | `v1c r1` | `v1n r1` | `v1c r2` | `v1n r2` | `v1c r3` | `v1n r3` |
|---|---|---|---|---|---|---|
| `H04` | 2 of 3 | 2 of 4 | 2 of 4 | 2 of 4 | 2 of 4 | 2 of 4 |
| `H05` | 1 of 1 | 1 of 2 | 0 of 3 | 0 of 3 | 1 of 2 | 1 of 2 |
| `H01` | 3 of 4 | 2 of 3 | 0 of 0 | 0 of 0 | 2 of 5 | 1 of 1 |
| `H02` | 1 of 3 | 0 of 0 | 1 of 2 | 0 of 0 | 0 of 0 | 0 of 0 |
| `H06` | 2 of 4 | 2 of 4 | 2 of 3 | 2 of 3 | 2 of 4 | 2 of 5 |

### The rare queues

| queue | run | escalations | drafted right | tickets decided by rules | decided right |
|---|---|---|---|---|---|
| `ONCALL_ESCALATION` | `v1c r1` | 4 | 4 | 3 | 2 |
| `ONCALL_ESCALATION` | `v1n r1` | 3 | 3 | 4 | 1 |
| `ONCALL_ESCALATION` | `v1c r2` | 2 | 2 | 5 | 0 |
| `ONCALL_ESCALATION` | `v1n r2` | 2 | 2 | 5 | 0 |
| `ONCALL_ESCALATION` | `v1c r3` | 3 | 3 | 4 | 1 |
| `ONCALL_ESCALATION` | `v1n r3` | 3 | 3 | 4 | 1 |
| `SECURITY_INCIDENT` | `v1c r1` | 4 | 4 | 16 | 13 |
| `SECURITY_INCIDENT` | `v1n r1` | 3 | 3 | 17 | 16 |
| `SECURITY_INCIDENT` | `v1c r2` | 5 | 5 | 15 | 14 |
| `SECURITY_INCIDENT` | `v1n r2` | 2 | 2 | 18 | 18 |
| `SECURITY_INCIDENT` | `v1c r3` | 4 | 4 | 16 | 13 |
| `SECURITY_INCIDENT` | `v1n r3` | 2 | 2 | 18 | 18 |
| `T3_ENGINEERING` | `v1c r1` | 5 | 5 | 112 | 110 |
| `T3_ENGINEERING` | `v1n r1` | 6 | 6 | 111 | 104 |
| `T3_ENGINEERING` | `v1c r2` | 5 | 5 | 112 | 110 |
| `T3_ENGINEERING` | `v1n r2` | 5 | 5 | 112 | 110 |
| `T3_ENGINEERING` | `v1c r3` | 5 | 5 | 112 | 108 |
| `T3_ENGINEERING` | `v1n r3` | 5 | 5 | 112 | 103 |
| `ACCOUNT_MANAGER` | `v1c r1` | 5 | 5 | 104 | 102 |
| `ACCOUNT_MANAGER` | `v1n r1` | 8 | 8 | 101 | 91 |
| `ACCOUNT_MANAGER` | `v1c r2` | 6 | 6 | 103 | 93 |
| `ACCOUNT_MANAGER` | `v1n r2` | 4 | 4 | 105 | 102 |
| `ACCOUNT_MANAGER` | `v1c r3` | 11 | 11 | 98 | 95 |
| `ACCOUNT_MANAGER` | `v1n r3` | 7 | 7 | 102 | 98 |

- **The proposer drafted the right queue at every escalation of these four
  queues**, in every run.
- **As they arrived, the rarest queue's other tickets were mostly decided
  wrongly.** Of the tickets the bases decided without escalating, v1c's decided
  2 of 3, 0 of 5 and 1 of 4 right, and v1n's 1 of 4, 0 of 5 and 1 of 4. The
  final bases are read in the recall tables above.

### Each run beside the transcriber, and beside the earlier periods

Under its own draws:

| run | escalations, the run / the transcriber | calls | `space` | `ONCALL_ESCALATION` recall |
|---|---|---|---|---|
| `v1c r1` | 51 / 23 | 92 / 42 | 0.9856 / 0.9999 | 19/21 / 1 |
| `v1n r1` | 53 / 23 | 103 / 42 | 0.9393 / 0.9999 | 1/3 / 1 |
| `v1c r2` | 59 / 22 | 111 / 40 | 0.9580 / 0.9842 | 32/63 / 2/3 |
| `v1n r2` | 44 / 22 | 79 / 40 | 0.9455 / 0.9842 | 32/63 / 2/3 |
| `v1c r3` | 73 / 23 | 132 / 42 | 0.8201 / 0.9999 | 116/315 / 1 |
| `v1n r3` | 45 / 23 | 84 / 42 | 0.9560 / 0.9999 | 208/315 / 1 |

- **Every run asked about twice as often as the transcriber or more**, and no
  base reached its `space` under the same draws.
- **Under run 1's draws v1c r1's base decides 0.9856 of the space**, the most of
  the nine level-3 v1c runs set side by side below.

Under the same draws, across dates: `PLAN_PLACEMENT.md`'s v1c run, of
2026-11-07 and 2026-11-08, then `PLAN_WHOLE.md`'s v1c, this plan's v1c,
`PLAN_WHOLE.md`'s v1d and this plan's v1n, in that order in each cell. Each
fraction is a share, reduced, as `score.json` keeps it, and not a count:

| draws | `space` | `whole_I(r)` | `impasses(r)` | `ONCALL_ESCALATION` recall | calls |
|---|---|---|---|---|---|
| run 1's draws | 0.9674 / 0.9192 / 0.9856 / 0.9574 / 0.9393 | 5/18 / 1/3 / 9/17 / 11/17 / 11/17 | 37 / 26 / 17 / 17 / 17 | 8/15 / 11/15 / 19/21 / 2/15 / 1/3 | 186 / 168 / 92 / 91 / 103 |
| run 2's draws | 0.9683 / 0.9160 / 0.9580 / 0.9804 / 0.9455 | 1/3 / 14/31 / 9/28 / 9/13 / 12/19 | 32 / 35 / 29 / 14 / 19 | 128/315 / 2/3 / 32/63 / 2/3 / 32/63 | 126 / 132 / 111 / 110 / 79 |
| run 3's draws | 0.9510 / 0.9222 / 0.8201 / 0.9482 / 0.9560 | 13/27 / 11/36 / 13/38 / 5/8 / 2/3 | 28 / 39 / 38 / 17 / 18 | 1/15 / 1 / 116/315 / 1/3 / 208/315 | 167 / 157 / 132 / 97 / 84 |

| draws | `born_W(r)` | whole of right-queue drafts at the defaults' impasses | `refused(r)` |
|---|---|---|---|
| run 1's draws | 7/10 / 7/8 / 1 / 9/11 / 1 | 1 of 10 / 1 of 3 / 1 of 3 / 1 of 3 / 1 of 6 | 5/49 / 1/11 / 1/51 / 5/48 / 3/53 |
| run 2's draws | 1 / 6/7 / 1 / 8/9 / 1 | 0 of 7 / 0 of 7 / 0 of 13 / 1 of 2 / 2 of 6 | 1/17 / 5/72 / 2/59 / 7/58 / 1/11 |
| run 3's draws | 10/13 / 10/11 / 12/13 / 7/10 / 1 | 1 of 6 / 0 of 11 / 1 of 13 / 1 of 3 / 1 of 6 | 8/87 / 5/42 / 7/73 / 8/55 / 4/45 |

- **v1c's `space` spread wider in this period than in either earlier one**:
  0.8201 to 0.9856, against 0.9510 to 0.9683 and 0.9160 to 0.9222 (§0).
- **v1n's whole shares at the impasses lie beside v1d's**, run for run: 11/17
  and 11/17, 12/19 and 9/13, 2/3 and 5/8. v1d's paragraph was sent at every
  first call, and v1n's notice at the impasses alone.
- **This is reported, never adjudicated.** It crosses dates.

### The direction

`RL-e`'s statistic on this plan's runs, by arm: the share of strict pairs whose
placed edge points at the better rule, by older rule, beyond the keyword. Beside
it is the Stage C ranking's reading on the same pairs and units.

| arm | units | declared: strict pairs right | declared, by older rule | ranking: strict pairs right | ranking, by older rule | difference |
|---|---|---|---|---|---|---|
| v1c | 120 | 349 of 434 | 0.8490 | 394 of 434 | 0.8977 | −0.0486 |
| v1n | 88 | 258 of 313 | 0.8397 | 293 of 313 | 0.9418 | −0.1021 |

- **In both arms the declared edges point at the better rule less often than a
  fixed ranking of the queues does**, as in every loop since
  `PLAN_REASONED_LOOP.md` (`RL-e` and `RL-f` refuted).
- **The gap is −0.0486 under v1c, and −0.1021 under v1n.**
- Reported, and it adjudicates nothing.

### The online figures

| run | rules | escalations | coverage | reuse | end to end | silent errors | `prop` | rejected | dead |
|---|---|---|---|---|---|---|---|---|---|
| `v1c r1` | 49 | 51 | 0.9905 | 0.8367 | 0.9780 | 0.0126 | 0.9608 | 2 | 8 |
| `v1n r1` | 50 | 53 | 0.9905 | 0.8400 | 0.9725 | 0.0182 | 0.9434 | 3 | 8 |
| `v1c r2` | 57 | 59 | 0.9840 | 0.8421 | 0.9675 | 0.0168 | 0.9661 | 2 | 9 |
| `v1n r2` | 39 | 44 | 0.9905 | 0.9231 | 0.9785 | 0.0121 | 1.0000 | 5 | 3 |
| `v1c r3` | 66 | 73 | 0.9790 | 0.8939 | 0.9655 | 0.0138 | 0.9863 | 7 | 7 |
| `v1n r3` | 41 | 45 | 0.9900 | 0.9756 | 0.9765 | 0.0136 | 1.0000 | 4 | 1 |

These are rung 2's online metrics over the arrivals, as each record keeps them.
`silent errors` is its `silent_error_rate`: of the cases the engine decided with
a queue, the share whose record is wrong. `rejected` counts the escalations
whose rule was not born, unplaced or refused.

### What the verdicts say

- **Told at an impasse that no rule of the base matches, the loop's first call
  writes the governing region whole about twice as often** (`IM-a` holds, thin).
  - v1n's median run wrote it in 0.6471 of its right-queue first-call drafts at
    its impasses, and v1c's in 0.3421, within the period.
  - Pooled, v1n's 35 of 54, 0.6481, sits a little under what the notice wrote
    asked alone at the 54 tickets where a DeepInfra loop had met an impasse,
    0.7212 (`PLAN_CAUSE.md`'s `CA-g`). A text that worked alone carried into the
    loop.
  - It is thin because v1c r1 wrote 9 of its 17 whole without the notice.
- **At the defaults it still narrows** (`IM-b` holds), as `FINDINGS_CAUSE.md`'s
  reading C found it asked alone.
  - v1n wrote 4 of its 18 right-queue drafts there whole, and none of the 8 at
    `H29`'s tickets, the catch-all's. What it did not write whole was *other*,
    within or across the region, every time.
  - It is a replication, and surprised its author less than a first measurement
    would have.
- **The round let every whole draft the notice drew be born** (`IM-f` holds).
  The lists they met were short, and the round left none of them unplaced.
- **The whole drafts took impasses away** (`IM-e` holds, thin). v1n met 54
  impasses in its three runs, and v1c 84. Under run 1's draws both met 17, and
  that run in place of v1c's median would refute the row.
- **And the base decided no more of the function for it** (`IM-c` refuted, thin;
  `IM-d` holds, thin). That was the bet, and it came out as the drafter
  expected, for a reason §0 named.
  - **The notice's direct room was small.** In two of v1c's three runs what its
    base lost lay mostly under rules whose tickets met no impasse, as in five of
    the six earlier runs (§0's figure 5). The notice is not sent there.
  - **Its indirect room was one ticket, and it reached it the other way.** The
    pair v1n gained turned on case 44, `H01`'s first ticket. The notice did not
    act at it. A whole draft of `H20` at case 13, under the notice, took case
    44's impasse away, and the reported error the channel then raised was
    answered under v1c's text. The same messages had drawn a cut in v1c r3.
  - **Elsewhere the bases the notice built lost more.** Under run 1's draws the
    difference is mostly the rarest queue's, at tickets no impasse reached.
    Under run 2's it lies under rules whose regions a whole draft at an impasse
    had written, and not inside rules of another queue nested in them.
- **So the notice moves the drafts it is sent with, and not what the base
  decides.**
  - **§0's reading of the rows together.** With `IM-a` and `IM-d` holding and
    `IM-c` refuted, the notice carries, costs nothing and compiles nothing more.
    Here its cost lies within `IM-d`'s line, thinly.
  - **The next lever is at the reported errors.** In four runs of six, most of
    what a base lost lay under rules whose tickets met no impasse in the run:
    v1c r1's, v1c r2's, v1n r1's and v1n r3's.

### What Stage C does not settle

1. **Why v1n r2's whole births lost 3,600 points under their own rules.** A
   whole draft was born at an impasse for each of `H13`, `H01` and `H17`, no
   narrower rule of another queue lies inside one of them, and the right edges
   refused for a cycle leave 2,120 points open in that base. Which rules took
   the points, and through which edges, would take a reading of that base.

   **[NOTE 2026-11-29, later] Read POST-RUN: through one newborn's refused
   losses, and two edges pointed wrong.** 2,120 of the 3,600 points are left
   open where `R0039`, born at case 1818, declared itself below `R0001` and
   `R0023`. The engine refused both losses, because its own win, installed
   first, already reached them through rules no point of the pairs sees. Two
   newborns declared above a whole birth, wrongly, took the other 1,480. *Four
   things Stage C left free*, A, below.
2. **Why v1n r1 lost the rarest queue**, under draws that let v1c r1 recall
   19/21 of it. Every first call at the queue's tickets carried v1c's text in
   both arms. v1c r1 wrote `H05`'s region whole at case 257 and v1n r1 cut it.
   Whether the base the notice had built changed what those calls met, or the
   draw did, is not read.

   **[NOTE 2026-11-29, later] Read POST-RUN: a draw, and then a side declared
   under the notice.** `H05`'s part is case 257's draw: the same messages drew
   the region whole in v1c r1 and a cut in v1n r1. `H04`'s is the rule v1c r1
   bore at case 954, where its base met a conflict. v1n r1 met that ticket as a
   wrong decision by the rule both runs drew at case 0: a draw at case 85 had
   left case 658 an impasse, and the notice's first call there declared
   `H08`'s whole rule below it. *Four things Stage C left free*, B, below.
3. **Whether a pair's verdict turns on one ticket's draw.** Under run 3's draws
   the same messages at case 44 drew a cut in one arm and the region whole in
   the other, and that one difference is most of the pair's 0.1359.

   **[NOTE 2026-11-29, later] Read in part POST-RUN.** Case 44's prompt under
   `v` was drawn five times in this plan's runs and in `PLAN_CAUSE.md`'s asks,
   and was whole twice. Of the prompts the loop sent drawn twice or more, about
   half drew both kinds. *Four things Stage C left free*, D, below.
4. **Why the notice wrote `H08` and `H28` whole and never `H29`.** Reading C's
   account of a missing default narrowed holds at `H29`. At `H08` and `H28` the
   notice wrote the region whole in 4 of 10 drafts, on few drafts.

   **[NOTE 2026-11-29, later] Read POST-RUN: it is four prompts'.** `H29`'s eight
   drafts came from four tickets, and asked alone in `PLAN_CAUSE.md` those
   prompts were whole once in eight. *Four things Stage C left free*, C, below.
5. **Why the notice works in the loop.** The notes and the reasoning are
   recorded whole, and no stage codes them.

   **[NOTE 2026-11-29, later] Read POST-RUN: the loop asks the prompt that works
   alone.** v1n's first call at an impasse is `PLAN_CAUSE.md`'s arm `i`'s
   prompt, byte for byte, and at its impasses it wrote the region whole as often
   as the same prompts' asks. *Four things Stage C left free*, D, below.
6. **What §13 of the plan names**: the review notice that says what the base
   decided, a text for the defaults, the conflict notice, the rarest queue, a
   right edge refused for a cycle, the list's length against the text, and one
   model, one provider, one manual, one arrival order, one coverage, and three
   runs an arm.

---

## Four things Stage C left free — POST-RUN

**Asked for by Sergi on 2026-11-29, after Stage C.** *What Stage C does not
settle*, above, names four things the records can answer without a call: its
first, second, fourth and fifth items. These two readings answer them on the
records alone. They spend nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m impasse.lost` and
`PYTHONHASHSEED=0 python3 -m impasse.notice`, on 2026-11-29, on the branch
of #316.
- **The expectations came first.** `d66e76a` on `main` carries `impasse/lost.py`
  and its eight clauses, and `2f21b11` carries `impasse/notice.py` and its
  eight. Each was written and committed before its reading ran.
- **Each ran first from `6d53a3c`**, `2f21b11` on `main`, and printed the
  verdicts below. Each module then gained a part read after that run, in
  `66fea4b`, `46771c1` on `main`. Neither part carries an expectation, and no
  clause was changed. Both readings ran again from `66fea4b` and printed the
  same verdicts.
- **The records were committed alone after it**, as `2a91311` and `e4b6184` on
  `main`.
- **On #316's branch the eight commits were `e390eba`, `6d53a3c`, `66fea4b`,
  `666c61f`, `34288c9`, `40de8c0`, `8ad52cb` and `0fd48ec`.** Each pair has
  the same subject, the same tree and the same `git patch-id --stable`, and
  the GitHub API names #316 behind the eight `main` commits.
- **Their `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `7eef62b0b5f9a8d0`.
- **The records are [`lost.json`](lost.json) and [`notice.json`](notice.json).**
  - `lost.json`'s seven gates passed in every run they read. The base replayed
    is the run's, and its lost points by governing rule are Stage C's. The ways
    partition every part read. Every whole birth read holds its part. Every
    refused edge it analyses was refused at its first try by a path. The rarest
    queue's reading is Stage C's. The notice was sent where the record says.
    Every arrival, replayed, gives its row's outcome.
  - `notice.json`'s five gates passed. Every ticket `PLAN_CAUSE.md` asked has its
    `i` ask's messages equal to v1n's first call's at an impasse, and its `v`
    ask's equal to v1c's, byte for byte, under one request. The classes are both
    plans' Stage C's. Every answer keeps its reasoning and its payload. The three
    codebooks' development counts come back. The notice was sent where the
    record says.

**The same prompt, asked twice.** A first call reads its ticket alone. At an
impasse v1n's first call is `PLAN_CAUSE.md`'s arm `i`'s prompt, and every other
first call of both arms is its arm `v`'s. `PLAN_CAUSE.md` asked both at its 136
tickets, once a pass, on 2026-11-25 and 2026-11-26, with the model, the
temperature, the reasoning, the budget and the pin this plan's runs used. So
each first call of the loop is one more draw of a prompt already drawn, wherever
its ticket is one of the 136. v1n's impasses were at such a ticket in 51 of its
54 right-queue first calls there.

### A. Why v1n r2's whole births lost points under their own rules

**What it reads.** In every run, every listed rule whose part lost points in the
final base and at whose tickets a whole first-call draft was born. In v1n r2
they are Stage C's three.
- **Each part's lost points** are read by `channel/lost.py`'s ways.
- **Beside them** are the pairs standing on its contested points, and the edges
  by which another queue takes its points.
- **Every refused edge on them** is read at its first try, by
  `ranked/refusals.py`'s `replay`.

| part | its whole birth | points | lost | in a conflict | taken by an edge | by containment |
|---|---|---|---|---|---|---|
| `H13`, to `ACCOUNT_MANAGER` | `R0001`, case 0 | 7,680 | 2,560 | 1,920 | 640 | 0 |
| `H01`, to `SECURITY_INCIDENT` | `R0015`, case 44 | 33,600 | 840 | 0 | 840 | 0 |
| `H17`, to `T3_ENGINEERING` | `R0023`, case 141 | 2,200 | 200 | 200 | 0 | 0 |

- **Most were left open** (W1 holds): 2,120 of the 3,600 points in a conflict.
- **Every point left open stands where a refused edge would decide it**
  (W2 holds). Both rules of a refused edge whose winner is the part's queue's
  stand on all 2,120, and the policy's queue there is the winner's.
- **Both refused edges were one newborn's losses** (W3 holds, the bet).
  - **The newborn.** `R0039`, a rule of `T2_TECHNICAL`, was born at case 1818,
    a reported error at a ticket of `H18`. It reads enterprise accounts and the
    integrations product.
  - **Its losses.** Its answer declared it below `R0001` and below `R0023`, as
    the policy orders them.
  - **The refusal.** The engine refused both for closing a cycle.
- **Each cycle closed through `R0039`'s own win, installed before its losses**
  (W4 holds: `own answer`, both).
  - **The win.** Its answer declared it above `R0031`, a rule of
    `SELF_SERVICE_DEFLECT` born at case 527, with severity 4 and no prior
    tickets.
  - **The path.** From `R0031` the base already reached `R0001`, by declared
    wins through `R0022`, an account manager's rule of the billing product, and
    `R0012` or `R0006`, billing's own.
  - **The cycle.** So once `R0039` beat `R0031`, `R0001` beating `R0039` would
    have closed a cycle. `R0023` stood one step below `R0001`, by `R0001`'s
    declared win.
  - **No point the pairs share sees the cycle.** Its rules miss every point
    `R0039` shares with `R0001`, and with `R0023`.
- **The other 1,480 points were taken by two edges pointed wrong.** Each was a
  newborn declaring itself above an older whole birth.
  - **`R0004`**, of `T2_TECHNICAL`, born at case 3 (mobile, severity 2), above
    `R0001`, on 640 points.
  - **`R0030`**, of `T3_ENGINEERING`, born at case 513, a reported error
    (severity 1, business, billing), above `R0015`, on 840.
  - **On the points each pair shares**, the policy sides with the whole birth's
    rule.

Beside it, every run's whole births that lost points:

| run | parts | lost | in a conflict | by an edge | by containment | refused edges on them |
|---|---|---|---|---|---|---|
| `v1c r1` | `H08` | 210 | 210 | 0 | 0 | 1, a newborn's loss |
| `v1n r1` | `H03`, `H09`, `H13`, `H14` | 2,520 | 0 | 1,620 | 900 | none |
| `v1c r2` | `H12`, `H13`, `H14`, `H26` | 1,895 | 0 | 1,815 | 80 | none |
| `v1n r2` | `H01`, `H13`, `H17` | 3,600 | 2,120 | 1,480 | 0 | 2, a newborn's losses |
| `v1c r3` | `H03`, `H12`, `H13`, `H16`, `H18` | 1,289 | 20 | 1,269 | 0 | 1, a newborn's win |
| `v1n r3` | `H01`, `H05`, `H14` | 4,420 | 1,300 | 3,120 | 0 | 1, a newborn's loss |

- **Over the six runs, the edges that take a whole birth's points are pointed
  wrong**: 44 of 45, and 34 of them were installed at their winner's birth.
- **The edges refused on those points are right**: 5 of 5. Four were a
  newborn's loss closed by its own answer, and one a newborn's win closed by
  containment.
- **So a whole birth loses its points to the rules born after it.** Their
  answers declare them above it, and the engine keeps it; or below it, and the
  engine refuses it, because their own wins went in first.

### B. Why v1n r1 lost the rarest queue

**What it reads.** In every run, `channel/lost.py`'s reading of
`ONCALL_ESCALATION`, split by `H04`'s part and `H05`'s.
- **Every ticket of the queue**, as it met the base.
- **The gap under each pair of draws**: the queue's points v1c's base decides
  right and v1n's does not. Each point is read by the births of the rules of the
  queue that stand on it in v1c's base.

The queue's seven tickets under run 1's draws:

| ticket | rule | `v1c r1` | `v1n r1` |
|---|---|---|---|
| 257 | `H05` | a reported error; the region whole, born | a reported error; cut by `H20`'s dashboard, born |
| 710 | `H05` | decided right, by 257's rule | decided wrongly, by a rule of `T3_ENGINEERING`; not reported |
| 954 | `H04` | a conflict; cut by `H13`, born | decided wrongly, by `R0001`, `ACCOUNT_MANAGER`; not reported |
| 982 | `H04` | decided wrongly, by a rule of `ACCOUNT_MANAGER`; not reported | the same |
| 1432 | `H04` | a reported error; cut by the api product, born | the same draft, born |
| 1783 | `H05` | decided right, by 257's rule | decided right, by 257's rule |
| 1951 | `H04` | a reported error; cut by the integrations product, born | the same draft, born |

- **The first calls both runs made were sent the same messages**, at 257, 1432
  and 1951, by the rebuilt digests. At 1432 and 1951 they drew the same draft.
  At 257 one drew `H05`'s region whole and the other a cut.
- **The gap is 3,600 points, and nothing goes the other way.**
  - **`H05`'s part, 1,680 points, is case 257's draw** (Q1 holds). Every one
    lies inside v1c r1's rule born there.
  - **`H04`'s part, 1,920, is the base** (Q2 holds). Every one lies under v1c r1's
    rule born at case 954, a ticket v1n r1 never escalated.
- **Case 954 met v1n r1's base as a decision by `R0001`**, born at case 0, an
  impasse whose first call carried the notice (Q3 holds, the bet).
- **v1n r1's 4,200 lost points of the queue are all unwritten** (Q4 holds). No
  rule of the queue matches them. `ACCOUNT_MANAGER` decides 2,380 of them,
  `T2_TECHNICAL` 980 and `T3_ENGINEERING` 840.
- **Under run 2's draws the two bases decide the same points of the queue.**
  Under run 3's, v1n r3's decides 1,840 that v1c r3's does not, and none the
  other way.

**Read after the first run: Q3 held by its letter.**
- **Case 0 drew the same rule in both runs.** v1c r1's first call there, without
  the notice, drew the same region as v1n r1's: enterprise accounts with five
  prior tickets or more, to `ACCOUNT_MANAGER`. So the notice is not what parts
  the runs at case 954.
- **What parts them is the rule of severity 1 that stood beside it.** The
  base, replayed to the moment before case 954, shows it.
  - **In v1c r1 that rule was `R0021`**, `H08`'s region whole, drafted at case
    85, a reported error. Its answer declared it above `R0001`. At 954 it stood
    beside `R0036`, a copy of `R0001`'s region born at case 530, so the base met
    a conflict there. The escalation bore 954's cut, and the cut takes the
    slice of `H04` it holds by containment.
  - **In v1n r1 the first call at case 85**, sent the same messages, drew a cut
    by billing. So case 658, a ticket of `H08` that v1c r1's `R0021` decided
    right, met an impasse.
  - **Under the notice its first call wrote `H08`'s region whole**, `R0040`, and
    its answer declared it below `R0001`, among eight rules.
  - **At 954 `R0001` stood alone**, and decided the ticket wrongly. Its draw,
    0.531, left it unreported.
- **So at case 954 the base was a draw's first, at case 85, and a side declared
  under the notice after it, at case 658.** Neither alone parts the runs. The
  conflict v1c r1 met is what asked about the ticket.

### C. Why the notice wrote `H08` and `H28` whole and never `H29`

**What it reads.** v1n's 18 right-queue first calls at the defaults' impasses,
and the same prompts asked alone under `i` in `PLAN_CAUSE.md`'s two passes.

| ticket | rule | the loop's draws | asked alone |
|---|---|---|---|
| 1 | `H29` | other, other, other | other, other |
| 50 | `H29` | other, other | other, other |
| 64 | `H29` | other | other, whole |
| 162 | `H29` | other, other | other, other |
| 105 | `H28` | other, whole, other | other, other |
| 106 | `H28` | other | other, whole |
| 120 | `H28` | other | whole, other |
| 178 | `H28` | whole | never asked |
| 658 | `H08` | whole, whole, other | whole, whole |
| 85 | `H08` | other | never asked |

- **`H29`'s eight drafts are four prompts, and asked alone those prompts
  narrowed too** (C1 holds, the bet). One of their eight asks was whole, at
  ticket 64.
- **The loop drew at the defaults what their prompts drew alone** (C2 holds). 3
  of its 16 draws whose prompts were asked were whole. The same prompts' asks,
  weighed in the loop's proportions, give 9/32.
- **`H08`'s whole drafts are one prompt's.** Ticket 658 was whole in two of its
  three draws in the loop, and in both asks. `H28`'s are ticket 105's, once in
  three, and 178's, which was never asked alone.
- **So the *never* at `H29` is these four prompts', on eight draws.** On pass 2,
  `H29`'s tickets were written whole in 2 of 12 (`FINDINGS_CAUSE.md`, B), and
  the loop met four of them at an impasse.
- **Where the notice narrowed at the defaults, it wrote a particular case of the
  missing default** (C3 holds). `INSIDE` was in 11 of the 14 first calls not
  whole, and all 14 held no rule of another queue (C4 holds).

### D. Why the notice works in the loop

**What it reads.** Every right-queue first call of the six runs, by arm and
cause, with two codes frozen on other plans' development sets, and every prompt
the loop sent beside the same prompt's asks.
- **`ABSENT`**, `cause/general.py`'s: the reasoning says the governing rule is not
  in the base.
- **`BETWEEN`**, `halves/hidden.py`'s, the code `CA-f` reads: the reasoning names
  a conflict between two listed rules.

| | v1n, impasses | v1c, impasses | v1n, reported errors | v1c, reported errors |
|---|---|---|---|---|
| right-queue first calls | 54 | 83 | 82 | 87 |
| whole | 35 | 31 | 29 | 26 |
| `ABSENT` | 52 | 49 | 47 | 31 |
| of them, its words of the base | 47 | 19 | 11 | 9 |
| of them, its words of a condition | 5 | 30 | 36 | 22 |
| `BETWEEN` | 5 | 44 | 55 | 67 |

*Of a condition* is a match whose words of absence are *does not have*,
*contain* or *include*, or *lacks*. It can say that a listed rule does not hold a
condition of the ticket, *H18 does not have*, and not that the rule is missing.
That split was added after the first run.

- **The loop's first call under the notice is the prompt asked alone, and it draws
  what that prompt drew** (D4 holds, the bet).
  - **v1n.** At its impasses it wrote 33 of the 51 first calls whose prompts
    were asked whole. The same prompts' asks, weighed in the loop's proportions,
    give the same share, 11/17.
  - **v1c.** It wrote 30 of its 75 whole, against 0.3933 for the asks.
- **The notice is read as the governing rule missing** (D1 holds). `ABSENT` was
  in 52 of v1n's 54 first calls at its impasses, and in 49 of v1c's 83.
  - **By its words**, 47 of v1n's say the base lacks the rule, and 19 of v1c's.
  - **Most of v1c's matches** set a listed rule's conditions against the ticket.
- **And not as a conflict between two listed rules** (D2 holds). `BETWEEN` was in
  5 of v1n's 54, and in 44 of v1c's 83.
- **At the reported errors the arms read `ABSENT` apart** (D3 fails). There both
  arms send `v`'s bytes. `ABSENT` was in 47 of v1n's 82 first calls and in 31 of
  v1c's 87. `BETWEEN` differed within the line: 55 of 82, against 67 of 87.
  - **Read after the verdict, the difference is in the words of a condition**:
    36 against 22. In words of the base it is 11 against 9.
  - **It holds ticket by ticket.** At the 38 tickets both arms reported, v1n's
    share of `ABSENT` was above v1c's at 18, below at 4, and level at 16.
  - **And run by run.** Every v1n run's share is above every v1c run's: 19 of
    32, 12 of 25 and 16 of 25, against 14 of 31, 9 of 26 and 8 of 30.
  - **The notice is not sent there.** The same bytes drew a phrasing at different
    rates in the two arms' runs, and nothing here says why.
- **One prompt's draw is wide.** Count the prompts the loop sent with two
  right-queue draws or more, the asks included. Under `v`, 49 of 94 drew one kind
  every time, and under `i` 13 of 24.
- **Case 44, `H01`'s first ticket, under `v`, was drawn five times.** It was whole
  at v1c r2's impasse and at v1n r3's reported error. It was a cut at v1c r3's
  impasse and in both asks.

### The expectation

Written in the two modules' docstrings before either reading ran, and committed
before them, in `d66e76a` and `2f21b11` on `main`. It is not signed, and it
is on no scoreboard.

| clause | reading | |
|---|---|---|
| W1, at least half of v1n r2's lost points under the three whole births in a conflict | 2,120 of 3,600 | **holds** |
| W2, at least half where both rules of a refused edge with its winner the part's queue's stand | 2,120 of 3,600 | **holds** |
| W3, every such refused edge tried at its loser's birth | 2 of 2 | **holds** |
| W4, at least half of them closed through the newborn's own edges | 2 of 2 | **holds** |
| Q1, the gap holds points of `H05`'s part, every one inside v1c r1's rule born at case 257 | 1,680, all inside it | **holds** |
| Q2, at least half of the gap's points in `H04`'s part this run alone's | 1,920 of 1,920 | **holds** |
| Q3, every ticket of the queue that escalated in v1c r1 and met v1n r1's base as a decision decided by a rule born at an impasse under the notice | 1 of 1, case 954 | **holds** |
| Q4, at least half of v1n r1's lost points of the queue unwritten | 4,200 of 4,200 | **holds** |
| C1, at `H29`'s loop tickets at least four `i` asks of the right queue, and at most one whole | 1 of 8 | **holds** |
| C2, at the defaults, v1n's share whole within 1/5 of the asks' at its tickets | 3 of 16, against 9/32 | **holds** |
| C3, `INSIDE` in at least half of v1n's first calls not whole at the defaults | 11 of 14 | **holds** |
| C4, at least 17/20 of them holding no rule of another queue | 14 of 14 | **holds** |
| D1, `ABSENT` in at least 9/10 of v1n's first calls at its impasses, and in at most 13/20 of v1c's | 52 of 54, and 49 of 83 | **holds** |
| D2, `BETWEEN`'s share at the impasses at least 1/5 higher under v1c | 44 of 83, against 5 of 54 | **holds** |
| D3, at the reported errors, the arms' shares of `ABSENT` within 1/10, and of `BETWEEN` | 31 of 87 against 47 of 82, and 67 of 87 against 55 of 82 | fails |
| D4, at the impasses, each arm's share whole within 3/20 of its text's asks at its tickets | v1n 33 of 51, against 11/17; v1c 30 of 75, against 0.3933 | **holds** |

**Fifteen clauses hold, and D3 fails.**
- **All four bets held**: W3, Q3, C1 and D4.
- **Q3 held by its letter.** The part read after the first run shows v1c r1
  drawing the same rule at case 0 without the notice, so the clause did not
  measure what its account said it would.
- **D3, a control, failed** on a code that reads words a listed rule's
  conditions also carry.

### What it says

- **A whole birth loses its points to the rules born after it.** Over the six
  runs, 44 of the 45 edges that took its points were pointed wrong, mostly by a
  newborn declaring itself above it. Where a newborn declared itself below it, as the policy
  orders them, the engine refused the side if the newborn's own wins, installed
  first, already reached it. In v1n r2 one newborn's two refused losses left 2,120
  points open, through rules no point of the pairs sees.
- **The draw and the base are not two causes of the rarest queue's loss.**
  Under run 1's draws one draw, at case 257, decided `H05`'s part. At case 954 a
  draw at case 85 decided whether a later ticket of `H08` met an impasse, and
  the side the notice's first call declared there let a wrong rule decide 954
  alone. In v1c r1 a conflict asked about the ticket instead.
- **The *never* at `H29` is four prompts'.** Asked alone they narrowed seven
  times in eight. Where the notice narrows a default, it writes a particular case
  of it, as asked alone.
- **The notice works in the loop because the loop asks the prompt that works
  alone.** The first call at an impasse is the same bytes under the same
  request, and the loop drew the share whole the asks drew, prompt for prompt.
  What the notice moves is read where it is sent: the governing rule read as
  missing, and no conflict named between two listed rules.
- **But the same bytes can read apart in two arms.** At the reported errors a
  phrasing a frozen code matches came at different rates in the two arms' runs,
  ticket by ticket and run by run, with nothing of the notice in those calls. A
  control that compares codes across arms on the same bytes reads the arms'
  runs too.

### What it does not settle

1. **Why the same bytes drew `ABSENT`'s words of a condition more often in v1n's
   runs.** The runs alternated in one period, and DeepInfra served every call.
   The reasoning is kept whole. Free on the records.
2. **How wide one prompt's draw is over every record that sent it.**
   `PLAN_HALVES.md`'s arm `v`, and `PLAN_PLACEMENT.md`'s and `PLAN_WHOLE.md`'s v1c
   runs, sent `v`'s bytes too, pinned to the same provider. Case 44's prompt was
   drawn in some of them. Free on the records, once each record's request is
   held to this one.
   **[NOTE 2026-11-29, last] Read POST-RUN: the ticket decides part of the
   kind, and the draw the rest.** Over five plans' records, under `v`, κ was
   0.4368 in the early window and 0.3378 in the late one, and case 44 was whole
   in 4 of its 16 draws. *One thing the four readings left free*, E, below.
3. **The review notice that says what the base decided, and a first-call text
   that gets a missing default written whole**, are still Stage C's sixth item.
   Calls.

---

## One thing the four readings left free — POST-RUN

**Asked for by Sergi on 2026-11-29, after the four readings.** Their *What it
does not settle*, above, names one more thing the records can answer without a
call: how wide one prompt's draw is over every record that sent it, its second
item. This reading answers it on the records alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m impasse.draws`, on 2026-11-29,
on the branch of #318.
- **The expectation came first.** `18ef60d` on `main` carries `impasse/draws.py`
  and its five clauses, written and committed before the reading ran.
- **It ran first from `cfba441`**, `18ef60d` on `main`, and printed the
  verdicts below. Its record was committed alone, as `cadcd0f` on `main`.
- **The module then gained a part read after that run**, in `d5487e0`,
  `587a976` on `main`: the counts behind the tables below. It carries no expectation, and no clause was
  changed. The reading ran again from `d5487e0` and printed the same verdicts.
  Apart from `_env` and that part, the two records are the same, key for key.
- **The second record was committed alone**, as `3bfdf27` on `main`, and this
  section reads it.
- **On #318's branch the six commits were `cfba441`, `5583b74`, `d5487e0`,
  `1c30f37`, `c787553` and `65deec9`.** Each pair has the same subject, the
  same tree and the same `git patch-id --stable`, and the GitHub API names
  #318 behind the six `main` commits.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `0687ae71e825525e`.
- **The record is [`draws.json`](draws.json).** Its five gates passed:
  - every draw's messages are its text's for its ticket, byte for byte. The
    asks are held to it by their digests, the loops by the system prompt,
    paragraphs and fingerprint each record keeps, and the bridge's DeepInfra
    half by its digests;
  - every record kept this plan's request;
  - no answer in them was served by another provider, and every loop draw is
    an escalation's first call;
  - the classes are the records'. The first calls' are this plan's and
    `PLAN_WHOLE.md`'s Stage C's run by run, and `PLAN_PLACEMENT.md`'s as
    `placement/cost.py` recorded them. The passes' are `PLAN_HALVES.md`'s and
    `PLAN_CAUSE.md`'s Stage C's arm by arm, and the bridge's half answered and
    named the right queue as `PLAN_PLACEMENT.md`'s Stage C counts;
  - every record was asked inside its window.

### E. How wide one prompt's draw is, over every record that sent it

**What it reads.** A draw is one answer to one prompt: level 3's system prompt
and one user message, a paragraph and a ticket. Every draw read was asked under
this plan's request, pinned to DeepInfra, and a loop's draw is an escalation's
first call. 3,726 draws were read. The two kept after a retry for a failed parse
were left out, because v1's retry message had been sent after the model's first
answer.

| records | dates, UTC | `v` | `i` | `d` | `e` | `h` | `o` | `r` |
|---|---|---|---|---|---|---|---|---|
| `PLAN_PLACEMENT.md`'s smoke run, six runs and the bridge's DeepInfra half | 2026-11-07 and 08 | 555 | — | — | — | — | — | — |
| `PLAN_WHOLE.md`'s smoke run and six runs | 2026-11-09 and 10 | 244 | — | 175 | — | — | — | — |
| `PLAN_HALVES.md`'s four sessions | 2026-11-10 and 11 | 302 | — | — | 302 | 301 | 302 | — |
| `PLAN_CAUSE.md`'s four sessions | 2026-11-25 and 26 | 302 | 302 | — | 302 | — | — | 302 |
| this plan's smoke run and six runs | 2026-11-28 | 273 | 64 | — | — | — | — | — |

- **The texts.** `v` is v2b's paragraph: every first call of v1b and v1c,
  v1n's away from its impasses, the bridge's, and arm `v`. `i` adds the impasse
  notice. `d` is `PLAN_WHOLE.md`'s T1, and `e` the empty base. `h`, `o` and `r`
  are the sessions' other arms.
- **A draw's kind** is whole or not whole, for a draft of the right queue, as
  Stage C classes a first call. 1,597 of `v`'s draws have one.
- **A text's width** is read over its prompts with two right-queue draws or
  more, each prompt weighed alike.
  - *p* is the mean of their shares whole.
  - *Agreement* is the mean share of a prompt's pairs of draws that drew the
    same kind, and *chance* the agreement a coin at *p* would give.
  - κ is the agreement above chance, over what chance leaves: the share of one
    draw's spread that lies between tickets.

| text | window | prompts | draws | *p* | agreement | chance | κ | one kind every time | if a coin |
|---|---|---|---|---|---|---|---|---|---|
| `v` | early | 196 | 895 | 0.3782 | 0.7351 | 0.5297 | 0.4368 | 104 | 52.6 |
| `v` | late | 155 | 509 | 0.3320 | 0.7062 | 0.5564 | 0.3378 | 90 | 58.5 |
| `v` | both | 225 | 1,466 | 0.3429 | 0.7523 | 0.5494 | 0.4504 | 109 | 46.1 |
| `i` | late | 119 | 326 | 0.7650 | 0.7877 | 0.6404 | 0.4095 | 86 | 65.3 |
| `d` | early | 39 | 100 | 0.5043 | 0.6752 | 0.5000 | 0.3504 | 25 | 14.9 |
| `h` | early | 120 | 268 | 0.3206 | 0.7361 | 0.5644 | 0.3942 | 84 | 64.1 |
| `e` | early | 125 | 277 | 0.7837 | 0.6592 | 0.6610 | −0.0053 | 80 | 79.5 |
| `e` | late | 131 | 292 | 0.7494 | 0.6555 | 0.6244 | 0.0828 | 82 | 78.3 |
| `e` | both | 136 | 585 | 0.7546 | 0.6652 | 0.6297 | 0.0961 | 54 | 44.1 |
| `o` | early | 125 | 278 | 0.6283 | 0.5904 | 0.5329 | 0.1231 | 70 | 62.9 |

- **`r` has no width to read.** It named the right queue in 15 of its 302
  draws, and only two prompts drew it twice.
- **Under `v`, over both windows, 81 of the 225 prompts were never whole and
  28 always.** The other 116 drew both kinds.
- **At the defaults' 40 prompts there is little to spread**: *p* is 0.0638 and
  κ 0.0576. At the other 185, *p* is 0.4032 and κ 0.4247.
- **The loops and the asks draw alike.** κ is 0.4230 over the 170 prompts the
  loops drew twice or more, and 0.3816 over the asks' 136.

**The two windows.** `PLAN_HALVES.md` and `PLAN_CAUSE.md` asked `v` and `e`
alone at the same tickets, a window apart.

| text | prompts | early, whole | late, whole | late less early, the mean by prompt | late above | late below | level |
|---|---|---|---|---|---|---|---|
| `v` | 135 | 104 of 278 | 97 of 292 | −0.0237 | 28 | 31 | 76 |
| `e` | 136 | 225 of 288 | 219 of 297 | −0.0353 | 29 | 37 | 70 |

- **The early window's loops drew what the early asks drew.** At the prompts
  `PLAN_HALVES.md` asked, `PLAN_PLACEMENT.md`'s and `PLAN_WHOLE.md`'s first
  calls under `v` were whole in 148 of 392, 0.3776. The asks' share at the same
  tickets, weighed in the loops' proportions as D4 weighs it, is 0.4098. 329 of
  the loops' 721 right-queue first calls were at prompts with no right-queue ask
  of `PLAN_HALVES.md`.
- **Prompt by prompt, the windows part both ways.** Of the 51 prompts of `v`
  with four right-queue draws or more in each window, 4 moved down by 2/5 or
  more and 3 up, and their mean moved −0.0128. At four to fourteen draws a
  window a coin moves that far often, so no single prompt is read here as
  having moved.

**Case 44, `H01`'s first ticket.** Its prompt under `v` was drawn 16 times, and
named `SECURITY_INCIDENT` every time.

| record | window | how it was asked | class |
|---|---|---|---|
| `PLAN_PLACEMENT.md`'s v1c r1 | early | an impasse | cut by one |
| its v1b r1 | early | an impasse | cut by one |
| its v1c r2 | early | a reported error | cut by one |
| its v1b r2 | early | a reported error | **whole** |
| its v1c r3 | early | an impasse | cut by one |
| its v1b r3 | early | a reported error | cut by one |
| its bridge | early | alone | cut by one |
| `PLAN_WHOLE.md`'s v1c r2 | early | a reported error | cut by one |
| its v1c r3 | early | an impasse | cut by one |
| `PLAN_HALVES.md`'s pass 1 | early | alone | cut by one |
| its pass 2 | early | alone | **whole** |
| `PLAN_CAUSE.md`'s pass 1 | late | alone | cut by one |
| its pass 2 | late | alone | cut by one |
| this plan's v1c r2 | late | an impasse | **whole** |
| its v1c r3 | late | an impasse | cut by one |
| its v1n r3 | late | a reported error | **whole** |

- **4 of 16 were whole**: 2 of 11 in the early window, and 2 of 5 in the late
  one. The other 12 were cut by one listed rule, and the 16 drew four rules.
- **Under `i` it was whole all three times**: at v1n r2's impasse, and in both
  of `PLAN_CAUSE.md`'s asks.
- **For a §0 that reads three runs an arm.** If every run sends this prompt
  once, at 1/4 a median of three gets `H01`'s region whole with probability
  5/32. Two arms' medians then part on this ticket alone with probability
  135/512, about a quarter.
- **Not every run sends it.** Of the 18 runs, 14 sent case 44 a first call: 11
  under `v`, 2 under T1 and 1 under `i`. In the other 4 the base decided it,
  and no report came.

**The queue and the rule.** Under `v`, two draws of one prompt named the same
queue in 0.9353 of their pairs, over 229 prompts, 198 of which named one queue
every time. They drew the same rule, the same queue over the same points, in
0.4670 of their pairs, over 225 prompts, 47 of which drew one rule every time.

**Read after the verdicts: the texts that hide the base give the ticket a
say, and those that call it empty do not.**
- **Hidden.** κ was 0.34 to 0.45 under `v`, `h`, `i` and T1. Each tells the
  model the base is not shown.
- **Empty.** Under `e` and `o`, which say the base is empty, κ was at most
  0.13: −0.0053 and 0.0828 under `e` in each window, and 0.1231 under `o`.
- **So under the empty base** whether a draft is whole is close to a coin at
  about three in four, whatever the ticket: 1 of `e`'s 136 prompts was never
  whole. Under the hidden base some tickets are cut every time, and others
  written whole.

### The expectation

Written in the module's docstring before the reading ran, and committed before
it, in `18ef60d` on `main`. It is not signed, and it is on no scoreboard.

| clause | reading | |
|---|---|---|
| E1, at the prompts both plans asked with a right-queue ask in each window, the mean of the late window's share whole less the early window's within 1/10 of zero, under `v` and under `e` | −0.0237 over 135 prompts under `v`, −0.0353 over 136 under `e` | **holds** |
| E2, the early window's loops' share whole under `v` at the prompts `PLAN_HALVES.md` asked within 3/20 of those asks' share at their tickets | 148 of 392, 0.3776, against 0.4098 | **holds** |
| E3, in each window, κ under `v` between 1/5 and 1/2 | 0.4368 over 196 prompts early, 0.3378 over 155 late | **holds** |
| E4, case 44's prompt under `v` with ten right-queue draws or more, and its share whole between 1/5 and 3/5 | 4 of 16 | **holds** |
| E5, under `v`, the agreement on the queue above the agreement on the kind | 0.9353 against 0.7523 | **holds** |

**All five hold, the bet among them (E3).**
- **The drafter expected κ near 0.37 in each window.** It came out 0.4368 in
  the early window and 0.3378 in the late one, on either side of it.
- **E4 holds by one draw.** Had one of the four whole draws been cut, 3 of 16
  would fall under its line.

### What it says

- **One prompt's draw is wide, and the ticket decides part of it.** Under `v`,
  between a third and nearly a half of one draw's spread in kind lies between
  tickets, and the rest is the draw. Two draws of one prompt drew the same kind
  three times in four, where a coin at the mean share would agree a little over
  half the time. They named the same queue more than nine times in ten, and drew
  the same rule fewer than half the time.
- **The draw did not move between the windows.** On the mean over prompts, `v`
  and `e` were drawn whole alone as often on 2026-11-25 and 26 as on 2026-11-10
  and 11, within 0.04. The early window's loops drew what the early asks drew, as D4
  found in the late window. So a loop's first call is a draw of an asked prompt
  in both windows, and every record's draws of one prompt can be read together.
- **`H01`'s first ticket is a coin weighted against the region.** Under `v` it
  was whole in 4 of 16 draws, in both windows. Three runs an arm that each send
  it once get its region whole in a median with probability 5/32, and two arms'
  medians part on it about one time in four. Under the impasse notice it was
  whole every time.
- **Under the empty base the draw is close to a coin.** It is the texts that
  hide the base that make some tickets cut every time.

### What it does not settle

1. **What the width does to a run's own figures.** A run's first calls are
   draws, so its share whole at its impasses can be redrawn prompt by prompt at
   the records' shares, its tickets held. Free on the records. What a base
   decides cannot be redrawn so: another draft changes which tickets escalate
   after it.
2. **Whether the width is the provider's.** Baidu's records sent `v`'s bytes
   under another request, and are left out here. Free on the records.
3. **Why the hidden base makes the cut a ticket's.** `FINDINGS_HALVES.md` read
   the hidden half as making the model read the impasse as a conflict between
   two listed rules, settled by a cut. Which tickets offer it such a conflict
   every time is not read here. The reasoning is kept whole. Free on the
   records.
4. **The review notice that says what the base decided, and a first-call text
   that gets a missing default written whole**, are still Stage C's sixth item.
   Calls.

---

## Files

```
results_impasse/sample.json        Stage A: the checks, the drafting reading (§0's figures 1
                                   to 8), the groups, the transcriber under every draw, the
                                   schedule, the channels, the streams, and both arms' texts,
                                   digests and fingerprints
results_impasse/loop_smoke.json    Stage B's smoke run: 30 cases under v1n
results_impasse/loop_{v1c,v1n}_r{1,2,3}.json
                                   Stage B's six runs: the header with the protocol, the pin,
                                   the coverage, the draws, the paragraph sent and the notice's
                                   text, the cases at which the notice was sent, every rule in
                                   birth order, the edge log, every case's row with its cause
                                   and its draw, every escalation whole with its list, what
                                   v1c's round left out and why, its calls, attempts, seconds
                                   and reasoning, and rung 2's metrics
results_impasse/score.json         Stage C: the six verdicts with their runs, and IM-g
results_impasse/lost.json          POST-RUN: what two of v1n's bases lost, and through what: every
                                   whole birth's lost points by way, pair and edge, each refused edge
                                   read at its first try, the rarest queue's tickets and gap run by
                                   run, and what stood at its tickets as they arrived under run 1's
                                   draws
results_impasse/notice.json        POST-RUN: the notice's first calls, prompt by prompt: every first
                                   call of the six runs with its prompt, kind and five codes, beside
                                   PLAN_CAUSE.md's asks of the same prompts, and the reported errors
                                   ticket by ticket and run by run
results_impasse/draws.json         POST-RUN: how wide one prompt's draw is: every draw of five
                                   plans' records under this plan's request, held to its prompt's
                                   bytes, with its class, kind, queue and rule; each text's width
                                   by window; the drift between the windows on the asks; the
                                   early loops beside the asks; case 44's draws; and, added after
                                   the first run, the counts behind the tables
```

What OpenRouter billed was read by generation id, and is kept outside git.
