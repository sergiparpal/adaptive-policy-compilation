# Questions chosen to split the rankings of the loop's own rules — findings

Record opened on December 7, 2026, under [`PLAN_QUESTIONS.md`](../PLAN_QUESTIONS.md).
Sergi signed §0 on 2026-12-07, before any figure below existed, in a commit of
its own: `4167d5a` on the branch of #344, which is `8e5449f` on `main`.
- **The plan, its package, the signature, Stage C, this record, the banner that
  closes the plan and the indexes** reached `main` in #344, merged on
  2026-12-07 at Sergi's word.

**Every hour here is UTC**, as the records keep it. The machine's commits carry
CET, an hour ahead.

The stage's record, [`score.json`](score.json), names in its `_env` the commit
it was written from: `4167d5a`, the signature's commit on the branch of #344.
On `main` that commit is `8e5449f`, with the same subject, `git patch-id
--stable` and tree.
- **Its code digest is `9a525a54ca7d3c2d`, and `code_dirty` is false.** The
  digest reads the code's Python files. The signature's commit changes one line
  of the plan and no code, so the package's last commit computes the same
  digest: `b7c170f` on the branch, `5fa6753` on `main`.
  - **So does the record's own commit**, `90c8ecc` on the branch and `7d3bdb5`
    on `main`.
  - **So does the merge of #344**, `bd2a0fd`. No file the digest reads changed
    from the package's last commit through it.
- **`git_dirty` is true, for files that are not the repository's.** Empty
  placeholder files sat untracked in the repository's root, named `.bashrc`,
  `.gitconfig`, `.claude/` and the like, as in `PLAN_MISSING.md`'s records. No
  module reads them, and no commit staged one.

**This record owns every figure in it.**

**Stage C ran on 2026-12-07 and adjudicated the six signed rows. `QU-c` and
`QU-e` hold, `QU-c` thinly. `QU-a`, `QU-b`, `QU-d` and `QU-f` are refuted.
`QU-g` is reported.** Zero API calls.

- **At the arriving tickets, fifty chosen yes-or-no answers missed each line by
  under a hundredth, in one run.**
  - **L r1.** The top set holds 2 rankings at 0.7553. That is 0.0031 below at
    once's 0.7584 (`QU-a` refuted), and above the declared ranking's 0.7495.
  - **L r2.** 3 rankings at 0.6792: above at once's 0.6252, and 0.0069 below the
    declared ranking's 0.6861 (`QU-b` refuted).
  - **L r3.** 2 rankings at 0.6173, the best ranking's own share, above the
    declared ranking's 0.5987.
- **Choosing beat drawing at fifty, in every run** (`QU-c` holds, thin). The 25
  draws' medians sit at 0.5845, 0.5222 and 0.4569 at their median. In L r1, 4
  of the 25 draws lie above the chosen arm, and in L r2 1. In L r3 none does.
  - **Not at every budget.** At 100 in L r1, 15 of the 25 draws lie above the
    chosen arm's 0.7519.
- **Ten answers pointed the wrong way in L r2** (`QU-d` refuted). Its top set
  holds 15 rankings at 0.3559, below the 0.5285 at which the run's labels
  choose. Every one of them puts `T2_TECHNICAL` first. It decides 0.3019 of the
  keyword half, where the best ranking decides 0.7000. In L r1 and L r3 ten
  answers beat the run's labels: 0.6597 against 0.4470, and 0.5526 against
  0.5302.
- **251 labels at the arriving tickets came within half a point of the best
  ranking** (`QU-e` holds): 0.7759, 0.7082 and 0.6173, against 0.7796, 0.7091
  and 0.6173.
  - **The pool holds the best ranking in every run.** The rankings that decide
    each of its cells as the best ranking does decide the best ranking's share.
  - **The policy's answers at every one of its tickets choose another in L r1
    and L r2**: 3 rankings at 0.7759 and 2 at 0.7082. 251 labels reached those
    shares. The heaviest agreement on the pool is not the best ranking over the
    space, as §6.4 said it need not be.
  - **What the aggregate hides.** In L r1 that top set's median ranking puts
    `ONCALL_ESCALATION` last. It recalls 0.0159 of that queue over the space,
    where the best ranking recalls 0.4667.
- **Asked anywhere, the chosen yes or no did worse than at the arriving
  tickets** (`QU-f` refuted, the bet). It decides 0.7519 in L r1, below at once,
  and 0.6618 in L r2, above it.
  - **At 50 the arrivals' arm decides more, in every run**: 0.7553, 0.6792 and
    0.6173, against 0.7519, 0.6618 and 0.5144.
  - **The space's arm asked a few cells again and again.** Its 251 questions
    fell in 18, 17 and 27 cells, and the arrivals' arm's in 88, 87 and 93.
  - **From 50 questions on, its top set never changed**, in any run.
  - **Drawn over the space, fifty did better.** The draws' median stood at
    0.7565, 0.6653 and 0.5526. In L r1, 10 of the 25 draws lie above at once,
    where the chosen arm does not.
- **From fifty answers on, every chosen top set decides the keyword half as the
  best ranking does.** That holds on either pool and of either kind: 0.8750,
  0.7000 and 0.5000, with `SECURITY_INCIDENT` first in every ranking. What
  separates the arms from the best ranking lies outside the keyword half.
- **The drafter expected `QU-c` and `QU-f` to hold, and the other four to be
  refuted. Its bet was `QU-f`.**
  - **Four of the six came out as expected**: `QU-a`, `QU-b`, `QU-c` and `QU-d`.
  - **`QU-e` held.** Its refutation was the one the drafter trusted most.
  - **The bet failed.**

> **PROVENANCE: PRE-REGISTERED.** `QU-a` to `QU-f` were signed before any of
> their figures existed, and none of their bands was set on a development set.
> **`QU-g` is reported, not adjudicated.** Every figure in it is computed here
> for the first time, except §4's comparators. `QU-g1` reproduced those from
> their records. **Four readings below were chosen after the verdicts**, and
> say so where they are made:
> - the top sets' members read as rankings;
> - their members compared across budgets;
> - the draws counted against at once and against the declared ranking;
> - the rarest queue's recall set beside each share.
>
> They read figures this record holds, and move no verdict. Zero API calls.
>
> **WHAT WAS SEEN BEFORE STAGE C.** §0 declares what the drafter had seen
> before the signature:
> - the documents, the records' published figures, the facts about the
>   material and the code;
> - what writing the package showed. That includes the selections' make-up
>   under two stand-in reviewers that read no truth, each run's first question,
>   which reads no answer, and the stage run end to end on an answer key that
>   is not the policy's.
>
> Between the signature and Stage C nothing was computed. Stage C's console
> printed the checks, the stand-ins' make-up again and the six verdicts with
> their figures. The record was read after it was written.

**Each figure names its surface.**
- **Every row reads the exhaustive space**, 134,400 points: the share of the
  space that a ranking's order decides right on rung 2's engine.
- **`QU-g`** reads the space, split by the keyword. Beside it, it reads the
  corpus's 2,000 arrivals, which are in sample (§6.8), with the asked tickets
  apart where it says so.

