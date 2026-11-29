"""
The 110 reported errors `PLAN_DECIDED.md`'s notices name, frozen. **On the
proposer's path**, and it opens no record.

WHAT THEY ARE (§0's figure 4 and §2.2 of the plan). `PLAN_HALVES.md`'s design
holds 136 tickets. At 110 of them a reasoning loop run at level 3 met a reported
error: the engine decided the ticket, and the run's trigger escalated the
decision as wrong. At each of the 110, its errors were ordered by loop group,
as figure 2's table lists the groups, then by run, and one was drawn at
`plan.EVENT_SEED` through a string seed. `q` names the drawn error's queue, and
`d` its queue and its rule.

EACH ENTRY is the loop group and the run the error came from, the identifier
the rule had in its run, the queue the base sent the ticket to, and the rule's
conditions as the run's record keeps them, as `(attr, op, value)`. Nothing
else. No entry carries the ticket's own queue, or a field of the record that
carries it (rule B of the plan). The queue an entry names is the base's
decision, which the reviewer marked wrong, so it is never the ticket's.

`DE-g3` rebuilds every entry from the 30 records at the seed, and refuses the
plan if one differs or names the ticket's own queue. `tests/test_decided.py`
pins the count and a digest of the table.
"""

from __future__ import annotations

import hashlib
import json

