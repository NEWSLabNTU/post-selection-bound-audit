# B1-B4 blocking-fix round 1 manifest

- Contract: `SF-OBS-BOUNDARY-20261026-v1`
- Date: 2026-11-02 (Asia/Shanghai)
- Scope: new-version local repair of Claude findings B1-B4 only
- Status: `LOCAL_TEST_PASS`; `SAME_FAMILY_PROVISIONAL_PASS`; `CLAUDE_REREVIEW_PENDING`; `NOT_SERVER_AUTHORIZED`; `REAL_K_LOCKED`
- Self-hash rule: this manifest's own SHA-256 is reported externally because embedding it would be self-referential.

## Supplied blocking review

| File | Bytes | SHA-256 |
|---|---:|---|
| `CLAUDE_CROSS_MODEL_REVIEW_RESPONSE.md` | 7363 | `4ffe691dea1c90d1ccf5e9267d0262c37419f65f21477929089fa76b8d5b7d63` |

Reported identity: Claude Opus 5.5, Anthropic, cross-family, not fresh; verdict `BLOCK`, four blocking findings.

## New production candidates

| File | Bytes | SHA-256 |
|---|---:|---|
| `formal_k_filter_bridge_v4.py` | 11083 | `81273c817ae7f1f32fa2220e2e1c9932ac977a85ee52265363c9bf49ec22eda3` |
| `formal_exclusion_reason_counts_v2.py` | 8676 | `5e42a71e0bafa351ea55530e387a4208c3a9749a08779694c92c3875b8371c33` |
| `formal_anchor_rule_compare_v2.py` | 12465 | `cd448164fefa388ea505fae38e59e7a0bc42f54fa73d0644b41b0fb7873704cf` |
| `formal_k_boundary_v6.py` | 12683 | `d8b448063f4c3d630d895a65ead973b87d3c410f1d9db7e933affcf76fc3a149` |
| `formal_k_run_v6.py` | 13986 | `ae2948c3105574164b74d26dc4d028bd765701626e369da3e47392ce1296ebd8` |

## New bounded action wrappers

| File | Bytes | SHA-256 |
|---|---:|---|
| `action_anchor_rule_compare_v2.sh` | 328 | `3db298e4a77cb5b3c4fa68ef951984dcec61965ab8c4a3d83dd3df2a8de6a714` |
| `action_exclusion_reason_counts_v2.sh` | 332 | `46594f899fec0ddcb0d4738c83833cacdfddc84ac40d4137e687c48c08774a51` |
| `action_k_filter_synthetic_v2.sh` | 381 | `e526d29e6aca5a4c4380f7c9791e2d797e6607f8358d2e8c1c9d21a6e829a479` |

## New tests and evidence capture

| File | Bytes | SHA-256 |
|---|---:|---|
| `blocking_fix_fixture_builder_v1.py` | 10369 | `39c6c66be83b16ef90a0934d69849ea6f2d0dcd8d78d8226b048877543ad72ba` |
| `test_real_timelines_prepare_binding_v1.py` | 7099 | `c6e29eb2b751e29ba633bee547c048bd9892b942fd8e6bdaaa2241f6721a0a51` |
| `test_formal_k_gate_v6.py` | 12371 | `f46ae15dd69fd6a75674094f6c4556333aa3c2fca9a0cd804c70a50d6ec5e7a7` |
| `run_blocking_fix_positive_v1.sh` | 3543 | `a1af5cf1f24001250bd681218d134c72cb3ec5b4fec416a7182f83b0159d5740` |
| `run_blocking_fix_fault_injection_v1.sh` | 3251 | `057aee4be48bab6ce00b1cb03e8778f23349ab17124f5d94771bb2641e2cfa46` |
| `capture_blocking_fix_tests_v1.py` | 4882 | `a91046f10ad58ad7b2cfe54f1093b10b4478a5f19d1ce1240b17140223694836` |
| `BLOCKING_FIX_TEST_FAILURE_NOTE_20261102.md` | 934 | `f0005010c12da764855ca0bb18770d70aa78c1fa709bedd98b1ccd705fcb0e49` |

