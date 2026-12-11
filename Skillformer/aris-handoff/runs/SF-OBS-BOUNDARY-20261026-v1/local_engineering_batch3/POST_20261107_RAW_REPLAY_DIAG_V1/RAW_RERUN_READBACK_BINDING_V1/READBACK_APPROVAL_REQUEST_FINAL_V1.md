# A4 formal raw rerun · Final readback approval request

`a4_raw_readback_20261107_v1` · ATTEMPT1 · `SF-OBS-BOUNDARY-20261026-v1` · Awaiting Claude review and separate explicit user approval.

| Binding | SHA-256 |
| --- | --- |
| [Final readback plan](READBACK_FINAL_V1.json) | `615b018b43fe9a1b06ec3c4edc334d4f09b039d296960fbcc6c844471b254489` |
| [Reviewed readback draft](../RAW_RERUN_V1/READBACK_DRAFT.json) | `83ae8260f547991557a06e445446b8e77bec8cc1c7e525aa7ea247358e14aca9` |
| [Field changes and binding evidence](READBACK_BINDING_V1.json) | `aebe9477545f3a4552cba217d17dd7f4d95a5fee4e4026978b3505bdd6478b0d` |
| [Registered launch acceptance](../RAW_RERUN_LAUNCH_EXECUTION_V1/ACCEPTANCE_V1.json) | `1e6b7d3d454821f5172609ee042c3f7c20f3951a38e5839c2ffffb1707a57490` |
| [Registered launch plan](../RAW_RERUN_LAUNCH_BINDING_V1/LAUNCH_FINAL_V1.json) | `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b` |
| [Launch receipt](../A4_ACTIONS/a4_raw_task_20261107_v1/ATTEMPT1/stdout.bin) | `59c752e000df186b2c978d2e5bc477828b314dd414e6d56c8a2f8b10a652c0ed` |
| [Launch registration audit](../RAW_RERUN_LAUNCH_EXECUTION_V1/POLICY_RECORD_RESULT_AUDIT_V1.json) | `171176039f08a49aafe07d5d1cad2cb4e83094084c1176ea2d7128f635c9c640` |
| [Claude launch approval review](../RAW_RERUN_LAUNCH_BINDING_V1/CLAUDE_RAW_RERUN_LAUNCH_APPROVAL_REVIEW_V1.md) | `7ba095b1feaae587049631c7a53159d1d591e4d7040435f3023ce4c83ad7f447` |

The registered launch marker is `a4_raw_task_20261107_v1:1:63a19000aa9f9f2591a599687e7d072b`. The readback covers the pinned raw task root and the reviewed independent same-account process scan. The saved launch receipt, marker and registered `LAUNCHED` row were revalidated locally.

**N18 allowed limit change.** `/limits/action_seconds` changes from 120 to **300 s**. The 64 MiB serialized return envelope, 60 s gate overhead and reviewed scope are retained. The derived SSH transport limit is 611 s, the runner wall limit is 656 s, and the full v14 authorization budget before the approval margin is 907 s.

| JSON pointer | Classification | Before → after |
| --- | --- | --- |
| `/status` | Allowed readiness | `DRAFT` → `READY_FOR_SEPARATE_USER_APPROVAL` |
| `/payload/target_plan/path` | Derived registered launch pin | `RAW_RERUN_V1/LAUNCH_DRAFT.json` → `RAW_RERUN_LAUNCH_BINDING_V1/LAUNCH_FINAL_V1.json` |
| `/payload/target_plan/sha256` | Derived registered launch pin | `318d4555d01eca60f1f46307ff8f89c08404ca5295c300a5b5c1551f720f3564` → `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b` |
| `/payload/target_plan_sha256` | Derived registered launch pin | `318d4555d01eca60f1f46307ff8f89c08404ca5295c300a5b5c1551f720f3564` → `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b` |

Suggested earliest readback is **2026-11-07 18:45 Taipei**. This is a scheduling estimate. The task may still be running at that time.

## User approval after Claude review

Run this read-only command yourself before approving and check the other mainline's processes.

```sh
ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args
```

```text
I explicitly approve `a4_raw_readback_20261107_v1` ATTEMPT1 for one readback under final plan SHA-256 `615b018b43fe9a1b06ec3c4edc334d4f09b039d296960fbcc6c844471b254489`, bound to registered launch acceptance SHA-256 `1e6b7d3d454821f5172609ee042c3f7c20f3951a38e5839c2ffffb1707a57490`, final launch plan SHA-256 `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b`, launch receipt SHA-256 `59c752e000df186b2c978d2e5bc477828b314dd414e6d56c8a2f8b10a652c0ed`, launch marker `a4_raw_task_20261107_v1:1:63a19000aa9f9f2591a599687e7d072b`, and Claude launch approval review SHA-256 `7ba095b1feaae587049631c7a53159d1d591e4d7040435f3023ce4c83ad7f447`. No retry, no cleanup, no automatic reconnect. Keep `read2-final-20261105-hold` in effect.

read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes

retain only pid, comm, ppid and starttime for unknown processes

read training/gradient_norm_zeroed.jsonl as optional raw evidence within the approved output and readback caps

R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the readback window.
```

## Execution and occupancy

Bind the new Claude readback review PASS and the user's approval verbatim. Verify current VPN evidence, the clock, local wake, K mutex, coexistence and the v14 quiet-window requirement. Fully lock on init, then open once. Apply `sandbox_permissions="require_escalated"` to the exact runner command below once from `D:\Codex\Skillformer`.

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\a4_action_runner_v14.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\RAW_RERUN_READBACK_BINDING_V1\READBACK_FINAL_V1.json' --plan-sha256 615b018b43fe9a1b06ec3c4edc334d4f09b039d296960fbcc6c844471b254489
```

Save the exact command, escalation disposition, invocation count, outcome and available dual timestamps in the method record. Retain the runner `METHOD.json`, gate audits, census and returned evidence. Close the gate before inspecting and registering the result.

Release target occupancy through v14 reconciliation only after terminal authentication, successful readback registration, and an independent census with zero matches, zero unreadable and zero unknown. Record `RUNNING_BY_READBACK`, an unresolved outcome or transport failure as observed and preserve target occupancy. Keep the separate `read2-final-20261105-hold` active. No retry, no cleanup, no automatic reconnect.

Claude review requested for the registered launch bindings, N18 change, verbatim scopes and occupancy rules. Please record verdict, reviewer identity, model family and whether the review is fresh.
