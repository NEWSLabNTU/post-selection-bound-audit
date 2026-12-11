VERDICT: BLOCK
SCOPE_COMPLETE: no
BLOCKING_COUNT: 3

## Scope Read

I read all supplied documents as text:

- **Package control files:** `USER_ANTHROPIC_COMPACT_REVIEW_APPROVAL_V2.md`, `COMPACT_REVIEW_MANIFEST_V4.json`, `build_compact_package_certificate_v1.py`, `COMPACT_PACKAGE_CERTIFICATE_V1.json`.
- **Catalog V3 material:** `LOCAL_FINAL_CATALOG_REPORT_V3.md`, `READ2_EXECUTION_REQUEST_V2_DRAFT.md`, `REVIEW_MANIFEST_V3.json`, `prepare_complete_read2_catalog_v3.py`, `CATALOG_SOURCES_V3.json`, `test_complete_read2_catalog_v3.py`, `build_receipt_verification_certificate_v1.py`, `RECEIPT_VERIFICATION_CERTIFICATE_V1.json`, `TEST_RESULT_V3.json`, `READ2_COMPLETE_CATALOG_V3.json`, `CATALOG_STATUS_V3.json`.
- **Bundle candidate:** `PAYLOAD_BOUNDS.json`, `NOT_AUTHORIZED.json`.
- **Final ledgers:** D0 rev 348, V0 rev 270, A rev 90.
- **Unchanged read2 V1 toolchain:** `prepare_read2_bundle_v1.py`, `k_read2_common_v1.py`, gate, runner, remote, worker, D1 adapter v2, counts v3, `read2_local_pipeline_v1.py`, `PIPELINE_DEPENDENCIES_V1.json`, `LOCAL_INPUTS_FULL_TEMPLATE_V1.json`, `CLAUDE_REVIEW_RESPONSE_V1.md`.

I did not see, and do not claim to have inspected:

- the four omitted JSON bodies (frozen scope, worker spec, upload plan, read plan);
- the 352 original receipt bodies;
- the real `execution_policy.json`;
- the refused ATTEMPT1 catalog output.

I counted 32 supplied documents plus the request. The approval says 34 files, so one listed file may be absent. I cannot tell which.

## Blocking Findings

These three items are evidence and scope gaps, not engineering defects in the production input. The request requires each one to be confirmed, and the review rules do not allow PASS while any required obligation is unverifiable.

**B1. Request check 1 (recompute every supplied file SHA) cannot be performed.**
- This review is single-turn and tool-less, so I cannot compute SHA-256 over any document.
- What I did verify is that the declared hashes are consistent with each other across documents:
  - catalog `4a3c9b2d…` appears in the report, `CATALOG_STATUS_V3.json` `catalog_sha256`, `TEST_RESULT_V3.json`, the receipt certificate's `catalog.sha256`, and the compact `EXPECTED["catalog"]`;
  - ledger SHAs `0ee4375a…`, `2d33fd55…` and `3794ba2f…` match across `CATALOG_SOURCES_V3.json`, `REVIEW_MANIFEST_V3.json`, `EXPECTED` and the report table;
  - receipt certificate `a98582d3…` matches across `EXPECTED`, the V4 manifest and the report;
  - worker, upload and read plan SHAs match across the V4 manifest, `EXPECTED`, the certificate `source_files`, and the draft request;
  - toolchain SHAs match between `REVIEW_MANIFEST_V3.external_fixed_inputs` and the certificate `plans.chain_sha256`.
- Cross-document consistency is not byte recomputation. That still has to be done by a tool-capable verifier.

**B2. Request check 8 (refused seven-digit candidate preserved as history) cannot be verified.**
- The only evidence is the narrative in `LOCAL_FINAL_CATALOG_REPORT_V3.md`: "该失败输出保留" (the failed output was kept).
- No ATTEMPT1 artifact, path, or SHA is supplied or pinned anywhere, including in `REVIEW_MANIFEST_V3.json`.
- The ATTEMPT2 half of the check does verify:
  - `CATALOG_SOURCES_V3.snapshot_at_utc = "2026-11-05T20:30:54.014503+08:00"` has six fractional digits.
  - That value is consumed by `k_read2_common_v1.instant()` (`datetime.fromisoformat`), which on Python 3.9 accepts 6 digits and rejects 7.