# ticket: (loop group, run, rule, queue the base decided, the rule's conditions)
ERRORS = {
    2: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    3: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    4: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    6: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    7: ('channel', 'e_r3', 'R0005', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3))),
    9: ('impasse', 'v1c_r3', 'R0003', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('prior_tickets_30d', 'eq', 0))),
    10: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    13: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    16: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    17: ('impasse', 'v1n_r2', 'R0002', 'T1_GENERAL', (('customer_tier', 'eq', 'pro'), ('severity', 'eq', 3))),
    18: ('channel', 'c_r1', 'R0005', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3))),
    19: ('whole_v1d', 'v1d_r3', 'R0004', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3))),
    21: ('channel', 'e_r3', 'R0002', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'eq', 3))),
    22: ('channel', 'c_r2', 'R0008', 'T1_GENERAL', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('prior_tickets_30d', 'gte', 1))),
    23: ('placement', 'v1c_r2', 'R0005', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('prior_tickets_30d', 'gte', 5))),
    25: ('placement', 'v1b_r2', 'R0009', 'SELF_SERVICE_DEFLECT', (('product', 'eq', 'billing'),)),
    26: ('channel', 'c_r1', 'R0012', 'SELF_SERVICE_DEFLECT', (('product', 'eq', 'billing'),)),
    28: ('whole_v1c', 'v1c_r2', 'R0005', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3))),
    29: ('channel', 'c_r2', 'R0008', 'T1_GENERAL', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('prior_tickets_30d', 'gte', 1))),
    34: ('impasse', 'v1c_r3', 'R0005', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3))),
    35: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    42: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    44: ('placement', 'v1b_r2', 'R0008', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'lte', 2))),
    46: ('impasse', 'v1c_r3', 'R0003', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('prior_tickets_30d', 'eq', 0))),
    49: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    55: ('impasse', 'v1c_r2', 'R0002', 'T1_GENERAL', (('product', 'eq', 'dashboard'), ('severity', 'eq', 3))),
    57: ('channel', 'c_r2', 'R0008', 'T1_GENERAL', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('prior_tickets_30d', 'gte', 1))),
    58: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    75: ('whole_v1d', 'v1d_r2', 'R0002', 'T1_GENERAL', (('product', 'eq', 'dashboard'), ('severity', 'eq', 3), ('off_hours', 'eq', True))),
    77: ('reasoned_loop', 'e_r3', 'R0002', 'T1_GENERAL', (('severity', 'gte', 1),)),
    80: ('reasoned_loop', 'e_r3', 'R0006', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('product', 'eq', 'integrations'))),
    86: ('channel', 'e_r3', 'R0002', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'eq', 3))),
    91: ('channel', 'e_r3', 'R0002', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'eq', 3))),
    96: ('channel', 'e_r1', 'R0008', 'T2_TECHNICAL', (('product', 'eq', 'api'),)),
    102: ('reasoned_loop', 'e_r2', 'R0022', 'T2_TECHNICAL', (('product', 'eq', 'mobile'), ('severity', 'eq', 3))),
    103: ('whole_v1d', 'v1d_r3', 'R0005', 'BILLING_SPECIALIST', (('product', 'eq', 'billing'), ('prior_tickets_30d', 'gte', 3))),
    106: ('channel', 'e_r3', 'R0002', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'eq', 3))),
    107: ('whole_v1c', 'v1c_r1', 'R0021', 'T1_GENERAL', (('severity', 'gte', 1),)),
    111: ('reasoned_loop', 'e_r1', 'R0029', 'T1_GENERAL', (('customer_tier', 'eq', 'enterprise'), ('severity', 'gte', 3))),
    135: ('impasse', 'v1c_r1', 'R0020', 'SELF_SERVICE_DEFLECT', (('product', 'eq', 'billing'), ('severity', 'gte', 3))),
    138: ('whole_v1c', 'v1c_r1', 'R0021', 'T1_GENERAL', (('severity', 'gte', 1),)),
    141: ('channel', 'c_r2', 'R0034', 'T2_TECHNICAL', (('product', 'eq', 'integrations'),)),
    147: ('channel', 'e_r3', 'R0002', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'eq', 3))),
    148: ('whole_v1d', 'v1d_r3', 'R0015', 'T1_GENERAL', (('severity', 'gte', 1),)),
    155: ('channel', 'e_r2', 'R0015', 'ACCOUNT_MANAGER', (('customer_tier', 'eq', 'business'), ('prior_tickets_30d', 'gte', 8), ('severity', 'lte', 2))),
    168: ('impasse', 'v1n_r2', 'R0002', 'T1_GENERAL', (('customer_tier', 'eq', 'pro'), ('severity', 'eq', 3))),
    180: ('channel', 'e_r2', 'R0002', 'T1_GENERAL', (('product', 'eq', 'dashboard'), ('severity', 'gte', 3))),
    199: ('reasoned_loop', 'e_r3', 'R0006', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('product', 'eq', 'integrations'))),
    227: ('placement', 'v1c_r1', 'R0023', 'T2_TECHNICAL', (('severity', 'lte', 2), ('customer_tier', 'neq', 'enterprise'))),
    228: ('whole_v1d', 'v1d_r2', 'R0009', 'T2_TECHNICAL', (('product', 'eq', 'api'),)),
    238: ('placement', 'v1c_r1', 'R0008', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3))),
    245: ('reasoned_loop', 'e_r3', 'R0029', 'T2_TECHNICAL', (('product', 'eq', 'api'),)),
    257: ('whole_v1d', 'v1d_r1', 'R0008', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'lte', 2))),
    265: ('impasse', 'v1n_r3', 'R0014', 'T2_TECHNICAL', (('product', 'eq', 'integrations'),)),
    271: ('whole_v1d', 'v1d_r3', 'R0022', 'T2_TECHNICAL', (('product', 'eq', 'api'),)),
    278: ('whole_v1c', 'v1c_r1', 'R0030', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('off_hours', 'eq', True))),
    282: ('placement', 'v1c_r3', 'R0029', 'T1_GENERAL', (('severity', 'gte', 1),)),
    301: ('reasoned_loop', 'e_r2', 'R0039', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'gte', 3))),
    316: ('whole_v1d', 'v1d_r1', 'R0025', 'SELF_SERVICE_DEFLECT', (('severity', 'eq', 4), ('prior_tickets_30d', 'eq', 0))),
    338: ('reasoned_loop', 'e_r2', 'R0036', 'T1_GENERAL', (('customer_tier', 'in', ['business', 'enterprise']),)),
    339: ('reasoned_loop', 'e_r2', 'R0022', 'T2_TECHNICAL', (('product', 'eq', 'mobile'), ('severity', 'eq', 3))),
    342: ('channel', 'c_r3', 'R0004', 'T2_TECHNICAL', (('product', 'eq', 'mobile'), ('severity', 'lte', 2))),
    346: ('channel', 'e_r3', 'R0039', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('prior_tickets_30d', 'gte', 10))),
    367: ('placement', 'v1b_r1', 'R0003', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('prior_tickets_30d', 'eq', 0))),
    369: ('channel', 'e_r2', 'R0035', 'SELF_SERVICE_DEFLECT', (('severity', 'eq', 4), ('prior_tickets_30d', 'eq', 0), ('customer_tier', 'neq', 'enterprise'))),
    388: ('channel', 'e_r2', 'R0030', 'T3_ENGINEERING', (('product', 'eq', 'integrations'), ('severity', 'lte', 2))),
    401: ('whole_v1c', 'v1c_r3', 'R0033', 'T1_GENERAL', (('customer_tier', 'eq', 'enterprise'), ('severity', 'gte', 3))),
    402: ('placement', 'v1c_r3', 'R0006', 'BILLING_SPECIALIST', (('product', 'eq', 'billing'), ('prior_tickets_30d', 'gte', 3))),
    448: ('channel', 'c_r1', 'R0020', 'T2_TECHNICAL', (('severity', 'eq', 1), ('customer_tier', 'eq', 'free'))),
    456: ('placement', 'v1b_r3', 'R0032', 'T1_GENERAL', (('product', 'eq', 'mobile'), ('severity', 'eq', 4))),
    476: ('placement', 'v1c_r3', 'R0018', 'T2_TECHNICAL', (('product', 'eq', 'integrations'),)),
    511: ('impasse', 'v1c_r2', 'R0028', 'T1_GENERAL', (('customer_tier', 'eq', 'business'), ('severity', 'eq', 4))),
    530: ('placement', 'v1c_r2', 'R0037', 'T3_ENGINEERING', (('product', 'eq', 'api'), ('severity', 'lte', 2))),
    566: ('reasoned_loop', 'e_r3', 'R0006', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('severity', 'gte', 3), ('product', 'eq', 'integrations'))),
    567: ('impasse', 'v1n_r2', 'R0020', 'T1_GENERAL', (('customer_tier', 'in', ['business', 'enterprise']),)),
    580: ('channel', 'c_r2', 'R0050', 'T3_ENGINEERING', (('product', 'eq', 'api'), ('severity', 'lte', 2))),
    587: ('whole_v1d', 'v1d_r2', 'R0006', 'BILLING_SPECIALIST', (('product', 'eq', 'billing'), ('prior_tickets_30d', 'gte', 3))),
    599: ('impasse', 'v1c_r2', 'R0011', 'T2_TECHNICAL', (('has_security_keyword', 'eq', True), ('customer_tier', 'eq', 'free'))),
    642: ('reasoned_loop', 'e_r2', 'R0022', 'T2_TECHNICAL', (('product', 'eq', 'mobile'), ('severity', 'eq', 3))),
    658: ('placement', 'v1b_r1', 'R0022', 'T1_GENERAL', (('severity', 'gte', 1),)),
    676: ('reasoned_loop', 'e_r1', 'R0010', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'lte', 2))),
    688: ('reasoned_loop', 'e_r3', 'R0009', 'SELF_SERVICE_DEFLECT', (('customer_tier', 'eq', 'free'), ('product', 'eq', 'integrations'), ('prior_tickets_30d', 'eq', 0))),
    710: ('impasse', 'v1c_r3', 'R0042', 'T3_ENGINEERING', (('product', 'eq', 'integrations'), ('severity', 'lte', 2))),
    725: ('channel', 'e_r2', 'R0052', 'T3_ENGINEERING', (('severity', 'eq', 1), ('customer_tier', 'eq', 'pro'), ('product', 'eq', 'mobile'))),
    739: ('channel', 'c_r1', 'R0039', 'T2_TECHNICAL', (('has_security_keyword', 'eq', True),)),
    751: ('whole_v1d', 'v1d_r2', 'R0007', 'T2_TECHNICAL', (('product', 'eq', 'mobile'), ('severity', 'eq', 2))),
    761: ('channel', 'c_r2', 'R0034', 'T2_TECHNICAL', (('product', 'eq', 'integrations'),)),
    762: ('whole_v1c', 'v1c_r1', 'R0021', 'T1_GENERAL', (('severity', 'gte', 1),)),
    770: ('placement', 'v1b_r1', 'R0038', 'T2_TECHNICAL', (('has_security_keyword', 'eq', True),)),
    805: ('reasoned_loop', 'e_r2', 'R0013', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'eq', 3), ('customer_tier', 'eq', 'pro'), ('prior_tickets_30d', 'gte', 5))),
    816: ('placement', 'v1c_r1', 'R0062', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'lte', 2), ('customer_tier', 'eq', 'enterprise'))),
    855: ('channel', 'e_r1', 'R0014', 'BILLING_SPECIALIST', (('product', 'eq', 'billing'), ('severity', 'lte', 2))),
    954: ('reasoned_loop', 'e_r1', 'R0001', 'ACCOUNT_MANAGER', (('customer_tier', 'eq', 'enterprise'), ('prior_tickets_30d', 'gte', 5))),
    982: ('reasoned_loop', 'e_r3', 'R0025', 'ACCOUNT_MANAGER', (('product', 'eq', 'billing'), ('customer_tier', 'eq', 'enterprise'))),
    1063: ('reasoned_loop', 'e_r1', 'R0065', 'T2_TECHNICAL', (('has_security_keyword', 'eq', True),)),
    1160: ('channel', 'e_r2', 'R0052', 'T3_ENGINEERING', (('severity', 'eq', 1), ('customer_tier', 'eq', 'pro'), ('product', 'eq', 'mobile'))),
    1229: ('whole_v1c', 'v1c_r2', 'R0043', 'SELF_SERVICE_DEFLECT', (('severity', 'eq', 4), ('prior_tickets_30d', 'eq', 0))),
    1234: ('impasse', 'v1n_r3', 'R0014', 'T2_TECHNICAL', (('product', 'eq', 'integrations'),)),
    1235: ('reasoned_loop', 'e_r3', 'R0011', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'lte', 2))),
    1264: ('channel', 'c_r1', 'R0039', 'T2_TECHNICAL', (('has_security_keyword', 'eq', True),)),
    1318: ('reasoned_loop', 'e_r2', 'R0065', 'T3_ENGINEERING', (('severity', 'eq', 1), ('product', 'eq', 'integrations'))),
    1432: ('reasoned_loop', 'e_r2', 'R0021', 'T3_ENGINEERING', (('severity', 'eq', 1), ('product', 'eq', 'api'))),
    1514: ('reasoned_loop', 'e_r1', 'R0010', 'T2_TECHNICAL', (('product', 'eq', 'dashboard'), ('severity', 'lte', 2))),
    1704: ('whole_v1c', 'v1c_r3', 'R0046', 'T2_TECHNICAL', (('has_security_keyword', 'eq', True), ('severity', 'gte', 3))),
    1783: ('reasoned_loop', 'e_r3', 'R0038', 'T3_ENGINEERING', (('severity', 'eq', 1), ('customer_tier', 'eq', 'business'))),
    1802: ('placement', 'v1b_r3', 'R0037', 'T2_TECHNICAL', (('product', 'eq', 'integrations'), ('severity', 'eq', 4), ('prior_tickets_30d', 'eq', 0), ('customer_tier', 'in', ['business', 'enterprise']))),
    1807: ('channel', 'c_r1', 'R0058', 'T3_ENGINEERING', (('severity', 'eq', 1), ('product', 'eq', 'integrations'))),
    1871: ('channel', 'c_r1', 'R0029', 'T2_TECHNICAL', (('severity', 'lte', 2), ('product', 'eq', 'dashboard'))),
    1951: ('channel', 'e_r2', 'R0044', 'T2_TECHNICAL', (('severity', 'eq', 1), ('product', 'eq', 'integrations'))),
    1998: ('reasoned_loop', 'e_r1', 'R0065', 'T2_TECHNICAL', (('has_security_keyword', 'eq', True),)),
}


def digest() -> str:
    """The table, hashed, so that a record can say which errors it named."""
    body = json.dumps(sorted((t, list(e[:4]), [list(c) for c in e[4]])
                             for t, e in ERRORS.items()))
    return hashlib.sha256(body.encode()).hexdigest()[:16]
