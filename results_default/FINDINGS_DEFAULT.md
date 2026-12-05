# What the loop's first call writes at a missing default when it is told to write it whole — findings

Record opened on December 4, 2026, under [`PLAN_DEFAULT.md`](../PLAN_DEFAULT.md).
Sergi signed §0 on 2026-12-03, before any figure below existed, in a commit of
its own: `64abd05` on `main`.
- **The plan, its package, the signature, Stage A, the smoke run and the three
  sessions** reached `main` in #331, merged on 2026-12-04 at Sergi's word.
- **The scorer's correction, Stage C, this record, the banner that closes the
  plan and the indexes** reached it in #332, merged on 2026-12-04 by
  auto-merge, at Sergi's word.
- **The POST-RUN readings of whether the impasse notice moved by the draw or
  by the day, and of why the catch-all resists the notice's sentence** reached
  it in #334, merged by auto-merge on 2026-12-05 once CI was green, at Sergi's
  word.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

Every record names in its `_env` the commit it was written from. Five were
written on the branch of #331, and Stage C's on the branch of #332. Each rebase
merge gave those commits new hashes on `main`. Each pair has the same subject,
the same tree and the same `git patch-id --stable`, and the GitHub API names
#331 behind its ten `main` commits and #332 behind its four.

| record | written from | the same commit on `main` | code digest | `git_dirty`, `code_dirty` |
|---|---|---|---|---|
| `sample.json` | `d69b03e`, the signature, on the branch of #331 | `64abd05` | `ab8ac541f0b87ae6` | true, false |
| `ask_smoke.json` | `b867988`, Stage A's commit, on the branch of #331 | `61d505f` | `ab8ac541f0b87ae6` | true, false |
| `ask_pass1.json` | `d8b3efd`, the smoke run's commit, on the branch of #331 | `f84802b` | `ab8ac541f0b87ae6` | true, false |
| `ask_pass2.json` | `069c535`, pass 1's commit, on the branch of #331 | `d02e1b5` | `ab8ac541f0b87ae6` | true, false |
| `ask_defaults.json` | `b31b8f4`, pass 2's commit, on the branch of #331 | `367c8c8` | `ab8ac541f0b87ae6` | true, false |
| `score.json` | `7f7d6a1`, the scorer's correction, on the branch of #332 | `9c71947` | `d4b56a79f002a8e9` | true, false |

**`code_dirty` is false in every record.** The five records of #331 carry one
code digest: no file of the code changed between the package's commit, `5c6826c`
on `main`, and `f708a39`. Stage C carries another, and the two differ by one
change, `7f7d6a1`, to `default/score.py` alone (*Stage C*, below). `main`
computes Stage C's digest at that change's pair, `9c71947`, and still at the
merge of #332, `bbadd0d`: no other commit of #332 changed a file the digest
reads.

**`git_dirty` is true in every record, for files that are not the
repository's.** Empty placeholder files sat untracked in the repository's root
throughout, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as in
`PLAN_DECIDED.md`'s records. No module reads them, and no commit staged one.

**[NOTE 2026-12-05] And two POST-RUN records.** [`day.json`](day.json) is the
POST-RUN reading of whether the impasse notice moved between the periods by the
draw or by the day, and [`catchall.json`](catchall.json) the reading of why the
catch-all resists the notice's sentence. Stage C left both free.
- **`day.json` was written from `1cd4d4b`**, on the branch of #334, which is
  `651acd6` on `main`: the commit that carries the reading and its expectation.
  Its code digest is `115661ca1029c29b`, because `default/day.py` was added
  after Stage C. `main` computes it at `651acd6`.
- **`catchall.json` was written from `e112d71`**, on the same branch, which is
  `8691986` on `main`: the commit that carries that reading and its
  expectation. Its code digest is `2a89d709ab12e7a5`, because
  `default/catchall.py` was added after the first. `main` computes it at
  `8691986`, and still at the merge of #334.
- **Each `_env` says `git_dirty`**, for the same files, and `code_dirty` is
  false. The modules Stage C ran did not change.
- **On #334's branch the seven commits were `1cd4d4b`, `9e7a314`, `e112d71`,
  `826f2c2`, `f4bf76e`, `8e2256a` and `53d35ad`**, and on `main` they are
  `651acd6`, `766910b`, `8691986`, `00bea22`, `2753441`, `a546065` and
  `a978045`. Each pair has the same subject, the same tree and the same
  `git patch-id --stable`, and the GitHub API names #334 behind the seven
  `main` commits.

**This record owns every figure in it.**

**All three stages ran between 2026-12-03 and 2026-12-04. `DF-b`, `DF-c` and
`DF-f` hold, `DF-c` thinly. `DF-a`, `DF-d` and `DF-e` are refuted, `DF-a` and
`DF-e` thinly. `DF-g` is reported.** All 1,536 asks of the three sessions came
back valid, from the pinned provider.

- **Told at the impasse to write a missing rule that holds others whole, and
  why, the first call gives back a little more than half the defaults' gap**
  (`DF-c` holds, thin). At the 28 tickets of `T_D`, over both passes and the
  defaults' session, the notice's sentence wrote the governing region whole,
  with the right queue, in 81 of 168 answers. The impasse notice wrote it in 37
  of 168, and the empty base in 109 of 168 (`DF-b` holds): their midpoint is 73.
- **It gave back more than half at `H08`'s and `H28`'s tickets, and not at the
  catch-all's** (`DF-e` refuted, thin). At `H29`'s twelve tickets it wrote the
  region whole in 25 of 72 answers, against the impasse notice's 10 and the
  empty base's 45. At `H08`'s it wrote 32 of 54, and at `H28`'s 24 of 42.
- **Told the same as knowledge in the system prompt, the first call wrote the
  defaults no more often** (`DF-d` refuted): 28 of 168, below the impasse
  notice's 37. It named another queue more often, 34 of 168 against 25. Its
  reasoning repeated the sentence's words in 9 of its 384 answers; the notice's
  sentence came back in 139 of 384.
- **Neither sentence cost the region at the other 108 tickets** (`DF-f` holds),
  **and the notice's sentence raised it**: 183 of 216 answers whole, against the
  impasse notice's 145 and the system prompt's sentence's 149.
- **The instrument moved** (`DF-a` refuted, thin). Asked again, the impasse
  notice wrote the region less often than in `PLAN_CAUSE.md`'s period, ticket by
  ticket: a mean difference of −0.1032, with an error of 0.0335, over 126
  tickets. Pass 1 alone lies inside the band. The empty base did not move: 195 of
  272 answers whole over both passes, against that plan's 200 of 272.

---

## Stage A — the checks, the design and the references

**What was run.** `PYTHONHASHSEED=0 python3 -m default.sample`, on
2026-12-03, from `d69b03e`, the signature, on the branch of #331. It wrote its
record at 15:26.
- **`DF-g1` to `DF-g3` passed, with the suite green, and `DF-g4` read the plan
  signed.**
