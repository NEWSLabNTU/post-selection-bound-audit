# First historical D0 metadata-receipt local acceptance report v1

Status: `LOCAL_ENGINEERING_ACCEPTANCE_PASS / CROSS_MODEL_REVIEW_PENDING / RECORD_RESULT_NOT_RUN / HOLD_RETAINED`.

This report covers only the one approved read-only metadata-receipt action for D0 parent log
`2021.05.14.00.01.18_veh-30`. It is not a loader run, does not inspect array contents, and is not a scientific conclusion.

## 1. Fixed authorization and implementation

- Contract: `SF-OBS-BOUNDARY-20261026-v1`.
- Policy entry: `first_d0_metadata_receipt_v3_generic_20261102`.
- Occupancy window: `first-d0-metadata-hold-20261104`; not released.
- Request v5 SHA-256: `1df92be5dd7a0546b4221e1acdf6fea3756eb397de3aef0dab6e1be8e6a9c2f8`.
- Gate v3 SHA-256: `487d99f68c9b0f348d88319f71ca7fef5044c4fc9cfeec66179d01d4b09384c5`.
- Runner v4 SHA-256: `48525288dc93d1197ee82c91fb4d88087f280e4bf1c240d3f7b988f4b6409714`.
- Receipt tool SHA-256: `7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357`.
- Receipt spec SHA-256: `ccbff3ab61a71380e57e0f15290455bd91bc670c2c3e875336850e5ecd5608de`.
- Acceptance decision SHA-256: `37ac7871bd96a0bffc27b8a9585328b0f2455fa914302c3d3a8126a70c9914e7`.
- Approval JSON SHA-256 recorded by the gate: `7f0515d9930b12fa851de19ab0233789ad66ab1ce6d3d2f2b5e98a0362e1dcb2`.
- Pre-execution cross-model package review: PASS, response SHA-256 `3e7b4c0a23487dde16e147232ff0b5770acc5252e7dd6831a958168c0590169d`.

The user confirmed VPN connectivity, local wakefulness, no other-mainline server action, at least 20 minutes before its next preflight/launch, and the occupancy hold. The execution used `running=false`; all five coexistence fields were null.

## 2. Execution and fail-closed sequence

1. Init completed locally. Audit SHA-256: `7ed39157166be8823395ffd886a98dac0d36080ef8afe5a90a89ff142a3c966c`.
2. Open completed locally. Audit SHA-256: `2d6c08cc4174fdad8d406b30ca50b585268a0091545105664696180aaac6b84e`.
3. The exact fixed runner command was started once with host network permission. It made one SSH connection, returned exit code `0`, and performed no retry, cleanup or automatic reconnect.
4. Close was executed before evidence interpretation. Close audit SHA-256: `81708d2a83c55a847e253c763809294158bdc0b172e552f60cf710066aa23c6d`.
5. Current policy SHA-256: `f20e9869d3870bcd764a3e900cd926d6123b84fcf8dd1d9e40616f72b5302270`. All five action switches are false and `execution_forbidden=true`.
6. The entry has `attempts_started=1`, one started attempt, no result history, and `result_status=EVIDENCE_PENDING_INTERPRETATION`.

Local evidence timestamps place the runner between `2026-11-04T13:05:19.0202444+08:00` and `2026-11-04T13:05:22.1539575+08:00`. These are local file timestamps, not server-clock timestamps.

## 3. Transport and preflight result

- Runner summary status: `METADATA_RECEIPT_PASS_PENDING_ACCEPTANCE`.
- Runtime: CPython `3.9.13`.
- SSH return code: `0`; elapsed `3.125 s`; timeout: false; transport error: null.
- stdout: `18,472 B`; stderr: `0 B`.
- Preflight passed on sample 1: load1 `11.32`, MemAvailable `47,040,868 KiB`, I/O PSI some avg60 `3.21`, full avg60 `2.87`.
- Uploaded/read control modes and hard-link counts were reported as mode `400`, nlink `1` for the receipt tool, receipt spec and acceptance decision.
- Stream ended with `STREAM_COMPLETE`.

## 4. Receipt result

- Receipt schema: `skillformer_parent_engineering_receipt_v2`.
- Receipt status: `ENGINEERING_ACCEPTED`.
- Parent/role: `2021.05.14.00.01.18_veh-30`, `D0`.
- Records: `239`; formal exclusions: `10`.
- Inputs manifest and targets manifest are both pinned in the receipt.
- `numeric_arrays_read_by_receipt=false`; `arrays_checked=false`; `scientific_conclusion=false`.
- The receipt only lstat'ed the listed numeric artifacts and reused manifest content hashes; every item reports `content_rehashed_by_receipt=false`.
- Loader was not run. No prediction error or scientific statistic was computed.
- Historical extraction stderr is disclosed as nonempty and `REVIEWED_NONFATAL`; this action's transport stderr is empty.

Historical extraction resource evidence reported by the receipt:

| Quantity | Actual | Limit | Ratio |
|---|---:|---:|---:|
| physical read | 808,968,192 B | 3,436,396,544 B | 23.54% |
| rchar | 2,351,050,314 B | 5,692,522,496 B | 41.30% |
| output | 40,930,734 B | 67,108,864 B | 60.99% |
| max RSS | 995,028 KiB | not restated by receipt | n/a |
| GNU wall time | 0:36.62 | historical extraction | n/a |

Two measured processes have exit code `0`; final I/O measurement is recorded as `waitid(WNOWAIT) + preopened /proc/PID/io + wait4 before reap`, with nonzero physical-I/O cross-checks.

## 5. Evidence hashes

| Evidence | SHA-256 |
|---|---|
| command JSON | `4c62a4c23bb86799e242ed945096a764530ba4700497ac5f67a3e022d8b2cc2d` |
| outcome JSON | `3b1575e165f30a68fa5d173ea008c4e3f2c096e74e8ec7d2b6294dbe158bcfb3` |
| script bytes | `10ed30c21bd12895d2cd149f781004cdd6f14428dfdac086ff951a2d92d078e7` |
| stdout | `4f5e05a56d643a9e420ae0b3abecf30ea258be315a5e81dbae04b95b4e955d5f` |
| stderr (empty) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| summary | `69a2c0657d025af8780bb01fa97d7b6f530729547b941821d6149238314f8509` |
| parent receipt | `a93bf387a169ae983a37c50878f4955fdcece636071cf383a93e107d9ea7fe3a` |

## 6. Local decision and remaining gate

The fixed local engineering checks pass. This supports only the statement that the historical first-D0 extraction directory has a receipt-consistent, engineering-accepted metadata record under the stated limitations.

Final `record-result PASS` is deliberately not executed. The required fresh cross-model evidence review is still pending. Until it completes with zero blocking findings, the policy entry remains `EVIDENCE_PENDING_INTERPRETATION` and the occupancy hold remains active. A review failure, truncation, unavailable model, incomplete scope or BLOCK verdict does not release the hold and does not authorize a retry.
