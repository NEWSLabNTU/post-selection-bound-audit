# V0R02F morning preserved-failure retry execution request V1

Status: `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`

## 1. Scope

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- batch: `v0r02f`
- role: `V0`
- exactly one parent: `2021.07.23.00.10.00_veh-47`
- authoritative pre-run state: `FAILED_PRESERVED` in V0 ledger revision268, SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`
- original failed extraction attempt `v0b05-2021.07.23.00.10.00_veh-47` remains preserved
- control-upload-only failures `v0r02b`, `v0r02d`, and `v0r02e` remain preserved; each exhausted 1,800 seconds before first write because I/O PSI exceeded unchanged 10/5 gates; each has batch-extract attempts=0
- `v0r02c` was never initialized and remains historical
- new attempt: `v0r02f-2021.07.23.00.10.00_veh-47`
- canonical retry sidecar SHA: `ce95fd9e503d0090e86e10a7cf64555476ae0bdd7e3acea6617fc99670f44fca`

The user requested that the morning version be prepared and reviewed tonight so it can be separately approved after waking. This document itself authorizes no policy mutation, VPN/server access, upload, extraction, retry, cleanup, data/array/loader access, GPU use, K, A4, or training.

## 2. Fixed bundle

- plan SHA: `507321bae2e14de66328c677a57a2aae2bfb34a2dfb85f68046c21eb6bcc7d7b`
- control-upload script SHA: `3dc5a4e9d41e46cc320c7dff5ebcac7a2eb6513210efff4515fb76648e6713ee`
- control-upload manifest SHA: `b56cc87afe6b4c325fe72b3c989bd07799b9eb87ffd8d2a8b41bf236fca43de8`
- upload-list SHA: `9b219ff16440b81350428f3af6ec26fcb6c5ee6f51f0200b53a14456614e69c7`
- worker-request SHA: `57dccabe5ee2f8877586b28adb935a3b60bd8f6486a1006c3d2abaeb3d9011ad`
- extraction-request SHA: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control-policy SHA: `187227f07df804096cd1965d1a5604f8501993a3ea319345ed34418d15c24fa9`
- strict local validation result SHA: `f77fb28b271acd42e5097d7b7fba50755a28ed7d984eb3e5f89048ccbe0d09ec`

Pinned tools remain gate v11 `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`, runner v7 `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`, driver v16 `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`, preparer v2 `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`, and validator v2 `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`.

Validation must establish revision268, one V0 parent, FAILED_PRESERVED, path length `<240`, script `<1 MiB`, and exactly one empty `CUDA_VISIBLE_DEVICES=` token.

## 3. Time and resource boundaries

- clock record SHA: `444e2530e08867d160a02a16c8c429222a82b28c7316ce4afcf831383da8b88f`; offset `-244`, round trip `1.0780000000377186 s`
- true start deadline: `2026-11-05T12:05:00+08:00`
- driver cutoff: `2026-11-05T12:00:00+08:00`
- control expiry: `2026-11-05T12:50:00+08:00`
- planned next-mainline action: `2026-11-05T14:00:00+08:00`
- unchanged expected caps: read `6,855,798,784 B`; rchar `37,999,635,661 B`; output `261,095,424 B`; address space 8 GiB; fsize `186,646,528 B`
- unchanged hard gates: load1 `<=24`, MemAvailable `>=8 GiB`, I/O PSI some `<=10`, full `<=5`; wait `<=1,800 s`; parent timeout `1,080 s`
- unchanged worker start gates: I/O PSI some `<=2`, full `<=1`, two consecutive samples
- CPU only; no GPU process

The `14:00` next-mainline value is a planning assumption used to create the exact bundle. Final morning approval must confirm that the actual other-mainline quiet window covers it; otherwise this bundle must not run. Shared-server activity may again keep I/O PSI above threshold. This is disclosed risk, not permission to relax any gate.

## 4. Required final approval facts

Final morning approval must freshly bind a new occupancy window and unreleased hold, VPN and local-awake facts, the other-mainline quiet window through at least `14:00`, `running=false` with null coexistence evidence unless separately reviewed, this request SHA, retry sidecar SHA, attempt id, and the exact cross-family PASS response SHA. Before each action only the approved no-argument `rasdial` presence check may be used; no automatic reconnect.

## 5. Exact runner commands

After exact-bundle PASS and separate final approval:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02f control-upload
```

Only after close, engineering acceptance and local control result PASS:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02f batch-extract
```

Each runner may receive host network permission once. Runner return or permission denial is followed by close before evidence inspection.

## 6. Stop rules

- no retry, cleanup, automatic reconnect or threshold relaxation
- any gate timeout, failure, disconnect, stale ledger, mismatch or unknown state stops and preserves the hold
- control-upload PASS is required before extraction
- complete engineering PASS requires reviewed receipt/grid/resource/ledger checks and preservation of every earlier failed attempt
- arrays remain unopened and loader unused
- on complete PASS, record result while closed and then release hold; otherwise no batch PASS and no automatic hold release