**B3. Request check 6 (no policy entry initialized) cannot be verified from the supplied evidence.**
- The real policy and its SHA `a80cdc00…` are only asserted in the report. No policy bytes or audit are supplied.
- The parts of check 6 that do verify from supplied files:
  - `CATALOG_STATUS_V3.execution_authorized=false`;
  - `NOT_AUTHORIZED.json` has `status=LOCAL_PREP_ONLY_NOT_AUTHORIZED` and requires independent upload/read approval;
  - `COMPACT_PACKAGE_CERTIFICATE_V1.assertions.execution_authorized=false`;
  - 1,800 s appears only as `worker_spec.max_seconds` and plan `reader_seconds`, and the draft request is explicitly unapproved.

## Non-Blocking Findings

**N1. The catalog generator's active-attempt check never fires.**
- `prepare_complete_read2_catalog_v3.py` `build()` checks `row.get("active_attempt_id") is None`.
- The ledger schema key is `active_attempt`; see every entry in the three ledgers. `active_attempt_id` never exists, so `.get()` always returns `None` and the check passes unconditionally.
- The report's claim that "V3 强制 … 没有 active attempt" (V3 enforces no active attempt) is therefore false for this tool.
- This production input is unaffected:
  - every supplied ledger entry shows `"active_attempt":null`;
  - `build_compact_package_certificate_v1.py` correctly checks `entry["active_attempt"] is not None`, and the certificate reports `active_attempt_count: 0` for each role.
- Fix the key before reusing V3.

**N2. Negative tests are missing.**
- No test exists for:
  - an active attempt (which would have exposed N1);
  - a terminal record of kind `failure_record`;
  - a receipt identity/role/parent mismatch;
  - a ledger scope that differs from the frozen scope;
  - a B or unknown role in the frozen scope.
- None of these blocks this exact input, because the real ledgers satisfy each invariant and the compact certificate re-checks terminal pins against the catalog.

**N3. The compact certificate binds some bundle fields only by count or name, not by value.**
- `d1_action.accepted_parent_receipts` and `count_action.receipts` are only length-checked.
- Non-receipt uploads other than `spec.json` are only name-checked.
- `d1_action.d2_report` and `upload["reader_spec"]` are not checked.
- The runtime path still fails closed: `k_read2_common_v1.load_plan` binds count receipts to uploads, uploads to fixed module SHAs, and `reader_spec` to the spec. The worker enforces the fixed D2 path and SHA `c567cc90…`. `prepare_read2_bundle_v1.py` itself calls `load_plan` at generation.
- Adding these checks to the certificate would make it self-sufficient for request item 4.

**N4. Production-only receipt checks recommended earlier are not evidenced.**
- Prior review `CLAUDE_REVIEW_RESPONSE_V1.md` non-blocking item 2 recommended locally running the production-only checks on real receipts before upload: `role_output_dir` under WORK, not under `runtime` or `data/h5`.
- No artifact here shows this was done for the three new receipts. The receipt certificate does not check `role_output_dir`.
- A remote failure here would consume the single no-retry read attempt.

**N5. `as_of_utc` / `snapshot_at_utc` carries a `+08:00` offset rather than UTC.**
- This is functionally accepted by `instant()`, but the naming is misleading.

**N6. The provenance chain for the omitted plans is partly narrative.**
- That the four omitted JSONs were produced by the reviewed `prepare_read2_bundle_v1.py` (SHA `5473de67…`) rests on the report; no generation log is supplied.
- `PAYLOAD_BOUNDS.file_count=356` agrees with the certificate's `upload_count=356` (352 receipts, 3 modules, `spec.json`).

## Evidence

**Ledger counts and invariants (check 2).**
- From the certificate:
  - `final_ledgers` = A 45, D0 174, V0 133, all `ENGINEERING_ACCEPTED`, `active_attempt_count` 0;
  - `role_counts` = 45/174/133;
  - `duplicate_parent_count` 0;
  - `frozen_scope.roles` = `["A","D0","V0"]`, so no B.
- The catalog `parents` and `receipts` lists are sorted (A, D0, V0) and pair-identical.
- The generator's `parent_pairs` rejects duplicate parents, and the role-count gate is hard-coded.
- I spot-checked catalog receipt pins against the ledger terminal records; they match. For example, the D0 first parent pin `a93bf387…` and the V0 `2021.07.23.00.10.00_veh-47` pin `b2b8c48c…` both agree.

