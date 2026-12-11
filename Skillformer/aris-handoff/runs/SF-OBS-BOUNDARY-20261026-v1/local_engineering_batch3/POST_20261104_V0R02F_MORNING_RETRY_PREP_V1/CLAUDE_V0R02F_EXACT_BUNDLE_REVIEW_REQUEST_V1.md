# V0R02F morning exact-bundle fresh cross-family review request V1

Status: READ-ONLY REVIEW; NOT EXECUTION AUTHORIZATION.

Please perform one fresh, single-turn review of the supplied V0R02F local retry package. The scientific/data scope and tool chain are unchanged from the supplied V0R02E PASS. Review the new exact bundle, the morning timing bindings, and preservation/disclosure of the V0R02E failed control-upload attempt.

## Prior reviewed state and failure

- Prior V0R02E exact-bundle PASS response: `a59aaace7c2300ce34da7acd08ff3120b04d9942fb7ca0b8c58ea25974655f14`.
- V0R02E control-upload failed before the first server write after all 60 samples failed the unchanged I/O PSI gates. Its failure report is `2aca9fd68258864fc33f141a15e950a6a78c25a863282b47421debbf4891a186`.
- The supplied V0R02E stdout and stderr transcripts are byte-identical to the original runner evidence:
  - stdout: `8bc7ca58710ac6e2261783bf21698143aff9e38e5748286f5dbbfc9733030a9b`, 8,412 bytes;
  - stderr: `ed4bce0f029dfc45edc1eb760928d800a3c1d8dd5c841b534f69379d53790dfe`, 50 bytes.
- V0R02E remains failed and preserved. V0R02F is a new attempt and does not clean, overwrite, or automatically retry it.

## New exact package

- request: `800f47d5f7a2509011d759804deadaf4fbe946bc0ec4c9079e36b7ba61f58441`
- init draft: `e47e93d4c8418c1175391f85258360accc75cbf43410c903a8e64ef91c1c6583`
- retry authorization source: `b496c95af921f9e33653f6cba86cde027b64cfb8add9c4fc1ef994611db7271d`
- canonical retry sidecar: `ce95fd9e503d0090e86e10a7cf64555476ae0bdd7e3acea6617fc99670f44fca`
- canonical batch spec: `36f5c8a2947897e9300e726be195e660ecaf797d3ca29e752f3b2f0ffbd38159`
- validation result: `f77fb28b271acd42e5097d7b7fba50755a28ed7d984eb3e5f89048ccbe0d09ec`
- plan: `507321bae2e14de66328c677a57a2aae2bfb34a2dfb85f68046c21eb6bcc7d7b`
- control-upload script: `3dc5a4e9d41e46cc320c7dff5ebcac7a2eb6513210efff4515fb76648e6713ee`
- control-upload manifest: `b56cc87afe6b4c325fe72b3c989bd07799b9eb87ffd8d2a8b41bf236fca43de8`
- upload list: `9b219ff16440b81350428f3af6ec26fcb6c5ee6f51f0200b53a14456614e69c7`
- worker request: `57dccabe5ee2f8877586b28adb935a3b60bd8f6486a1006c3d2abaeb3d9011ad`
- extraction request: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control policy: `187227f07df804096cd1965d1a5604f8501993a3ea319345ed34418d15c24fa9`

## Required checks

1. Check every supplied SHA/binding and agreement among request, init, plan, manifest, upload list, retry sidecar, worker request, extraction request, policy, and validation result.
2. Confirm the retry is limited to V0 parent `2021.07.23.00.10.00_veh-47`, new attempt `v0r02f-2021.07.23.00.10.00_veh-47`, authoritative pre-run state `FAILED_PRESERVED`, with all earlier attempts preserved.
3. Confirm timing is internally consistent: start deadline `2026-11-05T12:05:00+08:00`, cutoff `12:00`, expiry `12:50`, planned next-mainline action `14:00`, offset `-244`, and final approval must freshly confirm the quiet window through `14:00`.
4. Confirm resource thresholds and 1,800-second wait are unchanged, including I/O PSI 10/5 hard gates and worker 2/1 start gates; another timeout must fail closed before first write/read.
5. Confirm `CUDA_VISIBLE_DEVICES=` occurs exactly once and is empty, and no B, mini, GPU, loader, array, or unrelated-parent access is authorized.
6. Confirm local evidence path length is below 240 and the script is below the fixed upload-size limit.
7. Confirm the package is local-only and cannot authorize policy init, server access, retry, cleanup, or hold release without a later exact user approval.
8. Report any new blocking inconsistency without reopening unchanged findings already closed by the supplied V0R02E PASS unless a changed binding makes them relevant.

Return exactly:

- `VERDICT: PASS` or `VERDICT: BLOCK`
- `SCOPE_COMPLETE: yes` or `no`
- `BLOCKING_COUNT: <integer>`
- blocking findings, if any
- non-blocking findings, if any
- evidence for each required check
- reviewer identity, provider/model family, freshness, and limits

This review does not authorize policy mutation, gate open, VPN/server access, upload, extraction, retry, cleanup, data/array/loader access, GPU use, or hold release.
