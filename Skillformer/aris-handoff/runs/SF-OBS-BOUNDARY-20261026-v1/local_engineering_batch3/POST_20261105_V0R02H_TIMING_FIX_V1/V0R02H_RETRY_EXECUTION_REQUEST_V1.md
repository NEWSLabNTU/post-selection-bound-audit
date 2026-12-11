# V0R02H timing-fixed preserved-failure retry execution request V1

Status: `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`

## 1. Scope and history

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- batch/attempt: `v0r02h` / `v0r02h-2021.07.23.00.10.00_veh-47`
- role and only parent: `V0` / `2021.07.23.00.10.00_veh-47`
- authoritative pre-run state: `FAILED_PRESERVED` in V0 ledger revision 268, SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`
- original `v0b05` failed extraction remains preserved
- prior control-upload failures `v0r02b`, `v0r02d`, and `v0r02e` remain preserved; batch-extract attempts were zero
- `v0r02f` remains preserved as failed/unknown-partial because its SSH evidence stream was incomplete; server-side partial state could not be excluded; its batch-extract attempts were zero
- `v0r02g` was locally built and cross-family reviewed BLOCK on timing; it was never initialized or executed
- canonical retry sidecar SHA: `6d8df6759ccb5532f430e2a2cdda4492f4199eeb3de6e1ac4cf00254d8ff7edb`

The user explicitly decided: `保留 20:00 cutoff，并确认另一主线不早于 21:06`. This document still authorizes no policy init/open, VPN/server access, upload, extraction, cleanup, data/array/loader access, GPU use, K, A4, or training.

Hold disposition: `v0r02f-hold` was released at the recorded time; `v0r02g-clock-hold` remains active unless the user explicitly replaces or releases it. Final execution approval must state the exact hold used for V0R02H.

## 2. Fixed bundle

- plan SHA: `665f26a97b14a44b5a80a16c201b93f2d0e94f7151a0ffcf351fb40de48cbd76`
- control-upload script SHA: `0d6dcada5539dffbed32b1efb4b837fb047b6798400df9d3314e4fbc82000471`
- control-upload manifest SHA: `9ef164f4ab3056d14aa567fb5dc73067e567e3c77ceeb050333c04158ef65bdf`
- upload-list SHA: `bc84f8f9b1d0e5675dfdbf87fcad95637611b6cc93c3a2d5d13e40dc106c8416`
- worker-request SHA: `0c0b10239da69d8c9169b57e6415bb0d3cccd12d84d963929cf26bf629c6160b`
- extraction-request SHA: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control-policy SHA: `7f999210df3ff047d826b0c327ed99f1ca44c9c4c7a3bcc98661dd1961f9f67d`
- strict validation result SHA: `7f1c65abf35320918c8b4d8907318522ade6d817fa6170ed7275b9628efd1f1b`

Pinned tools remain gate v11 `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`, runner v7 `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`, driver v16 `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`, preparer v2 `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`, and validator v2 `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`.

Strict local validation established revision 268, one V0 `FAILED_PRESERVED` parent, longest path 234 `<240`, script 21,803 B `<1 MiB`, and exactly one empty `CUDA_VISIBLE_DEVICES=` token.

## 3. Corrected time and unchanged resource boundaries

- clock SHA / offset / RTT: `6318b7466361552f9e0533c354f2abc71bddf859e25ed5c4e2f0d89eede6dccf` / `-159 s` / `0.8909999999996217 s`
- true start deadline: `2026-11-05T20:05:00+08:00`
- driver cutoff: `2026-11-05T20:00:00+08:00`
- control expiry: `2026-11-05T20:50:00+08:00`
- next-mainline action: `2026-11-05T21:06:00+08:00`
- fixed `stop_before_mainline_seconds`: `2,880 s`; parent timeout: `1,080 s`
- worst-case at cutoff: `20:00 + 18 min = 20:18`; mainline minus protection: `21:06 - 48 min = 20:18`; the bound is met exactly, without threshold relaxation
- unchanged caps: read `6,855,798,784 B`; rchar `37,999,635,661 B`; output `261,095,424 B`; address space 8 GiB; fsize `186,646,528 B`
- unchanged hard gates: load1 `<=24`, MemAvailable `>=8 GiB`, I/O PSI some `<=10`, full `<=5`; wait `<=1,800 s`
- unchanged worker start gates: I/O PSI some `<=2`, full `<=1`, two consecutive samples
- CPU only; no GPU process

The timing bound is exact rather than generous. Any clock/gate/cutoff refusal stops the attempt; the system must not extend cutoff or relax the margin.

## 4. Required final approval facts

Final approval must explicitly bind the exact unreleased hold, VPN/local-awake facts, quiet window through at least `21:06`, `running=false` with all five coexistence fields null, this request SHA, sidecar SHA, attempt id and exact cross-family PASS response SHA. Before each runner only the no-argument `rasdial` presence check is allowed; no automatic reconnect.

## 5. Exact runner commands

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02h control-upload
```

Only after close, engineering acceptance and control result PASS:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py v0r02h batch-extract
```

Each runner may receive host network permission once. Runner return or permission denial is followed by close before evidence inspection.

## 6. Stop rules

- no retry, cleanup, automatic reconnect or threshold relaxation
- any gate timeout, failure, disconnect, stale ledger, mismatch or unknown state stops and preserves the hold
- control-upload PASS is required before extraction
- arrays remain unopened and loader unused
- on complete reviewed engineering PASS, record result while closed and then release the explicitly bound execution hold; otherwise no batch PASS or automatic release
