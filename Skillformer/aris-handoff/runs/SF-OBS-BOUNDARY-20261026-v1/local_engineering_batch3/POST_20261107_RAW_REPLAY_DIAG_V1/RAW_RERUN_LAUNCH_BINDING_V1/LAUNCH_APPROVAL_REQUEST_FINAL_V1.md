# A4 formal raw rerun · Final launch approval request

`a4_raw_task_20261107_v1` · ATTEMPT1 · `SF-OBS-BOUNDARY-20261026-v1` · Awaiting Claude review and separate explicit user approval.

| Binding | SHA-256 |
| --- | --- |
| [Final launch plan](LAUNCH_FINAL_V1.json) | `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b` |
| [Reviewed launch draft](../RAW_RERUN_V1/LAUNCH_DRAFT.json) | `318d4555d01eca60f1f46307ff8f89c08404ca5295c300a5b5c1551f720f3564` |
| [Final task spec](TASK_SPEC_FINAL_V1.json) | `d570ef9adbdbfae9154940b846737c2354c847de142476e6c36e1065357ab484` |
| [Final task projection](TASK_POLICY_FINAL_V1.json) | `8af2d6c9582cbb833608c6da1a9b7698b197b7f4e969ee464da8fd101d78de32` |
| [Unchanged training request](../RAW_RERUN_V1/training_request.json) | `cf129182e36f6390c2a7ce34f443b6a53d08ef1d728ab8dd45a10b8a23d4e807` |
| [Field diff and binding evidence](LAUNCH_BINDING_V1.json) | `a06e0d03146eda409553caafd300e4fdc887fdb0b77859bf0c2e517d2c21c355` |
| [Claude raw rerun delivery PASS](../CLAUDE_RAW_RERUN_DELIVERY_REVIEW_V1.md) | `4cce64457c4acf4382ff073885fef6661e5453c43e12a435d74970db9baf2333` |
| [Claude upload approval review PASS](../RAW_RERUN_UPLOAD_BINDING_V1/CLAUDE_RAW_RERUN_UPLOAD_APPROVAL_REVIEW_V1.md) | `04203d06b768200a3fb01436c0d9b28e4390ee0d4be276e3e7893781928602cb` |
| [Registered upload acceptance](../RAW_RERUN_UPLOAD_EXECUTION_V1/ACCEPTANCE_V1.json) | `c372196d3e9796ce5776df322f6ef9fbaee2055546693fc8814bb33714a39f85` |
| [Upload receipt](../A4_ACTIONS/a4_raw_bundle_20261107_v1/ATTEMPT1/stdout.bin) | `18173e69ba2e05bb249d5361dc52b34a4af2431959096a61437ae3c6ec6c899c` |
| [Upload record-result audit](../RAW_RERUN_UPLOAD_EXECUTION_V1/POLICY_RECORD_RESULT_AUDIT_V1.json) | `fb4fb2598dfca923f4a9f27cbb66c1334390a1f01e367fab5a36847eb0471953` |
| [Clock measurement](../../CLOCK_GENERIC_V1/scaleout_clock_remeasure_raw1107b/CLOCK_MEASURE_ATTEMPT1/clock_measurement.json) | `b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a` |
| [Clock record-result audit](../../CLOCK_GENERIC_V1/scaleout_clock_remeasure_raw1107b/POLICY_RECORD_RESULT_AUDIT_V1.json) | `305f9a292639a1b462f4c2d69ece53002c0edc5478254cb5b4fb150c07746573` |

## Reviewed scope and field changes

The registered upload matched all 39 file hashes. The launch uses the accepted D0/V0 stores and the pinned historical codec-1 predecessor. The task is A4 calibration only, stage `raw`, full observations, seed 1001, 19,200 updates, learning rate 3e-4, trainer v4, and `diagnostic_observation=false`. It binds preregistration SHA-256 `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6`.

The task limit is 36,000 s, with 60 s gate overhead and a 300 s handshake cap. Output is capped at 44 MiB and the task return envelope at 60 MiB. The shared-card rule requires at least **9,216 MiB free** at startup and at the post-load check, with the existing 7,168 MiB cap and 2,048 MiB reserve. On insufficient capacity, record the chain's result and stop without polling or preemption.

| Document | JSON pointer | Classification | Before → after |
| --- | --- | --- | --- |
| plan | `/payload/files/task_policy.json/path` | mechanically_derived_pin | `RAW_RERUN_V1/task_policy.json` → `RAW_RERUN_LAUNCH_BINDING_V1/TASK_POLICY_FINAL_V1.json` |
| plan | `/payload/files/task_policy.json/sha256` | mechanically_derived_pin | `9f04f8291977ff155e7a6153e0cb9e60f6ae9c483421266d2a9b4f87f1f8b1fd` → `8af2d6c9582cbb833608c6da1a9b7698b197b7f4e969ee464da8fd101d78de32` |
| plan | `/payload/files/task_spec.json/path` | mechanically_derived_pin | `RAW_RERUN_V1/task_spec.json` → `RAW_RERUN_LAUNCH_BINDING_V1/TASK_SPEC_FINAL_V1.json` |
| plan | `/payload/files/task_spec.json/sha256` | mechanically_derived_pin | `68b7dde7c160ff7da8110152327d02228ff4adc8cad7290271fbff1083f29c60` → `d570ef9adbdbfae9154940b846737c2354c847de142476e6c36e1065357ab484` |
| plan | `/status` | allowed_status | `DRAFT` → `READY_FOR_SEPARATE_USER_APPROVAL` |
| projection | `/calibration_pilot/authorized` | allowed_authorization_flag | `false` → `true` |
| projection | `/calibration_pilot/expires_at` | allowed_projection_expiry | `null` → `2026-11-08T02:57:20+08:00` |
| projection | `/calibration_pilot/gpu_startup_queries_and_run_authorized` | allowed_authorization_flag | `false` → `true` |
| spec | `/controls/policy/sha256` | mechanically_derived_pin | `9f04f8291977ff155e7a6153e0cb9e60f6ae9c483421266d2a9b4f87f1f8b1fd` → `8af2d6c9582cbb833608c6da1a9b7698b197b7f4e969ee464da8fd101d78de32` |
| spec | `/per_task_user_execution_authorized` | allowed_authorization_flag | `false` → `true` |
| spec | `/status` | allowed_status | `DRAFT` → `READY_FOR_SEPARATE_USER_APPROVAL` |