**Three former gaps (check 3).**
- D0 `2021.05.14.00.01.18_veh-30`:
  - attempt `first_d0_extract_v1_20261031_attempt1`;
  - receipt under `POST_20261102_CLOCK_METADATA_NEXT44…/FIRST_D0_METADATA_RECEIPT_GENERIC_V4_ATTEMPT1`, recorded 2026-11-04.
- V0 `2021.07.22.17.54.22_veh-17`:
  - `attempt_history[0]` is the v0b04 `failure_record` `efb8b734…`, preserved;
  - `[1]` is v0r01 with `retry_approval` `9e1a437e…`, terminal `parent_receipt` `e3632b9b…`.
- V0 `2021.07.23.00.10.00_veh-47`:
  - `[0]` is the v0b05 `failure_record` `850c70dd…`, preserved;
  - `[1]` is v0r02i with `retry_approval` `8704c9ce…`, receipt `b2b8c48c…`.
- The catalog V3 generator uses `history[-1]` and requires `kind=="parent_receipt"`, so failed attempts remain history and are not overwritten.

**Generators fail closed (check 1, logic portion).**
- `build_compact_package_certificate_v1.py` `load_fixed` raises on any SHA mismatch. The output directory uses `mkdir(exist_ok=False)`.
- `build_receipt_verification_certificate_v1.py` pins the catalog SHA, then for every receipt:
  - checks absolute path, no symlink, and the 4 MiB cap;
  - checks SHA equality;
  - checks schema, contract, status, role, parent and `numeric_arrays_read_by_receipt is False`;
  - enforces the 352 count and 174/133/45 role counts.

**Compact certificate scope (check 4).**
- `frozen_catalog_worker_exact_order_match` holds.
- `d1_action` has 307 parents and 307 receipts, which equals 174 + 133 and covers D0/V0 only.
- `count_action` has 352 parents and 352 receipts.
- The A snapshot equals the catalog's A parents (45).
- Receipt uploads are bound to catalog path and SHA by exact key.
- The only differences between the upload and read plans are `action` and `entry`, with entries `k_read2_fv2u` and `k_read2_fv2r`.

**Bundle schema and caps (check 5).**
- `prepare_read2_bundle_v1.prepare` requires the catalog key set to equal `{schema,parents,receipts,A_acceptance_snapshot}`. The supplied catalog matches.
- `PAYLOAD_BOUNDS`: `payload_upper_bytes` 1,623,434 ≤ `payload_cap_bytes` 2,097,152 (`SCRIPT_CAP`).
- `wire_cap_bytes` 188,743,680 = `180<<20`, unchanged. There is no split path; prepare refuses when over the cap.

**Negative tests (check 7).**
- `TEST_RESULT_V3.json` records exit 2 for the unfinished, bad-receipt-SHA and bad-ledger-SHA cases. The asserted stderr substrings match the generator's `require` messages.

**Boundaries unchanged (check 9).**
- `CATALOG_STATUS_V3` and the compact certificate assert no server access and no numeric-array reads.
- Toolchain SHAs are unchanged versus `REVIEW_MANIFEST_V3`.
- The frozen-scope SHA `4ac7aea3…` equals the constant in `load_plan`.
- The local pipeline still emits `COMPARISON_REQUIRES_USER` and `K_frozen: False`.
- A counts keep the input-only `records_meaning`.
- No preregistration, statistics, role, or A/B change appears in any supplied file.

## Limits

- I did not compute any hashes, run code, connect to a server, or read arrays, DBs, maps, exclusion contents, the policy, the omitted JSONs, or the receipt bodies.
- Every statement about the omitted files rests on the supplied generator's logic plus the claim that its output is `COMPACT_PACKAGE_CERTIFICATE_V1.json` (SHA `c25ac908…`), which I could not recompute.
- To reach PASS, B1–B3 need a tool-capable byte-SHA recomputation, a pinned ATTEMPT1 refusal artifact, and policy/audit evidence. N1 should be fixed before V3 is reused.
- **Reviewer:** Claude Opus 5.5, Anthropic (Claude family), cross-family relative to the producer; fresh single-turn, read-only session.
- This is an engineering review only. It authorizes nothing.