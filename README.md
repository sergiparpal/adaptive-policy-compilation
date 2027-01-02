# Adaptive policy compilation

A cheap symbolic engine resolves the cases it covers; when it fails to cover one
(an *impasse*), an LLM acts and writes a new rule so that next time it does cover
it. Domain: support-ticket triage — 8 attributes, 8 queues, and a hidden policy
of 29 rules spread over 8 priority layers.

> **Arriving cold? Start at [`STATUS.md`](STATUS.md).** It is the snapshot of
> what is known today — what is established and on which surface it was
> measured, what was withdrawn and why, and what is open — with a pointer to the
> record behind each figure. This file, from *Rung 1* onwards, is the
> specification and the operating procedure.

> **Note on language.** The prose of this repository is in English; the code is
> not. Module, package and field names stay as they are (`rung2/` = rung 2),
> and the scripts still print their tables in Spanish. When a block below shows
> expected output, compare the **numbers**, not the words.

## Four closed rungs, two closed threads, and where their figures live

**A figure has exactly two homes: the FINDINGS record that owns it, and
[`STATUS.md`](STATUS.md), which indexes it and names the surface it was measured
on.** None appears in this file. A number copied into a README has no erratum
attached and no test behind it, so when the record that owns it is corrected the
copy goes stale in silence — which is how the four rungs' headline figures ended
up in four places at once.

| rung | what it took on | record |
|---|---|---|
| **1** · engine ceiling | whether priority can be inferred from the shape of the rules | [`results/FINDINGS.md`](results/FINDINGS.md) |
| **2** · declared priority | whether the proposer will declare it, given a mechanism that executes it | [`results2/FINDINGS2.md`](results2/FINDINGS2.md) |
| **3** · priority by search | whether rung 1's material contained an order worth having | [`results3/FINDINGS3.md`](results3/FINDINGS3.md) |
| **4** · priority from feedback | whether that order is learnable from what a deployed system observes | [`results4/FINDINGS4.md`](results4/FINDINGS4.md) |
| **audit** · the optimizer | whether the search that produced rungs 3 and 4 was strong enough to believe | [`results3/FINDINGS_AUDIT.md`](results3/FINDINGS_AUDIT.md) |
| **control** · the default rule | how much of rung 1's conflict rate is the DSL's one-condition minimum rather than the thesis it is cited for | [`results/FINDINGS_DEFAULT_RULE.md`](results/FINDINGS_DEFAULT_RULE.md) |
| **A** · the sensitivity sweep | how much of rung 1's failure is this policy's shape, over a family of 1,300 synthetic manuals | [`results_sensitivity/FINDINGS_SENSITIVITY.md`](results_sensitivity/FINDINGS_SENSITIVITY.md) |
| **I** · ILP as a competitor | what the LLM proposer buys that a symbolic inducer would not, on the same 632 tickets — though only the inducer was handed their queues | [`results_ilp/FINDINGS_ILP.md`](results_ilp/FINDINGS_ILP.md) |
| **P** · pairwise judgement | whether changing the question — *which of these two rules wins?* — gets the proposer to supply the priority it would not write | [`results2/FINDINGS2.md`](results2/FINDINGS2.md) Stages C–D, [`results3/FINDINGS3.md`](results3/FINDINGS3.md) §§6–10 |
| **B** · the proposer at 1,600 | whether it was the budget — asked at the budget where a perfect chooser, a 70% chooser and a coin stop being the same number | [`results3/FINDINGS3.md`](results3/FINDINGS3.md) §§11–15 |
| **U** · the founding question | whether the rules an LLM writes get reused or memorize cases, asked on rung 2's engine, which can execute the policy — closed 2026-09-30 | [`results_reuse/FINDINGS_REUSE.md`](results_reuse/FINDINGS_REUSE.md) |
| **F** · fidelity | whether a compiled rule decides a later case the way the model would have, asked afresh on the same case — closed 2026-10-04 | [`results_fidelity/FINDINGS_FIDELITY.md`](results_fidelity/FINDINGS_FIDELITY.md) |
| **W** · declared edges | what the edges the proposer declared at write time bought, once a growing base gave them material: on the cases they decided, against a coin, and over the function — closed 2026-10-05 | [`results_edges/FINDINGS_EDGES.md`](results_edges/FINDINGS_EDGES.md) |
| **L** · the slot listed first | where the presentation slot decides the pairwise answers already paid for, and whether it does anything else to them — closed 2026-10-05 | [`results_primacy/FINDINGS_PRIMACY.md`](results_primacy/FINDINGS_PRIMACY.md) |
| **Y** · the why texts | what the proposer says it is doing beside each pairwise answer, against what it does, with a codebook frozen on a development set — closed 2026-10-05 | [`results_why/FINDINGS_WHY.md`](results_why/FINDINGS_WHY.md) |
| **E** · declaration imposed | whether a proposer made to declare, against every rule a new one overlaps, whether it is an exception to it or a default under it, writes a stratified base — Stage E, the second way's third form — closed 2026-10-06 | [`results_authorship/FINDINGS_AUTHORSHIP.md`](results_authorship/FINDINGS_AUTHORSHIP.md) |
| **O** · imposed, with overlap asked for | Stage E's question asked again, with the proposer told that overlap is normal and asked to declare only where the queues differ: does it keep overlapping, and do its declarations order what subsumption leaves — closed 2026-10-07 | [`results_overlap/FINDINGS_OVERLAP.md`](results_overlap/FINDINGS_OVERLAP.md) |
| **K** · beyond the keyword, drafted blind | whether declaration carries direction beyond the security keyword, with the base taken out of the proposer's first call and a placement round forcing the declaration — closed 2026-10-12 | [`results_blind/FINDINGS_BLIND.md`](results_blind/FINDINGS_BLIND.md) |
| **V** · the screen | what the screen of compiled rules does to the model: asked with the ticket alone on decisions its rules made, is it right more often, and does it defer to the screen — closed 2026-10-15 | [`results_screen/FINDINGS_SCREEN.md`](results_screen/FINDINGS_SCREEN.md) |
| **H** · the bound | how much of the residue under rung 3's coverage bound is slack: a certificate, found without a solver and checked from the masks alone, of cases every order loses — closed 2026-10-17 | [`results_bound/FINDINGS_BOUND.md`](results_bound/FINDINGS_BOUND.md) |
| **M** · the ranking, asked of the model | what the model states when asked for the one order between the eight queues that decides a contested ticket, scored as a lookup over rung 1's rules against the ranking that read the key — closed 2026-10-17 | [`results_ranking/FINDINGS_RANKING.md`](results_ranking/FINDINGS_RANKING.md) |
| **T** · the students | what the proposer's rules buy over a learner fitted to its answers: a pruned tree, a logistic regression and the cache's retrieval, trained on the queues it named at the escalations and set beside the rules written from them — closed 2026-10-18 | [`results_students/FINDINGS_STUDENTS.md`](results_students/FINDINGS_STUDENTS.md) |
| **J** · the escalations | what a reviewer's labels at the escalations buy the order: rung 3's search handed the truth of rung 1's train-half escalations at the audit's label budgets, set beside that record's own random draws, with three rules for which to label first — closed 2026-10-19 | [`results_escalations/FINDINGS_ESCALATIONS.md`](results_escalations/FINDINGS_ESCALATIONS.md) |
| **N** · the audit of decisions | what a random audit of the system's decisions buys beside the escalations: rung 3's search handed the truth of every train-half escalation and of a random draw of the cases rung 1's engine decided itself, in nested draws, read between the escalations alone and the whole train half — closed 2026-10-19 | [`results_spotcheck/FINDINGS_SPOTCHECK.md`](results_spotcheck/FINDINGS_SPOTCHECK.md) |
| **Z** · the rules no label reaches | what the rules no labelled case matches hold in rung 3's labelled orders: each moved alone to the front with the truth reading the result, and all moved below the rest without it, beside random placements of them, in the escalations' order and along the label curve — closed 2026-10-20 | [`results_unreached/FINDINGS_UNREACHED.md`](results_unreached/FINDINGS_UNREACHED.md) |
| **G** · the policy, given to the proposer | the authority channel: the policy handed to the model as a catalogue of the queues, a prose manual and the 29 rules as text, compiled once in one answer and inside `PLAN_REUSE.md`'s loop, to separate what the model knows from what the loop elicits — closed 2026-10-21 | [`results_manual/FINDINGS_MANUAL.md`](results_manual/FINDINGS_MANUAL.md) |
| **X** · the rules applied ticket by ticket | `PLAN_MANUAL.md`'s escalations asked again on one day, with their screen and with the ticket alone under the same manual, and the ticket alone under the names, to separate what the screen costs from what is lost applying the rules — closed 2026-10-24 | [`results_apply/FINDINGS_APPLY.md`](results_apply/FINDINGS_APPLY.md) |
| **QA** · the queue asked alone | `PLAN_APPLY.md`'s ticket prompts asked again on one day, pinned to one provider, in three arms: the rule-writing prompt, the same impasse framing asking for the queue alone, and a plain question for the queue, to separate the rule-writing task from the application — closed 2026-10-24 | [`results_queue_alone/FINDINGS_QUEUE_ALONE.md`](results_queue_alone/FINDINGS_QUEUE_ALONE.md) |
| **FM** · the first match | `PLAN_QUEUE_ALONE.md`'s level-3 plain prompts asked again on one day, pinned to one provider, in three arms: the plain question, the same question asking for the rule that applies before its queue, and the plain question with reasoning on, to separate finding the first match from naming its queue, and both from thinking it through — closed 2026-10-25 | [`results_first_match/FINDINGS_FIRST_MATCH.md`](results_first_match/FINDINGS_FIRST_MATCH.md) |
| **RR** · the rule written with reasoning on | `PLAN_QUEUE_ALONE.md`'s level-3 rule and plain prompts asked again on one day, pinned to one provider, in four arms: the rule-writing prompt and the plain question, each with reasoning off and on, to see whether reasoning carries into the queue a rule-writer chooses before any loop runs, and to read the rules it writes — closed 2026-10-25 | [`results_reasoned_rule/FINDINGS_REASONED_RULE.md`](results_reasoned_rule/FINDINGS_REASONED_RULE.md) |
| **RL** · the loop with reasoning on | `PLAN_REUSE.md`'s loop run with level 3's manual and reasoning on, pinned to one provider, a blind first call and a placement round against the base, three runs an arm: under the standing trigger, and asked also where the base decides wrongly, to see whether what limits a reasoning loop is its trigger or the order its rules get — closed 2026-11-03 | [`results_reasoned_loop/FINDINGS_REASONED_LOOP.md`](results_reasoned_loop/FINDINGS_REASONED_LOOP.md) |
| **CH** · half the errors reported | `PLAN_REASONED_LOOP.md`'s loop run again with level 3's manual and reasoning on, pinned to one provider, under rung 4's feedback channel at coverage 1/2 beside the error arm again, three runs an arm alternating in one period, to see what a loop compiles from a trigger a deployment could have — closed 2026-11-07 | [`results_channel/FINDINGS_CHANNEL.md`](results_channel/FINDINGS_CHANNEL.md) |
| **PL** · the placement round | `PLAN_CHANNEL.md`'s channel arm run again with level 3's manual and reasoning on, pinned to another provider, three runs under v1b's placement round and three under one that lists only what the engine can still order, alternating, each pair under one set of draws, beside a same-day bridge of first calls asked of both providers, to see whether v1b's refusals were the protocol's and what the loop compiles without them — closed 2026-11-08 | [`results_placement/FINDINGS_PLACEMENT.md`](results_placement/FINDINGS_PLACEMENT.md) |
| **WR** · the region asked for whole | `PLAN_PLACEMENT.md`'s v1c arm run again with level 3's manual and reasoning on, pinned to DeepInfra, beside v1d, whose first call asks for the governing rule's region whole, three runs an arm alternating, each pair under one set of draws, to see whether the loop's narrow rules were the first call's text and what whole first drafts compile — closed 2026-11-10 | [`results_whole/FINDINGS_WHOLE.md`](results_whole/FINDINGS_WHOLE.md) |
| **HV** · the paragraph's halves | the loop's first call asked alone at 136 tickets the reasoning loops escalated, with level 3's manual and reasoning on, pinned to DeepInfra, under four paragraphs where the base would be — the empty base, v2b's paragraph, its first half alone and its overlap clause on the empty base — in two passes and a session of the rarest queue's tickets, to see which half of v2b's paragraph makes the first call cut — closed 2026-11-12 | [`results_halves/FINDINGS_HALVES.md`](results_halves/FINDINGS_HALVES.md) |
| **CR** · the learning regime | `PLAN_PLACEMENT.md`'s v1c at level 1, the catalogue, with reasoning on, pinned to DeepInfra, under the channel at coverage 1/2, with and without a report that carries the reported ticket's true queue, beside the same labels compiled at once and handed to the inducer and the students, to see whether the loop learns what its prompt does not hold — closed 2026-11-14 | [`results_corrections/FINDINGS_CORRECTIONS.md`](results_corrections/FINDINGS_CORRECTIONS.md) |
| **RK** · the conflicts settled by the loop's own ranking | `PLAN_CORRECTIONS.md`'s arm L on an engine that decides each CONFLICT by the ranking of the queues its own placement votes choose, beside the same loop on rung 2's engine, which asks, in one period, with each run's labels compiled at once and handed to the inducer and the students — closed 2026-11-20 | [`results_ranked/FINDINGS_RANKED.md`](results_ranked/FINDINGS_RANKED.md) |
| **CA** · the first call told why its ticket escalated | the loop's first call asked alone at `PLAN_HALVES.md`'s 136 tickets, with level 3's manual and reasoning on, pinned to DeepInfra, under four paragraphs where the base would be — the empty base, v2b's paragraph, and v2b's paragraph with a notice that no rule of the base matches the ticket or that a reviewer marked the engine's decision wrong — in two passes and a session of the rarest queue's tickets, to see whether telling the first call why the engine stopped gives the governing region back — closed 2026-11-26 | [`results_cause/FINDINGS_CAUSE.md`](results_cause/FINDINGS_CAUSE.md) |
| **IM** · the impasse notice in the loop | `PLAN_PLACEMENT.md`'s v1c at level 3 with reasoning on, pinned to DeepInfra, under the channel at coverage 1/2, beside v1n, which is v1c with `PLAN_CAUSE.md`'s impasse notice at the first call of each impasse and nowhere else, three runs an arm, alternating, to see whether a loop that tells its first call why the engine stopped compiles more of the function — closed 2026-11-29 | [`results_impasse/FINDINGS_IMPASSE.md`](results_impasse/FINDINGS_IMPASSE.md) |
| **DE** · the first call told what the base decided | the loop's first call asked alone at the 110 of `PLAN_HALVES.md`'s tickets a reasoning loop reported, with level 3's manual and reasoning on, pinned to DeepInfra, each ticket with one of its reported errors drawn, under four paragraphs where the base would be — v2b's, the review notice that names nothing, that notice with the queue the base decided, and with the rule that decided it — in two passes and a session of the rarest queue's tickets, to see whether naming the decision keeps the queue and gives the governing region back — closed 2026-12-01 | [`results_decided/FINDINGS_DECIDED.md`](results_decided/FINDINGS_DECIDED.md) |
| **RP** · the rule notice in the loop | `PLAN_PLACEMENT.md`'s v1c at level 3 with reasoning on, pinned to DeepInfra, under the channel at coverage 1/2, beside v1r, which is v1c with `PLAN_DECIDED.md`'s rule notice at the first call of each reported error, filled by the loop with the queue and the rule that decided, three runs an arm, alternating, to see whether a loop that tells its first call what its base decided compiles more of the function and the rarest queue — closed 2026-12-02 | [`results_reported/FINDINGS_REPORTED.md`](results_reported/FINDINGS_REPORTED.md) |
| **DF** · a text for the missing default | the loop's first call alone, at level 3 with reasoning on, pinned to DeepInfra, at `PLAN_HALVES.md`'s 136 tickets, under `PLAN_CAUSE.md`'s impasse notice and empty base, the notice with a sentence asking for a missing rule that holds others to be written whole, and the notice under a system prompt that says what containment does for such a rule, to see whether a text gets the defaults written whole — closed 2026-12-04 | [`results_default/FINDINGS_DEFAULT.md`](results_default/FINDINGS_DEFAULT.md) |
| **MS** · the sentence in the loop | `PLAN_IMPASSE.md`'s v1n at level 3 with reasoning on, pinned to DeepInfra, under the channel at coverage 1/2, beside v1m, which is v1n with `PLAN_DEFAULT.md`'s sentence after the impasse notice, asking for a missing rule that holds others to be written whole, three runs an arm, alternating, to see whether a loop that sends it gets the defaults written whole, lets them be born, and compiles more of the function — closed 2026-12-06 | [`results_missing/FINDINGS_MISSING.md`](results_missing/FINDINGS_MISSING.md) |
| **QU** · questions chosen to split the rankings | every ranking of the eight queues, made into an order of `PLAN_CORRECTIONS.md`'s three L final bases by `corrections/hierarchy.py`'s pulled construction, scored by the hidden policy's answers, a yes or no about a queue or a label, at tickets chosen where the leading rankings split, beside 25 seeded draws from the same pool, at the arriving tickets and over the space, at 10 to 251 questions and zero calls, to see whether a reviewer's few answers pick a ranking that beats compiling at once and the loop's own votes — closed 2026-12-07 | [`results_questions/FINDINGS_QUESTIONS.md`](results_questions/FINDINGS_QUESTIONS.md) |
| **NE** · nested rules kept or set aside by answers | the rules of `PLAN_CORRECTIONS.md`'s three L final bases nested in a rule of a queue the declared ranking puts above their own, grouped in units and kept unless the hidden policy's answers in their reach speak against them, a label or a yes or no about the base's own decision, at tickets chosen in the units' reaches, beside 25 seeded draws from the same pool, at the arriving tickets and over the space, at 10 to 251 questions and zero calls, to see whether a reviewer's few answers tell the loop's exceptions from its errors better than keeping them all, setting them all aside, any ranking of the queues and compiling at once — closed 2026-12-07 | [`results_nested/FINDINGS_NESTED.md`](results_nested/FINDINGS_NESTED.md) |
| **ER** · the nested rules' lever, answered by a reviewer who errs | `PLAN_NESTED.md`'s lever, unchanged, on the same three L final bases, its answers given by 25 seeded reviewers who err at fixed rates from 1/20 to 3/4, at random, toward the guard's decision or toward keep's, a label or a yes or no, read after 50 chosen answers at the arriving tickets against `PLAN_NESTED.md`'s lines, at zero calls, to see how much of the lever survives a reviewer who errs, and which errors cost it — closed 2026-12-08 | [`results_erring/FINDINGS_ERRING.md`](results_erring/FINDINGS_ERRING.md) |
| **AG** · the nested rules' lever, asked again where one answer decides a unit | `PLAN_ERRING.md`'s lever on the same three L final bases, under 200 new seeds of its reviewer erring at random a quarter of the time, with two selectors beside `PLAN_NESTED.md`'s: where one answer, changed, would turn a unit, one asks that cell again at another arriving ticket, and the other asks the unit's heaviest cell not yet asked, a label or a yes or no, each arm read by its mean gain over another after 50 answers at the arriving tickets, at zero calls, to see whether a second look where one answer decides a unit repairs what the errors cost — closed 2026-12-08 | [`results_again/FINDINGS_AGAIN.md`](results_again/FINDINGS_AGAIN.md) |
| **RV** · the nested rules' lever, answered by the loop's own model | the loop's own model, with reasoning on and pinned to DeepInfra, asked `PLAN_QUEUE_ALONE.md`'s plain question at level 1, the catalogue, for the queue of each of the 1,743 arriving tickets in two passes, its answers standing where the hidden policy's stood on `PLAN_NESTED.md`'s lever over the same three L final bases, beside 25 shuffled reviewers wrong at as many tickets at random and `PLAN_CORRECTIONS.md`'s five at-once asks read as reviewers, at 3,494 calls, to see whether the model can tell the loop's exceptions from its errors as the hidden policy's answers did — closed 2026-12-09 | [`results_reviewer/FINDINGS_REVIEWER.md`](results_reviewer/FINDINGS_REVIEWER.md) |
| **FA** · three closed asks, asked of a model of another family | `tencent/hy3`, of another family and pinned to Tencent's fp8 endpoint, asked three closed asks in their closed plans' bytes and requests, with only the model and the pin replaced: `PLAN_FIRST_MATCH.md`'s plain question at level 3 with reasoning off and on, `PLAN_MANUAL.md`'s compile at every level, and `PLAN_REVIEWER.md`'s plain question at level 1 for the 1,743 arriving tickets in two passes, read through `PLAN_NESTED.md`'s lever, beside the loop's own model asked again on DeepInfra in the same sessions, at 8,558 calls, to see whether what those asks found was the model's or carries to another family — closed 2026-12-11 | [`results_family/FINDINGS_FAMILY.md`](results_family/FINDINGS_FAMILY.md) |
| **HD** · the loop from a base compiled once from the prose manual | `PLAN_FAMILY.md`'s compile of level 2's prose manual by the loop's own model, with reasoning off, installed as the seed of `PLAN_PLACEMENT.md`'s v1c loop under level 2's system prompt, with reasoning on, pinned to DeepInfra, under the channel at coverage 1/2, three runs an arm, told at a reported error nothing, what the base decided and by which rule, or the ticket's true queue, beside the prose compiled again at once with each `l` run's labels and without, at 97 calls, to see whether the loop repairs the one region the compile left vague and keeps the rest — closed 2026-12-12 | [`results_handed/FINDINGS_HANDED.md`](results_handed/FINDINGS_HANDED.md) |
| **ED** · at a reported error, an edit with no model, on policies it had never met | an edit that at each notice widens one rule of the queue the reviewer names, just enough to hold the ticket, places it, and never undoes an earlier notice, run under the channel at coverage 1/2 and its three draws on twenty policies of `PLAN_SENSITIVITY.md`'s family, each a list of 29 rules with one, three or six known damages, beside arms that drop one part of it, that are told only "wrong" or that hear a reviewer who errs, the ticket's own row on top, and a reference that knows the damages, read by the exact share of arrivals at zero calls, to see whether the repair `PLAN_HANDED.md` paid a model for takes one — closed 2026-12-17 | [`results_edit/FINDINGS_EDIT.md`](results_edit/FINDINGS_EDIT.md) |
| **ME** · at a reported error, a model writes the repair, beside two that cost nothing | the loops' own model, with reasoning on, pinned to DeepInfra and given no manual, told at each reported error what a damaged list decided and the right queue, and that the list is a damaged copy, writing changes a check that reads no truth keeps only if they put a noticed ticket right and wrong none that was right, asked at every notice or ten at a time, forty notices a run, under the channel at coverage 1/2 on twenty new policies of `PLAN_SENSITIVITY.md`'s family with six damages and with one, under queue names that say nothing, and on twenty copies of the hidden policy, beside `PLAN_EDIT.md`'s edit and the ticket's own row, read by the exact share of arrivals, at 1,485 calls, to see whether a model adds anything to a free repair — closed 2026-12-23 | [`results_model_edit/FINDINGS_MODEL_EDIT.md`](results_model_edit/FINDINGS_MODEL_EDIT.md) |
| **SC** · at a reported error, an edit with no model that checks itself against its own log | `PLAN_EDIT.md`'s edit, with one condition more: it keeps a log of the arrivals it decided that nobody complained about, and refuses a change that would turn more than three of them for each notice it puts right, the number the channel's coverage gives, run under that channel and its three draws on twenty new policies of `PLAN_SENSITIVITY.md`'s family, each a list of 29 rules with one, three or six known damages, beside the same edit without the check, accepted as often by a coin, and the tickets' own rows, each also under a reviewer who errs, read by the exact share of arrivals at zero calls, to see whether a repair that costs nothing can be left to run where little is wrong — closed 2026-12-27 | [`results_selfcheck/FINDINGS_SELFCHECK.md`](results_selfcheck/FINDINGS_SELFCHECK.md) |
| **DR** · at a reported error, the edit with no model when the policy changes, and when the reviewer misreads a rule | `PLAN_EDIT.md`'s edit, which never undoes an earlier notice, and `PLAN_SELFCHECK.md`'s, which also reads its log of silent decisions, run whole, without the memory and with memories that forget at the change or keep the last 500 arrivals, under the channel at coverage 1/2 and its three draws on twenty new policies of `PLAN_SENSITIVITY.md`'s family, each a list of 29 rules one of which is left out, narrowed, widened, given another queue or moved at arrival 1,000 of 2,000, from a base with six damages and from the old policy's own list, and beside it under a reviewer who misreads one rule all through the run or errs at as many arrivals scattered, read by the exact share of arrivals at zero calls, to see whether a memory that defends what was right goes on helping when it is wrong — closed 2026-12-28 | [`results_drift/FINDINGS_DRIFT.md`](results_drift/FINDINGS_DRIFT.md) |
| **MD** · at a reported error, a model writes the repair when the policy changes, and when the reviewer misreads a rule | `PLAN_MODEL_EDIT.md`'s model, with reasoning on and no manual, asked at every tenth notice to write the changes a list of 29 rules needs, told that the list may have been miscopied, that the policy may have changed and that the reviewer may misread a rule, and never which, on twenty new policies of `PLAN_SENSITIVITY.md`'s family under the channel at coverage 1/2, one run a policy and case: from the policy's own list and from one with six damages, with one rule changed at arrival 1,000 of 2,000, and from the damaged list under a reviewer who misreads one rule all through the run; once with the last 500 arrivals' notices and silent decisions and a check that weighs both, and once with the notices alone, beside `PLAN_DRIFT.md`'s two checked edits, read by the exact share of arrivals, to see whether a model is worth its price where the policy moves or the reviewer is wrong, and whether it needs the log — closed 2026-12-28 | [`results_model_drift/FINDINGS_MODEL_DRIFT.md`](results_model_drift/FINDINGS_MODEL_DRIFT.md) |
| **GL** · at a reported error, a model repairs a list a loop has grown | `PLAN_MODEL_DRIFT.md`'s model with its log, with reasoning on, pinned to DeepInfra and given no manual, asked at every tenth notice to write the changes a list needs, and able to put one rule in the place of several, on the last bases of twelve paid runs of this project's loops, each put in an order that keeps every decision its base made, and beside each on a copy of the hidden policy with six damages drawn to be as wrong, two runs a list under `PLAN_CHANNEL.md`'s channel at coverage 1/2 and the draws its loop did not grow under, beside `PLAN_DRIFT.md`'s two checked edits, read by the exact share of arrivals before the ask made after the last one, to see whether what a model adds on lists a program damaged carries to lists a loop has grown — closed 2026-12-29 | [`results_grown/FINDINGS_GROWN.md`](results_grown/FINDINGS_GROWN.md) |
| **RW** · a list a loop has grown, repaired or written again | `PLAN_GROWN.md`'s twelve lists, two runs a list under `PLAN_CHANNEL.md`'s channel at coverage 1/2 and the same draws, each repaired notice by notice by `PLAN_DRIFT.md`'s checked edit, which never forgets, beside three lists written whole at the end: the loops' own model's, with reasoning on, pinned to DeepInfra and given no manual, from the untouched list and all its notices, and again from the repaired list, asked three times a run with the run's own log picking the answer, and `PLAN_STUDENTS.md`'s decision tree fitted to what the repaired list decides at the 2,000 arrivals, read by the exact share of arrivals, to see whether a grown list is better repaired or written again, and whether a model has to be the one to write it — closed 2026-12-30 | [`results_rewrite/FINDINGS_REWRITE.md`](results_rewrite/FINDINGS_REWRITE.md) |
| **RE** · rule lists people keep, read for how their rules meet | the `CODEOWNERS` files of 149 public repositories with 16,000 stars or more, one an organisation, where the last pattern that matches a path decides who reviews it, and the filter tables of 35 firewalls somebody published, where the first rule that matches a packet decides, each read as a first-match list with no model and no call: how many pairs of rules meet and disagree, how many of those containment does not settle, whether counting conditions keeps their order, over the rules and over the files each repository has, whether one order of the actions settles them, and whether an exception stands above its default, to see whether the shape that defeats specificity in the hidden policy is found in lists its author did not write — closed 2026-12-30 | [`results_real_lists/FINDINGS_REAL_LISTS.md`](results_real_lists/FINDINGS_REAL_LISTS.md) |
| **OW** · ownership lists whose policy moved for a year, and what follows them at no cost | the 149 `CODEOWNERS` files of `PLAN_REAL_LISTS.md` as they stood a year before, and every change to their repositories since, one file of each played in order, with the right owner named at half of the arrivals the list gets wrong: the old list untouched, one that writes each file down, one that writes its folder, `PLAN_EDIT.md`'s edit carried to paths, the same with `PLAN_DRIFT.md`'s log and window, a folder that climbs as far as its own silence lets it, and a reference told the whole region of the line in force, with no model and no call, to see whether what the edits learned on policies a program drew carries to lists people changed, and how much a free rule leaves for a model — closed 2026-12-30 | [`results_real_drift/FINDINGS_REAL_DRIFT.md`](results_real_drift/FINDINGS_REAL_DRIFT.md) |
| **OM** · ownership lists that are moving, and what a model adds to the free rules | 145 repositories nobody here had read, of 3,000 to 15,999 stars, one an owner, and of them the 33 whose `CODEOWNERS` was wrong at one arrival in twenty or more in the first quarter of a year, as `PLAN_REAL_DRIFT.md`'s climbing folder was told of it: from the second quarter on, at every notice, `deepseek/deepseek-v4-flash` with reasoning on, pinned to DeepInfra, is shown the file, its new owner and what surrounds it, and says which other files go to that owner, behind a check that reads what the arm had decided in silence, beside a program in its place that hands over the whole line that had just failed, that plan's free arms and its reference, read over the arrivals after the first quarter, to see whether a model that reads names is worth paying for where a list is moving — closed 2026-12-31 | [`results_real_model/FINDINGS_REAL_MODEL.md`](results_real_model/FINDINGS_REAL_MODEL.md) |
| **BI** · ownership lists that start from nothing, and what a free program writes | 164 public repositories of 3,000 stars or more, one an organisation, and the first year after each wrote its `CODEOWNERS`, born from 2017 to 2025: every change to the main branch, one file of each played in order against the list in force that day, with the right owner named at half of the arrivals a program gets wrong, for seven programs with no model and no call that start with no list at all, among them `PLAN_REAL_MODEL.md`'s, which hands over the whole rule that had just failed, and one that writes the cheapest list again at every notice, beside the list as it was born, left alone and repaired, and a reference told the whole region of the line in force, to see how far rules written from what goes wrong come to decide what follows, what a first list is worth, and how much is left for a model — closed 2026-12-31 | [`results_real_births/FINDINGS_REAL_BIRTHS.md`](results_real_births/FINDINGS_REAL_BIRTHS.md) |
| **CM** · the same notices, asked of a more capable model and of the first again | 237 of the 1,790 questions `PLAN_REAL_MODEL.md`'s session had asked about 29 of its ownership lists, at most ten a list, each resting on a file that changed hands after the new model's training data end, rebuilt from the kept answers and sent again byte for byte to Claude Sonnet 5.5 on Anthropic's own API, reasoning at high effort, and in the same minutes to `deepseek/deepseek-v4-flash` on DeepInfra, beside that model's closed answers and five free rules at the same notices, read for how often each moves exactly the files the list in force would and with no list played, to see whether a better model is worth the lists nobody here has read — closed 2027-01-01 | [`results_real_capable/FINDINGS_REAL_CAPABLE.md`](results_real_capable/FINDINGS_REAL_CAPABLE.md) |
| **AK** · ownership lists that are moving, and a program that asks whoever complains | 28 repositories nobody here had read, of 500 to 2,999 stars, one an organisation, whose `CODEOWNERS` was wrong at one arrival in twenty or more in the first quarter of a year, and every change to them after it, one file of each played in order, with the right owner named at half of the arrivals a program gets wrong: a program with no model that at each of those complaints asks the same person up to three times whose another file is, and writes the pattern that the replies leave, beside nine free rules that ask nothing, beside one of them that spends as many replies on having its next decisions checked, beside the same told of every error, and beside a reference that never errs, asked of a reviewer who always knows and of one who does not know one file in four and is wrong at one reply in ten, to see whether what was read on closed lists carries to new ones and what any model there would have to beat — closed 2027-01-02 | [`results_real_asking/FINDINGS_REAL_ASKING.md`](results_real_asking/FINDINGS_REAL_ASKING.md) |

**The two `P`/`B` rows have a write-up.**
[`PAIRWISE_WRITEUP.md`](PAIRWISE_WRITEUP.md) presents both threads as one result
instead of fifteen sections: the proposer answers the pairwise question well and
the answer contains almost no priority, with the free baseline that makes the
second half readable, the mechanism that joins the two, and the four things that
could have been blamed and were each ruled out by a free measurement. **It owns no
figure** — every number in it names the record that owns it, its surface and its
pool.

**The rows from `U` to `GL` have one too.** [`LOOP_WRITEUP.md`](LOOP_WRITEUP.md)
reads the 43 threads that asked the founding question on rung 2's engine as one
result: the rules are reused and mostly wrong from birth, the model writes the whole
policy in one answer when it is handed it, and what the loop lacks is to hear of its
errors, an order for its rules and a way to keep its corrections. It leaves out `L`,
`Y` and `H`, which belong to the pairwise thread and to rung 3, sets the published
work beside the result, and **owns no figure** either.

Each FINDINGS carries its **dated errata in place**: rungs 3 and 4 were
re-measured on August 8, 2026 and their headline figures moved, and on August 24,
2026 `FINDINGS3.md` §8 withdrew a conclusion of its own that §9 then measured
directly. In both cases the original text is kept beside the correction rather
than replaced. **Read the erratum before citing any number.**
[`IDEAS.md`](IDEAS.md) keeps what remains open, including the known technical
debt.

> **From "Rung 1" onwards, this file describes the specification and the
> operating procedure of that rung.** They remain valid as procedure, not as
> project status.

### Three documents that read the records instead of adding to them

Three more files sit at the root, and until recently nothing indexed them:
[`ARBITRATION_REPORT.md`](ARBITRATION_REPORT.md), the report on *which rule wins
when several match and disagree*, written against the records as they stood on
2026-08-16; [`CHAT_SUMMARY.md`](CHAT_SUMMARY.md), the summary of the
conversation of August 11, 2026, reviewed once against the records it cites —
on August 12, which its own header says is still the last review — and corrected
in four places since; and [`EXTERNAL_REVIEW.md`](EXTERNAL_REVIEW.md), a reading
of the project written from outside it on 2026-08-29 by a model that had only the
public tree, adjudicated line by line against the code and the records, with the
plan that came out of the contrast. **None owns a figure and none is a record.**
They cite, with the record that owns each number named; where one disagrees with
a record, the record wins; and all three carry their own dated errata in place,
exactly as the FINDINGS do.

**A fourth root document is not one of these three.**
[`PAIRWISE_WRITEUP.md`](PAIRWISE_WRITEUP.md) also owns no figure and also cites
with the owner named, but it is not a reading of the records against each other —
it is the **write-up** of one thread's result, and it is indexed above with the
rungs it belongs to. It is the deliverable; these three are the criticism. **Nor is a
fifth**, [`LOOP_WRITEUP.md`](LOOP_WRITEUP.md), the write-up of the founding-question
threads, indexed there too.

**They are worth the detour before writing a new analysis**, which is what §9.8
of the first is about: it re-derived three corrections the second had already
made, by another route and without knowing them. **The third document is that
warning coming true a second time**: its §1.4 records that the review's headline
recommendation restates a limit §9.1 of the first already had written down, this
time from a reader who had seen neither. Three independent readings converging is
evidence for the conclusions — and a warning that this repository already
contains analysis a new document may be repeating. §4, rule C of
[`PLAN_PAIRWISE.md`](PLAN_PAIRWISE.md) turns that into a step rather than a
suggestion.

---

## Reproducing the four rungs

**All of this costs zero API calls and runs on the standard library**, no venv.
These are the measurements that underpin the four records; next to each command,
what it should print.

```bash
# --- RUNG 1 · the engine ceiling and the frontier ------------------------
python3 -m harness.ceiling_check      # specificity engine vs. design order
python3 run_experiment.py frontier    # the keep_k mocks and the cache baseline
python3 -m harness.default_rule_control  # the same ceiling with the catch-all at
                                      # its true rank, beside the published row

# --- RUNG 2 · hybrid engine: subsumption + declared priority -------------
python3 -m rung2.ceiling_check2    # STOP 0 of rung 2; must PASS
python3 -m rung2.ceiling_check2_space  # the same ceiling over the 134,400
                                   # combinations, and what the 199 edges buy
python3 -m rung2.compare_runs results2/llm_run2_*.json   # the 8 runs
python3 -m rung2.note_audit  results2/llm_run2_*.json    # attributes and notes

# --- RUNG 3 · order by search over the corpus ----------------------------
python3 -m rung3.order_search      # coverage bound, greedy order, splits
python3 -m rung3.budget_and_balance  # label curve and balanced greedy

# --- RUNG 4 · order learned from a feedback channel ----------------------
python3 -m rung4.sweep             # coverage/asymmetry/delay/noise sweeps

# --- A · the sensitivity family, a control on rung 1 ----------------------
python3 -m sensitivity.generator_check   # A-g1..A-g4, blocking, first and alone
python3 -m sensitivity.sweep             # 13 ρ bins × 100 draws; gated on §0
python3 -m sensitivity.sweep --dry-run   # draws everything, writes nothing

# --- I · ILP as a competitor, on the tickets the proposer saw -------------
python3 -m ilp.induce_check              # I-g1..I-g4, blocking, first and alone
python3 -m ilp.compare                   # the four rows; gated on §0 and §1
python3 -m ilp.labels                    # POST-HOC · who had the labels, §5's erratum
python3 -m ilp.margin                    # POST-RUN · where the inducer's margin comes from, ~35 s
python3 -m ilp.chosen                    # POST-RUN · the inducer on the queues the proposer chose

# --- AUDIT of the optimizer that produced rungs 3 and 4 ------------------
python3 -m rung3.optimizer_check   # optimizer ceiling: must give 1.0000
python3 -m rung3.optimizer_check_wt  # idem for the class-weighted objective
python3 -m rung3.order_search_ls   # rung 3 redone with the audited optimizer (33 min)
python3 -m rung4.sweep_ls          # rung 4 redone with the audited optimizer (42 min)
python3 -m rung3.budget_and_balance_ls  # label curve and balanced objective (28 min)

# --- THE ORDERS BEHIND THOSE FIGURES, compared as orders ------------------
python3 -m rung3.order_metrics_run # regenerates and measures orders (12 min)
python3 -m rung3.order_metrics_run --checks   # parity gate only (6 min)
python3 -m rung3.order_metrics_corpus  # the same orders over the corpus (7 min)
python3 -m rung3.order_metrics_corpus --s-e-argmin  # amends its own record in place
python3 -m rung3.rank_transfer     # joins the two records above (seconds)
python3 -m rung3.order_metrics_touched  # the space, restricted to the points
                                      # the corpus touches (7 min)
python3 -m rung3.order_metrics_touched --checks   # its four gates only

# --- P · pairwise judgement (the free half) -------------------------------
python3 -m rung3.floor_by_pool     # what a no-search order scores, both pools
python3 -m rung2.pair_benchmark    # the 199 labelled pairs and their witnesses
python3 -m rung2.pair_benchmark --checks       # its three gates only
python3 -m rung3.queue_hierarchy_floor  # what a queue ranking scores (4 min)
python3 -m rung2.pair_judgement_baselines  # what the stage C rate is made of
python3 -m rung3.declared_order    # the three scorings + the control (6 min)
python3 -m rung3.edge_direction    # is the direction right, and would right help
python3 -m rung3.edge_budget       # does the channel pay with more edges (3 min)

# --- B · the proposer at 1,600 (the free half) ----------------------------
python3 -m rung2.pair_sample_1600  # the nested 1,600-pair sample and its gates
python3 -m rung3.edge_sides        # what each side of the split BUYS
python3 -m rung3.mfas_compilation  # is it the answers or the compilation
python3 -m rung3.edge_dropping     # does deliberate dropping beat chance
python3 -m rung3.answer_asymmetry  # why it names rule_b more often
python3 -m rung3.filter_headroom   # how much any selection could have shown
python3 -m rung3.filter_space      # the same cuts, scored on the space
python3 -m rung3.identical_rules   # rules written twice, with two queues
python3 -m rung3.copy_births       # why rung 1 wrote them again
```

The two scorings of that thread take the records it produced, so they carry
their source and destination explicitly:

```bash
python3 -m rung3.edge_direction --source results2/pair_judgement_1600.json \
    --out results3/edge_direction_1600.json --split results2/pair_sample_1600.json
python3 -m rung3.declared_order --source results2/pair_judgement_1600.json \
    --out results3/declared_order_1600.json --split results2/pair_sample_1600.json \
    --accuracy results3/edge_direction_1600.json
```

**The three commands of those threads that cost money are not in the blocks
above**, and none of them runs while §0 of **the plan that governs the run** is
unsigned — a gate refuses before the client is even constructed. **Which plan is
an argument, because there is more than one**: until 2026-08-25 the gate read
`PLAN_PAIRWISE.md` whatever it was gating, so a 1,600-pair run would have found
that closed thread's signature, reported `ok`, and spent 1,200 calls on rows
nobody had signed. `--dry-run` builds every question, checks every gate and spends
nothing:

```bash
python3 -m rung2.pair_judgement --hidden  --dry-run   # 170 calls if run
python3 -m rung2.pair_judgement --learned --dry-run   # 400 calls if run
python3 -m rung2.pair_judgement --learned --budget 1600 \
    --sample results2/pair_sample_1600.json --reuse --dry-run  # 1200 if run
```

The first two are gated on [`PLAN_PAIRWISE.md`](PLAN_PAIRWISE.md), the third on
[`PLAN_PROPOSER_1600.md`](PLAN_PROPOSER_1600.md). The third also refuses without
`--reuse` or `--reask-all`: §2 of its plan makes that a decision about money, and
the module will not take a default for it.

**[`PLAN_REUSE.md`](PLAN_REUSE.md) closed on 2026-09-30**, the founding question on
rung 2's engine. Sergi signed §0 on 2026-09-29 and an amendment to §1 the next day
— the proposer's calls do not reason — each before any figure it governs existed.
Its record is [`results_reuse/FINDINGS_REUSE.md`](results_reuse/FINDINGS_REUSE.md).
Its gate reads that plan and no other, requires both signatures, and guards all
five of its writers, the free ones too.

Stages A and C are free, and they reproduce from the committed records. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same draws back. A paid run does not start without Sergi asking for it.

```bash
python3 -m reuse.run --dry-run            # U-g1..U-g4, blocking; writes nothing
python3 -m reuse.readout                  # Stage A · the eight n=100 records
python3 -m reuse.score                    # Stage C · the five rows, from the runs
python3 -m reuse.structure                # POST-RUN · the bases, read for Stage E
.venv/bin/python -m reuse.run --smoke     # Stage B · spends · only on Sergi's say
.venv/bin/python -m reuse.run --rep 1     # then --rep 2 and --rep 3, never in parallel
```

**[`PLAN_FIDELITY.md`](PLAN_FIDELITY.md) closed on 2026-10-04**: the founding
question in its cleanest form. Sergi signed §0 on 2026-10-02, before any of its
figures existed. On a case a compiled rule decided, would the model, asked
afresh, have chosen the same queue, and been right more often than the rule? It
re-asked the model on prompts rebuilt from `PLAN_REUSE.md`'s Stage B records, so
nothing was re-run. Its record is
[`results_fidelity/FINDINGS_FIDELITY.md`](results_fidelity/FINDINGS_FIDELITY.md).
Its gate reads that plan and no other, counts every signature line, and guards
all three of its writers, the free ones too.

Stages A and C are free, and they reproduce from the committed records. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same answers back. A paid session does not start without Sergi asking for
it, and one that is interrupted resumes where it stopped.

```bash
python3 -m fidelity.ask --dry-run                  # F-g1..F-g4, blocking; writes nothing
python3 -m fidelity.sample                         # Stage A · the draw and the free readout
python3 -m fidelity.score                          # Stage C · the five rows, from the sessions
.venv/bin/python -m fidelity.ask --session smoke   # Stage B · spends · only on Sergi's say
.venv/bin/python -m fidelity.ask --session births  # then base1, base2, base3, ticket_only
```

Their destinations are guarded by `harness/record_guard.py`: those records cost
money and a re-run does not give the same thing back.

**[`PLAN_EDGES.md`](PLAN_EDGES.md) closed on 2026-10-05**: what the edges the
proposer declared at write time bought, once `PLAN_REUSE.md`'s growing base gave
them material. Sergi signed §0 on 2026-10-05, before any of its figures existed.
It rebuilt each Stage B run from its record and scored the edges three ways: on
the cases they decided, against a coin over their directions, and over the
function. Its record is
[`results_edges/FINDINGS_EDGES.md`](results_edges/FINDINGS_EDGES.md). Its gate
reads that plan and no other, and guards both of its writers.

**It spends nothing.** It reproduces from the committed records in about two
minutes, most of it the suite inside its first check.

```bash
python3 -m edges.score --dry-run   # W-g1..W-g4, blocking; writes nothing
python3 -m edges.score             # the census, W-a to W-c, and W-d
python3 -m edges.readings          # POST-RUN · the readings the verdicts needed
```

**[`PLAN_PRIMACY.md`](PLAN_PRIMACY.md) closed on 2026-10-05**: where the
presentation slot decides the pairwise answers `PLAN_PROPOSER_1600.md` paid for,
and whether it does anything else to them. Sergi signed §0 on 2026-10-05, before
any of its figures existed. It reads the 1,600 answers with the truth per pair
and checks first that every slot was the seeded deal, the premise of every floor
it reports. Its record is
[`results_primacy/FINDINGS_PRIMACY.md`](results_primacy/FINDINGS_PRIMACY.md). Its
gate reads that plan and no other, and guards its one writer.

**It spends nothing.** It reproduces from the committed records in about a
minute, nearly all of it the suite inside its first check.

```bash
python3 -m primacy.score --dry-run   # L-g1..L-g4, blocking; writes nothing
python3 -m primacy.score             # L-a, L-b, and the readings of L-c
```

**[`PLAN_WHY.md`](PLAN_WHY.md) closed on 2026-10-05**: what the proposer says it
is doing in the sentence it wrote beside each pairwise answer, against what it
does. Sergi signed §0 on 2026-10-05, before any held-out sentence was coded. Its
codebook was frozen on a development set, Stage D's and Stage C's sentences, and
its rows read the batch answered the next day. Its record is
[`results_why/FINDINGS_WHY.md`](results_why/FINDINGS_WHY.md). Its gate reads that
plan and no other, and guards its one writer.

**It spends nothing.** It reproduces from the committed records in about a
minute, nearly all of it the suite inside its first check.

```bash
python3 -m why.score --dry-run   # Y-g1..Y-g4, blocking; writes nothing
python3 -m why.score             # Y-a to Y-d, and the readings of Y-e
```

**[`PLAN_AUTHORSHIP.md`](PLAN_AUTHORSHIP.md) closed on 2026-10-06**: Stage E,
declaration imposed at write time, on `PLAN_REUSE.md`'s loop. Sergi signed §0 on
2026-10-05, before any of its figures existed. Under its protocol, v1e, a rule
that overlaps another is refused until the proposer declares it an exception to
it or a default under it, nested rules included. Its record is
[`results_authorship/FINDINGS_AUTHORSHIP.md`](results_authorship/FINDINGS_AUTHORSHIP.md).
Its gate reads that plan and no other, and guards both of its writers. Its
Stage A writes nothing: the baseline is `reuse/structure.py`'s reading of
`PLAN_REUSE.md`'s bases, in that plan's block above, with `PLAN_EDGES.md`'s
table, and `E-g2` reproduces both.

Stage C is free, and it reproduces from the committed records. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same rules back. A paid run does not start without Sergi asking for it, and
one that is interrupted resumes where it stopped.

```bash
python3 -m authorship.run --dry-run            # E-g1..E-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m authorship.score   # Stage C · E-a to E-d, and E-e
PYTHONHASHSEED=0 python3 -m authorship.refused # POST-RUN · the refused declarations
.venv/bin/python -m authorship.run --smoke     # Stage B · spends · only on Sergi's say
.venv/bin/python -m authorship.run --rep 1     # then --rep 2 and --rep 3, never in parallel
```

**[`PLAN_OVERLAP.md`](PLAN_OVERLAP.md) closed on 2026-10-07**: Stage E's question
asked again, with the proposer kept overlapping if it would be. Sergi signed §0
on 2026-10-06, before any of its figures existed. Under its protocol, v2e, the
proposer is told that overlap is normal, as rung 2's v2 tells it, and is
required to declare only against the rules of another queue it overlaps. Its
record is
[`results_overlap/FINDINGS_OVERLAP.md`](results_overlap/FINDINGS_OVERLAP.md). Its
gate reads that plan and no other, and guards both of its writers. Its Stage A
writes nothing: the baselines are `PLAN_REUSE.md`'s and `PLAN_AUTHORSHIP.md`'s
records, read by the instrument Stage C uses, and `O-g2` reproduces every figure
§0 takes from them.

Stage C is free, and it reproduces from the committed records. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same rules back. A paid run does not start without Sergi asking for it, and
one that is interrupted resumes where it stopped.

```bash
python3 -m overlap.run --dry-run              # O-g1..O-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m overlap.score     # Stage C · O-a to O-c, and O-d
PYTHONHASHSEED=0 python3 -m overlap.readings  # POST-RUN · the run that overlapped
PYTHONHASHSEED=0 python3 -m overlap.readings_v1  # POST-RUN · the same, over v1
.venv/bin/python -m overlap.run --smoke       # Stage B · spends · only on Sergi's say
.venv/bin/python -m overlap.run --rep 1       # then --rep 2 and --rep 3, never in parallel
```

**[`PLAN_BLIND.md`](PLAN_BLIND.md) closed on 2026-10-12**: whether declaration
carries direction beyond the security keyword, the one attribute behind nearly
every edge declared before it. Sergi signed §0 on 2026-10-11, before any of its
figures existed. Under its protocol, v2b, the proposer drafts its rule on an
impasse with no rule shown, and a placement round then asks for the same rule,
placed against every rule of another queue it overlaps. Every row is read where
the keyword is absent. Its record is
[`results_blind/FINDINGS_BLIND.md`](results_blind/FINDINGS_BLIND.md). Its gate
reads that plan and no other, and guards its three writers. Its Stage A writes
nothing: the baselines are the three earlier protocols' records, read by the
instrument Stage C uses, and `K-g2` reproduces every figure §0 takes from them.

Stage C is free, and it reproduces from the committed records. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same rules back. A paid run does not start without Sergi asking for it, and
one that is interrupted resumes where it stopped.

```bash
python3 -m blind.run --dry-run                # K-g1..K-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m blind.score       # Stage C · K-a to K-e, and K-f
PYTHONHASHSEED=0 python3 -m blind.readings    # POST-RUN · K-d under other directions
PYTHONHASHSEED=0 python3 -m blind.cycles      # POST-RUN · why run 1 closed cycles
PYTHONHASHSEED=0 python3 -m blind.closure     # POST-RUN · what the transitive order would decide
PYTHONHASHSEED=0 python3 -m blind.yielding    # POST-RUN · which edge of a cycle should yield
.venv/bin/python -m blind.run --smoke         # Stage B · spends · only on Sergi's say
.venv/bin/python -m blind.run --rep 1         # then --rep 2 and --rep 3, never in parallel
```

**[`PLAN_SCREEN.md`](PLAN_SCREEN.md) closed on 2026-10-15**: what the screen of
compiled rules does to the model. Sergi signed §0 on 2026-10-14, before any of
its figures existed. It asked the model, under prompt v1 and with reasoning
off, every ticket of `PLAN_FIDELITY.md`'s draw with the ticket alone, twice, and
set the answers beside that plan's answers with the screen, on decisions whose
tickets nobody had asked without one. Its record is
[`results_screen/FINDINGS_SCREEN.md`](results_screen/FINDINGS_SCREEN.md). Its
gate reads that plan and no other, and guards its three writers. `fidelity/` is
called by it and not edited.

Stages A and C are free, and they reproduce from the committed records.
**Stage B spent**: its records are guarded, and a re-run neither overwrites them
nor gives the same answers back. A paid session does not start without Sergi
asking for it, and one that is interrupted resumes where it stopped.

```bash
python3 -m screen.ask --dry-run                   # V-g1..V-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m screen.sample         # Stage A · the populations, the free readout
PYTHONHASHSEED=0 python3 -m screen.score          # Stage C · V-a to V-d, and V-e
.venv/bin/python -m screen.ask --session smoke    # Stage B · spends · only on Sergi's say
.venv/bin/python -m screen.ask --session anchor   # then --session ticket_only, never in parallel
```

**[`PLAN_BOUND.md`](PLAN_BOUND.md) closed on 2026-10-17**: how much of the
residue between rung 3's best searched order and its coverage bound is slack.
Sergi signed §0 on 2026-10-17, before any of its figures existed. It packs
cycles of cases each of whose right rules are all wrong for the next, which no
order can all get right, into a certificate of cases every order loses. The
certificate is checked from the masks alone, on the instances the audited
search ran on. Its record is
[`results_bound/FINDINGS_BOUND.md`](results_bound/FINDINGS_BOUND.md). Its gate
reads that plan and no other, and guards its one writer.

**It spends nothing.** It reproduces from the committed records in about two
minutes, nearly all of it the suite inside its first check.

```bash
python3 -m bound.score --dry-run           # H-g1..H-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m bound.score    # H-a to H-d, and the readings of H-e
```

**[`PLAN_RANKING.md`](PLAN_RANKING.md) closed on 2026-10-17**: what the model
states when asked to rank the queues. Sergi signed §0 on 2026-10-17, before any
of its figures existed. It asked the model, with reasoning off, for the one
order between the eight queues that decides which wins a contested ticket. The
question named the queues and nothing else, in twelve presentation orders, each
asked twice, and every answer was scored as a lookup over rung 1's 577 rules.
Its record is
[`results_ranking/FINDINGS_RANKING.md`](results_ranking/FINDINGS_RANKING.md).
Its gate reads that plan and no other, and guards its three writers. `rung3/`,
`rung2/` and `blind/` are called by it and not edited.

Stages A and C are free, and they reproduce from the committed records in about
ten minutes each. Nearly all of that is the first check's enumeration of the
40,320 hierarchies and the suite inside it. **Stage B spent**: its records are
guarded, and a re-run neither overwrites them nor gives the same answers back. A
paid session does not start without Sergi asking for it.

```bash
python3 -m ranking.ask --dry-run                  # M-g1..M-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m ranking.sample        # Stage A · the presentations, the revealed rankings
PYTHONHASHSEED=0 python3 -m ranking.score         # Stage C · M-a to M-e, and M-f
PYTHONHASHSEED=0 python3 -m ranking.yielding      # POST-RUN · which edge of a cycle yields, under its rankings
.venv/bin/python -m ranking.ask --session smoke   # Stage B · spends · only on Sergi's say
.venv/bin/python -m ranking.ask --session session # then the session, never in parallel
```

**[`PLAN_STUDENTS.md`](PLAN_STUDENTS.md) closed on 2026-10-18**: what the
proposer's rules buy over a learner fitted to its answers. Sergi signed §0 on
2026-10-18, before any of its figures existed. It trained three students on the
queues the proposer named at the escalations, and on nothing else: a pruned
decision tree whose leaves are rules of the frozen DSL, a logistic regression,
and the cache's retrieval. It set them beside the rules written from the same
answers, on rung 1's record and on `PLAN_REUSE.md`'s three runs. Its record is
[`results_students/FINDINGS_STUDENTS.md`](results_students/FINDINGS_STUDENTS.md).
Its gate reads that plan and no other, and guards its one writer. `ilp/`,
`rung3/` and `edges/` are called by it and not edited.

**It spends nothing.** It reproduces from the committed records in about five
and a half minutes, about half of it the suite inside its first check.

```bash
python3 -m students.score --dry-run           # T-g1..T-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m students.score    # T-a to T-e, and the readings of T-f
PYTHONHASHSEED=0 python3 -m students.readings # POST-RUN · the three readings it left open
```

**[`PLAN_ESCALATIONS.md`](PLAN_ESCALATIONS.md) closed on 2026-10-19**: what a
reviewer's labels at the escalations buy the order. Sergi signed §0 on
2026-10-19, before any of its figures existed. It handed rung 3's search the
truth of sets of rung 1's train-half escalations, at the audit's label budgets
and with the audit's own instrument, and set each beside that record's own
random draws of train cases at the same budget. Three rules chose which
escalations to label first. Its record is
[`results_escalations/FINDINGS_ESCALATIONS.md`](results_escalations/FINDINGS_ESCALATIONS.md).
Its gate reads that plan and no other, and guards its one writer. `rung3/`,
`students/` and `reuse/` are called by it and not edited.

**It spends nothing.** It reproduces from the committed records in about twelve
minutes, about a third of it the suite inside its first check.

```bash
python3 -m escalations.score --dry-run          # J-g1..J-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m escalations.score   # J-a to J-e, and the readings of J-f
```

**[`PLAN_SPOTCHECK.md`](PLAN_SPOTCHECK.md) closed on 2026-10-19**: what a random
audit of the system's decisions buys beside the escalations. Sergi signed §0 on
2026-10-19, before any of its figures existed. It handed rung 3's search the
truth of every train-half escalation and of a random draw of the cases rung 1's
engine decided itself, at the optimizer audit's label budgets and in nested
draws, and read each order between the escalations alone and the whole train
half. The decisions alone were read beside, on the same draws. Its record is
[`results_spotcheck/FINDINGS_SPOTCHECK.md`](results_spotcheck/FINDINGS_SPOTCHECK.md).
Its gate reads that plan and no other, and guards its one writer.
`escalations/`, `rung3/` and `reuse/` are called by it and not edited.

**It spends nothing.** It reproduces from the committed records in about fifteen
minutes, about a sixth of it the suite inside its first check.

```bash
python3 -m spotcheck.score --dry-run          # N-g1..N-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m spotcheck.score   # N-a to N-e, and the readings of N-f
PYTHONHASHSEED=0 python3 -m spotcheck.readings  # POST-RUN · which tickets teach T3_ENGINEERING
```

**[`PLAN_UNREACHED.md`](PLAN_UNREACHED.md) closed on 2026-10-20**: what the rules
no label reaches hold, and what deferring them buys. Sergi signed §0 on
2026-10-20, before any of its figures existed. It took the rules no labelled
case matches, which rung 3's search leaves where its start put them, and moved
them in the escalations' order and the whole train half's: each alone to the
front, read with the truth, and all below every reached rule, without it,
beside random placements of the same rules. The optimizer audit's label curve
was read the same way. Its record is
[`results_unreached/FINDINGS_UNREACHED.md`](results_unreached/FINDINGS_UNREACHED.md).
Its gate reads that plan and no other, and guards its one writer.
`escalations/`, `spotcheck/`, `rung3/` and `reuse/` are called by it and not
edited.

**It spends nothing.** It reproduces from the committed records in about eleven
minutes, about a third of it the suite inside its first check.

```bash
python3 -m unreached.score --dry-run          # Z-g1..Z-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m unreached.score   # Z-a to Z-e, and the readings of Z-f
PYTHONHASHSEED=0 python3 -m unreached.keyword_half  # POST-RUN · what the keyword holds over the space
```

**[`PLAN_MANUAL.md`](PLAN_MANUAL.md) closed on 2026-10-21**: the authority
channel, the policy given to the proposer at three levels. Sergi signed §0 on
2026-10-21, before any of its figures existed.
- **The levels.** It handed the model the policy, with reasoning off, as a
  catalogue of what each queue is for, as that catalogue with a prose manual,
  and as the 29 rules as text.
- **The shapes.** It ran each level, and the bare names beside them, compiled
  once in one answer and inside `PLAN_REUSE.md`'s loop.

Its record is
[`results_manual/FINDINGS_MANUAL.md`](results_manual/FINDINGS_MANUAL.md). Its
gate reads that plan and no other, and guards its four writers. `rung2/`,
`reuse/`, `edges/`, `blind/` and `rung3/` are called by it and not edited.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stages B1 and B2
spent**: their records are guarded, and a re-run neither overwrites them nor
gives the same answers back. A paid run does not start without Sergi asking for
it. B2's twelve runs take over an hour between them, so they ran in Sergi's
terminal.

```bash
python3 -m manual.run --dry-run                  # G-g1..G-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m manual.sample        # Stage A · the texts, the prompts, the references
PYTHONHASHSEED=0 python3 -m manual.score         # Stage C · G-a to G-f, and G-g
PYTHONHASHSEED=0 python3 -m manual.readings      # POST-RUN · three readings Stage C left free
PYTHONHASHSEED=0 python3 -m manual.after_readings  # POST-RUN · the first, on K-a's own surface
PYTHONHASHSEED=0 python3 -m manual.notes         # POST-RUN · the notes, on a codebook frozen on the first runs
.venv/bin/python -m manual.ask --session smoke   # Stage B1 · spends · only on Sergi's say
.venv/bin/python -m manual.ask --session session # then the session, never in parallel
.venv/bin/python -m manual.run --smoke           # Stage B2 · spends · twenty cases at level 3
.venv/bin/python -m manual.run --level 0 --rep 1 # then the twelve runs, in §2.5's order
```

**[`PLAN_APPLY.md`](PLAN_APPLY.md) closed on 2026-10-24**: the rules applied
ticket by ticket, with and without the screen. Sergi signed §0 on 2026-10-23,
before any of its figures existed.
- **What it asked.** It took every escalation of `PLAN_MANUAL.md`'s twelve loop
  runs whose screen was not empty, and asked it again on one day, with
  reasoning off, each prompt twice. One arm got the escalation's own prompt,
  screen and all, rebuilt from the records. The other got the ticket alone,
  under the same system prompt and v1's empty base. The ticket alone was also
  asked under the bare names.
- **Why.** At the escalations the proposer applied the rules it was given far
  below the exactness with which it transcribes them, and nothing had
  separated the screen's pull from the application itself.

Its record is
[`results_apply/FINDINGS_APPLY.md`](results_apply/FINDINGS_APPLY.md). Its gate
reads that plan and no other, and guards its three writers. `manual/`,
`fidelity/` and `rung2/` are called by it and not edited.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same answers back. A paid run does not start without Sergi asking for it. Each
pass took over an hour, so they ran in Sergi's terminal.

```bash
python3 -m apply.ask --dry-run                                # X-g1..X-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m apply.sample                      # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m apply.score                       # Stage C · X-a to X-f, and X-g
PYTHONHASHSEED=0 python3 -m apply.providers                   # POST-RUN · each row within one provider's answers
PYTHONHASHSEED=0 .venv/bin/python -m apply.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m apply.ask --session pass1  # then pass 1, then pass 2, never in parallel
```

**[`PLAN_QUEUE_ALONE.md`](PLAN_QUEUE_ALONE.md) closed on 2026-10-24**: the
queue asked alone, without a rule to write. Sergi signed §0 on 2026-10-24,
before any of its figures existed.
- **What it asked.** It took `PLAN_APPLY.md`'s ticket prompts and asked them
  again on one day, each twice, every call pinned to one provider, in three
  arms. One is `PLAN_APPLY.md`'s ticket arm, which asks for a rule. One keeps
  that arm's impasse framing and asks for the queue alone. One asks plainly for
  the queue.
- **Why.** With the rules in its prompt and no screen, the proposer still
  misapplied them at the escalations, inside a prompt that frames the ticket as
  an impasse and asks for a rule. Nothing had separated the rule-writing task
  from the application.

Its record is
[`results_queue_alone/FINDINGS_QUEUE_ALONE.md`](results_queue_alone/FINDINGS_QUEUE_ALONE.md).
Its gate reads that plan and no other, and guards its three writers. `apply/`,
`manual/`, `fidelity/` and `rung2/` are called by it and not edited.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same answers back. A paid run does not start without Sergi asking for it. Each
pass took under an hour, in Sergi's terminal.

```bash
python3 -m queue_alone.ask --dry-run                                # QA-g1..QA-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m queue_alone.sample                      # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m queue_alone.score                       # Stage C · QA-a to QA-f, and QA-g
PYTHONHASHSEED=0 python3 -m queue_alone.orders                      # POST-RUN · where the order errors go
PYTHONHASHSEED=0 .venv/bin/python -m queue_alone.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m queue_alone.ask --session pass1  # then pass 1, then pass 2, never in parallel
```

**[`PLAN_FIRST_MATCH.md`](PLAN_FIRST_MATCH.md) closed on 2026-10-25**: the
first match, asked by name and with reasoning on. Sergi signed §0 on
2026-10-25, before any of its figures existed.
- **What it asked.** It took `PLAN_QUEUE_ALONE.md`'s plain prompts at level 3
  and asked them again on one day, each twice, every call pinned to one
  provider, in three arms. One is that plan's plain question for the queue. One
  asks for the identifier of the rule that applies before its queue. One asks
  the plain question with reasoning on.
- **Why.** Asked plainly with the 29 rules in its prompt, the model still
  passed over the first rule that matches, on a quarter of the escalated
  decisions, and nearly always to the next one. Nothing had separated finding
  the first match from naming its queue, or either from thinking it through.

Its record is
[`results_first_match/FINDINGS_FIRST_MATCH.md`](results_first_match/FINDINGS_FIRST_MATCH.md).
Its gate reads that plan and no other, and guards its three writers.
`queue_alone/`, `apply/`, `manual/`, `fidelity/` and `rung2/` are called by it
and not edited.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same answers back. A paid run does not start without Sergi asking for it. Each
pass took under twenty minutes, in Sergi's terminal.

```bash
python3 -m first_match.ask --dry-run                                # FM-g1..FM-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m first_match.sample                      # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m first_match.score                       # Stage C · FM-a to FM-f, and FM-g
PYTHONHASHSEED=0 .venv/bin/python -m first_match.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m first_match.ask --session pass1  # then pass 1, then pass 2, never in parallel
```

**[`PLAN_REASONED_RULE.md`](PLAN_REASONED_RULE.md) closed on 2026-10-25**: the
rule written with reasoning on. Sergi signed §0 on 2026-10-25, before any of
its figures existed.
- **What it asked.** It took `PLAN_QUEUE_ALONE.md`'s rule and plain prompts at
  level 3 and asked them again on one day, each twice, every call pinned to
  one provider, in four arms: the rule-writing prompt and the plain question,
  each with reasoning off and on. No prompt is new.
- **Why.** With reasoning on, the plain question had applied the 29 rules on
  every escalated decision. The loop's proposer is asked for a rule, and has
  asked with reasoning off since `PLAN_REUSE.md` §1's amendment. Nothing had
  asked whether reasoning carries into the rule-writing prompt, before any
  loop pays for it.

Its record is
[`results_reasoned_rule/FINDINGS_REASONED_RULE.md`](results_reasoned_rule/FINDINGS_REASONED_RULE.md).
Its gate reads that plan and no other, and guards its three writers.
`first_match/`, `queue_alone/`, `apply/`, `manual/`, `fidelity/`, `reuse/` and
`rung2/` are called by it and not edited; its asker is `first_match/`'s.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same answers back. A paid run does not start without Sergi asking for it. Each
pass took about an hour and three quarters, in Sergi's terminal, most of it the
rule written with reasoning on.

```bash
python3 -m reasoned_rule.ask --dry-run                                # RR-g1..RR-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m reasoned_rule.sample                      # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m reasoned_rule.score                       # Stage C · RR-a to RR-d, and RR-e
PYTHONHASHSEED=0 .venv/bin/python -m reasoned_rule.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m reasoned_rule.ask --session pass1  # then pass 1, then pass 2, never in parallel
```

**[`PLAN_REASONED_LOOP.md`](PLAN_REASONED_LOOP.md) closed on 2026-11-03**: the
loop with reasoning on. Sergi signed §0 on 2026-10-31, before any of its
figures existed, and §5.5's two amendments on 2026-10-31 and 2026-11-02.
- **What it asked.** It ran `PLAN_REUSE.md`'s loop at n=2000 on rung 2's
  engine, three runs an arm, with level 3's manual and reasoning on, every call
  pinned to one provider.
  - **The protocol.** The first call is blind to the base, and a placement
    round sets each rule against the base's rules of other queues that it
    overlaps. That is v1b.
  - **The arms.** One has the standing trigger. The other also escalates a
    ticket the base decided wrongly, reading its label and never handing it to
    the proposer.
- **Why.** With reasoning on, the model asked for a rule had chosen the queue
  the list gives and written the list's rules. What a loop compiles from such a
  proposer depends on the order its rules get, and on which tickets it is asked
  about.

Its record is
[`results_reasoned_loop/FINDINGS_REASONED_LOOP.md`](results_reasoned_loop/FINDINGS_REASONED_LOOP.md).
Its gate reads that plan and no other, counts its three signature lines, and
guards its six writers. `first_match/`, `queue_alone/`, `reasoned_rule/`,
`manual/`, `blind/`, `authorship/`, `reuse/` and `rung2/` are called by it and
not edited; its asker is `first_match/`'s.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same rules back. A paid run does not start without Sergi asking for it. An
impasse run asked for up to an hour and an error run for about two and a half,
when no outage stopped it. A run stopped by an outage resumes from its partial
file with the same command.

```bash
python3 -m reasoned_loop.run --dry-run                                  # RL-g1..RL-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m reasoned_loop.sample                        # Stage A · the transcriber and the references
PYTHONHASHSEED=0 python3 -m reasoned_loop.score                         # Stage C · RL-a to RL-g, and RL-h
PYTHONHASHSEED=0 python3 -m reasoned_loop.decided                       # POST-RUN · what each placed edge decides
PYTHONHASHSEED=0 python3 -m reasoned_loop.unplaced                      # POST-RUN · where the unplaced answers come from
PYTHONHASHSEED=0 python3 -m reasoned_loop.governed                      # POST-RUN · why its edges sit on regions third rules govern
PYTHONHASHSEED=0 .venv/bin/python -m reasoned_loop.run --smoke          # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m reasoned_loop.run --arm e --rep 1  # then §2.6's order, one run at a time
```

**[`PLAN_CHANNEL.md`](PLAN_CHANNEL.md) closed on 2026-11-07**: the loop under a
trigger a deployment could have. Sergi signed §0 on 2026-11-05, before any of
its figures existed.
- **What it asked.** It ran `PLAN_REASONED_LOOP.md`'s loop again at n=2000 on
  rung 2's engine, with level 3's manual and reasoning on, every call pinned to
  one provider, under v1b. Three runs an arm alternated in one period.
  - **The channel arm** escalates an impasse or a conflict, and a wrong decision
    of the base when that case's draw, fixed before the run, falls below 1/2.
    That is rung 4's feedback channel at coverage 1/2, with no delay and no
    noise.
  - **The error arm** is `PLAN_REASONED_LOOP.md`'s, run again: it escalates
    every wrong decision.
  - **Neither arm** hands the proposer the label, or tells it that the base
    erred.
- **Why.** Asked on every error, the loop had compiled the policy, but that
  trigger reads the truth of every arrival, as no deployment could. A deployment
  hears of some of its errors.

Its record is
[`results_channel/FINDINGS_CHANNEL.md`](results_channel/FINDINGS_CHANNEL.md).
Its gate reads that plan and no other, counts its signature line, and guards its
five writers. `reasoned_loop/`, `manual/`, `blind/`, `authorship/`, `reuse/` and
`rung2/` are called by it and not edited; its proposer and its asker are
`reasoned_loop/`'s.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same rules back. A paid run does not start without Sergi asking for it. A run
asked for about an hour and a half to two hours when no outage stopped it. A
run stopped by an outage resumes from its partial file with the same command.

```bash
python3 -m channel.run --dry-run                                  # CH-g1..CH-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m channel.sample                        # Stage A · the draws, the transcriber and the references
PYTHONHASHSEED=0 python3 -m channel.score                         # Stage C · CH-a to CH-f, and CH-g
PYTHONHASHSEED=0 python3 -m channel.lost                          # POST-RUN · why c r1 lost SECURITY_INCIDENT
PYTHONHASHSEED=0 python3 -m channel.oncall                        # POST-RUN · why c r2 recalled less ONCALL_ESCALATION
PYTHONHASHSEED=0 .venv/bin/python -m channel.run --smoke          # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m channel.run --arm e --rep 1  # then §2.3's order, one run at a time
```

**[`PLAN_PLACEMENT.md`](PLAN_PLACEMENT.md) closed on 2026-11-08**: the placement
round that lists only what the engine can still order, beside v1b. Sergi signed
§0 on 2026-11-07, before any of its figures existed.
- **What it asked.** It ran `PLAN_CHANNEL.md`'s channel arm again at n=2000 on
  rung 2's engine, with level 3's manual and reasoning on, every call pinned to
  DeepInfra's fp8 endpoint. Three runs of each round alternated, run `k` of each
  under the draws of `PLAN_CHANNEL.md`'s c r`k`.
  - **v1b** is that plan's round, unchanged. It lists every rule of another
    queue the draft meets, and refuses an answer that leaves one without a side.
  - **v1c** leaves out of that list the rules nested with the draft, which
    containment already orders, and those whose shared region with it third
    rules already govern. A round whose list comes out empty is not sent.
  - **A bridge** asked 40 first calls of Baidu and of DeepInfra on one day,
    before the first run.
- **Why.** Read POST-RUN, most of the loop's unplaced answers had left out a
  nested rule, as level 3's system prompt says to, and in `PLAN_CHANNEL.md`'s
  c r1 that refusal cost a queue.

Its record is
[`results_placement/FINDINGS_PLACEMENT.md`](results_placement/FINDINGS_PLACEMENT.md).
Its gate reads that plan and no other, counts its signature line, and guards its
three writers. `channel/`, `reasoned_loop/`, `queue_alone/`, `manual/`, `blind/`,
`authorship/`, `edges/`, `fidelity/`, `reuse/`, `rung2/` and `rung3/` are called
by it and not edited; its proposer and its asker are `reasoned_loop/`'s, with this
plan's pin.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same rules back. A paid run does not start without Sergi asking for it. A run
took two to four and a half hours on DeepInfra, which refused no call for the
rate. A run stopped by an outage resumes from its partial file with the same
command.

```bash
python3 -m placement.run --dry-run                                    # PL-g1..PL-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m placement.sample                          # Stage A · the drafting reading, the transcriber and the references
PYTHONHASHSEED=0 python3 -m placement.score                           # Stage C · PL-a to PL-f, and PL-g
PYTHONHASHSEED=0 python3 -m placement.oncall                          # POST-RUN · why the runs under run 3's draws lost ONCALL_ESCALATION
PYTHONHASHSEED=0 python3 -m placement.provider                        # POST-RUN · whether the cut is the provider's, on the bridge
PYTHONHASHSEED=0 python3 -m placement.births                          # POST-RUN · whether the cut is why the loop's births are narrow
PYTHONHASHSEED=0 python3 -m placement.cost                            # POST-RUN · what the cuts cost
PYTHONHASHSEED=0 .venv/bin/python -m placement.run --smoke            # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m placement.run --bridge           # then the bridge, before the first run
PYTHONHASHSEED=0 .venv/bin/python -m placement.run --arm v1c --rep 1  # then §2.4's order, one run at a time
```

**[`PLAN_WHOLE.md`](PLAN_WHOLE.md) closed on 2026-11-10**: a first call that asks
for the governing rule's region whole, beside v1c. Sergi signed §0 on 2026-11-09,
before any of its figures existed.
- **What it asked.** It ran `PLAN_PLACEMENT.md`'s v1c arm again at n=2000 on
  rung 2's engine, with level 3's manual and reasoning on, every call pinned to
  DeepInfra's fp8 endpoint. Three runs of each arm alternated, run `k` of each
  under the draws of `PLAN_CHANNEL.md`'s c r`k`.
  - **v1c** is that plan's arm, unchanged.
  - **v1d** replaces one paragraph of v1c's first call by T1, which asks for the
    region of the list's rule that governs the ticket, whole. It names no queue
    and no rule.
- **Why.** Read POST-RUN, `PLAN_PLACEMENT.md`'s narrow births were mostly the
  governing rule's region cut by one listed rule, and the cuts cost the rarest
  queue.

Its record is
[`results_whole/FINDINGS_WHOLE.md`](results_whole/FINDINGS_WHOLE.md). Its gate
reads that plan and no other, counts its signature line, and guards its three
writers. `placement/`, `channel/`, `reasoned_loop/`, `manual/`, `blind/`,
`authorship/`, `edges/`, `fidelity/`, `reuse/` and `rung2/` are called by it and
not edited; its proposer and its asker are `placement/`'s, with that plan's pin.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same rules back. A paid run does not start without Sergi asking for it. A run
took one and a half to six hours on DeepInfra, which refused no call for the
rate. A run stopped by an outage resumes from its partial file with the same
command.

```bash
python3 -m whole.run --dry-run                                    # WR-g1..WR-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m whole.sample                          # Stage A · the drafting reading, the transcriber and the references
PYTHONHASHSEED=0 python3 -m whole.score                           # Stage C · WR-a to WR-f, and WR-g
PYTHONHASHSEED=0 python3 -m whole.oncall                          # POST-RUN · why v1d cut at the rarest queue's tickets
PYTHONHASHSEED=0 python3 -m whole.security                        # POST-RUN · why every v1c base lost a sixth of SECURITY_INCIDENT
PYTHONHASHSEED=0 python3 -m whole.paragraph                       # POST-RUN · whether the blind paragraph is why the first call cuts
PYTHONHASHSEED=0 .venv/bin/python -m whole.run --smoke            # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m whole.run --arm v1c --rep 1  # then §2.3's order, one run at a time
```

**[`PLAN_HALVES.md`](PLAN_HALVES.md) closed on 2026-11-12**: which half of v2b's
base paragraph makes the loop's first call cut. Sergi signed §0 on 2026-11-10,
before any of its figures existed.
- **What it asked.** It asked the loop's first call alone, with level 3's manual
  and reasoning on, every call pinned to DeepInfra's fp8 endpoint, at 136
  tickets the reasoning loops escalated. Four arms differ in the paragraph that
  stands where the base would be:
  - **`e`**, the empty base;
  - **`v`**, v2b's paragraph: the base is not shown, and overlapping rules of
    another queue will be listed;
  - **`h`**, its first half alone;
  - **`o`**, its overlap clause on the empty base.

  Two passes asked every prompt once, the arms interleaved, and a third session
  asked the rarest queue's seven tickets four times more.
- **Why.** Read POST-RUN, the loops' first calls under v2b's paragraph wrote the
  governing region about half as often as the same model under an empty base,
  and the two prompts differ in that paragraph alone.

Its record is [`results_halves/FINDINGS_HALVES.md`](results_halves/FINDINGS_HALVES.md). Its
gate reads that plan and no other, counts its signature line, and guards its
three writers. `whole/`, `placement/`, `reasoned_loop/`, `first_match/`,
`fidelity/`, `authorship/`, `reasoned_rule/`, `queue_alone/`, `escalations/`,
`reuse/` and `rung2/` are called by it and not edited; its asker is the loop's,
with `placement/`'s pin.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same answers back. A paid session does not start without Sergi asking for it.
A pass took about ten to twelve hours of calls on DeepInfra, which refused no
call for the rate. A session stopped by an outage resumes from its partial file
with the same command.

```bash
python3 -m halves.ask --dry-run                                  # HV-g1..HV-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m halves.sample                        # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m halves.score                         # Stage C · HV-a to HV-f, and HV-g
PYTHONHASHSEED=0 python3 -m halves.hidden                        # POST-RUN · why the hidden half cuts
PYTHONHASHSEED=0 .venv/bin/python -m halves.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m halves.ask --session pass1  # then pass2 and oncall, one session at a time
```

**[`PLAN_CORRECTIONS.md`](PLAN_CORRECTIONS.md) closed on 2026-11-14**: the
learning regime, a report that carries the true queue under level 1's catalogue.
Sergi signed §0 on 2026-11-12, before any of its figures existed.
- **What it asked.** It ran `PLAN_PLACEMENT.md`'s v1c at level 1, the catalogue,
  with reasoning on, every call pinned to DeepInfra's fp8 endpoint, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2: three runs an arm, alternating.
  - **Arm L**'s first call, at an escalation caused by a reported error, carried
    a report naming the ticket's true queue.
  - **Arm N**'s carried nothing.
  - **Beside L's labels**, the model compiled the same labels at once, at
    checkpoints, through `harness/ask_pool.py`, and `PLAN_ILP.md`'s inducer and
    `PLAN_STUDENTS.md`'s students learned them.
- **Why.** No LLM proposer in this tree had been handed a label, so this is the
  first protocol in which the system could learn what its prompt does not hold.
  The technical review of November 11, 2026 proposed it.

Its record is [`results_corrections/FINDINGS_CORRECTIONS.md`](results_corrections/FINDINGS_CORRECTIONS.md). Its
gate reads that plan and no other, counts its signature line, and guards its
four writers. `placement/`, `channel/`, `reasoned_loop/`, `manual/`, `ilp/`,
`students/`, `edges/`, `whole/`, `blind/`, `authorship/`, `reuse/`,
`first_match/` and `rung2/` are called by it and not edited. It breaks the
oracle's separation on purpose, by one route, which its tests pin.

Stages A and C are free, and each reproduces from the committed records in under
ten minutes, most of it the suite inside its first check. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same rules back. A paid run does not start without Sergi asking for it. A
run took about four to eight and a half hours of calls on DeepInfra, which
refused no call for the rate. A run stopped by an outage resumes from its partial file with
the same command.

```bash
python3 -m corrections.run --dry-run                                  # CR-g1..CR-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m corrections.sample                        # Stage A · the references
PYTHONHASHSEED=0 python3 -m corrections.score                         # Stage C · CR-a to CR-f, and CR-g
PYTHONHASHSEED=0 python3 -m corrections.forgotten                     # POST-RUN · why the final base forgets its corrections
PYTHONHASHSEED=0 python3 -m corrections.broad                         # POST-RUN · why the first call writes broad corrections
PYTHONHASHSEED=0 python3 -m corrections.fall                          # POST-RUN · why the loop's share of the space peaked and fell
PYTHONHASHSEED=0 python3 -m corrections.paths                         # POST-RUN · why a rule's wins reach the rule it should lose to
PYTHONHASHSEED=0 python3 -m corrections.gateway                       # POST-RUN · why so many rules sit above the gateway
PYTHONHASHSEED=0 python3 -m corrections.doors                         # POST-RUN · why the doors declared themselves above the gateway
PYTHONHASHSEED=0 python3 -m corrections.carry                         # POST-RUN · how much of the fall the doors carry
PYTHONHASHSEED=0 python3 -m corrections.byqueue                       # POST-RUN · what makes an answer read a keyword rule by its queue
PYTHONHASHSEED=0 python3 -m corrections.above                         # POST-RUN · why some answers put their newborn above every rule of their list
PYTHONHASHSEED=0 python3 -m corrections.conditions                    # POST-RUN · what makes an answer read the list by its conditions
PYTHONHASHSEED=0 python3 -m corrections.oncall                        # POST-RUN · why L loses ONCALL_ESCALATION
PYTHONHASHSEED=0 python3 -m corrections.layer                         # POST-RUN · what the at-once asks wrote for ONCALL_ESCALATION and its layer
PYTHONHASHSEED=0 python3 -m corrections.shape                         # POST-RUN · shape or order: what the loop's own rules could decide, ordered
PYTHONHASHSEED=0 python3 -m corrections.hierarchy                     # POST-RUN · whether the order the loop lacks is a ranking of the queues
PYTHONHASHSEED=0 python3 -m corrections.declared                      # POST-RUN · whether the loop declared the ranking it lacks
PYTHONHASHSEED=0 python3 -m corrections.citations                     # POST-RUN · the citations on both sides: what the readings that kept one move
PYTHONHASHSEED=0 python3 -m corrections.online                        # POST-RUN · the ranking the loop declared, as it went
PYTHONHASHSEED=0 python3 -m corrections.guard                         # POST-RUN · the ranking as it went, and a guard on containment
PYTHONHASHSEED=0 python3 -m corrections.billing                       # POST-RUN · why the declarations put BILLING_SPECIALIST low
PYTHONHASHSEED=0 python3 -m corrections.gap                           # POST-RUN · what the rest of what the declared ranking lacks is
PYTHONHASHSEED=0 python3 -m corrections.decides                       # POST-RUN · a count of what each pair decides
PYTHONHASHSEED=0 .venv/bin/python -m corrections.run --smoke --arm n  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m corrections.ask --session smoke  # then §9's order, one step at a time
```

**[`PLAN_RANKED.md`](PLAN_RANKED.md) closed on 2026-11-20**: the loop that
settles its conflicts by the ranking its own votes choose, beside the same loop,
which asks. Sergi signed §0 on 2026-11-18, before any of its figures existed.
- **What it asked.** It ran `PLAN_CORRECTIONS.md`'s arm L twice over, at level 1
  with reasoning on, every call pinned to DeepInfra's fp8 endpoint, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2: three runs an arm, alternating.
  - **Arm L** is that arm, on rung 2's engine: a CONFLICT escalates.
  - **Arm K** is the same loop on an engine that is rung 2's but where rung 2's
    would return CONFLICT. There the undefeated rule whose queue ranks first
    wins, by the ranking of the eight queues that agrees with most of the
    votes the born rules' placement answers have cast.
  - **Beside each run's labels**, the model compiled them at once, at
    checkpoints, and `PLAN_ILP.md`'s inducer and `PLAN_STUDENTS.md`'s students
    learned them, as `PLAN_CORRECTIONS.md` did.
- **Why.** `PLAN_CORRECTIONS.md`'s free readings found that the loop lost mostly
  by its order, left in conflict by right sides the engine refused, and that it
  had declared most of the ranking it lacked. Only calls could say what a loop
  that settles its own conflicts by it compiles.

Its record is [`results_ranked/FINDINGS_RANKED.md`](results_ranked/FINDINGS_RANKED.md). Its gate
reads that plan and no other, counts its signature line, and guards its four
writers. `corrections/`, `placement/`, `channel/`, `reasoned_loop/`, `manual/`,
`blind/`, `authorship/`, `edges/`, `fidelity/`, `queue_alone/`, `reuse/` and
`rung2/` are called by it and not edited. It breaks the oracle's separation on
purpose by `PLAN_CORRECTIONS.md`'s one route, in both arms. Its blocking
Step 0 was corrected once after the signature, before any step ran behind it,
and the findings date it.

Stages A and C are free, and each reproduces from the committed records in under
ten minutes, most of it the suite inside its first check. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same rules back. A paid run does not start without Sergi asking for it. A
run took about three to eight and a half hours of calls on DeepInfra, which
refused no call for the rate, K's runs the shorter. A run stopped by an outage
resumes from its partial file with the same command.

```bash
python3 -m ranked.run --dry-run                                  # RK-g1..RK-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m ranked.sample                        # Stage A · the references
PYTHONHASHSEED=0 python3 -m ranked.score                         # Stage C · RK-a to RK-f, and RK-g
PYTHONHASHSEED=0 python3 -m ranked.readings                      # POST-RUN · the six readings Stage C left free
PYTHONHASHSEED=0 python3 -m ranked.conflicts                     # POST-RUN · where K r2's conflicts fell, and which births made them
PYTHONHASHSEED=0 python3 -m ranked.drafts                        # POST-RUN · why one prompt drew different drafts
PYTHONHASHSEED=0 python3 -m ranked.refusals                      # POST-RUN · why the refusals fell where they did
PYTHONHASHSEED=0 python3 -m ranked.billing                       # POST-RUN · why K r2's base lost H11's tickets with one queue standing
PYTHONHASHSEED=0 python3 -m ranked.twins                         # POST-RUN · one region under two queues
PYTHONHASHSEED=0 python3 -m ranked.copies                        # POST-RUN · copies of the same queue
PYTHONHASHSEED=0 python3 -m ranked.asked                         # POST-RUN · why L's twins are born at the conflicts it asks about
PYTHONHASHSEED=0 python3 -m ranked.sides                         # POST-RUN · why the copies' declared sides closed cycles
PYTHONHASHSEED=0 python3 -m ranked.losses                        # POST-RUN · whether a copy's losses, tried before its wins, would have been kept
PYTHONHASHSEED=0 python3 -m ranked.lost                          # POST-RUN · why L r2 lost under the copies' losses first
PYTHONHASHSEED=0 python3 -m ranked.together                      # POST-RUN · why billing's copies declared sides the base could not hold together
PYTHONHASHSEED=0 .venv/bin/python -m ranked.run --smoke --arm l  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m ranked.ask --session smoke  # then §9's order, one step at a time
```

**[`PLAN_CAUSE.md`](PLAN_CAUSE.md) closed on 2026-11-26**: the loop's first
call, told why its ticket escalated. Sergi signed §0 on 2026-11-25, before any
of its figures existed.
- **What it asked.** It asked the loop's first call alone, with level 3's manual
  and reasoning on, every call pinned to DeepInfra's fp8 endpoint, at
  `PLAN_HALVES.md`'s 136 tickets. Four arms differ in the paragraph that stands
  where the base would be:
  - **`e`**, the empty base, and **`v`**, v2b's paragraph, both as
    `PLAN_HALVES.md` asked them;
  - **`i`**, `v` and a notice that no rule of the base matches the ticket;
  - **`r`**, `v` and a notice that a reviewer marked the engine's decision on
    the ticket wrong, which names no queue, no rule and no decision.

  Two passes asked every prompt once, the arms interleaved, and a third session
  asked the rarest queue's seven tickets four times more.
- **Why.** Read POST-RUN, `PLAN_HALVES.md`'s hidden half cut because it left
  the engine's impasse unexplained: the model read it as a conflict between two
  of the manual's rules. The open lever was a text that says why the engine
  stopped.

Its record is [`results_cause/FINDINGS_CAUSE.md`](results_cause/FINDINGS_CAUSE.md). Its
gate reads that plan and no other, counts its signature line, and guards its
three writers. `halves/`, `corrections/`, `whole/`, `placement/`,
`reasoned_loop/`, `first_match/`, `authorship/`, `escalations/`, `reuse/` and
`rung2/` are called by it and not edited; its asker is the loop's, with
`placement/`'s pin.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same answers back. A paid session does not start without Sergi asking for it.
A pass took about eight and a half to nine hours of calls on DeepInfra, which
refused no call for the rate. A session stopped by an outage resumes from its
partial file with the same command.

```bash
python3 -m cause.ask --dry-run                                  # CA-g1..CA-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m cause.sample                        # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m cause.score                         # Stage C · CA-a to CA-f, and CA-g
PYTHONHASHSEED=0 python3 -m cause.review                        # POST-RUN · which queue the review notice names, and why
PYTHONHASHSEED=0 python3 -m cause.general                       # POST-RUN · why the impasse notice cuts at T1_GENERAL's tickets
PYTHONHASHSEED=0 python3 -m cause.narrow                        # POST-RUN · why the model narrows a missing default
PYTHONHASHSEED=0 .venv/bin/python -m cause.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m cause.ask --session pass1  # then pass2 and oncall, one session at a time
```

**[`PLAN_IMPASSE.md`](PLAN_IMPASSE.md) closed on 2026-11-29**: the loop whose
first call is told, at an impasse, that no rule of the base matches. Sergi
signed §0 on 2026-11-28, before any of its figures existed.
- **What it asked.** It ran `PLAN_PLACEMENT.md`'s v1c arm again with level 3's
  manual and reasoning on, every call pinned to DeepInfra's fp8 endpoint, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2. Three runs an arm, the arms
  alternating, run `k` of each under the draws of that plan's c r`k`:
  - **v1c**, `PLAN_PLACEMENT.md`'s arm, called and not changed;
  - **v1n**, v1c with `PLAN_CAUSE.md`'s impasse notice after v2b's paragraph, at
    the first call of each impasse and nowhere else.
- **Why.** Asked alone, the notice had given the governing region back, and no
  loop had sent it.

Its record is [`results_impasse/FINDINGS_IMPASSE.md`](results_impasse/FINDINGS_IMPASSE.md).
Its gate reads that plan and no other, counts its signature line, and guards
its three writers. `placement/`, `whole/`, `channel/`, `reasoned_loop/`,
`cause/`, `manual/`, `blind/`, `authorship/`, `escalations/`, `reuse/` and
`rung2/` are called by it and not edited; its proposer and its asker are
`placement/`'s, with that plan's pin.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same rules back. A paid run does not start without Sergi asking for it. The six
runs took 6 hours 35 minutes of calls on DeepInfra, which refused no call for
the rate. A run stopped by an outage resumes from its partial file with the
same command.

```bash
python3 -m impasse.run --dry-run                                    # IM-g1..IM-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m impasse.sample                          # Stage A · the references
PYTHONHASHSEED=0 python3 -m impasse.score                           # Stage C · IM-a to IM-f, and IM-g
PYTHONHASHSEED=0 python3 -m impasse.lost                            # POST-RUN · what two of v1n's bases lost, and through what
PYTHONHASHSEED=0 python3 -m impasse.notice                          # POST-RUN · the notice's first calls, prompt by prompt
PYTHONHASHSEED=0 python3 -m impasse.draws                           # POST-RUN · how wide one prompt's draw is, over every record that sent it
PYTHONHASHSEED=0 .venv/bin/python -m impasse.run --smoke            # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m impasse.run --arm v1c --rep 1  # then §2.3's order, one run at a time
```

**[`PLAN_DECIDED.md`](PLAN_DECIDED.md) closed on 2026-12-01**: the loop's first
call at a reported error, told what the base decided. Sergi signed §0 on
2026-11-30, before any of its figures existed.
- **What it asked.** It asked the loop's first call alone, with level 3's manual
  and reasoning on, every call pinned to DeepInfra's fp8 endpoint, at the 110 of
  `PLAN_HALVES.md`'s tickets that a reasoning loop at level 3 reported, each with
  one of its reported errors drawn from the 30 runs. Four arms differ in the
  paragraph where the base would be:
  - **`v`**, v2b's paragraph, as the loops send it;
  - **`r`**, `PLAN_CAUSE.md`'s review notice, which names nothing;
  - **`q`**, that notice with the queue the base decided;
  - **`d`**, that notice with the queue and the rule that decided it.
- **Why.** Told only that a reviewer marked the decision wrong, the first call
  had named another queue, and the loops' losses lay at their reported errors.

Its record is [`results_decided/FINDINGS_DECIDED.md`](results_decided/FINDINGS_DECIDED.md).
Its gate reads that plan and no other, counts its signature line, and guards
its three writers. `cause/`, `halves/`, `corrections/`, `whole/`, `placement/`,
`reasoned_loop/`, `impasse/`, `first_match/`, `authorship/`, `reuse/` and
`rung2/` are called by it and not edited; its asker is the loop's, with
`placement/`'s pin. The 110 errors it names are frozen in `decided/errors.py`,
rebuilt from the loop records by its first check.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same answers back. A paid session does not start without Sergi asking for it.
The three sessions took 15 hours 42 minutes of asks on DeepInfra, which refused
no call for the rate. A session stopped by an outage resumes from its partial
file with the same command, as the rarest queue's did after WSL shut down.

```bash
python3 -m decided.ask --dry-run                                  # DE-g1..DE-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m decided.sample                        # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m decided.score                         # Stage C · DE-a to DE-g, and DE-h
PYTHONHASHSEED=0 .venv/bin/python -m decided.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m decided.ask --session pass1  # then pass2 and oncall, one session at a time
```

**[`PLAN_REPORTED.md`](PLAN_REPORTED.md) closed on 2026-12-02**: the loop whose
first call is told, at a reported error, what the base decided. Sergi signed §0
on 2026-12-02, before any of its figures existed.
- **What it ran.** `PLAN_PLACEMENT.md`'s v1c at level 3 with reasoning on, every
  call pinned to DeepInfra's fp8 endpoint, under `PLAN_CHANNEL.md`'s channel at
  coverage 1/2, three runs an arm, alternating:
  - **v1c**, that plan's arm, called and not changed;
  - **v1r**, v1c with `PLAN_DECIDED.md`'s rule notice at the first call of each
    reported error: that a reviewer marked the engine's decision wrong, the
    queue it sent the ticket to, and the rule that decided it, filled by the
    loop from the engine's decision.
- **Why.** Asked alone, that notice kept the queue and gave the rarest queue's
  region back. Whether a loop that sends it compiles more was the loop's
  question.

Its record is [`results_reported/FINDINGS_REPORTED.md`](results_reported/FINDINGS_REPORTED.md).
Its gate reads that plan and no other, counts its signature line, and guards
its three writers. `placement/`, `whole/`, `impasse/`, `decided/`, `channel/`,
`reasoned_loop/`, `cause/`, `corrections/`, `manual/`, `blind/`, `authorship/`,
`escalations/`, `reuse/` and `rung2/` are called by it and not edited; its
proposer and asker are `placement/`'s, with that plan's pin. The decision
reaches the proposer from the engine and the escalation's cause alone.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same rules back. A paid run does not start without Sergi asking for it. The six
runs took 6 hours 3 minutes on DeepInfra, which refused no call for the rate.
A run stopped by an outage resumes from its partial file with the same command.

```bash
python3 -m reported.run --dry-run                                    # RP-g1..RP-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m reported.sample                          # Stage A · the references
PYTHONHASHSEED=0 python3 -m reported.score                           # Stage C · RP-a to RP-f, and RP-g
PYTHONHASHSEED=0 python3 -m reported.gain                            # POST-RUN · whether the gain in the function is the notice's or the draws'
PYTHONHASHSEED=0 python3 -m reported.nest                            # POST-RUN · why the loop's first call nests in a crossing rule
PYTHONHASHSEED=0 .venv/bin/python -m reported.run --smoke            # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m reported.run --arm v1r --rep 1  # then §2.3's order, one run at a time
```

**[`PLAN_DEFAULT.md`](PLAN_DEFAULT.md) closed on 2026-12-04**: a first-call text
that gets a missing default written whole. Sergi signed §0 on 2026-12-03, before
any of its figures existed.
- **What it asked.** The loop's first call alone, at level 3 with reasoning on,
  every call pinned to DeepInfra's fp8 endpoint, at `PLAN_HALVES.md`'s 136
  tickets, under four texts: `PLAN_CAUSE.md`'s impasse notice and empty base; the
  notice with a sentence asking for a missing rule that holds others to be
  written whole; and the notice under a system prompt with a sentence saying
  what containment does for such a rule. Two passes, and a session asking the
  defaults' 28 tickets four times more.
- **Why.** Told that no rule matches, the first call writes a missing rule back,
  but at a default it writes a particular case of it instead.

Its record is [`results_default/FINDINGS_DEFAULT.md`](results_default/FINDINGS_DEFAULT.md).
Its gate reads that plan and no other, counts its signature line, and guards
its three writers. `cause/`, `halves/`, `impasse/`, `reported/`, `whole/`,
`placement/`, `reasoned_loop/`, `first_match/`, `authorship/`, `escalations/`,
`reuse/` and `rung2/` are called by it and not edited; its asker is the loop's,
with `placement/`'s pin.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same answers back. A paid session does not start without Sergi asking for it.
The three sessions took 18 hours 29 minutes on DeepInfra, which refused no call
for the rate. A session stopped by an outage resumes from its partial file with
the same command.

```bash
python3 -m default.ask --dry-run                                  # DF-g1..DF-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m default.sample                        # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m default.score                         # Stage C · DF-a to DF-f, and DF-g
PYTHONHASHSEED=0 python3 -m default.day                           # POST-RUN · draw or day: why the impasse notice moved between periods
PYTHONHASHSEED=0 python3 -m default.catchall                      # POST-RUN · why the catch-all resists the notice's sentence
PYTHONHASHSEED=0 .venv/bin/python -m default.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m default.ask --session pass1  # then pass2 and defaults, one at a time
```

**[`PLAN_MISSING.md`](PLAN_MISSING.md) closed on 2026-12-06**: the loop whose
first call is told, at an impasse, to write a missing rule that holds others
whole. Sergi signed §0 on 2026-12-05, before any of its figures existed.
- **What it ran.** `PLAN_IMPASSE.md`'s v1n at level 3 with reasoning on, every
  call pinned to DeepInfra's fp8 endpoint, under the channel at coverage 1/2,
  three runs an arm, alternating, beside v1m: v1n with `PLAN_DEFAULT.md`'s
  sentence after the impasse notice, at the first call of each impasse and
  nowhere else.
- **Why.** Asked alone, that sentence got the defaults that cross other rules
  written whole more often, and not the catch-all. Whether a loop that sends it
  lets them be born, and compiles more of the function, was the loop's
  question.

Its record is [`results_missing/FINDINGS_MISSING.md`](results_missing/FINDINGS_MISSING.md).
Its gate reads that plan and no other, counts its signature line, and guards
its three writers. `impasse/`, `default/`, `placement/`, `whole/`, `cause/`,
`channel/`, `reasoned_loop/`, `first_match/`, `blind/`, `authorship/`,
`manual/`, `escalations/`, `edges/`, `reuse/` and `rung2/` are called by it and
not edited; its proposer and asker are `placement/`'s, with that plan's pin. The sentence reaches the proposer as
the flag the loop sets from the escalation's cause, and from nothing else.

Stages A and C are free, and each reproduces from the committed records in a
few minutes, most of it the suite inside its first check. **Stage B spent**:
its records are guarded, and a re-run neither overwrites them nor gives the
same rules back. A paid run does not start without Sergi asking for it. The six
runs took 4 hours 0 minutes on DeepInfra, which refused no call for the rate.
A run stopped by an outage resumes from its partial file with the same command.

```bash
python3 -m missing.run --dry-run                                    # MS-g1..MS-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m missing.sample                          # Stage A · the references
PYTHONHASHSEED=0 python3 -m missing.score                           # Stage C · MS-a to MS-f, and MS-g
PYTHONHASHSEED=0 python3 -m missing.gain                            # POST-RUN · whether the gain in the function is the rule over the space's or the draws'
PYTHONHASHSEED=0 python3 -m missing.rounds                          # POST-RUN · how often a v1c round's answer sets the listed rules the ticket matches apart from the rest
PYTHONHASHSEED=0 .venv/bin/python -m missing.run --smoke            # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m missing.run --arm v1m --rep 1  # then §2.3's order, one run at a time
```

**[`PLAN_QUESTIONS.md`](PLAN_QUESTIONS.md) closed on 2026-12-07**: questions
chosen to split the rankings of the loop's own rules, answered by the hidden
policy. Sergi signed §0 on 2026-12-07, before any of its figures existed.
- **What it scored.** Every ranking of the eight queues, made into an order of
  `PLAN_CORRECTIONS.md`'s three L final bases by `corrections/hierarchy.py`'s
  pulled construction. Each was scored by the hidden policy's answers, a yes or
  no about a queue or a label, at tickets chosen where the leading rankings
  split, beside 25 seeded draws from the same pool. There were two pools, the
  arrivals' contested tickets and every contested point of the space, read at
  10, 50, 100 and 251 questions.
- **Why.** Read POST-RUN in `PLAN_CORRECTIONS.md`, the order an L base lacks is
  mostly one ranking of the queues, which neither the run's labels nor the
  model's stated rankings find. Whether a reviewer's answers, asked where the
  rankings split, find it was the question.

Its record is [`results_questions/FINDINGS_QUESTIONS.md`](results_questions/FINDINGS_QUESTIONS.md).
Its gate reads that plan and no other, counts its signature line, and guards
its one writer. `corrections/`, `manual/`, `escalations/`, `reuse/` and
`rung2/` are called by it and not edited. **Everything in it is free**, and it
reproduces from the committed records in about five minutes, most of it the
suite inside its first check.

```bash
python3 -m questions.score --dry-run              # QU-g1..QU-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m questions.score       # Stage C · QU-a to QU-f, and QU-g
```

**[`PLAN_NESTED.md`](PLAN_NESTED.md) closed on 2026-12-07**: a reviewer's
answers decide which of the loop's nested rules it keeps. Sergi signed §0 on
2026-12-07, before any of its figures existed.
- **What it scored.** The rules of `PLAN_CORRECTIONS.md`'s three L final bases
  that lie strictly inside a rule of a queue the declared ranking puts above
  their own, grouped in units of one queue and one extension. Broadest first, a
  unit was kept unless the hidden policy's answers in its reach spoke against
  it: a label, or a yes or no about the base's own decision. The tickets were
  chosen in the units' reaches, beside 25 seeded draws from the same pool.
  There were two pools, the arriving tickets some candidate matches and every
  point some candidate matches, read at 10, 50, 100 and 251 questions.
- **Why.** Read POST-RUN in `PLAN_CORRECTIONS.md`, a guard that set aside every
  such rule gave `SECURITY_INCIDENT` back what containment held, took the loop's
  own exception with it, and lost more than it gained in two runs of three.
  Whether a reviewer's few answers tell the exceptions from the errors was the
  question.

Its record is [`results_nested/FINDINGS_NESTED.md`](results_nested/FINDINGS_NESTED.md).
Its gate reads that plan and no other, counts its signature line, and guards
its one writer. `corrections/`, `questions/`, `manual/`, `escalations/`,
`blind/`, `reuse/` and `rung2/` are called by it and not edited. **Everything in
it is free**, and it reproduces from the committed records in about five and a
half minutes, most of it the suite inside its first check.

```bash
python3 -m nested.score --dry-run                 # NE-g1..NE-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m nested.score          # Stage C · NE-a to NE-f, and NE-g
```

**[`PLAN_ERRING.md`](PLAN_ERRING.md) closed on 2026-12-08**: `PLAN_NESTED.md`'s
lever, answered by a reviewer who errs. Sergi signed §0 on 2026-12-07, before
any of its figures existed.
- **What it scored.** `PLAN_NESTED.md`'s lever, unchanged, on
  `PLAN_CORRECTIONS.md`'s three L final bases: the same units, builder,
  selector, pool and budgets. Only the reviewer errs. Twenty-five seeded
  reviewers, each one belief per point, err at ten rates from 1/20 to 3/4, in
  three shapes: at random, toward the guard's decision and toward keep's. Each
  row counts the reviewers, of 25, whose chosen arm's configuration after fifty
  answers at the arriving tickets lies above one of `PLAN_NESTED.md`'s lines.
- **Why.** `PLAN_NESTED.md`'s reviewer was the hidden policy, noiseless, and
  its §11 named a reviewer who errs as free and not run. How much of the lever
  survives such a reviewer, and which errors cost it, was the question.

Its record is [`results_erring/FINDINGS_ERRING.md`](results_erring/FINDINGS_ERRING.md).
Its gate reads that plan and no other, counts its signature line, and guards
its one writer. `nested/` and `reuse/` are called by it and not edited, and
through `nested/` so are the packages `PLAN_NESTED.md` calls. **Everything in it
is free**, and it reproduces from the committed records in about fifty-five
minutes: the suite inside its first check, then the three runs scored side by
side in three processes.

```bash
python3 -m erring.score --dry-run                 # ER-g1..ER-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m erring.score          # Stage C · ER-a to ER-f, and ER-g
```

**[`PLAN_AGAIN.md`](PLAN_AGAIN.md) closed on 2026-12-08**: `PLAN_ERRING.md`'s
lever, with a selector that asks again where one answer decides a unit. Sergi
signed §0 on 2026-12-08, before any of its figures existed.
- **What it scored.** `PLAN_NESTED.md`'s lever on `PLAN_CORRECTIONS.md`'s three
  L final bases, with its units, builder, pool and budgets, under 200 new seeds
  of `PLAN_ERRING.md`'s reviewer erring at random a quarter of the time. Beside
  `PLAN_NESTED.md`'s selector, *plain*, two act where a unit hangs, where one
  answer, changed, would turn it: *repeat* asks that cell again at another
  arriving ticket, and *spread* asks the unit's heaviest cell not yet asked.
  Each row reads one arm's mean gain over another after fifty answers, labels
  or yes or no, and holds when it is above zero in every run.
- **Why.** Under `PLAN_ERRING.md`'s reviewers, a wrong answer at a unit's heavy
  cell moved the unit whole, and more answers repaired few such units. That
  plan's §11 named a selector that asks a heavy cell again as another lever,
  free and not run.

Its record is [`results_again/FINDINGS_AGAIN.md`](results_again/FINDINGS_AGAIN.md).
Its gate reads that plan and no other, counts its signature line, and guards
its one writer. `nested/`, `erring/` and `reuse/` are called by it and not
edited, and through `nested/` so are the packages `PLAN_NESTED.md` calls.
**Everything in it is free**, and it reproduces from the committed records in
about thirty-five minutes: the suite inside its first check, then the three
runs scored side by side in three processes.

```bash
python3 -m again.score --dry-run                  # AG-g1..AG-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m again.score           # Stage C · AG-a to AG-f, and AG-g
```

**[`PLAN_REVIEWER.md`](PLAN_REVIEWER.md) closed on 2026-12-09**:
`PLAN_NESTED.md`'s lever, answered by the loop's own model as its reviewer.
Sergi signed §0 on 2026-12-09, before any of its figures existed.
- **What it asked.** The loop's own model, with reasoning on and every call
  pinned to DeepInfra's fp8 endpoint, asked `PLAN_QUEUE_ALONE.md`'s plain
  question at level 1, the catalogue, for the queue of each of the 1,743
  arriving tickets, in two passes, four asks at a time.
- **What it scored.** Pass 1's answers, standing where the hidden policy's
  stood, on `PLAN_NESTED.md`'s lever over `PLAN_CORRECTIONS.md`'s three L final
  bases, against that plan's lines. Beside them stood 25 shuffled reviewers a
  run and pass, wrong at as many askable tickets at random, and
  `PLAN_CORRECTIONS.md`'s five at-once asks with no label, read as reviewers.
  Pass 2 is read beside.
- **Why.** `PLAN_NESTED.md`'s answers were the hidden policy's, and
  `PLAN_ERRING.md`'s and `PLAN_AGAIN.md`'s reviewers erred at random or toward
  a lean. Each named the model as reviewer as taking calls, and not run.

Its record is [`results_reviewer/FINDINGS_REVIEWER.md`](results_reviewer/FINDINGS_REVIEWER.md).
Its gate reads that plan and no other, counts its signature line, and guards
its three writers. `nested/`, `erring/`, `again/`, `questions/`,
`corrections/`, `queue_alone/`, `placement/`, `reasoned_loop/`,
`first_match/`, `authorship/`, `manual/`, `reuse/` and `rung2/` are called by
it and not edited; its asker is the loop's, with `placement/`'s pin.

Stages A and C are free, and each reproduces from the committed records in
under ten minutes, the suite inside its first check included. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor
gives the same answers back. A paid session does not start without Sergi
asking for it. Each pass took 27 minutes on DeepInfra, which refused no call
for the rate. A session stopped by an outage resumes from its partial file with
the same command.

```bash
python3 -m reviewer.ask --dry-run                                  # RV-g1..RV-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m reviewer.sample                        # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m reviewer.score                         # Stage C · RV-a to RV-e, and RV-f
PYTHONHASHSEED=0 python3 -m reviewer.names                         # POST-RUN · why the model names what it names
PYTHONHASHSEED=0 .venv/bin/python -m reviewer.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m reviewer.ask --session pass1  # then pass2, one at a time
```

**[`PLAN_FAMILY.md`](PLAN_FAMILY.md) closed on 2026-12-11**: three closed asks,
asked again of a model of another family. Sergi signed §0 on 2026-12-10,
before any of its figures existed.
- **What it asked.** `tencent/hy3`, pinned to Tencent's fp8 endpoint, and the
  loop's own model, pinned to DeepInfra's, in the same sessions, four asks at a
  time. Each ask went in its closed plan's bytes and under its closed request,
  with only the model and the pin replaced:
  - `PLAN_FIRST_MATCH.md`'s plain question at level 3, with reasoning off and
    on, at that plan's 320 decisions, in two passes;
  - `PLAN_MANUAL.md`'s compile at every level, five asks a level;
  - `PLAN_REVIEWER.md`'s plain question at level 1 for the 1,743 arriving
    tickets, in two passes.
- **What it scored.** Each family row read hy3's answers on a closed
  statistic: first match's accuracy at `FM-e`'s line, the compile's at
  `G-a`'s, the reviewer's configuration at `RV-a`'s lines with its band
  exchanged, and the share of the exception's tickets answered
  `SECURITY_INCIDENT` at one half. `FA-a` read the loop's own model, asked
  again, on the same lines.
- **Why.** `PLAN_REVIEWER.md` found the model reviewing the policy's exception
  by the catalogue's one line on security, and its `IDEAS.md` entry asked
  whether a reviewer of another family would read it so. Every record before
  it named one model.

Its record is [`results_family/FINDINGS_FAMILY.md`](results_family/FINDINGS_FAMILY.md).
Its gate reads that plan and no other, counts its signature line, and guards
its three writers. `first_match/`, `queue_alone/`, `manual/`, `reviewer/`,
`nested/`, `erring/`, `placement/`, `reasoned_loop/`, `apply/`,
`authorship/`, `reuse/` and `rung2/` are called by it, with their callees, and
not edited; its askers are the closed plans', with the model and the pin
replaced.

Stages A and C are free, and each reproduces from the committed records in
under ten minutes, the suite inside its first check included. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor
gives the same answers back. A paid session does not start without Sergi
asking for it. The five sessions took seven hours, most of it hy3's at the
reviewer, and neither pin refused a call for the rate. A session stopped by an
outage resumes from its partial file with the same command.

```bash
python3 -m family.ask --dry-run                                  # FA-g1..FA-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m family.sample                        # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m family.score                         # Stage C · FA-a to FA-f, and FA-g
PYTHONHASHSEED=0 python3 -m family.names                         # POST-RUN · why hy3 names what it names
PYTHONHASHSEED=0 python3 -m family.readings                      # POST-RUN · the closed rows for hy3, its language, and where it erred elsewhere · minutes
PYTHONHASHSEED=0 python3 -m family.register                      # POST-RUN · the language count's "no", what the keyword and off hours call, and t2_low · seconds
PYTHONHASHSEED=0 .venv/bin/python -m family.ask --session smoke  # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m family.ask --session fm1    # then fm2, compile, rv1, rv2, one at a time
```

**[`PLAN_HANDED.md`](PLAN_HANDED.md) closed on 2026-12-12**: the loop from a
base compiled once from the prose manual. Sergi signed §0 on 2026-12-12, before
any of its figures existed.
- **What it asked.** Every run started from one base, the seed:
  `PLAN_FAMILY.md`'s compile of level 2's prose manual by the loop's own model,
  with reasoning off. On it ran `PLAN_PLACEMENT.md`'s v1c loop, under level 2's
  system prompt with reasoning on, pinned to DeepInfra's fp8 endpoint, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2, three runs an arm, the arms
  alternating. The arms differ only in the first call at a reported error:
  - `c` sends v2b's blind paragraph, and tells it nothing;
  - `d` sends `PLAN_REPORTED.md`'s notice: the queue the engine decided and
    the rule that decided it;
  - `l` sends `PLAN_CORRECTIONS.md`'s report: the ticket's true queue.

  Beside each `l` run, the model compiled the prose again at once, with that
  run's labels and without.
- **What it scored.** By arm, how much of the seed's one gap a final base
  decides right, and what it decides wrongly of what the seed had right. The
  final bases of `l` against the prose compiled again at once with the same
  labels. And how often the blind first call names the account manager at the
  gap's tickets.
- **Why.** Sergi asked whether the findings allow building the founding idea's
  engine. Compiled once, the model writes the prose manual but for one region;
  through the loop from an empty base it does not. No loop had started from a
  base compiled once.

Its record is [`results_handed/FINDINGS_HANDED.md`](results_handed/FINDINGS_HANDED.md).
Its gate reads that plan and no other, counts its signature line, and guards
its four writers. `placement/`, `corrections/`, `reported/`, `channel/`,
`reasoned_loop/`, `manual/`, `family/`, `queue_alone/`, `first_match/`,
`blind/`, `authorship/`, `edges/`, `fidelity/`, `escalations/`, `reuse/` and
`rung2/` are called by it and not edited. Its calls go through
`placement/protocol.py`'s asker, with that plan's pin, and the at-once answers
through `corrections/ask.py`'s.

Stages A and C are free, and each reproduces from the committed records in
under ten minutes, the suite inside its first check included. **Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor
gives the same rules back. A paid run does not start without Sergi asking for
it. The nine runs' calls took about twenty minutes, and no call was refused
for the rate. A run stopped by an outage resumes from its partial file with the
same command.

```bash
python3 -m handed.run --dry-run                                     # HD-g1..HD-g3, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m handed.sample                           # Stage A · the design and the references
PYTHONHASHSEED=0 python3 -m handed.score                            # Stage C · HD-a to HD-f, and HD-g
PYTHONHASHSEED=0 .venv/bin/python -m handed.run --smoke             # Stage B · spends · only on Sergi's say
PYTHONHASHSEED=0 .venv/bin/python -m handed.ask --session smoke     # then one A_0
PYTHONHASHSEED=0 .venv/bin/python -m handed.run --arm d --rep 1     # then §2.3's order, one at a time
PYTHONHASHSEED=0 .venv/bin/python -m handed.ask --session at_once   # after the ninth run
```

**[`PLAN_EDIT.md`](PLAN_EDIT.md) closed on 2026-12-17**: at a reported error, an
edit with no model, on policies it had never met. Sergi signed §0 on 2026-12-17,
before any of its figures existed.
- **What it asked.** It ran an edit with no model on twenty policies of
  `PLAN_SENSITIVITY.md`'s family, each a list of 29 rules with one, three or six
  known damages, under `PLAN_CHANNEL.md`'s channel and its three draws. At a
  notice the edit widens one rule of the queue the reviewer names, just enough to
  hold the ticket, places it, and never undoes an earlier notice. Other arms drop
  one part of it, or know less:
  - `priorities` widens nothing, `no_keep` does not count the decisions an edit
    changes, `no_memory` forgets the earlier notices, and `neither` drops those
    last two;
  - `errs_100` and `errs_20` hear a reviewer who errs at one ticket in 100 or in
    20, and `only_wrong` hears that the decision was wrong and nothing else;
  - `table` puts the ticket's own row on top and edits nothing, and `undo` is a
    reference that knows the damages.
- **What it scored.** How much of its gap each base closes, how many runs end
  above the base they were handed, and what each part of the edit is worth. Every
  row reads the traffic, the exact share of arrivals under `harness/domain.py`'s
  distribution, which no record had read.
- **Why.** `PLAN_HANDED.md` repaired a base with a model and had no control
  without one. An outside report on its runs, reviewed at Sergi's request, led to
  an edit that closes the same gap once the queue is named.

Its record is [`results_edit/FINDINGS_EDIT.md`](results_edit/FINDINGS_EDIT.md).
Its gate reads that plan and no other, counts its signature line, and guards its
one writer. `sensitivity/`, `channel/`, `manual/`, `students/`, `nested/`,
`erring/`, `escalations/`, `reuse/` and `rung2/` are called by it and not edited.
**Everything in it is free**, and reproduces from the committed records. The
stage runs the suite first, and then took about a hundred minutes of its own over
thirteen processes of a loaded machine.

```bash
python3 -m edit.score --dry-run          # ED-g1..ED-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m edit.score   # the stage · ED-a to ED-g, and ED-h
```

**[`PLAN_MODEL_EDIT.md`](PLAN_MODEL_EDIT.md) closed on 2026-12-23**: at a reported
error, a model writes the repair, beside two repairs that cost nothing. Sergi
signed §0 on 2026-12-19, before any of its figures existed.
- **What it asked.** At each reported error the loops' own model, with reasoning
  on, pinned to DeepInfra's fp8 endpoint and given no manual, wrote the changes a
  damaged list needs. It was shown the list, the new notices with what the list
  decided and the right queue, and the tickets of earlier notices, and told that
  the list is a damaged copy and the ways it can be damaged. A check that reads
  no truth kept a change only if it put a noticed ticket right and wronged none
  that was right.
  - `each` asks at every notice, and `tens` at every tenth, with the ten
    together. Either hears forty notices a run; after them each ticket gets its
    own row on top.
  - `told` is `PLAN_EDIT.md`'s edit, whole, `table` the ticket's own row, and
    `undo` a reference that knows the damages, each run again on these bases.
  - The bases are three groups of twenty lists of 29 rules: new policies of
    `PLAN_SENSITIVITY.md`'s family with six damages (`unseen`) and with one
    (`near`), shown under queue names that say nothing, and copies of the hidden
    policy with six (`project`). One run a base, under `PLAN_CHANNEL.md`'s
    channel at coverage 1/2.
- **What it scored.** On how many bases each way of asking ends above both free
  repairs, and on `near` above the base it was handed, by the exact share of
  arrivals; and what each run repairs and breaks.
- **Why.** `PLAN_EDIT.md` set the bar a model has to clear at a reported error:
  an edit with no model, which repairs and harms, and the ticket's own row, which
  never harms and closes little.

Its record is
[`results_model_edit/FINDINGS_MODEL_EDIT.md`](results_model_edit/FINDINGS_MODEL_EDIT.md).
Its gate reads that plan and no other, counts its signature line, and guards
both writers. `edit/`, `sensitivity/`, `placement/`, `reasoned_loop/`,
`corrections/`, `authorship/`, `reuse/` and `rung2/` are called by it, with
their callees, and not edited. **Stage C is free** and reproduces from the
committed records. **Stage B spent**: its records are guarded, and a re-run
neither overwrites them nor gives the same answers back, so a paid session does
not start without Sergi asking for it. The six sessions took about five hours,
four runs at a time; the stage, under ten minutes, most of them the suite.

```bash
python3 -m model_edit.run --dry-run                                         # ME-g1..ME-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m model_edit.score                                # the stage · ME-a to ME-f, and ME-g
PYTHONHASHSEED=0 python3 -m model_edit.changes                              # POST-RUN · why its changes repair and seldom break · minutes
PYTHONHASHSEED=0 python3 -m model_edit.readings                             # POST-RUN · which change undoes a break, why the model nests, why moves break · seconds
PYTHONHASHSEED=0 python3 -m model_edit.missed                               # POST-RUN · why a point repaired first is put right less, what the nests' codebook misses · under a minute
PYTHONHASHSEED=0 .venv/bin/python -m model_edit.run --smoke                 # Stage B: spends — only if asked
PYTHONHASHSEED=0 .venv/bin/python -m model_edit.run --session tens_unseen   # then §8's order, never side by side
```

**[`PLAN_SELFCHECK.md`](PLAN_SELFCHECK.md) closed on 2026-12-27**: at a reported
error, an edit with no model that checks itself against its own log. Sergi signed
§0 on 2026-12-26, before any of its rows' figures existed.
- **What it asked.** `PLAN_EDIT.md`'s edit broke what nobody had complained
  about. This plan gave it a log of the arrivals it had decided in silence. A
  change is refused if it would turn more than three of them for each notice it
  puts right, and then the ticket gets a row of its own. The three comes from
  the channel's coverage, one half, and nobody fitted it. It ran on twenty new
  policies of `PLAN_SENSITIVITY.md`'s family, each a list of 29 rules with one,
  three or six known damages, under `PLAN_CHANNEL.md`'s channel and its three
  draws. Beside `checked`:
  - `told` is that plan's edit, whole, and `table` the ticket's own row;
  - `coin` accepts an edit as often as the check did, blindly, once a notice,
    and `coin_each` refuses each placement as often, blindly;
  - `weighs_1` and `weighs_7` are the check of someone who believes that every
    error is reported, or one in four;
  - `_100` and `_20` are the same arms under a reviewer who errs at one ticket
    in 100, or in 20.
- **What it scored.** How many runs end above the base they were handed, how
  much of the gap they close, and what the check is worth over the edit alone,
  the rows and the coin, by the exact share of arrivals.
- **Why.** `PLAN_EDIT.md`'s record said that its edit cannot be left to run on a
  base that is nearly right, and that it needs a check first.

Its record is
[`results_selfcheck/FINDINGS_SELFCHECK.md`](results_selfcheck/FINDINGS_SELFCHECK.md).
Its gate reads that plan and no other, counts its signature line, and guards its
one writer. `edit/`, `model_edit/material.py`, `channel/`, `manual/`,
`sensitivity/`, `rung2/` and `reuse/` are called by it and not edited.
**Everything in it is free**, and reproduces from the committed records. The
stage runs the suite and the checks first, 26 minutes of them, and then took
about an hour of its own, over thirteen processes.

```bash
python3 -m selfcheck.score --dry-run          # SC-g1..SC-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m selfcheck.score   # the stage · SC-a to SC-g, and SC-h
```

**[`PLAN_DRIFT.md`](PLAN_DRIFT.md) closed on 2026-12-28**: at a reported error,
the edit with no model when the policy changes, and when the reviewer misreads a
rule. Sergi signed §0 on 2026-12-27, before any of its rows' figures existed.
- **What it asked.** `PLAN_EDIT.md`'s edit remembers every notice and never
  undoes one. `PLAN_SELFCHECK.md`'s also keeps a log of the decisions nobody
  reported. This plan asked what both do when what they remember is wrong, on
  twenty new policies of `PLAN_SENSITIVITY.md`'s family, under
  `PLAN_CHANNEL.md`'s channel and its three draws.
  - **The policy changes** at arrival 1,000 of 2,000: one of its 29 rules is
    left out, narrowed, widened, given another queue or moved. The runs start
    from the old policy's list with six known damages, or from that list as it
    was.
  - **The reviewer misreads one rule** all through the run, beside a reviewer
    who errs at as many arrivals, scattered.
- **The arms.** `told` and `checked` are those two plans' edits, whole.
  `no_memory` drops the notices. `forgets` and `checked_forgets` empty their
  memories at the change. `window` and `checked_window` keep the last 500
  arrivals, and are not told that anything changed. `table` leaves only the
  tickets' own rows.
- **What it scored.** How many runs end above the list they are set beside, and
  what each memory is worth, by the exact share of arrivals.
- **Why.** Both records said that a policy that changes, and a reviewer whose
  errors hold across a region, would leave the edit defending mistakes.

Its record is
[`results_drift/FINDINGS_DRIFT.md`](results_drift/FINDINGS_DRIFT.md). Its gate
reads that plan and no other, counts its signature line, and guards its one
writer. `edit/`, `selfcheck/`, `model_edit/material.py`, `channel/`, `manual/`,
`sensitivity/`, `erring/`, `rung2/` and `reuse/` are called by it and not edited.
**Everything in it is free**, and reproduces from the committed records. The
stage runs the suite, the checks and the rehearsal first, about half an hour of
them, and then takes about 17 minutes of its own, over thirteen processes.

```bash
python3 -m drift.score --dry-run          # DR-g1..DR-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m drift.score   # the stage · DR-a to DR-i, and DR-j
```

**[`PLAN_MODEL_DRIFT.md`](PLAN_MODEL_DRIFT.md) closed on 2026-12-28**: at a
reported error, a model writes the repair, when the policy changes and when the
reviewer misreads a rule. Sergi signed §0 on 2026-12-28, before any of its rows'
figures existed.
- **What it asked.** `PLAN_MODEL_EDIT.md`'s model had repaired lists under a
  policy that stood still and a reviewer who never erred. This plan asked the
  same model for the repairs in the two cases `PLAN_DRIFT.md` had run without
  one, on twenty new policies of `PLAN_SENSITIVITY.md`'s family, shown under
  queue names that say nothing. It was asked at every tenth notice, with
  reasoning on, pinned to DeepInfra's fp8 endpoint and given no manual. One text
  serves every case. It says that the list may have been miscopied, that the
  policy may have changed and that the reviewer may misread a rule, and never
  which.
  - `right` starts from the policy's own list, and at arrival 1,000 of 2,000 one
    of its 29 rules is left out, narrowed, widened, given another queue or moved.
  - `damaged` starts from that list with six known damages, under the same
    change.
  - `misread` starts from the damaged list. The policy stays, and the reviewer
    misreads one rule all through the run.
- **The arms.** `logged` keeps the last 500 arrivals, their notices and their
  silent decisions, sees how many of those each rule made, and has a change
  refused that would turn too many of them. `plain` keeps the notices alone.
  Beside them run `PLAN_DRIFT.md`'s free arms: `checked_window`, `checked`,
  `told`, `window` and `table`. One run a policy, case and arm, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2.
- **What it scored.** On how many policies each arm of the model ends above both
  checked edits, and above the list it was handed; and what the log adds, by the
  exact share of arrivals.
- **Why.** `PLAN_DRIFT.md` found the free repair that can follow a policy that
  moves, which is the bar for a model asked to.

Its record is
[`results_model_drift/FINDINGS_MODEL_DRIFT.md`](results_model_drift/FINDINGS_MODEL_DRIFT.md).
Its gate reads that plan and no other, counts its signature line, and guards
both writers. `edit/`, `drift/`, `selfcheck/`, `model_edit/`, `nested/`,
`escalations/`, `corrections/`, `reasoned_loop/` and `reuse/` are called by it,
with their callees, and not edited. **Stage C is free** and reproduces from the
committed records. **Stage B spent**: its records are guarded, and a re-run
neither overwrites them nor gives the same answers back, so a paid session does
not start without Sergi asking for it. The three sessions took a little over
three hours, four runs at a time; the stage, eight minutes, most of them the
suite. A POST-RUN reading, `model_drift/readings.py`, says why the model
unlearns, what the ask after the last arrival is worth and whether the model
doubts the reviewer; it is free and takes seconds.

```bash
python3 -m model_drift.run --dry-run                                   # MD-g1..MD-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m model_drift.score                          # the stage · MD-a to MD-g, and MD-h
PYTHONHASHSEED=0 python3 -m model_drift.readings                       # POST-RUN · why it unlearns, what the last ask is worth, whether it doubts the reviewer · seconds
PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --smoke           # Stage B: spends — only if asked
PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --session right   # then misread and damaged, never side by side
```

**[`PLAN_GROWN.md`](PLAN_GROWN.md) closed on 2026-12-29**: at a reported error, a
model repairs a list a loop has grown. Sergi signed §0 on 2026-12-29, before any
of its rows' figures existed.
- **What it asked.** `PLAN_MODEL_EDIT.md` and `PLAN_MODEL_DRIFT.md` had a model
  repair lists a program had damaged. This plan gave the same model, with its log
  and no manual, lists that this project's loops had grown. It was asked at every
  tenth notice, with reasoning on, pinned to DeepInfra's fp8 endpoint, and a
  change of its could take the place of several rules.
  - `grown` is the last bases of twelve paid runs: three each of
    `PLAN_CORRECTIONS.md`'s arm L, `PLAN_RANKED.md`'s arms L and K, and
    `PLAN_REASONED_LOOP.md`'s impasse arm. Each is a list that keeps every
    decision its base made.
  - `copies` is, for each, the hidden policy with six damages, drawn until it was
    as wrong as its list by traffic.
- **The arms.** `model`, beside `PLAN_DRIFT.md`'s free arms: `checked_window`,
  `checked`, `told`, `window` and `table`. Two runs a list and arm, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2.
- **What it scored.** On how many lists of each group the model ends above both
  checked edits, on how many pairs it leaves more of the grown list unrepaired,
  and how many grown lists it brings to 0.95, by the exact share of arrivals.
- **Why.** A list a deployment would repair is one its loop wrote, and no
  program put its faults there.

Its record is
[`results_grown/FINDINGS_GROWN.md`](results_grown/FINDINGS_GROWN.md). Its gate
reads that plan and no other, counts its signature line, and guards both
writers. `edit/`, `drift/`, `selfcheck/`, `model_edit/`, `model_drift/`,
`nested/`, `escalations/`, `corrections/`, `reasoned_loop/`, `authorship/` and
`reuse/` are called by it, with their callees, and not edited. **Stage C is
free** and reproduces from the committed records. **Stage B spent**: its records
are guarded, and a re-run neither overwrites them nor gives the same answers
back, so a paid session does not start without Sergi asking for it. The two
sessions took an hour and a half, four runs at a time; the stage, seven minutes,
three of them the suite.

```bash
python3 -m grown.run --dry-run                                   # GL-g1..GL-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m grown.score                          # the stage · GL-a to GL-d, and GL-e
PYTHONHASHSEED=0 .venv/bin/python -m grown.run --smoke           # Stage B: spends — only if asked
PYTHONHASHSEED=0 .venv/bin/python -m grown.run --session copies  # then grown, never side by side
```

**[`PLAN_REWRITE.md`](PLAN_REWRITE.md) closed on 2026-12-30**: a list a loop has
grown, repaired or written again. Sergi signed §0 on 2026-12-30, before any of
its rows' figures existed.
- **What it asked.** By `PLAN_GROWN.md`'s own terms a grown list was to be
  repaired by the free edit or written again, and nothing had set the two side by
  side. This plan did, on that plan's twelve lists.
- **The arms.** Two runs a list and arm, under `PLAN_CHANNEL.md`'s channel at
  coverage 1/2 and the draws the lists had not grown under.
  - `checked` repairs the list at every notice with `PLAN_DRIFT.md`'s checked
    edit, which never forgets.
  - `again` leaves the list untouched, and at the end asks the model for a whole
    new one from the list, what each rule decided in silence and every notice.
  - `after` asks the same from the list `checked` leaves.
  - `tree` is `PLAN_STUDENTS.md`'s decision tree, fitted to what `checked`'s last
    list decides at the 2,000 arrivals.
  - The model is the loops' own, with reasoning on and no manual, pinned to
    DeepInfra's fp8 endpoint. It is asked three times a run, and the run's own log
    picks one answer. Every list ends deciding each noticed ticket as it was told.
- **What it scored.** On how many of the twelve lists one arm ends above another,
  by the exact share of arrivals, and on how many the tree recalls less of the two
  rarest queues.
- **Why.** A repair leaves a grown list longer and still the loop's. If a new list
  from the same notices were as good, the patching would not be needed.

Its record is
[`results_rewrite/FINDINGS_REWRITE.md`](results_rewrite/FINDINGS_REWRITE.md). Its
gate reads that plan and no other, counts its signature line, and guards the three
writers. `edit/`, `drift/`, `model_edit/`, `model_drift/`, `grown/`, `students/`,
`corrections/`, `first_match/`, `nested/`, `escalations/`, `manual/`,
`reasoned_loop/`, `authorship/`, `reuse/` and `rung2/` are called by it, with their
callees, and not edited. **Stages A and C are free** and reproduce from the
committed records. **Stage B spent**: its records are guarded, and a re-run neither
overwrites them nor gives the same answers back, so a paid session does not start
without Sergi asking for it. The three passes took an hour and twenty minutes, six
asks at a time; the stage, four minutes, most of them the suite.

```bash
python3 -m rewrite.ask --dry-run                                   # RW-g1..RW-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m rewrite.sample                         # Stage A · the 48 messages' digests and §1's counts
PYTHONHASHSEED=0 python3 -m rewrite.score                          # Stage C · RW-a to RW-e, and RW-f
PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session smoke   # Stage B: spends — only if asked
PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session pass1   # then pass2 and pass3, never side by side
```

**[`PLAN_REAL_LISTS.md`](PLAN_REAL_LISTS.md) closed on 2026-12-30**: rule lists
that people keep, read for how their rules meet. Sergi signed §0 on 2026-12-30,
before any statistic of its rows had been read on a held-out list.
- **What it asked.** Every policy in this repository was the hidden one, or was
  drawn from it, and one hand wrote it and the engine that fails on it. This plan
  counted how often real lists have its shape, with no model and no call.
- **The lists.** 149 `CODEOWNERS` files and 35 firewalls, held out. 17 and 6 more
  were spent on drafting, and no row reads them.
- **What it scored.** On how many lists as many of the disagreeing pairs cross as in
  the hidden policy; on how many the counts get a pair wrong; on how many they
  decide nearly every contested file right; on how many one order of the actions
  settles every crossing pair; and on how many no rule is buried under another's.
- **Why.** *One synthetic policy* is the first objection a reader raises, and
  `ARBITRATION_REPORT.md` §9.1 had left the question open.

Its record is
[`results_real_lists/FINDINGS_REAL_LISTS.md`](results_real_lists/FINDINGS_REAL_LISTS.md).
Its gate reads that plan and no other, and counts its signature line. **Everything
in it is free**, and takes two minutes and a half, most of them the suite. **The
lists' texts are not in the repository**: they are other people's. What is committed
is each list as numbers, and every row reproduces from that.

```bash
python3 -m real_lists.score --dry-run          # RE-g1..RE-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m real_lists.score   # RE-a to RE-h, and RE-i
```

**[`PLAN_REAL_DRIFT.md`](PLAN_REAL_DRIFT.md) closed on 2026-12-30**: ownership lists
whose policy moved for a year, and what follows them at no cost. Sergi signed §0 on
2026-12-30, before any arm but the untouched list had run on a held-out list.
- **What it asked.** The edits with no model had met policies a program drew and
  damaged. This plan played, on the 149 `CODEOWNERS` files of `PLAN_REAL_LISTS.md`,
  what people changed in a year.
- **What it scored.** On how many lists the checked edit, and a folder that climbs, end
  above the untouched list, and on how many quiet ones they do not end below it; what
  each is worth over the file's own folder; and what a proposer that never errs would
  still add.
- **Why.** Whether a paid loop on such a list has anything to earn is a question that
  costs nothing to ask first.

Its record is
[`results_real_drift/FINDINGS_REAL_DRIFT.md`](results_real_drift/FINDINGS_REAL_DRIFT.md).
Its gate reads that plan and no other, and counts its signature line. **Everything in it
is free**, and takes some seven minutes on eight processes. **The histories are not in the
repository**: they are other people's, and the dry run and the stage need them on disk.
`python3 -m real_drift.fetch` takes them again by their commits. Every row reproduces
without them, from the committed runs. A POST-RUN reading, `real_drift/early.py`, says
whether the lists where a proposer would have something to add can be told by what was
heard in their first quarter; it is free, takes seconds, and needs the histories too.

```bash
python3 -m real_drift.score --dry-run          # OW-g1..OW-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m real_drift.score   # OW-a to OW-h, and OW-i
PYTHONHASHSEED=0 python3 -m real_drift.early   # POST-RUN · whether the lists with room can be told in their first quarter · seconds
```

**[`PLAN_REAL_MODEL.md`](PLAN_REAL_MODEL.md) closed on 2026-12-31**: ownership lists that
are moving, and what a model adds to the free rules. Sergi signed §0 on 2026-12-31, before
any call and before any arm had run past the first quarter of its lists, and §8's amendment
the same day, before anyone had read an outcome.
- **What it asked.** On the lists whose first quarter says that they are moving, a model was
  asked at every notice which other files go to the owner just named.
- **What it scored.** On how many lists the model ends above every free arm, and not below
  the one it replaced; what it is worth over a program in its place, and how much it gets of
  what a proposer that never errs would add; how often its first answer is exact; and whether
  the flag that chose the lists carries to new ones.
- **Why.** `PLAN_REAL_DRIFT.md` had left room above the free rules on some lists, and a model
  can read names that no program here does.

Its record is
[`results_real_model/FINDINGS_REAL_MODEL.md`](results_real_model/FINDINGS_REAL_MODEL.md).
Its gate reads that plan and no other, counts every signature line, and requires both.
**Stage B spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same answers back. Stages A and C are free. **Neither the histories nor the answers are in
the repository**: both hold other people's paths. `python3 -m real_model.sample --fetch` takes
the histories again by their commits. The stage plays the runs again from the kept answers, so
it runs only where they are. The rows can be counted from `runs.json.gz` anywhere.

```bash
python3 -m real_model.run --dry-run                            # OM-g1..OM-g4, blocking; writes nothing
PYTHONHASHSEED=0 python3 -m real_model.sample                  # Stage A · the lists and their flags
PYTHONHASHSEED=0 .venv/bin/python -m real_model.run --smoke    # Stage B · spends
PYTHONHASHSEED=0 .venv/bin/python -m real_model.run --session  # then the session
PYTHONHASHSEED=0 python3 -m real_model.score                   # Stage C · OM-a to OM-f, and OM-g
PYTHONHASHSEED=0 python3 -m real_model.believe                 # POST-RUN · which of the two to believe at a notice, the model or the program · under a minute
```

**[`PLAN_REAL_BIRTHS.md`](PLAN_REAL_BIRTHS.md) closed on 2026-12-31**: ownership lists that
start from nothing, and what a free program writes. §0 was signed on 2026-12-31, before any
program had run on a held-out list. **The line is in Claude's hand, at Sergi's word**, as an
exception for that plan alone.
- **What it asked.** Over the first year of a repository's `CODEOWNERS`, how far a program that
  starts with no list, costs nothing and hears of half of its wrong decisions gets.
- **What it scored.** On how many lists it ends above no list at all; what it is worth over the
  file's own folder; whether writing the whole list again adds to it; what the list people wrote
  on the first day is worth at the start and at the end; and what a proposer that never errs
  would still add.
- **Why.** The project's question starts from an empty base, and its free programs had always
  been given a list.

Its record is
[`results_real_births/FINDINGS_REAL_BIRTHS.md`](results_real_births/FINDINGS_REAL_BIRTHS.md).
Its gate reads that plan and no other, and counts its signature line. **Everything in it is
free.** The stage takes an hour and a half on eight processes, nearly all of it a second version
of the programs. **The histories are not in the repository**: they are other people's, and the
dry run and the stage need them on disk. `python3 -m real_births.fetch` takes them again by their
commits. Every row reproduces without them, from the committed runs. A POST-RUN reading,
`real_births/early.py`, says whether the lists where a proposer would have something to add can be
told by the first notices; it is free, takes seconds, and needs the histories too.

```bash
python3 -m real_births.score --dry-run          # BI-g1..BI-g3, blocking; writes nothing · two minutes
PYTHONHASHSEED=0 python3 -m real_births.score   # BI-a to BI-h, and BI-i
PYTHONHASHSEED=0 python3 -m real_births.early   # POST-RUN · whether the lists with room can be told from the first notices · seconds
```

**[`PLAN_REAL_CAPABLE.md`](PLAN_REAL_CAPABLE.md) closed on 2027-01-01**: the same notices, asked of a
more capable model. Sergi signed §0 on 2027-01-01, before either model had been sent a question by
it.
- **What it asked.** Whether a more capable model, given the closed session's messages byte for byte,
  names exactly the right files more often than the first did.
- **What it scored.** How often its answer is exact, beside what an arm needs to earn something, beside
  the first model asked again, and beside two free rules; how often it is where no free rule is; and
  whether the first model had moved since.
- **Why.** The next paid plan on ownership lists would use up the last ones nobody here has read. This
  is the filter before it, and it plays no list.

Its record is
[`results_real_capable/FINDINGS_REAL_CAPABLE.md`](results_real_capable/FINDINGS_REAL_CAPABLE.md).
Its gate reads that plan and no other, and counts its signature line. **Stage B spent**, of two
accounts: one arm is asked of Anthropic's own API, through its SDK, and the other of OpenRouter. Its
records are guarded, and a re-run neither overwrites them nor gives the same answers back. Stages A and
C are free. **The questions are rebuilt from the closed session's kept answers, so the dry run, the
sample and the stage run only where those are.** Every row can be counted from `score.json` anywhere.

```bash
python3 -m real_capable.ask --dry-run                            # CM-g1..CM-g4, blocking; writes nothing · five minutes
PYTHONHASHSEED=0 python3 -m real_capable.sample                  # Stage A · the notices drawn
PYTHONHASHSEED=0 .venv/bin/python -m real_capable.ask --smoke    # Stage B · spends
PYTHONHASHSEED=0 .venv/bin/python -m real_capable.ask --session  # then the session
PYTHONHASHSEED=0 python3 -m real_capable.score                   # Stage C · CM-a to CM-e, and CM-f
PYTHONHASHSEED=0 python3 -m real_capable.message                 # POST-RUN · whether the message holds the answer · a minute or two
PYTHONHASHSEED=0 python3 -m real_capable.asking                  # POST-RUN · what a question more to the reviewer is worth · three minutes
PYTHONHASHSEED=0 python3 -m real_capable.unsure                  # POST-RUN · what is left of it where the reviewer does not know, or errs · five minutes
PYTHONHASHSEED=0 python3 -m real_capable.wording                 # POST-RUN · how the question to the reviewer is put · two minutes
PYTHONHASHSEED=0 python3 -m real_capable.reach                   # POST-RUN · what it is worth to ask how far it reaches · a minute
```

**[`PLAN_REAL_ASKING.md`](PLAN_REAL_ASKING.md) closed on 2027-01-02**: a program that asks whoever
complains. Sergi signed §0 on 2027-01-02, before any program had run past the first quarter of a new
list.
- **What it asked.** Whether two or three questions to the person who named a file, whose another one
  is, are worth on new lists what they had been on closed ones.
- **What it scored.** The share of arrivals decided right after the first quarter, beside the best of
  nine free rules, beside the same replies spent on hearing of more errors, and beside hearing of every
  error: once with a reviewer who always knows, and once with one who fails.
- **Why.** Two models had not been able to say which files change hands together. Whoever complains often
  can, and a program that asks them is what any model there would have to beat.

Its record is
[`results_real_asking/FINDINGS_REAL_ASKING.md`](results_real_asking/FINDINGS_REAL_ASKING.md). Everything
in it is free. Its gate reads that plan and no other, and counts its signature line. **The histories are
not in the repository**: `python3 -m real_asking.fetch` takes the new ones again by their commits, and the
dry run reads the closed plans' as well. The rows can be counted from `runs.json.gz` anywhere.

```bash
python3 -m real_asking.score --dry-run            # AK-g1..AK-g4, blocking; writes nothing · twelve minutes on eight processes
PYTHONHASHSEED=0 python3 -m real_asking.score     # AK-a to AK-f, and AK-g · a quarter of an hour
PYTHONHASHSEED=0 python3 -m real_asking.failures  # POST-RUN · which of the reviewer's two failures costs the lead · five minutes
PYTHONHASHSEED=0 python3 -m real_asking.early     # POST-RUN · whether the first quarter's complaints say where asking pays · seconds
PYTHONHASHSEED=0 python3 -m real_asking.remembers # POST-RUN · whoever replies goes by an older list · twelve minutes
```

What each of them should produce is in the record it belongs to; the corrected
figures are indexed in [`STATUS.md`](STATUS.md). And before touching anything,
the test suite — **no API calls and no writes to `results*/`**:

```bash
python3 -m tests.parallel        # or, in one process: python3 -m unittest discover
```

The pre-commit hook and CI run it on their own; to enable the hook in your
clone, once:

```bash
git config core.hooksPath .githooks
```

> **Rungs 3 and 4 do not reproduce their published figures to the digit, and
> since August 8, 2026 those figures are also superseded.** Two separate things,
> now separated by measurement:
>
> - **The tie-break**, non-deterministic because it depended on `PYTHONHASHSEED`,
>   fixed on August 6, 2026. `order_search` no longer prints what the record
>   says, by a margin in the fourth decimal.
> - **The algorithm.** The greedy search was weak. A multi-start local search,
>   validated first against the hidden policy whose optimum is known by
>   construction, moved rung 3's test and withdrew rung 4's "change of regime".
>
> Leaving the tie-break fix unexecuted until the optimizer arrived is what made
> those two separable, and what each was worth is in the errata both rungs'
> FINDINGS carry; the original records are untouched beside the new ones.
>
> **Which surface a figure is measured on now matters and is stated** — the
> long-tailed corpus or the uniform case space, which answer different questions
> and can rank two orders in opposite directions. See
> [`STATUS.md`](STATUS.md), "Before reading any figure".
>
> The ceilings that do not depend on any search reproduce exactly and are
> unaffected.

**The only thing that costs money** is the real proposer, which needs the venv
and the key (see *Getting started*):

```bash
.venv/bin/python run_experiment.py llm --n 100                      # rung 1
.venv/bin/python -m rung2.run2 --n 100 --seed 17 --prompt-version v2   # rung 2
```

They write `results/llm_run_n100.json` and `results2/llm_run2_n100_v2.json`. If
the file is already there they abort without spending anything; see the warning
below.

`rung2/run2.py` accepts `--prompt-version v1|v2`; both versions of the prompt
are kept in the code and every run stores in full the one it used. The record of
the change is in [`results2/CHANGELOG.md`](results2/CHANGELOG.md).

> ⚠️ **Reproducing a figure overwrites its own record.** Nearly all the scripts
> above dump their JSON on finishing, over the published file:
>
> | script | file it rewrites | guarded |
> |---|---|---|
> | `run_experiment.py frontier` | `results/frontier.json` | no, on purpose |
> | `run_experiment.py llm` | `results/llm_run_n<N>.json` | **yes** |
> | `harness/subsumption_check.py` | `results/subsumption.json` | no, on purpose |
> | `harness/default_rule_control.py` | `results/default_rule_control.json` | no, on purpose |
> | `harness/learned_subsumption.py` | `results/learned_subsumption.json` | no, on purpose |
> | `rung2/ceiling_check2.py` | `results2/ceiling2.json` | no, on purpose |
> | `rung2/ceiling_check2_space.py` | `results2/ceiling2_space.json` | no, on purpose |
> | `sensitivity/generator_check.py` | `results_sensitivity/generator_check.json` | no, on purpose |
> | `sensitivity/sweep.py` | `results_sensitivity/sweep.json` | **refuses while the plan is unsigned** |
> | `ilp/induce_check.py` | `results_ilp/induce_check.json` | no, on purpose |
> | `ilp/compare.py` | `results_ilp/compare.json` | **refuses while the plan is unsigned** |
> | `ilp/labels.py` | `results_ilp/labels.json` | **refuses while the plan is unsigned** |
> | `ilp/margin.py` | `results_ilp/margin.json` | **refuses while the plan is unsigned** |
> | `ilp/chosen.py` | `results_ilp/chosen.json` | **refuses while the plan is unsigned** |
> | `reuse/frontier.py` | `results_reuse/frontier.json` | **refuses while the plan is unsigned** |
> | `reuse/readout.py` | `results_reuse/readout_n100.json` | **refuses while the plan is unsigned** |
> | `reuse/run.py` | `results_reuse/run_n*.json` | **yes** — and it refuses while the plan is unsigned |
> | `reuse/score.py` | `results_reuse/score.json` | **refuses while the plan is unsigned** |
> | `reuse/structure.py` | `results_reuse/structure.json` | **refuses while the plan is unsigned** |
> | `authorship/run.py` | `results_authorship/run_n*.json` | **yes** — and it refuses while the plan is unsigned |
> | `authorship/score.py` | `results_authorship/score.json` | **refuses while the plan is unsigned** |
> | `authorship/refused.py` | `results_authorship/refused.json` | **refuses while the plan is unsigned** |
> | `overlap/run.py` | `results_overlap/run_n*.json` | **yes** — and it refuses while the plan is unsigned |
> | `overlap/score.py` | `results_overlap/score.json` | **refuses while the plan is unsigned** |
> | `overlap/readings.py` | `results_overlap/readings.json` | **refuses while the plan is unsigned** |
> | `overlap/readings_v1.py` | `results_overlap/readings_v1.json` | **refuses while the plan is unsigned** |
> | `blind/run.py` | `results_blind/run_n*.json` | **yes** — and it refuses while the plan is unsigned |
> | `blind/score.py` | `results_blind/score.json` | **refuses while the plan is unsigned** |
> | `blind/readings.py` | `results_blind/readings.json` | **refuses while the plan is unsigned** |
> | `blind/cycles.py` | `results_blind/cycles.json` | **refuses while the plan is unsigned** |
> | `blind/closure.py` | `results_blind/closure.json` | **refuses while the plan is unsigned** |
> | `blind/yielding.py` | `results_blind/yielding.json` | **refuses while the plan is unsigned** |
> | `fidelity/sample.py` | `results_fidelity/sample.json` | **refuses while the plan is unsigned** |
> | `fidelity/ask.py` | `results_fidelity/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `fidelity/score.py` | `results_fidelity/score.json` | **refuses while the plan is unsigned** |
> | `screen/sample.py` | `results_screen/sample.json` | **refuses while the plan is unsigned** |
> | `screen/ask.py` | `results_screen/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `screen/score.py` | `results_screen/score.json` | **refuses while the plan is unsigned** |
> | `ranking/sample.py` | `results_ranking/sample.json` | **refuses while the plan is unsigned** |
> | `ranking/ask.py` | `results_ranking/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `ranking/score.py` | `results_ranking/score.json` | **refuses while the plan is unsigned** |
> | `ranking/yielding.py` | `results_ranking/yielding.json` | **refuses while the plan is unsigned** |
> | `manual/sample.py` | `results_manual/sample.json` | **refuses while the plan is unsigned** |
> | `manual/ask.py` | `results_manual/compile_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `manual/run.py` | `results_manual/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `manual/score.py` | `results_manual/score.json` | **refuses while the plan is unsigned** |
> | `manual/readings.py` | `results_manual/readings.json` | **refuses while the plan is unsigned** |
> | `manual/after_readings.py` | `results_manual/after_readings.json` | **refuses while the plan is unsigned** |
> | `manual/notes.py` | `results_manual/notes.json` | **refuses while the plan is unsigned** |
> | `apply/sample.py` | `results_apply/sample.json` | **refuses while the plan is unsigned** |
> | `apply/ask.py` | `results_apply/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `apply/score.py` | `results_apply/score.json` | **refuses while the plan is unsigned** |
> | `apply/providers.py` | `results_apply/providers.json` | **refuses while the plan is unsigned** |
> | `queue_alone/sample.py` | `results_queue_alone/sample.json` | **refuses while the plan is unsigned** |
> | `queue_alone/ask.py` | `results_queue_alone/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `queue_alone/score.py` | `results_queue_alone/score.json` | **refuses while the plan is unsigned** |
> | `queue_alone/orders.py` | `results_queue_alone/orders.json` | **refuses while the plan is unsigned** |
> | `first_match/sample.py` | `results_first_match/sample.json` | **refuses while the plan is unsigned** |
> | `first_match/ask.py` | `results_first_match/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `first_match/score.py` | `results_first_match/score.json` | **refuses while the plan is unsigned** |
> | `reasoned_rule/sample.py` | `results_reasoned_rule/sample.json` | **refuses while the plan is unsigned** |
> | `reasoned_rule/ask.py` | `results_reasoned_rule/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `reasoned_rule/score.py` | `results_reasoned_rule/score.json` | **refuses while the plan is unsigned** |
> | `reasoned_loop/sample.py` | `results_reasoned_loop/sample.json` | **refuses while the plan is unsigned** |
> | `reasoned_loop/run.py` | `results_reasoned_loop/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `reasoned_loop/score.py` | `results_reasoned_loop/score.json` | **refuses while the plan is unsigned** |
> | `reasoned_loop/decided.py` | `results_reasoned_loop/decided.json` | **refuses while the plan is unsigned** |
> | `reasoned_loop/unplaced.py` | `results_reasoned_loop/unplaced.json` | **refuses while the plan is unsigned** |
> | `reasoned_loop/governed.py` | `results_reasoned_loop/governed.json` | **refuses while the plan is unsigned** |
> | `channel/sample.py` | `results_channel/sample.json` | **refuses while the plan is unsigned** |
> | `channel/run.py` | `results_channel/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `channel/score.py` | `results_channel/score.json` | **refuses while the plan is unsigned** |
> | `channel/lost.py` | `results_channel/lost.json` | **refuses while the plan is unsigned** |
> | `channel/oncall.py` | `results_channel/oncall.json` | **refuses while the plan is unsigned** |
> | `placement/sample.py` | `results_placement/sample.json` | **refuses while the plan is unsigned** |
> | `placement/run.py` | `results_placement/loop_*.json, bridge.json` | **yes** — and it refuses while the plan is unsigned |
> | `placement/score.py` | `results_placement/score.json` | **refuses while the plan is unsigned** |
> | `placement/oncall.py` | `results_placement/oncall.json` | **refuses while the plan is unsigned** |
> | `placement/provider.py` | `results_placement/provider.json` | **refuses while the plan is unsigned** |
> | `placement/births.py` | `results_placement/births.json` | **refuses while the plan is unsigned** |
> | `placement/cost.py` | `results_placement/cost.json` | **refuses while the plan is unsigned** |
> | `whole/sample.py` | `results_whole/sample.json` | **refuses while the plan is unsigned** |
> | `whole/run.py` | `results_whole/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `whole/score.py` | `results_whole/score.json` | **refuses while the plan is unsigned** |
> | `whole/oncall.py` | `results_whole/oncall.json` | **refuses while the plan is unsigned** |
> | `whole/security.py` | `results_whole/security.json` | **refuses while the plan is unsigned** |
> | `whole/paragraph.py` | `results_whole/paragraph.json` | **refuses while the plan is unsigned** |
> | `halves/sample.py` | `results_halves/sample.json` | **refuses while the plan is unsigned** |
> | `halves/ask.py` | `results_halves/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `halves/score.py` | `results_halves/score.json` | **refuses while the plan is unsigned** |
> | `halves/hidden.py` | `results_halves/hidden.json` | **refuses while the plan is unsigned** |
> | `corrections/sample.py` | `results_corrections/sample.json` | **refuses while the plan is unsigned** |
> | `corrections/run.py` | `results_corrections/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `corrections/ask.py` | `results_corrections/atonce_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `corrections/score.py` | `results_corrections/score.json` | **refuses while the plan is unsigned** |
> | `ranked/sample.py` | `results_ranked/sample.json` | **refuses while the plan is unsigned** |
> | `ranked/run.py` | `results_ranked/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `ranked/ask.py` | `results_ranked/atonce_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `ranked/score.py` | `results_ranked/score.json` | **refuses while the plan is unsigned** |
> | `cause/sample.py` | `results_cause/sample.json` | **refuses while the plan is unsigned** |
> | `cause/ask.py` | `results_cause/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `cause/score.py` | `results_cause/score.json` | **refuses while the plan is unsigned** |
> | `cause/review.py` | `results_cause/review.json` | **refuses while the plan is unsigned** |
> | `cause/general.py` | `results_cause/general.json` | **refuses while the plan is unsigned** |
> | `cause/narrow.py` | `results_cause/narrow.json` | **refuses while the plan is unsigned** |
> | `impasse/sample.py` | `results_impasse/sample.json` | **refuses while the plan is unsigned** |
> | `impasse/run.py` | `results_impasse/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `impasse/score.py` | `results_impasse/score.json` | **refuses while the plan is unsigned** |
> | `impasse/lost.py` | `results_impasse/lost.json` | **refuses while the plan is unsigned** |
> | `impasse/notice.py` | `results_impasse/notice.json` | **refuses while the plan is unsigned** |
> | `impasse/draws.py` | `results_impasse/draws.json` | **refuses while the plan is unsigned** |
> | `decided/sample.py` | `results_decided/sample.json` | **refuses while the plan is unsigned** |
> | `decided/ask.py` | `results_decided/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `decided/score.py` | `results_decided/score.json` | **refuses while the plan is unsigned** |
> | `reported/sample.py` | `results_reported/sample.json` | **refuses while the plan is unsigned** |
> | `reported/run.py` | `results_reported/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `reported/score.py` | `results_reported/score.json` | **refuses while the plan is unsigned** |
> | `reported/gain.py` | `results_reported/gain.json` | **refuses while the plan is unsigned** |
> | `reported/nest.py` | `results_reported/nest.json` | **refuses while the plan is unsigned** |
> | `default/sample.py` | `results_default/sample.json` | **refuses while the plan is unsigned** |
> | `default/ask.py` | `results_default/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `default/score.py` | `results_default/score.json` | **refuses while the plan is unsigned** |
> | `default/day.py` | `results_default/day.json` | **refuses while the plan is unsigned** |
> | `default/catchall.py` | `results_default/catchall.json` | **refuses while the plan is unsigned** |
> | `missing/sample.py` | `results_missing/sample.json` | **refuses while the plan is unsigned** |
> | `missing/run.py` | `results_missing/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `missing/score.py` | `results_missing/score.json` | **refuses while the plan is unsigned** |
> | `missing/gain.py` | `results_missing/gain.json` | **refuses while the plan is unsigned** |
> | `missing/rounds.py` | `results_missing/rounds.json` | **refuses while the plan is unsigned** |
> | `questions/score.py` | `results_questions/score.json` | **refuses while the plan is unsigned** |
> | `nested/score.py` | `results_nested/score.json` | **refuses while the plan is unsigned** |
> | `erring/score.py` | `results_erring/score.json` | **refuses while the plan is unsigned** |
> | `again/score.py` | `results_again/score.json` | **refuses while the plan is unsigned** |
> | `reviewer/sample.py` | `results_reviewer/sample.json` | **refuses while the plan is unsigned** |
> | `reviewer/ask.py` | `results_reviewer/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `reviewer/score.py` | `results_reviewer/score.json` | **refuses while the plan is unsigned** |
> | `reviewer/names.py` | `results_reviewer/names.json` | **refuses while the plan is unsigned** |
> | `family/sample.py` | `results_family/sample.json` | **refuses while the plan is unsigned** |
> | `family/ask.py` | `results_family/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `family/score.py` | `results_family/score.json` | **refuses while the plan is unsigned** |
> | `family/names.py` | `results_family/names.json` | **refuses while the plan is unsigned** |
> | `family/readings.py` | `results_family/readings.json` | **refuses while the plan is unsigned** |
> | `family/register.py` | `results_family/register.json` | **refuses while the plan is unsigned** |
> | `handed/sample.py` | `results_handed/sample.json` | **refuses while the plan is unsigned** |
> | `handed/run.py` | `results_handed/loop_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `handed/ask.py` | `results_handed/ask_*.json` | **yes** — and it refuses while the plan is unsigned |
> | `handed/score.py` | `results_handed/score.json` | **refuses while the plan is unsigned** |
> | `edit/score.py` | `results_edit/score.json` | **refuses while the plan is unsigned** |
> | `model_edit/run.py` | `results_model_edit/<session>.json` | **yes** — and it refuses while the plan is unsigned |
> | `model_edit/score.py` | `results_model_edit/score.json` | **refuses while the plan is unsigned** |
> | `model_edit/changes.py` | `results_model_edit/changes.json` | **refuses while the plan is unsigned** |
> | `model_edit/readings.py` | `results_model_edit/readings.json` | **refuses while the plan is unsigned** |
> | `model_edit/missed.py` | `results_model_edit/missed.json` | **refuses while the plan is unsigned**; `--pilot-codes` and `--codes` write `hand_pilot.json` and `hand_codes.json`, each once |
> | `selfcheck/score.py` | `results_selfcheck/score.json` | **refuses while the plan is unsigned** |
> | `drift/score.py` | `results_drift/score.json` | **refuses while the plan is unsigned** |
> | `model_drift/run.py` | `results_model_drift/<session>.json` | **yes** — and it refuses while the plan is unsigned |
> | `model_drift/score.py` | `results_model_drift/score.json` | **refuses while the plan is unsigned** |
> | `model_drift/readings.py` | `results_model_drift/readings.json` | **refuses while the plan is unsigned**; `--codes` writes `doubts_by_hand.json`, once |
> | `grown/run.py` | `results_grown/<session>.json` | **yes** — and it refuses while the plan is unsigned |
> | `grown/score.py` | `results_grown/score.json` | **refuses while the plan is unsigned** |
> | `rewrite/sample.py` | `results_rewrite/sample.json` | **refuses while the plan is unsigned** |
> | `rewrite/ask.py` | `results_rewrite/<session>.json` | **yes** — and it refuses while the plan is unsigned |
> | `rewrite/score.py` | `results_rewrite/score.json` | **refuses while the plan is unsigned** |
> | `real_lists/score.py` | `results_real_lists/score.json` | **refuses while the plan is unsigned**; where the lists' texts are at hand it writes `population.json` and `lists.json.gz` too |
> | `real_drift/score.py` | `results_real_drift/score.json` | **refuses while the plan is unsigned**; it writes `population.json` and `runs.json.gz` too |
> | `real_drift/early.py` | `results_real_drift/early.json` | **refuses while the plan is unsigned** |
> | `real_model/sample.py` | `results_real_model/population.json` | **refuses while the plan is unsigned** |
> | `real_model/run.py` | `results_real_model/<session>.json` | **yes** — and it refuses while the plan is unsigned |
> | `real_model/score.py` | `results_real_model/score.json` | **refuses while the plan is unsigned**; it writes `runs.json.gz` too |
> | `real_model/believe.py` | `results_real_model/believe.json` | **refuses while the plan is unsigned** |
> | `real_births/score.py` | `results_real_births/score.json` | **refuses while the plan is unsigned**; it writes `population.json` and `runs.json.gz` too |
> | `real_births/early.py` | `results_real_births/early.json` | **refuses while the plan is unsigned** |
> | `real_capable/sample.py` | `results_real_capable/sample.json` | **refuses while the plan is unsigned** |
> | `real_capable/ask.py` | `results_real_capable/<session>.json` | **yes** — and it refuses while the plan is unsigned |
> | `real_capable/score.py` | `results_real_capable/score.json` | **refuses while the plan is unsigned** |
> | `real_capable/message.py` | `results_real_capable/message.json` | **refuses while the plan is unsigned** |
> | `real_capable/asking.py` | `results_real_capable/asking.json` | **refuses while the plan is unsigned** |
> | `real_capable/unsure.py` | `results_real_capable/unsure.json` | **refuses while the plan is unsigned** |
> | `real_capable/wording.py` | `results_real_capable/wording.json` | **refuses while the plan is unsigned** |
> | `real_capable/reach.py` | `results_real_capable/reach.json` | **refuses while the plan is unsigned** |
> | `real_asking/score.py` | `results_real_asking/score.json` | **refuses while the plan is unsigned**; it writes `population.json` and `runs.json.gz` too |
> | `real_asking/failures.py` | `results_real_asking/failures.json` | **refuses while the plan is unsigned** |
> | `real_asking/early.py` | `results_real_asking/early.json` | **refuses while the plan is unsigned** |
> | `real_asking/remembers.py` | `results_real_asking/remembers.json` | **refuses while the plan is unsigned** |
> | `corrections/forgotten.py` | `results_corrections/forgotten.json` | **refuses while the plan is unsigned** |
> | `corrections/broad.py` | `results_corrections/broad.json` | **refuses while the plan is unsigned** |
> | `corrections/fall.py` | `results_corrections/fall.json` | **refuses while the plan is unsigned** |
> | `corrections/paths.py` | `results_corrections/paths.json` | **refuses while the plan is unsigned** |
> | `corrections/gateway.py` | `results_corrections/gateway.json` | **refuses while the plan is unsigned** |
> | `corrections/doors.py` | `results_corrections/doors.json` | **refuses while the plan is unsigned** |
> | `corrections/carry.py` | `results_corrections/carry.json` | **refuses while the plan is unsigned** |
> | `corrections/byqueue.py` | `results_corrections/byqueue.json` | **refuses while the plan is unsigned** |
> | `corrections/above.py` | `results_corrections/above.json` | **refuses while the plan is unsigned** |
> | `corrections/conditions.py` | `results_corrections/conditions.json` | **refuses while the plan is unsigned** |
> | `corrections/oncall.py` | `results_corrections/oncall.json` | **refuses while the plan is unsigned** |
> | `corrections/layer.py` | `results_corrections/layer.json` | **refuses while the plan is unsigned** |
> | `corrections/shape.py` | `results_corrections/shape.json` | **refuses while the plan is unsigned** |
> | `corrections/hierarchy.py` | `results_corrections/hierarchy.json` | **refuses while the plan is unsigned** |
> | `corrections/declared.py` | `results_corrections/declared.json` | **refuses while the plan is unsigned** |
> | `corrections/citations.py` | `results_corrections/citations.json` | **refuses while the plan is unsigned** |
> | `corrections/online.py` | `results_corrections/online.json` | **refuses while the plan is unsigned** |
> | `corrections/guard.py` | `results_corrections/guard.json` | **refuses while the plan is unsigned** |
> | `corrections/billing.py` | `results_corrections/billing.json` | **refuses while the plan is unsigned** |
> | `corrections/gap.py` | `results_corrections/gap.json` | **refuses while the plan is unsigned** |
> | `corrections/decides.py` | `results_corrections/decides.json` | **refuses while the plan is unsigned** |
> | `ranked/readings.py` | `results_ranked/readings.json` | **refuses while the plan is unsigned** |
> | `ranked/conflicts.py` | `results_ranked/conflicts.json` | **refuses while the plan is unsigned** |
> | `ranked/drafts.py` | `results_ranked/drafts.json` | **refuses while the plan is unsigned** |
> | `ranked/refusals.py` | `results_ranked/refusals.json` | **refuses while the plan is unsigned** |
> | `ranked/billing.py` | `results_ranked/billing.json` | **refuses while the plan is unsigned** |
> | `ranked/twins.py` | `results_ranked/twins.json` | **refuses while the plan is unsigned** |
> | `ranked/copies.py` | `results_ranked/copies.json` | **refuses while the plan is unsigned** |
> | `ranked/asked.py` | `results_ranked/asked.json` | **refuses while the plan is unsigned** |
> | `ranked/sides.py` | `results_ranked/sides.json` | **refuses while the plan is unsigned** |
> | `ranked/losses.py` | `results_ranked/losses.json` | **refuses while the plan is unsigned** |
> | `ranked/lost.py` | `results_ranked/lost.json` | **refuses while the plan is unsigned** |
> | `ranked/together.py` | `results_ranked/together.json` | **refuses while the plan is unsigned** |
> | `edges/score.py` | `results_edges/score.json` | **refuses while the plan is unsigned** |
> | `edges/readings.py` | `results_edges/readings.json` | **refuses while the plan is unsigned** |
> | `primacy/score.py` | `results_primacy/score.json` | **refuses while the plan is unsigned** |
> | `bound/score.py` | `results_bound/score.json` | **refuses while the plan is unsigned** |
> | `students/score.py` | `results_students/score.json` | **refuses while the plan is unsigned** |
> | `students/readings.py` | `results_students/readings.json` | **refuses while the plan is unsigned** |
> | `escalations/score.py` | `results_escalations/score.json` | **refuses while the plan is unsigned** |
> | `spotcheck/score.py` | `results_spotcheck/score.json` | **refuses while the plan is unsigned** |
> | `spotcheck/readings.py` | `results_spotcheck/readings.json` | **refuses while the plan is unsigned** |
> | `unreached/score.py` | `results_unreached/score.json` | **refuses while the plan is unsigned** |
> | `unreached/keyword_half.py` | `results_unreached/keyword_half.json` | **refuses while the plan is unsigned** |
> | `why/score.py` | `results_why/score.json` | **refuses while the plan is unsigned** |
> | `rung2/compare_runs.py` | `results2/comparison.json` | only against shrinking |
> | `rung2/note_audit.py` | `results2/note_audit.json` | only against shrinking |
> | `rung2/run2.py` | `results2/llm_run2_<tag>.json` | **yes** |
> | `rung3/order_search.py` | `results3/order_search.json` | no, on purpose |
> | `rung3/budget_and_balance.py` | `results3/budget_and_balance.json` | no, on purpose |
> | `rung4/sweep.py` | `results4/sweep.json` | no, on purpose |
> | `rung3/optimizer_check.py` | `results3/optimizer_check.json` | no, on purpose |
> | `rung3/optimizer_check_wt.py` | `results3/optimizer_check_wt.json` | no, on purpose |
> | `rung3/order_search_ls.py` | `results3/order_search_ls.json` | no, on purpose |
> | `rung3/budget_and_balance_ls.py` | `results3/budget_and_balance_ls.json` | **partial runs get their own name** |
> | `rung3/budget_and_balance_ls.py --start-budget` | `results3/start_budget_check.json` | no, on purpose |
> | `rung4/sweep_ls.py` | `results4/sweep_ls.json` | **partial runs get their own name** |
> | `rung3/order_metrics_run.py` | `results3/order_metrics.json` | no, on purpose |
> | `rung3/order_metrics_corpus.py` | `results3/order_metrics_corpus.json` | no, on purpose |
> | `rung3/rank_transfer.py` | `results3/rank_transfer.json` | no, on purpose |
> | `rung3/order_metrics_touched.py` | `results3/order_metrics_touched.json` | no, on purpose |
> | `rung3/order_metrics_rules.py` | `results3/order_metrics_rules.json` | no, on purpose |
> | `rung3/territory_holders.py` | `results3/territory_holders.json` | no, on purpose |
> | `rung2/pair_benchmark.py` | `results2/pair_benchmark.json` | no, on purpose |
> | `rung2/pair_judgement.py` | `results2/pair_judgement_*.json` | **yes** — it spends, gated on the plan that governs the run |
> | `rung2/pair_judgement_baselines.py` | `results2/pair_judgement_baselines.json` | no, on purpose |
> | `rung2/pair_sample_1600.py` | `results2/pair_sample_1600.json` | no, on purpose |
> | `rung3/floor_by_pool.py` | `results3/floor_by_pool.json` | no, on purpose |
> | `rung3/queue_hierarchy_floor.py` | `results3/queue_hierarchy_floor.json` | no, on purpose |
> | `rung3/declared_order.py` | `results3/declared_order*.json` | no, on purpose |
> | `rung3/edge_direction.py` | `results3/edge_direction*.json` | no, on purpose |
> | `rung3/edge_budget.py` | `results3/edge_budget.json` | no, on purpose |
> | `rung3/edge_sides.py` | `results3/edge_sides.json` | no, on purpose |
> | `rung3/mfas_compilation.py` | `results3/mfas_compilation.json` | no, on purpose |
> | `rung3/edge_dropping.py` | `results3/edge_dropping.json` | no, on purpose |
> | `rung3/answer_asymmetry.py` | `results3/answer_asymmetry.json` | no, on purpose |
> | `rung3/filter_headroom.py` | `results3/filter_headroom.json` | no, on purpose |
> | `rung3/filter_space.py` | `results3/filter_space.json` | no, on purpose |
> | `rung3/identical_rules.py` | `results3/identical_rules.json` | no, on purpose |
> | `rung3/copy_births.py` | `results3/copy_births.json` | no, on purpose |
>
> **[NOTE 2026-08-30] Thirteen rows were added on this date and the table had
> been incomplete since 2026-08-24.** `results3/FINDINGS_AUDIT.md` records the
> under-listing of the pinned lists as F1 and says of the README table that F7
> *"resolved it, which now carries all of them"* — true when written, and false
> from the moment the pairwise thread started adding writers. The pinned lists
> in `tests/` are still F1 and still unfixed; this table is complete again, and
> the audit's F7 line now carries its own dated note.
>
> **[NOTE 2026-08-30, later the same day] F1 is closed and this table is now
> checked.** `tests/test_writer_lists.py` derives the writers from the tree and
> fails if this table and the tree disagree **in either direction**, so a row
> missing here or a module deleted from under a row breaks the suite instead of
> waiting for an audit. The pinned lists it replaced were deleted rather than
> updated: a list that has to be remembered is the defect, not its contents.

> Of everything executed in this README, only `harness/ceiling_check.py` and
> `run_experiment.py models` write nothing — plus the `--dry-run` forms:
> `sensitivity/sweep.py --dry-run` and `ilp/compare.py --dry-run`, which build
> every policy, run every gate and write no record on purpose, and the four of
> `reuse/`, which run `PLAN_REUSE.md`'s blocking checks and write nothing, and
> the three of `fidelity/`, which run `PLAN_FIDELITY.md`'s, and
> `edges/score.py --dry-run`, which runs `PLAN_EDGES.md`'s, and
> `primacy/score.py --dry-run`, which runs `PLAN_PRIMACY.md`'s, and
> `why/score.py --dry-run`, which runs `PLAN_WHY.md`'s, and
> `authorship/run.py --dry-run`, which runs `PLAN_AUTHORSHIP.md`'s, and
> `overlap/run.py --dry-run`, which runs `PLAN_OVERLAP.md`'s, and
> `blind/run.py --dry-run`, which runs `PLAN_BLIND.md`'s, and the three of
> `screen/`, which run `PLAN_SCREEN.md`'s, and `bound/score.py --dry-run`,
> which runs `PLAN_BOUND.md`'s, and the three of `ranking/`, which run
> `PLAN_RANKING.md`'s, and `students/score.py --dry-run`, which runs
> `PLAN_STUDENTS.md`'s, and `escalations/score.py --dry-run`, which runs
> `PLAN_ESCALATIONS.md`'s, and `spotcheck/score.py --dry-run`, which runs
> `PLAN_SPOTCHECK.md`'s, and `unreached/score.py --dry-run`, which runs
> `PLAN_UNREACHED.md`'s, and the four of `manual/`, which run
> `PLAN_MANUAL.md`'s, and the three of `apply/`, which run
> `PLAN_APPLY.md`'s, and the three of `queue_alone/`, which run
> `PLAN_QUEUE_ALONE.md`'s, and the three of `first_match/`, which run
> `PLAN_FIRST_MATCH.md`'s, and the three of `reasoned_rule/`, which run
> `PLAN_REASONED_RULE.md`'s, and the three of `reasoned_loop/`, which run
> `PLAN_REASONED_LOOP.md`'s, and the three of `channel/`, which run
> `PLAN_CHANNEL.md`'s, and the three of `placement/`, which run
> `PLAN_PLACEMENT.md`'s, and the three of `whole/`, which run
> `PLAN_WHOLE.md`'s, and the three of `halves/`, which run
> `PLAN_HALVES.md`'s, and the four of `corrections/`, which run
> `PLAN_CORRECTIONS.md`'s, and the four of `ranked/`, which run
> `PLAN_RANKED.md`'s, and the three of `cause/`, which run `PLAN_CAUSE.md`'s,
> and the three of `impasse/`, which run `PLAN_IMPASSE.md`'s, and the three of
> `decided/`, which run `PLAN_DECIDED.md`'s, and the three of `reported/`, which
> run `PLAN_REPORTED.md`'s, and the three of `default/`, which run
> `PLAN_DEFAULT.md`'s, and the three of `missing/`, which run
> `PLAN_MISSING.md`'s, and `questions/score.py --dry-run`, which runs
> `PLAN_QUESTIONS.md`'s, and `nested/score.py --dry-run`, which runs
> `PLAN_NESTED.md`'s, and `erring/score.py --dry-run`, which runs
> `PLAN_ERRING.md`'s, and `again/score.py --dry-run`, which runs
> `PLAN_AGAIN.md`'s, and the three of `reviewer/`, which run
> `PLAN_REVIEWER.md`'s, and the three of `family/`, which run
> `PLAN_FAMILY.md`'s, and the four of `handed/`, which run `PLAN_HANDED.md`'s,
> and `edit/score.py --dry-run`, which runs `PLAN_EDIT.md`'s, and the two of
> `model_edit/`, which run `PLAN_MODEL_EDIT.md`'s, and
> `selfcheck/score.py --dry-run`, which runs `PLAN_SELFCHECK.md`'s, and
> `drift/score.py --dry-run`, which runs `PLAN_DRIFT.md`'s, and the two of
> `model_drift/`, which run `PLAN_MODEL_DRIFT.md`'s, and the two of `grown/`,
> which run `PLAN_GROWN.md`'s, and `rewrite/ask.py --dry-run`, which runs
> `PLAN_REWRITE.md`'s, and `real_lists/score.py --dry-run`, which runs
> `PLAN_REAL_LISTS.md`'s, and `real_drift/score.py --dry-run`, which runs
> `PLAN_REAL_DRIFT.md`'s, and `real_model/run.py --dry-run`, which runs
> `PLAN_REAL_MODEL.md`'s, and `real_births/score.py --dry-run`, which runs
> `PLAN_REAL_BIRTHS.md`'s, and `real_capable/ask.py --dry-run`, which runs
> `PLAN_REAL_CAPABLE.md`'s, and `real_asking/score.py --dry-run`, which runs
> `PLAN_REAL_ASKING.md`'s.
>
> **Since August 8, 2026 the two paid commands refuse to overwrite.** The guard
> is in [`harness/record_guard.py`](harness/record_guard.py) and it distinguishes
> three levels, because only one of them needs protecting.
>
> **What is guarded: what costs money and is not deterministic.**
> `run_experiment.py llm` and `rung2/run2.py`. If the destination is occupied
> they abort **before spending a single call** — the check is at startup, not at
> the end — with a message that reads the existing file and says what would be
> lost: when it was recorded, with what model, how many cases, how many rules and
> how many calls it cost. It makes no automatic copy: silent backups pile up and
> people stop looking at them. Two ways out, both explicit:
>
> ```bash
> .venv/bin/python run_experiment.py llm --n 100 --out results/otra_tirada.json
> .venv/bin/python run_experiment.py llm --n 100 --overwrite-record
> ```
>
> The flag is not called `--force` on purpose: it names what it does, so that it
> does not get typed out of habit. And the guard is on the **destination**, not
> on the flag that chose it — `--out` onto an occupied file aborts just the same.
>
> **The `--n` collision is gone too.** Until that date `llm` wrote
> `results/llm_run.json` whatever `--n` it was given, so the smoke test and the
> full run shared a file: `llm --n 100`, the cheap step of the *Getting started*,
> destroyed the 2000-case record. The n now goes in the name —
> `llm_run_n100.json`, `llm_run_n2000.json` — which is what rung 2 already did
> (`llm_run2_n100.json`) and what the smoke record on disk already looked like
> (`llm_run_n100_smoke.json`). The seed only appears when it is not 17. A
> deliberate consequence: **`results/llm_run.json` is no longer the destination of
> any invocation**; it is the closed record of rung 1 and the input of rungs 3
> and 4, and reaching it now takes `--out` *and* the flag. Reproducing that
> figure writes `llm_run_n2000.json`, and comparing the two is a separate,
> deliberate step. `rung2/run2.py` got the same fix on its `--tag`: it now
> includes the prompt version and the seed, so the rung 2 line recommended above
> no longer writes on top of the v1 record.
>
> **What is NOT guarded, also on purpose.** The deterministic, free records:
> re-running them **is** the reproducibility check, and a guard there would get
> in the way. Nor `order_search`, `budget_and_balance` and `sweep`, whose re-run
> with a serious optimizer is planned.
>
> In rungs 1 and 2 the rest of the computation is deterministic and the content
> comes out identical — what changes is the modification date of a closed record,
> see [`results2/RECORD_NOTES.md`](results2/RECORD_NOTES.md). In rungs 3 and 4
> **the content does change**, because the tie-break fix moves the digits.
>
> **The other trap, the one that is about arguments and not about the
> destination.** `compare_runs` and `note_audit` rewrite with **whatever they are
> passed**. Invoking them with one file instead of with
> `results2/llm_run2_*.json` shrinks the record from 8 runs to 1: not a change of
> digits, data loss. Their destination never changes, so the guard above cannot
> see it; what they check is the row count, and they refuse to leave fewer rows
> than they found. Equal or more goes through untouched, which is exactly the
> free reproduction with the full glob. To shrink one on purpose, the same flag.
>
> Since August 7, 2026 there is one more detail: each JSON carries an `_env`
> block with the provenance (see *The tests and the provenance*). When you
> re-run a figure that has not changed, `git diff` shows **only** the
> `recorded_at` field moving — which is precisely the check that it still
> reproduces. The six deterministic, free records in the table already carry it:
> they were re-run that same day to earn it, with the content identical field by
> field ([`results2/RECORD_NOTES.md`](results2/RECORD_NOTES.md)). In that pass
> `comparison.json` and `note_audit.json` also adopted their new shape,
> `{"_env": …, "rows": […]}` instead of the bare list, with the same 8 rows.
>
> **For everything else the safeguard is still git**, and for everything else it
> is enough: `git status` gives away what was touched and
> `git checkout -- <file>` restores it. The records are versioned precisely for
> this. What the guard adds is the one case where git arrives too late — a record
> that cost money and cannot be produced again.

---

## The tests and the provenance

Two different nets, with different purposes.

### The test suite

```bash
python3 -m tests.parallel               # 0 API calls, no writes to results*/
python3 -m unittest discover            # the same tests, in one process
python3 -m unittest tests.test_ceilings -v      # a single module
```

The first is what the hook and CI run since 2026-12-28. It finds the tests as
`discover` does, and hands whole modules to one process per CPU, up to eight. It
fails if a process dies or if a test it found never started, the two ways in which
a split suite can lose tests in silence. `-v` prints each module's time.

It needs no venv and **does not write to `results*/`**: it calls the measurement
functions, never the scripts' `main()`, which do dump their JSON.

What it covers, and why those things:

| module | what it protects |
|---|---|
| `test_encoding_invariant.py` | the 29 DSL rules ≡ their lambdas, and first-match-wins ≡ `true_action`, over the **134,400** combinations. This is the claim that "execution failure, not representation failure" rests on |
| `test_ceilings.py` | the four ceilings to the digit, with their conflict counts and the declared edges |
| `test_default_rule_control.py` | the fifth ceiling, on both surfaces: the specificity engine with the catch-all at its true rank, plus the two invariants that say the control never changes a decision already taken and never resolves a conflict wrongly |
| `test_ceiling2_space.py` | the hybrid ceiling over the exhaustive space, level 1 alone on both surfaces, and the three premises that make the space figure a consequence rather than a coincidence |
| `test_sensitivity.py` | the sensitivity instrument: the five signed bands as named constants, the two constants of §8, the ρ grid, `A-g3`'s parity against the frozen engine, and the gate that counts signatures instead of stopping at the first. **No figure of the sweep** |
| `test_ilp.py` | the ILP instrument: the four signed bands, the 224-condition language with the 29 hidden rules inside it, `I-g3`'s no-leak property, first-match-wins on a list checkable by hand, and the gate. **No figure of the four rows** |
| `test_reuse.py` | the `PLAN_REUSE.md` instrument: §10's constants and §0's five lines, each verdict at its edge, `F` checked by hand, births and the split on a record small enough to check by hand, `U-g2` and `U-g3` on the real inputs, every writer refusing unsigned before it builds the client or writes, the full runs refusing without a smoke run that worked, every paid run refusing a management key — with OpenRouter's endpoint always replaced, so no test reaches the network — and §1's amendment: the proposer's `reasoning` setting sent on every call, retries included, and never by default. **No figure of the plan** |
| `test_fidelity.py` | the `PLAN_FIDELITY.md` instrument: §10's constants and §0's five lines, each verdict at its edge, the gate on one signature line with `PLAN_REUSE.md`'s default untouched, `F-g2` on the three Stage B records and its teeth, every birth prompt against the request rung 2's loop built when the SDK double replays the four v1 n=100 records, the draw and the sessions on the real records, Stage C's arithmetic by hand, every writer refusing unsigned before it builds the client or writes, the smoke and key checks with OpenRouter's endpoint always replaced, and Stage B end to end through the double — resuming, and stopping on an outage. **No figure of the plan** |
| `test_why.py` | the `PLAN_WHY.md` instrument: the constants, the codebook's fingerprint and the development figures pinned, each verdict at its edge, the gate counting every signature line, the codebook on hand-written sentences in Spanish, English and Chinese, the labels and the categorical edge by hand, the rows and §0's statistics by hand, the whole stage end to end on a synthetic record, `Y-g1` to `Y-g3` on the real records with a changed fingerprint, figure and sentence caught, the checks handing the codebook only development sentences, and the writer refusing unsigned before it measures or writes. **No figure of the plan** |
| `test_primacy.py` | the `PLAN_PRIMACY.md` instrument: §8's constants and §0's two lines, each verdict at its edge, the gate counting every signature line, §0's definitions by hand — the slot effect, its symmetry on one queue pair, the favoured queue and a tie —, the whole stage end to end on a synthetic record whose verdicts are worked by hand, `L-g1` to `L-g3` on the real records with a tampered deal and a tampered row caught, the dry run's checks never reaching §0's statistics, and the writer refusing unsigned before it measures or writes. **No figure of the plan** |
| `test_edges.py` | the `PLAN_EDGES.md` instrument: §8's constants and §0's three lines, each verdict at its edge, the gate counting every signature line, the counterfactual rebuild on a scripted run — the record given the declared directions, the replay without edges given none, every departure an ACTION that becomes a CONFLICT, every birth in every arm —, `W-g2` and `W-g3`'s identities on the three Stage B records, the stage's arithmetic and the post-run readings by hand, and both writers refusing unsigned before they measure, read or write. **No figure of the plan** |
| `test_authorship.py` | the `PLAN_AUTHORSHIP.md` instrument: §11's constants and §0's lines, the gate reading that plan and counting, v1e as v1 with one paragraph replaced and its texts hashing to the declared fingerprint, the order paragraph shown only on a conflict, the validator — copies, overlaps, what counts as placed, the seeded listing —, the loop on small worlds through an order answer, a copy, a repair round that places and one that does not, and a failed call, v1's line replayed on a recorded baseline run, the resume — a changed request refused, an outage stopping without keeping its failures —, the smoke check, every writer refusing unsigned, and Stage C's arithmetic by hand, each row at its line and an undefined share unadjudicable. **No figure of the plan** |
| `test_overlap.py` | the `PLAN_OVERLAP.md` instrument: §11's constants and §0's lines, the plan's text for them and the gate counting every signature line, v2e as v2 with one sentence replaced and its texts hashing to the declared fingerprint, v1e's order paragraph only on a conflict, the exempted split into `O` and `S`, the loop on small worlds — an overlap within a queue owing nothing, one across queues placed or refused, a copy, an order answer, rung 2's path with the discipline off —, rung 2's four v2 runs replayed through the loop, §0's statistics at their edges, O-b's rule for runs without room included, every writer refusing unsigned, and the smoke check. **No figure of the plan** |
| `test_blind.py` | the `PLAN_BLIND.md` instrument: §11's constants and §0's lines, the plan's text for them and the gate counting every signature line, v2b as v2e with one paragraph added and its texts hashing to the declared fingerprint, the blind screen on an impasse and v2e's on a conflict, the same-rule check, the blind path on small worlds — a draft that meets no other queue born on one call, one that does placed in a round listing exactly those rules, and a placement that changes the rule, leaves one unplaced or never comes back refused, as are a copy, a rule off its ticket and an order on an impasse —, `PLAN_OVERLAP.md`'s runs replayed through the loop with the blind draft off, §0's statistics at their edges — keyword rules apart, each older rule once, the comparators, the split, and the rules for too few units and for runs without room —, every writer refusing unsigned, and the smoke check. **No figure of the plan** |
| `test_blind_readings.py` | `blind/readings.py`, the POST-RUN reading of `K-d`: how each arm points an edge, an edge within a queue left as declared, what an arm resolves and gets right in the room on small worlds, the coin seeded and summarised, the run-by-run decomposition, the expectation's clauses at their edges, and the writer refusing unsigned. **No figure of the plan** |
| `test_blind_cycles.py` | `blind/cycles.py`, the POST-RUN reading of why run 1 closed cycles: the fork leaving the engine untouched, the side each listed rule is placed on, the ordered and inverted pairs, why an edge closes a cycle in each of the ways a birth can close one, what the base had already decided on small worlds, the slot statistic and its seeded permutation null, the slices of the log each escalation wrote, the smoke run replayed with its forks, the expectation's clauses at their edges, and the writer refusing unsigned. **No figure of the plan** |
| `test_blind_closure.py` | `blind/closure.py`, the POST-RUN reading of what the base's transitive order would decide: the ancestors a chain gives, the undefeated masks with and without the closure, a CONFLICT the closure resolves and one no chain orders, who is right on what it resolves, the coin's and the ranking's counts, the same on corpus cases, the case-by-case closure against the masks, the hidden policy still executed through the closure, the expectation's clauses at their edges, and the writer refusing unsigned. **No figure of the plan** |
| `test_blind_yielding.py` | `blind/yielding.py`, the POST-RUN reading of which edge of a cycle should yield: the log given back to the escalations that wrote it, the order each arm installs the declarations in, which edge yields under arrival and under recency, the ranking's and the oracle's groups, the coin seeded, every arm acyclic and full, what changes against arrival under rung 2's engine and through the closure, the corpus counted as it arrives, the coin's summaries and the pool, the hidden policy kept whole under every order, the expectation's clauses at their edges, the two halves of the space and the coin's draws by what they refused, added after the first and second runs, and the writer refusing unsigned. **No figure of the plan** |
| `test_screen.py` | the `PLAN_SCREEN.md` instrument: §10's constants and §0's lines, each verdict at its edge, the gate counting every signature line, the populations and the tickets counted by their attributes on the real records, every prompt against the digests `PLAN_FIDELITY.md` recorded and a changed screen moving one, `V-g1` giving back `PLAN_FIDELITY.md`'s Stage C to 1e-12 and catching a tampered record, the wrapped client sending every request unchanged and keeping each attempt's `finish_reason`, §0's rule for a run without a value and for the median by hand, every writer refusing unsigned before it builds the client or writes, the smoke and key checks with OpenRouter's endpoint always replaced, Stage B end to end through the double, and Stage C over the double's records with the held-out labels masked. **No figure of the plan** |
| `test_bound.py` | the `PLAN_BOUND.md` instrument: §8's constants, the finder's two and §0's lines, each verdict at its edge, the gate counting every signature line, the argument by hand — a two-case cycle, a ring of three, a cycle by containment and the same shape without it, copies merged, and the hybrid pool's counterexample to a subsumption edge —, `verify` refusing each way a certificate can be wrong and reaching nothing of the finder's, validity against the exact optimum, the packing stopping only when no cycle is left, the same certificate under three values of `PYTHONHASHSEED`, `H-g1` to `H-g3` on the real records with a tampered bound caught, the dry run never packing a cycle on rung 1's rules, the stage on synthetic instances worked by hand with its two refusals, and the writer refusing unsigned before it measures or writes. **No figure of the plan** |
| `test_ranking.py` | the `PLAN_RANKING.md` instrument: §10's constants with the client imported from rung 2's judge and reasoning off, the three lines read from their records and moving with them, the gate counting every signature line, the twelve presentations and a changed order moving a digest, an injected ticket, rule, queue or omission caught, validity at every edge §0 names, the instrument's arithmetic by hand, one cell of `M-g1` and all of `M-g3` on the real records with a tampered row caught, the dry run computing no rate but the published one and scoring no ranking, every writer refusing unsigned before it builds the client or writes, the smoke and key checks with OpenRouter's endpoint always replaced, Stage B end to end through the double, and Stage C over asks that state Stage C's own ranking. **No figure of the plan** |
| `test_students.py` | the `PLAN_STUDENTS.md` instrument: §3's and §10's constants and §0's lines, the gate counting every signature line, the thin label at its edge, the tree by hand — its splits and their order, growth, the plurality's tie-break, folds grouped by ticket, the pruning sequence and the choice of `k` — and its leaves as valid, disjoint, covering rules the frozen engine executes, the regression's features, gradient, optimum and choice of `λ`, the cache's distance, tie-break and protocol against the frozen file, every mask route against point-by-point prediction, the material and the rules' side on the real records with a tampered figure caught, the stage's second routes on decisions alone and its glue on a synthetic set, the dry run training nothing on the answers by its syntax tree, each verdict at its edge, the writer refusing unsigned, and the students under three values of `PYTHONHASHSEED`. **No figure of the plan** |
| `test_students_readings.py` | `students/readings.py`, the POST-RUN readings `PLAN_STUDENTS.md` left open: the derivation of the two `ONCALL_ESCALATION` leaves' points recomputed by brute force from the hidden policy, the mask of the points an order gets right against `score_order`, a mask by true queue and two predictions deciding alike, each clause of the expectation at its edge, and the writer refusing unsigned before it reads or fits. **No figure of the reading** |
| `test_escalations.py` | the `PLAN_ESCALATIONS.md` instrument: §9's constants, §1's material and §0's lines, the gate counting every signature line, the three selection rules by hand and `selections.py` naming no truth by its syntax tree, the material recomputed and the comparators read off the audit's record, the record's own draw rebuilt, the dry run handing the search no set of escalations but the 286 named by `gates.py`'s syntax tree, each verdict and thin label at its edge, and the writer refusing unsigned before it checks or writes. **No figure of the plan** |
| `test_spotcheck.py` | the `PLAN_SPOTCHECK.md` instrument: §9's constants, §1's material and each draw's make-up and §0's lines, the gate counting every signature line, the nested draws and the two arms by hand, `selections.py` naming no truth in a name or a string, and the literal check catching the subscript a name check misses, the material recomputed and the endpoints as their records hold them, the dry run handing the search no set holding decisions but the whole train half by `gates.py`'s syntax tree, each verdict and thin label at its edge, and the writer refusing unsigned before it checks or writes. **No figure of the plan** |
| `test_spotcheck_readings.py` | `spotcheck/readings.py`, the POST-RUN reading of which tickets teach `T3_ENGINEERING`: first match, the rules' right counts and the key rule by hand with its tie, the move to the front, the two routes of its second gate agreeing on arrival order, each clause of the expectation at its edge, and the writer refusing unsigned before it searches. **No figure of the reading** |
| `test_unreached.py` | the `PLAN_UNREACHED.md` instrument: §9's constants, §1's material, its table of the 25 rules and §0's lines, the gate counting every signature line, the front move, the back move and the coin by hand, reach read off matching, copies as rules written the same, `moves.py` naming no truth in a name or a string, the material, the table, the copies and the curve's reach recomputed, a rule's front move on a toy instance by first match and by masks, the dry run applying no move to a searched order but the published one by `gates.py`'s syntax tree, each verdict and thin label at its edge, a copy counted once, and the writer refusing unsigned before it checks or writes. **No figure of the plan** |
| `test_unreached_keyword_half.py` | `unreached/keyword_half.py`, the POST-RUN reading of what the keyword holds over the space: the rules it names, the material it derives and the expectation's lines, an order's split by the keyword and its copy place and who decides a region on masks by hand, the back move rule by rule summing to the move with no point a reached rule decided moving, a rule's path read as rises, the record's greedy rebuilt as a start and a toy search replayed pass by pass to where the whole search ends, the cells' top and squared deviations exactly, each clause of the expectation at its edge, and the writer refusing unsigned before it searches. **No figure of the reading** |
| `test_manual.py` | the `PLAN_MANUAL.md` instrument: §11's constants with the model and reasoning off imported from `PLAN_REUSE.md` and §0's lines as exact fractions, the gate counting every signature line, the three texts against §5's digests and the rules rebuilt from `HIDDEN_DSL` and parsed back, the catalogue and the prose with an injected leak caught, every prompt its level-0 prompt plus the manual's block and level 0 v1's to the byte, the installer deriving the hidden policy's 199 edges with a reversed list and a refused rule caught, the instrument against `PLAN_REUSE.md`'s published figures, the order of Stage B pinned and rotated, the requests through the SDK double differing from v1's only in the system message, every writer refusing unsigned before it builds a client or writes, a run out of its turn refused, Stage B end to end through the double, and Stage C's verdicts, thin labels and exact comparisons by hand. **No figure of the plan** |
| `test_manual_readings.py` | `manual/readings.py`, the POST-RUN readings of what `PLAN_MANUAL.md`'s Stage C left free: the counts it checks, the translations it names and the expectation's lines, a birth read against its ticket's rule with its crossing nested or partial on masks by hand, a level's pooled summary and the gap split by the classes' mix exactly, a birth's declarations brought back in the answer's order with a record that does not keep them refused, translated edges written into a copy of the record only where the declaration stood, a dropped declaration read against the policy, the rules each translation names and the edges it becomes, the points where two bases decide differently, each clause of the expectation at its edge, and the writer refusing unsigned before it reads a record. **No figure of the reading** |
| `test_manual_after_readings.py` | `manual/after_readings.py`, the POST-RUN reading written after `readings.json`: the names it reads by, a hidden rule cut to the half without the keyword and a birth classed there, a band at its cut, a level split by any partition when runs share rule ids, the mix split over any partition's keys giving back `manual/readings.py`'s over the classes, a condition that admits only tickets without the keyword, the class's arrivals counted by rule, outcome and rightness, and the writer refusing unsigned before it reads a record. **No figure of the reading** |
| `test_manual_notes.py` | `manual/notes.py`, the POST-RUN reading of the proposer's notes: the codebook's fingerprint written a second time, what each code matches and the anchors that keep a pattern inside its word, the cited hidden rules in order and once, the sets split by repetition, a birth narrow at its cut, the split read on the narrow rate, a code's mix exactly and the tickets' mix on its common support, a birth nested in a rule its note cites on masks, a run's rules read with their kind and the rules shown, a level's keyword reading, each clause of the expectation at its edge, and the writer refusing unsigned before it reads a record. **No figure of the reading** |
| `test_apply.py` | the `PLAN_APPLY.md` instrument: §10's constants with the client imported from `PLAN_MANUAL.md` and §0's lines as exact fractions, the gate counting every signature line, the population rebuilt from the twelve loop records with §0's counts and every screen the row's, the ticket names and what each ask serves, nothing in the design carrying a label, the screen arm the escalation's own prompt and the ticket arm case 0's at every level and `PLAN_SCREEN.md`'s at level 0, the digests' teeth, the requests through the SDK double at every level and in both arms, every writer refusing unsigned before it builds a client or writes, a pass refused before its smoke run, Stage B end to end through the double with a resumed session and an outage, no label in what the proposer path reads, and Stage C's terms, clustered error, thin labels and exact lines by hand. **No figure of the plan** |
| `test_apply_providers.py` | `apply/providers.py`, the POST-RUN reading of each `PLAN_APPLY.md` row within one provider's answers: the names it reads by, the provider of an answer as its last attempt's, an arm cut to one provider's answers as `hits` reads it, each row's cut on units built by hand with `X-d`'s selector kept and `X-a` needing the loop's answer, reading B's filter, a cut cell through `adjudicate` with two answers and one read twice reaching alike, the asks two answers at a time, each clause of the expectation at its edge, and the writer refusing unsigned before it reads a record. **No figure of the reading** |
| `test_queue_alone.py` | the `PLAN_QUEUE_ALONE.md` instrument: §10's constants with the client imported from `PLAN_MANUAL.md`, §2.3's pin and §0's lines as exact fractions, the gate counting every signature line, the design built on `PLAN_APPLY.md`'s ticket prompts with the rule arm's ids and digests that plan's and what each prompt serves, §5.1's texts verbatim with v1's block cut from v1 and the sentences and line that part the arms, the requests through the SDK double in every arm with the pin added and nothing else changed, every writer refusing unsigned before it builds a client or writes, a pass refused before its smoke run, Stage B end to end through the double with an answer from another provider invalid, a resumed session, an outage and the smoke check's pin, the 29 rules read from text and §5.6's classes on tickets built by hand, and Stage C's terms, anchor, unadjudicable rows, thin labels and exact lines by hand. **No figure of the plan** |
| `test_queue_alone_orders.py` | `queue_alone/orders.py`, the POST-RUN reading of where the order errors go: the names it reads by and the catch-all as the list's last rule, one answer read against a ticket's matching rules built by hand with the rule it follows, its rank, the runner-up, the catch-all and the most specific rule, an arm's classes, ranks, shares and top three, the specificity reading where the most-conditions rule differs, each clause of the expectation at its edge, and the writer refusing unsigned before it reads a record. **No figure of the reading** |
| `test_first_match.py` | the `PLAN_FIRST_MATCH.md` instrument: §10's constants with the client and the pin imported from `PLAN_QUEUE_ALONE.md`, each arm's reasoning setting and budget, and §0's lines as exact fractions, the gate counting every signature line, the design built on `PLAN_QUEUE_ALONE.md`'s level-3 plain prompts with the plain arm's ids and digests that plan's and the reasoning arm's texts the plain arm's, §5.1's line verbatim and the only thing that parts the naming arm from the plain one, the named rule read from an answer's field, the requests through the SDK double in every arm with the pin and the reasoning setting, a failed call retried with the same messages after a wait and a failed parse with v1's message, every writer refusing unsigned before it builds a client or writes, a pass refused before its smoke run, Stage B end to end through the double with the reasoning and the keys' order kept, an answer from another provider invalid, a resumed session, an outage and the smoke check's reasoning, pin and named rules, and Stage C's terms, the named rules' classes, the anchor, every reason a row has no value, thin labels and exact lines by hand. **No figure of the plan** |
| `test_reasoned_rule.py` | the `PLAN_REASONED_RULE.md` instrument: §10's constants with the client, the pin, both reasoning settings and both budgets imported from `PLAN_FIRST_MATCH.md`, each arm's settings, and §0's lines as exact fractions, the gate counting every signature line, the design built on `PLAN_QUEUE_ALONE.md`'s level-3 rule and plain prompts with their ids and digests that plan's and `PLAN_FIRST_MATCH.md`'s and each reasoning arm's texts its quiet arm's, the requests through the SDK double in every arm with the pin and the reasoning setting, the rule arm's request `PLAN_QUEUE_ALONE.md`'s rule arm's and the plain and reasoning arms' `PLAN_FIRST_MATCH.md`'s, the asker that plan's with a failed call retried with the same messages after a wait and a failed parse with v1's message, every writer refusing unsigned before it builds a client or writes, a pass refused before its smoke run, Stage B end to end through the double with the rule, the reasoning and the keys' order kept, an answer from another provider invalid, a resumed session, an outage and the smoke check's reasoning and pin, the rules written read against a list built by hand over the space with the share always beside the points, and Stage C's terms, `RR-d` held below its line and its condition for having no value, the anchor, every reason a row has no value, thin labels and exact lines by hand. **No figure of the plan** |
| `test_reasoned_loop.py` | the `PLAN_REASONED_LOOP.md` instrument: §11's constants with the client, the pin, the reasoning setting and the budget imported from `PLAN_FIRST_MATCH.md`, §0's lines as exact fractions and its declared figures, the schedule from the seed, the gate counting every signature line, v1b's texts their sources' and the two calls' messages with the draft as the assistant's turn, the requests through the SDK double with the pin and the reasoning setting, the asker that plan's with a failed call retried with the same messages after a wait and a failed parse with v1's message, a call refused for the rate waited out and, through every wait, an outage that stops the run unrecorded (§5.5's amendment), the escalation on engines built by hand: a rule born without a placement, the placement round over `O` in v2b's order, a changed rule, an unplaced one, a citation of the manual's numbers, an order answer, a rule that does not match and a copy born, both triggers and the cap on corpora built by hand, the resumable proposer keeping each answer's keys, reasoning, retries and provider through a resume and nothing of a call refused for the rate, an answer or a failure served from the partial file keeping the seconds the file kept for it and not the replay's (§5.5's second amendment), every writer refusing unsigned before it builds a client or writes, a run refused before Stage A, the smoke run and its turn, the smoke check's pin, reasoning and placement over the attempts that reached the model, and Stage C's terms on runs built by hand: the pace without the calls refused for the rate and without the calls whose record keeps the replay's time, the exact direction beside `blind.rows`', medians of two and three runs, thin labels and every reason a row has no value. **No figure of the plan** |
| `test_reasoned_loop_decided.py` | `reasoned_loop/decided.py`, the POST-RUN reading of what each placed edge decides: the masks the base is read by against the fill's count, one edge reversed by masks against the engine's reinstall, a reversal that would close a cycle, an edge whose pair and point verdicts agree, one where a third rule governs the region its pair verdict is read on and the two part, one that decides nothing, the room's right points no single reversal changes, the readings on rows built by hand, the expectation's clauses at their edges, what was added after the first run: the points a reversal leaves without a rule and the engine's alternative, on a cycle worked by hand, the record on disk coming back, and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_reasoned_loop_unplaced.py` | `reasoned_loop/unplaced.py`, the POST-RUN reading of where the unplaced answers come from: the codebook's fingerprint written a second time, the reasoning split into sentences in its three languages, a rule's text with the sentence after it, what each code matches and the anchors that keep a pattern inside its word, a negation near a term and a question, the relation to the draft on masks and each cause, a placement round read from a record built by hand with its three gates and their teeth, the readings on rows built by hand split by repetition, the expectation's clauses at their edges, what was added after the first run: each unplaced escalation's signature and the record on disk coming back, and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_reasoned_loop_governed.py` | `reasoned_loop/governed.py`, the POST-RUN reading of why the error arm's edges sit on regions third rules govern: a ticket's point of the space, a pair's shared region split into what was governed at listing, by the draft's own answer, later and never, on a base worked by hand, a later point given to the birth that completed it with a repair told from another error and from an impasse, governance that never goes back, the replay's final graph the engine's, an error birth whose deciding rule is not in the base, the readings on rows built by hand, the expectation's clauses at their edges, and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_channel.py` | the `PLAN_CHANNEL.md` instrument: §11's constants with the client, the pin, the reasoning setting, the budget and the protocol imported from `PLAN_REASONED_LOOP.md`, the seeds, §0's lines as exact fractions on their own sides and `DECLARED` against §0's text, the schedule from the seed, the gate counting every signature line, the draws rebuilt from their seed strings, one per case from 0 to 1, no two streams alike, nested across coverages and the same under any `PYTHONHASHSEED`, `reportable` compared exactly, the trigger on its own, the loop on corpora built by hand: coverage 1 that plan's error arm and coverage 0 its impasse arm record for record, at 1/2 a wrong decision escalating by its draw and one not reported standing and firing, the cap, a channel it cannot read refused, the trigger the only reader of the label that decides anything: labels and draws that leave the causes unchanged leave the proposer's calls, its messages and the base unchanged, nothing the trigger reads handed to the proposer, and every comparison with the label on the proposer's path listed, the resume keeping each call's own seconds and refusing a partial file written under other draws, every writer refusing unsigned before it builds a client or writes, a run refused before Stage A, the smoke run and its turn, a Stage A record under other draws refused, the smoke check with the trigger's record, the replay double, the record comparison and a closed verdict's projection on records built by hand, and Stage C's terms: exact lines on both sides, medians of two and three runs, thin labels, every reason a row has no value, the calls without the attempts refused for the rate, and the channel's reports by queue, rule and time. **No figure of the plan** |
| `test_channel_lost.py` | `channel/lost.py`, the POST-RUN reading of why c r1 lost `SECURITY_INCIDENT`, on a base worked by hand: every way a point of the queue is lost, each on a ticket chosen for it — an impasse, a conflict contested or not, unwritten, outranked by an edge or by containment — the ways partitioning the queue's points, an edge between two rules of the queue not counted against it, the winners and the queue's rules with their births, the replay's final base the rebuild's and its curve ending at the base, the escalations' verdicts and gate 4, the expectation's clauses at their edges, the writer refusing unsigned before it reads or writes, and, added after the first run, an unplaced answer's left-out rules by their relation to the draft. **No figure of the reading** |
| `test_channel_oncall.py` | `channel/oncall.py`, the POST-RUN reading of why c r2 recalled less `ONCALL_ESCALATION` than its draws allow, over `channel/lost.py`'s reading: the queue's points split by `H04`'s region and `H05`'s, gate 5 on a split that overlaps or misses a point, each way's points in each part, the rules of the queue holding a part whole, the expectation's clauses at their edges, the writer refusing unsigned before it reads or writes, and, added after the first run, a contested pair with the refused edge between its rules. **No figure of the reading** |
| `test_placement.py` | the `PLAN_PLACEMENT.md` instrument: §11's constants with the client imported from `PLAN_REASONED_LOOP.md` and this plan's pin, the seeds the next two primes after 97, §0's lines as exact fractions, `DECLARED` against §0's text, the schedule, and the gate counting every signature line; v1c's list on bases built by hand, a rule inside the draft and one containing it left out, an equal one kept, a wholly governed one left out, a partly governed one kept, and an empty list sending no call; v1c with both exclusions off giving v1b's record and the loop under v1b `PLAN_CHANNEL.md`'s, on a corpus built by hand; labels and draws that leave the causes unchanged leaving every list, call and base unchanged, nothing the trigger reads handed to the proposer and every comparison with the label listed; the resume with each call's own seconds and the hour it was kept, and a partial file under another protocol or other draws refused; nothing built, asked or written unsigned, the dry runs building no client, and a run refusing before the key without what comes before it; the smoke check with a rule left out; the bridge's tickets and order from their seed strings, under any hash seed; the request `PLAN_REASONED_LOOP.md`'s but for the pin, through the SDK double; Stage C's exact lines, medians, thin labels on medians and on `PL-c`'s count, every reason a row has no value, and `refused(r)`; and an omitted edge deciding nothing on engines built by hand. **No figure of the plan** |
| `test_placement_oncall.py` | `placement/oncall.py`, the POST-RUN reading of why the runs under run 3's draws lost `ONCALL_ESCALATION`, over `channel/oncall.py`'s reading: this plan's Stage C handed to that reader under the key it reads, each draft set against its ticket's part on a record built by hand — one that holds its part, a narrower one, one with no condition, and a ticket of another queue left out — gate 6 on an escalation whose governing rule holds no part, the expectation's clauses at their edges and on either run of the pair, a reading without value, the writer refusing unsigned before it reads or writes, and, added after the first run, the listed rules a ticket matches in order and which of them contain the governing rule's region, the first a cut by would change, a draft cut by it past a containing match and one not cut, the notes with their anchored identifiers, a record read whole, and gate 7. **No figure of the reading** |
| `test_placement_provider.py` | `placement/provider.py`, the POST-RUN reading of whether the cut of the rarest queue's drafts is the provider's, on the bridge, on records built by hand: an answer read as a run's draft — one that holds its part, a cut by the first match a cut changes, one with no condition — with its note's identifiers, gate 1 on a ticket asked twice, not asked of a provider, asked past the first call or not at all, gate 2 on a ticket governed outside the queue or lying first in another rule's region, each ticket's row with both answers, the runs' drafts as `oncall.json` keeps them, gate 3 on points that differ, the drafts counted by ticket, the expectation's clauses at their edges and a reading without value, and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_placement_cost.py` | `placement/cost.py`, the POST-RUN reading of what the cuts cost, on a list, a base and records built by hand: the listed rules' governed regions partitioning the space and gate 2 on a split that misses a point, the points a base decides right with a conflict left out, a draft classed as a birth is, born or not, and one naming no rule, each class a governing rule falls in and their precedence, a run read whole with each rule's lost points, gate 1 against Stage C's fraction and gate 3, the totals by class and the lost points by queue, the expectation's clauses at their edges with the rarest queue left out of the first, a reading without value, and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_placement_births.py` | `placement/births.py`, the POST-RUN reading of whether the cut is why the loop's births are narrow, on a list and births built by hand: each class a birth falls in — the wrong queue, whole, cut by one listed rule with the first match a cut changes and the cutting rule's queue, cut by two, and other — gate 1 on a row naming another governing rule, gate 2 on counts that differ from Stage C's, gate 3, the counts, the expectation's clauses at their edges and arm by arm, a reading without value, and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_whole.py` | the `PLAN_WHOLE.md` instrument: §11's constants with the client and the pin imported from `PLAN_PLACEMENT.md`, the seed the next prime after 103 and no closed thread's, §0's lines as exact fractions on their own sides, `DECLARED` against §0's text, the schedule, and the gate counting every signature line; v1d's paragraph by digest, opening with v2b's first sentence, naming no queue and no rule, and quoted in the plan; v1d's messages v1c's with that one paragraph replaced, on the first call and on the placement call, v2b's text giving v1c's messages back, and a first message that is not v1c's refused; the texts' digests and fingerprints of both arms; v1d's proposer sending v1d's messages through the resumable proposer and v1c's class sending v1c's, a loop on a corpus built by hand giving the same record under both and messages one paragraph apart; the resume with each call's own seconds, and a partial file under the other arm or other draws refused; nothing built, asked or written unsigned, the dry runs building no client, a run refusing before the key without what comes before it, and the turn; the smoke check with v1d's paragraph; the request `PLAN_PLACEMENT.md`'s for both arms, through the SDK double; `whole(r)` on drafts built by hand, with the drafts' breadth; and Stage C's exact lines on every side, medians, `WR-f`'s pairs read by repetition, thin labels and every reason a row has no value. **No figure of the plan** |
| `test_corrections.py` | the `PLAN_CORRECTIONS.md` instrument: the constants with the client and the pin imported from `PLAN_PLACEMENT.md`, level 1, the seed the next prime after 107, §0's lines as exact fractions on their own sides, the schedule, the checkpoints, and the gate counting every signature line without pinning whether the plan is signed; the report by digest, naming one queue and no rule, quoted in the plan; the messages, v1c's with level 3's system prompt and no report, one report apart with it, and one system prompt apart at level 1; **the label's route**, on a corpus built by hand: arm l's proposer handed the reported case's own label at its two calls and nowhere else, arm n's none, and the same record under both; the at-once asks, `PLAN_MANUAL.md`'s level-1 compile messages with no label, the labels read off an L record and refused when they are not its reported errors', the design, the re-asks and the validity flag on an empty object; the learners' plumbing; Stage C's exact lines, medians, thin labels and every reason a row has no value; and nothing built, asked or written unsigned. **No figure of the plan** |
| `test_cause.py` | the `PLAN_CAUSE.md` instrument: the constants and the lines as drafted, and the four texts as §2.1 chose them, `e` and `v` byte for byte `PLAN_HALVES.md`'s; the gate counting every signature line, and every writer refusing unsigned before it builds, asks or writes; the design rebuilt from its seeds; the request as the SDK double receives it; Stage B keeping every attempt, the provider and the reasoning, never a label, its validity flag §0's, and its resume with each answer's own seconds; and Stage C's statistics, errors, *thin* and no-value rules on rows built by hand |
| `test_decided.py` | the `PLAN_DECIDED.md` instrument: the constants and the lines as drafted, the 110 frozen errors with their digest, rebuilt from the 30 loop records and naming no ticket's own queue, and the four texts as §2.1 drafts them, `v` and `r` byte for byte `PLAN_CAUSE.md`'s and `q` and `d` at two tickets; the gate counting every signature line, and every writer refusing unsigned before it builds, asks or writes; the design rebuilt from its seeds; the request as the SDK double receives it; Stage B keeping every attempt, the provider and the reasoning, never a label, its validity flag §0's, and its resume with each answer's own seconds; and Stage C's `Q`, `W` and `A`, errors, *thin* and no-value rules on rows built by hand, with its word for no value read by the prose test |
| `test_reported.py` | the `PLAN_REPORTED.md` instrument: §11's constants with the client and the pin imported from `PLAN_PLACEMENT.md`, the seed the next prime after 149 and no closed thread's, §0's lines as exact fractions on their own sides, `DECLARED` against §0's text, the schedule, and the gate counting every signature line; the notice's template by its parts' digests, `PLAN_DECIDED.md`'s arm `d` at its frozen errors, naming no queue and no rule but its two slots, and quoted in the plan; the decision read off the engine at a reported error and nowhere else, the rule written with no side; v1r's messages v1c's with that one paragraph replaced at a reported error, on the first call and on the placement call, and v1c's at an impasse and a conflict; **the one bit's route**, the decision handed from the cause and the engine alone and cleared after every escalation; each arm's proposer sending its own messages, and a loop on a corpus built by hand giving the same record under both with the notice at its reported errors alone; the resume with each call's own seconds and `notice_at` rebuilt, and a partial file under the other arm or other draws refused; nothing built, asked or written unsigned, the dry runs building no client, a run refusing before the key without what comes before it, and the turn; the smoke check with the notice at the reported errors alone; the request `PLAN_PLACEMENT.md`'s for both arms, through the SDK double; `whole_X`, `win_E` and `A_O` on drafts and births built by hand; and Stage C's exact lines on every side, medians, `RP-e`'s pooled share, thin labels and every reason a row has no value, with its word for no value read by the prose test. **No figure of the plan** |
| `test_default.py` | the `PLAN_DEFAULT.md` instrument: the constants and the lines as drafted, `T_D` frozen and the seed the prime after 151; the four texts as §2.1 drafts them, `i` and `e` byte for byte `PLAN_CAUSE.md`'s, `n` `i`'s paragraph and the notice's sentence, and `s` `i`'s paragraph under the loop's system prompt with its sentence once after its anchor; the gate counting every signature line, and every writer refusing unsigned before it builds, asks or writes; the design rebuilt from its seeds, with the defaults' session at `T_D` and the smoke run outside it; the request as the SDK double receives it, `s`'s system prompt included; Stage B keeping every attempt, the provider and the reasoning, never a label, its validity flag §0's, its console printing counts and no queue, and its resume with each answer's own seconds; and Stage C's `A` and `W`, the midpoint contrasts, `DF-f`'s minimum, errors, *thin* by session, by default and by ticket, and the no-value rules on rows built by hand, with its word for no value read by the prose test. **No figure of the plan** |
| `test_cause_review.py` | `cause/review.py`, the POST-RUN reading of which queue the review notice names, and why: the code's window, matched where the governing rule or its queue comes before a word of the mark and refused after it, too far before it or inside a longer word; the places of a named queue in a ticket's list, and the support ladder; answers on tickets 1998 and 102, the runner-up's queue drafted nested in the governing rule and in the runner-up, a later queue, the governing one, and the tier above where only the catch-all matches; a session's reading keeping every valid answer of its arms; the development counts recomputed on pass 1, which gate 4 reads; the four gates, each failing on its own; the expectation's clauses at their edges and clauses without value; the record's fractions, `_env` and what it keeps of each arm; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_cause_general.py` | `cause/general.py`, the POST-RUN reading of why the impasse notice cuts at `T1_GENERAL`'s tickets: the codebook's anchored patterns, `ABSENT` matched on the governing rule in either order within one sentence and refused on another rule, across a sentence, too far or inside a longer word, and `GAP` matched in its two languages and refused inside a longer word; answers on ticket 1, drafted as the ticket's own combination and as the catch-all whole, and on ticket 566, of another rule; a session's reading keeping only valid answers of the right queue of its three arms; the development counts recomputed on pass 1, which gate 4 reads; the four gates, each failing on its own; the expectation's clauses at their edges and clauses without value; the record's fractions and `_env`; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_cause_narrow.py` | `cause/narrow.py`, the POST-RUN reading of why the model narrows a missing default: a sentence's bounds; `INSIDE` matched where a draft is placed inside the governing rule, in both orders and both languages, and refused on another rule, across a sentence, inside a longer identifier or where the governing rule holds the ticket and not the draft; `CONTAINER` matched where the other rules lie inside the draft or the draft yields to them, and refused where the draft is the more specific rule or yields to one rule by name; what the regions of `H08`, `H18` and `H29` hold of the rules of another queue, and the groups' bounds; answers on ticket 1, drafted as the ticket's own combination and as the catch-all whole, and on ticket 566, of a rule of the few; a session's reading keeping only valid answers of the right queue of its three arms; the development counts recomputed on pass 1 over the answers `cause/general.py` read there, which gate 4 reads; the five gates, each failing on its own; the expectation's clauses at their edges and clauses without value; the record's fractions and `_env`; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_impasse.py` | the `PLAN_IMPASSE.md` instrument: §11's constants with the client and the pin imported from `PLAN_PLACEMENT.md`, the seed the next prime after 113 and no closed thread's, `DEFAULTS`, §0's lines as exact fractions on their own sides, `DECLARED` against §0's text, the schedule, and the gate counting every signature line; the notice's paragraph by digest, `PLAN_CAUSE.md`'s arm `i`'s byte for byte, naming no queue and no rule, and quoted in the plan; v1n's messages v1c's at no impasse and v1c's with that one paragraph replaced at an impasse, on the first call and on the placement call, and a first message that is not v1c's refused; the texts' digests and fingerprints of both arms; the flag set from the cause alone, false at a conflict and at an error, and cleared after every escalation; each arm's class sending its own messages, and a loop on a corpus built by hand giving the same record under both, with the notice at its impasses alone; the resume with each call's own seconds, and a partial file under the other arm or other draws refused; nothing built, asked or written unsigned, the dry runs building no client, a run refusing before the key without what comes before it, and the turn; the smoke check with the notice at the impasses alone; the request `PLAN_PLACEMENT.md`'s for both arms, through the SDK double; `whole_I`, `whole_D`, `born_W` and `impasses` on drafts built by hand; and Stage C's exact lines on every side, medians, `IM-b`'s pooled share and its thin, every reason a row has no value, and the word for a row of no value the prose test reads. **No figure of the plan** |
| `test_impasse_lost.py` | `impasse/lost.py`, the POST-RUN reading of what two of v1n's bases lost: the edges a base installed with the birth whose `ok` put each in the declared graph, a redundant `ok` left out; a contested pair no edge names, the later rule's round leaving the earlier out with its reason, listing it or never meeting it; the first call's messages rebuilt, v1n's at an impasse apart from v1c's by the notice alone and the arms' the same at a reported error and at a conflict; a rule of the queue classed by its birth against the other run in each of five classes, and the gap's points by class, a point two classes share counted mixed; W1 to W4 and Q1 to Q4 at their edges and clauses without value; the six gates, each failing on its own; added after the first run, what stood at a ticket as it arrived, before and after a rule nested in the others was born, each beaten rule with what beat it and the birth that installed an edge, and the seventh gate refusing an arrival whose replay is not the row's outcome; the record's private keys dropped; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_impasse_notice.py` | `impasse/notice.py`, the POST-RUN reading of the notice's first calls, prompt by prompt: a first call carrying `i` at a v1n impasse and `v` everywhere else; the asks' messages the loop's on real tickets and a first call that is not refused; one request kept by every session and run, and a request that differs or lacks a key refused; an answer's kind, and the five codes on texts and drafts built by hand; the asks' share at the loop's tickets weighing each draw by its prompt's share, a draw never asked left out of both sides; the prompts drawn twice or more and how many drew one kind every time; C1 to C4 and D1 to D4 at their edges and clauses without value; the five gates, each failing on its own; added after the first run, an `ABSENT` span's words of absence, of a condition or of the base, the reported errors ticket by ticket and run by run, and the spans by arm and cause; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_impasse_draws.py` | `impasse/draws.py`, the POST-RUN reading of how wide one prompt's draw is, over every record that sent it: an answer left out when it failed, is not an object or another provider served it, and when it was kept after a retry for a failed parse, while an answer kept after a retry for a failed call is a draw; a loop draw's text, T1 under v1d, the notice's where v1n sent it and v2b's paragraph everywhere else; a draw's kind, queue and rule; the share of a list's pairs alike, and the width's p as the mean of the prompts' shares, its agreement, chance and kappa at one kind every time and at a draw that never repeats, with prompts of fewer than two right-queue draws and draws without a kind left out; the agreement on the queue and on the rule; the drift read on the asks alone; the early window's loops beside `PLAN_HALVES.md`'s asks, weighed as D4 weighs; case 44's draws, and what its share does to medians of three; E1 to E5 at their edges and clauses without value; the gates' parts on records built by hand, and the five gates each failing on its own; added after the first run, the counts behind the tables, by plan, source and text, by prompt, never whole, always whole or both, by window, a move of 2/5 counted at its edge, and E1's and E2's counts; the dry run writing nothing; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_reported_gain.py` | `reported/gain.py`, the POST-RUN reading of whether the gain in the function is the notice's or the draws': a loop's first call's text, v2b's paragraph under v1b and v1c and under v1n and v1r away from their notices, none under v1d or at v1n's impasses, and the notice where v1r's `notice_at` names a decision; the prompts rebuilt in their order, v1r's first call at a reported error one paragraph from v1c's, the asks' `v` the loop's bytes and `PLAN_DECIDED.md`'s arm `d` the notice filled with its frozen error; a birth classed against the other run in each of its four classes, another queue drawn; a gap's points by their parting births, holders of the true queue in the winning run and takers of other queues in the losing run, a birth drawn alike parting nothing, and each class alone, downstream, mixed and among; what met a birth of one run alone in the other run; a pool's share whole and a run's mean with an empty pool left out; G1 to G5 at their edges and clauses without value; the gates' parts on records built by hand, each failing on its own, and refusing empty sets; the true queues partitioning the space; the record's private keys dropped; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_reported_nest.py` | `reported/nest.py`, the POST-RUN reading of why the loop's first call nests in a crossing rule: a rule that decided against a governing rule's part, holding every point of it, cutting it or missing it, and the parts as the listed rules less the earlier; the rows read, of the right queue at a rule that crosses the region; a population's tally, its two strata, and its whole share weighed by another's mix, with no value where a stratum it weighs is empty; v2b's paragraph's pools, a row whose pool holds no right-queue draw left out of both its own share and the mean; the tickets the loop and the asks both read, and the loop's first calls that sent an ask's bytes; `PLAN_DECIDED.md`'s names for a relation and this reading's, both ways; N1 to N5 at their edges and clauses without value; the gates' parts on rows built by hand, each failing on its own, and every fact owned by one gate; that the record is POST-RUN; the writer refusing unsigned before it reads or writes; and, added after the first run, a loop's own draw left out of its prompt's pool, the same prompts' other draws, whole and nesting in the rule the prompt names, the notice's other draws at a ticket, and how much of the part a rule covers, in bands at their edges. **No figure of the reading** |
| `test_default_day.py` | `default/day.py`, the POST-RUN reading of whether the impasse notice moved between periods by the draw or by the day: a loop draw's text, the notice's where v1n sent it, none where v1r named a decision or under v1d, and v2b's paragraph everywhere else; a draw's class with an operator the DSL refuses classed *no rule*, an invalid answer left out and one kept after a retry for a failed parse classed, whether it names the governing rule's queue, and the reasoning tokens of the attempt kept; the three labels; a test's sides over the prompts with a labelled draw on each, by window, plan, source and session; the move, each prompt weighed alike; the null, a prompt of one label dealt nothing, every deal as far when none can be nearer, the share of deals as far near its exact probability, the same count from the same seed and name, and no value over nothing; Y1 to Y6 at their edges and a test over nothing failing; the windows and each plan's; the gates' parts on records built by hand, and the seven gates each failing on its own; the dry run writing nothing; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_default_catchall.py` | `default/catchall.py`, the POST-RUN reading of why the catch-all resists the notice's sentence: the first matches in the list's order on regions built by hand, a default's part, own part and what each rule above it decides, the three defaults' parts over the space, and a partition failing when the truth disagrees; a draft's class with an operator the DSL refuses classed *no rule* before the classifier is called, its reach, the rules of another queue it crosses and its conditions in one order; the reach of drafts written by hand at a ticket of `H29`, and which leave out what `H28` decides; the tally with the own answers counted or not, and the contrast; C1 to C5 at their edges and a clause over nothing failing; the gates' parts on records built by hand, and the five gates each failing on its own; the dry run writing nothing; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_missing.py` | the `PLAN_MISSING.md` instrument: §11's constants with the client and the pin imported from `PLAN_IMPASSE.md`, the seed the next prime after 157 and no closed thread's, `DEFAULTS`, `CROSSING` and the catch-all the text's, §0's lines and minima as exact fractions on their own sides, `DECLARED` against each of §0's nine figures in its text, the schedule under any hash seed, and the gate counting every signature line; the sentence by digest, `PLAN_DEFAULT.md`'s arm `n`'s paragraph byte for byte, naming no queue and no rule, and quoted in the plan; v1m's messages v1c's at no impasse and v1n's with the sentence after the notice at an impasse, on the first call and on the placement call, v1n's with the sentence held off, `apart_by_the_sentence` failing on every other difference, and a first message that is not v1c's refused; the texts' digests and fingerprints of both arms; the flag set from the cause alone and cleared; each arm's class sending its own messages, and a loop on a corpus built by hand leaving v1n's record under v1m, with the sentence at its impasses alone; the proposer's path naming no policy and comparing nothing with a label; the resume with each call's own seconds, an answer served only under the request it was paid for, and a partial file under the other arm or other draws refused; nothing built, asked or written unsigned, the dry runs building no client, a run refusing before the key without what comes before it, and the turn; the smoke check with the sentence at the impasses alone, failing on each fault; the request `PLAN_PLACEMENT.md`'s for both arms, through the SDK double; `whole_X`, `whole_29`, `born_D`, `whole_I` and `impasses` on drafts built by hand, a draft the DSL refuses and an empty object classed *no rule*; and Stage C's exact lines on every side, medians, pooled shares and the arms that thin each, a run that empties a denominator passed over, thin both ways, every reason a row has no value, and the word for a row of no value the prose test reads. **No figure of the plan** |
| `test_missing_gain.py` | `missing/gain.py`, the POST-RUN reading of whether the gain in the function is the rule over the space's or the draws': a loop's first call's text, v2b's paragraph under v1b and v1c and under v1n, v1m and v1r away from their notices, the impasse notice at v1n's impasses and the notice with the sentence at v1m's, and none under v1d or at v1r's notices; the prompts rebuilt in their order, `i` v1n's first call at an impasse, `n` one sentence from it, `v` the loop's bytes, and the asks' `i` and `n` those texts' bytes; a draft the DSL refuses and an empty one classed *no rule*; a birth classed against the other run in each of its five classes, and drawn alike where the other run's draft of its queue holds every point it stands on; a birth's roots, the rule over the space, drawn, the sentence, a step to what decided its ticket in the other run, a step to what matched it where no impasse was met, a round that left the other run's draft unplaced, downstream and unresolved, and a trace naming each step; the replay of a run's births and edges keeping every rule undefeated on a case when it arrived; a gap's parting births by the way the losing run loses each point, takers only where a rule of the true queue matches and everywhere, and the points among each root, alone, mixed and with none; a pool's share whole over its right-queue draws and a run's mean with an empty pool left out; P1 to P5 at their edges and clauses without value; the gates' parts on records built by hand, each failing on its own, and refusing empty sets; the true queues partitioning the space; the record's private keys dropped; the writer refusing unsigned before it reads or writes; and the part added after the first run, a round that left the other run's draft unplaced leading downstream when rounds are not followed, the rounds a chain meets gathered, a round's listed rules, those its answer placed and left without a side and those the ticket matches, both rounds at each ticket a chain met, and a side recounted with the round downstream. **No figure of the reading** |
| `test_missing_rounds.py` | `missing/rounds.py`, the POST-RUN reading of how often a v1c round's answer sets the listed rules the ticket matches apart from the rest: an unplaced answer's class in each of its four classes, the ticket's rules alone and the others alone only where both kinds are listed; the kinds a list holds, the bands of its length at their edges, a placed rule's side, and what a citation outside the list is; a round read off an escalation, the ticket's rules and the others in the list's order, the rules placed and left, their sides, the citations outside the list, the rule that decided at a reported error, an answer that placed every rule without a class, and no answer where the call never came back, where the answer changed the rule, or where no round was sent; the tallies, the rule shares, the shares at reported errors by the kinds listed, the sides of the answers that set apart, the citations outside the list by class, and the rule that decided, on rounds built by hand; Q1 to Q5 at their edges and clauses over nothing failing; the gates' parts on records built by hand, each failing on its own, and refusing empty sets; the 27 runs scheduled, three of `PLAN_PLACEMENT.md`'s v1c and six of each other plan, and no v1b run; the record's path, that it is POST-RUN, and the writer refusing unsigned before it reads or writes; and the part added after the first run, a run's first rule, the earliest born and the lowest identifier among those, the identifiers of the manual an answer cited with their sides, once an answer, the first rules grouped by queue, conditions and birth, the rounds that listed the first rule, the answers that left it without a side and those of them that cited an identifier, by class, cause, plan and length, with their runs and latest ticket, and every identifier the unplaced answers cited. **No figure of the reading** |
| `test_questions.py` | the `PLAN_QUESTIONS.md` instrument: §9's constants, §0's lines as exact fractions and as §0 prints them, each line the reference it names, and §1's material; the gate counting every signature line, a blank one beside a signed one failing it; the scores' bit-sliced arithmetic against a plain count, a first weight with low zero bits included; the chosen arm on boards built by hand: ties to the earliest ticket and then to `ACTIONS`' order, a label and a yes or no valuing a cell apart, the committee that widens when the top set agrees, the stop, and the closure of a cell after a label no ranking decides or a *no* about every queue some ranking decides, with a label some ranking decides leaving it open; the same answers asking the same questions; the draws seeded, every queue of a cell paired, nested and skipping a pair after a *yes*; the replay of what may be asked catching each rule; `select.py` naming no truth and importing only what it is handed, and the check catching a subscript; `gates.py` answering every arm through a stand-in and reading the truth only to check shares; the stage's verdicts at their lines, `QU-c` on the draws' median, and the thin label both ways; nothing measured or written unsigned, and the dry run answering nothing; and the cells' helpers. **No figure of the plan** |
| `test_nested.py` | the `PLAN_NESTED.md` instrument: §9's constants, §0's lines as exact fractions and as §0 prints them, each line the reference it names, the rankings the indices named, and §1's material; the gate counting every signature line, a blank one beside a signed one failing it; the material on bases built by hand: the candidates under a higher-ranked queue only, copies made one unit named by the first born, the units most points first with ties to the earliest birth, the cells and both pools; the builder by hand: keep and the guard, a label, a *yes* and a *no* scored as §0 says, zero keeping, a cell asked again adding no weight, an answer outside every reach moving nothing, and a narrower unit's reach appearing once the broader one is set aside; the answers a configuration decides against; the chosen arm by hand: the heavier reach first and then the unit asked least, asking where a reach appears, its stop, a first question that reads no answer, a cell asked at its first arrival, a yes or no about keep's queue, and the replay catching an arm out of its rules; the draws seeded by pool and kind and nested, and the units at random seeded; `material.py`, `build.py` and `select.py` naming no truth and importing only what they are handed, and the check catching a subscript; `gates.py` answering every arm through a stand-in and reading the truth only to reproduce published figures; the stage's verdicts at their lines, `NE-e` in points and `NE-f` on the rarest queue's recall, `NE-c` on the draws' median, and the thin label both ways; and nothing measured or written unsigned, the dry run answering nothing. **No figure of the plan** |
| `test_erring.py` | the `PLAN_ERRING.md` instrument: §9's constants, `PLAN_NESTED.md`'s imported as the same objects, §0's lines as §0 prints them, and §1's units and counts; the gate counting every signature line, a blank one beside a signed one failing it; the coins by hand, each draw's twentieth and seventh the exact floor of the draw; the reviewers by hand: at random one of the seven other queues below the rate, toward a lean its decision where it is another queue and the code where the lean decides nothing, rate 0 the codes, the rates nested, and what a reviewer refuses; the masks; `ER-g2`'s check passing on stand-in codes and catching a reviewer who never errs and an error that names the code; the stand-in truth filling what no rule decides; a chosen arm on a base built by hand answered with the reviewer's beliefs; `noise.py` naming no truth and importing only what it is handed; `gates.py` handing the truth only to `NE-g1` and the reproduction at rate 0, and reading no share under a reviewer who errs; the stage's pieces: what an answer gets wrong, an arm's row, and the record reading back with a table row a line; the verdicts at their edges, ties against the claim, and the thin label both ways; and nothing measured or written unsigned, the dry run answering nothing. **No figure of the plan** |
| `test_again.py` | the `PLAN_AGAIN.md` instrument: §9's constants, `PLAN_NESTED.md`'s and `PLAN_ERRING.md`'s imported as the same objects, the seeds no earlier plan's, §0's lines as §0 prints them, and §1's counts and carriers; the gate counting every signature line, a blank one beside a signed one failing it; this plan's reviewers, `erring/noise.py`'s reviewers 1000 to 1199 with each draw read exactly, and `AG-g2`'s check of them passing on stand-in codes and catching a reviewer who never errs and one from another seed; the trigger by hand on two bases built here: what one changed label or yes or no could score, a unit with one answered cell never hanging, where a unit hangs and where it does not, repeat asking the hanging cell again at its next ticket, a *no* that scores nothing letting a yes or no hang where a label does not, the cap on trigger answers, spread asking the hanging unit's cell before plain would, and every arm stopping where nothing is left to ask; `AG-g2`'s check of every step passing and catching a trigger that never hangs, a spread that asks a cell again, repeat's trigger at a new cell and a unit that draws too many; the replay catching a flipped mark, an answer not the reviewer's, marks not one an answer, an early stop and an arm cut short; the reviewer by cell, the identity on both bases and its three premises, `choose` caught reading more than it is handed; the trigger check and the determinism check passing whole on both bases; `trigger.py` naming no truth and importing only what it is handed; `gates.py` handing the truth only to `NE-g1` and the two reproductions of plain, and no arm of repeat or spread; the stage's pieces: an arm's configuration at a point, its row, its questions and trigger answers, the trigger's counts, the second tickets, the paired gains, the units an arm moves and the reviewers it carries across a line; the verdicts at their edges, a tie against the claim, the thin label both ways, and `AG-e` the difference of `AG-c` and `AG-a` run by run; and nothing measured or written unsigned, the dry run answering nothing. **No figure of the plan** |
| `test_reviewer.py` | the `PLAN_REVIEWER.md` instrument: the request and the pool of asks `PLAN_CORRECTIONS.md`'s and the lever, its budgets and its lines `PLAN_NESTED.md`'s, imported as the same objects, §0's lines as exact fractions on their own sides, the seeds no earlier plan's and string-seeded, the smoke run's eight tickets frozen, §0's validity, and the gate counting every signature line; the question `PLAN_QUEUE_ALONE.md`'s plain arm at level 1 byte for byte, at the digests that plan froze and asked, naming no queue in the ticket, and a re-ask its ticket's messages again under its own id, at most twice; the 1,743 tickets by first arrival, each pass every ticket once in its seeded order, and the smoke run's tickets in no pool, drawn again from the arrivals in none; the request through the SDK double, and `PLAN_CORRECTIONS.md`'s L runs sending the same; nothing built, asked or written unsigned, the dry runs building no client and Stage C's reading no session, and a session refusing before the key out of its turn; Stage B keeping the attempts, the provider and the reasoning and no label, an empty object, a ninth queue, a failed call and another provider's answer asked again twice and abstaining, a re-ask that answers read, four asks at a time keeping every row in its place, the console printing counts and never a queue, the resume with each answer's own seconds, an outage and a rate limit through every wait stopping it unrecorded, and a partial file under another protocol refused; the smoke check failing on each fault, and a refusal for the rate sending the passes to one ask at a time; the pass's reviewer reading each ticket's first valid answer by §0 and keep's queue where a pool ticket abstains, the shuffled wrong at exactly their count and only at askable tickets, naming each of the seven others, from their own streams and under three hash seeds, the compiled deciding the space as `PLAN_CORRECTIONS.md` scored them, the hidden policy built as the model's reviewer asking what `PLAN_NESTED.md`'s oracle asked, and `reviewers.py` naming no truth; Stage C's lines on every side and a tie, the medians, every thin rule, the no-value rule, the verdicts and every word of them the prose test reads; and a session record checked before it is read, each departure caught. **No figure of the plan** |
| `test_reviewer_names.py` | `reviewer/names.py`, the POST-RUN reading of why the model names what it names: a sentence's bounds; the eight codes in their order, each matched on sentences of the kind it reads and refused across a sentence, inside a longer word, without its negation or without its object, `UNSEEN_T3` refusing a judgement that the ticket needs no engineer, and the first sentence a code matches kept as its span; the strata, disjoint, with their tickets and queues on pass 1, which gate 5 reads, and a few tickets' governing rules; answers on ticket 1338, at the exception, and on ticket 1102, at T3's products; a pass's reading keeping only the valid answers the reviewer reads; the development counts recomputed on pass 1, which gate 4 reads; Cohen's kappa by hand and without value, and two passes paired ticket by ticket; the six clauses at their edges, `N4` both ways and `N6` at its line, and clauses without value; the five gates, each failing on its own; the record's fractions and `_env`; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_family.py` | the `PLAN_FAMILY.md` instrument: the two models, their pins and the names their providers answer under, each lane's settings the closed plans', the lever and its lines `PLAN_REVIEWER.md`'s and `PLAN_NESTED.md`'s, imported as the same objects, §0's lines as exact fractions on their own sides, the no-value rules, the seed no earlier plan's and string-seeded, the smoke run's draws frozen and drawn again, §0's validity for every kind, and the gate counting every signature line; the asks `PLAN_FIRST_MATCH.md`'s, `PLAN_MANUAL.md`'s compile's and `PLAN_REVIEWER.md`'s byte for byte at two prompts of each and at every digest their Stage A records froze, both models sent the same messages, no queue named in the ticket, and only the reviewer's asked again, under their own ids, at most twice; the design, each session every prompt of its kind of both models once in its seeded order, and the smoke run's reviewer tickets in no pool; the request through the SDK double for both models and every lane, on a first attempt and on a retry, and the closed records sending the same; nothing built, asked or written unsigned, the dry runs building no client and Stage C's reading no session, and a session refusing before the key out of its turn; Stage B keeping the attempts, the provider and the reasoning and no label, an empty object, a ninth queue, a failed call and another provider's answer never valid and asked again only at the reviewer, a re-ask that answers read, a ticket abstaining for its own model alone, four asks at a time keeping every row in its place, the console printing counts and never a queue, the resume with each answer's own seconds, an outage and a rate limit through every wait stopping it unrecorded, and a partial file under another protocol refused; the smoke run end to end, its check failing on each fault, and a refusal for the rate sending the sessions to one ask at a time; Stage C's off-arm rule, each side and the tie, every thin rule and no-value rule, `FA-e`'s exchange of `RV-a`, `sec`, `FA-a`'s parts, the span, a compile the DSL refuses read without a raise, and every word of the verdicts the prose test reads; and a session record checked before it is read, each departure caught. **No figure of the plan** |
| `test_family_names.py` | `family/names.py`, the POST-RUN reading of why hy3 names what it names: every code `reviewer/names.py`'s pattern or a Spanish alternative, deepseek's sentences still matched; each alternative matched on Spanish sentences of the kind it reads and refused without its negation or its object, across a sentence or inside a longer word, *fallo* and *failure* read as deepseek's *bug*, and the language of a reasoning; answers on ticket 1102, at T3's products; a pass's reading keeping only hy3's valid answers the reviewer reads, or deepseek's when asked; the development counts recomputed on hy3's pass 1, which gate 4 reads; the seven clauses at their edges, `F7` on both models, the lines of `F1` to `F6` those of `N1` to `N6`, and clauses without value; the five gates, each failing on its own, and deepseek's rows read by none; the record's fractions and `_env`; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_family_readings.py` | `family/readings.py`, three POST-RUN readings `PLAN_FAMILY.md` left free: each of the four codes matched on sentences of its kind in both languages and refused without one of its halves, across a sentence or inside a longer word; the groups parting `rest` and `account_billing`, each naming its queues; the language of a reasoning, and none without one; answers on real tickets, a pass keeping one model's valid answers the reviewer reads, `PLAN_REVIEWER.md`'s rows read as deepseek's, the refused answers, the first asks and first match's reasoning arm; the development counts recomputed on pass 1, which gate 2 reads; the kappa within cells by hand, where the cells explain the agreement and without value; the sixteen clauses at their edges, and clauses without value; `G-b` by `manual/score.py`'s rule and without value, the `RV` rows by `reviewer/score.py`'s, and gate 7 on rebuilt configurations; gates 1 to 6, each failing on its own; the record's fractions, counts and `_env`; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_family_register.py` | `family/register.py`, the free readings `PLAN_FAMILY.md` still left: `family/names.py`'s count calling a walk of rules written in English Spanish for its "no"s, and the corrected count not, both agreeing on prose and giving no language without a reasoning; the openings, the walk of all eight queues and `OFF_DEFLECT` within a sentence and not across one; answers on real tickets, a pass keeping one model's valid answers the reviewer reads with both counts, and first match's reasoning arm; the development counts recomputed on pass 1 and `fm1`, which gate 2 reads; the fifteen clauses holding, at their edges and without value; gates 1 to 4, each failing on its own; the record's constants and `_env`; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_handed.py` | the `PLAN_HANDED.md` instrument: the client and the pin `PLAN_PLACEMENT.md`'s and the at-once request `PLAN_CORRECTIONS.md`'s, imported as the same objects, §0's lines as exact fractions on their own sides, `DECLARED` against figure 2's table and text, the order's seed no earlier plan's and string-seeded, the schedule and the smoke runs' order, the paths, the partial files ignored by git, and the gate counting every signature line; level 2's system prompt in place of level 3's and level 1's, and each arm's other texts the closed plans' by digest; the seed read by its identifier and digest and refused when either departs, installed with its rules marked as the seed's, a record held to it and refused where its section, a rule or an edge departs, and a section taken after a birth not the seed's; each arm's proposer sending the closed messages under level 2, the label reaching `l` at a reported error alone, and on a corpus built by hand the same record under the three arms with `d`'s notice and `l`'s report at the reported error alone, read back from the record and each misplacement caught; a partial under another arm, run or seed refused, and a resumed run giving back its notices and reports; nothing built, asked or written unsigned, the dry runs building no client, and a run and a session refusing before the key out of their turn; a smoke run end to end in every arm through `a_run` with a scripted model, its record passing the smoke check with the seed's section taken before the first case, read by the scorer, and the check failing on each fault; the at-once design, `A_0` the seed's own bytes, `A_l` an `l` record's labels and refused on one that is not a label, the re-asks, the request through the SDK double, the smoke session's check and the turn; and Stage C's breadth classes, a draft the DSL refuses, an empty object and a failed call read as no rule, a compile read with a rule the DSL refuses, its reading of *muchisimos*, exact lines on every side, the medians and every thin rule, every reason a row has no value, and the word for a row of no value the prose test reads. **No figure of the plan** |
| `test_edit.py` | the `PLAN_EDIT.md` instrument: §9's constants, the channel's and the generator's imported, the seeds' strings, §1's counts and §7's and §8's digests by value; the gate counting every signature line, a blank one beside a signed one failing it; boxes by hand: what a ticket widens, the values between on an ordered attribute, and how two rules lie; what a list decides held to a fresh rung 2 engine, on lists built by hand, one whose refused cycle leaves a conflict among them, and on seeded ones; the edit on lists of three rules: widening, moving directly above the rule that decided, keeping, remembering, the row on top, the queues a bare *wrong* discards, an undecided ticket always referred, `table`, and `undo` with its three steps and its refusal; the material: the traffic against the sampling distribution, the ways to damage a rule, a damage undone to its place, the kinds of error partitioning what a list has wrong, a reviewer holding one belief a ticket, and the bases' digests built again; what is read of a run adding up, and each thing that must hold caught when it does not; that no run of the checks starts from one of the twenty policies and that the counts name no arm; the plain version agreeing on lists built by hand and on seeded random ones, and told apart; `editor.py` naming no truth and importing nothing that knows it, and the check catching a subscript; the verdicts at their edges, ties on the side §0 says, and the thin label both ways, in rows `tests/test_prose_tables.py` reads; the readings and the record's rows on runs built by hand; and nothing measured or written unsigned, the dry run running no arm on a policy, and the stage stopping before the twenty when the rehearsal gives another digest or a run breaks what must hold. **No figure of the plan** |
| `test_model_edit.py` | the `PLAN_MODEL_EDIT.md` instrument: §10's constants, §7's digests and §1's counts by value, the family, the channel, the model, its pin and the at-once request imported from the closed plans, the bases of each group, the sessions' order and the paths; the gate counting every signature line, a blank one beside a signed one failing it; this plan's sixty bases apart from `PLAN_EDIT.md`'s, which the smoke run reads under the same keys, the draw `PLAN_EDIT.md`'s under its seed, each damage of its kind, and the channel hearing its own policy where `edit.material.labels` would key it by name; the texts: one condition an attribute, every region of one attribute read back with one condition, no rule of a group written with more than eight, what the validator refuses in its words, the names each group is shown, the fixed sentences and what a list decides at a ticket; where a change puts its rule, and what it names that was not shown; the loop on lists of one to three rules: a change made, every refusal, the second message, the row at the cap, ten at a time and what waits at the end, a failed ask, an answer of another shape, and the record of a run; the free repairs under the limit; the paid path with a stand-in for the model in a folder of its own: the record the scorer plays again and a changed one caught, an outage keeping nothing and resuming into the same record, five failures in a row an outage, an isolated failure kept and played again, the spend priced from records and partial files, the smoke run end to end passing its check with a console that names no queue, no run started once the money is spent, and what is read of a run adding up; the smoke check on what §8 asks and failing on each fault; the command refusing in its order before the key; the verdicts at their edges, the thin label both ways, a tie against, and a row of no value, in rows `tests/test_prose_tables.py` reads; and the checks: the model's path naming no truth and importing nothing that knows it, the texts and the request the plan's, one change read from two lists, what must hold caught, and a stand-in that knows the damage writing it back. **No model is called, and no figure of the plan** |
| `test_model_edit_changes.py` | `model_edit/changes.py`, why the model's changes repair and seldom break: the forms of a change, a new rule as a point, an exception or another rule and a replacement as a move, a requeue, a widening, a narrowing, a reshape or a recast, and whether it changed its place; the change that undoes each kind of damage; what the last list owes each change, every moved point to the last change that put it there, and a point owed to none stopping the reading; the nine clauses holding, at their edges and without material; gate 3 failing on its own; the smoke run, the development set, read whole with every event of a form and what is owed adding up; the constants; that it is POST-RUN; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_model_edit_readings.py` | `model_edit/readings.py`, three readings `model_edit/changes.py` left free: where a placed rule lands and where the other rules go, the rules a notice line names, and the codebook in English and Spanish, read only in the sentences that name a rule by its identifier; when and by what a break is undone, on runs built by hand: in the same answer, the next round, a later ask shown it or not, a row, or never, at a point the base had right or one repaired first; the ten clauses holding, at their edges and without material; gates 3, 4 and 5 failing on their own; the smoke run read whole, its gates passing and every event carrying its readings; the constants; that it is POST-RUN; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_model_edit_missed.py` | `model_edit/missed.py`, two readings `model_edit/readings.py` left free: the halves by the position in the run; a break's two parts on runs built by hand, undone by when, shown or not, with their share, window and reports expected, giving back `readings.undone`, and the gate failing on each mismatch; the standardized share; the five clauses of the first reading and the six of the second, at their edges and without material; the draw, seeded and sorted; the codebook's codes at a nest; the gate on the hand codes, failing on each of its conditions and passing whitespace aside; the codes gathered and written once, with their environment; the smoke run read whole, its parts giving back the record; a pilot sheet holding nothing of the codebook; the protocol's digest and the constants; that it is POST-RUN; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_selfcheck.py` | the `PLAN_SELFCHECK.md` instrument: §9's constants, the family, the channel and the reviewers' rates imported from `PLAN_EDIT.md`, what a notice weighs taken from the coverage, the arms and the names that plan's record gives six of them, the seeds' strings, §1's counts and §7's digests by value and as the plan prints them; the gate counting every signature line, a blank one beside a signed one failing it; the log held to a plain count, and what a notice pays for at its edges; the check on lists of two rules: the silent passes that turn an edit into a row, a second notice buying the edit back, other weights, a pass the change leaves alone, an arrival a row served, and an undecided ticket paying for one; the loop with the check off as `edit/editor.py`'s and with everything refused as its `table`, on seeded random lists and under both coins, and each coin's tosses; the plain version agreeing on random lists, and told apart; the names of the starts, and the seeds each keeps; what is read of a run adding up, the coins acting as often as the check did, and each thing that must hold caught when it does not; that no run of the checks starts from one of the twenty policies and that the counts name no arm; `check.py` naming no truth and importing nothing that knows it; the verdicts at their edges, a tie against, and the thin label both ways, in rows `tests/test_prose_tables.py` reads; the readings and the record's rows on runs built by hand, and `PLAN_EDIT.md`'s runs read from its record; and nothing measured or written unsigned, the dry run running no arm on a policy, and a failed check or a run that breaks what must hold stopping the stage. **No figure of the plan** |
| `test_drift.py` | the `PLAN_DRIFT.md` instrument: §9's constants, the family and the channel imported from `PLAN_EDIT.md` and what a notice weighs from `PLAN_SELFCHECK.md`, the seeds' strings, the eight arms as what each does with what it has heard, §1's counts and §7's digests by value and as the plan prints them; the gate counting every signature line, a blank one beside a signed one failing it; what a run has heard held to a plain list of it while it forgets, and a log that counts wrong told apart; a second notice at a ticket, whose new row goes above the old one; an old answer that holds an edit back until it is forgotten, and when each way of forgetting comes too late; a log that holds one back, emptied or cut by a window; the loop as `edit/editor.py`'s and `selfcheck/check.py`'s on seeded random lists where nothing changes, and as a fresh rung 2 engine's where the reviewer does; the names of the policies, a change as one rule and never the last, the errors scattered over as many arrivals as each misreading reaches, one belief a ticket, and the old answers counted the long way; what is read of a run adding up, and each thing that must hold caught when it does not; that no run of the checks is on one of the twenty policies and that the counts name no arm; `loop.py` naming no truth and importing nothing that knows it; the verdicts at their edges, a level run against, the policies with no old answer left out, and the thin label both ways, in rows `tests/test_prose_tables.py` reads; the readings and the record's rows on runs built by hand; and nothing measured or written unsigned, the dry run running no arm on a new policy, and a failed check, another rehearsal or a run that breaks what must hold stopping the stage. **No figure of the plan** |
| `test_model_drift.py` | the `PLAN_MODEL_DRIFT.md` instrument: §10's constants, §7's digests and §0's lines by value and as the plan prints them, and what closed plans define imported from them as the same objects; the gate counting every signature line, a blank one beside a signed one failing it; on policies `PLAN_DRIFT.md` spent, what each group starts from, hears and is scored against, the rule a change touches and whether a list holds it; the texts against §13, read from the plan, a word changed in either caught, and the two arms apart in the marked paragraphs alone; the loop on lists of a few rules: a rule taken out and its identifier no longer valid, a ticket told twice while it waits, the row past the limit, what waits at the end, what is forgotten and when, what an ask's first round put right defended in its second, the log's price at its edges, a ticket with a row left out of the log and the count beside each rule held to a plain one; a run and its resumption with a stand-in for the model, an outage that keeps nothing, the ceiling, the smoke check, and the order in which the commands refuse; the scorer whole on a spent policy's answers, an empty object and a rule the DSL refuses among them; the verdicts at their edges, a row without value, and no check playing an arm on a new policy. **No figure of the plan** |
| `test_model_drift_readings.py` | `model_drift/readings.py`, three things `PLAN_MODEL_DRIFT.md` left free: a doubt's phrases found and not found, the instruction's own sentence apart, a mark that says nothing of the run; which ask is the last; what is unlearned and what the last asks gain, on runs built by hand; the signed rows without the last ask, a policy turned each way and no verdict over fewer than twenty; the twelve clauses at their edges and without material; the gate on the hand codes; one smoke run read whole, each loss owed to a change, and a tampered record refused; that it is POST-RUN and refuses unsigned |
| `test_grown.py` | the `PLAN_GROWN.md` instrument: §10's constants, §7's digests and §0's line by value, §1's counts as the plan prints them, and what closed plans define imported from them as the same objects; the gate counting every signature line, a blank one beside a signed one failing it; the order made of a base, on one of a few rules, with an edge the engine refused left out, a rule that is first nowhere dropped, and a spent base's list held to rung 2's engine; the draws a run hears, never its loop's; the texts against §13, read from the plan, a word changed in any of them caught; a change on lists of a few rules: one rule for several, above another or not, every way of writing one identifier or none, several taken out, which identifiers go on naming what, what is refused and in what order, and the closed plan's change where there is one identifier; the list before the ask the end of the arrivals makes; a run and its resumption with a stand-in for the model, an outage that keeps nothing, the ceiling, the smoke check, the console without a queue, and the order in which the commands refuse; the scorer whole on spent lists' answers, an empty object and a rule the DSL refuses among them, and what each kind of change put right; the verdicts at their edges, a row without value, and no check playing an arm on one of the twenty-four lists. **No figure of a row** |
| `test_rewrite.py` | the `PLAN_REWRITE.md` instrument: §10's constants, §7's digests and the tables of §0 and §1 by value and as the plan prints them, and what closed plans define imported from them as the same objects; the gate counting every signature line, a blank one beside a signed one failing it, and the three writers refusing unsigned before they build anything; what a run hears and logs on lists of a few rules, a ticket noticed twice counted once and an arrival its own row decides left out; the texts against §13, read from the plan, a word changed in any of them caught, and each arm's layout; an answer read rule by rule, with a rule the DSL refuses, an operator that is a list and a rule that holds no ticket left out and counted, the rows on top where it errs, the pick and its ties, and the tree on queues it can learn; the paid path with a stand-in for the model: each pass's own order, what is asked again and how often, an outage that keeps what came before and a session that resumes, the ceiling, one ask at a time after a refusal for the rate, the smoke check, the sampled messages or none, the console without a queue or a reason, and the order in which the command refuses; the scorer whole on a spent list, from the asker's records to what the stage writes, a run without an answer keeping its list, and every record that is not the runs' stopping it; the verdicts at their edges, a tie against, a row without value; and no check fitting a tree on one of the twelve lists. **No figure of a row** |
| `test_real_lists.py` | the `PLAN_REAL_LISTS.md` instrument: §9's constants, §7's digests, §1's sizes and §0's development table by value and as the plan prints them; the gate counting every signature line, a blank one beside a signed one failing it, the stage refusing unsigned before it reads anything, and a held-out list's rules compared in the stage alone; the pattern reader on each kind of pattern, on every path of a small world and against the plain version on random patterns; the firewall reader on dumps written by hand: the calls, the chains left out and why, what implies what and what keeps two rules apart, and which dump of a source is kept; the statistics on lists of a few rules, against the plain version on random lists of both families, and the coin and the order against every order there is; the packets, and that they catch a reader that claims too much; the abstract form whole after its round trip, naming no owner; each blocking check failing on what it is for; the rows at their edges, the thin label both ways and the floor of ten lists; and the stage run from committed lists alone, as a clone without the texts would. **No test opens the lists' texts**, which are not in the repository |
| `test_real_drift.py` | the `PLAN_REAL_DRIFT.md` instrument: §9's constants, §7's digests, §1's counts and §0's two tables by value and as the plan prints them; the gate counting every signature line, a line blank in any way failing it, the stage refusing unsigned before it reads anything, and a held-out list played in the stage alone; a year taken out of a small repository made here, and a clone cut short refused; which list is in force at an arrival, what is counted of one, and the groups at their floors; the lists that decide fast and the masks against `real_lists/`'s matching on every path of a small world; the seven arms on lists worked out by hand, their memory, price and window, and against the plain version on random histories; each blocking check failing on what it is for; the rows at their edges, the thin label both ways and the readings; and the stage run whole on made-up histories. **No test opens a repository's history**, which are not in the repository |
| `test_real_drift_early.py` | `real_drift/early.py`, whether the lists with room can be told in their first quarter: what a notice is and what a repeat is, and nothing after the quarter counted in it; the room over the whole year the stage's own value; the two flags at their line, one draw beside the median, and what each takes, leaves and holds; the room over the best free arm of a list; the order a signal gives, a tie for half; the nine clauses at their edges and without material; the four gates each refused; that it refuses unsigned, that a dry run writes nothing, that its record holds no owner and no path and gives its clauses back alone; no figure is pinned |
| `test_real_model.py` | the `PLAN_REAL_MODEL.md` instrument: §10's constants, §7's digests, §1's counts and §0's tables by value and as the plan prints them; the gate counting every signature line, a line blank in any way failing it, and the three writers refusing unsigned before they read, build or spend; nothing of a list read past its first quarter before the session, and a run played over a year whose later lists are not there; §13's texts, the masks and each limit of a message; an answer read as a list's line is; what the check counts at both of its edges; the second ask, the spare one and a call that failed; the loop and its plain version alike on random histories; a run whole, cut and taken up again, and replayed; that the record holds no word of a list or of an answer; an outage, five failures, the ceiling and the smoke check; the order in which a paid command refuses; the client over an SDK that calls nobody; the rows at their edges and the thin label both ways; and the scoring from kept answers to rows, an answer changed after the fact stopping it. **No test opens a repository's history**, which are not in the repository |
| `test_real_model_believe.py` | `real_model/believe.py`, which of the two to believe at a notice, the model or the program: the development lists drawn by their names; a year whose distinct lines are read once the year the package reads; the widest folder of one owner, when the program can answer and what each candidate moves, on lists worked out by hand; the two programs played whole, and the widest at every notice, which no clause reads; the model from its kept answers the model itself, an answer nobody could read and a failed call among them; the worth of an answer against a count by hand; the nine clauses at their edges and without material, and the lists each turns on; the gates each refused; that it refuses unsigned, that a dry run writes nothing, that its record holds no owner, no path and no word of an answer and gives its clauses back alone; no figure is pinned |
| `test_real_births.py` | the `PLAN_REAL_BIRTHS.md` instrument: §9's constants, §7's digests, §1's counts and §0's two tables by value and as the plan prints them; the gate counting every signature line, a line blank in any way failing it, the stage refusing unsigned before it reads anything, and a held-out list played in the stage alone; a year cut at the birth, the list in force at its first arrivals, what is counted of it, each floor at its edge, and what a closed plan had played; a first year taken out of a small repository made here, and each clone that does not reach the birth refused; the cheapest list against every list there is on small worlds, its ties, its price and what it remembers; `line` against `real_model/`'s own, and every program against a second version on random histories; each blocking check failing on what it is for; §0's arithmetic against a plain loop; the rows at their edges, the thin label both ways and the readings; and the stage run whole on made-up histories. **No test opens a repository's history**, which are not in the repository |
| `test_real_births_early.py` | `real_births/early.py`, whether the lists with room can be told from the first notices, where every program started from nothing: what a notice, a repeat and a named owner are, and nothing after a moment counted in it; the room over the free program the reference is least above, and a moment that leaves less than it took not read; the flag at its line, one draw beside the median, and what it takes, leaves and holds; the order a signal gives, a tie for half; the ten clauses at their edges and without material; the third of the lists drawn by name, and the committed ones parted as pinned; the four gates each refused; that it refuses unsigned, that a dry run writes nothing, that its record holds no owner and no path and gives its clauses back alone; no figure is pinned |
| `test_real_capable.py` | the `PLAN_REAL_CAPABLE.md` instrument: the constants of §3, §7, §8 and §10, §1's counts and §0's table by value and as the plan prints them, and the lines in whole notices; the gate, a line blank in any way failing it, and the four commands refusing unsigned before they read, build or spend; the day a file changed hands at each of its edges, and a list's draw by its own seed; the closed session's questions rebuilt from its kept answers, which are read and never written again, and another answer, request or record caught; both requests field by field; what is kept of an attempt at Anthropic's API, what is waited out, what is sent again as it was, a stream cut before its end taken for no answer, and a request it will not take stopping the session by its status and type alone, the same over Anthropic's own SDK where it is installed, with a transport that reaches nobody; an ask of one call and of two, cut between them and taken up at the second, the ceiling, no credit and five failures; the order in which a paid command refuses, the word a dear session needs, each thing that fails the smoke run, and a console and records that quote nobody; what is exact worked out twice on random histories and a fault in either named; the rows at their edges and the thin label both ways; the checks on a session made up here, a truth on the way to a model and a handle outside a path among them; and the stage from kept answers to a record whose rows come back from its own notices, with an answer changed after the fact stopping it; no test reads a history or an answer of the closed session's, and none says whether the plan is signed |
| `test_real_capable_message.py` | `real_capable/message.py`, whether the message a model was sent holds the answer: what a message names, the file, its folders, the lines it shows and no other, and its ending as the patterns themselves match it; what the reader is told of what happened against what the arm counts, over a run; the right answer, the ones that hold the same changes, and a notice where nothing named is right; that the reader learns what the right answers share, gives the same weights twice, takes the narrowest of those level and is not told what happened when it must not be; the ten clauses at their edges and without material, and the lists each turns on; the gates refused for an answer, a question or a sample that is another; that it refuses unsigned, that a dry run writes nothing, that its record holds no owner, no path and no word of an answer and gives its clauses back alone; no figure is pinned |
| `test_real_capable_asking.py` | `real_capable/asking.py`, what a question more to the reviewer is worth: the answers there are at a notice, each written as a pattern that gives those very files; that every file which parts them falls in one cell; that the file asked about is the one that parts the weight most evenly, and that replies which all point to one answer lead there; that the reviewer says whose a file is on the day and the program is handed nothing else; what an arm told of every error hears; the ten clauses at their edges; its gates, and that its record gives its clauses back with no history at hand |
| `test_real_capable_unsure.py` | `real_capable/unsure.py`, what is left of a question more where the reviewer does not know, or errs: that each reviewer says what its name says, at as many files as its rate, and that a higher rate takes in a lower one's; that with a reply to each question they are `asking.py`'s, and that one left unanswered moves nothing and counts as put; that a wary program asks on where the other is sure; that the program is handed no list and no rate; the eleven clauses at their edges; its gates, and that its record gives its clauses back with no history at hand |
| `test_real_capable_wording.py` | `real_capable/wording.py`, how the question to the reviewer is put: that each of the three ways of asking says what its name says, against the lines of every version read file by file; that the plain one is `asking.py`'s and neither of the others gives a file that is not that owner's; that the program is handed no list; which reply is astray at a notice, and that none is where the same line is asked about and there is one; the eleven clauses at their edges, and the lists each turns on; its four gates, each failing alone; and that its record gives its clauses back with no history at hand |
| `test_real_capable_reach.py` | `real_capable/reach.py`, what it is worth to ask how far it reaches: that the folder named is the widest that meets its measure, against the owner of every file read one by one; that a reply fails by a step at most, never off the ladder, and at the same notices for every arm; that the program is handed a number of steps and no list, writes that folder, looks at the last step and no further, and is the free pair where nobody knows; what a folder gives at a notice; the twelve clauses at their edges, and the lists one turns on; its three gates, each failing alone; and that its record gives its clauses back with no history at hand |
| `test_real_asking.py` | the `PLAN_REAL_ASKING.md` instrument: §9's constants, §7's digests, §1's counts and §0's two tables by value and as the plan prints them; the gate counting every signature line, a line blank in any way failing it, the stage refusing unsigned before it reads anything, and a new list played in the stage alone; how often a reviewer fails, that the same file at the same arrival fails alike whoever asks, and what becomes of a reply and of a check; what a complaint buys and when it is spent; that no program counts a file that has not come, where the closed reading's choice of a pattern did, and that an answer is written by the narrowest pattern there is; every program against a second version on lists with known answers and on random histories, and a run that comes out the same from its replies alone; each blocking check failing on what it is for, the closed records' figures among them; §0's arithmetic against a plain loop; the rows at their edges, the thin label both ways and the readings; and the stage run whole on made-up histories. **No test opens a repository's history**, which are not in the repository |
| `test_real_asking_failures.py` | `real_asking/failures.py`, which of the reviewer's two failures costs the program its lead: what each reviewer says where the lot falls, one by one; that the two the plan signed are its own, reply by reply, and that the others fail at the same lots as the one who fails; what is counted of a run, and what a reviewer costs for each question that failed; the eleven clauses at their edges, none of them holding over nothing, and the lists each turns on; the gates refused for a run that is not the stage's and for another history; that it refuses unsigned or without the histories before it plays, that a dry run writes nothing, that its record holds no owner and no path and gives its clauses back with no history at hand; no figure is pinned |
| `test_real_asking_early.py` | `real_asking/early.py`, whether the complaints of a list's first quarter say where asking pays: what the signal is, by hand, and that it reads nothing after that quarter while no lead reads anything of it; how often asking pays, the order a signal gives, and what a question is worth; the nine clauses at their edges, and the lists each turns on; its two gates, each failing alone; and that its record gives its clauses back. **No figure of the reading** |
| `test_real_asking_remembers.py` | `real_asking/remembers.py`, whoever replies by an older list: which older list they go by, over years made up; what each reviewer says, and that the two beside each are wrong as often and file by file, one either way and the other at a yes alone; what is counted of a run, by hand, the complaints misled whole among it, and whether an answer left files out, took others or both; the eleven clauses at their edges, none of them holding over nothing, and the lists each turns on; the gates refused for a run that is not the stage's and for another history; that it refuses unsigned or without the histories before it plays, that a dry run writes nothing, that its record holds no owner and no path and gives its clauses back with no history at hand; no figure is pinned |
| `test_ranked.py` | the `PLAN_RANKED.md` instrument: the constants with the client, the pin, level 1, the texts and the at-once asks imported from `PLAN_CORRECTIONS.md`, the two arms and their engines, the seed the next prime after 109, §0's lines as exact fractions, the schedule, a session after every run, and the gate counting every signature line without pinning whether the plan is signed; **the count**: before any vote the domain's order, every citation a vote, a rule and a side, a rule not yet born never counted, and the ranking `corrections.online.Agreement` chooses; **the decision**: arm K's engine as rung 2's but where rung 2's returns CONFLICT, where its ranking decides, overriding `decide` and nothing else, and the space read as it decides; **the loop** on a corpus built by hand with a scripted proposer: arm L asks at a CONFLICT and arm K decides it, a reported error hands its own label in both arms, and the check on arm K's record catches a log that is not its births'; the readings after every birth, the conflicts a run asked about, the two designs set aside and the count under which a rule written again votes again; the sessions' design; Stage C's exact lines, medians, thin labels, the count of runs and every reason a row has no value; nothing built, asked or written unsigned; **Step 0** compared without its calls' seconds, which the wall clock reads, and whole otherwise; and §0's declared figures recomputed, with one closed run replayed under both arms |
| `test_corrections_forgotten.py` | `corrections/forgotten.py`, the POST-RUN reading of why the final base forgets its corrections, on a run built by hand with six labelled points: one kept, one never born, its report left unplaced, one never right, its correction broader than the rule that erred there, and three taken back, by containment, by an edge and by a conflict; each loss's newborn with its cause, a point arriving again unreported after its loss, the final ways of the forgotten points, why a born report does not leave its point right for each reason, the five gates passing on that run and each failing on its own, a label that is not the reported case's refused, the expectation's clauses at their edges and over nothing, the writer refusing unsigned before it reads or writes, and, added after the first run, the born reports by breadth, the nested reports' rules, the last losses' targets and spans, and the takers' causes beside the births'. **No figure of the reading** |
| `test_corrections_broad.py` | `corrections/broad.py`, the POST-RUN reading of why the first call writes broad corrections, on records built by hand: a draft's region and the payloads that build none, the two codes each matched and each refused where a longer word, a far ticket or a full stop would fool it, the first calls with their breadth and codes, the pairs on the same ticket overall and on the same queue, the corrections that duplicate a rule of their queue and the one written most often, a copy of another queue that is no duplicate, the nested rules of another queue left out of the round, the four gates on six runs built by hand and each failing on its own, the expectation's clauses at their edges, on the held-out runs alone and over nothing, and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_fall.py` | `corrections/fall.py`, the POST-RUN reading of why the loop's share of the space peaked and fell, on a run built by hand over the real space with a truth by product: the points right after every birth and the reported errors up to it, the peak, the fall as the points lost less the points gained, a loss by containment, one by an edge and one by a conflict each where it was placed, a point won back and lost again read at its last loss, the takers with their causes and queues, the points lost in the final base, the births after the peak, the masks' decision and the space's enumeration, the five gates passing on that run and each failing on its own, the expectation's clauses at their edges and over nothing, the writer refusing unsigned before it reads or writes, and, added after the first run, on a second run where a rule's own win closes the cycle that refuses its right loss: a citation's three records, each class of a pair beside the newborn, what closed a refused cycle, the pairs beside at a conflict, and the same births with each birth's losses tried first. **No figure of the reading** |
| `test_corrections_paths.py` | `corrections/paths.py`, the POST-RUN reading of why a rule's wins reach the rule it should lose to, on three runs built by hand over the real space, each with its own truth: a newborn that beats a rule declared wrongly above the keyword's rule, one that beats a rule nested wrongly inside it, and one that reaches it through a rule rightly above it by a path that misses every point the pair shares; what beats what forward and back, the shortest path, the reach through rules that all match a point and the policy's verdict on a crossing, even included; the pairs as fall.py reads them, the five gates passing on those runs and each failing on its own, the expectation's clauses at their edges and over nothing, the writer refusing unsigned before it reads or writes, and, added after the first run, on a fourth run whose rule above the keyword's is nested in it and even by the policy: the cut with the even crossings taken out too, the rules above them, and the engine that refuses only where the cycle is, keeping a refusal whose cycle is at a point the edge decides and installing one whose cycle is at none, with gate 6. **No figure of the reading** |
| `test_corrections_gateway.py` | `corrections/gateway.py`, the POST-RUN reading of why so many rules sit above the gateway, on one run built by hand over the real space and read by fall.py and paths.py first, whose gateway is a rule of T2_TECHNICAL nested in the keyword's rule and born at a ticket of H03, with a rule above it of every entry and a door of every kind; the gateways a run gives, what reaches them, the depths, the distance and a rule's entry; the rules above and their entries, the doors, the rules each birth brought, and the two newborns of the pairs through the gateway, one that misses it and one that meets it and was listed it; the six gates passing on that run and each failing on its own, the expectation's clauses at their edges and over nothing, the writer refusing unsigned before it reads or writes, and, added after the first run, on the same run with its rounds' lists: what an answer declared, the gateway's and the doors' answers, every round that listed the gateway by what its answer declared of it, and every round. **No figure of the reading** |
| `test_corrections_doors.py` | `corrections/doors.py`, the POST-RUN reading of why the doors declared themselves above the gateway, on one run built by hand over the real space, whose gateway is a rule of T2_TECHNICAL nested in the keyword's security rule, and whose rounds that listed it hold a climb the engine installed with its loss to the security rule refused, a climb refused, a climb above the security rule, a cede whose ticket lies inside the gateway, a cede refused, a cede with no other keyword rule listed, and a round that did not list it; a rule's region, a keyword rule, a ticket's point and what an answer did with a set of rules; the listings, a round that listed two gateways counted once for each, and every placement by kind; the five gates passing on that run and each failing on its own; the expectation's clauses at their edges, on the held-out runs alone and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, on the same run and on one where a climb is above every rule of its list and a round lists a rule of the gateway's queue outside the keyword, what each answer did with its whole list and with that queue, and each side by both. **No figure of the reading** |
| `test_corrections_carry.py` | `corrections/carry.py`, the POST-RUN reading of how much of the fall the doors carry, on one run built by hand over the real space, whose gateway is a rule of T2_TECHNICAL nested in the keyword's rule, with two doors above it and two newborns refused their loss to the keyword's rule through them; the replay in the record's order and with edges left out, each edge it tried and what the engine did, and the first edge left out; the edges whose verdict differs from the record's, the right sides installed and a new door; the doors' edges and the climbs a run gives; the five gates passing on that run and each failing on its own; the expectation's clauses at their edges, pooled, on one door and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, on masks built by hand and on the same run, where a replay's final base decides otherwise than the record's order. **No figure of the reading** |
| `test_corrections_byqueue.py` | `corrections/byqueue.py`, the POST-RUN reading of what makes an answer read a keyword rule by its queue, on one run built by hand over the real space with its lists in v1c's seeded shuffle, whose gateway is a rule of T2_TECHNICAL on the keyword, with a cede whose loss to it shows in later lists, two listings of the same draft going both ways and a climb whose list shows that cede; a draft's key, a call's reasoning tokens and each listing's slot, precedent and reasoning per listed rule; the listings rebuilt from the record; the pairs of the same draft, the climb rates by a feature, the lower medians and the placements against keyword rules by queue; the five gates passing on that run and each failing on its own; the expectation's clauses at their edges, on the held-out runs alone and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, how many security rules each list shows before the gateway, and the climb rates by that count and by the slot crossed with the precedent. **No figure of the reading** |
| `test_corrections_above.py` | `corrections/above.py`, the POST-RUN reading of why some answers put their newborn above every rule of their list, on one run built by hand over the real space with its lists in v1c's seeded shuffle: two rules of SECURITY_INCIDENT on the keyword, one of ONCALL_ESCALATION and one of T2_TECHNICAL born without a list, and five newborns placed against them, one below the whole block at a reported error whose ticket the on-call rule matches, one narrow draft above its one security rule, and one newborn of SECURITY_INCIDENT; the queues put first, a round's note and the cell of a narrow draft against a short block; each round's sets, what its answer did with them and the placements by the ticket; what the rounds give, the also-read part and the development counts; the five gates passing on that run and each failing on its own; the expectation's clauses at their edges, on the held-out runs and the control alone, and over nothing; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_conditions.py` | `corrections/conditions.py`, the POST-RUN reading of what makes an answer read the list by its conditions, on one run built by hand with its lists in v1c's seeded shuffle: two rules of SECURITY_INCIDENT and one of T2_TECHNICAL born without a list, two cedes whose reasoning weighs the queue, one of them listed a rule shown ceding to security, and two climbs whose reasoning counts conditions, one listed a rule shown climbing over security; the length bins, the passages and a side; each round's order, precedent, reasoning and codes; what the rounds give, the also-read part and the development counts; the five gates passing on that run and each failing on its own; the expectation's clauses at their edges, on the held-out runs alone and over nothing; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_oncall.py` | `corrections/oncall.py`, the POST-RUN reading of why L loses ONCALL_ESCALATION, on one run built by hand over the real space and policy: a rule of the queue holding H04's region, and four births that take its points, one writing H05's part where no rule of the queue reaches, one nested in it, one crossing it with a declared win, and one born at a conflict whose loss to it is refused for the cycle its own win closes; Stage C's recall handed as a count; each rule's birth, and the reports held to their tickets' true queues; the takers' two partitions; a lost point's last loss, regained and lost again, and the points never right; the replay with the losses first and with the engine that refuses only where the cycle is, each equal to the replay its record keeps, and what each gives back; every gate passing on that run, and gates 6 to 8 each failing on its own; the expectation's clauses at their edges, pooled, on L's runs alone and over nothing; and the writer refusing unsigned before it reads or writes; and, added after the first run, on the same run and on one with a later rule of the queue, the rule that erred at each taker's ticket and the edges between each taker and the queue's rules, its own and the later ones, by verdict, and what the losses-first replay turns right, by the way the record lost it. **No figure of the reading** |
| `test_corrections_layer.py` | `corrections/layer.py`, the POST-RUN reading of what the at-once asks wrote for ONCALL_ESCALATION and the layer below it, on answers built by hand over the real space and policy: a tiered answer keeping the queue and giving the layer its queues, the catalogue's reading of severity 1, and the loop's slices; the layer as the first match of H06, H07 and H08; each base's reading and its partitions; the asks chosen as Stage C chooses them, and the medians; one L run built by hand with its session and its Stage C curve made by corrections/score.py's own at_once and base_after, every gate passing and gates 1 to 3 each failing on its own; the prior; the expectation's clauses at their edges, each run apart and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, a label of the queue with its ticket and how often a reasoning writes the queue's identifier. **No figure of the reading** |
| `test_corrections_shape.py` | `corrections/shape.py`, the POST-RUN reading of shape or order, over the orders rung 2's engine can install: where containment is silent, rung 3's declared optimizer move for move, with the same insertion, passes, local optimum, starts and multi-start; where it is not, every relocation the best of the positions that keep containment by brute force, and the search stopping at a local optimum of the moves and swaps that keep it; the repairs, the completion of an engine's graph and the merge; rules built by hand over the real space and policy, each order deciding as the engine and first match do, the bound bounding every order, completing losing nothing, and an order that breaks containment not installing; the labels as an instance deciding as the engine does, and the search from the completed order; the search finding the hidden policy's optimum; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, where a base's bound falls short, its three ways partitioning what the bound leaves, the rules that hold the points lost to containment, what an answer decides among them, and the median answer. **No figure of the reading** |
| `test_corrections_hierarchy.py` | `corrections/hierarchy.py`, the POST-RUN reading of whether the order the loop lacks is a ranking of the queues, over the orders rung 2's engine can install: where containment is silent, both constructions rung 3's hierarchy order by rank and birth; where it is not, both keeping containment, pulled putting the rule ranked first as early as it can go and then the next, and waiting giving the least sequence of ranks, by brute force over every order that keeps it; a cycle and a ranking short of the eight queues refused; a rule nested in one of a higher-ranked queue placed by each construction, by hand over the real space; rules built by hand over the real space and policy under every ranking, each order deciding as the engine and first match do and its right labels the engine's; the spread, the earliest best and the places; the rankings on record as the records keep them; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_declared.py` | `corrections/declared.py`, the POST-RUN reading of whether the loop declared the ranking it lacks, on records built by hand: each declaration as `corrections/fall.py` reads it with its verdict named, but one a rule and side where `declared` keeps one a rule; one vote for the queue declared above and none within a queue or for a rule the record does not hold; the votes a ranking agrees with, and the rankings that agree with the most by brute force; the record's edge log matched as a set, and a declaration it lacks refused; the chosen rankings on rules built by hand over the real space and policy, their orders installing and the pairs the votes leave free; the declarations against a ranking by verdict; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_citations.py` | `corrections/citations.py`, the POST-RUN audit of the citations on both sides, on records built by hand: a rule an answer cites on both sides found, and one cited twice on one side not; the copy of a run, the side `declared` keeps leaving the rule's lists and its placement call's answer so that `declared` gives the other side and nothing else changes, gate 2 passing on it and failing on a copy that changes more; the leaves where two records differ, and a record read but for `_env` and `source`; a pass over a reading built for the test, reading the copies where the pass says so, read as refused where it fails, every path put back; the comparison of two passes; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, a pinned count let through, alone and by run, and a pass past the pins that lets a reading's gate 5 through, names the failing gate where it refuses and puts the pin back. **No figure of the audit** |
| `test_corrections_online.py` | `corrections/online.py`, the POST-RUN reading of the ranking the loop declared, as it went: each born rule's votes as `corrections/declared.py` reads them; the agreement kept as votes come equal to every ranking's agreement read afresh, and the ranking chosen the earliest of the most agreeing; the base so far, containment cut to the rules born, and what an order decides the engine's own decision and first match's, by hand over the real space and policy; the point at a checkpoint's case and the birth from which a test holds for good; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_guard.py` | `corrections/guard.py`, the POST-RUN reading of the ranking as it went with a guard on containment: the guard setting aside a rule strictly inside a rule of a queue ranked above its own and no other, not one inside a rule of a lower queue or of its own, nor one among rules not given; what an order of the base the guard keeps decides being the engine's own decision and first match's over the real space and policy, the mask counting what `corrections/online.py` counts, and the guard changing only the nested rule's region; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_billing.py` | `corrections/billing.py`, the POST-RUN reading of why the declarations put `BILLING_SPECIALIST` low, on a base built by hand over the real space and policy: the votes on billing's pairs, each oriented by its side, against or for the queue, cast by billing's own answer or the other queue's, nested or not, and a citation within a queue or of a rule the record does not hold left out; the better rule of a vote on the space as the policy gives it, and on the corpus as a count case by case over the arrivals gives it; the shared region and its layers; the sides read whole and by queue; the tally of strict votes and the median; the policy's three layers partitioning the space; what an order decides on each surface being the engine's own decision, first match's on the space and what `corrections/online.py` counts, and gate 5 refusing a count that is not; the queue moved through its eight places, the best place, nearest and higher among ties, and the path passing one queue a step; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_gap.py` | `corrections/gap.py`, the POST-RUN reading of what the rest of what the declared ranking lacks is: the swap exchanging `T3_ENGINEERING` and `ACCOUNT_MANAGER` and nothing else, and the pairs two rankings order against each other; the decomposition's arithmetic, and what an order gains and loses by queue and layer; the policy's eight layers partitioning the space, each the union of its rules' regions, and the two queues' points lying in their layers; on a base built by hand over the real space and policy, the votes on the pair, each oriented by its side and cast by its newborn's answer, a vote of another pair or of a rule the record does not hold left out, the better rule on the space as the policy gives it and on the corpus as a count case by case over the arrivals gives it, and the shared region's layers; what the four orders decide being the engine's own decision on both surfaces; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_corrections_decides.py` | `corrections/decides.py`, the POST-RUN reading of a count of what each pair decides, on a base built by hand over the real space: what a pair decides in an order, the same computed rule by rule, exactly the points whose deciding rule changes when two neighbours of the order are exchanged, nothing for a rule and a rule nested in it, and less what the rules before both take; the votes, one a citation between rules of two queues, oriented by the side declared, a citation within a queue or of a rule the record does not hold left out, and their count `corrections/declared.py`'s own; the share of a set of votes that agrees with a ranking, and a queue's place; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_readings.py` | `ranked/readings.py`, the POST-RUN readings `PLAN_RANKED.md`'s Stage C left free: a pair between the winner's queue and another, silent, even, against or with, and a decision's worst pair; why a wrong decision was wrong, absent, then or last; the excess, which adds up over the classes and has no value without a run; one run's cases summed by pair, by class and by distinct point; the points of the space by the set of queues standing there, a partition; the abstaining engine over the space on masks built by hand; a draft at a ticket of `H03` classed over the real space, the policy's own exception whole among them; the points a pair decides, and the ranking with two queues exchanged; a base over a half by how each point is decided; the same draft at one ticket in two runs; the points a base decides wrong by how the rules that decide them were born, the part added after the first run; gates 1 and 2 passing on K r3's record and failing when one figure moves; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_conflicts.py` | `ranked/conflicts.py`, the POST-RUN reading of where K r2's conflicts fell and which births made them: a case's group by the winner's queue and the runner-up's, either way; the rules behind a group on cases built by hand, with the cases each stands at, those that went wrong and those its queue won, in order; K r2 at the others' deflection conflicts on cases built by hand, who decided each arrival, whether right, and whether the queue that won or lost there stood, and no value without a run; the rules that won the errors, by group; gates 1 to 3 passing on K r3's record and failing when one figure moves; a birth being its rule; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, what keeps a rule that matches a point from standing there, the arrivals by the rule governing them, how each pair of the ranking's cases stayed unordered, refused, never tried or installed, what kept the losing queue out of K r2, and every edge of K r3's log tried with its newborn at one end. **No figure of the reading** |
| `test_ranked_drafts.py` | `ranked/drafts.py`, the POST-RUN reading of why one prompt drew different drafts: where two reasonings part, and the median of a count; a first call's prompt being its ticket and its report; a pair's class, the same draft, the same queue, two queues or invalid, with drafts read over the real space, and one extension in other words being the same draft; where a set of pairs part, the counts within each bound, the same text and one reasoning inside the other; how many drafts a prompt's calls drew; two drafts of one queue, an attribute in one draft only and one in both with other conditions; the exception's pairs alone, with a window from where they part; gates 1 to 5 passing on K r3's record and failing when a figure moves; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_refusals.py` | `ranked/refusals.py`, the POST-RUN reading of why the refusals fell where they did: the refusals read off `conflicts.json`'s rows, one for each refused edge at each case; a step's kind, and what closes a cycle at the newborn, its own answer, containment or either, on engines built by hand; the doors, the steps every path passes through, with the birth of a declared one; a refused edge read whole, its side, where its cycle is, its shortest path and the policy's verdict, and one with no path; one run's refusals summed, by group and apart where the cycle is nowhere; gates 1 to 3 passing on K r3's record and failing on a moved verdict, a target the log never refused or a moved edge; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, the rules nested at the newborn a cycle steps through, on a win and on a loss, and the births of the doors' rules and of those nested rules, by queue and by whether each was right at its birth. **No figure of the reading** |
| `test_ranked_billing.py` | `ranked/billing.py`, the POST-RUN reading of why K r2's base decided `H11`'s tickets wrong with one queue standing: a loss's class from what keeps each matching rule of billing out, none matched, declared, containment or mixed; who declared the edges at a declared loss, and its verdict; one run's losses summed by queue, class, who declared and tenth, with the edges and rules at the most losses; every edge the log accepted by the birth that first accepted it, its newborn at one end; gates 1 to 3 on K r3's record, the losses `conflicts.json`'s count, billing standing at none, and a moved log or a missing installer failing them; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes; and, added after the first run, where the rules standing were born and whether any bounds prior tickets, how each rule of billing is kept out, and the rules standing nested in billing's or declared above them, each a subset of what keeps billing out on K r3's record. **No figure of the reading** |
| `test_ranked_twins.py` | `ranked/twins.py`, the POST-RUN reading of one region under two queues: the twin pairs read off a record built by hand over the real space, a copy of another queue a pair and one of the same queue counted apart, and gate 1 failing on a `copy_of` that is not the first copy or on two regions that differ; what bore a rule at a case; the edge between a pair, the newborn above or its twin, installed, refused or not listed, and gate 3 failing on an edge tried at another birth; the region's points by the queue each engine decides there, rung 2's and the ranking's, and the region read in a base built by hand; the arrivals in the region after the newborn's birth, right, wrong or left; gate 1 with teeth on K r2's record; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_copies.py` | `ranked/copies.py`, the POST-RUN reading of copies of the same queue: the copies read off a record built by hand over the real space, a rule of the same queue among the first call's `copies` an original and one of another queue not, and gate 1 failing on an original whose region differs; the rule that erred, nested in the copy or not, and none at a conflict; what each engine decides at one point, rung 2's and the ranking's; each copy at its birth on a record the walk replays, an original that stood or did not and the copy standing, deciding or left in conflict; each copy in a final base built by hand; the replay without the copies, which with nothing left out is the base (gate 3), and a copy left out taking its edges with it; what the copies cost, read off a replay; the part added after the first run, each copy left out alone, where a copy pays and where it costs, its refused edge reopening a conflict its original had lost, the copies' regions, and the copy that gains most and loses most; gate 1 with teeth on K r2's record; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_asked.py` | `ranked/asked.py`, the POST-RUN reading of why L's twins are born at the conflicts it asks about: the conflict twins read off a record built by hand over the real space, a twin born at a conflict one with every twin it has, a twin born at a reported error and a copy of the same queue not; the rules standing at a ticket when it arrived, before the birth there; which queue the newborn named against what stood; each conflict twin read at its ticket, a twin that stood, the newborn's queue another standing or not, right or wrong, and the reasoning's end kept; gates 2 and 3 with teeth, one queue standing, a row that was no conflict, a draft of another queue or region; the conditions of the births by group and their median; the part added after the first run, how each twin was born, a twin's queue standing beside the newborn's or not, and a twin that was a correction; `twins.json`'s pairs born at a conflict; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_sides.py` | `ranked/sides.py`, the POST-RUN reading of why the copies' declared sides closed cycles: one shortest path on engines built by hand, as long as the path helper counts, the lowest-numbered step first on a tie, and none where none is; the originals' order against the other rule on a win and on a loss, repeats, contradicts, both or unordered; what the rules at the copy include; the replay on records built by hand over the real space, a copy's win refused through a rule nested in it that contradicts its original's order and a copy's loss refused through its own win that repeats it, each read where it was tried and every side tallied by its verdict; gates 1, 3 and 4 with teeth; one run read whole, the refused sides summed, the rules at the copy, the doors with their births, the copy that costs most read off `copies.json`'s `alone`, and the rows without the paths' rules; gate 2 with teeth on K r3's record against `copies.json`'s rows; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_losses.py` | `ranked/losses.py`, the POST-RUN reading of whether a copy's losses, tried before its wins, would have been kept: the order a replay tries a birth's edges in, the log's or its rule's losses first, for a copy or for every birth; the replays on a record built by hand over the real space, a copy's loss refused through its own win in the record's order and installed with the copy's losses first, the win refused instead, the conflict's points decided right and the win's points lost; gates 1 and 4 with teeth, in both arms; the sides by birth and side, and what a replay changes of them, for the copies and for the other births; one run read whole, the three replays' bases beside the record's, the points gained and lost by true queue, and the copy that costs most; gate 3 against `sides.json`'s rows, by hand and with teeth on K r3's record; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_lost.py` | `ranked/lost.py`, the POST-RUN reading of why L r2 lost under the copies' losses first: the changed edges between two replays, missing or added, with their kind; where an edge reaches, a missing edge freeing its lower rule where its upper matches and an added edge defeating it, only where the lower rule's queue is not the point's truth, on masks built by hand; the points by kind, any and alone, and those no edge reaches; one run read whole on a record built by hand over the real space, the copy's refused win freeing a rule of another queue at the points the replay loses and its kept loss defeating one at the points it gains, each edge with its verdict, and the win closed by the copy's own loss; gates 2 to 4 with teeth, in both arms; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranked_together.py` | `ranked/together.py`, the POST-RUN reading of why billing's copies declared sides the base could not hold together: the pairs of a birth on engines built by hand, a win and a loss whose lower rule reaches the upper one and none where either closes a cycle alone or the lower rule does not reach the upper, a rule cited on both sides counted apart, each pair once; the doors read off one shortest path, the same as every step tried; what carries a path with the wrong steps or the wrong declared steps taken out, what the round shows, a listed rule's own `beats` and `loses_to` and never a containment, and where the cycle is; one run read whole on a record built by hand over the real space, the copy's win and loss held apart by a declared step its lower rule's own answer installed, both sides right and the step wrong, shown by the round and not without the list, and the named copy's round kept whole; gates 3 and 4 with teeth, gate 4 on K r3's record against `sides.json`'s rows, and gate 5 on fake records; the expectation's clauses at their edges and over nothing; the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_whole_oncall.py` | `whole/oncall.py`, the POST-RUN reading of why v1d cut at the rarest queue's tickets, over `placement/oncall.py`'s reading of each cut: the codebook's anchored patterns, each matched and each refused where a longer word or another phrase would fool it; the quotes of T1 kept with their windows, one inside the last window not kept again, and at most three a call; the development counts recomputed on the smoke run, which gate 5 reads; a first call on a ticket of the queue read on a record built by hand, with its cut, its added condition, its codes, its note and its placement round, and a ticket of another queue left out; the five gates, each failing on its own; the expectation's clauses at their edges and a reading without value; the writer refusing unsigned before it reads or writes; and, added after the first run, each first call's escalation cause and the queue the base had decided. **No figure of the reading** |
| `test_whole_security.py` | `whole/security.py`, the POST-RUN reading of why every v1c base lost a sixth of `SECURITY_INCIDENT`, over `channel/lost.py`'s reading of the queue: the queue's two parts, `H01`'s and `H02`'s, partitioning its points, and a pair that does not; the rules of the queue holding a part whole on a base built by hand; one part read on that base, its ways partitioning it, the keyword's default deciding what no rule of the queue reaches, and its curve; every first call on a ticket of the queue with its class read off the drafts and the conditions it adds, and a ticket of another queue left out; gate 7 failing on a class or a verdict that is not Stage C's; the losing part and the expectation's clauses at their edges; the writer refusing unsigned before it reads or writes; and, added after the first run, the lost points by tier, severity and product. **No figure of the reading** |
| `test_whole_paragraph.py` | `whole/paragraph.py`, the POST-RUN reading of whether the blind paragraph is why the loop's first call cuts: an answer classed as Stage C classes a first-call draft on a real ticket, the governing rule's region whole, a wrong queue and no rule; a group's share over its right-queue answers and the ticket-weighted share; the five gates, each failing on its own; the expectation's clauses at their edges and a group without value; the record's fractions, and its private keys left out; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_halves_hidden.py` | `halves/hidden.py`, the POST-RUN reading of why the hidden half cuts: the codebook's anchored patterns, each matched and each refused where a longer word, another phrase or a distant impasse would fool it; an answer on ticket 1432 read whole and read cut by the first crossing rule, with its note and its declarations; a session's reading keeping only valid answers of the right queue; the development counts recomputed on pass 1, which gate 4 reads; the four gates, each failing on its own; the expectation's clauses at their edges and a clause without value; the record's fractions and `_env`; and the writer refusing unsigned before it reads or writes. **No figure of the reading** |
| `test_ranking_yielding.py` | `ranking/yielding.py`, the POST-RUN reading of which edge of a cycle yields under the model's rankings: the ranking arm with the ranking as an argument, `blind/yielding.py`'s under Stage C's hierarchy and another edge yielding under another, the stated rankings gathered from a session and the median over the asks, the coin's share at or above an arm, the pools, the comparison with a record and its teeth, the expectation's clauses at their edges, and the writer refusing unsigned. **No figure of the plan** |
| `test_writer_lists.py` | that the record-writer table above still mirrors the tree, in both directions, and that every writer hangs its `_env` and only the writers that spend are guarded. It **derives** all of it: the hand lists it replaced under-listed the tree for six days (F1 of the optimizer audit) |
| `test_frontier.py` | the dry-run verification of Step 1 and the memorization floor |
| `test_domain.py` | the corpus: its unique-case count, its duplicate rate and the 8 classes with theirs |
| `test_dsl.py` | the frozen DSL, including the **recorded defect** (CONFLICT is returned before the age tie-break), pinned on purpose |
| `test_shadow.py` | the semantics of the metrics, and that the only escalation trigger is the impasse — never "the answer was incorrect" |
| `test_engine2.py` | bitmasks ≡ `Condition.holds`, and the six verdicts of the edge validator |
| `test_oracle_separation.py` | that no component of the online loop imports the oracle, and that `feedback.py` remains the only module in rung 4 that touches it |
| `test_order_determinism.py` | that the greedy search of rungs 3 and 4 gives the same order under three `PYTHONHASHSEED` values, with a witness confirming that hashing really is randomized |
| `test_proposal_parsing.py` | the parsing of what the proposer returns, in both versions |
| `test_llm_path.py` | the **whole** LLM path, replaying the recorded runs without spending (see below) |
| `test_provenance.py` | the `_env` block, that it does not leak the key, that no JSON writer is left without one, and that the records without one are exactly the thirteen closed by decision, read off the records themselves |
| `test_prose_tables.py` | that a prose table says what the record that owns it says: `STATUS.md`'s scoreboard adds up — totals, the count in its heading, the named lists, the four ratios — and names each row with the verdict its JSON record gives; every FINDINGS' verdict table carries its record's verdicts, thin labels and figures in bold; and every verdict cited in parentheses by the documents that copy them is its record's. It reads tables and row names, never free prose, and each check is shown catching a tampered copy. **No figure is pinned**: it reads both sides |
| `test_record_guard.py` | the guard on the records that cost money: what it refuses, that it aborts **before** spending a call, that the output name no longer collides across `--n`, and that the free records stay unguarded |
| `test_call_record.py` | what a paid call keeps per attempt (generation id, provider, model, both finish reasons, tokens) from a response shaped like OpenRouter's and from the bare double; that the recorder changes no request and no response; that every paid client carries it and every record path keeps it; and that no call site in the tree goes unrecorded without a stated exemption |
| `test_ask_pool.py` | `harness/ask_pool.py`, which asks a session's prompts several at a time. With one worker it writes what `halves/ask.py`'s loop writes, line for line, through the real asker under an SDK double: answers, isolated failures, the breaker, an interrupt and the resume. With several workers it gives the same rows by position, each with its own call's attempts, and never more asks in flight than workers. It also covers the breaker read in the order the asks come back, the drain after a stop, the hold while a worker waits, and that no loop imports it (hard rule 3). **No plan uses it yet** |
| `test_automation.py` | that the hook and the CI workflow are still there and still run what they say they run |
| `test_parallel.py` | the runner that splits the suite, on made-up suites and real processes: that a failure, a failed set-up, a module that cannot be imported, a process that dies and a test that never starts each stop it from saying OK |
| `test_shared_space.py` | that the table of the case space the suite's modules share is, attribute by attribute, the one `rung2/engine2.py` builds, and that what a test writes into its copy reaches no other |

If a *snapshot* test fails, the expected number **is not updated**: you find out
what changed and, if the change is legitimate, you date the erratum in the
corresponding `FINDINGS`. Rungs 3 and 4 are covered by determinism rather than
by snapshot, on purpose: their published figures are those of the code prior to
the tie-break fix and are pending a re-run.

> **[NOTE 2026-10-20] They are no longer pending.** The optimizer audit re-ran
> both rungs, with the tie-break fixed, into new records that carry `_env`
> (August 8 and 13, 2026), and the FINDINGS carry the corrected figures as dated
> errata. The three pre-fix records stay as published, without `_env`, by
> Sergi's decision: *The `_env` block*, below.

### The LLM path, without spending

Of the path that costs money, only the parsing was tested. The rest — building
the request, reading the SDK's response, retrying, validating, inserting the
rule into the base, computing the metrics — is now tested with a **double that
replaces the SDK client, not the proposer**: `OpenRouterProposer` and
`OpenRouterProposer2` run in full and the only thing that does not happen is the
HTTP request.

The responses do not come from a separate script but **from the published record
itself**, so that the replay is the run that produced the figures:

| record | what it reproduces, exactly |
|---|---|
| `results/llm_run.json` | the n=2000 run: every escalation, the rules it produced, the metrics and the raw per-case records |
| `results2/llm_run2_n100.json` | the n=100 run: the same, plus the priority edges with their verdict |

That also yields a figure that is in no record — **what those escalations really
cost in calls**, higher than the escalation count because parse failures are
retried. It lives where it is derived, in the header of
[`tests/doubles.py`](tests/doubles.py), together with the enumeration of which
part of each response is reconstructed verbatim and which part is only the
failure mode: the raw text was never stored.

### Who runs the suite

Nobody has to remember:

```bash
git config core.hooksPath .githooks     # once per clone
```

[`.githooks/pre-commit`](.githooks/pre-commit) runs the suite before every
commit — no venv, no API — and aborts it on failure. It also refuses one shape of
commit before running anything: `PREDICTION.md` or a root `PLAN_*.md` staged
together with any other file. Committing them is not the problem; committing them
*accompanied* is, because a signature that shares a commit with a diagnostic gets
filed under the diagnostic and stops being findable in the log — which is how
Sergi's signature of §0 arrived on 2026-08-13, inside a commit about the
start-budget diagnostic.

The whole hook is skipped with `git commit --no-verify`, guard included, so
"it is only documentation" is no longer the licence it was: what the guard
rejects *is* a documentation commit, and going around it to slip a signature in
accompanied is the one thing the guard exists to stop — there you split the
commit. What survives of that licence is narrower — prose no snapshot covers,
with no plan in the same commit — and it never covers a failing test: the
expected number is not updated and the commit is not forced either.

Which makes the guard a norm and not an enforcement, and it is worth saying
plainly: it catches carelessness — a wildcard in a hurry, the 2026-08-13 case —
and it catches nothing that is trying to get past it, an agent reaching for
`--no-verify` by reflex included. Making it binding would take a server-side
hook or a check in CI, disproportionate for a failure that has happened once and
altered nothing. A guard trusted for more than it can do is worse than no guard.

[`.github/workflows/tests.yml`](.github/workflows/tests.yml) does the same on
every push and every PR — including what was pushed with `--no-verify` — on
**3.10 and 3.12**: the minimum this README declares and the interpreter that
produced the records. And it adds a step the suite cannot do on its own: check,
after running it, that `results*/` is still intact.

**`main` is protected, so changes arrive by pull request.** A GitHub ruleset —
the same one as the rest of the repositories in this account — requires a PR (no
approvals: zero reviewers), forbids force-pushes and deletion, and requires one
status check: **`ci-complete`**. That check is the aggregate job at the end of
the workflow; it depends on the matrix and fails unless every leg succeeded.

**Merge the head CI signed, not the tab you left open.** On 2026-08-13
[PR #7](https://github.com/sergiparpal/adaptive-policy-compilation/pull/7) was
merged with two commits in flight: they did not go in, and for a while `main`
published a Step 3 saying §0 carried no signature when the signature was already
in `main`. **The ruleset cannot catch this and is not meant to** — `ci-complete`
was green on the head that got merged and the required check was satisfied.
Nothing failed; the page was simply older than the branch. It is a race, and the
only thing that catches a race is looking before pressing the button:

```bash
gh pr view <N> --json headRefOid --jq .headRefOid    # what GitHub will merge
git rev-parse origin/<branch>                        # what is on the branch
```

If the two differ, the page is stale: reload it and read the diff again. That
comparison needs both halves, so whoever pushed the branch says which SHA they
pushed, and it is the last line of the report.

The aggregation is the point. Requiring `suite (3.10)` directly would work until
the floor moves, and then the ruleset would be waiting forever for a check that
no longer exists — an unsatisfiable required check blocks every merge without
failing anything. For the same reason the job name is load-bearing: renaming
`ci-complete` without touching the ruleset blocks every merge, in silence. Half
of that decision lives in the repository settings and the other half in the
workflow, so `tests/test_automation.py` pins the half that is versioned.

The actions are pinned to the **full SHA** with their version in a comment
alongside, never to a tag: a tag can be repointed by its owner at other code, a
commit cannot. It is the convention of the rest of the repositories in this
account. To bump one, resolve the new tag to its commit —
`gh api repos/actions/checkout/commits/vX.Y.Z --jq .sha` — and change SHA and
comment together; there is a test that checks they travel together.

Every job carries a `timeout-minutes`, the suite's twenty: it is not a speed
target, it is what turns a hung job into a failure instead of six hours of
runner. It was ten while the suite finished in seconds, and on 2026-11-20 ten
minutes cancelled a job whose tests had passed; the workflow's comment dates the
move. On 2026-12-28 its slowest job took fifteen, and the suite was split across
the runner's CPUs instead of moving the cap again. And superseded runs are
cancelled… **except on `main`**. Here commits go
straight to `main` and the workflow status is the only record that a given
commit passed the suite; with a plain `cancel-in-progress: true`, pushing three
commits in a row leaves the first two *cancelled* forever — they did not fail,
they simply never got to answer.

And since a pinned SHA **does not age noisily** — it sits still and silent —
[`.github/dependabot.yml`](.github/dependabot.yml) proposes the bump every week.
It watches the actions and **not** `pip`, on purpose: the `openai` pin and the
lock's transitive closure are not an outdated dependency, they are the
provenance of the environment that produced the records, and a weekly PR
proposing to bump them would train the habit of merging without looking.

[`.github/workflows/distiller.yml`](.github/workflows/distiller.yml) runs the
[Distiller](https://github.com/sergiparpal/distiller), pinned to one commit,
**in shadow**. On every push to `main`, once a day and on demand, its
`coverage-at-m` job runs the suite under pytest with per-test coverage and keeps
the data file as the artifact `coverage-at-m-<sha>`. On every PR, its `shadow`
job runs the whole suite under pytest, takes as M the first commit, walking back
from the merge-base, with such an artifact from a run of this repository on the
base branch, runs `distiller evaluate` over both and keeps its record as an
artifact. It blocks nothing: neither job is part of `ci-complete`, and a failing
test never turns it red, because the verdict on the suite is still `tests.yml`'s;
only a failure of its own instrument does. pytest is installed there and nowhere
else, so the suite itself still runs on the standard library. Its floor and the
script that picks M are in [`.github/distiller/`](.github/distiller/).

### The `_env` block

Each results JSON opens with the provenance of the figure:

```json
"_env": {
  "recorded_at": "2026-08-07T14:38:14Z",
  "python": "3.12.3",
  "openai": null,
  "platform": "Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.39",
  "pythonhashseed": null,
  "git_commit": "97cabc1f…",
  "git_dirty": false,
  "code_dirty": false,
  "code_digest": "7ef0ec6d89ec4d85",
  "seed": 17
}
```

`pythonhashseed: null` means **unset**, that is, random: it is information, not
the absence of it — any figure sensitive to the iteration order of a `set`
produced that way is suspect by construction, which is exactly what happened to
the greedy search of rungs 3 and 4. `code_digest` is a sha256 of the code that
produces figures (`harness/`, `rung2..4/`, `run_experiment.py`; the tests are
left out), so it identifies the version even if the tree is dirty or there is no
git.

**The digests recorded before August 19, 2026 cannot be reproduced, and no
figure of theirs changed.** That day the packages `peldano2/`, `peldano3/` and
`peldano4/` were renamed to `rung2/`, `rung3/` and `rung4/`. `code_digest`
hashes each file's relative path along with its content, so renaming the
directories moves every digest without touching a single number: the records
above keep the digest of the layout they were produced under, and re-running any
of them today reproduces its figures and prints a different digest. A digest
mismatch across that date is the rename, not a figure that stopped reproducing;
across any other date it is what it has always been.

**There are two dirty flags and they are not redundant.** `code_dirty` is the
one that decides whether `git_commit` identifies what ran: with `false`, that
commit **is** the code. `git_dirty` covers everything else in the tree, and
everything else is not always harmless — `learned_subsumption`, `compare_runs`
and `note_audit` read records from `results*/` **as input**, so a modified and
uncommitted JSON also breaks traceability without touching a line of code. That
is why the broad flag was not narrowed: it was split in two (August 7, 2026,
while re-running six records back to back and discovering that each script
dirtied the tree for the next one with its own output; see
[`results2/RECORD_NOTES.md`](results2/RECORD_NOTES.md)).

The field appears in each file when that figure is re-run, so carrying it or not
splits the records today into two groups:

| they carry it | still without it, and why |
|---|---|
| `frontier.json`, `subsumption.json`, `learned_subsumption.json`, `ceiling2.json`, `comparison.json`, `note_audit.json` — re-run on August 7, 2026, identical content | `llm_run.json`, `llm_run_n100_smoke.json` and the 8 `llm_run2_*.json` runs: reproducing them **costs money** and they do not come out the same (the proposer is not deterministic at `temperature 0`) |
| | `order_search.json`, `budget_and_balance.json`, `sweep.json`: they are free and deterministic, but re-running them **does move digits** (the tie-break fix) and it is deferred to be done together with the serious optimizer |

Put another way: what is still missing `_env` is exactly what cannot be
reproduced for free or what must not be reproduced yet.

> **[NOTE 2026-10-20] The right-hand column is closed, by Sergi's decision:
> those thirteen records will never carry `_env`, and every other record
> does.** A paid record run again would be another record, not this one with a
> block, and the three free ones run again would move their digits; they are
> kept as published beside the audit's `_ls` records. `tests/test_provenance.py`
> pins the list in both directions. The reasons are in [`IDEAS.md`](IDEAS.md),
> *Technical debt*.

---

## Rung 1

Static world · realizable hidden policy · **pure shadow** (no rule is ever
activated).

The single objective of this rung: **measure the reuse rate and the silent error**
of the rules an LLM writes. Nothing else. If reuse comes out low, the
architecture does not hold up and we stop.

**That objective was not met.** The run was voided by the engine ceiling before
reuse was interpretable, and it still has not been measured cleanly. What was
established is in the four records above.

> **[NOTE 2026-09-30] It has been measured since, on rung 2's engine**, by
> [`PLAN_REUSE.md`](PLAN_REUSE.md): three runs at this rung's horizon, with the two
> error axes kept apart. The rules are reused, and most of their errors are born
> with them. Part of what escalated was still conflict, so the reading carries
> this rung's caveat. The figures are in
> [`results_reuse/FINDINGS_REUSE.md`](results_reuse/FINDINGS_REUSE.md), which owns
> them, and [`STATUS.md`](STATUS.md), which indexes them. None is copied here.

---

## Frozen specification

**Case** — 8 attributes, sampled with a long-tail distribution:

| attribute | domain |
|---|---|
| `has_security_keyword` | bool (3% True) |
| `severity` | 1..4 (1=critical, 5%) |
| `customer_tier` | free / pro / business / enterprise (50/30/15/5) |
| `product` | dashboard / billing / api / mobile / integrations |
| `channel` | portal / email / chat / phone (phone 5%) |
| `prior_tickets_30d` | 0..20, truncated geometric |
| `off_hours` | bool (28%) |
| `language` | en / es / pt / de / fr |

**Actions** — 8 queues: `T1_GENERAL`, `T2_TECHNICAL`, `T3_ENGINEERING`,
`BILLING_SPECIALIST`, `SECURITY_INCIDENT`, `ACCOUNT_MANAGER`,
`ONCALL_ESCALATION`, `SELF_SERVICE_DEFLECT`.

**Hidden policy** — 29 rules prioritized into 8 layers (security overrides →
SLO/on-call → billing → churn risk → product → language/staffing → deflection →
defaults). First match wins. A hierarchical structure with real exceptions, not
independent rules.

**Expressible in the DSL, NOT executable by the engine.** The distinction was
verified on August 5, 2026 and is central to reading everything else:

- **Representation: correct.** Verified exhaustively over the **134,400
  combinations of the case space** that the 29 rules written in the DSL are
  equivalent to their original predicates, and that evaluating them with "first
  match wins" reproduces `true_action` exactly. The DSL loses nothing.
- **Execution: broken.** With those same 29 rules loaded into `RuleEngine` and no
  LLM involved, the engine gets a large fraction of the corpus wrong and declares
  CONFLICT on a quarter of it — the figures are in [`STATUS.md`](STATUS.md) and
  the record is [`results/FINDINGS.md`](results/FINDINGS.md). Specificity-based
  arbitration cannot execute a policy prioritized by layers: in this policy,
  priority and number of conditions are nearly orthogonal.

The "rung 1 condition" (realizable hidden policy) holds at the level of
representation and fails at the level of execution. Reproducible for free with
`python3 -m harness.ceiling_check`.

**Rule schema** — the proposer never emits code:

```json
{"action": "T3_ENGINEERING",
 "conditions": [{"attr": "product", "op": "eq", "value": "api"},
                {"attr": "severity", "op": "lte", "value": 2}],
 "note": "..."}
```

Operators: `eq`, `neq`, `lte`, `gte`, `in`. `lte`/`gte` only over `severity` and
`prior_tickets_30d`.

**Engine** — three outcomes: `ACTION`, `IMPASSE` (coverage), `CONFLICT`
(logical). Conflicts resolved by specificity; a tie with different actions →
escalation.

**Escalation trigger** — *only* a coverage impasse or a conflict. **Never** "the
answer was incorrect". That restriction is what makes the silent error
measurable.

---

## Invariants of the experiment

1. **Oracle separation.** `hidden_policy.py` labels the record. Neither the
   engine nor the proposer ever consults it.
2. **Pure shadow.** No rule is activated. Tickets are independent, so the shadow
   is exact, not an approximation.
3. **The proposer does not touch the base.** It emits a payload; a deterministic
   validator accepts or rejects it.
4. **Fixed corpus.** Seed 17. It is not regenerated between variants.

---

## Step 0 is mandatory and blocking

```bash
python3 -m harness.ceiling_check
```

Loads the true hidden policy into the engine and measures its accuracy with no
LLM involved. If the engine cannot execute the correct policy, no measurement
over learned rules means anything. Until it gives ~100%, any LLM run is voided
in advance — which is what happened to the run of August 5, 2026 (see
[`PREDICTION.md`](PREDICTION.md)).

It costs zero API calls and is re-run after **any** change to the DSL, to the
arbitration or to the hidden policy.

**Part of what that ceiling counts as a conflict is an encoding artifact, and
since 2026-08-29 a control says how much.** The catch-all is `lambda c: True`, the
schema requires at least one condition, so it is written `severity gte 1` and the
engine counts it as specific — it ties with every single-condition layer rule
instead of yielding.

```bash
python3 -m harness.default_rule_control
```

Same ceiling, same criterion, the catch-all at its true rank; both surfaces; and
the published row is a **blocking gate** rather than a row, so it cannot move
quietly. The ranking it uses reads only `DOMAINS` and the rule — no layer order,
no oracle — which is what makes it a control on the encoding rather than a
criterion handed the answer. **It does not lift STOP 0.** Its figures are owned by
[`results/FINDINGS_DEFAULT_RULE.md`](results/FINDINGS_DEFAULT_RULE.md) and indexed
in [`STATUS.md`](STATUS.md).

---

## Getting started (5 minutes)

Requires **Python 3.10+**. Check with `python3 --version`.

Everything that does not call the LLM — the ceilings, `frontier` and rungs 2, 3
and 4 — works **with the standard library alone**. The venv is needed only for
the real proposer.

```bash
git clone https://github.com/sergiparpal/adaptive-policy-compilation.git
cd adaptive-policy-compilation

# 0. MANDATORY, and before anything else: the engine ceiling. 0 API calls.
#    If it does not give ~100%, STOP: nothing that follows will be interpretable.
python3 -m harness.ceiling_check

# 1. Check that everything works WITHOUT spending anything
python3 -m tests.parallel
python3 run_experiment.py frontier

# 1b. Make the suite run by itself before every commit. Once per clone.
git config core.hooksPath .githooks

# 2. Virtual environment and SDK installation.
#    CAREFUL: on Debian/Ubuntu a global `pip install` fails with
#    "externally-managed-environment" (PEP 668). The venv avoids it, and it is
#    also in .gitignore, so it does not dirty the repo.
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# 3. Key from openrouter.ai -> Keys. It goes in the environment, NEVER in a file
#    in the repo. If you export it in another terminal, the process will not
#    inherit it.
export OPENROUTER_API_KEY=sk-or-...        # Windows: set OPENROUTER_API_KEY=...

# 4. (optional) look up the exact slug of a model
.venv/bin/python run_experiment.py models deepseek

# 5. Smoke test first: see real rules and validate the parsing
#    -> results/llm_run_n100.json
.venv/bin/python run_experiment.py llm --n 100

# 6. Fill in PREDICTION.md, and only then the full run
#    -> results/llm_run_n2000.json. It does NOT touch results/llm_run.json,
#    which is the closed record of rung 1 and the input of rungs 3 and 4.
.venv/bin/python run_experiment.py llm --n 2000
```

**Environment in which the published results were produced:** recorded per file,
in the `_env` block each results JSON has carried since August 7, 2026 — Python,
`openai`, platform and commit, alongside the figure they produced.
`requirements.txt` pins that exact `openai` version and `requirements.lock.txt`
stores the full transitive closure; to rebuild the environment to the digit,
install the lock instead of `requirements.txt`.

**Default provider: OpenRouter.** Default model `deepseek/deepseek-v4-flash`.
Alternatives (all of them need the venv, because they call the LLM):

```bash
.venv/bin/python run_experiment.py llm --model openai/gpt-5.6-luna
.venv/bin/python run_experiment.py llm --model deepseek/deepseek-v4-flash-0731   # pinned revision
.venv/bin/python run_experiment.py llm --provider anthropic --model claude-haiku-4-5-20251001
```

With `--provider anthropic` you would additionally need the `anthropic` package
— which `requirements.txt` leaves commented out — and `ANTHROPIC_API_KEY`
instead of the OpenRouter one.

Having the proposer NOT be Claude is preferable: the harness and the hidden
policy were written by Claude, and it is better for the proposer to come from
another family.

**Cost.** Only escalations cost a call. With V4 Flash at around $0.09/$0.18 per
million tokens and a few hundred escalations at ~1,100 input tokens and ~200
output tokens, the full run costs cents. Verify it with `--n 100`.

**Duration.** The loop is **strictly sequential** and cannot be parallelized:
each new rule changes whether the next case escalates or not. Count on a few
minutes for 2000 cases, not seconds.

**Robustness.** Cheap models return dirty JSON. The parser tolerates markdown
fences, preambles and epilogues; unrecoverable failures are counted in
`failed_proposals` and invalid schemas in `rejected_rules`, without aborting the
run. If those two numbers come out high, the problem is the prompt, not the
architecture.

**Determinism: there is none.** The corpus is deterministic (seed 17), but the
proposer is not, not even at `temperature 0`. Verified on August 5, 2026: same
prompt, same case, same seed, and the rules born from the first cases differ
between the n=100 run and the n=2000 one. Two consequences:

- **the smoke test is not a prefix of the full run** — do not extrapolate from
  one to the other;
- **a comparison between models does not have the model as its only variable**
  unless several sampling seeds are averaged per model.

---

## How to read the frontier

The `keep_k` mocks do not "generalize": **they partition the case space into a
grid** by fixing the k most informative attributes with `eq`. They are therefore
a semantic cache parameterized by granularity — the mandatory baseline, already
included.

The LLM has an advantage the mocks do not have: it can use `lte`, `gte`, `in`
and choose thresholds.

> **[NOTE 2026-10-10] And the mocks have one the LLM does not: they are handed
> the right queue.** `run_shadow` passes every proposer the truth; the mocks
> return it, and the LLM drops it and decides the queue itself, which
> `tests/test_llm_path.py` pins. So the frontier fixes the action and measures
> scope alone — deliberately, as `harness/proposers.py` declares — and the
> semantic cache of `harness/cache_baseline.py` is handed the truth the same way.
> No baseline here competes for the decision with the information the LLM had.
> What that did to the ILP comparison is §5's erratum of
> [`results_ilp/FINDINGS_ILP.md`](results_ilp/FINDINGS_ILP.md).

**The frontier is NOT a region to beat.** It was in the original specification;
the ceiling verification (Step 0) invalidated it as a reference, and the
threshold that used to be set here is withdrawn:

- **The mocks are structurally immune to the engine's defect.** All the rules of
  `keep_k(k)` have exactly k conditions. With uniform specificity, arbitration
  can never invert priorities, and the tie-break falls to `born_at`, which is the
  correct semantics. The hidden policy, by contrast, mixes rules of 1 to 3
  conditions in which the *less* specific rule usually has *more* priority —
  exactly the case arbitration resolves backwards.
- **`keep_k(k=4)` scores better than the true policy under this engine**, on both
  silent error and end-to-end accuracy — the comparison is in
  [`results/FINDINGS.md`](results/FINDINGS.md), route 1. A crude grid beats the
  oracle, and not by being a better policy: by not suffering the priority
  inversions arbitration imposes.

That is: the "region to beat" was **above the ceiling of the system itself**.
Measuring against it would have measured the mock's immunity to the defect, not
the proposer's inductive capacity. No new threshold is set until Step 0 gives
~100%.

The `frontier` figures remain reproducible and serve to check that nothing got
corrupted in copying. They are not usable as a quality reference.

Reference: the majority-class rate is in `results/frontier.json`, next to the
mocks it is there to situate. Hidden policy: 29 rules.

---

## Before running `llm`: fill in PREDICTION.md

This is not ceremony. Without a threshold written in advance, any result is
going to look promising.

---

## What was deliberately NOT here in rung 1

Concept drift, regret against the best representable policy, ILP as a
competitor, empirical impasse detectors, partial feedback, ASP, activation,
versioning, rollback.

Of that list, **partial feedback happened**: rung 4 implemented it as a channel
parameterized by coverage, asymmetry, delay and noise. The rest is still
undone, including **ILP as a competitor**, which was specified as Step B of
rung 3 and never run.

> **[NOTE 2026-10-05] ILP as a competitor has been run since**, on August 30,
> 2026, pre-registered as [`PLAN_ILP.md`](PLAN_ILP.md). Its figures are in
> [`results_ilp/FINDINGS_ILP.md`](results_ilp/FINDINGS_ILP.md), which owns them,
> and [`STATUS.md`](STATUS.md), which indexes them. None is copied here. The
> paragraph above went on saying *never run* for five weeks after.
>
> **[NOTE 2026-12-28] Concept drift has been run since, in part**: for an edit
> with no model, in [`PLAN_DRIFT.md`](PLAN_DRIFT.md). The loop has not met a
> policy that changes.
>
> **[NOTE 2026-12-28, later] And for a model that repairs a list**, in
> [`PLAN_MODEL_DRIFT.md`](PLAN_MODEL_DRIFT.md). The loop still has not.

(Rung 2 added **declared priority**, which was not on this list because in
rung 1 it had not yet been identified as the missing piece.)

Everything open is in [`IDEAS.md`](IDEAS.md), together with what the four rungs
opened and did not resolve.

---

## Repository structure

The modules use relative imports, so **each package must keep its folder**. If
the files end up flat you will see
`ModuleNotFoundError: No module named 'harness'`.

```
adaptive-policy-compilation/
├── run_experiment.py        rung 1 CLI (frontier · llm · models)
├── requirements.txt         `openai` pinned, for the real proposer, and `anthropic`, for one plan's model
├── requirements.lock.txt    transitive closure of the records' environment
├── README.md  CLAUDE.md  IDEAS.md  STATUS.md  LICENSE  .gitignore
├── PREDICTION.md  PLAN_*.md   signed plans — each travels alone in its commit
├── ARBITRATION_REPORT.md    three readings of the records; they own no figure —
├── CHAT_SUMMARY.md          see *Three documents that read the records*, above
├── EXTERNAL_REVIEW.md       the 2026-08-29 review from outside, adjudicated
├── PAIRWISE_WRITEUP.md      the P and B threads as one result; owns no figure
├── LOOP_WRITEUP.md          the U to GL threads as one result; owns no figure
│
├── harness/                 RUNG 1 — frozen spec and original engine
│   ├── domain.py            case, actions, corpus (seed 17)          [FROZEN]
│   ├── hidden_policy.py     the 29 rules in 8 layers · the ORACLE    [FROZEN]
│   ├── dsl.py               rule schema and RuleEngine               [FROZEN]
│   ├── shadow.py            shadow loop and metrics                  [FROZEN]
│   ├── cache_baseline.py    semantic cache baseline                  [FROZEN]
│   ├── proposers.py         keep_k/random_k mocks and LLM proposers
│   ├── provenance.py        the `_env` block attached to every JSON
│   ├── record_guard.py      refusal to overwrite the records that cost money
│   ├── call_record.py       what each paid call says about itself, per attempt
│   ├── ask_pool.py          a session's asks, several at a time; no plan uses it yet
│   ├── ceiling_check.py     STEP 0 · ceiling of the specificity engine
│   ├── default_rule_control.py  the same ceiling with the catch-all at its rank
│   ├── subsumption_check.py partial order by semantic subsumption
│   └── learned_subsumption.py  the same criterion over the learned base
│
├── rung2/                hybrid engine: subsumption + declared priority
│   ├── engine2.py           two-level arbitration
│   ├── hidden_priority.py   the 29 rules with their minimal edges
│   ├── ceiling_check2.py    STEP 0 of rung 2 (gives 100%)
│   ├── ceiling_check2_space.py  the same, over the 134,400 combinations
│   ├── proposers2.py        v1/v2 prompts and bounded neighbourhood
│   ├── shadow2.py  run2.py  compare_runs.py  note_audit.py
│   │                        —— pairwise judgement ——
│   ├── pair_benchmark.py    the 199 labelled pairs, with witnesses
│   ├── pair_judgement.py    the pairwise question · THE ONLY MODULE THAT SPENDS
│   ├── pair_judgement_baselines.py  what the stage C rate is made of
│   └── pair_sample_1600.py  the nested 1,600-pair sample, gated before it spends
│
├── rung3/                order by search over the corpus, no LLM
│   ├── order_search.py      coverage bound, greedy search, split
│   ├── budget_and_balance.py  label budget and balanced greedy
│   │                        —— the audited optimizer ——
│   ├── local_search.py      move/swap, multi-start · the DECLARED optimizer
│   ├── optimizer_check.py   its ceiling, against a known optimum
│   ├── optimizer_check_wt.py  the same for the class-weighted objective
│   ├── order_search_ls.py   rung 3 redone with it
│   ├── budget_and_balance_ls.py  the label curve redone with it
│   │                        —— orders compared AS orders ——
│   ├── order_metrics.py     what an order decides; behavioural distance
│   ├── order_metrics_run.py  regenerates the end orders and gates them
│   ├── order_metrics_corpus.py  the same, over the arrival distribution
│   ├── order_metrics_touched.py  the space restricted to points the corpus hits
│   ├── order_metrics_rules.py  arrival concentration at the rule level
│   ├── rank_transfer.py     joins the space and corpus records
│   ├── territory_holders.py  which rules ever win a case
│   │                        —— pairwise judgement ——
│   ├── floor_by_pool.py     what a no-search order scores, both pools
│   ├── queue_hierarchy_floor.py  what a ranking of the 8 queues alone scores
│   ├── declared_order.py    the three scorings of stage D, and the control
│   ├── edge_direction.py    is the declared direction right, and does it help
│   ├── edge_budget.py       does the channel pay with more edges
│   │                        —— the proposer at 1,600 ——
│   ├── edge_sides.py        what each side of the queue-ranking split buys
│   ├── mfas_compilation.py  the answers or the compilation? same edges, fewer lost
│   ├── edge_dropping.py     does deliberate dropping beat chance
│   ├── answer_asymmetry.py  the a/b asymmetry, and the position effect
│   ├── filter_headroom.py   how much any selection of the edges could have shown
│   ├── filter_space.py      the same selections, scored over the space
│   ├── identical_rules.py   rules written twice, with two queues
│   └── copy_births.py       why rung 1's loop wrote them again
│
├── sensitivity/          A · a family of synthetic manuals, swept by ρ
│   ├── generator.py         counts permuted, bodies drawn from the manual's own
│   ├── measure.py           the evaluation path, both surfaces, both encodings
│   ├── generator_check.py   A-g1..A-g4 · blocking, and it killed the first family
│   └── sweep.py             the five signed rows, gated on PLAN_SENSITIVITY.md
│
├── ilp/                  I · a symbolic inducer, as a competitor with no LLM
│   ├── language.py          the 224 declared conditions
│   ├── instances.py         the four instances and the two training sets
│   ├── induce.py            sequential covering · standard library only
│   ├── asp_encoding.py      the clingo encoding I-g1 killed, kept reproducible
│   ├── induce_check.py      I-g1..I-g4 · blocking
│   ├── compare.py           the four rows, gated on PLAN_ILP.md
│   ├── labels.py            POST-HOC · who had the labels: the proposer chose, the inducer was handed
│   ├── margin.py            POST-RUN · the inducer's margin, split between the test cases it saw labelled and the rest
│   └── chosen.py            POST-RUN · the control: the inducer on the queues the proposer chose
│
├── fidelity/             F · the model re-asked on the cases its rules decided
│   ├── plan.py              the gate and §10's constants; §0's five lines
│   ├── replay.py            a Stage B record rebuilt case by case · F-g2
│   ├── prompts.py           birth, B and ticket-only prompts, rung 2's own
│   ├── sample.py            Stage A · F-g1..F-g3, the draw, the free readout
│   ├── ask.py               Stage B · the calls · spends
│   └── score.py             Stage C · the five rows, gated on PLAN_FIDELITY.md
│
├── screen/               V · the model asked with the ticket alone on decisions its rules made
│   ├── plan.py              the gate and §10's constants; §0's lines
│   ├── sample.py            Stage A · V-g1..V-g3, the populations, the free readout
│   ├── ask.py               Stage B · the calls, each attempt's finish_reason · spends
│   └── score.py             Stage C · V-a to V-d and V-e, gated on PLAN_SCREEN.md
│
├── bound/                H · how much of the residue under the coverage bound is slack
│   ├── plan.py              the gate and §8's constants; §0's lines
│   ├── certificate.py       the argument, the finder, verify, brute force
│   ├── instances.py         the twelve instances and what the records publish
│   ├── gates.py             H-g1..H-g4 · blocking, run before any write
│   └── score.py             the stage · H-a to H-d, the readings of H-e
│
├── ranking/              M · the ranking of the queues, asked of the model
│   ├── plan.py              the gate and §10's constants; three of §0's lines read
│   ├── question.py          the question, the twelve presentations, validity · M-g2
│   ├── instrument.py        the cells, a score, predicts, the revealed ranking
│   ├── gates.py             M-g1..M-g4 · blocking, run before any write
│   ├── sample.py            Stage A · the presentations, the free readout
│   ├── ask.py               Stage B · the calls, each attempt kept · spends
│   ├── score.py             Stage C · M-a to M-e and M-f, gated on PLAN_RANKING.md
│   └── yielding.py          POST-RUN · which edge of a cycle yields, under its rankings
│
├── students/             T · what the proposer's rules buy over a learner fitted to its answers
│   ├── plan.py              the gate and §10's constants; §0's lines
│   ├── material.py          the answers by set, their reach, the truth's route
│   ├── tree.py              the pruned tree, and its leaves as DSL rules
│   ├── logistic.py          the logistic regression, L-BFGS
│   ├── cache.py             the cache's retrieval over the answers, and its masks
│   ├── rules.py             the rules' side: arrival, rung 1's engine, the search, the bases
│   ├── gates.py             T-g1..T-g4 · blocking, run before any write
│   ├── score.py             the stage · T-a to T-e, the readings of T-f
│   └── readings.py          POST-RUN · the three readings the stage left open
│
├── escalations/          J · what a reviewer's labels at the escalations buy the order
│   ├── plan.py              the gate and §9's constants; §1's material and §0's lines
│   ├── selections.py        the 316 escalations and the three rules that choose; no truth
│   ├── instrument.py        the audit's label-budget search, on a given labelled set
│   ├── gates.py             J-g1..J-g4 · blocking, run before any write
│   └── score.py             the stage · J-a to J-e, the readings of J-f
│
├── spotcheck/            N · what a random audit of the decisions buys beside the escalations
│   ├── plan.py              the gate and §9's constants; §1's material, the draws' make-up, §0's lines
│   ├── selections.py        the 689 decisions, the nested draws, the two arms; no truth
│   ├── gates.py             N-g1..N-g4 · blocking, run before any write
│   ├── score.py             the stage · N-a to N-e, the readings of N-f
│   └── readings.py          POST-RUN · which tickets teach T3_ENGINEERING
│
├── unreached/            Z · what the rules no label reaches hold, and what deferring them buys
│   ├── plan.py              the gate and §9's constants; §1's material, the table of the 25, §0's lines
│   ├── moves.py             reach, the front move, the back move, the coin, copies; no truth
│   ├── gates.py             Z-g1..Z-g4 · blocking, run before any write
│   ├── score.py             the stage · Z-a to Z-e, the readings of Z-f
│   └── keyword_half.py      POST-RUN · what the keyword holds over the space
│
├── manual/               G · the policy, given to the proposer at three levels
│   ├── plan.py              the gate and §11's constants; §0's lines as fractions
│   ├── texts/               catalogue.txt, prose.txt, rules.txt · §5, frozen
│   ├── levels.py            the texts and their digests · the proposer's path
│   ├── prompts.py           the loop's prompt and the compile question · the proposer's path
│   ├── compile.py           a compile answer, installed into rung 2 · the proposer's path
│   ├── instrument.py        the scorers of §0, called from rung 2, 3 and the closed threads
│   ├── gates.py             G-g1..G-g4 · blocking; level 3 rebuilt from HIDDEN_DSL
│   ├── sample.py            Stage A · the design and the references
│   ├── ask.py               Stage B1 · the manual compiled once · spends
│   ├── run.py               Stage B2 · the loop with the manual · spends
│   ├── score.py             Stage C · G-a to G-f and G-g, gated on PLAN_MANUAL.md
│   ├── readings.py          POST-RUN · the crossing, level 3's dropped declarations, the class under the prose
│   ├── after_readings.py    POST-RUN, after it · the crossing on K-a's own surface, and the keyword rule by rule
│   └── notes.py             POST-RUN · the proposer's notes, coded on a codebook frozen on the first runs
│
├── apply/                X · the rules applied ticket by ticket, with and without the screen
│   ├── plan.py              the gate and §10's constants; §0's lines as fractions
│   ├── population.py        the decisions and the tickets, rebuilt from PLAN_MANUAL.md's loop records
│   ├── prompts.py           both arms' prompts and the plurality · the proposer's path
│   ├── gates.py             X-g1..X-g4 · blocking
│   ├── sample.py            Stage A · the design and the references
│   ├── ask.py               Stage B · the two passes · spends · the proposer's path
│   ├── score.py             Stage C · X-a to X-f and X-g, gated on PLAN_APPLY.md
│   └── providers.py         POST-RUN · each row within one provider's answers, and the asks two at a time
│
├── queue_alone/          QA · the queue asked alone, with and without a rule to write
│   ├── plan.py              the gate and §10's constants; §2.3's pin; §0's lines as fractions
│   ├── prompts.py           the three arms' prompts, §5.1's texts · the proposer's path
│   ├── population.py        the prompts and the sessions, on PLAN_APPLY.md's population
│   ├── rules.py             the 29 rules read from level 3's text, for QA-g1 and §5.6
│   ├── gates.py             QA-g1..QA-g4 · blocking
│   ├── sample.py            Stage A · the design and the references
│   ├── ask.py               Stage B · the smoke run and the two passes · spends · the proposer's path
│   ├── score.py             Stage C · QA-a to QA-f and QA-g, gated on PLAN_QUEUE_ALONE.md
│   └── orders.py            POST-RUN · where the order errors go: the next matching rule
│
├── first_match/          FM · the first match, asked by name and with reasoning on
│   ├── plan.py              the gate and §10's constants; each arm's settings; §0's lines as fractions
│   ├── prompts.py           the three arms' prompts, §5.1's line, the rule an answer names · the proposer's path
│   ├── population.py        the prompts and the sessions, on PLAN_QUEUE_ALONE.md's level-3 plain prompts
│   ├── gates.py             FM-g1..FM-g4 · blocking
│   ├── sample.py            Stage A · the design and the references
│   ├── ask.py               Stage B · the smoke run and the two passes · spends · the proposer's path
│   └── score.py             Stage C · FM-a to FM-f and FM-g, gated on PLAN_FIRST_MATCH.md
│
├── reasoned_rule/        RR · the rule written with reasoning on
│   ├── plan.py              the gate and §10's constants, imported from first_match/; each arm's settings
│   ├── prompts.py           the four arms' prompts, every one a closed plan's · the proposer's path
│   ├── population.py        the prompts and the sessions, on PLAN_QUEUE_ALONE.md's level-3 prompts
│   ├── gates.py             RR-g1..RR-g4 · blocking
│   ├── sample.py            Stage A · the design and the references
│   ├── ask.py               Stage B · the smoke run and the two passes · spends · the proposer's path
│   ├── shape.py             the rules written, read alone over the space against the list's first match
│   └── score.py             Stage C · RR-a to RR-d and RR-e, gated on PLAN_REASONED_RULE.md
│
├── reasoned_loop/        RL · the loop with reasoning on
│   ├── plan.py              the gate and §11's constants, imported from first_match/; §0's lines
│   ├── protocol.py          v1b's texts and messages, the proposer over first_match/'s asker · the proposer's path
│   ├── loop.py              the loop under both triggers: the blind draft and the placement round · the proposer's path
│   ├── references.py        the transcriber, the hidden policy through v1b's path, the tickets
│   ├── gates.py             RL-g1..RL-g4 · blocking
│   ├── sample.py            Stage A · the references
│   ├── run.py               Stage B · the smoke run and the six runs · spends · resumes · the proposer's path
│   ├── score.py             Stage C · RL-a to RL-g and RL-h, gated on PLAN_REASONED_LOOP.md
│   ├── decided.py           POST-RUN · each placed edge beside the points it decides
│   ├── unplaced.py          POST-RUN · where the unplaced answers come from, on a frozen codebook
│   └── governed.py          POST-RUN · each placed pair's region by when third rules came to govern it
│
├── channel/              CH · half the errors reported
│   ├── plan.py              the gate, §11's constants imported from reasoned_loop/, the draws; §0's lines
│   ├── loop.py              the loop with a coverage, calling reasoned_loop/'s escalation · the proposer's path
│   ├── references.py        the transcriber under every draw and trigger, and the supply table
│   ├── gates.py             CH-g1..CH-g4 · blocking
│   ├── sample.py            Stage A · the references
│   ├── run.py               Stage B · the smoke run and the six runs · spends · resumes · the proposer's path
│   ├── score.py             Stage C · CH-a to CH-f and CH-g, gated on PLAN_CHANNEL.md
│   ├── lost.py              POST-RUN · why c r1 lost SECURITY_INCIDENT: every lost point by what lost it
│   └── oncall.py            POST-RUN · why c r2 recalled less ONCALL_ESCALATION than its draws allow
│
├── placement/            PL · the placement round that lists only what the engine can still order
│   ├── plan.py              the gate, §11's constants, the pins and the draws imported from channel/; §0's lines
│   ├── protocol.py          v1c's list, its round and the pinned asker · the proposer's path
│   ├── loop.py              the loop under either round, at channel/'s coverage · the proposer's path
│   ├── references.py        the drafting reading, the transcriber under every round and draw, the bridge's tickets
│   ├── gates.py             PL-g1..PL-g4 · blocking
│   ├── sample.py            Stage A · the references
│   ├── run.py               Stage B · the smoke run, the bridge and the six runs · spends · resumes · the proposer's path
│   ├── score.py             Stage C · PL-a to PL-f and PL-g, gated on PLAN_PLACEMENT.md
│   ├── oncall.py            POST-RUN · why the runs under run 3's draws lost ONCALL_ESCALATION
│   ├── provider.py          POST-RUN · whether the cut is the provider's: the bridge at the queue's tickets
│   ├── births.py            POST-RUN · whether the cut is why the loop's births are narrow
│   └── cost.py              POST-RUN · what the cuts cost: each base's lost points by what was drafted for their rule
│
├── whole/                WR · a first call that asks for the governing rule's region whole, beside v1c
│   ├── plan.py              the gate, §11's constants, the client and the pin imported from placement/; §0's lines
│   ├── protocol.py          T1, v1d's messages and its proposer · the proposer's path
│   ├── references.py        the drafting reading, whole(r) and the drafts' breadth, the text's relations, the transcriber
│   ├── gates.py             WR-g1..WR-g4 · blocking
│   ├── sample.py            Stage A · the references
│   ├── run.py               Stage B · the smoke run and the six runs · spends · resumes · the proposer's path
│   ├── score.py             Stage C · WR-a to WR-f and WR-g, gated on PLAN_WHOLE.md
│   ├── oncall.py            POST-RUN · why v1d cut at the rarest queue's tickets: each first call's cut, note and reasoning
│   ├── security.py          POST-RUN · why every v1c base lost a sixth of SECURITY_INCIDENT: each way, each part, each first call
│   └── paragraph.py         POST-RUN · whether the blind paragraph is why the first call cuts: the empty base beside the loops, ticket for ticket
│
├── halves/               HV · which half of v2b's base paragraph makes the loop's first call cut
│   ├── plan.py              the gate and the constants: the request, the pin, the tickets, the sessions, the limits, §0's lines
│   ├── prompts.py           the four arms' texts and messages · the proposer's path
│   ├── population.py        the asks and the sessions · the proposer's path
│   ├── gates.py             HV-g1..HV-g4 · blocking
│   ├── sample.py            Stage A · the design and the references
│   ├── ask.py               Stage B · the smoke run, the two passes and the rarest queue's session · spends · resumes · the proposer's path
│   ├── score.py             Stage C · HV-a to HV-f and HV-g, gated on PLAN_HALVES.md
│   └── hidden.py            POST-RUN · why the hidden half cuts: each answer's cut, note, declarations and reasoning codes
│
├── corrections/          CR · the learning regime: a report that carries the true queue, under level 1's catalogue
│   ├── plan.py              the gate, the constants, the draws and §0's declared figures and lines; the client is PLAN_PLACEMENT.md's, pin included
│   ├── protocol.py          the two arms' messages: level 1's system prompt and the report · the proposer's path
│   ├── loop.py              PLAN_PLACEMENT.md's loop with each arm's escalation · the label's one route · the proposer's path
│   ├── prompts.py           the at-once asks' messages and request · the proposer's path
│   ├── gates.py             CR-g1..CR-g4 · blocking
│   ├── sample.py            Stage A · the references
│   ├── run.py               Stage B · the smoke runs and the six runs · spends · resumes · the proposer's path
│   ├── ask.py               Stage B · the at-once sessions, four asks at a time · spends · resumes · the proposer's path
│   ├── learners.py          the inducer at two beams, the three students and the table on the labels, and the control on the proposer's own answers
│   ├── score.py             Stage C · CR-a to CR-f and CR-g, gated on PLAN_CORRECTIONS.md
│   ├── forgotten.py         POST-RUN · why the final base forgets its corrections: each labelled point classed, its born reports read, and its last loss; who keeps the ticket and who takes it, added after the first run
│   ├── broad.py             POST-RUN · why the first call writes broad corrections: the same ticket with and without the report, the corrections that duplicate the base, and two codes of the reasoning frozen on run 1
│   ├── fall.py              POST-RUN · why the loop's share of the space peaked and fell: each run's base after every birth over the space, its peak, and each point lost read at its last loss, N beside L; the pairs beside at the conflicts and each birth's losses tried first, added after the first run
│   ├── paths.py             POST-RUN · why a rule's wins reach the rule it should lose to: each right side refused at fall.py's conflicts, its paths from the newborn, their crossings into the true queue under the policy's verdict, and where the cycle is; N beside L; the even crossings and an engine that refuses only where the cycle is, added after the first run
│   ├── gateway.py           POST-RUN · why so many rules sit above the gateway: the rules above each run's gateway after every birth, the birth each entered at and through what, the doors by what installed them, the depths, and the newborns of the pairs through a gateway; N beside L; what the answers declared, added after the first run
│   ├── doors.py             POST-RUN · why the doors declared themselves above the gateway: every round that listed a gateway by what its answer declared of it, of the round's other keyword rules and of its security rules, and every placement by the kind of rule placed; L r1 the development set, N r3 beside; the whole list and the gateway's queue outside the keyword, added after the first run
│   ├── carry.py             POST-RUN · how much of the fall the doors carry: each run's base replayed in the record's order without the doors' edges, without every declared win over a gateway, and without each door's edges alone, beside fall.py's record order; N beside L; where each replay decides otherwise, added after the first run
│   ├── byqueue.py           POST-RUN · what makes an answer read a keyword rule by its queue: each listing of a gateway with the draft, the slot v1c's shuffle drew, the precedent its list shows, the cause and the reasoning per listed rule, and the pairs of the same draft; L r1 and N r3 the development set; the security rules before the gateway, and the slot with the precedent, added after the first run
│   ├── above.py             POST-RUN · why some answers put their newborn above every rule of their list: every round by what its answer did with its whole list, with its rules of SECURITY_INCIDENT and of ONCALL_ESCALATION, and with the rules whose region holds its ticket; the draft and the note's codes; L r1 and N r3 the development set, N r1 and N r2 the control
│   ├── conditions.py        POST-RUN · what makes an answer read the list by its conditions: every round whose list holds a security rule, by its side against them, with the list's opening against v1c's shuffle, the precedent it shows, the placement call's reasoning tokens against the cedes at the same length, and the passages about the security rules coded for priority and for conditions; L r1 and N r3 the development set
│   ├── oncall.py            POST-RUN · why L loses ONCALL_ESCALATION: channel/oncall.py's reading of the queue and channel/lost.py's of SECURITY_INCIDENT in every run, the rules that take each queue's lost points with their births and labels, each lost point by its last loss against the run's peak, and what the losses first, the engine that refuses only where the cycle is and the doorless replay give back; N beside L; the rule that erred at each taker's ticket, its edges with the queue's rules, and what each replay turns right by the way the record lost it, added after the first run
│   ├── layer.py             POST-RUN · what the at-once asks wrote for ONCALL_ESCALATION and the layer below it: every at-once answer Stage C read, installed as CR-d reads it, and the loop's base after each checkpoint's label, each read for the queue's ways and parts, the layer of H06 to H08, the recall of T3_ENGINEERING and T2_TECHNICAL, and the queue's rules and whether they name the tier; the prior's five asks, the catalogue alone; the queue's labelled tickets, and how often each answer's reasoning names the queue, added after the first run
│   ├── shape.py             POST-RUN · shape or order: each L run's final base and its three at-once answers at all labels, read in the orders rung 2's engine can install, each rule strictly inside another before it; the record, its own graph completed by birth, the completed order searched on the run's labels, the best order rung 3's declared optimizer finds with the truth when kept to those orders, and the bound; the search measured first on the hidden policy; where each final base's bound falls short, by how its points are lost and the rules that hold them, added after the first run
│   ├── hierarchy.py         POST-RUN · whether the order the loop lacks is a ranking of the queues: each L run's final base, its three at-once answers at all labels and the hidden policy's own rules, each in the order of every ranking of the eight queues that rung 2's engine can install, a nested rule pulled to its container's place or the container waiting for it; the best ranking, the blind ones by the place of SECURITY_INCIDENT, those the run's labels choose, and the model's stated, revealed and Stage C's rankings
│   ├── declared.py          POST-RUN · whether the loop declared the ranking it lacks: each L run's placement declarations as votes by pair of queues, installed, refused for a cycle or outside the round; the rankings of the eight queues that agree with the most votes, all of them and the installed alone, ordering the run's final base under hierarchy.py's pulled construction; and the votes against the run's best ranking
│   ├── citations.py         POST-RUN · the citations on both sides: every answer of the six runs that cites a rule on both sides, and the nine readings that read the answers' declarations through fall.py's declared or read those readings' records, each run twice, on the runs and on copies where such an answer cites the rule only on the side declared drops; every leaf and every clause that moves; and, added after the first run, a third pass past the pins of the development counts
│   ├── online.py            POST-RUN · the ranking the loop declared, as it went: each L run's births replayed in order, the base after each ordered by the ranking its declarations so far choose, the earliest of the most agreeing, under hierarchy.py's pulled construction; the curve beside the record's, the checkpoints beside the loop and at once, and when the ranking settles
│   ├── guard.py             POST-RUN · the ranking as it went, and a guard on containment: online.py's replay with every rule strictly inside a rule of a queue the ranking puts above its own set aside after each birth; the curve beside the ranking alone and the record, the checkpoints beside at once, what the guard sets aside at the end, and what it gains and loses
│   ├── billing.py           POST-RUN · why the declarations put BILLING_SPECIALIST low: each L run's placement votes on that queue's pairs, read rule by rule for whose answer cast them, their shared region, the better rule on the space and on the corpus, and where the region lies in the policy's layers; and the run's declared ranking with the queue moved through its eight places, read on both surfaces, its best place and the path to it
│   ├── gap.py               POST-RUN · what the rest of what the declared ranking lacks is: each L run's final base ordered by its declared ranking, by that ranking with ACCOUNT_MANAGER and T3_ENGINEERING exchanged, by its best ranking and by that ranking with the two exchanged back, read on the space and the corpus, by queue and by the policy's eight layers; and the placement votes on that pair, read rule by rule
│   └── decides.py           POST-RUN · a count of what each pair decides: each L run's placement votes, kept where their pair decides a point of the space in the declared ranking's order and left out where it decides none; the rankings the kept votes choose, read on the space and the corpus beside the declared and best rankings and at once, and the kept votes against the best ranking
│
├── ranked/               RK · the loop that settles its conflicts by the ranking its own votes choose, beside the same loop, which asks
│   ├── plan.py              the gate, the constants, the lines, DECLARED, the schedule and the paths; the client is PLAN_CORRECTIONS.md's, pin included
│   ├── engine.py            arm K's engine: the votes, the ranking, and the decision where rung 2's would return CONFLICT · the proposer's path
│   ├── loop.py              PLAN_CORRECTIONS.md's loop, called, with each arm's engine · the proposer's path
│   ├── run.py               Stage B · the smoke runs and the six runs · spends · resumes · the proposer's path
│   ├── ask.py               Stage B · the at-once sessions, four asks at a time · spends · resumes · the proposer's path
│   ├── reading.py           what each engine decides of a record's base, after every birth and at the end
│   ├── setaside.py          the two engines set aside, run by no run, so that §0's figure 2 is recomputed
│   ├── gates.py             RK-g1..RK-g4 · blocking
│   ├── sample.py            Stage A · the references
│   └── score.py             Stage C · RK-a to RK-f and RK-g, gated on PLAN_RANKED.md
│
├── cause/                CA · the loop's first call, told why its ticket escalated
│   ├── plan.py              the gate, the constants, §0's lines, §0's validity and the paths, beside PLAN_HALVES.md's plan · the proposer's path
│   ├── prompts.py           the four arms' texts and messages: e and v are PLAN_HALVES.md's, and each notice follows v · the proposer's path
│   ├── population.py        the design: PLAN_HALVES.md's tickets, the asks and the sessions · the proposer's path
│   ├── ask.py               Stage B · the smoke run, the two passes and the rarest queue's session · spends · resumes · the proposer's path
│   ├── gates.py             CA-g1..CA-g4 · blocking
│   ├── sample.py            Stage A · the design and the references
│   ├── score.py             Stage C · CA-a to CA-f and CA-g, gated on PLAN_CAUSE.md
│   ├── review.py            POST-RUN · which queue the review notice names, and why: each answer's place in its ticket's list, its draft against the governing rule and the named queue's rule, and its reasoning's code
│   ├── general.py           POST-RUN · why the impasse notice cuts at T1_GENERAL's tickets: each answer's draft against its governing rule, its note's code and its reasoning's
│   └── narrow.py            POST-RUN · why the model narrows a missing default: each answer's governing rule by what its region holds of other queues' rules, what its draft holds, and its reasoning's two codes
│
├── impasse/              IM · the loop whose first call is told, at an impasse, that no rule of the base matches, beside v1c
│   ├── plan.py              the gate, §11's constants, the draws, §0's lines and the figures §0 declared
│   ├── protocol.py          v1n's messages, its flag and its proposer: v1c's, with the notice at an impasse · the proposer's path
│   ├── references.py        whole_I, whole_D, born_W, impasses(r), the lost points by the causes their rules met, and the drafting reading
│   ├── gates.py             IM-g1..IM-g4 · blocking
│   ├── sample.py            Stage A · the references
│   ├── run.py               Stage B · the smoke run and the six runs · spends · resumes · the proposer's path
│   ├── score.py             Stage C · IM-a to IM-f and IM-g, gated on PLAN_IMPASSE.md
│   ├── lost.py              POST-RUN · what two of v1n's bases lost, and through what: v1n r2's whole births' lost points by way, pair and edge, each refused edge read at its try, and the rarest queue's tickets, gap and births, run by run
│   ├── notice.py            POST-RUN · the notice's first calls, prompt by prompt: each first call a draw of a prompt PLAN_CAUSE.md asked alone, its kind beside the asks', and five codes frozen on other plans' development sets
│   └── draws.py             POST-RUN · how wide one prompt's draw is, over every record that sent it: five plans' draws under one request, held to the bytes, the kind's agreement within a prompt against a coin, by text and by window, and case 44's draws
│
├── decided/              DE · the loop's first call at a reported error, told what the base decided
│   ├── plan.py              the gate, §2's constants and seeds, §0's lines and validity, the paths
│   ├── errors.py            the 110 drawn errors, frozen: run, rule and queue · the proposer's path
│   ├── prompts.py           the four arms' paragraphs, the queue line and the rule lines · the proposer's path
│   ├── population.py        the design: 440 prompts and the four sessions · the proposer's path
│   ├── gates.py             DE-g1..DE-g4 · blocking; the draw rebuilt from the 30 loop records
│   ├── sample.py            Stage A · the design, the references and §0's five figures
│   ├── ask.py               Stage B · the smoke run, the passes and the rarest queue's session · spends · resumes
│   └── score.py             Stage C · DE-a to DE-g and DE-h, gated on PLAN_DECIDED.md
│
├── reported/             RP · the loop whose first call is told, at a reported error, what the base decided
│   ├── plan.py              the gate, §2's constants and seeds, §0's lines and declared figures, the paths
│   ├── protocol.py          v1r: the notice filled from the engine's decision at a reported error · the proposer's path
│   ├── references.py        whole_X, win_E, A_O, the drafts against the rule that decided, the lost points by cause, the drafting reading
│   ├── gates.py             RP-g1..RP-g4 · blocking; twelve closed runs replayed with and without the decision
│   ├── sample.py            Stage A · the references
│   ├── run.py               Stage B · the smoke run and the six runs · spends · resumes · the proposer's path
│   ├── score.py             Stage C · RP-a to RP-f and RP-g, gated on PLAN_REPORTED.md
│   ├── gain.py              POST-RUN · whether the gain in the function is the notice's or the draws': each pair's gap by the births that parted the runs on it, the prompts' draws pooled where a draw parted them, and each arm's share whole at the parts that carry the gain
│   └── nest.py              POST-RUN · why the loop's first call nests in a crossing rule: the crossing first calls and the asks' answers by the rule against the part, how often each nests and writes the part whole, and v2b's paragraph's pools at the same tickets
│
├── default/              DF · a first-call text that gets a missing default written whole
│   ├── plan.py              the gate, §2's constants and seed, T_D frozen, §0's lines and validity, the paths
│   ├── prompts.py           the four arms' texts: the notice's sentence and the system prompt's · the proposer's path
│   ├── population.py        the design: 544 prompts, the passes, the defaults' session and the smoke run · the proposer's path
│   ├── gates.py             DF-g1..DF-g4 · blocking; PLAN_CAUSE.md's records given back by its scorer
│   ├── sample.py            Stage A · the design, the references and §0's five figures
│   ├── ask.py               Stage B · the smoke run, the passes and the defaults' session · spends · resumes
│   ├── score.py             Stage C · DF-a to DF-f and DF-g, gated on PLAN_DEFAULT.md
│   ├── day.py               POST-RUN · draw or day: the draws of the impasse notice, the empty base and v2b's paragraph across four windows and eight plans, held to the bytes, each move against deals of its prompts' draws between the sides
│   └── catchall.py          POST-RUN · why the catch-all resists: each answer's reach at the defaults, whole, the default's own part or a slice, against what rules of its queue decide above it
│
├── missing/              MS · the loop whose first call is told, at an impasse, to write a missing rule that holds others whole, beside v1n
│   ├── plan.py              the gate, §11's constants, the draws, §0's lines and minima, and the figures §0 declared
│   ├── protocol.py          v1m's messages and its proposer: v1n's, with the notice's sentence after the notice at an impasse · the proposer's path
│   ├── references.py        whole_X, whole_29, born_D, impasses(r), the groups, the pools of each arm's first call at an impasse, and the drafting reading
│   ├── gates.py             MS-g1..MS-g4 · blocking; PLAN_IMPASSE.md's v1n runs replayed under both arms
│   ├── sample.py            Stage A · the references
│   ├── run.py               Stage B · the smoke run and the six runs · spends · resumes · the proposer's path
│   ├── score.py             Stage C · MS-a to MS-f and MS-g, gated on PLAN_MISSING.md
│   ├── gain.py              POST-RUN · whether the gain in the function is the rule over the space's or the draws': each pair's gap by the births that parted the runs on it, each birth followed back to its roots, the prompts' draws pooled in two windows where a draw parted them, and v1m's share whole at the parts' own tickets; added after the first run, both rounds wherever a chain met a draft left unplaced, and the gap recounted with such a round downstream
│   └── rounds.py            POST-RUN · how often a v1c round's answer sets the listed rules the ticket matches apart from the rest: every round of the 27 runs whose round is v1c's, each unplaced answer classed by the rules it placed, by plan, arm, cause, the list's length and the kinds it lists, the rule shares, and the share unplaced at reported errors by the kinds listed; added after the first run, each run's first rule, the rounds that listed it and the answers that left it without a side citing an identifier of the manual, and every identifier of the manual the unplaced answers cited
│
├── questions/            QU · questions chosen to pick a ranking of the queues for PLAN_CORRECTIONS.md's L final bases, at zero calls
│   ├── plan.py              the gate, §9's constants, §0's lines as exact fractions, §4's reference figures and §1's material
│   ├── candidates.py        a base's cells read without the truth, every ranking's pulled order and its decision at every cell, the pools
│   ├── select.py            the scores, the chosen arm and the drawn arms · handed the cells, the decisions, a pool and a reviewer, and nothing else
│   ├── gates.py             QU-g1..QU-g4 · blocking; the selections' make-up under two stand-in reviewers that read no truth
│   └── score.py             the stage · QU-a to QU-f and the readings of QU-g, gated on PLAN_QUESTIONS.md
│
├── nested/               NE · a reviewer's answers decide which of the loop's nested rules PLAN_CORRECTIONS.md's L final bases keep, at zero calls
│   ├── plan.py              the gate, §9's constants, §0's lines as exact fractions, §4's reference figures and §1's material
│   ├── material.py          the candidates, the units in the builder's order, the cells and the pools · read without the truth
│   ├── build.py             a configuration's order and its decision at every cell, each unit's reach, and the builder · handed the material and the answers
│   ├── select.py            the chosen arm and the drawn arms · handed a builder, a pool and a reviewer, and nothing else
│   ├── gates.py             NE-g1..NE-g4 · blocking; every configuration installed into a fresh engine, and the selections' make-up under two stand-in reviewers that read no truth
│   └── score.py             the stage · NE-a to NE-f and the readings of NE-g, gated on PLAN_NESTED.md; every configuration it reads installed first
│
├── erring/               ER · PLAN_NESTED.md's lever, answered by reviewers who err at fixed rates, at random and toward either blind choice, at zero calls
│   ├── plan.py              the gate, §9's constants, PLAN_NESTED.md's imported from nested/plan.py, and §1's units and counts
│   ├── noise.py             the coins and the reviewers, each draw read exactly · handed the queue codes, names no truth
│   ├── gates.py             ER-g1..ER-g4 · blocking; PLAN_NESTED.md's arms reproduced at rate 0, the reviewers checked on stand-in codes, and every configuration under two stand-in truths installed
│   └── score.py             the stage · ER-a to ER-f and the readings of ER-g, gated on PLAN_ERRING.md; every configuration it reads installed first
│
├── again/                AG · PLAN_ERRING.md's lever, its selector asking again where one answer decides a unit: a hanging cell at another ticket, or another cell of the unit, at zero calls
│   ├── plan.py              the gate, §9's constants, PLAN_NESTED.md's and PLAN_ERRING.md's imported as the same objects, and §1's counts and units
│   ├── trigger.py           the trigger and the arms repeat and spread · handed a reviewer, names no truth
│   ├── gates.py             AG-g1..AG-g4 · blocking; PLAN_NESTED.md's arm at rate 0 and PLAN_ERRING.md's under its reviewers reproduced, the trigger checked against the builder on stand-in codes, and every configuration under two stand-in truths installed
│   └── score.py             the stage · AG-a to AG-f and the readings of AG-g, gated on PLAN_AGAIN.md; every configuration it reads installed first
│
├── reviewer/             RV · the model as its own reviewer: the loop's model, under the catalogue, asked each arriving ticket's queue, its answers standing for the hidden policy's on PLAN_NESTED.md's lever
│   ├── plan.py              the gate, the constants, the lines and §0's validity; the request PLAN_CORRECTIONS.md's L runs', the lever PLAN_NESTED.md's, imported
│   ├── prompts.py           the question, PLAN_QUEUE_ALONE.md's plain arm at level 1, byte for byte, through queue_alone/prompts.py · watched as the authority channel
│   ├── population.py        the design: the 1,743 tickets, the smoke run's eight and each pass's order
│   ├── ask.py               Stage B · spends; refuses while §0 is unsigned; four asks at a time through harness/ask_pool.py, and the re-asks
│   ├── reviewers.py         the pass's, the shuffled and the compiled reviewers · handed rows, codes or answers, names no record
│   ├── gates.py             RV-g1..RV-g4 · blocking; PLAN_NESTED.md's arms given back with the oracle built as the model's reviewer is, and PLAN_CORRECTIONS.md's compiled bases given back
│   ├── sample.py            Stage A · the design, the material, the comparators and the references; reads no point's queue
│   ├── score.py             Stage C · RV-a to RV-e and RV-f, gated on PLAN_REVIEWER.md; every configuration it reads installed first
│   └── names.py             POST-RUN · why the model names what it names: each answer's governing rule and stratum, and its reasoning's eight codes, frozen on pass 1 and read on pass 2
│
├── family/               FA · three closed asks asked again of tencent/hy3, a model of another family, beside the loop's own model in the same sessions
│   ├── plan.py              the gate, the two models and their pins, each lane's settings, the lines and §0's validity; the closed plans' constants and the lever, imported
│   ├── prompts.py           the asks, PLAN_FIRST_MATCH.md's question at level 3, PLAN_MANUAL.md's compile at four levels and PLAN_REVIEWER.md's question at level 1, byte for byte, through their closed builders · watched as the authority channel
│   ├── population.py        the design: each model's 2,105 prompts, the five sessions' seeded orders and the smoke run's nine asks a model
│   ├── askers.py            each lane's asker and request, the closed plans', with the model and the pin replaced · watched as the authority channel
│   ├── ask.py               Stage B · spends; refuses while §0 is unsigned; four asks at a time through harness/ask_pool.py, and the reviewer's re-asks
│   ├── gates.py             FA-g1..FA-g4 · blocking; the asks at the closed digests, the requests the closed records', FM-e, FM-d, G-a and RV-a given back, and the design
│   ├── sample.py            Stage A · the design, the populations and the references; reads no answer
│   ├── score.py             Stage C · FA-a to FA-f and the readings of FA-g, gated on PLAN_FAMILY.md; every configuration it reads installed first
│   ├── names.py             POST-RUN · why hy3 names what it names: reviewer/names.py's codes, each with a Spanish alternative frozen on pass 1, read on pass 2
│   ├── readings.py          POST-RUN · three readings Stage C left free: G-b and the RV rows for hy3, the language it reasons in, and where it named wrongly in rest; frozen on pass 1
│   └── register.py          POST-RUN · the language count read "no" as Spanish under first match, what the keyword and off hours call under the reviewer, and t2_low; frozen on pass 1 and fm1
│
├── handed/               HD · the loop that starts from a base compiled once from the prose manual, told at a reported error nothing, what the base decided, or the true queue
│   ├── plan.py              the gate, the three arms, the seed's identity, the lines and §0's declared figures; PLAN_PLACEMENT.md's client and pin, imported
│   ├── seed.py              the seed, PLAN_FAMILY.md's deepseek compile at level 2, read by its digest and installed; a record held to it, and its base rebuilt
│   ├── protocol.py          the arms' texts and proposers: v1c, PLAN_REPORTED.md's notice and PLAN_CORRECTIONS.md's report, each under level 2's system prompt · watched as the authority channel
│   ├── run.py               Stage B · spends; refuses while §0 is unsigned; the three smoke runs and the nine runs, from the seed
│   ├── ask.py               Stage B · spends; the at-once asks, A_l with each l run's labels and A_0 without, through harness/ask_pool.py · watched as the authority channel
│   ├── references.py        §0's figures 1 to 5 recomputed, and a transcriber and a copier from the seed; reads the truth, never on the proposer's path
│   ├── gates.py             HD-g1..HD-g4 · blocking; the seed, the texts at the gap's tickets, the at-once asks, the requests, nine closed runs replayed and the schedule
│   ├── sample.py            Stage A · the design and the references
│   └── score.py             Stage C · HD-a to HD-f and the readings of HD-g, gated on PLAN_HANDED.md; every base rebuilt from its record and held to it
│
├── edit/                 ED · at a reported error, an edit with no model, beside arms that take one part of it away or know less, on twenty policies of PLAN_SENSITIVITY.md's family damaged in known ways, at zero calls
│   ├── plan.py              the gate, §9's constants, §7's and §8's digests and §1's counts; the channel and ρ imported
│   ├── lists.py             a list of rules and what it decides, as rung 2's engine would, by masks; a fresh engine holds it
│   ├── editor.py            the edit, its arms, the table and undo · handed what a run hears, names no truth
│   ├── material.py          the policies, the damaged bases, the traffic, the channel and the reviewers; reads each policy's truth
│   ├── runs.py              an arm played on a base, what must hold of it, and what is read of it
│   ├── gates.py             ED-g1..ED-g4 · blocking; the material counted again, the edit held to the drafter's outcomes and to a plain version that installs every candidate, on the hidden policy's copies and four recorded compiles
│   └── score.py             the stage · ED-a to ED-g and the readings of ED-h, gated on PLAN_EDIT.md; every final list installed in a fresh engine
│
├── model_edit/           ME · at a reported error, a model writes the repair of a damaged base, ticket by ticket or ten at a time, beside the free repairs of edit/ on the same bases
│   ├── plan.py              the gate, §10's constants, §7's digests and §1's counts; the family, the channel and the model's request imported
│   ├── material.py          the sixty bases, apart from PLAN_EDIT.md's two the smoke run reads, the channel each run hears, and the counts; reads each policy's truth
│   ├── texts.py             §13: a list, a ticket and a notice written for the model, one condition an attribute; its answer read back through rung 2's validator · names no truth
│   ├── loop.py              §3's loop and its check, handed whoever answers; the free repairs under the model's limit · names no truth
│   ├── run.py               the smoke run and the six sessions, four runs at a time, each resumable from its partial file; the only module that spends
│   ├── gates.py             ME-g1..ME-g4 · blocking; the material drawn again, the texts and the request, and the loop served by stand-ins on PLAN_EDIT.md's bases
│   ├── score.py             Stage C · ME-a to ME-f and the readings of ME-g, gated on PLAN_MODEL_EDIT.md; every run played again from its answers and held to its record
│   ├── changes.py           POST-RUN · why its changes repair and seldom break: each change's form, what it did as tried and what the last list owes it; frozen on the smoke run
│   ├── readings.py          POST-RUN · which change undoes a break, why the model nests, why moves break: each break followed to what undoes it, the notice and the reasoning at each nest, a move's pairs; frozen on the smoke run and tens_unseen
│   └── missed.py            POST-RUN · why a point repaired first is put right less, what the nests' codebook misses: each break split by the kind of point, with its reports expected and its half; 16 nests read twice by hand, beside the codebook; frozen on the development sets and a pilot
│
├── selfcheck/            SC · at a reported error, an edit with no model that checks itself against its own log, beside the edit alone, the tickets' rows and two coins, on twenty new policies of PLAN_SENSITIVITY.md's family, at zero calls
│   ├── plan.py              the gate, §9's constants, §7's digests and §1's counts; the family and the channel imported
│   ├── check.py             the log, the check and the coin, over edit/editor.py's placements · handed what a run hears, names no truth
│   ├── material.py          the new policies and their bases, the names of the old ones, and what each run hears; reads each policy's truth
│   ├── runs.py              an arm played on a base, what must hold of it, and what is read of it
│   ├── gates.py             SC-g1..SC-g4 · blocking; the material counted again, the check held to the drafter's outcomes, to edit/ with the check off and to a plain version, on bases already spent
│   └── score.py             the stage · SC-a to SC-g and the readings of SC-h, gated on PLAN_SELFCHECK.md; every final list installed in a fresh engine
│
├── drift/                DR · at a reported error, the edit with no model of edit/ and its check of selfcheck/ when one rule of the policy changes at arrival 1,000 and when the reviewer misreads one, beside arms that forget, on twenty new policies of PLAN_SENSITIVITY.md's family, at zero calls
│   ├── plan.py              the gate, §9's constants, §7's digests and §1's counts; the family and the channel imported
│   ├── loop.py              the edit's loop written again, where a ticket can be told twice and what was heard can be forgotten · handed what a run hears, names no truth
│   ├── material.py          the new policies and their bases, the changes, the misreadings and the errors scattered, what each run hears and is scored against; reads each policy's truth
│   ├── runs.py              an arm played on a cell, what must hold of it, and what is read of it
│   ├── gates.py             DR-g1..DR-g4 · blocking; the material counted again, the loop held to edit/ and selfcheck/ where nothing changes, and to the drafter's outcomes on policies already spent
│   └── score.py             the stage · DR-a to DR-i and the readings of DR-j, gated on PLAN_DRIFT.md; every final list installed in a fresh engine
│
├── model_drift/          MD · at a reported error, a model writes the repair when one rule of the policy changes at arrival 1,000 and when the reviewer misreads one, with the log of what nobody complained about and without it, beside drift/'s two checked edits on the same twenty new policies
│   ├── plan.py              the gate, §10's constants, §7's digests and §1's counts; the family, the channel, the change and the model's request imported
│   ├── material.py          the new policies, what a run of each group starts from, hears and is scored against, and the counts; reads each policy's truth
│   ├── texts.py             §13: model_edit/'s texts with what is new, the ages, a rule taken out and the log's counts · names no truth
│   ├── loop.py              §3's loop, its memory of 500 arrivals and its check, handed whoever answers · names no truth
│   ├── run.py               the smoke run and the three sessions, four runs at a time, each resumable from its partial file; the only module that spends
│   ├── gates.py             MD-g1..MD-g4 · blocking; the material drawn again, the texts and the request, and the loop served by recorded answers and stand-ins on policies already spent
│   ├── score.py             Stage C · MD-a to MD-g and the readings of MD-h, gated on PLAN_MODEL_DRIFT.md; every run played again from its answers and held to its record
│   └── readings.py          POST-RUN · why the model unlearns, what the last ask is worth, whether it doubts the reviewer; the clauses written on policies 0 to 4
│
├── grown/                GL · at a reported error, a model repairs the last bases that twelve of this project's loops grew, and a damaged copy of the hidden policy as wrong as each, beside drift/'s two checked edits
│   ├── plan.py              the gate, §10's constants, §7's digests and §1's counts; the channel, the window, the edits and the model's request imported
│   ├── material.py          the lists from the loops' records, their copies, what each run hears and is scored against, and the counts; reads the hidden policy
│   ├── texts.py             §13: model_drift/'s texts with what is new, one rule in the place of several · names no truth
│   ├── loop.py              §3's change inside model_drift/'s loop, and the list the last arrival leaves · names no truth
│   ├── run.py               the smoke run and the two sessions, four runs at a time, each resumable from its partial file; the only module that spends
│   ├── gates.py             GL-g1..GL-g4 · blocking; the material drawn again, the texts and the request, and the loop served by recorded answers and stand-ins on material already spent
│   └── score.py             Stage C · GL-a to GL-d and the readings of GL-e, gated on PLAN_GROWN.md; every run played again from its answers and held to its record
│
├── rewrite/              RW · a list a loop has grown, repaired notice by notice or written again whole, by the model or by a tree fitted to its own decisions
│   ├── plan.py              the gate, §10's constants, §7's digests and the tables of §0 and §1; the lists, the model and its pin imported
│   ├── material.py          what each run is asked about: the list shown, the tickets noticed and the log of its arrivals · names no truth
│   ├── texts.py             §13: one system prompt and one layout for both arms, over model_drift/'s texts · names no truth
│   ├── lists.py             the list an answer gives, its rows, the pick by the run's log, and the tree; reads no truth
│   ├── sample.py            Stage A · the messages' digests, gated on PLAN_REWRITE.md
│   ├── ask.py               the smoke run and the three passes, several asks at a time through harness/ask_pool.py; the only module that spends
│   ├── gates.py             RW-g1..RW-g4 · blocking; the material and checked's published traffic, the texts and the request, and the tree and the pick on material already spent
│   └── score.py             Stage C · RW-a to RW-e and the readings of RW-f, gated on PLAN_REWRITE.md
│
├── real_lists/           RE · 149 CODEOWNERS files and 35 firewalls that people keep, read for how their rules meet, at zero calls
│   ├── plan.py              the gate, §9's constants, §7's digests, §1's sizes and §0's development table
│   ├── paths.py             ownership patterns as languages of paths: what one matches, what lies inside what, and what overlaps
│   ├── walls.py             a firewall table as lists of rules, its chains written out where they are called
│   ├── material.py          the population, and the abstract form: a list as numbers; reads the hidden policy as one more list
│   ├── shape.py             §3's statistics, from the abstract form alone · imports no reader
│   ├── plain.py             the same statistics from the texts, the long way · shares no code with the rest
│   ├── gates.py             RE-g1..RE-g4 · blocking; the population counted again, the readers held to another's test cases and to simulated packets, and the development table given back twice
│   └── score.py             the stage · RE-a to RE-h and the readings of RE-i, gated on PLAN_REAL_LISTS.md
│
├── real_drift/           OW · the same 149 ownership lists a year earlier, played against the changes people made to them, at zero calls
│   ├── plan.py              the gate, §9's constants, §7's digests, §1's counts and §0's two tables
│   ├── fetch.py             a repository's year out of its history, by commit · reads no list
│   ├── material.py          the histories and their digests, the list in force, the arrivals and the groups
│   ├── lists.py             a list that decides a file fast, over real_lists/paths.py
│   ├── play.py              the channel and the seven arms
│   ├── plain.py             the seven arms again, the long way · shares no code with the rest
│   ├── rows.py              every figure from the committed runs alone: the rows, the readings and §0's arithmetic
│   ├── gates.py             OW-g1..OW-g4 · blocking; the histories counted again, the arms played twice, and the rehearsal given back
│   ├── score.py             the stage · OW-a to OW-h and the readings of OW-i, gated on PLAN_REAL_DRIFT.md
│   └── early.py             POST-RUN · whether the lists with room can be told from what their first quarter heard; the clauses written on the rehearsal
│
├── real_model/           OM · other ownership lists, those whose first quarter says that they are moving, and a model that names what changed hands
│   ├── plan.py              the gate, §10's constants, §7's digests, §1's counts and §0's table
│   ├── material.py          the histories, the flag read from their first quarter, the channel, and the list in force for the checks and the scoring
│   ├── sample.py            Stage A · the commits that fix each list, and its flag, gated on PLAN_REAL_MODEL.md · --fetch takes the histories again
│   ├── texts.py             §13: the system prompt, the masks, the message, and an answer read as a list's line is · names no truth
│   ├── loop.py              whoever takes over from climbs: the model, the line that had decided, or a program of the checks · names no truth
│   ├── plain.py             the same, the long way · shares no code with the rest
│   ├── run.py               the smoke run and the session, eight runs at a time, each resumable from its kept answers; the only module that spends
│   ├── gates.py             OM-g1..OM-g4 · blocking; the lists counted again, the texts and the request, and the rehearsal given back twice
│   ├── rows.py              the rows and §0's arithmetic, from whole counts
│   ├── readings.py          the readings of OM-g, from the records alone
│   ├── score.py             Stage C · every run played again from its kept answers, and the rows, gated on PLAN_REAL_MODEL.md
│   └── believe.py           POST-RUN · which of the two to believe at a notice, the model or the program; the clauses written on eleven of the lists
│
├── real_births/          BI · the first year of ownership lists from the day each was born, and what free programs write from nothing
│   ├── plan.py              the gate, §9's constants, §7's digests, §1's counts and §0's two tables
│   ├── fetch.py             a list's first year out of its repository, by commit, held to the digests the record keeps
│   ├── material.py          the histories, the cut at the birth, and what is counted of a list
│   ├── shortest.py          the cheapest list there is, kept up to date along each path
│   ├── play.py              the eleven programs, over real_drift/ and real_model/, and the one that asks
│   ├── plain.py             the cheapest list and the line, the long way from §3 · shares no code with the rest
│   ├── rows.py              every figure, from the committed runs alone, and §0's two tables
│   ├── gates.py             BI-g1..BI-g4 · blocking; the histories counted again, the programs played twice, and the rehearsal given back
│   ├── score.py             the stage · BI-a to BI-h and the readings of BI-i, gated on PLAN_REAL_BIRTHS.md
│   └── early.py             POST-RUN · whether the lists with room can be told from the first notices; the clauses written on a third of the lists
│
├── real_capable/         CM · the closed session's notices on ownership lists, asked of a more capable model and of the first again
│   ├── plan.py              the gate, the constants of §3, §7, §8 and §10, §1's counts and §0's table
│   ├── sample.py            Stage A · the day each notice's file changed hands, and the draw
│   ├── questions.py         the closed session's questions, rebuilt from the answers it kept, with no client
│   ├── claude.py            capable's client on Anthropic's own SDK, and its recorder; loaded only to spend
│   ├── ask.py               the smoke run and the session, both arms shuffled together, eight at a time; the only module that spends
│   ├── gates.py             CM-g1..CM-g4 · blocking; the sample and the questions again, both requests, the scoring twice, and §0's table
│   ├── plain.py             what is exact a second time, file by file, sharing no code with the first
│   └── score.py             Stage C · what each answer moves, the rows and the readings, gated on PLAN_REAL_CAPABLE.md
│
├── real_asking/          AK · ownership lists that are moving, and a program that asks whoever complains
│   ├── plan.py              the gate, §9's constants, §7's digests, §1's counts and §0's two tables
│   ├── fetch.py             the new histories again, by the commits that the record keeps
│   ├── material.py          the new lists and the spent ones, what is counted of them, and the two channels
│   ├── play.py              the programs and whoever replies, over the closed packages
│   ├── plain.py             the programs again, file by file from §3 · shares no code with the rest
│   ├── rows.py              every figure, from the committed runs alone, and §0's two tables
│   ├── gates.py             AK-g1..AK-g4 · blocking; the histories counted again, the programs played twice, and the rehearsal and the closed records given back
│   ├── score.py             the stage · AK-a to AK-f and the readings of AK-g, gated on PLAN_REAL_ASKING.md
│   ├── failures.py          POST-RUN · which of the reviewer's two failures costs the lead
│   ├── early.py             POST-RUN · whether the first quarter's complaints say where asking pays; the clauses written on the 28 lists of the rows
│   └── remembers.py         POST-RUN · whoever replies goes by an older list, beside as many mistakes with nothing in common
│
├── edges/                W · what the edges declared at write time bought
│   ├── plan.py              the gate and §8's constants; §0's three lines
│   ├── rebuild.py           a Stage B run rebuilt, each edge declared, flipped or absent
│   ├── gates.py             W-g1..W-g4 · blocking, run before any write
│   ├── score.py             the stage · the census, W-a to W-c, W-d
│   └── readings.py          POST-RUN readings of the stage's record
│
├── primacy/              L · where the presentation slot decides the pairwise answers
│   ├── plan.py              the gate and §8's constants; §0's two lines
│   ├── rows.py              §0's definitions and statistics, pure functions
│   ├── gates.py             L-g1..L-g4 · blocking, run before any write
│   └── score.py             the stage · L-a, L-b, the readings of L-c
│
├── why/                  Y · what the proposer says it is doing, against what it does
│   ├── plan.py              the gate, the codebook's fingerprint, the development figures
│   ├── codebook.py          the codebook, frozen on the development set
│   ├── rows.py              the rows and §0's statistics, pure functions
│   ├── gates.py             Y-g1..Y-g4 · blocking, run before any write
│   └── score.py             the stage · Y-a to Y-d, the readings of Y-e
│
├── authorship/           E · declaration imposed at write time, Stage E
│   ├── plan.py              the gate and §11's constants; §0's lines; the fingerprint
│   ├── protocol.py          v1e's texts, the validator, the proposer
│   ├── loop.py              rung 2's loop with v1e's proposal path
│   ├── gates.py             E-g1..E-g3 · blocking, run before any write
│   ├── run.py               Stage B · the three runs · spends
│   ├── score.py             Stage C · E-a to E-d, E-e, gated on PLAN_AUTHORSHIP.md
│   └── refused.py           POST-RUN · the declarations level 1 refused, against the truth
│
├── overlap/              O · Stage E asked again, with the proposer told to overlap
│   ├── plan.py              the gate, §11's constants, §0's lines, the baselines §0 declares
│   ├── protocol.py          v2e's texts, the exempted split, the proposer
│   ├── loop.py              rung 2's loop with v2e's proposal path
│   ├── rows.py              §0's statistics, one instrument for baselines and runs
│   ├── gates.py             O-g1..O-g3 · blocking, run before any write
│   ├── run.py               Stage B · the three runs · spends
│   ├── score.py             Stage C · O-a to O-c, O-d, gated on PLAN_OVERLAP.md
│   ├── readings.py          POST-RUN · what separates the run that overlapped
│   └── readings_v1.py       POST-RUN · the same reading of v1's three bases
│
├── blind/                K · beyond the keyword, with the rule drafted blind
│   ├── plan.py              the gate, §11's constants, §0's lines, the figures §0 declares
│   ├── protocol.py          v2b's texts, the blind screen, the placement, the proposer
│   ├── loop.py              rung 2's loop with v2b's blind path
│   ├── rows.py              §0's statistics, read where the keyword is absent
│   ├── gates.py             K-g1..K-g3 · blocking, run before any write
│   ├── run.py               Stage B · the three runs · spends
│   ├── score.py             Stage C · K-a to K-e, K-f, gated on PLAN_BLIND.md
│   ├── readings.py          POST-RUN · K-d under other directions
│   ├── cycles.py            POST-RUN · why run 1 closed cycles
│   ├── closure.py           POST-RUN · what the transitive order would decide
│   └── yielding.py          POST-RUN · which edge of a cycle should yield
│
├── reuse/                U · the founding question, on rung 2's engine
│   ├── plan.py              the gate and §10's constants; §0's five lines
│   ├── analysis.py          births, the split by birth, F and the gap
│   ├── frontier.py          keep_k through the frozen loop · U-g3
│   ├── gates.py             U-g1..U-g4 · blocking, run before any write
│   ├── readout.py           Stage A · the eight n=100 records
│   ├── run.py               Stage B · rung 2's loop at n=2000 · spends
│   ├── score.py             Stage C · the five rows, gated on PLAN_REUSE.md
│   └── structure.py         POST-RUN · the final bases, read for Stage E
│
├── rung4/                priority learned from a feedback channel
│   ├── feedback.py          the channel; the only one that consults the oracle
│   ├── sweep.py             coverage, asymmetry, delay and noise sweeps
│   └── sweep_ls.py          the same, with the audited optimizer
│
├── tests/                   the suite · `python3 -m tests.parallel`
│   ├── parallel.py          splits the suite across processes; the hook and CI run it
│   ├── shared_space.py      one table of the case space for the whole suite
│   ├── fixtures.py          corpus and exhaustive space, built once
│   ├── doubles.py           the recorded SDK client: the LLM path without paying
│   ├── hashseed_child.py    child process for the `PYTHONHASHSEED` control
│   └── test_*.py            invariants and snapshots (see *The tests*)
│
├── .githooks/pre-commit     the suite before every commit (must be enabled)
├── .github/workflows/       tests.yml: the suite on every push and PR, on 3.10 and 3.12
│                            distiller.yml: the Distiller, in shadow, outside ci-complete
├── .github/distiller/       the Distiller's floor and the script that picks M
├── .github/dependabot.yml   bumps the actions; does NOT touch the pip pins
│
└── results/  results2/  results3/  results4/  results_sensitivity/  results_ilp/
    results_reuse/  results_fidelity/  results_edges/  results_primacy/  results_why/
    results_authorship/  results_overlap/  results_blind/  results_screen/
    results_bound/  results_ranking/  results_students/  results_escalations/
    results_spotcheck/  results_unreached/  results_manual/  results_apply/
    results_queue_alone/  results_first_match/  results_reasoned_rule/
    results_reasoned_loop/  results_channel/  results_placement/  results_whole/  results_halves/
    results_corrections/  results_ranked/  results_cause/  results_impasse/
    results_decided/  results_reported/  results_default/  results_missing/
    results_questions/  results_nested/  results_erring/  results_again/
    results_reviewer/  results_family/  results_handed/  results_edit/
    results_model_edit/  results_selfcheck/  results_drift/
    results_model_drift/  results_grown/  results_rewrite/
    results_real_lists/  results_real_drift/  results_real_model/
    results_real_births/  results_real_capable/  results_real_asking/
    The records. FINDINGS*.md are the conclusions with their dated
    errata; the .json files are the raw data, for post-hoc slicing
    without paying for any run again. They are versioned on purpose:
    they are the product of the experiment, not transient output.
```

**`.venv/` is in `.gitignore`** and is rebuilt entirely from
`requirements.txt`. Do not version it: the first commit did, and the history had
to be purged.

The five files marked `[FROZEN]` define the experiment. If you think one of them
has a bug, **stop and say so**; do not fix it on your own. See the hard rules in
[`CLAUDE.md`](CLAUDE.md).
