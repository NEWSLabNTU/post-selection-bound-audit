# Raw replay v2 readback approval request

`a4_raw_replay_readback_20261107_v2` · ATTEMPT1 · `SF-OBS-BOUNDARY-20261026-v1` · Awaiting Claude review and separate explicit user approval.

| Binding | SHA-256 |
|---|---|
| [Final readback plan](REPLAY_READBACK_FINAL_V2.json) | `6dfe96ed126906ade94c043fb20c6f4c02eb8909c42bf5ad058bfc33af790511` |
| [Bound readback draft](../LAUNCH_BINDING_V2/REPLAY_READBACK_BOUND_DRAFT_V2.json) | `c79f63e41c04cee6d000443595b0b03f9ac5a31c13cb78eaf092e0675b1bf9f3` |
| [Registered launch acceptance](../LAUNCH_EXECUTION_V2/ACCEPTANCE_V1.json) | `c2abd92f1ff1f91657ce32b13b72ac31d3fb343efcea6544a74a1bd6844fd551` |
| [Registered launch receipt](../A4_ACTIONS/a4_raw_replay_task_20261107_v2/ATTEMPT1/stdout.bin) | `e372cbc083d2870090b63ad6e6dd10640aa80976bea83cfd8b067e22626ee4ec` |
| [Claude launch review, PASS](../LAUNCH_BINDING_V2/CLAUDE_REPLAY_LAUNCH_REVIEW_V1.md) | `f048d52dad25963c72b3bafb25f4e11b2e6db582508e0441e21fecd3f56301da` |
| [Registered final launch plan](../LAUNCH_BINDING_V2/REPLAY_LAUNCH_FINAL_V2.json) | `52b206c25a54aca737fa65087d354e89a956dadd677d30f3364ce862599d41a8` |
| [Field-by-field derivation](FIELD_DERIVATION_READBACK_FINAL_V2.json) | `18e2f6c236abfc7d690b5438dbbcc366ef269c5dade2ac31eb64acdc31357728` |

Target marker `a4_raw_replay_task_20261107_v2:1:92024cd4a67cd86ad1415afd19201556`. The registered remote launch document SHA-256 is `19149b85a29f28635380b97c809107b5d3662918316976b85c6df15ca54bb126`. Local verification revalidated the launch receipt and matched the registered marker, launch document hash and launch plan before building the readback payload.

| Field changed from the bound draft | Class | Change |
|---|---|---|
| `status` | Allowed semantic change | `DRAFT` → `READY_FOR_SEPARATE_USER_APPROVAL` |
| `payload.target_plan.path` | Mechanically derived pin | Bound launch draft path → registered final launch plan path |
| `payload.target_plan.sha256` | Mechanically derived pin | Bound launch draft SHA → registered final launch plan SHA |
| `payload.target_plan_sha256` | Mechanically derived pin | Bound launch draft SHA → registered final launch plan SHA |

## Readback scope and occupancy

The recommended earliest readback is **2026-11-07 at 13:10 Taipei time (05:10 UTC)**. Determine the task state from the single authenticated readback. The plan allows 120 s of action time, 60 s of gate overhead and a 16 MiB return envelope. The optional diagnostic files are limited to `replay/diag.json` and `replay/steps.jsonl`, with a combined cap of 8 MiB and the existing 64 KiB individual cap on `diag.json`. The reviewed envelope also carries the gate-required control and status evidence, including watchdog, stderr and GPU evidence where available.

Use the existing same-account process scan and marker match. The pinned process guard continues to protect the `unitraj_av2_v1` command line in the existing signal path. The readback itself is read-only. Release only the task occupancy through local reconcile after an authenticated terminal result and an independent scan with zero matches, unreadable entries and unknown entries. Record `RUNNING_BY_READBACK` as returned and retain occupancy. If the result is unresolved or transport fails, retain occupancy and record the result as-is. Keep `read2-final-20261105-hold` in place.

## User approval after Claude review

Before approving, run this read-only command yourself and check the other mainline’s processes.

```sh
ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args
```

If Claude passes this readback review and the check supports R1, return the following approval and confirmation.

> I explicitly approve `a4_raw_replay_readback_20261107_v2` ATTEMPT1 for one readback under final plan SHA-256 `6dfe96ed126906ade94c043fb20c6f4c02eb8909c42bf5ad058bfc33af790511`, bound to launch acceptance SHA-256 `c2abd92f1ff1f91657ce32b13b72ac31d3fb343efcea6544a74a1bd6844fd551`, launch receipt SHA-256 `e372cbc083d2870090b63ad6e6dd10640aa80976bea83cfd8b067e22626ee4ec`, launch marker `a4_raw_replay_task_20261107_v2:1:92024cd4a67cd86ad1415afd19201556`, and Claude launch review SHA-256 `f048d52dad25963c72b3bafb25f4e11b2e6db582508e0441e21fecd3f56301da`.
>
> read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
>
> read replay/diag.json and replay/steps.jsonl as optional raw diagnostic bytes (8 MiB combined)
>
> R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the readback window.

## Execution method after explicit approval

Bind Claude’s readback review PASS and the user’s approval verbatim to this request and plan. Verify the registered launch binding and the current v13 VPN, clock, quiet-window, occupancy, coexistence, K mutex and local wake prerequisites at open.

Use this exact command once with `sandbox_permissions="require_escalated"` from `D:\Codex\Skillformer`.

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\a4_action_runner_v13.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\READBACK_BINDING_V2\REPLAY_READBACK_FINAL_V2.json' --plan-sha256 6dfe96ed126906ade94c043fb20c6f4c02eb8909c42bf5ad058bfc33af790511
```

Record the exact command, escalation disposition and runner outcome. Retain `A4_ACTIONS/a4_raw_replay_readback_20261107_v2/ATTEMPT1/METHOD.json`, the gate audits and receipt. Init locked after approval, open once, invoke the runner, then close before validating and registering the result. Apply only the occupancy rules above.

No retry, no cleanup, no automatic reconnect. Keep the hold. The returned replay files are diagnostic evidence.
