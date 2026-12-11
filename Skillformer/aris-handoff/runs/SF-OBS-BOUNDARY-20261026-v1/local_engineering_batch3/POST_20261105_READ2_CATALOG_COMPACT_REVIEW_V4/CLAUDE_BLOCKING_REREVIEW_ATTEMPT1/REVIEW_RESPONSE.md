VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

I read all supplied text in full, including:

**Re-review control files**
- `USER_ANTHROPIC_BLOCK_REREVIEW_PREAUTH_V1.md`
- `FILE_COUNT_RECONCILIATION_V1.md`
- `ATTEMPT1_REFUSAL_EVIDENCE_V1.json`
- `verify_blocking_evidence_v1.py`
- `BLOCKING_EVIDENCE_ATTEMPT2/BLOCKING_EVIDENCE_VERIFICATION_V1.json`
- `READ2_COMPACT_V4_API_REVIEW_SPEC.json`
- `CLAUDE_API_REVIEW_ATTEMPT2/CALL_META.json` and `REVIEW_RESPONSE.md`

**ATTEMPT1 material**
- `REAL_COMPLETE_CATALOG_V3/READ2_COMPLETE_CATALOG_V3.json`
- `REAL_COMPLETE_CATALOG_V3/CATALOG_STATUS_V3.json`

**The original 33-file compact package**
- Catalog V3 material, ledgers, compact and receipt certificates.
- The unchanged read2 V1 toolchain.

Scope is limited to whether B1–B3 are closed. The prior non-blocking items N1–N6 are noted but are not re-adjudicated.

## Blocking Findings

None.

### B1/B2/B3 closure table

| Item | Prior gap | Evidence now supplied | Closed? |
|---|---|---|---|
| **B1** | Supplied-file SHAs not recomputed | See B1 detail below | Yes |
| **B2** | Refused seven-digit candidate not pinned | See B2 detail below | Yes |
| **B3** | No policy evidence | See B3 detail below | Yes, within the disclosed evidence boundary |

**B1 detail**
- `verify_blocking_evidence_v1.py` `main()` takes the following steps:
  - pins `SPEC_SHA=626d6654…`;
  - requires `len(files)==33` and 33 unique entries;
  - rejects missing files and symlinks;
  - records `bytes` and `sha256` for each file.
- The output `verified_review_files` lists 33 entries.
- I cross-checked all 33 observed hashes against the supplied document hashes. Every one matches. Examples:
  - request `4cc27173…`
  - approval `bcdfec6a…`
  - manifest `19ee9034…`
  - generator `42708951…`
  - certificate `c25ac908…`
  - report `984c9709…`
  - draft `e6468f30…`
  - REVIEW_MANIFEST_V3 `2df9c7dc…`
  - catalog `4a3c9b2d…`
  - status `186dcdcd…`
  - PAYLOAD_BOUNDS `8e2f2143…`
  - NOT_AUTHORIZED `025cb466…`
  - ledgers `0ee4375a…`, `2d33fd55…`, `3794ba2f…`
  - the 12 toolchain and support files, `5473de67…` through `26b64beb…`
- The 34-vs-33 discrepancy is disclosed in `FILE_COUNT_RECONCILIATION_V1.md`. The API spec contains exactly 33 paths. Sending fewer files than the 34 approved is within the approved scope.

**B2 detail**
- The ATTEMPT1 catalog is supplied at `62b3a860…`. Its `as_of_utc` is `2026-11-05T20:30:54.0145035+08:00`.
- The ATTEMPT1 status file `af270659…` references the same catalog SHA. It sits in a separate directory (`REAL_COMPLETE_CATALOG_V3`) from ATTEMPT2 (`REAL_COMPLETE_CATALOG_V3_ATTEMPT2`).
- The verifier checks both catalog SHAs and the fractional-digit counts (7 and 6). It also requires that `datetime.fromisoformat` rejects the 7-digit value and accepts the 6-digit value.
- It checks the refusal evidence:
  - `native_exit_code==2`;
  - the exact stderr text;
  - the SHA of each reproduction artifact.
- The refusal mechanism is consistent with the code:
  - `prepare_read2_bundle_v1.prepare` writes `worker_spec.json`, `PAYLOAD_BOUNDS.json` and then `upload_plan.json` before calling `c.load_plan`.
  - `load_plan` then fails at `instant(snapshot["as_of_utc"])`.
  - Exactly those three partial files are listed, with no read_plan and no NOT_AUTHORIZED.
