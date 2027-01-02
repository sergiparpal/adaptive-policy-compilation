# The founding question — whether a loop can compile a policy from a model's rules

**What this is.** The write-up of the threads that asked the project's founding
question on an engine that can hold the answer: **does a language model's rule get
reused, or does it memorise one case?** It runs from
[`PLAN_REUSE.md`](PLAN_REUSE.md), closed 2026-09-30, to
[`PLAN_GROWN.md`](PLAN_GROWN.md), closed 2026-12-29. That is 43 threads, each signed
before its figures existed, and this document reads them as one result.

**What this is not.** It **owns no figure.** Every number below names the record
that owns it and the **surface** it was measured on, and, where an order is scored
on rung 3's machine, the **pool**. §15 says what those words mean. Where this
document and a record disagree, the record wins. Nothing here was measured for it.

**What was read first.** The three documents that read the records:
[`ARBITRATION_REPORT.md`](ARBITRATION_REPORT.md),
[`CHAT_SUMMARY.md`](CHAT_SUMMARY.md) with its errata, and
[`EXTERNAL_REVIEW.md`](EXTERNAL_REVIEW.md). And
[`PAIRWISE_WRITEUP.md`](PAIRWISE_WRITEUP.md), which does for the pairwise question
what this one does for the loop. Three threads that closed in the same months are
not here. `PLAN_PRIMACY.md` and `PLAN_WHY.md` read the pairwise answers, and
`PLAN_BOUND.md` reads rung 3's bound.

**How the verdicts are cited.** A row's name is its thread and a letter, as in
`U-a`. *Thin* means that one run, one policy or one answer would turn the verdict;
each plan says which. *The bet* marks the row whose verdict the plan's drafter staked
before the signature. A bet can be on a refutation: `ED-a`'s and `GL-a`'s were, and
came out so. *POST-RUN* means a reading made after the verdicts, by someone who had
seen them.

---

## 0. The result, in one page

The design is simple. A cheap symbolic engine decides the tickets its rules cover.
When it cannot decide one, it asks a language model, which answers and writes a
rule. Next time the engine decides alone. The hope was that the calls would fall and
the answers would hold.

> **The calls fall. The answers do not hold. The rules are reused, and most of what
> they get wrong was wrong when they were written. Handed the policy as text, the
> same model writes all of it in one answer. So what the loop lacks is not
> knowledge. It lacks a way to hear where its rules decide wrongly, an order for the
> rules it writes, and a way to keep what it is told.**

**The rules are reused.** A median 0.7381 of them decide at least one later ticket,
where copying tickets whole reaches 0.1176 (`U-a` holds). **And they are mostly
wrong.** Of the tickets the engine decides wrongly with nobody asked, 0.6024 fall to
rules whose queue was wrong at birth (`U-c` holds). Corpus,
[`FINDINGS_REUSE.md`](results_reuse/FINDINGS_REUSE.md).

**The model can write the policy.** Given its 29 rules as text and asked once, it
writes a base that decides 1.0000 of the case space (`G-a` holds). Given the same
text inside the loop, its bases decide a median 0.3778 (`G-d` holds). Space,
[`FINDINGS_MANUAL.md`](results_manual/FINDINGS_MANUAL.md).

**Reasoning applies the policy, and hearing of errors compiles it.** Those loops ran
with the model's reasoning off. With it on, and asked only where no rule decides,
the loop reaches 0.4614 of the space. Asked also where its base decided wrongly, it
reaches 0.9601 (`RL-c` holds). Space, medians of three runs,
[`FINDINGS_REASONED_LOOP.md`](results_reasoned_loop/FINDINGS_REASONED_LOOP.md).

**Without the policy, corrections alone do not teach it.** Handed the true queue at
each reported error and no rules, the loop decides 0.5618 of the space. The same
model, given the same corrections at once, writes a base 0.2031 above it
(`CR-d` holds). Space,
[`FINDINGS_CORRECTIONS.md`](results_corrections/FINDINGS_CORRECTIONS.md).

**And as a repairer the model earns its calls on some lists and not on others.** On
lists a program had damaged it beat two free repairs on 17 and on 19 of 20 policies
(`ME-a`, `ME-b` hold)
([`FINDINGS_MODEL_EDIT.md`](results_model_edit/FINDINGS_MODEL_EDIT.md)). On lists
this project's loops had grown it beat the free edits on 6 of 12
(`GL-a` refuted, the bet) ([`FINDINGS_GROWN.md`](results_grown/FINDINGS_GROWN.md)).
Traffic, both.

**What this does not say.** It is one hidden policy, one corpus and, inside the
loop, one model. The trigger that compiled the policy read the truth. §14 has the
rest.

---

## 1. The question, and why it needed a second engine

The question was signed on 2026-08-05 in [`PREDICTION.md`](PREDICTION.md), with a
line for each answer. **It could not be read then.** Rung 1's engine broke ties by
counting conditions, and handed the true policy it decided only 0.5875 of the corpus
rightly ([`results/FINDINGS.md`](results/FINDINGS.md)). Its reuse of 0.158 measured
the arbitration: 594 of its 632 escalations were conflicts between rules
([`PREDICTION.md`](PREDICTION.md)).

**Rung 2 replaced the engine.** A rule strictly inside another beats it, and any
other pair is ordered only by a priority somebody declares. Handed the true policy,
that engine scores 1.0000 on the corpus and over the space, with no conflict
([`FINDINGS2.md`](results2/FINDINGS2.md)). Why counting conditions cannot recover a
policy written in layers is in [`ARBITRATION_REPORT.md`](ARBITRATION_REPORT.md) §4.
It is a known result, and it is not derived again here.

**So `PLAN_REUSE.md` asked the question again**, on an engine that could have scored
full marks, at the length it was posed for: 2,000 tickets, three runs.

---

## 2. What was asked, in seven steps

| step | what it asked | threads |
|---|---|---|
| the question itself | are the rules reused, and does a rule decide as the model would | `U`, `F` |
| the screen | what showing the model its own compiled rules does to its answer | `V`, `X` |
| the order | does the model order its rules, and what would labels buy | `W`, `E`, `O`, `K`, `M`, `T`, `J`, `N`, `Z` |
| the policy as text | is it knowledge the loop lacks, and what applies it | `G`, `QA`, `FM`, `RR` |
| the trigger and the prompt | when to ask, what to place, what to say | `RL`, `CH`, `PL`, `WR`, `HV`, `CA`, `IM`, `DE`, `RP`, `DF`, `MS` |
| corrections in place of the policy | can the loop learn from true queues, and can answers fix it | `CR`, `RK`, `QU`, `NE`, `ER`, `AG`, `RV`, `FA` |
| the loop as a repairer | starting from a whole list, what does a model add at a reported error | `HD`, `ED`, `ME`, `SC`, `DR`, `MD`, `GL` |

