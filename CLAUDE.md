# Context for Claude Code

## What this project is

An experiment on **adaptive policy compilation**: a cheap symbolic engine
resolves the cases it covers; when it fails to cover one (an impasse), an LLM
acts and writes a new rule so that next time it does cover it.

**Four rungs and two further threads are closed, and none of their figures are in
this file.** What is established, on which surface it was measured, what was
withdrawn and why, and what is open: `STATUS.md`. Each figure it indexes belongs
to a FINDINGS record that owns it and carries its dated errata in place. **Read
`STATUS.md` before proposing anything, and read the erratum before citing any
number.**

**No figure belongs in this file, and none is to be added.** This one is loaded
into every session and framed as authority, so a number written here is taken as
fact by a reader who has no reason to click through to the record — and when the
record is corrected by an erratum, the copy here goes stale in silence, with no
test able to catch it. A figure has exactly two homes: the FINDINGS that owns it
and `STATUS.md`, which indexes it. What this file carries instead is the hard
rules, the operating procedure and the mandatory stops.

**The rest of this file describes the operating procedure of rung 1**, which
remains valid as a procedure but **not** as the status of the project.

Read `README.md` before touching anything. `IDEAS.md` keeps the list of what is
open.

**Before writing a new analytical document, read the three that already exist.**
`ARBITRATION_REPORT.md` — which rule wins when several match and disagree —
`CHAT_SUMMARY.md` — the conversation of August 11, 2026, with the errata it has
issued against itself since — and `EXTERNAL_REVIEW.md` — the 2026-08-29 reading
from outside the project, adjudicated against the code, with the plan that came
out of it. None owns a figure, all carry their errata in place, and the record
wins wherever one disagrees with it. §9.8 of the first records that it re-derived
three of the second's corrections by another route without knowing them; §4, rule
C of `PLAN_PAIRWISE.md` makes reading them a step and not a suggestion. **It has
now happened twice** — §1.4 of the third restates a limit §9.1 of the first
already carried — so **do not make it a fourth time.** They are indexed nowhere
but the README's structure tree and the section *Three documents that read the
records instead of adding to them*, which is why the pointer is here.

**The operating procedure of rungs 2, 3 and 4 is not in this file**, which only
describes that of rung 1. It is in the README, section "Reproducing the four
rungs". Everything in those three rungs costs zero API calls and runs on the
standard library:

    python3 -m rung2.ceiling_check2      # hybrid engine ceiling
    python3 -m rung2.ceiling_check2_space  # the same, on the exhaustive space
    python3 -m rung3.order_search        # coverage bound and searched order
    python3 -m rung4.sweep               # feedback-channel sweeps

The optimizer audit of August 8, 2026 adds four more, also free. The first is
blocking in the same sense as `harness.ceiling_check`: it measures the
instrument before the instrument measures anything else.

    python3 -m rung3.optimizer_check     # optimizer ceiling: must give 1.0000
    python3 -m rung3.order_search_ls     # rung 3 with the declared optimizer
    python3 -m rung4.sweep_ls            # rung 4 with the declared optimizer
    python3 -m rung3.order_search_ls --full-space-search

**The pairwise-judgement thread of `PLAN_PAIRWISE.md` closed on August 24, 2026**
with three signed rows adjudicated. Its procedure is the plan itself; its
write-ups are `results2/FINDINGS2.md` (Stages C and D) and `results3/FINDINGS3.md`
§§6-10. **`PAIRWISE_WRITEUP.md` presents that thread and the next one as a single
result** — it owns no figure and is not one of the three analytical documents
above; it is what those fifteen sections say when read together.
**`LOOP_WRITEUP.md` does the same for the founding-question threads**, from
`PLAN_REUSE.md` to `PLAN_GROWN.md`, and is not one of the three either. Read it
before writing another synthesis of them. Almost all of the pairwise thread is free:

    python3 -m rung3.floor_by_pool          # blocking six-row reproduction gate
    python3 -m rung2.pair_benchmark         # the labelled pairs and witnesses
    python3 -m rung3.queue_hierarchy_floor  # what a queue ranking alone scores
    python3 -m rung2.pair_judgement_baselines
    python3 -m rung3.declared_order         # the three scorings and the control
    python3 -m rung3.edge_direction
    python3 -m rung3.edge_budget

**A second thread, `PLAN_PROPOSER_1600.md`, closed on August 26, 2026** with four
more signed rows — the first of the two that were signed *before* the calls rather
than written after them. Its write-up is `results3/FINDINGS3.md` §11, which also
carries a dated erratum to §10. Its scoring is free and reads answers already paid
for:

    python3 -m rung2.pair_sample_1600       # the nested 1,600-pair sample, gated
    python3 -m rung3.edge_direction --source results2/pair_judgement_1600.json \
        --out results3/edge_direction_1600.json --split results2/pair_sample_1600.json
    python3 -m rung3.declared_order --source results2/pair_judgement_1600.json \
        --out results3/declared_order_1600.json --split results2/pair_sample_1600.json \
        --accuracy results3/edge_direction_1600.json

**The sensitivity sweep of `PLAN_SENSITIVITY.md` closed on August 29, 2026** with
five signed rows adjudicated — the first pre-registered work outside the pairwise
threads. Its record is `results_sensitivity/FINDINGS_SENSITIVITY.md`. Free, two
minutes, and the first command is blocking in the same sense as
`harness.ceiling_check`: it killed the plan's original family design before any
row was read, which is why §1 of that plan carries a signed amendment.

    python3 -m sensitivity.generator_check   # A-g1..A-g4; must pass first
    python3 -m sensitivity.sweep             # refuses to write while unsigned

**That gate counts signatures rather than stopping at the first.** The plan has
two — §0's table and §1's amendment — and a gate that read only the first would
find §0 signed and report `ok` over an unsigned §1. Do not copy
`gate_signature` from `rung2/pair_judgement.py` into a plan with more than one.

**ILP as a competitor closed on August 30, 2026**, opened by Sergi and
pre-registered as `PLAN_ILP.md`. Four signed rows; its record is
`results_ilp/FINDINGS_ILP.md`. Free, seconds, and the first command is blocking:
it killed the search method the plan itself declared, which is why §1 of that plan
carries a signed amendment.

    python3 -m ilp.induce_check   # I-g1..I-g4; must pass first
    python3 -m ilp.compare        # refuses to write while unsigned
    python3 -m ilp.labels         # POST-HOC: who had the labels (FINDINGS_ILP §5)
    python3 -m ilp.margin         # POST-RUN: where the inducer's margin comes from (§7)
    python3 -m ilp.chosen         # POST-RUN: the inducer on the proposer's queues (§8)

**`requirements-ilp.txt` is not `requirements.txt` and must not be merged into
it.** That file is the environment the paid records were produced with. The
inducer runs on the standard library; `clingo` is pinned separately and is needed
only to reproduce the encoding `I-g1` rejected.

**Its fourth asymmetry was declared even, and it was not.** §6 of `PLAN_ILP.md`
said the proposer received the true queue of each case, as the inducer did, and
called that checked. It never does: `OpenRouterProposer.propose` drops
`true_action_hint`, which only the mocks use, and `tests/test_llm_path.py` already
pinned that. `FINDINGS_ILP.md` carries the erratum in §5 and measures what it
changes in §§7-8. The inducer's whole win on the arrivals came from test cases it
had been handed with their label, and trained on the proposer's own queues it
lost to the proposer's rules even in arrival order. **A competitor handed the
label is not matched to a proposer that had to choose it.** A plan that sets a
baseline against the proposer should do four things:

- say in §0 which side had the label;
- check that against the code rather than recall it;
- say how far the baseline's training examples reach into the test split;
- run the control on the proposer's own answers.

**Three follow-ups closed that thread's remaining routes**, §§12-14 of the same
record, all free and all POST-RUN — they carry expectations but no signed row, so
none of them is on `STATUS.md`'s scoreboard:

    python3 -m rung3.edge_sides         # what each side of the split BUYS
    python3 -m rung3.mfas_compilation   # the answers, or the compilation?
    python3 -m rung3.edge_dropping      # does deliberate dropping beat chance
    python3 -m rung3.answer_asymmetry   # why it names rule_b more often (§15)
    python3 -m rung3.filter_headroom    # what §14's instrument could show (§16)
    python3 -m rung3.filter_space       # §16's cuts over the space (§17)
    python3 -m rung3.identical_rules    # rules written twice (§18)
    python3 -m rung3.copy_births        # why rung 1 wrote them again (§19)

**§16 qualifies §14.** It measures what a perfect, oracle-chosen selection of the
same edges scores against chance on §14's cell, and it barely moves the order. So
§14's *nothing chooses better than chance* means the selection was untestable at
this budget, not ruled out. Read §16 before citing §14 as an elimination.

**§17 qualifies §16 in turn.** Over the space, §16's one lead, dropping the
edges whose stated reason is a queue's importance, reverses, and moves the order
further than any selection moved it on the corpus: those are the edges that
name `SECURITY_INCIDENT` the winner. And §16's oracle is the best selection *by
direction*, not the best selection: over the space truth-free cuts land on both
sides of the band it draws. Read §17 before citing §16's lead or its ceiling.

**§14 narrows a signed row without moving it.** `B-b` was signed against a free
queue ranking's 0.4824, and §14 measures that a *perfect* follower of the
proposer's own revealed ranking scores about 0.44 at this budget, because 1,479
declared pairs are 4.6% of the 31,850 that could carry an edge. The two are not
one ranking: §14's erratum of 2026-10-17 says so, and gives the second ranking's
own figure. The row stays refuted exactly as signed; what it means is
narrower than it reads, and `STATUS.md` says so beside the row rather than only in
the FINDINGS.

**The exception is `rung2/pair_judgement.py`, which spends** — and since
2026-09-29 so does `reuse/run.py`, since 2026-10-02 `fidelity/ask.py`, since
2026-10-05 `authorship/run.py`, since 2026-10-06 `overlap/run.py`, since
2026-10-10 `blind/run.py`, since 2026-10-14 `screen/ask.py`, since
2026-10-17 `ranking/ask.py`, since 2026-10-21 `manual/ask.py` and
`manual/run.py`, since 2026-10-23 `apply/ask.py`, since 2026-10-24
`queue_alone/ask.py`, since 2026-10-25 `first_match/ask.py` and
`reasoned_rule/ask.py`, since 2026-10-31 `reasoned_loop/run.py`, since
2026-11-05 `channel/run.py`, since 2026-11-07 `placement/run.py`, since
2026-11-09 `whole/run.py`, since 2026-11-10 `halves/ask.py`, and since
2026-11-12 `corrections/run.py` and `corrections/ask.py`, and since 2026-11-18
`ranked/run.py` and `ranked/ask.py`, and since 2026-11-25 `cause/ask.py`, and
since 2026-11-28 `impasse/run.py`, and since 2026-11-30 `decided/ask.py`, and
since 2026-12-02 `reported/run.py`, and since 2026-12-03 `default/ask.py`, and
since 2026-12-05 `missing/run.py`, and since 2026-12-09 `reviewer/ask.py`, and
since 2026-12-10 `family/ask.py`, and since 2026-12-11 `handed/run.py` and
`handed/ask.py`, and since 2026-12-18 `model_edit/run.py`, and since 2026-12-28
`model_drift/run.py`, and since 2026-12-29 `grown/run.py`, and since 2026-12-30
`rewrite/ask.py`, and since 2026-12-31 `real_model/run.py`, and since 2027-01-01
`real_capable/ask.py`, all thirty-eight below. It refuses to run while §0 of **the plan that governs the run** is
unsigned — `PLAN_PAIRWISE.md` for Stage D, `PLAN_PROPOSER_1600.md` for a
`--sample` run — a gate that stops before the client is even constructed, with no
flag that skips it, and `--dry-run` builds every question, runs every gate and
spends nothing. **The plan is an argument because there is more than one**: until
2026-08-25 the gate read `PLAN_PAIRWISE.md` whatever it was gating, so a 1,600-pair
run would have found that closed thread's signature, reported `ok`, and spent
1,200 calls on rows nobody had signed. A gate that reads the wrong file is worse
than no gate, because it is believed.

Do not remove that gate and do not sign any plan: hard rule 2 below, and §0 of
each plan restates it. A model may draft a band and may not sign it.

**`PLAN_REUSE.md` closed on 2026-09-30: the founding question, on rung 2's
engine.** Six signed rows: five adjudicated, one reported. Sergi signed §0 on
2026-09-29 and an amendment to §1 on 2026-09-30, each before any figure it
governs existed. The amendment says the proposer's calls do not reason: the hosted
model now reasons by default and spends the answer's budget on it. The record is
`results_reuse/FINDINGS_REUSE.md`, and `STATUS.md` indexes its figures. **Stages A
and C are free and reproduce from the committed records. Stage B spent**: its
records are guarded, and a re-run neither overwrites them nor gives the same draws
back, so a paid run does not start without Sergi asking for it. The first command
is blocking and writes nothing. Every writer in `reuse/` refuses while the plan
carries a blank signature line; the gate reads `PLAN_REUSE.md` and no other plan,
counts every such line, and requires both signatures:

    python3 -m reuse.run --dry-run            # U-g1..U-g4; must pass first
    python3 -m reuse.readout                  # Stage A, free
    python3 -m reuse.score                    # Stage C, free, from the runs
    python3 -m reuse.structure                # POST-RUN: the bases, read for Stage E
    .venv/bin/python -m reuse.run --smoke     # Stage B: spends — only if asked
    .venv/bin/python -m reuse.run --rep 1     # then 2, then 3 — never side by side

The last three are long runs, because the multi-start repeats the search many
times per instance; the README's reproduction block gives their durations before
you launch one. The four originals are left in place and unmodified, so the
pre-audit figures stay reproducible next to the corrected ones.

**`PLAN_FIDELITY.md` closed on 2026-10-04: the founding question in its cleanest
form.** Six signed rows: five adjudicated, one reported. Sergi signed §0 on
2026-10-02, before any figure it governs existed. It asked whether a compiled
rule decides a later case the way the model would have. It re-asked the model,
under prompt v1 and with reasoning off, on prompts rebuilt from
`PLAN_REUSE.md`'s Stage B records, with every rule that matches the ticket hidden.
The record is `results_fidelity/FINDINGS_FIDELITY.md`, and `STATUS.md` indexes
its figures. **Stages A and C are free and reproduce from the committed records.
Stage B spent**: its records are guarded, and a re-run neither overwrites them
nor gives the same answers back, so a paid session does not start without Sergi
asking for it. Every writer in `fidelity/` refuses while the plan carries a blank
signature line; the gate reads `PLAN_FIDELITY.md` and no other plan and counts
every such line. The first command is blocking and writes nothing:

    python3 -m fidelity.ask --dry-run                   # F-g1..F-g4; must pass first
    python3 -m fidelity.sample                          # Stage A, free
    python3 -m fidelity.score                           # Stage C, free, from the sessions
    .venv/bin/python -m fidelity.ask --session smoke    # Stage B: spends — only if asked
    .venv/bin/python -m fidelity.ask --session births   # then base1, base2, base3, ticket_only

**A session that dies keeps what it paid for.** Answers are appended to a
git-ignored partial file, and the same command resumes there. A run of failed
calls stops a session without recording them, because an outage is not answers.
**A session longer than about half an hour outlives a background command of the
agent's harness**, which ends it at that limit. Run long sessions in Sergi's
terminal, with the key loaded as rule 7 says.

**`PLAN_EDGES.md` closed on 2026-10-05: what the edges the proposer declared at
write time bought.** Four signed rows: three adjudicated, one reported. Sergi
signed §0 on 2026-10-05, before any figure it governs existed. It scored the
edges `PLAN_REUSE.md`'s engine installed in Stage B: on the cases they decided,
against a coin over their directions, and over the function. The record is
`results_edges/FINDINGS_EDGES.md`, and `STATUS.md` indexes its figures.
**Everything in it is free** and reproduces from the committed records. Both
writers in `edges/` refuse while the plan carries a blank signature line, and
the gate reads `PLAN_EDGES.md` and no other plan. The first command is blocking
and writes nothing:

    python3 -m edges.score --dry-run   # W-g1..W-g4; must pass first
    python3 -m edges.score             # the census, W-a to W-c, W-d
    python3 -m edges.readings          # POST-RUN readings of the stage's record

**Its `W-c` counts right decisions, and that rewards resolving.** A flipped edge
leaves its conflict open instead of handing it to the other rule, so a coin
decides fewer cases, not worse ones. The record says so beside the verdict. A
coin control over declared edges should compare accuracy among the cases each
arm resolves. Do not copy that statistic.

**`PLAN_PRIMACY.md` closed on 2026-10-05: where the presentation slot decides
the pairwise answers.** Three signed rows: two adjudicated, one reported. Sergi
signed §0 on 2026-10-05, before any figure it governs existed. It read the
answers `PLAN_PROPOSER_1600.md` paid for, with the truth per pair, after checking
that every slot was the seeded deal. The record is
`results_primacy/FINDINGS_PRIMACY.md`, and `STATUS.md` indexes its figures.
**Everything in it is free** and reproduces from the committed records. Its one
writer refuses while the plan carries a blank signature line, and the gate reads
`PLAN_PRIMACY.md` and no other plan. The first command is blocking and writes
nothing:

    python3 -m primacy.score --dry-run   # L-g1..L-g4; must pass first
    python3 -m primacy.score             # L-a, L-b, the readings of L-c

**In those answers, position, label and the order of the queue names are one
variable.** The rule listed first is always labelled `A`, and its queue is named
first. No reading of them can say why the slot decides, only where, and every
share it reports is a floor. **And its `L-a` chose where to look by an aggregate
split, and the effect was elsewhere.** A plan that looks for a position effect
should select by something that bears on each pair. Do not copy that selection.

**`PLAN_WHY.md` closed on 2026-10-05: what the proposer says it is doing,
against what it does.** Five signed rows: four adjudicated, one reported. Sergi
signed §0 on 2026-10-05, before any held-out sentence was coded. It coded the
sentence the proposer wrote beside each pairwise answer, with a codebook frozen
on a development set, and read the batch answered the next day. The record is
`results_why/FINDINGS_WHY.md`, and `STATUS.md` indexes its figures. **Everything
in it is free** and reproduces from the committed records. Its one writer refuses
while the plan carries a blank signature line, and the gate reads `PLAN_WHY.md`
and no other plan. The first command is blocking and writes nothing:

    python3 -m why.score --dry-run   # Y-g1..Y-g4; must pass first
    python3 -m why.score             # Y-a to Y-d, the readings of Y-e

**Its bands were set on a development set, so its holds say a reading
generalises, not that the drafter foresaw anything.** The scoreboard marks the
row so and gives the ratios without it. A plan built the same way should say so
in its §0, as this one did. **And anchor a codebook's patterns**:
`m[aá]s condiciones` matched inside *"mismas condiciones"*.

**`PLAN_AUTHORSHIP.md` closed on 2026-10-06: Stage E, declaration imposed at
write time.** Five signed rows: three adjudicated, one reported, and one signed
and not adjudicated. Sergi signed §0 on 2026-10-05, before any figure it governs
existed. It ran `PLAN_REUSE.md`'s loop under a protocol that refuses a rule
overlapping another until the proposer declares it an exception to it or a
default under it. The record is `results_authorship/FINDINGS_AUTHORSHIP.md`, and
`STATUS.md` indexes its figures. **Stage C is free and reproduces from the
committed records. Stage B spent**: its records are guarded, and a re-run
neither overwrites them nor gives the same rules back, so a paid run does not
start without Sergi asking for it. Both writers in `authorship/` refuse while
the plan carries a blank signature line, and the gate reads `PLAN_AUTHORSHIP.md`
and no other plan. The first command is blocking and writes nothing:

    python3 -m authorship.run --dry-run            # E-g1..E-g4; must pass first
    PYTHONHASHSEED=0 python3 -m authorship.score   # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m authorship.refused # POST-RUN: the refused declarations
    .venv/bin/python -m authorship.run --smoke     # Stage B: spends — only if asked
    .venv/bin/python -m authorship.run --rep 1     # then 2, then 3 — never side by side

**Its `E-c` was decided by the scorer, not by §0.** The proposer met the
discipline by not overlapping, and one run left the order no room. §0 said only
that such a run has no share. What one such run does to a median of three was
settled in `authorship/score.py`, before the signature, and under any other
reading of that median the row would hold. A plan that adjudicates a median of
a statistic a run can leave undefined should settle that in §0 itself. **And a
plan that charges a proposer for overlapping should expect it to stop.**

**`PLAN_OVERLAP.md` closed on 2026-10-07: Stage E asked again, with the proposer
told to overlap.** Four signed rows: three adjudicated, one reported. Sergi
signed §0 on 2026-10-06, before any figure it governs existed. It ran
`PLAN_REUSE.md`'s loop under v2e: rung 2's v2, which tells the proposer that
overlap is normal, with `PLAN_AUTHORSHIP.md`'s discipline asked only where the
queues differ. The record is `results_overlap/FINDINGS_OVERLAP.md`, and
`STATUS.md` indexes its figures. **Stage C is free and reproduces from the
committed records. Stage B spent**: its records are guarded, and a re-run
neither overwrites them nor gives the same rules back, so a paid run does not
start without Sergi asking for it. Both writers in `overlap/` refuse while the
plan carries a blank signature line, and the gate reads `PLAN_OVERLAP.md` and no
other plan. `authorship/` is called by it and not edited. The first command is
blocking and writes nothing:

    python3 -m overlap.run --dry-run            # O-g1..O-g4; must pass first
    PYTHONHASHSEED=0 python3 -m overlap.score   # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m overlap.readings  # POST-RUN: the run that overlapped
    PYTHONHASHSEED=0 python3 -m overlap.readings_v1  # POST-RUN: the same, over v1
    .venv/bin/python -m overlap.run --smoke     # Stage B: spends — only if asked
    .venv/bin/python -m overlap.run --rep 1     # then 2, then 3 — never side by side

**Its `O-c` holds on one rule of thumb.** Read after the verdicts, nearly all of
its strict pairs are a single declaration about the security keyword, installed
against dozens of rules and counted once per edge. A rate over declared edges
can rest on one declaration: a plan that reads one should say in §0 how it
weighs edges that share a winner. **And §0's rule for a run without room did its
work**: a run had none, and the verdict needed no reading.

**`PLAN_BLIND.md` closed on 2026-10-12: declaration beyond the security
keyword, with the rule drafted blind.** Six signed rows: five adjudicated, one
reported. Sergi signed §0 on 2026-10-11, before any figure it governs existed.
It ran `PLAN_REUSE.md`'s loop under v2b: v2e with the base taken out of the
first call on an impasse, and a placement round that asks for the same rule,
placed against every rule of another queue it overlaps. Every row is read where
`has_security_keyword` is False. The record is `results_blind/FINDINGS_BLIND.md`,
and `STATUS.md` indexes its figures. **Stage C and the POST-RUN reading are free
and reproduce from the committed records. Stage B spent**: its records are
guarded, and a re-run neither overwrites them nor gives the same rules back, so
a paid run does not start without Sergi asking for it. Every writer in `blind/`
refuses while the plan carries a blank signature line, and the gate reads
`PLAN_BLIND.md` and no other plan. `overlap/` and `authorship/` are called by it
and not edited. The first command is blocking and writes nothing:

    python3 -m blind.run --dry-run              # K-g1..K-g4; must pass first
    PYTHONHASHSEED=0 python3 -m blind.score     # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m blind.readings  # POST-RUN: K-d under other directions
    PYTHONHASHSEED=0 python3 -m blind.cycles    # POST-RUN: why run 1 closed cycles
    PYTHONHASHSEED=0 python3 -m blind.closure   # POST-RUN: what the transitive order decides
    PYTHONHASHSEED=0 python3 -m blind.yielding  # POST-RUN: which edge of a cycle yields
    .venv/bin/python -m blind.run --smoke       # Stage B: spends — only if asked
    .venv/bin/python -m blind.run --rep 1       # then 2, then 3 — never side by side

**Its `K-d` reused `O-b`'s fill, and a fill over declared edges rewards
resolving.** Under a forced placement the declared graph resolves nearly the
whole room, and a coin pointing the same edges resolves less of it, because its
directions close cycles. A plan that reads a fill should set it beside the same
edges pointed by a coin and by a ranking, as `blind/readings.py` does after the
fact, and say so in its §0. **And read the free ranking on the same pairs**:
beyond the keyword it pointed them better than the declarations did, as it did
in the pairwise thread. **A signature lives on the plan's branch until it
merges**: a paid command launched from `main` meets an unsigned §0 and refuses,
which is the gate working. **And its cycles were not the list's.**
`blind/cycles.py` bet on pairs inverted inside a placement list. Read POST-RUN,
every cycle contradicted an order the base already held, through a rule the list
never showed. A reading of why something fails should classify every failure by
what closed it before it bets on any one cause.

**`PLAN_SCREEN.md` closed on 2026-10-15: what the screen of compiled rules does
to the model.** Five signed rows: four adjudicated, one reported. Sergi signed §0
on 2026-10-14, before any figure it governs existed. It asked the model, under
prompt v1 and with reasoning off, every ticket of `PLAN_FIDELITY.md`'s draw with
the ticket alone, twice, and set the answers beside that plan's answers with the
screen. Its rows are read on decisions whose tickets nobody had asked without
one. The record is `results_screen/FINDINGS_SCREEN.md`, and `STATUS.md` indexes
its figures. **Stages A and C are free and reproduce from the committed records.
Stage B spent**: its records are guarded, and a re-run neither overwrites them
nor gives the same answers back, so a paid session does not start without Sergi
asking for it. Every writer in `screen/` refuses while the plan carries a blank
signature line, and the gate reads `PLAN_SCREEN.md` and no other plan.
`fidelity/` is called by it and not edited. The first command is blocking and
writes nothing:

    python3 -m screen.ask --dry-run                     # V-g1..V-g4; must pass first
    PYTHONHASHSEED=0 python3 -m screen.sample           # Stage A, free
    PYTHONHASHSEED=0 python3 -m screen.score            # Stage C, free, from the sessions
    .venv/bin/python -m screen.ask --session smoke      # Stage B: spends — only if asked
    .venv/bin/python -m screen.ask --session anchor     # then ticket_only, never side by side

**A gate that compares a recomputed figure with a record must allow for the
interpreter.** CI runs 3.10 beside 3.12, and on 3.10 `V-g1` refused a record
3.12 had written: its standard errors came back a unit in the last place away.
Compare floats with a tolerance, and run the suite on 3.10 before pushing such a
gate. **And its one row argued from continuity across dates was the one
refuted**: without a screen the model moved between two dates, in which answer
it gives and not in how often it is right. Only a pilot asked under both arms on
one day showed that the drift did not carry the result. A plan that compares
answers across dates should ask both arms on one day where it can. **And size a
pilot for the effect it bands**: this plan's pilot undershot the effect its
held-out decisions then showed.

**`PLAN_BOUND.md` closed on 2026-10-17: how much of the residue under rung 3's
coverage bound is slack.** Four signed rows adjudicated, three held and one
refuted, and one reported. Sergi signed §0 on 2026-10-17, before any figure it
governs existed. It packed cycles of cases each of whose right rules are all
wrong for the next, which no order can all get right, into a certificate of
cases every order loses. The certificate was found without a solver, on the
instances the audited search ran on. The record is
`results_bound/FINDINGS_BOUND.md`, and `STATUS.md` indexes its figures.
**Everything in it is free** and reproduces from the committed records. Its one
writer refuses while the plan carries a blank signature line, and the gate reads
`PLAN_BOUND.md` and no other plan. The first command is blocking and writes
nothing:

    python3 -m bound.score --dry-run          # H-g1..H-g4; must pass first
    PYTHONHASHSEED=0 python3 -m bound.score   # H-a to H-d, the readings of H-e

**A certificate is checked before it is believed.** `verify` rebuilds every
case's pattern and capacity from the masks and reaches nothing of the finder's.
The stage stops before writing if a certified bound falls below a score some
order reached. A bound that undercuts an attained score is an instrument
failure, not a row. **Rung 3's hybrid pool is not rung 2's engine**: its
`hibrido` figures cut each case's pool to the undefeated rules and order those
freely. Subsumption edges forced on it close cycles that cost nothing. A plan
that bounds or searches that pool takes its masks from
`rung3/order_search.build_tables` or `rung3/order_search_ls.space_pools`.
**And its `H-d` bet which way a change of surface would go, and it went the
other.** The standing note says arguments that a quantity carries across
surfaces lose. This one argued it breaks, and lost on the direction.

**`PLAN_RANKING.md` closed on 2026-10-17: the ranking of the queues, asked of
the model.** Five signed rows adjudicated, two held and three refuted, and one
reported. Sergi signed §0 on 2026-10-17, before any figure it governs existed.
It asked the model, with reasoning off, for the one order between the eight
queues that decides which wins a contested ticket. The question named the
queues and nothing else, in permuted presentations, and every answer was scored
as a lookup over rung 1's rules. The record is
`results_ranking/FINDINGS_RANKING.md`, and `STATUS.md` indexes its figures.
**Stages A and C are free and reproduce from the committed records. Stage B
spent**: its records are guarded, and a re-run neither overwrites them nor gives
the same answers back, so a paid session does not start without Sergi asking for
it. Every writer in `ranking/` refuses while the plan carries a blank signature
line, and the gate reads `PLAN_RANKING.md` and no other plan. `rung3/`, `rung2/`
and `blind/` are called by it and not edited. The first command is blocking and
writes nothing:

    python3 -m ranking.ask --dry-run                    # M-g1..M-g4; must pass first
    PYTHONHASHSEED=0 python3 -m ranking.sample          # Stage A, free
    PYTHONHASHSEED=0 python3 -m ranking.score           # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m ranking.yielding        # POST-RUN: which edge yields, under its rankings
    .venv/bin/python -m ranking.ask --session smoke     # Stage B: spends — only if asked
    .venv/bin/python -m ranking.ask --session session   # then the session, never side by side

