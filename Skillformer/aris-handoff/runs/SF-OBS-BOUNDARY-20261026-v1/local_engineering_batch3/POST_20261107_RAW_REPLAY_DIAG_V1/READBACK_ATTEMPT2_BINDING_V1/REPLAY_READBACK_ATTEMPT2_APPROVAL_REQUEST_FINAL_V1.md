# Raw replay v2 readback ATTEMPT2 approval request

`a4_raw_replay_readback_20261107_v2` · ATTEMPT2 · `SF-OBS-BOUNDARY-20261026-v1` · Awaiting Claude review and separate explicit user approval.

| Binding | SHA-256 |
|---|---|
| [ATTEMPT2 final plan](REPLAY_READBACK_ATTEMPT2_FINAL_V1.json) | `1adae4582bdec51666835a392066b9c80b5a3044d62869ce4c6e7de12c26303f` |
| [ATTEMPT1 final plan](../READBACK_BINDING_V2/REPLAY_READBACK_FINAL_V2.json) | `6dfe96ed126906ade94c043fb20c6f4c02eb8909c42bf5ad058bfc33af790511` |
| [ATTEMPT1 failure acceptance](../READBACK_EXECUTION_V2/ACCEPTANCE_V1.json) | `efaedef7e54f08a166c7a161bbe888d8a3ad148fce770d7ec4e9a90cddea41f8` |
| [ATTEMPT1 readback review](../READBACK_BINDING_V2/CLAUDE_REPLAY_READBACK_REVIEW_V1.md) | `38506fd3b439c4e56eae2222640d4eea992572ed6b3f8deaf21dfe076ebd14c2` |
| [Registered launch acceptance](../LAUNCH_EXECUTION_V2/ACCEPTANCE_V1.json) | `c2abd92f1ff1f91657ce32b13b72ac31d3fb343efcea6544a74a1bd6844fd551` |
| [Registered launch receipt](../A4_ACTIONS/a4_raw_replay_task_20261107_v2/ATTEMPT1/stdout.bin) | `e372cbc083d2870090b63ad6e6dd10640aa80976bea83cfd8b067e22626ee4ec` |
| [Claude launch review](../LAUNCH_BINDING_V2/CLAUDE_REPLAY_LAUNCH_REVIEW_V1.md) | `f048d52dad25963c72b3bafb25f4e11b2e6db582508e0441e21fecd3f56301da` |
| [Field-by-field comparison](FIELD_DIFF_READBACK_ATTEMPT2_V1.json) | `aa2ced1deecde77ce2bdb60cdbf836e3c98f1c03f971a036472f49d1aaf91f25` |
| [ATTEMPT2 local driver](../a4_readback_attempt2_v1.py) | `3c677190155f98482555415075a4d1ff106ae9f8f8e02fe7f8dc20087a7cf422` |
| [Policy-copy test evidence](../test-evidence/RB2_18e5ad895cb55f68/SUMMARY.json) | `71251aa98cb883970c0e190eba11f485c6278b4e48d4e568ed4fa8cf06911179` |

ATTEMPT1 is locked and recorded as `READBACK_FAILED`. SSH port 22 timed out with exit 255 and returned zero bytes. The user has since confirmed SSH reachability. The target remains the registered launch marker `a4_raw_replay_task_20261107_v2:1:92024cd4a67cd86ad1415afd19201556` and remote launch document SHA-256 `19149b85a29f28635380b97c809107b5d3662918316976b85c6df15ca54bb126`.

| Field changed from ATTEMPT1 | Class | Change |
|---|---|---|
| `attempt_number` | Attempt identity | Implicit 1 → explicit 2 |
| `prior_attempt_acceptance.path` | Mechanically derived pin | Exact ATTEMPT1 failure acceptance path |
| `prior_attempt_acceptance.sha256` | Mechanically derived pin | Exact ATTEMPT1 failure acceptance SHA-256 |
| `chain_sha256.a4_readback_attempt2_v1.py` | Mechanically derived pin | SHA-256 of the local driver for this single second attempt |

The existing v13 gate fixes approval and record paths to ATTEMPT1. The pinned local driver handles ATTEMPT2 for this exact failed entry, preserves the original policy row under `prior_attempt`, and writes a separate exclusive ATTEMPT2 evidence directory. It uses the original v13 remote payload, SSH command and wire validation. The synthetic tests used policy copies and injected SSH. They checked that the remote configuration differs only in the final plan SHA, a second invocation is refused, and both transport failure and an unresolved reply retain occupancy and the hold.

## Scope and result

The entry, target, process scan and `unitraj_av2_v1` protection follow ATTEMPT1. The plan retains 120 s action time, 60 s gate overhead and a 16 MiB return envelope. Optional diagnostics are limited to `replay/diag.json` and `replay/steps.jsonl`, up to 8 MiB combined, with the existing 64 KiB cap on `diag.json`. The reviewed envelope includes the required gate evidence.

Record the returned state as-is. An authenticated terminal result and an independent scan with zero matches, unreadable entries and unknown entries are both required for local reconciliation to release task occupancy. Record `RUNNING_BY_READBACK` with occupancy retained. On an unresolved result or failure, retain occupancy and `read2-final-20261105-hold`. If ATTEMPT2 fails, record the failure and stop. The user decides the next step.

## User approval after Claude review

Before approving, run the following read-only command yourself and check the other mainline’s processes.

```sh
ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args
```

If Claude passes the ATTEMPT2 review and the check supports R1, return this approval and confirmation.

> I explicitly approve `a4_raw_replay_readback_20261107_v2` ATTEMPT2 for one readback under final plan SHA-256 `1adae4582bdec51666835a392066b9c80b5a3044d62869ce4c6e7de12c26303f`, bound to ATTEMPT1 final plan SHA-256 `6dfe96ed126906ade94c043fb20c6f4c02eb8909c42bf5ad058bfc33af790511`, ATTEMPT1 failure acceptance SHA-256 `efaedef7e54f08a166c7a161bbe888d8a3ad148fce770d7ec4e9a90cddea41f8`, and registered launch marker `a4_raw_replay_task_20261107_v2:1:92024cd4a67cd86ad1415afd19201556`.
>
> read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
>
> read replay/diag.json and replay/steps.jsonl as optional raw diagnostic bytes (8 MiB combined)
>
> R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the readback window.

## Execution method after explicit approval

Bind Claude’s ATTEMPT2 review PASS and the user’s approval verbatim to this request and plan. Recheck the prior failure, target marker and existing VPN, clock, quiet-window, occupancy, coexistence, K mutex and local wake prerequisites. Use the local driver’s `prepare` and `open` modes once each with fresh policy SHA and audit bindings.

Run this exact command once with `sandbox_permissions="require_escalated"` from `D:\Codex\Skillformer`.

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\a4_readback_attempt2_v1.py' run --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\READBACK_ATTEMPT2_BINDING_V1\REPLAY_READBACK_ATTEMPT2_FINAL_V1.json' --plan-sha256 1adae4582bdec51666835a392066b9c80b5a3044d62869ce4c6e7de12c26303f
```

Save the exact command, escalation disposition and runner outcome in the method record. Retain `A4_ACTIONS/a4_raw_replay_readback_20261107_v2/ATTEMPT2/METHOD.json`, the gate audits and any receipt. Close before validating and registering the result. Apply the occupancy rules above.

No retry, no cleanup, no automatic reconnect. Keep the hold. A failed ATTEMPT2 ends this authorization.
