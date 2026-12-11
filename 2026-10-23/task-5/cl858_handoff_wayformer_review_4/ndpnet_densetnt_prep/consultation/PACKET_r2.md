# External scientific consultation on two WOMD object-list experiments

Tier 1 - An unsuitable recommendation could confound the comparison. Design review precedes a full build.
Action: none

We seek independent scientific advice for two additional trajectory predictors. No launch or implementation is requested. Give your own preferred design, the strongest competing choice and what evidence could reverse your preference. The source appendix supplies implementation and experimental facts [C09].

## Research question

Given a fixed object budget, how much does selecting or perturbing the input object list change a trained predictor's ego trajectory? How much of a hindsight improvement is available to a strategy using information at decision time, and what do the noise and mechanism comparisons explain? An existing line uses AutoBot. Wayformer and MTR share UniTraj infrastructure. The two new WOMD lines probe the possibility that previous observations depend on that shared implementation or representation. AutoBot is the primary confirmatory study. Per-model and per-realization evidence is reported side by side. Existing findings about placebo futures, modes or usable value on AutoBot development data do not establish those findings on the two proposed models. The roadmap includes noise controls, mechanisms and second-round analyses in their registered scope. The present decision concerns training and construction. [C01][C02]

## Scope already settled

The two new lines start on WOMD and train from scratch. Model candidates are the public NDPNet implementation and the WOMD pure-vector DenseTNT path in M2I. The M2I released marginal predictor with a raster branch is a distinct configuration. Preserve the published NDPNet choice of no heading output head, both consistency terms enabled, weights 0.5 and 0.1. A checkpoint inspection already supported the switches. Formal benchmark reproduction and testing these implementations under a common intervention are different possible claims. [C01][C03]

Previous training targets are individual physical vehicles in a common membership list. Evaluation targets the self-driving vehicle. Three registered seed orders exist. AutoBot uses a budget of 14 non-center objects, Wayformer and MTR use 31. The owner's numerical ruling for MTR named MTR. A review suggestion about batch size one for DenseTNT has not been adopted as an owner setting. The consulted records leave the two new lines' specific histories, target policy adaptations, future horizons, budgets, eligibility and recipes open. [C01][C04][C05]

The original research brief specifies three seeds, the same set of training records, a fixed per-model roster of nearest neighbors, deletion, exchange with an outside candidate, a within-roster order intervention, and ego Top-1 ADE at 10 Hz from +0.1 to +3.0 seconds. Native unbounded context could serve as an alternative scientific comparison but would change that brief. The legacy evaluation roster retains tracks visible at least once in the previous 21 frames including the anchor, assigns an anchor-invalid track a large sorting distance, and uses the native argsort without an explicit numerical-ID tie key. Which IDs were seen by the encoder can differ from which were selected by that roster. [C06][C07][C08]

## Questions

1. Define the quantity each new study would estimate. Which aspects of time, subject, observations, eligible actions, training exposure and native predictor must match to answer it? Distinguish claims about the implementation, the data path, and a wider architecture family. Explain what would remain unidentified.
2. Choose an anchor, history and training horizon for each model. Discuss same-clock and native-clock constructions, supervision of partial tracks, assessment over the common 30-frame future, and selection on future validity. Give raw coordinates and justify the choice. Explain whether you would align, retain or modify native target, score and loss definitions. Consider impacts on the meaning of Top-1, not just the availability of trajectory outputs.
3. Define the training and evaluation roster, budget, ranking, ties and interventions. Discuss a common budget, a model-specific fixed budget and native context where appropriate. Explain the consequences of the eligibility window and distinguish deletion with fixed survivors from replacement. Interpret the supplied counts within their source population [C09]. State what constitutes a comparable cross-model action or readout under your design. [C01]
4. Recommend a training recipe and checkpoint rule for each line under three seeds. Explain how to handle membership, per-loss denominators, padding/batch context, native map/scores and the distinction between training and evaluation. Identify what can be decided from existing evidence, which training-only measurements would change a decision, and which recommendations can be dropped without changing the paper. Include a concise decision table with evidentiary limitations. Do not infer local feasibility or runtime from other architectures.

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt\HANDOFF_NDPNET_DENSETNT_WOMD.md | 088bce79ef151f133e73a28b7eb14c8b525fd76cccd53e013d65e5d16d6d8f94
C02 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照"
C03 | sha | T5\cl669_gate_three_deliveries\GATE_CL669_THREE_DELIVERIES_r2.md | daae739c0acbef0b15216f1a0b9fc84f975db8b52162ed7282ec5b7075a08758
C04 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 5 | contains "槽数：31"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 17 | contains "20261006, 20261007, 20261008"
C06 | line | T5\cl649_three_model_tech_survey\DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md | 15 | contains "同一批训练记录，三颗种子"
C07 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 87 | contains "distance[~masks[:,-1]]=1e10"
C08 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 88 | contains "order=np.argsort(distance)"
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\APPENDIX_r2.md | 028c3928096e9c00b83fc8d7acefe8a63f41c998724d1d7331cfb7647609dab1
```