**The material is §0's.**
- **The bases** are `PLAN_CORRECTIONS.md`'s three L final bases: 282, 274 and
  273 rules.
- **A candidate** is one of the 40,320 rankings of the eight queues. **Its
  order** is `corrections/hierarchy.py`'s pulled construction of it.
- **A cell** is the contested points that share their undefeated rules. Every
  candidate decides all of a cell alike.
- **The arrivals' pool** is the distinct tickets of the 2,000 arrivals that are
  contested in the base: 1,190, 1,351 and 1,235 tickets, in 549, 584 and 506
  cells.
- **The space's pool** is every contested point: 114,850, 118,830 and 107,950,
  in 1,695, 1,677 and 1,981 cells.
- **Unanimous tickets.** Of the arrivals' tickets, 240, 182 and 269 lie in
  cells where every ranking decides alike, as do 4,025, 3,680 and 4,045 of the
  space's points. No answer there moves one ranking against another.

**The arms are §0's.**
- **The reviewer** answers with the hidden policy's queue at the ticket.
- **The chosen arm** asks the question its selector values most. It reads the
  answers and never the truth.
- **A drawn arm** asks in the order of one seeded shuffle. Its yes or no asks
  only about a queue some ranking decides at its ticket. Each pool and kind has
  25 draws, nested.
- **No arm stopped before 251 questions.**

**The statistic** is the median share over the space of the top set: the
candidates of the highest score. With evenly many, it is the mean of the two
middle ones.

**A run's verdict is *thin*** when its line lies inside the range of its top
set's shares. For `QU-c`, a run is thin when the chosen arm's median lies
inside the range of the 25 draws' medians. A hold is thin when any run it reads
is thin, and a refutation when every run that refutes it is.

---

## What was run

`PYTHONHASHSEED=0 python3 -m questions.score`, on 2026-12-07, from `4167d5a`,
the signature's commit on the branch of #344, `8e5449f` on `main`.
- **It wrote its record at 07:38**, about ten minutes after the signature's
  commit, in 321.5 seconds. The suite inside the first check took 255.2 of them. The
  three runs were then scored in three processes, about 65 seconds each.
- **The record** is [`score.json`](score.json), committed alone as `90c8ecc` on
  the branch of #344. On `main` that commit is `7d3bdb5`, with the same subject
  and `git patch-id --stable`. Zero API calls.

**The blocking checks passed again before anything was written.**
- **`QU-g1`.** The suite is green: 4,469 tests, 5 skipped.
  - The bases are `PLAN_CORRECTIONS.md`'s Stage C bases, and §1's material
    recomputes.
  - Every comparator of §4 that the package computes came back from its
    record, fraction for fraction. That covers the best ranking and its ties,
    the blind quantiles, and the medians by the place of `SECURITY_INCIDENT`.
  - It covers the rankings the labels choose, with their count, quantiles and
    labels right, and the stated, Borda, revealed and Stage C rankings.
  - It covers the declared ranking, from every declaration and from the
    installed votes.
- **`QU-g2`.** Every arm ran under both stand-in reviewers, in every run, pool
  and kind: the declared ranking's and the Borda count's. The selections read no
  truth, in a name or in a string literal.
- **`QU-g3`.** Every pulled order installs, and the cells decide as the orders
  do.
- **`QU-g4`.** One signature line, signed.

---

## The six rows

| row | statistic, over the space | L r1 | L r2 | L r3 | verdict |
|---|---|---|---|---|---|
| `QU-a` | the arrivals' chosen yes or no after 50: the top set's median share, against at once | **0.7553** against 0.7584, below | **0.6792** against 0.6252 | — | **refuted** |
| `QU-b` | the same, against the declared ranking | **0.7553** against 0.7495 | **0.6792** against 0.6861, below | **0.6173** against 0.5987 | **refuted** |
| `QU-c` | the same, against the median of the 25 drawn arms' medians, with the draws' least and most | **0.7553** against 0.5845; 0.3598–0.7582 | **0.6792** against 0.5222; 0.3194–0.6852 | **0.6173** against 0.4569; 0.3541–0.5703 | **holds, thin** |
| `QU-d` | the arrivals' chosen yes or no after 10, against the median of the rankings the run's labels choose | **0.6597** against 0.4470 | **0.3559** against 0.5285, below | **0.5526** against 0.5302, thin | **refuted** |
| `QU-e` | the arrivals' chosen labels after 251, against the best ranking less 0.005 | **0.7759** against 0.7746 | **0.7082** against 0.7041 | **0.6173** against 0.6123 | **holds** |
| `QU-f` | the space's chosen yes or no after 50, against at once | **0.7519** against 0.7584, below | **0.6618** against 0.6252 | — | **refuted** |

`QU-g` is reported, and everything below that is not in the table is its.

**Where each refutation lies.**
- **`QU-a` and `QU-f`** fail in L r1 and hold in L r2. At once sits 0.0212
  below the best ranking in L r1, and 0.0839 below it in L r2.
- **`QU-b`** fails in L r2 alone, by 0.0069.
- **`QU-d`** fails in L r2 alone, by 0.1726.

**One verdict is thin.** `QU-c` holds in every run. In L r1 and L r2 the chosen
arm's median lies inside the draws' range: 4 of the 25 draws lie above it in L
r1, and 1 in L r2. In L r3 it lies above every draw.

**The others are not.**
- **Every top set read at 50 or at 251 has one share.** Its least equals its
  most, so no line lies inside it.
- **`QU-d`'s top sets, at ten questions, spread.** L r1's 53 rankings run from
  0.4535 to 0.7793, L r2's 15 from 0.3485 to 0.3599, and L r3's 50 from 0.4675
  to 0.6173.
- **Only L r3's range holds its line**, 0.5302, and L r3 does not refute the
  row. The refutation rests on L r2, whose whole top set lies below its line.

**The drafter expected `QU-c` and `QU-f` to hold, and `QU-a`, `QU-b`, `QU-d` and
`QU-e` to be refuted.** It trusted `QU-e`'s refutation most, then `QU-b`'s, and
its bet was `QU-f`.
- **Four of the six came out as expected**: `QU-a`, `QU-b`, `QU-c` and `QU-d`.
- **`QU-e`, the refutation it trusted most, held.** In L r3 the arrivals' pool
  never asks where `SECURITY_INCIDENT` parts from `T3_ENGINEERING` or from
  `ACCOUNT_MANAGER`. The label arm reached the best ranking's share there by 50
  questions all the same.
- **The bet failed.** The space's arm fell below at once in L r1, and below the
  arrivals' arm in every run.
- **Two refutations came by another road than the drafter's.**
  - The drafter expected `QU-a` to fail in the keyword half, which the arrivals'
    pool contests at 15 tickets in L r1. The arm decided the keyword half as the
    best ranking does, and fell short outside it.
  - It expected `QU-d` to fail in L r3, whose line lies above the median of the
    rankings that put `SECURITY_INCIDENT` first. `QU-d` held in L r3, thinly,
    and failed in L r2.

That is a fact about this plan, and the scoreboard counts it.

