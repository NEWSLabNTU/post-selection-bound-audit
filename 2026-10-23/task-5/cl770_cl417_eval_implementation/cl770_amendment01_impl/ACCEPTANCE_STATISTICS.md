# Statistics and per-Q terminal acceptance

This plan implements dispatch P4, P5 and P6 under the confirmed Amendment 01 r5. It uses synthetic per-window values and metadata generated inside the saved test. The baseline D5 module is imported by exact source path and hash.

| Property | Production source and source of expected outcome | Passing case | Single-field violation |
| --- | --- | --- | --- |
| P4 effective-vehicle jackknife | amendment01/statistics.py vehicle_jackknife. Amendment M2 defines actual contributing vehicles, one omission per effective vehicle, equal-block e, and the n-based sum. | Hand-computable tables yield omission points 5,3,5,3 mm and SE sqrt(3) mm, with a roster-only vehicle excluded from n. Supports under five days keep legal points. | Assign both Y days to one vehicle. Its deletion empties Y, so retain n=3, the failed omission row and NA. Nonfinite day values raise integrity errors. |
| P4 four requested supports | support_statistics uses unchanged baseline daily_tables and band. Independent test hierarchy uses explicit recording/day grouping and math.fsum. | For J/H/Hdel calculate first-original, first-common, second-common and daily half-weighted pooled views. Compare all day values, points and jackknife SE against the independent arithmetic. | Remove one first X day from second-pair valid J support. Original and common first-pair SE must differ, with effective n recomputed. |
| P5 ordered per-Q terminal | amendment01/terminal.py terminal_statement. Confirmed M1/M3 terminal table sets the ordered branches. | Cover first-J no-band, single-pair, all three wait states, established unavailability, pooled unavailable/wide, equality boundary, and strict repeated positive/negative direction for J/H/Hdel separately. | Touch zero, use a missing/zero/opposite common-support point, or request direction for delta. These prevent direction. A wide pooled band wins before point signs. |
| P6 identity and common days | statistics.py validate_systems compares each model with frozen synthetic authority before support reduction. | Four-arm common tables have exactly the first/second common day sets, while original support is retained. | Both second-pair arms remap the same window recording while preserving day and row counts. Reject against authority. Nonfinite per-window values also fail integrity. |

Expected-values oracle uses math.fsum hierarchy, an independently expressed vehicle omission formula, and exact ordered terminal phrases from the confirmed governing text. It does not call the implementation to construct expected points or SE.

Frozen files before the first run

- amendment01/statistics.py SHA-256 b8dbabd83608b2f92eb56622db6b063f2bfcda80d908d60d364f2266fbb74013
- amendment01/terminal.py SHA-256 77536216ef16302f9ca364aa27c85aaa47ea3e35a7d3e67b790383c6be4c6723
- tests/test_statistics.py SHA-256 3460cc6dc431d7444fe212621265ff6d9d3b23ac227138d3f222387a0aa7ef5a
- Baseline d5.py SHA-256 acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268

Execution writes raw stdout/stderr and pre-run bindings under records/statistics_agent. Source changes after a failed run use retained evidence and a new versioned acceptance record.
