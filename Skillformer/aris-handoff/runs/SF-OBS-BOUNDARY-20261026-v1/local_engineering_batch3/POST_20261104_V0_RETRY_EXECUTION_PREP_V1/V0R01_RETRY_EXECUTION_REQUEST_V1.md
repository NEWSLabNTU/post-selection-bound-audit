# V0R01 preserved-failure retry execution request V1

Status: `NOT_APPROVED_FOR_SERVER_EXECUTION; EXACT_BUNDLE_REVIEW_REQUIRED`

## 1. Scope

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- batch: `v0r01`
- role: `V0`
- exactly one parent: `2021.07.22.17.54.22_veh-17`
- pre-run state: `FAILED_PRESERVED` in V0 ledger revision 266, SHA `309e9c4cc5652f9d949b9b7c65dbd4462b82d5bb8cac545ffea3977db19855d4`
- preserved prior failure: rchar exceeded the prior cap by about 0.11%; this retry uses the already-reviewed V0 rchar ×1.1 chain and does not change extraction or role rules.
- retry-approval sidecar SHA: `9e1a437e82cad4a09d8c79b48f7a52b7adc11a099b40a081ee3196925291ba86`

This request does not cover the second failed V0 parent. The second bundle prepared at the same time is only a stale-ledger preview: after this retry succeeds, it must be rebuilt from the new authoritative ledger and separately reviewed and approved.

## 2. Fixed bundle

- plan SHA: `61ddbf6bb7ebde5795442eef1217ff81101c6ddbafe063472954aeef6ebfe48b`
- control-upload script SHA: `36806401be2fca8805cc677030e5173de3fbd5d8ecec20223adf512ffd93d2bb`
- control-upload manifest SHA: `035d35ddf91d3047ab7f9c887ec1ea62d4b8f3ba8131331c8742ad9a0009bc4c`
- upload-list SHA: `6946bfa5c423d11473d54e1109a83a737e5b9856f40c49f4961c81ce576503e9`
- worker-request SHA: `f8f6dd47934c67edaf47d289aa0a306e3af91280bcfd0d9d75b693e173e89e2e`
- extraction-request SHA: `6ab0ad23c4774bab90cc5f8251212d2cd91668c62504c646037a62f05ac8d142`
- control-policy SHA: `e69925a05ced1587cc212ceafa3d74f7cd6808758b8097f4775058e9366c55dd`
- local strict validation result SHA: `d6ef3e3c285b167d457a1066fc994a3caf293c37f9ad7890ca2f6024589b385b`
- reviewed tool response SHA: `518e8e4c3ba0e3d8b8ad73f420ec9fbee75071721ec7f0c19a819efaf2546277`

Pinned local tools:

- gate v11: `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`
- runner v7: `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`
- driver v16: `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`
- preparer v2: `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`
- validator v2: `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`

## 3. Time and resource boundaries

- clock measurement SHA: `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`; measured `2026-11-03T19:14:41+08:00` and valid for 24 hours only.
- true start deadline: `2026-11-04T17:00:00+08:00`
- conservative next-mainline time: `2026-11-05T00:00:00+08:00`, based on the user's existing statement that the other mainline has no action today; this must be reconfirmed at approval.
- driver cutoff: `2026-11-04T16:55:00+08:00`
- extraction control expires: `2026-11-04T17:45:00+08:00`
- expected caps: read bytes `5,642,174,464`; rchar `30,182,113,280`; output `222,298,112`; address space 8 GiB; single-file fsize `159,383,552`.
- unchanged hard gates: load1 ≤24, MemAvailable ≥8 GiB, I/O PSI some≤10 and full≤5; gate waiting ≤1,800 s; parent timeout 1,080 s.
- CPU only; `CUDA_VISIBLE_DEVICES=` occurs exactly once with an empty value.

## 4. Required user facts before opening

The approval must freshly bind:

- `occupancy_window_id=v0-retry-v0r01-hold` and the user's guarantee that it remains unreleased;
- no other-mainline server action and no new preflight/launch before the stated window ends;
- VPN connected and local machine awake;
- `running=false` and all five coexistence fields null, unless the user reports a currently running other-mainline job and supplies separately reviewed coexistence evidence.

Before each action, run only the approved VPN presence check (`rasdial` without parameters) with host permission. Absence of `NEWSLAB442` stops before gate open. Do not reconnect automatically or use SSH as a VPN check.

## 5. Exact server runner commands

After exact-bundle cross-family PASS and separate final user approval:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r01 control-upload
```

Only after close, engineering acceptance and local `record-result PASS` for control-upload:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r01 batch-extract
```

Only these two runner commands may receive host network permission, once each. Gate init/open/close/record-result are local and do not receive network permission. Runner return or permission denial is followed by close before evidence inspection.

## 6. Stop and acceptance rules

- no retry, cleanup, automatic reconnect or threshold relaxation;
- any failure, timeout, disconnect, stale ledger, identity mismatch or unknown state stops and preserves the hold;
- control-upload must pass before extraction;
- extraction acceptance requires the reviewed full-batch engineering checks plus the exact retry sidecar and new ledger attempt; it does not open arrays, run a loader or make a scientific claim;
- on complete engineering PASS: record result while all gates are closed, then release the hold;
- otherwise: do not record batch-extract PASS and do not release the hold without a new user decision.

No server action is authorized by this document alone.

