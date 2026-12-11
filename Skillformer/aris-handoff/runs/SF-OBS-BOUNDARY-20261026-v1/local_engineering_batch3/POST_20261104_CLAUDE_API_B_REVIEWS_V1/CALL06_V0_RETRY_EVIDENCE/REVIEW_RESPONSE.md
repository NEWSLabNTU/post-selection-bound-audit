VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

This is a focused rereview of prior blocker B1 only, as the authoritative request (`CLAUDE_CROSS_MODEL_EVIDENCE_REREVIEW_REQUEST_V3.md`) directs. I read the following supplied documents as text.

**Previous review**
- `.aris/traces/research-review/2026-11-04_run01/003-v0-retry-tools-v2-review.response.md`
  - Supplied SHA `2196bbf4…`.
  - Matches `previous_block_response_sha256` in `REVIEW_MANIFEST_V3.json` and the SHA cited in `LOCAL_EVIDENCE_FIX_REPORT_V3.md`.

**V3 evidence fix**
- `LOCAL_EVIDENCE_FIX_REPORT_V3.md`
- `FAILED_ATTEMPTS_AND_WORKTREES_MANIFEST_V3.json`
- `build_failed_evidence_manifest_v3.py`
- `REVIEW_MANIFEST_V3.json`

**V2 package**
- `LOCAL_FIX_REPORT_V2.md` (`cb96d0fb…`)
- `REVIEW_MANIFEST_V2.json` (`5c798a5c…`)
- `test-evidence/V2_CHAIN_ATTEMPT7/TEST_RESULT_V2.json` (`d42c910c…`)
- All three SHAs match their entries in `REVIEW_MANIFEST_V3.json.files`.

**Spot-check evidence**
- `test-evidence/V2_CHAIN/validation_spec.json`
- `test-evidence/V2_CHAIN_ATTEMPT2/validation_spec.json`
- `test-evidence/V2_CHAIN_ATTEMPT5/validation_result.json`
- `aris-handoff/rtv2_v5/vr04/BATCH_EXTRACT_ATTEMPT1/batch_summary.json`

Candidate code was not re-reviewed. `REVIEW_MANIFEST_V3.json` declares `candidate_code_changed: false`.

## Blocking Findings

None.

## Non-Blocking Findings

**N1. The inventory publishes only tree-level commitments, not per-file rows.**
- `build_failed_evidence_manifest_v3.py:inventory` computes per-file `relative_path`, `size_bytes` and `sha256` rows.
- It then emits only `file_count`, `size_bytes` and `tree_sha256`.
- The commitment is deterministic and recomputable, which is enough to close B1. However, a future mismatch could not be localized to a specific file.
- Recommendation: persist the per-file rows, either in the manifest or in a sidecar.

**N2. Intermediate tool drafts used by the failed attempts are not inventoried.**
- `V2_CHAIN_ATTEMPT5/validation_result.json` records `driver_sha256` `22b01e34…` and `preparer_sha256` `1a93ce4a…`.
- Neither matches driver v16 (`4b948272…`), driver v15 (`a405af20…`) or preparer v2 (`00078da1…`).
- So the attempt-5 evidence was produced by pre-final drafts of v16 and preparer v2, and those bytes are not shown to be preserved.
- The `rtv2_v5` worktree may contain them, but that cannot be determined from the supplied text.
- This does not affect the preservation of numbered predecessor versions or of the failed evidence itself. It does limit exact reproduction of attempt 5.

**N3. Causes for attempts 2–4 rest on the historical record.**
- Causes 3 and 4, and the attempt-2 path-ceiling detail, are consistent with the V2 report and the file counts.
- No attempt-3 or attempt-4 artifact was supplied for direct confirmation.
- The request does not require this verification.

**N4. Builder edge case: Windows junctions.**
- The builder rejects symlinks via `is_symlink()`.
- On Python 3.9 this does not detect NTFS junctions.
- This is low risk for these evidence trees.

**N5. The six prior non-blocking notes remain open.**
- The V3 report explicitly records that they are deferred. This is acceptable for an evidence-only round.

## Evidence

### Obligation 1: paths, total sizes and deterministic SHA-256 inventories

