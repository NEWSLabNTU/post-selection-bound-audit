# V0R02D preserved-failure retry execution request V1

Status: `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`

## 1. Scope and preserved failures

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- batch: `v0r02d`
- role: `V0`
- exactly one parent: `2021.07.23.00.10.00_veh-47`
- pre-run state: `FAILED_PRESERVED` in V0 ledger revision268, SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`
- preserved original failed extraction attempt: `v0b05-2021.07.23.00.10.00_veh-47`
- preserved preflight-only failure: `v0r02b` control-upload attempt1; it waited 1,800 seconds, failed before first write after 60/60 I/O PSI samples exceeded the unchanged 10/5 hard gates, was closed and recorded FAILED, and has batch-extract attempts=0.
- expired local retry candidate `v0r02c` was never initialized or executed; it remains historical and must not be used.
- new attempt: `v0r02d-2021.07.23.00.10.00_veh-47`
- new canonical retry sidecar SHA: `c46ec4c0935bd61e4824bb69f8422e139d6835966093e53ec429a96401f3b4b1`

The user disclosed that other laboratory members are running processes on the shared server. This may keep the unchanged I/O PSI gates above threshold even though this SkillFormer action is CPU-only. The disclosure is not permission to relax any resource or scientific gate.

The V0R02B stdout/stderr primary evidence is supplied for review as byte-identical `.txt` mirrors with the original SHAs `a84fa94cba6c9ebc4917f141ec3ae11334b5111038c9c8018b76bcf835cf05c7` and `ed4bce0f029dfc45edc1eb760928d800a3c1d8dd5c841b534f69379d53790dfe`. Stdout contains all 60 samples and no `CONTROL_UPLOAD_PREPARED` marker.

This document alone authorizes no policy initialization, VPN check, server connection, upload, extraction, cleanup, retry, array access, loader use, GPU use, K, A4, or training.

## 2. Fixed bundle

- plan SHA: `94202ebe945b3e3464d77066d11d29eb13f84d8f882497574224ea56394dae56`
- control-upload script SHA: `05df50963c1d9d8ab85054c8d2573f6109374026ee3c624258a83a30a7f800b7`
- control-upload manifest SHA: `6314c5d2e61f86ee242f8fd135495db2298201a511e6ff4a3a057c93cea94b96`
- upload-list SHA: `2eab447190813d6f4097acbded5572c88096c378b775dccfe505f0c897562515`
- worker-request SHA: `09190da68da2587626ad5b32d9da2feb819906819c5d29f224a09b37165127d1`
- extraction-request SHA: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control-policy SHA: `d40e7b9c81cf8ba60a9baec722bc3c60fb8a6ce172defa91b485df3e2e1b520f`
- strict local validation result SHA: `40bd8debd758922de871082917058004fca8a0f5da0b4eafce50de84d8b6d2c6`

Pinned local tools:

- gate v11: `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`
- runner v7: `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`
- driver v16: `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`
- preparer v2: `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`
- validator v2: `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`

Local validation must establish the exact revision268 ledger, one V0 parent, projected evidence path `<240`, upload script below 1 MiB, and exactly one empty `CUDA_VISIBLE_DEVICES=` token.

## 3. Extended time and unchanged resource boundaries

- clock measurement SHA: `444e2530e08867d160a02a16c8c429222a82b28c7316ce4afcf831383da8b88f`; measured `2026-11-04T17:31:36.870283+08:00`, offset `-244`, round trip `1.0780000000377186` seconds.
- true start deadline: `2026-11-04T22:30:00+08:00`
- driver cutoff: `2026-11-04T22:25:00+08:00`
- extraction control expires: `2026-11-04T23:15:00+08:00`
- conservative next-mainline action: `2026-11-05T00:00:00+08:00`
- expected caps: read bytes `6,855,798,784`; rchar `37,999,635,661`; output `261,095,424`; address space 8 GiB; single-file fsize `186,646,528`.
- unchanged hard gates: load1 <=24, MemAvailable >=8 GiB, I/O PSI some<=10 and full<=5; gate wait <=1,800 seconds; parent timeout 1,080 seconds.
- CPU only; no GPU process.

The extended cutoff prevents review or gate waiting from consuming the old short window. It does not increase the 1,800-second wait for either action. If shared-server activity keeps I/O PSI above threshold for the full wait, the action still fails closed without threshold relaxation.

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
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02d control-upload
```

Only after close, engineering acceptance, and local `record-result PASS` for control-upload:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02d batch-extract
```

Only these runner commands may receive host network permission, once each. Gate operations are local and unprivileged. Runner return or permission denial is followed by close before evidence inspection.

## 6. Stop and acceptance rules

- no retry, cleanup, automatic reconnect, or threshold relaxation;
- any resource-gate timeout, failure, disconnect, stale ledger, identity mismatch, or unknown state stops and preserves the hold;
- control-upload PASS is required before extraction;
- engineering extraction acceptance requires the reviewed receipt/grid/resource/ledger checks and preservation of the original v0b05 extraction failure plus the separate v0r02b preflight failure evidence;
- arrays remain unopened and loader remains unused;
- on complete engineering PASS: record result while all gates are closed, then release the hold;
- otherwise do not record batch-extract PASS and do not release the hold without a new user decision.
