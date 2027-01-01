"""
ORACLE SEPARATION, checked over the imports.

`hidden_policy.py` declares itself thus: "this module is the ORACLE. It exists
to label the corpus and to measure offline. It must NEVER be consulted by the
rule engine, by the proposer or by any component of the online loop".

It is the claim on which the figures meaning anything depends, and until now it
lived only in a docstring. These tests make it mechanical: they read each
module's AST and look at who imports what. An import is enough to fail —it does
not need to be used— because an unused import is exactly what was in
`rung4/sweep.py` until August 6, 2026, contradicting in writing what
`FINDINGS4.md` claimed.

The same control covers the other end: in rung 4, `feedback.py` must remain the
ONLY module that touches the oracle. If it stops being so, "learning from
feedback" becomes full supervision under another name and the rung does not
measure what it says it measures.
"""

from __future__ import annotations

import ast
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

ORACLE = {"hidden_policy", "true_action", "true_rule_id"}

# Components of the online loop: they see the case, decide and propose. None of
# them may consult the true policy.
ONLINE_LOOP = [
    "harness/dsl.py",
    "harness/domain.py",
    "harness/proposers.py",
    "rung2/engine2.py",
    "rung2/proposers2.py",
    "rung2/hidden_priority.py",
    # Added 2026-08-24 with stage C of PLAN_PAIRWISE.md. It puts a ticket and
    # two rules in front of a model and asks which queue the ticket goes to, so
    # it is a proposer path and belongs on this side of the line. It SCORES the
    # answers too, and the key for that is a lookup into
    # results2/pair_benchmark.json — which carries it openly — never the oracle.
    # If that ever changes route, this is what says so.
    "rung2/pair_judgement.py",
    # Added 2026-09-29 with PLAN_REUSE.md. It builds rung 2's proposer and runs
    # its loop, so it is a proposer path. The loop it calls labels the record,
    # as it always has; the module itself reads the oracle through nothing.
    "reuse/run.py",
    # Added 2026-10-02 with PLAN_FIDELITY.md. `prompts.py` builds rung 2's
    # proposer requests on a rebuilt base, and `ask.py` sends them, so both are
    # proposer paths. The labels they carry into a record are copied from
    # PLAN_REUSE.md's records, never computed.
    "fidelity/prompts.py",
    "fidelity/ask.py",
    # Added 2026-10-05 with PLAN_AUTHORSHIP.md. `protocol.py` builds v1e's
    # requests, `loop.py` runs rung 2's loop with v1e's proposal path, and
    # `run.py` sends the requests, so all three are proposer paths. The loop is
    # handed its labels, read off PLAN_REUSE.md's records; it computes none.
    "authorship/protocol.py",
    "authorship/loop.py",
    "authorship/run.py",
    # Added 2026-10-06 with PLAN_OVERLAP.md, for the same reasons: `protocol.py`
    # builds v2e's requests, `loop.py` runs rung 2's loop with v2e's proposal
    # path, and `run.py` sends the requests. The loop is handed its labels, read
    # off PLAN_REUSE.md's records; it computes none.
    "overlap/protocol.py",
    "overlap/loop.py",
    "overlap/run.py",
    # Added 2026-10-10 with PLAN_BLIND.md, for the same reasons: `protocol.py`
    # builds v2b's requests, `loop.py` runs rung 2's loop with v2b's proposal
    # path, and `run.py` sends the requests. The loop is handed its labels, read
    # off PLAN_REUSE.md's records; it computes none.
    "blind/protocol.py",
    "blind/loop.py",
    "blind/run.py",
    # Added 2026-10-14 with PLAN_SCREEN.md. `ask.py` sends rung 2's proposer
    # requests, built by `fidelity/prompts.py`, which is watched above. The
    # labels it carries into a record are copied from PLAN_REUSE.md's records,
    # never computed.
    "screen/ask.py",
    # Added 2026-10-17 with PLAN_RANKING.md. `ask.py` puts one question in
    # front of the model, the eight queue names and nothing else, so it is a
    # proposer path. `question.py` builds that question from
    # `harness.domain.ACTIONS` alone, and its M-g2 checks the built string. The
    # scores are computed by `instrument.py` with rung 3's instance builders,
    # which label the cells as every rung 3 figure has been labelled; no module
    # of the package imports the oracle itself.
    "ranking/question.py",
    "ranking/ask.py",
    # Added 2026-10-21 with PLAN_MANUAL.md, and the one package that breaks the
    # separation ON PURPOSE (§4, rule B of the plan). It hands the model the
    # policy, at three levels, as text: three files under `manual/texts/`,
    # frozen before the signature and pinned by digest. That text is the ONLY
    # route by which the policy reaches the proposer. These five modules build
    # and send its requests, so they import neither the oracle nor any name that
    # carries the policy in code — `TestTheAuthorityChannel` below adds those
    # names to their forbidden imports. The checks they run before spending
    # (`manual/gates.py`) rebuild level 3 from `HIDDEN_DSL` offline, and send
    # nothing; the scores are `manual/instrument.py`'s, which labels as rung 3
    # does. No module of the package imports the oracle itself.
    "manual/levels.py",
    "manual/prompts.py",
    "manual/compile.py",
    "manual/ask.py",
    "manual/run.py",
    # Added 2026-10-23 with PLAN_APPLY.md, which asks `PLAN_MANUAL.md`'s
    # escalations again with the same frozen texts in the system prompt (§4,
    # rule B of the plan). These two modules build and send its requests: the
    # system prompt is `manual.prompts.loop_system_prompt`, called, and the
    # user message is rung 2's around a screen `fidelity` rebuilds. They are on
    # the same channel, so `TestTheAuthorityChannel` watches them too. The
    # labels enter only at scoring, from the loop records (`apply/score.py`).
    "apply/prompts.py",
    "apply/ask.py",
    # Added 2026-10-24 with PLAN_QUEUE_ALONE.md, which asks PLAN_APPLY.md's
    # tickets again with the same frozen texts in the system prompt (§4, rule B
    # of the plan). These two modules build and send its requests: the rule
    # arm's prompts are `apply.prompts`', called, and the impasse and plain
    # arms' system prompts carry the manual's block through
    # `manual.prompts.block`. They are on the same channel, so
    # `TestTheAuthorityChannel` watches them too. The labels enter only at
    # scoring (`queue_alone/score.py`), and §5.6's classes read the 29 rules
    # from level 3's frozen text (`queue_alone/rules.py`), never the oracle.
    "queue_alone/prompts.py",
    "queue_alone/ask.py",
    # Added 2026-10-25 with PLAN_FIRST_MATCH.md, which asks PLAN_QUEUE_ALONE.md's
    # level-3 tickets again with the same frozen texts in the system prompt (§4,
    # rule B of the plan). These two modules build and send its requests: every
    # arm's system prompt is `queue_alone.prompts`' plain arm's, called, which
    # carries the manual's block through `manual.prompts.block`. They are on the
    # same channel, so `TestTheAuthorityChannel` watches them too. The labels
    # enter only at scoring (`first_match/score.py`), and the rules a ticket
    # matches are read from level 3's frozen text (`queue_alone/rules.py`),
    # never the oracle.
    "first_match/prompts.py",
    "first_match/ask.py",
    # Added 2026-10-25 with PLAN_REASONED_RULE.md, which asks PLAN_QUEUE_ALONE.md's
    # level-3 rule and plain prompts again, with and without reasoning, and the
    # same frozen texts in every system prompt (§4, rule B of the plan). These
    # two modules build and send its requests: every arm's prompts are
    # `queue_alone.prompts`', called, which carry the manual's block through
    # `apply.prompts` and `manual.prompts.block`, and the asker is
    # `first_match/ask.py`'s. They are on the same channel, so
    # `TestTheAuthorityChannel` watches them too. The labels enter only at
    # scoring (`reasoned_rule/score.py`), and the rules a ticket matches, and the
    # list's first match over the space, are read from level 3's frozen text
    # (`queue_alone/rules.py`), never the oracle.
    "reasoned_rule/prompts.py",
    "reasoned_rule/ask.py",
    # Added 2026-10-31 with PLAN_REASONED_LOOP.md, which runs rung 2's loop with
    # level 3's manual in the system prompt and reasoning on (§4, rule B of the
    # plan). These three modules build and send its requests and run its loop:
    # the system prompt is `manual.prompts.loop_system_prompt(3)`, called, and
    # the asker is `first_match/ask.py`'s. They are on the same channel, so
    # `TestTheAuthorityChannel` watches them too. The error arm's trigger reads
    # the corpus labels, handed to the loop off `PLAN_REUSE.md`'s record as v2e's
    # and v2b's loops read theirs; the proposer never sees them. The references
    # read level 3's frozen text (`queue_alone/rules.py`), never the oracle.
    "reasoned_loop/protocol.py",
    "reasoned_loop/loop.py",
    "reasoned_loop/run.py",
    # Added 2026-11-04 with PLAN_CHANNEL.md, which runs PLAN_REASONED_LOOP.md's
    # loop under rung 4's feedback channel at coverage 1/2 (§4, rule B of the
    # plan). These two modules run its loop and send its requests through
    # `reasoned_loop/protocol.py`, called, so the system prompt is level 3's
    # manual and `TestTheAuthorityChannel` watches them too. Both triggers read
    # the corpus labels, handed to the loop off `PLAN_REUSE.md`'s record as the
    # error arm's were, and the channel's draws, drawn from a seed string before
    # the run; the proposer is handed neither, nor told that the base erred. The
    # references read level 3's frozen text and the draws, never the oracle, and
    # `rung4/feedback.py` is cited for the channel's parameters, never imported.
    "channel/loop.py",
    "channel/run.py",
    # Added 2026-11-07 with PLAN_PLACEMENT.md, which runs PLAN_CHANNEL.md's
    # channel arm under v1b and under v1c, v1b with the placement round's list
    # restricted to what the engine can still order (§4, rule B of the plan).
    # These three modules run its loop, build its list and send its requests
    # through `reasoned_loop/protocol.py`, called, so the system prompt is level
    # 3's manual and `TestTheAuthorityChannel` watches them too. The list reads
    # the base's extensions, containments and declared edges, never a label, a
    # draw or the policy. The trigger is `channel/loop.py`'s, called, and reads
    # the corpus labels, handed in, and PLAN_CHANNEL.md's draws; the proposer is
    # handed neither, nor told that the base erred.
    "placement/protocol.py",
    "placement/loop.py",
    "placement/run.py",
    # Added 2026-11-09 with PLAN_WHOLE.md, which runs PLAN_PLACEMENT.md's v1c
    # arm again beside v1d, v1c with one paragraph of the first call replaced by
    # a text that asks for the governing rule's region whole (§4, rule B of the
    # plan). These two modules build v1d's messages and send both arms'
    # requests through `placement/run.py` and `reasoned_loop/protocol.py`,
    # called, so the system prompt is level 3's manual and
    # `TestTheAuthorityChannel` watches them too. The text names neither a queue
    # nor a rule. The loop and its trigger are `placement/loop.py`'s, called,
    # and read the corpus labels, handed in, and PLAN_CHANNEL.md's draws; the
    # proposer is handed neither, nor told that the base erred.
    "whole/protocol.py",
    "whole/run.py",
    # Added 2026-11-10 with PLAN_HALVES.md, which asks the loop's first call
    # alone, with v2b's base paragraph whole, cut at its semicolon, joined to
    # the empty base, or replaced by it (§4, rule B of the plan). These two
    # modules build its four arms' messages and send them through
    # `placement/protocol.py`'s asker behind `reasoned_loop/protocol.py`'s,
    # called, so the system prompt is level 3's manual and
    # `TestTheAuthorityChannel` watches them too. The paragraphs name neither a
    # queue nor a rule. The labels enter only at scoring (`halves/score.py`),
    # through `whole/paragraph.py`'s classes, which read level 3's list over the
    # space, never the oracle.
    "halves/prompts.py",
    "halves/ask.py",
    # Added 2026-11-12 with PLAN_CORRECTIONS.md, which runs PLAN_PLACEMENT.md's
    # v1c at level 1, the catalogue, with and without a report that carries the
    # reported ticket's true queue, and asks the model to compile the same labels
    # at once (§4 of the plan). These five modules build both arms' messages,
    # hand the label on, and send both shapes' requests through
    # `placement/run.py`, `placement/protocol.py` and `reasoned_loop/protocol.py`,
    # called, so the system prompts are the manual's level-1 texts and
    # `TestTheAuthorityChannel` watches them too. **They break the separation on
    # purpose, by one route**: in arm l, at an escalation caused by a reported
    # error, `corrections/loop.py` hands the proposer that case's corpus label,
    # read off PLAN_REUSE.md's record as every trigger reads it, never off the
    # oracle; and the at-once asks carry the labels that arm was handed, read off
    # its own record. `tests/test_corrections.py` pins the route.
    "corrections/protocol.py",
    "corrections/loop.py",
    "corrections/prompts.py",
    "corrections/run.py",
    "corrections/ask.py",
    # Added 2026-11-18 with PLAN_RANKED.md, which runs PLAN_CORRECTIONS.md's arm
    # L on two engines: rung 2's, and one that decides by the ranking its own
    # votes choose where rung 2's would return CONFLICT (§5 of the plan). These
    # four modules hold that engine, hand it to `corrections/loop.py`'s loop,
    # called, and send both shapes' requests through `corrections/protocol.py`
    # and `corrections/ask.py`, called. So the texts are that plan's, the label
    # reaches a prompt by that plan's one route, in both arms, and
    # `TestTheAuthorityChannel` watches them too. **The engine reads the answers'
    # citations and nothing of the truth**: `tests/test_ranked.py` pins that its
    # votes are a function of the rules, and `ranked/reading.py`, which reads the
    # truth, is not on this list and is imported by none of the four.
    "ranked/engine.py",
    "ranked/loop.py",
    "ranked/run.py",
    "ranked/ask.py",
    # Added 2026-11-25 with PLAN_CAUSE.md, which asks the loop's first call alone,
    # under v2b's paragraph, the empty base, and v2b's paragraph with a notice of
    # why the ticket escalated (§4, rule B of the plan). These two modules build
    # its four arms' messages and send them through `placement/protocol.py`'s
    # asker behind `reasoned_loop/protocol.py`'s, called, so the system prompt is
    # level 3's manual and `TestTheAuthorityChannel` watches them too. The review
    # notice is `corrections/protocol.py`'s report cut before the sentence that
    # names the queue, so no label reaches a prompt: neither notice names a
    # queue, a rule or a decision. The labels enter only at scoring
    # (`cause/score.py`), through `whole/paragraph.py`'s classes, which read level
    # 3's list over the space, never the oracle.
    "cause/prompts.py",
    "cause/ask.py",
    # Added 2026-11-28 with PLAN_IMPASSE.md, which runs PLAN_PLACEMENT.md's v1c arm
    # again beside v1n, v1c with PLAN_CAUSE.md's arm i's paragraph at the first
    # call of an escalation whose cause is an IMPASSE (§4, rule B of the plan).
    # These two modules build v1n's messages and send both arms' requests through
    # `placement/run.py` and `reasoned_loop/protocol.py`, called, so the system
    # prompt is level 3's manual and `TestTheAuthorityChannel` watches them too.
    # The notice names neither a queue nor a rule. What the proposer is told of
    # the cause is one bit, read off the engine's outcome: whether it was an
    # IMPASSE; a reported error and a conflict are told alike. The loop and its
    # trigger are `placement/loop.py`'s, called, and read the corpus labels,
    # handed in, and PLAN_CHANNEL.md's draws; the proposer is handed neither,
    # nor told that the base erred.
    "impasse/protocol.py",
    "impasse/run.py",
    # Added 2026-11-30 with PLAN_DECIDED.md, which asks the loop's first call
    # alone at reported errors, under v2b's paragraph, PLAN_CAUSE.md's review
    # notice, and that notice with the queue the base decided, and with the rule
    # that decided it (§4, rule B of the plan). These three modules hold the
    # frozen errors, build the four arms' messages and send them through
    # `placement/protocol.py`'s asker behind `reasoned_loop/protocol.py`'s,
    # called, so the system prompt is level 3's manual and
    # `TestTheAuthorityChannel` watches them too. The queue and the rule a notice
    # names are a base's own decision, frozen from closed loop records, which the
    # reviewer marked wrong: never the ticket's queue, and `DE-g3` holds that at
    # every ticket. The labels enter only at scoring (`decided/score.py`),
    # through `whole/paragraph.py`'s classes, which read level 3's list over the
    # space, never the oracle.
    "decided/errors.py",
    "decided/prompts.py",
    "decided/ask.py",
    # Added 2026-12-01 with PLAN_REPORTED.md, which runs PLAN_PLACEMENT.md's v1c
    # arm again beside v1r, v1c with PLAN_DECIDED.md's arm d's paragraph at the
    # first call of an escalation whose cause is a reported ERROR (§4, rule B of
    # the plan). These two modules build v1r's messages and send both arms'
    # requests through `placement/run.py` and `reasoned_loop/protocol.py`,
    # called, so the system prompt is level 3's manual and
    # `TestTheAuthorityChannel` watches them too. **It breaks the separation by
    # one route, for one bit**, beside PLAN_CORRECTIONS.md's: at a reported error
    # the notice tells the proposer that a reviewer marked the engine's decision
    # wrong, which the trigger made by reading the ticket's label, so the queue it
    # names is not the ticket's. The queue and the rule it names are the engine's
    # own decision at the case, read off the base, never the label;
    # `reported.protocol.the_decision` takes the cause and the engine and nothing
    # else, and `tests/test_reported.py` pins the route. The loop and its trigger
    # are `placement/loop.py`'s, called, and read the corpus labels, handed in,
    # and PLAN_CHANNEL.md's draws.
    "reported/protocol.py",
    "reported/run.py",
    # Added 2026-12-03 with PLAN_DEFAULT.md, which asks the loop's first call
    # alone at PLAN_HALVES.md's tickets, beside PLAN_CAUSE.md's impasse notice and
    # the empty base, with two sentences: one after the notice, and one in level
    # 3's system prompt after its account of containment (§4, rule B of the
    # plan). These two modules build the four arms' messages and send them
    # through `placement/protocol.py`'s asker, behind
    # `reasoned_loop/protocol.py`'s, called, so the system prompt is level 3's
    # manual and `TestTheAuthorityChannel` watches them too. Neither sentence
    # names a queue, a rule or a ticket, and no notice carries a label. The labels
    # enter only at scoring (`default/score.py`), through `whole/paragraph.py`'s
    # classes, which read level 3's list over the space, never the oracle.
    "default/prompts.py",
    "default/ask.py",
    # Added 2026-12-05 with PLAN_MISSING.md, which runs PLAN_IMPASSE.md's v1n
    # again beside v1m, v1n with PLAN_DEFAULT.md's arm n's paragraph in place of
    # arm i's at the first call of an escalation whose cause is an IMPASSE (§4,
    # rule B of the plan). These two modules build v1m's messages and send both
    # arms' requests through `placement/run.py` and `reasoned_loop/protocol.py`,
    # called, so the system prompt is level 3's manual and
    # `TestTheAuthorityChannel` watches them too. Neither the notice nor the
    # sentence names a queue, a rule or a ticket. What the proposer is told of
    # the cause is v1n's one bit, read off the engine's outcome: whether it was an
    # IMPASSE. The loop and its trigger are `placement/loop.py`'s, called, and
    # read the corpus labels, handed in, and PLAN_CHANNEL.md's draws; the
    # proposer is handed neither, nor told that the base erred.
    "missing/protocol.py",
    "missing/run.py",
    # Added 2026-12-09 with PLAN_REVIEWER.md, which asks the loop's own model,
    # under the loop's own request, PLAN_QUEUE_ALONE.md's plain question at level
    # 1 of every distinct arriving ticket, twice (§0 of the plan, *Which side had
    # the labels*). These two modules build the asks through
    # `queue_alone/prompts.py`, called, and send them through
    # `placement/protocol.py`'s asker, behind `reasoned_loop/protocol.py`'s, so
    # the system prompt is level 1's catalogue and `TestTheAuthorityChannel`
    # watches them too. The user message is the ticket alone: no label, base,
    # rule or decision. The truth enters only where the lever is checked and
    # scored (`reviewer/gates.py` and `reviewer/score.py`), through
    # `nested/gates.py`'s `truth_of` and `manual/instrument.py`'s
    # `space_truth`, never the oracle by name.
    "reviewer/prompts.py",
    "reviewer/ask.py",
    # Added 2026-12-10 with PLAN_FAMILY.md, which asks three closed asks again
    # of tencent/hy3, a model of another family, and of the loop's own model in
    # the same sessions (§0 of the plan, *Which side had the labels*):
    # PLAN_FIRST_MATCH.md's plain question at level 3 with reasoning off and on,
    # PLAN_MANUAL.md's compile at the four levels, and PLAN_REVIEWER.md's plain
    # question at level 1. These three modules build the asks through
    # `queue_alone/prompts.py` and `manual/prompts.py`, behind
    # `first_match/prompts.py` and `reviewer/prompts.py`, called, and send them
    # through `first_match/ask.py`'s, `manual/ask.py`'s and
    # `placement/protocol.py`'s askers with each model's pin, so the system
    # prompts are level 3's manual, the four levels' texts and level 1's
    # catalogue, and `TestTheAuthorityChannel` watches them too. The user
    # message is the ticket alone, or the compile's one sentence: no label,
    # base, rule or decision. The truth enters only where the closed rows are
    # given back and the new ones scored (`family/gates.py` and
    # `family/score.py`), through `apply/score.py`'s labels, `nested/gates.py`'s
    # `truth_of` and `manual/instrument.py`'s space, never the oracle by name.
    "family/prompts.py",
    "family/askers.py",
    "family/ask.py",
    # Added 2026-12-11 with PLAN_HANDED.md, which runs PLAN_PLACEMENT.md's v1c
    # loop from a base compiled once from level 2's prose manual, in three arms
    # (§0 of the plan, *Which side had the labels*): at a reported error, `c`'s
    # first call is told nothing, `d`'s gets PLAN_REPORTED.md's notice naming the
    # engine's decision, and `l`'s gets PLAN_CORRECTIONS.md's report naming the
    # ticket's corpus label, handed in. Its at-once asks send level 2's compile
    # prompt, with and without the labels `l`'s proposer was handed, read off
    # `l`'s records. These four modules install the seed and build every message
    # through the closed builders under level 2's system prompt, and send them
    # through `placement/protocol.py`'s askers, so `TestTheAuthorityChannel`
    # watches them too. The truth enters only where the instrument is checked and
    # scored (`handed/references.py`, `handed/gates.py` and `handed/score.py`),
    # through `manual/instrument.py`'s space and corpus truth, never the oracle
    # by name.
    "handed/seed.py",
    "handed/protocol.py",
    "handed/run.py",
    "handed/ask.py",
    # Added 2026-12-18 with PLAN_MODEL_EDIT.md, in which a model writes the
    # repair of a damaged base at a reported error (§3 of the plan). Its
    # messages carry the list the run stands at, which starts as a damaged copy
    # of one of twenty generated policies or, in the `project` group, of the
    # hidden one, and at each notice the queue the reviewer names, the ticket's
    # label, by PLAN_CORRECTIONS.md's one route. No manual is sent. These three
    # modules build every message and send them through `corrections/ask.py`'s
    # at-once asker, so `TestTheAuthorityChannel` watches them too. The truth
    # enters where the bases are drawn and the runs scored
    # (`model_edit/material.py`, `model_edit/gates.py` and `model_edit/score.py`),
    # through `edit/material.py`'s family and its `hidden_member`, never the
    # oracle by name.
    "model_edit/texts.py",
    "model_edit/loop.py",
    "model_edit/run.py",
    # Added 2026-12-28 with PLAN_MODEL_DRIFT.md, in which the same model writes
    # the repair when a policy changes halfway and when the reviewer misreads a
    # rule (§3 of the plan). Its messages carry the list the run stands at, from
    # one of twenty new generated policies or from its copy with six damages, how
    # many decisions of each rule nobody complained about, and at each notice the
    # queue the reviewer names, by PLAN_CORRECTIONS.md's one route: the ticket's
    # label, or in `misread` the misread rule's. No manual is sent, and no text
    # says which group a run is of. These three modules build every message and
    # send them through `corrections/ask.py`'s at-once asker, so
    # `TestTheAuthorityChannel` watches them too. The truth enters where the
    # policies are drawn and the runs scored (`model_drift/material.py`,
    # `model_drift/gates.py` and `model_drift/score.py`), through
    # `edit/material.py`'s family, never the oracle by name.
    "model_drift/texts.py",
    "model_drift/loop.py",
    "model_drift/run.py",
    # Added 2026-12-29 with PLAN_GROWN.md, in which the same model writes the
    # repair of a list that one of this project's loops grew, and of a damaged
    # copy of the hidden policy as wrong (§3 of the plan). Its messages carry the
    # list the run stands at, which starts as one of those, under the queues' own
    # names, how many decisions of each rule nobody complained about, and at each
    # notice the ticket's label, by PLAN_CORRECTIONS.md's one route. A copy's
    # rules are mostly the policy's own, as in `model_edit/`'s `project` group. No
    # manual is sent, and no text says which group a run is of. These three
    # modules build every message and send them through `corrections/ask.py`'s
    # at-once asker, so `TestTheAuthorityChannel` watches them too. The truth
    # enters where the copies are drawn and the runs scored (`grown/material.py`,
    # `grown/gates.py` and `grown/score.py`), through `edit/material.py`'s
    # `hidden`, never the oracle by name.
    "grown/texts.py",
    "grown/loop.py",
    "grown/run.py",
    # Added 2026-12-30 with PLAN_REWRITE.md, in which the same model writes a
    # list that one of this project's loops grew again, whole, in one answer (§3
    # of the plan). Its message carries the list, as the loop left it or as a
    # repair with no model left it, under the queues' own names, how many
    # decisions of each rule nobody complained about, and each noticed ticket
    # with its label, by PLAN_CORRECTIONS.md's one route. No manual is sent.
    # These three modules serve the arrivals, build every message and send them
    # through a subclass of `corrections/ask.py`'s at-once asker, for its budget
    # alone, so `TestTheAuthorityChannel` watches them too. The truth enters
    # where the answers are scored (`rewrite/gates.py` and `rewrite/score.py`),
    # through `edit/material.py`'s `hidden`, never the oracle by name.
    "rewrite/material.py",
    "rewrite/texts.py",
    "rewrite/ask.py",
]

