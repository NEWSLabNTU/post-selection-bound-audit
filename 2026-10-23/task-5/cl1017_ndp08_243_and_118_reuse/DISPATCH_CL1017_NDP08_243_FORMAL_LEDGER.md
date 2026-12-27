# Dispatch CL1017: NDPNet WOMD seed 20261008 formal ledger on 243, same entry and inputs as seed 07 [C01]

Tier 2 - if this is wrong the 08 ledger is written from the wrong weights or with an entry or index that differs from 06 and 07, and the 08 ledger has to be redone (about two days of the 243 card); recovered by: every bound digest is checked before the run, and a failure stops without a rerun [N01].
Action: launch [C02]

Written 2026-12-11 18:34, session 「科研（7）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
Recipient: the session that delivered `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RELEASE_NDP07_243_FORMAL_20261210_READBACK.md` [C03] (the session that runs the NDPNet ledgers on 243).

- **Sending this dispatch is the owner's release for this one run**, in his words of 18:30: "同意，那NDPNet 08 的正式账本就放在243跑" [C04].
- Inputs: section 2. Write targets: the access block. Downstream: the 08 ledger joins 06 and 07 as the NDPNet main ledgers. Possible spend: the 243 RTX 5090, shared with the running 07 ledger, for roughly two days; disk for one ledger [N01].
- Subagents and workflows are allowed; an agent's conclusion enters the delivery after a saved script re-derives it [N01].
- Check discipline v4: `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`, from the line `---` to the end [C05].

## 0 Step 0

- The CLAIMS file beside this dispatch ends in RESULT: PASS and records the digest of the bytes you received; otherwise stop [N01].
- Name any file or raw output that contradicts these reasons, and stop if one does: NDPNet 06 on 243 ended with exit 0 and a completed readback [C06]; the 07 ledger is running on the same 243 card [C07]; nothing else has been arranged for the 08 ledger [C08].

## 1 Step 1: read-only preconditions, reported together (when all hold, continue without asking)

1. On 118: the NDPNet 20261008 training has ended with its completion record showing 32 epochs and 387,904 optimizer updates, the same totals as 06 and 07 [C09]. If it has not ended, wait; read again no more often than every 30 minutes [N01].
2. On 118: identify the final weight file and its training_config.json the same way the 06 and 07 weights were taken for 243 (the 07 run used `weights/epoch32.ckpt` and `weights/training_config.json` [C10]); record both SHA-256 on 118 [N01].
3. On 243: `nvidia-smi` shows the same card UUID as the 07 script [C10]; record the processes on it; the 07 ledger process stays untouched [N01].
4. On 243: free bytes on the chosen disk (section 2); stop if lower than twice the size of the finished 06 ledger directory [N01].

## 2 Step 2: stage and launch

- Run directory: `/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211`, on the disk the 06 ledger used, which is idle now; the 07 ledger keeps the NVMe disk [N01].
- Copy the two weight files from 118 into `<run directory>/weights/` and check that the digests on 243 equal those recorded on 118. Copy the native input index the 07 run used into `<run directory>/native_v1/` and check it against the digest the 07 script binds [C11] [N01].
- Write the 08 launch script as a copy of the 07 script [C10] with only these changes: the run directory; the seed `20261008`; the output `ledger_ndpnet_20261008`; the two weight digests from step 1; the mount check for the run directory's disk. The adapter, the shared action table and the readback script keep the 07 digests [C12][C13][C14]. Keep the 07 script's environment lines and thread settings unchanged. Record the diff between the 07 and 08 scripts in the delivery [N01].
- The output directory must not exist before the run (the 07 script tests this) [C15]. Launch detached, once [N01].

## 3 Step 3: first progress, then release the wait

- After launch, read the run log until the first `NDP_LEDGER_PROGRESS` line appears, then stop watching continuously; read again at most every 60 minutes until the readback line `NDP08_FORMAL_READBACK_COMPLETE` (renamed from the 07 script's marker [C16]) or an exit record appears [N01].

## 4 Failure

- No automatic rerun, no reuse of a partial ledger. Stop and report with the log tail, exit code and the number of windows committed [N01].
- A digest that differs in step 1 or 2 stops before the launch [N01].

## 5 Delivery (then stop)

A report under `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\` with: step 1 readings; the weight digests on 118 and 243; the 07-to-08 script diff and the 08 script's digest; launch time and first progress; at the end, the exit record and the readback result. The report ends with a claims block and passes commit_gate. commit_gate refusals of your own undelivered draft that concern annotation and nothing else (a missing C or N tag, an untagged expectation word or code assertion, a typed time) are engineering, not discipline A class 6: add the tag or reword without changing substance or criteria, re-gate, keep the refused receipt and list the changed lines; a MISMATCH still stops [N01].

## 6 Authority and limits

- Engineering inside these constraints (transfer route from 118, paths, permissions) is yours; log it afterwards [N01].
- Not allowed: reading any truth or label file; a GPU certificate run (06 and 07 had none); touching the 07 ledger, its process or its outputs; touching the 118 training processes or DenseTNT 08 on 118 GPU0; sudo [N01].

```access
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202/formal_08
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/native_v1
WRITE  | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
NOWRITE | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
```

```claims
C01 | sha | T5\cl1016_cl1005_dev_gate_and_ndp08_placement\GATE_CL1016_CL1005_DEV_AND_NDP08.md | c4fb617332fc8c35a346ad41b247185e216ef1f793549e20c6d990629d62dd0e
C02 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RELEASE_NDP07_243_FORMAL_20261210_READBACK.md | 1b7d9759abc833d2077eeaa75968c8ab62c9dc3ed75907fb346882f8a917c0d2
C04 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1830_NDP08_243_AND_READINGS.md | 5 | contains "同意，那NDPNet 08 的正式账本就放在243跑"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6805_10.4.42.243\stdout.txt | 16 | contains "NDP06_FORMAL_READBACK_COMPLETE"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6817_10.4.42.243\stdout.txt | 6 | contains "windows=1803"
C08 | line | T5\cl1003_handoff_keyan_6\HANDOFF_CLAUDE_RESUME_20261211_R2.md | 32 | contains "不自动上 08 正式账本"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\status118_all_20261211_a.txt | 37 | contains "SEED_COMPLETE {"seed": 20261007, "checkpoints": {"last.ckpt": {"epoch": 32, "global_step": 387904"
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 19 | contains "7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 20 | contains "c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 21 | contains "36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 22 | contains "d36b6404b861e8633e5b87f4d5eda4a11cea2f8766ca4940c7d2aa325aedf293"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 11 | contains "test ! -e "$O""
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 28 | contains "echo NDP07_FORMAL_READBACK_COMPLETE"
N01 | nocode | coordinator's release of the NDPNet 08 ledger run under the owner's 18:30 words; the executor derives the 08 script from the bound 07 script
```
