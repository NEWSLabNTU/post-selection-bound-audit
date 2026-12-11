# V0R02C preserved-failure retry execution request V1

Status: `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`

## 1. Scope and prior failed upload

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- batch: `v0r02c`
- role: `V0`
- exactly one parent: `2021.07.23.00.10.00_veh-47`
- pre-run state: `FAILED_PRESERVED` in V0 ledger revision268, SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`
- preserved original failed extraction attempt: `v0b05-2021.07.23.00.10.00_veh-47`
- prior local retry candidate `v0r02b` never entered extraction or ledger transition: its only control-upload attempt waited 1,800 seconds, failed before first write because all 60 I/O PSI samples exceeded the unchanged 10/5 gates, and was recorded FAILED with batch-extract attempts=0.
- the `v0r02b` request is expired and its one control-upload attempt is consumed; it remains preserved and is not reused.
- new attempt: `v0r02c-2021.07.23.00.10.00_veh-47`
- new canonical retry sidecar SHA: `151c012293133ddac6f2212e8f9c8790906cb53b64a4c744b78c56268d70cafe`

The user disclosed that other laboratory members are currently running processes on the shared server. The fixed resource gates are unchanged; a new attempt may fail for the same reason. This risk disclosure is not permission to relax a threshold.

This document alone authorizes no policy initialization, VPN check, server connection, upload, extraction, cleanup, retry, array access, loader use, GPU use, K, A4, or training.

## 2. Fixed bundle

- plan SHA: `d967278803e81db08ee2d07508972341f4155e0f71ff6009bb8e7eac06f28769`
- control-upload script SHA: `9ef1b413edf0c7d800eef84ad5ed4148f3a74633951b12c2d90843409a50f7aa`
- control-upload manifest SHA: `f05314cf0518fa39dec2c7a9e411f7e20416d49004cf796ca867209a53a746dd`
- upload-list SHA: `9fb20f6182873824dc8297fe5c03156bdfc438e8235b7e12910098e3ff663f4e`
- worker-request SHA: `372bde24dc2602b9ea6d89502b2164562d54d1d7916f2b2088e9d0cb4a64677b`
- extraction-request SHA: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control-policy SHA: `f8d6ed10dba5d58a0bc1081f47f05693e86dcd919877f7b47be53dfc4e77d88e`
- strict local validation result SHA: `248404c1816a255bcb93baf756a78babb7c5f90ca45cd97dd359984d2cae734e`

Pinned local tools:

- gate v11: `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`
- runner v7: `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`
- driver v16: `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`
- preparer v2: `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`
- validator v2: `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`

Local validation returned `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`; longest projected evidence path 234 characters (`<240`), upload script 21,803 bytes, and `CUDA_VISIBLE_DEVICES=` occurs exactly once with an empty value.

## 3. Time and resource boundaries

- clock measurement SHA: `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`; valid only until approximately `2026-11-04T19:14:41+08:00`.
- true start deadline: `2026-11-04T18:30:00+08:00`
- driver cutoff: `2026-11-04T18:25:00+08:00`
- extraction control expires: `2026-11-04T19:05:00+08:00`
- conservative next-mainline action: `2026-11-05T00:00:00+08:00`
- expected caps: read bytes `6,855,798,784`; rchar `37,999,635,661`; output `261,095,424`; address space 8 GiB; single-file fsize `186,646,528`.
- unchanged hard gates: load1 <=24, MemAvailable >=8 GiB, I/O PSI some<=10 and full<=5; gate wait <=1,800 seconds; parent timeout 1,080 seconds.
- CPU only; no GPU process.

If review and final approval cannot complete in time to open extraction before 18:25, this bundle is not used.

## 4. Required final approval facts

Any later execution approval must freshly bind:

- a new occupancy window id and the user's unreleased hold guarantee;
- current VPN-connected and local-awake facts;
- no other-mainline server action and no new preflight/launch before the stated window ends;
- `running=false` and all coexistence fields null, unless separately reviewed coexistence evidence applies;
- this exact request SHA, sidecar SHA, attempt id, and the fresh exact-bundle review response SHA;
- acknowledgement that other laboratory activity may keep the unchanged I/O PSI gates above threshold.

Before each action, only the approved `rasdial` no-argument VPN presence check may be used. Absence of `NEWSLAB442` stops before gate open; no automatic reconnect.

## 5. Exact runner commands

Only after exact-bundle cross-family PASS and separate final user approval:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02c control-upload
```

Only after close, engineering acceptance, and local `record-result PASS` for control-upload:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02c batch-extract
```

Only these runner commands may receive host network permission, once each. Gate operations are local and unprivileged. Runner return or permission denial is followed by close before evidence inspection.

## 6. Stop and acceptance rules

- no retry, cleanup, automatic reconnect, or threshold relaxation;
- any resource-gate timeout, failure, disconnect, stale ledger, identity mismatch, or unknown state stops and preserves the hold;
- control-upload PASS is required before extraction;
- engineering extraction acceptance requires the reviewed receipt/grid/resource/ledger checks and preservation of both the original v0b05 failure and the v0r02b preflight failure evidence;
- arrays remain unopened and loader remains unused;
- on complete engineering PASS: record result while all gates are closed, then release the hold;
- otherwise do not record batch-extract PASS and do not release the hold without a new user decision.