### What the verdicts say

§0 said what each verdict would say. Read against the record:

- **`QU-a` is refuted: in L r1, fifty answers at chosen arriving tickets fall
  0.0031 short of at once.** In L r2 they clear it by 0.0540. The L r1 line sits
  0.0212 below the best ranking, so the top set had to land among the very best
  rankings, and it landed 0.0243 below the best.
- **`QU-b` is refuted: in L r2, the loop's own votes carry more than fifty
  answers find.** The declared ranking decides 0.6861 there, and the answers'
  top set 0.6792. In L r1 and L r3 the answers find more than the votes: 0.0058
  and 0.0186 more.
- **`QU-c` holds, thinly: at the arriving tickets the choice is worth something
  beyond the count.** The chosen arm sits above the draws' median by 0.1708,
  0.1570 and 0.1604. Over the space it is the other way (*Choosing against
  drawing*, below), and no row reads that.
- **`QU-d` is refuted: in L r2 ten answers left the wrong rankings standing, not
  too many.** All 15 put `T2_TECHNICAL` first. §0 had read a refutation as ten
  answers leaving too many rankings standing. What the record shows is fewer
  rankings, all of one wrong kind.
- **`QU-e` holds: the arrivals can find the best ranking, nearly.** In L r3 they
  find it. In L r1 and L r2 the policy's answers at the pool point a little away
  from it, because the policy is no ranking. The pool's ceiling, the best
  ranking's share, shows the pool could have told it apart.
- **`QU-a` and `QU-f` are both refuted.** §0 read that as fifty answers being too
  few, wherever they are asked. That is so in L r1 for the arrivals, chosen or
  drawn: no draw of fifty at the arriving tickets reaches at once there. **Over
  the space the count is not the limit**: 10 of the 25 draws of fifty clear at
  once in L r1. What fell short was the chosen arm, which asked the same cells
  again.

---

## The readings of `QU-g`

### Every arm at every budget

**The chosen arm's top set**: its median share over the space, its least and
most where they differ, and how many rankings it holds.

| run | arm | 10 | 50 | 100 | 251 |
|---|---|---|---|---|---|
| L r1 | arrivals, yes or no | 0.6597 (0.4535–0.7793) · 53 | 0.7553 · 2 | 0.7519 · 2 | 0.7759 · 3 |
| L r1 | arrivals, labels | 0.7386 (0.7172–0.7793) · 22 | 0.7553 · 2 | 0.7519 · 2 | 0.7759 · 3 |
| L r1 | space, yes or no | 0.7462 (0.7113–0.7759) · 40 | 0.7519 · 2 | 0.7519 · 2 | 0.7519 · 2 |
| L r1 | space, labels | 0.7386 (0.7172–0.7793) · 22 | 0.7553 · 2 | 0.7553 · 2 | 0.7553 · 2 |
| L r2 | arrivals, yes or no | 0.3559 (0.3485–0.3599) · 15 | 0.6792 · 3 | 0.7082 · 2 | 0.7082 · 2 |
| L r2 | arrivals, labels | 0.3579 (0.3559–0.3599) · 10 | 0.7082 · 2 | 0.7082 · 2 | 0.7082 · 2 |
| L r2 | space, yes or no | 0.5726 (0.4705–0.6618) · 96 | 0.6618 · 3 | 0.6618 · 3 | 0.6618 · 3 |
| L r2 | space, labels | 0.6603 (0.6573–0.6618) · 15 | 0.6618 · 3 | 0.6618 · 3 | 0.6618 · 3 |
| L r3 | arrivals, yes or no | 0.5526 (0.4675–0.6173) · 50 | 0.6173 · 2 | 0.6173 · 2 | 0.6173 · 2 |
| L r3 | arrivals, labels | 0.6151 · 2 | 0.6173 · 2 | 0.6173 · 2 | 0.6173 · 2 |
| L r3 | space, yes or no | 0.4660 (0.4651–0.4782) · 50 | 0.5144 · 1 | 0.5144 · 1 | 0.5144 · 1 |
| L r3 | space, labels | 0.4696 (0.4650–0.4763) · 33 | 0.5888 · 2 | 0.5888 · 2 | 0.5888 · 2 |

**The 25 draws**: the median of their top sets' medians over the space, and the
least and most of those medians.

| run | arm | 10 | 50 | 100 | 251 |
|---|---|---|---|---|---|
| L r1 | arrivals, yes or no | 0.4510 (0.3513–0.7557) | 0.5845 (0.3598–0.7582) | 0.7571 (0.4546–0.7793) | 0.7759 (0.6807–0.7793) |
| L r1 | arrivals, labels | 0.4661 (0.3642–0.7517) | 0.6109 (0.3856–0.7762) | 0.7558 (0.4546–0.7762) | 0.7759 (0.7306–0.7793) |
| L r1 | space, yes or no | 0.6913 (0.4019–0.7574) | 0.7565 (0.6691–0.7779) | 0.7582 (0.7268–0.7795) | 0.7759 (0.7290–0.7796) |
| L r1 | space, labels | 0.6839 (0.6302–0.7560) | 0.7589 (0.6707–0.7795) | 0.7718 (0.7342–0.7796) | 0.7759 (0.7478–0.7796) |
| L r2 | arrivals, yes or no | 0.3943 (0.2689–0.5856) | 0.5222 (0.3194–0.6852) | 0.5841 (0.3092–0.6856) | 0.6836 (0.3773–0.7082) |
| L r2 | arrivals, labels | 0.3971 (0.3077–0.5483) | 0.5366 (0.3045–0.6752) | 0.6135 (0.3570–0.6887) | 0.6711 (0.3733–0.7082) |
| L r2 | space, yes or no | 0.5733 (0.3879–0.6620) | 0.6653 (0.5751–0.7046) | 0.6876 (0.6098–0.7091) | 0.7068 (0.6778–0.7091) |
| L r2 | space, labels | 0.6326 (0.4731–0.6821) | 0.6792 (0.6314–0.7082) | 0.7046 (0.6317–0.7091) | 0.7082 (0.6826–0.7091) |
| L r3 | arrivals, yes or no | 0.4058 (0.3236–0.5112) | 0.4569 (0.3541–0.5703) | 0.5147 (0.3834–0.5959) | 0.5658 (0.4147–0.6173) |
| L r3 | arrivals, labels | 0.4281 (0.3654–0.5119) | 0.4709 (0.3598–0.5900) | 0.5234 (0.3598–0.5957) | 0.5548 (0.4245–0.6173) |
| L r3 | space, yes or no | 0.4772 (0.3185–0.5540) | 0.5526 (0.4499–0.6068) | 0.5887 (0.4905–0.6162) | 0.6151 (0.5144–0.6173) |
| L r3 | space, labels | 0.5100 (0.3626–0.5955) | 0.6068 (0.5425–0.6162) | 0.6106 (0.5761–0.6173) | 0.6151 (0.5923–0.6173) |

### Choosing against drawing

**How many of the 25 draws' medians lie above the chosen arm's**, and how many
equal it, over the space:

| run | arm | 10 | 50 | 100 | 251 |
|---|---|---|---|---|---|
| L r1 | arrivals, yes or no | 3 above | 4 above | 15 above | 3 above, 13 equal |
| L r1 | arrivals, labels | 1 above | 3 above | 13 above | 4 above, 13 equal |
| L r1 | space, yes or no | 4 above | 16 above | 16 above, 1 equal | 21 above, 2 equal |
| L r1 | space, labels | 7 above | 19 above | 21 above, 2 equal | 23 above |
| L r2 | arrivals, yes or no | 17 above | 1 above | 0 above | 0 above, 2 equal |
| L r2 | arrivals, labels | 23 above | 0 above | 0 above | 0 above, 3 equal |
| L r2 | space, yes or no | 13 above | 13 above, 2 equal | 18 above | 25 above |
| L r2 | space, labels | 6 above | 18 above | 21 above | 25 above |
| L r3 | arrivals, yes or no | 0 above | 0 above | 0 above | 0 above, 1 equal |
| L r3 | arrivals, labels | 0 above | 0 above | 0 above | 0 above, 3 equal |
| L r3 | space, yes or no | 14 above | 19 above | 23 above | 25 above |
| L r3 | space, labels | 20 above | 16 above, 1 equal | 22 above | 25 above |

- **At the arriving tickets, the chosen arm lies above the draws' median at 50
  in every run**, and at 100 and 251 in L r2 and L r3.
  - In L r1 it lies below at 100, where 15 yes-or-no draws and 13 label draws
    lie above it. At 251 it equals the median: 13 draws equal it.
  - At 10 it lies below in L r2, where 17 and 23 draws lie above it.
- **Over the space, the draws' median lies above the chosen arm from 50 on, in
  every run and of either kind.** At 251 at least 21 of the 25 draws lie above
  it.

**Read after the verdicts: how many of the 25 draws lie above at once, and above
the declared ranking.** At once has no line in L r3.

| run | arm | 50: above at once · above the declared | 100 | 251 |
|---|---|---|---|---|
| L r1 | arrivals, yes or no | 0 · 6 | 9 · 16 | 21 · 24 |
| L r1 | arrivals, labels | 3 · 3 | 10 · 14 | 19 · 24 |
| L r1 | space, yes or no | 10 · 16 | 12 · 17 | 18 · 24 |
| L r1 | space, labels | 16 · 21 | 17 · 23 | 23 · 24 |
| L r2 | arrivals, yes or no | 9 · 0 | 12 · 0 | 20 · 9 |
| L r2 | arrivals, labels | 7 · 0 | 9 · 1 | 22 · 7 |
| L r2 | space, yes or no | 19 · 6 | 24 · 14 | 25 · 22 |
| L r2 | space, labels | 25 · 12 | 25 · 15 | 25 · 24 |
| L r3 | arrivals, yes or no | — · 0 | — · 0 | — · 3 |
| L r3 | arrivals, labels | — · 0 | — · 0 | — · 4 |
| L r3 | space, yes or no | — · 3 | — · 9 | — · 17 |
| L r3 | space, labels | — · 14 | — · 20 | — · 23 |

- **At the arriving tickets in L r1, no draw of fifty yes or no clears at
  once.** Over the space, 10 do.
- **In L r2, no draw of fifty at the arriving tickets clears the declared
  ranking**, of either kind. Over the space, 6 yes or no and 12 labels do.

### Where the chosen arm asked

**The selections' make-up**, under the policy, at 10, 50, 100 and 251
questions: distinct cells, questions in the keyword half, questions at a cell
`SECURITY_INCIDENT` contests, and the *yes* among the yes or no.

| run | arm | cells: 10 · 50 · 100 · 251 | keyword half | at a cell `SECURITY_INCIDENT` contests | *yes* |
|---|---|---|---|---|---|
| L r1 | arrivals, yes or no | 9 · 26 · 37 · 88 | 2 · 5 · 10 · 28 | 2 · 5 · 7 · 15 | 4 · 35 · 76 · 188 |
| L r1 | arrivals, labels | 10 · 28 · 46 · 111 | 4 · 7 · 12 · 27 | 4 · 5 · 6 · 12 | — |
| L r1 | space, yes or no | 9 · 17 · 18 · 18 | 3 · 6 · 9 · 17 | 3 · 6 · 9 · 17 | 4 · 38 · 82 · 212 |
| L r1 | space, labels | 10 · 17 · 17 · 17 | 3 · 5 · 10 · 22 | 3 · 5 · 10 · 22 | — |
| L r2 | arrivals, yes or no | 9 · 29 · 49 · 87 | 4 · 7 · 7 · 15 | 3 · 4 · 4 · 12 | 3 · 21 · 48 · 140 |
| L r2 | arrivals, labels | 10 · 41 · 63 · 111 | 3 · 5 · 8 · 14 | 2 · 3 · 6 · 7 | — |
| L r2 | space, yes or no | 10 · 17 · 17 · 17 | 3 · 5 · 5 · 5 | 3 · 5 · 5 · 5 | 3 · 17 · 30 · 69 |
| L r2 | space, labels | 10 · 18 · 18 · 18 | 4 · 4 · 4 · 4 | 4 · 4 · 4 · 4 | — |
| L r3 | arrivals, yes or no | 9 · 25 · 39 · 93 | 2 · 9 · 10 · 34 | 1 · 4 · 4 · 5 | 3 · 28 · 56 · 145 |
| L r3 | arrivals, labels | 10 · 28 · 62 · 111 | 3 · 7 · 7 · 25 | 2 · 4 · 4 · 4 | — |
| L r3 | space, yes or no | 10 · 21 · 23 · 27 | 3 · 6 · 10 · 11 | 2 · 5 · 9 · 10 | 5 · 25 · 53 · 114 |
| L r3 | space, labels | 10 · 26 · 27 · 27 | 3 · 4 · 7 · 14 | 2 · 3 · 6 · 13 | — |

- **The space's arm asks its 251 questions within 17 to 27 cells**, and the
  arrivals' arm within 87 to 111. Under the two stand-ins, §0 had seen the
  space's arm ask within 14 to 19 cells, and declared it before the signature.
  Under the policy it asked within 17 or 18 in L r1 and L r2, and 27 in L r3.
- **The chosen arms ask in the keyword half rarely**: at most 9 of their first
  50 questions, in any run, pool or kind.
- **Read after the verdicts: the space's top sets never change after 50.** Read
  off the members the record keeps, every space arm's top set at 50 is its top
  set at 100 and at 251, in every run and of either kind. At the arriving
  tickets it changes in L r1, and in L r2's yes or no.

**Why the space's arm asks again.** §2.6 values a question by its cell's weight
and by how evenly it splits the committee. Once no question splits the top set,
the committee widens to rankings the answers already put lower, and the
heaviest cells split those. So the arm asks the heaviest cells again, at other
points. §0 declared this before the signature, and §6.6 that a cell asked
again weighs again.
- **In L r1, every answer agrees with the top set.** Its top set contradicts
  none of its 251 answers, so the answers only widen its lead.