§13 gives each thread's rows and its record.

---

## 3. The rules are reused, and they are wrong from birth

**Reused, and not by memorising.** A rule counts as reused when it decides at least
one ticket after the one it was written for. The three runs gave 0.5323, 0.8387 and
0.7381, against a line of 0.30 that had been signed in August (`U-a` holds). The
corpus repeats some tickets, and rules that copy their ticket whole reach 0.1176
from that alone. **The calls fall early**: the first 200 tickets escalate at 0.18,
0.14 and 0.155, and no later tenth of any run at more than 0.025. Corpus,
[`FINDINGS_REUSE.md`](results_reuse/FINDINGS_REUSE.md).

**One caveat was fixed in advance.** A median 0.2857 of the escalations were
conflicts between rules and not gaps, above the one in four at which the plan said
the figure would carry it. Rung 1's were 594 of 632
([`PREDICTION.md`](PREDICTION.md)), so the problem that voided that rung was reduced
and not removed.

**What the engine then decides alone is mostly wrong.** Silent error, the share of
tickets a rule decided wrongly with nobody asked, was 0.5939, 0.5531 and 0.4760. End
to end the loop was right on 0.3935, 0.4400 and 0.5130 of the corpus. Two reasons
are measured.

- **The model picks the wrong queue.** It chose the right one for the ticket in
  front of it 0.4839, 0.4839 and 0.5476 of the time. The rules born wrong make
  0.6024 of the silent errors, on a line of 0.60, with one run below it
  (`U-c` holds).
- **The loop never asks where it matters.** All seven tickets of the rarest queue,
  `ONCALL_ESCALATION`, were decided by a rule, and wrongly, in all three runs. None
  escalated (`U-d` refuted).

All corpus, same record.

**Does the engine at least decide as the model would have?** `PLAN_FIDELITY.md`
asked the model afresh on tickets the rules had decided, hiding every rule that
matched them. **It does not.** The rule and a fresh answer differ 0.1838 more often
than two fresh answers do (`F-b` holds). **But compiling loses little on those
tickets**: where the rule was wrong, the model asked again was wrong too 0.7955 of
the time (`F-d` holds), and its accuracy there was no better than the rule's
(`F-c` refuted, thin). Corpus, medians of three runs,
[`FINDINGS_FIDELITY.md`](results_fidelity/FINDINGS_FIDELITY.md).

> **This corrected a reading of `U-c`.** The split by birth had been read as *three
> errors in five are the model's own, and the rest are rules stretched too far*.
> Most of the rest are the model's too. The erratum is in
> [`FINDINGS_REUSE.md`](results_reuse/FINDINGS_REUSE.md), dated 2026-10-04.

**So the founding question has an answer, and it is not the one hoped for.** The
rules are reused. What is reused is mostly a wrong answer.

---

## 4. Its own rules on the screen cost the model the answer

The loop's prompt shows the nearest compiled rules, so that the model can write one
that fits among them. `PLAN_FIDELITY.md` noticed that the model did better without
them. On 300 decisions drawn at random it was right 0.5233 of the time from the
ticket alone and 0.4600 with the screen, where the rule that had decided was right
0.4267. Without the screen it named the rarest queue on every one of its tickets it
was asked about. Corpus,
[`FINDINGS_FIDELITY.md`](results_fidelity/FINDINGS_FIDELITY.md).

**`PLAN_SCREEN.md` tested it on tickets not yet asked that way.** Without the screen
the model was right 0.0667 more often (`V-b` holds). It moves toward the queue most
of the shown rules name (`V-c` holds), which helps where that queue is right and
hurts where it is wrong (`V-d` holds). In a base that is mostly wrong it mostly
hurts. Corpus, [`FINDINGS_SCREEN.md`](results_screen/FINDINGS_SCREEN.md).

**With the whole policy in the prompt the screen still costs.** At the loop's
escalations the model applied the 29 rules rightly 0.5906 of the time with the
screen and 0.7031 without it (`X-b` holds). **That is the smaller part of what it
loses**: taking the screen away closes 0.2748 of the distance to a perfect answer,
where the plan asked for half (`X-c` refuted). The escalated tickets,
[`FINDINGS_APPLY.md`](results_apply/FINDINGS_APPLY.md).

---

## 5. It does not order its rules, and a few labels would

A policy written in layers needs overlap. A broad rule gives the default and a
narrow one the exception, and somebody has to say which wins. The engine takes that
saying from the model.

**Shown its base, the model avoids the question.** It writes rules that do not
overlap.

- **Made to declare a side for every overlap**, it overlapped less. The plan had
  hoped for defaults with exceptions inside them, and of all the pairs of its rules
  0.0023 were nested (`E-a` refuted).
  [`FINDINGS_AUTHORSHIP.md`](results_authorship/FINDINGS_AUTHORSHIP.md).
- **Told that overlap is normal**, it still kept apart in two runs of three
  (`O-a` refuted). [`FINDINGS_OVERLAP.md`](results_overlap/FINDINGS_OVERLAP.md).
- **Only when it drafted without seeing the base did the loop's rules cross.** A
  median 0.2963 of its births met no earlier rule of another queue, where the loops
  that showed the base had 0.9667 or more (`K-a` holds). This one reads the half of
  the space without the security keyword.
  [`FINDINGS_BLIND.md`](results_blind/FINDINGS_BLIND.md).

**What it does declare is one rule of thumb.** Of the 50 priorities installed in
`PLAN_REUSE.md`'s runs, 47 say that a ticket with the security keyword belongs to
`SECURITY_INCIDENT`. Over the space that is mostly right, and 34 of the 45 edges
that could be judged pointed at the better rule (`W-b` refuted, upward). On the
arriving tickets it is mostly wrong: the edges were right on 37 of the 114 they
decided (`W-a` holds). [`FINDINGS_EDGES.md`](results_edges/FINDINGS_EDGES.md).

