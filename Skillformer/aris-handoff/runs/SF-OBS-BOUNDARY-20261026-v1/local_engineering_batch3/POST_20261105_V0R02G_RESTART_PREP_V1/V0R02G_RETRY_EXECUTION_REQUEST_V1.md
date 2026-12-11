# V0R02G preserved-failure retry execution request V1

Status: `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`

## 1. Scope

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- batch: `v0r02g`
- role: `V0`
- exactly one parent: `2021.07.23.00.10.00_veh-47`
- authoritative pre-run state: `FAILED_PRESERVED` in V0 ledger revision 268, SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`
- original failed extraction attempt `v0b05-2021.07.23.00.10.00_veh-47` remains preserved
- prior control-upload failures `v0r02b`, `v0r02d`, and `v0r02e` remain preserved; their batch-extract attempts are zero
- `v0r02f` remains preserved as a transport failure: its only SSH connection was closed by the remote host before a complete evidence stream was obtained, and batch-extract attempts are zero
- new attempt: `v0r02g-2021.07.23.00.10.00_veh-47`
- canonical retry sidecar SHA: `c8187c14154c11fab53fe0baf278daba0d16c1b8325f806ddba21ed3083762be`

The user authorized the separate clock measurement only. This request itself authorizes no policy init/open, VPN/server access, upload, extraction, cleanup, data/array/loader access, GPU use, K, A4, or training. A fresh cross-family exact-bundle PASS and a new explicit execution approval are both required.

## 2. Fixed bundle

- plan SHA: `564319a79d4257d1a1ca50691b9832c1b5c7ae11409c5b4b948793fdaa2f7b50`
- control-upload script SHA: `08c7e2cd5005311d2bb869f669a1587f9ba9a32086b151dc529dff30abb5101e`
- control-upload manifest SHA: `1e53bd757dc3633005daee6594b4f0de2a87ec11b6d65f861f56051998b9ef58`
- upload-list SHA: `a87a8326b6af43d074003076dbbfa081fc6d810cfc2646af95aa8ceb6caf6c2e`
- worker-request SHA: `d31488e4ae673a221557af77bce954e7d5afc9b71f704bbadf49e055b0c74fe7`
- extraction-request SHA: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control-policy SHA: `7f999210df3ff047d826b0c327ed99f1ca44c9c4c7a3bcc98661dd1961f9f67d`
- strict local validation result SHA: `8056fc2c8d96beba653710163e0c0b96d8a22451af96d9b76b3633b33d436371`

Pinned tools remain gate v11 `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`, runner v7 `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`, driver v16 `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`, preparer v2 `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`, and validator v2 `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`.

Local strict validation established revision 268, one V0 parent, `FAILED_PRESERVED`, longest local evidence path `234 < 240`, control script `21,803 B < 1 MiB`, and exactly one empty `CUDA_VISIBLE_DEVICES=` token.

## 3. Time and resource boundaries

- clock record SHA: `6318b7466361552f9e0533c354f2abc71bddf859e25ed5c4e2f0d89eede6dccf`
- measured offset: `-159 s`; round trip: `0.8909999999996217 s`
- real driver clock formula: `-159 - ceil(0.8909999999996217) - 30 = -190 >= -300`, PASS
- true start deadline: `2026-11-05T20:05:00+08:00`
- driver cutoff: `2026-11-05T20:00:00+08:00`
- control expiry: `2026-11-05T20:50:00+08:00`
- planned next-mainline action: `2026-11-05T20:53:00+08:00`
- unchanged caps: read `6,855,798,784 B`; rchar `37,999,635,661 B`; output `261,095,424 B`; address space 8 GiB; fsize `186,646,528 B`
- unchanged hard gates: load1 `<=24`, MemAvailable `>=8 GiB`, I/O PSI some `<=10`, full `<=5`; wait `<=1,800 s`; parent timeout `1,080 s`
- unchanged worker start gates: I/O PSI some `<=2`, full `<=1`, two consecutive samples
- CPU only; no GPU process

Shared-server activity may again keep I/O PSI above threshold. This is a disclosed risk, not permission to relax any gate. Final approval must confirm the current quiet-window fact through at least `20:53`; otherwise this bundle must not run.

## 4. Required final approval facts

Final approval must explicitly bind a new or continuing unreleased occupancy window, VPN and local-awake facts, the quiet window through at least `20:53`, `running=false` with all five coexistence fields null, this request SHA, canonical retry sidecar SHA, attempt id `v0r02g-2021.07.23.00.10.00_veh-47`, and the exact fresh cross-family PASS response SHA. The present `v0r02g-clock-hold` remains active but the clock approval does not itself authorize batch execution. Before each runner only the approved no-argument `rasdial` presence check may be used; no automatic reconnect.

## 5. Exact runner commands

After fresh exact-bundle PASS and separate final approval:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02g control-upload
```

Only after close, engineering acceptance and local control result PASS:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02g batch-extract
```

Each runner may receive host network permission once. Runner return or permission denial is followed by close before evidence inspection.

## 6. Stop rules

- no retry, cleanup, automatic reconnect or threshold relaxation
- any gate timeout, failure, disconnect, stale ledger, mismatch or unknown state stops and preserves the hold
- control-upload PASS is required before extraction
- complete engineering PASS requires reviewed receipt/grid/resource/ledger checks and preservation of every earlier failed attempt
- arrays remain unopened and loader unused
- on complete PASS, record result while closed and then release hold; otherwise no batch PASS and no automatic hold release
