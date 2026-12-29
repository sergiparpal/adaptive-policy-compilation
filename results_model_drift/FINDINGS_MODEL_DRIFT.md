# At a reported error, a model writes the repair, when the policy changes and when the reviewer misreads a rule — findings

Record opened on December 28, 2026, under
[`PLAN_MODEL_DRIFT.md`](../PLAN_MODEL_DRIFT.md). Sergi signed §0 on 2026-12-28,
before any figure of its rows existed, in a commit of its own: `b4c8acb` on the
branch of #387, which is `7fbe044` on `main`.
- **The plan, its package, the signature, the smoke run, the three sessions, the
  stage, this record, the indexes and the banner that closes the plan** reached
  `main` in #387, merged by rebase on 2026-12-28 at Sergi's word. GitHub's
  auto-merge merged it on the first green `ci-complete`, while the other run, on
  the same head, was still going.
- **The rebase gave the branch's commits new hashes.** Each pair has the same
  subject, the same tree and the same `git patch-id --stable`: the package's
  `3a27bfd` is `5efbe1f`, the signature's `b4c8acb` is `7fbe044`, the last
  session's `c7dc619` is `6db196d`, and the stage's `74fced9` is `80ebb0f`.
  Every record's `_env` names a commit of the branch, as it was when the record
  was written.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

The stage's record, [`score.json`](score.json), names in its `_env` the commit
it was written from: `c7dc619`, the last session's.
- **Its code digest is `76df16f376ab760c`, and `code_dirty` is false.** The
  smoke run and the three sessions have the same digest. Rebuilt from git's
  trees, it is the same at the package's commit, the signature's, the last
  session's, the stage's and #387's last, `2020305`: no line of code changed
  between the package and the stage.
- **`git_dirty` is true in every record, for files that are not the
  repository's.** Empty placeholder files sat untracked in the repository's
  root, named `.bashrc`, `.gitconfig`, `.claude/` and the like, as §11 of the
  plan foresaw. No module reads them, and no commit staged one.

**[NOTE 2026-12-29] And a POST-RUN record.** [`readings.json`](readings.json) is
the POST-RUN reading of three things this record left free, beside the hand codes
it reads, [`doubts_by_hand.json`](doubts_by_hand.json).
- **It was written from `2bff5d9`**, on the branch of #390: the commit that adds
  the reading and its expectation. On `main` that commit is `bde626b`, with the
  same subject, tree and `git patch-id --stable`.
- **Its code digest is `ec2bedd79a7780c0`**, because `model_drift/readings.py`
  was added. `code_dirty` is false in both, and `git_dirty` is true for the same
  placeholders. The digest is the same at #390's last commit on `main`,
  `93d4d61`: no line of code changed between them.
- **The reading, its records and the section below** reached `main` in #390,
  merged by rebase on 2026-12-29 at Sergi's word. GitHub's auto-merge merged it
  on the first green `ci-complete`, while the other run, on the same head, was
  still going.

**This record owns every figure in it**, those §0 gives on policies already
spent included.

**What it asked.** `PLAN_MODEL_EDIT.md`'s model repaired damaged lists from a
few notices, under a policy that stood still and a reviewer who never erred.
`PLAN_DRIFT.md` had taken both away from repairs that need no model. This plan
took them away from the model.
- **The policies** are twenty new ones of `PLAN_SENSITIVITY.md`'s family, each a
  list of 29 rules over the tree's attributes and queues. The first rule that
  matches a ticket names its queue.
- **The three groups** share them. In `right` a run starts from the policy's own
  list, and at arrival 1,000 of 2,000 the policy changes in one rule. In
  `damaged` it starts from the list with six known damages, and the same change
  comes. In `misread` it starts from that damaged list, the policy stays, and
  the reviewer misreads one rule from the first arrival to the last.
- **The channel** is `PLAN_CHANNEL.md`'s: a notice names a queue at every
  arrival the list leaves undecided, and at about half of those it decides
  otherwise than the reviewer. Each policy is run once in each group and arm,
  under one draw.
- **The model** is the loops' own, `deepseek/deepseek-v4-flash`, on DeepInfra's
  fp8 endpoint, with reasoning on, asked at every tenth notice. One text serves
  the three groups. It says that the list may have been miscopied, that the
  policy may have changed and that the reviewer may misread a rule, and never
  which of them is happening. The queues are named `COLA_1` to `COLA_8`.
- **It has two arms.** `logged` keeps the last 500 arrivals: their notices, and
  the decisions among them that nobody complained about. The model is shown how
  many of those each rule made, and a change that would turn too many of them is
  refused. `plain` keeps the notices alone.
- **The free repairs beside it** are `PLAN_DRIFT.md`'s edits with no model.
  `checked_window` has `logged`'s memory and `logged`'s check. `checked` never
  forgets. *Both* means that a run has to end above the better of the two.

**The stage ran on 2026-12-28 and adjudicated the seven signed rows. `MD-a` to
`MD-e` hold, `MD-c` thinly, and `MD-f` and `MD-g` are refuted, both thinly.
`MD-h` is reported.** Stage B cost 755 calls in the three sessions, $2.0325 at
§2.8's rates and $1.9368 billed.

- **When the policy of a right list changes, the model with its log ends above
  both free edits on 17 of 20 policies** (`MD-a` holds). The median run leaves
  0.0018 of the traffic wrong, where `checked_window` leaves 0.0213.
- **On the damaged lists it does so on 17 of 20 too** (`MD-b` holds), and by
  more: 0.0415 of the traffic over the better free edit in the median policy.
- **Where the reviewer misreads a rule it does so on 15 of 20** (`MD-c` holds,
  thin).
- **It could be left to run.** It ended above the untouched list on 20 of 20
  right lists whose policy changed (`MD-d` holds). Under the reviewer who
  misreads it did on 19 of 20 (`MD-e` holds, the bet), which is every policy
  where that was in reach.
- **Without the log it beats both free edits on 14 of 20 damaged lists**
  (`MD-f` refuted, thin), a run short of the line.
- **The log makes the model's lists better on 14 of 20 policies** (`MD-g`
  refuted, thin), a policy short.
- **The log slows the model and guards it.** From a right list, 300 arrivals
  after the change `logged` had 0.292 of the changed traffic right and `plain`
  0.748. At the end they had 0.946 and 0.940. From a damaged list `logged` broke
  0.0051 of the traffic outside the change, and `plain` 0.0321.
- **Neither arm resists a misread rule.** Of the traffic it covers, `logged`
  ends deciding 0.981 as the reviewer says, and `plain` 0.989.

**What follows, by the plan's own terms.**
- **`MD-a` and `MD-b` hold**, so *"a model is worth its price where a policy can
  move, beside a free repair built for that. A later plan can put it to work on
  a list a loop has grown."*
- **`MD-e` holds**, so *"a model can be left to run under a reviewer who
  misreads a rule"*. Either checked edit would miss that line here, with 15 of
  20. On `PLAN_DRIFT.md`'s bases the one that never forgets had ended above its
  base in 149 of 180 such runs.
- **Whether the model needs the log stays open.** Refuted by one run, `MD-f`
  does not say that it cannot win without it, and refuted by one policy, `MD-g`
  does not say that the log adds nothing.
- **`MD-a` to `MD-c` say little of the model by themselves.** §0 had shown that
  with the log a poor repairer would meet those three lines. `MD-f` was there to
  tell the model from its net, and it fell short.

**The drafter called six of the seven verdicts, and won the bet.** §0 expected
`MD-a` to `MD-f` to hold and `MD-g` to be refuted. `MD-f` is the one it missed.

> **PROVENANCE: PRE-REGISTERED.** `MD-a` to `MD-g` were signed before any of
> their figures existed. **`MD-h` is reported, not adjudicated.**
> - **The lines moved once before the signature.** The design note had `MD-e` at
>   18 of 20. §2.9 put 17 to Sergi, for a count of the new policies' material,
>   and Sergi chose it. The row came out at 19, above both.
> - **The readings chosen after the verdicts say so where they stand.** They
>   read figures the records hold, and move no verdict.
>
> **WHAT WAS SEEN BEFORE THE STAGE.** §0 declares what the drafter had seen
> before the signature: the four closed records this plan rests on, the free
> arms and the stand-ins on forty policies already spent, the design as it
> moved, and this plan's twenty policies counted and never run. No answer of
> this model to any of §13's texts.
>
> **Between the signature and the stage** the smoke run and the three sessions
> ran, and nothing else on these policies. No free arm ran on them before the
> stage (rule B).
> - **The consoles, the logs and the commits showed counts** (rule C): notices,
>   asks, attempts, tokens, seconds and spend. The bills were read by generation
>   id. A run that repairs hears fewer notices, so those counts said something
>   of the outcome.
> - **The smoke check** said that some change was made, which §8 asks of it.
> - **No answer, list, change's fate or row** was read before the stage.

**Each figure names its surface.**
- **Every row reads the traffic**: each of the 134,400 combinations weighs its
  probability under `harness/domain.py`'s sampling distribution. It is an exact
  share, where the corpus is a sample of 2,000 drawn from it.
- **The space**, where every combination weighs the same, stands beside it in
  `MD-h`.
- **The arrivals** are the corpus's. Counts of arrivals and of notices are
  counts over those 2,000.

**The words** are the plan's.
- **Right** is the policy's answer, and never the reviewer's. Where the policy
  changes, it is the changed policy's.
- **The untouched list** is the one a run starts from, never edited. **The
  region** is the traffic whose queue the change moves, or in `misread` the
  traffic the misread rule decides.
