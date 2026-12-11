# V0R02B preserved-failure retry execution request V1

Status: `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`

`v0r02b` is the revision-268 rebuild of logical retry `v0r02`. The old `v0r02` preview remains preserved and is not executable.

## 1. Scope

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- batch: `v0r02b`
- role: `V0`
- exactly one parent: `2021.07.23.00.10.00_veh-47`
- pre-run state: `FAILED_PRESERVED` in V0 ledger revision 268, SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`
- preserved prior attempt: `v0b05-2021.07.23.00.10.00_veh-47`, whose terminal failure record SHA is `850c70dd23d9a7882420be2ff730902e33c2d2da931e2b1760c602c146194240`
- known prior failure: extraction ran, but receipt v5 lacked the worker-required `run()` interface; this was a wiring defect rather than a data or extraction-rule failure. The prior attempt and artifacts remain preserved.
- this retry uses the reviewed v5_v2 remote chain with receipt v6 and does not change extraction, role, thresholds, or scientific rules.
- retry-approval sidecar SHA: `45e0dd33a142dbbe63cde6e09def7dd864e318ccaa613a9adad3e89c05faa811`

This document does not authorize policy initialization, server connection, upload, extraction, cleanup, retry, array access, loader use, GPU use, K, A4, or training.

## 2. Fixed bundle

- plan SHA: `3274a8eef03065edb9ebf32e76b66772b5b51560ece6d1c2550dbaa8961b1f16`
- control-upload script SHA: `b0e388ac3a2fe77a06d8aa9b9f4d7d5bb21908afb24ac33aebef2474e304d313`
- control-upload manifest SHA: `97c12bb2dd46ac497e8565f64cf72b24fcaf486bd4b6450f4fd6f261c6ed1fc3`
- upload-list SHA: `a8e677d3a66c1623ea8978d800d097c7578e1000abe1d25509480aaca380dfd0`
- worker-request SHA: `238bafe3c984be52ea64aa7ae3249008d4ad84596b118a07e126fea251c5039a`
- extraction-request SHA: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control-policy SHA: `acdcb11962de69a6ca4bf0a7aa76a3e84789568e25c669946334bec12cc1c916`
- local strict validation result SHA: `1072059570a74faa06714b0860d40c2834259971ea4f0373df0e5dc34aa42c90`
- prior retry-tool review response SHA: `518e8e4c3ba0e3d8b8ad73f420ec9fbee75071721ec7f0c19a819efaf2546277`

Pinned local tools:

- gate v11: `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`
- runner v7: `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`
- driver v16: `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`
- preparer v2: `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`
- validator v2: `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`

Local validation returned `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`; the longest projected evidence path is 234 characters, below the exclusive 240-character limit. The upload script is 21,803 bytes.

## 3. Time and resource boundaries

- clock measurement SHA: `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`; measured `2026-11-03T19:14:41+08:00` and valid for 24 hours only.
- true start deadline: `2026-11-04T17:00:00+08:00`
- conservative next-mainline time: `2026-11-05T00:00:00+08:00`; this must be freshly confirmed in the execution approval.
- driver cutoff: `2026-11-04T16:55:00+08:00`
- extraction control expires: `2026-11-04T17:45:00+08:00`
- expected caps: read bytes `6,855,798,784`; rchar `37,999,635,661`; output `261,095,424`; address space 8 GiB; single-file fsize `186,646,528`.
- unchanged hard gates: load1 <=24, MemAvailable >=8 GiB, I/O PSI some<=10 and full<=5; gate waiting <=1,800 s; parent timeout 1,080 s.
- CPU only; `CUDA_VISIBLE_DEVICES=` occurs exactly once with an empty value.

## 4. Required user facts before opening

Any later approval must freshly bind:

- `occupancy_window_id=v0-retry-v0r02b-hold` and the user's guarantee that it remains unreleased;
- no other-mainline server action and no new preflight/launch before the stated window ends;
- VPN connected and local machine awake;
- `running=false` and all coexistence fields null, unless the user reports a current other-mainline job and supplies separately reviewed coexistence evidence;
- this exact request SHA, retry-sidecar SHA, attempt id `v0r02b-2021.07.23.00.10.00_veh-47`, and a fresh cross-family PASS response SHA.

Before each action, run only the approved VPN presence check (`rasdial` without parameters) with host permission. Absence of `NEWSLAB442` stops before gate open. Do not reconnect automatically or use SSH as a VPN check.

## 5. Exact server runner commands

Only after fresh exact-bundle cross-family PASS and separate final user approval:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02b control-upload
```

Only after close, engineering acceptance, and local `record-result PASS` for control-upload:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02b batch-extract
```

Only these two runner commands may receive host network permission, once each. Gate init/open/close/record-result are local and do not receive network permission. Runner return or permission denial is followed by close before evidence inspection.

## 6. Stop and acceptance rules

- no retry, cleanup, automatic reconnect, or threshold relaxation;
- any failure, timeout, disconnect, stale ledger, identity mismatch, or unknown state stops and preserves the hold;
- control-upload must pass before extraction;
- extraction acceptance requires the reviewed engineering checks, exact retry sidecar, new ledger attempt, and preservation of the v0b05 failure history; it does not open arrays, run a loader, or make a scientific claim;
- on complete engineering PASS: record result while all gates are closed, then release the hold;
- otherwise: do not record batch-extract PASS and do not release the hold without a new user decision.

No server action is authorized by this document alone.