# The names that carry the hidden policy in code without being the oracle's
# own: its DSL transcription, the module that holds it, and the edges derived
# from its layer order. The authority channel's proposer path may import none.
POLICY_IN_CODE = {"HIDDEN_DSL", "ceiling_check", "hidden_priority"}
AUTHORITY_CHANNEL = ONLINE_LOOP[-68:]


def imports_of(path: Path) -> set[str]:
    """Names imported by the module: both the module and the symbols."""
    tree = ast.parse(path.read_text(), filename=str(path))
    names: set[str] = set()
    for nodo in ast.walk(tree):
        if isinstance(nodo, ast.Import):
            for a in nodo.names:
                names.update(a.name.split("."))
        elif isinstance(nodo, ast.ImportFrom):
            if nodo.module:
                names.update(nodo.module.split("."))
            for a in nodo.names:
                names.add(a.name)
    return names


class TestTheOnlineLoopDoesNotSeeTheOracle(unittest.TestCase):

    def test_no_online_component_imports_the_policy(self):
        for rel in ONLINE_LOOP:
            with self.subTest(rel):
                filtered = imports_of(REPO / rel) & ORACLE
                self.assertEqual(filtered, set(),
                                 f"{rel} importa del oraculo: {filtered}")

    def test_the_watched_files_exist(self):
        """If somebody renames a module, the test above would silently stop
        watching it."""
        for rel in ONLINE_LOOP:
            with self.subTest(rel):
                self.assertTrue((REPO / rel).is_file(), f"falta {rel}")

    def test_who_may_see_it(self):
        """Measuring offline and labelling the record do consult the oracle. The
        test pins the list so that growing it is a decision, not an oversight."""
        allowed_names = {
            "harness/shadow.py",            # labels the record, does not decide
            "harness/cache_baseline.py",    # baseline: caches the truth as if the LLM gave it
            "harness/ceiling_check.py",     # offline measurement
            "harness/subsumption_check.py",
            "harness/learned_subsumption.py",
            # offline: the default-rule control, added 2026-08-29. It measures
            # the same ceiling as `ceiling_check.py` with the catch-all at its
            # true rank, so it needs `true_action` to score — and only to score.
            # The RANKING it introduces is oracle-free by construction: vacuity
            # is read off DOMAINS and the rule itself. That is what makes it a
            # control on the encoding rather than a criterion handed the answer,
            # and it is stated in the module's docstring.
            "harness/default_rule_control.py",
            "run_experiment.py",
            "rung2/shadow2.py",
            "rung2/ceiling_check2.py",
            # offline: the same ceiling on the exhaustive space, added
            # 2026-08-29. It scores, and only scores: the engine it measures is
            # built by hidden_priority from the layer order, which is where this
            # rung's knowledge of the truth already lived and openly.
            "rung2/ceiling_check2_space.py",
            # offline: the labelled pair benchmark. Added 2026-08-24, and
            # deliberately. It imports true_action and true_rule_id to build the
            # KEY of a benchmark — which of two rules the hidden policy makes win
            # over the region where they compete, and which earlier-layer rule
            # owns that region when neither does. It decides nothing, no component
            # of the online loop imports it, and the key it writes is in the record
            # openly: that is what makes it a benchmark rather than a leak.
            "rung2/pair_benchmark.py",
            "rung3/order_search.py",
            "rung3/budget_and_balance.py",
            "rung3/optimizer_check.py",   # offline: the optimizer's own ceiling
            # offline: the weighted optimizer's ceiling. Added 2026-08-13, and
            # deliberately: it first tried to count the classes off the masks to
            # avoid this import, and the masks give the per-class CEILING, which
            # equals the class size only where every case is winnable — true of
            # the hidden policy, false of the 577 rules by 98 cases in 1005.
            # Avoiding the oracle bought nothing and cost a defect the gate
            # could not see.
            "rung3/optimizer_check_wt.py",
            "rung3/order_search_ls.py",   # offline: labels the two instances
            "rung4/feedback.py",
            # offline: the ILP instances, added 2026-08-30. It LABELS the
            # examples — the supervision the plan declares, and which the
            # proposer never received: it decided each queue itself (§5's
            # erratum of FINDINGS_ILP.md, 2026-10-10) — and it is deliberately
            # the only module in `ilp/` that may. `induce.py` takes bitmasks and
            # nothing else, `I-g3` checks that on its signature and on its
            # imports, and `tests/test_ilp.py` pins it: a competitor that could
            # see the hidden rules would not be a competitor.
            "ilp/instances.py",
        }
        found = set()
        for root in ("harness", "rung2", "rung3", "rung4", "sensitivity",
                     "ilp", "reuse", "fidelity", "edges", "primacy", "why",
                     "authorship", "overlap", "blind", "screen", "bound",
                     "ranking", "students", "escalations",
                     "spotcheck", "unreached", "manual", "apply",
                     "queue_alone", "first_match", "reasoned_rule",
                     "reasoned_loop", "channel", "placement", "whole",
                     "halves", "corrections", "ranked", "cause", "impasse",
                     "decided", "reported", "default", "missing", "questions",
                     "nested", "erring", "again", "reviewer", "family", "handed",
                     "edit", "model_edit", "selfcheck", "drift",
                     "model_drift", "grown", "rewrite", "real_lists",
                     "real_drift", "real_model", "real_births",
                     "real_capable", "real_asking"):
            for f in (REPO / root).rglob("*.py"):
                if "__pycache__" in f.parts:
                    continue
                if imports_of(f) & ORACLE:
                    found.add(str(f.relative_to(REPO)))
        if imports_of(REPO / "run_experiment.py") & ORACLE:
            found.add("run_experiment.py")
        found.discard("harness/hidden_policy.py")
        self.assertEqual(found, allowed_names)


