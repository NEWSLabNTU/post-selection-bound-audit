# AutoBot nuPlan held-out registration | Amendment 01 | review draft
Tier 1 - An incorrect denominator or access boundary would change the scientific question or the meaning of the single join. Resolve it in independent review before freeze.
Action: none

## Revision and scope

Proposed addition to Round 2 v1.0, sections 1.5, 9.9, 11.14 and 11.21. Bind S2 of the frozen projection-sign addendum to the host's single analytical label join. The normative sources are the host registration [C01], the push-59 scientific addendum [C02], implementation specification [C03] and module [C04]. CL483 describes the host integration [C05]. Where its earlier proposal differs on statistics, thresholds, intervals or empty pools, the frozen push-59 text governs. CL490 records the discovery-site anchor check [C06]. This draft supplies the revision log entry for independent review. Freeze, timestamp, 7b approval and actual access remain separate milestones. [C01][C02]

## Population and scientific reading

S2 measures the sign of deletion effects for AutoBot ego on the registered held-out nuPlan recordings, seeds 20261006, 20261007 and 20261008. Use the host's eligible windows, its independent key and 30-frame mask checks, and all valid scoring frames 1 through 30 in the target heading-aligned coordinates. Across eligible windows include every actual deletion in the primary analysis, including windows without an external replacement candidate. Count actions per seed, then average the seed ratios equally. The host policy endpoints retain their window, recording and vehicle-day weights. [C01][C02][C03]

Use D (realized reduction in best-mode ADE, mm), g (signed projection, mm) and B (remainder bound, mm) exactly as defined in sections 0 and 1, including best-mode ties, zero-error frames and the numerical bound check [C02][C03][C04]. L uses g < 0 among deletions with D < -1 mm. Read the equal-seed mean at 0.80 and 0.50 using the frozen inclusive/exclusive boundaries: confirmed at or above 0.80, partial from 0.50 up to 0.80, otherwise unconfirmed. Any undefined constituent makes the site L unavailable. Apply the registered cross-tier seed qualifier. K uses g < 0 or g > B among deletions with |D| > 1 mm. K and p have no decision threshold. Direction uses the recorded future. [C02][C03][C04]

## Data flow within the existing join

Before labels, retain and bind each seed's complete action identity and order, unique S0, six mode trajectories in native order (at least the first 30 xy frames), six probabilities at the registered precision, candidate count, and the window ID, vehicle day and speed linkage needed for donor construction. Document storage precision, conversion to float64, coordinate convention, frame alignment, and capacity for the protected computations. A Top-1-only store or a scalar loss table cannot recover the per-frame error directions. Keep the host's three systems' policy choices, references, cuts and M2 donor maps sealed before the join. [C01][C02][C03][C05]

Use one host analytical join for the three seed ledgers together. Reuse each eligible target and its validated mask within the protected scoring process. Generate S2 aggregates using the registered module inside that boundary. Mechanism donors are ranked using baseline Top-1 error in the same speed tier across different vehicle days and drawn under the frozen nuPlan rule, 20 draws per window. Bind the algorithm and inputs before access; derive the realized draws inside the join. M2 policy donors retain their separately sealed maps. Empty mechanism pools retain own-window L/K/p contributions and are counted; exclude them from both sides of the paired donor comparison. Keep truth-derived directions, individual losses and realized draws within the authorized output boundary. [C01][C02][C03][C05]

Emit the registered per-seed integer counts, denominators, L/K/p, splits and Top-1 variants, band and zero-error diagnostics, same-support own/donor TV and three sign differences, companion table, window-cluster intervals and qualified site readings. Apply section 4's separate main-text table, disclosure and host small-cell suppression. Preserve the host endpoint family, reporting order and policy choices. Report S2 separately from S3 on the same held-out recordings. A module failure leaves host endpoints under their own rules. Preserve the original population, mark affected quantities unavailable with the reason, and log the actual access; a re-read requires a separate ruling. [C01][C02][C03]

## Evidence required at 7b

| Existing host item | S2 evidence to attach |
|---|---|
| 1 and 6 | Independently reviewed final amendment, revision log, frozen version, full digest and timestamp. [C01][C02] |
| 8 | Per-seed ledger schema and mode order, action keys and precision, storage and protected working-memory budget, and permitted aggregate output fields. [C01][C03][C05] |
| 10 | Actual downstream reader, hook, aggregator, runtime dependencies and SHA bindings. Supply synthetic end-to-end evidence using the actual entry and all three ledgers, covering shared target reuse, empty donor pools, undefined quantities, suppression, failure and absence of an automatic re-read. The CL490 development anchor is separate evidence. [C01][C02][C03][C05][C06] |
| 11 | Document the sequence from approval to protected construction and key/mask verification, blind forward passes and ledgers, pre-label policy seals, the single join, and the permitted outputs. Identify when the two donor mappings become available. [C01][C02][C05] |
| 12 and 13 | Obtain the required pre-access declaration from the responsible operators and record the approver, time and exact artifact set. This document supplies neither declaration nor approval. All other host 7b items keep their registered force. [C01][C05] |

Draft disposition: implementation identities, resource measurements and production-entry rehearsal receipts remain to be supplied at their registered gate. No existing development reader is designated as the formal held-out entry by this amendment. [C01][C05]

```claims
C01 | sha | cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C02 | sha | cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C03 | sha | cl488_projection_sign_core/IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
C04 | sha | cl488_projection_sign_core/cl485_core.py | 67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685
C05 | sha | cl483_projection_sign_registration/SURVEY_CL483_BINDING.md | 3a91d08a1e09e708fd870100ebc59859a135822677ec4fc56d9c5629251228cc
C06 | sha | cl495_gates_1702/GATE_CL490_ANCHOR_STEP2.md | 7729629f57cfa6ce97891e20869d22bcbf46b02a1d243ec93f43b89ff7dbd52a
```