- **The design:** 136 tickets and `T_D`'s 28, and 992 asks with their digests,
  in four sessions: the smoke run's 8 asks, each pass's 544 and the defaults'
  session's 448.
- **§0's five figures came back as declared.** Stage A recomputed them and
  wrote them, and none failed to come back.
- **The record** is [`sample.json`](sample.json). It keeps each ticket's
  governing rule, its queue and its group; `PLAN_CAUSE.md`'s `i` and `e` at the
  136 tickets, classed; `DF-a`'s comparator; `PLAN_HALVES.md`'s `e` at `T_D`,
  classed; and the causes the 36 reasoning loop runs met at each ticket.

> **PROVENANCE, STAGE A: REPORTED, NOT ADJUDICATED.** Its references were
> recomputed after the signature. §0's figures 1 to 5 had been seen while
> drafting, as §0 says. Zero API calls.

---

## Stage B — the asks

**What was run.** `default/ask.py`, the loop's own first call, under level 3's
manual, with reasoning on and pinned to DeepInfra's fp8 endpoint (§2.6). Its
asker is `PLAN_FIRST_MATCH.md`'s, as `PLAN_CAUSE.md` and `PLAN_DECIDED.md` called
it, with `placement/`'s pin.
- **The smoke run** asked two tickets an arm, 8 asks, outside `T_D`, on
  2026-12-03 from 15:37 to 15:42. The agent launched it detached from its
  harness. Its check passed: every answer was valid, and every attempt was served
  by DeepInfra, reasoned and ended `stop`.
- **The two passes and the defaults' session** were launched by the agent, as
  Sergi chose under §2.5, through a supervisor detached from the agent's
  harness, at 15:49:25.
  - **What it did.** It ran them one at a time and committed each record
    alone, through the pre-commit hook. Then it pushed the record to #331.
  - **What it never did.** It never passed the overwrite flag, never skipped
    the hook, and never merged.
- **No session stopped.** Each ran in one launch, and none was resumed.

| session | asks | first answer kept | last answer kept | valid | failed | retried |
|---|---|---|---|---|---|---|
| smoke run | 8 | 2026-12-03 15:37:08 | 2026-12-03 15:42:19 | 8 | 0 | 0 |
| pass 1 | 544 | 2026-12-03 15:55:06 | 2026-12-03 23:21:09 | 544 | 0 | 0 |
| pass 2 | 544 | 2026-12-03 23:37:18 | 2026-12-04 06:11:08 | 544 | 0 | 0 |
| the defaults' session | 448 | 2026-12-04 06:20:54 | 2026-12-04 10:50:11 | 448 | 0 | 0 |

**Every attempt of the four sessions was served by DeepInfra and ended `stop`.**
None was refused for the rate, so none was waited out, and every ask is one
attempt.

| session | median prompt tokens | median completion tokens | median reasoning tokens | median seconds | mean seconds | billed, by generation id |
|---|---|---|---|---|---|---|
| smoke run | 1,830.5 | 4,955 | 4,789.5 | 41.7 | 46.2 | $0.0080 |
| pass 1 | 1,831 | 4,796.5 | 4,652 | 43.3 | 49.3 | $0.5238 |
| pass 2 | 1,831 | 4,705.5 | 4,560.5 | 36.7 | 43.5 | $0.5176 |
| the defaults' session | 1,830.5 | 4,440.5 | 4,295.5 | 32.2 | 36.3 | $0.4136 |

**The bill was $1.4630 in all**, the smoke run's $0.0080 included, for 1,544
attempts, every one billed. It is read by generation id, with the key in the
environment, and kept outside git.
- **§1 expected about a dollar and a half.** The 1,536 asks after the smoke run
  cost $1.4550.
- **The effective price** is the bill over the prompt tokens plus twice the
  completion tokens. A million such tokens cost $0.0853 in the smoke run,
  $0.0804 in pass 1, $0.0800 in pass 2 and $0.0796 in the defaults' session.
- **The time.** The asks took 18 hours 29 minutes, summed from each session's
  first kept answer to its last: pass 1, 7 hours 26 minutes; pass 2, 6 hours 34
  minutes; the defaults' session, 4 hours 29 minutes. §1 expected a day to a day
  and a half. The smoke run's pace had said 19.7 hours, on eight asks.

**What was seen before Stage C, declared here.** The asker's console line printed
counts and hours, and no answer: no console log of the four sessions holds a
queue's name. While the sessions ran, scheduled checks read the partial files'
line counts and the supervisor's log, and nothing of an answer. One thing about
an answer was seen before the verdicts: Stage C's first launch stopped on a
traceback that named the operator `gt` (*Stage C*, below).

---

## Stage C — the six adjudications

**What was run.** `PYTHONHASHSEED=0 python3 -m default.score`, on 2026-12-04.
It ran from `7f7d6a1`, one commit on `main`'s `f708a39`, after #331 had merged,
and wrote its record at 11:53. Its commit is `5e164a1`, on the branch of #332.
On `main` the two are `9c71947` and `79c07c2`, each pair with the same subject,
tree and `git patch-id --stable`.
- **Its dry run ran first.** In both, `DF-g1` to `DF-g4` passed again, with the
  suite green.
- **The record** is [`score.json`](score.json).

**The first launch stopped before it wrote or printed a row, and the scorer was
corrected before any verdict existed.**
- **What stopped it.** A valid answer named a condition with the operator `gt`,
  which `harness.dsl.OPS` refuses. `placement/oncall.py`'s `draft_ext` declares
  an extension of None for *"one the DSL refuses"*, and `placement/cost.py`'s
  `draft_class` classes such a draft *no rule*. But an operator outside `OPS`
  raises `AssertionError` in `rung2/engine2.py`'s `condition_mask` before
  `draft_ext`'s `except` sees it. No closed record held one.
- **The correction**, `7f7d6a1`, committed alone, at Sergi's word: `default/score.py`'s
  `refused_by_the_dsl` checks the operators first, and classes such a draft
  *no rule*, as those two functions declare and as §0's classes say. The answer
  stays valid. Neither closed package was edited, and a test pins the guard.
- **What it moved.** Two valid answers named such an operator, both `e`'s: one
  at `T_D` and one at `T_O`. Each counts against `A_e`.
- **What was seen.** The traceback named the operator, and no arm, ticket,
  queue or class.

**Every statistic is a ratio of integer counts, or a difference or a minimum of
such ratios, compared with its line exactly.** The record keeps each as a
fraction beside its float. The standard errors are clustered by ticket, and
only mark *thin*.

**No answer was invalid as §0 reads it**, so no row lost its value to invalid
answers. `DF-c`, `DF-d` and `DF-e` had their value: the gap `A_e − A_i` was 3/7
at `T_D` and 35/72 at `H29`'s tickets, both above a tenth.

