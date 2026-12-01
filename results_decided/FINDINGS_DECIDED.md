# What the loop's first call writes at a reported error when it is told what the base decided — findings

Record opened on December 1, 2026, under [`PLAN_DECIDED.md`](../PLAN_DECIDED.md).
Sergi signed §0 on 2026-11-30, before any figure below existed, in a commit of
its own: `7ddf983` on `main`.
- **The plan, its package, the signature, Stage A, the smoke run and the three
  sessions** reached `main` in #320, merged by auto-merge on 2026-12-01.
- **Stage C, this record, the banner that closes the plan and the indexes**
  reached it in #321, merged on 2026-12-01 at Sergi's word.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

Every record names in its `_env` the commit it was written from. Five were
written on the branch of #320, and the rebase merge gave each of those commits
a new hash on `main`. Each pair has the same subject, the same tree and the same
`git patch-id --stable`, and the GitHub API names #320 behind the ten `main`
commits.

| record | written from | the same commit on `main` | code digest | `git_dirty`, `code_dirty` |
|---|---|---|---|---|
| `sample.json` | `af3a3d8`, the signature, on the branch of #320 | `7ddf983` | `2723bd261c358f32` | true, false |
| `ask_smoke.json` | `b2636ae`, Stage A's commit, on the branch of #320 | `b12d8f8` | `2723bd261c358f32` | true, false |
| `ask_pass1.json` | `2d8d9c8`, the smoke run's commit, on the branch of #320 | `ae46eb8` | `2723bd261c358f32` | true, false |
| `ask_pass2.json` | `5755047`, pass 1's commit, on the branch of #320 | `91dcfe1` | `2723bd261c358f32` | true, false |
| `ask_oncall.json` | `ed9ea09`, pass 2's commit, on the branch of #320 | `321dbd0` | `2723bd261c358f32` | true, false |
| `score.json` | `03a0c0f`, the rarest queue's session's commit, on `main` (#320) | itself | `2723bd261c358f32` | true, false |

**`code_dirty` is false in every record, and every record carries one code
digest.** No file of the code changed between the package's commit, `e40bc42`
on `main`, and `03a0c0f`, so `main` computes that digest at the signature and
after it. It computes it still at the merge of #321, `c6202a7`, with
`harness.provenance`. The package's code did not change between the signature
and Stage C, and no commit of #321 changed code the digest reads.

**`git_dirty` is true in every record, for files that are not the
repository's.** Empty placeholder files sat untracked in the repository's root
throughout, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as in
`PLAN_CAUSE.md`'s records. No module reads them, and no commit staged one.

**This record owns every figure in it.**

**All three stages ran between 2026-11-30 and 2026-12-01. `DE-a`, `DE-b`,
`DE-c`, `DE-d` and `DE-g` hold. `DE-e` and `DE-f` are refuted. No verdict is
thin. `DE-h` is reported.** All 992 asks of the three sessions came back valid,
from the pinned provider.

- **Told which queue the base decided, the first call names the right queue
  again.** Over both passes at the 110 tickets, the queue notice named it in
  219 of 220 answers and the rule notice in 220 of 220. v2b's paragraph named it
  in 211 of 220, and the review notice that names nothing in 13 of 220 (`DE-b`,
  `DE-c` and `DE-d` hold).
- **The notice that names nothing names the base's own wrong queue.** Of the
  review notice's 232 wrong-queue answers over the three sessions, 181 named
  the queue the base had decided at the ticket's drawn error.
- **Told the queue, the first call writes the governing region whole more
  often, and not a fifth more** (`DE-e` refuted). The queue notice wrote it in
  107 of its 219 right-queue answers, 0.4886, and v2b's paragraph in 80 of 211,
  0.3791.
- **Shown the rule as well, it writes the region whole more often still, not
  less** (`DE-f` refuted): 127 of 220, 0.5773. It nests its draft in the rule it
  is shown. 118 of its 220 drafts are exactly the governing region cut by that
  rule, and where the rule holds the governing region, that cut is the region
  whole: 62 of 66 there.
- **At the rarest queue's tickets, the rule notice gives the region back with
  the queue** (`DE-g` holds). 33 of its 42 answers there were whole and of the
  right queue, against v2b's paragraph's 20 of 42. The queue notice did about as
  well, 32 of 42 (reported).
- **The instrument held** (`DE-a` holds). Asked again, v2b's paragraph wrote the
  region as it did in `PLAN_CAUSE.md`, ticket by ticket: a mean difference of
  0.0455, with an error of 0.0357, over 110 tickets.

---

## Stage A — the checks, the design and the references

**What was run.** `PYTHONHASHSEED=0 python3 -m decided.sample`, on
2026-11-30, from `af3a3d8`, the signature, on the branch of #320. It wrote its
record at 07:39.
- **`DE-g1` to `DE-g3` passed, with the suite green, and `DE-g4` read the plan
  signed.**
- **The design:** 110 tickets and 552 asks with their digests, in four sessions:
  the smoke run's 8 asks, each pass's 440 and the rarest queue's 112.
- **§0's five figures came back as declared.** Stage A recomputed them and
  wrote them, and none failed to come back.
- **The record** is [`sample.json`](sample.json). It keeps the 110 frozen errors;
  each ticket's governing rule and queue, its error's relation to the governing
  region, the provider of the run the error came from, and whether the base held
  a rule of the ticket's queue at the error; and the references, ticket by
  ticket.

> **PROVENANCE, STAGE A: REPORTED, NOT ADJUDICATED.** Its references were
> recomputed after the signature. §0's figures 1 to 5 had been seen while
> drafting, as §0 says. Zero API calls.

---

## Stage B — the asks

**What was run.** `decided/ask.py`, the loop's own first call, under level 3's
manual, with reasoning on and pinned to DeepInfra's fp8 endpoint (§2.6). Its
asker is `PLAN_FIRST_MATCH.md`'s, as `PLAN_HALVES.md` and `PLAN_CAUSE.md` called
it, with `placement/`'s pin.
- **The smoke run** asked two tickets an arm, 8 asks, on 2026-11-30 from 07:49
  to 07:54. The agent launched it detached from its harness. Its check passed:
  every answer was valid, and every attempt was served by DeepInfra, reasoned
  and ended `stop`.
- **The two passes and the rarest queue's session** were launched by the agent,
  as Sergi chose under §2.5, through a supervisor detached from the agent's
  harness, at 08:48.
  - **What it did.** It ran them one at a time and committed each record
    alone, through the pre-commit hook. Then it pushed the record to #320.
  - **What it never did.** It never passed the overwrite flag, never skipped
    the hook, and never merged.
- **WSL shut down during the rarest queue's session**, after its 92nd answer,
  which was kept at 00:28:48 on 2026-12-01. The supervisor and the session died
  with it.
  - **The resume.** The agent found it at 07:09, when WSL came back, and
    relaunched the supervisor at 07:10, as §8 sets. It skipped the two passes,
    which had their records, and resumed the session from its partial file at
    07:14:14.
  - **What the record keeps.** Every answer kept before the shutdown, with its
    own seconds, and the resume's hour in `resumed_at`.

| session | asks | first answer kept | last answer kept | valid | failed | retried |
|---|---|---|---|---|---|---|
| smoke run | 8 | 2026-11-30 07:49:06 | 2026-11-30 07:54:21 | 8 | 0 | 0 |
| pass 1 | 440 | 2026-11-30 08:54:11 | 2026-11-30 15:21:18 | 440 | 0 | 1 |
| pass 2 | 440 | 2026-11-30 15:30:14 | 2026-11-30 22:15:39 | 440 | 0 | 2 |
| the rarest queue's session | 112 | 2026-11-30 22:25:11 | 2026-12-01 07:40:25 | 112 | 0 | 0 |

**Every attempt of the four sessions was served by DeepInfra.** None was
refused for the rate, so none was waited out.
- **Three attempts ended `length`**, at the budget of 16,000 tokens: one in
  pass 1 and two in pass 2.
- **Each of those asks was retried** with v1's retry message, as the retry by
  cause sets for a failed parse. Every retry parsed, so every ask is valid.
- **Every other ask is one attempt.**

| session | median prompt tokens | median completion tokens | median reasoning tokens | median seconds | mean seconds | billed, by generation id |
|---|---|---|---|---|---|---|
| smoke run | 1,827.5 | 4,029 | 3,880.5 | 35.8 | 48.6 | $0.0077 |
| pass 1 | 1,821 | 4,390 | 4,211 | 43.5 | 53.0 | $0.4161 |
| pass 2 | 1,827.5 | 4,612 | 4,441.5 | 42.9 | 55.4 | $0.4293 |
| the rarest queue's session | 1,828 | 4,195 | 4,024.5 | 65.4 | 81.0 | $0.0974 |

**The bill was $0.9505 in all**, the smoke run's $0.0077 included, for 1,003
attempts, every one billed. It is read by generation id, with the key in the
environment, and kept outside git.
- **§1 expected about a dollar.** The 992 asks after the smoke run cost $0.9428.
- **The effective price** is the bill over the prompt tokens plus twice the
  completion tokens. A million such tokens cost $0.0863 in the smoke run,
  $0.0805 in pass 1, $0.0824 in pass 2 and $0.0800 in the rarest queue's
  session.
- **The time.** The asks took 15 hours 42 minutes, summed from each session's
  first kept answer to its last, the shutdown's hours left out:
  - pass 1, 6 hours 27 minutes;
  - pass 2, 6 hours 45 minutes;
  - the rarest queue's session, 2 hours 30 minutes, 2 hours 4 minutes before the
    shutdown and 26 minutes after it.
  
  §1 expected about sixteen hours. The smoke run's pace had said 13.4, on eight
  asks.

**What was seen before Stage C, declared here.** The asker's console line
prints each answer's queue as it comes.
- **The smoke run.** The agent read the smoke run's console log, and saw the
  queues of five of its eight answers. No row reads them.
- **The rarest queue's session.** To see where it stopped, the agent read the
  last lines of its console log after the shutdown, and saw the queues of its
  asks 87 to 92.
  - **Three of those are answers `DE-g` reads**: one of `v` and two of `d`.
  - **What was seen** was their queue, and not their class. §0's lines had been
    signed the day before, and nothing moved.

---

## Stage C — the seven adjudications

**What was run.** `PYTHONHASHSEED=0 python3 -m decided.score`, on 2026-12-01.
It ran from `main` at `03a0c0f`, after #320 had merged, and wrote its record at
08:03. Its commit, `41c598c` on the branch of #321, is `2c85112` on `main`, with
the same subject, tree and `git patch-id --stable`.
- **Its dry run ran first.** In both, `DE-g1` to `DE-g4` passed again, with the
  suite green.
- **The record** is [`score.json`](score.json).

**Every statistic is a ratio of integer counts, compared with its line
exactly.** The record keeps each as a fraction beside its float. The standard
errors are clustered by ticket, and only mark *thin*.

**No answer was invalid as §0 reads it**, so no row lost its value to invalid
answers. `DE-e` and `DE-f` had their value: every arm they read held more than
50 right-queue answers.

| row | statistic | line | reading | read | verdict |
|---|---|---|---|---|---|
| DE-a | the mean, over the tickets where `v` named the right queue both today and in `PLAN_CAUSE.md`'s two passes, of today's share less that plan's | from −1/10 to 1/10 | **0.0455**, 1/22 (se 0.0357) | 110 tickets, both passes | **holds** |
| DE-b | `Q_v − Q_r` | ≥ 1/2 | **0.9000**, 9/10, from **0.9591** and **0.0591** (se 0.0222) | 110 tickets, both passes; 220 answers an arm | **holds** |
| DE-c | `Q_q − Q_v` | ≥ −1/10 | **0.0364**, 2/55, from **0.9955** and **0.9591** (se 0.0124) | 110 tickets, both passes; 220 answers an arm | **holds** |
| DE-d | `Q_d − Q_v` | ≥ −1/10 | **0.0409**, 9/220, from **1.0000** and **0.9591** (se 0.0131) | 110 tickets, both passes; 220 answers an arm | **holds** |
| DE-e | `W_q − W_v` | ≥ 1/5 | **0.1094**, 5057/46209, from **0.4886** and **0.3791** (se 0.0390) | 110 tickets, both passes; 219 and 211 right-queue answers | **refuted** |
| DE-f | `W_q − W_d` | ≥ 1/10 | **−0.0887**, −4273/48180, from **0.4886** and **0.5773** (se 0.0426) | 110 tickets, both passes; 219 and 220 right-queue answers | **refuted** |
| DE-g | `A_d⁷ − A_v⁷` | ≥ 1/5 | **0.3095**, 13/42, from **0.7857** and **0.4762** (se 0.0922) | `T₇`'s 7 tickets, both passes and the rarest queue's session; 42 answers an arm | **holds** |

`DE-h` is reported, and everything below that is not in the table is its.

**No verdict is thin.**
- **No statistic lies within one standard error of its line**, or of the nearer
  edge of `DE-a`'s band.
  - `DE-g` comes nearest: 0.1095 above its line, against an error of 0.0922.
  - `DE-a` lies 0.0545 inside the band's upper edge, against an error of 0.0357.
- **Neither pass alone puts any of `DE-a` to `DE-f` on the other side:**

| row | pass 1 alone | pass 2 alone | both passes | standard error |
|---|---|---|---|---|
| `DE-a` | 0.0673 (7/104) | 0.0280 (3/107) | 0.0455 (1/22) | 0.0357 |
| `DE-b` | 0.8727 (48/55) | 0.9273 (51/55) | 0.9000 (9/10) | 0.0222 |
| `DE-c` | 0.0545 (3/55) | 0.0182 (1/55) | 0.0364 (2/55) | 0.0124 |
| `DE-d` | 0.0545 (3/55) | 0.0273 (3/110) | 0.0409 (9/220) | 0.0131 |
| `DE-e` | 0.0962 (5/52) | 0.1219 (1422/11663) | 0.1094 (5057/46209) | 0.0390 |
| `DE-f` | −0.0455 (−1/22) | −0.1320 (−1583/11990) | −0.0887 (−4273/48180) | 0.0426 |

- **No ticket of `T₇` left out puts `DE-g` on the other side.** Left out in
  turn, the seven give 0.3333 (257), 0.2778 (710), 0.3056 (954), 0.2778 (982),
  0.2778 (1432), 0.3056 (1783) and 0.3889 (1951).

**The drafter expected `DE-a`, `DE-b`, `DE-c` and `DE-d` to hold, and `DE-e`,
`DE-f` and `DE-g` to be refuted.** It trusted `DE-b` most, then `DE-a`, `DE-c`,
`DE-d`, `DE-g` and `DE-f`, and its bet was `DE-e`'s refutation.
- **Six of the seven came out as expected**, the bet included.
- **`DE-g`, which it expected refuted, holds.** It expected the rule notice to
  cut at the rarest queue's tickets, where the drawn rule crosses the governing
  region at six of seven. The rule notice's drafts there were whole at 33 of 42.
- **`DE-f` came out as expected, by more than its account said.** The drafter
  expected the rule notice to cut about as often as the queue notice, its nested
  drafts whole where the rule holds the region. It cut less often.

That is a fact about this plan, and the scoreboard counts it.

### The four arms

Every count below reads both passes at the 110 tickets, 220 answers an arm,
unless it says otherwise.

| arm | wrong queue | right-queue answers, `R` | whole | cut by one listed rule | cut by two | other | `Q` | `W` | `A` |
|---|---|---|---|---|---|---|---|---|---|
| `v`, v2b's paragraph | 9 | 211 | 80 | 58 | 0 | 73 | 0.9591 | 0.3791 | 0.3636 |
| `r`, the review notice | 207 | 13 | 10 | 2 | 0 | 1 | 0.0591 | 0.7692 | 0.0455 |
| `q`, the queue named | 1 | 219 | 107 | 51 | 0 | 61 | 0.9955 | 0.4886 | 0.4864 |
| `d`, the queue and the rule | 0 | 220 | 127 | 26 | 9 | 58 | 1.0000 | 0.5773 | 0.5773 |

- **No answer of any arm was classed *no rule*,** and every valid answer named
  a queue.
- **By pass,** the whole answers among the right-queue ones were:
  - `v`, 42 of 104 and 38 of 107;
  - `q`, 55 of 110 and 52 of 109;
  - `d`, 60 of 110 and 67 of 110.
  
  `r` named the right queue in 8 of 110 and 5 of 110.
- **Weighted by ticket** rather than pooled, `W` was 0.3636, 0.8000, 0.4909 and
  0.5773, in the table's order.

### Which queue each arm names when it names another

**Of the review notice's 232 wrong-queue answers over the three sessions, 181
named the queue the base had decided at the ticket's drawn error.**
- **The rest:** 15 named the runner-up's queue where that was another, 20 a later
  matched rule's, and 16 none of the matched rules'.
- **Read with the drafting figures**, this is what §0's figure 3 and
  `PLAN_CAUSE.md`'s reading A had joined across two populations. The model takes
  the decision for the manual's first match, rules it out, and names the next
  one, and the next one is mostly the queue the base had already decided wrongly.
- **`v`'s 9 wrong-queue answers:** 8 named the base's queue, and 1 the
  runner-up's. **`q`'s one** named the runner-up's. **`d`** named no wrong queue.

### By the ticket's queue

Whole answers among right-queue answers, both passes:

| ticket's queue | tickets | `v` | `r` | `q` | `d` |
|---|---|---|---|---|---|
| `ACCOUNT_MANAGER` | 9 | 12 of 18 | 4 of 5 | 11 of 18 | 11 of 18 |
| `BILLING_SPECIALIST` | 5 | 6 of 10 | 0 of 1 | 5 of 10 | 7 of 10 |
| `ONCALL_ESCALATION` | 7 | 6 of 14 | none | 11 of 14 | 13 of 14 |
| `SECURITY_INCIDENT` | 19 | 15 of 38 | 2 of 2 | 30 of 38 | 29 of 38 |
| `SELF_SERVICE_DEFLECT` | 10 | 11 of 19 | 3 of 4 | 13 of 20 | 13 of 20 |
| `T1_GENERAL` | 10 | 1 of 18 | none | 0 of 20 | 0 of 20 |
| `T2_TECHNICAL` | 39 | 15 of 72 | none | 23 of 77 | 34 of 78 |
| `T3_ENGINEERING` | 11 | 14 of 22 | 1 of 1 | 14 of 22 | 20 of 22 |

- **At the security and on-call tickets both new notices wrote the region whole
  about twice as often as v2b's paragraph.**
- **At `T1_GENERAL`'s tickets neither wrote it whole once**, in 20 answers each.
  Those tickets are governed by the defaults, which every notice since
  `PLAN_CAUSE.md` has narrowed.

### The rarest queue's tickets

Every answer at `T₇`, both passes and the rarest queue's session, six to a
prompt, by class:

| ticket | `v` | `r` | `q` | `d` |
|---|---|---|---|---|
| 257 | 4 whole, 2 cut by one | 6 wrong queue | 6 whole | 5 whole, 1 cut by one |
| 710 | 3 whole, 2 cut by one, 1 other | 6 wrong queue | 6 whole | 6 whole |
| 954 | 3 whole, 2 cut by one, 1 other | 5 wrong queue, 1 cut by one | 5 whole, 1 cut by one | 5 whole, 1 cut by one |
| 982 | 1 whole, 5 cut by one | 6 wrong queue | 2 whole, 3 cut by one, 1 other | 4 whole, 2 cut by one |
| 1432 | 2 whole, 4 cut by one | 5 wrong queue, 1 whole | 1 whole, 5 cut by one | 5 whole, 1 cut by one |
| 1783 | 4 whole, 1 cut by one, 1 other | 5 wrong queue, 1 whole | 6 whole | 6 whole |
| 1951 | 3 whole, 3 cut by one | 6 wrong queue | 6 whole | 2 whole, 4 cut by one |

- **Whole and of the right queue:** `d` 33 of 42, `q` 32 of 42, `v` 20 of 42, and
  `r` 2 of 42, which named the right queue in 3.
- **`DE-g`'s statistic under the queue notice**, `A_q⁷ − A_v⁷`, is 0.2857
  (reported).
- **The two new notices part at two tickets.** At 1432 the rule notice wrote the
  region whole 5 times and the queue notice once. At 1951 the queue notice wrote
  it 6 times and the rule notice twice.

### The rule that decided

Each right-queue answer's draft against its ticket's drawn rule, both passes:

| arm | inside the rule | crossing it | holding it | equal to it | exactly the governing region cut by the rule |
|---|---|---|---|---|---|
| `v` | 101 | 93 | 11 | 6 | 58 of 211 |
| `q` | 104 | 95 | 12 | 8 | 70 of 219 |
| `d` | 132 | 70 | 5 | 13 | 118 of 220 |

**Shown the rule, the first call nests its draft in it.** More of `d`'s drafts
lie inside the rule, and 118 of its 220 are exactly the governing region cut by
it, the short way to win by containment that §0 named for `DE-f`. Whether that
cut is whole depends on the rule:

| the drawn rule against the governing region | tickets | `v` whole | `q` whole | `d` whole | `DE-f` within |
|---|---|---|---|---|---|
| holds it | 33 | 33 of 64 | 42 of 65 | 62 of 66 | −0.2932 |
| crosses it | 62 | 41 of 121 | 60 of 124 | 63 of 124 | −0.0242 |
| lies inside it | 15 | 6 of 26 | 5 of 30 | 2 of 30 | 0.1000 |

- **Where the rule holds the governing region**, the cut by it is the region
  whole, and the rule notice wrote it 62 times in 66.
- **Where it lies inside the region**, the cut is the rule, and the rule notice
  wrote the region whole twice in 30.
- **Where it crosses**, the two new notices wrote it whole about as often.

So `DE-f` is refuted because a third of the drawn rules hold the governing
region, and not because the model reads the rule as one to place against.

**The rule notice's answers cite the rule.** 136 of `d`'s 248 valid answers
over the three sessions declared a side.
- **44 of them cited the drawn rule's identifier**, every one placing the draft
  above it, in `beats`. 101 cited the manual's identifiers.
- **Under the other arms**, 121 (`v`), 80 (`r`) and 113 (`q`) answers declared,
  every one citing the manual's identifiers alone.
- **Nothing here installs a side.** Against a rule nested in the draft, a loop's
  engine would refuse it.

### Where the base held no rule of the ticket's queue

§0's figure 5 split the drawn errors by whether the base held, at the error, a
rule of the ticket's queue that matched it.

| the base at the error | tickets | `v` whole | `q` whole | `d` whole | `DE-e` within |
|---|---|---|---|---|---|
| held a rule of the ticket's queue | 33 | 15 of 61 | 16 of 66 | 16 of 66 | −0.0035 |
| held none | 77 | 65 of 150 | 91 of 153 | 111 of 154 | 0.1614 |

**The queue notice's gain in whole drafts lies where the base held no rule of
the ticket's queue**, the material problem of `ARBITRATION_REPORT.md` §5. Where
the base held one, which lost, no notice wrote the region whole more often than
v2b's paragraph.

**By the provider of the run the error came from**, `DE-e`'s statistic is
0.0848 at the 64 tickets whose error a Baidu loop met, and 0.1437 at the 46 a
DeepInfra loop met. `DE-f`'s is −0.0902 and −0.0870.

### Beside the closed plans

`v` and `r` are `PLAN_CAUSE.md`'s prompts at these tickets, and `v` is
`PLAN_HALVES.md`'s. Over each plan's two passes at the 110 tickets:

| arm | today: `Q`, `W` | `PLAN_CAUSE.md` | `PLAN_HALVES.md` |
|---|---|---|---|
| `v` | 211 of 220; 80 of 211, 0.3791 | 213 of 220; 70 of 213, 0.3286 | 203 of 220; 74 of 203, 0.3645 |
| `r` | 13 of 220; 10 of 13 | 9 of 220; 6 of 9 | — |

No row reads this beyond `DE-a`, which reads `v` ticket by ticket against
`PLAN_CAUSE.md`'s.

### Agreement between the passes, and precision

**A prompt's two answers in the passes shared a class** in 101 of 110 prompts
under the review notice, 72 under the rule notice, 67 under the queue notice
and 58 under v2b's paragraph.

**About half of a right-queue draft's points are right**, in every arm. Over
the space, the mean share of a draft's points whose true queue is its queue was:
- `v`, 0.5153, with 53 of 211 drafts right at every point;
- `q`, 0.5087, with 58 of 219;
- `d`, 0.5101, with 59 of 220;
- `r`, 0.3837, with 2 of 13.

Whole is breadth, not correctness, as §0 said first.

### What the verdicts say

**`DE-b`, `DE-c` and `DE-d` hold.** §0 read that conjunction before the
signature. Named, the decision gives back the queue the notice that names
nothing lost. *"A loop that sends either new notice at its reported errors has
reason to expect the right queue there, and the loop plan follows (§12)."*
- The queue notice named the right queue more often than v2b's paragraph, and
  the rule notice at every answer.
- The notice that names nothing named, at most of its errors, the very queue
  the base had decided wrongly. A loop that sent it would mostly write that
  error again.

**`DE-e` is refuted while `DE-c` holds.** §0 read it as *"it keeps the queue and
still cuts: the notice confirms the conflict the model reads under `v`, and the
next text has to say something of the region"*.
- **It keeps the queue, and cuts less**: the whole share rose by 0.1094, half
  of the line.
- **The rise lies where the base held no rule of the ticket's queue.** Where the
  base held one, the notice gave nothing back.
- **The cut that stays is mostly the defaults'.** At `T1_GENERAL`'s tickets no
  answer of either notice was whole.

**`DE-f` is refuted, and §0's reading of a refutation does not fit what the rule
did.** §0 read it as *"the rule costs the region nothing, and a loop can send
the rule notice, which lets its round cite the rule"*.
- **The second half held.** The rule costs the region nothing, and 44 answers
  cited it.
- **The first half is narrower than it reads.** The model did nest its drafts
  in the rule shown, as the row asked. The nest is whole where the rule holds
  the governing region, and a cut where it lies inside.
- **What the rule notice does to the region depends on the rule that erred.**

**`DE-g` holds.** At the rarest queue's tickets the notice a loop would send
there gives the region back, with the queue: 33 of 42, against 20 of 42. The
queue notice did as well. These are the tickets where every escalation on
record was a reported error or a conflict, and where the impasse notice, which
gave the region back asked alone, never reached in a loop.

**`DE-a` holds.** Today's v2b's paragraph writes the region as `PLAN_CAUSE.md`'s
did, so the other rows describe the model that plan read, on the provider that
served both.

### What Stage C does not settle

- **What a loop compiles when its first call is told the decision.** That is
  the loop plan §12 names first:
  - v1c with the rule notice at its reported errors, and perhaps the impasse
    notice at its impasses, beside v1c;
  - whether a draft nested in the rule that erred wins its ticket there, and
    what the round does with the sides declared against that rule.
  
  Calls.
- **Why the model nests in the rule it is shown.** The notes and the reasoning
  are recorded whole, and no stage codes them. Free on the records.
- **Whether a nested draft is right where it nests.** About half of every arm's
  draft points are right. Which part of a draft nested in the rule that erred is
  wrong, and whether it is the part outside the governing rule's part, is free
  on the records.
- **The defaults.** No notice wrote a missing default whole at `T1_GENERAL`'s
  tickets. A first-call text that does is still *What `PLAN_CAUSE.md` opens*'s.
  Calls.
- **Why the notice that names nothing names the base's own queue.**
  `PLAN_CAUSE.md`'s reading A gives the account, and this record counts the
  outcome. The reasoning is kept whole. Free on the records.

---

## Files

- [`sample.json`](sample.json): Stage A. The design, the texts and their digests,
  the 110 frozen errors, each ticket's governing rule and its error's relation,
  and the references.
- [`ask_smoke.json`](ask_smoke.json), [`ask_pass1.json`](ask_pass1.json),
  [`ask_pass2.json`](ask_pass2.json) and [`ask_oncall.json`](ask_oncall.json):
  Stage B. Every ask's payload, reasoning and attempts, and each call's own
  seconds.
- [`score.json`](score.json): Stage C. The seven verdicts with their fractions,
  errors and readings, and `DE-h`.