class TestTheAuthorityChannel(unittest.TestCase):
    """`PLAN_MANUAL.md` gives the proposer the policy, and says by which route.
    These tests hold it to that route: the frozen text, and nothing in code."""

    def test_the_sixty_eight_modules_are_the_ones_watched(self):
        """`PLAN_MANUAL.md`'s five, since 2026-10-23 `PLAN_APPLY.md`'s two, since
        2026-10-24 `PLAN_QUEUE_ALONE.md`'s two, since 2026-10-25
        `PLAN_FIRST_MATCH.md`'s two and `PLAN_REASONED_RULE.md`'s two, since
        2026-10-31 `PLAN_REASONED_LOOP.md`'s three, since 2026-11-04
        `PLAN_CHANNEL.md`'s two, since 2026-11-07 `PLAN_PLACEMENT.md`'s three,
        since 2026-11-09 `PLAN_WHOLE.md`'s two, since 2026-11-10
        `PLAN_HALVES.md`'s two, since 2026-11-12 `PLAN_CORRECTIONS.md`'s five,
        which send the same texts again, and in one arm a label, since
        2026-11-18 `PLAN_RANKED.md`'s four, which send that plan's again, and
        since 2026-11-25 `PLAN_CAUSE.md`'s two, which send `PLAN_HALVES.md`'s
        texts again, and two notices, since 2026-11-28 `PLAN_IMPASSE.md`'s two,
        which send `PLAN_PLACEMENT.md`'s texts again, and one of the notices at
        the impasses, since 2026-11-30 `PLAN_DECIDED.md`'s three, which send
        `PLAN_CAUSE.md`'s texts again, and two notices that name a base's
        decision, and since 2026-12-01 `PLAN_REPORTED.md`'s two, which send
        `PLAN_PLACEMENT.md`'s texts again, and the notice that names the decision
        at the reported errors, since 2026-12-03 `PLAN_DEFAULT.md`'s two, which
        send `PLAN_CAUSE.md`'s texts again, and two sentences about a rule that
        holds others, since 2026-12-05 `PLAN_MISSING.md`'s two, which send
        `PLAN_PLACEMENT.md`'s texts again, and one of those sentences after the
        notice at the impasses, since 2026-12-09 `PLAN_REVIEWER.md`'s two,
        which send `PLAN_QUEUE_ALONE.md`'s plain question at level 1 again,
        since 2026-12-10 `PLAN_FAMILY.md`'s three, which send
        `PLAN_FIRST_MATCH.md`'s, `PLAN_MANUAL.md`'s compile's and
        `PLAN_REVIEWER.md`'s texts again, to two models, and since 2026-12-11
        `PLAN_HANDED.md`'s four, which send `PLAN_PLACEMENT.md`'s,
        `PLAN_REPORTED.md`'s and `PLAN_CORRECTIONS.md`'s texts again under level
        2's prose, from a base the model compiled from it, and `PLAN_MANUAL.md`'s
        compile at level 2, with a label in one arm and one ask, since
        2026-12-18 `PLAN_MODEL_EDIT.md`'s three, which send no manual: the list a
        run stands at, from a damaged base, and the reviewer's queue at each
        notice, since 2026-12-28 `PLAN_MODEL_DRIFT.md`'s three, which send that
        and, in one arm, how many decisions of each rule nobody complained
        about, since 2026-12-29 `PLAN_GROWN.md`'s three, which send all of that
        of a list a loop grew or of a damaged copy of the policy, and since
        2026-12-30 `PLAN_REWRITE.md`'s three, which send it once, whole, of a
        list a loop grew."""
        self.assertEqual(AUTHORITY_CHANNEL, ["manual/levels.py", "manual/prompts.py",
                                             "manual/compile.py", "manual/ask.py",
                                             "manual/run.py", "apply/prompts.py",
                                             "apply/ask.py", "queue_alone/prompts.py",
                                             "queue_alone/ask.py", "first_match/prompts.py",
                                             "first_match/ask.py", "reasoned_rule/prompts.py",
                                             "reasoned_rule/ask.py", "reasoned_loop/protocol.py",
                                             "reasoned_loop/loop.py", "reasoned_loop/run.py",
                                             "channel/loop.py", "channel/run.py",
                                             "placement/protocol.py", "placement/loop.py",
                                             "placement/run.py", "whole/protocol.py",
                                             "whole/run.py", "halves/prompts.py",
                                             "halves/ask.py", "corrections/protocol.py",
                                             "corrections/loop.py", "corrections/prompts.py",
                                             "corrections/run.py", "corrections/ask.py",
                                             "ranked/engine.py", "ranked/loop.py",
                                             "ranked/run.py", "ranked/ask.py",
                                             "cause/prompts.py", "cause/ask.py",
                                             "impasse/protocol.py", "impasse/run.py",
                                             "decided/errors.py", "decided/prompts.py",
                                             "decided/ask.py", "reported/protocol.py",
                                             "reported/run.py", "default/prompts.py",
                                             "default/ask.py", "missing/protocol.py",
                                             "missing/run.py", "reviewer/prompts.py",
                                             "reviewer/ask.py", "family/prompts.py",
                                             "family/askers.py", "family/ask.py",
                                             "handed/seed.py", "handed/protocol.py",
                                             "handed/run.py", "handed/ask.py",
                                             "model_edit/texts.py", "model_edit/loop.py",
                                             "model_edit/run.py", "model_drift/texts.py",
                                             "model_drift/loop.py", "model_drift/run.py",
                                             "grown/texts.py", "grown/loop.py",
                                             "grown/run.py", "rewrite/material.py",
                                             "rewrite/texts.py", "rewrite/ask.py"])

    def test_no_proposer_path_module_imports_the_policy_in_code(self):
        for rel in AUTHORITY_CHANNEL:
            with self.subTest(rel):
                found = imports_of(REPO / rel) & (ORACLE | POLICY_IN_CODE)
                self.assertEqual(found, set(), f"{rel} importa la politica: {found}")

    def test_the_policy_reaches_the_prompts_only_through_the_frozen_files(self):
        """Every prompt the package sends is a function of v1, the domain and
        the three files: replacing the files' contents changes the manual
        block, and nothing else in the prompt."""
        from unittest import mock

        from manual import levels, prompts

        texts = {"catalogue": "A", "prose": "B", "rules": "C"}
        with mock.patch.object(levels, "part", side_effect=lambda name: texts[name]):
            self.assertEqual(prompts.block(3), prompts.MANUAL_HEADER + "\n\nC")
            self.assertEqual(prompts.block(2), prompts.MANUAL_HEADER + "\n\nA\n\nB")
            self.assertNotIn("H01", prompts.loop_system_prompt(3))
            self.assertNotIn("H01", prompts.compile_system_prompt(3))

    def test_plan_apply_sends_the_manual_only_through_the_frozen_files(self):
        """`PLAN_APPLY.md`'s prompts carry the level's text as the loop's did,
        and nothing of the policy besides: replacing the files changes the
        system prompt's block, in both arms, and the user message not at all."""
        from unittest import mock

        from apply import prompts as aprompts
        from harness.domain import generate_corpus
        from manual import levels, prompts

        case = generate_corpus(1, seed=17)[0]
        before = aprompts.ticket_ask("t", 3, case)
        texts = {"catalogue": "A", "prose": "B", "rules": "C"}
        with mock.patch.object(levels, "part", side_effect=lambda name: texts[name]):
            after = aprompts.ticket_ask("t", 3, case)
            self.assertIn(prompts.MANUAL_HEADER + "\n\nC", after.system)
            self.assertNotIn("H01", after.system)
            self.assertEqual(after.user, before.user)


