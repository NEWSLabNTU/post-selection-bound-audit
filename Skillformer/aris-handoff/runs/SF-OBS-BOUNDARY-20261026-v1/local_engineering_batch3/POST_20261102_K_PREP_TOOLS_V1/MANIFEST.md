# POST_20261102_K_PREP_TOOLS_V1 manifest

- Contract: `SF-OBS-BOUNDARY-20261026-v1`
- Scope: local-only K pre-tools plus the synthetic-only mainline batch-source guard requested on 2026-11-02
- Status: `LOCAL_ONLY`; `NOT_UPLOADED`; `NOT_SERVER_AUTHORIZED`; `REAL_DATA_NOT_READ`; `CLAUDE_REVIEW_PENDING`
- Manifest rule: this file's own SHA-256 is reported externally because embedding it would be self-referential.

## Final tools

| File | Bytes | SHA-256 |
|---|---:|---|
| `formal_missing_ego_pose_count_v1.py` | 11456 | `609837a852e70c27c120590c7b677963c7448c7737b94d66d0a74b678b096cbb` |
| `formal_anchor_rule_compare_v1.py` | 11521 | `766e3f92028a27223ce2022811d46bff1ee3ef2b24fed997d9a6ca985991d861` |
| `formal_exclusion_reason_counts_v1.py` | 8545 | `a657b34b9a1187df52f1f305f05bf66a266d0e4db96fb2d4d16a80b02c7b890b` |
| `formal_k_filter_bridge_v3.py` | 11024 | `6fa4efcf34f0e11584ce0aa28c99656e5055a9efbe66a0e903e7035961829ed4` |
| `formal_k_boundary_v5.py` | 10554 | `3a377d8e15f55e4da3bb520c561d8ae07515f2debe58b91a64b9816b7e84e9a6` |
| `formal_k_run_v5.py` | 13966 | `92539221c89bc0a7bf7b6963c472650ba2d06212359589adc6c3dddb7670ba1c` |
| `formal_batch_source_guard_v1.py` | 7786 | `e52b2d282b0217d3b54e7193043d002b3edacadd711b4d99b89788cabb67a603` |

## Server-action wrappers

Each wrapper applies a wall-clock timeout and process resource limits. The Python entry points also enforce bounded input sizes/counts. These packages remain inert until a later, separately approved server action.

| File | Bytes | SHA-256 |
|---|---:|---|
| `action_missing_ego_pose_count_v1.sh` | 331 | `74c7341f576ddb127e8d2f2e0c1f22744de0b3e36e6787a0bf47d15d5c3da06d` |
| `action_anchor_rule_compare_v1.sh` | 326 | `961cc7b1a5dd2e9292ffa816332055be7eef2426a7383bc9e639bc89c1e404ea` |
| `action_exclusion_reason_counts_v1.sh` | 330 | `e8ba54d51702a78137dfa4c1e8725d73aa48db5df97b9273ca49f7e9e0ad32ec` |
| `action_k_filter_synthetic_v1.sh` | 379 | `a439cbb4f8362675affe9ad6b86d7cc6f5f86aa009e68106f70cf427e27c6115` |
| `action_batch_source_guard_v1.sh` | 331 | `b735277ab207bd0efba1e5cb1fc51a8394b4b917528342da784197490c63e2e3` |
| `action_batch_source_guard_synthetic_v1.sh` | 426 | `43156d90761aaf9e62aad162a465c335fc2c35841264aa11da539b0b64e4f507` |

## Synthetic test harness

| File | Bytes | SHA-256 |
|---|---:|---|
| `synthetic_fixture_builder_v1.py` | 13531 | `a80a361ee7eef8543e68a091bd69d422ec7714fa9fd32f6c15f6eb916869ca9d` |
| `run_synthetic_positive_v1.sh` | 3995 | `c0e33ee94404f40adc29b38d2f6bb34841e102472643db2c36293cdc2408c3d6` |
| `run_synthetic_fault_injection_v1.sh` | 4838 | `a1c16f70d7deb0ab9e796ce8f629f26dc6f0abe675799088732023a40e24d972` |
| `capture_local_synthetic_tests_v1.py` | 3930 | `2e966678cef5b6ba7fd6a71f4064d114a79961e10ae6febfaa1010fa14bc073b` |
| `capture_local_synthetic_tests_v2.py` | 3983 | `5c6eb602549ab2afeff3b5abc891016db384c4e0831fc45c3f1ff0233a76b3cc` |
| `capture_local_synthetic_tests_v3.py` | 4240 | `de7386b56763f28fa776be4019d31d2e4baff01ff0fefcad64ae102b658a4bd0` |
| `capture_local_synthetic_tests_v4.py` | 3926 | `4d793d964b3e3401ced54dba269ea8a089fcd3c778b8367626c32790d5a88a53` |
| `LOCAL_TEST_FAILURE_NOTE_20261102.md` | 941 | `4bba1f503c69215f41cd05f768daed9fe4f8a28ca94b22d6c2aacc6e82532385` |