**Asked for an order, the model gave a priority.** The question said the
earlier queue wins a contested ticket. Every answer explained itself by
criticality, and as an arbitration order that order lost to a ranking picked
blind, on the corpus. A plan that asks a model for an order should show it the
order being applied. **And what it states is not what it does.** Its own
pairwise answers follow another order, and its statement contradicts that order
on the pairs those answers decide most one-sidedly. **Its §0 declared a
published rate unseen, because the drafter had read the index that cited a
section and not the section.** That section had given one ranking's figure to
another, and Stage A found it. Read the record a reference comes from before
declaring what is unseen. **And rung 2's pairwise judge does not turn reasoning
off**: a paid run of `rung2/pair_judgement.py` today would spend its answer's
budget reasoning. That is why this plan's client sends `PLAN_REUSE.md`'s
setting.

**`PLAN_STUDENTS.md` closed on 2026-10-18: what the proposer's rules buy over a
learner fitted to its answers.** Five signed rows adjudicated, three held and
two refuted, and one reported. Sergi signed §0 on 2026-10-18, before any figure
it governs existed. It trained three students on the queues the proposer named
at the escalations, and on nothing else: a pruned decision tree whose leaves are
rules of the frozen DSL, a logistic regression, and the cache's retrieval. It
set them beside the rules written from the same answers, on rung 1's record and
on `PLAN_REUSE.md`'s three runs. The record is
`results_students/FINDINGS_STUDENTS.md`, and `STATUS.md` indexes its figures.
**Everything in it is free** and reproduces from the committed records. Its one
writer refuses while the plan carries a blank signature line, and the gate reads
`PLAN_STUDENTS.md` and no other plan. `ilp/`, `rung3/` and `edges/` are called
by it and not edited. The first command is blocking and writes nothing:

    python3 -m students.score --dry-run          # T-g1..T-g4; must pass first
    PYTHONHASHSEED=0 python3 -m students.score   # T-a to T-e, the readings of T-f
    PYTHONHASHSEED=0 python3 -m students.readings  # POST-RUN: the three it left open

**A student of the proposer's answers holds them wherever its tickets reach the
test split.** Trained on every answer, it repeats the proposer there, wrong
where the proposer was; trained on the train half, it reaches nothing. A
baseline fitted to the answers should split the cases its tickets reach from the
rest, and split every set it reports by the same cases: this plan split only its
banded sets, and so could not say how much of the gap between its two sets the
reach is. **The frozen validator caps a rule at eight conditions**, so a learner
written out in the DSL has to merge each path to one condition per attribute.
**And its `T-e` was decided by a median run inside its own noise.** §0's label
said so. A plan that reads a median of three runs should say in §0 what such a
run does to the verdict.

**`PLAN_ESCALATIONS.md` closed on 2026-10-19: what a reviewer's labels at the
escalations buy the order.** Five signed rows adjudicated, four held and one
refuted, and one reported. Sergi signed §0 on 2026-10-19, before any figure it
governs existed. It handed rung 3's search the truth of sets of rung 1's
train-half escalations, at the audit's label budgets and with the audit's own
instrument, and set each beside that record's own random draws at the same
budget. Three rules chose which escalations to label first. The record is
`results_escalations/FINDINGS_ESCALATIONS.md`, and `STATUS.md` indexes its
figures. **Everything in it is free** and reproduces from the committed
records. Its one writer refuses while the plan carries a blank signature line,
and the gate reads `PLAN_ESCALATIONS.md` and no other plan. `rung3/`,
`students/` and `reuse/` are called by it and not edited. The first command is
blocking and writes nothing:

    python3 -m escalations.score --dry-run          # J-g1..J-g4; must pass first
    PYTHONHASHSEED=0 python3 -m escalations.score   # J-a to J-e, the readings of J-f

**Its `J-d` reasoned about which tickets a rule selects without counting
them.** The tickets the most rules match were taken to crowd the common regions
of the test split, and they were two queues' tickets. A selection's make-up is
material: a plan that bands a rule for which cases to label first should count
what the rule selects in its §1, before the signature. **And a thin label read
on draws from populations of different sizes is lopsided.** At the largest
budget the escalations' draws share most of their cases and barely spread. The
label asks each median to lie inside the other side's draws, so it could not
mark thin a difference that lay inside the comparator's spread. A plan that sets
draws from a small population beside draws from a large one should say in §0
how it reads their spread.

**`PLAN_SPOTCHECK.md` closed on 2026-10-19: what a random audit of the
system's decisions buys beside the escalations.** Five signed rows adjudicated,
two held and three refuted, and one reported. Sergi signed §0 on 2026-10-19,
before any figure it governs existed. It handed rung 3's search the truth of
every train-half escalation of rung 1 and of a random draw of the cases rung 1's
engine decided itself, at the optimizer audit's label budgets and in nested
draws. It read each order between the escalations alone and the whole train
half, and the decisions alone beside. The record is
`results_spotcheck/FINDINGS_SPOTCHECK.md`, and `STATUS.md` indexes its figures.
**Everything in it is free** and reproduces from the committed records. Its one
writer refuses while the plan carries a blank signature line, and the gate
reads `PLAN_SPOTCHECK.md` and no other plan. `escalations/`, `rung3/` and
`reuse/` are called by it and not edited. The first command is blocking and
writes nothing:

    python3 -m spotcheck.score --dry-run          # N-g1..N-g4; must pass first
    PYTHONHASHSEED=0 python3 -m spotcheck.score   # N-a to N-e, the readings of N-f
    PYTHONHASHSEED=0 python3 -m spotcheck.readings  # POST-RUN: which tickets teach T3_ENGINEERING

**Its `N-c` banded the median of a quantity an order gets all at once or not at
all.** Such a quantity puts the draws in two clusters, and a line between them
only says which cluster the middle draw fell in. A plan that bands one should
band how many draws get it, and say so in §0. **And a check on names misses a
subscript.** `PLAN_ESCALATIONS.md`'s `J-g2` walked names, so `r["truth"]` would
have passed it. A check that a module reads no truth should read its string
literals too, as `N-g2` does. **And a search over labels leaves a rule no label
reaches where its start put it.** The class `N-c` read turned on one such rule,
read POST-RUN. A reading of what an order learns should ask which labels reach
which rules before it asks how many labels there are.

**`PLAN_UNREACHED.md` closed on 2026-10-20: what the rules no label reaches
hold, and what deferring them buys.** Five signed rows adjudicated, two held and
three refuted, and one reported. Sergi signed §0 on 2026-10-20, before any
figure it governs existed. It took the rules no labelled case matches, which
rung 3's search leaves where its start put them, and moved them in the
escalations' order and the whole train half's: each alone to the front, read
with the truth, and all below every reached rule, without it, beside seeded
random placements of the same rules. The optimizer audit's label curve was read
the same way. The record is `results_unreached/FINDINGS_UNREACHED.md`, and
`STATUS.md` indexes its figures. **Everything in it is free** and reproduces
from the committed records. Its one writer refuses while the plan carries a
blank signature line, and the gate reads `PLAN_UNREACHED.md` and no other plan.
`escalations/`, `spotcheck/`, `rung3/` and `reuse/` are called by it and not
edited. The first command is blocking and writes nothing:

    python3 -m unreached.score --dry-run          # Z-g1..Z-g4; must pass first
    PYTHONHASHSEED=0 python3 -m unreached.score   # Z-a to Z-e, the readings of Z-f
    PYTHONHASHSEED=0 python3 -m unreached.keyword_half  # POST-RUN: what the keyword holds over the space

**Every rule no escalation reaches was written at a test-split ticket.** Rung 1
wrote its rules over all the arrivals, so the base reaches the test split by
birth, which no check on labels sees. Moved on the test split, such a rule
decides its birth ticket with the proposer's own answer: read the move away
from that ticket, as this plan did. **Its `Z-c` summed over rules and held on
one.** A plan that bands a sum over rules should say in §0 what it reads when
one rule carries it. **And a move cannot change what its rules do not decide.**
`Z-d` was settled by a count that reads no truth, how many test cases the moved
rules decide, and it was none. A plan that bands a move should make that count
before signature, and say in §0 why it does not inform the band. **And the
record's greedy does not put a rule no label reaches at the tail.** While a
labelled case is left undecided it takes the rules that score zero in birth
order, so at a small budget its start is mostly birth order. The plan assumed
the tail, and the curve's reading said a swap had carried a rule up from it.
Read POST-RUN, the start had put the rule where it stood, and nothing had
moved it. Rebuild a start before saying where it put a rule. **And over the
space, orders labelled differently differ in the keyword half.** A reading of
a space figure across label sets should split it by the keyword.

**`PLAN_MANUAL.md` closed on 2026-10-21: the authority channel, the policy
given to the proposer at three levels.** Six signed rows adjudicated, three held
and three refuted, and one reported. Sergi signed §0 on 2026-10-21, before any
figure it governs existed.
- **What it asked.** It handed the model the policy, with reasoning off, at
  three levels: a catalogue of what each queue is for, that catalogue with a
  prose manual, and the hidden rules as text. It ran each level, and the bare
  names beside them, in two shapes: compiled once in one answer, and inside
  `PLAN_REUSE.md`'s loop.
- **Where it is written up.** The record is
  `results_manual/FINDINGS_MANUAL.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stages B1 and B2 spent: their records are guarded, and a re-run
  neither overwrites them nor gives the same answers back, so a paid run does
  not start without Sergi asking for it.
- **The gate.** Every writer in `manual/` refuses while the plan carries a
  blank signature line, and the gate reads `PLAN_MANUAL.md` and no other plan.
  `rung2/`, `reuse/`, `edges/`, `blind/` and `rung3/` are called by it and not
  edited.
- **It breaks the oracle's separation on purpose**, through three frozen texts.
  `tests/test_oracle_separation.py` says why, and it forbids the proposer's path
  to import the policy by any name.

The first command is blocking and writes nothing:

    python3 -m manual.run --dry-run                   # G-g1..G-g4; must pass first
    PYTHONHASHSEED=0 python3 -m manual.sample         # Stage A, free
    PYTHONHASHSEED=0 python3 -m manual.score          # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m manual.readings       # POST-RUN: three readings Stage C left free
    PYTHONHASHSEED=0 python3 -m manual.after_readings # POST-RUN: the first, on K-a's own surface
    PYTHONHASHSEED=0 python3 -m manual.notes          # POST-RUN: the notes, on a codebook frozen first
    .venv/bin/python -m manual.ask --session smoke    # Stage B1: spends — only if asked
    .venv/bin/python -m manual.ask --session session  # then the session, never side by side
    .venv/bin/python -m manual.run --smoke            # Stage B2: spends — only if asked
    .venv/bin/python -m manual.run --level 0 --rep 1  # then the runs, in §2.5's order

**Compiled once, the model wrote the policy; through the loop it did not.** What
the loop lacked was not knowledge, and with the rules in front of it the
proposer still partitioned. A plan that tests what a model knows should ask it
in more than one shape, because the shape decided the result.

**A text that numbers its rules invites the proposer to cite them.** The loop's
proposer declared priority against the manual's own identifiers, which are not
rules of the base, and the engine dropped every such declaration. A plan that
hands a model a numbered policy should say in §0 what citing the numbers does.

**Loop runs made back to back from one commit leave every record after the
first with `git_dirty` true**, because each finds the earlier ones not yet
committed. `code_dirty` is what identifies the code, and the FINDINGS should say
so.

**And one run of the control made a row thin.** A plan that sets loops side by
side at three runs a level should say in §0 what a spread between runs as wide
as its gaps does to its lines.

**And read a class on the surface its statistic reads.** `manual/readings.py`
set each birth against its ticket's rule over the whole space, while `K-a`
reads beyond the keyword. There a rule that does not exclude the keyword never
lies inside a lower rule's region, so three of its clauses failed by
construction. `IDEAS.md` carried the lesson from `blind/yielding.py`, and it was
not applied: cut every mask to the statistic's surface before classing on it.

**And a note is its first 280 characters.** `rung2/engine2.py` cuts every note
there, and no loop record keeps a call's text, so a code missing from a note may
lie past the cut. `manual/notes.py` froze its codebook on each level's first
run and read its clauses on the other two. The split was by run because the
proposer repeats its phrasing inside a run. Two clauses set from the first
run's shares failed on the others.

**`PLAN_APPLY.md` closed on 2026-10-24: the rules applied ticket by ticket,
with and without the screen.** Six signed rows adjudicated, five held and one
refuted, and one reported. Sergi signed §0 on 2026-10-23, before any figure it
governs existed.
- **What it asked.** It asked `PLAN_MANUAL.md`'s escalations again on one day,
  with reasoning off, each prompt twice. One arm got the screen the loop showed,
  rebuilt from the records; the other got the ticket alone, under the same
  system prompt. The ticket alone was also asked under the bare names.
- **Where it is written up.** The record is
  `results_apply/FINDINGS_APPLY.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `apply/` refuses while the plan carries a blank
  signature line, and the gate reads `PLAN_APPLY.md` and no other plan.
  `manual/`, `fidelity/` and `rung2/` are called by it and not edited.
- **It sends the manual's texts again**, so its two proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m apply.ask --dry-run                                  # X-g1..X-g4; must pass first
    PYTHONHASHSEED=0 python3 -m apply.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m apply.score                         # Stage C, free, from the passes
    PYTHONHASHSEED=0 python3 -m apply.providers                     # POST-RUN: each row within one provider's answers
    PYTHONHASHSEED=0 .venv/bin/python -m apply.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m apply.ask --session pass1  # then pass2, never side by side

**The screen is the smaller part of what the loop loses applying the rules.**
With the policy in its prompt and no screen, the model still misapplies it at
the escalations, inside a prompt that calls the ticket an impasse and asks for
a rule. A plan that asks why should ask for the queue alone.

**A test must not pin whether its plan is signed.** Two of this package's did,
and the pre-commit hook stopped the signing commit on them. They were fixed in
a commit of their own, before the signature. Pin the count of signature lines,
and the gate's verdicts on fake plans.

**Interleaving two arms does not give them the same providers.** OpenRouter
routed the arms of one pass to different providers in different shares. A plan
that wants providers matched across arms should pin one, which OpenRouter's
provider routing allows, or read its rows within each provider, and say so in
§0. Read POST-RUN on Baidu's answers, this plan's rows kept their sides. **A
row read within one provider is read on fewer decisions**: set the same
decisions, read with every answer, beside it, or the change of decisions reads
as the provider's.

**`PLAN_QUEUE_ALONE.md` closed on 2026-10-24: the queue asked alone, without
a rule to write.** Six signed rows adjudicated, three held and three refuted,
and one reported. Sergi signed §0 on 2026-10-24, before any figure it governs
existed.
- **What it asked.** It asked `PLAN_APPLY.md`'s ticket prompts again on one day,
  each twice, in three arms: the rule-writing prompt, the same impasse framing
  asking for the queue alone, and a plain question for the queue. Each arm ran at
  every level, with level 0 on every escalated ticket.
- **Where it is written up.** The record is
  `results_queue_alone/FINDINGS_QUEUE_ALONE.md`, and `STATUS.md` indexes its
  figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `queue_alone/` refuses while the plan carries a
  blank signature line, and the gate reads `PLAN_QUEUE_ALONE.md` and no other
  plan. `apply/`, `manual/`, `fidelity/` and `rung2/` are called by it and not
  edited.
- **It pins one provider**, through OpenRouter's provider routing with
  fallbacks off. An answer from another provider is recorded and invalid. The
  rule arm is pinned by wrapping the proposer's recorded client.
- **It sends the manual's texts again**, so its two proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m queue_alone.ask --dry-run                                  # QA-g1..QA-g4; must pass first
    PYTHONHASHSEED=0 python3 -m queue_alone.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m queue_alone.score                         # Stage C, free, from the passes
    PYTHONHASHSEED=0 python3 -m queue_alone.orders                        # POST-RUN: where the order errors go
    PYTHONHASHSEED=0 .venv/bin/python -m queue_alone.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m queue_alone.ask --session pass1  # then pass2, never side by side

**Asked for the queue alone, the model still misapplies the list, and by its
order.** It almost always names the queue of a rule the ticket matches, and
often not the first one. A plan that asks why should ask for the rule that
applies, before its queue.

**A retry after a rate limit tells the model its answer was malformed.** v1's
loop retries any failed attempt with its JSON retry message, and this plan's
asker copied it, so answers given after an upstream 429 carry that message. A
plan that pins a provider meets 429s: it should retry a failed call without the
message, and say so in §0.

**Every single capital already names a thread.** This plan's rows carry two,
`QA-a` to `QA-g`, and `tests/test_prose_tables.py` reads one or two capitals
since its package. A thread after it takes two capitals as well.

**`PLAN_FIRST_MATCH.md` closed on 2026-10-25: the first match, asked by name
and with reasoning on.** Six signed rows adjudicated, five held and one refuted,
and one reported. Sergi signed §0 on 2026-10-25, before any figure it governs
existed.
- **What it asked.** It asked `PLAN_QUEUE_ALONE.md`'s plain prompts at level 3
  again on one day, each twice, in three arms: that plan's plain question for
  the queue, the same question asking for the identifier of the rule that
  applies before its queue, and the plain question with reasoning on.
- **Where it is written up.** The record is
  `results_first_match/FINDINGS_FIRST_MATCH.md`, and `STATUS.md` indexes its
  figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `first_match/` refuses while the plan carries a
  blank signature line, and the gate reads `PLAN_FIRST_MATCH.md` and no other
  plan. `queue_alone/`, `apply/`, `manual/`, `fidelity/` and `rung2/` are
  called by it and not edited.
- **It turns reasoning on for one arm**, at high effort and with a budget that
  leaves the answer room, and keeps the reasoning each response carries, whole
  and uncoded. Every other paid call in the tree keeps reasoning off, under
  `PLAN_REUSE.md` §1's amendment.
- **It pins one provider, and retries by cause.** A failed call is retried with
  the same messages after a wait, and only a failed parse with v1's retry
  message.
- **It sends the manual's texts again**, so its two proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m first_match.ask --dry-run                                  # FM-g1..FM-g4; must pass first
    PYTHONHASHSEED=0 python3 -m first_match.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m first_match.score                         # Stage C, free, from the passes
    PYTHONHASHSEED=0 .venv/bin/python -m first_match.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m first_match.ask --session pass1  # then pass2, never side by side

**With reasoning on, the model applies the list it was given.** Without it,
asked to name the rule that applies, it names a lower one, and the queue
follows the name. Every loop and ask since `PLAN_REUSE.md` §1's amendment ran
with reasoning off. A plan that reads what the model does with a policy should
say in §0 whether the model reasons, and why.

**Naming the rule is not deliberation.** An identifier asked before the answer
is chosen as loosely as the answer was, and the answer follows it. A plan that
wants the model to work a step through should give it reasoning, not a field.

**Price a setting nothing has recorded from the smoke run.** This plan's §1
priced its reasoning arm with no recorded call that had reasoned, and was far
off. A plan that buys such a setting should say in §1 that the smoke run
measures it.

**`PLAN_REASONED_RULE.md` closed on 2026-10-25: the rule written with reasoning
on.** Four signed rows adjudicated, three held and one refuted, and one
reported. Sergi signed §0 on 2026-10-25, before any figure it governs existed.
- **What it asked.** It asked `PLAN_QUEUE_ALONE.md`'s rule and plain prompts at
  level 3 again on one day, each twice, in four arms: the rule-writing prompt
  and the plain question, each with reasoning off and on. No prompt is new.
- **Where it is written up.** The record is
  `results_reasoned_rule/FINDINGS_REASONED_RULE.md`, and `STATUS.md` indexes
  its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `reasoned_rule/` refuses while the plan carries
  a blank signature line, and the gate reads `PLAN_REASONED_RULE.md` and no
  other plan. `first_match/`, `queue_alone/`, `apply/`, `manual/`, `fidelity/`,
  `reuse/` and `rung2/` are called by it and not edited.
- **Its asker is `PLAN_FIRST_MATCH.md`'s**, subclassed with this plan's
  settings in its request, so the reasoning setting and the retry by cause are
  that plan's.
- **It reads the rules written over the space**, each alone and reported,
  against the list's first match, which its first check holds to the policy
  at every point.
- **It sends the manual's texts again**, so its two proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m reasoned_rule.ask --dry-run                                  # RR-g1..RR-g4; must pass first
    PYTHONHASHSEED=0 python3 -m reasoned_rule.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m reasoned_rule.score                         # Stage C, free, from the passes
    PYTHONHASHSEED=0 .venv/bin/python -m reasoned_rule.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m reasoned_rule.ask --session pass1  # then pass2, never side by side

**With reasoning on, the loop's own question applies the list, and writes
it.** Asked for a rule, the model that reasons chooses the queue nearly as
often as asked for the queue alone, and the rule it writes is mostly the one
that governs the ticket. A plan for a loop that reasons should say in §0 how
rules transcribed one at a time get their order, since the edges this
proposer declares cite the manual's numbers.

**Two small costs set against each other make a thin row.** `RR-d` asked
whether reasoning shrinks what asking for a rule costs, and both costs were a
few points. A plan that crosses two factors should size the interaction it
bands against the noise of four arms, and say so in §0.

**Two asks an arm price a long arm loosely.** This plan's smoke run put the
reasoning rule arm's pace faster than the passes found it. A plan that prices
a pass from its smoke run should say how few asks the estimate rests on.

**`PLAN_REASONED_LOOP.md` closed on 2026-11-03: the loop with reasoning on.**
Seven signed rows adjudicated, four held and three refuted, and one reported.
Sergi signed §0 on 2026-10-31, before any figure it governs existed, and §5.5's
two amendments on 2026-10-31 and 2026-11-02, each before any figure it governs.
- **What it asked.** It ran `PLAN_REUSE.md`'s loop with level 3's manual and
  reasoning on, three runs an arm, under v1b: a blind first call, then a
  placement round against the base's rules of other queues that the draft
  overlaps.
  - **The impasse arm** had the standing trigger.
  - **The error arm** also escalated a ticket the base decided wrongly. It read
    the ticket's label, and never handed it to the proposer.
- **Where it is written up.** The record is
  `results_reasoned_loop/FINDINGS_REASONED_LOOP.md`, and `STATUS.md` indexes
  its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `reasoned_loop/` refuses while the plan carries
  a blank signature line. The gate reads `PLAN_REASONED_LOOP.md` and no other
  plan, and requires all three signature lines.
- **What it calls.** `first_match/`, `queue_alone/`, `reasoned_rule/`,
  `manual/`, `blind/`, `authorship/`, `reuse/` and `rung2/` are called by it and
  not edited. Its asker is `PLAN_FIRST_MATCH.md`'s, with reasoning on at high
  effort on both calls of an escalation.
- **A run that dies keeps what it paid for.**
  - **An outage.** A call refused for the rate on every attempt is waited out.
    Once every wait is spent it is an outage: the run stops unrecorded, and the
    same command resumes from the git-ignored partial file.
  - **The seconds.** A call served from that file keeps the seconds the file
    kept.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m reasoned_loop.run --dry-run                                  # RL-g1..RL-g3; must pass first
    PYTHONHASHSEED=0 python3 -m reasoned_loop.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m reasoned_loop.score                         # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m reasoned_loop.decided                       # POST-RUN: what each placed edge decides
    PYTHONHASHSEED=0 python3 -m reasoned_loop.unplaced                      # POST-RUN: where the unplaced answers come from
    PYTHONHASHSEED=0 python3 -m reasoned_loop.governed                      # POST-RUN: why its edges sit on regions third rules govern
    PYTHONHASHSEED=0 .venv/bin/python -m reasoned_loop.run --smoke          # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m reasoned_loop.run --arm e --rep 1  # then §2.6's order, never side by side

**With reasoning on, what limits the loop is its trigger.** Asked also where
its base decided wrongly, the loop compiled the policy and the rarest queue.
Under the standing trigger it compiled far less, because it never asks where a
rule decides wrongly. The trigger that compiled it reads the truth of every
arrival, as no deployment could. A plan that bands a trigger should say in §0
what of the truth it reads.

**Pointing each edge right is not deciding right.** Its placements pointed at
their pair's better rule less often than a fixed ranking of the queues
(`RL-e` and `RL-f` refuted). In the error arm the same edges still decided the
order's room better than that ranking, and in one run better than every edge
pointed at its better rule. A plan that bands a direction should report what
the edges decide together, and say in §0 which of the two it adjudicates.
**Read POST-RUN, most of the pairs `RL-e` counted against the proposer decide
nothing**: third rules govern their shared region. **And a reading of what one
edge decides should take the engine's own alternative.** Reversed by masks, an
edge whose reversal closes a cycle leaves points to no rule, and
`reasoned_loop/decided.py`'s first run counted them for the declared direction.

**A placement round must not ask for what the system prompt forbids.** v1b's
round lists every rule of another queue the draft meets, nested ones included,
and refuses an answer that leaves one without a side. Level 3's system prompt
says a rule nested in another needs no declaration. With reasoning on, the
proposer obeyed the system prompt, and most of its unplaced answers were that.
A protocol that asks for a side should list only what the engine can order, or
say what a side against a nested rule means. **It also asks about conflicts the
base has already decided**: read POST-RUN, most of what third rules govern on
the error arm's placed pairs was governed when the pair was listed. What the
error trigger added later was mostly repair, a wrong edge covered by a new rule
instead of turned. **And a codebook read rule by rule
weighs an answer by the rules it lists**: `reasoned_loop/unplaced.py`'s claims
about single rules held on its development runs and failed on the held-out
ones, where the largest answers spoke of the list as a whole.

**A pinned provider can refuse for a day.** One run met a day of refusals for
the rate under the pin. §5.5's first amendment made such a refusal an outage to
wait out and resume, rather than a failed proposal. A plan that pins one
provider should say in §0 how a run that meets a long refusal stops and
resumes, before its smoke run meets one.

**A resumed run timed the replay, not the call.** Its record kept the replay's
time for every call its partial served, and §5.5's second amendment fixed that
for later runs. A plan whose runs resume should test, before the first run,
that a resumed record keeps each call's own seconds.

**A median over a call's attempts should leave out the attempts refused for
the rate**, which carry no tokens. Stage C's median of reasoning tokens counted
them, and read zero for the run that met the rate limits. The FINDINGS gives
the medians over the attempts that reached the model.

**Its runs were launched by the agent, at Sergi's request, detached from the
agent's harness.** A supervisor ran them one at a time, resumed a run an outage
had stopped about once an hour, and never passed the overwrite flag. §1 had
placed every run in Sergi's terminal.

**`PLAN_CHANNEL.md` closed on 2026-11-07: the loop under a trigger a deployment
could have.** Six signed rows adjudicated, five held and one refuted, and one
reported. Sergi signed §0 on 2026-11-05, before any figure it governs existed.
- **What it asked.** It ran `PLAN_REASONED_LOOP.md`'s loop again with level 3's
  manual and reasoning on, under v1b, three runs an arm, the arms alternating
  in one period.
  - **The channel arm** escalated a wrong decision of the base only when that
    case's draw, fixed before the run from a string seed, fell below one half.
    That is rung 4's feedback channel, with no delay and no noise.
  - **The error arm** was `PLAN_REASONED_LOOP.md`'s, run again.
  - **Neither** handed the proposer a label, or told it that the base had erred.
