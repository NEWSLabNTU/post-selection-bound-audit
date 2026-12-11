# CL829 nuPlan three-seed preparation and attended A100 acceptance
Tier 1 - A mismatch would invalidate the repeatable target-card short comparison. Recover from the pinned source identities and retained short-run records.
Action: approve T5\cl858_handoff_wayformer_review_4\nuplan_142_short\materialize_landing.py

To the existing CL829 executor, under CL635 research-core. Use the prior attended short-run authorization and its engineering-recovery terms. Activate on the review record accepting all twenty CL722 batches on 142, the normal third Wayformer completion, and the assigned full GPU 1 available for this run. Verify its UUID, PCI address and MIG-disabled state against the card record at admission. No dependency on CL807 or CL788 completion. Spend only the existing CL829 attended short-run budget [C01][C02]. Leave formal launch to the existing WALK, EVIDENCE and cross-family decision. [C01][C02][C03][C04][N01]

## Inputs prepared now

Use the three PREPARED JSONs accompanying this dispatch. Derived from the CL829 v2 nuPlan drafts, each binds its own training and order seed, 20 source H5 identities, reference root IDs, 705832 records, source and extension hashes for 142, the common refitted anchors, its own frozen order, and the 142-to-PC replica route. Native formal settings are 40 epochs, microbatch 64, accumulation 4. Keep each seed's registered order. Install entry_r3 with the accompanying mtr_ordered_data.py in a task-owned copy; the sole loader edit selects the CL829 input view. PC readback matched every module digest in all three configs. [C05][C06][C07][C08][C09][C10][C11][C12][N01]

## Handoff at landing

1. Take nuplan_final_142_paths.tsv and its SHA from the accepted CL722 delivery. The table producer uses the actual receipt path for each payload, including retry copies. Use its actual accepted revision if the relay was revised. Keep the original landing immutable. Stage from 243 the three order files at the target mtr.order paths and cluster_v1/intention_A.pkl at the mtr.anchors path. Check each staged file against the corresponding prepared binding. The source orders are under membership_transport_retry_v1. Credit the existing membership and clustering evidence. [C06][C07][C13][N01]
2. On 142 run the following with a fresh attempt directory beneath /tmp3/thsxw_mtr_formal. The supplied script creates task-owned read-only-use aliases by hard link, preserving the canonical names 0.h5 and file_list.pkl even for a retry-named source. The loader opens these inputs for reading. The script emits the frozen root record with each landing receipt as its basis, per-seed projected membership, and three LANDED configuration drafts. It does not train. If a different filesystem prevents links, stage byte-identical private copies inside the same view, preserve the source, and use the prior engineering-recovery authority to adapt the materializer. [C02][C08][C14][N01]

    python3 -B materialize_landing.py ACCEPTED_TSV ACCEPTED_TSV_SHA PREPARED_DIRECTORY FRESH_ATTEMPT_DIRECTORY

3. Use the 06 LANDED bindings to derive the server_test configurations with the existing CL829 short-run assembly. Bind registration, actual 142 interpreter and imports, extension bytes, attempt IDs, output root, local test budget and actual PC receiver readiness. Use the 142 receiver and 142 entry's attached replica protocol for saved checkpoints. Keep compute budget and receipt handling explicit in the attempt record. Keep 07 and 08 LANDED drafts for formal preparation. Derive their formal application, budget, receiver and applicable lineage bindings at formal preparation, preserving their own seeds and orders. A pending formal application is independent of server_test. [C01][C05][C08][C15][C16][N01]

## Attended execution on GPU 1

Use the CL829 launcher and the assigned 142 environment with the assembled and hashed segment config. The normal segment invocation is below. Use its existing resume flow with the published checkpoint, run and root identity for S3. The formerly deployed WOMD path names, GPU UUID, acceptance outcomes and receiver credentials do not transfer. Use the same scientific comparisons and adapt host-specific assembly under the existing engineering authority. [C01][C02][C16][C17][C18][N01]

    BOUND_PYTHON -I -S -B entry/entry_launcher.py --mode segment --config SEGMENT_JSON --config-sha256 SEGMENT_SHA

| Existing item | nuPlan execution and disposition |
|---|---|
| S6 and S1 | Confirm attention v2. This dispatch adopts the previously fixed S1 numerical rule, including its zero cases, for the A100 before any nuPlan FP32 error read. Use the first full microbatch of 64 of nuPlan seed 06 and the local 142 operators. Apply the existing same-input forward and four-gradient independent FP64 comparison once. Reuse the prior double-precision fixture evidence. [C01][C18][C19][N01] |
| S2 | Same initial state and actual training microbatch, at least five native backwards, retain the first differing node and equal inputs. Follow the original attribution criterion. [C01][C18] |
| Independent starts and S3 | Bind the first 512 ordered examples, eight microbatches per epoch, two epochs. Compare reference A and B sample identities and order, initial model, unrounded losses and checkpoint components bitwise. Resume C at A's published epoch-1 boundary and compare the suffix and final checkpoint with uninterrupted A. [C01][C15][C18][N01] |
| S5 and timing | Native same-seed starts, ordered exposures and initial state, first divergence and parameter distance at the fixed endpoint. Record strict and non-strict step timing with the same input and actual co-tenancy. Timing and S5 distance remain descriptive. [C01][C18] |

