# DESIGN: Wayformer Amendment 03, evaluation packing (batched formal ledger plus single-sample certificate) - one page

Tier 3 - if this is wrong we lose the clean registration of the packing clauses before the first Wayformer ledger, or register a check that cannot fail; recovered before the owner signs the exact bytes, since no Wayformer ledger exists and nothing here runs.
Action: none
Written 2026-11-29 23:42 by the CL779 reviewer (took over the CL722 line from handoff CL778 [C01]); skills release `T5\cl635_skills_release_active`. Draft under design: [C02]. Owner's rulings: 21:46 [C03], 21:52 [C04]. Sealed probabilities: kept in a separate folder, digest prefix f339d46c4571a092, path given after the review is back.

1. **Claim.** "Each registered Wayformer development reading differs between the formal batched forward and the per-action single-sample forward by at most b, and its reading relative to 0 and Delta is unchanged." Strongest clean version adds: "the best action is the same under both packings in X of N windows". It replaces the construction argument of the 09:58 ruling (single-sample removes packing as a rival) [C05] by a measured bound, as for AutoBot [C06].
2. **Rivals.** (i) A reading is an artefact of batch composition: separated by the strict two-direction range of each band end (amendment section 5). (ii) A Top-1 flip at a tie, not a packing defect: separated by the reach condition (section 3), which has no free parameter [C07]. (iii) The bound passes only because it is checked outward: separated by checking both directions, the gap the CL772 correction closed [C08][C09]. (iv) The bound itself is wrong for bands of the form estimate plus or minus q times se: the strict range includes the se and q terms [C08]. Not separated by this design: batch sizes other than 128 and 1 (stated in the paper's "may not write" column).
3. **Controls.** Positive (the check must be able to fail): a synthetic band whose upper end moves inward across 0 within its range must be reported as changed; a single-field perturbation of a stored certificate shard must be reported as different; narrowing the range to estimate plus or minus b must leave at least one perturbation outside on real day values (CL772 acceptance rows M2, M3, R2 [C08]). Negative: the certificate ledger rebuilt twice on the same card gives e = 0 on a fixed sample of windows.
4. **Resolution.** Unit: vehicle-day inside city strata, as registered for each band. The design does not estimate an effect; its resolution is the margin between each band end and 0 or Delta relative to the strict range. AutoBot: tightest margin 20.7 b; the strict range is 4.2 to 5.6 b when per-day bounds are even, 10 to 80 b or undefined when concentrated in one day [C09].
5. **Outcome table.** As in amendment section 6 (four rows, four different sentences; no two regions share a sentence). Probabilities sealed (digest above).
6. **Strongest construction.** Carries in both CL716 gaps found on AutoBot (outward-only check; end movement taken as at most b) [C09], and the CL715 tie case, where a single-sample pass did not remove a flip at an exact tie [C07]. The certificate uses stored gains and adds no label access.
7. **Cost.** Certificate ledger at single-sample rates: 16.6 h for three seeds on nuPlan development, by schedule addendum 01 [C10] (estimate from measured rates); the held-out certificate ledger is not costed (its forward count needs the 7b budget). No truth access beyond the registered ones; the bounds run on stored scores and day values.

**Choices that are mine, not ruled (for the owner's signature):** batch 128 within a window with the actual tail batch, matching the noise-control wording of v1.0 [C11] and the measured rate [C12]; section 7, the held-out certificate ledger before sealing, which the owner has not ruled (CL716 gave it as the next step on a clean AutoBot result [C06]); WOMD placed outside this amendment because v1.0 registers nuPlan only [C13], with the clauses to go into the WOMD module when it is signed.

```claims
C01 | sha | T5\cl778_cl722_handoff\HANDOFF_CL778_CL722_MTR_WAYFORMER_AFTER_BUILDS.md | 2d65f71377e6c05a4ebc62667cc512f8778d61bf940250d4a97f9f6e0ce76778
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r1.md | 5485e10d159067035b8f4591c503af38a05f3c03af2de64f36a6d3f0f2b92d3e
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2146_compression_routes_241_wayformer_cert.md | 7 | contains "Wayformer 评估请改成“批量前向加单样本证书”（与 AutoBot 同法）"
C04 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 3 | contains "证书用 CL772 改正后的两向严格范围；并列条款在账本建出来之前登记"
C05 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_0958_wayformer_single_sample_and_measurements.md | 3 | contains "从构造上消掉"
C06 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 34 | contains "7b 里另加一份留出集的单行前向账本，在封存之前建好"
C07 | sha | T5\cl775_cl715_close_rulings_2213\HANDOFF_CL775_PACKING_CLAUSES_WAYFORMER_MTR.md | da2f5033c28475e3124008f4daca6f8b86cbaf3f5ec6c37a971b048242423fc4
C08 | sha | T5\cl772_cl715_rulings_1936_supp02\DISPATCH_CL772_CL715_SUPP02_REBUILD_AND_BAND_BOUNDS_r2.md | 8db79d0dab2a5ebd2d3c13e2ca85c8f57b927d23048c4710028d8507de35f3df
C09 | sha | T5\cl772_cl715_rulings_1936_supp02\RULINGS_2026-11-29_1936_cl715_r2.md | 2773cd162d191fd58fe2dae19cdddde109882875315646419a23bcf2eea582f9
C10 | line | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_01_WAYFORMER_BATCHED_WITH_CERTIFICATE.md | 15 | contains "16.6 h"
C11 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "各用本种子账本 batch、实际尾批、不跨窗、不加陪同行"
C12 | line | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_B_20261129.md | 75 | contains "R5 Wayformer"
C13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 3 | contains "Wayformer（K=31）本次只登记 nuPlan"
```