| row | statistic | line | reading | read | verdict |
|---|---|---|---|---|---|
| DF-a | the mean, over the tickets where `i` named the right queue both today and in `PLAN_CAUSE.md`'s two passes, of today's `W` less that plan's | from −1/10 to 1/10 | **−0.1032**, −13/126 (se 0.0335) | 126 tickets, both passes | **refuted, thin** |
| DF-b | `A_eᴰ − A_iᴰ` | ≥ 1/5 | **0.4286**, 3/7, from **0.6488** and **0.2202** (se 0.0424) | `T_D`'s 28 tickets, both passes and the defaults' session; 168 answers an arm | **holds** |
| DF-c | `A_nᴰ − (A_iᴰ + A_eᴰ)/2` | ≥ 0 | **0.0476**, 1/21, from **0.4821** against a midpoint of 0.4345 (se 0.0446) | the same | **holds, thin** |
| DF-d | `A_sᴰ − (A_iᴰ + A_eᴰ)/2` | ≥ 0 | **−0.2679**, −15/56, from **0.1667** (se 0.0416) | the same | **refuted** |
| DF-e | `A_nᴴ²⁹ − (A_iᴴ²⁹ + A_eᴴ²⁹)/2` | ≥ 0 | **−0.0347**, −5/144, from **0.3472** against a midpoint of 0.3819 (se 0.0660) | `H29`'s 12 tickets, both passes and the defaults' session; 72 answers an arm | **refuted, thin** |
| DF-f | `min(A_nᴼ, A_sᴼ) − A_iᴼ` | ≥ −1/10 | **0.0185**, 1/54, attained by `s`: **0.6898** against **0.6713** (se 0.0372) | `T_O`'s 108 tickets, both passes; 216 answers an arm | **holds** |

`DF-g` is reported, and everything below that is not in the table is its.

**Three verdicts are thin.**
- **`DF-a`** lies 0.0032 beyond the band's lower edge, against an error of
  0.0335, and pass 1 alone lies inside the band.
- **`DF-c`** lies 0.0476 above its line, just beyond its error of 0.0446, and
  pass 2 alone falls on the other side.
- **`DF-e`** lies 0.0347 below its line, within its error of 0.0660, and pass 1
  alone falls on the other side.

| row | pass 1 alone | pass 2 alone | the defaults' session alone | every session | standard error |
|---|---|---|---|---|---|
| `DF-a` | −0.0833 (−1/12) | −0.1150 (−13/113) | — | −0.1032 (−13/126) | 0.0335 |
| `DF-b` | 0.3571 (5/14) | 0.5000 (1/2) | 0.4286 (3/7) | 0.4286 (3/7) | 0.0424 |
| `DF-c` | 0.1786 (5/28) | −0.1429 (−1/7) | 0.0625 (1/16) | 0.0476 (1/21) | 0.0446 |
| `DF-d` | −0.2500 (−1/4) | −0.2857 (−2/7) | −0.2679 (−15/56) | −0.2679 (−15/56) | 0.0416 |
| `DF-e` | 0.2500 (1/4) | −0.2083 (−5/24) | −0.0625 (−1/16) | −0.0347 (−5/144) | 0.0660 |
| `DF-f` | 0.0926 (5/54) | −0.0556 (−1/18) | — | 0.0185 (1/54) | 0.0372 |

**No default left out puts `DF-b`, `DF-c` or `DF-d` on the other side:**

| row | without `H08`'s tickets | without `H28`'s | without `H29`'s |
|---|---|---|---|
| `DF-b` | 0.4737 (9/19) | 0.4206 (53/126) | 0.3854 (37/96) |
| `DF-c` | 0.0175 (1/57) | 0.0278 (1/36) | 0.1094 (7/64) |
| `DF-d` | −0.3333 (−1/3) | −0.2262 (−19/84) | −0.2448 (−47/192) |

**No ticket of `H29`'s left out puts `DF-e` on the other side.** Left out in
turn, the twelve give from −0.0682 (64) to −0.0076 (91, and 162).

**The drafter expected `DF-a`, `DF-b`, `DF-c`, `DF-e` and `DF-f` to hold, and
`DF-d` to be refuted.** It trusted `DF-b` most, then `DF-f`, `DF-a`, `DF-c`,
`DF-e` and `DF-d`'s refutation, and its bet was `DF-c`.
- **Four of the six came out as expected**, the bet included, thinly.
- **`DF-a`, which it expected to hold, is refuted, thinly.** Same text, same
  request, same provider: the impasse notice wrote the region less often eight
  days later.
- **`DF-e`, which it expected to hold, is refuted, thinly.** The catch-all is
  where the sentence gave back least.

That is a fact about this plan, and the scoreboard counts it.

### The four arms

**At `T_D`**, both passes and the defaults' session, 168 answers an arm:

| arm | wrong queue | no rule | right-queue answers, `R` | whole | cut by one listed rule | cut by two | other | `Q` | `W` | `A` |
|---|---|---|---|---|---|---|---|---|---|---|
| `i`, the impasse notice | 25 | 0 | 143 | 37 | 3 | 0 | 103 | 0.8512 | 0.2587 | 0.2202 |
| `e`, the empty base | 4 | 1 | 163 | 109 | 12 | 0 | 42 | 0.9762 | 0.6687 | 0.6488 |
| `n`, the notice's sentence | 21 | 0 | 147 | 81 | 4 | 0 | 62 | 0.8750 | 0.5510 | 0.4821 |
| `s`, the system prompt's sentence | 34 | 0 | 134 | 28 | 2 | 0 | 104 | 0.7976 | 0.2090 | 0.1667 |

**At `T_O`**, both passes, 216 answers an arm:

| arm | wrong queue | no rule | `R` | whole | cut by one | cut by two | other | `Q` | `W` | `A` |
|---|---|---|---|---|---|---|---|---|---|---|
| `i` | 24 | 0 | 192 | 145 | 9 | 0 | 38 | 0.8889 | 0.7552 | 0.6713 |
| `e` | 2 | 1 | 213 | 158 | 34 | 0 | 21 | 0.9907 | 0.7418 | 0.7315 |
| `n` | 12 | 0 | 204 | 183 | 3 | 0 | 18 | 0.9444 | 0.8971 | 0.8472 |
| `s` | 28 | 0 | 188 | 149 | 10 | 0 | 29 | 0.8704 | 0.7926 | 0.6898 |

- **`Q` counts every valid answer whose action is the governing rule's queue**,
  whatever its conditions, so `e`'s answer classed *no rule* at each surface
  counts in its `Q`.
- **At `T_D` the system prompt's sentence lost the queue** more often than any
  arm: 34 wrong-queue answers, against `i`'s 25.

### By default, and by the governing rule's group

**Whole answers, with the right queue, over all the answers at each default's
tickets**, both passes and the defaults' session:

| default | tickets | `i` | `e` | `n` | `s` |
|---|---|---|---|---|---|
| `H08`, severity 1 to `T2_TECHNICAL` | 9 | 17 of 54 | 35 of 54 | 32 of 54 | 19 of 54 |
| `H28`, business and enterprise to `T1_GENERAL` | 7 | 10 of 42 | 29 of 42 | 24 of 42 | 3 of 42 |
| `H29`, every ticket to `T1_GENERAL` | 12 | 10 of 72 | 45 of 72 | 25 of 72 | 6 of 72 |

