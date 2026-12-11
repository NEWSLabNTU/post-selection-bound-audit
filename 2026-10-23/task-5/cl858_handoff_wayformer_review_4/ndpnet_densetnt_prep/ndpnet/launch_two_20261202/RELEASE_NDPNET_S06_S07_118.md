# Release of two NDPNet WOMD training seeds on server 118

Tier 2 - A wrong job would spend up to about ten GPU-days across the two seeds. Bind the reviewed entry and physical data, start the first formal job, then transfer the card at verified completion.
Action: launch T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh

The owner's instruction authorizes the first two NDPNet seeds, 20261006 then 20261007, serially on 118 GPU 0. The scientific decision, launch walk, evidence inventory and checkpoint exercise are accepted. At the prelaunch observation the card used 55 MiB, and 43.34 GB were available on the checkpoint volume. The launcher checks card occupancy again immediately before spawning. Execute once; if an existing run is found, inspect its recorded identity. [C01][C02][C09][C13][C14][C15][C16][C17][N01]

Both seeds read the 100 local databases and 387,903 centers, use their own approved order, train 32 epochs with the prepared model, two workers, physical batch 8 and accumulation 4. Both order files and all 100 stores must match the accepted build before seed 06 starts. The trainer's first stateful optimizer update, the exact configuration and the live child PID establish startup. Terminal success for each seed requires the normal exit, fit-end record and both reopenable checkpoints with epoch 32 and the full optimizer count. A failed process stops the serial chain. Recovery can be decided from the original logs and the last good checkpoint for the same seed. The authorized outputs are the two formal runs and their logs. [C02][C03][C05][C09][C10][C13][C17][N01]

Use the established PC SSH transport to execute the bound launch script; then inspect both supervisor state and the first AdamW update. Preserve the console receipt locally. The output root is /home/thsxw/ndpnet_womd_prep_20261202/formal_06_07. There is no protected scoring or change to another training line in this release. The documented two-seed cost range is an extrapolation, not a time limit. [C02][C09][C13][C14][C15][C16][C17][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\launch_two_20261202
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records
READ | 118 | /home/thsxw/ndpnet_womd_prep_20261202
NOWRITE | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
READ | 118 | /mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
NOWRITE | 118 | /mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
READ | 118 | /home/thsxw/cl820
WRITE | 118 | /home/thsxw/ndpnet_womd_prep_20261202/formal_06_07
WRITE | 118 | /home/thsxw/ndpnet_womd_prep_20261202/cache
WRITE | 118 | /home/thsxw/ndpnet_womd_prep_20261202/tmp
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\status_118_r2.sh
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\DELIVERY_NDPNET_FULL_WOMD_PREPARATION.md | 9bb091017181aa691d3607853adf5fd5a834037e38c73ac397f30c96553b0244
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | 3dbb22f3c601ccdb110c7421dd167b3ef7a6b9df2e6fe8867d21523f09e7262c
N01 | nocode | Current owner authorization, reviewer judgement and scope of this training-only decision.
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\prelaunch_live_118.txt | 89a4018e644c9c3da41d5587fce2177fcc3dcd2ccad6180311968f9c3b05e726
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\prepare_launcher_118_r2.sh | ced8652389c02e1df73517bed169dc0c43f47eb0c804bdf53292b6cb9a378016
C13 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh | 6e7fb2f587697b356d6c36f97e5b28fadf69f6a9dcd61ce87ff6b8cd67b2f1f9
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\launch_two_20261202\DESIGN_NDPNET_TWO_20261202.md | abe650a4fcb3d9984ac70dc4c3270abbc3521d91df35c1501a42c0c5c539717b
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\launch_two_20261202\WALK_NDPNET_TWO_20261202_r2.md | d1a9a4dcd9fccddcdb774ca2a5064073c63a28487dc4893498065236d55af0a9
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\launch_two_20261202\EVIDENCE_NDPNET_TWO_20261202.md | f4283805c84bc126b79c4c7af247708323184e0be985897c5e5ecf7193a6529b
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\checkpoint_trial_118_r2.txt | 43b42e360ef5eae79c8a94da71c9ccbc7735b997377dafc858b373aa294f8eaf
```
