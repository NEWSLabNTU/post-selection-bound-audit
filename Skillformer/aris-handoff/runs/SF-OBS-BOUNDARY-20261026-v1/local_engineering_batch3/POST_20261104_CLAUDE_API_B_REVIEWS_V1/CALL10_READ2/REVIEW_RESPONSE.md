VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

**Reviewer:** Claude Opus 5.5, independent cross-family reviewer. This was a fresh, single-turn, read-only review using only the supplied text. No code was run and no files were opened.

**Freshness:** This review covers the packet as pinned by `REVIEW_MANIFEST_V2.json`. The `snapshot_at_utc` value is `2026-11-04T11:14:18.1568913+08:00`. The latest ledger update is V0 `updated_at_utc` `2026-11-04T02:24:50Z`, which is before the snapshot instant.

Files read:
- `CATALOG_SOURCES_V2.json`
- `SOURCE_SNAPSHOTS_V2/frozen_scope.json`
- `SOURCE_SNAPSHOTS_V2/D0_ledger_revision_000346.json`
- `SOURCE_SNAPSHOTS_V2/V0_ledger_revision_000266.json`
- `SOURCE_SNAPSHOTS_V2/A_ledger_revision_000090.json`
- `prepare_partial_read2_catalog_v2.py`
- `test_partial_catalog_v2.py`
- `test-evidence/RC2_V1/TEST_RESULT_V2.json`
- `REAL_PARTIAL_CATALOG_V2/READ2_PARTIAL_CATALOG_NOT_EXECUTABLE_V2.json`
- `REAL_PARTIAL_CATALOG_V2/CATALOG_STATUS_V2.json`
- `LOCAL_REFRESH_REPORT_V2.md`
- `REVIEW_MANIFEST_V2.json`
- The authoritative `CLAUDE_REVIEW_REQUEST_V2.md`

## Blocking Findings

None.

## Non-Blocking Findings

1. **The catalog body carries no non-executable marker.**
   - `READ2_PARTIAL_CATALOG_NOT_EXECUTABLE_V2.json` uses the production schema name `skillformer_read2_receipt_catalog_v1`.
   - It has no `status` or `executable` field.
   - Non-executability is expressed only by:
     - the filename,
     - the null `path`/`sha256` rows for the 3 gaps, and
     - the separate `CATALOG_STATUS_V2.json` (`executable: false`, bound by `catalog_sha256`).
   - A downstream consumer that ignores the status file might accept the body.
   - The null pins should still cause a fail-closed outcome in any pin-verifying consumer.
   - Recommendation: embed a status field in the body, or use a distinct schema name, in a future revision.

2. **The timestamp label says UTC but the value is not UTC.**
   - `snapshot_at_utc`, and the catalog field `A_acceptance_snapshot.as_of_utc`, hold a `+08:00`-offset value.
   - The value has 7-digit fractional seconds, which strict ISO/Python parsers reject.
   - The instant itself is unambiguous (03:14:18Z), so this is cosmetic.

3. **Frozen-scope and ledger identity are not cross-checked by `build()`.**
   - `build()` does not verify the frozen scope's `contract_id` or `schema` (`skillformer_k_db_metadata_read_action_v2`).
   - It does not check that the ledgers' shared `freeze_sha256` (`e3450a0c…`) and `parents_sha256` (`ff525b69…`) relate to the frozen scope.
   - It does not check `active_attempt` being null on accepted rows.
   - The frozen scope is taken from a read1 action file (`action_id: k_read1_full_v2`). The parent sets do match exactly, as enforced by the per-role equality check.

4. **Test coverage is minimal.**
   - `test_partial_catalog_v2.py` covers only the three requested cases.
   - It does not exercise tampered receipt SHA, receipt identity mismatch, or an accepted row with a non-`parent_receipt` terminal.
   - The code paths for those cases exist via `read_pin` and `require`.
   - The test-evidence directory name `RC2_V1` is inconsistent with V2.

## Evidence

**Scope is exactly D0/V0/A.**
- `frozen_scope.json` has `roles: ["A","D0","V0"]`, and every `parents[].role` is one of A, D0 or V0.
- `build()` requires that each role is in `{"D0","V0","A"}` and that there are no duplicates. It then requires each ledger's `{(role,parent_log)}` set to equal the frozen subset for that role.
- I manually counted A: 45 parents in the frozen scope and 45 ledger entries, which matches `summary.A.total`.
- D0 = 174 and V0 = 133 are enforced by construction through the set equality check.

