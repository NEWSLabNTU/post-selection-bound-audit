# Formal raw rerun · Readback ATTEMPT2 approval request

`a4_raw_readback_20261107_v1` · `SF-OBS-BOUNDARY-20261026-v1` · One readback, awaiting Claude review and explicit user approval.

| Binding | SHA-256 |
| --- | --- |
| [ATTEMPT2 final plan](READBACK_ATTEMPT2_FINAL_V1.json) | `cc3bdf6b4184702190e2f1396a22943aec88cd01640ca2a59e3d00203b2b63f9` |
| [ATTEMPT1 final plan](../RAW_RERUN_READBACK_BINDING_V1/READBACK_FINAL_V1.json) | `615b018b43fe9a1b06ec3c4edc334d4f09b039d296960fbcc6c844471b254489` |
| [Registered ATTEMPT1 acceptance](../RAW_RERUN_READBACK_EXECUTION_V1/ACCEPTANCE_V1.json) | `8e9eab38a13db1c14feafc91eb63c2b5f4aca408a20032fcdbbbdc1bb35a294c` |
| [ATTEMPT1 approval review](../RAW_RERUN_READBACK_BINDING_V1/CLAUDE_RAW_RERUN_READBACK_APPROVAL_REVIEW_V1.md) | `daeb783993064269afe817259591557ace98e8dac236f8969a8e670351df20fd` |
| [Claude raw failure fact record](../CLAUDE_RAW_RERUN_FAILURE_NOTE_V1.md) | `6ede56b8f74ee5ee5019406ed66553ef04fd01dfbf6867c342667ac7412a3210` |
| [Registered launch plan](../RAW_RERUN_LAUNCH_BINDING_V1/LAUNCH_FINAL_V1.json) | `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b` |
| [Registered launch acceptance](../RAW_RERUN_LAUNCH_EXECUTION_V1/ACCEPTANCE_V1.json) | `1e6b7d3d454821f5172609ee042c3f7c20f3951a38e5839c2ffffb1707a57490` |
| [Field-by-field bindings](FIELD_DIFF_READBACK_ATTEMPT2_V1.json) | `64e60abcd9a2813a653dce211d7f98c56df9c5976fe3549480c93be656a31e61` |
| [ATTEMPT2 local driver](../a4_readback_attempt2_v2.py) | `d31955cce931e04d7594d4ea00f89fa1ba5d977e74460c2ebbae9dd6e290d063` |
| [Policy-copy tests](../test-evidence/R18e5bfed95e91240/SUMMARY.json) | `6611f12fd12878d40d785376d228d9bbbcc73d2b320bbb6fc84d25222cf7af40` |
| [Test entry point](../test_a4_readback_attempt2_v2.py) | `4a18dcd1e364eb64d89317597b587987adfb263628d31e763069e2f3f87f1ecd` |
| [Existing clock record](../../CLOCK_GENERIC_V1/scaleout_clock_remeasure_raw1107b/CLOCK_MEASURE_ATTEMPT1/clock_measurement.json) | `b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a` |

ATTEMPT1 is locked with `READBACK_PASS / UNRESOLVED`. The wire reported a failed training child, exit 2, with an element-level non-finite gradient at step 9,560 after 1,087 zeroed steps. The independent scan had 1 match, 0 unreadable and 2 unknown. Raw occupancy remains `LAUNCHED`. The target is the original raw launch, marker `a4_raw_task_20261107_v1:1:63a19000aa9f9f2591a599687e7d072b`. ATTEMPT2 is a new one-shot observation of the same task.

## Field-by-field comparison

| JSON pointer | Classification | Before → after |
| --- | --- | --- |
| `/attempt_number` | Allowed attempt identity | Implicit 1 → explicit 2 |
| `/prior_attempt_acceptance/path` | Derived acceptance pin | Absent → registered ATTEMPT1 acceptance path |
| `/prior_attempt_acceptance/sha256` | Derived acceptance pin | Absent → `8e9eab38a13db1c14feafc91eb63c2b5f4aca408a20032fcdbbbdc1bb35a294c` |
| `/chain_sha256/a4_readback_attempt2_v2.py` | Derived local driver pin | Absent → `d31955cce931e04d7594d4ea00f89fa1ba5d977e74460c2ebbae9dd6e290d063` |

The existing v14 entry point fixes attempt numbering and record paths to ATTEMPT1. The local v2 driver adapts the previously reviewed ATTEMPT2 design for this exact v14 unresolved result. It preserves the original row under `prior_attempt` and reserves an exclusive ATTEMPT2 evidence directory. It reuses the v14 remote program, SSH transport and receipt verifier. The remote configuration changes only the action plan SHA under identical runtime facts. Scope, target, action limit 300 s, gate overhead 60 s, return envelope 64 MiB, SSH transport 611 s and runner wall limit 656 s follow ATTEMPT1.

