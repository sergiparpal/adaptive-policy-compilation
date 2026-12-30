"""
`PLAN_REAL_LISTS.md`: whether rule lists people keep have the shape that defeats
specificity. 149 `CODEOWNERS` files and 35 firewalls, each a list where one match
decides, read for how their rules meet. Zero API calls.

`plan.py` holds the gate and the constants; `paths.py` reads ownership patterns
and `walls.py` firewall tables; `material.py` is the population and the abstract
form, a list as numbers; `shape.py` takes the statistics from that form alone;
`plain.py` takes them again from the texts, and shares no code with the others;
`gates.py` runs `RE-g1` to `RE-g4`; `score.py` is the stage, gated on the plan's
signature.
"""