Retain target command and config hashes, short-run outcomes, checkpoints and replica receipts, actual timings and any deviations. Return the three target-resolved configuration drafts with remaining formal-only fields identified. A scientific criterion failure is reported at its original threshold. Repair ordinary host/path/transport mistakes within scope, preserving earlier attempts. The session ends with the attended acceptance delivery. [C01][C02][N01]

Reading scope: CL829 r2, its resumed execution terms, actual nuPlan seed drafts, 243 membership and anchor records, 142 card record, landing-table producer, loader, launcher and WOMD short-run implementation as reuse evidence. Live target files, final landing acceptance, actual GPU execution, formal budget and release remain target or subsequent evidence. [N01]

SUPERSEDED-OK pc_archive_one.py The later siblings bind the 241 transport. The nuPlan configurations and replica protocol bind the 142 receiver. [C09][C16]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl858_handoff_wayformer_review_4
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
READ | 243 | /mnt/disk1/thsxw/mtr_formal_243/membership_transport_retry_v1
READ | 243 | /mnt/disk1/thsxw/mtr_formal_243/cluster_v1/intention_A.pkl
READ | 142 | /tmp3/thsxw_cl722_supp06_20261129
NOWRITE | 142 | /tmp3/thsxw_cl722_supp06_20261129
READ | 142 | /tmp3/thsxw_cl722_mtr_trial_20261128/src
READ | 142 | /home/thsxw/cl464
READ | 142 | /tmp3/thsxw_mtr_formal
WRITE | 142 | /tmp3/thsxw_mtr_formal
RUN | 142 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\materialize_landing.py
RUN | 142 | T5\cl829_mtr_formal_training_entry\exec\entry_r3\entry_launcher.py
```
```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\DISPATCH_CL829_RESUME_EXPERIMENTS.md | af01bb7f65b48ad38bbb1a90a99262c90ead704a1dc181e45dac521e631a5465
C03 | sha | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\terminal_evidence\REPORT_TERMINAL_EVIDENCE_r2.md | 6b86e10c35641c8ae4d626ab4e6c49f66f506dc098b2e3593b2aba87845d9050
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\formal_card1_142\card.json | 4cb4dbd87a60bce40a1e6d40e5e22399af92ac610e481f1066320d2ea3a92672
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_drafts_v2\DRAFT_MANIFEST.json | 559153da011358f918c66a9baedf71e71ca388e794dc180f6b7775307fb27095
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\records\nuplan_membership_completed_243\complete.json | dacd43f8364519de8e523c821d0ec30175559fd736b4ed3342f6a07084862bbe
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_CPU_CLUSTER.md | a050bb3b75120e07ddf3679a3674c25d1fc4676ea1f7147e7ed5c8b452b3fed7
C08 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\mtr_ordered_data.py | 1030aa74f788115ad897733349e283f27bb0b393592597b3b0d9c1fa1d0c0396
C09 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\MTR_NUPLAN_S20261006_PREPARED.json | d49cd1cd42512e10c9f49e10f04ccec1edeab74d007bad0699f2033dafafc82e
C10 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\MTR_NUPLAN_S20261007_PREPARED.json | a38939499b7594e5f68846f2c37124c18c0b74869b7c265c96cbd40169fa0fea
C11 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\MTR_NUPLAN_S20261008_PREPARED.json | e2d7ff648810c4f75eaa2258338f002ca11845d03f30a792d98b3289e2753d19
C12 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\243_r2_stdout.txt | a161fca59da8fed9c842325a7c41ed65a7a67ec5b05554549fcc650c5f17f42f
C13 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\validate_landing.py | 1e3e8b90185524b22e027a422778d5829f6333beb9a87853db0c6d68d33a3d5a
C14 | exec | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\materialize_landing.py | da73e52f71e03e5fdaae8c8de692070c96f8b24ffe26a41a842e9f3c9b8e3a59
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_womd_acceptance_241.py | 761ef7178f6e0dbab4b48e009bb5e48dcc5ed37750c68e36228373521629c731
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one.py | 295d1f9befccf5aef1abf0d59523e62965407cdda4b0e4040b02c979b61026f2
C17 | exec | T5\cl829_mtr_formal_training_entry\exec\entry_r3\entry_launcher.py | f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_241_SHORT_ACCEPTANCE.md | 91ad6833d79be76991b62b3e54e41f3d6c34911c0f8225290ef88d4b4ef2b0d8
C19 | sha | T5\cl858_handoff_wayformer_review_4\s1_review\SUPPLEMENT_CL829_S1_MINIMAL_FINAL.md | 1f33e645dd174ebed3a61c1f61c3c52bd299d494a4f3986cfad94e9bf715d04f
N01 | nocode | Scope, adopted short-segment design and execution routing.
```
