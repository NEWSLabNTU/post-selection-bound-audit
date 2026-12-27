# CL1207A | Standalone synthetic state check [N01]
Tier 1 - Seconds of computation on spare memory. On disagreement leave the scheduling exception inactive.
Action: run T5\cl1207_mtr07_resume_equivalence_142\rng241.sh

科研（9） · 2026-12-14 21:01 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
The 11 CPU checks did not execute the CUDA branch [C09][C10]. The owner requires its verification. Registration fixes 32-true with no active scaler [C07]. Use the identical capture and restore functions from both checkpoint modules and save only a synthetic in-memory stream [C01][C02][C13][C14]. Compare exact GPU state, next draws for each source, disabled scaler state and a separate enabled scaler's saved state and next growth step [C01][C02][C07][C12][N01].

Run once supervised now on 241 GPU1, whose 08 process was waiting for assignments. Require at least 16384 MiB free and no row assignment. This tiny synchronous probe changes no files on the hosts, uses no real data or job control and proves no full-model equivalence. No claim on GPU0 or 142. Stop on refusal or failure [C08][C11][C12][N01].

```access
READ | pc | T5\cl1207_mtr07_resume_equivalence_142
READ | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN | 241 | T5\cl1207_mtr07_resume_equivalence_142\rng241.sh
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/ROWS_S08.json
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_determinism.py | 54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f
C04 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C05 | sha | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | f303b76e33f695aa9ba76ea797eef8adbed84989bf7b9bcb649eefdcf786b2da
C06 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C08 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C09 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2869_10.2.15.142\stdout.txt | 9b4e0509a06dcde863325f599aeb2a387333e799bcb1d0c89bacfe0b3e134561
C10 | sha | T5\cl1207_mtr07_resume_equivalence_142\test07.py | fe624e0153fec6288cf73ccbbebb6ed212920554764019d005f91fc70465b787
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8964_10.4.42.241\stdout.txt | 7ed2c8655d26bfe41737b08999ba408b484d4dc1d5ac81076f69bc957f7d820e
C12 | exec | T5\cl1207_mtr07_resume_equivalence_142\rng241.sh | 0785c004c259df8c65a82048e5029af6790b73392c00bf70636ec12c8d583dc3
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C13 | line | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | 15 | contains "真实 CUDA"
C14 | plan | CL1207A.RNG-State-Roundtrip
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