The two local file paths in the table are abbreviated to their parent and filename. The binding evidence records full before/after values for all 11 changes. The training request is byte-identical to the reviewed draft. Local validation rechecked the saved upload receipt, policy dependencies, final plan and controls, and compiled the runner payload without opening a gate or invoking SSH.

## N19 timing

The planning assumption is **2026-11-07 16:00:00 Taipei**. The pinned projection expires 11 hours later in Taipei-equivalent time, at **2026-11-08 02:57:20 UTC+08:00 on the server clock**, equivalent to **03:00:00 Taipei** under the bound measurement. The server-minus-local offset is −160 s and RTT is 1.407 s.

| Quantity | Value |
| --- | --- |
| Full v14 authorization budget `L` | 36,575 s |
| Approval margin `M = ceil(RTT) + 330` | 332 s |
| Local approval expiry `E` | 2026-11-08 03:05:32 Taipei |
| Server approval expiry `S = E − 160 s` | 2026-11-08 03:02:52 UTC+08:00 on the server clock |
| Server cutoff `S − M` and pinned projection expiry `P` | 2026-11-08 02:57:20 UTC+08:00 on the server clock |
| Local-expiry bound `E − L − M` | 2026-11-07 16:50:25 Taipei |
| Projection bound `P − (S − E) − L` | 2026-11-07 16:50:25 Taipei |

**Open strictly before 2026-11-07 16:50:25 Taipei.** The runner must also start before that bound. Aim to open by 16:45 to leave time for the escalation and runner startup. The v14 timing check accepted one second before the bound and refused equality using local fixtures. The actual quiet-window confirmation must be at least 616 minutes and cover the action and task window. Use the bound clock record. If the timing, clock or current runtime confirmations fail the gate, stop and return for review and approval of a revised plan if needed.

## User approval after Claude review

Before approving, run this read-only process check yourself. Confirm R1 from the output and provide current VPN, local wake, K mutex, quiet-window and coexistence facts. The upload's 60-minute confirmation covered that upload.

```sh
ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args
```

```text
I explicitly approve `a4_raw_task_20261107_v1` ATTEMPT1 for one launch under final plan SHA-256 `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b`, bound to the Claude raw rerun delivery review SHA-256 `4cce64457c4acf4382ff073885fef6661e5453c43e12a435d74970db9baf2333`, the registered upload acceptance SHA-256 `c372196d3e9796ce5776df322f6ef9fbaee2055546693fc8814bb33714a39f85`, and the `scaleout_clock_remeasure_raw1107b` clock measurement SHA-256 `b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a`. I approve the task projection expiry of 2026-11-08 02:57:20 UTC+08:00 on the server clock and the launch window ending strictly before 2026-11-07 16:50:25 Taipei. No retry, no cleanup, no automatic reconnect. Keep `read2-final-20261105-hold` in effect.

read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1

retain only pid, comm, ppid and starttime for unknown processes

R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the launch and task window.
```

## Execution method after explicit approval

Bind the new Claude launch approval review PASS and the user's approval verbatim to this request and final plan. Confirm the live v14 prerequisites and bind the VPN evidence and clock record. Use gate v14 SHA-256 `c106a1b83f0220e3efbb9431692ac447eea6a412e0766040980bbe87cd1f0c6a` for full-lock init, then open once. Run the exact command below once from `D:\Codex\Skillformer` with `sandbox_permissions="require_escalated"` for the launch runner. Runner SHA-256 is `59dfb5e92efaa7ae4a37dbf085954e437c375923e30eba3478e6d7764a3efaf1`.

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\a4_action_runner_v14.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\RAW_RERUN_LAUNCH_BINDING_V1\LAUNCH_FINAL_V1.json' --plan-sha256 3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b
```

Save a method record with the exact command, escalation disposition, invocation count, runner outcome, and local and server times from the recorded evidence. Retain the runner's `A4_ACTIONS/a4_raw_task_20261107_v1/ATTEMPT1/METHOD.json` and the gate audits. On return, close the gate first, then validate the handshake and record its actual result using v14. A verified running handshake records `LAUNCHED`. A launch with unknown status retains the task's occupancy under the existing rules.

No retry, no cleanup, no automatic reconnect. Keep `read2-final-20261105-hold` in effect. After launch registration, prepare the final readback plan with the actual registered launch binding and marker. List the N18 action time change from 120 s to 300 s as the allowed limit change, keep the 64 MiB envelope, and derive the corresponding timeouts. Readback requires separate Claude review and explicit user approval.

Claude review requested for the 11-field allowlist, the upload and clock bindings, the N19 timing arithmetic, and the verbatim launch scopes. Please record the verdict, reviewer identity, model family and whether the review is fresh.