**Beyond that keyword its sides carry no direction a fixed ranking lacks.** They
named the better rule 0.5460 of the time (`K-b` refuted). A ranking of the eight
queues read 0.7219 on the same pairs (`K-c` refuted)
([`FINDINGS_BLIND.md`](results_blind/FINDINGS_BLIND.md)). That ranking had been
fitted to the policy's answers. Asked for a ranking of its own, the model gave a
list of priorities, and as an order it scored 0.3367, below arrival order's 0.4332
and below the 0.3670 of an average ranking picked blind (`M-b` refuted). `hibrido`
pool, corpus test split 0,
[`FINDINGS_RANKING.md`](results_ranking/FINDINGS_RANKING.md).

**Labels would order them, and a few go far.** Four free threads reordered rung 1's
577 rules by search, given the truth of some tickets. Every label came from one half
of the corpus. Every figure reads the other, test split 0, 995 tickets, on the
`puro` pool.

| what the search was given | right, of 995 | record |
|---|---|---|
| nothing: the rules in the order they were born | 519 | [`FINDINGS_STUDENTS.md`](results_students/FINDINGS_STUDENTS.md) |
| the model's own answers at the escalated tickets | 483 (`T-d` refuted) | same record |
| the truth of 50 escalated tickets, drawn at random | 737 (`J-a` holds) | [`FINDINGS_ESCALATIONS.md`](results_escalations/FINDINGS_ESCALATIONS.md) |
| the truth of 50 chosen because the most rules match them | 523 (`J-d` refuted) | same record |
| the truth of every escalated ticket | 814 | same record |
| that, and the truth of 50 tickets the engine had decided alone | 818 (`N-a` holds, thin) | [`FINDINGS_SPOTCHECK.md`](results_spotcheck/FINDINGS_SPOTCHECK.md) |
| the truth of the whole train half | 843 | [`FINDINGS_ESCALATIONS.md`](results_escalations/FINDINGS_ESCALATIONS.md) |

- **The information is in the truth, not in the model's answers.** The same search
  with the answers as labels ends below where it began.
- **On those answers the rules beat a small learner.** A decision tree trained on
  exactly the answers that produced the rules got 470 of the 995 (`T-a` holds). Over
  the space the tree was ahead (`T-c` holds).
- **Labels taken at escalations are worth less over the space.** Fifty of them leave
  the order below fifty random arrivals there, 0.3426 against 0.3993
  (`J-e` holds, [`FINDINGS_ESCALATIONS.md`](results_escalations/FINDINGS_ESCALATIONS.md)).
  They also miss some rules. Moving the 22 that no escalation reaches would have
  bought almost nothing where tickets arrive
  (`Z-b` refuted, [`FINDINGS_UNREACHED.md`](results_unreached/FINDINGS_UNREACHED.md)).

---

## 6. It has the policy when it is handed it, and reasoning is what applies it

**The obvious excuse was that the model cannot know a hidden policy.**
`PLAN_MANUAL.md` handed it over, at four levels: the names of the queues, a line on
what each is for, a manual in prose, and the 29 rules. It asked for a base in one
answer, and ran the loop with the same text. Space,
[`FINDINGS_MANUAL.md`](results_manual/FINDINGS_MANUAL.md).

| what the model was given | asked once, median of five | inside the loop, median of three |
|---|---|---|
| the queues' names | 0.5793 | 0.3571 |
| a line on each queue | 0.5732 | 0.5412 |
| the manual in prose | 0.9929 | 0.3301 |
| the 29 rules | 1.0000 | 0.3778 |

**Asked once it writes the policy, defaults and exceptions included** (`G-a` holds).
**In the loop it goes back to rules that keep out of each other's way**, with the
policy in its prompt (`G-c` holds). The two differ by 0.6222 of the space
(`G-d` holds). So the partition of §5 belongs to how the loop asks, and not to what
the model knows.

**Why does the loop lose what the model has?** Three threads took the question
apart, at the same 320 decisions of the loops that had the rules.

- **Asking for a rule costs part of it.** Asked for the queue alone the model was
  right 0.7689 of the time, and asked for a rule 0.6840 (`QA-b` holds). Even the
  queue alone fell short of the plan's 0.90 (`QA-e` refuted).
  [`FINDINGS_QUEUE_ALONE.md`](results_queue_alone/FINDINGS_QUEUE_ALONE.md).
- **Its errors are errors of order.** It names the queue of a rule that does match
  the ticket, and not the first one that does. Asked to name the rule first, it did
  worse, 0.6078 against 0.7422 (`FM-b` refuted), and 107 of the 113 rules it named
  out of order were lower in the list than the right one (`FM-c` holds).
  [`FINDINGS_FIRST_MATCH.md`](results_first_match/FINDINGS_FIRST_MATCH.md).
- **With reasoning on it applies the list without a mistake**: 1.0000, over 640
  answers (`FM-e` holds, same record). Asked for a rule and not only a queue, it is
  right 0.9672 of the time, against 0.7219 without reasoning (`RR-b`, `RR-c` hold).
  [`FINDINGS_REASONED_RULE.md`](results_reasoned_rule/FINDINGS_REASONED_RULE.md).

**Every loop since `PLAN_REUSE.md` had run with reasoning off.** That was a choice,
and a signed one. The hosted model had begun to reason by default and spent the
answer's room on it, so an amendment to that plan turned it off. The loops of §§3 to
6 are loops of a model that answers without deliberating.

---

## 7. With reasoning on, what limits the loop is when it asks

`PLAN_REASONED_LOOP.md` ran the loop with the 29 rules in the prompt and reasoning
on. The drafts were now right: 371 of 408 named the ticket's queue
(`RL-a` holds, thin). What still set the runs apart was the trigger. Space,
[`FINDINGS_REASONED_LOOP.md`](results_reasoned_loop/FINDINGS_REASONED_LOOP.md).

| when the loop asks | what the final bases decide, by run |
|---|---|
| when no rule decides, as in the design | 0.4614, 0.5775, 0.3430 |
| that, and whenever its base decided wrongly | 0.9601, 0.9635, 0.8898 |

**The difference is 0.4987** (`RL-c` holds). Under the standing trigger a broad rule
covers a region early, decides it wrongly, and nothing ever says so. The loop did
not escalate one ticket of the rarest queue. **But no deployment knows every wrong
decision.** The second trigger reads the truth of every arrival.

**Half of the errors, reported, is nearly enough.** `PLAN_CHANNEL.md` let the loop
hear of a wrong decision only when a draw fixed in advance fell below one half. The
median base decided 0.9499 of the space (`CH-a` holds, thin), 0.0312 below the arm
that heard of every error (`CH-b` holds, thin). One run of three stayed at 0.7201.
Space, [`FINDINGS_CHANNEL.md`](results_channel/FINDINGS_CHANNEL.md).