- **The arriving tickets cannot be asked so.** A cell holds only the tickets
  that arrived in it, so the arm moves on when they run out.

### The keyword half, and outside it

**Each chosen top set's median share in the keyword half and outside it**, over
the space, and over the 2,000 arrivals, whole and without the asked tickets:

| run | top set | keyword half | outside it | arrivals | arrivals, the asked tickets apart |
|---|---|---|---|---|---|
| L r1 | the best ranking | 0.8750 | 0.6842 | 0.7585 | — |
| L r1 | arrivals, yes or no, 10 | 0.7000 | 0.5838 | 0.6115 | 0.6097, without 9 tickets and 9 arrivals |
| L r1 | arrivals, yes or no, 50 | 0.8750 | 0.6356 | 0.6435 | 0.6384, without 43 tickets and 45 arrivals |
| L r1 | arrivals, yes or no, 251 | 0.8750 | 0.6768 | 0.7345 | 0.7201, without 195 tickets and 210 arrivals |
| L r1 | arrivals, labels, 10 | 0.8750 | 0.6022 | 0.6220 | 0.6201, without 10 tickets and 10 arrivals |
| L r1 | arrivals, labels, 50 | 0.8750 | 0.6356 | 0.6435 | 0.6371, without 50 tickets and 52 arrivals |
| L r1 | arrivals, labels, 251 | 0.8750 | 0.6768 | 0.7345 | 0.7142, without 251 tickets and 268 arrivals |
| L r1 | space, yes or no, 10 | 0.8750 | 0.6175 | 0.6500 | 0.6498, without 1 tickets and 1 arrivals |
| L r1 | space, yes or no, 50 | 0.8750 | 0.6287 | 0.6565 | 0.6562, without 2 tickets and 2 arrivals |
| L r1 | space, yes or no, 251 | 0.8750 | 0.6287 | 0.6565 | 0.6551, without 7 tickets and 8 arrivals |
| L r1 | space, labels, 10 | 0.8750 | 0.6022 | 0.6220 | 0.6218, without 1 tickets and 1 arrivals |
| L r1 | space, labels, 50 | 0.8750 | 0.6356 | 0.6435 | 0.6422, without 7 tickets and 7 arrivals |
| L r1 | space, labels, 251 | 0.8750 | 0.6356 | 0.6435 | 0.6413, without 11 tickets and 12 arrivals |
| L r2 | the best ranking | 0.7000 | 0.7182 | 0.7170 | — |
| L r2 | arrivals, yes or no, 10 | 0.3019 | 0.4099 | 0.6200 | 0.6183, without 9 tickets and 9 arrivals |
| L r2 | arrivals, yes or no, 50 | 0.7000 | 0.6584 | 0.7215 | 0.7205, without 34 tickets and 36 arrivals |
| L r2 | arrivals, yes or no, 251 | 0.7000 | 0.7164 | 0.7300 | 0.7282, without 159 tickets and 164 arrivals |
| L r2 | arrivals, labels, 10 | 0.3019 | 0.4139 | 0.6365 | 0.6352, without 10 tickets and 10 arrivals |
| L r2 | arrivals, labels, 50 | 0.7000 | 0.7164 | 0.7300 | 0.7288, without 50 tickets and 53 arrivals |
| L r2 | arrivals, labels, 251 | 0.7000 | 0.7164 | 0.7300 | 0.7387, without 251 tickets and 270 arrivals |
| L r2 | space, yes or no, 10 | 0.5541 | 0.6138 | 0.6897 | 0.6897, without 0 tickets and 0 arrivals |
| L r2 | space, yes or no, 50 | 0.7000 | 0.6236 | 0.6990 | 0.6985, without 1 tickets and 3 arrivals |
| L r2 | space, yes or no, 251 | 0.7000 | 0.6236 | 0.6990 | 0.6985, without 1 tickets and 3 arrivals |
| L r2 | space, labels, 10 | 0.7000 | 0.6207 | 0.6990 | 0.6990, without 0 tickets and 0 arrivals |
| L r2 | space, labels, 50 | 0.7000 | 0.6236 | 0.6990 | 0.6985, without 1 tickets and 3 arrivals |
| L r2 | space, labels, 251 | 0.7000 | 0.6236 | 0.6990 | 0.6985, without 1 tickets and 3 arrivals |
| L r3 | the best ranking | 0.5000 | 0.7347 | 0.7350 | — |
| L r3 | arrivals, yes or no, 10 | 0.3750 | 0.6847 | 0.6040 | 0.6022, without 9 tickets and 9 arrivals |
| L r3 | arrivals, yes or no, 50 | 0.5000 | 0.7347 | 0.7350 | 0.7355, without 36 tickets and 38 arrivals |
| L r3 | arrivals, yes or no, 251 | 0.5000 | 0.7347 | 0.7350 | 0.7371, without 169 tickets and 182 arrivals |
| L r3 | arrivals, labels, 10 | 0.5000 | 0.7302 | 0.6845 | 0.6829, without 10 tickets and 10 arrivals |
| L r3 | arrivals, labels, 50 | 0.5000 | 0.7347 | 0.7350 | 0.7343, without 50 tickets and 54 arrivals |
| L r3 | arrivals, labels, 251 | 0.5000 | 0.7347 | 0.7350 | 0.7314, without 251 tickets and 276 arrivals |
| L r3 | space, yes or no, 10 | 0.5000 | 0.4321 | 0.6060 | 0.6061, without 2 tickets and 2 arrivals |
| L r3 | space, yes or no, 50 | 0.5000 | 0.5288 | 0.6500 | 0.6503, without 4 tickets and 4 arrivals |
| L r3 | space, yes or no, 251 | 0.5000 | 0.5288 | 0.6500 | 0.6504, without 9 tickets and 9 arrivals |
| L r3 | space, labels, 10 | 0.5000 | 0.4392 | 0.6000 | 0.6001, without 2 tickets and 2 arrivals |
| L r3 | space, labels, 50 | 0.5000 | 0.6777 | 0.6225 | 0.6231, without 5 tickets and 5 arrivals |
| L r3 | space, labels, 251 | 0.5000 | 0.6777 | 0.6225 | 0.6223, without 9 tickets and 9 arrivals |

- **From 50 questions on, every chosen top set decides the keyword half as the
  best ranking does**: 0.8750, 0.7000 and 0.5000. The same holds at 100.
- **Every ranking in those top sets puts `SECURITY_INCIDENT` first**, at 50, 100
  and 251, in every run, pool and kind.
- **At ten questions, the arrivals' yes or no does not yet.** It decides 0.7000,
  0.3019 and 0.3750 of the keyword half.
- **Outside the keyword half, the arms fall short**, but for the arrivals' arm
  in L r3. At 50 the arrivals' yes or no decides 0.6356, 0.6584 and 0.7347
  there, and the space's 0.6287, 0.6236 and 0.5288. The best ranking decides
  0.6842, 0.7182 and 0.7347.
- **On the arrivals, which are in sample, the asked tickets barely move the
  share.** Leaving them out moves no top set's median by more than 0.0203.

### What the top sets hold, and what they contradict

