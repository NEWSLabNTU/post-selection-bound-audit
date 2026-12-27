# CL1072 acceptance plan, before first execution

| Property | Bound check | Positive | One-field negative |
|---|---|---|---|
| P1 action-level diagnosis | COMPARE_CL1072_ZERO.py SHA 9043755451973fc618dffe9b17a68418ebbb7d8d93277df3abceba04fe0bbee3; original V exact tuple and registered category key sets | same four tuples, all equal | flip one D score byte, exactly one score mismatch; other counters stay zero |
| P2 isolated serial reproducibility | same comparison script and launch from step 2, same config/env and original window table | distinct new paths, separate invocations and each compared against the original and failed outputs | set run2 path to run1, refuse existing directory |
| P3 provenance | READ_CL1072_P1_P3_243.sh and original launch receipt | original adapter SHA matches original launch | altered adapter digest cannot be accepted as original |

Order: CPU fixture, P1 read + provenance, then GPU if allowed paths and preconditions hold. N2 compares to original matching action; N1/N1b to original S0 separately. P2 includes direct bitwise comparison between diagnostics and each versus failed and original. No tolerance change, no restart, no label access.