`FAILED_ATTEMPTS_AND_WORKTREES_MANIFEST_V3.json.entries` contains nine entries. Each has an absolute `path`, `file_count`, `size_bytes`, `tree_sha256` and `tree_sha256_algorithm`. The entries cover:
- `failed_attempt_1` through `failed_attempt_6`, located at `test-evidence/V2_CHAIN` and `V2_CHAIN_ATTEMPT2` through `V2_CHAIN_ATTEMPT6`;
- `attempt_5_worktree` (`rtv2_v5`);
- `attempt_6_worktree` (`rtv2_v6`);
- `passing_attempt_7_worktree` (`D:\Codex\Skillformer\aris-handoff\rtv2_v7`), with 558 files and 17,889,008 bytes.

The builder is deterministic on its face:
- `sorted(path.rglob("*"), key=as_posix)` gives a fixed ordering.
- It refuses symlinks.
- It hashes in 1 MiB chunks.
- It forms a canonical byte string of `relative_path NUL size NUL sha LF`.
- It writes JSON with `sort_keys=True`.
- It raises if any required directory is absent, so all nine directories existed when it ran.

The report totals are arithmetically correct:

| Quantity | Calculation | Result |
|---|---|---|
| File count | 547 + 548 + 2 + 11 + 11 + 11 | 1,130 |
| Bytes | 17,138,111 + 17,139,268 + 967 + 3 × 531,101 | 35,871,649 |

Attempts 4–6 share the same count and size but have distinct tree hashes. This is consistent with separate runs whose content differs.

The manifest SHA `3b7a0e42…` matches across three places: the report, `REVIEW_MANIFEST_V3.json` and the supplied document. The builder SHA `11363269…` likewise matches across the supplied document and `REVIEW_MANIFEST_V3.json`.

### Obligation 2: six-entry enumeration with no invented cause for attempt 6

The V3 report lists exactly six failed attempts. It explicitly acknowledges the earlier six-into-five compression. Attempt 6 is stated as "exact local test-harness exception was not persisted and therefore remains unknown … not a sixth inferred product defect." No cause is claimed.

Spot checks against the supplied evidence:

- **Attempt 1:** `V2_CHAIN/validation_spec.json.batch_spec.path` ends in `\V2_CHAIN\batch_spec.json`, the request-shaped file. Attempt 2 instead points to `canonical_batch_spec.json`. This matches cause 1.
- **Attempt 2:** the spec carries `max_local_evidence_path_length: 240` under the long package evidence root. Attempt 5's evidence was moved to the short `rtv2_v5` root, with a longest path of 154. This is consistent with cause 2.
- **Attempt 5:** `rtv2_v5/.../batch_summary.json` has `reason: "Refused: policy does not bind the exact retry approval record"`, `status: STOPPED_DRIVER_ERROR` and `retry_performed: false`. This matches cause 5.
- **Attempt 7:** remains excluded and unchanged (`TEST_RESULT_V2.json` SHA matches).

### Obligation 3: old versions and evidence remain preserved

- The V2 report, V2 manifest and attempt-7 result are re-pinned by unchanged SHAs in `REVIEW_MANIFEST_V3.json`.
- The V2 manifest still pins all five candidate tool SHAs.
- The V2 report's erroneous five-cause text is superseded by the V3 report rather than edited, which preserves the historical record.
- Predecessor-version preservation was verified in the prior review and is unaffected, because no code changed.
- Failed evidence is now hash-committed.
- See N2 for the intermediate-draft caveat.

## Limits

- **Reviewer:** Claude Opus 5.5, from Anthropic (Claude model family). This was a fresh single-turn, read-only session, and it is cross-family relative to Codex.
- **No execution:** I ran no code and opened nothing beyond the supplied text. I could not recompute the tree hashes, the byte counts or the on-disk state. The inventory values are accepted as builder output, cross-checked only for internal and arithmetic consistency.
- **Unsupplied contents:** the contents of attempts 3, 4 and 6 and of the `rtv2_v6` and `rtv2_v7` trees were not supplied.
- **No authorization:** this PASS closes B1 only. The inventory is not an execution authorization. This review authorizes no retry, server access, policy change, real-data read, GPU use, K freeze, A4 execution or catalog completion. A real retry still requires the fixed user approval record, a reviewed real bundle/request, real-policy initialization and per-action user approval, as stated in the package.