- **A run ends above another list** when it decides strictly more of the traffic
  right. A tie counts against the claim.
- A ticket left in conflict, or that no rule matches, counts as decided wrongly.

**A verdict is *thin*** when one run, or in `MD-g` one policy, would turn it: 15
or 14 of 20 in five rows, 18 or 17 in `MD-d`, 17 or 16 in `MD-e`.

---

## What was run

**Stage B**, at Sergi's word, by the agent, detached from its harness.
- **The smoke run** went on 2026-12-28 at 13:23, at Sergi's *"Lánzala"*, on
  `PLAN_EDIT.md`'s policy 0, whose change takes a rule out: the three groups and
  both arms, thirty notices each. Its checks ran first, and its calls from 13:35
  to 13:43.
  - **It passed its check**: 22 asks, 6 of them second asks; every attempt was
    served by DeepInfra, reasoned and ended `stop`; none was refused for the
    rate; some change was made.
  - **Its bill**, read by generation id: $0.0639 for 22 attempts, where §2.8's
    rates give $0.0624. §2.8 had asked it whether those rates hold. They nearly
    did, and the sessions came out under them.
- **The three sessions** went at Sergi's *"Lánzalas"*, by a supervisor, one at a
  time in §8's order, each through one launch. Inside a session four runs went
  side by side, each strictly in order. The supervisor committed each record
  alone through the pre-commit hook, with a message that gives no queue, no rule
  and no score, and never pushed.

| session | launched | calls from | record written | how long | runs | asks | second asks | attempts | tokens read | written | reasoning | at §2.8's rates | billed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `right` | 13:59 | 14:06 | 14:28 | 29 min | 40 | 90 | 30 | 120 | 473,234 | 1,025,079 | 990,026 | $0.2539 | $0.2453 |
| `misread` | 14:51 | 14:58 | 16:02 | 1 h 11 min | 40 | 200 | 69 | 270 | 1,205,061 | 3,115,758 | 2,959,712 | $0.7578 | $0.7375 |
| `damaged` | 16:08 | 16:16 | 17:41 | 1 h 33 min | 40 | 252 | 113 | 365 | 1,782,552 | 4,154,135 | 3,950,001 | $1.0209 | $0.9540 |
| **all three** |  |  |  |  | 120 | 542 | 212 | 755 | 3,460,847 | 8,294,972 | 7,899,739 | **$2.0325** | **$1.9368** |

- **Every attempt was served by DeepInfra** and reasoned. None failed and none
  was refused for the rate. No run was resumed.
- **One attempt of the 755 ran out of room**: in `misread`, at policy 7's third
  ask in `plain`, it wrote its 32,000 tokens and ended `length`. The same
  messages were sent again, and the second attempt ended `stop`.
- **An attempt read 4,584 tokens and wrote 10,987 on average**, 7,899,739 of the
  8,294,972 written being reasoning. `PLAN_MODEL_EDIT.md`'s had read 3,466 and
  written 6,395: these texts are longer, and hold more to doubt.
- **The asks came inside §1's estimate** of 700 to 1,300, and the hours too. No
  run reached 120 notices, so §2.6's limit stopped none.
- **The bill** came to 5% under §2.8's rates in the sessions. With the smoke run
  Stage B cost $2.0007 billed and $2.0949 at those rates, under the ceiling of
  eight dollars. A run cost 1.6 cents in the mean.

**Stage C**, `PYTHONHASHSEED=0 python3 -m model_drift.score`, on 2026-12-28 from
`c7dc619`, `6db196d` on `main`, at Sergi's *"Lánzala"*, detached from the
agent's harness.
- **It started at 17:50:10 and ended at 17:58:05**, through one launch. The
  checks took almost all of it, and the scoring 36.7 seconds.
- **It played every run again from its recorded answers**, each message held to
  its digest. Every list came back as recorded, round by round, and a fresh rung
  2 engine decided each last list as the loop had read it: 120 runs.
- **It played the five free arms** on the sixty cells, over the whole stream,
  300 runs, each last list installed in a fresh engine too.
- **The record** is [`score.json`](score.json), committed alone as `74fced9`,
  `80ebb0f` on `main`. Zero API calls.
- **A recount** from the records, written apart from the scorer, gives the same
  rows, verdicts and labels, and the same 3,471 values behind the tables.

**The blocking checks passed again before it read a record.**
- **`MD-g1`, the material.** The suite is green: 5,403 tests, 5 skipped. The
  policies and what is drawn from them give §7's digests, none is a policy
  already spent, and §1's counts came back.
- **`MD-g2`, the texts and the request.** The texts are §13's, every rule reads
  back, no text says a queue's real name or which group a run is of, the request
  is the loops', and the model's path names no truth.
- **`MD-g3`, the loop**, on policies already spent. Handed
  `PLAN_MODEL_EDIT.md`'s 120 recorded runs it gave back their lists, and handed
  `PLAN_DRIFT.md`'s edits' choices, those edits' lists: 208 runs, at 12,141
  notices.
- **`MD-g4`.** One signature line, signed.

### The material

Counted without running any arm. What the list a run starts from gets wrong
under the policy that scores it, the arrivals it decides otherwise than the
reviewer, and the tickets a notice would name if nothing were changed:

| group | wrong by traffic, quartiles | least · most | wrong over the space, quartiles | wrong arrivals, median | tickets noticed, least · median · most |
|---|---|---|---|---|---|
| `right` | 0.0691 · 0.0896 · 0.1003 | 0.0500 · 0.1544 | 0.0173 · 0.0424 · 0.0776 | 86.5 | 21 · 42 · 92 |
| `misread` | 0.0586 · 0.1320 · 0.2257 | 0.0277 · 0.4294 | 0.0223 · 0.1538 · 0.2043 | 292.5 | 54 · 142 · 404 |
| `damaged` | 0.1367 · 0.2238 · 0.3026 | 0.0920 · 0.4862 | 0.0818 · 0.1956 · 0.2367 | 342.5 | 65 · 172 · 409 |

- **The change moves** 0.0500 to 0.1544 of the traffic, and the queue of 52 to
  144 of the last 1,000 arrivals, 86.5 in the median policy. Its kinds go by
  policy, four of each: a rule left out, narrowed, widened, given another queue
  or moved.
- **The misread rule covers** 0.0100 to 0.0417 of the traffic, with quartiles
  0.0159 · 0.0273 · 0.0375, and 17 to 86 of the 2,000 arrivals.
- **A right list hears nothing before the change.** If nothing were changed its
  tenth ticket would be noticed at arrival 1,104 at the earliest, 1,225 in the
  median policy and 1,472 at the latest, and there the model is first asked.
- **A damage shows on policy 4**: a rule allows severities 2 and 4 and not 3,
  which no rule of a policy does.
- **On policy 12 `MD-e` is out of reach.** The misread rule covers 0.0300 of the
  traffic there, and the damages leave 0.0277 wrong. On policy 18 a list that
  decided everything as the reviewer says would gain 0.0033.

---

## The seven rows

| row | arm | group | statistic, by traffic | line | count | verdict |
|---|---|---|---|---|---|---|
| `MD-a` | `logged` | `right` | ends above both free edits | ≥ 15 of 20 | **17** of 20, **0.85** | **holds** |
| `MD-b` | `logged` | `damaged` | ends above both free edits | ≥ 15 of 20 | **17** of 20, **0.85** | **holds** |
| `MD-c` | `logged` | `misread` | ends above both free edits | ≥ 15 of 20 | **15** of 20, **0.75** | **holds**, thin |
| `MD-d` | `logged` | `right` | ends above the untouched list | ≥ 18 of 20 | **20** of 20, **1.00** | **holds** |
| `MD-e` | `logged` | `misread` | ends above the untouched list | ≥ 17 of 20 | **19** of 20, **0.95** | **holds** |
| `MD-f` | `plain` | `damaged` | ends above both free edits | ≥ 15 of 20 | **14** of 20, **0.70** | **refuted**, thin |
| `MD-g` | `logged` less `plain` | all three, summed by policy | is above zero | ≥ 15 of 20 | **14** of 20, **0.70** | **refuted**, thin |

`MD-h` is reported, and everything below that is not in the table is its.

**What each run's last list decides right**, by traffic, with the better of the
two free edits, and whether the model ends above it.

`right`, where `MD-a` and `MD-d` read `logged`:

| policy | the changed rule is | untouched | `checked_window` | `checked` | `logged` | `plain` | `MD-a` | `plain` above both | `MD-d` |
|---|---|---|---|---|---|---|---|---|---|
| 0 | left out | 0.9086 | 0.9688 | 0.9547 | 1.0000 | 1.0000 | yes | yes | yes |
| 1 | narrowed | 0.9500 | 0.9709 | 0.9724 | 0.9737 | 0.9988 | yes | yes | yes |
| 2 | widened | 0.8988 | 0.9707 | 0.9482 | 0.9975 | 0.9474 | yes | **no** | yes |
| 3 | another queue | 0.9287 | 0.9792 | 0.9577 | 1.0000 | 1.0000 | yes | yes | yes |
| 4 | moved | 0.8893 | 1.0000 | 0.9533 | 0.9975 | 0.9975 | **no** | **no** | yes |
| 5 | left out | 0.9139 | 0.9771 | 0.9481 | 0.9736 | 0.9933 | **no** | yes | yes |
| 6 | narrowed | 0.9420 | 0.9820 | 0.9650 | 0.9986 | 0.9613 | yes | **no** | yes |
| 7 | widened | 0.9317 | 0.9927 | 0.9694 | 0.9978 | 0.9983 | yes | yes | yes |
| 8 | another queue | 0.8456 | 0.9845 | 0.9319 | 1.0000 | 1.0000 | yes | yes | yes |
| 9 | moved | 0.9024 | 0.9973 | 0.9693 | 0.9997 | 0.9979 | yes | yes | yes |
| 10 | left out | 0.9095 | 0.9585 | 0.9474 | 0.9996 | 1.0000 | yes | yes | yes |
| 11 | narrowed | 0.9110 | 0.9767 | 0.9526 | 0.9912 | 0.9947 | yes | yes | yes |
| 12 | widened | 0.9099 | 1.0000 | 0.9568 | 1.0000 | 0.9979 | **no** | **no** | yes |
| 13 | another queue | 0.9200 | 0.9925 | 0.9649 | 1.0000 | 1.0000 | yes | yes | yes |
| 14 | moved | 0.8582 | 0.9256 | 0.8999 | 0.9844 | 1.0000 | yes | yes | yes |
| 15 | left out | 0.9048 | 0.9745 | 0.9474 | 0.9779 | 1.0000 | yes | yes | yes |
| 16 | narrowed | 0.9203 | 0.9692 | 0.9494 | 0.9963 | 0.9203 | yes | **no** | yes |
| 17 | widened | 0.9354 | 0.9782 | 0.9683 | 1.0000 | 1.0000 | yes | yes | yes |
| 18 | another queue | 0.9487 | 0.9926 | 0.9685 | 1.0000 | 1.0000 | yes | yes | yes |
| 19 | moved | 0.8851 | 0.9797 | 0.9379 | 0.9865 | 0.9989 | yes | yes | yes |

`misread`, where `MD-c` and `MD-e` read `logged`:

| policy | the misread rule covers | untouched | `checked_window` | `checked` | `logged` | `plain` | `MD-c` | `plain` above both | `MD-e` |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.0159 | 0.7628 | 0.9166 | 0.9405 | 0.9297 | 0.9229 | **no** | **no** | yes |
| 1 | 0.0354 | 0.7519 | 0.8573 | 0.8705 | 0.9270 | 0.9345 | yes | yes | yes |
| 2 | 0.0165 | 0.9620 | 0.9506 | 0.9608 | 0.9682 | 0.9627 | yes | yes | yes |
| 3 | 0.0361 | 0.9178 | 0.8999 | 0.9058 | 0.9477 | 0.9036 | yes | **no** | yes |
| 4 | 0.0412 | 0.8882 | 0.9384 | 0.9374 | 0.9242 | 0.9383 | **no** | **no** | yes |
| 5 | 0.0122 | 0.9495 | 0.9798 | 0.9751 | 0.9754 | 0.9367 | **no** | **no** | yes |
| 6 | 0.0113 | 0.6920 | 0.9443 | 0.9194 | 0.9683 | 0.9655 | yes | yes | yes |
| 7 | 0.0109 | 0.8415 | 0.9353 | 0.9409 | 0.9799 | 0.9714 | yes | yes | yes |
| 8 | 0.0375 | 0.8477 | 0.8731 | 0.8944 | 0.9541 | 0.9335 | yes | yes | yes |
| 9 | 0.0417 | 0.9378 | 0.9507 | 0.9503 | 0.9441 | 0.9422 | **no** | **no** | yes |
| 10 | 0.0184 | 0.8958 | 0.9516 | 0.9668 | 0.9722 | 0.9029 | yes | **no** | yes |
| 11 | 0.0187 | 0.8087 | 0.9625 | 0.9555 | 0.9780 | 0.9762 | yes | yes | yes |
| 12 | 0.0300 | 0.9723 | 0.9695 | 0.9703 | 0.9686 | 0.9672 | **no** | **no** | **no** |
| 13 | 0.0160 | 0.8367 | 0.9277 | 0.9352 | 0.9629 | 0.9468 | yes | yes | yes |
| 14 | 0.0100 | 0.8443 | 0.9236 | 0.9293 | 0.9830 | 0.9781 | yes | yes | yes |
| 15 | 0.0389 | 0.9220 | 0.9479 | 0.9463 | 0.9512 | 0.9546 | yes | yes | yes |
| 16 | 0.0385 | 0.9426 | 0.9204 | 0.9253 | 0.9532 | 0.9610 | yes | yes | yes |
| 17 | 0.0249 | 0.5706 | 0.9612 | 0.9543 | 0.9680 | 0.9552 | yes | **no** | yes |
| 18 | 0.0374 | 0.9593 | 0.9429 | 0.9464 | 0.9597 | 0.9473 | yes | yes | yes |
| 19 | 0.0296 | 0.6288 | 0.9245 | 0.9247 | 0.9570 | 0.9548 | yes | yes | yes |

`damaged`, where `MD-b` reads `logged` and `MD-f` reads `plain`:

| policy | the changed rule is | untouched | `checked_window` | `checked` | `logged` | `plain` | `MD-b` | `MD-f` |
|---|---|---|---|---|---|---|---|---|
| 0 | left out | 0.6829 | 0.8953 | 0.9302 | 0.9916 | 0.9841 | yes | yes |
| 1 | narrowed | 0.7019 | 0.8662 | 0.8524 | 0.9842 | 0.9295 | yes | yes |
| 2 | widened | 0.8699 | 0.9250 | 0.9302 | 0.9867 | 0.9289 | yes | **no** |
| 3 | another queue | 0.8500 | 0.9283 | 0.9263 | 0.9982 | 0.9758 | yes | yes |
| 4 | moved | 0.7775 | 0.9638 | 0.9297 | 0.9824 | 0.9863 | yes | yes |
| 5 | left out | 0.8635 | 0.9658 | 0.9339 | 0.9517 | 0.9313 | **no** | **no** |
| 6 | narrowed | 0.6368 | 0.9226 | 0.9038 | 0.9965 | 0.7337 | yes | **no** |
| 7 | widened | 0.7748 | 0.9331 | 0.9287 | 0.9898 | 0.9412 | yes | yes |
| 8 | another queue | 0.6959 | 0.9540 | 0.8973 | 0.9959 | 0.9686 | yes | yes |
| 9 | moved | 0.8731 | 0.9953 | 0.9690 | 0.9852 | 0.9979 | **no** | yes |
| 10 | left out | 0.8053 | 0.9348 | 0.9273 | 0.9738 | 0.9693 | yes | yes |
| 11 | narrowed | 0.7197 | 0.9446 | 0.9229 | 0.9846 | 0.9858 | yes | yes |
| 12 | widened | 0.8821 | 0.9956 | 0.9518 | 0.9962 | 0.9972 | yes | yes |
| 13 | another queue | 0.7631 | 0.9157 | 0.9064 | 0.9918 | 0.8730 | yes | **no** |
| 14 | moved | 0.7025 | 0.8303 | 0.8273 | 0.9358 | 0.9585 | yes | yes |
| 15 | left out | 0.8332 | 0.9638 | 0.9273 | 0.9696 | 0.9596 | yes | **no** |
| 16 | narrowed | 0.8629 | 0.9394 | 0.9119 | 0.9805 | 0.9439 | yes | yes |
| 17 | widened | 0.5182 | 0.9673 | 0.9554 | 0.9659 | 0.9103 | **no** | **no** |
| 18 | another queue | 0.9080 | 0.9694 | 0.9524 | 0.9920 | 0.9929 | yes | yes |
| 19 | moved | 0.5138 | 0.9091 | 0.8832 | 0.9820 | 0.9794 | yes | yes |

**`logged` less `plain`**, by policy, as `MD-g` sums them:

| policy | `right` | `misread` | `damaged` | summed | `MD-g` |
|---|---|---|---|---|---|
| 0 | 0.0000 | +0.0068 | +0.0075 | +0.0143 | yes |
| 1 | −0.0251 | −0.0076 | +0.0547 | +0.0221 | yes |
| 2 | +0.0501 | +0.0056 | +0.0578 | +0.1135 | yes |
| 3 | 0.0000 | +0.0441 | +0.0224 | +0.0665 | yes |
| 4 | 0.0000 | −0.0141 | −0.0039 | −0.0180 | **no** |
| 5 | −0.0197 | +0.0387 | +0.0204 | +0.0394 | yes |
| 6 | +0.0373 | +0.0028 | +0.2628 | +0.3030 | yes |
| 7 | −0.0005 | +0.0085 | +0.0487 | +0.0567 | yes |
| 8 | 0.0000 | +0.0206 | +0.0273 | +0.0479 | yes |
| 9 | +0.0018 | +0.0019 | −0.0127 | −0.0090 | **no** |
| 10 | −0.0004 | +0.0693 | +0.0045 | +0.0734 | yes |
| 11 | −0.0035 | +0.0019 | −0.0012 | −0.0028 | **no** |
| 12 | +0.0021 | +0.0014 | −0.0010 | +0.0024 | yes |
| 13 | 0.0000 | +0.0160 | +0.1189 | +0.1349 | yes |
| 14 | −0.0156 | +0.0049 | −0.0227 | −0.0334 | **no** |
| 15 | −0.0221 | −0.0034 | +0.0101 | −0.0155 | **no** |
| 16 | +0.0760 | −0.0079 | +0.0366 | +0.1047 | yes |
| 17 | 0.0000 | +0.0128 | +0.0556 | +0.0684 | yes |
| 18 | 0.0000 | +0.0124 | −0.0010 | +0.0114 | yes |
| 19 | −0.0125 | +0.0022 | +0.0026 | −0.0077 | **no** |