- **Where it is written up.** The record is
  `results_channel/FINDINGS_CHANNEL.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `channel/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_CHANNEL.md` and no other plan, and
  counts every such line.
- **What it calls.** `reasoned_loop/`, `manual/`, `blind/`, `authorship/`,
  `reuse/` and `rung2/` are called by it and not edited. Its proposer and its
  asker are `reasoned_loop/`'s, with that plan's request and its resume.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m channel.run --dry-run                                  # CH-g1..CH-g3; must pass first
    PYTHONHASHSEED=0 python3 -m channel.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m channel.score                         # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m channel.lost                          # POST-RUN: why c r1 lost SECURITY_INCIDENT
    PYTHONHASHSEED=0 python3 -m channel.oncall                        # POST-RUN: why c r2 recalled less ONCALL_ESCALATION
    PYTHONHASHSEED=0 .venv/bin/python -m channel.run --smoke          # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m channel.run --arm e --rep 1  # then §2.3's order, never side by side

**Half the reports compiled the policy in the median run, and not the rarest
queue.** One channel run lost a queue after its reports had come and its drafts
had been right. Under the same draws, a proposer that never errs lost nothing,
so what that run lost was the loop's, not the channel's. A plan that reads a
channel should set every run beside the transcriber under its own draws, as
this one did, or the two cannot be told apart.
**Read POST-RUN, that run's broad drafts were refused.** The keyword's default,
a rule of another queue, had been born before any broad rule of the queue, and
it contains every draft of the queue. Each answer left it out, as the system
prompt says, and v1b's placement round refused the answer, so no broad rule of
the queue was ever born. A protocol that asks for a side against a rule nested
with the draft can lose a whole queue to the order in which its rules were
born. A plan that keeps it should say in §0 what a default born early does.
**And a right edge can be refused.** Read POST-RUN, another channel run lost part
of a rare queue's region to two rules that each declared themselves below the
queue's rule, as the policy orders them. The engine refused both edges for
closing a cycle: the base already reached the other way through rules that do
not match the contested points, so the pair stays unordered there. A reading of
what declarations buy should count the right ones the engine refused.

**A supervisor that stops on a failed push stops the runs.** Git authenticates
here through the Windows credential helper, called through WSL, and one push met
its timeout. Nothing ran until the agent next looked. A supervisor should retry
a push and go on, since the next push carries the commit.

**A resumed record's `started_at` is its last launch's.** A commit message built
from it gave one run the span of its last launch alone. Take a resumed run's
span from its first launch.

**A pinned provider's price can follow its load.** §1 priced the runs at a
listing read days before. Baidu billed more per token in the hours it refused
for the rate. Price a plan from its smoke run's bills, read by generation id,
and say which listing a figure assumes.

**A commit message written from a record can print a row's inputs.** Each run's
message gave its calls, which `CH-f` reads, before Stage C, and the FINDINGS
declares it. A plan whose rows read what the runs print should say in §0 what
the runs' commits may show.

**Its runs were launched by the agent, as §2.5 let Sergi choose.** A supervisor
ran them one at a time and resumed a run an outage had stopped. It committed
each record alone, pushed it to one pull request, and merged that pull request
once CI was green on its last head.

**`PLAN_PLACEMENT.md` closed on 2026-11-08: the placement round that lists only
what the engine can still order, beside v1b.** Six signed rows adjudicated, four
held and two refuted, and one reported. Sergi signed §0 on 2026-11-07, before
any figure it governs existed.
- **What it asked.** It ran `PLAN_CHANNEL.md`'s channel arm again with level 3's
  manual and reasoning on, three runs a round, the rounds alternating, run `k`
  of each under the draws of that plan's c r`k`.
  - **v1b** is that plan's placement round, called and not changed.
  - **v1c** lists a rule of another queue that the draft meets only when
    neither strictly contains the other, and their shared region is not wholly
    governed when the round is listed. A round whose list comes out empty is
    not sent.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with a same-day bridge of first calls asked of Baidu and of DeepInfra.
- **Where it is written up.** The record is
  `results_placement/FINDINGS_PLACEMENT.md`, and `STATUS.md` indexes its
  figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `placement/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_PLACEMENT.md` and no other plan,
  and counts every such line.
- **What it calls.** `channel/`, `reasoned_loop/`, `queue_alone/`, `manual/`,
  `blind/`, `authorship/`, `edges/`, `fidelity/`, `reuse/`, `rung2/` and
  `rung3/` are called by it and not edited. Its proposer and its asker are
  `reasoned_loop/`'s, with this plan's pin.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m placement.run --dry-run                                    # PL-g1..PL-g3; must pass first
    PYTHONHASHSEED=0 python3 -m placement.sample                          # Stage A, free
    PYTHONHASHSEED=0 python3 -m placement.score                           # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m placement.oncall                          # POST-RUN: why the runs under run 3's draws lost ONCALL_ESCALATION
    PYTHONHASHSEED=0 python3 -m placement.provider                        # POST-RUN: whether the cut is the provider's, on the bridge
    PYTHONHASHSEED=0 python3 -m placement.births                          # POST-RUN: whether the cut is why the loop's births are narrow
    PYTHONHASHSEED=0 python3 -m placement.cost                            # POST-RUN: what the cuts cost
    PYTHONHASHSEED=0 .venv/bin/python -m placement.run --smoke            # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m placement.run --bridge           # then the bridge, before the first run
    PYTHONHASHSEED=0 .venv/bin/python -m placement.run --arm v1c --rep 1  # then §2.4's order, never side by side

**Listing only what the engine can still order compiled the policy in every
run** (`PL-c` holds, thin), **and v1b, beside it, did not compile it again**
(`PL-e` refuted, thin). What the new round still refuses is a crossing rule left
out. A plan that changes what a round lists should say in §0 what the round
keeps refusing.

**An acceptance rate a list can move is partly mechanical.** `PL-a` held in
part because v1c stopped listing what the proposer leaves out: an answer cannot
leave out a rule it is not shown. §0 said so, and the rows that read the truth
carried the result. A plan that bands an acceptance rate should band what the
accepted rules decide beside it.

**The supply is not the whole of the rarest queue.** Under draws that let the
transcriber compile it, both rounds' bases lost it, with the queue drafted right
at every escalation of it (`PL-f` refuted). A plan that reads a rare queue
should set each run beside the transcriber under its own draws, as this one
did, before it blames the trigger.

**A supervisor's test for an open pull request must read an empty list as
none.** This one read a field of the first pull request, printed `null null`
while none existed, took it for a closed one, and skipped its first push. The
agent pushed and opened the pull request by hand.

**The pin to DeepInfra met no refusal for the rate**, in the smoke run, the
bridge or the runs, and billed one price throughout, below its listing. It
answered more slowly than Baidu. A plan that pins it should price its time from
the smoke run's calls, and say how few they are.

**Its runs were launched by the agent, as §2.7 let Sergi choose.** A supervisor
ran the bridge and the six runs one at a time, committed each record alone,
pushed it to one pull request, and merged that pull request once CI was green
on its last head.

**`PLAN_WHOLE.md` closed on 2026-11-10: a first call that asks for the
governing rule's region whole, beside v1c.** Six signed rows adjudicated, three
held and three refuted, and one reported. Sergi signed §0 on 2026-11-09, before
any figure it governs existed.
- **What it asked.** It ran `PLAN_PLACEMENT.md`'s v1c arm again with level 3's
  manual and reasoning on, three runs an arm, the arms alternating, run `k` of
  each under the draws of `PLAN_CHANNEL.md`'s c r`k`.
  - **v1c** is that plan's arm, called and not changed.
  - **v1d** is v1c with one paragraph of the first call replaced. T1 asks for
    the region of the list's rule that governs the ticket, whole, and names no
    queue and no rule. The placement call repeats the conversation, so it
    carries the paragraph too.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is `results_whole/FINDINGS_WHOLE.md`,
  and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `whole/` refuses while the plan carries a blank
  signature line. The gate reads `PLAN_WHOLE.md` and no other plan, and counts
  every such line.
- **What it calls.** `placement/`, `channel/`, `reasoned_loop/`, `manual/`,
  `blind/`, `authorship/`, `edges/`, `fidelity/`, `reuse/` and `rung2/` are
  called by it and not edited. Its proposer and its asker are `placement/`'s,
  with that plan's pin.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m whole.run --dry-run                                    # WR-g1..WR-g3; must pass first
    PYTHONHASHSEED=0 python3 -m whole.sample                          # Stage A, free
    PYTHONHASHSEED=0 python3 -m whole.score                           # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m whole.oncall                          # POST-RUN: why v1d cut at the rarest queue's tickets
    PYTHONHASHSEED=0 python3 -m whole.security                        # POST-RUN: why every v1c base lost a sixth of SECURITY_INCIDENT
    PYTHONHASHSEED=0 python3 -m whole.paragraph                       # POST-RUN: whether the blind paragraph is why the first call cuts
    PYTHONHASHSEED=0 .venv/bin/python -m whole.run --smoke            # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m whole.run --arm v1c --rep 1  # then §2.3's order, never side by side

**Asked for the governing rule's region whole, the first call wrote it more
often and still cut** (`WR-a` refuted), **and not where the rarest queue needed
it** (`WR-f` refuted). A text that moves the share of whole drafts can miss the
tickets that carry a row. A plan that bands a share of drafts should band it at
those tickets too, beside the share over all.

**The whole drafts paid where they were born** (`WR-d` holds), and the round did
not refuse them much more (`WR-c` holds, thin). A born whole draft takes later
escalations away, so a ratio of refusals under it reads a smaller denominator.
§0 said so.

**Read POST-RUN, the first call answers the impasse it is told of.** At the
rarest queue's tickets the escalations were reported errors. Every first call is
told the engine could not decide, and its cuts are written as the end of a
conflict that containment settles. Where a cut's reasoning quoted T1, its second
sentence was read as the cut's licence. A text that explains what a nested rule
wins can be read as permission to nest. **And test a codebook's codes for
discrimination on their development set**: a code that matches every call tells
none of them apart.

**Read POST-RUN, v1c lost part of the keyword half to a default drafted broad.**
A rule of `T2_TECHNICAL` drafted at a ticket of `H03` dropped the tier, and
reached into `SECURITY_INCIDENT`'s region. Where the queue's first calls drew
one tier, the other tier's points went to that rule. A reading of a lost queue
should read the rules that take its points, not only the queue's own drafts.

**Read POST-RUN, the loop's first call cuts because of its base paragraph.**
Under the same system prompt, model and reasoning, the empty base wrote the
governing region far more often than v2b's blind paragraph at the same tickets,
on either provider, and T1 closed part of the gap. The impasse frame, which both
carry, does not cut alone. Before blaming a prompt's frame, find an arm that
shares it and differs elsewhere.

**An expectation changed by a scorer's test on closed records was still wrong.**
The drafter expected every row to hold after such a test moved one expectation,
and three held. The test says how the code reads closed records, not how
the next runs come out.

**A supervisor that reads an empty list of pull requests as none** opened its
pull request on its first push, which `PLAN_PLACEMENT.md`'s had not.

**A check that matches a process by its command line can match the command
that launches it.** The agent's first launch of the supervisor ran `pgrep` in
the same shell line that named the script, matched itself, and launched
nothing. Check and launch in separate commands.

**Its runs were launched by the agent, as §2.5 let Sergi choose.** A supervisor
ran the six runs one at a time, committed each record alone, pushed it to one
pull request, and merged that pull request once CI was green on its last head.

**`PLAN_HALVES.md` closed on 2026-11-12: which half of v2b's base paragraph
makes the loop's first call cut.** Six signed rows adjudicated, four held and
two refuted, and one reported. Sergi signed §0 on 2026-11-10, before any figure
it governs existed.
- **What it asked.** It asked the loop's first call alone, with level 3's
  manual and reasoning on, at the tickets the reasoning loops escalated: two
  passes, then a session of the rarest queue's tickets. Four arms differ in the
  paragraph that stands where the base would be.
  - **`e`** is the empty base, and **`v`** v2b's paragraph, as the loops send
    it.
  - **`h`** is v2b's first half alone: the base is not shown, write a rule for
    this ticket.
  - **`o`** is v2b's overlap clause on the empty base, which no loop could send.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_halves/FINDINGS_HALVES.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `halves/` refuses while the plan carries a blank
  signature line. The gate reads `PLAN_HALVES.md` and no other plan, and counts
  every such line.
- **What it calls.** `whole/`, `placement/`, `reasoned_loop/`, `first_match/`,
  `fidelity/`, `authorship/`, `reasoned_rule/`, `queue_alone/`,
  `escalations/`, `reuse/` and `rung2/` are called by it and not edited. Its
  asker is the loop's, with `placement/`'s pin.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m halves.ask --dry-run                                  # HV-g1..HV-g3; must pass first
    PYTHONHASHSEED=0 python3 -m halves.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m halves.score                         # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m halves.hidden                        # POST-RUN: why the hidden half cuts
    PYTHONHASHSEED=0 .venv/bin/python -m halves.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m halves.ask --session pass1  # then pass2 and oncall, never side by side

**Told that the base is hidden, the first call cuts** (`HV-c` refuted, `HV-d`
holds). v2b's first half alone cut as the whole paragraph did, and the overlap
clause cost something only beside the empty base (`HV-e` holds). A blind loop
cannot send an empty base, so dropping the overlap clause would not be enough.
The next text has to say something else about the base it hides.

**At the rarest queue's tickets, dropping the overlap clause gave nothing
back** (`HV-f` refuted), as the drafter expected. The first half alone cut
there as v2b's paragraph did.

**Read POST-RUN, the hidden half cuts because it leaves the impasse
unexplained.** Every first call is told the engine could not decide its ticket.
Told that the base is empty, the model says the engine has no rule yet, and
writes the governing rule's region. Told only that it is hidden, it supposes the
engine holds the manual's rules. It reads the impasse as a conflict between two
of them, and settles it by a cut that lies inside both, or by a side declared. A
first-call text should say why the engine stopped. The codebook was frozen on
one pass and its clauses read the others. Codes of the model's own account show
which account goes with the cut, and not that it caused the cut.

**A bet on which half moves lost again.** The drafter bet the cut on the overlap
clause, on the strength of the cuts' notes, and §0 cited two failed bets of that
kind beside it. The notes framed each cut as the end of a conflict with a rule
of another queue, and the cut followed the other half. A note says what a draft
is for, not which sentence of the prompt made it.

**Check an asker's validity flag against §0's before the first pass.**
`halves/ask.py`'s flag asked that an answer name one of the eight queues, which
§0's validity does not, so DeepInfra's empty objects came back flagged invalid.
The scorer was corrected before Stage C, in a commit of its own, and the
FINDINGS dates it. A test that ran the flag over an empty object before
signature would have caught it.

**A detached supervisor dies with WSL.** A kernel update shut WSL down
overnight, under pass 2's first launch. The session resumed from its partial
file the next morning, every kept answer with its own seconds. A session that
runs overnight should expect it.

**A supervisor's wait for CI cannot tell a slow run from one that never
starts.** GitHub's incidents left the sessions' pull request's last runs queued
with no job, and the supervisor stopped after two hours without merging. Such
runs can be neither cancelled nor re-run. At Sergi's word, a dispatch of the
tests workflow on the branch, and the pull request closed and reopened, ran
them again.

**Its sessions were launched by the agent, as §2.5 let Sergi choose.** A
supervisor ran them one at a time, committed each record alone and pushed it to
one pull request. The agent merged that pull request by hand, once CI was green
on its last head.

**`PLAN_CORRECTIONS.md` closed on 2026-11-14: the learning regime, a report
that carries the true queue under level 1's catalogue.** Six signed rows
adjudicated, three held and three refuted, and one reported. Sergi signed §0 on
2026-11-12, before any figure it governs existed.
- **What it asked.** It ran `PLAN_PLACEMENT.md`'s v1c at level 1, the catalogue,
  with reasoning on, three runs an arm, the arms alternating, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2.
  - **Arm L**'s first call, at an escalation caused by a reported error, carried
    a report naming the ticket's true queue. **Arm N**'s carried nothing.
  - **Beside L's labels**, the model compiled the same labels at once, at
    checkpoints, through `harness/ask_pool.py`. `PLAN_ILP.md`'s inducer and
    `PLAN_STUDENTS.md`'s students learned them, free.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_corrections/FINDINGS_CORRECTIONS.md`, and `STATUS.md` indexes its
  figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `corrections/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_CORRECTIONS.md` and no other plan,
  and counts every such line.
- **What it calls.** `placement/`, `channel/`, `reasoned_loop/`, `manual/`,
  `ilp/`, `students/`, `edges/`, `whole/`, `blind/`, `authorship/`, `reuse/`,
  `first_match/` and `rung2/` are called by it and not edited.
- **It breaks the oracle's separation on purpose, by one route.** In arm L, at a
  reported error, `corrections/loop.py` hands the proposer that case's corpus
  label. Its five proposer-path modules are watched as the authority channel in
  `tests/test_oracle_separation.py`, and `tests/test_corrections.py` pins the
  route.

The first command is blocking and writes nothing:

    python3 -m corrections.run --dry-run                                  # CR-g1..CR-g3; must pass first
    PYTHONHASHSEED=0 python3 -m corrections.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m corrections.score                         # Stage C, free, from the runs and the asks
    PYTHONHASHSEED=0 python3 -m corrections.forgotten                     # POST-RUN: why the final base forgets its corrections
    PYTHONHASHSEED=0 python3 -m corrections.broad                         # POST-RUN: why the first call writes broad corrections
    PYTHONHASHSEED=0 python3 -m corrections.fall                          # POST-RUN: why the loop's share of the space peaked and fell
    PYTHONHASHSEED=0 python3 -m corrections.paths                         # POST-RUN: why a rule's wins reach the rule it should lose to
    PYTHONHASHSEED=0 python3 -m corrections.gateway                       # POST-RUN: why so many rules sit above the gateway
    PYTHONHASHSEED=0 python3 -m corrections.doors                         # POST-RUN: why the doors declared themselves above the gateway
    PYTHONHASHSEED=0 python3 -m corrections.carry                         # POST-RUN: how much of the fall the doors carry
    PYTHONHASHSEED=0 python3 -m corrections.byqueue                       # POST-RUN: what makes an answer read a keyword rule by its queue
    PYTHONHASHSEED=0 python3 -m corrections.above                         # POST-RUN: why some answers put their newborn above every rule of their list
    PYTHONHASHSEED=0 python3 -m corrections.conditions                    # POST-RUN: what makes an answer read the list by its conditions
    PYTHONHASHSEED=0 python3 -m corrections.oncall                        # POST-RUN: why L loses ONCALL_ESCALATION
    PYTHONHASHSEED=0 python3 -m corrections.layer                         # POST-RUN: what the at-once asks wrote for ONCALL_ESCALATION
    PYTHONHASHSEED=0 python3 -m corrections.shape                         # POST-RUN: shape or order, the loop's own rules ordered
    PYTHONHASHSEED=0 python3 -m corrections.hierarchy                     # POST-RUN: whether the order the loop lacks is a ranking of the queues
    PYTHONHASHSEED=0 python3 -m corrections.declared                      # POST-RUN: whether the loop declared the ranking it lacks
    PYTHONHASHSEED=0 python3 -m corrections.citations                     # POST-RUN: the citations on both sides, what the readings that kept one move
    PYTHONHASHSEED=0 python3 -m corrections.online                        # POST-RUN: the ranking the loop declared, as it went
    PYTHONHASHSEED=0 python3 -m corrections.guard                         # POST-RUN: the ranking as it went, and a guard on containment
    PYTHONHASHSEED=0 python3 -m corrections.billing                       # POST-RUN: why the declarations put BILLING_SPECIALIST low
    PYTHONHASHSEED=0 python3 -m corrections.gap                           # POST-RUN: what the rest of what the declared ranking lacks is
    PYTHONHASHSEED=0 python3 -m corrections.decides                       # POST-RUN: a count of what each pair decides
    PYTHONHASHSEED=0 .venv/bin/python -m corrections.run --smoke --arm n  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m corrections.ask --session smoke  # then §9's order, never side by side

**Told the true queue, the loop learns the label's queues and not the
function** (`CR-c` holds, `CR-b` refuted). Its rules took regions the catalogue
already held, and its final base forgot about half of its own labelled tickets.
A plan that hands the loop corrections should read what the base keeps of them,
not only what the proposer writes.

**Compiled at once, the same corrections beat the loop** (`CR-d` holds), and a
learner of the labels alone matched it (`CR-e` refuted, thin). Whether the
loop loses them by its shape, one ticket and one rule, or by its order, no row
separates.

**A scorer that reads the arrivals must read the corpus labels when a run can
stop at the cap.** Stage C's first launch stopped on a run the cap had stopped,
before it wrote or printed anything. The scorer was corrected in a commit of its
own, and the FINDINGS says so.

**An at-once ask over hundreds of labels, with reasoning on, needs room.** Some
attempts reached the budget §2.4 gave them, twice the loop's, and were asked
again.

**Read POST-RUN, the loop mostly never kept its corrections.** Most forgotten
corrections were born and never decided their own ticket. A rule nested inside
the correction, mostly the one that had erred there, kept it by containment,
and v1c's round never lists a nested rule. The corrections that lose are the
broad ones. A loop that hands the proposer corrections should check that each
one decides its own ticket after its birth: this one never did.

**Read POST-RUN, the broad correction is the queue's general rule, and the base
already holds it.** The system prompt asks every call for a generalizable rule,
and the catalogue gives the queue's line, so the blind first call writes that
line. The report does not make it broader: on the same ticket, the first call
without it wrote the broader draft more often. A correction that duplicates the
base adds nothing, and the loop bears it anyway. A protocol that reports errors
to a blind first call should show it the rule that decided the reported case.

**Read POST-RUN, the loop's share of the space fell where the engine refused its
right sides.** A born rule's answer declares it above some rules and below
others, and the loop installs the wins first. When a win already reaches the
rule the newborn should lose to, that loss closes a cycle and is refused, and
their shared region is left in conflict. In two of the three L runs most of what
the base lost after its peak was lost so, in the keyword half. Replayed with
each birth's losses first, the same declarations kept most of it. A loop that
installs declarations should try a rule's losses before its wins, or say in §0
what a refused right side does. And a curve read only at checkpoints hides its
peak: read the base after every birth before saying where it turned.

**Read POST-RUN, the engine refused those right sides for cycles no contested
point sees.** At a point lost by a conflict the right rule is undefeated, so no
rule that beats it matches the point, and the refused cycle is never there.
Mostly it was nowhere the pair shares either: it ran through rules that miss
every point the edge decides. The paths mostly entered the keyword's rule
through a rule nested in it, born at a reported ticket of `H03`, which the
policy calls right on half its points. A rule nested in a broad one opens a path
into it for the whole base. An engine that refuses every global cycle refuses
edges no point would see: a plan that keeps such an engine should say in §0 what
a cycle through unrelated rules costs. And a verdict with a tie rule can decide
a clause on the tie: count the even cases before signing.

**Read POST-RUN, the rules above that nested rule were not many.** A minority
of the rules born after it ended above it, through few doors. A question that
says *so many* carries a count, and the reading should band it, as this one
did: that clause failed. The declared doors put themselves above the nested
rule in their own answers, where most answers that were listed it put it above
their newborn. In L r1 a single door, born at the next birth, carried every
rule above it. The paths are long because the rules above accreted on those
few doors, mostly by their own declared wins. A reading of what a refusal
rests on should look for the few edges every path passes through.

**Read POST-RUN, the doors read the nested rule by its queue.** The answers place
a keyword rule of another queue as a security rule, and the nested rule is
such a rule, so most answers put it above their newborn. The answers that
climbed over it read it by its queue, as they read the round's other keyword
rules. Most of the doors still put their newborn below the keyword's security
rule, which the nested rule beats by containment. The round does not show what
containment orders, and the engine refused every such door's loss. A placement round that shows each listed rule's
declared wins and hides what containment orders invites an answer the engine
cannot keep. The reasoning's words told the sides apart by little on the
development set, and what each answer declared told them apart cleanly. Test a
codebook against the structure an answer declares before reading its words.

**Read POST-RUN, the doors carry most of L's fall.** The same births and
declarations, installed in the record's order without the doors' edges, keep
most of what L lost. In L r1 one edge carries more than its fall, and in L r2
one door carries it. Where containment took the fall, no edge left out brings it
back. A replay that leaves out a few edges can say how much of a loss they
carry. It is not the loop that would have run: set it beside the other levers
read on the same records. **And a sandbox counts its mounts as untracked
files.** While Bash ran in Sergi's sandbox, placeholder files in the
repository's root made every record's `git_dirty` true. `code_dirty` still
identifies the code, and the FINDINGS should say why `git_dirty` is set.

**Read POST-RUN, the list's order moves the reading.** The same draft goes both
ways, so the draft does not set it. v1c shows its list in a seeded shuffle, and
in the held-out runs the gateway listed before every security rule was climbed
over far more often than after one. A list that showed another rule ceding to it
held the answer down. A protocol that shuffles its list has run an experiment on
the order: read it. **And a development set can miss what the held-out runs
show.** This one had few climbs, and the clause trusted most failed. Size a
development set for the effect it rules out.

**Read POST-RUN, an answer above every rule of its list mostly met no rule of
the queues it puts first.** The answers place the security rules as one block,
and the on-call rules nearly so, and put their newborn above the rules that hold
its ticket. The few above the security block count conditions, as the round's
`beats`, an exception, invites, or are their queue's general rule read as a
domain. A round that defines a side as an exception invites an answer that
counts conditions. **And a cell joins two leads.** This one joined the draft's
conditions, which held in both arms, to the block's length, which rested on a
few rounds of the development set and reversed. Band each half apart, so the
half that holds is not read through the half that fails.

**Read POST-RUN, what makes an answer read the list by its conditions is not
the list.** v1c's shuffled order and the precedent each list shows did not tell
the climbs over the security block from the cedes, and the bet that the climbs
reason less fell short. Read case by case, the climbs were several readings: by
conditions, by a queue ranked above security, and an enumeration that never
reads a rule on its own. **A rare outcome can pool several mechanisms.** Class
each case by what its reasoning does before banding one feature over all of
them. The cheaper reasoning belonged to the enumerations and to the queue read
the other way, not to the readings by conditions.

**Read POST-RUN, L lost the rarest queue where it learned the layer below it.**
In every run of both arms the queue's first rule was born at a ticket of another
queue: the catalogue's reading of severity 1, covering the queue and the layer
below it. N's reports name no queue, and its proposer wrote the queue again at
them, so N kept the queue and never learned the layer. L's reports named the
layer. Each correction was a slice of severity 1 by product that kept the
queue's tiers, and it won over the rule that had erred there. Installing losses
first gives back what is left contested, in both queues. Nothing gives back what
is outranked. **A queue a loop keeps may be kept by an error nobody corrects.**
Read where a queue's rules were born before crediting the arm that keeps it.

**Read POST-RUN, compiling the same labels at once loses the rarest queue where
no label names it.** The labels show the layer below the queue and almost never
the queue. Without a label the catalogue writes the queue over severity 1, the
layer with it; with a few of the layer's labels, the at-once answers stop
writing the queue, and their reasoning says no correction names it. The loop
keeps more of it, because its first rule stays. **What a compile cannot see, no
shape of it learns.** Before blaming a loop's shape for a lost queue, count how
often the labels it learns from name that queue.

**Read POST-RUN, whether at once beats the loop by its rules or by their order
has no single answer.** Installing each base in the other's order is not
defined, since they are different rules. `corrections/shape.py` asks instead
what each set of rules decides in the best order its engine can install, found
by search and capped by a bound. In two runs the loop's own rules held more
than at once, and its order lost it. In the third, rules of another queue
nested in the keyword's region held the region by containment, which no order
changes. **A search over orders an engine cannot install measures another
machine.** Rung 3's optimizer was kept to the orders rung 2's engine installs,
and measured on the hidden policy's known optimum before it read a record.
**And a bound settles what a search cannot.** Where a set of rules' bound falls
below a competitor, no order helps, and no search is needed to say so.

**Read POST-RUN, in two runs of three the order the loop lacks is mostly one
ranking of the queues.** Ordered by it, the loop's own rules beat compiling at
once. A ranking fitted to the policy's labelled pairs comes close to the best,
and neither the run's labels nor the model's stated rankings find it. **A
ranking must say how it meets containment.** Where a rule of a lower-ranked
queue lies inside one of a higher-ranked queue, rung 2's engine cannot keep
both. Pulling the nested rule up, or making the container wait, moved the
result as much as the choice of ranking. **And count what labels decide before
fitting to them**: in one run no labelled ticket decided where the queue that
mattered goes.

**Read POST-RUN, the loop had declared most of the ranking it lacks.** Gathered
by pair of queues, its own placement declarations choose one ranking, and it
orders the loop's rules better than the base the loop installed. The
declarations the engine refused were the righter ones. **A reader that keys an
answer's citations by the rule cited drops a side**: an answer can cite one
rule on both sides, and `corrections/fall.py`'s `declared` keeps one. Key them
by rule and side, and match them to the edge log before counting them.

**Read POST-RUN, the readings that kept one side moved figures, and no
verdict.** An audit ran the nine readings that read the declarations, or their
records, on copies of the runs with each such citation on its other side. The
figures that moved carry a dated erratum in place. **A pin of counts refuses
any change below it.** The development counts four readings write in their
code refused the copies, and stopped the readings after them. An audit that
changes a record has to let such pins through, record what they held, and say
so.

**Read POST-RUN, ranked as it went, the loop keeps what conflicts cost it, and
not what containment costs it.** Replayed on its own births, the base ranked
after each birth by its declarations so far ends above the record in every
run. It falls where a rule of another queue is born nested in the keyword's
region. **A lever on the order leaves the rules it lets be born**: a ranking
orders rules, and does not undo containment.

**Read POST-RUN, a guard on containment that reads no truth takes the loop's
exceptions with its errors.** The same nesting carries a rule of another queue
that takes a queue's points, and the loop's rule for the policy's own exception.
Set aside together, the guard lost more than it gained in two runs of three.
**A lever that cannot read what a rule decides cannot tell an exception from an
error.**

**Read POST-RUN, the declarations put `BILLING_SPECIALIST` low by a count that
weighs every vote alike.** Most votes against it were right about the two rules
each placed, most of them about the layers the policy decides before billing's.
Where its place costs, a pair's votes were right and the ranking wrong. A
ranking gives one direction to every pair of rules of two queues, and the count
gives it to the side with more votes, not to where the pair decides. **A ranking
gathered from votes should say in §0 how it weighs a vote about points its pair
does not decide.**

**Read POST-RUN, one pair's order is most of what the declared ranking lacks,
and its votes were wrong.** Turning `T3_ENGINEERING` and `ACCOUNT_MANAGER` alone
gains most of it, and the best ranking's other moves add to it exactly. The
pair decides in the churn layer, which the policy puts before product routing.
Most votes for `T3_ENGINEERING` named the worse rule, and they outnumbered the
right ones. **A count that reads no truth cannot tell a wrong vote from a right
one**: a plan that ranks by declarations should say in §0 what it does where a
pair's votes are wrong.

**Read POST-RUN, leaving out the votes about points their pair does not decide
is no lever.** Most votes are such, and the rest turn pairs on a handful of
votes. The count helped one run, hurt another, and chose another ranking when
read again in its own order. **A filter that leaves out most of a count should
be read for how many votes decide each pair it turns**, before a plan adopts it.

**Its runs were launched by the agent, as §2.8 let Sergi choose.** A supervisor
ran the smoke runs, the sessions and the six runs one at a time. It committed
each record alone and pushed it to one pull request. WSL restarted under one
run, which resumed from its partial file. The merge waited for Sergi's word.

**`PLAN_RANKED.md` closed on 2026-11-20: the loop that settles its conflicts by
the ranking its own votes choose, beside the same loop, which asks.** Six signed
rows adjudicated, five held and one refuted, and one reported. Sergi signed §0 on
2026-11-18, before any figure it governs existed.
- **What it asked.** It ran `PLAN_CORRECTIONS.md`'s arm L twice over, at level 1
  with reasoning on, three runs an arm, alternating, under `PLAN_CHANNEL.md`'s
  channel at coverage 1/2.
  - **Arm L** is that arm, on rung 2's engine, which escalates a CONFLICT.
  - **Arm K** is the same loop on `ranked.engine.RankedEngine`: rung 2's engine,
    but where it would return CONFLICT the undefeated rule whose queue ranks
    first wins. The ranking is the one of the eight queues that agrees with the
    most votes, and every citation of a rule of another queue in a born rule's
    placement answer is a vote.
  - **Beside each run's labels**, the model compiled them at once, and the
    inducer and the students learned them, as in `PLAN_CORRECTIONS.md`.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is `results_ranked/FINDINGS_RANKED.md`,
  and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `ranked/` refuses while the plan carries a blank
  signature line. The gate reads `PLAN_RANKED.md` and no other plan, and counts
  every such line.
- **What it calls.** `corrections/`, `placement/`, `channel/`, `reasoned_loop/`,
  `manual/`, `blind/`, `authorship/`, `edges/`, `fidelity/`, `queue_alone/`,
  `reuse/` and `rung2/` are called by it and not edited. K's engine overrides
  `decide`, and nothing else rung 2's engine defines.
