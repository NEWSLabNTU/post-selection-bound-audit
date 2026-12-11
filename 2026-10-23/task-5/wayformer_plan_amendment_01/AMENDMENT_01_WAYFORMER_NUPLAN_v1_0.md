# Wayformer nuPlan secondary replication plan | Amendment 01

Apply this amendment together with the frozen v1.0 plan from registration push 57 (SHA-256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e). The two changes below constitute the complete normative delta. Authority to access labels or run experiments follows the existing site procedures.

## 1. R4 map-order control

In the B10 writeback and map-ties row (v1.0, line 72), replace the sentence prescribing a 403-record old/new map-order comparison with the following control, approved on 22 November 2026 at 19:30 Taipei time.

Use the final checkpoint of seed 2 (20261007), after training for that seed has finished and the R4 execution has been separately dispatched. Compare against the original map order in the same Wayformer nuPlan development H5. Use the recorded effective ties: 1,434 records contain 1,486 groups in which rearrangement changes the input. Swap the two rows in each of the 1,448 two-row groups. For each of the 38 three-row groups test all remaining permutations against the original ordering. Group counts and record counts use different units. Preserve the target, other input features and checkpoint across each paired comparison. Use the frozen permutation criterion in v1.0: trajectory difference at most 0.001 m and identical Top-1. Follow B10 for investigation of an exceedance. The other B10 controls retain their v1.0 scope.

Input identity per CL447 supplement 14: development H5 SHA-256 b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560; map-tie inventory SHA-256 26e9c978356a53f927c8ff6b732a49025e6e69b92c576b6aaec3ff3d28476893.

## 2. S3 and S4 projection-sign analysis

Incorporate the complete Wayformer-applicable clauses of registration push 59, including the definitions, reporting, access and failure rules in sections 0–7 of the addendum and the normative implementation specification below. Use these exact artifacts from commit 0da8f33a8a968e529fdb1ae56c88630e4cab7e3b, under push59_2026-11-22/.

| Artifact | SHA-256 |
|---|---|
| cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b |
| cl488_projection_sign_core/IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c |
| cl488_projection_sign_core/cl485_core.py | 67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685 |

S3 is the secondary architecture analysis on the same held-out ego recordings as AutoBot S2. S2 and S3 constitute one independent sample. S4 is the Wayformer same-sample check on the nuPlan development ego windows. Report each site separately under its registered reading and disclosure, across the three registered seeds 20261006, 20261007 and 20261008.

Bind the host ledger and authorized in-memory join for each site and seed to the module inputs: unique window ID, eligible-frame support, S0 and action rows in ledger order, action type, candidate count, six trajectories and their probabilities, target in the prediction-time heading-aligned frame, and the two donor-direction inputs. Preserve window speed and vehicle-day linkage for the registered nuPlan donor rule. Use the first 30 scoring frames and xy in float64. Section 5 of the addendum governs donor selection, draws and empty pools.

Bind the per-seed integer counts and ratios for L, K and p, switched and unswitched and Top-1 variants, bound and zero diagnostics, distributions, own/donor sign counts and TV on common donor support, companion tables, descriptive window-cluster intervals, and the separate site summaries, readings, qualifications, suppression and NA dispositions. The registered thresholds, strict inequalities, bootstrap and seed aggregation govern throughout. One authorized label access per site and seed supplies the inputs. A computation failure follows section 7: preserve the host endpoints and require a ruling for a re-read.

Timestamp this version before the earlier of the AutoBot held-out reveal and the first formal Wayformer label. Record the external publication time independently of either access event.
