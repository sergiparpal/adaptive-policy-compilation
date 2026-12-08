"""
`PLAN_AGAIN.md`: `PLAN_ERRING.md`'s lever, with a selector that asks a hanging
cell again. On `PLAN_CORRECTIONS.md`'s three L final bases, `nested/`'s chosen
arm is asked of reviewers who err at random, beside two arms whose trigger acts
where one changed answer would turn a unit: repeat asks the cell again at another
arriving ticket, spread asks another cell of the unit. Zero API calls.

`plan.py` holds the gate and the constants; `trigger.py` is the trigger and the
two arms, handed a reviewer, and reads no truth; `gates.py` runs `AG-g1` to
`AG-g4`; `score.py` is the stage, gated on the plan's signature. `nested/` and
`erring/` are called and never edited.
"""