- **`DF-c`'s statistic by default:** 0.1111 (1/9) at `H08`'s tickets, 0.1071
  (3/28) at `H28`'s, and −0.0347 (−5/144) at `H29`'s, which is `DF-e`.
- **`DF-d`'s:** −0.1296 (−7/54), −0.3929 (−11/28) and −0.2986 (−43/144). So
  `DF-e`'s statistic for `s` is −0.2986, with an error of 0.0452.
- **`n` against `s` at `T_D`:** `A_nᴰ − A_sᴰ` is 0.3155 (53/168), with an error
  of 0.0480.

**By the governing rule's group**, both passes, at every ticket of `T`:

| group | tickets | `i` | `e` | `n` | `s` |
|---|---|---|---|---|---|
| none, no rule of another queue inside | 69 | 107 of 138 | 114 of 138 | 132 of 138 | 114 of 138 |
| few, one to three | 39 | 38 of 78 | 44 of 78 | 51 of 78 | 35 of 78 |
| many, the defaults | 28 | 13 of 56 | 37 of 56 | 26 of 56 | 10 of 56 |

**By session at `T_D`:**

| session | `i` | `e` | `n` | `s` |
|---|---|---|---|---|
| pass 1 | 8 of 28 | 18 of 28 | 18 of 28 | 6 of 28 |
| pass 2 | 5 of 28 | 19 of 28 | 8 of 28 | 4 of 28 |
| the defaults' session | 24 of 112 | 72 of 112 | 55 of 112 | 18 of 112 |

### What a narrowed default is, and what the codes read

**Where an arm did not write a default whole, it wrote a particular case of it.**
Of the right-queue answers at `T_D` not classed *whole*, every arm's drafts lay
inside the governing rule's region and held no rule of another queue, as
`cause/narrow.py` reads them:

| arm | not whole | inside, holding none | inside, holding some | not inside |
|---|---|---|---|---|
| `i` | 106 | 102 | 3 | 1 |
| `e` | 54 | 51 | 3 | 0 |
| `n` | 66 | 64 | 1 | 1 |
| `s` | 106 | 106 | 0 | 0 |

**Whole answers at `T_D` whose extension is not the governing region itself**:
9 of `n`'s 81, of which two write `H29`'s region at `H28`'s tickets, one `H27`'s
at a ticket of `H08`'s, and six no listed rule's region; 3 of `i`'s 37, one of
them `H29`'s; 1 of `e`'s 109; and 1 of `s`'s 28. So `n`'s whole answers are
mostly the region itself, and its rise is not wider drafts.

**`cause/narrow.py`'s codes**, frozen, over the right-queue answers at `T_D`:

| arm | whole answers | carrying `CONTAINER` | carrying `INSIDE` | *other* answers | carrying `INSIDE` |
|---|---|---|---|---|---|
| `i` | 37 | 16 | 6 | 103 | 61 |
| `e` | 109 | 31 | 15 | 42 | 35 |
| `n` | 81 | 47 | 17 | 62 | 39 |
| `s` | 28 | 19 | 6 | 104 | 77 |

**Read beside the sentences' own words**, as §0 said. `n`'s reasoning repeats
*"siguen en pie"* in 139 of its 384 valid answers, and `s`'s repeats *"sigue
ganando la contenida"* in 9 of 384. No other arm's reasoning carries either
phrase. `CONTAINER` reads a sentence that places the other rules inside the
draft, which `n`'s sentence says, so part of its count under `n` is the sentence
echoed.

### What the answers declare

- **Answers declaring `beats` or `loses_to`:** `i` 149 of 384, `e` 71, `n` 186
  and `s` 149. Every one cites the manual's identifiers.
- **Whole answers that declare a side against a rule the default crosses:** at
  `H08`'s tickets, `n` 15 of 32, `i` 6 of 17, `e` 3 of 35 and `s` 6 of 19; at
  `H28`'s, `n` 11 of 24, `i` 5 of 10, `e` 3 of 29 and `s` 1 of 3. The notice's
  sentence says *"sin declarar nada"* of the rules inside the missing rule, and
  its whole drafts declared against the rules that cross it more often than any
  other arm's.

### Where the loops met an impasse

At the 19 tickets of `T_D` that a reasoning loop met at an impasse, `DF-b`'s
statistic is 0.5263 (10/19), `DF-c`'s 0.0614 (7/114) and `DF-d`'s −0.2982
(−17/57). At the 16 that a DeepInfra loop met, they are 0.5208 (25/48), 0.0938
(3/32) and −0.2917 (−7/24). Both sets give the signed verdicts' sides.

### Beside the closed plans

- **`i`, over both passes at the 136 tickets:** 158 of 272 answers whole today,
  against `PLAN_CAUSE.md`'s 189 of 272. That is `DF-a`'s drift, pooled.
- **`e`, the same way:** 195 of 272 today, against that plan's 200 of 272.
- **`e` at `T_D`, both passes:** 37 of 56 today, against `PLAN_HALVES.md`'s 34 of
  56.

### Agreement between the passes

- **A prompt's two answers in the passes shared a class** at 77 of 136 prompts
  under `i`, 80 under `e`, 97 under `n` and 87 under `s`.
- **At `T_D`, a prompt's six answers all shared one class** at 5 of 28 prompts
  under `i`, 2 under `e`, 2 under `n` and 5 under `s`. The modal class held 115
  of `i`'s 168 answers there, 111 of `e`'s, 106 of `n`'s and 117 of `s`'s.

### What the verdicts say

- **Told at the impasse to write a missing rule that holds others whole, with the
  reason, the first call writes the default about twice as often**, and a little
  past half the way to the empty base. It does so where the default crosses
  other rules, `H08` and `H28`, and not at the catch-all, which holds every other
  rule and crosses none.
- **The same knowledge in the system prompt does not reach the impasse.** Its
  words came back in 9 reasonings of 384, it wrote the defaults no more often
  than the notice alone, and it lost the queue more often. A text that stands far
  from the decision and asks nothing is not read as being about this ticket.
- **The notice's sentence also raised the region where the governing rule holds
  few rules of another queue or none**: 183 of 216 whole at `T_O`, against 145.
  Its whole drafts there are mostly the region itself.
- **Where it still narrows, it writes a particular case of the default**, as the
  impasse notice did in `PLAN_CAUSE.md`'s reading C.
- **The impasse notice moved between the two periods, and the empty base did
  not.** Every other row reads this period's arms, as §0 said, and `DF-a`'s gap
  stands beside each.
- **So a loop that sends the notice's sentence at its impasses has reason to
  expect more defaults written whole, and not the catch-all.** That loop is the
  next question (§2.8 of the plan).

### What Stage C does not settle

