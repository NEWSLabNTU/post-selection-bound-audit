**Verdict: CONDITIONAL.** Release seed 06 once items 1–4 are closed. Quota is not a condition: the owner accepted it, the need is 31.36 GB against 20.62 TB measured free, and a hard-limit hit lands on the existing publication stop and recovery path.

I reviewed the packet text only. I could not hash the files or open the config, the SSH logs or the entry code, so the conditions are mostly checks against those.

**Conditions before submit**
1. **GPU pinning.** `launch_06_nas.py` admits GPU 1 but never sets `CUDA_VISIBLE_DEVICES`. Confirm that `required_process_env` in the NAS config, or the entry, pins the UUID; otherwise training can land on device 0.
2. **Entry identity.** The launcher runs `nuplan_short_20261202_a/entry/entry_launcher.py` and does not hash it. Confirm this is the entry the NAS parse (log 1623) exercised, and that its `mtr_runtime.py` and `entry_checkpoint.py` match C07/C08.
3. **Admission strings.** Confirm the UUID, bus ID `00000001:01:00.0`, card name and MIG string exactly match the 1623 stdout. A mismatch fails closed but consumes the attempt (item 4).
4. **Retry rule.** Any admission failure, including a transient non-zero utilization reading, leaves `runner-…-a0001` behind, and `JOB.mkdir` then blocks resubmission. Decide now whether to preserve the directory and bump the attempt ID (which means a new launcher digest and submit script) or use another sanctioned route. Deleting the directory should not be the improvised answer.

**Recommended, not blocking**
- **Dry-run publish.** The mounted publisher has never written a real checkpoint to the NAS: the probe was a small temp file, and the eleven short receipts went through the PC receiver. Publishing one existing short checkpoint (about 0.8 GB) to a scratch NAS directory outside the canonical archive would test this before launch. Otherwise the first proof comes at the end of epoch 1.
- **Mount lifetime.** Confirm the sshfs daemon survives logout of the session that created it, and name who restores it. Also check whether a remount changes the device or mount identity the publisher compares.
- **Operator notes.** `submit` returns before admission runs, so success means `admission.json` and `training.json` exist and `terminal.json` does not. Killing the runner does not stop the trainer.

**Consistent in the packet**
- The submit script checks mount source and type, a writable archive and the launcher digest (which matches C06), then executes that same file.
- The launcher checks the config digest (matches C03) and passes it to the entry.
- The 84 GiB local floor equals the 64 GiB reservation plus the 20 GiB floor.
- The job directory is created exclusively, a duplicate-process scan runs, and there is no PC service dependency.