# Anchor inventory preparation v1 manifest

- Contract: `SF-OBS-BOUNDARY-20261026-v1`
- Date: 2026-11-02 (Asia/Shanghai)
- Scope: local-only design and source-independent preparation for the two `formal_anchor_rule_compare_v2` inventories
- Status: `LOCAL_SYNTHETIC_PASS`; `SAME_FAMILY_PROVISIONAL_PASS`; `CLAUDE_REVIEW_PENDING`; `REAL_SOURCE_DECISIONS_PENDING`; `NO_REAL_INVENTORY`; `NOT_SERVER_AUTHORIZED`
- Self-hash rule: this manifest's SHA-256 is reported externally because embedding it would be self-referential.

## Archived Claude B1-B4 result

| File | Bytes | SHA-256 |
|---|---:|---|
| `CLAUDE_CROSS_MODEL_REREVIEW_RESPONSE_B1_B4_ROUND1.md` | 3649 | `8c68afb204c64c46557587618bd10969bed908a73c3bff6913332589e9586eea` |
| `CLAUDE_B1_B4_PASS_ARCHIVE_20261102.md` | 1899 | `8e90edec0be9b415898fffb0eefe450406b07a4a95bed20736019b672d0f4322` |

Reported identity: Claude Opus 5.5, Anthropic, cross-family, session not fresh. Verdict: B1-B4 `PASS`, blocking 0.

The archive records that Attempt 2 SHA `af7c5c7c…` was the real `aris-handoff/config/execution_policy.json` during the earlier 15:10 window; the same path was later updated by the parallel mainline and is currently `e6c2f256…`.

## Design and new tools

| File | Bytes | SHA-256 |
|---|---:|---|
| `ANCHOR_INVENTORY_GENERATION_DESIGN_V1_20261102.md` | 7312 | `35e5a0a87947f4ed751f484bdd4bb220d5afba3c062aa7ba103dfaef15ed371e` |
| `formal_anchor_timeline_certificate_v1.py` | 13717 | `889319dbbcd081a378a3d3b1001b3c114b00fa03c8a6f3f53742c033a27285cb` |
| `formal_anchor_inventory_assemble_v1.py` | 13950 | `7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b` |
| `action_anchor_timeline_certificate_v1.sh` | 834 | `5ca436f6023c8d5586e2dd6b7e0339462d8069208a7f2b02832798a5327f70ec` |
| `action_anchor_inventory_assemble_v1.sh` | 796 | `7b5cd77bd10ccd5c7e25ba52295037ee2988a6bbf6ac9001ad2cbc5987372c05` |

No real-source adapter is included. In particular, there is no reader for `inputs_manifest.json`, `.npy` identity arrays, per-parent real exclusions, registered lidar timestamp arrays, DBs, maps, mini data, or server paths.

## Synthetic fixtures, entries, and capture

| File | Bytes | SHA-256 |
|---|---:|---|
| `anchor_inventory_synthetic_fixture_v1.py` | 12971 | `cd0b2ee885c621441f1d574f838537543816394912a46cfa610607f01530ae02` |
| `run_anchor_inventory_positive_v1.sh` | 3005 | `068f0c14716b1ad59a6228aba2dd34c9e96f7ec8a2863527dc80388c3182fa3c` |
| `run_anchor_inventory_fault_injection_v1.sh` | 5269 | `836d0f98ae269894318f86f5893d3a6b0cff39f225780aff8d430a4404d2d702` |
| `capture_anchor_inventory_tests_v1.py` | 4062 | `16ef660d7f0284f86b7f9d11f49febd95bf2ab536b9c2230f674578f467684db` |

Synthetic timeline bytes are generated through the exact `formal_data_boundary_v3.canonical` function and contain exactly one trailing LF.

## Existing comparator consumer, unchanged

| File | Bytes | SHA-256 |
|---|---:|---|
| `formal_anchor_rule_compare_v2.py` | 12465 | `cd448164fefa388ea505fae38e59e7a0bc42f54fa73d0644b41b0fb7873704cf` |
| `action_anchor_rule_compare_v2.sh` | 328 | `3db298e4a77cb5b3c4fa68ef951984dcec61965ab8c4a3d83dd3df2a8de6a714` |