**That run was lost to the protocol, not to the channel.** Read POST-RUN, the round
that places a new rule asked the model for a side against every rule of another
queue its draft met, including those that containment already orders. Its answers
left those out, and the round refused the drafts. `PLAN_PLACEMENT.md` listed only
the pairs the engine can still order, and all three runs passed 0.90, with a median
of 0.9674 (`PL-b` holds; `PL-c` holds, thin). Space,
[`FINDINGS_PLACEMENT.md`](results_placement/FINDINGS_PLACEMENT.md).

**The rarest queue is still where it fails.** With every error reported the loop
recovered it (`RL-g` holds, thin; `CH-e` holds, thin). With half of them the median
base kept 0.6667 of it in one plan (`CH-c` refuted, thin) and 0.4063 in the next
(`PL-f` refuted). The queue has seven tickets in the 2,000, so half of the reports
can be very few. **That is not all of it.** Under one set of draws a proposer that
never errs would have compiled the whole queue. The model named it rightly at every
ticket that escalated, and the base still kept 1/15 of it
([`FINDINGS_PLACEMENT.md`](results_placement/FINDINGS_PLACEMENT.md)).

---

## 8. What the first call is told

Eight threads changed what the loop says when it asks. All have the 29 rules in the
prompt and reasoning on, and their loops hear of half of the errors. Each text was
judged first by the draft it gets: does it cover the whole region of the rule that
governs the ticket, or cut a piece of it?

**The loop's own text makes the model cut.** The loop hides the base from the first
call and says so. Told that the base is empty, the model wrote the governing region
whole in 0.7731 of its right-queue answers. Told what the loop says, in 0.3600
(`HV-b` holds). The sentence that says the base is hidden does it alone
(`HV-d` holds), where the bet had blamed the other half (`HV-c` refuted). Read
POST-RUN, the model wonders why the engine stopped, supposes that two rules of the
manual collided, and writes a rule inside both to settle it. The escalated tickets,
[`FINDINGS_HALVES.md`](results_halves/FINDINGS_HALVES.md).

**So say why the engine stopped.** The texts, asked alone and then in a loop:

| what the first call is told | asked alone | in the loop, median share of the space |
|---|---|---|
| write the governing rule's region whole | not asked alone before its loop | 0.9574, against 0.9192 without it (`WR-d` holds) |
| at a gap: no rule of the base matches | the region whole in 0.7652 of answers, against 0.3295 (`CA-c` holds) | 0.9455, against 0.9580 (`IM-c` refuted, thin) |
| at an error: a reviewer marked the decision wrong | names another queue: right in 0.0591 of answers, against 0.9591 (`DE-b` holds) | not run |
| at an error: what the base decided, and by which rule | the right queue in every answer (`DE-d` holds), the region whole in 0.5773 | 0.9798, against 0.9223 (`RP-c` holds, thin) |
| at a gap: and write a missing default whole | the region whole in 0.4821 of answers at the defaults, against 0.2202 (`DF-c` holds, thin) | 0.9829, against 0.9703 (`MS-c` holds, thin) |

Asked alone, the records are [`FINDINGS_CAUSE.md`](results_cause/FINDINGS_CAUSE.md),
[`FINDINGS_DECIDED.md`](results_decided/FINDINGS_DECIDED.md) and
[`FINDINGS_DEFAULT.md`](results_default/FINDINGS_DEFAULT.md). In the loop, they are
[`FINDINGS_WHOLE.md`](results_whole/FINDINGS_WHOLE.md),
[`FINDINGS_IMPASSE.md`](results_impasse/FINDINGS_IMPASSE.md),
[`FINDINGS_REPORTED.md`](results_reported/FINDINGS_REPORTED.md) and
[`FINDINGS_MISSING.md`](results_missing/FINDINGS_MISSING.md). Each loop is set
against its own reference, run beside it. `WR-d` asked only that its text lose no
ground, and the figures in its cell are a reading, not a gain it was signed for.

Three things come out of the table.

1. **A text that works alone may add nothing in the loop.** The notice at a gap gave
   the whole region back, and the loop decided no more for it. The loop chooses the
   tickets a text meets, and its bases lose most at others.
2. **Telling the model that the engine erred, without saying what it decided, is
   worse than silence.** It guesses. Of its 232 wrong answers under that notice, 181
   named the very queue the base had got wrong
   ([`FINDINGS_DECIDED.md`](results_decided/FINDINGS_DECIDED.md)).
3. **Telling it what was decided, and by what, helped most.** Even so, read
   POST-RUN, that loop's gain came mostly from the notice
   ([`FINDINGS_REPORTED.md`](results_reported/FINDINGS_REPORTED.md)). The gain of
   the last row did not come from the default its text had drawn
   ([`FINDINGS_MISSING.md`](results_missing/FINDINGS_MISSING.md)).

**What these texts move in the loop is small beside what the trigger moves.** The
reference already decides nine tenths of the space or more. What is left to win is a
few regions, and one answer at one ticket can carry a pair of runs.

---

## 9. Corrections in place of the policy

§§6 to 8 hand the model the policy. A deployment that had it written down would need
no loop. `PLAN_CORRECTIONS.md` took it away and left a line on each queue, and at
each reported error it told the model the ticket's true queue.

**The loop learns the queues it is told, and not the function.** On
`ACCOUNT_MANAGER` and `T3_ENGINEERING`, two queues the line on each does not teach,
it recalled 0.3962 more than the loop whose reports named no queue (`CR-c` holds).
Over the space it decided 0.5618 against 0.5519 (`CR-b` refuted). **The same
corrections, handed over at once, gave a base 0.2031 above the loop's**
(`CR-d` holds). Space,
[`FINDINGS_CORRECTIONS.md`](results_corrections/FINDINGS_CORRECTIONS.md).

**It mostly never kept what it was told.** The final bases decide rightly 128 of
252, 128 of 249 and 115 of 263 of the tickets they had been corrected on. Read
POST-RUN, about half of the corrections did not decide even their own ticket when
they were born: a narrower rule already held it, mostly the one that had erred. The
loop never checks. Corpus arrivals, same record.

**Is it the rules or their order?** Read POST-RUN, both. In two runs of three the
loop's own rules, in the best order a search with the truth could find, beat the
answer written at once: 0.8610 against 0.7584 and 0.7837 against 0.6252. In the
third no order can, 0.6903 against 0.7725, because narrow rules of the wrong queue
hold a region by containment. Space, same record.

