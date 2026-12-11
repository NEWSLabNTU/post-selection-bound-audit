VERDICT: PASS

The round-1 block is closed well enough to build and launch BATCH_LIVE4 once the already-planned pre-launch steps are done. I could verify the loader claim and the diff directly; the claims about the other bundle files I am accepting as reported.

## BLOCKING

None.

**What closes the round-1 item**

- **Loader takes its root from the request (verified in `formal_data_load_v5.py`).** `authenticated_manifest` builds `path = Path(artifact["path"])` from `request["data_artifacts"][role][kind]`. It requires only an absolute path and the name `<kind>_manifest.json`, reads the manifest against the request's SHA, and returns `path.parent` as the root. `_input_group` and `load_targets` open `root / entry["directory"]`. There is no WORK or `own_root` check, and no second source for the data root.
- **Server run of the loader.** `load_group` opened a D0 and a V0 inputs group under the evo folders with per-file SHA verification. The four manifest SHAs equal the request pins, and no `/home` role file is mapped.
- **Silent no-op risk.** With the root coming only from the request's manifest paths, and 0 `a4_roles` occurrences in `policy_qraw1002.json` and `task_spec.json`, the run cannot quietly read the HDD copies.
- **Remote v16 tightening.** The branch admits only the two real (store, role) pairs. Test (f) still falls through to `own_root` and is refused. evo241 is 6/6 and sup15_241 is 5/5 on the final bytes.
- **Accepted as reported (files not shown):**
  - `a4_remote_stage_v17r` uses `data_artifacts` only for SHAs.
  - `formal_training_boundary_v15` checks no paths.
  - Accept v15 and `classify_attempt` compare no role paths.
  - `precheck_role_sources` is finalizer-only.

## NON-BLOCKING

Items 1–3 are worth doing before the first LIVE4 launch; each takes minutes and needs no GPU.

1. **The load check stops short of what the trainer does per parent.**
   - The real `_input_group` also checks `entry["records"]` and reads `root/exclusions/<parent>.json` against its SHA; `evo_load_check_v1.py` calls `store.load_group` directly and skips both.
   - I can't tell whether the exclusion files are among the 5219 files `verify_roles241_v1` hashed; a missing or stale one on evo would fail the trainer at startup and cost a ledger attempt.
   - Suggested check: have the script import `formal_data_load_v5` and call `_input_group(path.parent, entry, mmap=True)` over all `manifest["parents"]` for both roles. This is the same work as `InputSequence.__init__` minus row validation, and still read-only.

2. **The loader binds the policy to the request bytes.**
   - `authenticated_manifest` requires `auth["request_sha256"] == control_hashes["request"]`, and the evo mapping changes the request bytes.
   - Prepare applies `evo_roles` before its existing per-attempt request edits, so the existing re-pin should cover it, but I can't see that code.
   - Suggested check: confirm on the prepared LIVE4 controls that the policy's training authorization carries the SHA of the evo-form `request_qraw1002.json`.

3. **Three suites and the logic check predate the final remote v16 bytes.**
   - site241, classify_241 and siteiso_241 were last run before the pair tightening.
   - The EVO_LOGIC_CHECK also ran on the pre-tightening chain.
   - You already plan to re-run the logic check on the post-readback amended state after the swap; run the three suites in the same pass so every tally refers to the deployed bytes.

4. **Watchdog scan differs between the two test (a) runs.** evo241 shows `"unknown": 1` in `first_scan`; sup15_241 shows `"unknown": 0`. Both end NOT_NEEDED with 0 signals. Say in one sentence what the unknown process was (qraw1002's tree, a leftover test subprocess as in the sup15 ResourceWarning, or something tied to the evo roots).

5. **Tests (d) and (e) do not prove the pair check fires.**
   - `bad_roles` passes on any refusal, and (e) already passed in e241t2 before the tightening.
   - The code order does guarantee the pair check comes first, so the Round-2 claim is true by reading, not by test.
   - If `refused` exposes the message, assert "evo role root or symlink differs" for (d)/(e).

6. **The maps count covers V0 only.** The loop rebinds `arrays`, so D0's maps are probably released before `/proc/self/maps` is read, and the "2 mapped .npy under /mnt/evo" are then V0's two arrays. D0 is evidenced by its evo directory string and the successful verified load. This is sufficient, but the summary sentence reads as if both roles were mapped.

7. **The load-check log does not name its inputs.** Add the request file and bundle path to the output so the log shows it was the prepared evo request.

8. **Carried over.** Re-running `verify_roles241_v1` before launch, keeping the v1 backup, deferring evo removal until all LIVE4 attempts finish, and the 30–60 min throughput check (codec roots and outputs stay on `/home`) all remain right.

## What is correct

- `evo_roles` maps only strings under `WORK/<store>/` and is idempotent.
- Prepare, the launch plan and `rebuild_plan` use the same mapping.
- `task_config` refuses mixed forms by exact equality.
- The fixed docstring and the tightened step 3 (derive only after qraw1002 is terminal, with a backup) address the round-1 sequencing concern.
- Hyperparameters, loss, splits, metrics and seeds are untouched by this change.