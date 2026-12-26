"""
`PLAN_SELFCHECK.md`: at a reported error, an edit with no model that checks
itself against its own log. `PLAN_EDIT.md`'s edit repaired most of what was
wrong and broke what no notice touched. Here it keeps a log of the arrivals it
decided and nobody reported, and refuses a change that turns too many of them
for the notices it puts right. It runs on twenty new policies of the same
family, beside the edit alone, the tickets' rows and a coin. Zero API calls.

`plan.py` holds the gate and the constants; `check.py` is the log, the check and
the coin, handed what a run hears, and names no truth; `material.py` builds the
new policies and their bases, and finds the old ones in `edit/`; `runs.py` plays
an arm on a base and reads what came of it; `gates.py` runs `SC-g1` to `SC-g4`;
`score.py` is the stage, gated on the plan's signature. `edit/` and
`model_edit/material.py` are called and never edited.
"""
