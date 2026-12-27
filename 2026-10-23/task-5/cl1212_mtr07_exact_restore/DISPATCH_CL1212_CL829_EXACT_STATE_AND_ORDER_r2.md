# CL1212 | CL829 MTR nuPlan 07 two exact restore checks, advisory losses [C01][C02]
Tier 1 - Local synthetic evidence only. An incorrect draft is replaceable before deployment.
Action: none

科研（9） · 2026-12-14 21:37 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

The owner replaces the correctness and loss conditions in CL1207 r4 [C01][C02][C03]. Use research-core and research-analysis. Prepare new standalone review sources locally in cl1212_exact. Preserve earlier bytes. The sole execution exception is a local CPU synthetic checkpoint test of the two exact checks below, explicitly requested by the owner [C01]. No production entry edits, actual checkpoints, logs, samples, truth, server, GPU, deployment, training, stop, restart, card handoff or registration change. No live approval or release [C01][C12][C13][N01].

1. Compare exact per-component SHA-256 from an independently loaded checkpoint with the resumed process after restoration, before first use. Cover model parameters and buffers, ordered optimizer groups, mapped per-parameter slots and counters, LR scheduler and progress, per-group LR, AMP state or positive evidence of inactive 32-true precision, Python, NumPy, Torch CPU, each visible CUDA generator and loader generator [C01][C04][C05][C06][C08]. Match loader generator immediately after restore before iterator creation, remaining RNG immediately after global restore before use. No RNG draws or setter calls by the verifier. No model, trainer or sampler mutation. Missing or unequal components must stop and report. Do not compare a dictionary with its own copy [C01][C04][C14][C15][C16][N01].
2. Compare the first five natural microbatches of cl89_sample_indices, in order before each batch is used, with the uninterrupted next epoch under the bound no-shuffle 07 plan and manifest identity [C01][C06][C07][C08][C11][C17][N01]. Use the same five as the loss window. No iterating ahead or drawing from a live sampler. Reject wrong epoch, order, missing batch or identifier immediately [C01][C06][C07][C08][C11][C17][N01].
3. Separately revise loss source only. Never execute, test, import or compile it. Retain only the two original statistics [C01][C09][C10]. A and B are the last and first five microbatch losses. S is the median of the five absolute losses in A, not their first differences. Keep limits unapproved pending Codex review and owner decision. Only report a loss warning or an unassessable screen, never stop or gate a batch on loss [C01][N01]. No third statistic. Keep exact checks independent [C01][C09][C10][N01].

Before synthetic execution, record hashes of the sources, fixture generator and two-property plan, with one matching case and single-field mismatches verifying the stated checks and read-only behavior. Exercise only exact checks with synthetic checkpoints, no loss import [C01][N01]. Distinguish simulated CUDA bytes from real CUDA. Return plan, pre-run hashes, actual receipts and source paths with SHA-256 in a single block, plus precise hooks and remaining gaps. Stop and report on scope conflict or inability to compare without changing state. Preserve failures, fix ordinary engineering issues within scope and document them [C01][C04][C06][C12][N01].

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline
READ | pc | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142
READ | pc | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume
READ | pc | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json
READ | pc | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md
READ | pc | T5\cl1207_mtr07_resume_equivalence_142
READ | pc | T5\cl1211_mtr07_offline_gate
READ | pc | T5\cl1212_mtr07_exact_restore
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\*
```

```claims
C01 | sha | T5\cl1212_mtr07_exact_restore\OWNER_CL1212.txt | 9a0b32457008edee2ebbcdc27948d6328790f52f3e8a0b36369374e4d4d21f71
C02 | sha | T5\cl1211_mtr07_offline_gate\GATE_CL1211_AND_SIGN_CL1207_MTR07_r4.md | 937418205acf52cd36646b7867ca86e6cd60c3473d2c550a1bd704c48fb2ec33
C03 | sha | T5\cl1211_mtr07_offline_gate\CLAIMS_GATE_CL1211_AND_SIGN_CL1207_MTR07_r4.txt | 671f3409841c26a07a54f95c24b4ef2a4a9069cac493dd3a264f784295c11267
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1211_loss_proposal\loss_guard.py | b149be42b0e2c6ff78fddc9fc11e77637f420ec7941136208a8718c87d4a73bc
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1211_loss_proposal\PROPOSAL_CL1211.txt | dd244b8d1d002b8d201b21b16b1d4cf8fde9ddc722add866cd8f5e610f63b98b
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md | 1a4574efca98eef111c82618ac7e314fbe6a5a3a692071cec521023a1289e340
C12 | sha | T5\cl1207_mtr07_resume_equivalence_142\RECORD_CL1207A_CONDITIONS_AND_COVERAGE_r2.md | 3dff271479333cde7ddd0f016371fa7ee7c28617dcf5cab98f10228f8dacb107
C13 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