**Accepted rows are authenticated.**
- For `ENGINEERING_ACCEPTED`, `build()` takes `attempt_history[-1].terminal_record`.
- It requires `kind == "parent_receipt"`.
- `read_pin` enforces: absolute path, regular non-symlink `.json` file, a 4 MiB cap, and an exact SHA-256 match.
- It then requires the receipt to have:
  - `schema == skillformer_parent_engineering_receipt_v2`
  - `status == ENGINEERING_ACCEPTED`
  - matching contract, role and `parent_log`
  - `numeric_arrays_read_by_receipt is False`
- The catalog's `receipts` rows copy exactly that `{path, sha256}`.

Catalog pins I spot-checked against ledger terminal records (all match):

| Role | Parent / attempt | SHA prefix |
|---|---|---|
| A | `2021.05.19.13.46.13` | `65e40bd9…` |
| A | calib08 `2021.05.24.16.02.47` | `7cc77897…` |
| A | last row, `2021.10.18.19.25.53` | `c388538f…` |
| D0 | `2021.05.14.16.27.17` | `dd0f858b…` |
| D0 | calib01 | `4130bc25…` |
| D0 | `2021.10.12.19.52.52` | `9d048c60…` |
| V0 | `2021.05.13.17.53.42` | `c4605595…` |
| V0 | `2021.07.23.01.57.53` | `baa842dc…` |
| V0 | calib02 `2021.09.30.07.54.03` | `9e40986e…` |

Ordering is consistent with deterministic `build()` output:
- rows sorted by (role, parent_log) as A, D0, V0;
- A appears in `parents`/`receipts` only when accepted;
- D0/V0 always appear, with null pins when unfinished.

**`FAILED_PRESERVED` is disclosed only as unfinished.**
- `UNFINISHED = {NOT_STARTED, RUNNING, FAILED_PRESERVED}`.
- Unfinished rows go to `missing` with status `UNFINISHED_NOT_EXECUTABLE`, and get null pins.
- No receipt is read for them.
- In the V0 ledger, both entries carry `terminal_record.kind: "failure_record"`.

**The three gaps are exact.** I scanned every ledger entry. All rows are `ENGINEERING_ACCEPTED` except:
- D0 `2021.05.14.00.01.18_veh-30`: `NOT_STARTED`, with empty `attempt_history`.
- V0 `2021.07.22.17.54.22_veh-17`: `FAILED_PRESERVED`.
- V0 `2021.07.23.00.10.00_veh-47`: `FAILED_PRESERVED`.

These match `CATALOG_STATUS_V2.json` `missing`, `summary`, and the report table.

**Fail-closed behaviour.**
- An unknown state raises `"unrecognized ledger state; do not infer acceptance"`.
- B scope raises `"scope duplicated or contains B"`.
- `main()` creates the output only after `build()` succeeds, and uses `exist_ok=False`.
- The test asserts exit code 2 and that no output is created for both refusal paths. `TEST_RESULT_V2.json` shows `unknown_state:2`, `B_scope:2`, `positive:0`, and `PASS_LOCAL_ONLY`.

**The catalog stays non-executable.** The status file has `status: UNFINISHED_NOT_EXECUTABLE` and `executable: false`, and its `catalog_sha256` equals the catalog hash `89a7cb08…`.

**Hash consistency.**
- Every hash in `REVIEW_MANIFEST_V2.json` and `LOCAL_REFRESH_REPORT_V2.md` matches the supplied document headers.
- `source_pins` in the status file equals `CATALOG_SOURCES_V2.json`.

## Limits

- The parent-receipt files themselves were not supplied. Their contents and identity are verified only indirectly:
  - by the generator's `read_pin` and `require` checks;
  - by the ledger-pinned SHAs being carried into the catalog.
- Not every one of the ~349 receipt rows was byte-compared by hand. A structural derivation check plus about 10 spot checks were done.
- No code was executed; test results are taken from the supplied evidence file.
- This review does not authorize any of the following: server access, data/array/manifest/exclusion reads, policy changes, read2 execution, K freeze, A4, GPU or training.
- Promotion of the catalog still requires all three of:
  - the three missing engineering acceptances;
  - a new snapshot and review;
  - user approval.