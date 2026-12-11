# MTR post-training preparation | scientific reading map
Tier 1 - An incorrect interpretation would waste checkpoint analysis and overstate the paper's evidence. The model-specific registration remains a separate deliverable.
Action: none

## Paper question

With a frozen predictor and a fixed budget of surrounding agents, how much error can be removed by choosing the context after seeing the future, and how much can a rule using information available at prediction time actually recover? Estimate both quantities on the same windows. A positive per-window maximum is compatible with an uninformative selector. AutoBot carries the confirmatory claim. Self-trained UniTraj MTR is the third model and a secondary replication under a budget of 31 surrounding agents. Compare registered readings side by side on matched windows; report disagreement at the affected model, dataset and endpoint. [C01][C03][C04][C05][C06]

## Output map to prepare before model labels

| Question | Quantity to report | Interpretation |
|---|---|---|
| How much hindsight headroom is there? | Native Top-1 ADE and the paired gain from the best legal action in each window. Show the registered same-search-budget noise and retest readings alongside it. | A large maximum establishes opportunity in this action set. Searching many perturbations can also produce a large maximum. [C01][C03][C05] |
| Can the model's own selector realize it? | Refit the registered policies on MTR's development folds. Report deletion gain, deletion beyond matched random deletion, replacement beyond the same outgoing agent's average replacement, and replacement beyond deleting that agent. Show each seed, the three-system mean, interval width and the model's own positive-control outcome. | Read interval positions against zero and Delta_MTR. A wide interval leaves a useful gain unresolved. Apply the registered downgrade if the policy positive control fails. [C01][C03] |
| What transfers to held-out windows? | Carry frozen development fits to the separate held-out stage. Primary N6 minus C-med isolates the one-forward rule's gain above calibration. Key secondary S minus N6 isolates the further gain from selection. Read both registered bands against zero and Delta. | Credit selection for the incremental contrast. The dev-fitted rule's held-out reading supplies distinct evidence. [C01][C03][C04][C05] |
| What explains the pattern? | Pair outgoing-agent deletion with incoming-agent replacement, inspect additivity and the registered projection/sign readings. Compare query switches with within-query trajectory movement, and the registered cross-seed action/selector readings. | Report how predictions and action rankings change for these checkpoints. Association and numerical sensitivity limit causal attribution. [C01][C03][C04] |

## Preparation order

1. Draft MTR's item-by-item secondary replication plan by mapping the Wayformer rows to MTR. Start from the four rows above; attach each endpoint's dataset, window support, comparison, unit, uncertainty and permitted sentence. Complete design section 8.6 with the held-out two-endpoint and noise-control outcome branches; resolve deletion/replacement slot semantics and the final-epoch checkpoint clause from the governing decisions. Obtain the specified freeze before the first MTR label. Keep nuPlan dev, held-out and WOMD scope distinct. [C01][C02][C03][C04]
2. Specify the prediction record now. For each seed, window and action carry the checkpoint identity, 64 query identities, trajectories and probabilities, six retained NMS identities and order, and the registered Top-1 tie rule. Top-1 uses the largest probability, then lowest query index at an exact tie; minADE@6 uses the retained six; probability-weighted ADE uses all 64 probabilities. Reuse the shared scoring/statistical definitions at their input boundary. On nuPlan dev use within-window batches of 128 and the single-sample certificate for the readings covered by section 10. The noise and non-ego readings have their own scope. [C01][C02]
3. At the first designated final checkpoint, bind its actual run lineage, epoch, source hash and archive receipts. Apply the outstanding evaluation-forward S4 and label-free MTR prediction route, including the existing future-field handling. Prepare the seed's formal and certificate predictions under the applicable access decision. Repeat per seed as checkpoints arrive. Training loss and earlier epoch performance do not select an evaluation checkpoint. [C01][C06]
4. With all three designated checkpoints and authorized development scoring, derive Delta_MTR from one percent of the mean of the three seed-specific day-equally-weighted native Top-1 ADE values [C01]. Record this before interpreting policy gains. nuPlan development has 40 vehicle-days and 2915 windows. Pair and resample at the registered level, refit each model's policies on its own gains, then carry the frozen selections to the separately released held-out analysis. WOMD follows its own population and registration. [C01][C03][C05]

## Claim boundary

The nuPlan development comparison with AutoBot is especially limited: all four AutoBot mean theta intervals include zero, so a comparison with defined intervals yields a position statement. A wholly positive MTR theta1 interval would still be called out by name. Three independent training runs support statements about these fitted systems; their intervals do not estimate the population of training seeds. A failed native usability criterion makes the affected checkpoint's headroom scientifically uninterpretable. The signed MTR packing and configuration clauses, proposed replication readings and eventual empirical findings have different status. [C01][C02][C03]

Research context read: Google Docs hypothesis ledger 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU (Nov 28 four evidence components; Dec 2 CL800 sensitivity disposition) and research journal 13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk (oracle headroom versus learnability; Nov 18 development/confirmation boundary; Nov 27 self-trained third-model decision). The CL800 observation concerns the existing policy pipeline's sensitivity; it supplies no MTR outcome. [N01]

```claims
C01 | sha | cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C02 | sha | cl783_mtr_design_r10/SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C03 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C04 | sha | cl699_rulings_1139_strengthening/RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C05 | sha | cl698_strengthening_cross_model/OPINION_CL698_STRENGTHENING.md | ea4aa2c5af97fdb173799a883d620b3b9933a7c6ae51f996a7df93417f0679d1
C06 | sha | cl829_mtr_formal_training_entry/DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
N01 | nocode | Documentary provenance and scope of interpretation.
```
