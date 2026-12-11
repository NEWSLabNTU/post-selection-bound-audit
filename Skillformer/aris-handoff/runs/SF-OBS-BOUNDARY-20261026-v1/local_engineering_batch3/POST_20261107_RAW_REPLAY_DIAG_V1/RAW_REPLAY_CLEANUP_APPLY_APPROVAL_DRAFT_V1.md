# Historical raw replay occupancy reconciliation approval draft

**Draft.** Action limited to one local edit for `a4_raw_replay_task_20261107_v2`. Real policy currently hashes to `1479ef79508b62b83d2cb410dd580cb3eadaf070369d2f0e0bde657663de6f88`. Confirm the exact current hash at the time of approval.

The tool binds Claude's cleanup review SHA-256 `a9573c810a6e75eb39931c3f24273c1df565c99390db6f29d098463d3f06981d` and the independent PASS on this delivery in `CLAUDE_NONFINITE_ALIGN_REVIEW_V1.md`. The target is the launch marker `a4_raw_replay_task_20261107_v2:1:92024cd4a67cd86ad1415afd19201556`. The verified ATTEMPT2 acceptance is `bb112ea9442a5b3863fc7601c1b846b27b07e98fdd5d5f26c677998f6d6b3591`. The readback still reports `UNRESOLVED`. The watchdog, independent census and worker file hashes establish clearance for occupancy only.

## Exact proposed user text

Fill the two hashes before requesting approval. The authorization record is a canonical JSON file with `schema=skillformer_replay_cleanup_apply_approval_v1`, `decision=AUTHORIZED`, `test_only=false`, the exact target and policy SHA, the cleanup and delivery review path/SHA pairs, and the approved sentence below in `user_approval_verbatim`. Until the user gives separate approval, the record must remain a draft.

> I approve the one local occupancy reconciliation for a4_raw_replay_task_20261107_v2 under policy SHA-256 <CURRENT_POLICY_SHA256>, cleanup review SHA-256 a9573c810a6e75eb39931c3f24273c1df565c99390db6f29d098463d3f06981d, and delivery review SHA-256 <CLAUDE_DELIVERY_PASS_SHA256>. Change only remote_occupancy to RELEASED and add cleanup_reconciled_by_evidence. Keep read2-final-20261105-hold. I confirm no other execution_policy.json writer will run during this edit.

## Future command after review and separate approval

```powershell
python.exe -I -B <absolute-path-to-a4_raw_replay_cleanup_apply_v1.py> apply --policy D:/Codex/Skillformer/aris-handoff/config/execution_policy.json --before-sha256 <CURRENT_POLICY_SHA256> --approval <absolute-approved-record> --approval-sha256 <APPROVED_RECORD_SHA256> --record-dir <absolute-delivery-directory>/OCCUPANCY_RECONCILE_APPLY_V1
```

Schedule this local write while all policy writers are idle. The exclusive lock prevents competing invocations of this tool. Historical gate versions do not honor that lock, so the explicit writer-quiescence confirmation is required. The tool checks the SHA again immediately before the atomic replace and verifies exact readback, both field changes and the full lock afterwards. It creates `POLICY_BEFORE.json` and `AUDIT_PREPARED.json` exclusively before mutation, then `AUDIT_COMMITTED.json` after verification. A prepared audit without a committed audit requires inspection of the actual policy SHA against both pinned SHAs. Preserve the evidence and refer the outcome to the user.