**At ten questions**, how many of each top set's rankings put
`SECURITY_INCIDENT` first, and `ACCOUNT_MANAGER` above `T3_ENGINEERING`:

| run | arm | rankings | `SECURITY_INCIDENT` first | `ACCOUNT_MANAGER` above `T3_ENGINEERING` |
|---|---|---|---|---|
| L r1 | arrivals, yes or no | 53 | 22 | 53 |
| L r1 | arrivals, labels | 22 | 22 | 22 |
| L r1 | space, yes or no | 40 | 40 | 40 |
| L r1 | space, labels | 22 | 22 | 22 |
| L r2 | arrivals, yes or no | 15 | 0 | 12 |
| L r2 | arrivals, labels | 10 | 0 | 8 |
| L r2 | space, yes or no | 96 | 42 | 96 |
| L r2 | space, labels | 15 | 15 | 15 |
| L r3 | arrivals, yes or no | 50 | 18 | 50 |
| L r3 | arrivals, labels | 2 | 2 | 2 |
| L r3 | space, yes or no | 50 | 50 | 28 |
| L r3 | space, labels | 33 | 33 | 0 |

- **By 50 every top set holds both**, except L r3's space yes or no. Its one
  ranking puts `T3_ENGINEERING` above `ACCOUNT_MANAGER`, the pair that carries
  most of what the declared ranking lacks
  ([`results_corrections/FINDINGS_CORRECTIONS.md`](../results_corrections/FINDINGS_CORRECTIONS.md),
  *What the rest of what the declared ranking lacks is*).
- **Read after the verdicts: L r2's ten answers.** Read off the members the
  record keeps, all 15 rankings of the arrivals' yes or no at 10 put
  `T2_TECHNICAL` first. So do the 10 of the arrivals' labels. Both place
  `ONCALL_ESCALATION` third.

**The answers each top set contradicts**, §6.5's alarm: how many of its answers
it decides otherwise, and their cells' weight, of the weight asked.

| run | arm | 50: answers · weight | 100 | 251 |
|---|---|---|---|---|
| L r1 | arrivals, yes or no | 6 of 50 · 1,515 of 14,665 | 9 of 100 · 2,940 of 24,455 | 29 of 251 · 7,170 of 50,745 |
| L r1 | arrivals, labels | 6 of 50 · 1,515 of 14,315 | 12 of 100 · 3,210 of 22,280 | 34 of 251 · 7,730 of 47,415 |
| L r1 | space, yes or no | 0 of 50 · 0 of 15,685 | 0 of 100 · 0 of 27,965 | 0 of 251 · 0 of 65,045 |
| L r1 | space, labels | 1 of 50 · 240 of 15,355 | 1 of 100 · 240 of 29,460 | 1 of 251 · 240 of 69,515 |
| L r2 | arrivals, yes or no | 9 of 50 · 1,460 of 9,350 | 21 of 100 · 2,295 of 12,640 | 61 of 251 · 4,610 of 32,595 |
| L r2 | arrivals, labels | 12 of 50 · 1,300 of 7,340 | 23 of 100 · 2,140 of 13,535 | 82 of 251 · 6,015 of 28,025 |
| L r2 | space, yes or no | 9 of 50 · 1,980 of 11,940 | 27 of 100 · 5,940 of 24,240 | 83 of 251 · 18,260 of 61,360 |
| L r2 | space, labels | 19 of 50 · 4,280 of 13,220 | 49 of 100 · 10,880 of 26,220 | 138 of 251 · 30,460 of 65,640 |
| L r3 | arrivals, yes or no | 9 of 50 · 1,015 of 11,207 | 18 of 100 · 2,110 of 18,481 | 52 of 251 · 5,252 of 39,170 |
| L r3 | arrivals, labels | 12 of 50 · 1,475 of 9,473 | 37 of 100 · 2,572 of 13,394 | 64 of 251 · 7,202 of 36,068 |
| L r3 | space, yes or no | 5 of 50 · 1,301 of 13,676 | 7 of 100 · 1,483 of 25,002 | 82 of 251 · 6,068 of 37,695 |
| L r3 | space, labels | 8 of 50 · 2,101 of 12,088 | 8 of 100 · 2,101 of 24,713 | 8 of 251 · 2,101 of 62,128 |

- **At the arriving tickets every top set contradicts some answers**, a tenth to
  a third of them by 251. The policy is no ranking.
- **In L r1, the space's yes or no contradicts none**, and its labels one, at
  every budget from 50.
- **Where the space's arm asks a cell again, it can contradict much more.** L
  r2's labels contradict 138 of 251, and L r3's yes or no 82. A cell asked
  again at another point can carry another queue.

### The headroom

| run | the best ranking · tied | the pool's ceiling · rankings | the whole pool labelled · rankings | answers it contradicts | the run's labels, weighted · rankings |
|---|---|---|---|---|---|
| L r1 | 0.7796 · 2 | 0.7796 · 2 | 0.7759 · 3 | 377 of 1,190 | 0.6547 (0.4386–0.7519) · 26 |
| L r2 | 0.7091 · 3 | 0.7091 · 3 | 0.7082 · 2 | 469 of 1,351 | 0.5965 (0.5525–0.6406) · 6 |
| L r3 | 0.6173 · 2 | 0.6173 · 2 | 0.6173 · 2 | 405 of 1,235 | 0.5302 (0.4599–0.5801) · 60 |

- **The pool's ceiling** is the rankings that decide every pool cell as the
  best ranking does. In every run it decides the best ranking's share, with as
  many rankings as tie at it. So the arriving tickets could have told the best
  ranking apart.
- **The whole pool labelled** is the top set after a label at every one of its
  tickets. In L r1 and L r2 it falls 0.0037 and 0.0009 below the best. In L r3
  it is the best. It contradicts 377, 469 and 405 of the labels.
- **The run's labels, weighted as the questions are**, choose 26, 6 and 60
  rankings at a median of 0.6547, 0.5965 and 0.5302. Counted one a label,
  `corrections/hierarchy.py` read 0.4470, 0.5285 and 0.5302.
  - The weighting lifts L r1 and L r2. It leaves L r3 where it was.
  - **`QU-d`'s verdict does not move under it.** Ten answers decide more than
    the weighted labels in L r1 and L r3, 0.6597 and 0.5526, and less in L r2,
    0.3559.

### The rankings

**The median ranking of a few top sets**, beside the best ranking and
`PLAN_RANKED.md`'s last. The queues are shortened: `SEC` is
`SECURITY_INCIDENT`, `ONC` `ONCALL_ESCALATION`, `BILL` `BILLING_SPECIALIST`,
`AM` `ACCOUNT_MANAGER`, `SSD` `SELF_SERVICE_DEFLECT`, and `T1`, `T2` and `T3`
the three tiers.

