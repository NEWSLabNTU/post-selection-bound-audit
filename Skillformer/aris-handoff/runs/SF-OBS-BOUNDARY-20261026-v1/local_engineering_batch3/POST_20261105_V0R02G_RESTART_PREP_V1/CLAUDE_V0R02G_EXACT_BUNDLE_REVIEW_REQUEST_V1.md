# V0R02G exact-bundle fresh cross-family review request V1

Status: `READ-ONLY REVIEW; NOT EXECUTION AUTHORIZATION`.

Please perform one fresh, single-turn review of the supplied V0R02G local retry package. The scientific/data scope and fixed retry tool chain are unchanged from the supplied V0R02F PASS. Review the new exact bundle, the newly measured clock binding, and preservation/disclosure of the V0R02F transport failure.

## Prior reviewed state and new failure

- Prior V0R02F exact-bundle PASS response: `8c81713f6b042680e5c84d1d180aac480bf3f44655140c580505b4f0d4c9860e`.
- V0R02F control-upload made one SSH attempt, but the server immediately closed the connection. The outcome was return code 255, `stream_complete=false`, stderr `Connection closed by 10.4.42.243 port 22`, and batch-extract attempts remained zero.
- V0R02F failure report: `b6fd951a1e44f7e248de34ec9c713db34edadb87634e31c490b3e88ea3859134`.
- V0R02F execution status report: `dc4b97688cd065731068d01d3f4fb508df18bb6643dc3d9670e24e30211224df`.
- V0R02F remains failed and preserved. V0R02G is a new attempt and does not clean, overwrite, or automatically retry it.

## New clock evidence

- clock measurement: `6318b7466361552f9e0533c354f2abc71bddf859e25ed5c4e2f0d89eede6dccf`
- engineering acceptance report: `21f6d5835b7dff2ec23342b999b477d03a202be7e9a61758341e0e09a067f27f`
- measured offset: `-159 s`; round trip: `0.8909999999996217 s`
- fixed driver formula: `-159 - ceil(0.8909999999996217) - 30 = -190 >= -300`, PASS

## New exact package

- request: `8712af994dd83bf435d81fb30fb05145b346b215cde36c000dce9069a05db6fb`
- init draft: `965c04a0c63dec2045dd7d4104e44cfcd14a898806ae7ef5aae795e332c4f165`
- retry authorization source: `eb0867ec91dabd7fa4a36abf3c6308b2d8ed35d3c28cf9e1162a8f2b089332f2`
- canonical retry sidecar: `c8187c14154c11fab53fe0baf278daba0d16c1b8325f806ddba21ed3083762be`
- canonical batch spec: `cc6a3132937ebb60b1e3db22b01d86ef1d005c0e29383e50ea32cb7c8e7290a6`
- validation spec: `d6af69eb8f6432659ca8d0d0bd28a18bfbf87cf85ad3c421490c08d473b7dfd6`
- validation result: `8056fc2c8d96beba653710163e0c0b96d8a22451af96d9b76b3633b33d436371`
- request spec: `7721d4f9ef1d8a7ac55dc73c2fe1b884d3c45e18582c44e94901db17ca2326be`
- plan: `564319a79d4257d1a1ca50691b9832c1b5c7ae11409c5b4b948793fdaa2f7b50`
- control-upload script: `08c7e2cd5005311d2bb869f669a1587f9ba9a32086b151dc529dff30abb5101e`
- control-upload manifest: `1e53bd757dc3633005daee6594b4f0de2a87ec11b6d65f861f56051998b9ef58`
- upload list: `a87a8326b6af43d074003076dbbfa081fc6d810cfc2646af95aa8ceb6caf6c2e`
- worker request: `d31488e4ae673a221557af77bce954e7d5afc9b71f704bbadf49e055b0c74fe7`
- extraction request: `37d0bbe4b42143b589e2f2807a6baf1d2412e0531db2490b4ea26530597ab68d`
- control policy: `7f999210df3ff047d826b0c327ed99f1ca44c9c4c7a3bcc98661dd1961f9f67d`

## Required checks

1. Check every supplied SHA/binding and agreement among request, init, clock record, plan, manifest, upload list, retry sidecar, worker request, extraction request, policy, specs, and validation result.
2. Confirm the retry is limited to V0 parent `2021.07.23.00.10.00_veh-47`, new attempt `v0r02g-2021.07.23.00.10.00_veh-47`, authoritative pre-run state `FAILED_PRESERVED`, with all earlier attempts preserved.
3. Confirm timing is internally consistent: deadline `2026-11-05T20:05:00+08:00`, cutoff `20:00`, expiry `20:50`, next-mainline action `20:53`, offset `-159`, and final approval must freshly confirm the quiet window through `20:53`.
4. Confirm resource thresholds and the 1,800-second wait are unchanged, including I/O PSI 10/5 hard gates and worker 2/1 start gates; any timeout must fail closed before first write/read.
5. Confirm `CUDA_VISIBLE_DEVICES=` occurs exactly once and is empty, and no B, mini, GPU, loader, array, or unrelated-parent access is authorized.
6. Confirm local evidence path length is below 240 and the script is below the fixed upload-size limit.
7. Confirm the package and review are local-only and cannot authorize policy init, server access, retry execution, cleanup, or hold release without a later exact user approval.
8. Report any new blocking inconsistency without reopening unchanged findings already closed by the supplied V0R02F PASS unless a changed binding makes them relevant.

Return exactly:

- `VERDICT: PASS` or `VERDICT: BLOCK`
- `SCOPE_COMPLETE: yes` or `no`
- `BLOCKING_COUNT: <integer>`
- blocking findings, if any
- non-blocking findings, if any
- evidence for each required check
- reviewer identity, provider/model family, freshness, and limits

This review does not authorize policy mutation, gate open, VPN/server access, upload, extraction, retry execution, cleanup, data/array/loader access, GPU use, or hold release.