**So give it an order.** `PLAN_RANKED.md` let the loop settle its conflicts by the
one ranking of the queues that agrees best with its own earlier declarations. It
decided 0.7740 of the space where the loop that asks decided 0.6019
(`RK-b` holds, thin). That is level with writing the corrections at once
(`RK-d` holds, thin). Space,
[`FINDINGS_RANKED.md`](results_ranked/FINDINGS_RANKED.md).

**And take out the wrong exceptions.** What a ranking cannot fix is a narrow rule of
the wrong queue. `PLAN_NESTED.md` asked a reviewer fifty questions, chosen to decide
which narrow rules to keep, on the final bases of `PLAN_CORRECTIONS.md`'s three
runs. Space, [`FINDINGS_NESTED.md`](results_nested/FINDINGS_NESTED.md).

| run | keep every narrow rule | drop them all | best ranking, or written at once | fifty chosen answers |
|---|---|---|---|---|
| L r1 | 0.7495 | 0.6547 | 0.7796 | **0.8386** |
| L r2 | 0.6861 | 0.6781 | 0.7091 | **0.7286** |
| L r3 | 0.5987 | 0.6783 | 0.7725 | **0.8549** |

Fifty answers beat every other column in every run (`NE-a`, `NE-d` hold). They came
from a reviewer who knows the policy.

**How good must the reviewer be?**

- **Wrong a quarter of the time at random**, fifty answers still beat both blind
  choices for nearly every simulated reviewer (`ER-a`, `ER-b` hold). They no longer
  beat the third column often enough (`ER-c`, `ER-d` refuted).
  [`FINDINGS_ERRING.md`](results_erring/FINDINGS_ERRING.md).
- **Asking again where one answer decides a rule** did not help in every run
  (`AG-a`, `AG-b` refuted). [`FINDINGS_AGAIN.md`](results_again/FINDINGS_AGAIN.md).
- **The model itself is not that reviewer.** With a line on each queue, its answers
  built about what dropping every narrow rule builds: 0.6567, 0.6827 and 0.6757
  (`RV-a` refuted). Read POST-RUN, it names the queue whose line an attribute brings
  to mind, and no line states the policy's exceptions. Space,
  [`FINDINGS_REVIEWER.md`](results_reviewer/FINDINGS_REVIEWER.md).

**A second model says the same.** `PLAN_FAMILY.md` asked three of these questions of
`tencent/hy3`, from another maker. Without reasoning it misapplied the list too,
0.7234 (`FA-c` holds, the bet). Asked once with the rules in front of it, it wrote
the policy (`FA-d` holds). As a reviewer it beat both blind choices in no run
(`FA-e` holds). No loop has run on it.
[`FINDINGS_FAMILY.md`](results_family/FINDINGS_FAMILY.md).

---

## 10. The loop as a repairer, and what a model adds

If the model writes the policy best in one answer, the loop may be better used
afterwards, to repair what that answer missed.

**The first try worked, on one easy fault.** `PLAN_HANDED.md` started from a base
the model had written once from the prose manual. It lacked one region, 960 points
of the 134,400, where the prose says *muchisimos* and gives no number. Told at a
reported error what the base had decided, the loop closed the gap in every run
(`HD-b` holds, the bet). Told nothing, it closed it in one run of three
(`HD-c` holds, thin). **Patching beat writing it again**, by 0.1135 of the space:
the new answers, given the same corrections, lost what the first had right
(`HD-e` holds). Space, [`FINDINGS_HANDED.md`](results_handed/FINDINGS_HANDED.md).

**Then the control that plan had lacked: an edit with no model.** At a reported
error it widens one rule of the queue the reviewer named, just enough to hold the
ticket, and never undoes an earlier notice. Told the right queue it closes that gap
too, in all three runs ([`FINDINGS_HANDED.md`](results_handed/FINDINGS_HANDED.md),
note of 2026-12-17). So what the model had to supply there was the right queue,
which its notice leaves out. On twenty policies it had never met, each damaged in
six places, it closed a median 0.4497 of what was wrong (`ED-a` refuted, the bet).
Where one thing was wrong it left the base better in only 181 of 300 runs, because
it broke what nobody had complained about (`ED-b` refuted). Traffic,
[`FINDINGS_EDIT.md`](results_edit/FINDINGS_EDIT.md).

**Given a log of its own silence, the edit gets safer.** It refuses a change that
would turn too many decisions nobody complained about. Where one thing was wrong it
ended better in 260 of 300 runs, short of the plan's nine in ten
(`SC-a` refuted, the bet). Where six were, it closed a median 0.6761 of the gap
(`SC-b` refuted). Traffic,
[`FINDINGS_SELFCHECK.md`](results_selfcheck/FINDINGS_SELFCHECK.md). When the policy
itself changes, that memory is what holds it back, and emptying it at the change, or
keeping only the last 500 arrivals, frees it (`DR-h`, `DR-i` hold). Traffic,
[`FINDINGS_DRIFT.md`](results_drift/FINDINGS_DRIFT.md).

**Those are the free repairs a model has to beat.** In three plans the loop's own
model, reasoning, wrote the changes. It had no manual and it was told the ways its
list could be wrong. A check that reads no truth kept or refused each change.

| the lists it repaired | above both free repairs | record |
|---|---|---|
| new policies, damaged in six places, asked at every notice | 17 of 20 (`ME-a` holds) | [`FINDINGS_MODEL_EDIT.md`](results_model_edit/FINDINGS_MODEL_EDIT.md) |
| the same, asked at every tenth notice | 19 of 20 (`ME-b` holds, the bet) | same record |
| a right list whose policy changes halfway | 17 of 20 (`MD-a` holds) | [`FINDINGS_MODEL_DRIFT.md`](results_model_drift/FINDINGS_MODEL_DRIFT.md) |
| a damaged list whose policy changes halfway | 17 of 20 (`MD-b` holds) | same record |
| a damaged list under a reviewer who misreads a rule | 15 of 20 (`MD-c` holds, thin) | same record |
| copies of the hidden policy, as wrong as the lists below | 11 of 12 (`GL-b` holds) | [`FINDINGS_GROWN.md`](results_grown/FINDINGS_GROWN.md) |
| **the lists this project's loops had grown** | **6 of 12** (`GL-a` refuted, the bet) | same record |

All traffic. The free repairs are not the same in the three plans: the edit and the
ticket's own row in the first, and two edits with a log in the others.

