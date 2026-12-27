# CL1211 | CL829 MTR nuPlan 07 automatic loss comparison for owner review [C01][C11]
Tier 1 - Local proposal only. A false pass could conceal an invalid restart. No execution.
Action: read-only

科研（9） · 2026-12-14 21:29 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

To CL829 MTR nuPlan训练. R3's window is useful but its HOLD_OWNER_REVIEW status and unconditional exit 2 cannot implement the owner's automatic check. Keep all original files intact. Apply research-core and research-analysis. Work locally on new source and a short proposal in the one output directory below. No server, new log or training data access, deployment, real request, label, launch, stop or registration change [C01][C02][C05][C09][C11][C13][N01].

Implement an automatic guard for the existing last five and first five rank-zero training loss records. These are microbatches. Preserve the raw evidence, record digests, epoch and batch alignment, expected optimizer steps with accumulation and tail, restored LR, finite float decoding and the signed parent binding [C01][C05][C13][C15][C17][C19][N01]. Use the actual callback schema. Keep approval and limits unbound, refuse missing or unapproved inputs. No loss-based checkpoint selection [C01][C05][C13][C15][C17][C19][N01].

Propose for owner decision a two-sided jump rule for the boundary pair and the two five-record windows. Quantify the statistic, scale, limits, small or zero scale and tail handling, and the risk of different samples. No threshold is approved. Fail closed for gaps, nonfinite values, jumps, ambiguous inputs and script errors. Specify the synchronous hold before the sixth resumed microbatch, the stop on non-pass and the first-epoch record. State where the separate full state, real lock and GPU evidence checks must block progress. Do not claim equivalence from losses [C01][C04][C05][C13][C17][N01].

Verification list for this delivery is static source inspection and SHA-256 only. Hash the source before returning. Do not run, import, compile or test the script, including on synthetic input. Do not execute the old programs or patch live code. No extra tests. If the actual fields cannot support the rule, report the first blocker and retain the draft. Return the proposed criterion for owner review and each file path with its digest in the same code block [C01][C11][N01].

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline
READ | pc | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142
READ | pc | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json
READ | pc | T5\cl1207_mtr07_resume_equivalence_142
READ | pc | T5\cl1211_mtr07_offline_gate
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1211_loss_proposal\*
```

```claims
C01 | sha | T5\cl1211_mtr07_offline_gate\OWNER_CL1211_SCOPE.txt | d7d6039285bb5094bc493ead2516ac9e750d3cf344effc8aa2a2d503c4c3c7ad
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\DELIVERY_CL1207B_OFFLINE_R3.md | 5d50a55d7e5214ca1c934cde10af78927e2744a7f521dcb05b0c20e988c04785
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\CLAIMS_DELIVERY_CL1207B_OFFLINE_R3.txt | c27c7fc58b8ef8eacddfb4ee6510a378221ec3ab3f49eb7b6579f2ceda5cd3e3
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\handoff_r2.py | 01bb234c9c8d634253606a3e148b6d73b976634e119497bf51461692d52f96fb
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\boundary.py | 1e6f47e581a77460d8ea134ff4e8bf92e01029de0e25472cc2d50790abca6456
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\verify.py | f2cd30ec88e6772c8a8b68655fac7726a64aac8b140f1bb68344fe1cc58d1620
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\verification_02.txt | 8839c637ba774b402595ff1969a1af4572a0f0bdbe71a226671c3f793aca13ad
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\exception.diff | eec839ae34421898d501fc469a6d12f67419c06f11c792d917ceb82e17d52654
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\synthetic\window.json | f6667edaaf9ce1de5ad57b6069111ec9bb1d8edd4b97a60ea2716e7fd797f39c
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\history.txt | 5eb0e7cc038ad0c6b6358aacec0b44694e785d95396f6e3ce77965f59105177a
C11 | sha | T5\cl1207_mtr07_resume_equivalence_142\DISPATCH_CL1207B_MTR07_OFFLINE_HANDOFF_r2.md | dcb9725c01c6a30d5217020d7127791922b7368189b5de99a9f51e7fa462c77e
C12 | sha | T5\cl1207_mtr07_resume_equivalence_142\CLAIMS_DISPATCH_CL1207B_MTR07_OFFLINE_HANDOFF_r2.txt | 0acb57219a97f593fffbd1fc39bc61b98ca9b3f53f7f421d517d5f698cc21ad2
C13 | sha | T5\cl1207_mtr07_resume_equivalence_142\RECORD_CL1207A_CONDITIONS_AND_COVERAGE_r2.md | 3dff271479333cde7ddd0f016371fa7ee7c28617dcf5cab98f10228f8dacb107
C14 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C20 | sha | T5\cl1129_gate_mtr08_delivery04_and_wf_womd_pace\GATE_CL1129_MTR08_DELIVERY_04_AND_WF_WOMD_PACE.md | d517902963c47ef04169151e16e908fbbd09749eecf3b2466ce4298f358c5b96
C21 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2878_10.2.15.142\stdout.txt | 2c1e47b215864674f2e34ea0c91f8f98ba2c805b0972dcce3e4fe1a056fe5405
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
