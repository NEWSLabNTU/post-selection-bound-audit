# DenseTNT WOMD training for the paired neighbour-list experiment

Tier 2 - Two serial realizations consume about seven GPU-days. Preserve the configuration and the final epoch for each seed.
Action: none

The paper asks whether a physical neighbour-list intervention changes the fixed model's own top-ranked ego trajectory over three seconds and whether action selection at decision time realizes any hindsight gain. DenseTNT supplies an independently implemented goal-scoring predictor. Training both new models on the same 387,903 centers removes a training-population difference between these two models. Comparison against the older three models retains that possible explanation. Architecture, objective and representation also vary between models. [C01][C02][C04]

Train seeds 20261006 and 20261007 separately using their respective physical orders. Keep frames 0–20, the original centre plus up to 31 neighbours, supervision over frames 21–80 and the real six-second endpoint for goal scoring. Retain epoch 30 for each run regardless of training loss. Pairing, physical-ID checks and the unchanged-list and noise controls apply at later scoring. A checkpoint establishes a trained realization. A loss decrease cannot establish a neighbour-list effect. [C01][C02][C03][N01]

Concordant paired estimates would extend the observation to the tested DenseTNT realizations. If hindsight gains are present without decision-time gains, report the two separately. Mixed or unresolved estimates are reported per seed with their uncertainty. Neither this launch nor its completion observes an evaluation outcome. Cost is projected at 88.2 hours per seed, about 176.4 hours for both, before full-data and shared-host variation. The current owner request determines the two-seed scope and serial GPU assignment. [C01][C02][C05][C06][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\DELIVERY_DENSETNT_COMPLETE_DATA_AND_SEED_MEMORY.md | 340638392542a612c831133f3799dc1e39a41e813c0cd9aa42c7104ced9014a8
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_total.json | 1bda1af5577bb0bbea7195f9654461aa4d4c64faab8e059f50176cd4533ecd29
C05 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C06 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
N01 | nocode | Current owner authorization, scientific interpretation and cost estimate.
```