- **It breaks the oracle's separation on purpose, by `PLAN_CORRECTIONS.md`'s one
  route**, in both arms, and its proposer-path modules are watched as the
  authority channel in `tests/test_oracle_separation.py`. K's engine reads the
  answers' citations, and nothing of the truth.

The first command is blocking and writes nothing:

    python3 -m ranked.run --dry-run                                  # RK-g1..RK-g3; must pass first
    PYTHONHASHSEED=0 python3 -m ranked.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m ranked.score                         # Stage C, free, from the runs and the asks
    PYTHONHASHSEED=0 python3 -m ranked.readings                      # POST-RUN: the six readings Stage C left free
    PYTHONHASHSEED=0 python3 -m ranked.conflicts                     # POST-RUN: where K r2's conflicts fell, and which births made them
    PYTHONHASHSEED=0 python3 -m ranked.drafts                        # POST-RUN: why one prompt drew different drafts
    PYTHONHASHSEED=0 python3 -m ranked.refusals                      # POST-RUN: why the refusals fell where they did
    PYTHONHASHSEED=0 python3 -m ranked.billing                       # POST-RUN: why K r2's base lost H11's tickets with one queue standing
    PYTHONHASHSEED=0 python3 -m ranked.twins                         # POST-RUN: one region under two queues
    PYTHONHASHSEED=0 python3 -m ranked.copies                        # POST-RUN: copies of the same queue, and what they cost
    PYTHONHASHSEED=0 python3 -m ranked.asked                         # POST-RUN: why L's twins are born at the conflicts it asks about
    PYTHONHASHSEED=0 python3 -m ranked.sides                         # POST-RUN: why the copies' declared sides closed cycles
    PYTHONHASHSEED=0 python3 -m ranked.losses                        # POST-RUN: whether a copy's losses, tried first, would have been kept
    PYTHONHASHSEED=0 python3 -m ranked.lost                          # POST-RUN: why L r2 lost under the copies' losses first
    PYTHONHASHSEED=0 python3 -m ranked.together                      # POST-RUN: why billing's copies declared sides the base could not hold together
    PYTHONHASHSEED=0 .venv/bin/python -m ranked.run --smoke --arm l  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m ranked.ask --session smoke  # then §9's order, never side by side

**Settling its conflicts by its own votes, the loop decides more of the function
than asking** (`RK-b` holds, thin), **and reaches what compiling its corrections
at once decides** (`RK-d` holds, thin). The votes put the security queue first
in every run (`RK-a` holds), and the ranking decides right most of the conflicts
it takes (`RK-e` holds). What it leaves is containment's: a rule of another
queue nested in the keyword's region keeps what it holds, whatever the ranking
says (`RK-c` holds, thin). A lever on the order leaves the rules it lets be
born.

**One run thinned three rows.** The same run, under the same nested rule, would
refute three rows in place of its arm's median. A plan that reads several
medians over the same runs should say in §0 what one run below several lines
means.

**A check that compares two live records whole compares the wall clock.** A
record keeps each call's seconds, and Step 0 refused a session on one call's
pause, before any spend. It was corrected after the signature, in a commit of
its own, at Sergi's word and before any step ran behind it. Time both loops by a
clock that reads zero, as `placement/gates.py` and `channel/gates.py` do, or
leave the seconds out. **And run every paid command's own path before
signature**: only the runs' dry run had been run, and the pause fell on the
asker's path.

**Hold a new engine to the transcriber before drawing bands from a replay.** The
first draft's engine put the whole base in the ranking's order. Held to a
proposer that never errs, it failed Step 0 the day it was written, before any
call: no ranking of queues holds a policy whose queues interleave, and a rule
written again after a reported error casts its votes again. **A recommendation
the user accepted is withdrawn in so many words when a check undoes it**,
before anything else is built on it.

**A supervisor's commit message should tell a refused launch from a launch.** A
launch a blocking check refused kept nothing, and "resumed from the partial
file" would have been false of it. **And a large record can time a push out**:
GitHub refused one several times before it took it.

**Its runs were launched by the agent, as §2.10 let Sergi choose.** A supervisor
ran the smoke runs, the sessions and the six runs one at a time. It committed
each record alone and pushed it to one pull request. The smoke phase was paused
once at Sergi's request, and resumed from its partial file. The merge waited for
Sergi's word.

**Read POST-RUN, the ranking erred where its conflicts fell, not as it moved.**
No wrong decision of the ranking would have been right under the run's last
ranking, and the three runs ended on one ranking. The run that erred at half
met a larger share of conflicts in billing's layer, whose queues the policy
interleaves, so no ranking of the queues orders them right. A lever on a
ranking should read where its conflicts fall before how the ranking moves.

**And the rule nested in the keyword's region is born of a report read
alone.** Told only that a keyword ticket of the policy's exception is
`T2_TECHNICAL`'s, the blind first call explains it by severity and drops the
tier the exception also reads. Compiled at once, the same label beside those
that name `SECURITY_INCIDENT` at free and pro accounts gave the half whole. A
protocol that hands the proposer one label at a time should say in §0 what a
label leaves out. **And one prompt draws different drafts**: sent the same
texts, the same ticket's first call drew different rules in most of the pairs
of runs that asked it.

**Read POST-RUN, the ranking decides the declarations its engine refused.**
Every conflict K's ranking took was a pair whose declared edge closed a cycle.
Where a run's refusals fell at product routing's tickets, the ranking ordered
the queues as the policy does. Where a run's engine installed those
declarations, its refusals fell in billing's layer, which no ranking of the
queues orders right. A reading of what a ranking decides should read where the
engine refused before what the ranking chose.

**And one prompt's reasoning is a draw.** Sent at temperature 0, two answers to
one prompt parted in their opening words, and no two reasonings were alike. The
draft followed the path: it kept the queue a report named, and chose its
attributes anew. A plan that reads a draft ticket by ticket should ask each
ticket several times, or say in §0 what one draw stands for. **And name a
reading's questions apart from the signed rows**: these two readings labelled
theirs with a capital, a hyphen and a letter, which `tests/test_prose_tables.py`
reads in the prose as a row.

**Read POST-RUN, the refusals fell around older rules nested in broad
newborns.** The loop installs a newborn's wins first, so a broad newborn's
declared wins were refused through narrower rules inside its region that
earlier declarations had placed below the rules it claimed to beat. In one run
that rule was born of the wrong queue at an impasse in the first cases, and the
refused declarations were mostly wrong; the ranking righted them. An engine
that refused only real cycles would have installed them. A plan that would
install refused declarations should read what they declared first.

**And a report names the queue, not the attribute that parts two layers.**
Deflection's rules drafted at reported tickets of the layer billing shares its
tickets with left out the prior tickets that part the two. They lay inside
billing's broad rules, and took the other layer's tickets by containment. Both
bets of those readings assumed the declarations did the ordering; containment
did more of it.

**Read POST-RUN, one region under two queues is rare, and its side mostly
right.** The loop seldom wrote an earlier rule's region again under another
queue. The newborn mostly put itself above its twin, and was right by the
policy more often than wrong, and later rules took most of the region. What
the loop writes again far more often is its own queue's rule. **The case that
prompts a reading may be the exception**: this one began from a wrong side, and
bet on it. Count the population before betting on the case that raised the
question.

**Read POST-RUN, the loop's copies are mostly billing's general line, written
again at reported errors and kept out of their ticket.** A copy covers exactly
an earlier rule of its own queue. Most were born at a reported error, where the
rule that erred, nested in the copy, kept the ticket by containment, and almost
none decides its ticket in the final base. **A copy does not inherit its
original's order.** It enters the region with its own answer's sides. Where the
engine refused them, the copy stood beside rules its original had lost to, and
reopened a conflict with the keyword's security rules. A protocol that lets a
copy be born should say in §0 what of its original's order the copy keeps.

**Read POST-RUN, L's twins at its conflicts are mostly a correction's region
drawn again under the other side's queue.** At a conflict the first call gets no
report. It drew the region a report had taught an earlier rule, and named
another queue standing at the ticket, almost always wrong. **A clause on the
rule that stood can be met by its queue**: the twin itself was often beaten at
the ticket, and another rule of its queue stood there. Read the queue beside
the rule before betting on the rule.

**Read POST-RUN, a copy's declared sides closed cycles by the order in which
the loop installs them.** Its wins, tried first, could only close through an
older rule nested in its region, which beats its original too: a refused win
contradicts the order the base held for its original, by construction. Its
losses, tried after, closed mostly through a win the same answer had installed
first, as `corrections/fall.py` found in L. Most of those cycles are real: a
point the two rules share sees them. **Read what the order of installation
settles before banding it**: a clause on it reads the loop's code, not its
records.

**Read POST-RUN, a copy's losses, tried before its wins, are mostly kept, and
that is no lever on what the base decides.** Replayed with the copies' losses
first, the base gave back what one copy had cost in one L run, and lost more
than it gained in another. Every birth's losses first gave back L's keyword
half, as `corrections/fall.py` found in `PLAN_CORRECTIONS.md`'s L runs, and
cost outside it in most runs. In K the keyword half did not move, since its
ranking already decides those conflicts. **A lever on the order of
installation is not a lever on what the base decides**: read what the base
decides beside what the lever keeps.

**Read POST-RUN, the run that lost under the losses first lost through two of
billing's copies.** Tried first, their losses to the keyword's rules went in,
and closed their wins over deflection's rules, which were mostly right on
billing's tickets; deflection's rules took those tickets. **An answer whose
sides close a cycle with the base cannot keep them all**: the order of
installation only chooses which side the engine refuses.

**Read POST-RUN, those copies declared the policy's order, one listed rule at a
time, and the base held it the other way.** Their sides were mostly right. What
held them apart were older rules' own wins over rules of higher layers, mostly
wrong by the policy, in cycles no point sees. The round's list showed part of
that order in the listed rules' own sides, and the answers read each listed
rule by its queue. **A round that shows the base's order does not get it
kept**: a protocol that asks for a side against each listed rule should say in
§0 what an answer that contradicts the list's own sides does.

**`PLAN_CAUSE.md` closed on 2026-11-26: the loop's first call, told why its
ticket escalated.** Seven signed rows: five adjudicated, four held and one
refuted, one signed and not adjudicated, and one reported. Sergi signed §0 on
2026-11-25, before any figure it governs existed.
- **What it asked.** It asked the loop's first call alone, with level 3's
  manual and reasoning on, at `PLAN_HALVES.md`'s tickets: two passes, then a
  session of the rarest queue's tickets. Four arms differ in the paragraph that
  stands where the base would be.
  - **`e`** is the empty base, and **`v`** v2b's paragraph, as `PLAN_HALVES.md`
    asked them.
  - **`i`** is `v` with a notice that no rule of the base matches the ticket.
  - **`r`** is `v` with a notice that a reviewer marked the engine's decision
    on the ticket wrong. It names no queue, no rule and no decision.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is `results_cause/FINDINGS_CAUSE.md`,
  and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `cause/` refuses while the plan carries a blank
  signature line. The gate reads `PLAN_CAUSE.md` and no other plan, and counts
  every such line.
- **What it calls.** `halves/`, `corrections/`, `whole/`, `placement/`,
  `reasoned_loop/`, `first_match/`, `authorship/`, `escalations/`, `reuse/` and
  `rung2/` are called by it and not edited. Its asker is the loop's, with
  `placement/`'s pin.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m cause.ask --dry-run                                  # CA-g1..CA-g4; must pass first
    PYTHONHASHSEED=0 python3 -m cause.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m cause.score                         # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m cause.review                        # POST-RUN: which queue the review notice names, and why
    PYTHONHASHSEED=0 python3 -m cause.general                       # POST-RUN: why the impasse notice cuts at T1_GENERAL's tickets
    PYTHONHASHSEED=0 python3 -m cause.narrow                        # POST-RUN: why the model narrows a missing default
    PYTHONHASHSEED=0 .venv/bin/python -m cause.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m cause.ask --session pass1  # then pass2 and oncall, never side by side

**Told that no rule of the base matches its ticket, the first call writes the
governing region** (`CA-c` holds), **and stops reading the impasse as a
conflict between two of the manual's rules** (`CA-f` holds). The notice keeps
v2b's hidden base, so a blind loop can send it. What the hidden base cost was
the impasse left unexplained.

**Told that a reviewer marked the decision wrong, and nothing of the decision,
the first call names another queue.** Nearly every answer did. So the row that
read the region under that notice read it on a handful of answers (`CA-d`
refuted, thin), and the one at the rarest queue's tickets had no value. A plan
that tells the proposer its base erred should say in §0 what it tells it the
base decided.

**Read POST-RUN, the review notice moved the queue on a guess.** Told nothing
of the decision, the model took it for the manual's first match, ruled that
queue out, and named the next matched rule's, as an exception nested in the
governing rule. It guessed the queue that is right. Where the next rule closes
a block of the list, as severity 1's default does, it mostly named the one
after. A notice that leaves the decision out leaves the model to supply it.

**Read POST-RUN, the impasse notice cut at `T1_GENERAL`'s tickets because the
rule missing there is a default.** The model read the governing rule as
missing from the base, and wrote it back, but at the defaults' tickets. There
it wrote its ticket's own combination inside the default's region, as v2b's
paragraph had, so the cut there was never the conflict's. **And a codebook
frozen on one pass misses another's words**: most notes `GAP` missed said gap
in other words, and its clause failed on them. Read a frozen code's misses by
hand before reading a failed clause as the model's.

**Read POST-RUN, the model narrows a missing default by writing a particular
case of it.** Wherever it narrows, its reasoning places the draft inside the
governing rule. Told that no rule matches, it writes a missing rule back where
few rules of other queues lie inside it. At a default, where many do, it
mostly writes a rule nested in the default instead. When it writes the default
whole, it reasons that the other rules lie inside it and beat it. The
declarations do not explain it: the catch-all needs none. A text that wants a
missing default written whole should say what a rule that holds others does
under level 1.

**A share read among right-queue answers can lose its denominator to the
arm.** A plan whose arm may move the queue should band the queue beside the
region, and say in §0 what a row read on a handful of answers means.

**A scorer's word for no value must be one the prose test reads.** `CA-e`'s
record writes its verdict `unadjudicable`, which `tests/test_prose_tables.py`
had read only as a flag. It learnt the string in the commit that closed the
thread. A new scorer should run that test before signature, on a record built
by hand with a row of no value.

**Check a detached process with `kill -0` or `ps -p`, not with grep over
`/proc`.** In the agent's shell `grep` is a function. Over
`/proc/<pid>/cmdline` it missed a match, and read the live supervisor as gone.

**Its sessions were launched by the agent, as §2.5 let Sergi choose.** A
supervisor ran them one at a time, committed each record alone and pushed it to
one pull request. The merge waited for Sergi's word, and went in by auto-merge
once CI was green.

**`PLAN_IMPASSE.md` closed on 2026-11-29: the loop whose first call is told, at
an impasse, that no rule of the base matches.** Seven signed rows: six
adjudicated, five held and one refuted, and one reported. Sergi signed §0 on
2026-11-28, before any figure it governs existed.
- **What it asked.** It ran `PLAN_PLACEMENT.md`'s v1c arm again with level 3's
  manual and reasoning on, three runs an arm, the arms alternating, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2, run `k` of each under the draws
  of that plan's c r`k`.
  - **v1c** is that plan's arm, called and not changed.
  - **v1n** is v1c with `PLAN_CAUSE.md`'s impasse notice, arm `i`'s paragraph,
    at the first call of each escalation whose cause is an IMPASSE, and nowhere
    else. The placement call repeats the conversation, so it carries the notice
    too.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_impasse/FINDINGS_IMPASSE.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `impasse/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_IMPASSE.md` and no other plan, and
  counts every such line.
- **What it calls.** `placement/`, `whole/`, `channel/`, `reasoned_loop/`,
  `cause/`, `manual/`, `blind/`, `authorship/`, `escalations/`, `reuse/` and
  `rung2/` are called by it and not edited. Its proposer and its asker are
  `placement/`'s, with that plan's pin. The notice reaches the proposer as a
  flag the loop sets from the escalation's cause, and from nothing else.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m impasse.run --dry-run                                    # IM-g1..IM-g4; must pass first
    PYTHONHASHSEED=0 python3 -m impasse.sample                          # Stage A, free
    PYTHONHASHSEED=0 python3 -m impasse.score                           # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m impasse.lost                            # POST-RUN: what two of v1n's bases lost, and through what
    PYTHONHASHSEED=0 python3 -m impasse.notice                          # POST-RUN: the notice's first calls, prompt by prompt
    PYTHONHASHSEED=0 python3 -m impasse.draws                           # POST-RUN: how wide one prompt's draw is, over every record that sent it
    PYTHONHASHSEED=0 .venv/bin/python -m impasse.run --smoke            # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m impasse.run --arm v1c --rep 1  # then §2.3's order, never side by side

**Told at an impasse that no rule of the base matches, the loop's first call
writes the governing region whole more often** (`IM-a` holds, thin), **the
round lets those drafts be born** (`IM-f` holds), **and they take impasses
away** (`IM-e` holds, thin). **And the base decides no more of the function for
it** (`IM-c` refuted, thin; `IM-d` holds, thin). A text that works asked alone
can carry into the loop and compile nothing more. The loop chooses which
tickets a text meets, and what a base loses may lie where the text is never
sent. A plan that moves a text into a loop should read where the bases lose
before it bets on the function.

**At the defaults it still narrows** (`IM-b` holds), as `PLAN_CAUSE.md`'s
reading found it asked alone. A first-call text that gets a missing default
written whole is still to be asked.

**A text sent at one cause changes which cause later tickets meet.** A whole
draft at an earlier impasse covers a later ticket, which then meets the base as
a decision, and the channel reports it at half the draws. The one pair the
notice's arm gained turned on such a ticket, answered under v1c's text. A plan
that sends a text at one cause should count the tickets whose cause the arm
changed.

**One ticket's draw can carry a pair.** The same messages at the security
keyword's first ticket drew a cut in one arm and the region whole in the other,
and the bet's verdict turned on it. A plan that reads three runs an arm should
say in §0 what one ticket whose rule governs a large share of the space does to
its medians.

**Read POST-RUN, a whole birth loses its points to the rules born after it.**
Their answers declare them above it, wrongly, and the engine keeps the side; or
below it, as the policy orders them, and the engine refuses the side when the
newborn's own wins, installed first, already reach it, through rules no point
of the pair sees. A loop that installs a newborn's wins first should say in §0
what a right loss refused so costs the rule it should lose to.

**Read POST-RUN, a loop's first call is a prompt asked elsewhere.** v1n's first
call at an impasse was `PLAN_CAUSE.md`'s arm `i`'s prompt, byte for byte under
the same request, and the loop drew the share whole the asks drew. So the
notice works in the loop for the reason it works alone. Before reading a
loop's first calls, look for the same bytes asked alone: they are free draws of
the same prompt. **And a rare queue can be lost to a draw and a side
together.** Under one set of draws a draw at one ticket decided a part, and a
draw at another left a later ticket an impasse, where the notice's first call
declared a side that let a wrong rule decide one of the queue's tickets
unreported. **A clause can hold by its letter and miss its account**: the rule
that decided that ticket was born under the notice, and the other arm had drawn
the same rule without it.

**And the same bytes can read apart in two arms.** At the reported errors,
where both arms sent the same messages, a frozen code read the arms apart,
ticket by ticket and run by run, mostly in words a listed rule's conditions
also carry. A control that compares a code across arms reads the arms' runs,
not only their texts.

**Read POST-RUN, one prompt's draw is wide, and the ticket decides part of it.**
Five plans' records held draws of the same prompts under the same request, and
the draw did not move between the windows they span. Two draws of one prompt
agreed on the queue far more often than on whether the region was whole, and
on that more often than a coin would. A plan that reads one draft a ticket
reads one draw: before it bands a statistic one ticket can carry, it should
pool the draws the records hold of that ticket's prompt, and say in §0 what
that ticket's share does to its medians. **And under the empty base the draw is
close to a coin**: the texts that hide the base are the ones that make some
tickets cut every time.

**Name the clock.** The records keep UTC and the machine's commits carry CET,
so Stage C's record is dated a day before its commit.

**Its runs were launched by the agent, as §2.5 let Sergi choose.** A
supervisor ran them one at a time, committed each record alone and pushed it to
one pull request. No run met a refusal for the rate or an outage. It never
merged: the merge waited for Sergi's word.

**`PLAN_DECIDED.md` closed on 2026-12-01: the loop's first call at a reported
error, told what the base decided.** Eight signed rows: seven adjudicated, five
held and two refuted, and one reported. Sergi signed §0 on 2026-11-30, before
any figure it governs existed.
- **What it asked.** It asked the loop's first call alone, with level 3's
  manual and reasoning on, at the tickets of `PLAN_HALVES.md`'s design that a
  reasoning loop at level 3 reported, each with one of its reported errors
  drawn from the loops' records: two passes, then a session of the rarest
  queue's tickets. Four arms differ in the paragraph that stands where the base
  would be.
  - **`v`** is v2b's paragraph, and **`r`** `PLAN_CAUSE.md`'s review notice,
    which names nothing.
  - **`q`** is `r` with the queue the base decided, and **`d`** is `q` with the
    rule that decided it, written as the loop writes a rule.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_decided/FINDINGS_DECIDED.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `decided/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_DECIDED.md` and no other plan, and
  counts every such line.
- **What it calls.** `cause/`, `halves/`, `corrections/`, `whole/`,
  `placement/`, `reasoned_loop/`, `impasse/`, `first_match/`, `authorship/`,
  `reuse/` and `rung2/` are called by it and not edited. Its asker is the
  loop's, with `placement/`'s pin. **The errors it names are frozen** in
  `decided/errors.py`, without the truth, and its first check rebuilds them
  from the loop records.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m decided.ask --dry-run                                  # DE-g1..DE-g4; must pass first
    PYTHONHASHSEED=0 python3 -m decided.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m decided.score                         # Stage C, free, from the sessions
    PYTHONHASHSEED=0 .venv/bin/python -m decided.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m decided.ask --session pass1  # then pass2 and oncall, never side by side

**Told at a reported error what the base decided, the first call names the
right queue again** (`DE-c` and `DE-d` hold), **where the notice that names
nothing moves it** (`DE-b` holds), mostly to the queue the base had decided
wrongly. A protocol that tells the proposer its base erred should name what the
base decided.