These two files were not modified in this task. They are listed to bind the actual comparison consumer used by the positive test.

## Evidence history

| Evidence | Bytes | SHA-256 | Status |
|---|---:|---|---|
| `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT1/summary.json` | 2311 | `24df9d638160c1d72709641a0005b119938cf7449c9b7688d79fb5cdd360b774` | initial pass; superseded by later source changes |
| `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT2/summary.json` | 2310 | `cd0551993d84c60cf78d4c75727b948bc07a2695c9421b395221936d4fb7c969` | retained failure: deadline parameter wiring |
| `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT3/summary.json` | 2311 | `6c45d7df4864afc1196f30332dc6d54779ea2f4608d94df7934e079a35adefa3` | intermediate pass; superseded |
| `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT4/summary.json` | 2311 | `6670bfe5b8b0c0fb315367b12f96af6d135cb13ceb8fc067ecbfd2ade040e279` | retained failure: synthetic deadline scope |
| `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT5/summary.json` | 2311 | `2f15857b6795e58abc80651f548bb29d7e85bcdc1e3633d24ca8ddd88de9d84a` | intermediate pass; superseded |
| `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT6/summary.json` | 2311 | `0d001af9908b7b26e54bbcd850fc3bb91223fd660d1e21448587675222bb16f6` | intermediate pass; superseded by elapsed/output assertion |
| `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT7/summary.json` | 2311 | `5375e1faa619fc6cf6ef8c6182cfd1ad40580ad87254a711e6d90a5719562d0a` | final `PASS` |

Attempt 7 binds the current hashes of all nine new design/tool/test/capture files. Both suites exit zero with empty captured stderr. It records the unchanged real-policy SHA before and after as `e6c2f256e06bf7f33c66f5830a9bfbceaa89e6cf2ad90f844bc5efeb28bfa1f3`.

## Reports and reviews

| File | Bytes | SHA-256 |
|---|---:|---|
| `ANCHOR_INVENTORY_PREP_REPORT_20261102.md` | 7683 | `63eca9463d31cabfc6576d09497d0b35a7affbae526a1e2a9682a540c4ed2cdd` |
| `SAME_FAMILY_ANCHOR_INVENTORY_REVIEW_20261102.md` | 2441 | `4eb6a5eb13bdf4f31a873f29b7e23493f23cf835d268c12b1dad90a4e1be5817` |
| `CLAUDE_ANCHOR_INVENTORY_PREP_REVIEW_REQUEST_20261102.md` | 8590 | `6342364799508c574bc28d70e01684cecc8f8f80fc43e13a54dee0dd524c99b0` |

Same-family reviewer: native Codex agent `/root/anchor_inventory_review`, OpenAI GPT-6/Codex family, exact serving model unavailable. The initial context was fresh; repair checks continued the same session. Final verdict `PASS`, blocking 0, same-family provisional only. Claude cross-family review is pending.

Recorded non-blocking findings:

1. the certificate wrapper exports `PYTHONPATH` and does not run the main certificate process in Python isolated mode;
2. the capture summary omits comparator and comparator-wrapper hashes; this manifest binds them above.

## Pending user decisions

Real inventory generation remains blocked pending explicit decisions on:

1. server `inputs_manifest.json` plus `record_id.npy` and `anchor_timestamp_us.npy` reads;
2. all D0/V0 per-parent real exclusion reads;
3. actual-anchor handling for full-rule-excluded grids;
4. exact paths, SHAs, parent scope, resource limits, and output destination.

## Boundary statement

No server was contacted; no DB, map, mini, numeric array, or real exclusion file was read; no real timeline was read; no GPU was used. No real inventory was generated. K, A4, real-data filtering, and training were not run. The real execution policy, tracker, amendment request, contract, preregistration, K rules, and previously reviewed files were not modified. No policy entry was initialized, no threshold was relaxed, and no automatic retry or cleanup was added.
