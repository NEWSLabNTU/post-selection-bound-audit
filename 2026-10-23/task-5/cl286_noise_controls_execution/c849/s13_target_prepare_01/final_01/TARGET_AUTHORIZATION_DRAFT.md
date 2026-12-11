# Inactive draft for one attended S13 synthetic target attempt
Tier 1 - drafting an approval spends no observation.[N01]
Action: none

Status INACTIVE. Staging, preflight and execution each require a later applicable disposition. There is no current approval file, valid time window or supplied approval digest in this package.[N01]

The future signed JSON must contain approved=true, purpose="S13 attended synthetic main witness", target fields attempt_path, staging_path, interpreter and modes copied exactly from TARGET_CONFIG.json, and assets mapping the eight basenames below to their digests.[C01][C05] The signer must supply not_before_utc and expires_at_utc in UTC with offset, and attendant containing the direct foreground parent PID, UID, boot_id and kernel start_ticks from that specific attendance.[C01] Its exact bytes go in ACTIVE_AUTHORITY.json under the staging path and its SHA-256 arrives independently with the disposition.[C01][N01]

| Staged asset | Required SHA-256 |
| --- | --- |
| target_entry.py | b4f3584e2be9dc4deb1faf0c969fb0ee6fa13361f89799463bc0f5660be65ea5 [C01] |
| target_preflight.py | 02d9ea4b73938a4e38d8985aaaff52abaec01406bdb958bfa9a21c17b260622d [C02] |
| linux_lifetime.py | 12143aaa0fae1022a325aed73382915e7bf5b61cc8336f77cb3fe8b49ac71fe8 [C03] |
| PRECHECK_INPUTS.json | 9c41e93696e163d2a987da5020694945b05558c4b1c641665a5728ab820e12a2 [C04] |
| TARGET_CONFIG.json | d5e08ec2591272a379d00805c09b21ce4b7fb86d809ce8e4a19c2aa8be9850e4 [C05] |
| TARGET_PACKAGE.tar | 647ae73fda515f966618b8ee77ef41ff4197c891aa419087cfc3f53d21847d12 [C06] |
| PACKAGE_MEMBERS.json | 474c8a0f7d7c190d266132a74606b0df7fb0c87496fb3b63949b8537e9fff724 [C07] |
| TARGET_IDENTITY_TABLE.json | 18089cf5238d49366f7c74c9866f5eb29e4682e7b6c996517ab2bbc178001415 [C08] |

Target bundle /home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01, fresh destination F4main_S13_01, staging child s13_review_package_01. An occupied destination refuses the attempt.[C01][C05] A later authorized readback must check the interpreter, dependencies, saved process generations, resource predicates and prior-byte identities.[C02][C04] The checked assumptions are nice 19, one OpenBLAS/MKL/OpenMP thread each and at least 1 TB free in the bundle filesystem.[C02] After separate approval use the exact interpreter and absolute paths below. The launch belongs to the bound foreground parent; keep that process present.[C01][C02]

```sh
STAGE=/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/s13_review_package_01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
env OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 19 "$PY" -I -B "$STAGE/target_preflight.py" --config "$STAGE/TARGET_CONFIG.json" --inputs "$STAGE/PRECHECK_INPUTS.json"
env OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 19 "$PY" -I -B "$STAGE/target_entry.py" --authority "$STAGE/ACTIVE_AUTHORITY.json" --authority-sha256 "${INDEPENDENT_APPROVAL_SHA256:?}"
```

The six cases run in configured order. Child wait, terminate-wait and kill-wait are 10, 5 and 5 seconds. Outer wait is 45 seconds with 5 seconds for terminal readback after timeout or ownership-bind failure.[C09][C11][C12] Signal permission rests on a pidfd bound to the verified owned generation. Unknown identity excludes signalling. A changed parent or unavailable mechanism refuses startup.[C03] The parent-death chain addresses loss of the attended parent; actual kernel cleanup still requires target observation.[C03][N01] Preserve stdout, stderr, exit status, records, per-case main_witness and first error in the assigned fresh destination. A collision, failed precondition, missing or ambiguous outcome stops this attempt with evidence retained. No automatic restart or fresh-path substitution is authorized.[C01][C09][N01]

```claims
C01 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\target_entry.py | b4f3584e2be9dc4deb1faf0c969fb0ee6fa13361f89799463bc0f5660be65ea5
C02 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\target_preflight.py | 02d9ea4b73938a4e38d8985aaaff52abaec01406bdb958bfa9a21c17b260622d
C03 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\linux_lifetime.py | 12143aaa0fae1022a325aed73382915e7bf5b61cc8336f77cb3fe8b49ac71fe8
C04 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\PRECHECK_INPUTS.json | 9c41e93696e163d2a987da5020694945b05558c4b1c641665a5728ab820e12a2
C05 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\TARGET_CONFIG.json | d5e08ec2591272a379d00805c09b21ce4b7fb86d809ce8e4a19c2aa8be9850e4
C06 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\TARGET_PACKAGE.tar | 647ae73fda515f966618b8ee77ef41ff4197c891aa419087cfc3f53d21847d12
C07 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\PACKAGE_MEMBERS.json | 474c8a0f7d7c190d266132a74606b0df7fb0c87496fb3b63949b8537e9fff724
C08 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\TARGET_IDENTITY_TABLE.json | 18089cf5238d49366f7c74c9866f5eb29e4682e7b6c996517ab2bbc178001415
C09 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\PRE_RUN_PINS.json | 6f8f66cc49d4c2d4d620f0fb9e4b9c8bb014c41bddd42d59414f289fff77d0fc
C11 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\FINAL.diff | d6b30c0bd2ae41b2d678b129a9e9709c603bbd42fac41cdd2b417c49fc54a004
C12 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\final_01\PLAN.md | 42a5db2e7594974ecaf4dd014ad04d43b44263b78bb558756ba41bdb7435f896
N01 | nocode | Inactive prospective terms; owner authorization required.
```
