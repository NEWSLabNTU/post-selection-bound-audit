# D v0.21 local C v1.7 integration result

Overall status: PARTIAL_BLOCKED. Six rejection cases passed through the one D entry. Two positive paths were stopped by genuine host constraints. This is not successful continuation acceptance and does not authorize production.

## Executed scope

All work was local. The unchanged C v1.7 registry/gate/HELD bridge/shared sizing and unchanged C v1.2 budget implementation were imported after full hash checks. No socket was opened, no server was contacted, and no production ledger, existing H5 or C source was modified.

The test input scenes, selected anchors, A-shaped target lists and target tables are explicitly SYNTHETIC. They have different identities and sample hashes per batch. They are not frozen ordinary-batch samples. No ordinary-batch sampling decision was inferred.

The pre-close and post-close ledger sources were the existing v0.18 local SQLite snapshots. New working copies were created with SQLite backup from immutable read-only source connections. Their integrity checks passed. Main database hashes matched their source snapshots exactly:

- pre-close: `7a9733fd892cdae138174103bc5ddf8a5824af10c3e87a46ea99df80bfaa7fbf`
- post-close: `f8de03a2d4ac6d59462bbf3b85bf017b3ca999b50dff931b6c144f98a0e20d98`

The historical budget copies retained their original rows, metadata, paths and exact HELD binding. The accompanying batch registry and sample data are synthetic fixtures, not reconstructed production conversion history.

## Actual single entry and checks

All eight cases invoked `run_continuation.advance_once` exactly once. It verified the newly hashed plan and per-batch sample/A/identity files, launched the actual D corrected checker as a subprocess, consumed its complete identity count table and independent SDC evidence, then called the real C v2 gate and shared sizing. No case retried.

C v1.7 gate contract was used with its real registered checker/sample hashes, dynamic counts and new PASS version. A successful synthetic checker invocation observed 3 targets, 1 ego training target and 2 SDC mappings. The batch-k negative fixture had 2 expected targets and 0 ego training targets, proving these counts came from its own list rather than first-batch constants.

The C budget implementation was constructed without a disk-free override. The stage-budget negative called the actual C `_check_project_gate`, which rejected:

`scenes: committed=900000000000 + reserved=0 + fixed=4294967296 + next=73728 > cap=900000000000`

The adapter's real `reserve` method is connected after admission. No case reached it because admission or an earlier gate failed. Therefore reserve success, new reservation accounting and exactly-once positive dispatch remain NOT_VERIFIED.

## Results

| Case | Actual result | Dispatcher calls |
|---|---|---:|
| Plan hash mismatch | PASS_EXPECTED_REJECTION before service calls | 0 |
| Next-batch sample hash changed | PASS_EXPECTED_REJECTION before service calls | 0 |
| Target failure at k=2 | PASS_EXPECTED_REJECTION: expected 2, observed 1 | 0 |
| Independent SDC failure at k=2 | PASS_EXPECTED_REJECTION: 2 target identities match, only 1 of 2 SDC mappings passes | 0 |
| Stage budget exhausted | PASS_EXPECTED_REJECTION from C budget implementation | 0 |
| Synthetic positive | BLOCKED_NO_DISPATCH by real 4 TB disk floor | 0 |
| Real pre-close ledger copy | PASS_EXPECTED_REJECTION for the extra unsettled HELD | 0 |
| Real post-close ledger copy | BLOCKED_NO_DISPATCH because bound server evidence is unavailable locally | 0 |

All negative cases checked the actual dispatcher object's in-memory call count and absence of its exclusive execution receipt. The dispatcher contains a real method that records caller function/file/hash and parameters, but it was never called in this run. No hand-written `called=true` flag was substituted.

## Exact blockers

1. The local volume had approximately 261.7 GB free. C admission requires a genuine 4,000,000,000,000-byte reserve floor. Its exact rejection was `GateRejected: fresh disk gate rejects next reservation`. Space was not mocked and the floor was not reduced.
2. The post-close exact HELD bridge rejected the original bound path `\mnt\disk1\thsxw\unitraj_av2_v1\runtime\task_D_train_s02_batch_0001_v0_7_attempt2\package\code\run_first_batch.py` as missing/not regular/symlink. These server paths were not rewritten or replaced with invented evidence.
3. Faithful writable reuse of the Linux snapshot budget also retains a Linux project-root config identity. Rebinding it to Windows would require altering the copy's config identity; this was not done. The original snapshots were not changed.
4. The ordinary-batch sampling rule remains undecided. No formal batch 2-20 sample plan is complete.

Under the current local-only scope and the requirement to stub only dispatch, these blockers prevent the positive end-to-end acceptance. A suitable environment must actually satisfy the disk/evidence conditions before the same entry can reach real reserve and the dispatcher. No production approval is implied by resolving the test environment.

## Execution note

The first harness invocation failed before creating any test case because its test-results parent directory was absent. The D harness was corrected to create the new parent directory. The subsequent `attempt2` run executed each case once. The first error was a harness setup failure, not a retried close, production operation or failed test case replay.

## Bindings

- D final entry SHA-256: `37b0fb760cc8eacb8727fc12f42e22fe3c3e0a0a20094626ffe91ddbbef1605b`
- C v1.7 thin controller SHA-256: `283826a676d8227379df2ed4c5d1d5916484def6cedd72914aa9135cdce2e318`
- C code bundle SHA-256: `71ad53bb80f1f69d8f6172282941c0d42d47d2ce0b1b7945430a9c5a936e15f8`
- Actual results and per-case plan hashes: `test_results/attempt2/RESULT.json`

Production, continuation, Wayformer, full H5 and training authorizations remain false. No real conversion or H5 preprocessing occurred.
