# Raw replay v2 upload approval request

`a4_raw_replay_bundle_20261107_v2` · ATTEMPT1 · `SF-OBS-BOUNDARY-20261026-v1` · Awaiting explicit user approval.

| Binding | SHA-256 |
|---|---|
| [Final upload plan](REPLAY_BUNDLE_UPLOAD_FINAL_V2.json) | `d7ae339800ec4f0ef372748656f5c8ff291b3c8446ef5b61638c021d3b303a28` |
| [Claude v1 review, BLOCK](CLAUDE_RAW_REPLAY_DIAG_DELIVERY_REVIEW_V1.md) | `c054419bde587f86f8d0f6c3d659e03663e3246bb48e030183f96d0549d8e8b1` |
| [Claude v2 review, PASS with no blocking items](CLAUDE_RAW_REPLAY_DIAG_DELIVERY_REVIEW_V2.md) | `8c156c5d866f567fbf9f1a90782f1921ed2ae92adc3d7a2e3c6bee81ab957d28` |
| [Gate v13 review binding](REPLAY_BUNDLE_UPLOAD_REVIEW_BINDING_V2.md) | `086f2cedcde67b64593850956bb2076e3ecec92b9efc201fb37427ed1974ddbe` |

The final plan differs from the reviewed draft only in `status`. The upload verifies all 44 file hashes in `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_replay_bundle_20261107_v2`, the sole remote write location. After verification, the same SSH session reads the size and mtime and computes SHA-256 for the fixed source file `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_diag_task_20261106_v2/progress/last_validation_state.pt`. The snapshot read cap is 128 MiB. The receipt contains metadata and hashes only. The upload plan allows 120 seconds of action time, 60 seconds of gate overhead and a 2 MiB return envelope. A passing receipt requires the 44 verified hashes and the snapshot proof.

## User approval

Before approving, run this read-only command on the server yourself and check the other mainline’s processes.

```sh
ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args
```

If the check supports R1 and you approve, return the following approval and confirmation.

> I explicitly approve `a4_raw_replay_bundle_20261107_v2` ATTEMPT1 for one upload under final plan SHA-256 `d7ae339800ec4f0ef372748656f5c8ff291b3c8446ef5b61638c021d3b303a28`, bound to Claude v1 BLOCK SHA-256 `c054419bde587f86f8d0f6c3d659e03663e3246bb48e030183f96d0549d8e8b1` and Claude v2 PASS SHA-256 `8c156c5d866f567fbf9f1a90782f1921ed2ae92adc3d7a2e3c6bee81ab957d28`.
>
> stat and SHA-256 the fixed source raw validation snapshot after upload; read only
>
> R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the upload window.

## Execution method after explicit approval

Record the user’s approval verbatim. Bind it to this request, the final plan and the gate-readable review record after checking the hashes of both original reviews. Verify the existing v13 gate prerequisites using current VPN, clock, quiet-window, occupancy, coexistence and local wake confirmations. Set `other_mainline_gpu_job_or_waiter_running_user_confirmed` to `false` only from the user’s R1 confirmation.

Use the exact command below once with `sandbox_permissions="require_escalated"` from `D:\Codex\Skillformer`.

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\a4_action_runner_v13.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\REPLAY_BUNDLE_UPLOAD_FINAL_V2.json' --plan-sha256 d7ae339800ec4f0ef372748656f5c8ff291b3c8446ef5b61638c021d3b303a28
```

Save the exact command, escalation disposition and runner outcome in the method record. Retain the runner’s `A4_ACTIONS/a4_raw_replay_bundle_20261107_v2/ATTEMPT1/METHOD.json` with the receipt and gate audits. After approval, use gate v13 to init locked, open once, invoke the runner, then close before validating and registering the result.

No retry, no cleanup, no automatic reconnect. Keep `read2-final-20261105-hold` in place. Launch and readback each require separate explicit approval later. Diagnostic outputs are scoped to diagnosis.

## Review items to carry forward

- N6 is queued for the next version to replace observation-hook `assert` checks with `require`.
- N7 belongs in the diagnostic report. Interpret the first nonfinite step’s c comparison as an eval measurement at the same weights with dropout disabled. Training-mode overflow remains a separate observation.
- N8 belongs in the diagnostic report. Record CUDA precision health, observed memory and progress within the 3,600-second launch budget using the actual run evidence, including `precision_health` and `truncation`.