| run | top set | its median ranking | share |
|---|---|---|---|
| L r1 | the best ranking | SEC > BILL > ONC > AM > T3 > T2 > SSD > T1 | 0.7796 |
| L r1 | the whole pool labelled | SEC > BILL > AM > T3 > T2 > T1 > SSD > ONC | 0.7759 |
| L r1 | arrivals, yes or no, 10 | BILL > SEC > ONC > AM > T1 > T3 > T2 > SSD | 0.6597 |
| L r1 | arrivals, yes or no, 50 | SEC > BILL > ONC > AM > T3 > T1 > T2 > SSD | 0.7553 |
| L r1 | space, yes or no, 10 | SEC > BILL > AM > T1 > T3 > T2 > SSD > ONC | 0.7438 |
| L r1 | space, yes or no, 50 | SEC > BILL > AM > T3 > T1 > T2 > ONC > SSD | 0.7519 |
| L r1 | `PLAN_RANKED.md`'s last ranking | SEC > ONC > T3 > AM > T2 > BILL > SSD > T1 | 0.7538 |
| L r2 | the best ranking | SEC > ONC > AM > T3 > BILL > SSD > T2 > T1 | 0.7091 |
| L r2 | the whole pool labelled | SEC > BILL > ONC > AM > T3 > SSD > T2 > T1 | 0.7082 |
| L r2 | arrivals, yes or no, 10 | T2 > SEC > ONC > AM > BILL > T1 > T3 > SSD | 0.3559 |
| L r2 | arrivals, yes or no, 50 | SEC > AM > BILL > ONC > SSD > T3 > T2 > T1 | 0.6792 |
| L r2 | space, yes or no, 10 | AM > SEC > BILL > T2 > SSD > ONC > T3 > T1 | 0.5722 |
| L r2 | space, yes or no, 50 | SEC > AM > BILL > SSD > T2 > ONC > T1 > T3 | 0.6618 |
| L r2 | `PLAN_RANKED.md`'s last ranking | SEC > ONC > T3 > AM > T2 > BILL > SSD > T1 | 0.6689 |
| L r3 | the best ranking | SEC > ONC > AM > T3 > BILL > T2 > SSD > T1 | 0.6173 |
| L r3 | the whole pool labelled | SEC > ONC > AM > T3 > BILL > T2 > SSD > T1 | 0.6173 |
| L r3 | arrivals, yes or no, 10 | ONC > SEC > AM > T3 > BILL > T2 > T1 > SSD | 0.5526 |
| L r3 | arrivals, yes or no, 50 | SEC > ONC > AM > T3 > BILL > T2 > SSD > T1 | 0.6173 |
| L r3 | space, yes or no, 10 | SEC > T2 > ONC > BILL > T3 > T1 > AM > SSD | 0.4660 |
| L r3 | space, yes or no, 50 | SEC > T3 > T2 > ONC > AM > BILL > T1 > SSD | 0.5144 |
| L r3 | `PLAN_RANKED.md`'s last ranking | SEC > ONC > T3 > AM > T2 > BILL > SSD > T1 | 0.5984 |

### The rarest queues

**Read after the verdicts beside the shares: each queue's recall over the
space** under a few top sets' median ranking. The record keeps every chosen top
set's at every budget. The pool's ceiling's median ranking decides the best
ranking's share; in L r1 and L r3 it is the best ranking.

| run | median ranking of | share | SEC | ONC | T3 | AM | BILL | T2 | SSD | T1 |
|---|---|---|---|---|---|---|---|---|---|---|
| L r1 | the pool's ceiling | 0.7796 | 0.8333 | 0.4667 | 0.4352 | 0.8321 | 0.7018 | 0.8663 | 0.6977 | 0.5728 |
| L r1 | the whole pool labelled | 0.7759 | 0.8333 | 0.0159 | 0.6259 | 0.8321 | 0.7018 | 0.8886 | 0.5709 | 0.6695 |
| L r1 | arrivals, yes or no, 50 | 0.7553 | 0.8333 | 0.4667 | 0.4352 | 0.8321 | 0.7018 | 0.7947 | 0.3756 | 0.7155 |
| L r1 | arrivals, labels, 251 | 0.7759 | 0.8333 | 0.0159 | 0.6259 | 0.8321 | 0.7018 | 0.8886 | 0.5709 | 0.6695 |
| L r1 | space, yes or no, 50 | 0.7519 | 0.8333 | 0.0159 | 0.6259 | 0.8321 | 0.7018 | 0.8170 | 0.3756 | 0.7155 |
| L r1 | space, labels, 50 | 0.7553 | 0.8333 | 0.4667 | 0.4352 | 0.8321 | 0.7018 | 0.7947 | 0.3756 | 0.7155 |
| L r1 | `PLAN_RANKED.md`'s last ranking | 0.7538 | 0.8333 | 0.4667 | 0.4499 | 0.7226 | 0.4225 | 0.8696 | 0.6977 | 0.5728 |
| L r2 | the pool's ceiling | 0.7091 | 0.6667 | 0.8667 | 0.7335 | 0.9562 | 0.6667 | 0.6291 | 0.9593 | 0.5249 |
| L r2 | the whole pool labelled | 0.7082 | 0.6667 | 0.7333 | 0.6822 | 0.8066 | 0.9474 | 0.6748 | 0.9593 | 0.5249 |
| L r2 | arrivals, yes or no, 50 | 0.6792 | 0.6667 | 0.1302 | 0.6039 | 0.9562 | 0.6667 | 0.6748 | 0.9593 | 0.5249 |
| L r2 | arrivals, labels, 251 | 0.7082 | 0.6667 | 0.7333 | 0.6822 | 0.8066 | 0.9474 | 0.6748 | 0.9593 | 0.5249 |
| L r2 | space, yes or no, 50 | 0.6618 | 0.6667 | 0.0540 | 0.0905 | 0.9562 | 0.6667 | 0.7386 | 0.9593 | 0.5249 |
| L r2 | space, labels, 50 | 0.6618 | 0.6667 | 0.0540 | 0.0905 | 0.9562 | 0.6667 | 0.7386 | 0.9593 | 0.5249 |
| L r2 | `PLAN_RANKED.md`'s last ranking | 0.6689 | 0.6667 | 0.8667 | 0.7751 | 0.7591 | 0.3596 | 0.6898 | 0.4000 | 0.4808 |
| L r3 | the pool's ceiling | 0.6173 | 0.3333 | 0.7833 | 0.7139 | 0.8929 | 0.2865 | 0.9154 | 0.4500 | 0.6140 |
| L r3 | the whole pool labelled | 0.6173 | 0.3333 | 0.7833 | 0.7139 | 0.8929 | 0.2865 | 0.9154 | 0.4500 | 0.6140 |
| L r3 | arrivals, yes or no, 50 | 0.6173 | 0.3333 | 0.7833 | 0.7139 | 0.8929 | 0.2865 | 0.9154 | 0.4500 | 0.6140 |
| L r3 | arrivals, labels, 251 | 0.6173 | 0.3333 | 0.7833 | 0.7139 | 0.8929 | 0.2865 | 0.9154 | 0.4500 | 0.6140 |
| L r3 | space, yes or no, 50 | 0.5144 | 0.3333 | 0.3333 | 0.8386 | 0.1700 | 0.1491 | 0.9485 | 0.2860 | 0.6705 |
| L r3 | space, labels, 50 | 0.5888 | 0.3333 | 0.7833 | 0.7139 | 0.8929 | 0.2865 | 0.7643 | 0.8607 | 0.6054 |
| L r3 | `PLAN_RANKED.md`'s last ranking | 0.5984 | 0.3333 | 0.7833 | 0.7433 | 0.7810 | 0.1491 | 0.9154 | 0.4500 | 0.6140 |