**Told the queue, it writes the governing region whole more often, and not
much** (`DE-e` refuted, the drafter's bet). **Shown the rule, more often still**
(`DE-f` refuted). The model nests its draft in the rule it is shown, which is
the region whole where that rule holds the governing region and a cut where it
lies inside it. A row that bands what a shown rule does to the region should
split, in §0, by how the rule lies against it.

**At the rarest queue's tickets the rule notice gives the region back, with the
queue** (`DE-g` holds). Those are the tickets the impasse notice never reached
in a loop. Whether a loop that sends the rule notice compiles the queue is still
to run.

**At the defaults no notice wrote the region whole.** A first-call text that
gets a missing default written whole is still to be asked.

**A console that prints answers is read.** The asker's progress line prints each
answer's queue, and reading a log to see where a session stopped showed some
before Stage C. The FINDINGS declares them. An asker should print counts.

**WSL shut down under the rarest queue's session.** The supervisor died with it,
and the agent relaunched it. It skipped the sessions with records, and resumed
the session from its partial file.

**Its sessions were launched by the agent, as §2.5 let Sergi choose.** A
supervisor ran them one at a time, committed each record alone and pushed it to
one pull request. The merge waited for Sergi's word, and went in by auto-merge
once CI was green.

**`PLAN_REPORTED.md` closed on 2026-12-02: the loop whose first call is told,
at a reported error, what the base decided.** Seven signed rows: six
adjudicated, four held and two refuted, and one reported. Sergi signed §0 on
2026-12-02, before any figure it governs existed.
- **What it asked.** It ran `PLAN_PLACEMENT.md`'s v1c arm again with level 3's
  manual and reasoning on, three runs an arm, the arms alternating, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2, run `k` of each under the draws
  of that plan's c r`k`.
  - **v1c** is that plan's arm, called and not changed.
  - **v1r** is v1c with `PLAN_DECIDED.md`'s arm `d` notice at the first call of
    each escalation whose cause is an ERROR, and nowhere else: the queue the
    engine decided and the rule that decided it, filled by the loop from the
    engine's decision. The placement call repeats the conversation, so it
    carries the notice too.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_reported/FINDINGS_REPORTED.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `reported/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_REPORTED.md` and no other plan, and
  counts every such line.
- **What it calls.** `placement/`, `whole/`, `impasse/`, `decided/`, `channel/`,
  `reasoned_loop/`, `cause/`, `corrections/`, `manual/`, `blind/`,
  `authorship/`, `escalations/`, `reuse/` and `rung2/` are called by it and not
  edited. Its proposer and its asker are `placement/`'s, with that plan's pin.
  The decision reaches the proposer from the engine and the escalation's cause,
  and from nothing else.
- **It sends the manual's texts again, and one bit of the label**: the notice
  tells the proposer that the queue it names is not the ticket's. Its
  proposer-path modules are watched as the authority channel in
  `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m reported.run --dry-run                                    # RP-g1..RP-g3; must pass first
    PYTHONHASHSEED=0 python3 -m reported.sample                          # Stage A, free
    PYTHONHASHSEED=0 python3 -m reported.score                           # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m reported.gain                            # POST-RUN: whether the gain is the notice's or the draws'
    PYTHONHASHSEED=0 python3 -m reported.nest                            # POST-RUN: why the loop's first call nests in a crossing rule
    PYTHONHASHSEED=0 .venv/bin/python -m reported.run --smoke            # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m reported.run --arm v1r --rep 1  # then §2.3's order, never side by side

**Told at a reported error what the base decided, the loop's first call nests
its draft in the rule that decided** (`RP-a` refuted), **and the births win
their tickets** (`RP-b` holds, thin). Where that rule crosses the governing
region, the nest is a part of the region, and not the whole. A text that worked
asked alone can work in the loop by another road: a plan that moves a text into
a loop should band the mechanism it expects beside the outcome.

**The base decides more of the function** (`RP-c` holds, thin; `RP-d` holds),
which the impasse notice's loop did not. The gain rests on regions two v1c runs
lost, and one ticket's draw can carry a pair.

**At the rarest queue's reported errors it writes the region whole** (`RP-e`
holds), **and the base does not keep the queue better** (`RP-f` refuted, thin,
the drafter's bet). The round refused one whole draft for a rule of another
queue left without a side, and under one set of draws part of the queue never
escalates. A loop that relies on a whole draft should say in §0 what a refused
one costs, and a bet on a queue should read its supply first.

**Two verdicts are thin both ways**: a run of either arm, in place of its
median, would turn them. A plan that reads medians of three runs should say in
§0 what runs of both arms straddling a line mean.

**Read POST-RUN, the gain was mostly the notice's, and no draw the records can
name carries the row.** Set beside v1c under the same draws, v1r's gain traced
to tickets where v2b's paragraph almost never drew what the notice drew. One
draw, a wrong queue, carried a smaller part of the other pair's gain, and the
round another. **A class that reads which messages two runs sent says where a
text was sent, not what it did**: before crediting a text with what two runs
drew, pool the draws both prompts hold at the ticket. **And a default that holds
the rules it should lose to needs no side**: written whole, the keyword's
default let the security rules nest in it; cut, it left the rest of its part to
a rule that crossed them and needed edges the engine refused.

**Read POST-RUN, the loop's first call nests as asked alone, but at narrow
rules.** No rule that crosses the governing region holds the governing rule's
part, so every nest in one is a cut. Where the rule the notice names covers
little of the part, the loop nested where the asks mostly wrote the part whole,
at the same prompts too; elsewhere the two agree. **Count a stratum before
betting on it**: the bet's stratum was empty in the loop and in the asks, and a
count that reads no draft would have said so. **And set a text's draws beside
the other text's pool at its own tickets**: v1c's crossing errors fell at
tickets easier for v2b's paragraph, and the comparison across arms hid half of
what the notice did.

**Its runs were launched by the agent, as §2.5 let Sergi choose.** A supervisor
ran them one at a time, committed each record alone and pushed it to one pull
request. No run met a refusal for the rate or an outage. The merge waited for
Sergi's word, and went in by auto-merge once CI was green.

**`PLAN_DEFAULT.md` closed on 2026-12-04: a first-call text that gets a missing
default written whole.** Six signed rows adjudicated, three held and three
refuted, and one reported. Sergi signed §0 on 2026-12-03, before any figure it
governs existed.
- **What it asked.** It asked the loop's first call alone, with level 3's
  manual and reasoning on, at `PLAN_HALVES.md`'s tickets: two passes, then a
  session of the defaults' tickets. Four arms differ in one text.
  - **`i`** is `PLAN_CAUSE.md`'s impasse notice, and **`e`** the empty base, as
    that plan asked them.
  - **`n`** is `i` with a sentence after the notice: a missing rule that holds
    others is to be written whole, since the rules inside it stand and beat it
    there with nothing declared. `PLAN_IMPASSE.md` §2.1 had drafted it.
  - **`s`** is `i` under level 3's system prompt with one sentence after its
    account of containment, on what a rule that holds others does. It asks for
    nothing.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_default/FINDINGS_DEFAULT.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `default/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_DEFAULT.md` and no other plan, and
  counts every such line.
- **What it calls.** `cause/`, `halves/`, `impasse/`, `reported/`, `whole/`,
  `placement/`, `reasoned_loop/`, `first_match/`, `authorship/`,
  `escalations/`, `reuse/` and `rung2/` are called by it and not edited. Its
  asker is the loop's, with `placement/`'s pin.
- **It sends the manual's texts again, and changes the system prompt in one
  arm**, so its proposer-path modules are watched as the authority channel in
  `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m default.ask --dry-run                                  # DF-g1..DF-g4; must pass first
    PYTHONHASHSEED=0 python3 -m default.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m default.score                         # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m default.day                           # POST-RUN: draw or day, why the impasse notice moved between periods
    PYTHONHASHSEED=0 python3 -m default.catchall                      # POST-RUN: why the catch-all resists the notice's sentence
    PYTHONHASHSEED=0 .venv/bin/python -m default.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m default.ask --session pass1  # then pass2 and defaults, never side by side

**Told at the impasse to write a missing default whole, and why, the first call
writes it more often** (`DF-c` holds, thin), **and not the catch-all** (`DF-e`
refuted, thin). The defaults that cross other rules gave way, and the one that
holds every rule did not. A loop plan that sends the sentence should band the
catch-all apart.

**The same knowledge in the system prompt did nothing** (`DF-d` refuted). It
stood far from the impasse and asked for nothing, and the reasoning seldom read
it. A plan that puts a text in the system prompt should band whether the
reasoning reads it.

**The impasse notice moved between periods** (`DF-a` refuted, thin), **and the
empty base, asked beside it, did not.** The other rows read this period's arms,
as §0 said. A plan whose instrument row may read a drift should keep its
reference arms in the same period, as this one did.

**A shared classifier met an input no closed record held.** Stage C's first
launch stopped before it wrote a row, on a rule whose operator the DSL refuses,
which raised inside `placement/oncall.py`'s `draft_ext` before its own `except`
saw it. `default/score.py` was corrected in a commit of its own, at Sergi's word
and before any verdict existed, to class such a draft as `draft_ext` declares,
*no rule*. A new scorer should be run before signature on a rule the DSL
refuses, not only on an empty object.

**A closed thread's test pinned the tree's largest seed.** `tests/test_reported.py`
held that no package's seed exceeded `PLAN_DECIDED.md`'s, so this package's seed
failed it. It now reads the seeds below its own plan's. A test that guards a
seed's uniqueness should read the seeds below its own, not the tree's largest.

**The asker's console printed counts and hours, never an answer.**
`PLAN_DECIDED.md`'s printed queues, and reading a log showed some before Stage C.
Here no console log held a queue's name.

**Read POST-RUN, the impasse notice moved by the day, not by the draw.** Dealt
again within each prompt over every record that sent it, its draws in December
parted from the late window's as almost no deal did, and the empty base, asked
on the same days, did not move. It moved in the region and not in the queue, at
the tickets where the governing rule holds few rules of another queue or none.
**A rise beside a reference arm can be the reference's drift**: there the
notice's sentence stood above the notice by about what the notice had lost.
Read the reference's drift where the rise lies before crediting the text. **And
class counts across windows weigh the tickets as each window asked them**:
weigh each prompt alike before reading classes across windows.

**Read POST-RUN, the catch-all resists in part by what its class counts, and
mostly by the slices.** Rules of the catch-all's own queue decide almost half of
its part above it. The sentences wrote what it decides itself and left those
rules their tiers, which Stage C's class counts as a cut. Counted whole, those
answers bring the sentence nearly to its midpoint, and most of what it narrowed
there is still the ticket's combination. **A class that reads a default's part
counts against a draft what rules of its own queue decide above it**: read the
own part beside it. **And a line drawn on one pass carries that pass.** The
reading drew its lines on a pass where the sentence stood apart from its other
pass, as a side test of the other reading showed after the expectation was
frozen. Test a development pass against the others, arm by arm, before drawing
lines on it.

**Its sessions were launched by the agent, as §2.5 let Sergi choose.** A
supervisor ran them one at a time, committed each record alone and pushed it to
one pull request. No session met a refusal for the rate or an outage. Scheduled
checks, at Sergi's request, read counts alone and told him when pass 1 and the
last session ended. The merge waited for Sergi's word.

**`PLAN_MISSING.md` closed on 2026-12-06: the loop whose first call is told, at
an impasse, to write a missing rule that holds others whole.** Seven signed
rows: five adjudicated, four held and one refuted, one signed and not
adjudicated, and one reported. Sergi signed §0 on 2026-12-05, before any figure
it governs existed.
- **What it asked.** It ran `PLAN_IMPASSE.md`'s v1n arm again with level 3's
  manual and reasoning on, three runs an arm, the arms alternating, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2, run `k` of each under the draws
  of that plan's c r`k`.
  - **v1n** is that plan's arm, called and not changed.
  - **v1m** is v1n with `PLAN_DEFAULT.md`'s sentence after the impasse notice,
    arm `n`'s paragraph byte for byte, at the first call of each escalation
    whose cause is an IMPASSE, and nowhere else. The placement call repeats the
    conversation, so it carries the sentence too.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_missing/FINDINGS_MISSING.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `missing/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_MISSING.md` and no other plan, and
  counts every such line.
- **What it calls.** `impasse/`, `default/`, `placement/`, `whole/`, `cause/`,
  `channel/`, `reasoned_loop/`, `first_match/`, `blind/`, `authorship/`,
  `manual/`, `escalations/`, `edges/`, `reuse/` and `rung2/` are called by it
  and not edited. Its proposer is `impasse/`'s, subclassed for v1m's messages
  at an impasse, and its asker `placement/`'s, with that plan's pin. The
  sentence reaches the proposer as a flag the loop sets from the escalation's
  cause, and from nothing else.
- **It sends the manual's texts again**, so its proposer-path modules are
  watched as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m missing.run --dry-run                                    # MS-g1..MS-g3; must pass first
    PYTHONHASHSEED=0 python3 -m missing.sample                          # Stage A, free
    PYTHONHASHSEED=0 python3 -m missing.score                           # Stage C, free, from the runs
    PYTHONHASHSEED=0 python3 -m missing.gain                            # POST-RUN: whether the gain is the rule over the space's or the draws'
    PYTHONHASHSEED=0 python3 -m missing.rounds                          # POST-RUN: how often a round sets the ticket's rules apart
    PYTHONHASHSEED=0 .venv/bin/python -m missing.run --smoke            # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m missing.run --arm v1m --rep 1  # then §2.3's order, never side by side

**Told at an impasse to write a missing rule that holds others whole, the loop's
first call wrote the catch-all over the space at its first tickets** (`MS-b`
refuted), **and the loop met almost no impasse after it** (`MS-e` holds). The
row replicated a verdict read on answers asked alone, and in the loop it turned
at the ticket the loop meets first, where the asks had parted the two texts
most. A plan that carries a row asked alone into a loop should read the row at
the tickets the loop meets first.

**So the sentence never met a default that crosses other rules**, and the row
that reads them has no value. §0's rule for a row without material did its
work: it had said that a rule over the space born at the first tickets would
take those impasses away. A plan that sends a text at one cause should say in
§0 what a draft that ends the cause does to the rows that read it later.

**The base decided more of the function** (`MS-c` holds, thin; `MS-d` holds),
**and the whole defaults the sentence drew were born** (`MS-f` holds), with no
round to send: the catch-all crosses no rule. A row on what a round lets be
born can hold with nothing to refuse. A plan that bands one should count in §0
the drafts whose round has nothing to list.

**A rule over the space turns impasses into reported errors.** After it, every
ticket meets the base as a decision, and a wrong one escalates only where the
channel hears of it. The loop asked about as often as without the sentence,
mostly at reported errors, under the text both arms send there. A plan whose
text acts at the impasses should count what the base it leaves decides
unasked.

**Read POST-RUN, the gain was mostly neither the rule over the space's nor the
first calls' draws.** Set beside v1n under the same draws, most of the net lay
where both runs drew the same draft and parted after it, above all where one
run's round left that draft without a side against nearly every listed rule.
The medians' gap rested on the first calls' draws, and the rule over the space
was the only root of no point. **A step that follows an answer to the rules it
left out gathers the whole list**: a clause on the rule over the space held by
its letter, through every root the list carried, and missed its account. Count
what such a step gathers before a clause leans on one rule. **And a clause that
weighs two causes can turn on which rules it counts on which points**: read
with the losing run's rules of other queues counted on every point, as
`reported/gain.py` counted them, one clause that held would have failed.

**Read POST-RUN, v1c's round refuses an answer that places only what its
ticket needs, and one that names a rule by the manual's identifier.** Over
every run whose round is v1c's, each refused answer that placed exactly the
listed rules its ticket matches declared its draft above them all, and left the
rules that cross the draft away from the ticket without a side. At reported
errors, a list that held the ticket's rules was refused more often, at every
length. **A round that asks for a side against rules the ticket never meets
can be answered for the ticket alone**: a protocol that keeps such a round
should say in §0 what such an answer does. **And `PLAN_MANUAL.md`'s lesson holds
in the round.** Nearly every run's first rule writes a line of the manual
whole, and answers that named it only by the line's identifier left it without
a side, which the round refuses. **And read a confound where the clause
reads**: the bet's account said the tables showed no rise with the list's
length, true over every length and not over the lists of two rules or more the
clause read. The reading split by length, and the bet held in each band.

**Its runs were launched by the agent, as §2.5 let Sergi choose.** A
supervisor ran them one at a time, committed each record alone and pushed it to
one pull request. No run met a refusal for the rate or an outage. A watch, at
Sergi's request, read the supervisor's log and pid alone and told him as each
run ended. The merge waited for Sergi's word.

**`PLAN_QUESTIONS.md` closed on 2026-12-07: questions chosen to split the
rankings of the loop's own rules.** Six signed rows adjudicated, two held and
four refuted, and one reported. Sergi signed §0 on 2026-12-07, before any figure
it governs existed.
- **What it asked.** It scored every ranking of the eight queues, each made into
  an order of `PLAN_CORRECTIONS.md`'s three L final bases by
  `corrections/hierarchy.py`'s pulled construction, by the hidden policy's
  answers at tickets chosen where the leading rankings split.
  - **The kinds** are a yes or no about a queue, and a label. **The pools** are
    the arrivals' contested tickets and every contested point of the space.
  - **Beside the chosen arm** stand seeded draws from the same pool, at the
    optimizer audit's label budgets.
- **Where it is written up.** The record is
  `results_questions/FINDINGS_QUESTIONS.md`, and `STATUS.md` indexes its
  figures.
- **Everything in it is free** and reproduces from the committed records.
- **The gate.** Its one writer refuses while the plan carries a blank signature
  line. The gate reads `PLAN_QUESTIONS.md` and no other plan, and counts every
  such line.
- **What it calls.** `corrections/`, `manual/`, `escalations/`, `reuse/` and
  `rung2/` are called by it and not edited. `questions/select.py` names no truth
  and imports only what it is handed, and a test pins it.

The first command is blocking and writes nothing:

    python3 -m questions.score --dry-run          # QU-g1..QU-g3; must pass first
    PYTHONHASHSEED=0 python3 -m questions.score   # QU-a to QU-f, the readings of QU-g

**Asked where the leading rankings split, a few answers at the arriving tickets
came close to compiling at once and to the loop's own votes, and missed each in
one run** (`QU-a` and `QU-b` refuted). **Choosing beat drawing there** (`QU-c`
holds, thin), **and labels came near the best ranking** (`QU-e` holds). The
policy is no ranking: in two runs its answers at every arriving ticket point a
little away from the best.

**Over the space the chosen arm did worse** (`QU-f` refuted, the drafter's bet).
Its selector valued a question by its cell's weight, and a cell of the space can
be asked at many points. So it asked the heaviest cells again, its top set
stopped changing early, and drawing did better. §0 had seen that concentration
under stand-ins and bet against it. A selector that can ask a cell again should
band what a cell asked again buys.

**A share near the best can hide the rarest queue.** In one run the top set that
held `QU-e` put `ONCALL_ESCALATION` near the bottom, and recalled almost none of
it. A plan that bands a share of the space should band the rarest queue's recall
beside it.

**Few answers can leave the wrong rankings standing, not too many.** §0 read
`QU-d`'s refutation as ten answers leaving too many rankings. In the run that
refuted it they left few, all with one wrong queue first. A plan that bands a
top set after few answers should read what its rankings share.

**A pair a pool never asks need not be one its answers leave open.** §0 trusted
`QU-e`'s refutation most, on a run whose arriving tickets never part
`SECURITY_INCIDENT` from two queues. The pairs the pool does ask ordered them
all the same. Before betting on a pair a pool cannot see, read what the pairs
it does see order around it.

**A definition of done that asks for a clean tree cannot be met in Sergi's
sandbox.** Its placeholder files sit untracked in the root and set `git_dirty`.
A plan's §10 should ask for `code_dirty` false.

**`PLAN_NESTED.md` closed on 2026-12-07: a reviewer's answers decide which of
the loop's nested rules it keeps.** Six signed rows adjudicated, five held and
one refuted, and one reported. Sergi signed §0 on 2026-12-07, before any figure
it governs existed.
- **What it asked.** It took the rules of `PLAN_CORRECTIONS.md`'s three L final
  bases that lie inside a rule of a queue the declared ranking puts above their
  own, grouped them in units, and kept each unit unless the hidden policy's
  answers in its reach spoke against it.
  - **The kinds** are a label, and a yes or no about the base's own decision.
    **The pools** are the arriving tickets such a rule matches and every point
    one matches.
  - **Beside the chosen arm** stand seeded draws from the same pool, at the
    optimizer audit's label budgets, and as many units set aside at random.
- **Where it is written up.** The record is
  `results_nested/FINDINGS_NESTED.md`, and `STATUS.md` indexes its figures.
- **Everything in it is free** and reproduces from the committed records.
- **The gate.** Its one writer refuses while the plan carries a blank signature
  line. The gate reads `PLAN_NESTED.md` and no other plan, and counts every
  such line.
- **What it calls.** `corrections/`, `questions/`, `manual/`, `escalations/`,
  `blind/`, `reuse/` and `rung2/` are called by it and not edited.
  `nested/material.py`, `build.py` and `select.py` name no truth and import only
  what they are handed, and a test pins it. Every configuration the stage reads
  is installed into a fresh rung 2 engine first.

The first command is blocking and writes nothing:

    python3 -m nested.score --dry-run          # NE-g1..NE-g3; must pass first
    PYTHONHASHSEED=0 python3 -m nested.score   # NE-a to NE-f, the readings of NE-g

**Fifty answers on the loop's nested rules beat keeping them all and setting
them all aside, in every run** (`NE-a` and `NE-b` hold), **beat drawing**
(`NE-c` holds), **and beat any ranking of the queues and compiling at once**
(`NE-d` holds). In two runs they kept the loop's rule for the policy's
exception, which the guard had set aside with the rest. **They gain outside the
keyword half too** (`NE-e` holds, the bet), **and leave the rarest queue where
keep has it** (`NE-f` refuted).

**Setting rules aside is not an order.** In one run the configuration decided
more than the bound on every order of the base's rules. A plan that sets a
lever on which rules stand beside a bound on orders should say in §0 that the
bound does not cap it, as this one did.

**A ticket speaks for its cell.** In one run the chosen arm kept a broad rule
whose reach holds the policy's exception beside the security queue's tickets:
its first answers there named the exception's queue. Drawn tickets over the
space set the rule aside, and did better. A selector that asks each cell once,
at one point, should say in §0 what it does where a unit's reach holds two of
the policy's queues.

**The arriving tickets hold too few of the rarest queue's points to move it.**
In one run the rule that held the queue back was set aside only where the space
was asked. A plan that bands the rarest queue on answers at arriving tickets
should count, before signature, how few arriving tickets fall in the reaches it
needs.

**A drafter who has read the policy is not betting on what it reads.** §0 said
the drafter had read the hidden policy, so its expectations for the keyword
half were a reading, and its bet lay outside it. A plan whose drafter has read
the truth should say so in §0, and bet where the reading does not reach.

**A record whose rows keep only fractions written as text cannot be checked in
bold.** `tests/test_prose_tables.py` reads a bold figure in a verdict table
against the numbers its row holds, and this record's shares are strings, so its
table bolds nothing and says why. A scorer should write a decimal beside each
exact fraction it adjudicates.

**`PLAN_ERRING.md` closed on 2026-12-08: `PLAN_NESTED.md`'s lever, answered by
a reviewer who errs.** Six signed rows adjudicated, four held and two refuted,
and one reported. Sergi signed §0 on 2026-12-07, before any figure it governs
existed.
- **What it asked.** It ran `PLAN_NESTED.md`'s lever again, unchanged, on
  `PLAN_CORRECTIONS.md`'s three L final bases, with the hidden policy's answers
  given by seeded reviewers who err at fixed rates.
  - **The shapes** are at random, toward the guard's decision and toward keep's.
    Each reviewer is one belief per point, read by both kinds of question.
  - **The rows** count the reviewers whose chosen arm, after fifty answers at
    the arriving tickets, builds a configuration above one of `PLAN_NESTED.md`'s
    lines.
- **Where it is written up.** The record is
  `results_erring/FINDINGS_ERRING.md`, and `STATUS.md` indexes its figures.
- **Everything in it is free** and reproduces from the committed records.
- **The gate.** Its one writer refuses while the plan carries a blank signature
  line. The gate reads `PLAN_ERRING.md` and no other plan, and counts every
  such line.
- **What it calls.** `nested/` and `reuse/` are called by it and not edited.
  `erring/noise.py` names no truth, and a test pins it. Every configuration the
  stage reads is installed into a fresh rung 2 engine first.

The first command is blocking and writes nothing:

    python3 -m erring.score --dry-run          # ER-g1..ER-g3; must pass first
    PYTHONHASHSEED=0 python3 -m erring.score   # ER-a to ER-f, the readings of ER-g

**Erring at random a quarter of the time, fifty chosen answers still beat both
blind choices** (`ER-a` and `ER-b` hold), **and errors toward either blind
choice leave them above both** (`ER-e` and `ER-f` hold). **They no longer beat
any ranking of the queues and compiling at once for four reviewers in five**
(`ER-c` refuted, the bet, and `ER-d` refuted).

**A lever that asks each cell once bets a heavy unit on one answer.** Where one
answered cell outweighs the rest of a unit's reach, a wrong answer there moves
the unit whole, or leaves it to the lighter cells when it names neither side.
Such answers carried most of the refuting run. More answers repaired a unit
whose other cells could outvote the wrong answer, and not one that one cell
decides. A selector that asks a heavy cell again, or a builder that sets a unit
aside only on a margin, is another lever, with its own plan.

**A margin smaller than one unit's cost is one error wide.** In the refuting
run the margin above the best ranking and at once was smaller than what one
keyword unit costs. A plan that counts reviewers above a line should set each
run's margin beside the units that can cross it, and count in §1, before
signature, the units one answer decides. This one did both, and §0 named the
units that refuted it.

**An alarm built on errors that share a lean agrees with them.** A
configuration never abstains, so the answers it decides against are its only
alarm. At random they rose with the rate. Toward keep, at the highest rate,
they fell below a reviewer who never errs. A plan that reads them as an alarm
should say in §0 what it reads where the errors lean one way.

**An error can help.** A few reviewers' wrong answers set aside the unit that
holds the rarest queue back, which the right answers at the arriving tickets
keep. A count above a line says where reviewers land, not why: read the units
each configuration moves.

**A record that keeps its counts as numbers can be checked in bold.** The
scorer wrote each run's count as an integer, as `PLAN_NESTED.md`'s lesson asked,
so `tests/test_prose_tables.py` reads the verdict table's bold counts against
the record. Its shares are still fractions written as text, and the table does
not bold them.

**A free stage can outlive the harness too.** Stage C scored its three runs
side by side, in three processes, and still ran for most of an hour. It was
launched detached from the agent's harness, as the paid sessions are.

**`PLAN_AGAIN.md` closed on 2026-12-08: `PLAN_ERRING.md`'s lever, with a
selector that asks again where one answer decides a unit.** Six signed rows
adjudicated, one held and five refuted, and one reported. Sergi signed §0 on
2026-12-08, before any figure it governs existed.
- **What it asked.** It ran `PLAN_NESTED.md`'s lever again on
  `PLAN_CORRECTIONS.md`'s three L final bases, under new seeds of
  `PLAN_ERRING.md`'s reviewer erring at random a quarter of the time, with two
  selectors beside `PLAN_NESTED.md`'s, *plain*.
  - **The trigger** acts where a unit hangs: where one answer, changed, would
    turn it. **Repeat** asks that cell again at another arriving ticket, and
    **spread** asks the unit's heaviest cell not yet asked. A trigger answer
    counts toward the budget.
  - **The rows** read one arm's mean gain over another after fifty answers at
    the arriving tickets, labels or yes or no, and hold when it is above zero
    in every run.
- **Where it is written up.** The record is `results_again/FINDINGS_AGAIN.md`,
  and `STATUS.md` indexes its figures.
- **Everything in it is free** and reproduces from the committed records.
- **The gate.** Its one writer refuses while the plan carries a blank signature
  line. The gate reads `PLAN_AGAIN.md` and no other plan, and counts every such
  line.
- **What it calls.** `nested/`, `erring/` and `reuse/` are called by it and not
  edited. `again/trigger.py` names no truth, and a test pins it. Every
  configuration the stage reads is installed into a fresh rung 2 engine first.

The first command is blocking and writes nothing:

    python3 -m again.score --dry-run          # AG-g1..AG-g3; must pass first
    PYTHONHASHSEED=0 python3 -m again.score   # AG-a to AG-f, the readings of AG-g

**Asking again the cell a unit hangs on does not leave fifty answers deciding
more in every run** (`AG-a` refuted, and `AG-b` refuted, the bet). **Asking
another cell of the unit does with labels, thinly** (`AG-c` holds, thin),
**and not with yes or no** (`AG-d` refuted). **Neither selector beats the
other in every run** (`AG-e` and `AG-f` refuted).

**A selector that acts on its answers goes where its errors send it.** §0's
arithmetic followed each arm's path at rate 0, and the rows of the selector
that asks another cell missed their sign in half their runs. In two of them,
under errors, its trigger acted at units it does not reach at rate 0. The plan
had warned that a wrong answer moves the path. A plan whose selector reads its
own answers should draw its expectations under the errors it bands, not along
the path at rate 0.

**A second answer counted in the budget displaces a new one.** By fifty answers
the selector that asks again had asked fewer new cells than plain, and in one
run the cells it pushed past fifty were those that set two keyword units
aside. At as many new cells as plain asked, it gained in most run-and-kind
pairs. A plan that bands asking again at a fixed budget should read it at
matched new cells too, as this one's reported row did.

**An order of the same cells moves only what the budget cuts.** Spread asks
plain's cells sooner, and its gain over plain was nearly gone by a hundred
answers. A plan that bands an order should say in §0 at which budgets the arms
can still differ.

**A thin hold can rest on errors that help.** In one run the row that held
rests on two reviewers whose wrong answers set aside a unit the arriving
tickets keep and the space does not. The thin label caught it, and §6.9 of the
plan had named the unit. A plan that reads a mean gain under errors should name
in §0 the units where its pool and its surface disagree, and read each run
without the reviewers who move them.

**A record that keeps a decimal beside each fraction can be checked in bold.**
The scorer kept each run's mean as an exact fraction, its decimal and its
points, as `PLAN_NESTED.md`'s lesson asked, so `tests/test_prose_tables.py`
reads every bold mean of the verdict table against the record.

**`PLAN_REVIEWER.md` closed on 2026-12-09: `PLAN_NESTED.md`'s lever, answered
by the loop's own model as its reviewer.** Six signed rows: five adjudicated,
one held and four refuted, and one reported. Sergi signed §0 on 2026-12-09,
before any figure it governs existed.
- **What it asked.** It asked the loop's own model, with level 1's catalogue
  and reasoning on, `PLAN_QUEUE_ALONE.md`'s plain question for the queue of
  every arriving ticket, in two passes. Pass 1's answers stood where the hidden
  policy's had on `PLAN_NESTED.md`'s lever, on `PLAN_CORRECTIONS.md`'s three L
  final bases.
  - **Beside them** stood shuffled reviewers, the hidden policy wrong at as
    many askable tickets as the model, at random, and `PLAN_CORRECTIONS.md`'s
    at-once asks with no label, each read as a reviewer through the lever.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_reviewer/FINDINGS_REVIEWER.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `reviewer/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_REVIEWER.md` and no other plan,
  and counts every such line.
- **What it calls.** `nested/`, `erring/`, `again/`, `questions/`,
  `corrections/`, `queue_alone/`, `placement/`, `reasoned_loop/`,
  `first_match/`, `authorship/`, `manual/`, `reuse/` and `rung2/` are called by
  it and not edited. Its asker is the loop's, with `placement/`'s pin.
  `reviewer/reviewers.py` names no truth, and a test pins it.
- **It sends the manual's texts again**, level 1's catalogue, so its
  proposer-path modules are watched as the authority channel in
  `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m reviewer.ask --dry-run                                  # RV-g1..RV-g3; must pass first
    PYTHONHASHSEED=0 python3 -m reviewer.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m reviewer.score                         # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m reviewer.names                         # POST-RUN: why the model names what it names
    PYTHONHASHSEED=0 .venv/bin/python -m reviewer.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m reviewer.ask --session pass1  # then pass2, never side by side

**Under the catalogue, the model's answers built about what setting every
nested rule aside builds** (`RV-a` and `RV-b` refuted). In the keyword's region
it reviewed by the line the catalogue gives security: at the policy's exception
it named the security queue, as everywhere else in that region, and set the
loop's rule for the exception aside. Outside that region its answers gained
nothing over keeping every rule (`RV-e` refuted). A plan that asks a model to
review where the policy makes an exception should say in §0 whether the
model's text states it.

**Its errors cost the lever more than as many placed at random** (`RV-c` holds,
thin), **and the same catalogue compiled in one answer reviewed better** (`RV-d`
refuted, the bet). Those compiles had been paid for by `PLAN_CORRECTIONS.md`. A
plan that buys a reviewer ask by ask should set beside it the compiles the tree
already holds, read as reviewers, as this one did.

**A median of draws that fall in clusters says which cluster its middle draw
fell in.** The shuffled reviewers fell in clusters by what they decide of the
keyword half, and in one run the two passes' medians fell in different
clusters, with the model's two configurations close together. The thin label
caught it. `PLAN_SPOTCHECK.md`'s lesson holds for draws of reviewers too: band
how many draws lie above the value, and say so in §0.

**Price an ask from the records of the same question.** §1 priced the asks from
the loop's first call on the same pin, and cited beside it that the plain
question had reasoned little at level 3. At level 1 it reasoned little too,
and the passes cost a fraction of §1's estimate and took a fraction of its
time.

**Read POST-RUN, the model reviews by the line an attribute evokes, and reads
nothing the catalogue does not say.** At the policy's exception it cited
security's line and set aside the attributes the exception reads. At
`T3_ENGINEERING`'s tickets it said it could not tell a bug from the ticket, and
named `T2_TECHNICAL`. It said the same at `T2_TECHNICAL`'s tickets of the same
severity, where `T2_TECHNICAL` is right: the policy parts the two by product,
which no line names. A plan that asks a model to review by a text should count,
before signature, which of the policy's partitions the text can name. **And a
reason is a draw where its answer is not**: asked the same prompts again, the
model named the same queue at T3's tickets, and drew its doubt at other
tickets. A codebook read on a second pass says which reasons recur, not which
tickets carry them.

**Its sessions were launched by the agent, as §2.7 let Sergi choose.** The
agent ran the smoke run, and a supervisor ran the two passes one at a time. It
committed each record alone and pushed it to one pull request. No session met
a refusal for the rate or an outage. The merge waited for Sergi's word.

**`PLAN_FAMILY.md` closed on 2026-12-11: three closed asks, asked again of a
model of another family.** Seven signed rows: five adjudicated and held, one
signed and not adjudicated, and one reported. Sergi signed §0 on 2026-12-10,
before any figure it governs existed.
- **What it asked.** It asked `tencent/hy3`, pinned to Tencent's fp8 endpoint,
  three closed asks, each in its closed plan's bytes and under its closed
  request, with only the model and the pin replaced. The loop's own model was
  asked again beside it, pinned to DeepInfra's fp8 endpoint, in the same
  sessions, several asks at a time through `harness/ask_pool.py`.
  - **First match's plain question** at level 3, with reasoning off and on.
  - **The compile** at every level.
  - **The reviewer's plain question** at level 1, its answers read through
    `PLAN_NESTED.md`'s lever on `PLAN_CORRECTIONS.md`'s three L final bases.
- **Where it is written up.** The record is
  `results_family/FINDINGS_FAMILY.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `family/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_FAMILY.md` and no other plan, and
  counts every such line.
- **What it calls.** `first_match/`, `queue_alone/`, `manual/`, `reviewer/`,
  `nested/`, `erring/`, `placement/`, `reasoned_loop/`, `apply/`,
  `authorship/`, `reuse/` and `rung2/` are called by it, with their callees,
  and not edited. Its askers are the closed plans', each with the model and the
  pin replaced.
- **It sends the manual's texts again**, level 3's rules and level 1's
  catalogue, so its proposer-path modules are watched as the authority channel
  in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m family.ask --dry-run                                  # FA-g1..FA-g3; must pass first
    PYTHONHASHSEED=0 python3 -m family.sample                        # Stage A, free
    PYTHONHASHSEED=0 python3 -m family.score                         # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m family.names                         # POST-RUN: why hy3 names what it names
    PYTHONHASHSEED=0 python3 -m family.readings                      # POST-RUN: the closed rows for hy3, its language, and where it erred elsewhere
    PYTHONHASHSEED=0 python3 -m family.register                      # POST-RUN: the language count's "no", what the keyword and off hours call, and t2_low
    PYTHONHASHSEED=0 .venv/bin/python -m family.ask --session smoke  # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m family.ask --session fm1    # then fm2, compile, rv1, rv2, never side by side

**Asked of a model of another family, the three asks came out as they had for
the loop's own model** (`FA-c`, `FA-d`, `FA-e` and `FA-f` hold). Without
reasoning, hy3 misapplied the list by the same mechanism, at partly other
rules. Compiled once, it wrote the policy. Under the catalogue it reviewed the
policy's exception by security's line, and its answers beat both blind choices
in no run. So `PLAN_REVIEWER.md`'s reading is not deepseek's alone. Two
families that agree are evidence for the catalogue, not every family.

**Ask the reference again beside the new model** (`FA-a` holds). deepseek,
asked in the same sessions, moved a little from its records and crossed no
line, so the family rows read against a reference of the same days. A plan that
sets a new model beside closed records should ask the old one again beside it,
as this one did.

**A protocol carried to a new model carries its validity** (`FA-b`
unadjudicable). With reasoning on, hy3 wrote the queue inside a JSON key at a
few answers. §0's validity does not read it there, and first match's protocol
does not ask such an answer again. Every answer the row read was right, and the
row lost its value. The smoke run had not shown it. A plan that asks a new
model under a closed protocol should ask again every answer its validity
refuses, as the reviewer's protocol does, or say in §0 what an answer of
another form does to its rows.

**A pinned provider's price can move by the hour.** Tencent billed hy3 at a
larger share of its listing from midnight UTC, and nothing in the records says
why. A plan that prices a pin from its smoke run should read the bills by hour
as well as by generation id.

**A new model's pace is its own.** §1 said hy3's was unknown. It reasoned far
longer than deepseek and answered far more slowly, and the reviewer's passes
were most of the sessions' hours. A plan that adds a model should price its
time from that model's smoke calls, and say how few they are.

**Its sessions were launched by the agent, as §2.10 let Sergi choose.** The
agent ran the smoke run, and a supervisor ran the five sessions one at a time.
It committed each record alone and pushed it to one pull request. No session
met a refusal for the rate or an outage. The merge waited for Sergi's word.
Stage C ran detached from the agent's harness.

**Read POST-RUN, hy3 names by the line an attribute evokes, as deepseek does.**
`family/names.py` read its reviewer's reasoning with `reviewer/names.py`'s
codebook, and the codebook did not carry as it stood: hy3 reasons in Spanish in
most answers, under the same prompt, and says *fallo* where deepseek says
*bug*. With a Spanish alternative frozen on its pass 1, the reading came out as
deepseek's. **A codebook carried to another model carries its language**: run
each model's development set before trusting a shared code. **And a difference
in a reason read on one pass is one draw of each model**: the ladder, T2 before
T3, set hy3 apart from deepseek on pass 1, and the clause drafted on it failed
on pass 2.

**Read POST-RUN, the closed rows read for hy3 come out as deepseek's, but one,
and its register is drawn.** `family/readings.py` read four closed rows for hy3
with their closed rules. The reviewer's came out as on deepseek's records, and
under the catalogue its compile recalled the account manager where deepseek's
does not. The security keyword and off hours call its English register, and
within its cell a ticket's register is a draw. Elsewhere both families named by
the line an attribute evokes, and parted where no line names the ticket's
attributes. **A reading carried to another prompt carries its prompt**: two
clauses carried what the reviewer's question showed of the register to first
match's prompt, and both failed. **And take chance agreement within the cells
that move a draw**, before reading a ticket's agreement with itself as its own.

**Read POST-RUN, first match's register was the language count's.**
`family/register.py` found that `family/names.py`'s count of common words reads
`no` as Spanish, and first match's walk of the list writes `-> no` at every
rule, in English. Corrected, hy3 reasons in English under that prompt nearly
always, and the reading that its register follows the list is withdrawn by an
erratum in place. Under the reviewer's question the two counts agree. The
keyword and off hours call two English openings, and `t2_low`'s errors are
severity 4's, in both families. **A count of common words counts what a
procedure writes**: read a new prompt's answers by their first words beside the
count before trusting it.

**`PLAN_HANDED.md` closed on 2026-12-12: the loop from a base compiled once
from the prose manual.** Seven signed rows: six adjudicated and held, and one
reported. Sergi signed §0 on 2026-12-12, before any figure it governs existed.
- **What it asked.** Every run started from one base, the seed:
  `PLAN_FAMILY.md`'s compile of level 2's prose manual by the loop's own model,
  with reasoning off. The seed lacks one region, where the prose says
  *muchisimos*. On it the plan ran `PLAN_PLACEMENT.md`'s v1c loop under level
  2's system prompt, with reasoning on, three runs an arm, the arms alternating,
  under `PLAN_CHANNEL.md`'s channel at coverage 1/2, run `k` of each under the
  draws of that plan's c r`k`.
  - **`c`** sends v2b's blind paragraph at a reported error, and tells the
    proposer nothing.
  - **`d`** sends `PLAN_REPORTED.md`'s notice there: the queue the engine
    decided and the rule that decided it.
  - **`l`** sends `PLAN_CORRECTIONS.md`'s report there: the ticket's true
    queue.
  - **Beside each `l` run**, the model compiled the prose again at once, with
    that run's labels and without.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_handed/FINDINGS_HANDED.md`, and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same rules back, so a paid run does not start
  without Sergi asking for it.
- **The gate.** Every writer in `handed/` refuses while the plan carries a
  blank signature line. The gate reads `PLAN_HANDED.md` and no other plan, and
  counts every such line.
- **What it calls.** `placement/`, `corrections/`, `reported/`, `channel/`,
  `reasoned_loop/`, `manual/`, `family/`, `queue_alone/`, `first_match/`,
  `blind/`, `authorship/`, `edges/`, `fidelity/`, `escalations/`, `reuse/` and
  `rung2/` are called by it and not edited. Its proposers are `corrections/`'s
  for `c` and `l` and `reported/`'s for `d`, each under level 2's system
  prompt. Its asker is `placement/`'s, with that plan's pin, and its at-once
  asker is `corrections/`'s.
- **It sends the manual's texts again, and arm `l` hands the proposer a label
  by `PLAN_CORRECTIONS.md`'s one route.** Its proposer-path modules are watched
  as the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m handed.run --dry-run                                     # HD-g1..HD-g3; must pass first
    PYTHONHASHSEED=0 python3 -m handed.sample                           # Stage A, free
    PYTHONHASHSEED=0 python3 -m handed.score                            # Stage C, free, from the runs
    PYTHONHASHSEED=0 .venv/bin/python -m handed.run --smoke             # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m handed.ask --session smoke     # then one A_0
    PYTHONHASHSEED=0 .venv/bin/python -m handed.run --arm d --rep 1     # then §2.3's order, never side by side
    PYTHONHASHSEED=0 .venv/bin/python -m handed.ask --session at_once   # after the ninth run

**Told at a reported error what the base decided, the loop repaired the region
the compile left vague, as it did told the true queue** (`HD-a` and `HD-b`
hold). **Patching kept what the seed had right, and compiling again did not**
(`HD-e` holds). A base compiled once decides, and the loop repairs what the
prose left vague, given a report of what the base decided. That is one seed
and one vague word: a plan that carries the claim further should start from a
seed with more to repair.

**Told nothing, the loop closed the gap in one run of three** (`HD-c` holds,
thin), **and the harm that lasted was one blind draw's** (`HD-d` holds). Two
runs drew the same narrow rule at the same ticket, from the same prompt, and
their rounds declared it above the seed's rules, against the policy. A plan
that starts a loop from a base it trusts should say in §0 what a side declared
against that base does.

**The bet held by another road.** §0 expected the notice's drafts to nest in
the rule it names, and most were the region whole, across that rule. A plan
that bets on a mechanism should band it beside the outcome, as
`PLAN_REPORTED.md`'s lesson asks.

**v1c's round refused whole drafts whose answers placed only their ticket's
rules**, as `PLAN_MISSING.md`'s reading of the round had found. A loop that
relies on a whole draft under that round should say in §0 what such an answer
does.

**A bound is not an estimate.** §1 bounded the runs as if every arm escalated
like one that never closes its gap. The arms whose first call closed it
escalated little, and the runs cost a fraction of the bound. Price each arm by
what its first calls are expected to do.

**Its runs were launched by the agent, as §2.5 let Sergi choose.** A supervisor
ran them one at a time, then the at-once session, and committed each record
alone. No pull request was open, so it pushed nothing; the agent pushed the
branch and opened the pull request at Sergi's word, after Stage B. No run met a
refusal for the rate or an outage. The merge waited for Sergi's word, and went
in by auto-merge once CI was green. Stage C ran detached from the agent's
harness.

**`PLAN_EDIT.md` closed on 2026-12-17: at a reported error, an edit with no
model, on policies it had never met.** Eight signed rows: seven adjudicated,
three held and four refuted, and one reported. Sergi signed §0 on 2026-12-17,
before any figure it governs existed.
- **What it asked.** `PLAN_HANDED.md` had repaired a base with a model, with no
  control that used none. This plan ran an edit with no model on twenty policies
  of `PLAN_SENSITIVITY.md`'s family, damaged in known ways, under
  `PLAN_CHANNEL.md`'s channel at coverage 1/2, three draws a base.
  - **The edit** widens one rule of the queue the notice names, just enough to
    hold the ticket, and places it. It never undoes an earlier notice.
  - **The other arms** drop one part of it, or know less: told only that the
    decision was wrong, or told by a reviewer who errs.
  - **Every row reads the traffic**, the exact share of arrivals under
    `harness/domain.py`'s distribution. It is a third surface, and chains with
    neither the corpus nor the space.
- **Where it is written up.** The record is `results_edit/FINDINGS_EDIT.md`, and
  `STATUS.md` indexes its figures.
- **Everything in it is free** and reproduces from the committed records.
- **The gate.** Its one writer refuses while the plan carries a blank signature
  line. The gate reads `PLAN_EDIT.md` and no other plan, and counts every such
  line.
- **What it calls.** `sensitivity/`, `channel/`, `manual/`, `students/`,
  `nested/`, `erring/`, `escalations/`, `reuse/` and `rung2/` are called by it
  and not edited. `edit/editor.py` names no truth, and a test pins it. Every
  final list the stage reads is installed into a fresh rung 2 engine first.

The first command is blocking and writes nothing:

    python3 -m edit.score --dry-run          # ED-g1..ED-g4; must pass first
    PYTHONHASHSEED=0 python3 -m edit.score   # ED-a to ED-g, the readings of ED-h

**`PLAN_HANDED.md`'s gap was an easy one** (`ED-a` refuted, the bet). An edit
with no model closes it too, and on policies it had never met the same edit
closes less than half of what is wrong. A plan that pays a model to repair a base
should set a free repair beside it on the same notices, this edit or the ticket's
own row, and say in §0 what the model has to add.

**An edit that satisfies every notice can break what no notice touches** (`ED-b`
refuted). It put right nearly all that was wrong, and still ended many runs below
where they began. All it broke lay at tickets nobody had reported. A plan that
patches a base it trusts should band what the patch breaks beside what it
repairs, and band it where little is wrong.

**What a notice has to carry is the queue's name** (`ED-c` holds), **and a patch
has to remember its earlier notices** (`ED-e` holds). Told only that a decision
was wrong, the edit did harm. Without its memory it undid its own repairs.

**A reviewer who errs at one ticket in a hundred is enough to spoil it** (`ED-f`
refuted). False notices come at the same rate however little is left to repair. A
plan that feeds a patch from a reviewer should check the notices first.

**A part can be worth nothing at the level its row reads, and something at
another.** Counting the decisions an edit changes was worth nothing where much
was wrong (`ED-d` refuted), and helped a base that was nearly right. Widening a
rule was the reverse (`ED-g` holds). A plan that bands a part should say in §0
why its row reads that level, and report the others.

**The policy an instrument was built on flatters it.** On damaged copies of the
hidden policy the edit would have met `ED-a`'s line. On policies it had never met
its repair carried over, and its harm grew. Adjudicate an instrument on policies
it was not built on, as this plan did, and do not draw its expected figures from
the one it was.

**A replay run to look is not a reading.** While writing the FINDINGS the drafter
replayed the edit's runs outside the record, to see where the harm is done. The
FINDINGS says so and gives no figure of it. A POST-RUN reading of those paths has
to say that its author had seen them.

**A free stage's hours are the machine's.** Other sessions shared the processors,
and the suite inside the first check took several times what the drafter had
measured. Say whether an estimate assumes an idle machine.

**`PLAN_MODEL_EDIT.md` closed on 2026-12-23: at a reported error, a model writes
the repair, beside two repairs that cost nothing.** Seven signed rows: six
adjudicated and held, and one reported. Sergi signed §0 on 2026-12-19, before
any figure it governs existed.
- **What it asked.** `PLAN_EDIT.md` had set the bar a model has to clear at a
  reported error: its edit, and the ticket's own row on top. The loops' own
  model, with reasoning on and no manual, was shown a damaged list, the new
  notices and the tickets of earlier ones. It was told that the list is a
  damaged copy, and the ways it can be damaged. A check that reads no truth kept
  a change only if it put a noticed ticket right and wronged none that was
  right. It heard forty notices a run at most, under `PLAN_CHANNEL.md`'s channel
  at coverage 1/2.
  - **`each`** asks at every notice, and **`tens`** at every tenth, with the ten
    together.
  - **The bases** are three groups of twenty: new policies of
    `PLAN_SENSITIVITY.md`'s family with six damages and with one, shown under
    queue names that say nothing, and copies of the hidden policy with six. One
    run a base.
  - **Beside them**, `PLAN_EDIT.md`'s edit and the ticket's own row ran again on
    the same bases, at no cost, with a reference that knows the damages.
  - **Every row reads the traffic**, as `PLAN_EDIT.md`'s did.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_model_edit/FINDINGS_MODEL_EDIT.md`, and `STATUS.md` indexes its
  figures.
- **What spent.** Stage C is free and reproduces from the committed records.
  Stage B spent: its records are guarded, and a re-run neither overwrites them
  nor gives the same answers back, so a paid session does not start without
  Sergi asking for it.
- **The gate.** Both writers in `model_edit/` refuse while the plan carries a
  blank signature line. The gate reads `PLAN_MODEL_EDIT.md` and no other plan,
  and counts every such line.
- **What it calls.** `edit/`, `sensitivity/`, `placement/`, `reasoned_loop/`,
  `corrections/`, `authorship/`, `reuse/` and `rung2/` are called by it, with
  their callees, and not edited. Its asker is `corrections/ask.py`'s at-once
  asker, unchanged, with `placement/`'s pin.
- **It hands the model the reviewer's queue by `PLAN_CORRECTIONS.md`'s one
  route**, and no manual. Its three modules on the model's path are watched as
  the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m model_edit.run --dry-run                                         # ME-g1..ME-g4; must pass first
    PYTHONHASHSEED=0 python3 -m model_edit.score                                # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m model_edit.changes                              # POST-RUN: why its changes repair and seldom break
    PYTHONHASHSEED=0 python3 -m model_edit.readings                             # POST-RUN: which change undoes a break, why the model nests, why moves break
    PYTHONHASHSEED=0 python3 -m model_edit.missed                               # POST-RUN: why a point repaired first is put right less, what the codebook misses
    PYTHONHASHSEED=0 .venv/bin/python -m model_edit.run --smoke                 # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m model_edit.run --session tens_unseen   # then §8's order, never side by side

**A model that writes the repair beats both free repairs, on policies it had
never met and on the hidden one's copies, asked at every notice or ten at a
time** (`ME-a` to `ME-d` hold, `ME-b` the bet). **Where one thing was wrong it
almost never harmed** (`ME-e` and `ME-f` hold), which the edit could not. That
is a model told how its list is damaged, under a reviewer who never errs. A plan
that carries the claim further should take one of the two away.

**A mechanism read in one protocol did not carry to this one.** §0 expected the
model asked at every notice to nest its draft in the rule that decided, as it
had in `PLAN_REPORTED.md`'s loop, and four of its six expectations failed. A
plan that bets on a mechanism from another protocol should say in §0 what its
own protocol changes.

**Blind stand-ins price a line, not a model.** §0's stand-ins guessed blindly,
and said what each line asks of a repairer. The model's changes seldom broke
what was right. Read a stand-in's table as a line's demand, never as a forecast.

**It wrote few damaged rules back as they were**, and repaired with rules of its
own.

**Read POST-RUN, its changes churn, and the churn ends mostly right.** Tried
one at a time on the list each came to, the changes the check let in broke a
large part of what they repaired, and later changes put most of it right again,
where no ticket arrives nearly as much as where one does. The check kept out
little. The model repaired mostly with rules nested in a rule of another queue,
even where the damage was a rule narrowed, widened or given another queue, and
its replacements seldom found the damaged rule. **A change read alone is not
what the list keeps of it**: a plan that bands what a repairer breaks should read
the last list, and the changes one at a time beside it, before saying why.

**Read POST-RUN, the churn ends right where a later notice shows what a change
broke.** A change breaks only where no notice has looked, and later changes put
it right at the asks whose notices fall in what it broke, mostly on the rule
that broke it. The model nests inside the rule a notice names, which it reads as
too broad: at a narrowed rule that rule is another, and at a rule given another
queue it reads the queue as breadth. Most moves turn orders the base had right,
to repair something else. **A clause read in every session can hold on a
sliver**: the bet held in two sessions on almost none of their breakage. A
reading should set the material beside the verdict.

**Read POST-RUN, a point repaired first is put right less because its break is
small.** Fewer notices land on it before the run's notices end, and shown, it is
put right about as often as a point the base had right. Its size carries more of
the gap than its lateness. **A gap between two kinds of point can be the gap
between their breaks**: standardize by how often a notice can land on each
before crediting the kind. **And the nest reading's codebook holds by hand.** Two
readers found breadth a little more often than its phrases did, and nowhere it
had not, and the damaged rule's own fault about as seldom. **A reader by hand
can search a text instead of reading it**: audit what each received, by shares,
before gathering its codes.

**A ceiling priced at listed rates runs under the bill.** The sessions were
billed above §2.6's rates, as the smoke run had been. A plan whose ceiling is
tight should price it at the smoke run's bills.

**Its sessions were launched by the agent, as §2.6 let Sergi choose.** A
supervisor ran them one at a time, four runs at a time inside each, committed
each record alone through the hook, and pushed nothing. No session met a refusal
for the rate or an outage. Stage C ran detached from the agent's harness.

**`PLAN_SELFCHECK.md` closed on 2026-12-27: at a reported error, an edit with no
model that checks itself against its own log.** Eight signed rows: seven
adjudicated, five held and two refuted, and one reported. Sergi signed §0 on
2026-12-26, before any figure it governs existed.
- **What it asked.** `PLAN_EDIT.md`'s edit broke what nobody had complained
  about. This plan gave it a log of the arrivals it had decided in silence, and
  ran it on twenty new policies of `PLAN_SENSITIVITY.md`'s family, damaged in
  known ways, under `PLAN_CHANNEL.md`'s channel at coverage 1/2, three draws a
  base.
  - **The check** refuses a change that would turn more than three silent
    decisions for each notice it puts right. The three comes from the coverage.
    A change refused leaves the ticket's own row on top.
  - **Beside it** stand that plan's edit unchanged, the tickets' rows alone, and
    the edit accepted as often by a coin. The check, the edit and the rows also
    run under a reviewer who errs.
  - **Every row reads the traffic**, as `PLAN_EDIT.md`'s did.
- **Where it is written up.** The record is
  `results_selfcheck/FINDINGS_SELFCHECK.md`, and `STATUS.md` indexes its
  figures.
- **Everything in it is free** and reproduces from the committed records.
- **The gate.** Its one writer refuses while the plan carries a blank signature
  line. The gate reads `PLAN_SELFCHECK.md` and no other plan, and counts every
  such line.
- **What it calls.** `edit/`, `model_edit/material.py`, `channel/`, `manual/`,
  `sensitivity/`, `rung2/` and `reuse/` are called by it and not edited.
  `selfcheck/check.py` names no truth, and a test pins it. Every final list the
  stage reads is installed into a fresh rung 2 engine first.

The first command is blocking and writes nothing:

    python3 -m selfcheck.score --dry-run          # SC-g1..SC-g4; must pass first
    PYTHONHASHSEED=0 python3 -m selfcheck.score   # SC-a to SC-g, the readings of SC-h

**A check that reads its own silence stops most of the harm, and the edit still
cannot be left alone on a base that is nearly right** (`SC-a` refuted, the bet).
It repaired as much as the edit without it and broke far less (`SC-d` holds). It
earned more than the tickets' own rows (`SC-e` holds), and its log chose better
than a coin that accepted edits as often (`SC-f` holds). A plan that patches a
base it trusts should give the patch such a log, and band where little is wrong.

**Refusing gives a repair no move it lacks** (`SC-b` refuted). The runs that
still ended below were mostly at a rule left out or given another queue, which
the edit has no move to undo.

**Where much is wrong, the check stands up to a reviewer who errs now and then**
(`SC-c` holds), and there a paid plan with such a reviewer has a free arm to
beat. Where little is wrong it earns more than the rows in the median policy
(`SC-g` holds), and still ends below its base more often than they do. A plan
that bands one of the two should report the other.

**A check set to break even does not promise that a run ends better.** Its
weight came from the channel's coverage, and sits where a change breaks as much
as it repairs on average. The row counted how often a run ended below its base,
which asks for more, and a stricter weight that no row banded met the line. A
plan that bands how often should set its check for that, on policies that have
not shown it.

**A rehearsal one run above its line is not a hold foreseen.** The bet had
barely held there, and §0 had drawn the policies again and said how often it
would fall. A plan that rehearses on draws of the same family should bet on the
margin the rehearsal leaves, and not on the side it fell.

**A log is blind at the start and where nothing arrives.** More stood broken
after the first quarter of the arrivals than at the end, and nearly all that
stayed broken lay at tickets that never come. A plan that trusts a log should
say in §0 what acts before the log has filled.

**A blind control matched by its share is not matched by its count.** The coin
accepted edits at the check's share of the notices, heard more notices because
its lists were right less often, and so edited more. A plan that sets a coin
beside a check should say in §0 which of the two it matches.

**Its stage was launched by the agent, at Sergi's word**, detached from the
agent's harness. The signature was committed alone, and the stage ran from that
commit.

**`PLAN_DRIFT.md` closed on 2026-12-28: at a reported error, the edit with no
model when the policy changes, and when the reviewer misreads a rule.** Ten
signed rows: nine adjudicated, five held and four refuted, and one reported.
Sergi signed §0 on 2026-12-27, before any figure it governs existed.
- **What it asked.** `PLAN_EDIT.md`'s edit defends every notice it heard, and
  `PLAN_SELFCHECK.md`'s every decision nobody reported. This plan ran both
  where those memories are wrong, on twenty new policies of
  `PLAN_SENSITIVITY.md`'s family, under `PLAN_CHANNEL.md`'s channel at coverage
  1/2, three draws a base.
  - **The policy changes.** At arrival 1,000 of 2,000 one of its rules is left
    out, narrowed, widened, given another queue or moved. The runs start from
    the old policy's list with six known damages, or from that list as it was.
  - **The reviewer misreads one rule** all through the run, beside a reviewer
    who errs at as many arrivals, scattered.
  - **Beside the two edits** stand the edit without a memory, both with
    memories that empty at the change or keep the last 500 arrivals, and the
    tickets' own rows.
  - **Every row reads the traffic**, as `PLAN_EDIT.md`'s did.
- **Where it is written up.** The record is `results_drift/FINDINGS_DRIFT.md`,
  and `STATUS.md` indexes its figures.
- **Everything in it is free** and reproduces from the committed records.
- **The gate.** Its one writer refuses while the plan carries a blank signature
  line. The gate reads `PLAN_DRIFT.md` and no other plan, and counts every such
  line.
- **What it calls.** `edit/`, `selfcheck/`, `model_edit/material.py`,
  `channel/`, `manual/`, `sensitivity/`, `erring/`, `rung2/` and `reuse/` are
  called by it and not edited. `drift/loop.py` names no truth, and a test pins
  it. Every final list the stage reads is installed into a fresh rung 2 engine
  first.

The first command is blocking and writes nothing:

    python3 -m drift.score --dry-run          # DR-g1..DR-g4; must pass first
    PYTHONHASHSEED=0 python3 -m drift.score   # DR-a to DR-i, the readings of DR-j

**When the policy changes under a damaged base, the edit goes on gaining**
(`DR-a` holds), **and its memory of notices is worth keeping** (`DR-b` holds).
Neither emptying that memory at the change nor a window over it pays its line
(`DR-c` refuted, thin, the bet, and `DR-d` refuted). What forgetting gains where
the policy changed, it loses elsewhere, where the old notices were still holding
edits back.

**A list that was right cannot be left to the edit alone when its policy
changes** (`DR-e` refuted). It learns nearly all of the change, and breaks what
nobody complains about, as where one thing is wrong.

**The check that made the edit safer is what holds it back when the policy
moves** (`DR-h` holds), **and a window is enough to free it** (`DR-i` holds).
The log takes the old policy's silence for evidence against the new one, and the
checked edit learns about half of the change. A plan that gives a repair a
memory should say in §0 how that memory ends. The free control for a plan whose
policy can move is the checked edit with a window, which no row banded.

**A misread rule costs less than as many scattered errors** (`DR-f` holds), and
the edit still leaves too many runs below their base (`DR-g` refuted). It learns
the mistake, and the check does not stop it, since several notices in one region
are what the check trusts. A plan that brings a reviewer who errs should say in
§0 how the errors fall.

**A median that falls between two halves is thin by build.** Half of the
policies gained from forgetting and half lost, and `DR-c` read the gap between
them. A plan that bands a median over few policies should say in §0 what a split
in halves means, or band how many gain.

**A row can be chosen on a rehearsal, if the plan says so.** `DR-i` was added
for what its arm had done on policies already spent. §0 and the scoreboard say
it. Its hold says that the reading carries to new draws of the same family, and
nothing more.

**Its stage was launched by the agent, at Sergi's word**, detached from the
agent's harness. The signature was committed alone, and the stage ran from that
commit. The machine was shared with another project's work, and the stage took
longer than §1 had measured.

**`PLAN_MODEL_DRIFT.md` closed on 2026-12-28: at a reported error, a model
writes the repair, when the policy changes and when the reviewer misreads a
rule.** Eight signed rows: seven adjudicated, five held and two refuted, and one
reported. Sergi signed §0 on 2026-12-28, before any figure it governs existed.
- **What it asked.** `PLAN_MODEL_EDIT.md`'s model had repaired lists under a
  policy that stood still and a reviewer who never erred. This plan asked the
  same model, with reasoning on and no manual, for the repairs in the two cases
  `PLAN_DRIFT.md` had run without one. It was asked at every tenth notice, on
  twenty new policies of `PLAN_SENSITIVITY.md`'s family, under queue names that
  say nothing and `PLAN_CHANNEL.md`'s channel at coverage 1/2. One run a policy.
  - **`right`** starts from the policy's own list, and at arrival 1,000 of 2,000
    one of its rules changes. **`damaged`** starts from that list with six known
    damages, under the same change. **`misread`** starts from the damaged list,
    and the reviewer misreads one rule all through the run.
  - **`logged`** keeps the last 500 arrivals' notices and silent decisions, is
    shown how many of those each rule made, and has a change refused that would
    turn too many of them. **`plain`** keeps the notices alone.
  - **One text serves every case.** It says that the list may have been
    miscopied, that the policy may have changed and that the reviewer may misread
    a rule, and never which.
  - **Beside them** stand `PLAN_DRIFT.md`'s free arms, the checked edit with a
    window and the one without among them.
  - **Every row reads the traffic**, as `PLAN_EDIT.md`'s did.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is
  `results_model_drift/FINDINGS_MODEL_DRIFT.md`, and `STATUS.md` indexes its
  figures.
- **What spent.** Stage C is free and reproduces from the committed records.
  Stage B spent: its records are guarded, and a re-run neither overwrites them
  nor gives the same answers back, so a paid session does not start without
  Sergi asking for it.
- **The gate.** Both writers in `model_drift/` refuse while the plan carries a
  blank signature line. The gate reads `PLAN_MODEL_DRIFT.md` and no other plan,
  and counts every such line.
- **What it calls.** `edit/`, `drift/`, `selfcheck/`, `model_edit/`, `nested/`,
  `escalations/`, `corrections/`, `reasoned_loop/` and `reuse/` are called by it,
  with their callees, and not edited. Its asker is `corrections/ask.py`'s
  at-once asker, unchanged, with `placement/`'s pin.
- **It hands the model the reviewer's queue by `PLAN_CORRECTIONS.md`'s one
  route**, and no manual. Its three modules on the model's path are watched as
  the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m model_drift.run --dry-run                                   # MD-g1..MD-g4; must pass first
    PYTHONHASHSEED=0 python3 -m model_drift.score                          # Stage C, free, from the sessions
    PYTHONHASHSEED=0 python3 -m model_drift.readings                       # POST-RUN: why it unlearns, what the last ask is worth, whether it doubts the reviewer
    PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --smoke           # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m model_drift.run --session right   # then misread and damaged, never side by side

**Where the policy moves, a model with a log beats the best free repair the tree
has** (`MD-a` and `MD-b` hold), **and it could be left to run** (`MD-d` and
`MD-e` hold, `MD-e` the bet). Under a reviewer who misreads it beats it too,
thinly (`MD-c` holds, thin). That is a model told every way its list can differ,
on lists a program made. A plan that carries the claim further should start from
a list a loop has grown.

**Whether the model needs its log is not settled** (`MD-f` and `MD-g` refuted,
both thin, each one short of its line). A refutation by one is not evidence that
a part does nothing. A plan that asks what a part adds should size its row for
that smaller difference, and not for the whole arm's.

**A net can carry whoever stands on it.** Behind the log's check, programs that
repair poorly met the lines the model was asked to meet. §0 had tried them, and
banded an arm without the net. A plan that gives a model a check should try a
poor repairer behind the same check before it reads a win as the model's.

**The log slows the right change and guards the rest.** Without it the model
learnt the change at its first ask and broke more elsewhere. With it, the old
policy's silence refused changes that were right. A plan that keeps such a log
should say in §0 what lets the right change in.

**A memory that ends forgets why a repair was made.** Without the log, one run
undid its whole repair at a later ask, for a single ticket. A plan with a window
should say in §0 what holds a repair once its notices have left.

**Told that the reviewer may misread a rule, the model learnt the misreading all
the same.** A sentence in the prompt is no defence. A plan that wants one should
give the model something to check the reviewer against.

**The loop's last ask comes after the last arrival, and the rows read the list
it leaves.** A plan should say in §0 whether such an ask counts, and report the
list before it.

**Count what is within reach before a line is signed.** On one policy no arm that
obeys the reviewer could end above its list, and `MD-e` lost that one alone. The
count was in §1, and Sergi set the line with it in view.

**Read POST-RUN, the model unlearns a repair once its notices have left the
window.** Most of what it lost went to changes that turned the ticket of a
forgotten notice, and most of those were written for a single new ticket. A
memory of those notices would have paid without the log, and cost with it, where
the harmful changes had already been refused. A plan that lengthens a memory
should say in §0 what else guards the list.

**And one of the wins rests on the ask made after the last arrival.** Read on the
list before it, `MD-a`'s count falls below its line, and `MD-b`'s does not. The
free edits act at every notice, so nothing waits for them when the arrivals stop,
and tickets wait for the model. The row stands as signed. A plan that sets an arm
that waits beside one that does not should say in §0 which list its rows read,
and report the other.

**And where the model doubts a notice, it doubts what the notice says of the
list.** It hardly ever doubted the queue, and where the ticket it doubted can be
told, the queue was right. It said that the policy had changed about as readily
where nothing had. **A clause can hold on the development set on one run's
weight**: the one the drafter trusted least had, the expectation said so, and it
failed.

**Its sessions were launched by the agent, at Sergi's word.** A supervisor ran
them one at a time, four runs at a time inside each, committed each record alone
through the hook, and pushed nothing. No session met a refusal for the rate or an
outage. Stage C ran detached from the agent's harness.

**`PLAN_GROWN.md` closed on 2026-12-29: at a reported error, a model repairs a
list a loop has grown.** Five signed rows: four adjudicated, two held and two
refuted, and one reported. Sergi signed §0 on 2026-12-29, before any figure it
governs existed.
- **What it asked.** `PLAN_MODEL_EDIT.md` and `PLAN_MODEL_DRIFT.md` had a model
  repair lists a program had damaged. This plan gave the same model, with
  reasoning on and no manual, lists that this project's loops had grown. It was
  asked at every tenth notice, under `PLAN_CHANNEL.md`'s channel at coverage 1/2.
  Two runs a list, under the draws its loop had not grown under.
  - **`grown`** is the last bases of twelve paid runs: `PLAN_CORRECTIONS.md`'s
    arm L, `PLAN_RANKED.md`'s arms L and K, and `PLAN_REASONED_LOOP.md`'s impasse
    arm. Each is put in an order that keeps every decision its base made.
  - **`copies`** is, for each, the hidden policy with six damages, drawn until it
    was as wrong as its list by traffic.
  - **`model`** is `PLAN_MODEL_DRIFT.md`'s `logged`, with one move more: a change
    may take the place of several rules. One text serves both groups, and says of
    neither which it is.
  - **Beside it** stand `PLAN_DRIFT.md`'s free arms, the two checked edits among
    them.
  - **Every row reads the traffic**, on the list as the last arrival leaves it,
    before the ask made after it.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is `results_grown/FINDINGS_GROWN.md`,
  and `STATUS.md` indexes its figures.
- **What spent.** Stage C is free and reproduces from the committed records.
  Stage B spent: its records are guarded, and a re-run neither overwrites them
  nor gives the same answers back, so a paid session does not start without
  Sergi asking for it.
- **The gate.** Both writers in `grown/` refuse while the plan carries a blank
  signature line. The gate reads `PLAN_GROWN.md` and no other plan, and counts
  every such line.
- **What it calls.** `edit/`, `drift/`, `selfcheck/`, `model_edit/`,
  `model_drift/`, `nested/`, `escalations/`, `corrections/`, `reasoned_loop/`,
  `authorship/` and `reuse/` are called by it, with their callees, and not
  edited. Its asker is `corrections/ask.py`'s at-once asker, unchanged, with
  `placement/`'s pin.
- **It hands the model the reviewer's queue by `PLAN_CORRECTIONS.md`'s one
  route**, and no manual. Its three modules on the model's path are watched as
  the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m grown.run --dry-run                                   # GL-g1..GL-g4; must pass first
    PYTHONHASHSEED=0 python3 -m grown.score                          # Stage C, free, from the sessions
    PYTHONHASHSEED=0 .venv/bin/python -m grown.run --smoke           # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m grown.run --session copies  # then grown, never side by side

**What a model added on lists a program damaged did not carry to lists a loop has
grown** (`GL-a` refuted, the bet, and `GL-b` holds). On damaged copies as wrong as
those lists it beat both free edits, as in the closed plans. On the grown lists it
came out level with them. A plan that pays a model to repair a loop's list should
beat the free edit that never forgets, on such lists.

**A grown list is the harder kind at the same share wrong** (`GL-c` holds), for
the free edits as for the model. Its faults are many and small, each spread over
several rules, and ten notices show more of them, mostly once. A repair measured
on damaged copies of a policy says little of a repair of a loop's base.

**A line on the result needs the free arm on the same line.** `GL-d` asked how
good the model's lists end and was refuted. The free edit that never forgets
would have met it. A plan that bands a level should say in §0 what the free arm
does there.

**Lists from one project are not independent.** Half of the model's wins on the
grown lists were one loop's, whose lists are short and were written with the
policy in the prompt. §0 had counted what the lists share, and asked for the rows
without each loop. A plan that reads a tree's own bases should do both.

**Say which list the rows read, and keep the other.** The rows read each list
before the ask no arrival follows. After it `GL-d` would have held, thin, and
`GL-a` would not. The record can say so because that ask was made and kept.

**A move added for the model went almost unused.** Programs in its place needed
to put one rule in the place of several, and the model hardly ever did, with the
text explaining it. A stand-in says what a move is worth, never whether a model
will make it.

**It repaired the traffic more than the list.** Its changes to a grown list were
many and small, and left it longer. A plan that wants a shorter list, or one
nearer to the policy, should band that.

**Its sessions were launched by the agent, at Sergi's word.** The agent ran the
smoke run, and a supervisor ran the two sessions one at a time, four runs at a
time inside each. It committed each record alone through the hook, and pushed
nothing. No session met a refusal for the rate or an outage. Stage C ran detached
from the agent's harness.

**`PLAN_REWRITE.md` closed on 2026-12-30: a list a loop has grown, repaired or
written again.** Six signed rows: five adjudicated, three held and two refuted,
and one reported. Sergi signed §0 on 2026-12-30, before any figure it governs
existed.
- **What it asked.** `PLAN_GROWN.md` had left two ways out for a grown list, and
  had set neither beside the other. This plan did, on that plan's twelve lists,
  two runs a list under `PLAN_CHANNEL.md`'s channel at coverage 1/2 and the same
  draws. Every list ends deciding each noticed ticket as it was told.
  - **`checked`** repairs the list at every notice with `PLAN_DRIFT.md`'s checked
    edit, which never forgets. Those are `PLAN_GROWN.md`'s runs, played again.
  - **`again`** leaves the list untouched. At the end the loops' own model, with
    reasoning on and no manual, writes a whole new list from it, from what each
    rule decided in silence and from every notice.
  - **`after`** asks the same from the list `checked` leaves.
  - **`tree`** is `PLAN_STUDENTS.md`'s decision tree, fitted to what `checked`'s
    last list decides at the arrivals. It hears nothing that `checked` did not.
  - **Three answers a run**, asked in three passes. The run's own log picks one,
    and reads no truth.
  - **The rows read the traffic**, as `PLAN_EDIT.md`'s did, and one of them the
    two rarest queues' share of it.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06,
    with no bridge.
- **Where it is written up.** The record is `results_rewrite/FINDINGS_REWRITE.md`,
  and `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free and reproduce from the committed
  records. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not
  start without Sergi asking for it.
- **The gate.** Every writer in `rewrite/` refuses while the plan carries a blank
  signature line. The gate reads `PLAN_REWRITE.md` and no other plan, and counts
  every such line.
- **What it calls.** `edit/`, `drift/`, `model_edit/`, `model_drift/`, `grown/`,
  `students/`, `corrections/`, `first_match/`, `nested/`, `escalations/`,
  `manual/`, `reasoned_loop/`, `authorship/`, `reuse/` and `rung2/` are called by
  it, with their callees, and not edited. Its asker is `corrections/ask.py`'s
  at-once asker, subclassed with this plan's budget alone.
- **It hands the model the reviewer's queues by `PLAN_CORRECTIONS.md`'s one
  route**, and no manual. Its three modules on the model's path are watched as
  the authority channel in `tests/test_oracle_separation.py`.

The first command is blocking and writes nothing:

    python3 -m rewrite.ask --dry-run                                   # RW-g1..RW-g4; must pass first
    PYTHONHASHSEED=0 python3 -m rewrite.sample                         # Stage A, free
    PYTHONHASHSEED=0 python3 -m rewrite.score                          # Stage C, free, from the passes
    PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session smoke   # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m rewrite.ask --session pass1   # then pass2 and pass3, never side by side

**A grown list is better repaired than written again by this model** (`RW-a`
holds), **and handed the repaired list the model gives back a worse one** (`RW-c`
refuted). It wrote short lists, most of them new, and lost much of what the list
had right where nobody had complained. A plan that asks a model for a whole list
should set beside it the list the model was handed.

**Once repaired, a free program can write the list again** (`RW-b` and `RW-d`
hold, `RW-d` the bet). A decision tree fitted to the repaired list's own decisions
came out a little above it, and well above the model's. The gain is small. A plan
that bands how many lists gain should say in §0 how much gain is worth a list
nobody has read.

**That step is not safe for the rarest queues, though its row was refuted**
(`RW-e` refuted). The tree recalled less of them on most lists, and not on as many
as the line asked. A refuted *nearly always* is not a *no*. A plan that takes the
step should bring a guard for those queues, and band it.

**The surface decides who wins.** The tree learns from tickets drawn as the
traffic draws them, and over the space it ended below the repair and both of the
model's lists. A plan whose learner is fitted to the arrivals should report the
space beside its rows.

**A paid arm needs a free one that reads the same material.** `again` was read
against a repair, and nothing free that read what it read had a row. The readings
held one, a tree over the untouched list and its notices, and it beat the model.
Band the free writer beside the paid one.

**A rehearsal shows which rows to write, not how they end.** Two rows were chosen
for what the tree had done on bases kept out of the plan. §0, the scoreboard and
the FINDINGS say so. One held and the other did not. A plan that writes a row on a
rehearsal should say so beside it, as `PLAN_DRIFT.md` did.

**Its sessions were launched by the agent, at Sergi's word.** The agent ran the
smoke run, and a supervisor ran the three passes one at a time, six asks at a time
inside each. It committed each record alone through the hook, and pushed nothing.
No session met a refusal for the rate or an outage. Stage C ran detached from the
agent's harness.

**`PLAN_REAL_LISTS.md` closed on 2026-12-30: rule lists that people keep, read for
how their rules meet.** Nine signed rows: eight adjudicated, three held and five
refuted, and one reported. Sergi signed §0 on 2026-12-30, before any statistic of a
row had been read on a held-out list.
- **What it asked.** `ARBITRATION_REPORT.md` §9.1 had left open how often real
  policies have the shape that defeats specificity. This plan counted it with no
  model and no call, on lists where one match decides.
  - **Ownership files** are the `CODEOWNERS` of well-known repositories, one an
    organisation. The last pattern that matches decides, and the repository's files
    are its arrivals.
  - **Firewalls** are filter tables that somebody published, one a source. The first
    rule that matches decides. They are read on their rules alone.
  - **The rows** read how many disagreeing pairs cross, whether counting conditions
    keeps their order, what it decides on the files, whether one order of the
    actions settles a list, and whether exceptions stand above their defaults.
- **Where it is written up.** The record is
  `results_real_lists/FINDINGS_REAL_LISTS.md`, and `STATUS.md` indexes its figures.
- **Everything in it is free** and reproduces from the committed records.
- **The lists' texts are not in the repository.** They are other people's, and an
  ownership file names people. What is committed is each list as numbers, with the
  commit and the digests that fix it. The texts stay in a git-ignored folder on
  Sergi's machine. **Never commit or print a list's text or an owner's name.**
- **The gate.** Its one writer refuses while the plan carries a blank signature line.
  The gate reads `PLAN_REAL_LISTS.md` and no other plan, and counts every such line.
- **What it calls.** `harness/`, `rung2/`, `sensitivity/`, `erring/`, `grown/` and
  `reuse/` are called by it and not edited. It reads the hidden policy only to count
  its pairs. **Its readers are not touched**: an error found in them is an erratum,
  with both readings given.

The first command is blocking and writes nothing:

    python3 -m real_lists.score --dry-run          # RE-g1..RE-g4; must pass first
    PYTHONHASHSEED=0 python3 -m real_lists.score   # RE-a to RE-h, the readings of RE-i

**The hidden policy's shape is not peculiar to it** (`RE-a` refuted, `RE-b` holds).
Many real lists cross as much, in both families. **No one order of the actions
settles most of them** (`RE-f` and `RE-g` refuted), so an engine that ranks its
queues meets on them what it met on the hidden policy.

**A shape in the rules is not a cost on the arrivals** (`RE-e` refuted, the bet,
though most lists met its line). Many lists hold a pair that counting conditions
gets wrong and still decide nearly all their files right. A plan that takes its
policy from a real domain should read what the arrivals meet before what the rules
allow.

**A real list has rules that never act, and an engine obeys them.** Part of what
refuted the bet was buried rules with more conditions than the rule above them. A
plan that hands a real list to an engine should say in §0 whether such rules go in.

**A development set picked by hand misleads.** The firewalls spent on drafting were
picked, and the row on them came out furthest from what they had shown. Draw the
development set as the held-out one is drawn.

**One laboratory carries a row** (`RE-c` holds). Without its firewalls the row would
have been refuted, by one list. A plan whose sample has a cluster should band the
row without it, or say in §0 what the cluster does to the verdict.

**Two versions that share no code find what one cannot.** One found a wrong cell in
the plan before the signature, and a pattern that matches nothing after it. The stage
had read twice only the shorter lists, and the slip was in a long one. Read twice the
lists that carry the material.

**A figure that differs from the plan's is explained before it is changed.** The
drafter first moved the expected constant to what the code gave. An expected value
moved to match checks nothing.

**Its stage was launched by the agent, at Sergi's word**, detached from the agent's
harness. The signature was committed alone, and the stage ran from that commit.

**`PLAN_REAL_DRIFT.md` closed on 2026-12-30: ownership lists whose policy moved for a
year, and what follows them at no cost.** Nine signed rows: eight adjudicated, four held
and four refuted, and one reported. Sergi signed §0 on 2026-12-30, before any arm but the
untouched list had run on a held-out list.
- **What it asked.** The edits with no model had met policies a program drew and damaged.
  This plan took `PLAN_REAL_LISTS.md`'s ownership files as they stood a year before, and
  played every change to their repositories, one file of each. At half of the arrivals
  the list gets wrong, the right owner is named: whoever the list of that day gives.
  - **The free arms** are the ticket's file, its folder, `PLAN_EDIT.md`'s edit carried to
    paths, the same with `PLAN_DRIFT.md`'s log and window, and a folder that climbs as far
    as its own silence lets it.
  - **`reference`** is told the whole region of the line in force. It stands for a
    proposer that never errs, and is no ceiling.
  - **The rows** read the arrivals: whether an arm can be left alone on the lists that
    moved and on those that hardly did, what it is worth over the plain folder, and what
    the reference still adds.
- **Where it is written up.** The record is `results_real_drift/FINDINGS_REAL_DRIFT.md`,
  and `STATUS.md` indexes its figures.
- **Everything in it is free.** The rows reproduce from the committed runs. The dry run
  and the stage need the histories, which are not in the repository:
  `python3 -m real_drift.fetch` takes them again by their commits. **Never commit or print
  a list's text, a path of its repository or an owner's name.**
- **The gate.** Both its writers refuse while the plan carries a blank signature line. The
  gate reads `PLAN_REAL_DRIFT.md` and no other plan, counts every such line, and takes one
  without a name or a date for blank.
- **What it calls.** `real_lists/`, `grown/`, `erring/`, `reuse/` and `harness/` are called
  by it and not edited. **Its arms are not touched**: an error found in them is an erratum, with both
  readings given.

The first command is blocking and writes nothing:

    python3 -m real_drift.score --dry-run          # OW-g1..OW-g4; must pass first
    PYTHONHASHSEED=0 python3 -m real_drift.score   # OW-a to OW-h, the readings of OW-i
    PYTHONHASHSEED=0 python3 -m real_drift.early   # POST-RUN: whether the lists with room can be told in their first quarter

**An edit that weighs its notices against its own silence does no harm on lists that
people changed** (`OW-a` and `OW-b` hold), as on the drawn ones. **It learns less than the
rule anybody would write** (`OW-c` refuted), the file's own folder, which can do harm. A
plan that takes the tree's repairs to a new domain should set that domain's own plain rule
beside them, and not only the arm that won in the last one.

**On the typical list a perfect proposer adds little to a free rule** (`OW-g` refuted, the
bet). A paid loop on an ownership list should choose its lists by how much they move, say
in §0 how it knows that beforehand, and clear the two folder rules, the plain one and the
one that climbs.

**A bet won on a median can hide the lists where it is lost.** The spread was wide, and a
good part of the lists had more room than the line. A plan that bands a median over lists
should report how many stand on each side of its line, and say in §0 which of the two
decides anything.

**Who counts as an owner decided a row.** The plan took nobody for an owner. Read only
where somebody owns the file, the bet would have been lost, by next to nothing. §2 had
named the choice, and `OW-i` read it both ways. A plan whose rows lean on such a choice
should do both.

**A rehearsal read whole tells the side of a row better than its size.** The drafter
called the eight verdicts, and two rows still fell outside what the matched draws allowed.
The development repositories had been picked by hand, for the second time. The scoreboard
marks the thread as set on a development set.

**Run a new plan's gate over its own draft.** `reuse/plan.py` tells a blank signature line
by its underscores, and this draft's line had none: the shared gate would have read it as
signed. A test that hands the gate the unsigned line catches it.

**A clone cut by date is cut short.** `git` stops at the first merge that brings in an
older commit. Ask for years more than the plan needs, cut the year out afterwards, and
check where each history begins.

**What a second reading leaves out for its size should be read before the FINDINGS.** The
stage left one long list out. It was played after the verdicts, and nothing parted.

**Read POST-RUN, a plan can choose its lists by what their first quarter heard.** About
half of the lists where a proposer would have something to add are told by then, and most
of those told do have it. The rest had not begun to move, and no signal of that quarter
could say so. **And room over one free arm can be that arm's own harm.** On part of those
lists the untouched list or another free arm already had what the reference added. A plan
that pays a model should set its bar at every free arm, and not at the one that won the
median. The lists read here are spent for such a plan.

**Its stage was launched by the agent, at Sergi's word**, detached from the agent's
harness. The signature was committed alone, and the stage ran from that commit.

**`PLAN_REAL_MODEL.md` closed on 2026-12-31: ownership lists that are moving, and what a
model adds to the free rules.** Seven signed rows: six adjudicated, one held and five refuted,
and one reported. Sergi signed §0 on 2026-12-31, before any figure it governs existed, and
§8's amendment the same day, before anyone had read an outcome.
- **What it asked.** `PLAN_REAL_DRIFT.md` had left room above its free rules on the ownership
  lists that move most, and its POST-RUN reading had said which those are after a quarter of
  their arrivals. This plan took other repositories, kept the lists that reading flags, and put
  a model in the free rule's place from their second quarter on. At every notice
  `deepseek/deepseek-v4-flash`, with reasoning on, is shown the file, its new owner and what
  surrounds it, and says which other files go to that owner.
  - **`line` is the program in the model's place.** It hands over the whole line that had just
    failed. Both pass one check, which reads what the arm had decided in silence.
  - **The rows** read the arrivals after the first quarter: the model beside every free arm,
    beside `line`, beside the rule it replaced and beside a reference that never errs, its first
    answers beside `line`'s, and whether the flag carries.
  - **The pin is DeepInfra's fp8 endpoint**, by the rule agreed on 2026-11-06, with no bridge.
- **Where it is written up.** The record is `results_real_model/FINDINGS_REAL_MODEL.md`, and
  `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free. Stage B spent: its records are guarded, and a re-run
  neither overwrites them nor gives the same answers back, so a paid session does not start
  without Sergi asking for it.
- **What is not in the repository.** The histories and the model's answers quote other people's
  paths and stay in git-ignored folders on Sergi's machine. `python3 -m real_model.sample
  --fetch` takes the histories again by their commits. The stage plays the runs again from the
  kept answers, so it runs only where they are. **Never commit or print a list's text, a path of
  its repository, an answer or an owner's name.**
- **The gate.** Every writer in `real_model/` refuses while the plan carries a blank signature
  line. The gate reads `PLAN_REAL_MODEL.md` and no other plan, counts every such line, and
  requires both signatures.
- **What it calls.** `real_drift/`, `real_lists/`, `corrections/`, `reasoned_loop/`,
  `first_match/`, `authorship/`, `placement/`, `model_edit/`, `model_drift/`, `grown/`,
  `erring/`, `reuse/` and `rung2/` are called by it, with their callees, and not edited.

The first command is blocking and writes nothing:

    python3 -m real_model.run --dry-run                            # OM-g1..OM-g4; must pass first
    PYTHONHASHSEED=0 python3 -m real_model.sample                  # Stage A, free
    PYTHONHASHSEED=0 python3 -m real_model.score                   # Stage C, free, from the session
    PYTHONHASHSEED=0 python3 -m real_model.believe                 # POST-RUN: which of the two to believe at a notice, the model or the program
    PYTHONHASHSEED=0 .venv/bin/python -m real_model.run --smoke    # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m real_model.run --session  # then the session

**On lists that are moving, a model that reads what changed hands is worth no more than a
program that reads nothing** (`OM-b` refuted, the bet). It is seldom above every free arm
(`OM-a` refuted), and it cannot take over from the free rule without doing harm (`OM-d`
refuted). A plan that pays a model to repair a list should first look for the free move that
would stand in its place, at the same notices and behind the same check. This one turned up in
the rehearsal, and set the bar.

**It names too few files, and seldom sees that a whole line changed hands** (`OM-e` refuted).
Its text warned of what a wide answer takes away, and the check was built for wide answers. It
refused almost nothing. A plan that guards one side should say in §0 what the other side costs.

**Put a program that never errs behind the same protocol.** Here it met the lines the model
missed, so the refutations are the answers' and not the protocol's.

**The flag carries** (`OM-f` holds). A list's first quarter says whether there is something to
earn, on repositories the reading had never met. That row repeats a POST-RUN clause, and the
scoreboard says so.

**Read the account's credit before a paid run, and not only the key.** The key was valid, and
the account ran out in the middle of the session. OpenRouter's `/api/v1/credits` says what is
left. Some calls were kept as the model's failures before the session stopped, and an amendment
signed before any outcome was read sent those runs back to the first of them. A plan should say
in §0 that a call refused for lack of credit is an outage, as this one now does.

**A smoke run of two lists priced the session at more than twice its cost.** On one of them the
check refused nearly every first answer, and in the session it refused almost none. Say how few
lists an estimate rests on.

**A stage that replays answers kept outside git runs on one machine.** This one publishes which
arrivals each arm decided right, so that the rows can be counted anywhere. A plan whose answers
cannot be published should say in §0 what of its record can still be checked without them.

**Read POST-RUN, nothing free that was read tells well the model's right answers from the
program's.** Whether the program can answer at all had seemed to, on the lists the clauses were
written on, and hardly did on the others: one list had carried it. **And the model is almost
never alone in being right.** Where the program is silent a free folder is right more often, so
asking the model only there is not worth a plan. **Being exact is not being worth more**: that
folder is right at more notices than the program, and played whole it earns less. A plan that
reads answers one at a time should say in §0 that they do not stand for the arm. **And read a
signal without each of its lists before writing a clause on it.**

**Its runs were launched by the agent, at Sergi's word.** A supervisor ran the session, eight
runs at a time, resumed it once the account had credit again, committed its record alone through
the hook, and pushed nothing. Stage C ran detached from the agent's harness.

**`PLAN_REAL_BIRTHS.md` closed on 2026-12-31: ownership lists that start from nothing, and what
a free program writes.** Nine signed rows: eight adjudicated, seven held and one refuted, and one
reported. §0 was signed on 2026-12-31, before any figure it governs existed. **Claude wrote that
signature at Sergi's word**, because Sergi could not that day, and the line says so. It was an
exception for that plan alone, and no precedent: hard rule 2 below stands for every other plan.
- **What it asked.** The tree's free programs had always been given a list. This plan took other
  repositories and played the first year after each wrote its `CODEOWNERS`, one file of each
  change. Every program starts with no list, and is told the right owner at half of the arrivals
  it gets wrong.
  - **`line`** is `PLAN_REAL_MODEL.md`'s program: it hands over the whole of the rule that had just
    failed. The rows read it.
  - **Beside it** stand the plainest rules, the tree's edits, one that writes the whole list again
    at each notice, the list as it was born, left alone and repaired, and a reference that never
    errs.
  - **The rows** read the arrivals: whether `line` can be left to start from nothing, what it is
    worth over the file's own folder, what a first list is worth at the start and at the end, and
    what the reference still adds.
- **Where it is written up.** The record is `results_real_births/FINDINGS_REAL_BIRTHS.md`, and
  `STATUS.md` indexes its figures.
- **Everything in it is free.** The rows reproduce from the committed runs. The dry run and the
  stage need the histories, which are not in the repository: `python3 -m real_births.fetch` takes
  them again by their commits. **Never commit or print a list's text, a path of its repository or
  an owner's name.**
- **The reserve is not to be fetched or read.** The repositories whose list was born since
  2025-12-30 were counted and kept for a paid plan. Reading one spends it.
- **The gate.** Both its writers refuse while the plan carries a blank signature line. The gate
  reads `PLAN_REAL_BIRTHS.md` and no other plan, counts every such line, and takes one without a
  name or a date for blank.
- **What it calls.** `real_drift/`, `real_model/`, `grown/`, `erring/` and `harness/` are called by
  it, with their callees, and not edited. **Its programs are not touched**: an error found in
  them is an erratum, with both readings given.

The first command is blocking and writes nothing:

    python3 -m real_births.score --dry-run          # BI-g1..BI-g3; must pass first
    PYTHONHASHSEED=0 python3 -m real_births.score   # BI-a to BI-h, the readings of BI-i
    PYTHONHASHSEED=0 python3 -m real_births.early   # POST-RUN: whether the lists with room can be told early

**A program that costs nothing can start such a list from nothing** (`BI-a` holds), **and it is the
free control of any loop there, from the first arrival on** (`BI-b` and `BI-c` hold). A plan that
asks whether a program is better than nothing should set the plainest one beside it. Here writing
down one file at a time met the line too.

**What people wrote on the first day buys time, and on the typical list not a better policy**
(`BI-e` and `BI-f` hold). Where that first list was long, it was still worth something at the end
of the year. A plan that bands a median over lists should report the lists where it does not speak.

**There is room above the free program** (`BI-g` and `BI-h` hold, and `BI-g`'s refutation was the
bet). That is room over one program. Over the best free one of each list the typical list falls
short of the line. A paid plan there should set its bar at every free program, and say in §0 how it
chooses its lists.

**The narrowest range of a rehearsal is the one to trust least.** §0 drew the rehearsal again in
three ways. The one matched to the new lists on one count gave narrow ranges, and most of them
missed. The one that let the rehearsal itself vary missed none, and §0 had said to read it. By that
one the bet was close to a coin: a plan should state its bet's odds by the range it says to read.

**To write the whole list again at each notice adds nothing** (`BI-d` refuted), and gives a much
shorter list. A refutation of what a program adds should say what else it changes.

**Read POST-RUN, a young list's first notices say a little of whether a proposer would have
something to add, and not enough to leave it on their word.** Being told twice of the same owner
points at such lists more often than lot would. Many of those it leaves have room too, and theirs had
mostly not begun. Where it points wrong, another free program mostly has the room already. A paid
plan there can flag its lists after the first arrivals to save calls, and should say in §0 how many
of them it expects to have nothing for it. **And a line should ask for more than the base rate.** The
bet held at a line that lists picked by lot would have met often enough. **And read a signal as a
deployment would hear it**: this one held its line by the median of three draws, and by none of them
alone.

**Its stage was launched by the agent, at Sergi's word**, detached from the agent's harness. The
signature was committed alone, and the stage ran from that commit. The second playing took nearly
all of its hour and a half: a plan should time the slow version of its programs before it says how
long the stage takes.

**`PLAN_REAL_CAPABLE.md` closed on 2027-01-01: the same notices, asked of a more capable model.** Six
signed rows: five adjudicated, one held and four refuted, and one reported. Sergi signed §0 on
2027-01-01, before any figure it governs existed.
- **What it asked.** `PLAN_REAL_MODEL.md`'s answers had not been good enough, and they were one cheap
  model's. This plan took a sample of that session's questions and sent each again, byte for byte, to
  `claude-sonnet-5-5` and, in the same minutes, to `deepseek/deepseek-v4-flash`. It played no list.
  - **The sample** holds only files that changed hands after the day to which the new model had been
    trained, at most ten a list.
  - **The rows** read how often an answer moves exactly the files the list in force would: beside what
    an arm needs to earn something, beside the first model, beside a pair of free rules, and where no
    free rule is right. One more reads whether the first model had moved.
  - **Two services.** The new model is asked of Anthropic's own API, with adaptive thinking at high
    effort. The first is pinned to DeepInfra's fp8 endpoint through OpenRouter, with no fallbacks.
- **Where it is written up.** The record is `results_real_capable/FINDINGS_REAL_CAPABLE.md`, and
  `STATUS.md` indexes its figures.
- **What spent.** Stages A and C are free. Stage B spent: its records are guarded, and a re-run neither
  overwrites them nor gives the same answers back, so a paid session does not start without Sergi
  asking for it.
- **What is not in the repository.** The questions and the answers quote other people's paths. They
  are rebuilt from, and kept in, git-ignored folders on Sergi's machine, so every command below runs
  only there. **Never commit or print a list's text, a path of its repository, an answer or an
  owner's name.**
- **The gate.** Every writer in `real_capable/` refuses while the plan carries a blank signature line.
  The gate reads `PLAN_REAL_CAPABLE.md` and no other plan, counts every such line, and takes one
  without a name or a date for blank.
- **What it calls.** `real_model/`, `real_drift/`, `corrections/`, `reasoned_loop/`, `first_match/`,
  `authorship/`, `model_edit/`, `grown/`, `erring/`, `reuse/` and `rung2/` are called by it, with their
  callees, and not edited.

The first command is blocking and writes nothing:

    python3 -m real_capable.ask --dry-run                            # CM-g1..CM-g4; must pass first
    PYTHONHASHSEED=0 python3 -m real_capable.sample                  # Stage A, free
    PYTHONHASHSEED=0 python3 -m real_capable.score                   # Stage C, free, from the session
    PYTHONHASHSEED=0 python3 -m real_capable.message                 # POST-RUN: whether the message holds the answer
    PYTHONHASHSEED=0 python3 -m real_capable.asking                  # POST-RUN: what a question more to the reviewer is worth
    PYTHONHASHSEED=0 python3 -m real_capable.unsure                  # POST-RUN: what is left of it where the reviewer does not know, or errs
    PYTHONHASHSEED=0 python3 -m real_capable.wording                 # POST-RUN: how the question to the reviewer is put
    PYTHONHASHSEED=0 python3 -m real_capable.reach                   # POST-RUN: what it is worth to ask how far it reaches
    PYTHONHASHSEED=0 .venv/bin/python -m real_capable.ask --smoke    # Stage B: spends — only if asked
    PYTHONHASHSEED=0 .venv/bin/python -m real_capable.ask --session  # then the session

**A more capable model, asked the same question in the same words, is right no more often than the
first** (`CM-b` refuted), and far less often than an arm needs (`CM-a` refuted, the bet). A pair of free
rules is right more often than either (`CM-c` refuted). So `PLAN_REAL_BIRTHS.md`'s reserve is not spent
on a model asked in this way. A plan that would pay a better model for this question should first change
what it is shown or what it is asked.

**Whether an answer is right is mostly the notice's doing.** The two models are right at the same
notices as much as the first model agrees with itself. A plan that sets two models side by side should
ask one of them twice, or that agreement has nothing to be read against.

**Put a filter before what does not come back.** One question, asked alone at a sample of closed
notices, cost little and kept the last unread lists unread. It is a filter and not a verdict: being
exact is not being worth more, and no list was played.

**Ask the new model only what it cannot have read.** Public repositories are in a model's training. The
plan took its maker's word for where that ends, drew only later files, and read apart those that
changed hands after the model came out.

**A new model's price is its own tokens'.** The plan priced it at the first model's length and was far too
high. The smoke run came closer, and too low. Say how few asks an estimate rests on.

**An account that gives no price back gives tokens.** Anthropic's answers carry none. The record works
its cost out at the listed prices and says so. A plan that asks a second service should say in §0 how
its bill is read.

**Read POST-RUN, the message nearly always shows the line people wrote, and does not say which of the
things it shows is the one.** Often the new list has also taken back a part of that line, and no notice
had said so. What had happened seldom parts the right answer from the others, and a program taught to
choose on other lists did no better than the widest folder that had one owner. So nothing there asks
for a more capable model under that message. A plan that pays for an answer should count first at how many
questions the answer is there, and whether anything in them picks it out. **And leaving out one list of
a development set is not reading another**: every clause had held so, and most failed on the lists
nobody had read.

**Read POST-RUN, whoever named the file can settle much of what the message does not.** Asked whose
another file is, two or three times a notice, a program that has learned from no list beats the free
rules on most of the lists, and comes close to one that never errs. One question is not enough, and a
file drawn at random says little. What stops it is a reply that is true for another reason. That is a
reviewer who always knows and never errs. **And a question is effort**: one a notice was worth less than
hearing of more errors, for as many replies. A plan that asks a reviewer more should count every
reply, set beside it an arm told of more errors, and look there before it pays another model.

**Read POST-RUN, a reviewer who does not know takes little of that away, and one who is wrong takes
much.** Not knowing up to half of the files still left the questions worth asking on most of the lists. A
wrong reply now and then took the lead away, and a program that trusts each reply less kept a bare one.
A wrong yes costs more than a wrong no, and whoever remembers an old list errs mostly by a no. A plan that
asks a reviewer more should let them say that they do not know, say in §0 how often they may be wrong,
and band one who errs beside one who never does. **And read the difference between two programs beside
the clauses that part them**: one clause said that the first loses its lead and another that the second
keeps it, and the two hardly differed.

**Read POST-RUN, the plain question, whose the file is, is nearly as good as two that were to mislead
less.** Whether the file came to them with the first misleads as often. Whether the same line decides it
misleads less, earns next to nothing more, and needs somebody who knows the list. So a plan can ask the
plain one. **And count where a fault falls before mending the wording**: most of the misleading replies were
at notices where nobody owned the file, and there no way of asking helped.

**Read POST-RUN, asking how far what they took reaches is worth one question about a file, and not three.**
It is one reply, and the right answer is often a folder, but not often enough. Asked for what is wholly
theirs, they stop at the first exception, and the rest comes back as more notices. Too far costs more than
too short, and two files of the last step tell it. A plan that can ask once should first count hearing of
more errors, which is worth more for as many replies. **And count what the development lists are made of
beside the others before betting**: the ten were written by folders more than the rest, a count that reads no
result.

**Its runs were launched by the agent, at Sergi's word**, detached from the agent's harness, one launch
each. The agent committed each record alone through the hook, and pushed nothing. No call failed.

**`PLAN_REAL_ASKING.md` closed on 2027-01-02: ownership lists that are moving, and a program that asks
whoever complains.** Seven signed rows: six adjudicated, five held and one refuted, and one reported.
Sergi signed §0 on 2027-01-02, before any figure it governs existed.
- **What it asked.** Read POST-RUN on closed lists, two or three questions to whoever had named a file had
  settled much of what two models could not. This plan took other repositories, kept the ownership lists
  that were moving, and played the rest of a year of each.
  - **`asks`** puts up to three questions at each complaint, whose another file is, and writes the pattern
    the replies leave. It has no model and has learned from no list.
  - **Beside it** stand nine free rules that ask nothing, `checks`, which spends as many replies on having
    its next decisions checked, `hears all`, which is told of every error, and `never errs`.
  - **Two reviewers.** One always knows. The other does not know some files, says so, and is now and then
    wrong. Both name the right owner when they complain.
  - **The rows** read the arrivals after the first quarter: `asks` beside the best free rule of each list,
    beside `checks`, beside `hears all`, and beside the rule it would take over from.
- **Where it is written up.** The record is `results_real_asking/FINDINGS_REAL_ASKING.md`, and `STATUS.md`
  indexes its figures.
- **Everything in it is free.** The rows reproduce from the committed runs. The dry run and the stage need
  the histories, which are not in the repository: `python3 -m real_asking.fetch` takes the new ones again
  by their commits, and the closed plans' are needed too. **Never commit or print a list's text, a path of
  its repository or an owner's name.**
- **The gate.** Its one writer refuses while the plan carries a blank signature line. The gate reads
  `PLAN_REAL_ASKING.md` and no other plan, counts every such line, and takes one without a name or a date
  for blank.
- **What it calls.** `real_drift/`, `real_model/`, `real_capable/`, `erring/` and `grown/` are called by it,
  with their callees, and not edited. **Its programs are not touched**: an error found in them is an
  erratum, with both readings given.

The first command is blocking and writes nothing:

    python3 -m real_asking.score --dry-run          # AK-g1..AK-g4; must pass first
    PYTHONHASHSEED=0 python3 -m real_asking.score   # AK-a to AK-f, the readings of AK-g
    PYTHONHASHSEED=0 python3 -m real_asking.failures  # POST-RUN: which of the reviewer's two failures costs the lead
    PYTHONHASHSEED=0 python3 -m real_asking.early     # POST-RUN: whether the first quarter's complaints say where asking pays
    PYTHONHASHSEED=0 python3 -m real_asking.remembers # POST-RUN: whoever replies goes by an older list

**Asking whoever complained beats every free rule on most lists where that person always knows** (`AK-a`
holds), **and the same replies are worth less spent on hearing of more errors** (`AK-b` and `AK-e` hold). So
it is the free control of any model on a list that is moving, reply for reply. On the typical list it is
worth about what hearing of every error is (`AK-c` holds, thin), for more replies.

**It is for people who are hardly ever wrong** (`AK-d` refuted, the bet). Where they are wrong now and then it
beats every free rule on fewer than half of the lists, by one. It can still stand in for the rule it would
take over from (`AK-f` holds). A plan that asks a reviewer more rests on how often they err, and nobody has
measured that.

**Read a bet on the part of the rehearsal that did not set the program.** §0 gave the bet good odds from every
rehearsed list, and said beside them that the lists on which nothing had been chosen would have lost it by
one. It was lost by one.

**The best of several rules, chosen once the year is known, is a bar no deployment meets.** Against any one of
them named beforehand the program is ahead on most lists, whoever replies. A plan that bands the best of
several should band one named beforehand beside it.

**Write a closed reading's program again before a plan rests on it.** Doing so found that the old one counted
files that had not come yet. Nothing published changed, and it could have. And play the two versions side by
side on made-up histories too: one of those showed a slip that no real list had.

**Read POST-RUN, being wrong costs that program more than not knowing, and neither takes its lead away by
itself on most lists.** Both at once do. Somebody who says that they do not know where they would have been
wrong gives the lead back, and somebody who has to guess takes it away. A plan that asks a reviewer more
should let them say that they do not know, and find out first how often they are wrong. **And play each
failure alone beside the two together**: a row whose reviewer has both cannot say which one lost it.

**Read POST-RUN, how much a list complains in its first quarter does not say whether asking will pay there.**
On the lists of the rows it had seemed to, and on those of the rehearsal it did not. A plan that plays that
program should not choose its lists by their complaints. **And read a cut that was looked for afterwards on lists
already played before a plan rests on it**: this one took seconds, and undid a lead.

**Read POST-RUN, mistakes that go together cost that program less than as many drawn apart.** Somebody who
remembers an older list is wrong at many files for one reason. They mislead fewer complaints, and mostly
make an answer too small. Where many complaints are by such people, or everybody hears of a change some days
late, the lead is lost all the same. A plan that bands a reviewer who errs should say in §0 what makes them
err, and play one who goes by an older list beside one whose every mistake has its own lot. **And do not
rest a plan on which side a mistake falls**: two readings each gave it one answer on the rehearsal's lists and
another on the rows'.

**A rival matched in all is not matched list by list.** The checks had as many replies as the questions on
about half of the lists. Say in §0 what is read there, as this plan did.

**Its stage was launched by the agent, at Sergi's word**, detached from the agent's harness. The signature was
committed alone, and the stage ran from that commit.

**Every paid call keeps what OpenRouter says about it, since 2026-10-16.**
`harness/call_record.py` wraps the clients of `rung2/proposers2.py`,
`authorship/protocol.py` and `rung2/pair_judgement.py`, since 2026-10-17
the one `ranking/ask.py` builds, since 2026-10-21 the one `manual/ask.py`
builds, since 2026-10-24 the asker `queue_alone/ask.py` builds, and since
2026-10-25 the asker `first_match/ask.py` builds, which `reasoned_rule/ask.py`
and `reasoned_loop/protocol.py` ask through too, and `channel/run.py` through
`reasoned_loop/protocol.py`, and `placement/run.py` through the asker
`placement/protocol.py` pins, and `whole/run.py`, `halves/ask.py` and
`corrections/run.py` through the same asker, without changing a request, and
`corrections/ask.py` through a subclass of it that changes the budget alone,
and `ranked/run.py` through the same asker and `ranked/ask.py` through that
subclass, and `cause/ask.py`, `impasse/run.py`, `decided/ask.py`, `reported/run.py`, `default/ask.py`, `missing/run.py` and `reviewer/ask.py` through the same asker, each unchanged, and `family/ask.py` through the closed askers of first match, the compile and the reviewer, each with its model and pin replaced, and `handed/run.py` through `placement/protocol.py`'s asker and `handed/ask.py` through `corrections/ask.py`'s subclass of it, each unchanged, and `model_edit/run.py`, `model_drift/run.py` and `grown/run.py` through that subclass, unchanged, and `rewrite/ask.py` through a subclass of it that changes the budget alone, and `real_model/run.py` through one that keeps a refusal for lack of credit apart, and `real_capable/ask.py` through that one for the first model and, for the new one, through a client of its own on Anthropic's SDK, whose attempts keep the same fields and Anthropic's message id. Every paid writer but rung 1's stores each question's attempts as
`call_attempts`: generation id, provider, model, both finish reasons and the
tokens. A new paid writer does the same, and `tests/test_call_record.py` fails
on a call site nobody classified. **OpenRouter does not document `provider` in
its response**, so read the smoke run for it before the sessions. If it comes
back empty, the generation id is the documented route to the same fact, for as
long as OpenRouter keeps it. **It came back in `PLAN_RANKING.md`'s runs, the
first to keep it, and not as one provider**: one model name was served by more
than one provider inside a session. A plan that reads drift across calls should
read it per provider. `PLAN_MANUAL.md`'s loop runs were served by more
providers under one name than any earlier record's.

The scripts still print their output in Spanish; when a block below shows an
expected result, compare the **numbers**.

---

## HARD RULES — non-negotiable

**1. DO NOT modify the frozen specification** without explicit authorization:

    harness/hidden_policy.py    harness/domain.py       harness/dsl.py
    harness/shadow.py           harness/cache_baseline.py

If you think one of them has a bug, **stop and say so**; do not fix it on your
own.

DEFECT RECORDED IN `dsl.py`, ALREADY SUPERSEDED: `RuleEngine.decide` arbitrates
by specificity and returns CONFLICT before applying the age tie-break, which is
left unreachable precisely when it would matter.

**The redesign has already been done, in rung 2**, as a separate package
(`rung2/engine2.py`: subsumption as the base order + declared priority), and
it executes the perfect policy without error — the figure is in `STATUS.md`. It
was done outside `harness/` precisely so that `dsl.py` would stay frozen.

So `dsl.py` **is still not to be touched**, but for the opposite reason to the
one this note used to give: not because there is work pending there, but because
it is the closed record of rung 1 and its figures must keep reproducing.

**2. DO NOT fill in `PREDICTION.md`.** Sergi fills it in, by hand, before the
long run. A model writing the prediction destroys the purpose of the file. If it
is empty when the long run comes up, **stop and ask for it**.

**A SIGNED PLAN TRAVELS ALONE.** `PREDICTION.md` and any `PLAN_*.md` at the root
go in **their own commit, with their own message**, never staged alongside
anything else. Stage them by name; `git add -A` with one of them edited in the
working tree is how this gets broken. Committing them is not the problem —
committing them accompanied is, because a signature that shares a commit with a
diagnostic is filed under the diagnostic and stops being findable in the log.
That is not hypothetical: on August 13, 2026 Sergi's signature of §0 of
`PLAN_BUDGET_LS.md` arrived inside `18d6c7e` (`b9b0f5f` on its branch, before
PR #7's rebase merge), a commit about the start-budget diagnostic whose message
never mentions it. Nothing was altered; the act simply became unauditable from
the file's own history.

Since August 14, 2026 `.githooks/pre-commit` refuses that commit. **The guard
does not make this rule safe**: it runs pre-commit and `--no-verify` skips it
whole, which is enough against a wildcard in a hurry and nothing at all against
an agent that reads a rejection and reaches for the flag. Making it binding would
take a server-side hook or a check in CI, disproportionate for a failure that has
happened once and altered nothing. The rule is yours to keep; the guard only
catches the careless version. Only the root counts — `docs/PLAN_x.md` is
documentation about a plan, not a signed one.

**3. DO NOT parallelize the loop.** It is strictly sequential: each new rule
changes whether the next case escalates or not. Concurrency = broken semantics.

**4. DO NOT change the seed (17) or regenerate the corpus.** Determinism is what
makes runs comparable.

For the same reason, **DO NOT overwrite `results/llm_run.json`**. It is not just
the record of rung 1: it is the learned rule base that **rungs 3 and 4 start
from**, and since the proposer is not deterministic at temperature 0, what comes
out will not be the same. If it has to be re-run, the original is saved first
under another name.

Since August 8, 2026 the rule is also enforced by the code, in
`harness/record_guard.py`: `run_experiment.py llm` no longer writes that path —
it writes `results/llm_run_n<N>.json`, so `--n 100` and `--n 2000` no longer
share a file — and if the destination is occupied it aborts before spending a
call, saying what would be lost. The escape hatches are `--out` and
`--overwrite-record`. The same guard covers `rung2/run2.py` and, since August 24,
2026, `rung2/pair_judgement.py`, whose two records cost 570 calls between them —
and, since 2026-09-29, `reuse/run.py`, since 2026-10-02, `fidelity/ask.py`, since
2026-10-05, `authorship/run.py`, since 2026-10-06, `overlap/run.py`, since
2026-10-10, `blind/run.py`, since 2026-10-14, `screen/ask.py`, since
2026-10-17, `ranking/ask.py`, since 2026-10-21, `manual/ask.py` and
`manual/run.py`, since 2026-10-23, `apply/ask.py`, since 2026-10-24,
`queue_alone/ask.py`, since 2026-10-25, `first_match/ask.py` and
`reasoned_rule/ask.py`, since 2026-10-31, `reasoned_loop/run.py`, since
2026-11-05, `channel/run.py`, since 2026-11-07, `placement/run.py`, since
2026-11-09, `whole/run.py`, since 2026-11-10, `halves/ask.py`, and since
2026-11-12, `corrections/run.py` and `corrections/ask.py`, and since
2026-11-18, `ranked/run.py` and `ranked/ask.py`, and since 2026-11-25,
`cause/ask.py`, and since 2026-11-28, `impasse/run.py`, and since 2026-11-30,
`decided/ask.py`, and since 2026-12-02, `reported/run.py`, and since 2026-12-03,
`default/ask.py`, and since 2026-12-05, `missing/run.py`, and since 2026-12-09,
`reviewer/ask.py`, and since 2026-12-10, `family/ask.py`, and since 2026-12-11,
`handed/run.py` and `handed/ask.py`, and since 2026-12-18,
`model_edit/run.py`, and since 2026-12-28, `model_drift/run.py`, and since
2026-12-29, `grown/run.py`, and since 2026-12-30, `rewrite/ask.py`, and since
2026-12-31, `real_model/run.py`, and since 2027-01-01, `real_capable/ask.py`.
**The guard is not authorization**: the norm above still holds, and the flag is
not typed without Sergi asking for it.

**5. DO NOT adjust the prompt or the schema before having a recorded result.**
First you measure, then you iterate.

**6. If the numbers come out badly, DO NOT fix them: report them.** A negative
result is a result. Adjusting until the curve looks nice is exactly the Goodhart
failure this experiment studies; do not reproduce it.

**7. The API key goes in the environment, never in a file in the repo.**
`OPENROUTER_API_KEY` is managed by Sergi. Do not write it, do not read it aloud,
do not store it.

HOW IT ARRIVES, IN PRACTICE — this is recorded because it takes a long detour to
find out. An `export` in Sergi's interactive terminal does **not** reach your
shell: they are different processes. And even though he has it in `~/.bashrc`,
the Debian guard on lines 5-9 of that file does `return` for non-interactive
shells, so his `export` never runs in yours.

What does work, loading it into the process environment without ever printing
it:

    eval "$(grep -m1 '^export OPENROUTER_API_KEY=' ~/.bashrc)"

Check with `${#OPENROUTER_API_KEY}` (the length), never with its value.

**A key that loads and authenticates can still be unable to call a model.**
OpenRouter's *management* keys answer its key endpoint (`/api/v1/key`) with a
200 and read the account's credits, and every completion call refuses them with
`401 — User not found`. That cost two smoke runs of `PLAN_REUSE.md` on
2026-09-30. `reuse/run.py` now asks that endpoint first and refuses a
management key. For any other paid command, read `is_management_key` off the
same endpoint before spending: a 200 alone proves nothing.

---

## Sequence, with mandatory stops

### Preliminary step — The test suite (zero API calls, minutes)

    python3 -m tests.parallel        # split across processes; what the hook and CI run
    python3 -m unittest discover     # the same tests, in one process

It runs on the standard library and does not write to `results*/`: it calls the
measurement functions, never the `main()`s. It pins the invariants (the DSL
reproduces the lambdas over the whole case space) and the published ceilings,
the frontier and the corpus, watches that no component of the online loop
imports the oracle, and replays the recorded LLM runs — `results/llm_run.json`
and `results2/llm_run2_n100.json` — rule by rule and record by record, without
spending a cent.

The tests added on August 8, 2026 cover the audit's optimizer. They pin that it is
an instrument rather than a figure: that `best_insertion` equals brute force over
every position, that the search really is at a local optimum of its neighbourhood
when it stops, that the mask-based greedy reproduces `order_search.greedy_order`
exactly — so a gain is measured against the record's baseline and not a different
one — and that knowing the optimum cannot leak into the search. **No accuracy
figure from the learned base is pinned there**: the audit's numbers live in the
FINDINGS errata and in `results3/`, and duplicating them in a test would create a
second official figure. The multi-start is also signed across three
`PYTHONHASHSEED` values in `tests/hashseed_child.py`, because the same-process
determinism test is the one that returned a false zero in rung 4.

**Since 2026-10-21 it also reads the verdicts of the signed rows where the prose
states them** — `STATUS.md`'s scoreboard, each FINDINGS' verdict table and the
verdicts cited in parentheses — against the JSON record that owns each row
(`tests/test_prose_tables.py`). **A thread that closes adds its record to that
file's `THREADS`, and its FINDINGS to `TABLES` if the FINDINGS has a verdict
table**: the suite fails while the scoreboard names a thread `THREADS` does not.
Where a table or a citation disagrees with its record, the prose is what is
wrong, and the record is never edited to match.

If something fails here, stop: Steps 0 and 1 would be measuring over a harness
that no longer reproduces. **A failing snapshot is not updated**; you find out
what changed and, if the change is legitimate, you date the erratum in the
FINDINGS that publishes the figure.

**You do not have to remember to launch it.** The `.githooks/pre-commit` hook
runs it before every commit (enable it once with `git config core.hooksPath
.githooks`) and `.github/workflows/tests.yml` on every push. If the hook
aborts a commit, `--no-verify` is **not** the default answer: see the previous
paragraph.

The hook now aborts for a second reason, before running anything: a signed plan
staged with company (hard rule 2). There the answer is not `--no-verify` either
— it is to split the commit, which is the whole point of the rejection.

### Step 0 — Engine ceiling (MANDATORY before any LLM run)

    python3 -m harness.ceiling_check

Loads the true hidden policy into the engine and measures its accuracy with no
LLM involved. If the engine cannot execute the correct policy, no measurement
over learned rules means anything.

It costs zero API calls. It is run BEFORE spending a cent, and re-run after ANY
change to the DSL, to the arbitration or to the hidden policy.

**The ceiling measured on Aug 5, 2026 is far below ~100%** — the figure, with
its surface, is in `STATUS.md`, and the record that owns it is
`results/FINDINGS.md`. Specificity-based arbitration cannot execute a policy
prioritized by layers. While it stays there, every LLM run is voided in advance.

**Part of that ceiling's conflict rate is an encoding artifact, and since
2026-08-29 there is a control that says how much.** The catch-all is
`lambda c: True`, the DSL requires at least one condition, and the engine counts
conditions. `python3 -m harness.default_rule_control` measures the same ceiling
with the catch-all at its true rank, on both surfaces, and makes the published row
a blocking gate so it cannot move quietly. Free, seconds, POST-RUN; the record
that owns its figures is `results/FINDINGS_DEFAULT_RULE.md`. **It does not lift
STOP 0** and it changes nothing above: the corrected ceiling is still nowhere near
~100%.

**STOP 0.** If the ceiling is not ~100%, stop and say so. Do not go on to
Step 1.

### Step 1 — Dry-run verification

    python3 run_experiment.py frontier

**The result must reproduce the record exactly** (seed 17, n=2000): compare it
against `results/frontier.json`, which `tests/test_frontier.py` pins row by row —
so the preliminary step already checks this without anyone reading a terminal. If
it does not match, something got corrupted in copying: stop and warn.

WARNING: those figures are still reproducible, but they are NOT a valid
reference while the Step 0 ceiling is not ~100%. All keep_k rules have exactly k
conditions, so their specificity is uniform and arbitration can never invert
priorities: the mocks are structurally immune to the defect that destroys the
real policy. In fact keep_k(k=4) scores BETTER than the true policy under this
engine — the comparison is in `results/FINDINGS.md`, route 1. The "region to
beat" is above the system's ceiling.

**STOP 1.** Report whether it matches.

### Step 2 — Dependencies

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt

`openai`, pinned in `requirements.txt` (OpenRouter is OpenAI-compatible), and since
2027-01-01 Anthropic's own SDK, pinned there too, which no record before then used. To
rebuild the records' environment to the digit, install `requirements.lock.txt`
instead: it carries the full transitive closure.

**The venv is not optional**: on Debian/Ubuntu a global `pip install` fails with
`externally-managed-environment` (PEP 668). The preliminary step and Steps 0 and
1 do not need it — they run on the standard library; from Step 3 onwards, they
do.

Verify that `OPENROUTER_API_KEY` reaches the process environment (see rule 7);
if not, ask Sergi for it — do not manage it yourself.

### Step 3 — Smoke test

    .venv/bin/python run_experiment.py llm --n 100

Costs cents. **Do not judge reuse here**: with 100 cases almost no rule has the
chance to fire twice. This run serves three purposes:

- checking that parsing works (`failed_proposals` and `rejected_rules` low)
- **reading 5-8 rules from `results/llm_run.json` with their `note` field**
- seeing whether the model uses `lte`/`gte`/`in` or only `eq`

WARNING: the model is NOT deterministic at temperature 0. Verified Aug 5, 2026 —
same prompt, same case, same seed, different rules between the run of 100 and
the run of 2000. The smoke test is not a prefix of the full run. This affects any
comparison between models: the model will not be the only variable unless
several sampling seeds are averaged.

**STOP 2.** Paste the rules you read and say whether the model seems to be
inducing structure or transcribing tickets. Wait for an answer before going on.

### Step 4 — Full run

Only if Step 0 gave ~100%, `PREDICTION.md` is filled in and Sergi approves it.

    .venv/bin/python run_experiment.py llm --n 2000

Sequential: count on minutes. Costs cents with `deepseek/deepseek-v4-flash`.

**Before launching it, re-read rule 4.** Since August 8, 2026 this command
writes `results/llm_run_n2000.json` and no longer touches `results/llm_run.json`,
which is the input of rungs 3 and 4; if the destination is already there it
aborts without spending anything.

### Step 5 — Reading

`results/llm_run.json` stores the raw per-case records: slices by class, by rule
or by decile are done **post-hoc, without paying for the run again**.

Memorization floor: `keep_k(k=8)` reaches a reuse rate without inducing
anything, pure effect of the corpus duplicates. Any figure close to it is noise,
not learning — the value is in `STATUS.md`, "What this does not show".

Always separate the two error axes and do not mix them:
`proposal_action_accuracy` measures choosing the wrong queue when proposing; the
silent error measures scope. The mocks get the correct action for free and the
LLM does not.

Pay particular attention to `ONCALL_ESCALATION` and `SECURITY_INCIDENT`. They
are the most critical classes and the rarest — a handful of cases each in 2000 —
so the aggregate hides them. In the voided run, compilation destroyed capability:
SECURITY_INCIDENT was resolved correctly when the case reached the LLM and never
when a compiled rule resolved it. The counts are in `STATUS.md` and in
`PREDICTION.md`.

---

## Current status

**It is in `STATUS.md`**, and it is not restated here: what is established and on
which surface, what was withdrawn and why, and what is open, each figure pointing
at the FINDINGS record that owns it. `IDEAS.md` keeps the parking lot. What
belongs in this file is only what constrains the work, which is the rest of this
section.

### What is still forbidden and what was lifted

DO NOT re-run rung 1 with another syntactic arbitration: it will fail for the
reasons recorded in `results/FINDINGS.md`, where the three routes are falsified
one by one.

**Lifted on August 6, 2026, when rung 2 was opened:** the ban on proposing
redesigns and the exception about `dsl.py`. Sergi lifted them explicitly for that
work. Do not reinstate them on your own, nor assume they are in force; **the
scope of each opening is set by Sergi when he opens it**, and until then the norm
remains not to propose unrequested redesigns.

**The optimizer's constants are not yours to tune.** `MULTISTART_SEED = 17`,
`MULTISTART_STARTS = 64` and `DECLARED_NEIGHBOURHOOD = "move+swap"` in
`rung3/local_search.py` were fixed before the runs that used them, and the
reasoning for the neighbourhood is recorded next to it. Changing any of them
after seeing a result is rule 6 under another name. The instrument was changed
once, on August 8, 2026, and only because Step 0 showed it failing against a
policy whose optimum is known independently of any of these numbers — that is
what made it legitimate, and it is the only thing that would make it legitimate
again.

**A signed band is not a constant you may edit.** `P_D_MARGIN` and `P_E_BAND` in
`rung3/declared_order.py` are transcriptions of rows Sergi signed in §0 of
`PLAN_PAIRWISE.md` before any of their figures existed, and a test says so
precisely so that moving one is visible. Both rows came out **refuted**. Nudging
either constant would turn a refutation into a hold by editing a line of Python,
which is hard rule 6 in its purest form. The same goes for the seeds and draw
counts of that thread — `POSITION_SEED`, `SAMPLE_SEED`, `SHUFFLE_SEED`,
`DIRECTION_SEED`, `N_DIRECTION_DRAWS` — all fixed before the runs that used them.

**Two of that thread's records are post-run and say so.** `edge_direction` and
`edge_budget` carry a `provenance` field declaring they were written after P-d
and P-e were adjudicated, by someone who had already seen the result. Nothing in
them is a bet that could have failed. If you add to that thread, keep the field:
a measurement that could not have surprised its author is worth less than one
that could, and the record is where that difference is recorded rather than
assumed.

**On which surface a figure is measured**, see `STATUS.md`, "Before reading any
figure". Rungs 1 to 4 published corpus figures without labelling them. Do not
continue that: name the surface, and where both are available report both. The
pairwise thread adds a third label that is just as load-bearing: **which pool**,
`puro` or `hibrido`. They are different machines and their figures never chain.

What is pending and open is in `IDEAS.md`, including what each rung left
unresolved and what the pairwise thread opened. What rung 1 left out on purpose
is in the README, *What was deliberately NOT here in rung 1*, which says what of
it has been done since. It is not restated here: the copy this paragraph carried
still called ILP as a competitor undone five weeks after `PLAN_ILP.md` closed.
