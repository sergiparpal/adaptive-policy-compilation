"""
PLAN_MODEL_DRIFT.md — at a reported error, a model writes the repair, when the
policy changes and when the reviewer misreads a rule.

The plan sets a model's repairs beside `PLAN_DRIFT.md`'s two checked edits, which
cost nothing, on the same reviewer, the same memory and the same check. Twenty
new policies, three groups each: a right list whose policy changes at arrival
1,000, a damaged one whose policy does, and a damaged one whose reviewer misreads
a rule. Two arms of the model: with the log of what nobody complained about, and
without it.

Closed packages are called and never edited: `drift/`, `selfcheck/`, `edit/` and
`model_edit/`, and the loops' asker. `python3 -m model_drift.run --dry-run` runs
the blocking checks and costs nothing. `run.py` is the only module that spends,
and refuses while §0 is unsigned.
"""
