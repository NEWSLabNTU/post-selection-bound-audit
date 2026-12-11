# CL992-T1 seed 06 read-check: stopped before configuration placement and execution

Tier 1 - the binding and launch phase must agree before any GPU/data operation; stop preserves the registered artefacts and both device allocations.
Action: read-only diagnostics; no seed started, no remote file written.

## Step 0 and decisive contradiction

1. Dispatch SHA-256 4cd9e9caaec7fa76ee0bfda8f9fbca2dbb12b488b3d7ec27806ee92a393d7523 matches screenshot and adjacent CLAIMS filename ending READCHECK_3.txt, whose final line is RESULT: PASS. Older receipts bind other bytes and end REFUSE. Read-only local verification matched six named evidence digests.
2. Observed on 142 at 23:53:23 UTC+08:00, SSH #2491: GPU1 full A100, UUID GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, PCI 00000001:01:00.0, MIG disabled; compute-process listing showed no GPU1 claimant. Existing MIG workload on GPU0 was not touched; nvidia-smi printed a GPU0 infoROM warning, but the read succeeded. No seed-06 read-check output/config was present at this preflight. Remote current binding table, root record, segment indices, acceptance basis, train_entry.py and three baseline config checks passed.
3. SSH #2492 confirms the unchanged entry_launcher.py SHA efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884 and the three bound config digests. The outer formal daemon for prior training invokes the entry launcher with --mode train. The same inner launcher accepts arguments and passes them to the bound entry intact; accepting argv is not admission to the requested flow.
4. **Blocking contradiction:** The seed-06 nuPlan baseline is run_phase=formal with a formal_run_application object. CL992-T1 constraint 1 preserves other keys; constraint 4 requires --mode segment --stop-after data. Bound entry_config.py SHA 2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835, lines 36 and 626–629, requires train/resume for the formal branch. train_entry.py 967–974 calls check_flow for data-stop mode, before imports or data construction. A local call using actual seed-06 baseline flow fields and the specified segment additions reproduced exactly: "the formal branch runs only the train/resume flows, not segment". This was an offline test, not a failed cluster launch.

## Reproduction and scope

- Original SSH evidence: cl471_wayformer_training/remote/ssh142_log/2491_10.2.15.142/ (preflight), 2492_10.2.15.142/ (launch inputs). Each has wrapper request, stdout, stderr and metadata with digest/exit. Wrapper SSH exit 0 in both calls. No other host contacted for this dispatch.
- Offline diagnosis: diagnose_cl992_flow.py, SHA-256 b22f3ebeea49b1c3adfea0a5b6d6a2cb47da3501d079b7b27a5e8d81f72b1e1f; digest saved before running in records/PRE_RUN_SHA_FLOW_DIAG.txt, original output records/CL992_FLOW_GUARD_OBSERVED.txt. This uses the bound local config validator and the captured baseline; it does not invoke the launcher.
- Acceptance against this contradiction: compare formal flow required by dispatch to accepted flow of bound validator using the observed formal application and all explicit segment fields. It fails for segment as expected in the diagnostic. Downstream config diff, payload, read-check run_start and manifest-comparison method were not run; no read-check or formal config was placed. There is no read-check manifest from this attempt.
- Destructive command review: the two SSH scripts use nvidia-smi queries, sha256sum, ls, read-only Python state/config inspection, grep and cat; no mutation, process start, signals, deletions or cache/test/holdout content access. Local outputs are new named scripts and record files only. The initial default-permission write denial was reported and the owner then approved the original directory; after approval the scoped write succeeded.

## Next decision for coordinator

Issue a corrected read-check-only dispatch/config contract that the unchanged frozen entry actually accepts, or explicitly approve and bind a separately reviewed no-training read-only entry revision. In either case retain identical root identity inputs and seed, and validate hard stop before train. Do not bypass the guard, substitute train mode, relabel the existing formal configuration to test without a ruling, or start training. This note does not authorize any of those actions.