- The SHAs are consistent:
  - The worker_spec and PAYLOAD_BOUNDS SHAs equal ATTEMPT2's, as expected: neither contains a timestamp or an output path.
  - The upload_plan SHA differs between production (`ae3f3872…`) and reproduction (`5bfd9165…`). This is consistent: the plan embeds the output-directory path for `spec.json` and `reader_spec`.

**B3 detail**
- The verifier pins `POLICY_SHA=a80cdc00…`. This is the same value the report asserts before and after local prep.
- It fails on either of two conditions:
  - any byte occurrence of `k_read2_20261105_full_v2`, `k_read2_fv2u`, `k_read2_fv2r` or `READ2_FINAL_CATALOG`;
  - any top-level key matching `(^|_)read2($|_)`. This regex would catch `k_read2_fv2u` and `k_read2_test_*`.
- The output reports 101 entries, all counts 0, an empty `read2_top_level_keys`, and `candidate_policy_entry_initialized=false`.
- The gate (`k_read2_gate_v1.py` init) writes a top-level entry named `plan["entry"]`. Absence of these names is therefore sufficient for this check.

## Non-Blocking Findings

1. **The verifier records hashes but does not assert them.** It writes the observed hash for each of the 33 files without comparing it to a declared expected value. Closure depends on the cross-check I performed above. A future version should embed and assert the expected hashes.
2. **Production partial outputs are pinned by SHA only.** `ATTEMPT1_REFUSAL_EVIDENCE_V1.production_attempt1` gives SHAs for the original partial outputs but no directory path, and the verifier does not re-hash them. History preservation is evidenced by the verified ATTEMPT1 catalog and status, plus the reproduction. The original partial bundle bytes themselves are not tool-verified.
3. **No interpreter version is pinned.** The verifier does not assert Python 3.9. Its guard ("unexpectedly accepted the seven-digit timestamp") would fail on Python 3.11+, so a PASS output implies a pre-3.11 parser. The production local interpreter should still be pinned explicitly.
4. **The verifier does not re-hash the four omitted bundle JSONs** (frozen scope, worker spec, upload and read plans). They remain bound by the compact certificate pins and by `load_plan` at runtime.
5. **Cosmetic:** the verifier's error string says "fixed 34-file review spec SHA differs" while it enforces 33 files.
6. **Prior items N1–N6 remain open in the project record.** N1 is the `active_attempt_id` key bug in the V3 generator. N4 is the unevidenced production-only `role_output_dir` check; a failure there would consume the single read attempt. Both should be resolved before any execution request.

## Evidence

- **B1:** `verify_blocking_evidence_v1.py` lines enforcing `SPEC_SHA` and `len(files) != 33`; the `verified_review_files` array in the output, with all 33 hashes matching the supplied document SHAs.
- **B2:**
  - `FIRST_CATALOG_REL` SHA check `62b3a860…`; `fraction_digits` checks; the `fromisoformat` try/except;
  - `refusal["reproduction"]["stderr_complete"]` equality;
  - the `partial_output` SHA loop over `REPRO_REL`;
  - `prepare_read2_bundle_v1.prepare` ordering (new_json for the plan, then `load_plan`);
  - `k_read2_common_v1.instant`.
- **B3:** `POLICY_SHA` check; the `forbidden_needles` byte counts; the `read2_top_level_keys` regex; the output `policy_lock` block.
- **Authorization:** `USER_ANTHROPIC_BLOCK_REREVIEW_PREAUTH_V1.md` covers exactly one re-review. `CALL_META.json` shows the prior call had `retry_performed=false`.

## Limits

- I did not compute any hash or run any code.
- Closure rests on the tool-capable verifier's logic and its supplied output. I cannot independently confirm that the output was produced by running that exact verifier on those exact bytes.
- The policy body was deliberately withheld. The B3 conclusion is bounded by the verifier's checks on the pinned SHA.
- No server, array, DB, exclusion-content or policy access occurred.
- This PASS closes only this local engineering re-review. It authorizes no upload or read, no policy write, no K freeze, no A4, no GPU use and no training.

**Reviewer:** Claude Opus 5.5, Anthropic (Claude family), cross-family relative to the producer. Fresh single-turn, read-only session.