## Test envelopes

| Evidence | Bytes | SHA-256 | Status |
|---|---:|---|---|
| `BLOCKING_FIX_ROUND1_TEST_ATTEMPT1/summary.json` | 3048 | `ef3f1a5e12c66192c57eb68c4f21b48c69c6aed54841e3c18678e814e8c82e7e` | retained; superseded after B1 test-scope review |
| `BLOCKING_FIX_ROUND1_TEST_ATTEMPT2/summary.json` | 3275 | `d8d12d113a8990b46e4c8b5b0197359e43df70aafbcf5991524b8fe0b752b3ca` | final `PASS` |

Attempt 2 binds the exact source hashes above. Both shell scripts exited zero with empty stderr. It records identical real-policy SHA before/after: `af7c5c7c3f806d0fd7e844a0655d9ef94261d3d0cad9156397ab3dff00aff175`.

## Approved real-timeline and frozen-role inputs

These files were read-only inputs to `prepare_binding`; no timeline body or parent identity was emitted.

| Input | SHA-256 |
|---|---|
| `preflight/timeline_full_run01_b1of4/stdout.json` | `9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67` |
| `preflight/timeline_full_run01_b2of4/stdout.json` | `8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba` |
| `preflight/timeline_full_run01_b3of4/stdout.json` | `d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da` |
| `preflight/timeline_full_run01_b4of4/stdout.json` | `b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8` |
| `roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json` | `e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392` |
| `roles/role_allocation_run03/parents.csv` | `ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca` |

## Reports and review material

| File | Bytes | SHA-256 |
|---|---:|---|
| `K_PREP_TOOLS_BLOCKING_FIX_ROUND1_REPORT_20261102.md` | 5783 | `f5f033ab7d99387344d5d8303cc76e9efce93008a5de19ea6ac28ec767df85ad` |
| `K_PREP_TOOLS_BLOCKING_FIX_ROUND1_REPORT.md` | 298 | `b6e359c12ee57570ad8537a4359edc5ff1ea1c77dff40901289068779420be5f` |
| `SAME_FAMILY_BLOCKING_FIX_REVIEW_20261102.md` | 2576 | `5007694d7f90f3b4e1cc90594717f256b0605100a16c204eca7326b372c16402` |
| `CLAUDE_CROSS_MODEL_REREVIEW_REQUEST_B1_B4_ROUND1_20261102.md` | 6015 | `00bdb05a8acc6d76534ee66827a72e55b21cc03b43998e1e82f87e7467406550` |
| `CLAUDE_CROSS_MODEL_REREVIEW_REQUEST_B1_B4_ROUND1.md` | 198 | `760298c40b351696de044cb44c41987a377f9978daffd3f3dc5a8e80a14154c1` |

Same-family reviewer: fresh subagent `/root/k_b1_b4_fix_review`, OpenAI GPT-6/Codex family, same-family provisional. Initial review context was fresh; the B1 fix verification continued in the same session. Verdict `PASS`, blocking 0, new repair-caused non-blocking 0. Claude re-review is pending.

## Preserved old files and batch-checker retirement

The prior `formal_anchor_rule_compare_v1.py`, `formal_exclusion_reason_counts_v1.py`, `formal_k_filter_bridge_v3.py`, `formal_k_boundary_v5.py`, `formal_k_run_v5.py`, and original `MANIFEST.md` still match their prior manifest hashes.

`formal_batch_source_guard_v1.py` remains unchanged at SHA-256 `e52b2d282b0217d3b54e7193043d002b3edacadd711b4d99b89788cabb67a603`. It was not invoked, deployed, or maintained in this round and is retired from this line. The mainline `validate_scaleout_batch_static_v1.py` is the sole batch checker.

## Boundary statement

No server was contacted; no DB, map, mini, numeric array, or real exclusion file was read; no GPU was used. K, A4, and training were not run. The real execution policy, tracker, amendment request, contract, preregistration, old reviewed files, and `SCALEOUT_BATCHES_20261031` were not modified. No policy entry was initialized, no threshold was relaxed, and no automatic retry or cleanup behavior was added.