- **`MD-a` lost policies 4, 5 and 12.** On 12 it is a tie at 1.0000, and on 4
  `checked_window` had ended exact.
- **`MD-b` lost 5, 9 and 17**, by 0.0141 at most.
- **`MD-c` lost 0, 4, 5, 9 and 12**, by 0.0142 at most.
- **`MD-e` lost policy 12, the one out of reach.** Its smallest win is 0.0004,
  on policy 18.
- **`MD-f` lost 2, 5, 6, 13, 15 and 17.** By 0.0013 on policy 2, and by 0.1889
  on policy 6.

**What the drafter expected.** Six of the seven verdicts came out as §0 wrote
them.
- **The bet held.** §0 had it holding *"by little"*, because the model *"has to
  learn nearly everything the damages hide and break almost nothing"*. It
  repaired 0.1420 of the traffic outside the misread rule and broke 0.0073.
- **`MD-f` was refuted where §0 expected it to hold**, as *"`ME-b`'s case with
  less time after the change"*. In each of the six runs it lost `plain` broke
  more outside the change than `logged` did on the same policy: 0.0196 to 0.2359
  against 0.0001 to 0.0176 (read after the verdicts).
- **`MD-g` was refuted as §0 expected**, and not by a mile: the median policy
  gained 0.0307 over its three runs.

### What the verdicts say

- **`MD-a` and `MD-b`: where a policy moves, this model with a log adds
  something to the best free repair the tree has.** The two hear the same
  reviewer, remember as much and hold to the same check. The model also waits
  for ten notices, is asked twice, can take a rule out or narrow it, and is told
  the ways a list can differ. The rows do not separate those from each other.
  - **[NOTE 2026-12-29, POST-RUN]** Four of `MD-a`'s seventeen wins came at an ask
    made after the last arrival. Before it `logged` is above both free edits on
    13 of the 20 right lists, and on 16 of the 20 damaged ones (*What the last
    ask is worth*). The rows stand as signed.
- **`MD-c`: under a misreading too, but thinly.** What it loses to the misread
  rule no arm avoids, and it leaves less room to win elsewhere.
- **`MD-d` and `MD-e`: this model could be left to run.** On a right list whose
  policy changes so could both checked edits, on 20 of 20 each. Under the
  misreading neither could, on 15 of 20 each. The rows do not say that no
  decision gets worse.
- **`MD-f`: without the log the case is not made.** `plain` still ended above
  the untouched list on 20 of 20 damaged lists.
- **`MD-g`: over the three groups the log does not make the lists better often
  enough to be told from luck.**

**The rows lean on each other.** The three groups are the same twenty policies,
`right` and `damaged` share their change and `damaged` and `misread` their
damaged list, and five rows read the same arm.

---

## The readings of `MD-h`

### Every arm

What the last list decides right, median over the twenty runs with its
quartiles, and the runs that ended above, **by traffic**:

| arm | `right`: right at the end | above the untouched list | above both | `misread`: right at the end | above the untouched list | above both | `damaged`: right at the end | above the untouched list | above both |
|---|---|---|---|---|---|---|---|---|---|
| untouched | 0.910 [0.900, 0.931] | — | — | 0.868 [0.774, 0.941] | — | — | 0.776 [0.697, 0.863] | — | — |
| `logged` | 0.998 [0.988, 1.000] | 20 | 17 | 0.961 [0.949, 0.971] | 19 | 15 | 0.985 [0.975, 0.992] | 20 | 17 |
| `plain` | 0.999 [0.995, 1.000] | 19 | 15 | 0.951 [0.935, 0.965] | 16 | 12 | 0.964 [0.930, 0.985] | 20 | 14 |
| `checked_window` | 0.979 [0.971, 0.993] | 20 | — | 0.941 [0.921, 0.951] | 15 | — | 0.937 [0.917, 0.965] | 20 | — |
| `checked` | 0.954 [0.948, 0.968] | 20 | — | 0.941 [0.925, 0.955] | 15 | — | 0.927 [0.904, 0.933] | 20 | — |
| `told` | 0.973 [0.944, 0.992] | 17 | 5 | 0.922 [0.890, 0.940] | 13 | 2 | 0.923 [0.859, 0.945] | 19 | 6 |
| `window` | 0.960 [0.931, 0.991] | 16 | 5 | 0.871 [0.799, 0.915] | 8 | 1 | 0.882 [0.815, 0.952] | 18 | 4 |
| `table` | 0.919 [0.907, 0.939] | 20 | 0 | 0.883 [0.806, 0.945] | 17 | 5 | 0.803 [0.720, 0.877] | 20 | 0 |

**The same over the space**, where every combination weighs the same:

| arm | `right`: right at the end | above the untouched list | above both | `misread`: right at the end | above the untouched list | above both | `damaged`: right at the end | above the untouched list | above both |
|---|---|---|---|---|---|---|---|---|---|
| untouched | 0.958 [0.922, 0.983] | — | — | 0.846 [0.796, 0.978] | — | — | 0.804 [0.763, 0.918] | — | — |
| `logged` | 0.997 [0.974, 1.000] | 18 | 16 | 0.930 [0.880, 0.976] | 15 | 16 | 0.957 [0.941, 0.984] | 19 | 15 |
| `plain` | 0.999 [0.990, 1.000] | 17 | 14 | 0.943 [0.836, 0.974] | 13 | 14 | 0.952 [0.843, 0.984] | 17 | 15 |
| `checked_window` | 0.968 [0.936, 0.991] | 13 | — | 0.860 [0.810, 0.955] | 8 | — | 0.866 [0.797, 0.940] | 12 | — |
| `checked` | 0.963 [0.931, 0.979] | 17 | — | 0.866 [0.834, 0.971] | 9 | — | 0.859 [0.814, 0.939] | 15 | — |
| `told` | 0.948 [0.847, 0.990] | 9 | 5 | 0.796 [0.761, 0.927] | 3 | 2 | 0.844 [0.692, 0.928] | 11 | 4 |
| `window` | 0.941 [0.820, 0.990] | 8 | 4 | 0.749 [0.672, 0.908] | 2 | 2 | 0.786 [0.632, 0.913] | 12 | 3 |
| `table` | 0.958 [0.923, 0.983] | 20 | 3 | 0.848 [0.796, 0.978] | 19 | 9 | 0.807 [0.764, 0.919] | 20 | 5 |

- **A list that decided everything as the reviewer says** would be right on all
  of `right` and `damaged`, and in `misread` on 0.973 [0.963, 0.984] of the
  traffic. No run of `logged` ended above that, and the median run ended 0.0111
  below it (read after the verdicts).
- **Over the space `MD-a` to `MD-d` would hold and `MD-e` would not**, with 15
  of 20. `MD-f` would hold, with 15, and `MD-g` would be refuted, with 12. No
  row asked it. Notices come from arrivals, so what is broken where little
  arrives is seldom heard of.
- **`checked_window` against the untouched list**, which `IDEAS.md` asks: above
  in 20 of 20 `right` runs and 20 of 20 `damaged` ones, and in 15 of 20 under
  the reviewer who misreads. Where the policy changes it could have been left to
  run here too.
- **`plain`, the model with no log**, ended above the untouched list in 19 of
  20, 16 of 20 and 20 of 20 runs. Under the misreading that would miss `MD-e`'s
  line by a run.

**The other pairs**, the runs of 20 in which each arm ends above another:

| pair | `right` | `misread` | `damaged` |
|---|---|---|---|
| `logged` above `checked_window` | 17 | 16 | 17 |
| `logged` above `checked` | 20 | 16 | 20 |
| `logged` above `told` | 14 | 19 | 20 |
| `logged` above `window` | 15 | 20 | 18 |
| `logged` above `table` | 20 | 19 | 20 |
| `plain` above `checked_window` | 15 | 14 | 15 |
| `plain` above `checked` | 17 | 14 | 15 |
| `plain` above `told` | 14 | 17 | 17 |
| `plain` above `window` | 14 | 19 | 17 |
| `plain` above `table` | 19 | 14 | 20 |
| `checked_window` above `checked` | 19 | 7 | 18 |
| `checked_window` above `told` | 13 | 18 | 14 |
| `checked` above `told` | 5 | 17 | 11 |

**How large the wins are**, over the better free edit: `logged` ends 0.0110,
0.0144 and 0.0415 of the traffic above it in the median policy, in `right`,
`misread` and `damaged`, and `plain` 0.0159, 0.0043 and 0.0113. The worst run of
`logged` ended 0.0142 below it, and the worst of `plain` 0.1889.

### What is left wrong

Of the traffic, in the mean over the twenty runs: what the better free edit
leaves wrong, what the model leaves, and what both do.

| group | arm | the better free edit | the model | both | of what the free edit leaves, left by the model too |
|---|---|---|---|---|---|
| `right` | `logged` | 0.0214 | 0.0063 | 0.0038 | 0.178 |
|  | `plain` | 0.0214 | 0.0097 | 0.0017 | 0.080 |
| `misread` | `logged` | 0.0602 | 0.0414 | 0.0288 | 0.478 |
|  | `plain` | 0.0602 | 0.0522 | 0.0304 | 0.505 |
| `damaged` | `logged` | 0.0620 | 0.0183 | 0.0090 | 0.146 |
|  | `plain` | 0.0620 | 0.0526 | 0.0128 | 0.207 |

**The model does not only leave less, it leaves other things.** On the damaged
lists `logged` also leaves wrong 0.146 of what the better free edit does. Under
the misreading it is 0.478, because the misread rule is in both: 0.0258 of the
0.0414 that `logged` leaves wrong lies there.

