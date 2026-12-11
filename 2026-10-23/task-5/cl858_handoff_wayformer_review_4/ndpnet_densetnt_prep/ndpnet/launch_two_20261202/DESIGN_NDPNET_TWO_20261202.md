# Design for the first two NDPNet WOMD training seeds

Tier 2 - A misidentified training run would cost several card-days and weaken the later within-checkpoint experiment. Bind inputs before launch and retain the last-epoch realization.
Action: none

## Question and resolution

The owner has selected seeds 20261006 and 20261007 in the existing sequence. Two separately initialized NDPNet predictors will supply the fixed checkpoints for the registered comparison of original and modified physical neighbour lists. The same center, clock, map and evaluation window will be retained within each later pair. Common response across independently published implementations would extend the evidence to the implementations actually examined. A difference across architectures could still involve their representations, losses or training populations. These two runs alone cannot establish a three-seed result or the value of a decision-time action selector. [C01][C02][N01]

Each seed traverses the same 387,903 distinct training pairs per epoch. The seed-specific physical order and initialization differ. Inputs span frames 0–20, with future supervision on 21–80 and one queried center plus at most 31 neighbours. All centers have the six-second endpoint. Loss masks retain observed intermediate steps. Evaluation membership remains independently defined. For each seed select the last scheduled epoch, without consulting a validation metric. A training loss or saved checkpoint supplies no observation of the registered 3-second intervention effect; its resolution and uncertainty belong to later paired scoring. [C01][C02][C03][C04][C05]

## Controls and interpretation

The completed data readback joins each training center to its physical identity. The real-scene deletion preserved the map, center and surviving IDs, and the live backward runs populated AdamW state. These observations check the input and optimization path. A later unchanged-list comparison is a negative control for paired scoring; the existing registered reordering and noise controls also remain in force. This launch reads training inputs only. Neither a nonzero training loss nor GPU utilization establishes a benefit from changing lists. [C01][C02][C05][C06]

| Later scientific reading | What the paper can say and what follows |
|---|---|
| Paired effects and usable gains appear in both trained realizations | Report each registered effect and its corresponding noise comparison for these realizations. [C01][N01] |
| Paired response appears but the decision-time rule does not realize the hindsight gain | Report sensitivity/headroom and the measured decision-time result separately. [C01][N01] |
| Estimates diverge or the registered comparison has insufficient resolution | Report both estimates and uncertainty, retain each realization, and restrict the claim accordingly. [C01][N01] |

The immediately observable engineering outcome is whether the requested checkpoints exist with the right identity and update count. This run makes no forecast about a future protected result and spends no evaluation access. The approved preparation estimates 90.2–116.8 GPU hours per seed, or 180.4–233.6 for the two serial seeds. Formal observations supersede the extrapolation. The active research release and launch gate govern this decision. [C01][C02][C07][C08][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\DELIVERY_NDPNET_FULL_WOMD_PREPARATION.md | 9bb091017181aa691d3607853adf5fd5a834037e38c73ac397f30c96553b0244
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | 3dbb22f3c601ccdb110c7421dd167b3ef7a6b9df2e6fe8867d21523f09e7262c
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\seed_windows_118.txt | e2af36c9a66f26de414a3761951585351c64e6c21bae49f54b821c1345cff99f
C07 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C08 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
N01 | nocode | Current owner authorization, reviewer judgement and scope of this training-only decision.
```