1. **Why the catch-all resists.** `H29` holds every other rule and needs no side.
   The notice's sentence wrote it whole in 25 of 72 answers. The notes and the
   reasoning are recorded whole. Free on the records.

   **[NOTE 2026-12-05] Read POST-RUN: in part by what its class counts, mostly by
   the slices.** Rules of the catch-all's own queue decide 2,350 of its part's
   5,220 points above it, a share no other default's part holds. The sentences
   wrote what the catch-all decides itself, the pro tier at the severities from
   3, where the other arms seldom did, and left `H28`'s tiers to `H28`. Counted
   whole, those answers bring `n` within one answer of `DF-e`'s midpoint on the
   held-out answers. Most of what `n` did not write whole there is its ticket's
   combination, as under the notice alone. *Why the catch-all resists the
   notice's sentence*, below.
2. **Why the system prompt's sentence lost the queue.** At `T_D` it named another
   queue in 34 of 168 answers, against the impasse notice's 25. Free on the
   records.
3. **Why the notice's sentence raised the region at the tickets of the few and of
   none**, where its condition, a missing rule that holds others, is true for
   the few and false for none. Free on the records.

   **[NOTE 2026-12-05] The draw-or-day reading bears on it.** Between the periods
   the impasse notice fell at the tickets of the few and of none, and not at the
   defaults'. In December the sentence stood above it at `T_O` by about what it
   had lost there. `n` was asked in December alone, so the records cannot say
   whether it fell too. *Draw or day*, below.
4. **Whether the notice's sentence works by its instruction or by where it
   stands.** `n` and `s` differ in both, as §2.1 said. Calls.
5. **What a loop that sends the notice's sentence compiles.** Whether a whole
   default is born, what its round asks of the rules it crosses, and whether the
   base decides more of the function. Calls.
6. **Why the impasse notice moved between the periods.** `PLAN_CAUSE.md`'s and
   this plan's answers are draws of the same prompts under the same request.
   Pooled with the loops' first calls that sent the same bytes, as
   `impasse/draws.py` pooled them, they can say whether the move is the draw's
   or the day's. Free on the records.

   **[NOTE 2026-12-05] Read POST-RUN: the day's.** Dealt again within each
   prompt, the late window's draws of the notice and December's part as far as
   the records part them in 15 deals of 10,000. The empty base, asked beside it
   on the same days, did not move, and neither window moved inside itself. The
   notice moved in the region and not in the queue, at the tickets of the few
   and of none and not at the defaults'. *Draw or day*, below.

---

## Draw or day — POST-RUN