### Where the repair and the harm lie

A run's mean, by traffic: what each arm put right of what its list had wrong and
what it broke of what the list had right, in the region and elsewhere; and what
part of the region ends decided right, and as the reviewer says.

| group | arm | in the region: repaired | broke | elsewhere: repaired | broke | of the region, right at the end | as the reviewer says |
|---|---|---|---|---|---|---|---|
| `right` | `logged` | 0.0845 | 0.0000 | 0.0000 | 0.0014 | 0.946 | 0.946 |
|  | `plain` | 0.0840 | 0.0000 | 0.0000 | 0.0043 | 0.940 | 0.940 |
|  | `checked_window` | 0.0732 | 0.0000 | 0.0000 | 0.0054 | 0.820 | 0.820 |
|  | `checked` | 0.0431 | 0.0000 | 0.0000 | 0.0006 | 0.482 | 0.482 |
|  | `told` | 0.0848 | 0.0000 | 0.0000 | 0.0371 | 0.949 | 0.949 |
|  | `window` | 0.0825 | 0.0000 | 0.0000 | 0.0504 | 0.924 | 0.924 |
|  | `table` | 0.0072 | 0.0000 | 0.0000 | 0.0000 | 0.080 | 0.080 |
| `misread` | `logged` | 0.0000 | 0.0227 | 0.1420 | 0.0073 | 0.008 | 0.981 |
|  | `plain` | 0.0000 | 0.0228 | 0.1363 | 0.0123 | 0.005 | 0.989 |
|  | `checked_window` | 0.0001 | 0.0215 | 0.1358 | 0.0271 | 0.058 | 0.885 |
|  | `checked` | 0.0002 | 0.0212 | 0.1360 | 0.0242 | 0.075 | 0.869 |
|  | `told` | 0.0000 | 0.0219 | 0.1350 | 0.0449 | 0.038 | 0.880 |
|  | `window` | 0.0000 | 0.0222 | 0.1287 | 0.0927 | 0.027 | 0.778 |
|  | `table` | 0.0000 | 0.0030 | 0.0206 | 0.0000 | 0.765 | 0.136 |
| `damaged` | `logged` | 0.0826 | 0.0001 | 0.1425 | 0.0051 | 0.929 | 0.929 |
|  | `plain` | 0.0803 | 0.0002 | 0.1376 | 0.0321 | 0.901 | 0.901 |
|  | `checked_window` | 0.0721 | 0.0001 | 0.1356 | 0.0333 | 0.810 | 0.810 |
|  | `checked` | 0.0436 | 0.0002 | 0.1354 | 0.0222 | 0.490 | 0.490 |
|  | `told` | 0.0691 | 0.0002 | 0.1328 | 0.0547 | 0.775 | 0.775 |
|  | `window` | 0.0764 | 0.0002 | 0.1201 | 0.0738 | 0.857 | 0.857 |
|  | `table` | 0.0072 | 0.0000 | 0.0203 | 0.0000 | 0.085 | 0.085 |

- **`logged` repairs as much as any arm and breaks little.** From a damaged list
  it broke 0.0051 elsewhere, where `checked_window` broke 0.0333 with the same
  memory and the same check.
- **`plain` repairs nearly as much and breaks more**: 0.0321 on the damaged
  lists, over a third of it in one run, policy 6's, which broke 0.2359.
- **What of the misreading each arm learnt.** The untouched lists already had
  0.009 of the misread traffic as the reviewer says. `logged` ends with 0.981
  and `checked_window` with 0.885. The model writes the misread rule whole, as
  the reviewer reads it, in 11 of 20 runs of `logged` and 9 of `plain`.
- **The log does not defend against it.** Several notices in one region are what
  its check trusts, as `PLAN_DRIFT.md` found of the free edit.

### How soon a change is learnt

What part of the changed traffic the list decides right as each of these
arrivals comes, and at the end, over the twenty policies. From a right list:

