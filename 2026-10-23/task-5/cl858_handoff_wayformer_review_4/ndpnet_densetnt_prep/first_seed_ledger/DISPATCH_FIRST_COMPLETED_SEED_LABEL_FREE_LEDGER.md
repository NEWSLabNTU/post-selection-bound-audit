# First completed WOMD seed — label-free prediction ledger

Tier 2 - A wrongly selected checkpoint or action invalidates several million paired predictions. Recover using the seed completion record, action index and observed ledger identity [C02][C05].
Action: launch T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\run_ledger_recovery_r4.sh

## Assignment and release condition

Produce **one** formal ledger for the first successfully completed seed across NDPNet and DenseTNT on 118. This assignment covers the terminal-weight example and the full inference once its conditions hold. Use existing training supervisors to identify the first terminal success. If two successes are visible at inspection, compare their completion evidence and timestamps. Preserve that seed's identity while awaiting suitable capacity. At the cited observation NDPNet had completed 5/32 epochs and DenseTNT 8/30, both on seed 20261006 [C03][C07][C08]. While neither has finished, keep the assignment pending and use subsequent read-only status checks. The current task covers native predictions and their evidence. Evaluation truth, analysis fits, W scoring and the proposed H1 experiment have separate scopes [C01][C02][N01].

- **NDPNet.** Require the serial supervisor's successful child exit/SEED_COMPLETE, formal fit_end, and the verified epoch32.ckpt, completed epoch 32 and registered optimizer update count. Record the terminal checkpoint SHA and measured training peaks allocated/reserved [C05][C07].
- **DenseTNT.** Require the matching formal seed .complete.json with successful exit, epoch 30, 387,903 training members, seed-specific order, 727,320 Adam updates and last.pt SHA matching the completion receipt. Its rolling last.pt is published earlier as well. Take measured training peaks allocated/reserved from the verified seed [C05][C08].
- **Resources.** Respect both serial training queues, including the transfer to the second seed. Inspect GPU UUID, workers and the supervisor commitment together. Use released capacity on 118. A spare CPU core under idle priority and the existing single-thread configuration is an option if observed sample timing makes this preferable to waiting for a released card and training retains priority. Select the fastest feasible option on that evidence. When using a released GPU, explicitly set CUDA_VISIBLE_DEVICES to its UUID inside the remote shell and pass cuda:0. The transport initially clears CUDA_VISIBLE_DEVICES [C02][C03][C04][C12]. The expense is one full menu, estimated at 40.54 GB of project lab-drive storage. Check current space and identify quota limitations if observed [C02][C03][N01].

## Execution and handback

Use the accepted history-only native input root and windows.jsonl from the r5 review. Bind both the measured terminal checkpoint SHA and the deployed wrapper, adapter, registered-pool and physical-action-generator digests. Preserve the accepted raw20 anchor, SDC, historical roster and outside order. Reuse the rehearsals for shared input and action correctness [C02][C04][C05][C06][C09][C11].

Before full production record the acceptance plan against the properties below. Reuse any terminal-weight sample for this exact model, seed, checkpoint and entry. Otherwise use the same adapter, terminal checkpoint and history-only input for the existing small S0/action sample in a separate task-owned output, then read back the checkpoint identity, physical IDs and predictions. This is the one final-weight example in the existing plan. Keep its sample-mode receipt separate from formal production [C02][C05][C10]. Use the shell-mode SSH helper with a fresh PC receipt for remote work [C14]. Scope includes a single supervised inference launch, its log and exit record. No training worker or queue is modified [C07][C08][N01].

Use the reviewed invocation on 118 after setting MODEL, SEED and DEVICE to the verified values [C02][C04].

```bash
W=/home/thsxw/ndpnet_densetnt_evalprep_20261203/run_ledger_recovery_r4.sh
set -o pipefail
sed 's/\r$//' "$W" | bash -s -- "$MODEL" "$SEED" "$DEVICE"
```

Preserve launch identity, PID, command and logs in the task folder. The wrapper writes ledger_MODEL_SEED on the project lab drive. If the destination already exists, inspect its receipt/worker and checkpoint identity. Credit a valid completed result, retain a live writer, or preserve a partial ledger and report the recovery disposition. The r4 writer creates a fresh directory and commits each window; it supplies no in-place resume [C04][C05][N01].

1. Reconcile the final database's window and action identities to the same physical index on all 5,858 windows. Expected S0/D/R/O counts are 5,858 / 148,468 / 2,996,460 / 148,468, totaling 3,299,254 [C02][C11]. Retain the 2,611 windows without outside candidates. Verify the selected seed/checkpoint, consumed physical identities, six 60-step native world-xy paths in metres, six original scores in emitted order and first-maximum index. Counts without key agreement are insufficient [C01][C02][C05][C06][C11].
2. Return lab-drive path, actual bytes, final SQLite SHA matching the receipt, elapsed time, throughput and the completed seed's training peaks in GiB. Distinguish training peaks from inference measurements. Give one progress estimate from measured production rows and elapsed time once available, with the observation time and denominator. Hand back the terminal-weight sample and concise delivery with the usual receipt [C02][C05][C10][N01].

Use research-core, CL801 reviewer tools v5 and the [CL635 check discipline](../../../cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md) after its separator [C13]. The coordinator's r2 specification governs subsequent analysis [C01].

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
READ | 118 | /home/thsxw/ndpnet_womd_prep_20261202
NOWRITE | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 118 | /home/thsxw/ndpnet_densetnt_evalprep_20261203
WRITE | 118 | /home/thsxw/ndpnet_densetnt_evalprep_20261203/runtime
WRITE | 118 | /home/thsxw/ndpnet_densetnt_evalprep_20261203/first_seed_ledger
READ | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
WRITE | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/ledger_*
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\run_ledger_recovery_r4.sh
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\STATUS_118_20261203_142034.txt | 6849592e88c9d399401fbfa87406040e834b01687e1c2f149cf06fdfd719725f
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\run_ledger_recovery_r4.sh | 1c5c85e5dd1bdbd1d9c63c727f4e62bbff11413d06b8f0f4342d6e611e875378
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\launch_two_20261202\RELEASE_NDPNET_S06_S07_118.md | a57b3695fc22a7f7d8f164550e83358956bc21d7d0b99ae3f2bcd865db3b75da
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\launch_two_20261202\RELEASE_DENSETNT_S06_S07_118.md | 00f4a08d1b98e4461b512cdfa81005e2760eb61787ff3b7cc2eaeac7c400c309
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\registered_pool.py | 220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\native\windows.jsonl | 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90
C12 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py | 86a36f8672395a69fc5e4ede721a59a500e67ac97ccacbcce9fc0a2edd8eb6ba
N01 | nocode | Coordinator assignment, release conditions, resource choice and handback.
```
