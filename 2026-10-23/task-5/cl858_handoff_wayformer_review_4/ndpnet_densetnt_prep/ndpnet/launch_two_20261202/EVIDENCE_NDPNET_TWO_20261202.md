# Evidence inventory for the first two NDPNet seeds

Tier 2 - Losing launch identity or overwriting final artifacts would undermine later paired evaluation. Retain process evidence and terminal checkpoint provenance for each seed.
Action: none

| Needed by | Evidence and producer | When retained and compared |
|---|---|---|
| Physical input and order | Full build receipt records the 100 store hashes and reconciles physical identity. Final seed order files, cohort receipt and training_config record each order separately. | Prepared ahead of both seeds; the launch compares source bytes and the trainer captures the actual order digest. These facts remain available on 118. [C02][C03][C05][C09] |
| Model and causal unit | Prepared entry and data reader select one target and preserve the actual actor roster. The same fixed checkpoint will later provide both predictions within each action comparison. | Scientific review and exact code digests predate this release. We keep the chosen training run even if a later measured effect is small. [C01][C02][C03][C04] |
| Physical launch | GPU UUID, card occupancy, process command, supervisor/child PIDs and stdout identify the attempt. Training configuration binds seed, order, 32 epochs and batch settings. | Live inventory precedes spend; verify formal first update against a real child PID and AdamW parameter state. Seed 07 remains queued until it has a child and update of its own. [C03][C09][C10] |
| Progress, resource peak and restoration | The optimizer post-hook prints the actual step for the first update and at intervals. Epoch/fit-end records retain cumulative allocated and reserved bytes with update number. Lightning saves optimizer and scheduler state in last.ckpt. | Read after the first update and at epoch boundaries. Earlier short-window values describe those windows; the formal journal supplies the realized peaks. [C02][C03][C06][C10] |
| Final checkpoint for scoring | The published fixed output is epoch32.ckpt. The serial parent reopens both this file and last.ckpt, reconciles seed scope, optimizer step and epoch metadata, then logs SEED_COMPLETE. | Completion of each seed is separately auditable. Future evaluation needs its own decision and will consume the fixed checkpoint. Initial-weight tensor dumps and training-time intervention scores are outside the governing study. [C01][C02][C03][C10][C11] |

Verified source roles include the accepted design, full data producer readback, loader, trainer, optimizer callback, previous high-load evidence and the launch-specific checkpoint path. No protected evaluation labels or sealed judgments were used. [C01][C02][C07][C08][N01]

Both serialized checkpoints from the reduced-membership run stored epoch 32 and their observed terminal optimizer step. Direct readback also showed the actual first AdamW step and the fit-end CUDA journal. The original transition predicate had required epoch 31 for last.ckpt. The corrected predicate uses the observed Lightning format for both files and independently checks the update count. Per-seed outputs are disjoint. At full scale the first seed must complete 32 epochs with 387,904 updates before the second is passed to the trainer. [C02][C10][C11][C12]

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
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\prelaunch_live_118.txt | 89a4018e644c9c3da41d5587fce2177fcc3dcd2ccad6180311968f9c3b05e726
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\prepare_launcher_118_r2.sh | ced8652389c02e1df73517bed169dc0c43f47eb0c804bdf53292b6cb9a378016
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\checkpoint_trial_118.sh | 86388cb14522a8a619d622d6ab04e45b640bdbb813088097ea69f8dee60b0bc4
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\read_checkpoint_trial_118.txt | c0d45ec248b230e351bd7376823af1b722b5c50953de77ba16108896df64b494
```
