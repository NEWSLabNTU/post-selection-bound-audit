# Raw replay v2 launch approval request

`a4_raw_replay_task_20261107_v2` · ATTEMPT1 · `SF-OBS-BOUNDARY-20261026-v1` · Awaiting Claude review and separate explicit user approval.

| Binding | SHA-256 |
|---|---|
| [Final launch plan](REPLAY_LAUNCH_FINAL_V2.json) | `52b206c25a54aca737fa65087d354e89a956dadd677d30f3364ce862599d41a8` |
| [Reviewed v2 launch draft](../DRAFTS_V2/REPLAY_LAUNCH_DRAFT_V2.json) | `23a3e75137692c738650de56e5369099efd7c2f76f5473886d9c0f3328a0cb3e` |
| [Claude v1 review, BLOCK](../CLAUDE_RAW_REPLAY_DIAG_DELIVERY_REVIEW_V1.md) | `c054419bde587f86f8d0f6c3d659e03663e3246bb48e030183f96d0549d8e8b1` |
| [Claude v2 review, PASS](../CLAUDE_RAW_REPLAY_DIAG_DELIVERY_REVIEW_V2.md) | `8c156c5d866f567fbf9f1a90782f1921ed2ae92adc3d7a2e3c6bee81ab957d28` |
| [ATTEMPT1 upload acceptance](../UPLOAD_EXECUTION_V2/ACCEPTANCE_V1.json) | `8731bc4d3d6683ec7c602fde4f964b1bae18c77f250fb0c6f65b7119d381f5c1` |
| [Registered upload receipt](../A4_ACTIONS/a4_raw_replay_bundle_20261107_v2/ATTEMPT1/stdout.bin) | `8cf2e94700bc456021f36c1b9d555259e0b91e0584c18da67cbf2eed99aa6b20` |
| [Receipt derivation from derive_raw_replay_binding_v1.py](BINDING_DERIVATION_V1.json) | `45bebacc5962b05f1ec838e817e542f23e5a0e8c6fc9d15b3d3f9cce0341cb0c` |
| [Field-by-field derivation through final launch](FIELD_DERIVATION_FINAL_V2.json) | `2d25c06e8e4dbabbf5cb281951c2c06f189decd82d383b0b6f955e1668de21cd` |

## Scope and derivation for review

The accepted snapshot is `last_validation_state.pt` from `a4_raw_diag_task_20261106_v2`, SHA-256 `626c31fad14a1edf40b0b72f131d3d65a976283cb90e3833ca98f57b03906812`, 88,897,701 bytes. Its mtime of 2026-11-06 18:42:24 UTC falls inside the original child process window of 16:41:21–18:43:20 UTC, about 56 seconds before the child ended. This is consistent with the 276 steps after step 14,400.

The pinned derivation tool used the registered upload plan and original receipt bytes to derive the training request, projection, spec, launch draft and readback draft. The final field list records 14 allowed semantic changes and 12 mechanically derived pins, including their before and after values. The semantic changes bind the accepted snapshot and receipt and set launch readiness and a bounded per-task projection. The derived pins are file paths and SHA-256 values. The proposed projection expiry is **2026-11-07 15:00:00 at UTC+08:00 on the server clock**. It is pinned in the candidate plan and requires this request’s separate approval before it can take effect.

The final candidate retains the reviewed scope and limits. Replay uses the pinned step 14,400 snapshot and selected D0 training rows for steps 14,401–14,676, with the reviewed D0 integrity checks and predecessor metadata. The action budget is 3,600 s, gate overhead 60 s, handshake cap 300 s, GPU cap 7,168 MiB, and minimum free memory at startup and post-load 9,216 MiB. Diagnostic output is capped at 8 MiB and the launch return envelope at 2 MiB. Gate v13, runner v13 and stage v9 remain pinned. Local gate validation, predecessor checks and payload construction passed.

The derived readback stays a DRAFT bound to the derived launch draft. A later readback request will bind the registered final launch and require its own explicit approval. N7 and N8 carry into the diagnostic report as the dropout-off interpretation boundary and CUDA precision, memory and truncation evidence. [Bound readback draft](REPLAY_READBACK_BOUND_DRAFT_V2.json)

## User approval after Claude review

Run the following read-only command yourself before approving and check the other mainline’s processes.

```sh
ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args
```

If Claude passes the launch review and the check supports R1, return the following approval and confirmation.

> I explicitly approve `a4_raw_replay_task_20261107_v2` ATTEMPT1 for one launch under final plan SHA-256 `52b206c25a54aca737fa65087d354e89a956dadd677d30f3364ce862599d41a8`, bound to Claude v1 BLOCK SHA-256 `c054419bde587f86f8d0f6c3d659e03663e3246bb48e030183f96d0549d8e8b1`, Claude v2 PASS SHA-256 `8c156c5d866f567fbf9f1a90782f1921ed2ae92adc3d7a2e3c6bee81ab957d28`, and upload acceptance SHA-256 `8731bc4d3d6683ec7c602fde4f964b1bae18c77f250fb0c6f65b7119d381f5c1`. I approve the proposed projection expiry of 2026-11-07 15:00:00 UTC+08:00 on the server clock.
>
> read only the pinned raw replay snapshot and selected D0 training rows; diagnostic replay only, no retry
>
> read D0 identity and timing metadata and hash complete touched D0 store files for integrity
>
> read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
>
> R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the launch and task window.

## Execution method after explicit approval

Bind Claude’s launch review PASS and the user’s approval verbatim to this request and plan. Verify the v13 VPN, clock, occupancy, local wake, K mutex, coexistence and quiet-window prerequisites at open. The quiet window for this plan requires at least 68 minutes. Compute the approval expiry from the verified clock offset and v13 margin so the server cutoff covers the pinned projection expiry and the projection leaves the full required action window. If the gate can no longer fit that window, return for a new plan SHA, review and approval.

Use this exact command once with `sandbox_permissions="require_escalated"` from `D:\Codex\Skillformer`.

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\a4_action_runner_v13.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\LAUNCH_BINDING_V2\REPLAY_LAUNCH_FINAL_V2.json' --plan-sha256 52b206c25a54aca737fa65087d354e89a956dadd677d30f3364ce862599d41a8
```

Record the exact command, escalation disposition and runner outcome. Retain the runner’s `A4_ACTIONS/a4_raw_replay_task_20261107_v2/ATTEMPT1/METHOD.json` and the gate audits. Init locked after approval, open once, invoke the runner, then close before validating and registering the launch handshake.

No retry, no cleanup, no automatic reconnect. Keep `read2-final-20261105-hold` in place. Readback requires its own explicit approval. Diagnostic outputs are scoped to diagnosis.
