# R4 reporting acceptance plan

This plan applies SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_01.md R4 and the frozen design reporting rows at D5 and the final report table. The report signature and existing numeric outputs remain consumers of the unchanged statistics, terminal and baseline D5 functions. Tests create synthetic per-window values and identity tables in memory.

| Required property | Producer and consumer | Positive acceptance | Single-field violation |
| --- | --- | --- | --- |
| Explicit pair difference | reporting.report emits difference_point and common_pair_difference from the first_common and second_common e points for each Q. | All J/H/Hdel report first minus second and matching common coverage. | Alter one emitted difference point by 1 mm. The original common-support points detect the mismatch. |
| Actual per-row coverage | reporting_helpers counts frozen family windows, valid shared windows, recordings, days and vehicles, separately for X/Y/other. report attaches these to original/common/pooled bands, known city, unverified Y, known-other c, exclusions, omissions and placebo rows. | Independent set-count oracle agrees on each row. Data include multiple windows per recording, several recordings per day, different metric-valid support, a roster-only day, a four-model missing day and a three-system missing day. | Remove known-city e coverage. The required-field check detects its absence. |
| Preserve missing and unavailable rows | Original D5 intervals remain intact. Point-only rows add per-contrast missing reasons, and every missing support stays visible. | Known city has under-five-day legal points with insufficient_days, known-other Hdel has empty_support, and an exclusion removes all X windows while preserving the legal Y point. | Treat a missing point as a numerical zero. This contradicts the preserved original output and point_reason assertion. |
| Preserve estimates and descriptive SE | Tests load the prior immutable reporting source and compare every previously emitted field recursively. | Original values, all four support bands and jackknife SE, sensitivities, placebo numbers and terminal state match exactly. | Any changed prior scalar or missing prior field fails the recursive comparison. |
| Preserve direction/trigger scope | All added descriptive rows carry direction_qualified false. report uses the same terminal producer and signature. | Main statements remain byte-for-value identical to the prior report for the synthetic fixture and all single-pair statements stay undecided. | A new descriptive direction flag true fails its assertion. |

The saved test prints observed and expected for every check. Its complete generated report is saved under records/reporting_fix_01. No real candidate data, labels, remote resources or previous runtime products are test inputs.

Pre-run source digests

- amendment01/reporting.py SHA-256 79998131a54b01ba8f60f234014c0777baf4b633da324a0450c283756dca5f25
- amendment01/reporting_helpers.py SHA-256 c164e1ef80303f8b9c4c3ba9790e6d2c3342cdd3af5f5b31da9172d425eff979
- tests/test_fix_reporting.py SHA-256 b01fc15ac28ad50b5559ac2d18869004f43aa48bd99f7f9a277a05dc27e21252