**The last line is the one that bears on this project.** The model, the text, the
queues' names, the policy and the reviewer were the same as in the line above it.
Only the lists differed. At the same share wrong, a list that a program damaged has
a few large faults, and a list that a loop grew has many, each spread over several
rules. On those the model left 0.958 of the traffic right in the median list and the
better free edit 0.955 ([`FINDINGS_GROWN.md`](results_grown/FINDINGS_GROWN.md)). The
model is not shown to be worse there. It is not shown to be worth its calls.

---

## 11. What could have been blamed instead

| the suspect | what became of it |
|---|---|
| the engine | It decides the true policy perfectly on both surfaces ([`FINDINGS2.md`](results2/FINDINGS2.md)). Conflicts fell from 594 of 632 escalations ([`PREDICTION.md`](PREDICTION.md)) to a median 0.2857 of them ([`FINDINGS_REUSE.md`](results_reuse/FINDINGS_REUSE.md)). |
| the screen of rules | Real, and small beside the rest (`X-c` refuted, [`FINDINGS_APPLY.md`](results_apply/FINDINGS_APPLY.md)). |
| the model does not know the policy | True of the first loops. Not enough: with the rules in the prompt, and no reasoning, the loop decides 0.3778 of the space ([`FINDINGS_MANUAL.md`](results_manual/FINDINGS_MANUAL.md)). |
| the model was not reasoning | Real: it is what applies the rules (`FM-e` holds, [`FINDINGS_FIRST_MATCH.md`](results_first_match/FINDINGS_FIRST_MATCH.md)). Not enough: with reasoning and the design's own trigger, 0.4614 ([`FINDINGS_REASONED_LOOP.md`](results_reasoned_loop/FINDINGS_REASONED_LOOP.md)). |
| when the loop asks | The largest difference between two loops here, 0.4987 of the space (`RL-c` holds, [`FINDINGS_REASONED_LOOP.md`](results_reasoned_loop/FINDINGS_REASONED_LOOP.md)). |
| how the prompt is worded | Real, and small once errors are reported (§8). |
| one ticket and one rule at a time | Part of it. Asked at once the model does better with the policy and with corrections alone (`G-d` holds, [`FINDINGS_MANUAL.md`](results_manual/FINDINGS_MANUAL.md); `CR-d` holds, [`FINDINGS_CORRECTIONS.md`](results_corrections/FINDINGS_CORRECTIONS.md)). |
| this model in particular | A second one agrees on three questions asked alone ([`FINDINGS_FAMILY.md`](results_family/FINDINGS_FAMILY.md)). In a loop it is untested. |

No single row of that table is the cause. The loops that compiled the policy, past
nine tenths of the space, had three things at once, and the design assumed none of
them: the policy in the prompt, a model that reasons, and somebody who says when a
rule was wrong.

---

## 12. The work beside it

None of this was compared by experiment. The papers are here because they are
nearest, and each entry says how much of it was read.

