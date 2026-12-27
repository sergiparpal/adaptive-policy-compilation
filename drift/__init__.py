"""
`PLAN_DRIFT.md`: at a reported error, an edit with no model, when the policy
changes and when the reviewer misreads a rule. `PLAN_EDIT.md`'s edit remembers
its notices and `PLAN_SELFCHECK.md`'s also remembers its silence, and either
memory could defend a mistake. Here one rule of the policy changes halfway
through the arrivals, or the reviewer reads one rule wrong all through the run,
and both edits run beside themselves without a memory and with two ways of
forgetting. On twenty new policies of the same family. Zero API calls.

`plan.py` holds the gate and the constants; `loop.py` is the edit and the check,
able to forget, handed what a run hears, and names no truth; `material.py` builds
the policies, their bases, the changes, the reviewers and the digests; `runs.py`
plays an arm from a start and reads what came of it; `gates.py` runs `DR-g1` to
`DR-g4`; `score.py` is the stage, gated on the plan's signature. `edit/`,
`selfcheck/` and `model_edit/material.py` are called and never edited.
"""
