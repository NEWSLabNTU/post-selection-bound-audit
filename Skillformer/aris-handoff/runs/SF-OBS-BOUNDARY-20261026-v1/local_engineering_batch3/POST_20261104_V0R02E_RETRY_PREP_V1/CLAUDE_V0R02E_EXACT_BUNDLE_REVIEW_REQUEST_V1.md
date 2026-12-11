# V0R02E exact-bundle fresh cross-family review request V1

Status: READ-ONLY REVIEW; NOT EXECUTION AUTHORIZATION.

Please perform one fresh, single-turn review of the supplied V0R02E local retry package. The scientific/data scope and reviewed tool chain are unchanged from the supplied V0R02D PASS response. Review the new exact bundle, the preservation and disclosure of the failed V0R02D attempt, and all changed identifiers/bindings.

## Prior reviewed state and failure

- Prior V0R02D exact-bundle PASS response: `de0f5e6af66c06206a588c1583de8481809631b2d2c9f51d591784d581975b77`.
- V0R02D control-upload failed before the first server write after all 60 samples failed the unchanged I/O PSI gates. Its failure report is `a135e7eebfe3f7bde8a5674da61877133360b1090ad684e8e2baf5bafb0c9ddf`.
- The supplied stdout and stderr transcripts are byte-identical to the original runner evidence:
  - stdout: `ab51be316fbfe7f7d0cab72e1f8b24f3168d2e25558bd2416bd0e8ca37d75a4a`, 8,412 bytes;
  - stderr: `ed4bce0f029dfc45edc1eb760928d800a3c1d8dd5c841b534f69379d53790dfe`, 50 bytes.
- V0R02D remains failed and preserved. V0R02E is a new attempt and does not clean, overwrite, or automatically retry it.

## New exact package

- request: `98fa827fe1c97e54f1b67617005ef1079b23a7896882413b2c94dd977686f954`
- init draft: `55ad73195593a7c396b99d1a1ea6643d1cde3b414387473feb7ddf0b655d31d1`
- retry authorization source: `1bda112501c904fd8fb9aa8fc5a59568d4e8b302c3b69116157ac6accba10bfa`
- canonical retry sidecar: `258518f9693596a131f594535da8791851528261c8f2a3668e6241b7628ecc95`
- canonical batch spec: `bd943c5b0149f90ba7392db6da05385f0f7937fab0097dba7c318c903a73f847`
- validation result: `8bc1ee85380b7e9627d635014d1b0b03648ec8dfedf428b8540ba451f08b4a17`
- plan: `201aecaeb342265ec8590cb245d186d3b8caad66d8bb452186a1e28b53eb7c01`
- control-upload script: `fed2378f3109fff05d9836d8ad34203b2dcbe939d8533bb40dc25351a1c27681`
- control-upload manifest: `4642212b84e3b1a8b243e2ebae48f1e003293e33e2b2f4480fce4e32a9885945`
- upload list: `8ebbbc52e4fd167e0ca83be37fda822be16cdf04795ccc1bb4911674cdacfe4e`
- worker request: `bd0240c373db2922f7e483c307477fcc017abde42f3177c04b01e7ac4e9a27ab`
- extraction request: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control policy: `d40e7b9c81cf8ba60a9baec722bc3c60fb8a6ce172defa91b485df3e2e1b520f`

## Required checks

1. Check every supplied SHA/binding and the agreement among request, init draft, plan, manifest, upload list, retry sidecar, worker request, extraction request, control policy, and validation result.
2. Confirm the retry is limited to V0 parent `2021.07.23.00.10.00_veh-47`, new attempt `v0r02e-2021.07.23.00.10.00_veh-47`, with the pre-run ledger state `FAILED_PRESERVED` and no cleanup or overwrite of prior attempts.
3. Confirm the resource thresholds are unchanged, including the I/O PSI gates that blocked V0R02D, and that another timeout still fails closed before first write/read.
4. Confirm `CUDA_VISIBLE_DEVICES=` occurs exactly once and is empty in the worker path, and no B, mini, GPU, loader, array, or unrelated-parent access is authorized.
5. Confirm the local evidence path length is below 240 and the control-upload script is below its fixed upload-size limit.
6. Confirm this package remains local-only and cannot authorize policy init, gate open, server access, retry, cleanup, or hold release without a later exact user approval.
7. Report any new blocking inconsistency. Do not reopen unchanged tool-chain findings already closed by the supplied prior PASS unless a changed binding makes them relevant.

Return exactly:

- `VERDICT: PASS` or `VERDICT: BLOCK`
- `SCOPE_COMPLETE: yes` or `no`
- `BLOCKING_COUNT: <integer>`
- blocking findings, if any
- non-blocking findings, if any
- evidence for each required check
- reviewer identity, provider/model family, freshness, and limits

This review does not authorize policy mutation, gate open, VPN/server access, upload, extraction, retry, cleanup, data/array/loader access, GPU use, or hold release.
