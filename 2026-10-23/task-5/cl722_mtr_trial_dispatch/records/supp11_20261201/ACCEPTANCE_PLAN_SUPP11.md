# CL722 Supplement 11 candidate acceptance

Tier 2 - This plan prepares exact future launch candidates. A wrong ancestry exemption could interfere with registered work. A wrong continuation could invalidate retained data. The saved process snapshot, unchanged source certificates and refusal cases provide the recovery evidence.
Action: none

The governing scope is Supplement 11. This pass executes local saved-metadata and small-stream cases. The candidate deployment, process switch and relay launch entries are submitted for the next review. [C01]

The checking script is `check_supp11_candidates.py`, SHA-256 `c2c21c73f85f00c431dcd9199faba7b36e1fa1c9386d87ac14853463aa500aa5` [C02]. Its definitions are extracted from the generated candidate files. The plan digest is recorded before its first invocation. [C02]

| Property | Origin and checker | Passing case | Single-field failure case |
| --- | --- | --- | --- |
| Late controller inheritance | Supplement 11 §2, `check_chain` | Actual saved launcher, driver and GPU descendants permit the same run | Worker command names draw 01 in place of 02  [C01][C02] |
| Startup identity | Supplement 11 §2, `check_chain` | PID, command, boot and start ticks match the recorded run | The same driver PID has a different start tick  [C01][C02] |
| Ancestry and role | Supplement 11 §2, `check_chain` | Direct worker parent is the bound driver, whose parent is the launcher | Worker PPID differs, or the driver becomes a GPU process  [C01][C02] |
| Unknown compute | Supplement 11 §2, `check_chain` | Every relevant worker is classifiable within the chain | One worker command has an unknown compute module  [C01][C02] |
| Handoff gap | Supplement 11 §2, `check_chain` | A proven late chain keeps the same controller identities while workers hand off | Startup identity changes during the gap, or the gate has no prior late-chain proof  [C01][C02] |
| Audit and transfer ceiling | Supplement 11 §2, `check_chain` | Actual JobGate writes a process audit and retains the 48 MiB/s ceiling | A separate unknown owned GPU process creates a blocker  [C01][C02] |
| Durable failure evidence | Supplement 11 §3, `check_windows` | A measured normal window is persisted | A measured +11% window at the floor is persisted before refusal  [C01][C02] |
| Fresh timing | Supplement 11 §3, `check_windows` | New valid durations permit the original decision rule | Zero new durations persist a refusal  [C01][C02] |
| Threshold and finish identity | Supplement 11 §3, `check_windows` | Original +10% reduction and recorded normal completion | Abnormal terminal status or nonzero exit prevents normal completion  [C01][C02] |
| Original baseline | Supplement 11 §3, `check_verifier` | Batch 0012 uses the saved baseline object | Only its median changes  [C01][C02] |
| Retained data and output naming | Supplement 11 §3, `check_verifier` | Small real streams assemble and match whole-file SHA while preserving a residual | Altering the original baseline is refused before an output is accepted  [C01][C02] |
| Disk admission on existing batches | Supplement 11 §3, `check_verifier` | Budget includes retained streams, residuals and new copies | Current free bytes fall one byte below the computed demand  [C01][C02] |
| Exact stage and mutex | Supplement 11 §3, `check_packaging` | Embedded stage bytes equal the local candidates, with the shared PC and receiver lock calls present | Syntax or an embedded payload mismatch fails the checker  [C01][C02] |

The lock checks inspect the actual call sites. Linux lock contention and production deployment remain pending. No CL739 content is an input to the fixtures. [C01][C02]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl722_s10\SUPPLEMENT_11_CL722_CONTROLLER_AND_GUARD_REPAIR.md | e667f74f944431d1be5cfb5caef23cdd83688c07281db52452c4d395dc2f44e5
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\check_supp11_candidates.py | c2c21c73f85f00c431dcd9199faba7b36e1fa1c9386d87ac14853463aa500aa5
```
