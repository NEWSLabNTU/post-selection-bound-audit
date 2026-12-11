VERDICT: PASS
REVIEWED_REQUEST_SHA256: 3c2df14a3cdde07ae620437516c6098a1d9362c956ef962b249886f845868ee5

The spec, item 1's plans and the request draft are consistent with design v4 and v5.2–v5.4 for this live state, as far as the supplied files allow me to check. I did not recompute any SHA and did not see the code, the policy/task files, READBACK_R2/R3 or `AMENDED_STATE.json` itself.

## BLOCKING

None.

## What I checked and found correct

- **Roster.** STATE1 gives L out, Q pending, NEXT_ATTEMPT(qraw1002, 1).
  - The items are the five pending Q runs, raw before out, each k=1 with no condition; the first item equals NEXT_ATTEMPT.
  - The 5 items and 7 exclusions cover all 12 L/Q runs, and every reason matches the run's state in STATE1.
  - Pending L runs are "L out"; lraw1003 and lout1003 are "definite_fail"; qraw1001 is "pass".
- **Spec keys.** They are exactly the §3.2 set. There is no `valid_until_utc`, and `validity` is `{reply_days: 7, until_utc: null}`, which the draft states as "固定截止时间（无）".
- **W and limits.**
  - W is 14400 s. Launch `action_seconds` is 72660 = 57600 (16 h) + 660 + 14400, which fits the §3.2 formula if the guard margin is 660 s.
  - The launch, readback (1800 s) and upload limits in the plans equal the spec's limits field for field.
  - `output_bytes` 536313856 equals the draft's storage total.
- **Window and records.**
  - The window pin `af529af4…` equals the supplied file and the draft.
  - The window is 2880 min from 2026-11-11T16:15:35Z, so it ends 2026-11-13T16:15:35Z.
  - The records are exactly CL125 and CL129, matching `listed_gpu_jobs`.
- **Run authorization.** 15:42:50Z is 165 s earlier than local window end minus 30 min (15:45:35Z). I cannot check the server offset, but with either sign of offset the authorization ends no later than window end minus 30 min in local time.
- **Item 1 launch plan.**
  - Entry and root are `a4_dr_qraw1002`, stage is `diag_rerun`, and `chain_sha256` equals the spec's.
  - All 44 bundle entries equal `bundle_files`.
  - The manifest pin `2d2b358d…` equals the supplied MANIFEST.
  - The manifest's run, k, W, `action_seconds` and `view_sha256` (`d8f743dc…`) agree with STATE1 and the spec, and its amended_state SHA equals the spec's pin.
- **Readback 1.** The entry is `a4_dr_qraw1002_r1`. `target_plan` and `target_plan_sha256` both equal the launch SHA `6ef4192c…`. `proc_scope` equals the draft's scope line word for word.
- **Upload.** The entry and root are `a4_dr_bundle`, and its file list is the same 44 entries.
- **Request record.** It lists the spec SHA and the five first-plan SHAs, and these equal the draft's values.
- **v5.4 inventory.** `original_certification_v1.py` and `classify_attempt_v1.py` appear in both namespaces with equal SHAs.

## NON-BLOCKING

1. **GPU1's 28 h versus the 48 h window.**
   - WINDOW_NOTE records that the user's message just before said "241 GPU0 48 h, GPU1 28 h". The confirmation is the user's own "48小时", so the record is what the design prescribes.
   - 28 h ends about 2026-11-12T20:15Z. Item 1 with a full 4 h wait can run slightly past that, and item 2 certainly would.
   - Check: confirm from `task_spec.json` or the stage that the rerun is admitted on GPU0 only. If it can land on GPU1, do not start anything that could still be running there after about 20:15Z; report to the user instead.

2. **The window fits at most about two full-length items.**
   - The stage guard needs 16 h plus margin before 15:42:50Z server time, so the last possible admission is about 2026-11-12T23:30Z.
   - Items 3–5 will need a new window and a new batch approval. The draft would be more honest with one sentence saying so.
   - The local expiry check allows a launch start until about 20:03Z, but a full W wait is only safe for starts before about 19:30Z.
   - §4 progression 1 says a guard-stopped attempt is class 三 and can end in STOPPED_EXHAUSTED. If that is the same guard, a launch started in that half-hour could spend a reserved attempt on scheduling alone.
   - Rule: do not start a launch after about 2026-11-12T19:30Z local; stop and report instead.
   - A run that uses its full authorization leaves under 31 min for a 1800 s + 60 s readback before the window ends. Its terminal readback would then need a new approval; nothing is lost on the server.

3. **Four chain files are not in the code inventory.**
   - `a4_action_common_v6.py`, `a4_action_remote_v6.py`, `a4_action_runner_v6.py` and `a4_action_gate_v23.py` are in `chain_sha256` but not in `code`.
   - §3.8 names "the shared v6/v7 modules" as inventory examples. This is fine if nothing in the 241 profile loads them, and they remain covered by the chain pins.
   - Check: confirm the §3.8 inventory test was run on the final post-v5.4 tree and passes. The supplied results list only the 7/7 and 13/13 tests.

4. **Bundle completeness on the server.**
   - The bundle has `a4_remote_stage_v17r.py` and `a4_detached_supervisor_v15.py` but not `a4_remote_stage_v17.py` or `a4_detached_supervisor_v14.py`.
   - Check: confirm v17r and v15 import nothing outside the 44 bundled files. An import failure after admission would cost qraw1002's only extra attempt.

5. **Role stores and codec task on 241.**
   - The launch plan points to `a4_roles_d0_20261106_v1`, `a4_roles_v0_20261106_v1` and `a4_codec1_task_20261106_v4` under `/home/thsxw/...`. The original batch ran on 243.
   - Check: confirm these exist on 241 before item 1's launch.

6. **Draft wording.**
   - The draft lists six scope bullets, while v5.3 speaks of "the five scopes". `check_batch_approval` decides this; confirm the finalized body passes it.
   - The monitor scope says a 60 s timeout, while §3.7 says the monitor's 90 s. The 120 s reserve covers both, but one of the texts is stale.
   - The title cites only v5.2. Add one line saying the approval rests on the 2026-11-12 standing pre-approval (v5.3) and that the original readback is accepted by certification (v5.4).
   - The review SHAs are not yet in the body; they must be added at finalization.

7. **Small notes.**
   - §3.1 says "the L runs are excluded with reason 'L out'", while the spec gives the two definite-fail L runs the more specific "definite_fail". This agrees with the §3.1 reason list and is more informative; no change needed.
   - `STATE1.json` (`237e5ad0…`) is not the pinned `AMENDED_STATE.json` (`ae4f641d…`). The matching `view_sha256` ties them together, but confirm the two differ in formatting only.
   - WINDOW_NOTE says "floored by 60 s", but the value is the reply time minus 60 s. The value is conservative; only the wording is off.