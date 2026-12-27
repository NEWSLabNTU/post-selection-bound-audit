# CL1072 acceptance plan, before first execution

| Property | Bound check | Positive | One-field negative |
|---|---|---|---|
| P1 action-level diagnosis | COMPARE_CL1072_ZERO_r2.py SHA 983bac8b6f5699c364a979a0a030674789cd93cd4fbccfeee31aff202704c0ec; original V exact tuple and registered category key sets | same four tuples, all equal | flip one D score byte, exactly one score mismatch; other counters stay zero |
| P2 isolated serial reproducibility | same comparison script and launch from step 2, same config/env and original window table | distinct new paths, separate invocations and each compared against the original and failed outputs | set run2 path to run1, refuse existing directory |
| P3 provenance | READ_CL1072_P1_P3_243_r2.sh SHA 7130e261fd07e3fce0ba16568920c5b02ae559a4663635ca1aa26dfc7b561a91 and original launch receipt | original adapter SHA matches original launch | altered adapter digest cannot be accepted as original |

Order: CPU fixture, P1 read + provenance, then GPU if allowed paths and preconditions hold. N2 compares to original matching action; N1/N1b to original S0 separately. P2 includes direct bitwise comparison between diagnostics and each versus failed and original. No tolerance change, no restart, no label access.
