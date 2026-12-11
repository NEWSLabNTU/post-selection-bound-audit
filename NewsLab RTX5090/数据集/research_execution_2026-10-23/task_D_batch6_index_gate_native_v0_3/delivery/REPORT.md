# Batch6 index → AutoBot isolated attempt v0.3

Status: STOPPED before index reservation. No production authorization or recovery occurred.

## Budget collector

The first missing-schema file is `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_autobot_close_and_rehearsal_v0_18_20261024/rehearsal_attempt2_postclose/batch.sqlite3`. Its actual schema is the C thin batch-control registry, not the capacity ledger. All 66 inventoried isolation SQLite files plus production were explicitly classified using schema, registered configs, backup provenance and actual test receipts. Full per-path evidence is in CLASSIFICATION_TABLE.json and BUDGET_INVENTORY.json. No missing-table exception is silently ignored.

Classification including production: {"AUTHORITY": 17, "MUTATION_FIXTURE": 12, "NON_CAPACITY_CONTROL": 16, "SNAPSHOT": 13, "WORKING_COPY": 9}. Genuine new reserve() rows in historical working copies remain counted; only exact inherited rows are excluded. The known 900 GB SYNTHETIC_NO_FILE negative fixture is not a physical capacity commitment. Genuine obligations remain counted even with the service exited. Current included unsettled count is 12, total unwritten 4,612,907,008 B.

Six local collector cases passed. Four hard gates passed before reserve: free 8,304,889,114,624 B; projected realtime 8,300,141,989,888 B; projected completion 8,298,905,587,712 B. Stage details preserve cap/fixed/committed/reserved/future/next fields in RESULT.json. Static test ceiling remains 1,370,619,904 B within 4 GiB; assembled package before manifest is 14,253,799 logical B, within the unchanged 256 MiB metadata allowance.

## Actual execution

One deployment: 45 files including FILES.json. All 28 C/E source files match previous frozen versions. Six local collector tests and both actual Linux E.no_link_realpath symlink/hardlink rejection tests passed. Windows junction is not applicable, not reported passed.

C actual CLI exited 1 after 0.265319198 s at published_revalidation.original_commit:55, `standalone readonly ledger snapshot required`. The registry starts with batch2's record-2; its request binds `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl51b_idx_a1/source_snapshot.sqlite3` SHA `0237baed8de55f395303df5ce25a7e4d441db8793e879d70e73a3a14d0350b7e`. The main file passed the binding hash check, then at least one SQLite sidecar existed. This is a pre-reservation source-validation rejection, not an index or H5 generation success. Which sidecar and its history were not captured; no new investigation or repair was run after this failure.

Controller PID 1361314, start ticks 640369956, actual OS exit 1, duration 5.216974910 s. Native C PID 1361330, start ticks 640370438. AutoBot was NOT RUN; 24 anchors/859 targets/21 eligible ego/24 sdc are frozen expectations only, not observed gate results. No scene conversion or original scene reservation occurred.

## Accounting and retained state

Test ledger: 0 reservations, 0 artifacts. Test scheduler PID 1361324 was identity-checked and normally SIGTERM-stopped once after the worker exited; exit -15. No failed reservation was closed or fake-zero committed. Root allocation observation 33,599,488 B was before FINAL.json; exact post-final allocation is not claimed. All files retained.

Production before/after canonical business SHA `53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771` is equal; counts {"artifacts": 357, "budgets": 3, "events": 46718, "metadata": 2, "reservations": 355}; PID/start ticks remain 893054/629264735. Both original HELD rows are unchanged. No production service control, production writes, batch7, Wayformer, full H5, training or automatic retry.

## Required disclosure / remaining blocker

The v0.2 collector and this audit/collector use SQLite mode=ro plus query_only on snapshots, not immutable=1. A read-only WAL-mode SQLite connection can create/touch sidecars; therefore a main-file hash match and no SQL writes do NOT prove no filesystem side effects. No before/after sidecar inventory was recorded. The exception proves a sidecar existed at validation time, but cannot attribute its creation to a particular call. This possible collector side effect is disclosed, not hidden as a C/data defect. Nothing was deleted or changed to bypass the check; no further attempt was made. Resolution and any new run require a new decision.

This result does not validate the new index→native AutoBot connection or the PRODUCTION recovery chain.
