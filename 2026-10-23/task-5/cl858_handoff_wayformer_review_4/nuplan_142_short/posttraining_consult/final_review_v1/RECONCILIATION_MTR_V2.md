# MTR v2 local reconciliation against the final review
Tier 1 - An incomplete revision would misstate the scientific signature scope. This record checks the revision before the exact-text signature decision.
Action: none

**Disposition.** Accept the executor's revision for A and B. The preserved v1, candidate v2 and change list match their reported digests. Candidate and change list each have a matching PASS receipt. Compared the actual v1-to-v2 changes with the adjudication. No further author revision is requested. The external reviews covered v1; this is the local revision review. [C01][C02][C03][C04][N01]

**A.** Sections 8.6.1 and 8.6.5 keep the three-seed native scale, distinguish an F3 failure from an unavailable input, and retain independently available per-fit readings subject to their original interpretation limits. Missing scale leaves the policy lock in place. B10 now identifies seed 07 and every replacement on the bound timing list. [C01][C03]

**B.** Annex W defines the action and output imports, three designated final epoch-40 checkpoints, the WOMD content-preserving slot-order comparison, covered packing comparisons and per-seed access boundary. The order comparison matches CL197 section 3A. W.5 and section 11 agree on the effect of signature B. The extra nuPlan B4 scalar stays within A. B establishes local-fitting scientific estimands independently of signature A. [C01][C03][C05]

**Disclosure and custody.** Section 12 supplies distinct A and B signing declarations. Blank fields are pending declarations. Complete them in the respective signature records, without editing the candidate. No external transmission of v2, signature, label read or server operation took place during this reconciliation. [C01][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/CHANGES_MTR_SIGNATURE_CANDIDATE_v2.md | 2b979742bfe23a7351577abf5b7d33565f8456f4c75e3e04fc534ffcc30613c4
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/final_review_v1/FINAL_REVIEW_MTR_V1.md | ff3cffbc316beb0ae68a089bc5b337e482efb25f9cbf33dea457cad8b9c36195
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v1.md | 738671fcaaeb8500ce005cd26d3d2810a354e40ee40211ff66c94e176aa320d7
C05 | line | cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md | 38 | contains "内容不变，只变槽位"
N01 | nocode | Local scientific judgement and scope of review.
```
