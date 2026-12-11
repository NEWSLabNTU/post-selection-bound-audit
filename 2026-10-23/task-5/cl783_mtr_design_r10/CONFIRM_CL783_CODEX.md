REVISE

# CL783 confirmation of MTR design r10_r6

The dispatch, gate record and both design revisions matched their specified SHA-256 values. This review applies to `DESIGN_MTR_THIRD_MODEL_20261130_r10_r6.md` (D), SHA-256 `18181dd506a100ac60da8fe9dce4ab3482ab27eea50559275586e30c17f2fcce`. Eight prior MUST items and the NIT are resolved. One prior MUST is partly resolved, and the diff makes one provenance statement false.

| Prior item | Verdict | Evidence in r6 |
|---|---|---|
| 1. Changed-batch acceptance | RESOLVED | D:131 and D:298 explicitly replace S4(b)'s identical-index condition for packing comparisons. A Top-1 flip alone is counted. The investigation and coordinate thresholds, integrity checks and failure disposition still apply. |
| 2. Headroom and scope of exact comparison | PARTLY | D:156 and D:183 withdraw the tens-of-millimetres claim. D:181 distinguishes ranking replacements from comparing them with abstention. D:211 correctly excludes noise controls and non-ego readings, but D:156 still promises an exact comparison for “每个登记读数”. See the remaining MUST below. |
| 3. Exact tie | RESOLVED | D:166 defers to D:294. A unique maximum requires trajectory agreement. At a tie, the model may return a maximizing query, the ledger selects the lowest maximizing index, and the actual NMS identities and order are retained. |
| 4. Probability sum and storage | RESOLVED | D:167 recognizes that six scores can pass the tolerance when omitted mass is sufficiently small. D:293 and D:297 require the full query-ordered vector and trajectories, preserve the retained six for minADE@6, and weight ADE over all 64 without renormalisation. |
| 5. Missing state | RESOLVED | D:234 conditions cell 1 on both models having states. The newly cited `AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md:19–21` specifies the no-state exit and reporting of available values and reasons. D:228 preserves the separate theta1 sentence. |
| 6. Delta and identifiers (NIT) | RESOLVED | D:210 points to the binding definition at D:287, identifies the Wayformer reading identifiers and assigns the MTR correspondence table to the later plan at D:261. |
| 7. WOMD evaluation inputs and checks | RESOLVED | D:125 distinguishes the predecessor cache from MTR's future-free cache and places synthetic fields in memory. D:131 separates synthetic independence from changed packing. D:143 retires the relocation proposal and binds the evaluation shards to host 241. D:310 places the checks before ledger construction. |
| 8. Checkpoint evidence | RESOLVED | D:243 agrees with D:130. Run designation and retention arrangements precede launch. Per-tensor digests and the two copies are made at checkpoint publication. |
| 9. Accumulation tail | RESOLVED | D:306 specifies 256 samples per complete accumulation group, assigns the tail behavior to the trainer and requires its disclosure. BatchNorm uses micro-batch statistics, and the estimated effect remains identified as an inference. |
| 10. Crosswalk provenance | RESOLVED | D:309 attributes the splitting rule to UniTraj MTR, consistent with `RULINGS_2026-11-28_1546_three_items.md:23`. |

## Corrections before signature

- **Remaining MUST from item 2.** D:156 still includes every registered reading in the exact comparison. Take a registered noise-control reading. D:156 promises a two-packing result for it, while D:211 and D:283 explicitly exclude it. Replace “每个登记读数实测比较” with “对第 10 节第 5A 节适用范围内的读数作两种装批的实测比较”, or simply “对修订 03 第 5A 节覆盖的读数作实测比较”. The scientific scope is already specified in D:283.
- **New MUST on revision provenance.** D:5 describes section 10 as the r5 insert with only its amendment binding changed and the remaining wording verbatim. D:275 identifies two further substantive edits, and the r5-to-r6 diff at D:294 and D:298 shows both. For example, r6 allows the model's returned winner at an exact tie to differ from the ledger's lowest maximizing query. A reader using the stated verbatim provenance would miss the applicable acceptance rule. Update D:5 to identify the tie and S4(b) revisions, and qualify the claim about unchanged r9 prose to account for the r6 edits to sections 5 and 7. The operative rules at D:294 and D:298 resolve the prior findings.

Both corrections can be made in the design text using the existing evidence.