**Asked for by Sergi on 2026-12-05, after he was told what the project leaves
open.** *What Stage C does not settle*, above, names why the impasse notice moved
between the periods, its sixth item. This reading answers it on the records
alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m default.day`, on 2026-12-05, on
the branch of #334.
- **The expectation came first.** `651acd6` on `main` carries `default/day.py`
  and its six clauses, written and committed before the reading ran.
- **It ran from `1cd4d4b`**, `651acd6` on `main`, and printed the verdicts
  below. Its record was committed alone, as `766910b` on `main`, and this
  section reads it.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `115661ca1029c29b`.
- **The record is [`day.json`](day.json).** Its seven gates passed:
  - every draw's messages are its text's for its ticket, byte for byte, in
    every record that sent them, and v1n sent the notice and v1r the decision
    where their protocols say, and nowhere else;
  - every record kept this plan's request, the bridge's DeepInfra half too;
  - no answer was served by another provider, and every loop draw is its
    escalation's first call;
  - every record's classes are its Stage C's, or those `placement/cost.py`
    recorded for `PLAN_PLACEMENT.md`'s loops;
  - every record was asked inside its window;
  - every test's null, dealt twice at 500 deals, gives the same count;
  - on their own selections, the move under `i` is `DF-a`'s value, and under
    `v`, with `PLAN_DECIDED.md`'s passes, `DE-a`'s.
- **Left out**, as `impasse/draws.py` leaves them: three answers kept after a
  retry for a failed parse, which are not draws of their prompt's bytes. Two
  are `PLAN_DECIDED.md`'s asks and one a loop's first call of
  `PLAN_PLACEMENT.md`, all under `v`.

### Y. Whether the notice moved by the draw or by the day

**What it reads.** A draw is one answer to one prompt, a text and a ticket,
under this plan's request: one model at temperature 0, reasoning at high effort,
16,000 tokens, and DeepInfra's fp8 endpoint with no fallback. A loop's draw is
an escalation's first call.
Eight plans' records hold such draws, in four windows, dated in UTC:

| window | dates | records |
|---|---|---|
| early | 2026-11-07 to 11-11 | `PLAN_PLACEMENT.md`'s loops and bridge, `PLAN_WHOLE.md`'s loops, `PLAN_HALVES.md`'s sessions |
| late | 2026-11-25 to 11-28 | `PLAN_CAUSE.md`'s sessions, `PLAN_IMPASSE.md`'s loops |
| turn | 2026-11-30 to 12-02 | `PLAN_DECIDED.md`'s sessions, `PLAN_REPORTED.md`'s loops |
| December | 2026-12-03 and 04 | this plan's sessions |

- **The texts.** `i` is v2b's paragraph and the impasse notice, `e` the empty
  base, and `v` v2b's paragraph alone. `n` and `s` were asked in December
  alone, so they are read only inside it.
- **A draw's kind** is whole or not whole, for a draft of the right queue that
  names a valid rule, and none otherwise. A share of kinds is `DF-a`'s `W`.
- **The move** from one side of a text's draws to another, two windows or two
  sources inside one, is the mean over the prompts drawn on both sides of the
  second side's share less the first's, each prompt weighed alike, as `DF-a`
  weighs its tickets.
- **Its null** keeps every draw on its prompt and deals the prompt's labels
  between the sides again, as many to each side as it drew: 10,000 deals a
  test, seeded from a string. **p** counts the records' own deal and every deal
  whose move lies as far from zero, either way, over 10,001.

The draws read, by text and window:

| text | early | late | turn | December |
|---|---|---|---|---|
| `i` | — | 366 | — | 386 |
| `e` | 302 | 302 | — | 386 |
| `v` | 1,101 | 575 | 529 | — |
| `n`, `s` | — | — | — | 386 each |

**The six clauses.** Each side's count is its draws whole, of those with a kind;
Y6's is its draws that name the governing rule's queue, of every draw.

| clause | the test | prompts | first side | second side | the move | deals of 10,000 as far | p |
|---|---|---|---|---|---|---|---|
| Y1 | `i`, late to December | 126 | 248 of 327 | 177 of 328 | **−0.0989**, −187/1890 | 15 | 0.0016 |
| Y2 | `e`, late to December | 136 | 219 of 297 | 269 of 378 | −0.0135, −11/816 | 7,074 | 0.7074 |
| Y3 | `i`, `PLAN_CAUSE.md`'s asks to `PLAN_IMPASSE.md`'s loops | 24 | 32 of 47 | 40 of 60 | −0.0694, −5/72 | 3,678 | 0.3679 |
| Y4 | `i`, this plan's pass 1 to its pass 2 | 109 | 74 of 109 | 72 of 109 | −0.0183, −2/109 | 8,661 | 0.8661 |
| Y5 | `v`, late to the turn | 147 | 165 of 475 | 195 of 479 | 0.0452, 31/686 | 1,094 | 0.1095 |
| Y6 | `i`, late to December, the queue | 136 | 336 of 363 | 337 of 386 | −0.0257, −7/272 | 1,859 | 0.1860 |

**Beside, the notice from late to December, on other selections:**

| selection | prompts | late | December | the move | deals as far | p |
|---|---|---|---|---|---|---|
| the asks alone | 126 | 212 of 271 | 177 of 328 | −0.1013, −383/3780 | 22 | 0.0023 |
| both passes, `DF-a`'s | 126 | 184 of 242 | 154 of 233 | −0.1032, −13/126 | 44 | 0.0045 |
| whole of every valid draw | 136 | 257 of 363 | 183 of 386 | −0.1157, −59/510 | 2 | 0.0003 |
| at `T_D`'s tickets, the group *many* | 27 | 16 of 67 | 34 of 139 | 0.0580, 47/810 | 4,433 | 0.4434 |
| at `T_O`'s | 99 | 232 of 260 | 143 of 189 | −0.1418, −421/2970 | 0 | 0.0001 |
| at the group *few* | 32 | 59 of 71 | 35 of 57 | −0.2208, −53/240 | 33 | 0.0034 |
| at the group *none* | 67 | 173 of 189 | 108 of 132 | −0.1040, −209/2010 | 67 | 0.0068 |

The group *many* is `T_D`'s tickets, read again under its own test's seed: 4,453
deals as far, p 0.4454.

**Beside, the other texts across the windows:**

| test | prompts | first side | second side | the move | deals as far | p |
|---|---|---|---|---|---|---|
| `e`, early to late | 136 | 225 of 288 | 219 of 297 | −0.0353, −3/85 | 3,283 | 0.3284 |
| `e`, early to December | 136 | 225 of 288 | 269 of 378 | −0.0488, −199/4080 | 1,686 | 0.1687 |
| `e`, late to December, whole of every valid draw | 136 | 219 of 302 | 269 of 386 | −0.0135, −11/816 | 7,118 | 0.7118 |
| `e`, late to December, the queue | 136 | 297 of 302 | 380 of 386 | 0.0061, 5/816 | 6,501 | 0.6501 |
| `v`, early to late | 188 | 318 of 843 | 184 of 540 | −0.0256 | 2,230 | 0.2231 |
| `v`, early to the turn | 162 | 297 of 783 | 205 of 495 | 0.0332 | 1,929 | 0.1930 |
| `v`, late to the turn, the queue | 149 | 476 of 491 | 480 of 492 | 0.0044, 13/2980 | 7,939 | 0.7939 |

**Beside, inside a window:**

| test | prompts | first side | second side | the move | deals as far | p |
|---|---|---|---|---|---|---|
| `i`, `PLAN_CAUSE.md`'s pass 1 to its pass 2 | 118 | 91 of 118 | 91 of 118 | 0 | 10,000 | 1 |
| `e`, the same | 131 | 94 of 131 | 104 of 131 | 0.0763, 10/131 | 1,763 | 0.1764 |
| `e`, this plan's pass 1 to its pass 2 | 130 | 91 of 130 | 102 of 130 | 0.0846, 11/130 | 1,447 | 0.1448 |
| `n`, the same | 117 | 106 of 117 | 90 of 117 | **−0.1368**, −16/117 | 7 | 0.0008 |
| `s`, the same | 107 | 76 of 107 | 69 of 107 | −0.0654, −7/107 | 2,484 | 0.2485 |
| `i`, this plan's passes to the defaults' session, at `T_D` | 27 | 12 of 47 | 24 of 95 | 0.0278, 1/36 | 7,638 | 0.7638 |
| `e`, the same | 28 | 37 of 53 | 72 of 110 | −0.0238, −1/42 | 7,819 | 0.7819 |
| `n`, the same | 27 | 26 of 47 | 52 of 97 | −0.0216, −7/324 | 7,936 | 0.7936 |
| `s`, the same | 25 | 10 of 46 | 17 of 80 | 0.0033, 1/300 | 9,696 | 0.9696 |

**The classes, by window**, at the prompts drawn in both:

| text | window | whole | cut by one | cut by two | other | wrong queue | no rule |
|---|---|---|---|---|---|---|---|
| `i` | late | 257 | 12 | 0 | 67 | 27 | 0 |
| `i` | December | 183 | 12 | 0 | 142 | 49 | 0 |
| `e` | late | 219 | 43 | 0 | 35 | 5 | 0 |
| `e` | December | 269 | 46 | 0 | 63 | 6 | 2 |
| `v` | late | 165 | 176 | 4 | 131 | 15 | 0 |
| `v` | turn | 195 | 133 | 0 | 152 | 12 | 0 |

These counts weigh each ticket as its window asked it, and the moves weigh each
prompt alike. `T_D`'s tickets, where the notice narrows most, carry 168 of
December's 386 draws of `i` and 74 of the late window's 366. So part of the
rise in *other* under `i` is December's defaults' session.

**The reasoning.** The median reasoning tokens of the attempt kept: `i` 4,157
late and 4,371 in December; `e` 2,786.5 early, 3,387 late and 3,605 in
December; `v` 4,881 early, 5,105 late and 5,021 in the turn; `n` 5,080.5 and
`s` 4,724.5. `e`'s reasoning ran longer in December than late, as `i`'s did,
and its share whole did not move.

### The expectation

| clause | what it says | the reading | verdict |
|---|---|---|---|
| Y1 | under `i`, from late to December, the move of the kind below zero, with p at most 1/20 | −0.0989, p 0.0016 | **holds** |
| Y2 | under `e`, from late to December, the p of the move of the kind above 1/20 | −0.0135, p 0.7074 | **holds** |
| Y3 | under `i`, from `PLAN_CAUSE.md`'s asks to `PLAN_IMPASSE.md`'s loops, the same | −0.0694, p 0.3679 | **holds** |
| Y4 | under `i`, from this plan's pass 1 to its pass 2, the same | −0.0183, p 0.8661 | **holds** |
| Y5 | under `v`, from late to the turn, the same | 0.0452, p 0.1095 | **holds** |
| Y6 | under `i`, from late to December, the p of the move of whether a draw names the governing rule's queue above 1/20 | −0.0257, p 0.1860 | **holds** |

**The drafter expected all six to hold, and all six did**, the bet, Y6,
included. It trusted Y2 most, and Y1 was the instrument: `DF-a` had read the
move on the passes alone. Six tests at 1/20 each, so one could have turned by
chance alone.

### What it says

- **The impasse notice moved by the day, not by the draw** (Y1 to Y5). Dealt
  again within each prompt, the late window's draws and December's part as far
  as the records part them in 15 deals of 10,000. The empty base, asked beside
  the notice on the same days, did not move. Neither window moved inside
  itself: not the late window from `PLAN_CAUSE.md`'s asks to `PLAN_IMPASSE.md`'s
  loops, nor December from this plan's first pass to its second. So the move
  lies between 2026-11-28 and 2026-12-03, and it moved the notice and not the
  empty base.
- **v2b's paragraph did not move across the turn** (Y5), so if what moved the
  notice reached it, it did so after 2026-12-02. No record of December sent it.
- **It moved the region, not the queue** (Y6, the bet). The notice named the
  governing rule's queue in December about as often as before. What fell is how
  often a right-queue draft held the region whole.
- **It moved where the governing rule holds few rules of another queue or none,
  and not at the defaults.** At `T_O`'s 99 prompts the notice's share whole fell
  by 0.1418, and no deal of 10,000 lay as far. At `T_D`'s 27 it rose by 0.0580,
  inside the deals. So the move lies at the tickets `DF-f` reads, and not at
  those `DF-b` to `DF-e` read.
- **The rows that set the arms beside each other in December stand on this
  period's arms**, as §0 said. But *What the verdicts say* finds the notice's
  sentence above the notice at `T_O`, and there the notice had fallen. In
  December the sentence's `W` at `T_O`, 0.8971, stood 0.1419 above the
  notice's, 0.7552. Per prompt, the notice had lost 0.1418 there since the late
  window. `n` was asked in December alone, so the records cannot say whether it
  fell too.
- **One side test inside a window moved: `n`'s, between this plan's two
  passes**, −0.1368 with 7 deals of 10,000 as far. `i`'s, `e`'s and `s`'s did
  not, and at `T_D` the passes together stand where the defaults' session does
  under every arm. It carries no expectation, like every side test, and it is
  one of 24.

### What it does not settle

- **What changed between 2026-11-28 and 2026-12-03.** The bytes, the request and
  the provider are one in both windows, as gates 1 to 3 hold them, so the
  records do not say.
- **Whether the move lasts, and whether it reached the other texts.** Only the
  empty base was asked on both sides of it; v2b's paragraph, `n` and `s` were
  not. A period that asks the notice beside them again would say. Calls.
- **Why `n`'s two passes parted.** Each pass holds one draw of each prompt,
  which cannot tell an odd pass from a move between the hours. Calls.
- **What the notice's lost whole drafts became at the few and at none**: a
  narrower draft, or another queue. The classes above weigh the tickets
  unevenly, and no stage reads them per prompt at `T_O`. Free on the records.

---

## Why the catch-all resists the notice's sentence — POST-RUN

**Asked for by Sergi on 2026-12-05, after he was told what the project leaves
open.** *What Stage C does not settle*, above, names why the catch-all resists,
its first item. This reading answers it on the records alone. It spends nothing.

**What was run.** `PYTHONHASHSEED=0 python3 -m default.catchall`, on
2026-12-05, on the branch of #334.
- **The expectation came first.** `8691986` on `main` carries
  `default/catchall.py`, its development counts and its five clauses, written
  and committed before the reading ran on the held-out answers.
- **It ran from `e112d71`**, `8691986` on `main`, and printed the verdicts
  below. Its record was committed alone, as `00bea22` on `main`, and this
  section reads it.
- **Its `_env` says `git_dirty`**, for the sandbox's empty placeholders in the
  repository's root, untracked. `code_dirty` is false, and the code digest is
  `2a89d709ab12e7a5`.
- **The record is [`catchall.json`](catchall.json).** Its five gates passed:
  - the three sessions are the design's, produced under the protocol, and every
    answer is valid;
  - recounted by arm, the classes are Stage C's;
  - `DF-e`'s statistic at `H29`'s tickets, over the three sessions and in each,
    and `DF-c`'s and `DF-d`'s at each default, are Stage C's;
  - the rules' first matches partition the space, each queue's points are those
    its rules decide, and the three defaults' parts are the table below;
  - pass 1's reaches at `T_D` are the development counts the module carries.

**What the drafter had seen, beyond what the module says.** The module says
`default/day.py` ran before its expectation. The drafter had read that
reading's six clauses with their figures, which read no reach. Its side tests
were first printed after the expectation was staged, while its commit ran
through the hook. Among them is `n`'s move between this plan's two passes
(*Draw or day*, above). Pass 1 is this reading's development set, and C2's line
was drawn on it. The expectation was not changed.

### C. Why the catch-all resists

**What it reads.** A default's **part** is what Stage C's class reads: the points
of the space whose queue is the default's and that its region holds. Its **own
part** is the points of the part where the default is the list's first match.
The rest of the part is decided above it, by rules of its own queue.

| default | part | own part | decided above it, by rules of its queue |
|---|---|---|---|
| `H08`, severity 1 to `T2_TECHNICAL` | 6,720 | 6,720 | none |
| `H28`, business and enterprise to `T1_GENERAL` | 1,930 | 1,770 | `H23`, 160 |
| `H29`, every ticket to `T1_GENERAL` | 5,220 | 2,870 | `H23`, 580; `H28`, 1,770 |

The space has 134,400 points. `H28` sends the business and enterprise tiers to
`T1_GENERAL` above the catch-all, and `H23` the phone at off hours. What `H29`
decides itself lies in the pro tier at the severities from 3, without the
keyword, at the two products no rule above it takes, mobile and dashboard.

Each valid answer at `T_D`'s 28 tickets has a **reach**:
- **whole**: Stage C's class *whole*;
- **own**: of the right queue, naming a valid rule, not whole, and holding the
  default's own part;
- **slice**: of the right queue, naming a valid rule, and neither;
- **out**: of the wrong queue, or naming no rule, as Stage C classes them.

At `H08`'s tickets no answer can be own, since its own part is its part.

**Pass 1 was the development set.** Its answers at `T_D` were read for the reach,
and their counts frozen in the module before the reading ran. The clauses read
the held-out answers at `H29`'s twelve tickets: pass 2 and the defaults'
session, 60 answers an arm.

| arm | pass 1: whole | own | slice | out | held out: whole | own | slice | out |
|---|---|---|---|---|---|---|---|---|
| `i`, the impasse notice | 1 | 0 | 11 | 0 | 9 | 3 | 36 | 12 |
| `e`, the empty base | 7 | 0 | 5 | 0 | 38 | 0 | 19 | 3 |
| `n`, the notice's sentence | 7 | 3 | 1 | 1 | 18 | 6 | 27 | 9 |
| `s`, the system prompt's sentence | 2 | 2 | 5 | 3 | 4 | 8 | 32 | 16 |

**At `H08`'s and `H28`'s tickets no answer of any arm was own**, in pass 1 or
after it. Held out, at `H28`'s seven tickets, 35 answers an arm, the whole
answers were `i` 7, `e` 24, `n` 20 and `s` 2, and the slices 26, 11, 15 and 29.

**What the own answers wrote.** Of the 17 held out, 15 wrote `customer_tier eq
pro & severity gte 3`, and 2 restricted it to the mobile and dashboard
products. Every one leaves out every point `H28` decides.
- **The own answers cross rules the catch-all holds.** `pro & severity gte 3`
  shares points with `H03`, the keyword's rule, with `H26`, severity 4 without
  prior tickets, and with the product rules `H11`, `H12`, `H16` and `H18`,
  holding none of them and held by none. `severity gte 1` holds every rule.
- **The own answers declared sides, and the whole ones seldom did.** Under `n`,
  4 of the 6 own answers declared a side, and 1 of the 18 whole answers; under
  `s`, 4 of the 8 own answers and none of the 4 whole.
- **The slices cut the region by the ticket's own values**: its tier, its
  product, its severity. Under `n` the most frequent were the pro tier at
  severity 4, in 4 answers; then, in 3 each, the pro tier at the dashboard and
  severity 3, the dashboard from severity 3, the pro tier at the dashboard from
  severity 3, and the pro tier at severity 3. Under `i` the most frequent was the
  pro tier at the dashboard from severity 3, in 8 answers.

**The sentence's words came back mostly in the whole answers.** Under `n`,
*"siguen en pie"* was in the reasoning of 9 of the 18 whole answers held out at
`H29`'s tickets, of 1 of the 6 own answers, and of 4 of the 27 slices. Under
`s`, its sentence's words came back in 1 whole answer and 1 slice. The words go
with the reach; which leads, they do not show.

**`DF-e`, and `DF-c` at `T_D`, with the own answers counted whole:**

| answers | `DF-e`: whole alone | whole or own | `DF-c` at `T_D`: whole alone | whole or own |
|---|---|---|---|---|
| pass 1, the development set | 0.2500, 1/4 | 0.5000, 1/2 | 0.1786, 5/28 | 0.2857, 2/7 |
| held out | −0.0917, −11/120 | **−0.0167**, −1/60 | 0.0214, 3/140 | 0.0536, 3/56 |
| all three sessions, Stage C's | −0.0347, −5/144 | 0.0694, 5/72 | 0.0476, 1/21 | 0.0923, 31/336 |

### The expectation

| clause | what it says | the reading | verdict |
|---|---|---|---|
| C1 | under `i`, the slices at least three times the own answers | 36 slices against 3 own | **holds** |
| C2 | under `n`, at least a third of the right-queue answers that name a valid rule and are not whole are own | 6 of 33, 0.1818 | **fails** |
| C3 | under `e`, at most a twentieth of the right-queue answers that name a valid rule are own | 0 of 57 | **holds** |
| C4 | with every own answer counted whole, in every arm, `DF-e`'s statistic at least zero | −0.0167, −1/60 (se 0.0787), from −0.0917 | **fails** |
| C5 | at least three quarters of the own answers, the four arms together, leave out every point `H28` decides | 17 of 17 | **holds** |

**The drafter expected all five to hold, and three did**: C3, which it trusted
most, then C5 and C1. C2 failed well short of its line: in pass 1, three of
`n`'s four answers not whole at `H29`'s tickets had been own. C4, the bet,
failed by one answer: one more own answer under `n`, among its 60, would have
put the statistic at zero.

### What it says

- **Almost half the catch-all's part is decided above it, by rules of its own
  queue**: 2,350 of 5,220 points. No other default's part holds such a share:
  `H28`'s 160 of 1,930, `H08`'s none. A draft that writes what the catch-all
  decides itself leaves those points to those rules, and Stage C's class counts
  it a cut.
- **The sentences wrote that own part, and the other arms seldom did.** On the
  held-out answers, `n` wrote it in 6 answers of 60 and `s` in 8, against `i`'s
  3 and the empty base's none (C3). Every one left `H28`'s tiers to `H28` (C5).
- **Counted whole, those answers bring `n` within one answer of `DF-e`'s
  midpoint on the held-out answers** (C4 fails). Over the three sessions they
  carry it past, 5/72. Pass 1 carries that, and it is the development set:
  there `n` wrote the region whole or its own part in 10 of its 12 answers at
  `H29`'s tickets, against 24 of 60 after it.
- **The own part is not most of what the sentence narrows at the catch-all** (C2
  fails). Of `n`'s 33 right-queue answers there not whole, 27 were slices, as 36
  of `i`'s 39 were. The sentence moved some answers to whole and some to the own
  part, and left most where the notice alone leaves them.
- **So the catch-all resists in two ways.** What Stage C's class counts against
  the sentence there includes answers that wrote the catch-all's own part, which
  rules of its own queue above it complete. And most of what the sentence leaves
  narrowed there is the slice the notice alone writes. Counted with its own
  part, `n` stays far below the empty base: 24 of 60, against 38.

### What it does not settle

- **Why the sentence leaves the catch-all's slices where the notice does.** The
  reasoning is recorded whole. Pass 1's words parted the reaches by hand, and no
  pattern was frozen on them. Free on the records.
- **Whether pass 1's `n` was an odd draw at `H29`.** It stood above the held-out
  answers there, and over all prompts `n`'s pass 2 stood below its pass 1 (*Draw
  or day*, above). Calls.
- **What an own answer would decide in a loop.** Where the base holds `H28` and
  `H23`, it covers what the catch-all decides itself; it crosses six rules of
  other queues, which the catch-all written whole holds. Calls, with item 5
  above.

---

## Files

- [`../PLAN_DEFAULT.md`](../PLAN_DEFAULT.md): the plan, its §0 signed, closed by
  a banner.
- `../default/`: the package, `plan.py`, `prompts.py`, `population.py`,
  `ask.py`, `gates.py`, `sample.py` and `score.py`, and
  `../tests/test_default.py`; and the POST-RUN readings `day.py`, with
  `../tests/test_default_day.py`, and `catchall.py`, with
  `../tests/test_default_catchall.py`.
- [`sample.json`](sample.json): Stage A.
- [`ask_smoke.json`](ask_smoke.json), [`ask_pass1.json`](ask_pass1.json),
  [`ask_pass2.json`](ask_pass2.json) and [`ask_defaults.json`](ask_defaults.json):
  Stage B, every answer with its payload, its reasoning and its attempts.
- [`score.json`](score.json): Stage C, the six verdicts and `DF-g`.
- [`day.json`](day.json): POST-RUN, draw or day: every draw of the impasse
  notice, the empty base, v2b's paragraph and this plan's two sentences under
  its request, in eight plans' records and four windows; each test's move and
  null, and Y1's, Y2's and Y6's prompts one by one; and the classes and the
  reasoning tokens by window.
- [`catchall.json`](catchall.json): POST-RUN, why the catch-all resists: the
  three defaults' parts and own parts, every answer's reach at `T_D`'s tickets,
  `DF-e` and `DF-c` with the own answers counted whole, and the drafts, sides
  and crossed rules at `H29`'s tickets.