## Reports and review material

| File | Bytes | SHA-256 |
|---|---:|---|
| `K_PREP_TOOLS_REPORT_20261102.md` | 8667 | `b5372dd319ba97ff4ea1442cfe769f31f5ddd6dfc83fb841fcdf870252acbae1` |
| `K_PREP_TOOLS_REPORT.md` | 8667 | `b5372dd319ba97ff4ea1442cfe769f31f5ddd6dfc83fb841fcdf870252acbae1` |
| `SERVER_ACTION_PACKAGING_V1.md` | 4676 | `b5bb3b308eb799a7c8002c80986bd19d81076559a754ea16e78b4f8dd018f32d` |
| `SAME_FAMILY_CODE_REVIEW_20261102.md` | 2975 | `7c09c5d33371dd5c70fb08df85a6937151ee24de898a4fdab630a160de2d4bf1` |
| `CLAUDE_CROSS_MODEL_REVIEW_REQUEST_20261102.md` | 6398 | `96604dd62627af2f4719f49da5839c555c3f4d907f60bd46a7a7bef7079288e6` |
| `CLAUDE_CROSS_MODEL_REVIEW_REQUEST.md` | 6398 | `96604dd62627af2f4719f49da5839c555c3f4d907f60bd46a7a7bef7079288e6` |

## Test evidence

Attempts are retained rather than cleaned up. Attempt 4 is the final passing envelope; both the positive real-entry script and fault-injection real-entry script exited zero, meaning every expected success/failure assertion passed.

| Evidence | Bytes | SHA-256 | Status |
|---|---:|---|---|
| `LOCAL_SYNTHETIC_TEST_ATTEMPT1/summary.json` | 1656 | `f27876d9e4f145cbbe5d41fa5891d023d32235f5b502b8dfdd62f7345fe0cd5e` | retained failed setup attempt |
| `LOCAL_SYNTHETIC_TEST_ATTEMPT2/summary.json` | 1722 | `31418242721caf349dcae13c2fa66b353b2c2e556afe9efa71498f5a85b3b6f2` | retained failed dependency attempt |
| `LOCAL_SYNTHETIC_TEST_ATTEMPT3/summary.json` | 3703 | `196e22144d88495d3809d80c4ce4bb569adc2c09ba7182e198cc2f1230a4605e` | retained pre-final attempt |
| `LOCAL_SYNTHETIC_TEST_ATTEMPT4/summary.json` | 3808 | `fe41124db451bbb16ca697ab05dd7d50fe1752bb233d47a154980fcafef47c76` | final PASS |

## Pinned existing dependencies (read-only, not copied or modified)

| Dependency | SHA-256 |
|---|---|
| `formal_a_lidar_filter_v2.py` | `3883a95872d4e5305e77e701c663afecdbed520b8a21b856d2f29e68f75d0344` |
| reviewed identity fix `formal_a_lidar_filter_v3.py` | `60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1` |
| reviewed exact loader `formal_a_lidar_filter_v4.py` | `995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3` |
| `formal_k_stability_v2.py` | `536aa7a73304353f747dbd3778ef7825581f4cfae51d493ff344c9dc2f94f7e5` |
| `formal_k_select_v3.py` | `3eabee7c043f1101e11dfcaa9348b098ef98bb85a125657d9a3bae00c0cdd2fc` |

## Boundary statement

No server was contacted; no DB, map, mini, real array, real exclusion file, or mainline batch artifact was read; no GPU was used. No existing reviewed file, contract, preregistration, `execution_policy.json`, `EXPERIMENT_TRACKER.md`, `AMENDMENT_REQUEST.md`, or `SCALEOUT_BATCHES_20261031` content was modified. K, A4, real-data filtering, and training were not run.
