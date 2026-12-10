"""
`PLAN_FAMILY.md`: three signed asks, asked of a model of another family.
`tencent/hy3`, on Tencent's fp8 endpoint, and `deepseek/deepseek-v4-flash`, on
DeepInfra's, are asked in one seeded order a session the prompts of three closed
plans, byte for byte and under their own requests, with the model and the pin
replaced: `PLAN_FIRST_MATCH.md`'s plain question at level 3 with reasoning off
and on, `PLAN_MANUAL.md`'s compile at once at every level, and
`PLAN_REVIEWER.md`'s plain question at level 1 at every arriving ticket, read
through `PLAN_NESTED.md`'s lever.

`plan.py` holds the gate, the models, the pins, the constants, the lines and
§0's validity; `prompts.py` and `population.py` build the asks; `askers.py`
builds each ask's asker for each model; `ask.py` sends them (Stage B, which
spends); `gates.py` runs `FA-g1` to `FA-g4`; `sample.py` is Stage A and
`score.py` Stage C. Every writer refuses while the plan is unsigned.
`first_match/`, `queue_alone/`, `manual/`, `reviewer/`, `nested/`,
`corrections/`, `placement/` and `reasoned_loop/` are called and never edited.
"""