| arm | 1,000 | 1,100 | 1,200 | 1,300 | 1,400 | 1,500 | 1,600 | 1,700 | 1,800 | 1,900 | 2,000 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged` | 0.000 | 0.000 | 0.128 | 0.292 | 0.482 | 0.688 | 0.730 | 0.757 | 0.767 | 0.807 | 0.946 |
| `plain` | 0.000 | 0.000 | 0.430 | 0.748 | 0.856 | 0.954 | 0.954 | 0.902 | 0.921 | 0.936 | 0.940 |
| `checked_window` | 0.000 | 0.073 | 0.204 | 0.328 | 0.456 | 0.575 | 0.637 | 0.706 | 0.739 | 0.783 | 0.820 |
| `checked` | 0.000 | 0.046 | 0.092 | 0.160 | 0.222 | 0.277 | 0.329 | 0.384 | 0.416 | 0.450 | 0.482 |
| `told` | 0.000 | 0.595 | 0.767 | 0.846 | 0.893 | 0.901 | 0.908 | 0.920 | 0.934 | 0.940 | 0.949 |
| `window` | 0.000 | 0.595 | 0.767 | 0.846 | 0.893 | 0.901 | 0.889 | 0.901 | 0.920 | 0.919 | 0.924 |
| `table` | 0.000 | 0.007 | 0.014 | 0.024 | 0.033 | 0.040 | 0.048 | 0.056 | 0.064 | 0.072 | 0.080 |

From a damaged one:

| arm | 1,000 | 1,100 | 1,200 | 1,300 | 1,400 | 1,500 | 1,600 | 1,700 | 1,800 | 1,900 | 2,000 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `logged` | 0.010 | 0.023 | 0.228 | 0.357 | 0.498 | 0.724 | 0.817 | 0.830 | 0.869 | 0.878 | 0.929 |
| `plain` | 0.011 | 0.304 | 0.493 | 0.778 | 0.836 | 0.871 | 0.897 | 0.904 | 0.926 | 0.932 | 0.901 |
| `checked_window` | 0.011 | 0.090 | 0.226 | 0.348 | 0.455 | 0.559 | 0.644 | 0.696 | 0.741 | 0.784 | 0.810 |
| `checked` | 0.014 | 0.056 | 0.108 | 0.173 | 0.233 | 0.291 | 0.346 | 0.393 | 0.426 | 0.460 | 0.490 |
| `told` | 0.018 | 0.316 | 0.452 | 0.534 | 0.591 | 0.656 | 0.686 | 0.714 | 0.740 | 0.746 | 0.775 |
| `window` | 0.013 | 0.445 | 0.619 | 0.708 | 0.782 | 0.820 | 0.844 | 0.841 | 0.867 | 0.841 | 0.857 |
| `table` | 0.004 | 0.011 | 0.018 | 0.029 | 0.037 | 0.044 | 0.052 | 0.061 | 0.069 | 0.077 | 0.085 |

- **Without the log the model learns the change at its first ask.** After it, 16
  of the 20 `right` runs of `plain` had nine tenths or more of the changed
  traffic right, and 4 of `logged` (read after the verdicts). The first ask came
  at arrival 1,225 in the median run of both.
- **The log holds the right change back**, as §0's exact repairer had shown: the
  last 500 arrivals are still full of the old policy's silence. From a right
  list `logged` runs behind `checked_window` until arrival 1,300, and ahead from
  1,400 on.
- **`told`, which edits at each notice and has no check, learns sooner than
  either from a right list**, and breaks 0.0371 elsewhere.
- **What `plain` learnt it could lose.** Five of its runs had an ask that lost
  more than a point of the traffic in the changed region, and none of `logged`
  did (after the verdicts). On policy 16 in `right` the first ask moved one rule
  and put all of the changed traffic right. By the last ask those notices had
  been forgotten. It held one new ticket, the model moved the rule back for it,
  and the list decided what it had at the start. It is the one `right` run of
  `plain` that is not above the untouched list.
- **Part of `logged`'s end is its last ask.** The loop asks about whatever still
  waits when the arrivals end. That happened in 9 of its `right` runs, and in
  them the changed traffic right went from 0.701 to 0.888 there (after the
  verdicts). No arrival came after it.

**The arrivals routed right as they came.** The median run's, over the last
1,000 arrivals, and the runs that routed more and fewer than `checked_window`
(chosen after the verdicts):

| arm | `right`: routed right, of 1,000 | more · fewer | `misread`: routed right | more · fewer | `damaged`: routed right | more · fewer |
|---|---|---|---|---|---|---|
| untouched | 913.5 | 0 · 20 | 872 | 4 · 16 | 779.5 | 0 · 20 |
| `logged` | 959 | 13 · 6 | 948.5 | 16 · 4 | 947 | 16 · 4 |
| `plain` | 971.5 | 15 · 5 | 951.5 | 14 · 6 | 941 | 16 · 4 |
| `checked_window` | 952.5 | — | 929.5 | — | 916 | — |
| `checked` | 936 | 1 · 19 | 930.5 | 8 · 10 | 903.5 | 2 · 18 |
| `told` | 949 | 11 · 9 | 907 | 3 · 17 | 892 | 7 · 13 |
| `window` | 949 | 10 · 9 | 871 | 1 · 19 | 844.5 | 4 · 16 |
| `table` | 916 | 0 · 20 | 883.5 | 4 · 16 | 797.5 | 0 · 20 |

**On the way the model gains less than at the end in `right`**: 959 against
952.5 in the median run, with 6 runs below `checked_window`. It waits for its
tenth notice while the free edit acts on each.

### By kind of change

Four policies a kind, so these are small. The median of what the last list
decides right, by traffic, the runs above both free edits, and the lists that
hold the changed rule exactly as the policy has it, or without it where the
policy dropped it. From a right list:

| the changed rule is | untouched | `checked_window` | `checked` | `logged` | above both | rule written | `plain` | above both | rule written |
|---|---|---|---|---|---|---|---|---|---|
| left out | 0.909 | 0.972 | 0.948 | 0.989 | 3 of 4 | 2 | 1.000 | 4 of 4 | 3 |
| narrowed | 0.931 | 0.974 | 0.959 | 0.994 | 4 of 4 | 1 | 0.978 | 2 of 4 | 2 |
| widened | 0.921 | 0.985 | 0.963 | 0.999 | 3 of 4 | 0 | 0.998 | 2 of 4 | 0 |
| another queue | 0.924 | 0.988 | 0.961 | 1.000 | 4 of 4 | 1 | 1.000 | 4 of 4 | 3 |
| moved | 0.887 | 0.988 | 0.946 | 0.992 | 3 of 4 | 0 | 0.998 | 3 of 4 | 0 |

From a damaged one:

| the changed rule is | untouched | `checked_window` | `checked` | `logged` | above both | rule written | `plain` | above both | rule written |
|---|---|---|---|---|---|---|---|---|---|
| left out | 0.819 | 0.949 | 0.929 | 0.972 | 3 of 4 | 1 | 0.964 | 2 of 4 | 1 |
| narrowed | 0.711 | 0.931 | 0.908 | 0.984 | 4 of 4 | 0 | 0.937 | 3 of 4 | 1 |
| widened | 0.822 | 0.950 | 0.941 | 0.988 | 3 of 4 | 1 | 0.935 | 2 of 4 | 0 |
| another queue | 0.807 | 0.941 | 0.916 | 0.994 | 4 of 4 | 1 | 0.972 | 3 of 4 | 1 |
| moved | 0.740 | 0.936 | 0.906 | 0.982 | 3 of 4 | 0 | 0.983 | 4 of 4 | 0 |

- **The model wins in every kind**, and in no kind on fewer than 3 of 4 with its
  log.
- **It repairs by routes of its own.** In `right` `logged` ends exact, deciding
  every ticket as the changed policy, in 7 runs and `plain` in 9, and
  `checked_window` in 2. Only 4 and 8 of the lists hold the changed rule as the
  policy has it. No run of any arm ends exact from a damaged list.

### The asks and the changes

| group | arm | notices heard, median | least · most | asks | second asks | notices a second ask put right | changes made | of them, took a rule out | refused: put nothing right | broke a notice | the log | not valid | rows after an ask |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `right` | `logged` | 20 | 10 · 46 | 49 | 25 | 60 | 94 | 1 | 16 | 7 | 47 | 1 | 108 |
|  | `plain` | 13.5 | 10 · 43 | 41 | 5 | 11 | 69 | 3 | 6 | 1 | — | 0 | 0 |
| `misread` | `logged` | 37 | 20 · 96 | 96 | 42 | 77 | 458 | 6 | 18 | 10 | 52 | 2 | 32 |
|  | `plain` | 43.5 | 20 · 101 | 104 | 27 | 39 | 501 | 5 | 52 | 22 | — | 0 | 22 |
| `damaged` | `logged` | 57.5 | 30 · 119 | 120 | 72 | 174 | 537 | 4 | 37 | 15 | 102 | 1 | 89 |
|  | `plain` | 63.5 | 30 · 99 | 132 | 41 | 52 | 661 | 2 | 74 | 32 | — | 2 | 39 |

- **A run that repairs hears fewer notices.** The median run of `logged` heard
  20, 37 and 57.5 of its 120 in `right`, `misread` and `damaged`.
- **No ask failed**, and every answer held a list of changes.
- **What the log refused.** It refused 201 changes, and 94 of them would have
  put right more traffic than they wronged, by the policy that scores the run:
  30 of 47 in `right`, 55 of 102 in `damaged` and 9 of 52 in `misread`. So under
  the misreading it was mostly right to refuse, and where the policy changed it
  was wrong more often than right.
- **What became of those notices.** Those changes would have put right 420 new
  notices. A later change of the same ask put right 223, and 197 were left to
  their tickets' own rows. That is most of the 229 rows `logged` placed.
- **The rows it left are why its lists are longer**: 37.5 rules in the median
  `right` run, where `plain` ends with 30.
- **The second asks earned their price in `logged`**: 139 of them put right 311
  notices that the first had left. `plain` needed 73, for 102.

### What the log is worth, by group

`MD-g` sums the three groups. Apart, and read after the verdicts:

| group | `logged` above | level | below | median | least | most | mean |
|---|---|---|---|---|---|---|---|
| `right` | 5 | 7 | 8 | 0.0000 | −0.0251 | +0.0760 | +0.0034 |
| `misread` | 16 | 0 | 4 | +0.0052 | −0.0141 | +0.0693 | +0.0108 |
| `damaged` | 14 | 0 | 6 | +0.0152 | −0.0227 | +0.2628 | +0.0344 |
| summed, as `MD-g` | 14 | 0 | 6 | +0.0307 | −0.0334 | +0.3030 | +0.0486 |

- **In `right` it is worth nothing at the end**, and costs the delay above.
  Seven policies tie, six of them exact in both arms.
- **Under the misreading it is better on 16 of 20 policies, by little**, and on
  the damaged lists on 14, by more. Most of the sum on policy 6 is one run of
  `plain`.

### Beside the stand-ins

§0 tried programs in the model's place, on other policies (below). One found a
fault one time in four and otherwise guessed half the time. With the log it
ended above both free edits in 35, 35 and 39 of 40 runs, in `right`, `misread`
and `damaged`, where the model did in 17, 15 and 17 of 20. Without it, in 29, 19
and 17 of 40, where the model did in 15, 12 and 14 of 20 (set side by side after
the verdicts).
- **With the log the model wins no more often than that poor repairer**, which
  is why `MD-a` to `MD-c` say little of it by themselves.
- **Without the log it wins more often than that one** under the misreading and
  on the damaged lists, and about as often on the right ones. The program that
  finds a fault half the time won more often than the model in all three.
- **The policies are others, and they heard every notice.** This says how often
  each wins, and not by how much.

### The rows without the bases whose damage shows

Without policy 4 in the groups that start from its damaged list, and `MD-e`
without policy 12:

| row | policies left | count | line, of 20 |
|---|---|---|---|
| `MD-a` | 20 | 17 | 15 |
| `MD-b` | 19 | 16 | 15 |
| `MD-c` | 19 | 15 | 15 |
| `MD-d` | 20 | 20 | 18 |
| `MD-e` | 19 | 18 | 17 |
| `MD-f` | 19 | 13 | 15 |
| `MD-g` | 19 | 14 | 15 |
| `MD-e`, without policy 12 | 19 | 19 | 17 |

### The calls

| group | arm | attempts | tokens read | written | reasoning | at §2.8's rates | seconds an ask, mean |
|---|---|---|---|---|---|---|---|
| `right` | `logged` | 74 | 322,300 | 698,561 | 673,693 | $0.1730 | 46.6 |
|  | `plain` | 46 | 150,934 | 326,518 | 316,333 | $0.0809 | 33.9 |
| `misread` | `logged` | 138 | 642,294 | 1,475,792 | 1,398,396 | $0.3632 | 50.0 |
|  | `plain` | 132 | 562,767 | 1,639,966 | 1,561,316 | $0.3946 | 57.3 |
| `damaged` | `logged` | 192 | 966,846 | 2,025,535 | 1,926,343 | $0.5036 | 50.7 |
|  | `plain` | 173 | 815,706 | 2,128,600 | 2,023,658 | $0.5172 | 57.7 |

---

## What was seen before the signature

§0 gave these figures, on policies already spent. They are kept here because no
record owned them.

**The free arms on forty policies**, the twenty of `PLAN_DRIFT.md`'s rehearsal
and the twenty of its stage, one run a policy, as this plan's rows would read
them. By traffic, the median with its quartiles, and how many of the 40 runs end
above the untouched list:

| free arm | `right` | above the untouched list | `misread` | above | `damaged` | above |
|---|---|---|---|---|---|---|
| untouched | 0.908 [0.869, 0.938] | — | 0.876 [0.736, 0.923] | — | 0.778 [0.677, 0.840] | — |
| `told` | 0.963 [0.871, 0.995] | 28 | 0.905 [0.871, 0.929] | 23 | 0.893 [0.864, 0.923] | 36 |
| `checked` | 0.948 [0.934, 0.964] | 40 | 0.936 [0.921, 0.952] | 33 | 0.912 [0.883, 0.930] | 40 |
| `checked_window` | 0.979 [0.964, 0.989] | 40 | 0.936 [0.910, 0.950] | 28 | 0.934 [0.920, 0.957] | 40 |
| `table` | 0.913 [0.879, 0.940] | 40 | 0.882 [0.767, 0.931] | 33 | 0.802 [0.724, 0.862] | 40 |

`checked_window` ended above `checked` in all 40 `right` runs, 34 `damaged` ones
and 14 `misread` ones.

**The same free edits on `PLAN_MODEL_EDIT.md`'s sixty bases**, where nothing
changes and the reviewer never errs, beside the lists its model left:

| `PLAN_MODEL_EDIT.md`'s bases | `tens`, recorded | `checked` | `checked_window` | `tens` above both | tied with the better | `each` above both |
|---|---|---|---|---|---|---|
| `unseen` | 0.985 [0.968, 0.994] | 0.968 [0.959, 0.983] | 0.963 [0.947, 0.981] | 17 | 0 | 11 |
| `near` | 1.000 [0.992, 1.000] | 0.986 [0.976, 0.999] | 0.982 [0.972, 1.000] | 13 | 2 | 13 |
| `project` | 0.997 [0.993, 0.999] | 0.982 [0.972, 0.990] | 0.978 [0.965, 0.988] | 19 | 0 | 20 |

**The stand-ins.** In the model's place a program that knows the list the
reviewer speaks for. At each ask, for each rule of that list behind some of the
tickets, it writes the rule back with a given chance. Otherwise it guesses, or
writes nothing. Each figure counts runs of 40, one a policy, and the last column
policies of 40:

| writes a rule back | otherwise guesses | arm | `right`: above both | above the untouched list | `misread`: above both | above the untouched list | `damaged`: above both | `logged` above `plain` |
|---|---|---|---|---|---|---|---|---|
| always | — | `plain` | 38 | 40 | 39 | 36 | 38 |  |
| always | — | `logged` | 38 | 40 | 39 | 36 | 39 | 4, 32 tied |
| half the time | never | `plain` | 38 | 40 | 39 | 36 | 38 |  |
| half the time | never | `logged` | 39 | 40 | 39 | 36 | 39 | 6, 26 tied |
| one time in 4 | never | `plain` | 38 | 40 | 38 | 35 | 38 |  |
| one time in 4 | never | `logged` | 37 | 40 | 38 | 36 | 39 | 11, 16 tied |
| half the time | half the time | `plain` | 37 | 39 | 32 | 33 | 36 |  |
| half the time | half the time | `logged` | 38 | 40 | 38 | 36 | 39 | 25, 4 tied |
| one time in 4 | half the time | `plain` | 29 | 37 | 19 | 28 | 17 |  |
| one time in 4 | half the time | `logged` | 35 | 39 | 35 | 34 | 39 | 33, 0 tied |
| never | half the time | `logged` | 0 | 26 | 2 | 15 | 0 |  |
| never | always | `logged` | 0 | 28 | 0 | 8 | 0 |  |

- **The exact change, handed every time a `right` run was asked**, was made at
  the first ask in 40 of 40 without the log. With it the check refused it at the
  first in 24 of 40, and let it in at the second in 18 and at the third in 6.
- **On those forty, a list that learnt everything the reviewer says ends above
  the untouched one in 36 `misread` runs.**
- **They heard every notice**, with no stop at 120: of the 1,401 runs that
  finished, 99 went past it. 39 more were cut off at 15 seconds of processor
  time, and count as losses.
- **The scoring was tried end to end** on the rehearsal's twenty policies, with
  the program that finds a fault one time in four and otherwise guesses half the
  time. Its rows came out at 16, 20, 18, 19, 17, 11 and 18 of 20, `MD-a` to
  `MD-g`.

---

## What this does not settle

The plan's §12 declared the first eleven before it ran, and nothing here moves
them. The other five came with the record.

1. **Another model, another prompt, another provider.** One of each. The holds
   and the refutations are this model's under these texts.
2. **What the model would do without being told how a list can differ**, or that
   the policy may have changed.
3. **Whether the log helps by what it shows or by what it refuses.**
4. **Another memory**: another window, one for each kind of memory, one that
   empties when a change is noticed, or a model that says which notices are old.
5. **More than one change, a small one or a gradual one**, and a reviewer who
   learns of it late.
6. **A reviewer who errs at scattered tickets**, which `PLAN_DRIFT.md` found the
   dearer kind for the free edit.
7. **A change and a misreading at once.**
8. **What defends a list from a misread rule.** Nothing here does.
9. **What a manual would add**, or what one that kept the old policy would cost.
10. **Lists a loop grows or a model compiles.** These are a true list, or one
    with a few faults a program put in, in one family.
    **[NOTE 2026-12-29] Asked since of lists a loop grew**, by `PLAN_GROWN.md`.
    On the last bases of twelve paid runs `logged`, able there to take several
    rules' places at once, ended above both checked edits on 6 of 12, by traffic
    and before its last ask (`GL-a` refuted). On copies of the hidden policy with
    six damages, as wrong as those lists, it did so on 11 of 12 (`GL-b` holds).
    [`../results_grown/FINDINGS_GROWN.md`](../results_grown/FINDINGS_GROWN.md).
11. **What the channel costs.** To hear half the errors a deployment would have
    to review half of its decisions, with somebody who knows of the change at
    once.
12. **Whether the model needs the log.** `MD-f` and `MD-g` missed by one each.
    These twenty policies are spent for it.
13. ~~**What the last ask is worth.** The record says how much of the changed
    region it taught, and not what the rows would read without it. The sessions'
    records hold what a replay would need.~~ **Read POST-RUN on 2026-12-28**, in
    the section below. Without it `MD-a` would fall below its line.
14. ~~**Why the model unlearns.** One run's last ask undid its whole repair for a
    single ticket. How often a forgotten notice is behind what `plain` broke
    nobody has read.~~ **Read POST-RUN on 2026-12-28**, in the same section.
    Changes that turn a forgotten notice's ticket lost four fifths of it.
15. ~~**How the model came to write the misread rule whole.** The text says that a
    reviewer may misread one. Whether the reasoning ever doubts one nobody has
    read.~~ **Read POST-RUN on 2026-12-28**, in the same section. It hardly ever
    doubts a queue, and where the ticket it doubts can be told, the queue was
    right.
16. **A better way to let the right change in.** The log refused 94 changes that
    would have helped. Showing the model the same counts without refusing, or a
    log that gives way sooner, is another plan.

---

## Why it unlearns, what the last ask is worth, and whether it doubts the reviewer — POST-RUN

**Opened at Sergi's word on 2026-12-28, after the record above.** Its *What this
does not settle* left three things free on the records, its items 13 to 15. This
reading answers them. It spends nothing, moves no signed row and is no
calibration event.

**What was run.** `PYTHONHASHSEED=0 python3 -m model_drift.readings`, on
2026-12-28, from `2bff5d9` with its code clean, on the branch of #390. On `main`
that commit is `bde626b`.
- **`2bff5d9` carries the reading and its expectation**, committed before any
  answer, note or reasoning of policies 5 to 19 was read. Nothing was added to
  the module after it. The record and the hand codes were committed alone, as
  `8aad59f`, which is `21add7f` on `main`.
- **The development set** is the smoke run and policies 0 to 4 of the three
  sessions: 36 runs, 157 asks and 218 rounds. The twelve clauses and their lines
  were written on it, and all twelve held there. **They read policies 5 to 19**,
  90 runs, 45 an arm, but for `E1`, which reads all twenty as the rows do.
- **The record is [`readings.json`](readings.json)**, beside the hand codes it
  reads, [`doubts_by_hand.json`](doubts_by_hand.json). Its five gates passed:
  - every run plays again to its record, round by round;
  - every point an ask loses is owed to a change of that ask;
  - each run's traffic, asks, changes and rows are `score.json`'s;
  - with the last ask in place, the seven rows are `score.json`'s, policy by
    policy;
  - the hand codes are of the sentences found, each once.
- **`git_dirty` is true in both** for the sandbox's placeholders. `code_dirty`
  is false, and the code digest is `ec2bedd79a7780c0`.

What is marked *after the verdicts* was read once the clauses had been, from the
same records.

### How it is read

- **Repaired, and unlearned.** A point is repaired when an ask puts it right and
  the untouched list had it wrong. Behind the repair stand the notices whose
  tickets that change put right. At each later ask they are all remembered, some
  of them, or all forgotten, by the loop's own window. The point is unlearned if
  the ask leaves it wrong. A kind's rate is what the asks unlearned of it over
  what stood of it as they began.
- **A change wrongs a forgotten notice** when it turns a ticket that the list
  decided as that notice said. The check defends every notice still remembered,
  so it would have refused the change had nothing been forgotten. That is read
  one change at a time. It is not the loop that would have run.
- **The last ask** is the one the end of the arrivals makes, with the fewer than
  ten tickets still waiting. Its gain is the traffic its list decides right, less
  what the list before it did.
- **A doubt** is a sentence of a reasoning in which one of a fixed set of phrases
  says that a notice, the reviewer or a ticket may be wrong. Each was then read
  by hand, without knowing the run it came from. It doubts the queue a notice
  names or the reviewer, or what the notice says of the base or the ticket, or
  something else. One reader coded them, who drafted the clauses.

### The clauses

| clause | what it says | line | held out | |
|---|---|---|---|---|
| `U1` | in `plain`, a repair whose notices are forgotten is lost at little more than the rate of one whose notices are remembered | at most 3/2 | 3.04 | fails |
| `U2` | in `plain`, changes that wrong a forgotten notice lose most of what is unlearned (**the bet**) | at least 1/2 | 0.801 | holds |
| `U3` | `logged` loses its repairs at a lower rate than `plain`, in each group | at most 3/4 | 0.056, 0.304, 0.162 | holds |
| `U4` | little of what the last lists decide wrong had been put right before, in each arm | at most 1/4 | 0.078 `logged`, 0.251 `plain` | fails |
| `U5` | in `plain`, the changes that wrong a forgotten notice break as much as they repair, or more | at least 1 | 1.58 | holds |
| `E1` | without the last ask, `MD-a`, `MD-b`, `MD-d` and `MD-e` keep their side | all four | three | fails |
| `E2` | the last ask seldom loses in `right`, and often elsewhere | at most 1/4; at least 1/4 | 1 of 14; 18 of 49 | holds |
| `E3` | under the misreading it gains, on average, a small part of what it gains in `right` | under 1/4 | below zero | holds |
| `D1` | few rounds hold a doubt's phrase | at most 1/8 | 62 of 558 | holds |
| `D2` | few of those sentences doubt the queue or the reviewer | at most 1/5 | 10 of 142 | holds |
| `D3` | in `misread` the rounds say that the policy changed about as often as elsewhere | at least 1/2 | 1.02 | holds |
| `D4` | tickets named wrongly are left to their own rows no more often than the rest | no more often | 2 of 147; 31 of 1,112 | holds |

**Nine hold and three fail.** The drafter trusted `U1` least, and `E1` next to
least with `U5`. `U1` had held on the development set on one policy's weight,
which the expectation says.

### Why it unlearns

**Because the notices behind the repair had left the window, mostly.** The rates,
by what was still remembered, and what was unlearned, summed over the runs in
units of the whole traffic:

| arm | group | remembered | some | forgotten | unlearned | part lost by changes that wrong a forgotten notice |
|---|---|---|---|---|---|---|
| `plain` | `right` | 0 | 0.1617 | 0.1235 | 0.1067 | 1.000 |
| `plain` | `misread` | 0.0177 | 0.0355 | 0.0382 | 0.2683 | 0.703 |
| `plain` | `damaged` | 0.0133 | 0.0439 | 0.0423 | 0.5431 | 0.810 |
| `plain` | all | 0.0145 | 0.0631 | 0.0441 | 0.9180 | 0.801 |
| `logged` | `right` | 0.0056 | 0 | 0.0086 | 0.0057 | 0.846 |
| `logged` | `misread` | 0.0019 | 0 | 0.0134 | 0.0728 | 0.683 |
| `logged` | `damaged` | 0.0030 | 0.0112 | 0.0059 | 0.0781 | 0.713 |
| `logged` | all | 0.0025 | 0.0068 | 0.0082 | 0.1567 | 0.704 |

- **`U1` failed, and the drafter's account with it.** It said that the check
  defends the tickets a repair answered and not the region it put right, so
  remembering a notice would not keep its repair. A forgotten repair was lost at
  three times the rate. The ratio lies between 2.50 and 3.68 leaving any one
  policy out, and `logged` shows about the same gap.
- **`U2` held**, between 0.769 and 0.830 leaving any one policy out.
- **The changes that do it are written for one ticket** (after the verdicts).
  Those that answer a single notice are 547 of `plain`'s 904 changes. They carry
  0.17 of what its changes repaired, and 0.70 of what they unlearned. The largest
  two came at a last ask, each for one ticket, and turned ten and six forgotten
  notices.
- **A memory without an end would have paid in `plain`, and cost in `logged`.**
  In `plain` the 133 changes that wrong a forgotten notice repaired 0.904 and
  broke 1.429: refusing them, one by one, would have left the average run 0.0117
  of the traffic better. In `logged` 63 did, repaired 0.324 and broke 0.142: the
  average run would have been 0.0041 worse (the averages after the verdicts). The
  log had already kept out the harmful ones.
- **`U4` failed by 0.0012**, and sits on its line: between 0.199 and 0.294
  leaving any one policy out. In `right` it is not close. There 0.599 of what
  `plain`'s last lists decide wrong had been put right before.

### What the last ask is worth

Over the twenty policies, by arm and group:

| arm | group | runs with a last ask | its tickets | it loses in | mean gain, by traffic |
|---|---|---|---|---|---|
| `logged` | `right` | 9 | 34 | 0 | +0.0167 |
| `logged` | `misread` | 16 | 74 | 4 | +0.0034 |
| `logged` | `damaged` | 17 | 90 | 4 | +0.0054 |
| `plain` | `right` | 11 | 48 | 1 | +0.0033 |
| `plain` | `misread` | 17 | 68 | 9 | −0.0039 |
| `plain` | `damaged` | 17 | 92 | 9 | −0.0179 |

And the signed rows' counts, of twenty, with the list before the last ask in
place of the last:

| row | line | with it | without it | policies lost | policies won |
|---|---|---|---|---|---|
| `MD-a` | 15 | 17 | 13 | 6, 9, 14, 19 | — |
| `MD-b` | 15 | 17 | 16 | 12 | — |
| `MD-c` | 15 | 15 | 15 | — | — |
| `MD-d` | 18 | 20 | 20 | — | — |
| `MD-e` | 17 | 19 | 18 | 18 | — |
| `MD-f` | 15 | 14 | 15 | 9 | 2, 6 |
| `MD-g` | 15 | 14 | 12 | 1, 10, 16 | 11 |

- **`E1` failed on `MD-a`.** From a right list whose policy changed, four of
  `logged`'s seventeen wins over the free edits were won at an ask that no
  arrival followed. Without it the count falls below the line. The signed row
  holds as signed: §0 reads the last list, and the plan's loop makes that ask.
- **The comparison without it leans against the model.** The free edits act at
  every notice, so nothing waits for them when the arrivals stop. The model then
  still has up to nine tickets unanswered. A list in use always has some waiting.
  The record above already read that surface: over the last 1,000 arrivals
  `logged` routed more right than `checked_window` on 13 of the 20 policies.
- **From a damaged list the win does not need it**: `MD-b` keeps 16.
- **The two thin refutations trade places.** Without the last ask `MD-f` reaches
  its line and `MD-g` moves away from its own. Neither was settled, and this does
  not settle them.
- **With the log the last ask is worth making, and without it, it is a gamble.**
  `plain`'s cost its damaged lists more than it gave them. Leaving the waiting
  tickets their own rows instead gives the same counts in all seven rows.

### Whether it doubts the reviewer

- **It hardly ever does.** Of 142 sentences that doubt something, 118 doubt what
  a notice says of the base: which rule decided the ticket, or where the list
  sends it. The model works out another answer from the list than the one the
  notice gives, and wonders whether the notice is wrong. Ten doubt the queue or
  the reviewer, in 8 of the 558 rounds. The other 14 doubt something else.
- **And where it does, it doubts a notice that is right** (after the verdicts).
  Seven of the ten point at tickets that can be told, and in all seven the queue
  named was the policy's. In one of those asks a ticket had been named wrongly,
  and the doubt fell on another.
- **A misread ticket raises no more doubt than the rest** (after the verdicts).
  In `misread`, 8 of the 74 rounds whose ask held one have a doubt's phrase, and
  15 of the 107 whose ask held none.
- **One round took up the text's warning**, that the reviewer may misread a rule,
  and then wrote every queue its notices named.
- **It says as readily that the policy changed where it had not**: in 58 of
  `misread`'s 181 rounds, and in 118 of the other groups' 377.

So the misread rule was written whole because nothing in the notices looked wrong
to the model. A sentence that says it may happen gave it nothing to tell one
with.

### What it says for a plan

- **Say which list the rows read**, the one the last arrival leaves or one that
  answers what still waits, and give the free arms the same.
- **With the log, do not lengthen the memory of notices as well.** Without the
  log, a memory of the notices a repair rests on is the part `plain` lacks.
- **A change written for one ticket is where a repair is lost.** A check could
  ask more of those than of a change that answers several.
- **A warning is not a defence.** What would let the model tell a misread rule
  from a true one has to be put in front of it.

### What the reading does not settle

1. **Whether it is forgetting or age.** Under one window a forgotten notice is
   also an old one.
2. **What a longer memory would have done.** The changes were read one at a time
   on the lists they met. Another memory would have refused some, the model would
   have answered again, and the lists would have parted. Where the policy moves
   it would also have kept the old policy's notices.
3. **How the lists compare as the arrivals come.** The rows are read here before
   the last ask, and not at each arrival, with what waits at each.
4. **What the phrases miss.** Nobody read by hand the reasonings in which none
   was found, so a doubt in other words is not counted.
5. **One reader, one draw of the channel, one model and one prompt.**

---

## Files

| file | what it is |
|---|---|
| [`smoke.json`](smoke.json) | the smoke run: six runs on `PLAN_EDIT.md`'s policy 0, thirty notices each. No row reads it |
| [`right.json`](right.json), [`misread.json`](misread.json), [`damaged.json`](damaged.json) | the three sessions, forty runs each: every ask with its messages' digest, its answer and reasoning, what became of each change, the digest of every list and the last list whole, and `call_attempts` |
| [`score.json`](score.json) | Stage C: the checks, the seven verdicts with each policy's, the readings of `MD-h`, and every run of every arm |
| [`readings.json`](readings.json) | POST-RUN: three things this record left free. The five gates, the twelve clauses on the development set and on policies 5 to 19, the signed rows without the last ask, every table by arm and group, the codebook, and each run's asks, changes and doubts |
| [`doubts_by_hand.json`](doubts_by_hand.json) | POST-RUN: the hand codes `readings.json` reads, one for each of the 142 held-out sentences, with the protocol |
| `FINDINGS_MODEL_DRIFT.md` | this record |

The code is `model_drift/`: `plan.py`, `material.py`, `texts.py`, `loop.py`,
`gates.py`, `run.py` and `score.py`, with `tests/test_model_drift.py`. The
POST-RUN reading is `model_drift/readings.py`, with
`tests/test_model_drift_readings.py`.

    python3 -m model_drift.run --dry-run               # MD-g1..MD-g4; must pass first
    PYTHONHASHSEED=0 python3 -m model_drift.score      # Stage C: MD-a to MD-g, the readings of MD-h
    PYTHONHASHSEED=0 python3 -m model_drift.readings   # POST-RUN: why it unlearns, the last ask, its doubts
    PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --smoke           # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --session right   # then misread and damaged, in that order