class TestTheRung4Channel(unittest.TestCase):
    """The channel is the artefact that contains the risk: if the oracle slips
    in somewhere else, rung 4 measures full supervision."""

    def test_feedback_is_the_only_rung_4_module_touching_the_oracle(self):
        tocan = {f.name for f in (REPO / "rung4").glob("*.py")
                 if imports_of(f) & ORACLE}
        self.assertEqual(tocan, {"feedback.py"})

    def test_the_learner_does_not_receive_the_truth(self):
        """`greedy_from_reports` only sees {case -> reported action}: its
        signature does not admit the true labels by any route."""
        import inspect

        from rung4.sweep import greedy_from_reports

        params = list(inspect.signature(greedy_from_reports).parameters)
        self.assertEqual(params, ["rules", "pool", "reported", "action", "born"])
        self.assertNotIn("truth", params)

    def test_the_channel_emits_less_than_the_truth(self):
        """Its output is strictly poorer: a subset of the cases, and with noise.
        With coverage 0 it emits nothing."""
        from harness.domain import generate_corpus
        from rung4.feedback import Channel

        corpus = generate_corpus(50, seed=17)
        window = list(range(50))
        decisions = {i: "T1_GENERAL" for i in window}
        empty = Channel(coverage=0.0, seed=1).observe(corpus, window, decisions)
        self.assertEqual(empty, {})
        full_one = Channel(coverage=1.0, asymmetry=1.0, seed=1).observe(
            corpus, window, decisions)
        self.assertLessEqual(len(full_one), len(window))

    def test_the_asymmetry_conditions_the_labels_on_the_errors(self):
        """With asymmetry 0 only INCORRECT decisions are observed. It is what
        keeps the channel from being the oracle, and what makes the labelled set
        not i.i.d."""
        from harness.domain import generate_corpus
        from harness.hidden_policy import true_action
        from rung4.feedback import Channel

        corpus = generate_corpus(200, seed=17)
        window = list(range(200))
        decisions = {i: true_action(corpus[i]) for i in window}   # perfect pi0
        rep = Channel(coverage=1.0, asymmetry=0.0, seed=1).observe(
            corpus, window, decisions)
        self.assertEqual(rep, {}, "una pi0 que no falla no genera etiqueta alguna")


if __name__ == "__main__":
    unittest.main()