- **CogRec** ([arXiv 2512.24113](https://arxiv.org/abs/2512.24113)) is the nearest
  antecedent: a Soar agent for recommendation that queries a language model at an
  impasse and turns the answer into a production rule by chunking. In the part we
  read, about two thirds of the page, it reports recommendation quality and how
  often the model is called. We found no accuracy of the learned rules, no count of
  wrong ones and no reading of conflicts between them. Those are what §§3 to 5
  measure.
- **Soar's chunking** differs in one respect that matters here. A chunk's conditions
  come from the trace of the reasoning that resolved the impasse
  ([Soar manual, procedural knowledge learning](https://soar.eecs.umich.edu/soar_manual/04_ProceduralKnowledgeLearning/),
  chapter read). Here the conditions are the model's own guess at which attributes
  mattered. That fits errors being born with the rules. It does not make a chunk
  safe: the manual itself describes chunks that come out incorrect.
- **Cache & Distil** ([arXiv 2310.13561](https://arxiv.org/abs/2310.13561)) and
  **Online Cascade Learning** ([arXiv 2402.04513](https://arxiv.org/abs/2402.04513))
  keep the design's goal, fewer calls, and compile into a small trained model that
  defers when unsure. Abstracts read. §5's decision tree is the nearest thing
  measured here, and it had no way to defer.
- **Rules proposed well and applied badly.** Qiu et al.
  ([arXiv 2310.08559](https://arxiv.org/abs/2310.08559)) call language models
  *"phenomenal hypothesis proposers"* and report *"notable performance gaps between
  rule induction … and rule application"*. Abstract read. §6 finds the second half
  in one model without reasoning, and finds that reasoning closes it.
  Hypotheses-to-Theories ([arXiv 2310.07064](https://arxiv.org/abs/2310.07064))
  keeps a rule only if it is common and right against the ground truth. This loop
  never checks a rule against anything once it is born (§9). Read in part.
- **Labelling functions written by a language model**, as in ScriptoriumWS
  ([arXiv 2502.12366](https://arxiv.org/abs/2502.12366)) and Smith et al.
  ([arXiv 2205.02318](https://arxiv.org/abs/2205.02318)), are also many small rules
  that disagree. There a statistical model weighs the votes. Here one rule has to
  win. Abstracts read.
- **Priorities as something to revise.** Defeasible logic has the superiority
  relation that rung 2's engine borrows
  ([`ARBITRATION_REPORT.md`](ARBITRATION_REPORT.md) §4). Changing that relation
  alone to reach a wanted conclusion is NP-complete in general, as Governatori,
  Olivieri, Scannapieco and Cristani prove
  ([arXiv 1206.5833](https://arxiv.org/abs/1206.5833), introduction read). Johnston
  and Governatori (ICAIL 2003, 204–213) induce such theories from cases. Known from
  its abstract.
- **Labels that arrive only where somebody looked.** Lakkaraju et al. (KDD 2017,
  275–284) call it the selective-labels problem. §5's escalations and §7's
  half-heard errors are both cases of it. Known from its abstract.
- **Adding an exception where a rule erred, and keeping the case that prompted it**,
  is the method of ripple-down rules (Compton and Jansen, *Knowledge Acquisition*
  2(3), 1990, 241–257). Its literature was not read for this document. Whoever plans
  the next repair should start there.

[`EXTERNAL_REVIEW.md`](EXTERNAL_REVIEW.md) §5 checked RimRule and ANNEAL, and found
them related and not precursors.

---

## 13. The rows, thread by thread

Counted from [`STATUS.md`](STATUS.md)'s scoreboard, which owns the count. These 43
threads signed 286 rows. **Of the 239 adjudicated, 152 hold and 87 are refuted.**
Another 43 are reported without a line, and 4 got no verdict: `E-c`, `CA-e`, `MS-a`
and `FA-b`.

| thread | the question, in short | hold | refuted | record |
|---|---|---|---|---|
| `U` | are the rules reused | 4 | 1 | [`REUSE`](results_reuse/FINDINGS_REUSE.md) |
| `F` | does a rule decide as the model would | 4 | 1 | [`FIDELITY`](results_fidelity/FINDINGS_FIDELITY.md) |
| `W` | what the declared priorities bought | 1 | 2 | [`EDGES`](results_edges/FINDINGS_EDGES.md) |
| `E` | declaring a side, made compulsory | 1 | 2 | [`AUTHORSHIP`](results_authorship/FINDINGS_AUTHORSHIP.md) |
| `O` | the same, told to overlap | 2 | 1 | [`OVERLAP`](results_overlap/FINDINGS_OVERLAP.md) |
| `K` | the same, drafting without seeing the base | 2 | 3 | [`BLIND`](results_blind/FINDINGS_BLIND.md) |
| `V` | what the screen of rules does | 3 | 1 | [`SCREEN`](results_screen/FINDINGS_SCREEN.md) |
| `M` | the model's own ranking of the queues | 2 | 3 | [`RANKING`](results_ranking/FINDINGS_RANKING.md) |
| `T` | the rules, against a learner of the same answers | 3 | 2 | [`STUDENTS`](results_students/FINDINGS_STUDENTS.md) |
| `J` | what labels at escalations buy | 4 | 1 | [`ESCALATIONS`](results_escalations/FINDINGS_ESCALATIONS.md) |
| `N` | and an audit of the engine's own decisions | 2 | 3 | [`SPOTCHECK`](results_spotcheck/FINDINGS_SPOTCHECK.md) |
| `Z` | the rules no label reaches | 2 | 3 | [`UNREACHED`](results_unreached/FINDINGS_UNREACHED.md) |
| `G` | the policy handed over as text | 3 | 3 | [`MANUAL`](results_manual/FINDINGS_MANUAL.md) |
| `X` | the rules applied, with and without the screen | 5 | 1 | [`APPLY`](results_apply/FINDINGS_APPLY.md) |
| `QA` | the queue asked alone | 3 | 3 | [`QUEUE_ALONE`](results_queue_alone/FINDINGS_QUEUE_ALONE.md) |
| `FM` | the first match, by name and with reasoning | 5 | 1 | [`FIRST_MATCH`](results_first_match/FINDINGS_FIRST_MATCH.md) |
| `RR` | the rule, written with reasoning | 3 | 1 | [`REASONED_RULE`](results_reasoned_rule/FINDINGS_REASONED_RULE.md) |
| `RL` | the loop with reasoning, under two triggers | 4 | 3 | [`REASONED_LOOP`](results_reasoned_loop/FINDINGS_REASONED_LOOP.md) |
| `CH` | half of the errors reported | 5 | 1 | [`CHANNEL`](results_channel/FINDINGS_CHANNEL.md) |
| `PL` | a placement round that lists less | 4 | 2 | [`PLACEMENT`](results_placement/FINDINGS_PLACEMENT.md) |
| `WR` | asking for the region whole | 3 | 3 | [`WHOLE`](results_whole/FINDINGS_WHOLE.md) |
| `HV` | which half of the prompt makes it cut | 4 | 2 | [`HALVES`](results_halves/FINDINGS_HALVES.md) |
| `CR` | corrections in place of the policy | 3 | 3 | [`CORRECTIONS`](results_corrections/FINDINGS_CORRECTIONS.md) |
| `RK` | conflicts settled by its own votes | 5 | 1 | [`RANKED`](results_ranked/FINDINGS_RANKED.md) |
| `CA` | saying why the engine stopped | 4 | 1 | [`CAUSE`](results_cause/FINDINGS_CAUSE.md) |
| `IM` | the same, in the loop | 5 | 1 | [`IMPASSE`](results_impasse/FINDINGS_IMPASSE.md) |
| `DE` | saying what the base decided | 5 | 2 | [`DECIDED`](results_decided/FINDINGS_DECIDED.md) |
| `RP` | the same, in the loop | 4 | 2 | [`REPORTED`](results_reported/FINDINGS_REPORTED.md) |
| `DF` | getting a missing default written whole | 3 | 3 | [`DEFAULT`](results_default/FINDINGS_DEFAULT.md) |
| `MS` | the same, in the loop | 4 | 1 | [`MISSING`](results_missing/FINDINGS_MISSING.md) |
| `QU` | questions that split the rankings | 2 | 4 | [`QUESTIONS`](results_questions/FINDINGS_QUESTIONS.md) |
| `NE` | questions that decide which narrow rules to keep | 5 | 1 | [`NESTED`](results_nested/FINDINGS_NESTED.md) |
| `ER` | the same, with a reviewer who errs | 4 | 2 | [`ERRING`](results_erring/FINDINGS_ERRING.md) |
| `AG` | asking again where one answer decides | 1 | 5 | [`AGAIN`](results_again/FINDINGS_AGAIN.md) |
| `RV` | the model as its own reviewer | 1 | 4 | [`REVIEWER`](results_reviewer/FINDINGS_REVIEWER.md) |
| `FA` | three questions, to a second model | 5 | 0 | [`FAMILY`](results_family/FINDINGS_FAMILY.md) |
| `HD` | the loop, from a base written once | 6 | 0 | [`HANDED`](results_handed/FINDINGS_HANDED.md) |
| `ED` | a repair with no model | 3 | 4 | [`EDIT`](results_edit/FINDINGS_EDIT.md) |
| `ME` | a repair written by a model | 6 | 0 | [`MODEL_EDIT`](results_model_edit/FINDINGS_MODEL_EDIT.md) |
| `SC` | the free repair, checking itself | 5 | 2 | [`SELFCHECK`](results_selfcheck/FINDINGS_SELFCHECK.md) |
| `DR` | the free repair, when the policy changes | 5 | 4 | [`DRIFT`](results_drift/FINDINGS_DRIFT.md) |
| `MD` | the model's repair, when the policy changes | 5 | 2 | [`MODEL_DRIFT`](results_model_drift/FINDINGS_MODEL_DRIFT.md) |
| `GL` | the model's repair, on lists a loop grew | 2 | 2 | [`GROWN`](results_grown/FINDINGS_GROWN.md) |

**The count is not a score.** The rows ask different things, some were written to
fail, and a plan with easy lines would fill the column of holds.

---

## 14. Limits

**One policy.** Everything up to `PLAN_HANDED.md` answers one hidden policy of 29
rules in eight layers. `PLAN_EDIT.md`, `PLAN_SELFCHECK.md` and `PLAN_DRIFT.md` read
generated policies of the same family. So does `PLAN_MODEL_DRIFT.md`, and
`PLAN_MODEL_EDIT.md` in part. No real ticket has entered the project.
**[NOTE 2026-12-30]** Rule lists that people keep have since been read, for how their
rules meet ([`FINDINGS_REAL_LISTS.md`](results_real_lists/FINDINGS_REAL_LISTS.md)).
That thread is not one of those this document presents, and no loop has met its lists.
The edits that cost nothing have since followed the ownership lists among them through a
year of what people changed
([`FINDINGS_REAL_DRIFT.md`](results_real_drift/FINDINGS_REAL_DRIFT.md)). No model was asked
there either.
**[NOTE 2026-12-31]** One has been asked since, on other ownership lists, to repair what
people had written. It came out level with a program that reads nothing
(`OM-b` refuted, [`FINDINGS_REAL_MODEL.md`](results_real_model/FINDINGS_REAL_MODEL.md)). It
wrote no list, so no loop has met one yet.
**[NOTE 2026-12-31, later]** Programs that cost nothing have since written such lists from
nothing, over the first year of each, and they set what a loop there would have to beat
([`FINDINGS_REAL_BIRTHS.md`](results_real_births/FINDINGS_REAL_BIRTHS.md)). No loop has yet.

**One model in the loop.** Every loop's rules were written by
`deepseek/deepseek-v4-flash`. A second model answered three questions asked alone,
and no more capable one has been asked anything
([`FINDINGS_FAMILY.md`](results_family/FINDINGS_FAMILY.md)). The hosted model is not
deterministic, so the paid runs cannot be repeated, only read again.
**[NOTE 2027-01-01]** A more capable one has since been asked one question, which files change
hands with the one named, at notices on ownership lists that people keep. It was right as often as
the loops' model (`CM-b` refuted,
[`FINDINGS_REAL_CAPABLE.md`](results_real_capable/FINDINGS_REAL_CAPABLE.md)). It has written no rule
in any loop.

**The trigger that works reads the truth.** The loops of §§7 to 9 that heard of their
errors heard of all or of half, at once and never falsely. No loop that grows its
base has heard a wrong report or a late one. The repairs have heard wrong ones: a reviewer wrong at
one ticket in a hundred was enough to spoil the edit without a log
(`ED-f` refuted, [`FINDINGS_EDIT.md`](results_edit/FINDINGS_EDIT.md)), and with the
log the edit stood it where much was wrong
(`SC-c` holds, [`FINDINGS_SELFCHECK.md`](results_selfcheck/FINDINGS_SELFCHECK.md)).
**[NOTE 2027-01-02]** On ownership lists that people keep, a program with no model has since asked the
reviewer more, whose another file is. It beats every free rule on most lists where they always know
(`AK-a` holds), and not where they are wrong at one reply in ten (`AK-d` refuted,
[`FINDINGS_REAL_ASKING.md`](results_real_asking/FINDINGS_REAL_ASKING.md)). No loop has asked anybody
anything.

**The best loops are given the policy.** §§7 and 8 measure whether a loop can
compile a policy that is already in its prompt. That is a test of the loop, and not
a use for it.

**Three runs an arm.** Most loop verdicts read a median of three, and many are thin.
One ticket's answer can carry a run (§8).

**The rarest queue was compiled only when every error was reported.** With half of
them, no median reached the 0.90 that the rows asked for
(`CH-c` refuted, thin; `PL-f` refuted; `WR-b` refuted; `CR-f` refuted; `RK-f` refuted).
An aggregate hides this: a base can be right on 0.9674 of the space and keep 0.4063
of that queue ([`FINDINGS_PLACEMENT.md`](results_placement/FINDINGS_PLACEMENT.md)).

**The drafter had read the policy.** The plans of §9 say so where it matters
([`FINDINGS_NESTED.md`](results_nested/FINDINGS_NESTED.md)).

**Whether to repair a grown list or write it again has not been read.** §10 ends
there. `PLAN_HANDED.md` found patching better than writing again, on one good base.
The lists of `PLAN_GROWN.md` are not good bases, and nobody has handed their notices
to the model and asked for a new list
([`FINDINGS_GROWN.md`](results_grown/FINDINGS_GROWN.md), *What the stage does not
settle*). What else is open is in [`STATUS.md`](STATUS.md) and
[`IDEAS.md`](IDEAS.md).

> **[NOTE 2026-12-30] Read since, by [`PLAN_REWRITE.md`](PLAN_REWRITE.md).** On the
> same twelve lists the model was handed the list and its notices and asked for a
> new one. By traffic the free edit that never forgets left a better list on 12 of
> 12 (`RW-a` holds), and handed the repaired list the model gave back a better one on
> none (`RW-c` refuted). A decision tree fitted to the repaired list's decisions
> ended above it on 11 of 12 (`RW-b` holds). That thread closed the day after this
> document was written, and is not in its count of 43.
> [`FINDINGS_REWRITE.md`](results_rewrite/FINDINGS_REWRITE.md).

---

## 15. Surfaces and pools — how to read any number above

**Four surfaces, and they do not chain.**

- **The corpus**: 2,000 tickets drawn once, with a long tail. Rates in §3 and counts
  of tickets read it. *Test split 0* is 995 of them.
- **The space**: all 134,400 combinations of the eight attributes, each counted
  once. It weighs rare combinations as much as common ones, and half of it carries
  the security keyword.
- **The traffic**: the same combinations, each weighted by how often
  `harness/domain.py` would draw it. It is what the corpus samples. Only the repair
  plans from `PLAN_EDIT.md` on read it.
- **The escalated tickets**: the ones a loop asked about. §§4, 6 and 8 ask the model
  there. They are harder than the corpus by construction.

A base can be good on one and poor on another. With the 29 rules in its prompt the
loop decided 0.3778 of the space and 0.6475 of the corpus, at the median
([`FINDINGS_MANUAL.md`](results_manual/FINDINGS_MANUAL.md)).

**Two pools, in §5 only.** `puro` applies the first rule that matches in a list.
`hibrido` lets containment decide first and the list after. They are different
machines, and a figure on one is not a bar for the other.

**Where each figure lives.** Every number stands beside the record that owns it, and
§13 lists the records. [`STATUS.md`](STATUS.md) indexes them, with what was
withdrawn and why. Each record carries its dated errata in place: **read them before
citing a number from here.**
