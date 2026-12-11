# Claude review request — Read2 catalog refresh V2

Please review this local metadata-only refresh.  Verify that the fixed frozen
scope is exactly D0/V0/A, every accepted row is authenticated by its pinned
ledger terminal receipt, `FAILED_PRESERVED` is disclosed only as unfinished,
and the three remaining gaps are exact.  Confirm that unknown states and B
scope fail closed and that the catalog stays `UNFINISHED_NOT_EXECUTABLE`.

Review `CATALOG_SOURCES_V2.json`, the four source snapshots,
`prepare_partial_read2_catalog_v2.py`, its test/result, the generated catalog,
`CATALOG_STATUS_V2.json`, and `LOCAL_REFRESH_REPORT_V2.md`.  Return PASS or
BLOCK with blocking/non-blocking findings and reviewer identity/freshness.

This review does not authorize server access, data/array/manifest/exclusion
reads, real policy changes, read2 execution, K freeze, A4, GPU or training.