## Failure log and occupancy

For an authenticated `FAILED`, the existing v14 remote reader optionally collects `training/gradient_norm_zeroed.jsonl` under the existing 44 MiB task output cap and 64 MiB serialized envelope. It can omit the optional file if absent, unstable, too large or outside the remaining time/envelope. The local verifier binds its byte count and SHA and registers it as `FAILURE_RAW_BYTES`. It preserves a partial tail as evidence. `UNRESOLVED` uses the narrower failure-metadata allowlist and does not return that file. No remote or training code change is needed for the authenticated failure case. [Remote collection](../a4_detached_remote_v8.py#L308), [local acceptance](../a4_detached_accept_v7.py#L117), [test evidence](../test-evidence/R18e5bfed95e91240/SUMMARY.json).

Close the readback gate before validation and registration. Reconcile and release raw occupancy only when the v14 verifier authenticates a terminal result and the independent scan has zero matches, zero unreadable and zero unknown. For `RUNNING_BY_READBACK`, unresolved replies, failed verification or transport errors, register the result as observed and leave target occupancy unchanged. Keep `read2-final-20261105-hold` active. No retry, no cleanup, no automatic reconnect. The user decides the next step if ATTEMPT2 does not resolve the task. An authenticated `FAILED` supplies failure evidence and still does not satisfy the ordinary raw `COMPLETE` requirement for output_only launch. Any later use of an ATTEMPT2 registration by the existing output_only v15 dependency reader needs a separate review because that reader currently loads a v14 ATTEMPT1 plan.

## Taipei schedule and clock

Suggested time **2026-11-08 09:00 Taipei**, after the expected watchdog hard deadline overnight. Confirm the recorded task watchdog is no longer present in the user's own process check before consuming the one attempt. The gate uses the separate scan in the readback receipt for authentication.

The registered clock record is valid at 09:00 under v14's 24-hour age check. Its age window ends at **2026-11-08 15:29:19.415591 Taipei**, computed from `local_before_utc`. Verify freshness at open and runner startup. If it has expired at either check, stop before SSH. A fresh clock measurement requires separate explicit approval. Bind the actual approved clock, VPN evidence, quiet-window, local wake, K mutex, coexistence and R1 facts at execution.

## User approval after Claude review

Before approving, run this read-only process check yourself. Check the other mainline and the recorded watchdog (PID 4176593, recorded starttime 16622864).

```sh
ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args
```

```text
I explicitly approve `a4_raw_readback_20261107_v1` ATTEMPT2 for one readback under final plan SHA-256 `cc3bdf6b4184702190e2f1396a22943aec88cd01640ca2a59e3d00203b2b63f9`, bound to ATTEMPT1 final plan SHA-256 `615b018b43fe9a1b06ec3c4edc334d4f09b039d296960fbcc6c844471b254489`, registered ATTEMPT1 acceptance SHA-256 `8e9eab38a13db1c14feafc91eb63c2b5f4aca408a20032fcdbbbdc1bb35a294c`, the Claude failure fact record SHA-256 `6ede56b8f74ee5ee5019406ed66553ef04fd01dfbf6867c342667ac7412a3210`, and registered launch marker `a4_raw_task_20261107_v1:1:63a19000aa9f9f2591a599687e7d072b`. No retry, no cleanup, no automatic reconnect. Keep `read2-final-20261105-hold` in effect.

read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes

retain only pid, comm, ppid and starttime for unknown processes

read training/gradient_norm_zeroed.jsonl as optional raw evidence within the approved output and readback caps

R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the readback window.
```

## Execution method after explicit approval

Bind the new Claude ATTEMPT2 review PASS and the user's verbatim approval to this request and final plan. Use the local driver's `prepare` and `open` modes with fresh policy SHA and audit bindings, once each. Run only the exact command below once from `D:\Codex\Skillformer` with `sandbox_permissions="require_escalated"`.

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\a4_readback_attempt2_v2.py' run --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\RAW_RERUN_READBACK_ATTEMPT2_BINDING_V1\READBACK_ATTEMPT2_FINAL_V1.json' --plan-sha256 cc3bdf6b4184702190e2f1396a22943aec88cd01640ca2a59e3d00203b2b63f9
```

Save the exact command, escalation disposition, invocation count, exit and dual timestamps in a method record. Preserve the runner's `A4_ACTIONS/a4_raw_readback_20261107_v1/ATTEMPT2/METHOD.json`, gate audits, wire receipt and evidence. Perform local `close`, then inspect and `record-result`. Reconcile only under the rules above.

The local tests used policy copies and injected Popen. They checked byte-exact failure log return for authenticated `FAILED`, refusal with a nonzero census or missing watchdog proof, preservation on unresolved or SSH timeout, and one-shot history. Zero real SSH invocations. Please record the Claude verdict, reviewer identity, model family and whether the review is fresh.