- **`SECURITY_INCIDENT`'s recall does not move.** Every ranking here puts it
  first, and its recall is 0.8333, 0.6667 and 0.3333 throughout.
- **`ONCALL_ESCALATION`'s moves with its place, and a share near the best can
  hide it.**
  - In L r1 the 251 labels decide 0.7759, within half a point of the best, and
    their median ranking puts the queue last. It recalls 0.0159 of it, where the
    best ranking recalls 0.4667.
  - Read off the members the record keeps, the top set's three rankings put the
    queue sixth, seventh and eighth.
  - L r1's space yes or no recalls the same 0.0159. L r2's space arms recall
    0.0540, and L r2's arrivals' yes or no at 50 recalls 0.1302.
- **No row reads a queue's recall.** `QU-e` holds on a share. §0 asked for the
  recall in `QU-g`, not in a band.

### One ranking out of each top set

**The ranking the declared votes prefer, out of each top set at ten questions**,
read on both surfaces:

| run | arm, at 10 | the top set: least–most · rankings | the declared votes' pick | keyword half | outside it | arrivals |
|---|---|---|---|---|---|---|
| L r1 | arrivals, yes or no | 0.4535–0.7793 · 53 | 0.7793 | 0.8750 | 0.6836 | 0.7215 |
| L r1 | arrivals, labels | 0.7172–0.7793 · 22 | 0.7793 | 0.8750 | 0.6836 | 0.7215 |
| L r1 | space, yes or no | 0.7113–0.7759 · 40 | 0.7728 | 0.8750 | 0.6705 | 0.7340 |
| L r1 | space, labels | 0.7172–0.7793 · 22 | 0.7793 | 0.8750 | 0.6836 | 0.7215 |
| L r2 | arrivals, yes or no | 0.3485–0.3599 · 15 | 0.3599 | 0.3019 | 0.4179 | 0.6530 |
| L r2 | arrivals, labels | 0.3559–0.3599 · 10 | 0.3599 | 0.3019 | 0.4179 | 0.6530 |
| L r2 | space, yes or no | 0.4705–0.6618 · 96 | 0.6603 | 0.7000 | 0.6207 | 0.7155 |
| L r2 | space, labels | 0.6573–0.6618 · 15 | 0.6603 | 0.7000 | 0.6207 | 0.7155 |
| L r3 | arrivals, yes or no | 0.4675–0.6173 · 50 | 0.6173 | 0.5000 | 0.7347 | 0.7350 |
| L r3 | arrivals, labels | 0.6151–0.6151 · 2 | 0.6151 | 0.5000 | 0.7302 | 0.6845 |
| L r3 | space, yes or no | 0.4651–0.4782 · 50 | 0.4782 | 0.5000 | 0.4563 | 0.6060 |
| L r3 | space, labels | 0.4650–0.4763 · 33 | 0.4763 | 0.5000 | 0.4527 | 0.6030 |

- **At ten answers, the loop's votes pick well inside the top set where it
  holds good rankings.**
  - In L r1 the pick from the arrivals' 53 rankings decides 0.7793: above at
    once, and 0.0003 below the best.
  - In L r3 the pick from 50 decides 0.6173, the best ranking's share.
- **Where the top set holds none, the votes cannot help.** In L r2 the pick
  from 15 rankings, every one with `T2_TECHNICAL` first, decides 0.3599.
- **From 50 questions on every top set has one share**, so the pick decides it.

### Beside the rankings on record

**`PLAN_RANKED.md`'s last ranking**, read on these bases for the first time,
beside §4's comparators and the arrivals' arms at 50:

| figure, over the space | L r1 | L r2 | L r3 |
|---|---|---|---|
| at once (`CR-d`) | 0.7584 | 0.6252 | 0.7725 |
| the best ranking | 0.7796 | 0.7091 | 0.6173 |
| the declared ranking | 0.7495 | 0.6861 | 0.5987 |
| the rankings the run's labels choose, median | 0.4470 | 0.5285 | 0.5302 |
| `PLAN_RANKED.md`'s last ranking | 0.7538 | 0.6689 | 0.5984 |
| the arrivals' chosen yes or no, after 50 | 0.7553 | 0.6792 | 0.6173 |
| the arrivals' chosen labels, after 50 | 0.7553 | 0.7082 | 0.6173 |

- **`PLAN_RANKED.md`'s last ranking decides 0.7538, 0.6689 and 0.5984.** It is
  below at once in L r1 and above it in L r2. It is below the declared ranking
  in L r2 and L r3.
- **It is below fifty chosen answers at the arriving tickets in every run.**
- **It puts `T3_ENGINEERING` above `ACCOUNT_MANAGER`, as the declared ranking
  does in every run**, and `BILLING_SPECIALIST` sixth. The arrivals' arms at 50
  put `ACCOUNT_MANAGER` above `T3_ENGINEERING`, and `BILLING_SPECIALIST`
  higher.

---

## What this does not settle

- **Whether a selector that does not ask a cell again finds more over the
  space.** The space's chosen arm spent most of its budget on cells it had
  asked, and drawing beat it. A selector that values a question by the
  unasked part of its cell, or stops when its top set cannot be split, is not
  run. Free.
- **Why L r2's first ten answers put `T2_TECHNICAL` first.** The record keeps
  every question and answer, and counts the queues contesting the asked
  tickets, but not which queues contest each cell. Free.
- **Whether a ranking chosen by answers keeps the rarest queue.** No row reads
  a queue's recall, and a top set within half a point of the best lost
  `ONCALL_ESCALATION` in L r1. A plan that bands a share near the best should
  band the rarest queue's recall beside it. Free.
- **Whether answers and the loop's votes compose.** At ten answers the
  declared votes picked near the best inside the top set in two runs of three.
  No row reads that. Free.
- **What §11 of the plan declared**, none of which ran:
  - a reviewer who errs, and what an answer costs;
  - the model as reviewer;
  - questions asked while the base grows, in the loop;
  - the second lever, each rule nested in a rule of another queue;
  - a generator of repairs;
  - other classes of order;
  - other bases.

---

## Files

| file | what it is |
|---|---|
| [`score.json`](score.json) | Stage C: the checks, the six verdicts and `QU-g`. For each run, every arm at every budget with its 25 draws, the questions the chosen arms asked, the headroom, the run's labels weighted, `PLAN_RANKED.md`'s last ranking, and §4's comparators |
| `FINDINGS_QUESTIONS.md` | this record |

The code is `questions/`: `plan.py`, `candidates.py`, `select.py`, `gates.py`
and `score.py`, with `tests/test_questions.py`.

    python3 -m questions.score --dry-run              # QU-g1..QU-g3; must pass first
    PYTHONHASHSEED=0 python3 -m questions.score       # Stage C, free
