# Acceptance of the nuPlan A100 short run
Tier 1 - Incorrect attribution would carry an unsupported reproducibility claim into training. The recorded short-run comparisons and custody records permit review.
Action: none

Decision under CL635 research-core. Accept the attended seed 20261006 short run on 142 GPU 1 under the landed nuPlan inputs. Credit S6, S1, S2, independent starts and S3 for the tested card, entry and input prefix. Retain S5 and timings as descriptions. S4 remains at evaluation before development scoring. [C01][C02][N01]

All twenty report bindings matched. All eight launch records had successful return codes and matched the saved request and configuration digests. The S1/S2 loaders explicitly use the first 64 examples. Across 24 paired forwards the recorded outputs matched, all 96 native/reference gradient summaries had zero failing elements, and the maximum saved absolute-error/budget ratio recomputed to 0.49926203. Four native repeats against the first observed the same first differing value-backward node (3081). This supports the tested reference and locates the observed native divergence. [C01][C02][C03][C04][N01]

The A/B comparator records equal initial state, exposures, losses and checkpoint components for epochs one and two. The published-parent C comparison matches all eight suffix records and the final checkpoint. The native endpoint comparison covers 719 parameter tensors. Native A/B and non-strict exposure records each traverse indices 0 through 511 in both epochs. The strict and non-strict timing rows give means of 814.61 and 755.02 ms per microbatch. These shared-host measurements describe the short prefix. [C01][C02][N01]

All eleven PC receipt and sidecar hashes matched their index and the receipts recorded equal tensors and file identities. Stored payload lengths summed to 8623981567 bytes. This review used the existing receiver evidence, without deserializing all checkpoints or recomputing all gradients. The target closeout records card release at that observation. [C01][C02][N01]

The direct staging SSH/SCP route is a recorded process deviation. Target hash readback, source identity and the executed launch/config bindings support accepting these short results. Preserve the deviation and use the named route in the next stage. The segment-only read adaptation covered the roots actually sampled; retain the full formal entry in the landed drafts. [C01][C02][C05][N01]

## Formal preparation

Use each LANDED config as the basis for its own seed. The three order files and common anchor matched their individual config digests; each config binds twenty roots and 705832 records. Prepare seed 06 first: bind its formal registration, application, budgets/reserves and actual receiver readiness; resolve the full formal application on 142 and provide the WALK and EVIDENCE for the launch decision. Complete the follow-up lineage fields for 07 and 08 from the actual 06 lineage. Retain the approved two-host checkpoint policy. No repeated short GPU experiment is needed for this finding. [C01][C06][N01]

For sizing, the largest of the eleven short checkpoints was 783998557 bytes. At that size forty archived epochs would consume 31359942280 bytes per seed in payload alone. Base the actual PC reservation on current shared free space, other committed archives, receiver floor and transfer overhead. Treat this arithmetic as a planning estimate. [C02][N01]

```claims
C01 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/DELIVERY_CL829_NUPLAN_142_SHORT.md | 515d97799e80ac85bc1bc51a0aa332e6fa06ef0c5966d5ce89bad5ed4a8387a3
C02 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/short_results.json | 10ef13b564680ccc749d14e3c53174f6f79f6e9017e0f9806bd8d92a02eaeb94
C03 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s1/observed/s1_minimal/comparisons.jsonl | 8b001f14365345b39d92a34ecf1c9880c368cc7f5ca23e61b11e6fbdf0884211
C04 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s2/observed/stdout.log | 8ca1b4aa85a8e47aa449a60b3d387019dc6be8730235c1042ff22dd30ae6ae6e
C05 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/short_runtime.diff | ecf45a794ec2e300e167ff036f162bd4f0c05979aaa4cf7b7c7d8db3e0e5ebed
C06 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/formal_fields.json | aeded8a2cea4ceddc4df555f880a132dd60e8138dd8104796ed46f7c24e99e00
N01 | nocode | Reviewer scope, disposition and planning estimate.
```
